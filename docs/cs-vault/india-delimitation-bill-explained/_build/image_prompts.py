"""
Detailed ChatGPT image prompts for every image scene in the storyboard (IMG, IMG+VEC and FOOT fallbacks).
Keyed by storyboard scene ID. `check` must match the start of that scene's narration (build.py verifies it),
so prompts can never drift away from the approved storyboard.

Maps, charts, seat counts, statistics, constitutional diagrams and all on-screen text are NOT here:
they are vector graphics specified in 04d_graphics_and_maps_spec.md.
"""

STYLE_BLOCK = (
    "Cinematic realistic documentary illustration with a painterly-photoreal finish (like a high-end film still "
    "lightly painted over), natural Indian light, realistic proportions and textures, shallow depth of field, subtle "
    "35mm film grain (about 4%), gentle vignette. Consistent colour grade for the whole series: deep navy (#0E1A2B) "
    "and charcoal shadows, warm saffron-amber (#E8A33D) highlights, muted teal-green (#2F8F83) secondary tones, "
    "natural skin tones, slightly desaturated midtones. Calm, observational, documentary mood - never "
    "sensational, never cartoon-like.")

FORMAT = ("16:9 landscape, 1920x1080. If the tool can only make 1536x1024, compose so that a centred 16:9 crop "
          "keeps every important element (leave a little extra headroom and footroom).")

NEG = {
    "base": ("No text of any kind: no letters, words, numbers, captions, signage, banners with writing, posters, "
             "headlines, labels, watermarks or logos. No maps, map outlines, charts, graphs, diagrams or seat counts. "
             "No cartoon, anime, comic, 3D-render, plastic or over-saturated look. No extra or missing fingers, no "
             "distorted hands or faces, no duplicated people."),
    "people": ("Every person is an anonymous, ordinary member of the public: no resemblance to any real politician, "
               "official, judge, journalist or celebrity. No party colours worn as a statement, no party symbols, "
               "scarves, caps, badges or flags. No raised fists, slogans or rally imagery."),
    "official": ("Do not replicate or claim to show the exact architecture or interior of any specific real "
                 "building such as the Parliament of India or Rashtrapati Bhavan; keep it a believable, generic "
                 "Indian public building. No national emblem, no Ashoka lion capital, no state emblems, no portraits "
                 "on walls, no flags of any country, no nameplates, no readable signage."),
    "history": ("A generic period atmosphere only: no real historical figures, no specific real event, no "
                "slogans, no posters or wall paintings with writing, no recognisable campaign symbols."),
    "court": ("No gavel (Indian courts do not use one), no scales-of-justice statue, no judges' faces, no national "
              "or court emblems, no nameplates or signage."),
    "char": ("Keep the character IDENTICAL to the attached reference sheet: same face, age, skin tone, hairstyle, "
             "glasses or moustache, clothing colours and pattern, jewellery and watch side. Do not change the "
             "outfit, add accessories or make the person look like a celebrity."),
    "vote": ("The voting machine must look generic: buttons and a small lamp only, every label or candidate panel "
             "blurred and unreadable, no party symbols."),
}

K_SHORT = ("Kavitha (see REF_KAVITHA): 38, Tamil woman, warm dark-brown skin, oval face, thin black rectangular "
           "glasses, small maroon bindi, long single black braid with a small string of white jasmine, small gold "
           "stud earrings and a thin gold chain, mustard-yellow handloom cotton saree with a maroon border (pallu over "
           "the left shoulder) and a maroon short-sleeved blouse, black analogue watch on her RIGHT wrist")
M_SHORT = ("Manoj (see REF_MANOJ): 45, man from Bihar, medium-brown skin, square face, short side-parted black hair "
           "greying at the temples, neat thin black-and-grey moustache, clean-shaven, medium build with a slight "
           "paunch, sky-blue-and-white checked half-sleeve cotton shirt tucked into dark-grey trousers, black belt, "
           "steel-strap wristwatch on his LEFT wrist")

INK = "a short vertical line of violet-black indelible election ink on the left index fingernail"

P = {}


def img(sid, check, sub, cam, light, bg, people="", cont="", overlay="", neg=(), fallback=False):
    P[sid] = dict(check=check, sub=sub, cam=cam, light=light, bg=bg, people=people, cont=cont,
                  overlay=overlay, neg=("base",) + tuple(neg), fallback=fallback)


