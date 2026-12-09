"""Stage 4b: build the scene image prompt documents from the approved Stage 3 data.

Reads _build/story.py and 04_scene_breakdown.md (read-only) and writes:
  stage4/07_scene_image_prompts.md
  stage4/07_reference_attachment_guide.md
  stage4/07_image_generation_checklist.md

Run from the part-2 folder:  python3 _build/stage4_scene_prompts.py
"""
import importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("story", os.path.join(ROOT, "_build", "story.py"))
story = importlib.util.module_from_spec(spec); spec.loader.exec_module(story)
SC = {s["id"]: s for s in story.SCENES}

# Timings from the approved scene breakdown (never recomputed here)
TIMES = {}
bd = open(os.path.join(ROOT, "04_scene_breakdown.md"), encoding="utf-8").read()
for line in bd.splitlines():
    m = re.match(r"\| (P\d\d) \| ([\d:.]+) \| ([\d:.]+) \| ([\d.]+ s) \|", line)
    if m: TIMES[m.group(1)] = (m.group(2), m.group(3), m.group(4))
BUDGET = re.search(r"Scenes needing a new image \(38\):\*\* (.*?)\.\n", bd).group(1).replace(" ", "").split(",")
assert len(BUDGET) == 38, BUDGET

# ---------------------------------------------------------------- references
REF = {  # key: (path under stage4/, what it is, shown in ATTACHED IMAGES)
 "REF_IRA": ("part1_sources/REF_IRA.webp", "Part 1 character sheet of Ira: face, hair, station clothes and the red-and-white thread bracelet on her LEFT wrist"),
 "REF_IRA_SUIT": ("part1_sources/REF_IRA_SUIT.webp", "Part 1 reference of Ira's EVA suit"),
 "REF_HALO": ("part1_sources/REF_HALO.webp", "Part 1 reference of HALO: an amber ring light in a black round wall housing, and the station monitors"),
 "REF_MERIDIAN": ("part1_sources/REF_MERIDIAN.webp", "Part 1 reference of Outpost Meridian, exterior and interior"),
 "REF_RECORDER": ("references/REF_RECORDER.webp", "approved reference of the mission recorder"),
 "REF_MEERA_PHOTO": ("references/REF_MEERA_PHOTO_v2_thread_patch.webp", "approved family photograph of Meera with her newborn daughter"),
 "REF_WALL": ("references/REF_WALL.webp", "approved reference of Ira's bunk wall, before (left) and after (right) the new photo is pinned"),
 "REF_HORIZON": ("references/REF_HORIZON.webp", "approved reference of the station exterior and the empty ridged horizon"),
}
P1 = {
 "S01": "Part 1 frame: the console nook from behind Ira (porthole left, three monitors, HALO ring right)",
 "S04": "Part 1 frame: the relay dish on the lattice mast, low angle",
 "S05": "Part 1 frame: the galley, Ira from behind, HALO ring by the window",
 "S08": "Part 1 frame: Ira in the console chair wrapped in her grey blanket, suit locker in the background",
 "S09": "Part 1 frame: screen light on the edge of Ira's face (lighting reference only)",
 "S10": "Part 1 frame: the console desk, monitors and mug; EVA suit in the locker at the back",
 "S11": "Part 1 frame: the wall tablet beside HALO's ring",
 "S17": "Part 1 frame: Ira's hands on the keyboard, the thin twisted red-and-white bracelet",
 "S18": "Part 1 frame: the chessboard on the galley table",
 "S19": "Part 1 frame: Ira in her bunk in the dark, the bunk-room HALO ring",
 "S24": "Part 1 frame: over Ira's shoulder towards HALO's ring",
 "S25": "Part 1 frame: extreme close-up of HALO's ring",
 "S26": "Part 1 frame: Ira sitting on the floor against the wall beneath the ring",
 "S27": "Part 1 frame: the view through the galley's small round window",
 "S28": "Part 1 frame: Ira's hand on her bunk wall, bracelet visible",
 "S29": "Part 1 frame: close-up of her finger on a console key",
 "S30": "Part 1 frame: wide, Ira on the floor beneath HALO, blanket, very still",
 "S31": "Part 1 frame: the nook at night, Ira in her blanket, monitors lit",
 "S32": "Part 1 frame: her hands over the keyboard, amber light on the keys",
 "S33": "Part 1 frame: screen glow on the edge of her face",
 "S34": "Part 1 frame: Ira in her bunk from behind, the ring dimmed",
}
for k, v in P1.items(): REF[k] = ("part1_sources/%s.webp" % k, v)
def approved(fid): return ("scenes/%s.webp" % fid, "your APPROVED Part 2 frame %s (generate and approve it first)" % fid)

STYLE = ("Photorealistic cinematic science-fiction film still, grounded near-future realism (worn, practical, "
         "lived-in hardware, like a real research station, not glossy), shot on a full-frame cinema camera with "
         "anamorphic lenses, shallow depth of field, subtle film grain, soft halation around light sources. Colour "
         "palette: cold blue-black shadows and blue-white ice, with a single warm amber accent from the station AI's "
         "ring light; the gas giant in muted cream, ochre and rust bands. Match the look of the attached Part 1 frames.")
IRA = ("Ira Venkat, 34, South Indian, medium-brown skin, slim and wiry, short straight black hair in a small low bun "
       "with a few loose strands, charcoal-grey thermal long-sleeve top, rust-orange utility vest with many pockets, "
       "dark-grey cargo trousers, grey wool socks; on her LEFT wrist a thin twisted red-and-white cotton thread "
       "bracelet, worn and faded. Exactly as in the attached character sheet. Her face is never clearly visible.")
HALO = ("HALO, the station AI, appears ONLY as a flat circular ring light about 15 cm across, glowing steady soft "
        "warm amber, set in a matte black round wall housing at head height with a tiny dark lens at its centre. "
        "No face, no body, no avatar; never red.")
AVOID = ("No readable text, letters or numbers anywhere (screens show only soft abstract glowing lines; all messages "
         "are added later in the edit). No captions, labels, logos, flags, watermarks or mission names. No robots, "
         "androids or humanoid AI. No aliens, monsters or weapons. No cartoon, anime or 3D-game look. No extra "
         "people. No distorted hands or fingers. No collage or multiple panels.")

# ---------------------------------------------------------------- frames
# Each frame: id, scene, title, attach (list of keys or ("APPROVED", fid)), subject, camera, character,
# environment, avoid, checks, optional mode="edit"/"none", note, gemini
F = []
def frame(**k): F.append(k)

