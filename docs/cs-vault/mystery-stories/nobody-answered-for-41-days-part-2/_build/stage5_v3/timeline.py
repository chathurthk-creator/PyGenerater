#!/usr/bin/env python3
"""v3 timeline (same method as v2, reads the v2 voice recordings, which are unchanged). v2 notes:
v2 timeline: the Stage 3 / v1 method on the measured v2 voice lengths, with the approved tighter pacing:
turn gap 0.30 s (0.38 s in the slow, heavy scenes, speed <= 0.95), 0.32 s between two lines of the same speaker,
scene tail 0.15 s, the cut's own (shortened) holds. On-screen reading time unchanged: max(1.6, words/3.6) + 0.4.
SCREEN_OVER text starts with the next voiced line and never adds time unless it outlasts the scene."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); import cut
VO = os.path.join(P2, "stage5", "v2", "work", "vo"); VOICED = {"N", "HALO", "IRA", "IRA_REC", "MEERA"}
SAME_GAP, TAIL = 0.32, 0.15


def words(t): return len(re.findall(r"[\w'’]+", t))


def turn_gap(speed): return 0.30 if speed > 0.95 else 0.38


def main():
    rep = {x["file"]: x for x in json.load(open(os.path.join(VO, "vo_report.json")))}
    t = 0.0; out = dict(scenes=[])
    for sc in cut.SCENES:
        n = {}; evs = []; u = 0.1 if sc["id"] != "P01" else 0.4; prev = None; pend = None; extra_end = 0
        for ev in sc["events"]:
            k = ev[0]
            if prev and prev in VOICED and k in VOICED: u += turn_gap(sc["speed"]) if prev != k else SAME_GAP
            if k == "SCREEN_OVER":
                pend = dict(kind="SCREEN", label=ev[1], text=ev[2], dur=round(max(1.6, words(ev[2]) / cut.READ_WPS) + 0.4, 3), over=True); continue
            if k in VOICED:
                n[k] = n.get(k, 0) + 1; f = f"{sc['id']}_{k}_{n[k]}"; d = rep[f]["dur"]
                if pend: pend["t"] = round(max(0.1, u - (0.3 if sc["id"] != "P01" else 0.35)), 3); evs.append(pend); extra_end = max(extra_end, pend["t"] + pend["dur"]); pend = None
                evs.append(dict(kind=k, file=f, t=round(u, 3), dur=d, text=ev[1]))
            elif k == "SCREEN":
                i = sc["events"].index(ev); d = cut.SCREEN_DUR.get((sc["id"], i), max(1.6, words(ev[2]) / cut.READ_WPS) + 0.4); evs.append(dict(kind="SCREEN", label=ev[1], text=ev[2], t=round(u, 3), dur=round(d, 3)))
            else:
                d = ev[1]; evs.append(dict(kind="HOLD", t=round(u, 3), dur=d, hold=ev[3], note=ev[2]))
            u += d; prev = k
        dur = round(max(u, extra_end) + (TAIL if sc['id'] not in ('O1', 'O2') else -0.1), 3)
        out["scenes"].append(dict(id=sc["id"], start=round(t, 3), dur=dur, events=evs)); t += dur
    out["end"] = dict(id="E1", start=round(t, 3), dur=cut.END_CARD["dur"]); t += cut.END_CARD["dur"]; out["total"] = round(t, 3)
    json.dump(out, open(os.path.join(P2, "stage5", "v3", "work", "timeline.json"), "w"), indent=1)
    print(f"total {t:.1f} s = {int(t // 60)}:{t % 60:04.1f}")
    for s in out["scenes"]: print(f"  {s['id']} {s['start']:6.1f} {s['dur']:5.1f}")


if __name__ == "__main__":
    main()
