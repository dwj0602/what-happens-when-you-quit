"""Rich stylized 2D historical biography visual kit for "Your Life As..." (Skia).

Provides:
  - 8 warm/cinematic era color palettes (no dreary flat dark-teal backgrounds)
  - Continuously animated atmospheric backdrops (god-rays, drifting embers/dust/sparks, parallax horizons)
  - Iconic era architecture & landmarks (Tesla coils, NY harbor, Colosseum, castles, pyramids, Victorian London, ships, steppe)
  - Dramatic rim-lit historical figure silhouettes (inventor, gladiator, executioner, queen, sweep, khan, plague_doctor, samurai, pirate, soldier)
  - Procedural animated historical parchment maps with compass rose & progressive dashed routes
  - Era timeline HUD (Year + Age progression)
  - Engineered 25%/50%/75% high-contrast visual payoff hero frames (for YouTube unverified auto-thumbnails)
  - Deterministic fallback scene builder so no episode ever crashes on missing/broken generated scenes
"""
import math
import skia

from engine import (
    W, H, P, col, mix, lin, rad, text, tw, wrap,
    clamp, lerp, ss, eout, eio, back, noise1,
    fill, vgrad, rrect,
)


def circ(c, x, y, r, color='#ffffff', a=1.0, stroke=None):
    c.drawCircle(float(x), float(y), float(r), P(color, a, stroke=stroke))


def line(c, x0, y0, x1, y1, color='#ffffff', width=3.0, a=1.0):
    c.drawLine(float(x0), float(y0), float(x1), float(y1), P(color, a, stroke=width))


def poly(c, pts, color='#ffffff', a=1.0, stroke=None):
    p = skia.Path()
    p.moveTo(float(pts[0][0]), float(pts[0][1]))
    for px, py in pts[1:]:
        p.lineTo(float(px), float(py))
    p.close()
    c.drawPath(p, P(color, a, stroke=stroke))

# ---------- 8 Cinematic Era Palettes ----------
ERA_PALETTES = {
    'industrial': {
        'sky': ['#161A30', '#33284A', '#9E5A3C', '#E09A4F'],
        'ground': '#1E1A26',
        'mid': '#342A3E',
        'accent': '#F5B731',
        'accent2': '#5CE1FF',
        'rim': '#FFE28A',
        'parchment': '#F3E5C8',
        'ink': '#2A1F18',
        'particle': 'spark',
    },
    'medieval': {
        'sky': ['#1B141A', '#472221', '#A64B2A', '#E68A3E'],
        'ground': '#1A1314',
        'mid': '#352120',
        'accent': '#F2B84B',
        'accent2': '#E05A3F',
        'rim': '#FFD07B',
        'parchment': '#EFE0BE',
        'ink': '#2B1B14',
        'particle': 'ember',
    },
    'ancient': {
        'sky': ['#132442', '#3B4666', '#B57B45', '#F0BA63'],
        'ground': '#2B1E14',
        'mid': '#4E3724',
        'accent': '#FFD166',
        'accent2': '#3CC4B8',
        'rim': '#FFF0B5',
        'parchment': '#F6E7C1',
        'ink': '#302112',
        'particle': 'dust',
    },
    'imperial': {
        'sky': ['#22131D', '#5E242B', '#BA5C37', '#EDA255'],
        'ground': '#1D1417',
        'mid': '#3E2326',
        'accent': '#F4C44E',
        'accent2': '#D64545',
        'rim': '#FFE394',
        'parchment': '#F4E5C6',
        'ink': '#2B1816',
        'particle': 'ember',
    },
    'victorian': {
        'sky': ['#181D26', '#333842', '#826444', '#D49E57'],
        'ground': '#17191E',
        'mid': '#2C2F36',
        'accent': '#F7C45F',
        'accent2': '#8AB4C9',
        'rim': '#FFE199',
        'parchment': '#EDE0C4',
        'ink': '#23201B',
        'particle': 'soot',
    },
    'renaissance': {
        'sky': ['#1B2238', '#523645', '#BD6D46', '#F0AE5B'],
        'ground': '#231A19',
        'mid': '#452E2A',
        'accent': '#F6C958',
        'accent2': '#D4574A',
        'rim': '#FFE8A3',
        'parchment': '#F5E7C9',
        'ink': '#2E1E16',
        'particle': 'dust',
    },
    'nautical': {
        'sky': ['#0E2233', '#1D4459', '#6C695B', '#D9944E'],
        'ground': '#0C1A26',
        'mid': '#193245',
        'accent': '#F4C152',
        'accent2': '#6FD3E8',
        'rim': '#FFE49E',
        'parchment': '#EFE2C5',
        'ink': '#1B252E',
        'particle': 'rain',
    },
    'steppe': {
        'sky': ['#1E1630', '#5E2D3D', '#C2643B', '#F2A852'],
        'ground': '#221714',
        'mid': '#452B22',
        'accent': '#FFD15C',
        'accent2': '#E86A42',
        'rim': '#FFE9A8',
        'parchment': '#F2E2C0',
        'ink': '#2D1C14',
        'particle': 'dust',
    },
}


def palette(era='industrial'):
    return ERA_PALETTES.get((era or 'industrial').lower(), ERA_PALETTES['industrial'])


