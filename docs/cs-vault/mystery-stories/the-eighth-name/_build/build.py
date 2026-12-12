"""Regenerates the v2 production-plan documents from the story JSON, measured narration and shots.py.

    python docs/cs-vault/mystery-stories/the-eighth-name/_build/build.py
"""
from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = HERE.parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from src.longform import timeline  # noqa: E402
import shots as SH  # noqa: E402

INTRO, OUTRO = 20.0, 15.0
V1 = ROOT / "stories" / "the_eighth_name.json"
V2 = ROOT / "stories" / "the_eighth_name_v2.json"


def ts(x: float, frac=False) -> str:
    if frac:
        return f"{int(x // 60)}:{x % 60:04.1f}"
    x = int(round(x))
    return f"{x // 60}:{x % 60:02d}"


def lines_of(path):
    s = json.loads(path.read_text())
    out = []
    for sc in s["scenes"]:
        for sh in sc["shots"]:
            for ln in sh["lines"]:
                out.append((sc, ln["text"]))
    return out


tl = timeline.build(V2, ROOT / "generated" / "longform" / "tts", log=lambda *a: None)
S0 = tl.story_start
L = tl.lines
STORY = tl.story_end - S0
TOTAL = INTRO + STORY + OUTRO
WORDS = sum(len(x.text.split()) for x in L)
SPEECH = sum(x.end - x.start for x in L)
v = lambda i: L[i].start - S0 + INTRO          # video time of line i  # noqa: E731

CH = [("I", "THE PACKAGE", 0), ("II", "SEVEN NAMES", 14), ("III", "THE HOTEL ROOM", 38),
      ("IV", "THE CONNECTION", 58), ("V", "THE EIGHTH NAME", 77), ("VI", "THE FINAL ADDRESS", 106),
      ("VII", "THE LAST ENTRY", 132)]
ch_start = lambda k: 0.0 if CH[k][2] == 0 else v(CH[k][2]) - INTRO - 0.5  # noqa: E731

SPEAKER = {}
for i in range(len(L)):
    t = L[i].text
    if t.startswith('"'):
        SPEAKER[i] = "dialogue"


# ── shots timing ─────────────────────────────────────────────────────────────
shots = SH.S
for k, s in enumerate(shots):
    s["t0"] = INTRO if k == 0 else (v(s["L"]) + s["at"] if s["at"] else v(s["L"]) - 0.35)
for k, s in enumerate(shots):
    s["t1"] = shots[k + 1]["t0"] if k + 1 < len(shots) else INTRO + STORY
    s["dur"] = s["t1"] - s["t0"]
    nxt = shots[k + 1] if k + 1 < len(shots) else None
    last = (nxt["L"] + (1 if nxt["at"] else 0)) if nxt else len(L)
    s["lines"] = list(range(s["L"], max(last, s["L"] + 1)))


def full_prompt(subject, refs, chars, camera="", light="", kind=""):
    parts = [f"FORMAT: {SH.FORMAT}", f"VISUAL STYLE: {SH.STYLE}"]
    if refs:
        parts.append("REFERENCES: Use the attached approved reference images " + ", ".join(refs) +
                     ". Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.")
    if kind:
        parts.append(f"SHOT TYPE: {kind}.")
    if camera:
        parts.append(f"CAMERA: {camera}.")
    parts.append(f"SUBJECT: {subject}")
    if light:
        parts.append(f"LIGHTING & ATMOSPHERE: {light}")
    for c in chars:
        parts.append(f"CHARACTER ({c}): {SH.CHARACTERS[c]}")
    parts.append(f"AVOID: {SH.AVOID}")
    return "\n".join(parts)


REF_CHAR = {"REF_KABIR": "KABIR", "REF_LEENA_NOW": "LEENA_NOW", "REF_LEENA_2014": "LEENA_2014",
            "REF_MALIK_NOW": "MALIK_NOW", "REF_MALIK_2014": "MALIK_2014", "REF_JOSEPH": "JOSEPH",
            "REF_SETHI": "SETHI"}


