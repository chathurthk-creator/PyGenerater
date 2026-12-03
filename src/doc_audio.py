"""Documentary score and final mix.

Builds the music bed from licensed tracks (see the script's ``.edit.json``),
places it on the timeline with equal-power crossfades, rides its level against
the narration (volume automation, not a compressor), adds a few subtle sound
effects and loudness-normalises the result.

Levels (all relative to the narration's integrated loudness):
  * music under speech  : SPEECH_BELOW dB below the voice   (revised brief: 16–17 dB)
  * music in pauses     : PAUSE_BELOW  dB below the voice   (rises 6 dB when the voice stops)
  * card swells         : SWELL_DB above the pause level    (chapter titles, transitions)
  * logo intro          : up to INTRO_BOOST above the pause level, building into the reveal
While the narrator speaks the music also gets a dynamic EQ dip in the voice's presence band
(≈2.8 kHz) and low-mid body (≈400 Hz), so it can sit louder without masking the words.
Final mix: two-pass EBU R128 loudnorm to TARGET_LUFS, true peak ≤ TARGET_TP.
"""
from __future__ import annotations

import json
import logging
import re
import subprocess
import wave
from dataclasses import dataclass
from pathlib import Path

import numpy as np

log = logging.getLogger(__name__)

SR = 48000
NARRATION_LUFS = -16.0
SPEECH_BELOW = 16.5
PAUSE_BELOW = 10.5
SWELL_DB = 4.5
INTRO_BOOST = 7.0
CRESCENDO_DB = (2.0, 5.0)   # end crescendo: under speech, in pauses
EQ_DIPS = [(2800.0, 0.9, 5.0), (400.0, 1.0, 2.5)]   # (Hz, Q, dB cut while speaking)
ATTACK = 0.35        # music starts dipping this long before a line
RELEASE = 0.9        # and comes back up this long after it
IMPACT_PEAK = -22.0  # dBFS, soft chapter-title impact
SWELL_PEAK = -30.0   # dBFS, reverse whoosh into a moment
TARGET_LUFS = -15.0
TARGET_TP = -1.5     # a little under -1 dBTP so the AAC encode stays below -1


