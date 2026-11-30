"""
The Quiet Frequency — Part 5: Eleven Hours. Script + production plan (single source).

Every line carries its speaker: N = narrator (Kokoro am_michael), LENA = Lena (af_heart), ORCA = ORCA (bm_lewis +
machine texture), ELENA = Elena Varga in an old recording (bf_emma + tape texture), TX = Lena's own voice as the
41-year-old transmission (af_heart + radio texture), the voice found under the first signal's pulses.

    python examples/studio/the-quiet-frequency-part-5.plan.py   → writes SCRIPT.md, SCENES.md, IMAGES.md, prints stats
"""
import re
from pathlib import Path

TITLE = "The Quiet Frequency — Part 5: Eleven Hours"
SPEAKER = {"N": "narrator", "LENA": "lena", "ORCA": "orca", "ELENA": "elena_tape", "TX": "lena_tx"}
LABEL = {"N": "Narrator", "LENA": "Lena", "ORCA": "ORCA", "ELENA": "Elena (recording)", "TX": "Lena (the first call)"}

COLD = [("N", "Forty-one years ago, a voice came through the dish at Cerro Alto and said a single word. A name. "
              "Tonight, Lena finds out whose voice it was. And she has until one seventeen in the morning to decide "
              "what to do about it.")]
OUTRO = [("N", "The Quiet Frequency concludes in Part 6, the finale. Only on CS Vault.")]

# ── visual continuity (shared by every image prompt) ─────────────────────────────────────────────────────────────
LENA = ("Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown "
        "eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, "
        "messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark "
        "sweater, no jewellery, no make-up look")
DISH = ("a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and "
        "rust-streaked, with one small red warning light on its rim")
CONTROL = ("the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, "
           "dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered "
           "high-desert plateau with snowy mountain ridges and the dish")
ARCHIVE = ("the observatory archive: a low basement room with grey metal shelving full of old paper logbooks, cardboard "
           "boxes and tape-reel boxes, rusted filing cabinets, a concrete floor, bare light bulbs in wire cages, dust in "
           "the air")
DECK = ("a large 1970s reel-to-reel tape deck with two big metal reels, chunky piano-key buttons and two analogue VU "
        "meters glowing warm amber (no readable markings)")
PHOTO = ("a small faded 1980s colour photograph of a young woman of about 29 who looks like a younger Lena, in a heavy "
         "coat in front of the white dish, squinting into the wind")
LIGHT = "a blazing white-blue point of light with a soft halo, far larger than any star"
STYLE = ("Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI "
         "Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich "
         "detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080.")
NEG = ("Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, "
       "user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. "
       "No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers "
       "or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down "
       "loose. No trees, forest or vegetation anywhere in the landscape.")


def img(file, dur, purpose, shot, lena, env, light, mood, comp, objects, cont, extra, body):
    return dict(file=file, dur=dur, purpose=purpose, shot=shot, lena=lena, env=env, light=light, mood=mood, comp=comp,
                objects=objects, cont=cont, extra=extra, body=body)