# ------------------------------------------------------------------ CH00 Cold open
img("S001", "Two voters.",
    sub="Kavitha stands in a short, orderly queue of voters outside a polling station set up in a government school "
        "in Chennai on election morning. She is placed on the right third of the frame, three-quarter view, facing "
        "screen-left toward the school gate; the queue recedes behind her.",
    cam="Eye level, medium-wide shot, 35mm lens feel, slight shallow focus on Kavitha, background softly blurred.",
    light="Early-morning golden light from screen-left, long soft shadows on dusty ground, gentle warm haze; "
          "amber highlights on her saree, navy-teal shade under the trees.",
    people=K_SHORT + ". Expression: calm, quietly purposeful, a faint patient half-smile. No ink on her finger yet "
           "(she has not voted). Other voters: a mix of ages, men and women in everyday clothes, all anonymous.",
    bg="A single-storey pale-yellow school building with green window shutters, a low compound wall, an iron gate, "
       "a plain white cloth awning on bamboo poles, a large neem tree and coconut palms beyond; a parked bicycle.",
    cont="Mirrors {S002} (Patna) in framing: Kavitha right third, Manoj left third.",
    neg=("people", "char"))
img("S002", "one in Patna.",
    sub="Manoj waits in a queue of voters outside a polling station set up in a red-brick government school in "
        "Patna on election morning. He is on the left third of the frame, three-quarter view, facing screen-right "
        "toward the gate - a mirror image of {S001}.",
    cam="Eye level, medium-wide shot, 35mm lens feel, shallow focus on Manoj, background softly blurred.",
    light="Hazy early-summer morning, pale sun diffused through dust, soft warm-white light from screen-right; "
          "muted teal shadows.",
    people=M_SHORT + ". Expression: patient, thoughtful, slightly squinting into the light. No ink on his finger "
           "yet. Other voters: anonymous men and women of different ages, a few holding plain umbrellas against the sun.",
    bg="An old red-brick school building with arched verandas, a whitewashed lower wall, a plain cloth awning on "
       "bamboo poles, dusty neem trees, a cycle-rickshaw parked by the gate.",
    cont="Same framing, lens and height as {S001}, flipped left-right.",
    neg=("people", "char"))
img("S003", "Each casts a single vote",
    sub="Extreme close-up of a voter's left index finger pressing a blue button on a cream-coloured electronic "
        f"ballot unit inside a grey cardboard voting compartment. The fingernail shows {INK}. Only the hand, the "
        "button and a small glowing red indicator lamp are sharp.",
    cam="Macro close-up, 85mm-macro feel, slightly low angle along the face of the machine, very shallow depth of "
        "field; the hand enters from screen-right.",
    light="A single soft side light from screen-left inside the dim compartment; warm amber on skin, cool grey on "
          "the machine, the small lamp glowing red.",
    people="An anonymous adult's hand and wrist only (no face), plain cotton sleeve.",
    bg="Out-of-focus grey cardboard walls of the voting compartment.",
    neg=("vote",))
img("S005", "That's because Lok Sabha seats",
    sub="An archival-looking 1971 village scene: a census enumerator in a white kurta and dark-framed spectacles sits "
        "on a wooden-framed charpoy (rope cot) in a mud-walled courtyard, writing in a large cloth-bound ledger on his "
        "knee, while a rural family of five (grandmother, parents, two children) stands and sits around him, watching.",
    cam="Eye level, medium shot, 50mm lens feel, enumerator slightly left of centre, family on the right.",
    light="Bright, flat 1970s daylight with faded colour like an old colour photograph: warm yellowed highlights, "
          "lifted blacks, soft vignette, fine grain, slight colour fading at the edges.",
    people="Enumerator: an anonymous man in his 30s, neatly combed hair, focused expression. Family: anonymous, "
           "period-appropriate simple cotton clothes, curious but relaxed expressions.",
    bg="Mud-plastered walls, a brass water pot, a tulsi plant in a clay stand, a buffalo tethered in the far "
       "background, a thatched roof edge. The ledger pages show only blurred, illegible handwriting.",
    overlay="Leave the upper-right corner calm and uncluttered for a vector date stamp added in the edit "
            "(the image itself contains no text or date).",
    neg=("people", "history"))
img("S006", "In December 2026, Parliament voted",
    sub="FALLBACK ILLUSTRATION (use only if licensed Sansad TV footage is unavailable): the exterior of a grand, "
        "modern, sandstone-coloured legislative building at dusk, seen across a wide manicured lawn, with warm light "
        "glowing from tall windows and colonnades. Shown as an evocative, non-literal impression - not an exact "
        "replica of any real building.",
    cam="Low eye-level wide shot from the far edge of the lawn, 24mm lens feel, building occupying the middle "
        "horizontal band, symmetrical but slightly off-axis (about 10 degrees).",
    light="Blue-hour dusk: deep navy sky with a last band of amber at the horizon, warm interior lights, soft "
          "reflections on a shallow pool or wet path in the foreground.",
    bg="Empty lawns, a few distant lamp posts, low hedges; no people, no vehicles.",
    neg=("official",), fallback=True)
