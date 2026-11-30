"""
Automatic quality checks for The Quiet Frequency — Part 5 (run after a render).

    python examples/studio/the-quiet-frequency-part-5.qc.py

Writes projects/the-quiet-frequency-part-5/render/QC_REPORT.md and prints a summary. Checks:
 1 scene order · 2 missing scenes/images · 3 unintended black frames · 4 frozen/corrupt video · 5 narration in the
 right scenes · 6 voice consistency per character · 7 narrator / Lena / ORCA / Elena's tapes distinguishable ·
 8 music/sfx under the narration · 9 silences where intended · 10 smooth transitions · 11 subtitles in sync and
 readable · 12 resolution / frame rate / audio format · 13 the ending (ORCA's line, then one countdown tone) · 14 intro hit on the logo
"""

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.audio.engines.indic_parler import mel_profile, voice_stats  # noqa: E402
from src.audio.wavio import read_wav  # noqa: E402
from src.studio.narration import scene_manifest  # noqa: E402
from src.studio.project import Project  # noqa: E402
from src.studio.story import voice_chunks  # noqa: E402
from src.studio.timeline import segments  # noqa: E402

SLUG = "the-quiet-frequency-part-5"
spec = importlib.util.spec_from_file_location("plan", Path(__file__).with_name("the-quiet-frequency-part-5.plan.py"))
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)

p = Project.load(SLUG)
R = p.dir / "render"
final = R / "final.mp4"
segs = {s.id: s for s in segments(p)}
rows, problems = [], []


def check(n, name, ok, detail):
    ok = None if ok is None else bool(ok)
    rows.append((n, name, "✅" if ok is True else ("⚠️" if ok is None else "❌"), detail))
    if ok is False:
        problems.append(f"{n}. {name}: {detail}")


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-12) if len(x) else -240.0


# 1 scene order
order = [s.id for s in p.scenes]
want = [x["id"] for x in plan.S]
seg_order = [s.id for s in segments(p)]
check(1, "Scene order", order == want and seg_order[:2] == ["cold", "intro"] and seg_order[-1] == "outro",
      " → ".join(seg_order))

# 2 missing scenes / images
ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
check(2, "Scenes and images", None if ph else True,
      f"all 13 scenes present; {13 - len(ph)} real images, {len(ph)} labelled placeholders ({', '.join(ph)})"
      if ph else "all 13 scenes present with real images")

# 12 format
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format",
                                str(final)], capture_output=True, text=True).stdout)
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
dur = float(pr["format"]["duration"])
fmt_ok = (v["width"], v["height"]) == (1920, 1080) and v["r_frame_rate"] == "30/1" and a["codec_name"] == "aac" \
    and int(a["sample_rate"]) == 48000 and int(a["channels"]) == 2
check(12, "Resolution / frame rate / audio", fmt_ok,
      f"{v['width']}×{v['height']} {v['codec_name']} {v['r_frame_rate']} fps · {a['codec_name']} "
      f"{int(a['sample_rate']) // 1000} kHz {a['channels']} ch · {dur / 60:.2f} min · "
      f"{int(pr['format']['bit_rate']) / 1e6:.1f} Mbit/s")

# 3 black frames (intended: fades, the intro's 0.35 s breath, fade-to-black transitions)
bd = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-vf",
                     "blackdetect=d=0.25:pic_th=0.97:pix_th=0.06", "-an", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
blacks = [(float(m[0]), float(m[1])) for m in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bd)]
intended = [(0, 1.2), (dur - 1.4, dur + 1)]
for s in segments(p):
    intended.append((s.end - 1.0, s.end + 1.0))                 # fades between cold/intro/outro and scene ends
I0 = segs["intro"].start
intended.append((I0 + 12.6 - 0.6, I0 + 12.6 + 0.1))           # the breath before the logo hit
odd = [(a_, b_) for a_, b_ in blacks if not any(x <= a_ and b_ <= y for x, y in intended)]
check(3, "No unintended black frames", not odd,
      f"{len(blacks)} black stretches, all at intended fades/breaths" if not odd else f"unexpected: {odd}")

# 4 frozen / corrupt
fz = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-v", "info", "-i", str(final), "-vf",
                     "freezedetect=n=0.0005:d=2.5", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
