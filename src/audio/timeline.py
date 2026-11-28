"""
Scene-based audio timeline.

One JSON file per episode. Times are in seconds, RELATIVE TO THE SCENE START.
A line without `start` is auto-placed right after the previous line
(+ its `gap_after`), so scripts can be timed loosely and tightened later.

    {
      "id": "ep01", "title": "The Beginning",
      "intro": "assets/branding/intro.mp4", "outro": "assets/branding/outro.mp4",
      "scenes": [{
        "id": "s1", "video": "clips/s1.mp4", "duration": 8.0, "keep_clip_audio": false,
        "lines": [
          {"kind": "narration", "speaker": "narrator", "text": "Every story...", "start": 0.5},
          {"kind": "dialogue", "speaker": "hero", "text": "What if?", "emotion": "curious"}
        ],
        "music":    [{"mood": "mysterious", "start": 0, "fade_in": 1.5, "volume_db": -18}],
        "sfx":      [{"tag": "digital_beep", "at": 2.0, "priority": "important"}],
        "ambience": [{"tag": "computer_room", "start": 0, "volume_db": -28}]
      }]
    }
"""

from __future__ import annotations

import json
from enum import Enum
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator, model_validator


class Emotion(str, Enum):
    neutral = "neutral"
    calm = "calm"
    excited = "excited"
    curious = "curious"
    surprised = "surprised"
    happy = "happy"
    sad = "sad"
    fear = "fear"


class Mood(str, Enum):
    adventure = "adventure"
    mysterious = "mysterious"
    calm = "calm"
    emotional = "emotional"
    happy = "happy"
    tense = "tense"


class Line(BaseModel):
    id: str = ""                                    # auto: "<scene>.L<n>"
    kind: Literal["narration", "dialogue"] = "dialogue"
    speaker: str = "narrator"                       # voice profile name
    text: str
    emotion: Emotion = Emotion.neutral
    start: Optional[float] = Field(default=None, ge=0)
    gap_after: float = Field(default=0.35, ge=0)    # pause before the next auto-placed line
    speed: float = Field(default=1.0, gt=0.3, lt=2.5)   # pacing multiplier on top of profile + emotion
    volume_db: float = 0.0

    @field_validator("text")
    @classmethod
    def _not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("line text is empty")
        return v.strip()


class MusicCue(BaseModel):
    mood: Mood = Mood.calm
    track: Optional[str] = None          # explicit file; else picked from the library by mood
    start: float = Field(default=0.0, ge=0)
    end: Optional[float] = None          # None = to the end of the scene
    volume_db: float = -18.0
    fade_in: float = Field(default=1.0, ge=0)
    fade_out: float = Field(default=1.5, ge=0)
    duck: bool = True                    # lower under voice
    continue_next: bool = False          # carry into the next scene (no restart)


class SfxCue(BaseModel):
    tag: Optional[str] = None            # library tag, e.g. "whoosh", "portal_open"
    file: Optional[str] = None
    at: float = Field(ge=0)
    duration: Optional[float] = None     # None = natural length of the sample
    volume_db: float = -6.0
    priority: Literal["normal", "important"] = "normal"

    @model_validator(mode="after")
    def _has_source(self):
        if not (self.tag or self.file):
            raise ValueError("sfx needs a tag or a file")
        return self


class AmbienceCue(BaseModel):
    tag: Optional[str] = None
    file: Optional[str] = None
    start: float = Field(default=0.0, ge=0)
    end: Optional[float] = None
    volume_db: float = -26.0
    fade: float = Field(default=1.0, ge=0)


class Scene(BaseModel):
    id: str
    video: Optional[str] = None
    duration: Optional[float] = Field(default=None, gt=0)   # None = fit to the voice + tail
    keep_clip_audio: bool = False        # keep the generated clip's own sound (mixed low)
    clip_audio_db: float = -20.0
    lead_in: float = Field(default=0.4, ge=0)   # silence before the first auto-placed line
    tail: float = Field(default=0.8, ge=0)      # room after the last line when duration is None
    lines: list[Line] = Field(default_factory=list)
    music: list[MusicCue] = Field(default_factory=list)
    sfx: list[SfxCue] = Field(default_factory=list)
    ambience: list[AmbienceCue] = Field(default_factory=list)

    @model_validator(mode="after")
    def _ids_and_bounds(self):
        seen: set[str] = set()
        for i, ln in enumerate(self.lines, 1):
            if not ln.id:
                ln.id = f"{self.id}.L{i}"
            if ln.id in seen:
                raise ValueError(f"duplicate line id {ln.id!r} in scene {self.id!r}")
            seen.add(ln.id)
        if self.duration is not None:
            for ln in self.lines:
                if ln.start is not None and ln.start >= self.duration:
                    raise ValueError(f"{ln.id} starts at {ln.start}s, after scene end {self.duration}s")
            for c in self.sfx:
                if c.at >= self.duration:
                    raise ValueError(f"sfx at {c.at}s is after scene {self.id!r} end {self.duration}s")
        return self


