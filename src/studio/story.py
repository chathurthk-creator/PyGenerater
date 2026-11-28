"""
Story generation: concepts → narration script → scene plan (+ visual style),
and the YouTube publishing package. All calls go through the existing
`src.llm.LLM` interface (Gemini / Ollama / FakeLLM in tests).

Prompts carry a [STUDIO:...] marker so tests can route canned responses.
"""

from __future__ import annotations

import math
import re

from src.studio.policy import check_script, disclaimer_for, errors
from src.studio.project import Concept, Project, Scene, SceneSfx, Script, Section, StyleGuide

WORDS_PER_MINUTE = 140          # unhurried cinematic narration

GENRES = {
    "mystery": "a mystery: an unexplained event, clues revealed one by one, a satisfying reveal",
    "suspense": "suspense: a ticking clock, rising stakes, the audience knows more than the hero",
    "sci_fi": "grounded science fiction: one believable 'what if' about near-future technology or space",
    "psychological_thriller": "a psychological thriller: unreliable perception, mounting unease, a twist that reframes everything",
    "event_inspired": "fiction inspired by a real development: the real facts are the backdrop, everything else is invented",
}

_RULES = """\
HARD RULES:
- 100% ORIGINAL fiction. Invent every character, company and place name.
- NEVER use real people (no politicians, celebrities, CEOs, scientists by name).
- NEVER frame it as news or as true: no "breaking news", "true story", "this really happened",
  "officials confirmed", "according to reports".
- Real-world facts may appear ONLY if listed in FACTS below, and only as stated there.
- Suspense, not gore: no graphic violence, self-harm, or sexual content.
- Written to be SPOKEN by one narrator: vivid, sensory, clear. No stage directions, no emojis."""


def _facts_block(p: Project) -> str:
    usable = [f for f in p.inspiration.facts if f.status.value != "unverified"]
    if not usable:
        return "FACTS: (none — the story is fully fictional)"
    return "FACTS (real, may be referenced exactly as written):\n" + "\n".join(
        f"- [{f.id}] {f.text}" for f in usable)


# ── concepts ─────────────────────────────────────────────────────────────────
CONCEPT_PROMPT = """\
[STUDIO:CONCEPT]
You develop original cinematic narrated stories for the YouTube channel CS Vault.
IDEA: {idea}
GENRE: {genre_desc}
LENGTH: about {minutes} minutes of narration.
{facts}
{rules}

Pitch 3 DIFFERENT original concepts. Each needs a strong opening hook (first 10 seconds)
and a twist or reveal that pays off the hook.

Return ONLY this JSON:
{{"concepts": [{{"title": "...", "logline": "one sentence", "hook": "the first line the narrator says",
"twist": "the reveal", "fictional_elements": ["invented things in this story"]}}]}}
"""


def make_concepts(p: Project, llm) -> list[Concept]:
    data = llm.complete_json(CONCEPT_PROMPT.format(
        idea=p.inspiration.idea, genre_desc=GENRES.get(p.genre, p.genre),
        minutes=p.target_minutes, facts=_facts_block(p), rules=_RULES), temperature=1.0).data
    concepts = []
    for i, c in enumerate(data.get("concepts") or [], 1):
        if not str(c.get("title", "")).strip():
            continue
        concepts.append(Concept(id=f"c{i}", title=str(c["title"]).strip(), logline=str(c.get("logline", "")).strip(),
                                hook=str(c.get("hook", "")).strip(), twist=str(c.get("twist", "")).strip(),
                                genre=p.genre, fictional_elements=[str(x) for x in c.get("fictional_elements") or []]))
    if not concepts:
        raise ValueError("the model returned no usable concepts")
    return concepts[:3]


# ── script ───────────────────────────────────────────────────────────────────
SCRIPT_PROMPT = """\
[STUDIO:SCRIPT]
Write the full narration script for this CS Vault story.
TITLE: {title}
LOGLINE: {logline}
OPENING HOOK (use it, or improve it): {hook}
TWIST / REVEAL: {twist}
GENRE: {genre_desc}
{facts}
{rules}

LENGTH: {words} words (±10%) — about {minutes} minutes spoken.
STRUCTURE: cold-open hook (first 2 sentences grab attention) → setup → rising tension →
turning point → climax / reveal → a closing line that lingers (an open question is welcome).
STYLE: mix short punchy sentences with longer flowing ones; present tense; second or third person;
concrete images the audience can SEE; no headings read aloud; no "subscribe" talk inside the story.
{feedback}
Return ONLY this JSON:
{{"title": "...", "hook": "first sentence", "sections": [{{"heading": "short label", "text": "narration paragraph(s)"}}],
"real_facts_used": ["fact ids used, if any"], "fictional_elements": ["invented things"],
"real_people_mentioned": ["names of any REAL people you mentioned — should be empty"]}}
"""


