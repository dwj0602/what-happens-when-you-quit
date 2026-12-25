# FILE: scenes.py
"""Your Life As Genghis Khan: From Frozen River Exile to Master of the World"""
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
        z = lerp(1.04, 1.18, eout(p))
        ox = math.sin(t * 2.4) * 22
        c.save()
        c.translate(W / 2 + ox, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='castle', x=W * 0.74, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28 + t * 16, y=H * 0.88, scale=1.65, archetype='warrior', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1160, 160, 1840, 260, 16, P('#0c0d12', 0.82 * a))
            text(c, 'BORN WITH A BLOOD CLOT', 1500, 218, 38, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    """1162 • AGE 0: The Blood Clot Birth"""
    waypoints = [(0.15, 0.65, 'ONON RIVER', ''), (0.50, 0.45, 'STEPPE', ''), (0.85, 0.35, 'CAMP', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.8) * 35 + (li % 3 - 1) * 20
        z = lerp(1.02, 1.12, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='cold' if li % 2 == 0 else 'drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='yurt', x=W * 0.72, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * (0.28 + 0.02 * (li % 4)), y=H * 0.88, scale=1.5, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 3 <= li <= 7:
            mp = clamp((t - C.ls[3]) / max(1.0, (C.ls[min(len(C.ls)-1, 7)] - C.ls[3]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='ONON RIVER BIRTH', t=t, a=0.92)
    return draw

def scene_c2(C):
    """1171 • AGE 9: Abandoned on the Steppe"""
    waypoints = [(0.2, 0.7, 'BURKHAN', ''), (0.5, 0.5, 'STEPPE', ''), (0.8, 0.3, 'EXILE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.cos(t * 0.9) * 25
        z = lerp(1.03, 1.15, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='camp', x=W * 0.7, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.55, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 4 <= li <= 8:
            mp = clamp((t - C.ls[4]) / max(1.0, (C.ls[min(len(C.ls)-1, 8)] - C.ls[4]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.5, waypoints, progress=mp, era=ERA, title='EXILE ON THE STEPPE', t=t, a=0.92)
    return draw

def scene_c3(C):
    """1178 • AGE 16: The Wooden Cangue Collar"""
    waypoints = [(0.18, 0.6, 'FOREST', ''), (0.52, 0.42, 'MOUNTAINS', ''), (0.82, 0.32, 'ESCAPE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 1.1) * 30
        z = lerp(1.0, 1.13, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='cold', w=W, h=H, horizon=0.7)
        era_landmark(c, kind='castle', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.52, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 5 <= li <= 9:
            mp = clamp((t - C.ls[5]) / max(1.0, (C.ls[min(len(C.ls)-1, 9)] - C.ls[5]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='CAPTIVITY & ESCAPE', t=t, a=0.92)
    return draw

def scene_c4(C):
    """1184 • AGE 22: Rescuing Borte"""
    waypoints = [(0.15, 0.68, 'CAMP', ''), (0.5, 0.45, 'RIVER', ''), (0.85, 0.35, 'MERKIT', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.sin(t * 0.85) * 38
        z = lerp(1.02, 1.15, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='yurt', x=W * 0.72, y=H * 0.78, scale=1.14, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.58, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 4 <= li <= 9:
            mp = clamp((t - C.ls[4]) / max(1.0, (C.ls[min(len(C.ls)-1, 9)] - C.ls[4]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.5, waypoints, progress=mp, era=ERA, title='RESCUING BORTE', t=t, a=0.92)
    return draw

def scene_c5(C):
    """1206 • AGE 44: Crowned Khagan"""
    waypoints = [(0.2, 0.65, 'STEPPE', ''), (0.5, 0.4, 'KURULTAI', ''), (0.8, 0.3, 'EMPIRE', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.sin(t * 0.7) * 20
        z = lerp(1.02, 1.16, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='castle', x=W * 0.74, y=H * 0.78, scale=1.2, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 4 <= li <= 9:
            mp = clamp((t - C.ls[4]) / max(1.0, (C.ls[min(len(C.ls)-1, 9)] - C.ls[4]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='THE GREAT KURULTAI', t=t, a=0.92)
    return draw

def scene_c6(C):
    """1219 • AGE 57: The Khwarazmian Vengeance"""
    waypoints = [(0.15, 0.7, 'MONGOLIA', ''), (0.5, 0.45, 'SILK ROAD', ''), (0.85, 0.3, 'KHWARAZM', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_x = math.cos(t * 1.0) * 35
        z = lerp(1.03, 1.18, eio(p))
        c.save()
        c.translate(W / 2 + pan_x, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='castle', x=W * 0.72, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.6, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 4 <= li <= 9:
            mp = clamp((t - C.ls[4]) / max(1.0, (C.ls[min(len(C.ls)-1, 9)] - C.ls[4]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.5, waypoints, progress=mp, era=ERA, title='WESTWARD CAMPAIGN', t=t, a=0.92)
    return draw

def scene_c7(C):
    """1227 • AGE 65: The Secret Burial"""
    waypoints = [(0.2, 0.6, 'WESTERN XIA', ''), (0.5, 0.4, 'ALTAY', ''), (0.8, 0.3, 'BURKHAN', '')]
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        pan_y = math.sin(t * 0.75) * 22
        z = lerp(1.02, 1.14, eio(p))
        c.save()
        c.translate(W / 2, H / 2 + pan_y)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='cold', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='yurt', x=W * 0.74, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.55, archetype='warrior', era=ERA, t=t)
        c.restore()
        if 4 <= li <= 9:
            mp = clamp((t - C.ls[4]) / max(1.0, (C.ls[min(len(C.ls)-1, 9)] - C.ls[4]) + 2.0))
            history_map(c, W * 0.45, H * 0.16, W * 0.5, H * 0.52, waypoints, progress=mp, era=ERA, title='FINAL RIDE', t=t, a=0.92)
    return draw

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='ancient', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='ancient', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='gladiator', era='ancient', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#0c0d12', 0.84 * a))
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
