"""
Project model: one folder per video, one project.json as the source of truth.

    projects/<slug>/
      project.json     everything: inspiration, facts vs fiction, concept, script,
                       style, scenes, publish package, stage status
      images/          scene images (imported or placeholders)
      audio/           narration lines, stems, mix
      render/          scene clips, subtitles, final MP4
      publish/         thumbnail, description, metadata

Fact/fiction separation is part of the schema from day one: `inspiration`
holds sources + facts (each fact points at its sources and carries a
verification status), and the script records which facts it uses and which
elements are invented. The Phase 2 discovery engine fills `inspiration`
without any schema change.
"""

from __future__ import annotations

import hashlib
import json
import re
import time
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field

from src.audio import settings as audio_settings

PROJECTS_DIR = audio_settings.BASE_DIR / "projects"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def slugify(text: str, max_len: int = 48) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:max_len].rstrip("-") or "project")


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


# ── inspiration: sources, facts (real) ───────────────────────────────────────
class Source(BaseModel):
    id: str
    url: str
    title: str = ""
    publisher: str = ""
    published: Optional[str] = None
    retrieved: str = Field(default_factory=now_iso)


class FactStatus(str, Enum):
    verified = "verified"        # confirmed by 2+ independent sources (Phase 2 rule)
    reported = "reported"        # one credible source
    unverified = "unverified"    # never stated as true in a script


class Fact(BaseModel):
    id: str
    text: str
    source_ids: list[str] = Field(default_factory=list)
    status: FactStatus = FactStatus.unverified


class Inspiration(BaseModel):
    kind: Literal["original", "event_inspired"] = "original"
    idea: str
    topic: str = ""                      # e.g. "AI", "space", "cybersecurity"
    sources: list[Source] = Field(default_factory=list)
    facts: list[Fact] = Field(default_factory=list)


# ── story ────────────────────────────────────────────────────────────────────
class Concept(BaseModel):
    id: str
    title: str
    logline: str
    hook: str = ""
    twist: str = ""
    genre: str = ""
    fictional_elements: list[str] = Field(default_factory=list)


class Section(BaseModel):
    heading: str = ""
    text: str


class Script(BaseModel):
    title: str
    hook: str = ""
    sections: list[Section]
    real_facts_used: list[str] = Field(default_factory=list)       # Fact ids
    fictional_elements: list[str] = Field(default_factory=list)
    disclaimer: str = "This is a work of fiction."
    approved: bool = False
    approved_at: Optional[str] = None

    @property
    def text(self) -> str:
        return "\n\n".join(s.text.strip() for s in self.sections if s.text.strip())

    @property
    def words(self) -> int:
        return len(self.text.split())


class StyleGuide(BaseModel):
    look: str = "cinematic film still, moody atmospheric lighting, shallow depth of field"
    palette: str = "teal and amber, deep shadows"
    lighting: str = "low-key, volumetric light, soft haze"
    camera: str = "35mm anamorphic lens, film grain"
    negative: str = "text, watermark, logo, signature, cartoon, deformed hands, extra fingers, blurry"
    recurring: list[dict] = Field(default_factory=list)   # [{name, description}]


# ── scenes ───────────────────────────────────────────────────────────────────
Motion = Literal["zoom_in", "zoom_out", "pan_left", "pan_right", "pan_up", "pan_down", "drift"]
Transition = Literal["dissolve", "fade_black", "cut", "whip", "light"]   # light = flash through white


class SceneImage(BaseModel):
    prompt: str = ""
    negative: str = ""
    path: Optional[str] = None           # relative to the project folder
    source: Literal["none", "imported", "generated", "placeholder"] = "none"
    sha: Optional[str] = None


class SceneSfx(BaseModel):
    tag: str
    at: float = 0.0                      # seconds from scene start (resolved from `when`)
    when: Optional[Literal["start", "middle", "end"]] = "start"   # None = use `at` as given
    volume_db: float = -10.0
    priority: Literal["normal", "important"] = "normal"


