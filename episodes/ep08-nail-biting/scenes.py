"""Video 8 - What Happens When You Quit Biting Your Nails.

Facts on screen follow the script and meta.json sources (AAD nail-biting page, NewYork-Presbyterian Health Matters
(Dr. Lipner, Dr. Ginsberg), Cleveland Clinic, ADA MouthHealthy, CDC handwashing, Yaemsiri et al. 2010 JEADV,
Moritz et al. 2023 JAMA Dermatology, UCL habit-formation research (Lally et al.)). Hands and nails are stylised;
nothing graphic: damage is a gray tint and dots that fade. Bottles, balls and toys have no label or logo.
The first part of this file is the shared helper block copied from video 7.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles

TAGS = ['DAY 1', 'DAY 2', 'DAY 4', 'WEEK 1', 'WEEK 3', 'WEEK 4', 'WEEK 6', 'DAY 66']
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




# ======================= video 7 props =======================
DEE = '#c98f6a'          # Dee, the coworker (fictional)
CAF = '#ffd166'          # caffeine dots (schematic)
BAND = '#5ec8ff'         # the plain band on every can (no label, no logo)


def ecan(c, x, y, s=1.0, a=1.0, open_=0.0, rot=0.0, band=None, shake_=0.0, t=0.0):
    """a plain energy-drink-style can, centre (x, y), 300 px tall at s=1. No label, logo or wording."""
    if a <= 0:
        return
    c.save()
    c.translate(x + math.sin(t * 50) * 6 * shake_, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawOval(skia.Rect(-80, 140, 80, 170), P('#000000', 0.25 * a, blur=8))
    rrect(c, -70, -150, 70, 150, 24, P(shader=lin(-70, 0, 70, 0, [('#c9d2d8', a), ('#8a969e', a), ('#4f5a62', a)], [0, 0.45, 1])))
    c.drawRect(skia.Rect(-70, -70, 70, 60), P(band or BAND, 0.85 * a))
    c.drawRect(skia.Rect(-70, 60, 70, 74), P('#ffffff', 0.5 * a))
    c.drawLine(-40, -60, -40, 50, P('#ffffff', 0.25 * a, stroke=10))
    rrect(c, -62, -164, 62, -144, 10, P('#dfe6ea', a))
    c.drawOval(skia.Rect(-52, -162, 52, -146), P('#a9b4ba', a))
    if open_ > 0:
        c.drawOval(skia.Rect(-14, -160, 22, -150), P('#20262a', a * open_))
        rrect(c, -10, -176 - 10 * open_, 30, -160, 6, P('#e6ecef', a))
    else:
        rrect(c, -16, -162, 22, -152, 5, P('#e6ecef', a))
    c.restore()


def fizz(c, x, y, t, k=1.0, a=1.0):
    """little rising bubbles and hiss marks above an opened can."""
    if k <= 0:
        return
    rnd = random.Random(9)
    for i in range(14):
        ph = (t * rnd.uniform(0.8, 1.6) + rnd.random()) % 1.0
        c.drawCircle(x + rnd.uniform(-40, 40), y - ph * 160, rnd.uniform(3, 7), P('#e9f3f5', 0.6 * a * k * (1 - ph)))
    for j in (-1, 1):
        c.drawArc(skia.Rect(x - 90, y - 90, x + 90, y + 90), -90 + j * 35 - 15, 30, False, P(INK, 0.5 * a * k, stroke=5))


def fridge(c, x, floor, s=1.0, a=1.0, t=0.0, glow=1.0, gap=None):
    """a glass-door break-room fridge full of plain cans. gap = (row, col) of a can that is missing."""
    c.save()
    c.translate(x, floor)
    c.scale(s, s)
    rrect(c, -230, -820, 230, 0, 22, P('#2a3b42', a))
    rrect(c, -205, -790, 205, -40, 14, P('#0d1d22', a))
    c.drawRect(skia.Rect(-205, -790, 205, -40), P('#9feaff', 0.08 * glow * a))
    for r in range(4):
        yy = -700 + r * 180
        c.drawLine(-200, yy + 75, 200, yy + 75, P('#9aa5aa', 0.6 * a, stroke=5))
        for k in range(5):
            if gap and gap == (r, k):
                continue
            ecan(c, -150 + k * 75, yy + 10, 0.4, a)
    rrect(c, 170, -520, 184, -300, 6, P('#c8d0d4', a))
    c.drawLine(-180, -780, -120, -60, P('#ffffff', 0.08 * a, stroke=30))
    c.restore()


def dee(c, x, floor, h=380, pose=None, flip=False, a=1.0):
    person(c, x, floor, h, pose=pose, body=DEE, flip=flip, alpha=a, band=False)


def you(c, x, floor, h=380, pose=None, flip=False, a=1.0, rot=0.0):
    person(c, x, floor, h, pose=pose, flip=flip, alpha=a, rot=rot)


def wall_clock(c, x, y, r, hh, mm, a=1.0, color=INK):
    c.drawCircle(x, y, r, P('#0b1c1f', 0.9 * a))
    c.drawCircle(x, y, r, P(color, a, stroke=r * 0.08))
    for i in range(12):
        ang = i * math.pi / 6
        c.drawLine(x + math.sin(ang) * r * 0.78, y - math.cos(ang) * r * 0.78, x + math.sin(ang) * r * 0.9,
                   y - math.cos(ang) * r * 0.9, P(color, a, stroke=r * 0.05))
    am = mm / 60 * 2 * math.pi
    ah = ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    c.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, P(color, a, stroke=r * 0.09))
    c.drawLine(x, y, x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75, P(ACC, a, stroke=r * 0.05))
    c.drawCircle(x, y, r * 0.07, P(color, a))


def office(c, t, st, warm=0.2, hh=None, mm=0, zoom=(1.0, 1.06), fx=960, fy=600, dim=0.0):
    """open-plan office / break room. Returns nothing; callers draw people on top inside their own cam."""
    room_bg(c, t, warm, 0.0)
    window(c, 1300, 140, 1700, 440, ('#9fb6c8', '#e6d3b0'), sun_=False)
    if hh is not None:
        wall_clock(c, 780, 260, 90, hh, mm)
    c.drawRect(skia.Rect(0, 820, W, H), P('#0b1517'))
    if dim > 0:
        c.drawRect(skia.Rect(0, 0, W, H), P(SMOKE, 0.2 * dim))


def energy_bar(c, x, y, frac, a=1.0, color=None, label_='ENERGY'):
    """a vertical battery that drains or fills."""
    color = color or (ACC if frac > 0.5 else WARN)
    rrect(c, x - 70, y - 260, x + 70, y + 20, 18, P('#04100f', 0.85 * a))
    rrect(c, x - 70, y - 260, x + 70, y + 20, 18, P(INK, 0.8 * a, stroke=5))
    rrect(c, x - 30, y - 286, x + 30, y - 260, 8, P(INK, 0.8 * a))
    hgt = 256 * clamp(frac)
    if hgt > 4:
        rrect(c, x - 56, y + 6 - hgt, x + 56, y + 6, 10, P(color, a))
    label(c, label_, x, y + 80, 34, DIM, a)


def caf_f(d):
    """schematic withdrawal intensity for caffeine: starts within a day, peaks around day 1-2, mostly gone by day 9."""
    p = 1.5
    if d <= 0:
        return 0.0
    return (d / p) ** 2 * math.exp(2 * (1 - d / p))


def wd_chart(c, st, k=1.0, a=1.0, hi=None, band_=None, dot=None, x0=260, x1=1180, y0=330, y1=760):
    """the caffeine-withdrawal curve over days 0-10 (schematic)."""
    rrect(c, x0 - 60, y0 - 70, x1 + 60, y1 + 110, 26, P('#04100f', 0.7 * a))
    if band_:
        bx0 = x0 + band_[0] / 10 * (x1 - x0)
        bx1 = x0 + band_[1] / 10 * (x1 - x0)
        c.drawRect(skia.Rect(bx0, y0 - 20, bx1, y1), P(band_[2], 0.16 * a))
    axis(c, x0, x1, y1, 10, [(0, 'DAY 0'), (2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')], a, hi=hi)
    curve(c, caf_f, x0, y0, x1, y1, 10, k=k, a=a)
    if dot is not None:
        xx = x0 + dot / 10 * (x1 - x0)
        yy = y1 - caf_f(dot) * (y1 - y0)
        glow_dot(c, xx, yy, 12, INK, a, flare=False)
    note(c, 'SIMPLIFIED', x1 + 40, y1 + 96, a)


def sleep_bars(c, st, k=1.0, a=1.0, gap_=0.0, q=False):
    """two bars of nightly sleep: occasional / none vs daily drinkers (schematic lengths)."""
    x0, w = 330, 1100
    rows = [('LITTLE OR NO ENERGY DRINKS', 0.86, ACC), ('DAILY ENERGY DRINKS', 0.80, WARN)]
    for i, (lab, frac, colr) in enumerate(rows):
        kk = eout(clamp(k * 1.4 - i * 0.3))
        y = 430 + i * 220
        meter(c, x0, y, w, frac * kk, lab, '', colr, a * clamp(kk * 3), h=70)
    if gap_ > 0:
        xa, xb = x0 + w * 0.80, x0 + w * 0.86
        c.drawRect(skia.Rect(xa, 640, xb, 730), P(GOLD, 0.35 * gap_ * a))
        c.drawLine(xa, 600, xa, 760, P(GOLD, gap_ * a, stroke=4))
        c.drawLine(xb, 600, xb, 760, P(GOLD, gap_ * a, stroke=4))
    if q:
        text(c, '?', x0 + w * 0.83, 720, 110, 'anton', GOLD, a * ap(st, 0.6))
    note(c, 'SIMPLIFIED', x0 + w, 820, a)


def news_screen(t, k=1.0):
    """a generic news card on a phone: a red banner, a heart icon and grey text bars (no real wording)."""
    def scr(cc, x0, y0, x1, y1):
        cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#0e1a22'))
        rrect(cc, x0 + 12, y0 + 60, x1 - 12, y0 + 110, 10, P(WARN, k))
        heart(cc, (x0 + x1) / 2, y0 + 200, 110, t, 90, a=k)
        for j in range(5):
            rrect(cc, x0 + 18, y0 + 280 + j * 26, x1 - 18 - (j % 2) * 40, y0 + 294 + j * 26, 6, P('#4a5a66', k))
    return scr


def store(c, t, st, zoom=(1.0, 1.08), gap=None):
    """a corner-store cooler at night."""
    room_bg(c, t, 0.3, 0.6)
    c.save()
    cam(c, 960, 560, lerp(zoom[0], zoom[1], eio(clamp(st / 4.0))))
    fridge(c, 760, 900, 1.0, 1.0, t, 1.0, gap=gap)
    fridge(c, 1240, 900, 1.0, 1.0, t, 1.0)
    c.restore()
    vignette(c, 0.6)


# ======================= OPEN =======================


# ======================= video 8: hands and nails =======================
SKIN = '#c9d0da'
SKIN_D = '#aab3bf'
BEDC = '#efd6d0'         # nail bed
EDGE = '#fbf7f1'         # nail free edge
SAM = '#8fb3ff'          # Sam, the roommate (fictional)
POLISH = '#d8f0e4'
SLEEVE = '#4b6a76'
TAGS8 = TAGS


def nail(c, x, y, w, free=0.0, bitten=0.0, a=1.0, polish=0.0, hang=0.0):
    """one fingernail seen from the back of the hand: (x, y) = cuticle centre, the nail points up (-y).
    free = length of the white free edge in px; bitten 0..1 = ragged edge + gray dots."""
    bh = w * 1.15
    if free > 0.5:
        rrect(c, x - w / 2 + 2, y - bh - free, x + w / 2 - 2, y - bh + 8, w * 0.32, P(EDGE, a))
    rrect(c, x - w / 2, y - bh, x + w / 2, y, w * 0.36, P(mix(BEDC, SMOKE, 0.35 * bitten), a))
    if bitten > 0.02:
        for j in range(4):
            xx = x - w / 2 + (j + 0.5) * w / 4
            p = skia.Path()
            p.moveTo(xx - w * 0.12, y - bh - 1)
            p.lineTo(xx + w * 0.12, y - bh - 1)
            p.lineTo(xx + (0.03 if j % 2 else -0.03) * w, y - bh + w * (0.16 + 0.06 * (j % 2)))
            p.close()
            c.drawPath(p, P(SKIN, a * bitten))
        for j in range(3):
            c.drawCircle(x - w * 0.66, y - bh * (0.2 + j * 0.3), w * 0.07, P(SMOKE, 0.75 * a * bitten))
            c.drawCircle(x + w * 0.66, y - bh * (0.3 + j * 0.28), w * 0.07, P(SMOKE, 0.75 * a * bitten))
    if polish > 0:
        c.drawLine(x - w * 0.18, y - bh + w * 0.2, x - w * 0.18, y - w * 0.25, P('#ffffff', 0.65 * a * polish, stroke=w * 0.1))
    if hang > 0:
        c.drawLine(x + w * 0.52, y - w * 0.1, x + w * 0.52 + 14 * hang, y - w * 0.1 - 18 * hang, P(WARN, a, stroke=w * 0.08))


FING = [(-108, 210), (-36, 250), (36, 236), (108, 182)]


def fhand(c, x, y, s=1.0, grow=0.0, bitten=1.0, a=1.0, polish=None, curl=0.0, heal=0.0, fist=0.0, sleeve=SLEEVE,
          hi=None, hang=False, bandage_=0.0, t=0.0, rot=0.0, per=None):
    """the back of a right hand, fingers up. (x, y) = wrist centre. grow = free-edge length (px at s=1);
    polish = list of 5 values 0..1 (thumb first); hi = set of finger indexes (0 = thumb) to light up in ACC."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if heal > 0:
        c.drawCircle(0, -300, 330, P(ACC, 0.16 * heal * a, blur=90))
    rrect(c, -125, -40, 125, 400, 40, P(sleeve, a))
    if fist > 0.5:
        rrect(c, -160, -300, 160, -10, 80, P(SKIN, a))
        for i, (fx, _) in enumerate(FING):
            c.drawCircle(fx, -300, 44, P(SKIN, a))
            c.drawCircle(fx, -300, 44, P(SKIN_D, a, stroke=4))
        rrect(c, -160, -250, 150, -140, 50, P(SKIN_D, a))
        rrect(c, -175, -215, 70, -145, 35, P(SKIN, a))
        rrect(c, -175, -215, 70, -145, 35, P(SKIN_D, a, stroke=4))
        c.restore()
        return
    rrect(c, -155, -330, 155, -10, 80, P(SKIN, a))
    pol = polish or [0] * 5
    for i, (fx, L) in enumerate(FING):
        Lc = L * (1 - 0.62 * curl)
        tip = -300 - Lc
        fc = ACC if hi and (i + 1) in hi else SKIN
        rrect(c, fx - 33, tip, fx + 33, -250, 33, P(mix(SKIN, fc, 0.55) if fc != SKIN else SKIN, a))
        if curl < 0.6:
            g_, b_ = (per or {}).get(i + 1, (grow, bitten))
            nail(c, fx, tip + 74, 46, g_, b_, a, pol[i + 1], hang and i == 1)
        if bandage_ > 0 and i == 1:
            rrect(c, fx - 40, tip + 60, fx + 40, tip + 120, 10, P('#e3c9a0', a * bandage_))
            for j in range(3):
                c.drawCircle(fx - 18 + j * 18, tip + 90, 3.5, P('#b89a70', a * bandage_))
    c.save()
    c.translate(-150, -120)
    c.rotate(-38 + 30 * curl)
    tc = ACC if hi and 0 in hi else SKIN
    rrect(c, -36, -200, 36, 10, 36, P(mix(SKIN, tc, 0.55) if tc != SKIN else SKIN, a))
    if curl < 0.6:
        nail(c, 0, -126, 50, grow, bitten, a, pol[0])
    c.restore()
    c.restore()


