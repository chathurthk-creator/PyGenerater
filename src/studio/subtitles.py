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
from src.studio.story import split_sentences, voice_chunks
from src.studio.timeline import segments

MAX_CHARS = 64                 # per cue (2 lines); short enough to read on a phone


def _is_indic(text: str) -> bool:
    return any("\u0c80" <= c <= "\u0cff" for c in text or "")


def _vlen(s: str) -> int:
    """Visible width: Kannada vowel signs / viramas don't take their own column."""
    import unicodedata
    return sum(0 if unicodedata.category(c) in ("Mn", "Mc") else 1 for c in s)


def _chunks(text: str) -> list[str]:
    """Split a long line into readable subtitle cues: whole sentences and clauses first,
    words only when a single clause is too long."""
    lim = 68 if any("\u0c80" <= c <= "\u0cff" for c in text) else MAX_CHARS
    if _vlen(text) <= lim:
        return [text]
    parts = [x for x in re.split(r"(?:(?<=[.!?…][”\"’])|(?<=[.!?…])|(?<=[,;:—]))\s+", text) if x]
    out, cur = [], ""
    for part in parts:
        if _vlen(part) > lim:                     # one very long clause: break it by words
            if cur:
                out.append(cur)
                cur = ""
            for w in part.split():
                if cur and _vlen(cur) + _vlen(w) + 1 > lim:
                    out.append(cur)
                    cur = w
                else:
                    cur = f"{cur} {w}".strip()
            continue
        if cur and _vlen(cur) + _vlen(part) + 1 > lim:
            out.append(cur)
            cur = part
        else:
            cur = f"{cur} {part}".strip()
    if cur:
        out.append(cur)
    return _no_orphans(out, lim)


def _no_orphans(out: list[str], lim: int, short: int = 16) -> list[str]:
    """No tiny cue ('a name.', 'Back inside,') flashing on its own: merge it with its neighbour, or re-split the pair
    into two balanced cues at the word boundary nearest the middle (a comma is preferred)."""
    i = 0
    while len(out) > 1 and i < len(out):
        if _vlen(out[i]) >= short:
            i += 1
            continue
        j = i - 1 if i == len(out) - 1 else i + 1          # the tail joins the cue before it; others the cue after
        a, b = (out[j], out[i]) if j < i else (out[i], out[j])
        both = f"{a} {b}"
        k = min(i, j)
        if _vlen(both) <= lim:
            out[k:k + 2] = [both]
        else:
            w = both.split()
            best = min(range(1, len(w)), key=lambda n: abs(_vlen(" ".join(w[:n])) - _vlen(both) / 2)
                       - (6 if w[n - 1].endswith(",") else 0))
            out[k:k + 2] = [" ".join(w[:best]), " ".join(w[best:])]
            i = k + 2
            continue
        i = k
    return out


def cues(p: Project) -> list[tuple[float, float, str]]:
    segs = {s.id: s for s in segments(p)}
    out = []
    voiced = [(sc.id, sc) for sc in p.scenes]
    if p.render.intro_voice and "intro" in segs:
        voiced.insert(0, ("intro", p.render.intro_voice))
    if p.render.cold_open_voice and "cold" in segs:
        voiced.insert(0, ("cold", p.render.cold_open_voice))
    if p.render.outro_voice and "outro" in segs:
        voiced.append(("outro", p.render.outro_voice))
    for sid, src in voiced:
        m = scene_manifest(p, sid)
        if isinstance(src, str):
            groups = [(sp, sp, t) for sp, t in zip(m["lines"], split_sentences(src))]
        else:                                    # a scene: one cue per sentence, even when several voices speak it
            groups, cur = [], None
            for sp, c in zip(m["lines"], voice_chunks(src.narration, src.quote_speakers, p.narrator_voice)):
                cur = [sp, sp, c["text"]] if cur is None else [cur[0], sp, cur[2] + " " + c["text"]]
                if c["ends"]:
                    groups.append(tuple(cur))
                    cur = None
            if cur:
                groups.append(tuple(cur))
        for first, last, text in groups:
            a, b = segs[sid].start + first["start"], segs[sid].start + last["end"]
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


_WEAK = {"a", "an", "the", "of", "to", "in", "on", "at", "for", "and", "or", "but", "with", "from", "by", "her", "his",
         "its", "my", "our", "your", "their", "that", "this", "has", "had", "is", "was", "are", "were", "be", "will",
         "would", "can", "not", "no", "every", "into", "than", "as", "so", "if", "it", "i", "she", "he", "they", "we"}


_COMPOUNDS = {("control", "room"), ("server", "room"), ("junction", "box"), ("log", "files"), ("transistor", "radio"),
              ("warning", "light"), ("radio", "telescope"), ("star", "map"), ("phone", "screen"), ("three", "seventeen"),
              ("two", "seventeen"), ("two", "sixteen"), ("forty-one", "years"), ("eleven", "seconds"), ("eleven", "hours")}


def _wrap(text: str, width: int = 38) -> list[str]:
    """One line if it fits, otherwise the two most balanced lines, breaking after a comma when one is close."""
    if any("\u0c80" <= c <= "\u0cff" for c in text):
        width = 34                       # Kannada glyphs are wider than Latin letters
    words = text.split()
    if _vlen(text) <= width or len(words) < 2:
        return [text]

    def cost(k):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        over = max(0, _vlen(a) - width) + max(0, _vlen(b) - width)
        comma = -14 if words[k - 1].endswith((",", ";", ":", "—")) else 0
        dangling = 25 if words[k - 1].lower().strip("“\"") in _WEAK else 0     # never end a line on "the", "of"…
        pair = (words[k - 1].lower().strip(",.“\""), words[k].lower().strip(",.”\""))
        dangling += 25 if pair in _COMPOUNDS else 0
        return over * 100 + abs(_vlen(a) - _vlen(b)) + comma + dangling

    k = min(range(1, len(words)), key=cost)
    return [" ".join(words[:k]), " ".join(words[k:])]