frame(id="P01", scene="P01", title="Fingertip on the key (the hook)",
 attach=["S29", "S17", "REF_IRA"],
 subject=("A nearly black frame. Extreme macro of a single fingertip resting on a worn dark console key, pressing it. "
          "Cold blue-white monitor glow falls on the skin and the key edge from the upper left. At the lower right edge of the "
          "frame, just in shot, the LEFT wrist with the thin twisted red-and-white cotton thread bracelet and the cuff of a "
          "charcoal thermal sleeve. The left two-thirds of the frame stay deep black (space for a line of text added in the edit)."),
 camera="Macro, 100 mm, f/2, very shallow focus on the fingertip; locked off; subject in the right third.",
 character="Only one fingertip, the knuckle and the left wrist with the bracelet. Natural adult hand, short unpainted nails.",
 environment="Darkness at 02:14; the only light is the cold monitor glow. No amber in this frame.",
 avoid="No face, no full hand, no visible screen, no keyboard legends.",
 checks=["Bracelet is the thin twisted red-and-white cord (S17), on the LEFT wrist", "Two-thirds of the frame black", "Only cold monitor light", "No legible key legends"])

frame(id="P02", scene="P02", title="The key released, glow gone", mode="edit",
 attach=[("APPROVED", "P01")],
 subject=("Edit Image 1: the same frame a moment later. The fingertip has lifted a few millimetres off the key and the monitor "
          "glow has almost gone out: the frame is nearly black, with only a faint cold rim of light on the fingertip, the key "
          "edge and the bracelet. Keep the camera, framing, hand, wrist and bracelet exactly the same."),
 camera="Identical to P01 (locked off, same macro framing).",
 character="Identical to P01.",
 environment="Near-total darkness.",
 avoid="Do not move the camera or redraw the hand or bracelet.",
 checks=["Same framing as P01", "Finger lifted, light almost out", "Bracelet unchanged"],
 note="Alternative with no generation: grade the approved P01 down to near-black in the edit.")

frame(id="P07", scene="P07", title="The dish faces Earth; the horizon",
 attach=["REF_HORIZON", "S04", "REF_MERIDIAN"],
 subject=("Exterior at night on the frozen moon, low angle from the ice surface looking past the 30-metre steel lattice relay "
          "mast topped by the 4-metre white parabolic dish (Image 2 shows the dish and mast design). The dish is aimed UP at a "
          "tiny pale-blue point of light (Earth) high in the sky. The dish and Earth sit in the upper half; the lower third shows "
          "the flat plain of cracked blue-white ice running far away to a low, jagged line of ice ridges on the horizon, exactly "
          "as in Image 1. The red beacon on top of the mast. The huge banded gas giant low on the horizon at the right edge. "
          "The stretch of horizon is clean, dark and empty."),
 camera="Low angle from just above the ice, 24 mm; vertical stack so the edit can tilt from the dish down to the horizon.",
 character="No people.",
 environment="Airless black sky, sharp stars, small sun out of frame upper left; cold blue-white ice; red mast beacon only.",
 avoid="No lights, structures or signals on the horizon. No aurora. No people or suits. Dish never sideways.",
 checks=["Dish aimed UP at a pale-blue point", "Jagged low ridge horizon as REF_HORIZON", "Horizon empty", "Mast and dish match S04/REF_MERIDIAN", "Only red light is the mast beacon"])

frame(id="P08", scene="P08", title="Okafor's long message (console nook)",
 attach=["S01", "REF_IRA", "REF_HALO", "REF_MERIDIAN"],
 subject=("The console nook exactly as in Image 1: round porthole on the left showing the banded gas giant over ice, three "
          "monitors on the steel desk, HALO's amber ring on the wall at the right at head height. Ira sits in the console "
          "chair, seen from directly behind, small low bun, rust-orange vest over charcoal thermal. The centre monitor is "
          "filled top to bottom with many lines of soft glowing amber (a long incoming message, unreadable); the side monitors "
          "are dim."),
 camera="Over-the-shoulder from behind and slightly above, 35 mm, matching Image 1's composition; room for a slow push-in.",
 character=IRA + " Seen from behind only.",
 environment="Dim nook; amber screen light on her shoulders; cool blue light from the porthole; the ring the warmest point.",
 avoid="No visible face, no readable screen text.",
 checks=["Composition matches S01 (porthole left, three monitors, ring right)", "Ira from behind: bun, rust vest, charcoal sleeves", "Centre screen full of abstract amber lines", "HALO = ring only"],
 note="P09 and P50 are made from the approved P08: generate and approve P08 first.")

frame(id="P09", scene="P09", title="Screen light on her shoulder",
 attach=[("APPROVED", "P08"), "REF_IRA", "REF_HALO"],
 subject=("The same console nook as Image 1, closer: from behind Ira, the amber light of the centre screen falls on her right "
          "shoulder, the rust-orange vest and the back of her neck below the small low bun. In the background, out of focus, "
          "HALO's amber ring on the wall. The screen itself is at the frame edge, a blur of amber lines."),
 camera="85 mm, from behind and slightly to the right, shallow focus on her shoulder and neck; ring soft in the background (the edit racks focus).",
 character=IRA + " Back of head, neck and shoulder only.",
 environment="Same dim nook and light as Image 1.",
 avoid="No face or profile. No readable text.",
 checks=["Same room and light as P08", "Shoulder, vest and bun match REF_IRA", "Ring soft in background, ring only"])

frame(id="P10", scene="P10", title="The restrictions list beside HALO",
 attach=["S11", "REF_HALO"],
 subject=("A small rugged tablet clipped to the station wall beside HALO's amber ring, composed exactly like Image 1 but WITHOUT "
          "any hand. The tablet shows a short list: five short horizontal amber lines, each starting with a small amber dot, "
          "on a dark screen (unreadable). The ring glows to the right of the tablet on the padded wall."),
 camera="35 mm, flat-on, tablet left of centre and ring right; room for a slow lateral move from list to ring.",
 character="No people, no hands.",
 environment="Dim interior wall, quilted panels, cool shadows; amber from the ring and the tablet.",
 avoid="No hand. No check marks, numbers or words on the tablet.",
 checks=["Mirrors S11 composition", "Five abstract amber lines with dots, no text", "Ring matches REF_HALO", "No hand"])

frame(id="P11", scene="P11", title="Ira facing her keeper",
 attach=["S24", "S01", "REF_IRA", "REF_HALO"],
 subject=("Ira stands in the dim console nook facing HALO's amber ring on the wall, seen from behind and slightly side-on, "
          "her face lost in shadow. The amber ring is the only warm light in the room and outlines her shoulder and the side of "
          "her head. The monitors behind her are dark."),
 camera="Medium shot from behind her left shoulder, 50 mm; ring in the right third; room for a push-in towards the ring.",
 character=IRA + " Standing, arms at her sides, still.",
 environment="Nook of Image 2, nearly dark; cool porthole spill; amber ring rim light.",
 avoid="No visible face. No second light source as bright as the ring.",
 checks=["From behind/side-on, face in shadow", "Ring is the only warm light", "Room matches S01"])

