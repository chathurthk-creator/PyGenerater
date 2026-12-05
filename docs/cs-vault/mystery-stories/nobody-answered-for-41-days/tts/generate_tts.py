#!/usr/bin/env python3
"""
Offline voice generator for "Nobody Answered for 41 Days" (Kokoro-82M via kokoro-onnx).

Reads tts_lines.json (exported from the locked script by _build/audio_build.py) and writes:
  out/lines/S05_HALO_1.wav ...   each voiced line, processed, 48 kHz / 24-bit mono
  out/scenes/S05_VO.wav          all voices for one scene, exactly the scene's length
  out/stems/VO_NARRATOR.wav, VO_HALO.wav, VO_IRA.wav, VO_ALL.wav
                                 full-length tracks (6:10, with the intro gap) that line up at 0:00 in Filmora
  out/render_report.json / .csv  where every line landed, speed used, any overflow

Timings are locked: each scene's voice audio is fitted inside the scene's duration by first tightening
pauses, then (only if needed) speeding the voice up a little (max +12%). Anything that still does not fit
is reported as an overflow; nothing is ever moved into another scene silently.

Requirements (all free, offline after the first download):
  pip install kokoro-onnx soundfile numpy
  ffmpeg on PATH
  kokoro-v1.0.onnx and voices-v1.0.bin in this folder (see 09_tts_workflow_export_checklist.md)

Usage:  python generate_tts.py --retime   (v2: scene lengths follow the delivery; rewrites tts_lines.json timings)
        python generate_tts.py            (all scenes, fitted into the planned timings as in v1)
        python generate_tts.py S25 S26    (only these scenes; stems are still rebuilt from out/lines)
"""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SR = 48000

FX = {
    "NARRATOR": "highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=10:release=200",
    "IRA": "highpass=f=90,aecho=0.9:0.85:18|29:0.06|0.04",
    "HALO": "highpass=f=180,lowpass=f=7500,chorus=0.85:0.9:25:0.25:0.3:1.5,aecho=0.9:0.8:35:0.12",
    "HALO_LIGHT": "highpass=f=150,lowpass=f=9000,aecho=0.9:0.8:35:0.06",
    # v2 confession: the same calm voice, but with a faint sub-octave shadow under it and a longer, colder tail
    "HALO_CONFESS": ("highpass=f=160,lowpass=f=7200,asplit[a][b];"
                     "[b]rubberband=pitch=0.5:formant=preserved,lowpass=f=1400,volume=0.32[b2];"
                     "[a]chorus=0.8:0.9:28:0.3:0.32:1.1,aecho=0.9:0.85:70|140:0.16|0.09[a2];"
                     "[a2][b2]amix=inputs=2:normalize=0"),
}
TARGET_RMS_DB = {"NARRATOR": -20.0, "IRA": -21.5, "HALO": -21.0}
PEAK_DB = -2.0
MAX_SPEEDUP = 1.12
MIN_PAUSE_SCALE = 0.45


def db(x):
    return 10 ** (x / 20)


def trim(a, sr, thr=0.01, pad=0.03):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    p = int(pad * sr)
    return a[max(0, idx[0] - p): min(len(a), idx[-1] + p)]


def ffmpeg_fx(a, sr_in, chain):
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "i.wav"), os.path.join(td, "o.wav")
        sf.write(i, a, sr_in, subtype="FLOAT")
        flt = (chain + "," if chain else "") + f"aresample={SR}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af", flt, "-ac", "1", "-c:a", "pcm_f32le", o],
                       check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def normalise(a, role):
    voiced = a[np.abs(a) > 0.005]
    rms = np.sqrt(np.mean(voiced ** 2)) if len(voiced) else 1e-9
    a = a * (db(TARGET_RMS_DB[role]) / rms)
    pk = np.max(np.abs(a)) if len(a) else 0
    if pk > db(PEAK_DB):
        a = a * (db(PEAK_DB) / pk)
    return a.astype(np.float32)


