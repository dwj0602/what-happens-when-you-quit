"""What Happens When You Quit: the channel's visual kit. Every video's scenes.py starts with
    from engine import *
    from scenekit import *
    from quitkit import *
and builds its shots from these pieces, so a daily video needs a few hundred lines, not thousands.

Look: dark clinical teal, a soft monitor grid, glowing "hologram" anatomy, the channel's mint ACC for recovery, smoky
SMOKE/ASH tones for the habit's damage fading out, WARN coral for cravings and risk. Nothing graphic: organs are
stylised shapes, damage is a gray tint and dots that fade, risk is a number or a bar.

Backgrounds   bg(c, t, glow=(x, y), k=0..1 warmth), night(c, t), grain(c, t), vignette(c)
Anatomy       body(c, cx, feet_y, h, t, health=0..1, focus='lungs'|'heart'|'brain'|'liver'|'blood'|None, a=1)
              lungs(c, cx, cy, s, t, health, breath=0..1), heart(c, cx, cy, s, t, bpm, color=HEART)
              brain(c, cx, cy, s, t, glow=0..1, sparks=0..1), liver(c, cx, cy, s, health)
              ecg(c, x0, y, x1, t, bpm, color, a, amp), cells(c, x0, y0, x1, y1, t, co=0..1, n), cilia(c, x0, x1, y, t, k)
              callout(c, x0, y0, x1, y1, label, a, color, align)
Data          counter(c, s, x, y, size, color, a), day_card(c, tag, x, y, s, k, sub), timeline(c, x0, x1, y, marks, cur, a)
              meter(c, x, y, w, frac, label, value, color, a, h), compare(c, x, y, w, rows, k, a), ring(c, x, y, r, frac, label, color, a)
              people(c, x, y, cols, rows, hi, k, color, s), craving(c, x0, y0, x1, y1, t, k, a), coins(c, x, y, n, k, s)
Objects       cig(c, x, y, L, rot, snap=0..1, lit=0..1, a), vape(c, x, y, s, rot, a), cup(c, x, y, s, t, steam, a)
              glass(c, x, y, s, fill, a), phone(c, x, y, s, t, glow, a), bed(c, x, y, s, a), cross(c, x, y, r, k, color)
              check(c, x, y, s, k, color), sparkle(c, x, y, r, t, a), clock(c, x, y, r, t, speed, a)
The faceless character is engine.person() (its wristband takes ACC). Poses: pose_walk(t), pose_run(t), POSE_SIT,
POSE_REACH, plus pose_breathe(t) and POSE_ARMS_UP, POSE_HEAD_DOWN here.
"""
import math
import random

import skia

from common import CHANNEL
from engine import (W, H, P, col, mix, lin, rad, text, tw, wrap, rrect, fill, vgrad, vignette, clamp, lerp, ss, eout,
                    ein, eio, back, noise1, particles, glow_dot, layer)

ACC = CHANNEL.get('accent', '#3DDC84')     # recovery / healthy
ACC_D = mix(ACC, '#000000', 0.45)
WARN = '#FF6B4A'                            # cravings, risk
SMOKE = '#8c8378'                           # the habit's damage
ASH = '#4a453f'
HEART = '#ff5d6c'
LUNG = '#f39aa6'
BRAIN = '#e9a9d0'
LIVER = '#c96b5a'
DIM = '#8fa3ad'
INK = '#e9f3f5'
BG0, BG1 = '#04100f', '#0b2a31'

_cache = {}


def cached(key, fn, w=W, h=H):
    if key not in _cache:
        _cache[key] = layer(w, h, fn)
    return _cache[key]


# ---------------- backgrounds ----------------
def _grid(cc):
    for x in range(0, W + 1, 80):
        cc.drawLine(x, 0, x, H, P('#7fd6d0', 0.045, stroke=1))
    for y in range(0, H + 1, 80):
        cc.drawLine(0, y, W, y, P('#7fd6d0', 0.045, stroke=1))
    for x in range(0, W + 1, 400):
        cc.drawLine(x, 0, x, H, P('#7fd6d0', 0.07, stroke=1.5))


def bg(c, t, glow=(960, 470), k=0.0, grid=True):
    """k: 0 = cool teal, 1 = warmer (smoky amber) for 'before' moments."""
    top = mix(BG1, '#2a2118', k)
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=lin(0, 0, 0, H, [top, BG0])))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(glow[0], glow[1], 1050, [(mix('#1d4a52', '#4a3420', k), 0.85), (BG0, 0)])))
    if grid:
        img = cached('grid', _grid)
        c.save()
        c.translate(0, (t * 6) % 80 - 80)
        c.drawImage(img, 0, 0)
        c.drawImage(img, 0, H)
        c.restore()


def night(c, t):
    vgrad(c, ['#050a16', '#0b1430', '#101a33'], [0, 0.6, 1])
    rnd = random.Random(4)
    for i in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 520)
        tw_ = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 2.5) + i)
        c.drawCircle(x, y, rnd.uniform(0.8, 2.0), P('#ffffff', 0.25 + 0.5 * tw_))


