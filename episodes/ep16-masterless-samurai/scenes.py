# FILE: scenes.py
"""Episode 16: Your Life As a Masterless Samurai in 1600 Japan: The Last Blade"""
import math
import skia
from engine import *
from scenekit import *
from historykit import *

ERA = 'feudal'

def scene_intro(C):
    """Frame 0 opens immediately on vivid action (Sekigahara rain & battle)."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        z = lerp(1.04, 1.18, eout(p))
        ox = math.sin(t * 2.5) * 16
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='castle', x=W * 0.75, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.32 + t * 12, y=H * 0.88, scale=1.6, archetype='samurai', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1120, 170, 1860, 265, 16, P('#120E0D', 0.82 * a))
            text(c, 'SEKIGAHARA MUD', 1490, 232, 42, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    """1587 • AGE 7: The Wooden Bokken"""
    waypoints = [(0.2, 0.7, 'PROVINCE', ''), (0.6, 0.4, 'DOJO', ''), (0.85, 0.3, 'KYOTO', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.9) * 35 + (li % 3 - 1) * 20
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='calm' if li < 4 else 'drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='temple', x=W * 0.72, y=H * 0.78, scale=1.1 + 0.03 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.28 + 0.02 * (li % 4)), y=H * 0.88, scale=1.5, archetype='samurai', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='CLAN TRAINING GROUNDS', t=t, a=0.95)
    return draw

def scene_c2(C):
    """1600 • AGE 20: Sekigahara Mud"""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        shake_x = math.sin(t * 12.0) * (4 if li > 4 else 1)
        z = lerp(1.05, 1.15, eio(p))
        c.save()
        c.translate(W / 2 + shake_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='castle', x=W * 0.68, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.35, y=H * 0.88, scale=1.55, archetype='samurai', era=ERA, t=t)
        c.restore()
        if li >= 3 and li % 2 == 1:
            lightning_arc(c, W * 0.25, H * 0.35, W * 0.75, H * 0.45, '#E8A838', t, seed=li, width=5.0)
    return draw

def scene_c3(C):
    """1603 • AGE 23: The Tokaido Road"""
    waypoints = [(0.15, 0.8, 'EICHI', ''), (0.5, 0.5, 'TOKAIDO', ''), (0.85, 0.25, 'EDO', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 0.7) * 30
        z = lerp(1.01, 1.13, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='calm', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='temple', x=W * 0.78, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * (0.25 + t * 0.02), y=H * 0.88, scale=1.5, archetype='samurai', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.52, waypoints, progress=mp, era=ERA, title='THE TOKAIDO HIKE', t=t, a=0.95)
    return draw

def scene_c4(C):
    """1612 • AGE 32: Edo Merchant Quarters"""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.sin(t * 1.2) * 18
        z = lerp(1.03, 1.14, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='market', x=W * 0.7, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.38, y=H * 0.88, scale=1.52, archetype='samurai', era=ERA, t=t)
        c.restore()
        if li >= 4 and li % 2 == 0:
            a = eout((t - C.ls[li]) / 0.25)
            rrect(c, 1150, 160, 1830, 255, 14, P('#120E0D', 0.8 * a))
            text(c, 'EDO NIGHT LIFE', 1490, 218, 38, 'anton', '#E8A838', a)
    return draw

def scene_c5(C):
    """1625 • AGE 45: The Ink Brush"""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.6) * 22
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='calm', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='temple', x=W * 0.72, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.5, archetype='samurai', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 7:
            a = eout((t - C.ls[li]) / 0.25)
            rrect(c, 1180, 180, 1820, 270, 15, P('#120E0D', 0.8 * a))
            text(c, 'CALLIGRAPHY & INK', 1500, 238, 38, 'anton', '#E8A838', a)
    return draw

def scene_c6(C):
    """1638 • AGE 58: Shimabara Smoke"""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        shake_y = math.sin(t * 10.0) * (3 if li > 3 else 1)
        z = lerp(1.04, 1.16, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + shake_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='castle', x=W * 0.75, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.58, archetype='samurai', era=ERA, t=t)
        c.restore()
        if li >= 4:
            lightning_arc(c, W * 0.28, H * 0.4, W * 0.72, H * 0.35, '#E8A838', t, seed=li + 5, width=4.5)
    return draw

def scene_c7(C):
    """1650 • AGE 70: The Closed Country"""
    waypoints = [(0.2, 0.5, 'NAGASAKI', ''), (0.6, 0.4, 'EDO', ''), (0.85, 0.3, 'SAKOKU', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.5) * 25
        z = lerp(1.01, 1.11, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='calm', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='temple', x=W * 0.72, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.35, y=H * 0.88, scale=1.48, archetype='samurai', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 6:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 6)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.52, waypoints, progress=mp, era=ERA, title='SAKOKU BORDERS', t=t, a=0.95)
    return draw

def scene_c8(C):
    """1655 • AGE 75: The Final Bow"""
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='calm', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='temple', x=W * 0.72, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.5, archetype='samurai', era=ERA, t=t)
        c.restore()
        if li >= 5:
            a = eout((t - C.ls[li]) / 0.25)
            rrect(c, 1180, 180, 1820, 270, 15, P('#120E0D', 0.8 * a))
            text(c, 'THE FINAL BOW', 1500, 238, 38, 'anton', '#E8A838', a)
    return draw

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='feudal', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='castle', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='feudal', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='samurai', era='feudal', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'STEP INTO THE SHOGUNATE', 960, 296, 48, 'anton', '#FFFFFF', a)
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