def _title_events(p: Project, cs) -> list[str]:
    """Cold-open title (after the hook) + a subtle corner brand mark."""
    r = p.render
    if not p.script:
        return []
    segs = segments(p)
    if r.intro_seconds > 0:              # the intro card shows the title; just add the corner mark
        if not r.brand_mark or r.emblem_image:      # the emblem image replaces the text mark
            return []
        first = next(s for s in segs if s.kind == "scene")
        last = segs[-1].start if segs[-1].kind == "outro" else segs[-1].end
        return [f"Dialogue: 0,{_ts_ass(first.start + 2)},{_ts_ass(last)},Brand,,0,0,0,,{{\\fad(1500,800)}}CS VAULT"]
    first = next(s for s in segs if s.kind == "scene")
    at = r.title_at if r.title_at is not None else first.end - 1.0
    end = at + r.title_seconds
    W, H = r.width, r.height
    title = p.script.title.replace("{", "(").replace("}", ")")
    ev = [f"Dialogue: 1,{_ts_ass(at)},{_ts_ass(end)},Kicker,,0,0,0,,"
          f"{{\\an5\\pos({W // 2},{round(H * 0.415)})\\fad(900,700)}}CS VAULT PRESENTS",
          f"Dialogue: 1,{_ts_ass(at + 0.4)},{_ts_ass(end)},Title,,0,0,0,,"
          f"{{\\an5\\pos({W // 2},{round(H * 0.49)})\\fad(1100,700)\\blur0.6}}{title}"]
    if r.brand_mark and not r.emblem_image:          # the emblem image replaces the text mark
        last = segs[-1].start if segs[-1].kind == "outro" else segs[-1].end
        ev.append(f"Dialogue: 0,{_ts_ass(end + 1)},{_ts_ass(last)},Brand,,0,0,0,,{{\\fad(1500,800)}}CS VAULT")
    return ev


def write(p: Project) -> dict:
    cs = cues(p)
    srt = []
    for i, (a, b, t) in enumerate(cs, 1):
        srt.append(f"{i}\n{_ts_srt(a)} --> {_ts_srt(b)}\n" + "\n".join(_wrap(t)) + "\n")
    p.path("render", "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    W, H = p.render.width, p.render.height
    size = round(H * 0.043)
    # libass shapes each letter on its own when letter-spacing is non-zero, which breaks Kannada
    # conjuncts and vowel signs, so Indic text gets zero spacing (English keeps the airy look)
    indic = any(_is_indic(t) for _, _, t in cs) or _is_indic(p.script.title if p.script else "")
    sp, sp_title = (0, 0) if indic else (0.6, 6)
    header = (
        "[Script Info]\nScriptType: v4.00+\n"
        f"PlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        + (f"Style: Default,{p.render.subtitle_font},{size},&H00F2F2F2,&H000000FF,&H8C0A0A0A,&H8C0A0A0A,0,0,0,0,100,100,"
           f"{sp},0,3,{max(6, size // 5)},0,2,{W // 8},{W // 8},{round(H * 0.07)},1\n" if p.render.subtitle_box else
           f"Style: Default,{p.render.subtitle_font},{size},&H00EDEDED,&H000000FF,&H00141414,&H64000000,0,0,0,0,100,100,{sp},0,1,"
           f"{max(1, size // 22)},1,2,{W // 8},{W // 8},{round(H * 0.07)},1\n") +
        f"Style: Kicker,Inter Display SemiBold,{round(H * 0.022)},&H00D9E4EE,&H000000FF,&H00000000,&H64000000,"
        f"0,0,0,0,100,100,12,0,1,0,1.5,5,0,0,{round(H * 0.07)},1\n"
        f"Style: Title,{p.render.subtitle_font if indic else 'Inter Display Light'},{round(H * 0.075)},&H00F0ECE6,&H000000FF,&H00000000,&H50000000,"
        f"0,0,0,0,100,100,{sp_title},0,1,0,2,5,0,0,0,1\n"
        f"Style: Brand,Inter Display SemiBold,{round(H * 0.018)},&H90FFFFFF,&H000000FF,&H00000000,&H00000000,"
        f"0,0,0,0,100,100,8,0,1,0,0,9,0,{round(W * 0.03)},{round(H * 0.045)},1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = _title_events(p, cs)
    burn = cs
    if p.render.intro_style == "cinematic":       # the intro's tagline sits where subtitles go: keep the line in
        segs = {s.id: s for s in segments(p)}     # the SRT (YouTube captions) but don't burn it over the logo
        if "intro" in segs:
            i0, i1 = segs["intro"].start, segs["intro"].end
            burn = [c for c in cs if not (i0 <= c[0] < i1)]
    segs_ = {s.id: s for s in segments(p)}
    top = [(segs_[sc.id].start, segs_[sc.id].end) for sc in p.scenes if sc.subtitle_top and sc.id in segs_]
    pos = lambda a: "\\an8" if any(x <= a < y for x, y in top) else ""      # top-centre for those scenes only
    ev += [f"Dialogue: 0,{_ts_ass(a)},{_ts_ass(b)},Default,,0,0,0,,{{{pos(a)}\\fad(120,120)}}" +
          "\\N".join(x.replace("{", "(").replace("}", ")") for x in _wrap(t)) for a, b, t in burn]
    p.path("render", "subtitles.ass").write_text(header + "\n".join(ev) + "\n", encoding="utf-8")
    return {"cues": len(cs), "srt": f"projects/{p.slug}/render/subtitles.srt"}
