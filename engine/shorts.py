"""Native 9:16 Vertical Shorts Renderer (1080x1920, 30 fps) -> build/short1.mp4 .. shortN.mp4

Usage: python engine/shorts.py EP [--limit N]

Completely replaces the old letterboxed 16:9 chapter crop with a true native 9:16 vertical renderer:
  - 20-38s standalone second-person historical turning-point clips (clean sentence-boundary trim)
  - 0.00s instant visual hook (no static title card blocking frame 0)
  - Full-bleed vertical animated era backdrop + iconic landmark + rim-lit hero figure
  - Bold 4-7 word muted hook header in the upper safe zone
  - Big word-by-word antique-gold highlight captions in the lower-middle safe zone
  - Clean loop-friendly ending + build/shorts.json & preview stills in build/check/
"""
import argparse
import json
import math
import os
import subprocess
import sys

import numpy as np
import PIL.Image as I
import skia

from common import CHANNEL, episode, headline, short_title, timeline

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--limit', type=int, default=0, help='Optional max number of Shorts to render (for fast local tests)')
A = ap.parse_args()

EP, BUILD, S = episode(A.ep)
T = timeline(BUILD)
import engine as E  # noqa: E402
import historykit as HK  # noqa: E402

VW, VH = 1080, 1920
FPS = 30
TARGET_MIN_S = 18.0
TARGET_MAX_S = 38.0

final = os.path.join(BUILD, 'final.mp4')
mix_m4a = os.path.join(BUILD, 'mix.m4a')
audio_src = final if os.path.exists(final) else (mix_m4a if os.path.exists(mix_m4a) else os.path.join(BUILD, 'mix.wav'))
if not os.path.exists(audio_src):
    sys.exit('Missing audio source (build/final.mp4 or build/mix.m4a). Run mix/assemble first.')

