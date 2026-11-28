"""
Multitrack mixer: voice, music, sfx and ambience buses → stereo master.

* every clip has a start time, gain (dB) and fades;
* music and ambience are automatically lowered ("ducked") while the voice
  speaks, with smooth attack/release so it never pumps;
* the master is peak-safe; final loudness (-14 LUFS, YouTube) is set with
  FFmpeg's two-pass loudnorm in `normalize()`.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

SR = 48000
BUSES = ("voice", "music", "sfx", "ambience")


@dataclass
class Clip:
    audio: np.ndarray            # (n, 2) float32 at SR
    start: float                 # seconds
    gain_db: float = 0.0
    fade_in: float = 0.0
    fade_out: float = 0.0
    label: str = ""


@dataclass
class Mix:
    length: float
    buses: dict[str, list[Clip]] = field(default_factory=lambda: {b: [] for b in BUSES})
    duck_db: float = -10.0       # how far music/ambience drop under voice
    mutes: list = field(default_factory=list)   # [(start, end)] music + ambience drop to silence
    attack: float = 0.12
    release: float = 0.7

    def add(self, bus: str, clip: Clip) -> None:
        self.buses[bus].append(clip)

    def _render_bus(self, bus: str) -> np.ndarray:
        n = int(self.length * SR) + 1
        out = np.zeros((n, 2), np.float32)
        for c in self.buses[bus]:
            a = c.audio
            if a.ndim == 1:
                a = np.stack([a, a], 1)
            a = a.astype(np.float32) * (10 ** (c.gain_db / 20))
            m = len(a)
            if c.fade_in > 0:
                k = min(m, int(c.fade_in * SR))
                a[:k] *= np.linspace(0, 1, k)[:, None]
            if c.fade_out > 0:
                k = min(m, int(c.fade_out * SR))
                a[m - k:] *= np.linspace(1, 0, k)[:, None]
            i0 = int(round(c.start * SR))
            if i0 < 0:
                a, i0 = a[-i0:], 0
            j = min(n, i0 + len(a))
            if j > i0:
                out[i0:j] += a[: j - i0]
        return out

    def voice_activity(self, voice: np.ndarray) -> np.ndarray:
        """0..1 per sample: how much the voice is speaking (smoothed)."""
        hop = int(0.01 * SR)
        mono = np.abs(voice).mean(1)
        frames = mono[: len(mono) // hop * hop].reshape(-1, hop).max(1)
        gate = (frames > 0.02).astype(np.float32)
        a_k = 1 - np.exp(-1 / max(1, self.attack / 0.01))
        r_k = 1 - np.exp(-1 / max(1, self.release / 0.01))
        sm = np.zeros_like(gate)
        v = 0.0
        for i, g in enumerate(gate):                 # ~100 frames/sec → fast even for long videos
            v += (a_k if g > v else r_k) * (g - v)
            sm[i] = v
        env = np.repeat(sm, hop)
        return np.pad(env, (0, max(0, len(voice) - len(env))), "edge")[: len(voice)]

    def render(self) -> tuple[np.ndarray, dict[str, np.ndarray]]:
        stems = {b: self._render_bus(b) for b in BUSES}
        act = self.voice_activity(stems["voice"])
        duck = 1 - (1 - 10 ** (self.duck_db / 20)) * act
        stems["music"] *= duck[:, None]
        stems["ambience"] *= (1 - (1 - 10 ** ((self.duck_db * 0.5) / 20)) * act)[:, None]
        if self.mutes:                           # strategic silence before reveals
            env = np.ones(len(act), np.float32)
            for a, b in self.mutes:
                i0, i1 = int(a * SR), int(b * SR)
                r0, r1 = int(0.18 * SR), int(0.06 * SR)
                env[max(0, i0):max(0, i1)] = 0.0
                if i0 - r0 > 0:
                    env[i0 - r0:i0] = np.minimum(env[i0 - r0:i0], np.linspace(1, 0, r0))
                if i1 + r1 < len(env):
                    env[i1:i1 + r1] = np.minimum(env[i1:i1 + r1], np.linspace(0, 1, r1))
            stems["music"] *= env[:, None]
            stems["ambience"] *= env[:, None]
        master = sum(stems.values())
        peak = float(np.max(np.abs(master))) if master.size else 0
        if peak > 0.95:
            master *= 0.95 / peak
        return master.astype(np.float32), stems


def write_stereo(path: Path, audio: np.ndarray, sr: int = SR) -> None:
    import wave
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(audio, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def normalize(src: Path, dst: Path, lufs: float = -14.0, tp: float = -1.5, lra: float = 11.0) -> dict:
    """Two-pass EBU R128 loudness normalisation with FFmpeg."""
    flt = f"loudnorm=I={lufs}:TP={tp}:LRA={lra}"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-af", flt + ":print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, check=True)
    txt = r.stderr[r.stderr.rfind("{"): r.stderr.rfind("}") + 1]
    m = json.loads(txt)
    flt2 = (f"{flt}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
            f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", flt2, "-ar", str(SR), str(dst)],
                   check=True)
    return {"input_lufs": float(m["input_i"]), "target_lufs": lufs}


def upsample_2x(x: np.ndarray) -> np.ndarray:
    """Exact band-limited 24 kHz → 48 kHz (Kokoro output) via FFT zero-padding."""
    n = len(x)
    spec = np.fft.rfft(x)
    out = np.fft.irfft(np.concatenate([spec, np.zeros(n - len(spec) + 1)]), 2 * n) * 2
    return out.astype(np.float32)
