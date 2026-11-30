"""
The Quiet Frequency — Part 5: Eleven Hours. Production build.

    python examples/studio/the-quiet-frequency-part-5.build.py            # build/refresh the project
    python examples/studio/the-quiet-frequency-part-5.build.py --audio    # …and produce voices, sound mix and subtitles
    python examples/studio/the-quiet-frequency-part-5.build.py --render   # …and produce the video, thumbnails and QC

Images: put the 12 generated images in projects/the-quiet-frequency-part-5/images/ named p5_s02.png … p5_s13.png
(png/jpg/webp). Scenes without their image render as a clearly labelled placeholder and the output is named
TEMP_PREVIEW_… (never the final name). s01 (the recap) reuses the Part 4 final image.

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

SLUG = "the-quiet-frequency-part-5"
INTRO_LINE = "This is CS Vault. If you enjoy stories like this, please like, share, and subscribe."
_spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-5.plan.py"))
plan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(plan)


def curly(t: str) -> str:
    """'dialogue' → “dialogue” (apostrophes inside words are kept)."""
    t = re.sub(r"(^|(?<=\s))'(?=[A-Z])", "“", t)
    return re.sub(r"(?<=[,.?!])'(?=\s|$)", "”", t)


# scene → (mood, motion, strength, pace, transition INTO the scene, overlays, ambience, tension, narrator speed)
# strengths are deliberately gentle (≤ 0.10) so faces, the photograph, the light and the dish stay in frame
LOOK = {
 "s01": ("emotional", "zoom_out", 0.06, "slow", "dissolve", ["dust"], "room_tone", 4, 1.0),
 "s02": ("tense", "zoom_in", 0.07, "slow", "dissolve", ["dust", "flicker"], "room_tone", 5, 0.98),
 "s03": ("mysterious", "pan_left", 0.07, "slow", "dissolve", ["dust"], "wind", 5, 1.0),
 "s04": ("mysterious", "zoom_in", 0.08, "normal", "cut", ["dust"], "room_tone", 5, 1.0),
 "s05": ("tense", "zoom_in", 0.07, "normal", "cut", ["dust"], "room_tone", 6, 1.0),
 "s06": ("dark", "zoom_in", 0.06, "slow", "cut", ["dust"], "room_tone", 7, 0.97),
 "s07": ("emotional", "zoom_out", 0.06, "slow", "dissolve", ["dust"], "room_tone", 5, 0.95),
 "s08": ("mysterious", "zoom_out", 0.08, "slow", "dissolve", ["dust"], "wind", 6, 1.0),
 "s09": ("dark", "zoom_in", 0.07, "slow", "cut", ["dust"], "room_tone", 7, 0.97),
 "s10": ("emotional", "zoom_in", 0.06, "slow", "fade_black", ["dust"], "wind", 7, 0.95),
 "s11": ("tense", "zoom_in", 0.07, "slow", "dissolve", ["dust"], "room_tone", 8, 0.97),
 "s12": ("dark", "zoom_out", 0.07, "slow", "cut", ["dust"], "wind", 8, 0.98),
 "s13": ("dark", "zoom_in", 0.08, "slow", "cut", ["dust", "flicker"], "room_tone", 9, 0.96),
}
SUB_TOP = {"s04"}          # the pencil loop sits where bottom subtitles go
# (scene, line prefix, kind, tag, at, offset, volume_db, dur, until-line prefix)
CUES = [
 ("s01", "Previously.", "sfx", "interference", "start", 0.3, -24, 0, None),
 ("s01", "Lena, if you're hearing this", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s01", "Lena, if you're hearing this", "sfx", "tape_hiss", "start", -0.6, -22, 0, None),
 ("s02", "The tape runs out.", "sfx", "tape_hiss", "start", 0.0, -24, 0, "The lights are still"),
 ("s02", "The empty reel spins", "sfx", "tape_stop", "end", -0.3, -13, 0, None),
 ("s02", "The lights are still", "sfx", "flicker_buzz", "start", 0.0, -19, 0, None),
 ("s02", "She takes her hand away.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s02", "She takes her hand away.", "sfx", "breaker_clunk", "end", 0.1, -22, 0, None),
 ("s02", "She asked me not to.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s02", "Lena slips the photograph", "sfx", "footsteps", "start", 1.5, -18, 0, None),
 ("s03", "By the time Lena climbs", "sfx", "swell", "start", 0.0, -20, 0, None),
 ("s03", "A man is reading the weather.", "sfx", "radio_dropout", "start", 0.0, -16, 0, None),
 ("s03", "Eleven seconds of nothing.", "silence", None, "start", -0.05, 0, 9.0, None),
 ("s03", "Lena turns the dial.", "sfx", "radio_tune", "start", 0.6, -16, 0, None),
 ("s03", "Music.", "sfx", "radio_broadcast", "start", 0.0, -20, 0, "Every one of them"),
 ("s03", "It started at sunset.", "sfx", "speaker_crackle", "start", -0.3, -22, 0, None),
 ("s04", "Lena turns over a logbook page", "sfx", "page_turn", "start", 0.4, -17, 0, None),
 ("s04", "She writes down the times.", "sfx", "pencil", "start", 0.2, -17, 0, None),
 ("s04", "She counts forward", "sfx", "pencil", "start", 0.2, -19, 0, None),
 ("s04", "Tonight.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s04", "Tonight.", "sfx", "signal_pulses", "start", 0.0, -28, 0, None),
 ("s04", "ORCA doesn't answer.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s05", "She carries the reel-to-reel", "sfx", "footsteps", "start", 0.3, -20, 0, None),
 ("s05", "The first reel.", "sfx", "tape_start", "start", -0.2, -13, 0, None),
 ("s05", "On the old monitor", "sfx", "tape_hiss", "start", 0.0, -22, 0, "And under them"),
 ("s05", "ORCA peels the pulses", "sfx", "signal_pulses", "start", 0.6, -22, 0, None),
 ("s05", "And under them", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s06", "It's faint, and torn", "sfx", "tape_hiss", "start", 0.0, -22, 0, "Lena takes the headphones off."),
 ("s06", "Lena.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s06", "Lena takes the headphones off.", "sfx", "tape_hiss", "start", 0.0, -22, 0, "That's my voice."),
 ("s06", "That's my voice.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s06", "That's my voice.", "sfx", "shimmer", "end", 0.1, -19, 0, None),
 ("s06", "Yes.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s06", "Yes.", "sfx", "dark_thump", "end", 0.2, -15, 0, None),
 ("s07", "Lena laughs", "sfx", "breath", "start", 0.2, -24, 0, None),
 ("s07", "I named myself.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s07", "You called. She answered.", "sfx", "swell", "start", -0.3, -18, 0, None),
 ("s08", "On the shortwave", "sfx", "radio_tune", "start", 0.5, -24, 0, None),
 ("s08", "Forty-one years.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s08", "Forty-one years.", "sfx", "metal_swell", "start", -0.2, -18, 0, None),
 ("s08", "A loop.", "sfx", "signal_pulses", "start", 0.0, -28, 0, None),
 ("s09", "There is one more recording.", "sfx", "speaker_crackle", "start", -0.3, -20, 0, None),
 ("s09", "When the police came", "sfx", "static", "start", 1.5, -30, 0, None),
 ("s09", "Play it.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s09", "Play it.", "sfx", "dark_thump", "end", 0.2, -16, 0, None),
 ("s10", "Three seventeen in the morning", "sfx", "signal_pulses", "start", 1.6, -22, 0, None),
 ("s10", "And somewhere on the mountain road", "sfx", "car_climb", "start", 0.0, -17, 0, "Static."),
 ("s10", "ORCA, it's Elena.", "sfx", "static", "start", -0.2, -27, 0, None),
 ("s10", "Static.", "sfx", "long_tone", "start", 0.3, -21, 0, None),
 ("s10", "Her mother never reached", "silence", None, "start", -0.05, 0, 2.0, None),
 ("s10", "She was coming to listen.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s11", "Stay with her.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s11", "Then she never hears", "sfx", "rumble", "start", 0.0, -18, 0, None),
 ("s11", "Then the channel stays open.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s11", "Then the channel stays open.", "sfx", "dark_thump", "end", 0.3, -14, 0, None),
 ("s12", "Outside, the dish begins", "sfx", "dish_motor", "start", 0.0, -14, 0, None),
 ("s12", "And on the console", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s12", "And on the console", "sfx", "mic_on", "end", -0.4, -14, 0, None),
 ("s12", "Lena. You were not the first", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s12", "Lena. You were not the first", "sfx", "interference", "start", -0.2, -22, 0, None),
 ("s13", "Then the speakers come alive.", "sfx", "speaker_crackle", "start", 0.0, -16, 0, None),
 ("s13", "Three pulses.", "sfx", "signal_pulses", "start", 0.0, -14, 0, None),
 ("s13", "And on every screen", "silence", None, "start", -0.05, 0, 11.0, None),
 ("s13", "Ten.", "sfx", "dark_count_10", "start", 0.0, -14, 0, None),
 ("s13", "Nine.", "sfx", "dark_count_9", "start", 0.0, -14, 0, None),
 ("s13", "Eight.", "sfx", "dark_count_8", "start", 0.0, -14, 0, None),
 ("s13", "Lena stands in front", "sfx", "dark_count_7", "start", 0.3, -15, 0, None),
 ("s13", "Her mother's voice.", "sfx", "dark_count_6", "start", 0.0, -15, 0, None),
 ("s13", "Her own voice.", "sfx", "dark_count_5", "start", 0.0, -15, 0, None),
 ("s13", "The same night", "sfx", "dark_count_4", "start", 0.6, -15, 0, None),
 ("s13", "This time, you have to send it.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s13", "This time, you have to send it.", "sfx", "dark_count_3", "end", 0.8, -13, 0, None),
 ("s13", "This time, you have to send it.", "silence", None, "end", 6.0, 0, 5.7, None),   # silent to the card
]
# extra pause AFTER a line (seconds); a pause after a scene's last line holds the scene open
PAUSES = [
 ("s01", "On the last reel", 1.0),
 ("s02", "Cutting the power is what she does.", 0.4), ("s02", "It's the only thing", 1.0), ("s02", "She takes her hand away.", 0.6),
 ("s02", "You didn't cut it.", 0.8), ("s02", "Yes. She did.", 0.8),
 ("s03", "It has a size.", 0.6), ("s03", "Then, in the middle of a word", 9.5), ("s03", "for the same eleven seconds.", 0.6),
 ("s04", "One seventeen in the morning.", 0.8), ("s04", "Then who sends the one", 1.5),
 ("s05", "Show me what's underneath.", 0.5), ("s05", "Are you sure?", 0.6), ("s05", "Forty-one years ago.", 0.8),
 ("s05", "One.", 0.8), ("s05", "something is still there.", 0.8),
 ("s06", "And it says one word.", 1.0), ("s06", "Plays it again.", 1.0), ("s06", "Lena.", 1.2), ("s06", "Yes.", 1.0),
 ("s06", "heard it say a name.", 0.8),
 ("s07", "And the voice that said it", 1.0), ("s07", "You called. She answered.", 1.2),
 ("s08", "Then two.", 0.6), ("s08", "To the night the channel opened.", 0.8), ("s08", "It has been waiting", 0.8),
 ("s09", "I think you need to hear it.", 0.8), ("s09", "The night of the mountain road.", 0.6),
 ("s09", "She has never known why", 1.5),
 ("s10", "a car radio answered.", 0.6), ("s10", "I'm almost there.", 0.8), ("s10", "Then nothing.", 2.0),
 ("s10", "Now she knows.", 0.5), ("s10", "She was coming here.", 1.0), ("s10", "And the machine kept them", 1.0),
 ("s11", "Stay home.", 0.4), ("s11", "Stay with her.", 0.8), ("s11", "And if it doesn't close?", 1.5),
 ("s11", "And the light stops waiting.", 1.2),
 ("s12", "One sixteen.", 0.6), ("s12", "switches itself on.", 1.0), ("s12", "in her own voice.", 0.8),
 ("s12", "Lena. You were not the first", 0.8), ("s12", "And Lena was always going to be", 1.0),
 ("s13", "Eleven seconds of silence.", 11.0), ("s13", "Ten.", 0.5), ("s13", "Nine.", 0.5), ("s13", "Eight.", 0.6),
 ("s13", "forty-one years", 1.0), ("s13", "Lena.", 0.6), ("s13", "I know.", 1.2),
 ("s13", "This time, you have to send it.", 5.6),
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
    """p5_s02.png … → s02.png (the pipeline's naming); s01 = the Part 4 final image."""
    got = []
    img = p.dir / "images"
    img.mkdir(parents=True, exist_ok=True)
    for f in sorted(img.glob("p5_s*.*")):
        m = re.match(r"p5_(s\d\d)\.(png|jpe?g|webp)$", f.name, re.I)
        if m:
            for old in img.glob(f"{m.group(1)}.*"):
                old.unlink()
            shutil.copyfile(f, img / f"{m.group(1)}.{m.group(2).lower()}")
            got.append(m.group(1))
    p3 = sorted((PROJECTS_DIR / "the-quiet-frequency-part-4" / "images").glob("s13.*"))
    if p3 and not list(img.glob("s01.*")):
        shutil.copyfile(p3[0], img / f"s01{p3[0].suffix}")
    return got


def build() -> Project:
    p2 = Project.load("the-quiet-frequency-part-4")      # settings, intro, look and disclaimer carry over from Part 4
    p = Project.load(SLUG) if (PROJECTS_DIR / SLUG / "project.json").exists() else \
        Project(slug=SLUG, inspiration=p2.inspiration.model_copy(), genre=p2.genre, target_minutes=10.0)
    p.language, p.narrator_voice, p.llm = "en", "narrator", "fake"
    p.style = StyleGuide(**p2.style.model_dump())
    p.style.recurring = [{"name": "Lena", "description": plan.LENA}, {"name": "dish", "description": plan.DISH},
                         {"name": "control room", "description": plan.CONTROL}]
    old_dur = {s.id: s.duration for s in p.scenes}          # keep narration timings across rebuilds
    scenes, sections = [], []
    for i, d in enumerate(plan.S):
        sid, title = d["id"], d["title"]
        mood, mo, z, pace, tr, ov, amb, ten, spd = LOOK[sid]
        sc = Scene(id=sid, index=i, narration=plan.scene_text(d), visual=d["visual"], mood=mood, motion=mo,
                   motion_strength=z, pace=pace, transition=tr, overlays=ov, ambience=amb, tension=ten,
                   voice_speed=spd, quote_speakers=plan.quote_speakers(d),
                   image=SceneImage(prompt=plan.prompt(d) if d["image"] else ""),
                   subtitle_top=sid in SUB_TOP)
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
    p.concepts = [Concept(id="c1", title="Eleven Hours", genre="psychological sci-fi horror",
                          logline="As night falls and the world's radios go silent, Lena works out the eleven-hour rule, finds her "
                                  "own voice under the first signal, and hears the last recording of her mother's life")]
    p.chosen_concept = "c1"
    p.scenes = scenes
    cold = " ".join(t for _, t in plan.COLD)
    p.script = Script(title="The Quiet Frequency — Part 5: Eleven Hours", hook=cold, sections=sections,
                      fictional_elements=["Cerro Alto observatory", "Lena Varga", "Elena Varga", "ORCA", "the light"],
                      disclaimer=p2.script.disclaimer, approved=True, approved_at=now_iso())
    r = p.render = RenderSettings(**{**p2.render.model_dump(), "cold_seconds": 0.0, "outro_seconds": 4.0})
    r.score, r.voice_fx, r.transition_sfx = "horror", True, True
    r.cold_open_voice, r.cold_open_image = cold, "s08"
    r.intro_style, r.intro_seconds = "cinematic", 18.0      # CS Vault cinematic intro (+ the channel line after the hit)
    r.intro_voice = INTRO_LINE
    r.outro_voice = " ".join(t for _, t in plan.OUTRO)
    r.outro_kicker, r.outro_line = "TO BE CONTINUED", "PART 6 · THE FINALE"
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
    if "--audio" in sys.argv:             # everything except the picture: voices, sound mix, subtitles (no video)
        pipeline.run(p, until="subtitles", ctx=pipeline.Context(log=print, force={"narration", "subtitles"}))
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
            shutil.copyfile(p.dir / "render" / "subtitles.srt", pub / "The_Quiet_Frequency_Part5_English.srt")
            ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
            name = ("The_Quiet_Frequency_Part5_1080p.mp4" if not ph
                    else "TEMP_PREVIEW_Part5_placeholders_NOT_FINAL.mp4")
            for old in (p.dir / "render").glob("*Part5*.mp4"):
                old.unlink()
            shutil.copyfile(p.dir / "render" / "final.mp4", p.dir / "render" / name)
            review = p.dir / "render" / name.replace(".mp4", "_review_copy.mp4")      # < 500 MB, for sending/review
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p.dir / "render" / name), "-c:v", "libx264",
                            "-preset", "faster", "-crf", "24", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", str(review)], check=True)
            print(f"video: projects/{SLUG}/render/{name}" + (f"  (placeholders: {', '.join(ph)})" if ph else ""))
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-5.thumbnails.py"))])
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-5.qc.py"))])
