"""Automated episode builder powered by Google Gemini (text + vision QA) for the shared engine/ pipeline.

Follows RUNBOOK.md step-by-step so GitHub Actions can build, visually inspect, and publish episodes
automatically while keeping everything clean and maintainable for Claude long-term.

Usage:
  python3 engine/build_episode.py --check-only
  python3 engine/build_episode.py --dry-run [--force] [--slug ...] [--jobs 4]
  python3 engine/build_episode.py [--force] [--slug ...] [--jobs 4]
"""
import argparse
import datetime as dt
import glob
import json
import os
import py_compile
import re
import subprocess
import sys


ENGINE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ENGINE)
sys.path.insert(0, ENGINE)

import bank  # noqa: E402
import gemini_client  # noqa: E402
from common import CHANNEL  # noqa: E402

IS_HISTORY = True
IS_QUIT = False
IS_INSIDE_OUT = False
SCENE_ATTEMPTS = 4
MAX_DURATION_SEC = int(CHANNEL.get('max_duration_sec', 890))
MIN_DURATION_SEC = 480
MAX_INTRO_SEC = 15.0
TARGET_DUR_LO, TARGET_DUR_HI = CHANNEL.get('target_duration_sec', [540, 810])
LANGS = ('es', 'pt', 'hi', 'fr', 'de')


def run(cmd, cwd=REPO, capture=False):
    print('+', ' '.join(cmd), flush=True)
    if capture:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return subprocess.run(cmd, cwd=cwd, check=True)


def check_queue_status():
    """Exact Step 0 guard from CLAUDE.md. Returns (status_code, message)."""
    ep_path = os.path.join(REPO, 'episodes.json')
    episodes = json.load(open(ep_path)) if os.path.exists(ep_path) else []
    with_pub = [e for e in episodes if e.get('publish_at')]
    latest = max(with_pub, key=lambda x: x['publish_at']) if with_pub else None
    if latest:
        pub_dt = dt.datetime.fromisoformat(latest['publish_at'].replace('Z', '+00:00'))
        if pub_dt > dt.datetime.now(dt.timezone.utc):
            return 'QUEUED', 'QUEUED: Video %d goes public %s' % (latest['episode'], latest.get('publish_at_local', latest['publish_at']))
    return 'BUILD', 'BUILD'


def channel_rules_text():
    lo_m, hi_m = TARGET_DUR_LO / 60.0, TARGET_DUR_HI / 60.0
    max_m = MAX_DURATION_SEC / 60.0
    return (
        'CHANNEL: Your Life As... (immersive second-person historical biographies modeled on @LiveInTheirShoes).\n'
        'STRICT CONTENT & RETENTION RULES (mandatory - validate.py will block violations):\n'
        '- IMMERSIVE SECOND-PERSON VOICE: Write the entire documentary in present-tense second person ("You are born in 1856...", "You step off the steamship with four cents...").\n'
        '- <=10s ACTION COLD OPEN: Frame 0 opens on immediate historical action — intro is ONLY 2-3 punchy spoken lines (<=8-10 seconds total) so the chronological story starts by 0:10. ZERO preamble, ZERO "Welcome back", ZERO "In this video", ZERO slow title card.\n'
        '- TITLE PACKAGING: NO trailing "?" on titles! Pair "Your Life As..." with a concrete historical era, stake, or number (~40-70 chars, e.g. "Your Life As a Roman Gladiator in 80 AD: 100 Days to Survive").\n'
        '- CHRONOLOGICAL LIFE-STAGE ARC: Progress by real historical Year & Age (tags like "1856 • AGE 0", "1884 • AGE 28", "1893 • AGE 37") — NEVER "DAY 1 / DAY 2".\n'
        '- TARGET DURATION: Aim for %.1f-%.1f minutes (strictly >8:00 for mid-rolls and <%.1f minutes / MAX_DURATION_SEC=%d while unverified): write ~1,450-2,050 spoken words across the <=10s intro + 7-9 rich chapters + abrupt 5-8s outro.\n'
        '- ZERO TEXTBOOK EXPOSITION: Cut dry Wikipedia summaries. Every single line must be a vivid sensory detail, danger, decision, or turning point. EVERY chapter must end on an open loop pulling into the next chapter.\n'
        '- HISTORICALLY GROUNDED: Real dates, places, turning points, and daily sensory details from historians, archives, museums, or encyclopedias. List >= 3 real historical URLs in meta.sources.\n'
        '- ZERO HEALTH/MEDICAL/QUIT CONTENT: Never mention quitting habits, medical advice, doctors/pharmacists, or "What Happens When You Quit".\n'
        '- EACH CHAPTER MUST INCLUDE: "tag" (e.g. "1884 • AGE 28"), "payoff_headline" (2-4 punchy uppercase words for 25%%/50%%/75%% auto-thumbnail payoff frames), and "short_hook" (4-7 punchy words for native 9:16 Shorts muted hook header).\n'
        '- ABRUPT BINGE ENDING: End abruptly on the emotional payoff + a crisp 5-8 second visual next-episode bridge (2 short lines total). NEVER say "Subscribe" or "Subscribe for more" and NEVER draw a slow outro card.\n'
    ) % (lo_m, hi_m, max_m, MAX_DURATION_SEC)


def engagement_rules_text():
    """High-retention engagement rules for Your Life As... historical biographies."""
    return (
        'ENGAGEMENT RULES:\n'
        '- OPEN-LOOP CHAPTER ENDINGS: EVERY chapter must end on an open loop — its last line teases the next turning point '
        'in the story\'s own words (e.g. "But before sunrise, the emperor signs your death warrant."), so viewers stay locked '
        'in for the next chapter and Short viewers seek out the full story. NEVER write meta lines about the video itself '
        '("in the full video", "watch the full video", "link below"). Every open-loop line must be unique.\n'
        '- HISTORICAL DILEMMA: in 1-2 turning-point chapters, place the viewer inside a real historical split-second choice '
        '("Stay on the sinking deck or jump into freezing black water — what do you do?"), then immediately reveal what actually '
        'happened and why. No gore, and never reward anything dangerous.\n'
        '- BRAIN TRICK, ONLY WHEN RELEVANT: if a real historical perception/memory effect fits naturally, include at most ONE '
        'brief interactive beat marked "beat": "brain_trick" and cited in meta.sources. Skip if it feels forced.\n'
    )

def topic_lean_text():
    return (
        'TOPIC SELECTION: Pick unforgettable historical figures or real historical roles with dramatic life-stage '
        'turning points, vivid sensory eras, and high curiosity-gap titles ("Your Life as ..."). '
        'Every topic must include era (ancient/medieval/renaissance/victorian/industrial/imperial/nautical/steppe) and years.\n'
    )


def replenish_topics_if_needed(topics_path):
    """If fewer than 5 todo topics remain, ask Gemini to append 10 fresh channel-fit topics."""
    topics = json.load(open(topics_path))
    todo = [t for t in topics if t.get('status') == 'todo']
    if len(todo) >= 5:
        return topics
    existing_slugs = [t['slug'] for t in topics]
    print('Only %d todo topics left; asking Gemini for 10 fresh topics...' % len(todo), flush=True)
    prompt = (
        f'{channel_rules_text()}\n'
        f'Generate 10 new, high-search-interest YouTube video topics for {CHANNEL["channel"]}. '
        f'{topic_lean_text()}'
        f'Do NOT reuse any of these slugs: {json.dumps(existing_slugs)}.\n'
        'Return JSON: {"topics": [{"slug": "kebab-case", "topic": "Short Topic Name", "angle": "compelling arc", "status": "todo"}]}'
    )
    res = gemini_client.generate_json(prompt, temperature=0.8)
    added = 0
    for item in res.get('topics', []):
        slug = re.sub(r'[^a-z0-9-]+', '-', str(item.get('slug', '')).lower()).strip('-')
        topic = str(item.get('topic', '')).strip()
        angle = str(item.get('angle', '')).strip()
        if slug and topic and slug not in existing_slugs:
            topics.append({'slug': slug, 'topic': topic, 'angle': angle, 'status': 'todo'})
            existing_slugs.append(slug)
            added += 1
    if added:
        json.dump(topics, open(topics_path, 'w'), indent=1, ensure_ascii=False)
        print('Added %d new topics to topics.json' % added, flush=True)
    return topics


