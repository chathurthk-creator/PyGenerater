"""THE EIGHTH NAME v2 — single source for the shot list, Gemini prompts and references.

Each shot starts on narration line `L` (index into stories/the_eighth_name_v2.json, counted
across all scenes) and runs until the next shot.  `ref` lists the approved reference images
Gemini must be given.  `plate` means: no new image — reuse a reference/plate with an edit overlay.
"""

STYLE = (
    "Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 "
    "with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture "
    "with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep "
    "teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, "
    "gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise)."
)
AVOID = (
    "No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later "
    "in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, "
    "illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic "
    "'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police "
    "badges, insignia, name tags or flags. No extra people unless described."
)
FORMAT = ("16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); "
          "the final frame must be at least 1920x1080.")

# ── characters (fixed looks) ─────────────────────────────────────────────────
CHARACTERS = {
    "KABIR": (
        "Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10\", medium-brown skin, "
        "short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown "
        "eyes with a permanent faint crease between the brows. "
        "Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, "
        "steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired."
    ),
    "LEENA_NOW": (
        "Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, "
        "sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above "
        "the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): "
        "faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. "
        "Composed, exhausted, alert."
    ),
    "LEENA_2014": (
        "Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, "
        "cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low "
        "braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank "
        "ID card, thin black-thread bracelet on the right wrist."
    ),
    "MALIK_NOW": (
        "Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, "
        "light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, "
        "heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream "
        "half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold "
        "ring on the right hand. Warm manner that does not reach the eyes."
    ),
    "MALIK_2014": (
        "Dev Malik eleven years earlier: the SAME man as REF_MALIK_NOW at 52 — same face, moustache shape and "
        "gold ring — hair and moustache near-black rather than silver, same gold-rimmed glasses. Wardrobe: plain khaki police-style "
        "shirt with NO badges, insignia or name tag, or (off duty) a dark-brown leather jacket."
    ),
    "JOSEPH": (
        "Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive "
        "skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled "
        "hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a "
        "thin gold chain with a small cross. Guarded, kind, haunted."
    ),
    "SETHI": (
        "Vikram Sethi (seen only in an eleven-year-old photograph): an original fictional Indian man, 50, "
        "tall, slicked-back black hair, clean-shaven square jaw, confident smile. Wardrobe: tailored navy "
        "suit with no tie, open white collar, gold wristwatch."
    ),
}