def grain(c, t, a=0.035):
    rnd = random.Random(int(t * 24))
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        c.drawRect(skia.Rect(x, y, x + 2, y + 2), P('#ffffff', a))


# ---------------- anatomy ----------------
def _body_path(h):
    """front silhouette, feet at (0, 0), head top at (0, -h)."""
    u = h / 300.0
    p = skia.Path()
    p.moveTo(-14 * u, -252 * u)
    p.lineTo(-14 * u, -240 * u)
    p.cubicTo(-30 * u, -238 * u, -52 * u, -236 * u, -56 * u, -222 * u)        # left shoulder
    p.cubicTo(-62 * u, -200 * u, -66 * u, -170 * u, -70 * u, -138 * u)        # upper arm
    p.cubicTo(-74 * u, -118 * u, -78 * u, -100 * u, -78 * u, -92 * u)         # forearm to hand
    p.cubicTo(-80 * u, -84 * u, -70 * u, -82 * u, -68 * u, -92 * u)
    p.cubicTo(-64 * u, -112 * u, -58 * u, -140 * u, -52 * u, -170 * u)
    p.cubicTo(-48 * u, -150 * u, -46 * u, -132 * u, -44 * u, -120 * u)        # waist
    p.cubicTo(-44 * u, -100 * u, -40 * u, -60 * u, -36 * u, -8 * u)           # leg
    p.cubicTo(-36 * u, -2 * u, -16 * u, -2 * u, -14 * u, -8 * u)
    p.cubicTo(-12 * u, -50 * u, -8 * u, -84 * u, 0, -104 * u)                 # crotch
    p.cubicTo(8 * u, -84 * u, 12 * u, -50 * u, 14 * u, -8 * u)
    p.cubicTo(16 * u, -2 * u, 36 * u, -2 * u, 36 * u, -8 * u)
    p.cubicTo(40 * u, -60 * u, 44 * u, -100 * u, 44 * u, -120 * u)
    p.cubicTo(46 * u, -132 * u, 48 * u, -150 * u, 52 * u, -170 * u)
    p.cubicTo(58 * u, -140 * u, 64 * u, -112 * u, 68 * u, -92 * u)
    p.cubicTo(70 * u, -82 * u, 80 * u, -84 * u, 78 * u, -92 * u)
    p.cubicTo(78 * u, -100 * u, 74 * u, -118 * u, 70 * u, -138 * u)
    p.cubicTo(66 * u, -170 * u, 62 * u, -200 * u, 56 * u, -222 * u)
    p.cubicTo(52 * u, -236 * u, 30 * u, -238 * u, 14 * u, -240 * u)
    p.lineTo(14 * u, -252 * u)
    p.close()
    p.addCircle(0, -272 * u, 26 * u)
    return p


def lungs_shape(cx, cy, s):
    """two lobes; s = lobe height. Returns (left_path, right_path)."""
    out = []
    for side in (-1, 1):
        p = skia.Path()
        x0 = cx + side * s * 0.10
        p.moveTo(x0, cy - s * 0.42)
        p.cubicTo(x0 + side * s * 0.32, cy - s * 0.56, x0 + side * s * 0.52, cy - s * 0.05, x0 + side * s * 0.50, cy + s * 0.38)
        p.cubicTo(x0 + side * s * 0.49, cy + s * 0.56, x0 + side * s * 0.20, cy + s * 0.56, x0 + side * s * 0.06, cy + s * 0.44)
        if side == 1:   # heart notch on the body's left lung (viewer's right)
            p.cubicTo(x0 + s * 0.16, cy + s * 0.25, x0 + s * 0.02, cy + s * 0.18, x0 + s * 0.02, cy + s * 0.05)
        p.cubicTo(x0, cy, x0, cy - s * 0.2, x0, cy - s * 0.42)
        p.close()
        out.append(p)
    return out


def lungs(c, cx, cy, s, t=0.0, health=1.0, breath=None, a=1.0, seed=3):
    """stylised lungs, s = height. health 0 = smoky gray with dark spots, 1 = clear and pink with a soft glow."""
    br = 0.5 + 0.5 * math.sin(t * 1.6) if breath is None else breath
    sc = 1.0 + 0.035 * br
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    c.translate(-cx, -cy)
    base = mix(SMOKE, LUNG, health)
    dark = mix(ASH, mix(LUNG, '#b4566a', 0.5), health)
    if health > 0.5:
        for p in lungs_shape(cx, cy, s):
            c.drawPath(p, P(ACC, 0.18 * a * (health - 0.5) * 2, blur=s * 0.06))
    for p in lungs_shape(cx, cy, s):
        b = p.getBounds()
        c.drawPath(p, P(shader=rad(b.centerX(), b.top() + b.height() * 0.35, b.height() * 0.8, [(base, a), (dark, a)])))
        c.save()
        c.clipPath(p, doAntiAlias=True)
        rnd = random.Random(seed + int(b.centerX()))
        for _ in range(46):
            x = rnd.uniform(b.left(), b.right())
            y = rnd.uniform(b.top(), b.bottom())
            r = rnd.uniform(3, 11) * s / 400
            c.drawCircle(x, y, r, P('#1f1a16', a * 0.75 * (1 - health)))
        c.restore()
        c.drawPath(p, P(mix(ASH, '#ffd3da', health), 0.6 * a, stroke=max(2, s * 0.008)))
    # windpipe and bronchi
    tr = mix('#6d655c', '#f7c3cb', health)
    c.drawLine(cx, cy - s * 0.62, cx, cy - s * 0.30, P(tr, a, stroke=s * 0.06, cap='butt'))
    for side in (-1, 1):
        pts = [(cx, cy - s * 0.30), (cx + side * s * 0.14, cy - s * 0.18), (cx + side * s * 0.22, cy + s * 0.05)]
        c.drawLine(*pts[0], *pts[1], P(tr, a, stroke=s * 0.035))
        c.drawLine(*pts[1], *pts[2], P(tr, a * 0.85, stroke=s * 0.022))
        for k, f in enumerate((0.3, 0.55, 0.8)):
            x1 = lerp(pts[1][0], pts[2][0], f)
            y1 = lerp(pts[1][1], pts[2][1], f)
            c.drawLine(x1, y1, x1 + side * s * 0.11, y1 + s * (0.02 + 0.05 * k), P(tr, a * 0.7, stroke=s * 0.012))
    c.restore()


