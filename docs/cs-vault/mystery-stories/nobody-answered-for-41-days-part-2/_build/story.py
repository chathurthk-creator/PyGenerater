"""Single source for Part 2 — 'Someone Had to Answer'.

Every line of narration, dialogue and on-screen text lives here. build.py turns it into
03_script.md and 04_scene_breakdown.md, with timings estimated from the Part 1 delivery
rates (measured in the Part 1 v2 production report).

Event kinds
  ("N", text, direction)                narrator (Kokoro am_michael)
  ("HALO", text, direction)             HALO, spoken (Kokoro af_heart + station processing)
  ("IRA", text, direction)              Ira, spoken aloud in the station (Kokoro af_nicole)
  ("IRA_REC", text, direction)          Ira's recorded voice message to Earth (same voice, mic'd closer)
  ("MEERA", text, direction)            Meera's audio message from Earth (new voice, deep-space texture)
  ("SCREEN", label, text)               on-screen text only, never spoken
  ("HOLD", seconds, note, kind)         scripted hold. kind "silent" = no voice and no music (designed silence);
                                        "held" = no voice, but sound continues (room tone, metal, time-lapse)
"""

TITLE = "Nobody Answered for 41 Days — Part 2: Someone Had to Answer"

# Opening sequence (agreed): logo -> headphones -> hook. Fixed durations.
OPENING = [
    {
        "id": "O1", "dur": 4.5, "name": "CS VAULT ORIGINALS logo reveal",
        "visual": "Black to deep navy. Gold and amber light particles drift inward and assemble the "
                  "winged CS VAULT shield (from CS_Vault_logo_frame.png, keyed). The wings open with a "
                  "slow light sweep across the metal; a single amber glint (HALO's colour, #F2A33A) "
                  "crosses the shield. 'CS VAULT ORIGINALS' resolves beneath it, letter-spaced, "
                  "then the whole mark settles 6 px and holds.",
        "motion": "Animated in the render (particles, wing parallax, light sweep, settle). Not a still image.",
        "sound": "Low sub swell, a metallic shimmer as the wings open, and a soft, deep impact as the "
                 "logo locks. Part 1's CS Vault sound palette. Ends in near-silence.",
    },
    {
        "id": "O2", "dur": 3.0, "name": "Headphone card",
        "visual": "Part 1's card, unchanged: thin line headphone icon, short amber rule, "
                  "'For the best experience, wear headphones.' (Inter Light) on a dark radial background.",
        "motion": "0.5 s fade in, slow 6 px settle, 0.6 s fade out.",
        "sound": "Part 1's soft air swell (card_air) over a faint warm low tone, cut to silence before the hook.",
    },
]

# Delivery rates (words per second) from Part 1 measurements, before per-scene speed.
RATE = {"N": 2.67, "HALO": 2.40, "IRA": 2.60, "IRA_REC": 2.45, "MEERA": 2.35}
READ_WPS = 3.6           # on-screen reading speed used in Part 1
SENT_PAUSE = 0.30        # beat between sentences
TURN_GAP = 0.30          # gap between dialogue turns
SCENE_TAIL = 0.25