# ── 01 screenplay ────────────────────────────────────────────────────────────
def screenplay():
    o = ["# THE EIGHTH NAME — Revised screenplay (v2)", "",
         f"- **Story runtime:** about {ts(STORY, True)} (timing guide at 143 wpm; the film is re-timed to your recordings)",
         f"- **Video:** intro 0:00–0:20 · story 0:20–{ts(INTRO + STORY)} · outro {ts(INTRO + STORY)}–{ts(TOTAL)} · "
         f"**total {ts(TOTAL, True)}**",
         f"- **Narration:** {WORDS} words (v1: 1,451; cut {1451 - WORDS}) · {SPEECH / 60:.1f} min of speech · "
         f"**{WORDS / SPEECH * 60:.1f} wpm** · pauses scaled to {json.loads(V2.read_text())['pause_scale']} of the v1 values",
         "- Times below are **video time** (including the 20 s intro). `▸` marks a spoken quote.", ""]
    for k, (num, title, first) in enumerate(CH):
        last = CH[k + 1][2] if k + 1 < len(CH) else len(L)
        o += [f"## Chapter {num} — {title}  ·  {ts(ch_start(k) + INTRO)}", ""]
        for i in range(first, last):
            mark = "▸ " if i in SPEAKER else ""
            o.append(f"`{ts(v(i), True)}` {mark}{L[i].text}  ")
        o.append("")
    # cut log
    a = [t for _, t in lines_of(V1)]
    b = [x.text for x in L]
    o += ["## What was cut or tightened (v1 → v2)", "",
          "| v1 | v2 |", "|---|---|"]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        left = " / ".join(a[i1:i2]) or "—"
        right = " / ".join(b[j1:j2]) or "*(removed)*"
        o.append(f"| {left} | {right} |")
    o += ["", "Every dialogue line between Kabir, Joseph, Malik and Leena is unchanged. One continuity fix: "
          "v1 said investigators \"looked in seven cities\"; the story only has three, so v2 says \"seven "
          "identities across three cities\"."]
    (DOC / "01_revised_screenplay.md").write_text("\n".join(o) + "\n")


