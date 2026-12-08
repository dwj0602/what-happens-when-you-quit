"""Video 1 - What Happens When You Quit Smoking (Day by Day).

Facts on screen follow the script and meta.json sources (CDC, WHO, NCI, NHS, Cochrane, 2017 taste study, CTFK prices).
Nothing graphic: stylised organs, damage as gray tint fading, risk as arrows and bars.
"""
from engine import *
from scenekit import *
from quitkit import *

TAGS = ['20 MIN', '24 HRS', 'DAY 3', 'WEEK 2', 'MONTH 1', 'MONTH 12', 'YEAR 1', 'YEAR 10']


def ap(t, t0, d=0.35):
    """appear 0..1 from t0."""
    return eout(clamp((t - t0) / d))


def title(c, s, x, y, size=72, color=INK, a=1.0, f='anton'):
    text(c, s, x, y, size, f, color, a, shadow=0.45)


def arrow_down(c, x, y, h, a=1.0, color=None, w=70):
    color = color or ACC
    c.drawLine(x, y, x, y + h - w * 0.6, P(color, a, stroke=w * 0.38, cap='butt'))
    p = skia.Path()
    p.moveTo(x - w * 0.7, y + h - w * 0.9)
    p.lineTo(x + w * 0.7, y + h - w * 0.9)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, P(color, a))


def room(c, t, warm=0.0):
    """simple kitchen at night: wall, window, counter."""
    vgrad(c, [mix('#0c2328', '#2a2018', warm), mix('#081719', '#1a140f', warm)], y1=H)
    rrect(c, 1280, 150, 1700, 480, 14, P('#0a1426'))
    c.save()
    c.clipRect(skia.Rect(1290, 160, 1690, 470))
    vgrad(c, ['#06101f', '#14254a'], x0=1290, y0=160, x1=1690, y1=470)
    for i in range(18):
        c.drawCircle(1300 + (i * 97) % 380, 175 + (i * 53) % 150, 1.6, P('#ffffff', 0.5 + 0.4 * math.sin(t * 2 + i)))
    c.restore()
    c.drawLine(1490, 150, 1490, 480, P('#1d2c33', stroke=10))
    c.drawLine(1280, 315, 1700, 315, P('#1d2c33', stroke=10))
    rrect(c, 1280, 150, 1700, 480, 14, P('#2c4048', stroke=8))
    c.drawRect(skia.Rect(0, 820, W, H), P('#06100f'))
    rrect(c, 1100, 620, 1860, 660, 8, P('#3a4a50'))
    c.drawRect(skia.Rect(1120, 660, 1840, 830), P('#13232a'))
    for x in (1300, 1500, 1700):
        c.drawLine(x, 670, x, 820, P('#0a1519', stroke=4))
    clock(c, 700, 260, 80, t, 0.25)


def car_icon(c, x, y, s=1.0, a=1.0, color='#8fa3ad'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-120, 20)
    p.lineTo(-120, -20)
    p.lineTo(-70, -30)
    p.lineTo(-40, -70)
    p.lineTo(50, -70)
    p.lineTo(85, -30)
    p.lineTo(120, -22)
    p.lineTo(120, 20)
    p.close()
    c.drawPath(p, P(color, a))
    c.drawPath(skia.Path.Polygon([(-30, -60), (0, -60), (0, -32), (-55, -32)], True), P('#0b1c1f', a))
    c.drawPath(skia.Path.Polygon([(12, -60), (44, -60), (70, -32), (12, -32)], True), P('#0b1c1f', a))
    for wx in (-70, 70):
        c.drawCircle(wx, 22, 26, P('#0b1c1f', a))
        c.drawCircle(wx, 22, 11, P(color, a))
    c.restore()


def plate_icon(c, x, y, s=1.0, a=1.0):
    c.drawOval(skia.Rect(x - 110 * s, y - 34 * s, x + 110 * s, y + 34 * s), P('#dfe8ea', a))
    c.drawOval(skia.Rect(x - 70 * s, y - 20 * s, x + 70 * s, y + 20 * s), P('#b9c6c9', a))
    c.drawLine(x + 120 * s, y - 60 * s, x + 150 * s, y + 30 * s, P('#dfe8ea', a, stroke=8 * s))
    c.drawLine(x - 120 * s, y - 60 * s, x - 150 * s, y + 30 * s, P('#dfe8ea', a, stroke=8 * s))


def bus(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -230, 260, 0, 24, P('#d9a441', a))
    for i in range(5):
        rrect(c, -230 + i * 92, -200, -160 + i * 92, -120, 8, P('#13232a', a))
    c.drawRect(skia.Rect(-260, -60, 260, -44), P('#a77b17', a))
    for wx in (-160, 160):
        c.drawCircle(wx, 4, 36, P('#0b1012', a))
        c.drawCircle(wx, 4, 14, P('#8fa3ad', a))
    c.restore()


def withdrawal_curve(c, x0, y0, x1, y1, k=1.0, cur=None, a=1.0):
    """schematic withdrawal intensity over 30 days: rises, peaks around day 3, fades over the month (NCI, NHS)."""
    def f(d):
        if d < 3:
            return eout(d / 3.0)
        return math.exp(-(d - 3) / 9.0)
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.35 * a, stroke=3))
    for d in (1, 3, 7, 14, 21, 30):
        x = lerp(x0, x1, d / 30.0)
        c.drawLine(x, y1, x, y1 + 12, P('#ffffff', 0.35 * a, stroke=3))
        text(c, 'DAY %d' % d, x, y1 + 52, 26, 'black', DIM, a)
    p = skia.Path()
    dmax = 30 * clamp(k)
    d = 0.0
    p.moveTo(x0, y1)
    while d <= dmax:
        p.lineTo(lerp(x0, x1, d / 30.0), y1 - f(d) * (y1 - y0))
        d += 0.1
    c.drawPath(p, P(WARN, 0.3 * a, stroke=14, blur=8))
    c.drawPath(p, P(WARN, a, stroke=6))
    text(c, 'WITHDRAWAL', x0, y0 - 30, 34, 'black', WARN, a, align='left')
    if cur is not None:
        x = lerp(x0, x1, cur / 30.0)
        yv = y1 - f(cur) * (y1 - y0)
        c.drawLine(x, y0 - 10, x, y1, P(INK, 0.5 * a, stroke=2))
        glow_dot(c, x, yv, 8, WARN if cur < 10 else ACC, a, flare=False)


