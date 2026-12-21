"""Native 9:16 Vertical Shorts Renderer (1080x1920, 30 fps) -> build/short1.mp4 .. shortN.mp4

Usage: python engine/shorts.py EP [--limit N]

Story-matched native 9:16 vertical renderer:
  - 25-40s standalone second-person historical turning-point clips (clean sentence-boundary trim)
  - 0.00s instant visual hook (no static title card blocking frame 0)
  - Renders the ACTUAL chapter scene from scenes.BUILDERS framed cleanly vertically so every Short
    matches its real story (no generic single-era prop zoom)
  - Bold 4-7 word hook header + natural phrase-grouped kinetic captions strictly inside Google's
    vertical mobile safe box (x 48-888, y 288-1248 on 1080x1920)
  - Zero progress-bar clutter; @YourLifeAsHist handle kept strictly out of the bottom UI zone (y <= 1500)
  - Smooth loopable visual/audio beat back to Frame 0 + build/shorts.json & preview stills in build/check/
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
import PIL.Image as I
import skia

from common import CHANNEL, episode, headline, short_title, timeline

VW, VH = 1080, 1920
FPS = 30
TARGET_MIN_S = 25.0
TARGET_MAX_S = 40.0

# Google YouTube Shorts / Reels vertical mobile safe box on 1080x1920
SAFE_X_MIN = 48
SAFE_X_MAX = 888
SAFE_Y_MIN = 288
SAFE_Y_MAX = 1248
SAFE_CX = (SAFE_X_MIN + SAFE_X_MAX) / 2.0  # 468
SAFE_W = SAFE_X_MAX - SAFE_X_MIN            # 840
HANDLE_DEFAULT = '@YourLifeAsHist'


def _select_clip_window(sc):
    """Trim a chapter cleanly at sentence boundaries into the 25-40s Shorts sweet spot."""
    lines = sc.get('lines') or []
    if not lines:
        dur = min(TARGET_MAX_S, max(16.0, sc['end'] - sc['start']))
        return sc['start'], dur, []
    # Start right when the first line speaks (0.00s instant hook, zero dead air!)
    clip_start = max(sc['start'], lines[0]['start'] - 0.10)
    kept = []
    clip_end = clip_start
    for ln in lines:
        ln_end = ln['start'] + ln['dur']
        if kept and (ln_end - clip_start) > TARGET_MAX_S:
            if (clip_end - clip_start) >= TARGET_MIN_S:
                break
            # If we haven't reached TARGET_MIN_S yet, stop if adding this line would exceed 44s
            if (ln_end - clip_start) > 44.0:
                break
        kept.append(ln)
        clip_end = ln_end
    dur = max(15.5, min(56.0, (clip_end - clip_start) + 0.35))
    return clip_start, dur, kept


def _group_phrases(word_spans):
    """Group word_spans [(word, t0, t1), ...] by natural phrase (punctuation breaks, 2-5 words)."""
    phrases = []
    cur = []
    for item in word_spans:
        w = item[0]
        cur.append(item)
        ends_clause = bool(re.search(r'[.,!?;:—\-]$', w))
        if (ends_clause and len(cur) >= 2) or len(cur) >= 4:
            phrases.append(cur)
            cur = []
    if cur:
        if len(cur) == 1 and phrases and len(phrases[-1]) <= 4:
            phrases[-1].extend(cur)
        else:
            phrases.append(cur)
    return phrases


def _build_word_chunks(lines, clip_start):
    """Build natural phrase-grouped caption chunks with per-word start/end timestamps relative to clip_start."""
    chunks = []
    for ln in lines:
        words = [w for w in (ln.get('cap') or '').split() if w]
        if not words:
            continue
        t0 = max(0.0, ln['start'] - clip_start)
        dur = max(0.25, float(ln['dur']))
        weights = [max(2, len(w.strip('.,!?;:"\''))) for w in words]
        total_w = float(sum(weights))
        word_spans = []
        cur = t0
        for w, wt in zip(words, weights):
            wd = dur * (wt / total_w)
            word_spans.append((w, cur, cur + wd))
            cur += wd
        for grp in _group_phrases(word_spans):
            chunks.append((grp[0][1], grp[-1][2] + 0.12, grp))
    return chunks


def _hook_header(sc, meta, ep_topic):
    """Bold 4-7 word muted hook header."""
    raw = meta.get('short_hook') or meta.get('payoff_headline') or sc.get('name') or ep_topic
    words = raw.strip().split()
    if len(words) < 3 and ep_topic:
        raw = f"YOUR LIFE AS {ep_topic}: {raw}"
        words = raw.split()
    return ' '.join(words[:7]).upper()


def _draw_word_captions(c, E, chunks, t, accent):
    """Phrase-grouped kinetic highlight captions strictly inside Google's safe box (x 48..888, y 288..1248)."""
    active = None
    for s0, e0, grp in chunks:
        if s0 <= t < e0:
            active = grp
            break
    if not active:
        return

    base_size = 66
    gap = 18
    items = [w.upper() for (w, _, _) in active]
    max_text_w = SAFE_W - 64  # keeps backing pill strictly inside x=48..888
    total_w = sum(E.tw(w, base_size, 'anton') for w in items) + gap * (len(items) - 1)
    while total_w > max_text_w and base_size > 38:
        base_size -= 3
        total_w = sum(E.tw(w, base_size, 'anton') for w in items) + gap * (len(items) - 1)

    # Positioned cleanly inside y=288..1248 (baseline y=1175 -> pill spans ~1095..1212, strictly <= 1248)
    cy = 1175
    pad_x, pad_y = 28, 20
    box_l = max(SAFE_X_MIN + 4, SAFE_CX - total_w / 2 - pad_x)
    box_r = min(SAFE_X_MAX - 4, SAFE_CX + total_w / 2 + pad_x)
    box_t = max(SAFE_Y_MIN, cy - base_size * 0.90 - pad_y * 0.5)
    box_b = min(SAFE_Y_MAX - 4, cy + pad_y * 1.05)
    E.rrect(c, box_l, box_t, box_r, box_b, 20, E.P('#0B0807', 0.72))

    x = SAFE_CX - total_w / 2
    for (w, ws, we), uw in zip(active, items):
        ww = E.tw(uw, base_size, 'anton')
        is_now = (ws <= t <= we + 0.08)
        if is_now:
            pop_k = 1.0 + 0.10 * math.sin(min(1.0, (t - ws) / max(0.08, we - ws)) * math.pi)
            c.save()
            c.translate(x + ww / 2, cy)
            c.scale(pop_k, pop_k)
            E.text(c, uw, 0, 0, base_size, 'anton', accent, 1.0, align='center',
                   stroke=10, stroke_col='#0B0807', shadow=0.65)
            c.restore()
        else:
            col_w = '#FFFFFF' if t > we else '#EDE4D3'
            E.text(c, uw, x + ww / 2, cy, base_size, 'anton', col_w, 0.96, align='center',
                   stroke=8, stroke_col='#0B0807', shadow=0.45)
        x += ww + gap


