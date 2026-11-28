"""
Soundtrack for a project: narration + music + ambience + sound effects,
mixed with ducking and normalised to -14 LUFS.

Music comes from the licensed library by mood (assets/audio/library.json);
when no track fits, a generative pad from synth.py is used (and reported, so
you know to add a real track). SFX/ambience: library first, synth fallback.
"""

from __future__ import annotations

import json

import numpy as np

from src.audio import synth
from src.audio.library import Library, decode
from src.audio.mixer import SR, Clip, Mix, normalize, upsample_2x, write_stereo
from src.audio.wavio import read_wav
from src.studio.project import Project
from src.studio.timeline import segments, total_length

MIN_MUSIC_SEGMENT = 25.0      # seconds — avoid changing music every scene
XFADE = 3.0


def _voice_stem(p: Project, sid: str) -> np.ndarray:
    a, sr = read_wav(p.dir / "audio" / "voice" / sid / "voice_stem.wav")
    if sr == 24000:
        a = upsample_2x(a)
    elif sr != SR:
        a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a).astype(np.float32)
    return np.stack([a, a], 1)


def music_segments(p: Project) -> list[dict]:
    """Group consecutive scenes by mood, merging short runs into the previous one."""
    segs = {s.id: s for s in segments(p)}
    runs: list[dict] = []
    for sc in p.scenes:
        seg = segs[sc.id]
        if runs and runs[-1]["mood"] == sc.mood:
            runs[-1]["end"] = seg.end
        else:
            runs.append({"mood": sc.mood, "start": seg.start, "end": seg.end})
    merged: list[dict] = []
    for r in runs:
        if merged and (r["end"] - r["start"] < MIN_MUSIC_SEGMENT):
            merged[-1]["end"] = r["end"]
        else:
            merged.append(r)
    if len(merged) > 1 and merged[0]["end"] - merged[0]["start"] < MIN_MUSIC_SEGMENT:
        merged[1]["start"] = merged[0]["start"]
        merged.pop(0)
    return merged


def _fit(a: np.ndarray, dur: float) -> np.ndarray:
    n = int(dur * SR)
    if len(a) >= n:
        return a[:n]
    reps = int(np.ceil(n / max(1, len(a))))
    return np.concatenate([a] * reps)[:n]


def _sfx_audio(lib: Library, tag: str, seed: int):
    e = lib.pick("sfx", tag, seed)
    if e:
        return decode(e.path), e
    return synth.sfx(tag, seed), None


