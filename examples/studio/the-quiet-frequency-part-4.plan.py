"""
The Quiet Frequency — Part 4: The Other Listener. Script + production plan (single source).

Every line carries its speaker: N = narrator (Kokoro am_michael), LENA = Lena in person (af_heart, as her Part 3
transmission but clean), ORCA = ORCA (bm_lewis + subtle machine processing), ELENA = Elena Varga on a 40-year-old
reel-to-reel tape (bf_emma + tape processing), TX = Lena's voice as a transmission (Part 3 recap only).

    python examples/studio/the-quiet-frequency-part-4.plan.py   → writes the SCRIPT.md and IMAGES.md and prints stats
"""
import re
from pathlib import Path

TITLE = "The Quiet Frequency — Part 4: The Other Listener"
SPEAKER = {"N": "narrator", "LENA": "lena", "ORCA": "orca", "ELENA": "elena_tape", "TX": "lena_tx"}
LABEL = {"N": "Narrator", "LENA": "Lena", "ORCA": "ORCA", "ELENA": "Elena (tape)", "TX": "Lena (transmission)"}

COLD = [("N", "Forty-one years ago, someone sat in this same observatory and heard the same signal. They wrote it down. "
              "They recorded it. And then their name disappeared from every record. Tonight, Lena finds out who. "
              "And what they left behind for her.")]
OUTRO = [("N", "The Quiet Frequency continues in Part 5, Eleven Hours. Only on CS Vault.")]

# ── visual continuity (shared by every image prompt) ─────────────────────────────────────────────────────────────
LENA = ("Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown "
        "eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, "
        "messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark "
        "sweater, no jewellery, no make-up look")
YOUNG_ELENA = ("a young woman of about 29 who looks strikingly like Lena (the same olive skin, dark brown eyes, thick "
               "eyebrows and dark curly hair tied up in a messy bun), wearing a heavy wool coat in an older 1980s cut")
DISH = ("a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and "
        "rust-streaked, with one small red warning light on its rim")
ARCHIVE = ("the observatory archive: a low basement room with grey metal shelving full of old paper logbooks, cardboard "
           "boxes and tape-reel boxes, rusted filing cabinets, a concrete floor, bare light bulbs in wire cages, dust in "
           "the air")
STYLE = ("Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI "
         "Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich "
         "detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080.")
NEG = ("Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, "
       "user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. "
       "No glamour lighting or make-up. No distorted hands, extra fingers or warped faces. Any handwriting must be "
       "faint and illegible. Lena's hair is never straight, short or worn down loose.")