# reference sheets to generate FIRST (in this order)
REFERENCES = [
    ("REF_KABIR", "Character reference sheet — Detective Kabir Sen", ["KABIR"],
     "A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: three "
     "views of the same man side by side — a front head-and-shoulders portrait, a three-quarter medium "
     "shot, and a full-length standing view. Identical face, hair, beard and clothes in every view."),
    ("REF_LEENA_NOW", "Character reference sheet — Leena Varma (present day)", ["LEENA_NOW"],
     "A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front "
     "head-and-shoulders portrait, left profile, three-quarter medium shot and full-length view of the same "
     "woman. Identical face, mole, hair and clothes in every view."),
    ("REF_LEENA_2014", "Character reference sheet — Leena Varma (eleven years earlier)", ["LEENA_2014"],
     "Attach REF_LEENA_NOW. A clean character reference sheet on a plain mid-grey studio backdrop: front "
     "head-and-shoulders portrait, three-quarter medium shot and full-length view. She must be clearly the "
     "same person as the attached reference, eleven years younger."),
    ("REF_MALIK_NOW", "Character reference sheet — Dev Malik (present day)", ["MALIK_NOW"],
     "A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front "
     "head-and-shoulders portrait, three-quarter medium shot and full-length view of the same man. Identical "
     "face, moustache, glasses, ring and clothes in every view."),
    ("REF_MALIK_2014", "Character reference sheet — Dev Malik (eleven years earlier)", ["MALIK_2014"],
     "Attach REF_MALIK_NOW. Exactly the same face as the attached man — same round face shape, broad nose, heavy-lidded eyes and moustache shape — only younger, with darker hair and moustache. Front head-and-shoulders portrait and three-quarter medium shot in the plain "
     "khaki shirt, plus a medium shot in the brown leather jacket. Clearly the same man, eleven years younger."),
    ("REF_JOSEPH", "Character reference sheet — Joseph D'Costa", ["JOSEPH"],
     "A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front "
     "head-and-shoulders portrait, three-quarter medium shot and full-length view of the same man."),
    ("REF_SETHI", "Character reference sheet — Vikram Sethi (eleven years earlier)", ["SETHI"],
     "A clean character reference sheet on a plain mid-grey studio backdrop: front head-and-shoulders "
     "portrait and three-quarter medium shot of the same man."),
    ("REF_REGISTER", "Prop reference — the leather hotel register (closed and open)", [],
     "Product-style photograph on a dark walnut desk under a single warm desk lamp, two views side by side: "
     "(1) a thick old hotel guest register, closed: oxblood-brown leather cover, scuffed corners, gilt "
     "border lines with no lettering, a faded ribbon bookmark; (2) the same register lying open flat, "
     "showing two aged cream pages with faint printed column rules and horizontal ruled lines — every line "
     "EMPTY, no handwriting, no printed words. Top-down camera for view 2."),
    ("REF_STATION_PHOTO", "Prop reference — the railway-station photograph (2014)", ["LEENA_2014"],
     "Attach REF_LEENA_2014. A slightly faded colour photograph from about 2014, as the whole frame (not a "
     "photo of a photo): seven Indian women of different ages (about 24 to 55), builds, skin tones and "
     "clothing — saree, salwar kameez, jeans and kurta, a cardigan, a formal blouse — standing in a loose "
     "line outside the arched red-brick facade of a Victorian-era Indian railway station on an overcast "
     "afternoon, nobody smiling. None of the six wears a white shirt. Six stand close together; the seventh woman (Leena, from the reference) "
     "stands a step apart on the right, half-turned, a dark navy dupatta drawn over her "
     "head and across the lower half of her face, only her eyes and brow clearly visible, looking at the camera; holding a thick oxblood leather register against her chest. Natural 2010s "
     "consumer-camera look: slightly soft focus, muted faded colours, mild grain, no studio polish, no station signs or text."),
    ("REF_APARTMENT", "Location reference — Leena's safe-house apartment", [],
     "A bare one-room apartment on the edge of Bengaluru at night: grey-washed walls with paler rectangles "
     "where frames once hung, a plain wooden table, one wooden chair, a black metal desk lamp with a warm "
     "bulb, a single tall window with thin curtains looking out on sparse sodium streetlights and an "
     "unfinished concrete building. Wide shot, empty room, no people."),
]

# ── shots ────────────────────────────────────────────────────────────────────
# (id, first line, shot type, camera, subject, lighting, refs, edit note)
S = []


def shot(i, L, kind, camera, subject, light, refs=(), edit="", plate=None, at=0.0):
    """`at`: seconds into line L where the cut happens (for cutaways inside a long line)."""
    S.append(dict(id=i, L=L, kind=kind, camera=camera, subject=subject, light=light,
                  refs=list(refs), edit=edit, plate=plate, at=at))


# Chapter I — THE PACKAGE
shot("P01", 0, "Extreme close-up", "Locked-off, low angle across the desk surface; slow push-in in edit",
     "A brown-paper parcel tied with coarse jute twine on a dark wooden desk in a small apartment at night. "
     "Behind it, out of focus, a bedside digital clock glowing red (digits unreadable).",
     "Single cold streetlight through blinds striping the parcel; red clock glow; deep shadow.",
     edit="Overlay a small '2:17 AM' timestamp lower-left in the CS VAULT caption style.")
shot("P02", 1, "Medium shot", "Side-on at chest height; Kabir in the left third, doorway behind",
     "Kabir stands in his dim apartment doorway in his field jacket, rain-damp, holding the parcel and "
     "turning it over, looking for a sender's address that is not there.",
     "Stairwell tungsten spill behind him, cold blue room light on his face, rain on the window.",
     refs=["REF_KABIR"])
shot("P03", 2, "Close-up, top-down", "Overhead, his hands entering frame",
     "Kabir's hands peel back the brown paper to reveal the closed oxblood leather hotel register.",
     "Warm desk-lamp pool, everything outside it black; dust in the beam.",
     refs=["REF_KABIR", "REF_REGISTER"], edit="Register reveal: cinematic impact lands here.")
shot("P04", 3, "Insert, top-down", "Reuse REF_REGISTER open view; slow drift down the page",
     "(Plate) The open register page.", "As REF_REGISTER.", refs=["REF_REGISTER"],
     edit="Seven handwritten entries (date · name · room · city) written on in the edit, perspective-matched.",
     plate="REF_REGISTER (open view)")
