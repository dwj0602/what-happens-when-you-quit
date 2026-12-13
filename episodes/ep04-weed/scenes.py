"""Video 4 - What Happens When You Quit Weed (Day by Day).

Facts on screen follow the script and meta.json sources (Bahji et al. 2020 meta-analysis, D'Souza et al. 2016 and
Hirvonen et al. 2012 brain-scan studies, Budney et al. 2003/2004 and Gates et al. 2016 on the withdrawal time course
and sleep, Vandrey et al. 2008 on tobacco vs cannabis withdrawal, Scott et al. 2018 review, Schuster et al. 2018
study, Cleveland Clinic, CDC, NIDA, IARC). Nothing is shown being used: the only cannabis symbol is a plain gray
leaf icon, crossed out. Jars, lighters, phones, cars and houses are plain, with no logo or wording. Curves marked
"typical pattern" or "simplified" are schematic, not data plots.
"""
import os

from engine import *
from scenekit import *
from quitkit import *

THUMB = bool(os.environ.get('QUIT_THUMB'))   # thumbnail stills only: hide drawn titles (set by the run, not the video)

TAGS = ['DAY 1', 'DAY 2', 'DAY 3', 'DAY 4', 'WEEK 1', 'DAY 9', 'WEEK 2', 'MONTH 1']
GOLD = '#f2c94c'
SKY = '#7fd6ff'
DREAM = '#b79cff'
THC = '#c9d65a'          # THC molecules (schematic)
REC = '#7fe8d6'          # receptors
LEAF = '#8c8378'         # the leaf icon is always muted gray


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


def room_bg(c, t, warm=0.0, night_=0.0):
    top = mix(mix('#0c2328', '#2a2018', warm), '#0a1022', night_)
    bot = mix(mix('#081719', '#1a140f', warm), '#060a16', night_)
    vgrad(c, [top, bot], y1=H)
    c.drawRect(skia.Rect(0, 820, W, H), P('#06100f'))


def window(c, x0, y0, x1, y1, sky=('#3a3f5a', '#c98a5a'), a=1.0, moon_=False, t=0.0):
    rrect(c, x0 - 20, y0 - 20, x1 + 20, y1 + 20, 12, P('#1d3a44', a))
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, list(sky))))
    if moon_:
        moon(c, x1 - 70, y0 + 70, 34, a)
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


def sofa_person(c, x, floor, t, fidget=0.0, a=1.0):
    couch(c, x, floor, 1.0, a)
    w = math.sin(t * 7) * 18 * fidget
    person(c, x - 40, floor + 10, 320, pose=dict(POSE_SIT, larm=20 + w, larm2=70 - w, rarm=25 - w, rarm2=75 + w * 1.5), alpha=a)


def chair_person(c, x, floor, h=330, t=0.0, pose=None, rot=0.0, a=1.0, flip=False):
    rrect(c, x - 70, floor - 150, x + 70, floor - 128, 8, P('#2c4048', a))
    c.drawLine(x - 50, floor - 128, x - 50, floor, P('#2c4048', a, stroke=10))
    c.drawLine(x + 50, floor - 128, x + 50, floor, P('#2c4048', a, stroke=10))
    rrect(c, x + (62 if flip else -90), floor - 330, x + (90 if flip else -62), floor - 128, 10, P('#2c4048', a))
    person(c, x, floor - 10, h, pose=dict(POSE_SIT, **(pose or {})), rot=rot, alpha=a, flip=flip)


def sleeper(c, x, y, s, t, a=1.0):
    """bed with a person lying under a blanket, head on the pillow (left)."""
    bed(c, x, y, s, a)
    person(c, x + 64 * s, y - 172 * s, 330 * s, rot=-90, alpha=a, pose=dict(larm=0, larm2=0, rarm=0, rarm2=0))
    breath = 4 * s * math.sin(t * 1.3)
    rrect(c, x - 150 * s, y - 215 * s - breath, x + 300 * s, y - 110 * s, 26 * s, P('#4a72a0', a))
    c.drawLine(x - 150 * s, y - 190 * s - breath, x + 290 * s, y - 190 * s - breath, P('#6c8fba', 0.6 * a, stroke=6 * s))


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


def head(c, x, y, s=1.0, t=0.0, a=1.0, buzz=0.0, brain_glow=0.3, fog=0.0, warm=0.0, sparks=0.0):
    """hologram head in profile with the brain inside. buzz 0..1 adds coral pulses (irritability), fog 0..1 a gray
    haze over the brain that clears as it falls."""
    c.save()
    c.translate(x, y)
    pth = head_path(s)
    c.drawPath(pth, P(mix(ACC, WARN, warm), 0.12 * a, blur=16 * s))
    c.drawPath(pth, P(shader=lin(0, -220 * s, 0, 230 * s, [(mix('#9fe8e0', '#e8c9a0', warm), 0.16 * a), ('#4fb3ab', 0.06 * a)])))
    c.drawPath(pth, P(mix('#b6fff4', '#ffd9c2', warm), 0.7 * a, stroke=max(2.5, 3 * s)))
    c.restore()
    brain(c, x - 5 * s, y - 50 * s, 250 * s, t, glow=brain_glow, sparks=sparks, a=a)
    if fog > 0:
        rnd = random.Random(9)
        for i in range(26):
            bx = x - 5 * s + rnd.uniform(-130, 130) * s + 14 * s * math.sin(t * 0.7 + i)
            by = y - 50 * s + rnd.uniform(-70, 60) * s + 8 * s * math.cos(t * 0.5 + i)
            c.drawCircle(bx, by, rnd.uniform(24, 46) * s, P(SMOKE, 0.22 * fog * a, blur=14 * s))
    if buzz > 0:
        cx_, cy_ = x + 20 * s, y - 120 * s
        for i in range(3):
            ph = (t * 1.3 + i / 3) % 1.0
            c.drawCircle(cx_, cy_, (40 + ph * 150) * s, P(WARN, buzz * a * 0.8 * (1 - ph), stroke=6 * s))


# ---------------- symbols and props (plain, no logos or wording) ----------------
def leaf(c, x, y, s=1.0, a=1.0, color=LEAF, rot=0.0):
    """plain stylised leaf icon (7 leaflets) in muted gray; (x, y) = where the leaflets meet."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    angs = [-90, -62, -118, -34, -146, -12, -168]
    lens = [210, 175, 175, 130, 130, 85, 85]
    for ang, L in zip(angs, lens):
        c.save()
        c.rotate(ang + 90)
        p = skia.Path()
        p.moveTo(0, 0)
        p.cubicTo(L * 0.16, -L * 0.25, L * 0.13, -L * 0.75, 0, -L)
        p.cubicTo(-L * 0.13, -L * 0.75, -L * 0.16, -L * 0.25, 0, 0)
        p.close()
        c.drawPath(p, P(color, a))
        c.drawLine(0, -6, 0, -L * 0.9, P('#000000', 0.18 * a, stroke=3))
        c.restore()
    c.drawLine(0, 0, 0, 70, P(color, a, stroke=10))
    c.restore()


def no_leaf(c, x, y, s, t, k=1.0, a=1.0):
    """the gray leaf with a coral 'no' cross drawn over it (k = cross progress)."""
    leaf(c, x, y + 20 * s, s, a)
    cross(c, x, y - 20 * s, 190 * s, k, WARN, a, width=20 * s)


def molecule(c, x, y, r, a=1.0, color=THC):
    hx = skia.Path.Polygon([(x + r * math.cos(math.radians(60 * j + 30)), y + r * math.sin(math.radians(60 * j + 30)))
                            for j in range(6)], True)
    c.drawPath(hx, P(color, a))
    c.drawPath(hx, P('#ffffff', 0.45 * a, stroke=3))
    c.drawLine(x + r, y, x + r * 1.7, y - r * 0.5, P(color, a, stroke=r * 0.3))


def receptor_row(c, x0, x1, y, t, n=10, present=1.0, dock=0.0, a=1.0, lit=0.0):
    """schematic brain-cell surface with n Y-shaped receptors. present 0..1 = share of receptors at the surface (the
    rest have pulled back and show as faint dashed outlines). dock = share with a THC molecule on top. lit = glow."""
    rrect(c, x0, y, x1, y + 80, 20, P(shader=lin(0, y, 0, y + 80, [('#2f6f73', a), ('#173a3d', a)])))
    step = (x1 - x0) / n
    order = [3, 9, 0, 5, 1, 7, 4, 8, 2, 6]       # rank: the highest ranks pull back first
    for i in range(n):
        sx = x0 + step * (i + 0.5)
        v = clamp(present * n - order[i % len(order)])
        if v < 0.98:
            pp = P('#9fb7b9', 0.35 * a, stroke=3)
            pp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
            c.drawLine(sx, y, sx, y - 70, pp)
        if v <= 0.02:
            continue
        hgt = 90 * v
        col_ = mix('#6a8f92', REC, v)
        if lit > 0:
            c.drawCircle(sx, y - hgt, 46, P(REC, 0.25 * lit * a * v, blur=18))
        c.drawLine(sx, y + 4, sx, y - hgt * 0.55, P(col_, a * v, stroke=12))
        c.drawLine(sx, y - hgt * 0.55, sx - 30 * v, y - hgt, P(col_, a * v, stroke=11))
        c.drawLine(sx, y - hgt * 0.55, sx + 30 * v, y - hgt, P(col_, a * v, stroke=11))
        if dock > 0 and v > 0.9 and i < dock * n:
            kd = clamp(dock * n - i)
            my = lerp(y - 260 - 30 * (i % 3), y - hgt - 6, eio(kd))
            molecule(c, sx + 2, my, 22, a * clamp(kd * 3))


def jar(c, x, y, s=1.0, a=1.0):
    """plain lidded jar, no label, (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -70, -190, 70, 0, 24, P('#cfe7e3', 0.35 * a))
    rrect(c, -70, -190, 70, 0, 24, P('#e9f3f5', 0.7 * a, stroke=4))
    rrect(c, -58, -120, 58, -10, 16, P('#5a6b5a', 0.7 * a))
    rrect(c, -78, -224, 78, -186, 10, P('#3a4a50', a))
    c.restore()


def lighter(c, x, y, s=1.0, a=1.0):
    """plain lighter, (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -34, -150, 34, 0, 12, P('#e0745a', a))
    rrect(c, -30, -186, 30, -146, 6, P('#b9c1c5', a))
    c.drawCircle(12, -166, 12, P('#6f7a7e', a))
    c.restore()


def box(c, x, y, s=1.0, a=1.0):
    """plain cardboard box (open), (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -170, -200, 170, 0, 10, P('#a3784c', a))
    c.drawPath(skia.Path.Polygon([(-170, -200), (-120, -250), (120, -250), (170, -200)], True), P('#8a6238', a))
    c.drawLine(-170, -200, 170, -200, P('#6e4c2a', a, stroke=6))
    c.restore()


