"""
Single source of truth for "India's Delimitation Bill Explained: Who Gains, Who Loses?" (CS Vault).

Every scene: chapter, asset type, narration line, visual, camera, transition, sound.
Run `python build.py` to regenerate the script, storyboard, prompts, graphics spec, CSV and SRT.

Asset types
  IMG      ChatGPT-generated still (prompt in 04_image_prompts.md)
  IMG+VEC  ChatGPT still with a vector overlay built in the edit (text/numbers never generated)
  VEC      vector graphic / infographic built in the edit (After Effects, Premiere, Resolve Fusion, Canva, Figma ...)
  MAP      map animation built in the edit on an official Survey of India base map
  FOOT     real documentary footage or photo, only if properly licensed. Each FOOT scene has a
           fallback ChatGPT prompt; use it if a licence cannot be confirmed.
  LOGO     existing CS Vault logo sting (unchanged)
"""

STYLE = ("Cinematic realistic documentary illustration, painterly photoreal finish, natural Indian light, "
         "rich but restrained colour: deep navy and charcoal shadows with warm saffron-amber highlights, "
         "subtle film grain, shallow depth of field, 16:9 landscape composition, 1920x1080.")

NEGATIVE = ("No text, no letters, no numbers, no signage, no captions, no newspaper headlines, no logos, "
            "no watermarks, no flags with lettering, no maps or map borders, no real politicians or "
            "recognisable public figures, no cartoon, anime or 3D-render look, no distorted hands.")

CHARS = {
    "K": ("Kavitha, a 38-year-old Tamil woman from Chennai, a schoolteacher: dark-brown skin, oval face, "
          "black hair in a long single braid with a small string of white jasmine, thin black-rimmed "
          "rectangular glasses, small gold stud earrings, a mustard-yellow cotton saree with a maroon border, "
          "a plain black analogue watch on her right wrist"),
    "M": ("Manoj, a 45-year-old man from Patna, Bihar, a small pharmacy owner: medium-brown skin, square face, "
          "short greying black hair, neat thin moustache, a sky-blue checked half-sleeve cotton shirt, "
          "dark-grey trousers, a steel-strap wristwatch on his left wrist"),
}

INK = "a short vertical line of violet-black indelible election ink on the left index fingernail"

# chapter code, title, number label
CHAPTERS = [
    ("C0", "Cold Open: Two Voters", ""),
    ("LOGO", "CS Vault", ""),
    ("C1", "Drawing the Map", "Chapter 1"),
    ("C2", "The Freeze", "Chapter 2"),
    ("C3", "The Southern Question", "Chapter 3"),
    ("C4", "April to November", "Chapter 4"),
    ("C5", "850 or 824?", "Chapter 5"),
    ("C6", "The Women's Reservation Link", "Chapter 6"),
    ("C7", "Lines on a Map", "Chapter 7"),
    ("C8", "The Vote", "Chapter 8"),
    ("C9", "What Happens Next", "Chapter 9"),
    ("C10", "What Is Fair?", "Closing"),
]

SCENES = []


def S(ch, kind, text, visual, cam, tr="cut", sfx="", chars="", gfx="", src="", hold=0.0, post=0.0):
    """hold = seconds before the narration starts (chapter card); post = extra seconds after it (let a graphic land)."""
    SCENES.append(dict(ch=ch, kind=kind, text=text, visual=visual, cam=cam, tr=tr, sfx=sfx,
                       chars=chars, gfx=gfx, src=src, hold=hold, post=post))


BASE = "Base: official Survey of India political map outline (see 04d, Map rules)."
PRS = "Source: PRS Legislative Research"

# ---------------------------------------------------------------- COLD OPEN
S("C0", "IMG", "Two voters. One in Chennai,",
  "Early morning outside a pale-yellow government school used as a polling station in Chennai. Kavitha stands in a "
  "quiet queue of voters under a neem tree, a plain white cloth awning above the gate, coconut palms behind, soft gold "
  "light and long shadows. Medium-wide shot, Kavitha in the right third looking ahead calmly.",
  "Slow push-in", tr="fade from black", sfx="Morning birds, distant auto-rickshaw, low drone begins", chars="K", hold=1.0)
S("C0", "IMG", "one in Patna.",
  "Hazy early-summer morning outside a red-brick government school used as a polling station in Patna. Manoj waits in a "
  "queue of voters, some holding umbrellas against the sun, a plain cloth awning, dusty neem trees, pale sun through haze. Medium-wide shot "
  "mirroring the previous frame, Manoj in the left third.",
  "Slow push-in (mirrors previous)", sfx="Warm breeze, a bicycle bell, crows", chars="M")
S("C0", "IMG", "Each casts a single vote for a single Member of Parliament.",
  f"Extreme close-up of a voter's left hand, {INK}, pressing a blue button on a cream-coloured electronic ballot unit "
  "inside a cardboard voting compartment. All candidate labels are out of focus and unreadable. Single soft side light.",
  "Macro slide left to right", tr="cut", sfx="Sharp electronic beep (EVM-style), drone swells")