# ── scenes ────────────────────────────────────────────────────────────────────────────────────────────────────────
# each: id, title, lines[(speaker, text)], visual, image (None = reuse), music, sfx, silence, transition
S = [
 dict(id="s01", title="Previously", lines=[
   ("N", "Previously. In the archive under Cerro Alto, Lena found a logbook, three reels of tape, and a photograph with "
         "her own face in it. Her mother's face. Elena Varga heard the first signal forty-one years ago, and asked ORCA "
         "to wait for her daughter. On the last reel, recorded before Lena was born, her mother left her one instruction."),
   ("ELENA", "Lena, if you're hearing this… don't cut the power.")],
  visual="Recap: Lena leaning close to the reel-to-reel deck's speaker (Part 4, final image).",
  image=None, reuse="Part 4 s13 (Lena at the machine)",
  music="Low drone, tension 4; the mother theme faint under the recap.",
  sfx="Tape hiss under Elena's line.", silence="1.0 s before Elena's line.", transition="Slow dissolve into the archive."),
 dict(id="s02", title="Don't cut the power", lines=[
   ("N", "The tape runs out. The empty reel spins, slapping its loose end, until Lena reaches over and stops it. The "
         "lights are still flickering. And her hand is on the breaker lever. She doesn't remember walking to the panel. "
         "Cutting the power is what she does. It's what she did last night, when the countdown reached one. It's the "
         "only thing that has ever made the sky go quiet. She takes her hand away."),
   ("ORCA", "You didn't cut it."),
   ("LENA", "She asked me not to."),
   ("ORCA", "Yes. She did."),
   ("N", "Upstairs, the sun is going down. Lena slips the photograph into her coat, picks up the three reels, and "
         "climbs toward the last of the daylight.")],
  visual="Close on Lena's hand on the breaker lever, slowly letting go; her face behind it in flickering amber.",
  image=img("p5_s02.png", "35 s", "The consequence of Elena's message: Lena chooses, for the first time, not to cut the power.",
   "Close-up from the side of the breaker panel, shallow focus, Lena's face behind her hand.",
   "Standing at the panel, her right hand on the big lever, fingers just loosening; her face in soft focus behind it, eyes down, exhausted and resolved.",
   ARCHIVE.capitalize() + "; the grey metal breaker panel beside the heavy door, as in Part 4.",
   "Flickering, uneven amber from the caged bulbs; a faint cold blue spill from the high window; deep navy shadows.",
   "A quiet decision; letting go of an old instinct.",
   "Her hand and the lever sharp in the left-centre; her face soft in the right background.",
   "The grey breaker panel and its large lever (no labels); her hand letting go.",
   "Same breaker panel, archive and window as Part 4 image p4_s12; same Lena and coat.",
   "labels or warning signs on the panel, sparks, fire",
   f"Close-up from the side of a grey metal breaker panel with a large lever, on the concrete wall of {ARCHIVE}. The hand of {LENA}, rests on the lever, fingers just beginning to let go. Her face is behind her hand in soft focus, eyes lowered, exhausted but resolved. The caged bulbs above flicker unevenly, painting the scene in unstable amber; a faint cold blue light spills from a narrow high window. Deep navy shadows. Shallow depth of field. A quiet, restrained moment of decision."),
  music="Tension 5. A held low note; the mother theme answers once when she lets go.",
  sfx="The tape's loose end slapping, then the tape-stop clunk; flickering mains buzz; a soft metal clack as she releases the lever.",
  silence="1.0 s before 'She takes her hand away.'; 0.8 s before 'She asked me not to.'", transition="Dissolve up the stairs to dusk."),
 dict(id="s03", title="Dead air", lines=[
   ("N", "By the time Lena climbs back to the control room, the sky over the plateau has turned the colour of a bruise, "
         "and the light is the brightest thing in it. It isn't a star anymore. It has a size. The old shortwave "
         "receiver on the console is tuned to a station on the coast. A man is reading the weather. Then, in the middle "
         "of a word, he stops."),
   ("N", "Eleven seconds of nothing. Then the weather again, as if nothing happened. Lena turns the dial. Music. A "
         "pilot. A preacher. Every one of them drops out at the same moment, for the same eleven seconds."),
   ("ORCA", "It started at sunset. Every station on Earth. The gaps are getting longer.")],
  visual="The control room at dusk; Lena at the old shortwave receiver; the light huge over the dish in a bruised sky.",
  image=img("p5_s03.png", "45 s", "Scale: the light's silence is now reaching the whole world.",
   "Medium-wide shot from the side of the console, toward the window.",
   "Seated at the console in three-quarter profile, one hand on the tuning dial of an old shortwave receiver, head tilted, listening.",
   CONTROL.capitalize() + "; an old shortwave radio receiver with a big tuning dial on the console.",
   "Dusk: a violet-and-navy bruised sky through the window, the light a blazing white-blue disc above the dish; one warm amber desk lamp; red status lamps.",
   "Unease spreading beyond the observatory.",
   "Lena and the receiver in the left third, the window and the light filling the right two-thirds.",
   "The shortwave receiver and its dial (no numbers); the dish and the large light outside.",
   "Same control room and window as p4_s02; the light is noticeably larger than in Part 4.",
   "readable dial numbers, readable screens",
   f"Medium-wide side shot in {CONTROL}, at dusk. {LENA}, sits at the console in three-quarter profile with one hand on the large tuning dial of an old shortwave radio receiver (no readable numbers), head tilted, listening intently. Through the large window the sky is a deep bruised violet and navy over the barren snowy plateau and mountain ridges; {DISH} stands outside, and above it hangs {LIGHT}, much bigger and brighter than a star. One warm amber desk lamp, small red status lamps on the console, cold blue light from outside. Deep navy shadows. Uneasy stillness."),
  music="Tension 5. Low drone; it drops out with each radio dropout.",
  sfx="A shortwave broadcast that cuts to dead air for eleven seconds and comes back; dial tuning between stations.",
  silence="Music and ambience out during the eleven seconds of dead air.", transition="Cut to the pencil."),
 dict(id="s04", title="Eleven hours", lines=[
   ("N", "Lena turns over a logbook page and does what her mother would have done. She writes down the times. Three "
         "seventeen this morning. A message on her phone, sent at two seventeen in the afternoon. Before anyone had "
         "sent it. Two seventeen. Her own voice, coming down through the dish. Eleven hours each time. Always "
         "backwards. She counts forward from two seventeen. Eleven hours. One seventeen in the morning. Tonight."),
   ("LENA", "Everything arrives eleven hours before it's sent."),
   ("ORCA", "The channel only runs one way."),
   ("LENA", "Then who sends the one at one seventeen?"),
   ("N", "ORCA doesn't answer. Not even after eleven seconds.")],
  visual="Close on Lena's hand writing times on the back of a logbook page under the desk lamp: three circled marks joined by arrows.",
  image=img("p5_s04.png", "45 s", "The eleven-hour rule, made visible: three moments joined in a loop.",
   "Three-quarter top-down close-up of the page and her hand; her face out of focus above.",
   "Only her hand and coat sleeve writing with a pencil; her face soft, leaning over the page at the top of frame.",
   "The control room console: a sheet of old logbook paper, a pencil, a cold mug, the edge of the shortwave receiver.",
   "Warm amber desk-lamp pool on the paper; cold blue from the window at the edges; navy shadows.",
   "Concentration; a pattern clicking into place.",
   "The page fills the centre; three circled marks joined by curved arrows into a loop; her hand on the right.",
   "Three small circled marks connected by curved arrows into a loop (faint, illegible pencil handwriting only, no numbers).",
   "Same coat sleeve; same console as image 2; the paper matches the Part 4 logbook pages.",
   "readable numbers, readable words, clocks with numbers",
   f"Three-quarter top-down close-up on a worn analogue console in an old observatory control room. A sheet of yellowed logbook paper lies under a warm desk lamp; a woman's hand in the sleeve of a heavy dark charcoal wool coat writes on it with a pencil. On the paper: three small circled marks connected by curved pencil arrows into a loop, with faint, completely illegible handwriting beside them (no numbers, no readable words). A cold mug and the edge of an old shortwave receiver sit nearby. Above, out of focus, the face of {LENA}, leaning over the page in concentration. Warm amber lamplight on the paper, cold blue light at the edges, deep navy shadows. Shallow depth of field."),
  music="Tension 5. A soft ticking pulse that locks into an eleven-beat cycle as she works it out.",
  sfx="Pencil writing; a soft three-note signal motif on 'One seventeen in the morning. Tonight.'",
  silence="0.8 s before 'Tonight.'; 1.5 s before 'ORCA doesn't answer.'", transition="Cut to the deck on the console."),
 dict(id="s05", title="Something under them", lines=[
   ("N", "There's one thing Lena hasn't let herself think about. Her mother's last tape. Not the pulses. Something "
         "under them. She carries the reel-to-reel deck up from the archive in her arms, like something asleep, and "
         "wires it into the console. The first reel. The first night. Forty-one years ago."),
   ("LENA", "ORCA. Take the pulses out. Show me what's underneath."),
   ("ORCA", "Are you sure?"),
   ("LENA", "No."),
   ("N", "On the old monitor, the recording becomes a ribbon of blue light. ORCA peels the pulses away, one by one. "
         "Three. Two. One. And under them, buried in the hiss for forty-one years, something is still there.")],
  visual="The reel-to-reel deck wired into the console; a blue waveform glowing on an old monitor; Lena with headphones.",
  image=img("p5_s05.png", "40 s", "Investigation: the past and the present equipment connected.",
   "Medium shot, slightly low, across the console.",
   "Seated at the console wearing old over-ear headphones, leaning toward the monitor, one hand on a fader; focused, afraid of what she'll find.",
   CONTROL.capitalize() + "; the reel-to-reel deck from Part 4 now sitting on the console, connected by cables; an old monitor showing a glowing blue waveform.",
   "Cold blue monitor glow on her face; warm amber from the deck's VU meters; the window dark navy with a white-blue glow from the light.",
   "Focused investigation edged with dread.",
   "The deck in the left foreground, the monitor's blue waveform in the centre, Lena on the right.",
   "The reel-to-reel deck (reels turning); a blue waveform ribbon on the monitor (no text, no numbers, no grid labels); her headphones.",
   "Same deck as p4_s05; same control room; same Lena.",
   "text or numbers on the monitor, modern laptops, modern headphones with logos",
   f"Medium shot, slightly low, across the worn analogue console of {CONTROL}, at night. On the left, {DECK} sits on the console, reels turning, wired in with old cables. In the centre an old monitor shows a single glowing blue waveform ribbon on black, with no text, numbers or labels. On the right, {LENA}, sits wearing old over-ear headphones, leaning toward the monitor, one hand on a fader. Cold blue monitor light on her face, warm amber from the VU meters, the window behind dark navy with a white-blue glow from outside. Deep navy shadows. Quiet, focused dread."),
  music="Tension 6. The drone narrows to a thin high tone as the pulses are removed.",
  sfx="Tape-start clunk; tape hiss; the three pulses, then the pulses dropping away one by one.",
  silence="0.8 s before 'And under them'.", transition="Hard cut to the close-up."),
 dict(id="s06", title="The first call", lines=[
   ("N", "It's faint, and torn, and very far away. But it's a woman's voice. And it says one word."),
   ("TX", "Lena."),
   ("N", "Lena takes the headphones off. Puts them back on. Plays it again."),
   ("TX", "Lena."),
   ("LENA", "That's my voice."),
   ("ORCA", "Yes."),
   ("N", "Not like her voice. Not ORCA pretending, the way it did that first night in the shed. Her. Tired, careful, a "
         "little hoarse. The voice she hears inside her own head. Forty-one years ago, three years before she was born, "
         "her mother sat in this room and heard it say a name.")],
  visual="Extreme close-up of Lena in headphones, the blue waveform light on her face, eyes wide.",
  image=img("p5_s06.png", "40 s", "MIDPOINT REVEAL: the first signal, 41 years ago, was Lena's own voice.",
   "Extreme close-up, eye level, of her face.",
   "Wearing old over-ear headphones, one hand pressed to an ear cup, eyes wide and wet, lips slightly parted, frozen.",
   "The dark control room, out of focus behind her.",
   "Cold blue monitor light across her face from the left; a thin warm amber rim light from the deck; deep navy darkness.",
   "Shock and recognition; the floor dropping away.",
   "Her face fills the right two-thirds, eyes on the upper third line; dark negative space on the left with a soft blue glow.",
   "Her eyes; the headphones; the blue light on her skin.",
   "Same face as p4_s07 and p4_s13 (Lena close-ups): same eyebrows, curls, tired lines.",
   "tears streaming, screaming, exaggerated expression",
   f"Extreme close-up at eye level of {LENA}, wearing old over-ear headphones in a dark observatory control room. One hand is pressed to an ear cup; her dark brown eyes are wide and wet, lips slightly parted, completely still, as if she has just heard something impossible. Cold blue light from a monitor falls across her face from the left; a thin warm amber rim light from behind; deep navy darkness around her. Realistic skin texture, natural tired lines, a few dark curls against her cheek. Very shallow depth of field. Restrained shock and recognition."),
  music="Tension 7. Everything drops out for the word; a high shimmer and a sub tone after the second 'Lena.'",
  sfx="Headphone hiss; the word through heavy static; a shimmer and a low dark tone after 'That's my voice.'",
  silence="1.0 s before each 'Lena.'; 1.2 s before 'That's my voice.'; 1.5 s before 'Yes.'", transition="Slow dissolve."),
 dict(id="s07", title="Named", lines=[
   ("N", "Lena looks at the photograph propped against the console. The young woman squinting into the wind. Her mother "
         "never told her where the name came from. Lena asked once, when she was small. Her mother just smiled, and "
         "said, someone told me. Lena laughs, and it comes out wrong. Her mother didn't choose her name. Her mother heard "
         "it. And the voice that said it was Lena's own."),
   ("LENA", "I named myself."),
   ("ORCA", "You called. She answered.")],
  visual="Lena at the console beside the propped photograph, her reflection in the dark window over the light outside.",
  image=img("p5_s07.png", "35 s", "Emotional landing of the reveal: the loop is personal.",
   "Medium close-up from slightly behind and beside Lena, toward the window.",
   "Seated, half-turned toward the photograph propped against the console; her faint reflection visible in the dark window glass.",
   CONTROL.capitalize() + "; at night.",
   "Low warm lamplight on her and the photo; her reflection in the glass overlapping the cold white-blue light outside; navy shadows.",
   "Grief, wonder and vertigo at once.",
   "The photograph sharp in the left foreground, Lena in the centre, her reflection and the light in the window on the right.",
   "The photograph of young Elena propped against the console; Lena's reflection in the window; the light outside.",
   "The photograph is the same one as p4_s09; same Lena.",
   "readable text on the photo, a second real person in the room",
   f"Medium close-up from slightly behind and beside {LENA}, seated at the console of {CONTROL}, at night. Propped against the console in the left foreground, in sharp focus, is {PHOTO}. Lena is half-turned toward it, her face soft and grieving, almost smiling. In the large dark window her faint reflection overlaps the night outside, where {LIGHT} hangs above the dish. Low warm lamplight on her and the photograph, cold white-blue light in the glass, deep navy shadows. Quiet, intimate, vertiginous."),
  music="Tension 5, emotional: the mother theme, fuller than in Part 4, then held.",
  sfx="A faint breath of a laugh; room tone; a soft swell under 'You called. She answered.'",
  silence="1.0 s before 'I named myself.'; 1.2 s after 'She answered.'", transition="Dissolve to the exterior."),
 dict(id="s08", title="The loop", lines=[
   ("N", "Outside, the light has grown again. The snow on the plateau glows faintly blue, as if the moon has come down to "
         "sit on the dish. On the shortwave, the gaps aren't eleven seconds anymore. They're a minute. Then two."),
   ("ORCA", "Whatever goes into the channel comes out before it was sent. Eleven hours at a time. Sent with enough power, "
            "with the light above the dish, it falls all the way back. To the night the channel opened."),
   ("LENA", "Forty-one years."),
   ("ORCA", "The channel stays open until the call is made. It has been waiting for you to make it."),
   ("N", "A loop. A message that has always been travelling, because she was always going to send it.")],
  visual="Exterior night: the dish under the swollen light, the snow glowing blue, the control room window lit, a tiny figure inside.",
  image=img("p5_s08.png", "45 s", "The rules of the loop, stated once, simply; the scale of the light.",
   "Extreme wide exterior shot, low angle across the snow.",
   "Only a tiny silhouette in the lit control room window of the low observatory building.",
   "The barren snow-covered high-desert plateau at night, snowy mountain ridges behind, the dish and the small observatory building.",
   "The light, huge and white-blue, overhead; the snow glowing faintly blue; one warm lit window; the red warning light on the dish rim.",
   "Awe and dread; something enormous and patient.",
   "The dish on the right third, the observatory building small on the left, the light high in the upper left; lots of sky.",
   "The dish with its red rim light; the huge light; the lit window with a tiny figure.",
   "Same dish, plateau and building as Parts 1–4 (p3_s14); the light much larger than before; no vegetation.",
   "trees, vegetation, city lights, aurora, extra people outside",
   f"Extreme wide low-angle exterior night shot across a barren, snow-covered high-desert plateau with snowy mountain ridges behind. {DISH} stands on the right third; on the left, the small low observatory building, one window warmly lit, with a tiny silhouette of a woman inside. High in the sky hangs {LIGHT}, now enormous, casting a faint cold blue glow across the snow so the whole plateau seems to shine. Deep navy sky, a few stars, the red warning light on the dish rim. No trees or vegetation. Awe, dread, stillness."),
  music="Tension 6. Wide, slow strings; the eleven-beat pulse underneath.",
  sfx="Wind across the plateau; a shortwave dropout heard faintly from inside; a deep swell on 'Forty-one years.'",
  silence="0.8 s before 'Forty-one years.'", transition="Cut to the dark control room."),
 dict(id="s09", title="One more file", lines=[
   ("N", "It's past midnight when ORCA speaks again, quieter than Lena has ever heard it."),
   ("ORCA", "There is one more recording. Your mother asked me never to play it for you."),
   ("LENA", "Why?"),
   ("ORCA", "She thought it would hurt you. I think you need to hear it."),
   ("N", "Lena knows the night before ORCA says it. Nineteen years ago. The night of the mountain road. When the "
         "police came to the house at dawn, the old radio in the kitchen was still on, hissing, tuned to nothing at "
         "all. Lena switched it off. She has never known why her mother left it on."),
   ("LENA", "Play it.")],
  visual="Wide shot of the dark control room after midnight: Lena small at the console, a single speaker grille, red lamps, the deck.",
  image=img("p5_s09.png", "30 s", "Escalation: the last secret ORCA has kept.",
   "Wide shot from the back corner of the room.",
   "Seated small at the console, shoulders hunched, facing a speaker grille, the photograph beside her.",
   CONTROL.capitalize() + "; after midnight, almost dark.",
   "Nearly dark: red status lamps, the amber glow of the deck's meters, the cold white-blue glow of the light through the window.",
   "Dread; the quiet before the worst thing.",
   "Lena small in the centre-right; lots of dark room around her; the window glowing at the top.",
   "The speaker grille; the reel-to-reel deck on the console; red lamps.",
   "Same control room, deck and photo as images 4–7.",
   "readable screens, extra people",
   f"Wide shot from the back corner of {CONTROL}, after midnight, almost completely dark. {LENA}, sits small at the long console, shoulders hunched, facing a metal speaker grille, with {DECK} beside her and a small photograph propped against the console. Only tiny red status lamps, the warm amber glow of the VU meters, and the cold white-blue glow of the light through the big window light the room. Deep navy darkness fills most of the frame. Heavy, quiet dread."),
  music="Tension 7. Almost nothing: a sub drone; a single low piano note on 'The night of the mountain road.'",
  sfx="Room tone; ORCA's speaker crackle before it speaks; a soft dark tone on 'Play it.'",
  silence="1.5 s before 'Play it.'", transition="Fade through black to the road."),
 dict(id="s10", title="The mountain road", lines=[
   ("N", "Three seventeen in the morning, nineteen years ago. The signature came back for one night only. Three. Two. "
         "One. And somewhere on the mountain road below the observatory, a car radio answered."),
   ("ELENA", "ORCA, it's Elena. I heard it on the radio at home. I'm coming up. I'm almost there."),
   ("N", "Static. A long, rising tone. Then nothing. Her mother never reached the top of the road. For nineteen years, "
         "Lena wondered why she was driving up the mountain at three in the morning. Now she knows. She was coming here. "
         "She was coming to listen. Her mother's last words weren't for her daughter. They were for a machine. And the "
         "machine kept them for nineteen years.")],
  visual="Night, nineteen years ago: a lone car's headlights climbing a snowy switchback road below the observatory; a faint light in the sky.",
  image=img("p5_s10.png", "45 s", "The emotional core: the truth about Elena's death.",
   "High wide shot looking down the mountainside at the switchbacks.",
   "No Lena. No visible people at all.",
   "A narrow switchback road climbing a barren, snow-covered mountainside at night; far above, the faint shape of the observatory and the dish on the summit ridge.",
   "The car's two warm headlight beams cutting through light snowfall; a faint white-blue point of light in the sky above the summit; navy night.",
   "Loneliness and inevitability; a memory nobody saw.",
   "The road snaking from the lower left to the upper right; the car on the middle bend; the summit and the faint light at the top.",
   "One older 1990s-style car (no logos, no number plate) with headlights on; the switchbacks; the observatory far above.",
   "The same plateau and dish seen from far below; slightly faded, cooler tones (nineteen years ago).",
   "trees, vegetation, people, readable number plates, logos, road signs",
   f"High wide shot looking down a barren, snow-covered mountainside at night. A narrow switchback road climbs from the lower left to the upper right; on its middle bend, a single older 1990s-style car with no logos or number plate climbs alone, its two warm headlight beams cutting through light falling snow. Far above, on the summit ridge, the faint silhouette of a small observatory and a white radio telescope dish, and in the sky above it a faint white-blue point of light. No trees or vegetation, only rock and snow. Cool, slightly faded tones like a memory; deep navy night. Lonely and inevitable."),
  music="Tension 7. The mother theme in a cold register; out completely after 'Then nothing.'",
  sfx="The three pulses, distant; an old car climbing; car-radio static under Elena; a long rising tone, cut off.",
  silence="2.0 s of nothing after the tone; 1.0 s before 'She was coming to listen.'", transition="Dissolve to Lena."),
 dict(id="s11", title="Warn her", lines=[
   ("N", "Lena sits very still. And the thought arrives quietly, the way the worst ideas do. The channel runs backwards. "
         "Whatever she sends tonight will be heard in the past. She could warn her. One sentence. Don't drive up the "
         "mountain. Stay home. Stay with her."),
   ("LENA", "If I tell her not to come…"),
   ("ORCA", "Then she never hears the call the way it was sent. And the loop doesn't close."),
   ("LENA", "And if it doesn't close?"),
   ("ORCA", "Then the channel stays open. And the light stops waiting.")],
  visual="Lena gripping the edge of the console, head bowed, the white-blue light falling across her from the window.",
  image=img("p5_s11.png", "40 s", "The impossible choice is set up (resolved in Part 6).",
   "Medium shot from the front-side, slightly high angle.",
   "Standing, both hands gripping the edge of the console, head bowed, curls fallen forward, eyes closed or downcast; the photograph under one hand.",
   CONTROL.capitalize() + "; at night.",
   "A hard cold white-blue beam from the window falling across her shoulders and the console; red lamps; deep navy shadows.",
   "Temptation and grief; an impossible choice.",
   "Lena centred, the beam slicing diagonally across the frame from the upper right.",
   "Her hands gripping the console; the photograph under one hand; the cold beam.",
   "Same control room; same Lena.",
   "crying openly, dramatic gestures",
   f"Medium shot from the front-side, slightly high angle, in {CONTROL}, at night. {LENA}, stands with both hands gripping the edge of the console, head bowed, a few curls fallen forward, eyes downcast; one hand rests on a small faded photograph. A hard, cold white-blue beam of light from the big window slices diagonally across her shoulders and the console; small red status lamps glow; everything else falls into deep navy shadow. Restrained, heavy, torn."),
  music="Tension 8. A rising dissonant swell under ORCA's lines, cut dead before 'And the light stops waiting.'",
  sfx="Her hands tightening on the console; a deep rumble in the building; a dark thump after the last line.",
  silence="1.0 s before 'Stay with her.'; 1.5 s before 'Then the channel stays open.'", transition="Cut to the dish."),
 dict(id="s12", title="One sixteen", lines=[
   ("N", "One sixteen. Every radio on Earth is silent now. Outside, the dish begins to move on its own. The great white "
         "bowl tilts slowly, patiently, until it points straight up at the light. The red lamp on its rim blinks once. "
         "And on the console, the old microphone nobody has used in years switches itself on. Lena already knows what "
         "she is supposed to say. She heard it this afternoon, coming down through the dish, in her own voice."),
   ("TX", "Lena. You were not the first one to hear me."),
   ("N", "Not the first. Her mother was. And Lena was always going to be the one who called.")],
  visual="Exterior: the dish tilting straight up toward the light directly overhead; snow; the red rim lamp.",
  image=img("p5_s12.png", "40 s", "The final window opens: everything aligns for 1:17.",
   "Low-angle wide shot from the foot of the dish, looking up.",
   "No Lena (or a tiny silhouette in the distant lit window).",
   "The foot of the dish on the snowy plateau at night; the steel lattice mount and service stairway; snowy ridges.",
   "The light directly overhead, enormous, flooding the dish bowl with white-blue light; the red rim lamp; navy sky.",
   "Inevitability; the machine answering on its own.",
   "The dish bowl tilted straight up filling the upper frame, the light above it at the top centre, the lattice mount below.",
   "The dish pointing straight up; the light overhead; the red rim lamp.",
   "Same dish as all previous parts; the light at its largest so far.",
   "trees, vegetation, people, sparks",
   f"Low-angle wide shot from the foot of {DISH}, on the barren snow-covered plateau at night, looking up. The great white bowl is tilted to point straight up into the sky, where {LIGHT}, now enormous, hangs directly overhead and floods the inside of the dish with cold white-blue light. The steel lattice mount and service stairway rise in the foreground, rimed with frost; the small red warning light glows on the rim. Snowy ridges at the edges, deep navy sky. No trees, no people. Vast, inevitable, silent."),
  music="Tension 8. Low brass-like swell as the dish moves; then a held high tone.",
  sfx="The dish motor groaning as it slews; frost cracking; the microphone click-on with a faint live hum; radio interference under the replayed 2:17 transmission.",
  silence="1.0 s before 'And on the console'; 0.8 s before the replayed transmission.", transition="Cut to Lena at the microphone."),
 dict(id="s13", title="This time", lines=[
   ("N", "Then the speakers come alive. Three pulses. Two. One. Eleven seconds of silence."),
   ("N", "And on every screen in the room, the countdown begins again, for the last time. Ten. Nine. Eight. Lena stands in front of the "
         "microphone with the photograph in her hand. Her mother's voice. Her own voice. The same night, forty-one years "
         "apart."),
   ("ORCA", "Lena."),
   ("LENA", "I know."),
   ("ORCA", "This time, you have to send it.")],
  visual="Lena standing before the old console microphone, photograph in hand, the light flooding the room white-blue through the window.",
  image=img("p5_s13.png", "50 s", "Cliffhanger: the countdown begins; she must send the call.",
   "Medium close-up, slightly low angle, from beside the microphone.",
   "Standing before the old desk microphone, the photograph held at her side, face lit white-blue, eyes steady and wet, resolved and terrified.",
   CONTROL.capitalize() + "; at 1:17 a.m., the window blazing with the light.",
   "Overwhelming cold white-blue light pouring through the window behind her; small red status lamps; a warm amber edge from the deck; deep navy shadows.",
   "The point of no return.",
   "The vintage microphone sharp in the left foreground, Lena in the centre-right, the blazing window behind her.",
   "The old desk microphone (no logos); the photograph in her hand; the blazing light in the window; red lamps.",
   "Same Lena, control room, photograph and deck; the closing image of Part 5 and the bridge to Part 6.",
   "readable screens or numbers, a countdown shown as text, logos on the microphone",
   f"Medium close-up from a slightly low angle beside an old vintage desk microphone (no logos) on the console of {CONTROL}, at night. {LENA}, stands before the microphone in the centre-right, holding a small faded photograph at her side, her face lit by overwhelming cold white-blue light pouring through the big window behind her, where the light now fills the sky. Her eyes are steady and wet, resolved and terrified. Small red status lamps glow on the console; a warm amber edge from an old tape deck. The microphone is sharp in the left foreground. Deep navy shadows. The point of no return."),
  music="Tension 9. The full score builds under the countdown, then cuts to silence before ORCA's last line.",
  sfx="Speaker crackle; the three pulses; eleven seconds of true silence; the dark countdown tones ten, nine, eight underneath; after the last line, one more countdown tone, then nothing.",
  silence="11 s of silence after 'One.'; 1.2 s before 'This time, you have to send it.'; 2 s after it, then the ending card.",
  transition="Cut to black; the TO BE CONTINUED card."),
]