# ── 02 gemini prompts ────────────────────────────────────────────────────────
def prompts():
    md = ["# THE EIGHTH NAME — Gemini image-generation package (v2)", "",
          "Claude prepared these prompts only. **No images have been generated.** Generate them in Gemini and "
          "upload the results; the final edit waits for your approval of every image.", "",
          "## How to use", "",
          "1. Generate the **10 reference images first**, in the order listed. Keep the best of several tries "
          "and name each file exactly as its ID (for example `REF_KABIR.png`).",
          "2. For every scene prompt, start a Gemini chat, **attach the reference images listed under "
          "'References'**, then paste the prompt. If Gemini drifts, say: *'Same image, but match the "
          "attached reference exactly for his face, hair and clothes.'*",
          "3. Choose **16:9** and the highest resolution option available (2K/4K). Anything under 1920×1080 "
          "will look soft after camera moves.",
          "4. Never ask Gemini for readable writing. Names, notes, dates, logs and titles are all added in "
          "the edit so they stay accurate and sharp.",
          "5. Name scene files by shot ID (`P07.png`). Shots marked **PLATE** need no new image: they reuse a "
          "reference with an edit overlay.",
          "6. Every prompt ends with the same STYLE and AVOID blocks so the whole film shares one look. The "
          "complete copy-paste text is in `02b_gemini_prompts_plain.txt`.", "",
          f"**Totals:** {len(SH.REFERENCES)} references + "
          f"{sum(1 for s in shots if not s['plate'])} scene prompts "
          f"(P10 is 3 images, so {sum(1 for s in shots if not s['plate']) + 2} scene images) · "
          f"{sum(1 for s in shots if s['plate'])} plate shots reuse references · "
          f"{len(shots)} shots in a {ts(STORY)} story = one new picture every {STORY / len(shots):.1f} s on average.", "",
          "## Shared blocks", "", f"**STYLE:** {SH.STYLE}", "", f"**AVOID:** {SH.AVOID}", "",
          "## Part A — Character and prop references (generate first)", ""]
    txt = ["THE EIGHTH NAME — Gemini prompts (plain text). Generate PART A first.", ""]
    for rid, title, chars, subj in SH.REFERENCES:
        md += [f"### {rid} — {title}", ""]
        if chars:
            for c in chars:
                md.append(f"- **Fixed look ({c}):** {SH.CHARACTERS[c]}")
            md.append("")
        p = full_prompt(subj, [], chars)
        md += ["```", p, "```", ""]
        txt += [f"===== {rid} — {title} =====", p, ""]
    md += ["## Part B — Scene images", "",
           "Columns: video time · on-screen duration · narration covered. Camera moves (push-ins, drifts) "
           "and crossfades are done in the edit.", ""]
    for k, (num, title, first) in enumerate(CH):
        last = CH[k + 1][2] if k + 1 < len(CH) else len(L)
        md += [f"### Chapter {num} — {title}", ""]
        for s in shots:
            if not (first <= s["L"] < last):
                continue
            narr = ("(continues) " if s["at"] else "") + " ".join(L[i].text for i in s["lines"])
            md += [f"#### {s['id']} · {ts(s['t0'], True)} · {s['dur']:.1f} s{'  · PLATE' if s['plate'] else ''}", "",
                   f"- **Narration:** {narr}",
                   f"- **Replaces (v1):** {v1_visual(s['L'])}",
                   f"- **Shot type:** {s['kind']} · **Camera:** {s['camera']}",
                   f"- **Lighting / palette:** {s['light']}",
                   f"- **References to attach:** {', '.join(s['refs']) or 'none'}",
                   "- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)"]
            if s["edit"]:
                md.append(f"- **Added in the edit:** {s['edit']}")
            if s["plate"]:
                md += [f"- **No new image:** reuse `{s['plate']}`.", ""]
                txt += [f"===== {s['id']} — PLATE (no new image: reuse {s['plate']}) =====", ""]
                continue
            chars = [REF_CHAR[r] for r in s["refs"] if r in REF_CHAR]
            p = full_prompt(s["subject"], s["refs"], chars, s["camera"], s["light"], s["kind"])
            md += ["", "```", p, "```", ""]
            txt += [f"===== {s['id']} — {ts(s['t0'], True)} — attach: {', '.join(s['refs']) or 'none'} =====", p, ""]
    (DOC / "02_gemini_image_package.md").write_text("\n".join(md) + "\n")
    (DOC / "02b_gemini_prompts_plain.txt").write_text("\n".join(txt) + "\n")


_V1MAP = None


def v1_visual(line_idx_v2: int) -> str:
    """Describe the v1 plate that covered this narration (by matching line text)."""
    global _V1MAP
    if _V1MAP is None:
        _V1MAP = {}
        s = json.loads(V1.read_text())
        names = {"package": "drawn parcel + red clock graphic", "register": "drawn ledger plate",
                 "dossier": "typed dossier card", "map": "abstract three-city map", "namelist": "names on black",
                 "timeline": "timeline graphic", "board": "drawn evidence board", "quote": "text-only quote card",
                 "location": "city-name title over drawn skyline", "interior": "flat drawn interior / silhouette",
                 "envelope": "drawn envelope", "photo": "silhouette 'photo' plate", "photo2": "silhouette photo",
                 "accesslog": "typed access-log card", "memory": "drawn SD-card graphic",
                 "headlines": "drawn newspaper"}
        for sc in s["scenes"]:
            for sh in sc["shots"]:
                for ln in sh["lines"]:
                    _V1MAP[ln["text"]] = names.get(sh["visual"]["kind"], sh["visual"]["kind"])
    t = L[line_idx_v2].text
    if t in _V1MAP:
        return _V1MAP[t]
    best = difflib.get_close_matches(t, list(_V1MAP), n=1, cutoff=0.3)
    return _V1MAP[best[0]] if best else "—"


