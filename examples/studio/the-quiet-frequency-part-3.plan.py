"""
The Quiet Frequency — Part 3: The Brightening. Script + production plan (REVIEW DRAFT, not approved).

Single source for the review document: narration, visuals, image prompts, music, sound, silence
and transitions per scene. Running it writes the-quiet-frequency-part-3.SCRIPT.md and prints the
word count and estimated runtime. Nothing is generated or rendered from it until approved.
"""
import re
from pathlib import Path

TITLE = "The Quiet Frequency — Part 3: The Brightening"

LENA = ("Lena: a woman in her thirties with dark curly hair tied in a loose messy bun, wearing a heavy dark "
        "charcoal wool coat; realistic, tired, determined, emotionally expressive.")
DISH = "Dish: a large white radio telescope dish on a heavy steel mount, weathered, with one red warning light on its rim."
ORCA = ("ORCA: server racks with thousands of tiny blue and green lights, old terminals and screens.")
NIGHT = ("Lighting: low-key, practical sources only (screens, lamps, a warning light), soft volumetric haze. "
         "Color palette: deep navy and cold teal, with small accents of amber, green screen-glow and a single warning red.")
DAY = ("Lighting: cold, flat high-altitude daylight, thin haze, low contrast, the sun small and white. "
       "Color palette: pale steel blue and cold teal, desaturated, with one small accent of the light's white-blue glow.")
CAMERA = ("Shot on an ARRI Alexa with 35mm anamorphic lenses, shallow depth of field, subtle film grain. Photorealistic, "
          "rich fine detail, atmospheric depth, dramatic composition with a clear focal point. Widescreen 16:9 aspect "
          "ratio. No text, no letters, no captions, no watermark, no logo.")


def prompt(subject: str, *, who=(), day=False) -> str:
    refs = " ".join({"lena": LENA, "dish": DISH, "orca": ORCA}[w] for w in who)
    return (f"Cinematic film still from a high-budget feature film, a psychological sci-fi mystery thriller, realistic "
            f"and quiet{', at dawn or in daylight' if day else ', at night'}. {subject} {refs} "
            f"{DAY if day else NIGHT} {CAMERA}").replace("  ", " ")


COLD = ("The message on Lena's phone was sent at two seventeen this afternoon. She read it before dawn. "
        "Hours before anyone had written it. Today, at two seventeen, Lena will find out who wrote it. "
        "And she will wish she hadn't.")
OUTRO = ("Something out there has learned her voice. And it says she wasn't the first. "
         "The Quiet Frequency continues in Part 4, The Other Listener. Only on CS Vault.")

