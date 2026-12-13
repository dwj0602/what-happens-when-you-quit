"""Video 4 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Warm, calm tone: soft pops, clicks and dings on reveals; nothing harsh.
"""


def cues(m):
    L, D, put = m.L, m.D, m.put

    def B(sid):
        return m.S[sid]['start']

    # open: the leaf crossed out, the brain lights up, ANOTHER STORY, the timeline, the dream, the review card
    put(m.popfx(), B('open') + 1.1, 0.4)
    put(m.ding(1319, 1.4), B('open') + 2.6, 0.35)
    put(m.clunk(), L('open', 1) + 1.3, 0.4)
    for k in range(4):
        put(m.beep(660 + k * 110, 0.1), L('open', 2) + 0.2 + k * 0.6, 0.22)
    put(m.whoosh(0.8), L('open', 3) + 0.3, 0.25)
    put(m.clunk(), L('open', 4) + 1.7, 0.4)

    # c1: the clock, the restless tags, GUESS., about half lights up, the cravings, the brain
    put(m.popfx(), B('c1') + 1.9, 0.4)
    for k in range(3):
        put(m.popfx(), L('c1', 1) + 0.1 + k * 0.8, 0.3)
    put(m.beep(523, 0.25), L('c1', 4) + 0.05, 0.35)
    for k in range(5):
        put(m.popfx(), L('c1', 5) + 0.15 + k * 0.28, 0.28)
    put(m.ding(1175, 1.4), L('c1', 6) + 1.5, 0.35)
    put(m.ding(1568, 1.6), L('c1', 9) + 0.8, 0.35)

    # c2: receptors, THC docks, some pull back, the bars, STOPPED, coming back, NOT STUCK, sleep peak, hardest days
    for k in range(4):
        put(m.popfx(), L('c2', 1) + 0.8 + k * 0.5, 0.25)
    put(m.whoosh(0.6), L('c2', 2) + 0.9, 0.25)
    put(m.clunk(), L('c2', 4) + 0.5, 0.45)
    put(m.ding(1319, 1.6), L('c2', 5) + 0.6, 0.4)
    put(m.clunk(), L('c2', 6) + 1.2, 0.4)
    put(m.popfx(), L('c2', 7) + 1.7, 0.35)
    put(m.boom(0.9), L('c2', 9) + 0.5, 0.3)

    # c3: THE PEAK, the fuse, BEEP!, peak window, the bars, the check and the cross, the curve turns green
    put(m.clunk(), B('c3') + 2.3, 0.45)
    put(m.crackle(1.2), L('c3', 1) + 1.6, 0.25)
    for k in range(3):
        put(m.beep(1046, 0.08), L('c3', 2) + 0.55 + k * 0.25, 0.25)
    put(m.clunk(), L('c3', 2) + 1.5, 0.4)
    put(m.ding(1175, 1.4), L('c3', 5) + 0.1, 0.35)
    put(m.popfx(), L('c3', 7) + 0.9, 0.4)
    put(m.popfx(), L('c3', 7) + 1.9, 0.4)
    put(m.ding(1568, 1.6), L('c3', 8) + 0.2, 0.35)
    put(m.buzz(0.35), L('c3', 9) + 0.3, 0.2)

    # c4: the text arrives, WHAT DO YOU DO?, the three cards, cleared out, past halfway, the head clears
    put(m.ding(1760, 0.8), B('c4') + 3.5, 0.35)
    put(m.boom(1.0), L('c4', 2) + 0.6, 0.4)
    put(m.ding(1319, 1.4), L('c4', 3) + 2.8, 0.35)
    for i in (4, 5, 6):
        put(m.popfx(), L('c4', i), 0.5)
    put(m.popfx(), L('c4', 7) + 1.1, 0.4)
    put(m.popfx(), L('c4', 7) + 1.7, 0.4)
    put(m.ding(1568, 1.2), L('c4', 7) + 2.0, 0.35)
    put(m.whoosh(0.8), L('c4', 8) + 1.7, 0.25)

    # c5: the keys found, the review, the bars, Boston, memory up, week 1, not permanent, the night
    put(m.ding(1568, 1.2), L('c5', 1) + 1.5, 0.35)
    for k in range(4):
        put(m.popfx(), L('c5', 2) + 0.2 + k * 0.25, 0.22)
    put(m.popfx(), L('c5', 4) + 1.5, 0.35)
    put(m.ding(1319, 1.4), L('c5', 5) + 1.2, 0.35)
    put(m.clunk(), L('c5', 8) + 0.9, 0.4)
    put(m.whoosh(1.0), L('c5', 9) + 0.4, 0.22)

    # c6: the dream, DAY 9 peak, the question marks, the check, the two curves, week 2
    put(m.ding(1760, 1.8), B('c6') + 2.2, 0.3)
    put(m.popfx(), L('c6', 2) + 1.6, 0.35)
    put(m.ding(1175, 1.4), L('c6', 3) + 1.4, 0.35)
    for k in range(3):
        put(m.popfx(), L('c6', 4) + 0.2 + k * 0.3, 0.3)
    put(m.ding(1568, 1.4), L('c6', 5) + 1.9, 0.35)
    put(m.whoosh(0.7), L('c6', 8) + 0.3, 0.25)

    # c7: the meter drops, crossed out, back to normal, lungs clear, the smoke clouds, the IARC card, the car
    put(m.whoosh(0.7), B('c7') + 1.8, 0.25)
    put(m.popfx(), L('c7', 1) + 1.6, 0.35)
    put(m.popfx(), L('c7', 1) + 1.9, 0.35)
    put(m.ding(1319, 1.4), L('c7', 2) + 2.2, 0.35)
    put(m.popfx(), L('c7', 4) + 2.8, 0.35)
    put(m.clunk(), L('c7', 6) + 2.4, 0.35)
    put(m.popfx(), L('c7', 7) + 1.0, 0.35)
    put(m.ding(1568, 1.4), L('c7', 8) + 1.6, 0.35)

    # c8: GUESS., ABOUT 4 WEEKS, the checks, receptors light up, the three steps, the slip, therapy
    put(m.beep(523, 0.25), L('c8', 3) + 0.05, 0.35)
    put(m.boom(1.0), L('c8', 4), 0.45)
    for k in range(4):
        put(m.popfx(), L('c8', 4) + 0.4 + k * 0.15, 0.25)
    put(m.ding(1568, 1.6), L('c8', 5) + 1.6, 0.35)
    for k in range(3):
        put(m.popfx(), L('c8', 6) + k * 1.2, 0.35)
    put(m.popfx(), L('c8', 8) + 1.0, 0.35)
    put(m.popfx(), L('c8', 9) + 1.6, 0.35)

    # close
    for k in range(4):
        put(m.popfx(), L('close', 0) + 0.2 + k * 1.0, 0.35)
    put(m.popfx(), L('close', 2) + 0.9, 0.45)
    put(m.popfx(), L('close', 3) + 1.2, 0.45)