# ── 03 soundtrack ────────────────────────────────────────────────────────────
TRACKS = {
    "T1": ("Dark Cinematic Documentary", "penguinmusic", "https://pixabay.com/music/ambient-dark-cinematic-documentary-171710/", "1:41"),
    "T2": ("Dark Cinematic Suspense", "rubyzephyr", "https://pixabay.com/music/ambient-dark-cinematic-suspense-463745/", "3:39"),
    "T3": ("Dark Suspense Crime Background", "Universfield", "https://pixabay.com/music/horror-scene-dark-suspense-crime-background-499584/", "1:42"),
    "T4": ("Suspense Tension Cinematic", "delosound", "https://pixabay.com/music/build-up-scenes-suspense-tension-cinematic-331447/", "2:14"),
    "T5": ("Dark Cinematic", "(to confirm)", "https://pixabay.com/music/ambient-dark-cinematic-628051/", "not received"),
}


def soundtrack():
    c = lambda k: ch_start(k) + INTRO  # noqa: E731
    end = INTRO + STORY
    rows = [
        ("—", "CS VAULT intro", 0.0, INTRO, "Approved intro's own audio (unchanged)", "—"),
        ("M1", "I · Opening package & mystery", c(0), c(1),
         "T2 Dark Cinematic Suspense", f"0:00–{ts(c(1) - c(0))}"),
        ("M2", "II · Seven identities investigation", c(1), c(2),
         "T4 Suspense Tension Cinematic", f"0:00–{ts(c(2) - c(1))}"),
        ("M3", "III · Kolkata hotel sequence + photograph", c(2), c(3),
         "T3 Dark Suspense Crime Background + rain/train ambience", f"0:00–{ts(c(3) - c(2))}"),
        ("M4", "IV · Meridian Global discovery", c(3), c(4),
         "T1 Dark Cinematic Documentary", f"0:13–{ts(13 + c(4) - c(3))}"),
        ("M5", "V · Eighth-name reveal (storage unit, access log)", c(4), v(92) - 0.5,
         "Original sub rumble (no licensed track) + one impact", "—"),
        ("M6", "V–VI · Malik conversation and the final address", v(92) - 0.5, v(120) - 0.5,
         "T2 Dark Cinematic Suspense (later section)", f"1:02–{ts(62 + (v(120) - v(92)))}"),
        ("M7a", "VI · Final revelation (second photo → 'Dev Malik')", v(120) - 0.5, c(6),
         "T2 Dark Cinematic Suspense (climax section)", "2:53–3:39"),
        ("M7b", "VII · Last entry, emotional ending + outro", c(6), TOTAL,
         "T5 Dark Cinematic (pending) — or an emotional piano/strings track you supply", "to set on receipt"),
    ]
    o = ["# THE EIGHTH NAME — Soundtrack cue sheet (v2 plan)", "",
         "Status: **plan only — no music has been added to the film.** Times are video time and follow the "
         "measured v2 narration; they will be re-checked against the final cut and re-issued.", "",
         "## Music cues", "",
         "| Cue | Section | Video in | Video out | Length | Track | Source range |",
         "|---|---|---|---|---|---|---|"]
    for cue, sec, a, b, trk, rng in rows:
        o.append(f"| {cue} | {sec} | {ts(a, True)} | {ts(b, True)} | {b - a:.0f} s | {trk} | {rng} |")
    o += ["", "Track sources are cut on musical phrase boundaries and joined with 2–3 s equal-power "
          "crossfades; no section re-uses the same passage of a track.", "",
          "## Track character (from loudness and spectrum analysis of your files)", "",
          "| ID | Track | Length | Loudness | What it does | Best for |", "|---|---|---|---|---|---|",
          "| T1 | Dark Cinematic Documentary — penguinmusic | 1:41 | -15.9 LUFS, LRA 10.6 | Sparse pulses (0:00–0:26) → low drone with pulse (0:26–0:51) → fuller driving pulse to 1:32 | **M4** building electronic suspense |",
          "| T2 | Dark Cinematic Suspense — rubyzephyr | 3:39 | -15.9 LUFS, LRA 15.5 | Hits and swells with built-in silences; tension mid-section; loud climax 2:50–3:30 | **M1, M6, M7a** |",
          "| T3 | Dark Suspense Crime Background — Universfield | 1:42 | -19.0 LUFS, LRA 5.6 | Steady low bed, very even | **M3** under dense dialogue |",
          "| T4 | Suspense Tension Cinematic — delosound | 2:14 | -13.2 LUFS, LRA 11.7 | Tonal drone (0:00–0:38) → rhythmic ticking pulse to 2:00 | **M2** investigative pulse |",
          "| T5 | Dark Cinematic — 628051 | — | — | **Not received** | Planned for M7b if suitable |", "",
          "**Gap:** none of T1–T4 is a clearly emotional piano/strings piece. The closing narration "
          f"({ts(v(141))}–{ts(INTRO + STORY)}) asks for *emotional, haunting piano and strings*. If T5 is not "
          "that, please supply one more Pixabay track (search: *emotional piano strings sad cinematic*, "
          "*haunting piano ending*, *melancholic piano cinematic*). Fallback if you prefer: an original "
          "piano-and-strings cue generated in code (no licence needed).", "",
          "## Intentional silences and key hits", "",
          "| Video time | Moment | Treatment |", "|---|---|---|",
          f"| {ts(v(2), True)} | Register revealed (P03) | One controlled cinematic impact |",
          f"| {ts(v(13) - 1.2, True)}–{ts(v(13), True)} | 'She had never existed at all.' | Music dips to near-silence, low hit on the line |",
          f"| {ts(v(51) - 1.2, True)}–{ts(v(51), True)} | 'Inside was a photograph.' | 1 s silence before the line |",
          f"| {ts(v(81) - 1.5, True)}–{ts(v(82), True)} | 'An eighth name appeared. Leena Varma.' | Music out; paper friction + faint rumble; single impact on 'Leena Varma' |",
          f"| {ts(v(105), True)} | 'Because someone has found her.' | Hard stop, 1 s of room tone |",
          f"| {ts(v(130) + 3, True)}–{ts(v(131), True)} | '…betrayed all seven.' → 'Dev Malik.' | Climax cuts to silence; impact on 'Dev Malik' |",
          f"| {ts(v(148) - 1.0, True)}–{ts(v(148), True)} | Before 'The mystery was who had been writing her name.' | Brief silence, then piano |", "",
          "## Mix rules (built around your recorded voice)", "",
          "- Voice chain, kept transparent so your voice sounds natural: high-pass at 70–80 Hz, gentle de-ess, light 2:1 compression, short room-tone fills between takes. No pitch change, no AI enhancement.",
         "- Narration always foreground: music ducks automatically about 8 dB under speech (40 ms attack, 450 ms release) and recovers in pauses.",
          "- Each track is levelled to a common loudness before the cue mix, so cue changes never jump in volume.",
          "- Impacts: at most one per reveal (7 in the whole film). No whooshes, no repeated heartbeat loops.",
          "- Final master: -14 LUFS integrated, true peak ≤ -1 dBTP, checked automatically, plus a silence-gap scan that excludes the planned silences.", "",
          "## Sound effects", "",
          "You asked for Mixkit sound effects, but no Mixkit links or files reached me, and I can't download "
          "from Mixkit or Pixabay here (both refuse automated access). The plan names one effect per need. "
          "Supply the Mixkit files you shortlisted, or approve the original synthesised versions (built "
          "in code, no licence needed) shown as the fallback.", "",
          "| SFX | Where | Mixkit search term | Fallback |", "|---|---|---|---|",
          "| Rain on window, steady | Ch. I apartment; Ch. III Kolkata | *rain on window* | synthesised rain |",
          "| Distant train pass + horn | Ch. III opening | *distant train passing* | synthesised |",
          "| City night ambience | Ch. II office; Ch. VI outskirts | *city night ambience* | synthesised hum |",
          "| Clock ticking | Ch. I 2:17 AM | *clock ticking* | synthesised |",
          "| Paper unwrapping / page turn | Ch. I, V | *paper unwrap*, *book page turn* | synthesised |",
          "| Envelope / photo slide | Ch. III | *paper slide* | synthesised |",
          "| Tea pouring | Ch. V Malik | *pouring tea* | synthesised |",
          "| Door creak open | Ch. VI | *door creak* | synthesised |",
          "| Drawer open | Ch. VI | *wooden drawer open* | synthesised |",
          "| Police sirens approaching | Ch. VII | *police siren approaching* | synthesised |",
          "| Low cinematic impact | 7 reveals | *cinematic boom impact* | synthesised |", ""]
    (DOC / "03_soundtrack_cue_sheet.md").write_text("\n".join(o) + "\n")


