"""Video 3 - What Happens When You Quit Caffeine (Day by Day).

Facts on screen follow the script and meta.json sources (Juliano and Griffiths 2004 review, Johns Hopkins, FDA, AASM
2013 sleep study, University of Bristol 2010 study, University of Vermont / Johns Hopkins 2009 brain blood flow study,
NIH News in Health on adenosine, Cleveland Clinic, MedlinePlus). No brand is named or drawn: every mug, carafe, can,
bottle and box is plain, with no logo or wording. Charts marked "typical pattern" are schematic, not data plots.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles (set by the run, not the video)

TAGS = ['HOUR 6', 'HOUR 12', 'DAY 2', 'DAY 3', 'NIGHT 3', 'DAY 9', 'WEEK 2', 'MONTH 1']
GOLD = '#f2c94c'
SKY = '#7fd6ff'
COFFEE = '#5a3620'
CAF = '#f0b04a'          # caffeine molecules
ADO = '#8ec9ff'          # adenosine, the sleepy signal
POSE_ACHE = dict(larm=12, larm2=6, rarm=155, rarm2=-85)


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


def harrow(c, x0, x1, y, a=1.0, color=INK, w=10):
    if a <= 0:
        return
    c.drawLine(x0, y, x1 - w * 2, y, P(color, a, stroke=w))
    c.drawPath(skia.Path.Polygon([(x1 - w * 3.2, y - w * 2.2), (x1, y), (x1 - w * 3.2, y + w * 2.2)], True), P(color, a))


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


def zzz(c, x, y, t, a=1.0):
    for i in range(3):
        ph = (t * 0.5 + i / 3) % 1.0
        text(c, 'Z', x + ph * 60, y - ph * 140, 40 + 30 * ph, 'anton', '#cfe3ff', a * math.sin(math.pi * ph))


def room_bg(c, t, warm=0.0):
    vgrad(c, [mix('#0c2328', '#2a2018', warm), mix('#081719', '#1a140f', warm)], y1=H)
    c.drawRect(skia.Rect(0, 820, W, H), P('#06100f'))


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


# ---------------- props (plain, no logos or wording) ----------------
def mug(c, x, y, s=1.0, t=0.0, steam=1.0, a=1.0, color='#e9e4dc', liquid=COFFEE, tea_tag=False):
    """plain mug, (x, y) = bottom centre; liquid sets the drink colour."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawArc(skia.Rect(70, -150, 150, -60), -90, 180, False, P(color, a, stroke=18))
    p = skia.Path()
    p.moveTo(-90, -190)
    p.lineTo(90, -190)
    p.lineTo(80, -10)
    p.quadTo(78, 0, 60, 0)
    p.lineTo(-60, 0)
    p.quadTo(-78, 0, -80, -10)
    p.close()
    c.drawPath(p, P(shader=lin(-90, 0, 90, 0, [(color, a), (mix(color, '#000000', 0.25), a)])))
    c.drawOval(skia.Rect(-88, -200, 88, -178), P(liquid, a))
    if tea_tag:
        c.drawLine(40, -192, 112, -110, P('#e9f3f5', 0.8 * a, stroke=3))
        rrect(c, 96, -112, 136, -64, 6, P(ACC, a))
    if steam > 0:
        for i in range(3):
            q = skia.Path()
            bx = -40 + i * 40
            q.moveTo(bx, -210)
            for j in range(1, 6):
                q.lineTo(bx + 14 * math.sin(t * 2 + j + i), -210 - j * 26)
            c.drawPath(q, P('#ffffff', 0.25 * a * steam, stroke=8))
    c.restore()


def small_cup(c, x, y, s=1.0, t=0.0, steam=1.0, a=1.0):
    """small cup on a saucer, (x, y) = bottom centre."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawOval(skia.Rect(-120, -16, 120, 10), P('#cfd6d4', a))
    c.drawArc(skia.Rect(52, -104, 108, -40), -90, 180, False, P('#e9e4dc', a, stroke=13))
    p = skia.Path()
    p.moveTo(-70, -120)
    p.lineTo(70, -120)
    p.quadTo(66, -6, 0, -6)
    p.quadTo(-66, -6, -70, -120)
    p.close()
    c.drawPath(p, P(shader=lin(-70, 0, 70, 0, [('#f1ece4', a), ('#b9b3aa', a)])))
    c.drawOval(skia.Rect(-68, -128, 68, -112), P(COFFEE, a))
    if steam > 0:
        for i in range(2):
            q = skia.Path()
            bx = -20 + i * 40
            q.moveTo(bx, -138)
            for j in range(1, 5):
                q.lineTo(bx + 10 * math.sin(t * 2 + j + i), -138 - j * 22)
            c.drawPath(q, P('#ffffff', 0.25 * a * steam, stroke=7))
    c.restore()


def carafe(c, x, y, s=1.0, t=0.0, a=1.0, glow=0.0, fill_=0.55, steam=1.0):
    """plain drip coffee maker with a glass carafe, (x, y) = bottom centre. No logo, no wording."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, -260, 360, P(WARN, 0.22 * glow * a, blur=80))
    rrect(c, -150, -560, 150, -470, 26, P('#2b3236', a))          # top housing
    rrect(c, 70, -470, 150, 0, 18, P('#23292c', a))               # back column
    rrect(c, -150, -30, 150, 0, 12, P('#2b3236', a))              # base
    c.drawCircle(110, -60, 9, P(WARN, a * (0.6 + 0.4 * math.sin(t * 3))))
    # carafe
    jug = skia.Path()
    jug.moveTo(-120, -330)
    jug.lineTo(40, -330)
    jug.cubicTo(70, -250, 80, -120, 60, -60)
    jug.quadTo(50, -36, 20, -36)
    jug.lineTo(-100, -36)
    jug.quadTo(-130, -36, -140, -60)
    jug.cubicTo(-160, -120, -150, -250, -120, -330)
    jug.close()
    c.save()
    c.clipPath(jug, doAntiAlias=True)
    c.drawRect(skia.Rect(-170, -330, 90, -36), P('#dff4ff', 0.10 * a))
    top = lerp(-40, -300, fill_)
    c.drawRect(skia.Rect(-170, top, 90, -36), P(shader=lin(0, top, 0, -36, [(mix(COFFEE, '#000000', 0.1), a), ('#2a160a', a)])))
    c.restore()
    c.drawPath(jug, P('#ffffff', 0.55 * a, stroke=5))
    c.drawLine(-110, -300, -122, -100, P('#ffffff', 0.25 * a, stroke=8))
    rrect(c, -130, -350, 50, -320, 10, P('#1b2023', a))           # lid
    c.drawArc(skia.Rect(20, -300, 120, -150), -80, 160, False, P('#1b2023', a, stroke=18))
    if steam > 0:
        for i in range(3):
            q = skia.Path()
            bx = -90 + i * 40
            q.moveTo(bx, -360)
            for j in range(1, 6):
                q.lineTo(bx + 12 * math.sin(t * 2 + j + i * 1.3), -360 - j * 24)
            c.drawPath(q, P('#ffffff', 0.18 * a * steam, stroke=7))
    c.restore()


def bottle(c, x, y, s=1.0, a=1.0, look=0.0):
    """plain pill bottle with a blank label (lines only), (x, y) = bottom centre. look 0..1 brings a magnifier."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -70, -230, 70, 0, 18, P(shader=lin(-70, 0, 70, 0, [('#d6973a', 0.92 * a), ('#8a5a1c', 0.92 * a)])))
    rrect(c, -82, -282, 82, -224, 12, P('#f1f4f5', a))
    for j in range(5):
        c.drawLine(-74, -270 + j * 10, 74, -270 + j * 10, P('#c5cdd0', a, stroke=2))
    rrect(c, -70, -180, 70, -60, 6, P('#f4f6f6', a))
    for j in range(4):
        c.drawLine(-50, -158 + j * 26, lerp(10, 50, (j % 2)), -158 + j * 26, P('#9aa6aa', a, stroke=6))
    if look > 0:
        k = eout(look)
        mx, my = lerp(140, 10, k), lerp(-60, -132, k)
        c.drawCircle(mx, my, 62, P('#dff4ff', 0.18 * a * k))
        c.drawCircle(mx, my, 62, P(INK, a * k, stroke=10))
        c.drawLine(mx + 44, my + 44, mx + 100, my + 100, P(INK, a * k, stroke=16))
    c.restore()


def can(c, x, y, s=1.0, color='#4f7a8a', a=1.0, band='#e9f3f5'):
    """plain drink can, no logo or wording."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -56, -230, 56, 0, 14, P(shader=lin(-56, 0, 56, 0, [(mix(color, '#ffffff', 0.25), a), (color, a), (mix(color, '#000000', 0.45), a)], [0, 0.4, 1])))
    c.drawOval(skia.Rect(-52, -244, 52, -220), P('#c9d1d4', a))
    c.drawOval(skia.Rect(-38, -240, 38, -224), P('#9aa6aa', a))
    rrect(c, -56, -150, 56, -112, 2, P(band, 0.85 * a))
    c.drawLine(-40, -200, -40, -30, P('#ffffff', 0.25 * a, stroke=8))
    c.restore()


def med_box(c, x, y, s=1.0, a=1.0):
    """plain medicine box with a capsule icon (no wording, no cross)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(skia.Path.Polygon([(-110, -170), (90, -170), (130, -200), (-70, -200)], True), P('#cfd8dc', a))
    c.drawPath(skia.Path.Polygon([(90, -170), (130, -200), (130, -30), (90, 0)], True), P('#9fb0b6', a))
    rrect(c, -110, -170, 90, 0, 6, P('#eef3f4', a))
    rrect(c, -110, -150, 90, -120, 2, P(SKY, a))
    c.save()
    c.translate(-10, -66)
    c.rotate(-30)
    rrect(c, -50, -20, 0, 20, 20, P(WARN, a))
    rrect(c, -20, -20, 50, 20, 20, P('#ffffff', a))
    rrect(c, -50, -20, 50, 20, 20, P('#9aa6aa', a, stroke=3))
    c.restore()
    c.restore()


def glass_water(c, x, y, s=1.0, a=1.0):
    glass(c, x, y, s, 0.7, a, liquid='#7fd6ff')


def laptop(c, x, y, s=1.0, a=1.0, screen=None):
    """laptop, (x, y) = front edge centre of the base."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawPath(skia.Path.Polygon([(-300, 0), (300, 0), (250, -40), (-250, -40)], True), P('#9aa6aa', a))
    rrect(c, -250, -380, 250, -40, 16, P('#141a20', a))
    rrect(c, -232, -364, 232, -56, 8, P('#e9f3f5', a))
    if screen:
        c.save()
        c.clipRect(skia.Rect(-232, -364, 232, -56))
        screen(c, -232, -364, 232, -56)
        c.restore()
    c.restore()