def write_script(p: Project, llm, max_tries: int = 2) -> tuple[Script, list[tuple[str, str]]]:
    c = p.concept()
    if c is None:
        raise ValueError("no concept chosen")
    words = int(p.target_minutes * WORDS_PER_MINUTE)
    feedback = ""
    script, issues = None, []
    for _ in range(max_tries):
        data = llm.complete_json(SCRIPT_PROMPT.format(
            title=c.title, logline=c.logline, hook=c.hook, twist=c.twist,
            genre_desc=GENRES.get(p.genre, p.genre), facts=_facts_block(p), rules=_RULES,
            words=words, minutes=p.target_minutes, feedback=feedback),
            temperature=0.9, max_output_tokens=8192).data
        sections = [Section(heading=str(s.get("heading", "")).strip(), text=str(s.get("text", "")).strip())
                    for s in data.get("sections") or [] if str(s.get("text", "")).strip()]
        if not sections:
            raise ValueError("the model returned an empty script")
        script = Script(title=str(data.get("title") or c.title).strip(), hook=str(data.get("hook", "")).strip(),
                        sections=sections, real_facts_used=[str(x) for x in data.get("real_facts_used") or []],
                        fictional_elements=[str(x) for x in data.get("fictional_elements") or []],
                        disclaimer=disclaimer_for(p))
        issues = check_script(p, script, [str(x) for x in data.get("real_people_mentioned") or []])
        if not errors(issues):
            break
        feedback = "YOUR PREVIOUS DRAFT BROKE THESE RULES — fix them:\n" + "\n".join(f"- {m}" for m in errors(issues))
    return script, issues


# ── scene plan + visual style ────────────────────────────────────────────────
_SENT = re.compile(r"(?:(?<=[.!?…][\"”’)])|(?<=[.!?…]))\s+(?=[\"“‘(]?[A-Z0-9\u0C80-\u0CFF])")  # keeps closing quotes


def split_sentences(text: str) -> list[str]:
    out = []
    for para in re.split(r"\n\s*\n", text.strip()):
        for s in _SENT.split(para.strip()):
            s = " ".join(s.split())
            if s:
                out.append(s)
    return out


def voice_chunks(text: str, quote_speakers: list[str] | None = None, default: str = "narrator") -> list[dict]:
    """Narration split into voice lines: every sentence is a line, and “quoted” passages can be given to another
    voice (ORCA, a transmission…). Quotes assigned to the narrator stay inside the narrator's sentence.
    Returns [{"text", "speaker", "ends"}] where `ends` marks the end of a sentence (used for subtitles/gaps)."""
    if not quote_speakers:
        return [{"text": s, "speaker": default, "ends": True} for s in split_sentences(text)]
    parts, q = re.split(r"(“[^”]*”)", " ".join(text.split())), iter(quote_speakers)
    segs = []
    for part in parts:
        if not part.strip():
            if segs:
                segs[-1][0] += part
            continue
        spk = (next(q, "") or default) if part.startswith("“") else default
        if segs and segs[-1][1] == spk:
            segs[-1][0] += part
        else:
            segs.append([part, spk])
    out = []
    for txt, spk in segs:
        # a character's quoted passage is ONE voice take (natural delivery); the narrator is split per sentence
        for s in ([" ".join(txt.split())] if spk != default else split_sentences(txt.strip())):
            out.append({"text": s, "speaker": spk, "ends": bool(re.search(r"[.!?…][”\"’)]*$", s))})
    return out


MOODS = ("mysterious", "tense", "calm", "emotional", "adventure", "dark", "hopeful")
MOTIONS = ("zoom_in", "zoom_out", "pan_left", "pan_right", "pan_up", "pan_down", "drift")
TRANSITIONS = ("dissolve", "fade_black", "cut", "whip")

SCENES_PROMPT = """\
[STUDIO:SCENES]
You are the director of a narrated cinematic story told with still images, slow camera
moves, music and sound. Split the numbered narration sentences into about {n} scenes
(each scene = consecutive sentences, ~{sec} seconds; together they must cover ALL
sentences 1..{total} in order, no gaps, no overlaps).

For each scene describe ONE striking, filmable still image (what the camera SEES —
setting, light, objects, composition). Prefer atmosphere, places, objects, hands,
silhouettes and backs of figures over close-up faces, so visuals stay consistent.
Also design ONE visual style for the whole film and list recurring elements
(places/objects/characters) with a fixed visual description each.

Allowed moods: {moods}. Allowed motions: {motions}. Allowed transitions: {transitions}.
Sound effect tags are short snake_case words (e.g. whoosh, impact, heartbeat, static,
digital_beep, glitch, wind, thunder, footsteps, door_creak, clock_tick, riser).
Ambience tags: room_tone, wind, rain, city_night, server_room, space_hum, forest_night, ocean.

SENTENCES:
{sentences}

Return ONLY this JSON:
{{"style": {{"look": "...", "palette": "...", "lighting": "...", "camera": "..."}},
"recurring": [{{"name": "...", "description": "fixed visual description"}}],
"scenes": [{{"sentences": [first, last], "visual": "...", "mood": "...", "motion": "...",
"transition": "...", "ambience": "tag or null", "sfx": [{{"tag": "...", "when": "start|middle|end"}}]}}]}}
"""


