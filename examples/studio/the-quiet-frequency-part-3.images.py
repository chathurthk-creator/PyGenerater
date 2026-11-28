"""
Writes the Part 3 image prompt package (IMAGES.md) for ChatGPT image generation.
    python examples/studio/the-quiet-frequency-part-3.images.py
Output: projects/the-quiet-frequency-part-3/IMAGES.md (+ a copy in examples/studio/).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "projects" / "the-quiet-frequency-part-3" / "IMAGES.md"

LENA = ("Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown "
        "eyes, thick dark eyebrows and faint tired lines under her eyes, dark curly shoulder-length hair tied in a loose, "
        "messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat with a wide collar "
        "over a dark sweater, no jewellery, no make-up look")
LENA_SHORT = ("Lena (late thirties, dark curly hair in a loose messy bun, heavy dark charcoal wool coat; the same woman as "
              "in the Part 2 reference images)")
DISH = ("a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and "
        "rust-streaked, with one small red warning light on its rim")
STYLE = ("Photorealistic cinematic film still from a high-budget psychological sci-fi mystery horror film, shot on an "
         "ARRI Alexa with 35mm anamorphic lenses, natural lens character, shallow depth of field, subtle film grain, "
         "rich realistic detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080.")
NEG = ("Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, "
       "user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. "
       "No glamour lighting or make-up. No distorted hands, extra fingers or warped faces. Lena's hair is never "
       "straight, short or worn down loose.")
NEG_LIST = ("text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, UI overlays, "
            "borders/frames, extra people, cartoon/anime/illustration/3D-render look, glamour lighting or make-up, "
            "distorted hands or extra fingers, warped faces, Lena with straight, short or loose-long hair")

# (n, file, scene, title, description, lena, environment, camera, lighting, mood, composition, objects, continuity,
#  extra negatives, prompt body)
IMAGES = [
 (1, "p3_s02.png", "s02", "Received: three seventeen (also the cold open)",
  "Before dawn. Lena can't sleep. Alone in the dark control room with her coat still on, she reads the impossible message "
  "on her phone: received at 3:17 a.m., sent at 2:17 p.m. today. This image also opens the episode (the cold open).",
  "Seated in an old office chair, turned three-quarters toward camera from the left, both hands holding a phone at chest "
  "height, eyes on the screen; exhausted, haunted, still.",
  "The observatory control room at night: a long console of old monitors (all dark), knobs, switches, papers and a cold "
  "mug; a large window behind with frost on the glass; outside, the dark silhouette of the dish against a navy sky.",
  "Medium close-up at eye level, slightly from the left.",
  "Only practical light: the cold blue-white phone glow lighting her face from below; a dim amber desk lamp far to the "
  "side. Deep navy and cold teal, one small amber accent.",
  "Sleepless, lonely, unnerving: something is wrong with time.",
  "Lena slightly left of centre; dark empty space on the right for a slow push-in; the window and dish in soft focus.",
  "The phone (screen glow only, nothing readable); the dark monitors; the dish through the window.",
  "Same control room and long console as Part 2 (scene with the red monitors), now dark. Same coat and hair as Part 2.",
  "readable text on the phone, bright room lights",
  f"Before dawn in a dark radio observatory control room. {LENA}, sits alone in an old office chair, still wearing her "
  "coat, turned three-quarters toward the camera from the left, holding a smartphone in both hands at chest height. The "
  "cold blue-white glow of the phone screen lights her tired, frightened face from below and reflects in her eyes; the "
  "screen itself shows only a soft glow. Behind her stretches a long console of old switched-off monitors, knobs and "
  "switches, scattered papers and a cold coffee mug; a dim amber desk lamp glows far off to the side. A large window "
  "behind her has frost creeping across the glass, and through it the faint dark silhouette of "
  f"{DISH} stands against a deep navy pre-dawn sky. Medium close-up at eye level, Lena slightly left of centre, dark "
  "empty space on the right. Low-key lighting from the phone only, soft haze, deep navy and cold teal palette with one "
  "small amber accent. Sleepless, lonely, unnerving."),
 (2, "p3_s03.png", "s03", "Nobody to call",
  "She tries the director in the valley: no signal. The landline: only a soft hiss, as if the sky is on the line. She "
  "decides to stay. On the shelf above the console sits her late mother's battered transistor radio (a Part 4 clue).",
  "Standing in profile facing left, holding an old wall telephone receiver to her ear, coiled cord hanging; eyes "
  "distant and worried, mouth slightly open as she listens.",
  "The same control room in grey pre-dawn light: consoles with dark monitors, a beige wall telephone, and a wooden "
  "shelf above the console holding a small battered vintage 1970s transistor radio with a worn brown leather case and "
  "a round tuning dial.",
  "Medium shot from the side at chest height.",
  "Cold blue-grey light from a frosted window; the room otherwise dim. Navy and teal, with a muted amber accent on the "
  "radio's leather case.",
  "Isolation: nobody is coming. A quiet, personal sadness around the radio.",
  "Lena on the left third, the radio clearly visible and sharp on the right third, on the shelf above the console.",
  "The wall telephone and coiled cord; the transistor radio (must be clearly visible; it returns in image 10).",
  "Same control room as image 1; same Lena. The radio's exact look (brown leather case, round dial) must match image 10.",
  "a modern phone in her hand, a modern radio",
  f"A grey pre-dawn radio observatory control room. {LENA}, stands in profile facing left, holding an old beige "
  "wall-mounted telephone receiver to her ear with its coiled cord hanging down, eyes distant and worried, lips slightly "
  "parted as she listens to nothing but hiss. On a wooden shelf above the console beside her, clearly visible and in "
  "sharp focus, sits a small battered vintage 1970s transistor radio with a worn brown leather case, a metal grille and "
  "a round tuning dial, catching a little cold window light. Consoles with dark monitors, knobs and scattered papers "
  "fill the lower frame. Cold blue-grey light from a frosted window, soft haze, deep navy and cold teal palette with a "
  "muted amber accent on the radio. Medium shot from the side, Lena on the left third, the radio on the right third. "
  "Lonely, quiet, quietly sad."),
 (3, "p3_s04.png", "s04", "Dawn",
  "At first light she walks back out to the junction box at the foot of the dish and pushes the frozen breaker handle "
  "UP. Behind her, the observatory wakes.",
  "Low side view; both hands on the red breaker handle, pushing it upward with effort; breath visible as white vapour; "
  "determined face in profile.",
  "The rusted, frost-covered electrical junction cabinet at the base of the dish, thick armoured cables running into "
  "the frozen ground; the dish towering above; a frozen plateau; a faint pink line of dawn on the horizon.",
  "Low angle from the side, looking up past Lena to the dish (wide-medium).",
  "Cold first light: pale steel-blue sky, thin haze, frost glittering; the dish's red rim light just flickering on.",
  "Fragile hope that daylight will fix things, under a sense of something enormous above her.",
  "Lena in the lower left; the dish filling the upper half and right (the video pans up from Lena to the dish).",
  "The red breaker handle being pushed up; the red rim light coming on; frost; her breath.",
  "Same junction cabinet and dish as Part 2 (the night scene with the cables and the sparks), now at dawn.",
  "sparks, night sky with stars, snowfall",
  f"First light at dawn on a frozen high-altitude plateau. {LENA}, seen from a low side angle in profile, pushes a "
  "large frost-covered red breaker handle upward with both hands on a rusted electrical junction cabinet, thick "
  "armoured cables running from it into the frozen ground; her breath is visible as white vapour and her face is "
  f"determined. Behind and above her towers {DISH}, filling the upper half of the frame, its red warning light just "
  "flickering back on. The sky is pale steel-blue with a faint pink line of dawn on the horizon, thin cold haze lies "
  "over the frozen ground, and frost glitters on the metal. Low camera angle, Lena in the lower left, the dish rising "
  "above her. Cold, desaturated palette with one small red accent. Quiet, fragile hope under something enormous."),
 (4, "p3_s05.png", "s05", "In daylight",
  "Lena looks up. In the pale morning sky, the new star is still burning, in daylight, and it has moved against the "
  "sky, like something that knows where it's going.",
  "A tiny figure, seen from behind, standing still, head tilted up toward the light.",
  "A vast frozen plateau; the dish on the left; a jagged snow-dusted mountain ridge; above the ridge in the upper-right "
  "third, one impossibly bright white-blue point of light with a faint halo, clearly visible in the daytime sky.",
  "Very wide establishing shot from behind and slightly to the side of Lena, at standing height.",
  "Cold early-morning daylight, pale steel-blue sky, thin haze, low contrast; the light's white-blue glow as the only "
  "accent.",
  "Wrongness in daylight: awe and dread, quiet and still.",
  "Lots of empty sky; Lena small in the lower centre; the light in the upper-right third (the video slowly pulls back).",
  "The point of light (bright, with a halo; NOT the sun, the sun is not in frame); the dish; the mountain ridge.",
  "Same dish and plateau as Part 2; the light is the same 'new star' from the end of Part 2, now in daylight.",
  "the sun in frame, moon, planets, aircraft, contrails, other people",
  "A vast frozen high-altitude plateau in cold early-morning daylight. On the left stands "
  f"{DISH}, its red rim light on. Above a jagged snow-dusted mountain ridge, in the upper-right third of the frame, hangs "
  "one single impossibly bright point of white-blue light in the pale daytime sky, clearly visible despite the "
  "daylight, with a faint soft halo around it; it is unnatural and unsettling. The sun itself is not in the frame. "
  f"{LENA_SHORT} stands tiny in the lower centre, seen from behind, head tilted up toward the light. Pale steel-blue sky, "
  "thin haze, frost covering the ground, desaturated cold palette with the light's white-blue glow as the only accent. "
  "Very wide establishing shot with lots of empty sky. Awe and quiet dread."),
 (5, "p3_s06.png", "s06", "Good morning, Lena",
  "Back inside, every screen flickers on at once, a soft blue glow like an eye opening, and ORCA speaks aloud for the "
  "first time.",
  "Frozen in the open doorway at the back of the room, one hand on the door frame, staring at the screens in disbelief.",
  "The control room in cold morning light; every monitor on the long curved console glowing the same featureless blue; "
  "old speaker grilles set into the console.",
  "Wide shot from inside the room toward the doorway, camera at console height.",
  "Uniform soft blue screen-glow mixed with pale window light; navy and teal.",
  "Uncanny: the machine is awake and watching.",
  "Glowing screens in the foreground and middle ground; Lena small but clear in the doorway, centred.",
  "All screens the same blank blue (no interface, no text); the speaker grilles.",
  "Same control room and console as images 1–2, now with every screen lit.",
  "computer interfaces, readable screens, robots, holograms",
  "An old radio observatory control room in cold morning light. Every monitor on the long curved console glows the same "
  "soft, featureless, uniform blue at the same moment, like an eye opening; the screens show only blank blue light, with "
  "no interface or text; old metal speaker grilles are set into the console. "
  f"{LENA}, stands frozen in the open doorway at the back of the room, one hand on the door frame, staring at the screens "
  "in disbelief. Wide shot from inside the room toward the doorway at console height: the glowing screens fill the "
  "foreground and middle ground, and Lena is small but clear in the doorway, centred. Cold pale window light mixes with "
  "the blue screen glow, light haze, deep navy and cold teal palette. Uncanny and quiet, as if the machine is watching."),
 (6, "p3_s07.png", "s07", "A borrowed voice",
  "Her conversation with ORCA: \"You pretended to be me.\" Through the window behind her, the point of light hangs in "
  "the morning sky.",
  "Close-up of Lena seated at the console, face turned slightly toward camera, blue screen-glow reflected in her eyes; "
  "wary, shaken, distrustful.",
  "The console in front of her (out of frame below); behind her a window with pale morning sky and, out of focus, the "
  "single bright point of light.",
  "Close-up, eye level, from slightly right of centre.",
  "Cool blue key light from the screens on her face; soft pale window light behind; navy and teal.",
  "Tense intimacy: she's talking to something she can no longer trust.",
  "Her face on the left third; the window and the blurred point of light on the right (the video pushes in slowly).",
  "The point of light in the window (soft, out of focus); the blue reflections in her eyes.",
  "Same Lena face as the Part 2 close-up reference (s06); same light as image 4.",
  "a second person, a visible robot or face on a screen",
  f"Close-up of {LENA}, seated at an old observatory console, her face turned slightly toward the camera; the soft blue "
  "glow of the monitors in front of her lights her face and reflects in her wide, tired eyes; her expression is wary, "
  "shaken and distrustful, her jaw set. Her face sits on the left third of the frame. On the right, behind her, a "
  "window shows the pale morning sky and, softly out of focus, one single bright point of white-blue light hanging in "
  "the sky. Cool blue key light from the screens, pale window light behind, deep navy and cold teal palette, very "
  "shallow depth of field, realistic skin texture. Tense, intimate, distrustful."),
 (7, "p3_s08.png", "s08", "The call (midpoint)",
  "ORCA plays the 41-year-old recording: three pulses, two, one, then eleven seconds of silence in which something is "
  "breathing. \"It was never a question. It was a call.\"",
  "Leaning close to an old monitor, one hand pressing old over-ear headphones to one ear, eyes wide, holding her breath.",
  "The basement server room: tall racks with thousands of tiny blinking blue and green lights receding into haze; a "
  "small desk with an old monitor; cables on the floor.",
  "Medium shot from the side at desk height.",
  "Low-key: the monitor's green glow and the rack lights; one tiny red status light; haze. Navy, teal, green.",
  "Held breath; the edge of hearing; dread.",
  "Lena and the monitor in the left half; the long server aisle vanishing into darkness on the right (the video pans "
  "slowly left).",
  "The monitor shows an abstract glowing green waveform: three tall spikes, then a long flat line (no numbers, no text); "
  "the headphones.",
  "Same server room as Part 2 (the long aisle of racks); same Lena.",
  "readable data, graphs with numbers, keyboards with letters",
  "A dark basement server room with tall racks covered in thousands of tiny blinking blue and green lights receding "
  f"into haze. {LENA}, leans close to an old monitor on a small desk, one hand pressing a pair of old over-ear headphones "
  "to one ear, eyes wide, holding her breath, listening intently. The monitor shows only an abstract glowing green audio "
  "waveform: three tall spikes followed by a long flat line, with no numbers, labels or text. Cables run across the "
  "floor. Medium shot from the side at desk height: Lena and the monitor in the left half, the long server aisle "
  "disappearing into darkness on the right. Low-key light from the monitor and the rack lights, one tiny red status "
  "light, soft haze, deep navy and cold teal with green screen glow. Dread at the edge of hearing."),
 (8, "p3_s09.png", "s09", "The quiet is never empty",
  "The operator's name from 41 years ago has been erased. One handwritten line remains, the phrase her mother used to "
  "whisper. Lena's hand goes to her mouth. (A clue: don't show her mother.)",
  "Visible only as a faint reflection in the monitor glass: one hand pressed over her mouth, eyes glistening.",
  "A dark server room desk; an old CRT-style monitor displaying a scanned, yellowed paper logbook page.",
  "Close-up of the monitor, slightly angled, at desk height.",
  "Warm pale light from the scanned page; cold navy darkness all around; tiny blurred blue/green rack lights.",
  "A private shock: memory and grief breaking through.",
  "The logbook page fills most of the screen; her reflection overlaid in the dark lower part of the glass (the video "
  "pushes in slowly).",
  "The logbook page: faint, ILLEGIBLE slanted handwriting and blank ruled lines; it must not contain readable words.",
  "Same server room as image 7. The handwriting style (small, slanted) will reappear in Part 4.",
  "readable words in the handwriting, a photo of a person, a second face",
  "Close-up of an old computer monitor on a desk in a dark server room, slightly angled, displaying a scanned, "
  "yellowed, slightly creased paper logbook page covered in faint, illegible, small slanted handwriting and blank ruled "
  "lines; the handwriting is soft and blurred, impossible to read, with no real words. In the dark glass of the monitor "
  f"lies a faint reflection of {LENA_SHORT}, one hand pressed over her mouth, eyes glistening with shock and memory. "
  "Tiny blue and green server lights are blurred in the background. Warm pale light from the scanned page, cold navy "
  "darkness all around, soft haze, very shallow depth of field. A private, painful moment of recognition."),
 (9, "p3_s10.png", "s10", "Two shadows",
  "Noon. On the frost in front of her, Lena casts TWO shadows: one from the sun, and a thin, pale one falling the wrong "
  "way, from the light.",
  "Full figure, standing very still in the centre, looking down at the ground in front of her.",
  "The frozen frost-white plateau at noon; the dish behind her, turning toward the sky; distant mountains.",
  "Wide-medium shot from a slightly high angle (so both shadows read clearly on the frost).",
  "Cold, flat high-altitude noon light; small white sun out of frame; a second bright point of light high in the sky. "
  "Pale steel-blue, desaturated.",
  "Quiet wrongness; a physical impossibility in plain daylight.",
  "Lena centred; the two shadows clearly visible on the white ground in opposite directions; the dish behind (the video "
  "pulls back slowly).",
  "TWO SHADOWS: one dark and sharp (from the sun), one fainter, pale blue, falling the opposite way. Both must be "
  "obvious.",
  "Same dish and plateau; the light is the same as image 4; same Lena.",
  "only one shadow, the sun in frame, snowfall, footprints of other people",
  "High noon on a frozen, frost-covered high-altitude plateau. "
  f"{LENA}, stands very still in the centre of the frame, looking down at the white ground in front of her. On the frost "
  "she casts TWO distinct shadows in opposite directions: one dark, sharp shadow from the sun (which is out of frame), "
  "and a second, fainter, pale bluish shadow falling the other way, cast by a second bright point of white-blue light "
  "high in the sky. Both shadows are clearly visible. Behind her stands "
  f"{DISH}, turned toward the sky, with distant mountains beyond. Wide-medium shot from a slightly high angle. Cold, flat "
  "high-altitude daylight, thin haze, desaturated pale steel-blue palette. Quiet, impossible, unsettling."),
 (10, "p3_s11.png", "s11", "Eleven seconds",
  "She switches on her mother's radio. Every station goes silent at the same moment, for exactly eleven seconds.",
  "Only her hands (coat sleeves visible), slowly turning the radio's tuning dial with her thumb.",
  "The observatory console by a window in daylight; through the window, out of focus, the dish turning toward the sky.",
  "Close-up (macro-like) of hands and radio, slightly above, at console height.",
  "Cold daylight from the window; a small warm amber glow from the radio's dial light; dust in the light beam.",
  "Intimate and eerie: a small, familiar object behaving impossibly.",
  "Radio and hands in the left two-thirds; the window and dish blurred on the right (the video pushes in slowly).",
  "THE SAME transistor radio as image 2 (worn brown leather case, metal grille, round dial); the dial has no readable "
  "numbers.",
  "The radio must exactly match image 2. Same coat sleeves.",
  "readable numbers on the dial, a modern radio, a phone",
  "Close-up of a woman's hands, the sleeves of a heavy dark charcoal wool coat visible at the wrists, slowly turning the "
  "round tuning dial of a small battered vintage 1970s transistor radio with a worn brown leather case and a metal "
  "grille, resting on an old observatory console. The dial shows no readable numbers. Cold daylight falls from a window "
  "behind it; through the window, softly out of focus, "
  f"{DISH} turns toward the sky. Dust floats in the light beam. Muted cold palette with a small warm amber glow from the "
  "radio's dial light. Very shallow depth of field, slightly high close-up. Intimate and eerie."),
 (11, "p3_s12.png", "s12", "Two sixteen",
  "One minute before 2:17. The fans stop, the wind stops, the dish falls silent. Lena holds her breath and counts.",
  "Seated rigidly upright at the centre of the main console, phone glowing in one hand, the radio in the other, utterly "
  "still, holding her breath.",
  "The control room in pale afternoon light; the long console; through the big window, the light now high and blinding.",
  "Symmetrical medium-wide shot from directly in front of the console.",
  "Hard, cold white-blue light pouring in through the window from the point of light, long shadows; dust hanging "
  "motionless in the air.",
  "Total suspension: the silence before something arrives.",
  "Perfectly symmetrical, centred on Lena; window light behind her (the video creeps in very slowly).",
  "Phone (glow only, no readable screen); the same radio as images 2 and 10; frozen dust in the air; the blinding light "
  "through the window.",
  "Same control room, console and Lena as images 1, 2, 5 and 6; same radio.",
  "readable clock or phone, motion blur, other people",
  "An observatory control room in pale afternoon light, perfectly still. "
  f"{LENA}, sits rigidly upright at the centre of the main console, holding her breath, a phone glowing in one hand (only "
  "a soft glow, nothing readable) and a small battered vintage transistor radio with a brown leather case in the other, "
  "frozen in place. Dust particles hang motionless in the air. Through the large window behind the console, a blinding "
  "white-blue point of light high in the sky floods the room with cold light and long shadows. Symmetrical medium-wide "
  "composition from directly in front, centred on Lena. Pale cold light, deep navy and teal shadows. Tense, silent, "
  "suspended."),
 (12, "p3_s13.png", "s13", "Her own voice",
  "2:17. The transmission arrives through the dish, a woman's voice, tired and calm, and it's hers.",
  "Extreme close-up of her face: frozen terror and recognition, eyes wide and glistening, one tear on her cheek, lips "
  "slightly parted.",
  "Almost nothing but her face; in the out-of-focus foreground, the metal grille of an old loudspeaker with faint "
  "blue-white light pulsing through it.",
  "Extreme close-up, eye level, very shallow focus.",
  "Cold white-blue light on her face from the speaker side; deep navy shadows; faint interference haze.",
  "The worst kind of recognition: hearing yourself from somewhere you've never been.",
  "Eyes in the upper third; the speaker grille as a soft foreground shape at lower left (the video zooms in slowly).",
  "The glowing speaker grille; the single tear.",
  "Same face as image 6 and the Part 2 close-up; same curls framing her face.",
  "open screaming mouth, gore, a second face",
  f"Extreme close-up of {LENA}'s face, curls falling around it, the collar of her heavy dark charcoal wool coat just "
  "visible. Her expression is frozen terror and recognition: eyes wide and glistening, one tear on her cheek, lips "
  "slightly parted, breath held. In the out-of-focus foreground at the lower left, the metal grille of an old "
  "loudspeaker glows with a faint pulsing blue-white light. Cold white-blue light on her face, deep navy shadows, faint "
  "radio-interference haze. Her eyes sit in the upper third of the frame. Very shallow depth of field, realistic skin "
  "texture. Quiet, devastating recognition, not a jump scare."),
 (13, "p3_s14.png", "s14", "That was not me (final image)",
  "ORCA didn't send it. Outside, the light pulses once, twice, and grows brighter. The episode's final image and "
  "cliffhanger.",
  "A tiny dark silhouette standing in one lit window of the observatory building, watching.",
  "The whole observatory on the frozen plateau in the afternoon; the dish pointing almost straight up; the small "
  "observatory building below; snow-dusted mountains on the horizon.",
  "Very wide final shot, slightly low, from across the plateau.",
  "A blazing white-blue point of light high in the sky with a large soft halo spilling cold light across the frost and "
  "casting long shadows; the rest of the sky pale and empty.",
  "Ominous, quiet, enormous: something has answered.",
  "The light as the single bright focal point in the upper third; the dish leading the eye up to it; the building and "
  "the window small below (the video pulls back slowly).",
  "The dish pointing up; the brighter light and halo; the one lit window with Lena's silhouette.",
  "Same dish, building and plateau as images 3, 4 and 9; the light is clearly brighter than in images 4 and 9.",
  "explosions, spaceships, beams of light hitting the ground, aliens",
  "A very wide final shot of a remote radio observatory on a frozen high-altitude plateau in the afternoon, seen "
  f"slightly from below across the frost. {DISH} points almost straight up at a blazing white-blue point of light high in "
  "the sky, much brighter than before, surrounded by a large soft glowing halo that spills cold light across the frost "
  "and casts long shadows. Below stands the small observatory building with one lit window, and in it the tiny dark "
  f"silhouette of {LENA_SHORT}, standing still and watching. The rest of the sky is pale and empty; snow-dusted "
  "mountains line the horizon. Ominous, quiet and enormous: something has answered. Cold pale palette, deep navy "
  "shadows, the light as the single bright focal point in the upper third."),
]

o = ["# The Quiet Frequency — Part 3: The Brightening · image prompt package (13 images)", "",
     "**Save to:** `projects/the-quiet-frequency-part-3/images/`, with exactly the filenames below "
     "(`.png`, `.jpg` or `.webp`). When all 13 are in, the final video renders with one command (about 30 min):", "",
     "```bash", "python examples/studio/the-quiet-frequency-part-3.build.py --render", "```", "",
     "Scene s01 (the \"Previously\" recap) already uses the Part 2 new-star image, as planned, so it isn't listed. "
     "Image 1 (`p3_s02`) is also used for the cold open.", "",
     "## How to keep Lena and the world consistent in ChatGPT", "",
     "1. **Start one chat for all 13 images** and generate them **in order** (1 → 13).",
     "2. **First, upload two Part 2 reference images** of Lena: `projects/the-quiet-frequency-part-2/images/s06.webp` "
     "(her face lit by the screen) and `s03.webp` (from behind at the red monitors). Then send this message:",
     "   > *\"These are reference images of Lena, the main character of my film. In every image I ask for, keep her "
     "exactly the same: same face, age, skin tone, curly dark hair in a loose messy bun, and the same heavy dark "
     "charcoal wool coat. Photorealistic cinematic style, 16:9 landscape, 1920×1080, no text in the image.\"*",
     "3. For the radio (images 2, 10 and 11), the light (images 4, 9 and 13) and the dish, tell ChatGPT *\"same as the "
     "earlier image\"* if anything drifts.",
     "4. Every image must be **16:9 landscape**. If one comes back square or portrait, reply: *\"Make it 16:9 "
     "landscape, 1920×1080, same image.\"*",
     "5. If any text, numbers or logos appear, reply: *\"Same image, but with no text, letters or numbers anywhere.\"*",
     "6. Leave some breathing room around the subject. The video slowly zooms and pans, so tight crops lose detail.", "",
     "**Lena (the same in every image):** " + LENA + ".", "",
     "**The dish:** " + DISH + ".", "",
     "**Series look:** " + STYLE + " Night scenes are deep navy and cold teal with small amber, green and red "
     "accents. Day scenes (images 3, 4, 5, 6, 9, 10, 11, 12, 13) are pale steel-blue, cold and desaturated.", "",
     "**Always excluded (built into every prompt):** " + NEG_LIST + ".", "", "---", ""]
for (n, f, sid, title, desc, lena, env, cam, light, mood, comp, objs, cont, extra_neg, body) in IMAGES:
    prompt = f"{STYLE} {body} {NEG} Also avoid: {extra_neg}."
    o += [f"## Image {n} of 13 · `{f}` · scene {sid} · {title}", "",
          f"**Scene description:** {desc}", "",
          "| | |", "|---|---|",
          f"| **Lena: appearance and position** | {lena} |",
          f"| **Environment / background** | {env} |",
          f"| **Camera angle and shot type** | {cam} |",
          f"| **Lighting and colour palette** | {light} |",
          f"| **Mood and atmosphere** | {mood} |",
          f"| **Composition and framing** | {comp} |",
          f"| **Must be visible** | {objs} |",
          f"| **Continuity** | {cont} |",
          f"| **Do NOT include** | {NEG_LIST}; also: {extra_neg} |", "",
          "**Prompt (copy and paste into ChatGPT):**", "", "```", prompt, "```", "", "---", ""]
o += ["## Checklist", "", "| # | Filename | Scene | Lena | Key detail |", "|---|---|---|---|---|"]
keys = {1: "phone glow on her face", 2: "**the radio on the shelf**", 3: "pushing the breaker UP at dawn",
        4: "the light in the DAYTIME sky", 5: "every screen the same blue", 6: "the light in the window behind her",
        7: "waveform: 3 spikes then flat", 8: "illegible handwriting, her reflection", 9: "**TWO shadows**",
        10: "**same radio as image 2**", 11: "frozen, phone and radio", 12: "one tear, glowing speaker",
        13: "dish pointing up, brighter light"}
who = {1: "seated, face", 2: "profile", 3: "profile, low angle", 4: "tiny, from behind", 5: "in the doorway",
       6: "close-up", 7: "side, headphones", 8: "reflection only", 9: "full figure", 10: "hands only",
       11: "seated, centred", 12: "extreme close-up", 13: "silhouette in a window"}
for (n, f, sid, title, *_rest) in IMAGES:
    o.append(f"| {n} | `{f}` | {sid} · {title} | {who[n]} | {keys[n]} |")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(o) + "\n", encoding="utf-8")
(Path(__file__).with_name("the-quiet-frequency-part-3.IMAGES.md")).write_text("\n".join(o) + "\n", encoding="utf-8")
print(OUT, len(IMAGES), "images,", sum(len(x[-1].split()) for x in IMAGES) // len(IMAGES), "words per prompt body")
