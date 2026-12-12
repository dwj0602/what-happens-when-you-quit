"""Video 3 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Warm, calm tone: soft pops, clicks and dings on reveals; nothing harsh.
"""


def cues(m):
    L, D, put = m.L, m.D, m.put

    def B(sid):
        return m.S[sid]['start']

    # open: MORE ALERT?, the bar back to normal + BACK TO NORMAL, the timeline, the head, day 9
    put(m.popfx(), B('open') + 1.0, 0.45)
    put(m.ding(1175, 1.4), L('open', 1) + 2.2, 0.4)
    for k in range(4):
        put(m.beep(660 + k * 110, 0.1), L('open', 2) + 0.2 + k * 0.6, 0.25)
    put(m.buzz(0.3), L('open', 3) + 0.4, 0.3)
    put(m.popfx(), L('open', 4) + 0.1, 0.45)

    # c1: the curve + HALF, adenosine builds, caffeine blocks, more cups, TWICE, the morning
    put(m.ding(1319, 1.4), B('c1') + 3.4, 0.4)
    for k in range(5):
        put(m.popfx(), L('c1', 3) + 0.4 + k * 0.24, 0.3)
    for k in range(3):
        put(m.popfx(), L('c1', 5) + 0.2 + k * 0.5, 0.4)
    put(m.clunk(), L('c1', 7) - 0.1 + 1.9 + 0.12, 0.45)
    put(m.whoosh(0.8), L('c1', 8) - 0.2, 0.3)

    # c2: the symptom list, half the people light up, NOT WEAK / NORMAL, blood flow up, the slow morning
    for k in range(4):
        put(m.popfx(), L('c2', 1) - 0.12 + 0.1 + k * 0.25, 0.3)
    for k in range(5):
        put(m.popfx(), L('c2', 2) + 0.5 + k * 0.3, 0.3)
    put(m.buzz(0.3), L('c2', 3) + 0.6, 0.3)
    put(m.ding(1568, 1.2), L('c2', 3) + 1.4, 0.4)
    put(m.whoosh(0.7), L('c2', 4) + 0.8, 0.3)

    # c3: the peak, TIRED/FOGGY/SHORT-TEMPERED, x3, the 13 light up, the small cup, IT EASES
    put(m.boom(1.0), B('c3') + 3.0, 0.4)
    for k in range(3):
        put(m.popfx(), L('c3', 1) + k * 0.75, 0.4)
    for k in range(3):
        put(m.beep(880, 0.08), L('c3', 2) + k * 0.8, 0.25)
    for k in range(4):
        put(m.popfx(), L('c3', 4) + 0.6 + k * 0.35, 0.3)
    put(m.crackle(1.0), L('c3', 5) + 0.2, 0.3)
    put(m.clunk(), L('c3', 6) + 1.0, 0.45)
    put(m.ding(1319, 1.6), L('c3', 8) + 0.8, 0.4)

    # c4: heavy eyelids, the coffee pot, WHAT DO YOU DO?, three answers, the decaf mix, halfway, night
    put(m.rumble(1.6), L('c4', 1) - 0.1, 0.25)
    put(m.boom(1.2), L('c4', 2), 0.45)
    for i in (3, 4, 5):
        put(m.popfx(), L('c4', i), 0.55)
    for k in range(4):
        put(m.popfx(), L('c4', 7) + 0.1 + k * 0.35, 0.35)
    put(m.ding(1175, 1.8), L('c4', 8) + 0.8, 0.4)

    # c5: the 6-hour line, GUESS., the reveal, THEY DIDN'T NOTICE, the cups
    put(m.whoosh(0.7), L('c5', 2) + 0.4, 0.3)
    put(m.beep(523, 0.25), L('c5', 4) + 0.05, 0.4)
    put(m.boom(1.0), L('c5', 5), 0.5)
    put(m.clunk(), L('c5', 6) + 0.4, 0.5)
    for k in range(3):
        put(m.popfx(), L('c5', 7) + 0.2 + k * 0.3, 0.35)

    # c6: withdrawal over, crossed out, the truth, the alertness bars, SAME, nothing to undo
    put(m.ding(1568, 1.6), B('c6') + 1.6, 0.4)
    put(m.popfx(), L('c6', 1) + 0.5, 0.4)
    put(m.popfx(), L('c6', 1) + 1.1, 0.4)
    put(m.boom(1.0), L('c6', 2) + 0.2, 0.4)
    put(m.popfx(), L('c6', 5) + 0.2, 0.4)
    put(m.popfx(), L('c6', 6) + 0.2, 0.4)
    put(m.ding(1760, 1.6), L('c6', 6) + 1.1, 0.45)
    put(m.whoosh(0.8), L('c6', 8) + 0.2, 0.3)

    # c7: JITTERS settles and is crossed out, the racing heart, the calm heart, the street, 400 mg, the choice
    put(m.buzz(0.45), B('c7') + 1.5, 0.25)
    put(m.ding(1319, 1.2), B('c7') + 2.6, 0.35)
    for k in range(3):
        put(m.popfx(), L('c7', 4) + 0.3 + k * 0.9, 0.4)
    put(m.ding(1175, 1.4), L('c7', 6) + 1.2, 0.35)
    put(m.clunk(), L('c7', 7) + 0.6, 0.45)
    put(m.popfx(), L('c7', 7) + 1.0, 0.45)

    # c8: NEED / CHOICE, the two paths, 5 PM, hidden caffeine, NOT ZERO, you got through it
    put(m.clunk(), B('c8') + 1.8, 0.45)
    put(m.popfx(), B('c8') + 2.2, 0.45)
    put(m.beep(988, 0.2), L('c8', 3) + 0.4, 0.3)
    for k in range(4):
        put(m.popfx(), L('c8', 4) + 0.6 + k * 0.7, 0.35)
    put(m.boom(0.9), L('c8', 5) + 1.0, 0.4)
    put(m.ding(1760, 2.0), L('c8', 7) + 0.8, 0.45)

    # close
    for k in range(4):
        put(m.popfx(), L('close', 0) + 0.2 + k * 0.7, 0.35)
    put(m.popfx(), L('close', 2) + 0.9, 0.45)
    put(m.popfx(), L('close', 3) + 1.2, 0.45)
