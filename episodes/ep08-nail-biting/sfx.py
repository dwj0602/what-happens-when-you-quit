"""Video 8 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Light, everyday tone: soft pops on reveals, beeps for the countdown, a clunk for the slip.
"""


def STOPS(L, D):
    # a beat of silence under each "Guess." before the answer
    return [(L('c5', 3) - 0.2, L('c5', 4)), (L('c7', 6) - 0.2, L('c7', 7))]


def DRIVE(L, D):
    # the payoff: "Then, at a party..." through "Sam just grins."
    return [(L('c8', 7), L('c8', 9) + D('c8', 9))]


def cues(m):
    L, D, put = m.L, m.D, m.put

    # open: 3 in 10, today you stop, handshake, the date
    for k in range(3):
        put(m.popfx(), L('open', 0) + 0.8 + k * 0.25, 0.25)
    put(m.ding(1319, 1.0), L('open', 1) + 1.2, 0.22)
    put(m.whoosh(0.6), L('open', 3) + 0.3, 0.18)
    put(m.clunk(), L('open', 4) + 1.6, 0.25)
    put(m.ding(1568, 1.0), L('open', 5) + 0.9, 0.22)
    put(m.popfx(), L('open', 6) + 1.0, 0.28)

    # c1: three places, autopilot, triggers, the note, Sam laughs
    for k in range(3):
        put(m.popfx(), L('c1', 1) + 0.1 + k * 0.7, 0.25)
    put(m.buzz(0.35), L('c1', 2) + 0.8, 0.12)
    for k in range(4):
        put(m.popfx(), L('c1', 4) + 0.05 + k * 0.5, 0.25)
    put(m.beep(1175, 0.1), L('c1', 6) + 0.3, 0.12)
    put(m.ding(1319, 0.8), L('c1', 7) + 1.0, 0.2)
    put(m.popfx(), L('c1', 8) + 0.8, 0.25)

    # c2: snip, the polish, ugh, the hand drops, chipped tooth
    for k in range(4):
        put(m.clunk(), L('c2', 0) + 2.2 + k * 0.3, 0.15)
    put(m.whoosh(0.5), L('c2', 2) + 0.3, 0.15)
    put(m.buzz(0.5), L('c2', 5) + 0.05, 0.2)
    put(m.popfx(), L('c2', 6) + 0.3, 0.25)
    put(m.whoosh(0.6), L('c2', 7) + 0.3, 0.18)
    put(m.clunk(), L('c2', 8) + 0.8, 0.25)

    # c3: the countdown, the options, the urge fades
    for k in range(5):
        put(m.beep(880, 0.08), L('c3', 3) + k * 0.45, 0.14)
    for i in (4, 5, 6):
        put(m.popfx(), L('c3', i) + 0.3, 0.28)
    put(m.popfx(), L('c3', 7) + 0.4, 0.22)
    put(m.ding(1319, 1.0), L('c3', 9) + 0.6, 0.22)

    # c4: cuts, the open door, germs, the doctor line
    put(m.whoosh(0.7), L('c4', 2) + 0.3, 0.18)
    put(m.buzz(0.4), L('c4', 3) + 0.4, 0.12)
    for k in range(3):
        put(m.popfx(), L('c4', 5) + 0.6 + k * 0.6, 0.22)
    for k in range(3):
        put(m.beep(988, 0.08), L('c4', 7) + 0.2 + k * 0.5, 0.12)

    # c5: the ruler, the guess, 3.5 mm, the coins, six months, the head
    put(m.popfx(), L('c5', 1) + 0.6, 0.25)
    put(m.ding(1568, 1.4), L('c5', 4) + 0.1, 0.3)
    put(m.clunk(), L('c5', 5) + 0.2, 0.25)
    put(m.clunk(), L('c5', 5) + 0.6, 0.25)
    put(m.whoosh(0.8), L('c5', 6) + 0.6, 0.18)
    put(m.ding(1319, 1.2), L('c5', 8) + 2.0, 0.22)

    # c6: 1 AM, you look down, the slip, scolding crossed out, one finger at a time
    put(m.beep(988, 0.1), L('c6', 1) + 0.2, 0.15)
    put(m.clunk(), L('c6', 3) + 0.5, 0.35)
    put(m.whoosh(0.5), L('c6', 5) + 0.3, 0.18)
    for k in range(5):
        put(m.popfx(), L('c6', 7) + k * 0.52, 0.2)
    put(m.whoosh(0.4, 2.0), L('c6', 8) + 0.1, 0.2)

    # c7: the study, the guess, about half, 1 in 5
    put(m.popfx(), L('c7', 3) + 0.2, 0.25)
    put(m.popfx(), L('c7', 4) + 0.8, 0.22)
    put(m.popfx(), L('c7', 4) + 1.4, 0.22)
    put(m.ding(1568, 1.4), L('c7', 7) + 0.1, 0.3)
    put(m.popfx(), L('c7', 8) + 1.0, 0.25)

    # c8: the curve, 66 days, 21 crossed, March 6, one miss, the handshake
    put(m.whoosh(0.9), L('c8', 2) + 0.2, 0.18)
    put(m.ding(1568, 1.2), L('c8', 3) + 0.6, 0.28)
    put(m.clunk(), L('c8', 4) + 0.4, 0.25)
    put(m.popfx(), L('c8', 5) + 1.2, 0.25)
    put(m.ding(1319, 1.2), L('c8', 5) + 2.6, 0.22)
    put(m.popfx(), L('c8', 6) + 0.4, 0.22)
    put(m.ding(1760, 1.2), L('c8', 8) + 0.3, 0.28)

    # close: next topic
    put(m.popfx(), L('close', 3) + 1.2, 0.3)
