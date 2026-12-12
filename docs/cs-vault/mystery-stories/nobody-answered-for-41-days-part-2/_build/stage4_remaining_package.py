"""Stage 4b: the complete package for every frame not yet generated.

Builds on the frame data in _build/stage4_scene_prompts.py (which it runs first, so the 07_ documents stay current)
and on the approved Stage 3 data (read-only). The frames are organised into ChatGPT sessions: each session uploads
its reference images once, then generates its frames one prompt at a time.

Writes:
  stage4/08_remaining_frames_prompts.md      master document, all remaining frames in script order
  stage4/08_reference_attachment_guide.md    every reference, verified, with per-session upload order
  stage4/08_generation_checklist.md          acceptance checklist for each remaining frame + tracker of all 38
  stage4/08_generation_order.md              sessions, dependencies and generation order
Optional:  --bundle <zip>  also writes a zip of byte-identical reference copies, one folder per session.

Run from the part-2 folder:  python3 -I _build/stage4_remaining_package.py [--bundle out.zip]
"""
import hashlib, io, os, re, subprocess, sys, zipfile, contextlib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S4 = os.path.join(ROOT, "stage4")
REPO = subprocess.run(["git", "-C", ROOT, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
P1_BRANCH = "origin/claude/cs-vault-family-estrangement-doc-4aylua"
P1_DIR = "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets"

# Run the 07 generator (keeps its documents current) and take its data.
G = {"__name__": "stage4_scene_prompts", "__file__": os.path.join(ROOT, "_build", "stage4_scene_prompts.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open(G["__file__"], encoding="utf-8").read(), G["__file__"], "exec"), G)
F, REF, SC, TIMES, STATUS = G["F"], dict(G["REF"]), G["SC"], G["TIMES"], G["STATUS"]
STYLE, IRA, HALO, AVOID, moment = G["STYLE"], G["IRA"], G["HALO"], G["AVOID"], G["moment"]
FB = {f["id"]: f for f in F}

# ---------------------------------------------------------------- approved frames used as anchors
ANCHOR = {
 "A:P07": ("scenes/P07.webp", "your APPROVED Part 2 frame P07: the station exterior at night, the white dish on the lattice mast aimed up at a tiny pale-blue Earth, red mast beacon, gas giant low at the right, empty jagged ridge horizon"),
 "A:P08": ("scenes/P08.webp", "your APPROVED Part 2 frame P08: the console nook at night seen from behind Ira (round porthole left, three monitors on the steel desk, HALO's ring on the wall at the right)"),
 "A:P25a": ("scenes/P25a.webp", "your APPROVED Part 2 frame P25a (approve it before this edit)"),
 "A:P44": ("scenes/P44.webp", "your APPROVED Part 2 frame P44: under the console desk, the pry bar against the recorder's intact amber seal (approve it before this frame)"),
}
REF.update(ANCHOR)
SHEETS = {"REF_IRA", "REF_IRA_SUIT", "REF_HALO", "REF_RECORDER", "REF_WALL", "REF_MERIDIAN"}

def norm(a): return a if isinstance(a, str) else "A:" + a[1]

# ---------------------------------------------------------------- sessions (generation order)
SESSIONS = [
 ("A", "Wall tablet beside HALO", ["S11", "REF_HALO"], ["P10"], None),
 ("B", "The ring wall: Ira standing, seated and on the floor", ["S24", "S26", "S31", "REF_IRA", "REF_HALO"], ["P11", "P20", "P25a", "P38", "P40"], None),
 ("C", "Console desk: hands, bracelet and screens", ["S17", "REF_IRA", "S29", "S32", "S10", "REF_HALO"], ["P13", "P19", "P23", "P26", "P27", "P42", "P51"], None),
 ("D", "Meera's photo and the bunk wall", ["REF_MEERA_PHOTO", "S17", "REF_IRA", "REF_WALL", "S28", "S19"], ["P15a", "P17", "P18"], None),
 ("E", "The galley", ["S05", "S18", "REF_IRA", "REF_HALO"], ["P24", "P49"], None),
 ("F", "Under the console desk: the recorder", ["REF_RECORDER", "A:P08", "REF_IRA", "REF_HALO", "S30", "S26"], ["P28", "P29", "P35", "P44", "P47"], None),
 ("G", "P25b: edit of the approved P25a", ["A:P25a"], ["P25b"], "P25a approved (Session B)"),
 ("H", "The scar in the dark", ["REF_IRA", "S09", "S33"], ["P33"], None),
 ("I", "HALO close-ups", ["S25", "REF_HALO"], ["P36", "P53"], None),
 ("J", "The suit locker", ["S08", "S10", "REF_IRA_SUIT", "REF_IRA"], ["P43"], None),
 ("K", "After the climax: bracelet and bar", ["A:P44", "S17", "REF_IRA"], ["P45", "P46"], "P44 approved (Session F)"),  # REF_RECORDER dropped: recorder decision 12 Dec 2026
 ("L", "The last shot: window and horizon", ["S27", "A:P07", "REF_HORIZON"], ["P54"], None),
]
# Where a 07 attachment is not in the session set, the image it is replaced by (None = dropped, unused in the text).
SUBST = {
 "P11": {"S01": "S24"}, "P20": {"S08": "S31", "S01": "S31"}, "P25a": {"S01": "S31"}, "P38": {"S01": "S24"},
 "P23": {"S01": "S10"}, "P27": {"S01": "REF_HALO"}, "P18": {"S34": "S19", "REF_HALO": None},
 "P28": {"S01": "A:P08", "S10": "A:P08"}, "P29": {"S01": "A:P08"}, "P44": {"S01": "A:P08"}, "P47": {"S01": "A:P08"},
 "P54": {"REF_MERIDIAN": "A:P07"},
 "P46": {"REF_RECORDER": None},  # recorder decision 12 Dec 2026: the approved P44 is the recorder reference
}
NO_HELMET = "No space helmet or EVA suit anywhere in the room (in Part 2 the suit is only ever seen hanging in the locker)."
EXTRA_AVOID = {"P20": NO_HELMET, "P25a": NO_HELMET, "P35": NO_HELMET, "P38": NO_HELMET, "P11": NO_HELMET, "P40": NO_HELMET}
EXTRA_SUBJECT = {
 "P54": " The mast, dish, Earth, beacon and gas giant look exactly as in the approved exterior frame Image 2.",
 "P28": " The nook and desk are the ones in Image 2.",
 "P47": " The nook, desk, monitors and ring are exactly as in Image 2.",
 "P46": " The recorder is exactly the one in Image 1: black and armoured, the domed amber seal on its top, two fans, the small display and the burnt-orange stripes.",
}
STYLE_OVERRIDE = {
 "P15a": ("Photorealistic, matching the approved family photograph in Image 1 exactly: warm domestic bedside-lamp light, "
          "slight phone-photo softness and fine grain, natural skin and fabric. This is NOT the station's cold look."),
}
# Final wording fixes inside a frame's prompt (names ChatGPT cannot know -> image numbers).
TEXT_FIX = {
 "P20": [("Night look of S31/S32:", "Night look of Image 3:")],
 "P51": [("as in S29.", "as in Image 3.")],
 "P54": [("as S27;", "as Image 1;")],
 "P45": [("Same light as P44.", "Same light as Image 1.")],
}
RECORDER_CANON = ("The recorder as in the approved P44 (Part 2 canon from 12 Dec 2026: black armoured box, domed amber seal on top, two fans, "
                  "small display, burnt-orange stripes; replaces REF_RECORDER), its seal intact.")
SHADOWS = " Shadows stay cold blue-black, never brown or sepia, even where a warm lamp is in shot."

# ---------------------------------------------------------------- classification
TYPE = {}   # frame -> (short type, explanation)
for fid in ("P10", "P11", "P19", "P20", "P24", "P25a", "P27", "P28", "P29", "P33", "P35", "P36", "P38", "P40", "P42", "P43", "P44", "P47", "P49", "P51", "P18"):
    TYPE[fid] = ("New generation", "")
TYPE["P25b"] = ("Edit of an approved frame", "ChatGPT edit of the approved P25a: same camera and room, only her posture and the porthole light change.")
TYPE["P45"] = ("New generation anchored on an approved frame", "Uses the approved P44 as Image 1 so bar, light and bracelet match.")
TYPE["P46"] = ("New generation anchored on an approved frame", "Uses the approved P44 as Image 1 so bar, grating and recorder match.")
TYPE["P53"] = ("Reuse (Stage 3 primary) or new generation", "Stage 3 lists 'REUSE Part 1 S25 ring close-up (or NEW · P53)'. Reusing S25 needs no generation; the prompt is here if you prefer a new frame.")
TYPE["P54"] = ("New generation anchored on an approved frame + video-edit addition", "Uses the approved P07 for the exterior. The single cold white-blue blink on the horizon is composited in the video edit, never in the image.")
TYPE["P13"] = ("New generation + video-edit addition", "The approved REF_MEERA_PHOTO is revealed line by line on the screen in the video edit; the image shows only soft colour bands.")
TYPE["P15a"] = ("New generation + reuse", "P15 has two halves: P15a (new, the baby's wrist) cross-dissolves into a reuse of Part 1 (S17 / the REF_IRA wrist detail), which needs no generation.")
TYPE["P17"] = ("New generation + possible pixel composite", "If ChatGPT redraws the photo on the print, the exact approved REF_MEERA_PHOTO is composited into the print by pixel edit (as for REF_WALL), not regenerated.")
TYPE["P23"] = ("New generation + video-edit addition", "The words on the transfer card (e.g. SEALED) are added in the video edit.")
TYPE["P26"] = ("New generation + video-edit addition", "The audio waveform on screen is a graphic added in the video edit.")
TYPE["P45"] = ("New generation anchored on an approved frame + video-edit reuse", "Stage 3: 'REUSE P14 in screen frame + NEW · P45'. The approved photo as screen wallpaper is composited in the video edit; P45 itself is the bracelet on the bar, anchored on the approved P44.")
for fid, extra in (("P27", "The focus pull from hand to ring is done in the video edit."),
                   ("P43", "The camera shake is added in the video edit."),
                   ("P10", "The list text is added in the video edit."),
                   ("P47", "Her statement and the progress text are added in the video edit."),
                   ("P20", "The scrolling is done in the video edit (a slow move across the still)."),
                   ("P51", "Stage 3: 'REUSE Part 1 S29 hand framing / NEW · P51': new frame composed like S29.")):
    TYPE[fid] = (TYPE[fid][0] if fid not in ("P27", "P43", "P10", "P47", "P20") else "New generation + video-edit addition", extra)
for f in F:
    TYPE.setdefault(f["id"], ("New generation", ""))

APPROVED_DONE = [k for k, v in STATUS.items() if v.get("approved")]
SESS_OF = {fid: s for s in SESSIONS for fid in s[3]}
REMAIN = [f for f in F if f["id"] in SESS_OF]  # the 31 frames of this package (fixed set; their progress is in STATUS)
assert not any(f["id"] in SESS_OF for f in F if f.get("mode") == "none")
assert sorted(f["id"] for f in REMAIN) == sorted(SESS_OF), set(f["id"] for f in REMAIN) ^ set(SESS_OF)
assert len(REMAIN) == 31, len(REMAIN)

# ---------------------------------------------------------------- per-frame remap
def frame_refs(f):
    s = SESS_OF[f["id"]]; idx = {k: i for i, k in enumerate(s[2], 1)}
    old = [norm(a) for a in f["attach"]]; sub = SUBST.get(f["id"], {})
    new = []
    for k in old:
        n = sub.get(k, k)
        if n is not None and n not in new: new.append(n)
    for k in new: assert k in idx, (f["id"], k, s[0])
    oldmap = {i: sub.get(k, k) for i, k in enumerate(old, 1)}
    def remap(t):
        def r(m):
            k = oldmap[int(m.group(1))]
            assert k is not None, (f["id"], t)
            return "Image %d" % idx[k]
        t = re.sub(r"Image (\d)", r, t)
        return re.sub(r"Image (\d+) and Image \1\b", r"Image \1", t)
    return s, idx, sorted(new, key=lambda k: idx[k]), remap

def is_station(f): return f["id"] != "P15a"
def has_ira(f): return "Ira Venkat" in f["character"] or "Ira" in f["subject"]

def prompt(f):
    t = _prompt(f)
    for a, b in TEXT_FIX.get(f["id"], []):
        assert a in t, (f["id"], a); t = t.replace(a, b)
    return t

def _prompt(f):
    s, idx, used, remap = frame_refs(f)
    refs = "\n".join("- Image %d: %s%s." % (idx[k], REF[k][1], " (a multi-panel design sheet: use it for design only)" if k in SHEETS else "") for k in used)
    up = "Image 1 was" if len(s[2]) == 1 else "Images 1-%d were" % len(s[2])
    head = ("REFERENCE IMAGES: %s uploaded at the start of this chat (Session %s). For this frame use:\n%s\n"
            "Use them as exact design references; do not redesign anything. Do not use any image generated earlier in this chat as a reference." % (up, s[0], refs))
    avoid = remap(f["avoid"]) + (" " + EXTRA_AVOID[f["id"]] if f["id"] in EXTRA_AVOID else "") + " " + AVOID
    if f.get("mode") == "edit":
        return ("FORMAT: 16:9 landscape, 1920x1080 or larger. One single image, no panels, no captions.\n%s\nEDIT: %s\nAVOID: %s" % (head, remap(f["subject"]), avoid))
    style = STYLE_OVERRIDE.get(f["id"], STYLE + SHADOWS)
    parts = ["FORMAT: 16:9 landscape, 1920x1080 or larger, cinematic composition with clear negative space. One single image, no panels, no captions.",
             head, "VISUAL STYLE: " + style, "SUBJECT: " + remap(f["subject"]) + EXTRA_SUBJECT.get(f["id"], ""), "CAMERA: " + remap(f["camera"])]
    ch = remap(f["character"])
    if "Ira Venkat" in ch: parts.append("CHARACTER: " + ch)
    elif ch != "No people.": parts.append("IN FRAME: " + ch)
    parts.append("LIGHT AND ATMOSPHERE: " + remap(f["environment"]))
    if any(k in ("REF_HALO", "S25", "S24", "S11") for k in used) or re.search(r"\bring\b", f["subject"].lower()):
        parts.append("HALO: " + HALO)
    parts.append("AVOID: " + avoid)
    return "\n".join(parts)

def deps(f): return [k[2:] for k in frame_refs(f)[2] if k.startswith("A:")]
for f in REMAIN:  # a new frame that attaches an approved frame is anchored on it
    t, x = TYPE[f["id"]]
    if deps(f) and f.get("mode") != "edit" and "anchored" not in t:
        TYPE[f["id"]] = (t.replace("New generation", "New generation anchored on an approved frame", 1), x)
def must_not_change(f):
    out = []
    d = deps(f)
    if f.get("mode") == "edit": out.append("Everything in the approved %s except the listed change: camera, framing, room, light, clothes, hair, bracelet." % d[0])
    elif d: out.append("Continuity with the approved %s: %s." % (", ".join(d), "room, desk, monitors, ring and light" if "P08" in d else "set, light and design"))
    if is_station(f): out.append("Part 1 look: cold blue-black shadows, one warm amber accent; HALO only as the amber ring.")
    if has_ira(f) or "hand" in f["subject"].lower() or "wrist" in f["subject"].lower():
        out.append("Ira's canonical look (REF_IRA); her face never clearly visible; the thin twisted red-and-white bracelet on her LEFT wrist.")
    if "RECORDER" in " ".join(frame_refs(f)[2]) or "P44" in d:
        out.append(RECORDER_CANON)
    if "REF_WALL" in frame_refs(f)[2]: out.append("The bunk wall exactly as REF_WALL (right panel): items, order, one red circle, no pencil marks.")
    if "REF_MEERA_PHOTO" in frame_refs(f)[2]: out.append("The approved REF_MEERA_PHOTO is never redesigned.")
    if "REF_HORIZON" in frame_refs(f)[2]: out.append("The horizon stays empty: no light, signal or structure on it.")
    return out

def accept(f):
    c = [remap_check for remap_check in (frame_refs(f)[3](x) for x in f["checks"])]
    c.append("16:9, 1920x1080 or larger (smaller is fine: scaled on approval); one image, no panels or watermark")
    c.append("No readable letters or numbers anywhere")
    if is_station(f): c.append("Shadows cold blue-black, no brown or sepia drift")
    if f["id"] == "P33": c.append("Only the jaw edge and right-eyebrow scar lit; eyes not visible")
    elif has_ira(f): c.append("Ira's face not visible")
    if re.search(r"\b(hand|hands|wrist|fingertip|finger)\b", f["subject"].lower()) and f["id"] != "P15a": c.append("Hands natural (five fingers); bracelet = thin twisted red-and-white cord on the LEFT wrist")
    if f["id"] in EXTRA_AVOID: c.append("No helmet or EVA suit in the room")
    return c

# ---------------------------------------------------------------- reference verification
def sh(*a): return subprocess.run(list(a), capture_output=True, text=True, cwd=REPO).stdout.strip()
VER = {}
def verify(k):
    if k in VER: return VER[k]
    rel = REF[k][0]; path = os.path.join(S4, rel); r = {"path": "stage4/" + rel}
    if not os.path.exists(path):
        r.update(ok=False, note="MISSING (expected after approval)" if k.startswith("A:") and k[2:] not in APPROVED_DONE else "MISSING"); VER[k] = r; return r
    im = Image.open(path); im.load()
    r["size"] = "%dx%d" % im.size
    r["sha"] = hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]
    repo_rel = os.path.relpath(path, REPO)
    if rel.startswith("part1_sources/"):
        sub = "images" if os.path.basename(rel).startswith("S") else "references"
        want = sh("git", "rev-parse", "%s:%s/%s/%s" % (P1_BRANCH, P1_DIR, sub, os.path.basename(rel)))
        have = sh("git", "hash-object", repo_rel)
        r["ok"] = bool(want) and want == have
        r["origin"] = "Part 1 original" + (" (byte-identical to the Part 1 file)" if r["ok"] else " — HASH MISMATCH")
    else:
        dirty = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", repo_rel], cwd=REPO).returncode != 0
        last = sh("git", "log", "-1", "--format=%h", "--", repo_rel)
        r["ok"] = not dirty and bool(last)
        kind = "approved Part 2 frame" if rel.startswith("scenes/") else "approved Stage 4a reference"
        r["origin"] = "%s, unchanged since commit %s" % (kind, last) if r["ok"] else kind + " — UNCOMMITTED CHANGE"
    VER[k] = r; return r

ALLREFS = []
for s in SESSIONS:
    for k in s[2]:
        if k not in ALLREFS: ALLREFS.append(k)
for k in ALLREFS: verify(k)
PROBLEMS = [k for k in ALLREFS if not VER[k].get("ok") and not (k.startswith("A:") and k[2:] not in APPROVED_DONE)]
assert not PROBLEMS, [(k, VER[k]) for k in PROBLEMS]

def refuse(k):  # frames using reference k (in this package)
    return [fid for s in SESSIONS for fid in s[3] if k in frame_refs(FB[fid])[2]]

# ---------------------------------------------------------------- master document
W = []; w = W.append
w("# Part 2 · Stage 4b — Remaining frames: complete generation package (31 frames)\n")
w("**Status when packaged (9 Dec 2026):** 6 frames approved (P01, P07, P08, P09, P39, P50), P02 pending for its Stage 5 animation, P14 is the approved REF_MEERA_PHOTO, "
  "and the **31 frames below** are the rest. Current progress is in the tracker in `08_generation_checklist.md`. There is no image-generation model in this environment: you generate every frame in ChatGPT "
  "and send it back; I review it against this package and Part 1. **Only you approve a frame.**\n")
w("**Source of truth (read-only, unchanged):** `03_script.md`, `04_scene_breakdown.md`, `_build/story.py`. Timings, script lines, visuals and the "
  "Stage 3 camera moves and image decisions are copied from them. Frame data comes from `_build/stage4_scene_prompts.py`; this file is generated by "
  "`_build/stage4_remaining_package.py`. Companion files: `08_reference_attachment_guide.md`, `08_generation_checklist.md`, `08_generation_order.md`.\n")
w("""## How to work through it

1. **One ChatGPT chat per session** (A to L in `08_generation_order.md`). Each session's references are uploaded **once**.
2. **First message of a session:** upload all of the session's images in the listed order (Image 1, Image 2, ...), then paste the first frame's prompt in the same message.
3. **Next frames of the same session:** paste the next prompt only. Do not upload anything again.
4. **Send me each result** with its frame ID. You can keep generating the rest of the session while I review.
5. **If ChatGPT drifts or mixes up references** after several frames: open a new chat, upload the same session images in the same order, paste the prompt again. The image numbers stay the same.
6. **Fixes:** in the same chat, `Edit this image: <the fix>. Change nothing else.` Faces: `Edit this image: turn her away from the camera / put her face in shadow. Change nothing else.` Text: `Edit this image: replace all letters and numbers with soft abstract glowing lines. Change nothing else.`
7. **Two sessions wait for an approval:** G needs the approved P25a (from B); K needs the approved P44 (from F).
8. **On approval** I scale the frame to 1920×1080 without cropping and save it as `stage4/scenes/<frame>.webp`, as for the frames already approved.

**What changed from the 07 prompts (lessons from P07–P50, no Stage 3 change):** references grouped into sessions; the approved P08 is the anchor for the console-nook frames and the approved P07 for the exterior; every station prompt now states "shadows cold blue-black, never brown or sepia" (P09 v1 drifted); multi-panel sheets are marked "design only"; frames whose Part 1 references show a helmet on the floor say "no helmet"; P15a uses the photo's warm domestic look, not the station grade.
""")
w("## Sessions at a glance\n")
w("| Session | Frames (script order) | Upload once, in this order | Waits for |\n|---|---|---|---|")
for s in SESSIONS:
    w("| **%s** · %s | %s | %s | %s |" % (s[0], s[1], ", ".join(s[3]), " · ".join("%d %s" % (i, k.replace("A:", "approved ")) for i, k in enumerate(s[2], 1)), s[4] or "—"))
w("\n## Frame index (script order)\n")
w("| Frame | Time | Title | Session | Type | Depends on |\n|---|---|---|---|---|---|")
for f in REMAIN:
    t = TIMES[f["scene"]]
    w("| [%s](#%s) | %s–%s | %s | %s | %s | %s |" % (f["id"], f["id"].lower(), t[0], t[1], f["title"], SESS_OF[f["id"]][0], TYPE[f["id"]][0], ", ".join("approved " + d for d in deps(f)) or "—"))
w("\n**Special handling:**\n")
for f in REMAIN:
    if TYPE[f["id"]][1]: w("- **%s** (%s): %s" % (f["id"], TYPE[f["id"]][0], TYPE[f["id"]][1]))
w("")
for f in REMAIN:
    sc = SC[f["scene"]]; t = TIMES[f["scene"]]; s, idx, used, remap = frame_refs(f)
    w("---\n\n## %s\n" % f["id"])
    w("### %s — %s\n" % (f["id"], f["title"]))
    w("**1. Frame:** %s · scene %s of 54 · Session **%s** (%s)\n" % (f["id"], f["scene"][1:], s[0], s[1]))
    w("**2. Timing and script context:** %s · %s · **%s–%s (%s)**\n" % (sc["act"], sc.get("day") or "—", t[0], t[1], t[2]))
    w("- Visual (Stage 3): %s" % sc["visual"])
    for x in moment(sc): w("- " + x)
    w("- Camera move (Stage 3): %s" % sc["camera"])
    w("- Image source (Stage 3): %s\n" % sc["image"])
    w("**3. Prompt (paste into the Session %s chat):**\n" % s[0])
    w("```\n" + prompt(f) + "\n```\n")
    w("**4–6. References** (uploaded once at the start of Session %s; this frame uses the ones marked ✓):\n" % s[0])
    w("| Image | File | Purpose | Used here |\n|---|---|---|---|")
    for i, k in enumerate(s[2], 1):
        w("| %d | `%s` | %s | %s |" % (i, VER[k]["path"], REF[k][1], "✓" if k in used else ""))
    w("")
    w("**7. Continuity:**")
    w("- Character: %s" % remap(f["character"]))
    w("- Environment and light: %s" % remap(f["environment"]))
    w("- Camera: %s\n" % remap(f["camera"]))
    w("**8. Avoid / must not change:**")
    w("- Avoid: %s%s (plus the standard list in the prompt)" % (remap(f["avoid"]), " " + EXTRA_AVOID[f["id"]] if f["id"] in EXTRA_AVOID else ""))
    for x in must_not_change(f): w("- Keep: " + x)
    w("")
    w("**9. Type:** %s.%s Final file: `stage4/scenes/%s.webp`.\n" % (TYPE[f["id"]][0], (" " + TYPE[f["id"]][1]) if TYPE[f["id"]][1] else "", f["id"]))
    w("**10. Acceptance checklist:**\n" + "\n".join("- [ ] " + c for c in accept(f)) + "\n")
open(os.path.join(S4, "08_remaining_frames_prompts.md"), "w", encoding="utf-8").write("\n".join(W))

# ---------------------------------------------------------------- reference guide
R = ["# Part 2 · Stage 4b — Reference attachment guide (remaining 31 frames)\n",
     "Every reference the remaining frames need, verified on %s. Paths are repository paths. **Always attach the file itself, unchanged** "
     "(no crops, screenshots or re-saves). Part 1 files are byte-identical copies of the Part 1 originals; approved references and frames are "
     "the committed approved files. If a WebP will not open on your device, ask me for a PNG copy (same pixels).\n" % "9 Dec 2026",
     "## All references\n",
     "| Reference | Path | What it is / purpose | Kind | Verified | Size | SHA-256 (first 12) | Frames | Sessions |",
     "|---|---|---|---|---|---|---|---|---|"]
for k in ALLREFS:
    v = VER[k]; fr = refuse(k); ss = sorted({SESS_OF[x][0] for x in fr})
    ok = "✅ opens; " + v["origin"] if v.get("ok") else "⏳ " + v.get("note", "")
    R.append("| %s | `%s` | %s | %s | %s | %s | %s | %s | %s |" % (k.replace("A:", "approved "), v["path"], REF[k][1],
             "approved frame (reuse)" if k.startswith("A:") else ("approved reference" if k.startswith("REF") and "part1" not in v["path"] else "Part 1 original"),
             ok, v.get("size", "—"), v.get("sha", "—"), ", ".join(fr), ", ".join(ss)))
R.append("\n**Totals:** %d distinct files. Part 1 originals: %d. Approved Stage 4a references: %d. Approved Part 2 frames reused as anchors: %d (P07, P08). "
         "Added after approval: approved P25a (Session G) and approved P44 (Session K).\n" % (
         len(ALLREFS), sum(1 for k in ALLREFS if "part1_sources" in VER[k]["path"]),
         sum(1 for k in ALLREFS if VER[k]["path"].startswith("stage4/references/")), sum(1 for k in ALLREFS if k.startswith("A:") and VER[k].get("ok"))))
R.append("## Upload order per session\n")
R.append("Upload the whole list once, at the start of the session's chat. The prompts refer to these numbers.\n")
for s in SESSIONS:
    R.append("### Session %s · %s\n" % (s[0], s[1]))
    R.append("Frames: %s.%s\n" % (", ".join(s[3]), (" **Waits for:** %s." % s[4]) if s[4] else ""))
    R.append("| Image | File | Path | Attach original or approved frame |\n|---|---|---|---|")
    for i, k in enumerate(s[2], 1):
        R.append("| %d | %s | `%s` | %s |" % (i, k.replace("A:", "approved "), VER[k]["path"],
                 "approved frame (reuse the final file)" if k.startswith("A:") else "original file"))
    R.append("")
R.append("## Not needed for the remaining frames\n")
unused = [k for k in G["REF"] if k not in ALLREFS]
R.append("These verified files are used only by frames already done, or not at all now: " + ", ".join("`%s`" % k for k in unused) + ". "
         "`REF_MERIDIAN` is replaced by the approved P07 for P54; S01 by the approved P08 (Session F) or by the matching Part 1 frame of the same set.\n")
open(os.path.join(S4, "08_reference_attachment_guide.md"), "w", encoding="utf-8").write("\n".join(R))

# ---------------------------------------------------------------- order and dependencies
O = ["# Part 2 · Stage 4b — Generation order and dependencies\n",
     "## Recommended order\n",
     "Sessions run in this order. Within a session, generate in the listed (script) order. Sessions without a dependency can run in any order or in parallel chats.\n",
     "| Step | Session | Frames | Images to upload once | Waits for |\n|---|---|---|---|---|"]
for i, s in enumerate(SESSIONS, 1):
    O.append("| %d | **%s** · %s | %s | %d | %s |" % (i, s[0], s[1], ", ".join(s[3]), len(s[2]), s[4] or "—"))
O.append("\n## Dependencies\n")
O.append("| Frame | Needs first | Why |\n|---|---|---|")
O.append("| P25b | approved P25a | ChatGPT edit of P25a (same camera; posture and porthole light change) |")
O.append("| P45 | approved P44 | Same bar, bracelet and light as the climax frame |")
O.append("| P46 | approved P44 | Same grating, bar and recorder as the climax frame |")
O.append("| P28, P29, P44, P47 | approved P08 ✅ | The console nook anchor (already approved) |")
O.append("| P54 | approved P07 ✅ | The exterior anchor (already approved) |")
O.append("| P13, P17 (and the P45 screen) | approved REF_MEERA_PHOTO ✅ | The photo on the screen / the pinned print |")
O.append("\nEvery other frame depends only on Part 1 originals and the approved Stage 4a references.\n")
O.append("## Frames from existing approved images\n")
O.append("- **Edit of an approved frame:** P25b (from P25a).")
O.append("- **New frames anchored on an approved frame:** P28, P29, P44, P47 (P08); P45, P46 (P44); P54 (P07).")
O.append("- **No generation needed if you choose the Stage 3 reuse:** P53 (reuse Part 1 S25).\n")
O.append("## Frames with editing beyond image generation\n")
for f in REMAIN:
    if "video-edit" in TYPE[f["id"]][0] or "composite" in TYPE[f["id"]][0] or "reuse" in TYPE[f["id"]][0].lower():
        O.append("- **%s:** %s" % (f["id"], TYPE[f["id"]][1]))
O.append("- **P02** (done, pending): fingertip release and glow-down animated in Stage 5 from the approved P01 (`07_stage5_edit_notes.md`).")
O.append("- **P14** (done): it is the approved REF_MEERA_PHOTO; the Ken Burns move is done in the edit.\n")
O.append("## Script order with sessions\n")
O.append(" → ".join("%s (%s)" % (f["id"], SESS_OF[f["id"]][0]) for f in REMAIN) + "\n")
open(os.path.join(S4, "08_generation_order.md"), "w", encoding="utf-8").write("\n".join(O))

# ---------------------------------------------------------------- checklist and full tracker
C = ["# Part 2 · Stage 4b — Generation checklist and tracker (all 38 frames)\n",
     "I review each frame against its acceptance checklist below, the rules here and the Part 1 frames. **Only you approve a frame.**\n",
     """## Rules for every frame

- 16:9 landscape, 1920×1080 or larger (ChatGPT's 1672×941 is fine: approved frames are scaled to 1920×1080 without cropping).
- One image: no panels, captions, labels, logos or watermarks.
- No readable letters or numbers anywhere; screens show soft abstract lines only. All text is added in the video edit.
- Ira as REF_IRA: small low bun, charcoal thermal, rust-orange vest, dark-grey cargo trousers; face never clearly visible; the thin twisted red-and-white cord bracelet on her LEFT wrist (not beads).
- HALO only as the amber ring in a matte black round housing with a tiny lens; steady; never red; no face or avatar.
- Station look: cold blue-black shadows (no brown or sepia drift), one warm amber accent, film grain, shallow depth of field.
- Rooms match Part 1 and the approved Part 2 frames: console nook (P08/S01), ring wall (S24/S26/S31), galley (S05/S18), bunk room (S19/S34), suit locker (S08/S10), exterior (P07/REF_HORIZON).
- Recorder: the approved Part 2 design of P28/P29/P35/P44/P47 (domed amber seal on top, two fans; canonical from 12 Dec 2026, replacing REF_RECORDER), seal intact in every frame. Bunk wall exactly REF_WALL right panel. Horizon empty.
- No helmet or EVA suit outside the suit locker.
""",
     "## Acceptance checklist per remaining frame\n"]
for f in REMAIN:
    C.append("**%s — %s** (Session %s · %s)\n" % (f["id"], f["title"], SESS_OF[f["id"]][0], TYPE[f["id"]][0]))
    C.append("\n".join("- [ ] " + c for c in accept(f)) + "\n")
C.append("## Tracker: all 38 frames\n")
C.append("| # | Frame | Time | Session | Type | Depends on | Prompt | Generated | Reviewed | Approved | Final file |\n|---|---|---|---|---|---|---|---|---|---|---|")
n = 0
for f in F:
    t = TIMES[f["scene"]]
    if f.get("mode") == "none":
        C.append("| — | %s | %s–%s | — | Approved reference (no generation) | — | n/a | n/a | n/a | ✅ | `stage4/references/REF_MEERA_PHOTO_v2_thread_patch.webp` |" % (f["id"], t[0], t[1])); continue
    n += 1; st = STATUS.get(f["id"], {}); mk = lambda k: "✅" if st.get(k) else "☐"
    if f["id"] in SESS_OF:
        sess, typ, dep = SESS_OF[f["id"]][0], TYPE[f["id"]][0], ", ".join(deps(f)) or "—"
    else:
        sess = "done"; typ = {"P02": "Edit of P01 + Stage 5 animation (pending)"}.get(f["id"], "Done (07 prompt)"); dep = {"P02": "P01", "P09": "P08", "P39": "P08", "P50": "P08"}.get(f["id"], "—")
    appr = "⏳ pending Stage 5" if f["id"] == "P02" else mk("approved")
    C.append("| %d | %s | %s–%s | %s | %s | %s | ✅ | %s | %s | %s | `stage4/scenes/%s.webp` |" % (n, f["id"], t[0], t[1], sess, typ, dep, mk("generated"), mk("reviewed"), appr, f["id"]))
cnt = lambda k: sum(1 for f in F if f.get("mode") != "none" and STATUS.get(f["id"], {}).get(k))
C.append("\n**Totals:** 38 frames to generate · 38 prompts completed · %d generated · %d reviewed · %d approved · 1 pending (P02, Stage 5) · %d not started. "
         "P14 is the approved REF_MEERA_PHOTO (no generation).\n" % (cnt("generated"), cnt("reviewed"), cnt("approved"), 38 - cnt("generated")))
C.append("**Approved finals:** " + ", ".join("%s (%s)" % (k, "%dx%d" % Image.open(os.path.join(S4, "scenes", k + ".webp")).size) for k in sorted(APPROVED_DONE)) + ".\n")
open(os.path.join(S4, "08_generation_checklist.md"), "w", encoding="utf-8").write("\n".join(C))

# ---------------------------------------------------------------- optional bundle
if "--bundle" in sys.argv:
    out = sys.argv[sys.argv.index("--bundle") + 1]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
        z.writestr("README.txt", "Part 2 Stage 4b reference bundle. One folder per ChatGPT session; files are numbered in upload order "
                   "(01 = Image 1). Every file is a byte-identical copy of the repository file. Sessions G and K also need an approved frame "
                   "(P25a, P44) as Image 1: it is added after you approve it.\n")
        for s in SESSIONS:
            folder = "Session_%s_%s" % (s[0], re.sub(r"[^A-Za-z0-9]+", "_", s[1]).strip("_"))
            for i, k in enumerate(s[2], 1):
                p = os.path.join(S4, REF[k][0])
                if os.path.exists(p): z.write(p, "%s/%02d_%s.webp" % (folder, i, k.replace("A:", "approved_")))
                else: z.writestr("%s/%02d_%s_ADD_AFTER_APPROVAL.txt" % (folder, i, k.replace("A:", "approved_")), "Add stage4/%s here once it is approved.\n" % REF[k][0])
    # verify the copies
    with zipfile.ZipFile(out) as z:
        for n_ in z.namelist():
            if n_.endswith(".webp"):
                k = n_.split("/")[1][3:-5].replace("approved_", "A:")
                assert hashlib.sha256(z.read(n_)).hexdigest()[:12] == VER[k]["sha"], n_
    print("bundle:", out)
print("remaining:", len(REMAIN), "| sessions:", len(SESSIONS), "| refs:", len(ALLREFS), "| problems:", PROBLEMS)
