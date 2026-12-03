"""
Builds every production document for "When Family Stops Feeling Like Home"
from scenes.py.  Run:  python build.py
Outputs go to the parent folder (../).
"""
import csv
import os
import re
import textwrap

from scenes import (CHAPTERS, CHARS, CHAR_LABEL, LOCS, MOTIFS, NEGATIVE, SCENES,
                    STYLE)

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

WPS = 2.55            # narration pace: ~153 words per minute (unhurried documentary read)
BREATH = 0.15        # natural breath after each line
CARD_LEAD = 1.0       # chapter title is on screen alone before the narrator speaks
MIN_DUR = 2.8
LOGO = 15.0           # CS Vault logo intro, exactly 15 s
END_SCREEN = 20.0     # YouTube end screen after final line

CH_TITLE = {c[0]: c[1] for c in CHAPTERS}
CH_NUM = {c[0]: c[2] for c in CHAPTERS}


def words(t):
    return len(re.findall(r"[A-Za-z0-9']+", t))


def ts(sec, ms=False):
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s = sec % 60
    if ms:
        return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
    return f"{m:02d}:{int(s):02d}" if h == 0 else f"{h}:{m:02d}:{int(s):02d}"


# ---------------------------------------------------------------------------
# TIMING
# ---------------------------------------------------------------------------
t = 0.0
logo_start = None
for i, sc in enumerate(SCENES, 1):
    sc["id"] = f"S{i:03d}" if len(SCENES) > 99 else f"S{i:02d}"
    sc["file"] = sc["id"] + ".png"
    lead = CARD_LEAD if sc["card"] else 0.0
    speak = words(sc["text"]) / WPS if sc["text"] else 0.0
    dur = max(MIN_DUR, lead + speak + BREATH + sc["pause"])
    sc["lead"] = lead
    sc["speak"] = speak
    sc["start"] = t
    sc["dur"] = dur
    sc["end"] = t + dur
    t += dur
    # insert logo after the cold open
    nxt = SCENES[i] if i < len(SCENES) else None
    if sc["ch"] == "C0" and (nxt is None or nxt["ch"] != "C0"):
        logo_start = t
        t += LOGO
VO_END = t
TOTAL = t + END_SCREEN

chapter_start = {}
for sc in SCENES:
    chapter_start.setdefault(sc["ch"], sc["start"])

total_words = sum(words(s["text"]) for s in SCENES)


# ---------------------------------------------------------------------------
# PROMPT COMPOSER
# ---------------------------------------------------------------------------
def compose_prompt(sc):
    parts = [STYLE + "."]
    parts.append("SCENE: " + sc["visual"])
    loc = LOCS.get(sc["loc"], "")
    if loc:
        parts.append("SETTING: " + loc + ".")
    if sc["chars"]:
        parts.append("CHARACTERS (draw exactly as described): " +
                     " | ".join(CHARS[c] for c in sc["chars"]) + ".")
    else:
        parts.append("CHARACTERS: no recurring characters in this shot"
                     + (" (any people shown are anonymous background figures)." if "anonymous" in sc["visual"].lower() or "stranger" in sc["visual"].lower() else "."))
    if sc["motif"]:
        parts.append("RECURRING OBJECTS (keep consistent): " +
                     "; ".join(MOTIFS[m] for m in sc["motif"]) + ".")
    parts.append("CAMERA & COMPOSITION: " + sc["camera"] +
                 " Keep important subjects inside the central safe area so a slow 8% zoom will not crop them.")
    parts.append("LIGHTING, ATMOSPHERE & PALETTE: " + sc["light"])
    parts.append("EMOTION & BODY LANGUAGE: " + sc["emotion"])
    parts.append("ASPECT RATIO: 16:9 landscape, 1920x1080.")
    parts.append(NEGATIVE)
    return "\n\n".join(parts)