frame(id="P13", scene="P13", title="A picture arriving",
 attach=["S10", "S17", "REF_IRA"],
 subject=("The console desk from Image 1. The centre monitor shows a picture arriving from the top, like slow-scan: the top third "
          "of the screen holds soft blurred horizontal colour bands (warm lamp amber, dusty maroon, cream), the rest is dark "
          "grey and empty. In the foreground on the steel desk, Ira's LEFT hand lies frozen beside the keyboard, the thin "
          "twisted red-and-white bracelet on her wrist."),
 camera="50 mm, three-quarter view of the screen with the hand in the lower foreground; room for a push-in on the screen.",
 character="Only her left hand and wrist with the bracelet and charcoal cuff.",
 environment="Dim nook, cool light; the colour bands are the only warm colour.",
 avoid="No recognisable picture on the screen (the real photo is composited in the edit). No text.",
 checks=["Only soft colour bands on the screen", "Left hand, bracelet as S17", "Desk matches S10"],
 note="In the edit, the approved REF_MEERA_PHOTO is revealed line by line on this screen.")

frame(id="P14", scene="P14", title="THE PHOTO", mode="none",
 attach=["REF_MEERA_PHOTO"],
 subject="No generation. P14 IS the approved REF_MEERA_PHOTO (decided at Stage 3: 'NEW · P14 (also becomes REF_MEERA_PHOTO)').",
 camera="Ken Burns push-in done in the edit.",
 character="As approved.", environment="As approved.", avoid="Do not regenerate or redraw.",
 checks=["Finishing only: crop the Gemini watermark at the bottom-right edge during assembly"])

frame(id="P15a", scene="P15", title="The baby's wrist (inside the photo)",
 attach=["REF_MEERA_PHOTO", "S17", "REF_IRA"],
 subject=("A close-up from inside the family photograph in Image 1: a newborn's tiny hand and wrist resting on the pale cream "
          "cotton wrap, the soft dusty-maroon kurta fabric blurred behind. Around the tiny wrist, a thin twisted cord of red "
          "and white cotton threads spiralling together, exactly like the bracelet in Image 2 and the wrist close-up in Image 3, "
          "only smaller. Warm bedside-lamp light from the left, as in Image 1."),
 camera="Close-up, 90 mm look, shallow focus on the thread; the thread a little right of centre (it cross-dissolves into Ira's wrist).",
 character="Only the baby's tiny hand and wrist; no faces.",
 environment="Warm domestic light and slight phone-photo softness and grain, matching Image 1, not the station's look.",
 avoid="No faces. No other jewellery. No dots or beads on the thread: it is a twisted cord.",
 checks=["Twisted red-and-white cord, same as S17", "Newborn-sized hand", "Cream wrap and maroon fabric match the approved photo", "Warm lamp light"],
 note="Frame B of P15 is a reuse of Part 1 (S17 / the REF_IRA wrist detail); no new image.")

frame(id="P17", scene="P17", title="Pinning Meera's photo over the red circle",
 attach=["REF_WALL", "S28", "REF_IRA", "REF_MEERA_PHOTO"],
 subject=("Ira's bunk wall exactly as in Image 1 (ultrasound, beach photo of the two sisters from behind, printed white calendar). "
          "Composed like Image 2: her LEFT hand, with the thin twisted red-and-white bracelet and the charcoal sleeve, comes in "
          "from the lower left and presses one domed silver magnet pin into the top edge of a small white-bordered print pinned "
          "over the red-circled calendar square, just as in Image 1's right panel, a sliver of red visible below it. The print "
          "shows the photograph in Image 4. Her hand does not cover the picture."),
 camera="Medium close, flat-on to the wall like Image 2, 50 mm; calendar and print right of centre; room for a slow push on the hand.",
 character="Only her left hand, wrist, bracelet and sleeve. " + "Natural hand.",
 environment="Warm strip-lamp light on the quilted silver-grey wall, as in Image 1.",
 avoid="No face. No extra items, no pencil marks, no second red circle. The beach photo shows no faces.",
 checks=["Wall items and order match REF_WALL", "Hand is the LEFT hand with the S17 bracelet", "Print sits over the red circle, sliver of red visible", "Print shows the approved photo (if it drifts, I composite the exact photo, as for REF_WALL)"])

frame(id="P18", scene="P18", title="She's real (bunk room)",
 attach=["S19", "S34", "REF_WALL", "REF_IRA", "REF_HALO"],
 subject=("The bunk room from Image 1 and Image 2. Ira sits on the edge of her bunk with her back to the camera, looking at her "
          "wall: the wall from Image 3's right panel is visible across the room, small in frame (ultrasound, beach photo, "
          "calendar with the small new print pinned over it). The bunk-room HALO ring glows softly on the wall in frame."),
 camera="Static wide from behind her, 28 mm; she sits in the lower left third; wall and ring visible.",
 character=IRA + " Sitting, shoulders slightly down, hands in her lap.",
 environment="Night, dim, cool; warm strip lamp over the wall; the ring soft amber.",
 avoid="No face. Do not add items to the wall. Wall items small but in the right order.",
 checks=["Bunk room matches S19/S34", "Wall state = REF_WALL right panel", "Ira from behind", "Ring in frame, ring only"])

frame(id="P19", scene="P19", title="Session 1: hands that cannot answer",
 attach=["S32", "S10", "REF_IRA"],
 subject=("The console desk from Image 2 in cooler morning-shift light. Ira's two hands rest on the keyboard, still, not typing, "
          "the thin twisted red-and-white bracelet on the LEFT wrist (as in Image 1). On the left monitor, a small session "
          "window with a few soft abstract lines."),
 camera="From the side at desk height, 50 mm; hands in the foreground, left monitor soft behind; room for a slow push.",
 character="Hands, wrists and charcoal sleeves only; the bracelet on the left wrist.",
 environment="Cooler white-blue morning light; amber kept to small screen accents.",
 avoid="No face. No readable text.",
 checks=["Hands still, not typing", "Bracelet on LEFT wrist", "Cooler morning light than the night scenes"])

frame(id="P20", scene="P20", title="Reading all 312",
 attach=["S31", "S08", "S01", "REF_IRA"],
 subject=("Night in the console nook of Image 3. Ira sits at the console wrapped in her grey blanket (as in Image 1 and Image 2), "
          "seen from behind. All three monitors are full of scrolling soft amber lines. The room is otherwise dark."),
 camera="Wide from behind, 35 mm, slightly off-centre; room for a lateral glide across the monitors.",
 character=IRA + " Wrapped in the grey blanket; the bun visible above it.",
 environment="Night look of S31/S32: dark room, three glowing monitors, the ring dim amber on the wall.",
 avoid="No face. No readable text.",
 checks=["Blanket matches Part 1", "Three monitors of amber lines", "Night look matches S31"])

frame(id="P23", scene="P23", title="The sealed report",
 attach=["S10", "REF_HALO", "S01"],
 subject=("Close on a console monitor from Image 1: on its dark screen, a simple outgoing transfer card glows amber, with a "
          "small amber padlock icon in its centre and a thin progress line beneath (no words). The next monitor is switched "
          "off; in its dark glass, the reflection of HALO's amber ring, as if watching."),
 camera="50 mm, screen at a slight angle; padlock left of centre, the reflected ring right; room for a push and a rack focus.",
 character="No people.",
 environment="Dim nook; amber screen and ring reflection; cool shadows.",
 avoid="No text such as SEALED (added in the edit). The ring appears only as a reflection.",
 checks=["Padlock icon only, no words", "Ring reflection in the dark monitor", "Monitors match Part 1"])