def pick_topic(topics, requested_slug=None):
    todo = [t for t in topics if t.get('status') == 'todo']
    if requested_slug:
        for t in topics:
            if t['slug'] == requested_slug:
                nxt = next((x for x in todo if x['slug'] != requested_slug), None)
                return t, nxt
        raise SystemExit('Slug %r not found in topics.json' % requested_slug)
    if not todo:
        raise SystemExit('No todo topics left in topics.json')
    return todo[0], (todo[1] if len(todo) > 1 else None)


def validate_script_and_meta(script, meta, translations, episode_num, topic_obj):
    """Validate script.json, meta.json, and translations.json before voiceover/render."""
    errors = []
    if not isinstance(script, dict) or not isinstance(meta, dict) or not isinstance(translations, dict):
        return ['script, meta, and translations must all be JSON objects']

    scenes = script.get('scenes')
    min_ch = int(CHANNEL.get('min_chapters', 6))
    max_ch = int(CHANNEL.get('max_chapters', 10))
    if not isinstance(scenes, list) or len(scenes) < min_ch + 2 or len(scenes) > max_ch + 2:
        errors.append('scenes must have intro + %d..%d chapters + outro (got %s)' % (min_ch, max_ch, len(scenes) if isinstance(scenes, list) else 0))
        return errors

    chapters = scenes[1:-1]
    n_ch = len(chapters)
    for i, sc in enumerate(chapters, 1):
        sc['level'] = i
        if not sc.get('tag'):
            errors.append('chapter %d (%s) missing "tag"' % (i, sc.get('id')))
    scenes[0]['level'] = 0
    scenes[-1]['level'] = n_ch + 1

    seen_ids = set()
    for sc in scenes:
        sid = re.sub(r'[^a-z0-9_]+', '_', str(sc.get('id', '')).lower()).strip('_')
        if not sid or sid in seen_ids:
            errors.append('duplicate or empty scene id %r' % sc.get('id'))
        sc['id'] = sid
        seen_ids.add(sid)
        lines = sc.get('lines')
        min_lines = 2 if sc['id'] in ('intro', 'outro') else 4
        if not isinstance(lines, list) or len(lines) < min_lines:
            errors.append('scene %s must have at least %d lines' % (sid, min_lines))
            continue
        norm_lines = []
        for ln in lines:
            if isinstance(ln, str) and ln.strip():
                norm_lines.append([ln.strip()])
            elif isinstance(ln, list) and ln and isinstance(ln[0], str) and ln[0].strip():
                norm_lines.append([ln[0].strip()] + ([str(ln[1]).strip()] if len(ln) > 1 and ln[1] else []))
            else:
                errors.append('scene %s has invalid line entry %r' % (sid, ln))
        sc['lines'] = norm_lines

    script['episode'] = int(episode_num)
    script['slug'] = topic_obj['slug']
    script['topic'] = topic_obj['topic']
    script['title'] = str(meta.get('title', '')).strip()
    if not script.get('short_kicker'):
        script['short_kicker'] = script['title'].upper()[:48]
    shorts_ids = script.get('shorts')
    ch_ids = [s['id'] for s in chapters]
    shorts_n = int(CHANNEL.get('shorts_count', 5))
    if not isinstance(shorts_ids, list) or not all(x in ch_ids for x in shorts_ids) or len(shorts_ids) < min(3, len(ch_ids)):
        script['shorts'] = ch_ids[:min(shorts_n, len(ch_ids))]
    th = script.get('thumb') if isinstance(script.get('thumb'), dict) else {}
    raw_word = str(th.get('word') or topic_obj['topic']).strip()
    # Trim at whole-word boundaries (2-4 uppercase words, never clip mid-word)
    word_parts = raw_word.split()[:4]
    clean_word = ' '.join(word_parts).upper()
    script['thumb'] = {
        'word': clean_word,
        'badge': str(th.get('badge') or topic_obj.get('years') or 'YOUR LIFE AS').strip().upper(),
        'archetype': th.get('archetype') or '',
        'landmark': th.get('landmark') or '',
    }

    title = str(meta.get('title', '')).strip()
    if not (20 <= len(title) <= 85) or '<' in title or '>' in title:
        errors.append('meta.title must be 20..85 chars (target 40-70 chars) with no < or >')
    if title.endswith('?'):
        errors.append('meta.title must NOT end with a trailing "?" (use a concrete transformation/era/stake statement instead)')
    if 'your life as' not in title.lower():
        errors.append('meta.title must include "Your Life As" paired with a concrete historical era, stake, or number')

    # Cold open <= 10s word-count guard & >8 min mid-roll spoken word floor
    intro_words = sum(len(ln[0].split()) for ln in scenes[0].get('lines', []))
    # 36 words ~= 14 s of TTS, inside validate.py's 15 s cold-open limit (28 rejected good 31-37 word intros)
    if intro_words > 36:
        errors.append('intro cold open is too long (%d words; keep <= 36 words / 2-3 crisp lines so cold open stays <= 15s)' % intro_words)
    total_words = sum(len(ln[0].split()) for sc in scenes for ln in sc.get('lines', []))
    if total_words < 1200:
        errors.append('script too short (%d spoken words; need >= 1,450 words so runtime hits 9:00-13:30 / >8 min mid-rolls)' % total_words)
    outro_text = ' '.join(ln[0] for ln in scenes[-1].get('lines', [])).lower()
    if 'subscribe' in outro_text:
        errors.append('outro must NOT mention "subscribe" — end abruptly on the payoff + 5-8s visual next-episode bridge')
    desc = str(meta.get('description', '')).strip()
    if not (40 <= len(desc) <= 1500) or '<' in desc or '>' in desc:
        errors.append('meta.description must be 40..1500 chars with no < or >')
    tags = meta.get('tags') or []
    if not isinstance(tags, list) or sum(len(str(t)) for t in tags) >= 450:
        meta['tags'] = [str(t) for t in tags[:12]]
        while sum(len(t) for t in meta['tags']) >= 440 and meta['tags']:
            meta['tags'].pop()
    sources = meta.get('sources') or []
    if not isinstance(sources, list) or len(sources) < 3:
        errors.append('meta.sources must list at least 3 authoritative sources with URLs')

    # Zero health/quit legacy remnants
    spoken_all_txt = ' '.join(ln[0] for sc in scenes for ln in sc.get('lines', []))
    if re.search(r'what happens when you quit|talk to a doctor|1-800-quit|nicotine withdrawal', spoken_all_txt + ' ' + title, re.I):
        errors.append('legacy quit/medical phrasing is forbidden on Your Life As')

    expected_ch_count = n_ch + 2
    for lang in LANGS:
        tr = translations.get(lang)
        if not isinstance(tr, dict) or not tr.get('title') or not tr.get('intro') or not isinstance(tr.get('chapters'), list):
            errors.append('translations.%s missing title, intro, or chapters list' % lang)
        elif len(tr['chapters']) != expected_ch_count:
            errors.append('translations.%s.chapters has %d items, expected %d (intro + %d chapters + outro)' % (lang, len(tr['chapters']), expected_ch_count, n_ch))

    return errors


def translate_chapters(script, meta):
    """Translate title, intro and the exact chapter names (intro + chapters + outro) into the 5 languages."""
    names = [str(sc.get('name') or sc.get('tag') or sc['id']) for sc in script['scenes']]
    intro = ' '.join(ln[0] for ln in script['scenes'][0]['lines'][:2])
    prompt = (
        'Translate this YouTube video title, intro and list of chapter names into Spanish (es), Portuguese (pt), '
        'Hindi (hi), French (fr) and German (de). Keep each chapter name short. Return EXACTLY %d chapter names per '
        'language, in the same order, one for each English name.\n\n'
        'Title: %s\nIntro: %s\nChapter names (%d): %s\n\n'
        'Return JSON: {"es": {"title": "...", "intro": "...", "chapters": [...]}, "pt": {...}, "hi": {...}, "fr": {...}, "de": {...}}'
    ) % (len(names), meta.get('title', ''), intro, len(names), json.dumps(names, ensure_ascii=False))
    out = {}
    for attempt in range(1, 4):
        try:
            out = gemini_client.generate_json(prompt, temperature=0.2, max_output_tokens=8192)
        except gemini_client.GeminiError as e:
            print('Translation attempt %d failed: %s' % (attempt, e), flush=True)
            continue
        if all(isinstance(out.get(l), dict) and len(out[l].get('chapters') or []) == len(names) for l in LANGS):
            print('Chapter names re-translated to match the script (%d chapters).' % len(names), flush=True)
            return out
        print('Translation attempt %d returned the wrong number of chapters; retrying.' % attempt, flush=True)
    return out

