"""Video 1 sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Warm, hopeful tone: no drive beat; soft clicks, pops and dings on reveals.
"""


def cues(m):
    L, D, put = m.L, m.D, m.put

    # open: the cigarette snaps, the counter, TODAY, the timeline
    put(m.clunk(), 0.75, 0.8)
    put(m.popfx(), 2.3, 0.6)
    put(m.boom(1.0), L('open', 1) + 0.6, 0.6)
    for k in range(4):
        put(m.beep(660 + k * 110, 0.1), L('open', 2) + 0.2 + k * 0.6, 0.35)
    put(m.buzz(0.35), L('open', 3) + 0.1, 0.4)

    # c1: heart monitor beeps slowing down, the clock, the first craving
    for k in range(5):
        put(m.beep(988, 0.09), L('c1', 0) + 0.3 + k * (0.65 + k * 0.06), 0.3)
    put(m.popfx(), L('c1', 5) + 0.6, 0.5)
    put(m.rumble(D('c1', 8) + 1.2), L('c1', 8) - 0.3, 0.3)

    # c2: zero, carbon monoxide in the blood, the three days
    put(m.clunk(), L('c2', 0) + D('c2', 0) + 0.05, 0.8)
    put(m.whoosh(0.7), L('c2', 3) - 0.3, 0.5)
    for k in range(3):
        put(m.clunk(), L('c2', 8) + k * 0.5, 0.6)

    # c3: the craving, the question, three answers, easier
    put(m.buzz(0.5), L('c3', 4), 0.5)
    put(m.boom(1.2), L('c3', 5), 0.6)
    for i in (6, 7, 8):
        put(m.popfx(), L('c3', i) + 0.05, 0.6)
    put(m.ding(1319, 1.8), L('c3', 9) + 0.4, 0.5)

    # c4: taste returns, the stairs, the surprise
    put(m.popfx(), L('c4', 1) + 1.2, 0.5)
    put(m.whoosh(0.6), L('c4', 5) - 0.2, 0.4)
    put(m.ding(1568, 1.6), L('c4', 7) + 0.1, 0.5)

    # c5: LESS, the coins, halfway
    put(m.boom(1.0), L('c5', 7) + 0.75, 0.6)
    for k in range(8):
        put(m.popfx(), L('c5', 8) + 0.1 + k * 0.3, 0.35)
    put(m.ding(1175, 1.8), L('c5', 9) + 0.6, 0.45)

    # c6: run for the bus, three checks
    put(m.whoosh(0.8), L('c6', 4) - 0.1, 0.45)
    for k in range(3):
        put(m.popfx(), L('c6', 6) + 0.35 + k * 0.7, 0.55)

    # c7: SHARPLY, confetti, the guess, the count, not money
    put(m.boom(1.0), L('c7', 1) + 0.5, 0.6)
    put(m.crackle(1.6), L('c7', 3) + 0.2, 0.5)
    put(m.beep(523, 0.25), L('c7', 5) + 0.05, 0.4)
    for k in range(9):
        put(m.popfx(), L('c7', 6) + 0.1 + k * 0.28, 0.35)
    put(m.clunk(), L('c7', 8) + 0.7, 0.6)

    # c8: HALF, the number, the table
    put(m.popfx(), L('c8', 0) + D('c8', 0) + 0.05, 0.6)
    put(m.ding(1568, 2.2), L('c8', 5) + 0.2, 0.6)
    for k in range(4):
        put(m.popfx(), L('c8', 7) + 0.5 + k * 0.4, 0.5)

    # close
    put(m.popfx(), L('close', 3) + 0.9, 0.5)
    put(m.popfx(), L('close', 4) + 1.2, 0.5)
