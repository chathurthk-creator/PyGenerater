"""Long-form 16:9 narrated story renderer (e.g. CS VAULT · DARK FILES).

Pipeline:  story JSON  →  per-line TTS  →  timeline  →  procedural score + SFX
           →  ducked mix (-14 LUFS / -1 dBTP)  →  noir motion-graphic frames  →  MP4 + SRT
"""