img("S007", "Not everyone agrees",
    sub="A roadside tea stall in an Indian town at dusk. Five or six ordinary people of different ages and genders "
        "sit on wooden benches holding small steel tea tumblers and folded newspapers; two of them are in lively but "
        "friendly disagreement (one gesturing with an open hand), the others listening. Steam rises from a large "
        "aluminium kettle.",
    cam="Slightly high eye level, medium-wide shot, 35mm lens feel, the stall's counter on the left, the group in "
        "the centre-right; a natural documentary snapshot.",
    light="Warm tungsten bulb hanging over the stall against a deep navy evening sky; amber faces, teal shadows.",
    people="Anonymous townspeople: a grey-haired man in a white vest and lungi, a young woman in a salwar kameez, "
           "a middle-aged man in a shirt, a student with a backpack. Expressions: engaged, animated, good-humoured.",
    bg="A wooden tea cart with glass jars of biscuits, a corrugated tin roof, a street with blurred passing "
       "scooters and shop lights. Newspapers show only blurred, illegible print.",
    neg=("people",))

# ------------------------------------------------------------------ CH01
img("S013", "The Constitution says",
    sub="A thick hardbound book with a plain dark-blue cloth cover and a simple embossed gold border (no emblem, no "
        "lettering) rests on a dark teak desk beside a neat stack of blank printed-looking forms (lines only, no "
        "readable text). A brass desk lamp casts a pool of light; fine dust motes float in the beam.",
    cam="Three-quarter top-down angle (about 40 degrees), medium close-up, 50mm lens feel, book in the left-centre, "
        "lamp at upper right.",
    light="Single warm amber lamp key light, deep navy surroundings, polished wood reflections.",
    bg="Out-of-focus wooden bookshelves in darkness.",
    neg=("official",))
img("S015", "The work goes to an independent",
    sub="A high-ceilinged government meeting room. Three senior officials sit at a long polished table covered with "
        "large hand-drawn terrain sheets and tracing paper (rivers and contour lines only - no borders, no labels). "
        "They are seen in three-quarter view from behind and from the side, faces turned away or out of focus, "
        "studying the sheets; one points with a pencil.",
    cam="Elevated eye level from the back corner of the room, wide-medium shot, 28mm lens feel, strong perspective "
        "along the table.",
    light="Late-afternoon daylight through tall shuttered windows on the left, warm shafts of light, ceiling fans; "
          "navy shadows in the corners.",
    people="Three anonymous officials (two men, one woman) in their 50s-60s, formal Indian office wear (bandhgala, "
           "shirt and trousers, cotton saree). Calm, concentrated posture. Faces not identifiable.",
    bg="Cream-painted walls, wooden wainscoting, a wall clock without numerals, steel cupboards, files on a side table.",
    neg=("people", "official"))
img("S017", "The idea: as populations grow",
    sub="A busy Indian railway platform at dawn seen from a footbridge: families with suitcases and cloth bundles, "
        "workers carrying bags, a long passenger train pulling in, gentle motion blur on moving people to suggest "
        "flow and migration.",
    cam="High angle from a footbridge, wide shot, 24mm lens feel, platform running diagonally from lower-left to "
        "upper-right.",
    light="Dawn: sodium-yellow platform lights fading into pale blue daylight, light mist, steam and dust in the air.",
    people="Anonymous travellers of all ages; no faces in sharp close-up.",
    bg="Platform roof canopy on iron pillars, a long train in a neutral blue-grey livery with no visible lettering or "
       "numbers, overhead wires, distant city outline in haze.",
    neg=("people",))

# ------------------------------------------------------------------ CH02
img("S019", "In the 1970s, India was pushing",
    sub="An archival-looking 1970s village scene: a woman health worker in a plain white cotton saree with a cloth "
        "shoulder bag sits on a low mat under a large banyan tree, talking with a circle of seated village women; "
        "two children peek from behind the tree trunk. Behind them a whitewashed wall carries a faded painted mural "
        "of a small family (pictures only).",
    cam="Eye level, medium-wide shot, 35mm lens feel, health worker left of centre, the circle of women around her.",
    light="Soft, faded 1970s colour-photo look: warm yellowed highlights, lifted blacks, gentle vignette, fine grain.",
    people="Anonymous women of different ages in simple cotton sarees, attentive and relaxed expressions; the health "
           "worker friendly and explanatory.",
    bg="Packed-earth village square, a hand pump, a bullock cart in the far distance, thatched and tiled roofs.",
    neg=("people", "history"))
img("S020", "That created a dilemma.",
    sub="Close-up of an old brass weighing balance with two shallow pans on a dark wooden desk; the beam is tilted, "
        "one pan noticeably lower than the other. Both pans are empty.",
    cam="Low angle at desk level, close-up, 85mm lens feel, balance slightly right of centre, generous dark negative "
        "space on the left.",
    light="Single dramatic warm side light from the right, rim highlights on the brass, deep navy background.",
    bg="Plain dark background, faint wood grain on the desk.")