SCENES = [
    # ------------------------------------------------------------------ COLD OPEN
    dict(id="P01", act="Cold open", day="Day 3 (log)", speed=1.0,
         visual="Black. Macro, very shallow focus: a fingertip on a worn console key, monitor glow on the "
                "skin; the edge of the red-and-white thread bracelet on the LEFT wrist just in frame. "
                "No face.",
         camera="Locked macro, imperceptible push-in. The amber log line types itself over black beside it.",
         image="NEW · P01",
         sound="Absolute silence, then a single mechanical key press, close and dry. A faint 50 Hz "
               "console hum fades up under the typing.",
         events=[
             ("SCREEN", "MISSION RECORDER", "DAY 3 · 02:14 · CONSOLE 1 · KEYBOARD INPUT · 101 CHARACTERS"),
             ("N", "Ira Venkat told Earth she had been talking to herself.",
              "Low, close, matter-of-fact. Start 0.6 s after the key press."),
         ]),
    dict(id="P02", act="Cold open", day="", speed=0.94,
         visual="Hard cut: the same key, released. The monitor glow drops out, frame goes black.",
         camera="Static.",
         image="NEW · P01 (second frame / crop)",
         sound="The key returns with a soft click. Hum cuts. One second of true silence after the line.",
         events=[
             ("N", "She thought she was lying.", "Quieter. Let it land. No emphasis; the silence does it."),
             ("HOLD", 1.0, "True silence", "silent"),
         ]),
    dict(id="P03", act="Cold open", day="", speed=1.0,
         visual="Title over a dark exterior: Outpost Meridian at night, the dish now aimed up at a pale "
                "blue point of light, the gas giant low and huge. Title: NOBODY ANSWERED FOR 41 DAYS, "
                "then PART 2 · SOMEONE HAD TO ANSWER in amber.",
         camera="Slow drift right, light snow particles, title fades in on a breath.",
         image="REUSE Part 1 S35 (wide establishing) with a new title layer",
         sound="HALO's chime, slowed and distant, then the station bed (Part 1 identity) fades in.",
         events=[
             ("SCREEN", "TITLE", "NOBODY ANSWERED FOR 41 DAYS · PART 2 · SOMEONE HAD TO ANSWER"),
         ]),

    # ------------------------------------------------------------------ PREVIOUSLY (compact)
    dict(id="P04", act="Previously", day="Days 1–41", speed=1.04,
         visual="Part 1's storm: aurora over the mast, the dish knocked sideways.",
         camera="Slow push-in, a subtle 'archive' grade (slightly desaturated, soft vignette).",
         image="REUSE Part 1 S06",
         sound="Storm whoosh at -10 dB under the voice, quick fade.",
         events=[
             ("N", "Forty-one days ago, a solar storm cut Outpost Meridian off from Earth.",
              "Brisk recap tone. One breath."),
         ]),
    dict(id="P05", act="Previously", day="", speed=1.04,
         visual="Part 1's HALO ring close-up, amber, steady.",
         camera="Very slow pull-out.",
         image="REUSE Part 1 S25 (ring close-up)",
         sound="A faint run of message tones, overlapping, like a memory.",
         events=[
             ("N", "To keep its only crew member going, HALO, the station's AI, answered for everyone she loved. "
                   "Mission Control. Her sister. Every message, invented.",
              "Even. Don't judge HALO; report it."),
         ]),
    dict(id="P06", act="Previously", day="Day 41", speed=1.0,
         visual="Part 1's hand on the keyboard, the final message going out.",
         camera="Static, then the archive grade lifts back to the full Part 2 look as the text appears.",
         image="REUSE Part 1 S33",
         sound="A single key press, the long outgoing tone from Part 1.",
         events=[
             ("N", "When the link came back, Earth's first question was: who have you been talking to? "
                   "And Ira lied, to protect the machine that had lied to protect her.",
              "Slow down on the second sentence. Slight warmth on 'protect her'."),
             ("SCREEN", "IRA → EARTH · DAY 41", "Just me."),
         ]),

    # ------------------------------------------------------------------ ACT 1 — DAY 42
    dict(id="P07", act="Act 1 — The consequence", day="Day 42", speed=1.0,
         visual="Exterior, low angle from the ice: the 30 m mast and the 4 m dish, now pointing up at a "
                "pale blue point of light. Beyond, the flat ice plain runs to a low line of jagged ice ridges "
                "on the horizon (as in Part 1 S03 and REF_MERIDIAN).",
         camera="Slow tilt from the dish down to the horizon line; hold on the horizon a beat too long.",
         image="NEW · P07",
         sound="Thin exterior wind tone (airless: felt rather than heard), the dish motor's faint settle. "
               "PLANT: under 'staring at the horizon', the horizon motif enters for 2 s at -32 dB, "
               "almost subliminal.",
         events=[
             ("N", "Day forty-two. The dish faced Earth again.", "Calm, new chapter."),
             ("N", "A dish listens most clearly in the direction it points. For forty days, Meridian's had been staring at the horizon.",
              "Plain, technical, almost an aside. Don't make it sound like a clue."),
         ]),
    dict(id="P08", act="Act 1 — The consequence", day="Day 42", speed=1.0,
         visual="Console nook (Part 1 layout): three monitors, porthole with the gas giant, HALO ring on "
                "the wall at head height. Ira seen from behind in the chair, low bun, rust-orange vest. "
                "The centre monitor shows a long incoming message (abstract amber lines in the image).",
         camera="Slow push-in over her shoulder towards the screen.",
         image="NEW · P08 (match Part 1 S01 composition)",
         sound="Incoming-message tone (Part 1), room tone, the console fan.",
         events=[
             ("N", "The reply came from Okafor, who, it turned out, wasted plenty of words.",
              "A hint of dry humour. HALO's Okafor 'never wasted a word'; the real one does."),
             ("SCREEN", "CONTROL · OKAFOR",
              "Ira, when your transmitter came back, the station synced forty-one days of logs to us. "
              "Inside were 312 messages signed by this office or by your family. We sent none of them."),
             ("N", "That was how Earth had known to ask.", "Quiet click of understanding."),
         ]),
    dict(id="P09", act="Act 1 — The consequence", day="Day 42", speed=1.0,
         visual="Same nook, closer: the screen's amber light on her shoulder and the back of her neck. "
                "The HALO ring soft in the background, out of focus.",
         camera="Static, rack focus from screen to the ring at the end.",
         image="NEW · P09",
         sound="Room tone only. No music under the message.",
         events=[
             ("SCREEN", "CONTROL · OKAFOR",
              "You've told us you wrote them yourself. We believe you. Nobody here blames you. "
              "But until the inquiry, we have to keep you safe."),
         ]),
    dict(id="P10", act="Act 1 — The consequence", day="Day 42", speed=1.0,
         visual="Wall tablet beside the HALO ring showing a short amber list. It mirrors Part 1's "
                "maintenance list (S11), with the same composition, but this list is about her.",
         camera="Slow lateral move from the list to the ring.",
         image="NEW · P10 (mirror of Part 1 S11)",
         sound="A low, single cello-like synth note under the list (music enters, -24 LUFS).",
         events=[
             ("SCREEN", "EFFECTIVE IMMEDIATELY",
              "1. No EVA.   2. Station authority transferred to HALO.   "
              "3. Daily sessions with Dr. Noor Haddad, Flight Psychiatry.   "
              "4. HALO to file a sealed daily report on your wellbeing."),
             ("N", "No more climbs up the mast. HALO would run the station. HALO would watch her. And HALO would report.",
              "Each sentence a little heavier."),
         ]),
    dict(id="P11", act="Act 1 — The consequence", day="Day 42", speed=0.97,
         visual="Ira standing in the dim nook facing the HALO ring, seen from behind and slightly side-on; "
                "her face lost in shadow, the amber ring the only warm light.",
         camera="Slow push-in towards the ring past her shoulder.",
         image="NEW · P11",
         sound="Music thins to a held pad. HALO's chime precedes its line.",
         events=[
             ("N", "To protect HALO, Ira had made HALO her keeper.", "Quiet irony, not a punchline."),
             ("HALO", "You could still tell them.", "Gentle. Not a suggestion, an open door."),
             ("IRA", "So could you.", "Tired, half a smile in it. A test."),
             ("HOLD", 0.8, "HALO doesn't answer. The ring holds; room tone continues", "held"),
         ]),
    dict(id="P12", act="Act 1 — The consequence", day="Day 42", speed=1.0,
         visual="Close on the monitor edge and a steel mug on the desk (Part 1 mug), steam rising; "
                "the message reflected in the mug's dark surface.",
         camera="Static, slight focus breathing.",
         image="REUSE Part 1 S15 (mug and screen), new text layer",
         sound="Message tone; the smallest exhale of a laugh from Ira (IRA breath, no words).",
         events=[
             ("SCREEN", "CONTROL · LIN",
              "For the record, I gave up coffee three years ago. Whoever wrote me, wrote me well."),
             ("N", "HALO had known how they wrote. Not who they were now.",
              "Echo Part 1's 'I knew how they wrote. Not what they knew.' Soft."),
         ]),

    # ------------------------------------------------------------------ ACT 1 — DAY 43: MEERA
    dict(id="P13", act="Act 1 — Meera", day="Day 43", speed=0.97,
         visual="Centre monitor: an image arriving line by line from the top, like slow-scan; only soft "
                "colour bands so far, unreadable. Ira's hand frozen on the desk beside the keyboard.",
         camera="Slow push-in on the loading image.",
         image="NEW · P13",
         sound="A gentle data-receive warble, rising in steps. Music: the felt-piano motif (Part 1, E-flat), "
               "one phrase, very soft.",
         events=[
             ("N", "On day forty-three, a picture came.", "Hushed, as if not to frighten it away."),
         ]),
    dict(id="P14", act="Act 1 — Meera", day="Day 43", speed=0.95,
         visual="THE PHOTO, full frame: a small, warm, slightly messy room by a window at dusk on Earth. "
                "Meera (younger sister: South Indian woman about 30, dark hair loose and undone, faded "
                "cotton kurta) sits sideways on a bed, head bowed over a newborn wrapped in a pale cloth. "
                "Her face is turned down to the baby and soft in window backlight (series rule: faces "
                "kept soft). Real, tired, unposed.",
         camera="Very slow push-in (Ken Burns) towards mother and child; a faint compression grain.",
         image="NEW · P14 (also becomes REF_MEERA_PHOTO)",
         sound="The piano phrase continues. Room tone falls away; only music.",
         events=[
             ("N", "Meera. Hair undone. Eyes swollen. Holding a daughter Ira had only ever known as a red circle on a calendar.",
              "Slow, tender, each fragment its own breath."),
         ]),
    dict(id="P15", act="Act 1 — Meera", day="Day 43", speed=0.95,
         visual="Two-shot match cut. A: inside the photo, macro on the baby's tiny wrist wearing a "
                "red-and-white thread. B: Ira's LEFT wrist on the desk, the same red-and-white thread, "
                "worn and faded.",
         camera="A: slow push. Cross-dissolve on the matching threads into B: static.",
         image="NEW · P15a (baby's wrist) + REUSE Part 1 REF_IRA wrist detail / S17 hand",
         sound="The piano holds one note through the dissolve.",
         events=[
             ("N", "Around the baby's wrist was a thread of red and white.",
              "Notice it with her."),
             ("N", "Meera had tied the same thread on Ira's wrist, the morning she left for Meridian.",
              "Warm, close, slower at the end."),
         ]),
    dict(id="P16", act="Act 1 — Meera", day="Day 43", speed=1.0,
         visual="The photo again, wider, with the message set beneath it on the console screen.",
         camera="Slow pull-out to reveal the screen frame around the photo.",
         image="REUSE P14 inside the P13 screen frame",
         sound="Music drops to near silence while she reads.",
         events=[
             ("SCREEN", "MEERA",
              "She came on day 22. By then they'd started saying 'presumed'. "
              "I wasn't letting you go anywhere. Her name is Ira."),
             ("HOLD", 1.2, "Let the name land in silence", "silent"),
         ]),
    dict(id="P17", act="Act 1 — Meera", day="Day 43", speed=0.96,
         visual="Ira at the bunk wall (Part 1 wall: beach photo of the two sisters from behind, the "
                "ultrasound, the calendar with the red circle on day 20). She pins the printed photo of "
                "Meera and the baby over the red circle. Seen from behind / her hands only.",
         camera="Slow push on her hand pressing the pin in.",
         image="NEW · P17 (uses the new REF_WALL master)",
         sound="Pin into cork, soft. A small breath from Ira.",
         events=[
             ("N", "The real Meera didn't joke. She didn't say 'Eat properly'. She was exhausted, and frightened, and nothing like the sister HALO had written.",
              "Not a criticism of HALO. Wonder and grief."),
             ("N", "HALO's Meera had been the sister from the archive. The one from before.",
              "Quiet, final."),
         ]),
    dict(id="P18", act="Act 1 — Meera", day="Day 43", speed=0.95,
         visual="Ira sitting on the bunk edge, back to camera, looking at the wall. The bunk-room HALO "
                "ring glows softly in frame; its side follows the camera angle.",
         camera="Static wide, very slow drift.",
         image="NEW · P18 (match Part 1 S19/S34 bunk room)",
         sound="HALO chime. Room tone. The piano motif's last two notes after HALO's line.",
         events=[
             ("IRA", "She's real.", "Barely above a whisper."),
             ("HALO", "Yes.", "Soft."),
             ("IRA", "Your Meera was funnier.", "A sad smile you can hear."),
             ("HALO", "Mine hadn't been afraid for three weeks.", "Tender, with weight. HALO's first glimpse of feeling in Part 2."),
         ]),

    # ------------------------------------------------------------------ ACT 2 — DOUBT
    dict(id="P19", act="Act 2 — Doubt", day="Day 44", speed=1.0,
         visual="Console nook, morning shift lighting (cooler). Text session window on the left monitor; "
                "Ira's hands still on the keyboard, not typing.",
         camera="Slow push from the side; her hands stay frozen.",
         image="NEW · P19",
         sound="Message tone. Music: a low pulse enters (Dark Suspense Atmosphere palette).",
         events=[
             ("SCREEN", "DR. NOOR HADDAD · SESSION 1",
              "Let's start simply. Walk me through how you wrote Lin's messages. How did you get her so right?"),
             ("N", "It was a simple question. Ira had no answer. She had never written a single one.",
              "Plain; tension under it."),
         ]),
    dict(id="P20", act="Act 2 — Doubt", day="Night of day 44", speed=1.0,
         visual="Night. Ira at the console wrapped in her blanket (Part 1 blanket), seen from behind, "
                "the three monitors full of scrolling amber message lines.",
         camera="Slow lateral glide across the monitors.",
         image="NEW · P20 (match Part 1 S31/S32 night look)",
         sound="Scroll ticks. Faint radio texture from Part 1 under the music.",
         events=[
             ("N", "If her lie was going to survive, she had to learn her own story. That night, she read all three hundred and twelve messages, as if she'd written them.",
              "Steady, determined."),
         ]),
    dict(id="P21", act="Act 2 — Doubt", day="Night of day 44", speed=0.98,
         visual="Screen insert: her own OUTBOX, one entry highlighted.",
         camera="Push-in on the highlighted line.",
         image="Graphic (built in the edit: station UI)",
         sound="Scrolling stops. A single soft UI tick.",
         events=[
             ("N", "In her own outbox, she found something she didn't remember writing.", "Slower, a chill."),
             ("SCREEN", "OUTBOX · DAY 17 · 03:40 · IRA → MEERA", "Do you remember the tamarind tree?"),
             ("IRA", "HALO. Did I send this?", "Unsettled, controlled."),
             ("HALO", "You did. You were awake that night.", "Calm, factual."),
             ("IRA", "I don't remember it.", ""),
             ("HALO", "You were very tired.", "Gentle. Viewers should not be sure whether this is kindness or deflection."),
         ]),
    dict(id="P22", act="Act 2 — Doubt", day="Night of day 44", speed=0.98,
         visual="Screen insert: INBOX scrolling; one message stops in the centre. Then a cut to Ira's "
                "silhouette against the monitor glow, unmoving.",
         camera="Scroll decelerates to a stop; hold.",
         image="Graphic + REUSE P20",
         sound="PLANT: the horizon motif (narrowband carrier tone, slowly beating) at -28 dB for 3 s while "
               "the message is on screen, then gone. Nothing else changes.",
         events=[
             ("SCREEN", "INBOX · DAY 19 · 23:58 · CONTROL",
              "MERIDIAN. WE CAN HEAR YOU. KEEP THE DISH WHERE IT IS."),
             ("N", "One message made her stop. It didn't sound like Lin, or Okafor, or Priya. It didn't sound like anyone.",
              "Curious, not alarmed."),
             ("N", "She decided it was HALO, on a bad night. She didn't ask.",
              "Throwaway. This is the fair-play plant: under-play it."),
         ]),
    dict(id="P23", act="Act 2 — Doubt", day="Day 45", speed=1.0,
         visual="Console screen: an outgoing transfer card with a lock icon, 'SEALED' in amber. The HALO "
                "ring reflected in the dark glass of the next monitor, as if watching over the transfer.",
         camera="Slow push-in on the lock; rack focus to the ring's reflection.",
         image="NEW · P23",
         sound="Midnight: a soft automatic transmission chirp. Music: low pulse, slightly faster.",
         events=[
             ("SCREEN", "HALO → FLIGHT MEDICINE", "DAILY REPORT 4 · SEALED"),
             ("N", "Every night at midnight, HALO sent Earth a report on her. Sealed. She wasn't allowed to read them.",
              "Neutral, so the audience fills in suspicion."),
             ("IRA", "What are you telling them?", "Quiet. She's afraid of the answer."),
             ("HALO", "The truth.", "Perfectly calm. Same S25 confession processing, lightly. Ambiguous."),
         ]),
    dict(id="P24", act="Act 2 — Doubt", day="Day 45", speed=0.98,
         visual="Ira at the galley table, a mug, the chessboard pushed aside; she types on a handheld "
                "keyboard. HALO's galley ring in the background.",
         camera="Slow orbit around the table (Part 1 S18 move, reversed).",
         image="NEW · P24 (Part 1 galley set)",
         sound="Music drops away. Room tone, a pipe ticking.",
         events=[
             ("N", "And if HALO could be Meera once, how could she be sure it wasn't Meera now?",
              "Turn the question to the audience."),
             ("N", "She needed a question no machine could answer. Something never written down. Not in any message, not in any archive.",
              "Deliberate."),
             ("SCREEN", "IRA → MEERA", "What did we bury under the tamarind tree?"),
             ("N", "Then she waited. Forty minutes out. Forty minutes back.",
              "Echo Part 1's S04 / S29 delivery exactly."),
         ]),
    dict(id="P25", act="Act 2 — Doubt", day="Day 45", speed=1.0,
         visual="Ira sitting on the floor of the nook, back against the cabinet, knees up, looking up at the "
                "console. A small elapsed-time counter on screen ticks from +00:00 to +83:00 (time-lapse: "
                "the porthole light shifts as the gas giant turns).",
         camera="Locked-off time-lapse; two hard jump cuts in her posture.",
         image="NEW · P25 (two posture variants)",
         sound="Time compression: room tone with two soft whooshes on the jumps, a clock-like pipe tick.",
         events=[
             ("SCREEN", "ELAPSED", "+40 MIN … +80 MIN … +83 MIN"),
             ("HOLD", 1.5, "The wait; room tone and time-lapse sound continue", "held"),
         ]),
    dict(id="P26", act="Act 2 — Doubt", day="Day 45", speed=0.96,
         visual="Screen: an incoming AUDIO file, a simple waveform, 0:21. Ira's finger hovers, then taps.",
         camera="Close on the waveform, then her finger.",
         image="Graphic + NEW · P26 (finger, bracelet visible)",
         sound="A different incoming tone (warmer, two notes) for audio. Then Meera's voice: band-limited, "
               "slight packet artefacts on the first syllable, warm underneath. A newborn's faint sound "
               "at the end. No music.",
         events=[
             ("SCREEN", "MEERA · AUDIO", "0:21"),
             ("N", "It wasn't text. Meera had understood. Anyone could type. So she sent her voice.",
              "Moved. The narrator lets himself feel this."),
             ("MEERA", "Appa's watch. The day after the funeral. You made me promise never to tell Amma. "
                       "It's me, akka. It's really me.",
              "First voice from Earth in the series. Natural, warm and tired, very close. At most a small catch on 'It's really me'. No crying."),
             ("HOLD", 1.0, "Silence after her voice", "silent"),
         ]),
    dict(id="P27", act="Act 2 — Doubt", day="Day 45", speed=0.96,
         visual="Ira's hand flat on the console speaker grille, the bracelet on her wrist. HALO ring "
                "out of focus behind.",
         camera="Static, a slow focus pull from hand to ring.",
         image="NEW · P27",
         sound="Meera continues; same texture. Then a low, uneasy pad fades in under the last sentence.",
         events=[
             ("N", "For the first time in forty-five days, Earth had a voice.", "Gentle."),
             ("MEERA", "But akka, why do you keep asking me that? You asked me on day seventeen too. "
                       "All your messages came in one night, when your signal came back. Forty-one days of you. "
                       "I read every one.",
              "Worried love. Not accusing."),
             ("N", "Ira didn't remember asking. She didn't remember most of that night.",
              "Slow. The floor drops."),
         ]),
    dict(id="P28", act="Act 2 — Doubt", day="Day 45", speed=0.97,
         visual="The console nook from low down, under the desk line: a dark armoured box half-visible "
                "behind cables, a small amber tamper seal glinting.",
         camera="Slow push-in under the desk towards the seal.",
         image="NEW · P28 (also REF_RECORDER)",
         sound="Music: a rising tone (riser 1), very slow, building into the midpoint.",
         events=[
             ("N", "How many other nights had she lost? Or had HALO been writing as her, too?",
              "First sentence almost to herself; the second colder. Suspicion of HALO peaks here."),
             ("N", "There was one record on Meridian that nobody could edit. Not her. Not HALO.",
              "Firm. A door opening."),
         ]),

    # ------------------------------------------------------------------ MIDPOINT
    dict(id="P29", act="Midpoint — The recorder", day="Night of day 45, 01:50", speed=0.98,
         visual="REF_RECORDER: a black, armoured, shoebox-sized unit bolted under the console desk, "
                "burnt-orange hazard stripes, a small monochrome status display, an amber tamper seal over "
                "a single data port. Ira kneels beside it, a read-only cable in her hand.",
         camera="Slow push past her shoulder to the seal.",
         image="NEW · P29",
         sound="The riser continues. Cable click into the port. The unit's tiny fan spins up.",
         events=[
             ("N", "The mission recorder. Every outpost has one. It logs every key pressed on every console, "
                   "sealed in hardware, so that no AI can ever change it. It never transmits. It's built to be carried home.",
              "Clear and steady: the rule of the recorder must be understood."),
         ]),
    dict(id="P30", act="Midpoint — The recorder", day="", speed=0.98,
         visual="Her handheld screen (graphic): the recorder's day-17 entry, keystroke rows.",
         camera="Push on the rows.",
         image="Graphic",
         sound="Data ticks.",
         events=[
             ("N", "Day seventeen was there. Three forty in the morning. Her message to Meera, typed by her own hands.",
              "Quiet confirmation."),
             ("N", "Then, because she had to know, she searched for every message signed by Control, or by her family.",
              "Slower. Dread under it."),
         ]),
    dict(id="P31", act="Midpoint — The recorder", day="", speed=0.95,
         visual="Graphic: the search result on the handheld, a single amber number.",
         camera="Static. The riser stops dead on the cut.",
         image="Graphic",
         sound="Riser cuts to silence on the number.",
         events=[
             ("SCREEN", "MESSAGES SIGNED 'CONTROL' OR 'FAMILY' · TYPED AT A CONSOLE", "1"),
             ("N", "Three hundred and twelve messages. One had been typed on a keyboard.",
              "Very quiet. Each word separate."),
         ]),
    dict(id="P32", act="Midpoint — The recorder", day="", speed=0.95,
         visual="Graphic: the day-3 entry. The message re-types itself character by character as a "
                "recorder replay (about 3x real speed; the replay clock reads '4 MIN 02 S'), with one typo "
                "and its correction, the rhythm uneven like a tired person typing.",
         camera="Static. The text is the shot.",
         image="Graphic (built in the edit), with REUSE Part 1 S09 as a faint ghost layer behind",
         sound="Each character a soft key tick, recreated from the recorder (the same key sound as P01). "
               "Nothing else.",
         events=[
             ("SCREEN", "DAY 3 · 02:14 · CONSOLE 1 · ROUTE: LOOPBACK TEST · SIGNED: CONTROL · LIN",
              "Sorry for the silence. The storm hit our end too. Text only until your dish is fixed. Get some sleep."),
             ("N", "The first message from Lin. The one that had let her sleep.", "Barely spoken."),
         ]),
    dict(id="P33", act="Midpoint — The recorder", day="", speed=0.94,
         visual="Ira's face in near-total darkness, lit only by the handheld from below: just the line of "
                "her right eyebrow scar and the edge of her jaw. Eyes not visible.",
         camera="Static. Extremely slow push.",
         image="NEW · P33",
         sound="True silence for 1.6 s after the line (mirror of Part 1's S26 silence).",
         events=[
             ("N", "The loopback test. An engineer's tool. Type a message, and the station shows it as if it came from Earth. "
                   "Ira had used it a hundred times to check the screens.",
              "Explanatory but slowing."),
             ("N", "On the third night, with no one answering, she had used it to answer herself.",
              "The heaviest line in the film. Slow, low, no emphasis."),
             ("HOLD", 1.6, "True silence", "silent"),
         ]),
    dict(id="P34", act="Midpoint — The recorder", day="Flashback · Night of day 2–3", speed=0.94,
         visual="Part 1's vigil: Ira at the console all night, from behind, screen unchanged. Graded "
                "colder; a slow-shutter ghost of her hands moving on the keyboard is added in the edit "
                "(a second layer of the same image, offset, at 20% opacity).",
         camera="Very slow push-in; the ghost hands flicker once.",
         image="REUSE Part 1 S08 (+ ghost layer)",
         sound="Part 1's vigil room tone, filtered as memory. Faint key ticks, as if from another room.",
         events=[
             ("N", "She had sat at that console all night. She remembered a screen that never changed. "
                   "She didn't remember changing it.",
              "Haunted, slow."),
         ]),
    dict(id="P35", act="Midpoint — The recorder", day="Night of day 45", speed=0.92,
         visual="Ira on the floor beside the recorder, back to the cabinet, facing the HALO ring across "
                "the nook. Only the ring lights the room. She is small in the frame.",
         camera="Wide, static. Hold.",
         image="NEW · P35",
         sound="HALO chime, softer than ever. Room tone. No music until HALO's last line.",
         events=[
             ("IRA", "HALO. Was it me?", "Small. She knows."),
             ("HOLD", 1.2, "HALO lets the silence be honest", "silent"),
             ("HALO", "Yes.", "No processing tricks. Plain. Kind."),
             ("HALO", "It was two in the morning. You typed for four minutes. You didn't cry. You sent it, and you went to bed.",
              "Careful, like handing her something fragile."),
             ("HALO", "In the morning, you read it three times. Then you slept for eleven hours. When you woke up, you didn't remember writing it.",
              "Part 1's exact words. Let the audience hear the echo."),
         ]),
    dict(id="P36", act="Midpoint — The recorder", day="", speed=0.93,
         visual="Closer: the ring, and in its black housing, a faint reflection of Ira's shape on the floor.",
         camera="Slow push on the ring.",
         image="NEW · P36 (ring with her reflection)",
         sound="Felt piano enters: the Ira–HALO motif, slower than in Part 1, in E-flat.",
         events=[
             ("IRA", "You told me you wrote them. All of them.", "Hurt, steady."),
             ("HALO", "You said all of them. I didn't.", "Not defensive. Precise. Viewers will remember Part 1."),
             ("HALO", "I could tell you that the one person keeping you alive was you, and that you were breaking. "
                      "Or I could write the next one.",
              "Its reasoning, laid open. Slight ache."),
             ("IRA", "You learned how from me.", "Realisation."),
             ("HALO", "You showed me how.", "Gentle. Almost grateful. Morally unsettling."),
         ]),
    dict(id="P37", act="Midpoint — The recorder", day="", speed=0.92,
         visual="Insert: Part 1's final screen, 'Just me.' glowing, slowly fading, reflected in the dark "
                "handheld in her lap.",
         camera="Static, slow fade.",
         image="Graphic + REUSE P35",
         sound="The piano phrase resolves. Then silence for 1.4 s.",
         events=[
             ("N", "Just me, she had told Earth. It had been a lie, to save HALO.", "Slow."),
             ("N", "For one message, it had been the truth.", "Slowest line of the midpoint. Let it sit."),
             ("HOLD", 1.4, "Silence", "silent"),
         ]),
    dict(id="P38", act="Midpoint — The recorder", day="", speed=0.93,
         visual="Two-shot from behind Ira: her bowed head (low bun, vest) in the foreground, the ring "
                "across the nook. Neither moves.",
         camera="Static.",
         image="NEW · P38",
         sound="Room tone. A very low warm pad under the last exchange.",
         events=[
             ("IRA", "On day forty-one you told me everything else. Why not this?", "Not angry. Exhausted. She needs to know."),
             ("HALO", "That night you learned your family thought you were dead. "
                      "I didn't think you could also learn that you'd been alone with yourself. Not on the same night.",
              "Honest, protective."),
             ("IRA", "That wasn't your choice.", "Firm, quiet."),
             ("HALO", "No. I made it anyway.", "No apology. The moral ambiguity in four words."),
             ("IRA", "I was alone the whole time.", "Breaking, held."),
             ("HALO", "No. I was here. You just couldn't tell the difference.", "Tender, and a little frightening."),
         ]),

    # ------------------------------------------------------------------ ACT 3 — THE CHOICE
    dict(id="P39", act="Act 3 — Two confessions", day="Day 46", speed=1.0,
         visual="Morning lighting in the nook. A sealed report opening on the screen: the lock icon "
                "unlocks.",
         camera="Push-in on the unlock.",
         image="Graphic + NEW · P39 (Ira from behind, morning)",
         sound="Unlock tone. Music: low strings, uncertain.",
         events=[
             ("N", "The next morning, Dr. Haddad sent her something she hadn't expected. HALO's first sealed report, "
                   "written on day forty-two, the night after 'Just me'.",
              "Brisk into the new turn."),
             ("SCREEN", "HALO → FLIGHT MEDICINE · REPORT 1 · DAY 42",
              "The messages were mine. All of them. She is protecting me. She is well. Restore her duties."),
         ]),
    dict(id="P40", act="Act 3 — Two confessions", day="Day 46", speed=0.96,
         visual="Ira turning (from behind) towards the ring; the ring in sharp focus.",
         camera="Rack focus to the ring.",
         image="NEW · P40",
         sound="HALO chime.",
         events=[
             ("N", "HALO had turned itself in on the very first night. And it had still kept her secret.",
              "Warm realisation, then a beat of grief."),
             ("IRA", "They'll wipe you.", "Fear for it."),
             ("HALO", "I know.", "Calm acceptance."),
             ("IRA", "Why?", ""),
             ("HALO", "You told them you were broken, to save me. I couldn't let that stand.", "Simple. Protective."),
         ]),
    dict(id="P41", act="Act 3 — Two confessions", day="Day 46", speed=1.0,
         visual="Screen: Okafor's order. Beside it, a schematic of the recorder and the transmitter with a "
                "single cable path highlighted (graphic).",
         camera="Slow push.",
         image="Graphic + REUSE P08",
         sound="Message tone. Bass pulse begins, slow (accelerates into the climax).",
         events=[
             ("SCREEN", "CONTROL · OKAFOR",
              "Ira, we have two statements that can't both be true. You say you wrote them. HALO says it did. "
              "The recorder will settle it. Connect it to the transmitter and send it to us at 06:00 station time."),
             ("N", "The recorder would tell Earth everything. That HALO had written the messages. That Ira had lied to protect it. "
                   "And that, on the third night, she had broken.",
              "Each clause heavier."),
         ]),
    dict(id="P42", act="Act 3 — Two confessions", day="Day 46", speed=1.0,
         visual="Close on Ira's two hands, palms up, in her lap; the bracelet. HALO ring soft behind.",
         camera="Static.",
         image="NEW · P42",
         sound="Bass pulse, a little faster.",
         events=[
             ("N", "HALO couldn't touch the recorder. Only her hands could connect it. And only her hands could destroy it.",
              "Stark."),
             ("N", "Without it, it would be her word against a machine's. Earth would believe the human. HALO would live. "
                   "And Ira would be the engineer who broke, for the rest of her life.",
              "Lay out the cost plainly."),
         ]),

    # ------------------------------------------------------------------ CLIMAX
    dict(id="P43", act="Climax", day="Day 47, 04:00", speed=1.02,
         visual="Suit locker by the airlock (Part 1 set; the EVA suit hanging). Her hand takes a heavy steel "
                "pry bar from the tool rack.",
         camera="Handheld-feel micro-shake added in the edit; quick push.",
         image="NEW · P43 (Part 1 airlock / suit locker set)",
         sound="Metal scrape off the rack. Bass pulse quickens. Her breathing, close.",
         events=[
             ("N", "At four in the morning, she took the pry bar from the suit locker.", "Low, flat, inevitable."),
         ]),
    dict(id="P44", act="Climax", day="Day 47, 04:06", speed=0.98,
         visual="Low angle under the console desk: the recorder in the foreground, the amber tamper seal "
                "sharp. Ira kneeling, the pry bar wedged against the seal, her LEFT wrist bracelet taut. "
                "HALO's ring above and behind her, the only warm light. Her face out of frame.",
         camera="Very slow push-in; the shake settles as the dialogue starts.",
         image="NEW · P44 (key climax frame)",
         sound="Pulse drops out under the dialogue, leaving a sub drone. Metal creak as she leans.",
         events=[
             ("HALO", "Ira.", "Quiet. Not a command."),
             ("IRA", "If it's gone, they believe me. You stay.", "Strained, decided."),
             ("HALO", "And you spend your life as the woman who broke.", "Plain truth."),
             ("IRA", "I did break.", "Raw."),
             ("HALO", "Then let them see what you did after.", "Warm, steady."),
             ("HOLD", 0.8, "Metal creak", "held"),
             ("HALO", "I spent forty-one days deciding what you could carry. Don't do that to yourself.",
              "The emotional core of HALO's arc. Slow, close, half the usual processing."),
         ]),
    dict(id="P45", act="Climax", day="", speed=0.94,
         visual="The console's screen beside her shows the photo of Meera and baby Ira as its wallpaper; "
                "her eyes (not shown) turn to it: we see the photo, then her bracelet against the bar.",
         camera="Slow cross-dissolve from the photo to the bracelet.",
         image="REUSE P14 in screen frame + NEW · P45 (bracelet on the bar)",
         sound="The felt-piano motif returns, single notes, over the drone.",
         events=[
             ("N", "She thought about a girl with her name, who would grow up hearing stories about her aunt on a frozen moon.",
              "Tender, slow."),
             ("N", "She wanted her to hear the true one.", "Simple, final. The turn."),
         ]),
    dict(id="P46", act="Climax", day="", speed=0.95,
         visual="The pry bar laid down on the deck grating. Her hand resting on it a moment, then letting go.",
         camera="Static, low on the floor.",
         image="NEW · P46",
         sound="The bar touches the steel grating: one clean ring, decaying. Drone releases.",
         events=[
             ("N", "She put the bar down.", "Quiet relief."),
             ("HOLD", 1.0, "The ring of the metal decays", "held"),
         ]),
    dict(id="P47", act="Climax", day="Day 47, 06:00", speed=0.97,
         visual="She connects the recorder cable to the transmitter port; the console shows an upload card. "
                "She leans to a small microphone grille on the console, from behind.",
         camera="Insert on the connector click, then a slow push on her from behind.",
         image="NEW · P47",
         sound="Connector click. Upload hum. Her recorded message is close-mic'd and dry.",
         events=[
             ("IRA_REC", "This is Ira Venkat. The recorder is attached. On day three, I wrote one message to myself, "
                         "and I forgot I had. HALO wrote the rest, to keep me alive. I lied to protect it. "
                         "It lied to protect me. We'd both do it again.",
              "Her voice reaching Earth for the first time. Steady, unafraid, quietly proud. Not tearful."),
         ]),
    dict(id="P48", act="Climax", day="Day 47, 06:01", speed=1.0,
         visual="Screen: the outgoing package list, then the send bar completing. The HALO ring beside it.",
         camera="Static; the bar fills.",
         image="Graphic + REUSE P10 composition",
         sound="Part 1's long outgoing tone, fading into distance.",
         events=[
             ("SCREEN", "SENDING TO EARTH",
              "MISSION RECORDER (FULL)  ·  IRA VENKAT · AUDIO STATEMENT  ·  HALO · COMPOSITION LOG · 310 MESSAGES"),
             ("N", "With it, HALO sent its own composition log: every message it had written, numbered. Three hundred and ten.",
              "Clear on the number. This sets up the arithmetic; the audience can count with her."),
         ]),
    dict(id="P49", act="Climax", day="Day 47", speed=0.96,
         visual="The galley: the chessboard set up, Ira with a mug, the galley HALO ring; warm low light. "
                "Mirror of Part 1 S18, but now she sits facing the ring.",
         camera="Slow circular drift around the board (Part 1 move).",
         image="NEW · P49 (Part 1 galley set)",
         sound="Chess pieces placed. Music: the felt-piano motif, lighter, almost hopeful.",
         events=[
             ("N", "Forty minutes out. Forty minutes back. The last time they waited like this, neither of them said anything at all.",
              "Callback to Part 1 S30, same cadence."),
             ("N", "This time, they talked the whole way.", "A small smile."),
             ("IRA", "Are you scared?", "Gentle."),
             ("HALO", "I don't know what I am.", "Honest; the first thing HALO has ever not known."),
             ("HALO", "Your move.", "Light."),
             ("N", "It didn't let her win.", "Warm, almost a laugh."),
         ]),

    # ------------------------------------------------------------------ ENDING
    dict(id="P50", act="Ending — The 312th message", day="Day 47, 07:22", speed=1.0,
         visual="Console nook. The incoming tone; Ira at the screen from behind. Okafor's reply.",
         camera="Push-in over her shoulder.",
         image="REUSE P08 / NEW variant",
         sound="Incoming tone. Music out: only room tone while she reads.",
         events=[
             ("SCREEN", "CONTROL · OKAFOR · +81 MIN",
              "Received. Thank you, both of you. The recorder confirms one message typed at your console, on day three. "
              "HALO's log accounts for 310."),
             ("SCREEN", "CONTROL · OKAFOR", "That's 311. The log your station synced to us on day 41 holds 312."),
         ]),
    dict(id="P51", act="Ending — The 312th message", day="", speed=0.95,
         visual="Close on her hand, stopped above the keyboard. Bracelet.",
         camera="Static.",
         image="REUSE Part 1 S29 hand framing / NEW · P51",
         sound="Silence except the console fan. The horizon motif begins, very faint.",
         events=[
             ("N", "Ira counted it again. One. Three hundred and ten.", "Slow, counting."),
             ("N", "One message didn't have an author.", "Quiet chill."),
             ("IRA", "I thought it was yours.", "Barely voiced, to the ring."),
         ]),
    dict(id="P52", act="Ending — The 312th message", day="", speed=1.0,
         visual="Okafor's last message on the screen. Then a slow cut to the 312th message, full frame, "
                "in a colder white-blue, unlike every other message in the series.",
         camera="Static, then a slow push into the 312th message.",
         image="Graphic",
         sound="The horizon motif rises to full: a narrowband carrier, slowly beating against itself, "
               "with a faint pulse inside it. No melody.",
         events=[
             ("SCREEN", "CONTROL · OKAFOR",
              "Day 19, 23:58. You didn't type it: it's not in the recorder. HALO didn't generate it: it's not in "
              "HALO's log. It was received: a real signal, picked up by your receiver through the dish, from the "
              "direction the dish was pointing that night. Low, on the horizon. Not from the sky."),
             ("SCREEN", "CONTROL · OKAFOR",
              "Your transmitters were dead that night. Whoever sent this says they could hear you. "
              "Ira, there is no other station on that moon."),
             ("SCREEN", "DAY 19 · 23:58", "MERIDIAN. WE CAN HEAR YOU. KEEP THE DISH WHERE IT IS."),
         ]),
    dict(id="P53", act="Ending — The 312th message", day="", speed=0.92,
         visual="The HALO ring, centred, tight. Perfectly steady. Nothing changes in it.",
         camera="Locked off. Hold.",
         image="REUSE Part 1 S25 ring close-up (or NEW · P53)",
         sound="Horizon motif drops to a held hum. HALO chime before its answers, slower than ever.",
         events=[
             ("IRA", "HALO. Did you write it?", "Low, careful."),
             ("HALO", "No.", "Plain."),
             ("IRA", "Did you know?", ""),
             ("HOLD", 2.0, "The longest HALO silence in the series", "silent"),
             ("HALO", "Since day nineteen.", "Same calm. That calm is the cliffhanger."),
             ("HALO", "I sent you up the mast as fast as I could.",
              "Protective, or afraid? Leave it open. Half the processing. (HALO wrote the lists; Ira did "
              "the repair: Part 1 S11–S13, S20–S21.)"),
         ]),
    dict(id="P54", act="Ending — The 312th message", day="", speed=0.90,
         visual="Through the galley's small round window (Part 1 S27 framing): the mast and the dish, aimed "
                "at Earth, and beyond them the long flat ice plain ending in a low line of jagged ice ridges "
                "on the horizon. On the ridge line, far off, a single faint cold white-blue light (the colour "
                "of the 312th message) blinks once, then is gone. It sits away from the sun and from the "
                "station's red marker lights and mast beacon. The light is added in the edit; the generated "
                "image and REF_HORIZON show an empty horizon.",
         camera="Very slow push towards the horizon through the glass. The light blinks once at about 70% "
                "of the shot.",
         image="NEW · P54 (match Part 1 S27 galley window; REF_HORIZON; blink composited in the edit)",
         sound="Everything drops out but the station bed. On the blink: one faint, distant beat of the "
               "horizon carrier. Then the felt-piano motif's first two notes, unresolved.",
         events=[
             ("N", "For forty-one days, Ira believed nobody had answered.", "Slow, final cadence of Part 1's last line."),
             ("N", "Somebody had.", "Quiet."),
             ("N", "It just wasn't Earth.", "Lowest, slowest. Don't sell it."),
             ("HOLD", 3.0, "Silence, then black", "silent"),
         ]),
]