by_id = {s['id']: s for s in T['scenes']}
meta_by_id = {s['id']: s for s in S['scenes']}
chapters = [s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')]

N = int(S.get('shorts_count') or CHANNEL.get('shorts_count', 5))
if A.limit > 0:
    N = min(N, A.limit)

# Prefer script.json "shorts" list, else pick the strongest narrative chapters across the arc
pick = [sid for sid in (S.get('shorts') or []) if sid in by_id]
if not pick:
    # Spread across beginning, climax, turning points
    candidates = [s['id'] for s in chapters if (s['end'] - s['start']) >= 15.0]
    if len(candidates) > N:
        step = len(candidates) / N
        pick = [candidates[int(i * step)] for i in range(N)]
    else:
        pick = candidates

EP_ERA = S.get('era') or HK.infer_era(' '.join([S.get('topic', ''), S.get('title', '')]))
EP_TOPIC = S.get('topic', '')
HANDLE = CHANNEL.get('handle', '@YourLifeAsHistory')
os.makedirs(os.path.join(BUILD, 'check'), exist_ok=True)


def _select_clip_window(sc):
    """Trim a chapter cleanly at sentence boundaries into the 20-38s Shorts sweet spot."""
    lines = sc.get('lines') or []
    if not lines:
        dur = min(TARGET_MAX_S, max(16.0, sc['end'] - sc['start']))
        return sc['start'], dur, []
    # Start right when the first line speaks (0.00s instant hook, zero dead air!)
    clip_start = max(sc['start'], lines[0]['start'] - 0.12)
    kept = []
    clip_end = clip_start
    for ln in lines:
        ln_end = ln['start'] + ln['dur']
        if kept and (ln_end - clip_start) > TARGET_MAX_S:
            # Stop at clean sentence boundary once we're past TARGET_MIN_S
            if (clip_end - clip_start) >= TARGET_MIN_S:
                break
        kept.append(ln)
        clip_end = ln_end
    dur = max(15.5, min(56.0, (clip_end - clip_start) + 0.45))
    return clip_start, dur, kept


def _build_word_chunks(lines, clip_start):
    """Build 2-4 word caption chunks with exact per-word start/end timestamps relative to clip_start."""
    chunks = []
    for ln in lines:
        words = [w for w in (ln.get('cap') or '').split() if w]
        if not words:
            continue
        t0 = max(0.0, ln['start'] - clip_start)
        dur = max(0.25, float(ln['dur']))
        # Weight word duration by character length so highlights track natural speech closely
        weights = [max(2, len(w.strip('.,!?;:"\''))) for w in words]
        total_w = float(sum(weights))
        word_spans = []
        cur = t0
        for w, wt in zip(words, weights):
            wd = dur * (wt / total_w)
            word_spans.append((w, cur, cur + wd))
            cur += wd
        # Group into punchy 3-word chunks (2-4 words)
        i = 0
        while i < len(word_spans):
            grp = word_spans[i:i + 3]
            if len(word_spans) - (i + 3) == 1:
                grp = word_spans[i:i + 4]
                i += 4
            else:
                i += 3
            chunks.append((grp[0][1], grp[-1][2] + 0.12, grp))
    return chunks


def _hook_header(sc, meta):
    """Bold 4-7 word muted hook header."""
    raw = meta.get('short_hook') or meta.get('payoff_headline') or sc.get('name') or EP_TOPIC
    words = raw.strip().split()
    if len(words) < 3 and EP_TOPIC:
        raw = f"YOUR LIFE AS {EP_TOPIC}: {raw}"
        words = raw.split()
    return ' '.join(words[:9]).upper()


def _draw_word_captions(c, chunks, t, accent):
    """Big, crisp word-by-word highlight captions in the YouTube Shorts safe zone (y=1330..1490)."""
    active = None
    for s0, e0, grp in chunks:
        if s0 <= t < e0:
            active = grp
            break
    if not active:
        return

    # Measure total width of the chunk
    base_size = 76
    gap = 22
    items = [w.upper() for (w, _, _) in active]
    total_w = sum(E.tw(w, base_size, 'anton') for w in items) + gap * (len(items) - 1)
    while total_w > VW - 170 and base_size > 48:
        base_size -= 4
        total_w = sum(E.tw(w, base_size, 'anton') for w in items) + gap * (len(items) - 1)

    # Dark subtle backing pill for effortless mobile legibility
    cy = 1415
    pad_x, pad_y = 34, 24
    E.rrect(c, (VW - total_w) / 2 - pad_x, cy - base_size * 0.88 - pad_y * 0.5,
            (VW + total_w) / 2 + pad_x, cy + pad_y * 1.1, 22, E.P('#0B0807', 0.68))

    x = (VW - total_w) / 2
    for (w, ws, we), uw in zip(active, items):
        ww = E.tw(uw, base_size, 'anton')
        is_now = (ws <= t <= we + 0.08)
        if is_now:
            pop_k = 1.0 + 0.11 * math.sin(min(1.0, (t - ws) / max(0.08, we - ws)) * math.pi)
            c.save()
            c.translate(x + ww / 2, cy)
            c.scale(pop_k, pop_k)
            E.text(c, uw, 0, 0, base_size, 'anton', accent, 1.0, align='center',
                   stroke=11, stroke_col='#0B0807', shadow=0.65)
            c.restore()
        else:
            col_w = '#FFFFFF' if t > we else '#EDE4D3'
            E.text(c, uw, x + ww / 2, cy, base_size, 'anton', col_w, 0.96, align='center',
                   stroke=9, stroke_col='#0B0807', shadow=0.45)
        x += ww + gap


def _draw_short_frame(c, sc, meta, chunks, t, dur, era, arch, lmark, hook_txt):
    pal = HK.palette(era)
    p = E.clamp(t / max(0.1, dur))

    # 1. Full-bleed native 9:16 animated era scene with continuous Ken Burns motion
    z = E.lerp(1.02, 1.14, E.eio(p))
    ox = math.sin(t * 0.55) * 24
    oy = math.cos(t * 0.42) * 18
    c.save()
    c.translate(VW / 2 + ox, VH / 2 + oy)
    c.scale(z, z)
    c.translate(-VW / 2, -VH / 2)
    HK.era_backdrop(c, era=era, t=t, mood='electric' if era == 'industrial' else 'drama', w=VW, h=VH, horizon=0.66)
    HK.era_landmark(c, kind=lmark, x=VW * 0.56, y=VH * 0.68, scale=1.08, era=era, t=t, a=0.92)
    HK.hero_figure(c, x=VW * 0.42, y=VH * 0.78, scale=1.58, archetype=arch, era=era, t=t, facing=1, a=1.0)
    c.restore()

    # Soft top/bottom readability gradients (preserving vibrant center artwork)
    c.drawRect(skia.Rect(0, 0, VW, 470), E.P(shader=E.lin(0, 0, 0, 470, [('#0B0807', 0.78), ('#0B0807', 0.0)])))
    c.drawRect(skia.Rect(0, 1220, VW, VH), E.P(shader=E.lin(0, 1220, 0, VH, [('#0B0807', 0.0), ('#0B0807', 0.84)])))

    # 2. Top antique-gold playback progress bar
    bar_x, bar_y, bar_w = 64, 96, VW - 128
    E.rrect(c, bar_x, bar_y, bar_x + bar_w, bar_y + 10, 5, E.P('#FFFFFF', 0.22))
    E.rrect(c, bar_x, bar_y, bar_x + bar_w * p, bar_y + 10, 5, E.P(pal['accent'], 0.95))

    # 3. Bold 4-7 word muted hook header (instant frame 0 grab!)
    badge = (sc.get('tag') or f'YOUR LIFE AS {EP_TOPIC}').upper()[:28]
    bw = E.tw(badge, 32, 'black')
    E.rrect(c, VW / 2 - bw / 2 - 26, 144, VW / 2 + bw / 2 + 26, 196, 26, E.P(pal['accent'], 0.96))
    E.text(c, badge, VW / 2, 181, 32, 'black', '#120D0A', 1.0)

    hlines = E.wrap(hook_txt, 74, VW - 120, 'anton')[:2]
    hy = 278
    for ln in hlines:
        E.text(c, ln, VW / 2, hy, 74, 'anton', '#FFFFFF', 1.0, stroke=10, stroke_col='#0B0807', shadow=0.6)
        hy += 82

    # 4. Big word-by-word highlight captions (safe zone)
    _draw_word_captions(c, chunks, t, pal['accent'])

    # 5. Subtle channel handle watermark above YouTube bottom UI
    E.text(c, f'YOUR LIFE AS {EP_TOPIC.upper()}  •  {HANDLE}', VW / 2, 1555, 28, 'bold', '#E8DEC8', 0.78,
           stroke=4, stroke_col='#0B0807')

    # Clean micro-fade at loop tail only (0.00s instant start!)
    if t > dur - 0.22:
        E.fill(c, '#000000', E.clamp((t - (dur - 0.22)) / 0.22) * 0.65)


shorts = []
arr = np.zeros((VH, VW, 4), np.uint8)
surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
c = surf.getCanvas()

for k, sid in enumerate(pick[:N], 1):
    sc = by_id[sid]
    meta = meta_by_id.get(sid, {})
    clip_start, dur, lines = _select_clip_window(sc)
    chunks = _build_word_chunks(lines, clip_start)
    hint = ' '.join([EP_TOPIC, sc.get('name') or '', sc.get('tag') or ''])
    era = meta.get('era') or EP_ERA
    arch = meta.get('archetype') or HK.infer_archetype(hint)
    lmark = meta.get('landmark') or HK.infer_landmark(hint, era)
    hook_txt = _hook_header(sc, meta)

    nf = int(round(dur * FPS))
    out = os.path.join(BUILD, 'short%d.mp4' % k)
    cmd = [
        'ffmpeg', '-y', '-loglevel', 'error',
        '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (VW, VH), '-r', str(FPS), '-i', '-',
        '-ss', '%.3f' % clip_start, '-t', '%.3f' % dur, '-i', audio_src,
        '-map', '0:v:0', '-map', '1:a:0',
        '-af', 'afade=t=in:st=0:d=0.12,afade=t=out:st=%.2f:d=0.25' % max(0.2, dur - 0.25),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS),
        '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    mid_f = min(nf - 1, max(15, int(nf * 0.25)))
    for f in range(nf):
        t = f / FPS
        c.clear(skia.ColorBLACK)
        _draw_short_frame(c, sc, meta, chunks, t, dur, era, arch, lmark, hook_txt)
        proc.stdin.write(arr.tobytes())
        if f == mid_f:
            im = I.fromarray(arr[:, :, :3])
            im.resize((540, 960), I.LANCZOS).save(os.path.join(BUILD, 'check', 'short%d.jpg' % k), quality=90)
            if k == 1:
                im.save(os.path.join(BUILD, 'check', 'short1_full.png'))
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError('ffmpeg failed rendering short%d.mp4 (rc=%d)' % (k, rc))

    title = short_title(S.get('title', 'Your Life As ' + EP_TOPIC), sc.get('tag'), sc.get('name', ''))
    desc = ('%s — %s. Full documentary "%s" on the channel.' % (
        sc.get('tag') or ('Stage %d' % sc['level']), sc.get('name', ''), S.get('title', ''))).strip()
    tags = list(dict.fromkeys((CHANNEL.get('short_tags') or ['shorts', 'history']) + [EP_TOPIC.lower()]))
    shorts.append({
        'file': 'short%d.mp4' % k,
        'scene': sid,
        'level': sc['level'],
        'duration_s': round(dur, 2),
        'title': title[:100],
        'description': desc,
        'tags': tags,
    })
    print(out, '%.1fs (native 1080x1920)' % dur, flush=True)

json.dump(shorts, open(os.path.join(BUILD, 'shorts.json'), 'w'), indent=1, ensure_ascii=False)
print('Wrote build/shorts.json (%d native 9:16 Shorts)' % len(shorts), flush=True)