def house(c, x, y, s=1.0, a=1.0, t=0.0, haze=0.0):
    """simple house at night with a warm lit window, (x, y) = ground centre; haze = soft gray glow at the window."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRect(skia.Rect(-220, -300, 220, 0), P('#1b2a33', a))
    c.drawPath(skia.Path.Polygon([(-260, -300), (0, -480), (260, -300)], True), P('#24363f', a))
    c.drawRect(skia.Rect(-150, -230, -30, -120), P('#f2b86a', 0.9 * a))
    c.drawRect(skia.Rect(40, -150, 120, 0), P('#2e434d', a))
    if haze > 0:
        for i in range(6):
            ph = (t * 0.15 + i / 6) % 1.0
            c.drawCircle(-90 + 30 * math.sin(i * 2 + t * 0.4), -180 - ph * 160, 40 + ph * 50, P(SMOKE, 0.18 * haze * a * (1 - ph), blur=20))
    c.restore()


def car(c, x, y, s=1.0, a=1.0, color='#4f7a8a'):
    """plain car side view, (x, y) = ground centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-260, -40)
    p.lineTo(-260, -110)
    p.quadTo(-250, -130, -200, -135)
    p.lineTo(-130, -140)
    p.lineTo(-70, -210)
    p.lineTo(110, -210)
    p.lineTo(170, -140)
    p.lineTo(240, -130)
    p.quadTo(265, -120, 265, -80)
    p.lineTo(265, -40)
    p.close()
    c.drawPath(p, P(color, a))
    c.drawPath(skia.Path.Polygon([(-50, -195), (15, -195), (15, -145), (-105, -145)], True), P('#cfe7f0', 0.8 * a))
    c.drawPath(skia.Path.Polygon([(35, -195), (100, -195), (145, -145), (35, -145)], True), P('#cfe7f0', 0.8 * a))
    for wx in (-160, 160):
        c.drawCircle(wx, -40, 48, P('#151b1e', a))
        c.drawCircle(wx, -40, 22, P('#8a979b', a))
    c.restore()


def shirt(c, x, y, s=1.0, a=1.0, color='#7fa8c9'):
    """plain T-shirt, centre (x, y)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-60, -140)
    p.quadTo(0, -100, 60, -140)
    p.lineTo(160, -90)
    p.lineTo(120, -20)
    p.lineTo(90, -40)
    p.lineTo(90, 140)
    p.lineTo(-90, 140)
    p.lineTo(-90, -40)
    p.lineTo(-120, -20)
    p.lineTo(-160, -90)
    p.close()
    c.drawPath(p, P(color, a))
    c.restore()


def smell_lines(c, x, y, t, a=1.0, color=SMOKE):
    for i in range(3):
        q = skia.Path()
        bx = x - 50 + i * 50
        q.moveTo(bx, y)
        for j in range(1, 6):
            q.lineTo(bx + 14 * math.sin(t * 2 + j + i), y - j * 24)
        c.drawPath(q, P(color, 0.6 * a, stroke=7))


def keys(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    c.drawCircle(0, 0, 34, P(GOLD, a, stroke=8))
    for k_, ang in ((0, 20), (1, -25)):
        c.save()
        c.rotate(ang)
        rrect(c, 26, -14, 150, 14, 6, P('#cfd6d9', a))
        c.drawCircle(40, 0, 26, P('#cfd6d9', a))
        c.drawCircle(40, 0, 9, P('#06171a', a))
        for j in range(3):
            c.drawRect(skia.Rect(100 + j * 16, 14, 108 + j * 16, 26), P('#cfd6d9', a))
        c.restore()
    c.restore()


def microwave(c, x, y, s=1.0, a=1.0, t=0.0, beep=0.0):
    """plain microwave, (x, y) = bottom centre; beep 0..1 flashes the display."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -230, -220, 230, 0, 18, P('#cfd6d9', a))
    rrect(c, -200, -190, 90, -30, 10, P('#1a2a30', a))
    c.drawRect(skia.Rect(-180, -170, 70, -50), P('#f2c94c', 0.12 * a))
    rrect(c, 120, -190, 200, -150, 6, P('#0b1c1f', a))
    c.drawRect(skia.Rect(130, -180, 190, -160), P(WARN if beep > 0 else '#2f4a4f', a * (0.5 + 0.5 * beep)))
    for j in range(3):
        c.drawCircle(160, -120 + j * 32, 10, P('#8a979b', a))
    c.restore()


def phone_msg(c, x, y, s, t, msg, k=1.0, a=1.0):
    """plain phone with one incoming message bubble (k = bubble pop)."""
    def scr(cc, x0, y0, x1, y1):
        cc.drawRect(skia.Rect(x0, y0, x1, y1), P('#0e1a22'))
        if k > 0:
            sc = back(clamp(k))
            cx = x0 + 40
            cy = y0 + 160
            cc.save()
            cc.translate(cx, cy)
            cc.scale(sc, sc)
            w = tw(msg, 34, 'black') + 50
            rrect(cc, 0, -36, w, 36, 22, P('#e9f3f5'))
            text(cc, msg, 25, 12, 34, 'black', '#0b1c1f', 1.0, align='left')
            cc.restore()
    phone(c, x, y, s, t, 1.0, a, screen=scr)


def dream_cloud(c, x, y, s, t, a=1.0, k=1.0):
    """a soft dream bubble full of floating, gently strange shapes (stars, spirals, floating stairs, a fish)."""
    if a <= 0 or k <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = s * lerp(0.6, 1.0, eout(k))
    c.scale(sc, sc)
    aa = a * clamp(k * 1.5)
    blobs = [(-180, 0, 150), (0, -60, 190), (180, 0, 150), (-90, 80, 130), (90, 80, 130)]
    for bx, by, r in blobs:
        c.drawCircle(bx, by, r + 14, P(DREAM, 0.25 * aa, blur=30))
    clip = skia.Path()
    for bx, by, r in blobs:
        clip.addCircle(bx, by, r)
    c.drawPath(clip, P('#1c1640', 0.9 * aa))
    c.save()
    c.clipPath(clip, doAntiAlias=True)
    rnd = random.Random(12)
    for i in range(16):
        sx_ = rnd.uniform(-300, 300) + 20 * math.sin(t * 0.6 + i)
        sy_ = rnd.uniform(-220, 180) + 16 * math.cos(t * 0.5 + i * 1.3)
        sparkle(c, sx_, sy_, rnd.uniform(8, 18), t + i, aa * 0.9, rnd.choice([GOLD, SKY, DREAM, '#ffb3d1']))
    # spiral
    p = skia.Path()
    for j in range(120):
        ang = j * 0.18 + t * 1.2
        r = j * 0.9
        px, py = -150 + math.cos(ang) * r, -20 + math.sin(ang) * r
        p.moveTo(px, py) if j == 0 else p.lineTo(px, py)
    c.drawPath(p, P('#ffb3d1', 0.8 * aa, stroke=5))
    # floating stairs
    for j in range(5):
        yy = 60 - j * 34 + 6 * math.sin(t + j)
        rrect(c, 40 + j * 36, yy, 100 + j * 36, yy + 22, 4, P(SKY, 0.85 * aa))
    # a fish drifting through the sky
    fx = 120 + 60 * math.sin(t * 0.5)
    fy = -110 + 10 * math.sin(t * 1.1)
    c.drawOval(skia.Rect(fx - 50, fy - 24, fx + 40, fy + 24), P(GOLD, aa))
    c.drawPath(skia.Path.Polygon([(fx - 46, fy), (fx - 86, fy - 26), (fx - 86, fy + 26)], True), P(GOLD, aa))
    c.drawCircle(fx + 20, fy - 6, 5, P('#1c1640', aa))
    # a clock floating sideways
    c.save()
    c.translate(-40, 120)
    c.rotate(20 * math.sin(t * 0.4))
    clock(c, 0, 0, 44, t * 0.8, 1.0, aa, '#e6eefc')
    c.restore()
    c.restore()
    c.restore()


def mini_dots(c, x, y, s, a=1.0):
    for i in range(3):
        c.drawCircle(x - 70 * s - i * 50 * s, y + 90 * s + i * 50 * s, (22 - i * 6) * s, P('#1c1640', 0.9 * a))
        c.drawCircle(x - 70 * s - i * 50 * s, y + 90 * s + i * 50 * s, (22 - i * 6) * s, P(DREAM, 0.6 * a, stroke=3))


def card(c, x0, y0, x1, y1, a=1.0, color=None, fill_='#04100f'):
    rrect(c, x0, y0, x1, y1, 24, P(fill_, 0.88 * a))
    rrect(c, x0, y0, x1, y1, 24, P(color or ACC, a, stroke=4))


# ---------------- schematic curves ----------------
def wd_f(d):
    """typical withdrawal intensity (schematic): starts in days 1-3, peaks in the first week, mostly gone by day 14."""
    p = 3.5
    if d <= 0:
        return 0.0
    return (d / p) ** 2 * math.exp(2 * (1 - d / p))


def sleep_f(d):
    """sleep trouble in one study (simplified): up on day 1, peak day 2, back to baseline by about day 12."""
    if d <= 0:
        return 0.0
    return (d / 2.0) ** 2 * math.exp(2 * (1 - d / 2.0))


def dream_f(d):
    """strange dreams in one study (simplified): start on day 2, peak around day 9, linger for weeks."""
    u = (d - 2) / 7.0
    if u <= 0:
        return 0.0
    return u ** 1.5 * math.exp(1.5 * (1 - u))


def curve(c, f, x0, y0, x1, y1, days, k=1.0, a=1.0, color=WARN, start=0.0, width=6):
    p = skia.Path()
    dk = lerp(start, days, clamp(k))
    d = start
    p.moveTo(x0 + d / days * (x1 - x0), y1 - f(d) * (y1 - y0))
    while d <= dk:
        p.lineTo(x0 + d / days * (x1 - x0), y1 - f(d) * (y1 - y0))
        d += days / 400.0
    c.drawPath(p, P(color, 0.25 * a, stroke=width * 2.4, blur=6))
    c.drawPath(p, P(color, a, stroke=width))


def axis(c, x0, x1, y, days, marks, a=1.0, hi=None):
    """x axis with labels at the given days: marks = [(day, label), ...]."""
    c.drawLine(x0, y, x1, y, P('#ffffff', 0.35 * a, stroke=3))
    for d, lab in marks:
        xx = x0 + d / days * (x1 - x0)
        c.drawLine(xx, y, xx, y + 12, P('#ffffff', 0.35 * a, stroke=2))
        text(c, lab, xx, y + 48, 28, 'black', INK if hi == d else DIM, a)


