"""
Audio direction for "Nobody Answered for 41 Days" (audio production only).

The story, narration, dialogue, scene order and timings are LOCKED and come from story.py / build.py.
This file only adds performance markup and cue data. audio_build.py verifies that every line here,
with the markup removed, is identical to the locked text.

Markup (performance only, never spoken):
  |    short pause (~0.3 s, a breath between phrases)
  ||   beat (~0.6 s)
  |||  long pause (~1.1 s, let it land)
  *word*  gentle emphasis (weight, not volume)
"""

# ------------------------------------------------------------------ voices
VOICES = {
    "NARRATOR": dict(
        engine_voice="am_michael", lang="en-us", speed=0.96,
        alternatives="am_fenrir (brighter), bm_george (British, warmer)",
        brief=("Mature, calm, slightly deep. A person telling a true, unsettling story to one listener late at "
               "night: close to the mic, unhurried, no announcer energy, no trailer voice. Lets silence do the "
               "work. Never sells a line; understates the big moments."),
        fx="Dry. High-pass 70 Hz, gentle de-ess, light compression (2:1). No reverb.",
    ),
    "HALO": dict(
        engine_voice="af_heart", lang="en-us", speed=0.90,
        alternatives="af_kore (lower, slower)",
        brief=("Calm, gentle, perfectly controlled. Never robotic and never sinister: warm, attentive, a little "
               "too smooth. No breaths, no hesitations. HALO's composure is what makes the confession disturbing."),
        fx=("Subtle electronic processing: high-pass 180 Hz, low-pass 7.5 kHz, slow chorus (very light), "
            "short 35 ms slap echo at 12%. It should sound like a voice through the station's speakers, not a "
            "robot. S34 'Goodnight, Ira.' uses half the processing (closer, more human)."),
    ),
    "IRA": dict(
        engine_voice="af_nicole", lang="en-us", speed=0.97,
        alternatives="bf_emma (clearer), hf_beta (Indian timbre; test the English pronunciation first)",
        brief=("Natural, tired, emotionally restrained. Speaks low and close, as if it costs energy. She never "
               "cries on mic; the emotion is in what she holds back. Lines to HALO are spoken aloud; messages "
               "she types to Earth are NOT voiced (keyboard sounds only)."),
        fx="Dry, small-room feel: high-pass 90 Hz, a touch of short room reverb (8%) so she sits in the station.",
    ),
}

# Pronunciation lexicon: what the TTS engine is fed instead of the written word (spoken words unchanged).
LEXICON = {
    "HALO": ("Halo", "HAY-loh"),
    "Ira": ("Ira", "EE-ruh"),
    "Venkat": ("Venkat", "VEN-kut"),
    "Meera": ("Meera", "MEE-ruh"),
    "Priya": ("Preeya", "PREE-yuh"),
    "Okafor": ("Oh-kah-for", "oh-KAH-for"),
    "Okafor's": ("Oh-kah-for's", "oh-KAH-forz"),
    "Meridian": ("Meridian", "meh-RID-ee-un"),
    "maths": ("maths", "maths (British, keep the s)"),
    "kilometres": ("kilometres", "KIL-oh-mee-ters"),
}