def build_soundtrack(p: Project, log=print) -> dict:
    lib = Library.load()
    length = total_length(p)
    mix = Mix(length=length + 0.5)
    segs = {s.id: s for s in segments(p)}
    credits, synth_used, missing = [], [], []

    # narration (+ voiced intro / ending message)
    for sc in p.scenes:
        mix.add("voice", Clip(_voice_stem(p, sc.id), segs[sc.id].start, label=sc.id))
    for kind in ("cold", "intro", "outro"):
        if kind in segs and (p.dir / "audio" / "voice" / kind / "voice_stem.wav").exists():
            mix.add("voice", Clip(_voice_stem(p, kind), segs[kind].start, label=kind))
    if p.render.voice_fx:
        for c in mix.buses["voice"]:
            c.audio = _voice_fx(c.audio)

    # intro: the logo lands with a riser → impact at LOGO_HIT, then a warm bed under the welcome
    LOGO_HIT = 1.6
    if "intro" in segs and p.render.intro_style == "cinematic":
        # the CS Vault signature intro: an original score whose hit is locked to the logo reveal (src/studio/intro.py)
        from src.audio.intro_score import cinematic_intro
        I, I0 = segs["intro"].length, segs["intro"].start
        score, _ = cinematic_intro(dur=I)
        if p.render.intro_voice:     # the hit lands in full, then its tail settles under the channel line
            env = np.ones(len(score), np.float32)
            a0, a1 = int(13.2 * SR), int(13.75 * SR)
            env[a0:a1] = np.linspace(1, 10 ** (-10 / 20), max(1, a1 - a0))
            env[a1:] = 10 ** (-10 / 20)
            score = score * env[:, None]
        hop = int(0.05 * SR)
        m = score.mean(1)[: len(score) // hop * hop].reshape(-1, hop)
        loud = np.sqrt((m ** 2).mean(1))
        level = 20 * np.log10(np.sqrt(np.mean(loud[loud > np.percentile(loud, 50)] ** 2)) + 1e-9)
        mix.add("sfx", Clip(score, I0, -21.0 - level, label="intro:cinematic"))   # sits ~3 dB over narration level
        mix.mutes.append((I0 + 0.05, I0 + I - 2.0))   # story music/ambience out under the intro, back for the hand-off
        synth_used.append("music:cs-vault-intro")
    elif "intro" in segs:
        I, I0 = segs["intro"].length, segs["intro"].start     # the intro may follow a cold open
        mix.add("sfx", Clip(synth.riser(seed=1, dur=LOGO_HIT), I0, -9, fade_in=0.2))
        mix.add("sfx", Clip(synth.impact(seed=2), I0 + LOGO_HIT, -6))
        mix.add("ambience", Clip(synth.ambience("space_hum", I + 1.0), I0, -20, 0.5, 1.5))
        e = lib.pick("music", "intro") or lib.pick("music", "adventure")
        if e:
            bed, gain = _fit(decode(e.path), I + 1.5), -17.0
            credits.append(e.credit)
        else:
            bed, gain = synth.music_pad("adventure", I + 1.5, seed=7), -22.0
            synth_used.append("music:intro")
        mix.add("music", Clip(bed, I0 + LOGO_HIT * 0.5, gain, fade_in=1.5, fade_out=3.0, label="music:intro"))
    if "outro" in segs:                  # "To be continued" lands on a low impact
        mix.add("sfx", Clip(synth.impact(seed=9), segs["outro"].start + 0.4, -7))

    # music
    adaptive = p.render.score in ("adaptive", "horror")
    if adaptive:
        _adaptive_music(p, mix, segs, length, lib, credits, synth_used)
    msegs = music_segments(p) if not adaptive or lib.music else []
    if "outro" in segs and msegs:       # adaptive / horror scores have no mood segments
        msegs[-1]["end"] = segs["outro"].end
    for k, m in enumerate(msegs):
        start = max(0.0, m["start"] - (XFADE / 2 if k else 0))
        end = min(length, m["end"] + (XFADE / 2 if k < len(msegs) - 1 else 0))
        e = lib.pick("music", m["mood"], k)
        if adaptive and not e:
            continue
        if e:
            audio, gain = _fit(decode(e.path), end - start), (-20.0 if adaptive else -16.0)
            credits.append(e.credit)
        else:
            audio, gain = synth.music_pad(m["mood"], end - start, seed=k), -21.0
            synth_used.append(f"music:{m['mood']}")
        mix.add("music", Clip(audio, start, gain, fade_in=XFADE if k else 2.5,
                              fade_out=XFADE if k < len(msegs) - 1 else 4.0, label=f"music:{m['mood']}"))

    # ambience: merge contiguous scenes with the same tag
    runs: list[list] = []
    for sc in p.scenes:
        if not sc.ambience:
            continue
        seg = segs[sc.id]
        if runs and runs[-1][0] == sc.ambience and abs(runs[-1][2] - seg.start) < 0.01:
            runs[-1][2] = seg.end
        else:
            runs.append([sc.ambience, seg.start, seg.end])
    for tag, a, b in runs:
        e = lib.pick("sfx", tag)
        if e:
            audio = _fit(decode(e.path), b - a)
            credits.append(e.credit)
        else:
            audio = synth.ambience(tag, b - a)
            if audio is None:
                missing.append(f"ambience:{tag}")
                continue
            synth_used.append(f"ambience:{tag}")
        if p.render.transition_sfx:          # overlap neighbouring locations → a crossfade, not a jump
            a, audio = max(0.0, a - 0.75), np.concatenate([audio, audio[: int(1.5 * SR)]])
        mix.add("ambience", Clip(audio, a, -24.0, 1.5, 1.5, label=f"amb:{tag}"))

    # sound effects + transition whooshes
    for i, sc in enumerate(p.scenes):
        seg = segs[sc.id]
        for j, fx in enumerate(sc.sfx):
            audio, e = _sfx_audio(lib, fx.tag, seed=i * 10 + j)
            if audio is None:
                missing.append(f"sfx:{fx.tag}")
                continue
            dur = len(audio) / SR
            if fx.when == "middle":
                at = seg.start + seg.length / 2 - min(dur, 1.0) / 2
            elif fx.when == "end":
                at = seg.end - dur if fx.tag in ("riser",) else seg.end - min(dur, 1.2)
            elif fx.when == "start":
                at = seg.start + (0.25 if i == 0 else p.render.transition * 0.5)
            else:
                at = seg.start + fx.at
            fx.at = round(max(seg.start, at) - seg.start, 3)
            mix.add("sfx", Clip(audio, seg.start + fx.at, fx.volume_db, label=fx.tag))
            (credits if e else synth_used).append(e.credit if e else f"sfx:{fx.tag}")
        if sc.transition == "whip" and i > 0:
            mix.add("sfx", Clip(synth.whoosh(seed=i), seg.start - 0.35, -10, label="whip"))

    _story_cues(p, mix, segs, lib, credits, synth_used, missing)
    if p.render.transition_sfx:
        _transition_sounds(p, mix, segs)

    master, stems = mix.render()
    ratio = None
    if adaptive:                         # keep the narration clearly on top (≥ 12 dB over music)
        ratio = _voice_over_bed_db(stems)
        if ratio is not None and ratio < 12.0:
            k = 10 ** ((ratio - 12.0) / 20)
            stems["music"] *= k
            stems["ambience"] *= k
            master = sum(stems.values())
            pk = float(np.max(np.abs(master)))
            if pk > 0.95:
                master *= 0.95 / pk
            log(f"  music lowered {12.0 - ratio:.1f} dB to keep narration clear")
            ratio = _voice_over_bed_db(stems)
    adir = p.dir / "audio"
    for name, st in stems.items():
        write_stereo(adir / "stems" / f"{name}.wav", st)
    write_stereo(adir / "mix_raw.wav", master)
    loud = normalize(adir / "mix_raw.wav", adir / "mix.wav")
    info = {"length": round(length, 2), "music_segments": len(msegs), "credits": sorted(set(credits)),
            "synthesized": sorted(set(synth_used)), "missing": sorted(set(missing)),
            "library_rejected": lib.rejected, **loud,
            "voice_over_music_db": None if ratio is None else round(ratio, 1),
            "silences": len(mix.mutes)}
    (adir / "mix.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    if missing:
        log(f"  ⚠ no sound for: {', '.join(sorted(set(missing)))}")
    if any(s.startswith("music:") for s in synth_used):
        log("  ⚠ using built-in generative music — add licensed tracks to assets/audio/library.json for best results")
    return info


# ── Part 2 sound design helpers ──────────────────────────────────────────────
MOOD_TENSION = {"calm": 2, "hopeful": 2, "emotional": 3, "mysterious": 4, "dark": 5, "tense": 6, "adventure": 6}


def _voice_fx(a: np.ndarray) -> np.ndarray:
    """Clarity for narration: rumble cut, presence lift, gentle compression (FFmpeg)."""
    import subprocess
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as td:
        src, dst = Path(td) / "v.wav", Path(td) / "o.wav"
        write_stereo(src, a)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                        "highpass=f=85,equalizer=f=3200:t=q:w=1.2:g=2.5,equalizer=f=250:t=q:w=1:g=-1.5,"
                        "acompressor=threshold=0.12:ratio=2.5:attack=8:release=140:makeup=1.6",
                        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dst)], check=True)
        out = decode(dst)
    n = len(a)
    return out[:n] if len(out) >= n else np.pad(out, ((0, n - len(out)), (0, 0)))