S("C0", "VEC", "But an MP from Bihar speaks for far more people than an MP from Tamil Nadu.",
  "Split screen. Left: one MP icon above a block of person icons labelled 'Tamil Nadu MP'. Right: one MP icon above a "
  "visibly larger block labelled 'Bihar MP'. The right block keeps growing until it is about 1.8x the left.",
  "Static; icons build in rows", gfx="Ratio from PRS: a TN seat represents ~32% fewer people than the national average, a "
  "Bihar seat ~22% more (projected 2027 population). On-screen: 'People per MP (projected 2027)'. Small source line: "
  f"'{PRS}'.", src="PRS 132nd Amendment page")
S("C0", "IMG+VEC", "That's because Lok Sabha seats are still shared out using the 1971 Census.",
  "Archival-looking 1971 scene: a census enumerator in a white kurta and dark-framed spectacles sits on a charpoy in a "
  "village courtyard, writing in a large cloth-bound ledger while a family watches. Faded colour like a 1970s photo, "
  "slight vignette. The ledger pages show only blurred handwriting.",
  "Slow push-in", gfx="Overlay: a date stamp 'CENSUS 1971' in the corner (vector, typewriter font).",
  sfx="Film-projector flutter under the drone")
S("C0", "FOOT", "In December 2026, Parliament voted to change how India's political map is drawn.",
  "Licensed Sansad TV clip of the Lok Sabha in session during the delimitation debate (1-3 Dec 2026), wide angle, no "
  "identifiable close-ups needed. FALLBACK image: the exterior of a grand modern sandstone parliament building at dusk, "
  "seen from a broad lawn, warm lights in its windows, deep-blue sky.",
  "Slow lateral drift", sfx="Room tone of a large chamber, murmur")
S("C0", "IMG", "Not everyone agrees it found the right answer.",
  "A roadside tea stall in an Indian town at dusk: men and women of different ages sit on benches holding steel tea "
  "tumblers and folded newspapers with unreadable blurred print, mid-discussion, one gesturing. Steam rising, warm bulb "
  "light against a navy sky.",
  "Gentle handheld drift", sfx="Overlapping chatter (unintelligible), kettle hiss")
S("C0", "MAP", "And the decision isn't final yet.",
  "Dark screen. The India outline fades in as a fine light line; state boundaries glow faintly. A single bright dashed "
  "line starts drawing across the country and stops halfway, blinking.",
  "Slow push-in on map", gfx=BASE, sfx="Drone resolves to a single held note, then silence", tr="hard cut to logo")

# ---------------------------------------------------------------- LOGO
S("LOGO", "LOGO", "", "CS Vault logo sting, exactly as previous CS Vault videos (15 s, unchanged).", "As designed",
  tr="cut", sfx="Logo sting audio (built in)")

# ---------------------------------------------------------------- C1
S("C1", "MAP", "Every Lok Sabha seat is a piece of the map.",
  "India map. 543 parliamentary constituency boundaries fade in as thin amber lines, rippling outward from the centre.",
  "Slow push-in", gfx=BASE + " Constituency layer: ECI parliamentary constituencies (2008 delimitation), aligned to the "
  "SoI outline. Chapter card 'Chapter 1 - Drawing the Map' over the first 2 s.", tr="fade", sfx="Music: theme A enters (soft piano + strings)",
  hold=2.0)
S("C1", "MAP", "Delimitation decides two things: how many seats each state gets,",
  "Constituency lines dim; each state fills with a flat tone and its current Lok Sabha seat count counts up in its centre.",
  "Static wide", gfx=BASE + " Numbers: current seats per state (04d table, column 'Now'). Label '1: Seats per state'.")
S("C1", "MAP", "and where each constituency's boundary runs.",
  "Camera dives into Maharashtra; its 48 constituency boundaries draw themselves one by one.",
  "Zoom in to Maharashtra", gfx=BASE + " Label '2: Boundaries inside each state'.", sfx="Soft pen-scratch whooshes")
S("C1", "IMG", "The Constitution says it should be redone after every census:",
  "A thick hardbound book with a plain dark-blue cloth cover and a simple embossed gold border (no emblem, no lettering) "
  "rests on a dark teak desk beside a neat stack of blank census forms, lit by a brass desk lamp. Dust motes in the light.",
  "Slow push-in", sfx="Page turn")
S("C1", "VEC", "Article 82 for the Lok Sabha, Article 170 for state assemblies.",
  "Two clean text cards slide in side by side over a dark navy paper texture.",
  "Static; cards slide in", gfx="Card 1: 'Article 82 - Lok Sabha seats readjusted after each census'. Card 2: 'Article 170 - "
  "the same for state assemblies'. Max 8 words per line.")
S("C1", "IMG", "The work goes to an independent Delimitation Commission.",
  "A high-ceilinged government meeting room: three senior officials seen in three-quarter view from behind, seated at a long "
  "table covered with large hand-drawn terrain sheets and tracing paper (no legible labels). Tall windows, ceiling fans, "
  "afternoon light.",
  "Slow lateral drift", sfx="Ceiling fan, paper rustle")
S("C1", "VEC", "There have been four: in 1952, 1963, 1973 and 2002.",
  "A horizontal timeline draws left to right; four amber nodes pop in with years.",
  "Pan along timeline", gfx="Nodes: 1952, 1963, 1973, 2002. Label 'Delimitation Commissions'.", sfx="Four soft ticks")
