"""
Indic Parler-TTS (AI4Bharat) — Kannada and other Indian languages, ONNX, CPU.

Free and open-source (Apache-2.0), runs locally with onnxruntime: no PyTorch,
no account, no paid API. Model: the verbatim ONNX export of
ai4bharat/indic-parler-tts (naklitechie/indic-parler-tts-ONNX) plus the DAC
44.1 kHz decoder (onnx-community/dac_44khz-ONNX). About 4.6 GB, downloaded once
into data/models/indic-parler/ with `python -m src.audio setup-indic`.

How it works: a text DESCRIPTION of the voice ("Suresh speaks in a deep, low
voice …", encoded by flan-T5) steers a 24-layer decoder that writes 9 parallel
audio-codec streams (MusicGen delay pattern) for the PROMPT (the sentence),
and DAC turns the codes into a waveform.

Voices (recommended Kannada speakers): Suresh (male), Anu (female); also
Chetan, Vidya. A voice id may carry its own description after a "|".

Generation is sampled, so each sentence is checked (length vs. text, runaway
or truncated output, long gaps) and re-rolled with another seed if it looks
wrong. The seed comes from the text, so a cached re-render is reproducible.
"""

from __future__ import annotations

import hashlib
import os
import re
import threading
import time
import urllib.request
from pathlib import Path

import numpy as np

from src.audio import settings
from src.audio.engines.base import Synth

REPO = "naklitechie/indic-parler-tts-ONNX"
DAC_REPO = "onnx-community/dac_44khz-ONNX"
T5_REPO = "google/flan-t5-large"
FILES = {
    "config.json": REPO, "generation_config.json": REPO, "tokenizer.json": REPO, "tokenizer_config.json": REPO,
    "NOTICE.md": REPO, "README.md": REPO,
    "text_encoder.onnx": REPO, "text_encoder.onnx.data": REPO,
    "decoder_model.onnx": REPO, "decoder_model.onnx.data": REPO,
    "decoder_with_past_model.onnx": REPO, "decoder_with_past_model.onnx.data": REPO,
    "t5_tokenizer.json": (T5_REPO, "tokenizer.json"),
    "dac/decoder_model.onnx": (DAC_REPO, "onnx/decoder_model.onnx"),
    "dac/config.json": (DAC_REPO, "config.json"),
}
VOICES = ["Suresh", "Anu", "Chetan", "Vidya"]
# Measured reference for each narrator (median pitch Hz, median spectral centroid Hz) with the STYLE
# description. Each take is compared with it so the voice stays the same from sentence to sentence.
VOICE_REF = {"Suresh": (138.0, 1430.0)}
TARGET_DB = -24.0
TIMBRE_DIR = settings.BASE_DIR / "assets" / "voices"     # indic_parler_<Voice>.json: the narrator's spectral fingerprint
MEL_N, MEL_LO, MEL_HI = 40, 80.0, 7600.0             # every sentence is levelled to the same speech loudness (dBFS RMS)
SR_MODEL, SR_OUT = 44100, 24000
FRAME_RATE = 86.13            # DAC 44.1 kHz: 512 samples per codec frame
BOS, EOS = 1025, 1024
NCB = 9

# A storyteller for suspense / psychological horror; clear and close-up so it sits on top of the mix.
STYLE = ("{name} speaks in a deep, low-pitched and calm voice with a serious, suspenseful and slightly "
         "expressive tone, at a {pace} pace, like a storyteller narrating a mystery. The recording is of "
         "very high quality, with the speaker's voice sounding clear and very close up, with no background noise.")


def _pace(speed: float) -> str:
    for lim, word in ((0.9, "slow"), (0.97, "slightly slow"), (1.03, "moderate"), (1.09, "slightly fast")):
        if speed < lim:
            return word
    return "fast"


def _clean(text: str) -> str:
    t = text.replace("‌", "").replace("‍", "")          # ZWNJ/ZWJ only matter for display
    t = re.sub(r"[“”\"‘’]", "", t).replace("…", ".").replace("—", ", ").replace("–", ", ")
    t = re.sub(r"\s+", " ", t).strip()
    return t if t.endswith((".", "?", "!")) else t + "."