def desk(c, x, y, w=760, a=1.0):
    """simple desk, top surface at y."""
    rrect(c, x - w / 2, y, x + w / 2, y + 34, 10, P('#3a4a50', a))
    c.drawRect(skia.Rect(x - w / 2 + 40, y + 34, x - w / 2 + 64, 840), P('#2c3a3f', a))
    c.drawRect(skia.Rect(x + w / 2 - 64, y + 34, x + w / 2 - 40, 840), P('#2c3a3f', a))


def chair_person(c, x, floor, h=330, t=0.0, pose=None, rot=0.0, a=1.0, flip=False):
    rrect(c, x - 70, floor - 150, x + 70, floor - 128, 8, P('#2c4048', a))
    c.drawLine(x - 50, floor - 128, x - 50, floor, P('#2c4048', a, stroke=10))
    c.drawLine(x + 50, floor - 128, x + 50, floor, P('#2c4048', a, stroke=10))
    rrect(c, x + (62 if flip else -90), floor - 330, x + (90 if flip else -62), floor - 128, 10, P('#2c4048', a))
    person(c, x, floor - 10, h, pose=dict(POSE_SIT, **(pose or {})), rot=rot, alpha=a, flip=flip)


def clock_at(c, x, y, r, hh, mm=0, a=1.0, color=INK):
    c.drawCircle(x, y, r, P('#0b1c1f', 0.9 * a))
    c.drawCircle(x, y, r, P(color, a, stroke=r * 0.07))
    for i in range(12):
        ang = i * math.pi / 6
        c.drawLine(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8, x + math.sin(ang) * r * 0.9,
                   y - math.cos(ang) * r * 0.9, P(color, a, stroke=r * 0.04))
    m = mm / 60 * 2 * math.pi
    h_ = (hh % 12 + mm / 60) / 12 * 2 * math.pi
    c.drawLine(x, y, x + math.sin(m) * r * 0.75, y - math.cos(m) * r * 0.75, P(ACC, a, stroke=r * 0.05))
    c.drawLine(x, y, x + math.sin(h_) * r * 0.5, y - math.cos(h_) * r * 0.5, P(color, a, stroke=r * 0.07))
    c.drawCircle(x, y, r * 0.06, P(color, a))


def eyelids(c, k):
    """the screen edges close like heavy eyelids, k 0..1."""
    if k <= 0:
        return
    hgt = k * H * 0.5
    c.drawRect(skia.Rect(0, 0, W, hgt), P('#020607', 0.96))
    c.drawRect(skia.Rect(0, hgt, W, hgt + 90), P(shader=lin(0, hgt, 0, hgt + 90, [('#020607', 0.96), ('#020607', 0.0)])))
    c.drawRect(skia.Rect(0, H - hgt, W, H), P('#020607', 0.96))
    c.drawRect(skia.Rect(0, H - hgt - 90, W, H - hgt), P(shader=lin(0, H - hgt - 90, 0, H - hgt, [('#020607', 0.0), ('#020607', 0.96)])))


# ---------------- head, brain, vessels ----------------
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


def head(c, x, y, s=1.0, t=0.0, a=1.0, ache=0.0, brain_glow=0.3, vessels=0.0, flow=0.0, warm=0.0):
    """hologram head in profile with the brain inside. ache 0..1 adds soft coral pulses at the forehead (no injury
    shown); vessels 0..1 draws stylised brain blood vessels, flow 0..1 how wide and fast they run."""
    c.save()
    c.translate(x, y)
    pth = head_path(s)
    c.drawPath(pth, P(mix(ACC, WARN, warm), 0.12 * a, blur=16 * s))
    c.drawPath(pth, P(shader=lin(0, -220 * s, 0, 230 * s, [(mix('#9fe8e0', '#e8c9a0', warm), 0.16 * a), ('#4fb3ab', 0.06 * a)])))
    c.drawPath(pth, P(mix('#b6fff4', '#ffd9c2', warm), 0.7 * a, stroke=max(2.5, 3 * s)))
    c.restore()
    brain(c, x - 5 * s, y - 50 * s, 250 * s, t, glow=brain_glow, a=a)
    if vessels > 0:
        wv = lerp(4, 11, flow) * s
        paths = [((-40, 200), (-40, 60), (-90, -40), (-60, -130)), ((-10, 200), (10, 40), (60, -40), (110, -90)),
                 ((-25, 200), (-20, 80), (-10, -10), (10, -140))]
        for (p0, p1, p2, p3) in paths:
            q = skia.Path()
            q.moveTo(x + p0[0] * s, y + p0[1] * s)
            q.cubicTo(x + p1[0] * s, y + p1[1] * s, x + p2[0] * s, y + p2[1] * s, x + p3[0] * s, y + p3[1] * s)
            c.drawPath(q, P(HEART, 0.25 * a * vessels, stroke=wv * 2.2, blur=6))
            c.drawPath(q, P(HEART, 0.85 * a * vessels, stroke=wv))
            for kk in range(4):
                f = (t * lerp(0.25, 0.7, flow) + kk / 4) % 1.0
                bx = (1 - f) ** 3 * p0[0] + 3 * (1 - f) ** 2 * f * p1[0] + 3 * (1 - f) * f ** 2 * p2[0] + f ** 3 * p3[0]
                by = (1 - f) ** 3 * p0[1] + 3 * (1 - f) ** 2 * f * p1[1] + 3 * (1 - f) * f ** 2 * p2[1] + f ** 3 * p3[1]
                c.drawCircle(x + bx * s, y + by * s, wv * 0.45, P('#ffd1d6', a * vessels))
    if ache > 0:
        cx_, cy_ = x + 95 * s, y - 120 * s
        for i in range(3):
            ph = (t * 1.1 + i / 3) % 1.0
            c.drawCircle(cx_, cy_, (30 + ph * 120) * s, P(WARN, ache * a * 0.8 * (1 - ph), stroke=6 * s))
        c.drawCircle(cx_, cy_, 46 * s, P(WARN, 0.35 * ache * a * (0.6 + 0.4 * math.sin(t * 6.5)), blur=24 * s))


def tube(c, x0, x1, y, w, t, speed=120, a=1.0, seed=1):
    """abstract vessel: a soft coral tube with light dots flowing right (no cells, nothing graphic)."""
    dark = mix(HEART, '#2a0f18', 0.55)
    rrect(c, x0, y - w / 2, x1, y + w / 2, w / 2, P(shader=lin(0, y - w / 2, 0, y + w / 2, [(dark, a), (mix(HEART, '#ffffff', 0.1), a), (dark, a)])))
    rrect(c, x0, y - w / 2, x1, y + w / 2, w / 2, P('#ffd1d6', 0.35 * a, stroke=3))
    rnd = random.Random(seed)
    n = int((x1 - x0) / 70)
    c.save()
    c.clipRect(skia.Rect(x0 + w / 2, y - w / 2, x1 - w / 2, y + w / 2))
    for i in range(n):
        x = x0 + (rnd.random() * (x1 - x0) + t * speed) % (x1 - x0)
        yy = y + (rnd.random() - 0.5) * w * 0.5
        c.drawCircle(x, yy, max(4, w * 0.1), P('#ffe3e6', 0.85 * a))
    c.restore()


def vessel_pair(c, x0, x1, y_a, y_b, t, k=1.0, a=1.0):
    """two vessels side by side: narrower (with caffeine) vs wider (without)."""
    tube(c, x0, x1, y_a, 60, t, 90, a, seed=3)
    tube(c, x0, x1, y_b, lerp(60, 130, k), t, lerp(90, 150, k), a, seed=5)


def receptors(c, x0, x1, y, t, n=5, dock=0.0, block=0.0, extra=0, float_n=6, a=1.0, seed=4):
    """schematic brain-cell surface: n docking sites. Blue adenosine dots dock (dock 0..1 = share docked); gold caffeine
    shapes sit in the sites first (block 0..1, also their opacity). extra adds more floating adenosine."""
    rrect(c, x0, y, x1, y + 80, 20, P(shader=lin(0, y, 0, y + 80, [('#2f6f73', a), ('#173a3d', a)])))
    step = (x1 - x0) / n
    sites = [x0 + step * (i + 0.5) for i in range(n)]
    for i, sx in enumerate(sites):
        c.drawArc(skia.Rect(sx - 40, y - 40, sx + 40, y + 40), 0, 180, False, P('#9fe8e0', 0.9 * a, stroke=8))
    rnd = random.Random(seed)
    n_dock = dock * n
    for i, sx in enumerate(sites):
        cb = clamp(block * n - i) if block > 0 else 0.0
        if cb > 0.02:
            r = 32
            hx = skia.Path.Polygon([(sx + r * math.cos(math.radians(60 * j + 30)), y - 4 + r * math.sin(math.radians(60 * j + 30)))
                                    for j in range(6)], True)
            c.drawPath(hx, P(CAF, a * cb, blur=None))
            c.drawPath(hx, P('#ffffff', 0.5 * a * cb, stroke=3))
            continue
        kd = clamp(n_dock - i)
        if kd > 0:
            fy = lerp(y - 230 - 40 * rnd.random(), y - 2, eio(kd))
            fx = lerp(sx + rnd.uniform(-120, 120), sx, eio(kd))
            c.drawCircle(fx, fy, 28, P(ADO, a))
            if kd > 0.95:
                c.drawArc(skia.Rect(sx - 46, y - 46, sx + 46, y + 46), 0, 180, False, P(ADO, 0.9 * a, stroke=10))
    total = float_n + extra
    for i in range(int(total)):
        k = clamp(total - i)
        bx = x0 + 40 + (i * 137.5) % (x1 - x0 - 80)
        by = y - 120 - (i * 61.7) % 260
        bx += 18 * math.sin(t * 1.3 + i)
        by += 14 * math.cos(t * 1.1 + i * 2)
        c.drawCircle(bx, by, 24, P(ADO, 0.85 * a * k))


