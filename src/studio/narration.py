"""
Narration via the audio system (src/audio): one voice line per sentence.

Rendering per sentence gives EXACT sentence timings (used for subtitles and
scene lengths) without any speech-recognition model, and lets one sentence be
regenerated on its own. Lines are cached by content in data/audio_cache/.

Each scene's length = its narration + a lead-in (so the visual transition
finishes before the voice starts) + a short tail.
"""

from __future__ import annotations

import json

from src.audio.lines import render_scene_voice
from src.audio.timeline import Episode, Line, Scene as AScene
from src.studio.project import Project
from src.studio.story import split_sentences, voice_chunks

TAIL = 0.7
INTRO_VOICE_AT = 13.8     # cinematic intro: the channel line starts ~1.2 s after the logo hit (12.6 s)
INTRO_MIN = 18.0


def _audio_scene(p: Project, s, first: bool) -> AScene:
    lead = 0.6 if first else p.render.transition + 0.15
    sents = voice_chunks(s.narration, s.quote_speakers, p.narrator_voice)
    lines = [Line(id=f"{s.id}.L{i}", kind="narration", speaker=c["speaker"], text=c["text"],
                  gap_after=(0.32 if c["ends"] else 0.14) + float(s.pauses.get(str(i), 0.0)),
                  speed=s.voice_speed if c["speaker"] == p.narrator_voice else 1.0)
             for i, c in enumerate(sents, 1)]
    # a pause after the LAST sentence holds the scene open (a beat of silence before the next one)
    return AScene(id=s.id, lead_in=lead, tail=TAIL + float(s.pauses.get(str(len(sents)), 0.0)), lines=lines)


def narrate(p: Project, log=print, only_scenes=None) -> dict:
    ep = Episode(id="voice", scenes=[_audio_scene(p, s, i == 0) for i, s in enumerate(p.scenes)])
    total, rendered, cached, warnings = 0.0, 0, 0, []
    for s, asc in zip(p.scenes, ep.scenes):
        force = {ln.id for ln in asc.lines} if only_scenes and s.id in only_scenes else None
        m = render_scene_voice(ep, asc, out_root=p.dir / "audio", only_lines=force,
                               progress=lambda *_: None)
        s.duration = m["length"]
        total += m["length"]
        rendered += m["stats"]["rendered"]
        cached += m["stats"]["cached"]
        warnings += [f"{s.id}: {w}" for w in m["warnings"]]
        log(f"  {s.id}  {m['length']:5.1f}s  ({m['stats']['rendered']} new, {m['stats']['cached']} cached)")
    # voiced channel intro / ending message: their length comes from the voice
    extra = {}
    for kind, text, lead, tail in (("cold", p.render.cold_open_voice, 1.8, 1.6),
                                   ("intro", p.render.intro_voice, 1.9, 1.4), ("outro", p.render.outro_voice, 2.6, 2.4)):
        if not text:
            continue
        cinematic = kind == "intro" and p.render.intro_style == "cinematic"
        if cinematic:      # the line follows the logo hit (12.6 s) after a beat; the intro grows only if it must
            lead, tail = INTRO_VOICE_AT, 1.3
        lines = [Line(id=f"{kind}.L{i}", kind="narration", speaker=p.narrator_voice, text=t, gap_after=0.32)
                 for i, t in enumerate(split_sentences(text), 1)]
        asc = AScene(id=kind, lead_in=lead, tail=tail, lines=lines)
        m = render_scene_voice(Episode(id="voice", scenes=[asc]), asc, out_root=p.dir / "audio",
                               progress=lambda *_: None)
        length = max(INTRO_MIN, m["length"]) if cinematic else m["length"]
        setattr(p.render, f"{kind}_seconds", length)
        extra[f"{kind}_seconds"] = length
        rendered += m["stats"]["rendered"]
        log(f"  {kind:<4} {m['length']:5.1f}s")
    return {**extra, "scenes": len(p.scenes), "narration_seconds": round(total, 1), "lines_rendered": rendered,
            "lines_cached": cached, "warnings": warnings}


def scene_manifest(p: Project, scene_id: str) -> dict:
    return json.loads((p.dir / "audio" / "voice" / scene_id / "voice_manifest.json").read_text(encoding="utf-8"))