def plan_scenes(p: Project, llm) -> tuple[list[Scene], StyleGuide]:
    sents = split_sentences(p.script.text)
    total_sec = len(" ".join(sents).split()) / WORDS_PER_MINUTE * 60
    n = max(4, min(24, round(total_sec / 17)))
    data = {}
    try:
        data = llm.complete_json(SCENES_PROMPT.format(
            n=n, sec=round(total_sec / n), total=len(sents), moods=", ".join(MOODS),
            motions=", ".join(MOTIONS), transitions=", ".join(TRANSITIONS),
            sentences="\n".join(f"{i}. {s}" for i, s in enumerate(sents, 1))),
            temperature=0.7, max_output_tokens=8192).data
    except Exception:
        data = {}
    ranges = _valid_ranges([sc.get("sentences") for sc in data.get("scenes") or []], len(sents))
    plans = data.get("scenes") or []
    if ranges is None:                      # model output unusable → even split, keep going
        ranges = _even_ranges(len(sents), n)
        plans = [{} for _ in ranges]
    scenes = []
    for i, (a, b) in enumerate(ranges):
        sp = plans[i] if i < len(plans) else {}
        narration = " ".join(sents[a - 1:b])
        sfx = []
        for fx in sp.get("sfx") or []:
            tag = re.sub(r"[^a-z0-9_]", "", str(fx.get("tag", "")).lower().replace(" ", "_"))
            if tag:
                sfx.append(SceneSfx(tag=tag, at=0.0, when=str(fx.get("when") or "start")))
        scenes.append(Scene(
            id=f"s{i + 1:02d}", index=i, narration=narration,
            visual=str(sp.get("visual") or narration)[:600],
            mood=_pick(sp.get("mood"), MOODS, "mysterious"),
            motion=_pick(sp.get("motion"), MOTIONS, MOTIONS[i % len(MOTIONS)]),
            transition=_pick(sp.get("transition"), TRANSITIONS, "dissolve"),
            ambience=(str(sp["ambience"]).strip() if sp.get("ambience") not in (None, "", "null") else None),
            sfx=sfx))
    st = data.get("style") or {}
    style = StyleGuide(**{k: str(v) for k, v in st.items() if k in ("look", "palette", "lighting", "camera") and v},
                       recurring=[{"name": str(r.get("name", "")), "description": str(r.get("description", ""))}
                                  for r in data.get("recurring") or [] if r.get("name")])
    return scenes, style


def _pick(v, allowed, default):
    v = str(v or "").strip().lower()
    return v if v in allowed else default


def _valid_ranges(raw, total):
    try:
        rs = [(int(r[0]), int(r[1])) for r in raw]
    except Exception:
        return None
    if not rs or rs[0][0] != 1 or rs[-1][1] != total:
        return None
    for (a, b), (c, _) in zip(rs, rs[1:]):
        if c != b + 1:
            return None
    if any(a > b for a, b in rs):
        return None
    return rs


def _even_ranges(total: int, n: int):
    n = max(1, min(n, total))
    size = math.ceil(total / n)
    return [(i + 1, min(total, i + size)) for i in range(0, total, size)]


# ── image prompts (deterministic) ────────────────────────────────────────────
def build_prompt(p: Project, sc: Scene) -> tuple[str, str]:
    s = p.style
    rec = [r for r in s.recurring if r.get("name") and r["name"].lower() in (sc.visual + sc.narration).lower()]
    rec_txt = " ".join(f"{r['name']}: {r['description']}." for r in rec)
    prompt = (f"Cinematic film still from a high-budget feature film, {s.look}. {sc.visual.rstrip('.')}. "
              f"{rec_txt} Lighting: {s.lighting}. Color palette: {s.palette}. Shot on {s.camera}. "
              f"Photorealistic, rich fine detail, atmospheric depth, deep shadows, dramatic composition with a clear "
              f"focal point. Widescreen 16:9 aspect ratio. No text, no letters, no captions, no watermark, no logo.")
    return " ".join(prompt.split()), s.negative


# ── publishing package ───────────────────────────────────────────────────────
PACKAGE_PROMPT = """\
[STUDIO:PACKAGE]
Create the YouTube package for this original fictional narrated story.
TITLE: {title}
GENRE: {genre}
SCRIPT (excerpt): {excerpt}
SCENES (id: visual): {scenes}
Rules: never claim the story is real or news; no clickbait lies; titles under 70 characters;
honest curiosity. The description must be 2 short paragraphs that tease the story.

Return ONLY this JSON:
{{"titles": ["5 options"], "description": "...", "tags": ["10-15 tags"],
"thumbnail_text": "2-4 words", "thumbnail_scene": "scene id with the strongest image",
"shorts_ideas": ["3 ideas for 30-50s vertical Shorts cut from this story"]}}
"""


def write_package(p: Project, llm) -> dict:
    data = llm.complete_json(PACKAGE_PROMPT.format(
        title=p.script.title, genre=p.genre, excerpt=p.script.text[:1500],
        scenes="; ".join(f"{s.id}: {s.visual[:80]}" for s in p.scenes)), temperature=0.8).data
    return data