def heart(c, cx, cy, s, t=0.0, bpm=70, color=HEART, a=1.0, glow=True):
    """stylised heart symbol that beats at bpm; s = width."""
    ph = (t * bpm / 60.0) % 1.0
    beat = math.exp(-((ph - 0.05) / 0.06) ** 2) + 0.55 * math.exp(-((ph - 0.22) / 0.06) ** 2)
    k = s / 200.0 * (1 + 0.08 * beat)
    p = skia.Path()
    p.moveTo(0, 70)
    p.cubicTo(-40, 40, -100, 0, -100, -40)
    p.cubicTo(-100, -80, -60, -100, -30, -95)
    p.cubicTo(-12, -92, -2, -78, 0, -62)
    p.cubicTo(2, -78, 12, -92, 30, -95)
    p.cubicTo(60, -100, 100, -80, 100, -40)
    p.cubicTo(100, 0, 40, 40, 0, 70)
    p.close()
    c.save()
    c.translate(cx, cy)
    c.scale(k, k)
    if glow:
        c.drawPath(p, P(color, 0.35 * a * (0.6 + 0.4 * beat), blur=18))
    c.drawPath(p, P(shader=rad(-30, -50, 170, [(mix(color, '#ffffff', 0.35), a), (color, a), (mix(color, '#000000', 0.35), a)], [0, 0.45, 1])))
    c.drawOval(skia.Rect(-70, -78, -32, -50), P('#ffffff', 0.25 * a))
    c.restore()


def ecg_y(ph):
    """one heartbeat waveform, ph 0..1 -> -1..1 (P, QRS, T)."""
    return (0.12 * math.exp(-((ph - 0.18) / 0.03) ** 2) - 0.15 * math.exp(-((ph - 0.30) / 0.008) ** 2)
            + 1.0 * math.exp(-((ph - 0.32) / 0.010) ** 2) - 0.25 * math.exp(-((ph - 0.345) / 0.010) ** 2)
            + 0.22 * math.exp(-((ph - 0.55) / 0.045) ** 2))


def ecg(c, x0, y, x1, t, bpm=75, color=None, a=1.0, amp=90, speed=420):
    """scrolling heart-monitor trace with a bright head."""
    color = color or ACC
    beat_px = speed * 60.0 / bpm
    span = x1 - x0
    head = x0 + (t * speed) % span
    # draw in short runs that fade with age; a gap just ahead of the head, like a real monitor
    runs = []
    cur = None
    x = x0
    while x <= x1:
        age = (head - x) % span
        if age > span - 50:
            if cur:
                runs.append(cur)
            cur = None
        else:
            ph = ((t * speed - age) / beat_px) % 1.0
            pt = (x, y - ecg_y(ph) * amp, 1.0 - 0.8 * age / span)
            if cur is None:
                cur = [pt]
            else:
                cur.append(pt)
                if len(cur) >= 12:
                    runs.append(cur)
                    cur = [pt]
        x += 3
    if cur:
        runs.append(cur)
    for r_ in runs:
        if len(r_) < 2:
            continue
        p = skia.Path()
        p.moveTo(r_[0][0], r_[0][1])
        for (xx, yy, _) in r_[1:]:
            p.lineTo(xx, yy)
        fa = r_[-1][2]
        c.drawPath(p, P(color, 0.22 * a * fa, stroke=8, blur=6))
        c.drawPath(p, P(color, 0.95 * a * fa, stroke=3))
    ph = (t * speed / beat_px) % 1.0
    glow_dot(c, head, y - ecg_y(ph) * amp, 5, color, a, flare=False)


