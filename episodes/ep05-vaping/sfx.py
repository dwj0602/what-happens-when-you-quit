"""Video 5 sound cues. Loaded by engine/mix.py.

L(scene, i) = absolute start time (s) of line i, D(scene, i) = its duration, B(scene) = scene start.
Chapter whooshes/booms, the title boom and fact-card dings are automatic; these are the extras.
Warm, hopeful tone: soft pops, clicks and dings on reveals, chat-message dings for Jordan; nothing harsh.
"""


def STOPS(L, D):
    # a beat of silence under "All of them, waiting." (the extra receptors)
    return [(L('c3', 6) - 0.2, L('c3', 6) + D('c3', 6))]


def DRIVE(L, D):
    # the climax: the ordinary morning, the charger in the trash, the text to Jordan
    return [(L('c8', 6), L('c8', 9) + D('c8', 9))]


def cues(m):
    L, D, put = m.L, m.D, m.put

    def B(sid):
        return m.S[sid]['start']

    # open: the vape crossed out, HALF GONE, the reach, the timeline, the reason, the brain card
    put(m.popfx(), B('open') + 1.1, 0.4)
    put(m.clunk(), B('open') + 2.9, 0.4)
    put(m.whoosh(0.6), L('open', 1) + 0.4, 0.2)
    for k in range(4):
        put(m.beep(660 + k * 110, 0.1), L('open', 2) + 0.2 + k * 0.6, 0.22)
    put(m.popfx(), L('open', 3) + 0.2, 0.35)
    put(m.popfx(), L('open', 4) + 0.6, 0.35)
    put(m.ding(1319, 1.4), L('open', 5) + 0.8, 0.3)

    # c1: the craving, EMPTY, the trash, the drop, the brain notices, the push, nothing pushing, the texts
    put(m.buzz(0.35), B('c1') + 1.8, 0.18)
    put(m.clunk(), L('c1', 2) + 0.05, 0.45)
    put(m.popfx(), L('c1', 2) + 0.8, 0.3)
    put(m.whoosh(0.8), L('c1', 3) + 0.2, 0.22)
    put(m.buzz(0.35), L('c1', 4) + 0.4, 0.15)
    put(m.popfx(), L('c1', 5) + 0.8, 0.3)
    put(m.popfx(), L('c1', 5) + 1.2, 0.3)
    put(m.ding(1175, 1.4), L('c1', 6) + 0.3, 0.3)
    put(m.ding(1760, 0.8), L('c1', 7) + 0.8, 0.3)
    put(m.popfx(), L('c1', 8) + 0.6, 0.35)
    put(m.clunk(), L('c1', 8) + 1.4, 0.4)
    put(m.whoosh(1.0), L('c1', 9) + 0.3, 0.2)

    # c2: the fuse, IT FEELS PERSONAL, tense / on edge, the three tags, the email x3, the night, Jordan, one day
    put(m.crackle(3.0), B('c2') + 1.6, 0.18)
    put(m.popfx(), L('c2', 1) + 1.6, 0.35)
    for k, dt in enumerate((0.4, 1.6, 2.2)):
        put(m.popfx(), L('c2', 2) + dt, 0.3)
    for k in range(3):
        put(m.popfx(), L('c2', 3) + 0.1 + k * 0.6, 0.3)
    for k in range(3):
        put(m.beep(880, 0.08), L('c2', 4) + 0.3 + k * 0.66, 0.2)
    put(m.popfx(), L('c2', 7) + 0.3, 0.3)
    put(m.ding(1760, 0.8), L('c2', 8) + 0.4, 0.3)
    put(m.ding(1760, 0.8), L('c2', 8) + 1.8, 0.3)
    put(m.boom(0.9), L('c2', 9) + 0.5, 0.3)

    # c3: PEAK, the reach, the charger, the bars, the extra receptors, the scan bars, ALL WAITING, Jordan, easier
    put(m.clunk(), B('c3') + 2.6, 0.4)
    put(m.whoosh(0.6), L('c3', 1) + 0.3, 0.18)
    put(m.popfx(), L('c3', 2) + 0.3, 0.35)
    for k in range(3):
        put(m.popfx(), L('c3', 3) + 0.3 + k * 0.5, 0.28)
    put(m.popfx(), L('c3', 4) + 1.5, 0.3)
    put(m.popfx(), L('c3', 4) + 2.2, 0.3)
    put(m.ding(1319, 1.4), L('c3', 5) + 1.8, 0.3)
    put(m.boom(0.9), L('c3', 6) + 0.3, 0.35)
    put(m.ding(1760, 0.8), L('c3', 7) + 0.3, 0.3)
    put(m.ding(1760, 0.8), L('c3', 7) + 1.4, 0.3)
    put(m.ding(1568, 1.4), L('c3', 8) + 1.4, 0.35)
    put(m.whoosh(0.8), L('c3', 9) + 0.6, 0.2)

    # c4: the vape held out, WHAT DO YOU DO?, GUESS., A FEW MINUTES, IT ISN'T, the line, outside, the wave passes
    put(m.whoosh(0.5), B('c4') + 1.6, 0.15)
    put(m.boom(1.0), L('c4', 1) + 1.1, 0.35)
    put(m.beep(523, 0.25), L('c4', 3) + 0.05, 0.35)
    put(m.ding(1568, 1.6), L('c4', 4) + 0.1, 0.4)
    put(m.clunk(), L('c4', 5) + 1.0, 0.35)
    put(m.popfx(), L('c4', 6) + 0.9, 0.4)
    put(m.whoosh(1.2), L('c4', 7) + 0.6, 0.15)
    put(m.ding(1319, 1.4), L('c4', 8) + 1.8, 0.35)
    put(m.whoosh(0.8), L('c4', 9) + 0.3, 0.2)

    # c5: the movie, the crosses, YOU ARE HERE, 2 TO 4 WEEKS, THAT'S NORMAL, under 25, the callouts, week 3
    put(m.popfx(), L('c5', 1) + 0.3, 0.3)
    put(m.popfx(), L('c5', 1) + 1.3, 0.3)
    put(m.ding(1319, 1.2), L('c5', 2) + 2.2, 0.3)
    put(m.popfx(), L('c5', 3) + 0.6, 0.35)
    put(m.clunk(), L('c5', 4) + 0.4, 0.35)
    put(m.popfx(), L('c5', 5) + 0.3, 0.3)
    for k in range(3):
        put(m.popfx(), L('c5', 6) + 0.4 + k * 0.7, 0.28)
    put(m.ding(1568, 1.4), L('c5', 7) + 0.8, 0.3)
    put(m.buzz(0.45), L('c5', 8) + 0.6, 0.15)

    # c6: the offer, ONE PUFF, guilt, back to zero, NO., the bump, Jordan's question, YOUR TRIGGER, back on track
    put(m.whoosh(0.5), B('c6') + 1.8, 0.15)
    put(m.clunk(), L('c6', 1) + 0.8, 0.35)
    put(m.whoosh(1.0), L('c6', 3) + 1.0, 0.18)
    put(m.boom(1.0), L('c6', 4), 0.4)
    put(m.popfx(), L('c6', 5) + 0.4, 0.3)
    put(m.popfx(), L('c6', 6) + 0.1, 0.3)
    put(m.ding(1760, 0.8), L('c6', 7) + 0.2, 0.3)
    put(m.ding(1760, 0.8), L('c6', 7) + 1.0, 0.3)
    put(m.clunk(), L('c6', 8) + 2.0, 0.35)
    for k in range(4):
        put(m.popfx(), L('c6', 9) + 0.3 + k * 0.3, 0.25)

    # c7: backing off, coffee break, the 28 days turn green, mood?, the three arrows, 9 IN 10, the change you can't feel
    put(m.popfx(), L('c7', 1) + 0.6, 0.3)
    put(m.ding(1568, 1.4), L('c7', 3) + 0.1, 0.35)
    put(m.whoosh(0.6), L('c7', 4) + 0.2, 0.2)
    for k in range(3):
        put(m.popfx(), L('c7', 5) + 2.4 + k * 0.6, 0.3)
    put(m.ding(1319, 1.4), L('c7', 7) + 1.0, 0.3)
    for k in range(5):
        put(m.popfx(), L('c7', 7) + 1.4 + k * 0.32, 0.22)
    put(m.popfx(), L('c7', 8), 0.3)
    put(m.popfx(), L('c7', 8) + 0.7, 0.3)
    put(m.whoosh(1.0), L('c7', 9) + 0.3, 0.2)

    # c8: the brain lights, GUESS., 6 TO 12 WEEKS, adapted back, the morning, not the vape, the throw, the texts
    put(m.ding(1319, 1.6), B('c8') + 2.2, 0.3)
    put(m.beep(523, 0.25), L('c8', 3) + 0.05, 0.35)
    put(m.boom(1.0), L('c8', 4), 0.45)
    put(m.ding(1568, 1.6), L('c8', 5) + 1.6, 0.35)
    put(m.ding(1760, 1.8), L('c8', 6) + 0.3, 0.25)
    put(m.popfx(), L('c8', 7) + 0.4, 0.35)
    put(m.whoosh(0.7), L('c8', 8) + 1.5, 0.25)
    put(m.clunk(), L('c8', 8) + 2.6, 0.4)
    put(m.ding(1568, 1.2), L('c8', 8) + 2.9, 0.35)
    put(m.ding(1760, 0.8), L('c8', 9) + 0.4, 0.3)
    put(m.ding(1760, 0.8), L('c8', 9) + 1.9, 0.3)

    # close
    for k in range(3):
        put(m.popfx(), L('close', 0) + 0.2 + k * 1.0, 0.35)
    put(m.popfx(), L('close', 1) + 3.0, 0.35)
    put(m.popfx(), L('close', 2) + 0.9, 0.45)
    put(m.popfx(), L('close', 3) + 1.2, 0.45)
