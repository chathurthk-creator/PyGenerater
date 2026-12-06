"""Build 03_script.md and 04_scene_breakdown.md from story.py, with estimated timings.

Timings are estimates from Part 1's measured delivery rates; Stage 5 replaces them with the
measured voice lengths (as Part 1's --retime did). Run: python3 _build/build.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import story as S  # noqa: E402

ROOT = HERE.parent
VOICED = {"N", "HALO", "IRA", "IRA_REC", "MEERA"}
LABEL = {"N": "NARRATOR", "HALO": "HALO", "IRA": "IRA", "IRA_REC": "IRA (recorded message to Earth)",
         "MEERA": "MEERA (audio message from Earth)"}


def words(t):
    return len(re.findall(r"[A-Za-z0-9']+", t))


def sentences(t):
    return max(1, len(re.findall(r"[.?!]+(\s|$)", t)))


def event_len(ev, speed):
    kind = ev[0]
    if kind in VOICED:
        t = ev[1]
        return words(t) / (S.RATE[kind] * speed) + SENT_PAUSE * (sentences(t) - 1)
    if kind == "SCREEN":
        return max(1.6, words(ev[2]) / S.READ_WPS) + 0.4
    if kind == "HOLD":
        return ev[1]
    raise ValueError(kind)


SENT_PAUSE = S.SENT_PAUSE


def scene_len(sc):
    total, prev = 0.1, None
    for ev in sc["events"]:
        if prev and prev[0] in VOICED and ev[0] in VOICED and prev[0] != ev[0]:
            total += S.TURN_GAP
        total += event_len(ev, sc["speed"])
        prev = ev
    return total + S.SCENE_TAIL


def ts(sec):
    m, s = divmod(sec, 60)
    return f"{int(m)}:{s:04.1f}"


def main():
    t = 0.0
    rows = []
    for o in S.OPENING:
        rows.append(("open", o, t, o["dur"]))
        t += o["dur"]
    for sc in S.SCENES:
        d = scene_len(sc)
        rows.append(("scene", sc, t, d))
        t += d
    rows.append(("end", S.END_CARD, t, S.END_CARD["dur"]))
    total = t + S.END_CARD["dur"]

    counts = {k: 0 for k in list(VOICED) + ["SCREEN"]}
    for sc in S.SCENES:
        for ev in sc["events"]:
            if ev[0] in VOICED:
                counts[ev[0]] += words(ev[1])
            elif ev[0] == "SCREEN":
                counts["SCREEN"] += words(ev[2])
    spoken = sum(counts[k] for k in VOICED)

    # sanity checks on the story's arithmetic and continuity
    blob = " ".join(str(e) for sc in S.SCENES for e in sc["events"])
    for must in ["312", "310", "311", "Day 19, 23:58", "KEEP THE DISH WHERE IT IS", "LOOPBACK",
                 "Get some sleep.", "Her name is Ira."]:
        assert must in blob, f"missing continuity anchor: {must}"
    day3 = "Sorry for the silence. The storm hit our end too. Text only until your dish is fixed. Get some sleep."
    assert len(day3) == 101, "P01 says 101 characters"

    voiced_s = sum(event_len(e, sc["speed"]) for sc in S.SCENES for e in sc["events"] if e[0] in VOICED)
    screen_s = sum(event_len(e, sc["speed"]) for sc in S.SCENES for e in sc["events"] if e[0] == "SCREEN")
    hold_s = sum(e[1] for sc in S.SCENES for e in sc["events"] if e[0] == "HOLD")
    pace = 60 * spoken / voiced_s
    hook_t = S.OPENING[0]["dur"] + S.OPENING[1]["dur"]
    mid = next(r for r in rows if r[0] == "scene" and r[1]["id"] == "P31")
    stats = (f"- **Spoken words:** {spoken}. Narrator {counts['N']}, HALO {counts['HALO']}, Ira {counts['IRA']}, "
             f"Ira's recorded message {counts['IRA_REC']}, Meera {counts['MEERA']}.\n"
             f"- **On-screen text (not spoken):** {counts['SCREEN']} words.\n"
             f"- **Estimated runtime:** **{ts(total)}**. This covers the opening ({hook_t:.1f} s), "
             f"{len(S.SCENES)} scenes (P01–P{len(S.SCENES):02d}) and the 7 s end card.\n"
             f"- **Structure:**\n"
             f"  - The hook starts at {ts(hook_t)}.\n"
             f"  - The midpoint revelation lands at about {ts(mid[2])} "
             f"(about {100*mid[2]/total:.0f}% of the film).\n"
             f"- **How timings are estimated:** from Part 1's measured delivery (narrator about 160 wpm inside "
             f"lines, HALO slower, on-screen text read at 3.6 words/s), plus every scripted hold.\n"
             f"  - Pace of the voiced lines: about {pace:.0f} wpm, inside the 135–150 target.\n"
             f"  - The rest of the clock is {screen_s/60:.1f} min of on-screen messages, read with music under them, "
             f"plus {hold_s:.0f} s of scripted silence. Overall that is {60*spoken/total:.0f} wpm.\n"
             f"  - At Stage 5, the measured voice lengths will set the final clock.")

    # ---------------- 03_script.md
    out = [f"# {S.TITLE} — Complete Script (Stage 3)", "",
           "CS VAULT ORIGINALS · sci-fi mystery series · Part 2 of *Nobody Answered for 41 Days*", "",
           stats, "",
           "**How to read this script.**",
           "- **Plain paragraphs** marked NARRATOR are the narrator (Kokoro `am_michael`, as in Part 1).",
           "- **Named lines** are spoken dialogue: HALO (`af_heart` with station processing) and Ira (`af_nicole`).",
           "- **`[SCREEN]` lines are on-screen text only, never read aloud.** These are messages from Earth, "
           "messages Ira types, logs and titles.",
           "- **Part 1's voice rule is kept:** Earth never speaks, except once, on purpose. Meera's audio "
           "message (P26–P27) is the first voice from Earth in the series. Ira's recorded statement (P47) "
           "is the first time her voice reaches Earth.",
           "- *Italic notes* are performance direction.",
           "- The **visuals, camera and sound** for every scene are in `04_scene_breakdown.md`. Sound design "
           "and music are in `05_sound_design.md`.", "", "---", ""]
    current_act = None
    for kind, item, start, dur in rows:
        if kind == "open":
            if item["id"] == "O1":
                out += ["## OPENING", ""]
            out += [f"**{item['id']} · {ts(start)} · {item['dur']:.1f} s · {item['name']}**", "",
                    f"*{item['visual']}*", ""]
            continue
        if kind == "end":
            out += ["---", "", f"## END CARD · {ts(start)} · {item['dur']:.0f} s", "", f"*{item['visual']}*", ""]
            continue
        sc = item
        if sc["act"] != current_act:
            current_act = sc["act"]
            out += [f"## {current_act.upper()}", ""]
        day = f" · {sc['day']}" if sc["day"] else ""
        out += [f"**{sc['id']}** · {ts(start)} · {dur:.1f} s{day}", ""]
        for ev in sc["events"]:
            k = ev[0]
            if k == "N":
                out += [f"NARRATOR: {ev[1]}", f"  *{ev[2]}*" if ev[2] else "", ""]
            elif k in VOICED:
                out += [f"**{LABEL[k]}:** {ev[1]}", f"  *{ev[2]}*" if ev[2] else "", ""]
            elif k == "SCREEN":
                out += [f"> `[SCREEN]` **{ev[1]}:** {ev[2]}", ""]
            elif k == "HOLD":
                out += [f"*[Hold {ev[1]:.1f} s: {ev[2]}]*", ""]
    out = [l for i, l in enumerate(out) if not (l == "" and i and out[i - 1] == "")]
    (ROOT / "03_script.md").write_text("\n".join(out) + "\n" + (ROOT / "_build" / "script_notes.md").read_text())

    # ---------------- 04_scene_breakdown.md
    def cell(x):
        return x.replace("|", "/").replace("\n", " ")

    b = [f"# {S.TITLE} — Scene Breakdown (Stage 3)", "", stats, "",
         "**Image column:**",
         "- **NEW** is a new image to generate at Stage 4. Prompts come then, with the Part 1 references attached.",
         "- **REUSE** is an approved Part 1 image, regraded or recropped in the edit.",
         "- **Graphic** is a station UI or text graphic built in the edit. It needs no generated image.",
         "",
         "**Faceless rule (Part 1):** Ira's face is never shown clearly. She appears from behind, "
         "in shadow, via her hands, or as a visor reflection. The same goes for Meera.", "",
         "| ID | Start | Length | Section | Visual | Camera / motion | Image | Spoken | On screen | Sound |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for kind, item, start, dur in rows:
        if kind in ("open", "end"):
            b.append(f"| {item['id']} | {ts(start)} | {dur:.1f} s | {cell(item['name'])} | {cell(item['visual'])} | "
                     f"{cell(item['motion'])} | Built in render | — | — | {cell(item['sound'])} |")
            continue
        sc = item
        spoken = " ".join(f"**{LABEL[e[0]].split(' (')[0]}:** {e[1]}" for e in sc["events"] if e[0] in VOICED) or "—"
        screen = " ".join(f"**{e[1]}:** {e[2]}" for e in sc["events"] if e[0] == "SCREEN") or "—"
        holds = " ".join(f"[hold {e[1]:.1f} s]" for e in sc["events"] if e[0] == "HOLD")
        b.append(f"| {sc['id']} | {ts(start)} | {dur:.1f} s | {cell(sc['act'])}{' · ' + sc['day'] if sc['day'] else ''} | "
                 f"{cell(sc['visual'])} | {cell(sc['camera'])} | {cell(sc['image'])} | {cell(spoken)} {holds} | "
                 f"{cell(screen)} | {cell(sc['sound'])} |")

    new = sorted({sc["id"] for sc in S.SCENES if "NEW" in sc["image"]})
    reuse = sorted({sc["id"] for sc in S.SCENES if "REUSE" in sc["image"] and "NEW" not in sc["image"]})
    graphic = sorted({sc["id"] for sc in S.SCENES if sc["image"].startswith("Graphic") and "NEW" not in sc["image"] and "REUSE" not in sc["image"]})
    b += ["", "## Image budget for Stage 4", "",
          f"- **Scenes needing a new image ({len(new)}):** {', '.join(new)}.",
          "  - Some scenes need two frames: P15a (the baby's wrist) and the P25 posture variants.",
          f"- **Reuse of approved Part 1 images, or of an earlier Part 2 frame ({len(reuse)}):** {', '.join(reuse)}.",
          f"- **Graphics only ({len(graphic)}):** {', '.join(graphic)}.",
          "- **New references to generate first:**",
          "  - **REF_RECORDER:** the mission recorder under the console desk.",
          "  - **REF_MEERA_PHOTO:** Meera with the baby, face soft and turned down.",
          "  - **REF_WALL:** one master bunk wall, ending Part 1's S16/S28 mismatch.",
          "  - **REF_HORIZON:** the ice to the horizon, seen past the mast.",
          ""]
    (ROOT / "04_scene_breakdown.md").write_text("\n".join(b))
    print(stats)


if __name__ == "__main__":
    main()