def brain(c, cx, cy, s, t=0.0, glow=0.5, sparks=0.0, a=1.0, color=BRAIN):
    """side-view brain, s = width."""
    k = s / 400.0
    c.save()
    c.translate(cx, cy)
    c.scale(k, k)
    p = skia.Path()
    p.moveTo(-180, 40)
    p.cubicTo(-215, -40, -150, -150, -40, -158)
    p.cubicTo(60, -170, 170, -120, 195, -30)
    p.cubicTo(212, 30, 180, 85, 120, 92)
    p.cubicTo(90, 96, 70, 80, 40, 92)
    p.cubicTo(0, 106, -60, 100, -110, 92)
    p.cubicTo(-150, 86, -172, 70, -180, 40)
    p.close()
    if glow > 0:
        c.drawPath(p, P(ACC, 0.25 * glow * a, blur=26))
    c.drawPath(p, P(shader=rad(-40, -60, 260, [(mix(color, '#ffffff', 0.25), a), (color, a), (mix(color, '#5a2f4d', 0.45), a)], [0, 0.5, 1])))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    fold = P(mix(color, '#5a2f4d', 0.55), 0.75 * a, stroke=7)
    for (x0, y0, x1, y1, x2, y2) in ((-150, -40, -100, -90, -40, -60), (-60, -120, 0, -70, 60, -120), (40, -40, 100, -90, 160, -50),
                                      (-160, 30, -100, -10, -40, 30), (-30, -10, 30, 30, 90, -10), (80, 30, 130, 0, 180, 30),
                                      (-120, 80, -60, 50, 0, 80), (20, 70, 70, 50, 110, 80)):
        q = skia.Path()
        q.moveTo(x0, y0)
        q.quadTo(x1, y1, x2, y2)
        c.drawPath(q, fold)
    c.restore()
    # brain stem / cerebellum
    rrect(c, 20, 88, 60, 150, 18, P(mix(color, '#5a2f4d', 0.35), a))
    c.drawOval(skia.Rect(70, 60, 170, 120), P(mix(color, '#5a2f4d', 0.25), a))
    c.restore()
    if sparks > 0:
        rnd = random.Random(9)
        for i in range(18):
            ang = rnd.uniform(0, 6.28)
            rr = rnd.uniform(0.2, 0.42) * s
            ph = (t * rnd.uniform(0.6, 1.4) + rnd.random()) % 1.0
            x = cx + math.cos(ang) * rr * 0.9
            y = cy - s * 0.08 + math.sin(ang) * rr * 0.45
            glow_dot(c, x, y, 4 * k * 2, ACC, a * sparks * math.sin(math.pi * ph), flare=False)


def liver(c, cx, cy, s, health=1.0, a=1.0):
    k = s / 300.0
    c.save()
    c.translate(cx, cy)
    c.scale(k, k)
    p = skia.Path()
    p.moveTo(-150, -30)
    p.cubicTo(-120, -90, 60, -95, 150, -60)
    p.cubicTo(165, -50, 150, -20, 110, 0)
    p.cubicTo(40, 40, -60, 70, -120, 60)
    p.cubicTo(-160, 50, -170, 10, -150, -30)
    p.close()
    base = mix(SMOKE, LIVER, health)
    c.drawPath(p, P(shader=rad(-40, -40, 240, [(mix(base, '#ffffff', 0.2), a), (base, a), (mix(base, '#000000', 0.4), a)], [0, 0.5, 1])))
    c.drawPath(p, P('#ffffff', 0.2 * a, stroke=3))
    c.restore()


def body(c, cx, feet_y, h, t=0.0, health=1.0, focus=None, a=1.0, organs=True, pulse=True):
    """glowing front-view body with organs. focus highlights one organ with a pulsing ring."""
    u = h / 300.0
    c.save()
    c.translate(cx, feet_y)
    pth = _body_path(h)
    c.drawPath(pth, P(ACC, 0.10 * a, blur=14 * u))
    c.drawPath(pth, P(shader=lin(0, -h, 0, 0, [('#9fe8e0', 0.16 * a), ('#4fb3ab', 0.07 * a)])))
    c.drawPath(pth, P('#b6fff4', 0.65 * a, stroke=max(2, 2.2 * u)))
    c.restore()
    pos = organ_pos(cx, feet_y, h)
    if organs:
        fa = lambda name: a * (0.35 if focus and focus != name else 1.0)  # noqa: E731
        brain(c, pos['brain'][0], pos['brain'][1], 44 * u, t, glow=0.0, a=fa('brain'))
        lungs(c, pos['lungs'][0], pos['lungs'][1], 74 * u, t, health=health, a=fa('lungs'))
        liver(c, pos['liver'][0], pos['liver'][1], 44 * u, health=health, a=fa('liver'))
        heart(c, pos['heart'][0], pos['heart'][1], 26 * u, t, bpm=72, a=fa('heart'), glow=False)
        if focus == 'blood' or not focus:
            vessel_a = a * (1.0 if focus == 'blood' else 0.5)
            hx, hy = pos['heart']
            for (dx, dy) in ((-72, -92), (72, -92), (-26, -8), (26, -8)):
                q = skia.Path()
                q.moveTo(hx, hy)
                q.quadTo(cx + dx * u * 0.6, lerp(hy, feet_y + dy * u, 0.4), cx + dx * u, feet_y + dy * u)
                c.drawPath(q, P(HEART, 0.55 * vessel_a, stroke=2.2 * u))
                ph = (t * 0.6) % 1.0
                for kk in range(3):
                    f = (ph + kk / 3) % 1.0
                    x = (1 - f) ** 2 * hx + 2 * (1 - f) * f * (cx + dx * u * 0.6) + f ** 2 * (cx + dx * u)
                    y = (1 - f) ** 2 * hy + 2 * (1 - f) * f * lerp(hy, feet_y + dy * u, 0.4) + f ** 2 * (feet_y + dy * u)
                    c.drawCircle(x, y, 2.6 * u, P('#ffd1d6', vessel_a))
    if focus and focus in pos and pulse:
        x, y = pos[focus]
        r = {'brain': 34, 'lungs': 62, 'heart': 22, 'liver': 34, 'blood': 30}.get(focus, 40) * u
        ph = (t * 0.9) % 1.0
        c.drawCircle(x, y, r * (1 + 0.5 * ph), P(ACC, a * 0.8 * (1 - ph), stroke=3))
        c.drawCircle(x, y, r, P(ACC, a * 0.9, stroke=2.5))
    return pos


