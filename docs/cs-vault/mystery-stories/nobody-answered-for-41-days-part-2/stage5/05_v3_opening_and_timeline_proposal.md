# Part 2 v3 (proposed): 20 s branded opening and updated timeline. For your approval before the full render.

Prepared 12 Dec 2026, in answer to your request to extend the CS VAULT intro, add the headphone message, and keep the hook first.

**What exists now:**
- An **opening preview** with the final mix: `stage5/v3/work/render/NobodyAnswered41Days_Part2_v3_OPENING_PREVIEW.mp4` (0:00–0:39.4: hook → intro → headphone card → title → the start of P05).
- A **frame sheet** of that preview: `stage5/v3/opening_preview_sheet.jpg`.
- **This timeline.**

**Not done:** the full v3 MP4 is not rendered yet. The v2 7-minute MP4 and the 11:52 archive are unchanged.

## 1. The new opening (0:00–0:29.4)

| Time | Segment | Picture | Sound |
|---|---|---|---|
| 0:00.0–0:06.5 | **Hook** (unchanged): P01, P02 | The key press, the recorder log line; P02 glow-down to black | Sub drone and glass tone; "She thought she was lying."; true silence |
| 0:06.5–0:21.5 | **CS VAULT intro, 15.0 s** (new) | see §2 | see §3 |
| 0:21.5–0:26.5 | **Headphone card, 5.0 s** | Headphone icon and the exact line **"For the best experience, wear headphones."**, a thin gold rule, a soft glow on the icon, fade in and out | A wide, slow air swell over a faint warm low tone; no hit |
| 0:26.5–0:29.4 | **Episode title** (unchanged) | NOBODY ANSWERED FOR 41 DAYS · PART 2 · SOMEONE HAD TO ANSWER, over Part 1 S35 | Deep swell |
| 0:29.4 → | Story continues with P04 | | |

**How I read "20 seconds":**
- I made the **whole branded opening 20.0 s**: the 15.0 s logo intro plus the 5.0 s headphone card. This keeps your figure of 18 extra seconds over the old 2 s sting.
- If you want the **logo intro alone** to run 20 s, with the headphone card added on top, the runtime rises by another 5.0 s (see §4).

## 2. CS VAULT intro: picture (15.0 s)

It is built only from the **approved CS VAULT artwork** (`stage5/assets/branding/CS_Vault_logo_frame.png`). The shield, wings and wordmark are separated from it by a brightness key and shown exactly as drawn; nothing in the logo is redrawn.

| Time in intro | What happens |
|---|---|
| 0.0–1.4 | Out of black: a deep-blue field. Gold and blue light particles drift in. |
| 0.8–4.6 | The particles slowly gather into the shape of the shield and wings, and the camera eases back. |
| 3.9–5.2 | The shield and wings form out of the particles. **At 5.0 s the mark locks**, with a soft bloom of light. |
| 5.6–7.0 | A narrow light sweep crosses the gold and the wings. |
| 6.8–8.4 | The **CS VAULT** wordmark is revealed left to right by a travelling gold light. |
| 8.0–10.4 | The rest of the approved artwork blooms in behind: deep space, the blue ring, the platform and the tagline. |
| 9.5–10.6 | **ORIGINALS** appears under the wordmark, on a soft dark band for legibility, with gold rules either side. Together they read **CS VAULT ORIGINALS**. |
| 9.0–15.0 | A slow push in. A second, softer sweep crosses the mark and wordmark at 12 s. |
| 13.6–15.0 | Fade to black. |

**To avoid a generic YouTube intro:**
- no spinning, glitch or flash cuts;
- no stock "whoosh-boom";
- one deliberate build, one impact and a long, calm hold on the full approved artwork.

## 3. CS VAULT intro: sound (original, `_build/stage5_v3/synth_v3.py`)

All of it is original numpy synthesis: no samples and no licensed music.

| Time | Sound |
|---|---|
| 0–5.0 s | A sub rising out of nothing, high air and a pale tone cluster, and a reversed "breath" leaning into the impact |
| 5.0 s | One deep, soft hit and a metallic bloom with a long tail, as the shield locks |
| 5.6 s and 12.0 s | A narrow, airy shimmer for each light sweep |
| from 6.8 s | A warm E-flat major chord swells under the wordmark and sustains |
| 9.6 s | Three soft gold chimes (G, B-flat, E-flat) on **ORIGINALS** |
| 13.6–15.0 s | A slow fade into near silence before the headphone card |

