"""
Delivery directions for the narrator's own recording (09_final_voice_recording_script.md).

This file adds HOW to say each line. It never changes WHAT is said: the words come from scenes.py,
and build.py checks that the recording script, stripped of these marks, matches the approved script word for word.

Per scene (key = scene id):
  d     direction shown in [brackets] before the line (tone, pace)
  st    phrases to stress (rendered *italic* in the .md, *word* in the .txt)
  beat  "|" short pause (~0.4 s) or "||" longer pause (~1 s) AFTER the line
  slow  True = slow down for the whole line (numbers, legal terms)
  rc    True = re-check this fact on recording day (08_sources_and_fact_check.md)
"""

# Lines added at the producer's request (CS Vault introduction and subscribe close).
# They are NOT in the approved narration script; build.py lists them as differences.
INTRO = dict(
    text="Welcome to CS Vault. Let's look at what this Bill does, who gains, who loses, and what happens next.",
    where="Over the first 8 seconds of the 15-second logo sting (sting music ducked about 8 dB under the voice). "
          "No change to the main runtime.",
    d="warm, friendly, a little brighter than the cold open; smile on 'Welcome'",
    st=["CS Vault", "who gains", "who loses", "what happens next"],
)
OUTRO = dict(
    text="If this helped you understand the delimitation debate, subscribe to CS Vault for more clear, balanced "
         "explainers. Thanks for watching.",
    where="Over the end screen, starting about 1 second after it appears (end screen is outside the 9:42 main runtime).",
    d="relaxed and personal, as if speaking to one viewer; no hard sell",
    st=["subscribe to CS Vault", "Thanks for watching"],
)

# Optional spoken chapter titles. They fit inside the existing 2-second chapter-card hold, so timing does not change.
# They are printed inside brackets, so they are NOT read unless the producer approves them.
CHAPTER_TITLES = {
    "C1": "Chapter One. Drawing the Map.",
    "C2": "Chapter Two. The Freeze.",
    "C3": "Chapter Three. The Southern Question.",
    "C4": "Chapter Four. April to November.",
    "C5": "Chapter Five. 850 or 824?",
    "C6": "Chapter Six. The Women's Reservation Link.",
    "C7": "Chapter Seven. Lines on a Map.",
    "C8": "Chapter Eight. The Vote.",
    "C9": "Chapter Nine. What Happens Next.",
    "C10": "What is fair?",
}

SECTION_TONE = {
    "C0": "Intimate and curious. Start quietly, as if pointing at two people in a crowd. Build slightly to the last line.",
    "C1": "Clear and explanatory, like a good teacher. Steady pace.",
    "C2": "Storytelling, a little slower: this is history. Let the dates land.",
    "C3": "Even-handed. Give the southern concern and the other side the same weight and the same warmth.",
    "C4": "Brisk and precise: this is the plot of the chapter. Slow down for every vote count.",
    "C5": "Lighter, almost conversational at the start ('You may have heard...'), then careful with each number.",
    "C6": "Measured. The key idea is 'a goal, not a guarantee': no hint of approval or doubt.",
    "C7": "Thoughtful. Slightly lower energy; let 'Only the lines move' sit.",
    "C8": "Factual and calm. The cross-voting lines must sound cautious, never dramatic.",
    "C9": "Clear and procedural. Step by step, as if counting on fingers.",
    "C10": "Reflective and warm. Slowest pace of the film. Equal weight to supporters and critics.",
}

