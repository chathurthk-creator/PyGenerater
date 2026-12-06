#!/usr/bin/env python3
"""
Build the master timeline from the measured narration and the edit spec.
Usage: python3 timeline.py [voice]        (default hm_omega)  ->  render/timeline_<voice>.json
Every narration block keeps its own measured length; holds and chapter cards are inserted between blocks,
so the picture is cut to the voice, never the other way round.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import edit_spec as E
import brand as BR

XF = 0.5   # default crossfade between shots (s)


OPP = {"in": "out", "out": "in", "l": "r", "r": "l", "u": "d", "d": "u", "drift": "in"}


def split_long(shots, limit=7.5):
    """Split long image shots into two framings of the same picture (a real cut, not a held still).
    Graphics (quote cards, maps, counters) are left long on purpose: they need reading time."""
    out = []
    for s in shots:
        d = s["t1"] - s["t0"]
        if d <= limit or s["a"].startswith("g:"):
            out.append(s); continue
        n = 2 if d <= 2 * limit else 3
        for k in range(n):
            x = dict(s)
            x["t0"] = s["t0"] + d * k / n
            x["t1"] = s["t0"] + d * (k + 1) / n
            if k > 0:
                x.pop("fade_in", None)
                x["m"] = OPP.get(s["m"], "in") if k % 2 else s["m"]
                if s.get("page"):
                    x["fy"] = min(0.92, max(0.08, s.get("fy", 0.5) + (0.13 if k == 1 else -0.13)))
                elif s.get("fit"):
                    x["fit"] = False if k == 1 else True           # second framing fills the frame (detail)
                    x["fy"] = s.get("fy", 0.42)
                else:
                    z = s.get("z", (1.08, 1.18))
                    x["z"] = (z[1] * 1.25, z[1] * 1.35) if k == 1 else (z[0], z[0] * 1.08)
                    x["fx"] = min(0.8, max(0.2, s.get("fx", 0.5) + (0.12 if k == 1 else -0.12)))
            if k < n - 1:
                x.pop("fade_out", None)
            out.append(x)
    return out


def build(voice="hm_omega"):
    tim = json.load(open(os.path.join(ROOT, "narration", voice, "timing.json")))
    t = 0.0
    shots, vox, chapters = [], [], []
    # CS VAULT DARK FILES opening: animated logo, then the headphones message; the story starts after both
    shots.append(dict(t0=t, t1=t + BR.LOGO_SEC, a="g:logo_intro", m="none", cut="hard")); t += BR.LOGO_SEC
    shots.append(dict(t0=t, t1=t + BR.HEADPHONES_SEC, a="g:headphones", m="none", cut="hard")); t += BR.HEADPHONES_SEC
    for c in range(8):
        ch = tim[str(c)]
        c0 = t
        pre = E.PRE[c]
        if c in E.CHAPTER_CARDS:
            shots.append(dict(t0=t, t1=t + pre, a=f"g:chapter:{c}", m="drift", cut="dip"))
        else:
            shots.append(dict(t0=t, t1=t + pre, a="g:black", m="drift", cut="dip"))
        t += pre
        blocks = ch["blocks"]
        starts = []
        for i, b in enumerate(blocks):
            bid = f"{c}.{i:02d}"
            starts.append(t)
            vox.append(dict(block=bid, file=ch["file"], src0=b["start"], src1=b["end"], t0=t, t1=t + b["end"] - b["start"]))
            gap = (blocks[i + 1]["start"] - b["end"]) if i + 1 < len(blocks) else 0.6
            t += (b["end"] - b["start"]) + gap + E.HOLD_AFTER.get(bid, 0.0)
        ends = starts[1:] + [t]
        for i, b in enumerate(blocks):
            bid = f"{c}.{i:02d}"
            spec = E.SHOTS[bid]
            span = ends[i] - starts[i]
            fixed = sum(s.get("sec", 0) for s in spec)
            wsum = sum(s["w"] for s in spec if "sec" not in s) or 1.0
            free = max(0.0, span - fixed)
            if fixed > span:
                print(f"WARN {bid}: pinned shots {fixed:.1f}s exceed span {span:.1f}s")
            u = starts[i]
            for s in spec:
                d = s["sec"] * (span / fixed if fixed > span else 1.0) if "sec" in s else free * s["w"] / wsum
                shot = {k: v for k, v in s.items() if k not in ("w", "sec")}
                shot.update(t0=u, t1=u + d, block=bid)
                shots.append(shot)
                u += d
        if c == 0:   # series title card after the hook (replaces the mid-film logo sting: the logo appears only at the ends)
            shots.append(dict(t0=t, t1=t + BR.SERIES_SEC, a="g:series", m="none", cut="dip"))
            t += BR.SERIES_SEC
        chapters.append(dict(ch=c, t0=c0, t1=t))
    # after the closing line: a short pause in black, then the animated logo and the end screen
    shots.append(dict(t0=t, t1=t + 1.2, a="g:black", m="none", cut="hard")); t += 1.2
    shots.append(dict(t0=t, t1=t + BR.OUTRO_SEC, a="g:outro", m="none", cut="hard")); t += BR.OUTRO_SEC
    shots = split_long(shots)
    # report shot lengths
    short = [(s.get("block"), s["a"], round(s["t1"] - s["t0"], 2)) for s in shots if s["t1"] - s["t0"] < 2.5 and s["a"] not in ("g:black",)]
    long_ = [(s.get("block"), s["a"], round(s["t1"] - s["t0"], 2)) for s in shots if s["t1"] - s["t0"] > 8.5 and s["a"].startswith(("g:quote", "g:area", "g:owners", "g:privilege", "g:counter")) is False]
    out = dict(voice=voice, total=t, xf=XF, shots=shots, vox=vox, chapters=chapters)
    os.makedirs(os.path.join(ROOT, "render"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "render", f"timeline_{voice}.json"), "w"), indent=1, ensure_ascii=False)
    lens = [s["t1"] - s["t0"] for s in shots]
    print(f"total {int(t//60)}:{t%60:04.1f}  shots {len(shots)}  mean {sum(lens)/len(lens):.2f}s")
    for x in short: print("  short", x)
    for x in long_: print("  long ", x)
    return out


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "hm_omega")
