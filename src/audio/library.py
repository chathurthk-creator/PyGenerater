"""
Music + SFX library with licence tracking.

Put files under assets/audio/ and describe them in assets/audio/library.json:

{
  "music": [{"file": "music/night_drive.mp3", "title": "Night Drive", "moods": ["mysterious", "tense"],
             "license": "YouTube Audio Library", "source": "https://studio.youtube.com", "attribution": ""}],
  "sfx":   [{"file": "sfx/door_creak_01.wav", "tags": ["door_creak"], "license": "CC0",
             "source": "https://freesound.org/s/12345/", "attribution": ""}]
}

Only licences in ALLOWED are used; anything "NC" (non-commercial) is refused,
because CS Vault is a monetised channel. Entries whose file is missing are
ignored. When nothing fits, synth.py provides a built-in fallback.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from src.audio import settings

ALLOWED = {"cc0", "public domain", "youtube audio library", "cc-by-4.0", "cc-by 4.0", "cc-by",
           "pixabay", "own", "original"}
LIB_DIR = settings.BASE_DIR / "assets" / "audio"


@dataclass
class Entry:
    file: str
    kind: str                     # music | sfx
    labels: list[str]             # moods or tags
    license: str
    title: str = ""
    source: str = ""
    attribution: str = ""

    @property
    def path(self) -> Path:
        return LIB_DIR / self.file

    @property
    def credit(self) -> str:
        if self.attribution:
            return self.attribution
        return f"“{self.title or Path(self.file).stem}” ({self.license})" + (f" — {self.source}" if self.source else "")


def license_ok(lic: str) -> bool:
    low = (lic or "").strip().lower()
    return bool(low) and "nc" not in low.replace("-", " ").split() and "non-commercial" not in low \
        and "noncommercial" not in low and any(low.startswith(a) for a in ALLOWED)


@dataclass
class Library:
    music: list[Entry] = field(default_factory=list)
    sfx: list[Entry] = field(default_factory=list)
    rejected: list[str] = field(default_factory=list)

    @classmethod
    def load(cls, path: Path | None = None) -> "Library":
        path = path or (LIB_DIR / "library.json")
        lib = cls()
        if not path.exists():
            return lib
        raw = json.loads(path.read_text(encoding="utf-8"))
        for kind, key in (("music", "moods"), ("sfx", "tags")):
            for e in raw.get(kind, []):
                ent = Entry(file=e["file"], kind=kind, labels=[x.lower() for x in e.get(key, [])],
                            license=e.get("license", ""), title=e.get("title", ""),
                            source=e.get("source", ""), attribution=e.get("attribution", ""))
                if not license_ok(ent.license):
                    lib.rejected.append(f"{ent.file}: licence '{ent.license}' not allowed")
                elif not ent.path.exists():
                    lib.rejected.append(f"{ent.file}: file missing")
                else:
                    getattr(lib, kind).append(ent)
        return lib

    def pick(self, kind: str, label: str, seed: int = 0) -> Entry | None:
        hits = [e for e in getattr(self, kind) if label.lower() in e.labels]
        return hits[seed % len(hits)] if hits else None


def decode(path: Path, sr: int = 48000) -> np.ndarray:
    """Any audio file → float32 stereo at `sr` (via FFmpeg)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()
