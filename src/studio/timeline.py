"""
Global video timeline shared by sound, subtitles and render.

Segments play back to back: [intro] + scenes + [outro]. Visual transitions
overlap INTO the next segment (each clip is rendered `transition` seconds
longer), so segment k starts at the sum of the previous segments' lengths and
audio placed at that time lines up with the picture exactly.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.studio.project import Project


@dataclass
class Segment:
    id: str              # "intro" | scene id | "outro"
    kind: str            # intro | scene | outro
    start: float
    length: float

    @property
    def end(self) -> float:
        return self.start + self.length


def segments(p: Project) -> list[Segment]:
    out, t = [], 0.0
    if p.render.cold_open_voice and p.render.cold_seconds > 0:
        out.append(Segment("cold", "cold", 0.0, p.render.cold_seconds))
        t = p.render.cold_seconds
    if p.render.intro_seconds > 0:
        out.append(Segment("intro", "intro", round(t, 3), p.render.intro_seconds))
        t += p.render.intro_seconds
    for s in p.scenes:
        if not s.duration:
            raise ValueError(f"{s.id} has no duration yet — run the narration stage")
        out.append(Segment(s.id, "scene", round(t, 3), s.duration))
        t += s.duration
    if p.render.outro_seconds > 0:
        out.append(Segment("outro", "outro", round(t, 3), p.render.outro_seconds))
        t += p.render.outro_seconds
    return out


def total_length(p: Project) -> float:
    segs = segments(p)
    return round(segs[-1].end, 3) if segs else 0.0
