"""Builds the human-narration recording script (no TTS in the film).

Splits every v2 line into takes by speaker, attaches chapter, shot and approximate video time.
Times come from the v2 timing guide and are approximate: the film is re-timed to the actual recordings.

    python docs/cs-vault/mystery-stories/the-eighth-name/_build/recording_script.py
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402  (timing guide, chapters, shots)

DOC = B.DOC
L, v, CH, shots = B.L, B.v, B.CH, B.shots

# who speaks the quoted part of each line (line index -> speaker)
QUOTE_SPEAKER = {
    9: "NARRATOR (reading the note)",
    42: "JOSEPH", 43: "KABIR", 45: "JOSEPH",
    48: "LEENA (the woman, remembered)",
    54: "NARRATOR (reading the inscription)",
    94: "MALIK", 95: "KABIR", 96: "MALIK", 98: "KABIR", 100: "MALIK", 101: "KABIR", 102: "MALIK",
    105: "MALIK",
    113: "KABIR", 115: "LEENA", 117: "KABIR", 119: "LEENA",
    136: "KABIR", 138: "LEENA",
}

DIRECTION = {
    0: "Hook. Low, unhurried, close to the mic.",
    9: "Read as a written warning, quieter, deliberate.",
    13: "Let it land. Beat before 'at all'.",
    30: "Flat, final.",
    36: "Quiet realisation.",
    45: "Unsettled, almost to himself.",
    48: "Whisper-soft, wary; a memory.",
    54: "Gentle, reading handwriting.",
    63: "One word. Genuine question.",
    75: "Recognition. Quiet.",
    81: "Hushed. Music drops out here.",
    82: "The name, slow and clear.",
    89: "Weight on the name.",
    94: "Warm, reasonable, practised.",
    105: "Low, avoiding eye contact.",
    115: "Tired, steady, not afraid.",
    119: "Calm. The twist line: no drama in the voice.",
    131: "After a silence. Name only, cold.",
    138: "Quiet grief, matter-of-fact.",
    148: "Slow. Final reveal.",
    149: "Closing line. Room to breathe at the end.",
}

CHARACTER_NOTES = [
    ("NARRATOR", "Mature, conversational storyteller; close-mic, low and controlled. 140–145 words per minute. "
     "Never theatrical: the music carries the tension."),
    ("KABIR SEN", "Detective, 42. Calm, observant, economical. Questions are careful, not aggressive."),
    ("JOSEPH D'COSTA", "Anglo-Indian guesthouse owner, 70. Soft, a little hoarse, reluctant; Kolkata English."),
    ("DEV MALIK", "Retired inspector, 63. Deep, warm and persuasive on the surface; something withheld."),
    ("LEENA VARMA", "38, has lived in hiding for eleven years. Quiet, precise, exhausted but unafraid."),
]


def split_line(i: int, text: str):
    """Yield (speaker, text) parts: quoted spans to the line's speaker, the rest to the narrator."""
    parts = re.split(r'("[^"]*")', text)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if p.startswith('"'):
            out.append((QUOTE_SPEAKER.get(i, "NARRATOR"), p.strip('"')))
        else:
            out.append(("NARRATOR", p))
    # merge consecutive parts by the same speaker
    merged = []
    for sp, t in out:
        if merged and merged[-1][0] == sp:
            merged[-1] = (sp, merged[-1][1] + " " + t)
        else:
            merged.append((sp, t))
    return merged


def shot_for(i):
    ids = [s["id"] for s in shots if s["L"] <= i and not s["at"]]
    return ids[-1] if ids else "P01"


def chapter_for(i):
    k = max(j for j, c in enumerate(CH) if c[2] <= i)
    return CH[k]


