"""
Long-form documentary renderer (16:9, 1080p).

Turns a narrated documentary script — the kind written for CS Vault style
psychology explainers — into a finished YouTube video:

    script.md ──parse──▶ sections (intro / chapters / conclusion)
              ──TTS────▶ one audio clip per sentence  (edge-tts → offline Piper)
              ──timeline▶ title card, chapter cards, shots, subtitles
              ──render──▶ Ken Burns plates + cards + burned subtitles + film grain
              ──ffmpeg──▶ video.mp4  (+ subtitles.srt, thumbnail, YouTube metadata)

Script format (plain text / Markdown, as written by hand):

    CS VAULT                                   ← channel (first line)
    Why Some Women Choose to Stay Single       ← title  (second non-empty line)
    A Psychology ... Documentary               ← subtitle (third)
    ⸻
    INTRODUCTION — 0:00–0:45                   ← section header
    [Visual: A woman by a window, ... ]        ← shot list (split on , . "then")
    Narrator:                                  ← ignored
    Paragraph of narration ...
    CHAPTER 1 — SOCIETY’S EXPECTATIONS — 0:45–2:00
    ...
    CONCLUSION — 9:15–10:00

Visuals: for shot N the renderer uses, in order, a user-supplied image
(`<images_dir>/shot_NN.jpg|png`), a Gemini/Imagen 16:9 image when a key is set,
or a procedural "cinematic mood plate" so a render never stalls.
"""

from __future__ import annotations

import io
import json
import math
import re
import shutil
import subprocess
import wave
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from src.config import config
from src.utils import get_logger

log = get_logger("documentary")

W, H = 1920, 1080
PLATE_SCALE = 1.16                      # Ken Burns headroom
PW, PH = int(W * PLATE_SCALE), int(H * PLATE_SCALE)

# ── Pacing (seconds) ─────────────────────────────────────────────────────────
LEAD_IN = 1.0
SENTENCE_GAP = 0.36
PARAGRAPH_GAP = 0.78
SECTION_GAP = 1.2
TITLE_CARD = 5.0
CHAPTER_CARD = 3.6
OUTRO_CARD = 6.0
XFADE = 1.0
MAX_SHOT = 11.0                          # longer shots are split into re-framed variants

VOICES_DIR = config.BASE_DIR / "assets" / "voices"
PIPER_VOICES = {
    "jenny": "en_GB-jenny_dioco-medium",   # calm British female (default)
    "lessac": "en_US-lessac-high",         # clear US female, high quality
    "amy": "en_US-amy-medium",
    "alan": "en_GB-alan-medium",           # British male
    "ryan": "en_US-ryan-high",             # US male
}
EDGE_DEFAULT_VOICE = "en-GB-SoniaNeural"


# ═════════════════════════════════════════════════════════════════════════════
# 1. Script parsing
# ═════════════════════════════════════════════════════════════════════════════
@dataclass
class Section:
    kind: str                     # intro | chapter | conclusion
    number: int | None
    title: str
    shots: list[str] = field(default_factory=list)
    paragraphs: list[str] = field(default_factory=list)


@dataclass
class DocScript:
    channel: str
    title: str
    subtitle: str
    sections: list[Section]


_SECTION_RE = re.compile(
    r"^(INTRODUCTION|INTRO|CONCLUSION|OUTRO|CHAPTER\s+(\d+))\s*(?:[—–-]\s*(.*?))?\s*$", re.I)
_TIMECODE_RE = re.compile(r"\s*[—–-]\s*\d+:\d\d\s*[—–-]\s*\d+:\d\d\s*$")
_VISUAL_RE = re.compile(r"^\[\s*visual\s*:\s*(.*?)\]?\s*$", re.I)
_SEPARATORS = {"⸻", "---", "***", "___", "—", "–"}
_META_RE = re.compile(r"^(target duration|narration|visual style)\s*:", re.I)


def _smart_title(s: str) -> str:
    small = {"a", "an", "and", "the", "of", "to", "in", "on", "for", "or", "is", "about"}
    words = s.lower().split()
    out = [w if (i and w in small) else w[:1].upper() + w[1:] for i, w in enumerate(words)]
    return " ".join(out)


def _split_shots(visual: str) -> list[str]:
    parts: list[str] = []
    for sent in re.split(r"(?<=\.)\s+", visual.strip().rstrip(".")):
        sent = sent.strip().rstrip(".")
        # Pure camera directions ("Slow cinematic zoom", "Slow fade to logo") are
        # applied by the renderer, not drawn as their own shot.
        if re.match(r"^(slow|fast|cut|fade|zoom|pan)\b", sent, re.I):
            continue
        if sent.lower().startswith("split-screen"):
            parts.append(sent)
            continue
        frags = [f.strip() for f in re.split(r",\s*(?:then\s+)?|\s+then\s+", sent) if f.strip()]
        subj = re.match(r"^(an?\s+)?(woman|man|couple|person|girl)\b", frags[0], re.I) if frags else None
        for f in frags:
            # "…, travelling alone" → "A woman travelling alone": keep the subject
            # so each shot still makes sense as a stand-alone image prompt.
            if subj and re.match(r"^[a-z]+ing\b", f, re.I) and not f.lower().startswith(subj.group(0).lower()):
                f = f"A {subj.group(2).lower()} {f[0].lower() + f[1:]}"
            parts.append(f[0].upper() + f[1:])
    return parts


