# CS VAULT — Faceless Production Strategy (channel standard)

**Status:** channel-wide standard from 6 Dec 2026. It applies to every CS VAULT video: documentaries and mystery stories.

**The rule:** CS VAULT is completely faceless.
- No presenter and no on-camera sections.
- No personal recordings, face footage or talking heads.
- The producer's own voice is never used.
- Every video is carried by one consistent AI English narrator, cinematic visuals, continuous music and professional sound design.

**What this replaces**
- **India Delimitation documentary (on hold):** planned narration in the producer's own voice (`00_README.md`, `09_final_voice_recording_script.md`). That plan is superseded. If the project resumes, `09` becomes the AI narrator's script and no recording session takes place. Its files stay untouched while it is on hold.
- **"When Family Stops Feeling Like Home" (paused):** not modified. If it resumes, the same faceless rules apply.
- **"Nobody Answered for 41 Days":** already faceless (AI narration, no presenter). It is the model for this standard.

---

## 0. Reference video

**Analysed:** the Kodaikanal history video uploaded on 6 Dec. See `reference_analysis_kodaikanal.md`. In short, it is presenter-led (about 22% on screen), with 4.1 s average shots of AI period recreations, a hook that arrives 25 s late, a social CTA at 1:36, and a flat music bed with one silence in 29 minutes. We borrow the topic model, the recreations, the pacing and the map-pin and chapter-card text. Every presenter moment is replaced with a cold open, map sequences and archival documents. New from it: the **map-sequence template** and the **recreation label rule** (see that file, §5).

The checklist used for every reference:

| What I check | Why it matters for a faceless channel |
|---|---|
| How the first 30 s hook works without a face (image, question, sound) | Without a presenter, the first frame and first sentence do all the work |
| Shot types per minute: footage / archive / maps / documents / recreations / text | How visuals carry the story with no presenter |
| Average shot length and pacing changes | Faceless videos lose viewers on static holds |
| Narration delivery: pace (wpm), pauses, emphasis, accent, how human it sounds | The benchmark for our AI narrator |
| Music: continuity, intensity map, silence use, ducking under speech | The benchmark for our mix |
| On-screen text: dates, names, sources, how much and how long | Credibility and clarity |
| Branding: logo placement, sting, end screen, thumbnail style | Channel recognition |
| What to borrow vs what to avoid (presenter segments, generic stock, clutter) | Applied to our next script |

From the references analysed so far, the Vajiram & Ravi delimitation videos (`india-delimitation-bill-explained/01a_reference_analysis.md`) are presenter-plus-slides lectures. Under this standard we borrow only:
- the news-hook opening
- clear chapter logic
- precise numbers and Article references, shown as animated maps and graphics

We never use their presenter format, slide bullets or quizzes.

---

## 1. Presentation format (the eight rules, made concrete)

| # | Rule | How it is applied in the edit |
|---|---|---|
| 1 | No presenters | Every second is visuals plus narration. No "host" segments, no avatars of the producer. |
| 2 | No personal recordings or face footage | Only licensed, archival, mapped or AI-generated visuals. |
| 3 | No talking heads | Interviews or quotes appear as text cards, document extracts or narrated quotes (attributed, sourced). |
| 4 | One AI English narrator | The locked "CS VAULT Narrator" profile (section 2), the same in every video. |
| 5 | Footage, archive, maps, documents, animation, AI recreations | A visual plan per narration line (section 4); no filler stock. |
| 6 | Continuous atmospheric music | Never an empty section. Intensity follows the story; ducked under speech, raised in visual sequences (section 3). |
| 7 | Professional SFX and transitions | Ambience in every scene, SFX motivated by picture, transitions as sound plus picture (swells, whooshes, dips), never gimmicky. |
| 8 | Short CS VAULT logo animation after the hook | `channel/branding/CS_Vault_logo_sting_4s.mp4`: 3.9 s, logo reveal plus "This is CS Vault.", cut from the approved intro (section 5). |

**Standard structure:**
1. **Cold open hook** (20–45 s): the most intriguing fact or moment, no logo first.
2. **CS VAULT sting** (4 s).
3. **Chapters**, each opening on an image plus a date or place card.
4. **Climax:** the reveal or answer.
5. **Emotional or thought-provoking close.**
6. **End screen** (6–10 s).

---

## 2. The CS VAULT Narrator (one identity across all videos)

### 2.1 Voice profile
- **Character:** warm, mature, trustworthy storyteller, like a thoughtful friend telling you something remarkable. Not a movie-trailer voice, not a newsreader.
- **Accent:** natural Indian English or neutral international English. Pick **one** and keep it forever; that voice becomes the channel's voice.
- **Delivery:** conversational documentary.
  - Expressive but controlled.
  - Suspense comes from pace and pauses, not shouting.
  - Emotion comes from slowing down and softening, not melodrama.