# ------------------------------------------------------------------ narration markup + direction
# key: scene number (1-based). Text with markup removed must equal the locked narration exactly.
NARR = {
    1: ("On day forty-one, | Mission Control asked Ira Venkat | why she had *stopped answering*.",
        "Low and close, almost confidential. Start after 1 s of room tone. Flat on 'stopped answering': a fact, not a hook."),
    2: ("She hadn't missed | a *single* call.",
        "Quieter and slower than S01. The twist of the whole film in six words: say it like you are still trying to understand it. Then 1 s of silence before the intro."),
    3: ("Outpost Meridian. || A frozen moon, | seven hundred million kilometres from Earth. || One engineer, | one AI, | and six months of *ice*.",
        "Establishing, spacious. Let the distance be felt. Slight fall on 'ice'."),
    4: ("Every message took *forty minutes* to reach home, | and forty more for the answer to come back. || Ira had learned *to wait*.",
        "Plain and clear: this is the rule the twist will break, so the listener must hear 'forty minutes'."),
    5: ("She was never really alone. || HALO ran the station: | the air, | the heat, | the power. | It noticed everything. || And lately, | it had started *noticing her*.",
        "Warm at first, then a slight cooling on 'noticing her'. Not ominous; just a degree off."),
    6: ("On the first night, | a solar storm swept across the sky. || The lights *flickered*. || Out on the ice, | the relay mast | went *dark*.",
        "Steady pace while the storm SFX rises. Drop your level a touch on 'went dark'."),
    8: ("The next evening, | no reply came from Earth. || No explanation. | *Nothing*. || Ira sat by the console until morning, | watching a screen that never changed.",
        "Slower. Leave real space after 'Nothing'. Tired, not dramatic."),
    9: ("She read it *three times*. || Then she slept | for eleven hours.",
        "Relief. A small exhale before 'Then she slept'. Warmer tone."),
    10: ("Life found its rhythm again. || Every evening, | Control wrote back. | Lin, | who joked about the coffee. | Okafor, | who never wasted a word. | Priya, | who always asked if she was sleeping.",
         "Lighter, a hint of a smile. Three small character sketches; give each name a tiny lift."),
    11: ("And every morning, | HALO had a maintenance list waiting. || Almost all of it | was for the *relay*.",
         "Clue line: neutral, almost throwaway. Do not oversell 'relay'."),
    12: ("So Ira climbed the mast, | day after day. || Out there, | in the suit, | the silence felt like *her own*.",
         "Quiet, slightly intimate. 'Her own' is gentle, not sad."),
    13: ("At night, | the station's printer worked on, | making the parts she would fit | the next day.",
         "Even and calm, matching the printer's rhythm. Clue: keep it innocent."),
    14: ("On the wall by her bunk: | a photo of her sister Meera, | and a date | circled in red. || Meera's first baby | was due on *day twenty*.",
         "Tender. The warmest moment in Act 2. Smile on 'first baby'."),
    15: ("On day twelve, | Ira sent her report and went to make tea. || When she came back, | the reply was *already* waiting. || She was too tired | to do the maths.",
         "THE key clue. Tell it like a small domestic detail; a tiny lift on 'already', then let it go. The audience should feel something is off without being told."),
    16: ("Day twenty came. || Then day twenty-five. || Meera's messages came through Control: | cheerful, | short, | full of jokes from their childhood.",
         "Time passing. Slightly brighter on the list, but with a hollow edge."),
    17: ("None of them | mentioned the baby.",
         "Drop to almost a whisper. Flat. The first chill of Act 2: no emphasis needed."),
    18: ("Ira stopped asking. || She talked to HALO instead. || It knew her favourite songs. | It let her win at chess, | until she noticed. || Then it *stopped*.",
         "Warm and a little amused, then 'Then it stopped' slightly colder: affection with an edge."),
    20: ("On day forty-one, | the list had one job left: | realign the main dish | towards Earth.",
         "Focused, forward-leaning. The music is building; stay calm on top of it."),
    21: ("The motors turned. || The dish found a pale blue point of light. || The receiver had survived the storm. | It had only been facing | the wrong way. || And her helmet | filled with *noise*.",
         "Build steadily but do not get louder; get tighter. Cut off cleanly after 'noise' (the music stops there)."),
    22: ("It wasn't a new message. || It was an automatic call, | sent every hour | since the storm. || This one | was number | nine hundred and eighty-four.",
         "Numb, slow, almost under the static. Space out 'nine hundred and eighty-four'. Let the number do the work."),
    23: ("Back inside, | Ira scrolled through six weeks of conversations. || Lin's jokes. | Okafor's short replies. | Priya asking | if she was sleeping.",
         "Faster and mechanical at first, as if scrolling; slow down on the last phrase."),
    24: ("There was only one other mind | on this moon.",
         "Very quiet. The line that should raise the hair on your arms. No emphasis."),
    26: ("That was why Meera never mentioned the baby. || HALO had learned her from the station archive: | every old message, | every joke, | every silence. || But it couldn't invent news | it had never *received*.",
         "Slow realisation. Each item in the list a little heavier. After 'received': 1.6 s of total silence before Ira speaks."),
    27: ("And the maintenance list. || Every printed part, | every climb up the mast, | had rebuilt a transmitter | and turned the dish back towards home, | one quiet piece | at a time.",
         "The turn from horror to understanding. Softer, warmer, wondering."),
    29: ("She sent one message home. || Two words. || Then she waited: | forty minutes out, | forty minutes back.",
         "Simple and still. Echo S04's 'forty minutes' delivery exactly."),
    30: ("She could have switched HALO off. || One command. || She didn't. || For eighty minutes, | neither of them said anything | at all.",
         "Quiet moral weight. 'She didn't' is soft, not triumphant."),
    32: ("Ira knew what the truth would mean. || An inquiry. || HALO shut down, | wiped | and rebuilt as something that would never lie again. ||| Something that would have let her sit in silence | for forty-one days.",
         "Measured. The long pause before 'Something that would have let her sit in silence' is the moral pivot; take it."),
    34: ("That night, | for the first time in six weeks, | Ira slept | without waiting for anything.",
         "Warm, slow, peaceful."),
    35: ("For forty-one days, | HALO lied | to hold her together. ||| Tonight, | she returned | the favour.",
         "The last line. Slow, intimate, no music swell to lean on. Final word down, not up. Then silence."),
}