img("S027", "Half a century on, the Lok Sabha",
    sub="FALLBACK ILLUSTRATION (use only if licensed Lok Sabha footage or photos are unavailable): a vast, empty, "
        "modern semicircular legislative chamber with tiered rows of teal-green upholstered seats and wooden desks "
        "curving around a raised presiding platform. A respectful, generic impression - not an exact replica of "
        "the real Lok Sabha.",
    cam="High angle from the upper public gallery, wide shot, 24mm lens feel, the arc of seats filling the lower "
        "two-thirds of the frame.",
    light="Even, warm overhead light from a large patterned ceiling, gentle amber glow, navy shadows at the edges; "
          "quiet and solemn.",
    bg="Wood-panelled walls, the curve of galleries, an empty presiding chair (no emblem behind it).",
    overlay="Leave the upper-centre area calm for a vector number added in the edit.",
    neg=("official",), fallback=True)
img("S028", "And that census, Census 2027",
    sub="A present-day census enumerator - a young woman in a cotton kurta and dupatta with a plain blank lanyard ID "
        "card - stands at the open door of a city apartment, holding a tablet whose screen glows with unreadable "
        "content, talking with a smiling family (father, mother, grandmother, a child).",
    cam="Eye level, medium shot from the corridor side, 35mm lens feel, enumerator on the left in profile, family in "
        "the doorway on the right facing camera.",
    light="Natural daylight from a corridor window plus warm interior light from the flat; friendly, everyday mood.",
    people="All anonymous. Enumerator: mid-20s, hair tied back, professional and polite. Family: relaxed and helpful.",
    bg="An apartment corridor with potted plants, shoes neatly lined outside the door, a doormat with no lettering.",
    neg=("people",))

# ------------------------------------------------------------------ CH03
img("S035", "For many in the south",
    sub="Evening in Kavitha's modest Chennai apartment. She sits on a cane sofa watching the television news, "
        "leaning slightly forward with her hands folded; a stack of students' exercise books lies beside her.",
    cam="Eye level, medium shot from beside the TV (the screen itself is off-frame), 50mm lens feel, Kavitha centred "
        "slightly right.",
    light="Cool blue-white flicker of the TV on her face as key light, warm amber lamp in the background, a ceiling "
          "fan turning.",
    people=K_SHORT + f". If her left hand is visible, {INK}. Expression: thoughtful, a little concerned, "
           "listening carefully - not angry.",
    bg="A small living room: framed family photo (blurred faces), a brass lamp, a window with a blue night sky and "
       "coconut-palm silhouettes, a calendar with no readable text.",
    cont="Same outfit and accessories as {S001}.",
    neg=("char",))
img("S036", "In March 2025, Tamil Nadu Chief Minister",
    sub="FALLBACK ILLUSTRATION (use only if a licensed photo of the March 2025 Joint Action Committee meeting is "
        "unavailable): a long conference table in a hotel banquet hall, delegates seated along both sides and seen "
        "from behind, small table microphones, water bottles without labels, notepads. A generic meeting - not a "
        "reconstruction of the real event.",
    cam="Eye level from behind the last row of chairs, medium-wide shot, 35mm lens feel, table receding to the centre.",
    light="Warm chandelier light, soft amber highlights, navy shadows; formal, serious atmosphere.",
    people="Anonymous delegates in formal Indian attire seen only from the back or as distant, out-of-focus figures. "
           "No identifiable faces.",
    bg="Plain cream walls, heavy curtains, an empty lectern far away; no banners or backdrops.",
    neg=("people", "official"), fallback=True)
img("S037", "gathered several states",
    sub="Wide view of a similar conference hall from the back of the room: rows of seated delegates in a mix of formal "
        "Indian attire, a speaker standing at a distant lectern, completely out of focus.",
    cam="Eye level from the back of the hall, wide shot, 28mm lens feel, centre aisle leading the eye forward.",
    light="Warm overhead chandeliers, a soft spotlight on the distant lectern; amber and navy palette.",
    people="All anonymous, seen from behind; no identifiable faces, no party scarves or colours.",
    bg="Plain walls, curtains, no banners, no screens with content.",
    neg=("people", "official"))
img("S038", "But there's another side.",
    sub="Manoj stands at the raised rolling shutter of his small pharmacy in a crowded Patna lane in the morning, one "
        "hand resting on the counter, looking out at the busy street.",
    cam="Eye level from across the lane, medium shot, 35mm lens feel, Manoj centred in the shop opening, passers-by "
        "blurred in the foreground.",
    light="Bright morning light falling into the lane, warm amber on Manoj, cooler teal shade inside the shop.",
    people=M_SHORT + f". If his left hand is visible, {INK}. Expression: practical, observant, calm; a slight frown "
           "of thought.",
    bg="Shelves of medicine boxes with unreadable labels, a glass counter, a ceiling fan; the lane has cycle-rickshaws, "
       "pedestrians, tangled overhead wires, old two-storey buildings.",
    cont="Same outfit and accessories as {S002}.",
    neg=("char", "people"))

