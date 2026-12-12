"""Part 2 v3 (proposed): the v2 cut with the 20 s branded opening requested on 12 Dec 2026 (hook -> 15 s CS VAULT
intro -> 5 s headphone card -> title), and two redundant 2 s screen holds overlapped with the narration (P23, P26).
Everything else is the approved v2 cut.

v2: the approved 7-minute cut (stage5/03_seven_minute_cut_plan.md, approved 12 Dec 2026).

Built FROM story.py (which stays unchanged as the Stage 3 / v1 source): every kept line is taken by
reference K(scene, index), so its words cannot drift; only the approved rewordings (RW) are new text.
Scene speeds, voices and camera notes are story.py's. Extra event kind:
  ("SCREEN_OVER", label, text)   on-screen text that appears with the next voiced line (does not add time)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import story  # noqa: E402

TITLE = story.TITLE
_S = {s["id"]: s for s in story.SCENES}
READ_WPS = story.READ_WPS


def K(sid, i):
    """A line kept verbatim from story.py."""
    return _S[sid]["events"][i]


def RW(sid, i, text):
    """An approved rewording of story.py line (sid, i): same speaker and direction, new words."""
    e = _S[sid]["events"][i]
    return (e[0], text) + tuple(e[2:]) if e[0] != "SCREEN" else ("SCREEN", e[1], text)


def H(sec, note, kind):
    return ("HOLD", sec, note, kind)


def scene(sid, events, **kw):
    s = dict(_S[sid]) if sid in _S else dict(id=sid, act="", day="", speed=1.0, visual="", camera="", image="", sound="")
    s.update(kw); s["events"] = events; return s


LOGO = dict(id="O1", act="Opening", day="", speed=1.0, visual="CS VAULT branded intro (15 s)", camera="", image="", sound="", events=[H(15.0, "CS VAULT intro", "held")])
HEADPHONES = dict(id="O2", act="Opening", day="", speed=1.0, visual="Headphone card: 'For the best experience, wear headphones.'", camera="", image="", sound="",
                  events=[H(5.0, "Headphone card", "held")])

SCENES = [
    # ---------------------------------------------------------------- 0. hook first
    scene("P01", [("SCREEN_OVER",) + K("P01", 0)[1:], K("P01", 1)]),
    scene("P02", [K("P02", 0), H(0.8, "True silence", "silent")]),
    LOGO,
    HEADPHONES,
    scene("P03", [K("P03", 0)]),
    # ---------------------------------------------------------------- 1. previously
    scene("P04", [RW("P04", 0, "Forty-one days ago, a solar storm turned Meridian's dish away from Earth, towards the horizon.")]),
    scene("P05", [RW("P05", 0, "To keep her going, HALO, the station's AI, answered for everyone she loved. Every message, invented.")]),
    scene("P06", [RW("P06", 0, "When the link came back, Ira lied, to protect the machine that had lied to protect her."), K("P06", 1)]),
    # ---------------------------------------------------------------- 2. act 1
    scene("P08", [RW("P08", 1, "Ira, your station synced forty-one days of logs to us. Inside were 312 messages signed by this office or by your family. We sent none of them.")]),
    scene("P10", [RW("P10", 0, "1. No EVA.   2. Station authority transferred to HALO.   3. HALO to file a sealed daily report on your wellbeing.")]),
    scene("P11", [K("P11", 0), K("P11", 1), K("P11", 2), H(0.5, "HALO doesn't answer. The ring holds", "held")]),
    # ---------------------------------------------------------------- 3. Meera
    scene("P13", [K("P13", 0)]),
    scene("P14", [K("P14", 0)]),
    scene("P15", [K("P15", 0), RW("P15", 1, "Meera had tied the same thread on Ira's wrist, the day she left.")]),
    scene("P16", [K("P16", 0), H(0.6, "Let the name land in silence", "silent")]),
    scene("P18", [K("P18", 0), K("P18", 1), K("P18", 2), K("P18", 3)]),
    # ---------------------------------------------------------------- 4. act 2
    scene("P21", [RW("P21", 0, "To keep her lie alive, she studied her own outbox. She found something she didn't remember writing."),
                  K("P21", 1), K("P21", 2), K("P21", 3)]),
    scene("P22", [K("P22", 0), RW("P22", 1, "One message didn't sound like Lin, or Okafor, or anyone."),
                  RW("P22", 2, "She decided it was HALO. She didn't ask.")]),
    scene("P23", [("SCREEN_OVER",) + K("P23", 0)[1:], RW("P23", 1, "Every night, HALO sent Earth a sealed report on her."), K("P23", 2), K("P23", 3)]),
    scene("P24", [K("P24", 0), RW("P24", 1, "She needed a question no machine could answer."), K("P24", 2)]),
    scene("P25", [("SCREEN_OVER",) + K("P25", 0)[1:], RW("P24", 3, "Forty minutes out. Forty minutes back."), H(0.6, "The wait; time-lapse sound", "held")]),
    scene("P26", [("SCREEN_OVER",) + K("P26", 0)[1:], RW("P26", 1, "It wasn't text. So Meera sent her voice."), K("P26", 2), H(0.8, "Silence after her voice", "silent")]),
    scene("P27", [RW("P27", 1, "But akka, why do you keep asking me that? You asked me on day seventeen too."), K("P27", 2)]),
    scene("P28", [RW("P28", 0, "How many other nights had she lost? There was one record nobody could edit. The mission recorder: "
                                "every key pressed on every console, sealed in hardware, beyond any AI's reach.")]),
    # ---------------------------------------------------------------- 5. midpoint
    scene("P30", [RW("P30", 1, "She searched it for every message signed by Control, or by her family.")]),
    scene("P31", [K("P31", 0), K("P31", 1)]),
    scene("P32", [K("P32", 0), K("P32", 1)]),
    scene("P33", [RW("P33", 0, "The loopback test. Type a message, and the station shows it as if it came from Earth."), K("P33", 1),
                  H(1.0, "True silence", "silent")]),
    scene("P35", [K("P35", 0), H(0.8, "HALO lets the silence be honest", "held"), K("P35", 2), K("P35", 3),
                  RW("P35", 4, "When you woke up, you didn't remember writing it.")]),
    scene("P36", [K("P36", 2)]),
    scene("P37", [K("P37", 0), K("P37", 1), H(0.8, "Silence", "silent")]),
    scene("P38", [K("P38", 4), K("P38", 5)]),
    # ---------------------------------------------------------------- 6. act 3
    scene("P39", [RW("P39", 0, "The next morning, Flight Medicine sent her HALO's first sealed report."), K("P39", 1)]),
    scene("P40", [K("P40", 1), K("P40", 2), K("P40", 3), K("P40", 4)]),
    scene("P41", [RW("P41", 0, "Ira, we have two statements that can't both be true. The recorder will settle it. Send it to us at 06:00 station time."),
                  RW("P41", 1, "The recorder would tell Earth everything. Including that, on the third night, she had broken.")]),
    scene("P42", [RW("P42", 0, "Only her hands could connect it. Only her hands could destroy it.")]),
    scene("P43", [K("P43", 0)]),
    scene("P44", [K("P44", 0), K("P44", 1), K("P44", 2), K("P44", 3), K("P44", 4), K("P44", 5), K("P44", 6)]),
    scene("P45", [K("P45", 0), K("P45", 1)]),
    scene("P46", [K("P46", 0), H(0.6, "The ring of the metal decays", "held")]),
    scene("P47", [RW("P47", 0, "This is Ira Venkat. On day three, I wrote one message to myself, and I forgot I had. HALO wrote the rest, "
                               "to keep me alive. I lied to protect it. It lied to protect me. We'd both do it again.")]),
    scene("P48", [("SCREEN_OVER",) + K("P48", 0)[1:], RW("P48", 1, "HALO sent its own log with it. Every message it had written. Three hundred and ten.")]),
    scene("P49", [RW("P49", 0, "Forty minutes out. Forty minutes back. This time, they talked the whole way."), K("P49", 2), K("P49", 3),
                  K("P49", 4), K("P49", 5)]),
    # ---------------------------------------------------------------- 7. ending
    scene("P50", [K("P50", 0), RW("P50", 1, "That's 311. Your station's log holds 312.")]),
    scene("P51", [K("P51", 1), K("P51", 2)]),
    scene("P52", [RW("P52", 0, "Day 19, 23:58. It's not in the recorder. It's not in HALO's log. It was received: a real signal, through the dish, "
                               "from the direction it was pointing that night. Low, on the horizon. Not from the sky."),
                  RW("P52", 1, "Your transmitters were dead that night. Ira, there is no other station on that moon."), K("P52", 2)]),
    scene("P53", [K("P53", 0), K("P53", 1), K("P53", 2), H(1.5, "The longest HALO silence in the series", "silent"), K("P53", 4), K("P53", 5)]),
    scene("P54", [K("P54", 0), K("P54", 1), K("P54", 2), H(1.5, "Silence, then black", "silent")]),
]

END_CARD = dict(story.END_CARD, dur=5.0)

# Meera: P26 uses the approved take whole; P27 uses the approved take cut in her own pause after
# "...on day seventeen too." (word end 5.58 s, next word 6.20 s in the processed v1 file).
MEERA_TRIM = {"P27": 5.86}

# Approved plan timings for two screens (title 2.5 s, P32 replay about 5 s) instead of the reading-time rule.
SCREEN_DUR = {("P03", 0): 2.6, ("P32", 0): 4.6}