def parse_script(path: Path) -> DocScript:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    header: list[str] = []
    sections: list[Section] = []
    cur: Section | None = None
    for ln in lines:
        if not ln or ln in _SEPARATORS or ln.lower().rstrip(":") == "narrator":
            continue
        header_text = _TIMECODE_RE.sub("", ln)
        m = _SECTION_RE.match(header_text)
        if m and ln.upper() == ln:             # headers are written in caps
            word = m.group(1).upper()
            if word.startswith("CHAPTER"):
                cur = Section("chapter", int(m.group(2)), _smart_title(m.group(3) or ""))
            elif word in ("INTRODUCTION", "INTRO"):
                cur = Section("intro", None, "Introduction")
            else:
                cur = Section("conclusion", None, "Conclusion")
            sections.append(cur)
            continue
        if cur is None:
            if not _META_RE.match(ln):
                header.append(ln)
            continue
        vm = _VISUAL_RE.match(ln)
        if vm:
            cur.shots.extend(_split_shots(vm.group(1)))
            continue
        if ln.startswith("[") and ln.endswith("]"):   # [Fade out.] etc.
            continue
        cur.paragraphs.append(ln)
    if not sections:
        raise ValueError(f"No INTRODUCTION/CHAPTER/CONCLUSION headers found in {path}")
    channel = header[0] if header else "CS VAULT"
    title = header[1] if len(header) > 1 else path.stem.replace("_", " ").title()
    subtitle = header[2] if len(header) > 2 else ""
    for s in sections:
        if not s.shots:
            s.shots = [s.title]
    return DocScript(channel, title, subtitle, sections)


def channel_name(ch: str) -> str:
    """'CS VAULT' → 'CS Vault' (short acronyms stay upper-case)."""
    return " ".join(w if len(w) <= 3 and w.isupper() else w.title() for w in ch.split())


def split_sentences(paragraph: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+(?=[“\"A-Z0-9])|(?<=[.!?][”\"])\s+", paragraph.strip())
    return [p.strip() for p in parts if p.strip()]


def tts_text(text: str, channel: str) -> str:
    """Normalise display text into something a TTS engine reads naturally."""
    t = (text.replace("“", "").replace("”", "").replace("‘", "'").replace("’", "'")
         .replace("—", ", ").replace("–", ", "))
    ch = channel.strip()
    if ch:
        # "CS Vault" → "C.S. Vault" so it is spelled out, not read as a word.
        initials = re.match(r"^([A-Z]{2,3})\s+(\w+)$", ch, re.I)
        if initials:
            spoken = ".".join(initials.group(1).upper()) + ". " + initials.group(2).title()
            t = re.sub(re.escape(initials.group(1)) + r"\s+" + re.escape(initials.group(2)),
                       spoken, t, flags=re.I)
    return t


# ═════════════════════════════════════════════════════════════════════════════
# 2. Narration (edge-tts → Piper offline fallback)
# ═════════════════════════════════════════════════════════════════════════════
class Narrator:
    """Synthesises one sentence at a time into float32 mono at `self.sr`."""

    def __init__(self, engine: str = "auto", voice: str = "jenny", rate: str = "-4%",
                 length_scale: float = 1.03):
        self.engine = engine
        self.voice = voice
        self.rate = rate
        self.length_scale = length_scale
        self.sr = 24000
        self._piper = None
        if engine in ("auto", "edge") and self._edge_ok():
            self.engine = "edge"
            self.edge_voice = voice if "Neural" in voice else EDGE_DEFAULT_VOICE
            log.info("Narration: edge-tts (%s)", self.edge_voice)
        elif engine == "edge":
            raise RuntimeError("edge-tts is unreachable from this network")
        else:
            self.engine = "piper"
            self._load_piper()

    # edge-tts ---------------------------------------------------------------
    def _edge_ok(self) -> bool:
        try:
            self._edge("Test.", EDGE_DEFAULT_VOICE)
            return True
        except Exception as exc:
            log.warning("edge-tts unavailable (%s) — using offline Piper voice.", exc.__class__.__name__)
            return False

    def _edge(self, text: str, voice: str) -> np.ndarray:
        import asyncio
        import edge_tts

        async def run() -> bytes:
            buf = bytearray()
            async for chunk in edge_tts.Communicate(text, voice, rate=self.rate).stream():
                if chunk["type"] == "audio":
                    buf.extend(chunk["data"])
            return bytes(buf)

        mp3 = asyncio.run(run())
        if not mp3:
            raise RuntimeError("edge-tts returned no audio")
        return _decode_audio(mp3, self.sr)

    # Piper ------------------------------------------------------------------
    def _load_piper(self) -> None:
        from piper import PiperVoice

        name = PIPER_VOICES.get(self.voice, self.voice)
        model = VOICES_DIR / f"{name}.onnx"
        if not model.exists():
            _download_piper_voice(name)
        self._piper = PiperVoice.load(str(model))
        self.sr = int(self._piper.config.sample_rate)
        log.info("Narration: Piper offline voice %s @ %d Hz", name, self.sr)

    def synth(self, text: str) -> np.ndarray:
        if self.engine == "edge":
            audio = self._edge(text, self.edge_voice)
        else:
            from piper import SynthesisConfig
            cfg = SynthesisConfig(length_scale=self.length_scale, noise_scale=0.6, noise_w_scale=0.75)
            chunks = [c.audio_float_array for c in self._piper.synthesize(text, syn_config=cfg)]
            audio = np.concatenate(chunks).astype(np.float32) if chunks else np.zeros(1, np.float32)
        return _trim_silence(audio, self.sr)


def _download_piper_voice(name: str) -> None:
    import requests

    lang, speaker, quality = name.split("-")
    base = (f"https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/"
            f"{lang.split('_')[0]}/{lang}/{speaker}/{quality}/{name}")
    VOICES_DIR.mkdir(parents=True, exist_ok=True)
    for ext in (".onnx", ".onnx.json"):
        log.info("Downloading Piper voice %s%s …", name, ext)
        r = requests.get(base + ext, timeout=300)
        r.raise_for_status()
        (VOICES_DIR / f"{name}{ext}").write_bytes(r.content)


def _decode_audio(data: bytes, sr: int) -> np.ndarray:
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", "pipe:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "pipe:1"],
        input=data, capture_output=True, check=True)
    return np.frombuffer(proc.stdout, np.float32).copy()


