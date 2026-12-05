"""
Builds every generated deliverable from scenes.py:
  02_narration_script.md, 03_storyboard.md, 04_image_prompts.md, 04b_image_prompts_plain.txt,
  04c_character_reference_prompts.md, 04d_graphics_and_maps_spec.md, 06b_edit_timeline.csv,
  06c_subtitles_en.srt, 09_final_voice_recording_script.md, 09a_voice_recording_script_plain.txt,
  09b_vo_sync_sheet.csv, _build/stats.txt
Usage: python build.py
"""
import csv
import math
import os
import re
import textwrap

import image_prompts as IP
import vo_direction as VO
from scenes import CHAPTERS, SCENES

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WPS = 2.45        # narration pace (words per second, ~147 wpm)
BREATH = 0.2      # pause after each line
MIN_DUR = 2.6     # shortest scene
LOGO = 15.0
END_SCREEN = 20.0

CH = {c: (t, n) for c, t, n in CHAPTERS}
KIND_LABEL = {"IMG": "ChatGPT image", "IMG+VEC": "ChatGPT image + vector overlay", "VEC": "Vector graphic",
              "MAP": "Map animation", "FOOT": "Licensed footage (fallback: ChatGPT image)", "LOGO": "CS Vault logo"}

# Lok Sabha seats per state/UT now (1971 basis) - Bill column = ceil(now x 1.5) per PRS rounding rule
STATES = {"Andhra Pradesh": 25, "Arunachal Pradesh": 2, "Assam": 14, "Bihar": 40, "Chhattisgarh": 11, "Goa": 2,
          "Gujarat": 26, "Haryana": 10, "Himachal Pradesh": 4, "Jharkhand": 14, "Karnataka": 28, "Kerala": 20,
          "Madhya Pradesh": 29, "Maharashtra": 48, "Manipur": 2, "Meghalaya": 2, "Mizoram": 1, "Nagaland": 1,
          "Odisha": 21, "Punjab": 13, "Rajasthan": 25, "Sikkim": 1, "Tamil Nadu": 39, "Telangana": 17, "Tripura": 2,
          "Uttar Pradesh": 80, "Uttarakhand": 5, "West Bengal": 42}
UTS = {"Andaman and Nicobar Islands": 1, "Chandigarh": 1, "Dadra and Nagar Haveli and Daman and Diu": 2, "Delhi": 7,
       "Jammu and Kashmir": 5, "Ladakh": 1, "Lakshadweep": 1, "Puducherry": 1}
SOUTH = ["Andhra Pradesh", "Karnataka", "Kerala", "Tamil Nadu", "Telangana"]


def words(t):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-()]*", t))


def ts(sec, srt=False):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}" if srt else f"{m:d}:{s:02d}"


def assign():
    t = 0.0
    n = 0
    for s in SCENES:
        n += 1
        s["id"] = f"S{n:03d}"
        if s["kind"] == "LOGO":
            s["dur"] = LOGO
        else:
            s["dur"] = round(max(MIN_DUR, s["hold"] + words(s["text"]) / WPS + BREATH + s["post"]), 2)
        s["start"] = round(t, 2)
        s["vo_start"] = round(t + s["hold"] if s["hold"] < 2.4 else t + 2.0, 2)
        t += s["dur"]
        s["end"] = round(t, 2)
        k = s["kind"]
        if k in ("IMG", "IMG+VEC", "FOOT"):
            s["file"] = "images/PENDING"
        elif k in ("VEC", "MAP"):
            s["file"] = f"graphics/{s['id']}_{k.lower()}"
        else:
            s["file"] = "logo/cs_vault_logo_15s.mov"
    per = {}
    for s in SCENES:
        if s["kind"] in ("IMG", "IMG+VEC", "FOOT"):
            c = 0 if s["ch"] == "C0" else int(s["ch"][1:])
            per[c] = per.get(c, 0) + 1
            s["img"] = f"CH{c:02d}_S{per[c]:02d}.png"
            s["file"] = "images/" + s["img"]
            if s["kind"] == "FOOT":
                s["footage"] = f"footage/{s['img'][:-4]}.mp4"
    return t


TOTAL = assign()
BYID = {s["id"]: s for s in SCENES}


def chapters():
    out = []
    for code, title, num in CHAPTERS:
        sc = [s for s in SCENES if s["ch"] == code]
        if sc:
            out.append((code, title, num, sc))
    return out


def w(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)


# ------------------------------------------------------------------ 02 script
def build_script():
    L = ["# Final narration script",
         "## India's Delimitation Bill Explained: Who Gains, Who Loses?",
         "*850 Seats, Women's Reservation and the Battle Over Federal Representation*\n",
         f"**Words:** {sum(words(s['text']) for s in SCENES)} · **Main runtime:** {ts(TOTAL)} (including the 15 s logo; "
         f"the 20 s end screen comes on top) · **Pace:** ~{round(WPS * 60)} wpm with chapter-card and graphic holds.  ",
         "**Facts current to:** 3 December 2026. Lines marked ⟲ must be re-checked on the day of voice recording "
         "(see `08_sources_and_fact_check.md`).\n",
         "**Voice direction:** calm, clear, unhurried and neutral, like a trusted public broadcaster. Pronounce numbers "
         "fully (\"eight hundred and twenty-four\"). Leave a beat after each chapter card.\n", "---\n"]
    recheck = ("nine opposition", "disputed", "official voting record", "16 December", "14 of India", "2029")
    for code, title, num, sc in chapters():
        L.append(f"### [{ts(sc[0]['start'])}] {(num + ': ') if num else ''}{title}\n")
        if code == "LOGO":
            L.append("*(CS Vault logo, 15 seconds, no narration.)*\n")
            continue
        para = []
        for s in sc:
            mark = " ⟲" if any(r in s["text"] for r in recheck) else ""
            para.append(s["text"] + mark)
        L.append(" ".join(para) + "\n")
    L.append(f"### [{ts(TOTAL)}] End screen (+20 s, not counted)\n")
    w("02_narration_script.md", "\n".join(L))


