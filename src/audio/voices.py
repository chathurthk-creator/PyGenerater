"""
Voice profiles (who sounds like what) and emotion presets (how a line is read).

Profiles live in data/audio/voices.json so a character keeps the SAME voice in
every episode. Step 2 will link these to the Character table; for now the file
is the source of truth and is created with sensible defaults on first use.

Kokoro has no emotion control, so emotions are approximated with speaking
speed, loudness, trailing pause and terminal punctuation. A future emotion-
capable engine (e.g. Chatterbox) can read the same Emotion value directly.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

from src.audio import settings
from src.audio.timeline import Emotion


@dataclass
class VoiceProfile:
    name: str
    engine: str = "kokoro"
    voice: str = "am_michael"
    speed: float = 1.0
    volume_db: float = 0.0
    lang: str | None = None          # None = from the voice id
    notes: str = ""
    fx: str | None = None            # character processing applied when placed: "orca" | "radio"


@dataclass(frozen=True)
class EmotionStyle:
    speed: float = 1.0               # multiplier on the profile speed
    volume_db: float = 0.0
    pause_after: float = 0.0         # extra gap after the line
    ending: str | None = None        # force terminal punctuation ("!", "?", "...")


EMOTIONS: dict[Emotion, EmotionStyle] = {
    Emotion.neutral:   EmotionStyle(),
    Emotion.calm:      EmotionStyle(speed=0.94, volume_db=-1.0, pause_after=0.15),
    Emotion.excited:   EmotionStyle(speed=1.1, volume_db=1.5, ending="!"),
    Emotion.curious:   EmotionStyle(speed=0.97, ending="?"),
    Emotion.surprised: EmotionStyle(speed=1.06, volume_db=2.0, ending="!"),
    Emotion.happy:     EmotionStyle(speed=1.05, volume_db=0.5),
    Emotion.sad:       EmotionStyle(speed=0.88, volume_db=-2.0, pause_after=0.3, ending="..."),
    Emotion.fear:      EmotionStyle(speed=1.12, volume_db=-1.0, pause_after=0.1, ending="..."),
}

DEFAULT_PROFILES = {
    "narrator": VoiceProfile("narrator", voice="am_michael", speed=0.95,
                             notes="Warm storyteller; default narration voice."),
    "kn_narrator": VoiceProfile("kn_narrator", engine="indic_parler", voice="Suresh", speed=0.97, lang="kn",
                                notes="Kannada storyteller (AI4Bharat Indic Parler-TTS, male). Alternative: Anu (female)."),
    "orca": VoiceProfile("orca", voice="bm_lewis", speed=0.9, fx="orca",
                         notes="ORCA: calm, controlled, slightly synthetic (subtle processing, not a robot voice)."),
    "lena_tx": VoiceProfile("lena_tx", voice="af_heart", speed=0.94, fx="radio",
                            notes="Lena's voice arriving as a transmission: distant, strained, radio interference."),
    "lena": VoiceProfile("lena", voice="af_heart", speed=0.97,
                         notes="Lena speaking in person (same voice as her Part 3 transmission, without the radio)."),
    "elena_tape": VoiceProfile("elena_tape", voice="bf_emma", speed=0.9, fx="tape",
                               notes="Elena Varga on 40-year-old reel-to-reel tapes: warm, mature, tired, composed."),
    "hero": VoiceProfile("hero", voice="am_fenrir", speed=1.0,
                         notes="CS Vault host / main character. Change once you pick a voice."),
}


def styled_text(text: str, emotion: Emotion) -> str:
    """Apply the emotion's terminal punctuation without rewriting the words."""
    end = EMOTIONS[emotion].ending
    t = text.strip()
    if not end:
        return t
    if t.endswith(("!", "?", "...", "…")):
        return t
    return re.sub(r"[.,;:]+$", "", t) + end


@dataclass
class VoiceBook:
    path: Path
    profiles: dict[str, VoiceProfile] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path | None = None) -> "VoiceBook":
        import os
        path = path or Path(os.getenv("CSV_VOICEBOOK") or (settings.BASE_DIR / "data" / "audio" / "voices.json"))
        book = cls(path=path)
        if path.exists():
            raw = json.loads(path.read_text(encoding="utf-8"))
            book.profiles = {k: VoiceProfile(**v) for k, v in raw.items()}
        else:
            book.profiles = {k: VoiceProfile(**asdict(v)) for k, v in DEFAULT_PROFILES.items()}
            book.save()
        return book

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({k: asdict(v) for k, v in self.profiles.items()}, indent=2),
                             encoding="utf-8")

    def get(self, speaker: str) -> VoiceProfile:
        if speaker in self.profiles:
            return self.profiles[speaker]
        raise KeyError(f"no voice profile for speaker {speaker!r}. Known: {sorted(self.profiles)}. "
                       f"Add one with: python -m src.audio voice-set {speaker} --voice <id>")

    def set(self, profile: VoiceProfile) -> None:
        self.profiles[profile.name] = profile
        self.save()