def _render_scene_snapshot(scene_surf, scene_c, draw_fn, scene_t):
    scene_c.clear(skia.ColorBLACK)
    draw_fn(scene_c, max(0.0, scene_t))
    return scene_surf.makeImageSnapshot()


def _draw_vertical_scene_img(c, img, t, dur):
    """Frame a 1920x1080 chapter scene cleanly into 1080x1920 full-bleed vertical."""
    p = E_clamp(t / max(0.1, dur))
    # 1. Full-bleed blurred ambient backdrop from the live chapter scene (zero black bars!)
    blur_paint = skia.Paint()
    blur_paint.setImageFilter(skia.ImageFilters.Blur(28, 28))
    blur_paint.setColorFilter(skia.ColorFilters.Blend(skia.ColorSetARGB(95, 10, 8, 7), skia.BlendMode.kSrcATop))
    bg_scale = VH / 1080.0
    bg_w = 1920.0 * bg_scale
    c.save()
    c.translate((VW - bg_w) / 2.0, 0)
    c.scale(bg_scale, bg_scale)
    c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), blur_paint)
    c.restore()

    # 2. Crisp live chapter scene framed generously across the vertical stage with smooth pan
    # Scale 1.24x -> 2380x1339 (fills full 1080px width and 1339px vertical height with gentle motion)
    fg_scale = 1.24 + 0.06 * math.sin(p * math.pi)
    pan_x = math.sin(t * 0.45) * 140.0
    fg_w = 1920.0 * fg_scale
    fg_h = 1080.0 * fg_scale
    dx = (VW - fg_w) / 2.0 + pan_x
    dy = (VH - fg_h) / 2.0 - 40.0
    c.save()
    c.clipRect(skia.Rect(0, 210, VW, 1650))
    c.translate(dx, dy)
    c.scale(fg_scale, fg_scale)
    c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()