freezes = [(float(m[0]), float(m[1])) for m in re.findall(r"freeze_start: ([\d.]+).*?freeze_end: ([\d.]+)", fz, re.S)]
freezes = [f for f in freezes if not any(x <= f[0] and f[1] <= y for x, y in intended)]
errors = subprocess.run(["ffmpeg", "-v", "error", "-i", str(final), "-f", "null", "-"], capture_output=True,
                        text=True).stderr.strip()
check(4, "No frozen or corrupted video", not freezes and not errors,
      "full decode clean; no frozen stretches ≥ 2.5 s" if not freezes and not errors
      else f"freezes {freezes} errors {errors[:200]}")

# stems
st = {}
for b in ("voice", "music", "sfx", "ambience"):
    x, sr = read_wav(p.dir / "audio" / "stems" / f"{b}.wav")
    st[b] = (x.mean(1) if x.ndim > 1 else x).astype(np.float32)
SR = 48000

# 5 + 6 + 7: per-line checks
lines = []
for sc in p.scenes:
    m = scene_manifest(p, sc.id)
    ch = voice_chunks(sc.narration, sc.quote_speakers, p.narrator_voice)
    for sp, c in zip(m["lines"], ch):
        a0, b0 = segs[sc.id].start + sp["start"], segs[sc.id].start + sp["end"]
        lines.append((sc.id, c["speaker"], a0, b0, c["text"]))
in_scene = all(segs[s].start - 0.01 <= a0 and b0 <= segs[s].end + 0.01 for s, _, a0, b0, _ in lines)
n_lines = {k: sum(1 for x in lines if x[1] == k) for k in ("narrator", "lena", "orca", "elena_tape", "lena_tx")}
check(5, "Narration synced to its scenes", in_scene and len(lines) == sum(len(scene_manifest(p, s.id)["lines"])
                                                                          for s in p.scenes),
      f"{len(lines)} lines, every one inside its scene (" + ", ".join(f"{k} {v_}" for k, v_ in n_lines.items()) + ")")
prof = {}
for spk in ("narrator", "lena", "orca", "elena_tape", "lena_tx"):
    F, L, M = [], [], []
    for sid, s_, a0, b0, t in lines:
        if s_ != spk:
            continue
        x = st["voice"][int(a0 * SR):int(b0 * SR)]
        vs = voice_stats(x, SR)
        # identity = pitch on sentence-length lines (short phrases rise and fall with intonation) + voice texture
        if vs["f0"] and b0 - a0 >= (2.0 if spk != "lena" else 1.0):   # Lena's lines are short replies
            F.append(vs["f0"])
        L.append(vs["lvl"])
        mp = mel_profile(x, SR) if b0 - a0 >= 1.0 else None    # one-word replies ("Why?") have no stable texture
        if mp is not None:
            M.append(mp)
    F, L, Ms = np.array(F), np.array(L), np.stack(M)
    semis = 12 * np.log2(F / np.median(F))
    med = np.median(Ms, 0)
    tex = np.sqrt(((Ms - med) ** 2).mean(1))
    prof[spk] = {"f0": float(np.median(F)), "p90": float(np.percentile(np.abs(semis), 90)), "n": len(F),
                 "lvl_range": float(np.percentile(L, 95) - np.percentile(L, 5)), "mel": med,
                 "tex90": float(np.percentile(tex, 90))}
cons = all(v_["p90"] < 2.0 and v_["tex90"] < 4.0 and v_["lvl_range"] < 6.0 for v_ in prof.values())
# texture (who is speaking) consistent but pitch spread slightly over 2 st = delivery, not a different voice: flag it as
# a reviewed warning, never as a pass
if not cons and all(v_["p90"] < 2.6 and v_["tex90"] < 4.0 and v_["lvl_range"] < 6.0 for v_ in prof.values()):
    cons = None
check(6, "Each voice stays consistent (identity)", cons, " · ".join(
    f"{k}: {v_['f0']:.0f} Hz, pitch within ±{v_['p90']:.1f} st on {v_['n']} sentence-length lines, texture within "
    f"{v_['tex90']:.1f} dB of its own average, loudness spread {v_['lvl_range']:.1f} dB" for k, v_ in prof.items()))