def generate_script_bundle(ep_dir, episode_num, topic_obj, next_topic_obj):
    """Ask Gemini for script.json, meta.json, and translations.json; validate & retry up to 3 times."""
    min_ch = int(CHANNEL.get('min_chapters', 6))
    max_ch = int(CHANNEL.get('max_chapters', 10))
    target_ch = min(max_ch, max(min_ch, 8))
    next_name = next_topic_obj['topic'] if next_topic_obj else 'our next topic'
    system = (
        f'You are the lead scriptwriter for the YouTube channel "{CHANNEL["channel"]}". '
        'Write crisp, vivid, deeply researched second-person narration in short punchy lines (10-18 words per line) '
        'with zero textbook filler that works both as a 9:00-13:30 YouTube documentary and as standalone 25-40s vertical Shorts. '
        'Return strictly valid JSON.'
    )
    base_prompt = f"""Write Episode {episode_num} for topic "{topic_obj['topic']}" (slug: "{topic_obj['slug']}").
Angle: {topic_obj.get('angle', topic_obj['topic'])}
Next episode for the 5-8s visual binge bridge in outro: "{next_name}"

{channel_rules_text()}
{engagement_rules_text()}
HOOK, RUNTIME & PACING RULES (strict):
- Cold open (intro, 2-3 punchy lines, <=36 words, <=15 seconds): drop straight into vivid action on Frame 0 so the chronological story starts by 0:10.
- Unified runtime: structure each of the {target_ch} chapters with 10-14 crisp spoken lines (~60-90 seconds per chapter) so total video runtime is 9:00-13:30 (~1,450-2,050 spoken words total; strictly >8:00 for mid-rolls and <14:50 unverified cap).
- Cut textbook exposition: every line must put "you" inside a sensory historical moment, danger, or turning point.
- Include a mid-video re-hook around chapter {target_ch // 2} raising the stakes for the climax.
- Line 1 of EVERY chapter MUST name the subject in a few natural words so viewers arriving on a Short immediately know who/what it is about. Vary how each line 1 starts.
- EVERY chapter ends on an open loop teasing the next turning point in the story's own words.
- Abrupt binge ending (outro, 2 short lines, 5-8 seconds total): 1 haunting/inspiring payoff line + 1 tight visual bridge into "{next_name}". ZERO "subscribe" CTA or slow outro filler.
- Title packaging: NO trailing "?" — pair "Your Life As..." with a concrete historical era, stake, or number (~40-70 chars).
- Include {target_ch} chapters (between {min_ch} and {max_ch}), plus 1 intro scene (id "intro", level 0) and 1 outro scene (id "outro", level {target_ch + 1}).
- Select the 5 strongest, most visual chapter IDs for "shorts".
- Provide "translations" for all 5 languages ("es", "pt", "hi", "fr", "de"), each with "title", "intro", and "chapters" (EXACTLY {target_ch + 2} translated chapter names matching intro + {target_ch} chapters + outro in order).

Return JSON with top-level keys "script", "meta", "translations":
{{
  "script": {{
    "episode": {episode_num},
    "slug": "{topic_obj['slug']}",
    "topic": "{topic_obj['topic']}",
    "title": "...",
    "short_kicker": "UPPERCASE SHORT KICKER",
    "next_topic": "{next_name}",
    "shorts": ["c1", "c2", "c3", "c4", "c5"],
    "thumb": {{"word": "2-4 UPPERCASE WORDS", "badge": "ERA OR YEARS"}},
    "scenes": [
      {{"id": "intro", "level": 0, "tag": "INTRO", "name": "Cold Open", "lines": [["Frame-0 action hook line 1."], ["Stakes hook line 2 (<=10s total)."]]}},
      {{"id": "c1", "level": 1, "tag": "YEAR • AGE", "name": "Chapter Name", "payoff_headline": "2-4 WORD PAYOFF", "short_hook": "4-7 WORD SHORT HOOK", "fact": "Short fact under 60 chars", "fact_at": 3, "lines": [["Line 1 naming the subject naturally."], ["..."], ["Open-loop final line teasing the next chapter."]]}},
      {{"id": "outro", "level": {target_ch + 1}, "tag": "NEXT LIFE", "name": "{CHANNEL.get('close_chapter', 'Would you have survived?')}", "lines": [["Haunting payoff line + comment hook."], ["Next, step into {next_name}."]]}}
    ]
  }},
  "meta": {{
    "title": "...",
    "title_tests": ["...", "...", "..."],
    "description": "2-3 gripping sentences with a concrete fact.",
    "tags": ["..."],
    "hashtags": ["#..."],
    "sources": ["Source label: https://...", "Source 2: https://...", "Source 3: https://..."]
  }},
  "translations": {{
    "es": {{"title": "...", "intro": "...", "chapters": ["..."]}},
    "pt": {{"title": "...", "intro": "...", "chapters": ["..."]}},
    "hi": {{"title": "...", "intro": "...", "chapters": ["..."]}},
    "fr": {{"title": "...", "intro": "...", "chapters": ["..."]}},
    "de": {{"title": "...", "intro": "...", "chapters": ["..."]}}
  }}
}}"""

    feedback = []
    for attempt in range(1, 4):
        prompt = base_prompt + ('\n\nFIX THESE ERRORS FROM PREVIOUS ATTEMPT:\n- ' + '\n- '.join(feedback) if feedback else '')
        print('Generating script.json, meta.json, translations.json with Gemini (attempt %d/3)...' % attempt, flush=True)
        try:
            out = gemini_client.generate_json(prompt, system=system, temperature=0.7, max_output_tokens=32768, timeout=240)
        except gemini_client.GeminiError as e:
            feedback = ['Your previous answer was not valid, complete JSON (%s). Return ONLY the JSON object, complete.' % str(e)[:160]]
            print('Gemini error on attempt %d: %s' % (attempt, e), flush=True)
            continue
        script = out.get('script')
        meta = out.get('meta')
        translations = out.get('translations')
        errs = validate_script_and_meta(script, meta, translations, episode_num, topic_obj)
        if errs and any(e.startswith('translations') for e in errs):
            # The translated chapter list is off by one or two: re-translate from the exact chapter
            # names instead of throwing the script away (even when other script errors remain).
            translations = translate_chapters(script, meta)
            errs = validate_script_and_meta(script, meta, translations, episode_num, topic_obj)
        if not errs:
            os.makedirs(ep_dir, exist_ok=True)
            json.dump(script, open(os.path.join(ep_dir, 'script.json'), 'w'), indent=1, ensure_ascii=False)
            json.dump(meta, open(os.path.join(ep_dir, 'meta.json'), 'w'), indent=1, ensure_ascii=False)
            json.dump(translations, open(os.path.join(ep_dir, 'translations.json'), 'w'), indent=1, ensure_ascii=False)
            print('Script, meta & 5-language translations validated: "%s"' % meta['title'], flush=True)
            return script, meta, translations
        print('Validation errors on attempt %d: %s' % (attempt, errs), flush=True)
        feedback = errs
    raise SystemExit('Failed to generate valid script/meta/translations after 3 attempts: %s' % feedback)