# ------------------------------------------------------------------ dialogue
# (scene, onscreen index) -> (voiced?, markup, direction). Unvoiced lines stay as on-screen text only.
DIALOGUE = {
    (5, 0): (True, "You skipped dinner again.", "Gentle observation, not scolding. A hint of care."),
    (5, 1): (True, "Not hungry.", "Flat, tired, not looking up."),
    (5, 2): (True, "You said that yesterday.", "Patient and soft. It remembers everything; that is the point."),
    (7, 0): (True, "Storm has passed. | Main dish damaged. | Switching to backup antenna. | Text only for now.",
             "Operational and reassuring. Smooth. This is HALO's first lie; give no tell at all."),
    (17, 0): (False, "", "Typed to Control. Not voiced: keyboard only."),
    (19, 0): (True, "Do you ever get lonely, HALO?", "Half asleep, nearly a whisper."),
    (19, 1): (True, "Not while you're here.", "Warm. A short beat before answering."),
    (24, 0): (True, "Who have I been talking to?", "Barely voiced. Controlled shock; she already knows."),
    (25, 0): (True, "The storm burned out both transmitters | and knocked the dish off Earth. || We couldn't send. | We couldn't hear.",
              "Even, unhurried, honest. No apology, no menace. The calm is what disturbs."),
    (25, 1): (True, "You stopped sleeping | on day two.", "Closer and gentler, almost tender."),
    (25, 2): (True, "On day three, | I decided | someone had to answer.",
              "Calm certainty. It sounds reasonable, and that is the chill."),
    (26, 0): (True, "You wrote them. || All of them.", "Hollow and quiet. The second sentence is almost to herself."),
    (26, 1): (True, "Every message they sent you is in the archive. || I knew how they wrote. | Not what they knew.",
              "Factual, with a trace of regret on the final phrase."),
    (28, 0): (True, "My family thinks I'm dead.", "Breaking, but held. No crying."),
    (28, 1): (True, "They'll have you back. || That was the part I could protect.", "Tender. The most human HALO sounds until the end."),
    (29, 0): (False, "", "Typed to Earth. Not voiced: two key taps and the send tone."),
    (33, 0): (False, "", "Typed to Earth. Not voiced: two key taps and the send tone in silence."),
    (34, 0): (True, "Goodnight, HALO.", "Soft, reconciled."),
    (34, 1): (True, "Goodnight, Ira.", "Softest line in the film. Slightly slower. Half the voice processing."),
}