def infer_era(text_hint=''):
    s = (text_hint or '').lower()
    if any(k in s for k in ('tesla', 'edison', 'curie', 'apollo', 'ww1', 'trench', 'industrial', '188', '189', '190', '191', '196')):
        return 'industrial'
    if any(k in s for k in ('medieval', 'executioner', 'plague', 'alchemist', 'castle', 'nuremberg', '134', '147', '155', '163')):
        return 'medieval'
    if any(k in s for k in ('cleopatra', 'egypt', 'pyramid', 'spartan', 'aztec', 'ancient', 'bc', 'nile')):
        return 'ancient'
    if any(k in s for k in ('roman', 'gladiator', 'caesar', 'marcus', 'aurelius', 'napoleon', 'samurai', 'emperor', 'colosseum')):
        return 'imperial'
    if any(k in s for k in ('victorian', 'chimney', 'mudlark', 'london', 'thames', '184', '185', '186')):
        return 'victorian'
    if any(k in s for k in ('leonardo', 'da vinci', 'florence', 'renaissance')):
        return 'renaissance'
    if any(k in s for k in ('titanic', 'pirate', 'nassau', 'viking', 'ship', 'sea', 'harbor', 'ocean')):
        return 'nautical'
    if any(k in s for k in ('genghis', 'khan', 'mongol', 'silk road', 'steppe', 'desert')):
        return 'steppe'
    return 'industrial'


def infer_archetype(text_hint=''):
    s = (text_hint or '').lower()
    if any(k in s for k in ('tesla', 'edison', 'curie', 'scientist', 'inventor', 'apollo')):
        return 'inventor'
    if any(k in s for k in ('gladiator', 'spartan', 'roman', 'caesar', 'marcus')):
        return 'gladiator'
    if any(k in s for k in ('executioner', 'medieval', 'alchemist')):
        return 'executioner'
    if any(k in s for k in ('cleopatra', 'queen', 'egypt', 'pharaoh')):
        return 'queen'
    if any(k in s for k in ('chimney', 'sweep', 'mudlark', 'victorian')):
        return 'sweep'
    if any(k in s for k in ('genghis', 'khan', 'mongol', 'silk road')):
        return 'khan'
    if any(k in s for k in ('plague', 'doctor')):
        return 'plague_doctor'
    if any(k in s for k in ('samurai', 'ronin', 'japan')):
        return 'samurai'
    if any(k in s for k in ('pirate', 'nassau', 'viking', 'titanic', 'stoker')):
        return 'pirate'
    return 'soldier'


def infer_landmark(text_hint='', era='industrial'):
    s = (text_hint or '').lower()
    if any(k in s for k in ('tesla', 'coil', 'lightning', 'electric', 'colorado', 'wardenclyffe')):
        return 'tesla_lab'
    if any(k in s for k in ('new york', 'harbor', 'steamship', 'ellis', 'titanic', 'boat', 'ship', 'pirate', 'viking')):
        return 'ny_harbor' if 'new york' in s or 'tesla' in s else 'galleon'
    if any(k in s for k in ('colosseum', 'gladiator', 'rome', 'caesar', 'marcus')):
        return 'colosseum'
    if any(k in s for k in ('pyramid', 'egypt', 'cleopatra', 'alexandria', 'nile', 'aztec')):
        return 'pyramids'
    if any(k in s for k in ('victorian', 'london', 'chimney', 'thames', 'mudlark')):
        return 'victorian_street'
    if any(k in s for k in ('florence', 'leonardo', 'renaissance')):
        return 'florence'
    if any(k in s for k in ('genghis', 'steppe', 'mongol', 'silk road')):
        return 'steppe_camp'
    if any(k in s for k in ('castle', 'medieval', 'executioner', 'plague', 'alchemist', 'samurai')):
        return 'castle'
    defaults = {
        'industrial': 'tesla_lab',
        'medieval': 'castle',
        'ancient': 'pyramids',
        'imperial': 'colosseum',
        'victorian': 'victorian_street',
        'renaissance': 'florence',
        'nautical': 'galleon',
        'steppe': 'steppe_camp',
    }
    return defaults.get(era, 'tesla_lab')


