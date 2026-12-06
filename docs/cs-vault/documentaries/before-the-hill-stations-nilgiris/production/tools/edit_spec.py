"""
Edit decision spec for "Before the Hill Stations" (review cut). This is the scene plan in machine form.

Every narration block (id "ch.bb", from narration/script_blocks.json) gets a list of shots. A block's
visual span runs from its first word to the first word of the next block, including any hold after it.
Shots inside a span split it by weight. `sec=` pins a shot's length; the remaining time is shared by weight.

Shot = dict(a=asset, w=weight, m=move, ...)
  a: an image key from assets/images_register.json, or "g:<graphic>" (drawn in render.py)
  m: in | out | l | r | u | d | drift      (push-in, pull-out, pan left/right, tilt up/down, slow drift)
  fx, fy: focus point (0-1) for the move;  z: zoom range (start, end)
  fit: True shows the whole picture (letterboxed over a blurred copy of itself) instead of filling the frame
  page: True treats it as a book-page scan (a band of the page around fy fills the frame, paper toned)
Overlays per block: tl = timeline-bar state; att = held attribution line; review = ⚑ review tag.
"""

# Holds (seconds) inserted AFTER a block, before the next block starts. Default gap 0.45 s is in the WAV.
HOLD_AFTER = {
    "0.02": 2.9,   # [SILENCE 1.2 s] in the script, extended so the 1837 card can be read
    "0.04": 0.8,   # then the logo sting (4 s)
    "1.00": 1.2, "1.04": 2.4, "1.05": 1.0, "1.08": 2.2, "1.09": 0.6,
    "2.00": 1.0, "2.05": 1.6,
    "3.02": 1.8, "3.03": 5.5, "3.04": 1.5,
    "4.01": 1.4, "4.04": 2.4, "4.06": 0.6, "4.07": 3.4,   # [SILENCE 1.4 s] + the full 1837 card
    "4.08": 1.6, "4.09": 1.2, "4.10": 1.0, "4.12": 0.8,
    "5.01": 2.6, "5.03": 1.0, "5.04": 1.2, "5.05": 1.2,   # [SILENCE 1.0 s] before "Not their right"
    "5.06": 2.6,
    "6.01": 1.4, "6.02": 1.6, "6.05": 15.0,  # the visual-only map beat
    "6.07": 2.2,
    "7.01": 1.4, "7.02": 2.6, "7.04": 3.5,   # [SILENCE 1.5 s] + fade to black
}
# Time before a chapter's first block (chapter card / opening black).
PRE = {0: 1.0, 1: 3.4, 2: 3.4, 3: 3.4, 4: 3.4, 5: 3.4, 6: 3.4, 7: 1.6}
STING_SEC = 4.0
END_SEC = 6.0

CHAPTER_CARDS = {
    1: ("TODAMALA", "“the Toda mountains”, 1602"),
    2: ("SURVEYORS AND SMUGGLERS", "1799–1822"),
    3: ("USERS, NOT OWNERS", "1827–1830"),
    4: ("KANDELMUND", "1831–1837"),
    5: ("THE WORD “PRIVILEGE”", "1839–1843"),
    6: ("THE MAP", "1847–TODAY"),
}