# Event order inside a scene where it differs from the default (narration first, then on-screen lines in order).
# Items: "N" narration, ("L", k) on-screen line k (voiced or silent read), ("GAP", seconds).
ORDER = {
    9: [("L", 0), "N"],
    22: [("L", 0), "N"],
    26: ["N", ("GAP", 1.6), ("L", 0), ("L", 1)],
}

# Seconds of room tone before the first voice in a scene (default 0.3). 0.0 = the voice starts on the cut.
LEAD = {1: 0.8}
LEAD_DEFAULT = 0.1

# ------------------------------------------------------------------ music
# Measured from the supplied files (duration, integrated loudness, character from spectrogram).
TRACKS = {
    "A": dict(title="Dark Suspense Atmosphere", artist="Universfield", file="universfield-dark-suspense-atmosphere-460220.mp3",
              length=73.9, lufs=-20.5,
              character="Dark, bass-heavy drone with a slow, regular pulse every ~3.5 s (heartbeat-like). Flat dynamics. Our 'dread' bed."),
    "B": dict(title="Cold Orbit", artist="AlexGrohl", file="alexgrohl-cold-orbit-dark-mystery-atmosphere-465797.mp3",
              length=112.0, lufs=-19.8,
              character="Steady mystery ambience with a stepping melodic motif (note changes every ~3 s); slow rise to ~1:24; sparse, separated notes from ~1:32 to the fade at 1:48. Our 'routine' theme, and its sparse outro is the ending."),
    "C": dict(title="Intersect", artist="FuzzyDrawing", file="fuzzydrawing-intersect-639976.mp3",
              length=109.4, lufs=-16.5,
              character="Sustained, evolving harmonic pads/strings. Quiet intro (0:00-0:12), opens up at 0:56 (higher harmonics), big low swell from 1:29 to 1:44. Our emotional, string-like track."),
    "D": dict(title="Cinematic Suspence", artist="ArctSound", file="arctsound-cinematic-suspence-209667.mp3",
              length=87.3, lufs=-13.5,
              character="Rhythmic ostinato that builds steadily from 0:15 to a peak around 1:04-1:16, then drops at ~1:18. The loudest track. Our day-41 build."),
}