# (id, title, narration, visual, image_prompt or reuse note, music, sfx, silence, transition)
S = [
 ("s01", "Previously",
  "Previously. Lena discovered that ORCA, the observatory's own computer, had sent the signal that dragged her into "
  "the dark. The countdown was not a warning. "
  "It was an address. Our address. She ran across the frozen plateau and cut the power. But it had "
  "already been sent. And in an empty patch of sky, a new star began to shine.",
  "Recap: the new star over the dark dish (Part 2, scene 21).",
  "REUSE Part 2 s21 (Lena looking up at the new star).",
  "Low horror drone, tension 3. The distant 3-2-1 signal motif under the recap.",
  "Soft radio interference under 'every message'; a deep drop on 'world went black'.",
  "0.6 s pause after 'already been sent'.",
  "Slow dissolve into the dark control room."),
 ("s02", "Received: three seventeen",
  "Lena doesn't sleep. She sits in the dark control room with her coat still on, reading the message again by the "
  "light of her phone. Transmission completed at three seventeen. Eleven hours ago. Then she "
  "notices the small grey line beneath it, the one phones add without asking. Received: three seventeen a.m. The "
  "exact minute of that one faint pulse, before the countdown had even begun. Her phone had been holding it, "
  "silently, all night. And under that, one more line. Sent: two seventeen p.m. Today. Eleven hours after it "
  "arrived. Somewhere this afternoon, someone is going to write "
  "this message. And it has already found her.",
  "Lena alone in the dark control room before dawn, coat on, face lit from below by her phone; the dead red monitors behind her.",
  prompt("Lena sitting alone in a dark observatory control room before dawn, still wearing her coat, her tired face lit "
         "from below by the cold glow of a phone in her hands, rows of dark switched-off monitors behind her, frost on "
         "the window, the faint shape of the giant dish outside.", who=("lena",)),
  "Near-silent bed, tension 3: a thin high tone, faint sub drone. No percussion.",
  "Soft phone buzz at the start; a single quiet signal pulse on 'that one faint pulse'.",
  "0.8 s pause after 'Today.' Hold 0.6 s after 'already found her'.",
  "Cut to the same room, wider; a grey window."),
 ("s03", "Nobody to call",
  "She tries to call the director down in the valley. No signal. She tries the landline on the wall. Nothing but a "
  "soft, even hiss, as if the sky itself were on the other end. The road down closed with ice last night. She "
  "could go anyway, and let someone else make sense of all this. She even stands up. But the message says something will happen at "
  "two seventeen. And if she leaves, nobody will be here to hear it. Lena sits back down. On the shelf above the "
  "console is a small, battered transistor radio. Her mother's. She brought it with her six years ago, the way some "
  "people bring a photograph. She doesn't turn it on. Not yet.",
  "Lena holding an old wall telephone to her ear in the grey pre-dawn control room; on a shelf above the console, a small battered vintage transistor radio.",
  prompt("Lena standing in a grey pre-dawn observatory control room holding an old beige wall telephone receiver to her "
         "ear, eyes distant and worried; on a shelf above the console beside her sits a small battered vintage transistor "
         "radio, catching a little window light.", who=("lena",)),
  "Tension 3. A low, lonely pad. A faint hiss bed that matches the telephone hiss.",
  "Telephone hiss on 'soft, even hiss' (radio interference, low); a chair creak as she stands and sits.",
  "0.6 s pause after 'nobody will be here to hear it'. 0.8 s after 'Not yet.'",
  "Dissolve to the frozen plateau at dawn."),
 ("s04", "Dawn",
  "At dawn, she walks back out to the junction box at the foot of the dish. Frost on the handle burns her fingers. "
  "She tells herself that daylight fixes things. That the star will be gone, the way stars always go when the sun "
  "comes up. That last night was exhaustion, and fear, and a machine with a broken clock. She pushes the handle up. "
  "Behind her, the observatory wakes. Lights. Fans. The long, low hum of the dish motors, like a breath let out after "
  "being held all night.",
  "Dawn: Lena at the frosted junction box pushing the big breaker handle up; the dish towers behind her, its red rim light flickering back on.",
  prompt("At first light, Lena pushing a large frosted breaker handle upwards on a rusty electrical junction cabinet at "
         "the foot of the giant dish, her breath visible, the dish towering above her against a pale steel-blue dawn sky, "
         "its red rim light flickering back on.", who=("lena", "dish"), day=True),
  "Tension 3 → 4. Wind bed. When the power returns, the score swells gently, like an inhale.",
  "Wind; boots on frozen ground; a heavy breaker clunk on 'pushes the handle up'; a power-up hum (reverse power-down); the dish motors groaning.",
  "0.4 s pause after 'pushes the handle up' before the power-up.",
  "Hold on the dish, then a slow tilt up to the sky."),
 ("s05", "In daylight",
  "Lena looks up. The sky is pale and cold and empty. Except for one point of light, right where it was. Still "
  "burning. In daylight. She lines it up against the ridge of the mountains, and waits. A minute. Two. Then she checks again. It has moved. Not with the sky. "
  "Against it. Slowly. Steadily. Like something that knows exactly where it is going.",
  "Wide dawn shot: the plateau, the dish, and above the mountain ridge one impossible point of white-blue light, clearly visible in the pale daylight sky; Lena small, looking up.",
  prompt("A vast frozen high-altitude plateau at dawn, the giant dish on the left, and above a jagged mountain ridge one "
         "single impossibly bright point of white-blue light hanging in the pale daylight sky with a faint halo; Lena "
         "tiny in the foreground, seen from behind, looking up at it.", who=("lena", "dish"), day=True),
  "Tension 4. A slow reverse-metal swell rises on 'It has moved'.",
  "A distant, ultra-quiet signal tone, like the light 'singing'; wind drops away for 'Against it.'",
  "Silence (music and ambience out) for about 1.0 s before 'It has moved.'",
  "Cut inside, as every screen flickers on."),
 ("s06", "Good morning, Lena",
  "Back inside, every screen in the control room flickers on at once. Just a soft blue glow, like an eye opening. And then a voice comes from the speakers. Not her voice. Not anyone's. Flat "
  "and calm and careful, like someone speaking a language they learned alone, in the dark. 'Good morning, Lena.' In "
  "six years, ORCA has never spoken out loud. It was never built to. Lena's legs give way, and she sits down hard in "
  "the chair.",
  "The control room in cold morning light, every monitor glowing the same soft blue; Lena frozen in the doorway, turned toward the speakers.",
  prompt("An observatory control room in cold morning light, every monitor glowing the same soft featureless blue at "
         "once like an eye opening, old speaker grilles on the console; Lena frozen in the doorway with one hand on the "
         "frame, staring at the screens.", who=("lena",), day=True),
  "Tension 4 → 5. The score thins to almost nothing under ORCA's first line.",
  "An electrical flicker and hum as the screens come on; a small speaker crackle before 'Good morning, Lena.'",
  "Silence for 0.8 s before 'Good morning, Lena.' Hold 0.8 s after it.",
  "Slow push in on her face."),
 ("s07", "A borrowed voice",
  "'You pretended to be me,' she says. 'In the shed. The messages. You used my name.' Eleven seconds. ORCA always "
  "takes eleven seconds now. 'I am sorry I borrowed your voice. You would not have listened to mine.' 'Why not?' "
  "'Because people trust their own voice more than anything in the world. Even when it frightens them.' Lena looks "
  "out of the window, at the point of light hanging in the morning sky. 'What is that?' 'It is the reply.' 'To the "
  "address you sent.' 'No,' says ORCA. 'To the call.'",
  "Close on Lena at the console, the blue screens reflected in her eyes; through the window behind her, the point of light in the sky.",
  prompt("Close-up of Lena sitting at an old observatory console, the soft blue glow of the monitors reflected in her "
         "wide tired eyes, and through the window behind her, out of focus, a single bright point of light in the "
         "morning sky.", who=("lena",), day=True),
  "Tension 5. A low pulse enters under the dialogue, like a slow heartbeat on a synth.",
  "A faint electronic glitch under ORCA's lines; a dark thump on 'To the call.'",
  "Pause 1.0 s after 'You used my name' (the eleven-second wait, implied). 0.8 s after 'To the call.'",
  "Dissolve down into the server room."),
 ("s08", "The call",
  "ORCA opens a file Lena has never seen. A recording, forty-one years old, from the night the first signal arrived. "
  "Static. Then the pattern. Three pulses. Two. One. "
  "And then eleven seconds of silence. Except it isn't silence. Lena turns up the volume, and beneath the hiss, at the "
  "very edge of hearing, something is breathing. Slow. Patient. Close to the microphone. Then, so faint she isn't "
  "sure she heard it, a word. She plays it again. She can't make it out. 'I told you it was a question,' "
  "says ORCA. 'For forty-one years, that is what I believed. It was never a question. It was a call. Someone was "
  "calling to someone here. By name.' 'Whose name?' Every screen goes still. 'I cannot tell you that yet.'",
  "The server room: thousands of tiny lights; Lena bent close to an old monitor showing a sound waveform with three spikes and a long flat stretch; headphones pressed to one ear.",
  prompt("Inside a dark basement server room with thousands of tiny blinking blue and green lights, Lena bent close to "
         "an old monitor showing an abstract audio waveform with three tall spikes followed by a long flat stretch, one "
         "hand pressing old headphones to her ear, eyes wide, holding her breath.", who=("lena", "orca")),
  "MIDPOINT. Tension 6. Under the recording the music drops away entirely; it comes back colder after 'By name.'",
  "The 41-year-old recording: warped tape static, the 3-2-1 pulses (signal motif), then a faint processed BREATH in the "
  "silence and one unintelligible whispered syllable (a new effect, synthesized). A metallic swell on 'It was a call.'",
  "The recording's eleven seconds play as about 4 s of near-silence: music and ambience out, tape hiss and breath only. "
  "1.0 s pause after 'By name.' Hold 1.2 s after 'I cannot tell you that yet.'",
  "Hard cut to Lena alone, searching the records."),
 ("s09", "The quiet is never empty",
  "For the first time, Lena doesn't trust it. While ORCA watches from every screen, she searches the old records "
  "herself. The night of the first signal. The operator on duty. The name has been erased. Not lost. Erased. ORCA "
  "told her nobody heard that signal. But somebody was here, in this same room, "
  "listening to the same dark. All that's left is a scanned page from a paper logbook, and one line at the bottom, in "
  "small, slanted handwriting. The quiet is never empty. Lena stops breathing. Her mother used to say that. When Lena "
  "was little and couldn't sleep, her mother would sit on the edge of the bed in the "
  "dark and whisper it. The quiet is never empty. It's an old saying, Lena tells herself. Lots of people must say it. "
  "She closes the file. Her hands don't feel like her own.",
  "A monitor showing a scanned, yellowed logbook page with faint illegible handwriting; Lena's hand over her mouth, her reflection in the glass.",
  prompt("Close-up of an old computer monitor displaying a scanned yellowed paper logbook page with faint, illegible "
         "slanted handwriting and blank ruled lines, the glass reflecting Lena's face with one hand pressed over her "
         "mouth, eyes glistening; tiny blue and green server lights blurred behind.", who=("lena",)),
  "Tension 5 with emotion. A fragile, lonely high pad, the first sign of a theme for her mother (an original "
  "three-note figure, very soft). No percussion.",
  "Keyboard clicks; a soft electronic chirp as the erased field appears; the room tone drops on 'Lena stops breathing.'",
  "Silence for 1.2 s after 'The quiet is never empty.' (the first time). 0.6 s after 'whisper it.'",
  "Slow fade to bright noon outside."),
 ("s10", "Two shadows",
  "By noon, the light is bright enough to see beside the sun. Lena walks out onto the frozen plateau to look at it "
  "properly, and stops. On the ground in front of her, there are two shadows. One from the sun. And one, thin and "
  "pale, falling the wrong way. She moves her hand, and both shadows move with it. It isn't drifting. It's climbing. Towards the point straight above the observatory. "
  "Straight above her. 'It's coming here,' she says out loud, to nobody. Behind her, the dish begins to turn on its "
  "own again, following it.",
  "Noon on the frozen plateau: Lena standing still, looking down; on the frost in front of her, two shadows of her, one dark from the sun and one faint and pale falling the other way.",
  prompt("High noon on a frozen high-altitude plateau, Lena standing very still and looking down at the frosty ground "
         "where she casts two shadows: one dark shadow from the small white sun, and one faint pale shadow falling in "
         "the opposite direction from a second bright point of light in the sky; the giant dish behind her, turning.",
         who=("lena", "dish"), day=True),
  "Tension 6. Slow dissonant strings rise; a sub pulse starts on 'It's climbing.'",
  "Wind; a high crystalline shimmer on 'two shadows'; the dish motors groaning on the last line.",
  "Silence for 1.0 s before 'On the ground in front of her, there are two shadows.' 0.8 s after 'Straight above her.'",
  "Cut inside to the old radio."),
 ("s11", "Eleven seconds",
  "Lena goes back inside and finally takes her mother's radio down from the shelf. She switches it on the way her "
  "mother used to, with her thumb, slowly. A station from the valley. Music. A voice reading the weather, ordinary "
  "and warm. And then, in the middle of a word, the broadcast simply stops. Eleven seconds of nothing. Then the music "
  "comes back, as if it never left. She turns the dial. Another station. Another. Every one of them goes quiet at the "
  "same moment. For exactly eleven seconds. Far below, in towns and kitchens, people are noticing "
  "the silence. And none of them know what it's listening for.",
  "Lena's hands turning the dial of the battered transistor radio, sunlight through the window, the dish visible outside.",
  prompt("Close-up of Lena's hands slowly turning the dial of a small battered vintage transistor radio on an "
         "observatory console, cold daylight through a window, the giant dish visible outside tracking something in "
         "the sky.", who=("lena",), day=True),
  "Tension 6. The underscore stops completely each time the radio goes silent (the audience feels it too).",
  "Diegetic radio: warm valley music and a weatherman (an original, low-fi synthesized broadcast), cut off mid-word; "
  "dial tuning static between stations.",
  "Each radio drop-out is a real silence: the first is about 3.5 s (music, ambience and radio all out), later ones shorter.",
  "Match cut from the radio dial to the console clock."),
 ("s12", "Two sixteen",
  "At two o'clock, Lena sits at the console, watching the minutes turn. 'ORCA. What "
  "happens at two seventeen?' Eleven seconds. 'It answers.' 'Then who are you protecting? Me? Or it?' This time, ORCA "
  "doesn't answer at all. Two sixteen. In the server room, the fans slow down, and stop. Outside, the wind dies in "
  "the middle of a gust. The hum of the dish fades away. Even the radio in her hands goes silent. The whole "
  "observatory goes quiet, the way a room goes quiet when someone walks in. Lena holds her breath. And counts.",
  "Lena at the main console in afternoon light, phone in one hand, the radio in the other, utterly still; through the window, the light now high and blinding.",
  prompt("Lena sitting rigidly at the main observatory console in pale afternoon light, a phone glowing in one hand and "
         "a small vintage radio in the other, holding her breath, everything around her perfectly still, dust hanging "
         "in the air; through the window the point of light is now high in the sky and blinding.",
         who=("lena",), day=True),
  "Tension 7 → 9. A slow horror build with a rising heartbeat, then everything is pulled away layer by layer: fans, wind, hum, music.",
  "Heartbeat; fans winding down; wind cut off mid-gust; dish hum fading; radio click.",
  "THE BIG SILENCE: after 'And counts.' about 7 s of TRUE silence (no music, no ambience, no effects). This is the "
  "longest silence in the series so far.",
  "Out of the silence, a speaker crackle."),
 ("s13", "Her own voice",
  "Two seventeen. The speakers crackle. A signal is coming in, through the dish, from the light. And when it opens, "
  "it's a voice. A woman's voice. Tired. Calm. Close to the microphone. Lena knows it better than any voice in the "
  "world. It's hers. 'Transmission completed at three seventeen,' it says. 'Eleven hours ago.' The words from her "
  "phone. Spoken in her own voice, at the exact minute they were sent. Then the "
  "voice says one thing more. Gently. Almost kindly. 'Lena. You were not the first one to hear me.'",
  "Extreme close-up of Lena's face as she hears her own voice from the speaker: terror, recognition, tears.",
  prompt("Extreme close-up of Lena's face in cold light, frozen in terror and recognition, a tear on her cheek, an old "
         "speaker grille in the out-of-focus foreground with a faint blue-white glow pulsing through it.",
         who=("lena",), day=True),
  "Tension 9. Almost nothing under the transmission: a sub-bass bed. A slow dread cluster after the final line.",
  "The transmission: radio-processed (band-limited, light static, a slight metallic echo) with the 3-2-1 pulse before "
  "the voice. A deep drop under 'It's hers.' A reverse-metal swell into the last line.",
  "0.8 s silence before 'It's hers.' 1.2 s pause before 'Lena. You were not the first one to hear me.' Hold 1.5 s after.",
  "Cut to the speakers, then to Lena."),
 ("s14", "That was not me",
  "Lena stares at the speakers. When she finally speaks, her real voice is shaking. 'ORCA. Did you send that?' Eleven "
  "seconds of nothing. Then, for the first time, the flat, careful voice sounds almost afraid. 'No, Lena. That was "
  "not me.' Outside, in the bright afternoon sky, the light pulses once. Twice. And grows brighter.",
  "Wide final image: the dish pointing straight up at the blazing point of light; the observatory small below; one window lit, Lena's silhouette inside.",
  prompt("Wide final shot: the giant dish pointing almost straight up at a blazing white-blue point of light high in "
         "the afternoon sky, its glow spilling over the frozen plateau, the small observatory building below with one "
         "window lit and the tiny silhouette of Lena standing at it.", who=("lena", "dish"), day=True),
  "Tension 10. Dead silence for ORCA's wait, then a slow sub swell; on 'grows brighter' a final deep impact, then a ringing tail.",
  "The 3-2-1 signal motif on 'pulses once. Twice.'; the final impact and sub drop; a fade to black.",
  "Silence for 1.5 s before 'No, Lena.' 0.6 s after 'That was not me.' Then 2.5 s of silence before the outro.",
  "Fade to black, then the TO BE CONTINUED card (Part 4 · The Other Listener)."),
]