def E_clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else (hi if v > hi else v)


def _draw_short_frame(c, E, HK, sc, chunks, t, dur, era, hook_txt, ep_topic, handle,
                      scene_img, frame0_img=None):
    pal = HK.palette(era)

    # 1. Story-matched live chapter scene framed vertically
    _draw_vertical_scene_img(c, scene_img, t, dur)

    # Smooth loopable crossfade back to Frame 0 during the final 0.35s
    loop_win = 0.35
    if frame0_img is not None and t > dur - loop_win:
        la = E_clamp((t - (dur - loop_win)) / loop_win)
        c.saveLayerAlpha(None, int(255 * la))
        _draw_vertical_scene_img(c, frame0_img, 0.0, dur)
        c.restore()

    # Soft top/bottom readability gradients (preserving vibrant center artwork)
    c.drawRect(skia.Rect(0, 0, VW, 520), E.P(shader=E.lin(0, 0, 0, 520, [('#0B0807', 0.80), ('#0B0807', 0.0)])))
    c.drawRect(skia.Rect(0, 1020, VW, VH), E.P(shader=E.lin(0, 1020, 0, VH, [('#0B0807', 0.0), ('#0B0807', 0.82)])))

    # 2. Subtle channel handle inside upper safe zone (y=316, strictly <= 1500 & clear of bottom UI!)
    eyebrow = f'YOUR LIFE AS {ep_topic.upper()}  •  {handle}'
    eyebrow_sz = 24
    while E.tw(eyebrow, eyebrow_sz, 'bold') > SAFE_W - 24 and eyebrow_sz > 16:
        eyebrow_sz -= 2
    E.text(c, eyebrow, SAFE_CX, 316, eyebrow_sz, 'bold', '#E8DEC8', 0.86, align='center',
           stroke=4, stroke_col='#0B0807')

    # 3. Bold 4-7 word muted hook header inside safe box (x 48..888, y 335..520)
    badge = HK.fit_headline_words(sc.get('tag') or f'YOUR LIFE AS {ep_topic}', max_words=4, max_chars=22)
    bw = E.tw(badge, 28, 'black')
    bw_clamped = min(bw, SAFE_W - 80)
    E.rrect(c, SAFE_CX - bw_clamped / 2 - 22, 336, SAFE_CX + bw_clamped / 2 + 22, 382, 22, E.P(pal['accent'], 0.96))
    E.text(c, badge, SAFE_CX, 369, 28, 'black', '#120D0A', 1.0, align='center')

    hsz = 64
    hlines = E.wrap(hook_txt, hsz, SAFE_W - 24, 'anton')[:2]
    while any(E.tw(ln, hsz, 'anton') > SAFE_W - 16 for ln in hlines) and hsz > 40:
        hsz -= 4
        hlines = E.wrap(hook_txt, hsz, SAFE_W - 24, 'anton')[:2]
    hy = 448
    for ln in hlines:
        E.text(c, ln, SAFE_CX, hy, hsz, 'anton', '#FFFFFF', 1.0, align='center',
               stroke=9, stroke_col='#0B0807', shadow=0.6)
        hy += int(round(hsz * 1.12))

    # 4. Natural phrase-grouped kinetic captions strictly inside safe box (y 288..1248, x 48..888)
    _draw_word_captions(c, E, chunks, t, pal['accent'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ep')
    ap.add_argument('--limit', type=int, default=0, help='Optional max number of Shorts to render (for fast local tests)')
    A = ap.parse_args()

    EP, BUILD, S = episode(A.ep)
    T = timeline(BUILD)
    import engine as E  # noqa: E402
    import historykit as HK  # noqa: E402
    from scenekit import Ctx  # noqa: E402
    import scenes  # noqa: E402

    final = os.path.join(BUILD, 'final.mp4')
    mix_m4a = os.path.join(BUILD, 'mix.m4a')
    audio_src = final if os.path.exists(final) else (mix_m4a if os.path.exists(mix_m4a) else os.path.join(BUILD, 'mix.wav'))
    if not os.path.exists(audio_src):
        sys.exit('Missing audio source (build/final.mp4 or build/mix.m4a). Run mix/assemble first.')

    by_id = {s['id']: s for s in T['scenes']}
    meta_by_id = {s['id']: s for s in S['scenes']}
    chapters = [s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')]
    total_ch = max(1, len(chapters))

    N = int(S.get('shorts_count') or CHANNEL.get('shorts_count', 5))
    if A.limit > 0:
        N = min(N, A.limit)

    pick = [sid for sid in (S.get('shorts') or []) if sid in by_id]
    if not pick:
        candidates = [s['id'] for s in chapters if (s['end'] - s['start']) >= 15.0]
        if len(candidates) > N:
            step = len(candidates) / N
            pick = [candidates[int(i * step)] for i in range(N)]
        else:
            pick = candidates

    ep_era = S.get('era') or HK.infer_era(' '.join([S.get('topic', ''), S.get('title', '')]))
    ep_topic = S.get('topic', '')
    handle = CHANNEL.get('handle', HANDLE_DEFAULT)
    os.makedirs(os.path.join(BUILD, 'check'), exist_ok=True)

    shorts = []
    arr = np.zeros((VH, VW, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    c = surf.getCanvas()

    scene_arr = np.zeros((1080, 1920, 4), np.uint8)
    scene_surf = skia.Surface(scene_arr, colorType=skia.kRGBA_8888_ColorType)
    scene_c = scene_surf.getCanvas()

    for k, sid in enumerate(pick[:N], 1):
        sc = by_id[sid]
        meta = meta_by_id.get(sid, {})
        clip_start, dur, lines = _select_clip_window(sc)
        chunks = _build_word_chunks(lines, clip_start)
        era = meta.get('era') or ep_era
        hook_txt = _hook_header(sc, meta, ep_topic)

        # Build the ACTUAL chapter scene from scenes.BUILDERS
        C = Ctx(sc)
        if sid in getattr(scenes, 'BUILDERS', {}):
            draw_scene = scenes.BUILDERS[sid](C)
        else:
            draw_scene = HK.build_fallback_scene(sc, era=era, topic=ep_topic, total_scenes=total_ch)

        t0_scene = max(0.0, clip_start - sc['start'])
        frame0_img = _render_scene_snapshot(scene_surf, scene_c, draw_scene, t0_scene)

        nf = int(round(dur * FPS))
        out = os.path.join(BUILD, 'short%d.mp4' % k)
        cmd = [
            'ffmpeg', '-y', '-loglevel', 'error',
            '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (VW, VH), '-r', str(FPS), '-i', '-',
            '-ss', '%.3f' % clip_start, '-t', '%.3f' % dur, '-i', audio_src,
            '-map', '0:v:0', '-map', '1:a:0',
            '-af', 'afade=t=in:st=0:d=0.08,afade=t=out:st=%.2f:d=0.22' % max(0.2, dur - 0.22),
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS),
            '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out,
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        mid_f = min(nf - 1, max(15, int(nf * 0.25)))
        for f in range(nf):
            t = f / FPS
            scene_t = max(0.0, (clip_start + t) - sc['start'])
            scene_img = _render_scene_snapshot(scene_surf, scene_c, draw_scene, scene_t)
            c.clear(skia.ColorBLACK)
            _draw_short_frame(c, E, HK, sc, chunks, t, dur, era, hook_txt, ep_topic, handle,
                              scene_img, frame0_img=frame0_img)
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

        title = short_title(S.get('title', 'Your Life As ' + ep_topic), sc.get('tag'), sc.get('name', ''))
        desc = ('%s — %s. Full documentary "%s" on the channel.' % (
            sc.get('tag') or ('Stage %d' % sc['level']), sc.get('name', ''), S.get('title', ''))).strip()
        tags = list(dict.fromkeys((CHANNEL.get('short_tags') or ['shorts', 'history']) + [ep_topic.lower()]))
        shorts.append({
            'file': 'short%d.mp4' % k,
            'scene': sid,
            'level': sc['level'],
            'duration_s': round(dur, 2),
            'title': title[:100],
            'description': desc,
            'tags': tags,
        })
        print(out, '%.1fs (native 1080x1920, story-matched)' % dur, flush=True)

    json.dump(shorts, open(os.path.join(BUILD, 'shorts.json'), 'w'), indent=1, ensure_ascii=False)
    print('Wrote build/shorts.json (%d native 9:16 Shorts)' % len(shorts), flush=True)


if __name__ == '__main__':
    main()
