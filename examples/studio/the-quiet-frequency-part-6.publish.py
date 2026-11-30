"""
YouTube package for The Quiet Frequency — Part 6 (manual upload; nothing is published from here).

    python examples/studio/the-quiet-frequency-part-6.publish.py

Writes projects/the-quiet-frequency-part-6/publish/{description.txt, metadata.json, pinned_comment.txt,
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

spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-6.plan.py"))
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)

p = Project.load("the-quiet-frequency-part-6")
OUT = p.dir / "publish"
OUT.mkdir(exist_ok=True)
titles = {d["id"]: d["title"] for d in plan.S}
titles.update({"cold": "One seventeen", "intro": "CS Vault", "outro": "The End"})


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


chapters = [f"{ts(s.start)} {titles.get(s.id, s.id)}" for s in segments(p)]
chapters[0] = "0:00 " + titles["cold"]

hook = "Forty-one years ago, a young woman on the night shift heard a voice in the static say a name. Tonight, that name answers."
desc = f"""{hook}

The finale of The Quiet Frequency. It is 1:17 in the morning at Cerro Alto. The countdown has ended, the light is directly above the dish, and the old microphone is live. Everything Lena says now will be heard eleven hours ago, and then forty-one years ago, by a young engineer on the night shift. She has one transmission, and one sentence she could add that would change everything.

Part 6 of 6. The final chapter of an original psychological sci-fi mystery from CS Vault.

Chapters
{chr(10).join(chapters)}

▶ The complete story, in order: The Quiet Frequency playlist (Parts 1–6).
New here? Start with Part 1. The whole series runs about an hour.

Thank you for listening to all six parts. If this story stayed with you, like, share and subscribe: a new CS Vault story starts soon.

⚠️ This story is fiction. Characters, events and organisations are invented; any resemblance to real people is coincidental.

Narration, voices, music, visuals and editing were produced with AI-assisted tools and reviewed by the CS Vault team.

#scifi #mystery #story #finale #CSVault
"""
pinned = """Six parts. Forty-one years. One call. Thank you for listening to The Quiet Frequency all the way to the end. 📻

Now that you know everything:
1. Would you have said the six words?
2. Which moment hit you hardest: Elena, ORCA, or the radio at dawn?

Tell us below. And if you rewatch Part 1, listen to the first message again. 👇
"""
meta = {
    "titles": [
        "She Had One Sentence to Save Her | The Quiet Frequency – Part 6 (Finale)",
        "The Quiet Frequency – Part 6: The Final Chapter | Psychological Sci-Fi Mystery",
        "The Call That Started Everything | The Quiet Frequency Finale",
        "1:17 A.M. She Has to Send It | The Quiet Frequency – Final Part",
        "The Quiet Is Never Empty | The Quiet Frequency – Part 6 (Finale)",
    ],
    "recommended_title": "She Had One Sentence to Save Her | The Quiet Frequency – Part 6 (Finale)",
    "description": desc,
    "tags": ["sci-fi story", "psychological sci-fi", "mystery", "narrated story", "time loop", "finale",
             "series finale", "radio telescope", "emotional story", "mother and daughter", "CS Vault",
             "original fiction", "cinematic story", "The Quiet Frequency", "part 6"],
    "pinned_comment": pinned,
    "thumbnail_options": [f"publish/thumbnails/{n}.jpg" for n in
                          ("A_six_words", "B_she_sends_it", "C_the_last_listener", "D_the_ending")],
    "recommended_thumbnail": "publish/thumbnails/A_six_words.jpg",
    "captions_file": "publish/The_Quiet_Frequency_Part6_English.srt",
    "playlist": "The Quiet Frequency: add Part 6 last; the playlist is now complete (Part 1 → Part 6). Consider renaming it 'The Quiet Frequency (Complete Series)'.",
    "end_screen": {"element_1": "Playlist: The Quiet Frequency (complete), for viewers who joined late",
                   "element_2": "Best for viewer (or the next CS Vault story once it is live)",
                   "element_3": "Subscribe button (CS Vault emblem)",
                   "timing": "the last 15 seconds, over the THE END card",
                   "note": "No 'next part' card: the story is complete."},
    "series_updates": "After upload, add a line to the Part 5 description: '▶ The finale is out: Part 6' with the link, "
                      "and change Part 5's end-screen video to Part 6.",
    "category": "Film & Animation", "made_for_kids": False, "language": "en",
    "altered_or_synthetic_content": "Yes (AI-generated voices and images in a fictional story)",
}
(OUT / "description.txt").write_text(desc, encoding="utf-8")
(OUT / "pinned_comment.txt").write_text(pinned, encoding="utf-8")
(OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "THUMBNAIL_CONCEPT.md").write_text("""# Thumbnail concepts — The Quiet Frequency Part 6 (finale)

Generated automatically from the scene images by `the-quiet-frequency-part-6.thumbnails.py` (1280×720, CS Vault emblem
top right, red FINALE badge). They promise emotion, not a twist, and none of them gives away the choice.

| | File | Image | Text | Why it works |
|---|---|---|---|---|
| **A (recommended)** | `A_six_words.jpg` | s06, over Lena's shoulder, the photograph of her mother sharp | SIX WORDS / **TO SAVE HER** | The finale's real question, mother and daughter in one frame. |
| B | `B_she_sends_it.jpg` | s04, Lena at the microphone, the window blazing | **1:17** / SHE SENDS IT | Pays off Part 5's thumbnail and cliffhanger directly. |
| C | `C_the_last_listener.jpg` | s09, the server room, lights going dark | THE LAST / **LISTENER** | Mysterious; for viewers who love ORCA. |
| D | `D_the_ending.jpg` | s12, Lena small in the snow at sunrise | THE / **ENDING** | Warm, calm, clearly a conclusion. |

## Optional: a custom thumbnail image (ChatGPT)

```
Photorealistic cinematic film still, ARRI Alexa, 35mm anamorphic, subtle film grain, 16:9 landscape 1920x1080.
Close-up of Lena, a woman of about 38 with olive skin, dark brown eyes, thick dark eyebrows, tired lines under her eyes
and dark curly hair in a loose messy bun with a few curls on her face, wearing a heavy dark charcoal wool coat, holding
a small faded 1980s photograph of a young woman who looks like a younger version of her, up beside her own face, so
both faces are side by side. Cold white-blue light from one side, warm amber from the other. Her eyes are wet and
steady. Her face and the photo on the right two-thirds; the left third deep navy darkness with a soft glow (space for
title text). High contrast, readable at small size. No text, no letters, no logos, no watermark, no extra people.
```
""", encoding="utf-8")
print("\n".join(chapters))