shot("P05", 7, "Macro", "Extreme macro, raking light, very shallow focus",
     "Macro of dark-blue fountain-pen ink strokes pressed deep into aged cream paper, showing the groove "
     "and pressure of the nib; the writing itself is unreadable, abstract curves.",
     "Low raking tungsten light from the left so every groove casts a shadow.",
     edit="Edit graphic: the three identical crossed T's lifted from the page, side by side.")
shot("P06", 8, "Close-up", "Low angle along the open page toward the right margin",
     "(Plate) The open register, camera close to the right-hand margin beside the last entry.",
     "As REF_REGISTER, lamp lower.", refs=["REF_REGISTER"],
     edit="The margin note is written on in red-brown ink in the edit: 'If you find the eighth, do not let her leave.'",
     plate="REF_REGISTER (open view, low angle crop)")
shot("P07", 10, "Medium close-up", "Eye level across the desk, lamp in the foreground out of focus",
     "Kabir sits at his desk at night, the open register before him, reading glasses pushed up into his "
     "hair, very still, studying the page.",
     "Warm lamp from below-left, cold window light rim from behind.", refs=["REF_KABIR", "REF_REGISTER"])
shot("P08", 12, "Close-up", "Three-quarter on his face, monitor in the foreground out of focus",
     "Kabir in a dark police records room, his face lit by a computer monitor (screen not visible), "
     "expression hardening.", "Blue monitor light only; the room behind falls to black.",
     refs=["REF_KABIR"], edit="Edit graphic: 'NO RECORD' search result card, clean and minimal.")

# Chapter II — SEVEN NAMES
shot("P09", 14, "Wide establishing", "High corner angle, slow push in edit",
     "A Bengaluru police crime-branch office at night: rows of steel desks, ceiling fans, stacked case "
     "files tied with string; Kabir alone at the far desk under one lamp.",
     "Mostly dark; one warm desk lamp; city glow through barred windows.", refs=["REF_KABIR"])
shot("P10", 15, "Establishing (3 images, ~2.5 s each)", "Eye-level street views, slight dusk",
     "Three separate images: (a) the facade of an ageing three-storey hotel on a Bengaluru street, "
     "tree-lined, at dusk with traffic light trails; (b) a narrow North Kolkata lane with a faded colonial "
     "guesthouse with green wooden shutters and wrought-iron balconies, wet street, a yellow taxi; (c) a "
     "small hotel entrance on a cobbled Prague street with old stone facades and a gas-style lamp, "
     "evening drizzle.",
     "Blue-hour skies, warm practical lights, wet reflections.",
     edit="Small city lower-thirds in the edit: BENGALURU · KOLKATA · PRAGUE.")
shot("P11", 16, "Insert, top-down, then low angle", "Two crops of the register plate",
     "(Plate) The register page with the seven entries.", "As REF_REGISTER.", refs=["REF_REGISTER"],
     edit="Each name highlights as it is spoken (soft lamp-glow underline).", plate="REF_REGISTER + entries")
shot("P12", 23, "Close-up, top-down", "Overhead, shallow focus across the spread",
     "Seven passport-style identity photographs of seven different women (various ages and ethnicities) "
     "spread in a loose fan on a dark desk beside a closed passport cover; focus falls on two photos, the "
     "rest soft.", "Warm lamp from the top-left, heavy vignette.",
     edit="No readable text on any document.")
shot("P13", 24, "Macro", "(Plate) right-hand page, signature column",
     "(Plate) The signature column of the register.", "As REF_REGISTER.", refs=["REF_REGISTER"],
     edit="Seven identical signatures written on; a thin red outline gathers them.", plate="REF_REGISTER")
shot("P14", 25, "Medium shot", "Over-the-shoulder from behind Kabir, screens soft",
     "Kabir at a records terminal with three monitors in a dim police data room, scrolling, one hand on "
     "his beard.", "Cold monitor glow, green-grey fluorescent spill far behind.", refs=["REF_KABIR"])
shot("P15", 26, "Close-up, top-down", "Overhead, slow rotate in edit",
     "Kabir's hands laying out hotel receipts, check-in cards and thin missing-persons folders in two "
     "neat rows on a desk, pairing them by date; all paper blank or unreadable.",
     "Hard warm lamp, deep shadow.", refs=["REF_KABIR"],
     edit="Edit graphic: minimal timeline — seven check-ins, three disappearances, '≤ 48 h' brackets.")