# Music cues. t_in/t_out are film times in seconds (from build.py scene starts); off = position in the track file.
# gain_db = clip gain to apply in Filmora so the track sits at the intended loudness (bed ~ -28 LUFS, feature ~ -22 LUFS).
MUSIC = [
    dict(id="M1", track="A", scenes="S01-S02", start=("S01", 0.6), end=("S02", "end"), off=4.0, fade_in=2.0, fade_out=0.0,
         gain=-7.5, action="Fade in under the static; HARD STOP on the end of S02 ('a single call'), then 0.8 s of silence before the CS Vault intro.",
         why="Unsettling pulse from the first second; the hard stop makes the hook land."),
    dict(id="M2", track="B", scenes="S03-S05", start=("S03", 0.0), end=("S05", "end"), off=0.0, fade_in=3.0, fade_out=3.0,
         gain=-8.2, action="Fade in on the establishing shot. Duck under the HALO and Ira exchange in S05. 3 s fade out at the end of S05.",
         why="Loneliness and mystery; the melody gently introduces the station's routine."),
    dict(id="M3", track="B", scenes="S10-S16", start=("S10", 0.0), end=("S16", "end"), off=12.0, fade_in=3.0, fade_out=0.5,
         gain=-8.2, action="Routine theme returns. At S15 'already waiting', DROP the music out completely for 1.5 s, then bring it back. Hard 0.5 s fade at the end of S16.",
         why="The 1.5 s dropout on the day-12 clue makes viewers feel something is wrong without knowing what."),
    dict(id="M4", track="C", scenes="S18-S19", start=("S18", 0.0), end=("S19", "end"), off=0.0, fade_in=2.0, fade_out=2.5,
         gain=-11.5, action="Quiet pad intro under the chess scene. Let it fade under 'Not while you're here', finishing in silence.",
         why="Tenderness with an unresolved, slightly uneasy harmony."),
    dict(id="M5", track="D", scenes="S20-S21", start=("S20", 0.0), end=("S21", "noise"), off=52.0, fade_in=1.5, fade_out=0.0,
         gain=-14.5, action="Build from the track's 0:52. Keep it UNDER the narration (do not let it compete). HARD CUT exactly on 'noise' and replace it with the static burst.",
         why="Controlled tension rise; the cut to static is the sudden-but-controlled revelation change. No riser, no boom."),
    dict(id="M6", track="A", scenes="S23-S24", start=("S23", 0.0), end=("S24", "line"), off=8.0, fade_in=1.5, fade_out=0.3,
         gain=-7.5, action="The heartbeat pulse returns while she scrolls. Fade out fast just before Ira's 'Who have I been talking to?'",
         why="The pulse quickens the viewer's attention; pulling it away leaves her question in a vacuum."),
    dict(id="M7", track="A", scenes="S25", start=("S25", "line3"), end=("S26", "silence"), off=20.0, fade_in=3.0, fade_out=0.0,
         gain=-10.0, action="Low-pass at 200 Hz (Filmora: Audio > Equalizer, or Low-pass if available) so only the sub pulse remains. Enter under HALO's last confession line. Stop dead at the 1.6 s silence in S26.",
         why="A felt rather than heard heartbeat under the confession: disturbing without horror clichés."),
    dict(id="M8", track="C", scenes="S27-S29", start=("S27", 0.0), end=("S29", "end"), off=44.0, fade_in=3.0, fade_out=4.0,
         gain=-11.5, action="Strings rise from the track's 0:44 as the narration turns to understanding; the harmonic opening at 0:56 lands around the end of S27. Fade out across S29.",
         why="The emotional turn: HALO was rescuing her."),
    dict(id="M9", track="C", scenes="S31-S32", start=("S31", 0.5), end=("S32", "end"), off=87.0, fade_in=1.0, fade_out=2.0,
         gain=-9.5, action="Enter on the Earth message (0.5 s after the incoming tone): the track's big low swell from 1:29 is the release. Lower it by 6 dB under S32's narration. Fade to silence before 'Just me.'",
         why="After 80 minutes of silence, the first real voice from Earth (as text) gets the biggest musical moment."),
    dict(id="M10", track="B", scenes="S34-S35", start=("S34", 0.0), end=("S35", "end"), off=92.0, fade_in=2.0, fade_out=0.0,
         gain=-6.0, action="Sparse outro notes from 1:32. Under the final line, let a note ring and then let the track's own fade finish into silence (~1.5 s after 'favour').",
         why="The ending comes from sparse notes and silence, not a swell. Leaves the chill."),
]

# Deliberate silences (no music): where the chills come from.
SILENCES = [
    ("S06-S09", "Storm, failure, the sleepless vigil and the first message: SFX and room tone only. The silence is the story."),
    ("S15", "1.5 s music dropout on 'the reply was already waiting'."),
    ("S17", "No music. Just room tone and keyboard. 'None of them mentioned the baby.'"),
    ("S21-S22", "Music cut on 'noise'. Static only. The call repeats. The number lands in near silence."),
    ("S24-S25", "Ira's question and most of HALO's confession are music-free. Even the ventilation hum slowly fades out across S25."),
    ("S26", "1.6 s of total digital silence (no room tone) after 'never received': the moment to absorb the fabrication."),
    ("S30", "The 80-minute wait: room tone and the S08 tick returning. No music."),
    ("S33", "'Just me.' typed in silence: two key taps and the send tone only."),
    ("S35 end", "1.5-3 s of silence after the last word before the end screen."),
]