def _trim_silence(a: np.ndarray, sr: int, thresh: float = 0.01) -> np.ndarray:
    idx = np.flatnonzero(np.abs(a) > thresh)
    if idx.size == 0:
        return a
    pad = int(0.04 * sr)
    return a[max(idx[0] - pad, 0): idx[-1] + pad]


# ═════════════════════════════════════════════════════════════════════════════
# 3. Timeline
# ═════════════════════════════════════════════════════════════════════════════
@dataclass
class Cue:            # a subtitle line
    start: float
    end: float
    text: str


@dataclass
class Card:
    start: float
    dur: float
    kicker: str
    title: str
    big: bool = False


@dataclass
class Shot:
    start: float
    end: float
    prompt: str
    image_key: int        # index into the unique image list
    variant: int          # Ken Burns variant
    section: int


@dataclass
class Timeline:
    duration: float = 0.0
    cues: list[Cue] = field(default_factory=list)
    cards: list[Card] = field(default_factory=list)
    shots: list[Shot] = field(default_factory=list)
    chapters: list[tuple[float, str]] = field(default_factory=list)
    prompts: list[tuple[str, int]] = field(default_factory=list)   # (prompt, section)
    narration: np.ndarray | None = None
    sr: int = 24000


def build_timeline(doc: DocScript, narrator: Narrator) -> Timeline:
    tl = Timeline(sr=narrator.sr)
    sr = narrator.sr
    pieces: list[tuple[float, np.ndarray]] = []
    t = LEAD_IN
    total_sentences = sum(len(split_sentences(p)) for s in doc.sections for p in s.paragraphs)
    done = 0

    for si, sec in enumerate(doc.sections):
        sec_start = t
        if sec.kind == "chapter":
            tl.cards.append(Card(t, CHAPTER_CARD, f"CHAPTER {sec.number}", sec.title))
            tl.chapters.append((t, f"Chapter {sec.number}: {sec.title}"))
            t += CHAPTER_CARD
        elif sec.kind == "conclusion":
            tl.cards.append(Card(t, CHAPTER_CARD, "CONCLUSION", "The Better Question"
                                 if "question" in " ".join(sec.paragraphs).lower() else "Conclusion"))
            tl.chapters.append((t, "Conclusion"))
            t += CHAPTER_CARD
        else:
            tl.chapters.append((0.0, "Introduction"))

        for pi, para in enumerate(sec.paragraphs):
            for sent in split_sentences(para):
                audio = narrator.synth(tts_text(sent, doc.channel))
                dur = len(audio) / sr
                pieces.append((t, audio))
                tl.cues.extend(_subtitle_chunks(sent, t, t + dur))
                t += dur + SENTENCE_GAP
                done += 1
                if done % 20 == 0 or done == total_sentences:
                    log.info("TTS %d/%d sentences (%.0fs of narration)", done, total_sentences, t)
            t += PARAGRAPH_GAP - SENTENCE_GAP
        t += SECTION_GAP

        if sec.kind == "intro":
            tl.cards.append(Card(t, TITLE_CARD, doc.channel.upper(), doc.title, big=True))
            t += TITLE_CARD
        sec_end = t
        if si == len(doc.sections) - 1:
            tl.cards.append(Card(t, OUTRO_CARD, "EXPLORE THE PSYCHOLOGY BEHIND EVERYDAY HUMAN BEHAVIOUR",
                                 channel_name(doc.channel), big=True))
            t += OUTRO_CARD
            sec_end = t
        _place_shots(tl, sec, si, sec_start, sec_end)

    tl.duration = t
    audio = np.zeros(int(math.ceil(t * sr)) + sr, np.float32)
    for start, clip in pieces:
        i = int(start * sr)
        audio[i:i + len(clip)] += clip[: len(audio) - i]
    tl.narration = audio[: int(t * sr)]
    return tl


def _place_shots(tl: Timeline, sec: Section, si: int, start: float, end: float) -> None:
    keys = []
    for p in sec.shots:
        tl.prompts.append((p, si))
        keys.append(len(tl.prompts) - 1)
    # Split the section evenly between its listed shots, then break long shots
    # into re-framed variants so the picture changes every ~6–11 s.
    per = (end - start) / len(keys)
    for k_i, key in enumerate(keys):
        s0 = start + k_i * per
        n = max(1, math.ceil(per / MAX_SHOT))
        sub = per / n
        for v in range(n):
            tl.shots.append(Shot(s0 + v * sub, s0 + (v + 1) * sub, tl.prompts[key][0], key,
                                 variant=key * 7 + v, section=si))