def main():
    takes = []
    n = 0
    for i, ln in enumerate(L):
        parts = split_line(i, ln.text)
        words = sum(len(t.split()) for _, t in parts)
        t = v(i)
        dur = ln.end - ln.start
        for sp, txt in parts:
            n += 1
            w = len(txt.split())
            num, title, _ = chapter_for(i)
            takes.append(dict(take=f"T{n:03d}", line=i, time=t, chapter=f"{num} · {title.title()}",
                              shot=shot_for(i), speaker=sp, text=txt, words=w,
                              direction=DIRECTION.get(i, "") if sp == parts[0][0] else ""))
            t += dur * w / max(words, 1)

    ts = B.ts
    jl = [x for x in takes if x["line"] == 42]
    ex = ", ".join(f"{x['take']} {x['speaker']}" for x in jl)
    narr = [x for x in takes if x["speaker"].startswith("NARRATOR")]
    dlg = [x for x in takes if not x["speaker"].startswith("NARRATOR")]
    o = ["# THE EIGHTH NAME — Voice recording script (human narration)", "",
         "**All narration and every character voice are recorded by you. No AI voice or text-to-speech is used "
         "in the film.** The v2 script and dialogue are unchanged.", "",
         f"- **{len(takes)} takes**: {len(narr)} narrator, {len(dlg)} dialogue · {B.WORDS} words · target "
         f"pace 140–145 wpm (story about {B.ts(B.STORY)}).",
         "- **Times are approximate** video times (after the 20 s intro) from the v2 timing guide. After your "
         "recordings arrive, the picture, music and subtitles are re-timed to your actual delivery. You do not "
         "need to hit these times exactly.",
         "- Lines that mix narration and dialogue are split into separate takes (e.g. " + ex + "). If you "
         "prefer, record such a line as one continuous take and name it after its first take ID.", "",
         "## Recording specifications", "",
         "| Item | Requirement |", "|---|---|",
         "| Format | WAV, 48 kHz, 24-bit, **mono** (44.1 kHz / 16-bit accepted) |",
         "| Level | Speech peaks around -10 to -6 dBFS; never clipping. No compression, limiting, EQ or noise reduction: send it dry |",
         "| Room | Quiet, soft room (wardrobe or blanket-lined corner); fans, AC and fridge off; phone on silent |",
         "| Mic | 15–20 cm from the mouth, slightly off-axis or with a pop filter; same position and distance for every session |",
         "| Room tone | Record **10 s of silence** at the start of each session (`ROOMTONE_<date>.wav`) |",
         f"| Files | **One file per take**, named `T###_SPEAKER.wav` (e.g. `T001_NARRATOR.wav`, `{jl[0]['take']}_JOSEPH.wav`); about 0.5 s of silence before and after |",
         f"| Retakes | Add `_b`, `_c` (e.g. `{jl[0]['take']}_JOSEPH_b.wav`); the latest letter is used unless you say otherwise |",
         "| Alternative | One WAV per chapter, takes in order with **2 s of silence** between them (`CH1_NARRATOR.wav`). This works, but per-take files are safer |",
         "| Upload | Zip by chapter or speaker; include a short note of any retakes to prefer |", "",
         "## Voices and direction", "", "| Voice | Direction |", "|---|---|"]
    o += [f"| {a} | {b} |" for a, b in CHARACTER_NOTES]
    o += ["", "You are voicing everyone, so a light shift in pitch, pace and warmth per character is enough. "
          "Keep each character consistent across sessions. Record all lines of one character in one sitting "
          "if you can (the dialogue-only table below is grouped for that).", "",
          "## Full script in story order", ""]
    cur = None
    for x in takes:
        if x["chapter"] != cur:
            cur = x["chapter"]
            o += ["", f"### Chapter {cur}", "", "| Take | ~Time | Shot | Speaker | Line | Direction |",
                  "|---|---|---|---|---|---|"]
        o.append(f"| {x['take']} | {ts(x['time'], True)} | {x['shot']} | **{x['speaker']}** | {x['text']} | {x['direction']} |")
    o += ["", "## Dialogue only, grouped by character", ""]
    order = ["KABIR", "JOSEPH", "MALIK", "LEENA"]
    for who in order:
        rows = [x for x in dlg if x["speaker"].startswith(who)]
        o += [f"### {who} ({len(rows)} takes)", "", "| Take | ~Time | Chapter | Shot | Line | Direction |",
              "|---|---|---|---|---|---|"]
        o += [f"| {x['take']} | {ts(x['time'], True)} | {x['chapter']} | {x['shot']} | {x['text']}"
              f"{' *(' + x['speaker'].split('(')[1] + '*' if '(' in x['speaker'] else ''} | {x['direction']} |" for x in rows]
        o.append("")
    o += ["## Notes on special lines", "",
          "- **T-numbers for the note and the inscription** (\"If you find the eighth…\", \"Seven names. Seven "
          "lives…\") are read by the NARRATOR as written words, not by a character.",
          "- **\"Has anyone come looking for me?\"** is the mysterious woman (Leena) as Joseph remembers her: "
          "soft and wary. It will be treated as a memory in the mix.",
          "- Character names to pronounce consistently: Kabir **Sen**, Leena **Var-ma**, Dev **Ma-lik**, "
          "Joseph **D'Costa**, Vikram **Seth-i**, Anika Roy, Maya Fernandes, Sara Thomas, Nisha Kapoor, "
          "Elena **Var-ga**, Rhea **Dut-ta**, Isabel **No-vak**, Meridian Global, Bengaluru, Kolkata, Prague.",
          "- \"2:17\" is read **\"two seventeen\"**."]
    (DOC / "05_voice_recording_script.md").write_text("\n".join(o) + "\n")

    # plain-text scripts for the booth
    def plain(rows, title, by="chapter"):
        out = [title, ""]
        cur = None
        for x in rows:
            key = x["chapter"] if by == "chapter" else x["speaker"].split(" ")[0]
            if key != cur:
                cur = key
                out += ["", f"=== {'CHAPTER ' if by == 'chapter' else ''}{cur.upper()} ===", ""]
            d = f"   [{x['direction']}]" if x["direction"] else ""
            out.append(f"{x['take']}  ~{ts(x['time'])}  {x['shot']}  {x['speaker']}:\n      {x['text']}{d}\n")
        return "\n".join(out) + "\n"
    (DOC / "05b_narrator_script.txt").write_text(plain(narr, "THE EIGHTH NAME — NARRATOR takes (file: T###_NARRATOR.wav)"))
    dl = sorted(dlg, key=lambda x: (order.index(next(o for o in order if x["speaker"].startswith(o))), x["take"]))
    (DOC / "05c_dialogue_script.txt").write_text(plain(dl, "THE EIGHTH NAME — DIALOGUE takes by character (file: T###_SPEAKER.wav)", by="speaker"))
    with open(DOC / "05d_takes.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["take", "approx_video_time", "chapter", "shot", "speaker", "text", "direction", "file_name"])
        for x in takes:
            spk = x["speaker"].split(" ")[0]
            w.writerow([x["take"], ts(x["time"], True), x["chapter"], x["shot"], x["speaker"], x["text"],
                        x["direction"], f"{x['take']}_{spk}.wav"])
    print(len(takes), "takes:", len(narr), "narrator,", len(dlg), "dialogue")


if __name__ == "__main__":
    main()