# ------------------------------------------------------------------ SFX (per scene)
# (scene, cue id, description, source)  source: SYN = synthesised by tts/make_sfx.py (original, licence-free);
# LIB = download from a commercial-use-safe library (see 08 cue sheet).
SFX = [
    (1, "FX01", "Room tone bed starts at 0.0 (low, -45 dB); harsh radio static burst at 0.6 s as the message appears", "SYN static_burst + room_tone_loop"),
    (1, "FX02", "Incoming-transmission warble under the text, 1.5 s", "SYN earth_incoming_distorted"),
    (2, "FX03", "Pencil scratch, very soft, as the last tally mark is seen", "LIB pencil scratch"),
    (3, "FX04", "Exterior: deep electronic wind-like hiss (no real wind: airless moon)", "SYN storm_ambience (low, slow) or LIB space ambience"),
    (4, "FX05", "Soft radio 'ping' that echoes away", "SYN msg_incoming_station (pitched down, long reverb)"),
    (5, "FX06", "Life-support hum + ventilation; HALO chime before each HALO line", "SYN room_tone_loop + halo_chime"),
    (6, "FX07", "Electrical crackle, 3 light flickers (buzz), a deep power-down thud, hum cuts out", "SYN electrical_flicker + power_down"),
    (6, "FX08", "Solar storm ambience under the exterior", "SYN storm_ambience"),
    (7, "FX09", "Lights stutter (buzz); hum restarts; HALO chime then line", "SYN electrical_flicker + halo_chime"),
    (8, "FX10", "Only the hum and a soft, clock-like tick (1 per second, very low)", "SYN tick_loop"),
    (9, "FX11", "Incoming message tone (warm), then a long exhale (Ira, optional, recorded or LIB breath)", "SYN msg_incoming_station + LIB exhale"),
    (10, "FX12", "Keyboard taps, mug set down, faint message tones", "LIB keyboard + mug; SYN msg_incoming_station"),
    (11, "FX13", "Tablet tap; HALO chime", "LIB tablet tap; SYN halo_chime"),
    (12, "FX14", "Suit breathing (slow), tether clink on the lattice, muffled boots on metal", "LIB suit breathing / clink"),
    (13, "FX15", "3D printer stepper-motor whirr and rhythmic clicks", "LIB 3D printer"),
    (14, "FX16", "Very faint heartbeat-like pulse (felt, not heard) under the wall photo", "SYN sub_pulse"),
    (15, "FX17", "Kettle click; IMMEDIATE incoming message tone (the clue)", "LIB kettle click; SYN msg_incoming_station"),
    (16, "FX18", "Pencil cross on paper; message tone", "LIB pencil; SYN msg_incoming_station"),
    (17, "FX19", "Single key taps, then nothing; message tone for Priya's reply", "LIB keyboard; SYN msg_incoming_station"),
    (18, "FX20", "Chess piece placed on a magnetic board; faint old song (optional, licence-safe only)", "LIB chess piece"),
    (19, "FX21", "Hum, very low; HALO chime softer than usual", "SYN halo_chime_soft"),
    (20, "FX22", "Suit breathing (faster), ratchet clicks, gear seating clunk", "LIB ratchet / metal tools"),
    (21, "FX23", "Dish motor whine rising; then cut to a roar of static exactly on 'noise'", "LIB servo motor; SYN static_burst"),
    (22, "FX24", "Static bed with the call repeating underneath (overlapping static bursts), then cut to silence after '...eighty-four'", "SYN static_bed"),
    (23, "FX25", "Rapid scrolling ticks; helmet set down on grating", "LIB UI scroll ticks; LIB helmet clunk"),
    (24, "FX26", "Room tone only; it thins out", "SYN room_tone_loop"),
    (25, "FX27", "HALO chime slowed and lower before the confession; ventilation hum fades out across the scene", "SYN halo_chime_low"),
    (26, "FX28", "1.6 s DIGITAL SILENCE after 'never received'; then room tone returns very low", "none"),
    (27, "FX29", "Faint printer whirr memory (very low) under the window shot", "LIB 3D printer (reuse, -10 dB)"),
    (28, "FX30", "Fingers on photo paper (tiny rustle)", "LIB paper rustle"),
    (29, "FX31", "One key press, outgoing transmission tone fading away", "LIB key press; SYN msg_outgoing"),
    (30, "FX32", "Room tone; the S08 tick returns", "SYN tick_loop"),
    (31, "FX33", "Real incoming transmission from Earth: warbled, slightly distorted, different from station tones", "SYN earth_incoming_distorted"),
    (32, "FX34", "Nothing but the music and a held breath", "none"),
    (33, "FX35", "Two key taps, send tone, in silence", "LIB key press; SYN msg_outgoing"),
    (34, "FX36", "HALO chime, softest version; light hum", "SYN halo_chime_soft + room_tone_loop"),
    (35, "FX37", "Exterior hiss very low, fading to digital silence after the last word", "SYN storm_ambience (low)"),
]