def hand_r(c, x, y, s=1.0, rot=0.0, a=1.0, sleeve=SLEEVE):
    """ep07's reaching arm, mirrored so it comes in from the right; (x, y) = fingertips."""
    c.save()
    c.translate(x, y)
    c.scale(-1, 1)
    hand(c, 0, 0, s, rot, a, sleeve)
    c.restore()


def side_hand(c, x, y, s=1.0, curl=0.0, a=1.0, sleeve=SLEEVE, flip=False, glow=0.0):
    """a hand seen from the side for a handshake: arm from the left (flip: from the right); (x, y) = palm centre.
    curl 0..1 folds the fingers in (hiding the nails)."""
    c.save()
    c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(40, 0, 160, P(ACC, 0.2 * glow * a, blur=50))
    rrect(c, -640, -56, -100, 56, 46, P(sleeve, a))
    rrect(c, -130, -50, 40, 50, 40, P(SKIN, a))
    L = lerp(110, 20, curl)
    for j in range(4):
        y0 = -44 + j * 23
        rrect(c, 20, y0, 20 + L, y0 + 20, 10, P(SKIN if j % 2 else SKIN_D, a))
        if curl < 0.5:
            rrect(c, 20 + L - 22, y0 + 3, 20 + L - 2, y0 + 17, 6, P(BEDC, a))
    rrect(c, -40, -86, 70, -50, 18, P(SKIN, a))
    c.restore()


def mouth_shot(c, t, st, k, buzz=0.0, glow=0.3, x=760, y=560, s=1.1, ugh=0.0):
    """head in profile with a hand drifting toward the mouth (k 0..1)."""
    head(c, x, y, s, t, buzz=buzz, brain_glow=glow)
    mx, my = x + 172 * s, y + 70 * s
    hx = lerp(1700, mx + 30, eio(clamp(k)))
    hy = lerp(980, my + 10, eio(clamp(k)))
    hand_r(c, hx, hy, 0.9, lerp(-40, -20, k))
    if ugh > 0:
        for i in range(3):
            ph = (t * 1.6 + i / 3) % 1.0
            c.drawCircle(mx, my, 50 + ph * 160, P('#b7d36b', ugh * 0.7 * (1 - ph), stroke=7))


