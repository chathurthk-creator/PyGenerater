# CS Vault · Inside the Quiet Mind — 2D animation production strategy

*Research and strategy report. There is no script, no final assets and no video yet.*

**How to read this report:**
- **[Verified]** marks facts checked against official documentation or the original research (sources at the end).
- **[Recommendation]** marks my judgement.
- **[To verify]** marks something that must be checked before we use it.

---

## Summary: the recommendation in one page

**Approach:** Coded *limited animation*. A small library of original SVG character rigs, backgrounds and motion
components, animated in **Remotion** (React), timed automatically to **your recorded narration**, and finished with our
existing Python audio and QC pipeline and **FFmpeg**.

**The visual style, "Lamplight Cutout":** flat, paper-like 2D shapes lit like a film set, with warm amber lamplight,
navy shadows and soft grain, plus one recurring **blue signal line** for insights. It carries the cinematic identity of
The Quiet Frequency into animation, and it is a style that code can produce cleanly and consistently.

**Tools:**

| Tool | Purpose | Cost |
|---|---|---|
| Remotion | Animation and assembly | Free if your team is 3 people or fewer, then a paid Company License |
| Inkscape | Drawing and adjusting SVG parts | Free, open source |
| Audacity | Recording | Free, open source |
| Whisper (local) | Timing the narration and subtitles | Free, open source |
| Rhubarb Lip Sync | Mouth shapes from the recording | Free, open source |
| FFmpeg | Audio processing and final video operations | Free, open source |
| Our existing Python pipeline | Audio mix and QC | Already built |

**What to avoid:**
- subscription animation suites (After Effects, Character Animator)
- template character apps that look generic
- AI video generators
- frame-by-frame drawing tools, for now

**What to build first:** one 20–25 second **prototype scene** (section 6), before any full video.

**Long term:** each new video reuses about 70–80% of the system. Characters, rooms, motion, cards, subtitles, audio and
QC are reused; only the story, metaphor and a few props are new. That lets you publish a 9–11 minute video every 1–2
weeks without the quality dropping.

---

## 1. Research check for the first video

The topic is *"Why You Replay Conversations Long After They End."* These are research directions, checked for what
they actually show and whether each belongs in the video.

| Concept | What it shows | Belongs? | Limits we must state |
|---|---|---|---|
| **The liking gap** **[Verified]** Boothby, Cooney, Sandstrom & Clark (2018), *Psychological Science* 29(11), 1742–1756 | After conversations, people underestimate how much their partner liked them and enjoyed the conversation. Found with lab strangers, first-year dorm-mates and adults at a workshop. It held for conversations of 2 to 45 minutes and, in the dorm study, persisted for months. A 2020 replication found it again. | **Yes. This is the core.** | Mostly new acquaintances, and mostly Western and UK student samples. It doesn't tell us about close friends, conflicts or every culture. Negative thoughts about the conversation predicted the gap, which links directly to replaying. |
| **The spotlight effect** **[Verified design]** Gilovich, Medvec & Savitsky (2000), *JPSP* 78(2), 211–222 | People overestimate how much others notice their appearance and actions. In the T-shirt studies, wearers expected roughly half of observers to notice, and far fewer did. The effect also appeared with flattering shirts, and it shrank after a short delay. | **Yes, supporting**: "they noticed less than you think." | **[To verify]** the exact percentages in the original paper; secondary sources quote about 50% expected and about 20–25% actual. |
| **Post-event processing** **[Verified]** Clark & Wells (1995) model; review by Brozovich & Heimberg (2008), *Clinical Psychology Review* 28(6) | The research name for replaying and reconstructing a social situation afterwards. Mostly studied in social anxiety, where it is more intense and more negative. | **Yes, carefully**: it names the experience. | It is studied mainly in clinical and anxiety research. We present replaying as a common human experience and mention that, when it is frequent and distressing, it can be part of social anxiety and support is available, **without diagnosing anyone**. **[To verify]** non-clinical studies before scripting. |
| **The beautiful mess effect** Bruk, Scholl & Bless (2018) | Others judge our moments of vulnerability more kindly than we judge them ourselves. | **Optional or later** | The design and details are debated in secondary sources, and there is counter-evidence (Gibson et al., 2018). Better for its own future video. |
| **The illusion of transparency** Gilovich, Savitsky & Medvec (1998) | We overestimate how much our inner feelings show to others. | **Possible** | **[To verify]** before use. |

**Alternative explanations** (the "It isn't always that" segment; each needs a source at script stage):
1. **Learning:** sometimes we replay to improve next time. That's useful.
2. **Caring:** we replay conversations with people who matter to us.
3. **It really went wrong:** sometimes the replay is right, and the useful step is a short repair message, not more
   replaying.
4. **Tiredness and night-time mood:** worries feel larger late at night.
5. **Anxiety:** when replaying is constant and painful, it can be part of anxiety, and talking to a professional helps.
6. **Context and culture:** expectations about politeness and hierarchy vary (for example, with an elder or a boss).
   **[To verify]** sources before claiming specifics.

