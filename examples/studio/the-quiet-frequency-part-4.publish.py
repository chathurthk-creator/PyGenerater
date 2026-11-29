"""
YouTube package for The Quiet Frequency — Part 4 (manual upload; nothing is published from here).

    python examples/studio/the-quiet-frequency-part-4.publish.py

Writes projects/the-quiet-frequency-part-4/publish/{description.txt, metadata.json, pinned_comment.txt,
THUMBNAIL_CONCEPT.md}. Chapter times are read from the rendered timeline, so re-run it after the final render.
"""

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.studio.project import Project  # noqa: E402
from src.studio.timeline import segments  # noqa: E402

spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-4.plan.py"))
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)

p = Project.load("the-quiet-frequency-part-4")
OUT = p.dir / "publish"
OUT.mkdir(exist_ok=True)
titles = {d["id"]: d["title"] for d in plan.S}
titles.update({"cold": "Someone heard it first", "intro": "CS Vault", "outro": "To be continued"})


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


chapters = [f"{ts(s.start)} {titles.get(s.id, s.id)}" for s in segments(p)]
chapters[0] = "0:00 " + titles["cold"]

hook = "Forty-one years ago, someone sat in this same observatory and heard the same signal."
desc = f"""{hook}

ORCA finally admits it: Lena was not the first person at Cerro Alto to hear the quiet frequency. In the basement archive, behind a door nobody has opened in years, she finds a logbook with familiar handwriting, a reel-to-reel machine, and three tapes recorded on the night shift four decades ago. The voice on the first tape is calm and tired, and it knows things it shouldn't. As the observatory's power starts to fail, Lena has to decide whether to keep listening.

Part 4 of The Quiet Frequency, an original psychological sci-fi mystery from CS Vault.

Chapters
{chr(10).join(chapters)}

New to the series? Start with Part 1.
Part 5, Eleven Hours, is coming soon. Like, share and subscribe so you don't miss it.

⚠️ This story is fiction. Characters, events and organisations are invented; any resemblance to real people is coincidental.

Narration, voices, music, visuals and editing were produced with AI-assisted tools and reviewed by the CS Vault team.

#scifi #mystery #horror #story #CSVault
"""
pinned = """The first tape says "Night shift, Cerro Alto. Three seventeen." Did that voice sound familiar to anyone else? 📼

Two questions before Part 5:
1. Why did ORCA promise to stay quiet for forty-one years?
2. Would you have cut the power?

Drop your theory below. 👇
"""
meta = {
    "titles": [
        "She Wasn't the First to Hear It | The Quiet Frequency – Part 4",
        "The Quiet Frequency – Part 4: The Other Listener | Psychological Sci-Fi Mystery",
        "The Tapes in the Observatory Basement | The Quiet Frequency Part 4",
        "Someone Heard This Signal 41 Years Ago | Sci-Fi Horror Story",
        "The Logbook Had Her Handwriting | The Quiet Frequency Part 4",
    ],
    "recommended_title": "She Wasn't the First to Hear It | The Quiet Frequency – Part 4",
    "description": desc,
    "tags": ["sci-fi story", "psychological horror", "mystery", "narrated story", "sci-fi horror",
             "radio telescope", "reel to reel tape", "found footage audio", "unexplained signal", "suspense",
             "CS Vault", "original fiction", "cinematic story", "The Quiet Frequency", "part 4"],
    "pinned_comment": pinned,
    "thumbnail_options": [f"publish/thumbnails/{n}.jpg" for n in
                          ("A_she_was_first", "B_41_years_ago", "C_play_it", "D_who_heard_it_first")],
    "recommended_thumbnail": "publish/thumbnails/A_she_was_first.jpg",
    "captions_file": "publish/The_Quiet_Frequency_Part4_English.srt",
    "category": "Film & Animation", "made_for_kids": False, "language": "en",
    "altered_or_synthetic_content": "Yes (AI-generated voices and images in a fictional story)",
}
(OUT / "description.txt").write_text(desc, encoding="utf-8")
(OUT / "pinned_comment.txt").write_text(pinned, encoding="utf-8")
(OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "THUMBNAIL_CONCEPT.md").write_text("""# Thumbnail concepts — The Quiet Frequency Part 4

All four are generated automatically from the scene images by `the-quiet-frequency-part-4.thumbnails.py`
(1280×720, CS Vault emblem top right, red PART 4 badge). None of them reveal who Elena is.

| | File | Image | Text | Why it works |
|---|---|---|---|---|
| **A (recommended)** | `A_she_was_first.jpg` | s09, Lena's hand holding the old staff photograph, face out of focus | SHE WAS / **FIRST** (amber) | A face plus an unanswered "who"; it doesn't say whose face. |
| B | `B_41_years_ago.jpg` | s06, the reel-to-reel turning in torchlight | 41 YEARS / **AGO** | The time gap is the hook; the warm tape light stands out in a dark feed. |
| C | `C_play_it.jpg` | s11, the third reel labelled "Lena" | **PLAY IT?** / IT HAS YOUR NAME | A direct dare to the viewer. |
| D | `D_who_heard_it_first.jpg` | s04, the logbook with the crossed sevens | WHO HEARD / **IT FIRST?** | Ties to the series' question; safest for new viewers. |

Until the scene images exist, the script skips any thumbnail whose source image is missing.
""", encoding="utf-8")
print("\n".join(chapters))
