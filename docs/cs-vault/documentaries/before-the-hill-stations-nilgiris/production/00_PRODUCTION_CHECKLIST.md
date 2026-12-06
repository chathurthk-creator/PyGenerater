# Production checklist: CS VAULT DARK FILES · Episode 01
## *The Land They Refused to Sell | The Forgotten Mystery of the Nilgiris*
(working title; previously *Before the Hill Stations*)

**Status: REVIEW CUT, not for publication.** The script isn't locked, the Toda community review hasn't started, the Vasamalli quotation isn't cleared, and the narrator, title and thumbnail aren't confirmed. Everything below is built so that any of those decisions can change the film without starting over.

---

## 0. Dark Files re-edit (this version)

The re-edit reuses the existing images, narration, score, maps and timeline; nothing was restarted. What changed:

| Item | What was done |
|---|---|
| Animated logo intro (0:00–0:04.6) | Built frame by frame from the **official logo frame** (`CS_Vault_logo_frame.png`), with no redrawing. Effects: an exposure reveal (the brightest parts first), a light streak along the logo's own light line, controlled bloom limited to the gold and feathers, one specular sweep, a slow uniform push back to the full frame, and faint light motes for depth. Every transform is uniform scaling, so the design, colours, proportions and lettering are unchanged; QC measures this on the delivered MP4. Sound: rising air, a low impact and a shimmer, made in code. The old 4 s sting is no longer used. |
| Headphones card (0:04.6–0:08.2) | "For the best experience, wear headphones." Serif italic on a dark textured background, with a line-drawn headphone icon and a soft two-note chime panned left to right. No logo, no call to action. |
| Hook (from 0:08.2) | A 1-second breath of black, then the approved first line from 0:09.2, with no greeting. It now opens on Barron's 1837 *Kandelmund* aquatint, the strongest image of the place itself, under a low pulse and a rising tension tone. **The narration is unchanged** (the script's own opening). |
| Series card (0:54) | "CS VAULT DARK FILES · EPISODE 01", then the title and subtitle over faint plateau contours. It appears **once**, replacing the old logo sting. The logo appears only at the start and the end. |
| Chapter cards | Case-file treatment: amber corner brackets, the title typed letter by letter with soft typewriter clicks, and a transition whoosh. The chapter titles are unchanged. |
| Ending | The closing narration, a 1.2 s pause, then the animated logo, which settles upward under "CS VAULT DARK FILES", "MORE FROM THE VAULT" and a quiet "Subscribe for the next file". |
| Thumbnail | The approved design is unchanged: "WHO OWNS A HILL?", the Kandelmund aquatint and the original logo. A small "CS VAULT DARK FILES · EPISODE 01" tag is added top right. |
| Review marks | **Both kept**: the "REVIEW CUT" corner mark (on every frame, logo included) and the ch. 4 "⚑ Passage pending community review" tag. |
| Footage | No new moving footage was added. None cleared for commercial use was found (see §3). **No AI video and no AI images are used.** |

**Title accuracy note (for your decision; nothing was changed).** *The Land They Refused to Sell* is accurate for the 1837 refusal of the money. The land was still ceded in 1840, and the narration says so plainly. Viewers who read only the title could take it to mean the Todas kept the land. The narration corrects this, so the title can stand. If you want it tighter, alternatives that keep your wording include "The Land They Refused to Sell, and Lost Anyway" or "The Money They Refused". These are suggestions only.

## 1. Script check (Stage 1)

| Check | Result |
|---|---|
| Latest script | `05_narration_script_draft2.md` (draft 2). **There is no Draft 3.** The production brief asked me to confirm the "Draft 3 corrections". No Draft 3 file or notes exist in the repo or this session, so **draft 2 is used word for word**. If Draft 3 notes exist somewhere else, send them; the narration is generated from `narration/script_blocks.json`, so a revised block can be regenerated in minutes. |
| Your 5 draft-1 notes are in draft 2 | ✅ Opening: "…would become part of Ooty". ✅ Ch. 4 framed as "what the Todas reported to colonial officials", with the ⚑ marker. ✅ Runtime recalculated. ✅ The 1848 map is a schematic only, and there's no image of the 1837 statement. ✅ Outreach commitments unchanged. |
| 1836 / 1837 / 1840 kept apart | ✅ In the narration, and on screen through the timeline bar (only the current year is lit). The close says plainly that the cantonment land was ceded in 1840. |
| Narration text | Taken unchanged from draft 2: 62 blocks, 1,917 words. Pronunciation help (for example, "Ootacamund" sent to the voice as "Ootakamund") is applied **only to the text given to the voice engine**; the script isn't changed. See `tools/narration.py`, `RESPELL`. |
| Verification log | `02_verification_log.md`: all 9 Section 8 items closed (verified, reworded, or dropped). Item 6 (map rights) is still an action, so the map is shown as a schematic. |
| Community review | `03_community_outreach.md`: **the letter hasn't been sent yet.** It must come from your CS VAULT account; I can't send email. **The Kandelmund passage (ch. 4) stays marked ⚑ pending community review**, in the script and in this cut, where an on-screen review slate is burned in (see §4). |