**[Recommendation]** The video's spine is three ideas:
1. what replaying is
2. what the evidence says the other person noticed and felt (the liking gap and the spotlight effect)
3. when replaying is useful, and when to let it go

---

## 2. Deliverable 1: Recommended animation style, "Lamplight Cutout"

**The idea:** our characters and rooms are flat, paper-like shapes, but they are *lit like cinema*: a warm lamp,
long navy shadows, a soft window glow, gentle grain. It is recognisably CS Vault, because it comes from the same
visual language as The Quiet Frequency. It is adult rather than childish, because of the restraint, the proportions
and the lighting rather than detail.

**[Recommendation] Colour palette** (tokens used everywhere in code):

| Token | Use | Value (starting point) |
|---|---|---|
| `ink` (charcoal) | Outlines, deepest shadows, text on cream | #1E1F24 |
| `night` (dark navy) | Night rooms, introspective scenes, backgrounds | #142033 |
| `dusk` | Mid-shadow navy | #25324A |
| `paper` (cream) | Daylight walls, cards, subtitles box text | #F2EAD8 |
| `lamp` (warm amber) | Human warmth: lamps, skin highlights, café light | #E8A24A |
| `ember` | Deeper amber for shadows on skin | #B96F2E |
| `signal` (blue) | **Only** for insights, research reveals and the Vault Insight | #5FB4FF |
| `alarm` (muted red) | Costs and warnings, used rarely | #C4524A |
| Skin tones | A range of natural tones per character | Per-character tokens |

**The signal rule:** blue appears *only* when something true is revealed. That makes it a signature viewers learn
to recognise.

**Character style:**
- adult proportions, roughly 6.5–7 heads tall
- simple geometric construction: rounded shapes and no outline, or a thin ink outline on the face only
- faces with few features but expressive: eyes with lids, strong eyebrows, a small nose, and a mouth that changes
  shape with speech
- hair shapes that are a character's silhouette signature
- clothing in muted colours with one accent each
- no exaggerated cartoon eyes, no bouncy squash and stretch

**Backgrounds:**
- layered flat shapes (3–5 depth layers for parallax)
- simple, with *specific* details: a mug, a phone face-down, a plant, a window with the city at night
- light shown with soft gradient overlays (lamp pools, window glow)

**Animation principles:**
1. **Subtle and continuous:** breathing, blinking and small eye movements, so characters never look frozen.
2. **Purposeful:** gestures happen on the words they belong to.
3. **Limited animation:** characters move by rotating and swapping parts, not by redrawing.
4. **Calm timing:** eased movements of 0.3–0.8 s.
5. **Every visual change has a narrative reason:** we never move something just to fill time.

**Typography** (all free and open source, SIL Open Font License):
- **Inter** for subtitles and labels (we already use it)
- a warm serif for the Vault Insight card and titles, such as **Fraunces** or **Source Serif**
- **[To verify]** the licences when downloading

**Camera:**
- slow push-ins on emotional beats
- pans across a room to reveal
- a "pull back" to show scale (the character small in a big dark room)
- cuts for punctuation
- never shaky or flashy

**Visual metaphors** (original to us):
- **the private cinema:** the replaying mind as a small cinema where the same clip of yourself plays again and again,
  with empty seats
- **the volume knob:** how loud a moment feels to you against how loud it felt to them
- **the signal line:** a thin blue line that draws itself between people when the evidence connects them

**Branding:**
- the CS Vault emblem, small, in a corner
- a short sonic logo
- the **Vault Insight card**: cream paper, a blue signal underline, serif text
- **source cards** with the author, year and journal, shown for 3–4 s whenever research is cited

**Avoiding resemblance to other channels:** I could not view Koo Psychology's visuals from here, because YouTube is
blocked. Before we lock the style, **you should compare our prototype frames side by side with Koo Psychology and
other animated psychology channels** (Psych2Go, The School of Life). If anything looks close in characters, colours or
layouts, we change it.

---

## 3. Deliverable 2: Tool comparison