def bottle(c, x, y, s=1.0, a=1.0, brush=0.0):
    """a small plain polish bottle, (x, y) = bottom centre. No label."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -90, -190, 90, 0, 40, P('#dfeee8', 0.35 * a))
    rrect(c, -78, -150, 78, -12, 32, P(POLISH, 0.75 * a))
    rrect(c, -90, -190, 90, 0, 40, P('#ffffff', 0.7 * a, stroke=4))
    c.drawLine(-50, -170, -50, -40, P('#ffffff', 0.5 * a, stroke=10))
    rrect(c, -40, -320, 40, -186, 14, P('#2b3a40', a))
    if brush > 0:
        c.drawLine(0, -186, 0, -186 - 220 * brush, P('#2b3a40', a, stroke=10))
    c.restore()


def ruler(c, x, y0, y1, mm, a=1.0, label_=True):
    """vertical ruler from y1 (bottom, 0 mm) up to y0, one tick per mm (mm = px per mm)."""
    rrect(c, x - 60, y0 - 20, x + 60, y1 + 20, 10, P('#e8d9a6', 0.95 * a))
    n = int((y1 - y0) / mm)
    for i in range(n + 1):
        yy = y1 - i * mm
        L = 44 if i % 10 == 0 else (30 if i % 5 == 0 else 18)
        c.drawLine(x - 60, yy, x - 60 + L, yy, P('#3a3220', a, stroke=3))
        if label_ and i % 10 == 0 and i > 0:
            text(c, '%d' % (i // 10), x + 22, yy + 10, 28, 'black', '#3a3220', a)


def nail_close(c, x, y, s=1.0, free=0.0, bitten=0.0, a=1.0, hang=0.0, cuts=0.0, glow=0.0):
    """one big fingertip seen from the back, (x, y) = cuticle; free in px at s=1."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, -120, 260, P(ACC, 0.18 * glow * a, blur=70))
    rrect(c, -130, -250, 130, 700, 120, P(shader=lin(0, 120, 0, 420, [(SKIN, a), (SKIN, 0.0)])))
    nail(c, 0, 0, 190, free, bitten, a, 0, 0)
    if hang > 0:
        p = skia.Path()
        p.moveTo(98, -20)
        p.lineTo(98 + 40 * hang, -60 * hang - 20)
        p.lineTo(110, -10)
        p.close()
        c.drawPath(p, P('#e8eef4', a))
        c.drawPath(p, P(WARN, a * 0.9, stroke=4))
    if cuts > 0:
        for (cx_, cy_) in ((-118, -60), (-112, 40), (116, 10), (120, -110)):
            c.drawLine(cx_ - 10, cy_ - 8, cx_ + 10, cy_ + 8, P(SMOKE, a * cuts, stroke=6))
    c.restore()


def germ(c, x, y, r, t=0.0, a=1.0, color=WARN, seed=0):
    if a <= 0:
        return
    wob = math.sin(t * 3 + seed) * r * 0.08
    for j in range(7):
        ang = j * math.pi * 2 / 7 + t * 0.6 + seed
        c.drawCircle(x + math.cos(ang) * (r + wob), y + math.sin(ang) * (r + wob), r * 0.22, P(color, a))
    c.drawCircle(x, y, r, P(color, 0.9 * a))
    c.drawCircle(x - r * 0.3, y - r * 0.25, r * 0.2, P('#ffffff', 0.35 * a))


def germ_cloud(c, x, y, spread, n, t, k=1.0, a=1.0, seed=4, r=18):
    rnd = random.Random(seed)
    for i in range(n):
        if i / n >= k:
            break
        gx = x + rnd.uniform(-spread, spread) + math.sin(t * 0.9 + i) * 10
        gy = y + rnd.uniform(-spread * 0.6, spread * 0.6) + math.cos(t * 0.8 + i) * 10
        germ(c, gx, gy, r * rnd.uniform(0.7, 1.2), t, a, seed=i)


def tooth(c, x, y, s=1.0, a=1.0, chip=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-90, -120)
    p.cubicTo(-90, -190, 90, -190, 90, -120)
    p.cubicTo(95, -40, 70, 20, 55, 120)
    p.cubicTo(45, 160, 20, 150, 15, 90)
    p.lineTo(-15, 90)
    p.cubicTo(-20, 150, -45, 160, -55, 120)
    p.cubicTo(-70, 20, -95, -40, -90, -120)
    p.close()
    c.drawPath(p, P('#f3f1ea', a))
    if chip > 0:
        q = skia.Path()
        q.moveTo(30, -175)
        q.lineTo(95, -175)
        q.lineTo(95, -95)
        q.lineTo(70, -110)
        q.lineTo(55, -140)
        q.close()
        c.save()
        c.clipPath(p, doAntiAlias=True)
        c.drawPath(q, P('#0c2328', a * chip))
        c.restore()
        c.drawLine(55, -140, 70, -110, P(WARN, a * chip, stroke=5))
    c.restore()


def cal_page(c, x, y, s=1.0, a=1.0, month='MARCH', day='6', circ=0.0, q=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -230, -230, 230, 230, 28, P('#000000', 0.35 * a, blur=18))
    rrect(c, -220, -220, 220, 220, 26, P('#eef6f5', a))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-220, -220, 220, 220), 26, 26), doAntiAlias=True)
    c.drawRect(skia.Rect(-220, -220, 220, -120), P(WARN, a))
    c.restore()
    text(c, month if not q else '???', 0, -150, 58, 'black', '#ffffff', a)
    text(c, day if not q else '?', 0, 130, 220, 'anton', '#0b1c1f', a)
    if circ > 0:
        c.drawArc(skia.Rect(-150, -100, 150, 190), -100, 360 * clamp(circ), False, P(ACC, a, stroke=16))
    c.restore()


def sball(c, x, y, r=90, squish=0.0, a=1.0, color='#ffb86b'):
    c.drawOval(skia.Rect(x - r * (1 + 0.3 * squish), y - r * (1 - 0.35 * squish), x + r * (1 + 0.3 * squish),
                         y + r * (1 - 0.35 * squish)), P(color, a))
    c.drawCircle(x - r * 0.35, y - r * 0.35 * (1 - 0.35 * squish), r * 0.22, P('#ffffff', 0.35 * a))


def spinner(c, x, y, r=110, t=0.0, a=1.0, speed=2.0):
    c.save()
    c.translate(x, y)
    c.rotate(math.degrees(t * speed))
    for j in range(3):
        ang = j * 2 * math.pi / 3
        px, py = math.cos(ang) * r * 0.62, math.sin(ang) * r * 0.62
        c.drawLine(0, 0, px, py, P('#5d6b78', a, stroke=r * 0.5))
        c.drawCircle(px, py, r * 0.36, P('#7d8b98', a))
        c.drawCircle(px, py, r * 0.16, P('#2b3a40', a))
    c.drawCircle(0, 0, r * 0.26, P('#aab4bc', a))
    c.restore()


def sam(c, x, floor, h=380, pose=None, flip=False, a=1.0):
    person(c, x, floor, h, pose=pose, body=SAM, flip=flip, alpha=a, band=False)


POSE_LAUGH = dict(larm=30, larm2=110, rarm=-30, rarm2=-110)


def living(c, t, st, zoom=(1.0, 1.06), fx=960, fy=600):
    room_bg(c, t, 0.35, 0.0)
    window(c, 1320, 160, 1700, 440, ('#2a3358', '#7a6a8a'), moon_=True)
    c.drawRect(skia.Rect(0, 820, W, H), P('#0b1517'))


def note_rows(c, x, y, rows, k, a=1.0, w=520):
    """a phone note: rows of (place, feeling) appearing with k (0..1 over the rows)."""
    for i, (pl, fe) in enumerate(rows):
        kk = clamp(k * len(rows) - i)
        if kk <= 0:
            break
        yy = y + i * 92
        rrect(c, x - w / 2, yy - 40, x + w / 2, yy + 36, 18, P('#0b1c1f', 0.9 * a * kk))
        c.drawCircle(x - w / 2 + 40, yy - 2, 14, P(WARN, a * kk))
        text(c, pl, x - w / 2 + 76, yy + 12, 34, 'black', INK, a * kk, align='left')
        text(c, fe, x + w / 2 - 24, yy + 12, 30, 'black', GOLD, a * kk, align='right')


def bus_icon(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -150, -110, 150, 80, 28, P('#5d7a86', a))
    for j in range(4):
        rrect(c, -130 + j * 68, -90, -80 + j * 68, -30, 8, P('#9fd8ff', 0.8 * a))
    c.drawCircle(-90, 84, 26, P('#1c262b', a))
    c.drawCircle(90, 84, 26, P('#1c262b', a))
    c.restore()


def table_icon(c, x, y, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -170, -20, 170, 10, 6, P('#6a5a4a', a))
    for dx in (-140, 140):
        c.drawLine(dx, 10, dx, 110, P('#4a3c30', a, stroke=12))
    for dx in (-90, 0, 90):
        c.drawCircle(dx, -80, 30, P('#7d8b98', a))
        rrect(c, dx - 34, -52, dx + 34, -22, 14, P('#7d8b98', a))
    c.restore()


def bed_phone(c, x, y, s=1.0, a=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -180, -30, 180, 60, 18, P('#3d5560', a))
    rrect(c, -180, -70, -90, -20, 18, P('#cfd8dc', a))
    rrect(c, -80, -60, 170, -20, 16, P('#4b6a76', a))
    c.restore()
    phone(c, x + 70 * s, y - 150 * s, 0.35 * s, t, 1.0, a)


def door(c, x, y, s=1.0, a=1.0, open_=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -150, -300, 150, 0, 10, P('#0a1517', a))
    c.drawRect(skia.Rect(-150, -300, 150, 0), P(GOLD, 0.25 * a * open_))
    w = 300 * (1 - 0.7 * open_)
    c.drawPath(skia.Path.Polygon([(-150, -300), (-150 + w, -300 + 30 * open_), (-150 + w, -30 * open_), (-150, 0)], True),
               P('#6a5040', a))
    c.drawCircle(-150 + w - 26, -150, 10, P(GOLD, a))
    rrect(c, -170, -320, 170, 10, 12, P('#3a2a20', a, stroke=12))
    c.restore()