def readme():
    chap = "\n".join(f"| {ts(ch_start(k) + INTRO)} | Chapter {n} — {t.title()} |" for k, (n, t, _) in enumerate(CH))
    o = ["# THE EIGHTH NAME — v2 production plan", "",
         "CS VAULT · Dark Files original crime thriller · **Status: plan for approval — nothing rendered, no "
         "images generated, no music added.**", "",
         "v1 (the 12:03 film you reviewed) is untouched: `stories/the_eighth_name.json` and "
         "`generated/longform/the_eighth_name/`. v2 lives in `stories/the_eighth_name_v2.json` and this folder.", "",
         "| File | Contents |", "|---|---|",
         "| `01_revised_screenplay.md` | Revised ~10-minute screenplay with per-line timings and a v1 → v2 cut log |",
         "| `02_gemini_image_package.md` | 10 references + scene-by-scene Gemini prompts with timings, shot type, camera, light, references |",
         "| `02b_gemini_prompts_plain.txt` | The same prompts as plain text for copy-paste |",
         "| `03_soundtrack_cue_sheet.md` | Music cues with time ranges, silences, mix rules, SFX list |",
         "| `04_assets_and_edit_changes.md` | What you need to generate or supply, and every edit change |",
         "| `05_voice_recording_script.md` | **Your recording script**: every take with speaker, chapter, shot, approx. time, direction, and recording specs |",
         "| `05b_narrator_script.txt` / `05c_dialogue_script.txt` | Booth copies: narrator takes; dialogue grouped by character |",
         "| `05d_takes.csv` | Take list with the exact file name expected for each recording |",
         "| `music/LICENCE_EVIDENCE.md` | Licence record per track (Content ID column to confirm) |",
         "| `_build/` | `shots.py` (single source for shots and prompts), `build.py` (regenerates these files) |", "",
         "## Narration: recorded by the channel owner", "",
         "All narration and character voices are **recorded by you**. No AI voice or text-to-speech is used in "
         "the film. The times in these documents come from a synthetic *timing guide* used only to plan the "
         "edit. It is never mixed into the video, and everything is re-timed to your recordings once they arrive.", "",
         f"## Runtime (timing guide)", "",
         f"- Intro **0:20.0** · story **{ts(STORY, True)}** · outro **0:15.0** · **total {ts(TOTAL, True)}**",
         f"- Narration {WORDS} words, planned at **{WORDS / SPEECH * 60:.1f} wpm** (v1: 1,451 words). Final runtime follows your recorded pace.", "",
         "## Chapters (YouTube)", "", "| Time | Chapter |", "|---|---|", "| 0:00 | CS VAULT |", chap,
         f"| {ts(INTRO + STORY)} | Credits |", ""]
    (DOC / "00_README.md").write_text("\n".join(o) + "\n")