S("C1", "IMG", "The idea: as populations grow and move, the map should keep up,",
  "A busy Indian railway platform at dawn, seen from a footbridge: families with suitcases and bundles, a long train "
  "arriving, motion blur on moving people, warm sodium lights fading into daylight.",
  "Slow tilt down from footbridge", sfx="Train horn, platform crowd")
S("C1", "VEC", "so every MP represents roughly the same number of people.",
  "A balance scale; equal-sized blocks of person icons appear under several MP icons; the scale settles level.",
  "Static", gfx="No numbers. Label: 'Roughly equal people per MP'.")

# ---------------------------------------------------------------- C2
S("C2", "IMG", "In the 1970s, India was pushing hard to slow population growth.",
  "Archival-looking 1970s village scene: a health worker in a white saree with a cloth shoulder bag talks to a circle of "
  "women seated under a banyan tree; children peek from behind; a whitewashed wall behind them has a faded painted mural "
  "of a small family (pictures only, no words). Faded colour photo look.",
  "Slow push-in", gfx="Chapter card 'Chapter 2 - The Freeze' over first 2 s.", tr="dip to black",
  sfx="Music: theme A, pulse added; light film flutter", hold=2.0)
S("C2", "IMG", "That created a dilemma.",
  "Close-up of an old brass weighing balance on a wooden desk, its two pans tilted unevenly, a single dramatic side light.",
  "Very slow push-in", sfx="Single low piano note")
S("C2", "VEC", "If seats followed population, states that brought their growth down would lose seats to states that didn't.",
  "Two abstract regions labelled 'Slower growth' and 'Faster growth'. Seat dots slide from the first to the second as "
  "their population bars change.",
  "Static", gfx="Generic diagram, no real states. Dots move left to right.")
S("C2", "VEC", "So in 1976, the 42nd Amendment froze each state's seat count on the 1971 Census,",
  "A row of state seat blocks; a padlock drops and locks them. Stamp '1971'.",
  "Static; lock drops", gfx="Text: '42nd Amendment - 1976'. Lock icon. '1971 Census'.", sfx="Metallic lock click")
S("C2", "VEC", "until after the 2001 Census.",
  "Timeline: a bar runs from 1976 to 2001 under the lock.",
  "Pan right", gfx="Labels 1976 -> 2001.")
S("C2", "VEC", "In 2001, the 84th Amendment extended it until the first census after 2026.",
  "The timeline bar extends from 2001 to 2026; label appears.",
  "Pan right", gfx="'84th Amendment - 2001'. Bar to '2026'. Note under: 'until the first census after 2026'.", sfx="Second lock click")
S("C2", "MAP", "The 2002 Commission redrew boundaries inside states,",
  "Inside one state (Karnataka), old constituency lines morph into new ones; the state's outer border stays still.",
  "Zoom to Karnataka", gfx=BASE + " Show 'before/after 2008' constituency layers for one state (ECI). If pre-2008 layer "
  "unavailable, use a clearly labelled schematic instead of a real map.")
S("C2", "VEC", "but no state gained or lost a single seat.",
  "State seat counts shown with an unchanged 'tick' beside each.",
  "Static", gfx="Label: 'Seats per state: unchanged'.")
S("C2", "FOOT", "Half a century on, the Lok Sabha's 543 seats are still shared on 1971 numbers.",
  "Licensed wide shot/photo of the Lok Sabha chamber (Sansad TV / PIB, permission confirmed). FALLBACK image: a vast empty "
  "semicircular legislative chamber with tiered teal-green upholstered seats, warm ceiling light, seen from the upper gallery.",
  "Slow push-in", gfx="Overlay counter '543'.", sfx="Chamber room tone")
S("C2", "IMG", "And that census, Census 2027, is already under way.",
  "A present-day census enumerator, a young woman in a cotton kurta with a plain lanyard ID card (blank), holding a tablet "
  "with an unreadable glowing screen, speaks with a family at the door of a city apartment; potted plants, shoes outside.",
  "Slow push-in", sfx="Apartment ambience, door creak")

# ---------------------------------------------------------------- C3
S("C3", "MAP", "States like Tamil Nadu and Kerala brought their birth rates down early.",
  "India map; Tamil Nadu and Kerala glow amber, the other southern states softly.",
  "Push toward south India", gfx=BASE + " Label 'Birth rates fell earlier'. No numbers. Chapter card 'Chapter 3 - The Southern "
  "Question' over first 2 s.", tr="dip to black", sfx="Music: theme B (tabla pulse, low strings)", hold=2.0)
S("C3", "MAP", "Uttar Pradesh and Bihar grew faster.",
  "Camera pans north; Uttar Pradesh and Bihar glow teal.",
  "Pan north", gfx=BASE + " Label 'Population grew faster'.")
S("C3", "MAP", "Share seats purely by today's population, and the south shrinks.",
  "'What if' layer: dotted outlines; southern states' seat counters tick down, northern counters tick up.",
  "Pull out to full India", gfx=BASE + " Banner: 'What if seats followed population? (projection)'. Use only the PRS figures "
  "in the next two scenes.")
S("C3", "VEC", "Using projected 2027 population, PRS Legislative Research estimates",
  "A bar-chart frame builds with a source card.",
  "Static", gfx="Title: 'If seats followed projected 2027 population (543 seats)'. Source card: 'PRS Legislative Research'. "
  "Tag: 'Projection - not part of either Bill'.")