def organ_pos(cx, feet_y, h):
    u = h / 300.0
    return {'brain': (cx, feet_y - 276 * u), 'lungs': (cx, feet_y - 196 * u), 'heart': (cx + 12 * u, feet_y - 182 * u),
            'liver': (cx - 18 * u, feet_y - 150 * u), 'blood': (cx + 12 * u, feet_y - 182 * u)}


def cells(c, x0, y0, x1, y1, t, co=0.0, n=26, a=1.0, seed=2, speed=120):
    """a blood vessel with red cells flowing right. co = share of cells carrying gray carbon monoxide
    instead of mint oxygen."""
    hgt = y1 - y0
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(shader=lin(0, y0, 0, y1, [('#3a0f18', a), ('#5c1726', a), ('#3a0f18', a)])))
    c.drawLine(x0, y0, x1, y0, P('#ff8f9c', 0.5 * a, stroke=3))
    c.drawLine(x0, y1, x1, y1, P('#ff8f9c', 0.5 * a, stroke=3))
    rnd = random.Random(seed)
    c.save()
    c.clipRect(skia.Rect(x0, y0, x1, y1))
    for i in range(n):
        x = x0 + (rnd.random() * (x1 - x0) + t * speed * rnd.uniform(0.8, 1.2)) % (x1 - x0 + 120) - 60
        y = y0 + hgt * rnd.uniform(0.2, 0.8) + 8 * math.sin(t * 2 + i)
        r = hgt * 0.13
        ang = t * 40 + i * 30
        c.save()
        c.translate(x, y)
        c.rotate(ang * 0.2)
        c.drawOval(skia.Rect(-r, -r * 0.8, r, r * 0.8), P('#e0334a', a))
        c.drawOval(skia.Rect(-r * 0.5, -r * 0.35, r * 0.5, r * 0.35), P('#a81f33', a))
        c.restore()
        bad = rnd.random() < co
        for kk in range(2):
            dx = (kk - 0.5) * r * 1.1
            c.drawCircle(x + dx, y - r * 0.95, r * 0.32, P(SMOKE if bad else ACC, a))
    c.restore()


def cilia(c, x0, x1, y, t, k=1.0, a=1.0, mucus=0.0):
    """airway lining seen from the side: hair-like cilia; k = how many work (0 flat and still, 1 all waving)."""
    c.drawRect(skia.Rect(x0, y, x1, y + 90), P(shader=lin(0, y, 0, y + 90, [('#f0a7b2', a), ('#b85d6e', a)])))
    n = int((x1 - x0) / 16)
    rnd = random.Random(6)
    for i in range(n):
        x = x0 + 8 + i * 16
        alive = rnd.random() < k
        L = (60 if alive else 26) + rnd.uniform(-6, 6)
        sw = math.sin(t * 7 - i * 0.45) * (16 if alive else 0) + (0 if alive else rnd.uniform(-14, 14))
        q = skia.Path()
        q.moveTo(x, y)
        q.quadTo(x + sw * 0.3, y - L * 0.6, x + sw, y - L)
        c.drawPath(q, P('#ffd8de' if alive else '#8c7d74', a, stroke=4))
    if mucus > 0:
        off = (t * 90 * k) % 160
        for i in range(int((x1 - x0) / 160) + 2):
            mx = x0 + i * 160 + off
            if mx < x1:
                c.drawOval(skia.Rect(mx - 34, y - 96, mx + 34, y - 70), P('#d7d0a8', 0.7 * a * mucus))


def callout(c, x0, y0, x1, y1, label, a=1.0, color=None, align='left', size=34):
    color = color or ACC
    c.drawCircle(x0, y0, 7, P(color, a))
    c.drawLine(x0, y0, x1, y1, P(color, 0.85 * a, stroke=3))
    w = tw(label, size, 'black')
    if align == 'left':
        bx0 = x1
    else:
        bx0 = x1 - w - 40
    rrect(c, bx0, y1 - size * 0.9, bx0 + w + 40, y1 + size * 0.45, 12, P('#04100f', 0.8 * a))
    rrect(c, bx0, y1 - size * 0.9, bx0 + w + 40, y1 + size * 0.45, 12, P(color, 0.9 * a, stroke=2.5))
    text(c, label, bx0 + 20, y1 + size * 0.1, size, 'black', INK, a, align='left')