def note(c, s, x, y, a=1.0, align='right'):
    label(c, s, x, y, 26, DIM, a, align=align)


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):     # 2 days after you quit weed, your brain starts bouncing back
        bg(c, t, glow=(1180, 470), k=0.15 * (1 - ap(st, 1.6, 1.0)))
        no_leaf(c, 470, 480, 1.1, t, k=clamp((st - 0.5) / 0.8), a=1.0 - 0.5 * ap(st, 2.2, 0.8))
        c.save()
        cam(c, 1300, 470, lerp(1.0, 1.1, eio(clamp(st / 4.0))))
        g = ss(1.0, 3.6, st)
        brain(c, 1300, 470, 620, t, glow=lerp(0.1, 0.9, g), sparks=g, a=ap(st, 0.6, 0.6))
        c.restore()
        tag(c, '2 DAYS LATER', 1300, 800, 52, ap(st, 1.4), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # the rest of the first week? another story
        bg(c, t, k=0.35)
        x0, y0, x1, y1 = 260, 300, 1660, 740
        axis(c, x0, x1, y1, 14, [(1, 'DAY 1'), (7, 'DAY 7'), (14, 'DAY 14')], ap(st, 0))
        curve(c, wd_f, x0, y0, x1, y1, 14, k=clamp(st / 2.2) * 0.5, a=ap(st, 0), color=WARN)
        label(c, 'HOW YOU FEEL', x0, y0 - 20, 34, DIM, ap(st, 0.1), align='left')
        stamp_(c, 'ANOTHER STORY', 1240, 330, st - 1.4, 80, WARN, -5)
        vignette(c, 0.5)

    def Cc(c, t, st):    # which day is hardest? what comes back?
        bg(c, t)
        cur = lerp(0, 7, eio(clamp(st / 2.4)))
        timeline(c, 200, 1720, 380, TAGS, cur, ap(st, 0), size=26)
        title(c, 'WHICH DAY IS HARDEST?', 960, 640, 104, INK, ap(st, 0.6))
        title(c, 'WHAT COMES BACK?', 960, 790, 80, ACC, ap(st, 1.6))
        q = ap(st, 1.0)
        for i in range(8):
            x = 200 + i * (1520 / 7)
            c.drawCircle(x, 380, 30 + 3 * math.sin(t * 4 + i), P(WARN, 0.45 * q, stroke=4))
        vignette(c, 0.5)

    def D(c, t, st):     # one strange symptom shows up at night, and lingers
        night(c, t)
        moon(c, 1660, 200, 60)
        sleeper(c, 600, 840, 1.15, t)
        dream_cloud(c, 1180, 430, 0.95, t, 1.0, ap(st, 0.5, 0.9))
        mini_dots(c, 1180, 430, 0.95, ap(st, 0.3))
        tag(c, 'AT NIGHT', 380, 230, 54, ap(st, 0.8), DREAM)
        vignette(c, 0.5)

    def E(c, t, st):     # this month, the WHO's cancer agency weighed in
        bg(c, t, glow=(960, 430))
        c.save()
        cam(c, 960, 480, lerp(1.04, 1.0, eout(clamp(st / 3))))
        k = ap(st, 0.1, 0.5)
        rrect(c, 560, 190, 1360, 800, 22, P('#eef3f4', k))
        c.drawRect(skia.Rect(560, 190, 1360, 270), P(SKY, k))
        text(c, 'WHO CANCER AGENCY (IARC)', 960, 245, 40, 'black', '#06171a', k)
        text(c, 'DECEMBER 2026', 960, 340, 38, 'black', '#4a5a60', k)
        text(c, 'CANNABIS SMOKING', 960, 440, 64, 'anton', '#06171a', k)
        for j in range(5):
            w = 560 if j % 2 == 0 else 470
            rrect(c, 960 - w / 2, 500 + j * 52, 960 + w / 2, 520 + j * 52, 8, P('#b9c4c8', k * ap(st, 0.6 + j * 0.15)))
        c.restore()
        if not THUMB:
            stamp(c, 'NEW REVIEW', 1340, 760, st - 1.8, 70, WARN, -8)
        vignette(c, 0.5)

    def F(c, t, st):     # title
        bg(c, t, glow=(960, 420))
        no_leaf(c, 960, 520, 1.3, t, k=1.0, a=0.22 * ap(st, 0, 0.6))
        k = ap(st, 0.1, 0.5)
        rrect(c, 340, 280, 1580, 650, 30, P('#04100f', 0.65 * k))
        title(c, 'WHAT HAPPENS WHEN YOU QUIT', 960, 375, 74, INK, k)
        sc_ = lerp(1.25, 1.0, eout(clamp((st - 0.35) / 0.35)))
        c.save()
        c.translate(960, 590)
        c.scale(sc_, sc_)
        title(c, 'WEED', 0, 0, 190, ACC, ap(st, 0.35, 0.3))
        c.restore()
        label(c, 'DAY BY DAY', 960, 760, 46, DIM, ap(st, 0.9))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C1: DAY 1 =======================
def scene_c1(C):
    def A(c, t, st):     # within a day or 2, withdrawal can start
        bg(c, t, k=0.3)
        day_card(c, 'DAY 1', 620, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        clock(c, 1340, 420, 150, t * 2.5, 1.0, ap(st, 1.4))
        tag(c, 'WITHIN A DAY OR 2', 1340, 700, 50, ap(st, 2.0), WARN)
        vignette(c, 0.5)

    def B(c, t, st):     # restless, edgy, easily annoyed
        room_bg(c, t, 0.35)
        window(c, 1300, 200, 1660, 500, ('#3a3f5a', '#c98a5a'))
        u = (st * 0.32) % 2.0
        x = lerp(300, 1100, u) if u < 1 else lerp(1100, 300, u - 1)
        person(c, x, 830, 340, pose=pose_walk(t * 1.3), flip=u >= 1)
        c.drawCircle(x, 640, 150 + 10 * math.sin(t * 6), P(WARN, 0.12, blur=40))
        for i, lab in enumerate(('RESTLESS', 'EDGY', 'EASILY ANNOYED')):
            tag(c, lab, 1480, 620 + i * 90, 44, ap(t, C.L(1) + 0.1 + i * 0.8), WARN)
        vignette(c, 0.55)

    def Cc(c, t, st):    # wait. withdrawal? from weed?
        bg(c, t, k=0.2)
        leaf(c, 520, 520, 1.1, ap(st, 0.0))
        sc_ = lerp(1.3, 1.0, ap(st, 0.1, 0.3))
        c.save()
        c.translate(1180, 480)
        c.scale(sc_, sc_)
        title(c, 'WITHDRAWAL?', 0, 0, 140, INK, ap(st, 0.1))
        c.restore()
        title(c, 'FROM WEED?', 1180, 660, 90, GOLD, ap(st, 0.8))
        vignette(c, 0.5)

    def D(c, t, st):     # among regular users, how many get withdrawal? guess. / about half / it's common
        bg(c, t)
        k_lit = clamp((t - C.L(5) - 0.1) / 1.4)
        people(c, 960, 480, 20, 5, 47, k=k_lit, color=WARN, s=2.6, gapx=74, gapy=92)
        if t < C.L(5) - 0.1:
            title(c, 'HOW MANY GET WITHDRAWAL?', 960, 190, 84, INK, ap(st, 0.3))
            label(c, 'PEOPLE WHO USE CANNABIS REGULARLY', 960, 800, 38, DIM, ap(st, 0.9))
            if t > C.L(4) - 0.15:
                s4 = t - C.L(4)
                sc_ = lerp(1.6, 1.0, ap(s4, 0, 0.25))
                c.save()
                c.translate(960, 460)
                c.scale(sc_, sc_)
                rrect(c, -230, -120, 230, 50, 26, P('#04100f', 0.85 * ap(s4, 0, 0.2)))
                title(c, 'GUESS.', 0, 0, 130, GOLD, ap(s4, 0, 0.2))
                c.restore()
        else:
            s5 = t - C.L(5)
            if t < C.L(6) - 0.1:
                title(c, 'ABOUT HALF', 960, 200, 120, WARN, ap(s5, 0.0, 0.25))
            label(c, '47% OF REGULAR USERS, IN A REVIEW OF STUDIES', 960, 800, 38, DIM, ap(s5, 0.6))
            if t > C.L(6) - 0.1:
                s6 = t - C.L(6)
                tag(c, 'IT\'S NOT IN YOUR HEAD', 560, 190, 46, ap(s6, 0.1), SMOKE)
                tag(c, 'IT\'S COMMON', 1050, 190, 46, ap(s6, 1.4), ACC)
        vignette(c, 0.45)

    def E(c, t, st):     # cravings at your usual times, in your usual places
        bg(c, t, k=0.4)
        craving(c, 160, 330, 1760, 760, t, k=clamp(st / 2.6), waves=4, decay=0.95)
        clock(c, 520, 230, 80, t * 0.3, 1.0, ap(st, 0.4))
        tag(c, 'USUAL TIMES', 760, 240, 44, ap(st, 0.6), WARN)
        couch(c, 1060, 290, 0.4, ap(st, 1.6))
        tag(c, 'USUAL PLACES', 1380, 240, 44, ap(st, 1.8), WARN)
        vignette(c, 0.5)

    def F(c, t, st):     # evening comes, your hands don't know what to do
        room_bg(c, t, 0.45, 0.3)
        window(c, 1280, 180, 1660, 480, ('#1d2340', '#c9744a'), moon_=False)
        c.save()
        cam(c, 760, 620, lerp(1.0, 1.1, eio(clamp(st / 3.2))))
        sofa_person(c, 760, 830, t, fidget=ap(st, 0.3))
        c.restore()
        tag(c, 'EVENING', 1470, 620, 50, ap(st, 0.4), GOLD)
        vignette(c, 0.55)

    def G(c, t, st):     # inside your brain, something is already changing
        bg(c, t, glow=(960, 460))
        c.save()
        cam(c, 960, 470, lerp(1.0, 1.15, eio(clamp(st / 3))))
        brain(c, 960, 470, 700, t, glow=lerp(0.2, 0.7, ss(0.4, 2.6, st)), sparks=ss(0.6, 2.6, st))
        c.restore()
        title(c, 'ALREADY CHANGING', 960, 830, 84, ACC, ap(st, 0.8))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(7), E), (C.cut(8), F), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C2: DAY 2 =======================
def scene_c2(C):
    def A(c, t, st):     # by day 2, your brain is already bouncing back
        bg(c, t, glow=(1240, 470))
        day_card(c, 'DAY 2', 560, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        g = ss(1.4, 3.6, st)
        brain(c, 1300, 470, 560, t, glow=lerp(0.15, 0.85, g), sparks=g, a=ap(st, 1.3))
        arrow(c, 1300, 760, 90 * ap(st, 2.2) + 1, ap(st, 2.2), ACC, 60, up=True)
        vignette(c, 0.5)

    def B(c, t, st):     # THC latches onto receptors
        bg(c, t)
        receptor_row(c, 260, 1660, 620, t, n=10, present=1.0, dock=clamp((st - 0.6) / 2.2))
        tag(c, 'RECEPTORS', 960, 780, 46, ap(st, 0.2), REC)
        molecule(c, 300, 260, 26, ap(st, 0.3))
        label(c, 'THC', 350, 272, 40, THC, ap(st, 0.3), align='left')
        label(c, 'BRAIN CELL (SIMPLIFIED)', 1660, 860, 28, DIM, ap(st, 0.6), align='right')
        vignette(c, 0.5)

    def Cc(c, t, st):    # use it every day and your brain pulls some back
        bg(c, t, k=0.15)
        pres = lerp(1.0, 0.85, ss(0.8, 2.6, st))
        receptor_row(c, 260, 1660, 620, t, n=10, present=pres, dock=1.0)
        tag(c, 'EVERY DAY', 960, 230, 52, ap(st, 0.1), WARN)
        label(c, 'SOME RECEPTORS PULL BACK', 960, 800, 40, INK, ap(st, 1.4))
        vignette(c, 0.5)

    def D(c, t, st):     # brain-scan study: daily users about 15% fewer
        bg(c, t)
        rows = [('PEOPLE WHO DON\'T USE', 1.0, '', REC), ('DAILY USERS', 0.85, 'ABOUT 15% FEWER', WARN)]
        compare(c, 360, 420, 1200, rows, k=clamp((st - 0.4) / 1.6), gap=200)
        title(c, 'BRAIN RECEPTORS', 960, 230, 80, INK, ap(st, 0.1))
        tag(c, 'A SMALL BRAIN-SCAN STUDY', 960, 790, 40, ap(st, 0.8), SKY)
        vignette(c, 0.5)

    def E(c, t, st):     # then they stopped / after just 2 days, coming back
        bg(c, t, glow=(960, 520))
        pres = 0.85 if t < C.L(5) else lerp(0.85, 0.97, ss(C.L(5) + 0.4, C.L(5) + 2.6, t))
        receptor_row(c, 260, 1660, 640, t, n=10, present=pres, dock=0.0, lit=ap(t, C.L(5) + 0.4))
        if t < C.L(5) - 0.1:
            no_leaf(c, 960, 330, 0.75, t, k=clamp((st - 0.2) / 0.6))
            stamp_(c, 'STOPPED', 1350, 330, st - 0.4, 80, ACC, -6)
        else:
            s5 = t - C.L(5)
            title(c, 'AFTER JUST 2 DAYS', 900, 340, 96, INK, ap(s5, 0.0))
            label(c, 'ALREADY COMING BACK', 900, 415, 44, ACC, ap(s5, 0.8))
            for i in range(4):
                x = 420 + i * 360
                arrow(c, x, 470, 60 * ap(s5, 1.0 + i * 0.15) + 1, ap(s5, 1.0 + i * 0.15), ACC, 44, up=True)
        vignette(c, 0.5)

    def F(c, t, st):     # that's fast. not stuck this way.
        bg(c, t, glow=(700, 470))
        brain(c, 700, 470, 600, t, glow=0.8, sparks=0.8)
        k = ap(st, 0.1, 0.25)
        title(c, 'THAT\'S FAST', 1380, 430, 110, ACC, k)
        stamp_(c, 'NOT STUCK', 1380, 640, st - 1.1, 80, GOLD, -4)
        vignette(c, 0.5)

    def G(c, t, st):     # sleep trouble peaked around day 2 (one study)
        night(c, t)
        x0, y0, x1, y1 = 260, 300, 1660, 740
        axis(c, x0, x1, y1, 14, [(1, 'DAY 1'), (2, 'DAY 2'), (7, 'DAY 7'), (12, 'DAY 12')], ap(st, 0), hi=2)
        curve(c, sleep_f, x0, y0, x1, y1, 14, k=clamp((st - 0.3) / 1.6) * 0.3, a=ap(st, 0), color=SKY)
        label(c, 'TROUBLE SLEEPING', x0, y0 - 90, 34, INK, ap(st, 0.1), align='left')
        xp = x0 + 2 / 14 * (x1 - x0)
        pk = ap(st, 1.6)
        c.drawCircle(xp, y0, 20 + 4 * math.sin(t * 6), P(SKY, pk, stroke=5))
        if not THUMB:
            text(c, 'PEAK', xp + 40, y0 - 20, 60, 'anton', SKY, pk, align='left')
        note(c, 'ONE STUDY, SIMPLIFIED', x1, y0 - 30, ap(st, 0.4))
        vignette(c, 0.5)

    def Hh(c, t, st):     # you stare at the ceiling, wide awake
        night(c, t)
        moon(c, 1600, 200, 56)
        c.save()
        cam(c, 700, 640, lerp(1.0, 1.1, eio(clamp(st / 2.2))))
        bed(c, 680, 840, 1.25)
        person(c, 680 + 80, 840 - 215, 410, rot=-90, pose=dict(larm=-20, larm2=-40, rarm=0, rarm2=0))
        rrect(c, 680 - 120, 840 - 270, 680 + 375, 840 - 140, 32, P('#4a72a0'))
        c.restore()
        clock(c, 1300, 420, 110, t * 1.5, 1.0, ap(st, 0.3))
        tag(c, 'WIDE AWAKE', 1300, 650, 50, ap(st, 0.6), SKY)
        vignette(c, 0.55)

    def I(c, t, st):     # the next few days are usually the hardest
        bg(c, t, k=0.4)
        timeline(c, 200, 1720, 420, TAGS, 1.0, ap(st, 0), size=26)
        for i in (2, 3):
            x = 200 + i * (1520 / 7)
            c.drawCircle(x, 420, 34 + 5 * math.sin(t * 5 + i), P(WARN, 0.9 * ap(st, 0.4), stroke=6))
        title(c, 'THE HARDEST DAYS', 960, 700, 100, WARN, ap(st, 0.6))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C3: DAY 3 =======================
def scene_c3(C):
    def A(c, t, st):     # day 3: for many people, the peak
        bg(c, t, k=0.5)
        day_card(c, 'DAY 3', 700, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        c.drawCircle(700, 470, 260 + 8 * math.sin(t * 5), P(WARN, 0.8 * ap(st, 1.6), stroke=8))
        stamp_(c, 'THE PEAK', 1360, 500, st - 2.2, 110, WARN, -6)
        label(c, 'FOR MANY PEOPLE', 1360, 640, 40, INK, ap(st, 2.6))
        vignette(c, 0.5)

    def B(c, t, st):     # irritable, anxious, a short fuse
        bg(c, t, k=0.5)
        if THUMB:
            bg(c, t, glow=(960, 470), k=0.9)
            head(c, 940, 560, 1.75, t, buzz=1.0, warm=0.7)
            return
        head(c, 640, 500, 1.2, t, buzz=ap(st, 0.2), warm=0.5)
        for i, lab in enumerate(('IRRITABLE', 'ANXIOUS', 'A SHORT FUSE')):
            tag(c, lab, 1380, 330 + i * 130, 50, ap(st, 0.3 + i * 0.7), WARN)
        u = clamp((st - 2.0) / 1.2)
        fx0, fx1 = 1180, 1580
        c.drawLine(fx0, 760, fx1, 760, P('#cfc6b8', 0.8 * ap(st, 1.8), stroke=6))
        xe = lerp(fx1, fx0 + 60, u)
        if st > 2.0:
            c.drawLine(xe, 760, fx1, 760, P('#2a2a2a', 1.0, stroke=8))
            c.drawCircle(xe, 760, 16 + 4 * math.sin(t * 30), P(GOLD, 0.9))
            c.drawCircle(xe, 760, 34, P(WARN, 0.4, blur=12))
        vignette(c, 0.5)

    def Cc(c, t, st):    # the microwave beeps, and it feels personal
        room_bg(c, t, 0.3)
        rrect(c, 900, 560, 1700, 600, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(930, 600, 1670, 820), P('#13232a'))
        beep = 1.0 if (st > 0.5 and (st * 4) % 1 < 0.5 and st < 2.2) else 0.0
        microwave(c, 1300, 560, 1.0, 1.0, t, beep)
        if st > 0.5:
            bubble(c, 1450, 250, 260, 100, ap(st, 0.5, 0.2), WARN, -1, 'BEEP!', '#ffffff', 52)
        jolt = 14 * math.sin(clamp((st - 0.6) / 0.4) * math.pi) if st > 0.6 else 0.0
        person(c, 600 + jolt, 830, 360, pose=dict(larm=40, larm2=60, rarm=-40, rarm2=-60) if st > 0.6 else None)
        c.drawCircle(600, 640, 170, P(WARN, 0.2 * ap(st, 0.7), blur=50))
        stamp_(c, 'PERSONAL', 600, 330, st - 1.4, 70, WARN, -6)
        vignette(c, 0.55)

    def D(c, t, st):     # usually peaks somewhere in the first week
        bg(c, t, k=0.35)
        x0, y0, x1, y1 = 260, 280, 1660, 740
        xa, xb = x0 + 2 / 14 * (x1 - x0), x0 + 6 / 14 * (x1 - x0)
        c.drawRect(skia.Rect(xa, y0 - 20, xb, y1), P(WARN, 0.12 * ap(st, 1.4)))
        axis(c, x0, x1, y1, 14, [(1, 'DAY 1'), (3, 'DAY 3'), (7, 'DAY 7'), (14, 'DAY 14')], ap(st, 0), hi=3)
        curve(c, wd_f, x0, y0, x1, y1, 14, k=clamp((st - 0.2) / 2.2) * 0.5, a=ap(st, 0), color=WARN)
        label(c, 'PEAK: FIRST WEEK', (xa + xb) / 2, y0 - 40, 40, WARN, ap(st, 1.6))
        note(c, 'TYPICAL PATTERN', x1, y0 - 40, ap(st, 0.4))
        vignette(c, 0.5)

    def E(c, t, st):     # how rough? compared with quitting cigarettes / about as hard
        bg(c, t)
        no_leaf(c, 330, 380, 0.55, t, k=1.0, a=ap(st, 0.1))
        cig(c, 330, 640, 300, -10, a=ap(st, 0.4))
        cross(c, 330, 640, 120, clamp((st - 0.6) / 0.6), WARN, ap(st, 0.4), width=14)
        f1 = 0.78 * ap(st, 0.9, 1.0)
        f2 = 0.8 * ap(st, 1.2, 1.0)
        meter(c, 620, 420, 1000, f1, 'QUITTING CANNABIS', '', WARN, ap(st, 0.6), h=60)
        meter(c, 620, 660, 1000, f2, 'QUITTING TOBACCO', '', SMOKE, ap(st, 0.8), h=60)
        label(c, 'HOW HARD WITHDRAWAL FELT (SIMPLIFIED)', 1620, 820, 28, DIM, ap(st, 1.0), align='right')
        if t > C.L(5) - 0.1:
            title(c, 'ABOUT AS HARD', 1120, 330, 84, GOLD, ap(t, C.L(5)))
        else:
            title(c, 'HOW ROUGH IS IT?', 1120, 330, 84, INK, ap(st, 0.2))
        vignette(c, 0.5)

    def F(c, t, st):     # that's real. go easy on yourself
        bg(c, t, glow=(760, 520))
        c.drawCircle(760, 600, 230 + 10 * math.sin(t * 1.4), P(ACC, 0.16, blur=60))
        chair_person(c, 760, 830, 340, t, pose=pose_breathe(t))
        title(c, 'THAT\'S REAL', 1380, 430, 90, INK, ap(st, 0.1))
        title(c, 'GO EASY ON YOURSELF', 1380, 560, 64, ACC, ap(st, 0.9))
        vignette(c, 0.5)

    def G(c, t, st):     # uncomfortable, but not life-threatening
        bg(c, t)
        k1, k2 = ap(st, 0.3), ap(st, 1.4)
        card(c, 260, 300, 900, 700, k1, WARN)
        title(c, 'UNCOMFORTABLE', 580, 470, 76, INK, k1)
        check(c, 580, 590, 90, clamp((st - 0.8) / 0.5), WARN, k1)
        card(c, 1020, 300, 1660, 700, k2, SMOKE)
        title(c, 'LIFE-THREATENING', 1340, 470, 70, DIM, k2)
        cross(c, 1340, 600, 70, clamp((st - 1.8) / 0.6), ACC, k2, width=12)
        label(c, 'CANNABIS WITHDRAWAL', 960, 230, 40, DIM, ap(st, 0.1))
        vignette(c, 0.5)

    def Hh(c, t, st):     # it doesn't last
        bg(c, t, glow=(960, 520))
        x0, y0, x1, y1 = 260, 300, 1660, 740
        axis(c, x0, x1, y1, 14, [(1, 'DAY 1'), (7, 'DAY 7'), (14, 'DAY 14')], 1.0)
        curve(c, wd_f, x0, y0, x1, y1, 14, k=0.25, color=WARN)
        c.save()
        c.clipRect(skia.Rect(x0 + 3.5 / 14 * (x1 - x0), 0, lerp(x0 + 3.5 / 14 * (x1 - x0), x1, ap(st, 0.1, 1.0)), H))
        curve(c, wd_f, x0, y0, x1, y1, 14, k=1.0, color=ACC, width=8)
        c.restore()
        title(c, 'IT DOESN\'T LAST', 1180, 300, 90, ACC, ap(st, 0.2))
        vignette(c, 0.5)

    def I(c, t, st):     # tomorrow, a craving puts you to the test
        bg(c, t, k=0.4, glow=(700, 470))
        sh = 6 * math.sin(t * 40) * (1 if (st * 1.5) % 1 < 0.35 else 0)
        phone(c, 700 + sh, 480, 1.2, t, 1.0, 1.0)
        for i in range(3):
            ph = (t * 1.2 + i / 3) % 1.0
            c.drawCircle(700, 480, 160 + ph * 180, P(WARN, 0.6 * (1 - ph), stroke=5))
        title(c, 'TOMORROW', 1360, 430, 110, INK, ap(st, 0.2))
        label(c, 'A CRAVING PUTS YOU TO THE TEST', 1360, 520, 38, WARN, ap(st, 0.7))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C4: DAY 4 =======================
def scene_c4(C):
    def A(c, t, st):     # day 4, friday night, a friend texts: come over
        room_bg(c, t, 0.1, 0.7)
        window(c, 1300, 180, 1680, 500, ('#0b1430', '#1d2a50'), moon_=True)
        c.save()
        cam(c, 760, 480, lerp(1.0, 1.08, eio(clamp(st / 3.4))))
        phone(c, 700, 500, 1.25, t, 1.0, 1.0)
        kb = back(clamp((st - 2.0) / 0.35))
        if kb > 0:
            c.save()
            c.translate(930, 300)
            c.scale(kb, kb)
            bubble(c, 0, 0, 360, 110, clamp(kb), '#e9f3f5', -1, 'COME OVER?', '#0b1c1f', 50)
            c.restore()
        c.restore()
        tag(c, 'DAY 4', 1490, 640, 56, ap(st, 1.3), ACC)
        tag(c, 'FRIDAY NIGHT', 1490, 760, 50, ap(st, 1.8), GOLD)
        vignette(c, 0.55)

    def B(c, t, st):     # you know what's there
        night(c, t)
        c.drawRect(skia.Rect(0, 820, W, H), P('#050a12'))
        c.save()
        cam(c, 960, 600, lerp(1.0, 1.12, eio(clamp(st / 1.6))))
        house(c, 960, 820, 1.1, 1.0, t, haze=1.0)
        c.restore()
        vignette(c, 0.6)

    def Cc(c, t, st):    # the craving hits. what do you do?
        bg(c, t, k=0.6)
        craving(c, 160, 300, 1760, 780, t, k=clamp(st / 1.6), waves=3, decay=1.0)
        sc_ = lerp(1.3, 1.0, ap(st, 0.6, 0.3))
        c.save()
        c.translate(960, 520)
        c.scale(sc_, sc_)
        rrect(c, -520, -130, 520, 110, 30, P('#04100f', 0.85 * ap(st, 0.6)))
        title(c, 'WHAT DO YOU DO?', 0, 30, 120, INK, ap(st, 0.6))
        c.restore()
        vignette(c, 0.55)

    def D(c, t, st):     # a craving feels endless, but doesn't last long
        bg(c, t, k=0.3)
        x0, y0, x1, y1 = 260, 360, 1500, 760
        u = clamp((st - 0.3) / 3.2)
        p = skia.Path()
        xx = x0
        first = True
        while xx <= lerp(x0, x1, u):
            v = (xx - x0) / (x1 - x0)
            yv = math.sin(math.pi * clamp(v / 0.8)) ** 1.4 if v < 0.8 else 0.0
            yy = y1 - yv * (y1 - y0)
            p.moveTo(xx, yy) if first else p.lineTo(xx, yy)
            first = False
            xx += 3
        c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.3, stroke=3))
        c.drawPath(p, P(WARN, 0.3, stroke=14, blur=6))
        c.drawPath(p, P(mix(WARN, ACC, ss(0.5, 0.9, u)), 1.0, stroke=6))
        label(c, 'A CRAVING', x0, y0 - 30, 38, INK, ap(st, 0.1), align='left')
        clock(c, 1700, 700, 100, t * 1.2, 1.0, ap(st, 0.4))
        title(c, 'IT PASSES', 1560, 480, 90, ACC, ap(st, 2.8))
        vignette(c, 0.5)

    def move_i(c, x, y, t, a):
        house(c, x - 60, y + 130, 0.4, a, t, haze=0.6)
        harrow(c, x + 20, x + 160, y + 60, a, ACC, 9)
        person(c, x + 120 + 10 * math.sin(t * 2), y + 150, 150, pose=pose_walk(t), alpha=a)

    def distract_i(c, x, y, t, a):
        person(c, x - 70, y + 150, 170, pose=pose_walk(t), alpha=a)
        phone(c, x + 90, y + 40, 0.42, t, 1.0, a)

    def tell_i(c, x, y, t, a):
        person(c, x - 80, y + 150, 160, alpha=a)
        person(c, x + 80, y + 150, 160, alpha=a, flip=True, body='#9fb0b6')
        bubble(c, x - 30, y - 70, 150, 64, a, '#e9f3f5', -1, 'I QUIT', '#0b1c1f', 26)

    def E(c, t, st):     # move away / distract / tell people
        bg(c, t)
        option_card(c, 400, 470, 460, 600, 'MOVE AWAY', 'FROM THE TRIGGER', ap(t, C.L(4) - 0.05, 0.4), icon=move_i, t=t)
        option_card(c, 960, 470, 460, 600, 'DISTRACT YOURSELF', 'WALK, SHOWER, CALL SOMEONE', ap(t, C.L(5) - 0.05, 0.4), icon=distract_i, t=t)
        option_card(c, 1520, 470, 460, 600, 'TELL PEOPLE', 'YOU\'RE QUITTING', ap(t, C.L(6) - 0.05, 0.4), icon=tell_i, t=t)
        vignette(c, 0.45)

    def F(c, t, st):     # clear out your stash and gear
        room_bg(c, t, 0.1)
        rrect(c, 300, 600, 1000, 640, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(330, 640, 970, 820), P('#13232a'))
        box(c, 1400, 820, 1.2, 1.0)
        u1 = eio(clamp((st - 0.3) / 0.9))
        u2 = eio(clamp((st - 0.9) / 0.9))
        jx, jy = lerp(520, 1380, u1), lerp(600, 640, u1) - 160 * math.sin(math.pi * u1)
        lx, ly = lerp(800, 1440, u2), lerp(600, 650, u2) - 140 * math.sin(math.pi * u2)
        if u1 < 0.98:
            jar(c, jx, jy, 0.9)
        if u2 < 0.98:
            lighter(c, lx, ly, 0.9)
        check(c, 1400, 470, 120, clamp((st - 1.9) / 0.5), ACC)
        title(c, 'CLEAR IT OUT', 650, 330, 96, ACC, ap(st, 0.2))
        vignette(c, 0.5)

    def G(c, t, st):     # past halfway; the strangest change is still coming, while you sleep
        bg(c, t)
        timeline(c, 200, 1720, 360, TAGS, lerp(2.5, 3.5, ap(st, 0.2, 1.0)), 1.0, size=26)
        x9 = 200 + 5 * (1520 / 7)
        title(c, 'PAST HALFWAY', 960, 210, 90, INK, ap(st, 0.2))
        k = ap(t, C.L(8) + 1.8)
        c.drawCircle(x9, 360, 36 + 5 * math.sin(t * 5), P(DREAM, 0.9 * k, stroke=6))
        moon(c, x9, 560, 60, k)
        title(c, 'STILL COMING', 760, 640, 90, DREAM, k)
        label(c, 'WHILE YOU SLEEP', 760, 720, 44, INK, ap(t, C.L(8) + 2.8))
        for i in range(5):
            sparkle(c, x9 - 140 + i * 70, 690 + 20 * math.sin(t + i), 12, t + i, k * 0.8, DREAM)
        vignette(c, 0.5)

    def Hh(c, t, st):     # but first, your head starts to clear
        bg(c, t, glow=(900, 470))
        head(c, 900, 500, 1.2, t, fog=1 - ss(0.2, 1.8, st), brain_glow=lerp(0.2, 0.6, ss(0.2, 1.8, st)))
        title(c, 'BUT FIRST', 1480, 440, 80, INK, ap(st, 0.1))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C5: WEEK 1 =======================
def scene_c5(C):
    def A(c, t, st):     # 1 week in, your thinking can start to clear
        bg(c, t, glow=(1300, 470))
        day_card(c, 'WEEK 1', 560, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        head(c, 1320, 500, 1.1, t, fog=1 - ss(1.4, 3.6, st), brain_glow=lerp(0.2, 0.7, ss(1.4, 3.6, st)), a=ap(st, 1.2))
        vignette(c, 0.5)

    def B(c, t, st):     # where did you put your keys? you might remember
        room_bg(c, t, 0.1)
        rrect(c, 700, 600, 1220, 640, 8, P('#3a4a50'))
        c.drawRect(skia.Rect(730, 640, 1190, 820), P('#13232a'))
        keys(c, 1040, 560, 0.9, 1.0, -10)
        if st < 1.4:
            title(c, '?', 1040, 400, 160, GOLD, ap(st, 0.1))
        else:
            check(c, 1040, 360, 120, clamp((st - 1.5) / 0.5), ACC)
            for i in range(3):
                sparkle(c, 960 + i * 90, 500 - (i % 2) * 40, 16, t + i, ap(st, 1.5), GOLD)
        person(c, 470, 830, 350, pose=POSE_REACH if st > 1.5 else None)
        vignette(c, 0.5)

    def Cc(c, t, st):    # a big review of young people who used cannabis often
        bg(c, t)
        for i in range(14):
            k = ap(st, 0.1 + i * 0.07)
            ang = -35 + i * 5.4
            c.save()
            c.translate(560, 760)
            c.rotate(ang)
            rrect(c, -80, -420, 80, -200, 10, P('#eef3f4', 0.95 * k))
            for j in range(4):
                c.drawLine(-56, -390 + j * 30, 56, -390 + j * 30, P('#9fb0b6', k, stroke=6))
            c.restore()
        title(c, 'A BIG REVIEW', 1320, 400, 100, INK, ap(st, 0.3))
        label(c, 'YOUNG PEOPLE WHO USED OFTEN', 1320, 490, 40, DIM, ap(st, 0.8))
        people(c, 1320, 640, 8, 2, 16, k=ap(st, 1.2, 1.0), color=SKY, s=2.4)
        vignette(c, 0.5)

    def D(c, t, st):     # after more than 3 days without it, the thinking gap was very small
        bg(c, t)
        rows = [('THINKING GAP WHILE USING', 0.42, 'SMALL', WARN), ('AFTER 3+ DAYS WITHOUT IT', 0.1, 'VERY SMALL', ACC)]
        compare(c, 420, 420, 1080, rows, k=clamp((st - 0.6) / 1.8), gap=210)
        title(c, 'MORE THAN 3 DAYS OFF', 960, 250, 84, INK, ap(st, 0.1))
        note(c, 'NOT TO SCALE', 1500, 760, ap(st, 0.8))
        vignette(c, 0.5)

    def E(c, t, st):     # a study in Boston asked young users to stop completely
        bg(c, t)
        px, py = 560, 470
        k = ap(st, 0.1)
        c.drawCircle(px, py - 60, 90, P(SKY, k))
        c.drawPath(skia.Path.Polygon([(px - 70, py - 10), (px + 70, py - 10), (px, py + 120)], True), P(SKY, k))
        c.drawCircle(px, py - 60, 38, P('#04100f', k))
        label(c, 'A STUDY IN BOSTON', px, 700, 44, INK, ap(st, 0.3))
        people(c, 1300, 420, 8, 3, 0, k=1.0, s=2.8, a=ap(st, 0.6))
        no_leaf(c, 1300, 720, 0.4, t, k=clamp((st - 1.4) / 0.6), a=ap(st, 1.2))
        tag(c, 'STOPPED COMPLETELY', 1300, 860, 40, ap(st, 2.0), ACC)
        vignette(c, 0.5)

    def F(c, t, st):     # memory got better, learning got easier
        bg(c, t, glow=(1300, 470))
        meter(c, 260, 420, 820, lerp(0.35, 0.8, ss(0.4, 2.2, st)), 'MEMORY', '', ACC, ap(st, 0.1), h=64)
        meter(c, 260, 640, 820, lerp(0.35, 0.75, ss(1.6, 3.0, t - C.L(5))), 'LEARNING NEW THINGS', '', ACC, ap(st, 1.4), h=64)
        arrow(c, 1150, 380, 110, ap(st, 1.0), ACC, 60, up=True)
        arrow(c, 1150, 600, 110, ap(st, 2.2), ACC, 60, up=True)
        brain(c, 1520, 520, 420, t, glow=0.7, sparks=0.6, a=ap(st, 0.3))
        vignette(c, 0.5)

    def G(c, t, st):     # most of that came in the very first week
        bg(c, t)
        vals = [0.62, 0.7, 0.74, 0.76]
        for i, v in enumerate(vals):
            k = ap(st, 0.2 + i * 0.2)
            x = 330 + i * 230
            hh = 420 * v * k
            colr = ACC if i == 0 else mix(ACC, '#3b4c52', 0.55)
            rrect(c, x - 80, 800 - hh, x + 80, 800, 14, P(colr, k))
            label(c, 'WEEK %d' % (i + 1), x, 850, 32, INK if i == 0 else DIM, k)
        title(c, 'MOST OF IT:', 1400, 480, 80, INK, ap(st, 0.8))
        title(c, 'WEEK 1', 1400, 620, 130, ACC, ap(st, 1.1))
        note(c, 'MEMORY GAINS, SIMPLIFIED', 1000, 360, ap(st, 0.6))
        vignette(c, 0.5)

    def Hh(c, t, st):     # attention stayed about the same
        bg(c, t)
        meter(c, 360, 470, 1200, 0.55, 'ATTENTION', '', SKY, ap(st, 0.1), h=64)
        for xx in range(360, 1560, 30):
            c.drawLine(xx, 560, xx + 16, 560, P(INK, 0.3 * ap(st, 0.5), stroke=3))
        title(c, 'ABOUT THE SAME', 960, 330, 90, INK, ap(st, 0.6))
        label(c, 'NOT EVERYTHING CHANGED IN THAT STUDY', 960, 680, 38, DIM, ap(st, 1.2))
        vignette(c, 0.5)

    def I(c, t, st):     # some of the fog isn't permanent
        bg(c, t, glow=(760, 470))
        head(c, 760, 500, 1.15, t, fog=1 - ss(0.1, 1.6, st), brain_glow=lerp(0.3, 0.8, ss(0.1, 1.6, st)))
        stamp_(c, 'NOT PERMANENT', 1380, 500, st - 0.8, 90, ACC, -5)
        vignette(c, 0.5)

    def J(c, t, st):     # meanwhile, at night, something strange is building
        night(c, t)
        moon(c, 1600, 220, 64)
        c.drawRect(skia.Rect(0, 760, W, H), P('#050a14'))
        for i in range(7):
            x = 160 + i * 230
            hh = 200 + (i * 73) % 160
            c.drawRect(skia.Rect(x, 760 - hh, x + 170, 760), P('#0d1424'))
            for j in range(3):
                if (i + j) % 2 == 0:
                    c.drawRect(skia.Rect(x + 30 + j * 44, 760 - hh + 40, x + 56 + j * 44, 760 - hh + 70), P('#f2b86a', 0.5))
        dream_cloud(c, 960, 380, 0.7, t, 0.6, ap(st, 0.6, 2.0))
        title(c, 'SOMETHING STRANGE', 960, 840, 70, DREAM, ap(st, 1.2))
        vignette(c, 0.55)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C6: DAY 9 =======================
def scene_c6(C):
    def A(c, t, st):     # day 9: your dreams are vivid, and very strange
        night(c, t)
        moon(c, 1700, 180, 54)
        c.save()
        cam(c, 960, 500, lerp(1.0, 1.08, eio(clamp(st / 4.5))))
        sleeper(c, 520, 860, 1.05, t)
        dream_cloud(c, 1180, 430, 1.05, t, 1.0, ap(st, 1.0, 1.2))
        mini_dots(c, 1180, 430, 1.05, ap(st, 0.8))
        c.restore()
        tag(c, 'DAY 9', 400, 250, 60, ap(st, 1.4), DREAM)
        vignette(c, 0.5)

    def B(c, t, st):     # you wake up remembering every detail
        vgrad(c, ['#2a2a3f', '#5a4a52', '#c98a5a'], [0, 0.6, 1], y1=860)
        sun(c, 1650, lerp(900, 760, eout(clamp(st / 3))), 80, t, 1.0)
        c.drawRect(skia.Rect(0, 820, W, H), P('#0a1216'))
        bed(c, 560, 840, 1.2)
        person(c, 470, 700, 330, pose=dict(POSE_SIT, lleg=90, rleg=90, larm=-30, larm2=-60, rarm=30, rarm2=60))
        rrect(c, 380, 640, 940, 760, 30, P('#4a72a0'))
        dream_cloud(c, 1120, 380, 0.7, t, 1.0, ap(st, 0.2, 0.6))
        mini_dots(c, 1020, 380, 0.7, ap(st, 0.1))
        tag(c, 'EVERY DETAIL', 1120, 720, 50, ap(st, 0.8), GOLD)
        vignette(c, 0.5)

    def Cc(c, t, st):    # strange dreams are a common part of quitting cannabis
        bg(c, t)
        rows = ['IRRITABILITY', 'TROUBLE SLEEPING', 'CRAVINGS', 'STRANGE DREAMS']
        for i, lab in enumerate(rows):
            k = ap(st, 0.1 + i * 0.3)
            y = 260 + i * 140
            big = i == 3
            rrect(c, 420, y - 56, 1300, y + 56, 24, P('#04100f', 0.85 * k))
            rrect(c, 420, y - 56, 1300, y + 56, 24, P(DREAM if big else SMOKE, k, stroke=5 if big else 3))
            text(c, lab, 500, y + 22, 64 if big else 52, 'anton', INK if big else DIM, k, align='left')
        tag(c, 'COMMON', 1500, 700, 56, ap(st, 1.6), DREAM)
        label(c, 'SIGNS OF CANNABIS WITHDRAWAL', 860, 860, 32, DIM, ap(st, 0.4))
        vignette(c, 0.5)

    def D(c, t, st):     # in one study, they peaked around day 9
        night(c, t)
        x0, y0, x1, y1 = 240, 340, 1480, 760
        axis(c, x0, x1, y1, 21, [(2, 'DAY 2'), (9, 'DAY 9'), (14, 'DAY 14'), (21, 'DAY 21')], ap(st, 0), hi=9)
        curve(c, dream_f, x0, y0, x1, y1, 21, k=clamp((st - 0.2) / 1.6) * 0.45, a=ap(st, 0), color=DREAM)
        label(c, 'STRANGE DREAMS', x0, y0 - 40, 38, INK, ap(st, 0.1), align='left')
        xp = x0 + 9 / 21 * (x1 - x0)
        pk = ap(st, 1.4)
        c.drawCircle(xp, y0, 20 + 4 * math.sin(t * 6), P(DREAM, pk, stroke=5))
        if not THUMB:
            text(c, 'PEAK', xp + 40, y0 - 20, 60, 'anton', DREAM, pk, align='left')
        note(c, 'ONE STUDY, SIMPLIFIED', 1760, 520, ap(st, 0.4))
        moon(c, 1640, 640, 50, ap(st, 0.3))
        vignette(c, 0.5)

    def E(c, t, st):     # why? scientists are still working that out
        bg(c, t)
        brain(c, 760, 480, 560, t, glow=0.4, sparks=0.3)
        for i in range(3):
            k = ap(st, 0.2 + i * 0.3)
            title(c, '?', 1040 + i * 120, 330 + 40 * math.sin(t * 2 + i), 120 - i * 20, GOLD, k)
        title(c, 'STILL BEING STUDIED', 1360, 660, 70, INK, ap(st, 0.8))
        vignette(c, 0.5)

    def F(c, t, st):     # unsettling? sometimes. but normal
        night(c, t)
        dream_cloud(c, 560, 460, 0.8, t, 1.0, 1.0)
        title(c, 'UNSETTLING?', 1360, 360, 96, INK, ap(st, 0.1))
        label(c, 'SOMETIMES', 1360, 440, 44, DIM, ap(st, 0.8))
        if t > C.L(5) + 1.6:
            s_ = t - C.L(5) - 1.6
            tag(c, 'A NORMAL PART OF WITHDRAWAL', 1300, 650, 44, ap(s_, 0), ACC)
            check(c, 1300, 760, 90, clamp((s_ - 0.3) / 0.5), ACC)
        vignette(c, 0.5)

    def G(c, t, st):     # this is the symptom that can linger / for some, weeks
        bg(c, t)
        x0, y0, x1, y1 = 240, 330, 1680, 740
        axis(c, x0, x1, y1, 35, [(1, 'DAY 1'), (14, 'WEEK 2'), (28, 'WEEK 4'), (35, 'WEEK 5')], 1.0)
        curve(c, wd_f, x0, y0, x1, y1, 35, k=clamp(st / 1.2), color=WARN)
        curve(c, dream_f, x0, y0, x1, y1, 35, k=clamp((st - 0.6) / 2.4), color=DREAM)
        for j, (lab, colr, t0) in enumerate((('MOST SYMPTOMS', WARN, 0.4), ('STRANGE DREAMS', DREAM, 1.2))):
            kk = ap(st, t0)
            c.drawLine(1180, 210 + j * 56, 1240, 210 + j * 56, P(colr, kk, stroke=8))
            label(c, lab, 1260, 222 + j * 56, 34, colr, kk, align='left')
        note(c, 'TYPICAL PATTERN, SIMPLIFIED', x1, y1 + 100, ap(st, 0.4))
        if t > C.L(7) - 0.1:
            title(c, 'CAN LINGER FOR WEEKS', 1300, 470, 72, DREAM, ap(t, C.L(7)))
        vignette(c, 0.5)

    def Hh(c, t, st):     # by week 2, most of the rest has faded
        bg(c, t, glow=(960, 500))
        timeline(c, 200, 1720, 420, TAGS, lerp(5, 6, ap(st, 0.2, 1.4)), 1.0, size=26)
        title(c, 'MOST OF THE REST: FADED', 960, 700, 84, ACC, ap(st, 0.5))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(8), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C7: WEEK 2 =======================
def smoke_cloud(c, x, y, s, t, a=1.0, seed=1):
    rnd = random.Random(seed)
    for i in range(9):
        bx = x + rnd.uniform(-150, 150) * s + 10 * math.sin(t * 0.6 + i)
        by = y + rnd.uniform(-80, 80) * s + 8 * math.cos(t * 0.5 + i)
        c.drawCircle(bx, by, rnd.uniform(70, 120) * s, P(SMOKE, 0.35 * a, blur=22 * s))


def toxin_dots(c, x, y, s, t, n, a=1.0, seed=3, color=WARN):
    rnd = random.Random(seed)
    for i in range(n):
        bx = x + rnd.uniform(-170, 170) * s + 6 * math.sin(t + i)
        by = y + rnd.uniform(-90, 90) * s + 6 * math.cos(t * 1.2 + i)
        c.drawCircle(bx, by, 10 * s, P(color, 0.9 * a))


def scene_c7(C):
    def A(c, t, st):     # 2 weeks in, most withdrawal symptoms have faded
        bg(c, t, glow=(1300, 470))
        day_card(c, 'WEEK 2', 560, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        k = ap(st, 1.3)
        meter(c, 1040, 470, 640, lerp(0.85, 0.12, ss(1.6, 3.6, st)), 'WITHDRAWAL', '', mix(WARN, ACC, ss(1.6, 3.6, st)), k, h=60)
        arrow(c, 1360, 580, 110 * ap(st, 2.4) + 1, ap(st, 2.4), ACC, 60)
        vignette(c, 0.5)

    def B(c, t, st):     # the short fuse, the restlessness: mostly behind you
        bg(c, t)
        for i, lab in enumerate(('THE SHORT FUSE', 'THE RESTLESSNESS')):
            k = ap(st, 0.1 + i * 0.6)
            y = 360 + i * 190
            fade = 1 - 0.6 * ap(st, 1.6 + i * 0.3, 0.6)
            rrect(c, 420, y - 70, 1500, y + 70, 26, P('#04100f', 0.85 * k))
            rrect(c, 420, y - 70, 1500, y + 70, 26, P(SMOKE, k * fade, stroke=4))
            text(c, lab, 520, y + 26, 72, 'anton', INK, k * fade, align='left')
            c.drawLine(480, y, lerp(480, 1440, ap(st, 1.6 + i * 0.3, 0.5)), y, P(ACC, k * ap(st, 1.6 + i * 0.3, 0.1), stroke=10))
        title(c, 'MOSTLY BEHIND YOU', 960, 790, 70, ACC, ap(st, 2.2))
        vignette(c, 0.5)

    def Cc(c, t, st):    # sleep trouble back to normal by day 12
        night(c, t)
        x0, y0, x1, y1 = 260, 320, 1500, 740
        axis(c, x0, x1, y1, 14, [(2, 'DAY 2'), (7, 'DAY 7'), (12, 'DAY 12')], 1.0, hi=12)
        curve(c, sleep_f, x0, y0, x1, y1, 14, k=lerp(0.15, 1.0, clamp((st - 0.2) / 2.0)), color=SKY)
        label(c, 'TROUBLE SLEEPING', x0, y0 - 40, 36, INK, ap(st, 0.1), align='left')
        xb = x0 + 12 / 14 * (x1 - x0)
        k = ap(st, 2.2)
        c.drawCircle(xb, y1, 22 + 4 * math.sin(t * 6), P(ACC, k, stroke=5))
        tag(c, 'SETTLED BACK DOWN', xb - 60, y0 + 140, 44, k, ACC)
        note(c, 'ONE STUDY, SIMPLIFIED', x1, y0 - 40, ap(st, 0.4))
        moon(c, 1700, 400, 54, ap(st, 0.2))
        zzz(c, 1660, 600, t, ap(st, 0.5))
        vignette(c, 0.5)

    def D(c, t, st):     # if you smoked it, your lungs get a break
        bg(c, t, glow=(960, 470))
        h = lerp(0.25, 0.85, ss(0.3, 2.2, st))
        lungs(c, 960, 480, 520, t, health=h)
        tag(c, 'IF YOU SMOKED IT', 960, 830, 50, ap(st, 0.2), SMOKE)
        vignette(c, 0.5)

    def E(c, t, st):     # CDC: cannabis smoke carries many of the same toxins as tobacco smoke
        bg(c, t, k=0.3)
        k1, k2 = ap(st, 0.2, 0.6), ap(st, 1.0, 0.6)
        smoke_cloud(c, 560, 470, 1.0, t, k1, seed=2)
        smoke_cloud(c, 1360, 470, 1.0, t, k2, seed=5)
        n = int(14 * ap(st, 1.8, 1.6))
        toxin_dots(c, 560, 470, 1.0, t, n, k1, seed=7)
        toxin_dots(c, 1360, 470, 1.0, t, n, k2, seed=7)
        label(c, 'CANNABIS SMOKE', 560, 720, 44, INK, k1)
        label(c, 'TOBACCO SMOKE', 1360, 720, 44, INK, k2)
        title(c, 'MANY OF THE SAME TOXINS', 960, 260, 76, WARN, ap(st, 2.8))
        label(c, 'SOURCE: CDC', 960, 820, 30, DIM, ap(st, 3.0))
        vignette(c, 0.5)

    def F(c, t, st):     # coughing and mucus generally improve
        bg(c, t)
        k = ss(0.4, 2.4, st)
        cilia(c, 260, 1660, 600, t, k=lerp(0.3, 1.0, k), mucus=lerp(0.9, 0.15, k))
        title(c, 'COUGH AND MUCUS', 960, 280, 84, INK, ap(st, 0.1))
        tag(c, 'GENERALLY IMPROVE AFTER QUITTING', 960, 390, 44, ap(st, 0.9), ACC)
        label(c, 'AIRWAY LINING (SIMPLIFIED)', 1660, 840, 28, DIM, ap(st, 0.4), align='right')
        vignette(c, 0.5)

    def G(c, t, st):     # WHO cancer agency: smoking cannabis a probable cause of cancer
        bg(c, t, glow=(760, 470))
        c.save()
        cam(c, 760, 500, lerp(1.0, 1.06, eio(clamp(st / 7.0))))
        k = ap(st, 0.1, 0.5)
        ox = lerp(-300, 0, eout(clamp(st / 0.6)))
        x0, x1 = 300 + ox, 1180 + ox
        rrect(c, x0, 220, x1, 820, 22, P('#eef3f4', k))
        c.drawRect(skia.Rect(x0, 220, x1, 300), P(SKY, k))
        text(c, 'WHO CANCER AGENCY (IARC)', (x0 + x1) / 2, 275, 40, 'black', '#06171a', k)
        text(c, 'DECEMBER 2026', (x0 + x1) / 2, 360, 36, 'black', '#4a5a60', ap(st, 0.6))
        text(c, 'CANNABIS SMOKING', (x0 + x1) / 2, 460, 66, 'anton', '#06171a', ap(st, 1.0))
        text(c, 'PROBABLY CAUSES CANCER', (x0 + x1) / 2, 560, 50, 'anton', '#b0402a', ap(st, 2.4))
        text(c, 'GROUP 2A', (x0 + x1) / 2, 630, 40, 'black', '#4a5a60', ap(st, 3.0))
        for j in range(3):
            rrect(c, (x0 + x1) / 2 - 260, 680 + j * 40, (x0 + x1) / 2 + 260, 696 + j * 40, 8, P('#b9c4c8', ap(st, 3.4 + j * 0.2)))
        c.restore()
        lungs(c, 1540, 560, 340, t, health=0.5, a=ap(st, 0.8))
        smoke_cloud(c, 1540, 560, 0.5, t, ap(st, 0.8) * (1 - ap(st, 4.5, 2.0)), seed=4)
        label(c, 'A HAZARD RATING,', 1540, 790, 30, DIM, ap(st, 4.0))
        label(c, 'NOT A MEASURE OF RISK', 1540, 830, 30, DIM, ap(st, 4.0))
        vignette(c, 0.5)

    def Hh(c, t, st):     # the evidence in people is still limited / smoke you're no longer breathing
        bg(c, t, glow=(1340, 470))
        k = ap(st, 0.1)
        meter(c, 220, 420, 760, 0.28 * ap(st, 0.3, 1.0), 'EVIDENCE IN PEOPLE', '', GOLD, k, h=60)
        title(c, 'LIMITED', 600, 600, 100, GOLD, ap(st, 1.0))
        k2 = ap(st, 2.2)
        lungs(c, 1400, 480, 420, t, health=lerp(0.6, 0.9, ss(2.2, 4.0, st)), a=k2)
        tag(c, 'NO LONGER BREATHING IT', 1400, 800, 44, ap(st, 2.8), ACC)
        vignette(c, 0.5)

    def I(c, t, st):     # your clothes and your car stop smelling like smoke
        bg(c, t)
        fade = 1 - ss(0.6, 2.0, st)
        shirt(c, 560, 520, 1.2, ap(st, 0.0))
        smell_lines(c, 560, 330, t, fade)
        car(c, 1300, 700, 1.4, ap(st, 0.2))
        smell_lines(c, 1300, 380, t, fade)
        for i in range(4):
            sparkle(c, 440 + i * 80 + (i // 2) * 680, 340 + 30 * math.sin(i), 18, t + i, ap(st, 1.6), ACC)
        for i in range(2):
            sparkle(c, 1200 + i * 200, 380, 18, t + i, ap(st, 1.8), ACC)
        vignette(c, 0.5)

    def J(c, t, st):     # by month 1, your brain reaches a milestone
        bg(c, t, glow=(900, 470))
        brain(c, 860, 470, 600, t, glow=0.7, sparks=0.6)
        k = ap(st, 0.5)
        c.drawLine(1300, 760, 1300, 300, P(INK, k, stroke=10))
        c.drawPath(skia.Path.Polygon([(1305, 300), (1305 + 260 * k, 340), (1305, 380)], True), P(ACC, k))
        title(c, 'MONTH 1', 1460, 690, 90, ACC, ap(st, 0.9))
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I), (C.cut(9), J)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= C8: MONTH 1 =======================
def scene_c8(C):
    def A(c, t, st):     # 1 month in, your brain hits a milestone
        if THUMB:
            bg(c, t, glow=(960, 500))
            brain(c, 960, 520, 860, t, glow=1.0, sparks=1.0)
            return
        bg(c, t, glow=(1300, 470))
        day_card(c, 'MONTH 1', 560, 470, 0.95, back(clamp((st - 1.2) / 0.45)))
        g = ss(1.4, 3.4, st)
        brain(c, 1300, 470, 560, t, glow=lerp(0.3, 0.95, g), sparks=g, a=ap(st, 1.2))
        tag(c, 'A MILESTONE', 1300, 780, 50, ap(st, 2.2), ACC)
        vignette(c, 0.5)

    def B(c, t, st):     # remember those receptors that pulled back?
        bg(c, t)
        receptor_row(c, 260, 1660, 620, t, n=10, present=0.85)
        title(c, 'REMEMBER THESE?', 960, 300, 100, INK, ap(st, 0.2))
        label(c, 'THE ONES THAT PULLED BACK', 960, 800, 40, DIM, ap(st, 0.7))
        vignette(c, 0.5)

    def Cc(c, t, st):    # how long until back to normal? guess.
        bg(c, t)
        title(c, 'HOW LONG UNTIL', 860, 400, 110, INK, ap(st, 0.1))
        title(c, 'THEY\'RE BACK TO NORMAL?', 860, 530, 90, INK, ap(st, 0.4))
        clock(c, 1600, 470, 130, t * 2.5, 1.0, ap(st, 0.3))
        if t > C.L(3) - 0.15:
            s3 = t - C.L(3)
            sc_ = lerp(1.6, 1.0, ap(s3, 0, 0.25))
            c.save()
            c.translate(860, 740)
            c.scale(sc_, sc_)
            title(c, 'GUESS.', 0, 0, 130, GOLD, ap(s3, 0, 0.2))
            c.restore()
        vignette(c, 0.5)

    def D(c, t, st):     # about 4 weeks
        bg(c, t, glow=(960, 470))
        sc_ = lerp(1.4, 1.0, ap(st, 0.0, 0.3))
        c.save()
        c.translate(960, 400)
        c.scale(sc_, sc_)
        title(c, 'ABOUT 4 WEEKS', 0, 0, 160, ACC, ap(st, 0.0, 0.2))
        c.restore()
        for i in range(4):
            k = ap(st, 0.2 + i * 0.15, 0.25)
            x = 510 + i * 300
            rrect(c, x - 110, 520, x + 110, 760, 20, P('#04100f', 0.85 * k))
            rrect(c, x - 110, 520, x + 110, 760, 20, P(ACC, k, stroke=4))
            text(c, 'WEEK %d' % (i + 1), x, 600, 34, 'black', DIM, k)
            check(c, x, 680, 70, clamp((st - 0.4 - i * 0.15) / 0.3), ACC, k)
        vignette(c, 0.5)

    def E(c, t, st):     # in a brain-scan study, that's when they looked normal again
        bg(c, t, glow=(960, 560))
        pres = lerp(0.85, 1.0, ss(0.2, 1.8, st))
        receptor_row(c, 260, 1660, 640, t, n=10, present=pres, lit=ap(st, 1.6))
        title(c, 'BACK TO NORMAL LEVELS', 860, 360, 90, ACC, ap(st, 1.2))
        tag(c, 'A BRAIN-SCAN STUDY OF DAILY USERS', 960, 830, 40, ap(st, 0.4), SKY)
        vignette(c, 0.5)

    def F(c, t, st):     # not broken. adapting. adapting back.
        bg(c, t)
        steps = [('NOT BROKEN', SMOKE, C.L(6)), ('ADAPTING', GOLD, C.L(6) + 1.3), ('ADAPTING BACK', ACC, C.L(6) + 2.4)]
        for i, (lab, colr, t0) in enumerate(steps):
            k = ap(t, t0)
            x = 380 + i * 580
            c.drawCircle(x, 470, 170, P('#04100f', 0.85 * k))
            c.drawCircle(x, 470, 170, P(colr, k, stroke=7))
            brain(c, x, 460, 220, t, glow=0.3 + 0.3 * i, sparks=0.3 * i, a=k)
            text(c, lab, x, 720, 50, 'anton', INK, k)
            if i < 2:
                harrow(c, x + 200, x + 380, 470, ap(t, steps[i + 1][2] - 0.3), DIM, 8)
        vignette(c, 0.5)

    def G(c, t, st):     # cravings can still pop up, on hard days or at parties
        bg(c, t, k=0.2)
        craving(c, 160, 420, 1760, 780, t, k=clamp(st / 2.2), waves=6, decay=0.72)
        tag(c, 'HARD DAYS', 560, 280, 50, ap(st, 0.8), WARN)
        tag(c, 'PARTIES', 1320, 280, 50, ap(st, 1.6), WARN)
        label(c, 'CRAVINGS CAN STILL POP UP', 960, 860, 36, DIM, ap(st, 0.3))
        vignette(c, 0.5)

    def Hh(c, t, st):     # if you slip, you haven't failed. several tries
        bg(c, t)
        pts = [(220, 760), (520, 620), (760, 520), (900, 700), (1120, 560), (1400, 420), (1700, 300)]
        u = clamp(st / 2.6)
        p = skia.Path()
        p.moveTo(*pts[0])
        n = len(pts) - 1
        for i in range(1, len(pts)):
            f = clamp(u * n - (i - 1))
            if f <= 0:
                break
            xa, ya = pts[i - 1]
            xb, yb = pts[i]
            p.lineTo(lerp(xa, xb, f), lerp(ya, yb, f))
        c.drawPath(p, P(ACC, 0.25, stroke=16, blur=6))
        c.drawPath(p, P(ACC, 1.0, stroke=7))
        k = ap(st, 1.0)
        c.drawCircle(900, 700, 22, P(WARN, k, stroke=5))
        tag(c, 'A SLIP', 900, 800, 44, k, WARN)
        title(c, 'NOT A FAILURE', 700, 300, 84, INK, ap(st, 1.4))
        label(c, 'MANY PEOPLE NEED SEVERAL TRIES', 700, 380, 40, ACC, ap(st, 2.6))
        vignette(c, 0.5)

    def I(c, t, st):     # talk therapy can help; free help in the description
        room_bg(c, t, 0.15)
        c.drawCircle(960, 560, 420, P(ACC, 0.08, blur=80))
        chair_person(c, 700, 830, 330, t, pose=dict(rarm=-40, rarm2=-50))
        chair_person(c, 1220, 830, 330, t, flip=True, pose=dict(rarm=-30, rarm2=-40))
        bubble(c, 800, 400, 200, 90, ap(st, 0.3), '#e9f3f5', -1)
        bubble(c, 1120, 360, 200, 90, ap(st, 0.8), '#cfe7e3', 1)
        title(c, 'TALK THERAPY CAN HELP', 960, 180, 76, INK, ap(st, 0.2))
        tag(c, 'FREE HELP: SEE THE DESCRIPTION', 960, 270, 40, ap(st, 1.6), ACC)
        vignette(c, 0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):     # summary
        bg(c, t)
        items = [('ROUGH FIRST WEEK', WARN), ('STRANGE DREAMS', DREAM), ('A CLEARER HEAD', ACC), ('A BRAIN THAT RESETS', ACC)]
        for i, (lab, colr) in enumerate(items):
            k = ap(st, 0.2 + i * 1.0)
            x = 300 + i * 440
            c.drawCircle(x, 460, 130, P('#04100f', 0.85 * k))
            c.drawCircle(x, 460, 130, P(colr, k, stroke=6))
            if i == 0:
                craving(c, x - 85, 405, x + 85, 510, t, 1.0, k, waves=2, decay=0.6)
            elif i == 1:
                moon(c, x, 460, 54, k)
            elif i == 2:
                brain(c, x, 455, 170, t, glow=0.6, sparks=0.4, a=k)
            else:
                check(c, x, 460, 120, clamp((st - 3.4) / 0.5), ACC, k)
            text(c, lab, x, 680, 38, 'black', INK, k)
        vignette(c, 0.5)

    def B(c, t, st):     # talk to a doctor or pharmacist, especially if you used it for stress, anxiety or sleep
        bg(c, t)
        c.save()
        cam(c, 960, 520, lerp(1.0, 1.05, eio(clamp(st / 7.0))))
        title(c, 'TALK TO A DOCTOR', 960, 350, 120, INK, ap(st, 0.2))
        title(c, 'OR PHARMACIST', 960, 500, 100, ACC, ap(st, 0.8))
        label(c, 'ABOUT THE BEST WAY TO QUIT', 960, 580, 40, DIM, ap(st, 1.6))
        for i, lab in enumerate(('STRESS?', 'ANXIETY?', 'SLEEP?')):
            tag(c, lab, 560 + i * 400, 760, 50, ap(st, 3.6 + i * 0.6), SKY)
        c.restore()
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