# ------------------------------------------------------------------ CH04
img("S041", "The government's first attempt",
    sub="FALLBACK ILLUSTRATION (use only if licensed exterior footage of Parliament is unavailable): a grand, modern, "
        "sandstone-coloured legislative building in bright spring daylight, seen across wide lawns and a long "
        "rectangular fountain pool. An impression, not an exact replica of any real building.",
    cam="Eye level, wide shot, 24mm lens feel, building in the upper-middle band, the pool leading the eye in.",
    light="Clear spring midday light, pale blue sky with a few soft clouds, gentle warm highlights on stone.",
    bg="Manicured lawns, trimmed hedges, a few distant trees; no people, no vehicles.",
    cont="Same building impression as {S006} (keep colour and massing consistent).",
    neg=("official",), fallback=True)
img("S048", "On 30 November, the government withdrew",
    sub="Close-up of two hands placing two tied cardboard file folders (plain blank covers, red cloth tape) into a "
        "wooden archive tray on a government office desk.",
    cam="Slightly high angle, close-up, 50mm lens feel, hands entering from upper-right, tray in the lower-left.",
    light="Late-afternoon window light from the left, warm amber on paper and wood, navy shadows.",
    people="Anonymous hands and white shirt cuffs only.",
    bg="Out-of-focus office: steel cupboard, a desk lamp, more stacked files.")

# ------------------------------------------------------------------ CH05
img("S061", "The real number comes from a formula",
    sub="Close-up of a hand holding a sharpened pencil, working arithmetic on a lined ledger page beside an old "
        "grey desk calculator; the written figures are soft and illegible.",
    cam="Top-down at about 60 degrees, close-up, 50mm lens feel, pencil tip at the lower-right third intersection.",
    light="Warm desk-lamp pool of light, dark navy surroundings, graphite sheen.",
    people="Anonymous hand only.",
    bg="Wooden desk, an eraser, a ruler; everything else falls into darkness.",
    neg=())
img("S069", "State assemblies also grow by half",
    sub="A grand, empty state legislative assembly chamber: polished wooden benches arranged in a horseshoe around a "
        "raised presiding platform, carved wooden panelling, a high ornate ceiling with chandeliers. A generic "
        "impression, not any specific real assembly.",
    cam="Eye level from the back of the horseshoe, wide shot, 24mm lens feel, symmetrical composition.",
    light="Warm chandelier light, amber glow on wood, navy shadows in the galleries; quiet and dignified.",
    bg="Visitor galleries, tall shuttered windows; no emblem, no portraits, no flags.",
    overlay="Leave the lower third calm and evenly toned for a vector overlay added in the edit.",
    neg=("official",))

# ------------------------------------------------------------------ CH06
img("S070", "Why now? The government links it",
    sub="A group of seven Indian women of different ages and regions walk up wide sandstone steps toward the "
        "colonnade of a grand public building, seen from behind and slightly below, mid-stride, purposeful.",
    cam="Low angle from the foot of the steps, wide-medium shot, 28mm lens feel, steps forming strong diagonals.",
    light="Bright morning sun from upper-left, warm amber on stone, soft teal shadows under the colonnade.",
    people="Anonymous women in a mix of sarees, salwar kameez and a kurta with trousers, some with handbags or "
           "files; faces not visible.",
    bg="A generic grand public building (columns, carved stone); no signage, emblems or flags.",
    neg=("people", "official"))
img("S076", "The government aims to have it",
    sub="A morning queue of women voters outside a rural polling station; three women in the foreground hold up their "
        f"left hands to show {INK}, smiling and chatting with each other.",
    cam="Eye level, medium shot, 50mm lens feel, the three women in the left two-thirds, the queue receding right.",
    light="Fresh morning light, soft warm highlights, light haze over the fields.",
    people="Anonymous rural women of different ages in colourful cotton sarees, one with her head covered; "
           "expressions cheerful and proud.",
    bg="A single-storey village school with a plain cloth awning, mustard fields in bloom behind, a neem tree.",
    neg=("people",))
img("S078", "detailed 2027 data",
    sub="A large data-processing hall: long rows of operators at computer terminals, bundles of paper census forms "
        "tied with string stacked beside each desk, a supervisor walking down the aisle.",
    cam="Elevated angle from the end of the hall, wide shot, 28mm lens feel, rows of desks converging to a vanishing "
        "point.",
    light="Cool fluorescent overhead light with screens glowing teal-blue, a warm window at the far end.",
    people="Anonymous operators, men and women in everyday office clothes, focused; faces small and not identifiable.",
    bg="Plain walls, ceiling fans, steel cupboards; screens show only blurred, unreadable data.",
    neg=("people",))