def _resample(x: np.ndarray, sr_in: int, sr_out: int) -> np.ndarray:
    """Band-limited resampling by FFT (fine for sentence-length clips)."""
    n_out = int(round(len(x) * sr_out / sr_in))
    spec = np.fft.rfft(x)
    k = n_out // 2 + 1
    spec = spec[:k] if len(spec) >= k else np.concatenate([spec, np.zeros(k - len(spec), spec.dtype)])
    return (np.fft.irfft(spec, n_out) * (n_out / len(x))).astype(np.float32)


def voice_stats(a: np.ndarray, sr: int) -> dict:
    """Median pitch, median brightness (spectral centroid) and speech level of one take."""
    a = a.astype(np.float64)
    hop, win = int(0.01 * sr), int(0.04 * sr)
    if len(a) < win * 3:
        return {"f0": 0.0, "cent": 0.0, "lvl": -99.0, "voiced": 0}
    idx = range(0, len(a) - win, hop)
    rms = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in idx])
    gate = max(1e-4, np.percentile(rms, 90) * 0.25)
    lo, hi = int(sr / 300), int(sr / 65)
    f0s, cents, speech = [], [], []
    win_fn = np.hanning(win)
    freqs = np.fft.rfftfreq(win, 1 / sr)
    for i, r in zip(idx, rms):
        if r <= gate:
            continue
        f = a[i:i + win] - a[i:i + win].mean()
        speech.append(a[i:i + hop])
        ac = np.correlate(f, f, "full")[win - 1:]
        if ac[0] > 0:
            k = lo + int(np.argmax(ac[lo:hi]))
            if ac[k] / ac[0] > 0.45:
                f0s.append(sr / k)
        sp = np.abs(np.fft.rfft(f * win_fn))
        cents.append(float((sp * freqs).sum() / (sp.sum() + 1e-9)))
    v = np.concatenate(speech) if speech else a
    return {"f0": float(np.median(f0s)) if f0s else 0.0, "cent": float(np.median(cents)) if cents else 0.0,
            "lvl": float(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9)), "voiced": len(f0s)}


def _mel_edges(sr: int) -> np.ndarray:
    mel = lambda x: 2595 * np.log10(1 + x / 700)
    return 700 * (10 ** (np.linspace(mel(MEL_LO), mel(MEL_HI), MEL_N + 2) / 2595) - 1)


def mel_profile(a: np.ndarray, sr: int) -> np.ndarray | None:
    """Level-independent spectral fingerprint of the voice (dB per mel band, mean removed)."""
    a = a.astype(np.float64)
    win, hop = 1024, 256
    if len(a) < win * 4:
        return None
    frames = np.lib.stride_tricks.sliding_window_view(a, win)[::hop]
    rms = np.sqrt((frames ** 2).mean(1))
    keep = rms > np.percentile(rms, 90) * 0.3
    if keep.sum() < 5:
        return None
    P = (np.abs(np.fft.rfft(frames[keep] * np.hanning(win), axis=1)) ** 2).mean(0)
    f = np.fft.rfftfreq(win, 1 / sr)
    e = _mel_edges(sr)
    bands = np.array([P[(f >= e[i]) & (f < e[i + 2])].mean() for i in range(MEL_N)])
    db = 10 * np.log10(bands + 1e-12)
    return db - db.mean()


def load_timbre(voice: str) -> np.ndarray | None:
    import json
    f = TIMBRE_DIR / f"indic_parler_{voice}.json"
    return np.array(json.loads(f.read_text())["mel_db"]) if f.exists() else None


def match_texture(a: np.ndarray, sr: int, ref: np.ndarray, max_db: float = 4.0, amount: float = 0.7) -> np.ndarray:
    """Gentle zero-phase EQ that pulls a take's spectral shape toward the narrator's fingerprint
    (same 'microphone and room' on every sentence). Capped at ±max_db."""
    prof = mel_profile(a, sr)
    if prof is None:
        return a
    corr = np.clip(ref - prof, -max_db, max_db) * amount
    corr = np.convolve(np.pad(corr, 1, mode="edge"), np.ones(3) / 3, "valid")     # smooth across bands
    e = _mel_edges(sr)
    centers = e[1:-1]
    spec = np.fft.rfft(a.astype(np.float64))
    f = np.fft.rfftfreq(len(a), 1 / sr)
    gain_db = np.interp(f, centers, corr, left=corr[0], right=corr[-1])
    return np.fft.irfft(spec * 10 ** (gain_db / 20), len(a)).astype(np.float32)