frame(id="P24", scene="P24", title="The tamarind question (galley)",
 attach=["S05", "S18", "REF_IRA", "REF_HALO"],
 subject=("The galley from Image 1. Ira sits at the galley table seen from behind and slightly to the side, typing on a small "
          "handheld keyboard; a metal mug beside her; the chessboard from Image 2 pushed aside on the table. HALO's galley ring "
          "glows on the wall in the background by the round window with the gas giant."),
 camera="35 mm, three-quarter rear; table in the lower half; room for a slow orbit.",
 character=IRA + " Seated, focused, head down over the keyboard.",
 environment="Galley's warm low light and cool window light, as in Image 1.",
 avoid="No face. No readable screen.",
 checks=["Galley matches S05/S18", "Chessboard pushed aside", "Handheld keyboard", "Ira from behind"])

frame(id="P25a", scene="P25", title="The wait, posture A",
 attach=["S26", "S01", "REF_IRA", "REF_HALO"],
 subject=("The console nook of Image 2. Ira sits on the floor with her back against a cabinet, knees drawn up, arms around "
          "them, looking up at the console screen above her (an empty dark screen with a faint glow). Seen side-on from across "
          "the room, her face turned away up towards the screen. The porthole shows the gas giant; HALO's ring on the wall."),
 camera="Locked-off wide, 28 mm, camera at sitting height; she sits in the lower left third, console and porthole above.",
 character=IRA + " Sitting on the floor, knees up.",
 environment="Dim; cool blue light from the porthole; screen glow; ring amber.",
 avoid="No face. No clock or numbers on screen (the counter is added in the edit).",
 checks=["Locked-off framing usable for P25b", "Posture: knees up, looking up", "Face turned away"])

frame(id="P25b", scene="P25", title="The wait, posture B (83 minutes later)", mode="edit",
 attach=[("APPROVED", "P25a")],
 subject=("Edit Image 1: exactly the same camera and room, about eighty minutes later. Change only two things: (1) Ira's posture: "
          "her head tipped back against the cabinet, one leg stretched out on the floor, arms loose in her lap, still looking up "
          "at the screen; (2) the light through the porthole has shifted: the gas giant has turned, so the porthole light is "
          "warmer and falls at a different angle. Everything else stays identical."),
 camera="Identical to P25a.", character="Same clothes, hair and bracelet as P25a.", environment="Same room; porthole light shifted.",
 avoid="Do not move the camera or change the room.",
 checks=["Same framing as P25a", "Only posture and porthole light changed"])

frame(id="P26", scene="P26", title="The finger hovers (audio message)",
 attach=["S29", "S17", "REF_IRA"],
 subject=("Close-up composed like Image 1: Ira's index finger hovering a centimetre above a softly glowing console key, about "
          "to tap. The thin twisted red-and-white bracelet on her LEFT wrist is clearly visible (as in Image 2). Cold screen "
          "glow from above."),
 camera="Macro-close, 85 mm, shallow focus on fingertip and bracelet.",
 character="Hand, wrist, bracelet and charcoal cuff only.",
 environment="Dark; cool screen light; one small amber reflection on the key.",
 avoid="No face. No legible key legends.",
 checks=["Finger not yet touching", "Bracelet visible, LEFT wrist", "Matches S29 framing"],
 note="The waveform on screen is a graphic added in the edit.")

frame(id="P27", scene="P27", title="Her hand on the speaker",
 attach=["S17", "S01", "REF_HALO", "REF_IRA"],
 subject=("Close on Ira's LEFT hand laid flat on a small perforated metal speaker grille set into the console desk, fingers spread "
          "gently, the thin twisted red-and-white bracelet on her wrist (as in Image 1). Behind, out of focus, HALO's amber ring "
          "on the wall of the nook from Image 2."),
 camera="85 mm, shallow focus on the hand; ring soft upper right (the edit pulls focus from hand to ring).",
 character="Hand, wrist, bracelet and sleeve only.",
 environment="Dim nook; cool light; amber bokeh of the ring.",
 avoid="No face. No text.",
 checks=["Hand flat on a speaker grille", "Bracelet matches S17", "Ring soft behind, ring only"])

frame(id="P28", scene="P28", title="Something under the desk",
 attach=["REF_RECORDER", "S01", "S10"],
 subject=("The console nook of Image 2 seen from low down, at the line of the desk's underside: in the dark kneehole beneath the "
          "steel desk, half-hidden behind hanging cables, the black armoured mission recorder from Image 1, only partly visible. "
          "Its small domed amber tamper seal catches the light and glints."),
 camera="Low angle near the floor, 35 mm; seal at a third; room for a slow push under the desk.",
 character="No people.",
 environment="Very dark; the only light is a faint spill from above and the seal's amber glint; floor grating.",
 avoid="Do not show the whole recorder clearly; no text on its display.",
 checks=["Recorder design matches REF_RECORDER", "Seal glints amber", "Desk and grating match S01/S10"])

frame(id="P29", scene="P29", title="The mission recorder, 01:50",
 attach=["REF_RECORDER", "REF_IRA", "S01"],
 subject=("Under the console desk at night: the mission recorder from Image 1 bolted to the back wall of the kneehole (black, "
          "armoured, shoebox-sized, burnt-orange diagonal stripes, small pale green-grey display with abstract bars, one round "
          "data port under the domed amber tamper seal). Ira kneels beside it, seen over her shoulder from behind, holding a "
          "thin grey read-only cable with a small connector in her left hand, not yet plugged in; the bracelet on that wrist."),
 camera="Over her right shoulder, 35 mm, low; the seal sharp at the right third; room for a push past her shoulder.",
 character=IRA + " Kneeling; back of head and shoulder only.",
 environment="Night, dark nook; light from the display, the seal and a faint screen spill; ring amber far behind.",
 avoid="No face. Seal intact. No text on the display.",
 checks=["Recorder identical to REF_RECORDER", "Ira kneels from behind", "Cable in her hand, not plugged in", "Bracelet on LEFT wrist"])

frame(id="P33", scene="P33", title="The scar in the dark",
 attach=["REF_IRA", "S09", "S33"],
 subject=("Near-total darkness. Ira's face turned three-quarters away from camera, lit only from below by a small handheld "
          "screen out of frame: the cold light grazes the edge of her jaw and catches the thin pale scar through her RIGHT "
          "eyebrow (as in Image 1's close-up). Her eyes are in deep shadow and not visible. Most of the frame is black."),
 camera="Close, 85 mm, static; the lit jaw-and-brow line just right of centre.",
 character="Ira as in Image 1: scar through the right eyebrow, a few loose strands of hair. Only the jaw edge and brow line lit.",
 environment="Black; one cold blue-white under-light from the handheld.",
 avoid="No eyes visible, no full face, no amber.",
 checks=["Only jaw edge and right-eyebrow scar visible", "Eyes not visible", "Frame mostly black"])

