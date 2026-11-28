"""Text-to-speech engine registry.

Every engine carries a COST label so the dashboard can show it:
  local-free   — runs on this computer, no account, no fees
  online-free  — free web service (rate limits / terms may change)
  paid         — needs credits (never a default)
"""

from __future__ import annotations

from src.audio.engines.base import TTSEngine, Synth
from src.audio.engines.fake import FakeEngine
from src.audio.engines.indic_parler import IndicParlerEngine
from src.audio.engines.kokoro import KokoroEngine

_REGISTRY: dict[str, type] = {"kokoro": KokoroEngine, "indic_parler": IndicParlerEngine, "fake": FakeEngine}
_INSTANCES: dict[str, TTSEngine] = {}


def get_engine(name: str) -> TTSEngine:
    if name not in _REGISTRY:
        raise KeyError(f"unknown TTS engine {name!r}; available: {sorted(_REGISTRY)}")
    if name not in _INSTANCES:
        _INSTANCES[name] = _REGISTRY[name]()
    return _INSTANCES[name]


def list_engines() -> list[dict]:
    out = []
    for name, cls in _REGISTRY.items():
        out.append({"name": name, "cost": cls.cost, "local": cls.local, "license": cls.license,
                    "description": cls.description})
    return out


__all__ = ["TTSEngine", "Synth", "get_engine", "list_engines"]