**Levels** were measured on the master over 3-second windows:
- the intro peaks at about −13.3 LUFS, just under the narration around it (about −12);
- the headphone card sits at about −21.5 LUFS, which is subtle.

The whole master is still −14.3 LUFS integrated with a true peak of −1.4 dBTP.

## 4. Runtime

| | Runtime |
|---|---|
| Current v2 | 6:58.2 |
| − old 2 s logo sting + 20 s branded opening (15 s intro + 5 s headphone card) | +18.0 s → 7:16.2 |
| − recovered from redundant visual holds (§5) | −4.0 s |
| **v3 as proposed (measured from the new timeline)** | **7:12.2** (432.2 s) |
| Optional: also overlap the P22 inbox hold with the narration (§5) | 7:10.7 |
| Alternative: 20 s logo intro **plus** the 5 s headphone card | 7:17.2 (or 7:15.7 with the P22 option) |

**This is over 7:00.** Here is why, as you asked, instead of compromising the story:
- Of the 418 s in v2, **293 s is recorded voice**.
- Most of the rest is on-screen reading time, at the same reading rule as before, and the approved designed silences.
- Scene joins are already only 0.25 s.
- **Dissolves add no time:** they overlap the shots on either side, so shortening or removing transitions recovers nothing.
- Reaching 7:00 would need about 12 more seconds. That can only come from dialogue, reading time, the approved silences or the intro itself, which you asked me not to touch. So I have not.

## 5. Where the 4.0 s comes from, and what was considered and left alone

**Applied in the proposed timeline:**
- **P23 (−2.0 s):** the card "HALO → FLIGHT MEDICINE · DAILY REPORT 4 · SEALED" used to hold alone for 2 s before the narrator said "Every night, HALO sent Earth a sealed report on her." It now appears with that line and stays on screen while it is spoken. It is the same information, so the card is still easy to read.
- **P26 (−2.0 s):** the "MEERA · AUDIO 0:21" card held alone for 2 s before "It wasn't text. So Meera sent her voice." It now appears with that line. The card stays up until Meera's voice starts, as before.

**Optional, not applied (−1.5 s):**
- **P22:** the narrator could start 1.5 s earlier over the inbox message "MERIDIAN. WE CAN HEAR YOU. KEEP THE DISH WHERE IT IS."
- The message would still be on screen for about 4.7 s after it settles, but the viewer would be reading it while the narrator speaks.
- Because this message is the plant for the 312th reveal, I recommend leaving it as it is.

