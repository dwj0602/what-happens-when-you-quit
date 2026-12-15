"""Video 5 - What Happens When You Quit Vaping (Day by Day).

Facts on screen follow the script and meta.json sources (NCI withdrawal fact sheet, NHS cravings and withdrawal
pages, Benowitz et al. 2009 on nicotine half-life, AHA 2023 statement, Cosgrove et al. 2009 / NIDA brain-scan study,
Smokefree.gov craving and slip pages, CDC on brain development, Taylor et al. BMJ 2014 review, Truth Initiative survey).
Nothing is shown being used: the vape is a plain gray device with no logo, shown lying still, held out, crossed out or
thrown away, never with a vapor cloud. Curves marked "simplified" are schematic, not data plots.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles (set by the run, not the video)

TAGS = ['2 HOURS', 'DAY 1', 'DAY 3', 'DAY 5', 'WEEK 2', 'WEEK 3', 'MONTH 1', 'MONTH 3']
GOLD = '#f2c94c'
SKY = '#7fd6ff'
NIC = '#ffb86b'          # nicotine molecules (schematic)
REC = '#7fe8d6'          # receptors
WATER = '#9fd8ff'
JORDAN = '#b79cff'       # Jordan's chat bubbles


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
    """plain phone with a short chat: msgs = [(text, side 'L' incoming from Jordan / 'R' outgoing, k pop 0..1), ...]."""
    def scr(cc, x0, y0, x1, y1):
        cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#0e1a22'))
        cc.drawCircle(x0 + 44, y0 + 44, 22, P(JORDAN))
        text(cc, 'JORDAN', x0 + 76, y0 + 54, 26, 'black', INK, 1.0, align='left')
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
            rrect(cc, 0, 0, ww, hgt, 16, P(JORDAN if side == 'L' else ACC))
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


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # 2 hours after your last puff, half the nicotine is gone
        bg(c, t, glow=(1180, 470), k=0.2)
        vape_x(c, 470, 520, 1.1, t, k=clamp((st - 0.5) / 0.8), a=1.0 - 0.4 * ap(st, 2.0, 0.8))
        clock(c, 1110, 320, 100, t * 1.6, 1.0, ap(st, 0.4))
        title(c, '2 HOURS', 1500, 370, 120, INK, ap(st, 0.6))
        frac = lerp(1.0, 0.5, eio(clamp((st - 1.2) / 1.8)))
        meter(c, 1000, 600, 760, frac, 'NICOTINE IN YOUR BLOOD', '', NIC, ap(st, 0.8), h=56)
        big(c, 'HALF GONE', 1380, 800, 90, ACC, st, 2.9)
        vignette(c, 0.5)

    def B(c, t, st):     # day 3, middle of the night, you reach for the nightstand
        night_reach(c, t, st, 0.4)
        tag(c, 'DAY 3', 1450, 620, 60, ap(st, 0.2), WARN)
        tag(c, 'MIDDLE OF THE NIGHT', 1450, 730, 40, ap(st, 0.8), SKY)

    def Cc(c, t, st):    # which day is hardest? what do you get back?
        bg(c, t)
        cur = lerp(0, 7, eio(clamp(st / 2.4)))
        timeline(c, 200, 1720, 380, TAGS, cur, ap(st, 0), size=24)
        title(c, 'WHICH DAY IS HARDEST?', 960, 640, 104, INK, ap(st, 0.4))
        title(c, 'WHAT DO YOU GET BACK?', 960, 790, 80, ACC, ap(st, 1.6))
        q = ap(st, 1.0)
        for i in range(8):
            x = 200 + i * (1520 / 7)
            c.drawCircle(x, 380, 30 + 3 * math.sin(t * 4 + i), P(WARN, 0.45 * q, stroke=4))
        vignette(c, 0.5)

    def D(c, t, st):     # one simple reason: one morning when it's not the first thing you grab
        room_bg(c, t, 0.15, 0.0)
        window(c, 1240, 150, 1640, 470, ('#9fd2f0', '#f4d9a0'), sun_=True, t=t)
        c.save()
        cam(c, 760, 600, lerp(1.0, 1.08, eio(clamp(st / 5.5))))
        rrect(c, 60, 640, 760, 840, 30, P('#2c3e63'))
        rrect(c, 60, 600, 760, 660, 24, P('#d9dfeb', 0.85))
        person(c, 600, 840, 330, pose=dict(POSE_SIT, rarm=-150, rarm2=-170, larm=150, larm2=170), shadow=False)
        nightstand(c, 980, 840, 0.9, 1.0, t, lamp=0.0)
        c.restore()
        tag(c, 'ONE REASON', 1440, 600, 54, ap(st, 0.2), GOLD)
        if t > C.L(4) - 0.2:
            s4 = t - C.L(4)
            vape_x(c, 1440, 815, 0.33, t, k=clamp((s4 - 0.4) / 0.7), a=ap(s4, 0.1))
            label(c, 'NOT THE FIRST THING YOU GRAB', 1440, 700, 34, INK, ap(s4, 0.6))
        vignette(c, 0.5)

    def E(c, t, st):     # one change, deep in your brain, takes over a month
        bg(c, t, glow=(760, 460))
        c.save()
        cam(c, 760, 470, lerp(1.0, 1.12, eio(clamp(st / 3.2))))
        head(c, 760, 520, 1.25, t, brain_glow=lerp(0.1, 0.7, ss(0.4, 2.6, st)), sparks=ss(0.6, 2.6, st))
        c.restore()
        k = ap(st, 0.8)
        card(c, 1180, 330, 1720, 700, k, ACC)
        label(c, 'ONE CHANGE', 1450, 420, 44, DIM, k)
        title(c, 'OVER A MONTH', 1450, 560, 96, ACC, k)
        label(c, 'DEEP IN YOUR BRAIN', 1450, 640, 36, INK, k)
        vignette(c, 0.5)

    def F(c, t, st):     # title
        bg(c, t, glow=(960, 420))
        vape_x(c, 960, 540, 1.2, t, k=1.0, a=0.18 * ap(st, 0, 0.6))
        k = ap(st, 0.1, 0.5)
        rrect(c, 340, 280, 1580, 650, 30, P('#04100f', 0.65 * k))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 375, 74, INK, k)
        sc_ = lerp(1.25, 1.0, eout(clamp((st - 0.35) / 0.35)))
        c.save()
        c.translate(960, 590)
        c.scale(sc_, sc_)
        title(c, 'VAPING', 0, 0, 190, ACC, ap(st, 0.35, 0.3))
        c.restore()
        label(c, 'DAY BY DAY', 960, 760, 46, DIM, ap(st, 0.9))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: 2 HOURS =======================
def scene_c1(C):
    def A(c, t, st):     # within 1-2 hours of quitting, the first craving hits
        bg(c, t, k=0.25)
        time_card(c, '2 HOURS', 560, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        craving(c, 980, 300, 1760, 700, t, k=clamp((st - 1.6) / 2.0), waves=2, decay=1.0)
        tag(c, 'THE FIRST CRAVING', 1370, 790, 48, ap(st, 2.0), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # at your desk, hand pats your pocket / empty, you threw it out this morning
        room_bg(c, t, 0.1)
        window(c, 1360, 110, 1680, 320, ('#9fd2f0', '#d8e8f0'))
        c.save()
        cam(c, 760, 600, lerp(1.0, 1.08, eio(clamp(st / 5.0))))
        desk(c, 820, 840, 1.0, t)
        pat = math.sin(t * 9) * 14 * ap(st, 0.6)
        chair_person(c, 560, 840, 340, t, pose=dict(larm=-10 + pat, larm2=-20 + pat, rarm=-120, rarm2=-150))
        c.drawCircle(560 - 30, 840 - 150, 50 + 6 * math.sin(t * 5), P(WARN, 0.5 * ap(st, 0.6), stroke=5))
        c.restore()
        if t < C.L(2) - 0.1:
            tag(c, 'AT YOUR DESK', 1500, 620, 50, ap(st, 0.3), SKY)
        else:
            s2 = t - C.L(2)
            stamp_(c, 'EMPTY', 1480, 560, s2, 100, WARN, -6)
            trash(c, 1480, 860, 0.55, ap(s2, 0.8))
            vape(c, 1480, 640, 0.32, 80, ap(s2, 0.8) * (1 - ap(s2, 1.5, 0.5)))
            tag(c, 'THROWN OUT THIS MORNING', 1480, 420, 36, ap(s2, 1.0), SMOKE)
        vignette(c, 0.55)

    def Cc(c, t, st):    # nicotine is leaving your blood fast
        bg(c, t)
        cells(c, 0, 380, W, 620, t, co=0.0, n=30)
        rnd = random.Random(3)
        fade = 1 - ss(0.4, 2.4, st)
        for i in range(26):
            x = (rnd.uniform(0, W) + t * 140) % (W + 100) - 50
            y = rnd.uniform(410, 590)
            if rnd.random() < 0.5 + 0.5 * fade:
                nic_molecule(c, x, y, 11, 0.95 * (0.3 + 0.7 * fade))
        frac = lerp(1.0, 0.5, eio(clamp(st / 2.2)))
        meter(c, 200, 760, 900, frac, 'NICOTINE IN YOUR BLOOD', '', NIC, ap(st, 0.1), h=50)
        label(c, 'DROPPING FAST', 1150, 800, 44, ACC, ap(st, 0.9), align='left')
        vignette(c, 0.45)

    def D(c, t, st):     # your brain notices the drop before you do
        bg(c, t, k=0.3)
        c.save()
        cam(c, 900, 470, lerp(1.0, 1.1, eio(clamp(st / 2.8))))
        head(c, 860, 520, 1.25, t, buzz=ap(st, 0.4), warm=0.4, brain_glow=0.2)
        c.restore()
        tag(c, 'YOUR BRAIN NOTICES', 1430, 520, 52, ap(st, 0.5), WARN)
        vignette(c, 0.5)

    def E(c, t, st):     # nicotine gives heart rate and blood pressure a short-term push / today nothing is pushing
        bg(c, t)
        calm = ap(t, C.L(6) + 0.2, 1.4)
        bpm = lerp(92, 70, calm)
        heart(c, 440, 400, 300, t, bpm=bpm)
        ecg(c, 180, 720, 760, t, bpm=bpm, color=mix(WARN, ACC, calm), amp=70)
        for i, lab in enumerate(('HEART RATE', 'BLOOD PRESSURE')):
            y = 330 + i * 200
            label(c, lab, 960, y, 46, INK, ap(st, 0.4 + i * 0.4), align='left')
            push = (1 - calm) * ap(st, 0.8 + i * 0.4)
            arrow(c, 1560 + i * 0, y - 60, 70 * push + 1, push, WARN, 50, up=True)
        if calm < 0.02:
            label(c, 'A SHORT-TERM PUSH FROM NICOTINE', 960, 760, 34, DIM, ap(st, 1.6), align='left')
        if calm > 0:
            title(c, 'NOTHING IS PUSHING', 1300, 760, 76, ACC, calm)
        vignette(c, 0.5)

    def F(c, t, st):     # Jordan texts: how's it going? / you type: fine. you are not fine.
        room_bg(c, t, 0.1)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 5.0))))
        k1 = clamp((st - 0.9) / 0.35)
        k2 = clamp((t - C.L(8) - 0.6) / 0.35)
        chat(c, 760, 480, 1.35, t, [("how's it going?", 'L', k1), ('fine.', 'R', k2)])
        c.restore()
        tag(c, 'JORDAN QUIT LAST YEAR', 1420, 330, 42, ap(st, 0.6), JORDAN)
        if t > C.L(8) + 1.4:
            stamp_(c, 'NOT FINE', 1420, 620, t - C.L(8) - 1.4, 100, WARN, -6)
        vignette(c, 0.5)

    def G(c, t, st):     # by tonight, your whole body has an opinion
        room_bg(c, t, 0.2, ss(0.0, 1.6, st))
        window(c, 1300, 160, 1680, 470, (mix('#c98a5a', '#070c1e', ss(0, 1.6, st)), '#141c38'), moon_=st > 1.2)
        c.save()
        cam(c, 760, 520, lerp(1.0, 1.1, eio(clamp(st / 3.0))))
        body(c, 760, 860, 720, t, health=1.0, focus='brain')
        for i in range(4):
            ph = (t * 0.9 + i / 4) % 1.0
            c.drawCircle(760, 560, 120 + ph * 260, P(WARN, 0.5 * (1 - ph) * ap(st, 0.4), stroke=5))
        c.restore()
        tag(c, 'BY TONIGHT', 1490, 640, 56, ap(st, 0.6), WARN)
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(7), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: DAY 1 =======================
def fuse(c, x0, x1, y, k, t, a=1.0):
    """a fuse that burns from right to left: k = how much has burned (0..1)."""
    xe = lerp(x1, x0 + 40, clamp(k))
    q = skia.Path()
    q.moveTo(x0, y)
    xx = x0
    while xx <= xe:
        q.lineTo(xx, y + 10 * math.sin(xx * 0.03))
        xx += 6
    c.drawPath(q, P('#c9a06a', a, stroke=10))
    rrect(c, x0 - 120, y - 80, x0, y + 80, 20, P(WARN, a))
    sy = y + 10 * math.sin(xe * 0.03)
    for i in range(8):
        ang = t * 9 + i * 0.8
        c.drawLine(xe, sy, xe + math.cos(ang) * 30, sy + math.sin(ang) * 30, P(GOLD, a, stroke=4))
    c.drawCircle(xe, sy, 16, P('#ffd9a0', a, blur=6))


def scene_c2(C):
    def A(c, t, st):     # the first day without nicotine, your fuse gets very short
        bg(c, t, k=0.3)
        day_card(c, 'DAY 1', 520, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        fuse(c, 1050, 1760, 480, clamp((st - 1.5) / 4.0) * 0.8, t, ap(st, 1.3))
        tag(c, 'A VERY SHORT FUSE', 1400, 680, 50, ap(st, 2.2), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # someone chews a little too loudly; it feels personal
        room_bg(c, t, 0.25)
        rrect(c, 560, 600, 1360, 630, 10, P('#4a3628'))
        c.drawLine(640, 630, 640, 840, P('#3a2a20', stroke=14))
        c.drawLine(1280, 630, 1280, 840, P('#3a2a20', stroke=14))
        chew = 10 * abs(math.sin(t * 7))
        chair_person(c, 480, 840, 330, t, pose=dict(rarm=-60, rarm2=-110), chair=False)
        person(c, 1440, 830 - 10, 330, pose=dict(POSE_SIT, larm=-70, larm2=-120 - chew * 2), flip=True, band=False, body='#8a96a6')
        for i in range(3):
            ph = (t * 1.5 + i / 3) % 1.0
            c.drawArc(skia.Rect(1420 - 60 - ph * 60, 540 - 60 - ph * 60, 1420 + 60 + ph * 60, 540 + 60 + ph * 60), 150, 60, False,
                      P(INK, 0.6 * (1 - ph) * ap(st, 0.4), stroke=5))
        c.drawCircle(480, 560, 140 + 10 * math.sin(t * 6), P(WARN, 0.14 * ap(st, 0.8), blur=40))
        tag(c, 'IT FEELS PERSONAL', 960, 230, 50, ap(t, C.L(1) + 1.6), WARN)
        vignette(c, 0.55)

    def Cc(c, t, st):    # within a day, many people feel tense and on edge
        bg(c, t, k=0.3)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.08, eio(clamp(st / 3.6))))
        head(c, 720, 520, 1.25, t, buzz=ap(st, 0.3), warm=0.5)
        c.restore()
        tag(c, 'WITHIN A DAY', 1340, 460, 50, ap(st, 0.4), GOLD)
        tag(c, 'TENSE', 1240, 600, 48, ap(st, 1.6), WARN)
        tag(c, 'ON EDGE', 1520, 600, 48, ap(st, 2.2), WARN)
        vignette(c, 0.5)

    def D(c, t, st):     # restless. irritable. hard to focus.
        room_bg(c, t, 0.35)
        window(c, 1300, 200, 1660, 500, ('#9fd2f0', '#d8e8f0'))
        u = (st * 0.32) % 2.0
        x = lerp(300, 1000, u) if u < 1 else lerp(1000, 300, u - 1)
        person(c, x, 830, 340, pose=pose_walk(t * 1.3), flip=u >= 1)
        c.drawCircle(x, 640, 150 + 10 * math.sin(t * 6), P(WARN, 0.12, blur=40))
        for i, lab in enumerate(('RESTLESS', 'IRRITABLE', 'HARD TO FOCUS')):
            tag(c, lab, 1480, 620 + i * 90, 44, ap(t, C.L(3) + 0.1 + i * 0.6), WARN)
        vignette(c, 0.55)

    def E(c, t, st):     # you read the same email 3 times
        room_bg(c, t, 0.1)
        c.save()
        cam(c, 860, 470, lerp(1.0, 1.08, eio(clamp(st / 2.4))))
        sc_ = clamp(st / 2.0) * 3.0
        monitor(c, 860, 470, 1.1, t, scan=sc_ if sc_ < 3 else 0)
        c.restore()
        for i in range(3):
            k = ap(st, 0.3 + i * 0.66, 0.2)
            text(c, '%dx' % (i + 1), 1500, 300 + i * 150, 110, 'anton', GOLD if i < 2 else WARN, k) if not THUMB else None
        vignette(c, 0.5)

    def F(c, t, st):     # your brain got used to steady nicotine; now it has to adjust
        bg(c, t)
        dock = 1.0 - ap(st, 1.6, 1.4)
        receptors(c, 260, 1660, 620, t, n=8, extra=1.0, dock=dock, want=ap(st, 2.4, 1.0))
        label(c, 'NICOTINE RECEPTORS (SIMPLIFIED)', 1660, 780, 28, DIM, ap(st, 0.2), align='right')
        title(c, 'YOUR BRAIN IS ADJUSTING', 960, 230, 80, INK, ap(st, 2.0))
        vignette(c, 0.5)

    def G(c, t, st):     # night comes, you lie awake, wired / trouble sleeping is common
        night(c, t)
        moon(c, 1600, 200, 56)
        c.save()
        cam(c, 700, 640, lerp(1.0, 1.1, eio(clamp(st / 5.5))))
        bed(c, 680, 840, 1.25)
        person(c, 680 + 80, 840 - 215, 410, rot=-90, pose=dict(larm=-20, larm2=-40, rarm=0, rarm2=0))
        rrect(c, 680 - 120, 840 - 270, 680 + 375, 840 - 140, 32, P('#4a72a0'))
        c.restore()
        clock(c, 1460, 400, 110, t * 1.5, 1.0, ap(st, 0.3))
        tag(c, 'WIDE AWAKE', 1460, 620, 50, ap(st, 0.6), SKY)
        tag(c, 'TROUBLE SLEEPING: COMMON', 1460, 730, 40, ap(t, C.L(7) + 0.3), GOLD)
        vignette(c, 0.55)

    def Hh(c, t, st):    # Jordan texts: the first few days are the worst. hang in there.
        room_bg(c, t, 0.0, 0.8)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        chat(c, 760, 480, 1.35, t, [('the first few days are the worst', 'L', clamp((st - 0.4) / 0.35)),
                                    ('hang in there', 'L', clamp((st - 1.8) / 0.35))])
        c.restore()
        tag(c, 'JORDAN', 1420, 480, 52, ap(st, 0.3), JORDAN)
        vignette(c, 0.5)

    def I(c, t, st):     # because one day is harder than all the others
        bg(c, t, k=0.4)
        timeline(c, 200, 1720, 420, TAGS, 1.0, ap(st, 0), size=24)
        x = 200 + 2 * (1520 / 7)
        c.drawCircle(x, 420, 40 + 6 * math.sin(t * 5), P(WARN, 0.9 * ap(st, 0.4), stroke=6))
        title(c, 'ONE DAY IS HARDER', 960, 700, 100, WARN, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 3 =======================
def scene_c3(C):
    def A(c, t, st):     # day 3 is when withdrawal usually hits its peak
        bg(c, t, k=0.35)
        x0, y0, x1, y1 = 240, 280, 1680, 720
        axis(c, x0, x1, y1, 28, [(1, 'DAY 1'), (3, 'DAY 3'), (7, 'WEEK 1'), (14, 'WEEK 2'), (28, 'MONTH 1')], ap(st, 0.8), hi=3)
        curve(c, wd_f, x0, y0, x1, y1, 28, k=clamp((st - 1.2) / 1.8) * 0.45, a=ap(st, 1.0), color=WARN)
        label(c, 'WITHDRAWAL', x0, y0 - 60, 34, INK, ap(st, 1.0), align='left')
        xp = x0 + 3 / 28 * (x1 - x0)
        pk = ap(st, 2.6)
        c.drawCircle(xp, y0, 22 + 4 * math.sin(t * 6), P(WARN, pk, stroke=5))
        if not THUMB:
            text(c, 'PEAK', xp + 44, y0 + 10, 70, 'anton', WARN, pk, align='left')
        note(c, 'TYPICAL PATTERN, SIMPLIFIED', x1, y0 - 60, ap(st, 1.2))
        vignette(c, 0.5)

    def B(c, t, st):     # middle of the night, you reach / nothing there, just the charger cable
        night_reach(c, t, st, 0.3, empty_tag='JUST THE CHARGER', a_tag=ap(t, C.L(2) + 0.3))

    def Cc(c, t, st):    # anxiety often builds over these first 3 days
        bg(c, t, k=0.3)
        for i in range(3):
            h_ = (160 + 140 * i) * ap(st, 0.3 + i * 0.5, 0.6)
            x = 420 + i * 300
            rrect(c, x - 90, 760 - h_, x + 90, 760, 16, P(WARN, 0.85))
            text(c, 'DAY %d' % (i + 1), x, 820, 40, 'black', INK, ap(st, 0.2))
        c.drawLine(260, 760, 1260, 760, P('#ffffff', 0.35, stroke=3))
        label(c, 'ANXIETY OFTEN BUILDS', 760, 250, 56, INK, ap(st, 0.1))
        note(c, 'SIMPLIFIED', 1260, 300, ap(st, 0.6))
        head(c, 1560, 560, 0.75, t, buzz=ap(st, 1.2), warm=0.5)
        vignette(c, 0.5)

    def D(c, t, st):     # why so intense? nicotine made your brain grow extra receptors
        bg(c, t)
        extra = ap(st, 1.4, 1.6)
        receptors(c, 260, 1660, 640, t, n=8, extra=extra, dock=0.0, lit=0.3)
        title(c, 'WHY SO INTENSE?', 960, 230, 90, INK, ap(st, 0.1))
        tag(c, 'EXTRA RECEPTORS', 960, 380, 48, ap(st, 2.2), WARN)
        label(c, 'NICOTINE RECEPTORS (SIMPLIFIED)', 1660, 800, 28, DIM, ap(st, 0.3), align='right')
        vignette(c, 0.5)

    def E(c, t, st):     # brain-scan study: people who'd just quit smoking had about a quarter more
        bg(c, t)
        rows = [('PEOPLE WHO DON\'T SMOKE', 0.78, '', REC), ('JUST QUIT SMOKING', 0.98, 'ABOUT 1/4 MORE', WARN)]
        compare(c, 360, 420, 1200, rows, k=clamp((st - 0.4) / 1.8), gap=200)
        title(c, 'NICOTINE RECEPTORS', 960, 230, 80, INK, ap(st, 0.1))
        tag(c, 'A BRAIN-SCAN STUDY', 960, 790, 40, ap(st, 0.8), SKY)
        vignette(c, 0.5)

    def F(c, t, st):     # all of them, waiting
        bg(c, t, k=0.4)
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.15, eio(clamp(st / 1.6))))
        receptors(c, 260, 1660, 620, t, n=8, extra=1.0, want=1.0)
        c.restore()
        big(c, 'ALL WAITING', 960, 300, 120, WARN, st, 0.3)
        vignette(c, 0.55)

    def G(c, t, st):     # you text Jordan; she's awake; she gets it
        room_bg(c, t, 0.0, 1.0)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        chat(c, 760, 480, 1.35, t, [('day 3. this is hard', 'R', clamp((st - 0.3) / 0.35)),
                                    ("i know. it gets easier", 'L', clamp((st - 1.4) / 0.35))])
        c.restore()
        moon(c, 1500, 260, 50)
        tag(c, 'SHE GETS IT', 1420, 560, 52, ap(st, 1.9), JORDAN)
        vignette(c, 0.5)

    def Hh(c, t, st):    # after tonight, it usually starts getting easier
        bg(c, t)
        x0, y0, x1, y1 = 240, 280, 1680, 720
        axis(c, x0, x1, y1, 28, [(1, 'DAY 1'), (3, 'DAY 3'), (7, 'WEEK 1'), (14, 'WEEK 2'), (28, 'MONTH 1')], 1.0, hi=3)
        curve(c, wd_f, x0, y0, x1, y1, 28, k=lerp(0.11, 0.6, eio(clamp((st - 0.2) / 2.2))), color=WARN, color2=ACC, split=3.0)
        tag(c, 'EASIER', 1180, 430, 56, ap(st, 1.4), ACC)
        note(c, 'TYPICAL PATTERN, SIMPLIFIED', x1, y0 - 60, 1.0)
        vignette(c, 0.5)

    def I(c, t, st):     # your next test is at a party
        party_bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.08, 1.0, eout(clamp(st / 3.0))))
        person(c, 960, 830, 360, pose=pose_breathe(t))
        c.restore()
        tag(c, 'THE NEXT TEST', 960, 300, 60, ap(st, 0.8), GOLD)
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: DAY 5 =======================
def scene_c4(C):
    def A(c, t, st):     # day 5, a friend holds out a vape at a party
        party_bg(c, t)
        day_card(c, 'DAY 5', 420, 400, 0.6, back(clamp((st - 1.2) / 0.45)))
        c.save()
        cam(c, 1100, 560, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        person(c, 880, 830, 360, pose=pose_breathe(t))
        reach = ap(st, 1.6, 0.8)
        person(c, 1320, 830, 360, pose=dict(rarm=lerp(-8, 80, reach), rarm2=lerp(-2, 90, reach)), flip=True, band=False, body='#8a96a6')
        hx, hy = hand_pos(1320, 830, 360, lerp(-8, 80, reach), lerp(-2, 90, reach))
        vape(c, hx - 30, hy - 4, 0.26, 90, ap(st, 1.6))
        c.restore()
        vignette(c, 0.55)

    def B(c, t, st):     # the craving hits like a wave. what do you do?
        bg(c, t, k=0.6)
        craving(c, 160, 300, 1760, 780, t, k=clamp(st / 1.6), waves=3, decay=1.0)
        big(c, 'WHAT DO YOU DO?', 960, 560, 120, INK, st, 1.2)
        vignette(c, 0.55)

    def Cc(c, t, st):    # how long does a craving last? guess.
        bg(c, t)
        clock(c, 960, 480, 200, t * 0.5, 1.0, ap(st, 0.2))
        title(c, 'HOW LONG DOES A CRAVING LAST?', 960, 190, 78, INK, ap(st, 0.3))
        if t > C.L(3) - 0.15:
            big(c, 'GUESS.', 960, 780, 130, GOLD, t - C.L(3), 0)
        vignette(c, 0.5)

    def D(c, t, st):     # usually just a few minutes / it feels like forever. it isn't.
        bg(c, t)
        u = ap(st, 0.2, 1.4)
        ring(c, 600, 480, 200, 0.12 * u + 0.001, '', ACC, ap(st, 0.1), value='')
        clock(c, 600, 480, 150, t * 0.2, 1.0, ap(st, 0.1))
        title(c, 'A FEW', 1260, 420, 150, ACC, ap(st, 0.1))
        title(c, 'MINUTES', 1260, 580, 130, ACC, ap(st, 0.3))
        if t > C.L(5) - 0.1:
            s5 = t - C.L(5)
            label(c, 'FEELS LIKE FOREVER', 1260, 700, 44, DIM, ap(s5, 0.0))
            stamp_(c, "IT ISN'T", 1260, 820, s5 - 1.0, 70, ACC, -4)
        vignette(c, 0.5)

    def E(c, t, st):     # you have a line ready: no thanks, I quit
        party_bg(c, t)
        person(c, 760, 830, 360, pose=dict(rarm=-70, rarm2=-150))
        person(c, 1240, 830, 360, flip=True, band=False, body='#8a96a6')
        kb = back(clamp((st - 0.9) / 0.35))
        if kb > 0:
            c.save()
            c.translate(760, 300)
            c.scale(kb, kb)
            bubble(c, 0, 0, 480, 110, clamp(kb), '#e9f3f5', -1, 'NO THANKS, I QUIT.', '#0b1c1f', 44)
            c.restore()
        tag(c, 'HAVE A LINE READY', 1380, 260, 44, ap(st, 0.3), GOLD)
        vignette(c, 0.55)

    def F(c, t, st):     # step outside, breathe slowly: in through your nose, out through your mouth
        night(c, t)
        c.drawRect(skia.Rect(0, 820, W, H), P('#06100f'))
        br = 0.5 + 0.5 * math.sin(t * 1.0)
        c.save()
        cam(c, 760, 560, lerp(1.0, 1.08, eio(clamp(st / 4.5))))
        c.drawCircle(760, 560, 160 + 120 * br, P(ACC, 0.10 + 0.08 * br, blur=30))
        c.drawCircle(760, 560, 160 + 120 * br, P(ACC, 0.6, stroke=4))
        person(c, 760, 830, 380, pose=pose_breathe(t * 0.7))
        c.restore()
        tag(c, 'STEP OUTSIDE', 1400, 300, 50, ap(st, 0.3), SKY)
        if not THUMB:
            inn = math.cos(t * 1.0) > 0
            tag(c, 'IN: NOSE' if inn else 'OUT: MOUTH', 1400, 520, 56, ap(st, 1.2), ACC)
        vignette(c, 0.5)

    def G(c, t, st):     # the wave passes; you're still standing
        bg(c, t)
        x0, y0, x1, y1 = 200, 300, 1500, 760
        u = clamp((st - 0.2) / 1.8)
        p = skia.Path()
        xx = x0
        first = True
        while xx <= lerp(x0, x1, u):
            v = (xx - x0) / (x1 - x0)
            yv = math.sin(math.pi * clamp(v / 0.6)) ** 1.4 if v < 0.6 else 0.0
            yy = y1 - yv * (y1 - y0)
            p.moveTo(xx, yy) if first else p.lineTo(xx, yy)
            first = False
            xx += 3
        c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.3, stroke=3))
        c.drawPath(p, P(WARN, 0.3, stroke=14, blur=6))
        c.drawPath(p, P(mix(WARN, ACC, ss(0.5, 0.8, u)), 1.0, stroke=6))
        label(c, 'A CRAVING', x0, y0 - 30, 38, INK, ap(st, 0.1), align='left')
        person(c, 1680, 790, 300, pose=pose_breathe(t), alpha=ap(st, 1.4))
        check(c, 1680, 400, 110, clamp((st - 1.8) / 0.5), ACC, ap(st, 1.8))
        vignette(c, 0.5)

    def Hh(c, t, st):    # the most surprising change is still coming, deep in your brain
        bg(c, t, glow=(760, 460))
        c.save()
        cam(c, 760, 470, lerp(1.0, 1.18, eio(clamp(st / 4.0))))
        head(c, 760, 520, 1.25, t, brain_glow=0.6 * (0.5 + 0.5 * math.sin(t * 3)), sparks=0.6)
        c.restore()
        title(c, 'STILL COMING', 1400, 480, 100, ACC, ap(st, 0.6))
        label(c, 'THE MOST SURPRISING CHANGE', 1400, 570, 38, INK, ap(st, 1.2))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: WEEK 2 =======================
def scene_c5(C):
    def A(c, t, st):     # week 2: you sit through a whole movie without stepping out
        room_bg(c, t, 0.0, 0.7)
        day_card(c, 'WEEK 2', 360, 330, 0.55, back(clamp((st - 1.2) / 0.45)))
        c.save()
        cam(c, 1000, 560, lerp(1.0, 1.06, eio(clamp(st / 4.0))))
        tv(c, 1240, 400, 0.85, t)
        couch(c, 760, 840, 0.9)
        person(c, 720, 850, 300, pose=POSE_SIT)
        c.restore()
        meter(c, 1100, 720, 480, clamp((st - 1.6) / 2.6), 'THE WHOLE MOVIE', '', SKY, ap(st, 1.6), h=36)
        vignette(c, 0.55)

    def B(c, t, st):     # no vape break, no patting your pockets
        bg(c, t)
        vape_x(c, 620, 520, 1.0, t, k=clamp((st - 0.2) / 0.6))
        tag(c, 'NO VAPE BREAK', 620, 820, 50, ap(st, 0.3), WARN)
        c.save()
        c.translate(1300, 480)
        rrect(c, -190, -210, 190, 210, 30, P('#3f5f86'))
        pk = skia.Path.Polygon([(-120, -120), (120, -120), (120, 60), (0, 140), (-120, 60)], True)
        c.drawPath(pk, P('#35527a'))
        st_ = P(GOLD, 0.8, stroke=4)
        st_.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawPath(pk, st_)
        c.restore()
        cross(c, 1300, 480, 170, clamp((st - 1.2) / 0.6), WARN, 1.0)
        tag(c, 'NO PATTING POCKETS', 1300, 820, 50, ap(st, 1.4), WARN)
        vignette(c, 0.5)

    def Cc(c, t, st):    # after the first week, withdrawal usually starts to ease
        bg(c, t)
        x0, y0, x1, y1 = 240, 280, 1680, 720
        axis(c, x0, x1, y1, 28, [(1, 'DAY 1'), (3, 'DAY 3'), (7, 'WEEK 1'), (14, 'WEEK 2'), (28, 'MONTH 1')], 1.0, hi=14)
        curve(c, wd_f, x0, y0, x1, y1, 28, k=lerp(0.2, 0.5, eio(clamp(st / 2.4))), color=WARN, color2=ACC, split=7.0)
        xm = x0 + 14 / 28 * (x1 - x0)
        ym = y1 - wd_f(14) * (y1 - y0)
        km = ap(st, 2.2)
        c.drawCircle(xm, ym, 16 + 3 * math.sin(t * 6), P(ACC, km))
        tag(c, 'YOU ARE HERE', xm, ym - 60, 40, km, ACC)
        label(c, 'WITHDRAWAL', x0, y0 - 60, 34, INK, 1.0, align='left')
        note(c, 'TYPICAL PATTERN, SIMPLIFIED', x1, y0 - 60, 1.0)
        vignette(c, 0.5)

    def D(c, t, st):     # the short fuse can take 2 to 4 weeks to settle / snapping is normal
        bg(c, t)
        timeline(c, 300, 1620, 420, ['WEEK 1', 'WEEK 2', 'WEEK 3', 'WEEK 4'], lerp(0, 3, eio(clamp(st / 2.4))), 1.0, size=30)
        k = ap(st, 0.6)
        x2 = 300 + (1320 / 3)
        rrect(c, x2 - 30, 340, 1620 + 30, 500, 40, P(GOLD, 0.15 * k))
        rrect(c, x2 - 30, 340, 1620 + 30, 500, 40, P(GOLD, 0.9 * k, stroke=4))
        title(c, '2 TO 4 WEEKS', 1180, 640, 100, GOLD, k)
        label(c, 'FOR THE SHORT FUSE TO SETTLE', 1180, 720, 40, INK, ap(st, 1.0))
        if t > C.L(4) - 0.1:
            stamp_(c, "THAT'S NORMAL", 560, 700, t - C.L(4) - 0.4, 70, ACC, -5)
        vignette(c, 0.5)

    def E(c, t, st):     # if you're under 25, your brain is still developing
        bg(c, t, glow=(760, 460))
        c.save()
        cam(c, 760, 470, lerp(1.0, 1.08, eio(clamp(st / 3.6))))
        head(c, 760, 520, 1.25, t, brain_glow=0.5, sparks=ss(0.4, 2.4, st))
        c.restore()
        title(c, 'UNDER 25?', 1400, 430, 110, GOLD, ap(st, 0.3))
        label(c, 'YOUR BRAIN IS STILL DEVELOPING', 1400, 520, 36, INK, ap(st, 1.0))
        note(c, 'CDC: UNTIL ABOUT AGE 25', 1400, 590, ap(st, 1.6), align='center')
        vignette(c, 0.5)

    def F(c, t, st):     # nicotine can harm the parts that handle attention, learning and mood
        bg(c, t, k=0.2)
        brain(c, 760, 500, 620, t, glow=0.2, sparks=0.0)
        spots = [((640, 400), 'ATTENTION', 1180, 300), ((780, 470), 'LEARNING', 1240, 470), ((860, 560), 'MOOD', 1180, 640)]
        for i, ((bx, by), lab, lx, ly) in enumerate(spots):
            k = ap(st, 0.4 + i * 0.7)
            if k > 0:
                callout(c, bx, by, lx, ly, lab, k, WARN)
        vignette(c, 0.5)

    def G(c, t, st):     # now they keep developing without it
        bg(c, t, glow=(760, 460))
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.1, eio(clamp(st / 2.0))))
        brain(c, 760, 500, 620, t, glow=lerp(0.2, 0.9, ap(st, 0.2, 1.4)), sparks=ap(st, 0.4, 1.4))
        c.restore()
        vape_x(c, 1440, 470, 0.55, t, k=clamp((st - 0.3) / 0.6))
        tag(c, 'WITHOUT NICOTINE', 1440, 760, 46, ap(st, 0.8), ACC)
        vignette(c, 0.5)

    def Hh(c, t, st):    # then week 3 brings a really bad day
        room_bg(c, t, 0.0, 0.5)
        day_card(c, 'WEEK 3', 640, 480, 0.8, back(clamp((st - 0.1) / 0.45)))
        storm(c, 1300, 360, 1.3, t, ap(st, 0.6))
        tag(c, 'A REALLY BAD DAY', 1300, 760, 50, ap(st, 1.2), WARN)
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: WEEK 3 =======================
def streak(c, x0, x1, y, n, t, slip=None, k_slip=0.0, lit=1.0, a=1.0, after=0.0):
    """one dot per day; slip = index of the slip day (coral); after 0..1 = days after the slip light up again."""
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
            colr = ACC if i <= lit * (n - 1) else '#2a3a40'
            r = 14
        c.drawCircle(x, y, r, P(colr, a))


def scene_c6(C):
    def A(c, t, st):     # week 3, a terrible day, and someone offers you a vape
        room_bg(c, t, 0.0, 0.6)
        storm(c, 560, 260, 0.9, t, ap(st, 0.2))
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.08, eio(clamp(st / 3.6))))
        person(c, 820, 830, 360, pose=POSE_HEAD_DOWN)
        reach = ap(st, 1.8, 0.8)
        person(c, 1260, 830, 360, pose=dict(rarm=lerp(-8, 80, reach), rarm2=lerp(-2, 90, reach)), flip=True, band=False, body='#8a96a6')
        hx, hy = hand_pos(1260, 830, 360, lerp(-8, 80, reach), lerp(-2, 90, reach))
        vape(c, hx - 30, hy - 4, 0.26, 90, ap(st, 1.8))
        c.restore()
        vignette(c, 0.55)

    def B(c, t, st):     # you don't even think. one puff.
        bg(c, t, k=0.4)
        k = ap(st, 0.8, 0.4)
        streak(c, 200, 1720, 520, 21, t, slip=20, k_slip=k, lit=1.0)
        label(c, 'WEEK 1', 200 + 3 * 76, 600, 30, DIM, 1.0)
        label(c, 'WEEK 3', 1720 - 76, 600, 30, DIM, 1.0)
        tag(c, 'ONE PUFF', 1560, 380, 56, k, WARN)
        vignette(c, 0.5)

    def Cc(c, t, st):    # the guilt hits harder than the nicotine
        room_bg(c, t, 0.0, 0.5)
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.1, eio(clamp(st / 2.6))))
        person(c, 960, 830, 380, pose=POSE_HEAD_DOWN)
        g = ap(st, 0.3, 1.0)
        c.drawCircle(960, 360, 220, P('#3a4452', 0.6 * g, blur=40))
        storm(c, 960, 300, 0.8, t, g, rain=False)
        c.restore()
        tag(c, 'GUILT', 1360, 330, 60, ap(st, 0.6), SMOKE)
        vignette(c, 0.6)

    def D(c, t, st):     # is it over? back to zero? / NO.
        bg(c, t, k=0.3)
        if t < C.L(4) - 0.1:
            streak(c, 200, 1720, 560, 21, t, slip=20, k_slip=1.0, lit=lerp(1.0, 0.0, ap(st, 1.0, 1.2)))
            title(c, 'BACK TO ZERO?', 960, 360, 120, INK, ap(st, 0.6))
        else:
            streak(c, 200, 1720, 560, 21, t, slip=20, k_slip=1.0, lit=1.0)
            big(c, 'NO.', 960, 380, 220, ACC, t - C.L(4), 0)
        vignette(c, 0.5)

    def E(c, t, st):     # slips are common, especially in the first 3 months / one bump in the road
        bg(c, t)
        x0, x1, y = 160, 1700, 640
        p = skia.Path()
        p.moveTo(x0, y)
        bx = 760
        p.lineTo(bx - 60, y)
        p.quadTo(bx, y - 90, bx + 60, y)
        p.lineTo(x1, y)
        c.drawPath(p, P('#3a4a50', stroke=60, cap='butt'))
        dash = P('#e9f3f5', 0.6, stroke=6)
        dash.setPathEffect(skia.DashPathEffect.Make([40, 30], -t * 80))
        c.drawPath(p, dash)
        u = clamp(st / 5.5)
        xx = lerp(x0 + 60, x1 - 160, u)
        yy = y - 40 - (60 * math.exp(-((xx - bx) / 50) ** 2))
        person(c, xx, yy + 6, 220, pose=pose_walk(t * 1.2))
        c.drawCircle(bx, y - 70, 18, P(WARN, ap(st, 0.4)))
        tag(c, 'A SLIP', bx, y + 120, 44, ap(st, 0.4), WARN)
        flag_x = x1 - 90
        c.drawLine(flag_x, y - 30, flag_x, y - 230, P(INK, stroke=6))
        c.drawPath(skia.Path.Polygon([(flag_x, y - 230), (flag_x + 90, y - 200), (flag_x, y - 170)], True), P(ACC))
        if t < C.L(6) - 0.1:
            title(c, 'SLIPS ARE COMMON', 760, 300, 90, INK, ap(st, 0.2))
        else:
            title(c, 'A BUMP IN THE ROAD', 760, 300, 90, INK, ap(t, C.L(6)))
            label(c, 'NOT THE END OF IT', 760, 380, 44, ACC, ap(t, C.L(6) + 1.2))
        vignette(c, 0.5)

    def F(c, t, st):     # Jordan asks: what set it off?
        room_bg(c, t, 0.0, 0.5)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        chat(c, 760, 480, 1.35, t, [('i slipped', 'R', clamp((st - 0.2) / 0.35)),
                                    ('ok. what set it off?', 'L', clamp((st - 1.0) / 0.35))])
        c.restore()
        tag(c, 'ONE QUESTION', 1420, 480, 52, ap(st, 1.4), JORDAN)
        vignette(c, 0.5)

    def G(c, t, st):     # a bad day, with a vape in reach: now you know your trigger
        bg(c, t)
        storm(c, 560, 430, 0.8, t, ap(st, 0.2))
        tag(c, 'A BAD DAY', 560, 700, 46, ap(st, 0.3), SMOKE)
        title(c, '+', 960, 500, 120, INK, ap(st, 0.8))
        vape(c, 1360, 480, 0.55, 0, ap(st, 1.0))
        tag(c, 'IN REACH', 1360, 700, 46, ap(st, 1.1), SMOKE)
        big(c, 'YOUR TRIGGER', 960, 280, 90, GOLD, st, 2.0)
        vignette(c, 0.5)

    def Hh(c, t, st):    # you're not back at day 1. and soon, the cravings start to fade.
        bg(c, t, glow=(960, 520))
        streak(c, 200, 1720, 420, 21, t, slip=12, k_slip=1.0, lit=1.0, after=ap(st, 0.3, 2.0))
        title(c, 'BACK ON TRACK', 960, 260, 100, ACC, ap(st, 0.4))
        craving(c, 300, 560, 1620, 800, t, k=clamp((t - C.L(9) - 1.6) / 1.6), waves=5, decay=0.55, a=ap(t, C.L(9) + 1.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: MONTH 1 =======================
def scene_c7(C):
    def A(c, t, st):     # 1 month without nicotine, and the cravings start to back off
        bg(c, t)
        day_card(c, 'MONTH 1', 480, 470, 0.85, back(clamp((st - 1.2) / 0.45)))
        craving(c, 900, 300, 1760, 720, t, k=clamp((st - 1.4) / 2.2), waves=6, decay=0.6)
        tag(c, 'BACKING OFF', 1330, 800, 48, ap(st, 2.4), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # your coffee break is just a coffee break now
        room_bg(c, t, 0.15)
        window(c, 1300, 160, 1680, 470, ('#9fd2f0', '#f4d9a0'), sun_=True, t=t)
        c.save()
        cam(c, 760, 560, lerp(1.0, 1.08, eio(clamp(st / 3.0))))
        person(c, 700, 840, 380, pose=dict(rarm=-60, rarm2=-150))
        cup(c, 790, 520, 0.32, t, 1.0)
        c.restore()
        tag(c, 'JUST A COFFEE BREAK', 1480, 640, 46, ap(st, 0.6), ACC)
        vignette(c, 0.5)

    def Cc(c, t, st):    # Britain's health service: cravings hardest in the first 28 days / after that, easier
        bg(c, t)
        u = clamp((st - 0.3) / 2.6)
        for i in range(28):
            col_i, row = i % 7, i // 7
            x = 300 + col_i * 110
            y = 330 + row * 110
            on = i < u * 28
            green = t > C.L(3) - 0.1 and on
            colr = ACC if green else (WARN if on else '#1a2c30')
            rrect(c, x - 44, y - 44, x + 44, y + 44, 14, P(colr, 0.9 if on else 1.0))
            text(c, str(i + 1), x, y + 14, 36, 'black', '#05140c' if on else DIM, 1.0) if not THUMB else None
        k = ap(st, 0.6)
        title(c, 'FIRST 28 DAYS', 1440, 520, 90, WARN, k)
        label(c, 'CRAVINGS ARE HARDEST', 1440, 600, 40, INK, k)
        if t > C.L(3) - 0.1:
            tag(c, 'THEN OFTEN EASIER', 1440, 760, 46, ap(t, C.L(3)), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # and your mood? this part surprises people
        bg(c, t)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.1, eio(clamp(st / 2.4))))
        head(c, 760, 520, 1.25, t, brain_glow=0.3)
        c.restore()
        title(c, 'YOUR MOOD?', 1400, 500, 120, GOLD, ap(st, 0.3))
        vignette(c, 0.5)

    def E(c, t, st):     # review of 26 studies: quitting smoking linked to less anxiety, depression and stress
        bg(c, t)
        for i in range(26):
            k = ap(st, 0.1 + i * 0.06, 0.25)
            x = 260 + (i % 9) * 92
            y = 330 + (i // 9) * 120
            doc(c, x, y, 1.0, k)
        label(c, 'A REVIEW OF 26 STUDIES', 630, 720, 44, INK, ap(st, 1.0))
        note(c, 'PEOPLE WHO QUIT SMOKING', 630, 780, ap(st, 1.4), align='center')
        for i, lab in enumerate(('ANXIETY', 'DEPRESSION', 'STRESS')):
            k = ap(st, 2.4 + i * 0.6)
            y = 380 + i * 150
            label(c, lab, 1240, y + 14, 50, INK, k, align='left')
            arrow(c, 1620, y - 50, 90 * k + 1, k, ACC, 54)
        vignette(c, 0.5)

    def F(c, t, st):     # for vaping, the research is newer
        bg(c, t)
        vape(c, 760, 520, 0.9, 0, ap(st, 0.1))
        c.drawCircle(1000, 400, 110, P(SKY, ap(st, 0.3), stroke=14))
        c.drawLine(1080, 480, 1180, 580, P(SKY, ap(st, 0.3), stroke=22))
        tag(c, 'NEWER RESEARCH', 1300, 760, 50, ap(st, 0.6), SKY)
        vignette(c, 0.5)

    def G(c, t, st):     # survey: 9 in 10 people who quit vaping felt less stressed, anxious or depressed / not everyone, but most
        bg(c, t)
        k_lit = clamp((st - 1.4) / 1.6)
        people(c, 960, 430, 10, 1, 9, k=k_lit, color=ACC, s=4.2, gapx=150)
        title(c, '9 IN 10', 960, 260, 110, ACC, ap(st, 1.0))
        label(c, 'SAID THEY FELT LESS STRESSED, ANXIOUS OR DEPRESSED', 960, 640, 36, INK, ap(st, 1.8))
        note(c, 'ONE SURVEY OF PEOPLE WHO QUIT VAPING', 960, 700, ap(st, 2.4), align='center')
        if t > C.L(8) - 0.1:
            s8 = t - C.L(8)
            tag(c, 'NOT EVERYONE', 760, 820, 44, ap(s8, 0.0), SMOKE)
            tag(c, 'BUT MOST', 1160, 820, 44, ap(s8, 0.7), ACC)
        vignette(c, 0.5)

    def Hh(c, t, st):    # and the biggest change is one you can't feel
        bg(c, t, glow=(960, 460))
        c.save()
        cam(c, 960, 470, lerp(1.0, 1.15, eio(clamp(st / 3.0))))
        brain(c, 960, 470, 640, t, glow=0.15 + 0.25 * (0.5 + 0.5 * math.sin(t * 2)), sparks=0.3, a=0.7)
        c.restore()
        title(c, "THE CHANGE YOU CAN'T FEEL", 960, 820, 80, ACC, ap(st, 0.5))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: MONTH 3 =======================
def scene_c8(C):
    def A(c, t, st):     # 3 months in, something in your brain has quietly reset
        bg(c, t, glow=(1240, 470))
        day_card(c, 'MONTH 3', 520, 470, 0.85, back(clamp((st - 1.2) / 0.45)))
        g = ss(1.4, 3.2, st)
        brain(c, 1300, 470, 560, t, glow=lerp(0.15, 0.9, g), sparks=g, a=ap(st, 1.3))
        tag(c, 'QUIETLY RESET', 1300, 780, 50, ap(st, 2.2), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # remember those extra receptors from day 3?
        bg(c, t, k=0.3)
        receptors(c, 260, 1660, 620, t, n=8, extra=1.0, want=0.5)
        tag(c, 'FROM DAY 3', 960, 260, 54, ap(st, 0.2), WARN)
        label(c, 'EXTRA RECEPTORS (SIMPLIFIED)', 960, 790, 34, DIM, ap(st, 0.6))
        vignette(c, 0.5)

    def Cc(c, t, st):    # how long until they matched people who'd never smoked? guess.
        bg(c, t)
        rows = [('NEVER SMOKED', 0.78, '', REC), ('AFTER QUITTING', 0.98, '', WARN)]
        compare(c, 360, 380, 1200, rows, k=clamp((st - 0.3) / 1.4), gap=180)
        title(c, 'HOW LONG UNTIL THEY MATCH?', 960, 220, 80, INK, ap(st, 0.6))
        if t > C.L(3) - 0.15:
            big(c, 'GUESS.', 960, 790, 130, GOLD, t - C.L(3), 0)
        vignette(c, 0.5)

    def D(c, t, st):     # 6 to 12 weeks / adapted back
        bg(c, t, glow=(960, 520))
        x0, x1, y = 260, 1660, 320
        c.drawLine(x0, y, x1, y, P('#ffffff', 0.25, stroke=8))
        for wk in range(0, 13):
            xx = lerp(x0, x1, wk / 12)
            c.drawLine(xx, y - 12, xx, y + 12, P('#ffffff', 0.4, stroke=3))
            if wk in (0, 6, 12) and not THUMB:
                text(c, 'WEEK %d' % wk if wk else 'QUIT', xx, y + 56, 28, 'black', INK if wk else DIM, 1.0)
        k = ap(st, 0.1)
        rrect(c, lerp(x0, x1, 0.5), y - 40, x1, y + 40, 30, P(ACC, 0.25 * k))
        rrect(c, lerp(x0, x1, 0.5), y - 40, x1, y + 40, 30, P(ACC, k, stroke=4))
        title(c, '6 TO 12 WEEKS', 960, 520, 110, ACC, ap(st, 0.1))
        receptors(c, 460, 1460, 760, t, n=8, extra=1.0 - ap(st, 0.6, 2.0), lit=0.4)
        if t > C.L(5) - 0.1:
            tag(c, 'ADAPTED BACK', 1560, 520, 44, ap(t, C.L(5) + 1.6), ACC)
        vignette(c, 0.5)

    def E(c, t, st):     # one ordinary morning, you wake up and reach for a glass of water
        room_bg(c, t, 0.1, 0.0)
        window(c, 1260, 150, 1640, 470, ('#9fd2f0', '#f4d9a0'), sun_=True, t=t)
        c.save()
        cam(c, 900, 600, lerp(1.0, 1.1, eio(clamp(st / 5.0))))
        c.drawRect(skia.Rect(0, 0, W, H), P(GOLD, 0.05))
        rrect(c, -100, 640, 640, 840, 30, P('#2c3e63'))
        rrect(c, -100, 600, 640, 660, 24, P('#d9dfeb', 0.85))
        nightstand(c, 920, 840, 1.0, 1.0, t, lamp=0.0, cable_=True, glass_=True)
        u = eio(clamp((st - 0.6) / 1.6))
        hand(c, lerp(380, 900, u), 482, 0.8, lerp(8, -2, u), 1.0, sleeve='#5f8a96')
        c.restore()
        tag(c, 'ONE ORDINARY MORNING', 1450, 620, 44, ap(st, 0.3), GOLD)
        vignette(c, 0.45)

    def F(c, t, st):     # not the vape; you don't even notice until lunch
        bg(c, t, glow=(1300, 420))
        vape_x(c, 560, 520, 1.0, t, k=clamp((st - 0.2) / 0.6))
        clock(c, 1300, 420, 160, t * 0.6 + 0.0, 1.0, ap(st, 0.6))
        sun(c, 1300, 420, 30, t, ap(st, 0.6) * 0.0)
        tag(c, 'UNTIL LUNCH', 1300, 680, 52, ap(st, 1.2), GOLD)
        tag(c, "YOU DIDN'T EVEN NOTICE", 1300, 790, 44, ap(st, 1.8), ACC)
        vignette(c, 0.5)

    def G(c, t, st):     # that charger cable on the nightstand? it finally goes in the trash
        room_bg(c, t, 0.1)
        nightstand(c, 640, 840, 0.95, 1.0, t, cable_=False, glass_=True)
        trash(c, 1300, 840, 0.95)
        u = clamp((st - 1.6) / 1.0)
        x = lerp(680, 1300, eio(u))
        y = lerp(500, 520, u) - 260 * math.sin(math.pi * u) if u < 1 else 520 + 0
        if u < 1:
            c.save()
            c.translate(x, y)
            c.rotate(u * 220)
            cable(c, 0, 0, 0.55, 1.0, t)
            c.restore()
        else:
            check(c, 1300, 420, 110, clamp((st - 2.8) / 0.4), ACC, 1.0)
        tag(c, 'FINALLY', 960, 220, 56, ap(st, 0.4), ACC)
        vignette(c, 0.5)

    def Hh(c, t, st):    # you text Jordan: 3 months. she sends back: told you.
        room_bg(c, t, 0.15)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.06, eio(clamp(st / 3.0))))
        chat(c, 760, 480, 1.35, t, [('3 months.', 'R', clamp((st - 0.4) / 0.35)),
                                    ('told you.', 'L', clamp((st - 1.9) / 0.35))])
        c.restore()
        if st > 2.0:
            rnd = random.Random(5)
            for i in range(30):
                ph = (st - 2.0) * rnd.uniform(0.3, 0.6) + rnd.random() * 0.3
                x = 1100 + rnd.uniform(-60, 700)
                y = 140 + (ph % 1.0) * 700
                sparkle(c, x, y, rnd.uniform(8, 16), t + i, 0.9, rnd.choice([GOLD, ACC, SKY, JORDAN]))
        tag(c, '3 MONTHS', 1440, 480, 64, ap(st, 0.6), ACC)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # summary
        bg(c, t)
        items = [('A HARD FIRST WEEK', WARN), ('A SLIP YOU SURVIVE', GOLD), ('A BRAIN THAT RESETS', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 1.0)
            x = 420 + i * 540
            c.drawCircle(x, 450, 150, P('#04100f', 0.85 * k))
            c.drawCircle(x, 450, 150, P(colr, k, stroke=6))
            if i == 0:
                craving(c, x - 95, 390, x + 95, 510, t, 1.0, k, waves=2, decay=0.6)
            elif i == 1:
                streak(c, x - 100, x + 100, 450, 6, t, slip=3, k_slip=1.0, after=1.0, a=k)
            else:
                brain(c, x, 445, 190, t, glow=0.6, sparks=0.4, a=k)
            text(c, lab, x, 690, 40, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # talk to a doctor or pharmacist; free help in the description
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.05, eio(clamp(st / 6.0))))
        title(c, 'TALK TO A DOCTOR', 960, 330, 120, INK, ap(st, 0.2))
        title(c, 'OR PHARMACIST', 960, 480, 100, ACC, ap(st, 0.8))
        label(c, 'ABOUT THE BEST WAY FOR YOU TO QUIT', 960, 560, 40, DIM, ap(st, 1.6))
        k = ap(st, 3.0)
        card(c, 560, 630, 1360, 830, k, GOLD)
        label(c, 'FREE HELP (US)', 960, 690, 36, GOLD, k)
        title(c, '1-800-QUIT-NOW', 960, 790, 80, INK, k)
        c.restore()
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest / comment
        bg(c, t)
        timeline(c, 220, 1700, 300, TAGS, lerp(0, 7, eio(clamp(st / 2.0))), 1.0, size=24)
        title(c, 'WHICH DAY IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        tag(c, 'COMMENT BELOW', 960, 760, 50, ap(st, 0.9), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # next time: using your phone in bed / subscribe
        bg(c, t)
        label(c, 'NEXT VIDEO', 960, 200, 56, ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 300, 70, INK, ap(st, 0.2))
        bed(c, 960, 690, 0.75, ap(st, 0.4))
        phone(c, 1060, 470, 0.32, t, 1.0, ap(st, 0.5))
        title(c, 'USING YOUR PHONE IN BED', 960, 820, 96, ACC, ap(st, 0.6))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