S("C3", "VEC", "Tamil Nadu would fall from 39 seats to about 29,",
  "Tamil Nadu bar shrinks from 39 to 29.",
  "Static", gfx="Tamil Nadu: 39 -> 29.")
S("C3", "VEC", "and Kerala from 20 to 14, while Uttar Pradesh and Bihar would gain.",
  "Kerala bar 20 -> 14; Uttar Pradesh 80 -> 92; Bihar 40 -> 50.",
  "Static", gfx="Kerala 20 -> 14; Uttar Pradesh 80 -> 92; Bihar 40 -> 50 (PRS).")
S("C3", "IMG", "For many in the south, that felt like a penalty for doing what the nation asked.",
  "Evening in a modest Chennai apartment: Kavitha sits on a cane sofa watching television news (screen glow only, nothing "
  "readable), her face lit blue-white, a stack of exercise books beside her, a ceiling fan turning.",
  "Slow push-in", chars="K", sfx="TV murmur (unintelligible)")
S("C3", "FOOT", "In March 2025, Tamil Nadu Chief Minister M.K. Stalin",
  "Licensed news-agency photo/footage of the Joint Action Committee meeting in Chennai, March 2025 (credit on screen). "
  "FALLBACK image: a long conference table in a hotel hall, delegates seen from behind, small microphones, bottled water, "
  "no faces, no banners.",
  "Slow lateral drift", gfx="Lower third: 'Joint Action Committee - Chennai, March 2025'.")
S("C3", "IMG", "gathered several states in a Joint Action Committee against any such cut.",
  "Wide shot of the same kind of conference hall: delegates in a mix of formal Indian attire, seen from the back of the "
  "room, a speaker at a lectern far away and out of focus. No banners, no text.",
  "Slow pull-out", sfx="Applause, distant")
S("C3", "IMG", "But there's another side.",
  "Manoj stands at the shutter of his small pharmacy in a crowded Patna lane at morning, rickshaws and pedestrians "
  "streaming past, medicine boxes behind him (labels unreadable).",
  "Slow push-in", chars="M", sfx="Busy street, cycle-rickshaw bells")
S("C3", "VEC", "Citizens of the fastest-growing states are under-represented today,",
  "People-per-MP bars: national average line; Bihar bar above the line, Tamil Nadu below.",
  "Static", gfx="Bihar ~22% above average; Tamil Nadu ~32% below (PRS, projected 2027).")
S("C3", "VEC", "and the gap widens every year.",
  "A year counter runs 1971 -> 2026 while a bracket between the two bars widens.",
  "Static", gfx="No invented numbers: bracket only, tag 'illustrative'.")

# ---------------------------------------------------------------- C4
S("C4", "FOOT", "The government's first attempt came in April 2026.",
  "Licensed exterior footage/photo of the Parliament building (PIB/Sansad TV). FALLBACK image: a grand modern sandstone "
  "parliament building in bright spring daylight seen across wide lawns and fountains, no signage visible.",
  "Slow push-in", gfx="Chapter card 'Chapter 4 - April to November' over first 2 s.", tr="dip to black",
  sfx="Music: theme C (ticking pulse, low synth)", hold=2.0)
S("C4", "VEC", "Its amendment Bill proposed a bigger Lok Sabha,",
  "A document card slides in.",
  "Static", gfx="Card: 'Constitution (131st Amendment) Bill - April 2026'.")
S("C4", "VEC", "sharing seats between states on the 2011 Census instead of 1971.",
  "'1971' card flips to '2011'.",
  "Static", gfx="Label: 'Seats between states: 1971 -> 2011'.", sfx="Card flip")
S("C4", "VEC", "On 17 April, it won 298 votes to 230.",
  "Two vote counters race up: 298 for, 230 against.",
  "Static", gfx="Date: '17 April 2026 - Lok Sabha'.", sfx="Counter ticks")
S("C4", "VEC", "A majority, but not enough.",
  "A horizontal threshold line slides in above the 298 bar.",
  "Static")
S("C4", "VEC", "Changing the Constitution needs a majority of the whole House and two-thirds of members present and voting:",
  "Two condition boxes with icons appear under the line.",
  "Static", gfx="'1. Majority of total membership'  '2. Two-thirds of members present and voting'. Label 'Article 368'.")
S("C4", "VEC", "about 352 that day. The Bill fell.",
  "Threshold line labelled 352; the 298 bar stops short and turns muted red.",
  "Static", gfx="'Needed: 352 (528 voting)'. 'Result: defeated'.", sfx="Low thud")
S("C4", "IMG", "On 30 November, the government withdrew the two linked Bills",
  "Close-up of hands placing two tied cardboard file folders (blank covers, red cloth tape) into a wooden archive tray on a "
  "government office desk, late light.",
  "Slow tilt down", sfx="Paper, drawer close")
S("C4", "VEC", "and introduced three new ones:",
  "Three document cards slide in from the right.",
  "Static", gfx="Date: '30 November 2026'.")
S("C4", "VEC", "a 132nd Amendment Bill, a new Delimitation Bill, and one for Union Territories.",
  "Each card highlights as it is named.",
  "Static", gfx="1 'Constitution (132nd Amendment) Bill, 2026'  2 'Delimitation (Second) Bill, 2026'  3 'Union Territories Laws "
  "(Amendment) Second Bill, 2026'.")