class AudioCue(BaseModel):
    """A sound moment anchored to a narration sentence (1-based) of the scene."""
    line: int = 1
    at: Literal["start", "end"] = "start"
    offset: float = 0.0                  # seconds relative to that point (negative = earlier)
    kind: Literal["sfx", "silence"] = "sfx"   # silence = music + ambience drop out for `dur` before the point
    tag: Optional[str] = None
    volume_db: float = -10.0
    dur: float = 1.2
    until_line: Optional[int] = None     # sfx only: cut the effect where this line (1-based) begins


class Scene(BaseModel):
    id: str                              # "s01"
    index: int
    narration: str
    visual: str = ""                     # what we SEE (feeds the image prompt)
    mood: str = "mysterious"             # music mood
    motion: Motion = "zoom_in"
    motion_strength: float = 0.08
    transition: Transition = "dissolve"
    pace: Literal["slow", "normal", "reveal"] = "normal"   # slow = creeping suspense, reveal = stronger move
    overlays: list[str] = Field(default_factory=list)      # dust | bokeh | fog | flicker | light_sweep | interference
    image_from: Optional[str] = None     # reuse another scene's image (e.g. a callback shot)
    tension: Optional[int] = None        # 0..10 drives the adaptive score (None = from mood)
    cues: list[AudioCue] = Field(default_factory=list)
    voice_speed: float = 1.0             # narration pacing for this scene
    subtitle_top: bool = False               # burn this scene's subtitles at the top (key detail at the bottom of the shot)
    quote_speakers: list[str] = Field(default_factory=list)   # voice profile per “quoted” passage, in order ("" = narrator)
    pauses: dict[str, float] = Field(default_factory=dict)   # extra pause after sentence n ("3": 1.2)
    ambience: Optional[str] = None
    sfx: list[SceneSfx] = Field(default_factory=list)
    image: SceneImage = Field(default_factory=SceneImage)
    duration: Optional[float] = None     # set by the narration stage


class RenderSettings(BaseModel):
    width: int = 1920
    height: int = 1080
    fps: int = 30
    transition: float = 0.8              # seconds of overlap between scenes
    grain: float = 0.04                 # final-pass luma grain strength (0 = off)
    vignette: float = 0.35
    letterbox: bool = False
    preset: str = "medium"              # final x264 preset; "fast" renders quicker on slow laptops
    burn_subtitles: bool = True
    intro_seconds: float = 3.5           # 0 = cold open (no logo before the hook)
    outro_seconds: float = 4.0
    title_at: Optional[float] = None     # cold-open title overlay time (s); None = end of the first scene
    title_seconds: float = 4.5
    brand_mark: bool = True              # small "CS VAULT" mark in the corner after the title
    fade_in: float = 1.0                 # fade up from black at the very start
    cold_open_voice: Optional[str] = None   # narrated teaser BEFORE the channel intro
    cold_open_image: Optional[str] = None   # scene id whose image the cold open uses
    cold_seconds: float = 0.0               # set from the voice by the narration stage
    score: Literal["pad", "adaptive", "horror"] = "pad"   # adaptive = suspense score; horror = psychological horror bed
    voice_fx: bool = False                  # clarity EQ + gentle compression on the narration
    transition_sfx: bool = False            # automatic sounds on scene transitions + ambience crossfades
    intro_style: Literal["classic", "cinematic"] = "classic"   # cinematic = music-only 18 s intro (src/studio/intro.py)
    intro_voice: Optional[str] = None    # narrated channel intro (sets intro length from the voice)
    outro_voice: Optional[str] = None    # narrated ending message (sets outro length from the voice)
    logo_image: Optional[str] = None     # full-frame channel artwork for intro/ending (path from repo root)
    emblem_image: Optional[str] = None   # small mark shown in the corner during the story
    outro_kicker: str = "TO BE CONTINUED"
    outro_line: str = "PART 2 · COMING SOON"
    # card / subtitle text, translatable (defaults = the English channel look)
    tagline: str = "AN ORIGINAL FICTIONAL STORY"
    fiction_notice: str = "This story is fiction. Characters and events are invented."
    subscribe_line: str = "SUBSCRIBE TO CS VAULT"
    subtitle_box: bool = False              # soft dark box behind subtitles (readable over snow / bright frames)
    subtitle_font: str = "Inter Medium"     # e.g. "Noto Sans Kannada Medium" for Kannada


