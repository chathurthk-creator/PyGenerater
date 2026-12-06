#!/usr/bin/env python3
"""
Licence register, credits, YouTube description and thumbnail for the review cut.
  python3 package.py <voice>
Writes: LICENCE_REGISTER.csv, CREDITS.md, delivery/YOUTUBE_DESCRIPTION.md, delivery/thumbnail_1280x720.jpg
"""
import csv, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
LOGO = os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png")
FIELDS = ["asset_id", "type", "scene", "file", "category", "title", "source_page", "download_url", "creator", "date", "licence",
          "licence_url", "commercial_use", "attribution_required", "restrictions", "content_id", "on_screen_label", "used_in_cut"]


def extra_rows(voice):
    own = dict(commercial_use="yes", attribution_required="no", restrictions="none", content_id="none (original work, not registered)")
    rows = [
        dict(asset_id="score", type="music (original)", scene="all", file=f"render/audio/MUSIC_{voice}.wav", category="original",
             title="Original score for this film (synthesised in code: tools/score.py)", source_page="tools/score.py", download_url="n/a (generated)",
             creator="CS VAULT (generated for this film)", date="2026", licence="Owned by CS VAULT (original)", licence_url="", on_screen_label="", **own),
        dict(asset_id="sfx", type="sound effects (original)", scene="S01, S21", file=f"render/audio/SFX_{voice}.wav", category="original",
             title="Wind and distant bell, synthesised in code (tools/score.py)", source_page="tools/score.py", download_url="n/a (generated)",
             creator="CS VAULT (generated for this film)", date="2026", licence="Owned by CS VAULT (original)", licence_url="", on_screen_label="", **own),
        dict(asset_id="narration_04", type="narration (AI voice)", scene="all", file="narration/hm_omega/", category="original",
             title="Narration, draft 2 script, Kokoro-82M voice hm_omega (audition 04)", source_page="https://huggingface.co/hexgrad/Kokoro-82M",
             download_url="n/a (generated offline)", creator="Script: CS VAULT; voice model: Kokoro-82M (hexgrad)", date="2026",
             licence="Kokoro-82M model weights: Apache-2.0; generated audio owned by CS VAULT", licence_url="https://www.apache.org/licenses/LICENSE-2.0",
             commercial_use="yes", attribution_required="no (credited anyway)", restrictions="none", content_id="none", on_screen_label=""),
        dict(asset_id="narration_03", type="narration (AI voice, alternative)", scene="all", file="narration/bm_fable/", category="original",
             title="Narration, draft 2 script, Kokoro-82M voice bm_fable (audition 03)", source_page="https://huggingface.co/hexgrad/Kokoro-82M",
             download_url="n/a (generated offline)", creator="Script: CS VAULT; voice model: Kokoro-82M (hexgrad)", date="2026",
             licence="Kokoro-82M model weights: Apache-2.0; generated audio owned by CS VAULT", licence_url="https://www.apache.org/licenses/LICENSE-2.0",
             commercial_use="yes", attribution_required="no (credited anyway)", restrictions="none", content_id="none", on_screen_label=""),
        dict(asset_id="logo_sting", type="branding (existing)", scene="not used", file="docs/cs-vault/channel/branding/CS_Vault_logo_sting_4s.mp4",
             category="channel", title="CS VAULT logo sting (existing channel asset, unchanged)", source_page="channel branding", download_url="n/a",
             creator="CS VAULT", date="", licence="Channel's own branding", licence_url="", on_screen_label="",
             used_in_cut="no (replaced by the animated logo built from the official logo frame)", **own),
        dict(asset_id="logo_animation", type="branding animation (original)", scene="opening 0:00-0:04.6; outro", file="tools/brand.py",
             category="original", title="Animated CS VAULT logo: the official logo frame with light, glow, sweep and camera animation (design unchanged)",
             source_page="tools/brand.py", download_url="n/a (generated)", creator="CS VAULT", date="2026", licence="Channel's own branding; animation code owned by CS VAULT",
             licence_url="", on_screen_label="", **own),
        dict(asset_id="sound_design", type="sound design (original)", scene="logo, headphones card, series card, chapter cards",
             file=f"render/audio/DESIGN_{voice}.wav", category="original", title="Whooshes, sub impacts, shimmer, typing clicks, headphone cue: synthesised in code (tools/score.py)",
             source_page="tools/score.py", download_url="n/a (generated)", creator="CS VAULT (generated for this film)", date="2026",
             licence="Owned by CS VAULT (original)", licence_url="", on_screen_label="", **own),
        dict(asset_id="logo_frame", type="branding (existing)", scene="animated logo (opening and outro), thumbnail",
             file="docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png", category="channel",
             title="CS VAULT logo frame (existing channel asset, unchanged)", source_page="channel branding", download_url="n/a", creator="CS VAULT",
             date="", licence="Channel's own branding", licence_url="", on_screen_label="", **own),
        dict(asset_id="terrain", type="map data", scene="S02, S05, S10, S17, S20", file="assets/graphics/relief_*.png", category="data",
             title="Terrain Tiles (elevation), used to draw the relief maps", source_page="https://registry.opendata.aws/terrain-tiles/",
             download_url="https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png",
             creator="Mapzen / Linux Foundation; includes SRTM (NASA), ETOPO1 and other sources", date="",
             licence="Open data; attribution required (see tilezen/joerd attribution.md)",
             licence_url="https://github.com/tilezen/joerd/blob/master/docs/attribution.md", commercial_use="yes", attribution_required="yes",
             restrictions="credit the data sources", content_id="none", on_screen_label="Illustration · relief from open elevation data (AWS Terrain Tiles / SRTM)"),
        dict(asset_id="graphics", type="graphics (original)", scene="all", file="tools/render.py", category="original",
             title="Chapter cards, quote cards, timeline bar, counters, schematic and area graphics, drawn in code", source_page="tools/render.py",
             download_url="n/a (generated)", creator="CS VAULT", date="2026", licence="Owned by CS VAULT (original)", licence_url="", on_screen_label="Illustration / Schematic", **own),
    ]
    return rows


