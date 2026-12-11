"""Video 2 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Warm, hopeful tone: soft clicks, pops and dings on reveals; nothing harsh.
"""


def cues(m):
    L, D, put = m.L, m.D, m.put

    # open: the screen goes dark and is crossed out, MEASURED, the timeline, the surprise
    put(m.clunk(), 0.95, 0.6)
    put(m.popfx(), 1.5, 0.5)
    put(m.boom(1.0), L('open', 1) + 0.9, 0.5)
    for k in range(4):
        put(m.beep(660 + k * 110, 0.1), L('open', 2) + 0.2 + k * 0.6, 0.3)
    put(m.buzz(0.35), L('open', 3) + 0.1, 0.35)
    put(m.ding(1568, 1.4), L('open', 4) + 0.2, 0.45)

    # c1: the tap on the empty slot, the checks, the guess, the hours, the workday
    put(m.popfx(), 1.9, 0.55)
    put(m.buzz(0.3), 2.05, 0.3)
    for k in range(3):
        put(m.popfx(), L('c1', 2) + k * 1.05, 0.4)
    put(m.beep(523, 0.25), L('c1', 4) + 0.05, 0.4)
    for k in range(8):
        put(m.popfx(), L('c1', 5) + 0.2 + k * 0.18, 0.3)
    put(m.ding(1319, 1.6), L('c1', 6) + 0.1, 0.45)
    put(m.whoosh(0.8), L('c1', 8) - 0.2, 0.35)

    # c2: BORED, the two arrows, the notification, FOMO, the real test
    put(m.clunk(), 1.4, 0.5)
    put(m.popfx(), L('c2', 1) + 0.8, 0.45)
    put(m.popfx(), L('c2', 1) + 1.6, 0.45)
    put(m.beep(988, 0.12), L('c2', 4) + 0.4, 0.35)
    for k in range(4):
        put(m.popfx(), L('c2', 5) - 0.1 + k * 0.25, 0.35)
    put(m.rumble(D('c2', 7) + 1.0), L('c2', 7) - 0.2, 0.25)

    # c3: the people light up, the question, three answers, keep going
    for k in range(6):
        put(m.popfx(), L('c3', 1) + 0.7 + k * 0.3, 0.3)
    put(m.boom(1.2), L('c3', 5), 0.5)
    for i in (6, 7, 8):
        put(m.popfx(), L('c3', i) + 0.05, 0.55)
    put(m.ding(1319, 1.8), L('c3', 9) + 1.9, 0.45)

    # c4: the arrows, the hourglass, halfway, night
    for k in range(3):
        put(m.popfx(), L('c4', 2) + 0.3 + k * 0.6, 0.45)
    put(m.whoosh(0.6), L('c4', 4) - 0.1, 0.35)
    put(m.ding(1175, 1.8), L('c4', 6) + 0.6, 0.4)

    # c5: insomnia bar drops, the quarter, results varied
    put(m.ding(1568, 1.4), L('c5', 1) + 1.8, 0.4)
    put(m.popfx(), L('c5', 3) + 1.4, 0.5)
    put(m.whoosh(0.6), L('c5', 4) - 0.1, 0.35)
    put(m.clunk(), L('c5', 7) + 0.1, 0.45)

    # c6: friends arrive, A LITTLE IRONIC, the call
    put(m.popfx(), 2.6, 0.45)
    put(m.boom(1.0), L('c6', 4) + 1.6, 0.45)
    for k in range(3):
        put(m.beep(880, 0.08), L('c6', 5) + 0.3 + k * 0.5, 0.25)

    # c7: the toggle, the 4 weeks, friends, more TV, SMALL / BUT REAL, after the month
    put(m.clunk(), L('c7', 1) + 0.7, 0.55)
    put(m.crackle(1.4), L('c7', 3) + 1.0, 0.4)
    put(m.popfx(), L('c7', 4) + 0.5, 0.45)
    put(m.popfx(), L('c7', 5) + 1.6, 0.45)
    put(m.popfx(), L('c7', 5) + 2.3, 0.5)
    put(m.ding(1568, 1.6), L('c7', 7) + 1.2, 0.45)

    # c8: back on, no big binge, the reset, honest cards, the other side
    put(m.clunk(), 0.5, 0.5)
    put(m.ding(1319, 1.4), L('c8', 3) + 0.4, 0.4)
    put(m.whoosh(0.7), L('c8', 4) + 0.7, 0.35)
    for k in range(4):
        put(m.popfx(), L('c8', 5) + 0.4 + k * 0.4, 0.4)
    put(m.ding(1760, 2.0), L('c8', 7) + 0.4, 0.45)

    # close
    for k in range(4):
        put(m.popfx(), L('close', 0) + 0.2 + k * 0.7, 0.35)
    put(m.popfx(), L('close', 2) + 0.9, 0.45)
    put(m.popfx(), L('close', 3) + 1.2, 0.45)