frame(id="P35", scene="P35", title="HALO. Was it me?",
 attach=["S30", "S26", "REF_RECORDER", "REF_HALO", "REF_IRA"],
 subject=("Wide shot of the console nook at night. Ira sits on the floor beside the mission recorder under the desk (Image 3), "
          "her back against the cabinet, knees up, facing HALO's amber ring on the wall across the nook. Only the ring lights "
          "the room. She is small in the frame, seen from behind and to the side, her face turned away towards the ring. "
          "Composition and mood as Image 1 and Image 2."),
 camera="Static wide, 24 mm; ring high in the right third, Ira small in the lower left.",
 character=IRA + " Seated on the floor, very still.",
 environment="Dark; the ring's amber is the only light; floor grating; recorder's seal a tiny amber point.",
 avoid="No face. No other light sources.",
 checks=["Ira small, on the floor beside the recorder", "Ring is the only light", "Face turned away"])

frame(id="P36", scene="P36", title="Her reflection in HALO",
 attach=["S25", "REF_HALO"],
 subject=("Close on HALO's amber ring in its matte black housing, as in Image 1. In the glossy black of the housing, a faint "
          "curved reflection of a small dark seated figure on the floor (Ira), only a silhouette, no detail."),
 camera="Close, 100 mm, slightly off-axis so the reflection reads; room for a slow push.",
 character="Only a faint silhouette reflection.",
 environment="Dark; steady amber ring light.",
 avoid="No face in the reflection; no eye or avatar in the ring; never red.",
 checks=["Ring matches S25/REF_HALO", "Reflection is a faint silhouette only", "Ring steady amber"])

frame(id="P38", scene="P38", title="Two-shot: she and HALO",
 attach=["S24", "REF_IRA", "REF_HALO", "S01"],
 subject=("From behind Ira as she sits on the floor of the dark nook: her bowed head (small low bun) and shoulders in the "
          "rust-orange vest fill the left foreground, slightly out of focus; across the nook, HALO's amber ring on the wall, "
          "sharp. Neither moves."),
 camera="Static, 50 mm, over the shoulder at floor-sitting height, as in Image 1 but lower.",
 character=IRA + " Head bowed.",
 environment="Night; the ring the only light, rim-lighting her hair and shoulder.",
 avoid="No face.",
 checks=["Bun and vest match REF_IRA", "Ring sharp across the nook", "Head bowed"])

frame(id="P39", scene="P39", title="Report 1 opens (morning)",
 attach=[("APPROVED", "P08"), "REF_IRA", "S01"],
 subject=("The console nook of Image 1 in cooler morning light. Ira in the chair from behind, upright. The centre monitor shows "
          "a single dark card with a soft amber outline and an open amber padlock icon at its centre (no words)."),
 camera="Over-the-shoulder from behind, 35 mm, like Image 1 but a little closer; room for a push-in on the screen.",
 character=IRA + " Seen from behind.",
 environment="Morning: cooler, brighter porthole light; screens less dominant.",
 avoid="No face. No readable text.",
 checks=["Same room and seat as P08", "Morning light", "Open padlock card, no words"],
 note="The unlock animation and the report text are graphics added in the edit.")

frame(id="P40", scene="P40", title="She turns to HALO",
 attach=["S24", "REF_IRA", "REF_HALO"],
 subject=("Over Ira's shoulder in the console nook in morning light: she is turning in her chair towards HALO's amber ring on "
          "the wall, seen from behind; only the back of her head, the edge of her ear and her shoulder are visible. The ring is "
          "in sharp focus; she is softer in the foreground."),
 camera="Over the shoulder, 50 mm, as in Image 1; ring in the right third, sharp.",
 character=IRA + " Mid-turn, from behind.",
 environment="Cool morning light; ring warm amber.",
 avoid="No face or profile.",
 checks=["Ring sharp, Ira soft", "From behind", "Morning light"])

frame(id="P42", scene="P42", title="Her hands, palms up",
 attach=["S17", "REF_IRA", "REF_HALO"],
 subject=("Close on Ira's two hands lying palms up in her lap, on the dark-grey cargo trousers, as she sits in the console chair. "
          "The thin twisted red-and-white bracelet on her LEFT wrist (as in Image 1). Behind, out of focus, HALO's amber ring."),
 camera="Top-down three-quarter, 85 mm, shallow focus on the hands; ring a soft amber disc in the background.",
 character="Hands, wrists, sleeves and lap only.",
 environment="Dim, quiet; cool light on the hands; amber bokeh.",
 avoid="No face. No objects in her hands.",
 checks=["Palms up, empty", "Bracelet on LEFT wrist", "Ring soft behind"])

frame(id="P43", scene="P43", title="The pry bar (suit locker, 04:00)",
 attach=["S08", "S10", "REF_IRA_SUIT", "REF_IRA"],
 subject=("The suit locker by the airlock (the alcove at the back of Image 1 and Image 2): Ira's off-white EVA suit with "
          "burnt-orange panels hangs in the locker (Image 3). Beside it, a wall tool rack. In the foreground, Ira's LEFT hand, "
          "bracelet on the wrist, grips and lifts a heavy dark steel pry bar off the rack."),
 camera="Medium close, 35 mm, hand in the foreground right, suit behind; slight dynamic angle (shake added in the edit).",
 character="Her hand, wrist, bracelet and charcoal sleeve only.",
 environment="Night, 04:00: dim cool work light; no amber except a distant ring glow.",
 avoid="No face. No weapons other than the tool. No red lights.",
 checks=["Suit matches REF_IRA_SUIT", "Locker matches the Part 1 set", "Heavy steel pry bar", "Bracelet on LEFT wrist"])

frame(id="P44", scene="P44", title="KEY CLIMAX: the bar against the seal",
 attach=["REF_RECORDER", "REF_IRA", "REF_HALO", "S01"],
 subject=("Low angle under the console desk. In the foreground the mission recorder from Image 1, its domed amber tamper seal "
          "sharp. Ira kneels beside it; the flat chisel tip of a heavy dark steel pry bar is wedged against the edge of the seal "
          "(the seal still intact). Her LEFT hand grips the bar, wrist tense, the thin twisted red-and-white bracelet taut on it. "
          "Above and behind her, HALO's amber ring on the wall, the only warm light. Her face is out of frame (crop at her shoulders)."),
 camera="Low angle near the floor, 28 mm; seal sharp in the lower right third; room for a very slow push-in.",
 character=IRA + " Kneeling; only torso, arms and hands in frame.",
 environment="Night; ring amber from above; recorder display and seal glow; cold shadows; floor grating.",
 avoid="No face. The seal is not broken. No sparks.",
 checks=["Recorder identical to REF_RECORDER", "Bar tip against an intact seal", "Bracelet taut on LEFT wrist", "Ring above, only warm light", "Face out of frame"])