S("C4", "VEC", "The key change: instead of reshuffling seats between states,",
  "Small animation of seats moving between states (the April approach) is struck through.",
  "Static", gfx="Label 'April: reshuffle between states' with a strike-through.")
S("C4", "MAP", "every state grows by the same 50 percent,",
  "Every state pulses once and its seat counter rises by half.",
  "Static wide", gfx=BASE + " Label 'Every state +50%'. Counters: 'Now' -> 'Bill' column of 04d table.", sfx="Rising shimmer")
S("C4", "VEC", "and each state's share stays on the 1971 pattern until 2051.",
  "A share ring (donut) of states stays identical while it grows in size; lock icon '2051'.",
  "Slow push-in", gfx="Label: 'Shares between states frozen until 2051'.")
S("C4", "VEC", "So two censuses now do two different jobs.",
  "Split screen: left panel '1971 Census', right panel 'Latest published Census'.",
  "Static", gfx="Key explainer frame - keep on screen long enough to read.", sfx="Soft chime", post=1.0)
S("C4", "MAP", "1971 decides how many seats each state gets.",
  "Left panel active: India map with seat counts per state.",
  "Static", gfx=BASE + " Label: '1971 -> seats per state'.")
S("C4", "MAP", "The latest published census, now 2011, decides the boundaries inside each state.",
  "Right panel active: zoom into one state, constituency boundaries redraw.",
  "Zoom into Gujarat", gfx=BASE + " Label: 'Latest published census (now 2011) -> boundaries inside each state'. Boundaries shown "
  "as an illustrative redraw, tag 'illustration'.")

# ---------------------------------------------------------------- C5
S("C5", "VEC", "You may have heard the number 850.",
  "A huge '850' fills the frame in amber.",
  "Slow push-in", gfx="Chapter card 'Chapter 5 - 850 or 824?' over first 2 s.", tr="dip to black",
  sfx="Music: theme C continues, brighter", hold=2.0)
S("C5", "VEC", "That's a ceiling, not a seat count.",
  "'850' slides up and becomes a dashed ceiling line over an empty hemicycle seat chart.",
  "Static", gfx="Label on line: 'Maximum allowed: 850'.")
S("C5", "VEC", "The Bill raises the Lok Sabha's maximum size from 550 to 850:",
  "The ceiling line rises from a '550' mark to '850'.",
  "Static", gfx="'Maximum: 550 -> 850'.")
S("C5", "VEC", "up to 815 members from states and 35 from Union Territories.",
  "The ceiling splits into two labelled segments.",
  "Static", gfx="'States: up to 815'  'Union Territories: up to 35'.")
S("C5", "IMG", "The real number comes from a formula:",
  "Close-up of a hand with a pencil working arithmetic on a lined ledger page beside an old calculator; the figures are "
  "blurred and unreadable; warm lamp light.",
  "Slow slide right", sfx="Pencil scratch")
S("C5", "VEC", "take today's 543 seats and add half. That's 814 and a half.",
  "Hemicycle shows 543 dots; equation builds beside it.",
  "Static", gfx="'543 + 50% = 814.5'.")
S("C5", "VEC", "States with an odd number of seats are rounded up,",
  "Example tile: Tamil Nadu 39 x 1.5 = 58.5 -> 59.",
  "Static", gfx="'Tamil Nadu: 39 x 1.5 = 58.5 -> 59'. Note: '19 states/UTs have odd counts'.")
S("C5", "VEC", "so PRS estimates about 824 in all.",
  "The hemicycle fills to 824 dots; a visible gap remains below the 850 ceiling.",
  "Slow push-in", gfx="'About 824 seats (PRS estimate)'  gap label '850 = ceiling'.", sfx="Rising tone resolves", post=1.5)
S("C5", "MAP", "Uttar Pradesh would go from 80 seats to 120.",
  "Uttar Pradesh highlighted, counter 80 -> 120.",
  "Zoom to UP", gfx=BASE)
S("C5", "MAP", "Tamil Nadu, from 39 to 59. Kerala, from 20 to 30.",
  "Tamil Nadu then Kerala highlighted with counters.",
  "Pan to south", gfx=BASE + " TN 39 -> 59; Kerala 20 -> 30.")
S("C5", "MAP", "The five southern states together, from 129 to about 195:",
  "Andhra Pradesh, Karnataka, Kerala, Tamil Nadu and Telangana glow as one group; a group counter 129 -> 195.",
  "Static", gfx=BASE)
S("C5", "VEC", "roughly the same share they hold today.",
  "Two share rings side by side: 23.8% (now) and 23.7% (Bill).",
  "Static", gfx="'Share now 23.8% (129/543)'  'Under the Bill 23.7% (195/824)'.")
S("C5", "IMG+VEC", "State assemblies also grow by half, and their upper limit rises from 500 to 650.",
  "A grand state legislative assembly chamber interior, empty, polished wooden benches in a horseshoe, carved wooden "
  "panelling, chandeliers, warm light; no emblems, no lettering.",
  "Slow push-in", gfx="Overlay: 'State assemblies +50%  |  Maximum 500 -> 650'.")