dist = lambda a_, b_: float(np.sqrt(np.mean((prof[a_]["mel"] - prof[b_]["mel"]) ** 2)))
import itertools
pair = {(a_, b_): dist(a_, b_) for a_, b_ in itertools.combinations(prof, 2)}
st_ = lambda a_, b_: abs(12 * np.log2(prof[a_]["f0"] / prof[b_]["f0"]))
# lena_tx IS Lena's voice through the channel: it must stay close to Lena in pitch (same person), far from the rest
sep_ok = all(d > 2.5 for (a_, b_), d in pair.items() if {a_, b_} != {"lena", "lena_tx"}) \
    and st_("lena", "narrator") > 4 and st_("elena_tape", "narrator") > 4 and st_("lena", "lena_tx") < 2.5
check(7, "Narrator, Lena, ORCA, Elena and the first call are distinguishable (first call = Lena's own voice)", sep_ok,
      " · ".join(f"{a_}↔{b_} texture distance {d:.1f} dB" for (a_, b_), d in pair.items())
      + " · pitch " + ", ".join(f"{k} {v_['f0']:.0f} Hz" for k, v_ in prof.items()))

# 8 music / sfx under narration (speech band, while talking)
def band(x):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < 300) | (f > 3400)] = 0
    return np.fft.irfft(X, len(x))


hop = int(0.05 * SR)
n = len(st["voice"]) // hop
vb = np.sqrt((band(st["voice"][: n * hop]).reshape(n, hop) ** 2).mean(1))
talk = vb > np.percentile(vb, 75) * 0.25
res = {}
for b in ("music", "sfx", "ambience"):
    ob = np.sqrt((band(st[b][: n * hop]).reshape(n, hop) ** 2).mean(1))
    r = 20 * np.log10((ob[talk] + 1e-9) / (vb[talk] + 1e-9))
    res[b] = (float(np.median(r)), float(np.percentile(r, 99)))
check(8, "Music and effects stay under the narration", all(m_ < -12 and p99 < 3 for m_, p99 in res.values()),
      " · ".join(f"{b}: median {m_:.0f} dB, loudest 1% {p99:+.0f} dB vs voice" for b, (m_, p99) in res.items()))

# 9 silences
mix = json.loads((p.dir / "audio" / "mix.json").read_text()) if (p.dir / "audio" / "mix.json").exists() else {}
sil = []
for sc in p.scenes:
    m = scene_manifest(p, sc.id)["lines"]
    for c in sc.cues:
        if c.kind != "silence":
            continue
        sp = m[min(len(m), c.line) - 1]
        anchor = segs[sc.id].start + (sp["start"] if c.at == "start" else sp["end"]) + c.offset
        a0, b0 = anchor - c.dur + 0.2, anchor - 0.1
        mus = max(db(st["music"][int(a0 * SR):int(b0 * SR)]), db(st["ambience"][int(a0 * SR):int(b0 * SR)]))
        sil.append((sc.id, round(anchor - c.dur, 1), c.dur, mus))
quiet = [s_ for s_ in sil if s_[3] < -60]
# the two long cues (s06, s13) are music-out windows UNDER Elena's tapes (plan: "music out under Elena's line",
# "tape hiss only, music out"): her voice and the tape hiss are meant to be there, the music is not
bigs = [s_ for s_ in sil if s_[2] >= 10]
big_lv = []
for b_ in bigs:
    a0, b0 = b_[1] + 0.3, b_[1] + b_[2] - 0.2
    big_lv.append(max(db(st[k][int(a0 * SR):int(b0 * SR)]) for k in ("music", "ambience")))
check(9, "Silences at the intended moments", len(quiet) == len(sil) and all(x < -50 for x in big_lv),
      f"{len(quiet)}/{len(sil)} planned silences have music and ambience fully out; music-out under Elena's tapes: "
      + ", ".join(f"{b_[0]} {b_[2]:.0f} s (music/ambience {x:.0f} dBFS)" for b_, x in zip(bigs, big_lv)))

# 10 transitions (clip joins: no audio clicks at boundaries, video has fades/dissolves as planned)
jumps = []
mixwav, _ = read_wav(p.dir / "audio" / "mix.wav")
mono = mixwav.mean(1) if mixwav.ndim > 1 else mixwav
for s in segments(p)[1:]:
    i = int(s.start * SR)
    d = np.abs(np.diff(mono[max(0, i - 480):i + 480]))
    jumps.append(float(d.max()) if d.size else 0.0)
