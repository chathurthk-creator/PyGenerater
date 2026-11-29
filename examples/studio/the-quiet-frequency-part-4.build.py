"""
The Quiet Frequency — Part 4: The Other Listener. Production build.

    python examples/studio/the-quiet-frequency-part-4.build.py            # build/refresh the project
    python examples/studio/the-quiet-frequency-part-4.build.py --render   # …and produce the video, thumbnails and QC

Images: put the 12 generated images in projects/the-quiet-frequency-part-4/images/ named p4_s02.png … p4_s13.png
(png/jpg/webp). Scenes without their image render as a clearly labelled placeholder and the output is named
TEMP_PREVIEW_… (never the final name). s01 (the recap) reuses the Part 3 final image.

Voices (every line's speaker comes from the plan): narrator (am_michael) · lena (af_heart) · orca (bm_lewis + machine
texture) · elena_tape (bf_emma + 40-year-old reel-to-reel texture) · lena_tx (Lena as a transmission, recap only).
"""

import importlib.util
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.studio import pipeline  # noqa: E402
from src.studio.project import (AudioCue, Concept, Project, RenderSettings, Scene, SceneImage, Script, Section,  # noqa: E402
                                StageState, StyleGuide, fingerprint, now_iso, PROJECTS_DIR)
from src.studio.story import voice_chunks  # noqa: E402

SLUG = "the-quiet-frequency-part-4"
INTRO_LINE = "This is CS Vault. If you enjoy stories like this, please like, share, and subscribe."
_spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-4.plan.py"))
plan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(plan)


def curly(t: str) -> str:
    """'dialogue' → “dialogue” (apostrophes inside words are kept)."""
    t = re.sub(r"(^|(?<=\s))'(?=[A-Z])", "“", t)
    return re.sub(r"(?<=[,.?!])'(?=\s|$)", "”", t)


