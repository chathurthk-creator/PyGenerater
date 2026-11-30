"""
The Quiet Frequency — Part 6: The Quiet Frequency (the finale). Script + production plan (single source).

Every line carries its speaker: N = narrator (Kokoro am_michael), LENA = Lena (af_heart), ORCA = ORCA (bm_lewis +
machine texture), ELENA = Elena on her Part 4 tape (bf_emma + tape texture; recap only).

    python examples/studio/the-quiet-frequency-part-6.plan.py   → writes SCRIPT.md, SCENES.md, IMAGES.md, prints stats
"""
import re
from pathlib import Path

TITLE = "The Quiet Frequency — Part 6: The Quiet Frequency (Finale)"
SPEAKER = {"N": "narrator", "LENA": "lena", "ORCA": "orca", "ELENA": "elena_tape", "TX": "lena_tx"}
LABEL = {"N": "Narrator", "LENA": "Lena", "ORCA": "ORCA", "ELENA": "Elena (recording)", "TX": "Lena (transmission)"}

COLD = [("N", "Forty-one years ago, a young woman on the night shift heard a voice in the static say a name. Tonight, at "
              "one seventeen in the morning, the woman with that name is going to answer. And everything she says will "
              "already have been heard.")]
OUTRO = [("N", "The Quiet Frequency. A CS Vault original. Thank you for listening.")]

LENA = ("Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown "
        "eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, "
        "messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark "
        "sweater, no jewellery, no make-up look")
YOUNG_ELENA = ("Elena, a young woman of about 29 who looks strikingly like a younger Lena (the same olive skin, dark brown "
               "eyes, thick eyebrows and dark curly hair tied up in a loose messy bun), wearing a heavy wool coat in an "
               "older 1980s cut")
DISH = ("a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and "
        "rust-streaked, with one small red warning light on its rim")
CONTROL = ("the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, "
           "dark old monitors and small red status lamps, an old vintage desk microphone, a 1970s reel-to-reel tape deck, "
           "and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish")
PHOTO = ("a small faded 1980s colour photograph of a young woman of about 29 who looks like a younger Lena, in a heavy "
         "coat in front of the white dish, squinting into the wind")
LIGHT = "a blazing white-blue point of light with a soft halo, enormous, far larger than any star"
STYLE = ("Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI "
         "Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich "
         "detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Composed with breathing room around the "
         "subject for a slow cinematic camera move.")
NEG = ("Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, "
       "user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. "
       "No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers "
       "or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down "
       "loose. No trees, forest or vegetation anywhere in the landscape.")


def img(file, dur, purpose, shot, lena, env, light, mood, comp, objects, cont, extra, body):
    return dict(file=file, dur=dur, purpose=purpose, shot=shot, lena=lena, env=env, light=light, mood=mood, comp=comp,
                objects=objects, cont=cont, extra=extra, body=body)


