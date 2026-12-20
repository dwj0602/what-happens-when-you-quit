"""Checks build/final.mp4, build/thumbnail.jpg and meta.json before publishing. Exits 1 if anything fails.

Usage: python engine/validate.py EP
Also saves 8 frames sampled across the final video to build/check/ - look at them before publishing.
"""
import json
import os
import re
import subprocess
import sys

from common import episode, timeline

EP, BUILD, S = episode(sys.argv[1])
T = timeline(BUILD)
final = os.path.join(BUILD, 'final.mp4')
thumb = os.path.join(BUILD, 'thumbnail.jpg')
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
check(len(v) == 1 and v[0].get('r_frame_rate') in ('30/1', '30000/1000'), 'video is 30 fps (%s)' % (v[0].get('r_frame_rate') if v else '-'))
check(len(a) == 1 and a[0]['codec_name'] == 'aac', 'one AAC audio track')
check(abs(dur - T['total']) < 1.5, 'duration %.1fs matches timeline %.1fs' % (dur, T['total']))
check(240 <= dur <= 900, 'duration between 4 and 15 minutes (%.1f min)' % (dur / 60))
check(size_mb < 240, 'file size %.1f MB is under the 240 MB Make limit' % size_mb)
check(size_mb < 99, 'file size %.1f MB is under GitHub\'s 100 MB file limit (media branch push)' % size_mb)

# loudness
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
mI = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
lufs = float(mI[-1]) if mI else -99
check(-16.5 <= lufs <= -12.0, 'loudness %.1f LUFS (target -14)' % lufs)

# long black or frozen stretches (a crashed shot usually shows up as black or a freeze)
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-vf',
                    'blackdetect=d=1.2:pix_th=0.06,freezedetect=n=0.001:d=6', '-an', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
blacks = [(float(s), float(e)) for s, e in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r)]
blacks = [b for b in blacks if b[0] > 1.0 and b[1] < dur - 1.5]
check(not blacks, 'no black stretches over 1.2 s inside the video %s' % (blacks[:3] if blacks else ''))
freezes = re.findall(r'freeze_start: ([\d.]+)', r)
check(not freezes, 'no frozen picture for 6 s or more %s' % (freezes[:3] if freezes else ''))

# silence in the middle (voice missing)
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'silencedetect=n=-45dB:d=4', '-vn', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
sil = re.findall(r'silence_start: ([\d.]+)', r)
sil = [float(s) for s in sil if 2.0 < float(s) < dur - 3]
check(not sil, 'no silent gaps of 4 s or more %s' % (sil[:3] if sil else ''))

# thumbnail
if os.path.exists(thumb):
    tsz = os.path.getsize(thumb) / 1e6
    tp = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', thumb],
                                   capture_output=True, text=True).stdout)['streams'][0]
    check(tp['width'] == 1280 and tp['height'] == 720 and tsz < 2.0, 'thumbnail 1280x720 under 2 MB')
else:
    check(False, 'build/thumbnail.jpg exists')

# shorts
from common import CHANNEL  # noqa: E402
sj = os.path.join(BUILD, 'shorts.json')
if os.path.exists(sj):
    want = int(S.get('shorts_count', CHANNEL.get('shorts_count', 2)))
    have = json.load(open(sj))
    check(min(2, want) <= len(have) <= want, '%d Shorts (channel makes up to %d per video, at least 2)' % (len(have), want))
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
              '%s is vertical 1080x1920, %.1fs (15-60 s)' % (sh['file'], sd))
        check(os.path.getsize(f) < 99e6, '%s is under GitHub\'s 100 MB file limit' % sh['file'])
else:
    check(False, 'build/shorts.json exists (run engine/shorts.py)')

# metadata
mp = os.path.join(EP, 'meta.json')
if os.path.exists(mp):
    M = json.load(open(mp))
    title = M.get('title', '')
    check(10 <= len(title) <= 100 and '<' not in title and '>' not in title, 'title length/characters ok: %r' % title)
    intro = M.get('description', '')
    check(40 <= len(intro) <= 1500 and '<' not in intro and '>' not in intro, 'description intro length/characters ok')
    check(isinstance(M.get('tags', []), list) and sum(len(t) for t in M.get('tags', [])) < 450, 'tags list under 450 characters')
    check(len(M.get('sources', [])) >= 3, 'at least 3 sources listed (%d)' % len(M.get('sources', [])))