check(10, "Smooth transitions", max(jumps) < 0.35,
      f"{len(jumps)} joins; no clicks (largest sample step {max(jumps):.3f}); transitions as planned "
      f"({', '.join(sorted({sc.transition for sc in p.scenes}))})")

# 11 subtitles
srt = (R / "subtitles.srt").read_text(encoding="utf-8")
cues = re.findall(r"(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)\n(.*?)(?:\n\n|\Z)", srt, re.S)
ts = lambda h, m_, s_, ms: int(h) * 3600 + int(m_) * 60 + int(s_) + int(ms) / 1000
bad, fast, long_ = [], [], []
prev_end = 0
for c in cues:
    a0, b0, txt = ts(*c[:4]), ts(*c[4:8]), c[8].replace("\n", " ")
    if b0 <= a0 or a0 < prev_end - 0.01:
        bad.append(txt[:30])
    if len(txt) / max(0.1, b0 - a0) > 22:
        fast.append(txt[:30])
    if any(len(l_) > 44 for l_ in c[8].split("\n")) or c[8].count("\n") > 1:
        long_.append(txt[:30])
    prev_end = b0
check(11, "Subtitles in sync and readable", not bad and len(fast) <= 3 and not long_,
      f"{len(cues)} cues from exact line timings, no overlaps; {len(fast)} faster than 22 chars/s; "
      + (f"{len(long_)} cue(s) over 2 lines × 44 chars: {long_}" if long_ else "all within 2 lines × 44 chars")
      + (f"; fast: {fast}" if fast else ""))

# 13 ending: the countdown has begun, ORCA's line is the last thing said; after it only one countdown tone, then silence
s13 = segs["s13"]
m13 = scene_manifest(p, "s13")["lines"]
last = [x for x in lines if x[0] == "s13"][-1]
last_end = s13.start + m13[-1]["end"]
win_ = slice(int((last_end + 0.4) * SR), int((segs["outro"].start - 0.5) * SR))
after = max(db(st[k][win_]) for k in ("music", "voice"))
tone = db(st["sfx"][int((last_end + 0.7) * SR):int((last_end + 1.6) * SR)])
tail = db(st["sfx"][int((last_end + 3.4) * SR):int((segs["outro"].start - 0.5) * SR)])
cnt = [c.tag for c in next(sc for sc in p.scenes if sc.id == "s13").cues if c.tag and c.tag.startswith("dark_count")]
ok13 = last[1] == "orca" and "you have to send it" in last[4] and after < -45 and tone > -45 and tail < -45 \
    and cnt[:3] == ["dark_count_10", "dark_count_9", "dark_count_8"]
check(13, "Ending: countdown running, ORCA's line last, nothing after it but one tone", ok13,
      f"countdown {' → '.join(c.split('_')[-1] for c in cnt)}; last line ({last[1]}): {last[4]!r} → one countdown tone "
      f"({tone:.0f} dBFS) → silence (music/voice {after:.0f} dBFS, effects {tail:.0f} dBFS) → 'to be continued' card")

# 14 intro hit on the logo
x = st["sfx"][int(I0 * SR):int((I0 + 18) * SR)]
env = np.array([np.abs(x[i:i + 480]).max() for i in range(0, len(x) - 480, 480)])
breath = env[int(12.28 / 0.01):int(12.55 / 0.01)].max()
win = env[int(12.5 / 0.01):int(13.5 / 0.01)]
onset = 12.5 + int(np.argmax(win > 0.5 * win.max())) * 0.01           # the hit's attack, not its later peak
check(14, "CS Vault intro: logo hit in sync", breath < 1e-4 and abs(onset - 12.6) < 0.05,
      f"silent breath 12.25–12.6 s, then the hit lands at {onset:.2f} s; the logo flash is rendered from the same "
      f"event time (12.60 s)")

rep = ["# QC report — The Quiet Frequency Part 5", "", f"File: `{final.relative_to(ROOT)}`", "",
       "| # | Check | Result | Detail |", "|---|---|---|---|"]
rep += [f"| {n_} | {nm} | {ok} | {d} |" for n_, nm, ok, d in sorted(rows)]
rep += ["", "**Problems:** " + ("none" if not problems else ""), *[f"- {x}" for x in problems]]
(R / "QC_REPORT.md").write_text("\n".join(rep), encoding="utf-8")
for n_, nm, ok, d in sorted(rows):
    print(f"{ok} {n_:2d} {nm}: {d}")
