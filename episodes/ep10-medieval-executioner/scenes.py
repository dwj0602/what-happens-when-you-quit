# FILE: scenes.py
"""1920x1080 30fps scenes for Your Life As a Medieval Executioner in 16th-Century Nuremberg."""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'medieval'

def scene_intro(C):
    """Frame 0 opens immediately on vivid action (<=8-10s cold open, NO slow title card)."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        z = lerp(1.04, 1.16, eout(p))
        ox = math.sin(t * 2.2) * 18
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='castle', x=W * 0.72, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28 + t * 14, y=H * 0.88, scale=1.62, archetype='executioner', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1100, 150, 1850, 255, 16, P('#120E0D', 0.82 * a))
            text(c, 'NUREMBERG SCAFFOLD', 1475, 212, 40, 'anton', '#E8A838', a)
    return draw

def _generic_medieval_scene(C, title_text, landmark_kind='castle'):
    waypoints = [(0.18, 0.64, 'NUREMBERG', ''), (0.52, 0.42, 'PILLORY', ''), (0.82, 0.38, 'SCAFFOLD', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.85) * 42 + (li % 3 - 1) * 24
        z = lerp(1.02, 1.14, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama' if li % 2 == 0 else 'electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind=landmark_kind, x=W * 0.72, y=H * 0.78, scale=1.12 + 0.04 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.26 + 0.03 * (li % 4)), y=H * 0.88, scale=1.52, archetype='executioner', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 5:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 5)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp, era=ERA, title=title_text, t=t, a=0.95)
        elif li >= 6:
            line(c, W * 0.30, H * 0.44, W * 0.70, H * 0.30, color='#E8A838', width=5.0, a=0.8)
    return draw

def scene_c1(C):
    return _generic_medieval_scene(C, 'OUTCAST BIRTH', 'castle')

def scene_c2(C):
    return _generic_medieval_scene(C, 'ANATOMY LEDGER', 'cathedral')

def scene_c3(C):
    return _generic_medieval_scene(C, 'FIRST BLADE', 'gallows')

def scene_c4(C):
    return _generic_medieval_scene(C, 'STREETS OF FEAR', 'castle')

def scene_c5(C):
    return _generic_medieval_scene(C, 'SECRET HEALER', 'cathedral')

def scene_c6(C):
    return _generic_medieval_scene(C, 'FRANZ SCHMIDT DIARY', 'castle')

def scene_c7(C):
    return _generic_medieval_scene(C, 'FINAL STROKE', 'gallows')

def scene_c8(C):
    return _generic_medieval_scene(C, 'IMPERIAL PARDON', 'cathedral')

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='renaissance', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='cathedral', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='renaissance', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='inventor', era='renaissance', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'STEP INTO THE RENAISSANCE', 960, 296, 46, 'anton', '#FFFFFF', a)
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