def continuity_note(sc):
    notes = []
    if sc["chars"]:
        for c in sc["chars"]:
            if c.startswith("ELENA") and c != "ELENA_CHILD":
                notes.append("Elena: scar through LEFT eyebrow, silver hoop in LEFT ear only, "
                             "silver chain bracelet on RIGHT wrist, oxblood-red cardigan visible "
                             "(except graduation gown / sleepwear variants).")
            elif c == "ELENA_CHILD":
                notes.append("Young Elena: two braids with red elastics, oxblood-red cardigan "
                             "(white nightgown only where the scene says so).")
            elif c in ("MOTHER", "MOTHER_YOUNG"):
                notes.append("Helen: chin-length bob, pearl studs, navy blouse buttoned to the top.")
            elif c in ("FATHER", "FATHER_YOUNG"):
                notes.append("George: moustache, steel watch on LEFT wrist"
                             + (", rimless glasses, grey cardigan." if c == "FATHER" else ", white rolled-sleeve shirt."))
            elif c in ("DANIEL",):
                notes.append("Daniel: short beard, green-black checked flannel.")
            elif c.startswith("MARCUS") and c != "MARCUS_SON":
                notes.append("Marcus: rectangular black glasses, salt-and-pepper beard"
                             + (" (no grey in flashback)." if c == "MARCUS_YOUNG" else "."))
            elif c.startswith("WALTER"):
                notes.append("Walter: full short white beard, camel cardigan, pale-blue shirt.")
            elif c == "JONAH":
                notes.append("Jonah: short curly black hair, olive-green waxed-cotton jacket.")
            elif c == "THERAPIST":
                notes.append("Therapist: curly grey hair, tortoiseshell glasses, sage-green blouse.")
    if sc["motif"]:
        notes.append("Motif continuity: " + ", ".join(sc["motif"]) + " must match the "
                     "Visual Bible.")
    if sc["card"]:
        notes.append("Chapter card: leave clean negative space for the chapter title (added in edit).")
    if not notes:
        notes.append("No recurring characters; match the CS Vault teal/copper-gold palette.")
    # de-duplicate
    seen, out = set(), []
    for n in notes:
        if n not in seen:
            seen.add(n)
            out.append(n)
    return " ".join(out)


# ---------------------------------------------------------------------------
# WRITERS
# ---------------------------------------------------------------------------
def by_chapter():
    for code, title, num in CHAPTERS:
        yield code, title, num, [s for s in SCENES if s["ch"] == code]


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)


