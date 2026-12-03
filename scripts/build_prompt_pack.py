"""Write a ChatGPT-ready image prompt pack (Markdown) from a documentary shot plan.

    python scripts/build_prompt_pack.py documentaries/why_some_women_stay_single.md
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.documentary import parse_script  # noqa: E402


def full_prompt(plan: dict, scene: str) -> str:
    uses_lead = "{lead}" in scene
    body = scene.replace("{lead}", "Maya" if uses_lead else "")
    text = f"Create a photorealistic image in 16:9 landscape format. {body[0].upper() + body[1:]}."
    if uses_lead:
        text += (" Maya is the same woman as in the reference image: " + plan["lead"].split(", ", 1)[1] + ".")
    return f"{text} {plan['style']} {plan['negative']}"


def main(script: Path) -> Path:
    doc = parse_script(script)
    plan = json.loads(script.with_suffix(".shots.json").read_text(encoding="utf-8"))
    images_dir = f"documentaries/{script.stem}_images/"
    out = script.with_name(f"{script.stem}_PROMPTS.md")
    entries = []
    for si, shots in enumerate(plan["sections"]):
        for e in shots:
            entries.append((doc.sections[si], e["file"], e["prompt"], e))
            if e.get("split_with"):
                extra = next(x for x in plan.get("extra_files", []) if x["file"] == e["split_with"])
                entries.append((doc.sections[si], extra["file"], extra["prompt"], extra))
    import re
    required = [x for x in entries if re.fullmatch(r"shot_\d\d\.jpg", x[1])]
    lines = [
        f"# Image prompts — {doc.title}",
        "",
        f"{len(entries)} images: **{len(required)} main shots** (`shot_NN`) and "
        f"**{len(entries) - len(required)} extra shots** (`broll_…` B-roll and the `shot_16b` split-screen partner). The B-roll keeps any single picture from "
        "staying on screen longer than about 10 seconds. Chapters 6, 7 and the conclusion have only one main shot "
        "each for 50–85 seconds of narration.",
        "",
        "## How to use with ChatGPT",
        "",
        "1. Start **one** new ChatGPT chat for all images, so Maya stays the same person.",
        "2. Upload your existing window image (it is `shot_00.jpg`) and send this first message:",
        "",
        "```text",
        f"This is Maya, the lead in my documentary: {plan['lead'].split(', ', 1)[1]}. "
        "In every image I ask for that includes Maya, keep her face, hair, skin tone and age exactly "
        "the same as in this reference photo. All images are photorealistic 16:9 landscape cinematic "
        "documentary stills. Never add text, logos or watermarks, and never make a collage.",
        "```",
        "",
        "3. Send the prompts below one at a time. Download each image and save it with the **exact file name** "
        f"shown, in `{images_dir}`. JPG, PNG or WEBP all work.",
        "4. ChatGPT makes 3:2 landscape images. The edit crops them to 16:9, so a little is lost at the top and "
        "bottom. Ask for a regenerate if a head or a key detail sits right at the edge.",
        "5. Before saving, check faces and hands. Regenerate any image with extra fingers, warped faces or text.",
        "",
        "When every file is in the folder, re-run the render. It stops and lists any missing file names.",
        "",
    ]
    cur = None
    for n, (sec, fname, scene, e) in enumerate(entries, 1):
        if sec is not cur:
            cur = sec
            head = sec.title if sec.kind != "chapter" else f"Chapter {sec.number} — {sec.title}"
            lines += [f"## {head}", ""]
        star = ("★ main shot" if re.fullmatch(r"shot_\d\d\.jpg", fname)
                else "split-screen partner" if fname.startswith("shot_") else "B-roll")
        lines += [f"### {n}. `{fname}` · {star}", ""]
        if e.get("note"):
            lines += [f"> {e['note']}", ""]
        if e.get("split_with") or fname == "shot_16b.jpg":
            lines += ["> Shown as a split screen in the edit next to "
                      f"`{'shot_16b.jpg' if fname == 'shot_16.jpg' else 'shot_16.jpg'}`. "
                      "Generate it as a single, normal photo. Do not make a collage.", ""]
        lines += ["```text", full_prompt(plan, scene), "```", ""]
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(main(Path(sys.argv[1])))
