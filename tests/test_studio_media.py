"""Phase 1, steps C–D: images (import + placeholders) and narration (offline, fake voice)."""

from __future__ import annotations

import pytest


@pytest.fixture
def planned(studio_tmp, demo_llm):
    """A project with an approved script and scene prompts."""
    from src.studio import actions, pipeline
    from src.studio.project import Project
    p = Project.create("A radio telescope hears a countdown", genre="sci_fi", minutes=4, llm="fake")
    ctx = pipeline.Context(llm=demo_llm, log=lambda *_: None)
    pipeline.run(p, until="concept", ctx=ctx)
    actions.choose_concept(p, 1)
    pipeline.run(p, until="script", ctx=ctx)
    actions.approve_script(p)
    pipeline.run(p, until="prompts", ctx=ctx)
    return p, ctx


def _img(path, w=1920, h=1080, color=(40, 60, 90)):
    from PIL import Image
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (w, h), color).save(path)
    return path


def test_placeholders_then_import_replaces_them(planned, tmp_path):
    from src.studio import images, pipeline
    p, ctx = planned
    pipeline.run(p, until="images", ctx=ctx)
    assert p.stages["images"].info["placeholders"] == len(p.scenes)
    assert all(s.image.source == "placeholder" for s in p.scenes)
    # import from an outside folder with loose names
    src = tmp_path / "from_gemini"
    _img(src / "01.png")
    _img(src / "scene_2.jpg")
    _img(src / "s3-dish.webp", 1024, 1024)          # small + square → warnings, still used
    _img(src / "notes.png")                         # no number → skipped
    res = images.import_folder(p, src)
    assert len(res["imported"]) == 3 and res["skipped"] == ["notes.png"]
    pipeline.run(p, until="images", ctx=ctx)         # file change → stage re-runs by itself
    info = p.stages["images"].info
    assert info["imported"] == 3 and info["placeholders"] == len(p.scenes) - 3
    assert p.scenes[2].image.source == "imported" and any("s03" in w for w in info["warnings"])


def test_narration_sets_scene_durations_and_caches(planned):
    from src.studio import pipeline
    p, ctx = planned
    pipeline.run(p, until="narration", ctx=ctx)
    st = p.stages["narration"]
    assert st.status == "done", st.error
    assert all(s.duration and s.duration > 1 for s in p.scenes)
    assert st.info["lines_rendered"] > 50 and 150 < st.info["narration_seconds"] < 330
    assert (p.dir / "audio" / "voice" / "s01" / "voice_stem.wav").exists()
    # editing one scene re-renders only that scene's changed sentence
    p.scenes[4].narration = p.scenes[4].narration.replace("one degree", "two degrees")
    pipeline.run(p, until="narration", ctx=ctx)
    assert p.stages["narration"].info["lines_rendered"] == 1


def test_sound_mix_and_subtitles(planned):
    import json
    import re
    from src.audio.wavio import read_wav
    from src.studio import pipeline
    from src.studio.timeline import total_length
    p, ctx = planned
    pipeline.run(p, until="subtitles", ctx=ctx)
    for name in ("sound", "subtitles"):
        assert p.stages[name].status == "done", (name, p.stages[name].error)
    info = json.loads((p.dir / "audio" / "mix.json").read_text())
    assert abs(info["length"] - total_length(p)) < 0.01
    assert not info["missing"], info["missing"]           # every demo tag has a sound
    assert any(s.startswith("music:") for s in info["synthesized"])   # no library in tests
    import wave
    with wave.open(str(p.dir / "audio" / "mix.wav")) as w:
        assert w.getnchannels() == 2 and w.getframerate() == 48000
        assert abs(w.getnframes() / 48000 - (total_length(p) + 0.5)) < 0.1
    for b in ("voice", "music", "sfx", "ambience"):
        assert (p.dir / "audio" / "stems" / f"{b}.wav").exists()
    srt = (p.dir / "render" / "subtitles.srt").read_text()
    times = re.findall(r"(\d\d):(\d\d):(\d\d),(\d{3}) -->", srt)
    secs = [int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000 for h, m, s, ms in times]
    assert secs == sorted(secs) and secs[0] >= p.render.intro_seconds
    assert "Dialogue:" in (p.dir / "render" / "subtitles.ass").read_text()


def test_music_ducks_under_voice():
    import numpy as np
    from src.audio.mixer import SR, Clip, Mix
    m = Mix(length=6)
    tone = np.ones((6 * SR, 2), np.float32) * 0.1
    m.add("music", Clip(tone, 0))
    voice = np.zeros((2 * SR, 2), np.float32)
    voice[:, :] = 0.3 * np.sin(np.linspace(0, 2000, 2 * SR))[:, None]
    m.add("voice", Clip(voice, 2.0))
    _, stems = m.render()
    quiet = np.abs(stems["music"][int(3.5 * SR)]).max()
    loud = np.abs(stems["music"][int(0.5 * SR)]).max()
    assert quiet < loud * 0.45                           # ≈ -10 dB under speech