shot("P15b", 27, "Graphic over plate", "(Plate) P15 dimmed",
     "(Plate) P15 dimmed to 30%.", "As P15.", refs=["REF_KABIR"],
     edit="The timeline graphic draws on: seven check-ins, three '≤ 48 h' brackets.", plate="P15")
shot("P16", 28, "Medium wide", "Static, symmetrical",
     "An empty office chair at a bank manager's desk at night, a jacket still on the chair back, a cold "
     "cup of tea, the computer screen dark.", "Single overhead fluorescent flickering, rest dark.")
shot("P17", 31, "Wide", "Through glass, static",
     "An empty glass-walled private-banking cabin high in a Bengaluru office tower at night, city lights "
     "beyond.", "Cool city glow, one desk lamp left on.")
shot("P18", 32, "Medium", "Eye level, shallow focus on the spectacles",
     "An old Kolkata accounts office: a wooden desk with a pair of spectacles left folded on a closed "
     "ledger, a ceiling fan still turning, peeling green walls.", "Late-afternoon light through dusty shutters.")
shot("P19", 33, "Wide", "Toward the window",
     "An empty modern consultancy office in Prague at night, rain on a tall window, Prague rooftops and "
     "spires blurred beyond.", "Blue-grey night, one desk lamp.")
shot("P20", 34, "Wide", "Low angle through locked glass doors",
     "The shuttered lobby of a collapsed corporation: chained glass doors, dust sheets over reception "
     "furniture, a dead potted plant, a blank wall where a logo has been removed.",
     "Dim emergency lighting, cold.")
shot("P21", 35, "Close-up", "Profile, window reflection doubling his face",
     "Kabir standing at the office window at night, the city's lights reflected over his face, "
     "realisation settling in.", "Cold window light, warm desk lamp edge on the far cheek.", refs=["REF_KABIR"])

# Chapter III — THE HOTEL ROOM
shot("P22", 38, "Wide establishing", "Street level, long lens compression",
     "A rainy North Kolkata street at night: yellow Ambassador taxis, tram lines shining, hand-pulled "
     "rickshaw, old balconied buildings, steam from a tea stall.",
     "Sodium streetlights, wet reflections, light mist.", edit="Lower-third: KOLKATA.")
shot("P23", 39, "Medium wide", "From the doorway into a dim hall",
     "The interior of the old guesthouse, now a storage godown: a colonial hall with a chequered tile "
     "floor, cardboard boxes and covered furniture stacked to the cornices, a wooden reception counter "
     "half buried. Joseph stands among the boxes, arms folded, unwelcoming.",
     "One bare tungsten bulb, grey daylight through high shutters.", refs=["REF_JOSEPH"])
shot("P24", 40, "Over-the-shoulder", "Over Kabir's shoulder (back of head only) onto Joseph",
     "Joseph holds the open register in both hands, staring at the page, all resistance gone from his face.",
     "Tungsten bulb above, soft falloff.", refs=["REF_JOSEPH", "REF_KABIR", "REF_REGISTER"])
shot("P25", 42, "Close-up", "Eye level, 85 mm feel",
     "Joseph speaking quietly, looking past camera into memory.",
     "Warm bulb from above-right, cool shutter light from the left.", refs=["REF_JOSEPH"])
shot("P26", 43, "Close-up", "Reverse angle",
     "Kabir listening, asking a careful question.", "Same light setup, reversed.", refs=["REF_KABIR"])
shot("P27", 44, "Extreme close-up", "Tight on eyes and glasses",
     "Joseph hesitates, eyes lowering behind his round glasses, unsettled.",
     "Bulb reflection in the lenses.", refs=["REF_JOSEPH"])
shot("P28", 46, "Medium (flashback)", "From inside a guesthouse room toward the window",
     "Flashback: a woman seen from behind (face never visible) standing at a street-facing window of an old "
     "guesthouse room, one hand on the curtain, watching the rainy lane below.",
     "Desaturated, softer grade; streetlight through rain.", edit="Flashback treatment: slight bloom, cooler.")
shot("P29", 47, "Close-up (flashback)", "At counter height",
     "Flashback: a woman's hand (no face) on the worn wooden reception counter beside a brass bell and an "
     "old wall rack of room keys; her shoulder and dark shawl at the frame edge.",
     "Warm reception lamp, darkness beyond.", edit="Her question appears only as narration/subtitle.")
shot("P30", 49, "Extreme close-up (flashback)", "Side angle at the mirror edge",
     "A woman's fingers sliding a yellowed envelope behind the frame of an old wall mirror; the mirror "
     "reflects only the dim room.", "Single lamp, soft.")
