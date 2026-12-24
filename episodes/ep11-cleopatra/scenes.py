# FILE: scenes.py
"""Scenes for Episode 11: Your Life As Cleopatra: The Last Queen of the Nile."""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'ancient'

def scene_intro(C):
    """Cold open: immediate historical action at t=0.0."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        z = lerp(1.02, 1.15, eout(p))
        ox = math.sin(t * 3.0) * 15
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='pyramid', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28 + t * 10, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1100, 160, 1850, 260, 16, P('#1a1008', 0.85 * a))
            text(c, 'BOUND IN LINEN SACK', 1475, 222, 38, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    """The Marble Cage: Alexandria palace, 51 BC."""
    waypoints = [(0.18, 0.65, 'ALEXANDRIA', ''), (0.50, 0.45, 'PALACE', ''), (0.82, 0.35, 'THRONE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.7) * 35 + (li % 3 - 1) * 20
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * (0.28 + 0.02 * (li % 4)), y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 5:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 5)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='PALACE CORRIDORS', t=t, a=0.95)
    return draw

def scene_c2(C):
    """Exile in the Sand: Arabian desert, 48 BC."""
    waypoints = [(0.2, 0.7, 'ALEXANDRIA', ''), (0.5, 0.5, 'DESERT', ''), (0.8, 0.4, 'CAMP', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 0.8) * 30
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='pyramid', x=W * 0.72, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='ARABIAN BORDER', t=t, a=0.95)
    return draw

def scene_c3(C):
    """The Linen Sack: Meeting Julius Caesar, 48 BC."""
    waypoints = [(0.2, 0.6, 'HARBOR', ''), (0.5, 0.5, 'PALACE', ''), (0.8, 0.4, 'CAESAR', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.9) * 25
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='THE ROYAL QUARTERS', t=t, a=0.95)
    return draw

def scene_c4(C):
    """Golden Barge in Rome: 46-44 BC."""
    waypoints = [(0.2, 0.6, 'OSTIA', ''), (0.5, 0.5, 'TIBER', ''), (0.8, 0.4, 'ROME', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.7) * 35
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='UP THE TIBER', t=t, a=0.95)
    return draw

def scene_c5(C):
    """The Golden Meeting: Tarsus, 41 BC."""
    waypoints = [(0.2, 0.6, 'MEDITERRANEAN', ''), (0.5, 0.5, 'RIVER', ''), (0.8, 0.4, 'TARSUS', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 0.8) * 30
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='colosseum', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='MEETING ANTONY', t=t, a=0.95)
    return draw

def scene_c6(C):
    """Catastrophe at Actium: 31 BC."""
    waypoints = [(0.2, 0.6, 'GREECE', ''), (0.5, 0.5, 'ACTIUM', ''), (0.8, 0.4, 'EGYPT', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.85) * 40
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='pyramid', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='NAVAL RETREAT', t=t, a=0.95)
    return draw

def scene_c7(C):
    """The Final Hour: 30 BC."""
    waypoints = [(0.2, 0.6, 'ALEXANDRIA', ''), (0.5, 0.5, 'MAUSOLEUM', ''), (0.8, 0.4, 'LEGACY', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 0.75) * 30
        z = lerp(1.0, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='pyramid', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='queen', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 6:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.18, W * 0.50, H * 0.54, waypoints, progress=mp, era=ERA, title='FINAL STAND', t=t, a=0.95)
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