def tongue(c, cx, cy, s, tip=0.0, back_=0.0, a=1.0):
    """stylised tongue seen from above, tip towards the viewer (down); tip and back zones turn ACC as taste recovers."""
    c.save()
    c.translate(cx, cy)
    c.scale(s / 400.0, s / 400.0)
    p = skia.Path()
    p.moveTo(-170, -230)
    p.cubicTo(-235, -40, -205, 170, -90, 240)
    p.cubicTo(-40, 275, 40, 275, 90, 240)
    p.cubicTo(205, 170, 235, -40, 170, -230)
    p.quadTo(0, -285, -170, -230)
    p.close()
    c.drawPath(p, P('#000000', 0.35 * a, blur=18))
    c.drawPath(p, P(shader=rad(-40, -40, 380, [('#f7b2bb', a), ('#e07f8d', a), ('#c45f6f', a)], [0, 0.6, 1])))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    c.drawOval(skia.Rect(-160, 110, 160, 330), P(mix(SMOKE, ACC, tip), 0.7 * a))
    c.drawOval(skia.Rect(-230, -330, 230, -90), P(mix(SMOKE, ACC, back_), 0.55 * a))
    rnd = random.Random(12)
    for _ in range(140):
        x, y = rnd.uniform(-200, 200), rnd.uniform(-260, 260)
        c.drawCircle(x, y, rnd.uniform(2.5, 5), P('#ffd6dc', 0.35 * a))
    c.restore()
    q = skia.Path()
    q.moveTo(0, -240)
    q.quadTo(6, -40, 0, 150)
    c.drawPath(q, P('#a84c5c', 0.6 * a, stroke=9))
    c.drawPath(p, P('#ffd3da', 0.7 * a, stroke=5))
    c.restore()


