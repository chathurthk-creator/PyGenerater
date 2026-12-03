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
HOOK_LEAD = 1.0                          # hook starts as the first image is up (right after the intro)
HOOK_GAP = 1.6                           # beat between the hook and the story
INTRO_VO_AT = 1.3                        # chapter introduction starts this far into the card
CARD_WITH_VO = 5.4                       # chapter card length when it carries a spoken intro
INTRO_TO_BODY = 1.0                      # pause between the spoken intro and the chapter narration
END_SCREEN = 18.0                        # branded end screen (subscribe + 2 video slots)
END_VO_AT = 0.9                          # end-screen voiceover starts this far in
XFADE = 1.0
MIN_SHOT = 4.0
MAX_SHOT = 10.0                          # longer shots are split into re-framed variants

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
    kind: str = "card"          # card | endscreen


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
    prompts: list[dict] = field(default_factory=list)   # {file, prompt, split_with?, section}
    narration: np.ndarray | None = None
    sr: int = 24000
    end_cues: list[Cue] = field(default_factory=list)
    # editorial layer (hook, chapter intros, score)
    anchors: dict[str, float] = field(default_factory=dict)        # named moments for music cues
    speech: list[tuple[float, float]] = field(default_factory=list)  # every spoken line (start, end)
    swells: list[tuple[float, float]] = field(default_factory=list)  # windows where the music rises
    hits: list[float] = field(default_factory=list)                  # soft impacts (chapter titles)
    whooshes: list[float] = field(default_factory=list)              # reverse swells ending here


END_VO = ("If you enjoyed this video, subscribe to C.S. Vault for more fascinating insights "
          "into psychology and human behaviour.")


def _cached_synth(narrator: Narrator, text: str, cache_dir: Path | None) -> np.ndarray:
    """TTS with an on-disk cache so re-renders (e.g. after adding images) reuse the
    exact same narration and timing."""
    if cache_dir is None:
        return narrator.synth(text)
    import hashlib
    key = hashlib.sha1(f"{narrator.engine}|{narrator.voice}|{narrator.length_scale}|{narrator.rate}|{text}"
                       .encode()).hexdigest()[:16]
    f = cache_dir / f"{key}.npy"
    if f.exists():
        return np.load(f)
    cache_dir.mkdir(parents=True, exist_ok=True)
    a = narrator.synth(text)
    np.save(f, a)
    return a