### 2.2 Delivery targets (measured on every video)

| Measure | Target | Notes |
|---|---|---|
| Pace inside sentences | 145–160 wpm | Natural conversational speed |
| Overall pace incl. pauses | 125–140 wpm | What viewers feel; "Nobody Answered" v2 measured 133 |
| Pace variation | ±8% by section | Hook and discoveries a little quicker; human moments and the close slower |
| Pauses | 0.25–0.35 s beats, 0.5–0.7 s for weight, 1–1.6 s only at reveals | No long pause without a reason |
| Breaths | Light breath gaps at paragraph starts (engine permitting) | Never audible gasps |
| Loudness | Voice stem about −18 LUFS before master; master −14 LUFS | Clarity over music, measured in the speech band |

### 2.3 Writing for an AI narrator (this matters as much as the engine)
- **Vary sentence length:** short punches between longer flowing sentences. Never three sentences in a row with the same shape.
- **Use contractions and spoken phrasing** ("didn't", "here's the thing"). Avoid written-only constructions.
- **No list-reading.** Turn bullet facts into story beats.
- **Mark performance in the script:** `|` breath, `||` beat, `|||` long pause, `*word*` emphasis, plus a one-line direction per paragraph (e.g. *quiet, close, slowing*). Our pipeline already uses this markup.
- **Numbers and names:**
  - Write them the way they should be spoken ("forty-one", "nineteen fifty-nine").
  - Keep a channel-wide **pronunciation lexicon** (Indian place names, people, technical terms) and reuse it in every video.
- **Avoid AI tells:** "In a world where…", "little did they know", "let's dive in", stacked rhetorical questions, and every paragraph ending on a cliffhanger.

### 2.4 Engine options and recommendation

| Option | Quality / expressiveness | Indian English | Licence for YouTube monetisation | Cost | Consistency |
|---|---|---|---|---|---|
| **Kokoro-82M (offline)**, used for "Nobody Answered" | Good; clean but limited emotion control | Possible via its Hindi voices reading English (audition 04/06) | Apache-2.0 weights: commercial use allowed | Free | Perfect (same model, voice, settings) |
| **Premium cloud TTS** (e.g. ElevenLabs paid tiers, Microsoft Azure AI Speech `en-IN` neural voices, Google Cloud TTS `en-IN`) | Higher; more natural breathing and emphasis, some offer speaking styles | Native `en-IN` voices available | Commercial use generally covered on **paid** plans; free tiers often restrict it. **Check the current terms before choosing.** | Pay per character | Good if you lock one voice ID and its settings |

**Recommendation**
1. Choose the narrator identity by ear from the six offline auditions in `channel/voice_audition/` (same passage, same processing). Measured results:

   | File | Voice | Accent | Median pitch | Pitch variety | Pace | Note |
   |---|---|---|---|---|---|---|
   | 01 | am_michael (current) | American | 116 Hz | 8.4 st | 159 wpm | Deepest, flatter |
   | 02 | bm_george | British | 144 Hz | 8.2 st | 145 wpm | Calm, measured |
   | **03** | **bm_fable** | **Neutral British/international** | 126 Hz | **11.5 st** | 153 wpm | Most expressive male |
   | **04** | **hm_omega** reading English | **Indian English** | 130 Hz | **11.4 st** | 154 wpm | Expressive; the accent needs your ear |
   | 05 | bf_emma | British, female | 183 Hz | 5.6 st | 175 wpm | Narrowest range: risk of monotony |
   | 06 | hf_alpha reading English | Indian English, female | 214 Hz | 9.5 st | 157 wpm | Warm female option |

   All six were transcribed back by speech recognition **word-perfectly** (01 had one "hid" heard as "hit"), so the Indian-English voices are fully intelligible. Whether they sound warm and natural is your call: I can measure audio, but I can't judge character by ear.

   **My shortlist:** 04 (hm_omega) for natural Indian English, or 03 (bm_fable) for neutral international. Both have the widest expressive range.
2. **If none satisfies you by ear:** move to one premium `en-IN` (or neutral) voice for the flagship documentaries. Audition 3–4 voices on the same passage, lock one, and record its exact settings in the channel style file.
3. **Lock the identity:** engine, voice ID, base speed, processing chain (high-pass 70 Hz, 2:1 compression, light warmth), loudness and lexicon go into `channel/narrator_profile` and never change between videos.
4. **Re-voice the sting:** once the narrator is chosen, re-record "This is CS Vault." in that voice so the brand and the narrator are the same person. The intro's current voice is a different voice.

---

## 3. Music direction

### 3.1 Intensity map (every video)