# ---------------- data ----------------
def counter(c, s, x, y, size=220, color=INK, a=1.0, label=None, label_col=None, shadow=0.5):
    text(c, s, x, y, size, 'anton', color, a, shadow=shadow)
    if label:
        text(c, label, x, y + size * 0.42, max(30, size * 0.2), 'black', label_col or DIM, a)


def day_card(c, tag, x, y, s=1.0, k=1.0, sub=None, a=1.0):
    """calendar page: a header strip in ACC, the tag big. k = pop-in 0..1."""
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
    words = tag.split(' ', 1)
    if len(words) == 2:
        text(c, words[0], 0, -128, 52, 'black', '#05140c', a)
        size = 190
        while tw(words[1], size, 'anton') > 400 and size > 80:
            size -= 10
        text(c, words[1], 0, 90, size, 'anton', '#0b1c1f', a)
    else:
        size = 150
        while tw(tag, size, 'anton') > 400 and size > 60:
            size -= 10
        text(c, tag, 0, 70, size, 'anton', '#0b1c1f', a)
    if sub:
        text(c, sub, 0, 160, 34, 'black', '#5b6b70', a)
    c.restore()


def timeline(c, x0, x1, y, marks, cur=0.0, a=1.0, size=30):
    """marks: list of labels evenly spaced; cur: progress in mark units (0 = first mark)."""
    n = len(marks)
    step = (x1 - x0) / max(1, n - 1)
    c.drawLine(x0, y, x1, y, P('#ffffff', 0.18 * a, stroke=10))
    xe = x0 + clamp(cur / max(1, n - 1)) * (x1 - x0)
    c.drawLine(x0, y, xe, y, P(ACC, a, stroke=10))
    for i, m in enumerate(marks):
        x = x0 + i * step
        done = i <= cur + 1e-6
        c.drawCircle(x, y, 16, P(ACC if done else '#1a2c30', a))
        c.drawCircle(x, y, 16, P(ACC if done else '#5b6e74', a, stroke=3))
        text(c, m, x, y + 62, size, 'black', INK if done else DIM, a)
    glow_dot(c, xe, y, 7, ACC, a, flare=False)


def meter(c, x, y, w, frac, label='', value='', color=None, a=1.0, h=46, track='#ffffff'):
    color = color or ACC
    rrect(c, x, y, x + w, y + h, h / 2, P(track, 0.12 * a))
    if frac > 0.002:
        rrect(c, x, y, x + max(h, w * clamp(frac)), y + h, h / 2, P(color, a))
    if label:
        text(c, label, x, y - 18, 34, 'black', INK, a, align='left')
    if value:
        text(c, value, x + w, y - 18, 40, 'anton', color, a, align='right')


def compare(c, x, y, w, rows, k=1.0, a=1.0, gap=130):
    """rows: [(label, frac, value_text, color), ...] horizontal bars that grow with k."""
    for i, (label, frac, val, colr) in enumerate(rows):
        kk = eout(clamp(k * 1.4 - i * 0.25))
        meter(c, x, y + i * gap, w, frac * kk, label, val if kk > 0.6 else '', colr, a * clamp(kk * 3))


def ring(c, x, y, r, frac, label='', color=None, a=1.0, width=26, value=None):
    color = color or ACC
    c.drawCircle(x, y, r, P('#ffffff', 0.12 * a, stroke=width))
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), -90, 360 * clamp(frac), False, P(color, a, stroke=width))
    text(c, value if value is not None else '%d%%' % round(frac * 100), x, y + r * 0.22, r * 0.62, 'anton', INK, a)
    if label:
        text(c, label, x, y + r + 70, 36, 'black', DIM, a)


def person_icon(c, x, y, s, color, a=1.0):
    c.drawCircle(x, y - 13 * s, 6 * s, P(color, a))
    rrect(c, x - 8 * s, y - 5 * s, x + 8 * s, y + 13 * s, 6 * s, P(color, a))