## 2. Approvals you still need to give

| # | Decision | Default used in this review cut | Why it matters |
|---|---|---|---|
| A1 | **Lock the script** (after the community review, or after the review period ends with every attempt logged) | Draft 2, unlocked | No publishing until then |
| A2 | **Send the outreach letter** (`03`) and log the replies | Not sent | Starts the review clock |
| A3 | **Narrator: audition 03 or 04** | The master uses **04 (`hm_omega`, Indian English)**. A full alternative narration with **03 (`bm_fable`)** is delivered so the film can be re-mixed in one command. | One consistent voice per film |
| A4 | **Replacing AI "Recreation" scenes** (see §3) | Replaced by real archive, present-day photographs and designed graphics. **No Recreation shots appear in this cut.** | The script's visual notes call for Recreations; I can't generate photoreal images here |
| A5 | **Vasamalli Kurtozen quote** (ch. 7) | Included, credited to Mongabay India (2019), subject to her permission (`03`) | Permission requested in the outreach plan |
| A6 | **Ouchterlony 1848 map**: request reproduction rights (BL, TNSA, NCBS) | Labelled schematic only | Required by your draft-2 note |
| A7 | **End-screen "next video"** | "MORE FROM THE VAULT" plus a subscribe line (Dark Files outro) | Add a YouTube end-screen element pointing at the next file once it exists |
| A8 | **Final title and thumbnail text** | "The Land They Refused to Sell \| The Forgotten Mystery of the Nilgiris"; thumbnail "WHO OWNS A HILL?" (1837 Kandelmund aquatint, original logo, Dark Files tag) | To be confirmed by you; see the title accuracy note in §0 |

## 3. What this environment cannot do (stated plainly)

| Requested | Supported? | What was done instead |
|---|---|---|
| **Photoreal AI images** (16:9 Recreations) | **No.** There's no image-generation model or API in this session. | Every Recreation slot uses (a) real archive (pre-1930 public domain or CC0 museum scans), (b) present-day CC0/CC BY photographs, or (c) **designed graphics** (maps, typed quote cards, timelines, a schematic). Graphics are labelled "Illustration" or "Schematic", never "Recreation", because they aren't AI scenes. `02_scene_plan.md` lists the Recreation prompts, so they can be made elsewhere and dropped in. |
| **AI video** | **No.** No video model here. | Still images with controlled camera moves (push-in, pull-out, pan, tilt, slow parallax drift), plus synthetic mist and grain overlays generated in code. |
| **Pexels / Pixabay** | **No.** Both block automated access; their APIs need a key that this session's credential tool can't pass in their header or query format. | Wikimedia Commons (licence checked file by file) and the Rijksmuseum (CC0, via Commons). **If you want real moving footage**, download clips from Pexels or Pixabay yourself and upload them; the renderer accepts MP4 shots with no other changes. |
| **Moving footage of the Nilgiris** | **Almost none is cleared.** The Commons clips are vertical, or CC BY-SA (share-alike, which we avoid). Internet Archive films are non-commercial or of unknown licence. | Stills with camera moves (see above) |
| **British Library website** (Barron plate record) | Blocks automated access | Plate identity confirmed from the BL catalogue reference X664(5), cited through search results. The image comes from Commons (public domain, published 1837). |
| **Commercial music libraries** | Not used | An **original score synthesised in code** for this film. You own it outright; there's no third-party licence and no Content ID risk. |
| **Sending email** | No | You send the outreach letter |
| **Full-resolution originals from Wikimedia Commons** | Partly. The upload server rate-limited this session hard (HTTP 429). | Files were taken as Wikimedia's standard 3840 px or 1920 px renditions, or at their original size when smaller. All 66 planned images arrived and open. Thirteen archive originals are smaller than 1920×1080 (the smallest is 320 px wide). They are **framed over a blurred copy of themselves**, at no more than 2.2× enlargement, rather than blown up to fill the frame. |
| **A second full render (narrator 03)** | Time and CPU only | The 03 narration, timeline and finished mix are delivered. The picture renders with `python3 tools/render.py bm_fable` (30–40 min) and muxes the same way. |