shot("P31", 50, "Close-up", "Hands only",
     "Joseph's knuckled hands passing the same yellowed envelope to Kabir's hands.",
     "Tungsten bulb, dust in the air.", refs=["REF_JOSEPH", "REF_KABIR"])
shot("P32", 51, "Insert", "Top-down, the photograph on the counter",
     "(Plate) The railway-station photograph lying on the wooden counter.",
     "Tungsten bulb.", refs=["REF_STATION_PHOTO"],
     edit="Composite REF_STATION_PHOTO onto the counter plate (or reuse the photo full-frame with a slow push).",
     plate="REF_STATION_PHOTO")
shot("P33", 53, "Insert", "Top-down",
     "The back of an old photographic print, aged cream paper with faint brown foxing, completely blank.",
     "Tungsten bulb.", edit="Handwriting added in the edit: 'Seven names. Seven lives. Nobody gets to choose who remembers them.'")
shot("P34", 55, "Close-up crop", "(Plate) push into the seventh woman",
     "(Plate) REF_STATION_PHOTO, slow push toward the woman standing apart.", "As the photo.",
     refs=["REF_STATION_PHOTO"], plate="REF_STATION_PHOTO (crop)")

# Chapter IV — THE CONNECTION
shot("P35", 58, "Medium", "Across the bench",
     "A forensic document laboratory in Bengaluru: a woman analyst in a lab coat studies the railway "
     "photograph under an illuminated magnifier while Kabir stands behind her, arms folded.",
     "Clinical cool-white bench light, dark lab beyond.", refs=["REF_KABIR", "REF_STATION_PHOTO"],
     edit="Lower-third: BENGALURU · FORENSIC DOCUMENT LAB (no chapter-title collision — see edit list).")
shot("P36", 59, "Macro", "Through a loupe",
     "Macro through a jeweller's loupe over the photograph, two of the women's faces sharp, clearly "
     "different people.", "Ring light of the loupe.", refs=["REF_STATION_PHOTO"])
shot("P37", 61, "Close-up", "Over the analyst's shoulder at a comparison monitor",
     "A video comparison microscope over the open register; on the monitor, magnified ink strokes side by "
     "side (abstract, unreadable).", "Monitor glow, cool.", refs=["REF_REGISTER"])
shot("P38", 64, "Wide establishing", "Low angle, slow tilt in edit",
     "A sleek glass corporate tower in Bengaluru's business district at night, half its floors dark, no "
     "logo or name on the building.", "Blue-hour sky, cold tower lights, amber street below.")
shot("P39", 65, "Wide", "From the doorway",
     "An abandoned director's corner office: a high-backed leather chair turned toward the window, an "
     "empty desk, a lighter rectangle on the wall where a portrait hung.",
     "Night city glow only.")
shot("P40", 66, "Medium", "Down a narrow aisle",
     "Kabir in a police records archive lifting the lid of a dusty case-file box, steel racks receding.",
     "Overhead tube light pooling on him, aisle falling to black.", refs=["REF_KABIR"])
shot("P41", 67, "Medium (2014)", "Across a cluttered desk",
     "Eleven years ago: Leena at a corporate records desk late at night, files stacked high, comparing "
     "two printouts, worried.", "Fluorescent office light, monitor glow; slightly warmer 2014 grade.",
     refs=["REF_LEENA_2014"])
shot("P42", 68, "Wide", "Static",
     "An emptied rented apartment: bare mattress on the floor, open empty cupboards, pale rectangles on "
     "the walls where photos hung, a single cardboard box by the door.",
     "Grey morning light.", edit="Edit graphic over a dimmed P42: COMPLAINT — missing · RECORD — deleted · APARTMENT — cleared.")
shot("P43", 71, "Medium", "Through a half-open door",
     "An elderly Indian mother in a cotton saree sitting on a bed in a modest Bengaluru home, holding a "
     "framed photograph turned away from camera.", "Soft window light, muted.")
shot("P44", 72, "Medium close-up", "Eye level",
     "Kabir at his desk late at night, files spread around him, rubbing his eyes.",
     "Lamp and monitor light.", refs=["REF_KABIR"])
shot("P45", 73, "Close-up", "Top-down on a file",
     "A small ID photograph of young Leena paper-clipped to the corner of a plain buff personnel file "
     "(no writing), neutral expression.", "Desk lamp.", refs=["REF_LEENA_2014"])