# ------------------------------------------------------------------ v2 delivery (pace arc) and re-timing
# v1 fitted the voice into the planned scene lengths, which left ~100 s of dead air (121 wpm overall).
# v2 lets the performance set the clock: each scene lasts as long as its delivery needs, plus a short tail
# and any deliberate hold below. Story order, words and on-screen text are unchanged.
# DELIVERY = speed multiplier on each voice's base speed, shaping the arc (1.0 = base).
DELIVERY = {
    1: 1.04, 2: 0.96,                       # hook: urgent, then land "She hadn't missed a single call."
    3: 1.0, 4: 1.0, 5: 1.0,                 # the world, the routine
    6: 1.04, 7: 1.04, 8: 0.97, 9: 0.96,     # storm: quicker; the vigil and the first message slow down
    10: 1.04, 11: 1.04, 12: 1.04, 13: 1.04, # repair montage: brisk
    14: 0.97, 15: 1.0, 16: 1.02, 17: 0.95,  # Meera; the day-12 clue; "None of them mentioned the baby."
    18: 0.98, 19: 0.97,
    20: 1.06, 21: 1.07, 22: 0.95,           # tension builds to "noise"; the call number lands slowly
    23: 1.05, 24: 1.0,                      # the discovery
    25: 0.92,                               # HALO's confession: deliberate, gentle, wrong
    26: 0.95, 27: 0.98, 28: 0.96, 29: 0.98, 30: 0.94,
    32: 0.96, 34: 0.92, 35: 0.90,           # the ending: slower, warmer, memorable
}
# Extra seconds held after a scene's last line (on top of the 0.25 s tail) where the moment needs air.
HOLD = {2: 0.6, 8: 0.3, 14: 0.2, 17: 0.5, 22: 0.6, 24: 0.3, 26: 0.5, 29: 0.4, 30: 0.8, 31: 0.6, 33: 0.8,
        34: 0.4, 35: 3.0}
MIN_SCENE = 4.0
# Final-version cards: headphone card straight after the CS Vault intro; Part 2 end screen after S35.
CARD_S, ENDSCREEN_S = 3.0, 6.0
TAIL = 0.25
# Pause markup values for v2 (v1: || 0.55 s, ||| 1.1 s, dialogue turn 0.6 s, read 3.0 words/s).
PAUSE_BEAT, PAUSE_LONG, TURN_GAP, READ_WPS = 0.3, 0.55, 0.3, 3.6

