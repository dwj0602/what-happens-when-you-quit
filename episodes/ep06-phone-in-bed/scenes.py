"""Video 6 - What Happens When You Quit Using Your Phone in Bed.

Facts on screen follow the script and meta.json sources (AASM survey and screen-time page, Harvard Medical School /
Chang et al. 2015 e-reader study, Harvard Health on blue light, Hjetland et al. 2025 Norway student study, Brosnan et
al. 2024 JAMA Pediatrics, Nagata et al. Dec 2026 Sleep Health teen study, NHLBI, CDC, Toronto Metropolitan University
2025 Sleep Health study, Lally et al. 2010 UCL habit study). The phone is a plain device with a generic, logo-free
feed. Curves and bars marked "simplified" are schematic, not data plots.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles (set by the run, not the video)

TAGS = ['NIGHT 1', 'NIGHT 2', 'NIGHT 3', 'WEEK 1', 'WEEK 2', 'WEEK 3', 'DAY 66']
GOLD = '#f2c94c'
SKY = '#7fd6ff'
NIC = '#ffb86b'          # nicotine molecules (schematic)
REC = '#7fe8d6'          # receptors
WATER = '#9fd8ff'
MAYA = '#b79cff'         # Maya's chat bubbles


def ap(t, t0, d=0.35):
    """appear 0..1 from t0."""
    return eout(clamp((t - t0) / d))


def title(c, s, x, y, size=72, color=INK, a=1.0, f='anton'):
    if THUMB:
        return
    text(c, s, x, y, size, f, color, a, shadow=0.45)


def label(c, s, x, y, size=40, color=INK, a=1.0, align='center'):
    if THUMB:
        return
    text(c, s, x, y, size, 'black', color, a, align=align)


def tag(c, s, x, y, size=44, a=1.0, accent=None):
    if THUMB or a <= 0:
        return
    pill(c, s, x, y, size, bg='#04100f', a=a, accent=accent or ACC)


def stamp_(c, s, x, y, t_rel, size=90, color=WARN, rot=-6):
    if THUMB:
        return
    stamp(c, s, x, y, t_rel, size, color, rot)


def note(c, s, x, y, a=1.0, align='right'):
    label(c, s, x, y, 26, DIM, a, align=align)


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


def moon(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r * 2.2, P('#cfe3ff', 0.10 * a, blur=r))
    c.drawCircle(x, y, r, P('#e6eefc', a))
    c.drawCircle(x + r * 0.45, y - r * 0.2, r * 0.9, P('#0b1430', a))


def sun(c, x, y, r, t=0.0, a=1.0):
    c.drawCircle(x, y, r * 2.4, P(GOLD, 0.12 * a, blur=r))
    c.drawCircle(x, y, r, P(GOLD, a))
    for j in range(10):
        ang = j * math.pi / 5 + t * 0.4
        c.drawLine(x + math.cos(ang) * r * 1.35, y + math.sin(ang) * r * 1.35, x + math.cos(ang) * r * 1.7,
                   y + math.sin(ang) * r * 1.7, P(GOLD, a, stroke=r * 0.16))


def room_bg(c, t, warm=0.0, night_=0.0):
    top = mix(mix('#0c2328', '#2a2018', warm), '#0a1022', night_)
    bot = mix(mix('#081719', '#1a140f', warm), '#060a16', night_)
    vgrad(c, [top, bot], y1=H)
    c.drawRect(skia.Rect(0, 820, W, H), P(mix('#06100f', '#04060c', night_)))


def window(c, x0, y0, x1, y1, sky=('#3a3f5a', '#c98a5a'), a=1.0, moon_=False, sun_=False, t=0.0):
    rrect(c, x0 - 20, y0 - 20, x1 + 20, y1 + 20, 12, P('#1d3a44', a))
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, list(sky))))
    if moon_:
        moon(c, x1 - 70, y0 + 70, 34, a)
    if sun_:
        c.save()
        c.clipRect(skia.Rect(x0, y0, x1, y1))
        sun(c, x0 + (x1 - x0) * 0.35, y1 - 40, 46, t, a)
        c.restore()
    c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, P('#1d3a44', a, stroke=12))


def bubble(c, x, y, w, h, a=1.0, color='#e9f3f5', tail=-1, label_=None, fg='#0b1c1f', size=34):
    if a <= 0:
        return
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, h * 0.4, P(color, a))
    p = skia.Path()
    p.moveTo(x + tail * w * 0.22, y + h / 2 - 2)
    p.lineTo(x + tail * w * 0.36, y + h / 2 + 30)
    p.lineTo(x + tail * w * 0.08, y + h / 2 - 2)
    p.close()
    c.drawPath(p, P(color, a))
    if label_:
        text(c, label_, x, y + size * 0.35, size, 'black', fg, a)


def couch(c, x, y, s=1.0, a=1.0):
    """plain couch, (x, y) = floor centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -260, -250, 260, -110, 30, P('#3d5560', a))
    rrect(c, -250, -130, 250, -50, 22, P('#4b6a76', a))
    rrect(c, -300, -170, -230, -30, 22, P('#35505a', a))
    rrect(c, 230, -170, 300, -30, 22, P('#35505a', a))
    c.drawRect(skia.Rect(-250, -50, -230, 0), P('#22343a', a))
    c.drawRect(skia.Rect(230, -50, 250, 0), P('#22343a', a))
    c.restore()


def chair_person(c, x, floor, h=330, t=0.0, pose=None, rot=0.0, a=1.0, flip=False, chair=True):
    if chair:
        rrect(c, x - 70, floor - 150, x + 70, floor - 128, 8, P('#2c4048', a))
        c.drawLine(x - 50, floor - 128, x - 50, floor, P('#2c4048', a, stroke=10))
        c.drawLine(x + 50, floor - 128, x + 50, floor, P('#2c4048', a, stroke=10))
        rrect(c, x + (62 if flip else -90), floor - 330, x + (90 if flip else -62), floor - 128, 10, P('#2c4048', a))
    person(c, x, floor - 10, h, pose=dict(POSE_SIT, **(pose or {})), rot=rot, alpha=a, flip=flip)


def head_path(s):
    """side profile facing right; (0, 0) = centre of the skull, s = scale (1 = about 420 px tall)."""
    p = skia.Path()
    p.moveTo(-70 * s, 230 * s)
    p.lineTo(-70 * s, 120 * s)
    p.cubicTo(-160 * s, 90 * s, -185 * s, -40 * s, -140 * s, -120 * s)
    p.cubicTo(-95 * s, -205 * s, 60 * s, -215 * s, 125 * s, -135 * s)
    p.cubicTo(155 * s, -95 * s, 158 * s, -55 * s, 148 * s, -20 * s)
    p.lineTo(180 * s, 32 * s)
    p.lineTo(152 * s, 46 * s)
    p.cubicTo(158 * s, 72 * s, 146 * s, 92 * s, 126 * s, 102 * s)
    p.cubicTo(104 * s, 122 * s, 64 * s, 124 * s, 42 * s, 112 * s)
    p.lineTo(42 * s, 230 * s)
    p.close()
    return p


def head(c, x, y, s=1.0, t=0.0, a=1.0, buzz=0.0, brain_glow=0.3, warm=0.0, sparks=0.0):
    """hologram head in profile with the brain inside. buzz 0..1 adds coral pulses (tension)."""
    c.save()
    c.translate(x, y)
    pth = head_path(s)
    c.drawPath(pth, P(mix(ACC, WARN, warm), 0.12 * a, blur=16 * s))
    c.drawPath(pth, P(shader=lin(0, -220 * s, 0, 230 * s, [(mix('#9fe8e0', '#e8c9a0', warm), 0.16 * a), ('#4fb3ab', 0.06 * a)])))
    c.drawPath(pth, P(mix('#b6fff4', '#ffd9c2', warm), 0.7 * a, stroke=max(2.5, 3 * s)))
    c.restore()
    brain(c, x - 5 * s, y - 50 * s, 250 * s, t, glow=brain_glow, sparks=sparks, a=a)
    if buzz > 0:
        cx_, cy_ = x + 20 * s, y - 120 * s
        for i in range(3):
            ph = (t * 1.3 + i / 3) % 1.0
            c.drawCircle(cx_, cy_, (40 + ph * 150) * s, P(WARN, buzz * a * 0.8 * (1 - ph), stroke=6 * s))


def card(c, x0, y0, x1, y1, a=1.0, color=None, fill_='#04100f'):
    rrect(c, x0, y0, x1, y1, 24, P(fill_, 0.88 * a))
    rrect(c, x0, y0, x1, y1, 24, P(color or ACC, a, stroke=4))


# ---------------- props (plain, no logos or wording) ----------------
def time_card(c, tag_, x, y, s=1.0, k=1.0, a=1.0):
    """day_card for tags that start with a number ("2 HOURS"): the number big, the unit in the header."""
    words = tag_.split(' ', 1)
    if not words[0].isdigit():
        day_card(c, tag_, x, y, s, k, a=a)
        return
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * k, s * k)
    rrect(c, -230, -200, 230, 200, 30, P('#000000', 0.35 * a, blur=18))
    rrect(c, -220, -190, 220, 190, 28, P('#eef6f5', a))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-220, -190, 220, 190), 28, 28), doAntiAlias=True)
    c.drawRect(skia.Rect(-220, -190, 220, -100), P(ACC, a))
    c.restore()
    for xx in (-120, 120):
        rrect(c, xx - 12, -214, xx + 12, -160, 10, P('#2a3a3d', a))
    text(c, words[1], 0, -128, 52, 'black', '#05140c', a)
    text(c, words[0], 0, 120, 230, 'anton', '#0b1c1f', a)
    c.restore()


def hand_pos(x, y, h, a1, a2, flip=True):
    """where person()'s right hand ends up (screen coordinates) for arm angles a1, a2."""
    k = h / 300.0
    x1 = 64 * 0.36 + math.sin(math.radians(a1)) * 50
    y1 = -212 + math.cos(math.radians(a1)) * 50
    x2 = x1 + math.sin(math.radians(a2)) * 48
    y2 = y1 + math.cos(math.radians(a2)) * 48
    return x + (-x2 if flip else x2) * k, y + y2 * k


def vape_x(c, x, y, s, t, k=1.0, a=1.0, rot=0.0):
    """the plain vape with a coral 'no' cross over it (k = cross progress)."""
    vape(c, x, y, s, rot, a * 0.9)
    cross(c, x, y - 20 * s, 230 * s, k, WARN, a, width=20 * s)