# ------------------------------------------------------------------ 03 storyboard
def build_storyboard():
    L = ["# Scene-by-scene storyboard\n",
         f"{len(SCENES)} scenes · main runtime {ts(TOTAL)} · durations are estimates from the narration pace; re-time "
         "to the recorded voice-over.\n",
         "**Asset types:** 🎨 ChatGPT image · 🎨+▦ ChatGPT image with vector overlay · ▦ vector graphic · 🗺 map "
         "animation · 🎥 licensed footage (with ChatGPT fallback) · ◆ logo.\n",
         "All maps, numbers and on-screen text are built in the edit (see `04d_graphics_and_maps_spec.md`). "
         "ChatGPT images never contain text, maps or real people.\n"]
    icon = {"IMG": "🎨", "IMG+VEC": "🎨+▦", "VEC": "▦", "MAP": "🗺", "FOOT": "🎥", "LOGO": "◆"}
    for code, title, num, sc in chapters():
        L.append(f"\n## {(num + ': ') if num else ''}{title}  ({ts(sc[0]['start'])}–{ts(sc[-1]['end'])})\n")
        for s in sc:
            L.append(f"### {s['id']} · {icon[s['kind']]} {KIND_LABEL[s['kind']]} · {ts(s['start'])}–{ts(s['end'])} "
                     f"({s['dur']:.1f} s)")
            if s["text"]:
                L.append(f"- **Narration:** “{s['text']}”")
            L.append(f"- **Visual:** {s['visual']}")
            if s["chars"]:
                L.append(f"- **Characters:** {', '.join({'K': 'Kavitha', 'M': 'Manoj'}[c] for c in s['chars'])}")
            if s["gfx"]:
                L.append(f"- **Graphics / overlay:** {s['gfx']}")
            L.append(f"- **Camera:** {s['cam']} · **Transition in:** {s['tr']}")
            if s["sfx"]:
                L.append(f"- **Sound:** {s['sfx']}")
            L.append(f"- **Asset:** `{s['file']}`" + (f" (or licensed `{s['footage']}`)" if s.get("footage") else ""))
            L.append("")
    w("03_storyboard.md", "\n".join(L))


# ------------------------------------------------------------------ 04 prompts
def chnum(code):
    return 0 if code == "C0" else int(code[1:])


def fill(text):
    def ref(m):
        s = BYID[m.group(1)]
        return f"`{s['img']}`" + (" (if that fallback was generated)" if s["kind"] == "FOOT" else "")
    return re.sub(r"\{(S\d{3})\}", ref, text)


def full_prompt(s):
    d = IP.P[s["id"]]
    title, num = CH[s["ch"]]
    head = (f"[IMAGE {s['img'][:-4]} | Chapter {chnum(s['ch'])}: {title} | storyboard scene {s['id']}"
            + (" | FALLBACK for licensed footage" if s["kind"] == "FOOT" else "") + "]")
    L = [head, "", "FORMAT: " + IP.FORMAT, "", "VISUAL STYLE (identical for every image in this series): " + IP.STYLE_BLOCK,
         "", "SCENE AND COMPOSITION: " + fill(d["sub"]), "", "CAMERA ANGLE, FRAMING AND PERSPECTIVE: " + d["cam"],
         "", "LIGHTING, COLOUR PALETTE AND ATMOSPHERE: " + d["light"]]
    if d["people"]:
        L += ["", ("CHARACTERS (appearance, clothing, expression): " if s["chars"] else "PEOPLE: ") + d["people"]]
    L += ["", "BACKGROUND AND ENVIRONMENT: " + d["bg"]]
    if d["overlay"]:
        L += ["", "SPACE FOR EDITING: " + d["overlay"]]
    if d["cont"]:
        L += ["", "CONTINUITY: " + fill(d["cont"])]
    L += ["", "RESTRICTIONS (negative prompt): " + " ".join(IP.NEG[n] for n in d["neg"])]
    return "\n".join(L)


def build_prompts():
    imgs = [s for s in SCENES if s["kind"] in ("IMG", "IMG+VEC", "FOOT")]
    assert set(IP.P) == {s["id"] for s in imgs}, "image_prompts.py must cover exactly the image scenes"
    for s in imgs:
        assert s["text"].startswith(IP.P[s["id"]]["check"]), (s["id"], s["text"])
    req = [s for s in imgs if s["kind"] != "FOOT"]
    fb = [s for s in imgs if s["kind"] == "FOOT"]
    L = ["# ChatGPT image prompts (chapter by chapter)\n",
         "**ChatGPT generates every image. These prompts are ready to paste as they are; Claude does not generate images.**\n",
         f"**{len(req)} required scene images + {len(fb)} fallback images** (fallbacks only where licensed footage is not "
         "available) **+ 2 character reference sheets + 2 thumbnail backgrounds**. Totals by chapter are in "
         "[`04e_image_prompt_checklist.md`](04e_image_prompt_checklist.md).\n",
         "**Not in this file, on purpose:** maps, statistics, charts, seat counts, vote counts, timelines and "
         "constitutional diagrams. These are vector graphics built in the edit from "
         "[`04d_graphics_and_maps_spec.md`](04d_graphics_and_maps_spec.md), so they stay accurate.\n",
         "## How to use these prompts",
         "1. **Characters first:** generate `REF_KAVITHA.png` and `REF_MANOJ.png` from "
         "[`04c_character_reference_prompts.md`](04c_character_reference_prompts.md). Check them carefully. They "
         "are the identity lock for the whole film.",
         "2. **One chapter per ChatGPT conversation**, in order (CH00 → CH10). Paste the **session primer** first, then "
         "the prompts one at a time.",
         "3. **Attach the reference sheet** wherever a prompt says *Attach*, and say: \"Keep this person identical to "
         "the attached reference sheet.\"",
         "4. **Save each image under its exact file name** (for example `CH03_S01.png`) in "
         "`generated/images/cs-vault-delimitation/`.",
         "5. **Reject and regenerate** if an image shows any text or numbers, a map, a flag or emblem, a recognisable "
         "real person, a changed character outfit, distorted hands, or an over-literal copy of a real building.",
         "6. **Fallback images** (marked FALLBACK) are only needed if licensed footage for that scene can't be obtained.",
         "7. **Regenerating:** paste the same prompt plus a one-line correction (for example \"Same image, but the saree "
         "border must be maroon, and remove the writing on the wall\"). Don't rewrite the prompt.\n",
         "## Session primer (paste once at the start of each chapter's conversation)\n```text",
         "You are creating illustrations for a factual, politically neutral documentary about India's Parliament and "
         "elections. Every image must follow this visual style exactly: " + IP.STYLE_BLOCK + " Format: " + IP.FORMAT +
         " Global restrictions for every image: " + IP.NEG["base"] + " " + IP.NEG["people"] +
         " When I attach a character reference sheet, keep that person's face, age, hairstyle, glasses or moustache, "
         "clothing colours, jewellery and watch side identical. Generate one image per prompt.",
         "```\n"]
    P = []
    for code, title, num, sc in chapters():
        si = [s for s in sc if s["kind"] in ("IMG", "IMG+VEC", "FOOT")]
        if not si:
            continue
        L.append(f"\n---\n\n## CH{chnum(code):02d}: {(num + ': ') if num else ''}{title}  ({len(si)} image"
                 f"{'s' if len(si) > 1 else ''})\n")
        for s in si:
            d = IP.P[s["id"]]
            tag = {"IMG": "ChatGPT image", "IMG+VEC": "ChatGPT image (vector overlay added in edit)",
                   "FOOT": "FALLBACK image (only if licensed footage is unavailable)"}[s["kind"]]
            att = (" · **Attach:** " + ", ".join(f"`{IP.REFS[c]['file']}`" for c in s["chars"])) if s["chars"] else ""
            L.append(f"### `{s['img']}` · scene {s['id']} · {ts(s['start'])} · {tag}{att}")
            L.append(f"*Narration:* “{s['text']}”\n")
            L.append("```text\n" + full_prompt(s) + "\n```\n")
            P.append(f"===== {s['img']} ({s['id']}, {tag}) =====\n{full_prompt(s)}\n")
    L.append("\n---\n\n## Thumbnail backgrounds (text and map are added in the edit)\n")
    for f, d in IP.THUMBS.items():
        body = "\n".join([f"[THUMBNAIL {f[:-4]}]", "", "FORMAT: 16:9 landscape, 1920x1080, high-contrast YouTube "
                          "thumbnail composition.", "", "VISUAL STYLE: " + IP.STYLE_BLOCK, "",
                          "SCENE AND COMPOSITION: " + d["sub"], "", "CAMERA ANGLE, FRAMING AND PERSPECTIVE: " + d["cam"], "",
                          "LIGHTING, COLOUR PALETTE AND ATMOSPHERE: " + d["light"], "", "BACKGROUND: " + d["bg"], "",
                          "RESTRICTIONS (negative prompt): " + " ".join(IP.NEG[n] for n in ("base",) + d["neg"]) +
                          " No people."])
        L.append(f"### `{f}`\n```text\n{body}\n```\n")
        P.append(f"===== {f} =====\n{body}\n")
    w("04_image_prompts.md", "\n".join(L))
    refs = build_refs()
    primer = L[L.index("## Session primer (paste once at the start of each chapter's conversation)\n```text") + 1]
    head = ["CS VAULT - INDIA'S DELIMITATION BILL EXPLAINED - CHATGPT IMAGE PROMPTS (PLAIN TEXT)",
            f"{len(req)} required scene images + {len(fb)} conditional fallback images + 2 character reference sheets "
            "+ 2 thumbnail backgrounds.",
            "Order: 1) reference sheets  2) for each chapter, a new conversation: paste the SESSION PRIMER, then each "
            "prompt  3) thumbnails.",
            "Save every image under the exact file name shown in its header. Maps, charts and numbers are NOT images "
            "(vector graphics are built in the edit).", "",
            "===== SESSION PRIMER (paste once at the start of each chapter conversation) =====", primer, ""]
    head += [f"===== {f} (CHARACTER REFERENCE - generate first) =====\n{b}\n" for f, b in refs]
    w("04b_image_prompts_plain.txt", "\n".join(head + P))
    build_checklist(imgs)