| Section | Music | Level (before ducking) |
|---|---|---|
| Cold open | Haunting atmospheric: low drones, distant textures, a single motif | −22 to −20 LUFS |
| Sting | The CS VAULT sound (from the intro) | as supplied |
| Explanations / context | Subtle suspense bed: slow pulses, sustained pads | −24 to −22 |
| Discoveries / turning points | Cinematic tension: ostinato, risers, bass pulses | −21 to −19 |
| Human moments | Emotional: piano, strings, warm pads | −23 to −21 |
| Climax | Strong but controlled: full build, then a cut or release | −20 to −18 |
| Close | Resolution or lingering question; let a note ring | −22 |
| End screen | Short, curious sting or drone | −25 |

### 3.2 Mix rules (proven on "Nobody Answered" v2)
- **Never empty:** a continuous ambient bed (room tone, station hum, wind, city air or a synth bed) under everything. An automatic gap check runs on every mix and must report **0 empty windows**.
- **Duck, don't drown:** under narration the music's speech band (300 Hz–4 kHz) drops 12 dB and the bass only 6 dB (80 ms attack, 450 ms release). It rises back in every gap and **swells in visual-only sequences**.
- **Clarity check:** voice must sit at least 10 dB above music in the speech band (median). Our QC measures this on every render.
- **Silence is a tool,** used only deliberately: 1–2 s of near-silence before or after a reveal. At most 3–4 per video.
- **No repetition fatigue:** change music cue at each chapter or emotional shift. Don't loop one track for more than about 2 minutes.

### 3.3 Sourcing and licences
- **Sources:** YouTube Audio Library, Pixabay Music, or a paid library (e.g. Epidemic Sound or Artlist on a subscription that covers YouTube monetisation).
- **Licence log:** keep a per-video entry (title, artist, URL, licence, Content ID status, download certificate) like `LICENCE_EVIDENCE.md`.
- **Content ID:** prefer tracks with no Content ID registration. If you use a registered track, save its certificate before publishing.
- **Original layers** (drones, pulses, risers, simple piano motifs) are synthesised in the pipeline and are licence-free.

---

## 4. Visual direction: the visuals carry the story

### 4.1 Visual hierarchy (use the highest tier that exists for each line)

| Tier | Type | Use for | Rules |
|---|---|---|---|
| 1 | **Real location footage** and **archival photos/film** | Real places, people, events | Licensed or public domain only; caption the source and date on screen when it adds credibility |
| 2 | **Documents, newspaper extracts, letters, records** | Proof, quotes, dates | Use real scans with a source. A recreated document must be **labelled as a reconstruction**, and real publications' names are never used on invented text |
| 3 | **Animated maps and data graphics** | Where, how far, how many, what changed | Accurate projections and numbers, sources in the description; a consistent CS VAULT map style |
| 4 | **Cinematic AI recreations** | Moments no camera captured; mystery fiction | Consistent character and location references (as in "Nobody Answered"). For real events or people: a small "AI RECREATION" label and the YouTube disclosure (section 6) |
| 5 | **Atmospheric footage** (weather, textures, light) | Transitions, mood beds | Only when it supports the line. **Never unrelated stock to fill time** |

### 4.2 Edit rules
- **Shot length:** mostly 3–6 s. Hold longer only for documents or reveals, and keep holds moving (slow push, pan, parallax).
- **Every line needs a reason for its picture.** The storyboard lists the visual and its source tier per narration line.
- **On-screen text:**
  - Dates, places and names as clean lower-left cards (2–3 s).
  - Numbers as animated counters or maps.
  - Never more than about 8 words on screen at once, except document extracts.
- **Consistent grade:** dark, filmic, teal-and-amber palette (the CS VAULT look).
- **Transitions:** cuts by default; dissolves for time passing; dips to black for chapter changes. Each carries a matched sound (swell or whoosh).

