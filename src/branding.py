"""
CS Vault channel branding: 1080p logo intro, end screen, watermark.

The logo itself is NOT redrawn — every logo pixel comes from the original intro
(`assets/brand/cs_vault_intro_original.mp4`, 910×512). We:

  * keep only the logo-reveal part of the original (the long blue lead-in is cut),
  * upscale it to 1920×1080 (Real-ESRGAN ×4 when available, else Lanczos+sharpen),
  * open with a blue energy-streak → flash → radial reveal so the animation starts
    on frame 0, add a slow push-in and a gold shine across the lettering,
  * close with a blue light sweep into black (the documentary fades up from black),
  * score it with a synthesised riser / impact / shimmer and the welcome voiceover.
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from src.config import config
from src.utils import get_logger

log = get_logger("branding")

W, H = 1920, 1080
FPS = 30
BRAND_DIR = config.BASE_DIR / "assets" / "brand"
ORIGINAL_INTRO = BRAND_DIR / "cs_vault_intro_original.mp4"
LOGO_STILL = BRAND_DIR / "cs_vault_logo_1080p.png"         # cached upscaled still
LOGO_CUTOUT = BRAND_DIR / "cs_vault_logo_cutout.png"       # feathered RGBA logo

# Original-intro segment that contains the finished logo animation (seconds).
SEG_START, SEG_END = 13.3, 19.6

GOLD = (226, 182, 112)
BLUE = (70, 160, 255)
NAVY = (4, 10, 24)

INTRO_VO = "Welcome to C.S. Vault, where we explore psychology, knowledge, and the science behind everyday life."
OUTRO_VO = ("If you enjoyed this video, subscribe to C.S. Vault for more fascinating insights "
            "into psychology and human behaviour.")


ESRGAN_URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth"


# ── upscaling ────────────────────────────────────────────────────────────────
class Upscaler:
    """Real-ESRGAN ×4 via spandrel/torch if installed, else Lanczos + unsharp."""

    def __init__(self, weights: Path | None = None):
        self.model = None
        weights = weights or Path(config.BASE_DIR / "assets" / "models" / "realesr-general-x4v3.pth")
        try:
            import torch
            from spandrel import ModelLoader
            if not weights.exists():
                import requests
                weights.parent.mkdir(parents=True, exist_ok=True)
                r = requests.get(ESRGAN_URL, timeout=120)
                r.raise_for_status()
                weights.write_bytes(r.content)
            if weights.exists():
                self.model = ModelLoader().load_from_file(str(weights)).eval()
                self.torch = torch
                torch.set_num_threads(max(1, __import__("os").cpu_count() or 1))
                log.info("Upscaler: Real-ESRGAN x4 (%s)", weights.name)
        except Exception as exc:          # torch/spandrel missing → fallback
            log.info("Upscaler: Lanczos fallback (%s)", exc.__class__.__name__)

    def __call__(self, img: Image.Image, size: tuple[int, int] = (W, H)) -> Image.Image:
        if self.model is not None:
            t = self.torch
            x = t.from_numpy(np.asarray(img.convert("RGB"), np.float32) / 255.0).permute(2, 0, 1)[None]
            with t.inference_mode(), t.autocast("cpu", dtype=t.bfloat16):
                y = self.model(x)
            arr = (y[0].float().clamp(0, 1).permute(1, 2, 0).numpy() * 255).astype(np.uint8)
            return Image.fromarray(arr).resize(size, Image.LANCZOS)
        out = img.convert("RGB").resize(size, Image.LANCZOS)
        return out.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))


def _read_frames(path: Path, start: float, end: float, fps: int = FPS) -> list[Image.Image]:
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height", "-of", "csv=p=0", str(path)],
                           capture_output=True, text=True, check=True)
    w, h = map(int, probe.stdout.strip().split(","))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start}", "-to", f"{end}", "-i", str(path),
                          "-vf", f"fps={fps}", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (w * h * 3)
    a = np.frombuffer(raw, np.uint8)[: n * w * h * 3].reshape(n, h, w, 3)
    return [Image.fromarray(f) for f in a]


def logo_segment(up: Upscaler, cache_dir: Path) -> list[np.ndarray]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    frames = _read_frames(ORIGINAL_INTRO, SEG_START, SEG_END)
    out = []
    for i, f in enumerate(frames):
        p = cache_dir / f"logo_{i:04d}.png"
        if not p.exists():
            up(f).save(p)
            if i % 30 == 0:
                log.info("upscaled logo frame %d/%d", i, len(frames))
        out.append(np.asarray(Image.open(p).convert("RGB"), np.float32))
    if not LOGO_STILL.exists():
        Image.fromarray(out[len(out) * 2 // 3].astype(np.uint8)).save(LOGO_STILL)
    return out


def logo_cutout() -> Image.Image:
    """The shield + wings + lettering from the original, with feathered edges, so it
    can sit on the end screen and as a watermark without redrawing anything."""
    if LOGO_CUTOUT.exists():
        return Image.open(LOGO_CUTOUT)
    still = Image.open(LOGO_STILL).convert("RGB")
    # logo occupies roughly x 17%–83%, y 0–80% of the original frame
    box = (int(W * 0.17), 0, int(W * 0.83), int(H * 0.80))
    crop = still.crop(box)
    cw, ch = crop.size
    arr = np.asarray(crop, np.float32)
    lum = arr.max(axis=2)                                   # bright logo vs dark sky
    key = np.clip((lum - 40) / 90, 0, 1)
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    ell = np.clip(1.25 - np.sqrt(((xx - cw / 2) / (cw / 2)) ** 2 + ((yy - ch * 0.5) / (ch * 0.55)) ** 2), 0, 1)
    alpha = np.clip(key * 1.2, 0, 1) * np.clip(ell * 2.2, 0, 1)
    alpha_img = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    rgba = crop.convert("RGBA")
    rgba.putalpha(alpha_img)
    rgba.save(LOGO_CUTOUT)
    return rgba


# ── intro effects ────────────────────────────────────────────────────────────
def _ease(p: float) -> float:
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)
_R = np.sqrt(((_XX - W / 2) / (W / 2)) ** 2 + ((_YY - H * 0.42) / (H / 2)) ** 2)


def _energy_frame(t: float) -> np.ndarray:
    """0–1.1 s: navy void, two blue light streaks racing to centre, rising core glow."""
    base = np.empty((H, W, 3), np.float32)
    base[:] = NAVY
    glow_amt = _ease(t / 1.1)
    core = np.exp(-(_R / (0.10 + 0.35 * glow_amt)) ** 2)[..., None] * glow_amt
    base += core * np.array([40, 120, 255], np.float32) * 1.4
    p = _ease(t / 0.95)
    y = H * 0.42
    for side in (-1, 1):
        head = W / 2 + side * (W / 2) * (1 - p)
        tail = head + side * 520 * (1 - 0.5 * p)
        x0, x1 = sorted((head, tail))
        mask = ((_XX >= x0) & (_XX <= x1)).astype(np.float32)
        fall = 1 - np.abs(_XX - head) / max(abs(tail - head), 1)
        streak = mask * np.clip(fall, 0, 1) * np.exp(-((_YY - y) / 5.0) ** 2)
        halo = mask * np.clip(fall, 0, 1) * np.exp(-((_YY - y) / 40.0) ** 2) * 0.35
        base += (streak[..., None] * np.array([210, 235, 255]) + halo[..., None] * np.array([40, 130, 255]))
    return base


def _shine(frame: np.ndarray, t: float, t0: float, dur: float = 1.1) -> np.ndarray:
    """Diagonal gold glint across the lettering."""
    p = (t - t0) / dur
    if not 0 <= p <= 1:
        return frame
    x = -300 + (W + 600) * _ease(p)
    band = np.exp(-(((_XX - x) + (_YY - H * 0.62) * 0.5) / 70) ** 2)
    band *= ((_YY > H * 0.55) & (_YY < H * 0.80)).astype(np.float32)
    bright = (frame.max(axis=2) > 140).astype(np.float32)          # only on the gold
    return frame + (band * bright)[..., None] * np.array([90, 70, 30], np.float32) * math.sin(math.pi * p)


def _zoom(frame: np.ndarray, z: float) -> np.ndarray:
    if abs(z - 1) < 1e-4:
        return frame
    img = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
    cw, ch = W / z, H / z
    x0, y0 = (W - cw) / 2, (H - ch) * 0.45
    return np.asarray(img.transform((W, H), Image.AFFINE, (cw / W, 0, x0, 0, ch / H, y0),
                                    resample=Image.BICUBIC), np.float32)


# ── audio ────────────────────────────────────────────────────────────────────
def _sfx(duration: float, sr: int, hits: list[float], riser_end: float, out_start: float) -> np.ndarray:
    n = int(duration * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(3)
    out = np.zeros(n, np.float32)
    # riser: band-limited noise sweeping up into the reveal
    noise = rng.normal(0, 1, n).astype(np.float32)
    env = np.clip(t / riser_end, 0, 1) ** 2 * (t < riser_end + 0.05)
    from numpy.fft import irfft, rfft
    spec = rfft(noise * env)
    freqs = np.fft.rfftfreq(n, 1 / sr)
    spec *= np.exp(-((freqs - 2500) / 2500) ** 2) + 0.2 * np.exp(-((freqs - 600) / 400) ** 2)
    out += irfft(spec, n).astype(np.float32) * 0.9
    out += (np.sin(2 * np.pi * (200 + 900 * (t / riser_end) ** 2) * t) * env * 0.08).astype(np.float32)
    for h in hits:                                   # sub impact + air burst + shimmer
        m = t >= h
        tt = (t - h) * m
        out += (np.sin(2 * np.pi * (48 + 30 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 2.2) * m * 0.9).astype(np.float32)
        out += (rng.normal(0, 1, n) * np.exp(-tt * 14) * m * 0.25).astype(np.float32)
        for f in (1318.5, 1760, 2637, 3520):
            out += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.4) * m * 0.035).astype(np.float32)
    # warm pad under the voice
    pad = sum(np.sin(2 * np.pi * f * t) for f in (110, 164.81, 220, 277.18)).astype(np.float32)
    pad_env = np.clip(np.minimum((t - hits[0]) / 1.2, (duration - t) / 1.0), 0, 1)
    out += pad * pad_env * 0.05
    # whoosh out
    m = t >= out_start
    tt = (t - out_start) * m
    wo = rng.normal(0, 1, n).astype(np.float32) * np.sin(np.pi * np.clip(tt / 0.9, 0, 1)) * m
    spec = rfft(wo)
    spec *= np.exp(-((freqs - 1200) / 1500) ** 2)
    out += irfft(spec, n).astype(np.float32) * 0.6
    return out


# Timings of the long (documentary) intro. The documentary mixer scores it as one piece with the
# film, so it imports these to place the reveal impact, the welcome line and the music build.
INTRO_LONG = {"duration": 15.0, "reveal": 2.6, "vo_at": 3.8, "seg_rate": 0.8, "shine2": 11.2, "out": 13.9}


def intro_timing(duration: float) -> dict:
    if duration >= 12:
        return dict(INTRO_LONG, duration=duration, out=duration - 1.1)
    return {"duration": duration, "reveal": 1.05, "vo_at": 0.75, "seg_rate": 1.0, "shine2": None,
            "out": duration - 0.85}


def build_intro(out_path: Path, narrator, work_dir: Path, duration: float = 8.0) -> Path:
    """Logo intro. 8 s: the original short sting. 15 s (documentary): a slower energy build,
    the reveal at 2.6 s, the original logo animation at 0.8× speed, then a held logo with a
    slow push-in and a second glint, and a light sweep into the film — no empty frames."""
    up = Upscaler()
    seg = logo_segment(up, work_dir / "logo_frames")
    sr = narrator.sr
    vo = narrator.synth(INTRO_VO)
    tm = intro_timing(duration)
    vo_start, reveal_at, out_t = tm["vo_at"], tm["reveal"], tm["out"]
    seg_t0 = reveal_at - 0.05
    build = reveal_at / 1.05                       # stretch of the energy build-up

    n = int(duration * sr)
    audio = _sfx(duration, sr, hits=[reveal_at], riser_end=reveal_at, out_start=out_t - 0.2) * 0.5
    i = int(vo_start * sr)
    audio[i:i + len(vo)] += vo[: n - i] * 0.95
    audio *= 0.95 / max(np.abs(audio).max(), 1e-6)
    wav = work_dir / "intro_audio.wav"
    from src.documentary import write_wav
    write_wav(wav, audio, sr)
    write_wav(out_path.with_suffix(".vo.wav"), vo, sr)      # the welcome line, for the documentary mix

    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "pipe:0", "-i", str(wav), "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{duration}", "-movflags", "+faststart",
           str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(int(duration * FPS)):
        t = fi / FPS
        energy = _energy_frame(t / build) if t < reveal_at + 0.6 else None
        si = min(max(int((t - seg_t0) * FPS * tm["seg_rate"]), 0), len(seg) - 1)
        push = 0.05 if duration < 12 else 0.09
        logo = _zoom(seg[si], 1.0 + push * _ease((t - seg_t0) / (duration - seg_t0)))
        logo = _shine(logo, t, reveal_at + 1.55)
        if tm["shine2"]:
            logo = _shine(logo, t, tm["shine2"], dur=1.4)
        if t < reveal_at:
            frame = energy
        else:
            # radial reveal: a ring of blue energy expanding from the shield
            p = _ease((t - reveal_at) / 0.6)
            radius = 0.05 + 1.6 * p
            inside = np.clip((radius - _R) / 0.08, 0, 1)[..., None]
            ring = np.exp(-((_R - radius) / 0.03) ** 2)[..., None] * (1 - p)
            frame = logo * inside + (energy if energy is not None else logo * 0) * (1 - inside)
            frame += ring * np.array([120, 200, 255], np.float32) * 1.6
            flash = max(0.0, 1 - (t - reveal_at) / 0.3) ** 2
            core = np.exp(-(_R / 0.55) ** 2)[..., None]            # blue burst, brightest at the shield
            frame += flash * core * np.array([90, 170, 255], np.float32)
        if t > out_t:
            # blue light sweep + fade to black into the documentary
            p = (t - out_t) / (duration - out_t)
            x = -400 + (W + 800) * _ease(p)
            sweep = np.exp(-((_XX - x) / 160) ** 2)[..., None] * np.array([60, 150, 255], np.float32) * 0.9
            frame = (frame + sweep * (1 - p)) * (1 - _ease(p))
        if t < 0.15:
            frame = frame * (t / 0.15)
        proc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode:
        raise RuntimeError("ffmpeg failed while encoding the intro")
    log.info("Intro → %s", out_path)
    return out_path