def _subtitle_chunks(sentence: str, start: float, end: float, max_chars: int = 84) -> list[Cue]:
    words = sentence.split()
    chunks: list[list[str]] = [[]]
    for w in words:
        if chunks[-1] and len(" ".join(chunks[-1] + [w])) > max_chars:
            chunks.append([])
        chunks[-1].append(w)
    # Rebalance so the last chunk is not a dangling word or two.
    if len(chunks) > 1 and len(chunks[-1]) < 4:
        total = chunks[-2] + chunks[-1]
        half = len(total) // 2
        chunks[-2:] = [total[:half], total[half:]]
    texts = [" ".join(c) for c in chunks if c]
    weights = [len(x) for x in texts]
    cues, t = [], start
    for txt, wgt in zip(texts, weights):
        d = (end - start) * wgt / sum(weights)
        cues.append(Cue(t, t + d, txt))
        t += d
    return cues


# ═════════════════════════════════════════════════════════════════════════════
# 4. Visuals
# ═════════════════════════════════════════════════════════════════════════════
_FONT_DIRS = [config.BASE_DIR / "assets" / "fonts"]
SERIF = ["PlayfairDisplay-Bold.ttf", "PlayfairDisplay-Regular.ttf", "georgiab.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "C:/Windows/Fonts/georgiab.ttf",
         "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"]
SANS = ["Montserrat-Medium.ttf", "Inter-Medium.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Helvetica.ttc"]
SANS_BOLD = ["Montserrat-Bold.ttf", "Inter-Bold.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]
_fcache: dict = {}


def font(kind: list[str], size: int) -> ImageFont.FreeTypeFont:
    key = (id(kind), size)
    if key in _fcache:
        return _fcache[key]
    for cand in kind:
        paths = [Path(cand)] if Path(cand).is_absolute() else [d / cand for d in _FONT_DIRS] + [Path(cand)]
        for p in paths:
            try:
                f = ImageFont.truetype(str(p), size)
                _fcache[key] = f
                return f
            except OSError:
                continue
    return ImageFont.load_default(size)


# Per-section colour moods: (shadow, mid, highlight/light)
MOODS = [
    ((10, 14, 24), (38, 58, 88), (255, 190, 120)),    # intro: blue-hour city, amber lights
    ((22, 12, 10), (96, 52, 36), (255, 196, 140)),    # family warmth
    ((8, 18, 22), (34, 78, 88), (210, 240, 235)),     # independence: teal
    ((24, 18, 10), (120, 92, 50), (255, 232, 180)),   # morning sun
    ((14, 12, 20), (62, 52, 80), (220, 190, 230)),    # memories: muted violet
    ((10, 14, 20), (44, 62, 84), (200, 220, 255)),    # career: cool steel
    ((18, 14, 12), (84, 70, 58), (255, 220, 170)),    # research: neutral warm
    ((26, 10, 14), (150, 62, 50), (255, 170, 90)),    # beach sunset
    ((20, 8, 16), (130, 50, 60), (255, 160, 80)),     # hilltop sunset
]


def _motif(prompt: str) -> str:
    p = prompt.lower()
    if any(k in p for k in ("sunset", "beach", "hilltop", "sunrise")):
        return "sunset"
    if any(k in p for k in ("city", "window", "skyline")):
        return "skyline"
    if any(k in p for k in ("airport", "travel")):
        return "lights"
    return "bokeh"


def procedural_plate(prompt: str, section: int, seed: int) -> Image.Image:
    """Painterly, out-of-focus 'cinematic mood plate' used when no real image
    exists — atmosphere rather than literal content, so it never looks wrong."""
    rng = np.random.default_rng(seed + 1000 * section)
    dark, mid, light = MOODS[section % len(MOODS)]
    motif = _motif(prompt)
    w, h = PW // 2, PH // 2                       # paint at half-res, then upscale (soft)
    y = np.linspace(0, 1, h)[:, None, None]
    x = np.linspace(0, 1, w)[None, :, None]
    d, m, l = (np.array(c, np.float32)[None, None, :] for c in (dark, mid, light))

    if motif == "sunset":
        horizon = 0.62 + rng.uniform(-0.04, 0.04)
        sky = m + (d - m) * np.clip((horizon - y) / horizon, 0, 1) ** 0.8
        glow = np.exp(-(((x - rng.uniform(0.35, 0.65)) * 1.6) ** 2 + ((y - horizon) * 5.5) ** 2))
        img = sky + (l - sky) * glow * 0.95
        ground = y > horizon
        img = np.where(ground, d * 0.8 + img * 0.25 * (1 - (y - horizon)), img)
    else:
        img = d + (m - d) * np.clip(1.0 - np.abs(y - 0.55) * 1.6, 0, 1) ** 1.4
        glow = np.exp(-(((x - rng.uniform(0.2, 0.8)) * 1.3) ** 2 + ((y - rng.uniform(0.3, 0.6)) * 1.8) ** 2))
        img = img + (l - img) * glow * 0.28
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    if motif == "skyline":
        horizon = int(h * 0.70)
        xpos = 0
        while xpos < w:
            bw = int(rng.uniform(0.03, 0.08) * w)
            bh = int(rng.uniform(0.12, 0.42) * h)
            top = horizon - bh
            dr.rectangle([xpos, top, xpos + bw, h], fill=(*dark, 235))
            for wy in range(top + 8, h - 6, 10):
                for wx in range(xpos + 5, xpos + bw - 5, 9):
                    if rng.random() < 0.16:
                        dr.rectangle([wx, wy, wx + 4, wy + 5], fill=(*light, int(rng.uniform(110, 230))))
            xpos += bw + int(rng.uniform(0, 0.01) * w)
        # foreground window frame — she is looking out over the city
        if "window" in prompt.lower():
            fr = (*[int(c * 0.5) for c in dark], 255)
            dr.rectangle([0, 0, w, int(h * 0.06)], fill=fr)
            dr.rectangle([0, 0, int(w * 0.05), h], fill=fr)
            dr.rectangle([int(w * 0.62), 0, int(w * 0.65), h], fill=fr)
    if motif == "sunset":
        sx, sy = int(w * rng.uniform(0.4, 0.6)), int(h * 0.6)
        r = int(h * 0.07)
        dr.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(*light, 230))
        if any(k in prompt.lower() for k in ("hill", "hilltop")):
            pts = [(0, h)] + [(i, int(h * (0.72 - 0.10 * math.sin(i / w * math.pi * 0.9 + 0.3))))
                              for i in range(0, w + 1, 8)] + [(w, h)]
            dr.polygon(pts, fill=(*dark, 255))
        else:  # beach: shimmering reflection on water
            for k in range(60):
                yy = int(h * 0.62) + int(rng.uniform(2, h * 0.35))
                ww = int(rng.uniform(10, 80) * (1 + (yy - h * 0.6) / h))
                xx = sx + int(rng.normal(0, w * 0.04))
                dr.line([xx - ww, yy, xx + ww, yy], fill=(*light, int(rng.uniform(40, 140))), width=2)
    # The background is "out of focus" — as if the lens is focused on someone
    # standing in the foreground — which reads as cinematic rather than clip-art.
    layer = layer.filter(ImageFilter.GaussianBlur(3.2 if motif == "skyline" else 1.5))
    base = Image.alpha_composite(base.convert("RGBA"), layer)

    # bokeh light orbs — the "shallow depth of field" look
    n_orbs = {"lights": 70, "bokeh": 45, "skyline": 30, "sunset": 18}[motif]
    orbs = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbs)
    for _ in range(n_orbs):
        r = int(rng.uniform(0.008, 0.045) * w)
        cx, cy = int(rng.uniform(0, w)), int(rng.uniform(0.05, 0.85) * h)
        tint = tuple(int(c * rng.uniform(0.8, 1.0)) for c in light)
        a = int(rng.uniform(10, 48) * (1.4 if r < 0.02 * w else 1.0))
        od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*tint, a))
    orbs = orbs.filter(ImageFilter.GaussianBlur(4.5))
    base = Image.alpha_composite(base, orbs).convert("RGB")
    base = base.filter(ImageFilter.GaussianBlur(1.6)).resize((PW, PH), Image.BICUBIC)
    return _grade(base)


