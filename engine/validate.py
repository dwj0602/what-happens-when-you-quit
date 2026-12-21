"""Checks build/final.mp4, build/thumbnail.jpg, build/short*.mp4 and meta.json before publishing.
Exits 1 if anything fails.

Usage: python engine/validate.py EP
Also saves sample frames + 25%/50%/75% auto-thumbnail payoff frames to build/check/.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
import PIL.Image as I

from common import CHANNEL, episode, timeline

EP, BUILD, S = episode(sys.argv[1])
T = timeline(BUILD)
final = os.path.join(BUILD, 'final.mp4')
thumb = os.path.join(BUILD, 'thumbnail.jpg')
MAX_DURATION_SEC = int(CHANNEL.get('max_duration_sec', 890))
ALLOW_SHORT_TEST = os.environ.get('ALLOW_SHORT_TEST') == '1'
MIN_DURATION_SEC = 18 if ALLOW_SHORT_TEST else 240
fails, notes = [], []


def check(ok, msg):
    (notes if ok else fails).append(('OK   ' if ok else 'FAIL ') + msg)


if not os.path.exists(final):
    sys.exit('FAIL build/final.mp4 does not exist')

pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', final],
                               capture_output=True, text=True, check=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video']
a = [s for s in pr['streams'] if s['codec_type'] == 'audio']
dur = float(pr['format']['duration'])
size_mb = os.path.getsize(final) / 1e6
check(len(v) == 1 and v[0]['width'] == 1920 and v[0]['height'] == 1080, 'video is 1920x1080')
check(len(v) == 1 and v[0].get('r_frame_rate') in ('30/1', '30000/1000'),
      'video is 30 fps (%s)' % (v[0].get('r_frame_rate') if v else '-'))
check(len(a) == 1 and a[0]['codec_name'] == 'aac', 'one AAC audio track')
check(abs(dur - T['total']) < 1.5, 'duration %.1fs matches timeline %.1fs' % (dur, T['total']))
check(MIN_DURATION_SEC <= dur <= MAX_DURATION_SEC,
      'duration %.1fs (%.1f min) within [%ds, %ds] (MAX_DURATION_SEC)' % (dur, dur / 60, MIN_DURATION_SEC, MAX_DURATION_SEC))
check(size_mb < 240, 'file size %.1f MB is under the 240 MB Make limit' % size_mb)
check(size_mb < 99, 'file size %.1f MB is under GitHub 100 MB media-branch limit' % size_mb)

# loudness
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
mI = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
lufs = float(mI[-1]) if mI else -99
check(-16.5 <= lufs <= -12.0, 'loudness %.1f LUFS (target -14)' % lufs)

# black stretches and static holds (> 3.5s)
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-vf',
                    'blackdetect=d=1.2:pix_th=0.06,freezedetect=n=0.001:d=3.5', '-an', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
blacks = [(float(s), float(e)) for s, e in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r)]
blacks = [b for b in blacks if b[0] > 1.0 and b[1] < dur - 1.5]
check(not blacks, 'no black stretches over 1.2 s inside the video %s' % (blacks[:3] if blacks else ''))
freezes = re.findall(r'freeze_start: ([\d.]+)', r)
check(not freezes, 'no frozen/static holds over 3.5 s %s' % (freezes[:3] if freezes else ''))

# silence in the middle
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'silencedetect=n=-45dB:d=4', '-vn', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
sil = [float(s) for s in re.findall(r'silence_start: ([\d.]+)', r) if 2.0 < float(s) < dur - 3]
check(not sil, 'no silent gaps of 4 s or more %s' % (sil[:3] if sil else ''))

# thumbnail (ready for verified channels)
if os.path.exists(thumb):
    tsz = os.path.getsize(thumb) / 1e6
    tp = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', thumb],
                                   capture_output=True, text=True).stdout)['streams'][0]
    check(tp['width'] == 1280 and tp['height'] == 720 and tsz < 2.0, 'thumbnail 1280x720 under 2 MB')
else:
    check(False, 'build/thumbnail.jpg exists')

# engineered 25% / 50% / 75% auto-thumbnail payoff frames (for unverified channels)
cd = os.path.join(BUILD, 'check')
os.makedirs(cd, exist_ok=True)
for pct in (25, 50, 75):
    pt = dur * (pct / 100.0)
    pp = os.path.join(cd, 'payoff_%d.png' % pct)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % pt, '-i', final, '-frames:v', '1', pp])
    if os.path.exists(pp):
        arr = np.asarray(I.open(pp).convert('L'), dtype=np.float32)
        mean_l, std_l = float(arr.mean()), float(arr.std())
        check(mean_l >= 35.0 and std_l >= 24.0,
              'payoff %d%% frame vibrant & high-contrast (luma=%.1f, std=%.1f)' % (pct, mean_l, std_l))
    else:
        check(False, 'extracted payoff %d%% frame' % pct)

# native 9:16 vertical shorts
sj = os.path.join(BUILD, 'shorts.json')
if os.path.exists(sj):
    want = int(S.get('shorts_count', CHANNEL.get('shorts_count', 5)))
    have = json.load(open(sj))
    min_shorts = 1 if ALLOW_SHORT_TEST else min(2, want)
    check(min_shorts <= len(have) <= want, '%d Shorts (channel makes up to %d per video)' % (len(have), want))
    for sh in have:
        f = os.path.join(BUILD, sh['file'])
        if not os.path.exists(f):
            check(False, '%s exists' % sh['file'])
            continue
        sp = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f],
                                       capture_output=True, text=True).stdout)
        sv = [x for x in sp['streams'] if x['codec_type'] == 'video']
        sd = float(sp['format']['duration'])
        check(sv and sv[0]['width'] == 1080 and sv[0]['height'] == 1920 and 15 <= sd <= 60,
              '%s is native vertical 1080x1920, %.1fs (15-60s)' % (sh['file'], sd))
        check(os.path.getsize(f) < 99e6, '%s is under GitHub 100 MB limit' % sh['file'])
else:
    check(False, 'build/shorts.json exists (run engine/shorts.py)')

# metadata
mp = os.path.join(EP, 'meta.json')
if os.path.exists(mp):
    M = json.load(open(mp))
    title = M.get('title', '')
    check(10 <= len(title) <= 100 and '<' not in title and '>' not in title, 'title length/characters ok: %r' % title)
    intro = M.get('description', '')
    check(40 <= len(intro) <= 1500 and '<' not in intro and '>' not in intro, 'description intro ok')
    check(isinstance(M.get('tags', []), list) and sum(len(t) for t in M.get('tags', [])) < 450, 'tags under 450 chars')
    check(len(M.get('sources', [])) >= 3, 'at least 3 historical sources listed (%d)' % len(M.get('sources', [])))
else:
    check(False, 'meta.json exists')

# second-person history biography rules (zero health/quit remnants)
M = json.load(open(mp)) if os.path.exists(mp) else {}
spoken = [ln[0] for sc in S['scenes'] for ln in sc['lines']]
everything = '\n'.join(spoken + [S.get('title', ''), M.get('title', ''), M.get('description', '')])
first_hook = ' '.join(spoken[:3]).lower()
check(bool(re.search(r"\byou(r|'re|'ve|'ll)?\b", first_hook)), '0-3s hook uses immersive second-person ("you/your")')

scenes_with_you = sum(
    1 for sc in S['scenes']
    if re.search(r"\byou(r|'re|'ve|'ll)?\b", ' '.join(ln[0] for ln in sc['lines']).lower())
)
check(scenes_with_you >= max(1, int(len(S['scenes']) * 0.6)),
      'second-person narrative sustained (%d/%d scenes)' % (scenes_with_you, len(S['scenes'])))

BANNED_LEGACY = [
    r'what happens when you quit',
    r'talk to a doctor',
    r'pharmacist',
    r'1-800-quit',
    r'nicotine withdrawal',
    r'not medical advice',
]
legacy_hits = [pat for pat in BANNED_LEGACY if re.search(pat, everything, re.I)]
check(not legacy_hits, 'zero health/quit legacy remnants %s' % (legacy_hits or ''))

# chapter structure
lv = [s['level'] for s in S['scenes'][1:-1]]
n = len(lv)
if not ALLOW_SHORT_TEST:
    check(CHANNEL['min_chapters'] <= n <= CHANNEL['max_chapters'] and lv == list(range(1, n + 1)) and all(s.get('tag') for s in S['scenes'][1:-1]),
          'chapters 1-%d in order with Year/Age tags (%d-%d allowed)' % (n, CHANNEL['min_chapters'], CHANNEL['max_chapters']))

# sample frames across video
for i in range(6):
    t = dur * (i + 0.5) / 6
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % t, '-i', final, '-frames:v', '1',
                    '-vf', 'scale=960:-2', os.path.join(cd, 'f%d_%05.1f.jpg' % (i, t))])

print('\n'.join(notes + fails))
print('Frames to look at:', cd)
if fails:
    print('\nVALIDATION FAILED (%d)' % len(fails))
    sys.exit(1)
print('\nVALIDATION PASSED')