# ---------------- charts ----------------
def decay_chart(c, x0, y0, x1, y1, k, a=1.0, mark=0.0):
    """caffeine left in the body after the last cup: halves about every 6 hours (Cleveland Clinic), 0..12 h."""
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.35 * a, stroke=3))
    c.drawLine(x0, y0, x0, y1, P('#ffffff', 0.35 * a, stroke=3))
    f = lambda h: 0.5 ** (h / 6.0)  # noqa: E731
    p = skia.Path()
    hk = 12 * clamp(k)
    p.moveTo(x0, y0 + (1 - f(0)) * (y1 - y0))
    h = 0.0
    while h <= hk:
        p.lineTo(x0 + h / 12 * (x1 - x0), y0 + (1 - f(h)) * (y1 - y0))
        h += 0.05
    fillp = skia.Path(p)
    fillp.lineTo(x0 + hk / 12 * (x1 - x0), y1)
    fillp.lineTo(x0, y1)
    fillp.close()
    c.drawPath(fillp, P(CAF, 0.18 * a))
    c.drawPath(p, P(CAF, a, stroke=7))
    text(c, 'LAST CUP', x0, y1 + 50, 30, 'black', DIM, a)
    if mark > 0:
        xm = (x0 + x1) / 2
        ym = y0 + 0.5 * (y1 - y0)
        for yy in range(int(ym), int(y1), 22):
            c.drawLine(xm, yy, xm, yy + 11, P(INK, 0.6 * a * mark, stroke=3))
        for xx in range(int(x0), int(xm), 22):
            c.drawLine(xx, ym, xx + 11, ym, P(INK, 0.6 * a * mark, stroke=3))
        c.drawCircle(xm, ym, 16, P(GOLD, a * mark))
        text(c, '6 HOURS LATER', xm, y1 + 50, 30, 'black', INK, a * mark)
        text(c, 'HALF', xm + 40, ym - 30, 70, 'anton', GOLD, a * mark, align='left')


def wd_f(d):
    """typical withdrawal intensity (schematic): starts within a day, peaks on day 2, mostly gone by day 9."""
    p = 1.5
    if d <= 0:
        return 0.0
    return (d / p) ** 2 * math.exp(2 * (1 - d / p))


def withdrawal_chart(c, x0, y0, x1, y1, k=1.0, a=1.0, cur=None, peak=0.0, ease=0.0):
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.35 * a, stroke=3))
    for i in range(9):
        xc = x0 + (i + 0.5) / 9 * (x1 - x0)
        text(c, 'DAY %d' % (i + 1) if i in (0, 1, 2, 8) else '%d' % (i + 1), xc, y1 + 46, 28, 'black',
             INK if i == 1 and peak > 0 else DIM, a)
        c.drawLine(x0 + (i + 1) / 9 * (x1 - x0), y1, x0 + (i + 1) / 9 * (x1 - x0), y1 + 12, P('#ffffff', 0.3 * a, stroke=2))
    p = skia.Path()
    dk = 9 * clamp(k)
    d = 0.0
    p.moveTo(x0, y1)
    while d <= dk:
        p.lineTo(x0 + d / 9 * (x1 - x0), y1 - wd_f(d) * (y1 - y0))
        d += 0.03
    c.drawPath(p, P(WARN, 0.25 * a, stroke=14, blur=6))
    c.drawPath(p, P(WARN, a, stroke=6))
    if ease > 0:
        q = skia.Path()
        d = 1.5
        q.moveTo(x0 + d / 9 * (x1 - x0), y1 - wd_f(d) * (y1 - y0))
        de = lerp(1.5, 9.0, clamp(ease))
        while d <= de:
            q.lineTo(x0 + d / 9 * (x1 - x0), y1 - wd_f(d) * (y1 - y0))
            d += 0.03
        c.drawPath(q, P(ACC, a, stroke=8))
    if peak > 0:
        xp = x0 + 1.5 / 9 * (x1 - x0)
        c.drawCircle(xp, y0, 20 + 4 * math.sin(peak * 20), P(WARN, a * peak, stroke=5))
        text(c, 'PEAK', xp + 50, y0 + 14, 60, 'anton', WARN, a * peak, align='left')
    text(c, 'TYPICAL PATTERN', x1, y0 - 30, 28, 'black', DIM, a, align='right')