def test_library_refuses_noncommercial(tmp_path, monkeypatch):
    import json
    from src.audio import library
    monkeypatch.setattr(library, "LIB_DIR", tmp_path)
    (tmp_path / "a.wav").write_bytes(b"x")
    (tmp_path / "library.json").write_text(json.dumps({"music": [
        {"file": "a.wav", "moods": ["tense"], "license": "CC-BY-NC-4.0"},
        {"file": "a.wav", "moods": ["calm"], "license": "CC0"},
        {"file": "missing.wav", "moods": ["calm"], "license": "CC0"}]}))
    lib = library.Library.load()
    assert [e.labels for e in lib.music] == [["calm"]] and len(lib.rejected) == 2


def test_render_short_project_end_to_end(studio_tmp, demo_llm):
    """Full render at a small size: checks sync, transitions, cache reuse."""
    import json
    import subprocess
    from src.studio import actions, pipeline
    from src.studio.project import Project
    from src.studio.timeline import total_length
    p = Project.create("test", genre="sci_fi", minutes=4, llm="fake")
    p.render.width, p.render.height, p.render.fps = 320, 180, 12
    p.render.intro_seconds, p.render.outro_seconds = 1.5, 1.5
    ctx = pipeline.Context(llm=demo_llm, log=lambda *_: None)
    pipeline.run(p, until="concept", ctx=ctx)
    actions.choose_concept(p, 1)
    pipeline.run(p, until="script", ctx=ctx)
    actions.approve_script(p)
    pipeline.run(p, until="scenes", ctx=ctx)
    p.scenes = p.scenes[:3]                       # keep the test fast
    pipeline.run(p, until="render", ctx=ctx)
    st = p.stages["render"]
    assert st.status == "done", st.error
    out = p.dir / "render" / "final.mp4"
    probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                                       "-of", "json", str(out)], capture_output=True, text=True).stdout)
    kinds = {s["codec_type"] for s in probe["streams"]}
    assert kinds == {"video", "audio"}
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    assert (v["width"], v["height"]) == (320, 180)
    assert abs(float(probe["format"]["duration"]) - total_length(p)) < 0.25
    assert st.info["preview_only"] is True        # placeholders → preview, not publishable
    # changing ONE scene's motion re-renders only that clip
    p.scenes[1].motion = "pan_left"
    pipeline.run(p, until="render", ctx=ctx)
    assert p.stages["render"].info["clips_rendered"] == 1


def test_package_has_fiction_notice_sources_and_thumbnail(studio_tmp, demo_llm):
    from src.studio import actions, pipeline
    from src.studio.project import Fact, Project, Source
    p = Project.create("test", genre="event_inspired", minutes=4, llm="fake", kind="event_inspired",
                       sources=[Source(id="src1", url="https://example.org/news", title="Telescope upgrade")],
                       facts=[Fact(id="f1", text="Radio telescopes can detect faint repeating signals.",
                                   source_ids=["src1"], status="verified")])
    ctx = pipeline.Context(llm=demo_llm, log=lambda *_: None)
    pipeline.run(p, until="concept", ctx=ctx)
    actions.choose_concept(p, 1)
    pipeline.run(p, until="script", ctx=ctx)
    p.script.real_facts_used = ["f1"]
    actions.approve_script(p)
    pipeline.run(p, until="images", ctx=ctx)
    from src.studio.package import build_package
    build_package(p, demo_llm)
    d = p.publish.description
    assert "fictional story inspired by real developments" in d.lower()
    assert "https://example.org/news" in d and "(verified" in d
    assert (p.dir / "publish" / "thumbnail.jpg").exists() and (p.dir / "publish" / "metadata.json").exists()
    assert p.publish.made_for_kids is False and p.publish.synthetic_disclosure is True
    assert len(p.publish.titles) == 5 and len(p.publish.shorts_ideas) == 3


def test_publish_approval_requires_real_images(studio_tmp):
    from src.studio import actions
    from src.studio.project import Project, Scene, StageState
    p = Project.create("x", llm="fake")
    p.scenes = [Scene(id="s01", index=0, narration="Hi.")]
    p.scenes[0].image.source = "placeholder"
    with pytest.raises(ValueError, match="render"):
        actions.approve_publish(p)
    p.stages["render"] = StageState(status="done")
    with pytest.raises(ValueError, match="placeholder"):
        actions.approve_publish(p)
    p.scenes[0].image.source = "imported"
    actions.approve_publish(p)
    assert p.publish.approved


def test_overlays_keep_frame_shape_and_light_aware_dust():
    import numpy as np
    from src.studio.overlays import apply
    dark = np.zeros((180, 320, 3), np.uint8)
    out = apply(dark, ["dust", "bokeh", "fog", "flicker", "light_sweep", "interference"], 5, 60, 30)
    assert out.shape == dark.shape and out.dtype == np.uint8
    assert apply(dark, ["dust"], 5, 60, 30).max() == 0        # no light → no visible dust
    bright = np.full((180, 320, 3), 120, np.uint8)
    assert apply(bright, [], 0, 1, 30) is bright              # no layers → untouched