# ---------------------------------------------------------------- C6
S("C6", "IMG", "Why now? The government links it to women's representation.",
  "A group of Indian women of different ages and regions, in sarees and salwar kameez, walking up wide sandstone steps of "
  "a grand public building, seen from behind and slightly below, morning light, purposeful stride.",
  "Slow tilt up", gfx="Chapter card 'Chapter 6 - The Women's Reservation Link' over first 2 s.", tr="dip to black",
  sfx="Music: theme D (sarangi-like melody, soft strings)", hold=2.0)
S("C6", "VEC", "In 2023, Parliament passed the 106th Amendment,",
  "A document card.",
  "Static", gfx="'106th Amendment, 2023 (Nari Shakti Vandan Adhiniyam)'.")
S("C6", "VEC", "reserving one-third of seats in the Lok Sabha and state assemblies for women.",
  "Hemicycle: one-third of the dots glow amber, distributed across the chart.",
  "Static", gfx="'One-third of seats reserved for women - Lok Sabha and state assemblies'. Small note: 'Not Rajya Sabha or "
  "legislative councils'.")
S("C6", "VEC", "But it could only begin after a fresh delimitation.",
  "A chain link joins two cards: 'Women's reservation' and 'Delimitation'.",
  "Static")
S("C6", "VEC", "The new package keeps it:",
  "The amber third stays lit as the hemicycle grows to about 824.",
  "Static")
S("C6", "VEC", "reservation starts after the first delimitation under the new law, and lasts fifteen years.",
  "Timeline: 'First delimitation under the new law' -> a 15-year bar.",
  "Pan right", gfx="Bar label: '15 years'.")
S("C6", "IMG", "The government aims to have it in place for the 2029 election.",
  f"Morning queue of women voters outside a rural polling station, some holding up their left hands showing {INK}, "
  "smiling and chatting, mustard fields behind.",
  "Slow lateral drift", sfx="Village morning, conversation")
S("C6", "VEC", "That's partly why it picked 2011 for boundaries:",
  "Card: '2011 Census - for boundaries'.",
  "Static")
S("C6", "IMG", "detailed 2027 data, including figures for Scheduled Castes and Tribes, may not be ready in time.",
  "A large data-processing hall: rows of operators at computer terminals with stacks of paper forms tied in bundles, "
  "fluorescent light, screens glowing with unreadable data.",
  "Slow push-in", sfx="Keyboard clatter, hum")
S("C6", "VEC", "But 2029 is a goal, not a guarantee.",
  "'2029' with a question mark that holds.",
  "Static", gfx="'2029?'", sfx="Music dips")
S("C6", "VEC", "First the states must ratify, then a Commission must draft, consult on and finalise a new map.",
  "A vertical checklist builds, every box unticked.",
  "Static", gfx="Steps: 'States ratify' / 'Commission appointed' / 'Draft proposals' / 'Objections & hearings' / 'Final orders'.")
S("C6", "VEC", "Only then can reserved seats be fixed.",
  "Final step 'Reserved seats fixed' appears, greyed out.",
  "Static")

# ---------------------------------------------------------------- C7
S("C7", "IMG", "For many critics, the bigger worry isn't the number of seats.",
  "An old drafting table: a large sheet of tracing paper over an unlabelled hand-drawn terrain sketch of a fictional "
  "district (rivers, hills, roads, no text, no national borders), drafting tools, brass lamp, dim room.",
  "Slow push-in", gfx="Chapter card 'Chapter 7 - Lines on a Map' over first 2 s.", tr="dip to black",
  sfx="Music: theme E (tense low strings)", hold=2.0)
S("C7", "IMG", "It's where the lines go.",
  "Extreme close-up of a pencil tip drawing a single dark line across the tracing paper, graphite dust visible.",
  "Macro follow of pencil", sfx="Pencil line, amplified")
S("C7", "VEC", "Gerrymandering means drawing boundaries to help one party or weaken another.",
  "A fictional town map ('Fictional town - illustration') made of a grid of 25 house icons in two colours.",
  "Static", gfx="Colours: amber vs teal (no party colours). Tag 'Fictional example'.")
S("C7", "VEC", "You can squeeze an opponent's supporters into a few seats,",
  "Boundaries draw so that teal houses are concentrated into one district.",
  "Static", gfx="District winners shown with small amber/teal flags (no text).")
S("C7", "VEC", "or scatter them across many so they never form a majority.",
  "Boundaries redraw so teal houses are split across all districts; every district now goes amber.",
  "Static")
S("C7", "VEC", "The voters stay the same. Only the lines move.",
  "Houses stay frozen while the boundaries morph back and forth; winners flip.",
  "Static", sfx="Line-morph whooshes")
S("C7", "VEC", "Critics see two added risks.",
  "Two numbered warning cards.",
  "Static", gfx="'1 Old data'  '2 Who draws the lines'.")
S("C7", "IMG", "2011 data is fifteen years old and misses big shifts, like fast-growing cities.",
  "Aerial dusk view of the edge of a sprawling Indian city: new high-rise apartment towers and construction cranes "
  "rising beside old fields and a highway, lights coming on.",
  "Slow aerial push forward", sfx="City hum, distant construction")
S("C7", "VEC", "And the Commission is appointed by the Centre,",
  "Simple flow: 'Central government' -> 'Delimitation Commission'.",
  "Static")