def tension_curve(p: Project, segs: dict, n: int) -> np.ndarray:
    """0..1 per sample: each scene's tension (or its mood's), smoothed over ~3 s."""
    hop = int(0.05 * SR)
    frames = np.zeros(n // hop + 1, np.float32)
    prev = 0.3
    for sc in p.scenes:
        seg = segs[sc.id]
        v = (sc.tension if sc.tension is not None else MOOD_TENSION.get(sc.mood, 4)) / 10.0
        frames[int(seg.start * SR) // hop: int(seg.end * SR) // hop + 1] = v
        prev = v
    if "outro" in segs:
        o = segs["outro"]
        frames[int(o.start * SR) // hop:] = prev * 0.8
    k = int(3.0 / 0.05)
    frames = np.convolve(np.pad(frames, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]
    return np.interp(np.arange(n) / hop, np.arange(len(frames)), frames).astype(np.float32)


def _adaptive_music(p, mix, segs, length, lib, credits, synth_used) -> dict:
    first = next((s for s in segs.values() if s.kind == "scene"), None)
    if first is None:
        return {}
    start = max(0.0, first.start - 1.0)
    n = int((length - start) * SR)
    curve = tension_curve(p, {k: type(v)(v.id, v.kind, v.start - start, v.length) for k, v in segs.items()}, n)
    horror = p.render.score == "horror"
    score = synth.horror_score(curve, seed=11) if horror else synth.adaptive_score(curve, seed=11)
    mix.add("music", Clip(score, start, -7.0, fade_in=3.0, fade_out=4.0, label="score"))
    synth_used.append("music:adaptive_score")
    if "cold" in segs:                   # the cold open gets its own low, uneasy bed
        c = segs["cold"]
        flat = np.full(int((c.length + 1.0) * SR), 0.42, np.float32)
        bed = synth.horror_score(flat, seed=5) if horror else synth.adaptive_score(flat, seed=5)
        mix.add("music", Clip(bed, 0.6, -11.0, fade_in=1.2, fade_out=1.0, label="score:cold"))
    return {"score_start": start}


def _line_times(p: Project, sid: str):
    from src.studio.narration import scene_manifest
    try:
        return scene_manifest(p, sid)["lines"]
    except Exception:
        return []


def _story_cues(p, mix, segs, lib, credits, synth_used, missing) -> None:
    """Sound effects and silences anchored to specific narration sentences."""
    horror = p.render.score == "horror"
    for i, sc in enumerate(p.scenes):
        if not sc.cues:
            continue
        seg, spans = segs[sc.id], _line_times(p, sc.id)
        for j, cue in enumerate(sc.cues):
            if not spans:
                break
            sp = spans[min(len(spans), max(1, cue.line)) - 1]
            anchor = seg.start + (sp["start"] if cue.at == "start" else sp["end"]) + cue.offset
            if cue.kind == "silence":
                mix.mutes.append((anchor - cue.dur, anchor))
                continue
            tag = _horror_tag(cue.tag) if horror else cue.tag
            if tag is None:
                continue
            audio, e = _sfx_audio(lib, tag, seed=100 + i * 10 + j)
            if audio is None:
                missing.append(f"sfx:{cue.tag}")
                continue
            at = anchor - len(audio) / SR if tag in ("riser", "swell", "horror_build", "reverse_metal") else anchor
            if cue.until_line:                       # cut exactly where a later line begins (e.g. a radio dropping out)
                stop = seg.start + spans[min(len(spans), cue.until_line) - 1]["start"]
                keep = max(0, int((stop - max(0.0, at)) * SR))
                if keep < len(audio):
                    audio = audio[:keep].copy()
                    ramp = min(len(audio), int(0.012 * SR))
                    if ramp:
                        audio[-ramp:] *= np.linspace(1, 0, ramp)[:, None]
            mix.add("sfx", Clip(audio, max(0.0, at), cue.volume_db, label=tag))
            (credits if e else synth_used).append(e.credit if e else f"sfx:{tag}")
    if "cold" in segs:                   # cold open: a lone pulse in the dark, a riser, a drop into the logo
        c, spans = segs["cold"], _line_times(p, "cold")
        if horror:                       # the signal motif, alone in the dark, then dread builds
            mix.add("sfx", Clip(stereo_tail(synth.signal_pulses(3)), c.start + 0.5, -11, label="cold:motif"))
            if spans:
                r = synth.horror_build(seed=4, dur=3.2)
                mix.add("sfx", Clip(r, c.start + spans[-1]["end"] - len(r) / SR + 0.4, -14, label="cold:build"))
            mix.add("sfx", Clip(synth.deep_drop(), c.end - 0.3, -10, label="cold:drop"))
        else:
            mix.add("sfx", Clip(synth.count_tone(10), c.start + 0.7, -9, label="cold:pulse"))
            if spans:
                r = synth.riser(seed=4, dur=2.4)
                mix.add("sfx", Clip(r, c.start + spans[-1]["end"] - len(r) / SR + 0.3, -15, label="cold:riser"))
            mix.add("sfx", Clip(synth.sub_drop(), c.end - 0.25, -10, label="cold:drop"))


def _transition_sounds(p, mix, segs) -> None:
    order = sorted(segs.values(), key=lambda s: s.start)
    scenes = {s.id: s for s in p.scenes}
    for a, b in zip(order, order[1:]):
        if a.kind == "cold" or b.kind == "intro":
            continue                     # those boundaries have their own designed hits
        if a.kind == "intro" and p.render.intro_style == "cinematic":
            continue                     # the intro score breathes into the story on its own
        if b.kind == "outro" or a.kind == "intro":
            kind = "fade_black"
        else:
            kind = scenes[b.id].transition
        B = b.start
        if p.render.score == "horror":   # no whooshes: metal, thumps and drops
            if kind in ("dissolve", "light"):
                rm = synth.reverse_metal(seed=int(B))
                mix.add("sfx", Clip(rm, B - len(rm) / SR + 0.1, -22 if kind == "dissolve" else -17, label="tr:metal"))
            elif kind == "cut":
                mix.add("sfx", Clip(synth.dark_thump(seed=int(B)), B - 0.02, -14, label="tr:cut"))
            elif kind == "fade_black":
                mix.add("sfx", Clip(synth.deep_drop(seed=int(B)), B - 0.3, -14, label="tr:fade"))
            continue
        if kind == "dissolve":
            mix.add("sfx", Clip(synth.soft_whoosh(seed=int(B)), B - 0.6, -24, label="tr:dissolve"))
        elif kind == "cut":
            mix.add("sfx", Clip(synth.thump(seed=int(B)), B - 0.02, -15, label="tr:cut"))
        elif kind == "fade_black":
            mix.add("sfx", Clip(synth.sub_drop(seed=int(B)), B - 0.3, -15, label="tr:fade"))
        elif kind == "light":
            sw = synth.swell(seed=int(B))
            mix.add("sfx", Clip(sw, B - len(sw) / SR, -17, label="tr:light"))


def _voice_over_bed_db(stems: dict):
    v, bed = stems["voice"].mean(1), (stems["music"] + stems["ambience"]).mean(1)
    hop = int(0.05 * SR)
    m = len(v) // hop * hop
    vr = np.sqrt((v[:m].reshape(-1, hop) ** 2).mean(1))
    br = np.sqrt((bed[:m].reshape(-1, hop) ** 2).mean(1))
    talk = vr > 0.02
    if talk.sum() < 10:
        return None
    return float(20 * np.log10(vr[talk].mean() / (br[talk].mean() + 1e-9)))


HORROR_TAGS = {"riser": "horror_build", "impact": "deep_drop", "sub_drop": "dark_thump", "swell": "reverse_metal",
               "whoosh": None, "soft_whoosh": None}


def _horror_tag(tag: str):
    """Swap bright/whooshy effects for the horror palette; dark metallic countdown tones."""
    if tag and tag.startswith("count_"):
        return "dark_" + tag
    return HORROR_TAGS.get(tag, tag)


def stereo_tail(x: np.ndarray) -> np.ndarray:
    """Give a stereo effect a long echo tail (used for the distant signal motif)."""
    m = synth._tail(x[:, 0], decay=2.2, mix=0.6)
    return synth.stereo(m.astype(np.float32), 0.8)