def build_refs():
    R = ["# Character reference sheets: generate these first\n",
         "Kavitha (Chennai) and Manoj (Patna) are **fictional ordinary voters** who open and close the film. They are not "
         "real people and must not resemble any public figure. Each appears **3 times**, so they get equal screen "
         "presence and are never shown as taking a political side.\n",
         "**Workflow:**",
         "1. Generate each sheet in its own ChatGPT conversation. Regenerate until the face is clear and the outfit is "
         "exactly as described.",
         "2. Save the sheets as `REF_KAVITHA.png` and `REF_MANOJ.png` in `generated/images/cs-vault-delimitation/refs/`.",
         "3. Attach the sheet to every scene prompt that names the character. Never generate a character scene without it.",
         "4. Check every character image against the **consistency checklist** below before accepting it.\n"]
    out = []
    appears = {c: [s for s in SCENES if c in s["chars"] and s["kind"] in ("IMG", "IMG+VEC")] for c in IP.REFS}
    for c, r in IP.REFS.items():
        body = "\n".join([
            f"[CHARACTER REFERENCE SHEET: {r['name'].upper()}]", "",
            "FORMAT: 16:9 landscape, 1920x1080.", "",
            "VISUAL STYLE: " + IP.STYLE_BLOCK, "",
            "LAYOUT: a clean character reference sheet on a plain warm-grey studio background, the SAME person shown "
            "four times in a row, evenly spaced and the same scale: (1) full body, front view; (2) full body, "
            "three-quarter view facing left; (3) full body, side profile facing right; (4) head-and-shoulders close-up, "
            "front view. Neutral standing pose, arms relaxed.", "",
            "CHARACTER: " + r["desc"], "",
            f"DETAIL: in the close-up, the left hand is raised slightly to show {IP.INK}.", "",
            "LIGHTING: even, soft studio lighting from the front-left, gentle shadows, true-to-life skin tone and "
            "fabric colours (no colour grade on this sheet).", "",
            "EXPRESSION: neutral and friendly in all four views.", "",
            "RESTRICTIONS (negative prompt): " + IP.NEG["base"] + " No labels or name text on the sheet. Do not make "
            "the person resemble any real celebrity or politician. Same face, outfit and accessories in all four views; "
            "no costume changes."])
        R.append(f"## `{r['file']}`  ({r['name']}, used in " +
                 ", ".join(f"`{s['img']}`" for s in appears[c]) + ")\n")
        R.append("```text\n" + body + "\n```\n")
        out.append((r["file"], body))
    R += ["## Consistency checklist (tick for every character image)\n",
          "| Check | Kavitha | Manoj |", "|---|---|---|",
          "| Face matches the sheet (shape, age, skin tone) | ☐ | ☐ |",
          "| Hair | long single braid, white jasmine, centre parting | short, side-parted, grey at the temples |",
          "| Face details | thin black rectangular glasses, small maroon bindi | thin black-and-grey moustache, clean-shaven |",
          "| Clothing | mustard saree, maroon border, maroon blouse, pallu on LEFT shoulder | sky-blue/white check half-sleeve shirt, dark-grey trousers, black belt |",
          "| Jewellery / watch | gold studs, thin gold chain, black watch on RIGHT wrist | steel watch on LEFT wrist |",
          "| Election ink | none in the queue image (before voting); left index nail afterwards | same |",
          "| No resemblance to a real public figure | ☐ | ☐ |\n"]
    w("04c_character_reference_prompts.md", "\n".join(R))
    return out


