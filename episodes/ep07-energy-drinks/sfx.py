"""Video 7 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Calm, everyday tone: soft pops on reveals, a short hiss when Dee opens a can, gentle beeps for clocks.
"""


def STOPS(L, D):
    # a beat of silence under each "Guess." before the answer
    return [(L('c5', 4) - 0.2, L('c5', 5)), (L('c7', 4) - 0.2, L('c7', 5))]


def DRIVE(L, D):
    # the payoff: "No thanks." through "It's yours."
    return [(L('c8', 2), L('c8', 3) + D('c8', 3))]


def cues(m):
    L, D, put = m.L, m.D, m.put

    # open: 3x, the 2 AM heartbeat, three cans, the cross
    put(m.popfx(), L('open', 0) + 1.8, 0.3)
    put(m.beep(988, 0.1), L('open', 1) + 0.2, 0.15)
    for k in range(3):
        put(m.popfx(), L('open', 3) + 0.2 + k * 0.4, 0.25)
        put(m.clunk(), L('open', 4) + 0.1 + k * 0.85, 0.25)
    put(m.whoosh(0.6), L('open', 6) + 0.3, 0.2)
    put(m.ding(1319, 1.2), L('open', 7) + 0.4, 0.25)

    # c1: throb, the empty spot, withdrawal window, normal, half, fridge, water
    put(m.buzz(0.35), L('c1', 0) + 1.5, 0.12)
    put(m.beep(1175, 0.12), L('c1', 1) + 0.2, 0.15)
    put(m.whoosh(0.7), L('c1', 3) + 1.4, 0.18)
    put(m.popfx(), L('c1', 4) + 0.3, 0.3)
    put(m.popfx(), L('c1', 5) + 0.6, 0.3)
    put(m.clunk(), L('c1', 8) + 1.6, 0.3)
    put(m.popfx(), L('c1', 9) + 0.4, 0.25)

    # c2: the peak, x3, 1 in 8, manageable, Dee's can (hiss)
    put(m.ding(1568, 1.0), L('c2', 0) + 2.2, 0.22)
    put(m.popfx(), L('c2', 2) + 1.4, 0.28)
    put(m.popfx(), L('c2', 5) + 1.0, 0.28)
    put(m.ding(1760, 0.8), L('c2', 6) + 1.0, 0.22)
    put(m.whoosh(0.35, 2.0), L('c2', 7) + 1.6, 0.22)
    put(m.whoosh(0.35, 2.0), L('c2', 8) + 0.1, 0.25)

    # c3: the slump, Dee's offer, countdown, water, tea, the steps, "I'm good."
    for k in range(5):
        put(m.beep(880, 0.08), L('c3', 2) + k * 0.45, 0.14)
    put(m.popfx(), L('c3', 3) + 0.8, 0.28)
    put(m.popfx(), L('c3', 4) + 0.3, 0.28)
    for k in range(6):
        put(m.popfx(), L('c3', 6) + 0.2 + k * 0.2, 0.18)
    put(m.ding(1319, 1.0), L('c3', 7) + 0.2, 0.22)

    # c4: calm heartbeat, the cross, a lot fast, the stamp
    put(m.popfx(), L('c4', 1) + 0.4, 0.28)
    put(m.clunk(), L('c4', 4) + 0.1, 0.3)
    put(m.whoosh(0.6), L('c4', 5) + 0.3, 0.18)
    put(m.clunk(), L('c4', 8) + 0.2, 0.3)
    put(m.buzz(0.45), L('c4', 9) + 0.3, 0.15)

    # c5: the headline buzz, the counter, the guess, 11x, the stamps
    put(m.buzz(0.4), L('c5', 0) + 0.3, 0.15)
    put(m.whoosh(0.9), L('c5', 1) + 0.2, 0.18)
    put(m.ding(1568, 1.4), L('c5', 5) + 0.1, 0.3)
    put(m.clunk(), L('c5', 7) + 0.2, 0.3)
    put(m.clunk(), L('c5', 7) + 1.6, 0.3)

    # c6: the store, midnight beep, the slip, "You didn't.", walking past
    put(m.clunk(), L('c6', 1) + 1.4, 0.3)
    put(m.beep(988, 0.1), L('c6', 2) + 0.2, 0.15)
    put(m.clunk(), L('c6', 3) + 0.9, 0.35)
    put(m.ding(1319, 1.2), L('c6', 4) + 0.05, 0.3)
    put(m.popfx(), L('c6', 6) + 0.8, 0.28)

    # c7: before the alarm, the counter, the guess, 30 min, the stamp
    put(m.popfx(), L('c7', 0) + 1.6, 0.25)
    put(m.whoosh(0.9), L('c7', 2) + 0.2, 0.18)
    put(m.ding(1568, 1.4), L('c7', 5) + 0.1, 0.3)
    put(m.clunk(), L('c7', 9) + 0.2, 0.3)

    # c8: "No thanks.", the 400 mg bar, the cans past it, never mix, heart calm
    put(m.ding(1760, 1.0), L('c8', 2) + 1.0, 0.25)
    put(m.whoosh(0.8), L('c8', 5) + 0.3, 0.18)
    for k in range(3):
        put(m.popfx(), L('c8', 6) + 0.3 + k * 0.7, 0.25)
    put(m.clunk(), L('c8', 7) + 0.4, 0.3)
    put(m.ding(1319, 1.4), L('c8', 8) + 1.6, 0.25)

    # close: next topic
    put(m.popfx(), L('close', 3) + 1.2, 0.3)