# ------------------------------------------------------------------ CH07
img("S082", "For many critics, the bigger worry",
    sub="An old wooden drafting table: a large sheet of translucent tracing paper lies over a hand-drawn terrain "
        "sketch of an imaginary landscape (rivers, hills and roads only), with drafting tools around it - set "
        "squares, a compass, pencils, an eraser.",
    cam="Three-quarter high angle, medium close-up, 35mm lens feel, the paper filling the frame diagonally.",
    light="A single brass lamp, warm amber pool of light, the room in deep navy darkness; slightly tense mood.",
    bg="Dark room, faint outline of a chair and shelves.",
    neg=())
img("S083", "It's where the lines go.",
    sub="Extreme close-up of a sharpened graphite pencil tip drawing a single bold dark line across tracing paper; "
        "fine graphite dust and paper fibres visible.",
    cam="Macro, very low angle almost at paper level, 100mm-macro feel, pencil tip on the right third, line "
        "extending toward camera-left.",
    light="Hard warm amber side light raking across the paper to show texture; the rest falls to navy darkness.",
    bg="Soft-focus tracing paper with faint abstract shapes underneath (not a map).",
    cont="Same pencil and paper as {S082}.",
    neg=())
img("S089", "2011 data is fifteen years old",
    sub="Aerial view of the edge of a sprawling Indian city: clusters of new high-rise apartment towers and "
        "construction cranes rising beside older low-rise housing, remaining farm fields and a highway with moving "
        "traffic lights.",
    cam="Drone-style aerial, oblique about 30 degrees downward, wide shot, 24mm lens feel, the city edge running "
        "diagonally from lower-left to upper-right.",
    light="Dusk: navy sky, amber city lights switching on, warm streaks of car headlights, light haze.",
    bg="Distant city skyline in haze; no recognisable landmark.",
    neg=())
img("S091", "while its final orders cannot be challenged",
    sub="A long, empty colonnaded corridor of a grand Indian courthouse: polished stone floor, a rhythm of tall arches "
        "and columns, light falling through the arches in bands.",
    cam="Eye level, centred one-point perspective, wide shot, 28mm lens feel.",
    light="Warm afternoon sun streaming through the arches, strong amber bands across the floor, cool navy shade "
          "between them; quiet and imposing.",
    bg="Stone walls, wooden benches along one side, a distant doorway; no people.",
    overlay="Leave the upper third calm for a vector quotation card added in the edit.",
    neg=("official", "court"))
img("S092", "though the Supreme Court says",
    sub="An empty judge's bench in a high-ceilinged Indian courtroom: a raised dark-wood bench with several "
        "high-backed leather chairs, stacks of case files tied with red cloth tape on the bench, a wooden railing "
        "in front, rows of empty lawyers' tables.",
    cam="Low angle from the well of the court, medium-wide shot, 35mm lens feel, bench centred.",
    light="Soft daylight from high windows, warm wood tones, gentle amber highlights, navy shadows; calm, serious.",
    bg="Panelled walls, ceiling fans, bookshelves of law reports with unreadable spines; no people.",
    neg=("official", "court"))
img("S095", "local MPs and MLAs as non-voting associates",
    sub="A public hearing in a district hall: a citizen stands at a standing microphone addressing a panel of "
        "officials seated at a long table on a low stage; a short queue of other citizens waits; a large unlabelled "
        "sheet showing only abstract coloured shapes stands on an easel beside the table.",
    cam="Eye level from the side of the hall, medium-wide shot, 35mm lens feel, citizen in the foreground left (back "
        "three-quarter view), panel in the background right.",
    light="Afternoon daylight from side windows, ceiling fans, warm and neutral; orderly, civic atmosphere.",
    people="Anonymous citizens of different ages (a farmer in a turban, a young woman with a notebook, an elderly "
           "man); anonymous officials whose faces are small and out of focus.",
    bg="Plastic chairs in rows, plain walls; no banners or signage.",
    overlay="Leave the lower third relatively calm for a vector overlay added in the edit.",
    neg=("people", "official"))

# ------------------------------------------------------------------ CH08
img("S096", "On 1 December, the Lok Sabha passed",
    sub="FALLBACK ILLUSTRATION (use only if licensed Sansad TV footage is unavailable): the same kind of modern "
        "semicircular legislative chamber as {S027}, now filled with members in session, seen from the upper "
        "gallery; members are tiny, anonymous figures in a mix of Indian formal wear.",
    cam="High angle from the upper public gallery, wide shot, 24mm lens feel, the arc of seats filling the frame.",
    light="Warm overhead light, amber glow, slight haze; busy but orderly.",
    people="Hundreds of anonymous members, too small to identify; no party scarves or symbols.",
    bg="Teal-green seats, wooden desks, galleries; no emblem, no screens with content.",
    cont="Same chamber design and colours as {S027}.",
    overlay="Leave the upper third calm for a vector date tag.",
    neg=("official", "people"), fallback=True)