S("C7", "IMG+VEC", "while its final orders cannot be challenged in court,",
  "A long colonnaded corridor of a grand Indian courthouse, empty, polished stone floor, light through tall arches; no "
  "signage, no lettering.",
  "Slow push-in", gfx="Overlay quote: orders 'shall not be called in question in any court' (Delimitation (Second) Bill, s.11(2)).")
S("C7", "IMG", "though the Supreme Court says it can step in if an order is manifestly arbitrary.",
  "A judge's bench in a high-ceilinged Indian courtroom: high-backed chairs, stacks of case files tied with red cloth tape, "
  "a wooden railing; no people, no gavel, no lettering.",
  "Slow lateral drift", gfx="Lower third: 'Supreme Court, 2024 (Kishorchandra Chhanganlal Rathod)'.")
S("C7", "VEC", "The government points to safeguards:",
  "Heading card.",
  "Static", gfx="'Safeguards in the Bill'.")
S("C7", "VEC", "a Supreme Court judge, serving or retired, as chair; election commissioners as members;",
  "Three icons appear in a row.",
  "Static", gfx="'Chair: serving/former SC judge'  'Chief Election Commissioner (or nominated EC)'  'State Election Commissioner'.")
S("C7", "IMG", "local MPs and MLAs as non-voting associates; and public hearings on draft maps.",
  "A public hearing in a district hall: citizens in a queue at a standing microphone, officials at a long table, a large "
  "unlabelled map sheet on an easel, ceiling fans, afternoon light.",
  "Slow push-in", gfx="Overlay: '5 MPs + 5 MLAs per state - non-voting'  'Draft - objections - final order'.")

# ---------------------------------------------------------------- C8
S("C8", "FOOT", "On 1 December, the Lok Sabha passed the package.",
  "Licensed Sansad TV footage of the Lok Sabha vote on 1 Dec 2026 (wide). FALLBACK image: a vast semicircular legislative "
  "chamber with tiered teal-green seats, filled with members seen from the upper gallery, anonymous at this distance, warm light.",
  "Slow push-in", gfx="Chapter card 'Chapter 8 - The Vote' over first 2 s. Date tag '1 December 2026'.", tr="dip to black",
  sfx="Music: theme C reprise; chamber murmur", hold=2.0)
S("C8", "VEC", "The constitutional amendment won 363 votes to 166,",
  "Vote counters: 363 for / 166 against.",
  "Static", gfx="'Lok Sabha - Constitution (132nd Amendment) Bill'.", sfx="Counter ticks")
S("C8", "VEC", "around ten votes above the two-thirds mark.",
  "Threshold line at 353; the 363 bar clears it by a small gap.",
  "Static", gfx="'Two-thirds of 529 voting = 353'. Gap label '+10'.")
S("C8", "FOOT", "On 3 December, the Rajya Sabha followed, 177 to 65.",
  "Licensed Sansad TV footage of the Rajya Sabha, 3 Dec 2026. FALLBACK image: a semicircular upper-house chamber with "
  "maroon-red upholstered seats seen from the gallery, members anonymous, warm light.",
  "Slow lateral drift", gfx="Overlay counters '177 for / 65 against'  date '3 December 2026'.")
S("C8", "VEC", "Each House had to agree separately: amendments can't go to a joint sitting.",
  "Two house icons, each gets its own tick; a 'joint sitting' icon is crossed out.",
  "Static", gfx="'No joint sitting for amendments'.")
S("C8", "IMG", "The Lok Sabha vote raised a second question.",
  "A single empty upholstered seat in a legislative chamber with a small desk microphone, shallow focus, the rest of the "
  "chamber dark.",
  "Very slow push-in", sfx="Music thins to a single held note")
S("C8", "VEC", "Reports say nine opposition MPs voted for the Bill against their party's instructions.",
  "Nine anonymous grey silhouettes appear under a tag 'REPORTED'.",
  "Static", gfx="No names, no faces, no party symbols.")
S("C8", "VEC", "But this is disputed.",
  "The tag changes from 'REPORTED' to 'DISPUTED'; silhouettes fade to half opacity.",
  "Static", sfx="Soft glitch")
S("C8", "VEC", "Some named MPs deny it, and no official voting record was public when the reports appeared.",
  "A document icon with a status line.",
  "Static", gfx="'Official division list: not published (as of 2 Dec 2026)'. Re-check before release.")
S("C8", "VEC", "Under India's anti-defection law, the Tenth Schedule,",
  "Card.",
  "Static", gfx="'Tenth Schedule - anti-defection law'.")
S("C8", "VEC", "an MP who defies the party whip can lose their seat, but it isn't automatic.",
  "Flowchart starts: 'Votes against whip' -> 'Possible disqualification' with a sign 'Not automatic'.",
  "Static")
S("C8", "VEC", "The party can excuse the vote within fifteen days: for this vote, until 16 December.",
  "A December calendar: 1 Dec circled, days 2-16 fill one by one.",
  "Static", gfx="'Party may condone within 15 days' -> '16 December'. Footnote: 'Tenth Schedule, para 2(1)(b)'.")
S("C8", "IMG", "Otherwise, a petition must be filed;",
  "Close-up of hands passing a tied cardboard file folder (blank cover) across a wooden counter in a government office.",
  "Slow push-in", sfx="Paper slide, stamp")