# ---- Deliverable 2: narration script ---------------------------------------
def build_script():
    L = []
    L.append("# Deliverable 2 — Complete Narration Script\n")
    L.append("**When Family Stops Feeling Like Home** · *The Psychology of People Who Walk Away From Their Families*  \n"
             "CS Vault Original Documentary\n")
    L.append(f"- Narration length: **{total_words:,} words**, paced at ~{round(WPS*60)} words per minute with written pauses")
    L.append(f"- **Main documentary runtime: {ts(VO_END)}** (cold open + 15 s logo + 8 chapters). The **20-second end screen is extra** and is not counted, so the uploaded file runs **{ts(TOTAL)}**")
    L.append(f"- Images: **{len(SCENES)}** unique illustrations (S01–S{len(SCENES):02d})")
    L.append(f"- CS Vault logo intro: **{ts(logo_start)} – {ts(logo_start + LOGO)}** (exactly 15 s, straight after the cold-open hook)")
    L.append("- Timestamps are estimates. Re-time everything from the recorded voiceover (see Deliverable 6).\n")
    L.append("**Delivery notes for the narrator / TTS voice:** warm, close, unhurried. Speak like you're telling a friend something true and difficult, not like a lecturer. "
             "Lower the energy on the chapter-card lines. Leave the marked pauses in place, because they're where the music does the emotional work. "
             "Quoted dialogue should be read a little flatter and quieter, as remembered words rather than acted lines.\n")
    L.append("Legend: `[pause 1.5s]` = hold silence / music only. `[TITLE]` = on-screen text added in the edit.\n")
    L.append("---\n")
    for code, title, num, scs in by_chapter():
        st = chapter_start[code]
        if code == "C0":
            L.append(f"## COLD OPEN — The Hook  `{ts(st)}`\n")
        else:
            L.append(f"## {num.upper()} — {title}  `{ts(st)}`\n")
        for sc in scs:
            line = sc["text"]
            extra = f"  `[pause {sc['pause']:.1f}s]`" if sc["pause"] >= 0.5 else ""
            card = "`[TITLE: " + (num + " — " if num else "") + title + "]` " if sc["card"] else ""
            L.append(f"**{ts(sc['start'] + sc['lead'])}** · {sc['id']} — {card}{line}{extra}  ")
        L.append("")
        if code == "C0":
            L.append(f"> **{ts(logo_start)} – {ts(logo_start + LOGO)} · CS VAULT LOGO INTRO (15 s)**: title card "
                     "*When Family Stops Feeling Like Home* fades in over S07 during the final 2.5 s before the logo.\n")
    L.append(f"> **{ts(VO_END)} – {ts(TOTAL)} · END SCREEN (20 s)**: subscribe element + 2 video cards over S{len(SCENES)} background.\n")
    L.append("---\n")
    L.append("## Clean read-through (for voice recording)\n")
    L.append("Paragraphed for a natural read. `//` marks a short beat and `///` a long one.\n")
    for code, title, num, scs in by_chapter():
        L.append(f"### {'COLD OPEN' if code == 'C0' else num + ': ' + title}\n")
        buf = []
        for sc in scs:
            mark = " ///" if sc["pause"] >= 1.5 else (" //" if sc["pause"] >= 0.5 else "")
            buf.append(sc["text"] + mark)
        L.append(textwrap.fill(" ".join(buf), 100) + "\n")
    L.append("---\n")
    L.append("## Fact & sensitivity notes\n")
    L.append("- **Statistic (Ch. 1):** Karl Pillemer's 2019 national survey for the Cornell Family Reconciliation Project found that 27% of U.S. adults aged 18+ reported being currently estranged from a relative "
             "(published in *Fault Lines*, Avery, 2020). The script says \"more than one in four\" and names the source on screen.")
    L.append("- **Parent/child perspectives differ (Ch. 7):** this is a recurring finding in estrangement research (e.g. Carr, Holman, Abetz et al., 2015; Agllias, 2017; and Joshua Coleman's clinical work with estranged parents). The script states it qualitatively and doesn't quote any figures.")
    L.append("- **Emotional neglect (Ch. 2):** presented as a term psychologists *use*, not as a diagnosis of Elena's parents.")
    L.append("- **Elena and Marcus are composite, illustrative characters.** Say so in the description (Deliverable 7).")
    L.append("- Balance safeguards are built in: Elena's mother has genuinely warm memories ({0}); George is shown with regret (Ch. 7); the script says outright that not every family is toxic and not everyone who leaves is right; and both reconciliation and lasting distance are presented as valid outcomes."
             .format(next(s["id"] for s in SCENES if "laundry" in s["visual"].lower() or "washing line" in s["visual"].lower())))
    write("02_narration_script.md", "\n".join(L) + "\n")


# ---- Deliverable 3: storyboard ---------------------------------------------
def cell(x):
    return x.replace("|", "\\|").replace("\n", " ")


