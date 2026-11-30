"""
YouTube package for The Quiet Frequency — Part 5 (manual upload; nothing is published from here).

    python examples/studio/the-quiet-frequency-part-5.publish.py

Writes projects/the-quiet-frequency-part-5/publish/{description.txt, metadata.json, pinned_comment.txt,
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

spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-5.plan.py"))
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)

p = Project.load("the-quiet-frequency-part-5")
OUT = p.dir / "publish"
OUT.mkdir(exist_ok=True)
titles = {d["id"]: d["title"] for d in plan.S}
titles.update({"cold": "A single word", "intro": "CS Vault", "outro": "To be continued"})


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


chapters = [f"{ts(s.start)} {titles.get(s.id, s.id)}" for s in segments(p)]
chapters[0] = "0:00 " + titles["cold"]

hook = "Forty-one years ago, a voice came through the dish at Cerro Alto and said a single word. A name."
desc = f"""{hook}

Her mother's last tape told Lena one thing: don't cut the power. Now night is falling over Cerro Alto, the light above the dish is growing, and every radio on Earth is dropping into silence for eleven seconds at a time. Working from her own notes, three old reels of tape and a machine that has kept her mother's secrets for decades, Lena starts to understand how the signal really works, and why it has always been waiting for her. She has until 1:17 in the morning.

Part 5 of The Quiet Frequency, an original psychological sci-fi mystery from CS Vault. The finale, Part 6, is next.

Chapters
{chr(10).join(chapters)}

▶ Watch the whole series in order: The Quiet Frequency playlist (Parts 1–5).
New to the story? Start with Part 1.
Part 6, the finale, is coming soon. Like, share and subscribe so you don't miss it.

⚠️ This story is fiction. Characters, events and organisations are invented; any resemblance to real people is coincidental.

Narration, voices, music, visuals and editing were produced with AI-assisted tools and reviewed by the CS Vault team.

#scifi #mystery #horror #story #CSVault
"""
pinned = """Eleven hours. Every time. Always backwards. Did you work out who sends the one at 1:17 before Lena did? ⏳

Before the finale:
1. If you were Lena, would you send the warning to your mother?
2. What does ORCA mean by "the light stops waiting"?

Drop your theory below. Part 6 ends it. 👇
"""
meta = {
    "titles": [
        "She Has Until 1:17 to Send It | The Quiet Frequency – Part 5",
        "The Quiet Frequency – Part 5: Eleven Hours | Psychological Sci-Fi Mystery",
        "The Voice Under the Signal Was Hers | The Quiet Frequency Part 5",
        "Every Radio on Earth Went Silent for 11 Seconds | Sci-Fi Horror Story",
        "Eleven Hours Before It Was Sent | The Quiet Frequency Part 5",
    ],
    "recommended_title": "She Has Until 1:17 to Send It | The Quiet Frequency – Part 5",
    "description": desc,
    "tags": ["sci-fi story", "psychological horror", "mystery", "narrated story", "sci-fi horror", "time loop",
             "radio telescope", "unexplained signal", "radio silence", "suspense", "CS Vault", "original fiction",
             "cinematic story", "The Quiet Frequency", "part 5"],
    "pinned_comment": pinned,
    "thumbnail_options": [f"publish/thumbnails/{n}.jpg" for n in
                          ("A_the_voice_was_hers", "B_117", "C_eleven_hours", "D_she_never_arrived")],
    "recommended_thumbnail": "publish/thumbnails/A_the_voice_was_hers.jpg",
    "captions_file": "publish/The_Quiet_Frequency_Part5_English.srt",
    "playlist": "The Quiet Frequency (add Part 5 after Part 4; keep the playlist ordered Part 1 → Part 6)",
    "end_screen": {"element_1": "Video: The Quiet Frequency – Part 1 (for new viewers) or 'Best for viewer'",
                   "element_2": "Playlist: The Quiet Frequency", "element_3": "Subscribe button (CS Vault emblem)",
                   "timing": "the last 20 seconds: from the 'TO BE CONTINUED' card to the end",
                   "after_finale": "When Part 6 is out, change element 1 to Part 6."},
    "category": "Film & Animation", "made_for_kids": False, "language": "en",
    "altered_or_synthetic_content": "Yes (AI-generated voices and images in a fictional story)",
}
(OUT / "description.txt").write_text(desc, encoding="utf-8")
(OUT / "pinned_comment.txt").write_text(pinned, encoding="utf-8")
(OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "THUMBNAIL_CONCEPT.md").write_text("""# Thumbnail concepts — The Quiet Frequency Part 5

Generated automatically from the scene images by `the-quiet-frequency-part-5.thumbnails.py` (1280×720, CS Vault emblem
top right, red PART 5 badge, the series' white-blue signal colour). None of them reveal what the loop is.

| | File | Image | Text | Why it works |
|---|---|---|---|---|
| **A (recommended)** | `A_the_voice_was_hers.jpg` | s06, Lena in headphones, frozen | THE VOICE / **WAS HERS** | A face mid-shock plus a question: whose? Ties directly to the Part 1 hook (her own voice). |
| B | `B_117.jpg` | s13, Lena at the microphone, the window blazing | **1:17** / SEND IT | A deadline is the strongest click reason for a penultimate episode. |
| C | `C_eleven_hours.jpg` | s08, the dish under the huge light | ELEVEN / **HOURS** | The series' most striking landscape; the title as the hook. |
| D | `D_she_never_arrived.jpg` | s10, the lone car on the mountain road | SHE NEVER / **ARRIVED** | Emotional, mysterious; works for returning viewers. |

## Optional: a custom thumbnail image (ChatGPT)

If you want a purpose-made thumbnail rather than a scene image, generate this, then save it as
`projects/the-quiet-frequency-part-5/images/thumb_base.png` and tell me; I'll add the text and badge in the same style.

```
Photorealistic cinematic film still, ARRI Alexa, 35mm anamorphic, subtle film grain, 16:9 landscape 1920x1080.
Extreme close-up of Lena, a woman of about 38 with olive skin, dark brown eyes, thick dark eyebrows, tired lines under
her eyes and dark curly hair in a loose messy bun with a few curls on her face, wearing a heavy dark charcoal wool coat,
wearing old over-ear headphones, one hand pressed to an ear cup, eyes wide and wet, frozen, as if she has just heard
her own voice from forty years ago. Her face fills the right half of the frame; the left half is deep navy darkness
with a soft cold white-blue glow (space for title text). Cold blue monitor light on her face, thin warm amber rim light.
High contrast, readable at small size. No text, no letters, no logos, no watermark, no extra people.
```
""", encoding="utf-8")
print("\n".join(chapters))