D = {
    # ---------------------------------------------------------------- Cold open
    "S001": dict(d="quiet, intimate start", st=["Two voters"], beat="|"),
    "S002": dict(beat="|"),
    "S003": dict(st=["single vote", "single Member"]),
    "S004": dict(st=["far more people"], beat="|"),
    "S005": dict(slow=True),
    "S006": dict(d="a touch more energy: this is the news", beat="|"),
    "S007": dict(),
    "S008": dict(d="land it, then stop; the logo follows", st=["isn't final yet"], beat="||"),
    # ---------------------------------------------------------------- C1
    "S010": dict(d="after the chapter card; fresh, steady"),
    "S011": dict(st=["two things"]),
    "S012": dict(beat="|"),
    "S013": dict(),
    "S014": dict(slow=True, beat="|"),
    "S015": dict(st=["independent"]),
    "S016": dict(slow=True, d="list the years evenly, a small pause after each", beat="|"),
    "S017": dict(st=["keep up"]),
    "S018": dict(st=["roughly the same"], beat="||"),
    # ---------------------------------------------------------------- C2
    "S019": dict(d="storytelling; slightly slower"),
    "S020": dict(st=["dilemma"], beat="|"),
    "S021": dict(st=["lose seats"]),
    "S022": dict(slow=True, st=["froze"]),
    "S023": dict(),
    "S024": dict(slow=True, st=["extended"], beat="|"),
    "S025": dict(),
    "S026": dict(st=["single seat"], beat="|"),
    "S027": dict(st=["still"]),
    "S028": dict(d="small lift: this is the hook into Chapter 3", st=["already under way"], beat="||"),
    # ---------------------------------------------------------------- C3
    "S029": dict(d="even-handed"),
    "S030": dict(st=["faster"]),
    "S031": dict(st=["the south shrinks"], beat="|"),
    "S032": dict(d="attribution: say 'PRS Legislative Research' clearly"),
    "S033": dict(slow=True),
    "S034": dict(slow=True, beat="|"),
    "S035": dict(d="empathetic but not emotional", st=["penalty"]),
    "S036": dict(),
    "S037": dict(beat="|"),
    "S038": dict(d="turn: change direction, same warmth", st=["another side"], beat="|"),
    "S039": dict(st=["under-represented"]),
    "S040": dict(st=["every year"], beat="||"),
    # ---------------------------------------------------------------- C4
    "S041": dict(d="brisk, precise"),
    "S042": dict(),
    "S043": dict(slow=True),
    "S044": dict(slow=True, beat="|"),
    "S045": dict(st=["not enough"], beat="|"),
    "S046": dict(d="explain, don't rush; one breath if you can, otherwise breathe after 'whole House'"),
    "S047": dict(slow=True, d="'The Bill fell.' short and flat", beat="||"),
    "S048": dict(),
    "S049": dict(st=["three"]),
    "S050": dict(slow=True, d="list the three Bills evenly", beat="|"),
    "S051": dict(st=["key change"]),
    "S052": dict(st=["same"]),
    "S053": dict(slow=True, beat="|"),
    "S054": dict(st=["two different jobs"], beat="||"),
    "S055": dict(slow=True, st=["how many"]),
    "S056": dict(slow=True, st=["inside"], beat="||"),
    # ---------------------------------------------------------------- C5
    "S057": dict(d="conversational, almost a smile"),
    "S058": dict(st=["ceiling", "not"], beat="|"),
    "S059": dict(slow=True, st=["maximum"]),
    "S060": dict(slow=True, beat="|"),
    "S061": dict(st=["real number"]),
    "S062": dict(slow=True, st=["add half"]),
    "S063": dict(),
    "S064": dict(slow=True, st=["estimates", "about"], d="let the 824 graphic land", beat="||"),
    "S065": dict(slow=True),
    "S066": dict(slow=True, d="small pause between Tamil Nadu and Kerala"),
    "S067": dict(slow=True),
    "S068": dict(st=["same share"], beat="|"),
    "S069": dict(slow=True, beat="||"),
    # ---------------------------------------------------------------- C6
    "S070": dict(d="'Why now?' as a genuine question; pause after it", st=["Why now?"]),
    "S071": dict(slow=True),
    "S072": dict(),
    "S073": dict(st=["only"], beat="|"),
    "S074": dict(st=["keeps"]),
    "S075": dict(),
    "S076": dict(rc=True, st=["aims"], beat="|"),
    "S077": dict(),
    "S078": dict(beat="|"),
    "S079": dict(rc=True, d="the key line of the chapter: slow, neutral", slow=True, st=["goal", "guarantee"], beat="|"),
    "S080": dict(d="step by step"),
    "S081": dict(st=["Only then"], beat="||"),
    # ---------------------------------------------------------------- C7
    "S082": dict(d="thoughtful, slightly lower energy"),
    "S083": dict(st=["where"], beat="|"),
    "S084": dict(slow=True),
    "S085": dict(st=["squeeze"]),
    "S086": dict(st=["scatter"]),
    "S087": dict(d="two short sentences; pause between them", st=["Only the lines move"], beat="||"),
    "S088": dict(st=["two"]),
    "S089": dict(beat="|"),
    "S090": dict(),
    "S091": dict(st=["cannot"]),
    "S092": dict(slow=True, d="careful: legal nuance", beat="|"),
    "S093": dict(d="change of side: same neutral tone"),
    "S094": dict(d="a list: small pause at each semicolon"),
    "S095": dict(beat="||"),
    # ---------------------------------------------------------------- C8
    "S096": dict(d="factual, calm"),
    "S097": dict(slow=True),
    "S098": dict(),
    "S099": dict(slow=True, beat="|"),
    "S100": dict(st=["separately"], beat="|"),
    "S101": dict(st=["second question"], beat="|"),
    "S102": dict(rc=True, d="cautious; 'Reports say' carries the weight", st=["Reports say"]),
    "S103": dict(rc=True, st=["disputed"], beat="|"),
    "S104": dict(rc=True),
    "S105": dict(slow=True),
    "S106": dict(st=["isn't automatic"], beat="|"),
    "S107": dict(rc=True, slow=True),
    "S108": dict(rc=True),
    "S109": dict(st=["Speaker decides"], beat="||"),
    # ---------------------------------------------------------------- C9
    "S110": dict(d="clear, procedural", st=["not"]),
    "S111": dict(slow=True),
    "S112": dict(),
    "S113": dict(st=["at least half"], beat="|"),
    "S114": dict(rc=True, slow=True, st=["both"]),
    "S115": dict(rc=True, beat="|"),
    "S116": dict(beat="|"),
    "S117": dict(rc=True, slow=True, st=["shall"]),
    "S118": dict(),
    "S119": dict(st=["before"], beat="|"),
    "S120": dict(st=["Still unclear"]),
    "S121": dict(rc=True, beat="||"),
    # ---------------------------------------------------------------- Closing
    "S122": dict(d="reflective, warm, slowest pace of the film", st=["Supporters"]),
    "S123": dict(beat="|"),
    "S124": dict(st=["Critics"]),
    "S125": dict(st=["equal weight"], beat="||"),
    "S126": dict(st=["same question"]),
    "S127": dict(slow=True, beat="||"),
    "S128": dict(d="final line: unhurried, let it settle; then 2 s of silence", st=["quite literally"], beat="||"),
}