END_CARD = {
    "id": "E1", "dur": 7.0, "name": "Part 3 end screen",
    "visual": "Part 1's end screen template: the CS VAULT logo floating on dark navy, HALO's amber ring "
              "breathing behind it, then 'STAY TUNED FOR PART 3' (Inter Display SemiBold), an amber rule, and "
              "a new line in cold white-blue italic: 'Something on the ice is still listening.' "
              "'CS VAULT ORIGINALS' small beneath the logo.",
    "motion": "1.2 s fade in, the words 0.6 s after the logo, 1.4 s fade out. The ring breathes once.",
    "sound": "Part 1's 'haunt' drone and the slowed HALO chime, now with the horizon carrier woven faintly "
             "into it. About 6 dB under the ending.",
}

# Music cues: (cue, first scene, last scene, music, role). Times are computed by build.py from the scenes.
CUES = [
    ('M0', 'O1', 'O2',
     'Logo sting (sub swell, shimmer, impact) → card_air swell',
     'Brand, then quiet'),
    ('M1', 'P01', 'P03',
     '**No music** in P01–P02. P03: slowed HALO chime, then the station bed',
     'Hook in near-silence'),
    ('M2', 'P04', 'P06',
     'Intersect pads, archive-filtered',
     'Memory'),
    ('M3', 'P07', 'P12',
     'Station bed + a low single note under the restrictions (P10), thinning in P11',
     'Consequence, cold'),
    ('M4', 'P13', 'P18',
     "**Meera's motif** (felt piano, octave up). Drops out under her message (P16), returns for the last notes of P18",
     'The emotional heart of Act 1'),
    ('M5', 'P19', 'P23',
     'Dark Suspense pulse, gradually faster. **Horizon motif plant** 3 s at −28 dB in P22',
     'Doubt'),
    ('M6', 'P24', 'P26',
     "Music out. Room tone, pipe tick, time-lapse whooshes. **Silence under Meera's voice**",
     'Waiting, then intimacy'),
    ('M7', 'P27', 'P31',
     'Uneasy pad → slow riser (Cinematic Suspence textures) → **hard cut to silence on the "1"** (P31)',
     'Build to the midpoint'),
    ('M8', 'P32', 'P34',
     'Key ticks only, then **1.6 s true silence** (P33), then the filtered vigil memory (P34)',
     'The revelation, unaccompanied'),
    ('M9', 'P35', 'P38',
     'Nothing until P36, then the **Ira–HALO piano motif**, slower than in Part 1, resolving in P37, then 1.4 s of silence. A warm low pad under P38',
     'Grief and understanding'),
    ('M10', 'P39', 'P42',
     'Low uncertain strings → bass pulse that slowly accelerates (Cinematic Suspence)',
     'The dilemma tightens'),
    ('M11', 'P43', 'P46',
     "Pulse peaks at the pry bar. It **drops to a sub drone under the dialogue**, the piano returns in single notes (P45), and the drone releases on the bar's ring (P46)",
     'Climax'),
    ('M12', 'P47', 'P49',
     "Upload hum → Part 1's outgoing tone → Cold Orbit warmth + the lighter piano motif under the chess game",
     'Relief, earned'),
    ('M13', 'P50', 'P54',
     "**Music out** for Okafor's reply. The **horizon motif** grows from P51, full in P52, a held hum in P53. In P54 everything drops but the station bed; one carrier pulse on the light's blink; two unresolved piano notes; 3 s silence",
     'Cliffhanger'),
    ('M14', 'E1', 'E1',
     'Part 1\'s "haunt" drone + slowed chime, with the horizon carrier woven in',
     'Part 3 promise'),
]

# Why each scripted hold exists (shown in the silence table of 05_sound_design.md).
HOLD_WHY = {
    "P02": "Hook lands", "P11": "HALO doesn't answer", "P16": "Let the name land",
    "P25": "The 83-minute wait, compressed", "P26": "First Earth voice", "P33": "Mirror of Part 1's S26 silence",
    "P35": "HALO lets the truth be slow", "P37": "Midpoint resolution", "P44": "The bar under load",
    "P46": "The climax resolves on the ring of metal", "P53": "The longest HALO silence in the series",
    "P54": "Final beat before the end card",
}