class Voice:
    def __init__(self, cfg):
        from kokoro_onnx import Kokoro
        self.k = Kokoro(os.path.join(HERE, "kokoro-v1.0.onnx"), os.path.join(HERE, "voices-v1.0.bin"))
        self.cfg = cfg
        self.cache = {}

    def chunk(self, role, text, speed):
        key = (role, text, round(speed, 3))
        if key not in self.cache:
            v = self.cfg["voices"][role]
            a, sr = self.k.create(text, voice=v["engine_voice"], speed=speed, lang=v["lang"])
            self.cache[key] = (trim(np.asarray(a, dtype=np.float32), sr), sr)
        return self.cache[key]

    def line(self, ev, speed_mult, pause_scale):
        """Render one voiced event: chunks joined by scaled pauses, FX, normalised. Returns 48 kHz float array."""
        role = ev["role"]
        speed = self.cfg["voices"][role]["speed"] * speed_mult
        parts, sr, marks, pos = [], 24000, [], 0
        for c in ev["chunks"]:
            a, sr = self.chunk(role, c["text"], speed)
            marks.append((pos / sr, (pos + len(a)) / sr))
            parts.append(a)
            pos += len(a)
            if c["pause_after"] > 0:
                z = int(c["pause_after"] * pause_scale * sr)
                parts.append(np.zeros(z, dtype=np.float32))
                pos += z
        a = np.concatenate(parts)
        chain = {"halo_light": FX["HALO_LIGHT"], "halo_confess": FX["HALO_CONFESS"]}.get(ev.get("fx"), FX[role])
        return normalise(ffmpeg_fx(a, sr, chain), role), marks


def plan_scene(voice, sc, speed_mult, pause_scale):
    rendered, t = [], sc["lead"] * pause_scale
    for n, ev in enumerate(sc["events"]):
        if n > 0:
            t += ev.get("gap_before", 0.3) * pause_scale
        if ev["type"] == "voice":
            a, marks = voice.line(ev, speed_mult, pause_scale)
            rendered.append((ev, t, a, marks))
            t += len(a) / SR
        elif ev["type"] == "read":
            rendered.append((ev, t, None, None))
            t += ev["seconds"] * max(pause_scale, 0.7)
        elif ev["type"] == "gap":
            t += ev["seconds"]  # deliberate silences are never shortened
    return rendered, t


def fit_scene(voice, sc):
    for speed_mult in [1.0, 1.04, 1.08, MAX_SPEEDUP]:
        for ps in [1.0, 0.8, 0.65, MIN_PAUSE_SCALE]:
            rendered, need = plan_scene(voice, sc, speed_mult, ps)
            if need <= sc["dur"] - 0.15:
                return rendered, need, speed_mult, ps, 0.0
    return rendered, need, speed_mult, ps, round(need - sc["dur"], 2)