def coin_side(c, x, y, n, k=1.0, s=1.0, a=1.0):
    """n coins stacked flat seen from the side; (x, y) = bottom centre."""
    for i in range(n):
        if i / n >= k:
            break
        yy = y - i * 36 * s
        rrect(c, x - 140 * s, yy - 34 * s, x + 140 * s, yy, 10 * s, P('#d9a92a', a))
        for j in range(12):
            xx = x - 120 * s + j * 22 * s
            c.drawLine(xx, yy - 30 * s, xx, yy - 4 * s, P('#a77b17', a, stroke=3 * s))


def scolding(c, x, y, a=1.0, crossed=0.0):
    bubble(c, x, y, 560, 130, a, '#3a3530', tail=-1, label_='YOU BLEW IT.', fg='#c8bfb4', size=56)
    if crossed > 0:
        c.drawLine(x - 300, y + 50, lerp(x - 300, x + 300, clamp(crossed)), lerp(y + 50, y - 50, clamp(crossed)),
                   P(ACC, 1.0, stroke=16))


def rub(c, x, y, s, t, a=1.0, glow=1.0):
    """thumb and finger rubbing gently: two rounded tips sliding back and forth."""
    d = math.sin(t * 2.4) * 26 * s
    c.drawCircle(x, y, 170 * s, P(ACC, 0.14 * glow * a, blur=50 * s))
    c.save()
    c.translate(x, y)
    rrect(c, -360 * s, -10 * s + d * 0.2, 30 * s, 80 * s + d * 0.2, 45 * s, P(SKIN, a))
    rrect(c, -10 * s + d, -90 * s, 380 * s, 0, 45 * s, P(SKIN_D, a))
    rrect(c, 290 * s, -86 * s, 360 * s, -6 * s, 24 * s, P(BEDC, a))
    c.restore()
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0
        c.drawCircle(x, y, (60 + ph * 140) * s, P(ACC, 0.5 * glow * a * (1 - ph), stroke=4))


def group(c, x, y, n_hi, k, color, base='#3b4c52', a=1.0):
    """10 x 5 grid = one group of 134 people, drawn as 50 icons; the first n_hi light up."""
    people(c, x, y, 10, 5, n_hi, k, color, 2.4, a=a, base=base)


def handshake(c, x, y, s, curl=0.0, glow=0.0, a=1.0, open_=1.0):
    """your hand from the left meets theirs from the right. open_ 0..1 = how far the hands have met."""
    gap = lerp(260, 0, eio(clamp(open_)))
    side_hand(c, x + 110 * s + gap * s, y, s, 0.1, a, '#7a5b8a', flip=True)
    side_hand(c, x - 40 * s - gap * s * 0.3, y + 10 * s, s, curl, a, SLEEVE, glow=glow)


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # up to 3 in 10 people bite their nails
        bg(c, t)
        people(c, 960, 520, 10, 1, 3, ap(st, 0.6, 1.0), WARN, 5.0, gapx=150)
        big(c, '3 IN 10', 960, 300, 150, WARN, st, 1.2)
        note(c, 'UP TO 3 IN 10 PEOPLE IN THE US', 960, 760, ap(st, 1.6), align='center')
        vignette(c, 0.5)

    def B(c, t, st):     # you're one of them; today you stop
        bg(c, t, k=0.2)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        fhand(c, 760, 900, 1.25, 0, 1.0)
        c.restore()
        big(c, 'TODAY,', 1400, 430, 110, INK, st, 0.9, box=False)
        big(c, 'YOU STOP.', 1400, 580, 130, ACC, st, 1.4, box=False)
        vignette(c, 0.5)

    def Cc(c, t, st):    # how fast do they grow back, when does the habit let go
        bg(c, t)
        k = ap(st, 0.1, 0.5)
        ruler(c, 560, 260, 700, 12, k)
        nail_close(c, 760, 720, 0.6, lerp(0, 50, ap(st, 0.6, 2.0)), 0.3, k)
        title(c, 'HOW FAST?', 640, 200, 70, ACC, ap(st, 0.5))
        cal_page(c, 1360, 470, 0.85, ap(st, 1.4), q=True)
        title(c, 'WHEN DOES IT LET GO?', 1360, 820, 60, GOLD, ap(st, 1.8))
        vignette(c, 0.5)

    def D(c, t, st):     # your reason is simple: every handshake, you curl your fingers
        party_bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.12, eio(clamp(st / 5.0))))
        handshake(c, 960, 520, 1.1, curl=ap(st, 1.6, 0.8), open_=ap(st, 0.2, 1.0))
        c.restore()
        tag(c, 'YOUR REASON', 960, 230, 56, ap(st, 0.2), GOLD)
        tag(c, 'HIDING YOUR NAILS', 960, 820, 50, ap(st, 2.2), WARN)
        vignette(c, 0.55)

    def E(c, t, st):     # you want to shake a hand with your fingers open
        party_bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.04, 1.1, eio(clamp(st / 3.0))))
        handshake(c, 960, 520, 1.1, curl=lerp(1.0, 0.0, ap(st, 0.4, 0.8)), glow=ap(st, 0.8), open_=1.0)
        c.restore()
        tag(c, 'FINGERS OPEN', 960, 820, 56, ap(st, 1.0), ACC)
        vignette(c, 0.55)

    def F(c, t, st):     # researchers found one date worth circling
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        cal_page(c, 960, 480, 1.0, back(ap(st, 0.1, 0.5)), q=True, circ=ap(st, 1.0, 1.2))
        c.restore()
        title(c, 'ONE DATE', 960, 840, 90, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    def G(c, t, st):     # day by day
        bg(c, t)
        for i, tg in enumerate(['DAY 1', 'WEEK 3', 'DAY 66']):
            day_card(c, tg, 520 + i * 440, 540, 0.75, back(ap(st, 0.15 + i * 0.35, 0.45)))
        title(c, 'DAY BY DAY', 960, 230, 100, INK, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: DAY 1 =======================
def scene_c1(C):
    def A(c, t, st):     # your hand keeps rising (thumbnail left)
        bg(c, t, k=0.25)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.1, eio(clamp(st / 4.0))))
        rise = math.sin(clamp(st / 3.0) * math.pi) * 40
        fhand(c, 960, 900 - rise, 1.35, 0, 1.0)
        c.restore()
        vignette(c, 0.55)

    def B(c, t, st):     # on the bus, in a meeting, in bed scrolling
        bg(c, t)
        spots = [(bus_icon, 'THE BUS'), (table_icon, 'A MEETING'), (bed_phone, 'IN BED')]
        for i, (fn, lab) in enumerate(spots):
            k = back(ap(st, 0.1 + i * 0.7, 0.45))
            if k <= 0:
                continue
            x = 420 + i * 540
            if fn is bed_phone:
                fn(c, x, 560, 1.0 * clamp(k), clamp(k), t)
            else:
                fn(c, x, 540, 1.0 * clamp(k), clamp(k))
            text(c, '!', x + 150, 360, 90, 'anton', WARN, clamp(k))
            tag(c, lab, x, 760, 44, clamp(k))
        vignette(c, 0.5)

    def Cc(c, t, st):    # you didn't even notice
        bg(c, t)
        mouth_shot(c, t, st, lerp(0.3, 0.95, eio(clamp(st / 2.4))), glow=0.15)
        tag(c, 'AUTOPILOT', 1450, 280, 60, ap(st, 0.8), WARN)
        vignette(c, 0.5)

    def D(c, t, st):     # dermatologists: the triggers are usually the same
        bg(c, t)
        for i in range(4):
            x = 330 + i * 420
            rrect(c, x - 170, 380, x + 170, 700, 28, P('#04100f', 0.8 * ap(st, 0.2 + i * 0.15)))
            rrect(c, x - 170, 380, x + 170, 700, 28, P(DIM, ap(st, 0.2 + i * 0.15), stroke=3))
            text(c, '?', x, 590, 150, 'anton', DIM, ap(st, 0.2 + i * 0.15))
        title(c, 'THE TRIGGERS', 960, 290, 90, INK, ap(st, 0.5))
        vignette(c, 0.5)

    def E(c, t, st):     # boredom, stress, anxiety, a hangnail
        bg(c, t)
        labs = ['BOREDOM', 'STRESS', 'ANXIETY', 'HANGNAIL']
        for i, lab in enumerate(labs):
            k = ap(st, 0.05 + i * 0.5, 0.3)
            x = 330 + i * 420
            rrect(c, x - 170, 380, x + 170, 700, 28, P('#04100f', 0.8))
            rrect(c, x - 170, 380, x + 170, 700, 28, P(WARN if k > 0.5 else DIM, 1.0, stroke=3))
            if k <= 0:
                text(c, '?', x, 590, 150, 'anton', DIM, 1.0)
                continue
            if i == 0:
                clock(c, x, 520, 90, t, 0.2, k)
            elif i == 1:
                craving(c, x - 130, 450, x + 130, 600, t, 1.0, k, waves=4, decay=0.95)
            elif i == 2:
                heart(c, x, 520, 130, t, 120, a=k)
            else:
                rrect(c, x - 55, 430, x + 55, 620, 50, P(SKIN, k))
                nail(c, x, 540, 76, 0, 0.5, k, 0, 0)
                p = skia.Path()
                p.moveTo(x + 40, 530)
                p.lineTo(x + 70, 490)
                p.lineTo(x + 50, 540)
                p.close()
                c.drawPath(p, P(WARN, k))
            text(c, lab, x, 660, 36, 'black', INK, k)
        vignette(c, 0.5)

    def F(c, t, st):     # you start a note on your phone
        bg(c, t)
        c.save()
        cam(c, 960, 540, lerp(1.0, 1.05, eio(clamp(st / 3.0))))
        phone(c, 700, 540, 1.6, t, 0.8, 1.0)
        c.restore()
        title(c, 'WRITE IT DOWN', 1360, 500, 90, ACC, ap(st, 0.4))
        vignette(c, 0.5)

    rows = [('BUS 8:10', 'BORED'), ('MEETING', 'STRESSED'), ('EMAIL', 'ANXIOUS'), ('IN BED', 'BORED')]

    def G(c, t, st):     # where you are and how you feel
        bg(c, t)
        note_rows(c, 960, 340, rows, clamp(st / 3.2))
        label(c, 'WHERE YOU ARE', 760, 260, 34, DIM, ap(st, 0.2))
        label(c, 'HOW YOU FEEL', 1130, 260, 34, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):    # awareness training, step one
        bg(c, t)
        note_rows(c, 620, 360, rows, 1.0, 0.5, 440)
        title(c, 'AWARENESS', 1380, 450, 100, INK, ap(st, 0.2))
        title(c, 'TRAINING', 1380, 570, 100, ACC, ap(st, 0.5))
        tag(c, 'STEP 1', 1380, 700, 50, ap(st, 1.0), GOLD)
        vignette(c, 0.5)

    def I(c, t, st):     # Sam watches you type and laughs
        living(c, t, st)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        couch(c, 960, 860, 1.0)
        you(c, 840, 760, 330, pose=dict(POSE_SIT, rarm=80, rarm2=110))
        phone(c, 920, 560, 0.25, t, 1.0)
        sam(c, 1100, 760, 330, pose=dict(POSE_SIT, **POSE_LAUGH), flip=True)
        c.restore()
        tag(c, 'SAM', 1100, 330, 44, ap(st, 0.3), SAM)
        bubble(c, 1340, 300, 280, 100, back(ap(st, 0.8, 0.4)), SAM, tail=-1, label_='HA!', size=54)
        vignette(c, 0.55)

    def J(c, t, st):     # tomorrow: a plan that tastes terrible
        bg(c, t)
        bottle(c, 760, 780, 1.4, back(ap(st, 0.2, 0.5)))
        title(c, 'TOMORROW:', 1330, 450, 80, DIM, ap(st, 0.5))
        title(c, 'A PLAN THAT', 1330, 570, 80, INK, ap(st, 0.9))
        title(c, 'TASTES TERRIBLE', 1330, 690, 80, GOLD, ap(st, 1.3))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: DAY 2 =======================