# ---------- Animated Atmospheric Backdrops ----------
def era_backdrop(c, era='industrial', t=0.0, mood='drama', w=W, h=H, horizon=0.70, bright=False):
    """Rich multi-layered warm cinematic historical backdrop with continuous subtle motion.
    bright=True (thumbnails): daylight version of the era palette, so the payoff art reads bright, never dusk/dark."""
    pal = palette(era)
    sky = pal['sky']
    if bright:
        # lift the dusk sky toward a bright daylight sky and warm horizon, keeping each era's hue
        sky = [mix(sky[0], '#6FB7EE', 0.88), mix(sky[1], '#A9D6F5', 0.85),
               mix(sky[2], '#FFD98A', 0.70), mix(sky[3], '#FFE7A8', 0.55)]
    # Sky gradient
    c.drawRect(skia.Rect(0, 0, w, h), P(shader=lin(0, 0, 0, h * (horizon + 0.15), sky, [0.0, 0.36, 0.72, 1.0])))

    # Warm sun / moon / storm glow near horizon
    gx = w * (0.52 + 0.04 * math.sin(t * 0.25))
    gy = h * (horizon - 0.14)
    glow_r = max(w, h) * 0.42
    glow_col = pal['accent2'] if mood == 'electric' else pal['rim']
    c.drawRect(skia.Rect(0, 0, w, h), P(shader=rad(gx, gy, glow_r, [(glow_col, 0.48), (pal['accent'], 0.18), (sky[0], 0.0)], [0.0, 0.42, 1.0])))

    # Sweeping volumetric light rays
    c.save()
    for i in range(5):
        ang = -0.55 + i * 0.26 + 0.04 * math.sin(t * 0.35 + i * 1.3)
        ray_w = w * 0.09
        p = skia.Path()
        p.moveTo(gx, gy - h * 0.1)
        p.lineTo(gx + math.sin(ang) * h * 1.4 - ray_w, h)
        p.lineTo(gx + math.sin(ang) * h * 1.4 + ray_w, h)
        p.close()
        c.drawPath(p, P(glow_col, 0.055 + 0.02 * math.sin(t * 0.9 + i)))
    c.restore()

    # Slow drifting stylized clouds / mist bands
    for i in range(4):
        cx = ((i * w * 0.34 + t * (14 + i * 5)) % (w + 460)) - 230
        cy = h * (0.16 + i * 0.09)
        rw = w * (0.24 + (i % 2) * 0.1)
        rh = h * 0.045
        c.drawOval(skia.Rect(cx - rw, cy - rh, cx + rw, cy + rh), P(pal['rim'], 0.075, blur=24))

    # Distant parallax mountain / terrain ridges
    hy = h * horizon
    for layer_i, (amp, freq, col_hex, alpha, speed) in enumerate([
        (h * 0.09, 0.0022, pal['mid'], 0.65, 6.0),
        (h * 0.055, 0.0038, pal['ground'], 0.92, 12.0),
    ]):
        p = skia.Path()
        p.moveTo(0, h)
        steps = 28
        for k in range(steps + 1):
            px = k * (w / steps)
            py = hy + layer_i * h * 0.045 - abs(noise1((px + t * speed) * freq, layer_i + 3)) * amp
            p.lineTo(px, py)
        p.lineTo(w, h)
        p.close()
        c.drawPath(p, P(col_hex, alpha))

    # Foreground ground plane
    if bright:
        c.drawRect(skia.Rect(0, hy + h * 0.06, w, h), P(shader=lin(0, hy + h * 0.06, 0, h, [mix(pal['ground'], pal['accent'], 0.45), mix(pal['ground'], pal['mid'], 0.5)])))
    else:
        c.drawRect(skia.Rect(0, hy + h * 0.06, w, h), P(shader=lin(0, hy + h * 0.06, 0, h, [pal['ground'], '#09080C'])))

    # Continuous atmospheric particles (embers, dust motes, sparks, soot, rain)
    ptype = pal.get('particle', 'dust')
    count = 36
    for i in range(count):
        seed = i * 37.3
        if ptype == 'rain':
            rx = ((seed * 53 + t * 180) % (w + 120)) - 60
            ry = ((seed * 89 + t * 620) % (h + 120)) - 60
            line(c, rx, ry, rx - 14, ry + 38, pal['accent2'], 2.0, 0.24)
        else:
            px = ((seed * 61 + math.sin(t * 0.7 + i) * 42 + t * (16 if ptype == 'dust' else 24)) % (w + 40)) - 20
            py = h - (((seed * 43 + t * (38 if ptype in ('ember', 'spark') else 18)) % (h + 40)) - 20)
            r = 2.0 + (i % 4) * 1.4
            pcol = pal['accent2'] if (ptype == 'spark' and i % 3 == 0) else pal['accent']
            al = 0.25 + 0.45 * (0.5 + 0.5 * math.sin(t * 3.2 + i))
            circ(c, px, py, r, pcol, al)
            if ptype in ('ember', 'spark') and i % 4 == 0:
                circ(c, px, py, r * 3.2, pcol, al * 0.22)


def lightning_arc(c, x0, y0, x1, y1, color='#5CE1FF', t=0.0, seed=1, width=4.0, a=1.0):
    """Animated branching electrical arc (great for Tesla coils & storms)."""
    if a <= 0.01:
        return
    segs = 10
    pts = [(x0, y0)]
    dx, dy = x1 - x0, y1 - y0
    nx, ny = -dy, dx
    ln = math.hypot(dx, dy) + 1e-6
    nx, ny = nx / ln, ny / ln
    jitter_t = math.floor(t * 14)
    for i in range(1, segs):
        u = i / segs
        amp = math.sin(u * math.pi) * min(55.0, ln * 0.18)
        off = noise1(u * 6.5 + jitter_t * 3.1, seed + i) * amp
        pts.append((x0 + dx * u + nx * off, y0 + dy * u + ny * off))
    pts.append((x1, y1))
    p = skia.Path()
    p.moveTo(*pts[0])
    for px, py in pts[1:]:
        p.lineTo(px, py)
    c.drawPath(p, P(color, 0.35 * a, stroke=width * 3.2, blur=10))
    c.drawPath(p, P(color, 0.85 * a, stroke=width * 1.4))
    c.drawPath(p, P('#FFFFFF', 0.95 * a, stroke=max(1.5, width * 0.55)))