def build_checklist(imgs):
    L = ["# Image prompt checklist\n",
         "Tick each image when it has been generated, checked and saved under its exact name. Maps, charts, counts and "
         "diagrams are **not** images: they're listed per chapter as vector work so nothing is missed.\n",
         "## Totals\n", "| Chapter | Required images | Fallback images (if no licensed footage) | Vector graphics / maps (not AI) |",
         "|---|---:|---:|---:|"]
    tr = tf = tv = 0
    for code, title, num, sc in chapters():
        if code == "LOGO":
            continue
        r = sum(1 for s in sc if s["kind"] in ("IMG", "IMG+VEC"))
        f = sum(1 for s in sc if s["kind"] == "FOOT")
        v = sum(1 for s in sc if s["kind"] in ("VEC", "MAP"))
        tr, tf, tv = tr + r, tf + f, tv + v
        L.append(f"| CH{chnum(code):02d} {title} | {r} | {f} | {v} |")
    L += [f"| **Total** | **{tr}** | **{tf}** | **{tv}** |", "",
          f"Plus **2 character reference sheets** (generate first) and **2 thumbnail backgrounds**. Image prompts in total: "
          f"**{tr + tf + 4}** ({tr + 4} if all footage is licensed).\n",
          "## Reference sheets (generate first)\n",
          "| ✓ | File | Notes |", "|---|---|---|",
          "| ☐ | `refs/REF_KAVITHA.png` | 4 views; check the outfit against the description |",
          "| ☐ | `refs/REF_MANOJ.png` | 4 views; check the outfit against the description |\n"]
    for code, title, num, sc in chapters():
        if code == "LOGO":
            continue
        si = [s for s in sc if s["kind"] in ("IMG", "IMG+VEC", "FOOT")]
        vs = [s for s in sc if s["kind"] in ("VEC", "MAP")]
        L.append(f"## CH{chnum(code):02d}: {title}\n")
        if si:
            L += ["| ✓ | File | Scene | Time | Type | Attach | Key checks |", "|---|---|---|---|---|---|---|"]
            for s in si:
                typ = {"IMG": "Image", "IMG+VEC": "Image + overlay space", "FOOT": "Fallback"}[s["kind"]]
                att = ", ".join(IP.REFS[c]["file"] for c in s["chars"]) or "—"
                neg = IP.P[s["id"]]["neg"]
                chk = ["no text"] + (["character match"] if s["chars"] else []) + \
                      (["no emblem/flag; not a replica"] if "official" in neg else []) + \
                      (["anonymous people"] if "people" in neg else []) + (["no gavel"] if "court" in neg else []) + \
                      (["period look, no real figures"] if "history" in neg else [])
                L.append(f"| ☐ | `{s['img']}` | {s['id']} | {ts(s['start'])} | {typ} | {att} | {'; '.join(chk)} |")
        else:
            L.append("*(No images: all vector.)*")
        if vs:
            L.append(f"\n*Vector / map work in this chapter (built in the edit, see 04d):* " +
                     ", ".join(f"{s['id']} ({'map' if s['kind'] == 'MAP' else 'vector'})" for s in vs) + "\n")
    w("04e_image_prompt_checklist.md", "\n".join(L))


# ------------------------------------------------------------------ 04d graphics spec
def build_graphics():
    g = [s for s in SCENES if s["kind"] in ("VEC", "MAP", "IMG+VEC") or (s["kind"] == "FOOT" and s["gfx"])]
    L = ["# Graphics, maps and seat-count specification\n",
         "Every number, map and word on screen is built in the edit as a vector graphic, never by an image generator.\n",
         "## Design system (CS Vault, delimitation edition)",
         "| Token | Value | Use |", "|---|---|---|",
         "| Background | `#0E1A2B` deep navy (paper-grain texture at 6%) | all graphic plates |",
         "| Ink | `#F2EDE4` warm off-white | text, outlines |",
         "| Accent | `#E8A33D` saffron-amber | highlights, the women's-reservation third, \"Bill\" values |",
         "| Secondary | `#2F8F83` teal-green | comparison values, second group |",
         "| Decrease | `#C2553F` muted brick | falls / defeat only |",
         "| Neutral | `#8A94A6` slate grey | inactive, disputed |",
         "| Type | **Inter** (or Noto Sans) — Bold for numbers, Regular for labels; min 42 px at 1080p; max 8 words per line | |",
         "| Motion | ease-in-out 12–18 frames; counters 1.0–1.5 s; nothing faster than 8 frames | |",
         "| Source line | 22 px, 70% opacity, bottom-left, e.g. \"Source: PRS Legislative Research\" | every data graphic |",
         "",
         "**Neutrality rules:** no party colours (saffron is used as a brand accent only, never paired with party "
         "symbols), no party symbols, no photos or drawings of politicians, no names in the cross-voting graphic. "
         "Projections are always tagged \"projection\"; schematics are tagged \"illustration\".\n",
         "## Map rules (mandatory)",
         "1. **Base map:** the official *Political Map of India* from the Survey of India (onlinemaps.surveyofindia.gov.in), "
         "traced to vector. It must show India's external boundaries exactly as the Survey of India depicts them, "
         "including the whole of Jammu & Kashmir and Ladakh. Publishing an incorrect external boundary of India is an "
         "offence under Indian law; never use a generic world-map outline.",
         "2. **State boundaries:** from the same SoI map (28 states, 8 UTs as of 2026).",
         "3. **Constituency layer:** Election Commission of India parliamentary-constituency maps (2008 delimitation); "
         "community shapefiles (e.g. DataMeet) are acceptable only after checking alignment to the SoI outline. Inside-state "
         "\"redraw\" animations that do not use real future boundaries must be tagged **illustration**.",
         "4. Simplify lines for screen (keep shape), but never move a border. Keep islands (Andaman & Nicobar, Lakshadweep) visible.",
         "5. Before export, check every map against the SoI reference at 200% zoom.\n",
         "## Seat table (use for every seat counter)\n",
         "\"Now\" = current Lok Sabha seats (1971 basis, 543 total). \"Bill\" = now × 1.5, odd counts rounded up "
         "(PRS rule) → **824 total**. Verify against the PRS annexure before locking graphics.\n",
         "| State / UT | Now | Bill |", "|---|---:|---:|"]
    for name, n in list(STATES.items()) + list(UTS.items()):
        L.append(f"| {name}{' (UT)' if name in UTS else ''} | {n} | {math.ceil(n * 1.5)} |")
    sn, sb = sum(STATES[s] for s in SOUTH), sum(math.ceil(STATES[s] * 1.5) for s in SOUTH)
    tn, tb = sum(STATES.values()) + sum(UTS.values()), sum(math.ceil(v * 1.5) for v in list(STATES.values()) + list(UTS.values()))
    L += [f"| **States total** | {sum(STATES.values())} | {sum(math.ceil(v * 1.5) for v in STATES.values())} (ceiling 815) |",
          f"| **UTs total** | {sum(UTS.values())} | {sum(math.ceil(v * 1.5) for v in UTS.values())} (ceiling 35) |",
          f"| **India** | **{tn}** | **{tb}** (ceiling 850) |",
          f"| Five southern states | {sn} ({sn / tn:.1%}) | {sb} ({sb / tb:.1%}) |\n",
          "**Projection (PRS, projected 2027 population, 543 seats, no freeze; used only in Chapter 3):** Tamil Nadu 29, "
          "Kerala 14, Uttar Pradesh 92, Bihar 50.  \n**People per MP vs national average (PRS, projected 2027, under the "
          "Bill):** Tamil Nadu ≈ 32% below, Bihar ≈ 22% above.  \n**Votes:** April 2026: 298–230 (528 voting, 352 needed). "
          "Lok Sabha 1 Dec 2026: 363–166 (353 needed if 529 voted). Rajya Sabha 3 Dec 2026: 177–65.\n",
          "## Graphic list (built in the edit)\n",
          "| Scene | Time | Type | What to build | Data / notes |", "|---|---|---|---|---|"]
    for s in g:
        typ = {"VEC": "Vector", "MAP": "Map", "IMG+VEC": "Overlay on image", "FOOT": "Overlay on footage"}[s["kind"]]
        L.append(f"| {s['id']} | {ts(s['start'])} | {typ} | {s['visual'] if s['kind'] in ('VEC', 'MAP') else '—'} | "
                 f"{s['gfx'] or '—'} |")
    L.append("\n**Chapter cards:** title in Inter Bold 72 px, chapter number above in amber small caps, centred, over "
             "the first 2 s of each chapter's first scene with a soft 12-frame fade. Lower-thirds: 48 px label on a "
             "60%-opacity navy bar.\n")
    w("04d_graphics_and_maps_spec.md", "\n".join(L))
    return g