### 4.3 Sourcing and licences (logged per asset in an asset register)
- **Public domain and open sources** (check each item's licence page):
  - Wikimedia Commons (per-file licence)
  - US Library of Congress
  - US National Archives
  - NASA (public domain; no implied endorsement)
  - Internet Archive (varies by item)
  - Natural Earth maps (public domain)
  - OpenStreetMap data (ODbL: attribution required)
- **India-specific:** government and archival images often need permission or have specific terms. Check each source's terms, and never assume "government = free".
- **Stock footage:** Pexels or Pixabay video (free licences), or a paid library. Avoid identifiable people in sensitive contexts.
- **AI images:** keep the prompts and generation records (as in `03_image_prompts.md`).

---

## 5. Channel identity kit

| Element | Standard | Status |
|---|---|---|
| Logo | Winged CS shield, gold and blue (from the intro) | ✅ `video/assets/branding/CS_Vault_logo_frame.png` |
| Logo sting | 3.9 s after the hook: logo reveal plus "This is CS Vault." | ✅ `channel/branding/CS_Vault_logo_sting_4s.mp4` (re-voice with the chosen narrator) |
| Full intro (21 s) | Optional, for long documentaries only. Move its "like, share and subscribe" request to the end. | ✅ existing |
| Narrator | One locked voice (section 2) | ⏳ your pick from the auditions |
| Watermark | Small "CS VAULT" text bottom-right at about 27% opacity, or the shield icon | ✅ in use |
| Overlay typography | JetBrains Mono for data and messages; Inter / Inter Display for titles and cards | ✅ in use |
| End screen | Dark background, logo, a teaser line, subtle motif and drone, 6–10 s | ✅ template from "Nobody Answered" |
| Thumbnails | One focal subject (character, object or place), one mystery element, 3–5 words max, logo top-left, high contrast; never spoil the ending | ✅ rules from the publishing package |

---

## 6. YouTube policy points for a faceless AI channel

1. **Monetisation and "inauthentic content".** YouTube's Partner Programme rules reward original, transformative work and penalise mass-produced or repetitive content (formerly called "repetitious content"). CS VAULT stays clearly on the right side through:
   - original research and scripts
   - unique visuals per video
   - real editing and sound design
   - never uploading templated, near-identical videos
2. **Altered or synthetic content disclosure.** Tick YouTube's disclosure when realistic AI visuals depict **real people, places or events**, which is likely in documentaries. Add an on-screen "AI recreation" label on those shots. Clearly fictional sci-fi generally doesn't need it.
3. **AI narration.** Disclosing the AI voice in the description builds trust (as in the "Nobody Answered" package).
4. **Accuracy.** For documentaries:
   - Every factual claim goes into a sources and fact-check file (like `08_sources_and_fact_check.md`).
   - Contested points are presented as such.
   - Time-sensitive facts are re-checked on publishing day.

---

## 7. Production pipeline for the next documentary (faceless)

1. **Research pack:** facts, dates, names, numbers, sources; contested points flagged.
2. **Script for AI narration:** hook, chapters and close, with performance markup and the pronunciation lexicon. Target 125–140 wpm overall.
3. **Narration render:** the locked narrator voice, rendered per scene. Check the pace report and listen; fix lines, not speed.
4. **Visual plan:** for every line, the visual, its source tier, the on-screen text and the camera move.
5. **Asset gathering and licence log:** footage, archive, maps, documents, AI recreations (with references for consistency).
6. **Music and SFX plan:** intensity map, cues, ambience beds, transitions.
7. **Assemble and render:** the timeline follows the narration (re-timing, as in v2), with ducking and a continuous bed.
8. **QC:** the checklist below plus the automatic reports (pace, clarity, gaps, images present, scene order).
9. **Publishing package:** title, description, hashtags, tags, thumbnail, pinned comment, disclosure settings.

### QC checklist (every video)
- [ ] No presenter, face footage or personal recordings anywhere.
- [ ] One narrator, the locked profile; pronunciations checked against the lexicon.
- [ ] Pace: 125–140 wpm overall, no rushed or dragging sections.
- [ ] Music audible throughout; voice clarity ≥ 10 dB (speech band, median); 0 empty audio windows.
- [ ] Every shot motivated; no unrelated filler stock; AI recreations labelled where they depict real events.
- [ ] Every fact on screen and in narration sourced; dates and names correct.
- [ ] Sting after the hook; end screen; watermark; thumbnail spoiler-free.
- [ ] Licence log complete (music, footage, archive, maps, fonts).

---

## 8. Recommendations for the next documentary project

The projects available are the India Delimitation documentary (**on hold**) and the family documentary (**paused**). Neither will be touched until you say which one, or a new topic, comes next. When one is resumed, these are the changes:

| Area | Change under the faceless standard |
|---|---|
| Narration | The approved script is voiced by the locked CS VAULT Narrator (AI). The producer recording session (Delimitation `09`) is dropped; `09`'s delivery marks become TTS performance markup. |
| Visuals | Keep the approved AI images and map specs. Add **tier 1 and 2 material**: real location footage, archival photos, real document extracts with sources. Label AI recreations of real events or people. |
| Structure | Cold open hook, then the 4 s sting (not the 21 s intro), then chapters. The subscribe request moves to the end. |
| Music | The section 3 intensity map, a continuous bed, two-band ducking, a gap check. |
| QC and publishing | The section 7 checklist plus a publishing package with the synthetic-content disclosure where needed. |

**Your decisions needed:**
1. The narrator, picked by ear from `channel/voice_audition/` (or approval to audition premium `en-IN` voices).
2. Which project is next.
3. The reference video to analyse (please attach it).