def words(t: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'’]+", t))


def scene_text(sc) -> str:
    """Narration text with every dialogue line in curly quotes (the pipeline voices quotes per QUOTES)."""
    return " ".join(t if sp == "N" else f"“{t}”" for sp, t in sc["lines"])


def quote_speakers(sc) -> list[str]:
    return [SPEAKER[sp] for sp, _ in sc["lines"] if sp != "N"]


def prompt(sc) -> str:
    im = sc["image"]
    return f"{STYLE} {im['body']} {NEG} Also avoid: {im['extra']}."


if __name__ == "__main__":
    here = Path(__file__).parent
    root = here.parents[1]
    w_story = sum(words(t) for sc in S for _, t in sc["lines"])
    est = w_story / 2.59 + 32                      # calibrated pace (Part 2/3) + designed pauses and silences
    total = est + 18 + 21 + 8
    o = [f"# {TITLE}", "", "*Production script. Every line has its speaker.*", "",
         f"**Story:** {w_story} words · **estimated runtime:** about {total / 60:.1f} min "
         f"(cold open ~18 s · CS Vault intro ~21 s · story ~{est / 60:.1f} min · ending ~8 s)", "",
         "**Voices (all established):** Narrator · **Lena** (af_heart) · **ORCA** (bm_lewis, machine texture) · "
         "**Elena (recording)** (bf_emma, old-recording texture: her last tape in the recap, and her car-radio call "
         "from nineteen years ago) · **Lena (the first call)**: Lena's voice as a 41-year-old transmission, the voice "
         "found under the pulses.", "",
         "## Cold open", ""] + [f"**{LABEL[s]}:** {t}" for s, t in COLD] + ["", "*CS Vault intro (approved, with the channel line).*", ""]
    bd = ["# Part 5 scene breakdown", "", "| # | Scene | Speakers | Image | Music | Sound | Silence | Transition |",
          "|---|---|---|---|---|---|---|---|"]
    for i, sc in enumerate(S, 1):
        o += [f"## Scene {i} ({sc['id']}) · {sc['title']}", ""]
        o += [f"**{LABEL[s]}:** {t}" for s, t in sc["lines"]] + [""]
        o += [f"*Visual:* {sc['visual']}  ", f"*Music:* {sc['music']}  ", f"*Sound:* {sc['sfx']}  ",
              f"*Silence:* {sc['silence']}  ", f"*Transition:* {sc['transition']}", ""]
        spk = ", ".join(sorted({LABEL[s] for s, _ in sc["lines"]}))
        img = sc["image"]["file"] if sc["image"] else f"reuse: {sc['reuse']}"
        bd.append(f"| {i} | {sc['id']} {sc['title']} | {spk} | {img} | {sc['music']} | {sc['sfx']} | {sc['silence']} | {sc['transition']} |")
    o += ["## Ending", ""] + [f"**{LABEL[s]}:** {t}" for s, t in OUTRO] + ["", "*Card: TO BE CONTINUED · PART 6 · THE FINALE.*", ""]
    (here / "the-quiet-frequency-part-5.SCRIPT.md").write_text("\n".join(o), encoding="utf-8")
    (here / "the-quiet-frequency-part-5.SCENES.md").write_text("\n".join(bd), encoding="utf-8")

    imgs = [sc for sc in S if sc["image"]]
    m = [f"# {TITLE} · image prompt package ({len(imgs)} images)", "",
         "**Save to:** `projects/the-quiet-frequency-part-5/images/`, with exactly these filenames (`.png`, `.jpg` or "
         "`.webp`). Then run one command for the final video:", "", "```bash",
         "python examples/studio/the-quiet-frequency-part-5.build.py --render", "```", "",
         "Scene s01 (the recap) reuses the Part 4 final image. Image 7 (`p5_s08`, the dish under the light) is also used behind the cold open.", "",
         "## Keeping Lena (and Elena) consistent in ChatGPT", "",
         "1. One chat for all images, generated **in order**.",
         "2. First upload the Lena references from Part 4: `projects/the-quiet-frequency-part-4/images/p4_s07.webp` "
         "(close-up) and `p4_s05.webp` (full figure). Say: *\"This is Lena. Keep her exactly the same in every image: "
         "same face, age, olive skin, dark curly hair in a messy bun, the same dark charcoal wool coat. Photorealistic, "
         "16:9 landscape, 1920×1080, no text.\"*",
         "3. **The archive** (image 1): upload `p4_s12.webp` (the revised snowy-window version): *\"same breaker panel and "
         "archive as this one\"*. **The control room** (images 2–6, 8, 10, 12): upload `p4_s02.webp`: *\"this is the "
         "control room: same console, speaker grilles and big window\"*.",
         "4. **The reel-to-reel deck** (images 4, 8, 12): upload `p4_s05.webp`: *\"same machine as this one\"*.",
         "5. **The photograph** (images 6, 8, 10, 12): upload `p4_s09.webp`: *\"the same old photograph of the young woman\"*.",
         "6. **The dish** (images 7, 11): upload `projects/the-quiet-frequency-part-3/images/p3_s14.webp`: *\"same "
         "dish and plateau\"*. Image 9 (the mountain road) has no Lena and no people at all.",
         "7. Square or portrait result → *\"Make it 16:9 landscape, 1920×1080, same image.\"* Any text → *\"Same image, no "
         "text, letters or numbers anywhere.\"*", "",
         f"**Lena:** {LENA}.", "", f"**The dish:** {DISH}.", "",
         f"**The control room:** {CONTROL}.", "", f"**Style:** {STYLE}", "", f"**Always excluded:** {NEG}", "", "---", ""]
    for n, sc in enumerate(imgs, 1):
        im = sc["image"]
        m += [f"## Image {n} of {len(imgs)} · `{im['file']}` · scene {sc['id']} · {sc['title']}", "",
              f"**Scene:** {sc['visual']}", "", "| | |", "|---|---|",
              f"| **Approx. duration** | {im['dur']} |", f"| **Story purpose** | {im['purpose']} |",
              f"| **Narration / dialogue** | " + " ".join(f"*{LABEL[sp]}:* {t}" for sp, t in sc["lines"]) + " |",
              f"| **Lena: appearance and position** | {im['lena']} |", f"| **Environment / background** | {im['env']} |",
              f"| **Camera angle and shot type** | {im['shot']} |", f"| **Lighting and palette** | {im['light']} |",
              f"| **Mood and atmosphere** | {im['mood']} |", f"| **Composition and framing** | {im['comp']} |",
              f"| **Must be visible** | {im['objects']} |", f"| **Continuity** | {im['cont']} |",
              f"| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |",
              f"| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: {im['extra']} |",
              "", "**Prompt (copy and paste):**", "", "```", prompt(sc), "```", "", "---", ""]
    m += ["## Checklist", "", "| # | Filename | Scene | Shot |", "|---|---|---|---|"]
    m += [f"| {n} | `{sc['image']['file']}` | {sc['id']} {sc['title']} | {sc['image']['shot']} |" for n, sc in enumerate(imgs, 1)]
    (here / "the-quiet-frequency-part-5.IMAGES.md").write_text("\n".join(m) + "\n", encoding="utf-8")
    proj = root / "projects" / "the-quiet-frequency-part-5"
    proj.mkdir(parents=True, exist_ok=True)
    for f in ("SCRIPT", "SCENES", "IMAGES"):
        (proj / f"{f}.md").write_text((here / f"the-quiet-frequency-part-5.{f}.md").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"story words {w_story} | est. total {total / 60:.1f} min | images {len(imgs)} | prompt words "
          f"{min(words(prompt(s)) for s in imgs)}–{max(words(prompt(s)) for s in imgs)}")
    for sc in S:
        print(f"  {sc['id']} {sum(words(t) for _, t in sc['lines']):4d} w  {sc['title']}")