def build_storyboard():
    L = ["# Deliverable 3 — Scene-by-Scene Storyboard\n",
         f"{len(SCENES)} illustrated scenes plus the 15-second logo intro. Average on-screen time: "
         f"{sum(s['dur'] for s in SCENES)/len(SCENES):.1f}s per image. No image is reused, except deliberate visual callbacks "
         "(the family portrait in " + " and ".join(s["id"] for s in SCENES if "portrait" in s["motif"] and s["loc"] == "LIVING") + ", the porch lantern, the cracked teacup and the crayon drawing), which are drawn as new compositions.\n",
         "Motion key: *push-in* = slow Ken Burns zoom 100%→108%; *pull-out* = 108%→100%; *pan* = 6–8% lateral move with a 106% scale; *drift* = 2–3% float.\n"]
    for code, title, num, scs in by_chapter():
        L.append(f"\n## {'COLD OPEN' if code == 'C0' else num + ' — ' + title}  ·  starts {ts(chapter_start[code])}\n")
        L.append("| Scene | Time | Dur | Narration | Visual | Camera / Motion | Transition out | Sound |")
        L.append("|---|---|---|---|---|---|---|---|")
        for sc in scs:
            L.append(f"| **{sc['id']}** | {ts(sc['start'])} | {sc['dur']:.1f}s | {cell(sc['text'])} | {cell(sc['visual'])} | "
                     f"{cell(sc['camera'])} *Motion: {sc['motion']}.* | {cell(sc['trans'])} | {cell(sc['sfx']) or '—'} |")
        if code == "C0":
            L.append(f"| **LOGO** | {ts(logo_start)} | 15.0s | — | CS Vault animated logo intro (existing brand asset, unchanged) | — | dip from black into Chapter 1 | Brand sting (existing) |")
    L.append(f"\n| **END** | {ts(VO_END)} | 20.0s | — | End screen over final lantern image | static | fade to black | End-screen music bed |")
    write("03_storyboard.md", "\n".join(L) + "\n")