# ---------- Iconic Era Architecture & Landmarks ----------
def era_landmark(c, kind='tesla_lab', x=1320, y=760, scale=1.0, era='industrial', t=0.0, a=1.0):
    pal = palette(era)
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    sil = mix(pal['ground'], '#08070B', 0.35)
    hi = pal['accent']
    hi2 = pal['accent2']

    if kind == 'tesla_lab':
        # Twin copper Tesla coils + glowing arched lab windows
        for dx, h_coil in ((-160, 340), (140, 290)):
            rrect(c, dx - 54, -40, dx + 54, 20, 8, P(sil, a))
            rrect(c, dx - 28, -h_coil, dx + 28, -36, 6, P('#4B3226', a))
            for wy in range(-h_coil + 18, -46, 16):
                line(c, dx - 30, wy, dx + 30, wy, '#C97B3D', 4, 0.85 * a)
            circ(c, dx, -h_coil - 26, 42, '#D9923B', a)
            circ(c, dx - 10, -h_coil - 36, 14, '#FFF2C2', 0.65 * a)
            circ(c, dx, -h_coil - 26, 66, hi2, 0.18 * a)
        # Animated arcs between coils and sky
        pulse = 0.65 + 0.35 * math.sin(t * 9.0)
        lightning_arc(c, -120, -366, 100, -316, hi2, t, seed=11, width=4.2, a=a * pulse)
        lightning_arc(c, -160, -408, -260, -540, hi2, t, seed=23, width=3.0, a=a * 0.75)
        lightning_arc(c, 140, -358, 250, -490, hi, t, seed=37, width=2.8, a=a * 0.65)

    elif kind == 'colosseum':
        # Multi-tiered Roman amphitheater arches
        rrect(c, -300, -240, 300, 10, 12, P(sil, a))
        poly(c, [(-300, -240), (-140, -290), (140, -290), (260, -210), (300, -140), (300, -240)], sil, a)
        for row, ry in enumerate((-215, -145, -75)):
            for i in range(-4, 5):
                ax = i * 62
                if row == 0 and i > 2:
                    continue
                rrect(c, ax - 18, ry, ax + 18, ry + 48, 16, P(hi, (0.35 + 0.15 * math.sin(t * 3 + i)) * a))
        # Warm arena glow
        circ(c, 0, -100, 220, hi, 0.16 * a)

    elif kind == 'castle':
        # Medieval stone fortress with glowing slits & waving banners
        rrect(c, -240, -200, 240, 10, 4, P(sil, a))
        for tx, th, tw_ in ((-210, 310, 88), (-35, 360, 110), (175, 290, 84)):
            rrect(c, tx - tw_ / 2, -th, tx + tw_ / 2, 10, 4, P(sil, a))
            poly(c, [(tx - tw_ / 2 - 10, -th), (tx, -th - 78), (tx + tw_ / 2 + 10, -th)], mix(sil, '#381B1D', 0.4), a)
            # Glowing torchlit window
            rrect(c, tx - 10, -th + 60, tx + 10, -th + 115, 8, P(hi, (0.75 + 0.2 * math.sin(t * 5 + tx)) * a))
            # Banner
            wave = math.sin(t * 4.5 + tx) * 12
            poly(c, [(tx, -th - 78), (tx + 54, -th - 62 + wave), (tx + 44, -th - 42 + wave), (tx, -th - 52)], hi2, a)
        # Gatehouse arch
        rrect(c, -50, -110, 50, 10, 42, P(hi, 0.45 * a))

    elif kind == 'pyramids':
        # Monumental sunlit pyramids
        poly(c, [(-340, 10), (-120, -290), (100, 10)], mix(pal['mid'], '#3D291A', 0.5), a)
        poly(c, [(-120, -290), (100, 10), (-20, 10)], mix(hi, '#9C6B32', 0.55), 0.72 * a)
        poly(c, [(20, 10), (195, -225), (360, 10)], sil, a)
        poly(c, [(195, -225), (360, 10), (265, 10)], mix(hi, '#8E5E2A', 0.55), 0.65 * a)
        # Sun disc behind apex
        circ(c, -120, -290, 95, pal['rim'], 0.25 * a)

    elif kind == 'victorian_street':
        # Pitched roofs, brick chimneys with animated curling smoke, brass gaslamp
        for bx, bw, bh in ((-270, 130, 250), (-135, 145, 310), (15, 135, 270), (155, 140, 230)):
            rrect(c, bx, -bh, bx + bw, 10, 3, P(sil, a))
            poly(c, [(bx - 8, -bh), (bx + bw / 2, -bh - 48), (bx + bw + 8, -bh)], sil, a)
            # Chimney + animated smoke puffs
            cx = bx + bw * 0.72
            rrect(c, cx - 12, -bh - 78, cx + 12, -bh - 16, 2, P(sil, a))
            for k in range(3):
                sy = -bh - 95 - ((t * 28 + k * 42) % 120)
                sx = cx + math.sin(t * 1.6 + k + bx) * 18 + (k * 10)
                circ(c, sx, sy, 16 + k * 7, '#B5A898', (0.22 - k * 0.05) * a)
            # Warm lit windows
            for wy in (-bh + 40, -bh + 110):
                for wx in (bx + 26, bx + bw - 54):
                    rrect(c, wx, wy, wx + 28, wy + 44, 3, P(hi, 0.55 * a))
        # Gaslamp post
        line(c, -15, 10, -15, -180, '#2B2B30', 8, a)
        circ(c, -15, -195, 18, '#FFF0B8', a)
        circ(c, -15, -195, 68, hi, (0.32 + 0.08 * math.sin(t * 7)) * a)

    elif kind in ('ny_harbor', 'galleon'):
        # Ocean waves + dramatic vessel silhouette
        bob = math.sin(t * 2.2) * 8
        c.save()
        c.translate(0, bob)
        # Hull
        poly(c, [(-230, -45), (230, -45), (180, 18), (-190, 18)], sil, a)
        if kind == 'ny_harbor':
            # 1880s steamship funnels & masts
            for fx in (-85, 15):
                rrect(c, fx - 20, -180, fx + 20, -45, 4, P('#382321', a))
                rrect(c, fx - 20, -150, fx + 20, -125, 2, P(hi2, 0.85 * a))
                for k in range(4):
                    sx = fx + 18 + ((t * 45 + k * 42) % 160)
                    sy = -195 - k * 14 + math.sin(t * 2 + k) * 8
                    circ(c, sx, sy, 18 + k * 8, '#D6C8B8', (0.24 - k * 0.04) * a)
            for mx in (-165, 130):
                line(c, mx, -45, mx, -230, sil, 5, a)
            # Glowing portholes
            for px in range(-150, 160, 38):
                circ(c, px, -20, 6, hi, 0.85 * a)
        else:
            # Tall ship masts & billowing sails
            for mx, mh in ((-95, 260), (15, 310), (115, 230)):
                line(c, mx, -45, mx, -mh, sil, 6, a)
                sail = skia.Path()
                sail.moveTo(mx, -mh + 22)
                sail.quadTo(mx + 78 + math.sin(t * 2.5) * 8, -mh + 95, mx + 8, -75)
                sail.lineTo(mx - 42, -90)
                sail.close()
                c.drawPath(sail, P(pal['parchment'], 0.82 * a))
        c.restore()
        # Animated wave crests
        for wi in range(3):
            wy = 12 + wi * 16
            p = skia.Path()
            p.moveTo(-340, wy)
            for wx in range(-340, 360, 40):
                p.lineTo(wx, wy + math.sin(wx * 0.025 + t * 3.0 + wi) * 8)
            c.drawPath(p, P(hi if wi == 0 else hi2, (0.45 - wi * 0.1) * a, stroke=4))

    elif kind == 'florence':
        # Brunelleschi dome + bell tower + cypress silhouettes
        rrect(c, -260, -140, 260, 10, 4, P(sil, a))
        dome = skia.Path()
        dome.moveTo(-125, -140)
        dome.quadTo(-110, -310, 0, -335)
        dome.quadTo(110, -310, 125, -140)
        dome.close()
        c.drawPath(dome, P(mix(pal['mid'], '#8A3B28', 0.5), a))
        rrect(c, -18, -372, 18, -330, 4, P(pal['parchment'], 0.85 * a))
        rrect(c, 155, -280, 215, 10, 4, P(sil, a))
        for cx in (-220, -185, 250):
            c.drawOval(skia.Rect(cx - 14, -180, cx + 14, 10), P('#141A18', a))

    else:  # steppe_camp
        for gx, gs in ((-160, 1.0), (40, 1.25), (210, 0.9)):
            c.drawOval(skia.Rect(gx - 70 * gs, -85 * gs, gx + 70 * gs, 15 * gs), P(sil, a))
            rrect(c, gx - 70 * gs, -42 * gs, gx + 70 * gs, 10, 4, P(sil, a))
            rrect(c, gx - 14 * gs, -36 * gs, gx + 14 * gs, 10, 3, P(hi, 0.7 * a))
        # Campfire glow
        circ(c, -45, 0, 28, hi, (0.7 + 0.25 * math.sin(t * 8)) * a)
        circ(c, -45, -8, 85, hi2, 0.24 * a)

    c.restore()


