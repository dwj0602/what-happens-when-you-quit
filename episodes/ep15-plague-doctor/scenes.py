# FILE: scenes.py
"""Complete scenes.py for Episode 15: Your Life As a Plague Doctor in 1348 (1920x1080, 30fps)."""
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
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.18, era=ERA, t=t)
        hero_figure(c, x=W * 0.28 + t * 14, y=H * 0.88, scale=1.62, archetype='knight', era=ERA, t=t)
        c.restore()
        if len(C.ls) > 1 and t >= C.ls[1]:
            a = eout((t - C.ls[1]) / 0.25)
            rrect(c, 1180, 170, 1820, 265, 16, P('#120E0D', 0.78 * a))
            text(c, '1348 DEATH CART CAPITAL', 1500, 232, 38, 'anton', '#E8A838', a)
    return draw

def scene_c1(C):
    waypoints = [(0.16, 0.68, 'FLORENCE', ''), (0.48, 0.44, 'AVIGNON', ''), (0.84, 0.36, 'VENICE', '')]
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
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.12 + 0.04 * (li % 3), era=ERA, t=t)
        hero_figure(c, x=W * (0.26 + 0.03 * (li % 4)), y=H * 0.88, scale=1.52, archetype='knight', era=ERA, t=t)
        c.restore()
        if 2 <= li <= 5:
            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 5)] - C.ls[2]) + 2.0))
            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp, era=ERA, title='ABANDONED GATES', t=t, a=0.95)
    return draw

def scene_c2(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        z = lerp(1.0, 1.12, eout(p))
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.75, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li % 2 == 1:
            a = eout(clamp((t - C.ls[li]) / 0.3))
            rrect(c, 1200, 150, 1850, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'WAXED BEAK MASK', 1525, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_c3(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(lerp(1.0, 1.08, p), lerp(1.0, 1.08, p))
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.7, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 3:
            a = eout(clamp((t - C.ls[3]) / 0.3))
            rrect(c, 1180, 150, 1840, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'RED CROSS QUARANTINE', 1510, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_c4(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(lerp(1.0, 1.1, eio(p)), lerp(1.0, 1.1, eio(p)))
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.15, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 4:
            a = eout(clamp((t - C.ls[4]) / 0.3))
            rrect(c, 1200, 150, 1850, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'LAST WILL & TESTAMENT', 1525, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_c5(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2 + math.sin(t * 4) * 12, H / 2)
        c.scale(1.05, 1.05)
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.1, era=ERA, t=t)
        hero_figure(c, x=W * 0.35, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 2:
            a = eout(clamp((t - C.ls[2]) / 0.3))
            rrect(c, 1220, 150, 1860, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'COBBLESTONE RIOT', 1540, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_c6(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(lerp(1.02, 1.12, p), lerp(1.02, 1.12, p))
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 3:
            a = eout(clamp((t - C.ls[3]) / 0.3))
            rrect(c, 1220, 150, 1860, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'THE DEATH CART', 1540, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_c7(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(lerp(1.0, 1.08, p), lerp(1.0, 1.08, p))
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.3, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 3:
            a = eout(clamp((t - C.ls[3]) / 0.3))
            rrect(c, 1200, 150, 1850, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'TOWN HALL MAGISTRATES', 1525, 202, 34, 'anton', '#E8A838', a)
    return draw

def scene_c8(C):
    def draw(c, t):
        dur = max(1.0, C.dur)
        li = 0
        for idx, lt in enumerate(C.ls):
            if t >= lt:
                li = idx
        p = clamp(t / dur)
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(lerp(1.0, 1.1, p), lerp(1.0, 1.1, p))
        c.translate(-W / 2, -H / 2)
        era_backdrop(c, era=ERA, t=t, mood='drama', w=W, h=H, horizon=0.72)
        era_landmark(c, kind='cathedral', x=W * 0.72, y=H * 0.78, scale=1.12, era=ERA, t=t)
        hero_figure(c, x=W * 0.32, y=H * 0.88, scale=1.5, archetype='knight', era=ERA, t=t)
        c.restore()
        if li >= 3:
            a = eout(clamp((t - C.ls[3]) / 0.3))
            rrect(c, 1220, 150, 1860, 240, 14, P('#120E0D', 0.8 * a))
            text(c, 'HAZARD STIPEND PAID', 1540, 202, 36, 'anton', '#E8A838', a)
    return draw

def scene_outro(C):
    """Abrupt 5-8s visual next-episode bridge."""
    def draw(c, t):
        p = clamp(t / max(0.1, C.dur))
        era_backdrop(c, era='medieval', t=t, mood='drama', w=W, h=H, horizon=0.74)
        era_landmark(c, kind='cathedral', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='medieval', t=t)
        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='knight', era='medieval', t=t)
        a = eout(t / 0.35)
        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))
        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)
        text(c, 'YOUR LIFE AS A MASTERLESS SAMURAI IN 1600 JAPAN', 960, 296, 38, 'anton', '#FFFFFF', a)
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