# ---- Deliverable 4: image prompts ------------------------------------------
def build_prompts():
    L = ["# Deliverable 4 — Image-Generation Prompts (for ChatGPT)\n",
         f"**{len(SCENES)} prompts, {SCENES[0]['file']} → {SCENES[-1]['file']}.** Each prompt stands on its own. Character and location descriptions are repeated in full every time, "
         "so ChatGPT doesn't need to remember earlier images.\n",
         "## How to use\n",
         "1. Start a **fresh ChatGPT image chat for each chapter** (about 7–14 images each). Long chats drift in style.",
         "2. **Before the first image of each chat**, paste the *Session Primer* below once. Then paste the prompts one at a time, using the text inside each code block.",
         "3. Ask for **one image per prompt, landscape 16:9**. If ChatGPT offers 1536×1024, accept it and crop or extend to 1920×1080 in the edit (all compositions leave safe margins).",
         "4. **Continuity:** before generating any scene, create the character reference sheets in [`04c_character_reference_prompts.md`](04c_character_reference_prompts.md) (`REF_*.png`). Attach the matching reference sheet(s) to every prompt that features that character, and add: *\"Keep this character's face, hair, clothing and accessories identical to the attached reference.\"*",
         "5. **Check every image** against the Continuity Checklist (end of this file) before you approve it. Hands, the scar through the **left** eyebrow, the hoop in the **left** ear and the bracelet on the **right** wrist are the details most likely to slip.",
         "6. Save each image with the exact filename shown (e.g. `S01.png`) into `generated/images/cs-vault-family/`.\n",
         "## Session Primer (paste once at the start of each chat)\n",
         "```text",
         "You are generating illustrations for a cinematic documentary called \"When Family Stops Feeling Like Home\" for the YouTube channel CS Vault. "
         "I'll send detailed prompts one at a time. Generate exactly one 16:9 landscape image per prompt. Follow every description exactly, especially character faces, "
         "hair, clothing, accessories and which side of the body they're on. Keep one consistent art style across all images: " + STYLE + ". "
         "Never add any text, letters, captions, logos or watermarks to the images. Don't change a character's age, ethnicity, hairstyle or clothing unless the prompt says so.",
         "```\n",
         "## Visual Bible (reference sheet)\n",
         "### Recurring characters\n"]
    used = []
    for s in SCENES:
        for c in s["chars"]:
            if c not in used:
                used.append(c)
    for c in used:
        n = sum(1 for s in SCENES if c in s["chars"])
        L.append(f"- **{CHAR_LABEL[c]}** ({n} scenes): {CHARS[c]}.")
    L.append("\n### Recurring locations\n")
    for k, v in LOCS.items():
        if v:
            L.append(f"- **{k}**: {v}.")
    L.append("\n### Recurring symbolic objects\n")
    for k, v in MOTIFS.items():
        L.append(f"- **{k}**: {v}.")
    L.append("\n### Palette\n")
    L.append("- Base: deep teal `#0F2A33`, slate blue `#2C3E50`, charcoal `#1B1D1F`.\n"
             "- Accent (home, warmth, memory): copper-gold `#C8834F`, ember rose `#D9967A` (deliberately not yellow).\n"
             "- Emotional arc: Chapters 1–4 are mostly cold, with copper-gold only from windows, lamps and memories. Chapters 5–6 bring gradually more daylight and green. "
             "Chapters 7–8 shift to warm golden-hour light. The film ends on Elena's own copper-gold lantern.\n")
    L.append("---\n")
    for code, title, num, scs in by_chapter():
        L.append(f"\n## {'COLD OPEN' if code == 'C0' else num + ' — ' + title}\n")
        for sc in scs:
            chars = ", ".join(CHAR_LABEL[c] for c in sc["chars"]) or "None (environment / symbolic)"
            L.append(f"### {sc['id']} · `{sc['file']}`\n")
            L.append(f"1. **Scene / file:** {sc['id']} → `{sc['file']}` · {ts(sc['start'])} · on screen {sc['dur']:.1f}s")
            L.append(f"2. **Narration:** \"{sc['text']}\"")
            L.append(f"3. **Prompt:** see code block below")
            L.append(f"4. **Characters & continuity:** {chars}. {continuity_note(sc)}")
            L.append(f"5. **Camera & composition:** {sc['camera']}")
            L.append(f"6. **Lighting, atmosphere & palette:** {sc['light']}")
            L.append(f"7. **Emotion & body language:** {sc['emotion']}")
            L.append(f"8. **Aspect ratio:** 16:9 (1920×1080)\n")
            L.append("```text")
            L.append(compose_prompt(sc))
            L.append("```\n")
    L.append("---\n## Continuity Checklist (tick for every image)\n")
    L.append("- [ ] 16:9, no text, letters or watermarks anywhere (phones, letters, signs and forms must be unreadable)\n"
             "- [ ] Elena (adult): olive skin, dark wavy hair in a loose low bun, thin scar through **left** eyebrow, silver hoop in **left** ear only, silver chain bracelet on **right** wrist, oxblood-red cardigan\n"
             "- [ ] Young Elena: two braids, red elastics, oxblood-red cardigan, navy pinafore\n"
             "- [ ] Helen: chin-length bob (dark in flashbacks, silver-streaked now), pearl studs, navy blouse buttoned to the top\n"
             "- [ ] George: heavy moustache (black in flashbacks, grey now), steel watch on **left** wrist; grey cardigan and rimless glasses in the present\n"
             "- [ ] Daniel: short beard, green-black checked flannel · Jonah: curly hair, olive-green waxed jacket\n"
             "- [ ] Marcus: rectangular black glasses, salt-and-pepper beard, navy peacoat or grey hoodie · Walter: white beard, flat cap outdoors, camel cardigan\n"
             "- [ ] Porch lantern is brass with an copper-gold glow; teacup is white with a cobalt-blue rim; the crayon drawing shows a blue-grey house, four stick figures and a yellow sun\n"
             "- [ ] Hands have five fingers; no duplicated people; faces match their emotion notes\n"
             "- [ ] The palette matches the chapter's place in the colour arc")
    write("04_image_prompts.md", "\n".join(L) + "\n")
    # plain list for fast copy/paste
    P = []
    for sc in SCENES:
        P.append(f"===== {sc['file']} =====\n{compose_prompt(sc)}\n")
    write("04b_image_prompts_plain.txt", "\n".join(P))