S("C8", "IMG+VEC", "the Speaker decides, and courts can review that decision.",
  "An empty high-backed presiding officer's chair on a raised wooden dais in a legislative chamber, lit by a single warm beam.",
  "Slow push-in", gfx="Flowchart completes: 'Petition' -> 'Speaker decides (para 6)' -> 'Courts can review'.")

# ---------------------------------------------------------------- C9
S("C9", "IMG", "Passing Parliament is not the finish line.",
  "A straight country road at dawn running through green fields toward the horizon, mist, a single milestone stone at the "
  "roadside (blank).",
  "Slow push forward", gfx="Chapter card 'Chapter 9 - What Happens Next' over first 2 s.", tr="dip to black",
  sfx="Music: theme F (hopeful piano, steady pulse)", hold=2.0)
S("C9", "VEC", "Under Article 368, amendments that change how states are represented in Parliament,",
  "A balance with 'Union' on one side and 'States' on the other.",
  "Static")
S("C9", "VEC", "or how the President is elected,",
  "Two icons light up beneath.",
  "Static", gfx="'Representation of states in Parliament'  'Election of the President (Articles 54-55)'.")
S("C9", "VEC", "also need approval from at least half of the state legislatures.",
  "Card with a half-filled circle.",
  "Static", gfx="'Article 368(2) proviso - ratification by at least half the states'.")
S("C9", "MAP", "This one does both, so at least 14 of India's 28 state assemblies must ratify it,",
  "India map with the 28 states outlined; counter '0 of 14 needed'.",
  "Static wide", gfx=BASE + " Do NOT fill any state until its ratification is confirmed; update before release.")
S("C9", "VEC", "each by a simple majority.",
  "Small assembly icon with a 'simple majority' tag.",
  "Static")
S("C9", "FOOT", "Then it goes to the President.",
  "Licensed photo/footage of Rashtrapati Bhavan (PIB). FALLBACK image: a grand domed sandstone presidential palace at dawn "
  "seen down a long ceremonial avenue, silhouetted against a pale sky, no flags with lettering.",
  "Slow push-in")
S("C9", "VEC", "Once an amendment has cleared every step, Article 368 says the President shall give assent.",
  "Quote card.",
  "Static", gfx="'Article 368(2): the President shall give his assent'. Note: 'No veto over a duly passed amendment'.")
S("C9", "VEC", "After that, a new Delimitation Commission must do its work",
  "A 'road to law' graphic: Lok Sabha ✓ - Rajya Sabha ✓ - 14 states - Assent - Commission - New map.",
  "Pan along road", gfx="Completed steps ticked; later steps outlined.")
S("C9", "VEC", "before any new seat exists.",
  "The road ends at 'New seats' (outlined, not filled).",
  "Static")
S("C9", "VEC", "Still unclear: how quickly the states will act,",
  "Three question cards; first highlights.",
  "Static", gfx="'Pace of state ratification'.")
S("C9", "VEC", "which census the final map uses, and whether it can be done before 2029.",
  "Second and third cards highlight.",
  "Static", gfx="'2011 or 2027 Census?'  'Ready before 2029?'.")

# ---------------------------------------------------------------- C10 CLOSING
S("C10", "FOOT", "Supporters see a fair compromise.",
  "Licensed exterior of Parliament at dawn. FALLBACK image: a grand modern sandstone parliament building at sunrise, "
  "pink-gold sky, lawns with dew, no signage.",
  "Slow push-in", gfx="Card 'What Is Fair?' over first 2 s.", tr="dip to black",
  sfx="Music: theme A returns (full strings)", hold=2.0)
S("C10", "MAP", "No state loses, every state grows, and women move closer to the seats they were promised.",
  "Every state glows gently as it grows; an amber third of the hemicycle appears in a corner inset.",
  "Slow pull-out", gfx=BASE)
S("C10", "MAP", "Critics see a larger House built on old data, the risk of politically drawn lines,",
  "Constituency lines flicker and shift faintly across the map.",
  "Static", gfx=BASE + " Shifting lines tagged 'illustration'.")
S("C10", "VEC", "and a long wait before every vote carries equal weight.",
  "Callback: the cold-open split screen of people-per-MP blocks, still unequal.",
  "Static")
S("C10", "IMG", "Both sides ask the same question:",
  "Kavitha on the small balcony of her Chennai apartment at dusk, looking out over rooftops and coconut palms, a cup of "
  "filter coffee in hand, thoughtful.",
  "Slow push-in", chars="K", sfx="Evening birds, distant traffic")
S("C10", "IMG", "what does fair representation look like in a country this large, and this diverse?",
  "Manoj on the flat rooftop of his Patna house at dusk, looking out over a hazy skyline and the Ganga in the distance, a "
  "cup of tea in hand, thoughtful.",
  "Slow push-in (mirrors previous)", chars="M", sfx="Evening birds, distant traffic, kites overhead")
S("C10", "MAP", "The answer will be drawn, quite literally, on India's map.",
  "The full India map draws itself in fine light lines, holds, then fades to black.",
  "Slow pull-out", gfx=BASE, tr="fade to black", sfx="Music resolves; 2 s silence", hold=2.5)