# ---------- Dramatic Rim-Lit Historical Silhouettes ----------
def hero_figure(c, x, y, scale=1.0, archetype='inventor', era='industrial', t=0.0, facing=1, a=1.0):
    """High-contrast rim-lit stylized historical figure with subtle breathing & cloak motion."""
    pal = palette(era)
    breathe = math.sin(t * 2.4) * 3.5
    sway = math.sin(t * 1.6) * 4.0

    c.save()
    c.translate(x, y + breathe)
    c.scale(scale * facing, scale)

    # Soft cinematic radial rim-light halo behind figure (zero hard edges)
    c.drawCircle(0, -180, 240, P(shader=rad(0, -180, 240, [(pal['rim'], 0.52 * a), (pal['accent'], 0.22 * a), (pal['accent'], 0.0)], [0.0, 0.45, 1.0])))

    body = '#111017'
    rim_stroke = pal['rim']

    # Flowing cloak / coat silhouette
    cloak = skia.Path()
    cloak.moveTo(-42, -230)
    cloak.lineTo(42, -230)
    cloak.cubicTo(78 + sway, -120, 96 + sway * 1.4, -20, 82 + sway, 40)
    cloak.lineTo(-86 - sway * 0.5, 40)
    cloak.cubicTo(-92, -30, -72, -130, -42, -230)
    cloak.close()
    c.drawPath(cloak, P(body, a))
    c.drawPath(cloak, P(rim_stroke, 0.72 * a, stroke=4.5))

    # Shoulders & torso
    rrect(c, -56, -242, 56, -120, 26, P(body, a))
    rrect(c, -56, -242, 56, -120, 26, P(rim_stroke, 0.65 * a, stroke=3.5))

    # Head
    circ(c, 0, -288, 36, body, a)
    c.drawCircle(0, -288, 36, P(rim_stroke, 0.8 * a, stroke=4.0))

    # Archetype-specific iconic headgear & props
    if archetype == 'inventor':
        # Glowing electric orb held aloft
        arm = skia.Path()
        arm.moveTo(42, -210)
        arm.lineTo(108, -245)
        c.drawPath(arm, P(body, a, stroke=24))
        circ(c, 128, -262, 34, pal['accent2'], 0.35 * a)
        circ(c, 128, -262, 16, '#FFFFFF', 0.95 * a)
        lightning_arc(c, 128, -262, 178, -320, pal['accent2'], t, seed=9, width=2.8, a=a)
    elif archetype == 'gladiator':
        # Crested Roman helmet + shield + sword
        poly(c, [(-22, -322), (0, -372), (38, -335), (20, -315)], pal['accent2'], a)
        c.drawOval(skia.Rect(-102, -225, -34, -85), P('#5C3A21', a))
        c.drawOval(skia.Rect(-102, -225, -34, -85), P(pal['accent'], a, stroke=6))
        line(c, 55, -180, 145, -285, '#E4E8F0', 9, a)
        line(c, 42, -195, 72, -165, pal['accent'], 10, a)
    elif archetype == 'executioner':
        # Pointed medieval hood + broad two-handed sword
        poly(c, [(-40, -270), (0, -356), (40, -270)], body, a)
        line(c, 68, -260, 88, 36, '#D9DFE8', 11, a)
        line(c, 42, -205, 100, -205, pal['accent'], 9, a)
    elif archetype == 'queen':
        # Royal Egyptian nemes headdress + golden staff
        poly(c, [(-54, -245), (-38, -332), (38, -332), (54, -245)], '#1B2D4E', a)
        poly(c, [(-54, -245), (-38, -332), (38, -332), (54, -245)], pal['accent'], a, stroke=4.5)
        circ(c, 0, -348, 14, pal['accent'], a)
        line(c, 78, -310, 78, 40, pal['accent'], 7, a)
        circ(c, 78, -322, 16, pal['rim'], a)
    elif archetype == 'plague_doctor':
        # Wide-brim hat + iconic beaked mask + lantern cane
        rrect(c, -62, -316, 62, -304, 4, P(body, a))
        rrect(c, -34, -352, 34, -314, 6, P(body, a))
        poly(c, [(26, -296), (92, -276), (26, -270)], pal['parchment'], a)
        circ(c, 18, -292, 9, pal['accent'], a)
        line(c, 84, -255, 92, 40, '#3C2A1E', 7, a)
        circ(c, 84, -255, 22, pal['accent'], (0.75 + 0.2 * math.sin(t * 6)) * a)
    elif archetype == 'khan':
        # Fur-trimmed conical helmet + curved saber
        poly(c, [(-42, -308), (0, -365), (42, -308)], '#3B251B', a)
        rrect(c, -44, -314, 44, -298, 6, P(pal['accent'], a))
        saber = skia.Path()
        saber.moveTo(54, -185)
        saber.quadTo(132, -230, 152, -318)
        c.drawPath(saber, P('#E8EDF5', a, stroke=9))
    elif archetype == 'samurai':
        # Kabuto crescent helmet + katana
        poly(c, [(-48, -296), (0, -340), (48, -296)], '#1E1B24', a)
        poly(c, [(-38, -356), (0, -326), (38, -356), (0, -338)], pal['accent'], a)
        line(c, 48, -175, 165, -295, '#EEF2F8', 8, a)
    elif archetype == 'pirate':
        # Tricorn hat + cutlass
        poly(c, [(-64, -304), (0, -352), (64, -304)], body, a)
        line(c, -64, -304, 64, -304, pal['accent'], 4, a)
        line(c, 52, -175, 148, -268, '#E4E8F0', 9, a)
    elif archetype == 'sweep':
        # Flat cap + long chimney sweep brush
        rrect(c, -42, -324, 46, -308, 6, P('#2B2624', a))
        line(c, 66, -345, 78, 40, '#6B4D35', 7, a)
        circ(c, 66, -352, 28, '#231F1E', a)
        circ(c, 66, -352, 28, pal['accent'], 0.55 * a, stroke=3)
    else:  # soldier
        # Helmet + banner spear
        rrect(c, -40, -325, 40, -296, 16, P('#2F352E', a))
        line(c, 74, -355, 74, 40, '#5A4634', 7, a)
        poly(c, [(74, -355), (144, -332 + sway), (74, -306)], pal['accent2'], a)

    c.restore()


