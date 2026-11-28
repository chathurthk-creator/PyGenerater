"""
Publishing package (no upload in Phase 1): titles, description, tags,
16:9 thumbnail, Shorts ideas — written to projects/<slug>/publish/.

The description always ends with the fiction notice, the real-world sources
(if the story was event-inspired), music/SFX credits, and an AI-assistance
note, so viewers can always tell fact from fiction.
"""

from __future__ import annotations

import json
import textwrap

from src.studio.policy import NEWS_FRAMING, _hits
from src.studio.project import Project


def build_description(p: Project, teaser: str) -> str:
    parts = [teaser.strip(), "", f"⚠️ {p.script.disclaimer}"]
    used = set(p.script.real_facts_used)
    facts = [f for f in p.inspiration.facts if f.id in used]
    if facts:
        srcs = {s.id: s for s in p.inspiration.sources}
        parts += ["", "Real-world background (the story itself is fiction):"]
        for f in facts:
            links = ", ".join(srcs[i].url for i in f.source_ids if i in srcs)
            parts.append(f"• {f.text} ({f.status.value}{'; ' + links if links else ''})")
    credits = []
    mix = p.dir / "audio" / "mix.json"
    if mix.exists():
        credits = json.loads(mix.read_text(encoding="utf-8")).get("credits", [])
    if credits:
        parts += ["", "Music & sound:"] + [f"• {c}" for c in credits]
    parts += ["", "Narration, visuals and editing were produced with AI-assisted tools and reviewed by the CS Vault team."]
    return "\n".join(parts).strip()


def make_thumbnail(p: Project, scene_id: str | None, text: str) -> str | None:
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
    from src.studio.render import _cover
    from src.utils import get_font
    sc = next((s for s in p.scenes if s.id == scene_id), None) or (p.scenes[0] if p.scenes else None)
    if sc is None or not sc.image.path:
        return None
    W, H = 1280, 720
    img = _cover(Image.open(p.dir / sc.image.path).convert("RGB"), W, H)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    img = ImageEnhance.Color(img).enhance(1.1)
    # darken the left side for the text
    shade = Image.linear_gradient("L").rotate(90).resize((W, H))
    img = Image.composite(img, Image.new("RGB", (W, H), (0, 0, 0)), shade.point(lambda v: int(90 + v * 0.65)))
    d = ImageDraw.Draw(img)
    font = get_font(96, bold=True)
    lines = textwrap.wrap(text.upper(), 14)[:3]
    y = H // 2 - len(lines) * 55
    for ln in lines:
        d.text((70, y), ln, font=font, fill=(245, 240, 230), stroke_width=6, stroke_fill=(10, 10, 14))
        y += 110
    from src.audio.settings import BASE_DIR
    if p.render.emblem_image and (BASE_DIR / p.render.emblem_image).exists():
        em = Image.open(BASE_DIR / p.render.emblem_image).convert("RGBA")
        em = em.resize((round(em.width * 120 / em.height), 120), Image.LANCZOS)
        img.paste(em, (W - em.width - 28, 24), em)
    out = p.path("publish", "thumbnail.jpg")
    img.save(out, "JPEG", quality=92)
    return f"publish/{out.name}"


def build_package(p: Project, llm) -> dict:
    from src.studio.story import write_package
    data = write_package(p, llm)
    titles = [t.strip() for t in data.get("titles") or [] if t.strip()][:5] or [p.script.title]
    flagged = [t for t in titles if _hits(t, NEWS_FRAMING)]
    titles = [t for t in titles if t not in flagged] or [p.script.title]
    pub = p.publish
    pub.titles = titles
    pub.description = build_description(p, str(data.get("description") or ""))
    pub.tags = [t.strip().lstrip("#") for t in data.get("tags") or [] if t.strip()][:15]
    pub.thumbnail_text = str(data.get("thumbnail_text") or p.script.title)[:40]
    pub.thumbnail_scene = str(data.get("thumbnail_scene") or (p.scenes[0].id if p.scenes else ""))
    pub.shorts_ideas = [str(s) for s in data.get("shorts_ideas") or []][:5]
    pub.thumbnail_path = make_thumbnail(p, pub.thumbnail_scene, pub.thumbnail_text)
    pub.synthetic_disclosure, pub.made_for_kids = True, False
    pub.approved = False
    meta = {"titles": pub.titles, "description": pub.description, "tags": pub.tags,
            "thumbnail": pub.thumbnail_path, "shorts_ideas": pub.shorts_ideas,
            "youtube_settings": {"made_for_kids": False, "altered_or_synthetic_content": True,
                                 "captions_file": "render/subtitles.srt"}}
    p.path("publish", "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    p.path("publish", "description.txt").write_text(pub.description, encoding="utf-8")
    return {"titles": len(pub.titles), "tags": len(pub.tags), "thumbnail": pub.thumbnail_path,
            "flagged_titles_removed": flagged}