shot("P46", 75, "Composite", "Edit split-screen",
     "(Plate) P45 ID photo beside the P34 crop of the woman apart.", "—",
     refs=["REF_LEENA_2014", "REF_STATION_PHOTO"], edit="Match-cut: the two faces align; title 'LEENA VARMA' in caption style.",
     plate="P45 + P34")

# Chapter V — THE EIGHTH NAME
shot("P47", 77, "Medium wide", "Eye level, lamp in the foreground",
     "Kabir alone in his apartment at night, the register open on the desk, rain on the window.",
     "One lamp, deep blacks.", refs=["REF_KABIR", "REF_REGISTER"])
shot("P48", 78, "Macro, raking light", "Lens nearly flat to the page",
     "The register page under a torch held almost flat to the paper: faint embossed grooves of earlier "
     "handwriting catch the light as tiny shadows (unreadable).",
     "Hard low torchlight from one side, everything else black.", refs=["REF_REGISTER"])
shot("P49", 80, "Close-up", "Over gloved hands",
     "A forensic technician's gloved hands passing a pale grey electrostatic film and fine dark toner "
     "over the page in a lab.", "Cool lab light.")
shot("P50", 81, "Macro", "(Plate) the eighth line under raking light",
     "(Plate) P48 raking-light plate.", "As P48.", refs=["REF_REGISTER"],
     edit="The eighth name 'Leena Varma' and the date develop out of the grooves, then a red circle on the date.",
     plate="P48")
shot("P51", 85, "Wide establishing", "Long lens down a corridor of units",
     "A run-down self-storage yard on the outskirts of Bengaluru at night: rows of rusted roll-up shutter "
     "units, one shutter half open, weeds through cracked concrete.",
     "Sodium floodlights, mist, long shadows.")
shot("P52", 86, "Close-up", "Static, CCTV-high angle",
     "A gloved hand at a scratched keypad beside a storage-unit shutter, seen from a high security-camera "
     "angle.", "Harsh single floodlight, slight green CCTV tint.",
     edit="Edit graphic: access-log card, entries reveal 'MALIK, D. (RETD.)' on 'Inspector Dev Malik'.")
shot("P53", 88, "Wide", "High CCTV angle",
     "A heavyset older man in a brown sweater vest walking away from an open storage unit at night, "
     "carrying a wrapped parcel, his face turned away.", "Sodium light, grainy.",
     refs=["REF_MALIK_NOW"])
shot("P54", 90, "Close-up", "Through a rain-streaked windscreen",
     "Kabir in his parked car at night, recognising the name, jaw tight.",
     "Streetlight through rain, dashboard glow.", refs=["REF_KABIR"])
shot("P55", 91, "Medium (2014)", "Press-photo style",
     "Eleven years ago: Malik in a plain khaki shirt standing at a wooden table of microphones at an "
     "indoor press briefing, camera flashes, papers in hand.", "Flash-lit, slightly overexposed 2014 look.",
     refs=["REF_MALIK_2014"])

shot("P56", 92, "Wide establishing", "From the doorway",
     "An old Bengaluru bungalow sitting room in the evening: carved wooden furniture, framed photographs "
     "(contents unreadable), Malik settled in an armchair, Kabir on the sofa opposite.",
     "Warm table lamps, dusk blue through the windows.", refs=["REF_MALIK_NOW", "REF_KABIR"])
shot("P57", 93, "Extreme close-up", "Side angle",
     "Malik's hand with the gold ring pouring tea from a steel kettle into two small glasses on a brass "
     "tray, steam rising.", "Warm lamp, steam backlit.", refs=["REF_MALIK_NOW"])
shot("P58", 94, "Close-up", "Eye level",
     "Malik speaking, measured, glasses low on his nose.", "Warm key, dark background.",
     refs=["REF_MALIK_NOW"])
shot("P58b", 94, "Close-up (reaction)", "Over Malik's shoulder onto Kabir",
     "Kabir listening to Malik, unreadable expression, tea glass untouched in his hand.",
     "Warm lamp key from the left.", refs=["REF_KABIR", "REF_MALIK_NOW"], at=6.0)
shot("P59", 95, "Close-up", "Reverse", "Kabir, sceptical, asking.", "Warm key from the lamp side.",
     refs=["REF_KABIR"])
shot("P60", 96, "Medium close-up", "Slightly low",
     "Malik leaning forward, elbows on knees, tea glass in hand, persuasive.", "Lamp light.",
     refs=["REF_MALIK_NOW"])