# ---------- Procedural Animated Historical Maps ----------
def history_map(c, x, y, w, h, waypoints, progress=1.0, era='industrial', title='', t=0.0, a=1.0):
    """Stylized antique parchment map with animated compass rose & progressive dashed route."""
    if a <= 0.01:
        return
    pal = palette(era)
    c.save()
    c.translate(x, y)

    # Drop shadow + parchment board
    rrect(c, 10, 12, w + 10, h + 12, 18, P('#000000', 0.45 * a, blur=18))
    rrect(c, 0, 0, w, h, 16, P(shader=lin(0, 0, w, h, [pal['parchment'], mix(pal['parchment'], '#C8A978', 0.45)])))
    rrect(c, 0, 0, w, h, 16, P('#6A4D2E', 0.9 * a, stroke=5))
    rrect(c, 12, 12, w - 12, h - 12, 10, P('#8C6A42', 0.55 * a, stroke=2))

    # Lat/lon cartography grid
    for gx in range(1, 6):
        line(c, w * gx / 6, 16, w * gx / 6, h - 16, '#8B6D48', 1.2, 0.22 * a)
    for gy in range(1, 4):
        line(c, 16, h * gy / 4, w - 16, h * gy / 4, '#8B6D48', 1.2, 0.22 * a)

    # Stylized organic landmass washes
    land1 = [(w * 0.06, h * 0.24), (w * 0.28, h * 0.16), (w * 0.46, h * 0.34), (w * 0.38, h * 0.72), (w * 0.14, h * 0.78)]
    land2 = [(w * 0.56, h * 0.22), (w * 0.88, h * 0.18), (w * 0.94, h * 0.58), (w * 0.76, h * 0.84), (w * 0.58, h * 0.66)]
    poly(c, land1, '#D6BA8A', 0.65 * a)
    poly(c, land2, '#D2B482', 0.65 * a)

    # Compass rose (bottom-right)
    cx, cy = w - 68, h - 68
    c.save()
    c.translate(cx, cy)
    c.rotate(math.sin(t * 0.9) * 3.0)
    circ(c, 0, 0, 32, '#8C6A42', 0.25 * a)
    for ang in (0, 90, 180, 270):
        c.save()
        c.rotate(ang)
        poly(c, [(0, -34), (8, 0), (-8, 0)], '#A63A2B' if ang == 0 else '#4A3520', 0.85 * a)
        c.restore()
    c.restore()

    # Title ribbon
    if title:
        tw_ = tw(title.upper(), 28, 'black')
        rrect(c, 26, 22, 54 + tw_, 64, 8, P('#2B1D14', 0.88 * a))
        text(c, title.upper(), 40, 52, 28, 'black', pal['accent'], a, align='left')

    # Progressive dashed route between waypoints [(nx, ny, label, year), ...]
    pts = [(24 + wp[0] * (w - 48), 72 + wp[1] * (h - 110), wp[2], wp[3] if len(wp) > 3 else '') for wp in waypoints]
    if len(pts) >= 2:
        total_segs = len(pts) - 1
        prog = clamp(progress) * total_segs
        for i in range(total_segs):
            seg_p = clamp(prog - i)
            if seg_p <= 0:
                break
            x0, y0 = pts[i][0], pts[i][1]
            x1, y1 = lerp(x0, pts[i + 1][0], seg_p), lerp(y0, pts[i + 1][1], seg_p)
            # Dashed red/gold cartography trail
            steps = max(4, int(math.hypot(x1 - x0, y1 - y0) / 16))
            for k in range(0, steps, 2):
                u0, u1 = k / steps, min(1.0, (k + 1) / steps)
                line(c, lerp(x0, x1, u0), lerp(y0, y1, u0), lerp(x0, x1, u1), lerp(y0, y1, u1), '#B33225', 5.0, a)

    # Waypoint pins & labels
    for i, (px, py, lbl, yr) in enumerate(pts):
        vis = 1.0 if len(pts) == 1 else clamp((progress * (len(pts) - 1) - (i - 0.35)) * 2.5)
        if vis <= 0.01:
            continue
        pulse = 1.0 + 0.25 * math.sin(t * 5.0 + i)
        circ(c, px, py, 16 * pulse, '#B33225', 0.25 * vis * a)
        circ(c, px, py, 9, '#B33225', vis * a)
        circ(c, px, py, 4, '#FFF3D1', vis * a)
        tag = f"{lbl} ({yr})" if yr else lbl
        text(c, tag, px, py - 18, 22, 'xbold', pal['ink'], vis * a, stroke=3, stroke_col=pal['parchment'])

    c.restore()


