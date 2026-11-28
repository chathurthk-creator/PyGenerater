"""
Cinematic renderer (16:9). CPU-only: Pillow + NumPy for motion, FFmpeg for
encoding, transitions, subtitles and muxing.

1. Each segment (intro, every scene, outro) becomes a short clip:
   still image → slow eased camera move (zoom / pan / drift, sub-pixel smooth)
   → light grade → vignette → film grain → x264.  Clips are cached by a
   fingerprint, so changing one scene re-renders only that clip.
2. One FFmpeg pass joins the clips with transitions (xfade), burns the styled
   subtitles, fades the ending, and muxes the normalised mix.

Timing: every clip is rendered `d_out` seconds longer than its segment, where
d_out is its outgoing transition. xfade offsets then land exactly on the
segment boundaries of the shared timeline, so picture and sound stay in sync.
"""

from __future__ import annotations

import math
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from src.studio.project import Project, fingerprint
from src.studio.timeline import Segment, segments, total_length

XFADE = {"dissolve": "fade", "fade_black": "fadeblack", "cut": "fade", "whip": "smoothleft", "light": "fadewhite"}


def _ease(u: float) -> float:
    return 0.5 - 0.5 * math.cos(math.pi * min(1.0, max(0.0, u)))


# ── image prep ───────────────────────────────────────────────────────────────
def _cover(img: Image.Image, w: int, h: int) -> Image.Image:
    s = max(w / img.width, h / img.height)
    img = img.resize((max(w, round(img.width * s)), max(h, round(img.height * s))), Image.LANCZOS)
    l, t = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((l, t, l + w, t + h))


def _grade(img: Image.Image) -> Image.Image:
    img = ImageEnhance.Contrast(img).enhance(1.06)
    img = ImageEnhance.Color(img).enhance(0.94)
    arr = np.asarray(img).astype(np.float32)
    lum = arr.mean(2, keepdims=True) / 255.0
    # gentle split-tone: cool shadows, warm highlights
    arr += (1 - lum) * np.array([-4, 2, 8]) + lum * np.array([6, 2, -5])
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