def build_timeline(doc: DocScript, narrator: Narrator, cache_dir: Path | None = None,
                   plan: dict | None = None, edit: dict | None = None) -> Timeline:
    tl = Timeline(sr=narrator.sr)
    sr = narrator.sr
    edit = edit or {}
    intros = edit.get("chapter_intros", {})
    replace = edit.get("replace", {})
    pieces: list[tuple[float, np.ndarray]] = []
    t = LEAD_IN
    tl.anchors["start"] = 0.0

    def say(text: str, at: float) -> float:
        """Speak one sentence at `at` (with subtitles); return its end time."""
        audio = _cached_synth(narrator, tts_text(text, doc.channel), cache_dir)
        dur = len(audio) / sr
        pieces.append((at, audio))
        tl.cues.extend(_subtitle_chunks(text.replace("C.S.", "CS"), at, at + dur))
        tl.speech.append((at, at + dur))
        return at + dur
    total_sentences = sum(len(split_sentences(p)) for s in doc.sections for p in s.paragraphs)
    done = 0

    for si, sec in enumerate(doc.sections):
        sec_start = t
        if sec.kind in ("chapter", "conclusion"):
            key = str(sec.number) if sec.kind == "chapter" else "conclusion"
            spoken = intros.get(key)
            card_len = CARD_WITH_VO if spoken else CHAPTER_CARD
            if sec.kind == "chapter":
                tl.cards.append(Card(t, card_len, f"CHAPTER {sec.number}", sec.title))
                tl.chapters.append((t, f"Chapter {sec.number}: {sec.title}"))
                tl.anchors[f"chapter_{sec.number}"] = t
            else:
                tl.cards.append(Card(t, card_len, "CONCLUSION", "The Better Question"
                                     if "question" in " ".join(sec.paragraphs).lower() else "Conclusion"))
                tl.chapters.append((t, "Conclusion"))
                tl.anchors["conclusion"] = t
            tl.hits.append(t + 0.15)
            if spoken:
                tl.swells.append((t - SECTION_GAP, t + INTRO_VO_AT))
                vt = t + INTRO_VO_AT
                for sent in split_sentences(spoken):
                    vt = say(sent, vt) + SENTENCE_GAP
                t = max(t + card_len, vt - SENTENCE_GAP + INTRO_TO_BODY)
            else:
                t += card_len
        else:
            tl.chapters.append((0.0, "Introduction"))
            if edit.get("hook"):
                t = HOOK_LEAD
                tl.whooshes.append(t)
                for sent in edit["hook"]:
                    t = say(sent, t) + SENTENCE_GAP + 0.15
                tl.anchors["hook_end"] = t
                tl.swells.append((t, t + HOOK_GAP))
                t += HOOK_GAP
            tl.anchors["story"] = t

        para_t: list[float] = []
        sec_key = {"chapter": f"chapter_{sec.number}", "conclusion": "conclusion"}.get(sec.kind, "story")
        for pi, para in enumerate(sec.paragraphs):
            para_t.append(t)
            tl.anchors[f"{sec_key}_p{pi}"] = t          # paragraph starts: places for music changes
            for sent in split_sentences(para):
                sent = replace.get(sent, sent)
                t = say(sent, t) + SENTENCE_GAP
                done += 1
                if done % 20 == 0 or done == total_sentences:
                    log.info("TTS %d/%d sentences (%.0fs of narration)", done, total_sentences, t)
            t += PARAGRAPH_GAP - SENTENCE_GAP
        t += SECTION_GAP

        if sec.kind == "intro":
            tl.cards.append(Card(t, TITLE_CARD, doc.channel.upper(), doc.title, big=True))
            tl.anchors["title_card"] = t
            tl.hits.append(t + 0.2)
            tl.swells.append((t - SECTION_GAP, t + TITLE_CARD))
            t += TITLE_CARD
        sec_end = t
        if si == len(doc.sections) - 1:
            sec_end = t
            tl.cards.append(Card(t, END_SCREEN, edit.get("end_tagline", ""), channel_name(doc.channel),
                                 kind="endscreen"))
            tl.anchors["end_screen"] = t
            tl.swells.append((t, t + END_SCREEN))
            vo = _cached_synth(narrator, END_VO, cache_dir)
            pieces.append((t + END_VO_AT, vo))
            tl.speech.append((t + END_VO_AT, t + END_VO_AT + len(vo) / sr))
            tl.end_cues = _subtitle_chunks(END_VO.replace("C.S.", "CS"), t + END_VO_AT,
                                           t + END_VO_AT + len(vo) / sr)
            t += END_SCREEN
        if plan and "shots" in plan:
            partners = {e["split_with"] for e in plan["shots"] if e.get("split_with")}
            entries = [e for e in plan["shots"] if e["section"] == si and e["file"] not in partners]
        else:
            entries = [{"file": None, "prompt": p} for p in sec.shots]
        _place_shots(tl, entries, si, sec_start, sec_end, para_t)

    tl.duration = t
    audio = np.zeros(int(math.ceil(t * sr)) + sr, np.float32)
    for start, clip in pieces:
        i = int(start * sr)
        audio[i:i + len(clip)] += clip[: len(audio) - i]
    tl.narration = audio[: int(t * sr)]
    return tl


def _place_shots(tl: Timeline, entries: list[dict], si: int, start: float, end: float,
                 para_t: list[float] | None = None) -> None:
    """Each shot starts on the narration paragraph it illustrates (`para`), the
    first shot of a section also covers its chapter card. Without `para`, the
    section is split evenly. Shots longer than MAX_SHOT are broken into
    re-framed Ken Burns variants so the picture keeps moving."""
    keys = []
    for e in entries:
        tl.prompts.append({**e, "section": si, "prompt": e.get("scene") or e.get("prompt", "")})
        keys.append(len(tl.prompts) - 1)
    if para_t and all("para" in e for e in entries):
        starts = [start] + [para_t[min(e["para"], len(para_t) - 1)] for e in entries[1:]]
    else:
        starts = [start + i * (end - start) / len(keys) for i in range(len(keys))]
    for k in range(1, len(starts)):                 # every shot gets at least MIN_SHOT
        starts[k] = min(max(starts[k], starts[k - 1] + MIN_SHOT), end - MIN_SHOT * (len(starts) - k))
    bounds = starts + [end]
    for k_i, key in enumerate(keys):
        s0, s1 = bounds[k_i], bounds[k_i + 1]
        n = max(1, math.ceil((s1 - s0) / MAX_SHOT))
        sub = (s1 - s0) / n
        for v in range(n):
            tl.shots.append(Shot(s0 + v * sub, s0 + (v + 1) * sub, tl.prompts[key]["prompt"], key,
                                 variant=key * 7 + v, section=si))


