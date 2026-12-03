"""Write the ChatGPT image prompt pack (Markdown) for a documentary.

    python scripts/build_prompt_pack.py documentaries/why_some_women_stay_single.md

Reads the script and its shot plan (<script>.shots.json), computes when each
shot appears from the cached narration timing, and writes
<script>_PROMPTS.md with: visual direction, lead reference prompt, shot-by-shot
prompts, continuity guide, filename map, QC checklist and production risks.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.config import config  # noqa: E402
from src.documentary import (Narrator, _ts, build_timeline, load_plan, media_duration,  # noqa: E402
                             parse_script)

FRAME_SAFE = ("Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image "
              "with comfortable headroom, because the edit crops slightly and adds slow zooms and pans.")


def lead_desc(plan: dict) -> str:
    return plan["lead"].split(", ", 1)[1]


NOT_MAYA = ("Important: this shot does not show Maya. Ignore any reference image earlier in this chat. "
            "Every woman in this image is a different fictional person who must not resemble Maya: "
            "a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits.")
PEOPLE = ("woman", "women", "wife", "mother", "couple", "researcher", "friends")


def has_other_women(e: dict) -> bool:
    return not e["maya"] and any(w in e["scene"].lower() for w in PEOPLE)


def full_prompt(plan: dict, e: dict) -> str:
    parts = ["Photorealistic cinematic documentary still in 16:9 widescreen landscape format."]
    if e["maya"]:
        parts.append("Use the attached reference image of Maya (shot_00) for her identity.")
    parts.append(e["scene"].replace("Maya", "Maya" if e["maya"] else "the woman"))
    if e["maya"]:
        parts.append(f"Maya is {lead_desc(plan)}. She is wearing {plan['wardrobe'][e['wardrobe']]}. "
                     "Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image.")
    elif has_other_women(e):
        parts.append(NOT_MAYA)
    if e.get("expression"):
        parts.append(f"Expression and body language: {e['expression']}.")
    parts.append(f"Camera: {e['camera']}; {e['lens']}.")
    parts.append(f"Lighting: {e['lighting']}.")
    parts.append(f"Colour and atmosphere: {e['colour']}.")
    if e.get("details"):
        parts.append(f"Storytelling detail: {e['details']}.")
    parts.append(FRAME_SAFE)
    parts.append(plan["style"])
    neg = plan["negative"] + (" " + e["avoid"][0].upper() + e["avoid"][1:] + "." if e.get("avoid") else "")
    if e["maya"]:
        neg += " Do not change Maya's face, hair or age."
    parts.append("Avoid: " + neg)
    return " ".join(p.strip() for p in parts)


def negatives(plan: dict, e: dict) -> str:
    items = ["any text, letters, signs, logos or watermarks", "collage or split-image layouts",
             "cartoon, CGI, illustration or plastic-looking skin", "distorted faces, extra or fused fingers, extra limbs"]
    if e["maya"]:
        items.insert(0, "identity drift (a different face, hair texture, skin tone or age from shot_00)")
        items.insert(1, f"clothing other than wardrobe {e['wardrobe']}")
    if e.get("avoid"):
        a = e["avoid"]
        items.append(a[3:] if a.lower().startswith("no ") else a)
    return "; ".join(items) + "."


def main(script: Path) -> Path:
    doc = parse_script(script)
    plan = load_plan(script)
    shots = plan["shots"]
    out_dir = config.GENERATED_DIR / "documentaries" / script.stem
    intro = config.GENERATED_DIR / "brand" / "cs_vault_intro_1080p.mp4"
    offset = media_duration(intro) if intro.exists() else 0.0
    tl = build_timeline(doc, Narrator(engine="piper"), cache_dir=out_dir / "tts_cache", plan=plan)
    start_of = {}
    for i, e in enumerate(tl.prompts):
        first = next(x.start for x in tl.shots if x.image_key == i)
        start_of[e["file"]] = first + offset
        if e.get("split_with"):
            start_of[e["split_with"]] = first + offset

    def narration(e: dict) -> str:
        sec = doc.sections[e["section"]]
        same = sorted({x["para"] for x in shots if x["section"] == e["section"]})
        nxt = [p for p in same if p > e["para"]]
        first = 0 if e["para"] == same[0] else e["para"]
        stop = nxt[0] if nxt else len(sec.paragraphs)
        return " ".join(sec.paragraphs[first:stop])

    images_dir = f"documentaries/{script.stem}_images/"
    W = plan["wardrobe"]
    L: list[str] = []
    add = L.append
    add(f"# Image prompt pack: {doc.title}")
    add("")
    add(f"**{len(shots)} images**, `shot_00.jpg` to `shot_{len(shots) - 1:02d}.jpg`, sequential with no gaps. "
        "Each one is tied to the narration it plays under. The **Starts at** times include the 8-second channel intro.")
    add("")
    add("**Division of work:** ChatGPT generates the images. You save them with the exact file names in "
        f"`{images_dir}`. The render pipeline grades them, animates them (slow zoom, gentle horizontal drift, "
        "1-second crossfades) and syncs them to the narration.")
    add("")

    # 1. Visual direction ----------------------------------------------------
    add("## 1. Visual direction guide")
    add("")
    add("- **Look:** photorealistic, natural-light documentary photography, as if a small film crew shot it on location in a modern Indian city. Real skin texture, real rooms, nothing glossy or staged.")
    add("- **Palette (CS Vault):** deep blue-black shadows, warm gold highlights, natural skin tones. Warm amber for home, family and intimacy. Cool steel blue for work, distance and conflict. Golden hour for freedom and resolution. The edit applies one shared grade on top, so don't push colours to extremes.")
    add("- **Story arc in light:** evening interiors (intro) → festive warmth turning to quiet blue (expectations) → bright daylight and travel (independence) → soft mornings versus cold, tense rooms (emotional peace) → autumn (past and boundaries) → clean office light and sunrise travel (career) → evening study and string-light dinners (research and happiness) → beach and hilltop golden hour (choice and conclusion) → blue hour over the city (ending, matching the opening).")
    add("- **Shot grammar:** wide establishing shots open sequences. Medium shots carry the narration. Close-ups mark emotional beats (shots 03, 04, 34, 56, 58). Detail shots provide pauses (25, 31). Two metaphor shots (17: still in a moving crowd; 40: still between rushing trains) visualise autonomy and personal timelines. Consecutive shots alternate framing so the edit never repeats a composition.")
    add("- **People other than Maya** are fictional, ordinary and varied in age. The researcher in shot 44 must not resemble the real study authors or any real person.")
    add("- **Split screens** (shots 12+13 and 42+43) are built in the edit from two separate, normal photos. Never ask ChatGPT for a collage.")
    add("")

    # 2. Lead reference ------------------------------------------------------
    s0 = shots[0]
    add("## 2. Lead character reference: `shot_00.jpg`")
    add("")
    add("Your existing sample image (Maya by the apartment window at dusk) **is** `shot_00.jpg`. Save it in the images folder under that name. Use this prompt only if you ever need to recreate it:")
    add("")
    add("```text")
    add(full_prompt(plan, {**s0, "maya": False}).replace("the woman", "Maya")
        .replace("Photorealistic cinematic documentary still in 16:9 widescreen landscape format.",
                 f"Photorealistic cinematic documentary still in 16:9 widescreen landscape format. "
                 f"Maya is {lead_desc(plan)}, wearing {W['W1']}."))
    add("```")
    add("")
    add("**Session setup (send once at the start of the ChatGPT chat, with `shot_00.jpg` attached):**")
    add("")
    add("```text")
    add(f"This is Maya, the lead character of my documentary: {lead_desc(plan)}. "
        "For every image I request that includes Maya, use this photo as the identity reference and keep her face, "
        "hairstyle, skin tone, age and body proportions exactly the same. Every image is a photorealistic 16:9 "
        "widescreen cinematic documentary still. Never add text, logos or watermarks, and never make a collage "
        "or split image. Please generate in landscape orientation.")
    add("```")
    add("")

    # 3. Shot-by-shot --------------------------------------------------------
    add("## 3. Shot-by-shot prompt pack")
    add("")
    add("Each prompt below stands on its own and can be pasted straight into ChatGPT. For shots with Maya, keep "
        "`shot_00.jpg` attached in the same chat, or re-attach it if you start a new chat. "
        "Generate every shot without Maya (couples, families, the researcher) in a **separate new chat with no reference "
        "image**, otherwise ChatGPT tends to reuse Maya's face and the viewer will think she is in a relationship.")
    add("")
    cur = None
    for e in shots:
        sec = doc.sections[e["section"]]
        if sec is not cur:
            cur = sec
            head = sec.title if sec.kind != "chapter" else f"Chapter {sec.number}: {sec.title}"
            add(f"### {head}")
            add("")
        n = e["file"][5:7]
        add(f"#### SHOT NUMBER: {n}")
        add("")
        add(f"**FILENAME:** `{e['file']}` · starts at **{_ts(start_of[e['file']])}**")
        add("")
        if e.get("note"):
            add(f"> {e['note']}")
            add("")
        add(f"**NARRATION:**  \n_{narration(e)}_")
        add("")
        add(f"**VISUAL PURPOSE:** {e['purpose']}")
        add("")
        add("**IMAGE GENERATION PROMPT:**")
        add("")
        add("```text")
        add(full_prompt(plan, e))
        add("```")
        add("")
        if e["maya"]:
            add(f"**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **{e['wardrobe']}**: "
                f"{W[e['wardrobe']]}. Gold hoop earrings always.")
        else:
            add("**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must "
                "not look like Maya, so the audience does not mistake them for her.")
        add("")
        add(f"**CAMERA AND COMPOSITION:** {e['camera'][0].upper() + e['camera'][1:]}; {e['lens']}.")
        add("")
        add(f"**LIGHTING AND COLOUR:** {e['lighting'][0].upper() + e['lighting'][1:]}. {e['colour'][0].upper() + e['colour'][1:]}.")
        add("")
        add(f"**NEGATIVE INSTRUCTIONS:** Avoid {negatives(plan, e)}")
        add("")

    # 4. Continuity guide ----------------------------------------------------
    add("## 4. Character continuity guide")
    add("")
    add(f"**Maya (fixed in every shot):** {lead_desc(plan)}. Slim build, average height, natural posture. Calm, "
        "intelligent and warm, never glamorous or model-like.")
    add("")
    add("| Wardrobe | Outfit | Shots |")
    add("|---|---|---|")
    for k, v in W.items():
        used = ", ".join(x["file"][5:7] for x in shots if x["maya"] and x["wardrobe"] == k)
        add(f"| {k} | {v} | {used} |")
    add("")
    add("- One outfit per sequence, so the same day never changes clothes mid-scene.")
    add("- Gold hoop earrings in every Maya shot. Hair pinned up (a neat low bun for W3), with loose curls framing her face outdoors in the wind.")
    add("- No wedding ring and no partner beside Maya. Her romantic status is never shown as \"missing\"; she is simply complete.")
    add("- Recurring supporting characters: none. Each non-Maya shot uses new, distinct fictional people.")
    add("")

    # 5. Mapping -------------------------------------------------------------
    add("## 5. Filename and shot mapping")
    add("")
    add("| File | Starts at | Section | Maya | Wardrobe | Purpose |")
    add("|---|---|---|---|---|---|")
    for e in shots:
        sec = doc.sections[e["section"]]
        add(f"| `{e['file']}` | {_ts(start_of[e['file']])} | {sec.title} | {'yes' if e['maya'] else '—'} | "
            f"{e['wardrobe'] or '—'} | {e['purpose']} |")
    add("")

    # 6. QC ------------------------------------------------------------------
    add("## 6. Visual quality-control checklist (check each image before saving)")
    add("")
    for item in [
        "Landscape orientation; the subject sits inside the central 80% with headroom.",
        "Maya matches shot_00: face shape, eyes, eyebrows, curly dark hair, skin tone, age, gold hoops.",
        "Correct wardrobe code for the shot (see section 4).",
        "Hands: five fingers each, natural joints, no fused or extra fingers. Regenerate if in doubt.",
        "Faces: symmetrical eyes, natural teeth, no waxy or plastic skin.",
        "No readable text anywhere (signs, screens, books, papers), no logos, no watermarks.",
        "Not a collage, and no split image inside a single picture.",
        "Lighting and mood match the prompt (warm, cool or golden), so neighbouring shots cut together smoothly.",
        "Saved with the exact file name (`shot_NN.jpg`) in the images folder. PNG or WEBP with the same name also works.",
        f"After all {len(shots)} are saved, run the render. It lists any missing file names before it starts.",
    ]:
        add(f"- [ ] {item}")
    add("")

    # 7. Risks ---------------------------------------------------------------
    add("## 7. Ambiguities and production risks")
    add("")
    for item in [
        "**Image size.** ChatGPT produces 3:2 landscape images (for example 1536×1024), not true 16:9. The pipeline crops the top and bottom slightly and scales to 1920×1080. The prompts keep subjects central to allow for this. Upscaling from 1536 px is mild, but the sharpest results come from the largest download ChatGPT offers.",
        "**Identity drift.** ChatGPT keeps a character fairly well only inside one chat with the reference attached. Generate all Maya shots in one conversation and compare each against shot_00. Regenerate when the face drifts. Back views and silhouettes (06, 18, 33, 48, 51, 54, 57, 59) reduce the risk.",
        "**Split-screen shots (\"Split-screen showing a happy couple … and a single woman …\").** The script asks for a split screen, but a generated collage looks artificial and breaks the no-collage rule. Recommended interpretation: two separate photos (42 and 43) placed side by side in the edit with a thin gold divider. The same treatment is used for the marriage-or-career beat (12 and 13).",
        "**Research visual (shot 44).** The narration names real researchers (Hoan & MacDonald). Showing them would be inaccurate and could mislead, so the shot shows a fictional researcher and abstract, unreadable data.",
        "**Fact note (no narration change made).** The Hoan & MacDonald paper (Social Psychological and Personality Science, 5,941 single adults) was published online in late 2024, and the narration says \"published in 2025\". The sample size and findings match the narration. If you want it exact, change it to \"Research by Elaine Hoan and Geoff MacDonald examined…\". The narration has not been changed.",
        "**Cultural setting.** The lead and settings are South Asian and the city is a modern Indian city, matching your reference image. The family and wedding scenes (02–14) depend on this. If the channel targets a global audience, the non-Maya scenes can be made more mixed without breaking continuity.",
        "**Sensitive beats.** Conflict, unhappy-marriage and caregiving shots (24, 28, 30, 50) are deliberately quiet and dignified: no shouting, tears or villains, in keeping with the script's balanced tone.",
        "**Hands and detail shots (03, 16, 31, 35, 41, 47, 55)** are the most likely to show anatomy errors. Check these first.",
        "**Pacing.** A few shots stay on screen for up to about 22 seconds (44 and 45 under the research paragraphs; 06 and 35 include a title or chapter card). The edit re-frames them with a second Ken Burns move every 10 seconds, so the picture keeps moving.",
    ]:
        add(f"- {item}")
    add("")

    # Machine-readable copy for the interactive prompt board / other tools.
    records = []
    for e in shots:
        sec = doc.sections[e["section"]]
        records.append({
            "n": e["file"][5:7], "file": e["file"], "starts": _ts(start_of[e["file"]]),
            "section": sec.title if sec.kind != "chapter" else f"Chapter {sec.number}: {sec.title}",
            "narration": narration(e), "purpose": e["purpose"], "prompt": full_prompt(plan, e),
            "maya": e["maya"], "wardrobe": e["wardrobe"], "wardrobe_text": W.get(e["wardrobe"] or "", ""),
            "camera": f"{e['camera']}; {e['lens']}", "lighting": f"{e['lighting']}. {e['colour']}",
            "negative": "Avoid " + negatives(plan, e), "note": e.get("note", ""),
            "split_with": e.get("split_with") or next((x["file"] for x in shots if x.get("split_with") == e["file"]), ""),
        })
    setup = (f"This is Maya, the lead character of my documentary: {lead_desc(plan)}. For every image I request "
             "that includes Maya, use this photo as the identity reference and keep her face, hairstyle, skin tone, "
             "age and body proportions exactly the same. Every image is a photorealistic 16:9 widescreen cinematic "
             "documentary still. Never add text, logos or watermarks, and never make a collage or split image. "
             "Please generate in landscape orientation.")
    data = {"title": doc.title, "images_dir": images_dir, "setup": setup, "lead": lead_desc(plan),
            "wardrobe": W, "shots": records}
    script.with_name(f"{script.stem}_prompts.json").write_text(json.dumps(data, indent=1, ensure_ascii=False),
                                                               encoding="utf-8")

    out = script.with_name(f"{script.stem}_PROMPTS.md")
    out.write_text("\n".join(L), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(main(Path(sys.argv[1])))
