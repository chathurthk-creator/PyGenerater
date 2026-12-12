"""Build the master timeline: intro → narrated scenes → outro.

Everything downstream (audio mix, frames, subtitles) reads from the Timeline,
so picture and sound are always in sync.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from src.longform.tts import SR, line_audio

INTRO_S = 20.0
OUTRO_S = 15.0
LEAD_IN = 1.2          # breath after the intro before the first line
SCENE_GAP = 0.9        # breathing room between scenes (music bridges it)
SHOT_PRE = 0.35        # a new shot appears slightly before its first line
SUB_MAX_WORDS = 8
SUB_MAX_CHARS = 46


@dataclass
class Line:
    text: str
    start: float
    end: float
    audio: np.ndarray
    words: list
    pause: float
    sfx: list


@dataclass
class Shot:
    visual: dict
    start: float
    end: float
    lines: list
    scene_title: str | None = None
    scene_index: int = 0
    scene_first: bool = False


@dataclass
class Section:
    cue: str
    start: float
    end: float


@dataclass
class Timeline:
    story: dict
    duration: float
    story_start: float
    story_end: float
    shots: list = field(default_factory=list)
    lines: list = field(default_factory=list)
    sections: list = field(default_factory=list)
    sfx: list = field(default_factory=list)          # (time, name)
    gates: list = field(default_factory=list)        # (t0, t1) music near-silence
    subs: list = field(default_factory=list)         # (t0, t1, text)


_WEAK = {"a", "an", "the", "of", "to", "and", "in", "on", "with", "from", "for", "by", "at",
         "her", "his", "their", "had", "was", "were", "who", "that", "but", "or", "into", "same"}


def _chunks(tokens: list[str]) -> list[tuple[int, int]]:
    """Split display words into readable subtitle chunks (prefer punctuation)."""
    out, i = [], 0
    while i < len(tokens):
        j, chars = i, 0
        while j < len(tokens) and (j - i) < SUB_MAX_WORDS and chars + len(tokens[j]) <= SUB_MAX_CHARS:
            chars += len(tokens[j]) + 1
            j += 1
            if re.search(r"[.?!…:]\"?$", tokens[j - 1]) and (j - i) >= 2:
                break
        j = max(j, i + 1)
        # don't end a chunk on a dangling function word ("...register from a")
        while (j - i) > 3 and j < len(tokens) and tokens[j - 1].lower().strip("\"") in _WEAK:
            j -= 1
        # avoid a single orphan word on the last chunk
        if len(tokens) - j == 1 and (j - i) > 2:
            j -= 1
        out.append((i, j))
        i = j
    return out


def _subtitles(line: Line) -> list[tuple[float, float, str]]:
    tokens = line.text.split()
    words = line.words
    dur = line.end - line.start
    res = []
    for a, b in _chunks(tokens):
        if words:
            ka = min(int(round(a * len(words) / len(tokens))), len(words) - 1)
            kb = min(int(round(b * len(words) / len(tokens))) - 1, len(words) - 1)
            t0 = words[ka]["start"]
            t1 = words[max(kb, ka)]["end"]
        else:
            t0, t1 = dur * a / len(tokens), dur * b / len(tokens)
        res.append([line.start + t0, line.start + t1, " ".join(tokens[a:b])])
    # make chunks contiguous within the line and keep the last one up slightly longer
    for k in range(len(res) - 1):
        res[k][1] = res[k + 1][0]
    res[0][0] = line.start
    res[-1][1] = line.end + min(line.pause, 0.6)
    return [tuple(r) for r in res]


def build(story_path: Path, cache_dir: Path, log=print) -> Timeline:
    story = json.loads(Path(story_path).read_text(encoding="utf-8"))
    voice, rate, pitch = story["voice"], story.get("voice_rate", "+0%"), story.get("voice_pitch", "+0Hz")
    default_pause = story.get("default_pause", 0.45)
    pause_scale = story.get("pause_scale", 1.0)

    t = INTRO_S + LEAD_IN
    tl = Timeline(story=story, duration=0, story_start=INTRO_S, story_end=0)
    total_lines = sum(len(sh["lines"]) for sc in story["scenes"] for sh in sc["shots"])
    done = 0
    for si, sc in enumerate(story["scenes"]):
        if si > 0:
            t += SCENE_GAP
        sec_start = t - (SCENE_GAP / 2 if si else LEAD_IN)
        for shi, sh in enumerate(sc["shots"]):
            shot = Shot(visual=sh["visual"], start=t - SHOT_PRE, end=0, lines=[],
                        scene_title=sc.get("title"), scene_index=si, scene_first=(shi == 0))
            for ln in sh["lines"]:
                text = ln["text"]
                audio, words = line_audio(ln.get("say", text), cache_dir, voice, rate, pitch)
                dur = len(audio) / SR
                line = Line(text=text, start=t, end=t + dur, audio=audio, words=words,
                            pause=max(0.25, ln.get("pause", default_pause) * pause_scale), sfx=ln.get("sfx", []))
                for fx in line.sfx:
                    at = line.start if fx.get("at", "start") == "start" else line.end
                    tl.sfx.append((at + fx.get("offset", 0.0), fx["name"]))
                shot.lines.append(line)
                tl.lines.append(line)
                t = line.end + line.pause
                done += 1
                if done % 20 == 0:
                    log(f"  narration {done}/{total_lines}")
            tl.shots.append(shot)
        tl.sections.append(Section(cue=sc["cue"], start=sec_start, end=t))

    tl.story_end = t + 0.8
    # shot ends = next shot start
    for a, b in zip(tl.shots, tl.shots[1:]):
        a.end = b.start
    tl.shots[0].start = INTRO_S
    tl.shots[-1].end = tl.story_end
    for a, b in zip(tl.sections, tl.sections[1:]):
        a.end = b.start
    tl.sections[0].start = INTRO_S
    tl.sections[-1].end = tl.story_end
    tl.duration = tl.story_end + OUTRO_S

    # music gates: "drop" (silence before a key line), "silence_hit" (breath before a reveal)
    for i, ln in enumerate(tl.lines):
        for fx in ln.sfx:
            if fx["name"] == "drop":
                nxt = tl.lines[i + 1].start if i + 1 < len(tl.lines) else ln.end + ln.pause
                tl.gates.append((ln.end, nxt + 0.25))
            if fx["name"] == "silence_hit":
                tl.gates.append((ln.start - 1.1, ln.start - 0.05))
    tl.sfx = [(a, n) for a, n in tl.sfx if n != "drop"]

    for ln in tl.lines:
        tl.subs.extend(_subtitles(ln))
    return tl


def write_srt(tl: Timeline, path: Path) -> None:
    def ts(x: float) -> str:
        ms = int(round(x * 1000))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    out = []
    for i, (a, b, txt) in enumerate(tl.subs, 1):
        out.append(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n")
    path.write_text("\n".join(out), encoding="utf-8")