| Tool | Purpose | Cost | Open source? | Learning curve (beginner) | Strengths | Limitations | Essential? | Replaceable by |
|---|---|---|---|---|---|---|---|---|
| **Remotion** | Animation, compositing, rendering (React) | **Free** for individuals and teams of 3 people or fewer, including commercial use **[Verified]**. Larger companies pay ($25 per seat per month, or a per-render plan). License changes are announced for v5.0. | Source-available, not OSI open source | Low for you (I write the code); you review previews in a browser | Frame-exact timing to audio; reusable components; scripted, repeatable renders; captions tooling with Whisper integrations **[Verified]**; runs on this machine (Node 22, FFmpeg present) | Needs code for every new movement (I handle it); rendering uses headless Chrome, which is slower than native tools; fluid hand-drawn motion is hard | **Yes** | Motion Canvas (below), or Blender |
| **SVG character rigs** (our own) | Characters as layered parts | Free | — | Low to medium | Infinitely reusable, sharp at any size, easy to recolour, version-controlled | Quality depends on the initial design pass | **Yes** | PNG part rigs (less flexible) |
| **Inkscape** | Drawing and editing SVG parts and backgrounds | Free | **Yes** (GPL) | Medium | Industry-capable vector editor; exports clean SVG | Takes some practice | Recommended (for your own adjustments) | Figma (free tier, account-based) |
| **Rhubarb Lip Sync** | Mouth shapes from recorded voice | Free | Yes **[To verify the exact licence]** | Low (command line; I run it) | Automatic mouth animation with 6 basic shapes (A–F) and timestamps **[Verified]** | Its default recogniser is English only; with an accent, its "phonetic" mode may be more robust. **[To test]** with your voice. Mouths are simple by design, which suits our style. | Yes, if characters talk on screen | Whisper word timings with simple open and close mouths |
| **Whisper (local: whisper.cpp or faster-whisper)** | Word-level timing of narration, for subtitles and scene sync | Free | Yes (MIT) | Low (I run it) | Word timestamps; Remotion has converters for Whisper output **[Verified]** | Can mishear words; we align against the **approved script**, so subtitles stay exact | **Yes** | Manual timing (slow) |
| **FFmpeg** | Audio clean-up, loudness, muxing, final encode | Free | Yes | — (automated) | Already in our pipeline | — | **Yes** | — |
| **Our Python studio pipeline** | Audio mix (music, sound effects, ducking), subtitle rules, 14-check QC | Free (ours) | — | — | Proven over six episodes | Needs a new adapter for Remotion projects | **Yes** (reuse) | — |
| **Audacity** | Recording your narration | Free | Yes (GPL) | Low | Simple, reliable, WAV export | Your mic and room matter more than the software | **Yes** | Ocenaudio, or a phone voice-recorder app |
| **Blender + Grease Pencil** | 2D/3D hybrid animation | Free | Yes | **High** | Powerful; supports cut-out rigs with bones **[Verified]** | Big learning curve, manual animation, harder to automate from a script; beginner tutorials are often outdated | **Avoid for now**; maybe later for special shots | — |
| **Synfig Studio** | Open-source vector animation with bones | Free | Yes | Medium to high | Free bone rigging **[Verified]** | Dated interface; manual keyframing; weaker automation | Optional, not recommended | Remotion |
| **OpenToonz** | Professional frame-by-frame and cut-out | Free | Yes | High | Studio-grade drawing workflow | Built for hand-drawn production, which is not our workflow | Avoid | — |
| **Moho** | Paid 2D rigging animation | One-time payment, about $60 (Debut) to $400 (Pro); prices vary by source **[To verify]** | No | Medium | Excellent bone rigs, smart bones, lip-sync | Paid; manual animation per scene | Optional later, only if we outgrow code | Remotion |
| **Cartoon Animator (Reallusion)** | Template-based character animation | One-time payment, about $99–199 **[To verify]**, plus paid content packs | No | Low | Fast puppeteering and lip-sync | **Template look**: many channels use the same characters and motions, which risks looking generic and "inauthentic" | **Avoid** | — |
| **Adobe After Effects / Character Animator** | Motion graphics and puppets | **Subscription** | No | Medium to high | Industry standard | Recurring cost; manual | **Avoid** (subscription) | Remotion |
| **Motion Canvas** | Code-driven animation (MIT) | Free | Yes | Medium | Great for diagrams | **Uncertain maintenance**: a community report says the last commit was December 2024 and points to a fork **[To verify]** | Avoid as the main tool | Remotion |
| **AI video generators** | Text-to-video | Usually subscriptions | No | Low | Fast | Inconsistent characters, not truly ours, risk under YouTube's inauthentic-content policy | **Avoid** for animation | — |
| **AI image tools (ChatGPT)** | Optional: early *style exploration* and moodboards only | Your existing access | No | Low | Quick ideas | Not used for final frames: our characters are drawn as SVG so they stay consistent | Optional | Pencil sketches |

**Paid or subscription items:**
- **Remotion** is free only while your team is **3 people or fewer**. Confirm who counts as your team; above three, it
  costs $25 per seat per month.
- **Moho** and **Cartoon Animator** are one-time purchases, and optional (I recommend against Cartoon Animator).
- **Adobe** is a subscription, and avoided.
- Everything else in the recommended stack is free.