def timbre_distance(a: np.ndarray, sr: int, ref: np.ndarray | None) -> float:
    if ref is None:
        return 0.0
    prof = mel_profile(a, sr)
    return 0.0 if prof is None else float(np.sqrt(np.mean((prof - ref) ** 2)))


def voice_distance(st: dict, ref: tuple[float, float] | None, timbre_db: float = 0.0) -> tuple[float, list[str]]:
    """0 = sounds like the reference narrator; ≥ 1 = drifted (pitch or tone)."""
    if not ref or not st["f0"] or not st["cent"]:
        return 0.0, []
    semis = 12 * np.log2(st["f0"] / ref[0])
    bright = st["cent"] / ref[1] - 1
    short = st["voiced"] < 40                     # one or two words: pitch is less reliable
    tol_st, tol_b = (3.0, 0.30) if short else (1.6, 0.20)
    tol_t = 5.0 if short else 3.8                  # dB RMS across bands (median take ≈ 3.6 before matching)
    d = max(abs(semis) / tol_st, abs(bright) / tol_b, timbre_db / tol_t)
    notes = []
    if timbre_db > tol_t:
        notes.append(f"voice texture {timbre_db:.1f} dB off the narrator")
    if abs(semis) > tol_st:
        notes.append(f"pitch {semis:+.1f} st off the narrator")
    if abs(bright) > tol_b:
        notes.append(f"tone {bright * 100:+.0f}% off the narrator")
    return float(d), notes


def _letters(text: str) -> int:
    """Spoken-length proxy: count base characters (vowel signs and viramas don't add a syllable)."""
    import unicodedata
    return sum(1 for c in text if c.isalpha() and unicodedata.category(c) not in ("Mn", "Mc"))