Q = {  # quote cards: text, source line (all quotations exactly as in draft 2 / the verification log)
    "q1837a": ("“We are unwilling to accept it … and will never agree to accept it hereafter.”",
               "Todas of Kandelmund, written statement, 1837, as quoted in G. Cederlöf (2002)"),
    "q1837b": ("“We have heard of the arrival of the money, we are unwilling to accept it … and will never agree to accept it hereafter.”",
               "Todas of Kandelmund, 1837 (India Office Records), quoted in Cederlöf (2002)"),
    "qjesuit": ("“…a village of 150 to 200 souls…”\n\n“These trade with the Thodares and sell them rice, buying buffalo butter from them.”",
                "Jesuit report, 1603 (BL Add. MS 9853), trans. in W. H. R. Rivers, The Todas (1906)"),
    "qhoysala": ("“frightened the Todas”",
                 "Inscription Ch. 83, 1117 CE, trans. B. L. Rice (1898)"),
    "qrivers": ("“From 1602 to 1812 we have… no record of the Todas.”",
                "W. H. R. Rivers, The Todas (1906)"),
    "qsullivan": ("“The Todawars can show as clear a proprietary right to the soil they now occupy as can be produced by the Mirassidars of Malabar.”\n\n“Having been the means of introducing Europeans and strangers to the Neilgherries, I am bound… to assert the rights of the inhabitants.”",
                  "J. Sullivan to the Board of Revenue, 31 Dec 1829, in Grigg (1880)"),
    "qscanty": ("“The scanty number of the Toda population cannot be held to bar their claims.”",
                "J. Sullivan, 31 Dec 1829, in Grigg (1880)"),
    "qeffigies": ("“the effigies of their gods and the monuments of their ancestors.”",
                  "Grigg (1880)"),
    "qbound": ("“wrote whatever they liked as the boundaries… We believed up to this time that it was our own.”",
               "Todas of Kandelmund, 1837, quoted in Cederlöf (2002)"),
    "qbrink": ("“to the brink of destruction.”",
               "As reported by the Todas of Kandelmund to colonial officials, 1837, quoted in Cederlöf (2002)"),
    "qsuper": ("“superstitious beliefs.”",
               "Colonial officials, 1837, quoted in Cederlöf (2002)"),
    "qannual": ("“either by payment of annual rent or otherwise.”",
                "Court of Directors, 1839, in Grigg (1880)"),
    "qquitrent": ("“…on payment of a ‘quit-rent’ of Rupees 150.”",
                  "Agreement of 1840, in Grigg (1880)"),
    "qsecured": ("“secured from all interference”\n\n“absolute right in them declared”",
                 "Court of Directors’ despatch, 21 June 1843, in Grigg (1880)"),
    "qpasture": ("“the right of occupying the land for purposes of pasturage.”",
                 "Court of Directors’ despatch, 21 June 1843, in Grigg (1880)"),
    "qdeprived": ("“practically, though not overtly, deprived the Toda”",
                  "H. B. Grigg, A Manual of the Nīlagiri District (1880)"),
    "qwaste": ("“in which no rights of private proprietorship or exclusive occupancy exist.”",
               "Waste Land Rules, 1863, in Grigg (1880)"),
    "qcommunal": ("“the communal claims of a village to the lands within its ancient limits”",
                  "H. B. Grigg (1880), on the Waste Land Rules of 1863"),
    "qwastelands": ("“British settlers viewed grasslands as wastelands.”",
                    "Vijay Ramesh, lead author, Ramesh et al., Global Change Biology (2025)"),
    "qvasamalli": ("“Now, we manage to keep a few for our rituals.”\n\n“Without land, without buffalo, there is no Toda at all.”",
                   "Vasamalli Kurtozen, Mongabay India (2019)"),
}

ATT_CH4 = ("As reported by the Todas of Kandelmund to colonial officials, 1837 "
           "(sub-collector’s letter, 31 Mar 1837; quoted in Cederlöf 2002).")

S = lambda a, w=1.0, m="in", **k: dict(a=a, w=w, m=m, **k)