shot("P61", 97, "Close-up", "Over Kabir's hands",
     "Kabir's hands holding the railway-station photograph; Malik soft in the background.",
     "Lamp light.", refs=["REF_KABIR", "REF_STATION_PHOTO", "REF_MALIK_NOW"])
shot("P62", 100, "Close-up", "Tighter than P58",
     "Malik looking down into his tea, choosing his words.", "Lamp light, more shadow.",
     refs=["REF_MALIK_NOW"])
shot("P62b", 100, "Insert", "(Plate) the register handwriting under the lamp",
     "(Plate) REF_REGISTER open page with the seven entries, slow drift.", "Lamp light.",
     refs=["REF_REGISTER"], plate="REF_REGISTER + entries", at=6.0)
shot("P63", 101, "Two-shot", "Profile across the low table",
     "Kabir and Malik facing each other in profile across the brass tray, silence between them.",
     "Lamp between them, faces half lit.", refs=["REF_KABIR", "REF_MALIK_NOW"])
shot("P64", 103, "Medium", "Kabir soft in the foreground",
     "Malik turning his face to the dark window, avoiding Kabir's eyes.",
     "Cold window light on Malik, warm lamp on Kabir's blurred shoulder.", refs=["REF_MALIK_NOW", "REF_KABIR"])

# Chapter VI — THE FINAL ADDRESS
shot("P65", 106, "Wide", "Long lens, car approaching",
     "Kabir's car on an empty outskirts road at night, fog, sparse sodium streetlights, unfinished "
     "concrete buildings.", "Fog glow, headlights.", edit="Lower-third: BENGALURU · OUTSKIRTS · 11:52 PM (top-left safe area).")
shot("P66", 108, "Close-up", "Low, at the door edge",
     "Kabir's hand pushing open an unlocked apartment door; darkness beyond, a thin bar of lamp light.",
     "Stairwell tube light behind, lamp spill ahead.", refs=["REF_KABIR"])
shot("P67", 109, "Wide", "From the doorway",
     "(Use REF_APARTMENT) the bare room — table, chair, desk lamp — and a woman standing beside the window "
     "with her back to camera.", "Lamp and streetlight.", refs=["REF_APARTMENT", "REF_LEENA_NOW"])
shot("P68", 112, "Medium close-up", "Profile at the window",
     "Leena in profile at the window, the city's lights reflected on the glass, watching the street.",
     "Cold streetlight on her face, warm lamp rim behind.", refs=["REF_LEENA_NOW", "REF_APARTMENT"])
shot("P69", 113, "Medium", "From inside the room toward the door",
     "Kabir standing just inside the doorway, careful, hands visible.", "Lamp light.",
     refs=["REF_KABIR", "REF_APARTMENT"])
shot("P70", 114, "Close-up", "Eye level",
     "Leena turning from the window to face camera, steady, unafraid.",
     "Warm lamp key, cool window fill.", refs=["REF_LEENA_NOW", "REF_APARTMENT"])
shot("P71", 116, "Insert", "Top-down",
     "Kabir's hand placing the railway-station photograph on the bare wooden table under the lamp.",
     "Lamp pool.", refs=["REF_KABIR", "REF_STATION_PHOTO", "REF_APARTMENT"])
shot("P72", 118, "Close-up", "Slightly low",
     "Leena looking at Kabir, about to tell the truth.", "Lamp key.", refs=["REF_LEENA_NOW", "REF_APARTMENT"])

shot("P73", 120, "Extreme close-up", "Side angle",
     "Leena's hand (black-thread bracelet) pulling a photograph from a wooden table drawer.",
     "Lamp light.", refs=["REF_LEENA_NOW", "REF_APARTMENT"])
shot("P74", 121, "Full frame (2014)", "Candid long-lens photograph",
     "Eleven years ago, at night outside a hotel entrance: Malik in the brown leather jacket shaking hands "
     "with Vikram Sethi in a navy suit, both glancing sideways, a dark car waiting. Candid surveillance-"
     "style photo, slightly grainy.", "Hotel entrance light, night.",
     refs=["REF_MALIK_2014", "REF_SETHI"])
shot("P75", 122, "Insert", "Top-down",
     "The back of a photographic print, blank aged paper.", "Lamp.",
     edit="A handwritten date is added in the edit; caption: 'the day the case was closed'.")
shot("P76", 124, "Close-up", "Slow push",
     "Kabir's face as he understands, eyes moving from the photograph to Leena.",
     "Lamp key, darkness behind.", refs=["REF_KABIR", "REF_APARTMENT"])