def cable(c, x, y, s=1.0, a=1.0, t=0.0, plug=True):
    """a coiled charging cable lying flat, (x, y) = centre of the coil; nothing plugged into it."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i in range(3):
        c.drawOval(skia.Rect(-90 + i * 8, -28 + i * 4, 90 - i * 6, 24 - i * 2), P('#d9dde2', a, stroke=7))
    q = skia.Path()
    q.moveTo(80, 0)
    q.cubicTo(140, -10, 160, 30, 210, 22)
    c.drawPath(q, P('#d9dde2', a, stroke=7))
    if plug:
        rrect(c, 206, 10, 250, 34, 6, P('#cfd6d9', a))
        rrect(c, 248, 16, 264, 28, 2, P('#9aa5aa', a))
    c.restore()


def nightstand(c, x, y, s=1.0, a=1.0, t=0.0, lamp=0.0, cable_=True, glass_=False, water=0.7):
    """small bedside table, (x, y) = floor centre. lamp 0..1 = lamp glow; cable_ = the empty charger cable on top."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -170, -300, 170, 0, 14, P('#3a2a20', a))
    rrect(c, -190, -320, 190, -290, 10, P('#4a3628', a))
    rrect(c, -140, -250, 140, -160, 8, P('#2e2119', a))
    c.drawCircle(0, -205, 10, P('#c9a06a', a))
    # lamp
    rrect(c, -150, -330, -100, -322, 4, P('#6a5a50', a))
    c.drawLine(-125, -330, -125, -430, P('#6a5a50', a, stroke=8))
    c.drawPath(skia.Path.Polygon([(-185, -420), (-65, -420), (-90, -500), (-160, -500)], True), P(mix('#5a5048', '#ffd9a0', lamp), a))
    if lamp > 0:
        c.drawCircle(-125, -440, 180, P('#ffd9a0', 0.16 * lamp * a, blur=60))
    if cable_:
        cable(c, 40, -336, 0.55, a, t)
    if glass_:
        glass(c, 60, -322, 0.45, water, a, WATER)
    c.restore()


def hand(c, x, y, s=1.0, rot=0.0, a=1.0, sleeve='#4b6a76'):
    """an arm reaching in from the left: (x, y) = fingertips."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -700, -46, -120, 46, 40, P(sleeve, a))
    rrect(c, -150, -38, -10, 38, 34, P('#b9c1cd', a))
    for j in range(4):
        rrect(c, -40, -36 + j * 19, 20, -20 + j * 19, 8, P('#c9d0da', a))
    rrect(c, -110, -58, -60, -30, 12, P('#c9d0da', a))
    c.restore()


def trash(c, x, y, s=1.0, a=1.0):
    """plain trash can, (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(skia.Path.Polygon([(-110, -260), (110, -260), (90, 0), (-90, 0)], True), P('#5d6b78', a))
    for j in range(4):
        xx = -60 + j * 40
        c.drawLine(xx, -230, xx * 0.85, -30, P('#465260', a, stroke=8))
    rrect(c, -130, -290, 130, -258, 10, P('#6f7d8a', a))
    c.restore()


def desk(c, x, floor, a=1.0, t=0.0, glow=1.0):
    """desk with a plain laptop, (x, floor) = floor centre."""
    rrect(c, x - 300, floor - 330, x + 300, floor - 300, 8, P('#4a3628', a))
    c.drawLine(x - 270, floor - 300, x - 270, floor, P('#3a2a20', a, stroke=16))
    c.drawLine(x + 270, floor - 300, x + 270, floor, P('#3a2a20', a, stroke=16))
    c.save()
    c.translate(x + 40, floor - 330)
    c.drawPath(skia.Path.Polygon([(-150, 0), (150, 0), (130, -10), (-130, -10)], True), P('#9aa5aa', a))
    c.drawPath(skia.Path.Polygon([(-120, -10), (120, -10), (140, -190), (-100, -190)], True), P('#7d878c', a))
    c.drawPath(skia.Path.Polygon([(-108, -22), (110, -22), (126, -178), (-90, -178)], True), P(mix('#0e1820', '#2a6f8a', glow), a))
    c.restore()


def string_lights(c, t, y=120, a=1.0):
    cols = [GOLD, '#ff9ec0', SKY, ACC, '#ffb86b']
    p = skia.Path()
    p.moveTo(0, y)
    for k in range(9):
        p.quadTo(k * 240 + 120, y + 70, (k + 1) * 240, y)
    c.drawPath(p, P('#2a3a40', a, stroke=4))
    for k in range(40):
        u = k / 39.0
        xx = u * W
        seg = (xx % 240) / 240.0
        yy = y + 70 * 4 * seg * (1 - seg) * 0.5 + 6
        colr = cols[k % len(cols)]
        tw_ = 0.6 + 0.4 * math.sin(t * 3 + k)
        c.drawCircle(xx, yy, 22, P(colr, 0.22 * a * tw_, blur=10))
        c.drawCircle(xx, yy, 8, P(colr, a))


def party_bg(c, t):
    vgrad(c, ['#120f24', '#0b1022', '#070912'], [0, 0.6, 1])
    c.drawRect(skia.Rect(0, 820, W, H), P('#06070d'))
    string_lights(c, t, 150)
    for i, (x, h) in enumerate(((220, 300), (420, 280), (1500, 310), (1720, 290))):
        person(c, x, 830 + 6 * math.sin(t * 2 + i), h, pose=pose_walk(t * 0.4 + i, amp=0.25), alpha=0.25)


def tv(c, x, y, s, t, a=1.0):
    """plain TV, centre (x, y), playing abstract shapes."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(0, 0, 360, P(SKY, 0.10 * a, blur=80))
    rrect(c, -330, -200, 330, 200, 16, P('#10161c', a))
    c.save()
    c.clipRect(skia.Rect(-310, -180, 310, 180))
    c.drawRect(skia.Rect(-310, -180, 310, 180), P(shader=lin(-310, -180, 310, 180, [('#1d3a6a', a), ('#5a3a7a', a)])))
    for i in range(5):
        xx = -280 + ((t * 40 + i * 140) % 620)
        c.drawCircle(xx, -40 + 60 * math.sin(t + i), 40 + 10 * i, P(['#ffb86b', SKY, '#ff9ec0', GOLD, ACC][i], 0.55 * a))
    c.drawRect(skia.Rect(-310, 100, 310, 180), P('#0b1a2a', 0.9 * a))
    c.restore()
    c.drawLine(0, 200, 0, 240, P('#10161c', a, stroke=16))
    rrect(c, -90, 236, 90, 252, 6, P('#10161c', a))
    c.restore()


def monitor(c, x, y, s, t, a=1.0, scan=0.0, rows=7):
    """plain screen with an email-like page; scan = which pass of the reading bar (0..3)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -330, -220, 330, 200, 18, P('#10161c', a))
    rrect(c, -310, -200, 310, 180, 10, P('#e9eef1', a))
    rrect(c, -310, -200, 310, -150, 10, P('#c6d1d6', a))
    for j in range(rows):
        w = 520 if j % 3 else 380
        rrect(c, -270, -110 + j * 40, -270 + w, -92 + j * 40, 8, P('#9aa8ae', a))
    if scan > 0:
        f = scan % 1.0
        yy = -110 + f * rows * 40
        c.drawRect(skia.Rect(-290, yy - 8, 290, yy + 24), P(GOLD, 0.35 * a))
    c.drawLine(0, 200, 0, 240, P('#10161c', a, stroke=16))
    rrect(c, -100, 236, 100, 252, 6, P('#10161c', a))
    c.restore()


