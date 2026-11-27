from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

import numpy as np


@dataclass
class Synth:
    audio: np.ndarray      # mono float32, -1..1
    sample_rate: int

    @property
    def duration(self) -> float:
        return len(self.audio) / float(self.sample_rate)


@runtime_checkable
class TTSEngine(Protocol):
    name: str
    cost: str              # local-free | online-free | paid
    local: bool
    license: str
    description: str
    version: str           # part of the cache key: a model change re-renders lines

    def available(self) -> tuple[bool, str]:
        """(usable now?, reason if not)."""

    def voices(self) -> list[str]:
        ...

    def synthesize(self, text: str, voice: str, *, speed: float = 1.0, lang: str = "en-us") -> Synth:
        ...
