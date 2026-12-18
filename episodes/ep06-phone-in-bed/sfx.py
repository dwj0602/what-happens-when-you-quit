"""Video 6 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Calm night tone: soft pops and clicks on reveals, phone buzzes for Maya, alarm beeps; nothing harsh.
"""


def STOPS(L, D):
    # a beat of silence under "Guess." before each answer
    return [(L('c4', 5) - 0.2, L('c4', 6)), (L('c7', 3) - 0.2, L('c7', 4))]


def DRIVE(L, D):
    # the payoff: the alarm rings, you get up, Maya's text
    return [(L('c7', 9), L('c7', 11) + D('c7', 11))]


def cues(m):
    L, D, put = m.L, m.D, m.put

    def B(sid):
        return m.S[sid]['start']

    def alarm(t, n=4):
        for k in range(n):
            put(m.beep(988, 0.09), t + k * 0.28, 0.18)

    # open: 1:47, the alarm in 5 hours, the phone carried to the kitchen, one number
    put(m.buzz(0.35), L('open', 1) + 0.3, 0.15)
    put(m.popfx(), L('open', 3) + 0.4, 0.3)
    put(m.whoosh(0.7), L('open', 5) + 0.5, 0.2)
    put(m.clunk(), L('open', 5) + 1.4, 0.35)
    put(m.ding(1319, 1.2), L('open', 6) + 0.4, 0.28)

    # c1: the reach, nothing there, the clock, 87%, odd one out, the dark room
    put(m.whoosh(0.5), L('c1', 1) + 0.1, 0.18)
    put(m.clunk(), L('c1', 2) + 0.6, 0.35)
    put(m.popfx(), L('c1', 5) + 0.6, 0.3)
    alarm(L('c1', 7) + 0.4, 3)

    # c2: melatonin dots, blue light, the tablet, the clock shift
    put(m.popfx(), L('c2', 1) + 0.8, 0.3)
    put(m.whoosh(0.8), L('c2', 8) + 0.2, 0.2)

    # c3: 11:52, Maya's midnight text, the choice, the phone goes out the door
    put(m.beep(1175, 0.12), L('c3', 1) + 0.2, 0.18)
    put(m.buzz(0.45), L('c3', 3) + 0.9, 0.2)
    put(m.whoosh(0.9), L('c3', 7) + 0.6, 0.2)
    for k in range(3):
        put(m.popfx(), L('c3', 8) + 0.2 + k * 0.7, 0.3)

    # c4: the guess, 24 minutes, the sitcom
    put(m.ding(1568, 1.4), L('c4', 6) + 0.1, 0.32)
    put(m.popfx(), L('c4', 7) + 0.5, 0.3)

    # c5: the caught mistake, the name, 7 hours
    put(m.ding(1760, 0.8), L('c5', 1) + 1.0, 0.25)
    put(m.popfx(), L('c5', 6) + 1.2, 0.3)

    # c6: the phone comes back, 1:30, alarm, back to zero, "You didn't."
    put(m.buzz(0.35), L('c6', 2) + 0.3, 0.15)
    alarm(L('c6', 3) + 0.2, 4)
    put(m.clunk(), L('c6', 4) + 1.2, 0.35)
    put(m.ding(1319, 1.2), L('c6', 5) + 0.05, 0.3)

    # c7: 66 days, alarm rings and you get up, Maya
    put(m.ding(1568, 1.6), L('c7', 4) + 0.1, 0.32)
    alarm(L('c7', 9) + 0.6, 4)
    put(m.buzz(0.35), L('c7', 10) + 0.2, 0.18)

    # close: next topic
    put(m.popfx(), L('close', 3) + 1.2, 0.3)