# ---- Deliverable 4c: character reference sheets ----------------------------
REF_ORDER = [
    ("ELENA", "REF_Elena_adult"), ("ELENA_CHILD", "REF_Elena_age8"),
    ("MOTHER", "REF_Helen_62"), ("MOTHER_YOUNG", "REF_Helen_mid30s"),
    ("FATHER", "REF_George_65"), ("FATHER_YOUNG", "REF_George_late30s"),
    ("DANIEL", "REF_Daniel_35"), ("JONAH", "REF_Jonah_34"),
    ("MARCUS", "REF_Marcus_44"), ("MARCUS_YOUNG", "REF_Marcus_38"),
    ("WALTER", "REF_Walter_72"),
]
VARIANT_OF = {"ELENA": ["ELENA", "ELENA_COAT", "ELENA_GRAD", "ELENA_DINNER", "ELENA_SLEEP"],
              "MARCUS": ["MARCUS", "MARCUS_INDOOR"], "WALTER": ["WALTER", "WALTER_INDOOR"]}


def build_refs():
    L = ["# Deliverable 4c — Character Reference Sheets (generate these FIRST)\n",
         "Generate these sheets before any scene image. They are the identity anchors for the whole film. "
         "Attach the matching sheet(s) whenever a scene prompt features that character, and say: "
         "*\"Keep this character's face, hair, clothing and accessories identical to the attached reference.\"* "
         "The sheets are for production only and never appear in the video.\n",
         "Save them to `generated/images/cs-vault-family/refs/` with the exact filenames below.\n",
         "| Reference file | Character | Used in scenes |", "|---|---|---|"]
    for key, fname in REF_ORDER:
        keys = VARIANT_OF.get(key, [key])
        ids = [s["id"] for s in SCENES if any(k in s["chars"] for k in keys)]
        L.append(f"| `{fname}.png` | {CHAR_LABEL[key]} | {', '.join(ids) or '—'} |")
    L.append("\n---\n")
    for key, fname in REF_ORDER:
        L.append(f"## `{fname}.png` · {CHAR_LABEL[key]}\n")
        L.append("```text")
        L.append(STYLE.replace("16:9 widescreen cinematic frame (1920x1080 composition)", "16:9 landscape 1920x1080") + ".\n\n"
                 "CHARACTER REFERENCE SHEET (model sheet) on a plain, evenly lit warm mid-grey studio background. "
                 "Show the SAME single character four times in one row, evenly spaced, at the same scale: "
                 "(1) full body front view, (2) full body three-quarter view, (3) full body side profile, "
                 "(4) a large head-and-shoulders close-up. Neutral, calm expression; relaxed natural standing pose; arms at the sides. "
                 "Clean, consistent lighting from the front-left so the face, hair, clothing and accessories are clearly readable.\n\n"
                 "CHARACTER: " + CHARS[key] + ".\n\n"
                 "Every detail (age, skin tone, face shape, hairstyle, clothing, colours and the side of the body each accessory is on) must be identical in all four views.\n\n"
                 + NEGATIVE)
        L.append("```\n")
    write("04c_character_reference_prompts.md", "\n".join(L) + "\n")


# ---- Deliverable 6 support: timeline CSV + SRT ------------------------------
MOTION_MAP = {
    "push": ("100%", "108%"), "pull": ("108%", "100%"),
}