**Music:**
- our own generated scores (from The Quiet Frequency's pipeline, adapted to a calmer style)
- the **YouTube Audio Library** (free to use on YouTube)
- avoid unlicensed tracks
- **[To verify]** each track's licence terms

---

## 4. Deliverable 3: Recommended production architecture

**The principle:** *the voice is the clock*. You record the narration; local Whisper aligns it word by word against
the approved script; every scene, gesture, mouth shape, subtitle and sound effect is placed on those timestamps.
Nothing is timed by hand.

```
psych/
  brand/                      palette.json · fonts/ · emblem.svg · sonic-logo.wav · card styles
  library/
    characters/
      asha/                   parts/*.svg (head, eyes, brows, mouths A–F, torso, arms, hands, legs, hair, outfits)
                              rig.json (pivots, hierarchy) · expressions.json · poses.json · turnarounds (front, ¾, side, back)
      kabir/ …
    environments/             bedroom/ cafe/ kitchen/ street-night/ office/ (each with layered SVGs and light overlays)
    props/                    phone, mug, lamp, bed, chairs, notebook… (SVG)
    motion/                   Breath, Blink, Gaze, Walk, Gesture, Camera, Parallax, LampFlicker, Rain, Snow…
    devices/                  ThoughtBubble, PrivateCinema, SignalLine, Rewind, Freeze, SplitScreen
    diagrams/                 BarCompare, Scale, Loop, Timeline, Quote, SourceCard, VaultInsightCard
    text/                     Subtitle, KineticWord, ChapterTitle
    audio/                    sfx/ · music-beds/ · room-tones/
  episodes/
    qm01-replaying-conversations/
      research/               brief.md · sources.json (citations, quotes, limitations)
      script/                 script.md (approved) · sections.md (recording sections)
      voice/                  raw/ (your takes) · clean/ (processed)
      storyboard.yaml         scenes anchored to script line IDs (characters, poses, camera, devices, sfx)
      build/                  alignment.json (word times) · mouths.json (Rhubarb) · subtitles.srt · mix.wav
      out/                    renders, QC report, publish package
  remotion/                   src/ (Root.tsx registers each episode from its storyboard)
  tools/                      align.py · clean_voice.py · lipsync.py · mix.py · qc.py · new_episode.py
```

**The character system:**
- A character is a **set of SVG parts plus a rig file**. The rig file gives each part's pivot and parent, for example
  the forearm rotating at the elbow.
- **Poses** are named sets of rotations: `sit_bed`, `stand_neutral`, `think_chin`, `walk_1…8`.
- **Expressions** are named combinations of eyes, lids, brows and mouth: `neutral`, `soft_smile`, `worry`, `cringe`,
  `relief`, `surprise`, `sad`, `amused`.
- A React `<Character>` component takes `pose`, `expression`, `gaze`, `talking` and `outfit`, blends between poses
  with easing, and adds **breathing, blinking and micro head movement automatically**.
- **Mouth movement** comes from Rhubarb's A–F shapes when a character speaks on screen. During narration, mouths stay
  closed or use a soft talk loop only when the character is the speaker.

**Scenes:** `storyboard.yaml` lists scenes. Each scene names:
- its **script line range**, so its duration comes from your recording
- the environment, the characters with their pose and expression changes **at specific words**
- camera moves, devices such as a thought bubble, and sound effects

Here is a short example from that file:

```yaml
- id: s05
  lines: [L23, L27]                     # starts at L23's first word, ends at L27's last word (+ hold)
  env: bedroom-night
  cast: [{who: asha, pose: lie_bed, expr: worry}]
  camera: {move: push_in, amount: 0.06}
  beats:
    - at: "said that"                   # a word in the narration
      do: {asha: {expr: cringe}, device: rewind}
    - at: "again"
      do: {device: replay, times: 3}
  sfx: [{at: start, tag: clock_tick, vol: -28}]
```

**Audio integration:**
- `clean_voice.py`: high-pass, gentle noise reduction, de-essing, light compression and loudness normalisation, using
  FFmpeg filters and our existing code.
- `align.py` runs Whisper and aligns the result to the script.
- `mix.py` places music beds and sound effects on the word timeline, with ducking under the voice, reusing our proven
  mixer.
- Remotion receives the final mixed WAV and the timing JSON.

**Subtitles:**
- built from the aligned *script text*, not the raw transcription, so the wording is always exactly what you approved
- mobile rules carried over from The Quiet Frequency: two lines, no orphan fragments, natural breaks
- burned in by a Remotion `<Subtitle>` component, and also exported as SRT for YouTube

**Rendering:**
- `npx remotion render` to 1920×1080, 30 fps H.264 with AAC 48 kHz
- FFmpeg for the final loudness check and mux
- then `qc.py`
- **[To test]** render time on this machine (4 CPU cores): a full 10-minute video is roughly 18,000 frames. That is
  likely **30–90 minutes per render**, to be measured in the prototype.

---

## 5. Deliverable 4: Reusable asset library plan

**[Recommendation] Characters: start with 2 full rigs and 1 simple "extras" kit.**

1. **Asha**, the protagonist of video 1.
   - **Who:** about 28–32, a calm everyday professional, Indian, which matches your voice and is underrepresented in
     this niche.
   - **Range:** must cover the most emotions.
2. **Kabir**, the conversation partner.
   - **Who:** about 30–35, warm, a different silhouette (height, hair, clothes).
   - **Role:** he shows the "other side" of interactions, used constantly in this niche.
3. **The extras kit:** a simple, less detailed figure system with 3 body types, swappable hair and clothing colours,
   and no detailed face. It's for backgrounds and crowds, so scenes feel inhabited without new rigs.

After video 1, add **one new character only when a story needs one**, for example an older adult, a teenager or a
parent figure. Within a year that gives a cast of about 5–6 full rigs, reused flexibly and never forced.

**Each full character includes:**
- turnarounds: front, ¾, side, ¾ back
- 8 expressions: neutral, soft smile, laugh, worry, cringe, sad, surprise, relief
- eyes in 5 gaze directions, plus blink lids
- 9 mouth shapes (Rhubarb A–H plus X)
- 10 poses: stand, sit chair, sit bed, lie in bed, think, phone, hold mug, talk gesture, shrug, hands to face
- a walk cycle (side view, 8 frames), plus a ¾ walk later
- 2–3 outfits

**Consistency:**
- every character lives in one folder with a style sheet: colours, proportions and line rules
- the rigs are code, so a character can never drift
- QC checks that only library parts are used

**Created once and reused:**

| Category | First batch |
|---|---|
| Environments | bedroom at night/day, café, apartment entrance and street at night, kitchen, office desk |
| Props | phone (screen states), mug, lamp, bed, chairs, café table, notebook, laptop, keys, door |
| Motion | breathe, blink, gaze, walk, gesture, camera push/pull/pan, parallax, lamp flicker, rain/snow, light change |
| Devices | thought bubble, **private cinema**, rewind/replay, freeze-frame, split-screen "you vs them", signal line |
| Diagrams | bar comparison, scale, loop, timeline, quote card, **source card**, **Vault Insight card** |
| Text and audio | subtitle, kinetic word, chapter title; sonic logo, 20–30 sound effects, 3–4 music beds, room tones |

**Custom for each video:**
- the central visual metaphor
- 1–2 new environment variations
- specific props
- the content of the diagrams
- occasionally a new character
- the story itself

---

## 6. Deliverable 5: First video storyboard (preliminary)

*"Why You Replay Conversations Long After They End."* The narration below is listed by **topic only**, and the target
is **9–11 minutes**.

| # | Duration | Purpose | Narration topic | Characters | Background | Animation | Camera/framing | Visual metaphor | Transition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:35 | Hook | The moment hours after a pleasant evening when one sentence comes back | Asha | Bedroom, 1:40 a.m., phone glow | Asha lying awake, eyes open, blinks; the phone lights and dims; tiny clock ticks | Top-down on the bed, slow push in | A single sentence floats above her as a faint line of text | Cut to logo sting |
| 2 | 0:10 | Brand | — | — | — | CS Vault mark and the blue signal line | — | — | Dissolve |
| 3 | 0:50 | The scene | The conversation as it actually happened: easy and warm | Asha, Kabir, extras | Café, evening, warm amber | Talking, laughing, mugs, gestures; Asha says the line, Kabir laughs | Wide to medium two-shot | — | Match-cut from café laughter to the silence of her bedroom |
| 4 | 0:40 | The walk home | The evening felt fine, until it didn't | Asha | Street at night → apartment door | Walk cycle, parallax street, keys, door closes | Side tracking shot, then static | Street lights pass like frames of film | Dissolve |
| 5 | 0:45 | The question | "Why do we do this?" Naming the experience | Asha | Bedroom | She turns over, covers her face; the sentence fragments rewind | Close-up, then pull back to show her small in a dark room | **The private cinema** first appears: the bedroom wall becomes a screen | Push into the screen |
| 6 | 0:50 | The replay | Her mind replays one line again and again, and imagines Kabir judging her | Asha in the cinema; Kabir on the screen | **Private cinema** (empty seats) | The clip replays 3 times; each time Kabir's face on screen gets more exaggerated and less real (colours drain, edges sharpen) | Slow push toward the screen | The imagined judgement grows *only on her screen* | Freeze-frame, then the blue signal line appears |
| 7 | 0:30 | What it's called | Post-event processing, plainly explained (not a diagnosis) | Asha | Cinema → paper card | A source card (Clark & Wells; Brozovich & Heimberg) | Static, calm | — | Signal line slides across |
| 8 | 1:15 | **Evidence 1: the liking gap** | The study, its result and its limits | Two neutral study figures, then Asha and Kabir | Simple lab-room silhouette → diagram space | Two figures talk; then a **bar comparison**: "how much I think they liked me" against "how much they actually did"; the gap fills **blue** | Diagram centred; slow zoom | The volume knob: the moment is "loud" for her, "quiet" for him | Wipe along the signal line |
| 9 | 0:50 | **Evidence 2: the spotlight effect** | We overestimate what others notice | Extras kit | Hallway-of-observers illustration | A spotlight follows a figure; the observers mostly look elsewhere; a bar shows expected against actual | Wide | The spotlight shrinks | Cut |
| 10 | 0:45 | The other side | Meanwhile, Kabir at home | Kabir | His kitchen, same hour | He washes a mug, smiles at a memory of the evening (a different moment, not her line); he yawns | Medium, warm light | The same moment, a different movie in *his* head | Split screen: her cinema / his kitchen |
| 11 | 1:20 | **"It isn't always that"** | Five other reasons people replay: learning, caring, a real misstep (repair), tiredness, anxiety (when to seek help), context and culture | Asha in short vignettes; extras | Simple vignette panels on cream paper | Each reason a small animated card: notebook, heart, apology text, moon, a gentle "talk to someone" card | Panels slide in like a contact sheet | Each card has its own tiny metaphor | Fade |
| 12 | 0:50 | What it costs, what it gives | Sleep, mood and avoidance; but also care and learning | Asha | Bedroom ↔ café | A balance scale animates; a small icon for each side | Static | Scale | Dissolve |
| 13 | 1:10 | **Try this** | A practical exercise: the "two-column check" (*What I'm replaying* / *What I actually know*), or "ask once, then close the tab", with an honest note on when to seek help | Asha | Desk, morning light | She writes in a notebook; the columns fill; she closes it | Over-the-shoulder | The cinema's projector clicks off | Light change: night to morning |
| 14 | 0:35 | **The Vault Insight** | One memorable sentence | — | Cream card | Serif text writes itself; a blue signal underline | Centred | Signal line | Hold, then dissolve |
| 15 | 0:40 | The scene, returned | Next week, a new message from Kabir: "That was fun, again soon?"; the same sentence surfaces; this time she smiles and lets it pass | Asha (and Kabir's message) | Bedroom at night, then the café again | Phone buzz, a soft smile; the cinema screen flickers once and goes dark by itself; the closing shot is the café, two empty mugs, warm light | Slow pull back | The empty cinema | Fade to end card |
| 16 | 0:20 | End | Sources mention, next video, subscribe | — | End card | — | — | — | — |

The total is about **11 minutes**; we'll trim to about 10 at script stage.

**Changes from your scene ideas:**
- I added **the walk home**, which shows the turn from fine to worried, and **the other side** in Kabir's kitchen.
- The judgement now appears *only on her inner screen*, so the video itself never labels Kabir.

---

## 7. Deliverable 6: Prototype animation test (build this first)

**"The Replay": a 20–25 second test scene** covering the hardest parts of the style before we commit.

**Content:**
1. **0–6 s:** Asha in bed at night, breathing and blinking, phone glow, lamp-light shading; the camera pushes in slowly.
2. **6–14 s:** the wall becomes the **private cinema**. A 2-second café clip of her line plays and rewinds twice, and on
   the third replay Kabir's on-screen face turns exaggerated and cold.
3. **14–19 s:** the **blue signal line** draws across, and a **source card** and **bar comparison** animate in.
4. **19–25 s:** cut to Kabir in his kitchen, smiling about the evening; a split screen against Asha, then hold.

**Inputs:**
- **10–15 s of your real narration**, recorded with the planned setup
- one short line spoken by "Kabir", from you or a friend, or skipped by using a talk loop without a voice, to test
  lip-sync

**It must show:**
- character quality in 2 rigs, 4 expressions and 3 poses, including lying down and a talk gesture
- breathing, blinking and gaze
- lip-sync with your accent, using Rhubarb in both its default and phonetic modes
- camera and parallax
- a thought device and a diagram
- the signal colour rule
- subtitles from your aligned voice
- music and sound effects
- a full render and QC

**Pass criteria:**

| # | Criterion |
|---|---|
| 1 | The characters look adult and intentional, not childish and not "template". |
| 2 | Motion never looks frozen and never distracts. |
| 3 | Lip-sync reads naturally at normal speed. |
| 4 | Subtitles match your words exactly and sit within ±0.1 s. |
| 5 | Render time and file size are acceptable. |
| 6 | The style does not resemble Koo Psychology or other animated psychology channels when compared side by side. |
| 7 | You are proud to put CS Vault's name on it. |

If it fails, we fix the style or rig before building the library, which is cheap at this stage.

---

## 8. Deliverable 7: Production roadmap

| Phase | What happens | Your effort | Complexity | Estimate |
|---|---|---|---|---|
| **1. Visual identity** | Palette, typography, signal rules; 3 style frames (bedroom at night, café, a diagram); 2 character concept sheets. I draw them as SVG; you review and adjust in Inkscape if you wish. | Review and feedback | Medium | 3–5 working sessions |
| **2. Character assets** | Asha and Kabir rigs (turnarounds, expressions, mouths, 10 poses, walk); the extras kit; first 3 environments | Review | **High** (the biggest one-time investment) | 1–2 weeks |
| **3. Prototype** | "The Replay" test (section 7), plus your recording setup check | Record 15 s; review | Medium | 3–5 sessions |
| **4. Pipeline** | Episode template, storyboard → scene system, alignment, lip-sync, cleaning, mixer adapter, subtitle component, QC adaptations | Record a test section | Medium to high | 1 week |
| **5. First video** | Research brief → script → your recording (in sections) → storyboard → build → QC → package | Approve script; record (about 1–2 hours including retakes); review | High (first time) | 2–3 weeks |
| **6. Review and improve** | Measure what took longest; refine rigs, components and checklists; viewer feedback | Feedback | Low to medium | 3–5 sessions |
| **7. Repeatable production** | Per video: research (1–2 sessions), script (1–2), recording (an evening), build and QC (3–5 sessions) | About 3–4 hours of your time per video | Medium | **One video every 1–2 weeks**, plus 2–3 Shorts |

A "session" is one working conversation like this one. The estimates are realistic for a first build; videos 2–5 should
each get noticeably faster as the library grows.

---

## 9. Stages A–I: the production pipeline in detail

**A. Research**
- Start each video with a brief: the question, the audience, and what we will say that others don't.
- Use 3–6 sources: original papers (via PubMed or DOI), major reviews, and APA, NHS and WHO pages.
- Record for each claim: the study design, sample, effect, limitations and replication status.
- Avoid findings with known replication failures, such as power posing and ego depletion.
- Keep `sources.json` with every citation; source cards and the description are generated from it.
- **Fact check:** every sentence with a claim must map to a source entry, and I flag any that don't.

**B. Script**
- **Structure:** hook → the scene → the question → evidence → "it isn't always that" → cost and gift → try this →
  Vault Insight → the scene returned.
- **Responsibility check:**
  - [ ] no diagnosing
  - [ ] no labels used for drama
  - [ ] alternative explanations included
  - [ ] a support note where relevant
  - [ ] no promise of a cure
- **Written for your voice:**
  - short sentences, mostly under 18 words
  - one idea per sentence
  - natural Indian English rhythm, with no forced American or British idioms
  - pause marks (`/` short, `//` long)
  - a **pronunciation list** (for example Gilovich, Sandstrom, Boothby, *rumination*) with simple phonetic spellings
- **Recording sections:** 60–90 seconds each, numbered.

**C. Voice recording**

*Room:*
- a small room with soft furnishings: a wardrobe full of clothes, curtains, a bed
- away from fans, the fridge and traffic
- the same place every time

*Microphone:*
- start with what you have: a phone held 15–20 cm away works with a good room
- **optional upgrade:** a USB dynamic microphone, a one-time purchase, which rejects room noise well
- a pop filter, or speak slightly across the mic

*Format and levels:*
- **WAV, 48 kHz, 24-bit (or 16-bit), mono**
- peaks around −12 to −6 dBFS, never clipping
- record **10 s of silence** (room tone) first
- 2 takes per section
- clap or say the section number before each take

*File names:* `qm01_s03_t2.wav` (video, section, take).

*Clean-up* (automatic, with FFmpeg and our code):
- high-pass at 70–80 Hz
- noise reduction learned from the room tone
- de-essing and gentle compression
- voice normalised to about −16 LUFS before the mix
- the final video at about −14 LUFS for YouTube

*Automatic issue detection:*
- clipping, high noise floor and plosive bursts
- unusually fast or slow pace (words per minute)
- level jumps between sections
- **missed or changed words**, compared against the script

You get a short list like "Section 4, take 1: two words missing at 0:41; retake suggested".

**D. Storyboard**
- `storyboard.yaml` (section 4): scenes anchored to script lines, word-level beats, camera, devices and sound effects
- a contact sheet of rough frames, rendered automatically, for you to approve before the full build

**E. Assets:** from the library (section 5). New assets are made only for the video's unique metaphor and props.

**F. Animation** (no frame-by-frame work)

| Element | How it's animated |
|---|---|
| Character movement | Pose blending on the rig (rotations and positions eased between named poses) |
| Facial expressions | Swapping eyes, lids, brows and mouths, with a short cross-fade |
| Eye movement | Gaze offsets toward targets, plus small idle movements |
| Mouth movement | From Rhubarb timing when on-screen speech is needed |
| Blinking and breathing | Automatic, at randomised natural intervals |
| Walking | A reusable 8-pose cycle and a background parallax scroll |
| Gestures | Library poses triggered at specific words |
| Camera and backgrounds | Push, pull, pan and parallax per layer; light overlays flicker or change |
| Thought bubbles and devices | Reusable components |
| Diagrams | Bars grow, lines draw, numbers count up |
| Transitions | Cut, dissolve, match-cut, signal-line wipe, light change |

**G. Audio**
- your cleaned voice on top
- music beds at about −28 to −32 dB under speech, ducking automatically
- sound effects on word beats
- room tones per environment
- the sonic logo
- **intentional silence** after key lines, carried over from The Quiet Frequency's approach

**H. Assembly**
- Remotion composes the scenes in order from the storyboard, with durations taken from the alignment
- burned subtitles plus the SRT
- chapters generated from scene titles
- the final mux in FFmpeg

**I. QC** (automatic plus manual), extending our 14 checks:
1. narration sync (each scene starts and ends on its words)
2. voice quality metrics
3. subtitle text matches the script exactly, and its timing matches the voice
4. resolution, fps, codec and loudness
5. black or frozen frames
6. **dead sections**: more than 4 s with no motion and no narration, unless intended
7. **unnecessary movement**: too many simultaneous moving elements
8. abrupt transitions (sudden audio steps or jarring cuts)
9. **source cards** present wherever a study is named
10. **repeated assets**: the same environment or shot used too often in one video
11. off-model check: only library parts used
12. a frame contact sheet I review, as with The Quiet Frequency
13. finally, **your watch-through**

---

## 10. Deliverable 8: Final recommendation

**I would choose coded limited animation with original SVG rigs in Remotion**, timed to your voice, using our existing
audio and QC pipeline, in the "Lamplight Cutout" style.

**Why:**
- It is the only option that is **original, consistent, cheap and automatable at the same time**:
  - characters can't drift
  - every movement is reusable
  - timing comes from your voice automatically
  - no subscription is needed (free while your team is 3 people or fewer)
- It plays to how we already work: I write and run the code, and you approve the story, record the voice and judge
  the result. You don't need animation skills.
- It produces *intentional limited animation*, the same principle as good TV animation, rather than a slideshow.

**Avoid:**
- After Effects and Character Animator (subscription)
- Cartoon Animator (template look)
- AI video generators (inconsistent, not ours, policy risk)
- Blender and OpenToonz as the main tool (steep, manual)
- Motion Canvas as the base (uncertain maintenance)

**Build first:**
1. Three style frames and two character concepts.
2. Then the **"The Replay" prototype** with 15 seconds of your real voice.
3. Only if it passes do we build the library and pipeline, then video 1.

**Long-term workflow:**
- per video: research → script (written for your voice) → you record in sections → automatic clean-up and alignment →
  storyboard from the script → assembly from the library plus one new metaphor → QC → your review → publish
- every video adds a few assets to the library, so each one is faster than the last

**Decisions for you:**
1. **Team size:** confirm it is 3 people or fewer, for Remotion's free license.
2. **The cast:** Asha (protagonist) and Kabir as the first characters. Should they be Indian? I recommend yes, matching
   your voice and filling a gap in the niche, or tell me otherwise.
3. **The style:** "Lamplight Cutout" as the direction for the style frames.
4. **Your microphone:** what do you have, a phone, earphones or a USB mic? I'll tailor the recording guide.

---

## Sources
**Tools:**
- [Remotion license FAQ](https://www.remotion.dev/docs/license/faq)
- [Remotion pricing](https://www.remotion.dev/docs/license/pricing)
- [Remotion LICENSE](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)
- [Remotion captions (whisper.cpp)](https://remotion.dev/docs/install-whisper-cpp/convert-to-captions)
- [Remotion captions API](https://remotion.dev/docs/captions/api)
- [Remotion Whisper WebGPU](https://remotion.dev/docs/whisper-webgpu)
- [Blender manual: Grease Pencil animation](https://docs.blender.org/manual/en/dev/grease_pencil/introduction.html)
- [80.lv: rigging Grease Pencil](https://80.lv/articles/tips-for-rigging-grease-pencil-animations-in-blender)
- [Rhubarb Lip Sync](https://github.com/danielswolf/rhubarb-lip-sync) (and the [npm package](https://classic.yarnpkg.com/en/package/rhubarb-lip-sync))
- [Motion Canvas repository](https://github.com/motion-canvas/motion-canvas) and a [maintenance discussion](https://hn.nuxt.dev/item/47155375)
- [Synfig, OpenToonz and Moho comparisons](https://slashdot.org/software/comparison/Moho-vs-Synfig-Studio/)
- [2D animation software overview](https://www.alphonsolabs.com/best-2d-animation-software-independent-animators-2026/amp/)
- [Cartoon Animator pricing (third-party)](https://zipdo.co/best/cartoon-animator-software/)

**Research:**
- [Boothby et al. 2018 (PubMed)](https://pubmed.ncbi.nlm.nih.gov/30183512/)
- [Boothby et al. 2018 (SAGE)](https://journals.sagepub.com/doi/abs/10.1177/0956797618783714)
- [Liking-gap replication poster (APS 2020)](https://www.psychologicalscience.org/conventions/archive/2020annual/paper/29960/)
- [Sprecher 2025 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12040451)
- [Gilovich, Medvec & Savitsky 2000 (PubMed)](https://pubmed.ncbi.nlm.nih.gov/10707330/)
- [Spotlight effect overview](https://en.wikipedia.org/wiki/Spotlight_effect)
- [Brozovich & Heimberg 2008](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_69211435)
- [Beautiful mess effect (BPS Research Digest)](https://bps.org.uk/research-digest/beautiful-mess-effect)
