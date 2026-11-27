"""
Kokoro-82M (ONNX) — the default voice engine.

Free, Apache-2.0, runs locally on CPU (no GPU needed). Model weights are
downloaded once from Hugging Face into data/models/kokoro/ and reused offline.
Voices are downloaded on first use, one small file (~0.5 MB) each.

Voice naming: first letter = language, second = gender.
  a* American English · b* British English · h* Hindi · (f = female, m = male)
"""

from __future__ import annotations

import threading
import urllib.request
from pathlib import Path

import numpy as np

from src.audio import settings
from src.audio.engines.base import Synth

# Curated starter set (all from the same Apache-2.0 release).
VOICES = [
    "am_michael", "am_fenrir", "am_puck", "am_adam", "am_liam", "am_eric", "am_onyx",
    "af_heart", "af_bella", "af_nicole", "af_sarah", "af_sky",
    "bm_george", "bm_lewis", "bf_emma", "bf_isabella",
    "hm_omega", "hm_psi", "hf_alpha", "hf_beta",
]
_LANG = {"a": "en-us", "b": "en-gb", "h": "hi"}
_MODEL_FILE = {"quantized": "onnx/model_quantized.onnx", "fp32": "onnx/model.onnx"}


def _download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as r, open(tmp, "wb") as fh:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
    tmp.replace(dest)


class KokoroEngine:
    name = "kokoro"
    cost = "local-free"
    local = True
    license = "Apache-2.0"
    description = "Kokoro-82M neural TTS (ONNX). High quality, consistent voices, fast on CPU."

    def __init__(self, variant: str | None = None, models_dir: Path | None = None):
        self.variant = variant or settings.KOKORO_VARIANT
        self.dir = (models_dir or settings.MODELS_DIR) / "kokoro"
        self.version = f"kokoro-v1.0-{self.variant}"
        self._kokoro = None
        self._loaded_voices: set[str] = set()
        self._lock = threading.Lock()

    # ── setup ────────────────────────────────────────────────────────────────
    @property
    def model_path(self) -> Path:
        return self.dir / Path(_MODEL_FILE[self.variant]).name

    def available(self) -> tuple[bool, str]:
        try:
            import kokoro_onnx  # noqa: F401
        except Exception:
            return False, "package not installed: pip install -r requirements-audio.txt"
        if not self.model_path.exists():
            return False, f"model not downloaded yet (run: python -m src.audio setup) → {self.model_path}"
        return True, ""

    def voices(self) -> list[str]:
        return list(VOICES)

    def ensure_model(self) -> Path:
        if not self.model_path.exists():
            url = f"{settings.HF_BASE}/{settings.KOKORO_REPO}/resolve/main/{_MODEL_FILE[self.variant]}"
            _download(url, self.model_path)
        return self.model_path

    def ensure_voice(self, voice: str) -> Path:
        if voice not in VOICES and not (self.dir / "voices" / f"{voice}.bin").exists():
            raise ValueError(f"unknown Kokoro voice {voice!r}")
        p = self.dir / "voices" / f"{voice}.bin"
        if not p.exists():
            _download(f"{settings.HF_BASE}/{settings.KOKORO_REPO}/resolve/main/voices/{voice}.bin", p)
        return p

    def _voices_npz(self, voices: set[str]) -> Path:
        npz = self.dir / "voices.npz"
        arrays = {v: np.fromfile(self.ensure_voice(v), dtype=np.float32).reshape(-1, 1, 256)
                  for v in sorted(voices)}
        np.savez(npz, **arrays)
        return npz

    def _load(self, voice: str):
        with self._lock:
            if self._kokoro is not None and voice in self._loaded_voices:
                return self._kokoro
            from kokoro_onnx import Kokoro
            self.ensure_model()
            wanted = self._loaded_voices | {voice}
            self._kokoro = Kokoro(str(self.model_path), str(self._voices_npz(wanted)))
            self._loaded_voices = wanted
            return self._kokoro

    # ── synthesis ────────────────────────────────────────────────────────────
    def synthesize(self, text: str, voice: str, *, speed: float = 1.0, lang: str | None = None) -> Synth:
        k = self._load(voice)
        lang = lang or _LANG.get(voice[:1], "en-us")
        speed = float(min(2.0, max(0.5, speed)))
        audio, sr = k.create(text, voice=voice, speed=speed, lang=lang)
        return Synth(np.asarray(audio, dtype=np.float32), int(sr))
