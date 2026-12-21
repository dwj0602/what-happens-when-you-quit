"""Render the episode's scenes to build/scenes_out/NN_<id>.mp4 (one file per scene, 1920x1080, 30 fps).

Usage:
  python engine/render.py EP                       # all scenes, 2 processes
  python engine/render.py EP --scenes hook,c1      # only some scenes
  python engine/render.py EP --still hook:4.5      # stills -> build/stills/
  python engine/render.py EP --still hook:4.5 --clean
  python engine/render.py EP --payoff              # export 25%/50%/75% auto-thumbnail payoff PNGs
  python engine/render.py EP --sheet               # 3 stills per scene + contact sheets -> build/sheets/
"""
import argparse
import os
import subprocess
import sys
import time

import numpy as np

from common import CHANNEL, episode, timeline

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--scenes', default='all')
ap.add_argument('--still', default=None, help='sid:time,sid:time')
ap.add_argument('--clean', action='store_true', help='stills without captions, HUD and fact cards')
ap.add_argument('--payoff', action='store_true', help='export 25%/50%/75% auto-thumbnail payoff PNGs')
ap.add_argument('--sheet', action='store_true', help='contact sheets of 3 stills per scene')
ap.add_argument('--jobs', type=int, default=2)
A = ap.parse_args()

EP, BUILD, S = episode(A.ep)
T = timeline(BUILD)
import engine  # noqa: E402
from engine import *  # noqa: E402,F401
from scenekit import Ctx  # noqa: E402
import historykit as HK  # noqa: E402
import scenes  # noqa: E402  (the episode's scenes.py)