else:
    check(False, 'meta.json exists')

# content rules that a script can check (RUNBOOK "Content rules"); a FAIL here means rewrite, not override
M = json.load(open(mp)) if os.path.exists(mp) else {}
spoken = [ln[0] for sc in S['scenes'] for ln in sc['lines']]
shown = [(ln[1] if len(ln) > 1 and ln[1] else ln[0]) for sc in S['scenes'] for ln in sc['lines']]
shown += [sc.get('name') or '' for sc in S['scenes']] + [sc.get('fact') or '' for sc in S['scenes']]
shown += [S.get('title', ''), S.get('short_kicker', ''), S.get('next_topic', ''), (S.get('thumb') or {}).get('word', '')]
meta_text = ' '.join([M.get('title', ''), M.get('description', ''), M.get('safety', '')] + M.get('tags', []) +
                     M.get('title_tests', []))
everything = '\n'.join(spoken + shown) + '\n' + meta_text
BRANDS = ['Marlboro', 'Camel', 'Newport', 'Juul', 'JUUL', 'Vuse', 'NJOY', 'Elf Bar', 'Elfbar', 'Geek Bar', 'Zyn', 'ZYN',
          'IQOS', 'Nicorette', 'Chantix', 'Champix', 'Zyban', 'Red Bull', 'Monster Energy', 'Starbucks', 'Dunkin',
          'Coca-Cola', 'Pepsi', 'Instagram', 'TikTok', 'Facebook', 'Snapchat', 'Twitter', 'Reddit', 'Netflix',
          'Fortnite', 'Roblox', 'Call of Duty', 'DraftKings', 'FanDuel', 'Budweiser', 'Heineken', 'Smirnoff',
          'Bacardi', 'Jack Daniel', 'iPhone', 'Samsung', 'Fitbit', 'Apple Watch']
hits = sorted({b for b in BRANDS if re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(b), everything)})
check(not hits, 'no brand names in script, captions or metadata %s' % (hits or ''))
BODY = r'\b(weight|calorie|calories|belly|slim|slimmer|skinny|diet|dieting|pounds|lbs|kilos|body fat|burn fat|waist|six-pack|glow[- ]up)\b'
bad = sorted({m.group(0).lower() for m in re.finditer(BODY, everything, re.I)})
check(not bad, 'no diet or body-shape words %s' % (bad or ''))
topic_text = ' '.join([S.get('topic', ''), S.get('title', ''), M.get('title', '')]).lower()
if re.search(r'alcohol|drink|beer|wine|liquor|booze|sober', topic_text):
    early = [ln['cap'] + ' ' for sc in T['scenes'] for ln in sc['lines'] if ln['start'] < 90]
    check('doctor' in ' '.join(early).lower(), 'alcohol safety note spoken in the first 90 s (a line with "doctor")')
    check('doctor' in M.get('safety', '').lower(), 'alcohol safety note in meta.json "safety"')
if re.search(r'smok|vap|nicotine|tobacco|cigar|alcohol|drink|sober|gambl|betting|cannabis|weed|marijuana', topic_text):
    check(bool(M.get('help')), 'meta.json "help" lists where to get free help to quit')
check('doctor' in ' '.join(spoken).lower() or 'pharmacist' in ' '.join(spoken).lower(),
      'the script says once to talk to a doctor or pharmacist')

# scene structure
lv = [s['level'] for s in S['scenes'][1:-1]]
n = len(lv)
check(CHANNEL['min_chapters'] <= n <= CHANNEL['max_chapters'] and lv == list(range(1, n + 1)) and all(s.get('tag') for s in S['scenes'][1:-1]),
      'chapters 1-%d in order, each with a tag (%d-%d allowed)' % (n, CHANNEL['min_chapters'], CHANNEL['max_chapters']))

# sample frames for a last look
cd = os.path.join(BUILD, 'check')
os.makedirs(cd, exist_ok=True)
for i in range(8):
    t = dur * (i + 0.5) / 8
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % t, '-i', final, '-frames:v', '1',
                    '-vf', 'scale=960:-2', os.path.join(cd, 'f%d_%05.1f.jpg' % (i, t))])

print('\n'.join(notes + fails))
print('Frames to look at:', cd)
if fails:
    print('\nVALIDATION FAILED (%d)' % len(fails))
    sys.exit(1)
print('\nVALIDATION PASSED')
