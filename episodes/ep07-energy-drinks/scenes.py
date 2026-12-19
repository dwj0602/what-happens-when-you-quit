"""Video 7 - What Happens When You Quit Energy Drinks.

Facts on screen follow the script and meta.json sources (StatPearls / NCBI on caffeine withdrawal, FDA caffeine page,
American Heart Association meeting abstract via HealthDay (Nov 2026), Shah et al. 2019 JAHA via heart.org,
Kaldenbach et al. 2024 BMJ Open (SHOT22, Norway), NCCIH on energy drinks). Every can is a plain can with no
label, logo or wording. Bars marked "simplified" are schematic, not data plots.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles

TAGS = ['HOUR 12', 'DAY 2', 'DAY 3', 'DAY 5', 'WEEK 1', 'WEEK 2', 'WEEK 3', 'MONTH 1']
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
def scene_open(C):
    def A(c, t, st):     # ounce for ounce, some energy drinks triple coffee's caffeine
        bg(c, t)
        ecan(c, 620, 540, 1.3, 1.0)
        cup(c, 1320, 700, 1.1, t, 1.0)
        rnd = random.Random(3)
        k = ap(st, 0.6, 1.2)
        for i in range(30):
            if i / 30 < k:
                c.drawCircle(620 + rnd.uniform(-70, 70), 540 + rnd.uniform(-150, 150), 9, P(CAF, 0.9))
        for i in range(10):
            if i / 10 < k:
                c.drawCircle(1320 + rnd.uniform(-80, 70), 600 + rnd.uniform(-60, 60), 9, P(CAF, 0.9))
        label(c, 'PER OUNCE', 960, 220, 50, DIM, ap(st, 0.3))
        big(c, '3X', 960, 560, 170, GOLD, st, 1.8)
        note(c, 'SOME ENERGY DRINKS VS COFFEE', 960, 860, ap(st, 2.0), align='center')
        vignette(c, 0.5)

    def B(c, t, st):     # 2 AM, heart pounding, can't sleep
        bedroom(c, t, st, awake=1.0, clock_txt='2:00', zoom=(1.0, 1.12))
        heart(c, 1140, 330, 150, t, 128, a=ap(st, 0.6))
        for i in range(3):
            ph = (t * 2.1 + i / 3) % 1.0
            c.drawCircle(1140, 330, 80 + ph * 80, P(WARN, 0.5 * (1 - ph) * ap(st, 0.6), stroke=5))
        big(c, '2:00 AM', 700, 280, 120, INK, st, 0.2)

    def Cc(c, t, st):    # which day is hardest, what do you get back
        bg(c, t)
        timeline(c, 200, 1720, 380, TAGS, lerp(0, 7, eio(clamp(st / 2.6))), 1.0, size=24)
        title(c, 'WHICH DAY IS HARDEST?', 960, 640, 96, INK, ap(st, 0.2))
        title(c, 'WHAT DO YOU GET BACK?', 960, 780, 80, ACC, ap(st, 1.4))
        vignette(c, 0.5)

    def D(c, t, st):     # three cans today
        bg(c, t, k=0.3)
        for i in range(3):
            ecan(c, 640 + i * 320, 560, 1.1, back(ap(st, 0.2 + i * 0.4, 0.4)), open_=1.0)
        tag(c, '3 CANS A DAY', 960, 250, 60, ap(st, 1.4), WARN)
        vignette(c, 0.5)

    def E(c, t, st):     # one for the drive, one at lunch, one at four
        bg(c, t, k=0.3)
        labs = ['THE DRIVE', 'LUNCH', '4 PM']
        for i, lab in enumerate(labs):
            k = back(ap(st, 0.1 + i * 0.85, 0.4))
            ecan(c, 520 + i * 440, 520, 0.9, k, open_=1.0)
            if k > 0:
                tag(c, lab, 520 + i * 440, 790, 46, clamp(k), GOLD if i == 2 else INK)
        vignette(c, 0.5)

    def F(c, t, st):     # you just want to wake up without needing one
        bedroom(c, t, st, morning=1.0, clock_txt='6:30', tired=1.0, awake=0.4, zoom=(1.0, 1.08), fx=800)
        tag(c, 'WAKE UP WITHOUT ONE', 960, 220, 56, ap(st, 0.4), ACC)

    def G(c, t, st):     # tomorrow, the cans stop
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.06, eio(clamp(st / 2.0))))
        for i in range(3):
            ecan(c, 700 + i * 260, 520, 0.9, 1.0)
        cross(c, 960, 520, 300, ap(st, 0.3, 0.6), WARN, 1.0, width=24)
        c.restore()
        title(c, 'THE CANS STOP', 960, 190, 100, INK, ap(st, 0.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # one study shows what they cost your sleep
        night(c, t)
        moon(c, 1560, 230, 60)
        bed(c, 760, 820, 0.9, 1.0)
        day_card(c, 'WEEK ??', 1300, 560, 0.8, back(ap(st, 0.3, 0.5)))
        title(c, 'ONE STUDY', 760, 300, 90, GOLD, ap(st, 0.5))
        label(c, 'YOUR SLEEP', 760, 380, 48, INK, ap(st, 1.0))
        vignette(c, 0.55)

    def I(c, t, st):     # this is what happens when you quit, day by day
        bg(c, t)
        for i, tg in enumerate(['HOUR 12', 'DAY 2', 'DAY 3']):
            day_card(c, tg, 520 + i * 440, 540, 0.75, back(ap(st, 0.15 + i * 0.35, 0.45)))
        title(c, 'DAY BY DAY', 960, 230, 100, INK, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: HOUR 12 =======================
def scene_c1(C):
    def A(c, t, st):     # 12 hours, head starts to throb
        bg(c, t, k=0.2)
        c.save()
        cam(c, 900, 560, lerp(1.0, 1.1, eio(clamp(st / 4.0))))
        head(c, 900, 600, 1.15, t, buzz=ap(st, 1.4, 1.5), brain_glow=0.3)
        c.restore()
        vignette(c, 0.55)

    def B(c, t, st):     # 8 AM, normally the first can is open by now
        office(c, t, st, 0.2)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        desk(c, 960, 860, 1.0, t, 0.6)
        x, y = 640, 450
        c.drawRect(skia.Rect(x - 60, y - 140, x + 60, y + 140), P(INK, 0.0))
        for j in range(16):
            ang = j / 16 * 2 * math.pi
            c.drawCircle(x + math.cos(ang) * 62, y + math.sin(ang) * 150, 5, P(INK, 0.6))
        c.restore()
        alarm(c, 1460, 760, 0.8, '8:00', 1.0, 1.0)
        tag(c, 'NO CAN', 640, 300, 52, ap(st, 0.8), WARN)
        vignette(c, 0.55)

    def Cc(c, t, st):    # energy drinks run on caffeine; your brain got used to it
        bg(c, t)
        ecan(c, 420, 560, 1.0, 1.0)
        brain(c, 1200, 520, 520, t, glow=0.5, sparks=0.3)
        rnd = random.Random(5)
        for i in range(18):
            ph = (t * 0.6 + i / 18) % 1.0
            x = lerp(480, 1150, ph) + rnd.uniform(-30, 30)
            y = lerp(500, 520, ph) + rnd.uniform(-120, 120) * math.sin(ph * math.pi)
            c.drawCircle(x, y, 8, P(CAF, 0.9 * math.sin(ph * math.pi)))
        tag(c, 'CAFFEINE', 420, 830, 50, ap(st, 0.3), CAF)
        tag(c, 'USED TO IT', 1200, 830, 50, ap(st, 2.0), INK)
        vignette(c, 0.5)

    def D(c, t, st):     # withdrawal usually starts within 12 to 24 hours
        bg(c, t)
        x0, x1, y = 260, 1660, 600
        k = ap(st, 0.2, 1.0)
        c.drawLine(x0, y, lerp(x0, x1, k), y, P('#ffffff', 0.35, stroke=6))
        for hrs in (0, 6, 12, 18, 24, 30, 36):
            xx = x0 + hrs / 36 * (x1 - x0)
            if (xx - x0) / (x1 - x0) <= k:
                c.drawLine(xx, y, xx, y + 16, P('#ffffff', 0.5, stroke=3))
                text(c, '%dH' % hrs, xx, y + 64, 32, 'black', INK if hrs in (12, 24) else DIM, 1.0)
        kb = ap(st, 1.4, 0.8)
        xa, xb = x0 + 12 / 36 * (x1 - x0), x0 + 24 / 36 * (x1 - x0)
        rrect(c, xa, y - 140, lerp(xa, xb, kb), y - 20, 16, P(WARN, 0.8 * kb))
        label(c, 'WITHDRAWAL STARTS', (xa + xb) / 2, y - 190, 46, WARN, kb)
        ecan(c, x0, y - 160, 0.5, 1.0, open_=1.0)
        cross(c, x0, y - 160, 110, ap(st, 0.4), WARN, 1.0, width=12)
        vignette(c, 0.5)

    def E(c, t, st):     # that's normal; up to half get a headache
        bg(c, t)
        if st < C.L(5) - C.cut(4):
            check(c, 960, 480, 220, ap(st, 0.2, 0.6))
            title(c, 'NORMAL', 960, 760, 130, ACC, ap(st, 0.4))
        else:
            s0 = C.L(5) - C.cut(4)
            people(c, 960, 470, 10, 2, 10, ap(st, s0 + 0.5, 1.5), WARN, s=3.2, gapx=120, gapy=170)
            title(c, 'UP TO HALF', 960, 760, 110, WARN, ap(st, s0 + 1.0))
            label(c, 'GET A WITHDRAWAL HEADACHE', 960, 830, 40, INK, ap(st, s0 + 1.4))
        vignette(c, 0.5)

    def G(c, t, st):     # FDA: withdrawal isn't considered dangerous
        bg(c, t)
        card(c, 360, 280, 1560, 760, ap(st, 0.1), ACC)
        doc(c, 560, 520, 3.0, ap(st, 0.3))
        label(c, 'FDA', 1060, 420, 60, ACC, ap(st, 0.4))
        label(c, 'CAFFEINE WITHDRAWAL:', 1060, 520, 44, INK, ap(st, 0.7))
        label(c, 'NOT CONSIDERED DANGEROUS', 1060, 600, 44, INK, ap(st, 1.1))
        vignette(c, 0.5)

    def Hh(c, t, st):    # heart condition, pregnant, medicine: talk to your doctor first
        bg(c, t)
        items = [('HEART CONDITION?', HEART), ('PREGNANT?', '#c8b6ff'), ('TAKE MEDICINE?', GOLD)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 0.9)
            x = 420 + i * 540
            c.drawCircle(x, 420, 120, P('#04100f', 0.85 * k))
            c.drawCircle(x, 420, 120, P(colr, k, stroke=6))
            if i == 0:
                heart(c, x, 425, 130, t, 70, a=k)
            elif i == 1:
                c.drawCircle(x, 420, 50, P(colr, 0.8 * k))
            else:
                rrect(c, x - 20, 360, x + 20, 480, 10, P(colr, k))
                rrect(c, x - 60, 400, x + 60, 440, 10, P(colr, k))
            text(c, lab, x, 600, 38, 'black', INK, k)
        title(c, 'TALK TO YOUR DOCTOR FIRST', 960, 790, 84, ACC, ap(st, 3.2))
        vignette(c, 0.5)

    def I(c, t, st):     # break room fridge, Dee grabs a can
        office(c, t, st, 0.25)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        fridge(c, 1300, 860, 0.9, 1.0, t, gap=(1, 2) if st > 1.6 else None)
        u = ap(st, 0.8, 0.8)
        dee(c, 1000, 860, 380, pose=dict(rarm=lerp(10, 100, u), rarm2=lerp(20, 95, u)))
        if st > 1.6:
            ecan(c, 1090, 560, 0.3, 1.0)
        you(c, 420, 860, 380)
        c.restore()
        tag(c, 'DEE', 1000, 360, 44, ap(st, 0.4), DEE)
        vignette(c, 0.55)

    def J(c, t, st):     # you grab water; the worst lands on day two
        office(c, t, st, 0.25)
        c.save()
        cam(c, 700, 600, lerp(1.05, 1.12, eio(clamp(st / 4.0))))
        you(c, 640, 860, 400, pose=dict(rarm=95, rarm2=110))
        glass(c, 760, 560, 0.5, 0.8, 1.0, WATER)
        c.restore()
        tag(c, 'WATER', 760, 330, 50, ap(st, 0.3), WATER)
        day_card(c, 'DAY 2', 1420, 560, 0.75, back(ap(st, 1.8, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), G), (C.cut(7), Hh),
             (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: DAY 2 =======================
def scene_c2(C):
    def A(c, t, st):     # day two, the peak
        bg(c, t)
        wd_chart(c, st, k=ap(st, 0.2, 2.0), dot=1.5 if st > 2.2 else None, hi=2)
        tag(c, 'THE PEAK', 1560, 520, 60, ap(st, 2.2), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # tired in a way sleep doesn't fix
        office(c, t, st, 0.2, dim=1.0)
        c.save()
        cam(c, 900, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        desk(c, 1060, 860, 1.0, t, 0.5)
        chair_person(c, 760, 860, 340, t, pose=POSE_HEAD_DOWN)
        c.restore()
        energy_bar(c, 1620, 640, lerp(0.35, 0.12, ap(st, 0.2, 1.5)), 1.0)
        tag(c, 'TIRED', 420, 300, 56, ap(st, 0.5), WARN)
        vignette(c, 0.55)

    def Cc(c, t, st):    # foggy, cranky, the same message three times
        bg(c, t, k=0.2)
        head(c, 560, 600, 0.9, t, buzz=0.4, brain_glow=0.15)
        c.drawCircle(560, 480, 260, P(SMOKE, 0.35, blur=60))
        tag(c, 'FOGGY', 560, 230, 52, ap(st, 0.1), SMOKE)
        tag(c, 'CRANKY', 560, 860 - 40, 52, ap(st, 0.8), WARN)
        phone(c, 1340, 520, 0.95, t, 0.8, 1.0, screen=feed(t * 0.1))
        n = 1 + int(clamp((st - 1.4) / 0.6) * 2)
        counter(c, 'x%d' % n, 1650, 420, 120, GOLD, ap(st, 1.4))
        vignette(c, 0.5)

    def D(c, t, st):     # peaks between one and two days in
        bg(c, t)
        wd_chart(c, st, k=1.0, band_=(1, 2, WARN), dot=lerp(0, 1.5, ap(st, 0.2, 1.4)), hi=2)
        tag(c, 'PEAK: DAY 1-2', 720, 250, 56, ap(st, 1.2), WARN)
        vignette(c, 0.5)

    def E(c, t, st):     # it's not you, it's the timeline
        bg(c, t)
        title(c, "IT'S NOT YOU.", 960, 380, 110, INK, ap(st, 0.1))
        timeline(c, 260, 1660, 600, TAGS, 1.0, ap(st, 1.2), size=26)
        title(c, "IT'S THE TIMELINE.", 960, 820, 90, ACC, ap(st, 1.6))
        vignette(c, 0.5)

    def F(c, t, st):     # about 1 in 8, rough enough to get in the way
        bg(c, t)
        people(c, 960, 460, 8, 1, 1, ap(st, 1.0), WARN, s=4.0, gapx=170)
        title(c, 'ABOUT 1 IN 8', 960, 720, 120, WARN, ap(st, 0.6))
        label(c, 'ROUGH ENOUGH TO DISRUPT THE DAY', 960, 810, 40, INK, ap(st, 1.4))
        vignette(c, 0.5)

    def G(c, t, st):     # hard but manageable
        bg(c, t)
        meter(c, 460, 460, 1000, lerp(0.85, 0.55, ap(st, 0.6, 1.2)), 'HOW HARD IT FEELS', '', mix(WARN, GOLD, ap(st, 0.6, 1.2)), 1.0, h=70)
        check(c, 960, 680, 120, ap(st, 1.0, 0.5))
        title(c, 'MANAGEABLE', 960, 860, 90, ACC, ap(st, 1.2))
        vignette(c, 0.5)

    def Hh(c, t, st):    # at 3 PM, Dee cracks open a can right next to you
        office(c, t, st, 0.2, hh=3, mm=0)
        c.save()
        cam(c, 1000, 600, lerp(1.0, 1.08, eio(clamp(st / 4.0))))
        desk(c, 960, 860, 1.0, t, 0.6)
        chair_person(c, 700, 860, 340, t, pose=POSE_HEAD_DOWN)
        dee(c, 1300, 860, 380, pose=dict(rarm=100, rarm2=110), flip=True)
        ecan(c, 1205, 560, 0.35, 1.0, open_=ap(st, 1.6, 0.2))
        fizz(c, 1205, 500, t, ap(st, 1.7))
        c.restore()
        tag(c, '3 PM', 780, 420, 50, ap(st, 0.3), GOLD)
        vignette(c, 0.55)

    def I(c, t, st):     # the hiss, your hand twitches
        bg(c, t, k=0.3)
        c.save()
        cam(c, 1200, 560, lerp(1.0, 1.1, eio(clamp(st / 2.5))))
        ecan(c, 1260, 560, 1.3, 1.0, open_=1.0)
        fizz(c, 1260, 330, t, 1.0)
        tw_ = math.sin(t * 40) * 8 * ap(st, 1.0)
        hand(c, 820 + tw_, 600, 0.9, -6, 1.0)
        c.restore()
        tag(c, 'HISS', 1260, 220, 50, ap(st, 0.2), INK)
        vignette(c, 0.6)

    def J(c, t, st):     # tomorrow, a choice
        bg(c, t)
        ecan(c, 640, 540, 0.9, 1.0)
        glass(c, 1280, 700, 0.9, 0.8, 1.0, WATER)
        text(c, '?', 960, 600, 200, 'anton', GOLD, ap(st, 0.3))
        day_card(c, 'DAY 3', 960, 300, 0.55, back(ap(st, 0.9, 0.5)))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 3 =======================
def scene_c3(C):
    def A(c, t, st):     # day three, 3 PM, the slump
        office(c, t, st, 0.2, hh=3, mm=0, dim=0.6)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        desk(c, 1060, 860, 1.0, t, 0.5)
        chair_person(c, 760, 860, 340, t, pose=POSE_HEAD_DOWN)
        c.restore()
        energy_bar(c, 1620, 640, lerp(0.4, 0.1, ap(st, 0.6, 1.8)), 1.0)
        tag(c, 'THE SLUMP', 420, 420, 56, ap(st, 2.6), WARN)
        vignette(c, 0.55)

    def B(c, t, st):     # Dee holds out a cold can
        office(c, t, st, 0.2)
        c.save()
        cam(c, 1000, 600, lerp(1.0, 1.1, eio(clamp(st / 4.0))))
        you(c, 640, 860, 380)
        dee(c, 1240, 860, 380, pose=dict(rarm=70, rarm2=85), flip=True)
        ecan(c, 1060, 560, 0.4, 1.0)
        c.restore()
        bubble(c, 1300, 330, 440, 100, back(ap(st, 0.6, 0.4)), DEE, tail=-1, label_='JUST ONE.', size=44)
        vignette(c, 0.55)

    def Cc(c, t, st):    # five seconds, what do you do?
        bg(c, t)
        n = max(1, 5 - int(st / 0.45))
        ring(c, 960, 470, 190, 1 - clamp(st / 2.2), '', GOLD, 1.0, width=24, value='%d' % n)
        title(c, 'WHAT DO YOU DO?', 960, 820, 100, INK, ap(st, 0.6))
        vignette(c, 0.5)

    def D(c, t, st):     # drink a glass of water first
        bg(c, t)
        glass(c, 760, 760, 1.6, lerp(0.1, 0.85, ap(st, 0.1, 1.2)), 1.0, WATER)
        check(c, 1300, 480, 160, ap(st, 0.8, 0.5))
        title(c, 'WATER FIRST', 1300, 720, 100, WATER, ap(st, 0.4))
        vignette(c, 0.5)

    def E(c, t, st):     # swap in something warm without caffeine
        bg(c, t)
        cup(c, 760, 760, 1.4, t, 1.0, color='#cfe8d8')
        c.drawOval(skia.Rect(760 - 88 * 1.4, 760 - 200 * 1.4, 760 + 88 * 1.4, 760 - 178 * 1.4), P('#9bbf6a'))
        title(c, 'HERBAL TEA', 1300, 520, 100, ACC, ap(st, 0.3))
        label(c, 'WARM, NO CAFFEINE', 1300, 610, 44, INK, ap(st, 0.8))
        vignette(c, 0.5)

    def F(c, t, st):     # FDA: cut back gradually
        bg(c, t)
        for i in range(6):
            k = ap(st, 0.2 + i * 0.25, 0.4)
            h = (1 - i / 6) * 380 * k
            x = 280 + i * 150
            rrect(c, x - 50, 800 - h, x + 50, 800, 14, P(mix(WARN, ACC, i / 5), 1.0))
        c.drawLine(200, 800, 1140, 800, P('#ffffff', 0.35, stroke=4))
        label(c, 'DAY BY DAY', 670, 860, 34, DIM, ap(st, 0.3))
        title(c, 'CUT BACK', 1500, 500, 100, ACC, ap(st, 0.5))
        title(c, 'GRADUALLY', 1500, 620, 90, INK, ap(st, 0.9))
        note(c, 'FDA ADVICE', 1500, 700, ap(st, 1.4), align='center')
        vignette(c, 0.5)

    def G(c, t, st):     # a little less each day still counts
        bg(c, t)
        for i in range(6):
            h = (1 - i / 6) * 380
            x = 480 + i * 190
            rrect(c, x - 60, 760 - h, x + 60, 760, 14, P(mix(WARN, ACC, i / 5), 1.0))
            check(c, x, 760 - h - 60, 60, ap(st, 0.2 + i * 0.2, 0.3))
        title(c, 'STILL COUNTS', 960, 260, 100, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):    # "I'm good." Dee shrugs
        office(c, t, st, 0.2)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        you(c, 640, 860, 380, pose=pose_breathe(t))
        u = ap(st, 1.0, 0.4)
        dee(c, 1240, 860, 380, pose=dict(larm=lerp(10, -60, u), larm2=lerp(10, -120, u), rarm=lerp(10, 60, u), rarm2=lerp(10, 120, u)), flip=True)
        c.restore()
        bubble(c, 640, 330, 400, 100, back(ap(st, 0.2, 0.4)), ACC, tail=1, label_="I'M GOOD.", size=46)
        vignette(c, 0.55)

    def I(c, t, st):     # that night, something in your chest feels different
        night(c, t)
        moon(c, 1560, 220, 60)
        heart(c, 760, 520, 260, t, 64, a=ap(st, 0.2))
        ecg(c, 1100, 560, 1700, t, 64, ACC, ap(st, 0.4), amp=80)
        day_card(c, 'DAY 5', 1400, 760 - 40, 0.45, back(ap(st, 1.6, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: DAY 5 =======================
def scene_c4(C):
    def A(c, t, st):     # day five, in bed, your heartbeat is just a heartbeat
        bedroom(c, t, st, clock_txt='11:30', clock_lit=0.6, zoom=(1.0, 1.1))
        c.drawRect(skia.Rect(240, 560, 1680, 760), P('#04100f', 0.6 * ap(st, 1.2)))
        ecg(c, 280, 660, 1640, t, 62, ACC, ap(st, 1.2), amp=70)
        tag(c, 'JUST A HEARTBEAT', 960, 300, 56, ap(st, 2.4), ACC)

    def B(c, t, st):     # no pounding, no flutter at 2 AM
        night(c, t)
        alarm(c, 560, 700, 1.1, '2:00', 1.0, 0.5)
        ecg(c, 960, 380, 1700, t, 130, WARN, 0.35, amp=60)
        cross(c, 1330, 380, 120, ap(st, 0.4), WARN, 1.0, width=12)
        ecg(c, 960, 680, 1700, t, 62, ACC, 1.0, amp=60)
        check(c, 1330, 820 - 40, 70, ap(st, 1.0, 0.4))
        vignette(c, 0.55)

    def Cc(c, t, st):    # FDA: racing heart and jitters are signs of too much caffeine
        bg(c, t)
        card(c, 220, 240, 1120, 800, ap(st, 0.1), WARN)
        label(c, 'TOO MUCH CAFFEINE', 670, 340, 50, WARN, ap(st, 0.2))
        heart(c, 440, 520, 150, t, 140, a=ap(st, 0.5))
        label(c, 'RACING HEART', 800, 540, 46, INK, ap(st, 0.6), align='center')
        sh = math.sin(t * 50) * 6
        hand(c, 520 + sh, 690, 0.45, 0, ap(st, 1.4))
        label(c, 'JITTERS', 800, 710, 46, INK, ap(st, 1.5), align='center')
        note(c, 'FDA', 1100, 780, ap(st, 0.6))
        vignette(c, 0.5)

    def D(c, t, st):     # 32 ounces of energy drink in an hour
        bg(c, t)
        ecan(c, 520, 520, 1.1, back(ap(st, 0.2, 0.4)))
        ecan(c, 820, 520, 1.1, back(ap(st, 0.5, 0.4)))
        title(c, '32 OZ', 670, 860 - 40, 100, GOLD, ap(st, 1.0))
        ring(c, 1380, 480, 170, ap(st, 0.8, 3.0), '', ACC, 1.0, width=22, value='1 HR')
        label(c, 'YOUNG ADULTS, 18-40', 1380, 760, 38, INK, ap(st, 1.6))
        note(c, 'SMALL STUDY, 34 PEOPLE', 1380, 820, ap(st, 2.2), align='center')
        vignette(c, 0.5)

    def E(c, t, st):     # that's a lot, fast
        bg(c, t, k=0.2)
        ecan(c, 700, 540, 1.1, 1.0, open_=1.0, shake_=1.0, t=t)
        ecan(c, 1000, 540, 1.1, 1.0, open_=1.0, shake_=1.0, t=t + 0.3)
        big(c, 'A LOT. FAST.', 960, 250, 100, WARN, st, 0.1)
        vignette(c, 0.5)

    def F(c, t, st):     # 4 hours later, blood pressure higher than with a dummy drink
        bg(c, t)
        rows = [('DUMMY DRINK', 0.55, '', DIM), ('ENERGY DRINK', 0.72, 'HIGHER', WARN)]
        compare(c, 360, 460, 1200, rows, k=clamp((st - 0.3) / 1.4), gap=200)
        title(c, 'BLOOD PRESSURE', 960, 260, 80, INK, ap(st, 0.1))
        tag(c, '4 HOURS LATER', 960, 780, 46, ap(st, 0.5), GOLD)
        note(c, 'SIMPLIFIED', 1560, 840, ap(st, 0.6))
        vignette(c, 0.5)

    def G(c, t, st):     # hearts took a little longer to reset between beats
        bg(c, t)
        ecg(c, 300, 420, 1620, t, 70, DIM, 1.0, amp=70, speed=380)
        label(c, 'DUMMY DRINK', 300, 330, 36, DIM, 1.0, align='left')
        ecg(c, 300, 700, 1620, t, 70, WARN, 1.0, amp=70, speed=330)
        label(c, 'ENERGY DRINK', 300, 610, 36, WARN, 1.0, align='left')
        tag(c, 'SLOWER TO RESET', 960, 860 - 20, 46, ap(st, 0.8), WARN)
        note(c, 'SIMPLIFIED', 1620, 610, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):    # more than the caffeine alone?
        bg(c, t)
        ecan(c, 640, 540, 1.3, 1.0)
        rnd = random.Random(8)
        for i in range(10):
            c.drawCircle(640 + rnd.uniform(-60, 60), 540 + rnd.uniform(-120, 120), 9, P(CAF, 0.9))
        title(c, 'MORE THAN', 1300, 460, 100, INK, ap(st, 0.3))
        title(c, 'CAFFEINE?', 1300, 590, 100, GOLD, ap(st, 0.8))
        vignette(c, 0.5)

    def I(c, t, st):     # small study, but your heart is off that ride
        night(c, t)
        heart(c, 760, 520, 260, t, 62, a=1.0)
        ecg(c, 1100, 560, 1700, t, 62, ACC, 1.0, amp=80)
        stamp_(c, 'SMALL STUDY', 1400, 300, st - 0.2, 60, GOLD, -4)
        vignette(c, 0.55)

    def J(c, t, st):     # day seven, the news finds you
        bg(c, t)
        phone(c, 760, 520, 1.1, t, 1.0, 1.0, screen=news_screen(t))
        for i in range(3):
            ph = (t * 2 + i / 3) % 1.0
            c.drawCircle(760, 520, 260 + ph * 120, P(WARN, 0.5 * (1 - ph), stroke=5))
        day_card(c, 'WEEK 1', 1400, 560, 0.7, back(ap(st, 1.0, 0.5)))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: WEEK 1 =======================
def scene_c5(C):
    def A(c, t, st):     # one week, a headline stops your scroll
        bg(c, t)
        c.save()
        cam(c, 960, 540, lerp(1.0, 1.15, eio(clamp(st / 3.5))))
        phone(c, 960, 540, 1.3, t, 1.0, 1.0, screen=news_screen(t))
        c.restore()
        tag(c, 'NEW HEART STUDY', 960, 200, 52, ap(st, 0.8), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # over 28,000 reports to the FDA
        bg(c, t)
        rnd = random.Random(12)
        k = ap(st, 0.2, 3.0)
        for i in range(70):
            if i / 70 < k:
                doc(c, 260 + rnd.uniform(0, 760), 300 + rnd.uniform(0, 460), 1.3, 0.9)
        n = int(28000 * ap(st, 0.4, 2.6))
        counter(c, '{:,}+'.format(n), 1440, 500, 160, INK, 1.0)
        label(c, 'REPORTS TO THE FDA', 1440, 590, 42, INK, ap(st, 0.8))
        label(c, 'ENERGY DRINKS + STIMULANT PRODUCTS', 1440, 650, 30, DIM, ap(st, 1.4))
        note(c, '2017-2025, UNIVERSITY OF VIRGINIA', 1440, 720, ap(st, 2.0), align='center')
        vignette(c, 0.5)

    def Cc(c, t, st):    # compared with products with no caffeine or stimulants
        bg(c, t)
        card(c, 200, 260, 900, 760, 1.0, WARN)
        ecan(c, 550, 500, 0.9, 1.0)
        label(c, 'CAFFEINE + STIMULANTS', 550, 820 - 120, 36, WARN, 1.0)
        kb = ap(st, 0.6)
        card(c, 1020, 260, 1720, 760, kb, ACC)
        glass(c, 1370, 640, 1.0, 0.7, kb, WATER)
        label(c, 'NO CAFFEINE OR STIMULANTS', 1370, 820 - 120, 34, ACC, kb)
        label(c, 'VS', 960, 520, 60, INK, ap(st, 0.3))
        vignette(c, 0.5)

    def D(c, t, st):     # cardiac arrest reports: how many times more common?
        bg(c, t)
        heart(c, 960, 420, 240, t, 70, a=ap(st, 0.1))
        tag(c, 'CARDIAC ARREST REPORTS', 960, 220, 46, ap(st, 0.2), WARN)
        title(c, 'HOW MANY TIMES', 960, 700, 96, INK, ap(st, 0.4))
        title(c, 'MORE COMMON?', 960, 820, 96, GOLD, ap(st, 1.2))
        vignette(c, 0.5)

    def E(c, t, st):     # guess
        bg(c, t)
        guess_ring(c, 960, 480, st, 0.0, C.L(5) - C.L(4))
        title(c, 'GUESS', 960, 800, 100, GOLD, ap(st, 0.1))
        vignette(c, 0.5)

    def F(c, t, st):     # about 11 times
        bg(c, t)
        x0, y = 360, 760
        k = ap(st, 0.1, 1.0)
        rrect(c, x0, y - 40, x0 + 90, y, 12, P(ACC, 1.0))
        label(c, '1X', x0 + 45, y + 60, 40, ACC, 1.0)
        hh = 40 * 11 * k
        rrect(c, x0 + 220, y - hh, x0 + 310, y, 12, P(WARN, 1.0))
        label(c, '11X', x0 + 265, y + 60, 40, WARN, k)
        note(c, 'NO CAFFEINE', x0 + 45, y + 104, 1.0, align='center')
        note(c, 'ENERGY DRINKS +', x0 + 265, y + 104, k, align='center')
        big(c, 'ABOUT 11X', 1260, 480, 150, WARN, st, 0.3)
        label(c, 'IN THE REPORTS', 1260, 580, 42, INK, ap(st, 0.8))
        vignette(c, 0.5)

    def G(c, t, st):     # terrifying, so here's the honest part
        bg(c, t)
        label(c, 'SOUNDS TERRIFYING?', 960, 380, 50, DIM, ap(st, 0.1))
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        title(c, 'THE HONEST PART', 960, 560, 120, ACC, ap(st, 1.0))
        c.restore()
        vignette(c, 0.5)

    def Hh(c, t, st):    # early research, can't prove cause
        bg(c, t)
        stamp_(c, 'EARLY RESEARCH', 760, 460, st - 0.2, 100, GOLD, -5)
        stamp_(c, "CAN'T PROVE CAUSE", 760, 680, st - 1.6, 80, INK, 3)
        vignette(c, 0.5)

    def I(c, t, st):     # risk probably small if you drink one now and then
        bg(c, t)
        ecan(c, 520, 540, 0.9, 1.0)
        title(c, 'NOW AND THEN', 520, 830, 64, INK, ap(st, 0.3))
        meter(c, 960, 520, 760, 0.18 * ap(st, 0.8, 0.8), 'RISK, OCCASIONAL USE', 'PROBABLY SMALL', ACC, ap(st, 0.6), h=60)
        note(c, 'ONE RESEARCHER\'S VIEW', 1720, 640, ap(st, 1.6))
        vignette(c, 0.5)

    def J(c, t, st):     # the biggest change isn't in the news, it's in your bed
        night(c, t)
        moon(c, 1560, 220, 60)
        c.save()
        cam(c, 760, 700, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        sleeper(c, 760, 860, 1.2, t)
        c.restore()
        title(c, 'THE BIGGEST CHANGE', 960, 280, 90, GOLD, ap(st, 0.8))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: WEEK 2 =======================
def scene_c6(C):
    def A(c, t, st):     # week two, a double shift, running on empty
        office(c, t, st, 0.1, hh=11, mm=0, dim=0.4)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        you(c, lerp(420, 900, ap(st, 0.0, 4.0)), 860, 380, pose=pose_walk(t, 1.0, 0.6))
        c.restore()
        energy_bar(c, 1560, 640, 0.15, 1.0)
        tag(c, 'DOUBLE SHIFT', 520, 420, 56, ap(st, 0.8), WARN)
        vignette(c, 0.55)

    def B(c, t, st):     # you grab a can, just this once
        store(c, t, st, gap=(1, 2) if st > 1.4 else None)
        u = ap(st, 0.3, 1.0)
        hand(c, lerp(300, 720, u), 520, 0.9, -4, 1.0)
        if st > 1.4:
            ecan(c, lerp(760, 560, ap(st, 1.4, 0.6)), 520, 0.4, 1.0)
        tag(c, 'JUST THIS ONCE', 960, 200, 52, ap(st, 1.2), WARN)

    def Cc(c, t, st):    # by midnight, wide awake
        bedroom(c, t, st, awake=1.0, clock_txt='12:00', zoom=(1.0, 1.1))
        tag(c, 'WIDE AWAKE', 960, 220, 56, ap(st, 0.6), WARN)

    def D(c, t, st):     # I wrecked it, back to day one
        bg(c, t, k=0.3)
        streak(c, 300, 1620, 500, 15, t, slip=14, k_slip=ap(st, 0.2, 0.6), lit=1.0)
        stamp_(c, 'BACK TO DAY 1?', 960, 760, st - 0.9, 90, WARN, -4)
        vignette(c, 0.5)

    def E(c, t, st):     # you didn't
        bg(c, t)
        streak(c, 300, 1620, 500, 15, t, slip=14, k_slip=1.0, lit=1.0)
        big(c, "YOU DIDN'T.", 960, 780, 130, ACC, st, 0.05)
        vignette(c, 0.5)

    def F(c, t, st):     # withdrawal is over within 2 to 9 days
        bg(c, t)
        wd_chart(c, st, k=1.0, band_=(2, 9, ACC), hi=None)
        tag(c, 'OVER WITHIN 2-9 DAYS', 690, 250, 52, ap(st, 0.6), ACC)
        vignette(c, 0.5)

    def G(c, t, st):     # you already got through the hardest part
        bg(c, t)
        wd_chart(c, st, k=1.0, dot=lerp(1.5, 10.0, ap(st, 0.1, 1.4)))
        check(c, 1540, 480, 120, ap(st, 0.8, 0.5))
        title(c, 'HARDEST PART:', 1540, 660, 60, INK, ap(st, 0.6))
        title(c, 'DONE', 1540, 760, 90, ACC, ap(st, 0.9))
        vignette(c, 0.5)

    def Hh(c, t, st):    # one can is one can, tomorrow is what counts
        bg(c, t)
        ecan(c, 520, 540, 0.9, 1.0, open_=1.0)
        title(c, '1 CAN', 520, 830, 70, WARN, ap(st, 0.2))
        day_card(c, 'TOMORROW', 1300, 540, 0.85, back(ap(st, 1.2, 0.5)))
        vignette(c, 0.5)

    def I(c, t, st):     # fill a water bottle and walk past the store
        room_bg(c, t, 0.1, 0.0)
        window(c, 200, 140, 600, 440, ('#9fd8ff', '#ffe7c4'), sun_=True, t=t)
        rrect(c, 1180, 300, 1760, 820, 14, P('#1d3138'))
        rrect(c, 1240, 360, 1700, 640, 10, P('#9feaff', 0.18))
        c.drawRect(skia.Rect(0, 820, W, H), P('#0b1517'))
        x = lerp(300, 1500, ap(st, 0.0, 3.6))
        you(c, x, 860, 380, pose=pose_walk(t, 1.2))
        glass(c, x + 60, 640, 0.35, 0.8, 1.0, WATER)
        tag(c, 'WALK PAST', 1470, 260, 50, ap(st, 1.0), ACC)
        vignette(c, 0.55)

    def J(c, t, st):     # a week later, what the cans were costing your nights
        night(c, t)
        moon(c, 1560, 220, 60)
        bed(c, 760, 820, 0.9, 1.0)
        day_card(c, 'WEEK 3', 1300, 560, 0.75, back(ap(st, 1.0, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: WEEK 3 =======================
def scene_c7(C):
    def A(c, t, st):     # three weeks, you wake up before your alarm
        bedroom(c, t, st, morning=1.0, clock_txt='6:29', awake=lerp(0.0, 0.8, ap(st, 0.6, 1.5)), zoom=(1.0, 1.08), fx=800)
        tag(c, 'BEFORE THE ALARM', 960, 220, 56, ap(st, 1.6), ACC)

    def B(c, t, st):     # remember that study about your sleep?
        night(c, t)
        moon(c, 1560, 220, 60)
        day_card(c, 'THE STUDY', 960, 520, 0.9, back(ap(st, 0.2, 0.5)))
        vignette(c, 0.55)

    def Cc(c, t, st):    # Norway, over 53,000 students
        bg(c, t)
        people(c, 640, 520, 12, 8, 96, ap(st, 0.2, 2.5), ACC, s=1.8, gapx=56, gapy=66)
        n = int(53000 * ap(st, 0.4, 2.4))
        counter(c, '{:,}+'.format(n), 1400, 500, 160, INK, 1.0)
        label(c, 'STUDENTS IN NORWAY', 1400, 590, 42, INK, ap(st, 0.8))
        note(c, 'AGES 18-35, BMJ OPEN 2024', 1400, 660, ap(st, 1.6), align='center')
        vignette(c, 0.5)

    def D(c, t, st):     # daily drinkers slept less, how much less?
        bg(c, t)
        title(c, 'HOURS OF SLEEP', 960, 260, 70, INK, ap(st, 0.1))
        sleep_bars(c, st, k=clamp(st / 1.4), q=True)
        vignette(c, 0.5)

    def E(c, t, st):     # guess
        bg(c, t)
        guess_ring(c, 960, 480, st, 0.0, C.L(5) - C.L(4))
        title(c, 'GUESS', 960, 800, 100, GOLD, ap(st, 0.1))
        vignette(c, 0.5)

    def F(c, t, st):     # about half an hour a night
        bg(c, t)
        title(c, 'HOURS OF SLEEP', 960, 260, 70, INK, 1.0)
        sleep_bars(c, st, k=1.0, gap_=ap(st, 0.1, 0.5))
        big(c, '~30 MIN LESS', 960, 860, 80, GOLD, st, 0.3, box=True)
        vignette(c, 0.5)

    def G(c, t, st):     # every night, it adds up fast
        night(c, t)
        for i in range(7):
            k = ap(st, 0.1 + i * 0.2, 0.3)
            x = 300 + i * 220
            moon(c, x, 460, 60, k)
            text(c, '-30', x, 600, 40, 'anton', GOLD, k)
        title(c, 'EVERY NIGHT', 960, 800, 100, INK, ap(st, 1.4))
        vignette(c, 0.55)

    def Hh(c, t, st):    # insomnia more common too, men and women
        bg(c, t)
        for i, lab in enumerate(['WOMEN', 'MEN']):
            x = 620 + i * 680
            person_icon(c, x, 470, 8.0, '#c8d6dc', ap(st, 0.2 + i * 0.4))
            arrow(c, x + 170, 360, 200, ap(st, 0.8 + i * 0.4), WARN, up=True)
            label(c, lab, x, 660, 46, INK, ap(st, 0.3 + i * 0.4))
        title(c, 'MORE INSOMNIA', 960, 830, 90, WARN, ap(st, 1.4))
        vignette(c, 0.5)

    def I(c, t, st):     # even a few times a month linked to more sleep problems
        bg(c, t)
        for d in range(28):
            x = 360 + (d % 7) * 150
            y = 300 + (d // 7) * 120
            rrect(c, x - 55, y - 45, x + 55, y + 45, 12, P('#1a2c30', 1.0))
            if d in (4, 16, 25):
                ecan(c, x, y, 0.22, ap(st, 0.3 + (d % 5) * 0.2, 0.3))
        title(c, 'A FEW TIMES', 1560, 420, 70, INK, ap(st, 0.6))
        title(c, 'A MONTH', 1560, 510, 70, INK, ap(st, 0.8))
        label(c, 'STILL LINKED TO', 1560, 610, 40, DIM, ap(st, 1.4))
        label(c, 'MORE SLEEP PROBLEMS', 1560, 660, 40, WARN, ap(st, 1.6))
        vignette(c, 0.5)

    def J(c, t, st):     # observational, can't prove cause; your mornings feel the difference
        if st < 2.4:
            bg(c, t)
            stamp_(c, 'OBSERVATIONAL', 960, 460, st - 0.2, 100, GOLD, -4)
            label(c, "CAN'T PROVE CAUSE", 960, 640, 52, INK, ap(st, 1.0))
            vignette(c, 0.5)
        else:
            bedroom(c, t, st, morning=1.0, clock_txt='6:30', awake=0.8, zoom=(1.0, 1.06), fx=800)
            tag(c, 'BETTER MORNINGS', 960, 220, 56, ap(st, 2.8), ACC)

    def K(c, t, st):     # tomorrow at 3, Dee will test you one last time
        office(c, t, st, 0.2, hh=3, mm=0)
        c.save()
        cam(c, 1100, 600, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        dee(c, 1240, 860, 380, pose=dict(rarm=70, rarm2=85), flip=True)
        ecan(c, 1060, 560, 0.4, 1.0)
        c.restore()
        day_card(c, 'MONTH 1', 420, 560, 0.7, back(ap(st, 1.4, 0.5)))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J), (C.cut(10), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: MONTH 1 =======================
def scene_c8(C):
    def A(c, t, st):     # one month, afternoons feel different
        office(c, t, st, 0.1, hh=3, mm=0)
        c.save()
        cam(c, 900, 600, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        desk(c, 1060, 860, 1.0, t, 0.8)
        you(c, 640, 860, 390, pose=pose_breathe(t))
        c.restore()
        energy_bar(c, 1620, 640, lerp(0.5, 0.85, ap(st, 0.4, 1.5)), 1.0)
        vignette(c, 0.55)

    def B(c, t, st):     # Dee holds out a can, "Want one?"
        office(c, t, st, 0.1)
        c.save()
        cam(c, 1000, 600, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        you(c, 640, 860, 390, pose=pose_breathe(t))
        dee(c, 1240, 860, 380, pose=dict(rarm=70, rarm2=85), flip=True)
        ecan(c, 1060, 560, 0.4, 1.0)
        c.restore()
        bubble(c, 1300, 330, 440, 100, back(ap(st, 0.4, 0.4)), DEE, tail=-1, label_='WANT ONE?', size=44)
        vignette(c, 0.55)

    def Cc(c, t, st):    # "No thanks." And you mean it
        office(c, t, st, 0.1)
        c.save()
        cam(c, 760, 600, lerp(1.05, 1.12, eio(clamp(st / 3.0))))
        you(c, 640, 860, 390, pose=pose_breathe(t))
        dee(c, 1240, 860, 380, flip=True)
        c.restore()
        bubble(c, 660, 330, 440, 100, back(ap(st, 0.1, 0.4)), ACC, tail=1, label_='NO THANKS.', size=46)
        check(c, 1000, 470, 90, ap(st, 1.0, 0.4))
        vignette(c, 0.55)

    def D(c, t, st):     # your energy isn't borrowed anymore, it's yours
        bg(c, t)
        energy_bar(c, 700, 700, lerp(0.3, 0.9, ap(st, 0.2, 1.4)), 1.0, ACC, 'YOUR ENERGY')
        ecan(c, 1100, 540, 0.8, 1.0 - ap(st, 0.2, 0.8))
        title(c, "IT'S YOURS", 1260, 560, 110, ACC, ap(st, 1.2))
        vignette(c, 0.5)

    def E(c, t, st):     # caffeine isn't the enemy for most healthy adults
        bg(c, t)
        cup(c, 640, 740, 1.2, t, 1.0)
        title(c, 'NOT THE ENEMY', 1260, 500, 100, INK, ap(st, 0.4))
        label(c, 'FOR MOST HEALTHY ADULTS', 1260, 590, 44, DIM, ap(st, 1.0))
        vignette(c, 0.5)

    def F(c, t, st):     # FDA: up to 400 mg a day
        bg(c, t)
        x0, x1, y = 260, 1160, 560
        rrect(c, x0, y - 40, x1, y + 40, 40, P('#ffffff', 0.12))
        k = ap(st, 0.3, 1.8)
        rrect(c, x0, y - 40, lerp(x0 + 80, x1, k), y + 40, 40, P(ACC, 1.0))
        c.drawLine(x1, y - 90, x1, y + 90, P(INK, 1.0, stroke=6))
        text(c, '400 MG', x1, y - 110, 60, 'anton', INK, ap(st, 0.6))
        label(c, 'A DAY, FOR MOST HEALTHY ADULTS', (x0 + x1) / 2, y + 150, 40, INK, ap(st, 1.2))
        note(c, 'FDA', x1, y + 210, ap(st, 1.4))
        vignette(c, 0.5)

    def G(c, t, st):     # energy drinks make it easy to blow past that
        bg(c, t)
        x0, x1, y = 200, 1100, 560
        rrect(c, x0, y - 40, x1 + 300, y + 40, 40, P('#ffffff', 0.12))
        per = 328 / 400 * (x1 - x0)
        for i in range(3):
            k = ap(st, 0.3 + i * 0.7, 0.5)
            xa = x0 + i * per
            xb = xa + per * k
            if k > 0:
                rrect(c, xa, y - 40, min(xb, x1 + 300), y + 40, 30, P(mix(GOLD, WARN, i / 2), 1.0))
                ecan(c, (xa + min(xb, x1 + 300)) / 2, y - 200, 0.45, k)
        c.drawLine(x1, y - 90, x1, y + 90, P(INK, 1.0, stroke=6))
        text(c, '400 MG', x1, y + 150, 50, 'anton', INK, 1.0)
        label(c, 'SOME 16 OZ CANS: UP TO 328 MG', 700, y + 250, 36, DIM, ap(st, 1.0))
        vignette(c, 0.5)

    def Hh(c, t, st):    # never mix them with alcohol
        bg(c, t)
        ecan(c, 640, 540, 1.0, 1.0)
        label(c, '+', 960, 580, 120, INK, 1.0)
        glass(c, 1280, 700, 1.0, 0.6, 1.0)
        cross(c, 960, 540, 280, ap(st, 0.3, 0.6), WARN, 1.0, width=22)
        title(c, 'NEVER MIX', 960, 190, 90, WARN, ap(st, 0.6))
        label(c, 'YOU FEEL LESS DRUNK THAN YOU ARE', 960, 870, 40, INK, ap(st, 2.2))
        vignette(c, 0.5)

    def I(c, t, st):     # 2 AM tonight, asleep, heart calm
        bedroom(c, t, st, clock_txt='2:00', clock_lit=0.6, zoom=(1.0, 1.08))
        heart(c, 1080, 330, 130, t, 58, a=ap(st, 0.6))
        big(c, 'HEART CALM', 700, 280, 100, ACC, st, 1.6)

    def J(c, t, st):     # that's what you quit for
        bg(c, t)
        sun(c, 960, 420, 90, t, ap(st, 0.1))
        title(c, "THAT'S WHAT", 960, 680, 100, INK, ap(st, 0.2))
        title(c, 'YOU QUIT FOR', 960, 800, 100, ACC, ap(st, 0.5))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # summary
        bg(c, t)
        items = [('A POUNDING HEADACHE', WARN), ('A SLIP YOU SURVIVE', GOLD), ('NIGHTS YOU GET BACK', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 1.0)
            x = 420 + i * 540
            c.drawCircle(x, 450, 150, P('#04100f', 0.85 * k))
            c.drawCircle(x, 450, 150, P(colr, k, stroke=6))
            if i == 0:
                brain(c, x, 445, 190, t, glow=0.3, a=k)
            elif i == 1:
                streak(c, x - 100, x + 100, 450, 6, t, slip=3, k_slip=1.0, after=1.0, a=k)
            else:
                moon(c, x, 450, 60, k)
            text(c, lab, x, 690, 38, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # doctor or pharmacist
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.05, eio(clamp(st / 4.0))))
        label(c, 'THE BEST WAY TO CUT BACK?', 960, 330, 48, DIM, ap(st, 0.1))
        title(c, 'ASK A DOCTOR', 960, 480, 120, INK, ap(st, 0.6))
        title(c, 'OR PHARMACIST', 960, 620, 90, ACC, ap(st, 1.0))
        c.restore()
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest / comment
        bg(c, t)
        timeline(c, 200, 1720, 300, TAGS, lerp(0, 7, eio(clamp(st / 2.0))), 1.0, size=24)
        title(c, 'WHICH DAY IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        tag(c, 'COMMENT BELOW', 960, 760, 50, ap(st, 0.9), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # next video: biting your nails / subscribe
        bg(c, t)
        label(c, 'NEXT VIDEO', 960, 200, 56, ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 300, 70, INK, ap(st, 0.2))
        hand(c, 1100, 560, 1.0, 0, ap(st, 0.4))
        title(c, 'BITING YOUR NAILS', 960, 840, 100, ACC, ap(st, 0.6))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