**Considered and kept (I don't recommend cutting them):**
- **Story screens kept at full reading time:** Okafor's messages (P08, P41, P50, P52), the rules (P10), Meera's text (P16), HALO's report (P39), the outbox and the tamarind question (P21, P24), and "Just me." (P06).
- **Approved designed silences:** P02, P33, P35, P37, P53 and P54.
- **The "1" in P31** and **the 312th card** are the two biggest beats.
- **The pry-bar holds** (P44 creak, P46 ring), the P11 ring hold and the P25 time-lapse wait are all under 1 s each and are part of the approved pacing.
- **The 5 s end card** keeps room for YouTube end-screen elements, which need at least 5 s.

## 6. Updated timeline (v2 → v3)

| Scene | v2 start | v2 length (s) | v3 start | v3 length (s) | change (s) |
|---|---|---|---|---|---|
| P01 | 0:00.0 | 3.9 | 0:00.0 | 3.9 |  |
| P02 | 0:03.9 | 2.6 | 0:03.9 | 2.6 |  |
| O1 | 0:06.5 | 2.0 | 0:06.5 | 15.0 | +13.0 |
| O2 | (new) |  | 0:21.5 | 5.0 |  |
| P03 | 0:08.5 | 2.9 | 0:26.5 | 2.9 |  |
| P04 | 0:11.4 | 7.0 | 0:29.4 | 7.0 |  |
| P05 | 0:18.4 | 7.6 | 0:36.4 | 7.6 |  |
| P06 | 0:26.0 | 7.6 | 0:44.0 | 7.6 |  |
| P08 | 0:33.6 | 8.4 | 0:51.6 | 8.4 |  |
| P10 | 0:42.0 | 6.2 | 1:00.0 | 6.2 |  |
| P11 | 0:48.2 | 7.2 | 1:06.2 | 7.2 |  |
| P13 | 0:55.5 | 2.8 | 1:13.5 | 2.8 |  |
| P14 | 0:58.2 | 9.8 | 1:16.2 | 9.8 |  |
| P15 | 1:08.1 | 8.8 | 1:26.1 | 8.8 |  |
| P16 | 1:16.9 | 7.1 | 1:34.9 | 7.1 |  |
| P18 | 1:23.9 | 7.2 | 1:41.9 | 7.2 |  |
| P21 | 1:31.1 | 14.4 | 1:49.1 | 14.4 |  |
| P22 | 1:45.6 | 11.5 | 2:03.6 | 11.5 |  |
| P23 | 1:57.1 | 8.5 | 2:15.1 | 6.5 | -2.0 |
| P24 | 2:05.6 | 10.8 | 2:21.6 | 10.8 |  |
| P25 | 2:16.4 | 3.9 | 2:32.4 | 3.9 |  |
| P26 | 2:20.3 | 17.3 | 2:36.3 | 15.3 | -2.0 |
| P27 | 2:37.6 | 10.9 | 2:51.6 | 10.9 |  |
| P28 | 2:48.5 | 13.4 | 3:02.5 | 13.4 |  |
| P30 | 3:01.9 | 5.0 | 3:15.9 | 5.0 |  |
| P31 | 3:06.9 | 7.1 | 3:20.9 | 7.1 |  |
| P32 | 3:14.0 | 8.7 | 3:28.0 | 8.7 |  |
| P33 | 3:22.7 | 13.0 | 3:36.7 | 13.0 |  |
| P35 | 3:35.7 | 15.7 | 3:49.7 | 15.7 |  |
| P36 | 3:51.4 | 8.1 | 4:05.4 | 8.1 |  |
| P37 | 3:59.4 | 8.3 | 4:13.4 | 8.3 |  |
| P38 | 4:07.7 | 7.2 | 4:21.7 | 7.2 |  |
| P39 | 4:14.9 | 9.9 | 4:28.9 | 9.9 |  |
| P40 | 4:24.8 | 8.4 | 4:38.8 | 8.4 |  |
| P41 | 4:33.2 | 12.9 | 4:47.2 | 12.9 |  |
| P42 | 4:46.1 | 4.5 | 5:00.1 | 4.5 |  |
| P43 | 4:50.5 | 4.2 | 5:04.5 | 4.2 |  |
| P44 | 4:54.8 | 17.9 | 5:08.8 | 17.9 |  |
| P45 | 5:12.6 | 9.1 | 5:26.6 | 9.1 |  |
| P46 | 5:21.8 | 2.4 | 5:35.8 | 2.4 |  |
| P47 | 5:24.2 | 18.4 | 5:38.2 | 18.4 |  |
| P48 | 5:42.6 | 6.2 | 5:56.6 | 6.2 |  |
| P49 | 5:48.8 | 11.7 | 6:02.8 | 11.7 |  |
| P50 | 6:00.5 | 9.4 | 6:14.5 | 9.4 |  |
| P51 | 6:09.9 | 4.5 | 6:23.9 | 4.5 |  |
| P52 | 6:14.4 | 19.5 | 6:28.4 | 19.5 |  |
| P53 | 6:33.9 | 10.5 | 6:47.9 | 10.5 |  |
| P54 | 6:44.3 | 8.9 | 6:58.3 | 8.9 |  |
| E1 | 6:53.2 | 5.0 | 7:07.2 | 5.0 | |

Total: **v2 418.2 s (6:58.2) → v3 432.2 s (7:12.2)**.

**Every scene after the opening starts 18.0 s later**:
- P23 onward: 16.0 s later, after the P23 saving;
- P26 onward: 14.0 s later, after the P26 saving.

The music, sound effects and silences have been re-placed on the new timeline. The cue logic is unchanged.

## 7. What I need from you

1. **Approve the opening** as shown in the preview: hook → 15 s CS VAULT intro → 5 s headphone card → title. Or tell me to make the logo intro alone 20 s (7:17.2).
2. **Approve the two 2 s overlaps** (P23, P26). Should the P22 option also be applied (7:10.7)?
3. **Accept a runtime over 7:00** (7:12.2 as proposed).

When you approve, I will render the full MP4, re-run the full audio and video QC, and send the MP4, QC report and contact sheet. **P02 stays pending** your review.