def main():
    cfg = json.load(open(os.path.join(HERE, "tts_lines.json")))
    only = set(sys.argv[1:])
    for d in ("lines", "scenes", "stems"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    voice = Voice(cfg)
    total = cfg["total"]
    retime = "--retime" in sys.argv
    only.discard("--retime")
    pre = {}
    if retime:
        # v2: the performance sets the clock. Render every scene at its delivery speed with full pauses,
        # then give it exactly the time it needs plus a short tail and any deliberate hold.
        rt, t = cfg["retime"], 0.0
        for sc in cfg["scenes"]:
            rendered, need = plan_scene(voice, sc, sc["speed"], 1.0)
            dur = round(max(rt["min_scene"], need + rt["tail"] + sc["hold"]), 2)
            pre[sc["id"]] = (rendered, need, sc["speed"], 1.0, 0.0)
            sc["start"], sc["dur"] = round(t, 3), dur
            t += dur
            if sc["id"] == "S02":
                cfg["intro"]["start"] = round(t, 3)
                t += cfg["intro"]["dur"]
                if rt.get("card"):  # headphone card right after the intro
                    cfg["card"] = dict(start=round(t, 3), dur=rt["card"])
                    t += rt["card"]
        if rt.get("endscreen"):  # Part 2 end screen after the film's ending
            cfg["endscreen"] = dict(start=round(t, 3), dur=rt["endscreen"])
            t += rt["endscreen"]
        cfg["total"] = total = round(t, 3)
        cfg["retimed"] = True
        json.dump(cfg, open(os.path.join(HERE, "tts_lines.json"), "w"), indent=1)
        print(f"retimed: total {total:.1f} s (intro {cfg['intro']['dur']} s, card {rt.get('card', 0)} s, end screen {rt.get('endscreen', 0)} s)")
    stems = {r: np.zeros(int(total * SR) + SR, dtype=np.float32) for r in ("NARRATOR", "HALO", "IRA")}
    report = []
    for sc in cfg["scenes"]:
        sid = sc["id"]
        if only and sid not in only:
            # reuse existing line files so the stems stay complete
            for ev in sc["events"]:
                if ev["type"] == "voice":
                    p = os.path.join(OUT, "lines", ev["file"] + ".wav")
                    rp = os.path.join(OUT, "render_report.json")
                    if os.path.exists(p) and os.path.exists(rp):
                        old = {x["file"]: x for x in json.load(open(rp)) if x.get("file")}
                        if ev["file"] in old:
                            a, _ = sf.read(p, dtype="float32")
                            s = int(old[ev["file"]]["film_in"] * SR)
                            stems[ev["role"]][s:s + len(a)] += a
                            report.append(old[ev["file"]])
            continue
        rendered, need, spd, ps, over = pre[sid] if retime else fit_scene(voice, sc)
        scene_mix = np.zeros(int(max(sc["dur"], need) * SR) + 1, dtype=np.float32)
        for ev, t, a, marks in rendered:
            if a is None:
                report.append(dict(scene=sid, file=None, role="TEXT", label=ev["label"], text=ev["plain"],
                                   scene_in=round(t, 2), film_in=round(sc["start"] + t, 2),
                                   film_out=round(sc["start"] + sc["dur"], 2), overflow_s=over))
                continue
            sf.write(os.path.join(OUT, "lines", ev["file"] + ".wav"), a, SR, subtype="PCM_24")
            s = int(t * SR)
            end = min(len(scene_mix), s + len(a))
            scene_mix[s:end] += a[: end - s]
            fs = int((sc["start"] + t) * SR)
            stems[ev["role"]][fs:fs + len(a)] += a
            report.append(dict(scene=sid, file=ev["file"], role=ev["role"], text=ev["plain"],
                               scene_in=round(t, 2), scene_out=round(t + len(a) / SR, 2),
                               film_in=round(sc["start"] + t, 2), film_out=round(sc["start"] + t + len(a) / SR, 2),
                               speed_mult=spd, pause_scale=ps, scene_dur=sc["dur"], overflow_s=over,
                               chunks=[dict(text=c["text"], film_in=round(sc["start"] + t + m[0], 2),
                                            film_out=round(sc["start"] + t + m[1], 2))
                                       for c, m in zip(ev["chunks"], marks)]))
        sf.write(os.path.join(OUT, "scenes", f"{sid}_VO.wav"), np.clip(scene_mix, -1, 1), SR, subtype="PCM_24")
        flag = f"  OVERFLOW {over}s" if over else ""
        print(f"{sid}: need {need:5.2f}s of {sc['dur']:5.2f}s  speed x{spd}  pauses x{ps}{flag}")
    n = int(total * SR)
    allmix = np.zeros(n, dtype=np.float32)
    for r, a in stems.items():
        sf.write(os.path.join(OUT, "stems", f"VO_{r}.wav"), np.clip(a[:n], -1, 1), SR, subtype="PCM_24")
        allmix += a[:n]
    sf.write(os.path.join(OUT, "stems", "VO_ALL.wav"), np.clip(allmix, -1, 1), SR, subtype="PCM_24")
    report.sort(key=lambda x: x["film_in"])
    json.dump(report, open(os.path.join(OUT, "render_report.json"), "w"), indent=1)
    with open(os.path.join(OUT, "render_report.csv"), "w") as f:
        f.write("scene,file,role,film_in,film_out,speed_mult,pause_scale,overflow_s,text\n")
        for x in report:
            f.write(f"{x['scene']},{x['file'] or ''},{x['role']},{x['film_in']},{x['film_out']},"
                    f"{x.get('speed_mult', '')},{x.get('pause_scale', '')},{x['overflow_s']},\"{x['text']}\"\n")
    print(f"Done. Stems: {total:.1f}s at {SR} Hz / 24-bit in {os.path.join(OUT, 'stems')}")


if __name__ == "__main__":
    main()
