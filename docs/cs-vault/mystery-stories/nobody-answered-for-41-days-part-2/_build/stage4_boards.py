"""Stage 4 reference preparation: copy the Part 1 source frames to attach in ChatGPT, and draw one
preview board per Part 2 reference (layout and continuity guide, NOT the final image).

Usage: python3 _build/stage4_boards.py <path to Part 1 'video/assets' folder>
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "stage4"
SRC_OUT = OUT / "part1_sources"
PREV = OUT / "previews"

AMBER = (242, 163, 58)
BURNT = (196, 92, 38)
ICE = (205, 222, 238)
INK = (16, 18, 22)
PANEL = (28, 31, 37)
TEXT = (226, 228, 232)
DIM = (150, 156, 166)
COLD = (170, 205, 255)

F = "/usr/share/fonts/opentype/inter/"


def font(name, size):
    try:
        return ImageFont.truetype(F + name, size)
    except OSError:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)


H1 = font("InterDisplay-SemiBold.otf", 40)
H2 = font("Inter-SemiBold.otf", 22)
BODY = font("Inter-Regular.otf", 19)
SMALL = font("Inter-Regular.otf", 16)
TAG = font("Inter-SemiBold.otf", 16)

# Part 1 frames each reference must match (copied so they can be attached in ChatGPT)
SOURCES = {
    "REF_RECORDER": ["references/REF_MERIDIAN.webp", "references/REF_HALO.webp", "images/S01.webp", "images/S08.webp"],
    "REF_MEERA_PHOTO": ["references/REF_IRA.webp", "images/S28.webp", "images/S17.webp"],
    "REF_WALL": ["images/S28.webp", "images/S14.webp", "images/S19.webp", "references/REF_MERIDIAN.webp"],
    "REF_HORIZON": ["references/REF_MERIDIAN.webp", "images/S03.webp", "images/S04.webp", "images/S27.webp"],
}
CAPTION = {
    "REF_MERIDIAN.webp": "REF_MERIDIAN · station design", "REF_HALO.webp": "REF_HALO · ring + screens",
    "REF_IRA.webp": "REF_IRA · skin tone, bracelet", "S01.webp": "S01 · console nook + desk",
    "S08.webp": "S08 · desk, cabinets, floor", "S28.webp": "S28 · wall master (hand to remove)",
    "S14.webp": "S14 · same wall, wider", "S19.webp": "S19 · bunk room context",
    "S17.webp": "S17 · the bracelet thread", "S03.webp": "S03 · canonical exterior",
    "S04.webp": "S04 · dish + Earth point", "S27.webp": "S27 · galley window view (P54)",
}


def board(name, title, subtitle, sources, src_dir, draw_guide, palette, rules, captions=None):
    im = Image.new("RGB", (1920, 1080), INK)
    d = ImageDraw.Draw(im)
    d.text((40, 26), title, font=H1, fill=TEXT)
    d.text((40, 76), subtitle, font=SMALL, fill=AMBER)
    d.text((40, 118), "PART 1 SOURCES · attach these in ChatGPT", font=TAG, fill=DIM)
    for k, rel in enumerate(sources[:4]):
        th = Image.open(src_dir / rel).convert("RGB")
        th = th.resize((350, int(th.height * 350 / th.width)))
        th = th.crop((0, 0, 350, min(th.height, 197)))
        x, y = 40 + (k % 2) * 370, 146 + (k // 2) * 250
        im.paste(th, (x, y))
        d.text((x, y + th.height + 6), (captions or {}).get(Path(rel).name, CAPTION[Path(rel).name]), font=SMALL, fill=TEXT)
    gx, gy, gw, gh = 800, 118, 1080, 608
    d.text((gx, gy), "LAYOUT GUIDE · not the final image", font=TAG, fill=DIM)
    guide = Image.new("RGB", (gw, gh - 28), PANEL)
    draw_guide(guide, src_dir)
    im.paste(guide, (gx, gy + 28))
    d.rectangle((gx, gy + 28, gx + gw - 1, gy + gh - 1), outline=(70, 74, 82))
    d.text((40, 660), "PALETTE", font=TAG, fill=DIM)
    for k, (rgb, lab) in enumerate(palette):
        x = 40 + k * 120
        d.rectangle((x, 688, x + 100, 728), fill=rgb, outline=(80, 80, 80))
        d.text((x, 734), lab, font=SMALL, fill=TEXT)
    d.text((40, 780), "MUST MATCH / MUST AVOID", font=TAG, fill=DIM)
    y = 806
    for r in rules:
        d.text((40, y), "•  " + r, font=BODY, fill=TEXT)
        y += 30
    d.text((1880, 1050), "CS VAULT ORIGINALS · Part 2 · Stage 4 reference prep", font=SMALL, fill=DIM, anchor="rs")
    im.save(PREV / f"{name}_preview.png")


def label(d, xy, text, fill=TEXT, anchor="la"):
    x0, y0, x1, y1 = d.textbbox(xy, text, font=SMALL, anchor=anchor)
    d.rectangle((x0 - 5, y0 - 3, x1 + 5, y1 + 4), fill=(12, 13, 16))
    d.text(xy, text, font=SMALL, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- guides
def guide_recorder(g, _):
    d = ImageDraw.Draw(g)
    W, H = g.size
    # panel 1: product view (3/4)
    d.rectangle((0, 0, 620, H), fill=(36, 38, 44))
    label(d, (16, 12), "1 · PRODUCT VIEW (front three-quarter)", DIM)
    fx, fy, fw, fh, dx, dy = 110, 190, 360, 200, 90, -60
    d.polygon([(fx, fy), (fx + dx, fy + dy), (fx + fw + dx, fy + dy), (fx + fw, fy)], fill=(40, 40, 42), outline=(95, 95, 100))
    d.polygon([(fx + fw, fy), (fx + fw + dx, fy + dy), (fx + fw + dx, fy + fh + dy), (fx + fw, fy + fh)], fill=(24, 24, 26), outline=(95, 95, 100))
    d.rectangle((fx, fy, fx + fw, fy + fh), fill=(20, 20, 22), outline=(110, 110, 116), width=2)
    for i in range(9):  # hazard stripes along the bottom front edge
        x0 = fx + 8 + i * 40
        d.polygon([(x0, fy + fh - 6), (x0 + 18, fy + fh - 6), (x0 + 38, fy + fh - 44), (x0 + 20, fy + fh - 44)], fill=BURNT)
    d.rectangle((fx + 30, fy + 30, fx + 150, fy + 80), fill=(150, 168, 150))
    for i in range(3):
        d.rectangle((fx + 42, fy + 40 + i * 13, fx + 42 + (90 - i * 25), fy + 46 + i * 13), fill=(90, 110, 92))
    d.ellipse((fx + 250, fy + 40, fx + 310, fy + 100), fill=(50, 50, 54), outline=(120, 120, 126), width=3)
    d.ellipse((fx + 258, fy + 48, fx + 302, fy + 92), fill=AMBER)
    d.arc((fx + 300, fy + 60, fx + 336, fy + 110), 200, 100, fill=(190, 190, 190), width=2)
    for bx, by in [(fx + 10, fy + 10), (fx + fw - 20, fy + 10), (fx + 10, fy + fh - 58), (fx + fw - 20, fy + fh - 58)]:
        d.ellipse((bx, by, bx + 10, by + 10), fill=(130, 130, 136))
    for i in range(5):
        d.line((fx + fw + 20, fy - 30 + i * 18, fx + fw + 70, fy - 46 + i * 18), fill=(70, 70, 74), width=3)
    label(d, (fx + 30, fy + 84), "monochrome display", (190, 205, 190))
    label(d, (fx + 190, fy + 112), "amber tamper seal", AMBER)
    label(d, (fx + 190, fy + 136), "over ONE data port", AMBER)
    label(d, (fx + 10, fy + fh + 14), "burnt-orange hazard stripes · 4 heavy bolts · side fan grille", BURNT)
    label(d, (16, H - 30), "black armoured, scuffed · shoebox size ≈ 35 × 18 × 15 cm", DIM)
    # panel 2: in situ under the desk
    d.rectangle((630, 0, W, H // 2 - 5), fill=(22, 24, 28))
    label(d, (646, 12), "2 · IN PLACE · under the console desk (S01/S08)", DIM)
    glow = Image.new("RGB", (90, 90), (22, 24, 28))
    ImageDraw.Draw(glow).ellipse((20, 20, 70, 70), outline=AMBER, width=7)
    g.paste(glow.filter(ImageFilter.GaussianBlur(4)), (975, 36))
    d = ImageDraw.Draw(g)
    label(d, (965, 70), "HALO, soft, out of focus", AMBER, "ra")
    d.rectangle((640, 120, W - 10, 146), fill=(70, 72, 78))  # desk top
    d.rectangle((W - 150, 146, W - 10, H // 2 - 10), fill=(46, 48, 54))  # cabinet
    d.rectangle((640, 146, 660, H // 2 - 10), fill=(46, 48, 54))
    d.rectangle((760, 180, 880, 240), fill=(18, 18, 20), outline=(100, 100, 106))
    for i in range(4):
        d.line((768 + i * 28, 237, 784 + i * 28, 220), fill=BURNT, width=6)
    d.ellipse((850, 188, 868, 206), fill=AMBER)
    d.line((660, 256, 1000, 248), fill=(60, 60, 66), width=4)
    d.line((660, 268, 930, 276), fill=(60, 60, 66), width=3)
    label(d, (676, 154), "low angle at floor level · kneehole", DIM)
    # panel 3: macro seal
    d.rectangle((630, H // 2 + 5, W, H), fill=(30, 30, 34))
    label(d, (646, H // 2 + 16), "3 · MACRO · tamper seal over the data port", DIM)
    cx, cy = 760, H // 2 + 160
    d.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), fill=(44, 44, 48), outline=(140, 140, 146), width=5)
    d.ellipse((cx - 58, cy - 58, cx + 58, cy + 58), fill=AMBER)
    d.ellipse((cx - 38, cy - 46, cx + 10, cy - 18), fill=(255, 214, 150))
    d.arc((cx + 40, cy - 30, cx + 120, cy + 70), 230, 130, fill=(200, 200, 200), width=3)
    label(d, (cx + 130, cy - 20), "domed amber seal", AMBER)
    label(d, (cx + 130, cy + 6), "thin wire loop", DIM)


def guide_meera(g, _):
    d = ImageDraw.Draw(g)
    W, H = g.size
    d.rectangle((0, 0, W, H), fill=(58, 44, 38))
    for i in range(260):  # window, dusk gradient
        t = i / 260
        d.line((720, 40 + i, 1000, 40 + i), fill=(int(70 + 160 * t), int(90 + 70 * t), int(150 - 60 * t)))
    d.rectangle((720, 40, 1000, 300), outline=(120, 100, 90), width=6)
    d.rectangle((690, 30, 740, 360), fill=(150, 130, 118))  # curtain
    d.ellipse((60, 60, 200, 200), fill=(120, 90, 50))
    g2 = g.filter(ImageFilter.GaussianBlur(25))
    g.paste(g2.crop((0, 0, 300, 300)), (0, 0))
    d = ImageDraw.Draw(g)
    d.polygon([(0, 420), (1080, 330), (1080, H), (0, H)], fill=(160, 120, 110))  # bed
    d.polygon([(0, 440), (1080, 350), (1080, 370), (0, 462)], fill=(185, 150, 140))
    d.ellipse((420, 220, 640, 520), fill=(110, 40, 48))  # torso (faded maroon kurta)
    d.ellipse((470, 150, 580, 260), fill=(120, 80, 58))  # head, bowed
    d.ellipse((455, 140, 595, 270), fill=(22, 18, 16))  # hair over the bowed head
    d.polygon([(470, 220), (595, 200), (610, 340), (560, 320), (500, 290)], fill=(22, 18, 16))  # falling forward
    d.ellipse((440, 330, 660, 450), fill=(236, 226, 208))  # baby wrap
    d.ellipse((600, 340, 640, 380), fill=(150, 104, 80))
    for i in range(4):
        d.rectangle((604 + i * 8, 384, 610 + i * 8, 392), fill=(200, 30, 40) if i % 2 == 0 else (245, 245, 245))
    d.ellipse((585, 360, 660, 420), outline=(255, 255, 255), width=2)
    d.rectangle((140, 400, 230, 520), fill=(90, 70, 60))
    d.rectangle((168, 360, 196, 400), fill=(180, 184, 190))
    label(d, (40, 30), "small home bedroom on Earth · dusk · warm lamp at left", (240, 220, 200))
    label(d, (735, 310), "window: dusk sky", (240, 230, 220))
    label(d, (640, 150), "head bowed, face turned DOWN,", (255, 236, 210))
    label(d, (640, 172), "hair falling forward: not identifiable", (255, 236, 210))
    label(d, (670, 420), "baby's wrist: red-and-white", (255, 255, 255))
    label(d, (670, 442), "thread CLEARLY visible", (255, 255, 255))
    label(d, (680, 496), "faded cotton kurta · newborn in pale cream wrap", (250, 235, 220))
    label(d, (240, 470), "steel tumbler", (230, 220, 210))
    label(d, (40, H - 34), "CANDID PHONE PHOTO, not a portrait: slight tilt, phone noise, mixed light, unretouched", (255, 214, 150))


def guide_wall(g, src):
    d = ImageDraw.Draw(g)
    W, H = g.size
    base = Image.open(src / "images/S14.webp").convert("RGB")
    pw = (W - 30) // 2
    ph = int(base.height * pw / base.width)
    tile = base.resize((pw, ph))
    for k, x in enumerate([10, 20 + pw]):
        g.paste(tile, (x, 40))
        label(d, (x, 12), ["A · BEFORE (day 41–43): as Part 1 S14/S28" , "B · AFTER P17: Meera's photo over the red circle"][k],
              AMBER if k else DIM)
    # the red circle in S14 sits at about (0.885, 0.585) of the frame
    cx, cy = 20 + pw + int(0.885 * pw), 40 + int(0.585 * ph)
    d.rectangle((cx - 62, cy - 46, cx + 62, cy + 46), fill=(70, 52, 44), outline=(240, 236, 228), width=4)
    d.ellipse((cx - 22, cy - 30, cx + 8, cy), fill=(30, 24, 22))
    d.ellipse((cx - 30, cy - 4, cx + 30, cy + 26), fill=(236, 226, 208))
    d.ellipse((cx + 52, cy - 46 - 6, cx + 64, cy - 34), fill=(150, 150, 156))
    label(d, (cx + 62, cy + 58), "printed photo · one domed pin", (255, 255, 255), "ra")
    for x in (10, 20 + pw):
        label(d, (x, 40 + ph + 12), "REF_WALL removes Ira's hand: wall only, no people", DIM)
    label(d, (10, 40 + ph + 40), "Order (as filmed): ultrasound LEFT · beach photo CENTRE (sisters from behind) · calendar RIGHT", TEXT)
    label(d, (10, 40 + ph + 64), "Quilted silver-grey padded panel · domed metal magnet pins · strip lamp upper left", TEXT)


def guide_horizon(g, src):
    d = ImageDraw.Draw(g)
    W, H = g.size
    base = Image.open(src / "images/S03.webp").convert("RGB").resize((W, int(W * 941 / 1672)))
    g.paste(base.crop((0, 0, W, H)), (0, 0))
    d = ImageDraw.Draw(g)
    hy = int(0.655 * H)
    for x in range(0, W, 24):
        d.line((x, hy, x + 12, hy - 4), fill=(255, 255, 255), width=2)
    label(d, (W - 20, hy + 10), "horizon = LOW JAGGED ICE RIDGES (not a flat edge)", (255, 255, 255), "ra")
    bx0, bx1 = int(0.40 * W), int(0.54 * W)
    for x in range(bx0, bx1, 14):
        d.line((x, hy - 40, x + 7, hy - 40), fill=COLD, width=2)
        d.line((x, hy + 22, x + 7, hy + 22), fill=COLD, width=2)
    d.line((bx0, hy - 40, bx0, hy + 22), fill=COLD, width=2)
    d.line((bx1, hy - 40, bx1, hy + 22), fill=COLD, width=2)
    label(d, (bx0, hy - 84), "EMPTY HORIZON ZONE: keep clean", COLD)
    label(d, (bx0, hy - 62), "(P54's blink is added in the edit)", COLD)
    ex, ey = int(0.36 * W), int(0.14 * H)
    d.ellipse((ex - 5, ey - 5, ex + 5, ey + 5), fill=(150, 200, 255))
    d.ellipse((ex - 16, ey - 16, ex + 16, ey + 16), outline=COLD, width=2)
    label(d, (ex + 22, ey - 10), "Earth: tiny pale-blue point · dish aimed at it", COLD)
    d.line((int(0.31 * W), int(0.47 * H), ex - 10, ey + 14), fill=COLD, width=1)
    label(d, (int(0.09 * W) + 18, int(0.29 * H) - 8), "small bright sun (S03 position)", (255, 230, 170))
    label(d, (int(0.70 * W), int(0.12 * H)), "gas giant: low, right, ≈ 1/3 of sky", (255, 230, 200))
    label(d, (int(0.08 * W), int(0.80 * H)), "red marker lights + mast beacon: near the station ONLY", (255, 150, 150))
    label(d, (14, 12), "Base: Part 1 S03 (canonical). REF_HORIZON = same world, lower and wider, looking across the ice.", (255, 255, 255))


def main(src_dir):
    src = Path(src_dir)
    SRC_OUT.mkdir(parents=True, exist_ok=True)
    PREV.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src / "references/REF_IRA_SUIT.webp", SRC_OUT / "REF_IRA_SUIT.webp")  # shared upload step
    for name, files in SOURCES.items():
        for rel in files:
            shutil.copy2(src / rel, SRC_OUT / Path(rel).name)
    common = "PREVIEW BOARD · layout + continuity guide built from Part 1 frames. NOT the final image: the final reference is generated by you in ChatGPT from the prompt in 06_reference_assets.md."
    board("REF_RECORDER", "REF_RECORDER · the mission recorder", common, SOURCES["REF_RECORDER"], src, guide_recorder,
          [((18, 18, 20), "matte black"), (BURNT, "burnt orange"), (AMBER, "amber seal"), ((150, 168, 150), "mono display"), ((70, 72, 78), "desk steel")],
          ["Bolted to the back wall of the kneehole under the S01/S08 console desk; cables pass it.",
           "Amber appears only on the seal (and HALO in the background). No red lights.",
           "Display shows soft abstract bars only. No readable text, numbers, logos or labels.",
           "Worn and industrial, there since the station was built. Board has no people.",
           "Three panels: product 3/4 · in place under the desk · macro of the seal."])
    board("REF_MEERA_PHOTO", "REF_MEERA_PHOTO · Meera and baby Ira", common, SOURCES["REF_MEERA_PHOTO"], src, guide_meera,
          [((120, 80, 58), "skin (as Ira)"), ((22, 18, 16), "dark hair"), ((110, 40, 48), "faded kurta"), ((236, 226, 208), "cream wrap"), ((200, 30, 40), "red thread")],
          ["An ordinary family phone snapshot: calm, tired. Not a portrait, not a film still, not posed.",
           "Meera's face turned down to the baby, soft in backlight and hair: not identifiable.",
           "Fully covered: kurta + dupatta over both shoulders. Baby wrapped, on her lap, face turned away.",
           "Same family look as Ira (REF_IRA): medium-brown skin, dark hair. About 30, no make-up.",
           "No readable text, logos, religious text or other people. Natural hands (and baby fingers)."],
          captions={"S28.webp": "S28 · beach photo: the two sisters", "S17.webp": "S17 · Ira's thread (baby's must match)"})
    board("REF_WALL", "REF_WALL · Ira's bunk-side wall (master)", common, SOURCES["REF_WALL"], src, guide_wall,
          [((150, 152, 158), "quilted panel"), ((245, 240, 230), "photo border"), ((230, 230, 226), "calendar"), ((210, 40, 40), "red circle"), ((150, 150, 156), "domed pins")],
          ["Exactly the S14/S28 wall: same items, same order, same pins, same circle position.",
           "Panel A = before (as last seen on day 41). Panel B = after P17, the Meera photo pinned over the circle.",
           "Sisters in the beach photo seen from behind only. Calendar numbers small and soft, not legible.",
           "Calendar = S14/S28 printed white grid, ONE red circle. No pencil crosses, no hanging pencil.",
           "No hands, no people. Warm strip-lamp light, faint amber edge from HALO off-screen."])
    board("REF_HORIZON", "REF_HORIZON · Outpost Meridian to the horizon", common, SOURCES["REF_HORIZON"], src, guide_horizon,
          [((8, 9, 14), "airless sky"), (ICE, "blue-white ice"), ((214, 160, 110), "gas giant"), ((150, 200, 255), "Earth point"), ((220, 40, 40), "marker red")],
          ["Same station, mast and dish proportions as REF_MERIDIAN / S03. Dish aimed UP at Earth (repaired).",
           "Flat cracked ice plain ending in a low line of jagged ice ridges on the horizon.",
           "Red lights only on the mast top and marker posts near the station. Nothing on the horizon.",
           "Leave a clean, dark stretch of horizon between the station and the gas giant (P54's blink zone).",
           "No aurora, no vehicles, no other structures, no people."])


if __name__ == "__main__":
    main(sys.argv[1])