frame(id="P45", scene="P45", title="Bracelet against the bar",
 attach=[("APPROVED", "P44"), "S17", "REF_IRA"],
 subject=("A close-up from the scene in Image 1: Ira's LEFT wrist with the thin twisted red-and-white cotton bracelet (as in "
          "Image 2) pressed against the dark steel shaft of the pry bar, her fingers wrapped around the bar. Amber light from "
          "above."),
 camera="Close, 100 mm, shallow focus on the bracelet against the metal.",
 character="Wrist, bracelet, fingers and sleeve cuff only.",
 environment="Same light as P44.",
 avoid="No face. Bracelet unchanged.",
 checks=["Bracelet matches S17", "Same bar and light as P44"],
 note="The screen showing the approved Meera photo as wallpaper is a reuse composited in the edit.")

frame(id="P46", scene="P46", title="She puts the bar down",
 attach=[("APPROVED", "P44"), "REF_RECORDER", "REF_IRA"],
 subject=("At floor level under the console desk (as in Image 1): the heavy steel pry bar lies on the metal deck grating. Ira's "
          "LEFT hand rests on it lightly, about to let go, the bracelet on her wrist. In the background, out of focus, the "
          "mission recorder with its amber seal intact."),
 camera="Static, lens at floor level, 50 mm; bar diagonal across the lower frame.",
 character="Hand, wrist, bracelet only.",
 environment="Night; ring amber from above; cold grating.",
 avoid="No face. Seal intact.",
 checks=["Bar on the grating", "Seal intact in the background", "Bracelet on LEFT wrist"])

frame(id="P47", scene="P47", title="The upload and her statement (06:00)",
 attach=["S01", "REF_RECORDER", "REF_IRA", "REF_HALO"],
 subject=("The console nook of Image 1 at 06:00. A thin grey cable runs from the recorder under the desk (Image 2) up to a port "
          "on the side of the console, connected. Ira, seen from behind, leans towards a small round microphone grille on the "
          "console. The centre monitor shows a simple card with a thin amber progress bar (no words). HALO's ring on the wall."),
 camera="From behind, 35 mm, slightly low so the cable is visible; room for a slow push.",
 character=IRA + " Leaning forward, from behind.",
 environment="Early-morning cool light; amber ring; screen glow.",
 avoid="No face. No readable text.",
 checks=["Cable from recorder to console, connected", "Ira leans to the mic, from behind", "Progress bar only"])

frame(id="P49", scene="P49", title="Chess, facing HALO",
 attach=["S18", "S05", "REF_IRA", "REF_HALO"],
 subject=("The galley of Image 2 with the chessboard from Image 1 set up on the table, a game in progress, and a metal mug. "
          "Ira sits at the table facing HALO's galley ring on the wall (her back to the camera). Warm, low light."),
 camera="35 mm, from behind her shoulder; board in the lower half, ring centre-right; room for a circular drift.",
 character=IRA + " Seated, relaxed, back to camera.",
 environment="Warm low galley light; cool window light; the ring amber.",
 avoid="No face. No readable text.",
 checks=["Galley and board match S18/S05", "She faces the ring", "Game in progress"])

frame(id="P50", scene="P50", title="Okafor at +81 min", mode="edit",
 attach=[("APPROVED", "P08"), "REF_IRA"],
 subject=("Edit Image 1: the same console nook and camera, early morning of day 47. Change only: the centre monitor now shows a "
          "short message (four or five soft amber lines in the upper half, the rest dark), and Ira sits upright and leans "
          "slightly forward towards it. Keep the room, light, her clothes, hair and the ring identical."),
 camera="Identical to P08.", character="As P08.", environment="As P08, slightly cooler morning light.",
 avoid="No face. No readable text.",
 checks=["Same framing as P08", "Shorter message on the screen", "Ira leaning forward"],
 note="Stage 3 allows 'REUSE P08' instead: if you prefer, skip this and reuse the approved P08.")

frame(id="P51", scene="P51", title="Her hand stops above the keys",
 attach=["S29", "S32", "REF_IRA"],
 subject=("Close on Ira's LEFT hand stopped in the air just above the keyboard, fingers slightly curled, not touching, framed "
          "like Image 1. The thin twisted red-and-white bracelet on her wrist. Cold screen light and an amber reflection on the keys."),
 camera="Static close-up, 85 mm, as in S29.",
 character="Hand, wrist, bracelet and sleeve only.",
 environment="Dim nook light, as in Image 2.",
 avoid="No face. No legible key legends.",
 checks=["Hand frozen above the keys", "Bracelet on LEFT wrist", "Framing as S29"])

frame(id="P53", scene="P53", title="HALO, steady",
 attach=["S25", "REF_HALO"],
 subject=("HALO's ring centred and tight, front-on: the flat amber ring light in its matte black round housing with the tiny dark "
          "lens at the centre, exactly as in Image 1, perfectly steady and even. Nothing else in frame but the dark padded wall around it."),
 camera="Locked off, 100 mm, ring centred filling about half the frame height.",
 character="No people.", environment="Dark; steady amber.",
 avoid="No eye, face or symbol in the lens. Not pulsing, never red.",
 checks=["Centred, steady, matches S25/REF_HALO", "Nothing else in frame"],
 note="Stage 3 allows 'REUSE Part 1 S25' instead of a new frame.")

frame(id="P54", scene="P54", title="The last shot: the window and the horizon",
 attach=["S27", "REF_HORIZON", "REF_MERIDIAN"],
 subject=("Through the galley's small round window, framed exactly like Image 1: outside, the 30-metre lattice mast and the white "
          "dish aimed up at a tiny pale-blue Earth, and beyond them the long flat cracked ice plain ending in a low line of jagged "
          "ice ridges on the horizon, as in Image 2. The banded gas giant low at the right. The red mast beacon. Between the mast "
          "and the gas giant, a clean, dark, EMPTY stretch of the ridge line, with nothing on it."),
 camera="35 mm through the window, as S27; horizon at the lower third; room for a very slow push.",
 character="No people.",
 environment="Inside: dark window frame; outside: airless night, cold blue-white ice, red beacon only.",
 avoid="No light, signal, glow or structure on the horizon (the blink is composited in the edit). No aurora.",
 checks=["Window framing matches S27", "Dish aimed at Earth", "Ridge horizon as REF_HORIZON", "Empty dark stretch of horizon for the blink"],
 note="The single cold white-blue blink is added in the edit, never in the image.")

import json
STATUS = json.load(open(os.path.join(ROOT, "stage4", "07_scene_status.json"), encoding="utf-8"))
# ---------------------------------------------------------------- checks
ids = [f["scene"] for f in F]
assert sorted(set(ids)) == sorted(BUDGET), set(BUDGET) ^ set(ids)
GEN = [f for f in F if f.get("mode") != "none"]
assert len(GEN) == 38, len(GEN)

def attach_list(f):
    out = []
    for i, a in enumerate(f["attach"], 1):
        if isinstance(a, tuple): path, what = approved(a[1])
        else: path, what = REF[a]
        out.append((i, path, what, a if isinstance(a, str) else "APPROVED " + a[1]))
    return out

