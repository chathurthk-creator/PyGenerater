#!/usr/bin/env python3
"""Stage 5 timeline: the Stage 3 method (build.py) with the measured voice lengths in place of the estimates.
Same lead (0.1 s), same on-screen reading time (max(1.6, words/3.6) + 0.4), same holds, same turn gap (0.3 s),
same tail (0.25 s). One addition: 0.45 s between two consecutive lines of the same speaker (Stage 3 counted
0 there), so paragraphs do not run into each other; and a wider turn gap in the slow scenes (turn_gap)."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); import story, build
VO = os.path.join(P2, "stage5", "work", "vo")
VOICED = {"N", "HALO", "IRA", "IRA_REC", "MEERA"}
SAME_GAP = 0.45


def turn_gap(speed):
    """Stage 3's 0.3 s between speakers, widened in the slow, emotional scenes (scene speed <= 0.95) so
    heavy exchanges are not answered instantly: 0.30 s at speed >= 0.97, 0.42 s at 0.96, 0.55 s at <= 0.95."""
    return 0.30 if speed >= 0.97 else (0.42 if speed > 0.95 else 0.55)


def main():
    rep = {x["file"]: x for x in json.load(open(os.path.join(VO, "vo_report.json")))}
    t = 0.0; out = dict(opening=[], scenes=[], end=None)
    for o in story.OPENING:
        out["opening"].append(dict(id=o["id"], start=round(t, 3), dur=o["dur"])); t += o["dur"]
    for sc in story.SCENES:
        n = {}; evs = []; u = 0.1; prev = None
        for ev in sc["events"]:
            k = ev[0]
            if prev and prev in VOICED and k in VOICED:
                u += turn_gap(sc["speed"]) if prev != k else SAME_GAP
            if k in VOICED:
                n[k] = n.get(k, 0) + 1; f = f"{sc['id']}_{k}_{n[k]}"; d = rep[f]["dur"]
                evs.append(dict(kind=k, file=f, t=round(u, 3), dur=d, text=ev[1]))
            elif k == "SCREEN":
                d = max(1.6, build.words(ev[2]) / story.READ_WPS) + 0.4
                evs.append(dict(kind="SCREEN", label=ev[1], text=ev[2], t=round(u, 3), dur=round(d, 3)))
            else:
                d = ev[1]; evs.append(dict(kind="HOLD", t=round(u, 3), dur=d, hold=ev[3], note=ev[2]))
            u += d; prev = k
        dur = round(u + story.SCENE_TAIL, 3)
        est = build.scene_len(sc)
        out["scenes"].append(dict(id=sc["id"], start=round(t, 3), dur=dur, stage3=round(est, 2), events=evs))
        t += dur
    out["end"] = dict(id="E1", start=round(t, 3), dur=story.END_CARD["dur"]); t += story.END_CARD["dur"]
    out["total"] = round(t, 3)
    json.dump(out, open(os.path.join(P2, "stage5", "work", "timeline.json"), "w"), indent=1)
    s3 = sum(o["dur"] for o in story.OPENING) + sum(build.scene_len(s) for s in story.SCENES) + story.END_CARD["dur"]
    print(f"total {t:.1f} s = {int(t//60)}:{t%60:04.1f}   (Stage 3 estimate {int(s3//60)}:{s3%60:04.1f})")
    for s in out["scenes"]:
        if abs(s["dur"] - s["stage3"]) > 2.5: print(" ", s["id"], s["stage3"], "->", s["dur"])


if __name__ == "__main__":
    main()
