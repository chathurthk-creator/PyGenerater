"""
CS Vault cinematic intro (preview): visuals locked to the intro score's events.

0 … P2      near-black navy, drifting fog, a faint blue glow waking in the centre
P2 … P3     the glow pulses with every drum hit; thin light streaks on metal hits
P3 … gap    faster pulses, flashes on the brass stabs, a slight shake on the big drums
gap … hit   black (the breath)
hit         white-blue flash → the CS VAULT logo, bloom and a settling shake
after       slow push-in, tagline fades in, then fade to black into the story

Does not replace the existing intro: the renderer keeps using its own card until this is approved and wired in.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from src.audio.settings import BASE_DIR


def _font(size: int):
    from src.studio.render import _studio_font
    return _studio_font(size, "medium")


def render_cinematic_intro(out: Path, music_wav: Path | None, events: dict, *, W: int = 1920, H: int = 1080, fps: int = 30,
                           dur: float = 18.0, logo: str = "assets/branding/cs_vault_logo.webp",
                           tagline: str = "MYSTERIES  ·  SECRETS  ·  STORIES BEYOND THE IMAGINABLE") -> Path:
    from src.studio.render import _cover
    hit = events["hit"]
    gap = hit - 0.35
    drums = np.array(events["drums"] or [(0, 0)], np.float32)
    metal = np.array(events["metal"] or [-9], np.float32)
    stabs = np.array(events["stabs"] or [-9], np.float32)
    rng = np.random.default_rng(3)

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.5)) ** 2 + ((yy - H / 2) / (H * 0.55)) ** 2)
    glow = np.exp(-r ** 2 * 2.2)[..., None] * np.array([40, 110, 200], np.float32)
    grad = (np.linspace(0, 1, H)[:, None, None] * np.array([6, 10, 20], np.float32)
            + np.array([2, 3, 6], np.float32)) * np.ones((1, W, 1), np.float32)
    vign = (1 - 0.65 * np.clip(r / 1.4, 0, 1) ** 2)[..., None]
    fogs = []
    for k in range(3):
        n = rng.random((H // 8, W // 8)).astype(np.float32)
        im = Image.fromarray((n * 255).astype(np.uint8)).resize((W * 2, H), Image.BICUBIC)
        fogs.append(np.asarray(im.filter(ImageFilter.GaussianBlur(40 + 25 * k)), np.float32) / 255)
    streak_row = np.exp(-((yy[:, :1] - H * 0.5) / (H * 0.006)) ** 2)            # a thin horizontal line of light

    big = _cover(Image.open(BASE_DIR / logo).convert("RGB"), int(W * 1.12), int(H * 1.12))
    bloom = big.filter(ImageFilter.GaussianBlur(30))
    big_a, bloom_a = np.asarray(big, np.float32), np.asarray(bloom, np.float32)
    tag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(tag).text((W // 2, int(H * 0.905)), tagline, font=_font(int(H * 0.022)),
                             fill=(190, 205, 222, 255), anchor="mm")
    tag_a = np.asarray(tag, np.float32)
    shade = (np.clip((yy[:, :1] - H * 0.80) / (H * 0.08), 0, 1) * np.clip((H * 0.99 - yy[:, :1]) / (H * 0.04), 0, 1))[..., None]

    def env(times, t, decay):
        d = t - times
        d = d[(d >= 0) & (d < decay * 6)]
        return float(np.exp(-d / decay).sum()) if d.size else 0.0

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"]
    if music_wav:                                   # standalone preview with its music; in the episode it's video-only
        cmd += ["-i", str(music_wav), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * fps)):
        t = i / fps
        if t < gap:
            prog = np.clip(t / gap, 0, 1)
            dt = drums[:, 0]
            pulse = sum(g * np.exp(-(t - d) / 0.22) for d, g in drums if 0 <= t - d < 1.2)
            fx = sum(np.exp(-(t - d) / 0.08) * g for d, g in drums if 0 <= t - d < 0.4 and d > 9.0)
            sx, sy = (rng.normal(0, 5 * fx), rng.normal(0, 4 * fx)) if fx > 0.05 else (0, 0)
            ofs = int((t * 18) % W)
            fog = (fogs[0][:, ofs:ofs + W] * 0.6 + fogs[1][:, W - ofs:2 * W - ofs] * 0.4)[..., None]
            lvl = 0.10 + 0.25 * prog + 0.55 * min(1.5, pulse)
            frame = grad + glow * lvl * (0.6 + 0.6 * fog) + fog * np.array([10, 18, 30], np.float32) * (0.4 + prog)
            frame += streak_row[..., None] * np.array([120, 190, 255], np.float32) * min(1.0, env(metal, t, 0.18) * 1.2)
            frame += np.array([40, 55, 80], np.float32) * min(1.0, env(stabs, t, 0.12))
            frame *= vign
            if sx or sy:
                frame = np.roll(frame, (int(sy), int(sx)), (0, 1))
        elif t < hit:
            frame = np.zeros((H, W, 3), np.float32)                              # the breath
        else:
            th = t - hit
            s = 1.0 + 0.08 * np.exp(-th / 0.18) + 0.035 * min(1.0, th / (dur - hit))  # punch-in, settle, slow push
            shake = 9 * np.exp(-th / 0.12)
            cw, ch = int(W * s), int(H * s)
            x0 = (big.width - cw) // 2 + int(rng.normal(0, shake))
            y0 = (big.height - ch) // 2 + int(rng.normal(0, shake))
            x0, y0 = max(0, min(big.width - cw, x0)), max(0, min(big.height - ch, y0))
            if cw > big.width:
                cw, ch, x0, y0 = big.width, big.height, 0, 0
            crop = Image.fromarray(big_a[y0:y0 + ch, x0:x0 + cw].astype(np.uint8)).resize((W, H), Image.BILINEAR)
            bl = Image.fromarray(bloom_a[y0:y0 + ch, x0:x0 + cw].astype(np.uint8)).resize((W, H), Image.BILINEAR)
            frame = np.asarray(crop, np.float32) * min(1.0, th / 0.05) + np.asarray(bl, np.float32) * 0.9 * np.exp(-th / 0.9)
            frame += 255 * np.exp(-th / 0.07) * np.array([0.85, 0.92, 1.0], np.float32)  # white-blue flash
            ta = np.clip((t - (hit + 1.6)) / 1.0, 0, 1)
            if ta > 0:
                frame *= 1 - 0.6 * ta * shade                                      # soft dark band so the tagline reads
                a = tag_a[..., 3:] / 255 * ta
                frame = frame * (1 - a) + tag_a[..., :3] * a
            frame *= np.clip((dur - 0.15 - t) / 1.0, 0, 1)                        # fade to black into the story
        enc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError("ffmpeg failed encoding the intro preview")
    return out
