"""
Character voice processing, applied when a line is placed (the cached raw line is never changed).

orca   calm machine: gentle band-limit, a trace of bit-depth grain, a very short metallic room. Subtle on purpose:
       ORCA should sound like an intelligent system, not a robot; the unease comes from the words and the timing.
radio  a voice arriving through the dish from another moment: narrow radio band, light saturation, a faint
       distant echo, static under it and small dropouts.
"""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

import numpy as np

from src.audio.wavio import read_wav, write_wav

CHAINS = {
    # 40-year-old reel-to-reel: rolled-off highs, a little low-mid warmth, gentle tape compression
    "tape": "highpass=f=90,lowpass=f=6800,equalizer=f=220:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.5:g=-1.5,"
            "acompressor=threshold=0.2:ratio=2:attack=10:release=150:makeup=1.3",
    "orca": "highpass=f=120,lowpass=f=7600,acrusher=bits=11:mode=log:aa=1:mix=0.10,"
            "aecho=0.85:0.5:11|23:0.16|0.08,equalizer=f=2600:t=q:w=1.2:g=1.5",
    "radio": "highpass=f=350,lowpass=f=3200,equalizer=f=1500:t=q:w=1:g=3,"
             "acompressor=threshold=0.08:ratio=5:attack=3:release=80:makeup=2,aecho=0.8:0.55:190:0.16",
}


def _ffmpeg(a: np.ndarray, sr: int, chain: str) -> np.ndarray:
    with tempfile.TemporaryDirectory() as td:
        src, dst = Path(td) / "i.wav", Path(td) / "o.wav"
        write_wav(src, a, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", chain, "-ar", str(sr), "-ac", "1",
                        str(dst)], check=True)
        out, _ = read_wav(dst)
    out = out.mean(1) if out.ndim > 1 else out
    return np.pad(out, (0, max(0, len(a) - len(out))))[: len(a)].astype(np.float32)


def apply(a: np.ndarray, sr: int, name: str | None, seed: int = 0) -> np.ndarray:
    if not name or name not in CHAINS:
        return a
    peak = float(np.max(np.abs(a))) + 1e-9
    y = _ffmpeg(a, sr, CHAINS[name])
    if name == "tape":
        rng = np.random.default_rng(seed)
        t = np.arange(len(y)) / sr
        # very subtle wow (0.6 Hz) and flutter (7 Hz): a slowly varying read position, ±1.1 ms
        dev = 0.0009 * np.sin(2 * np.pi * 0.6 * t + rng.uniform(0, 6)) + 0.0002 * np.sin(2 * np.pi * 7.1 * t)
        idx = np.clip(np.arange(len(y)) + dev * sr, 0, len(y) - 1)
        y = np.interp(idx, np.arange(len(y)), y).astype(np.float32)
        y = np.tanh(y / (np.max(np.abs(y)) + 1e-9) * 1.25) * 0.85                     # soft tape saturation
        hiss = rng.standard_normal(len(y)).astype(np.float32)
        spec = np.fft.rfft(hiss); f = np.fft.rfftfreq(len(hiss), 1 / sr)
        spec *= ((f > 1500) & (f < 9000)) * (f / 4000.0) ** 0.5
        hiss = np.fft.irfft(spec, len(hiss)).astype(np.float32)
        y = y + hiss / (np.max(np.abs(hiss)) + 1e-9) * 0.03                           # light hiss, words stay clear
    if name == "radio":
        rng = np.random.default_rng(seed)
        y = np.tanh(y / (np.max(np.abs(y)) + 1e-9) * 1.8) * 0.75                      # light saturation
        t = np.arange(len(y)) / sr
        flutter = 1 - 0.18 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t + rng.uniform(0, 6)))   # slow fading
        for _ in range(max(1, int(len(y) / sr / 1.8))):                                # brief dropouts
            i = int(rng.uniform(0.1, 0.9) * len(y)); w = int(sr * rng.uniform(0.03, 0.07))
            flutter[i:i + w] *= 0.25
        hiss = rng.standard_normal(len(y)).astype(np.float32)
        spec = np.fft.rfft(hiss); f = np.fft.rfftfreq(len(hiss), 1 / sr)
        spec *= ((f > 800) & (f < 6000)); hiss = np.fft.irfft(spec, len(hiss)).astype(np.float32)
        hiss /= np.max(np.abs(hiss)) + 1e-9
        y = y * flutter + hiss * 0.045
    return (y / (np.max(np.abs(y)) + 1e-9) * peak).astype(np.float32)
