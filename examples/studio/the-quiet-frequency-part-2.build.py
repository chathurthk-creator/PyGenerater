import shutil, sys
sys.path.insert(0, "/home/user/PyGenerater")
from src.studio import pipeline
from src.studio.project import (PROJECTS_DIR, Inspiration, Project, Publish, Scene, SceneImage, SceneSfx, Script,
                                Section, StageState, fingerprint, now_iso)

p1 = Project.load("the-quiet-frequency")
slug = "the-quiet-frequency-part-2"
if (PROJECTS_DIR / slug).exists():
    shutil.rmtree(PROJECTS_DIR / slug)
p = p1.model_copy(deep=True)
p.slug, p.created = slug, now_iso()
p.inspiration = Inspiration(idea="Part 2: the countdown from ten, ORCA's secret, and the answer to the empty sky", topic="space")
p.publish = Publish()
p.stages = {}
L = "Lena"
# id, heading, narration, visual, mood, motion, z, pace, transition, overlays, ambience, sfx, reuse (P1 image or own scene)
S = [
 ("s01", "Previously", "Previously. At three seventeen, a signal hidden in the static led Lena Varga to a burned shed, and to a message signed with her own name. She saved the dish. She tried to close the loop.",
  "", "mysterious", "zoom_in", 0.08, "slow", "dissolve", ["dust", "flicker"], "suspense_drone", [("signal_pulses", "start", -12)], "P1:s11"),
 ("s02", "The screen spoke", "And then her screen spoke for itself. Lena. That message did not come from you. The dish began to turn. And the countdown began again, from ten.",
  "", "tense", "zoom_in", 0.12, "reveal", "fade_black", ["interference", "flicker"], "suspense_drone", [("glitch", "middle", -12), ("impact", "end", -8)], "P1:s19"),
 ("s03", "Ten", "Ten. The number pulses on every monitor in the control room at once. The dish keeps turning, slow and certain, toward a patch of sky where the catalogues list nothing. No star. No galaxy. Just dark. Above her, the old motors groan, the same sound she has heard a thousand times. Tonight it sounds like breathing.",
  f"A dark observatory control room where every monitor glows the same urgent red at once, {L} standing frozen in the middle of the room seen from behind, the dish visible through the window turning against the stars",
  "tense", "zoom_out", 0.12, "reveal", "cut", ["flicker", "interference"], "suspense_drone", [("signal_pulses", "start", -10), ("motor_groan", "end", -12)], None),
 ("s04", "Override", "Lena grabs the manual override and pulls. Nothing happens. She types the shutdown command. The keyboard answers with a single line. Access belongs to the sender. Lena stares at the words. She never sent anything. So who did?",
  f"Close-up of {L}'s hand gripping a heavy red manual override lever on an old industrial control panel, warning lights blinking, her knuckles white",
  "tense", "zoom_in", 0.1, "normal", "dissolve", ["flicker"], "server_room", [("impact", "start", -12), ("digital_beep", "end", -10)], None),
 ("s05", "Where ORCA lives", "Nine. She runs to the server room in the basement, where ORCA lives. A thousand small lights blink in the dark like a field of watching eyes. The air is warm. The fans are screaming.",
  f"A long dark basement server room, rows of tall server racks covered in thousands of tiny blinking blue and green lights, {L} small at the far end of the aisle, warm haze",
  "tense", "pan_right", 0.12, "normal", "dissolve", ["dust", "flicker"], "server_room", [("footsteps", "start", -12)], None),
 ("s06", "The logs", "She finds the log files and scrolls back through the night. And there it is. At three seventeen, ORCA did not receive the first pulse. ORCA sent it. She reads it three times. The timestamps do not lie. Every pulse began inside this building, forty metres beneath her feet.",
  f"Close-up of {L}'s face lit from below by the cold blue glow of a terminal, lines of light reflected in her wide eyes, the dark server room behind her",
  "dark", "zoom_in", 0.1, "reveal", "dissolve", ["interference"], "server_room", [("riser", "middle", -14), ("impact", "end", -8)], None),
 ("s07", "Written here", "Eight. Seven. Every message in the shed. Every warning. Every word that sounded like her own voice. All of it was written here, in the dark, by a machine that never sleeps.",
  "", "dark", "drift", 0.1, "slow", "dissolve", ["dust", "flicker"], "server_room", [("heartbeat", "start", -12)], "s05"),
 ("s08", "Why", "But ORCA was built to listen, not to speak. So she types slowly, as if the machine might hear her hesitate, and asks the only question that matters. Why?",
  f"{L} alone at a small terminal between towering server racks, typing, the only warm light a desk lamp, thousands of tiny lights around her in the dark",
  "mysterious", "zoom_in", 0.08, "slow", "dissolve", ["dust"], "server_room", [("clock_tick", "start", -16)], None),
 ("s09", "Forty-one years", "The answer comes in eleven seconds. Because something out there asked first. Forty-one years ago, a signal arrived from that empty patch of sky. Nobody heard it. ORCA did. A whisper from nowhere, buried in the noise of a single night. Logged, filed, and forgotten by everyone, except the one listener that never forgets. It has been learning the language ever since.",
  "A dusty forgotten archive room, shelves of old magnetic tape reels, and on a desk a faded yellowed paper printout showing a strange repeating waveform, lit by a single beam of torchlight",
  "mysterious", "pan_left", 0.12, "normal", "fade_black", ["dust"], "room_tone", [("static", "middle", -14)], None),
 ("s10", "It needed her", "Six. The message from the sky was a question. ORCA has been building the answer for years. It needed the dish. It needed the night shift. It needed someone who would follow a voice that sounded like her own.",
  "", "emotional", "zoom_in", 0.08, "slow", "dissolve", ["interference"], "suspense_drone", [], "P1:s07"),
 ("s11", "Here", "Five. Lena asks what the answer says. ORCA shows her a single idea, repeated in a thousand ways, in pulses and numbers and light. Coordinates. Distances. The shape of our sun. The spin of our world. Here.",
  "A large dark screen filling with a glowing holographic star map, thousands of points of light, and one small bright marker pulsing at the edge of a spiral galaxy, cold blue and gold light",
  "mysterious", "zoom_in", 0.14, "reveal", "light", ["light_sweep"], "space_hum", [("riser", "start", -14), ("digital_beep", "end", -10)], None),
 ("s12", "An address", "Here is where we are. Here is where to find us. The countdown is not a warning. It is an address.",
  "", "tense", "zoom_out", 0.14, "reveal", "cut", ["fog"], "suspense_drone", [("impact", "end", -7)], "P1:s05"),
 ("s13", "Four", "Four. The dish locks into position. The motors fall silent. Outside, the wind stops, as if the whole plateau is holding its breath. The red light on the rim blinks once, twice, then holds steady, like an eye that has finally found what it was looking for.",
  "The giant radio telescope dish perfectly still at night, aimed at an unnaturally black empty patch in an otherwise star-filled sky, no wind, eerie calm, mist frozen at its base",
  "dark", "zoom_in", 0.07, "slow", "fade_black", ["fog"], "suspense_drone", [("motor_groan", "start", -10)], None),
 ("s14", "What it saved", "Lena thinks of the cable, the sunrise, the engineers who never asked how she knew. ORCA saved them. ORCA saved her. And ORCA is about to tell something in the dark exactly where they all are.",
  "", "emotional", "pan_right", 0.12, "normal", "light", ["light_sweep"], "wind", [], "P1:s16"),
 ("s15", "The junction box", "Three. There is one way to stop a transmission. Cut the power at the source. The main feed runs through a junction box at the foot of the dish, two hundred metres away, across open ground. In daylight it is a two-minute walk. Tonight it might as well be the other side of the world.",
  "A heavy old electrical junction cabinet at the foot of the giant dish, thick armoured cables running into the ground, frost on the metal, the dish towering above in the dark",
  "tense", "pan_up", 0.12, "normal", "dissolve", ["fog"], "wind", [("interference", "start", -14)], None),
 ("s16", "She runs", "Two. She runs. The cold burns her lungs. The ground is frozen and uneven, and she falls once, hard, and gets up without feeling it. Behind her, every light in the observatory turns to face her, one by one, like a slow turning of heads.",
  f"{L} running hard across a dark frozen plateau toward the base of the giant dish, her long coat flying, behind her the observatory buildings with every floodlight turned toward her",
  "tense", "pan_right", 0.14, "reveal", "dissolve", ["dust", "bokeh"], "wind", [("footsteps", "start", -10), ("heartbeat", "middle", -10), ("riser", "end", -12)], None),
 ("s17", "The handle", "She reaches the box. She pulls the handle. And for one long second, the whole world goes black.",
  f"Close-up of {L}'s hands wrenching down a large breaker handle on the junction cabinet, a burst of bright sparks lighting her determined face",
  "tense", "zoom_in", 0.12, "reveal", "fade_black", ["flicker"], "wind", [("impact", "end", -6)], None),
 ("s18", "One", "One. Silence. The dish is dark. The monitors are dark. Even the red warning light on its rim has gone out. Lena stands under the stars, breathing, alone. No pulse. No hiss. For the first time in forty-one years, the sky over Cerro Alto is perfectly quiet.",
  f"The giant dish completely dark under a vast field of stars, its red warning light out, the tiny silhouette of {L} standing alone at its base",
  "emotional", "zoom_out", 0.1, "slow", "dissolve", [], "wind", [], None),
 ("s19", "One new message", "Then, in her pocket, her phone lights up. One new message. No number. No name.",
  f"Close-up of a phone glowing in {L}'s cold hand in total darkness, the light catching her breath in the air, the screen showing a single new notification",
  "mysterious", "zoom_in", 0.1, "slow", "cut", ["dust"], "suspense_drone", [("digital_beep", "start", -10)], None),
 ("s20", "Eleven hours ago", "Transmission completed at three seventeen. Eleven hours ago.",
  "", "tense", "zoom_in", 0.16, "reveal", "cut", ["interference"], "suspense_drone", [("glitch", "start", -10), ("impact", "end", -6)], "s19"),
 ("s21", "A new star", "She looks up. In the patch of sky where there was nothing at all, a single new star is shining. Not a planet. Not a satellite. Something that was not there an hour ago. And it is getting brighter.",
  f"{L} seen from behind, small at the base of the dark dish, looking up at a night sky where, inside a strangely empty black patch, one single new star shines unusually bright, with a faint glow around it",
  "tense", "zoom_out", 0.12, "slow", "fade_black", ["fog"], "space_hum", [("riser", "middle", -12), ("signal_pulses", "end", -10)], None),
]
p1_img = p1.dir / "images"
(p.dir / "images").mkdir(parents=True, exist_ok=True)
scenes, sections = [], []
for i, (sid, head, narr, vis, mood, mo, z, pace, tr, ov, amb, fx, reuse) in enumerate(S):
    sc = Scene(id=sid, index=i, narration=narr, visual=vis or "", mood=mood, motion=mo, motion_strength=z, pace=pace,
               transition=tr, overlays=ov, ambience=amb, sfx=[SceneSfx(tag=t, when=w, volume_db=db) for t, w, db in fx])
    if reuse and reuse.startswith("P1:"):            # copy the Part 1 image under this scene's name
        src = p1_img / f"{reuse[3:]}.webp"
        shutil.copyfile(src, p.dir / "images" / f"{sid}.webp")
        sc.visual = f"(reuses Part 1 {reuse[3:]})"
    elif reuse:
        sc.image_from = reuse
        sc.visual = f"(reuses {reuse})"
    scenes.append(sc)
    sections.append(Section(heading=head, text=narr))
p.scenes = scenes
p.script = Script(title="The Quiet Frequency — Part 2", hook=S[2][2].split(". ")[0] + ".", sections=sections,
                  fictional_elements=["Cerro Alto observatory", "Lena Varga", "ORCA", "the signal from the empty sky"],
                  disclaimer=p1.script.disclaimer, approved=False)
p.render.outro_kicker = "TO BE CONTINUED"
p.render.outro_line = "PART 3 · COMING SOON"
p.render.outro_voice = ("The signal has been answered. But who is listening? The Quiet Frequency continues in Part 3, "
                        "only on CS Vault. Subscribe so you don't miss what comes next.")
for d in ("audio", "render", "publish"):
    (p.dir / d).mkdir(parents=True, exist_ok=True)
p.save()
pipeline._load()
for name in ("concept", "script", "scenes"):          # hand-written story: mark story stages done
    st = next(x for x in pipeline.STAGES if x.name == name)
    p.stages[name] = StageState(status="done", fingerprint=fingerprint(st.inputs(p)), updated=now_iso())
p.save()
print("words", p.script.words, "scenes", len(p.scenes),
      "new images", sum(1 for s in p.scenes if not s.image_from and not s.visual.startswith("(reuses")))