HISTORY_REFERENCE_SCENES = "# FILE: scenes.py\n\"\"\"Bright, animated historykit reference scenes.py (every narration line has motion, <=10s action intro, abrupt 5-8s binge outro).\"\"\"\nimport math\nimport skia\nfrom engine import *\nfrom scenekit import *\nfrom historykit import *\n\nERA = 'industrial'\n\ndef scene_intro(C):\n    \"\"\"Frame 0 opens immediately on vivid action (<=8-10s cold open, NO slow title card).\"\"\"\n    def draw(c, t):\n        p = clamp(t / max(0.1, C.dur))\n        # Instant camera push-in from Frame 0\n        z = lerp(1.04, 1.16, eout(p))\n        ox = math.sin(t * 2.2) * 18\n        c.save()\n        c.translate(W / 2 + ox, H / 2)\n        c.scale(z, z)\n        c.translate(-W / 2, -H / 2)\n        era_backdrop(c, era=ERA, t=t, mood='electric', w=W, h=H, horizon=0.72)\n        era_landmark(c, kind='tesla_lab', x=W * 0.72, y=H * 0.78, scale=1.18, era=ERA, t=t)\n        hero_figure(c, x=W * 0.28 + t * 14, y=H * 0.88, scale=1.62, archetype='inventor', era=ERA, t=t)\n        c.restore()\n        # Visual beat every line (2-4s): dynamic arc + stake callout\n        if len(C.ls) > 1 and t >= C.ls[1]:\n            lightning_arc(c, W * 0.34, H * 0.42, W * 0.72, H * 0.34, '#5CE1FF', t, seed=3, width=5.0)\n            a = eout((t - C.ls[1]) / 0.25)\n            rrect(c, 1180, 170, 1820, 265, 16, P('#120E0D', 0.78 * a))\n            text(c, '4 CENTS IN NEW YORK', 1500, 232, 42, 'anton', '#E8A838', a)\n    return draw\n\ndef scene_c1(C):\n    \"\"\"Dynamic chapter: distinct visual beat on EVERY narration line (every 2-4 seconds).\"\"\"\n    waypoints = [(0.16, 0.68, 'SMILJAN', ''), (0.48, 0.44, 'PARIS', ''), (0.84, 0.36, 'NEW YORK', '')]\n    def draw(c, t):\n        dur = max(1.0, C.dur)\n        # Find active narration line index so visuals shift every 2-4s\n        li = 0\n        for idx, lt in enumerate(C.ls):\n            if t >= lt:\n                li = idx\n        p = clamp(t / dur)\n        # Continuous lively camera pan + per-line beat framing\n        pan_x = math.sin(t * 0.85) * 42 + (li % 3 - 1) * 24\n        z = lerp(1.02, 1.14, eio(p))\n        c.save()\n        c.translate(W / 2 + pan_x, H / 2)\n        c.scale(z, z)\n        c.translate(-W / 2, -H / 2)\n        era_backdrop(c, era=ERA, t=t, mood='drama' if li % 2 == 0 else 'electric', w=W, h=H, horizon=0.72)\n        era_landmark(c, kind='ship' if li < 3 else 'tesla_lab', x=W * 0.72, y=H * 0.78, scale=1.12 + 0.04 * (li % 3), era=ERA, t=t)\n        hero_figure(c, x=W * (0.26 + 0.03 * (li % 4)), y=H * 0.88, scale=1.52, archetype='inventor', era=ERA, t=t)\n        c.restore()\n        # Animated historical map overlay during middle lines\n        if 2 <= li <= 5:\n            mp = clamp((t - C.ls[2]) / max(1.0, (C.ls[min(len(C.ls) - 1, 5)] - C.ls[2]) + 2.0))\n            history_map(c, W * 0.46, H * 0.18, W * 0.48, H * 0.54, waypoints, progress=mp, era=ERA, title='CROSSING THE ATLANTIC', t=t, a=0.95)\n        elif li >= 6:\n            lightning_arc(c, W * 0.30, H * 0.44, W * 0.70, H * 0.30, '#E8A838', t, seed=li + 1, width=4.5)\n    return draw\n\ndef scene_outro(C):\n    \"\"\"Abrupt 5-8s visual next-episode bridge.\"\"\"\n    def draw(c, t):\n        p = clamp(t / max(0.1, C.dur))\n        era_backdrop(c, era='ancient', t=t, mood='drama', w=W, h=H, horizon=0.74)\n        era_landmark(c, kind='colosseum', x=W * 0.74, y=H * 0.78, scale=1.15 + 0.08 * p, era='ancient', t=t)\n        hero_figure(c, x=W * 0.28, y=H * 0.88, scale=1.65, archetype='gladiator', era='ancient', t=t)\n        a = eout(t / 0.35)\n        rrect(c, 580, 190, 1340, 315, 18, P('#120E0D', 0.82 * a))\n        text(c, 'NEXT LIFE IN HISTORY', 960, 240, 30, 'black', '#E8A838', a)\n        text(c, 'STEP INTO THE ARENA', 960, 296, 48, 'anton', '#FFFFFF', a)\n    return draw\n\nBUILDERS = {'intro': scene_intro, 'c1': scene_c1, 'outro': scene_outro}\n"

HISTORY_REFERENCE_SFX = "# FILE: sfx.py\nMUSIC = \"history\"\n\ndef cues(m):\n    m.put(m.whoosh(), 0.05)\n    m.put(m.boom(), m.L('c1', 0))\n    m.put(m.ding(), m.L('c1', 3))\n    m.put(m.whoosh(), m.L('outro', 0))\n"


def sample_reference_scenes():
    """Return a clean, bright, animated historykit reference scenes.py and sfx.py.

    NEVER feeds old dark/static astronaut or quit-habit episodes to Gemini."""
    return HISTORY_REFERENCE_SCENES, HISTORY_REFERENCE_SFX


def check_scene_stills_motion_and_brightness(build_dir, scene_summary):
    """Programmatic code gate on smoke-rendered stills: reject >75% dark or frozen/static scenes."""
    import numpy as np
    from PIL import Image

    issues = []
    for x in scene_summary:
        sid = x['id']
        stills = sorted(glob.glob(os.path.join(build_dir, 'stills', '%s_*_clean.jpg' % sid)))
        if len(stills) < 2:
            issues.append('scene %s missing rendered stills for motion/brightness check' % sid)
            continue
        arrs = [np.asarray(Image.open(p).convert('L'), dtype=np.float32) for p in stills]
        means = [float(a.mean()) for a in arrs]
        dark_fracs = [float((a < 28.0).mean()) for a in arrs]
        if max(dark_fracs) > 0.75 or min(means) < 32.0:
            issues.append(
                'scene %s is too dark (min_luma=%.1f, max_dark=%.0f%% > 75%%): use bright historykit era_backdrop/landmarks'
                % (sid, min(means), max(dark_fracs) * 100.0)
            )
        diffs = [float(np.abs(arrs[i + 1] - arrs[i]).mean()) for i in range(len(arrs) - 1)]
        if max(diffs) < 1.5 or (sum(diffs) / len(diffs)) < 0.8:
            issues.append(
                'scene %s is FROZEN/STATIC (mean_diff=%.2f, max_diff=%.2f): animate camera, props, and visual beats every 2-4s'
                % (sid, sum(diffs) / len(diffs), max(diffs))
            )
    return issues


ENGINE_ONLY = {'hud', 'fact_card', 'caption_chunks', 'draw_caption'}


def engine_api_reference():
    """Return exact function signatures from engine.py, scenekit.py, and historykit.py."""
    import inspect
    out = []
    for mod_name in ('engine', 'scenekit', 'historykit'):
        mod = __import__(mod_name)
        lines = []
        for name, obj in vars(mod).items():
            if name.startswith('_'):
                continue
            if inspect.isfunction(obj) and obj.__module__ == mod_name:
                lines.append('  %s%s' % (name, inspect.signature(obj)))
        out.append('from %s import *:\n%s' % (mod_name, '\n'.join(lines)))
    return '\n'.join(out)


def _code_block(text, name):
    """Extract a named Python code block robustly even if Gemini varies markdown fence labels or omits a closing fence."""
    # Tolerate missing closing fence (\Z), CRLF, and python/python3/py fence labels
    blocks = re.findall(r'```(?:python3?|py)?[ \t]*\r?\n(.*?)(?:```|\Z)', text, re.S)
    # 1. Exact '# FILE: <name>' header inside a fenced block (matches prompt instructions)
    for b in blocks:
        first_line = b.lstrip().splitlines()[0].strip().lower() if b.lstrip() else ''
        if first_line in ('# file: ' + name.lower(), '# ' + name.lower()):
            return b.strip() + '\n'
    # 2. Content-based match inside fenced blocks
    if name == 'scenes.py':
        for b in blocks:
            if 'BUILDERS' in b:
                return b.strip() + '\n'
    elif name == 'sfx.py':
        for b in blocks:
            if 'def cues' in b and 'BUILDERS' not in b:
                return b.strip() + '\n'
    # 3. Standalone filename heading immediately before an opening fence
    m = re.search(r'(?im)^[ \t#*`]*?(?:file:\s*)?%s[ \t#*`]*\r?\n+```(?:python3?|py)?[ \t]*\r?\n(.*?)(?:```|\Z)' % re.escape(name), text, re.S)
    if m:
        return m.group(1).strip() + '\n'
    # 4. Unfenced '# FILE: <name>' fallback
    marker = '# FILE: %s' % name
    if marker in text:
        rest = text.split(marker, 1)[1]
        chunk = rest.split('# FILE: ', 1)[0].split('```', 1)[0]
        return (marker + chunk).strip() + '\n'
    # 5. Positional fallback
    idx = {'scenes.py': 0, 'sfx.py': 1}.get(name, 0)
    return (blocks[idx].strip() + '\n') if len(blocks) > idx else ''


