# FILE: scenes.py
"""Roman Gladiator documentary scenes.py: immersive second-person historical narrative, bright ancient Rome visuals, dynamic per-line motion, abrupt binge outro."""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'ancient'

def scene_intro(C):
    """Frame 0 opens immediately on vivid action (<=8-10s cold open, NO slow title card)."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        # Instant camera push-in from Frame 0
        z = lerp(1.04, 1.18, eout(p))
        ox = math.sin(t * 2.5) * 16
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.2, era=ERA, t=t)
        hero_figure(c, x=W * 0.3 + t * 10, y=H * 0.88, scale=1.65, archetype='gladiator', era=ERA, t=t)
        c.restore()
        # Visual beat on second line
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1120, 160, 1860, 260, 16, P('#120E0D', 0.8 * a))
            text(c, '10 YEARS TO FREEDOM', 1490, 222, 42, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    waypoints = [(0.15, 0.65, 'GERMANIA', ''), (0.45, 0.5, 'CAPUA', ''), (0.8, 0.35, 'ROME', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.7) * 35 + (li % 3 - 1) * 20
        z = lerp(1.02, 1.15, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama' if li % 2 == 0 else 'electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum' if li < 5 else 'arena', x=W * 0.72, y=H * 0.78, scale=1.1 + 0.03 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.25 + 0.02 * (li % 4)), y=H * 0.88, scale=1.5, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='CAPTIVITY MARCH', t=t, a=0.95)
    return draw

def scene_c2(C):
    waypoints = [(0.2, 0.7, 'LUDUS', ''), (0.5, 0.4, 'KITCHEN', ''), (0.8, 0.3, 'GYM', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.cos(t * 0.8) * 30 + (li % 2) * 15
        z = lerp(1.03, 1.16, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='arena', x=W * 0.7, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.52, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 7:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 7)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.48, H * 0.18, W * 0.46, H * 0.5, waypoints, progress=mp, era=ERA, title='BARRACKS TRAINING', t=t, a=0.95)
    return draw

def scene_c3(C):
    waypoints = [(0.2, 0.7, 'CELLAR', ''), (0.5, 0.45, 'LIFT', ''), (0.85, 0.35, 'ARENA', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.9) * 40
        z = lerp(1.0, 1.18, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.75, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.55, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.44, H * 0.18, W * 0.48, H * 0.52, waypoints, progress=mp, era=ERA, title='COLOSSEUM ASCENT', t=t, a=0.95)
    return draw

def scene_c4(C):
    waypoints = [(0.2, 0.65, 'MATCH 1', ''), (0.5, 0.45, 'MATCH 2', ''), (0.8, 0.35, 'MATCH 3', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.sin(t * 0.75) * 25
        z = lerp(1.02, 1.14, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='arena', x=W * 0.72, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.52, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.5, waypoints, progress=mp, era=ERA, title='COMBAT ODDS', t=t, a=0.95)
    return draw

def scene_c5(C):
    waypoints = [(0.2, 0.7, 'SUBURA', ''), (0.5, 0.45, 'FORUM', ''), (0.82, 0.32, 'PALATINE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 0.8) * 35
        z = lerp(1.04, 1.16, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.16, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.58, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.44, H * 0.18, W * 0.48, H * 0.52, waypoints, progress=mp, era=ERA, title='STREET FAME', t=t, a=0.95)
    return draw

def scene_c6(C):
    waypoints = [(0.2, 0.68, 'ARENA', ''), (0.5, 0.42, 'BANK', ''), (0.8, 0.35, 'SENATE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.sin(t * 0.7) * 30
        z = lerp(1.02, 1.15, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='arena', x=W * 0.72, y=H * 0.78, scale=1.14, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.52, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 7:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 7)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.5, waypoints, progress=mp, era=ERA, title='BUYING FREEDOM', t=t, a=0.95)
    return draw

def scene_c7(C):
    waypoints = [(0.2, 0.7, 'PODIUM', ''), (0.5, 0.45, 'GATES', ''), (0.82, 0.32, 'VILLA', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.85) * 30
        z = lerp(1.03, 1.16, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.6, archetype='gladiator', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.44, H * 0.18, W * 0.48, H * 0.52, waypoints, progress=mp, era=ERA, title='THE RUDIS', t=t, a=0.95)
    return draw

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='ancient', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='ancient', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='gladiator', era='ancient', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'STEP INTO THE ARENA', 960, 296, 48, 'anton', '#FFFFFF', a)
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
    'outro': scene_outro
}
