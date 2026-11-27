"""Phase 1, steps A–B: project file, stage runner, gates, story stages (offline)."""

from __future__ import annotations

import pytest


def _new(studio_tmp, **kw):
    from src.studio.project import Project
    return Project.create("A radio telescope hears a countdown", genre="sci_fi", minutes=4, llm="fake", **kw)


def test_project_roundtrip_and_fact_fiction_schema(studio_tmp):
    from src.studio.project import Fact, Project, Source
    p = _new(studio_tmp, kind="event_inspired", topic="space",
             sources=[Source(id="src1", url="https://example.org/a", title="A")],
             facts=[Fact(id="f1", text="Radio telescopes detect pulsars.", source_ids=["src1"], status="reported")])
    q = Project.load(p.slug)
    assert q.inspiration.kind == "event_inspired" and q.inspiration.facts[0].status.value == "reported"
    assert (q.dir / "images").is_dir() and (q.dir / "render").is_dir()
    # slugs never collide
    assert _new(studio_tmp).slug != p.slug


def test_gates_and_story_stages(studio_tmp, demo_llm):
    from src.studio import actions, pipeline
    p = _new(studio_tmp)
    ctx = pipeline.Context(llm=demo_llm, log=lambda *_: None)
    pipeline.run(p, until="prompts", ctx=ctx)
    assert p.stages["concept"].status == "done" and len(p.concepts) == 3
    assert p.stages["script"].status == "blocked"            # no concept chosen yet
    actions.choose_concept(p, 1)
    pipeline.run(p, until="prompts", ctx=ctx)
    assert p.stages["script"].status == "done" and p.script.words > 400
    assert p.stages["scenes"].status == "blocked"            # script not approved
    actions.approve_script(p)
    pipeline.run(p, until="prompts", ctx=ctx)
    assert p.stages["scenes"].status == "done" and len(p.scenes) == 19
    assert p.stages["prompts"].status == "done"
    assert all("16:9" in s.image.prompt for s in p.scenes)
    assert (p.dir / "images" / "PROMPTS.md").exists()
    # every sentence lands in exactly one scene, in order
    from src.studio.story import split_sentences
    assert " ".join(s.narration for s in p.scenes) == " ".join(split_sentences(p.script.text))


def test_rerun_skips_finished_stages(studio_tmp, demo_llm):
    from src.studio import actions, pipeline
    p = _new(studio_tmp)
    ctx = pipeline.Context(llm=demo_llm, log=lambda *_: None)
    pipeline.run(p, until="concept", ctx=ctx)
    actions.choose_concept(p, 1)
    pipeline.run(p, until="script", ctx=ctx)
    actions.approve_script(p)
    pipeline.run(p, until="prompts", ctx=ctx)
    calls = len(demo_llm.calls)
    pipeline.run(p, until="prompts", ctx=ctx)
    assert len(demo_llm.calls) == calls                      # nothing re-ran
    pipeline.invalidate(p, "scenes")
    pipeline.run(p, until="prompts", ctx=ctx)
    assert len(demo_llm.calls) == calls + 1                  # only scenes re-asked the model


def test_failed_stage_is_recorded_and_resumable(studio_tmp):
    from src.llm import FakeLLM
    from src.studio import pipeline
    p = _new(studio_tmp)
    bad = FakeLLM({"[STUDIO:CONCEPT]": {"concepts": []}})
    pipeline.run(p, until="concept", ctx=pipeline.Context(llm=bad, log=lambda *_: None))
    assert p.stages["concept"].status == "failed" and "no usable concepts" in p.stages["concept"].error


def test_scene_plan_falls_back_when_model_ranges_are_bad(studio_tmp, demo_llm):
    import copy
    from src.llm import FakeLLM
    from src.studio import actions, pipeline
    data = copy.deepcopy(demo_llm.responses)
    data["[STUDIO:SCENES]"]["scenes"][0]["sentences"] = [2, 3]      # broken coverage
    llm = FakeLLM(data)
    p = _new(studio_tmp)
    ctx = pipeline.Context(llm=llm, log=lambda *_: None)
    pipeline.run(p, until="concept", ctx=ctx)
    actions.choose_concept(p, 1)
    pipeline.run(p, until="script", ctx=ctx)
    actions.approve_script(p)
    pipeline.run(p, until="scenes", ctx=ctx)
    assert p.stages["scenes"].status == "done" and len(p.scenes) >= 4


def test_policy_blocks_fiction_framed_as_news_and_real_people(studio_tmp):
    from src.studio import actions
    from src.studio.policy import check_script, errors
    from src.studio.project import Script, Section
    p = _new(studio_tmp)
    s = Script(title="X", sections=[Section(text="Breaking news: this really happened last night.")])
    issues = check_script(p, s, ["Elon Musk"])
    errs = errors(issues)
    assert any("breaking news" in e for e in errs) and any("Elon Musk" in e for e in errs)
    p.script = s
    with pytest.raises(ValueError):
        actions.approve_script(p)
    actions.approve_script(p, force=True)                     # explicit human override
    assert p.script.approved


def test_unverified_facts_cannot_be_used(studio_tmp):
    from src.studio.policy import check_script, errors
    from src.studio.project import Fact, Script, Section
    p = _new(studio_tmp, facts=[Fact(id="f1", text="Something unconfirmed.", status="unverified")])
    s = Script(title="X", sections=[Section(text="A story.")], real_facts_used=["f1", "f9"])
    errs = errors(check_script(p, s))
    assert any("unverified" in e for e in errs) and any("f9" in e for e in errs)


def test_ollama_llm_parses_json_mode():
    from src.llm import OllamaLLM
    seen = {}

    def fake_post(url, body):
        seen.update(url=url, body=body)
        return {"response": '{"ok": true}', "prompt_eval_count": 5, "eval_count": 3}
    r = OllamaLLM(model="llama3.1:8b", http_post=fake_post).complete_json("hi")
    assert r.data == {"ok": True} and r.cost_usd == 0.0
    assert seen["url"].endswith("/api/generate") and seen["body"]["format"] == "json"