def _grade(img: Image.Image) -> Image.Image:
    """Cinematic grade + vignette baked into the plate."""
    a = np.asarray(img.convert("RGB").resize((PW, PH), Image.LANCZOS)
                   if img.size != (PW, PH) else img.convert("RGB"), np.float32) / 255.0
    a = a * 0.92 + 0.02                                        # lift blacks slightly
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * 0.88                                 # gentle desaturation
    a = a + np.array([0.012, 0.0, -0.01]) * (1 - lum) + np.array([0.015, 0.006, -0.012]) * lum
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    r = np.sqrt(((xx - PW / 2) / (PW / 2)) ** 2 + ((yy - PH / 2) / (PH / 2)) ** 2)
    a *= (1 - 0.42 * np.clip(r - 0.45, 0, 1) ** 1.5)[..., None]
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8), "RGB")


def _cover(img: Image.Image, w: int, h: int) -> Image.Image:
    iw, ih = img.size
    s = max(w / iw, h / ih)
    img = img.resize((int(iw * s + 0.5), int(ih * s + 0.5)), Image.LANCZOS)
    l, t = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((l, t, l + w, t + h))


def _gemini_image(prompt: str) -> Image.Image | None:
    if not config.GEMINI_API_KEY or config.IMAGE_BACKEND == "gradient":
        return None
    try:
        from google import genai
        from google.genai import types as gtypes
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        res = client.models.generate_images(
            model=config.GEMINI_IMAGE_MODEL, prompt=prompt,
            config=gtypes.GenerateImagesConfig(number_of_images=1, aspect_ratio="16:9"))
        if res.generated_images:
            return Image.open(io.BytesIO(res.generated_images[0].image.image_bytes)).convert("RGB")
    except Exception as exc:
        log.warning("Gemini image failed: %s", exc)
    return None


IMAGE_STYLE = ("cinematic still, photorealistic, 35mm film, shallow depth of field, soft natural light, "
               "muted film colour grade, psychology documentary, 16:9, no text, no logos")


def image_prompt(shot: str) -> str:
    return f"{shot}. {IMAGE_STYLE}"


