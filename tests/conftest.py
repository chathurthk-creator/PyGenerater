"""Shared fixtures: every test runs in temp folders, offline, with canned LLM output."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


@pytest.fixture
def studio_tmp(tmp_path, monkeypatch):
    """Isolate projects/, the audio cache and audio outputs; voices use the fake engine."""
    from src.audio import settings as aset
    from src.studio import project as proj_mod
    monkeypatch.setattr(proj_mod, "PROJECTS_DIR", tmp_path / "projects")
    monkeypatch.setattr(aset, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(aset, "OUTPUT_DIR", tmp_path / "audio_out")
    for d in ("projects", "cache", "audio_out"):
        (tmp_path / d).mkdir()
    from src.audio.voices import VoiceBook, VoiceProfile
    book = VoiceBook(path=tmp_path / "voices.json")
    book.set(VoiceProfile("narrator", engine="fake", voice="fake_low"))
    monkeypatch.setenv("CSV_VOICEBOOK", str(book.path))
    return tmp_path


@pytest.fixture
def demo_llm():
    from src.llm import FakeLLM
    return FakeLLM(json.loads((ROOT / "examples/studio/demo_llm.json").read_text(encoding="utf-8")))