def build_timeline():
    rows = []
    for sc in SCENES:
        rows.append([sc["id"], sc["file"], CH_TITLE[sc["ch"]], ts(sc["start"]), ts(sc["end"]),
                     f"{sc['dur']:.2f}", sc["motion"], sc["trans"], sc["sfx"], sc["text"]])
        if sc["ch"] == "C0" and sc is [s for s in SCENES if s["ch"] == "C0"][-1]:
            rows.append(["LOGO", "cs_vault_logo_intro.mp4", "Brand", ts(logo_start),
                         ts(logo_start + LOGO), "15.00", "—", "dip from black 0.5s", "brand sting", ""])
    rows.append(["END", SCENES[-1]["file"], "End screen", ts(VO_END), ts(TOTAL), f"{END_SCREEN:.2f}",
                 "static", "fade to black 2s", "end-screen music bed", ""])
    with open(os.path.join(OUT, "06b_edit_timeline.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["scene", "file", "chapter", "start", "end", "duration_s", "camera_motion",
                    "transition_out", "sound", "narration"])
        w.writerows(rows)


def split_subs(text, maxlen=84):
    # split at sentence/clause boundaries, then pack into cues of <= maxlen chars
    pieces = re.split(r"(?<=[.?!])\s+|(?<=[,;:—])\s*(?=\S)", text)
    pieces = [p.strip() for p in pieces if p.strip()]
    cues, cur = [], ""
    for p in pieces:
        if not cur:
            cur = p
        elif len(cur) + 1 + len(p) <= maxlen:
            cur = cur + ("" if cur.endswith("—") else " ") + p
        else:
            cues.append(cur)
            cur = p
    if cur:
        cues.append(cur)
    out = []
    for c in cues:
        if len(c) <= maxlen:
            out.append(c)
        else:  # hard wrap very long clauses
            ws = c.split()
            buf = ""
            for wd in ws:
                if len(buf) + len(wd) + 1 > maxlen:
                    out.append(buf)
                    buf = wd
                else:
                    buf = (buf + " " + wd).strip()
            if buf:
                out.append(buf)
    return out


def two_lines(c, width=42):
    if len(c) <= width:
        return c
    lines = textwrap.wrap(c, width)
    if len(lines) > 2:  # rebalance
        mid = len(c) // 2
        sp = c.rfind(" ", 0, mid + 8)
        lines = [c[:sp], c[sp + 1:]]
    return "\n".join(lines)


def build_srt():
    n = 0
    L = []
    for sc in SCENES:
        if not sc["text"]:
            continue
        cues = split_subs(sc["text"])
        start = sc["start"] + sc["lead"]
        span = sc["speak"] + 0.15
        total = sum(len(c) for c in cues)
        t0 = start
        for c in cues:
            d = span * len(c) / total
            n += 1
            L.append(f"{n}\n{ts(t0, True)} --> {ts(t0 + d - 0.04, True)}\n{two_lines(c)}\n")
            t0 += d
    write("06c_subtitles_DRAFT_en.srt", "\n".join(L))
    return n


# ---- Chapter timestamps for YouTube ----------------------------------------
def chapter_list():
    out = ["00:00 Cold Open"]
    out.append(f"{ts(logo_start)} CS Vault")
    for code, title, num in CHAPTERS[1:]:
        out.append(f"{ts(chapter_start[code])} {title}")
    return out


if __name__ == "__main__":
    build_script()
    build_storyboard()
    build_prompts()
    build_refs()
    build_timeline()
    cues = build_srt()
    with open(os.path.join(OUT, "_build", "stats.txt"), "w") as f:
        f.write(f"scenes={len(SCENES)} words={total_words} vo_end={ts(VO_END)} total={ts(TOTAL)} "
                f"logo={ts(logo_start)} cues={cues}\n")
        f.write("\n".join(chapter_list()) + "\n")
        for code, title, num in CHAPTERS:
            n = [s for s in SCENES if s['ch'] == code]
            f.write(f"{code} {title}: {len(n)} scenes, {sum(s['dur'] for s in n):.0f}s, "
                    f"{sum(words(s['text']) for s in n)} words\n")
    print(open(os.path.join(OUT, "_build", "stats.txt")).read())