shot("P77", 127, "Close-up (2014 flashback)", "Over her shoulder",
     "Eleven years ago: young Leena writing carefully in the oxblood register by lamp light in a small "
     "room, her hand and the page sharp (writing unreadable).", "Single lamp, warm.",
     refs=["REF_LEENA_2014", "REF_REGISTER"])
shot("P78", 128, "Wide", "From behind",
     "Malik at night carrying a parcel wrapped in brown paper toward the open storage unit, his back to "
     "camera.", "Sodium floodlight.", refs=["REF_MALIK_NOW"])
shot("P79", 129, "Macro", "(Plate) the eighth line",
     "(Plate) P50 raking-light register plate.", "As P48.", refs=["REF_REGISTER"],
     edit="Music drops out; 'Dev Malik' writes on in red ink and is circled.", plate="P48")

# Chapter VII — THE LAST ENTRY
shot("P80", 132, "Medium", "At the window",
     "Kabir on his phone by the apartment window, Leena blurred at the table behind him.",
     "Cold window light.", refs=["REF_KABIR", "REF_LEENA_NOW", "REF_APARTMENT"])
shot("P81", 133, "Extreme close-up", "Hands only",
     "Leena's hand placing a small black microSD card into Kabir's open palm.",
     "Lamp light glinting on the card's gold contacts.", refs=["REF_LEENA_NOW", "REF_KABIR", "REF_APARTMENT"])
shot("P81b", 134, "Close-up", "Laptop screen soft, Kabir's reflection in it",
     "A laptop in a dark room showing soft, unreadable rows of spreadsheet data and an audio waveform; "
     "Kabir's face faintly reflected in the screen.", "Screen glow only.", refs=["REF_KABIR"])
shot("P82", 136, "Two-shot", "Across the table, lamp between them",
     "Leena and Kabir seated opposite each other at the bare table, the railway photograph between them.",
     "Lamp light only.", refs=["REF_LEENA_NOW", "REF_KABIR", "REF_APARTMENT"])
shot("P82b", 137, "Close-up", "Over the table onto the photograph",
     "Leena's fingertips resting on the railway-station photograph on the table, her face soft and "
     "downcast at the top of frame.", "Lamp light.", refs=["REF_LEENA_NOW", "REF_STATION_PHOTO", "REF_APARTMENT"])
shot("P83", 139, "Wide, high angle", "From the apartment window looking down",
     "Police SUVs with red-and-blue lights pulling up on the wet street below, officers getting out "
     "(no markings legible).", "Red-blue strobes on wet tarmac, fog.")
shot("P84", 140, "Close-up", "Over Kabir's shoulder onto the register",
     "Kabir looking down at the open register on the table, red-blue light washing across the page.",
     "Lamp plus police light through the window.", refs=["REF_KABIR", "REF_REGISTER", "REF_APARTMENT"])
shot("P84b", 141, "Insert", "(Plate) the page, police light sweeping",
     "(Plate) REF_REGISTER open page with all seven names; red-blue light sweeps added in the edit.",
     "Red-blue wash.", refs=["REF_REGISTER"], plate="REF_REGISTER + entries")
shot("P85", 143, "Wide", "Long lens across a compound",
     "Dawn: Malik led out of his bungalow gate by two plain-clothes officers, morning mist, neighbours "
     "watching from balconies.", "Cold dawn light.", refs=["REF_MALIK_NOW"])
shot("P86", 144, "Wide", "Static",
     "The empty Kolkata guesthouse window from P28, at dawn, curtain still.", "Pale dawn.")
shot("P87", 145, "Wide", "Static",
     "A quiet Prague street at dawn, the small hotel from P10c, cobbles wet.", "Pale dawn.")
shot("P88", 146, "Medium wide", "From behind",
     "Leena walking out of a police station gate into bright morning sun, shawl around her shoulders, "
     "unhurried.", "Warm sunrise, first warm grade of the film.", refs=["REF_LEENA_NOW"])
shot("P89", 148, "Close-up", "Slow push",
     "The register closed on a desk in morning light, dust floating.", "Soft window daylight.",
     refs=["REF_REGISTER"])
shot("P90", 149, "Insert", "(Plate) final page",
     "(Plate) The open page with all eight names.", "Morning light grade.", refs=["REF_REGISTER"],
     edit="Final line; slow push onto the eighth name; fade to black.", plate="REF_REGISTER + entries")
