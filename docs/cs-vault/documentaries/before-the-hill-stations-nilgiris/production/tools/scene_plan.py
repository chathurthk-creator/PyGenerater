#!/usr/bin/env python3
"""Write 02_scene_plan.md from the edit spec, the measured timeline and the image register."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import edit_spec as E

RECREATION_SLOTS = [
    ("0 Cold open", "Misty grassland at dawn, buffalo silhouettes, no people",
     "The hook opens on R. Barron's 'Kandelmund' aquatint (1837, archive), then present-day photographs: Mukurthi National Park at sunset; Avalanche grasslands (CC BY 3.0)",
     "Photoreal wide shot, Nilgiri montane grassland at first light, low mist in the folds of rolling hills, dark shola forest patches in the valleys, three distant water-buffalo silhouettes on a ridge, no people, no buildings, 16:9, natural colour, 35 mm"),
    ("0 Cold open", "Hands, a paper, an inked mark; no faces",
     "Designed illustration: 26 marks appear one by one (ch. 4); the cold open uses the 1829 cantonment plan (archive) instead",
     "Close-up of a hand making a simple ink mark at the foot of a blank sheet of laid paper on a wooden table, 1830s, candlelight, no text legible, no face, shallow depth of field, 16:9"),
    ("1 Todamala", "Night, a steep slope, a priest from behind by moonlight, porters",
     "Map of the direction of travel (illustration) + present-day slope photograph graded to night + R. C. Dutt's 1906 illustration (archive)",
     "Moonlit steep grassy mountainside in the Western Ghats, a small group of travellers seen from far behind climbing a narrow path, one in a dark cassock, early 1600s, no faces visible, cool blue moonlight, 16:9"),
    ("1 Todamala", "Stone circles in mist on a grassy ridge, no people",
     "Breeks's 1873 district map (archive) + present-day hills. No cairn image is shown, because no cleared photograph was found",
     "Low circle of weathered standing stones on a misty grassy ridge in the Nilgiri hills, overcast, no people, 16:9, documentary realism"),
    ("2 Surveyors", "A surveyor's theodolite in fog",
     "Present-day misty hills, Kotagiri (CC BY 3.0)", "Brass early-19th-century surveyor's theodolite on a wooden tripod in thick mountain fog, grass, no person, 16:9"),
    ("3 Users, Not Owners", "A desk, candle and quill, no face",
     "The real printed letter: Grigg (1880), p. 329 (archive page scan)", "1820s writing desk at night, a quill, an inkwell and a candle, blank paper, no face, 16:9"),
    ("4 Kandelmund", "A Toda hamlet at a respectful distance in mist",
     "R. Barron's 'Kandelmund', drawn 1835, published 1837: a real image of the place itself (archive)", "Not needed; the archive image is better"),
    ("4 Kandelmund", "The temple exterior only, far away through mist",
     "Not shown. The temple is named in the narration only, out of caution, until the community review", "Not recommended until the community review"),
    ("4 Kandelmund", "An office, a clerk's hand drawing boundary lines, marks at the foot of a paper",
     "Designed illustration: 26 marks", "A clerk's hand drawing a boundary line with a dip pen on a blank survey sheet, 1830s office, no face, no legible text, 16:9"),
    ("4 Kandelmund", "An empty buffalo pen at dusk, a lamp going out",
     "Present-day landscapes graded to dusk, under the held attribution", "Empty circular dry-stone livestock enclosure on a grassy hillside at dusk, no animals, no people, no buildings, 16:9"),
    ("5 Privilege", "A London office, rain on the window, despatches",
     "East India House, London, engraving by William Watts, 1800 (archive)", "Rain on a Georgian office window in London, stacks of folded paper despatches tied with ribbon, 1840s, no faces, 16:9"),
    ("5 Privilege", "Close-up of a period document; a pen underlines 'privilege'",
     "Typographic illustration (labelled 'not the 1843 document')", "Not recommended: it would imitate a real document"),
    ("7 Close", "Open grassland at dawn, distant buffaloes (filmed only with consent)",
     "Present-day photographs (CC BY / CC0)", "Commission real footage with the community's consent instead"),
]


BRAND_SHOTS = {
    "logo_intro": "Animated CS VAULT logo, built from the official logo frame (design, colours, proportions and lettering unchanged; "
                  "uniform scaling only): exposure reveal, light streak along the logo's light line, controlled bloom on the gold and "
                  "feathers, one specular sweep, slow push back to the full frame, faint light motes. Sound: rising air, low impact, shimmer.",
    "headphones": "Card: line-drawn headphones and \"For the best experience, wear headphones.\" Sound: soft two-note chime, panned left to right.",
    "black": "Black (a breath before the hook, or the pause after the closing narration).",
    "series": "Series card: CS VAULT DARK FILES · EPISODE 01 · The Land They Refused to Sell · The Forgotten Mystery of the Nilgiris, "
              "over faint plateau contours. Sound: swell, low impact.",
    "outro": "End: the animated logo again, settling upward; then CS VAULT DARK FILES, MORE FROM THE VAULT, and a quiet subscribe line.",
}


def main(voice="hm_omega"):
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    reg = {r["asset_id"]: r for r in json.load(open(os.path.join(ROOT, "assets", "images_register.json")))}
    blocks = {f"{c['ch']}.{i:02d}": b for c in json.load(open(os.path.join(ROOT, "narration", "script_blocks.json"))) for i, b in enumerate(c["blocks"])}
    out = ["# Scene plan: CS VAULT DARK FILES · Episode 01 (review cut)", "",
           f"Generated from `tools/edit_spec.py` and the measured narration ({voice}). Running time **{int(tl['total']//60)}:{tl['total']%60:04.1f}**, "
           f"{len(tl['shots'])} shots, average {sum(s['t1']-s['t0'] for s in tl['shots'])/len(tl['shots']):.1f} s.", "",
           "Labels: **Archive** = a real historical item (source on screen). **Present day** = a licensed modern photograph. "
           "**Illustration / Schematic** = a designed graphic. **No Recreation (AI) shots are used in this cut** (see the table at the end).", ""]
    cur = None
    for s in tl["shots"]:
        b = s.get("block")
        if b and b != cur:
            cur = b
            txt = re.sub(r"\s*\|\|\|?\s*", " ", blocks[b]).replace("*", "")
            out += ["", f"### {b} · {int(s['t0']//60)}:{s['t0']%60:04.1f}", f"> {txt[:220]}{'…' if len(txt) > 220 else ''}", "",
                    "| Time | Shot | Move | On-screen label / overlay |", "|---|---|---|---|"]
        elif not b:
            out += ["", f"### {s['a']} · {int(s['t0']//60)}:{s['t0']%60:04.1f}–{int(s['t1']//60)}:{s['t1']%60:04.1f}",
                    BRAND_SHOTS.get(s["a"].split(":", 2)[1] if s["a"].startswith("g:") else "", ""), ""]
            continue
        a = s["a"]
        if a.startswith("g:"):
            name = a.split(":", 2)
            shot = f"Graphic: {name[1]}" + (f" ({name[2][:40]})" if len(name) > 2 else "")
            lab = ""
        else:
            r = reg.get(a, {})
            shot = f"`{r.get('file', a)}`"
            lab = r.get("on_screen_label", "")
        ov = []
        if "tl" in s: ov.append(f"timeline bar{(' · ' + s['tl'] + ' lit') if s['tl'] else ''}")
        if s.get("att"): ov.append("held attribution (ch. 4)")
        if s.get("review"): ov.append("⚑ review tag")
        if s.get("over"): ov.append(s["over"])
        out.append(f"| {s['t0']:.1f}–{s['t1']:.1f} | {shot} | {s.get('m','')} | {lab}{(' · ' if lab and ov else '') + ', '.join(ov)} |")
    out += ["", "## Recreation slots in the script, and what this cut uses instead", "",
            "No image-generation model is available in this environment, so none of these was generated. The prompts are ready if you want "
            "to generate them elsewhere. Any such image must be labelled **Recreation** on screen; the renderer has the label ready.", "",
            "| Chapter | Script's Recreation | Used in this cut | Prompt (if you generate it elsewhere) |", "|---|---|---|---|"]
    for row in RECREATION_SLOTS:
        out.append("| " + " | ".join(row) + " |")
    open(os.path.join(ROOT, "02_scene_plan.md"), "w").write("\n".join(out) + "\n")
    print("02_scene_plan.md written")


if __name__ == "__main__":
    main(*(sys.argv[1:2] or []))
