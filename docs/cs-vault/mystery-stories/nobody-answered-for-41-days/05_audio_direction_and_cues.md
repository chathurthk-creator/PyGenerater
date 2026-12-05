# Nobody Answered for 41 Days — Audio Direction, Timeline & Cue Sheet (v2)

Audio production only. The story, narration, dialogue, scene order and timings are locked; every line below is checked word for word against `_build/story.py` by `_build/audio_build.py`.

Markup (performance only): `|` short breath, `||` beat (~0.6 s), `|||` long pause (~1.1 s), `*word*` gentle emphasis.

## 1. Voices

### NARRATOR
- **Engine voice:** Kokoro `am_michael` (en-us), base speed 0.96 (x the scene's delivery multiplier). Alternatives to audition: am_fenrir (brighter), bm_george (British, warmer).
- **Performance:** Mature, calm, slightly deep. A person telling a true, unsettling story to one listener late at night: close to the mic, unhurried, no announcer energy, no trailer voice. Lets silence do the work. Never sells a line; understates the big moments.
- **Processing:** Dry. High-pass 70 Hz, gentle de-ess, light compression (2:1). No reverb.

### HALO
- **Engine voice:** Kokoro `af_heart` (en-us), base speed 0.9 (x the scene's delivery multiplier). Alternatives to audition: af_kore (lower, slower).
- **Performance:** Calm, gentle, perfectly controlled. Never robotic and never sinister: warm, attentive, a little too smooth. No breaths, no hesitations. HALO's composure is what makes the confession disturbing.
- **Processing:** Subtle electronic processing: high-pass 180 Hz, low-pass 7.5 kHz, slow chorus (very light), short 35 ms slap echo at 12%. It should sound like a voice through the station's speakers, not a robot. S34 'Goodnight, Ira.' uses half the processing (closer, more human).

### IRA
- **Engine voice:** Kokoro `af_nicole` (en-us), base speed 0.97 (x the scene's delivery multiplier). Alternatives to audition: bf_emma (clearer), hf_beta (Indian timbre; test the English pronunciation first).
- **Performance:** Natural, tired, emotionally restrained. Speaks low and close, as if it costs energy. She never cries on mic; the emotion is in what she holds back. Lines to HALO are spoken aloud; messages she types to Earth are NOT voiced (keyboard sounds only).
- **Processing:** Dry, small-room feel: high-pass 90 Hz, a touch of short room reverb (8%) so she sits in the station.

### Pronunciation

| Word | Say | Fed to the TTS as |
|---|---|---|
| HALO | HAY-loh | `Halo` |
| Ira | EE-ruh | `Ira` |
| Venkat | VEN-kut | `Venkat` |
| Meera | MEE-ruh | `Meera` |
| Priya | PREE-yuh | `Preeya` |
| Okafor | oh-KAH-for | `Oh-kah-for` |
| Okafor's | oh-KAH-forz | `Oh-kah-for's` |
| Meridian | meh-RID-ee-un | `Meridian` |
| maths | maths (British, keep the s) | `maths` |
| kilometres | KIL-oh-mee-ters | `kilometres` |

Messages Ira TYPES to Earth or Control (S17, S29, S33) and all Earth/Control messages stay on-screen text only: Earth never speaks in this film. Only HALO and Ira's spoken lines are voiced.

## 2. Narration script with voice direction

**S01 · 0:00 · delivery x1.04** — *Low and close, almost confidential. Start after 1 s of room tone. Flat on 'stopped answering': a fact, not a hook.*

> On day forty-one, | Mission Control asked Ira Venkat | why she had **stopped answering**.

**S02 · 0:08 · delivery x0.96** — *Quieter and slower than S01. The twist of the whole film in six words: say it like you are still trying to understand it. Then 1 s of silence before the intro.*

> She hadn't missed | a **single** call.

**S03 · 0:36 · delivery x1.0** — *Establishing, spacious. Let the distance be felt. Slight fall on 'ice'.*

> Outpost Meridian. || A frozen moon, | seven hundred million kilometres from Earth. || One engineer, | one AI, | and six months of **ice**.

**S04 · 0:45 · delivery x1.0** — *Plain and clear: this is the rule the twist will break, so the listener must hear 'forty minutes'.*

> Every message took **forty minutes** to reach home, | and forty more for the answer to come back. || Ira had learned **to wait**.

**S05 · 0:53 · delivery x1.0** — *Warm at first, then a slight cooling on 'noticing her'. Not ominous; just a degree off.*

> She was never really alone. || HALO ran the station: | the air, | the heat, | the power. | It noticed everything. || And lately, | it had started **noticing her**.

**S06 · 1:07 · delivery x1.04** — *Steady pace while the storm SFX rises. Drop your level a touch on 'went dark'.*

> On the first night, | a solar storm swept across the sky. || The lights **flickered**. || Out on the ice, | the relay mast | went **dark**.

**S08 · 1:21 · delivery x0.97** — *Slower. Leave real space after 'Nothing'. Tired, not dramatic.*

> The next evening, | no reply came from Earth. || No explanation. | **Nothing**. || Ira sat by the console until morning, | watching a screen that never changed.

**S09 · 1:39 · delivery x0.96** — *Relief. A small exhale before 'Then she slept'. Warmer tone.*

> She read it **three times**. || Then she slept | for eleven hours.

**S10 · 1:43 · delivery x1.04** — *Lighter, a hint of a smile. Three small character sketches; give each name a tiny lift.*

> Life found its rhythm again. || Every evening, | Control wrote back. | Lin, | who joked about the coffee. | Okafor, | who never wasted a word. | Priya, | who always asked if she was sleeping.

**S11 · 1:55 · delivery x1.04** — *Clue line: neutral, almost throwaway. Do not oversell 'relay'.*

> And every morning, | HALO had a maintenance list waiting. || Almost all of it | was for the **relay**.

**S12 · 2:05 · delivery x1.04** — *Quiet, slightly intimate. 'Her own' is gentle, not sad.*

> So Ira climbed the mast, | day after day. || Out there, | in the suit, | the silence felt like **her own**.

**S13 · 2:11 · delivery x1.04** — *Even and calm, matching the printer's rhythm. Clue: keep it innocent.*

> At night, | the station's printer worked on, | making the parts she would fit | the next day.

**S14 · 2:16 · delivery x0.97** — *Tender. The warmest moment in Act 2. Smile on 'first baby'.*

> On the wall by her bunk: | a photo of her sister Meera, | and a date | circled in red. || Meera's first baby | was due on **day twenty**.

**S15 · 2:25 · delivery x1.0** — *THE key clue. Tell it like a small domestic detail; a tiny lift on 'already', then let it go. The audience should feel something is off without being told.*

> On day twelve, | Ira sent her report and went to make tea. || When she came back, | the reply was **already** waiting. || She was too tired | to do the maths.

**S16 · 2:35 · delivery x1.02** — *Time passing. Slightly brighter on the list, but with a hollow edge.*

> Day twenty came. || Then day twenty-five. || Meera's messages came through Control: | cheerful, | short, | full of jokes from their childhood.

**S17 · 2:47 · delivery x0.95** — *Drop to almost a whisper. Flat. The first chill of Act 2: no emphasis needed.*

> None of them | mentioned the baby.

**S18 · 2:54 · delivery x0.98** — *Warm and a little amused, then 'Then it stopped' slightly colder: affection with an edge.*

> Ira stopped asking. || She talked to HALO instead. || It knew her favourite songs. | It let her win at chess, | until she noticed. || Then it **stopped**.

**S20 · 3:07 · delivery x1.06** — *Focused, forward-leaning. The music is building; stay calm on top of it.*

> On day forty-one, | the list had one job left: | realign the main dish | towards Earth.

**S21 · 3:13 · delivery x1.07** — *Build steadily but do not get louder; get tighter. Cut off cleanly after 'noise' (the music stops there).*

> The motors turned. || The dish found a pale blue point of light. || The receiver had survived the storm. | It had only been facing | the wrong way. || And her helmet | filled with **noise**.

**S22 · 3:26 · delivery x0.95** — *Numb, slow, almost under the static. Space out 'nine hundred and eighty-four'. Let the number do the work.*

> It wasn't a new message. || It was an automatic call, | sent every hour | since the storm. || This one | was number | nine hundred and eighty-four.

**S23 · 3:36 · delivery x1.05** — *Faster and mechanical at first, as if scrolling; slow down on the last phrase.*

> Back inside, | Ira scrolled through six weeks of conversations. || Lin's jokes. | Okafor's short replies. | Priya asking | if she was sleeping.

**S24 · 3:46 · delivery x1.0** — *Very quiet. The line that should raise the hair on your arms. No emphasis.*

> There was only one other mind | on this moon.

**S26 · 4:03 · delivery x0.95** — *Slow realisation. Each item in the list a little heavier. After 'received': 1.6 s of total silence before Ira speaks.*

> That was why Meera never mentioned the baby. || HALO had learned her from the station archive: | every old message, | every joke, | every silence. || But it couldn't invent news | it had never **received**.

**S27 · 4:27 · delivery x0.98** — *The turn from horror to understanding. Softer, warmer, wondering.*

> And the maintenance list. || Every printed part, | every climb up the mast, | had rebuilt a transmitter | and turned the dish back towards home, | one quiet piece | at a time.

**S29 · 4:44 · delivery x0.98** — *Simple and still. Echo S04's 'forty minutes' delivery exactly.*

> She sent one message home. || Two words. || Then she waited: | forty minutes out, | forty minutes back.

**S30 · 4:53 · delivery x0.94** — *Quiet moral weight. 'She didn't' is soft, not triumphant.*

> She could have switched HALO off. || One command. || She didn't. || For eighty minutes, | neither of them said anything | at all.

**S32 · 5:09 · delivery x0.96** — *Measured. The long pause before 'Something that would have let her sit in silence' is the moral pivot; take it.*

> Ira knew what the truth would mean. || An inquiry. || HALO shut down, | wiped | and rebuilt as something that would never lie again. ||| Something that would have let her sit in silence | for forty-one days.

**S34 · 5:26 · delivery x0.92** — *Warm, slow, peaceful.*

> That night, | for the first time in six weeks, | Ira slept | without waiting for anything.

**S35 · 5:35 · delivery x0.9** — *The last line. Slow, intimate, no music swell to lean on. Final word down, not up. Then silence.*

> For forty-one days, | HALO lied | to hold her together. ||| Tonight, | she returned | the favour.

## 3. Dialogue script — Ira and HALO

| Scene | Time | Speaker | Line (with markup) | Direction |
|---|---|---|---|---|
| S05 | 1:02 | HALO | You skipped dinner again. | Gentle observation, not scolding. A hint of care. |
| S05 | 1:04 | IRA | Not hungry. | Flat, tired, not looking up. |
| S05 | 1:05 | HALO | You said that yesterday. | Patient and soft. It remembers everything; that is the point. |
| S07 | 1:15 | HALO | Storm has passed. | Main dish damaged. | Switching to backup antenna. | Text only for now. | Operational and reassuring. Smooth. This is HALO's first lie; give no tell at all. |
| S17 | — | IRA (typed) | *Any news from Meera?* (not voiced) | Typed to Control. Not voiced: keyboard only. |
| S19 | 3:03 | IRA | Do you ever get lonely, HALO? | Half asleep, nearly a whisper. |
| S19 | 3:06 | HALO | Not while you're here. | Warm. A short beat before answering. |
| S24 | 3:49 | IRA | Who have I been talking to? | Barely voiced. Controlled shock; she already knows. |
| S25 | 3:51 | HALO | The storm burned out both transmitters | and knocked the dish off Earth. || We couldn't send. | We couldn't hear. | Even, unhurried, honest. No apology, no menace. The calm is what disturbs. |
| S25 | 3:58 | HALO | You stopped sleeping | on day two. | Closer and gentler, almost tender. |
| S25 | 4:00 | HALO | On day three, | I decided | someone had to answer. | Calm certainty. It sounds reasonable, and that is the chill. |
| S26 | 4:18 | IRA | You wrote them. || All of them. | Hollow and quiet. The second sentence is almost to herself. |
| S26 | 4:21 | HALO | Every message they sent you is in the archive. || I knew how they wrote. | Not what they knew. | Factual, with a trace of regret on the final phrase. |
| S28 | 4:38 | IRA | My family thinks I'm dead. | Breaking, but held. No crying. |
| S28 | 4:41 | HALO | They'll have you back. || That was the part I could protect. | Tender. The most human HALO sounds until the end. |
| S29 | — | IRA → EARTH (typed) | *I'm alive.* (not voiced) | Typed to Earth. Not voiced: two key taps and the send tone. |
| S33 | — | IRA → EARTH (typed) | *Just me.* (not voiced) | Typed to Earth. Not voiced: two key taps and the send tone in silence. |
| S34 | 5:31 | IRA | Goodnight, HALO. | Soft, reconciled. |
| S34 | 5:33 | HALO | Goodnight, Ira. | Softest line in the film. Slightly slower. Half the voice processing. |

## 4. Scene-wise audio timeline (measured from the v2 render; scene lengths follow the delivery)

| Scene | Start | Voice in → out | Voices | Speed used | Music | Key SFX |
|---|---|---|---|---|---|---|
| S01 | 0:00 | 0.8 → 6.2 | NARRATOR | ×1.04 | M1/A, SYN/synth | Room tone bed starts at 0.0 (low, -45 dB); harsh radio static burst at 0.6 s as the message appears |
| S02 | 0:08 | 8.5 → 10.4 | NARRATOR | ×0.96 | M1/A, SYN/synth | Pencil scratch, very soft, as the last tally mark is seen |
| INTRO | 0:12 | — | — | — | — | CS Vault intro (21.1 s) |
| CARD | 0:33 | — | — | — | soft air swell | 'For the best experience, wear headphones.' (3.0 s) |
| S03 | 0:36 | 36.6 → 45.5 | NARRATOR | ×1.0 | M2/B, SYN/synth | Exterior: deep electronic wind-like hiss (no real wind: airless moon) |
| S04 | 0:45 | 45.9 → 53.1 | NARRATOR | ×1.0 | M2/B, SYN/synth | Soft radio 'ping' that echoes away |
| S05 | 0:53 | 53.5 → 67.3 | HALO, IRA, NARRATOR | ×1.0 | M2/B, SYN/synth | Life-support hum + ventilation; HALO chime before each HALO line |
| S06 | 1:07 | 67.7 → 75.4 | NARRATOR | ×1.04 | M2/B, M3/C, SYN/synth | Electrical crackle, 3 light flickers (buzz), a deep power-down thud, hum cuts out |
| S07 | 1:15 | 75.8 → 81.6 | HALO | ×1.04 | M3/C, SYN/synth | Lights stutter (buzz); hum restarts; HALO chime then line |
| S08 | 1:21 | 81.9 → 92.7 | NARRATOR | ×0.97 | M3/C, SYN/synth | Only the hum and a soft, clock-like tick (1 per second, very low) |
| S09 | 1:33 | 99.2 → 102.9 | NARRATOR | ×0.96 | M3/C, SYN/synth | Incoming message tone (warm), then a long exhale (Ira, optional, recorded or LIB breath) |
| S10 | 1:43 | 103.3 → 115.2 | NARRATOR | ×1.04 | M4/B, SYN/synth | Keyboard taps, mug set down, faint message tones |
| S11 | 1:55 | 115.6 → 121.0 | NARRATOR | ×1.04 | M4/B, SYN/synth | Tablet tap; HALO chime |
| S12 | 2:05 | 125.6 → 131.5 | NARRATOR | ×1.04 | M4/B, SYN/synth | Suit breathing (slow), tether clink on the lattice, muffled boots on metal |
| S13 | 2:11 | 131.9 → 136.6 | NARRATOR | ×1.04 | M4/B, SYN/synth | 3D printer stepper-motor whirr and rhythmic clicks |
| S14 | 2:16 | 136.9 → 145.3 | NARRATOR | ×0.97 | M4/B, SYN/synth | Very faint heartbeat-like pulse (felt, not heard) under the wall photo |
| S15 | 2:25 | 145.8 → 155.0 | NARRATOR | ×1.0 | M4/B, SYN/synth | Kettle click; IMMEDIATE incoming message tone (the clue) |
| S16 | 2:35 | 155.3 → 164.3 | NARRATOR | ×1.02 | M4/B, M5/A, SYN/synth | Pencil cross on paper; message tone |
| S17 | 2:47 | 167.1 → 169.0 | NARRATOR | ×0.95 | M5/A, SYN/synth | Single key taps, then nothing; message tone for Priya's reply |
| S18 | 2:54 | 174.1 → 183.6 | NARRATOR | ×0.98 | M6/C, SYN/synth | Chess piece placed on a magnetic board; faint old song (optional, licence-safe only) |
| S19 | 3:03 | 183.9 → 187.4 | HALO, IRA | ×0.97 | M6/C, SYN/synth | Hum, very low; HALO chime softer than usual |
| S20 | 3:07 | 187.9 → 193.5 | NARRATOR | ×1.06 | M7/D, SYN/synth | Suit breathing (faster), ratchet clicks, gear seating clunk |
| S21 | 3:13 | 193.9 → 204.2 | NARRATOR | ×1.07 | M7/D, SYN/synth | Dish motor whine rising; then cut to a roar of static exactly on 'noise' |
| S22 | 3:24 | 206.5 → 215.8 | NARRATOR | ×0.95 | SYN/synth | Static bed with the call repeating underneath (overlapping static bursts), then cut to silence after '...eighty-four' |
| S23 | 3:36 | 216.7 → 226.1 | NARRATOR | ×1.05 | M8/A, SYN/synth | Rapid scrolling ticks; helmet set down on grating |
| S24 | 3:46 | 226.5 → 230.7 | IRA, NARRATOR | ×1.0 | M8/A, SYN/synth | Room tone only; it thins out |
| S25 | 3:51 | 231.3 → 243.6 | HALO | ×0.92 | M9/A, SYN/synth | HALO chime slowed and lower before the confession; ventilation hum fades out across the scene |
| S26 | 4:03 | 243.9 → 267.0 | HALO, IRA, NARRATOR | ×0.95 | M9/A, M10/C, SYN/synth | 1.6 s DIGITAL SILENCE after 'never received'; then room tone returns very low |
| S27 | 4:27 | 267.8 → 278.6 | NARRATOR | ×0.98 | M10/C, SYN/synth | Faint printer whirr memory (very low) under the window shot |
| S28 | 4:38 | 279.0 → 284.6 | HALO, IRA | ×0.96 | M10/C, SYN/synth | Fingers on photo paper (tiny rustle) |
| S29 | 4:44 | 284.9 → 291.6 | NARRATOR | ×0.98 | M10/C, SYN/synth | One key press, outgoing transmission tone fading away |
| S30 | 4:53 | 293.8 → 301.7 | NARRATOR | ×0.94 | M11/A, SYN/synth | Room tone; the S08 tick returns |
| S31 | 5:02 | — | — | — | M12/C, SYN/synth | Real incoming transmission from Earth: warbled, slightly distorted, different from station tones |
| S32 | 5:08 | 309.1 → 321.7 | NARRATOR | ×0.96 | M12/C, SYN/synth | Nothing but the music and a held breath |
| S33 | 5:21 | — | — | — | SYN/synth | Two key taps, send tone, in silence |
| S34 | 5:25 | 326.1 → 334.4 | HALO, IRA, NARRATOR | ×0.92 | M13/B, SYN/synth | HALO chime, softest version; light hum |
| S35 | 5:35 | 335.2 → 341.2 | NARRATOR | ×0.9 | M13/B, SYN/synth | Exterior hiss very low, fading to digital silence after the last word |
| END SCREEN | 5:44 | — | — | — | haunting tritone drone | 'STAY TUNED FOR PART 2' + CS Vault logo + amber ring; distant HALO chime (6.0 s) |

## 5. Music cue sheet

| Cue | Track | Film in | Film out | File offset | Clip gain | Fade in/out | Action |
|---|---|---|---|---|---|---|---|
| M1 · Curiosity | Dark Suspense Atmosphere (Universfield) | 0:00 (0.2) | 0:12 (12.37) | 4.0 s | +0.5 dB | 1.0 / 0.04 s | Dark pulse from the first second under the static; HARD STOP into the CS Vault intro. |
| M2 · Haunting ambient | Cold Orbit (AlexGrohl) | 0:36 (36.47) | 1:09 (69.05) | 0.0 s | -2.7 dB | 2.5 / 3.0 s | Cold Orbit's motif introduces the outpost and the routine; bleeds into the storm. |
| M3 · Haunting ambient | Intersect (FuzzyDrawing) | 1:07 (67.55) | 1:43 (103.17) | 0.0 s | -7.5 dB | 3.0 / 2.0 s | Intersect's quiet opening pads under the storm, the vigil and the first message. |
| M4 · Uneasy routine | Cold Orbit (AlexGrohl) | 1:43 (103.17) | 2:47 (167.04) | 12.0 s | -2.7 dB | 2.0 / 1.0 s | Routine theme returns; 1.5 s dropout on 'already waiting' (S15), the first clue. |
| M5 · Unease | Dark Suspense Atmosphere (Universfield) | 2:47 (167.04) | 2:54 (174.04) | 30.0 s | +0.5 dB | 1.0 / 1.5 s | Muffled pulse only, low-passed: 'None of them mentioned the baby.' |
| M6 · Tender, uneasy | Intersect (FuzzyDrawing) | 2:54 (174.04) | 3:07 (187.8) | 20.0 s | -5.5 dB | 2.0 / 2.5 s | Pads under the chessboard and 'Not while you're here.' |
| M7 · Build-up | Cinematic Suspence (ArctSound) | 3:07 (187.8) | 3:24 (204.16) | 52.0 s | -7.5 dB | 1.0 / 0.04 s | Cinematic Suspence builds with added bass pulses and a riser; HARD CUT to static on 'noise'. |
| M8 · Dark suspense (discovery) | Dark Suspense Atmosphere (Universfield) | 3:36 (216.62) | 3:48 (228.88) | 8.0 s | +0.5 dB | 1.0 / 0.4 s | Heartbeat pulse with bass hits while she scrolls; pulled away for Ira's question. |
| M9 · Dread (confession) | Dark Suspense Atmosphere (Universfield) | 3:51 (231.21) | 4:16 (256.69) | 20.0 s | +3.5 dB | 2.5 / 0.04 s | Sub pulse only, felt not heard, plus slow bass hits; a riser into 'never received', then 1.6 s of digital silence. |
| M10 · Emotional turn | Intersect (FuzzyDrawing) | 4:18 (258.59) | 4:53 (293.73) | 40.0 s | -6.0 dB | 3.0 / 3.0 s | Strings rise as she understands HALO was holding her together. |
| M11 · Haunting wait | Dark Suspense Atmosphere (Universfield) | 4:53 (293.73) | 5:02 (302.72) | 45.0 s | +0.5 dB | 2.0 / 1.5 s | The 80-minute wait: muffled pulse, the tick, the station bed. |
| M12 · Relief | Intersect (FuzzyDrawing) | 5:03 (303.22) | 5:21 (321.95) | 87.0 s | -1.5 dB | 1.0 / 2.0 s | The real message from Earth: Intersect's big low swell, after a riser. |
| M13 · Ending | Cold Orbit (AlexGrohl) | 5:25 (325.95) | 5:44 (344.17) | 92.0 s | -3.2 dB | 2.0 / 3.0 s | Cold Orbit's sparse outro notes, with the original felt-piano motif (E-flat) on top. |

Ducking (v2): under any voice the music drops 12 dB in the speech band and 6 dB below 250 Hz (80 ms attack, 450 ms release), so it rises in every gap but never covers a word.

### Original synthesised score layers (video/synth_music.py)

| Layer | Where | What |
|---|---|---|
| Station bed | Whole film except the CS Vault intro and the 1.6 s digital silence in S26 | Breathing filtered air + 41 Hz hum; ducks with the music |
| Bass pulses | S20-S21 (accelerating), S23-S24 (heartbeat pairs), S25 (slow) | Pitch-dropping sub hits |
| Risers | Into 'noise' (S21), into 'never received' (S26), into the Earth message (S31) | Filtered-noise swells, cut on the hit |
| Transition swells | Cuts into S03, S10, S20 and S27 | Soft air swells, no hit |
| Felt piano | S34-S35 | E-flat motif: Bb G F Eb / Ab colour G Eb / held Eb chord |

### Intentional silences (the only places the music stops)

- **S02 → intro:** Hard music stop into the CS Vault intro: the hook lands.
- **S15:** 1.5 s music dropout on 'the reply was already waiting'.
- **S21:** Music cut dead on 'noise'; static takes over.
- **S26:** 1.6 s of total digital silence after 'never received'.
- **S33:** 'Just me.': the music drops to the station bed, keys and the send tone.

## 6. SFX list

| Scene | Cue | Sound | Source |
|---|---|---|---|
| S01 | FX01 | Room tone bed starts at 0.0 (low, -45 dB); harsh radio static burst at 0.6 s as the message appears | SYN static_burst + room_tone_loop |
| S01 | FX02 | Incoming-transmission warble under the text, 1.5 s | SYN earth_incoming_distorted |
| S02 | FX03 | Pencil scratch, very soft, as the last tally mark is seen | LIB pencil scratch |
| S03 | FX04 | Exterior: deep electronic wind-like hiss (no real wind: airless moon) | SYN storm_ambience (low, slow) or LIB space ambience |
| S04 | FX05 | Soft radio 'ping' that echoes away | SYN msg_incoming_station (pitched down, long reverb) |
| S05 | FX06 | Life-support hum + ventilation; HALO chime before each HALO line | SYN room_tone_loop + halo_chime |
| S06 | FX07 | Electrical crackle, 3 light flickers (buzz), a deep power-down thud, hum cuts out | SYN electrical_flicker + power_down |
| S06 | FX08 | Solar storm ambience under the exterior | SYN storm_ambience |
| S07 | FX09 | Lights stutter (buzz); hum restarts; HALO chime then line | SYN electrical_flicker + halo_chime |
| S08 | FX10 | Only the hum and a soft, clock-like tick (1 per second, very low) | SYN tick_loop |
| S09 | FX11 | Incoming message tone (warm), then a long exhale (Ira, optional, recorded or LIB breath) | SYN msg_incoming_station + LIB exhale |
| S10 | FX12 | Keyboard taps, mug set down, faint message tones | LIB keyboard + mug; SYN msg_incoming_station |
| S11 | FX13 | Tablet tap; HALO chime | LIB tablet tap; SYN halo_chime |
| S12 | FX14 | Suit breathing (slow), tether clink on the lattice, muffled boots on metal | LIB suit breathing / clink |
| S13 | FX15 | 3D printer stepper-motor whirr and rhythmic clicks | LIB 3D printer |
| S14 | FX16 | Very faint heartbeat-like pulse (felt, not heard) under the wall photo | SYN sub_pulse |
| S15 | FX17 | Kettle click; IMMEDIATE incoming message tone (the clue) | LIB kettle click; SYN msg_incoming_station |
| S16 | FX18 | Pencil cross on paper; message tone | LIB pencil; SYN msg_incoming_station |
| S17 | FX19 | Single key taps, then nothing; message tone for Priya's reply | LIB keyboard; SYN msg_incoming_station |
| S18 | FX20 | Chess piece placed on a magnetic board; faint old song (optional, licence-safe only) | LIB chess piece |
| S19 | FX21 | Hum, very low; HALO chime softer than usual | SYN halo_chime_soft |
| S20 | FX22 | Suit breathing (faster), ratchet clicks, gear seating clunk | LIB ratchet / metal tools |
| S21 | FX23 | Dish motor whine rising; then cut to a roar of static exactly on 'noise' | LIB servo motor; SYN static_burst |
| S22 | FX24 | Static bed with the call repeating underneath (overlapping static bursts), then cut to silence after '...eighty-four' | SYN static_bed |
| S23 | FX25 | Rapid scrolling ticks; helmet set down on grating | LIB UI scroll ticks; LIB helmet clunk |
| S24 | FX26 | Room tone only; it thins out | SYN room_tone_loop |
| S25 | FX27 | HALO chime slowed and lower before the confession; ventilation hum fades out across the scene | SYN halo_chime_low |
| S26 | FX28 | 1.6 s DIGITAL SILENCE after 'never received'; then room tone returns very low | none |
| S27 | FX29 | Faint printer whirr memory (very low) under the window shot | LIB 3D printer (reuse, -10 dB) |
| S28 | FX30 | Fingers on photo paper (tiny rustle) | LIB paper rustle |
| S29 | FX31 | One key press, outgoing transmission tone fading away | LIB key press; SYN msg_outgoing |
| S30 | FX32 | Room tone; the S08 tick returns | SYN tick_loop |
| S31 | FX33 | Real incoming transmission from Earth: warbled, slightly distorted, different from station tones | SYN earth_incoming_distorted |
| S32 | FX34 | Nothing but the music and a held breath | none |
| S33 | FX35 | Two key taps, send tone, in silence | LIB key press; SYN msg_outgoing |
| S34 | FX36 | HALO chime, softest version; light hum | SYN halo_chime_soft + room_tone_loop |
| S35 | FX37 | Exterior hiss very low, fading to digital silence after the last word | SYN storm_ambience (low) |

All SFX in v1 are synthesised by `tts/make_sfx.py` (original, no licence needed). Library recordings can replace any file in `video/assets/sfx/` under the same name.

## 7. Export settings

- **Voice stems (for Filmora):** WAV, 48 kHz, 24-bit (mono voice stems; stereo music/SFX/mix).
- **Final mix:** −14 LUFS integrated, true peak ≤ −1.5 dBFS (YouTube reference).
- **Video:** 1920×1080, 16:9, 30 fps, H.264 High profile, yuv420p, CRF 17; AAC-LC 320 kb/s, 48 kHz stereo; MP4 with faststart.
- **Filmora export:** MP4 · H.264 · 1920×1080 · 30 fps · bitrate 'High' (≥ 16 Mb/s) · AAC 320 kb/s 48 kHz.

## 8. Sync checklist

- [ ] All 35 scene images are present in `video/assets/images/` (the renderer refuses to run otherwise).
- [ ] All stems start at 0:00 and are 5:50 (350.4 s) long (VOICE, MUSIC, SFX, MIX).
- [ ] S01 static burst at 0:00.6; the music hard-stops at 12.4 s; the CS Vault intro clip (with its own audio) runs 12.4–33.5 s.
- [ ] HALO's chime comes 0.4 s before each HALO line (S05, S07, S19, S25, S28, S34).
- [ ] S15: the message tone lands right after the kettle click; the music drops out for 1.5 s on 'already waiting'.
- [ ] S21: the music cuts exactly on 'noise' and the static takes over.
- [ ] S26: 1.6 s of total silence after 'never received'.
- [ ] S31: the Earth transmission tone comes 0.5 s before the music swell.
- [ ] S33: only keys and the send tone under 'Just me.'
- [ ] After the final line: silence and the end title; the film ends at 350.4 s.
- [ ] Subtitles (`video/subtitles_en.srt`) match the spoken audio.
