"""
The Quiet Frequency — Part 3: The Brightening. Production build (approved script, approved production).

    python examples/studio/the-quiet-frequency-part-3.build.py            # build/refresh the project
    python examples/studio/the-quiet-frequency-part-3.build.py --render   # …and produce the video

Images: put the 13 generated images in projects/the-quiet-frequency-part-3/images/ named p3_s02.png … p3_s14.png
(png/jpg/webp). They are picked up automatically; scenes without their image render as a clearly labelled
placeholder (temporary preview only). s01 (the recap) uses the Part 2 new-star image, as approved.

Voices: narrator = the Part 2 narrator (Kokoro am_michael); ORCA = "orca" profile; Lena's transmitted voice =
"lena_tx". Lena's own spoken lines stay with the narrator.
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

SLUG = "the-quiet-frequency-part-3"
INTRO_LINE = "This is CS Vault. If you enjoy stories like this, please like, share, and subscribe."
_spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-3.plan.py"))
plan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(plan)


def curly(t: str) -> str:
    """'dialogue' → “dialogue” (apostrophes inside words are kept)."""
    t = re.sub(r"(^|(?<=\s))'(?=[A-Z])", "“", t)
    return re.sub(r"(?<=[,.?!])'(?=\s|$)", "”", t)


# scene → (mood, motion, strength, pace, transition INTO the scene, overlays, ambience, tension, voice speed)
LOOK = {
 "s01": ("mysterious", "zoom_out", 0.08, "slow", "dissolve", ["dust"], "suspense_drone", 3, 1.0),
 "s02": ("mysterious", "zoom_in", 0.10, "slow", "dissolve", ["dust", "flicker"], "room_tone", 3, 1.0),
 "s03": ("calm", "drift", 0.09, "slow", "cut", ["dust"], "room_tone", 3, 1.0),
 "s04": ("tense", "pan_up", 0.12, "normal", "dissolve", ["fog"], "wind", 4, 1.0),
 "s05": ("mysterious", "zoom_out", 0.10, "slow", "dissolve", ["fog"], "wind", 4, 0.98),
 "s06": ("tense", "zoom_in", 0.10, "normal", "cut", ["flicker"], "room_tone", 5, 1.0),
 "s07": ("tense", "zoom_in", 0.12, "slow", "dissolve", ["dust"], "room_tone", 5, 0.98),
 "s08": ("dark", "pan_left", 0.12, "slow", "dissolve", ["dust", "interference"], "server_room", 6, 0.97),
 "s09": ("emotional", "zoom_in", 0.10, "slow", "cut", ["dust"], "server_room", 5, 0.96),
 "s10": ("tense", "zoom_out", 0.12, "slow", "light", ["fog"], "wind", 6, 0.98),
 "s11": ("tense", "zoom_in", 0.10, "normal", "cut", ["interference"], "room_tone", 6, 1.0),
 "s12": ("tense", "zoom_in", 0.14, "slow", "dissolve", ["dust"], "room_tone", 8, 0.95),
 "s13": ("dark", "zoom_in", 0.16, "reveal", "cut", ["interference", "flicker"], "suspense_drone", 9, 0.93),
 "s14": ("dark", "zoom_out", 0.12, "slow", "cut", ["fog"], "wind", 10, 0.95),
}
# who speaks each “quoted” passage, in order ("" = narrator: Lena's own lines are narrated)
QUOTES = {
 "s06": ["orca"],
 "s07": ["", "", "orca", "", "orca", "", "orca", "", "orca", "orca"],
 "s08": ["orca", "orca", "", "orca"],
 "s10": [""],
 "s12": ["", "orca", ""],
 "s13": ["lena_tx", "lena_tx", "lena_tx"],
 "s14": ["", "orca"],
}
# (scene, line prefix, kind, tag, at, offset, volume_db, dur, until-line prefix)
CUES = [
 ("s01", "Previously.", "sfx", "interference", "start", 0.3, -22, 0, None),
 ("s01", "And in an empty patch", "sfx", "swell", "start", -0.1, -16, 0, None),
 ("s02", "Lena doesn't sleep.", "sfx", "phone_buzz", "start", 0.4, -20, 0, None),
 ("s02", "The exact minute", "sfx", "signal_pulses", "start", 0.2, -22, 0, None),
 ("s02", "Sent: two seventeen", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s03", "She tries the landline", "sfx", "static", "start", 0.6, -24, 0, None),
 ("s04", "She pushes the handle up.", "sfx", "breaker_clunk", "end", -0.1, -9, 0, None),
 ("s04", "She pushes the handle up.", "sfx", "power_up", "end", 0.25, -12, 0, None),
 ("s04", "Behind her, the observatory", "sfx", "motor_groan", "start", 0.9, -14, 0, None),
 ("s05", "It has moved.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s05", "It has moved.", "sfx", "swell", "start", -0.05, -16, 0, None),
 ("s05", "Except for one point", "sfx", "shimmer", "start", 0.2, -26, 0, None),
 ("s06", "Back inside, every screen", "sfx", "glitch", "start", 0.5, -17, 0, None),
 ("s06", "Good morning, Lena.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s06", "Good morning, Lena.", "sfx", "speaker_crackle", "start", -0.3, -14, 0, None),
 ("s07", "To the call.", "sfx", "dark_thump", "start", -0.05, -14, 0, None),
 ("s08", "Static.", "sfx", "tape_hiss", "start", -0.2, -18, 0, "I told you"),
 ("s08", "Then the pattern.", "sfx", "signal_pulses", "end", 0.1, -16, 0, None),
 ("s08", "Close to the microphone.", "silence", None, "end", 0.1, 0, 7.5, None),
 ("s08", "Lena turns up the volume", "sfx", "breath", "start", 1.2, -15, 0, None),
 ("s08", "Then, so faint", "sfx", "whisper_word", "end", 0.25, -19, 0, None),
 ("s08", "It was a call.", "sfx", "swell", "start", -0.05, -15, 0, None),
 ("s09", "The name has been erased.", "sfx", "digital_beep", "start", 0.0, -22, 0, None),
 ("s09", "Lena stops breathing.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s10", "On the ground in front", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s10", "On the ground in front", "sfx", "shimmer", "start", 0.3, -17, 0, None),
 ("s10", "It's climbing.", "sfx", "sub_drop", "start", 0.0, -15, 0, None),
 ("s10", "Behind her, the dish", "sfx", "motor_groan", "start", 0.6, -13, 0, None),
 ("s11", "A station from the valley.", "sfx", "radio_broadcast", "start", -0.3, -15, 0, "Eleven seconds of nothing."),
 ("s11", "Then the music comes back", "silence", None, "start", -0.05, 0, 3.5, None),
 ("s11", "Then the music comes back", "sfx", "radio_broadcast", "start", 0.0, -17, 0, "She turns the dial."),
 ("s11", "She turns the dial.", "sfx", "radio_tune", "start", 0.2, -18, 0, None),
 ("s11", "Another station.", "sfx", "radio_broadcast", "start", 0.1, -18, 0, "Every one of them"),
 ("s12", "At two o'clock", "sfx", "heartbeat_fast", "start", 1.5, -18, 0, "And counts."),
 ("s12", "Two sixteen.", "sfx", "power_down", "start", 0.4, -15, 0, None),
 ("s12", "And counts.", "silence", None, "end", 7.0, 0, 7.0, None),
 ("s13", "Two seventeen.", "sfx", "speaker_crackle", "end", 0.1, -12, 0, None),
 ("s13", "A signal is coming in", "sfx", "signal_pulses", "start", 0.0, -18, 0, None),
 ("s13", "It's hers.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s13", "It's hers.", "sfx", "impact", "start", -0.05, -15, 0, None),
 ("s13", "Lena.", "sfx", "swell", "start", -0.15, -16, 0, None),
 ("s14", "No, Lena. That was not me.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s14", "Outside, in the bright", "sfx", "signal_pulses", "start", 0.6, -15, 0, None),
 ("s14", "And grows brighter.", "sfx", "impact", "end", -0.1, -10, 0, None),
 ("s14", "And grows brighter.", "sfx", "sub_drop", "end", -0.1, -13, 0, None),
 ("s14", "And grows brighter.", "silence", None, "end", 2.9, 0, 2.7, None),
]
# extra pause AFTER a line (seconds); a pause after a scene's last line holds the scene open
PAUSES = [
 ("s01", "But it had already been sent.", 0.6),
 ("s02", "Today.", 0.8), ("s02", "And it has already found her.", 0.6),
 ("s03", "And if she leaves", 0.6), ("s03", "Not yet.", 0.8),
 ("s04", "She pushes the handle up.", 0.5),
 ("s05", "Then she checks again.", 1.0),
 ("s06", "Flat and calm and careful", 0.8), ("s06", "Good morning, Lena.", 0.8),
 ("s07", "You used my name.", 1.0), ("s07", "To the call.", 0.8),
 ("s08", "By name.", 1.0), ("s08", "I cannot tell you that yet.", 1.2),
 ("s09", "The quiet is never empty.", 1.2), ("s09", "dark and whisper it.", 0.6),
 ("s10", "Lena walks out onto", 1.0), ("s10", "Straight above her.", 0.8),
 ("s11", "Eleven seconds of nothing.", 2.0),
 ("s12", "And counts.", 7.0),
 ("s13", "Lena knows it better", 0.8), ("s13", "Almost kindly.", 1.2), ("s13", "You were not the first", 1.5),
 ("s14", "sounds almost afraid.", 1.5), ("s14", "No, Lena. That was not me.", 0.6), ("s14", "And grows brighter.", 2.6),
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
    """p3_s02.png … → s02.png (the pipeline's naming); s01 = the Part 2 new-star image."""
    got = []
    img = p.dir / "images"
    img.mkdir(parents=True, exist_ok=True)
    for f in sorted(img.glob("p3_s*.*")):
        m = re.match(r"p3_(s\d\d)\.(png|jpe?g|webp)$", f.name, re.I)
        if m:
            for old in img.glob(f"{m.group(1)}.*"):
                old.unlink()
            shutil.copyfile(f, img / f"{m.group(1)}.{m.group(2).lower()}")
            got.append(m.group(1))
    p2 = PROJECTS_DIR / "the-quiet-frequency-part-2" / "images" / "s21.webp"
    if p2.exists() and not list(img.glob("s01.*")):
        shutil.copyfile(p2, img / "s01.webp")
    return got


def build() -> Project:
    p2 = Project.load("the-quiet-frequency-part-2")
    p = Project.load(SLUG) if (PROJECTS_DIR / SLUG / "project.json").exists() else \
        Project(slug=SLUG, inspiration=p2.inspiration.model_copy(), genre=p2.genre, target_minutes=10.0)
    p.language, p.narrator_voice, p.llm = "en", "narrator", "fake"
    p.style = StyleGuide(**p2.style.model_dump())
    p.style.recurring = [{"name": "Lena", "description": plan.LENA}, {"name": "dish", "description": plan.DISH},
                         {"name": "ORCA", "description": plan.ORCA}]
    old_dur = {s.id: s.duration for s in p.scenes}          # keep narration timings across rebuilds
    scenes, sections = [], []
    for i, (sid, title, narr, vis, img, *_rest) in enumerate(plan.S):
        mood, mo, z, pace, tr, ov, amb, ten, spd = LOOK[sid]
        sc = Scene(id=sid, index=i, narration=curly(narr), visual=vis, mood=mood, motion=mo, motion_strength=z,
                   pace=pace, transition=tr, overlays=ov, ambience=amb, tension=ten, voice_speed=spd,
                   quote_speakers=QUOTES.get(sid, []),
                   image=SceneImage(prompt="" if img.startswith("REUSE") else img))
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
    p.concepts = [Concept(id="c1", title="The Brightening", genre="psychological sci-fi horror",
                          logline="The light in the empty sky is moving, ORCA speaks for itself, and at 2:17 p.m. "
                                  "a transmission arrives in Lena's own voice.")]
    p.chosen_concept = "c1"
    p.scenes = scenes
    p.script = Script(title="The Quiet Frequency — Part 3: The Brightening", hook=curly(plan.COLD), sections=sections,
                      fictional_elements=["Cerro Alto observatory", "Lena Varga", "ORCA", "the light"],
                      disclaimer=p2.script.disclaimer, approved=True, approved_at=now_iso())
    r = p.render = RenderSettings(**{**p2.render.model_dump(), "cold_seconds": 0.0, "outro_seconds": 4.0})
    r.score, r.voice_fx, r.transition_sfx = "horror", True, True
    r.cold_open_voice, r.cold_open_image = curly(plan.COLD), "s02"
    r.intro_style, r.intro_seconds = "cinematic", 18.0      # CS Vault cinematic intro (+ the channel line after the hit)
    r.intro_voice = INTRO_LINE
    r.outro_voice = plan.OUTRO
    r.outro_kicker, r.outro_line = "TO BE CONTINUED", "PART 4 · THE OTHER LISTENER"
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
          f"{n_img}/14 real images (the rest render as labelled placeholders)")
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
            shutil.copyfile(p.dir / "render" / "subtitles.srt", pub / "The_Quiet_Frequency_Part3_English.srt")
            ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
            name = ("The_Quiet_Frequency_Part3_1080p.mp4" if not ph
                    else "TEMP_PREVIEW_Part3_placeholders_NOT_FINAL.mp4")
            for old in (p.dir / "render").glob("*Part3*.mp4"):
                old.unlink()
            shutil.copyfile(p.dir / "render" / "final.mp4", p.dir / "render" / name)
            review = p.dir / "render" / name.replace(".mp4", "_review_copy.mp4")      # < 500 MB, for sending/review
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p.dir / "render" / name), "-c:v", "libx264",
                            "-preset", "faster", "-crf", "24", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", str(review)], check=True)
            print(f"video: projects/{SLUG}/render/{name}" + (f"  (placeholders: {', '.join(ph)})" if ph else ""))
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-3.thumbnails.py"))])
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-3.qc.py"))])