## 4. Rules built into the edit

- No sacred dairies, temples, rituals, funerals, ritual objects or restricted places, archival or modern. Commons files showing funerals, "cathedral/temple of the Todas", ritual implements (*tude*) or dances were excluded. The temple in ch. 4 is **only named in the narration, never shown.**
- No invented people. The only faces are real 19th-century photographs, credited, and they are never shown as the named individuals in the story. **No archive portrait is presented as Goondoogul, Sullivan or any other named person.**
- The 1837 statement appears **only as typed text on a plain background**. There's no document, facsimile or "aged paper" effect.
- The 1848 map appears only as a schematic labelled *"Schematic based on J. Ouchterlony's survey, 1847–48: not the original map"*.
- Every archival image carries a lower-corner source line (creator, date, holding institution). Present-day photos are labelled "Present day".
- **⚑ Ch. 4 passage:** besides the held bottom-third attribution the script specifies, a small corner tag, *"Passage pending community review"*, is burned into **this review cut only**.
- Licences: only **public domain, CC0 and CC BY**. **CC BY-SA and GFDL are excluded**, because share-alike would apply to the whole synced video. Each asset is in `LICENCE_REGISTER.csv`.

## 5. Production checklist

| Stage | Item | Status |
|---|---|---|
| 1 | Script, verification and outreach review; approvals list | ✅ this file. Draft 2 used verbatim (no Draft 3 exists). |
| 1 | Citation fix found during production | ✅ Sullivan's letter is on **p. 329** of Grigg (1880), not p. 330. Corrected in `../02_verification_log.md` (rows 31 and 45) after checking the scan. |
| 2 | Scene plan | ✅ `02_scene_plan.md` (every shot, timecode, move, on-screen label) |
| 2 | Archive and present-day stills in `assets/images/S##/` | ✅ 66 images (51 Commons, 15 Internet Archive page scans); 61 used in the cut |
| 2 | Maps and graphics | ✅ drawn in `tools/render.py`; relief from open elevation data (`tools/dem.py`) |
| 2 | AI "Recreation" images | ❌ not possible here (no image model); none used; prompts are in `02_scene_plan.md` |
| 3 | Footage | ❌ none cleared (see §3); stills with controlled moves instead |
| 3 | Music | ✅ original score, synthesised in code (`tools/score.py`); no third-party licence and no Content ID exposure |
| 3 | SFX | ✅ wind and bell synthesised in code; no third-party recordings |
| 3 | Licence register and credits | ✅ `LICENCE_REGISTER.csv` (every asset, with a `used_in_cut` column), `CREDITS.md` |
| 4 | Narration: 04 master, 03 alternative, one WAV per chapter | ✅ `narration/hm_omega/`, `narration/bm_fable/` (48 kHz, −18 LUFS per chapter). Whisper QC per block: no missing words. 04 runs at 136 wpm with pauses; 03 at 127 wpm, below target (see `QC_REPORT.md`) |
| 5 | Edit, mix, render 1920×1080 at 30 fps | ✅ Dark Files master (04) rendered and muxed, with the logo animation inside the render; the 03 mix was rebuilt on the new structure, picture not rendered |
| 5 | Dark Files branding: logo intro, headphones card, series card, typed chapter cards, outro | ✅ `tools/brand.py`; checked on the delivered MP4 by `tools/qc_brand.py` |
| 6 | QC report | ✅ `QC_REPORT.md` |
| 7 | Thumbnail, YouTube description (DRAFT), delivery ZIP | ✅ `delivery/` |
| — | **Publication** | ⛔ **Not approved.** Kandelmund (ch. 4) is pending community review; the script isn't locked. This is a **review cut** with a burned-in "REVIEW CUT" mark. |
