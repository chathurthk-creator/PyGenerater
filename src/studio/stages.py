"""
The production stages, registered in pipeline order.

concept → script ⟂approve → scenes → prompts → images → narration → sound
        → subtitles → render → package   (then human review; no upload in Phase 1)
"""

from __future__ import annotations

from src.studio.pipeline import stage
from src.studio.policy import errors
from src.studio.project import Project


def _facts(p: Project):
    return [f.model_dump() for f in p.inspiration.facts]


# ── 1. concept ───────────────────────────────────────────────────────────────
@stage("concept", description="pitch 3 original concepts",
       inputs=lambda p: [p.inspiration.idea, p.genre, p.target_minutes, _facts(p)])
def _concept(p: Project, ctx):
    from src.studio.story import make_concepts
    p.concepts = make_concepts(p, ctx.get_llm(p))
    if p.chosen_concept not in {c.id for c in p.concepts}:
        p.chosen_concept = None
    return {"concepts": len(p.concepts)}


# ── 2. script ────────────────────────────────────────────────────────────────
def _need_concept(p: Project):
    if not p.chosen_concept:
        return f"choose a concept first: python -m src.studio choose {p.slug} <1-{len(p.concepts) or 3}>"
    return None


@stage("script", description="write the narration script", gate=_need_concept,
       inputs=lambda p: [p.concept().model_dump() if p.concept() else None, p.target_minutes, p.genre, _facts(p)])
def _script(p: Project, ctx):
    from src.studio.story import write_script
    script, issues = write_script(p, ctx.get_llm(p))
    p.script = script                    # always a fresh draft → must be re-approved
    return {"words": script.words, "issues": [f"{s}: {m}" for s, m in issues],
            "errors": len(errors(issues))}


# ── 3. scenes ────────────────────────────────────────────────────────────────
def _need_approval(p: Project):
    if not p.script:
        return "no script yet"
    if not p.script.approved:
        return f"review the script, then: python -m src.studio approve-script {p.slug}"
    return None


@stage("scenes", description="split into scenes + design the visual style", gate=_need_approval,
       inputs=lambda p: [p.script.text if p.script else None])
def _scenes(p: Project, ctx):
    from src.studio.story import plan_scenes
    old = {s.narration: s.image for s in p.scenes}     # keep images if a scene is unchanged
    scenes, style = plan_scenes(p, ctx.get_llm(p))
    for s in scenes:
        if s.narration in old:
            s.image = old[s.narration]
    p.scenes, p.style = scenes, style
    return {"scenes": len(scenes), "recurring": len(style.recurring)}


# ── 4. prompts ───────────────────────────────────────────────────────────────
@stage("prompts", description="build image prompts + the image checklist",
       inputs=lambda p: [p.style.model_dump(), [(s.id, s.visual, s.narration, s.image_from) for s in p.scenes]])
def _prompts(p: Project, ctx):
    from src.studio.story import build_prompt
    lines = [f"# Image checklist — {p.script.title if p.script else p.slug}", "",
             "Generate each image (16:9, ideally 1920×1080 or larger) with any tool, save it in",
             f"`projects/{p.slug}/images/` using the file name shown (png/jpg/webp), then run:",
             f"`python -m src.studio produce {p.slug}`", "",
             f"**Style for every image:** {p.style.look}; {p.style.lighting}; palette {p.style.palette}; {p.style.camera}",
             f"**Avoid:** {p.style.negative}", ""]
    for s in p.scenes:
        s.image.prompt, s.image.negative = build_prompt(p, s)
        if s.image_from:
            lines += [f"## {s.id} — reuses {s.image_from}.png (no new image needed)", ""]
            continue
        lines += [f"## {s.id}.png", "", f"> {s.narration}", "", "```", s.image.prompt, "```", ""]
    p.path("images", "PROMPTS.md").write_text("\n".join(lines), encoding="utf-8")
    return {"prompts": len(p.scenes), "checklist": f"projects/{p.slug}/images/PROMPTS.md"}


