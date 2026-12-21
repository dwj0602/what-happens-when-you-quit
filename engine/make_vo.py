"""Voiceover: TTS clips per script line (Gemini Flash TTS batched by chapter, or Kokoro fallback), then build/timeline.json with exact timings.

Usage: python engine/make_vo.py episodes/epNN-slug

Line format in script.json: ["text the voice says", "caption text (optional)"].
Spell numbers out in the first string ("three hundred and seventy"), use digits in the caption ("370").
Short lines (3 words or fewer, like "Ever." or "Right now.") get a slightly longer dramatic pause around them.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

from common import MODELS, episode

ep, build, S = episode(sys.argv[1])
import tts  # noqa: E402

SR = 24000
CHAPTER_LEAD_S = 0.75
INTRO_LEAD_S = 0.15
OUTRO_LEAD_S = 0.50
LINE_GAP_NORMAL_S = 0.18
LINE_GAP_DRAMATIC_S = 0.42

voice = S.get('voice', 'af_heart')
speed = float(S.get('speed', 0.94))
os.makedirs(os.path.join(build, 'vo'), exist_ok=True)
engine, clips = tts.synth_all([ln[0] for sc in S['scenes'] for ln in sc['lines']], S, MODELS)
print('VOICE ENGINE:', engine, flush=True)
clips = iter(clips)
chapters = [sc for sc in S['scenes'] if sc['level'] >= 1 and sc['id'] != S['scenes'][-1]['id']]
last_level = max(sc['level'] for sc in chapters) if chapters else 1


def trim(x, thr=0.004):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(0.03 * SR))
    b = min(len(x), idx[-1] + int(0.06 * SR))
    return x[a:b]


def cap_of(ln):
    return ln[1] if len(ln) > 1 and ln[1] else ln[0]


def dramatic(ln):
    c = cap_of(ln)
    return len(c.split()) <= 3 or (len(ln) > 2 and ln[2] == 'beat')


tl = {'sr': SR, 'title': S.get('title', ''), 'scenes': []}
t = 0.0
for si, sc in enumerate(S['scenes']):
    if sc['id'] == S['scenes'][0]['id']:
        lead = INTRO_LEAD_S
    elif sc['id'] == S['scenes'][-1]['id']:
        lead = OUTRO_LEAD_S
    else:
        lead = CHAPTER_LEAD_S
    start = t
    cur = t + lead
    lines = []
    for li, ln in enumerate(sc['lines']):
        say = ln[0]
        cap = cap_of(ln)
        s = trim(next(clips))
        fn = os.path.join(build, 'vo', '%02d_%02d.wav' % (si, li))
        sf.write(fn, s, SR)
        d = len(s) / SR
        lines.append({'file': fn, 'start': round(cur, 3), 'dur': round(d, 3), 'cap': cap})
        nxt = sc['lines'][li + 1] if li + 1 < len(sc['lines']) else None
        gap = LINE_GAP_DRAMATIC_S if (dramatic(ln) or (nxt is not None and dramatic(nxt))) else LINE_GAP_NORMAL_S
        cur += d + gap
        print(si, li, round(d, 2), cap[:60], flush=True)
    is_intro = (si == 0)
    is_outro = (sc['id'] == S['scenes'][-1]['id'])
    default_tail = 0.55 if is_intro else (0.80 if is_outro else (0.95 if sc['level'] == last_level else 0.70))
    end = cur - 0.18 + float(sc.get('tail', default_tail))
    tl['scenes'].append({'id': sc['id'], 'level': sc['level'], 'name': sc['name'], 'tag': sc.get('tag'), 'close': is_outro, 'fact': sc.get('fact'),
                         'fact_at': sc.get('fact_at'), 'start': round(start, 3), 'end': round(end, 3), 'lines': lines})
    t = end
tl['total'] = round(t, 3)
json.dump(tl, open(os.path.join(build, 'timeline.json'), 'w'), indent=1)
print('TOTAL %.1f s' % t)