class Publish(BaseModel):
    titles: list[str] = Field(default_factory=list)
    description: str = ""
    tags: list[str] = Field(default_factory=list)
    thumbnail_text: str = ""
    thumbnail_scene: Optional[str] = None
    thumbnail_path: Optional[str] = None
    shorts_ideas: list[str] = Field(default_factory=list)
    synthetic_disclosure: bool = True    # YouTube "altered or synthetic content"
    made_for_kids: bool = False
    approved: bool = False               # final human review gate (no upload in Phase 1)
    approved_at: Optional[str] = None


class StageState(BaseModel):
    status: Literal["pending", "running", "done", "failed", "blocked"] = "pending"
    fingerprint: Optional[str] = None
    error: Optional[str] = None
    updated: Optional[str] = None
    info: dict = Field(default_factory=dict)


class Project(BaseModel):
    slug: str
    created: str = Field(default_factory=now_iso)
    updated: str = Field(default_factory=now_iso)
    language: str = "en"
    genre: str = "mystery"
    target_minutes: float = 4.0
    llm: str = "auto"                    # auto | gemini | ollama | fake
    narrator_voice: str = "narrator"     # src/audio voice profile name
    inspiration: Inspiration
    concepts: list[Concept] = Field(default_factory=list)
    chosen_concept: Optional[str] = None
    script: Optional[Script] = None
    style: StyleGuide = Field(default_factory=StyleGuide)
    scenes: list[Scene] = Field(default_factory=list)
    render: RenderSettings = Field(default_factory=RenderSettings)
    publish: Publish = Field(default_factory=Publish)
    stages: dict[str, StageState] = Field(default_factory=dict)

    # ── paths ────────────────────────────────────────────────────────────────
    @property
    def dir(self) -> Path:
        return PROJECTS_DIR / self.slug

    def path(self, *parts: str) -> Path:
        p = self.dir.joinpath(*parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def scene(self, scene_id: str) -> Scene:
        for s in self.scenes:
            if s.id == scene_id:
                return s
        raise KeyError(f"no scene {scene_id!r}")

    def concept(self) -> Optional[Concept]:
        return next((c for c in self.concepts if c.id == self.chosen_concept), None)

    # ── persistence ──────────────────────────────────────────────────────────
    def save(self) -> None:
        self.updated = now_iso()
        self.dir.mkdir(parents=True, exist_ok=True)
        tmp = self.dir / "project.json.tmp"
        tmp.write_text(self.model_dump_json(indent=2), encoding="utf-8")
        tmp.replace(self.dir / "project.json")           # atomic: never half-written

    @classmethod
    def load(cls, slug_or_path: str | Path) -> "Project":
        p = Path(slug_or_path)
        if p.is_dir():
            p = p / "project.json"
        elif not p.suffix:
            p = PROJECTS_DIR / str(slug_or_path) / "project.json"
        if not p.exists():
            raise FileNotFoundError(f"no project at {p}")
        return cls.model_validate_json(p.read_text(encoding="utf-8"))

    @classmethod
    def create(cls, idea: str, *, genre: str = "mystery", minutes: float = 4.0,
               slug: Optional[str] = None, llm: str = "auto", **inspiration) -> "Project":
        base = slug or slugify(idea)
        s, n = base, 1
        while (PROJECTS_DIR / s).exists():
            n += 1
            s = f"{base}-{n}"
        proj = cls(slug=s, genre=genre, target_minutes=minutes, llm=llm,
                   inspiration=Inspiration(idea=idea, **inspiration))
        for d in ("images", "audio", "render", "publish"):
            (proj.dir / d).mkdir(parents=True, exist_ok=True)
        proj.save()
        return proj


def list_projects() -> list[dict]:
    out = []
    if not PROJECTS_DIR.exists():
        return out
    for d in sorted(PROJECTS_DIR.iterdir(), key=lambda p: p.stat().st_mtime, reverse=True):
        pj = d / "project.json"
        if pj.exists():
            try:
                p = Project.load(d)
                out.append({"slug": p.slug, "title": (p.script.title if p.script else p.inspiration.idea),
                            "genre": p.genre, "updated": p.updated,
                            "stages": {k: v.status for k, v in p.stages.items()}})
            except Exception as e:  # a broken project must not break the listing
                out.append({"slug": d.name, "title": f"(unreadable: {e})", "stages": {}})
    return out