# ── 5. images ────────────────────────────────────────────────────────────────
@stage("images", description="attach imported images (placeholders for missing ones)",
       inputs=lambda p: __import__("src.studio.images", fromlist=["image_inputs"]).image_inputs(p))
def _images(p: Project, ctx):
    from src.studio.images import resolve_images
    return resolve_images(p, log=ctx.log)


# ── 6. narration ─────────────────────────────────────────────────────────────
def _narration_inputs(p: Project):
    from src.audio.voices import VoiceBook
    try:
        prof = VoiceBook.load().get(p.narrator_voice)
        prof_d = (prof.engine, prof.voice, prof.speed, prof.volume_db)
    except KeyError:
        prof_d = None
    return [p.narrator_voice, prof_d, p.render.transition,
            [(s.id, s.narration, s.voice_speed, s.pauses) for s in p.scenes],
            p.render.intro_voice, p.render.outro_voice, p.render.cold_open_voice]


@stage("narration", description="narrate every scene (one line per sentence, cached)", inputs=_narration_inputs)
def _narration(p: Project, ctx):
    from src.studio.narration import narrate
    return narrate(p, log=ctx.log, only_scenes=ctx.only_scenes)


# ── 7. sound ─────────────────────────────────────────────────────────────────
def _sound_inputs(p: Project):
    from src.audio.library import LIB_DIR
    lj = LIB_DIR / "library.json"
    lib = lj.stat().st_mtime if lj.exists() else None       # library edits re-run the mix
    return [lib, p.render.intro_seconds, p.render.outro_seconds, p.render.transition, p.render.cold_seconds,
            p.render.score, p.render.voice_fx, p.render.transition_sfx,
            [(s.id, s.tension, [c.model_dump() for c in s.cues]) for s in p.scenes],
            [(s.id, s.duration, s.mood, s.ambience, s.transition, [(f.tag, f.when, f.volume_db) for f in s.sfx])
             for s in p.scenes], p.stages.get("narration").fingerprint if p.stages.get("narration") else None]


@stage("sound", description="music + ambience + sound effects, ducked and normalised", inputs=_sound_inputs)
def _sound(p: Project, ctx):
    from src.studio.sound import build_soundtrack
    return build_soundtrack(p, log=ctx.log)


# ── 8. subtitles ─────────────────────────────────────────────────────────────
@stage("subtitles", description="SRT + styled ASS from exact sentence timings",
       inputs=lambda p: [p.render.intro_seconds, p.render.cold_seconds, p.render.width,
                         p.stages.get("narration").fingerprint if p.stages.get("narration") else None])
def _subtitles(p: Project, ctx):
    from src.studio.subtitles import write
    return write(p)


# ── 9. render ────────────────────────────────────────────────────────────────
@stage("render", description="motion clips + transitions + subtitles + mix → final.mp4",
       inputs=lambda p: [p.render.model_dump(), p.script.title if p.script else None,
                         [(s.id, s.image.sha, s.motion, s.motion_strength, s.transition, s.duration) for s in p.scenes],
                         (p.stages.get("sound").fingerprint if p.stages.get("sound") else None),
                         (p.stages.get("subtitles").fingerprint if p.stages.get("subtitles") else None)])
def _render(p: Project, ctx):
    from src.studio.render import render_video
    return render_video(p, log=ctx.log)


# ── 10. package ──────────────────────────────────────────────────────────────
@stage("package", description="titles, description, tags, thumbnail, Shorts ideas (no upload)",
       inputs=lambda p: [p.script.model_dump(exclude={"approved", "approved_at"}) if p.script else None,
                         [(s.id, s.image.sha, s.visual) for s in p.scenes],
                         [f.model_dump() for f in p.inspiration.facts],
                         p.stages.get("sound").fingerprint if p.stages.get("sound") else None])
def _package(p: Project, ctx):
    from src.studio.package import build_package
    return build_package(p, ctx.get_llm(p))