def _write_fallback_scenes_and_sfx(ep_dir, script, timeline):
    """Deterministic historykit fallback so the pipeline NEVER crashes if Gemini scenes.py fails."""
    era = script.get('era') or 'industrial'
    topic = script.get('topic') or ''
    ids = [sc['id'] for sc in timeline['scenes']]
    lines = [
        '"""Auto-synthesized historykit scenes fallback."""',
        'from engine import *',
        'from scenekit import *',
        'import historykit as HK',
        '',
        'EP_ERA = %r' % era,
        'EP_TOPIC = %r' % topic,
        '',
        'def _make(C):',
        '    return HK.build_fallback_scene(C.sc, era=EP_ERA, topic=EP_TOPIC)',
        '',
        'BUILDERS = {',
    ]
    for sid in ids:
        lines.append('    %r: _make,' % sid)
    lines.append('}')
    open(os.path.join(ep_dir, 'scenes.py'), 'w').write('\n'.join(lines) + '\n')
    sfx_path = os.path.join(ep_dir, 'sfx.py')
    if not os.path.exists(sfx_path):
        open(sfx_path, 'w').write('MUSIC = "history"\n\ndef cues(m):\n    pass\n')
    print('WARN: Used deterministic historykit fallback for scenes.py (%d scenes)' % len(ids), flush=True)
    # Export stills for fallback scenes so Visual QA Gate #1A (drawing_example) always has images to inspect
    probes = []
    for ts in timeline['scenes']:
        d = max(1.0, float(ts['end']) - float(ts['start']))
        probes += ['%s:%.1f' % (ts['id'], d * frac) for frac in (0.2, 0.5, 0.8)]
    r = run([sys.executable, 'engine/render.py', ep_dir, '--still', ','.join(probes), '--clean'], capture=True)
    if r.returncode != 0:
        print('WARN: fallback still export failed (rc=%d): %s' % (r.returncode, (r.stderr or r.stdout)[-400:]), flush=True)


def generate_scenes_and_sfx(ep_dir, script, timeline, qa_feedback=''):
    """Ask Gemini to write scenes.py and sfx.py as plain code, then compile + smoke-render one still of EVERY scene.

    Retries with the exact error. Uses GEMINI_CODE_MODEL if set, else GEMINI_MODEL, falling back to flash-lite-latest."""
    scenes_ref, sfx_ref = sample_reference_scenes()
    kit_import = 'from historykit import *\n'
    scene_summary = [
        {'id': s['id'], 'level': s.get('level'), 'tag': s.get('tag'), 'name': s.get('name'),
         'fact': s.get('fact', ''), 'dur': round(ts['end'] - ts['start'], 1),
         'n_lines': len(s['lines']), 'first_line': s['lines'][0][0],
         'beat': s.get('beat', ''), 'choices': s.get('choices', [])}
        for s, ts in zip(script['scenes'], timeline['scenes'])
    ]
    ids = [s['id'] for s in script['scenes']]
    # Default: the same free flash-lite model (it wrote working scenes in the Dec 20 dry runs once given the real
    # engine contract); gemini-flash-latest's free quota ran out after a few calls. Override with GEMINI_CODE_MODEL.
    code_model = os.environ.get('GEMINI_CODE_MODEL') or None

    system = (
        'You are a senior Python + skia-python motion-graphics engineer working inside an existing video engine. '
        'You write complete, runnable files that only use helpers that really exist in the reference file or that you '
        'define yourself. 1920x1080, 30 fps.'
    )
    base_prompt = f"""Write scenes.py and sfx.py for Episode {script['episode']}: "{script['title']}".
Channel accent: {CHANNEL.get('accent', '#FF8A1F')}
{channel_rules_text()}

THE ENGINE CONTRACT (follow exactly, the reference file below shows it working):
- scenes.py starts with:
import math
import skia
from engine import *
from scenekit import *
{kit_import}- It must define BUILDERS, a dict mapping EVERY scene id {ids} to a builder function.
- A builder takes ONE argument, C, and RETURNS a function draw(c, t), where c is a skia.Canvas and t is seconds since
  the scene started. Example:
    def scene_c1(C):
        def draw(c, t):
            ...
        return draw
  Copy how the reference file splits a scene into timed shots and which helpers it calls (with the same arguments).
- Draw things that belong to THIS topic. Space helpers (draw_earth, draw_moon, rocket_*, person(suit=True or
  helmet=True)) are from an older astronaut episode: use them only if this topic is about space.
- Never draw captions, the HUD or fact cards, and never call hud, fact_card, caption_chunks or draw_caption:
  render.py adds them on top of your drawing. Spoken words are not available inside scenes.py; put the scene's
  text straight into your code as string literals.
- DYNAMIC MOTION EVERY 2-4 SECONDS (EVERY NARRATION LINE): NEVER draw a static or frozen frame! Shift camera pan/zoom,
  props, overlays, maps, or character motion on EVERY narration line (using C.ls timestamps, every 2-4 seconds).
- FRAME 0 ACTION COLD OPEN: intro opens immediately on vivid historical action at t=0.0 (NO slow title card >2s; cold open <=8-10s).
- BRIGHT HISTORYKIT VISUALS ONLY: always start every scene with a bright historykit era_backdrop(...) + era_landmark(...) + hero_figure(...)
  or history_map(...). NEVER use dark/black >75% backgrounds, NEVER import quitkit, and NEVER draw a "SUBSCRIBE FOR MORE" outro card
  (outro must be an abrupt 5-8s visual next-episode bridge).
- Keep the captions zone (bottom center, y > 900) and the HUD zone (top-left, x < 640 and y < 130) clear. Never crash for any t >= 0. Plain ASCII only in the code.
- Draw each scene's "beat" when it has one: "decision" = the two choices as big cards with a 10-to-0 countdown ring;
  "level_unlocked" = a bold LEVEL UNLOCKED / DAY badge pop with a progress bar; "xray_reveal" = an X-ray sweep that
  uncovers the hidden mechanism; "brain_trick" = the illusion or test itself, full frame, with a short on-screen timer.
- sfx.py defines def cues(m): and calls m.put(effect, time) with effects m.whoosh(), m.boom(), m.ding(), m.beep(),
  m.rumble(d), m.clunk(), m.splash(), m.buzz(), m.popfx(), m.crackle(d) and times from m.L(scene_id, line_index).
  Use 15-22 cues, and put a hit (m.boom() or m.ding()) on the line of every reveal: each decision outcome, each
  LEVEL UNLOCKED, each X-ray reveal and the brain-trick answer. It returns nothing.

ONLY these engine helpers exist. Call them with exactly these parameters (no other keyword arguments);
anything else you need, define yourself in scenes.py:
{engine_api_reference()}

Scenes to implement:
{json.dumps(scene_summary, indent=1)}

Reference scenes.py from this repo (complete and working):
```python
{scenes_ref}
```

Reference sfx.py from this repo:
```python
{sfx_ref}
```

Answer with exactly two fenced python code blocks and nothing else. The first starts with the line "# FILE: scenes.py",
the second with "# FILE: sfx.py"."""

    err_feedback = ''
    if qa_feedback:
        base_prompt += ('\n\nA VISUAL CHECK OF YOUR LAST VERSION FOUND THESE PROBLEMS. Fix every one (check the spelling of '
                        'all drawn text) and return both complete files again:\n' + qa_feedback)
    sp = os.path.join(ep_dir, 'scenes.py')
    xp = os.path.join(ep_dir, 'sfx.py')
    for attempt in range(1, SCENE_ATTEMPTS + 1):
        prompt = base_prompt + ('\n\nYOUR PREVIOUS FILES FAILED WITH THIS ERROR. Fix it and return both complete files again:\n' + err_feedback if err_feedback else '')
        print('Generating scenes.py & sfx.py with Gemini (attempt %d/%d)...' % (attempt, SCENE_ATTEMPTS), flush=True)
        try:
            text = gemini_client.generate_text(prompt, system=system, temperature=0.3, max_output_tokens=65536, model=code_model, timeout=300)
        except gemini_client.GeminiError as e:
            err_feedback = 'No usable answer (%s). Return the two code blocks.' % str(e)[:200]
            print(err_feedback, flush=True)
            continue
        scenes_code = _code_block(text, 'scenes.py')
        sfx_code = _code_block(text, 'sfx.py')
        if 'BUILDERS' not in scenes_code:
            preview = re.sub(r'\s+', ' ', (text or '')[:200])
            err_feedback = 'scenes.py was missing or had no BUILDERS dict. Always include BUILDERS = {...} at the bottom of scenes.py.'
            print('%s (raw_len=%d, extracted_len=%d, preview=%r)' % (err_feedback, len(text or ''), len(scenes_code), preview), flush=True)
            continue
        open(sp, 'w').write(scenes_code)
        open(xp, 'w').write(sfx_code or 'def cues(m):\n    pass\n')
        try:
            py_compile.compile(sp, doraise=True)
            py_compile.compile(xp, doraise=True)
        except Exception as e:  # noqa: BLE001
            err_feedback = 'Syntax error: %s' % e
            print(err_feedback, flush=True)
            continue

        # Smoke-render 6 stills spread across EVERY scene in one call, so a shot that only starts late in a scene
        # (and calls a helper that does not exist) is caught here, not in the contact sheets or the long render.
        probes = []
        for x in scene_summary:
            d = max(1.0, float(x['dur']))
            probes += ['%s:%.1f' % (x['id'], d * (k + 0.5) / 6) for k in range(6)]
        r = run([sys.executable, 'engine/render.py', ep_dir, '--still', ','.join(probes), '--clean'], capture=True)
        bad = ''
        if r.returncode != 0:
            bad = 'render.py --still (6 times in every scene) failed (rc=%d):\n%s\n%s' % (r.returncode, r.stdout[-600:], r.stderr[-1500:])
        if not bad:
            code_issues = []
            if 'quitkit' in scenes_code:
                code_issues.append('scenes.py must NOT import or use legacy quitkit')
            if re.search(r'''['\"][^'\"]*subscribe[^'\"]*['\"]''', scenes_code, re.I):
                code_issues.append('scenes.py must NOT draw a SUBSCRIBE / SUBSCRIBE FOR MORE outro card (use an abrupt 5-8s next-episode visual bridge)')
            if 'era_backdrop' not in scenes_code and 'historykit' not in scenes_code and 'HK.' not in scenes_code:
                code_issues.append('scenes.py must use bright historykit helpers (era_backdrop, era_landmark, hero_figure, history_map)')
            code_issues.extend(check_scene_stills_motion_and_brightness(os.path.join(ep_dir, 'build'), scene_summary))
            if code_issues:
                bad = 'Programmatic motion/brightness/code gates failed:\n- ' + '\n- '.join(code_issues)
        if not bad:
            print('scenes.py & sfx.py compiled, passed motion/brightness gates, and rendered 6 stills of every scene cleanly!', flush=True)
            return
        err_feedback = bad
        print(err_feedback, flush=True)
    print('Gemini scenes.py failed after %d attempts (%s); activating deterministic historykit fallback!' % (SCENE_ATTEMPTS, err_feedback[:240]), flush=True)
    _write_fallback_scenes_and_sfx(ep_dir, script, timeline)


