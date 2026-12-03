"""
generate_documentary.py — render a long-form (16:9) narrated documentary from a script.

Examples:
  python generate_documentary.py documentaries/why_some_women_stay_single.md
  python generate_documentary.py documentaries/why_some_women_stay_single.md --preview 60
  python generate_documentary.py SCRIPT.md --tts piper --voice lessac --no-music

Outputs go to generated/documentaries/<script-name>/:
  video.mp4, subtitles.srt, narration.wav, thumbnail.jpg,
  youtube.json + description.txt (title, chapters with real timestamps, tags),
  shotlist.json (image list). Images come from documentaries/<script-name>_images/
  (file names and prompts in documentaries/<script-name>.shots.json); the render
  stops and lists any missing image unless --allow-missing is given.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.documentary import PIPER_VOICES, generate_documentary


def main() -> None:
    ap = argparse.ArgumentParser(description="Render a narrated documentary video from a script.")
    ap.add_argument("script", type=Path, help="Path to the documentary script (.md/.txt)")
    ap.add_argument("--tts", choices=["auto", "edge", "piper"], default="auto",
                    help="auto = edge-tts if reachable, else offline Piper")
    ap.add_argument("--voice", default="jenny",
                    help=f"Piper voice ({', '.join(PIPER_VOICES)}) or an edge-tts voice "
                         "name such as en-GB-SoniaNeural")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--images", type=Path, default=None,
                    help="Folder of shot_NN.jpg images (default: <script>_images next to the script)")
    ap.add_argument("--preview", type=float, default=None, metavar="SECONDS",
                    help="Render only the first N seconds (preview.mp4)")
    ap.add_argument("--preview-start", type=float, default=0.0, metavar="SECONDS",
                    help="With --preview: start the preview this far into the documentary")
    ap.add_argument("--no-music", action="store_true", help="Narration only, no ambient pad")
    ap.add_argument("--no-burn-subs", action="store_true", help="Don't burn subtitles in (SRT is still written)")
    ap.add_argument("--out", type=Path, default=None, help="Output folder")
    ap.add_argument("--intro", type=Path, default=None,
                    help="Channel intro to prepend (default: the 15 s documentary intro with the edit "
                         "layer, else the 8 s sting; build them with scripts/make_intro.py [--long])")
    ap.add_argument("--sample", action="store_true",
                    help="Review sample: logo intro + hook + introduction + Chapter 1 transition (sample.mp4)")
    ap.add_argument("--no-edit", action="store_true",
                    help="Ignore <script>.edit.json (original cut, old ambient pad)")
    ap.add_argument("--allow-missing", action="store_true",
                    help="Draft only: render clearly-labelled placeholders for missing images")
    a = ap.parse_args()

    result = generate_documentary(
        a.script, out_dir=a.out, engine=a.tts, voice=a.voice, fps=a.fps,
        music=not a.no_music, burn_subs=not a.no_burn_subs, images_dir=a.images,
        preview=a.preview, preview_start=a.preview_start, intro=a.intro or Path('generated/brand/' + ('cs_vault_intro_1080p.mp4' if a.no_edit else 'cs_vault_intro_15s_1080p.mp4')), allow_missing=a.allow_missing,
        sample=a.sample, use_edit=not a.no_edit)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
