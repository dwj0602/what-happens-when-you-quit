"""Video 2 - What Happens When You Quit Social Media for 30 Days.

Facts on screen follow the script and meta.json sources (Bath 2022 trial, Vienna 2018 week-without study, JAMA Network
Open 2025, UPenn 2018, Allcott et al. 2020, APA tips). No app is named or drawn: every phone screen shows generic
feeds, plain icons and blank cards.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles (set by the run, not the video)

TAGS = ['HOUR 1', 'DAY 1', 'DAY 3', 'DAY 7', 'NIGHT 7', 'WEEK 3', 'WEEK 4', 'AFTER']
GOLD = '#f2c94c'
SKY = '#7fd6ff'


def ap(t, t0, d=0.35):
    """appear 0..1 from t0."""
    return eout(clamp((t - t0) / d))


def title(c, s, x, y, size=72, color=INK, a=1.0, f='anton'):
    if THUMB:
        return
    text(c, s, x, y, size, f, color, a, shadow=0.45)


def arrow(c, x, y, h, a=1.0, color=None, w=70, up=False):
    """vertical arrow from y (top) of length h; points down, or up when up=True."""
    color = color or ACC
    if a <= 0:
        return
    c.save()
    if up:
        c.translate(0, 2 * y + h)
        c.scale(1, -1)
    c.drawLine(x, y, x, y + h - w * 0.6, P(color, a, stroke=w * 0.38, cap='butt'))
    p = skia.Path()
    p.moveTo(x - w * 0.7, y + h - w * 0.9)
    p.lineTo(x + w * 0.7, y + h - w * 0.9)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, P(color, a))
    c.restore()


# ---------------- phone screens (generic, no app is ever drawn) ----------------
def feed(t, speed=160, dim=0.0, seed=1):
    """a generic scrolling feed: avatar dot, two text bars, a picture block, a heart outline."""
    def scr(c, x0, y0, x1, y1):
        c.drawRect(skia.Rect(x0, y0, x1, y1), P('#0d1b22'))
        rnd = random.Random(seed)
        ch = 150
        off = (t * speed) % ch
        cols = ['#2f6f73', '#3b5d7a', '#6a5a7a', '#5a7a52', '#7a6a4a', '#2f5f8a']
        for i in range(-1, 5):
            y = y0 + 14 + i * ch - off
            k = (i + int(t * speed // ch)) % len(cols)
            c.drawCircle(x0 + 26, y + 16, 11, P('#8fa3ad', 0.9))
            rrect(c, x0 + 44, y + 8, x0 + 140, y + 16, 4, P('#8fa3ad', 0.7))
            rrect(c, x0 + 44, y + 20, x0 + 110, y + 26, 3, P('#8fa3ad', 0.4))
            rrect(c, x0 + 12, y + 36, x1 - 12, y + 116, 8, P(cols[k]))
            c.drawCircle(x0 + 60 + 30 * ((k * 7) % 3), y + 70, 14, P('#ffffff', 0.18))
            hx, hy = x0 + 24, y + 130
            heart_outline(c, hx, hy, 9, '#cfd8dc', 0.8)
            rrect(c, x0 + 44, y + 126, x0 + 100, y + 132, 3, P('#8fa3ad', 0.4))
        if dim > 0:
            c.drawRect(skia.Rect(x0, y0, x1, y1), P('#000000', dim))
    return scr


def heart_outline(c, x, y, r, color, a=1.0, filled=False):
    p = skia.Path()
    p.moveTo(x, y + r * 0.9)
    p.cubicTo(x - r * 1.4, y - r * 0.1, x - r * 0.8, y - r * 1.2, x, y - r * 0.45)
    p.cubicTo(x + r * 0.8, y - r * 1.2, x + r * 1.4, y - r * 0.1, x, y + r * 0.9)
    p.close()
    c.drawPath(p, P(color, a) if filled else P(color, a, stroke=max(1.5, r * 0.22)))


ICON_COLS = ['#2f6f73', '#466a8a', '#6b5b86', '#4f7a55', '#8a6d3b', '#3d7f99', '#7a4f5f', '#55606b']


def grid_screen(gone=-1, k_gone=1.0, hi=-1, hi_k=0.0, show_clock=None):
    """home screen with 12 plain icons (simple shapes, no logos). gone: index of the empty dashed slot."""
    def scr(c, x0, y0, x1, y1):
        c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, ['#123038', '#0a1a20'])))
        if show_clock:
            text(c, show_clock, (x0 + x1) / 2, y0 + 92, 58, 'bold', '#e9f3f5')
        for i in range(12):
            cx_ = x0 + 34 + (i % 4) * 43
            cy_ = y0 + 150 + (i // 4) * 60
            if i == gone:
                a = 1 - k_gone
                if a > 0.01:
                    rrect(c, cx_ - 16, cy_ - 16, cx_ + 16, cy_ + 16, 8, P(ICON_COLS[i % 8], a))
                dashed_rect(c, cx_ - 16, cy_ - 16, cx_ + 16, cy_ + 16, '#8fa3ad', k_gone)
                continue
            rrect(c, cx_ - 16, cy_ - 16, cx_ + 16, cy_ + 16, 8, P(ICON_COLS[i % 8]))
            glyph(c, i % 6, cx_, cy_, 8)
            if i == hi and hi_k > 0:
                c.drawCircle(cx_, cy_, 26 + 10 * hi_k, P(ACC, 0.8 * (1 - hi_k), stroke=3))
    return scr


def dashed_rect(c, x0, y0, x1, y1, color, a=1.0):
    n = 6
    for side in range(4):
        for j in range(n):
            if j % 2:
                continue
            f0, f1 = j / n, (j + 1) / n
            if side == 0:
                c.drawLine(lerp(x0, x1, f0), y0, lerp(x0, x1, f1), y0, P(color, a, stroke=2))
            elif side == 1:
                c.drawLine(x1, lerp(y0, y1, f0), x1, lerp(y0, y1, f1), P(color, a, stroke=2))
            elif side == 2:
                c.drawLine(lerp(x0, x1, f0), y1, lerp(x0, x1, f1), y1, P(color, a, stroke=2))
            else:
                c.drawLine(x0, lerp(y0, y1, f0), x0, lerp(y0, y1, f1), P(color, a, stroke=2))


def glyph(c, kind, x, y, r, a=1.0, color='#ffffff'):
    """plain shapes for icons: circle, triangle, bars, dot grid, wave, square."""
    pa = P(color, 0.85 * a, stroke=max(1.5, r * 0.28))
    if kind == 0:
        c.drawCircle(x, y, r * 0.8, pa)
    elif kind == 1:
        c.drawPath(skia.Path.Polygon([(x - r * 0.8, y + r * 0.7), (x + r * 0.8, y + r * 0.7), (x, y - r * 0.8)], True), pa)
    elif kind == 2:
        for j in range(3):
            c.drawLine(x - r * 0.8, y - r * 0.6 + j * r * 0.6, x + r * 0.8, y - r * 0.6 + j * r * 0.6, pa)
    elif kind == 3:
        for j in range(4):
            c.drawCircle(x - r * 0.4 + (j % 2) * r * 0.8, y - r * 0.4 + (j // 2) * r * 0.8, r * 0.22, P(color, 0.85 * a))
    elif kind == 4:
        q = skia.Path()
        q.moveTo(x - r, y)
        q.cubicTo(x - r * 0.5, y - r, x + r * 0.5, y + r, x + r, y)
        c.drawPath(q, pa)
    else:
        rrect(c, x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7, 3, pa)


def badge(c, x, y, s, n='3', a=1.0):
    c.drawCircle(x, y, 26 * s, P(WARN, a))
    text(c, n, x, y + 12 * s, 34 * s, 'black', '#ffffff', a)


def bell(c, x, y, s, a=1.0, color=INK, slash=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-50, 40)
    p.lineTo(-40, 20)
    p.cubicTo(-40, -30, -30, -55, 0, -58)
    p.cubicTo(30, -55, 40, -30, 40, 20)
    p.lineTo(50, 40)
    p.close()
    c.drawPath(p, P(color, a))
    c.drawCircle(0, 54, 12, P(color, a))
    c.drawCircle(0, -64, 8, P(color, a))
    if slash > 0:
        c.drawLine(-62, -62, lerp(-62, 62, slash), lerp(-62, 70, slash), P('#06171a', a, stroke=22))
        c.drawLine(-62, -62, lerp(-62, 62, slash), lerp(-62, 70, slash), P(WARN, a, stroke=10))
    c.restore()


def thumb(c, x, y, s=1.0, rot=-20, a=1.0):
    """a stylised thumb (and the side of a hand), tip at (x, y)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    skin = '#c9a58c'
    rrect(c, -34, 0, 34, 230, 34, P(shader=lin(-34, 0, 34, 0, [(mix(skin, '#ffffff', 0.15), a), (mix(skin, '#000000', 0.25), a)])))
    rrect(c, -20, 10, 20, 62, 14, P('#e8d2c4', 0.9 * a))
    rrect(c, -70, 170, 90, 420, 60, P(mix(skin, '#000000', 0.15), a))
    c.restore()