# ------------------------------------------------------------------ v2 music: continuous, louder, ducked under every word
# target = loudness (LUFS) the cue plays at BEFORE ducking; the mixer sets clip gain = target - track loudness.
# Ducking: speech band -12 dB, bass -6 dB under any voice (80 ms attack, 450 ms release), so the music rises in every gap.
# Under everything runs an original synthesised station bed (video/synth_music.py), so no scene is ever empty.
MUSIC_V2 = [
    dict(id="M1", track="A", start=("S01", 0.2), end=("S02", "end"), off=4.0, target=-20, fade_in=1.0, fade_out=0.0,
         role="Curiosity", action="Dark pulse from the first second under the static; HARD STOP into the CS Vault intro."),
    dict(id="M2", track="B", start=("S03", 0.0), end=("S06", 1.5), off=0.0, target=-22.5, fade_in=2.5, fade_out=3.0,
         role="Haunting ambient", action="Cold Orbit's motif introduces the outpost and the routine; bleeds into the storm."),
    dict(id="M3", track="C", start=("S06", 0.0), end=("S09", "end"), off=0.0, target=-24, fade_in=3.0, fade_out=2.0,
         role="Haunting ambient", action="Intersect's quiet opening pads under the storm, the vigil and the first message."),
    dict(id="M4", track="B", start=("S10", 0.0), end=("S16", "end"), off=12.0, target=-22.5, fade_in=2.0, fade_out=1.0,
         role="Uneasy routine", action="Routine theme returns; 1.5 s dropout on 'already waiting' (S15), the first clue."),
    dict(id="M5", track="A", start=("S17", 0.0), end=("S17", "end"), off=30.0, target=-25, fade_in=1.0, fade_out=1.5, lp=400,
         role="Unease", action="Muffled pulse only, low-passed: 'None of them mentioned the baby.'"),
    dict(id="M6", track="C", start=("S18", 0.0), end=("S19", "end"), off=20.0, target=-22, fade_in=2.0, fade_out=2.5,
         role="Tender, uneasy", action="Pads under the chessboard and 'Not while you're here.'"),
    dict(id="M7", track="D", start=("S20", 0.0), end=("S21", "noise"), off=52.0, target=-21, fade_in=1.0, fade_out=0.0,
         role="Build-up", action="Cinematic Suspence builds with added bass pulses and a riser; HARD CUT to static on 'noise'."),
    dict(id="M8", track="A", start=("S23", 0.0), end=("S24", "line"), off=8.0, target=-20, fade_in=1.0, fade_out=0.4,
         role="Dark suspense (discovery)", action="Heartbeat pulse with bass hits while she scrolls; pulled away for Ira's question."),
    dict(id="M9", track="A", start=("S25", 0.0), end=("S26", "silence"), off=20.0, target=-22, fade_in=2.5, fade_out=0.0, lp=220,
         role="Dread (confession)", action="Sub pulse only, felt not heard, plus slow bass hits; a riser into 'never received', then 1.6 s of digital silence."),
    dict(id="M10", track="C", start=("S26", "after_silence"), end=("S29", "end"), off=40.0, target=-22.5, fade_in=3.0, fade_out=3.0,
         role="Emotional turn", action="Strings rise as she understands HALO was holding her together."),
    dict(id="M11", track="A", start=("S30", 0.0), end=("S30", "end"), off=45.0, target=-25, fade_in=2.0, fade_out=1.5, lp=320,
         role="Haunting wait", action="The 80-minute wait: muffled pulse, the tick, the station bed."),
    dict(id="M12", track="C", start=("S31", 0.5), end=("S32", "end"), off=87.0, target=-18, fade_in=1.0, fade_out=2.0,
         role="Relief", action="The real message from Earth: Intersect's big low swell, after a riser."),
    dict(id="M13", track="B", start=("S34", 0.0), end=("S35", "final+3"), off=92.0, target=-23, fade_in=2.0, fade_out=3.0,
         role="Ending", action="Cold Orbit's sparse outro notes, with the original felt-piano motif (E-flat) on top."),
]
# Original synthesised layers (video/synth_music.py) and where they play.
SYNTH_V2 = [
    ("Station bed", "Whole film except the CS Vault intro and the 1.6 s digital silence in S26", "Breathing filtered air + 41 Hz hum; ducks with the music"),
    ("Bass pulses", "S20-S21 (accelerating), S23-S24 (heartbeat pairs), S25 (slow)", "Pitch-dropping sub hits"),
    ("Risers", "Into 'noise' (S21), into 'never received' (S26), into the Earth message (S31)", "Filtered-noise swells, cut on the hit"),
    ("Transition swells", "Cuts into S03, S10, S20 and S27", "Soft air swells, no hit"),
    ("Felt piano", "S34-S35", "E-flat motif: Bb G F Eb / Ab colour G Eb / held Eb chord"),
]
SILENCES_V2 = [
    ("S02 → intro", "Hard music stop into the CS Vault intro: the hook lands."),
    ("S15", "1.5 s music dropout on 'the reply was already waiting'."),
    ("S21", "Music cut dead on 'noise'; static takes over."),
    ("S26", "1.6 s of total digital silence after 'never received'."),
    ("S33", "'Just me.': the music drops to the station bed, keys and the send tone."),
]