class Episode(BaseModel):
    id: str
    title: str = ""
    intro: Optional[str] = None
    outro: Optional[str] = None
    scenes: list[Scene]

    @model_validator(mode="after")
    def _unique_scenes(self):
        ids = [s.id for s in self.scenes]
        dup = {i for i in ids if ids.count(i) > 1}
        if dup:
            raise ValueError(f"duplicate scene ids: {sorted(dup)}")
        return self

    def scene(self, scene_id: str) -> Scene:
        for s in self.scenes:
            if s.id == scene_id:
                return s
        raise KeyError(f"no scene {scene_id!r} in episode {self.id!r}")


def load_episode(path: str | Path) -> Episode:
    return Episode.model_validate(json.loads(Path(path).read_text(encoding="utf-8")))


def save_episode(ep: Episode, path: str | Path) -> None:
    Path(path).write_text(ep.model_dump_json(indent=2, exclude_none=True), encoding="utf-8")


# ── timing resolution + checks ───────────────────────────────────────────────
def place_lines(scene: Scene, durations: dict[str, float],
                extra_gaps: dict[str, float] | None = None) -> list[dict]:
    """Resolve every line's start/end. `durations` maps line id -> seconds.
    Explicit starts are kept; auto lines follow the previous line's end+gap.
    `extra_gaps` adds per-line pauses (e.g. from emotion styles)."""
    spans: list[dict] = []
    cursor = scene.lead_in
    extra_gaps = extra_gaps or {}
    for ln in scene.lines:
        dur = float(durations[ln.id])
        start = ln.start if ln.start is not None else cursor
        spans.append({"id": ln.id, "speaker": ln.speaker, "kind": ln.kind,
                      "start": round(start, 3), "end": round(start + dur, 3)})
        cursor = start + dur + ln.gap_after + extra_gaps.get(ln.id, 0.0)
    return spans


def scene_length(scene: Scene, spans: list[dict]) -> float:
    if scene.duration is not None:
        return scene.duration
    last = max((s["end"] for s in spans), default=0.0)
    return round(last + scene.tail, 3)


def check_scene(scene: Scene, spans: list[dict], sfx_len: float = 1.0) -> list[str]:
    """Human-readable warnings: overlapping voices, voice past the scene end,
    and IMPORTANT sound effects that land on top of speech."""
    warns: list[str] = []
    length = scene_length(scene, spans)
    ordered = sorted(spans, key=lambda s: s["start"])
    for a, b in zip(ordered, ordered[1:]):
        if b["start"] < a["end"] - 0.02:
            warns.append(f"{b['id']} ({b['speaker']}) starts at {b['start']}s while "
                         f"{a['id']} ({a['speaker']}) is still speaking until {a['end']}s")
    for s in spans:
        if s["end"] > length + 0.01:
            warns.append(f"{s['id']} ends at {s['end']}s, past the scene end ({length}s)")
    for c in scene.sfx:
        if c.priority != "important":
            continue
        c_end = c.at + (c.duration or sfx_len)
        for s in spans:
            if c.at < s["end"] and c_end > s["start"]:
                gap = _nearest_gap(spans, c.at, c_end - c.at, length)
                hint = f" — nearest clear spot: {gap}s" if gap is not None else ""
                warns.append(f"important sfx '{c.tag or c.file}' at {c.at}s overlaps "
                             f"{s['id']} ({s['start']}–{s['end']}s){hint}")
    return warns


def _nearest_gap(spans: list[dict], at: float, dur: float, length: float) -> Optional[float]:
    edges = [0.0] + [s["end"] for s in spans]
    best = None
    for e in edges:
        if e + dur > length:
            continue
        if all(not (e < s["end"] and e + dur > s["start"]) for s in spans):
            if best is None or abs(e - at) < abs(best - at):
                best = round(e, 2)
    return best
