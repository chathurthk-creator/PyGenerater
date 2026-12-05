"""Audio package builder. Verifies the audio markup against the LOCKED script, exports tts/tts_lines.json,
and writes the audio documents 05-09 (using tts/out/render_report.json for measured line positions if present).
Run:  python audio_build.py            (docs + json)
"""
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa: E402  (locked timings)
from build import rows, SCENES, TOTAL, ts, words  # noqa: E402
from audio_direction import (MUSIC_V2, SYNTH_V2, SILENCES_V2,  # noqa
                             VOICES, LEXICON, NARR, DIALOGUE, ORDER, LEAD, TRACKS, MUSIC, SILENCES, SFX,  # noqa
                             LEAD_DEFAULT, CARD_S, ENDSCREEN_S, DELIVERY, HOLD, MIN_SCENE, TAIL, PAUSE_BEAT, PAUSE_LONG, TURN_GAP, READ_WPS)  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TTS = os.path.join(ROOT, "tts")
REPORT = os.path.join(TTS, "out", "render_report.json")
START = {f"S{r[0] + 1:02d}": (r[1], r[2]) for r in rows if r[0] != "INTRO"}
INTRO_AT = [r for r in rows if r[0] == "INTRO"][0][1]


def strip(m):
    s = m.replace("*", "")
    s = re.sub(r"\s*\|+\s*", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def role_of(label):
    return "HALO" if label == "HALO" else ("IRA" if label == "IRA" else None)


# ------------------------------------------------------------------ verification (locked text)
def verify():
    errs = []
    for i, s in enumerate(SCENES, 1):
        if s["narr"]:
            if i not in NARR:
                errs.append(f"S{i:02d}: narration has no direction")
            elif strip(NARR[i][0]) != s["narr"]:
                errs.append(f"S{i:02d}: narration markup differs from locked text\n  {strip(NARR[i][0])}\n  {s['narr']}")
        elif i in NARR:
            errs.append(f"S{i:02d}: direction for a scene with no narration")
        for k, (label, text) in enumerate(s["onscreen"]):
            if label in ("HALO", "IRA"):
                if (i, k) not in DIALOGUE:
                    errs.append(f"S{i:02d} line {k}: no dialogue entry")
                    continue
                voiced, mk, _ = DIALOGUE[(i, k)]
                if voiced and strip(mk) != text:
                    errs.append(f"S{i:02d} line {k}: dialogue markup differs\n  {strip(mk)}\n  {text}")
    return errs


def tts_text(t):
    for w, (resp, _) in LEXICON.items():
        if resp != w:
            t = re.sub(rf"\b{re.escape(w)}\b", resp, t)
    return t


def chunks(markup):
    out = []
    for piece in re.split(r"(\|\|\|?)", markup):
        if piece in ("||", "|||"):
            if out:
                out[-1]["pause_after"] = PAUSE_BEAT if piece == "||" else PAUSE_LONG
            continue
        txt = strip(piece)
        if txt:
            out.append(dict(text=tts_text(txt), pause_after=0.0))
    return out


def scene_events(i):
    s = SCENES[i - 1]
    order = ORDER.get(i) or ((["N"] if s["narr"] else []) + [("L", k) for k in range(len(s["onscreen"]))])
    evs, counters, prev_role = [], {"HALO": 0, "IRA": 0}, None
    for it in order:
        if it == "N":
            evs.append(dict(type="voice", role="NARRATOR", file=f"S{i:02d}_NAR", chunks=chunks(NARR[i][0]),
                            plain=s["narr"], direction=NARR[i][1]))
            prev_role = "NARRATOR"
        elif it[0] == "GAP":
            evs.append(dict(type="gap", seconds=it[1]))
        else:
            label, text = s["onscreen"][it[1]]
            r = role_of(label)
            d = DIALOGUE.get((i, it[1]))
            if r and d and d[0]:
                counters[r] += 1
                ev = dict(type="voice", role=r, file=f"S{i:02d}_{r}_{counters[r]}", chunks=chunks(d[1]),
                          plain=text, direction=d[2])
                if r == "HALO" and i == 34:
                    ev["fx"] = "halo_light"
                if r == "HALO" and i == 25:
                    ev["fx"] = "halo_confess"
                if prev_role in ("HALO", "IRA") and prev_role != r:
                    ev["gap_before"] = TURN_GAP
                evs.append(ev)
                prev_role = r
            else:
                evs.append(dict(type="read", seconds=round(max(1.2, words(text) / READ_WPS), 2), label=label, plain=text))
                prev_role = None
    return evs


def export_json():
    scenes = []
    for sid, (st, du) in START.items():
        i = int(sid[1:])
        scenes.append(dict(id=sid, start=round(st, 3), dur=du, lead=LEAD.get(i, LEAD_DEFAULT), events=scene_events(i),
                           speed=DELIVERY.get(i, 1.0), hold=HOLD.get(i, 0.0)))
    cfg = dict(total=round(TOTAL, 3), intro=dict(start=round(INTRO_AT, 3), dur=build.INTRO),
               voices={k: dict(engine_voice=v["engine_voice"], lang=v["lang"], speed=v["speed"]) for k, v in VOICES.items()},
               scenes=scenes, retime=dict(min_scene=MIN_SCENE, tail=TAIL, card=CARD_S, endscreen=ENDSCREEN_S))
    os.makedirs(TTS, exist_ok=True)
    json.dump(cfg, open(os.path.join(TTS, "tts_lines.json"), "w"), indent=1)
    return cfg


if __name__ == "__main__" and "--docs" not in sys.argv:
    e = verify()
    if e:
        print("\n".join(e))
        sys.exit(1)
    export_json()
    print("verified: all narration and dialogue match the locked script; tts_lines.json written")


# ------------------------------------------------------------------ v1 production documents
def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def build_srt(rep):
    cues = []
    for x in rep:
        if not x.get("file"):
            continue
        prefix = "" if x["role"] == "NARRATOR" else x["role"] + ": "
        for c in x["chunks"]:
            words_ = c["text"].replace("Halo", "HALO").replace("Oh-kah-for", "Okafor").replace("Preeya", "Priya").split()
            parts, cur = [], []
            for w in words_:
                cur.append(w)
                if len(" ".join(cur)) > 70:
                    parts.append(cur[:-1])
                    cur = [w]
            parts.append(cur)
            span = c["film_out"] - c["film_in"]
            tot = sum(len(" ".join(p)) for p in parts)
            t = c["film_in"]
            for p in parts:
                d = span * len(" ".join(p)) / tot
                cues.append((t, t + d, prefix + " ".join(p)))
                t += d
    out = []
    for n, (a, b, txt) in enumerate(cues, 1):
        out += [str(n), f"{srt_time(a)} --> {srt_time(b)}", txt, ""]
    return "\n".join(out)


def build_audio_doc(rep, mix):
    vox = {x["file"]: x for x in rep if x.get("file")}
    L = ["# Nobody Answered for 41 Days — Audio Direction, Timeline & Cue Sheet (v2)", "",
         "Audio production only. The story, narration, dialogue, scene order and timings are locked; every line "
         "below is checked word for word against `_build/story.py` by `_build/audio_build.py`.", "",
         "Markup (performance only): `|` short breath, `||` beat (~0.6 s), `|||` long pause (~1.1 s), "
         "`*word*` gentle emphasis.", "", "## 1. Voices", ""]
    for r, v in VOICES.items():
        L += [f"### {r}", f"- **Engine voice:** Kokoro `{v['engine_voice']}` ({v['lang']}), base speed {v['speed']} (x the scene's delivery multiplier). "
              f"Alternatives to audition: {v['alternatives']}.", f"- **Performance:** {v['brief']}",
              f"- **Processing:** {v['fx']}", ""]
    L += ["### Pronunciation", "", "| Word | Say | Fed to the TTS as |", "|---|---|---|"]
    L += [f"| {w} | {say} | `{resp}` |" for w, (resp, say) in LEXICON.items()]
    L += ["", "Messages Ira TYPES to Earth or Control (S17, S29, S33) and all Earth/Control messages stay on-screen "
          "text only: Earth never speaks in this film. Only HALO and Ira's spoken lines are voiced.", "",
          "## 2. Narration script with voice direction", ""]
    for i, (mk, d) in sorted(NARR.items()):
        x = vox.get(f"S{i:02d}_NAR")
        when = f" · {ts(x['film_in'])} · delivery x{DELIVERY.get(i, 1.0)}" if x else ""
        L += [f"**S{i:02d}{when}** — *{d}*", "", "> " + mk.replace("*", "**"), ""]
    L += ["## 3. Dialogue script — Ira and HALO", "", "| Scene | Time | Speaker | Line (with markup) | Direction |",
          "|---|---|---|---|---|"]
    for (i, k), (voiced, mk, d) in sorted(DIALOGUE.items()):
        label, text = SCENES[i - 1]["onscreen"][k]
        if voiced:
            f = [x for x in rep if x.get("file") and x["scene"] == f"S{i:02d}" and x["text"] == text][0]
            L.append(f"| S{i:02d} | {ts(f['film_in'])} | {label} | {mk} | {d} |")
        else:
            L.append(f"| S{i:02d} | — | {label} (typed) | *{text}* (not voiced) | {d} |")
    L += ["", "## 4. Scene-wise audio timeline (measured from the v2 render; scene lengths follow the delivery)", "",
          "| Scene | Start | Voice in → out | Voices | Speed used | Music | Key SFX |", "|---|---|---|---|---|---|---|"]
    cfg = json.load(open(os.path.join(TTS, "tts_lines.json")))
    tl = {s_["id"]: (s_["start"], s_["dur"]) for s_ in cfg["scenes"]}
    for sid, (st, du) in tl.items():
        xs = [x for x in rep if x["scene"] == sid and x.get("file")]
        vin = f"{min(x['film_in'] for x in xs):.1f} → {max(x['film_out'] for x in xs):.1f}" if xs else "—"
        who = ", ".join(sorted({x['role'] for x in xs})) or "—"
        spd = f"×{xs[0]['speed_mult']}" if xs else "—"
        mus = ", ".join(c["id"] + "/" + c["track"] for c in mix["music_cues"] if c["film_in"] < st + du and c["film_out"] > st) or "silence"
        fx = [s for s in SFX if f"S{s[0]:02d}" == sid]
        L.append(f"| {sid} | {ts(st)} | {vin} | {who} | {spd} | {mus} | {fx[0][2] if fx else '—'} |")
        if sid == "S02":
            L.append(f"| INTRO | {ts(cfg['intro']['start'])} | — | — | — | — | CS Vault intro ({cfg['intro']['dur']:.1f} s) |")
            if "card" in cfg:
                L.append(f"| CARD | {ts(cfg['card']['start'])} | — | — | — | soft air swell | 'For the best experience, wear headphones.' ({cfg['card']['dur']:.1f} s) |")
    if "endscreen" in cfg:
        e = cfg["endscreen"]
        L.append(f"| END SCREEN | {ts(e['start'])} | — | — | — | haunting tritone drone | 'STAY TUNED FOR PART 2' + CS Vault logo + amber ring; distant HALO chime ({e['dur']:.1f} s) |")
    L += ["", "## 5. Music cue sheet", "", "| Cue | Track | Film in | Film out | File offset | Clip gain | Fade in/out | Action |",
          "|---|---|---|---|---|---|---|---|"]
    acts = {m["id"]: m for m in MUSIC_V2}
    for c in mix["music_cues"]:
        if c["track"] == "synth":
            continue
        t, m = TRACKS[c["track"]], acts[c["id"]]
        L.append(f"| {c['id']} · {m['role']} | {t['title']} ({t['artist']}) | {ts(c['film_in'])} ({c['film_in']}) | {ts(c['film_out'])} ({c['film_out']}) | "
                 f"{c['file_offset']} s | {c['gain_db']:+.1f} dB | {c['fade_in']} / {c['fade_out']} s | {m['action']} |")
    L += ["", "Ducking (v2): under any voice the music drops 12 dB in the speech band and 6 dB below 250 Hz "
          "(80 ms attack, 450 ms release), so it rises in every gap but never covers a word.", "",
          "### Original synthesised score layers (video/synth_music.py)", "", "| Layer | Where | What |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c_} |" for a, b, c_ in SYNTH_V2]
    L += ["", "### Intentional silences (the only places the music stops)", ""] + [f"- **{a}:** {b}" for a, b in SILENCES_V2]
    L += ["", "## 6. SFX list", "", "| Scene | Cue | Sound | Source |", "|---|---|---|---|"]
    L += [f"| S{s:02d} | {c} | {d} | {src} |" for s, c, d, src in SFX]
    L += ["", "All SFX in v1 are synthesised by `tts/make_sfx.py` (original, no licence needed). "
          "Library recordings can replace any file in `video/assets/sfx/` under the same name.", "",
          "## 7. Export settings", "",
          "- **Voice stems (for Filmora):** WAV, 48 kHz, 24-bit (mono voice stems; stereo music/SFX/mix).",
          "- **Final mix:** −14 LUFS integrated, true peak ≤ −1.5 dBFS (YouTube reference).",
          "- **Video:** 1920×1080, 16:9, 30 fps, H.264 High profile, yuv420p, CRF 17; AAC-LC 320 kb/s, 48 kHz stereo; MP4 with faststart.",
          "- **Filmora export:** MP4 · H.264 · 1920×1080 · 30 fps · bitrate 'High' (≥ 16 Mb/s) · AAC 320 kb/s 48 kHz.", "",
          "## 8. Sync checklist", "",
          "- [ ] All 35 scene images are present in `video/assets/images/` (the renderer refuses to run otherwise).",
          f"- [ ] All stems start at 0:00 and are {ts(cfg['total'])} ({cfg['total']:.1f} s) long (VOICE, MUSIC, SFX, MIX).",
          f"- [ ] S01 static burst at 0:00.6; the music hard-stops at {cfg['intro']['start']:.1f} s; the CS Vault intro clip (with its own audio) runs {cfg['intro']['start']:.1f}–{cfg['intro']['start'] + cfg['intro']['dur']:.1f} s.",
          "- [ ] HALO's chime comes 0.4 s before each HALO line (S05, S07, S19, S25, S28, S34).",
          "- [ ] S15: the message tone lands right after the kettle click; the music drops out for 1.5 s on 'already waiting'.",
          "- [ ] S21: the music cuts exactly on 'noise' and the static takes over.",
          "- [ ] S26: 1.6 s of total silence after 'never received'.",
          "- [ ] S31: the Earth transmission tone comes 0.5 s before the music swell.",
          "- [ ] S33: only keys and the send tone under 'Just me.'",
          f"- [ ] After the final line: silence and the end title; the film ends at {cfg['total']:.1f} s.",
          "- [ ] Subtitles (`video/subtitles_en.srt`) match the spoken audio.", ""]
    return "\n".join(L)


def build_docs():
    rep = json.load(open(REPORT))
    mix = json.load(open(os.path.join(ROOT, "video", "render", "audio", "mix_report.json")))
    open(os.path.join(ROOT, "05_audio_direction_and_cues.md"), "w").write(build_audio_doc(rep, mix))
    open(os.path.join(ROOT, "video", "subtitles_en.srt"), "w").write(build_srt(rep))
    print("wrote 05_audio_direction_and_cues.md and video/subtitles_en.srt")


if __name__ == "__main__" and "--docs" in sys.argv:
    build_docs()