# ─── I/O ─────────────────────────────────────────────────────────────────────
def decode(path: Path, channels: int = 2) -> np.ndarray:
    """Decode any audio file to float32 (n, channels) at 48 kHz."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", str(channels),
                          "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, channels).copy()


def resample_mono(audio: np.ndarray, sr: int) -> np.ndarray:
    """Resample a mono float array to 48 kHz with ffmpeg's resampler."""
    if sr == SR:
        return audio.astype(np.float32)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                          "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                         input=audio.astype(np.float32).tobytes(), check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def write_wav(path: Path, audio: np.ndarray) -> None:
    a = audio if audio.ndim == 2 else audio[:, None]
    pcm = (np.clip(a, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(a.shape[1])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def lufs(audio: np.ndarray) -> float:
    """Integrated loudness (EBU R128, gated) of a float array via ffmpeg."""
    a = audio if audio.ndim == 2 else audio[:, None]
    if not np.any(a):
        return -70.0
    res = subprocess.run(["ffmpeg", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", str(a.shape[1]),
                          "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                         input=a.astype(np.float32).tobytes(), capture_output=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", res.stderr.decode())
    return float(m[-1]) if m else -70.0


def db(x: float) -> float:
    return 10 ** (x / 20)


# ─── automation helpers ──────────────────────────────────────────────────────
CTRL = 100   # control-rate samples per second for gain curves


def _smooth(x: np.ndarray, up: float, down: float) -> np.ndarray:
    """Asymmetric one-pole smoothing at control rate (seconds to ~63 %)."""
    out = np.empty_like(x)
    a_up, a_dn = 1 - np.exp(-1 / (up * CTRL)), 1 - np.exp(-1 / (down * CTRL))
    y = x[0]
    for i, v in enumerate(x):
        y += (v - y) * (a_up if v > y else a_dn)
        out[i] = y
    return out


def _to_audio_rate(curve: np.ndarray, n: int) -> np.ndarray:
    return np.interp(np.arange(n) / SR, np.arange(len(curve)) / CTRL, curve).astype(np.float32)


def _bandpass(x: np.ndarray, f: float, q: float) -> np.ndarray:
    """Second-order band-pass with 0 dB peak gain (ffmpeg biquad). x − k·BP(x) is then a
    peaking cut of 20·log10(1 − k) dB at f, so blending k with the speech envelope gives a
    dynamic EQ without phase-comb artefacts."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                          "-af", f"bandpass=f={f}:width_type=q:width={q}:csg=0", "-f", "f32le", "-"],
                         input=x.astype(np.float32).tobytes(), check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)[: len(x)]


def _event(e, default_db: float) -> tuple[float, float]:
    return (float(e[0]), float(e[1])) if isinstance(e, (tuple, list)) else (float(e), default_db)


# ─── sound effects (synthesised, very low level) ────────────────────────────
def sfx_swell(dur: float = 1.6, seed: int = 1) -> np.ndarray:
    """Soft reverse-whoosh that rises into a moment (opening)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    noise = rng.normal(0, 1, (n, 2)).astype(np.float32)
    spec = np.fft.rfft(noise, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)[:, None]
    spec *= np.exp(-((f - 900) / 1100) ** 2)
    x = np.fft.irfft(spec, n, axis=0).astype(np.float32)
    env = (t / dur) ** 2.2 * np.clip((dur - t) / 0.12, 0, 1)
    return x * env[:, None] / (np.abs(x).max() + 1e-9)


def sfx_impact(dur: float = 3.0, seed: int = 2) -> np.ndarray:
    """Soft cinematic impact: sub thump + gentle airy tail + faint shimmer."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    sub = np.sin(2 * np.pi * (46 + 24 * np.exp(-t * 9)) * t) * np.exp(-t * 2.4)
    air = rng.normal(0, 1, n) * np.exp(-t * 7)
    spec = np.fft.rfft(air)
    f = np.fft.rfftfreq(n, 1 / SR)
    spec *= np.exp(-((f - 3000) / 2500) ** 2)
    air = np.fft.irfft(spec, n)
    shim = sum(np.sin(2 * np.pi * fr * t + k) for k, fr in enumerate((880.0, 1318.5, 1760.0))) * np.exp(-t * 1.6)
    mono = 0.9 * sub + 0.18 * air / (np.abs(air).max() + 1e-9) + 0.05 * shim
    attack = np.clip(t / 0.008, 0, 1)
    mono = (mono * attack).astype(np.float32)
    st = np.stack([mono, np.roll(mono, int(0.004 * SR))], 1)   # tiny stereo offset
    return st / (np.abs(st).max() + 1e-9)


# ─── score ───────────────────────────────────────────────────────────────────
@dataclass
class Placed:
    start: float      # timeline seconds
    end: float        # timeline seconds (crossfade-out finishes here)
    fade_in: float
    fade_out: float
    track: str
    src: float        # source offset in seconds


def place_cues(cues: list[dict], anchors: dict[str, float], lengths: dict[str, float],
               duration: float) -> list[Placed]:
    starts = []
    for c in cues:
        if c["anchor"] not in anchors:
            raise KeyError(f"music cue anchor {c['anchor']!r} not on the timeline ({sorted(anchors)})")
        starts.append(max(0.0, anchors[c["anchor"]] + c.get("offset", 0.0)))
    placed = []
    for i, c in enumerate(cues):
        s = starts[i]
        fade_in = c.get("xfade", 2.0)
        if i + 1 < len(cues):
            nxt_fade = cues[i + 1].get("xfade", 2.0)
            e = starts[i + 1] + nxt_fade
            fade_out = nxt_fade
        else:
            e, fade_out = duration, c.get("fade_out", 5.0)
        e = min(e, s + lengths[c["track"]] - c.get("from", 0.0))   # never run past the file
        placed.append(Placed(s, e, fade_in, fade_out, c["track"], c.get("from", 0.0)))
    return placed


def build_mix(narration: np.ndarray, narr_sr: int, speech: list[tuple[float, float]],
              anchors: dict[str, float], swells: list[tuple[float, float]], hits: list[float],
              whooshes: list[float], music_cfg: dict | None, base: Path, duration: float,
              crescendo: tuple[float, float] | None = None, out_dir: Path | None = None,
              ramps: list[tuple[float, float, float, float]] | None = None) -> np.ndarray:
    """Return the final stereo mix (n, 2) at 48 kHz, loudness-normalised."""
    n = int(round(duration * SR))
    voice = resample_mono(narration, narr_sr)[:n]
    voice = np.pad(voice, (0, n - len(voice)))
    v_lufs = lufs(voice)
    voice *= db(NARRATION_LUFS - v_lufs)
    log.info("narration %.1f LUFS → %.1f LUFS", v_lufs, NARRATION_LUFS)
    mix = np.repeat(voice[:, None], 2, 1)

    music = np.zeros((n, 2), np.float32)
    report = []
    if music_cfg:
        tracks = {k: decode(base / p) for k, p in music_cfg["tracks"].items()}
        lengths = {k: len(v) / SR for k, v in tracks.items()}
        for p in place_cues(music_cfg["cues"], anchors, lengths, duration):
            src = tracks[p.track]
            i0, i1 = int(p.start * SR), min(int(p.end * SR), n)
            s0 = int(p.src * SR)
            seg = src[s0: s0 + (i1 - i0)].copy()
            i1 = i0 + len(seg)
            m = len(seg)
            # normalise the part of the track actually used, so every cue sits at the same level
            seg *= db(NARRATION_LUFS - PAUSE_BELOW - lufs(seg))
            tt = np.arange(m) / SR
            fin = np.sin(0.5 * np.pi * np.clip(tt / max(p.fade_in, 1e-3), 0, 1))           # equal power
            fout = np.cos(0.5 * np.pi * np.clip((tt - (m / SR - p.fade_out)) / max(p.fade_out, 1e-3), 0, 1))
            music[i0:i1] += seg * (fin * fout)[:, None]
            report.append({"track": p.track, "from_s": round(p.src, 2), "start": round(p.start, 2),
                           "end": round(i1 / SR, 2), "fade_in": p.fade_in, "fade_out": p.fade_out})

    # level automation: duck under speech, lift in pauses, swell on cards, builds, crescendo
    ctrl_n = int(duration * CTRL) + 1
    tt_c = np.arange(ctrl_n) / CTRL
    active = np.zeros(ctrl_n, np.float32)       # 1 while anyone speaks (lifts, swells, EQ)
    depth = np.zeros(ctrl_n, np.float32)        # how far to duck (speech entries may give a 3rd value)
    for sp in speech:
        a, b = sp[0], sp[1]
        k = sp[2] if len(sp) > 2 else 1.0
        sl = slice(max(0, int((a - ATTACK) * CTRL)), int((b + RELEASE) * CTRL))
        active[sl] = 1.0
        depth[sl] = np.maximum(depth[sl], k)
    active = _smooth(active, up=0.25, down=0.6)
    depth = _smooth(depth, up=0.25, down=0.6)
    gain_db = -(SPEECH_BELOW - PAUSE_BELOW) * depth
    sw = np.zeros(ctrl_n, np.float32)
    for a, b in swells:
        sw[int(a * CTRL): int(b * CTRL)] = 1.0
    gain_db += SWELL_DB * _smooth(sw, up=1.0, down=1.2) * (1 - active)
    lift = np.zeros(ctrl_n, np.float32)                 # explicit ramps (logo intro build)
    for a, b, d0, d1 in ramps or []:
        m = (tt_c >= a) & (tt_c < b)
        lift[m] += d0 + (d1 - d0) * (tt_c[m] - a) / max(b - a, 1e-3)
    gain_db += _smooth(lift, up=0.3, down=0.8) * (1 - active)
    if crescendo:
        a, b = crescendo
        ramp = np.clip((tt_c - a) / max(b - a, 1e-3), 0, 1)
        gain_db += ramp * (CRESCENDO_DB[0] * active + CRESCENDO_DB[1] * (1 - active))

    # dynamic EQ: carve the voice's bands out of the music only while the narrator speaks
    env = _to_audio_rate(active, n)[:, None]
    carved = music.copy()
    for f, q, cut in EQ_DIPS:
        carved -= (1 - db(-cut)) * env * _bandpass(music, f, q)
    music = carved
    del carved

    music *= _to_audio_rate(10 ** (gain_db / 20), n)[:, None]
    tt = np.arange(n) / SR
    music *= np.clip((duration - tt) / 5.0, 0, 1)[:, None]          # final musical fade-out
    mix += music

    # sound effects, used sparingly
    fx = np.zeros((n, 2), np.float32)
    imp = sfx_impact()
    for e in hits:
        h, lvl = _event(e, IMPACT_PEAK)
        i = int(h * SR)
        k = min(len(imp), n - i)
        if k > 0:
            fx[i:i + k] += imp[:k] * db(lvl)
    sw_fx = sfx_swell()
    for e in whooshes:
        w, lvl = _event(e, SWELL_PEAK)
        i = int((w - len(sw_fx) / SR) * SR)
        i0 = max(i, 0)
        k = min(len(sw_fx) - (i0 - i), n - i0)
        if k > 0:
            fx[i0:i0 + k] += sw_fx[i0 - i: i0 - i + k] * db(lvl)
    mix += fx

    if out_dir:
        (out_dir / "music_cues.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
        np.save(out_dir / "music_gain_db.npy", gain_db)
    return mix


def loudnorm(in_wav: Path, out_wav: Path) -> dict:
    """Two-pass EBU R128 normalisation (linear when possible) → 48 kHz stereo wav."""
    flt = f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11"
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(in_wav), "-af", flt + ":print_format=json",
                        "-f", "null", "-"], capture_output=True, check=True)
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr.decode(), re.S).group(0))
    flt2 = (flt + f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
            f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(in_wav), "-af", flt2, "-ar", str(SR),
                    "-ac", "2", "-c:a", "pcm_s16le", str(out_wav)], check=True)
    return m
