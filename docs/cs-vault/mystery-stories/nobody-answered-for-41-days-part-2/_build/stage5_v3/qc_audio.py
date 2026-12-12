#!/usr/bin/env python3
"""Objective audio checks on the stems and master: voice clarity over music+SFX in the speech band, music level
under voice and in gaps, empty stretches outside the designed silences, silence verification, clipping."""
import os, sys, json, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
W = os.path.join(P2, "stage5", "v3", "work"); AU = os.path.join(W, "audio"); SR = 48000
rep = json.load(open(os.path.join(AU, "mix_report.json"))); TL = json.load(open(os.path.join(W, "timeline.json")))
v = sf.read(os.path.join(AU, "stem_VO.wav"), dtype="float32")[0].mean(1); mu = sf.read(os.path.join(AU, "stem_MUSIC.wav"), dtype="float32")[0].mean(1)
fx = sf.read(os.path.join(AU, "stem_SFX.wav"), dtype="float32")[0].mean(1); m, _ = sf.read(os.path.join(AU, "master.wav"), dtype="float32")
g = 10 ** (rep["gain_db"] / 20); n = min(len(v), len(m)); f = np.fft.rfftfreq(n, 1 / SR); keep = (f >= 300) & (f <= 4000)
def band(x): return np.fft.irfft(np.fft.rfft(x[:n]) * keep, n)
def r(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
vb, bb = band(v), band(mu + fx); w = int(.4 * SR); rows = []
sil = [(s["start"], s["end"]) for s in rep["silences"]]
open_end = 0.0  # v2: the hook opens on the first frame, no separate opening block
for i in range(0, n - w, w):
    t = i / SR; rows.append((t, r(v[i:i + w]), r(mu[i:i + w]), r(fx[i:i + w]), r(m[i:i + w].mean(1)), r(vb[i:i + w]) - r(bb[i:i + w])))
R = np.array(rows); sp = R[R[:, 1] > -38]; mg = sp[:, 5]
in_sil = lambda t: any(a - .4 <= t <= b for a, b in sil)
empty = [round(x[0], 1) for x in R if x[4] < -55 and not in_sil(x[0]) and open_end <= x[0] < TL["end"]["start"]]
sv = []
for s in rep["silences"]:
    a, b = int((s["start"] + .15) * SR), int((s["end"] - .05) * SR); seg = m[a:b]
    sv.append(dict(scene=s["scene"], kind=s["kind"], start=s["start"], length=round(s["end"] - s["start"], 2),
                   level_dbfs=round(r(seg.mean(1)), 1) if len(seg) else None, voice=bool(np.abs(v[a:b]).max() > 1e-4) if b > a else False))
worst = sp[np.argsort(mg)[:8]]
# windows where speech fills the whole 0.4 s (every 0.1 s slice voiced): excludes onsets, tails and breath gaps
full = np.array([all(r(v[int((x[0] + k * .1) * SR):int((x[0] + (k + 1) * .1) * SR)]) > -45 for k in range(4)) for x in sp]); mf = mg[full]
out = dict(
    master=dict(lufs=rep["lufs"], true_peak_dbtp=rep["true_peak"], sample_peak_dbfs=round(20 * np.log10(np.abs(m).max()), 2),
                clipped_samples=int(np.sum(np.abs(m) >= 0.999))),
    voice_over_music_sfx_speech_band_db=dict(median=round(float(np.median(mg)), 1), p5=round(float(np.percentile(mg, 5)), 1),
                                             windows_under_10db=int(np.sum(mg < 10)), windows_with_voice=int(len(mg)),
                                             full_speech_windows=dict(count=int(full.sum()), median=round(float(np.median(mf)), 1), p5=round(float(np.percentile(mf, 5)), 1), min=round(float(mf.min()), 1), under_10db=int(np.sum(mf < 10)), under_10db_at=[round(float(x[0]), 1) for x in sp[full][mf < 10]]),
                                             worst=[dict(t=round(x[0], 1), margin=round(x[5], 1)) for x in worst]),
    music_rms_dbfs_premaster=dict(under_voice_median=round(float(np.median(sp[:, 2])), 1), in_voice_gaps_median=round(float(np.median(R[R[:, 1] <= -50][:, 2])), 1)),
    empty_windows_outside_designed_silences=empty, designed_silences=sv)
json.dump(out, open(os.path.join(AU, "qc_audio.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float)[:3500])