def _subtitle_chunks(sentence: str, start: float, end: float, max_chars: int = 88) -> list[Cue]:
    """Split a sentence into ≤2-line subtitle cues, breaking at punctuation
    (commas, semicolons, colons) before ever breaking inside a phrase."""
    phrases = [p for p in re.split(r"(?<=[,;:])\s+", sentence) if p]
    chunks: list[list[str]] = [[]]
    for ph in phrases:
        words = ph.split()
        if chunks[-1] and len(" ".join(chunks[-1] + words)) > max_chars:
            chunks.append([])
        for w in words:                       # a single phrase longer than a cue
            if chunks[-1] and len(" ".join(chunks[-1] + [w])) > max_chars:
                chunks.append([])
            chunks[-1].append(w)
    i = 0
    while i < len(chunks) - 1:                    # fold tiny cues ("Today,") into the next
        if len(chunks[i]) < 3 and len(" ".join(chunks[i] + chunks[i + 1])) <= max_chars + 16:
            chunks[i:i + 2] = [chunks[i] + chunks[i + 1]]
        else:
            i += 1
    if len(chunks) > 1 and len(chunks[-1]) < 3:   # no dangling one- or two-word cue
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
    # Normalise exposure part-way so images from different generators/sessions
    # sit together, then one shared look: lifted blacks, slight desaturation,
    # blue-leaning shadows and warm (gold) highlights — the CS Vault palette.
    m = float(a.mean())
    a = np.clip(a * (1 + 0.5 * (0.40 / max(m, 0.05) - 1)), 0, 1)
    a = a * 0.93 + 0.02
    lum = a.mean(axis=2, keepdims=True)
    a = lum + (a - lum) * 0.90
    a = a + np.array([-0.008, 0.002, 0.018]) * (1 - lum) ** 2 + np.array([0.016, 0.007, -0.012]) * lum ** 2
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


class MissingImagesError(RuntimeError):
    pass


def _find_image(images_dir: Path | None, name: str | None) -> Path | None:
    if not images_dir or not name:
        return None
    stem = Path(name).stem
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = images_dir / f"{stem}.{ext}"
        if p.exists():
            return p
    return None


def _split_screen(a: Image.Image, b: Image.Image) -> Image.Image:
    """Edit-level split screen: two separate photos side by side with a thin gold divider."""
    half = PW // 2
    out = Image.new("RGB", (PW, PH), (0, 0, 0))
    out.paste(_cover(a, half - 3, PH), (0, 0))
    out.paste(_cover(b, PW - half - 3, PH), (half + 3, 0))
    d = ImageDraw.Draw(out)
    d.rectangle([half - 3, 0, half + 2, PH], fill=(10, 14, 24))
    d.rectangle([half - 1, int(PH * 0.08), half, int(PH * 0.92)], fill=ACCENT)
    return out


