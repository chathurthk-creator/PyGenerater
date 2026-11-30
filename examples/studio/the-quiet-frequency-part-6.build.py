"""
The Quiet Frequency — Part 6: The Quiet Frequency (finale). Production build.

    python examples/studio/the-quiet-frequency-part-6.build.py            # build/refresh the project
    python examples/studio/the-quiet-frequency-part-6.build.py --audio    # …and produce voices, sound mix and subtitles
    python examples/studio/the-quiet-frequency-part-6.build.py --render   # …and produce the video, thumbnails and QC

Images: put the 13 generated images in projects/the-quiet-frequency-part-6/images/ named p6_s02.png … p6_s14.png
(png/jpg/webp). Scenes without their image render as a clearly labelled placeholder and the output is named
TEMP_PREVIEW_… (never the final name). s01 (the recap) reuses the Part 5 final image.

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

SLUG = "the-quiet-frequency-part-6"
INTRO_LINE = "This is CS Vault. If you enjoy stories like this, please like, share, and subscribe."
_spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-6.plan.py"))
plan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(plan)


def curly(t: str) -> str:
    """'dialogue' → “dialogue” (apostrophes inside words are kept)."""
    t = re.sub(r"(^|(?<=\s))'(?=[A-Z])", "“", t)
    return re.sub(r"(?<=[,.?!])'(?=\s|$)", "”", t)


# scene → (mood, motion, strength, pace, transition INTO the scene, overlays, ambience, tension, narrator speed)
# gentle moves (≤ 0.08): faces, the photograph, the microphone, the light and the dish stay in frame
LOOK = {
 "s01": ("tense", "zoom_out", 0.06, "slow", "dissolve", ["dust"], "room_tone", 7, 1.0),
 "s02": ("tense", "zoom_in", 0.07, "slow", "cut", ["dust"], "room_tone", 8, 0.98),
 "s03": ("emotional", "zoom_in", 0.06, "slow", "cut", ["dust"], "room_tone", 5, 0.95),
 "s04": ("mysterious", "zoom_in", 0.07, "slow", "dissolve", ["dust"], "room_tone", 6, 0.97),
 "s05": ("emotional", "drift", 0.05, "slow", "cut", ["dust"], "room_tone", 5, 0.95),
 "s06": ("tense", "zoom_in", 0.06, "slow", "cut", ["dust"], "room_tone", 7, 0.95),
 "s07": ("mysterious", "zoom_out", 0.08, "slow", "cut", ["dust"], "wind", 9, 0.97),
 "s08": ("emotional", "drift", 0.06, "slow", "dissolve", ["dust"], "room_tone", 5, 0.97),
 "s09": ("emotional", "zoom_in", 0.07, "slow", "cut", ["dust"], "server_room", 3, 0.95),
 "s10": ("calm", "zoom_out", 0.07, "slow", "fade_black", [], "wind", 2, 0.95),
 "s11": ("calm", "drift", 0.06, "slow", "dissolve", ["dust"], "room_tone", 2, 0.94),
 "s12": ("hopeful", "zoom_in", 0.06, "slow", "dissolve", [], "wind", 1, 0.95),
 "s13": ("hopeful", "zoom_in", 0.06, "slow", "dissolve", ["dust"], "room_tone", 1, 0.94),
 "s14": ("calm", "zoom_in", 0.05, "slow", "dissolve", ["dust"], "room_tone", 1, 0.92),
}
SUB_TOP: set[str] = set()
# (scene, line prefix, kind, tag, at, offset, volume_db, dur, until-line prefix)
CUES = [
 ("s01", "Previously.", "sfx", "interference", "start", 0.3, -24, 0, None),
 ("s01", "And the countdown began.", "sfx", "dark_count_4", "start", 0.2, -18, 0, None),
 ("s01", "This time, you have to send it.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s02", "Three.", "sfx", "dark_count_3", "start", 0.0, -14, 0, None),
 ("s02", "Two.", "sfx", "dark_count_2", "start", 0.0, -14, 0, None),
 ("s02", "One.", "sfx", "dark_count_1", "start", 0.0, -13, 0, None),
 ("s02", "The red lamp on the microphone", "sfx", "mic_on", "start", 0.0, -15, 0, None),
 ("s02", "Outside, the light fills", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s02", "To her.", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s03", "She knew it was me.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s03", "She knew your voice", "sfx", "swell", "start", 2.5, -19, 0, None),
 ("s03", "Her mother didn't keep a secret", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s04", "Transmission completed", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s04", "Transmission completed", "sfx", "interference", "end", 0.0, -26, 0, None),
 ("s04", "Lena. You were not the first", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s04", "Lena. You were not the first", "sfx", "interference", "end", 0.0, -26, 0, None),
 ("s04", "The words rise through the dish", "sfx", "shimmer", "start", 0.3, -19, 0, None),
 ("s05", "Elena. It's me.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s05", "Elena. It's me.", "sfx", "breath", "start", -1.0, -26, 0, None),
 ("s05", "One night, I'll sit", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s06", "Lena looks at the photograph", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s06", "The quiet is never empty.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s06", "The quiet is never empty.", "sfx", "shimmer", "end", 0.2, -19, 0, None),
 ("s07", "Three pulses.", "sfx", "signal_pulses", "start", 0.0, -13, 0, None),
 ("s07", "Above the dish, the light flares", "silence", None, "start", -0.05, 0, 11.0, None),
 ("s07", "Above the dish, the light flares", "sfx", "metal_swell", "start", -0.3, -15, 0, None),
 ("s07", "Above the dish, the light flares", "sfx", "shimmer", "start", 0.4, -17, 0, None),
 ("s08", "It heard you.", "sfx", "speaker_crackle", "start", -0.3, -22, 0, None),
 ("s08", "Then I'll stop listening.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s08", "I think she knew I would know.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s08", "She goes down to the server room", "sfx", "footsteps", "start", 0.4, -19, 0, None),
 ("s09", "Will it hurt?", "silence", None, "start", -0.05, 0, 0.8, None),
 ("s09", "Lena laughs", "sfx", "breath", "start", 0.0, -22, 0, None),
 ("s09", "The fans slow down.", "sfx", "power_down", "start", 0.0, -14, 0, None),
 ("s09", "Just Lena in the dark", "silence", None, "start", -0.05, 0, 8.0, None),
 ("s10", "And then it isn't there at all.", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s10", "The dish turns slowly back", "sfx", "dish_motor", "start", 0.0, -18, 0, None),
 ("s10", "On the coast", "sfx", "radio_broadcast", "start", 1.2, -26, 0, None),
 ("s10", "And over Cerro Alto", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s11", "Lena didn't save her.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s11", "And on her last night", "silence", None, "start", -0.05, 0, 1.2, None),
 ("s12", "At dawn, Lena walks out", "sfx", "footsteps", "start", 0.6, -18, 0, None),
 ("s12", "It's just a sky.", "silence", None, "start", -0.05, 0, 1.0, None),
 ("s13", "Back inside", "sfx", "torch_click", "start", 3.2, -18, 0, None),
 ("s13", "A weather report", "sfx", "radio_broadcast", "start", 0.0, -20, 0, "Then she turns the dial"),
 ("s13", "Then she turns the dial", "sfx", "radio_tune", "start", 0.3, -20, 0, None),
 ("s13", "Just hiss.", "sfx", "tape_hiss", "start", 0.0, -24, 0, "Nineteen years ago"),
 ("s13", "Then she smiles.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s13", "The quiet is never empty.", "silence", None, "start", -0.05, 0, 1.5, None),
 ("s14", "Forty-one years ago", "sfx", "tape_hiss", "start", 0.0, -30, 0, None),
 ("s14", "Forty-one years ago", "sfx", "hum_lullaby", "start", 0.5, -24, 0, None),
]
# extra pause AFTER a line (seconds); a pause after a scene's last line holds the scene open
PAUSES = [
 ("s01", "And the countdown began.", 1.0),
 ("s02", "Three.", 0.6), ("s02", "Two.", 0.6), ("s02", "One.", 0.8), ("s02", "and stays on.", 1.0),
 ("s02", "Then all the way.", 0.8), ("s02", "To her.", 0.8),
 ("s03", "What did she hear?", 0.4), ("s03", "Every word you are", 0.8), ("s03", "Lena closes her eyes.", 1.0),
 ("s03", "waiting to meet you.", 1.2), ("s03", "turned out to be her", 1.0),
 ("s04", "Now it leaves from here.", 0.8), ("s04", "Transmission completed", 0.6), ("s04", "Her own voice.", 0.4),
 ("s04", "Steady.", 0.8), ("s04", "Lena. You were not the first", 1.0), ("s04", "Much further.", 0.8),
 ("s04", "Someone was waiting.", 1.0),
 ("s05", "forty-one years ago.", 1.0), ("s05", "You'll call me Lena.", 0.8), ("s05", "and start again.", 1.2),
 ("s05", "not to cut the power.", 1.2),
 ("s06", "Don't drive up the mountain.", 0.8), ("s06", "Six words.", 0.6), ("s06", "She would grow old.", 0.8),
 ("s06", "would never stop", 1.5), ("s06", "for a long time.", 0.6), ("s06", "ever needed to", 1.5),
 ("s06", "The quiet is never empty.", 1.2), ("s06", "It was always Lena's.", 1.0),
 ("s07", "while the listener listens.", 11.0), ("s07", "begins to dim.", 1.5),
 ("s08", "The call is complete.", 0.8), ("s08", "Is it over?", 0.6), ("s08", "whoever was calling.", 1.0),
 ("s08", "Let it close.", 1.0), ("s08", "She never told me when to", 1.2), ("s08", "She wants to be there.", 1.0),
 ("s09", "It's warm.", 0.8), ("s09", "It will be quiet.", 1.0), ("s09", "when she laughed?", 0.8),
 ("s09", "surprises both of them.", 0.6), ("s09", "something you didn't.", 0.6),
 ("s09", "Goodbye.", 1.0), ("s09", "like a town going to sleep.", 0.8),
 ("s09", "Then nothing.", 2.0), ("s09", "on a cold machine.", 1.5),
 ("s10", "one star among thousands.", 1.2), ("s10", "Every radio on Earth", 1.0), ("s10", "the sky is truly quiet.", 2.0),
 ("s11", "beside the three reels of tape.", 0.6), ("s11", "And finally, it's simple.", 0.8),
 ("s11", "She will always know that.", 1.0), ("s11", "before she ever held her.", 1.2),
 ("s11", "to hear it one more time.", 1.5),
 ("s12", "lets it be.", 1.0), ("s12", "With the radio on.", 1.5),
 ("s13", "The world, talking again.", 0.8), ("s13", "Just hiss.", 0.6), ("s13", "for a long time.", 1.0),
 ("s13", "She was listening for her.", 1.5), ("s13", "Then she smiles.", 1.5), ("s13", "The quiet is never empty.", 2.0),
 ("s14", "for the first time.", 0.8), ("s14", "She doesn't know it yet.", 0.6), ("s14", "loving it.", 5.0),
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
    """p6_s02.png … → s02.png (the pipeline's naming); s01 = the Part 5 final image."""
    got = []
    img = p.dir / "images"
    img.mkdir(parents=True, exist_ok=True)
    for f in sorted(img.glob("p6_s*.*")):
        m = re.match(r"p6_(s\d\d)\.(png|jpe?g|webp)$", f.name, re.I)
        if m:
            for old in img.glob(f"{m.group(1)}.*"):
                old.unlink()
            shutil.copyfile(f, img / f"{m.group(1)}.{m.group(2).lower()}")
            got.append(m.group(1))
    p3 = sorted((PROJECTS_DIR / "the-quiet-frequency-part-5" / "images").glob("s13.*"))
    if p3 and not list(img.glob("s01.*")):
        shutil.copyfile(p3[0], img / f"s01{p3[0].suffix}")
    return got


def build() -> Project:
    p2 = Project.load("the-quiet-frequency-part-5")      # settings, intro, look and disclaimer carry over from Part 5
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
    p.concepts = [Concept(id="c1", title="The Quiet Frequency (finale)", genre="psychological sci-fi horror",
                          logline="At 1:17 a.m. Lena sends the call that began everything, chooses not to save her mother, and "
                                  "lets ORCA close the channel for good")]
    p.chosen_concept = "c1"
    p.scenes = scenes
    cold = " ".join(t for _, t in plan.COLD)
    p.script = Script(title="The Quiet Frequency — Part 6: The Quiet Frequency (finale)", hook=cold, sections=sections,
                      fictional_elements=["Cerro Alto observatory", "Lena Varga", "Elena Varga", "ORCA", "the light"],
                      disclaimer=p2.script.disclaimer, approved=True, approved_at=now_iso())
    r = p.render = RenderSettings(**{**p2.render.model_dump(), "cold_seconds": 0.0, "outro_seconds": 4.0})
    r.score, r.voice_fx, r.transition_sfx = "horror", True, True
    r.cold_open_voice, r.cold_open_image = cold, "s07"
    r.intro_style, r.intro_seconds = "cinematic", 18.0      # CS Vault cinematic intro (+ the channel line after the hit)
    r.intro_voice = INTRO_LINE
    r.outro_voice = " ".join(t for _, t in plan.OUTRO)
    r.outro_kicker, r.outro_line = "THE END", "THE QUIET FREQUENCY · A CS VAULT ORIGINAL"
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
            shutil.copyfile(p.dir / "render" / "subtitles.srt", pub / "The_Quiet_Frequency_Part6_English.srt")
            ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
            name = ("The_Quiet_Frequency_Part6_1080p.mp4" if not ph
                    else "TEMP_PREVIEW_Part6_placeholders_NOT_FINAL.mp4")
            for old in (p.dir / "render").glob("*Part6*.mp4"):
                old.unlink()
            shutil.copyfile(p.dir / "render" / "final.mp4", p.dir / "render" / name)
            review = p.dir / "render" / name.replace(".mp4", "_review_copy.mp4")      # < 500 MB, for sending/review
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p.dir / "render" / name), "-c:v", "libx264",
                            "-preset", "faster", "-crf", "24", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", str(review)], check=True)
            print(f"video: projects/{SLUG}/render/{name}" + (f"  (placeholders: {', '.join(ph)})" if ph else ""))
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-6.thumbnails.py"))])
            subprocess.run([sys.executable, str(Path(__file__).with_name("the-quiet-frequency-part-6.qc.py"))])