# Facts highlighted automatically in the script: dates, Articles, amendments, figures and legal terms.
LEGAL_TERMS = [
    "Tenth Schedule", "anti-defection law", "Delimitation Commission", "joint sitting", "simple majority",
    "manifestly arbitrary", "party whip", "Scheduled Castes and Tribes", "Gerrymandering", "give assent", "ratify",
    "Union Territories", "present and voting", "Census 2027", "Delimitation Bill", "Joint Action Committee",
    "PRS Legislative Research", "one-third", "two-thirds", "fifteen years", "fifteen days", "50 percent",
    "814 and a half",
]

# Pronunciation and number guide: kept OUT of the spoken lines.
PRONOUNCE = [
    ("Chennai", "CHEN-nye"),
    ("Patna", "PUT-naa"),
    ("Bihar", "bih-HAAR"),
    ("Tamil Nadu", "TAH-mil NAA-doo"),
    ("Kerala", "KEH-ruh-luh"),
    ("Uttar Pradesh", "OOT-tur pruh-DESH"),
    ("Lok Sabha", "lohk SUB-haa"),
    ("Rajya Sabha", "RAAJ-yuh SUB-haa"),
    ("M.K. Stalin", "em-kay STAA-lin"),
    ("PRS", "say the letters: P-R-S"),
    ("MP / MPs / MLAs", "em-PEE / em-PEEZ / em-el-AYZ"),
    ("delimitation", "dee-lim-ih-TAY-shun"),
    ("constituency", "kun-STICH-oo-un-see"),
    ("gerrymandering", "JERRY-man-der-ing"),
    ("Tenth Schedule", "tenth SHED-yool"),
    ("anti-defection", "an-tee dee-FEK-shun"),
    ("manifestly arbitrary", "MAN-ih-fest-lee AR-bih-tra-ree"),
    ("ratify", "RAT-ih-fye"),
    ("assent", "uh-SENT"),
    ("Scheduled Castes", "SHED-yoold KAAS-tiz"),
    ("Census", "SEN-sus"),
]

