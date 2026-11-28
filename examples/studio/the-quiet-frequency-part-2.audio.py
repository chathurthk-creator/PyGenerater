import sys
sys.path.insert(0, "/home/user/PyGenerater")
from src.studio.project import AudioCue, Project, SceneSfx
from src.studio.story import split_sentences

p = Project.load("the-quiet-frequency-part-2")
r = p.render
r.score, r.voice_fx, r.transition_sfx = "horror", True, True
r.cold_open_voice = ("Last time, a voice that sounded like her own saved her life. "
                     "Tonight, she finds out who it really was.")
r.cold_open_image = "s03"

TENSION = dict(s01=3, s02=5, s03=5, s04=6, s05=6, s06=7, s07=6, s08=4, s09=4, s10=5, s11=7, s12=8, s13=4,
               s14=3, s15=6, s16=9, s17=10, s18=1, s19=5, s20=7, s21=8)
SPEED = dict(s01=0.95, s02=0.95, s06=0.95, s08=0.94, s09=0.95, s13=0.93, s14=0.95, s15=1.03, s16=1.07,
             s17=1.02, s18=0.92, s19=0.94, s20=0.92, s21=0.93)
# (scene, sentence-prefix, kind, tag, at, offset, volume_db, dur)
C = [
 ("s02", "That message did not come", "silence", None, "start", 0, 0, 1.1),
 ("s02", "The dish began to turn", "sfx", "rumble", "start", 0, -12, 0),
 ("s02", "And the countdown began again", "sfx", "count_10", "end", 0.1, -10, 0),
 ("s03", "Ten.", "sfx", "count_10", "start", -0.1, -8, 0),
 ("s03", "Above her, the old motors", "sfx", "motor_groan", "start", 0, -11, 0),
 ("s04", "Lena grabs the manual override", "sfx", "breaker_clunk", "end", -0.2, -9, 0),
 ("s04", "She types the shutdown command", "sfx", "digital_beep", "end", 0, -11, 0),
 ("s04", "Access belongs to the sender", "sfx", "glitch", "start", 0, -11, 0),
 ("s05", "Nine.", "sfx", "count_9", "start", -0.1, -8, 0),
 ("s05", "She runs to the server room", "sfx", "footsteps", "start", 0.2, -13, 0),
 ("s06", "She finds the log files", "sfx", "static", "start", 0.3, -17, 0),
 ("s06", "ORCA sent it.", "sfx", "riser", "start", -1.3, -15, 0),          # builds… then cuts to silence
 ("s06", "ORCA sent it.", "silence", None, "start", -0.05, 0, 1.3),
 ("s06", "ORCA sent it.", "sfx", "impact", "start", -0.05, -16, 0),   # sits under the voice
 ("s06", "ORCA sent it.", "sfx", "sub_drop", "start", -0.05, -16, 0),
 ("s07", "Eight.", "sfx", "count_8", "start", -0.1, -8, 0),
 ("s07", "Seven.", "sfx", "count_7", "start", -0.1, -8, 0),
 ("s10", "Six.", "sfx", "count_6", "start", -0.1, -8, 0),
 ("s11", "Five.", "sfx", "count_5", "start", -0.1, -7, 0),
 ("s12", "It is an address.", "silence", None, "start", -0.05, 0, 1.2),
 ("s12", "It is an address.", "sfx", "impact", "start", -0.05, -15, 0),
 ("s12", "It is an address.", "sfx", "sub_drop", "start", -0.05, -13, 0),
 ("s13", "Four.", "sfx", "count_4", "start", -0.1, -7, 0),
 ("s13", "The dish locks into position", "sfx", "rumble", "start", 0, -10, 0),
 ("s15", "Three.", "sfx", "count_3", "start", -0.1, -7, 0),
 ("s16", "Two.", "sfx", "count_2", "start", -0.1, -6, 0),
 ("s16", "She runs.", "sfx", "heartbeat_fast", "start", 0, -11, 0),
 ("s16", "She runs.", "sfx", "footsteps", "start", 0.2, -12, 0),
 ("s17", "She pulls the handle.", "sfx", "breaker_clunk", "end", -0.2, -6, 0),
 ("s17", "She pulls the handle.", "sfx", "sparks", "end", -0.1, -10, 0),
 ("s17", "And for one long second", "silence", None, "start", -0.05, 0, 0.9),
 ("s17", "And for one long second", "sfx", "power_down", "start", 0, -8, 0),
 ("s18", "One.", "sfx", "count_1", "start", -0.1, -9, 0),
 ("s18", "Silence.", "silence", None, "end", 7.0, 0, 7.0),                   # the sky goes quiet
 ("s19", "Then, in her pocket", "sfx", "phone_buzz", "start", 1.3, -10, 0),
 ("s20", "Transmission completed", "silence", None, "start", -0.05, 0, 1.6),
 ("s20", "Transmission completed", "sfx", "thump", "start", -0.05, -10, 0),
 ("s20", "Eleven hours ago.", "sfx", "impact", "start", -0.05, -14, 0),
 ("s20", "Eleven hours ago.", "sfx", "sub_drop", "start", -0.05, -12, 0),
 ("s09", "Because something out there", "silence", None, "start", -0.05, 0, 5.6),  # the eleven seconds: held dead silence
 ("s21", "And it is getting brighter.", "sfx", "riser", "start", -1.6, -14, 0),       # builds INTO the last line
 ("s21", "And it is getting brighter.", "silence", None, "end", 3.0, 0, 2.9),        # …then let it breathe
]
# extra pauses so the silences have room (pause AFTER the sentence before the reveal)
PAUSE = [("s02", "Lena.", 0.6), ("s06", "At three seventeen, ORCA did not receive", 1.3),
         ("s12", "The countdown is not a warning.", 1.2), ("s17", "She pulls the handle.", 0.9),
         ("s19", "No name.", 0.6), ("s20", "Transmission completed", 1.0), ("s21", "Something that was not there", 0.7),
         ("s09", "The answer comes in eleven seconds.", 5.2), ("s21", "And it is getting brighter.", 2.4)]


def idx(sc, prefix):
    for i, s in enumerate(split_sentences(sc.narration), 1):
        if s.startswith(prefix):
            return i
    raise KeyError((sc.id, prefix))


by = {s.id: s for s in p.scenes}
for sc in p.scenes:
    sc.tension = TENSION[sc.id]
    sc.voice_speed = SPEED.get(sc.id, 1.0)
    sc.cues, sc.pauses = [], {}
cued = set()
for sid, pre, kind, tag, at, off, db, dur in C:
    sc = by[sid]
    sc.cues.append(AudioCue(line=idx(sc, pre), at=at, offset=off, kind=kind, tag=tag, volume_db=db, dur=dur or 1.2))
    cued.add(sid)
for sid, pre, sec in PAUSE:
    sc = by[sid]
    sc.pauses[str(idx(sc, pre))] = sec
# scene-level start/middle/end effects are replaced by the sentence-anchored cues in those scenes
for sid in cued:
    by[sid].sfx = [f for f in by[sid].sfx if f.tag not in ("signal_pulses", "impact", "motor_groan", "glitch",
                                                            "digital_beep", "riser", "heartbeat", "footsteps",
                                                            "interference", "static")]
p.save()
print("cued scenes:", sorted(cued), "| cues:", sum(len(s.cues) for s in p.scenes))