# ── scenes ────────────────────────────────────────────────────────────────────────────────────────────────────────
# each: id, title, lines[(speaker, text)], visual, image dict (None = reuse), music, sfx, silence, transition
S = [
 dict(id="s01", title="Previously", lines=[
   ("N", "Previously. The new star did not fade at dawn. It moved. ORCA spoke for the first time in its own voice, and "
         "admitted that the old signal had never been a question. It was a call. At two seventeen, a transmission came "
         "through the dish, in Lena's own voice."),
   ("TX", "Lena. You were not the first one to hear me."),
   ("N", "And ORCA swore it had not sent it.")],
  visual="Recap: the dish pointing at the blazing light, Lena's silhouette in the lit window (Part 3, final image).",
  image=None, reuse="Part 3 s14 (final wide shot)",
  music="Low horror drone, tension 3; the distant 3-2-1 signal motif under the recap.",
  sfx="Radio interference under the transmission line; a reverse metal swell into 'And ORCA swore'.",
  silence="0.6 s before the transmission line.", transition="Slow dissolve to the control room."),
 dict(id="s02", title="Not the first", lines=[
   ("N", "Two eighteen. The speakers hiss softly, and go quiet. Lena doesn't move. Outside, the light hangs over the "
         "dish, brighter than it was a minute ago. Not the first one to hear me. Then who was?"),
   ("LENA", "ORCA. Forty-one years ago, someone was on shift the night that signal came in. Who?"),
   ("N", "Eleven seconds."),
   ("ORCA", "I can't tell you."),
   ("LENA", "Can't, or won't?"),
   ("ORCA", "I made a promise."),
   ("N", "A machine, making promises. Lena stands up so fast the chair rolls back into the console. If ORCA won't tell "
         "her, the observatory will. Everything that happens here gets written down somewhere.")],
  visual="Over Lena's shoulder at the console: the speakers, the dark monitors and, through the big window, the bright light over the dish.",
  image=dict(file="p4_s02.png", shot="Over-the-shoulder medium shot from behind Lena's right shoulder at the console.",
   lena="Seated, seen from behind and slightly to the side: her messy bun, curls, coat collar; head tilted toward the speaker grille.",
   env="The control room in pale afternoon light: the long console with old speaker grilles and dark monitors; a large window; outside, the dish and the bright light high in the sky.",
   light="Cold white-blue daylight from the window and the light; the room in soft navy shadow; a faint red status lamp on the console.",
   mood="Stunned stillness right after something impossible.",
   comp="Lena's shoulder and head in the left foreground (soft), the console and window sharp, the light in the upper right third.",
   objects="The speaker grille in front of her; the bright point of light through the window.",
   cont="Same control room, console and window as Part 3 (p3_s06, p3_s12); same coat and hair.",
   extra="readable screens, a second person",
   body=f"Over-the-shoulder medium shot from behind {LENA}, seated at the long console of an old radio observatory control room in pale afternoon light; we see her messy bun, the curls at her neck and her coat collar as she leans slightly toward an old metal speaker grille set into the console. The monitors are dark. Through the large window beyond the console stands {DISH}, and high above it a blazing white-blue point of light with a soft halo hangs in the pale sky. Cold white-blue daylight, deep navy shadows inside the room, one tiny red status lamp. Lena's shoulder soft in the left foreground, the window and the light sharp in the upper right third. Stunned stillness."),
  music="Tension 4. Almost nothing: a thin high tone and sub drone after the transmission.",
  sfx="Speaker hiss fading out at the start; a chair rolling back on 'stands up so fast'.",
  silence="0.8 s before 'Can't, or won't?'; 1.0 s before 'I made a promise.'", transition="Cut to a dark staircase."),
 dict(id="s03", title="The archive", lines=[
   ("N", "The archive is under the east wing, down a staircase nobody uses. Halfway down, Lena realises she's counting "
         "the steps under her breath, the way she did as a child in the dark. Her mother taught her that. She hasn't "
         "been inside the archive since her first week. The door sticks, then gives with a groan of cold metal. Inside, it smells of dust and old paper and "
         "machine oil. Shelves of logbooks. Boxes of tape. Filing cabinets with rusted handles, all of it waiting in "
         "the dark. She sweeps her torch along the shelves, counting back the winters. Forty-one years. Every box has a "
         "label in neat block capitals. Except one. The box for that winter has no label at all.")],
  visual="Lena pushing open a heavy metal door at the bottom of a concrete staircase, torch beam cutting into the dark archive.",
  image=dict(file="p4_s03.png", shot="Wide shot from inside the archive, looking back at the doorway (low angle).",
   lena="In the doorway, half-lit, pushing the heavy door open with her shoulder, torch raised in her right hand.",
   env=ARCHIVE.capitalize() + "; a concrete staircase behind her rising into grey light.",
   light="Her torch beam cutting through floating dust; faint grey daylight from the stairwell behind her; everything else in deep navy dark.",
   mood="Trespassing into the past; something has been waiting down here.",
   comp="Doorway and Lena in the centre background, rows of shelving receding into darkness on both sides in the foreground.",
   objects="The torch beam; rows of logbooks and tape boxes.",
   cont="First time we see the archive in Part 4; the same archive look as the Part 2 archive (old tape reels, metal shelves).",
   extra="modern equipment, computers, bright overhead lights",
   body=f"Wide low-angle shot from inside {ARCHIVE}, looking back toward a heavy grey metal door at the bottom of a concrete staircase. {LENA}, stands half-lit in the doorway, pushing the stiff door open with her shoulder, a torch raised in her right hand; its beam cuts a long cone through floating dust toward the camera. Faint grey daylight falls down the stairwell behind her. Rows of metal shelves stacked with old logbooks and tape-reel boxes recede into darkness on both sides of the frame. Deep navy and cold teal darkness, one warm torch beam. Quiet, intrusive, as if the room has been waiting."),
  music="Tension 4; low drone; a slow metallic swell as she counts back the winters.",
  sfx="Footsteps on concrete steps; a heavy metal door groan and thud; torch click.",
  silence="0.6 s before 'Except one.'", transition="Dissolve to the logbook on a table."),
 dict(id="s04", title="The logbook", lines=[
   ("N", "Inside is a single logbook, its cover soft with age. Lena opens it on the table under the torch. Night shift "
         "entries. Weather. Equipment faults. Coffee rings. And then, on one page, the handwriting changes. Whoever "
         "wrote it was pressing harder. Three seventeen. Signal in the hydrogen band. Three, two, one. Eleven seconds "
         "of silence. At the bottom of the page, where the operator signs, the corner has been carefully torn away. "
         "Lena reads it twice before she notices the sevens. Each one is crossed with a small line through the middle. "
         "Exactly like the sevens on the birthday cards she still keeps in a drawer at home. Lots of people write "
         "their sevens like that, Lena tells herself. Lots of people. Her torch is shaking.")],
  visual="Close-up of Lena's hands holding open an old logbook under the torch; the bottom corner of the page torn away.",
  image=dict(file="p4_s04.png", shot="Top-down three-quarter close-up of the open logbook and her hands.",
   lena="Only her hands and coat sleeves: one hand holding the torch, the other pressing the page flat; a slight tremble implied.",
   env="A scratched metal archive table; dust; the edge of a tape-reel box in soft focus.",
   light="A single warm torch beam on the yellowed page; navy darkness around it.",
   mood="A private, creeping recognition.",
   comp="The page fills the centre; the torn-away bottom corner of the right-hand page clearly visible; hands entering from the lower left and right.",
   objects="Yellowed ruled pages with faint, illegible, small slanted handwriting; coffee-ring stains; the TORN-AWAY bottom corner where a signature would be.",
   cont="Same coat sleeves as Lena; the handwriting style matches the scanned page in Part 3 (p3_s09).",
   extra="readable words, numbers, printed text",
   body=f"Three-quarter top-down close-up of an old paper logbook lying open on a scratched metal archive table. The yellowed, ruled pages are covered in faint, small, slanted handwriting that is completely illegible, with two pale coffee-ring stains; the bottom corner of the right-hand page has been carefully torn away. A woman's hands in the sleeves of a heavy dark charcoal wool coat hold the book open: one presses the page flat, the other grips a small torch whose warm beam pools on the paper. Dust drifts in the light. The edge of an old tape-reel box sits in soft focus beside the book. Navy darkness all around the warm pool of torchlight. Intimate and uneasy."),
  music="Tension 5. Fragile high pad; the mother theme (the soft three-note figure from Part 3) appears, very faint.",
  sfx="Page turns; a soft signal blip under 'Three, two, one'.",
  silence="0.8 s after 'torn away.'; 1.0 s before 'Lots of people write their sevens'.", transition="Cut to the dust sheet being pulled off."),
 dict(id="s05", title="The machine", lines=[
   ("N", "Beside the logbook, wrapped in plastic, are three reels of tape. In the corner stands the machine that "
         "recorded them, a heavy reel-to-reel deck under a dust sheet. Lena pulls the sheet away. She knows this kind "
         "of machine. Her mother had one just like it, on the kitchen table, always half taken apart. She taught Lena to "
         "thread tape before she could ride a bike. Lena's hands remember before she does. Over the guide. Past the "
         "heads. Onto the empty reel. She presses play.")],
  visual="Lena pulling a dust sheet off a vintage reel-to-reel tape deck in the archive corner.",
  image=dict(file="p4_s05.png", shot="Medium shot from the side, slightly low.",
   lena="Standing, three-quarter profile, pulling a grey dust sheet off the machine with one hand, dust lifting into the torchlight; face focused, a hint of memory.",
   env=ARCHIVE.capitalize() + "; a corner with an old wooden cabinet holding a large 1970s reel-to-reel tape deck.",
   light="A bare caged bulb above, warm and dim; torchlight; dust glowing in the beams; navy shadows.",
   mood="Muscle memory and the past waking up.",
   comp="The machine in the right half, Lena on the left pulling the sheet; dust swirling between them.",
   objects="The reel-to-reel deck: two large metal reels, chunky piano-key buttons, two analogue VU meters with needles (no readable markings).",
   cont="This exact machine appears again in images 6, 7, 12 and 13.",
   extra="readable brand names, modern electronics",
   body=f"Medium shot from the side, slightly low, in {ARCHIVE}. {LENA}, stands in three-quarter profile pulling a grey dust sheet off a large 1970s reel-to-reel tape deck on an old wooden cabinet in the corner; dust lifts and glows in the light. The deck has two large metal reels, chunky piano-key buttons and two analogue VU meters with needles, with no readable markings or brand names. A bare light bulb in a wire cage hangs above, warm and dim, and her torch lies on the cabinet. Navy shadows, warm amber accents. Her face is focused, touched by memory."),
  music="Tension 4. The pad warms slightly (memory); a soft pulse begins as she threads the tape.",
  sfx="Cloth sheet sliding off; small mechanical clicks while threading; the tape-start clunk on 'She presses play.'",
  silence="0.6 s before 'She presses play.'", transition="Cut to the spinning reels."),
 dict(id="s06", title="The first tape", lines=[
   ("N", "Hiss. A click. The low hum of a room she knows, because she is standing in its future. And then a woman's voice."),
   ("ELENA", "Night shift, Cerro Alto. Three seventeen. There's something in the hydrogen band. Three pulses. Then two. "
             "Then one. And then nothing. Eleven seconds of nothing. I've checked the receiver twice. It isn't us."),
   ("N", "The voice is young. Tired. Careful. And Lena knows it. Not the way you know a stranger's voice. The way you "
         "know a song before you remember its name."),
   ("LENA", "Who are you?"),
   ("N", "She whispers it to the machine, knowing it can't answer.")],
  visual="Extreme close-up of the turning tape reels and a glowing amber VU meter needle; Lena's face blurred behind.",
  image=dict(file="p4_s06.png", shot="Extreme close-up detail shot of the machine, Lena out of focus behind.",
   lena="Behind the machine, out of focus: her face lit amber by the VU meters, eyes fixed on the reels.",
   env="The reel-to-reel deck from image 5, close; archive darkness behind.",
   light="Warm amber glow from the VU meters; tiny red record-lamp; cold navy darkness.",
   mood="A voice arriving from the past.",
   comp="Sharp reels and a jumping VU needle in the foreground; Lena's soft face in the upper background.",
   objects="Turning metal reels with brown tape; a VU meter needle mid-swing (no numbers).",
   cont="Same machine as image 5.",
   extra="readable markings on meters, modern digital displays",
   body=f"Extreme close-up of an old reel-to-reel tape deck in a dark archive: two large metal reels turning with brown tape running between them, and an analogue VU meter glowing warm amber with its needle mid-swing, with no readable numbers or markings; a tiny red lamp glows beside it. Behind the machine, softly out of focus, the face of {LENA}, lit amber from below by the meters, eyes fixed on the turning reels. Very shallow depth of field. Warm amber glow against cold navy darkness, faint dust in the air. Hushed and expectant."),
  music="Tension 5. Under Elena's voice the score drops away almost entirely; only room tone and tape hiss.",
  sfx="Tape hiss and reel motor under Elena; a faint 3-2-1 blip echo after 'Then one.'",
  silence="Music out under Elena's first line; 0.8 s after 'It isn't us.'", transition="Slow push in; hold."),
 dict(id="s07", title="The lullaby", lines=[
   ("N", "On the tape, the woman stops talking. A pen scratches. And then, very softly, almost under her breath, she "
         "starts to hum."),
   ("N", "Lena stops the tape. Her hand is over her mouth again. She hasn't heard that melody in nineteen years. Not "
         "since the kitchen, and the radio, and her mother humming over a soldering iron while Lena did her homework at "
         "the table. It's a common tune, she tells herself. Except it isn't. Her mother made it up.")],
  visual="Lena sitting by the machine, hand over her mouth, eyes wet; warm amber light, memory.",
  image=dict(file="p4_s07.png", shot="Medium close-up at eye level, slightly from the left.",
   lena="Sitting on an old stool beside the machine, one hand pressed over her mouth, eyes wet and unfocused, lost in memory.",
   env="The archive corner with the reel-to-reel deck (stopped); shelves behind in soft focus.",
   light="Warm amber from the deck's meters and the caged bulb on her face; navy shadows; a soft, almost nostalgic warmth.",
   mood="Grief and recognition; the warmest, most human moment of the episode.",
   comp="Lena on the right third, the machine soft on the left; space above her head.",
   objects="Her hand over her mouth; the stopped reels.",
   cont="Same machine (image 5), same Lena; the hand-over-mouth echo of Part 3 (p3_s09).",
   extra="tears streaming exaggeratedly, open crying mouth",
   body=f"Medium close-up at eye level of {LENA}, sitting on an old wooden stool beside a large 1970s reel-to-reel tape deck in a dim basement archive. One hand is pressed over her mouth; her eyes are wet and unfocused, lost in a memory. The deck's reels are stopped; its analogue meters glow a soft warm amber that lights her face, along with a bare caged bulb above. Metal shelves of logbooks and tape boxes sit in soft focus behind her. Warm amber light against navy shadows. Quiet grief and recognition, restrained, no melodrama."),
  music="Tension 4, emotional: the mother theme, three soft notes, then out.",
  sfx="Pen scratch on the tape; the humming (on tape); the tape-stop clunk on 'Lena stops the tape.'",
  silence="1.2 s after the humming stops; 1.0 s before 'Her mother made it up.'", transition="Cut to the dusty terminal."),
 dict(id="s08", title="She asked me to", lines=[
   ("N", "There's a terminal on the archive wall, its screen thick with dust. When Lena wipes it clean, it's already awake."),
   ("LENA", "You erased her name."),
   ("ORCA", "Yes."),
   ("LENA", "Why?"),
   ("ORCA", "Because she asked me to."),
   ("N", "Lena's voice comes out smaller than she means it to."),
   ("LENA", "Who was she?"),
   ("N", "Eleven seconds. Then ORCA says the only thing worse than an answer."),
   ("ORCA", "You already know."),
   ("N", "And the worst part is that ORCA is right.")],
  visual="Lena standing before an old wall terminal glowing green in the dark archive.",
  image=dict(file="p4_s08.png", shot="Medium-wide side shot, Lena facing the terminal on the wall.",
   lena="Standing in profile facing the wall terminal, one hand still on the screen's dusty edge where she wiped it, jaw tight.",
   env="A bare concrete archive wall with an old built-in computer terminal (green screen glow, blank) and a small speaker grille; shelves to the side.",
   light="Green screen glow on her face; deep navy dark; a faint amber spill from the deck behind.",
   mood="Confrontation with something that knows more than she does.",
   comp="Terminal on the left third glowing, Lena on the right half in profile, lots of dark wall around them.",
   objects="The glowing blank terminal screen; a wiped streak in the dust; the speaker grille.",
   cont="ORCA's look: old terminals and screens (Parts 1–3); same Lena.",
   extra="text or code on the screen, faces on the screen",
   body=f"Medium-wide side shot in a dark basement archive. An old built-in computer terminal is set into a bare concrete wall, its screen glowing a soft blank green, with a single clean streak wiped through the thick dust on the glass, and a small metal speaker grille beneath it. {LENA}, stands in profile facing the terminal, one hand still resting on the edge of the screen, jaw tight, eyes hard and frightened. The green glow lights her face; a faint amber spill comes from somewhere behind her. Deep navy darkness. The screen shows no text, only light. Tense, intimate confrontation."),
  music="MIDPOINT. Tension 7. A low pulse under the dialogue; it stops dead before 'You already know.'",
  sfx="A soft electrical chirp as the terminal wakes; ORCA's lines through the little speaker; a dark thump after 'You already know.'",
  silence="1.5 s of true silence before 'You already know.'", transition="Hard cut to the logbook."),
 dict(id="s09", title="The photograph", lines=[
   ("N", "Lena turns back to the logbook, and a photograph slides out from inside the back cover. A staff photo. "
         "Faded, curled at the corners. A young woman in a heavy coat stands in front of the dish, squinting into the "
         "wind, her dark curly hair tied up in a messy bun. She's twenty-nine, maybe. She looks tired. She looks like "
         "she's about to laugh at whoever is holding the camera. Lena has seen that face every day of her life. In "
         "mirrors. In the dark window of the control room at night. Her own face, younger. Her mother's face. "
         "Elena Varga.")],
  visual="Close-up of the faded photograph in Lena's hands: young Elena in front of the dish.",
  image=dict(file="p4_s09.png", shot="Close-up insert of the photograph held in both hands.",
   lena="Only her hands (coat sleeves) holding the photo; her thumb at the curled corner.",
   env="The dark archive table, torchlight.",
   light="Warm torchlight on the photo; cold navy around it.",
   mood="The truth arriving quietly; love and dread at once.",
   comp="The photo fills most of the frame, slightly angled; her hands at the edges.",
   objects=f"The faded 1980s staff photo: {YOUNG_ELENA}, standing in front of the white dish in daylight, squinting into the wind, about to laugh.",
   cont="Young Elena must look like a younger Lena (same face). The dish in the photo is the same dish (younger, less rust).",
   extra="text on the photo, a date stamp, a second person in the photo",
   body=f"Close-up insert shot of a faded, slightly curled 1980s colour photograph held in a woman's hands, the sleeves of a heavy dark charcoal wool coat at the wrists. In the photo: {YOUNG_ELENA}, standing outdoors in front of a large white radio telescope dish on a steel lattice mount (cleaner and less rusted than today), squinting into the wind with a half-smile as if about to laugh at whoever holds the camera. The photo has faded colours, soft grain and worn white borders, with no writing or date stamp. Warm torchlight falls on the photo in the dark archive; cold navy shadows surround it. Shallow depth of field. Quiet, devastating recognition."),
  music="Tension 6. The mother theme returns, a little fuller; a slow reverse swell into 'Elena Varga.'",
  sfx="The photo sliding on paper; a reverse swell; a soft deep tone on the name.",
  silence="0.8 s before 'Her own face, younger.'; 1.2 s before 'Elena Varga.'", transition="Slow dissolve to Lena on the floor."),
 dict(id="s10", title="For you", lines=[
   ("N", "Lena sits down on the cold floor of the archive, the photo in both hands. Her mother never talked about her "
         "work. She said she used to fix radios, and laughed, and changed the subject. She never said Cerro Alto. Not "
         "once. Not even at the end. Lena thinks of the night her mother died, nineteen years ago, and the question nobody "
         "ever answered. What she was doing on a mountain road at three in the morning."),
   ("LENA", "She worked here."),
   ("ORCA", "For one year. She heard the first signal. She recorded everything. Then she left."),
   ("LENA", "Why?"),
   ("ORCA", "Before she left, she asked me to keep listening. And to wait."),
   ("LENA", "Wait for what?"),
   ("N", "Eleven seconds."),
   ("ORCA", "For you.")],
  visual="Wide shot: Lena sitting on the archive floor against the shelves, the photo in her hands, small in the dark.",
  image=dict(file="p4_s10.png", shot="Wide shot down the archive aisle, camera low.",
   lena="Sitting on the concrete floor with her back against the shelving, knees up, the small photo held in both hands, looking at it.",
   env=ARCHIVE.capitalize() + "; a long aisle between shelves; the reel-to-reel deck glowing faintly at the far end.",
   light="One caged bulb above her, warm and weak; the rest of the aisle sinking into navy dark; amber glow far behind.",
   mood="Small, alone, overwhelmed; the archive towering around her.",
   comp="Lena small in the lower centre-left, shelving towering on both sides; lots of darkness above.",
   objects="The photo in her hands; the faint amber glow of the deck at the end of the aisle.",
   cont="Same archive, same Lena, same machine glow.",
   extra="other people, bright lights",
   body=f"Wide low shot down a narrow aisle in {ARCHIVE}. {LENA}, sits on the concrete floor with her back against the metal shelving and her knees up, holding a small faded photograph in both hands and looking down at it. A single weak caged bulb above her casts a small warm pool of light; the rest of the aisle sinks into deep navy darkness, and at the far end the analogue meters of an old reel-to-reel deck glow faintly amber. The shelves tower on both sides. She is small in the lower centre-left of the frame. Lonely, overwhelmed, very quiet."),
  music="Tension 6. Strings swell slowly under ORCA's lines; drop to nothing before 'For you.'",
  sfx="Her coat on the concrete as she sits; ORCA's lines from the distant terminal speaker; a low sub swell after 'For you.'",
  silence="1.5 s of silence before 'For you.'; 0.8 s after it.", transition="Cut to the third reel."),
 dict(id="s11", title="The third reel", lines=[
   ("N", "There are three reels in the bag. Two have dates on them, written with her mother's crossed sevens. The third "
         "has no date. Just one word, written carefully in the centre of the label. Lena. Her name. ORCA says the tape "
         "was recorded forty years ago. Two years before Lena was born. Before anyone could have known what she would "
         "be called. Lena turns the reel over in her hands. The tape is wound tight and clean, as if no one has ever played "
         "it. As if it has been waiting.")],
  visual="Close-up of Lena's hands holding the third tape reel; a handwritten word on its label (unreadable).",
  image=dict(file="p4_s11.png", shot="Close-up of hands holding a reel, shallow focus.",
   lena="Only her hands, trembling slightly, holding the reel up toward the light.",
   env="The archive table with the other two reels and the opened plastic bag.",
   light="Torchlight and the amber deck glow; navy darkness.",
   mood="Dread: something addressed to her from before she existed.",
   comp="The reel centred, the label facing camera but its single handwritten word blurred and unreadable; two other reels soft below.",
   objects="Three reels: two with dated labels (unreadable), the third with a single handwritten word (unreadable); an opened plastic bag.",
   cont="Same table and torch as image 4; same coat sleeves.",
   extra="readable words or dates on the labels",
   body=f"Close-up of a woman's hands in the sleeves of a heavy dark charcoal wool coat, holding up an old reel of brown magnetic tape in a small metal reel. Its paper label carries a single handwritten word in the centre, faint and blurred, completely unreadable. Below, on a scratched metal archive table, lie two more tape reels with faded handwritten labels (also unreadable) and an opened plastic bag. Warm torchlight and a faint amber glow from an old tape machine; deep navy darkness. Very shallow depth of field. Quiet, cold dread."),
  music="Tension 7. A slow heartbeat pulse enters; dread cluster rising.",
  sfx="Plastic rustle; a high crystalline shimmer on 'Lena.'; heartbeat.",
  silence="1.0 s before 'Lena.' (the word); 0.6 s after 'Her name.'", transition="Cut: the lights dim."),
 dict(id="s12", title="Unstable", lines=[
   ("N", "Above her, the lights in the archive dim, and come back. Then dim again. Deep in the walls, the building "
         "groans, as if something heavy is pulling on it."),
   ("ORCA", "The power is unstable. Something is drawing on the grid."),
   ("LENA", "Is it the light?"),
   ("ORCA", "It's getting closer."),
   ("N", "Through the narrow window near the ceiling, Lena can see a slice of the afternoon sky, and the light in it, "
         "pulsing in time with the flickering bulbs. Part of her knows exactly what to do. She has done it before. "
         "Find the breaker. Cut the power. Make it all stop. Her eyes go to the grey panel by the door.")],
  visual="The archive with flickering caged bulbs; the light pulsing through a narrow high window; Lena looking at the grey breaker panel by the door.",
  image=dict(file="p4_s12.png", shot="Medium-wide shot from behind and to the side of Lena.",
   lena="Standing still, seen from behind-left, head turned toward the grey breaker panel by the door; the third reel in one hand.",
   env=ARCHIVE.capitalize() + "; a narrow horizontal window high on the wall showing a slice of pale sky with a bright pulsing point of light; a grey metal breaker panel beside the door.",
   light="Bulbs half-dimmed and uneven (flicker); a cold white-blue beam from the high window; navy shadows.",
   mood="Rising pressure; the old instinct to shut everything down.",
   comp="The high window upper left, the breaker panel right, Lena between them, slightly left of centre.",
   objects="The grey breaker panel with a big lever (no labels); the narrow window with the light; the reel in her hand.",
   cont="The breaker echoes Part 2 and Part 3 (she cut the power before). Same archive and Lena.",
   extra="labels or signs on the panel, sparks, fire",
   body=f"Medium-wide shot from behind and to the left of {LENA}, standing very still in {ARCHIVE}, holding a small reel of tape in one hand and turning her head toward a grey metal breaker panel with a large lever beside the heavy door (no labels or signs). High on the concrete wall, a narrow horizontal window shows a slice of pale afternoon sky with a bright white-blue point of light pulsing in it, throwing a cold beam across the dusty air. The caged bulbs are half-dimmed and uneven, as if flickering. Navy shadows, cold beam, weak amber bulbs. Rising pressure and temptation."),
  music="Tension 8. The score swells with the flicker, then drains away.",
  sfx="Flickering mains buzz with dropouts; the building groaning (rumble); a distant signal pulse in time with the flicker.",
  silence="0.6 s before 'Her eyes go to the grey panel'; then the music thins out completely.", transition="Cut to the reels."),
 dict(id="s13", title="The last tape", lines=[
   ("N", "But first, she threads the third reel. Her hands are steady now. Strangely steady."),
   ("LENA", "Okay, Mom. I'm listening."),
   ("N", "She presses play. Hiss. "
         "A long hiss. The sound of a room, forty years ago, at night. A chair creaks. Someone breathes in, close to "
         "the microphone, and holds it. Then her mother's voice. Older than on the first tape. Quieter. Afraid, and "
         "trying very hard not to be."),
   ("ELENA", "It's me. Same night, one year later. Three seventeen. I heard it again tonight. Not the pulses. "
             "Something under them."),
   ("N", "A long silence on the tape. The reels keep turning. Above Lena, the lights flicker one more time. Then Elena "
         "speaks again, so softly that Lena has to lean close to hear it."),
   ("ELENA", "Lena, if you're hearing this… don't cut the power.")],
  visual="Lena leaning close to the reel-to-reel machine's speaker as the reels turn, her face lit amber, eyes wide and wet.",
  image=dict(file="p4_s13.png", shot="Close-up, side angle, Lena's face near the machine.",
   lena="Leaning in close to the deck's speaker, her ear almost touching it, eyes wide and wet, breath held; one hand on the cabinet.",
   env="The reel-to-reel deck (reels turning) in the dark archive; flickering bulb behind.",
   light="Warm amber from the VU meters on her face; a faint cold flicker from above; navy darkness.",
   mood="The final revelation: fear, love, disbelief. Utterly still.",
   comp="Her face on the right half, the turning reels and glowing meters on the left; space between them.",
   objects="Turning reels; glowing VU meters (no numbers); her hand on the machine.",
   cont="Same machine as images 5–7; same Lena (her face as in image 7, now frightened).",
   extra="screaming, exaggerated tears, readable markings",
   body=f"Close-up side shot in a dark basement archive: {LENA}, leans in close to an old 1970s reel-to-reel tape deck, her ear almost touching its small speaker grille, eyes wide and wet, breath held, one hand resting on the wooden cabinet. On the left of the frame the deck's two metal reels are turning with brown tape and its analogue VU meters glow warm amber with needles mid-swing (no numbers or markings). The amber light paints her face; a faint cold flicker from a caged bulb above. Deep navy darkness. Utterly still, restrained, unsettling: fear, love and disbelief."),
  music="Tension 9. Almost nothing: a sub drone and tape hiss; everything drops away before the final line.",
  sfx="Tape-start clunk; long tape hiss; a chair creak and a breath on the tape; the lights' buzz once more; after the last line only the reels turning.",
  silence="2.0 s of tape hiss only (music out) after 'Something under them.'; 1.5 s before the final line; 3 s of silence after it, then the ending card.",
  transition="Fade to black; the TO BE CONTINUED card."),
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
         "**Voices:** Narrator (the Part 2–3 narrator) · **Lena** (her established voice, af_heart) · **ORCA** (bm_lewis, "
         "subtle machine texture) · **Elena (tape)**, new: warm, mature, tired, composed (bf_emma) with a light 40-year-old "
         "reel-to-reel texture (soft highs, faint hiss, very subtle wow and flutter) · Lena (transmission) for the recap line.", "",
         "## Cold open", ""] + [f"**{LABEL[s]}:** {t}" for s, t in COLD] + ["", "*CS Vault intro (approved, with the channel line).*", ""]
    bd = ["# Part 4 scene breakdown", "", "| # | Scene | Speakers | Image | Music | Sound | Silence | Transition |",
          "|---|---|---|---|---|---|---|---|"]
    for i, sc in enumerate(S, 1):
        o += [f"## Scene {i} ({sc['id']}) · {sc['title']}", ""]
        o += [f"**{LABEL[s]}:** {t}" for s, t in sc["lines"]] + [""]
        o += [f"*Visual:* {sc['visual']}  ", f"*Music:* {sc['music']}  ", f"*Sound:* {sc['sfx']}  ",
              f"*Silence:* {sc['silence']}  ", f"*Transition:* {sc['transition']}", ""]
        spk = ", ".join(sorted({LABEL[s] for s, _ in sc["lines"]}))
        img = sc["image"]["file"] if sc["image"] else f"reuse: {sc['reuse']}"
        bd.append(f"| {i} | {sc['id']} {sc['title']} | {spk} | {img} | {sc['music']} | {sc['sfx']} | {sc['silence']} | {sc['transition']} |")
    o += ["## Ending", ""] + [f"**{LABEL[s]}:** {t}" for s, t in OUTRO] + ["", "*Card: TO BE CONTINUED · PART 5 · ELEVEN HOURS.*", ""]
    (here / "the-quiet-frequency-part-4.SCRIPT.md").write_text("\n".join(o), encoding="utf-8")
    (here / "the-quiet-frequency-part-4.SCENES.md").write_text("\n".join(bd), encoding="utf-8")

    imgs = [sc for sc in S if sc["image"]]
    m = [f"# {TITLE} · image prompt package ({len(imgs)} images)", "",
         "**Save to:** `projects/the-quiet-frequency-part-4/images/`, with exactly these filenames (`.png`, `.jpg` or "
         "`.webp`). Then run one command for the final video:", "", "```bash",
         "python examples/studio/the-quiet-frequency-part-4.build.py --render", "```", "",
         "Scene s01 (the recap) reuses the Part 3 final image. Image 1 (`p4_s02`) is also used for the cold open.", "",
         "## Keeping Lena (and Elena) consistent in ChatGPT", "",
         "1. One chat for all images, generated **in order**.",
         "2. First upload two Lena references: `projects/the-quiet-frequency-part-3/images/p3_s07.webp` (close-up) and "
         "`p3_s10.webp` (full figure). Say: *\"This is Lena. Keep her exactly the same in every image: same face, age, "
         "olive skin, dark curly hair in a messy bun, the same dark charcoal wool coat. Photorealistic, 16:9 landscape, "
         "1920×1080, no text.\"*",
         "3. **The reel-to-reel machine** (images 4, 5, 6, 11, 12) must stay the same machine. After image 4, say "
         "*\"same machine as before\"*.",
         "4. **Image 8 (the photo of young Elena):** say *\"she must look like a younger version of Lena: same face\"*. "
         "This is the episode's key image.",
         "5. Square or portrait result → *\"Make it 16:9 landscape, 1920×1080, same image.\"* Any text → *\"Same image, no "
         "text, letters or numbers anywhere.\"*", "",
         f"**Lena:** {LENA}.", "", f"**Young Elena (photo only):** {YOUNG_ELENA}.", "", f"**The dish:** {DISH}.", "",
         f"**The archive:** {ARCHIVE}.", "", f"**Style:** {STYLE}", "", f"**Always excluded:** {NEG}", "", "---", ""]
    for n, sc in enumerate(imgs, 1):
        im = sc["image"]
        m += [f"## Image {n} of {len(imgs)} · `{im['file']}` · scene {sc['id']} · {sc['title']}", "",
              f"**Scene:** {sc['visual']}", "", "| | |", "|---|---|",
              f"| **Lena: appearance and position** | {im['lena']} |", f"| **Environment / background** | {im['env']} |",
              f"| **Camera angle and shot type** | {im['shot']} |", f"| **Lighting and palette** | {im['light']} |",
              f"| **Mood and atmosphere** | {im['mood']} |", f"| **Composition and framing** | {im['comp']} |",
              f"| **Must be visible** | {im['objects']} |", f"| **Continuity** | {im['cont']} |",
              f"| **Do NOT include** | text, letters, numbers, logos, watermarks, extra people, cartoon look, distorted hands; also: {im['extra']} |",
              "", "**Prompt (copy and paste):**", "", "```", prompt(sc), "```", "", "---", ""]
    m += ["## Checklist", "", "| # | Filename | Scene | Shot |", "|---|---|---|---|"]
    m += [f"| {n} | `{sc['image']['file']}` | {sc['id']} {sc['title']} | {sc['image']['shot']} |" for n, sc in enumerate(imgs, 1)]
    (here / "the-quiet-frequency-part-4.IMAGES.md").write_text("\n".join(m) + "\n", encoding="utf-8")
    proj = root / "projects" / "the-quiet-frequency-part-4"
    proj.mkdir(parents=True, exist_ok=True)
    for f in ("SCRIPT", "SCENES", "IMAGES"):
        (proj / f"{f}.md").write_text((here / f"the-quiet-frequency-part-4.{f}.md").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"story words {w_story} | est. total {total / 60:.1f} min | images {len(imgs)} | prompt words "
          f"{min(words(prompt(s)) for s in imgs)}–{max(words(prompt(s)) for s in imgs)}")
    for sc in S:
        print(f"  {sc['id']} {sum(words(t) for _, t in sc['lines']):4d} w  {sc['title']}")
