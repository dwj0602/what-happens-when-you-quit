# Video runbook: What Happens When You Quit

You are making the next video for **What Happens When You Quit** (@WhatHappensWhenYouQuit), a faceless YouTube
channel: "What Happens When You Quit ___", a day-by-day timeline of what changes in your body and your life after
quitting a habit. Daniel asked for **one video every other day** (since Dec 13, 2026), with Shorts every day. Nobody reviews the video before it goes public, so the
quality bar is yours. If you cannot reach it, **do not publish**: end with a clear message saying what went wrong.

How it reaches YouTube: `engine/publish.py` force-pushes `episode.mp4`, `thumbnail.jpg`, the Shorts (`short1.mp4` ...)
and `episode.json` to the `media` branch. The Make.com scenario "What Happens When You Quit - Daily YouTube Upload"
(id 7349891, team 2335878) reads `media/episode.json` every day at **10:47 AM New York time**. For a new video number
it uploads the video scheduled for its `publish_at` (**3:00 PM New York** on this channel's posting days: every other
day from Dec 14, 2026, `cycle_anchor` in channel.json; the sister channels What If It Was You and Inside Out post on
the days in between) and up to 5 Shorts, spread evenly from 8 AM to 9 PM over the two days until the next video
(about 2-3 a day, see `engine/schedule.py`), and remembers them in data store 221730 ("What Happens When You
Quit uploads", keys `ep<N>` and `<N>-shorts`). Schedule and labels live in `channel.json`.
This task runs every night at 10:13 PM New York. Step 0 makes it a no-op while the last video is still queued, so it
builds on the evening a video goes public, and the new video goes public at 3 PM two days later.

Budget: about 2-3 hours. Rendering takes 15-30 minutes on 2 CPUs.

## Content rules (health content: these keep it accurate, safe, on YouTube and monetizable)

- **Accurate science only.** Every claim comes from a health agency (CDC, NIH and its institutes such as NCI, NIDA,
  NIAAA, FDA, the Surgeon General, WHO, NHS) or a peer-reviewed study or major medical organization (American Cancer
  Society, American Heart Association, American Lung Association, Mayo Clinic, Cleveland Clinic). Open and read the
  page you cite (WebFetch); never take a number from a listicle, a quit-app blog or a viral "quit timeline" image.
  Viral timelines are often wrong; when sources disagree, use the more careful one (for smoking, the CDC and the
  2020 Surgeon General's report) and say "for many people", "on average", "studies find". Never overstate: no "your
  lungs heal completely", no "detox", no cures.
- **Not medical advice.** publish.py adds the channel's disclaimer to every description. The script says once, in
  plain words, to talk to a doctor or pharmacist about the best way to quit (validate.py checks). Never tell anyone
  to stop or change a prescribed medicine, never give doses, never name prescription drugs or quit aids by brand
  (say "nicotine replacement", "medicines your doctor can prescribe").
- **The alcohol safety note.** In any video about alcohol (or any topic where stopping suddenly can be dangerous):
  in the first 60 seconds, say and show on screen "If you drink heavily every day, stopping suddenly can be
  dangerous. Talk to a doctor before you stop." (sources: NIAAA, MedlinePlus: heavy-drinker withdrawal can cause
  seizures). Put the same sentence in meta.json `"safety"` (it goes near the top of the description). validate.py
  checks both. Never present a home "detox" plan. Topics about stopping prescription drugs, benzodiazepines or
  opioids are not allowed at all: those need a doctor, not a video.
- **No diet or body-shape content.** No weight loss or gain, calories, belly, body fat, "glow-up", or appearance
  before/after. If a source mentions weight change after quitting, leave it out. No topics about quitting foods or
  eating (sugar, carbs, fast food, snacking). validate.py blocks the common words.
- **No brands.** Never name or show a product, company or app: cigarette, vape or nicotine pouch brands, drinks,
  coffee chains, social apps, games, betting sites, quit aids or medicines. Say "social media apps", "energy drinks",
  "nicotine pouches". Draw generic objects with no logos (`quitkit` has them). validate.py checks a brand list.
- **Nothing graphic.** No diseased-organ close-ups, tumors, surgery, blood, needles, vomiting, hospital beds or
  death. Show damage as a gray tint and dots that fade, and risk as numbers and bars. Stylised organs from `quitkit`.
- **Hopeful, never shaming.** Talk to the viewer as someone who can do this. No scare tactics, no mocking people who
  still use. Never make the habit look cool: show it only as a plain object being put down, snapped or crossed out.
  Relapse is normal and part of quitting for most people; say so when it fits.
- **Free help in the description.** meta.json `"help"`: smoking, vaping or nicotine: "Free help to quit (US):
  1-800-QUIT-NOW or smokefree.gov"; alcohol or cannabis: "Free, confidential help (US): SAMHSA National Helpline
  1-800-662-4357"; gambling: "Free help (US): 1-800-GAMBLER". Verify a number on the official site before using it.
- **No sexual content**, nothing aimed at children, no politics. Every number checkable; every source kept.

## 0. Should this run do anything?

```bash
python3 -c "import json;e=json.load(open('episodes.json'));print(max(e,key=lambda x:x['publish_at']) if e else 'no episodes yet')"
```
- If the latest `publish_at` in `episodes.json` is in the future (the next video is already queued), **stop now** and
  reply "Video N is already queued for <date>; nothing to do." Use the latest date, not the last entry: entries can be
  out of order, and the build task runs on consecutive nights, so the last entry alone can trigger a second build while
  one is still queued (fixed Dec 18, 2026, as on the sister channels).
- If there is a last video and its `publish_at` has passed, check Make picked it up: with the Make tools
  (`data-store-records_list` on data store 221730), look for the key `ep<N>`. If it is missing, Make never uploaded
  video N (the scenario is off, or its YouTube connection is broken). **Stop**, do not overwrite the media branch,
  and tell Daniel exactly that (scenario 7349891, data store 221730). If the Make tools are not available in the
  session, carry on: publish.py itself refuses to replace a video Make has not had a chance to check.

## 1. Setup

```bash
bash setup.sh          # packages, Kokoro model (~350 MB), fonts. Must end with SETUP OK.
```

## 2. Pick the topic

1. **Dated topics first.** If a `todo` in `topics.json` has a `"best_window"` (`["MM-DD", "MM-DD"]`) that contains
   the publish day's date (two days after this run), take it.
2. **Timely check.** Otherwise spend 3-5 WebSearches on what people are searching and watching this week that
   touches a `todo` topic or a new topic that fits the format and rules: health news and new studies, awareness days
   (Great American Smokeout on the third Thursday of November, Dry January, Sober October, World No Tobacco Day on May
   31, Alcohol Awareness Month in April, New Year resolutions), new laws, viral stories. If one is clearly timely,
   move it to the front (or add it) and write one line in its `"why"` field saying why now.
3. Otherwise take the first `todo`. Never two videos about the same habit within 7 days. Never pick a topic only
   because it is trending if it breaks the content rules.

**Pick subjects people already search for (added Dec 18, 2026; Shorts views showed it).** The topic is a real,
named thing, event or habit with search demand this month: check with 2-3 WebSearches that people are talking about it
now. An invented scenario is fine only when it is tied to a real, named subject in the title and in line 1 of each
chapter. The content rules above still win.
For this channel: habits with steady search that the content rules allow (alcohol with its safety note, energy
drinks, phone scrolling). Tie the opening to a dated reason when there is one (Dry January from late December, a new
study this week).

The next `todo` after it is teased in the outro ("TOMORROW: WHAT HAPPENS WHEN YOU QUIT ___"). If fewer than 10 `todo`
remain, append 15 new ones in the same format that obey the content rules (good kinds: substances and nicotine
products, screen and phone habits, sleep habits, everyday habits with real research; follow-up angles on big topics
are fine, e.g. "Quit Smoking After 20 Years", "Quit Drinking for 30 Days").
Video number = last in `episodes.json` + 1 (1 if empty). Folder: `episodes/epNN-<slug>/`.

## 3. Research (WebSearch + WebFetch, 8-15 searches)

15-25 real, checkable facts, in time order from the first hour to years later: what changes in the body (heart,
lungs, blood, brain, sleep, senses), withdrawal (when it peaks, how long it lasts), cravings, risks that fall and how
far, money saved, mood, and how many people succeed and what helps. Read each source page and note the exact wording
behind every number. Keep every URL. If a number can't be confirmed, say it without the number. Never invent a
statistic, a timeline step or a quote.

## 4. Write `script.json`

```json
{"episode": 1, "slug": "smoking", "topic": "Smoking",
 "title": "What Happens When You Quit Smoking", "next_topic": "Caffeine",
 "short_kicker": "WHAT HAPPENS WHEN YOU QUIT SMOKING",
 "highlight": ["half"], "voice": "af_bella", "speed": 1.0,
 "thumb": {"left": ["c1", 5.0], "right": ["c8", 6.0], "word": "DAY BY DAY", "left_label": "DAY 1", "right_label": "YEAR 1"},
 "shorts": ["c3", "c6"],
 "scenes": [
  {"id": "open", "level": 0, "name": "Cold open", "fact": null, "fact_at": null, "lines": [["...", "..."]]},
  {"id": "c1", "level": 1, "tag": "20 MINUTES", "name": "Your Heart Slows Down", "fact": "Short fact under 60 characters", "fact_at": 4, "lines": [...]},
  ... chapters 2..N (6-9 chapters, levels 1..N in time order, each with a short "tag") ...,
  {"id": "close", "level": 99, "name": "Close", "fact": null, "fact_at": null, "lines": [...]}
 ]}
```
- `tag` is the time since quitting, shown big in the HUD, the chapter card and the Shorts: "20 MINUTES", "12 HOURS",
  "DAY 3", "WEEK 2", "MONTH 3", "YEAR 1", "YEAR 10". Under 14 characters. `name` says what changes (under 28
  characters).

**Hook rules (the first 30 seconds decide whether YouTube shows the video to more people):**
- Line 1 is a concrete, surprising change or real number, spoken within the first 3 seconds ("Twenty minutes after
  your last cigarette, your body starts fixing itself."). No greeting, no channel name, no "in this video".
- By line 3 the viewer knows what they get by the end (the open question the video answers, e.g. which day is
  hardest, what you get back by year one).
- Cold-open lines under 12 words; no background in the first 30 seconds.
- Pay off the opening question in the last chapters, so the hook is honest.

**Writing.** Second person, present tense, as if the viewer quit today ("You put out your last cigarette."). Warm,
calm, encouraging narrator; honest about the hard days. Short lines, one idea per line.
- Cold open: 5-7 lines, then: "This is what happens when you quit, day by day."
- Each chapter: 7-10 lines (30-45 s): what changes in the body, one surprising real fact, one sensory or everyday
  detail ("Food starts tasting like something again."), and a turn.
- Close: 3-4 lines: the honest summary, the line to talk to a doctor or pharmacist (if not said earlier), the comment
  question (which day would be hardest for you?), and the tease for the next video's topic (never say "tomorrow": the next video is two days away).
- Line = `["what the voice says", "caption"]`: numbers spelled out in the voice text, digits in the caption.
- `fact` + `fact_at` on 3-5 chapters, under 60 characters, each with its source in meta.json.
- Runtime target **5-7 minutes**. Voice `af_bella`, speed 1.0 (0.96 until Dec 13, 2026), every video (the channel's voice).

**Engagement rules.** "Entertaining" on this channel means surprising, relatable and hopeful. The content rules win
over every rule here.
- **End every chapter on a pull, never on a statistic.** The last line of each chapter except the final one points
  ahead ("But day three is the one most people remember.").
- **Plant one open loop early and pay it off late** ("There's one day that's harder than all the others. We'll get
  there."). It must be true and the video must pay it off.
- **Re-hook at the halfway point**: one line says the most surprising change is still coming, and why. Only if true.
- **Turn 1-2 surprising numbers into a guess**: ask, pause on a short line ("Guess."), then reveal. Use it on the
  most surprising number, not every number.
- **Never stack numbers.** No two lines in a row that each carry a statistic, no line with more than one number,
  and every big number gets a plain-language reaction right after it.
- **Small human details, light warmth.** One specific everyday detail per chapter (stairs, coffee, a car that
  doesn't smell, a morning without coughing). Light humor about everyday struggles is fine; never about illness,
  addiction or people who still use.
- **One choice moment** midway ("Day three. A craving hits. You have five minutes. What do you do?") answered with
  real, safe strategies from the sources. The close's comment question can refer back to it.
- **Vary the rhythm.** Mix 2-4 word punches with longer lines. At most one one-word line per chapter.
- **Cut anything that only explains.** Never pad to reach the runtime; add a better real detail instead.
- **Every chapter must work as a Short** (the best 5 become Shorts, watched by people who never saw the video). Line 1 of each
  chapter is a vivid change or surprising number under 12 words that makes sense with no context; the chapter's last
  line lands on its own.
- **Line 1 of every chapter names the subject in plain words** (added Dec 18, 2026), so a viewer who lands on its Short
  knows what the video is about within 2 seconds. Use the word a person would search for ("vaping", "drinking", "smoking"), not a pronoun
  or a scene detail alone. Example: "Day three without vaping. For many people, this is the peak." not "Day three. For many people, this
  is the peak." Before drawing scenes, count the chapters whose line 1 contains the topic
  word; every one must pass.

**Story rules (added Dec 13, 2026: Daniel asked for videos that tell a story and are entertaining, not just facts).**
These sit on top of the hook and engagement rules; the content rules above still win over every rule here.
- **One story, one main character: you.** Before writing lines, write the story in 3 sentences in your notes: what
  you want, what goes wrong or gets harder, how it ends. If you can't, the video is a list of facts; rethink it.
- **Shape:** the cold open drops the viewer into the most intense moment, then rewinds. Chapters climb: each one
  raises the stakes or adds a new problem. Around two thirds in comes a turn (a setback, a surprise, a hard choice).
  The last chapter is the climax and pays off the cold open.
- **Every chapter is a scene, not a topic.** Open on a specific moment (where you are, what is happening, what you
  want right now), put something at risk (time, money, safety, pride, a choice), let the facts happen to you inside
  that moment, and end on a turn or a punch. "The reactor splits uranium" is a topic; "Your first watch in the
  reactor room. One gauge flickers." is a scene that can then explain the reactor.
- **Every Short is a complete micro-story** (each chapter becomes a Short): hook in the first line, a problem by
  line 3, a turn in the middle, and a last line that pays off or leaves a sharp question. Read each chapter alone and
  ask: would a stranger watch to the end?
- **Recurring people and objects.** Give the story 1-2 recurring, fictional, ordinary characters or objects (a
  sister, a crewmate, a coach, an old controller) that come back and pay off at the end. Never real individuals.
- **Show the feeling, then the fact.** A sensory beat (cold air, shaking hands, a buzzing phone) before the number,
  then a reaction after it. Short quoted lines of dialogue are welcome ("Your coach just says: again.").
- **Narrator energy:** confident, conversational, contractions, present tense. Never "In this chapter", "Let's look
  at", "It's important to note".
- **Music is part of the story** (see step 9): punch lines of 3 words or fewer get the beat cut out under them, so
  save them for the moments that should hit hardest.
- **What Happens When You Quit: one personal journey, day by day.** In the cold open, give "you" one concrete,
  everyday reason to quit (to stop waking up tired, to save for something, to keep up with a kid). Chapters are moments
  from that journey: the first temptation, the hardest day dramatized (where you are, what you almost do), a small
  win, and the reason paid off at the end. The body facts are what is happening to you in each moment. Still not
  medical advice, no diet or body-shape content, and the help-line and doctor lines stay.

## 5. Voice

```bash
python3 engine/make_vo.py episodes/epNN-slug      # build/vo/*.wav + build/timeline.json, prints TOTAL
```
If the total is under 4:45 or over 8:00, adjust the script and run it again.


**Voice engine (added Dec 13, 2026).** `engine/make_vo.py` gets its audio from `engine/tts.py`. Kokoro (free, local) is the
default. Qwen TTS (paid API) is used only when `channel.json` has a `"tts"` block with `"engine": "qwen"` AND the build
environment has `DASHSCOPE_API_KEY` set. Never add or change the `"tts"` block yourself: Daniel switches it on after
hearing samples. If the make_vo.py output shows a line starting `!! VOICE`, the episode fell back to Kokoro: say so in
your end summary.

## 6. Draw the scenes: `scenes.py`

Start from the channel kit `engine/quitkit.py` (read its docstring) and the latest episode's `scenes.py` (video 1:
`episodes/ep01-smoking/`). More drawing examples: `reference/ep01-astronaut/scenes.py` (sister channel).
Look: dark clinical teal background (`bg()`), the glowing hologram body and stylised organs, the mint accent (`ACC`)
for recovery, smoky gray (`SMOKE`) for damage that fades as the days pass, coral (`WARN`) for cravings and risk, the
faceless gray character (`person()`) for everyday moments. Visualise every fact: day cards, the timeline, counters,
meters, before/after bars, the ECG, blood cells, coins for money saved. Every chapter needs at least 3 shots with
motion and something new on screen every 4-6 seconds (a cut, a slow camera push with `cam()`, a counter, a callout).
No static hold longer than 6 seconds. Give the guess and the choice moment their own shot.

```python
from engine import *
from scenekit import *
from quitkit import *

def scene_c1(C):                       # C.L(i) line start, C.E(i) end, C.p(i,t) 0..1, C.cut(i), C.dur
    def A(c, t, st):
        bg(c, t)
        body(c, 960, 960, 820, t, health=0.2, focus='heart')
    def B(c, t, st): ...
    shots = [(0, A), (C.cut(4), B)]
    return lambda c, t: run_shots(c, t, shots)

BUILDERS = dict(open=scene_open, c1=scene_c1, ..., close=scene_close)
```
Close scene: the chapter tags along the timeline, "WHICH DAY IS HARDEST?", "COMMENT BELOW", then "TOMORROW /
WHAT HAPPENS WHEN YOU QUIT" / <next topic> and a SUBSCRIBE button.

**Screen zones: never put drawn text or key action here**: captions y > 900 (centre); HUD top-left x < 640, y < 130;
fact card top-right x > 1230, y < 300 (only on `fact_at`); chapter title card centre during the first 1.5 s of each
chapter. Keep everything else inside x 60-1860, y 60-880.
**Mistakes to check for:** text overlapping captions/HUD, labels covering each other, numbers that don't match the
voice, glyphs rendering as boxes, flat white blowouts, empty static shots, anything that looks graphic or like a brand.

## 7. Look before rendering

```bash
python3 engine/render.py episodes/epNN-slug --sheet      # 3 stills per scene -> build/sheets/sheet_*.jpg
```
Make small inspection copies first (`python3 engine/qa_copies.py episodes/epNN-slug/build/sheets/sheet_*.jpg`, ~1024px JPEG q75
in `build/qa/`; Dec 20, 2026, to save usage) and open **every** copy with the Read tool. Fix and re-run. At least two rounds; the second must be clean. Also check
every frame against the content rules (nothing graphic, no brands, no body-shape images, numbers match the script).

## 8. Render (background, ~15-30 min)

```bash
cd episodes/epNN-slug && nohup python3 ../../engine/render.py . --jobs 2 > build/render.log 2>&1 &
```
Don't poll on a timer (removed Dec 20, 2026). Wait for the render process itself, which returns the moment it ends:
`timeout 590 tail --pid=$(pgrep -f 'engine/render.py . --jobs' | head -1) -f /dev/null; tail -3 build/render.log`
(repeat only if it timed out, since shell calls stop after 10 minutes). Routine builds now render in GitHub Actions, not here. Every scene must end `rc=0`.

## 9. Sound, assembly, thumbnail, Shorts

```bash
python3 engine/mix.py episodes/epNN-slug        # add 12-20 cues in episodes/epNN-slug/sfx.py: most cuts, every reveal; never louder than the voice
python3 engine/assemble.py episodes/epNN-slug   # -> build/final.mp4
python3 engine/thumb.py episodes/epNN-slug      # -> build/thumbnail.jpg (Read it)
python3 engine/shorts.py episodes/epNN-slug     # -> build/short1.mp4 ... short5.mp4
```

Music (changed Dec 13, 2026, Daniel found the old ambient pad sleepy): `engine/score.py` generates a beat-driven score in the style set by channel.json `"music"`. It builds in the cold open, drops on the title line and on every chapter, breaks down under each chapter's last line, and stops under punch lines of 3 words or fewer. In sfx.py, `STOPS(L, D)` adds extra silent beats before a big reveal and `DRIVE(L, D)` adds double-time hats for climaxes. Never go back to slow ambient music.

**Music tracks (added Dec 13, 2026, Daniel's choice).** Real tracks now replace the generated score. Before
`engine/mix.py`, attach the private repo `dwj0602/channel-music` (add_repo, read access) and clone it next to this repo,
so it sits at `../channel-music`. mix.py prints `music tracks ...` when it uses them; if it prints
`no tracks found, generated score`, the episode fell back to the generated music: say so in your end summary. Never copy
tracks into this public repo, and never add or remove tracks yourself.

Thumbnail: the left half is a "before" moment (early, smoky), the right half an "after" moment (late, healthy); set
`left_label`/`right_label` (e.g. "DAY 1" / "YEAR 1") and a 1-3 word `word` that adds to the title, never repeats it.
Set `"shorts"` in script.json to the most gripping chapters, strongest first (the first posts about an hour after
the video goes public; up to 5 are made (Dec 18, 2026, Daniel's choice: fewer, stronger Shorts), and shorts.py fills
the rest with other chapters of 16-60 s). Pick chapters whose line 1 names the subject and that land alone. Each must be
16-60 s. Read every preview in `build/check/` (as an inspection copy: `python3 engine/qa_copies.py` on them, then read `build/qa/`).

## 10. `meta.json`

**Title rules:** keep the channel's format, "What Happens When You Quit ___", so the series is recognizable. Add a
short, specific promise only when the video delivers it ("(Day by Day)", "for 30 Days", "After 20 Years"). Stay under
60 characters, front-load the searchable phrase (the first 40 characters must make sense alone), never promise
something the video doesn't deliver, no medical claims ("cure", "detox"). Write 3 candidates, pick the strongest and
say why in the final message.
- Thumbnail words add to the title and never repeat it: 1-3 words (e.g. title "What Happens When You Quit Smoking",
  thumbnail "DAY BY DAY" or "YEAR 1").
- Write the 3 titles into meta.json as `"title_tests"` (best first) for Studio's "Test & compare".

```json
{"title": "What Happens When You Quit Smoking (Day by Day)",
 "description": "Two or three sentences that hook with a real change and say where the timeline goes.",
 "safety": "Only for alcohol and similar topics: If you drink heavily every day, stopping suddenly can be dangerous. Talk to a doctor before you stop.",
 "help": ["Free help to quit (US): 1-800-QUIT-NOW or smokefree.gov"],
 "tags": ["what happens when you quit smoking", "quit smoking", "..."],
 "hashtags": ["#quitsmoking", "#health", "#whathappenswhenyouquit"],
 "title_tests": ["...", "...", "..."],
 "sources": ["Short label: https://...", "..."]}
```
Chapters, the disclaimer, the comment question and the AI-voice note are added automatically.

### 10b. `translations.json` (translated title + description, 5 languages)

Write `translations.json` in the episode folder so viewers searching in other languages find the video. Translate
accurately and naturally (not word for word), keep every number exactly right, and keep titles under 70 characters.
```json
{"es": {"title": "...", "intro": "the description, the safety note if any, the help line(s), the disclaimer and the comment question, translated", "chapters": ["one translated name per chapter, same order and count as the chapter list (intro and close included)"]},
 "pt": {...}, "hi": {...}, "fr": {...}, "de": {...}}
```
Chapter times, sources and hashtags are copied automatically. publish.py prints `localize: de, es, fr, hi, pt` when it
worked; if it prints `skipped`, fix the count or text it names, then publish. (Make has no "Apply translations"
scenario for this channel yet, so localizations.json just waits on the media branch.)

## 11. Validate and look one last time

```bash
python3 engine/validate.py episodes/epNN-slug
```
Must print VALIDATION PASSED. Make inspection copies (`python3 engine/qa_copies.py episodes/epNN-slug/build/check/*.jpg`) and read the 8 frames and the Shorts previews from `build/qa/`. Fix anything broken.
Re-read the script against your notes: every number and every timeline step must match a source you read.

## 12. Publish

```bash
python3 engine/publish.py episodes/epNN-slug
```
Must end with `PUBLISHED`. If it stops because Make has not checked the previous video yet, do not use `--force`;
stop and say so.

## 13. Final message (goes to Daniel's phone)

Video number, title (and why you chose it), when it goes public, runtime, the next video's topic, and anything you were
not happy with. If you stopped without publishing, say exactly why.

## Hook & Pacing Upgrades (Dec 2026)
- **First 5-10 seconds:** open immediately on the stakes/payoff (concrete number or vivid moment) and skip any slow setup.
- **Pacing:** add a visual or audio change every 15-20 seconds (new shot, camera move, counter/graphic pop, or SFX cue) to hold retention.
- **Bridge Shorts to the full video:** end every Short on a punchy payoff or cliffhanger pointing viewers to the full episode (Related video).

## Engagement formats (Dec 20, 2026, Daniel's choice)
These stack on the hook and pacing rules above. `engine/build_episode.py` gives Gemini the same rules.

### What Happens When You Quit: level unlocked ladder
Frame every day or milestone as a visible level the viewer unlocks ("DAY 3 UNLOCKED" badge pop with a progress bar),
escalate so the biggest change comes last, and tease that final level in the intro. Every health rule above still applies.

### Brain tricks and psychology experiments, only when relevant
When it fits the topic naturally, add ONE short "try it right now" moment the viewer does in real time: a quick illusion,
memory or attention test, or a "your brain is lying to you right now" reveal, with a short pause line ("Try it. Three
seconds.") and then why it works. It must be a real, well-documented effect listed in meta.json sources, safe to try
anywhere, and make no medical claims. Skip it when it would feel forced; never more than one per video.

### Shorts end on an open loop
The last line of every chapter picked for `"shorts"` teases the next reveal in the story's own words ("But the river was
about to fight back."), so only the full video (linked as the Related video) closes it. Never a line about the video
itself ("watch the full video"), because the same lines play in the long video, and never the same line twice.

## Automated builds (GitHub Actions + Gemini)
Routine builds can run automatically via `.github/workflows/build-video.yml` and `engine/build_episode.py` using Google Gemini (`GEMINI_API_KEY` secret) for scriptwriting, scene code, and all visual QA checks. See `GEMINI_ACTIONS.md` for maintenance details.

Every visual check stays: the drawing example, every contact sheet, the final 8 frames, every Short preview and the
thumbnail. Gemini Vision looks at the same 1024px q75 inspection copies (`build/qa/`, kept as a workflow artifact). If any
check fails, the workflow stops without publishing and opens a GitHub Issue (title starts `[auto-build]`) for Claude or
Daniel to review. Real publishes need the `CHANNEL_MUSIC_TOKEN` secret (read access to `dwj0602/channel-music`).