def storm(c, x, y, s, t, a=1.0, rain=True):
    """a dark rain cloud (a bad day)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if rain:
        for i in range(14):
            xx = -160 + i * 25
            ph = (t * 1.6 + i * 0.37) % 1.0
            c.drawLine(xx - ph * 20, 40 + ph * 220, xx - ph * 20 - 10, 70 + ph * 220, P('#8fb3d9', 0.6 * a * (1 - ph), stroke=4))
    for (bx, by, r) in ((-110, 0, 80), (-20, -50, 110), (100, -10, 90), (20, 20, 90)):
        c.drawCircle(bx, by, r, P('#3a4452', a))
    c.drawCircle(-30, -70, 70, P('#4a5462', a))
    c.restore()


def doc(c, x, y, s=1.0, a=1.0, color='#e9f3f5'):
    """small document icon, centre (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(skia.Path.Polygon([(-30, -40), (16, -40), (30, -26), (30, 40), (-30, 40)], True), P(color, a))
    for j in range(4):
        rrect(c, -20, -20 + j * 14, 20 - (j % 2) * 10, -14 + j * 14, 2, P('#8a979b', a))
    c.restore()


def chat(c, x, y, s, t, msgs, a=1.0, glow=1.0):
    """plain phone with a short chat: msgs = [(text, side 'L' incoming from Maya / 'R' outgoing, k pop 0..1), ...]."""
    def scr(cc, x0, y0, x1, y1):
        cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#0e1a22'))
        cc.drawCircle(x0 + 44, y0 + 44, 22, P(MAYA))
        text(cc, 'MAYA', x0 + 76, y0 + 54, 26, 'black', INK, 1.0, align='left')
        cc.drawLine(x0, y0 + 84, x1, y0 + 84, P('#ffffff', 0.12, stroke=2))
        yy = y0 + 130
        for (msg, side, k) in msgs:
            if k <= 0:
                continue
            lines = wrap(msg, 26, 150, 'black')
            hgt = 22 + 30 * len(lines)
            ww = max(tw(l_, 26, 'black') for l_ in lines) + 28
            sc = back(clamp(k))
            bx = x0 + 12 if side == 'L' else x1 - 12 - ww
            cc.save()
            cc.translate(bx + (0 if side == 'L' else ww), yy)
            cc.scale(sc, sc)
            cc.translate(-(0 if side == 'L' else ww), 0)
            rrect(cc, 0, 0, ww, hgt, 16, P(MAYA if side == 'L' else ACC))
            for j, l_ in enumerate(lines):
                text(cc, l_, 14, 32 + j * 30, 26, 'black', '#0b1020', 1.0, align='left')
            cc.restore()
            yy += hgt + 16
    phone(c, x, y, s, t, glow, a, screen=scr)


def nic_molecule(c, x, y, r, a=1.0, color=NIC):
    """schematic nicotine molecule: a hexagon joined to a pentagon (no real structure implied)."""
    hx = skia.Path.Polygon([(x + r * math.cos(math.radians(60 * j + 30)), y + r * math.sin(math.radians(60 * j + 30)))
                            for j in range(6)], True)
    c.drawPath(hx, P(color, a))
    c.drawPath(hx, P('#ffffff', 0.45 * a, stroke=3))
    px = x + r * 1.75
    pt = skia.Path.Polygon([(px + r * 0.8 * math.cos(math.radians(72 * j + 180)), y + r * 0.8 * math.sin(math.radians(72 * j + 180)))
                            for j in range(5)], True)
    c.drawPath(pt, P(color, a))
    c.drawPath(pt, P('#ffffff', 0.45 * a, stroke=3))


def receptors(c, x0, x1, y, t, n=8, extra=0.0, dock=0.0, a=1.0, lit=0.0, want=0.0):
    """schematic brain-cell surface with n Y-shaped nicotine receptors plus up to n/4 extra ones (coral, grown while
    using nicotine; extra 0..1 = how many are there). dock = share with a nicotine molecule on top. want 0..1 = empty
    receptors pulse coral (cravings)."""
    rrect(c, x0, y, x1, y + 80, 20, P(shader=lin(0, y, 0, y + 80, [('#2f6f73', a), ('#173a3d', a)])))
    ne = max(1, n // 4)
    slots = []
    for i in range(n + ne):
        slots.append(('base', i))
    # place extras between base receptors
    order = []
    ei = 0
    for i in range(n):
        order.append(('b', i))
        if i % 4 == 1 and ei < ne:
            order.append(('e', ei))
            ei += 1
    vs = [1.0 if kind == 'b' else clamp(extra * ne - i) for (kind, i) in order]
    wts = [1.0 if kind == 'b' else v_ for (kind, _), v_ in zip(order, vs)]
    step = (x1 - x0) / sum(wts)
    acc_ = 0.0
    for j, (kind, i) in enumerate(order):
        sx = x0 + step * (acc_ + wts[j] / 2)
        acc_ += wts[j]
        v = vs[j]
        if kind == 'e' and 0.02 < v < 0.98 and False:
            pp = P('#9fb7b9', 0.25 * a, stroke=3)
            pp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
            c.drawLine(sx, y, sx, y - 70, pp)
        if v <= 0.02:
            continue
        hgt = 90 * v
        base_col = REC if kind == 'b' else WARN
        pulse = want * (0.5 + 0.5 * math.sin(t * 6 + j))
        col_ = mix(base_col, WARN, pulse * 0.7)
        if lit > 0:
            c.drawCircle(sx, y - hgt, 46, P(base_col, 0.25 * lit * a * v, blur=18))
        if pulse > 0:
            c.drawCircle(sx, y - hgt, 30 + 14 * pulse, P(WARN, 0.25 * pulse * a * v, blur=12))
        c.drawLine(sx, y + 4, sx, y - hgt * 0.55, P(col_, a * v, stroke=12))
        c.drawLine(sx, y - hgt * 0.55, sx - 30 * v, y - hgt, P(col_, a * v, stroke=11))
        c.drawLine(sx, y - hgt * 0.55, sx + 30 * v, y - hgt, P(col_, a * v, stroke=11))
        if dock > 0 and v > 0.9 and j < dock * len(order):
            kd = clamp(dock * len(order) - j)
            my = lerp(y - 260 - 30 * (j % 3), y - hgt - 8, eio(kd))
            nic_molecule(c, sx - 14, my, 18, a * clamp(kd * 3))


# ---------------- schematic curves ----------------
def wd_f(d):
    """typical withdrawal intensity (schematic): rises over days 1-3, peaks around day 3, eases over the first month."""
    p = 3.0
    if d <= 0:
        return 0.0
    return (d / p) ** 1.6 * math.exp(1.6 * (1 - d / p))


def curve(c, f, x0, y0, x1, y1, days, k=1.0, a=1.0, color=WARN, start=0.0, width=6, color2=None, split=None):
    dk = lerp(start, days, clamp(k))
    pts = []
    d = start
    while d <= dk:
        pts.append((d, x0 + d / days * (x1 - x0), y1 - f(d) * (y1 - y0)))
        d += days / 400.0
    if len(pts) < 2:
        return
    segs = [(pts, color)]
    if color2 and split is not None:
        segs = [([p_ for p_ in pts if p_[0] <= split], color), ([p_ for p_ in pts if p_[0] >= split], color2)]
    for seg, colr in segs:
        if len(seg) < 2:
            continue
        p = skia.Path()
        p.moveTo(seg[0][1], seg[0][2])
        for (_, xx, yy) in seg[1:]:
            p.lineTo(xx, yy)
        c.drawPath(p, P(colr, 0.25 * a, stroke=width * 2.4, blur=6))
        c.drawPath(p, P(colr, a, stroke=width))


def axis(c, x0, x1, y, days, marks, a=1.0, hi=None):
    """x axis with labels at the given days: marks = [(day, label), ...]."""
    c.drawLine(x0, y, x1, y, P('#ffffff', 0.35 * a, stroke=3))
    for d, lab in marks:
        xx = x0 + d / days * (x1 - x0)
        c.drawLine(xx, y, xx, y + 12, P('#ffffff', 0.35 * a, stroke=2))
        text(c, lab, xx, y + 48, 28, 'black', INK if hi == d else DIM, a)


def big(c, s, x, y, size, color, st, t0, a=1.0, box=True):
    """punch title that slams in at t0 (shot time)."""
    if THUMB or st < t0:
        return
    k = ap(st, t0, 0.2)
    sc_ = lerp(1.5, 1.0, ap(st, t0, 0.25))
    c.save()
    c.translate(x, y)
    c.scale(sc_, sc_)
    if box:
        w = tw(s, size, 'anton')
        rrect(c, -w / 2 - 40, -size * 0.95, w / 2 + 40, size * 0.3, 26, P('#04100f', 0.85 * k * a))
    text(c, s, 0, 0, size, 'anton', color, k * a, shadow=0.4)
    c.restore()


def night_reach(c, t, st, reach_t0=0.3, k_cam=1.0, lamp=0.0, empty_tag=None, a_tag=0.0):
    """the nightstand at night with the empty charger cable; an arm reaches in from the left and finds nothing."""
    room_bg(c, t, 0.0, 1.0)
    window(c, 1260, 150, 1640, 470, ('#070c1e', '#141c38'), moon_=True)
    c.save()
    cam(c, 900, 600, lerp(1.0, 1.12, eio(clamp(st / 5.0))) * k_cam)
    rrect(c, -100, 640, 640, 840, 30, P('#2c3e63'))
    rrect(c, -100, 600, 640, 660, 24, P('#d9dfeb', 0.8))
    nightstand(c, 920, 840, 1.0, 1.0, t, lamp=lamp)
    u = eio(clamp((st - reach_t0) / 1.6))
    wob = 6 * math.sin(t * 3) * u
    hand(c, lerp(420, 860, u), lerp(560, 490, u) + wob, 0.8, lerp(-24, -10, u), 1.0)
    c.restore()
    if empty_tag:
        tag(c, empty_tag, 1240, 700, 50, a_tag, WARN)
    vignette(c, 0.6)



# ---------------- video 6 props (plain, no logos or wording) ----------------
def alarm(c, x, y, s=1.0, txt='6:47', a=1.0, lit=1.0, color=None, ring=0.0, t=0.0):
    """plain digital alarm clock, (x, y) = bottom centre."""
    color = color or ACC
    if a <= 0:
        return
    c.save()
    jig = math.sin(t * 60) * 4 * ring
    c.translate(x + jig, y)
    c.scale(s, s)
    if lit > 0:
        c.drawCircle(0, -70, 220, P(color, 0.10 * lit * a, blur=60))
    rrect(c, -150, -150, 150, 0, 26, P('#1c2328', a))
    rrect(c, -130, -132, 130, -18, 16, P('#05090b', a))
    text(c, txt, 0, -44, 96, 'anton', mix('#203030', color, lit), a)
    rrect(c, -130, -4, -100, 12, 4, P('#1c2328', a))
    rrect(c, 100, -4, 130, 12, 4, P('#1c2328', a))
    if ring > 0:
        for i in range(3):
            ph = (t * 2 + i / 3) % 1.0
            c.drawCircle(0, -75, 160 + ph * 140, P(WARN, ring * a * 0.6 * (1 - ph), stroke=6))
    c.restore()


def feed(t, speed=60):
    """a phone screen of generic, logo-free feed cards scrolling up."""
    def scr(cc, x0, y0, x1, y1):
        cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#0e1a22'))
        off = (t * speed) % 150
        for i in range(-1, 5):
            yy = y0 + 20 + i * 150 - off
            rrect(cc, x0 + 14, yy, x1 - 14, yy + 96, 12, P(['#2f5d7a', '#5a3a7a', '#7a5a2f', '#2f7a5d'][i % 4]))
            rrect(cc, x0 + 14, yy + 104, x1 - 60, yy + 120, 6, P('#4a5a66'))
    return scr


def sleeper(c, x, y, s=1.0, t=0.0, glow=0.0, a=1.0, awake=0.0, book=0.0, tired=0.0):
    """someone in bed seen from the side, (x, y) = floor centre of the bed. glow = phone light on the face."""
    bed(c, x, y, s, a)
    hx, hy = x - 215 * s, y - 195 * s
    breathe = math.sin(t * 1.3) * 4 * s * (1 - awake)
    if glow > 0:
        c.drawCircle(hx + 40 * s, hy - 30 * s, 220 * s, P('#7fd6ff', 0.22 * glow * a, blur=70 * s))
    c.drawCircle(hx, hy - awake * 30 * s, 46 * s, P(mix('#b9c1cd', '#9fd8ff', 0.5 * glow), a))
    rrect(c, x - 170 * s, y - 205 * s + breathe - awake * 20 * s, x + 290 * s, y - 120 * s, 40 * s, P('#4a6a8e', a))
    if glow > 0:
        c.save()
        c.translate(hx + 90 * s, hy - 120 * s)
        c.rotate(-20)
        phone(c, 0, 0, 0.32 * s, t, glow, a, screen=feed(t))
        c.restore()
    if book > 0:
        c.save()
        c.translate(hx + 110 * s, hy - 80 * s)
        c.rotate(-15)
        c.drawPath(skia.Path.Polygon([(-70 * s, -50 * s), (0, -40 * s), (70 * s, -50 * s), (70 * s, 50 * s), (0, 60 * s), (-70 * s, 50 * s)], True), P('#e9f3f5', book * a))
        c.drawLine(0, -40 * s, 0, 60 * s, P('#9aa5aa', book * a, stroke=3 * s))
        c.restore()
    if tired > 0:
        c.drawCircle(hx, hy, 70 * s, P(SMOKE, 0.25 * tired * a, blur=20 * s))


def bedroom(c, t, st, glow=0.0, clock_txt=None, clock_lit=1.0, zoom=(1.0, 1.08), awake=0.0, book=0.0, lamp=0.0,
            moon_=True, morning=0.0, ring=0.0, tired=0.0, fx=960, fy=600):
    room_bg(c, t, 0.15 * morning, 1.0 - morning)
    window(c, 1300, 150, 1680, 470, (mix('#070c1e', '#ffcf8a', morning), mix('#141c38', '#ffe7c4', morning)),
           moon_=moon_ and morning < 0.5, sun_=morning >= 0.5, t=t)
    c.save()
    cam(c, fx, fy, lerp(zoom[0], zoom[1], eio(clamp(st / 5.0))))
    sleeper(c, 760, 860, 1.25, t, glow=glow, awake=awake, book=book, tired=tired)
    nightstand(c, 1330, 860, 0.9, 1.0, t, lamp=lamp, cable_=False)
    if clock_txt:
        alarm(c, 1360, 860 - 0.9 * 320, 0.55, clock_txt, 1.0, clock_lit, ring=ring, t=t)
    c.restore()
    if morning < 0.5:
        c.drawRect(skia.Rect(0, 0, W, H), P('#020410', 0.25 * (1 - glow)))
    vignette(c, 0.6)


def kitchen(c, t, st, glow=0.0, msg=0.0, place=1.0, zoom=(1.0, 1.1)):
    """the kitchen counter at night with the phone lying on it."""
    room_bg(c, t, 0.25, 0.8)
    rrect(c, 300, 110, 760, 480, 12, P('#14262c'))          # cupboard
    rrect(c, 1180, 110, 1640, 480, 12, P('#14262c'))
    c.drawLine(530, 110, 530, 480, P('#0a171b', 1.0, stroke=6))
    c.drawLine(1410, 110, 1410, 480, P('#0a171b', 1.0, stroke=6))
    c.save()
    cam(c, 960, 640, lerp(zoom[0], zoom[1], eio(clamp(st / 5.0))))
    rrect(c, 80, 640, 1840, 700, 10, P('#5a4a3c'))
    c.drawRect(skia.Rect(100, 700, 1820, 1080), P('#2a221c'))
    py = lerp(420, 612, eout(clamp(place)))
    c.save()
    c.translate(960, py)
    c.scale(1, 0.32)
    phone(c, 0, 0, 0.9, t, glow, 1.0)
    c.restore()
    if msg > 0:
        bubble(c, 1060, 470, 320, 90, back(clamp(msg)), MAYA, tail=-1, label_='you up??', size=36)
    c.restore()
    vignette(c, 0.6)


def body_clock(c, x, y, r, shift=0.0, a=1.0, t=0.0):
    """a clock face: the ghost hand at 10 o'clock and the real hand pushed later by `shift` hours."""
    c.drawCircle(x, y, r * 1.3, P(SKY, 0.08 * a, blur=r * 0.5))
    c.drawCircle(x, y, r, P('#0b1c1f', 0.92 * a))
    c.drawCircle(x, y, r, P(INK, a, stroke=r * 0.05))
    for i in range(12):
        ang = i * math.pi / 6
        c.drawLine(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8, x + math.sin(ang) * r * 0.92,
                   y - math.cos(ang) * r * 0.92, P(INK, a, stroke=r * 0.035))
    base = 10 / 12 * 2 * math.pi
    c.drawLine(x, y, x + math.sin(base) * r * 0.62, y - math.cos(base) * r * 0.62, P(INK, 0.35 * a, stroke=r * 0.07))
    if shift > 0:
        arc = skia.Path()
        arc.addArc(skia.Rect(x - r * 0.75, y - r * 0.75, x + r * 0.75, y + r * 0.75), math.degrees(base) - 90,
                   math.degrees(shift / 12 * 2 * math.pi))
        c.drawPath(arc, P(WARN, a, stroke=r * 0.06))
    ang = base + shift / 12 * 2 * math.pi
    c.drawLine(x, y, x + math.sin(ang) * r * 0.62, y - math.cos(ang) * r * 0.62, P(WARN if shift > 0 else INK, a, stroke=r * 0.08))
    c.drawCircle(x, y, r * 0.07, P(INK, a))


def mel_dots(c, x, y, t, k=1.0, a=1.0, block=0.0, n=26, spread=420):
    """melatonin as soft lavender dots drifting out from (x, y); block 0..1 fades them out."""
    for i in range(n):
        ph = (t * 0.25 + i / n) % 1.0
        ang = i * 2.399
        rr = 40 + ph * spread
        px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr * 0.7 - ph * 60
        al = k * a * (1 - ph) * (1 - block)
        c.drawCircle(px, py, 10 + 6 * (i % 3), P('#c8b6ff', 0.75 * al))
        c.drawCircle(px, py, 26, P('#c8b6ff', 0.15 * al, blur=10))


def rays(c, x, y, t, k=1.0, a=1.0, n=9, L=700):
    """blue light rays from a screen."""
    for i in range(n):
        ang = -0.6 + i * 1.2 / (n - 1)
        ph = (t * 0.8 + i * 0.13) % 1.0
        x1, y1 = x + math.cos(ang) * L * k, y + math.sin(ang) * L * k
        c.drawLine(x, y, x1, y1, P('#7fd6ff', 0.22 * a * k, stroke=14))
        c.drawCircle(x + math.cos(ang) * L * ph * k, y + math.sin(ang) * L * ph * k, 8, P('#bfeaff', 0.7 * a * k))


def book_icon(c, x, y, s=1.0, a=1.0, color='#e9f3f5'):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(skia.Path.Polygon([(-110, -70), (0, -55), (110, -70), (110, 80), (0, 95), (-110, 80)], True), P(color, a))
    c.drawLine(0, -55, 0, 95, P('#8a979b', a, stroke=5))
    for j in range(4):
        c.drawLine(-90, -30 + j * 26, -20, -22 + j * 26, P('#8a979b', a, stroke=4))
        c.drawLine(20, -22 + j * 26, 90, -30 + j * 26, P('#8a979b', a, stroke=4))
    c.restore()


def journal_icon(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -80, -105, 80, 105, 12, P('#c9a06a', a))
    rrect(c, -64, -90, 70, 90, 8, P('#f3ead8', a))
    for j in range(5):
        c.drawLine(-48, -60 + j * 30, 52, -60 + j * 30, P('#b9ae98', a, stroke=4))
    c.drawLine(40, 60, 110, -40, P('#3d5560', a, stroke=12))
    c.restore()


def shower_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawLine(-80, -120, -80, -60, P('#9aa5aa', a, stroke=12))
    c.drawLine(-80, -120, 10, -120, P('#9aa5aa', a, stroke=12))
    c.drawPath(skia.Path.Polygon([(-20, -110), (60, -110), (80, -80), (-40, -80)], True), P('#cfd6d9', a))
    for i in range(9):
        ph = (t * 1.5 + i * 0.29) % 1.0
        xx = -30 + i * 12 + ph * 20
        c.drawLine(xx, -70 + ph * 160, xx + 4, -50 + ph * 160, P(WATER, a * (1 - ph), stroke=5))
    c.restore()


def footprints(c, x0, x1, y, k, a=1.0, n=10):
    for i in range(n):
        if i / n > k:
            break
        x = lerp(x0, x1, i / (n - 1))
        yy = y + (14 if i % 2 else -14)
        c.drawOval(skia.Rect(x - 18, yy - 10, x + 18, yy + 10), P(DIM, 0.6 * a))


def streak(c, x0, x1, y, n, t, slip=None, k_slip=0.0, lit=1.0, a=1.0, after=0.0, gray=()):
    """one dot per night; slip = index of the slip night (coral); after 0..1 = nights after it light up again."""
    step = (x1 - x0) / (n - 1)
    c.drawLine(x0, y, x1, y, P('#ffffff', 0.15 * a, stroke=6))
    for i in range(n):
        x = x0 + i * step
        if slip is not None and i == slip:
            colr = mix(ACC, WARN, k_slip)
            r = 18 + 8 * k_slip
        elif slip is not None and i > slip:
            colr = ACC if (i - slip) <= after * (n - 1 - slip) else '#2a3a40'
            r = 14
        else:
            colr = (ACC if i not in gray else '#5d6b78') if i <= lit * (n - 1) else '#2a3a40'
            r = 14
        c.drawCircle(x, y, r, P(colr, a))


def habit_f(d):
    """automaticity rising toward a plateau (schematic of the UCL curves)."""
    return 1 - math.exp(-d / 22.0)


def guess_ring(c, x, y, st, t0, dur, a=1.0):
    k = clamp((st - t0) / max(dur, 0.1))
    ring(c, x, y, 120, 1 - k, '', GOLD, a * ap(st, t0 - 0.2), width=22, value='')
    text(c, '?', x, y + 52, 150, 'anton', GOLD, a * ap(st, t0 - 0.2))


def side_table(c, x, top, floor=860, a=1.0):
    rrect(c, x - 110, top, x + 110, top + 18, 6, P('#5a4a3c', a))
    for dx in (-90, 90):
        c.drawLine(x + dx, top + 18, x + dx, floor, P('#3d322a', a, stroke=10))


def can_icon(c, x, y, s=1.0, a=1.0):
    """a plain energy-drink-style can with no label or logo."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -70, -150, 70, 150, 26, P('#6c7a86', a))
    rrect(c, -70, -150, 70, -120, 14, P('#aab4bc', a))
    rrect(c, -70, 120, 70, 150, 14, P('#aab4bc', a))
    c.drawRect(skia.Rect(-70, -40, 70, 40), P(ACC, 0.7 * a))
    c.restore()


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # screens at night pushed body clocks back over an hour
        bg(c, t, k=0.2)
        sh = lerp(0, 1.2, eio(clamp((st - 0.8) / 1.6)))
        body_clock(c, 720, 520, 260, sh, 1.0, t)
        phone(c, 1320, 520, 0.9, t, 1.0, ap(st, 0.1), screen=feed(t))
        rays(c, 1320, 520, t, ap(st, 0.3), 0.5, L=500)
        tag(c, 'BODY CLOCK', 720, 860, 48, ap(st, 0.4), SKY)
        big(c, '1+ HOUR LATER', 720, 200, 90, WARN, st, 2.4)
        vignette(c, 0.5)

    def B(c, t, st):     # 1:47 AM, still scrolling
        bedroom(c, t, st, glow=1.0, zoom=(1.05, 1.2), fx=700, fy=560)
        big(c, '1:47 AM', 960, 300, 120, INK, st, 0.2)

    def Cc(c, t, st):    # which night is hardest, what do you get back
        bg(c, t)
        timeline(c, 220, 1700, 380, TAGS, lerp(0, 6, eio(clamp(st / 2.4))), 1.0, size=26)
        title(c, 'WHICH NIGHT IS HARDEST?', 960, 640, 96, INK, ap(st, 0.2))
        title(c, 'WHAT DO YOU GET BACK?', 960, 780, 80, ACC, ap(st, 1.4))
        vignette(c, 0.5)

    def D(c, t, st):     # alarm in five hours
        room_bg(c, t, 0.0, 1.0)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.15, eio(clamp(st / 2.0))))
        alarm(c, 960, 760, 1.5, '6:47', 1.0, 1.0, color=WARN)
        c.restore()
        tag(c, 'IN 5 HOURS', 960, 250, 60, ap(st, 0.3), WARN)
        vignette(c, 0.6)

    def E(c, t, st):     # every day starts exhausted
        room_bg(c, t, 0.3, 0.0)
        window(c, 1280, 150, 1660, 470, ('#9fb6c8', '#d9e4ea'))
        c.save()
        cam(c, 760, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        person(c, 760, 860, 400, pose=POSE_HEAD_DOWN)
        side_table(c, 990, 700)
        cup(c, 990, 700, 0.6, t, 1.0)
        c.restore()
        c.drawRect(skia.Rect(0, 0, W, H), P(SMOKE, 0.18))
        big(c, 'EXHAUSTED', 960, 230, 120, WARN, st, 0.5)
        vignette(c, 0.55)

    def F(c, t, st):     # tonight the phone sleeps in the kitchen
        kitchen(c, t, st, glow=0.4, place=clamp(st / 1.2))
        tag(c, 'THE PHONE SLEEPS HERE', 960, 260, 56, ap(st, 1.3), ACC)

    def G(c, t, st):     # one number decides whether this sticks
        bg(c, t, k=0.3)
        day_card(c, 'DAY ??', 960, 520, 1.0, back(ap(st, 0.2, 0.5)))
        title(c, 'ONE NUMBER', 960, 860, 90, GOLD, ap(st, 0.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # this is what happens when you quit, day by day
        bg(c, t)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.05, eio(clamp(st / 2.5))))
        bed(c, 960, 860, 0.9, 1.0)
        phone(c, 960, 560, 0.55, t, 0.6, 1.0)
        cross(c, 960, 560, 200, ap(st, 0.4, 0.5), WARN, 1.0, width=22)
        c.restore()
        title(c, 'NIGHT BY NIGHT', 960, 220, 100, INK, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: NIGHT 1 =======================
def reach_alarm(c, t, st, a_tag=0.0, txt=None):
    room_bg(c, t, 0.0, 1.0)
    window(c, 1260, 150, 1640, 470, ('#070c1e', '#141c38'), moon_=True)
    c.save()
    cam(c, 900, 600, lerp(1.0, 1.12, eio(clamp(st / 5.0))))
    rrect(c, -100, 640, 640, 840, 30, P('#2c3e63'))
    rrect(c, -100, 600, 640, 660, 24, P('#d9dfeb', 0.8))
    nightstand(c, 920, 840, 1.0, 1.0, t, cable_=False)
    alarm(c, 990, 520, 0.5, '11:08', 1.0, 0.9)
    u = eio(clamp((st - 0.3) / 1.6))
    hand(c, lerp(420, 840, u), lerp(560, 500, u) + 6 * math.sin(t * 3) * u, 0.8, lerp(-24, -10, u), 1.0)
    c.restore()
    if txt:
        tag(c, txt, 560, 300, 54, a_tag, WARN)
    vignette(c, 0.6)


def scene_c1(C):
    def A(c, t, st):     # your hand still reaches
        reach_alarm(c, t, st)

    def B(c, t, st):     # the nightstand: nothing there
        reach_alarm(c, t, st + 2.0, ap(st, 0.2), 'NOTHING THERE')

    def Cc(c, t, st):    # just a cheap alarm clock
        room_bg(c, t, 0.0, 1.0)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.12, eio(clamp(st / 3.0))))
        nightstand(c, 960, 1000, 1.6, 1.0, t, cable_=False)
        alarm(c, 1040, 1000 - 1.6 * 320, 0.9, '11:09', 1.0, 1.0)
        c.restore()
        tag(c, 'A CHEAP ALARM CLOCK', 1560, 560, 54, ap(st, 0.4), ACC)
        vignette(c, 0.6)

    def D(c, t, st):     # you're not weird / 87% sleep with their phone in the bedroom
        bg(c, t)
        hi = int(round(87 * ap(st, C.L(4) - C.cut(3) + 0.6, 2.0)))
        people(c, 640, 560, 10, 10, 87, 1.0 if st > C.L(4) - C.cut(3) else 0.0, WARN, s=2.0, gapx=60, gapy=62)
        if st > C.L(4) - C.cut(3):
            counter(c, '%d%%' % hi, 1400, 560, 230, WARN, 1.0)
            label(c, 'SLEEP WITH THEIR PHONE', 1400, 650, 40, INK, ap(st, C.L(4) - C.cut(3) + 0.8))
            label(c, 'IN THE BEDROOM', 1400, 700, 40, INK, ap(st, C.L(4) - C.cut(3) + 0.8))
            note(c, 'AASM SURVEY, US ADULTS', 1400, 770, ap(st, C.L(4) - C.cut(3) + 1.4), align='center')
        else:
            title(c, 'NOT WEIRD', 1400, 560, 110, ACC, ap(st, 0.2))
        vignette(c, 0.5)

    def E(c, t, st):     # tonight you're the odd one out
        bg(c, t)
        people(c, 960, 520, 10, 6, 59, 1.0, WARN, s=2.0, gapx=60, gapy=62)
        x0 = 960 - 9 * 30
        y0 = 520 - 5 * 31
        c.drawCircle(x0 + 9 * 60, y0 + 5 * 62 - 10, 46, P(ACC, ap(st, 0.3), stroke=6))
        person_icon(c, x0 + 9 * 60, y0 + 5 * 62, 2.0, ACC, 1.0)
        tag(c, 'THE ODD ONE OUT', 960, 860, 54, ap(st, 0.6), ACC)
        vignette(c, 0.5)

    def F(c, t, st):     # a study this month: teens, about 50 minutes late on school nights
        night(c, t)
        phone(c, 620, 540, 1.1, t, 1.0, 1.0, screen=feed(t))
        counter(c, '%d' % int(round(50 * ap(st, 1.2, 1.6))), 1300, 560, 240, SKY, ap(st, 1.0))
        label(c, 'MINUTES, LATE ON SCHOOL NIGHTS', 1300, 650, 36, INK, ap(st, 1.4))
        tag(c, 'NEW STUDY, TEENS', 1300, 280, 44, ap(st, 0.3), SKY)
        note(c, 'SLEEP HEALTH, DEC 2026', 1300, 730, ap(st, 2.0), align='center')
        vignette(c, 0.5)

    def G(c, t, st):     # and the morning alarm never moves
        room_bg(c, t, 0.0, 1.0)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.1, eio(clamp(st / 2.4))))
        alarm(c, 960, 760, 1.5, '6:47', 1.0, 1.0, color=WARN)
        c.restore()
        tag(c, 'STILL 6:47', 960, 250, 60, ap(st, 0.4), WARN)
        vignette(c, 0.6)

    def Hh(c, t, st):    # the room is darker / no glow, just quiet
        bedroom(c, t, st, glow=lerp(0.8, 0.0, ap(st, 0.3, 1.5)), clock_txt='11:20', clock_lit=0.7, zoom=(1.0, 1.1))
        tag(c, 'NO GLOW', 960, 220, 56, ap(st, C.L(9) - C.cut(8)), INK)

    def I(c, t, st):     # your brain has no idea what to do with quiet
        night(c, t)
        head(c, 960, 560, 1.0, t, buzz=0.5 * ap(st, 0.6), brain_glow=0.4)
        title(c, 'QUIET?', 1460, 380, 100, INK, ap(st, 0.8))
        vignette(c, 0.55)

    def J(c, t, st):     # that light mattered more than you think
        night(c, t)
        phone(c, 560, 560, 0.9, t, 1.0, 1.0)
        rays(c, 560, 560, t, ap(st, 0.2, 0.8), 1.0, L=900)
        head(c, 1450, 560, 0.75, t, brain_glow=0.3)
        tag(c, 'THE LIGHT MATTERED', 960, 900 - 120, 56, ap(st, 1.0), SKY)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(10), I), (C.cut(11), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: NIGHT 2 =======================
def scene_c2(C):
    def A(c, t, st):     # night two, something in your brain changes
        night(c, t)
        moon(c, 1600, 220, 60)
        c.save()
        cam(c, 900, 560, lerp(1.0, 1.1, eio(clamp(st / 4.0))))
        head(c, 900, 600, 1.1, t, brain_glow=lerp(0.2, 0.6, ap(st, 0.6, 2.0)))
        c.restore()
        vignette(c, 0.55)

    def B(c, t, st):     # as it gets dark, your brain releases melatonin
        night(c, t)
        moon(c, 1600, 220, 60)
        head(c, 760, 600, 1.0, t, brain_glow=0.6)
        mel_dots(c, 755, 450, t, ap(st, 0.2, 1.2))
        tag(c, 'MELATONIN', 1400, 600, 64, ap(st, 0.8), '#c8b6ff')
        vignette(c, 0.55)

    def Cc(c, t, st):    # the signal: time to sleep
        night(c, t)
        brain(c, 960, 520, 360, t, glow=0.7, sparks=0.2)
        for i in range(3):
            ph = (t * 0.5 + i / 3) % 1.0
            c.drawCircle(960, 520, 200 + ph * 500, P('#c8b6ff', 0.5 * (1 - ph), stroke=6))
        big(c, 'TIME TO SLEEP', 960, 900 - 40, 100, '#c8b6ff', st, 0.6)
        vignette(c, 0.5)

    def D(c, t, st):     # bright screens, especially blue light, hold it back / your phone is full of it
        night(c, t)
        head(c, 1300, 600, 1.0, t, brain_glow=0.5)
        mel_dots(c, 1295, 450, t, 1.0, block=ap(st, 0.8, 1.6))
        phone(c, 420, 560, 0.8, t, 1.0, 1.0, screen=feed(t))
        rays(c, 420, 560, t, ap(st, 0.3, 0.8), 1.0, L=820)
        tag(c, 'BLUE LIGHT', 420, 900 - 60, 56, ap(st, 0.4), SKY)
        if st > C.L(4) - C.cut(3):
            tag(c, 'HOLDS IT BACK', 1300, 180, 56, ap(st, C.L(4) - C.cut(3)), WARN)
        vignette(c, 0.5)

    def E(c, t, st):     # Harvard study: a glowing tablet, five nights / then paper books
        bg(c, t)
        kb = ap(st, C.L(6) - C.cut(5) + 0.2)
        card(c, 220, 260, 900, 760, 1.0, SKY)
        c.save()
        c.translate(560, 520)
        rrect(c, -170, -220, 170, 220, 26, P('#141a20'))
        rrect(c, -150, -200, 150, 200, 18, P('#2a6f8a'))
        c.drawCircle(0, 0, 260, P(SKY, 0.15, blur=60))
        c.restore()
        label(c, 'GLOWING TABLET', 560, 830, 40, SKY, 1.0)
        card(c, 1020, 260, 1700, 760, kb, GOLD)
        book_icon(c, 1360, 520, 1.6, kb)
        label(c, 'PAPER BOOK', 1360, 830, 40, GOLD, kb)
        tag(c, '5 NIGHTS', 960, 180, 52, ap(st, 0.6), GOLD)
        note(c, 'HARVARD STUDY', 1700, 920 - 40, ap(st, 0.4))
        vignette(c, 0.5)

    def F(c, t, st):     # with the tablet, they took longer to fall asleep
        bg(c, t)
        rows = [('PAPER BOOK', 0.5, '', GOLD), ('GLOWING TABLET', 0.78, 'LONGER', WARN)]
        compare(c, 360, 460, 1200, rows, k=clamp((st - 0.2) / 1.4), gap=200)
        title(c, 'TIME TO FALL ASLEEP', 960, 260, 80, INK, ap(st, 0.1))
        note(c, 'SIMPLIFIED', 1560, 820, ap(st, 0.6))
        vignette(c, 0.5)

    def G(c, t, st):     # body clock shifted back more than an hour
        bg(c, t, k=0.2)
        body_clock(c, 720, 540, 290, lerp(0, 1.2, eio(clamp((st - 0.3) / 1.4))), 1.0, t)
        big(c, '1+ HOUR', 1420, 520, 120, WARN, st, 1.5)
        label(c, 'BODY CLOCK, LATER', 1420, 620, 44, INK, ap(st, 1.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # next morning, sleepier
        bedroom(c, t, st, morning=1.0, clock_txt='7:00', tired=1.0, awake=0.4, zoom=(1.0, 1.08), fx=800)
        tag(c, 'SLEEPIER', 960, 220, 60, ap(st, 0.6), WARN)

    def I(c, t, st):     # tonight your signal gets through / night three has other plans
        night(c, t)
        moon(c, 1600, 220, 60)
        head(c, 760, 600, 1.0, t, brain_glow=0.7)
        mel_dots(c, 755, 450, t, 1.0)
        tag(c, 'SIGNAL GETS THROUGH', 760, 180, 52, ap(st, 0.3), '#c8b6ff')
        day_card(c, 'NIGHT 3', 1480, 620, 0.7, back(ap(st, C.L(10) - C.cut(10) + 1.8, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: NIGHT 3 =======================
def scene_c3(C):
    def A(c, t, st):     # night three, you can't sleep
        bedroom(c, t, st, awake=1.0, clock_txt='11:51', zoom=(1.0, 1.1))
        tag(c, "CAN'T SLEEP", 960, 220, 56, ap(st, 0.8), WARN)

    def B(c, t, st):     # 11:52, wide awake, bored
        room_bg(c, t, 0.0, 1.0)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.12, eio(clamp(st / 3.0))))
        alarm(c, 960, 760, 1.5, '11:52', 1.0, 1.0)
        c.restore()
        big(c, 'WIDE AWAKE', 960, 230, 110, INK, st, 0.8)
        vignette(c, 0.6)

    def Cc(c, t, st):    # the phone is in the kitchen, twenty steps away
        night(c, t)
        rrect(c, 160, 360, 760, 760, 20, P('#14262c'))
        rrect(c, 1160, 360, 1760, 760, 20, P('#14262c'))
        label(c, 'BEDROOM', 460, 330, 40, DIM, 1.0)
        label(c, 'KITCHEN', 1460, 330, 40, DIM, 1.0)
        bed(c, 460, 700, 0.6, 1.0)
        c.save()
        c.translate(1460, 640)
        c.scale(1, 0.4)
        phone(c, 0, 0, 0.6, t, 0.5, 1.0)
        c.restore()
        footprints(c, 700, 1300, 900 - 120, ap(st, 0.3, 1.8))
        tag(c, '20 STEPS', 960, 900 - 20, 50, ap(st, 1.4), WARN)
        vignette(c, 0.5)

    def D(c, t, st):     # Maya always texts at midnight
        kitchen(c, t, st, glow=0.5, msg=ap(st, 0.6, 0.4) * 1.0, zoom=(1.05, 1.15))
        tag(c, 'MAYA', 960, 220, 56, ap(st, 0.3), MAYA)

    def E(c, t, st):     # so, do you go get it?
        night(c, t)
        title(c, 'DO YOU GO GET IT?', 960, 260, 100, INK, ap(st, 0.1))
        card(c, 260, 380, 900, 780, ap(st, 0.3), WARN)
        title(c, 'GET IT', 580, 610, 100, WARN, ap(st, 0.3))
        card(c, 1020, 380, 1660, 780, ap(st, 0.5), ACC)
        title(c, 'STAY', 1340, 610, 100, ACC, ap(st, 0.5))
        vignette(c, 0.5)

    def F(c, t, st):     # sleep doctors: power down well before bed, calm routine
        bg(c, t)
        title(c, 'SLEEP DOCTORS SAY', 760, 340, 80, INK, ap(st, 0.1))
        k1 = ap(st, 0.8)
        card(c, 360, 420, 1560, 580, k1, ACC)
        label(c, 'POWER DOWN 30-60 MIN BEFORE BED', 960, 518, 48, INK, k1)
        k2 = ap(st, C.L(6) - C.cut(5) + 1.6)
        card(c, 360, 620, 1560, 780, k2, ACC)
        label(c, 'BUILD A CALM ROUTINE', 960, 718, 48, INK, k2)
        note(c, 'AMERICAN ACADEMY OF SLEEP MEDICINE', 1560, 830, k1)
        vignette(c, 0.5)

    def G(c, t, st):     # CDC: get devices out of the bedroom
        bg(c, t)
        bed(c, 700, 800, 0.8, 1.0)
        u = eio(clamp((st - 0.6) / 1.4))
        rrect(c, 1560, 380, 1840, 880, 10, P(DIM, 0.8, stroke=8))
        label(c, 'DOOR', 1700, 360, 30, DIM, 0.8)
        px = lerp(1150, 1700, u)
        if 0 < u < 1:
            c.drawLine(1150, 620, px - 80, 620, P(ACC, 0.5 * (1 - u), stroke=10))
        phone(c, px, 620, 0.6, t, 0.4, 1.0)
        label(c, 'OF THE BEDROOM', 960, 340, 48, INK, ap(st, 0.6))
        title(c, 'DEVICES OUT', 960, 230, 110, ACC, ap(st, 0.3))
        note(c, 'CDC', 1640, 900 - 60, ap(st, 0.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # a paper book, a journal, a warm shower
        bg(c, t, k=0.3)
        book_icon(c, 480, 520, 1.3, ap(st, 0.1))
        journal_icon(c, 960, 520, 1.3, ap(st, 0.9))
        shower_icon(c, 1440, 560, 1.6, ap(st, 1.7), t)
        for i, lab in enumerate(['BOOK', 'JOURNAL', 'WARM SHOWER']):
            label(c, lab, 480 + i * 480, 790, 44, INK, ap(st, 0.2 + i * 0.8))
        vignette(c, 0.5)

    def I(c, t, st):     # you read a few pages, your eyes get heavy
        bedroom(c, t, st, book=1.0, lamp=1.0, clock_txt='12:14', awake=lerp(0.8, 0.0, ap(st, 0.6, 2.0)), zoom=(1.05, 1.15), fx=760)
        tag(c, 'EYES GET HEAVY', 960, 220, 54, ap(st, 1.0), '#c8b6ff')

    def J(c, t, st):     # a week from now
        bg(c, t)
        timeline(c, 220, 1700, 520, TAGS, lerp(2, 3, eio(clamp((st - 0.6) / 1.4))), 1.0, size=28)
        tag(c, 'WHAT IT BUYS YOU', 960, 300, 56, ap(st, 0.4), GOLD)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I), (C.cut(10), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: WEEK 1 =======================
def scene_c4(C):
    def A(c, t, st):     # a week in, the nights feel longer
        night(c, t)
        moon(c, 1600, 220, 60)
        clock(c, 760, 540, 240, t, 0.3)
        tag(c, 'NIGHTS FEEL LONGER', 1300, 560, 54, ap(st, 0.8), '#c8b6ff')
        vignette(c, 0.55)

    def B(c, t, st):     # not slower, longer, like someone added time
        bg(c, t)
        x0, x1, y = 300, 1620, 540
        rrect(c, x0, y - 40, x0 + 900, y + 40, 20, P('#2a3a40'))
        rrect(c, x0, y - 40, x0 + 900 + (x1 - x0 - 900) * ap(st, 0.6, 1.4), y + 40, 20, P(ACC, 0.9))
        rrect(c, x0, y - 40, x0 + 900, y + 40, 20, P('#4b6a76'))
        label(c, 'SLEEP', x0 + 450, y + 14, 40, INK, 1.0)
        big(c, '+ TIME', 1400, 380, 110, ACC, st, 1.4)
        vignette(c, 0.5)

    def Cc(c, t, st):    # what was the phone costing you?
        night(c, t)
        phone(c, 960, 560, 1.0, t, 0.8, 1.0, screen=feed(t))
        big(c, 'THE COST?', 960, 200, 110, GOLD, st, 0.3)
        vignette(c, 0.5)

    def D(c, t, st):     # Norway, about 40,000 students
        bg(c, t)
        people(c, 960, 560, 30, 9, 270, ap(st, 0.2, 1.6), SKY, s=1.2, gapx=42, gapy=52)
        big(c, '40,000 STUDENTS', 960, 200, 100, INK, st, 0.8)
        tag(c, 'NORWAY', 960, 900 - 60, 46, ap(st, 0.5), SKY)
        vignette(c, 0.5)

    def E(c, t, st):     # each extra hour on a screen in bed cost how much sleep?
        bg(c, t)
        card(c, 220, 360, 860, 720, ap(st, 0.1), SKY)
        title(c, '+1 HOUR', 540, 540, 110, SKY, ap(st, 0.1))
        label(c, 'ON A SCREEN IN BED', 540, 640, 36, INK, ap(st, 0.2))
        title(c, '=', 960, 580, 140, INK, ap(st, 0.8))
        card(c, 1060, 360, 1700, 720, ap(st, 1.2), GOLD)
        title(c, '? MIN', 1380, 540, 110, GOLD, ap(st, 1.2))
        label(c, 'LESS SLEEP', 1380, 640, 36, INK, ap(st, 1.3))
        vignette(c, 0.5)

    def F(c, t, st):     # guess
        bg(c, t, k=0.3)
        guess_ring(c, 960, 520, st, 0.1, C.L(6) - C.L(5))
        title(c, 'GUESS', 960, 860, 100, GOLD, ap(st, 0.0))
        vignette(c, 0.55)

    def G(c, t, st):     # about 24 minutes, every night
        bg(c, t)
        counter(c, '%d' % int(round(24 * ap(st, 0.1, 1.0))), 960, 560, 330, WARN, 1.0)
        title(c, 'MINUTES LESS SLEEP', 960, 680, 70, INK, ap(st, 0.4))
        tag(c, 'EVERY NIGHT', 960, 820, 52, ap(st, 1.2), WARN)
        vignette(c, 0.5)

    def Hh(c, t, st):    # a whole sitcom episode
        room_bg(c, t, 0.2, 0.7)
        tv(c, 960, 500, 1.2, t)
        tag(c, 'A WHOLE EPISODE', 960, 860, 56, ap(st, 0.6), GOLD)
        vignette(c, 0.55)

    def I(c, t, st):     # more likely to have insomnia symptoms
        bg(c, t)
        rows = [('LESS SCREEN TIME IN BED', 0.45, '', ACC), ('MORE SCREEN TIME IN BED', 0.78, 'HIGHER', WARN)]
        compare(c, 360, 460, 1200, rows, k=clamp((st - 0.2) / 1.4), gap=200)
        title(c, 'INSOMNIA SYMPTOMS', 960, 260, 80, INK, ap(st, 0.1))
        note(c, 'SIMPLIFIED', 1560, 820, ap(st, 0.6))
        vignette(c, 0.5)

    def J(c, t, st):     # gaming and multitasking hit hardest / every 10 min cost almost as much sleep
        night(c, t)
        phone(c, 560, 560, 0.9, t, 1.0, 1.0, screen=feed(t, 160))
        tag(c, 'GAMING + MULTITASKING', 560, 180, 48, ap(st, 0.3), WARN)
        k = ap(st, C.L(10) - C.cut(9) + 0.2)
        card(c, 1060, 360, 1740, 720, k, WARN)
        title(c, '+10 MIN', 1400, 520, 100, WARN, k)
        label(c, '= ABOUT 10 MIN LESS SLEEP', 1400, 620, 36, INK, k)
        note(c, 'JAMA PEDIATRICS, AGES 11-14', 1740, 780, k)
        vignette(c, 0.5)

    def K(c, t, st):     # the most surprising change is in your head
        night(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.2, eio(clamp(st / 3.0))))
        head(c, 960, 600, 1.1, t, brain_glow=0.8, sparks=ap(st, 0.6))
        c.restore()
        tag(c, "IT'S IN YOUR HEAD", 960, 180, 56, ap(st, 1.4), ACC)
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J), (C.cut(11), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: WEEK 2 =======================
def scene_c5(C):
    def A(c, t, st):     # two weeks, your brain feels sharper
        bg(c, t)
        c.save()
        cam(c, 900, 560, lerp(1.0, 1.1, eio(clamp(st / 3.0))))
        head(c, 900, 600, 1.1, t, brain_glow=0.9, sparks=1.0)
        c.restore()
        big(c, 'SHARPER', 1500, 380, 110, ACC, st, 1.2)
        vignette(c, 0.5)

    def B(c, t, st):     # at work, you catch a mistake first
        room_bg(c, t, 0.2, 0.0)
        desk(c, 760, 900, 1.0, t)
        chair_person(c, 1200, 900, 330, t, flip=True)
        k = ap(st, 0.8)
        card(c, 1260, 180, 1760, 420, k, ACC)
        doc(c, 1360, 300, 1.4, k)
        check(c, 1600, 300, 1.0, ap(st, 1.4), ACC)
        label(c, 'CAUGHT IT', 1510, 470, 44, ACC, ap(st, 1.6))
        vignette(c, 0.5)

    def Cc(c, t, st):    # sleep does real work on your brain
        night(c, t)
        brain(c, 960, 520, 420, t, glow=0.8, sparks=ap(st, 0.3))
        sparkle(c, 700, 380, 40, t, ap(st, 0.6))
        sparkle(c, 1240, 420, 30, t + 1, ap(st, 0.9))
        tag(c, 'REAL WORK', 960, 880, 54, ap(st, 0.8), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # NIH: improves learning and problem-solving
        bg(c, t)
        title(c, 'A GOOD NIGHT\'S SLEEP IMPROVES', 820, 340, 64, INK, ap(st, 0.1))
        for i, lab in enumerate(['LEARNING', 'PROBLEM-SOLVING']):
            k = ap(st, 0.8 + i * 1.0)
            card(c, 420, 400 + i * 210, 1500, 560 + i * 210, k, ACC)
            check(c, 540, 480 + i * 210, 0.8, k, ACC)
            title(c, lab, 1000, 512 + i * 210, 84, INK, k)
        note(c, 'NIH (NHLBI)', 1500, 850, ap(st, 0.5))
        vignette(c, 0.5)

    def E(c, t, st):     # short on sleep: slower, more mistakes
        bg(c, t, k=0.3)
        title(c, 'SHORT ON SLEEP', 960, 240, 80, WARN, ap(st, 0.1))
        meter(c, 360, 430, 1200, 0.75 * ap(st, 0.4, 1.2), 'REACTION TIME', 'SLOWER', WARN, 1.0)
        meter(c, 360, 610, 1200, 0.8 * ap(st, 1.2, 1.2), 'MISTAKES', 'MORE', WARN, 1.0)
        note(c, 'SIMPLIFIED', 1560, 780, ap(st, 0.6))
        vignette(c, 0.5)

    def F(c, t, st):     # a new coworker's name on the first try
        room_bg(c, t, 0.2, 0.0)
        person(c, 700, 860, 380, pose=POSE_REACH)
        person(c, 1220, 860, 360, flip=True)
        bubble(c, 820, 300, 380, 100, back(ap(st, 0.5)), ACC, tail=-1, label_='HI, SAM!', size=44)
        tag(c, 'FIRST TRY', 1300, 220, 54, ap(st, 1.2), ACC)
        vignette(c, 0.5)

    def G(c, t, st):     # at least 7 hours; for once you're getting them
        bg(c, t)
        ring(c, 960, 520, 230, 7 / 9 * ap(st, 0.3, 1.4), '', ACC, 1.0, width=34, value='')
        title(c, '7+ HOURS', 960, 550, 110, INK, ap(st, 0.3))
        label(c, 'WHAT ADULTS NEED', 960, 840, 44, INK, ap(st, 0.8))
        note(c, 'CDC / AASM', 1500, 900 - 40, ap(st, 0.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # not every night is perfect
        bg(c, t)
        streak(c, 300, 1620, 540, 14, t, lit=ap(st, 0.2, 1.4), gray=(4, 9))
        tag(c, 'NOT EVERY NIGHT IS PERFECT', 960, 300, 54, ap(st, 0.6), GOLD)
        vignette(c, 0.5)

    def I(c, t, st):     # Canadian study: more regular, more satisfying
        bg(c, t)
        rows = [('MORE REGULAR', 0.8, '', ACC), ('MORE SATISFYING', 0.85, '', ACC)]
        compare(c, 360, 440, 1200, rows, k=clamp((st - 0.6) / 1.6), gap=200)
        title(c, 'THE CLEAREST GAINS', 960, 250, 80, INK, ap(st, 0.1))
        note(c, 'CANADIAN STUDY, 1,300 ADULTS', 1560, 800, ap(st, 0.5))
        vignette(c, 0.5)

    def J(c, t, st):     # satisfying
        bedroom(c, t, st, clock_txt='12:40', clock_lit=0.6, zoom=(1.0, 1.08))
        for i in range(4):
            sparkle(c, 520 + i * 90, 540 - i * 50, 22, t + i, ap(st, 0.4 + i * 0.3), '#c8b6ff')
        big(c, 'SATISFYING', 960, 220, 110, '#c8b6ff', st, 0.4)

    def K(c, t, st):     # which is why week three hurts so much
        bg(c, t, k=0.4)
        storm(c, 1300, 420, 1.3, t)
        day_card(c, 'WEEK 3', 600, 540, 0.8, back(ap(st, 0.3, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J), (C.cut(10), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: WEEK 3 =======================
def scene_c6(C):
    def A(c, t, st):     # a terrible day; the phone comes back to bed
        if st < 2.0:
            room_bg(c, t, 0.0, 0.6)
            storm(c, 1350, 330, 1.2, t)
            person(c, 760, 860, 400, pose=POSE_HEAD_DOWN)
            tag(c, 'A TERRIBLE DAY', 760, 200, 54, ap(st, 0.3), WARN)
            vignette(c, 0.55)
        else:
            bedroom(c, t, st - 2.0, glow=ap(st, 2.1, 0.6), clock_txt='10:58', zoom=(1.0, 1.08))
            tag(c, 'THE PHONE IS BACK', 960, 220, 54, ap(st, 2.3), WARN)

    def B(c, t, st):     # just five minutes
        bedroom(c, t, st + 2, glow=1.0, clock_txt='11:02', zoom=(1.08, 1.15), fx=700)
        stamp_(c, 'JUST 5 MINUTES', 960, 240, st - 0.2, 90, GOLD)

    def Cc(c, t, st):    # 1:30 AM, still scrolling
        night(c, t)
        phone(c, 960, 600, 1.2, t, 1.0, 1.0, screen=feed(t, 120))
        big(c, '1:30 AM', 960, 200, 130, WARN, st, 0.2)
        vignette(c, 0.6)

    def D(c, t, st):     # the alarm, the old tired feeling
        bedroom(c, t, st, morning=1.0, clock_txt='6:47', ring=1.0 - ap(st, 1.4), tired=1.0, zoom=(1.0, 1.1), fx=900)
        tag(c, 'TIRED AGAIN', 960, 220, 56, ap(st, 1.4), WARN)

    def E(c, t, st):     # I blew it, back to zero
        bg(c, t)
        streak(c, 300, 1620, 560, 21, t, slip=20, k_slip=ap(st, 0.2))
        counter(c, '0', 960, 360, 200, WARN, ap(st, 0.8))
        label(c, 'BACK TO ZERO?', 960, 820, 54, WARN, ap(st, 1.0))
        vignette(c, 0.5)

    def F(c, t, st):     # you didn't
        bg(c, t)
        streak(c, 300, 1620, 560, 21, t, slip=20, k_slip=1.0, lit=1.0)
        big(c, "YOU DIDN'T", 960, 380, 140, ACC, st, 0.0)
        label(c, '20 GOOD NIGHTS STILL COUNT', 960, 720, 48, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    def G(c, t, st):     # UCL followed people building a new daily habit
        bg(c, t)
        x0, y0, x1, y1 = 260, 300, 1660, 760
        axis(c, x0, x1, y1, 84, [(1, 'DAY 1'), (28, 'DAY 28'), (56, 'DAY 56'), (84, 'DAY 84')], ap(st, 0.3))
        curve(c, habit_f, x0, y0, x1, y1, 84, k=clamp((st - 0.6) / 3.0), a=ap(st, 0.5), color=ACC)
        label(c, 'HOW AUTOMATIC IT FEELS', x0, y0 - 50, 34, INK, ap(st, 0.4), align='left')
        note(c, 'UNIVERSITY COLLEGE LONDON, SIMPLIFIED', x1, 850, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):    # missing one day had little impact
        bg(c, t)
        x0, y0, x1, y1 = 260, 300, 1660, 760
        axis(c, x0, x1, y1, 84, [(1, 'DAY 1'), (28, 'DAY 28'), (56, 'DAY 56'), (84, 'DAY 84')], 1.0)
        curve(c, habit_f, x0, y0, x1, y1, 84, k=1.0, color=ACC)
        xm = x0 + 21 / 84 * (x1 - x0)
        ym = y1 - habit_f(21) * (y1 - y0)
        c.drawCircle(xm, ym, 22, P(WARN, ap(st, 0.2), stroke=6))
        tag(c, 'ONE MISSED DAY', xm, ym - 80, 40, ap(st, 0.4), WARN)
        big(c, 'LITTLE IMPACT', 1200, 460, 90, ACC, st, 1.2)
        vignette(c, 0.5)

    def I(c, t, st):     # the habit is what you do next
        bg(c, t)
        streak(c, 300, 1620, 620, 21, t, slip=12, k_slip=1.0, after=ap(st, 0.6, 1.8))
        title(c, 'THE HABIT IS WHAT', 960, 320, 90, INK, ap(st, 0.1))
        title(c, 'YOU DO NEXT', 960, 440, 90, ACC, ap(st, 0.5))
        vignette(c, 0.5)

    def J(c, t, st):     # tonight the phone goes back to the kitchen / one more number
        kitchen(c, t, st, glow=0.3, place=clamp(st / 1.2))
        day_card(c, 'DAY ??', 1560, 330, 0.5, back(ap(st, 2.6, 0.5)))
        tag(c, 'BACK TO THE KITCHEN', 760, 220, 52, ap(st, 0.8), ACC)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: DAY 66 =======================
def scene_c7(C):
    def A(c, t, st):     # day 66, you don't even think about it
        bedroom(c, t, st, clock_txt='10:45', zoom=(1.0, 1.1))
        tag(c, "DON'T EVEN THINK ABOUT IT", 960, 220, 50, ap(st, 1.4), ACC)

    def B(c, t, st):     # remember the number?
        bg(c, t, k=0.3)
        day_card(c, 'DAY ??', 960, 520, 1.0, back(ap(st, 0.2, 0.5)))
        title(c, 'THE NUMBER', 960, 860, 90, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    def Cc(c, t, st):    # how long until a new habit feels automatic?
        bg(c, t)
        x0, y0, x1, y1 = 260, 320, 1660, 760
        axis(c, x0, x1, y1, 84, [(1, 'DAY 1'), (28, 'DAY 28'), (56, 'DAY 56'), (84, 'DAY 84')], 1.0)
        curve(c, habit_f, x0, y0, x1, y1, 84, k=clamp(st / 2.4), color=ACC)
        title(c, 'HOW LONG UNTIL AUTOMATIC?', 960, 220, 76, INK, ap(st, 0.2))
        vignette(c, 0.5)

    def D(c, t, st):     # guess
        bg(c, t, k=0.3)
        guess_ring(c, 960, 520, st, 0.05, C.L(4) - C.L(3))
        title(c, 'GUESS', 960, 860, 100, GOLD, ap(st, 0.0))
        vignette(c, 0.55)

    def E(c, t, st):     # 66 days on average / longer than most people expect
        bg(c, t)
        counter(c, '%d' % int(round(66 * ap(st, 0.1, 1.0))), 760, 560, 330, ACC, 1.0)
        title(c, 'DAYS', 760, 680, 80, INK, ap(st, 0.5))
        label(c, 'ON AVERAGE', 760, 760, 44, DIM, ap(st, 0.7))
        cells = 66
        k = ap(st, 0.2, 2.2)
        for i in range(cells):
            if i / cells > k:
                break
            cx_ = 1180 + (i % 11) * 52
            cy_ = 330 + (i // 11) * 62
            rrect(c, cx_, cy_, cx_ + 40, cy_ + 48, 8, P(ACC, 0.9))
        if st > C.L(5) - C.cut(4):
            tag(c, 'LONGER THAN MOST EXPECT', 1460, 760, 40, ap(st, C.L(5) - C.cut(4)), GOLD)
        vignette(c, 0.5)

    def F(c, t, st):     # for some, weeks; for others, many months
        bg(c, t)
        x0, x1, y = 300, 1620, 540
        c.drawLine(x0, y, x1, y, P('#ffffff', 0.2, stroke=10))
        rrect(c, x0, y - 30, lerp(x0, x1, ap(st, 0.2, 1.8)), y + 30, 30, P(shader=lin(x0, 0, x1, 0, [ACC, GOLD])))
        label(c, 'WEEKS', x0 + 60, y + 100, 44, ACC, ap(st, 0.3))
        label(c, 'MANY MONTHS', x1 - 140, y + 100, 44, GOLD, ap(st, 1.4))
        title(c, 'EVERYONE IS DIFFERENT', 960, 300, 80, INK, ap(st, 0.2))
        note(c, 'SIMPLIFIED', x1, 760, ap(st, 0.5))
        vignette(c, 0.5)

    def G(c, t, st):     # so week three being hard is normal
        bg(c, t)
        streak(c, 300, 1620, 560, 21, t, slip=20, k_slip=1.0)
        tag(c, 'NORMAL', 1620, 420, 60, ap(st, 0.4), ACC)
        vignette(c, 0.5)

    def Hh(c, t, st):    # the only light is your alarm clock
        bedroom(c, t, st, clock_txt='11:30', clock_lit=1.0, zoom=(1.0, 1.15), fx=1200, fy=560)
        tag(c, 'THE ONLY LIGHT', 760, 220, 54, ap(st, 0.6), ACC)

    def I(c, t, st):     # morning: it rings, and you actually get up
        room_bg(c, t, 0.3, 0.0)
        window(c, 1280, 150, 1660, 470, ('#ffcf8a', '#ffe7c4'), sun_=True, t=t)
        alarm(c, 400, 860, 0.8, '6:47', 1.0, 1.0, ring=1.0 - ap(st, 0.9), t=t)
        u = ap(st, 0.6, 1.0)
        person(c, 860, 860, 420, pose=POSE_ARMS_UP if u > 0.5 else POSE_HEAD_DOWN)
        tag(c, 'UP', 1110, 600, 60, ap(st, 1.2), ACC)
        vignette(c, 0.45)

    def J(c, t, st):     # Maya texts: who are you
        room_bg(c, t, 0.3, 0.0)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        chat(c, 760, 480, 1.35, t, [('who are you??', 'L', clamp((st - 0.2) / 0.35)),
                                    ('why are you awake', 'L', clamp((st - 1.1) / 0.35))])
        c.restore()
        sun(c, 1500, 260, 60, t)
        tag(c, 'MAYA', 1420, 560, 52, ap(st, 0.6), MAYA)
        vignette(c, 0.45)

    def K(c, t, st):     # the first hour of your day is yours again
        room_bg(c, t, 0.3, 0.0)
        window(c, 1440, 330, 1800, 640, ('#ffcf8a', '#ffe7c4'), sun_=True, t=t)
        c.save()
        cam(c, 900, 640, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        person(c, 860, 860, 420, pose=pose_breathe(t))
        side_table(c, 1060, 700)
        cup(c, 1060, 700, 0.6, t, 1.0)
        c.restore()
        big(c, 'THE FIRST HOUR IS YOURS', 900, 220, 84, ACC, st, 0.3)
        vignette(c, 0.45)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I), (C.cut(10), J), (C.cut(11), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # summary
        bg(c, t)
        items = [('A STRANGE FIRST NIGHT', '#c8b6ff'), ('A SLIP YOU SURVIVE', GOLD), ('A BRAIN THAT RESTS', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 1.0)
            x = 420 + i * 540
            c.drawCircle(x, 450, 150, P('#04100f', 0.85 * k))
            c.drawCircle(x, 450, 150, P(colr, k, stroke=6))
            if i == 0:
                moon(c, x, 450, 60, k)
            elif i == 1:
                streak(c, x - 100, x + 100, 450, 6, t, slip=3, k_slip=1.0, after=1.0, a=k)
            else:
                brain(c, x, 445, 190, t, glow=0.6, sparks=0.4, a=k)
            text(c, lab, x, 690, 40, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # if sleep stays hard for weeks, talk to a doctor
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.05, eio(clamp(st / 4.0))))
        label(c, 'IF SLEEP STAYS HARD FOR WEEKS', 960, 330, 48, DIM, ap(st, 0.1))
        title(c, 'TALK TO A DOCTOR', 960, 500, 130, INK, ap(st, 0.6))
        c.restore()
        bed(c, 960, 860, 0.5, ap(st, 1.4, 0.6))
        moon(c, 1180, 640, 40, ap(st, 1.8, 0.6))
        vignette(c, 0.5)

    def Cc(c, t, st):    # which night is hardest / comment
        bg(c, t)
        timeline(c, 220, 1700, 300, TAGS, lerp(0, 6, eio(clamp(st / 2.0))), 1.0, size=24)
        title(c, 'WHICH NIGHT IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        tag(c, 'COMMENT BELOW', 960, 760, 50, ap(st, 0.9), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # next video: energy drinks / subscribe
        bg(c, t)
        label(c, 'NEXT VIDEO', 960, 200, 56, ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 300, 70, INK, ap(st, 0.2))
        can_icon(c, 960, 560, 0.8, ap(st, 0.4))
        title(c, 'ENERGY DRINKS', 960, 840, 110, ACC, ap(st, 0.6))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, close=scene_close)