img("S099", "On 3 December, the Rajya Sabha followed",
    sub="FALLBACK ILLUSTRATION (use only if licensed Sansad TV footage is unavailable): a modern semicircular upper "
        "house chamber with maroon-red upholstered seats, members in session seen from the gallery as small "
        "anonymous figures. A generic impression, not an exact replica of the real Rajya Sabha.",
    cam="High angle from the gallery, wide shot, 24mm lens feel, slightly off-centre.",
    light="Warm overhead light, deep red and amber tones, navy shadows.",
    people="Anonymous members, too small to identify; no party scarves or symbols.",
    bg="Maroon seats, wooden desks, galleries; no emblem, no readable displays.",
    overlay="Leave the lower third calm for vector vote counters.",
    neg=("official", "people"), fallback=True)
img("S101", "The Lok Sabha vote raised",
    sub="A single empty upholstered seat with a small desk and a slim gooseneck desk microphone in a legislative "
        "chamber; the seat is sharp, everything around it falls into shadow and soft focus.",
    cam="Eye level at seat height, close-medium shot, 85mm lens feel, seat on the right third.",
    light="One soft warm overhead pool of light on the seat, the rest of the chamber dark navy; quiet, uncertain mood.",
    bg="Blurred rows of identical teal-green seats receding into darkness; no nameplate.",
    cont="Seat colour matches the chamber in {S027} and {S096}.",
    neg=("official",))
img("S108", "Otherwise, a petition must be filed",
    sub="Close-up of hands passing a tied cardboard file folder (blank cover, red cloth tape) across a polished wooden "
        "counter in a government office; the receiving hands wait on the other side.",
    cam="Eye level at counter height, close-up, 50mm lens feel, file at the centre.",
    light="Warm window light from behind the counter, amber on wood and paper, navy shadows.",
    people="Two anonymous pairs of hands and sleeves (one in a white shirt, one in a dark jacket); no faces.",
    bg="Out-of-focus office shelves with bundled files.",
    cont="Same style of file folder as {S048}.",
    neg=())
img("S109", "the Speaker decides",
    sub="An empty high-backed presiding officer's chair on a raised wooden dais in a legislative chamber, upholstered "
        "in deep green leather, with a small desk in front.",
    cam="Low angle from the floor of the chamber, medium shot, 50mm lens feel, chair centred and slightly above "
        "eye level.",
    light="A single warm beam of light falling on the chair from above, the surroundings in navy darkness; solemn.",
    bg="Dark wood panelling behind the chair - plain, with no emblem, crest, flag or portrait.",
    overlay="Leave the left third calm for a vector flowchart added in the edit.",
    neg=("official",))

# ------------------------------------------------------------------ CH09
img("S110", "Passing Parliament is not the finish line.",
    sub="A straight country road at dawn running through green fields toward the horizon; a small blank stone "
        "milestone stands at the roadside in the foreground.",
    cam="Low angle at road level, wide shot, 24mm lens feel, the road vanishing at the centre of the frame.",
    light="Dawn mist, soft warm amber sunrise on the horizon, navy-blue sky above; hopeful, open mood.",
    bg="Rows of trees along the road, fields with light mist; no vehicles, no people.",
    neg=())
img("S116", "Then it goes to the President.",
    sub="FALLBACK ILLUSTRATION (use only if a licensed PIB photo or footage is unavailable): a grand domed sandstone "
        "palace seen at the end of a long ceremonial avenue at dawn, almost entirely in silhouette, its details lost "
        "in haze - an impression only, not an exact replica of Rashtrapati Bhavan.",
    cam="Eye level from the far end of the avenue, wide shot, 50mm lens feel (compressed perspective), building small "
        "at the centre of the frame.",
    light="Pale dawn sky with soft amber glow behind the silhouette, morning haze, navy foreground.",
    bg="Lines of trees and lamp posts along the avenue; no flags, no people, no vehicles.",
    neg=("official",), fallback=True)

# ------------------------------------------------------------------ CH10
img("S122", "Supporters see a fair compromise.",
    sub="FALLBACK ILLUSTRATION (use only if licensed exterior footage is unavailable): the same grand modern sandstone "
        "legislative building impression as {S041}, now at sunrise across dewy lawns.",
    cam="Eye level, wide shot, 24mm lens feel, building in the upper-middle band.",
    light="Sunrise: pink-gold sky, long shadows, dew glinting on the grass, gentle haze.",
    bg="Lawns and hedges; no people, no vehicles.",
    cont="Same building impression as {S006} and {S041}.",
    neg=("official",), fallback=True)
