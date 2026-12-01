# Prototype "The Replay": your preparation guide

**What this prototype is:** a 20–25 second test scene, built around about 15 seconds of your real voice.

**What it tests:**
- animation quality and character consistency
- expressions and movement
- voice sync, subtitles and sound
- the overall look of "Lamplight Cutout"

**What it is not:** the first video, or the character library.

---

## 1. What you need to record (about 15 minutes in total)

| # | What | Device | Takes |
|---|---|---|---|
| A | The **narration** (section 2) | **Phone microphone** | 2 takes |
| B | The **narration** again | **USB-C earphones** (the mic on the cable), plugged into the same phone | 2 takes |
| C | **Room tone**: 10 seconds of silence in the same room | Phone mic, then earphones | 1 each |
| D | **Kabir's voice-note line** (section 2), for the lip-sync test | Whichever device sounds better to you | 2 takes |

Use the same room, the same time of day and the same distance for A and B, so the comparison is fair.

**About D:** Kabir is a man of about 30–35. If your voice doesn't suit him, that's completely fine for this test,
because we're testing whether his mouth moves in sync with real speech. You can also ask a friend to say it. If you'd
rather skip D, I'll show his message as text instead, but then we can't test lip-sync.

---

## 2. The exact words

### The narration (A and B), about 15 seconds

Read it calmly, like you're telling a friend something at night. Use your natural voice and accent.
- `/` means a short pause, about half a second.
- `//` means a longer pause, about one second.

> It's almost two in the morning. / The evening went well. //
> But one sentence keeps coming back. / The same few seconds… / again, / and again. //
> Here's the strange part. / The other person is probably not replaying it at all.

(37 words. There are no difficult names or terms.)

**How the words line up with the picture:**

| Words | What you'll see |
|---|---|
| "It's almost two in the morning. The evening went well." | Asha awake in bed, phone glowing, lamp light, the camera slowly moving in |
| "But one sentence keeps coming back… again, and again." | Her bedroom wall becomes a small **private cinema**. A two-second café memory plays, rewinds and plays again; each time Kabir's face on her screen looks colder and less real. |
| "Here's the strange part." | Everything freezes, and the **blue signal line** draws across the frame |
| "The other person is probably not replaying it at all." | A simple two-bar visual (*how big it feels to you* / *how big it is to them*), then a cut to Kabir in his kitchen, smiling and recording a voice note |

### Kabir's line (D), about 3 seconds

> Hey, that was really fun tonight. / Let's do it again soon.

Say it warmly and casually, like a real voice note to a friend.

**A note on the prototype's wording:** it is a test script only. The final video's script will be researched, written
and approved separately. Nothing here makes a research claim: the bars show a feeling, not data.

---

## 3. How to record

**The room:**
- Pick a small room with soft things: a bedroom with curtains, a bed and clothes. A wardrobe with the door open,
  speaking into the clothes, works very well.
- Avoid kitchens, bathrooms and bare rooms, which echo.
- Turn off fans, AC and the TV. Close windows. Put the phone on **Do Not Disturb** or airplane mode.

**The phone microphone (A):**
- Hold the phone, or prop it on books, **15–20 cm (about one hand-span) from your mouth**, slightly below your chin and
  pointed at your mouth.
- Don't touch or move the phone while speaking.
- Speak slightly *past* the microphone, not straight into it. This avoids "p" and "b" pops.

**The USB-C earphones (B):**
- Plug them into the phone. Most recorder apps then use the earphone mic automatically.
- **Check this:** record 3 seconds, tap the cable mic lightly, and listen back. If you hear the tap, the earphone mic
  was used.
- Let the mic hang naturally near your chin, and **hold the cable still**, because cable rubbing is the most common
  problem.
- Don't let it touch your collar or a beard.

**For each take:**
1. Press record, and wait 2 seconds.
2. Say the take name out loud ("phone, take one"), then wait 2 seconds.
3. Read the text.
4. Wait 3 seconds, then stop.
5. If you stumble, just pause and say that sentence again. I'll cut the mistakes; you don't need to restart.

**Room tone (C):** record 10 seconds of silence while sitting exactly as you were, without speaking.

**Delivery:**
- slower than normal conversation
- warm, not dramatic
- keep the pauses
- don't imitate any accent
- sip some water before you start

---

## 4. App and file format

**Use the best quality your app allows. You don't need to buy anything.**

| Phone | Free app | Setting |
|---|---|---|
| **Android** | The built-in recorder, or a free WAV recorder app | Choose **WAV**, 48 kHz (or 44.1 kHz), **mono**, if offered |
| **iPhone** | **Voice Memos** (built in) | Settings → Voice Memos → Audio Quality → **Lossless** |

- **Best:** WAV, 48 kHz, mono.
- **Also fine:** high-quality M4A or AAC, if your app can't do WAV. I'll convert it.
- **Please don't:** send WhatsApp voice notes or compressed MP3s. They lose too much detail for a fair comparison.

---

## 5. File names