class _Look:
    """Per-render constants: vignette mask + grain frames (computed once)."""

    def __init__(self, w: int, h: int, vignette: float, grain: float, letterbox: bool):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
        self.vig = (256 * (1 - vignette * np.clip(r, 0, 1) ** 2.2)).astype(np.uint16)[..., None]
        rng = np.random.default_rng(7)
        amp = 255 * grain
        self.grain = [(rng.standard_normal((h // 2, w // 2)) * amp).astype(np.int16).repeat(2, 0).repeat(2, 1)[..., None]
                      for _ in range(6)] if grain > 0 else []
        self.bars = int(h * 0.06) if letterbox else 0

    def apply(self, frame: np.ndarray, i: int) -> np.ndarray:
        out = (frame.astype(np.uint16) * self.vig >> 8).astype(np.uint8)
        if self.grain:
            f = out.astype(np.int16) + self.grain[i % len(self.grain)][: out.shape[0], : out.shape[1]]
            out = np.clip(f, 0, 255).astype(np.uint8)
        if self.bars:
            out[: self.bars] = 0
            out[-self.bars:] = 0
        return out


# ── per-segment clip writers ─────────────────────────────────────────────────
def _encoder(out: Path, w: int, h: int, fps: int) -> subprocess.Popen:
    return subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
         "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
         "-threads", "2", str(out)], stdin=subprocess.PIPE)


PACE = {"slow": 0.6, "normal": 1.0, "reveal": 1.6}


def _motion_clip(img_path: Path, out: Path, dur: float, motion: str, z: float, p: Project, look: _Look,
                 pace: str = "normal", layers: list | None = None, seed: int = 0) -> None:
    from src.studio.overlays import apply as overlay
    W, H, fps = p.render.width, p.render.height, p.render.fps
    if motion.startswith("pan"):
        z = max(z, 0.12)
    z *= PACE.get(pace, 1.0)
    BW, BH = round(W * (1 + z)), round(H * (1 + z))
    big = _grade(_cover(Image.open(img_path).convert("RGB"), BW, BH))
    n = max(1, round(dur * fps))
    enc = _encoder(out, W, H, fps)
    for i in range(n):
        x = i / max(1, n - 1)
        # reveal = decisive move that settles; others = gentle ease in/out
        u = 1 - (1 - x) ** 3 if pace == "reveal" else _ease(x)
        if motion == "zoom_in":
            s = (1 + z) - z * u
            ox, oy = (BW - W * s) / 2, (BH - H * s) / 2
        elif motion == "zoom_out":
            s = 1 + z * u
            ox, oy = (BW - W * s) / 2, (BH - H * s) / 2
        elif motion in ("pan_left", "pan_right", "pan_up", "pan_down"):
            s = 1 + z * 0.3
            sx, sy = BW - W * s, BH - H * s
            k = u if motion in ("pan_right", "pan_down") else 1 - u
            ox = sx * k if motion in ("pan_left", "pan_right") else sx / 2
            oy = sy * k if motion in ("pan_up", "pan_down") else sy / 2
        else:  # drift: slow push-in with a sideways glide
            s = (1 + z * 0.7) - z * 0.45 * u
            ox, oy = (BW - W * s) * (0.3 + 0.4 * u), (BH - H * s) * 0.5
        fr = big.transform((W, H), Image.AFFINE, (s, 0, ox, 0, s, oy), resample=Image.BILINEAR)
        frame = overlay(np.asarray(fr), layers or [], i, n, fps, seed)
        enc.stdin.write(look.apply(frame, i).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed encoding {out.name}")


def _title_clip(out: Path, dur: float, p: Project, look: _Look, kind: str) -> None:
    """Intro = cinematic CS VAULT logo reveal (lands at 1.6 s with the sound hit), tagline,
    then the episode title. Outro = "To be continued" card. Timings are in seconds."""
    from src.studio.overlays import apply as overlay
    W, H, fps = p.render.width, p.render.height, p.render.fps
    title = p.script.title if p.script else p.slug
    t = np.linspace(0, 1, H)[:, None, None]
    base = (np.array([5, 8, 14]) * (1 - t) + np.array([12, 18, 30]) * t) * np.ones((1, W, 1))
    base = base.astype(np.float32)

    def text_layer(txt, size, y, color, spacing=0, weight="semibold"):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        if spacing and not _is_indic(txt):      # letter-spacing would break Kannada conjuncts
            txt = (" " * spacing).join(txt)
        d.text((W // 2, y), txt, font=_studio_font(size, weight, txt), fill=color, anchor="mm")
        return lay

    D = dur
    from src.audio.settings import BASE_DIR
    logo_path = BASE_DIR / p.render.logo_image if p.render.logo_image else None
    logo = logo_blur = None
    if logo_path and logo_path.exists():
        z = 1.08
        logo = _cover(Image.open(logo_path).convert("RGB"), round(W * z), round(H * z))
        logo_blur = logo.filter(ImageFilter.GaussianBlur(28 * W / 1920))
    if kind == "intro" and logo is not None:
        layers = [
            (text_layer(p.render.tagline, round(H * 0.022), round(H * 0.43),
                        (170, 188, 206, 255), 0, "medium"), D - 5.0, D - 4.2, D + 1, D + 2),
            (text_layer(title, round(H * 0.07), round(H * 0.52), (240, 236, 228, 255), 0, "light"),
             D - 4.6, D - 3.4, D + 1, D + 2),
        ]
        fx = ["bokeh"]
    elif kind == "intro":
        logo = text_layer("CS VAULT", round(H * 0.12), round(H * 0.46), (238, 232, 222, 255), 1)
        layers = [  # (layer, fade-in start, fade-in end, fade-out start, fade-out end)
            (logo.filter(ImageFilter.GaussianBlur(18)), 1.2, 1.6, 1.7, 3.2),          # bloom flash
            (logo, 1.1, 1.8, D - 6.2, D - 5.4),
            (text_layer("MYSTERIES  ·  SECRETS  ·  STORIES BEYOND THE IMAGINABLE", round(H * 0.022),
                        round(H * 0.57), (170, 188, 206, 255), 0, "medium"), 2.6, 3.8, D - 6.2, D - 5.4),
            (text_layer(p.render.tagline, round(H * 0.022), round(H * 0.43),
                        (170, 188, 206, 255), 0, "medium"), D - 5.0, D - 4.2, D + 1, D + 2),
            (text_layer(title, round(H * 0.07), round(H * 0.52), (240, 236, 228, 255), 0, "light"),
             D - 4.6, D - 3.4, D + 1, D + 2),
        ]
        fx = ["bokeh"]
    else:
        layers = [
            (text_layer(p.render.outro_kicker, round(H * 0.085), round(H * 0.44), (238, 232, 222, 255), 0, "light")
             .filter(ImageFilter.GaussianBlur(14)), 0.3, 0.6, 0.7, 2.0),
            (text_layer(p.render.outro_kicker, round(H * 0.085), round(H * 0.44), (238, 232, 222, 255), 0, "light"),
             0.4, 1.4, D - 1.0, D),
            (text_layer(p.render.outro_line, round(H * 0.026), round(H * 0.53), (230, 200, 140, 255), 0, "semibold"),
             1.8, 2.8, D - 1.0, D),
            (text_layer(p.render.subscribe_line, round(H * 0.02), round(H * 0.62), (200, 208, 220, 255), 2, "medium"),
             D * 0.55, D * 0.55 + 1.0, D - 1.0, D),
            (text_layer(p.render.fiction_notice, round(H * 0.017),
                        round(H * 0.67), (130, 145, 165, 255), 0, "medium"), D * 0.6, D * 0.6 + 1.0, D - 1.0, D),
        ]
        fx = ["bokeh"]
    n = max(1, round(dur * fps))
    enc = _encoder(out, W, H, fps)
    xs = np.arange(W, dtype=np.float32)
    for i in range(n):
        ts = i / fps
        frame = base.copy()
        if logo is not None:
            if kind == "intro":
                # logo rises out of black, blooms on the impact (1.6 s), slowly pushes in, then gives way to the title
                rise = _ease(min(1.0, max(0.0, (ts - 0.5) / 1.2)))
                out_k = 1.0 - min(1.0, max(0.0, (ts - (D - 6.2)) / 1.0))
                k = rise * out_k
                if k > 0.003:
                    s = 1.08 - 0.06 * min(1.0, ts / max(1.0, D - 5.2))
                    BW, BH = logo.size
                    ox, oy = (BW - W * s) / 2, (BH - H * s) / 2
                    lf = np.asarray(logo.transform((W, H), Image.AFFINE, (s, 0, ox, 0, s, oy), resample=Image.BILINEAR),
                                    np.float32)
                    flash = math.exp(-((ts - 1.65) / 0.3) ** 2)
                    if flash > 0.02:
                        bf = np.asarray(logo_blur.transform((W, H), Image.AFFINE, (s, 0, ox, 0, s, oy),
                                                            resample=Image.BILINEAR), np.float32)
                        lf = lf + bf * 0.9 * flash
                    frame = frame * (1 - k) + lf * k
            else:
                frame = frame * 0.55 + np.asarray(logo_blur.resize((W, H)), np.float32) * 0.28
        # a soft light that sweeps in toward the logo, then drifts
        cx = W * (0.5 + 0.9 * (1 - min(1.0, ts / 1.6)) ** 2) if kind == "intro" else W * (0.2 + 0.6 * ts / D)
        frame += np.exp(-((xs - cx) / (W * 0.22)) ** 2)[None, :, None] * np.array([16, 22, 34])
        frame = overlay(np.clip(frame, 0, 255).astype(np.uint8), fx, i, n, fps, 3)
        img = Image.fromarray(frame).convert("RGBA")
        for lay, a0, a1, b0, b1 in layers:
            alpha = min(1.0, max(0.0, (ts - a0) / max(1e-3, a1 - a0))) * \
                (1.0 - min(1.0, max(0.0, (ts - b0) / max(1e-3, b1 - b0))))
            if alpha > 0.01:
                l2 = lay.copy()
                l2.putalpha(lay.getchannel("A").point(lambda v, k=alpha: int(v * k)))
                img = Image.alpha_composite(img, l2)
        enc.stdin.write(look.apply(np.asarray(img.convert("RGB")), i).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed encoding {out.name}")


# ── orchestration ────────────────────────────────────────────────────────────
def _plan(p: Project) -> list[dict]:
    segs = segments(p)
    scenes = {s.id: s for s in p.scenes}
    fps = p.render.fps
    plan = []
    for k, seg in enumerate(segs):
        nxt = segs[k + 1] if k + 1 < len(segs) else None
        if nxt is None:
            trans, d_out = None, 0.0
        elif seg.kind in ("intro", "cold") or nxt.kind in ("intro", "outro"):
            trans, d_out = "fade_black", p.render.transition
        else:
            trans = scenes[nxt.id].transition
            d_out = 2 / fps if trans == "cut" else p.render.transition
        sc = scenes.get(seg.id)
        if seg.kind == "cold":                  # cold open: the chosen scene's image, a slow reveal
            sc = scenes.get(p.render.cold_open_image) or (p.scenes[0] if p.scenes else None)
            sc = sc.model_copy(update={"motion": "zoom_in", "motion_strength": 0.14, "pace": "slow",
                                       "overlays": ["interference", "flicker"]}) if sc else None
        item = {"seg": seg, "trans": trans, "d_out": d_out, "dur": seg.length + d_out}
        if sc:
            item.update(image=p.dir / sc.image.path, motion=sc.motion, z=sc.motion_strength,
                        pace=sc.pace, layers=list(sc.overlays), seed=sc.index,
                        key=[sc.image.sha, sc.motion, sc.motion_strength, sc.pace, sc.overlays])
        elif seg.kind == "intro" and p.render.intro_style == "cinematic":
            item.update(key=["cinematic-intro-v1", p.render.logo_image, p.render.tagline])
        else:
            item.update(key=[p.script.title if p.script else "", seg.kind, p.render.outro_kicker,
                             p.render.outro_line, p.render.subscribe_line, p.render.fiction_notice,
                             "cards-v4", p.render.logo_image])
        r = p.render
        item["fp"] = fingerprint([item["key"], round(item["dur"], 3), r.width, r.height, r.fps,
                                  r.vignette, r.letterbox, seg.kind])
        item["clip"] = p.dir / "render" / "clips" / f"{seg.id}_{item['fp']}.mp4"
        plan.append(item)
    return plan


def _fonts_dir():
    from src.audio.settings import BASE_DIR
    d = BASE_DIR / "assets" / "fonts" / "studio"
    return d if d.exists() else None


def _is_indic(text: str) -> bool:
    return any("\u0c80" <= c <= "\u0cff" for c in text or "")


def _studio_font(size: int, weight: str = "medium", text: str = ""):
    from PIL import ImageFont
    from src.utils import get_font
    d = _fonts_dir()
    name = {"light": "InterDisplay-Light.otf", "semibold": "InterDisplay-SemiBold.otf"}.get(weight, "Inter-Medium.otf")
    if _is_indic(text):                  # Kannada: Noto Sans Kannada (OFL), shaped by raqm
        name = {"light": "NotoSansKannada-Regular.ttf", "semibold": "NotoSansKannada-SemiBold.ttf"}.get(
            weight, "NotoSansKannada-Medium.ttf")
    try:
        return ImageFont.truetype(str(d / name), size) if d else get_font(size, bold=weight != "light")
    except Exception:
        return get_font(size, bold=weight != "light")


def render_video(p: Project, log=print, workers: int | None = None) -> dict:
    r = p.render
    plan = _plan(p)
    clips_dir = p.dir / "render" / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    keep = {it["clip"].name for it in plan}
    for f in clips_dir.glob("*.mp4"):
        if f.name not in keep:
            f.unlink()
    todo = [it for it in plan if not it["clip"].exists()]
    look = _Look(r.width, r.height, r.vignette, 0.0, r.letterbox)
    t0 = time.time()

    def work(it):
        tmp = it["clip"].with_suffix(".part.mp4")
        if it["seg"].kind == "intro" and p.render.intro_style == "cinematic":
            from src.audio.intro_score import cinematic_intro
            from src.studio.intro import render_cinematic_intro
            _, ev = cinematic_intro(dur=it["seg"].length)
            render_cinematic_intro(tmp, None, ev, W=r.width, H=r.height, fps=r.fps, dur=it["dur"],
                                   logo=p.render.logo_image or "assets/branding/cs_vault_logo.webp")
        elif "image" in it:
            _motion_clip(it["image"], tmp, it["dur"], it["motion"], it["z"], p, look,
                         it.get("pace", "normal"), it.get("layers"), it.get("seed", 0))
        else:
            _title_clip(tmp, it["dur"], p, look, it["seg"].kind)
        tmp.replace(it["clip"])
        return it["seg"].id

    workers = workers or max(1, min(4, (os.cpu_count() or 2) - 1))
    log(f"  clips: {len(todo)} to render, {len(plan) - len(todo)} cached ({workers} workers)")
    with ThreadPoolExecutor(workers) as ex:
        for sid in ex.map(work, todo):
            log(f"    ✓ {sid}")
    t_clips = time.time() - t0

    # join: xfade chain + subtitles + final fade + audio
    final = p.dir / "render" / "final.mp4"
    total = total_length(p)
    inputs, fc, prev, acc = [], [], "[0:v]", 0.0
    for k, it in enumerate(plan):
        inputs += ["-i", str(it["clip"].relative_to(p.dir / "render"))]
    for k in range(len(plan) - 1):
        acc += plan[k]["seg"].length
        d = plan[k]["d_out"]
        lab = f"[x{k}]"
        fc.append(f"{prev}[{k + 1}:v]xfade=transition={XFADE[plan[k]['trans']]}:duration={d:.3f}:offset={acc:.3f}{lab}")
        prev = lab
    tail = f"fade=t=out:st={max(0, total - 1.2):.3f}:d=1.2,format=yuv420p"
    if r.grain > 0:   # light temporal film grain on luma only, added once
        tail = f"noise=c0s={max(1, round(r.grain * 100))}:c0f=t," + tail
    if r.fade_in > 0:
        tail = f"fade=t=in:st=0:d={r.fade_in:.2f}," + tail
    if r.burn_subtitles and (p.dir / "render" / "subtitles.ass").exists():
        fonts = _fonts_dir()
        fd = ""
        if fonts:
            try:
                fd = ":fontsdir=" + os.path.relpath(fonts, p.dir / "render").replace("\\", "/")
            except ValueError:            # different drive on Windows
                fd = ""
        tail = f"ass=subtitles.ass{fd}," + tail
    emblem_in = []
    from src.audio.settings import BASE_DIR
    em = BASE_DIR / r.emblem_image if r.emblem_image else None
    segs_all = segments(p)
    scene_segs = [s for s in segs_all if s.kind == "scene"]
    if em and em.exists() and scene_segs:
        a = scene_segs[0].start + 2.0
        b = scene_segs[-1].end
        eh = round(r.height * 0.075)
        emblem_in = ["-loop", "1", "-framerate", str(r.fps), "-t", f"{total:.3f}", "-i", str(em.resolve())]
        k = len(plan) + 1                       # after the clips and the audio input
        fc.append(f"[{k}:v]scale=-1:{eh},format=rgba,colorchannelmixer=aa=0.62,"
                  f"fade=t=in:st={a:.2f}:d=1.5:alpha=1,fade=t=out:st={b - 1.2:.2f}:d=1.2:alpha=1[em]")
        fc.append(f"{prev}[em]overlay=x=W-w-{round(r.width * 0.022)}:y={round(r.height * 0.035)}:shortest=1[vb]")
        prev = "[vb]"
    fc.append(f"{prev}{tail}[vout]")
    audio = p.dir / "audio" / "mix.wav"
    cmd = (["ffmpeg", "-v", "error", "-y"] + inputs + ["-i", str(audio.resolve())] + emblem_in + [
           "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", f"{len(plan)}:a",
           "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", r.preset, "-crf", "19", "-maxrate", "12M",
           "-bufsize", "24M", "-r", str(r.fps),
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "final.part.mp4"])
    t1 = time.time()
    res = subprocess.run(cmd, cwd=p.dir / "render", capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError("ffmpeg join failed: " + res.stderr[-1500:])
    (p.dir / "render" / "final.part.mp4").replace(final)
    placeholders = sum(1 for s in p.scenes if s.image.source == "placeholder")
    return {"file": f"projects/{p.slug}/render/final.mp4", "seconds_long": round(total, 1),
            "clips_rendered": len(todo), "clips_cached": len(plan) - len(todo),
            "clip_time": round(t_clips, 1), "join_time": round(time.time() - t1, 1),
            "placeholders": placeholders, "preview_only": placeholders > 0}