NUMBERS = [
    ("1952, 1963, 1973", "nineteen fifty-two, nineteen sixty-three, nineteen seventy-three"),
    ("1970s / 1971 / 1976", "the nineteen seventies / nineteen seventy-one / nineteen seventy-six"),
    ("2001 / 2002", "two thousand and one / two thousand and two"),
    ("2011", "twenty eleven (use the same form every time)"),
    ("2023 / 2025 / 2026 / 2027 / 2029", "twenty twenty-three / twenty twenty-five / twenty twenty-six / twenty twenty-seven / twenty twenty-nine"),
    ("2051", "twenty fifty-one"),
    ("Article 82 / 170 / 368", "Article eighty-two / one seventy / three sixty-eight"),
    ("42nd / 84th / 106th Amendment", "forty-second / eighty-fourth / hundred and sixth Amendment"),
    ("132nd Amendment Bill", "hundred and thirty-second Amendment Bill"),
    ("17 April / 30 November", "the seventeenth of April / the thirtieth of November"),
    ("1 December / 3 December / 16 December", "the first of December / the third of December / the sixteenth of December"),
    ("298 votes to 230", "two hundred and ninety-eight votes to two hundred and thirty"),
    ("about 352", "about three hundred and fifty-two"),
    ("363 votes to 166", "three hundred and sixty-three votes to one hundred and sixty-six"),
    ("177 to 65", "one hundred and seventy-seven to sixty-five"),
    ("543 / 550 / 850", "five hundred and forty-three / five hundred and fifty / eight hundred and fifty"),
    ("815 and 35", "eight hundred and fifteen and thirty-five"),
    ("814 and a half", "eight hundred and fourteen and a half"),
    ("about 824", "about eight hundred and twenty-four"),
    ("80 to 120 / 39 to 59 / 20 to 30", "eighty to a hundred and twenty / thirty-nine to fifty-nine / twenty to thirty"),
    ("39 to about 29 / 20 to 14", "thirty-nine to about twenty-nine / twenty to fourteen"),
    ("129 to about 195", "a hundred and twenty-nine to about a hundred and ninety-five"),
    ("500 to 650", "five hundred to six hundred and fifty"),
    ("14 of India's 28", "fourteen of India's twenty-eight"),
    ("50 percent", "fifty percent"),
    ("850 or 824? (chapter title, optional)", "eight-fifty or eight-twenty-four?"),
]

# Optional wording suggestions for easier delivery. NOT applied: the approved wording is kept.
SUGGEST = [
    ("S046-S047", "Changing the Constitution needs a majority of the whole House and two-thirds of members present "
     "and voting: about 352 that day.",
     "Changing the Constitution needs two things: a majority of the whole House, and two-thirds of members present "
     "and voting. That day, about 352.",
     "Shorter breath groups; same meaning."),
    ("S090-S092", "And the Commission is appointed by the Centre, while its final orders cannot be challenged in "
     "court, though the Supreme Court says it can step in if an order is manifestly arbitrary.",
     "And the Commission is appointed by the Centre. Its final orders cannot be challenged in court. But the "
     "Supreme Court says it can step in if an order is manifestly arbitrary.",
     "The longest sentence in the script (33 words); three short sentences are easier to say naturally."),
    ("S111-S113", "Under Article 368, amendments that change how states are represented in Parliament, or how the "
     "President is elected, also need approval from at least half of the state legislatures.",
     "Under Article 368, some amendments also need approval from at least half of the state legislatures: those "
     "that change how states are represented in Parliament, or how the President is elected.",
     "Puts the main point first; the listener doesn't have to hold the clause."),
    ("S094-S095", "a Supreme Court judge, serving or retired, as chair; election commissioners as members; local MPs "
     "and MLAs as non-voting associates; and public hearings on draft maps.",
     "(no word change) read as a list of four, with a clear pause at each semicolon",
     "Delivery only."),
]