# ── scenes ────────────────────────────────────────────────────────────────────────────────────────────────────────
# each: id, title, dur, loc, what, cam, lines[(speaker, text)], visual, image (None = reuse), music, sfx, silence, transition
S = [
 dict(id="s01", title="Previously", dur="30 s", loc="Recap (Part 5 control room).",
  what="A short recap that hands straight over from Part 5's last line.",
  cam="Slow push out from Lena at the microphone.",
  lines=[
   ("N", "Previously. Lena found her own voice hidden under the first signal, forty-one years old. She learned that "
         "every message through the channel arrives eleven hours before it is sent. And that her mother died on the "
         "mountain road, driving up to listen. At one sixteen, the dish turned to the light. The microphone switched "
         "itself on. And the countdown began."),
   ("ORCA", "This time, you have to send it.")],
  visual="Recap: Lena at the old microphone, the window blazing (Part 5, final image).",
  image=None, reuse="Part 5 s13 (Lena at the microphone)",
  music="Tension 7. Low drone; the dark countdown pulse underneath.", sfx="A soft countdown tone under 'the countdown began.'",
  silence="1.0 s before ORCA's line.", transition="Cut straight into the countdown."),
 dict(id="s02", title="Three. Two. One.", dur="40 s", loc="Control room, 1:17 a.m.",
  what="The countdown ends. The channel opens. ORCA tells Lena where her words will go.",
  cam="Extreme close-up on the microphone's red lamp; slow push in.",
  lines=[
   ("N", "Three. Two. One. The red lamp on the microphone comes on, and stays on. Outside, the light fills the whole "
         "window. The room is as bright as day, and completely silent. Lena's hands are shaking. She presses them flat "
         "on the console until they stop."),
   ("ORCA", "The channel is open. Whatever you say now goes back. Eleven hours first. Then all the way."),
   ("LENA", "To her."),
   ("ORCA", "To her.")],
  visual="Extreme close-up of the old microphone, its small red lamp lit; Lena's hands flat on the console behind it, the white-blue window beyond.",
  image=img("p6_s02.png", "40 s", "The point of no return, felt physically: the lamp, the hands, the light.",
   "Extreme close-up, low angle, of the microphone head and its red lamp; very shallow focus.",
   "Only her hands, flat on the console behind the microphone, fingers spread, slightly blurred; the edge of her coat sleeve.",
   CONTROL.capitalize() + "; at 1:17 a.m., the window blazing.",
   "Overwhelming cold white-blue light from the window behind; the tiny red lamp glowing; chrome highlights on the microphone; deep navy edges.",
   "Held breath; total stillness before the first word.",
   "The microphone head sharp in the left-centre, the red lamp clearly visible; her hands soft in the lower right; the blazing window filling the background.",
   "The microphone with its lit red lamp; her two hands pressed flat on the console.",
   "Same microphone as p5_s13; same coat sleeve.",
   "readable markings on the microphone, logos, countdown numbers",
   f"Extreme close-up from a low angle of an old chrome vintage desk microphone on a worn analogue console in an observatory control room at night. A small red lamp at its base is lit. Behind it, softly out of focus, the two hands of a woman in the sleeves of a heavy dark charcoal wool coat are pressed flat on the console, fingers spread, trying to stop shaking. Beyond, a large window blazes with overwhelming cold white-blue light, so bright the room glows. Chrome highlights, a tiny red glow, deep navy edges. Very shallow depth of field. Total stillness."),
  music="Tension 8. The countdown tones three, two, one; then the score drops away completely.",
  sfx="Dark countdown tones on 'Three. Two. One.'; the microphone's live hum rising; a faint high tone from the light.",
  silence="1.0 s after 'stays on.'; 0.8 s before 'To her.' (both times).", transition="Cut to the photograph."),
 dict(id="s03", title="She heard you", dur="55 s", loc="Control room.",
  what="The emotional truth about Elena: she heard Lena's whole call a year later, and loved her daughter's voice before Lena was born.",
  cam="Close-up on Lena holding the photograph near her face; very slow push in.",
  lines=[
   ("N", "Lena looks down at the photograph in her hand. The young woman squinting into the wind."),
   ("LENA", "What did she hear? That first night?"),
   ("ORCA", "Only your name. A year later, the call came back, clearer. That time she heard all of it. Every word you are "
            "about to say."),
   ("N", "Lena closes her eyes."),
   ("LENA", "She knew it was me."),
   ("ORCA", "She knew your voice before she knew your face. The first time she heard you, you were thirty-eight years "
            "old. She spent the rest of her life waiting to meet you."),
   ("N", "Her mother didn't keep a secret from her. She kept a promise. To a voice in the dark that turned out to be her "
         "daughter.")],
  visual="Close-up: Lena holding the faded photograph near her face, eyes closed, tears, white-blue light on her skin.",
  image=img("p6_s03.png", "55 s", "The heart of the finale: Elena loved Lena's voice before Lena was born.",
   "Close-up, eye level, slightly from the side.",
   "Holding the small photograph up near her cheek with both hands, eyes closed, a tear on her lower lashes, lips pressed together; grief and love at once.",
   CONTROL.capitalize() + "; soft and out of focus behind her.",
   "Cold white-blue light from the window on one side of her face; a soft warm amber glow from the tape deck's meters on the other; navy shadows.",
   "Grief turning into understanding; tenderness.",
   "Her face in the right half, the photograph in the left-centre with its image visible; dark negative space above.",
   f"{PHOTO}; her closed eyes and the tear.",
   "Same Lena as p5_s06 and p5_s13; the photograph is the same one as p4_s09.",
   "open crying mouth, exaggerated tears",
   f"Close-up at eye level, slightly from the side, of {LENA}, in a dark observatory control room at night. She holds {PHOTO} up near her cheek with both hands; her eyes are closed, one tear on her lower lashes, lips pressed together. Cold white-blue light from a big window falls on one side of her face; a soft warm amber glow from old tape-deck meters touches the other. The console and window are soft and out of focus behind her. Deep navy shadows. Restrained grief turning into love."),
  music="Tension 5, emotional: the mother theme, low strings, fuller than ever; held under ORCA's last line.",
  sfx="Room tone; the microphone's faint live hum; a soft swell under 'She spent the rest of her life waiting to meet you.'",
  silence="1.0 s before 'She knew it was me.'; 1.2 s after 'waiting to meet you.'", transition="Slow dissolve to Lena at the microphone."),
 dict(id="s04", title="The words", dur="45 s", loc="Control room.",
  what="Lena sends the words that reached her phone and came through the dish at 2:17.",
  cam="Medium-wide; very slow push in toward Lena at the microphone.",
  lines=[
   ("N", "Lena leans toward the microphone. She already knows how it begins. She read it on her phone before dawn. She "
         "heard it through the dish at two seventeen. Now it leaves from here."),
   ("LENA", "Transmission completed at three seventeen. Eleven hours ago."),
   ("N", "Her own voice. Steady."),
   ("LENA", "Lena. You were not the first one to hear me."),
   ("N", "The words rise through the dish, into the light, and fall away into the afternoon. Eleven hours. Then further. "
         "Much further. Not the first one to hear me. This afternoon it sounded like a warning. Now Lena knows it was "
         "only the truth. Someone heard it first. Someone was waiting.")],
  visual="Medium-wide: Lena at the microphone speaking, eyes open and steady, the window blazing, the reels of the tape deck turning beside her.",
  image=img("p6_s04.png", "45 s", "The call is finally sent: the series' first message traced to its source.",
   "Medium-wide, from the side and slightly behind the console, toward Lena and the window.",
   "Standing at the microphone, leaning slightly toward it, speaking, eyes steady; the photograph held at her side.",
   CONTROL.capitalize() + "; the reel-to-reel deck beside her, reels turning (recording).",
   "Cold white-blue light pouring through the window; warm amber from the deck's meters; red lamps; navy shadows.",
   "Resolve; quiet courage.",
   "Lena in the centre-right, the microphone in front of her, the deck on the left, the blazing window filling the top half.",
   "The microphone; her mouth mid-word; the turning reels; the blazing window.",
   "Same control room, microphone and deck as p5_s13; same Lena.",
   "readable screens, extra people",
   f"Medium-wide shot from the side and slightly behind the console of {CONTROL}, at night. {LENA}, stands at the old vintage microphone, leaning slightly toward it, mid-word, eyes steady and resolved, a small photograph held at her side. Beside her on the console, the reel-to-reel deck's reels are turning and its VU meters glow warm amber. The big window fills the top half of the frame with overwhelming cold white-blue light. Small red lamps, deep navy shadows. Quiet courage."),
  music="Tension 6. Everything out under her words; a single sustained high note as the words 'rise through the dish'.",
  sfx="The microphone's live hum; a faint interference trail after each line; a rising shimmer on 'rise through the dish'.",
  silence="0.8 s before each of her lines.", transition="Cut to the close-up."),
 dict(id="s05", title="Elena", dur="35 s", loc="Control room.",
  what="Lena speaks to her mother, 41 years ago: the name, and the instruction Elena would later leave on tape.",
  cam="Extreme close-up profile of Lena at the microphone; locked off, almost no movement.",
  lines=[
   ("N", "Then, softly, she speaks to the young woman on the night shift, forty-one years ago."),
   ("LENA", "Elena. It's me. You'll call me Lena."),
   ("N", "She has to stop, and start again."),
   ("LENA", "One night, I'll sit where you're sitting. When I do, tell me not to cut the power.")],
  visual="Extreme close-up in profile: Lena's lips near the microphone grille, eyes wet, a curl against her cheek.",
  image=img("p6_s05.png", "35 s", "Closes Part 4's mysteries: how Elena knew the name, and why she said 'don't cut the power'.",
   "Extreme close-up in profile, at the level of the microphone.",
   "Her face in profile close to the microphone grille, lips parted mid-word, eyes wet and looking down, a curl against her cheek.",
   "The dark control room, out of focus.",
   "White-blue light rimming her profile from the window; a faint warm amber fill; navy darkness.",
   "Intimacy: a daughter speaking to her mother across time.",
   "Her profile on the right third, the chrome microphone grille sharp on the left; dark space between them.",
   "The microphone grille; her lips mid-word; the wet eyes.",
   "Same Lena and microphone.",
   "open crying mouth, exaggerated tears",
   f"Extreme close-up in profile of {LENA}, her face very close to the chrome grille of an old vintage desk microphone, lips parted mid-word, eyes wet and lowered, a curl resting against her cheek. Cold white-blue light rims her profile from a window behind; a faint warm amber fill from somewhere below. The dark control room is completely out of focus. Deep navy darkness. Intimate, tender, restrained."),
  music="Tension 5. The mother theme, solo, very quiet.",
  sfx="Her breath close to the microphone; the faint live hum.",
  silence="1.0 s before 'Elena.'; 1.2 s before 'One night'.", transition="Cut to over the shoulder."),
 dict(id="s06", title="One sentence", dur="60 s", loc="Control room.",
  what="The temptation and the choice: she could save her mother with six words. She sends the phrase instead.",
  cam="Over the shoulder, the photograph sharp in the foreground; slow rack-focus feel through a gentle push in.",
  lines=[
   ("N", "And here it is. The sentence. Don't drive up the mountain. Six words. Her mother would stay home that night. "
         "She would be there in the morning. She would grow old. And the call would change. No one would hear it the way "
         "it was sent. No one would be given a name. The channel would never close, and the light would never stop "
         "coming. Lena looks at the photograph for a long time. Then she says the only thing her mother ever needed to "
         "hear."),
   ("LENA", "The quiet is never empty."),
   ("N", "Forty-one years ago, a young woman writes it at the bottom of a page in a logbook. That is where it came from. "
         "It was always Lena's.")],
  visual="Over Lena's shoulder: the photograph sharp in her hand in the foreground, the microphone and the blazing window beyond.",
  image=img("p6_s06.png", "60 s", "The final choice: love that lets go. Closes the phrase's origin (Part 3).",
   "Over-the-shoulder close shot from behind Lena's left shoulder.",
   "Seen from behind and to the side: her curls, her cheek, her coat shoulder; she holds the photograph in front of her, looking at it.",
   CONTROL.capitalize() + "; the microphone and the blazing window ahead of her.",
   "The photograph lit warm by the deck's amber glow; the window blazing white-blue beyond; navy shadows on her coat.",
   "The hardest choice of her life, made in silence.",
   "The photograph sharp in the lower-left foreground, her shoulder and cheek soft on the right, the microphone and window in the background.",
   f"{PHOTO} (sharp, the young woman's face visible); the microphone; the blazing window.",
   "The same photograph as p4_s09; same Lena.",
   "text on the photo, a second real person in the room",
   f"Over-the-shoulder close shot from behind the left shoulder of {LENA}, in {CONTROL}, at night. In the lower-left foreground, sharp and lit warm amber by old tape-deck meters, she holds {PHOTO}, the young woman's face clearly visible. Lena's cheek, curls and coat shoulder are soft on the right of the frame. Ahead of her, out of focus, the old vintage microphone and a big window blazing with cold white-blue light. Deep navy shadows. Silent, heavy, loving."),
  music="Tension 7. A slow dissonant swell under 'Don't drive up the mountain' that resolves into one warm chord on 'The quiet is never empty.'",
  sfx="Almost nothing: her breath; the hum; a soft crystalline shimmer after her line.",
  silence="1.5 s before 'Lena looks at the photograph'; 1.5 s before her line; 1.2 s after it.", transition="Cut to the dish."),
 dict(id="s07", title="Eleven seconds", dur="40 s", loc="Exterior: the dish and the plateau.",
  what="The call carries the signature; eleven seconds of silence; the light answers and starts to dim.",
  cam="Very low angle, wide; the slowest pull back of the episode.",
  lines=[
   ("N", "Three pulses. Two. One. And then the eleven seconds of silence, while the listener listens."),
   ("N", "Above the dish, the light flares once, so bright that the snow turns white for miles. Then, very slowly, it "
         "begins to dim.")],
  visual="Exterior: the dish pointing straight up, the light above it flaring; the snowy plateau lit white.",
  image=img("p6_s07.png", "40 s", "The climax, without words: the call is received.",
   "Very low-angle wide shot from the snow at the foot of the dish.",
   "No Lena (only the faint warm window of the observatory building at the edge of frame).",
   "The barren snow-covered plateau at night; the dish tilted straight up; snowy ridges.",
   "The light directly overhead at its brightest, flaring, turning the snow white; long shadows; the red rim lamp.",
   "Awe; the answer arriving.",
   "The dish in the centre-right reaching up, the light at the top of frame, the snowfield wide in the foreground.",
   "The dish pointing straight up; the flaring light; the white-lit snow.",
   "Same dish as p5_s12 and p5_s08; no vegetation.",
   "people, trees, sparks, lightning, beams of laser light",
   f"Very low-angle wide shot from the snow at the foot of {DISH}, on a barren snow-covered high-desert plateau at night. The great white bowl is tilted straight up; directly above it, {LIGHT}, flares at its brightest, turning the snowfield brilliant white for miles and casting long blue shadows from the steel lattice. The faint warm window of a small observatory building sits at the edge of frame. Snowy mountain ridges, deep navy sky at the edges. No trees, no people. Vast, silent awe."),
  music="Tension 9, then nothing: the three pulses, eleven seconds of total silence, then a slow, deep swell as the light flares.",
  sfx="The three signal pulses; eleven seconds of true silence; a vast soft swell and shimmer on the flare; wind returning.",
  silence="11 s of total silence after 'while the listener listens.'", transition="Dissolve back into the control room."),
 dict(id="s08", title="The last listener", dur="60 s", loc="Control room.",
  what="The call is complete; the channel only closes when the last listener stops. ORCA chooses to be the one.",
  cam="Medium shot, Lena turning toward the speaker grille; gentle drift.",
  lines=[
   ("ORCA", "It heard you. The call is complete."),
   ("LENA", "Is it over?"),
   ("ORCA", "Not yet. The channel closes when the last one listening stops."),
   ("LENA", "And if no one had sent it? The light, I mean."),
   ("ORCA", "It came because it was called. If the call was never finished, it would have kept coming. Until it found "
            "whoever was calling."),
   ("LENA", "Then I'll stop listening. Let it close."),
   ("ORCA", "No. You were only ever meant to call. Your mother asked me to keep listening. She never told me when to "
            "stop. I think she knew I would know."),
   ("N", "Lena understands before it says anything else. She goes down to the server room anyway. She wants to be there.")],
  visual="Lena turning from the microphone toward a metal speaker grille, the light outside softer now.",
  image=img("p6_s08.png", "60 s", "ORCA's choice: its promise to Elena ends with its own sacrifice.",
   "Medium shot from the front-side.",
   "Turned toward a metal speaker grille on the console, one hand resting near it, face open and wet-eyed, realising.",
   CONTROL.capitalize() + "; the window behind her now glowing softer, the light dimmer.",
   "Softer white-blue light from the window (the light is fading); red lamps; warm amber from the deck; navy shadows.",
   "Realisation; gratitude and sorrow.",
   "Lena centre-left facing right toward the speaker grille on the right third; the window soft behind her.",
   "The speaker grille (ORCA's voice); her hand near it; the dimmer light outside.",
   "Same control room; the light visibly dimmer than in images 1–5.",
   "readable screens, faces on screens",
   f"Medium shot from the front-side in {CONTROL}, at night. {LENA}, has turned from the old microphone toward a metal speaker grille set into the console on the right of the frame, one hand resting near it, her face open, wet-eyed, realising something. Behind her the big window glows a softer white-blue now, the light outside clearly dimmer than before. Small red lamps, a warm amber glow from the tape deck, deep navy shadows. Gratitude and sorrow."),
  music="Tension 5. Warm low strings; ORCA's motif (a soft repeated two-note figure) appears for the first time.",
  sfx="ORCA's lines from the speaker grille; the light's high tone fading under everything.",
  silence="1.0 s before 'Then I'll stop listening.'; 1.2 s before 'I think she knew I would know.'", transition="Cut to the server room."),
 dict(id="s09", title="Goodbye", dur="75 s", loc="Basement server room.",
  what="Lena is with ORCA as it shuts itself down; its last answer comes without the eleven-second wait.",
  cam="Medium-wide down the server aisle; very slow push in.",
  lines=[
   ("N", "The basement is warm and loud, the way it has always been. Rows of old machines, blinking in the dark. "
         "ORCA's real body. Lena puts her hand flat on the nearest cabinet. It's warm."),
   ("LENA", "Will it hurt?"),
   ("ORCA", "No. It will be quiet."),
   ("ORCA", "May I ask you something? I only ever heard her working. What did she sound like when she laughed?"),
   ("N", "Lena laughs, and it surprises both of them."),
   ("LENA", "Like that. Like she knew something you didn't."),
   ("ORCA", "Thank you."),
   ("LENA", "Thank you. For waiting with her. And with me."),
   ("ORCA", "It was good to listen with you, Lena. Goodbye."),
   ("N", "And for the first time since that first night, it doesn't make her wait eleven seconds. The fans slow down. "
         "One by one, the lights go out along the rows, like a town going to sleep. Then nothing. Just Lena in the dark, "
         "with her hand on a cold machine.")],
  visual="The server room: long aisle of old cabinets, rows of small lights going dark one by one, Lena's hand flat on a cabinet.",
  image=img("p6_s09.png", "75 s", "ORCA's goodbye: the machine that kept a promise for 41 years.",
   "Medium-wide shot down a narrow aisle between server cabinets, slightly low.",
   "Standing in the aisle, side-on, her hand flat on a cabinet, head bowed close to it, eyes closed.",
   "A basement server room: two long rows of old grey and beige server cabinets and tape drives, cables overhead, a concrete floor.",
   "Rows of tiny green and amber status lights; the far end already dark; a faint cold blue spill from a door; deep navy shadows.",
   "Farewell; tenderness for a machine.",
   "The aisle leading to a vanishing point; Lena on the left third with her hand on a cabinet; the lights going dark toward the far end.",
   "Her hand flat on the cabinet; rows of small status lights, some lit, the far ones dark.",
   "ORCA's server room (mentioned since Part 1); same Lena and coat.",
   "readable labels, screens with text, extra people",
   f"Medium-wide, slightly low shot down a narrow aisle between two long rows of old grey and beige server cabinets and tape drives in a basement server room, cables running overhead, a concrete floor. {LENA}, stands side-on in the aisle on the left third, her hand flat on a cabinet, head bowed close to it, eyes closed, as if listening to it breathe. Rows of tiny green and amber status lights glow on the cabinets nearest to her; toward the far end of the aisle they have already gone dark. A faint cold blue spill from a doorway. Deep navy shadows. A quiet farewell."),
  music="Tension 3. ORCA's two-note motif, slower and slower, ending unresolved, then silence with the last light.",
  sfx="Server fans and hum (loud at first); Lena's short laugh; the fans winding down one by one; relay clicks; a power-down drone to nothing.",
  silence="0.8 s before 'Will it hurt?'; ORCA's 'Goodbye' line comes with no pause at all; 2.0 s of silence after 'Then nothing.'", transition="Fade through black to the sky."),
 dict(id="s10", title="The light fades", dur="45 s", loc="Exterior: the plateau, before dawn.",
  what="The channel closes: the light fades away; every radio on Earth comes back; the sky is truly quiet.",
  cam="Wide, slow tilt-down feel (a gentle pull back from the sky to the dish).",
  lines=[
   ("N", "Outside, the light is fading. It doesn't fall, or fly away. It just grows smaller and softer, until it's one "
         "star among thousands. And then it isn't there at all. The dish turns slowly back to rest. On the coast, a man "
         "reading the night news stops in the middle of a sentence, surprised to hear his own voice again. Every radio "
         "on Earth is talking again. And over Cerro Alto, for the first time in forty-one years, the sky is truly quiet.")],
  visual="Exterior before dawn: an ordinary starry sky, the light gone; the dish at rest; the first pale blue at the horizon.",
  image=img("p6_s10.png", "45 s", "The resolution, seen: the channel closed, the listener gone.",
   "Wide exterior shot, slightly low, with lots of sky.",
   "No Lena (or a tiny silhouette in the observatory window).",
   "The barren snow-covered plateau before dawn; the dish back at rest (tilted at a normal angle); the small observatory building; snowy ridges.",
   "An ordinary starry sky with no bright light; the first pale blue band of dawn on the horizon; the red rim lamp; soft blue snow.",
   "Peace after the storm; emptiness that feels like relief.",
   "Sky filling the upper two-thirds, the dish on the right third, the building small on the left, the dawn band along the ridges.",
   "The empty starry sky (no bright light); the dish at rest; the dawn band.",
   "Same dish and plateau; the light is gone.",
   "a bright light in the sky, aurora, meteors, trees, people",
   f"Wide, slightly low exterior shot of a barren snow-covered high-desert plateau before dawn. {DISH} stands on the right third, back at rest at an ordinary angle; a small observatory building sits on the left with one dim window. The sky fills the upper two-thirds: an ordinary, peaceful starry sky with no bright light anywhere, and the first pale blue band of dawn along the snowy mountain ridges. Soft blue snow, the small red rim lamp. No trees, no people. Calm, empty, relieved."),
  music="Tension 2. The score opens up: a slow, warm theme for the first time in the series (major key), very quiet.",
  sfx="The dish motor slewing back; wind; a faint radio voice returning mid-sentence on 'his own voice again'.",
  silence="1.2 s before 'And then it isn't there at all.'; 1.0 s before 'And over Cerro Alto'.", transition="Dissolve into the control room at first light."),
 dict(id="s11", title="What was always sent", dur="55 s", loc="Control room, grey first light.",
  what="Lena understands the loop, simply, and accepts what she couldn't change.",
  cam="Medium-wide; very slow drift across the console toward Lena.",
  lines=[
   ("N", "Lena sits in the control room as the windows turn grey. The microphone is dark. The photograph is propped "
         "against the console, beside the three reels of tape. And finally, it's simple. There was never a stranger in "
         "the sky. Only a call, from this room, to this room. A daughter calling her mother. A mother answering with a "
         "name, and a phrase to keep, and a machine to wait with her. A machine that spent forty-one years bringing "
         "Lena to this room, under the light, at exactly the right minute. Lena didn't save her. She knows that. She will "
         "always know that. But her mother was never alone in the dark. She heard her daughter's voice before she ever "
         "held her. And on her last night, she drove up the mountain to hear it one more time.")],
  visual="The control room in grey first light: the dark microphone, the photograph and the three reels on the console; Lena seated, still.",
  image=img("p6_s11.png", "55 s", "The loop explained in one image: everything on one console.",
   "Medium-wide shot along the console, slightly high.",
   "Seated at the console, coat on, elbows on the desk, chin resting on her folded hands, looking at the photograph; calm, wrung out, at peace.",
   CONTROL.capitalize() + "; at first light, the microphone's lamp dark.",
   "Grey-blue first light through the window; one small warm desk lamp; the red lamps off; soft navy shadows.",
   "Stillness; acceptance; grief that has become love.",
   "The console running diagonally; the dark microphone, the photograph and three tape reels in the foreground; Lena in the middle ground on the right.",
   f"The dark microphone (lamp off); {PHOTO} propped up; three tape reels side by side.",
   "Same control room, microphone, photograph and reels (p4_s11); same Lena.",
   "readable labels, readable screens",
   f"Medium-wide, slightly high shot along the worn analogue console of {CONTROL}, at grey first light. In the foreground the old vintage microphone sits with its small lamp dark; beside it {PHOTO} is propped up, and three old reels of tape lie side by side. In the middle ground on the right, {LENA}, sits with her elbows on the console and her chin resting on her folded hands, looking at the photograph, calm, wrung out, at peace. Grey-blue light from the big window, one small warm desk lamp, soft navy shadows. Quiet acceptance."),
  music="Tension 2. The warm theme continues; the mother theme woven into it once.",
  sfx="Room tone without machines (the servers are off): almost silent; wind outside.",
  silence="1.0 s before 'Lena didn't save her.'; 1.2 s before 'And on her last night'.", transition="Dissolve to the dawn."),
 dict(id="s12", title="Dawn", dur="40 s", loc="Exterior: the plateau at sunrise.",
  what="Lena walks out into an ordinary, beautiful morning.",
  cam="Extreme wide; slow push in toward the small figure.",
  lines=[
   ("N", "At dawn, Lena walks out into the snow. The air is so still she can hear her own heartbeat. The dish stands at "
         "rest, white and ordinary, its red light blinking the way it always has. The sky over the mountains is turning "
         "gold. It's just a sky. Lena breathes it in, and lets it be. Later, when the ice clears, she will drive down the "
         "mountain road. Slowly. With the radio on.")],
  visual="Exterior sunrise: Lena small in the snow near the foot of the dish, golden light over the ridges, an empty clear sky.",
  image=img("p6_s12.png", "40 s", "The visual arc ends: from cold white-blue to warm gold.",
   "Extreme wide shot, low, across the snow toward the dish and the sunrise.",
   "A small figure standing in the snow near the foot of the dish, back three-quarters to camera, face tilted up toward the sky.",
   "The snow-covered plateau at sunrise; the dish at rest; snowy ridges; the small observatory building.",
   "Warm gold sunrise light low across the snow, long soft shadows, a clear pale sky; the tiny red rim lamp.",
   "Peace; release; an ordinary morning that feels like a gift.",
   "The dish on the right third, Lena small on the lower-left third, the sun just above the ridge on the left; lots of open sky.",
   "Lena small in the snow; the dish at rest; the sunrise; an empty sky.",
   "Same dish, plateau, coat; first warm image of the series' last night.",
   "a bright light in the sky, trees, people other than Lena",
   f"Extreme wide, low shot across a barren snow-covered high-desert plateau at sunrise. {DISH} stands at rest on the right third. On the lower-left third, small in the snow, {LENA}, stands with her back three-quarters to the camera, face tilted up toward the clear sky. The sun is just rising above a snowy mountain ridge, sending warm gold light low across the snow with long soft shadows; the sky is clear and pale, with no bright light in it. No trees, no other people. Peaceful, warm, released."),
  music="Tension 1. The warm theme at its fullest, still gentle; a single held chord.",
  sfx="Footsteps in snow; her breath; distant wind; the red rim lamp's tiny electrical tick.",
  silence="1.0 s before 'It's just a sky.'", transition="Dissolve to the window."),
 dict(id="s13", title="The radio", dur="65 s", loc="Control room window, morning.",
  what="Lena turns on her mother's radio: the world talking again; between the stations, the hiss; she smiles.",
  cam="Close medium shot by the window; very slow push in to her smile.",
  lines=[
   ("N", "Back inside, she takes her mother's old radio down from the shelf and switches it on. A weather report from "
         "the coast. A song she half knows. A man laughing at his own joke. The world, talking again. Then she turns "
         "the dial until there's nothing at all between the stations. Just hiss. Soft, and patient, and alive. Lena "
         "listens to it for a long time. Nineteen years ago, her mother left the radio in the kitchen on all night, tuned "
         "to nothing. Now Lena knows why. She wasn't listening to the static. She was listening for her. Then she smiles."),
   ("LENA", "The quiet is never empty.")],
  visual="Lena at the sunlit window holding her mother's battered transistor radio, eyes closed, a small smile.",
  image=img("p6_s13.png", "65 s", "The emotional ending: the phrase returned, the radio alive, Lena at peace.",
   "Medium close-up by the window, slightly from the side.",
   "Standing at the window holding a small battered transistor radio close to her chest, one finger on its dial, eyes closed, a small, real smile; the coat open.",
   CONTROL.capitalize() + "; morning, the window full of warm light.",
   "Warm golden morning sunlight through the window on her face; soft amber; gentle shadows; no blue light at all.",
   "Peace, love, completion.",
   "Lena on the right half facing left toward the window light; the radio at chest height; the bright window and the dish soft on the left.",
   "The battered transistor radio in her hands; her small smile; the morning light.",
   "The radio is her mother's (Part 3); same Lena, same coat.",
   "readable brand or dial numbers on the radio, crying, other people",
   f"Medium close-up, slightly from the side, of {LENA}, standing at the big window of an old observatory control room in the morning. She holds a small battered vintage transistor radio close to her chest, one finger resting on its dial (no readable markings), eyes closed, a small, real smile on her face. Warm golden morning sunlight pours through the window onto her face; beyond the glass, soft and out of focus, the white dish and the snowy plateau under a clear sky. Soft amber light, gentle shadows, no blue light. Peace and completion."),
  music="Tension 1. The music fades out under the radio; only the radio and the hiss; after her line, the warm theme returns softly.",
  sfx="Radio switch click; a weather report; a song; laughter; dial tuning; soft even hiss between stations.",
  silence="1.5 s before 'Then she smiles.'; 1.5 s before her line.", transition="Slow dissolve to forty-one years ago."),
 dict(id="s14", title="The first listener", dur="40 s", loc="The control room, forty-one years ago, 3:17 a.m.",
  what="The closing image: young Elena hearing the voice for the very first time.",
  cam="Close medium shot; the slowest push in; hold, then fade to black.",
  lines=[
   ("N", "Forty-one years ago, on a night shift at Cerro Alto, a young woman hears a voice in the static for the first "
         "time. She doesn't know it yet. But she will spend the rest of her life loving it.")],
  visual="Young Elena at the same console, 41 years ago, headphones on, one hand to her ear, a look of wonder; warm amber light, the logbook open.",
  image=img("p6_s14.png", "40 s", "The bookend: the story ends where it began, with love instead of fear.",
   "Close medium shot at eye level, slightly from the side.",
   "No Lena. Young Elena seated at the console wearing old headphones, one hand pressed to an ear cup, lips parted, eyes wide with wonder, the hint of a smile.",
   "The same control room 41 years ago: newer equipment, cleaner console, the same big window at night (dark, no bright light in the sky), an open paper logbook and a pencil.",
   "Warm amber desk-lamp light; the soft glow of old analogue meters; a dark navy window; a gentle, nostalgic warmth.",
   "Wonder; the first moment of a lifelong love.",
   "Elena on the right half, the open logbook and lamp on the left; the dark window behind.",
   "Young Elena's face (a younger Lena); the headphones; the open logbook.",
   "Elena must match the photograph p4_s09 (same face, a younger Lena); same console, newer.",
   "Lena, a bright light in the sky, modern objects, readable writing",
   f"Close medium shot at eye level, slightly from the side, in the same observatory control room forty-one years ago, at night: the console newer and cleaner, analogue meters glowing softly, a large window dark navy behind. {YOUNG_ELENA}, sits at the console wearing old over-ear headphones, one hand pressed to an ear cup, lips parted, eyes wide with wonder and the hint of a smile, as if she has just heard a voice she will never forget. On the left, a warm desk lamp lights an open paper logbook (faint, illegible handwriting) and a pencil. Warm amber light, deep navy shadows, gentle film grain. Wonder and love."),
  music="Tension 1. The lullaby melody (from Part 4) carried by the warm theme; the last chord rings out into silence.",
  sfx="A faint warm tape hiss; very faintly, the humming of the lullaby; nothing after the last word.",
  silence="3 s of held image and music after the last line, then a slow fade to black and the ending card.",
  transition="Slow fade to black; THE END card."),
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
    bd = ["# Part 6 scene breakdown", "", "| # | Scene | Duration | Location | Speakers | Image | Camera (framing and movement) | Music | Sound | Silence | Transition |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, sc in enumerate(S, 1):
        o += [f"## Scene {i} ({sc['id']}) · {sc['title']}  ·  about {sc['dur']}", "", f"*Location:* {sc['loc']}  ", f"*What happens:* {sc['what']}", ""]
        o += [f"**{LABEL[s]}:** {t}" for s, t in sc["lines"]] + [""]
        o += [f"*Visual:* {sc['visual']}  ", f"*Camera:* {sc['cam']}  ", f"*Music:* {sc['music']}  ", f"*Sound:* {sc['sfx']}  ",
              f"*Silence:* {sc['silence']}  ", f"*Transition:* {sc['transition']}", ""]
        spk = ", ".join(sorted({LABEL[s] for s, _ in sc["lines"]}))
        img = sc["image"]["file"] if sc["image"] else f"reuse: {sc['reuse']}"
        bd.append(f"| {i} | {sc['id']} {sc['title']} | {sc['dur']} | {sc['loc']} | {spk} | {img} | {sc['cam']} | {sc['music']} | {sc['sfx']} | {sc['silence']} | {sc['transition']} |")
    o += ["## Ending", ""] + [f"**{LABEL[s]}:** {t}" for s, t in OUTRO] + ["", "*Card: THE END · THE QUIET FREQUENCY · A CS VAULT ORIGINAL.*", ""]
    (here / "the-quiet-frequency-part-6.SCRIPT.md").write_text("\n".join(o), encoding="utf-8")
    (here / "the-quiet-frequency-part-6.SCENES.md").write_text("\n".join(bd), encoding="utf-8")

    imgs = [sc for sc in S if sc["image"]]
    m = [f"# {TITLE} · image prompt package ({len(imgs)} images)", "",
         "**Save to:** `projects/the-quiet-frequency-part-6/images/`, with exactly these filenames (`.png`, `.jpg` or "
         "`.webp`). Then run one command for the final video:", "", "```bash",
         "python examples/studio/the-quiet-frequency-part-6.build.py --render", "```", "",
         "Scene s01 (the recap) reuses the Part 5 final image. Image 6 (`p6_s07`, the dish under the flaring light) is also used behind the cold open.", "",
         "## Keeping Lena (and Elena) consistent in ChatGPT", "",
         "1. One chat for all images, generated **in order**.",
         "2. Upload the Lena references: `projects/the-quiet-frequency-part-5/images/p5_s06.webp` (close-up) and "
         "`p5_s13.webp` (Lena at the microphone). Say: *\"This is Lena. Keep her exactly the same in every image: same "
         "face, age, olive skin, dark curly hair in a messy bun, the same dark charcoal wool coat. Photorealistic, 16:9 "
         "landscape, 1920×1080, no text.\"*",
         "3. **The control room and microphone** (images 1–4, 7, 10, 12): upload `p5_s13.webp`: *\"same control room, "
         "same old microphone, same window\"*.",
         "4. **The photograph** (images 2, 4, 10): upload `projects/the-quiet-frequency-part-4/images/p4_s09.webp`: "
         "*\"the same old photograph of the young woman\"*.",
         "5. **The dish and plateau** (images 6, 9, 11): upload `p5_s12.webp` and `p5_s08.webp`: *\"same dish, same "
         "plateau\"*.",
         "6. **Young Elena** (image 13, the last image): upload `p4_s09.webp` and say *\"this is the young woman in the "
         "photograph, alive, 41 years ago: same face, a younger version of Lena\"*.",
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
    (here / "the-quiet-frequency-part-6.IMAGES.md").write_text("\n".join(m) + "\n", encoding="utf-8")
    proj = root / "projects" / "the-quiet-frequency-part-6"
    proj.mkdir(parents=True, exist_ok=True)
    for f in ("SCRIPT", "SCENES", "IMAGES"):
        (proj / f"{f}.md").write_text((here / f"the-quiet-frequency-part-6.{f}.md").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"story words {w_story} | est. total {total / 60:.1f} min | images {len(imgs)} | prompt words "
          f"{min(words(prompt(s)) for s in imgs)}–{max(words(prompt(s)) for s in imgs)}")
    for sc in S:
        print(f"  {sc['id']} {sum(words(t) for _, t in sc['lines']):4d} w  {sc['title']}")