def make_contact_sheet(image_paths, out_path, cols=4, thumb_w=420):
    # Imported here, not at the top, so Step 0 (--check-only) runs before setup.sh installs Pillow.
    from PIL import Image, ImageDraw

    imgs = []
    for p in image_paths:
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert('RGB')
        h = int(im.height * (thumb_w / im.width))
        imgs.append((os.path.basename(p), im.resize((thumb_w, h), Image.Resampling.LANCZOS)))
    if not imgs:
        return None
    cell_w = thumb_w + 16
    cell_h = max(im.height for _, im in imgs) + 32
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), (16, 18, 28))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = c * cell_w + 8
        y = r * cell_h + 24
        draw.text((x, r * cell_h + 6), label[:40], fill=(255, 210, 31))
        sheet.paste(im, (x, y))
    sheet.save(out_path, quality=85)
    return out_path


# Downscaled inspection copies (1024px JPEG q75) land here; the workflow uploads them as an artifact.
QA_DIR = None


QA_RULES = (
    '\nHow to judge: these are small preview copies, so tiny text can look soft; that alone is not a defect. '
    'Captions at the bottom and the HUD at the top left are drawn by the engine and are known good, so do not judge '
    'caption wording or spacing. Next-episode teasers in the outro are intended. '
    'A BLOCKER is: a black, blank, corrupt, dark (>75% dark), static, or frozen frame (e.g. 3 nearly identical frames across a chapter); '
    'a slow "SUBSCRIBE FOR MORE" outro card; drawn text that is garbled, misspelled, clipped mid-word, cut off by the frame '
    'edge, or covering the caption zone or the HUD; a broken or missing drawing where a scene should show one; anything '
    'graphic, a brand name, or a break of the channel content rules; imagery that clearly belongs to a different topic '
    '(for example an astronaut in a video about avalanches). Everything else is MINOR (style, taste, clutter).\n'
    'Return JSON: {"blockers": ["..."], "minor": ["..."], "summary": "one sentence"}'
)


def short_label(text, max_chars=12):
    """First 1-2 words of a tag, at most max_chars, upper case (for the thumbnail's corner labels)."""
    up = str(text).upper()
    m = re.search(r'\b(DAY|WEEK|MONTH|YEAR|HOUR)S?\s+\d+', up)
    if m:
        return m.group(0)[:max_chars]
    stop = {'THE', 'A', 'AN', 'OF', 'TO', 'AND', 'IN', 'ON', 'FOR', 'WITH', 'YOUR'}
    words = [w for w in re.sub(r'[^A-Z0-9\- ]+', ' ', up).split() if w not in stop]
    out = ''
    for w in words[:2]:
        cand = (out + ' ' + w).strip()
        if len(cand) > max_chars:
            break
        out = cand
    return out or (words[0][:max_chars] if words else '')

def run_vision_qa(label, prompt, image_paths):
    """Gemini Vision check. Only blockers fail the build; minor notes are kept in qa_report.json for review.

    The first dry runs failed on noise (soft caption text in the small previews, the outro's next-episode teaser,
    "cluttered" layouts), so the verdict now comes from a fixed list of real defects."""
    valid = [p for p in image_paths if p and os.path.exists(p)]
    if not valid:
        return {'label': label, 'pass': False, 'issues': ['No images found to inspect'], 'summary': 'Missing QA images', 'images': []}
    print('[QA] Inspecting %s (%d image(s)) with Gemini Vision...' % (label, len(valid)), flush=True)
    res = gemini_client.inspect_images_json(prompt + QA_RULES, valid, temperature=0.1, save_dir=QA_DIR)
    if isinstance(res, list):   # Gemini sometimes wraps the object in a list
        res = next((x for x in res if isinstance(x, dict)), {})
    if not isinstance(res, dict):
        res = {}
    if 'blockers' in res:
        blockers = [str(b) for b in (res.get('blockers') or []) if str(b).strip()]
        passed = not blockers
    else:   # older answer shape
        blockers = res.get('issues') or []
        passed = bool(res.get('pass'))
    minor = [str(m) for m in (res.get('minor') or []) if str(m).strip()]
    print('[QA] %s -> %s | %s' % (label, 'PASS' if passed else 'FAIL', res.get('summary', '')), flush=True)
    for iss in blockers:
        print('     - BLOCKER: %s' % iss, flush=True)
    for iss in minor:
        print('     - minor: %s' % iss, flush=True)
    return {'label': label, 'pass': passed, 'issues': blockers, 'minor': minor, 'summary': res.get('summary', ''),
            'images': [os.path.basename(p) for p in valid]}