def moment(sc):
    lines = []
    for e in sc["events"]:
        if e[0] in ("N", "HALO", "IRA", "IRA_REC", "MEERA"):
            who = {"N": "Narrator", "IRA_REC": "Ira (recorded)"}.get(e[0], e[0].title() if e[0] != "HALO" else "HALO")
            lines.append('%s: "%s"' % (who, e[1]))
        elif e[0] == "SCREEN":
            lines.append("On screen (added in the edit): %s" % e[1])
        elif e[0] == "HOLD":
            lines.append("Hold %.1f s: %s" % (e[1], e[2]))
    return lines

def prompt(f):
    al = attach_list(f)
    att = "\n".join("- Image %d: %s." % (i, what) for i, _, what, _ in al)
    if f.get("mode") == "edit":
        return ("FORMAT: 16:9 landscape, 1920x1080 or larger. One single image, no panels, no captions.\n"
                "ATTACHED IMAGES:\n%s\nEDIT: %s\nAVOID: %s %s" % (att, f["subject"], f["avoid"], AVOID))
    parts = ["FORMAT: 16:9 landscape, 1920x1080 or larger, cinematic composition with clear negative space. One single image, no panels, no captions.",
             "ATTACHED IMAGES (use them as exact design references; do not redesign anything):\n" + att,
             "VISUAL STYLE: " + STYLE,
             "SUBJECT: " + f["subject"],
             "CAMERA: " + f["camera"]]
    if "Ira Venkat" in f["character"]: parts.append("CHARACTER: " + f["character"])
    elif f["character"] not in ("No people.",): parts.append("IN FRAME: " + f["character"])
    parts.append("LIGHT AND ATMOSPHERE: " + f["environment"])
    uses_halo = any(isinstance(a, str) and a in ("REF_HALO", "S25", "S24", "S11") for a in f["attach"]) or "ring" in f["subject"].lower()
    if uses_halo: parts.append("HALO: " + HALO)
    parts.append("AVOID: " + f["avoid"] + " " + AVOID)
    return "\n".join(parts)

# ---------------------------------------------------------------- 07_scene_image_prompts.md
o = []
o.append("# Part 2 · Stage 4b — Scene image prompts (38 new frames)\n")
o.append("**Status:** prompts only. **No scene image has been generated**; there is no image-generation model in this environment. "
         "You generate each frame in ChatGPT (or Gemini), one at a time, and send it back for continuity review. Nothing is approved until you approve it.\n")
o.append("**Source of truth (read-only):** `_build/story.py`, `03_script.md`, `04_scene_breakdown.md`, `05_sound_design.md`. "
         "Scene IDs, visuals, camera moves and timings below are taken from them unchanged. This file is generated by "
         "`_build/stage4_scene_prompts.py`.\n")
o.append("**Coverage:** the 38 scenes the scene breakdown lists as needing a new image. They become **38 frames to generate**:\n"
         "- **P14** needs no generation: it **is** the approved REF_MEERA_PHOTO.\n"
         "- **P25** needs two frames (P25a, P25b), as the breakdown says.\n"
         "- **P15**'s new frame is P15a (the baby's wrist); its second half reuses Part 1.\n"
         "- **Edit frames** (made from an approved earlier frame, so they match): P02 from P01, P25b from P25a, P50 from P08. "
         "P09, P39, P45 and P46 also attach an approved earlier frame.\n")
o.append("**Superseded for the frames not yet generated:** use the session package `08_remaining_frames_prompts.md` "
         "(with `08_reference_attachment_guide.md`, `08_generation_checklist.md`, `08_generation_order.md`). This file stays as the record of the original prompts.\n")
o.append("**Files:** `07_reference_attachment_guide.md` (what to upload, in order), `07_image_generation_checklist.md` (quality checks and the tracking table).\n")
o.append("""## How to use

1. **Start a new ChatGPT chat for each frame.** Do not rely on images from earlier chats.
2. **Upload the attachments in the listed order** (Image 1, Image 2, ...), then paste the prompt in the same message.
3. **Frames that need an approved earlier frame** list it as an attachment; generate and get approval for that one first. Suggested order: script order, which already satisfies every dependency.
4. **Fixing a detail:** stay in the same chat and send `Edit this image: <the fix>. Change nothing else.`
5. **Faces:** if a face comes out visible, send `Edit this image: turn her away from the camera / put her face in shadow. Change nothing else.`
6. **Text:** screens show only abstract lines. If letters or numbers appear, send `Edit this image: replace all letters and numbers with soft abstract glowing lines. Change nothing else.`
7. **Save** the frame you want to submit and send it to me with the frame ID. Final filenames are in the tracking table.

**Gemini as an alternative:** every prompt works in Gemini unchanged (it also reads "Image 1, Image 2" by upload order). Gemini-specific notes:
- Add the line `Aspect ratio 16:9.` at the very top if Gemini returns a square image.
- Gemini adds a visible sparkle watermark at the bottom right; I crop it out during finishing, so keep important detail away from that corner.
- For the three edit frames (P02, P25b, P50), Gemini's conversational editing works the same way: upload the approved frame and paste the EDIT prompt.

**Rules built into every prompt:** Part 1's visual style; Ira's canonical description (REF_IRA) with her face never clearly shown; HALO as an amber ring only; no readable text (all messages are added in the edit); 16:9 at 1920x1080 or larger; one image, no panels.
""")
o.append("## Frame index\n")
o.append("| # | Frame | Scene time | Title | Mode |\n|---|---|---|---|---|")
n = 0
for f in F:
    t = TIMES[f["scene"]]
    mode = {"edit": "Edit of an approved frame", "none": "No generation (approved reference)"}.get(f.get("mode"), "New")
    num = "—" if f.get("mode") == "none" else str(n + 1)
    if f.get("mode") != "none": n += 1
    o.append("| %s | [%s](#%s) | %s–%s | %s | %s |" % (num, f["id"], f["id"].lower(), t[0], t[1], f["title"], mode))
o.append("")
for f in F:
    sc = SC[f["scene"]]; t = TIMES[f["scene"]]
    o.append("---\n\n## %s\n" % f["id"])
    o.append("### %s — %s\n" % (f["id"], f["title"]))
    o.append("**1. Scene:** %s (scene %d of 54) · %s · %s · %s–%s (%s)\n" % (f["scene"], int(f["scene"][1:]), sc["act"], sc.get("day") or "—", t[0], t[1], t[2]))
    o.append("**2. Script moment:** %s\n" % sc["visual"])
    ml = moment(sc)
    if ml: o.append("\n".join("- " + x for x in ml) + "\n")
    o.append("Approved camera move (Stage 3): %s Image source (Stage 3): %s.\n" % (sc["camera"], sc["image"]))
    if f.get("mode") == "none":
        o.append("**3. Prompt:** none. %s\n" % f["subject"])
        o.append("**7. Reference:** `references/REF_MEERA_PHOTO_v2_thread_patch.webp`.\n")
        o.append("**10. Check:** %s.\n" % "; ".join(f["checks"]))
        continue
    o.append("**3. Prompt (paste into ChatGPT after uploading the images below):**\n")
    o.append("```\n" + prompt(f) + "\n```\n")
    o.append("**4. Camera:** %s\n" % f["camera"])
    o.append("**5. Character:** %s\n" % f["character"])
    o.append("**6. Environment and light:** %s\n" % f["environment"])
    o.append("**7. Attach, in this order:**\n" + "\n".join("%d. `%s`: %s" % (i, p, w) for i, p, w, _ in attach_list(f)) + "\n")
    o.append("**8. Avoid:** %s Plus the standard list in the prompt.\n" % f["avoid"])
    o.append("**9. Format:** 16:9 landscape, 1920 × 1080 or larger. Final file: `stage4/scenes/%s.webp`.\n" % f["id"])
    o.append("**10. Check before sending:**\n" + "\n".join("- [ ] " + c for c in f["checks"]) + "\n")
    if f.get("note"): o.append("**Note:** %s\n" % f["note"])
