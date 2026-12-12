"""Render a long-form 16:9 narrated story (CS VAULT · DARK FILES) from a story JSON.

    python generate_story.py stories/the_eighth_name.json
    python generate_story.py stories/the_eighth_name.json --preview 0 60   # quick 60 s check
    python generate_story.py stories/the_eighth_name.json --audio-only

Outputs (generated/longform/<slug>/):  <slug>.mp4 · <slug>.srt · <slug>_mix.wav · report.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.longform import mix, render, timeline  # noqa: E402


def mmss(x: float) -> str:
    return f"{int(x // 60)}:{x % 60:05.2f}"


def write_youtube_text(story: dict, tl, path: Path) -> None:
    """Title + description with YouTube chapters (absolute video time; first must be 0:00)."""
    def ts(x):
        x = int(x)
        return f"{x // 60}:{x % 60:02d}"
    chapters = ["0:00 CS VAULT · Dark Files"]
    for s in tl.shots:
        if s.scene_first and s.scene_title:
            chapters.append(f"{ts(s.start)} {s.scene_title.title()}")
    chapters.append(f"{ts(tl.story_end)} Credits")
    text = (f"{story['title'].title()} | {story['brand']} {story['series']} — Crime Thriller (Fiction)\n\n"
            f"{story['tagline']}\n\n"
            "A detective receives a hotel register with seven names in the same handwriting — "
            "and a warning about an eighth.\n\n"
            "CHAPTERS\n" + "\n".join(chapters) + "\n\n"
            f"⚠ {story['disclaimer']}\n"
            "This is an original fictional crime thriller, not a documentary about any real case.\n\n"
            f"{story.get('narration_credit', 'Narration: neural text-to-speech')} · "
            f"{story.get('music_credit', 'Score & sound design: original, generated for this production.')}\n\n"
            "#crimethriller #mysterystory #darkfiles #detectivestory #fiction\n")
    path.write_text(text, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("story", type=Path)
    ap.add_argument("--out", type=Path, default=ROOT / "generated" / "longform")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preset", default="medium")
    ap.add_argument("--no-burn-subs", action="store_true", help="ship subtitles only as .srt")
    ap.add_argument("--audio-only", action="store_true")
    ap.add_argument("--preview", nargs=2, type=float, metavar=("START", "END"))
    args = ap.parse_args()

    t0 = time.time()
    story = json.loads(args.story.read_text(encoding="utf-8"))
    if story.get("narration") in ("recorded", "ai_takes"):
        # Narration comes from separate per-take files (human or approved AI takes), never from the
        # built-in timing-guide voice.
        print(f"This story uses per-take narration files (\"narration\": \"{story['narration']}\"). "
              "Rendering waits for the takes to be integrated; the timing-guide voice is never used for the film.")
        return 2
    out = args.out / story["slug"]
    out.mkdir(parents=True, exist_ok=True)

    print("[1/4] narration + timeline")
    tl = timeline.build(args.story, args.out / "tts")
    timeline.write_srt(tl, out / f"{story['slug']}.srt")
    story_len = tl.story_end - tl.story_start
    print(f"      story {mmss(story_len)} · total {mmss(tl.duration)} · {len(tl.lines)} lines · {len(tl.shots)} shots")

    print("[2/4] score, sound design, mix")
    wav = mix.build_mix(tl, out / f"{story['slug']}_mix.wav")
    loud = mix.measure(wav)
    print(f"      {loud['integrated_lufs']:.1f} LUFS · {loud['true_peak_dbtp']:.1f} dBTP")
    if args.audio_only:
        return 0

    print("[3/4] picture")
    if args.preview:
        a, b = args.preview
        mp4 = out / f"{story['slug']}_preview_{int(a)}-{int(b)}.mp4"
        render.render_video(tl, wav, mp4, out / "parts", args.workers, args.crf, args.preset,
                            not args.no_burn_subs, start=a, end=b)
    else:
        mp4 = out / f"{story['slug']}.mp4"
        render.render_video(tl, wav, mp4, out / "parts", args.workers, args.crf, args.preset,
                            not args.no_burn_subs)

    print("[4/4] verify")
    probe = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate",
         "-of", "json", str(mp4)], capture_output=True, text=True, check=True).stdout)
    words = sum(len(l.text.split()) for l in tl.lines)
    speech = sum(l.end - l.start for l in tl.lines)
    report = {
        "video": str(mp4), "duration": float(probe["format"]["duration"]),
        "intro_s": timeline.INTRO_S, "story_s": round(story_len, 2), "outro_s": timeline.OUTRO_S,
        "streams": probe["streams"], "loudness": loud,
        "narration": {"words": words, "speech_s": round(speech, 1), "wpm": round(words / speech * 60, 1)},
        "scenes": [{"title": s.scene_title, "start": mmss(s.start - tl.story_start)}
                   for s in tl.shots if s.scene_first and s.scene_title],
        "render_seconds": round(time.time() - t0, 1),
    }
    (out / "report.json").write_text(json.dumps(report, indent=2))
    write_youtube_text(story, tl, out / "youtube_description.txt")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