def publish_from_bank(dry_run=False, force=False):
    """Send the oldest banked episode to Make as soon as Make has uploaded the previous one; it takes the next free slot."""
    ok, why = bank.ready_to_post(CHANNEL['raw'], CHANNEL['make_check'], int(CHANNEL.get('bank_min_gap_hours', 44)))
    print(why, flush=True)
    if not ok and not dry_run and not force:
        print('Nothing posted this run; %d banked episode(s) wait for the next run.' % len(bank.load()), flush=True)
        return
    entry = bank.oldest()
    print('Publishing banked episode %d "%s" instead of building a new one.' % (entry['episode'], entry['title']), flush=True)
    ep_dir = bank.withdraw(entry)
    if dry_run:
        r = subprocess.run([sys.executable, 'engine/publish.py', ep_dir] + ['--dry-run'], cwd=REPO, capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        both = r.stdout + r.stderr
        if 'Dry run: nothing pushed.' not in both and 'Make has not checked since' not in both and 'on the media branch' not in both:
            raise SystemExit('Dry run of banked episode %d failed (rc=%d).' % (entry['episode'], r.returncode))
        print('DRY RUN COMPLETE: banked episode %d "%s" unpacked and passed publish checks (nothing pushed, still banked).'
              % (entry['episode'], entry['title']), flush=True)
        return
    run([sys.executable, 'engine/publish.py', ep_dir])   # validates, picks the slot, pushes media, records on main
    bank.remove(entry)
    print('DONE: banked episode %d "%s" published (%d left in the bank).' % (entry['episode'], entry['title'], len(bank.load())), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check-only', action='store_true', help='Run Step 0 QUEUED check and exit')
    ap.add_argument('--dry-run', action='store_true', help='Build + full visual QA + dry-run publish (no push)')
    ap.add_argument('--force', action='store_true', help='Bypass Step 0 QUEUED check')
    ap.add_argument('--bank', action='store_true', help='Build + full QA, then store the episode in the video bank (engine/bank.py) instead of publishing')
    ap.add_argument('--slug', default='', help='Build a specific topic slug from topics.json')
    ap.add_argument('--jobs', type=int, default=4, help='Parallel render workers for engine/render.py')
    args = ap.parse_args()

    # Step 0: QUEUED guard
    status, msg = check_queue_status()
    print(msg, flush=True)
    if args.check_only:
        sys.exit(0)
    if not args.bank and not args.slug and bank.load():
        # banked videos go out one per Make check (bank.ready_to_post), so the channel gets scheduled ahead
        publish_from_bank(dry_run=args.dry_run, force=args.force)
        return
    if status != 'BUILD' and not args.force and not args.bank:
        print('Nothing to do.', flush=True)
        sys.exit(0)

    # Step 1: Pick topic & next episode number
    topics_path = os.path.join(REPO, 'topics.json')
    topics = replenish_topics_if_needed(topics_path)
    topic_obj, next_topic_obj = pick_topic(topics, args.slug or None)
    ep_log_path = os.path.join(REPO, 'episodes.json')
    ep_log = json.load(open(ep_log_path)) if os.path.exists(ep_log_path) else []
    next_ep = bank.next_episode(ep_log)   # counts banked episodes too
    ep_dir = os.path.join(REPO, 'episodes', 'ep%02d-%s' % (next_ep, topic_obj['slug']))
    build_dir = os.path.join(ep_dir, 'build')
    global QA_DIR
    QA_DIR = os.path.join(build_dir, 'qa')
    os.makedirs(build_dir, exist_ok=True)
    print('Building %s Episode %d (%s) -> %s' % (CHANNEL['channel'], next_ep, topic_obj['slug'], ep_dir), flush=True)

    # Step 2: Generate script.json, meta.json, translations.json
    script, meta, _ = generate_script_bundle(ep_dir, next_ep, topic_obj, next_topic_obj)

    # Step 3: Voiceover
    run([sys.executable, 'engine/make_vo.py', ep_dir])
    timeline = json.load(open(os.path.join(build_dir, 'timeline.json')))

    # Step 4: Generate scenes.py & sfx.py, then pre-render visual QA. A failed check goes back to Gemini once
    # with the exact issues, up to 3 rounds (the RUNBOOK asks for at least two rounds of looking), before giving up.
    qa_feedback = ''
    QA_ROUNDS = 3
    for qa_round in range(1, QA_ROUNDS + 1):
        for d in ('stills', 'sheets'):
            for f in glob.glob(os.path.join(build_dir, d, '*.jpg')):
                os.remove(f)
        generate_scenes_and_sfx(ep_dir, script, timeline, qa_feedback)

        qa_results = []

        # Visual QA Gate #1A: Drawing example still
        # Mid-scene stills from the first two chapters (the intro's first second is often an empty background).
        ch_first = [sc['id'] for sc in script['scenes'][1:3]]
        still_imgs = []
        for sid in ch_first:
            shots = sorted(glob.glob(os.path.join(build_dir, 'stills', '%s_*.jpg' % sid)))
            if shots:
                still_imgs.append(shots[len(shots) // 2])
        still_imgs = still_imgs or sorted(glob.glob(os.path.join(build_dir, 'stills', '*.jpg')))
        qa_results.append(run_vision_qa(
            'drawing_example',
            f'Inspect this clean drawing example frame for {CHANNEL["channel"]}: "{meta["title"]}". '
            'Check: crisp vector graphics, readable labels (no garbled text or boxes), high contrast, '
            'no blank/black blowout, and full compliance with channel visual rules'
            + (' (nothing graphic, no brands, no body-shape visuals).' if IS_QUIT else '.'),
            still_imgs[:2],
        ))

        # Visual QA Gate #1B: Contact sheets for ALL scenes (engine/render.py --sheet)
        run([sys.executable, 'engine/render.py', ep_dir, '--sheet'])
        sheets = sorted(glob.glob(os.path.join(build_dir, 'sheets', 'sheet_*.jpg')))
        for idx in range(0, len(sheets), 3):
            batch = sheets[idx:idx + 3]
            qa_results.append(run_vision_qa(
                'contact_sheets_%d' % (idx // 3 + 1),
                f'Inspect these contact sheets (3 frames per scene) for {CHANNEL["channel"]}: "{meta["title"]}". '
                f'The outro naming the next episode ("Next time: {script.get("next_topic", "")}") is expected, not an error. '
                'Judge visual defects and content-rule breaks; the spoken script was already checked, but check the spelling of all drawn text. '
                'Check every scene for: clear readable captions (bottom center), HUD top-left clear of drawn text, '
                'no broken drawings/black frames/overlapping text, and compliance with channel visual rules'
                + (' (nothing graphic, no brands, no body-shape visuals).' if IS_QUIT else '.'),
                batch,
            ))

        if all(r['pass'] for r in qa_results):
            break
        qa_feedback = '\n'.join('- %s: %s' % (r['label'], i) for r in qa_results if not r['pass'] for i in (r['issues'] or [r['summary']]))
        if qa_round < QA_ROUNDS:
            print('Pre-render QA round %d failed; regenerating scenes with the issues.' % qa_round, flush=True)

    if not all(r['pass'] for r in qa_results):
        report_path = os.path.join(build_dir, 'qa_report.json')
        json.dump({'episode': next_ep, 'slug': topic_obj['slug'], 'all_passed': False, 'checks': qa_results}, open(report_path, 'w'), indent=2)
        raise SystemExit('Pre-render Visual QA FAILED. Refusing to waste render time or publish.')

    # Step 5: Full Render + Mix + Assemble (with 95MB guard) + Thumb + Shorts + Validate
    run([sys.executable, 'engine/render.py', ep_dir, '--jobs', str(args.jobs)])
    run([sys.executable, 'engine/mix.py', ep_dir])
    run([sys.executable, 'engine/assemble.py', ep_dir])
    tags = {sc['id']: str(sc.get('tag') or '') for sc in script['scenes']}
    # Ensure bright payoff-art thumbnail metadata has clean whole-word 2-4 word headline
    if isinstance(script.get('thumb'), dict) and script['thumb'].get('word'):
        script['thumb']['word'] = ' '.join(str(script['thumb']['word']).split()[:4]).upper()
    json.dump(script, open(os.path.join(ep_dir, 'script.json'), 'w'), indent=1, ensure_ascii=False)
    run([sys.executable, 'engine/thumb.py', ep_dir])
    run([sys.executable, 'engine/shorts.py', ep_dir])
    run([sys.executable, 'engine/validate.py', ep_dir])

    # Visual QA Gate #2A: Final 8 frames from validate.py (build/check/f*.jpg)
    final_8 = sorted(glob.glob(os.path.join(build_dir, 'check', 'f*.jpg')))
    final_sheet = make_contact_sheet(final_8, os.path.join(build_dir, 'check', 'qa_final_8_sheet.jpg'), cols=4, thumb_w=440)
    qa_results.append(run_vision_qa(
        'final_8_frames',
        f'Inspect these 8 frames sampled across the final 1920x1080 video for "{meta["title"]}". '
        'Verify no black/frozen/corrupt frames, crisp readable captions, clean HUD, and strong visual progression.',
        [final_sheet] if final_sheet else final_8,
    ))

    # Visual QA Gate #2B: Every Short preview (build/check/short*.jpg or extracted frame)
    short_previews = sorted(glob.glob(os.path.join(build_dir, 'check', 'short*.jpg')))
    if not short_previews:
        for sp in sorted(glob.glob(os.path.join(build_dir, 'short*.mp4'))):
            out_p = os.path.join(build_dir, 'check', os.path.basename(sp).replace('.mp4', '.jpg'))
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '4', '-i', sp, '-frames:v', '1', '-vf', 'scale=540:-2', out_p], check=True)
            short_previews.append(out_p)
    short_sheet = make_contact_sheet(short_previews, os.path.join(build_dir, 'check', 'qa_shorts_sheet.jpg'), cols=3, thumb_w=360)
    qa_results.append(run_vision_qa(
        'every_short_preview',
        f'Inspect every native 9:16 vertical YouTube Short preview for "{meta["title"]}". '
        'Check: story-matched live chapter artwork framed cleanly vertically, bold hook header & phrase-grouped captions '
        'strictly inside mobile safe zones, no progress bar clutter, no clipped/overlapping text, and no dark/blank/corrupt frames.',
        [short_sheet] if short_sheet else short_previews,
    ))

    # Visual QA Gate #2C: Thumbnail. On a fail, Gemini Vision picks two cleaner frames from the clean stills
    # rendered during the scene check (the first dry runs failed on frames full of on-screen text) and a shorter word.
    thumb_path = os.path.join(build_dir, 'thumbnail.jpg')
    thumb_qa = None
    ch_ids = [sc['id'] for sc in script['scenes'][1:-1]]
    for t_try in range(1, 4):
        thumb_qa = run_vision_qa(
            'thumbnail_try_%d' % t_try,
            f'Inspect this 1280x720 YouTube thumbnail for "{meta["title"]}". '
            'Check: bright vibrant historical payoff art (NEVER dark), large >=40%-height hero subject, max 3 visual elements, '
            'bold 2-4 word uppercase headline with zero mid-word clipping, strictly clear of YouTube bottom-right duration badge. '
            'Dark background, clipped words, text in the bottom-right corner, or text too small for a phone is a BLOCKER.',
            [thumb_path],
        )
        if thumb_qa['pass'] or t_try == 3:
            break
        cands = [p for p in sorted(glob.glob(os.path.join(build_dir, 'stills', '*_clean.jpg')))
                 if os.path.basename(p).rsplit('_', 2)[0] in ch_ids]
        if len(cands) > 24:
            cands = [cands[int(i * len(cands) / 24)] for i in range(24)]
        os.makedirs(os.path.join(build_dir, 'qa'), exist_ok=True)
        # 4 x 240 px columns = 1024 px wide, so the inspection copy keeps the labels readable
        sheet = make_contact_sheet(cands, os.path.join(build_dir, 'qa', 'thumb_candidates.jpg'), cols=4, thumb_w=240) if cands else None
        pick = {}
        try:
            if sheet:
                pick = gemini_client.inspect_images_json(
                    f'These are labelled frames from the video "{meta["title"]}". The thumbnail failed QA: '
                    f'{json.dumps(thumb_qa["issues"])}. Pick the two frames with ONE big, clear subject and the least '
                    'on-screen text: "left" should show the start of the story, "right" the most dramatic moment. '
                    'Also give a shorter uppercase thumbnail word (2-4 words, max 18 chars) and a 1-2 word label for each '
                    'half (max 12 chars). '
                    'Return JSON: {"left": "<label>", "right": "<label>", "word": "...", "left_label": "...", "right_label": "..."}',
                    [sheet], temperature=0.2, save_dir=QA_DIR)
            else:
                pick = gemini_client.generate_json(
                    f'The thumbnail for "{meta["title"]}" had these QA issues: {json.dumps(thumb_qa["issues"])}. '
                    'Return a cleaner, shorter uppercase thumbnail word (1-2 words, max 14 chars) as JSON: {"word": "..."}',
                    temperature=0.3)
        except gemini_client.GeminiError as e:
            print('Thumbnail repair call failed: %s' % e, flush=True)
        for side in ('left', 'right'):
            lab = str(pick.get(side, ''))
            m = re.match(r'(.+)_(\d+(?:\.\d+)?)_clean(?:\.jpg)?$', lab)
            if m and m.group(1) in ch_ids:
                script['thumb'][side] = [m.group(1), float(m.group(2))]
            if pick.get(side + '_label'):
                script['thumb'][side + '_label'] = short_label(pick[side + '_label'])
            elif script['thumb'].get(side):
                script['thumb'][side + '_label'] = short_label(tags.get(script['thumb'][side][0], ''))
        if pick.get('word'):
            script['thumb']['word'] = str(pick['word']).strip().upper()[:18]
        json.dump(script, open(os.path.join(ep_dir, 'script.json'), 'w'), indent=1, ensure_ascii=False)
        print('Thumbnail retry with %s' % json.dumps(script['thumb']), flush=True)
        run([sys.executable, 'engine/thumb.py', ep_dir])
    qa_results.append(thumb_qa)

    report = {
        'channel': CHANNEL['channel'],
        'episode': next_ep,
        'slug': topic_obj['slug'],
        'title': meta['title'],
        'all_passed': all(r['pass'] for r in qa_results),
        'checks': qa_results,
    }
    report_path = os.path.join(build_dir, 'qa_report.json')
    json.dump(report, open(report_path, 'w'), indent=2, ensure_ascii=False)
    print('Saved visual QA report to %s (all_passed=%s)' % (report_path, report['all_passed']), flush=True)

    if not report['all_passed']:
        failed = [r['label'] for r in qa_results if not r['pass']]
        raise SystemExit('Visual QA FAILED on: %s. Refusing to publish.' % ', '.join(failed))

    # Step 6 (bank mode): store the finished episode; a scheduled run publishes it in its normal slot
    if args.bank:
        for t in topics:
            if t['slug'] == topic_obj['slug']:
                t['status'] = 'banked'
                t['episode'] = next_ep
        json.dump(topics, open(topics_path, 'w'), indent=1, ensure_ascii=False)
        bank.deposit(ep_dir, next_ep, topic_obj['slug'], meta['title'], extra_paths=['topics.json'])
        return

    # Step 6: Publish (or dry-run)
    pub_cmd = [sys.executable, 'engine/publish.py', ep_dir]
    if args.dry_run:
        pub_cmd.append('--dry-run')
        # publish.py ends a dry run with sys.exit('Dry run: nothing pushed.'), which exits with code 1,
        # so check its message instead of the exit code.
        print('+', ' '.join(pub_cmd), flush=True)
        r = subprocess.run(pub_cmd, cwd=REPO, capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        both = r.stdout + r.stderr
        if 'Make has not checked since' in both:
            # The media branch still holds the queued video; a real run only builds after it went public, so this
            # guard is expected in a dry run made while a video is queued. Everything before publish passed.
            print('Dry run: publish.py would wait for Make to pick up the queued video first (expected).', flush=True)
        elif 'Dry run: nothing pushed.' not in both:
            raise SystemExit('Dry-run publish failed (rc=%d).' % r.returncode)
        print('DRY RUN COMPLETE: %s Episode %d "%s" passed all QA & validation (nothing pushed).' % (CHANNEL['channel'], next_ep, meta['title']), flush=True)
        return

    for t in topics:
        if t['slug'] == topic_obj['slug']:
            t['status'] = 'done'
            t['episode'] = next_ep
            break
    json.dump(topics, open(topics_path, 'w'), indent=1, ensure_ascii=False)
    run(pub_cmd)
    print('DONE: %s Episode %d "%s" published.' % (CHANNEL['channel'], next_ep, meta['title']), flush=True)


if __name__ == '__main__':
    main()