def write_register(voice):
    imgs = json.load(open(os.path.join(ROOT, "assets", "images_register.json")))
    used = {sh["a"] for sh in json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))["shots"]}
    for r in imgs:
        r["used_in_cut"] = "yes" if r["asset_id"] in used else "no (downloaded, not in this cut)"
    rows = imgs + [dict({"used_in_cut": "yes"}, **r) for r in extra_rows(voice)]
    with open(os.path.join(ROOT, "LICENCE_REGISTER.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    return [r for r in imgs if r["used_in_cut"] == "yes"]


def credits(imgs):
    arch = [r for r in imgs if r["category"] == "archive"]
    pres = [r for r in imgs if r["category"] == "present"]
    L = ["# Credits: *Before the Hill Stations* (review cut)", "",
         "**Narration:** AI voice (Kokoro-82M, Apache-2.0). Script by CS VAULT (draft 2, pending community review).",
         "**Music and sound design:** original, made for this film.", "",
         "**Key sources:** G. Cederlöf, \"The Toda Tiger: debates on custom, utility and rights in nature, South India 1820–1843\", *Environment and History* 8:3 (2002); "
         "V. Ramesh et al., *Global Change Biology* (2025), doi:10.1111/gcb.70358; W. H. R. Rivers, *The Todas* (1906); H. B. Grigg, *A Manual of the Nīlagiri District* (1880); "
         "B. L. Rice, *Epigraphia Carnatica* Vol. IV (1898); Mongabay India (2019, 2025).", "",
         "**Map data:** Terrain Tiles (Mapzen / AWS Open Data), including SRTM (NASA).", "",
         "## Archive images (public domain / CC0)", ""]
    for r in arch:
        L.append(f"- {r['on_screen_label'].replace('Archive · ', '')}. {r['licence']}. {r['source_page']}")
    L += ["", "## Present-day photographs", ""]
    for r in pres:
        L.append(f"- {r['on_screen_label'].replace('Present day · ', '')}: photo by {r['creator'] or 'unknown'}, {r['licence']}"
                 f"{' (' + r['licence_url'] + ')' if r.get('licence_url') else ''}, via Wikimedia Commons, {r['source_page']}")
    L += ["", "Scenes marked **Illustration** or **Schematic** are designed graphics, not historical documents. No AI-generated (\"Recreation\") scenes are used in this cut.", ""]
    open(os.path.join(ROOT, "CREDITS.md"), "w").write("\n".join(L))
    return L


def description(voice, imgs):
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    ch_names = ["Cold open", "Todamala", "Surveyors and Smugglers", "Users, Not Owners", "Kandelmund", "The Word “Privilege”", "The Map", "Close"]
    stamps = []
    for c in tl["chapters"]:
        t = 0 if c["ch"] == 0 else c["t0"]
        stamps.append(f"{int(t//60)}:{int(t%60):02d} {ch_names[c['ch']]}")
    pres = [r for r in imgs if r["category"] == "present"]
    D = ["# YouTube description (DRAFT: do not publish until the script is locked and the community review is complete)", "",
         "**Title (working):** The Land They Refused to Sell | The Forgotten Mystery of the Nilgiris", "",
         "**Series:** CS VAULT DARK FILES · Episode 01", "",
         "In 1836, twenty-six Toda men put their marks on a paper handing over land where a British cantonment already stood. "
         "In 1837, others of their community refused the money, in writing. In 1840 the land was ceded for 150 rupees a year. "
         "This is the documented story of the people of the Nilgiri plateau before the hill station, and of one word that decided what they could keep.", "",
         "Chapters", *stamps, "",
         "Sources", "- G. Cederlöf, Environment and History 8:3 (2002)", "- V. Ramesh et al., Global Change Biology (2025), doi:10.1111/gcb.70358",
         "- W. H. R. Rivers, The Todas (1906)", "- H. B. Grigg, A Manual of the Nīlagiri District (1880)", "- B. L. Rice, Epigraphia Carnatica Vol. IV (1898)",
         "- Mongabay India (16 May 2019; 19 Aug 2025)", "",
         "Archive images: public domain and CC0 collections (Rijksmuseum, British Library, Leiden University Library / KITLV, Yale Center for British Art, "
         "Internet Archive scans), via Wikimedia Commons and the Internet Archive.",
         "Present-day photographs (Creative Commons Attribution):"]
    for r in pres:
        if r["licence"].upper().startswith("CC BY"):
            D.append(f"- {r['on_screen_label'].replace('Present day · ', '')}: {r['creator']}, {r['licence']}")
    D += ["Map data: Terrain Tiles (Mapzen / AWS Open Data; SRTM, NASA).",
          "Narration: AI voice. Music, sound design and the CS VAULT logo animation: original.",
          "Scenes marked Illustration or Schematic are designed graphics, not historical documents.", "",
          "Community review: [to be completed; credit as the reviewers prefer]."]
    os.makedirs(os.path.join(ROOT, "delivery"), exist_ok=True)
    open(os.path.join(ROOT, "delivery", "YOUTUBE_DESCRIPTION.md"), "w").write("\n".join(D) + "\n")


def logo(width):
    src = Image.open(LOGO).convert("RGB").crop((330, 0, 1590, 860))
    arr = np.asarray(src, dtype=np.float32)
    alpha = np.clip((arr.max(axis=2) - 38) / 70, 0, 1) ** 1.2
    yy, xx = np.mgrid[0:src.size[1], 0:src.size[0]]
    edge = np.clip(np.minimum.reduce([xx, src.size[0] - 1 - xx, yy, src.size[1] - 1 - yy]) / 60.0, 0, 1)
    src.putalpha(Image.fromarray((alpha * edge * 255).astype(np.uint8)))
    return src.resize((width, round(width * src.size[1] / src.size[0])), Image.LANCZOS)


def thumbnail(imgs):
    reg = {r["asset_id"]: r for r in imgs}
    if "kandelmund_1837" not in reg:
        print("thumbnail skipped: Kandelmund plate not downloaded"); return
    im = Image.open(os.path.join(ROOT, reg["kandelmund_1837"]["file"])).convert("RGB")
    W, H = 1280, 720
    s = max(W / im.width, H / im.height) * 1.12
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0 = int(im.width * 0.08); y0 = int((im.height - H) * 0.55)
    im = im.crop((x0, y0, x0 + W, y0 + H))
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    shade = np.clip(1.05 - (xx / W) * 0.75, 0.25, 1.0)[..., None]     # darker on the right for text
    a = a * 0.92 * (1 - 0.55 * (1 - shade))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf", 104)
    f2 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 40)
    for txt, y, f, col in (("WHO OWNS", 210, f1, (240, 232, 214)), ("A HILL?", 320, f1, (240, 232, 214)),
                           ("THE NILGIRIS · 1836–1843", 455, f2, (214, 176, 92))):
        d.text((W - 60, y), txt, font=f, fill=col, anchor="ra", stroke_width=5, stroke_fill=(8, 8, 8))
    # series tag, small, top right: the identity without competing with the question
    f3 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 22)
    x = W - 60; tag = "CS VAULT DARK FILES  ·  EPISODE 01"
    d.text((x, 52), tag, font=f3, fill=(214, 176, 92), anchor="ra", stroke_width=3, stroke_fill=(8, 8, 8))
    lg = logo(190)
    im = im.convert("RGBA"); im.alpha_composite(lg, (24, 16))
    d = ImageDraw.Draw(im)
    d.text((24, H - 34), "Archive: R. Barron, ‘Kandelmund’, 1837 (public domain)", font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 18),
           fill=(220, 210, 190), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
    os.makedirs(os.path.join(ROOT, "delivery"), exist_ok=True)
    im.convert("RGB").save(os.path.join(ROOT, "delivery", "thumbnail_1280x720.jpg"), quality=92)
    print("thumbnail written")


if __name__ == "__main__":
    v = sys.argv[1] if len(sys.argv) > 1 else "hm_omega"
    imgs = write_register(v)
    credits(imgs); description(v, imgs); thumbnail(imgs)
    print("register, credits, description written")
