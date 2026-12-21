# FILE: scenes.py
"""Bright, animated historykit scenes.py for Episode 9: Your Life As Nikola Tesla."""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'industrial'

def scene_intro(C):
    """Cold open: immediate historical action, dynamic lighting and camera push-in."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        z = lerp(1.04, 1.16, eout(p))
        ox = math.sin(t * 2.2) * 18
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='tesla_lab', x=W * 0.72, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28 + t * 14, y=H * 0.88, scale=1.62, archetype='inventor', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            lightning_arc(c, W * 0.34, H * 0.42, W * 0.72, H * 0.34, '#5CE1FF', t, seed=3, width=5.0)
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1180, 170, 1820, 265, 16, P('#120E0D', 0.78 * a))
            text(c, 'LIGHTNING AND AC POWER', 1500, 232, 42, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    """1856 • AGE 0: Smiljan Storm."""
    waypoints = [(0.18, 0.68, 'SMILJAN', ''), (0.50, 0.45, 'CROATIA', ''), (0.85, 0.35, 'EUROPE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.8) * 36 + (li % 3 - 1) * 20
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama' if li % 2 == 0 else 'electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='tesla_lab', x=W * 0.72, y=H * 0.78, scale=1.12 + 0.03 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.26 + 0.02 * (li % 4)), y=H * 0.88, scale=1.52, archetype='inventor', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp, era=ERA, title='BORN IN A THUNDERSTORM', t=t, a=0.95)
        elif li >= 7:
            lightning_arc(c, W * 0.28, H * 0.40, W * 0.72, H * 0.32, '#E8A838', t, seed=li + 1, width=4.5)
    return draw

def scene_c2(C):
    """1873 • AGE 17: Graz University."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.cos(t * 0.7) * 25
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='study', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='university', x=W * 0.68, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.30, y=H * 0.88, scale=1.55, archetype='inventor', era=ERA, t=t)
        c.restore()
        if li % 2 == 1:
            rrect(c, 1100, 120, 1850, 210, 14, P('#0b1020', 0.82))
            text(c, 'PHOTOGRAPHIC MEMORY', 1475, 172, 38, 'anton', '#5CE1FF', 1.0)
    return draw

def scene_c3(C):
    """1884 • AGE 28: New York Arrival."""
    waypoints = [(0.15, 0.72, 'EUROPE', ''), (0.50, 0.45, 'ATLANTIC', ''), (0.85, 0.38, 'NEW YORK', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.9) * 32
        z = lerp(1.02, 1.14, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='ship', x=W * 0.75, y=H * 0.78, scale=1.2, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.55, archetype='inventor', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.50, H * 0.52, waypoints, progress=mp, era=ERA, title='FOUR CENTS IN POCKET', t=t, a=0.95)
    return draw

def scene_c4(C):
    """1886 • AGE 30: Ditch Digging."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        shake_x = math.sin(t * 12.0) * (3 if li % 2 == 1 else 0)
        z = lerp(1.01, 1.10, eio(p))
        c.save()
        c.translate(W / 2 + shake_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='factory', x=W * 0.70, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.35, y=H * 0.88, scale=1.5, archetype='worker', era=ERA, t=t)
        c.restore()
        if li >= 5:
            rrect(c, 1120, 140, 1840, 230, 14, P('#120E0D', 0.85))
            text(c, 'TWO DOLLARS A DAY', 1480, 192, 40, 'anton', '#E8A838', 1.0)
    return draw

def scene_c5(C):
    """1893 • AGE 37: World's Fair Glory."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.6) * 40
        z = lerp(1.02, 1.15, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='expo_hall', x=W * 0.72, y=H * 0.78, scale=1.25, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.6, archetype='inventor', era=ERA, t=t)
        c.restore()
        if li % 2 == 1:
            lightning_arc(c, W * 0.30, H * 0.35, W * 0.75, H * 0.28, '#5CE1FF', t, seed=li, width=5.0)
    return draw

def scene_c6(C):
    """1899 • AGE 43: Colorado Springs Storms."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        shake_mag = 6 if li % 2 == 0 else 2
        sx = math.sin(t * 18.0) * shake_mag
        sy = math.cos(t * 14.0) * shake_mag
        z = lerp(1.03, 1.18, eio(p))
        c.save()
        c.translate(W / 2 + sx, H / 2 + sy)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='tesla_lab', x=W * 0.74, y=H * 0.78, scale=1.22, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.62, archetype='inventor', era=ERA, t=t)
        c.restore()
        lightning_arc(c, W * 0.22, H * 0.25, W * 0.78, H * 0.35, '#5CE1FF', t, seed=li + 5, width=6.5)
    return draw

def scene_c7(C):
    """1912 • AGE 56: Decline and Obsession."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.5) * 20
        z = lerp(1.02, 1.10, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='factory', x=W * 0.70, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.5, archetype='inventor', era=ERA, t=t)
        c.restore()
        if li >= 6:
            rrect(c, 1100, 140, 1850, 230, 14, P('#120E0D', 0.85))
            text(c, 'WARDENCLIFFE LOST', 1475, 192, 38, 'anton', '#E8A838', 1.0)
    return draw

def scene_c8(C):
    """1943 • AGE 86: Room 3327."""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        z = lerp(1.01, 1.08, eio(p))
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='tesla_lab', x=W * 0.72, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.30, y=H * 0.88, scale=1.52, archetype='inventor', era=ERA, t=t)
        c.restore()
        if li >= 7:
            rrect(c, 1100, 140, 1850, 230, 14, P('#120E0D', 0.88))
            text(c, 'ROOM 3327', 1475, 192, 42, 'anton', '#E8A838', 1.0)
    return draw

def scene_outro(C):
    """Abrupt next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='industrial', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='factory', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='industrial', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='inventor', era='industrial', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'STEP INTO THE LAB', 960, 296, 48, 'anton', '#FFFFFF', a)
    return draw

BUILDERS = {
    'intro': scene_intro,
    'c1': scene_c1,
    'c2': scene_c2,
    'c3': scene_c3,
    'c4': scene_c4,
    'c5': scene_c5,
    'c6': scene_c6,
    'c7': scene_c7,
    'c8': scene_c8,
    'outro': scene_outro
}