# ---------- Era Timeline HUD ----------
def era_hud(c, level, name, tag=None, total=8, era='industrial', a=1.0, t=0.0):
    """Sleek chronological Year/Age timeline bar (top-left, compact, warm antique gold)."""
    if a <= 0.01:
        return
    pal = palette(era)
    x, y = 52, 54
    label = (tag or f'STAGE {level}').upper()
    lw = tw(label, 38, 'anton')
    bx = x + max(168, lw + 26)
    seg_w = 22
    seg_gap = 6
    bar_end = bx + total * (seg_w + seg_gap) + 12
    name_w = tw(name.upper(), 22, 'bold')
    box_r = max(bar_end, bx + name_w + 18)

    rrect(c, x - 20, y - 26, box_r, y + 60, 14, P('#120E0D', 0.62 * a))
    rrect(c, x - 20, y - 26, box_r, y + 60, 14, P(pal['accent'], 0.35 * a, stroke=2))
    text(c, label, x, y + 16, 38, 'anton', pal['accent'], a, align='left')

    for i in range(total):
        x0 = bx + i * (seg_w + seg_gap)
        if i < level - 1:
            rrect(c, x0, y - 3, x0 + seg_w, y + 11, 3, P(pal['accent'], a))
        elif i == level - 1:
            pulse = 0.72 + 0.28 * math.sin(t * 5.0)
            rrect(c, x0, y - 3, x0 + seg_w, y + 11, 3, P('#FFFFFF', a * pulse))
            rrect(c, x0 - 2, y - 5, x0 + seg_w + 2, y + 13, 4, P(pal['accent'], a * 0.7, stroke=2))
        else:
            rrect(c, x0, y - 3, x0 + seg_w, y + 11, 3, P('#FFFFFF', 0.22 * a))

    text(c, name.upper(), bx, y + 46, 22, 'bold', '#F3EBDD', a, align='left')


# ---------- Engineered 25% / 50% / 75% Visual Payoff Hero Frame ----------
def fit_headline_words(text_in, max_words=4, max_chars=28):
    """Trim headline to 2-4 uppercase words at whole-word boundaries (never clip mid-word)."""
    words = [w for w in str(text_in or '').strip().split() if w]
    if not words:
        return ''
    out = []
    cur_len = 0
    for w in words[:max_words]:
        add = len(w) + (1 if out else 0)
        if out and cur_len + add > max_chars:
            break
        out.append(w)
        cur_len += add
    return ' '.join(out).upper()