def _missing_plate(entry: dict, i: int) -> Image.Image:
    img = procedural_plate(entry["prompt"], entry["section"], seed=i)
    d = ImageDraw.Draw(img)
    msg = f"MISSING IMAGE: {entry.get('file') or f'shot {i}'}"
    d.text((PW // 2 - 500, PH // 2 - 40), msg, font=font(SANS_BOLD, 64), fill=(255, 80, 80),
           stroke_width=3, stroke_fill=(0, 0, 0))
    return img


def load_plates(tl: Timeline, out_dir: Path, images_dir: Path | None,
                allow_missing: bool = False) -> list[Image.Image]:
    """One graded plate per planned shot. Real images are required: a missing one
    raises (listing every missing file) unless allow_missing=True, in which case a
    clearly-labelled placeholder is used for a draft render."""
    plates_dir = out_dir / "plates"
    plates_dir.mkdir(parents=True, exist_ok=True)
    missing = []
    for i, e in enumerate(tl.prompts):
        for name in filter(None, (e.get("file"), e.get("split_with"))):
            if _find_image(images_dir, name) is None:
                missing.append(name)
    if missing and not allow_missing:
        raise MissingImagesError(f"{len(missing)} image(s) missing in {images_dir}: " + ", ".join(missing))
    plates: list[Image.Image] = []
    for i, e in enumerate(tl.prompts):
        p = _find_image(images_dir, e.get("file"))
        q = _find_image(images_dir, e.get("split_with"))
        if p and e.get("split_with") and q:
            src = _grade(_split_screen(Image.open(p).convert("RGB"), Image.open(q).convert("RGB")))
        elif p:
            src = _grade(_cover(Image.open(p).convert("RGB"), PW, PH))
        else:
            src = _missing_plate(e, i)
        log.info("plate %02d: %s", i, p.name if p else "MISSING")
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


ACCENT = (226, 182, 112)      # CS Vault gold
BLUE = (70, 160, 255)         # CS Vault energy blue
NAVY = (4, 10, 24)


def _premult(img: Image.Image) -> np.ndarray:
    a = np.asarray(img.convert("RGBA"), np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a


def render_watermark(opacity: float = 0.62) -> tuple[np.ndarray, int, int]:
    """Small logo + CS VAULT bottom-right. Returns (premultiplied RGBA, x, y)."""
    from src.branding import logo_cutout
    logo = logo_cutout()
    lh = 58
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    f = font(SERIF, 26)
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = int(_tracked_width(tmp, "CS VAULT", f, 3))
    img = Image.new("RGBA", (logo.width + 10 + tw + 8, lh), (0, 0, 0, 0))
    img.alpha_composite(logo, (0, 0))
    d = ImageDraw.Draw(img)
    _tracked(d, (logo.width + 10, lh / 2 - 16), "CS VAULT", f, (*ACCENT, 255), 3)
    arr = _premult(img) * opacity
    return arr, W - img.width - 40, H - lh - 34


DEFAULT_TAGLINE = "Explore the psychology behind everyday human behaviour"


def render_end_screen(tagline: str = DEFAULT_TAGLINE) -> np.ndarray:
    """Opaque end screen: logo, two 'watch next' slots for YouTube end-screen
    elements, subscribe reminder. Returns float32 RGB 0..255."""
    from src.branding import LOGO_STILL, logo_cutout
    bg = Image.open(LOGO_STILL).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(22))
    a = np.asarray(bg, np.float32) * 0.28 + np.array(NAVY, np.float32) * 0.6
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    logo = logo_cutout()
    lh = 250
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.alpha_composite(logo, ((W - logo.width) // 2, 40))
    d = ImageDraw.Draw(img)
    bw, bh, gap = 640, 360, 120
    y = 370
    kf = font(SANS_BOLD, 24)
    for k, x in enumerate(((W - 2 * bw - gap) // 2, (W + gap) // 2)):
        box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(box)
        bd.rounded_rectangle([x - 6, y - 6, x + bw + 6, y + bh + 6], 18, outline=(*BLUE, 160), width=10)
        img.alpha_composite(box.filter(ImageFilter.GaussianBlur(10)))
        d.rounded_rectangle([x, y, x + bw, y + bh], 14, fill=(6, 12, 26, 235), outline=(*ACCENT, 255), width=3)
        label = "WATCH NEXT" if k == 0 else "RECOMMENDED"
        lw = _tracked_width(d, label, kf, 6)
        _tracked(d, (x + (bw - lw) / 2, y + bh / 2 - 14), label, kf, (*ACCENT, 150), 6)
    sf = font(SANS_BOLD, 34)
    txt = "SUBSCRIBE"
    tw = _tracked_width(d, txt, sf, 5)
    px, py, pw, ph = (W - tw) / 2 - 56, 800, tw + 112, 78
    d.rounded_rectangle([px, py, px + pw, py + ph], 39, fill=(*ACCENT, 255))
    _tracked(d, ((W - tw) / 2, py + 19), txt, sf, NAVY, 5)
    tf = font(SANS, 30)
    tag = tagline
    d.text(((W - d.textlength(tag, font=tf)) / 2, 905), tag, font=tf, fill=(236, 230, 218, 230))
    return np.asarray(img.convert("RGB"), np.float32)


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
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).line([(W / 2 - 140, top - 36), (W / 2 + 140, top - 36)], fill=(*BLUE, 200), width=8)
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(8)))
    d.line([(W / 2 - 70, top - 36), (W / 2 + 70, top - 36)], fill=(*ACCENT, 240), width=2)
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
    lines = _wrap(d, text, f, 1300)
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


# Camera moves: (zoom from, zoom to, x from, x to, y from, y to); x/y are fractions of
# the pan room available at that zoom (-1 = left/top edge, +1 = right/bottom edge).
# Consecutive shots always get different moves, and the zoom never exceeds 10 %, so
# faces are only ever scaled uniformly, never stretched.
MOVES = [
    (1.00, 1.10, -0.20, 0.20, 0.00, 0.00),    # push in
    (1.04, 1.04, -0.80, 0.80, 0.10, -0.10),   # pan right
    (1.05, 1.06, 0.00, 0.00, 0.70, -0.70),    # tilt up
    (1.10, 1.00, 0.20, -0.10, -0.20, 0.00),   # pull out
    (1.04, 1.05, 0.80, -0.80, -0.10, 0.10),   # pan left
    (1.00, 1.09, -0.40, 0.30, 0.40, -0.30),   # diagonal push in
    (1.05, 1.05, 0.10, -0.10, -0.60, 0.60),   # tilt down
    (1.09, 1.01, -0.30, 0.30, 0.20, -0.20),   # slow pull out, drifting right
]


def _kenburns(plate: Image.Image, shot: Shot, t: float) -> np.ndarray:
    z0, z1, x0_, x1_, y0_, y1_ = MOVES[shot.variant % len(MOVES)]
    span = shot.end - shot.start + XFADE
    p = (t - shot.start) / span
    p = 0.2 * p + 0.8 * _ease(p)              # eased, but never fully static
    z = z0 + (z1 - z0) * p
    cw, ch = PW / (PLATE_SCALE * z), PH / (PLATE_SCALE * z)
    max_dx, max_dy = (PW - cw) / 2, (PH - ch) / 2
    cx = PW / 2 + (x0_ + (x1_ - x0_) * p) * max_dx
    cy = PH / 2 + (y0_ + (y1_ - y0_) * p) * max_dy
    sx, sy = cw / W, ch / H
    x0, y0 = cx - cw / 2, cy - ch / 2
    frame = plate.transform((W, H), Image.AFFINE, (sx, 0, x0, 0, sy, y0), resample=Image.BILINEAR)
    return np.asarray(frame, np.float32)


def render_video(tl: Timeline, plates: list[Image.Image], audio_path: Path, out_path: Path,
                 fps: int = 24, burn_subs: bool = True, limit: float | None = None,
                 start: float = 0.0) -> Path:
    duration = min(tl.duration, start + limit) if limit else tl.duration
    n_frames = int(duration * fps)
    first = int(start * fps)
    card_cache: dict[int, np.ndarray] = {}
    sub_cache: dict[int, np.ndarray] = {}
    grain_rng = np.random.default_rng(7)
    grain = [grain_rng.normal(0, 2.2, (H, W, 1)).astype(np.float32) for _ in range(6)]
    wm, wm_x, wm_y = render_watermark()
    wm_h, wm_w = wm.shape[:2]
    end_frame = None

    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "pipe:0", "-ss", f"{start:.3f}", "-i", str(audio_path),
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-tune", "film", "-crf", str(BODY_CRF), "-maxrate", BODY_MAXRATE, "-bufsize", "40M",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{duration - start:.3f}",
           "-movflags", "+faststart", str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    shots = tl.shots
    si = 0
    try:
        for fi in range(first, n_frames):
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

            on_card = False
            for ci, card in enumerate(tl.cards):
                if card.kind == "endscreen" and t >= card.start - 1.0:
                    if end_frame is None:
                        end_frame = render_end_screen(card.kicker or DEFAULT_TAGLINE)
                    k = _ease((t - card.start + 1.0) / 1.2)
                    frame = frame * (1 - k) + end_frame * k
                    on_card = True
                    continue
                if card.kind == "card" and card.start <= t < card.start + card.dur:
                    on_card = True
                    k = min((t - card.start) / 0.8, (card.start + card.dur - t) / 0.8, 1.0)
                    k = _ease(k)
                    frame *= 1 - 0.45 * k                       # dim the picture under the card
                    ov = card_cache.get(ci)
                    if ov is None:
                        ov = card_cache[ci] = render_card(card)
                    frame = frame * (1 - ov[..., 3:4] * k) + ov[..., :3] * 255 * k
            if not on_card:
                # CS Vault watermark, bottom-right (fades out under cards)
                reg = frame[wm_y:wm_y + wm_h, wm_x:wm_x + wm_w]
                frame[wm_y:wm_y + wm_h, wm_x:wm_x + wm_w] = reg * (1 - wm[..., 3:4]) + wm[..., :3] * 255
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
            edge = min(t / 1.0, (duration - t) / 1.5, 1.0)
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


def write_srt(path: Path, cues: list[Cue], offset: float = 0.0) -> None:
    rows = []
    for i, c in enumerate(cues, 1):
        nxt = cues[i].start + offset if i < len(cues) else c.end + offset + 1
        end = min(c.end + 0.15 + offset, nxt - 0.02)        # never overlap the next cue
        rows.append(f"{i}\n{_ts(c.start + offset, True)} --> {_ts(end, True)}\n{c.text}\n")
    path.write_text("\n".join(rows), encoding="utf-8")


def youtube_metadata(doc: DocScript, tl: Timeline, offset: float = 0.0,
                     references: list[str] | None = None) -> dict:
    intro = next((s for s in doc.sections if s.kind == "intro"), doc.sections[0])
    hook = next((p for p in intro.paragraphs if p.lower().startswith("today")), intro.paragraphs[-1])
    # The intro is prepended, so every chapter after the first moves by `offset`;
    # the first chapter must stay at 0:00 for YouTube to accept the list.
    marks = [(0.0 if i == 0 else t + offset, name) for i, (t, name) in enumerate(tl.chapters)]
    chapters = "\n".join(f"{_ts(t)} {name}" for t, name in marks)
    sources = []
    for s in doc.sections:
        for p in s.paragraphs:
            m = re.search(r"[Rr]esearch published in (\d{4}) by ([^.]+?) examined", p)
            if m and not references:
                sources.append(f"• {m.group(2)} ({m.group(1)})")
    sources = [f"• {r}" for r in references] if references else sources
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
        "duration_seconds": round(tl.duration + offset, 1),
        "chapters": [{"start": _ts(t), "title": n} for t, n in marks],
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
    try:
        from src.branding import logo_cutout
        logo = logo_cutout()
        logo = logo.resize((int(logo.width * 96 / logo.height), 96), Image.LANCZOS)
        img.alpha_composite(logo, (52, 30))
    except Exception:
        _tracked(d, (72, 62), doc.channel.upper(), font(SANS_BOLD, 30), (*ACCENT, 255), 8)
    img.convert("RGB").save(path, quality=92)


# ═════════════════════════════════════════════════════════════════════════════
# 7. Orchestration
# ═════════════════════════════════════════════════════════════════════════════
def concat_with_intro(intro: Path, body: Path, out: Path, fps: int) -> Path:
    """Intro (fades to black) + documentary (fades up from black), re-encoded to one
    consistent 1920×1080 / yuv420p / 48 kHz stereo stream."""
    fc = (f"[0:v]fps={fps},scale={W}:{H},setsar=1,format=yuv420p[v0];"
          f"[1:v]fps={fps},scale={W}:{H},setsar=1,format=yuv420p[v1];"
          "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];"
          "[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];"
          "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(intro), "-i", str(body), "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-tune", "film",
                    "-crf", "20", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    return out


BODY_CRF, BODY_MAXRATE = 21, "12M"      # body encode; the final master re-encodes from it


def mux_with_intro(intro: Path, body: Path, audio: Path, out: Path, fps: int, dur: float,
                   tail_fade: bool = False, youtube: bool = False) -> Path:
    """Intro pictures + documentary pictures, under one continuous soundtrack (audio covers
    both, so the music runs through the join)."""
    vf = (f"[0:v]fps={fps},scale={W}:{H},setsar=1,format=yuv420p[v0];"
          f"[1:v]fps={fps},scale={W}:{H},setsar=1,format=yuv420p[v1];"
          "[v0][v1]concat=n=2:v=1:a=0[vc]")
    af = "aresample=48000,aformat=channel_layouts=stereo"
    if tail_fade:                    # review samples end on a short fade rather than a hard cut
        vf += f";[vc]fade=t=out:st={dur - 1.2:.3f}:d=1.2[v]"
        af += f",afade=t=out:st={dur - 2.0:.3f}:d=2.0"
    else:
        vf += ";[vc]null[v]"
    base = ["ffmpeg", "-y", "-v", "error", "-i", str(intro), "-i", str(body), "-i", str(audio),
            "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-af", af, "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-tune", "film", "-pix_fmt", "yuv420p"]
    if not youtube:
        subprocess.run(base + ["-crf", "20", "-maxrate", "12M", "-bufsize", "24M", "-c:a", "aac", "-b:a", "192k",
                               "-movflags", "+faststart", str(out)], check=True)
        return out
    # YouTube master: two-pass H.264 High@4.2, 14 Mb/s average (≤16 Mb/s peaks), closed GOP of
    # half the frame rate, AAC-LC 320 kb/s 48 kHz stereo.
    v = ["-profile:v", "high", "-level", "4.2", "-b:v", "14M", "-maxrate", "16M", "-bufsize", "28M",
         "-g", str(fps // 2), "-bf", "2", "-flags", "+cgop", "-sc_threshold", "0"]
    plog = str(out.with_suffix(".x264pass"))
    subprocess.run(base + v + ["-pass", "1", "-passlogfile", plog, "-an", "-f", "mp4", "/dev/null"], check=True)
    subprocess.run(base + v + ["-pass", "2", "-passlogfile", plog, "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                               "-ac", "2", "-movflags", "+faststart", str(out)], check=True)
    for f in out.parent.glob(out.with_suffix(".x264pass").name + "*"):
        f.unlink()
    return out


def media_duration(path: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        str(path)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def load_plan(script_path: Path) -> dict | None:
    p = script_path.with_suffix(".shots.json")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_edit(script_path: Path) -> dict | None:
    """Optional editorial layer (<script>.edit.json): hook, chapter intros, wording
    replacements, end-card text and the music score."""
    p = script_path.with_suffix(".edit.json")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def generate_documentary(script_path: Path, *, out_dir: Path | None = None, engine: str = "auto",
                         voice: str = "jenny", fps: int = 24, music: bool = True,
                         burn_subs: bool = True, images_dir: Path | None = None,
                         preview: float | None = None, preview_start: float = 0.0,
                         intro: Path | None = None,
                         allow_missing: bool = False, sample: bool = False,
                         use_edit: bool = True, audio_only: bool = False) -> dict:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg is required on PATH")
    doc = parse_script(script_path)
    plan = load_plan(script_path)
    edit = load_edit(script_path) if use_edit else None
    slug = script_path.stem
    out_dir = out_dir or (config.GENERATED_DIR / "documentaries" / slug)
    out_dir.mkdir(parents=True, exist_ok=True)
    images_dir = images_dir or (script_path.parent / f"{slug}_images")
    log.info("Documentary: %r — %d sections, plan=%s", doc.title, len(doc.sections), bool(plan))

    narrator = Narrator(engine=engine, voice=voice)
    tl = build_timeline(doc, narrator, cache_dir=out_dir / "tts_cache", plan=plan, edit=edit)
    log.info("Timeline: %s total, %d shots, %d subtitle cues", _ts(tl.duration), len(tl.shots), len(tl.cues))

    peak = np.abs(tl.narration).max() or 1.0
    audio_path = out_dir / "audio_mix.wav"
    # With the edit layer and a long intro, the intro and the film get ONE continuous score:
    # the music starts on the first logo frame and carries straight into the hook.
    lead = 0.0
    want_intro = bool(intro and intro.exists() and (sample or not preview))
    if edit is not None and want_intro and intro.with_suffix(".vo.wav").exists():
        lead = media_duration(intro)
    if edit is not None:
        from src import branding, doc_audio
        L = lead
        narr = doc_audio.resample_mono(tl.narration, tl.sr)
        speech = [(a + L, b + L) for a, b in tl.speech]
        anchors = {k: v + L for k, v in tl.anchors.items()}
        anchors["intro"] = 0.0
        swells = [(a + L, b + L) for a, b in tl.swells]
        hits: list = [h + L for h in tl.hits]
        whooshes: list = [w + L for w in tl.whooshes]
        ramps = []
        if L:
            tm = branding.intro_timing(L)
            vo = doc_audio.decode(intro.with_suffix(".vo.wav"), channels=1)[:, 0]
            head = np.zeros(int(round(L * doc_audio.SR)), np.float32)
            i = int(tm["vo_at"] * doc_audio.SR)
            head[i:i + len(vo)] += vo[: len(head) - i]
            narr = np.concatenate([head, narr])
            # welcome line: a lighter duck (music ≈13 dB under it) so the logo keeps its score
            vo_end = tm["vo_at"] + len(vo) / doc_audio.SR
            speech.insert(0, (tm["vo_at"], vo_end - 0.7, 0.42))      # music returns as the line ends
            hits.insert(0, (tm["reveal"], -17.0))                      # logo reveal impact
            whooshes = [(tm["reveal"], -27.0), (L + 0.1, -30.0)] + [w for w in whooshes if w > L + 3]
            boost = doc_audio.INTRO_BOOST
            ramps = [(0.0, tm["reveal"], 5.0, boost), (tm["reveal"], L - 0.5, boost, boost),
                     (L - 0.5, L + 0.8, boost - 1.5, 2.0)]
        total = L + tl.duration
        concl = anchors.get("conclusion")
        raw = doc_audio.build_mix(
            narr, doc_audio.SR, speech, anchors, swells, hits, whooshes,
            edit.get("music") if music else None, config.BASE_DIR, total,
            crescendo=(concl, anchors.get("end_screen", total)) if concl else None,
            out_dir=out_dir, ramps=ramps)
        doc_audio.write_wav(out_dir / "audio_premix.wav", raw)
        del raw
        m = doc_audio.loudnorm(out_dir / "audio_premix.wav", audio_path)
        log.info("mix loudness before normalisation: %s LUFS, %s dBTP", m["input_i"], m["input_tp"])
        if L:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{L}", "-i", str(audio_path),
                            "-c:a", "pcm_s16le", str(out_dir / "audio_body.wav")], check=True)
    else:
        mix = tl.narration.copy()
        mix *= 0.89 / peak                                         # ≈ -1 dBFS voice peak
        if music:
            mix += ambient_pad(tl.duration, tl.sr, mix)
        write_wav(audio_path, mix, tl.sr)
    body_audio = out_dir / "audio_body.wav" if lead else audio_path
    if audio_only:                   # re-score without re-rendering pictures
        return {"audio": str(audio_path), "lead": lead, "duration": lead + tl.duration}
    write_wav(out_dir / "narration.wav", tl.narration * 0.89 / peak, tl.sr)
    (out_dir / "timeline.json").write_text(json.dumps({
        "duration": round(tl.duration, 2), "anchors": {k: round(v, 2) for k, v in tl.anchors.items()},
        "chapters": [[round(a, 2), b] for a, b in tl.chapters],
        "cards": [[round(c.start, 2), round(c.dur, 2), c.kicker, c.title] for c in tl.cards],
        "shots": [[round(x.start, 2), round(x.end, 2), tl.prompts[x.image_key].get("file"), x.variant % 8]
                  for x in tl.shots]}, indent=1, ensure_ascii=False), encoding="utf-8")

    if sample:                       # review sample: intro + hook + story + Chapter 1 transition
        c1 = tl.anchors.get("chapter_1", 90.0)
        after = [b for a, b in tl.speech if a >= c1]
        preview, preview_start = (after[min(1, len(after) - 1)] if after else c1 + 12) + 3.0, 0.0
    intro_dur = media_duration(intro) if want_intro else 0.0
    write_srt(out_dir / "subtitles.srt", tl.cues + tl.end_cues, offset=intro_dur)

    shotlist = [{"file": e.get("file"), "split_with": e.get("split_with"),
                 "section": doc.sections[e["section"]].title,
                 "start": _ts(next(x.start for x in tl.shots if x.image_key == i) + intro_dur),
                 "prompt": e["prompt"]}
                for i, e in enumerate(tl.prompts)]
    (out_dir / "shotlist.json").write_text(json.dumps(shotlist, indent=2, ensure_ascii=False), encoding="utf-8")

    meta = youtube_metadata(doc, tl, offset=intro_dur, references=(plan or {}).get("references"))
    (out_dir / "youtube.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "description.txt").write_text(meta["description"], encoding="utf-8")
    # Metadata/subtitles are written above; now require the real images.
    plates = load_plates(tl, out_dir, images_dir, allow_missing)
    make_thumbnail(doc, plates[0], out_dir / "thumbnail.jpg")

    def finish(body: Path, final: Path, tail_fade: bool = False) -> Path:
        if lead:                     # one continuous score over intro + film
            mux_with_intro(intro, body, audio_path, final, fps, lead + media_duration(body), tail_fade,
                           youtube=not tail_fade)
        elif intro_dur:
            concat_with_intro(intro, body, final, fps)
        else:
            body.replace(final)
            return final
        body.unlink()
        return final

    if sample:
        body = render_video(tl, plates, body_audio, out_dir / "sample_body.mp4", fps=fps,
                            burn_subs=burn_subs, limit=preview, start=0.0)
        video_path = finish(body, out_dir / "sample.mp4", tail_fade=True)
    elif preview:
        video_path = render_video(tl, plates, body_audio, out_dir / "preview.mp4", fps=fps,
                                  burn_subs=burn_subs, limit=preview, start=preview_start)
    else:
        global BODY_CRF, BODY_MAXRATE
        BODY_CRF, BODY_MAXRATE = 14, "40M"       # near-lossless intermediate for the two-pass master
        body = render_video(tl, plates, body_audio, out_dir / "body.mp4", fps=fps, burn_subs=burn_subs)
        video_path = finish(body, out_dir / "video.mp4")
    log.info("Done → %s", video_path)
    return {"video": str(video_path), "out_dir": str(out_dir), "duration": media_duration(video_path),
            "intro_seconds": intro_dur, "engine": narrator.engine, "chapters": meta["chapters"]}
