"""Audio-system settings. Independent of src/config.py on purpose (keeps the new
system separate), but follows the same env-var + project-relative layout."""

from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def _dir(env: str, default: str) -> Path:
    p = Path(os.getenv(env, str(BASE_DIR / default)))
    p.mkdir(parents=True, exist_ok=True)
    return p


# Downloaded model weights (git-ignored).
MODELS_DIR = _dir("AUDIO_MODELS_DIR", "data/models")
# Rendered-line cache keyed by content hash (git-ignored).
CACHE_DIR = _dir("AUDIO_CACHE_DIR", "data/audio_cache")
# Per-episode outputs: lines, stems, manifests.
OUTPUT_DIR = _dir("AUDIO_OUTPUT_DIR", "generated/audio_episodes")

# Default TTS engine for new projects: free, local, CPU.
DEFAULT_ENGINE = os.getenv("AUDIO_TTS_ENGINE", "kokoro")
# Kokoro model variant: "quantized" (~90 MB, fastest on CPU) or "fp32" (~325 MB).
KOKORO_VARIANT = os.getenv("KOKORO_VARIANT", "quantized")
KOKORO_REPO = "onnx-community/Kokoro-82M-v1.0-ONNX"          # Apache-2.0
HF_BASE = os.getenv("HF_ENDPOINT", "https://huggingface.co")
