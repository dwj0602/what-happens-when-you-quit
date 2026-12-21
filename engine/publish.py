"""Hand the finished video to Make: force-push episode.mp4, thumbnail.jpg, the Shorts and episode.json to the
`media` branch, then record the video on `main`.

Usage: python engine/publish.py EP [--dry-run] [--force]

The Make scenario "What Happens When You Quit - Daily YouTube Upload" (channel.json make_scenario) reads
  https://raw.githubusercontent.com/dwj0602/what-happens-when-you-quit/media/episode.json
once a day at channel.json make_check (10:47 AM New York). When the video number is new, it uploads episode.mp4 as a
scheduled video that goes public at publish_at, then each Short at its own publish_at.

Schedule (since Dec 13, 2026): one video every other day. publish_at is the next free 3:00 PM New York slot on this
channel's posting days (channel.json cycle_anchor, see engine/schedule.py) after Make's next check, so Make has the
files before the slot. A slot is taken when a video in episodes.json already has it. meta.json "publish_at" overrides.
The media branch holds one video. publish.py refuses to replace a video that Make has not had a chance to pick up
(pushed after Make's last check), because that video would never reach YouTube. --force skips that check: use it only
when you know Make already uploaded the video on the media branch.
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from zoneinfo import ZoneInfo

from common import CHANNEL, ENGINE, RAW, REMOTE, REPO, episode, fmt_ts, run, timeline

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--dry-run', action='store_true')
ap.add_argument('--force', action='store_true', help='replace the media branch even if Make has not checked it yet')
A = ap.parse_args()
EP, BUILD, S = episode(A.ep)
T = timeline(BUILD)
M = json.load(open(os.path.join(EP, 'meta.json')))
NY = ZoneInfo('America/New_York')
UTC = dt.timezone.utc

# 1. validation must pass
if subprocess.run([sys.executable, os.path.join(ENGINE, 'validate.py'), EP]).returncode != 0:
    sys.exit('Not publishing: validation failed.')


import schedule  # noqa: E402

parse_utc = schedule.parse_utc


def next_check(after):
    """First Make check (channel.json make_check, New York time) strictly after `after`."""
    return schedule.next_check(after, CHANNEL['make_check'])


epj = os.path.join(REPO, 'episodes.json')
LOG = json.load(open(epj)) if os.path.exists(epj) else []
NOW = dt.datetime.now(NY)


def next_slot():
    # every other day at publish_hour on this channel's posting days (engine/schedule.py, channel.json cycle_anchor)
    return schedule.next_slot(NOW, LOG, S['episode'], CHANNEL['cycle_anchor'], CHANNEL['make_check'],
                              CHANNEL['publish_hour'])


publish_at = dt.datetime.fromisoformat(M['publish_at']).astimezone(NY) if M.get('publish_at') else next_slot()
publish_utc = publish_at.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
if publish_at < next_check(NOW + dt.timedelta(minutes=20)):
    sys.exit('Not publishing: publish_at %s is before Make\'s next check, so Make could not upload it in time.' % publish_at)

# 2. never replace a video Make has not picked up yet
live = None
try:
    req = urllib.request.Request(RAW + '/episode.json?nocache=%d' % time.time(), headers={'Cache-Control': 'no-cache'})
    live = json.loads(urllib.request.urlopen(req, timeout=30).read())
except Exception as e:  # noqa: BLE001  (first video: no media branch yet)
    print('media branch: no episode.json yet (%s)' % e)
if live and int(live.get('episode', -1)) != int(S['episode']):
    pushed = parse_utc(live['created_at'])
    seen_at = next_check(pushed)
    if seen_at > NOW and not A.force:
        sys.exit('Not publishing: video %s on the media branch was pushed %s and Make has not checked since '
                 '(next check %s). Replacing it now would mean it never reaches YouTube.'
                 % (live.get('episode'), pushed.astimezone(NY).strftime('%a %b %d %I:%M %p ET'),
                    seen_at.strftime('%a %b %d %I:%M %p ET')))
    print('media branch: video %s was pushed before Make\'s check at %s, OK to replace'
          % (live.get('episode'), seen_at.strftime('%a %b %d %I:%M %p ET')))

# 3. description with chapters built from the real timings
chap = []
for s in T['scenes']:
    if s['level'] == 0:
        name = 'Intro'
    elif not s.get('close'):
        name = '%s: %s' % ((s.get('tag') or 'Part %d' % s['level']).title(), s['name'])
    else:
        name = CHANNEL['close_chapter']
    chap.append('%s %s' % (fmt_ts(0 if not chap else s['start']), name))
top = [M['description'].strip()]
if M.get('safety'):
    top.append(M['safety'].strip())
if M.get('help'):
    top.append('\n'.join(M['help']))
if CHANNEL.get('disclaimer'):
    top.append(CHANNEL['disclaimer'])
desc = '\n\n'.join(top) + '\n\n' + CHANNEL['comment_prompt'] + '\n\nCHAPTERS\n' + '\n'.join(chap)
desc += '\n\nMore Your Life As: https://linktr.ee/yourlifeas'
if M.get('sources'):
    desc += '\n\nSOURCES\n' + '\n'.join(M['sources'])
if M.get('hashtags'):
    desc += '\n\n' + ' '.join(M['hashtags'])
desc += '\n\nNarrated with a computer-generated voice.'
desc = desc.replace('<', '').replace('>', '')
if len(desc) > 4900:
    desc = desc[:4900].rsplit('\n', 1)[0]
title = M['title'].replace('<', '').replace('>', '')[:100]

# Shorts: approved fixed slots over the two days until this channel's next video, New York time (engine/schedule.py)
shorts = []
sj = os.path.join(BUILD, 'shorts.json')
if os.path.exists(sj):
    have = json.load(open(sj))
    for sh, when in zip(have, schedule.short_times(publish_at, len(have), NOW)):
        sh['publish_at'] = when.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
        sh['publish_at_local'] = when.strftime('%a %b %d %I:%M %p ET')
        sh['description'] = sh['description'].replace('<', '').replace('>', '')
        if 'linktr.ee/yourlifeas' not in sh['description']:
            sh['description'] = sh['description'].rstrip() + ' More Your Life As: https://linktr.ee/yourlifeas'
        sh['title'] = sh['title'].replace('<', '').replace('>', '')[:100]
        shorts.append(sh)

info = {
    'episode': int(S['episode']),
    'slug': S['slug'],
    'title': title,
    'description': desc,
    'tags': M.get('tags', [])[:30],
    'publish_at': publish_utc,
    'publish_at_local': publish_at.strftime('%a %b %d %Y %I:%M %p ET'),
    'duration_s': round(T['total'], 1),
    'created_at': dt.datetime.now(UTC).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'shorts': shorts,
}
# Instagram/Reels disclosure metadata (additive; Make ignores unknown keys): realistic AI TTS narration needs
# Instagram's 'Add AI label' since Dec 2, 2026.
info.update({'ai_generated_audio': True, 'instagram_ai_label_required': True})
json.dump(info, open(os.path.join(BUILD, 'episode.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in info.items() if k not in ('description', 'shorts')}, indent=1))
for sh in shorts:
    print('Short:', sh['publish_at_local'], '|', sh['title'])
print('Make picks it up at its check on', next_check(NOW + dt.timedelta(minutes=20)).strftime('%a %b %d %I:%M %p ET'))
print('--- description ---\n' + desc)
if A.dry_run:
    sys.exit('Dry run: nothing pushed.')

# 4. media branch: one commit, force-pushed, so the repo never grows
tmp = tempfile.mkdtemp(prefix='quit-media-')
shutil.copy(os.path.join(BUILD, 'final.mp4'), os.path.join(tmp, 'episode.mp4'))
shutil.copy(os.path.join(BUILD, 'thumbnail.jpg'), os.path.join(tmp, 'thumbnail.jpg'))
shutil.copy(os.path.join(BUILD, 'episode.json'), os.path.join(tmp, 'episode.json'))
tr_path = os.path.join(EP, 'translations.json')
if os.path.exists(tr_path):
    import localize
    loc = localize.build(info, json.load(open(tr_path)))
    if loc:
        json.dump(loc, open(os.path.join(tmp, 'localizations.json'), 'w'), ensure_ascii=False)
import captions  # noqa: E402
if captions.write_srt(T, os.path.join(tmp, 'captions.srt')):
    print('captions.srt added (upload in Studio > Subtitles)')
for sh in shorts:
    shutil.copy(os.path.join(BUILD, sh['file']), os.path.join(tmp, sh['file']))
    # vertical cover frame for Pinterest video Pins (1.2 s in: title card and Short overlay are on screen)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.2', '-i', os.path.join(BUILD, sh['file']), '-frames:v', '1',
         '-q:v', '3', os.path.join(tmp, sh['file'].replace('.mp4', '_cover.jpg'))])
import social  # noqa: E402
queue = social.build(info, shorts, RAW, CHANNEL['handle'], M.get('hashtags', []), tmp)
json.dump(queue, open(os.path.join(tmp, 'social.json'), 'w'), indent=1, ensure_ascii=False)
print('social.json: %d Shorts queued for other platforms' % len(queue))
g = ['git', '-C', tmp]
run(g + ['init', '-q'])
run(g + ['checkout', '-q', '--orphan', 'media'])
run(g + ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'add', '-A'])
run(g + ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm',
         'Video %d: %s' % (info['episode'], title)])
push_remote = REMOTE
gh_token = os.environ.get('GITHUB_TOKEN', '').strip()
if gh_token and REMOTE.startswith('https://'):
    # removesuffix, not rstrip: rstrip('.git') also ate the last letters of inside-out and ...-quit
    push_remote = 'https://x-access-token:%s@%s.git' % (gh_token, REMOTE[len('https://'):].removesuffix('.git'))
for attempt in range(3):
    if subprocess.run(g + ['push', '-f', push_remote, 'media:media']).returncode == 0:
        break
    time.sleep(20)
else:
    sys.exit('Push to media branch failed 3 times.')

# 5. confirm the public links serve the new files (raw.githubusercontent caches for up to ~5 min)
ok = False
for i in range(30):
    try:
        req = urllib.request.Request(RAW + '/episode.json?nocache=%d' % time.time(), headers={'Cache-Control': 'no-cache'})
        lv = json.loads(urllib.request.urlopen(req, timeout=30).read())
        if lv.get('created_at') == info['created_at']:
            h = urllib.request.urlopen(urllib.request.Request(RAW + '/episode.mp4', method='HEAD'), timeout=60)
            ok = int(h.headers.get('Content-Length', 0)) == os.path.getsize(os.path.join(BUILD, 'final.mp4'))
            if ok:
                break
    except Exception as e:  # noqa: BLE001
        print('waiting for raw link:', e)
    time.sleep(20)
print('Public link check:', 'OK' if ok else 'NOT CONFIRMED (may still be cache - check %s/episode.json)' % RAW)

# 6. record on main
log = [e for e in LOG if e.get('episode') != info['episode']]
log.append({k: info[k] for k in ('episode', 'slug', 'title', 'publish_at', 'publish_at_local', 'duration_s', 'created_at')})
log.sort(key=lambda e: e['episode'])
json.dump(log, open(epj, 'w'), indent=1, ensure_ascii=False)
tpj = os.path.join(REPO, 'topics.json')
topics = json.load(open(tpj))
for tpc in topics:
    if tpc['slug'] == S['slug']:
        tpc['status'] = 'done'
        tpc['episode'] = info['episode']
json.dump(topics, open(tpj, 'w'), indent=1, ensure_ascii=False)
r = ['git', '-C', REPO]
run(r + ['add', os.path.relpath(EP, REPO), 'episodes.json', 'topics.json'])
run(r + ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm',
         'Video %d: %s\n\nCo-Authored-By: Claude <noreply@anthropic.com>' % (info['episode'], title)])
if subprocess.run(r + ['-c', 'push.negotiate=true', 'push', 'origin', 'HEAD:main']).returncode != 0:
    run(r + ['fetch', '--depth=50', 'origin', 'main'])
    run(r + ['rebase', 'origin/main'])
    run(r + ['-c', 'push.negotiate=true', 'push', 'origin', 'HEAD:main'])
print('\nPUBLISHED: video %d "%s" goes public %s, plus %d Shorts' % (info['episode'], title, info['publish_at_local'], len(shorts)))