def load_plates(tl: Timeline, out_dir: Path, images_dir: Path | None) -> list[Image.Image]:
    plates_dir = out_dir / "plates"
    plates_dir.mkdir(parents=True, exist_ok=True)
    plates: list[Image.Image] = []
    for i, (prompt, sec) in enumerate(tl.prompts):
        src = None
        if images_dir:
            for ext in ("jpg", "jpeg", "png", "webp"):
                p = images_dir / f"shot_{i:02d}.{ext}"
                if p.exists():
                    src = _grade(_cover(Image.open(p).convert("RGB"), PW, PH))
                    log.info("shot %02d: using %s", i, p.name)
                    break
        if src is None:
            cached = plates_dir / f"gen_{i:02d}.jpg"
            if cached.exists():
                src = _grade(_cover(Image.open(cached).convert("RGB"), PW, PH))
            else:
                gen = _gemini_image(image_prompt(prompt))
                if gen is not None:
                    gen.save(cached, quality=95)
                    src = _grade(_cover(gen, PW, PH))
        if src is None:
            src = procedural_plate(prompt, sec, seed=i)
        src.save(plates_dir / f"plate_{i:02d}.jpg", quality=90)
        plates.append(src)
    return plates


# ── Overlays ─────────────────────────────────────────────────────────────────
def _tracked(draw: ImageDraw.ImageDraw, xy, text: str, f, fill, tracking: int) -> int:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


def _tracked_width(draw, text, f, tracking) -> float:
    return sum(draw.textlength(ch, font=f) + tracking for ch in text) - tracking