# ── 07 ready-to-paste scene prompts ─────────────────────────────────────────
APPROVED = {"REF_KABIR": "REF_KABIR_v1", "REF_LEENA_NOW": "REF_LEENA_NOW_v2",
            "REF_LEENA_2014": "REF_LEENA_2014_v1", "REF_MALIK_NOW": "REF_MALIK_NOW_v1",
            "REF_MALIK_2014": "REF_MALIK_2014_v3", "REF_JOSEPH": "REF_JOSEPH_v1",
            "REF_SETHI": "REF_SETHI_v1", "REF_REGISTER": "REF_REGISTER_v1",
            "REF_STATION_PHOTO": "REF_STATION_PHOTO_v3", "REF_APARTMENT": "REF_APARTMENT_v1"}

P10_SPLIT = [
    ("P10a", "The facade of an ageing three-storey hotel on a tree-lined Bengaluru street at dusk, light trails "
             "from passing traffic, no readable signage."),
    ("P10b", "A narrow North Kolkata lane with a faded colonial guesthouse: green wooden shutters, wrought-iron "
             "balconies, wet street, a yellow taxi parked at the kerb, no readable signage."),
    ("P10c", "A small hotel entrance on a cobbled Prague street with old stone facades and a gas-style street lamp, "
             "evening drizzle, no readable signage."),
]