# ------------------------------------------------------------------ CSV + SRT
def build_csv():
    with open(os.path.join(OUT, "06b_edit_timeline.csv"), "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f)
        c.writerow(["scene", "chapter", "start", "end", "duration_s", "vo_start", "asset_type", "asset_file",
                    "footage_option", "narration", "camera", "transition_in", "sound", "graphics_overlay"])
        for s in SCENES:
            c.writerow([s["id"], CH[s["ch"]][0], ts(s["start"], True), ts(s["end"], True), f"{s['dur']:.2f}",
                        ts(s["vo_start"], True), KIND_LABEL[s["kind"]], s["file"], s.get("footage", ""), s["text"],
                        s["cam"], s["tr"], s["sfx"], s["gfx"]])
        c.writerow(["END", "End screen", ts(TOTAL, True), ts(TOTAL + END_SCREEN, True), f"{END_SCREEN:.2f}", "",
                    "End screen", "", "", "", "", "cut", "Music tail", "Subscribe + 2 video elements"])


def cues(text, n=84):
    sent = re.split(r"(?<=[.?!:,;])\s+", text)
    out, cur = [], ""
    for p in sent:
        if len(cur) + len(p) + 1 <= n:
            cur = (cur + " " + p).strip()
        else:
            if cur:
                out.append(cur)
            while len(p) > n:
                cut = p.rfind(" ", 0, n)
                out.append(p[:cut]); p = p[cut + 1:]
            cur = p
    if cur:
        out.append(cur)
    return out


def two_lines(t, width=42):
    lines = textwrap.wrap(t, width)
    if len(lines) <= 2:
        return "\n".join(lines)
    mid = len(t) // 2
    cut = t.rfind(" ", 0, mid + 6)
    return t[:cut] + "\n" + t[cut + 1:]


def build_srt():
    L, n = [], 0
    for s in SCENES:
        if not s["text"]:
            continue
        span = s["end"] - BREATH - s["post"] - s["vo_start"]
        parts = cues(s["text"])
        tot = sum(len(p) for p in parts)
        t = s["vo_start"]
        for p in parts:
            d = span * len(p) / tot
            n += 1
            L.append(f"{n}\n{ts(t, True)} --> {ts(t + d - 0.04, True)}\n{two_lines(p)}\n")
            t += d
    w("06c_subtitles_en.srt", "\n".join(L))
    return n



# ------------------------------------------------------------------ 09 voice-recording script (narrator's own voice)
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
FACT_RE = [rf"\b(?:\d{{1,2}} )?(?:{MONTHS})(?: \d{{4}})?\b", r"\bArticles? \d+\b",
           r"\b\d+(?:st|nd|rd|th) Amendment(?: Bill)?\b", r"\b(?:19|20)\d{2}s?\b", r"\b\d+\b"]
SECTION_FILES = {"C0": "VO_01_cold_open", "INTRO": "VO_02_cs_vault_intro", "C1": "VO_03_ch1_drawing_the_map",
                 "C2": "VO_04_ch2_the_freeze", "C3": "VO_05_ch3_southern_question", "C4": "VO_06_ch4_april_to_november",
                 "C5": "VO_07_ch5_850_or_824", "C6": "VO_08_ch6_womens_reservation", "C7": "VO_09_ch7_lines_on_a_map",
                 "C8": "VO_10_ch8_the_vote", "C9": "VO_11_ch9_what_happens_next", "C10": "VO_12_closing",
                 "OUTRO": "VO_13_end_screen_subscribe"}


def spans(text, st):
    fs = []
    for pat in FACT_RE:
        fs += [(m.start(), m.end()) for m in re.finditer(pat, text)]
    for term in VO.LEGAL_TERMS:
        fs += [(m.start(), m.end()) for m in re.finditer(re.escape(term), text)]
    fs.sort()
    merged = []
    for a, b in fs:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    out = [(a, b, "F") for a, b in merged]
    for ph in st:
        m = re.search(r"(?<![A-Za-z])" + re.escape(ph) + r"(?![A-Za-z])", text)
        if m and not any(m.start() < b and m.end() > a for a, b, _ in out):
            out.append((m.start(), m.end(), "E"))
    return sorted(out)


def marked(text, st, md):
    res, i = "", 0
    for a, b, k in spans(text, st):
        seg = text[a:b]
        res += text[i:a] + (f"**{seg}**" if md else seg.upper()) if k == "F" else text[i:a] + f"*{seg}*"
        i = b
    return res + text[i:]


def vo_line(sid, text, dd, md):
    tag = (lambda x: f"*[{x}]*") if md else (lambda x: f"[{x}]")
    pre = [f"[{sid}]"] if md is not None else []
    if dd.get("slow"):
        pre.append(tag("SLOW"))
    if dd.get("d"):
        pre.append(tag(dd["d"]))
    body = marked(text, dd.get("st", []), md)
    if dd.get("beat"):
        body += " " + dd["beat"]
    if dd.get("rc"):
        body += " " + tag("RE-CHECK")
    return " ".join(pre + [body])


def strip_vo(line):
    line = re.sub(r"\*?\[[^\]]*\]\*?", "", line)
    line = line.replace("**", "").replace("*", "")
    line = re.sub(r"\s\|\|?(?=\s|$)", "", line)
    return re.sub(r"\s+", " ", line).strip()


def mmss(sec):
    sec = int(round(sec))
    return f"{sec // 60}:{sec % 60:02d}"


def vo_sections():
    """(key, number, title, scenes, screen_start, screen_dur) in recording order."""
    secs, n = [], 0
    for code, title, num, sc in chapters():
        if code == "LOGO":
            n += 1
            secs.append(("INTRO", n, "CS Vault introduction (over the logo sting)", sc, sc[0]["start"], sc[0]["dur"]))
            continue
        n += 1
        label = f"{num}: {title}" if num and num != "Closing" else ("Closing: " + title if num == "Closing" else title)
        secs.append((code, n, label, sc, sc[0]["start"], sum(s["dur"] for s in sc)))
    n += 1
    secs.append(("OUTRO", n, "End screen: subscribe", [], TOTAL, END_SCREEN))
    return secs


def check_vo(md_lines):
    texts = [s["text"] for s in SCENES if s["text"]]
    joined = " ".join(texts)
    res = []
    got = [strip_vo(l) for l in md_lines]
    bad = [(t, g) for t, g in zip(texts, got) if t != g]
    res.append(("Recording script vs approved narration (scenes.py)",
                len(got) == len(texts) and not bad, f"{len(texts)} lines compared word for word"
                + ("" if not bad else f"; mismatches: {bad[:3]}")))
    s02 = open(os.path.join(OUT, "02_narration_script.md"), encoding="utf-8").read().replace(" ⟲", "")
    miss02 = [t for t in texts if t not in s02]
    res.append(("Approved narration script (02)", not miss02, f"{len(texts) - len(miss02)}/{len(texts)} lines found verbatim"))
    s03 = open(os.path.join(OUT, "03_storyboard.md"), encoding="utf-8").read()
    miss03 = [t for t in texts if t not in s03]
    res.append(("Storyboard (03)", not miss03, f"{len(texts) - len(miss03)}/{len(texts)} lines found verbatim"))
    srt = open(os.path.join(OUT, "06c_subtitles_en.srt"), encoding="utf-8").read().strip().split("\n\n")
    cue_txt = " ".join(" ".join(b.split("\n")[2:]) for b in srt)
    res.append(("Subtitles (06c)", re.sub(r"\s+", " ", cue_txt) == joined,
                f"{len(srt)} cues; joined cue text {'equals' if re.sub(r'\s+', ' ', cue_txt) == joined else 'differs from'} the narration"))
    with open(os.path.join(OUT, "06b_edit_timeline.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["narration"]]
    csv_ok = [r["narration"] for r in rows] == texts
    res.append(("Edit timeline (06b)", csv_ok, f"{len(rows)} narrated scenes; narration column {'matches' if csv_ok else 'differs'}"))
    return res


def build_vo():
    secs = vo_sections()
    nw = sum(words(s["text"]) for s in SCENES)
    wi, wo = words(VO.INTRO["text"]), words(VO.OUTRO["text"])
    sp_main = nw / WPS
    sp_total = (nw + wi + wo) / WPS
    rc_ids = [k for k, v in VO.D.items() if v.get("rc")]

    def sec_rows(md):
        L, plain_lines = [], []
        for key, n, title, sc, st0, dur in secs:
            if key == "INTRO":
                spoken = wi / WPS
                head = f"SECTION {n:02d} · {title}"
                timing = f"Screen {ts(st0)}–{ts(st0 + dur)} ({mmss(dur)}) · Spoken ≈ {mmss(spoken)} · Record as {SECTION_FILES[key]}.wav"
                d = dict(d=VO.INTRO["d"], st=VO.INTRO["st"], beat="||")
                line = vo_line("NEW", VO.INTRO["text"], d, md)
                note = f"[NEW LINE, added at your request; it is not in the approved script. Placement: {VO.INTRO['where']}]"
            elif key == "OUTRO":
                spoken = wo / WPS
                head = f"SECTION {n:02d} · {title}"
                timing = f"Screen {ts(st0)}–{ts(st0 + dur)} (end screen, outside the main runtime) · Spoken ≈ {mmss(spoken)} · Record as {SECTION_FILES[key]}.wav"
                d = dict(d=VO.OUTRO["d"], st=VO.OUTRO["st"])
                line = vo_line("NEW", VO.OUTRO["text"], d, md)
                note = f"[NEW LINE, added at your request; it is not in the approved script. Placement: {VO.OUTRO['where']}]"
            else:
                spoken = sum(words(s["text"]) for s in sc) / WPS
                head = f"SECTION {n:02d} · {title}"
                timing = (f"Screen {ts(st0)}–{ts(st0 + dur)} ({mmss(dur)}) · Spoken ≈ {mmss(spoken)} · "
                          f"{sum(words(s['text']) for s in sc)} words · Record as {SECTION_FILES[key]}.wav")
            if md:
                L += [f"## {head}", f"*[{timing}]*  "] + ([f"*[Tone: {VO.SECTION_TONE[key]}]*"] if key in VO.SECTION_TONE else [])
            else:
                L += ["=" * 72, head, f"[{timing}]"] + ([f"[Tone: {VO.SECTION_TONE[key]}]"] if key in VO.SECTION_TONE else [])
            if key in ("INTRO", "OUTRO"):
                L += ["", (f"*{note}*" if md else note), "", line, ""]
                continue
            if key in VO.CHAPTER_TITLES:
                t = VO.CHAPTER_TITLES[key]
                card = (f"[CHAPTER CARD on screen: 2-second silent beat. OPTIONAL spoken title, read only if you approve it: "
                        f"\"{t}\"]")
                L += ["", f"*{card}*" if md else card]
            L.append("")
            for s in sc:
                ln = vo_line(s["id"], s["text"], VO.D.get(s["id"], {}), md)
                plain_lines.append(ln)
                L.append(ln + ("  " if md else ""))
            L.append("")
            if key == "C0":
                L += [("*[LOGO STING STARTS: go straight into Section 02.]*" if md else "[LOGO STING STARTS: go straight into Section 02.]"), ""]
            if key == "C10":
                L += [("*[2 seconds of silence, then the end screen.]*" if md else "[2 seconds of silence, then the end screen.]"), ""]
        return L, plain_lines

    legend_md = [
        "## How to read this script",
        "| Mark | Meaning |", "|---|---|",
        "| `[S014]` | Scene number: links the line to the storyboard and timeline. **Don't read it.** |",
        "| *[ ... ]* | Any text in square brackets is a direction. **Never read it aloud.** |",
        "| **bold** | A key fact (date, Article, amendment, figure or legal term). Say it clearly and slightly slower. |",
        "| *italic* | Stress this word or phrase. |",
        "| `\\|` | Short pause, about half a second. |",
        "| `\\|\\|` | Longer pause, about one second (end of a thought, or let a graphic land). |",
        "| *[SLOW]* | Slow down for the whole line (numbers or legal terms). |",
        "| *[RE-CHECK]* | Fact to confirm on recording day (see the re-check list below). |",
        "",
        "Each line starts on a new row, so you can breathe between lines. Commas and colons are natural mini-pauses; the marks only add pauses the punctuation doesn't show.",
        "",
    ]
    legend_txt = [
        "HOW TO READ THIS SCRIPT",
        "  [S014]        scene number: links the line to the storyboard and timeline. Don't read it.",
        "  [ ... ]       anything in square brackets is a direction. Never read it aloud.",
        "  CAPITALS      a key fact (date, Article, amendment, figure or legal term). Say it clearly, slightly slower.",
        "  *word*        stress this word or phrase.",
        "  |             short pause, about half a second.",
        "  ||            longer pause, about one second.",
        "  [SLOW]        slow down for the whole line.",
        "  [RE-CHECK]    fact to confirm on recording day.",
        "  Commas and colons are natural mini-pauses; the marks only add pauses the punctuation doesn't show.",
        "",
    ]
    setup = [
        "Format: WAV, 48 kHz, 24-bit, mono. Peaks around -6 dBFS; no compression or effects while recording (the edit adds them).",
        "Room: a quiet, soft-furnished room (cupboard of clothes, curtains, sofa). Fans, AC and phones off.",
        "Microphone: about a hand's width (15-20 cm) from your mouth, slightly off to one side, with a pop filter.",
        "At the start of every file: 5 seconds of silence (room tone) for noise clean-up, then say a short slate such as 'Section three, take one' (the editor cuts it).",
        "One WAV file per section, named as shown (VO_03_ch1_drawing_the_map.wav). Keep the best take; delete or rename the rest (e.g. _t2).",
        "If you fluff a line: pause 2 seconds and restart the whole line. Don't stop the recording; the editor cuts the best version.",
        "Re-record a single line as a pick-up named by scene: VO_PU_S102.wav. Match the distance and level of the main take.",
        "Speak to one viewer, not an audience: clear, warm, neutral. Not a newsreader, not a speech.",
        "Drink water between sections; record the whole script in one session if you can, so your voice matches.",
    ]
    secL_md, lines_md = sec_rows(True)
    secL_txt, _ = sec_rows(False)
    checks = check_vo(lines_md)
    diffs = [
        f"**Added: CS Vault introduction** (Section 02, {wi} words, ≈ {mmss(wi / WPS)}). Not in the approved script, storyboard, subtitles or timeline. "
        "It is spoken over the logo sting, so the 9:42 runtime and every chapter timestamp stay the same. The sting's music must duck under the voice; "
        "the editing guide previously said the sting runs unchanged. **Word count:** the spoken words inside the main runtime become "
        f"{nw + wi}, slightly over the 1,100-1,250 target. A shorter option is \"Welcome to CS Vault.\" ({words('Welcome to CS Vault.')} words, total {nw + 4}).",
        f"**Added: subscribe closing** (Section 13, {wo} words, ≈ {mmss(wo / WPS)}). Not in the approved script, storyboard, subtitles or timeline. "
        "It plays over the 20-second end screen, outside the main runtime, so no timing changes.",
        "**Optional: spoken chapter titles.** Printed inside brackets, so they are not read unless you approve them. Each fits the existing 2-second chapter-card hold, so no timing change if used.",
        "**Subtitles and timeline don't include the two new lines.** If you approve them, add two subtitle cues (0:34 and 9:43) after the re-sync.",
        "**Timings are estimates.** The storyboard, CSV and SRT assume about 147 words per minute. Your real pace will differ: the editor re-times each scene to your recording (see `09b_vo_sync_sheet.csv` and `06_editing_instructions.md`).",
        "**Voice direction wording.** `02_narration_script.md` says \"like a trusted public broadcaster\" and `05_music_and_sound.md` says \"gender at the producer's choice\". You asked for a documentary narrator, not a newsreader, and you are the narrator. This script follows your instruction; the narration words are unchanged.",
        "**Wording.** No narration word has been changed. Four optional rewordings for easier delivery are in Appendix B and are **not** applied.",
    ]
    rc_txt = ("Lines marked [RE-CHECK] (" + ", ".join(rc_ids) + ") depend on facts current to 3 December 2026: women's reservation timing (2029), "
              "the cross-voting reports, the 15-day condonation window (ends 16 December), the ratification requirement and count, and presidential assent. "
              "Check them against `08_sources_and_fact_check.md` on recording day. If anything has changed, tell me before you record those lines: "
              "I'll update the approved wording (with your approval) so the script, subtitles and timeline stay in sync.")
    head_md = [
        "# Final voice-recording script",
        "## India's Delimitation Bill Explained: Who Gains, Who Loses?",
        "*850 Seats, Women's Reservation and the Battle Over Federal Representation*  ",
        "**Narrator:** you, in your own voice. No AI narration, no text-to-speech, no synthetic voices. The narration track stays a placeholder in the edit until you deliver your recordings.\n",
        "| | |", "|---|---|",
        f"| Approved narration | {nw} words, unchanged |",
        f"| New lines (your request) | CS Vault intro {wi} words · subscribe close {wo} words |",
        f"| Main runtime (on screen) | **{ts(TOTAL)}** including the 15 s logo, unchanged · end screen +20 s |",
        f"| Estimated spoken audio | main narration ≈ **{mmss(sp_main)}** · with intro ≈ {mmss(sp_main + wi / WPS)} · all lines ≈ **{mmss(sp_total)}** |",
        "| Estimated session | 45-60 minutes, including retakes and pick-ups |",
        f"| Sections | {len(secs)} (one WAV file each) |",
        "| Facts current to | 3 December 2026 |",
        "",
        "Plain-text version for reading from a phone or tablet: [`09a_voice_recording_script_plain.txt`](09a_voice_recording_script_plain.txt). Timeline sync sheet: [`09b_vo_sync_sheet.csv`](09b_vo_sync_sheet.csv).\n",
        "---\n",
    ] + legend_md + ["## Before you record", ""] + [f"- {x}" for x in setup] + ["", f"**Re-check list.** {rc_txt}", "", "---\n"]
    summary = ["## Section durations", "", "| # | Section | On screen | Screen time | Spoken (est.) | File |", "|---|---|---|---|---|---|"]
    for key, n, title, sc, st0, dur in secs:
        sp = (wi if key == "INTRO" else wo if key == "OUTRO" else sum(words(s["text"]) for s in sc)) / WPS
        summary.append(f"| {n:02d} | {title} | {ts(st0)} | {mmss(dur)} | {mmss(sp)} | `{SECTION_FILES[key]}.wav` |")
    summary += [f"| | **Total** | | **{ts(TOTAL)}** + 20 s end screen | **{mmss(sp_total)}** | |", "",
                "*Screen time includes chapter cards, graphic holds and the logo; spoken time is the estimated length of your voice alone (about 147 words per minute).*", "", "---\n"]
    app_a = ["## Appendix A · Pronunciation and numbers (not part of the narration)", "",
             "| Word | Say it |", "|---|---|"] + [f"| {a} | {b} |" for a, b in VO.PRONOUNCE] + [
             "", "**Numbers, dates and Articles.** The script keeps numerals (they match the subtitles and graphics); say them like this:", "",
             "| Written | Say |", "|---|---|"] + [f"| {a} | {b} |" for a, b in VO.NUMBERS] + [""]
    app_b = ["## Appendix B · Optional wording for easier delivery (NOT applied)", "",
             "The recording script uses the approved wording. If you'd prefer any of these, tell me and I'll update the script, subtitles and timeline together.", "",
             "| Scenes | Approved | Suggested | Why |", "|---|---|---|---|"] + [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in VO.SUGGEST] + [""]
    app_c = ["## Appendix C · Consistency check and differences", "",
             "Generated by `_build/build.py`, which compares this script with the other deliverables every time it runs.", "",
             "| Check | Result | Detail |", "|---|---|---|"] + [f"| {a} | {'✅ match' if ok else '❌ differs'} | {d} |" for a, ok, d in checks] + [
             "", "**Differences to approve (nothing below has been changed silently):**", ""] + [f"{i}. {x}" for i, x in enumerate(diffs, 1)] + [""]
    w("09_final_voice_recording_script.md", "\n".join(head_md + summary + secL_md + ["---\n"] + app_a + app_b + app_c))

    tx = ["CS VAULT · FINAL VOICE-RECORDING SCRIPT (plain text)",
          "India's Delimitation Bill Explained: Who Gains, Who Loses?",
          "850 Seats, Women's Reservation and the Battle Over Federal Representation", "",
          "[Narrator: you, in your own voice. No AI narration or text-to-speech.]",
          f"[Approved narration: {nw} words, unchanged. New lines at your request: intro {wi} words, subscribe close {wo} words.]",
          f"[Main runtime {ts(TOTAL)} + 20 s end screen. Estimated spoken audio: main narration {mmss(sp_main)}, all lines {mmss(sp_total)}. Session about 45-60 minutes.]",
          "[Facts current to 3 December 2026. Re-check the lines marked [RE-CHECK] on recording day.]", ""] + legend_txt
    tx += ["SECTION DURATIONS"]
    for key, n, title, sc, st0, dur in secs:
        sp = (wi if key == "INTRO" else wo if key == "OUTRO" else sum(words(s["text"]) for s in sc)) / WPS
        tx.append(f"  {n:02d}  {title:<46} screen {mmss(dur):>5}   spoken {mmss(sp):>5}   {SECTION_FILES[key]}.wav")
    tx += [f"  TOTAL spoken audio about {mmss(sp_total)} (main runtime {ts(TOTAL)}, unchanged)", ""] + secL_txt
    tx += ["=" * 72, "PRONUNCIATION (not part of the narration)"] + [f"  {a:<24} {b}" for a, b in VO.PRONOUNCE]
    tx += ["", "NUMBERS, DATES AND ARTICLES"] + [f"  {a:<40} {b}" for a, b in VO.NUMBERS] + [""]
    w("09a_voice_recording_script_plain.txt", "\n".join(tx))

    with open(os.path.join(OUT, "09b_vo_sync_sheet.csv"), "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f)
        c.writerow(["section", "vo_file", "scene", "scene_start", "scene_end", "vo_in_estimate", "est_vo_seconds",
                    "narration", "delivery", "re_check", "picture_asset", "status"])
        for key, n, title, sc, st0, dur in secs:
            fn = SECTION_FILES[key] + ".wav"
            if key == "INTRO":
                s = sc[0]
                c.writerow([f"{n:02d}", fn, s["id"] + " (logo)", ts(s["start"], True), ts(s["end"], True), ts(s["start"] + 0.5, True),
                            f"{wi / WPS:.1f}", VO.INTRO["text"], "NEW line: " + VO.INTRO["d"], "", s["file"], "placeholder: awaiting your recording"])
            elif key == "OUTRO":
                c.writerow([f"{n:02d}", fn, "END", ts(TOTAL, True), ts(TOTAL + END_SCREEN, True), ts(TOTAL + 1.0, True),
                            f"{wo / WPS:.1f}", VO.OUTRO["text"], "NEW line: " + VO.OUTRO["d"], "", "end screen", "placeholder: awaiting your recording"])
            else:
                for s in sc:
                    dd = VO.D.get(s["id"], {})
                    c.writerow([f"{n:02d}", fn, s["id"], ts(s["start"], True), ts(s["end"], True), ts(s["vo_start"], True),
                                f"{words(s['text']) / WPS:.1f}", s["text"], "; ".join(x for x in [("slow" if dd.get("slow") else ""), dd.get("d", "")] if x),
                                "yes" if dd.get("rc") else "", s["file"], "placeholder: awaiting your recording"])
    return checks

if __name__ == "__main__":
    build_script(); build_storyboard(); build_prompts(); g = build_graphics(); build_csv(); ncue = build_srt()
    vochecks = build_vo()
    k = lambda x: sum(1 for s in SCENES if s["kind"] == x)
    nw = sum(words(s["text"]) for s in SCENES)
    stats = [f"scenes={len(SCENES)}", f"words={nw}", f"main_runtime={ts(TOTAL)} ({TOTAL:.1f}s)",
             f"with_end_screen={ts(TOTAL + END_SCREEN)}",
             f"IMG={k('IMG')} IMG+VEC={k('IMG+VEC')} FOOT(with fallback)={k('FOOT')} VEC={k('VEC')} MAP={k('MAP')} LOGO={k('LOGO')}",
             f"chatgpt_images_required={k('IMG') + k('IMG+VEC')} fallback_images={k('FOOT')} reference_sheets=2",
             f"vector_graphics={k('VEC')} map_animations={k('MAP')} overlays={k('IMG+VEC') + sum(1 for s in SCENES if s['kind']=='FOOT' and s['gfx'])}",
             f"chapter_cards=10 srt_cues={ncue}"]
    for code, title, num, sc in chapters():
        stats.append(f"  {ts(sc[0]['start'])}  {code:5s} {title}  ({len(sc)} scenes, {sum(words(s['text']) for s in sc)} w)")
    stats.append("vo_checks: " + ", ".join(f"{a}={'ok' if ok else 'DIFF'}" for a, ok, _ in vochecks))
    open(os.path.join(os.path.dirname(__file__), "stats.txt"), "w").write("\n".join(stats) + "\n")
    print("\n".join(stats))
