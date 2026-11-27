"""Offline tests for the audio foundation (no network, no model download).

    pytest tests/test_audio_foundation.py -q
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


@pytest.fixture(autouse=True)
def _isolated_dirs(tmp_path, monkeypatch):
    """Point every audio output/cache dir at a temp folder."""
    from src.audio import settings
    monkeypatch.setattr(settings, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(settings, "OUTPUT_DIR", tmp_path / "out")
    (tmp_path / "cache").mkdir()
    (tmp_path / "out").mkdir()
    yield


def _book(tmp_path):
    from src.audio.voices import VoiceBook, VoiceProfile
    book = VoiceBook(path=tmp_path / "voices.json")
    book.set(VoiceProfile("narrator", engine="fake", voice="fake_low"))
    book.set(VoiceProfile("hero", engine="fake", voice="fake_high"))
    return book


def _episode(**scene_kw):
    from src.audio.timeline import Episode
    scene = {"id": "s1", "lines": [
        {"kind": "narration", "speaker": "narrator", "text": "Late at night the screens were glowing."},
        {"kind": "dialogue", "speaker": "hero", "text": "What is that?", "emotion": "surprised"},
    ]}
    scene.update(scene_kw)
    return Episode.model_validate({"id": "ep_test", "scenes": [scene]})


# ── timeline schema ──────────────────────────────────────────────────────────
def test_example_timeline_is_valid():
    from src.audio.timeline import load_episode
    ep = load_episode(ROOT / "examples/audio/hero_intro.timeline.json")
    assert len(ep.scenes) == 5
    assert ep.scenes[0].lines[0].id == "s1_workspace.L1"


def test_line_ids_auto_and_unique():
    from src.audio.timeline import Episode
    ep = _episode()
    assert [ln.id for ln in ep.scenes[0].lines] == ["s1.L1", "s1.L2"]
    with pytest.raises(ValueError):
        Episode.model_validate({"id": "e", "scenes": [{"id": "a", "lines": []}, {"id": "a", "lines": []}]})


def test_rejects_cues_after_scene_end_and_empty_text():
    from src.audio.timeline import Episode
    with pytest.raises(ValueError):
        Episode.model_validate({"id": "e", "scenes": [{"id": "a", "duration": 3,
                                                        "sfx": [{"tag": "boom", "at": 5}]}]})
    with pytest.raises(ValueError):
        Episode.model_validate({"id": "e", "scenes": [{"id": "a", "lines": [{"text": "   "}]}]})
    with pytest.raises(ValueError):
        Episode.model_validate({"id": "e", "scenes": [{"id": "a", "sfx": [{"at": 1}]}]})


def test_auto_placement_and_explicit_starts():
    from src.audio.timeline import place_lines
    ep = _episode()
    sc = ep.scenes[0]
    sc.lines[1].start = 5.0
    spans = place_lines(sc, {"s1.L1": 2.0, "s1.L2": 1.0})
    assert spans[0]["start"] == sc.lead_in and spans[0]["end"] == sc.lead_in + 2.0
    assert spans[1]["start"] == 5.0
    sc.lines[1].start = None
    spans = place_lines(sc, {"s1.L1": 2.0, "s1.L2": 1.0})
    assert spans[1]["start"] == pytest.approx(sc.lead_in + 2.0 + sc.lines[0].gap_after)


def test_overlap_warnings_for_important_sfx_and_voices():
    from src.audio.timeline import check_scene, place_lines
    ep = _episode(sfx=[{"tag": "portal_open", "at": 1.0, "priority": "important", "duration": 0.5},
                       {"tag": "beep", "at": 1.0}])
    sc = ep.scenes[0]
    sc.lines[1].start = 1.5                     # overlaps line 1 (0.4–2.4)
    spans = place_lines(sc, {"s1.L1": 2.0, "s1.L2": 1.0})
    w = check_scene(sc, spans)
    assert any("portal_open" in x and "nearest clear spot" in x for x in w)
    assert not any("'beep'" in x for x in w)     # normal-priority sfx never warns
    assert any("still speaking" in x for x in w)


# ── voices + emotions ────────────────────────────────────────────────────────
def test_emotion_punctuation_keeps_words():
    from src.audio.timeline import Emotion
    from src.audio.voices import styled_text
    assert styled_text("What is that.", Emotion.curious) == "What is that?"
    assert styled_text("Wow!", Emotion.sad) == "Wow!"
    assert styled_text("I see", Emotion.neutral) == "I see"


def test_unknown_speaker_is_a_clear_error(tmp_path):
    book = _book(tmp_path)
    with pytest.raises(KeyError, match="voice-set"):
        book.get("villain")


# ── rendering, cache, per-line regeneration ──────────────────────────────────
def test_scene_render_writes_stem_lines_manifest(tmp_path):
    from src.audio.lines import render_scene_voice
    from src.audio.wavio import read_wav
    ep = _episode()
    book = _book(tmp_path)
    m = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "out", progress=lambda *_: None)
    out = tmp_path / "out" / "ep_test" / "s1"
    assert (out / "lines" / "s1.L1.wav").exists() and (out / "lines" / "s1.L2.wav").exists()
    stem, sr = read_wav(out / "voice_stem.wav")
    assert abs(len(stem) / sr - m["length"]) < 0.01
    assert json.loads((out / "voice_manifest.json").read_text())["stats"]["rendered"] == 2


def test_cache_reuses_lines_and_only_changed_line_rerenders(tmp_path):
    from src.audio.lines import render_scene_voice
    ep = _episode()
    book = _book(tmp_path)
    quiet = lambda *_: None
    render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "out", progress=quiet)
    m2 = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "out", progress=quiet)
    assert m2["stats"] == {**m2["stats"], "rendered": 0, "cached": 2}
    ep.scenes[0].lines[1].text = "What on earth is that?"
    m3 = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "out", progress=quiet)
    assert (m3["stats"]["rendered"], m3["stats"]["cached"]) == (1, 1)
    m4 = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "out", progress=quiet,
                            only_lines={"s1.L1"})
    assert (m4["stats"]["rendered"], m4["stats"]["cached"]) == (1, 1)


def test_repeat_renders_are_stable(tmp_path):
    """Rendering twice must give identical timing (no accumulating pauses)."""
    from src.audio.lines import render_scene_voice
    ep = _episode()
    ep.scenes[0].lines[0].emotion = "sad"
    book = _book(tmp_path)
    a = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "o", progress=lambda *_: None)
    b = render_scene_voice(ep, ep.scenes[0], book=book, out_root=tmp_path / "o", progress=lambda *_: None)
    assert a["lines"] == b["lines"] and a["length"] == b["length"]


def test_engine_registry_cost_labels():
    from src.audio.engines import list_engines
    names = {e["name"]: e for e in list_engines()}
    assert names["kokoro"]["cost"] == "local-free" and names["kokoro"]["license"] == "Apache-2.0"


def test_hardware_report_runs_offline_safely():
    from src.audio import hardware
    rep = {"cpu": hardware.cpu_info(), "ram": hardware.ram_info(), "gpus": hardware.gpu_info(),
           "software": hardware.software_info(), "network": {}}
    assert rep["cpu"]["threads"] and "python" in rep["software"]
    assert isinstance(hardware.verdict(rep), list)