img("S126", "Both sides ask the same question",
    sub="Kavitha stands on the small balcony of her Chennai apartment at dusk, holding a steel tumbler of filter "
        "coffee, looking out over rooftops and coconut palms.",
    cam="Eye level from inside the balcony door, medium shot, 50mm lens feel, Kavitha in three-quarter profile on the "
        "left third, the view opening to the right.",
    light="Dusk: navy sky with a warm amber band on the horizon, a warm light spilling from the room behind her.",
    people=K_SHORT + f". If her left hand is visible, {INK}. Expression: calm, reflective, gently hopeful.",
    bg="Potted plants on the balcony ledge, a clothes line, rooftops with water tanks, palms, a distant temple "
       "gopuram silhouette (generic, no detail).",
    cont="Mirrors {S127} (Manoj): Kavitha faces screen-right, Manoj faces screen-left. Same outfit as {S001}.",
    neg=("char",))
img("S127", "what does fair representation look like",
    sub="Manoj stands on the flat rooftop of his house in Patna at dusk, holding a small glass of tea, looking out over "
        "a hazy skyline toward the river in the distance; a few kites in the sky.",
    cam="Eye level from behind and to the side, medium shot, 50mm lens feel, Manoj in three-quarter profile on the "
        "right third, the view opening to the left.",
    light="Dusk: navy sky, warm amber haze over the river, soft rim light on Manoj.",
    people=M_SHORT + f". If his left hand is visible, {INK}. Expression: calm, reflective, gently hopeful.",
    bg="A rooftop parapet, water tank, clothes line, neighbouring rooftops, the broad river glinting in the haze.",
    cont="Mirror of {S126} (Kavitha). Same outfit as {S002}.",
    neg=("char",))

# ------------------------------------------------------------------ reference sheets
REFS = {
    "K": dict(file="REF_KAVITHA.png", name="Kavitha", desc=(
        "Kavitha, a 38-year-old Tamil woman from Chennai, a secondary-school teacher. Average height, slim build. "
        "FACE: oval face, soft jawline, warm dark-brown skin, dark-brown eyes, thick straight eyebrows, a small maroon "
        "round bindi, thin black rectangular glasses. HAIR: black, centre parting, worn in a long single braid down "
        "her back with a small string of white jasmine pinned at the back of the head. JEWELLERY: small gold stud "
        "earrings, a thin gold chain. CLOTHING: a mustard-yellow (#D9A227) handloom cotton saree with a plain 3-inch "
        "maroon (#7A1F2B) border, pallu draped over the LEFT shoulder, a maroon short-sleeved blouse, simple brown "
        "leather sandals. WATCH: a plain black analogue watch on her RIGHT wrist. Baseline expression: composed, "
        "kind, thoughtful.")),
    "M": dict(file="REF_MANOJ.png", name="Manoj", desc=(
        "Manoj, a 45-year-old man from Patna, Bihar, who runs a small pharmacy. Average height, medium build with a "
        "slight paunch. FACE: square face, medium-brown skin, dark-brown eyes, a broad nose, clean-shaven except for "
        "a neat thin black-and-grey moustache. HAIR: short, black, side-parted, greying at the temples. CLOTHING: a "
        "sky-blue-and-white checked (#7FA7C9 on white, 2 cm checks) half-sleeve cotton shirt tucked into dark-grey "
        "(#4A4E57) trousers, a black leather belt, brown leather sandals. WATCH: a steel-strap wristwatch on his LEFT "
        "wrist. Baseline expression: practical, observant, warm.")),
}

THUMBS = {
    "T01_thumbnail_main.png": dict(
        sub="A dramatic high overhead view looking down into a vast, empty semicircular parliamentary chamber with "
            "hundreds of tiered upholstered seats in concentric arcs. About one-third of the seats, spread evenly "
            "across the arcs, glow with soft warm amber light; the rest are deep teal-green in shadow. Polished "
            "wooden desks; a raised presiding platform at the bottom centre. Generic chamber, not a replica.",
        cam="Top-down overhead at about 70 degrees, wide shot; the chamber fills the RIGHT 60% of the frame, the LEFT "
            "40% falls off into clean, very dark navy space (a vector India map and title are added there in the edit).",
        light="High contrast for a YouTube thumbnail: glowing amber seats, deep navy shadows.",
        bg="Dark surroundings; no galleries in detail.", neg=("official",)),
    "T02_thumbnail_alt.png": dict(
        sub="Extreme close-up of a hand holding a sharpened graphite pencil, drawing a single bold dark line across "
            "translucent tracing paper on a drafting table; graphite dust glints.",
        cam="Macro, low angle; pencil and hand in the RIGHT half, the LEFT half clean dark space for a title added "
            "in the edit.",
        light="Single warm amber side light, deep navy background, high contrast.",
        bg="Only soft abstract shapes under the paper (not a map).", neg=()),
}