def people(c, x, y, cols, rows, hi, k=1.0, color=None, s=3.0, gapx=None, gapy=None, a=1.0, base='#3b4c52'):
    """grid of person icons centred at (x, y); the first `hi` light up in color as k goes 0..1."""
    color = color or ACC
    gapx = gapx or s * 26
    gapy = gapy or s * 40
    n = cols * rows
    x0 = x - (cols - 1) * gapx / 2
    y0 = y - (rows - 1) * gapy / 2
    lit = int(round(hi * clamp(k)))
    for i in range(n):
        cx_ = x0 + (i % cols) * gapx
        cy_ = y0 + (i // cols) * gapy
        person_icon(c, cx_, cy_, s, color if i < lit else base, a)


def craving(c, x0, y0, x1, y1, t, k=1.0, a=1.0, waves=7, decay=0.75):
    """cravings over time: waves that come and go and get smaller. k reveals left to right."""
    p = skia.Path()
    xe = lerp(x0, x1, clamp(k))
    first = True
    x = x0
    while x <= xe:
        u = (x - x0) / (x1 - x0)
        phase = u * waves
        env = decay ** phase
        yv = max(0.0, math.sin(math.pi * (phase % 1.0))) ** 1.6 * env
        yy = y1 - yv * (y1 - y0)
        if first:
            p.moveTo(x, yy)
            first = False
        else:
            p.lineTo(x, yy)
        x += 3
    c.drawLine(x0, y1, x1, y1, P('#ffffff', 0.25 * a, stroke=3))
    c.drawPath(p, P(WARN, 0.3 * a, stroke=12, blur=6))
    c.drawPath(p, P(WARN, a, stroke=5))


def coins(c, x, y, n, k=1.0, s=1.0, a=1.0, per=12):
    """stacks of coins growing with k (n coins in total, `per` per stack)."""
    shown = int(n * clamp(k))
    stacks = (n + per - 1) // per
    for i in range(shown):
        st, h_ = divmod(i, per)
        cx_ = x + (st - (stacks - 1) / 2) * 92 * s
        cy_ = y - h_ * 14 * s
        c.drawOval(skia.Rect(cx_ - 40 * s, cy_ - 12 * s, cx_ + 40 * s, cy_ + 12 * s), P('#a77b17', a))
        c.drawOval(skia.Rect(cx_ - 40 * s, cy_ - 17 * s, cx_ + 40 * s, cy_ + 7 * s), P('#f2c94c', a))
        c.drawOval(skia.Rect(cx_ - 26 * s, cy_ - 13 * s, cx_ + 26 * s, cy_ + 3 * s), P('#d9a92a', a, stroke=2))


# ---------------- objects (generic, never a brand) ----------------
def cig(c, x, y, L=420, rot=0.0, snap=0.0, lit=0.0, a=1.0, t=0.0):
    """plain cigarette, centre (x, y). snap 0..1 breaks it in half; lit adds a dim ember (no smoke plumes)."""
    w = L * 0.09
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for side in (-1, 1):
        c.save()
        if snap > 0:
            c.translate(side * snap * L * 0.08, snap * L * 0.04)
            c.rotate(side * snap * 18)
        if side == -1:
            rrect(c, -L / 2, -w / 2, -L / 2 + L * 0.26, w / 2, 3, P('#d9a066', a))
            for k in range(5):
                xx = -L / 2 + 10 + k * L * 0.05
                c.drawCircle(xx, -w * 0.15 + (k % 2) * w * 0.3, 2.4, P('#b97c43', a))
            c.drawRect(skia.Rect(-L / 2 + L * 0.26, -w / 2, -2 if snap > 0 else 0, w / 2), P('#f4f1ea', a))
        else:
            c.drawRect(skia.Rect(2 if snap > 0 else 0, -w / 2, L / 2, w / 2), P('#f4f1ea', a))
            if lit > 0:
                c.drawRect(skia.Rect(L / 2 - L * 0.03, -w / 2, L / 2, w / 2), P('#6d6158', a))
                c.drawCircle(L / 2 + 2, 0, w * 0.55, P('#ff7a2e', a * lit * (0.6 + 0.3 * math.sin(t * 9)), blur=w * 0.4))
        c.drawRect(skia.Rect(-L / 2, -w / 2, L / 2, -w / 2 + 2), P('#ffffff', 0.4 * a))
        c.restore()
    c.restore()


def vape(c, x, y, s=1.0, rot=0.0, a=1.0):
    """plain rectangular e-cigarette (no logo)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -40, -160, 40, 160, 22, P(shader=lin(-40, 0, 40, 0, [('#5d6b78', a), ('#2c343d', a)])))
    rrect(c, -22, -205, 22, -150, 12, P('#1b2026', a))
    rrect(c, -18, 40, 18, 120, 8, P('#7fd6e8', 0.6 * a))
    c.drawCircle(0, -100, 9, P('#9feaff', a))
    c.restore()


def cup(c, x, y, s=1.0, t=0.0, steam=1.0, a=1.0, color='#e9e4dc'):
    """plain mug, (x, y) = bottom centre."""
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
    c.drawOval(skia.Rect(-88, -200, 88, -178), P('#4a2c17', a))
    if steam > 0:
        for i in range(3):
            q = skia.Path()
            bx = -40 + i * 40
            q.moveTo(bx, -210)
            for j in range(1, 6):
                q.lineTo(bx + 14 * math.sin(t * 2 + j + i), -210 - j * 26)
            c.drawPath(q, P('#ffffff', 0.25 * a * steam, stroke=8))
    c.restore()


def glass(c, x, y, s=1.0, fill_=0.6, a=1.0, liquid='#d9a441'):
    """plain tumbler, (x, y) = bottom centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(-80, -220)
    p.lineTo(80, -220)
    p.lineTo(66, 0)
    p.lineTo(-66, 0)
    p.close()
    if fill_ > 0:
        c.save()
        c.clipPath(p, doAntiAlias=True)
        c.drawRect(skia.Rect(-90, -220 * fill_, 90, 0), P(liquid, 0.85 * a))
        c.restore()
    c.drawPath(p, P('#dff4ff', 0.18 * a))
    c.drawPath(p, P('#ffffff', 0.7 * a, stroke=4))
    c.drawLine(-58, -200, -48, -30, P('#ffffff', 0.35 * a, stroke=6))
    c.restore()


def phone(c, x, y, s=1.0, t=0.0, glow=1.0, a=1.0, screen=None):
    """plain smartphone, centre (x, y); screen(c, x0, y0, x1, y1) draws on the display."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        c.drawCircle(0, 0, 260, P('#7fd6ff', 0.18 * glow * a, blur=60))
    rrect(c, -110, -220, 110, 220, 30, P('#141a20', a))
    rrect(c, -98, -205, 98, 205, 22, P(mix('#0e1820', '#2a6f8a', glow), a))
    if screen:
        c.save()
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-98, -205, 98, 205), 22, 22), doAntiAlias=True)
        screen(c, -98, -205, 98, 205)
        c.restore()
    rrect(c, -30, -198, 30, -186, 6, P('#05080b', a))
    c.restore()


def bed(c, x, y, s=1.0, a=1.0):
    """simple bed, (x, y) = floor centre."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rrect(c, -300, -120, 300, -40, 16, P('#2c3e63', a))
    rrect(c, -300, -150, 300, -110, 16, P('#d9dfeb', a))
    rrect(c, -330, -230, -290, 0, 10, P('#3a2a20', a))
    rrect(c, 290, -170, 330, 0, 10, P('#3a2a20', a))
    rrect(c, -280, -190, -150, -140, 20, P('#f1f4f9', a))
    c.restore()


def cross(c, x, y, r, k=1.0, color=None, a=1.0, width=18):
    color = color or WARN
    if k <= 0:
        return
    c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), -90, 360 * clamp(k * 1.6), False, P(color, a, stroke=width))
    if k > 0.6:
        f = clamp((k - 0.6) / 0.4)
        d = r * 0.707
        c.drawLine(x - d, y - d, lerp(x - d, x + d, f), lerp(y - d, y + d, f), P(color, a, stroke=width))