open(os.path.join(ROOT, "stage4", "07_scene_image_prompts.md"), "w", encoding="utf-8").write("\n".join(o))

# ---------------------------------------------------------------- attachment guide
g = ["# Part 2 · Stage 4b — Reference attachment guide\n",
     "Upload the files in the order shown; the prompt calls them Image 1, Image 2, ... All paths are under `stage4/`. "
     "If a WebP won't open on your device, tell me and I'll send PNG copies (same pixels).\n",
     "## The canonical references\n",
     "| Reference | File | Use |\n|---|---|---|"]
for k in ("REF_MEERA_PHOTO", "REF_WALL", "REF_RECORDER", "REF_HORIZON", "REF_IRA", "REF_IRA_SUIT", "REF_HALO", "REF_MERIDIAN"):
    g.append("| %s | `%s` | %s |" % (k, REF[k][0], REF[k][1]))
g.append("\nPart 1 frames are byte-identical copies of the Part 1 originals, in `part1_sources/`. Approved Part 2 frames go to `scenes/` as you approve them.\n")
g.append("## Per frame\n")
g.append("| Frame | Image 1 | Image 2 | Image 3 | Image 4 | Image 5 | Needs approved frame first |\n|---|---|---|---|---|---|---|")
for f in F:
    al = attach_list(f); cells = ["`%s`" % p.split("/")[-1].replace(".webp", "") if not p.startswith("scenes/") else "**approved %s**" % p.split("/")[-1][:-5] for _, p, _, _ in al]
    cells += [""] * (5 - len(cells))
    dep = ", ".join(a[1] for a in f["attach"] if isinstance(a, tuple)) or "—"
    if f.get("mode") == "none": cells = ["`REF_MEERA_PHOTO_v2_thread_patch` (no generation)", "", "", "", ""]
    g.append("| %s | %s | %s |" % (f["id"], " | ".join(cells), dep))
g.append("\n## How often each reference is used\n")
use = {}
for f in F:
    for a in f["attach"]:
        k = a if isinstance(a, str) else "approved " + a[1]
        use.setdefault(k, []).append(f["id"])
g.append("| Reference | Frames |\n|---|---|")
for k in sorted(use, key=lambda k: (not k.startswith("REF"), k)):
    g.append("| %s | %s |" % (k, ", ".join(use[k])))
open(os.path.join(ROOT, "stage4", "07_reference_attachment_guide.md"), "w", encoding="utf-8").write("\n".join(g) + "\n")

# ---------------------------------------------------------------- checklist + tracking
c = ["# Part 2 · Stage 4b — Image generation checklist and tracker\n",
     "I review every frame you send against this list, its own checks in `07_scene_image_prompts.md`, and the Part 1 frames. "
     "**Only you approve a frame.**\n",
     """## Every frame

**Format**
- [ ] 16:9 landscape, 1920 × 1080 or larger (smaller is noted and scaled in finishing).
- [ ] One image, no panels, no captions, labels or logos. (A visible generator watermark is cropped in finishing; report it.)

**Text**
- [ ] No readable letters or numbers anywhere: screens, tablets, keys, calendar. Abstract glowing lines only.

**Ira**
- [ ] Matches REF_IRA: short black hair in a small low bun, charcoal thermal, rust-orange vest, dark-grey cargo trousers.
- [ ] Bracelet: thin **twisted** red-and-white cotton cord, on the **LEFT** wrist (S17). Not beads, not dots.
- [ ] Face never clearly visible: from behind, in shadow, or out of frame. (P33: jaw and right-eyebrow scar only, no eyes.)
- [ ] No EVA in Part 2: the suit appears only hanging in the locker (P43).
- [ ] Hands natural: five fingers, believable joints.

**HALO**
- [ ] Amber ring in a matte black round housing at head height, tiny lens; steady; never red; no face, body or avatar.

**Station**
- [ ] Rooms match Part 1: console nook (S01/S10), galley (S05/S18), bunk room (S19/S34), suit locker (S08/S10).
- [ ] Recorder identical to REF_RECORDER, under the console desk; seal intact in every frame.
- [ ] Bunk wall identical to REF_WALL (right panel from P17 on); no pencil marks, one red circle.
- [ ] Exteriors match REF_HORIZON: dish aimed up at Earth, jagged low ridges, red lights only at the station, **empty horizon**.

**Look**
- [ ] Part 1's grade: cold blue-black shadows, one warm amber accent; film grain; shallow depth of field.
- [ ] No extra people, objects, lights or structures.

**Meera**
- [ ] Any view of the family photo matches the approved REF_MEERA_PHOTO; if a generator redraws it, I composite the exact photo (as done for REF_WALL).
""",
     "## Tracking table\n",
     "| # | Frame | Scene | Prompt completed | Generated | Reviewed | Approved | Final filename |\n|---|---|---|---|---|---|---|---|"]
n = 0
for f in F:
    if f.get("mode") == "none":
        c.append("| — | %s | %s | n/a (approved reference) | n/a | n/a | ✅ (REF_MEERA_PHOTO, approved 7 Dec 2026) | `references/REF_MEERA_PHOTO_v2_thread_patch.webp` |" % (f["id"], f["scene"]))
        continue
    n += 1
    st = STATUS.get(f["id"], {})
    mk = lambda k: "✅" if st.get(k) else "☐"
    c.append("| %d | %s | %s | ✅ | %s | %s | %s | `stage4/scenes/%s.webp` |" % (n, f["id"], f["scene"], mk("generated"), mk("reviewed"), mk("approved"), f["id"]))
cnt = lambda k: sum(1 for f in F if f.get("mode") != "none" and STATUS.get(f["id"], {}).get(k))
c.append("\n**Totals:** 38 frames to generate · 38 prompts completed · %d generated · %d reviewed · %d approved.\n" % (cnt("generated"), cnt("reviewed"), cnt("approved")))
notes = [(k, v) for k, v in STATUS.items() if v.get("note")]
if notes:
    c.append("**Review notes:**\n" + "\n".join("- **%s:** %s. Candidate kept as `stage4/%s`." % (k, v["note"], v.get("candidate", "?")) for k, v in notes) + "\n")
open(os.path.join(ROOT, "stage4", "07_image_generation_checklist.md"), "w", encoding="utf-8").write("\n".join(c))
print("frames to generate:", len(GEN), "| scenes covered:", len(set(ids)), "| budget:", len(BUDGET))