engine.HIGHLIGHT.update(S.get('highlight', []))
engine.YEL = CHANNEL.get('accent', engine.YEL)
TOTAL = len([s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')])
SCENES = {s['id']: s for s in T['scenes']}
SCENE_META = {s['id']: s for s in S['scenes']}
ORDER = [s['id'] for s in T['scenes']]
FACT_AT = {s['id']: s.get('fact_at') for s in S['scenes']}
FACT_AT.update({k: v for k, v in getattr(scenes, 'FACT_AT', {}).items() if FACT_AT.get(k) is None})

EP_ERA = S.get('era') or HK.infer_era(' '.join([S.get('topic', ''), S.get('title', '')]))
EP_TOPIC = S.get('topic', '')
TOTAL_DUR = float(T.get('total', 600.0))
PAYOFF_MARKS = [TOTAL_DUR * 0.25, TOTAL_DUR * 0.50, TOTAL_DUR * 0.75]
PAYOFF_HALF_WIN = 1.0  # +/- 1.0s around 25%, 50%, 75% marks (crisp payoff flash, never a 6.4s interruption)


def _payoff_blend(t_global):
    """Returns (alpha, mark_idx) if t_global is inside an engineered 25%/50%/75% payoff window."""
    for idx, mark in enumerate(PAYOFF_MARKS):
        dist = abs(t_global - mark)
        if dist <= PAYOFF_HALF_WIN:
            # Crisp 0.25s crossfade in/out around the +/- 1.0s payoff showcase
            edge = PAYOFF_HALF_WIN - dist
            return clamp(edge / 0.25), idx
    return 0.0, -1


def _era_chapter_banner(c, t, sc, era):
    """Sleek non-blocking chapter entrance ribbon (never blacks out the frame like old level_slam)."""
    if t > 1.35:
        return
    inn = eout(t / 0.22)
    out = 1.0 - ss(0.95, 1.32, t)
    a = inn * out
    if a <= 0.01:
        return
    pal = HK.palette(era)
    tag = (sc.get('tag') or f"STAGE {sc['level']}").upper()
    name = (sc.get('name') or '').upper()
    slide = lerp(-60, 0, inn)
    c.save()
    c.translate(0, slide)
    bw = max(tw(tag, 34, 'black'), tw(name, 54, 'anton')) + 90
    bw = min(bw, W - 160)
    x0 = (W - bw) / 2
    y0 = 150
    rrect(c, x0, y0, x0 + bw, y0 + 132, 18, P('#120E0C', 0.84 * a))
    rrect(c, x0, y0, x0 + bw, y0 + 132, 18, P(pal['accent'], 0.85 * a, stroke=3))
    text(c, tag, W / 2, y0 + 44, 32, 'black', pal['accent'], a)
    text(c, name, W / 2, y0 + 106, 52, 'anton', '#FFFFFF', a)
    c.restore()


def build(sid):
    sc = SCENES[sid]
    C = Ctx(sc)
    if sid in scenes.BUILDERS:
        draw = scenes.BUILDERS[sid](C)
    else:
        print('WARN: scenes.py missing builder for %s -> using historykit fallback' % sid, flush=True)
        draw = HK.build_fallback_scene(sc, era=EP_ERA, topic=EP_TOPIC, total_scenes=max(1, TOTAL))
    chunks = []
    for ln in sc['lines']:
        chunks += caption_chunks(ln)
    spans = []
    for i, (s0, e0, words) in enumerate(chunks):
        nxt = chunks[i + 1][0] if i + 1 < len(chunks) else e0 + 0.25
        end = nxt if nxt - e0 < 0.3 else e0 + 0.25
        spans.append((s0 - sc['start'], end - sc['start'], words))
    return sc, C, draw, spans


def frame(c, sc, C, draw, spans, t, clean=False):
    c.clear(skia.ColorBLACK)
    meta = SCENE_META.get(sc['id'], {})
    sc_era = meta.get('era') or EP_ERA
    t_global = sc['start'] + t
    payoff_a, payoff_idx = _payoff_blend(t_global)

    draw(c, t)

    # Engineered 25%/50%/75% high-contrast visual payoff hero frame for unverified auto-thumbnails
    if payoff_a > 0.01:
        hint = ' '.join([EP_TOPIC, sc.get('name') or '', sc.get('tag') or ''])
        arch = meta.get('archetype') or HK.infer_archetype(hint)
        lmark = meta.get('landmark') or HK.infer_landmark(hint, sc_era)
        badge = meta.get('payoff_badge') or sc.get('tag') or ('YOUR LIFE AS ' + EP_TOPIC.upper())
        hl = meta.get('payoff_headline') or sc.get('name') or EP_TOPIC
        if payoff_a >= 0.99:
            HK.payoff_hero_frame(c, era=sc_era, archetype=arch, landmark=lmark, badge=badge, headline_text=hl, t=t)
        else:
            c.saveLayerAlpha(None, int(255 * payoff_a))
            HK.payoff_hero_frame(c, era=sc_era, archetype=arch, landmark=lmark, badge=badge, headline_text=hl, t=t)
            c.restore()

    if clean:
        return

    lvl = sc['level']
    # Suppress HUD and chapter banner during peak payoff showcase so auto-thumbnails are crystal clean
    if lvl >= 1 and not sc.get('close') and payoff_a < 0.5:
        a = ss(0.95, 1.35, t) * (1 - ss(C.dur - 0.5, C.dur - 0.2, t)) * (1.0 - payoff_a)
        HK.era_hud(c, lvl, sc['name'], tag=sc.get('tag'), total=max(1, TOTAL), era=sc_era, a=a, t=t)
        fi = FACT_AT.get(sc['id'])
        if fi is not None and fi < len(C.ls) and sc.get('fact'):
            t0 = C.ls[fi] + 0.25
            end = C.ls[fi + 1] - 0.45 if fi + 1 < len(C.ls) else C.dur - 0.6
            fact_card(c, t - t0, max(3.0, end - t0), sc['fact'])
        _era_chapter_banner(c, t, sc, sc_era)

    for (s0, e0, words) in spans:
        if s0 <= t < e0:
            draw_caption(c, words, t - s0)
            break

    # Short clean transitions (never black out during payoff windows)
    if payoff_a < 0.2:
        fin = 1 - clamp(t / 0.18) if sc['id'] != ORDER[0] else 1 - clamp(t / 0.35)
        fout = ss(C.dur - 0.18, C.dur, t)
        k = max(fin, fout)
        if k > 0:
            fill(c, '#000000', k * 0.85)


def surface():
    arr = np.zeros((H, W, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    return arr, surf, surf.getCanvas()


def still(sid, t, clean=False, outdir=None, fname=None):
    import PIL.Image as I
    sc, C, draw, spans = build(sid)
    arr, surf, c = surface()
    t = min(max(0.0, t), max(0.0, C.dur - 0.05))
    frame(c, sc, C, draw, spans, t, clean)
    outdir = outdir or os.path.join(BUILD, 'stills')
    os.makedirs(outdir, exist_ok=True)
    ext = 'png' if (fname and fname.endswith('.png')) else 'jpg'
    p = os.path.join(outdir, fname or ('%s_%.1f%s.jpg' % (sid, t, '_clean' if clean else '')))
    im = I.fromarray(arr[:, :, :3])
    if ext == 'png':
        im.save(p)
    else:
        im.save(p, quality=92)
    return p


def export_payoff_stills():
    """Render exact PNG frames at 25%, 50%, and 75% of the video for visual inspection."""
    outdir = os.path.join(BUILD, 'stills')
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for pct, mark in ((25, PAYOFF_MARKS[0]), (50, PAYOFF_MARKS[1]), (75, PAYOFF_MARKS[2])):
        target_sc = T['scenes'][0]
        for sc in T['scenes']:
            if sc['start'] <= mark <= sc['end']:
                target_sc = sc
                break
        local_t = max(0.0, min(target_sc['end'] - target_sc['start'] - 0.05, mark - target_sc['start']))
        p = still(target_sc['id'], local_t, clean=False, outdir=outdir, fname='payoff_%d.png' % pct)
        paths.append(p)
        print('PAYOFF %d%% (t=%.1fs, scene=%s) -> %s' % (pct, mark, target_sc['id'], p), flush=True)
    return paths


def render_scene(idx, sid):
    sc, C, draw, spans = build(sid)
    nf = int(round(C.dur * FPS))
    outdir = os.path.join(BUILD, 'scenes_out')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, '%02d_%s.mp4' % (idx, sid))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H),
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    arr, surf, c = surface()
    t0 = time.time()
    for f in range(nf):
        frame(c, sc, C, draw, spans, f / FPS, False)
        proc.stdin.write(arr.tobytes())
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError('ffmpeg failed for %s (rc=%d)' % (sid, rc))
    print('done %02d_%s  %.1fs  (%d f in %.1fs)' % (idx, sid, C.dur, nf, time.time() - t0), flush=True)
    return out


def sheets():
    import PIL.Image as I, PIL.ImageDraw as D
    outdir = os.path.join(BUILD, 'sheets')
    os.makedirs(outdir, exist_ok=True)
    imgs = []
    for sid in ORDER:
        sc = SCENES[sid]
        dur = sc['end'] - sc['start']
        for frac in (0.18, 0.50, 0.82):
            p = still(sid, dur * frac, False, outdir)
            im = I.open(p).resize((640, 360), I.LANCZOS)
            D.Draw(im).rectangle([0, 0, 260, 26], fill=(0, 0, 0))
            D.Draw(im).text((8, 6), '%s  t=%.1fs' % (sid, dur * frac), fill=(255, 220, 90))
            imgs.append(im)
    cols, rows = 3, 4
    per = cols * rows
    for k in range(0, len(imgs), per):
        sheet = I.new('RGB', (cols * 640, rows * 360), (10, 10, 14))
        for j, im in enumerate(imgs[k:k + per]):
            sheet.paste(im, ((j % cols) * 640, (j // cols) * 360))
        sp = os.path.join(outdir, 'sheet_%d.jpg' % (k // per + 1))
        sheet.save(sp, quality=88)
        print('SHEET', sp, flush=True)


if __name__ == '__main__':
    if A.payoff:
        export_payoff_stills()
    elif A.still:
        for item in A.still.split(','):
            sid, tt = item.split(':')
            print(still(sid, float(tt), A.clean))
    elif A.sheet:
        sheets()
    else:
        want = ORDER if A.scenes == 'all' else A.scenes.split(',')
        jobs = [(ORDER.index(sid), sid) for sid in want]
        if A.jobs <= 1 or len(jobs) <= 1:
            for idx, sid in jobs:
                render_scene(idx, sid)
        else:
            from concurrent.futures import ProcessPoolExecutor
            with ProcessPoolExecutor(max_workers=A.jobs) as ex:
                list(ex.map(render_scene, [j[0] for j in jobs], [j[1] for j in jobs]))