def alert_days(c, x0, y0, x1, y1, k=1.0, a=1.0, flat=0.0, t=0.0):
    """schematic: each morning the regular drinker starts below normal (overnight withdrawal) and the cup brings them
    back up to normal, not above. flat 0..1 morphs into the no-caffeine line that simply stays at normal."""
    yn = lerp(y0, y1, 0.3)
    for xx in range(int(x0), int(x1), 30):
        c.drawLine(xx, yn, xx + 16, yn, P(INK, 0.55 * a, stroke=3))
    text(c, 'NORMAL', x1, yn - 20, 30, 'black', INK, a, align='right')
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.3 * a, stroke=3))
    days = 3
    seg = (x1 - x0) / days

    def f(u):
        di, fr = divmod(u * days, 1.0)
        if fr < 0.12:
            v = lerp(0.62, 0.0, fr / 0.12)
        else:
            v = lerp(0.0, 0.62, ss(0.45, 1.0, fr))
        return v * (1 - flat)
    p = skia.Path()
    u = 0.0
    p.moveTo(x0, yn + f(0) * (y1 - yn) * 0.8)
    while u <= clamp(k):
        p.lineTo(lerp(x0, x1, u), yn + f(u) * (y1 - yn) * 0.8)
        u += 0.003
    colr = mix(WARN, ACC, flat)
    c.drawPath(p, P(colr, 0.25 * a, stroke=14, blur=6))
    c.drawPath(p, P(colr, a, stroke=6))
    if flat < 0.5:
        fa = a * (1 - flat * 2)
        for d in range(days):
            if k * days >= d:
                mug(c, x0 + d * seg + 40, yn - 40, 0.3, t, 0.6, fa)
            if k * days >= d + 0.95:
                text(c, 'WITHDRAWAL', x0 + (d + 1) * seg - 70, yn + 0.62 * (y1 - yn) * 0.8 + 46, 26, 'black', WARN, fa)
    text(c, 'NOT TO SCALE', x0, y1 + 46, 26, 'black', DIM, a, align='left')


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # morning coffee may not make you more alert / only brought regulars back to normal
        bg(c, t, glow=(560, 520), k=0.35)
        c.save()
        cam(c, 960, 520, lerp(1.06, 1.0, eout(clamp(st / 3))))
        mug(c, 560, 780, 1.6, t, 1.0)
        c.restore()
        k = ap(t, 0.5)
        label(c, 'ALERTNESS', 1100, 330, 52, INK, k, align='left')
        x, y, w = 1100, 380, 640
        yn = x + w * 0.62
        lvl = 0.62
        if t > C.L(1):
            lvl = lerp(0.35, 0.62, ss(C.L(1) + 0.6, C.L(1) + 2.2, t))
        meter(c, x, y, w, lvl, '', '', ACC if t > C.L(1) + 2.2 else GOLD, k, h=70)
        for yy in range(int(y - 30), int(y + 100), 18):
            c.drawLine(yn, yy, yn, yy + 9, P(INK, 0.8 * k, stroke=4))
        label(c, 'NORMAL', yn, y + 150, 34, INK, k)
        if t < C.L(1):
            title(c, 'MORE ALERT?', 1420, 650, 110, GOLD, ap(t, 1.0))
        else:
            s1 = t - C.L(1)
            if not THUMB:
                stamp(c, 'BACK TO NORMAL', 1420, 680, s1 - 2.2, 76, ACC, -5)
            label(c, 'REGULAR DRINKERS (ONE STUDY)', 1420, 780, 34, DIM, ap(s1, 0.4))
        vignette(c, 0.5)

    def B(c, t, st):     # what happens when you quit / which day is hardest
        bg(c, t)
        cur = lerp(0, 7, eio(clamp(st / 2.6)))
        timeline(c, 200, 1720, 420, TAGS, cur, ap(st, 0), size=26)
        title(c, 'WHICH DAY IS HARDEST?', 960, 720, 110, INK, ap(st, 1.4))
        q = ap(st, 2.0)
        for i in range(8):
            x = 200 + i * (1520 / 7)
            c.drawCircle(x, 420, 30 + 3 * math.sin(t * 4 + i), P(WARN, 0.45 * q, stroke=4))
        vignette(c, 0.5)

    def Cc(c, t, st):    # within a day, your head starts to protest / by day 9, the truth
        bg(c, t, k=0.4 * (1 - ap(t, C.L(4))))
        if t < C.L(4):
            head(c, 820, 500, 1.15, t, ache=ap(st, 0.4), warm=0.4)
            tag(c, 'WITHIN A DAY', 1420, 330, 54, ap(st, 0.6), WARN)
        else:
            s4 = t - C.L(4)
            day_card(c, 'DAY 9', 640, 470, 0.95, back(clamp(s4 / 0.45)))
            mug(c, 1300, 700, 1.25, t, 0.8, ap(s4, 0.3))
            title(c, '?', 1480, 420, 220, GOLD, ap(s4, 0.7))
            label(c, 'WHAT WAS YOUR COFFEE REALLY DOING?', 960, 860, 40, INK, ap(s4, 1.0))
        vignette(c, 0.5)

    def D(c, t, st):     # title
        bg(c, t, glow=(960, 420))
        mug(c, 960, 640, 1.3, t, 1 - ss(0.3, 1.2, st), 0.35 * ap(st, 0, 0.6))
        k = ap(st, 0.1, 0.5)
        rrect(c, 340, 280, 1580, 650, 30, P('#04100f', 0.65 * k))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 375, 74, INK, k)
        sc_ = lerp(1.25, 1.0, eout(clamp((st - 0.35) / 0.35)))
        c.save()
        c.translate(960, 590)
        c.scale(sc_, sc_)
        title(c, 'CAFFEINE', 0, 0, 180, ACC, ap(st, 0.35, 0.3))
        c.restore()
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: HOUR 6 =======================
def scene_c1(C):
    def A(c, t, st):     # 6 hours after your last coffee, half remains / still working at dinner
        bg(c, t, k=0.25)
        k = clamp((st - 1.2) / 3.0)
        decay_chart(c, 200, 330, 1100, 760, k, ap(st, 0.8), mark=ap(st, 3.4))
        mug(c, 200, 300, 0.42, t, 0.6, ap(st, 0.9))
        label(c, 'CAFFEINE IN YOUR BODY', 260, 230, 36, DIM, ap(st, 0.9), align='left')
        if t > C.L(1) - 0.1:
            s1 = t - C.L(1)
            clock_at(c, 1480, 520, 120, 6, 30, ap(s1, 0))
            title(c, 'STILL WORKING', 1480, 760, 74, GOLD, ap(s1, 0.4))
            label(c, 'AT DINNER', 1480, 830, 44, INK, ap(s1, 0.8))
        vignette(c, 0.5)

    def B(c, t, st):     # all day your brain builds a sleepy signal: adenosine
        bg(c, t)
        u = clamp(st / 4.5)
        brain(c, 700, 480, 620, t, glow=0.2)
        rnd = random.Random(7)
        n = int(4 + 34 * u)
        for i in range(n):
            ang = rnd.uniform(0, 6.28)
            rr = rnd.uniform(0.05, 0.38)
            x = 700 + math.cos(ang) * rr * 620 * 0.9 + 6 * math.sin(t * 1.5 + i)
            y = 450 + math.sin(ang) * rr * 620 * 0.32
            c.drawCircle(x, y, 13, P(ADO, 0.9))
        tag(c, 'ADENOSINE', 1460, 380, 56, ap(st, 0.5), ADO)
        label(c, 'THE SLEEPY SIGNAL', 1460, 470, 40, INK, ap(st, 0.9))
        meter(c, 1220, 600, 480, lerp(0.1, 0.85, u), 'BUILDS UP ALL DAY', '', ADO, ap(st, 1.2), h=50)
        vignette(c, 0.5)

    def Cc(c, t, st):    # caffeine blocks it / your brain adapts, makes more
        bg(c, t)
        if t < C.L(4):
            block = clamp((st - 0.4) / 1.2)
            receptors(c, 330, 1590, 640, t, n=5, dock=0.0, block=block, float_n=7)
            tag(c, 'CAFFEINE BLOCKS IT', 960, 220, 54, ap(st, 0.3), CAF)
            label(c, 'SO YOU DON\'T FEEL TIRED', 960, 830, 44, INK, ap(st, 1.4))
        else:
            s4 = t - C.L(4)
            receptors(c, 330, 1590, 640, t, n=5, block=1.0, float_n=7, extra=int(16 * clamp(s4 / 2.2)))
            tag(c, 'YOUR BRAIN ADAPTS', 960, 220, 54, ap(s4, 0.0), ADO)
            label(c, 'REGULAR USERS MAKE MORE ADENOSINE', 960, 830, 44, INK, ap(s4, 0.8))
        legend(c, ap(st, 0.6))
        vignette(c, 0.5)

    def D(c, t, st):     # you need more caffeine for the same kick
        bg(c, t)
        for i in range(3):
            k = back(clamp((st - 0.2 - i * 0.5) / 0.4))
            mug(c, 460 + i * 260, 640, 0.9 * k + 0.001, t + i, 0.7, clamp(k))
        harrow(c, 1220, 1420, 520, ap(st, 1.4), INK)
        k2 = ap(st, 1.6)
        rrect(c, 1450, 380, 1760, 660, 26, P('#04100f', 0.85 * k2))
        rrect(c, 1450, 380, 1760, 660, 26, P(GOLD, k2, stroke=4))
        title(c, 'SAME', 1605, 510, 90, GOLD, k2)
        title(c, 'KICK', 1605, 610, 90, INK, k2)
        label(c, 'MORE CAFFEINE', 720, 790, 46, INK, ap(st, 1.0))
        vignette(c, 0.5)

    def E(c, t, st):     # caffeine fading, extra adenosine isn't
        bg(c, t, k=0.2)
        fade = 1 - clamp((st - 0.4) / 2.0)
        dock = clamp((st - 1.4) / 2.0)
        receptors(c, 330, 1590, 640, t, n=5, dock=dock if fade < 0.95 else 0.0, block=fade, float_n=10)
        tag(c, 'CAFFEINE FADING', 620, 220, 50, ap(st, 0.2), CAF)
        tag(c, 'ADENOSINE STAYS', 1320, 220, 50, ap(st, 1.2), ADO)
        legend(c, 1.0)
        vignette(c, 0.5)

    def F(c, t, st):     # you walk past the coffee maker. Twice.
        room_bg(c, t, 0.15)
        rrect(c, 760, 560, 1160, 600, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(790, 600, 1130, 820), P('#13232a'))
        carafe(c, 960, 560, 0.62, t, 1.0, glow=0.3)
        u = st / 3.4
        if u < 0.5:
            x = lerp(260, 1680, u * 2)
            person(c, x, 830, 340, pose=pose_walk(t))
        else:
            x = lerp(1680, 260, clamp((u - 0.5) * 2))
            person(c, x, 830, 340, pose=pose_walk(t), flip=True)
        if not THUMB:
            stamp(c, 'TWICE', 1500, 300, st - 1.9, 90, GOLD, -6)
        vignette(c, 0.5)

    def G(c, t, st):     # tomorrow morning your head notices
        vgrad(c, ['#2a2a3f', '#5a4a52', '#c98a5a'], [0, 0.6, 1], y1=860)
        sun(c, 1500, lerp(900, 720, eout(clamp(st / 3))), 90, t, 1.0)
        c.drawRect(skia.Rect(0, 820, W, H), P('#0a1216'))
        head(c, 760, 470, 1.0, t, ache=ap(st, 1.6) * 0.8, warm=0.6)
        title(c, 'TOMORROW MORNING', 1300, 250, 90, INK, ap(st, 0.3))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G)]
    return lambda c, t: run_shots(c, t, shots)


def legend(c, a):
    if a <= 0 or THUMB:
        return
    y = 470
    x = 1640
    rrect(c, x - 30, y - 70, x + 230, y + 60, 20, P('#04100f', 0.8 * a))
    c.drawCircle(x + 10, y - 30, 16, P(ADO, a))
    text(c, 'ADENOSINE', x + 40, y - 20, 26, 'black', INK, a, align='left')
    r = 17
    hx = skia.Path.Polygon([(x + 10 + r * math.cos(math.radians(60 * j + 30)), y + 26 + r * math.sin(math.radians(60 * j + 30)))
                            for j in range(6)], True)
    c.drawPath(hx, P(CAF, a))
    text(c, 'CAFFEINE', x + 40, y + 36, 26, 'black', INK, a, align='left')


