"""Deterministic offline engine for tests and dry runs: a soft tone whose
length is proportional to the text (≈ 2.6 words/s at speed 1.0)."""

from __future__ import annotations

import hashlib

import numpy as np

from src.audio.engines.base import Synth


class FakeEngine:
    name = "fake"
    cost = "local-free"
    local = True
    license = "n/a (test engine)"
    description = "Placeholder tones for tests and timing dry-runs (no real speech)."
    version = "1"
    SR = 24000

    def available(self) -> tuple[bool, str]:
        return True, ""

    def voices(self) -> list[str]:
        return ["fake_low", "fake_mid", "fake_high"]

    def synthesize(self, text: str, voice: str, *, speed: float = 1.0, lang: str = "en-us") -> Synth:
        words = max(1, len(text.split()))
        dur = max(0.4, words / 2.6 / max(0.25, speed))
        n = int(dur * self.SR)
        base = 140 + int(hashlib.md5(voice.encode()).hexdigest()[:2], 16)
        t = np.arange(n, dtype=np.float32) / self.SR
        env = np.minimum(1.0, np.minimum(t / 0.03, (dur - t) / 0.05)).clip(0, 1)
        audio = (0.2 * np.sin(2 * np.pi * base * t) * env).astype(np.float32)
        return Synth(audio, self.SR)
