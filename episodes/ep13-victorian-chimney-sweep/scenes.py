# FILE: scenes.py
"""Complete 10-scene animated historykit engine for Episode 13: Your Life As a Victorian Chimney Sweep in 1848."""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'industrial'

def scene_intro(C):
    """Frame 0 opens immediately on vivid action (<=8-10s cold open, NO slow title card)."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        z = lerp(1.05, 1.18, eout(p))
        ox = math.sin(t * 2.5) * 22
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='factory', x=W * 0.75, y=H * 0.78, scale=1.2, era=ERA, t=t)
        hero_figure(c, x=W * 0.32 + t * 12, y=H * 0.88, scale=1.6, archetype='laborer', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1100, 160, 1850, 260, 16, P('#120E0D', 0.82 * a))
            text(c, 'SIX YEARS OLD & GOING DOWN', 1475, 222, 38, 'anton', '#E8A838', a)
    return draw

def _generic_chapter(C, landmark_kind='factory', archetype='laborer', title='LONDON FLUES'):
    waypoints = [(0.2, 0.7, 'CELLAR', ''), (0.5, 0.4, 'FLUE', ''), (0.8, 0.3, 'ROOF', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.9) * 36 + (li % 3 - 1) * 20
        z = lerp(1.02, 1.15, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama' if li % 2 == 0 else 'electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind=landmark_kind, x=W * 0.72, y=H * 0.78, scale=1.12 + 0.03 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.28 + 0.02 * (li % 4)), y=H * 0.88, scale=1.5, archetype=archetype, era=ERA, t=t)
        c.restore()
        if 2 <= li <= 5:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 5)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp, era=ERA, title=title, t=t, a=0.95)
        elif li >= 6:
            line(c, W * 0.3, H * 0.4, W * 0.7, H * 0.4, color='#E8A838', width=4.0, a=0.8)
    return draw

def scene_c1(C): return _generic_chapter(C, 'factory', 'laborer', 'THE CELLAR SALE')
def scene_c2(C): return _generic_chapter(C, 'factory', 'laborer', 'THE NINE-INCH FLUE')
def scene_c3(C): return _generic_chapter(C, 'factory', 'laborer', 'SOOT SACK BEDS')
def scene_c4(C): return _generic_chapter(C, 'factory', 'laborer', 'STUCK IN THE BRICK')
def scene_c5(C): return _generic_chapter(C, 'factory', 'laborer', 'OUTGROWING THE FLUES')
def scene_c6(C): return _generic_chapter(C, 'factory', 'laborer', 'MECHANICAL BRUSHES')
def scene_c7(C): return _generic_chapter(C, 'factory', 'laborer', 'WHITECHAPEL SLUMS')
def scene_c8(C): return _generic_chapter(C, 'factory', 'laborer', 'THE FINAL LEDGER')

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='industrial', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='factory', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='industrial', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='laborer', era='industrial', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT SURVIVAL CHALLENGE', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'YOUR LIFE AS A COAL MINER', 960, 296, 48, 'anton', '#FFFFFF', a)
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
