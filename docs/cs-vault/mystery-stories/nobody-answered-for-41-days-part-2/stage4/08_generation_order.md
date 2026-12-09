# Part 2 · Stage 4b — Generation order and dependencies

## Recommended order

Sessions run in this order. Within a session, generate in the listed (script) order. Sessions without a dependency can run in any order or in parallel chats.

| Step | Session | Frames | Images to upload once | Waits for |
|---|---|---|---|---|
| 1 | **A** · Wall tablet beside HALO | P10 | 2 | — |
| 2 | **B** · The ring wall: Ira standing, seated and on the floor | P11, P20, P25a, P38, P40 | 5 | — |
| 3 | **C** · Console desk: hands, bracelet and screens | P13, P19, P23, P26, P27, P42, P51 | 6 | — |
| 4 | **D** · Meera's photo and the bunk wall | P15a, P17, P18 | 6 | — |
| 5 | **E** · The galley | P24, P49 | 4 | — |
| 6 | **F** · Under the console desk: the recorder | P28, P29, P35, P44, P47 | 6 | — |
| 7 | **G** · P25b: edit of the approved P25a | P25b | 1 | P25a approved (Session B) |
| 8 | **H** · The scar in the dark | P33 | 3 | — |
| 9 | **I** · HALO close-ups | P36, P53 | 2 | — |
| 10 | **J** · The suit locker | P43 | 4 | — |
| 11 | **K** · After the climax: bracelet and bar | P45, P46 | 4 | P44 approved (Session F) |
| 12 | **L** · The last shot: window and horizon | P54 | 3 | — |

## Dependencies

| Frame | Needs first | Why |
|---|---|---|
| P25b | approved P25a | ChatGPT edit of P25a (same camera; posture and porthole light change) |
| P45 | approved P44 | Same bar, bracelet and light as the climax frame |
| P46 | approved P44 | Same grating, bar and recorder as the climax frame |
| P28, P29, P44, P47 | approved P08 ✅ | The console nook anchor (already approved) |
| P54 | approved P07 ✅ | The exterior anchor (already approved) |
| P13, P17 (and the P45 screen) | approved REF_MEERA_PHOTO ✅ | The photo on the screen / the pinned print |

Every other frame depends only on Part 1 originals and the approved Stage 4a references.

## Frames from existing approved images

- **Edit of an approved frame:** P25b (from P25a).
- **New frames anchored on an approved frame:** P28, P29, P44, P47 (P08); P45, P46 (P44); P54 (P07).
- **No generation needed if you choose the Stage 3 reuse:** P53 (reuse Part 1 S25).

## Frames with editing beyond image generation

- **P10:** The list text is added in the video edit.
- **P13:** The approved REF_MEERA_PHOTO is revealed line by line on the screen in the video edit; the image shows only soft colour bands.
- **P15a:** P15 has two halves: P15a (new, the baby's wrist) cross-dissolves into a reuse of Part 1 (S17 / the REF_IRA wrist detail), which needs no generation.
- **P17:** If ChatGPT redraws the photo on the print, the exact approved REF_MEERA_PHOTO is composited into the print by pixel edit (as for REF_WALL), not regenerated.
- **P20:** The scrolling is done in the video edit (a slow move across the still).
- **P23:** The words on the transfer card (e.g. SEALED) are added in the video edit.
- **P26:** The audio waveform on screen is a graphic added in the video edit.
- **P27:** The focus pull from hand to ring is done in the video edit.
- **P43:** The camera shake is added in the video edit.
- **P45:** Stage 3: 'REUSE P14 in screen frame + NEW · P45'. The approved photo as screen wallpaper is composited in the video edit; P45 itself is the bracelet on the bar, anchored on the approved P44.
- **P47:** Her statement and the progress text are added in the video edit.
- **P53:** Stage 3 lists 'REUSE Part 1 S25 ring close-up (or NEW · P53)'. Reusing S25 needs no generation; the prompt is here if you prefer a new frame.
- **P54:** Uses the approved P07 for the exterior. The single cold white-blue blink on the horizon is composited in the video edit, never in the image.
- **P02** (done, pending): fingertip release and glow-down animated in Stage 5 from the approved P01 (`07_stage5_edit_notes.md`).
- **P14** (done): it is the approved REF_MEERA_PHOTO; the Ken Burns move is done in the edit.

## Script order with sessions

P10 (A) → P11 (B) → P13 (C) → P15a (D) → P17 (D) → P18 (D) → P19 (C) → P20 (B) → P23 (C) → P24 (E) → P25a (B) → P25b (G) → P26 (C) → P27 (C) → P28 (F) → P29 (F) → P33 (H) → P35 (F) → P36 (I) → P38 (B) → P40 (B) → P42 (C) → P43 (J) → P44 (F) → P45 (K) → P46 (K) → P47 (F) → P49 (E) → P51 (C) → P53 (I) → P54 (L)