def _wrap(draw, text: str, f, max_w: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


ACCENT = (226, 182, 112)


def render_card(card: Card) -> np.ndarray:
    """Full-frame RGBA (float32, premultiplied 0..1) title / chapter card."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    title_f = font(SERIF, 104 if card.big else 84)
    kick_f = font(SANS_BOLD, 28 if card.big else 30)
    lines = _wrap(d, card.title, title_f, 1500)
    lh = int(title_f.size * 1.18)
    block = len(lines) * lh
    top = (H - block) // 2 + 20
    kw = _tracked_width(d, card.kicker, kick_f, 9)
    _tracked(d, ((W - kw) / 2, top - 90), card.kicker, kick_f, (*ACCENT, 255), 9)
    d.line([(W / 2 - 60, top - 36), (W / 2 + 60, top - 36)], fill=(*ACCENT, 230), width=2)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=title_f)
        d.text(((W - tw) / 2, top + i * lh), ln, font=title_f, fill=(246, 240, 230, 255))
    shadow = img.filter(ImageFilter.GaussianBlur(10))
    sh = np.asarray(shadow, np.float32) / 255.0
    fg = np.asarray(img, np.float32) / 255.0
    out = np.zeros_like(fg)
    out[..., 3] = np.clip(fg[..., 3] + sh[..., 3] * 0.7, 0, 1)
    out[..., :3] = fg[..., :3] * fg[..., 3:4]                      # shadow is black
    return out


SUB_BAND_H = 220


def render_subtitle(text: str) -> np.ndarray:
    img = Image.new("RGBA", (W, SUB_BAND_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(SANS, 46)
    lines = _wrap(d, text, f, 1480)
    lh = 60
    y0 = SUB_BAND_H - 40 - len(lines) * lh
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text(((W - tw) / 2, y0 + i * lh), ln, font=f, fill=(255, 255, 255, 255),
               stroke_width=3, stroke_fill=(0, 0, 0, 170))
    shadow = img.filter(ImageFilter.GaussianBlur(6))
    fg = np.asarray(img, np.float32) / 255.0
    sh = np.asarray(shadow, np.float32) / 255.0
    out = np.zeros_like(fg)
    out[..., 3] = np.clip(fg[..., 3] + sh[..., 3] * 0.55, 0, 1)
    out[..., :3] = fg[..., :3] * fg[..., 3:4]
    return out


# ═════════════════════════════════════════════════════════════════════════════
# 5. Frame renderer
# ═════════════════════════════════════════════════════════════════════════════
def _ease(p: float) -> float:
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


def _kenburns(plate: Image.Image, shot: Shot, t: float) -> np.ndarray:
    rng = np.random.default_rng(shot.variant)
    zoom_in = rng.random() < 0.6
    z0, z1 = (1.0, 1.12) if zoom_in else (1.12, 1.0)
    ang = rng.uniform(0, 2 * math.pi)
    span = shot.end - shot.start + XFADE
    p = (t - shot.start) / span
    p = 0.15 * p + 0.85 * _ease(p)            # mostly eased, never fully static
    z = z0 + (z1 - z0) * p
    cw, ch = PW / (PLATE_SCALE * z), PH / (PLATE_SCALE * z)
    max_dx, max_dy = (PW - cw) / 2, (PH - ch) / 2
    drift = (p - 0.5) * 2
    cx = PW / 2 + math.cos(ang) * max_dx * 0.7 * drift
    cy = PH / 2 + math.sin(ang) * max_dy * 0.7 * drift
    sx, sy = cw / W, ch / H
    x0, y0 = cx - cw / 2, cy - ch / 2
    frame = plate.transform((W, H), Image.AFFINE, (sx, 0, x0, 0, sy, y0), resample=Image.BILINEAR)
    return np.asarray(frame, np.float32)


def render_video(tl: Timeline, plates: list[Image.Image], audio_path: Path, out_path: Path,
                 fps: int = 24, burn_subs: bool = True, limit: float | None = None) -> Path:
    duration = min(tl.duration, limit) if limit else tl.duration
    n_frames = int(duration * fps)
    card_cache: dict[int, np.ndarray] = {}
    sub_cache: dict[int, np.ndarray] = {}
    grain_rng = np.random.default_rng(7)
    grain = [grain_rng.normal(0, 2.2, (H, W, 1)).astype(np.float32) for _ in range(6)]

    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "pipe:0", "-i", str(audio_path),
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-tune", "film", "-crf", "21", "-maxrate", "12M", "-bufsize", "24M",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{duration:.3f}",
           "-movflags", "+faststart", str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    shots = tl.shots
    si = 0
    try:
        for fi in range(n_frames):
            t = fi / fps
            while si + 1 < len(shots) and shots[si].end <= t:
                si += 1
            cur = shots[si]
            frame = _kenburns(plates[cur.image_key], cur, t)
            # crossfade into the next shot during the last XFADE seconds
            if si + 1 < len(shots) and t > cur.end - XFADE:
                nxt = shots[si + 1]
                a = _ease((t - (cur.end - XFADE)) / XFADE)
                frame = frame * (1 - a) + _kenburns(plates[nxt.image_key], nxt, t) * a

            for ci, card in enumerate(tl.cards):
                if card.start <= t < card.start + card.dur:
                    k = min((t - card.start) / 0.8, (card.start + card.dur - t) / 0.8, 1.0)
                    k = _ease(k)
                    frame *= 1 - 0.45 * k                       # dim the picture under the card
                    ov = card_cache.get(ci)
                    if ov is None:
                        ov = card_cache[ci] = render_card(card)
                    frame = frame * (1 - ov[..., 3:4] * k) + ov[..., :3] * 255 * k
            if burn_subs:
                for qi, cue in enumerate(tl.cues):
                    if cue.start - 0.05 <= t < cue.end + 0.15:
                        ov = sub_cache.get(qi)
                        if ov is None:
                            ov = sub_cache[qi] = render_subtitle(cue.text)
                            if len(sub_cache) > 6:
                                sub_cache.pop(next(iter(sub_cache)))
                        k = min((t - cue.start + 0.05) / 0.12, 1.0)
                        band = frame[H - SUB_BAND_H:]
                        frame[H - SUB_BAND_H:] = band * (1 - ov[..., 3:4] * k) + ov[..., :3] * 255 * k
                        break
            # global fade in/out
            edge = min(t / 1.2, (duration - t) / 2.0, 1.0)
            if edge < 1:
                frame *= _ease(max(edge, 0))
            frame += grain[fi % len(grain)]
            proc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
            if fi % (fps * 30) == 0:
                log.info("render %5.1f%%  (%s / %s)", 100 * fi / n_frames, _ts(t), _ts(duration))
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode:
        raise RuntimeError(f"ffmpeg exited with {proc.returncode}")
    return out_path


# ═════════════════════════════════════════════════════════════════════════════
# 6. Audio mix, subtitles, metadata, thumbnail
# ═════════════════════════════════════════════════════════════════════════════
def ambient_pad(duration: float, sr: int, narration: np.ndarray) -> np.ndarray:
    """Soft, slowly breathing minor-key drone, ducked under the voice."""
    n = len(narration)
    t = np.arange(n, dtype=np.float32) / sr
    out = np.zeros(n, np.float32)
    chords = [(110.0, 164.81, 220.0, 261.63), (98.0, 146.83, 196.0, 246.94),
              (87.31, 130.81, 174.61, 220.0), (98.0, 146.83, 196.0, 233.08)]
    seg = 16.0
    for ci in range(int(duration // seg) + 2):
        notes = chords[ci % len(chords)]
        s0, s1 = int(max(ci * seg - 3, 0) * sr), min(int((ci + 1) * seg + 3) * sr, n)
        if s0 >= n:
            break
        tt = t[s0:s1]
        env = np.clip(np.minimum((tt - (ci * seg - 3)) / 3, ((ci + 1) * seg + 3 - tt) / 3), 0, 1)
        for k, f in enumerate(notes):
            for det in (-0.6, 0.6):
                out[s0:s1] += (np.sin(2 * np.pi * (f + det) * tt + k) * env * (0.5 if k else 0.8)).astype(np.float32)
    out *= (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t)).astype(np.float32)
    out /= max(np.abs(out).max(), 1e-6)
    # duck: follow the narration envelope (~300 ms)
    win = int(0.3 * sr)
    envv = np.convolve(np.abs(narration), np.ones(win, np.float32) / win, mode="same")
    duck = 1.0 - 0.55 * np.clip(envv / 0.04, 0, 1)
    fade = np.clip(np.minimum(t / 3.0, (duration - t) / 4.0), 0, 1)
    return (out * duck * fade * 0.06).astype(np.float32)


def write_wav(path: Path, audio: np.ndarray, sr: int) -> None:
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def _ts(t: float, srt: bool = False) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    if srt:
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    return f"{int(h)}:{int(m):02d}:{int(s):02d}" if h else f"{int(m)}:{int(s):02d}"


def write_srt(path: Path, cues: list[Cue]) -> None:
    rows = [f"{i}\n{_ts(c.start, True)} --> {_ts(c.end + 0.15, True)}\n{c.text}\n"
            for i, c in enumerate(cues, 1)]
    path.write_text("\n".join(rows), encoding="utf-8")


def youtube_metadata(doc: DocScript, tl: Timeline) -> dict:
    intro = next((s for s in doc.sections if s.kind == "intro"), doc.sections[0])
    hook = next((p for p in intro.paragraphs if p.lower().startswith("today")), intro.paragraphs[-1])
    chapters = "\n".join(f"{_ts(t)} {name}" for t, name in tl.chapters)
    sources = []
    for s in doc.sections:
        for p in s.paragraphs:
            m = re.search(r"[Rr]esearch published in (\d{4}) by ([^.]+?) examined", p)
            if m:
                sources.append(f"• {m.group(2)} ({m.group(1)})")
    desc = (f"{hook}\n\n"
            f"Chapters\n{chapters}\n\n"
            + (f"Research referenced\n" + "\n".join(sources) + "\n\n" if sources else "")
            + f"This video is for education and discussion. Narrated with an AI voice.\n\n"
            f"{channel_name(doc.channel)} — explore the psychology behind everyday human behaviour.\n\n"
            f"#psychology #singlehood #humanbehaviour #documentary")
    return {
        "title": doc.title,
        "description": desc,
        "tags": ["psychology", "single women", "singlehood", "choosing to stay single",
                 "independence", "relationships", "marriage", "human behaviour",
                 "psychology documentary", "life satisfaction", "autonomy", doc.channel.lower()],
        "category_id": "27",          # Education
        "duration_seconds": round(tl.duration, 1),
        "chapters": [{"start": _ts(t), "title": n} for t, n in tl.chapters],
    }


def make_thumbnail(doc: DocScript, plate: Image.Image, path: Path) -> None:
    img = _cover(plate, 1280, 720).convert("RGBA")
    shade = np.zeros((720, 1280, 4), np.uint8)
    shade[..., 3] = (np.linspace(210, 40, 1280)[None, :]).astype(np.uint8)
    img = Image.alpha_composite(img, Image.fromarray(shade, "RGBA"))
    d = ImageDraw.Draw(img)
    words = doc.title.upper().replace("FOR LIFE", "").split()
    # Short, punchy thumbnail text: the title minus filler words.
    keep = [w for w in words if w != "SOME"]
    lines = _wrap(d, " ".join(keep), font(SANS_BOLD, 96), 760)
    y = 360 - len(lines) * 55
    for i, ln in enumerate(lines):
        fill = ACCENT if i == len(lines) - 1 else (250, 246, 238)
        d.text((70, y + i * 110), ln, font=font(SANS_BOLD, 96), fill=fill,
               stroke_width=4, stroke_fill=(0, 0, 0))
    _tracked(d, (72, 62), doc.channel.upper(), font(SANS_BOLD, 30), (*ACCENT, 255), 8)
    img.convert("RGB").save(path, quality=92)


# ═════════════════════════════════════════════════════════════════════════════
# 7. Orchestration
# ═════════════════════════════════════════════════════════════════════════════
def generate_documentary(script_path: Path, *, out_dir: Path | None = None, engine: str = "auto",
                         voice: str = "jenny", fps: int = 24, music: bool = True,
                         burn_subs: bool = True, images_dir: Path | None = None,
                         preview: float | None = None) -> dict:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg is required on PATH")
    doc = parse_script(script_path)
    slug = script_path.stem
    out_dir = out_dir or (config.GENERATED_DIR / "documentaries" / slug)
    out_dir.mkdir(parents=True, exist_ok=True)
    images_dir = images_dir or (script_path.parent / f"{slug}_images")
    log.info("Documentary: %r — %d sections", doc.title, len(doc.sections))

    narrator = Narrator(engine=engine, voice=voice)
    tl = build_timeline(doc, narrator)
    log.info("Timeline: %s total, %d shots, %d subtitle cues", _ts(tl.duration), len(tl.shots), len(tl.cues))

    mix = tl.narration.copy()
    peak = np.abs(mix).max() or 1.0
    mix *= 0.89 / peak                                         # ≈ -1 dBFS voice peak
    if music:
        mix += ambient_pad(tl.duration, tl.sr, mix)
    audio_path = out_dir / "audio_mix.wav"
    write_wav(audio_path, mix, tl.sr)
    write_wav(out_dir / "narration.wav", tl.narration * 0.89 / peak, tl.sr)
    write_srt(out_dir / "subtitles.srt", tl.cues)

    shotlist = [{"file": f"shot_{i:02d}.jpg", "section": doc.sections[sec].title,
                 "prompt": image_prompt(p)} for i, (p, sec) in enumerate(tl.prompts)]
    (out_dir / "shotlist.json").write_text(json.dumps(shotlist, indent=2, ensure_ascii=False), encoding="utf-8")

    plates = load_plates(tl, out_dir, images_dir if images_dir.exists() else None)
    meta = youtube_metadata(doc, tl)
    (out_dir / "youtube.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "description.txt").write_text(meta["description"], encoding="utf-8")
    make_thumbnail(doc, plates[0], out_dir / "thumbnail.jpg")

    video_path = out_dir / ("preview.mp4" if preview else "video.mp4")
    render_video(tl, plates, audio_path, video_path, fps=fps, burn_subs=burn_subs, limit=preview)
    log.info("Done → %s", video_path)
    return {"video": str(video_path), "out_dir": str(out_dir), "duration": tl.duration,
            "engine": narrator.engine, "chapters": meta["chapters"]}