# scene → (mood, motion, strength, pace, transition INTO the scene, overlays, ambience, tension, narrator speed)
LOOK = {
 "s01": ("mysterious", "zoom_out", 0.08, "slow", "dissolve", ["dust"], "suspense_drone", 3, 1.0),
 "s02": ("tense", "zoom_in", 0.05, "slow", "dissolve", ["dust"], "room_tone", 4, 1.0),
 "s03": ("dark", "zoom_in", 0.10, "slow", "cut", ["dust"], "room_tone", 4, 1.0),
 "s04": ("emotional", "zoom_in", 0.12, "slow", "dissolve", ["dust"], "room_tone", 5, 0.97),
 "s05": ("mysterious", "pan_left", 0.10, "normal", "cut", ["dust"], "room_tone", 4, 1.0),
 "s06": ("dark", "zoom_out", 0.06, "slow", "cut", ["dust"], "room_tone", 5, 0.98),
 "s07": ("emotional", "drift", 0.08, "slow", "dissolve", ["dust"], "room_tone", 4, 0.96),
 "s08": ("tense", "zoom_in", 0.12, "normal", "cut", ["flicker"], "server_room", 7, 0.98),
 "s09": ("emotional", "zoom_in", 0.12, "slow", "cut", ["dust"], "room_tone", 6, 0.95),
 "s10": ("emotional", "zoom_out", 0.10, "slow", "dissolve", ["dust"], "room_tone", 6, 0.96),
 "s11": ("dark", "zoom_in", 0.14, "slow", "cut", ["dust"], "room_tone", 7, 0.97),
 "s12": ("tense", "zoom_out", 0.06, "normal", "cut", ["flicker"], "room_tone", 8, 1.0),
 "s13": ("dark", "zoom_in", 0.16, "slow", "cut", ["dust", "flicker"], "room_tone", 9, 0.95),
}
# (scene, line prefix, kind, tag, at, offset, volume_db, dur, until-line prefix)
CUES = [
 ("s01", "Previously.", "sfx", "interference", "start", 0.3, -22, 0, None),
 ("s01", "Lena. You were not the first", "silence", None, "start", -0.05, 0, 0.6, None),
 ("s01", "And ORCA swore", "sfx", "swell", "start", -0.1, -16, 0, None),
 ("s02", "Two eighteen.", "sfx", "static", "start", 0.0, -24, 0, None),
 ("s02", "Can't, or won't?", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s02", "I made a promise.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s03", "The archive is under", "sfx", "footsteps", "start", 0.6, -16, 0, None),
 ("s03", "The door sticks", "sfx", "heavy_door", "start", 0.2, -12, 0, None),
 ("s03", "She sweeps her torch", "sfx", "torch_click", "start", 0.0, -16, 0, None),
 ("s03", "Except one.", "silence", None, "start", -0.05, 0, 0.6, None),
 ("s04", "Inside is a single logbook", "sfx", "page_turn", "start", 1.2, -16, 0, None),
 ("s04", "And then, on one page", "sfx", "page_turn", "start", 0.0, -17, 0, None),
 ("s04", "Three, two, one.", "sfx", "signal_pulses", "start", 0.0, -28, 0, None),
 ("s04", "Lots of people write", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s05", "Lena pulls the sheet away.", "sfx", "page_turn", "start", 0.0, -14, 0, None),
 ("s05", "She presses play.", "silence", None, "start", -0.05, 0, 0.6, None),
 ("s05", "She presses play.", "sfx", "tape_start", "end", -0.1, -12, 0, None),
 ("s06", "Hiss.", "sfx", "tape_hiss", "start", 0.0, -22, 0, "The voice is young."),
 ("s06", "Night shift, Cerro Alto", "silence", None, "end", 0.1, 0, 12.0, None),
 ("s07", "On the tape, the woman", "sfx", "tape_hiss", "start", 0.0, -22, 0, "Lena stops the tape."),
 ("s07", "And then, very softly", "sfx", "hum_lullaby", "end", 0.4, -13, 0, None),
 ("s07", "Lena stops the tape.", "sfx", "tape_stop", "start", 0.0, -12, 0, None),
 ("s07", "Her mother made it up.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s08", "There's a terminal", "sfx", "glitch", "end", -0.3, -18, 0, None),
 ("s08", "You already know.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s08", "You already know.", "sfx", "dark_thump", "end", 0.2, -14, 0, None),
 ("s09", "Lena turns back", "sfx", "page_turn", "start", 0.6, -17, 0, None),
 ("s09", "Elena Varga.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s09", "Elena Varga.", "sfx", "swell", "start", -0.1, -16, 0, None),
 ("s10", "For you.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s10", "For you.", "sfx", "sub_drop", "end", 0.2, -15, 0, None),
 ("s11", "There are three reels", "sfx", "page_turn", "start", 0.3, -20, 0, None),
 ("s11", "ORCA says the tape", "sfx", "heartbeat", "start", 0.0, -19, 0, None),
 ("s11", "Lena.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s11", "Lena.", "sfx", "shimmer", "start", 0.0, -19, 0, None),
 ("s12", "Above her, the lights", "sfx", "flicker_buzz", "start", 0.3, -17, 0, None),
 ("s12", "Deep in the walls", "sfx", "rumble", "start", 0.0, -15, 0, None),
 ("s12", "It's getting closer.", "sfx", "dark_thump", "end", 0.1, -14, 0, None),
 ("s12", "Through the narrow window", "sfx", "signal_pulses", "start", 1.0, -24, 0, None),
 ("s12", "Her eyes go to the grey panel", "silence", None, "start", -0.05, 0, 0.6, None),
 ("s13", "She presses play.", "sfx", "tape_start", "end", -0.1, -12, 0, None),
 ("s13", "Hiss.", "sfx", "tape_hiss", "start", 0.0, -21, 0, "It's me."),
 ("s13", "Someone breathes in", "sfx", "breath", "start", 0.3, -19, 0, None),
 ("s13", "It's me.", "silence", None, "end", 2.0, 0, 11.0, None),
 ("s13", "A long silence on the tape.", "sfx", "tape_hiss", "start", 0.0, -22, 0, None),
 ("s13", "Above Lena, the lights", "sfx", "flicker_buzz", "start", 0.0, -21, 0, None),
 ("s13", "Lena, if you're hearing this", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s13", "Lena, if you're hearing this", "silence", None, "end", 3.2, 0, 3.0, None),
]
# extra pause AFTER a line (seconds); a pause after a scene's last line holds the scene open
PAUSES = [
 ("s01", "At two seventeen", 0.6),
 ("s02", "Then who was?", 0.6), ("s02", "I can't tell you.", 0.8), ("s02", "Can't, or won't?", 1.0),
 ("s02", "I made a promise.", 0.6),
 ("s03", "Forty-one years.", 0.5), ("s03", "Except one.", 0.6),
 ("s04", "At the bottom of the page", 0.8), ("s04", "Exactly like the sevens", 1.0), ("s04", "Her torch is shaking.", 0.6),
 ("s05", "Onto the empty reel.", 0.6), ("s05", "She presses play.", 0.8),
 ("s06", "And then a woman's voice.", 0.6), ("s06", "Night shift, Cerro Alto", 0.8), ("s06", "Who are you?", 0.5),
 ("s06", "She whispers it", 0.8),
 ("s07", "And then, very softly", 7.4), ("s07", "Except it isn't.", 1.0), ("s07", "Her mother made it up.", 1.0),
 ("s08", "Who was she?", 0.6), ("s08", "Then ORCA says", 1.5), ("s08", "You already know.", 0.8),
 ("s08", "And the worst part", 0.8),
 ("s09", "In the dark window", 0.8), ("s09", "Her mother's face.", 1.2), ("s09", "Elena Varga.", 1.0),
 ("s10", "What she was doing", 0.8), ("s10", "Wait for what?", 0.4), ("s10", "Eleven seconds.", 1.5), ("s10", "For you.", 1.2),
 ("s11", "Just one word", 1.0), ("s11", "Her name.", 0.8), ("s11", "As if it has been waiting.", 0.8),
 ("s12", "Make it all stop.", 0.6), ("s12", "Her eyes go to the grey panel", 0.8),
 ("s13", "Strangely steady.", 0.6), ("s13", "Okay, Mom.", 0.8), ("s13", "trying very hard not to be.", 0.6),
 ("s13", "It's me.", 2.0), ("s13", "Then Elena speaks again", 1.5), ("s13", "Lena, if you're hearing this", 3.0),
]


def line_no(sc: Scene, prefix: str, after: bool = False) -> int:
    ch = voice_chunks(sc.narration, sc.quote_speakers, "narrator")
    for i, c in enumerate(ch, 1):
        t = c["text"].lstrip("“\"‘")
        if t.startswith(prefix) or (after and prefix in t):
            return i
    for i, c in enumerate(ch, 1):                    # fall back to "contains" (mid-sentence anchors)
        if prefix in c["text"]:
            return i
    raise KeyError((sc.id, prefix, [c["text"] for c in ch]))


def collect_images(p: Project) -> list[str]:
    """p4_s02.png … → s02.png (the pipeline's naming); s01 = the Part 3 final image."""
    got = []
    img = p.dir / "images"
    img.mkdir(parents=True, exist_ok=True)
    for f in sorted(img.glob("p4_s*.*")):
        m = re.match(r"p4_(s\d\d)\.(png|jpe?g|webp)$", f.name, re.I)
        if m:
            for old in img.glob(f"{m.group(1)}.*"):
                old.unlink()
            shutil.copyfile(f, img / f"{m.group(1)}.{m.group(2).lower()}")
            got.append(m.group(1))
    p3 = sorted((PROJECTS_DIR / "the-quiet-frequency-part-3" / "images").glob("s14.*"))
    if p3 and not list(img.glob("s01.*")):
        shutil.copyfile(p3[0], img / f"s01{p3[0].suffix}")
    return got


def build() -> Project:
    p2 = Project.load("the-quiet-frequency-part-3")      # settings, intro, look and disclaimer carry over from Part 3
    p = Project.load(SLUG) if (PROJECTS_DIR / SLUG / "project.json").exists() else \
        Project(slug=SLUG, inspiration=p2.inspiration.model_copy(), genre=p2.genre, target_minutes=10.0)
    p.language, p.narrator_voice, p.llm = "en", "narrator", "fake"
    p.style = StyleGuide(**p2.style.model_dump())
    p.style.recurring = [{"name": "Lena", "description": plan.LENA}, {"name": "dish", "description": plan.DISH},
                         {"name": "archive", "description": plan.ARCHIVE}]
    old_dur = {s.id: s.duration for s in p.scenes}          # keep narration timings across rebuilds
    scenes, sections = [], []
    for i, d in enumerate(plan.S):
        sid, title = d["id"], d["title"]
        mood, mo, z, pace, tr, ov, amb, ten, spd = LOOK[sid]
        sc = Scene(id=sid, index=i, narration=plan.scene_text(d), visual=d["visual"], mood=mood, motion=mo,
                   motion_strength=z, pace=pace, transition=tr, overlays=ov, ambience=amb, tension=ten,
                   voice_speed=spd, quote_speakers=plan.quote_speakers(d),
                   image=SceneImage(prompt=plan.prompt(d) if d["image"] else ""))
        sc.duration = old_dur.get(sid)
        scenes.append(sc)
        sections.append(Section(heading=title, text=sc.narration))
    by = {s.id: s for s in scenes}
    for sid, pre, kind, tag, at, off, db, dur, until in CUES:
        sc = by[sid]
        sc.cues.append(AudioCue(line=line_no(sc, pre), at=at, offset=off, kind=kind, tag=tag, volume_db=db,
                                dur=dur or 1.2, until_line=line_no(sc, until) if until else None))
    for sid, pre, sec in PAUSES:
        sc = by[sid]
        sc.pauses[str(line_no(sc, pre))] = sec
    p.concepts = [Concept(id="c1", title="The Other Listener", genre="psychological sci-fi horror",
                          logline="Searching the observatory archive, Lena finds the logbook, the tapes and the "
                                  "photograph of the night-shift engineer who heard the first signal: her mother.")]
    p.chosen_concept = "c1"
    p.scenes = scenes
    cold = " ".join(t for _, t in plan.COLD)
    p.script = Script(title="The Quiet Frequency — Part 4: The Other Listener", hook=cold, sections=sections,
                      fictional_elements=["Cerro Alto observatory", "Lena Varga", "Elena Varga", "ORCA", "the light"],
                      disclaimer=p2.script.disclaimer, approved=True, approved_at=now_iso())
    r = p.render = RenderSettings(**{**p2.render.model_dump(), "cold_seconds": 0.0, "outro_seconds": 4.0})
    r.score, r.voice_fx, r.transition_sfx = "horror", True, True
    r.cold_open_voice, r.cold_open_image = cold, "s03"
    r.intro_style, r.intro_seconds = "cinematic", 18.0      # CS Vault cinematic intro (+ the channel line after the hit)
    r.intro_voice = INTRO_LINE
    r.outro_voice = " ".join(t for _, t in plan.OUTRO)
    r.outro_kicker, r.outro_line = "TO BE CONTINUED", "PART 5 · ELEVEN HOURS"
    r.subscribe_line = "LIKE · SHARE · SUBSCRIBE TO CS VAULT"
    r.subtitle_box = True              # bright snow scenes: a soft dark box keeps subtitles readable on phones
    for d in ("images", "audio", "render", "publish"):
        (p.dir / d).mkdir(parents=True, exist_ok=True)
    p.save()
    collect_images(p)
    pipeline._load()
    for name in ("concept", "script", "scenes"):          # hand-written, approved story: never regenerate it
        st = next(x for x in pipeline.STAGES if x.name == name)
        p.stages[name] = StageState(status="done", fingerprint=fingerprint(st.inputs(p)), updated=now_iso())
    p.save()
    return p


if __name__ == "__main__":
    p = build()
    n_img = sum(1 for s in p.scenes if list(p.dir.glob(f"images/{s.id}.*")))
    print(f"{p.slug}: {len(p.scenes)} scenes · {sum(len(s.cues) for s in p.scenes)} cues · "
          f"{n_img}/13 real images (the rest render as labelled placeholders)")
    if "--render" in sys.argv:
        import subprocess
        import time
        t0 = time.time()
        # narration is cached line by line, so forcing it only re-places the stems and restores every scene's timing
        pipeline.run(p, until="render", ctx=pipeline.Context(log=print, force={"narration", "subtitles", "render"}))
        p = Project.load(SLUG)
        final = p.dir / "render" / "final.mp4"
        fresh = final.exists() and final.stat().st_mtime > t0     # never ship an older render under the final name
        if not fresh:
            print("✗ no new render was produced: nothing copied")
        if fresh and p.stages.get("render") and p.stages["render"].status == "done":
            pub = p.dir / "publish"
            shutil.copyfile(p.dir / "render" / "subtitles.srt", pub / "The_Quiet_Frequency_Part4_English.srt")
            ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
            name = ("The_Quiet_Frequency_Part4_1080p.mp4" if not ph
                    else "TEMP_PREVIEW_Part4_placeholders_NOT_FINAL.mp4")
            for old in (p.dir / "render").glob("*Part4*.mp4"):
                old.unlink()
            shutil.copyfile(p.dir / "render" / "final.mp4", p.dir / "render" / name)
            review = p.dir / "render" / name.replace(".mp4", "_review_copy.mp4")      # < 500 MB, for sending/review
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p.dir / "render" / name), "-c:v", "libx264",
                            "-preset", "faster", "-crf", "24", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", str(review)], check=True)
            print(f"video: projects/{SLUG}/render/{name}" + (f"  (placeholders: {', '.join(ph)})" if ph else ""))
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-4.thumbnails.py"))])
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-4.qc.py"))])
