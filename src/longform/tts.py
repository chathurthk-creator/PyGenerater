"""Per-line narration with edge-tts (free neural voices, word timestamps).

Each line is synthesised once and cached by a hash of (voice, rate, pitch, text),
so re-renders cost no network calls.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import ssl
import subprocess
from pathlib import Path

import numpy as np

SR = 48_000
_TICKS = 10_000_000


def _ssl_ctx() -> ssl.SSLContext | None:
    """Honour a custom CA bundle (corporate / sandbox proxies)."""
    for key in ("SSL_CERT_FILE", "REQUESTS_CA_BUNDLE"):
        path = os.environ.get(key)
        if path and Path(path).exists():
            return ssl.create_default_context(cafile=path)
    if Path("/root/.ccr/ca-bundle.crt").exists():
        return ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    return None


def synth(text: str, out_mp3: Path, voice: str, rate: str, pitch: str) -> list[dict]:
    import edge_tts
    import edge_tts.communicate as ec

    ctx = _ssl_ctx()
    if ctx is not None:
        ec.SSL_CTX = ctx
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

    async def run() -> list[dict]:
        comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch,
                                    boundary="WordBoundary", proxy=proxy)
        words: list[dict] = []
        with open(out_mp3, "wb") as fh:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    fh.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    s = chunk["offset"] / _TICKS
                    words.append({"text": chunk["text"], "start": s,
                                  "end": s + chunk["duration"] / _TICKS})
        return words

    for attempt in range(4):
        try:
            return asyncio.run(run())
        except Exception:
            if attempt == 3:
                raise
            import time
            time.sleep(2 * (attempt + 1))
    return []


def decode(path: Path) -> np.ndarray:
    """Decode any audio file to mono float32 at SR."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
        check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def trim_silence(x: np.ndarray, thresh: float = 0.004) -> tuple[np.ndarray, float]:
    """Trim leading/trailing silence; return (audio, seconds trimmed from the start)."""
    idx = np.where(np.abs(x) > thresh)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(idx[0] - int(0.02 * SR), 0)
    b = min(idx[-1] + int(0.08 * SR), len(x))
    return x[a:b], a / SR


def line_audio(text: str, cache_dir: Path, voice: str, rate: str, pitch: str):
    """Return (mono float32 audio, word timings relative to the trimmed audio)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(f"{voice}|{rate}|{pitch}|{text}".encode()).hexdigest()[:16]
    mp3, js = cache_dir / f"{key}.mp3", cache_dir / f"{key}.json"
    if not (mp3.exists() and js.exists() and mp3.stat().st_size > 0):
        words = synth(text, mp3, voice, rate, pitch)
        js.write_text(json.dumps(words))
    words = json.loads(js.read_text())
    audio, cut = trim_silence(decode(mp3))
    words = [{**w, "start": max(w["start"] - cut, 0), "end": max(w["end"] - cut, 0)} for w in words]
    return audio, words