# ======================= C2: HOUR 12 =======================
def scene_c2(C):
    def A(c, t, st):     # 12 to 24 hours without caffeine, a headache can start
        bg(c, t, k=0.5)
        c.save()
        cam(c, 900, 480, lerp(1.0, 1.08, eio(clamp(st / 5))))
        head(c, 900, 500, 1.25, t, ache=ap(st, 1.0), warm=0.5)
        c.restore()
        clock(c, 1520, 400, 110, t * 3, 1.0, ap(st, 1.4))
        title(c, '12 TO 24 HOURS', 1520, 640, 76, INK, ap(st, 1.7))
        vignette(c, 0.5)

    def B(c, t, st):     # the most common sign
        bg(c, t, k=0.3)
        rows = [('HEADACHE', WARN), ('TIREDNESS', SMOKE), ('FOGGY HEAD', SMOKE), ('LOW MOOD', SMOKE)]
        for i, (lab, colr) in enumerate(rows):
            k = ap(st, 0.1 + i * 0.25)
            y = 260 + i * 150
            big = i == 0
            rrect(c, 520, y - 60, 1400, y + 60, 24, P('#04100f', 0.85 * k))
            rrect(c, 520, y - 60, 1400, y + 60, 24, P(colr, k, stroke=5 if big else 3))
            text(c, lab, 620, y + 24, 70 if big else 56, 'anton', INK if big else DIM, k, align='left')
            if big:
                tag(c, 'MOST COMMON', 1200, y + 18, 34, ap(st, 0.8), WARN)
        vignette(c, 0.5)

    def Cc(c, t, st):    # about half / not weak, normal
        bg(c, t, k=0.2)
        people(c, 960, 480, 10, 2, 10, k=clamp((st - 0.5) / 1.6), color=WARN, s=5.0)
        title(c, 'ABOUT HALF', 960, 240, 110, INK, ap(st, 0.3))
        label(c, 'GOT A WITHDRAWAL HEADACHE, IN STUDIES', 960, 735, 40, DIM, ap(st, 0.9))
        if t > C.L(3) - 0.1:
            s3 = t - C.L(3)
            tag(c, 'NOT WEAK', 680, 830, 56, ap(s3, 0.1), SMOKE)
            cross(c, 680, 805, 70, clamp((s3 - 0.6) / 0.6), WARN, width=10)
            tag(c, 'NORMAL ✓', 1240, 830, 56, ap(s3, 1.4), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # scientists measured: more blood flows through your brain
        bg(c, t)
        fl = ss(0.8, 3.0, st)
        head(c, 760, 500, 1.2, t, vessels=1.0, flow=fl, brain_glow=0.1)
        k = ap(st, 1.0)
        label(c, 'BLOOD FLOW IN THE BRAIN', 1440, 380, 40, INK, k)
        meter(c, 1200, 430, 480, lerp(0.45, 0.8, fl), '', '', HEART, k, h=56)
        arrow(c, 1740, 400, 110 * ap(st, 1.6) + 1, ap(st, 1.6), HEART, 56, up=True)
        label(c, 'WITHOUT CAFFEINE', 1440, 580, 40, DIM, ap(st, 1.3))
        vignette(c, 0.5)

    def E(c, t, st):     # caffeine had been narrowing the vessels / may be part of the ache
        bg(c, t)
        vessel_pair(c, 360, 1560, 340, 640, t, k=ap(st, 0.5, 1.2))
        label(c, 'WITH CAFFEINE: NARROWER', 360, 270, 38, INK, ap(st, 0.1), align='left')
        label(c, 'WITHOUT IT: WIDER', 360, 540, 38, INK, ap(st, 0.6), align='left')
        if t > C.L(6) - 0.1:
            tag(c, 'MAY BE PART OF THE ACHE', 960, 850, 50, ap(t, C.L(6)), WARN)
        vignette(c, 0.5)

    def F(c, t, st):     # morning: no coffee smell, a dull slow start
        room_bg(c, t, 0.3)
        rrect(c, 1240, 180, 1640, 520, 12, P('#1d3a44'))
        c.drawRect(skia.Rect(1260, 200, 1620, 500), P(shader=lin(0, 200, 0, 500, ['#3a3f5a', '#c98a5a'])))
        c.drawLine(1440, 200, 1440, 500, P('#1d3a44', stroke=12))
        desk(c, 820, 640, 700)
        mug(c, 980, 640, 0.55, t, 0.0)
        chair_person(c, 600, 830, 330, t, pose=dict(rarm=-60, rarm2=-80), rot=8)
        tag(c, 'NO COFFEE SMELL', 1440, 640, 46, ap(st, 0.6), SMOKE)
        tag(c, 'A SLOW START', 1440, 760, 46, ap(st, 1.6), SMOKE)
        vignette(c, 0.55)

    def G(c, t, st):     # the worst usually comes on day 2
        bg(c, t, k=0.4)
        day_card(c, 'DAY 2', 960, 450, 0.95, back(clamp((st - 0.1) / 0.45)))
        c.drawCircle(960, 450, 250 + 8 * math.sin(t * 5), P(WARN, 0.8 * ap(st, 0.6), stroke=8))
        title(c, 'THE WORST IS NEXT', 960, 820, 80, WARN, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(7), F), (C.cut(8), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 2 =======================
def scene_c3(C):
    def A(c, t, st):     # day 2 is usually the hardest, withdrawal peaks
        bg(c, t, k=0.35)
        withdrawal_chart(c, 260, 340, 1560, 780, k=clamp((st - 1.2) / 2.2), cur=None, peak=ap(st, 3.0))
        label(c, 'HOW WITHDRAWAL FEELS', 260, 290, 40, INK, ap(st, 1.2), align='left')
        vignette(c, 0.5)

    def B(c, t, st):     # tired, foggy, short-tempered
        room_bg(c, t, 0.25)
        desk(c, 860, 640, 700)
        laptop(c, 980, 640, 0.6)
        chair_person(c, 620, 830, 330, t, pose=dict(rarm=-40, rarm2=-60), rot=6)
        for i, (lab, x, y) in enumerate((('TIRED.', 1460, 380), ('FOGGY.', 1500, 510), ('SHORT-TEMPERED.', 1380, 640))):
            title(c, lab, x, y, 90, WARN if i == 2 else INK, ap(t, C.L(1) + i * 0.75))
        vignette(c, 0.55)

    def Cc(c, t, st):    # you read the same email 3 times
        bg(c, t)
        s2 = t - C.L(2)
        rnd = random.Random(3)

        def scr(cc, x0, y0, x1, y1):
            for j in range(8):
                ww = rnd.uniform(0.5, 0.95)
                rrect(cc, x0 + 30, y0 + 40 + j * 34, x0 + 30 + (x1 - x0 - 60) * ww, y0 + 56 + j * 34, 6, P('#8fa3ad'))
            ph = (max(0.0, s2) / 0.8) % 1.0
            yy = y0 + 40 + ph * 8 * 34
            cc.drawRect(skia.Rect(x0 + 20, yy - 6, x1 - 20, yy + 22), P(GOLD, 0.35))
        laptop(c, 760, 760, 1.35, 1.0, scr)
        n = min(3, 1 + int(max(0.0, s2) / 0.8))
        title(c, 'x%d' % n, 1560, 520, 200, GOLD, ap(st, 0.2))
        label(c, 'SAME EMAIL', 1560, 620, 44, INK, ap(st, 0.4))
        vignette(c, 0.5)

    def D(c, t, st):     # a little flu-like: achy, queasy
        bg(c, t, k=0.3)
        sway = 3 * math.sin(t * 1.3)
        person(c, 760, 830, 420, pose=POSE_HEAD_DOWN, rot=sway)
        for i in range(3):
            ph = (t * 0.6 + i / 3) % 1.0
            q = skia.Path()
            y = 330 + i * 40
            q.moveTo(560, y)
            for j in range(1, 9):
                q.lineTo(560 + j * 50, y + 14 * math.sin(j * 1.4 + t * 3 + i))
            c.drawPath(q, P(WARN, 0.4 * math.sin(math.pi * ph), stroke=5))
        title(c, 'FLU-LIKE', 1380, 330, 110, WARN, ap(st, 0.3))
        tag(c, 'ACHY', 1260, 520, 54, ap(st, 0.9), SMOKE)
        tag(c, 'QUEASY', 1520, 520, 54, ap(st, 1.4), SMOKE)
        label(c, 'SOME PEOPLE', 1380, 640, 40, DIM, ap(st, 0.6))
        vignette(c, 0.5)

    def E(c, t, st):     # about 13% bad enough to disrupt their day / most: manageable
        bg(c, t)
        lit13 = clamp((st - 0.6) / 1.4)
        people(c, 760, 480, 20, 5, 13, k=lit13, color=WARN, s=3.0, gapx=66, gapy=104)
        if t > C.L(5) - 0.1:
            s5 = t - C.L(5)
            gx = 760 - 19 * 66 / 2
            gy = 480 - 4 * 104 / 2
            for i in range(13, 100):
                kk = clamp((s5 - 0.2) * 3 - (i - 13) * 0.02)
                if kk > 0:
                    person_icon(c, gx + (i % 20) * 66, gy + (i // 20) * 104, 3.0, ACC, kk)
            tag(c, 'MOST PEOPLE: ROUGH, BUT MANAGEABLE', 760, 830, 44, ap(s5, 0.8), ACC)
        title(c, 'ABOUT 13%', 1650, 400, 96, WARN, ap(st, 1.0))
        label(c, 'BAD ENOUGH TO', 1660, 480, 34, INK, ap(st, 1.3))
        label(c, 'DISRUPT THEIR DAY', 1660, 524, 34, INK, ap(st, 1.3))
        vignette(c, 0.5)

    def F(c, t, st):     # it doesn't take a lot / even 1 small cup a day
        bg(c, t)
        if t < C.L(7):
            carafe(c, 640, 800, 1.0, t, ap(st, 0), steam=0.6)
            cross(c, 640, 540, 260, clamp((st - 1.0) / 0.8), WARN)
            title(c, 'NOT A LOT', 1340, 480, 120, INK, ap(st, 0.6))
        else:
            s7 = t - C.L(7)
            small_cup(c, 520, 650, 1.6, t, 0.8, ap(s7, 0))
            title(c, '1 SMALL CUP A DAY', 1220, 330, 84, INK, ap(s7, 0.2))
            for i in range(7):
                k = back(clamp((s7 - 0.5 - i * 0.12) / 0.35))
                x = 900 + i * 112
                rrect(c, x - 46, 430, x + 46, 560, 12, P('#eef6f5', 0.9 * clamp(k)))
                c.drawRect(skia.Rect(x - 46, 430, x + 46, 458), P(ACC, clamp(k)))
                small_cup(c, x, 548, 0.34 * k + 0.001, t, 0.0, clamp(k))
            tag(c, 'CAN BE ENOUGH FOR WITHDRAWAL', 1240, 700, 46, ap(s7, 1.6), WARN)
        vignette(c, 0.5)

    def G(c, t, st):     # it eases / tomorrow, a craving
        bg(c, t)
        withdrawal_chart(c, 260, 340, 1560, 780, k=1.0, peak=0.0, ease=clamp(st / 2.2), a=1.0)
        if st > 2.3:
            s = st - 2.3
            x3 = 260 + 2.5 / 9 * 1300
            for i in range(3):
                ph = (t * 1.2 + i / 3) % 1.0
                c.drawCircle(x3, 780 - wd_f(2.5) * 440, 20 + ph * 70, P(GOLD, ap(s, 0) * (1 - ph), stroke=5))
            tag(c, 'TOMORROW: A CRAVING', x3 + 40, 300, 48, ap(s, 0.2), GOLD)
        title(c, 'IT EASES', 1300, 520, 100, ACC, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(8), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: DAY 3 =======================
def scene_c4(C):
    def A(c, t, st):     # day 3, mid-afternoon, heavy eyelids
        room_bg(c, t, 0.2)
        c.drawCircle(1440, 360, 520, P('#d9c38a', 0.10, blur=120))
        rrect(c, 1240, 180, 1640, 520, 12, P('#1d3a44'))
        c.drawRect(skia.Rect(1260, 200, 1620, 500), P(shader=lin(0, 200, 0, 500, ['#6fa7c2', '#d9c38a'])))
        c.drawLine(1440, 200, 1440, 500, P('#1d3a44', stroke=12))
        desk(c, 860, 640, 700)
        laptop(c, 980, 640, 0.6)
        nod = 10 * ss(0.3, 0.6, math.sin(t * 1.4) * 0.5 + 0.5)
        chair_person(c, 620, 830, 330, t, pose=dict(rarm=-40, rarm2=-60), rot=nod)
        tag(c, 'MID-AFTERNOON', 1440, 620, 46, ap(st, 1.5), GOLD)
        blink = max(0.0, math.sin(clamp((st - 2.0) / 2.2) * math.pi)) * 0.8
        eyelids(c, blink)
        vignette(c, 0.5)

    def B(c, t, st):     # the coffee pot is right there
        room_bg(c, t, 0.25)
        rrect(c, 640, 600, 1280, 640, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(670, 640, 1250, 820), P('#13232a'))
        c.save()
        cam(c, 960, 420, lerp(1.0, 1.14, eio(clamp(st / 2.2))))
        carafe(c, 960, 600, 0.95, t, 1.0, glow=ap(st, 0.2), steam=1.0)
        c.restore()
        title(c, 'RIGHT THERE', 960, 170, 90, WARN, ap(st, 0.3))
        vignette(c, 0.55)

    def Cc(c, t, st):    # what do you do?
        bg(c, t, k=0.6)
        craving(c, 160, 300, 1760, 780, t, k=clamp(st / 1.6), waves=3, decay=1.0)
        sc_ = lerp(1.3, 1.0, ap(st, 0.1, 0.3))
        c.save()
        c.translate(960, 520)
        c.scale(sc_, sc_)
        rrect(c, -520, -130, 520, 110, 30, P('#04100f', 0.85 * ap(st, 0.1)))
        title(c, 'WHAT DO YOU DO?', 0, 30, 120, INK, ap(st, 0.1))
        c.restore()
        vignette(c, 0.55)

    def water_i(c, x, y, t, a):
        glass_water(c, x, y + 120, 1.0, a)

    def tea_i(c, x, y, t, a):
        mug(c, x - 20, y + 120, 0.9, t, 0.8, a, color='#d8efe6', liquid='#c9a24a', tea_tag=True)

    def label_i(c, x, y, t, a):
        bottle(c, x, y + 130, 0.9, a, look=clamp((t - C.L(5) - 0.6) / 0.6))

    def D(c, t, st):     # water first / herbal tea / check your headache pills
        bg(c, t)
        option_card(c, 400, 470, 460, 600, 'WATER FIRST', 'LOW FLUIDS CAN TIRE YOU', ap(t, C.L(3) - 0.05, 0.4), icon=water_i, t=t)
        option_card(c, 960, 470, 460, 600, 'HERBAL TEA', 'WARM, NO CAFFEINE', ap(t, C.L(4) - 0.05, 0.4), icon=tea_i, t=t)
        option_card(c, 1520, 470, 460, 600, 'CHECK THE LABEL', 'SOME PILLS HAVE CAFFEINE', ap(t, C.L(5) - 0.05, 0.4), icon=label_i, t=t)
        vignette(c, 0.45)

    def E(c, t, st):     # cut back slowly / mix in decaf
        bg(c, t)
        if t < C.L(7):
            for i in range(6):
                k = ap(st, 0.3 + i * 0.25)
                hh = lerp(380, 60, i / 5)
                x = 300 + i * 150
                rrect(c, x - 55, 800 - hh * k, x + 55, 800, 14, P(mix(CAF, ACC, i / 5), k))
            harrow(c, 280, 1170, 360, ap(st, 1.8), DIM, 8)
            title(c, 'CUT BACK SLOWLY', 760, 270, 90, INK, ap(st, 0.2))
            label(c, 'CAFFEINE, STEP BY STEP', 760, 860, 36, DIM, ap(st, 0.6))
        else:
            s7 = t - C.L(7)
            labs = ('REGULAR', 'A LITTLE DECAF', 'HALF DECAF', 'MOSTLY DECAF')
            for i, dec in enumerate((0.0, 0.25, 0.5, 0.75)):
                k = ap(s7, 0.1 + i * 0.35)
                x = 360 + i * 400
                c.save()
                c.translate(x, 720)
                cp = skia.Path()
                cp.moveTo(-85, -250)
                cp.lineTo(85, -250)
                cp.lineTo(70, 0)
                cp.lineTo(-70, 0)
                cp.close()
                c.save()
                c.clipPath(cp, doAntiAlias=True)
                c.drawRect(skia.Rect(-90, -215, 90, 0), P(COFFEE, 0.95 * k))
                c.drawRect(skia.Rect(-90, -215, 90, lerp(0, -215, 1 - dec) if dec > 0 else -215), P('#c9a77a', 0.95 * k))
                c.restore()
                c.drawPath(cp, P('#ffffff', 0.7 * k, stroke=4))
                c.restore()
                label(c, labs[i], x, 790, 32, INK, k)
                if i < 3:
                    harrow(c, x + 120, x + 280, 600, k * ap(s7, 0.3 + i * 0.35), DIM, 6)
            title(c, 'MIX IN DECAF', 960, 290, 90, INK, ap(s7, 0.0))
            label(c, 'A LITTLE MORE EVERY FEW DAYS', 960, 360, 38, DIM, ap(s7, 0.4))
        vignette(c, 0.5)

    def F(c, t, st):     # almost halfway: the biggest surprise is your morning cup
        bg(c, t)
        timeline(c, 220, 1700, 430, TAGS, 3.5, ap(st, 0), size=26)
        x9 = 220 + 5 * (1480 / 7)
        c.drawCircle(x9, 430, 34 + 4 * math.sin(t * 5), P(GOLD, 0.9 * ap(st, 0.8), stroke=6))
        title(c, 'ALMOST HALFWAY', 960, 260, 100, INK, ap(st, 0.2))
        mug(c, x9, 760, 0.7, t, 0.8, ap(st, 1.2))
        tag(c, 'THE BIGGEST SURPRISE', x9 - 520, 740, 46, ap(st, 1.4), GOLD)
        vignette(c, 0.5)

    def G(c, t, st):     # but first, tonight, in bed
        night(c, t)
        moon(c, 1500, 220, 70, ap(st, 0))
        bed(c, 960, 800, 1.3, ap(st, 0.1))
        title(c, 'TONIGHT', 960, 380, 110, INK, ap(st, 0.3))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(6), E), (C.cut(8), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


def option_card(c, x, y, w, h, head_, sub, k, color=None, a=1.0, icon=None, t=0.0):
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
    while tw(head_, size, 'anton') > w - 50 and size > 30:
        size -= 2
    text(c, head_, 0, h / 2 - 92, size, 'anton', INK, a * k)
    s2 = 28
    while tw(sub, s2, 'black') > w - 40 and s2 > 20:
        s2 -= 1
    text(c, sub, 0, h / 2 - 40, s2, 'black', DIM, a * k)
    c.restore()


# ======================= C5: NIGHT 3 =======================
def sleeper(c, x, y, s, t, a=1.0):
    """bed with a person lying under a blanket, head on the pillow (left)."""
    bed(c, x, y, s, a)
    person(c, x + 64 * s, y - 172 * s, 330 * s, rot=-90, alpha=a, pose=dict(larm=0, larm2=0, rarm=0, rarm2=0))
    breath = 4 * s * math.sin(t * 1.3)
    rrect(c, x - 150 * s, y - 215 * s - breath, x + 300 * s, y - 110 * s, 26 * s, P('#4a72a0', a))
    c.drawLine(x - 150 * s, y - 190 * s - breath, x + 290 * s, y - 190 * s - breath, P('#6c8fba', 0.6 * a, stroke=6 * s))


def scene_c5(C):
    def A(c, t, st):     # no caffeine left at bedtime / matters more than you'd think
        night(c, t)
        moon(c, 1650, 210, 56)
        c.save()
        cam(c, 700, 640, lerp(1.0, 1.12, eio(clamp((t - C.L(1)) / 2.5))))
        sleeper(c, 640, 820, 1.25, t)
        zzz(c, 400, 540, t, ap(st, 0.6))
        c.restore()
        k = ap(st, 1.4)
        rrect(c, 1120, 380, 1820, 620, 24, P('#04100f', 0.8 * k))
        label(c, 'CAFFEINE AT BEDTIME', 1470, 450, 40, INK, k)
        meter(c, 1170, 490, 600, lerp(0.5, 0.0, ss(1.6, 3.2, st)), '', '', CAF, k, h=50)
        title(c, 'NONE LEFT', 1470, 600, 60, ACC, ap(st, 3.0))
        vignette(c, 0.5)

    def B(c, t, st):     # sleep lab: caffeine 6 hours before bed
        bg(c, t, k=0.1)
        x0, x1, y = 300, 1620, 470
        c.drawLine(x0, y, x1, y, P('#ffffff', 0.25, stroke=8))
        u = ap(st, 0.4, 1.6)
        c.drawLine(x0, y, lerp(x0, x1, u), y, P(CAF, 1.0, stroke=8))
        mug(c, x0, y - 40, 0.5, t, 0.6, ap(st, 0.1))
        label(c, 'CAFFEINE', x0, y + 70, 36, INK, ap(st, 0.1))
        bed(c, x1, y + 150, 0.42, ap(st, 1.6))
        label(c, 'BEDTIME', x1, y + 70 + 120, 36, INK, ap(st, 1.6))
        title(c, '6 HOURS', (x0 + x1) / 2, y - 60, 110, GOLD, ap(st, 0.8))
        tag(c, 'A SLEEP LAB STUDY', 960, 230, 46, ap(st, 0.2), SKY)
        vignette(c, 0.5)

    def Cc(c, t, st):    # how much sleep did it cost / guess
        bg(c, t, k=0.1)
        title(c, 'HOW MUCH SLEEP', 960, 400, 120, INK, ap(st, 0.1))
        title(c, 'DID IT COST?', 960, 530, 120, INK, ap(st, 0.4))
        hourglass(c, 1620, 470, 0.7, clamp(st / 3.0), t, ap(st, 0.3))
        if t > C.L(4) - 0.15:
            s4 = t - C.L(4)
            sc_ = lerp(1.6, 1.0, ap(s4, 0, 0.25))
            c.save()
            c.translate(960, 760)
            c.scale(sc_, sc_)
            title(c, 'GUESS.', 0, 0, 130, GOLD, ap(s4, 0, 0.2))
            c.restore()
        vignette(c, 0.5)

    def D(c, t, st):     # more than 1 hour / they didn't notice
        bg(c, t)
        sc_ = lerp(1.4, 1.0, ap(st, 0.0, 0.3))
        c.save()
        c.translate(700, 520)
        c.scale(sc_, sc_)
        title(c, 'MORE THAN', 0, -150, 80, INK, ap(st, 0.0))
        title(c, '1 HOUR', 0, 60, 230, GOLD, ap(st, 0.1))
        c.restore()
        label(c, 'OF SLEEP LOST', 700, 680, 46, INK, ap(st, 0.5))
        clock(c, 1460, 470, 150, t * 0.6, 1.0, ap(st, 0.3))
        if t > C.L(6) - 0.1:
            if not THUMB:
                stamp(c, 'THEY DIDN\'T NOTICE', 1050, 820, t - C.L(6) - 0.4, 70, WARN, -4)
        vignette(c, 0.5)

    def E(c, t, st):     # a big dose: about 2 to 3 cups
        bg(c, t)
        for i in range(3):
            k = back(clamp((st - 0.2 - i * 0.3) / 0.35))
            x = 560 + i * 400
            if i < 2:
                mug(c, x, 700, 1.1 * k + 0.001, t + i, 0.6, clamp(k))
            else:
                c.save()
                c.translate(x, 700)
                c.scale(1.1, 1.1)
                p = skia.Path()
                p.moveTo(-90, -190)
                p.lineTo(90, -190)
                p.lineTo(80, -10)
                p.lineTo(-80, -10)
                p.close()
                eff = skia.DashPathEffect.Make([18, 12], 0)
                pp = P(INK, 0.7 * clamp(k), stroke=5)
                pp.setPathEffect(eff)
                c.drawPath(p, pp)
                c.restore()
        title(c, 'A BIG DOSE', 960, 270, 100, INK, ap(st, 0.1))
        label(c, 'ABOUT 2 TO 3 CUPS OF COFFEE', 960, 820, 46, INK, ap(st, 1.0))
        vignette(c, 0.5)

    def F(c, t, st):     # your afternoon cup may have been costing you sleep
        bg(c, t, glow=(1300, 470))
        sun(c, 300, 260, 60, t, ap(st, 0.1))
        mug(c, 420, 720, 1.0, t, 0.8, ap(st, 0.1))
        label(c, 'AFTERNOON CUP', 420, 800, 38, INK, ap(st, 0.2))
        harrow(c, 640, 980, 560, ap(st, 0.6), DIM, 10)
        c.save()
        c.translate(0, 0)
        moon(c, 1600, 230, 50, ap(st, 0.8))
        sleeper(c, 1280, 820, 0.9, t, ap(st, 0.8))
        c.restore()
        tag(c, 'COSTING YOU SLEEP?', 1300, 400, 50, ap(st, 1.3), WARN)
        vignette(c, 0.5)

    def G(c, t, st):     # by day 9, the truth about your morning cup
        bg(c, t)
        day_card(c, 'DAY 9', 700, 460, 0.9, back(clamp(st / 0.45)))
        mug(c, 1300, 700, 1.25, t, 0.8, ap(st, 0.3))
        title(c, '?', 1490, 420, 220, GOLD, ap(st, 0.7))
        title(c, 'THE TRUTH ABOUT YOUR MORNING CUP', 960, 860, 64, GOLD, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(7), E), (C.cut(8), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: DAY 9 =======================
def scene_c6(C):
    def A(c, t, st):     # by day 9, withdrawal is over for most
        bg(c, t, glow=(960, 420))
        body(c, 960, 860, 700, t, health=1.0, focus='brain')
        for i in range(6):
            sparkle(c, 640 + i * 130, 300 + 50 * math.sin(i * 1.7), 18, t + i, ap(st, 1.6 + i * 0.1))
        tag(c, 'WITHDRAWAL: OVER ✓', 1480, 420, 50, ap(st, 1.5), ACC)
        label(c, 'FOR MOST PEOPLE', 1480, 500, 38, DIM, ap(st, 1.9))
        vignette(c, 0.5)

    def B(c, t, st):     # no headache, no fog, just you
        bg(c, t)
        for i, lab in enumerate(('HEADACHE', 'FOG')):
            k = ap(st, 0.1 + i * 0.6)
            x = 480 + i * 420
            tag(c, lab, x, 360, 56, k, SMOKE)
            cross(c, x, 335, 100, clamp((st - 0.4 - i * 0.6) / 0.5), WARN, width=10)
        person(c, 1450, 830, 420, pose=POSE_ARMS_UP if st > 1.4 else pose_breathe(t))
        title(c, 'JUST YOU', 1450, 300, 100, ACC, ap(st, 1.4))
        vignette(c, 0.5)

    def Cc(c, t, st):    # the truth about your morning cup
        bg(c, t, glow=(960, 520))
        c.drawCircle(960, 560, 380, P(GOLD, 0.10 * ap(st, 0), blur=60))
        c.save()
        cam(c, 960, 560, lerp(1.0, 1.12, eio(clamp(st / 3))))
        mug(c, 960, 760, 1.5, t, 1.0)
        c.restore()
        title(c, 'THE TRUTH', 960, 240, 130, GOLD, ap(st, 0.2))
        vignette(c, 0.6)

    def D(c, t, st):     # a study in England, hundreds of people, no caffeine overnight
        bg(c, t)
        people(c, 960, 480, 38, 10, 0, k=1.0, s=1.4, gapx=36, gapy=46, a=ap(st, 0.1), base='#5d7f86')
        tag(c, 'A STUDY IN ENGLAND', 760, 200, 46, ap(st, 0.2), SKY)
        moon(c, 1500, 180, 40, ap(st, 1.4))
        label(c, 'HUNDREDS OF PEOPLE', 960, 780, 50, INK, ap(st, 0.6))
        label(c, 'NO CAFFEINE OVERNIGHT', 960, 845, 40, DIM, ap(st, 1.4))
        vignette(c, 0.5)

    def E(c, t, st):     # the alertness comparison (schematic)
        bg(c, t)
        rows = [('REGULAR DRINKERS, NO CAFFEINE', 0.42, '', SMOKE),
                ('REGULAR DRINKERS, WITH CAFFEINE', 0.72, '', ACC),
                ('PEOPLE WHO BARELY USE IT, NO CAFFEINE', 0.72, '', SKY)]
        label(c, 'MORNING ALERTNESS', 300, 300, 44, INK, ap(st, 0.0), align='left')
        starts = [0.0, C.L(5) - C.L(4), C.L(6) - C.L(4)]
        for i, (lab, frac, val, colr) in enumerate(rows):
            k = ap(st, starts[i] + 0.1, 0.8)
            meter(c, 300, 420 + i * 160, 1100, frac * k, lab, '', colr, clamp(k * 3), h=60)
        if st > C.L(4) - C.L(4) + 1.0:
            ha = ap(st, 1.2)
            tag(c, 'MORE HEADACHES', 1280, 400, 36, ha * (1 - ap(t, C.L(5))), WARN)
        if t > C.L(6) + 1.0:
            s = t - C.L(6) - 1.0
            xs = 300 + 1100 * 0.72
            for yy in range(560, 720, 18):
                c.drawLine(xs, yy, xs, yy + 9, P(GOLD, ap(s, 0), stroke=4))
            tag(c, 'SAME', xs + 140, 690, 44, ap(s, 0.1), GOLD)
        label(c, 'NOT TO SCALE', 1400, 860, 26, DIM, ap(st, 0.5), align='right')
        vignette(c, 0.5)

    def F(c, t, st):     # the morning cup was mostly undoing withdrawal
        bg(c, t)
        alert_days(c, 260, 320, 1660, 760, k=clamp(st / 3.4), t=t)
        title(c, 'UNDOING WITHDRAWAL', 960, 230, 84, WARN, ap(st, 0.3))
        vignette(c, 0.5)

    def G(c, t, st):     # without a daily cup, nothing to undo
        bg(c, t)
        alert_days(c, 260, 320, 1660, 760, k=1.0, flat=ap(st, 0.2, 1.2), t=t)
        title(c, 'NOTHING TO UNDO', 960, 230, 90, ACC, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):    # week 2: something you feel in your chest
        bg(c, t)
        body(c, 760, 860, 700, t, health=1.0, focus='heart')
        heart(c, 1400, 480, 260, t, bpm=66, a=ap(st, 0.4))
        title(c, 'WEEK 2', 1400, 760, 100, INK, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: WEEK 2 =======================
def scene_c7(C):
    def A(c, t, st):     # 2 weeks in, no more caffeine jitters
        bg(c, t)
        calm = ss(1.6, 3.2, st)
        jx, jy = shake(t, 14 * (1 - calm), 3)
        title(c, 'JITTERS', 960 + jx, 520 + jy, 220, mix(WARN, DIM, calm), ap(st, 0.0))
        cross(c, 960, 450, 300, clamp((st - 2.4) / 0.8), ACC, width=16)
        vignette(c, 0.5)

    def B(c, t, st):     # too much caffeine: heart races, hands shake
        bg(c, t, k=0.4)
        heart(c, 520, 420, 300, t, bpm=128, color=HEART)
        ecg(c, 200, 740, 860, t, bpm=128, color=WARN, amp=80)
        label(c, 'HEART RACES', 520, 640, 46, INK, ap(st, 0.4))
        jx, jy = shake(t, 6, 5)
        c.save()
        c.translate(jx, jy)
        mug(c, 1420, 700, 1.1, t, 0.6)
        c.restore()
        for i in range(3):
            ph = (t * 2 + i / 3) % 1.0
            c.drawArc(skia.Rect(1420 - 170 - ph * 40, 460 - ph * 30, 1420 + 170 + ph * 40, 760 + ph * 30), 200, 40, False,
                      P(WARN, 0.6 * (1 - ph), stroke=5))
        label(c, 'HANDS SHAKE', 1420, 800, 46, INK, ap(st, 1.4))
        tag(c, 'TOO MUCH CAFFEINE', 960, 210, 46, ap(st, 0.1), WARN)
        vignette(c, 0.5)

    def Cc(c, t, st):    # anxious, awake
        night(c, t)
        clock_at(c, 1560, 260, 90, 2, 40, ap(st, 0.2))
        bed(c, 760, 820, 1.25)
        person(c, 640, 690, 300, pose=dict(POSE_SIT, larm=30, larm2=40, rarm=-30, rarm2=-40))
        rrect(c, 600, 610, 1110, 712, 26, P('#4a72a0'))
        tag(c, 'ANXIOUS', 1420, 520, 54, ap(st, 0.3), WARN)
        tag(c, 'AWAKE', 1420, 660, 54, ap(st, 1.0), WARN)
        vignette(c, 0.5)

    def D(c, t, st):     # now that edge is gone, just your heartbeat
        bg(c, t)
        heart(c, 520, 440, 300, t, bpm=66)
        ecg(c, 860, 470, 1720, t, bpm=66, color=ACC, amp=110)
        title(c, 'JUST YOUR HEARTBEAT', 1290, 280, 80, ACC, ap(st, 0.8))
        label(c, 'NO CAFFEINE EDGE', 1290, 700, 44, INK, ap(st, 0.3))
        vignette(c, 0.5)

    def E(c, t, st):     # no line, no refill, no rush
        bg(c, t)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        for i in range(4):
            person(c, 300 + i * 150, 840, 300, pose=pose_breathe(t + i), back=True, band=False, alpha=0.45)
        u = eio(clamp(st / 3.6))
        person(c, lerp(900, 1560, u), 840, 340, pose=pose_walk(t) if u < 1 else pose_breathe(t))
        for i, lab in enumerate(('NO LINE.', 'NO REFILL.', 'NO RUSH.')):
            tag(c, lab, 560 + i * 420, 260, 52, ap(st, 0.3 + i * 0.9), ACC)
        sun(c, 1700, 520, 50, t, 0.8)
        vignette(c, 0.5)

    def F(c, t, st):     # let's be fair / FDA 400 mg a day
        bg(c, t)
        if t < C.L(6):
            title(c, 'LET\'S BE FAIR', 960, 380, 120, INK, ap(st, 0.1))
            label(c, 'FOR MOST HEALTHY ADULTS,', 960, 500, 48, DIM, ap(st, 0.8))
            title(c, 'CAFFEINE ISN\'T THE ENEMY', 960, 640, 90, ACC, ap(st, 1.6))
        else:
            s6 = t - C.L(6)
            ring(c, 640, 470, 235, ap(s6, 0.2, 1.4), '', ACC, value='400 MG')
            label(c, 'A DAY', 640, 790, 46, INK, ap(s6, 0.6))
            label(c, 'NOT GENERALLY', 1300, 430, 54, INK, ap(s6, 0.8))
            label(c, 'LINKED TO HARM', 1300, 500, 54, INK, ap(s6, 0.8))
            label(c, 'FOR MOST ADULTS (FDA)', 1300, 580, 38, DIM, ap(s6, 1.2))
        vignette(c, 0.5)

    def G(c, t, st):     # not a must, a choice / a month in, you make it
        bg(c, t)
        if t < C.L(8):
            tag(c, 'A MUST', 640, 480, 70, ap(st, 0.1), SMOKE)
            cross(c, 640, 450, 130, clamp((st - 0.5) / 0.6), WARN, width=12)
            tag(c, 'A CHOICE ✓', 1280, 480, 70, ap(st, 1.0), ACC)
        else:
            s8 = t - C.L(8)
            day_card(c, 'MONTH 1', 960, 460, 0.9, back(clamp(s8 / 0.45)))
            title(c, 'YOUR CALL', 960, 820, 80, ACC, ap(s8, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(7), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: MONTH 1 =======================
def scene_c8(C):
    def A(c, t, st):     # a choice, not a need
        bg(c, t, glow=(960, 520))
        mug(c, 960, 700, 1.2, t, 0.6, ap(st, 0.2))
        tag(c, 'NEED', 520, 460, 70, ap(st, 1.2), SMOKE)
        cross(c, 520, 430, 120, clamp((st - 1.7) / 0.6), WARN, width=12)
        tag(c, 'CHOICE ✓', 1400, 460, 70, ap(st, 2.2), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # some stay off it / others go back to a cup or two, early
        bg(c, t)
        c.drawRect(skia.Rect(0, 840, W, H), P('#0a1a1d'))
        c.drawLine(960, 300, 960, 840, P('#ffffff', 0.12, stroke=4))
        u = eio(clamp(st / 3.0))
        person(c, lerp(760, 420, u), 840, 330, pose=pose_walk(t) if u < 1 else POSE_ARMS_UP, flip=True)
        tag(c, 'STAY OFF IT', 480, 300, 52, ap(st, 0.3), ACC)
        if t > C.L(2) - 0.1:
            s2 = t - C.L(2)
            sun(c, 1640, 250, 50, t, ap(s2, 0.2))
            person(c, 1260, 840, 330, pose=dict(POSE_REACH, rarm=60, rarm2=100), alpha=ap(s2, 0.0))
            small_cup(c, 1420, 640, 0.8, t, 0.7, ap(s2, 0.4))
            tag(c, 'A CUP OR TWO, EARLY', 1340, 380, 46, ap(s2, 0.5), GOLD)
        vignette(c, 0.5)

    def Cc(c, t, st):    # no caffeine after 5 PM
        bg(c, t)
        clock_at(c, 600, 470, 220, 5, 0, ap(st, 0.1))
        title(c, 'NO CAFFEINE', 1300, 400, 110, INK, ap(st, 0.4))
        title(c, 'AFTER 5 PM', 1300, 540, 110, GOLD, ap(st, 0.7))
        label(c, 'SLEEP DOCTORS\' ADVICE', 1300, 640, 40, DIM, ap(st, 1.0))
        vignette(c, 0.5)

    def D(c, t, st):     # hidden caffeine: teas, sodas, energy drinks, cold medicines
        bg(c, t)
        items = [('SOME TEAS', 0), ('SODAS', 1), ('ENERGY DRINKS', 2), ('COLD MEDICINES', 3)]
        for lab, i in items:
            k = ap(st, 0.6 + i * 0.7)
            x = 330 + i * 420
            if i == 0:
                mug(c, x - 10, 620, 0.9, t, 0.6, k, color='#e9f3f5', liquid='#a8642a', tea_tag=True)
            elif i == 1:
                can(c, x, 620, 1.2, '#4f7a8a', k)
            elif i == 2:
                can(c, x, 620, 1.35, '#6b5b86', k, band=GOLD)
            else:
                med_box(c, x, 620, 1.1, k)
            label(c, lab, x, 720, 40, INK, k)
        title(c, 'HIDDEN CAFFEINE', 960, 240, 100, GOLD, ap(st, 0.1))
        vignette(c, 0.5)

    def E(c, t, st):     # even decaf isn't zero
        bg(c, t)
        mug(c, 600, 760, 1.4, t, 0.6, ap(st, 0.0), color='#e9f3f5')
        rrect(c, 520, 590, 680, 660, 10, P(ACC, ap(st, 0.0)))
        text(c, 'DECAF', 600, 640, 40, 'black', '#05140c', ap(st, 0.0))
        label(c, 'CAFFEINE', 1060, 420, 40, INK, ap(st, 0.6), align='left')
        meter(c, 1060, 460, 600, 0.06, '', '', CAF, ap(st, 0.6), h=60)
        title(c, 'NOT ZERO', 1360, 680, 130, GOLD, ap(st, 1.0))
        vignette(c, 0.5)

    def F(c, t, st):     # now you know how your body feels without it
        bg(c, t, glow=(960, 420))
        body(c, 960, 860, 680, t, health=1.0, focus=None)
        for i in range(5):
            sparkle(c, 600 + i * 180, 280 + 40 * math.sin(i * 1.3), 20, t + i, ap(st, 0.6 + i * 0.15))
        title(c, 'NOW YOU KNOW', 960, 180, 90, ACC, ap(st, 0.4))
        vignette(c, 0.5)

    def G(c, t, st):     # you got through day 2, you can handle a coffee pot
        room_bg(c, t)
        rrect(c, 1100, 560, 1600, 600, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(1130, 600, 1570, 820), P('#13232a'))
        carafe(c, 1350, 560, 0.6, t, 1.0, steam=0.6)
        person(c, 760, 830, 380, pose=POSE_ARMS_UP if st > 1.0 else pose_breathe(t))
        day_card(c, 'DAY 2', 380, 330, 0.45, back(clamp((st - 0.2) / 0.4)))
        check(c, 380, 370, 140, ap(st, 0.6))
        title(c, 'YOU GOT THROUGH IT', 1000, 200, 80, ACC, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # the summary
        bg(c, t)
        items = [('HEADACHE', WARN), ('A HARD DAY 2', WARN), ('CLEARER DAYS', ACC), ('QUIETER NIGHTS', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 0.7)
            x = 300 + i * 440
            c.drawCircle(x, 460, 130, P('#04100f', 0.85 * k))
            c.drawCircle(x, 460, 130, P(colr, k, stroke=6))
            if i == 0:
                for j in range(3):
                    ph = (t * 1.1 + j / 3) % 1.0
                    c.drawCircle(x, 460, 20 + ph * 80, P(WARN, k * 0.8 * (1 - ph), stroke=5))
            elif i == 1:
                craving(c, x - 85, 405, x + 85, 510, t, 1.0, k, waves=2, decay=0.6)
            elif i == 2:
                sun(c, x, 460, 46, t, k)
            else:
                moon(c, x, 460, 54, k)
            text(c, lab, x, 680, 44, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # pregnant, medicine, a health condition: ask a doctor or pharmacist
        bg(c, t)
        for i, lab in enumerate(('PREGNANT?', 'TAKE MEDICINE?', 'A HEALTH CONDITION?')):
            tag(c, lab, 400 + i * 560, 300, 46, ap(st, 0.2 + i * 0.6), SKY)
        title(c, 'ASK YOUR DOCTOR', 960, 530, 120, INK, ap(st, 2.4))
        title(c, 'OR PHARMACIST', 960, 680, 100, ACC, ap(st, 2.8))
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest / comment
        bg(c, t)
        timeline(c, 220, 1700, 300, TAGS, lerp(0, 7, eio(clamp(st / 2.0))), 1.0, size=26)
        title(c, 'WHICH DAY IS HARDEST?', 960, 600, 100, INK, ap(st, 0.3))
        tag(c, 'COMMENT BELOW', 960, 760, 50, ap(st, 0.9), ACC)
        vignette(c, 0.5)

    def D(c, t, st):     # tomorrow: vaping / subscribe
        bg(c, t)
        label(c, 'TOMORROW', 960, 210, 60, ACC, ap(st, 0))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 310, 70, INK, ap(st, 0.2))
        vape(c, 960, 560, 0.9, 90, ap(st, 0.4))
        title(c, 'VAPING', 960, 840, 120, ACC, ap(st, 0.5))
        k = ap(st, 1.2)
        w = tw('SUBSCRIBE', 46, 'black')
        rrect(c, 1640 - w / 2 - 30, 120, 1640 + w / 2 + 30, 196, 38, P('#ff3b30', k))
        text(c, 'SUBSCRIBE', 1640, 174, 46, 'black', '#ffffff', k)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, close=scene_close)