| File | Name |
|---|---|
| Phone mic, take 1 | `proto_narration_phone_t1.wav` |
| Phone mic, take 2 | `proto_narration_phone_t2.wav` |
| Earphones, take 1 | `proto_narration_earphones_t1.wav` |
| Earphones, take 2 | `proto_narration_earphones_t2.wav` |
| Room tone, phone | `proto_roomtone_phone.wav` |
| Room tone, earphones | `proto_roomtone_earphones.wav` |
| Kabir line, take 1 | `proto_kabir_t1.wav` |
| Kabir line, take 2 | `proto_kabir_t2.wav` |

(Use `.m4a` instead of `.wav` if that's what your app produces.)

---

## 6. Where to save and send the files

1. **Keep the originals** in a folder on your phone or computer called `CS VAULT/Inside the Quiet Mind/prototype`.
2. **Send them to me** by attaching them in this chat, as you did with the images.
3. If the chat won't accept audio files, use the GitHub repository instead:
   - branch `claude/cool-pasteur-7jhh05`
   - folder `psych/prototypes/the-replay/voice/raw/`
   - go to **Add file → Upload files**
   - tell me when it's done

I'll place every file in `psych/prototypes/the-replay/voice/raw/` in the project.

---

## 7. What I will create (prototype only)

**Audio:**
- **Microphone comparison report:**
  - noise level, clarity (voice band), echo, plosives and loudness for each device
  - a cleaned version of each, so you can hear both before and after processing
  - my recommendation, which you confirm by listening
- **Voice processing:** clean-up (noise reduction learned from your room tone, high-pass, gentle de-essing, loudness),
  then word-by-word alignment to the text above

**Visuals:**
- **Two character sheets:** Asha and Kabir as adults (about 30 and about 32), in the Lamplight Cutout style
  - front and ¾ views
  - the expressions the prototype needs: neutral, worry, cringe, soft smile; for Kabir, smile, talking and amused
  - mouth shapes for speech
- **Three style frames:** bedroom at night, Kabir's kitchen, and the private cinema, as still images, so we can judge
  the look before motion

**The prototype video:** about 22 seconds, 1920×1080, 30 fps, built in Remotion. It includes:
- breathing, blinking and gaze
- pose changes on your words
- a camera push and parallax
- the private cinema device, rewind and replay
- the blue signal line and the two-bar visual
- Kabir's lip-sync from your recording
- burned-in subtitles (plus an SRT)
- soft music and sound effects: clock, phone glow, rewind, a kitchen tap, the voice-note send

**Checks:**
- a technical QC report (sync, subtitles, audio levels, frame rate, glitches)
- the measured render time, so we know what a full video will take

**Files** (a small, clean structure that the real system can grow from):

```
psych/
  brand/palette.json                     colours and fonts (first draft)
  library/characters/asha/  kabir/       only the parts this prototype needs
  library/environments/bedroom-night/  kitchen-night/  cafe-memory/
  library/devices/                       PrivateCinema, SignalLine, BarCompare, Subtitle
  remotion/                              the Remotion project (one composition: TheReplay)
  tools/                                 voice clean-up, mic comparison, alignment, lip-sync, QC
  prototypes/the-replay/
    voice/raw/  voice/clean/            your recordings and the processed versions
    build/                              word timings, mouth timings, subtitles, mix
    out/                                prototype video, style frames, character sheets, reports
```

**Not included yet:**
- the full character library
- the walk cycle
- other rooms
- the first video's research and script

---

## 8. What you'll review when it's ready

**Audio:**
- [ ] Which device sounds better (phone or earphones), in both raw and cleaned versions? Is the cleaned voice natural,
      still clearly you?
- [ ] Is anything distracting: echo, hiss, pops, a "processed" sound?

**Characters:**
- [ ] Do Asha and Kabir look like **adults**, not childish, not generic, not "template"?
- [ ] Do they feel Indian, natural and distinct from each other?
- [ ] Are they consistent between shots and expressions?
- [ ] Do the expressions (worry, cringe, soft smile) read clearly but subtly?

**Motion:**
- [ ] Does anything look frozen, or does too much move?
- [ ] Do the camera moves feel cinematic and calm?
- [ ] Does Kabir's mouth match his words naturally?

**Story devices:**
- [ ] Is the private cinema and the replay clear without explanation?
- [ ] Does the blue signal line feel special and meaningful?

**Subtitles and sound:**
- [ ] Do the subtitles match your words exactly and appear on time?
- [ ] Are they easy to read on a phone?
- [ ] Does the music and sound support the moment without covering your voice?

**Style and originality:**
- [ ] Is it *recognisably CS Vault*?
- [ ] **Side-by-side check:** compare a few frames with Koo Psychology and 1–2 other animated psychology channels. If
      anything looks similar, we change it.
- [ ] **Would you be proud to publish 10 minutes of this?**

**The decision afterwards:**
- **approve**, and we build the reusable system
- **adjust**, and we revise the style or rigs and test again
- **rethink the approach**

---

## 9. Your checklist

- [ ] Find a quiet, soft room, with the phone on Do Not Disturb
- [ ] Set the recorder app to WAV or Lossless if possible
- [ ] Record A: phone, narration × 2
- [ ] Record B: earphones (check the mic is active), narration × 2
- [ ] Record C: room tone × 2, one per device
- [ ] Record D: Kabir's line × 2 (optional, but recommended)
- [ ] Name the files as in section 5
- [ ] Send them here, or upload them to GitHub