HOW_TO = """HOW TO USE
1. One Gemini chat per chapter. Before the first prompt of a chat, attach the reference files that prompt lists.
   Re-attach them for every prompt that lists them: Gemini forgets faces between turns.
2. Paste everything between the "copy from here" and "to here" lines as one message.
3. Choose 16:9 and the highest resolution offered (2K/4K; at least 1920x1080).
4. Export the ORIGINAL file WITHOUT the visible Gemini watermark (use your plan's clean download/export option).
   Images with a watermark cannot be used in the film and will be sent back for re-export. Nothing is cropped or covered.
5. Save each result under the name given in SAVE AS (e.g. P02.png) and send me one chapter at a time.
6. If a face or costume drifts, reply in the same chat:
   "Same image, but match the attached reference exactly for the face, hair and clothes."
7. Shots marked NO IMAGE NEEDED reuse an approved reference; all names, dates, notes and screens are added in the edit.
"""


def scene_prompts():
    out_dir = DOC / "07_scene_prompts"
    out_dir.mkdir(exist_ok=True)
    allp, n_img = [], 0
    head = ["THE EIGHTH NAME — Gemini scene prompts (ready to paste)", "", HOW_TO]
    for k, (num, title, first) in enumerate(CH):
        last = CH[k + 1][2] if k + 1 < len(CH) else len(L)
        ch = [f"{'=' * 72}", f"CHAPTER {num} — {title}", f"{'=' * 72}", ""]
        for s in shots:
            if not (first <= s["L"] < last):
                continue
            att = [APPROVED[r] + ".webp" for r in s["refs"] if r in APPROVED]
            if s["plate"]:
                ch += [f"--- {s['id']} · {ts(s['t0'], True)} · NO IMAGE NEEDED (reuses {s['plate']}) ---", ""]
                continue
            chars = [REF_CHAR[r] for r in s["refs"] if r in REF_CHAR]
            items = ([(sid, subj, "Establishing") for sid, subj in P10_SPLIT] if s["id"] == "P10"
                     else [(s["id"], s["subject"], s["kind"])])
            for sid, subj, kind in items:
                n_img += 1
                p = full_prompt(subj, s["refs"], chars, s["camera"], s["light"], kind)
                ch += [f"{'-' * 72}",
                       f"{sid} · Chapter {num} · {ts(s['t0'], True)} · on screen {s['dur'] / len(items):.1f} s · {kind}",
                       f"ATTACH:  {', '.join(att) if att else 'nothing'}",
                       f"SAVE AS: {sid}.png",
                       "──── copy from here ────", p, "──── to here ────", ""]
        fn = f"Ch{k + 1}_{title.title().replace(' ', '_')}.txt"
        (out_dir / fn).write_text("\n".join(head + ch) + "\n")
        allp += ch
    (DOC / "07_gemini_scene_prompts.txt").write_text("\n".join(head + [f"{n_img} images to generate.", ""] + allp) + "\n")
    return n_img


if __name__ == "__main__":
    screenplay()
    prompts()
    soundtrack()
    readme()
    print('scene images', scene_prompts())
    print(f"story {ts(STORY, True)} total {ts(TOTAL, True)} words {WORDS} wpm {WORDS / SPEECH * 60:.1f} shots {len(shots)}")
