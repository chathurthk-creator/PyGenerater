"""
Subtitles from the exact per-sentence narration timings.

Writes render/subtitles.srt (upload to YouTube as captions) and
render/subtitles.ass (styled, burned into the video by the renderer).
Long sentences are split into readable chunks (≤ 2 lines × ~42 chars),
timed in proportion to their length.
"""

from __future__ import annotations

import re

from src.studio.narration import scene_manifest
from src.studio.project import Project
from src.studio.story import split_sentences
from src.studio.timeline import segments

MAX_CHARS = 84


def _chunks(text: str) -> list[str]:
    if len(text) <= MAX_CHARS:
        return [text]
    parts = re.split(r"(?<=[,;:—])\s+", text)
    out, cur = [], ""
    for part in parts:
        for w in part.split():
            if len(cur) + len(w) + 1 > MAX_CHARS and cur:
                out.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        if len(cur) > MAX_CHARS * 0.55:
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def cues(p: Project) -> list[tuple[float, float, str]]:
    segs = {s.id: s for s in segments(p)}
    out = []
    for sc in p.scenes:
        m = scene_manifest(p, sc.id)
        texts = split_sentences(sc.narration)
        for span, text in zip(m["lines"], texts):
            a, b = segs[sc.id].start + span["start"], segs[sc.id].start + span["end"]
            parts = _chunks(text)
            total = sum(len(x) for x in parts)
            t = a
            for part in parts:
                d = (b - a) * len(part) / total
                out.append((round(t, 3), round(t + d, 3), part))
                t += d
    return out


def _ts_srt(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def _ts_ass(t: float) -> str:
    cs = int(round(t * 100))
    return f"{cs // 360000:d}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def _wrap(text: str, width: int = 42) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    if len(lines) > 2:   # rebalance into two lines
        half = len(words) // 2
        lines = [" ".join(words[:half]), " ".join(words[half:])]
    return lines


def write(p: Project) -> dict:
    cs = cues(p)
    srt = []
    for i, (a, b, t) in enumerate(cs, 1):
        srt.append(f"{i}\n{_ts_srt(a)} --> {_ts_srt(b)}\n" + "\n".join(_wrap(t)) + "\n")
    p.path("render", "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    W, H = p.render.width, p.render.height
    size = round(H * 0.043)
    header = (
        "[Script Info]\nScriptType: v4.00+\n"
        f"PlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,Arial,{size},&H00F2F2F2,&H000000FF,&H00101010,&H78000000,0,0,0,0,100,100,0.5,0,1,"
        f"{max(2, size // 18)},1,2,{W // 8},{W // 8},{round(H * 0.075)},1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = [f"Dialogue: 0,{_ts_ass(a)},{_ts_ass(b)},Default,,0,0,0,,{{\\fad(120,120)}}" +
          "\\N".join(x.replace("{", "(").replace("}", ")") for x in _wrap(t)) for a, b, t in cs]
    p.path("render", "subtitles.ass").write_text(header + "\n".join(ev) + "\n", encoding="utf-8")
    return {"cues": len(cs), "srt": f"projects/{p.slug}/render/subtitles.srt"}