def payoff_hero_frame(c, era='industrial', archetype='inventor', landmark='tesla_lab',
                      badge='1884 • AGE 28', headline_text='4 CENTS IN NEW YORK',
                      t=0.0, w=W, h=H):
    """High-contrast, clickable full-frame historical payoff scene engineered for YouTube's
    auto-thumbnail picker at 25%, 50%, and 75% marks on unverified channels.
    Max 3 visual elements: bright era backdrop + >=40%-height hero & landmark + bold 2-4 word headline
    in upper-left/top safe zone (strictly clear of bottom-right timestamp corner).
    NEVER dark, NEVER blank, NEVER clips words mid-text."""
    pal = palette(era)
    # Element 1: Vibrant warm/dramatic era backdrop (bright sky, rich contrast)
    era_backdrop(c, era=era, t=t, mood='electric' if era == 'industrial' else 'drama', w=w, h=h, horizon=0.74, bright=True)

    # Element 2: Iconic era landmark on the right third + oversized rim-lit hero figure (>=40% frame height)
    era_landmark(c, kind=landmark, x=w * 0.74, y=h * 0.79, scale=w / 1920.0 * 1.15, era=era, t=t, a=0.94)
    hero_figure(c, x=w * 0.28, y=h * 0.90, scale=w / 1920.0 * 1.92, archetype=archetype, era=era, t=t, facing=1, a=1.0)

    # Element 3: Bold 2-4 word uppercase headline in upper-left/top safe zone (never near bottom-right timestamp)
    sc_f = h / 1080.0
    badge_clean = fit_headline_words(badge, max_words=4, max_chars=22)
    if badge_clean:
        bsz = int(round(36 * sc_f))
        bw = tw(badge_clean, bsz, 'black')
        while bw > w * 0.42 and bsz > int(round(22 * sc_f)):
            bsz -= 2
            bw = tw(badge_clean, bsz, 'black')
        bh = int(round(56 * sc_f))
        rrect(c, w * 0.055, h * 0.10, w * 0.055 + bw + 44 * sc_f, h * 0.10 + bh, 12 * sc_f, P(pal['accent'], 0.96))
        text(c, badge_clean, w * 0.055 + 22 * sc_f, h * 0.10 + bh * 0.72, bsz, 'black', '#14100D', 1.0, align='left')

    ht = fit_headline_words(headline_text, max_words=4, max_chars=26)
    if ht:
        max_w = w * 0.56
        hsz = int(round(98 * sc_f))
        # Ensure no single word ever exceeds max_w (zero mid-word clipping)
        longest = max(ht.split(), key=len)
        while tw(longest, hsz, 'anton') > max_w and hsz > int(round(52 * sc_f)):
            hsz -= 4
        lines = wrap(ht, hsz, max_w, 'anton')[:2]
        # Shrink slightly if wrapping dropped words so the full 2-4 word headline renders intact
        while ' '.join(lines).strip() != ht and hsz > int(round(52 * sc_f)):
            hsz -= 4
            lines = wrap(ht, hsz, max_w, 'anton')[:2]
        yy = h * 0.285
        for ln in lines:
            text(c, ln, w * 0.055, yy, hsz, 'anton', '#FFFFFF', 1.0, align='left',
                 stroke=max(6, int(round(13 * sc_f))), stroke_col='#0D0A09', shadow=0.68)
            yy += int(round(hsz * 1.12))


# ---------- Deterministic Fallback Scene Synthesizer ----------
def build_fallback_scene(sc, era='industrial', topic='', total_scenes=8):
    """Returns draw(c, t) for any scene if Gemini scenes.py omits or fails on a scene ID."""
    hint = ' '.join([topic or '', sc.get('name') or '', sc.get('tag') or '', sc.get('fact') or ''])
    sc_era = era or infer_era(hint)
    arch = infer_archetype(hint)
    lmark = infer_landmark(hint, sc_era)
    tag = sc.get('tag') or (f"STAGE {sc.get('level', 1)}" if sc.get('level', 0) >= 1 else 'PROLOGUE')
    name = sc.get('name') or topic or 'A LIFE IN HISTORY'
    waypoints = [
        (0.16, 0.65, 'ORIGIN', ''),
        (0.48, 0.36, tag.split('•')[0].strip()[:14], ''),
        (0.82, 0.52, name.split()[0].upper()[:12], ''),
    ]

    def draw(c, t):
        dur = max(1.0, sc['end'] - sc['start'])
        p = clamp(t / dur)
        # Smooth camera pan & subtle Ken Burns zoom (zero static holds)
        z = lerp(1.0, 1.09, eio(p))
        ox = math.sin(t * 0.38) * 28
        oy = math.cos(t * 0.29) * 14
        c.save()
        c.translate(W / 2 + ox, H / 2 + oy)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=sc_era, t=t, w=W, h=H)
        era_landmark(c, kind=lmark, x=W * 0.72, y=H * 0.76, scale=1.12, era=sc_era, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.85, scale=1.45, archetype=arch, era=sc_era, t=t)
        c.restore()

        # Animated historical map card in the middle third of the scene
        map_a = ss(dur * 0.28, dur * 0.36, t) * (1.0 - ss(dur * 0.74, dur * 0.82, t))
        if map_a > 0.01:
            mp = clamp((t - dur * 0.30) / max(1.0, dur * 0.42))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp,
                        era=sc_era, title=name[:28], t=t, a=map_a)

    return draw