def option_card(c, x, y, w, h, head, sub, k, color=None, a=1.0, icon=None, t=0.0):
    if k <= 0:
        return
    color = color or ACC
    c.save()
    c.translate(x, y)
    sc = lerp(0.85, 1.0, k)
    c.scale(sc, sc)
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 26, P('#06171a', 0.92 * a * k))
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, 26, P(color, a * k, stroke=4))
    if icon:
        icon(c, 0, -h * 0.12, t, a * k)
    size = 52
    while tw(head, size, 'anton') > w - 50 and size > 30:
        size -= 2
    text(c, head, 0, h / 2 - 92, size, 'anton', INK, a * k)
    text(c, sub, 0, h / 2 - 40, 28, 'black', DIM, a * k)
    c.restore()


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # 20 minutes after your last cigarette / not in a year, today
        bg(c, t, k=0.5 * (1 - ss(1.5, 4.0, t)))
        snap = ss(0.5, 1.1, t)
        cig(c, 960, 430, 620, -6, snap=snap, lit=1 - snap, t=t, a=1 - ss(2.6, 3.2, t))
        if t > 2.2:
            m = int(lerp(0, 20, eio(clamp((t - 2.4) / 1.8))))
            counter(c, '%d MIN' % m, 960, 560, 230, ACC, ap(t, 2.2))
            text(c, 'SINCE YOUR LAST CIGARETTE', 960, 680, 44, 'black', DIM, ap(t, 2.5))
        if t > C.L(1):
            s1 = t - C.L(1)
            stamp(c, 'TODAY', 960, 840 - 20, s1 - 0.6, 90, ACC, -6)
            text(c, 'NOT IN A YEAR', 960, 210, 54, 'black', INK, ap(t, C.L(1)) * (1 - ss(C.E(1) + 0.2, C.E(1) + 0.5, t)))
        vignette(c, 0.5)

    def B(c, t, st):     # first hour to 15 years / one day harder / one number
        bg(c, t)
        marks = ['1 HR', '1 DAY', 'DAY 3', 'WEEK 2', 'MONTH 1', 'YEAR 1', 'YEAR 10', 'YEAR 15']
        cur = lerp(0, 7, eio(clamp(st / 2.6)))
        timeline(c, 220, 1700, 430, marks, cur, ap(st, 0))
        if t > C.L(3) - 0.1:
            s3 = t - C.L(3)
            x = 220 + 2 * (1480 / 7)
            r = 30 + 4 * math.sin(s3 * 6)
            c.drawCircle(x, 430, r, P(WARN, 0.9 * ap(s3, 0), stroke=6))
            callout(c, x, 400, x + 40, 250, 'THE HARDEST ONE', ap(s3, 0.2), WARN)
        if t > C.L(4) - 0.1:
            s4 = t - C.L(4)
            x = 1700
            c.drawCircle(x, 430, 34, P(ACC, 0.35 * ap(s4, 0), blur=14))
            text(c, '?', x, 690, 200, 'anton', ACC, ap(s4, 0.1), shadow=0.5)
            text(c, 'ONE NUMBER', x - 40, 760, 34, 'black', INK, ap(s4, 0.4), align='right')
        vignette(c, 0.5)

    def Cc(c, t, st):    # title
        bg(c, t, glow=(960, 420))
        body(c, 960, 860, 700, t, health=lerp(0.2, 0.9, ss(0, 2.5, st)), focus=None, a=0.55 * ap(st, 0, 0.6))
        k = ap(st, 0.1, 0.5)
        rrect(c, 360, 280, 1560, 650, 30, P('#04100f', 0.6 * k))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 375, 74, INK, k)
        sc_ = lerp(1.25, 1.0, eout(clamp((st - 0.35) / 0.35)))
        c.save()
        c.translate(960, 590)
        c.scale(sc_, sc_)
        title(c, 'SMOKING', 0, 0, 170, ACC, ap(st, 0.35, 0.3))
        c.restore()
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(2), B), (C.cut(5), Cc)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: 20 MINUTES =======================
def scene_c1(C):
    def A(c, t, st):     # heart slows, heart rate drops, blood pressure
        bg(c, t)
        bpm = lerp(96, 70, ss(C.L(1), C.E(1) + 1.0, t))
        heart(c, 420, 470, 300, t, bpm)
        ecg(c, 700, 470, 1820, t, bpm, ACC if t > C.L(1) + 1 else WARN, 1, 110)
        k1 = ap(t, C.L(1) + 0.3)
        text(c, 'HEART RATE', 1260, 650, 46, 'black', INK, k1)
        arrow_down(c, 1500, 600, 90 * k1 + 1, k1, ACC, 50)
        if t > C.L(2) - 0.1:
            k2 = ap(t, C.L(2))
            v = lerp(0.82, 0.62, ss(C.L(2) + 0.3, C.E(2), t))
            meter(c, 760, 790, 1000, v, 'BLOOD PRESSURE', 'COMING DOWN', ACC, k2)
        vignette(c, 0.5)

    def B(c, t, st):     # no fireworks / kitchen, restless / check the time
        room(c, t)
        person(c, 860, 830, 380, pose=pose_breathe(t), flip=(int(st / 2.2) % 2 == 1))
        if t < C.L(4):
            k = ap(st, 0.2)
            text(c, 'NO FIREWORKS.', 560, 520, 70, 'anton', DIM, k)
            text(c, 'NO REWARD.', 560, 610, 70, 'anton', DIM, ap(st, 0.9))
        if t > C.L(5) - 0.1:
            s5 = t - C.L(5)
            k = ap(s5, 0)
            rrect(c, 520, 160, 880, 440, 30, P('#04100f', 0.75 * k))
            clock(c, 700, 300, 110, t * 6, 0.25, k)
            pill(c, 'ONLY 20 MIN?', 700, 510, 40, bg='#0b1c1f', a=ap(s5, 0.5), accent=WARN)

    def Cc(c, t, st):    # repair has begun
        bg(c, t)
        body(c, 960, 900, 800, t, health=lerp(0.15, 0.3, ss(0, 4, st)), focus='heart')
        for i, (dx, dy) in enumerate(((-120, -560), (150, -500), (-60, -360), (110, -300), (0, -680))):
            sparkle(c, 960 + dx, 900 + dy, 22, t + i, ap(st, 0.3 + 0.25 * i))
        pill(c, 'REPAIR STARTED', 960, 160, 44, bg='#04100f', a=ap(st, 0.4), accent=ACC)

    def D(c, t, st):     # an hour or two later: the first craving
        bg(c, t, k=ss(C.L(8) - 0.5, C.L(8) + 0.5, t) * 0.6)
        h = lerp(0.33, 2.0, eio(clamp(st / 2.4)))
        clock(c, 420, 440, 170, h * 12, 1 / 12.0)
        text(c, '1-2 HOURS LATER', 420, 700, 46, 'black', INK, ap(st, 0.2))
        k = clamp((t - C.L(8) + 0.4) / 1.6)
        craving(c, 760, 300, 1800, 760, t, k=k * 0.22, waves=7)
        if t > C.L(8) - 0.2:
            title(c, 'THE FIRST CRAVING', 1280, 230, 78, WARN, ap(t, C.L(8)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(3), B), (C.cut(6), Cc), (C.cut(7), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: 24 HOURS =======================
def scene_c2(C):
    def A(c, t, st):     # nicotine hits zero
        bg(c, t)
        k = ss(0.3, C.E(0), t)
        v = lerp(1.0, 0.0, k)
        text(c, 'NICOTINE IN YOUR BLOOD', 960, 390, 54, 'black', INK, ap(st, 0))
        meter(c, 360, 450, 1200, v, '', '', WARN if v > 0.05 else ACC, ap(st, 0), h=80)
        counter(c, 'HOUR %d' % round(24 * k), 960, 760, 180, ACC if v < 0.01 else INK, ap(st, 0.1))
        if v < 0.01:
            stamp(c, 'ZERO', 1500, 700, t - C.E(0), 100, ACC, -8)
        vignette(c, 0.5)

    def B(c, t, st):     # brain notices / cravings in waves, hands
        bg(c, t, k=0.3)
        brain(c, 560, 470, 560, t, glow=0.2, sparks=0.0)
        for i in range(5):
            ph = (t * 0.8 + i * 0.2) % 1.0
            c.drawCircle(560, 430, 120 + ph * 260, P(WARN, 0.5 * (1 - ph), stroke=4))
        pill(c, 'WHERE IS IT?', 560, 200, 44, bg='#04100f', a=ap(st, 0.6), accent=WARN)
        if t > C.L(2) - 0.1:
            s2 = t - C.L(2)
            craving(c, 1000, 320, 1820, 700, t, k=clamp(s2 / 2.0), waves=5, decay=0.95)
            text(c, 'CRAVINGS COME IN WAVES', 1410, 790, 40, 'black', INK, ap(s2, 0.3))
        vignette(c, 0.5)

    def Cc(c, t, st):    # carbon monoxide in the blood
        bg(c, t)
        co = 0.7 if t < C.L(6) else lerp(0.7, 0.0, ss(C.L(6), C.E(6), t))
        cells(c, 0, 420, W, 700, t, co=co, n=34, speed=110)
        k = ap(st, 0.2)
        rrect(c, 120, 170, 700, 330, 22, P('#04100f', 0.8 * k))
        c.drawCircle(180, 225, 18, P(SMOKE, k))
        text(c, 'CARBON MONOXIDE', 220, 238, 38, 'black', INK, k, align='left')
        c.drawCircle(180, 290, 18, P(ACC, k))
        text(c, 'OXYGEN', 220, 303, 38, 'black', INK, k, align='left')
        if C.L(4) - 0.1 < t < C.L(6):
            pill(c, 'THE GAS IN CAR EXHAUST', 1300, 250, 40, bg='#04100f', a=ap(t, C.L(4)) * (1 - ss(C.L(5), C.L(5) + 0.3, t)), accent=SMOKE)
        if C.L(5) - 0.1 < t < C.L(6):
            pill(c, 'TAKES OXYGEN\'S SEAT', 1300, 250, 40, bg='#04100f', a=ap(t, C.L(5)), accent=SMOKE)
        if t > C.L(6) - 0.1:
            k6 = ap(t, C.L(6))
            pill(c, 'A FEW DAYS: BACK TO NORMAL', 1260, 820, 42, bg='#04100f', a=k6, accent=ACC)
            check(c, 1720, 250, 110, ap(t, C.L(6) + 1.0, 0.6))

    def D(c, t, st):     # more room for oxygen / the next 48 hours
        bg(c, t)
        if t < C.L(8):
            body(c, 960, 900, 800, t, health=0.35, focus='blood')
            pill(c, 'MORE OXYGEN', 960, 150, 44, bg='#04100f', a=ap(st, 0.3), accent=ACC)
        else:
            s8 = t - C.L(8)
            for i, tag in enumerate(['DAY 1', 'DAY 2', 'DAY 3']):
                k = back(clamp((s8 - i * 0.5) / 0.4))
                day_card(c, tag, 520 + i * 440, 470, 0.8, k, a=1.0)
            if s8 > 1.2:
                c.drawCircle(1400, 470, 230, P(WARN, 0.8 * ap(s8, 1.2), stroke=8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(7), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 3 =======================
def scene_c3(C):
    def A(c, t, st):     # day 3, hardest / withdrawal peaks
        bg(c, t, k=0.35)
        if t < C.L(1):
            day_card(c, 'DAY 3', 960, 470, 1.15, back(clamp(st / 0.45)), sub='THE HARDEST DAY')
            c.drawCircle(960, 470, 330 + 10 * math.sin(t * 5), P(WARN, 0.5 * ap(st, 0.4), stroke=6))
        else:
            s1 = t - C.L(1)
            withdrawal_curve(c, 260, 380, 1660, 780, k=clamp(s1 / 2.6), cur=lerp(0, 3, clamp((s1 - 0.6) / 1.6)), a=ap(s1, 0))
            if s1 > 1.6:
                callout(c, 260 + 1400 * 3 / 30, 390, 640, 300, 'PEAK: FIRST 3 DAYS', ap(s1, 1.6), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # irritable, can't focus, sleep / everything reminds you
        bg(c, t, k=0.4)
        if t < C.L(3):
            person(c, 960, 860, 400, pose=POSE_HEAD_DOWN)
            for i, (lab, x, y) in enumerate((('IRRITABLE', 560, 330), ("CAN'T FOCUS", 1380, 400), ('BAD SLEEP', 600, 650))):
                pill(c, lab, x, y, 44, bg='#04100f', a=ap(t, C.L(2) + i * 0.7), accent=WARN)
        else:
            s3 = t - C.L(3)
            k1, k2, k3 = ap(s3, 0.3), ap(s3, 1.0), ap(s3, 1.8)
            cup(c, 480, 640, 1.1, t, 1.0, k1)
            car_icon(c, 960, 590, 1.4, k2)
            plate_icon(c, 1440, 590, 1.3, k3)
            text(c, 'YOUR COFFEE', 480, 760, 40, 'black', INK, k1)
            text(c, 'YOUR CAR', 960, 760, 40, 'black', INK, k2)
            text(c, 'AFTER MEALS', 1440, 760, 40, 'black', INK, k3)
            title(c, 'TRIGGERS', 960, 280, 80, WARN, ap(s3, 0))
        vignette(c, 0.5)

    def Cc(c, t, st):    # a big craving hits / what do you do?
        bg(c, t, k=0.7)
        k = clamp(st / 1.2)
        craving(c, 200, 260, 1720, 760, t, k=k * 0.2, waves=6)
        if t > C.L(5) - 0.15:
            s5 = t - C.L(5)
            sc_ = lerp(1.3, 1.0, ap(s5, 0, 0.3))
            c.save()
            c.translate(960, 520)
            c.scale(sc_, sc_)
            rrect(c, -520, -130, 520, 110, 30, P('#04100f', 0.85 * ap(s5, 0)))
            title(c, 'WHAT DO YOU DO?', 0, 30, 120, INK, ap(s5, 0))
            c.restore()
        else:
            title(c, 'A BIG CRAVING', 960, 200, 90, WARN, ap(st, 0.2))
        vignette(c, 0.55)

    def breath_icon(c, x, y, t, a):
        r = 60 + 30 * (0.5 + 0.5 * math.sin(t * 1.6))
        c.drawCircle(x, y, r, P(ACC, 0.25 * a))
        c.drawCircle(x, y, r, P(ACC, a, stroke=5))

    def walk_icon(c, x, y, t, a):
        person(c, x, y + 120, 200, pose=pose_walk(t), alpha=a)

    def wave_icon(c, x, y, t, a):
        craving(c, x - 130, y - 70, x + 130, y + 60, t, 1.0, a, waves=4, decay=0.45)

    def D(c, t, st):     # 10 breaths / water walk text / the moment will pass
        bg(c, t)
        option_card(c, 400, 480, 460, 560, '10 SLOW BREATHS', 'NOSE IN, MOUTH OUT', ap(t, C.L(6), 0.4), icon=breath_icon, t=t)
        option_card(c, 960, 480, 460, 560, 'WATER. WALK. TEXT.', 'GET MOVING', ap(t, C.L(7), 0.4), icon=walk_icon, t=t)
        option_card(c, 1520, 480, 460, 560, 'IT WILL PASS', 'THE MOMENT ENDS', ap(t, C.L(8), 0.4), icon=wave_icon, t=t)
        vignette(c, 0.45)

    def E(c, t, st):     # every day gets a little easier
        bg(c, t)
        craving(c, 200, 300, 1720, 760, t, k=clamp(st / 2.5), waves=9, decay=0.7)
        for i, d in enumerate(('DAY 3', 'DAY 5', 'DAY 7', 'DAY 10')):
            x = lerp(200, 1720, (i * 2 + 0.5) / 9)
            text(c, d, x, 820, 30, 'black', DIM, ap(st, 0.3 + i * 0.5))
        title(c, 'A LITTLE EASIER EVERY DAY', 960, 210, 70, ACC, ap(st, 0.6))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(9), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: WEEK 2 =======================
def scene_c4(C):
    def A(c, t, st):     # food tastes different / study: tongue tip ~2 weeks / other parts longer
        bg(c, t)
        tip = ss(C.L(1) + 0.6, C.L(1) + 2.6, t)
        back_ = ss(C.L(2) + 0.8, C.L(2) + 3.5, t) * 0.8
        tongue(c, 760, 500, 560, tip, back_)
        if t < C.L(1):
            plate_icon(c, 1400, 520, 1.6, ap(st, 0.3))
            text(c, 'TASTE IS COMING BACK', 1400, 720, 44, 'black', ACC, ap(st, 0.6))
        else:
            callout(c, 760, 720, 1150, 760, 'TIP: ABOUT 2 WEEKS', ap(t, C.L(1) + 1.2), ACC)
            if t > C.L(2) - 0.1:
                callout(c, 760, 330, 1150, 420, 'BACK: UP TO MONTHS', ap(t, C.L(2) + 0.6), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # blood flowing better / lung function up between week 2 and month 3
        bg(c, t)
        body(c, 520, 900, 780, t, health=lerp(0.35, 0.5, clamp(st / 6)), focus='blood' if t < C.L(4) else 'lungs')
        k = ap(t, C.L(4))
        if t > C.L(4) - 0.1:
            text(c, 'LUNG FUNCTION', 1300, 330, 54, 'black', INK, k)
            v = lerp(0.45, 0.7, ss(C.L(4) + 0.5, C.E(4), t))
            meter(c, 900, 420, 820, v, '', '', ACC, k, h=70)
            text(c, 'WEEK 2', 900, 560, 34, 'black', DIM, k, align='left')
            text(c, 'MONTH 3', 1720, 560, 34, 'black', DIM, k, align='right')
        else:
            pill(c, 'BETTER CIRCULATION', 1300, 400, 46, bg='#04100f', a=ap(st, 0.3), accent=ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # stairs
        bg(c, t)
        for i in range(8):
            x0 = 300 + i * 160
            y0 = 860 - i * 70
            c.drawRect(skia.Rect(x0, y0, x0 + 160, 900), P('#163038'))
            c.drawLine(x0, y0, x0 + 160, y0, P('#2f5560', stroke=4))
        u = clamp(st / 3.6)
        x = 330 + u * 1120
        y = 860 - u * 490
        person(c, x, y, 300, pose=pose_walk(t, 1.2))
        pill(c, 'A LITTLE EASIER', 1460, 220, 44, bg='#04100f', a=ap(st, 0.8), accent=ACC)

    def D(c, t, st):     # cravings farther apart / a surprise
        bg(c, t)
        if t < C.L(7):
            craving(c, 200, 330, 1720, 760, t, k=clamp(st / 2.0), waves=3, decay=0.8)
            title(c, 'FARTHER APART', 960, 230, 80, INK, ap(st, 0.3))
        else:
            s7 = t - C.L(7)
            title(c, 'A SURPRISE', 960, 470, 150, ACC, ap(s7, 0))
            text(c, 'MOST PEOPLE DON\'T EXPECT', 960, 580, 46, 'black', DIM, ap(s7, 0.4))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(3), B), (C.cut(5), Cc), (C.cut(6), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: MONTH 1 =======================
def scene_c5(C):
    def A(c, t, st):     # withdrawal fading / 3-4 weeks on average
        bg(c, t)
        cur = lerp(3, 30, eio(clamp(st / 3.0)))
        withdrawal_curve(c, 260, 360, 1660, 760, k=1.0, cur=cur, a=1.0)
        if t > C.L(1) - 0.1:
            x0 = 260 + 1400 * 21 / 30
            x1 = 260 + 1400 * 28 / 30
            k = ap(t, C.L(1) + 0.4)
            rrect(c, x0, 340, x1, 760, 14, P(ACC, 0.15 * k))
            text(c, 'AVERAGE: 3-4 WEEKS', (x0 + x1) / 2 - 140, 300, 38, 'black', ACC, k)
        vignette(c, 0.5)

    def B(c, t, st):     # the surprise: smoke to feel calm, expect more stress
        bg(c, t, k=0.3)
        title(c, 'THE SURPRISE', 960, 200, 80, ACC, ap(st, 0))
        if t > C.L(3) - 0.1:
            k = ap(t, C.L(3))
            person(c, 560, 820, 360, pose=pose_breathe(t), alpha=k)
            pill(c, '"IT CALMS ME DOWN"', 560, 380, 42, bg='#04100f', a=k, accent=SMOKE)
        if t > C.L(4) - 0.1:
            k = ap(t, C.L(4))
            text(c, 'EXPECTED AFTER QUITTING:', 1350, 470, 40, 'black', DIM, k)
            title(c, 'MORE STRESS', 1350, 590, 110, WARN, ap(t, C.L(4) + 0.4))
        vignette(c, 0.5)

    def Cc(c, t, st):    # a big review found the opposite: less anxiety, depression, stress
        bg(c, t)
        if t < C.L(6):
            people(c, 960, 520, 16, 5, 80, k=clamp(st / 2.0), color=ACC, s=2.6)
            pill(c, 'A REVIEW OF MANY STUDIES', 960, 190, 44, bg='#04100f', a=ap(st, 0.2), accent=ACC)
            title(c, 'THOUSANDS OF PEOPLE', 960, 860, 60, INK, ap(st, 0.8))
        else:
            s6 = t - C.L(6)
            brain(c, 450, 480, 480, t, glow=0.9, sparks=0.5)
            for i, lab in enumerate(('ANXIETY', 'DEPRESSION', 'STRESS')):
                k = ap(s6, 0.4 + i * 0.6)
                y = 330 + i * 170
                text(c, lab, 900, y + 20, 58, 'anton', INK, k, align='left')
                arrow_down(c, 1520, y - 40, 110 * k + 1, k, ACC, 56)
            text(c, 'PEOPLE WHO QUIT vs. KEPT SMOKING', 1180, 840, 32, 'black', DIM, ap(s6, 0.3))
        vignette(c, 0.5)

    def D(c, t, st):     # not more. less.
        bg(c, t)
        k1 = ap(st, 0.0)
        text(c, 'NOT MORE.', 960, 430, 130, 'anton', DIM, k1)
        sc_ = lerp(1.4, 1.0, ap(st, 0.7, 0.3))
        c.save()
        c.translate(960, 640)
        c.scale(sc_, sc_)
        title(c, 'LESS.', 0, 0, 230, ACC, ap(st, 0.7, 0.25))
        c.restore()
        vignette(c, 0.5)

    def E(c, t, st):     # $300 a month / halfway, biggest change still ahead
        bg(c, t)
        if t < C.L(9):
            coins(c, 760, 760, 30, k=clamp(st / 2.5), s=1.2)
            v = int(300 * clamp(st / 2.5))
            counter(c, '$%d' % v, 1360, 560, 200, '#f2c94c', ap(st, 0.2), label='A MONTH, AT A PACK A DAY')
        else:
            s9 = t - C.L(9)
            timeline(c, 220, 1700, 470, TAGS, lerp(4, 4, 1), ap(s9, 0))
            c.drawCircle(1700, 470, 32 + 4 * math.sin(t * 5), P(ACC, 0.8 * ap(s9, 0.6), stroke=5))
            pill(c, 'THE BIGGEST CHANGE: STILL AHEAD', 1250, 300, 42, bg='#04100f', a=ap(s9, 0.8), accent=ACC)
            title(c, 'HALFWAY', 960, 720, 110, INK, ap(s9, 0.2))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(5), Cc), (C.cut(7), D), (C.cut(8), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: MONTHS 1-12 =======================
def scene_c6(C):
    def A(c, t, st):     # cough fades / coughing and shortness of breath decrease / breathing easier
        bg(c, t)
        h = lerp(0.35, 0.65, ss(0, C.E(2), t))
        lungs(c, 620, 500, 560, t, health=h)
        m = int(lerp(1, 12, ss(C.L(1), C.E(1) + 0.5, t)))
        counter(c, 'MONTH %d' % m, 1400, 420, 120, INK, ap(st, 0.2))
        for i, lab in enumerate(('COUGHING', 'SHORTNESS OF BREATH')):
            k = ap(t, C.L(1) + 0.5 + i * 0.6)
            text(c, lab, 1100, 570 + i * 120, 52, 'anton', INK, k, align='left')
            arrow_down(c, 1100 + tw(lab, 52, 'anton') + 60, 520 + i * 120, 80 * k + 1, k, ACC, 44)
        if t > C.L(2) - 0.1:
            pill(c, 'BREATHING TAKES LESS EFFORT', 1400, 850, 40, bg='#04100f', a=ap(t, C.L(2)), accent=ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # laugh / run for the bus
        bg(c, t)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        if t < C.L(4):
            person(c, 900, 840, 400, pose=POSE_ARMS_UP if int(st * 2.5) % 2 else pose_breathe(t))
            text(c, 'HA', 1120, 400, 90, 'anton', ACC, ap(st, 0.4))
            text(c, 'HA', 1240, 330, 70, 'anton', ACC, ap(st, 0.7))
        else:
            s4 = t - C.L(4)
            bus(c, 1560, 840, 1.0)
            u = clamp(s4 / 2.6)
            person(c, lerp(200, 1200, u), 840, 330, pose=pose_run(t) if u < 1 else pose_breathe(t))
            if u >= 1:
                pill(c, 'STILL TALKING', 1200, 350, 40, bg='#04100f', a=ap(s4, 2.8), accent=ACC)
        vignette(c, 0.45)

    def Cc(c, t, st):    # haven't thought about smoking / clothes car hair
        bg(c, t)
        if t < C.L(6):
            room(c, t)
            person(c, 900, 830, 380, pose=pose_breathe(t))
            clock(c, 700, 260, 80, 9.0 + st * 0.3, 1.0)
            pill(c, 'A WHOLE MORNING', 700, 420, 42, bg='#04100f', a=ap(st, 0.5), accent=ACC)
        else:
            s6 = t - C.L(6)
            for i, lab in enumerate(('CLOTHES', 'CAR', 'HAIR')):
                x = 480 + i * 480
                k = ap(s6, 0.3 + i * 0.7)
                c.drawCircle(x, 470, 150, P('#0b1c1f', k))
                c.drawCircle(x, 470, 150, P(ACC, k, stroke=5))
                for j in range(3):
                    ph = (t * 0.6 + j / 3) % 1.0
                    c.drawCircle(x - 40 + j * 40, 420 - ph * 120, 18 + ph * 20, P(SMOKE, 0.5 * (1 - ph) * (1 - k)))
                check(c, x, 470, 120, k)
                text(c, lab, x, 700, 54, 'anton', INK, k)
            title(c, 'NO SMOKE SMELL', 960, 230, 80, ACC, ap(s6, 0))
        vignette(c, 0.45)

    def D(c, t, st):     # heart news at year one
        bg(c, t)
        heart(c, 960, 470, 380, t, 68)
        day_card(c, 'YEAR 1', 1520, 470, 0.7, back(clamp((st - 0.4) / 0.4)))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(3), B), (C.cut(5), Cc), (C.cut(7), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: YEAR 1 =======================
def scene_c7(C):
    def A(c, t, st):     # heart attack risk drops sharply / not a little / no more CO
        bg(c, t)
        heart(c, 520, 480, 380, t, 66)
        k = ap(st, 0.3)
        text(c, 'HEART ATTACK RISK', 1300, 360, 64, 'anton', INK, k)
        arrow_down(c, 1300, 400, 300 * ap(st, 0.8, 0.6) + 1, ap(st, 0.8), ACC, 110)
        if t > C.L(1) - 0.1:
            stamp(c, 'SHARPLY', 1300, 820, t - C.L(1) - 0.5, 90, ACC, -6)
        if t > C.L(2) - 0.1:
            pill(c, 'NO CARBON MONOXIDE', 520, 190, 38, bg='#04100f', a=ap(t, C.L(2)), accent=ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # anniversary like a birthday
        bg(c, t)
        day_card(c, 'YEAR 1', 960, 450, 1.1, back(clamp(st / 0.45)), sub='SMOKE-FREE')
        rnd = random.Random(3)
        for i in range(40):
            x0 = rnd.uniform(200, 1720)
            y = (rnd.uniform(-300, 900) + st * rnd.uniform(120, 260)) % 1000 - 60
            colr = rnd.choice([ACC, '#f2c94c', '#ff8fa3', '#7fd6ff'])
            c.save()
            c.translate(x0 + 30 * math.sin(st * 2 + i), y)
            c.rotate(st * 90 + i * 20)
            c.drawRect(skia.Rect(-8, -14, 8, 14), P(colr, 0.9 * ap(st, 0.3)))
            c.restore()

    def Cc(c, t, st):    # the guess
        bg(c, t, k=0.2)
        title(c, 'HOW MUCH MONEY', 960, 380, 110, INK, ap(st, 0))
        title(c, 'HAVE YOU KEPT?', 960, 510, 110, INK, ap(st, 0.3))
        if t > C.L(5) - 0.15:
            s5 = t - C.L(5)
            sc_ = lerp(1.6, 1.0, ap(s5, 0, 0.25))
            c.save()
            c.translate(960, 740)
            c.scale(sc_, sc_)
            title(c, 'GUESS.', 0, 0, 120, '#f2c94c', ap(s5, 0, 0.2))
            c.restore()
        vignette(c, 0.5)

    def D(c, t, st):     # $3,700 / vacation or emergency fund
        bg(c, t)
        u = clamp(st / 2.6)
        coins(c, 620, 800, 96, k=u, s=0.95, per=16)
        v = int(round(3700 * eio(u) / 10.0) * 10)
        counter(c, '$%s' % format(v, ','), 1360, 520, 210, '#f2c94c', ap(st, 0))
        text(c, 'A YEAR, AT A PACK A DAY', 1360, 620, 40, 'black', DIM, ap(st, 0.3))
        text(c, 'AVERAGE US PACK: $10.15', 1360, 680, 32, 'black', DIM, ap(st, 0.6))
        if t > C.L(7) - 0.1:
            pill(c, 'A VACATION', 1150, 800, 40, bg='#04100f', a=ap(t, C.L(7)), accent='#f2c94c')
            pill(c, 'AN EMERGENCY FUND', 1560, 800, 40, bg='#04100f', a=ap(t, C.L(7) + 0.8), accent='#f2c94c')
        vignette(c, 0.5)

    def E(c, t, st):     # the number that matters most isn't money
        bg(c, t)
        text(c, '$', 760, 610, 300, 'anton', '#f2c94c', 1 - 0.6 * ap(st, 1.0))
        cross(c, 760, 500, 170, clamp((st - 0.6) / 0.8), WARN)
        title(c, 'NOT MONEY', 1300, 520, 120, INK, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(3), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(8), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: YEAR 10 =======================
def scene_c8(C):
    def A(c, t, st):     # extra lung cancer risk drops by half / think about that, half
        bg(c, t)
        lungs(c, 470, 500, 520, t, health=0.8)
        k = ap(st, 0.3)
        text(c, 'EXTRA LUNG CANCER RISK', 1300, 380, 52, 'anton', INK, k)
        v = lerp(1.0, 0.5, ss(1.0, C.E(0), t))
        meter(c, 900, 440, 800, v, '', '', WARN if v > 0.75 else ACC, k, h=80)
        text(c, 'FULL BAR = STILL SMOKING', 900, 570, 30, 'black', DIM, k, align='left')
        if v < 0.52:
            text(c, 'HALF', 1300, 760, 150, 'anton', ACC, ap(t, C.E(0)), shadow=0.5)
        text(c, 'AFTER 10-15 YEARS', 1300, 840, 34, 'black', DIM, ap(st, 0.8))
        vignette(c, 0.5)

    def B(c, t, st):     # stroke risk falling / 15 years heart disease close to never smoked
        bg(c, t)
        timeline(c, 220, 1700, 260, TAGS + ['YEAR 15'], lerp(7, 8, ss(C.L(3), C.L(3) + 1.2, t)), ap(st, 0), size=26)
        if t < C.L(3):
            brain(c, 700, 600, 420, t, glow=0.6)
            text(c, 'STROKE RISK', 1250, 600, 70, 'anton', INK, ap(st, 0.3), align='left')
            arrow_down(c, 1180, 520, 140 * ap(st, 0.6) + 1, ap(st, 0.6), ACC, 60)
        else:
            s3 = t - C.L(3)
            heart(c, 640, 620, 300, t, 64)
            text(c, 'HEART DISEASE RISK', 1250, 560, 56, 'anton', INK, ap(s3, 0.2))
            title(c, 'CLOSE TO', 1250, 660, 60, DIM, ap(s3, 0.6), f='black')
            title(c, 'NEVER SMOKED', 1250, 770, 90, ACC, ap(s3, 0.9))
        vignette(c, 0.5)

    def Cc(c, t, st):    # the number we promised: up to 10 years / birthdays
        bg(c, t, glow=(960, 420))
        if t < C.L(5):
            title(c, 'THE NUMBER', 960, 470, 140, INK, ap(st, 0))
            text(c, '?', 960, 720, 200, 'anton', ACC, ap(st, 0.4), shadow=0.5)
        else:
            s5 = t - C.L(5)
            v = int(lerp(0, 10, eio(clamp(s5 / 1.6))))
            text(c, 'AS MUCH AS', 960, 260, 56, 'black', DIM, ap(s5, 0))
            counter(c, '+%d YEARS' % v, 960, 560, 250, ACC, ap(s5, 0))
            text(c, 'OF LIFE', 960, 680, 64, 'black', INK, ap(s5, 0.6))
            if t > C.L(6) - 0.1:
                s6 = t - C.L(6)
                person(c, 300, 860, 300, pose=POSE_ARMS_UP, alpha=ap(s6, 0))
                person(c, 1620, 860, 300, pose=POSE_ARMS_UP, alpha=ap(s6, 0.2), flip=True)
                for i, ang in enumerate((0.15, 0.6, -0.35, math.pi - 0.15, math.pi - 0.6, math.pi + 0.35)):
                    sparkle(c, 960 + math.cos(ang) * 640, 480 + math.sin(ang) * 300, 26, t + i, ap(s6, 0.2 + i * 0.12))
        vignette(c, 0.5)

    def D(c, t, st):     # never too late: WHO table by age at quitting
        bg(c, t)
        title(c, 'NEVER TOO LATE', 960, 200, 90, ACC, ap(st, 0))
        rows = [('~30', 10), ('~40', 9), ('~50', 6), ('~60', 3)]
        for i, (age, yrs) in enumerate(rows):
            k = ap(st, 0.5 + i * 0.4)
            x = 330 + i * 420
            rrect(c, x - 170, 300, x + 170, 800, 26, P('#04100f', 0.85 * k))
            rrect(c, x - 170, 300, x + 170, 800, 26, P(ACC if i < 3 else '#f2c94c', k, stroke=4))
            text(c, 'QUIT AT', x, 380, 34, 'black', DIM, k)
            text(c, age, x, 480, 100, 'anton', INK, k)
            hgt = 170 * yrs / 10.0 * k
            rrect(c, x - 60, 770 - hgt, x + 60, 770, 12, P(ACC, k))
            text(c, '+%d YRS' % yrs, x, 755 - hgt, 40, 'anton', ACC, k)
        text(c, 'LIFE EXPECTANCY GAINED vs. KEEP SMOKING (WHO)', 960, 860, 30, 'black', DIM, ap(st, 1.6))

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(7), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # fewer than 1 in 10 / more than one try is normal
        bg(c, t)
        people(c, 960, 470, 10, 1, 1, k=ap(st, 1.0), s=5.0)
        title(c, 'FEWER THAN 1 IN 10', 960, 260, 90, INK, ap(st, 0.2))
        text(c, 'QUIT FOR GOOD EACH YEAR', 960, 330, 40, 'black', DIM, ap(st, 0.4))
        if t > C.L(1) - 0.1:
            s1 = t - C.L(1)
            title(c, 'MORE THAN ONE TRY IS NORMAL', 960, 760, 70, ACC, ap(s1, 0))
        vignette(c, 0.5)

    def B(c, t, st):     # doctor or pharmacist / counseling + medicine
        bg(c, t)
        title(c, 'TALK TO A DOCTOR', 960, 300, 100, INK, ap(st, 0))
        title(c, 'OR PHARMACIST', 960, 410, 80, INK, ap(st, 0.3))
        pill(c, 'COUNSELING + MEDICINE = BEST CHANCE', 960, 580, 44, bg='#04100f', a=ap(st, 1.4), accent=ACC)
        pill(c, 'FREE HELP (US): 1-800-QUIT-NOW', 960, 760, 44, bg='#04100f', a=ap(st, 2.4), accent=ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest / comment
        bg(c, t)
        timeline(c, 220, 1700, 300, TAGS, lerp(0, 7, eio(clamp(st / 2.0))), 1.0, size=26)
        title(c, 'WHICH DAY IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        pill(c, 'COMMENT BELOW', 960, 760, 50, bg='#04100f', a=ap(st, 0.9), accent=ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # tomorrow: caffeine / subscribe
        bg(c, t)
        text(c, 'TOMORROW', 960, 210, 60, 'black', ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 310, 70, INK, ap(st, 0.2))
        cup(c, 960, 730, 0.85, t, 0.8, ap(st, 0.4))
        title(c, 'CAFFEINE', 960, 860, 110, ACC, ap(st, 0.5))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(4), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
