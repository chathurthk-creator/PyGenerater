"""
generate_documentary.py — render a long-form (16:9) narrated documentary from a script.

Examples:
  python generate_documentary.py documentaries/why_some_women_stay_single.md
  python generate_documentary.py documentaries/why_some_women_stay_single.md --preview 60
  python generate_documentary.py SCRIPT.md --tts piper --voice lessac --no-music

Outputs go to generated/documentaries/<script-name>/:
  video.mp4, subtitles.srt, narration.wav, thumbnail.jpg,
  youtube.json + description.txt (title, chapters with real timestamps, tags),
  shotlist.json (image prompts — drop real images into
  documentaries/<script-name>_images/shot_NN.jpg and re-run to use them).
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
    ap.add_argument("--no-music", action="store_true", help="Narration only, no ambient pad")
    ap.add_argument("--no-burn-subs", action="store_true", help="Don't burn subtitles in (SRT is still written)")
    ap.add_argument("--out", type=Path, default=None, help="Output folder")
    a = ap.parse_args()

    result = generate_documentary(
        a.script, out_dir=a.out, engine=a.tts, voice=a.voice, fps=a.fps,
        music=not a.no_music, burn_subs=not a.no_burn_subs, images_dir=a.images,
        preview=a.preview)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