def scene_c2(C):
    def A(c, t, st):     # you cut them short
        bg(c, t)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        fhand(c, 960, 900, 1.3, lerp(26, 0, ap(st, 0.8, 1.4)), 0.6)
        c.restore()
        tag(c, 'CUT SHORT', 1500, 300, 56, ap(st, 0.6), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # less nail, less to bite
        bg(c, t)
        nail_close(c, 620, 700, 0.9, 90, 0.0, ap(st, 0.1))
        nail_close(c, 1300, 700, 0.9, 8, 0.0, ap(st, 0.6))
        cross(c, 620, 470, 160, ap(st, 1.4, 0.5), WARN, 0.9, width=14)
        title(c, 'LESS TO BITE', 960, 230, 90, ACC, ap(st, 1.0))
        vignette(c, 0.5)

    def Cc(c, t, st):    # paint on a clear, bitter polish
        bg(c, t)
        k = clamp(st / 2.4)
        pol = [clamp(k * 5 - i) for i in range(5)]
        fhand(c, 760, 900, 1.2, 0, 0.5, polish=pol)
        bottle(c, 1500, 800, 1.2, 1.0, brush=0.0)
        tag(c, 'BITTER POLISH', 1500, 330, 56, ap(st, 0.5), GOLD)
        vignette(c, 0.5)

    def D(c, t, st):     # safe, but awful-tasting
        bg(c, t)
        bottle(c, 620, 800, 1.5, 1.0)
        label(c, 'OVER THE COUNTER', 620, 860, 34, DIM, ap(st, 0.2))
        check(c, 1120, 470, 110, ap(st, 0.6, 0.5))
        title(c, 'SAFE', 1300, 500, 90, ACC, ap(st, 0.6), f='anton')
        title(c, 'AWFUL-TASTING', 1300, 680, 80, WARN, ap(st, 1.4))
        vignette(c, 0.5)

    def E(c, t, st):     # ten minutes later, a finger drifts to your mouth
        bg(c, t)
        mouth_shot(c, t, st, lerp(0.1, 0.92, eio(clamp(st / 2.6))))
        clock(c, 1500, 300, 90, t, 0.4)
        tag(c, '10 MIN LATER', 1500, 460, 44, ap(st, 0.2))
        vignette(c, 0.5)

    def F(c, t, st):     # Ugh.
        bg(c, t)
        x, y = shake(t, 6 * (1 - clamp(st / 1.0)))
        c.save()
        c.translate(x, y)
        mouth_shot(c, t, 0, 0.95, buzz=0.4, ugh=1.0)
        c.restore()
        big(c, 'UGH.', 1450, 330, 160, '#b7d36b', st, 0.0)
        vignette(c, 0.5)

    def G(c, t, st):     # Sam is crying laughing on the couch
        living(c, t, st)
        c.save()
        cam(c, 1000, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        couch(c, 1100, 860, 1.0)
        sam(c, 1100, 760, 330, pose=dict(POSE_SIT, **POSE_LAUGH), flip=True)
        you(c, 640, 860, 380, pose=dict(rarm=60, rarm2=120))
        c.restore()
        bubble(c, 1300, 290, 360, 100, back(ap(st, 0.3, 0.4)), SAM, tail=-1, label_='HAHAHA', size=50)
        vignette(c, 0.55)

    def Hh(c, t, st):    # but it worked; your hand dropped
        bg(c, t)
        drop = eio(ap(st, 0.3, 0.8))
        fhand(c, 760, lerp(900, 1200, drop), 1.2, 0, 0.5, polish=[1] * 5)
        arrow(c, 1300, 360, 300, ap(st, 0.3), ACC)
        title(c, 'IT WORKED', 1450, 820, 90, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    def I(c, t, st):     # chipped teeth, jaw strain
        bg(c, t)
        tooth(c, 620, 560, 1.4, ap(st, 0.1), chip=ap(st, 0.8, 0.4))
        tag(c, 'CHIPPED TEETH', 620, 840, 48, ap(st, 0.9), WARN)
        k = ap(st, 2.4)
        p = skia.Path()
        p.moveTo(1150, 400)
        p.cubicTo(1150, 640, 1280, 720, 1500, 720)
        p.lineTo(1640, 660)
        c.drawPath(p, P(INK, 0.8 * k, stroke=14))
        for i in range(3):
            ph = (t * 1.4 + i / 3) % 1.0
            c.drawCircle(1250, 640, 40 + ph * 120, P(WARN, 0.6 * k * (1 - ph), stroke=5))
        tag(c, 'JAW STRAIN', 1400, 840, 48, ap(st, 2.8), WARN)
        note(c, 'DENTISTS', 960, 200, ap(st, 0.2), align='center')
        vignette(c, 0.5)

    def J(c, t, st):     # the real test comes at your desk, two days from now
        office(c, t, st, 0.2, hh=10, mm=0)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        desk(c, 1060, 860, 1.0, t, 0.8)
        chair_person(c, 760, 860, 340, t)
        c.restore()
        tag(c, 'THE REAL TEST', 1500, 560, 56, ap(st, 0.4), GOLD)
        tag(c, 'DAY 4', 1500, 680, 50, ap(st, 0.9))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 4 =======================
def scene_c3(C):
    def A(c, t, st):     # then you feel it: a hangnail
        office(c, t, st, 0.2, hh=2, mm=30)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        desk(c, 1060, 860, 1.0, t, 0.8)
        chair_person(c, 760, 860, 340, t, pose=dict(rarm=100, rarm2=150))
        c.restore()
        tag(c, 'HANGNAIL', 1500, 600, 60, ap(st, 2.0), WARN)
        vignette(c, 0.55)

    def B(c, t, st):     # a tiny flap of skin
        bg(c, t)
        c.save()
        cam(c, 1060, 600, lerp(1.0, 1.15, eio(clamp(st / 3.0))))
        nail_close(c, 960, 700, 1.3, 0, 0.3, 1.0, hang=ap(st, 0.3, 0.6))
        c.restore()
        callout(c, 1130, 640, 1400, 480, 'TINY FLAP', ap(st, 0.8), WARN)
        vignette(c, 0.5)

    def Cc(c, t, st):    # your hand is already rising
        bg(c, t)
        mouth_shot(c, t, st, lerp(0.2, 0.8, eio(clamp(st / 2.4))), buzz=0.6)
        craving(c, 1250, 200, 1800, 380, t, clamp(st / 2.4), 1.0, waves=3, decay=1.0)
        vignette(c, 0.5)

    def D(c, t, st):     # five seconds: what do you do?
        bg(c, t)
        n = max(1, 5 - int(st / 0.45))
        ring(c, 960, 470, 190, 1 - clamp(st / 2.2), '', GOLD, 1.0, width=24, value='%d' % n)
        title(c, 'WHAT DO YOU DO?', 960, 820, 100, INK, ap(st, 0.6))
        vignette(c, 0.5)

    def E(c, t, st):     # option 1: make a fist
        bg(c, t)
        fhand(c, 700, 980, 1.2, 0, 0.3, fist=1.0, heal=ap(st, 0.6))
        tag(c, 'OPTION 1', 1350, 380, 44, ap(st, 0.1), GOLD)
        title(c, 'MAKE A FIST', 1350, 520, 100, ACC, ap(st, 0.3))
        label(c, 'UNTIL THE URGE PASSES', 1350, 610, 40, INK, ap(st, 1.0))
        vignette(c, 0.5)

    def F(c, t, st):     # option 2: give your hands a job
        bg(c, t)
        sball(c, 560, 560, 130, 0.5 + 0.5 * math.sin(t * 3), ap(st, 0.6))
        spinner(c, 960, 560, 130, t, ap(st, 1.6), 6.0)
        tag(c, 'OPTION 2', 1450, 380, 44, ap(st, 0.1), GOLD)
        title(c, 'GIVE YOUR', 1450, 520, 90, INK, ap(st, 0.3))
        title(c, 'HANDS A JOB', 1450, 630, 90, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    def G(c, t, st):     # option 3: cover that finger with a bandage
        bg(c, t)
        fhand(c, 700, 900, 1.2, 0, 0.3, bandage_=ap(st, 0.4, 0.5))
        tag(c, 'OPTION 3', 1350, 380, 44, ap(st, 0.1), GOLD)
        title(c, 'COVER IT', 1350, 520, 110, ACC, ap(st, 0.3))
        vignette(c, 0.5)

    def Hh(c, t, st):    # you grab the stress ball and squeeze
        bg(c, t)
        sq = 0.5 + 0.5 * math.sin(clamp(st / 2.0) * math.pi * 3)
        sball(c, 960, 600, 190, sq, 1.0)
        fhand(c, 960, 860, 1.0, 0, 0.2, fist=1.0)
        tag(c, 'SQUEEZE', 960, 820, 60, ap(st, 0.3), ACC)
        vignette(c, 0.5)

    def I(c, t, st):     # rises, peaks, fades
        bg(c, t)
        k = clamp(st / 2.4)
        craving(c, 300, 300, 1620, 760, t, k, 1.0, waves=1, decay=1.0)
        for i, (lab, u) in enumerate((('RISES', 0.2), ('PEAKS', 0.5), ('FADES', 0.85))):
            label(c, lab, 300 + u * 1320, 840, 44, WARN if i < 2 else ACC, ap(st, 0.1 + u * 2.4))
        vignette(c, 0.5)

    def J(c, t, st):     # you won that round
        bg(c, t)
        fhand(c, 760, 900, 1.2, 4, lerp(0.3, 0.1, ap(st, 0.3, 2.0)), heal=ap(st, 0.3))
        title(c, 'ROUND 1:', 1380, 460, 80, DIM, ap(st, 0.2))
        title(c, 'YOU', 1380, 590, 120, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: WEEK 1 =======================
def scene_c4(C):
    def A(c, t, st):     # your skin finally gets a break
        bg(c, t)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        fhand(c, 960, 900, 1.3, 4, lerp(0.6, 0.15, ap(st, 0.5, 3.0)), heal=ap(st, 1.0))
        c.restore()
        vignette(c, 0.5)

    def B(c, t, st):     # every bite used to leave tiny cuts
        bg(c, t)
        nail_close(c, 960, 720, 1.2, 0, 0.6, 1.0, cuts=ap(st, 0.4, 0.8))
        callout(c, 830, 640, 520, 420, 'TINY CUTS', ap(st, 1.0), SMOKE, align='right')
        vignette(c, 0.5)

    def Cc(c, t, st):    # broken skin is an open door for germs
        bg(c, t)
        door(c, 760, 780, 1.4, 1.0, ap(st, 0.2, 0.8))
        k = ap(st, 0.8, 1.6)
        for i in range(6):
            u = clamp(k * 1.4 - i * 0.12)
            germ(c, lerp(1400, 780, u), 560 + math.sin(i * 2.1) * 120, 20, t, u, seed=i)
        title(c, 'AN OPEN DOOR', 1250, 850, 80, WARN, ap(st, 0.6))
        vignette(c, 0.5)

    def D(c, t, st):     # bacteria can cause a staph infection
        bg(c, t)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.1, eio(clamp(st / 3.0))))
        nail_close(c, 760, 720, 1.1, 0, 0.6, 1.0, cuts=1.0)
        germ_cloud(c, 1200, 520, 160, 10, t, ap(st, 0.2, 1.0))
        c.restore()
        tag(c, 'STAPH INFECTION', 1350, 820, 50, ap(st, 1.2), WARN)
        vignette(c, 0.5)

    def E(c, t, st):     # mouth to fingers, and back again
        bg(c, t)
        mouth_shot(c, t, st, 0.6, x=700)
        k = (st * 0.5) % 1.0
        p0, p1 = (700 + 172 * 1.1, 560 + 77), (1290, 760)
        for i in range(5):
            u = (k + i / 5) % 1.0
            germ(c, lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) - math.sin(u * math.pi) * 120, 14, t, 0.9 * ap(st, 0.3), seed=i)
        label(c, 'MOUTH', 860, 380, 40, INK, ap(st, 0.4))
        label(c, 'FINGERS', 1500, 880 - 60, 40, INK, ap(st, 0.8))
        vignette(c, 0.5)

    def F(c, t, st):     # door handles, your phone, the bus rail
        bg(c, t)
        items = ['DOOR HANDLES', 'YOUR PHONE', 'THE BUS RAIL']
        for i, lab in enumerate(items):
            k = back(ap(st, 0.6 + i * 0.6, 0.4))
            if k <= 0:
                continue
            x = 420 + i * 540
            kk = clamp(k)
            if i == 0:
                rrect(c, x - 30, 380, x + 30, 640, 20, P('#5d6b78', kk))
                rrect(c, x - 30, 460, x + 120, 500, 20, P('#aab4bc', kk))
            elif i == 1:
                phone(c, x, 520, 0.6, t, 0.6, kk)
            else:
                c.drawLine(x - 160, 420, x + 160, 420, P('#aab4bc', kk, stroke=22))
                for dx in (-120, 120):
                    c.drawLine(x + dx, 420, x + dx, 660, P('#7d8b98', kk, stroke=14))
            germ_cloud(c, x, 520, 110, 6, t, kk, kk, seed=i + 7, r=14)
            tag(c, lab, x, 790, 44, kk)
        vignette(c, 0.5)

    def G(c, t, st):     # CDC: germs spread when unwashed hands touch your mouth
        bg(c, t)
        mouth_shot(c, t, st, 0.85, x=700)
        germ_cloud(c, 1100, 760, 90, 6, t, 1.0, ap(st, 0.2), seed=3, r=14)
        tag(c, 'CDC', 1500, 300, 50, ap(st, 0.2), SKY)
        title(c, 'UNWASHED HANDS', 1500, 460, 70, INK, ap(st, 0.6))
        title(c, 'TO YOUR MOUTH', 1500, 560, 70, WARN, ap(st, 1.0))
        vignette(c, 0.5)

    def Hh(c, t, st):    # redness, pain or swelling: see a doctor
        bg(c, t)
        for i, lab in enumerate(['REDNESS', 'PAIN', 'SWELLING']):
            tag(c, lab, 420 + i * 540, 420, 60, ap(st, 0.2 + i * 0.5), WARN)
        title(c, 'SEE A DOCTOR', 960, 650, 120, INK, ap(st, 1.9))
        vignette(c, 0.5)

    def I(c, t, st):     # calmer hands; how long until they grow back?
        bg(c, t)
        fhand(c, 760, 900, 1.2, 4, 0.1, heal=0.8)
        ruler(c, 1360, 260, 760, 10, ap(st, 0.8))
        text(c, '?', 1560, 560, 200, 'anton', GOLD, ap(st, 1.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: WEEK 3 =======================
def scene_c5(C):
    def A(c, t, st):     # you check them every morning
        bg(c, t, k=0.2)
        streak(c, 360, 1560, 230, 21, t, lit=clamp(st / 2.4))
        label(c, '21 MORNINGS', 960, 320, 40, DIM, ap(st, 0.6))
        c.save()
        cam(c, 960, 640, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        fhand(c, 960, 960, 1.0, 8, 0.05, heal=0.4)
        c.restore()
        vignette(c, 0.5)

    def B(c, t, st):     # Sam holds up a ruler: anything?
        living(c, t, st)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        you(c, 700, 860, 380)
        sam(c, 1220, 860, 380, pose=dict(larm=-150, larm2=-170), flip=True)
        c.save()
        c.translate(1400, 420)
        c.rotate(6)
        ruler(c, 0, -160, 160, 10, 1.0, label_=False)
        c.restore()
        c.restore()
        bubble(c, 1400, 220, 380, 100, back(ap(st, 0.5, 0.4)), SAM, tail=-1, label_='ANYTHING?', size=46)
        vignette(c, 0.55)

    def Cc(c, t, st):    # how much does a fingernail grow in a month?
        bg(c, t)
        nail_close(c, 760, 760, 1.0, 20, 0.0, 1.0)
        ruler(c, 1060, 260, 760, 12, 1.0)
        title(c, 'IN 1 MONTH?', 1450, 520, 100, GOLD, ap(st, 0.4))
        vignette(c, 0.5)

    def D(c, t, st):     # Guess.
        bg(c, t)
        nail_close(c, 760, 760, 1.0, 20, 0.0, 0.5)
        guess_ring(c, 1350, 500, st, 0.1, C.dur - st + st)
        title(c, 'GUESS.', 1350, 800, 110, GOLD, ap(st, 0.1))
        vignette(c, 0.5)

    def E(c, t, st):     # about 3.5 millimeters
        bg(c, t)
        mm = 40
        g = ap(st, 0.1, 1.2) * 3.5 * mm
        base = 800 - 190 * 1.15
        ruler(c, 1060, base - 8 * mm, base, mm, 1.0, label_=False)
        nail_close(c, 760, 800, 1.0, g, 0.0, 1.0, glow=ap(st, 1.0))
        c.drawLine(860, base, 1000, base, P(INK, 0.6, stroke=3))
        c.drawLine(860, base - g, 1000, base - g, P(ACC, 0.95, stroke=5))
        big(c, '3.5 MM', 1480, 560, 140, ACC, st, 0.7)
        note(c, 'ABOUT, PER MONTH', 1480, 640, ap(st, 1.2), align='center')
        vignette(c, 0.5)

    def F(c, t, st):     # two coins stacked flat, in a whole month
        bg(c, t)
        coin_side(c, 700, 700, 2, ap(st, 0.2, 0.8), 2.2)
        title(c, '2 COINS', 1380, 480, 120, GOLD, ap(st, 0.4))
        label(c, 'STACKED FLAT', 1380, 570, 44, INK, ap(st, 0.8))
        label(c, 'IN A WHOLE MONTH', 1380, 660, 44, DIM, ap(st, 1.6))
        vignette(c, 0.5)

    def G(c, t, st):     # six months to replace itself
        bg(c, t)
        k = ap(st, 0.6, 2.4)
        for i in range(6):
            x = 360 + i * 240
            kk = clamp(k * 6 - i)
            nail_close(c, x, 720, 0.45, 40 * kk, 0.6 * (1 - kk), 1.0)
            label(c, 'MONTH %d' % (i + 1), x, 520, 30, ACC if kk >= 1 else DIM, 1.0)
        title(c, '6 MONTHS', 960, 250, 110, INK, ap(st, 0.3))
        note(c, 'FOR A NEW FINGERNAIL', 960, 320, ap(st, 0.8), align='center')
        vignette(c, 0.5)

    def Hh(c, t, st):    # slower than you hoped
        bg(c, t)
        clock(c, 760, 500, 200, t, 0.05)
        title(c, 'SLOWER THAN', 1350, 460, 90, INK, ap(st, 0.2))
        title(c, 'YOU HOPED', 1350, 570, 90, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    def I(c, t, st):     # the biggest change is in your head
        bg(c, t)
        c.save()
        cam(c, 760, 520, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        head(c, 760, 560, 1.2, t, brain_glow=lerp(0.3, 1.0, ap(st, 1.6, 1.5)), sparks=ap(st, 1.6, 1.5))
        c.restore()
        title(c, 'THE BIGGEST', 1400, 440, 80, INK, ap(st, 0.3))
        title(c, 'CHANGE?', 1400, 540, 80, INK, ap(st, 0.6))
        tag(c, 'IN YOUR HEAD', 1400, 680, 56, ap(st, 2.0), ACC)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: WEEK 4 =======================
def scene_c6(C):
    def A(c, t, st):     # deadline night
        room_bg(c, t, 0.1, 1.0)
        window(c, 1320, 160, 1700, 440, ('#0b1430', '#1a2148'), moon_=True)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        desk(c, 1060, 860, 1.0, t, 1.0)
        chair_person(c, 760, 860, 340, t)
        c.restore()
        tag(c, 'DEADLINE', 520, 300, 60, ap(st, 1.4), WARN)
        vignette(c, 0.6)

    def B(c, t, st):     # 1 AM, laptop glows, stomach tight
        room_bg(c, t, 0.1, 1.0)
        c.save()
        cam(c, 1000, 560, lerp(1.08, 1.16, eio(clamp(st / 3.0))))
        desk(c, 1060, 860, 1.0, t, 1.0)
        chair_person(c, 760, 860, 340, t, pose=dict(rarm=110, rarm2=160))
        c.restore()
        wall_clock(c, 520, 280, 110, 1, 0, ap(st, 0.1))
        tag(c, '1 AM', 520, 470, 50, ap(st, 0.3))
        craving(c, 1250, 180, 1800, 340, t, clamp(st / 2.4), 1.0, waves=4, decay=1.0)
        vignette(c, 0.6)

    def Cc(c, t, st):    # you look down
        room_bg(c, t, 0.1, 1.0)
        c.save()
        cam(c, 760, 600, lerp(1.1, 1.22, eio(clamp(st / 1.6))))
        desk(c, 1060, 860, 1.0, t, 1.0)
        chair_person(c, 760, 860, 340, t, pose=POSE_HEAD_DOWN)
        c.restore()
        vignette(c, 0.65)

    def D(c, t, st):     # two nails, bitten
        bg(c, t)
        c.drawRect(skia.Rect(0, 0, W, H), P('#0a1022', 0.4))
        b = ap(st, 0.2, 0.4)
        fhand(c, 760, 900, 1.25, 10, 0.0, per={2: (lerp(10, 0, b), b), 3: (lerp(10, 0, b), b)})
        big(c, '2 NAILS.', 1400, 500, 130, WARN, st, 0.5)
        vignette(c, 0.6)

    def E(c, t, st):     # you blew it
        night(c, t)
        scolding(c, 960, 480, ap(st, 0.2))
        vignette(c, 0.6)

    def F(c, t, st):     # scolding doesn't help
        bg(c, t)
        scolding(c, 960, 380, 1.0, ap(st, 0.3, 0.5))
        title(c, "SCOLDING DOESN'T HELP", 960, 700, 84, ACC, ap(st, 0.8))
        vignette(c, 0.5)

    def G(c, t, st):     # start small
        bg(c, t)
        fhand(c, 760, 900, 1.2, 6, 0.2, hi={0} if st > 0.8 else None)
        title(c, 'START SMALL', 1380, 500, 100, ACC, ap(st, 0.3))
        label(c, 'THUMBS FIRST', 1380, 600, 44, INK, ap(st, 1.0))
        vignette(c, 0.5)

    def Hh(c, t, st):    # then the rest, one finger at a time
        bg(c, t)
        n = int(clamp(st / 2.6) * 5)
        fhand(c, 960, 900, 1.25, 6, 0.2, hi=set(range(n + 1)), heal=n / 5)
        for i in range(5):
            check(c, 560 + i * 200, 240, 70, ap(st, i * 0.52, 0.3))
        vignette(c, 0.5)

    def I(c, t, st):     # Sam tosses you the stress ball: again
        living(c, t, st)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.05, eio(clamp(st / 3.0))))
        you(c, 640, 860, 380, pose=dict(rarm=120, rarm2=150))
        sam(c, 1300, 860, 380, pose=dict(larm=-80, larm2=-110), flip=True)
        u = clamp(st / 1.2)
        sball(c, lerp(1180, 720, u), lerp(520, 430, u) - math.sin(u * math.pi) * 220, 45)
        c.restore()
        bubble(c, 1420, 260, 300, 100, back(ap(st, 1.2, 0.4)), SAM, tail=-1, label_='AGAIN.', size=50)
        vignette(c, 0.55)

    def J(c, t, st):     # did one slip undo a month?
        bg(c, t)
        streak(c, 300, 1620, 480, 28, t, slip=26, k_slip=ap(st, 0.2, 0.5))
        text(c, '?', 300 + 26 * (1320 / 27), 390, 110, 'anton', GOLD, ap(st, 0.8))
        title(c, 'UNDONE?', 960, 720, 110, INK, ap(st, 1.0))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: WEEK 6 =======================
def scene_c7(C):
    def A(c, t, st):     # a quieter trick
        bg(c, t)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        fhand(c, 960, 900, 1.3, 14, 0.0, heal=0.6)
        c.restore()
        tag(c, 'A QUIETER TRICK', 1450, 300, 54, ap(st, 1.4), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # rub thumb and finger together, slowly, gently
        bg(c, t)
        rub(c, 900, 520, 1.1, t, ap(st, 0.1))
        tag(c, 'SLOWLY', 760, 800, 54, ap(st, 1.6), ACC)
        tag(c, 'GENTLY', 1160, 800, 54, ap(st, 2.4), ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # too simple to work?
        bg(c, t)
        you(c, 760, 860, 420, pose=dict(larm=-60, larm2=-130, rarm=60, rarm2=130))
        title(c, 'TOO SIMPLE?', 1350, 500, 110, GOLD, ap(st, 0.2))
        vignette(c, 0.5)

    def D(c, t, st):     # one study put it to the test
        bg(c, t)
        doc(c, 760, 520, 4.0, back(ap(st, 0.1, 0.5)))
        title(c, 'ONE STUDY', 1350, 480, 100, INK, ap(st, 0.4))
        note(c, 'JAMA DERMATOLOGY, 2023', 1350, 560, ap(st, 0.9), align='center')
        vignette(c, 0.5)

    def E(c, t, st):     # 268 people: half tried it, half waited
        bg(c, t)
        counter(c, '268', 960, 300, 130, INK, ap(st, 0.1), 'PEOPLE')
        group(c, 600, 590, 0, 1.0, ACC, base=mix('#3b4c52', ACC, 0.5), a=ap(st, 0.8))
        group(c, 1320, 590, 0, 1.0, DIM, a=ap(st, 1.4))
        tag(c, 'TRIED IT', 600, 830, 44, ap(st, 0.8), ACC)
        tag(c, 'WAITED', 1320, 830, 44, ap(st, 1.4))
        vignette(c, 0.5)

    def F(c, t, st):     # after six weeks, how many improved?
        bg(c, t)
        group(c, 600, 560, 0, 1.0, ACC)
        group(c, 1320, 560, 0, 1.0, DIM)
        day_card(c, 'WEEK 6', 960, 560, 0.55, back(ap(st, 0.2, 0.5)))
        title(c, 'IMPROVED?', 960, 840, 80, GOLD, ap(st, 0.8))
        vignette(c, 0.5)

    def G(c, t, st):     # Guess.
        bg(c, t)
        group(c, 600, 560, 0, 1.0, ACC, a=0.5)
        guess_ring(c, 1320, 520, st, 0.1, 1.2)
        title(c, 'GUESS.', 1320, 800, 100, GOLD, ap(st, 0.1))
        vignette(c, 0.5)

    def Hh(c, t, st):    # about half
        bg(c, t)
        group(c, 600, 600, 26, ap(st, 0.1, 1.0), ACC)
        group(c, 1320, 600, 0, 1.0, DIM, a=0.6)
        big(c, 'ABOUT HALF', 600, 330, 90, ACC, st, 0.6)
        tag(c, 'TRIED IT', 600, 860, 44, 1.0, ACC)
        vignette(c, 0.5)

    def I(c, t, st):     # among those who waited, about one in five
        bg(c, t)
        group(c, 600, 600, 26, 1.0, ACC)
        group(c, 1320, 600, 10, ap(st, 0.3, 1.0), GOLD)
        big(c, '1 IN 5', 1320, 340, 100, GOLD, st, 1.0)
        tag(c, 'TRIED IT', 600, 860, 44, 1.0, ACC)
        tag(c, 'WAITED', 1320, 860, 44, 1.0)
        vignette(c, 0.5)

    def J(c, t, st):     # small, early study; nail biters gained the most
        bg(c, t)
        rub(c, 760, 560, 0.9, t, 1.0, 0.6)
        tag(c, 'SMALL, EARLY STUDY', 1380, 420, 46, ap(st, 0.2), GOLD)
        title(c, 'NAIL BITERS', 1380, 580, 80, INK, ap(st, 1.4))
        title(c, 'GAINED MOST', 1380, 680, 80, ACC, ap(st, 1.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: DAY 66 =======================
def scene_c8(C):
    def A(c, t, st):     # your hand stays down (thumbnail right)
        bg(c, t, glow=(960, 560))
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        fhand(c, 960, 900, 1.35, 22, 0.0, heal=1.0)
        for i in range(5):
            sparkle(c, 640 + i * 160, 280 + (i % 2) * 60, 16, t)
        c.restore()
        vignette(c, 0.5)

    def B(c, t, st):     # you didn't even have to think about it
        bg(c, t)
        x = lerp(500, 1300, clamp(st / 2.0))
        you(c, x, 860, 420, pose=pose_walk(t))
        tag(c, 'AUTOMATIC', 960, 260, 60, ap(st, 0.4), ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # UCL tracked people building new daily habits
        bg(c, t)
        axis(c, 300, 1620, 760, 84, [(0, 'DAY 0'), (21, '21'), (42, '42'), (66, '66'), (84, '84')], ap(st, 0.2))
        curve(c, habit_f, 300, 340, 1620, 760, 84, clamp(st / 3.6), 1.0, ACC)
        label(c, 'HOW AUTOMATIC IT FEELS', 300, 300, 34, DIM, ap(st, 0.3), align='left')
        note(c, 'UCL STUDY, SIMPLIFIED', 1620, 300, ap(st, 0.6))
        vignette(c, 0.5)

    def D(c, t, st):     # 66 days on average
        bg(c, t)
        axis(c, 300, 1620, 760, 84, [(0, 'DAY 0'), (21, '21'), (42, '42'), (66, '66'), (84, '84')], 1.0, hi=66)
        curve(c, habit_f, 300, 340, 1620, 760, 84, 1.0, 1.0, ACC)
        x66 = 300 + 66 / 84 * 1320
        c.drawLine(x66, 360, x66, 760, P(GOLD, ap(st, 0.3), stroke=5))
        big(c, '66 DAYS', 760, 520, 130, GOLD, st, 0.6)
        vignette(c, 0.5)

    def E(c, t, st):     # longer than the internet promised
        bg(c, t)
        title(c, '21 DAYS?', 760, 520, 140, DIM, ap(st, 0.1))
        cross(c, 760, 470, 220, ap(st, 0.4, 0.5), WARN, 1.0, width=18)
        title(c, '66', 1400, 560, 220, GOLD, ap(st, 0.9), f='anton')
        vignette(c, 0.5)

    def F(c, t, st):     # start on New Year's Day: around March 6. Circle it.
        bg(c, t)
        cal_page(c, 600, 500, 0.8, back(ap(st, 0.1, 0.5)), 'JANUARY', '1')
        ka = ap(st, 0.8)
        c.drawLine(860, 500, 1040, 500, P(ACC, ka, stroke=26, cap='butt'))
        c.drawPath(skia.Path.Polygon([(1030, 455), (1090, 500), (1030, 545)], True), P(ACC, ka))
        label(c, '66 DAYS', 960, 440, 40, ACC, ka)
        cal_page(c, 1320, 500, 0.9, back(ap(st, 1.2, 0.5)), 'MARCH', '6', circ=ap(st, 2.6, 1.0))
        title(c, 'CIRCLE IT', 1320, 850, 80, ACC, ap(st, 2.8))
        vignette(c, 0.5)

    def G(c, t, st):     # missing one chance didn't really set it back
        bg(c, t)
        streak(c, 300, 1620, 460, 28, t, slip=12, k_slip=1.0, after=ap(st, 0.4, 2.0))
        title(c, 'ONE MISS', 760, 700, 100, GOLD, ap(st, 0.3))
        title(c, 'NOT A RESET', 1300, 700, 100, ACC, ap(st, 1.2))
        vignette(c, 0.5)

    def Hh(c, t, st):    # at a party, someone holds out a hand
        party_bg(c, t)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        you(c, 700, 860, 420)
        person(c, 1220, 860, 420, pose=dict(rarm=-70, rarm2=-85), body='#7a5b8a', flip=True, band=False)
        c.restore()
        vignette(c, 0.55)

    def I(c, t, st):     # you shake it, fingers open
        party_bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.05, 1.12, eio(clamp(st / 2.0))))
        handshake(c, 960, 520, 1.2, curl=0.0, glow=ap(st, 0.3), open_=ap(st, 0.0, 0.6))
        c.restore()
        tag(c, 'FINGERS OPEN', 960, 820, 60, ap(st, 0.6), ACC)
        vignette(c, 0.55)

    def J(c, t, st):     # Sam just grins
        party_bg(c, t)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.05, eio(clamp(st / 2.0))))
        sam(c, 960, 860, 440, pose=dict(larm=-150, larm2=-160, rarm=150, rarm2=160))
        for i in range(4):
            sparkle(c, 760 + i * 130, 300 + (i % 2) * 50, 18, t)
        c.restore()
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # summary
        bg(c, t)
        items = [('A HAND THAT RISES', WARN), ('A TASTE', GOLD), ('A SLIP', GOLD), ('FINGERS OPEN', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 1.2)
            x = 330 + i * 420
            c.drawCircle(x, 450, 150, P('#04100f', 0.85 * k))
            c.drawCircle(x, 450, 150, P(colr, k, stroke=6))
            c.save()
            c.clipPath(skia.Path.Circle(x, 450, 146), doAntiAlias=True)
            if i == 0:
                fhand(c, x, 640, 0.45, 0, 1.0, a=k)
            elif i == 1:
                bottle(c, x, 560, 0.6, k)
            elif i == 2:
                streak(c, x - 100, x + 100, 450, 6, t, slip=3, k_slip=1.0, after=1.0, a=k)
            else:
                fhand(c, x, 640, 0.45, 22, 0.0, a=k, heal=1.0)
            c.restore()
            text(c, lab, x, 690, 34, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # a doctor or dermatologist can help
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.05, eio(clamp(st / 4.0))))
        label(c, "HURT YOUR SKIN? CAN'T STOP ON YOUR OWN?", 960, 330, 44, DIM, ap(st, 0.1))
        title(c, 'A DOCTOR OR', 960, 480, 110, INK, ap(st, 0.6))
        title(c, 'DERMATOLOGIST', 960, 620, 100, ACC, ap(st, 1.0))
        title(c, 'CAN HELP', 960, 740, 70, INK, ap(st, 1.6))
        c.restore()
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest / comment
        bg(c, t)
        timeline(c, 200, 1720, 300, TAGS, lerp(0, 7, eio(clamp(st / 2.0))), 1.0, size=24)
        title(c, 'WHICH DAY IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        tag(c, 'COMMENT BELOW', 960, 760, 50, ap(st, 0.9), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # next video: nicotine pouches / subscribe
        bg(c, t)
        label(c, 'NEXT VIDEO', 960, 200, 56, ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 300, 70, INK, ap(st, 0.2))
        k = ap(st, 0.4)
        for i in range(3):
            x = 800 + i * 160
            rrect(c, x - 60, 460, x + 60, 640, 40, P('#e9e4dc', k))
            rrect(c, x - 60, 460, x + 60, 640, 40, P('#b8b0a4', k, stroke=4))
        title(c, 'NICOTINE POUCHES', 960, 840, 100, ACC, ap(st, 0.6))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