SHOTS = {
    # ---------------- 0 · COLD OPEN ----------------
    # Dark Files hook: open on the place itself (Barron's Kandelmund, 1837), then the present-day hills
    "0.00": [S("kandelmund_1837", 1.3, "in", z=(1.02, 1.14), fx=0.42, fy=0.55), S("mukurthi_sunset", 0.9, "in", fy=0.6)],
    "0.01": [S("grigg_plan_1829", 1.3, "in", fx=0.45, fy=0.5, tl="1836"), S("peacocke_munds", 1, "l", tl="1836")],
    "0.02": [S("toda_hut_1870", 1, "in", fy=0.45, tl="1837"), S("g:quote:q1837a", 1.0, "drift", sec=5.2, tl="1837")],
    "0.03": [S("ooty_doddabetta", 1, "in", fy=0.55)],
    "0.04": [S("bourne_plateau", 1, "in", fx=0.72, fy=0.38, z=(1.9, 2.2)), S("toda_1871", 1, "u", fit=True), S("ooty_mist", 1.1, "r")],
    # ---------------- 1 · TODAMALA ----------------
    "1.00": [S("g:map_india:lift", 1.4, "drift"), S("nilgiri_bandipur", 1, "r"), S("nilgiri_mountains", 1, "in")],
    "1.01": [S("toda_buffalo_1909", 1, "in", fy=0.55), S("toda_mund_1913", 1, "l"), S("badagas_thurston", 1.1, "in", fit=True),
             S("shola", 0.9, "r"), S("kurumba_1906", 0.9, "in", fit=True)],
    "1.02": [S("badaga_toda_rivers", 1, "in", fit=True)],
    "1.03": [S("g:map_india:calicut", 1.2, "drift"), S("nilgiri_slope", 1, "u", grade="night"), S("dutta_travel_1906", 1, "d", fit=True)],
    "1.04": [S("rivers_p721", 1, "d", page=True, fy=0.45), S("g:quote:qjesuit", 1.5, "drift")],
    "1.05": [S("misty_kotagiri", 0.8, "r"), S("ec4_p19", 1.2, "in", page=True, fy=0.55), S("g:quote:qhoysala", 0.9, "drift")],
    "1.06": [S("nilgiri_mountains", 1, "l", fy=0.6)],
    "1.07": [S("breeks_map", 1, "in", fx=0.55, fy=0.45), S("gentle_slopes", 1, "r")],
    "1.08": [S("rivers_p694", 1, "d", page=True, fy=0.62), S("g:counter", 1.4, "drift")],
    "1.09": [S("g:counter_end", 1, "drift")],
    # ---------------- 2 · SURVEYORS AND SMUGGLERS ----------------
    "2.00": [S("g:map_india:1799", 1.2, "drift"), S("fort_george_daniell", 1, "r")],
    "2.01": [S("rivers_p694", 1, "u", page=True, fy=0.78), S("todas_1880s", 1, "in", fit=True)],
    "2.02": [S("madras_journal_1857", 1, "in", fit=True), S("misty_kotagiri", 1, "r"), S("nilgiri_mountains", 1, "in", fy=0.55)],
    "2.03": [S("lewis_ooty_1833", 1.2, "in", fit=True), S("stonehouse_1905", 1, "in", fit=True)],
    "2.04": [S("g:stat:Rs 100|Sullivan’s own figure for his first land, as reported in the Board of Revenue records|Cederlöf (2002)", 1, "drift")],
    "2.05": [S("bourne_lake_1864", 1, "r"), S("grigg_p6", 1.3, "u", page=True, fy=0.9,
             over="Ootacamund: “derivation… doubtful” — H. B. Grigg, 1880")],
    "2.06": [S("peacocke_ooty", 1, "in", fit=True)],
    # ---------------- 3 · USERS, NOT OWNERS ----------------
    "3.00": [S("grigg_p290", 0.9, "d", page=True, fy=0.5, tl=""), S("grigg_plan_1829", 1.3, "in", fx=0.5, fy=0.55, tl=""),
             S("bourne_todas_1865", 1, "in", fit=True, tl="")],
    "3.01": [S("coonoor_1870", 1, "r", tl="")],
    "3.02": [S("fort_george_daniell", 0.6, "l", tl=""), S("g:owners_users", 1.6, "drift", tl="")],
    "3.03": [S("grigg_p329", 1, "d", page=True, fy=0.33, tl=""), S("g:quote:qsullivan", 1.5, "drift", tl="")],
    "3.04": [S("rijks_toda_men", 1, "in", fit=True, tl=""), S("rijks_toda_women", 1, "in", fit=True, tl=""),
             S("g:quote:qscanty", 1.2, "drift", tl="")],
    "3.05": [S("kitlv_toda_house", 1, "in", fit=True, tl=""), S("toda_hut_1870", 1, "out", tl="")],
    # ---------------- 4 · KANDELMUND ----------------
    "4.00": [S("kandelmund_1837", 1.1, "out", fx=0.45, fy=0.5, z=(1.25, 1.0)), S("kandelmund_1837", 1, "r", fy=0.62, z=(1.7, 1.7))],
    "4.01": [S("grigg_p332", 1, "d", page=True, fy=0.38), S("g:quote:qeffigies", 1, "drift")],
    "4.02": [S("peacocke_munds", 1, "in", fx=0.5, fy=0.55)],
    "4.03": [S("grigg_plan_1829", 1, "out", tl="1836"), S("g:map_plateau:ooty", 1.2, "drift", tl="1836")],
    "4.04": [S("g:marks", 1, "drift", tl="1836")],
    "4.05": [S("bourne_mund_1869", 1, "in", fy=0.5, tl="1836")],
    "4.06": [S("kandelmund_1837", 1, "in", fx=0.3, fy=0.62, z=(1.9, 2.1), tl="1836")],
    "4.07": [S("g:quote:q1837b", 1, "drift", tl="1837")],
    "4.08": [S("toda_buffalo_1909", 1, "r", tl="1837"), S("grass_avalanche", 0.8, "in", tl="1837"), S("g:quote:qbound", 1.4, "drift", tl="1837")],
    "4.09": [S("misty_kotagiri", 1, "drift", att=1, review=1, tl="1837"), S("mukurthi_sunset", 1, "in", att=1, review=1, tl="1837"),
             S("g:quote:qbrink", 0.8, "drift", att=1, review=1, tl="1837"), S("shola", 1, "l", att=1, review=1, grade="dusk", tl="1837"),
             S("gentle_slopes", 1, "out", att=1, review=1, grade="dusk", tl="1837")],
    "4.10": [S("fort_george_daniell", 1, "in", tl="1837"), S("g:quote:qsuper", 0.8, "drift", tl="1837")],
    "4.11": [S("g:text:Goondoogul|A Toda, working as the government’s village officer (monegar).|He persuaded the first signatories — and later signed the refusal.|Source: Cederlöf (2002), from the India Office Records", 1.3, "drift", tl="1837"),
             S("bourne_mund_1869", 1, "l", tl="1837"), S("peacocke_munds", 1, "r", tl="1837")],
    "4.12": [S("kandelmund_1837", 1, "out", z=(1.35, 1.0), tl="1837")],
    # ---------------- 5 · THE WORD "PRIVILEGE" ----------------
    "5.00": [S("east_india_house", 1, "in", fit=True, tl=""), S("grigg_p335", 1, "d", page=True, fy=0.55, tl="")],
    "5.01": [S("grigg_p336", 1, "d", page=True, fy=0.42, tl="1840"), S("g:quote:qquitrent", 1, "drift", tl="1840"),
             S("grigg_plan_1829", 1.1, "drift", tint="ceded", tl="1840")],
    "5.02": [S("grigg_p339", 1, "d", page=True, fy=0.66, tl="1843")],
    "5.03": [S("bourne_mund_1869", 1, "in", tl="1843"), S("g:quote:qsecured", 1.2, "drift", tl="1843")],
    "5.04": [S("nilgiri_mountains", 1, "r", tl="1843"), S("g:quote:qpasture", 1.2, "drift", tl="1843"), S("badagas_thurston", 0.9, "in", fit=True, tl="1843")],
    "5.05": [S("grigg_p340", 1, "u", page=True, fy=0.4, tl="1843")],
    "5.06": [S("g:privilege", 1, "drift", tl="1843")],
    "5.07": [S("g:map_plateau:plain", 1, "drift", tl="1843")],
    # ---------------- 6 · THE MAP ----------------
    "6.00": [S("g:map_plateau:survey", 1, "drift")],
    "6.01": [S("grigg_p341", 1, "d", page=True, fy=0.75), S("grigg_p342", 1, "d", page=True, fy=0.5), S("g:quote:qdeprived", 1, "drift")],
    "6.02": [S("grigg_p342", 1, "d", page=True, fy=0.72), S("g:quote:qwaste", 1.1, "drift"), S("g:quote:qcommunal", 1.1, "drift"),
             S("kotagiri_view", 0.9, "r")],
    "6.03": [S("tea_kotagiri", 0.8, "r"), S("road_avalanche", 0.8, "in"), S("ooty_mountain_tea", 0.8, "l"),
             S("rail_1900", 1, "in", fit=True), S("nmr_steam", 0.9, "r")],
    "6.04": [S("g:sheets", 1, "drift")],
    "6.05": [S("g:map_plateau:trace", 1, "drift", sec=6.5), S("g:area", 1, "drift", sec=13.0), S("ooty_tea_factory", 1, "r")],
    "6.06": [S("g:area_end", 1, "drift"), S("pipit", 0.8, "in"), S("emerald_avalanche", 0.9, "r")],
    "6.07": [S("g:quote:qwastelands", 1, "drift")],
    # ---------------- 7 · CLOSE ----------------
    "7.00": [S("g:census", 1.2, "drift"), S("avalanche_lake", 1, "r"), S("grass_avalanche", 0.9, "in")],
    "7.01": [S("gentle_slopes", 0.9, "r"), S("g:quote:qvasamalli", 1.5, "drift")],
    "7.02": [S("ooty_doddabetta", 1, "out"), S("toda_mund_1913", 1, "in"), S("g:timeline_full", 1.3, "drift"),
             S("g:quote:q1837a", 1.1, "drift")],
    "7.03": [S("kandelmund_1837", 1, "out", z=(1.15, 1.0))],
    "7.04": [S("nilgiri_hills_vr", 1, "in", fade_out=2.0)],
}