def bubble(c, x, y, w, h, a=1.0, color='#e9f3f5', dots=True, tail=-1, label=None, fg='#0b1c1f', size=34):
    if a <= 0:
        return
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, h * 0.4, P(color, a))
    p = skia.Path()
    p.moveTo(x + tail * w * 0.22, y + h / 2 - 2)
    p.lineTo(x + tail * w * 0.36, y + h / 2 + 30)
    p.lineTo(x + tail * w * 0.08, y + h / 2 - 2)
    p.close()
    c.drawPath(p, P(color, a))
    if label:
        text(c, label, x, y + size * 0.35, size, 'black', fg, a)
    elif dots:
        for j in range(3):
            c.drawCircle(x - 30 + j * 30, y, 9, P(fg, a * (0.5 + 0.5 * math.sin(j * 1.3))))


def moon(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r * 2.2, P('#cfe3ff', 0.10 * a, blur=r))
    c.drawCircle(x, y, r, P('#e6eefc', a))
    c.drawCircle(x + r * 0.45, y - r * 0.2, r * 0.9, P('#0b1430', a))


def zzz(c, x, y, t, a=1.0):
    for i in range(3):
        ph = (t * 0.5 + i / 3) % 1.0
        text(c, 'Z', x + ph * 60, y - ph * 140, 40 + 30 * ph, 'anton', '#cfe3ff', a * math.sin(math.pi * ph))