def check(c, x, y, s, k=1.0, color=None, a=1.0):
    color = color or ACC
    p = skia.Path()
    p.moveTo(x - 0.5 * s, y)
    mx, my = x - 0.15 * s, y + 0.35 * s
    p.lineTo(lerp(x - 0.5 * s, mx, clamp(k * 2)), lerp(y, my, clamp(k * 2)))
    if k > 0.5:
        p.lineTo(lerp(mx, x + 0.55 * s, clamp(k * 2 - 1)), lerp(my, y - 0.45 * s, clamp(k * 2 - 1)))
    c.drawPath(p, P(color, a, stroke=s * 0.18))


def sparkle(c, x, y, r, t=0.0, a=1.0, color=None):
    color = color or ACC
    k = 0.6 + 0.4 * math.sin(t * 5 + x * 0.01)
    p = skia.Path()
    p.moveTo(x, y - r * k)
    p.quadTo(x, y, x + r * k, y)
    p.quadTo(x, y, x, y + r * k)
    p.quadTo(x, y, x - r * k, y)
    p.quadTo(x, y, x, y - r * k)
    c.drawPath(p, P(color, a))
    c.drawCircle(x, y, r * 0.9, P(color, 0.2 * a, blur=r * 0.4))


def clock(c, x, y, r, t=0.0, speed=1.0, a=1.0, color=INK):
    c.drawCircle(x, y, r, P('#0b1c1f', 0.9 * a))
    c.drawCircle(x, y, r, P(color, a, stroke=r * 0.07))
    for i in range(12):
        ang = i * math.pi / 6
        c.drawLine(x + math.sin(ang) * r * 0.8, y - math.cos(ang) * r * 0.8, x + math.sin(ang) * r * 0.9,
                   y - math.cos(ang) * r * 0.9, P(color, a, stroke=r * 0.04))
    m = t * speed * 2 * math.pi
    c.drawLine(x, y, x + math.sin(m) * r * 0.75, y - math.cos(m) * r * 0.75, P(ACC, a, stroke=r * 0.05))
    c.drawLine(x, y, x + math.sin(m / 12) * r * 0.5, y - math.cos(m / 12) * r * 0.5, P(color, a, stroke=r * 0.07))
    c.drawCircle(x, y, r * 0.06, P(color, a))


# ---------------- poses for engine.person() ----------------
def pose_breathe(t, k=1.0):
    s = 0.5 + 0.5 * math.sin(t * 1.4)
    return dict(larm=12 + 10 * s * k, larm2=8 + 6 * s * k, rarm=-12 - 10 * s * k, rarm2=-8 - 6 * s * k)


POSE_ARMS_UP = dict(larm=160, larm2=170, rarm=-160, rarm2=-170)
POSE_HEAD_DOWN = dict(larm=-10, larm2=-30, rarm=10, rarm2=30)