class IndicParlerEngine:
    name = "indic_parler"
    cost = "local-free"
    local = True
    license = "Apache-2.0"
    description = "AI4Bharat Indic Parler-TTS (ONNX): natural Kannada and 20 other Indian languages, CPU."
    version = "indic-parler-onnx-fp32-v3-consistent"

    def __init__(self, models_dir: Path | None = None):
        self.dir = (models_dir or settings.MODELS_DIR) / "indic-parler"
        self._s = None
        self._lock = threading.Lock()
        self.top_k, self.temperature = 50, 1.0
        self.last_info: dict = {}

    # ── setup ────────────────────────────────────────────────────────────────
    def available(self) -> tuple[bool, str]:
        try:
            import onnxruntime  # noqa: F401
            import tokenizers  # noqa: F401
        except Exception:
            return False, "packages missing: pip install onnxruntime tokenizers"
        missing = [f for f in FILES if not (self.dir / f).exists()]
        if missing:
            return False, f"model not downloaded (run: python -m src.audio setup-indic) → missing {missing[:3]}"
        return True, ""

    def voices(self) -> list[str]:
        return list(VOICES)

    def ensure_model(self, log=print) -> None:
        for f, src in FILES.items():
            dest = self.dir / f
            if dest.exists():
                continue
            repo, path = (src, f) if isinstance(src, str) else src
            url = f"{settings.HF_BASE}/{repo}/resolve/main/{path}"
            log(f"  downloading {f} …")
            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp = dest.with_suffix(dest.suffix + ".part")
            with urllib.request.urlopen(url, timeout=300) as r, open(tmp, "wb") as fh:
                while chunk := r.read(1 << 22):
                    fh.write(chunk)
            tmp.replace(dest)

    def _load(self):
        with self._lock:
            if self._s is None:
                import onnxruntime as ort
                from tokenizers import Tokenizer
                ok, why = self.available()
                if not ok:
                    raise RuntimeError(why)
                so = ort.SessionOptions()
                so.intra_op_num_threads = int(os.getenv("CSV_TTS_THREADS", "0")) or (os.cpu_count() or 4)
                so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
                mk = lambda f: ort.InferenceSession(str(self.dir / f), so, providers=["CPUExecutionProvider"])
                self._s = {
                    "enc": mk("text_encoder.onnx"), "dec0": mk("decoder_model.onnx"),
                    "dec": mk("decoder_with_past_model.onnx"), "dac": mk("dac/decoder_model.onnx"),
                    "tok": Tokenizer.from_file(str(self.dir / "tokenizer.json")),
                    "t5": Tokenizer.from_file(str(self.dir / "t5_tokenizer.json")),
                }
                self._enc_cache: dict[str, np.ndarray] = {}
            return self._s

    # ── generation ───────────────────────────────────────────────────────────
    def _describe(self, voice: str, speed: float) -> str:
        if "|" in voice:
            return voice.split("|", 1)[1].strip()
        return STYLE.format(name=voice or "Suresh", pace=_pace(speed))

    def _encode_description(self, desc: str) -> np.ndarray:
        s = self._load()
        if desc not in self._enc_cache:
            ids = np.array([s["t5"].encode(desc).ids], np.int64)
            self._enc_cache[desc] = s["enc"].run(None, {"input_ids": ids, "attention_mask": np.ones_like(ids)})[0]
        return self._enc_cache[desc]

    def _sample(self, logits: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        lg = logits.astype(np.float64)[:, : EOS + 1] / self.temperature    # never sample BOS/unused ids
        k = min(self.top_k, lg.shape[1])
        idx = np.argpartition(-lg, k - 1, axis=1)[:, :k]
        top = np.take_along_axis(lg, idx, 1)
        pr = np.exp(top - top.max(1, keepdims=True))
        pr /= pr.sum(1, keepdims=True)
        pick = np.array([rng.choice(k, p=row) for row in pr])
        return idx[np.arange(len(idx)), pick]

    def _generate_codes(self, text: str, desc: str, seed: int, max_frames: int) -> np.ndarray:
        s = self._load()
        rng = np.random.default_rng(seed)
        enc = self._encode_description(desc)
        enc_mask = np.ones(enc.shape[:2], np.int64)
        prompt = np.array([s["tok"].encode(text).ids], np.int64)
        P = prompt.shape[1]
        out = s["dec0"].run(None, {
            "codec_input_ids": np.full((1, NCB, 1), BOS, np.int64), "prompt_input_ids": prompt,
            "prompt_attention_mask": np.ones_like(prompt), "encoder_hidden_states": enc,
            "encoder_attention_mask": enc_mask})
        names = [o.name for o in s["dec0"].get_outputs()]
        past = {n.replace("present.", "past_key_values."): v for n, v in zip(names[1:], out[1:])}
        logits = out[0][:, -1, :]
        seq = [np.full(NCB, BOS, np.int64)]           # position 0: all BOS
        done = np.zeros(NCB, bool)
        eos0 = None
        dnames = [o.name for o in s["dec"].get_outputs()]
        for t in range(1, max_frames + NCB + 1):
            tok = self._sample(logits, rng)
            for k in range(NCB):
                if t <= k:
                    tok[k] = BOS                       # delay pattern: codebook k starts k steps late
                elif done[k] or (eos0 is not None and t >= eos0 + k):
                    tok[k] = EOS
                    done[k] = True
                elif tok[k] == EOS:
                    done[k] = True
            if eos0 is None and done[0]:
                eos0 = t
            seq.append(tok)
            if done.all():
                break
            o = s["dec"].run(None, {
                "codec_input_ids": tok.reshape(1, NCB, 1), "attention_mask": np.ones((1, P + t + 1), np.int64),
                "encoder_attention_mask": enc_mask, "cache_position": np.array([P + t], np.int64), **past})
            logits = o[0][:, -1, :]
            past = {n.replace("present.", "past_key_values."): v for n, v in zip(dnames[1:], o[1:])}
        seq = np.stack(seq, 1)                          # (9, T)
        T = seq.shape[1]
        n = max(0, min((eos0 or T) - 1, T - NCB))
        codes = np.clip(np.stack([seq[k, k + 1: k + 1 + n] for k in range(NCB)]), 0, EOS - 1)
        self.last_info["finished"] = eos0 is not None
        return codes

    def _decode(self, codes: np.ndarray) -> np.ndarray:
        s = self._load()
        if codes.shape[1] == 0:
            return np.zeros(0, np.float32)
        a = s["dac"].run(None, {"audio_codes": codes[None].astype(np.int64)})[0]
        return a.reshape(-1).astype(np.float32)

    @staticmethod
    def check(audio: np.ndarray, sr: int, text: str) -> list[str]:
        """Problems with one generated sentence (empty = looks fine)."""
        issues = []
        dur = len(audio) / sr
        n = max(1, _letters(text))
        expect = 0.33 + n * 0.085                       # ≈ 11–12 base letters per second of Kannada narration
        if dur < expect * 0.45:
            issues.append(f"too short ({dur:.1f}s, expected ~{expect:.1f}s)")
        if dur > expect * 2.1 + 1.0:
            issues.append(f"too long ({dur:.1f}s, expected ~{expect:.1f}s)")
        hop = int(0.02 * sr)
        if len(audio) > hop * 10:
            env = np.abs(audio[: len(audio) // hop * hop]).reshape(-1, hop).max(1)
            loud = env > max(0.02, env.max() * 0.06)
            idx = np.where(loud)[0]
            if idx.size:
                gaps = np.diff(idx) * 0.02
                if gaps.size and gaps.max() > 1.1:
                    issues.append(f"long gap inside the sentence ({gaps.max():.1f}s)")
            else:
                issues.append("silent")
        return issues

    def synthesize(self, text: str, voice: str, *, speed: float = 1.0, lang: str = "kn") -> Synth:
        clean = _clean(text)
        desc = self._describe(voice, speed)
        n = max(1, _letters(clean))
        max_frames = int(FRAME_RATE * (2.5 + n * 0.2)) + 40
        base = int(hashlib.sha256(f"{clean}|{desc}".encode()).hexdigest()[:8], 16)
        ref = None if "|" in voice else VOICE_REF.get(voice)
        timbre = None if "|" in voice else load_timbre(voice)
        best, best_score = None, None
        t0 = time.time()
        for attempt in range(int(os.getenv("CSV_TTS_TRIES", "6"))):
            codes = self._generate_codes(clean, desc, base + attempt * 7919, max_frames)
            a = self._decode(codes)
            issues = self.check(a, SR_MODEL, clean)
            if not self.last_info.get("finished"):
                issues.append("did not finish")
            a24 = _resample(a, SR_MODEL, SR_OUT)                       # same rate the references were measured at
            st = voice_stats(a24, SR_OUT)
            dist, notes = voice_distance(st, ref, timbre_distance(a24, SR_OUT, timbre))
            score = len(issues) * 10 + dist          # broken takes lose first, then the furthest from the narrator
            if best is None or score < best_score:
                best, best_score = (a, issues + notes, attempt, st, dist), score
            if not issues and dist <= 1.0:
                break
        a, issues, attempt, st, dist = best
        a = _resample(a, SR_MODEL, SR_OUT)
        if timbre is not None:                       # same voice texture on every sentence
            a = match_texture(a, SR_OUT, timbre)
            st = voice_stats(a, SR_OUT)
        if st["lvl"] > -90:                         # same speech loudness for every sentence
            a = a * (10 ** ((TARGET_DB - st["lvl"]) / 20))
        peak = float(np.max(np.abs(a))) if a.size else 0.0
        if peak > 0.98:
            a = a * (0.98 / peak)
        self.last_info = {"attempts": attempt + 1, "issues": issues, "seconds": round(time.time() - t0, 1),
                          "audio_seconds": round(len(a) / SR_OUT, 2), "voice_distance": round(dist, 2),
                          "f0": round(st["f0"], 1), "brightness": round(st["cent"]),
                          "timbre_db_after_match": round(timbre_distance(a, SR_OUT, timbre), 2)}
        return Synth(audio=a.astype(np.float32), sample_rate=SR_OUT)