def tv(c, x, y, s, t, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(0, 0, 330, P(SKY, 0.12 * a, blur=60))
    rrect(c, -260, -160, 260, 160, 18, P('#111a20', a))
    rrect(c, -240, -142, 240, 142, 10, P(shader=lin(-240, -142, 240, 142, [('#2f6f8a', a), ('#5aa7b8', a), ('#2c4f7a', a)])))
    c.drawCircle(-60 + 40 * math.sin(t * 0.8), -10, 60, P('#ffffff', 0.15 * a))
    c.drawLine(-80, 160, -110, 220, P('#111a20', a, stroke=12))
    c.drawLine(80, 160, 110, 220, P('#111a20', a, stroke=12))
    c.restore()


def couch(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -200, 260, -90, 40, P('#33555f', a))
    rrect(c, -290, -110, 290, -10, 30, P('#2b4750', a))
    rrect(c, -310, -160, -240, 0, 30, P('#2b4750', a))
    rrect(c, 240, -160, 310, 0, 30, P('#2b4750', a))
    c.restore()


def book(c, x, y, s=1.0, a=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for side in (-1, 1):
        p = skia.Path()
        p.moveTo(0, -60)
        p.quadTo(side * 60, -80, side * 120, -64)
        p.lineTo(side * 120, 60)
        p.quadTo(side * 60, 44, 0, 64)
        p.close()
        c.drawPath(p, P('#eef6f5', a))
        for j in range(4):
            c.drawLine(side * 20, -40 + j * 24, side * 100, -48 + j * 24, P('#8fa3ad', a, stroke=4))
    c.drawLine(0, -60, 0, 64, P('#8fa3ad', a, stroke=4))
    c.restore()


def hourglass(c, x, y, s, k, t=0.0, a=1.0):
    """sand falls from top to bottom as k goes 0..1."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = skia.Path.Polygon([(-80, -120), (80, -120), (8, -6), (-8, -6)], True)
    bot = skia.Path.Polygon([(-8, 6), (8, 6), (80, 120), (-80, 120)], True)
    c.save()
    c.clipPath(top, doAntiAlias=True)
    c.drawRect(skia.Rect(-90, lerp(-110, -6, k), 90, 0), P(GOLD, a))
    c.restore()
    c.save()
    c.clipPath(bot, doAntiAlias=True)
    c.drawRect(skia.Rect(-90, lerp(120, 30, k), 90, 120), P(GOLD, a))
    c.restore()
    if 0.02 < k < 0.98:
        c.drawLine(0, -6, 0, 110, P(GOLD, a, stroke=4))
    c.drawPath(top, P('#dff4ff', 0.8 * a, stroke=5))
    c.drawPath(bot, P('#dff4ff', 0.8 * a, stroke=5))
    rrect(c, -100, -140, 100, -120, 8, P('#8a6d3b', a))
    rrect(c, -100, 120, 100, 140, 8, P('#8a6d3b', a))
    c.restore()


def toggle(c, x, y, s, on, a=1.0):
    """switch: on=1 mint and right, on=0 gray and left."""
    w, h = 220 * s, 110 * s
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, P(mix('#3b4c52', ACC, on), a))
    kx = lerp(x - w / 2 + h / 2, x + w / 2 - h / 2, on)
    c.drawCircle(kx, y, h * 0.42, P('#ffffff', a))


def quote(c, lines, x, y, a=1.0, size=64, who=None, color=INK, mark=True):
    if a <= 0:
        return
    w = max(tw(l_, size, 'anton') for l_ in lines) + 120
    h = len(lines) * size * 1.15 + (130 if who else 50)
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30, P('#04100f', 0.85 * a))
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30, P(ACC, a, stroke=4))
    if mark:
        rrect(c, x - w / 2 + 24, y - h / 2 - 34, x - w / 2 + 104, y - h / 2 + 34, 14, P('#04100f', a))
        text(c, '"', x - w / 2 + 64, y - h / 2 + 62, 120, 'anton', ACC, a)
    for i, l_ in enumerate(lines):
        text(c, l_, x, y - h / 2 + 30 + size * (i + 1) * 1.1, size, 'anton', color, a)
    if who:
        text(c, who, x, y + h / 2 - 36, 32, 'black', DIM, a)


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


def mini_phone(c, x, y, s, a=1.0, dark=False, t=0.0):
    phone(c, x, y, s, t, glow=0.0 if dark else 0.6, a=a, screen=None if dark else feed(t, 90))


def room_bg(c, t, warm=0.0):
    vgrad(c, [mix('#0c2328', '#2a2018', warm), mix('#081719', '#1a140f', warm)], y1=H)
    c.drawRect(skia.Rect(0, 820, W, H), P('#06100f'))


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # one week without social media can lift your mood / scientists measured it
        bg(c, t, k=0.45 * (1 - ss(1.4, 3.0, t)))
        off = ss(0.9, 1.6, t)
        cam_z = lerp(1.08, 1.0, eout(clamp(st / 3)))
        c.save()
        cam(c, 960, 480, cam_z)
        phone(c, 560, 470, 1.45, t, glow=1 - off, screen=feed(t, 180, dim=off * 0.85))
        cross(c, 560, 470, 230, clamp((t - 1.2) / 0.9), WARN)
        k = ap(t, 1.6)
        text(c, 'MOOD', 1200, 330, 60, 'anton', INK, k, align='left')
        v = lerp(0.3, 0.78, ss(1.8, C.E(0) + 0.6, t))
        meter(c, 1200, 400, 560, v, '', '', ACC, k, h=70)
        arrow(c, 1820, 520, 160 * k + 1, k, ACC, 70, up=True)
        text(c, '7 DAYS OFF', 1200, 560, 44, 'black', DIM, k, align='left')
        c.restore()
        if t > C.L(1) - 0.1:
            stamp(c, 'MEASURED', 1400, 800, t - C.L(1) - 0.9, 80, ACC, -6)
        vignette(c, 0.5)

    def B(c, t, st):     # first hour to day 30 / harder days / the biggest surprise after
        bg(c, t)
        marks = ['HOUR 1', 'DAY 1', 'DAY 3', 'DAY 7', 'WEEK 3', 'DAY 30', 'AFTER']
        cur = lerp(0, 5, eio(clamp(st / 2.6)))
        timeline(c, 220, 1700, 430, marks, cur, ap(st, 0))
        if t > C.L(3) - 0.1:
            s3 = t - C.L(3)
            x0, x1 = 220 + 1 * (1480 / 6), 220 + 2 * (1480 / 6)
            rrect(c, x0 - 50, 380, x1 + 50, 480, 40, P(WARN, 0.9 * ap(s3, 0), stroke=6))
            callout(c, (x0 + x1) / 2, 380, (x0 + x1) / 2 - 60, 250, 'HARDER THAN YOU THINK', ap(s3, 0.2), WARN)
        if t > C.L(4) - 0.1:
            s4 = t - C.L(4)
            x = 1700
            c.drawCircle(x, 430, 34 + 4 * math.sin(s4 * 6), P(ACC, 0.9 * ap(s4, 0), stroke=6))
            text(c, '?', x, 720, 200, 'anton', ACC, ap(s4, 0.1), shadow=0.5)
            text(c, 'THE BIGGEST SURPRISE', x - 60, 800, 34, 'black', INK, ap(s4, 0.4), align='right')
        vignette(c, 0.5)

    def Cc(c, t, st):    # title
        bg(c, t, glow=(960, 420))
        phone(c, 960, 470, 1.6, t, glow=0.3, a=0.35 * ap(st, 0, 0.6), screen=grid_screen(gone=5, k_gone=ss(0.3, 1.2, st)))
        k = ap(st, 0.1, 0.5)
        rrect(c, 340, 280, 1580, 650, 30, P('#04100f', 0.65 * k))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 375, 74, INK, k)
        sc_ = lerp(1.25, 1.0, eout(clamp((st - 0.35) / 0.35)))
        c.save()
        c.translate(960, 590)
        c.scale(sc_, sc_)
        title(c, 'SOCIAL MEDIA', 0, 0, 170, ACC, ap(st, 0.35, 0.3))
        c.restore()
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(2), B), (C.cut(5), Cc)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: HOUR 1 =======================
def scene_c1(C):
    def A(c, t, st):     # thumb reaches for an app that's gone / pure habit
        bg(c, t, k=0.2)
        c.save()
        cam(c, 960, 470, lerp(1.0, 1.12, eio(clamp(st / 6))))
        gone_k = 1.0
        hi_k = clamp((t - 1.9) / 0.6)
        phone(c, 960, 470, 1.55, t, glow=0.7, screen=grid_screen(gone=5, k_gone=gone_k, hi=5, hi_k=hi_k if t < 2.6 else 0))
        u = eio(clamp((t - 0.4) / 1.5))
        slot_x = 960 + (-98 + 34 + 1 * 43) * 1.55
        slot_y = 470 + (-205 + 150 + 1 * 60) * 1.55
        thumb(c, lerp(1500, slot_x, u), lerp(1000, slot_y, u), 1.1, -28)
        c.restore()
        if t > 2.0:
            pill(c, 'THE APP IS GONE', 1450, 260, 42, bg='#04100f', a=ap(t, 2.0) * (1 - ss(C.L(1) - 0.2, C.L(1), t)), accent=WARN)
        if t > C.L(1) - 0.1:
            title(c, 'PURE HABIT', 1450, 300, 100, ACC, ap(t, C.L(1)))
            text(c, 'YOU DIDN\'T DECIDE TO', 1450, 370, 38, 'black', DIM, ap(t, C.L(1) + 0.4))
        vignette(c, 0.5)

    def B(c, t, st):     # the time, the weather, the time again
        bg(c, t)
        s2 = t - C.L(2)
        stage = 0 if s2 < 1.1 else (1 if s2 < 2.1 else 2)

        def scr(cc, x0, y0, x1, y1):
            cc.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, ['#123038', '#0a1a20'])))
            mx = (x0 + x1) / 2
            if stage == 1:
                cc.drawCircle(mx, y0 + 150, 46, P(GOLD))
                for j in range(8):
                    ang = j * math.pi / 4 + t
                    cc.drawLine(mx + math.cos(ang) * 60, y0 + 150 + math.sin(ang) * 60, mx + math.cos(ang) * 78,
                                y0 + 150 + math.sin(ang) * 78, P(GOLD, stroke=6))
                for (dx, dy, r) in ((-30, 270, 34), (10, 255, 44), (52, 272, 32)):
                    cc.drawCircle(mx + dx, y0 + dy, r, P('#dfe8ea'))
                rrect(cc, mx - 64, y0 + 268, mx + 84, y0 + 304, 18, P('#dfe8ea'))
            else:
                text(cc, '10:0%d' % (7 if stage == 0 else 8), mx, y0 + 200, 76, 'anton', '#e9f3f5')
                rrect(cc, mx - 60, y0 + 240, mx + 60, y0 + 252, 6, P('#8fa3ad', 0.6))
        phone(c, 960, 480, 1.45, t, glow=0.8, screen=scr)
        labels = ['THE TIME', 'THE WEATHER', 'THE TIME. AGAIN.']
        for i, lab in enumerate(labels):
            if i <= stage:
                pill(c, lab, 1480, 330 + i * 120, 42, bg='#04100f', a=ap(s2, [0, 1.1, 2.1][i]), accent=ACC if i < 2 else WARN)
        person(c, 420, 830, 360, pose=POSE_HEAD_DOWN, alpha=0.9)
        vignette(c, 0.5)

    def Cc(c, t, st):    # the guess
        bg(c, t, k=0.15)
        title(c, 'HOURS A WEEK', 960, 470, 130, INK, ap(st, 0.3))
        text(c, 'ON SOCIAL MEDIA, IN ONE STUDY', 960, 560, 44, 'black', DIM, ap(st, 0.6))
        clock(c, 960, 250, 110, t * 4, 0.5, ap(st, 0))
        if t > C.L(4) - 0.15:
            s4 = t - C.L(4)
            sc_ = lerp(1.6, 1.0, ap(s4, 0, 0.25))
            c.save()
            c.translate(960, 770)
            c.scale(sc_, sc_)
            title(c, 'GUESS.', 0, 0, 130, GOLD, ap(s4, 0, 0.2))
            c.restore()
        vignette(c, 0.5)

    def D(c, t, st):     # about 8 hours / a full workday
        bg(c, t)
        u = clamp(st / 1.6)
        v = int(round(lerp(0, 8, eio(u))))
        counter(c, '%d HOURS' % v, 720, 470, 230, ACC, ap(st, 0))
        text(c, 'EVERY WEEK', 720, 570, 50, 'black', INK, ap(st, 0.4))
        for i in range(8):
            k = ap(st, 0.2 + i * 0.18)
            x = 1240 + (i % 4) * 140
            y = 380 + (i // 4) * 150
            rrect(c, x - 55, y - 55, x + 55, y + 55, 16, P('#0b1c1f', 0.9 * k))
            clock(c, x, y, 46, t + i, 0.8, k)
        if t > C.L(6) - 0.1:
            s6 = t - C.L(6)
            rrect(c, 1170, 300, 1730, 610, 24, P(GOLD, ap(s6, 0), stroke=5))
            pill(c, '= A FULL WORKDAY', 1450, 730, 48, bg='#04100f', a=ap(s6, 0.2), accent=GOLD)
        vignette(c, 0.5)

    def E(c, t, st):     # no wonder your day feels empty / tonight, it gets a name
        dark = ss(C.L(8) - 0.3, C.L(8) + 0.8, t)
        room_bg(c, t, 0.2)
        c.drawRect(skia.Rect(0, 0, W, H), P('#050a16', 0.6 * dark))
        if dark > 0.05:
            moon(c, 1560, 230, 60, dark)
        rrect(c, 600, 640, 1320, 680, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(640, 680, 1280, 820), P('#13232a'))
        rrect(c, 690, 700, 830, 726, 8, P('#2c4048'))
        c.drawLine(705, 726, 705, 820, P('#2c4048', stroke=10))
        c.drawLine(815, 726, 815, 820, P('#2c4048', stroke=10))
        person(c, 760, 830, 330, pose=POSE_SIT)
        mini_phone(c, 1060, 610, 0.32, dark=True)
        for i in range(3):
            ph = (t * 0.4 + i / 3) % 1.0
            c.drawCircle(960 + (i - 1) * 300, 300, 30 + ph * 90, P(DIM, 0.35 * (1 - ph), stroke=3))
        title(c, 'EMPTY', 960, 200, 110, DIM, ap(st, 0.3) * (1 - dark))
        if dark > 0:
            title(c, 'IT GETS A NAME', 960, 200, 90, INK, dark)
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: DAY 1 =======================
def scene_c2(C):
    def A(c, t, st):     # day 1, boredom
        bg(c, t, k=0.4)
        day_card(c, 'DAY 1', 700, 470, 1.0, back(clamp((st - 0.2) / 0.45)))
        person(c, 1320, 850, 420, pose=POSE_HEAD_DOWN)
        text(c, 'BORED.', 1320, 290, 110, 'anton', WARN, ap(st, 1.4))
        vignette(c, 0.5)

    def B(c, t, st):     # cravings and boredom both went up (7-day study)
        bg(c, t, k=0.3)
        text(c, 'A WEEK OFF SOCIAL MEDIA (STUDY)', 420, 360, 36, 'black', DIM, ap(st, 0), align='left')
        craving(c, 420, 580, 1180, 820, t, k=clamp(st / 2.4), waves=4, decay=1.15)
        text(c, 'CRAVING', 1260, 520, 70, 'anton', INK, ap(st, 0.6), align='left')
        arrow(c, 1640, 430, 120 * ap(st, 0.8) + 1, ap(st, 0.8), WARN, 64, up=True)
        text(c, 'BOREDOM', 1260, 720, 70, 'anton', INK, ap(st, 1.4), align='left')
        arrow(c, 1680, 630, 120 * ap(st, 1.6) + 1, ap(st, 1.6), WARN, 64, up=True)
        vignette(c, 0.5)

    def Cc(c, t, st):    # waiting in line
        bg(c, t, k=0.3)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        for i in range(5):
            x = 300 + i * 220
            person(c, x, 840, 330, pose=pose_breathe(t + i), back=True, band=False, alpha=0.55)
        person(c, 1450, 840, 350, pose=pose_breathe(t * 1.6))
        rrect(c, 1640, 360, 1720, 840, 10, P('#2c4048'))
        clock(c, 1180, 250, 100, t * 3, 1.0)
        title(c, 'THE LONGEST LINE', 650, 260, 80, INK, ap(st, 0.3))
        vignette(c, 0.5)

    def D(c, t, st):     # pressure: friends expect you online / what if someone posts?
        bg(c, t, k=0.2)
        if t < C.L(4):
            person(c, 960, 840, 380, pose=pose_breathe(t))
            spots = [(420, 330, 1), (1500, 300, -1), (380, 640, 1), (1540, 620, -1)]
            for i, (x, y, tl) in enumerate(spots):
                k = ap(st, 0.3 + i * 0.35)
                person_icon(c, x, y + 90, 3.2, DIM, k)
                bubble(c, x, y - 30, 170, 84, k, tail=(1 if x > 960 else -1))
            pill(c, 'PRESSURE TO GO BACK', 960, 200, 46, bg='#04100f', a=ap(st, 1.6), accent=WARN)
        else:
            s4 = t - C.L(4)
            phone(c, 960, 470, 1.4, t, glow=0.5, screen=feed(t, 0, dim=0.55))
            bell(c, 1260, 200, 0.9, ap(s4, 0.2), GOLD)
            badge(c, 1310, 150, 1.0, '1', ap(s4, 0.4))
            text(c, '?', 960, 520, 220, 'anton', WARN, ap(s4, 0.6), shadow=0.5)
            title(c, 'YOU MISSED IT?', 470, 480, 80, INK, ap(s4, 0.9))
        vignette(c, 0.5)

    def E(c, t, st):     # fear of missing out: real, and normal
        bg(c, t)
        words = [('FEAR', 0.0), ('OF', 0.25), ('MISSING', 0.5), ('OUT', 0.75)]
        fs = 170
        total = sum(tw(w_, fs, 'anton') for w_, _ in words) + 45 * 3
        x = 960 - total / 2
        for w_, d in words:
            k = ap(st, d)
            text(c, w_[0], x, 470, fs, 'anton', ACC, k, align='left', shadow=0.4)
            text(c, w_[1:], x + tw(w_[0], fs, 'anton'), 470, fs, 'anton', INK, k * 0.55, align='left')
            x += tw(w_, fs, 'anton') + 45
        for i, lab in enumerate(('REAL \u2713', 'NORMAL \u2713')):
            k = ap(t, C.L(5) + 1.2 + i * 0.6)
            pill(c, lab, 740 + i * 440, 700, 56, bg='#04100f', a=k, accent=ACC)
        vignette(c, 0.5)

    def F(c, t, st):     # hands want something to do / the real test: a craving
        bg(c, t, k=0.5 * ss(C.L(7) - 0.4, C.L(7) + 0.6, t))
        if t < C.L(7):
            brain(c, 960, 470, 520, t, glow=0.1, sparks=0.0)
            rnd = random.Random(3)
            for i in range(14):
                ph = (t * rnd.uniform(0.5, 1.1) + rnd.random()) % 1.0
                ang = rnd.uniform(0, 6.28)
                glow_dot(c, 960 + math.cos(ang) * (200 + ph * 260), 440 + math.sin(ang) * (120 + ph * 180), 5, WARN, math.sin(math.pi * ph), flare=False)
            pill(c, 'SOMETHING TO DO', 450, 760, 44, bg='#04100f', a=ap(st, 0.3), accent=WARN)
            pill(c, 'SOMETHING NEW', 1470, 760, 44, bg='#04100f', a=ap(st, 1.6), accent=WARN)
        else:
            s7 = t - C.L(7)
            craving(c, 200, 330, 1720, 800, t, k=clamp(s7 / 2.2), waves=4, decay=1.0)
            title(c, 'THE REAL TEST', 960, 220, 100, WARN, ap(s7, 0.2))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 3 =======================
def scene_c3(C):
    def A(c, t, st):     # day 3, open the app just to check one thing
        bg(c, t, k=0.35)
        if st < 1.3:
            day_card(c, 'DAY 3', 960, 470, 1.0, back(clamp((st - 0.1) / 0.45)))
        else:
            s = st - 1.3
            c.save()
            cam(c, 960, 470, lerp(1.0, 1.1, eio(clamp(s / 3))))
            phone(c, 960, 470, 1.5, t, glow=0.9, screen=feed(t, 260 * ss(0.4, 1.2, s)))
            c.restore()
            pill(c, 'JUST ONE THING...', 480, 300, 46, bg='#04100f', a=ap(s, 0.2), accent=WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # almost 6 in 10 slipped / normal / a few minutes
        bg(c, t)
        people(c, 960, 430, 10, 1, 6, k=clamp((st - 0.6) / 1.8), color=WARN, s=5.0)
        title(c, 'ALMOST 6 IN 10', 800, 230, 100, INK, ap(st, 0.2))
        text(c, 'SLIPPED AT LEAST ONCE IN A WEEK', 960, 640, 40, 'black', DIM, ap(st, 0.8))
        if t > C.L(2) - 0.1 and t < C.L(3):
            pill(c, 'COMPLETELY NORMAL', 960, 790, 52, bg='#04100f', a=ap(t, C.L(2)), accent=ACC)
        if t > C.L(3) - 0.1:
            s3 = t - C.L(3)
            clock(c, 1640, 780, 70, s3 * 0.4, 1.0, ap(s3, 0))
            pill(c, 'AVERAGE SLIP: ABOUT 3 MINUTES', 900, 790, 48, bg='#04100f', a=ap(s3, 0.1), accent=ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # a real craving hits / what do you do?
        bg(c, t, k=0.7)
        k = clamp(st / 2.4)
        craving(c, 160, 300, 1260, 780, t, k=k, waves=3, decay=1.0)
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
            title(c, 'A REAL CRAVING', 960, 200, 90, WARN, ap(st, 0.2))
            mini_phone(c, 1560, 560, 0.7, t=t)
        vignette(c, 0.55)

    def bell_icon(c, x, y, t, a):
        bell(c, x, y, 1.3, a, INK, slash=clamp(((t - C.L(6)) - 0.5) / 0.5))

    def grid_icon(c, x, y, t, a):
        s = t - C.L(7)
        phone(c, x, y + 10, 0.62, t, glow=0.0, a=a, screen=grid_screen(gone=1, k_gone=clamp((s - 0.4) / 0.6)))

    def walk_icon(c, x, y, t, a):
        person(c, x - 60, y + 120, 200, pose=pose_walk(t), alpha=a)
        bubble(c, x + 90, y - 60, 120, 64, a, tail=-1)

    def D(c, t, st):     # notifications off / apps off the home screen / text a friend or walk
        bg(c, t)
        option_card(c, 400, 480, 460, 560, 'NOTIFICATIONS OFF', 'NOTHING PULLS YOU BACK', ap(t, C.L(6), 0.4), icon=bell_icon, t=t)
        option_card(c, 960, 480, 460, 560, 'MOVE THE APPS', 'OR LOG OUT', ap(t, C.L(7), 0.4), icon=grid_icon, t=t)
        option_card(c, 1520, 480, 460, 560, 'TEXT A FRIEND. WALK.', 'DO SOMETHING ELSE', ap(t, C.L(8), 0.4), icon=walk_icon, t=t)
        vignette(c, 0.45)

    def E(c, t, st):     # keep going, day 7 pays off
        bg(c, t)
        for i, d in enumerate(range(3, 8)):
            k = back(clamp((st - 0.2 - i * 0.3) / 0.4))
            day_card(c, 'DAY %d' % d, 330 + i * 315, 470, 0.55, k, a=1.0)
            if d < 7:
                check(c, 330 + i * 315, 520, 90, ap(st, 0.5 + i * 0.3))
        if st > 1.8:
            c.drawCircle(330 + 4 * 315, 470, 160 + 6 * math.sin(t * 5), P(ACC, ap(st, 1.8), stroke=8))
        title(c, 'KEEP GOING', 960, 210, 90, ACC, ap(st, 0.4))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(4), Cc), (C.cut(6), D), (C.cut(9), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: DAY 7 =======================
def scene_c4(C):
    def A(c, t, st):     # after 7 days, people felt measurably better
        bg(c, t)
        day_card(c, 'DAY 7', 560, 470, 0.95, back(clamp((st - 0.1) / 0.45)))
        k = ap(st, 1.4)
        text(c, 'WELL-BEING', 1080, 400, 60, 'anton', INK, k, align='left')
        meter(c, 1080, 460, 680, lerp(0.35, 0.72, ss(1.6, C.E(0) + 0.4, t)), '', '', ACC, k, h=70)
        for i in range(4):
            sparkle(c, 1150 + i * 170, 640 + 30 * math.sin(i), 20, t + i, ap(st, 2.0 + i * 0.2))
        vignette(c, 0.5)

    def B(c, t, st):     # a trial: some stopped, others kept scrolling / better well-being, less anxiety and depression
        bg(c, t)
        if t < C.L(2):
            people(c, 560, 450, 4, 3, 12, k=ap(st, 0.2), color=ACC, s=3.6)
            people(c, 1360, 450, 4, 3, 0, k=1.0, s=3.6, base='#6d7f86', a=ap(st, 0.6))
            text(c, 'STOPPED FOR A WEEK', 560, 750, 44, 'black', ACC, ap(st, 0.3))
            text(c, 'KEPT SCROLLING', 1360, 750, 44, 'black', DIM, ap(st, 0.7))
            for i in range(12):
                px = 1360 - 1.5 * 93.6 + (i % 4) * 93.6
                py = 450 - 144 + (i // 4) * 144
                c.drawCircle(px + 4, py + 10, 22, P(SKY, 0.25 * ap(st, 0.9), blur=8))
                rrect(c, px - 4, py - 2, px + 12, py + 24, 3, P(SKY, ap(st, 0.9)))
            text(c, 'A RANDOMIZED TRIAL', 960, 230, 40, 'black', INK, ap(st, 0.1))
        else:
            s2 = t - C.L(2)
            rows = [('WELL-BEING', True), ('ANXIETY', False), ('DEPRESSION', False)]
            for i, (lab, up) in enumerate(rows):
                k = ap(s2, 0.3 + i * 0.6)
                y = 300 + i * 190
                text(c, lab, 560, y + 30, 80, 'anton', INK, k, align='left')
                arrow(c, 1200, y - 40, 110 * k + 1, k, ACC, 60, up=up)
            text(c, 'vs. PEOPLE WHO KEPT SCROLLING', 960, 860, 34, 'black', DIM, ap(s2, 0.3))
        vignette(c, 0.5)

    def Cc(c, t, st):    # 21 minutes for the whole week / down from hours
        bg(c, t)
        text(c, 'SOCIAL MEDIA THAT WEEK', 960, 210, 54, 'anton', INK, ap(st, 0))
        u = ap(st, 0.4, 1.2)
        rows = [('KEPT SCROLLING', 1.0, 'ABOUT 7 HRS', '#6d7f86'), ('TOOK THE BREAK', 21 / 420.0, '21 MIN', ACC)]
        for i, (lab, frac, val, colr) in enumerate(rows):
            y = 400 + i * 220
            meter(c, 300, y, 1320, frac * u, lab, val if u > 0.6 else '', colr, ap(st, 0.2 + i * 0.3), h=70)
        if t > C.L(4) - 0.1:
            s4 = t - C.L(4)
            hourglass(c, 1660, 760, 0.6, clamp(s4 / 2.5), t, ap(s4, 0))
            pill(c, 'WHERE DOES IT GO?', 1150, 800, 46, bg='#04100f', a=ap(s4, 0.4), accent=GOLD)
        vignette(c, 0.5)

    def D(c, t, st):     # a book, a longer walk, a conversation
        bg(c, t)
        k1, k2, k3 = ap(st, 0.1), ap(st, 0.9), ap(st, 1.7)
        book(c, 420, 470, 1.4, k1, t)
        person(c, 960, 620, 300, pose=pose_walk(t), alpha=k2)
        person(c, 1380, 620, 260, pose=pose_breathe(t), alpha=k3)
        person(c, 1620, 620, 260, pose=pose_breathe(t + 1), flip=True, alpha=k3)
        bubble(c, 1440, 300, 130, 70, k3, tail=-1)
        bubble(c, 1580, 250, 130, 70, ap(st, 2.1), tail=1)
        text(c, 'A BOOK', 420, 720, 46, 'black', INK, k1)
        text(c, 'A LONGER WALK', 960, 720, 46, 'black', INK, k2)
        text(c, 'A CONVERSATION', 1500, 720, 46, 'black', INK, k3)
        vignette(c, 0.5)

    def E(c, t, st):     # halfway: the surprise comes after the break / tonight, in bed
        if t < C.L(7):
            bg(c, t)
            timeline(c, 220, 1700, 470, TAGS, 3, ap(st, 0))
            c.drawCircle(1700, 470, 32 + 4 * math.sin(t * 5), P(ACC, 0.8 * ap(st, 0.6), stroke=5))
            pill(c, 'THE BIGGEST SURPRISE: AFTER', 1250, 300, 42, bg='#04100f', a=ap(st, 0.8), accent=ACC)
            title(c, 'HALFWAY', 960, 720, 110, INK, ap(st, 0.2))
        else:
            s7 = t - C.L(7)
            night(c, t)
            moon(c, 1500, 220, 70, ap(s7, 0))
            bed(c, 960, 800, 1.3, ap(s7, 0.1))
            title(c, 'TONIGHT', 960, 380, 110, INK, ap(s7, 0.3))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(6), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: NIGHT 7 =======================
def sleeper(c, x, y, s, t, a=1.0):
    """bed with a person lying under a blanket, head on the pillow (left)."""
    bed(c, x, y, s, a)
    person(c, x + 64 * s, y - 172 * s, 330 * s, rot=-90, alpha=a, pose=dict(larm=0, larm2=0, rarm=0, rarm2=0))
    breath = 4 * s * math.sin(t * 1.3)
    rrect(c, x - 150 * s, y - 215 * s - breath, x + 300 * s, y - 110 * s, 26 * s, P('#4a72a0', a))
    c.drawLine(x - 150 * s, y - 190 * s - breath, x + 290 * s, y - 190 * s - breath, P('#6c8fba', 0.6 * a, stroke=6 * s))


def scene_c5(C):
    def A(c, t, st):     # falling asleep gets easier / insomnia symptoms down about 15%
        night(c, t)
        moon(c, 1650, 230, 56, 1 - ap(t, C.L(1) - 0.2))
        sleeper(c, 640, 820, 1.25, t)
        zzz(c, 400, 540, t, ap(st, 0.6))
        if t > C.L(1) - 0.1:
            s1 = t - C.L(1)
            k = ap(s1, 0)
            rrect(c, 1120, 360, 1820, 640, 24, P('#04100f', 0.8 * k))
            text(c, 'INSOMNIA SYMPTOMS', 1470, 440, 54, 'anton', INK, k)
            v = lerp(1.0, 0.85, ss(0.6, 2.0, s1))
            meter(c, 1170, 490, 600, v, '', '', mix(WARN, ACC, ss(0.6, 2.0, s1)), k, h=50)
            text(c, 'ABOUT 15% LOWER', 1470, 610, 44, 'black', ACC, ap(s1, 1.8))
        else:
            title(c, 'EASIER TO FALL ASLEEP', 960, 200, 80, INK, ap(st, 0.3))
        vignette(c, 0.5)

    def B(c, t, st):     # no glow at midnight, a dark quiet room
        night(c, t)
        c.save()
        cam(c, 760, 600, lerp(1.0, 1.15, eio(clamp(st / 4))))
        rrect(c, 1220, 640, 1520, 680, 8, P('#3a2a20'))
        c.drawRect(skia.Rect(1250, 680, 1490, 820), P('#2a1e17'))
        rrect(c, 1290, 618, 1450, 640, 8, P('#141a20'))
        sleeper(c, 700, 820, 1.2, t)
        c.restore()
        text(c, '12:00 AM', 1370, 300, 80, 'anton', '#cfe3ff', ap(st, 0.2))
        pill(c, 'NO GLOW. JUST QUIET.', 1370, 430, 44, bg='#04100f', a=ap(st, 0.8), accent=SKY)
        vignette(c, 0.6)

    def Cc(c, t, st):    # depression symptoms fell by about a quarter
        bg(c, t)
        brain(c, 520, 480, 520, t, glow=lerp(0.2, 0.8, ss(0.5, 2.5, st)), sparks=0.4)
        text(c, 'DEPRESSION SYMPTOMS', 1300, 330, 60, 'anton', INK, ap(st, 0.2))
        for i in range(4):
            gone = i == 3 and st > 1.4
            k = 1 - 0.85 * ap(st, 1.4) if gone else 1.0
            x = 1000 + i * 160
            rrect(c, x, 400, x + 140, 560, 16, P(WARN, ap(st, 0.3 + i * 0.1) * k))
            if gone:
                rrect(c, x, 400, x + 140, 560, 16, P(ACC, ap(st, 1.4), stroke=4))
        title(c, 'ABOUT A QUARTER LOWER', 1300, 680, 64, ACC, ap(st, 1.6))
        text(c, 'AFTER A WEEK OFF (2025 STUDY)', 1300, 750, 34, 'black', DIM, ap(st, 1.9))
        vignette(c, 0.5)

    def D(c, t, st):     # total screen time barely changed / still on phones, not on social media
        bg(c, t)
        title(c, 'TOTAL SCREEN TIME', 960, 200, 80, INK, ap(st, 0))
        u = ap(st, 0.4, 1.0)
        for i, (lab, sm) in enumerate((('BEFORE', 0.5), ('DURING THE BREAK', 0.12))):
            y = 330 + i * 190
            k = ap(st, 0.2 + i * 0.5)
            text(c, lab, 300, y - 18, 38, 'black', INK, k, align='left')
            x0, x1 = 300, 1620
            rrect(c, x0, y, x0 + (x1 - x0) * u, y + 80, 20, P('#4f7a8a', k))
            if u > 0.95:
                rrect(c, x0, y, x0 + (x1 - x0) * sm, y + 80, 20, P(WARN, k))
        if st > 1.6:
            text(c, 'SOCIAL MEDIA', 300, 760, 40, 'black', WARN, ap(st, 1.6), align='left')
            text(c, 'EVERYTHING ELSE', 1620, 760, 40, 'black', '#8fc1cf', ap(st, 1.8), align='right')
        if t > C.L(5) - 0.1:
            pill(c, 'SAME SCREEN. DIFFERENT USE.', 960, 860, 44, bg='#04100f', a=ap(t, C.L(5)), accent=ACC)
        vignette(c, 0.5)

    def E(c, t, st):     # results varied / week three sounds backwards
        bg(c, t)
        if t < C.L(7):
            rnd = random.Random(5)
            for i in range(30):
                x = 360 + (i % 10) * 135
                y = 330 + (i // 10) * 150
                better = rnd.random() < 0.6
                person_icon(c, x, y, 3.6, ACC if better else '#6d7f86', ap(st, 0.1 + i * 0.02))
            title(c, 'RESULTS VARIED A LOT', 960, 220, 80, INK, ap(st, 0.3))
            pill(c, 'FOR SOME: NO CHANGE', 960, 820, 46, bg='#04100f', a=ap(t, C.L(6) + 1.6), accent=SMOKE)
        else:
            s7 = t - C.L(7)
            day_card(c, 'WEEK 3', 960, 470, 0.9, back(clamp(s7 / 0.45)))
            title(c, 'SOUNDS BACKWARDS', 960, 830, 70, GOLD, ap(s7, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(6), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: WEEK 3 =======================
def scene_c6(C):
    def A(c, t, st):     # less lonely, not more
        bg(c, t)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        u = eio(clamp((st - 0.6) / 2.0))
        person(c, 960, 840, 380, pose=pose_breathe(t) if u < 1 else POSE_ARMS_UP)
        person(c, lerp(-100, 620, u), 840, 340, pose=pose_walk(t) if u < 1 else pose_breathe(t))
        person(c, lerp(2020, 1300, u), 840, 340, pose=pose_walk(t) if u < 1 else pose_breathe(t + 1), flip=True)
        title(c, 'LESS LONELY.', 960, 260, 110, ACC, ap(st, 0.3))
        title(c, 'NOT MORE.', 960, 380, 80, INK, ap(st, 1.4))
        vignette(c, 0.5)

    def B(c, t, st):     # students cut to 30 minutes a day / less lonely, less depressed
        bg(c, t)
        if t < C.L(2):
            ring(c, 560, 450, 190, ap(st, 0.2, 1.4) * 0.5, '', ACC, value='30 MIN')
            text(c, 'A DAY', 560, 720, 46, 'black', INK, ap(st, 0.6))
            for i in range(21):
                k = ap(st, 0.6 + i * 0.06)
                x = 1000 + (i % 7) * 105
                y = 330 + (i // 7) * 120
                rrect(c, x, y, x + 86, y + 96, 12, P('#0b1c1f', k))
                check(c, x + 43, y + 48, 40, k)
            text(c, '3 WEEKS', 1365, 760, 54, 'anton', INK, ap(st, 1.6))
            text(c, 'STUDENTS AT A US UNIVERSITY', 960, 220, 40, 'black', DIM, ap(st, 0.1))
        else:
            s2 = t - C.L(2)
            for i, lab in enumerate(('LONELINESS', 'DEPRESSION')):
                k = ap(s2, 0.3 + i * 0.6)
                y = 380 + i * 220
                text(c, lab, 500, y + 30, 96, 'anton', INK, k, align='left')
                arrow(c, 1360, y - 60, 130 * k + 1, k, ACC, 70)
        vignette(c, 0.5)

    def Cc(c, t, st):    # especially those who felt worst / a little ironic
        bg(c, t)
        if t < C.L(4):
            rows = [('FELT WORST AT THE START', 0.85, 'BIGGEST DROP', ACC), ('EVERYONE ELSE', 0.45, 'SMALLER', '#6d7f86')]
            compare(c, 360, 420, 1200, rows, k=clamp(st / 1.6), gap=220)
            text(c, 'WHO IMPROVED MOST', 960, 240, 54, 'anton', INK, ap(st, 0))
        else:
            s4 = t - C.L(4)
            quote(c, ['LESS SOCIAL MEDIA,', 'LESS LONELY.'], 960, 440, ap(s4, 0.1), 100, who=None, mark=False)
            stamp(c, 'A LITTLE IRONIC', 960, 790, s4 - 1.6, 70, GOLD, -4)
        vignette(c, 0.5)

    def D(c, t, st):     # call a friend instead of watching their life through a screen
        bg(c, t)
        person(c, 420, 830, 360, pose=POSE_REACH)
        person(c, 1500, 830, 360, pose=POSE_REACH, flip=True)
        for i in range(4):
            ph = (t * 0.9 + i / 4) % 1.0
            x = lerp(560, 1360, ph)
            c.drawArc(skia.Rect(x - 40, 380, x + 40, 460), -60, 120, False, P(ACC, math.sin(math.pi * ph), stroke=6))
        mini_phone(c, 960, 640, 0.42, dark=True)
        cross(c, 960, 640, 120, clamp((st - 1.0) / 0.8), WARN, width=12)
        title(c, 'CALL, DON\'T SCROLL', 960, 230, 90, ACC, ap(st, 0.4))
        vignette(c, 0.5)

    def E(c, t, st):     # just cutting back, not quitting / something you'd lost
        bg(c, t)
        if t < C.L(7):
            pill(c, 'CUTTING BACK', 600, 470, 70, bg='#04100f', a=ap(st, 0.1), accent=ACC)
            check(c, 600, 620, 110, ap(st, 0.5))
            pill(c, 'QUITTING', 1320, 470, 70, bg='#04100f', a=ap(st, 0.8), accent=SMOKE)
            text(c, 'NOT EVEN', 1320, 330, 46, 'black', DIM, ap(st, 1.0))
        else:
            s7 = t - C.L(7)
            hourglass(c, 960, 480, 1.4, clamp(s7 / 2.4), t, ap(s7, 0))
            text(c, '?', 1250, 420, 160, 'anton', GOLD, ap(s7, 0.6), shadow=0.5)
            title(c, 'WEEK 4', 960, 820, 80, INK, ap(s7, 0.3))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(6), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: WEEK 4 =======================
def scene_c7(C):
    def A(c, t, st):     # about an hour a day back
        bg(c, t)
        u = ss(0.3, 2.2, st)
        ring(c, 620, 460, 220, u, '', ACC, value='%d MIN' % int(round(60 * u)))
        text(c, 'BACK, EVERY DAY', 620, 780, 50, 'black', INK, ap(st, 0.8))
        clock(c, 1340, 480, 200, t * 2, 0.4, ap(st, 0.3))
        title(c, '+1 HOUR', 1340, 820, 90, ACC, ap(st, 1.2))
        vignette(c, 0.5)

    def B(c, t, st):     # a big US experiment: accounts off for 4 weeks
        bg(c, t)
        on = 1 - ss(0.6, 1.0, st)
        toggle(c, 520, 340, 1.4, on)
        text(c, 'ACCOUNT', 520, 500, 60, 'anton', INK, ap(st, 0))
        text(c, 'SWITCHED OFF', 520, 570, 44, 'black', DIM, ap(st, 0.8))
        for i in range(28):
            k = ap(st, 1.0 + i * 0.07, 0.2)
            x = 1000 + (i % 7) * 110
            y = 280 + (i // 7) * 110
            rrect(c, x, y, x + 92, y + 92, 12, P('#0b1c1f', 0.9))
            rrect(c, x, y, x + 92, y + 92, 12, P(ACC, 0.85 * k))
        text(c, '4 WEEKS', 1380, 760, 70, 'anton', INK, ap(st, 2.6))
        vignette(c, 0.5)

    def Cc(c, t, st):    # what did they do? friends and family, offline
        bg(c, t)
        if t < C.L(3):
            title(c, 'WHAT DID THEY DO', 960, 400, 110, INK, ap(st, 0))
            title(c, 'WITH THAT HOUR?', 960, 530, 110, INK, ap(st, 0.3))
            hourglass(c, 960, 760, 0.5, clamp(st / 2), t, ap(st, 0.5))
        else:
            s3 = t - C.L(3)
            c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
            rrect(c, 640, 640, 1280, 680, 10, P('#3a4a50', ap(s3, 0)))
            c.drawRect(skia.Rect(700, 680, 1220, 840), P('#13232a', ap(s3, 0)))
            xs = [(420, False, 0.0), (760, False, 0.3), (1160, True, 0.6), (1500, True, 0.9)]
            for x, fl, d in xs:
                person(c, x, 840, 340 if d < 0.5 else 320, pose=pose_breathe(t + d * 3), flip=fl, alpha=ap(s3, d))
            for i in range(5):
                sparkle(c, 560 + i * 200, 300 + 40 * math.sin(i * 1.7), 22, t + i, ap(s3, 1.0 + i * 0.15))
            pill(c, 'FRIENDS AND FAMILY, OFFLINE', 960, 200, 50, bg='#04100f', a=ap(s3, 0.3), accent=ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # and more TV
        room_bg(c, t)
        tv(c, 1260, 430, 1.0, t)
        couch(c, 600, 830, 1.0)
        person(c, 600, 840, 300, pose=POSE_SIT)
        pill(c, 'AND... MORE TV', 600, 260, 56, bg='#04100f', a=ap(st, 0.5), accent=GOLD)
        vignette(c, 0.5)

    def E(c, t, st):     # well-being up, small but real
        bg(c, t)
        text(c, 'WELL-BEING', 960, 300, 80, 'anton', INK, ap(st, 0))
        meter(c, 360, 380, 1200, lerp(0.5, 0.58, ss(0.6, 1.8, st)), '', '', ACC, ap(st, 0.1), h=90)
        arrow(c, 1640, 360, 110 * ap(st, 0.8) + 1, ap(st, 0.8), ACC, 60, up=True)
        title(c, 'SMALL.', 760, 680, 110, DIM, ap(t, C.L(5) + 1.6))
        title(c, 'BUT REAL.', 1180, 680, 110, ACC, ap(t, C.L(5) + 2.3))
        vignette(c, 0.5)

    def F(c, t, st):     # "I realized how much time I was wasting."
        bg(c, t)
        quote(c, ['I REALIZED HOW MUCH TIME', 'I WAS WASTING.'], 960, 440, ap(st, 0.1), 84, who='A PERSON IN THE STUDY')
        vignette(c, 0.5)

    def G(c, t, st):     # the biggest surprise came after the month
        bg(c, t)
        timeline(c, 220, 1700, 470, TAGS, lerp(6, 7, eio(clamp((st - 0.4) / 1.4))), ap(st, 0))
        c.drawCircle(1700, 470, 34 + 4 * math.sin(t * 5), P(GOLD, 0.9 * ap(st, 1.2), stroke=6))
        title(c, 'AFTER THE MONTH', 960, 760, 100, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: AFTER DAY 30 =======================
def usage_chart(c, x0, y0, x1, y1, k, a=1.0, t=0.0):
    """schematic daily use (not to scale): the break group drops to near zero for 4 weeks, then comes back lower;
    the comparison group stays level."""
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.35 * a, stroke=3))
    c.drawLine(x0, y0, x0, y1, P('#ffffff', 0.35 * a, stroke=3))
    bx0, bx1 = lerp(x0, x1, 0.22), lerp(x0, x1, 0.55)
    c.drawRect(skia.Rect(bx0, y0, bx1, y1), P(ACC, 0.08 * a))
    text(c, 'THE BREAK', (bx0 + bx1) / 2, y0 + 40, 30, 'black', ACC, a)
    text(c, 'BEFORE', lerp(x0, x1, 0.11), y1 + 46, 28, 'black', DIM, a)
    text(c, 'WEEKS LATER', lerp(x0, x1, 0.8), y1 + 46, 28, 'black', DIM, a)

    def f_break(u):
        if u < 0.22:
            return 0.7
        if u < 0.55:
            return 0.06
        return lerp(0.06, 0.42, ss(0.55, 0.7, u))
    for fn, colr, w in ((lambda u: 0.7, '#6d7f86', 5), (f_break, ACC, 7)):
        p = skia.Path()
        u = 0.0
        p.moveTo(x0, y1 - fn(0) * (y1 - y0))
        while u <= k:
            p.lineTo(lerp(x0, x1, u), y1 - fn(u) * (y1 - y0))
            u += 0.005
        c.drawPath(p, P(colr, a, stroke=w))
    if k > 0.98:
        text(c, 'NO BREAK', x1 - 10, y1 - 0.7 * (y1 - y0) - 22, 30, 'black', '#9fb0b6', a, align='right')
        text(c, 'TOOK THE BREAK', x1 - 10, y1 - 0.42 * (y1 - y0) + 52, 30, 'black', ACC, a, align='right')


def scene_c8(C):
    def A(c, t, st):     # most went back, but used it less / nobody told them
        bg(c, t)
        toggle(c, 420, 300, 1.2, ss(0.3, 0.7, st))
        text(c, 'BACK ON', 420, 430, 54, 'anton', INK, ap(st, 0.3))
        rows = [('BEFORE THE BREAK', 0.8, '', '#6d7f86'), ('AFTER THE BREAK', 0.5, 'LESS', ACC)]
        compare(c, 760, 320, 1000, rows, k=clamp((st - 0.6) / 1.6), gap=200)
        if t > C.L(1) - 0.1:
            pill(c, 'NOBODY TOLD THEM TO', 960, 760, 52, bg='#04100f', a=ap(t, C.L(1)), accent=GOLD)
        vignette(c, 0.5)

    def B(c, t, st):     # weeks later still less / no big binge
        bg(c, t)
        usage_chart(c, 260, 260, 1660, 720, clamp(st / 3.0), ap(st, 0), t)
        if t > C.L(3) - 0.1:
            s3 = t - C.L(3)
            x = 260 + 1400 * 0.6
            pill(c, 'NO BIG BINGE', x + 20, 190, 46, bg='#04100f', a=ap(s3, 0.2), accent=ACC)
            c.drawCircle(x, 720 - 0.3 * 460, 60, P(ACC, ap(s3, 0.4), stroke=5))
        vignette(c, 0.5)

    def Cc(c, t, st):    # not just a pause: a reset
        bg(c, t)
        k = ap(st, 0.1)
        rrect(c, 370, 340, 440, 560, 14, P(DIM, k))
        rrect(c, 500, 340, 570, 560, 14, P(DIM, k))
        text(c, 'NOT JUST A PAUSE', 470, 670, 54, 'anton', DIM, k)
        ka = ap(st, 0.8)
        c.drawLine(760, 450, lerp(760, 1060, ka), 450, P(INK, 0.7 * ka, stroke=10))
        if ka > 0.9:
            c.drawPath(skia.Path.Polygon([(1060, 420), (1110, 450), (1060, 480)], True), P(INK, 0.7 * ka))
        kr = ap(st, 1.2)
        c.save()
        c.translate(1400, 450)
        c.rotate(st * 90)
        c.drawArc(skia.Rect(-140, -140, 140, 140), 30, 280, False, P(ACC, kr, stroke=26))
        ex, ey = 140 * math.cos(math.radians(310)), 140 * math.sin(math.radians(310))
        c.drawPath(skia.Path.Polygon([(ex - 46, ey - 10), (ex + 30, ey - 40), (ex + 20, ey + 46)], True), P(ACC, kr))
        c.restore()
        text(c, 'A RESET', 1400, 670, 70, 'anton', ACC, ap(st, 1.4))
        vignette(c, 0.5)

    def D(c, t, st):     # not every study finds a big change / some stay close to friends
        bg(c, t)
        if t < C.L(6):
            title(c, 'TO BE HONEST', 960, 220, 80, INK, ap(st, 0))
            labs = [('BETTER MOOD', True), ('BETTER SLEEP', True), ('LESS LONELY', True), ('NO CLEAR CHANGE', False)]
            for i, (lab, up) in enumerate(labs):
                k = ap(st, 0.4 + i * 0.4)
                x = 330 + i * 420
                rrect(c, x - 180, 330, x + 180, 720, 24, P('#04100f', 0.85 * k))
                rrect(c, x - 180, 330, x + 180, 720, 24, P(ACC if up else SMOKE, k, stroke=4))
                text(c, 'STUDY', x, 400, 34, 'black', DIM, k)
                if up:
                    arrow(c, x, 450, 140 * k + 1, k, ACC, 60, up=True)
                else:
                    rrect(c, x - 60, 500, x + 60, 516, 6, P(SMOKE, k))
                    rrect(c, x - 60, 540, x + 60, 556, 6, P(SMOKE, k))
                text(c, lab, x, 670, 36, 'black', INK, k)
        else:
            s6 = t - C.L(6)
            pts = [(960, 470), (620, 330), (1300, 330), (560, 640), (1360, 640), (960, 760)]
            for (x, y) in pts[1:]:
                c.drawLine(960, 470, x, y, P(ACC, 0.6 * ap(s6, 0.3), stroke=4))
            for i, (x, y) in enumerate(pts):
                person_icon(c, x, y + 20, 4.2 if i == 0 else 3.4, ACC if i == 0 else INK, ap(s6, 0.1 + i * 0.12))
            mini_phone(c, 1620, 480, 0.45, t=t, a=ap(s6, 0.2))
            title(c, 'HOW SOME STAY CLOSE', 960, 220, 80, INK, ap(s6, 0.3))
        vignette(c, 0.5)

    def E(c, t, st):     # the other side of the scroll
        bg(c, t, glow=(1400, 470))
        c.drawCircle(1500, 470, 360, P(ACC, 0.12 * ap(st, 0), blur=80))
        mini_phone(c, 520, 560, 0.7, dark=True)
        u = eio(clamp(st / 3.0))
        person(c, lerp(760, 1320, u), 840, 340, pose=pose_walk(t) if u < 1 else POSE_ARMS_UP)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        title(c, 'THE OTHER SIDE', 1180, 260, 100, ACC, ap(st, 0.4))
        text(c, 'OF THE SCROLL', 1180, 340, 50, 'black', INK, ap(st, 0.7))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(5), D), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # the summary
        bg(c, t)
        items = [('ROUGH FIRST DAYS', WARN), ('BETTER SLEEP', ACC), ('BETTER MOOD', ACC), ('AN HOUR BACK', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 0.7)
            x = 300 + i * 440
            c.drawCircle(x, 460, 130, P('#04100f', 0.85 * k))
            c.drawCircle(x, 460, 130, P(colr, k, stroke=6))
            if i == 0:
                craving(c, x - 85, 405, x + 85, 510, t, 1.0, k, waves=3, decay=0.9)
            elif i == 1:
                moon(c, x, 460, 54, k)
            elif i == 2:
                arrow(c, x, 385, 150 * k + 1, k, ACC, 64, up=True)
            else:
                clock(c, x, 460, 76, t, 1.0, k)
            text(c, lab, x, 680, 44, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # talk to a doctor
        bg(c, t)
        text(c, 'IF YOUR MOOD STAYS LOW', 960, 260, 54, 'black', DIM, ap(st, 0))
        text(c, 'OR CUTTING BACK FEELS IMPOSSIBLE', 960, 330, 54, 'black', DIM, ap(st, 0.6))
        title(c, 'TALK TO A DOCTOR', 960, 520, 130, INK, ap(st, 1.6))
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

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