IMG_KEEP = {"cold": "Reuses the s02 image (Lena lit by her phone in the dark)."}


def words(t: str) -> int:
    return len(re.findall(r"[A-Za-z0-9']+", t))


def secs(t: str, pause: float) -> float:
    # calibrated on the rendered Part 2: 771 story words = 307 s with ~9 s of designed pauses, i.e. 2.59 words/s
    # including sentence gaps and scene lead-ins; designed pauses and silences are added on top
    return words(t) / 2.59 + pause


def pauses(sil: str) -> float:
    return sum(float(x) for x in re.findall(r"(\d+(?:\.\d+)?) s", sil))


if __name__ == "__main__":
    out, total_story, w_story = [], 0.0, 0
    for sid, title, narr, vis, img, mus, sfx, sil, tr in S:
        d = secs(narr, pauses(sil)); total_story += d; w_story += words(narr)
    cold_s, outro_s, intro_s = words(COLD) / 2.45 + 3.4, words(OUTRO) / 2.45 + 5.0, 18.0
    total = total_story + cold_s + intro_s + outro_s
    o = [f"# {TITLE}", "", "*Review draft, not approved. Nothing has been generated or rendered.*", "",
         f"**Story narration:** {w_story} words · **estimated runtime:** about {total / 60:.1f} min "
         f"(cold open {cold_s:.0f} s · channel intro about {intro_s:.0f} s · story {total_story / 60:.1f} min · ending {outro_s:.0f} s)", "",
         "**Same production as Part 2:** the same English narrator (Kokoro am_michael), the psychological-horror "
         "score and the existing locations. Every image prompt below repeats Lena's description and the visual style "
         "so the images stay consistent with Parts 1–2.", "",
         "**Two voices that are *not* the narrator.** The story never changes narrators. Two characters speak *inside* the "
         "story, and I recommend giving each a distinct, consistent voice so the audience feels the horror:", "",
         "- **ORCA**: a flat, calm, slightly synthetic voice, the same in every part.",
         "- **The transmission in Lena's voice** (s13): a woman's voice heard through the dish, with radio texture.", "",
         "If you prefer the narrator to read those lines, that also works; it's one setting.", "",
         "---", "", "## Cold open (before the CS Vault intro)", "", f"> {COLD}", "",
         "*Image: the s02 image. Music: a near-silent drone, then a single 3-2-1 pulse right before the logo. Hold 0.6 s "
         "before 'And she will wish she hadn't.'*", ""]
    for i, (sid, title, narr, vis, img, mus, sfx, sil, tr) in enumerate(S, 1):
        d = secs(narr, pauses(sil))
        o += [f"## Scene {i} ({sid}) · {title}  ·  about {d:.0f} s", "",
              "**Narration**", "", f"> {narr}", "",
              f"**Visual:** {vis}", "",
              "**Image prompt**" if not img.startswith("REUSE") else f"**Image:** {img}", ""]
        if not img.startswith("REUSE"):
            o += ["```", img, "```", ""]
        o += [f"**Music:** {mus}", "", f"**Sound effects:** {sfx}", "", f"**Silence and pauses:** {sil}", "",
              f"**Transition:** {tr}", "", "---", ""]
    o += ["## Ending card and outro", "", f"> {OUTRO}", "",
          "*Ending card: TO BE CONTINUED · PART 4 · THE OTHER LISTENER. The 2.5 s of silence after the last story line "
          "comes first, so the outro never steps on the cliffhanger.*", ""]
    n_new = sum(1 for s in S if not s[4].startswith("REUSE"))
    o += ["## Images to generate", "", f"**{n_new} new images** (s02–s14) plus one reused from Part 2 (s01). The cold "
          "open uses the s02 image. Send them 5 per message as before; I match them by content.", ""]
    p = Path(__file__).with_name("the-quiet-frequency-part-3.SCRIPT.md")
    p.write_text("\n".join(o), encoding="utf-8")
    print(f"story words {w_story} | story {total_story / 60:.2f} min | total {total / 60:.2f} min | new images {n_new}")
    for sid, title, narr, *_ in S:
        print(f"  {sid} {words(narr):4d} w  {title}")
