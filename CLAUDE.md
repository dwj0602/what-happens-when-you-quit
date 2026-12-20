# What Happens When You Quit

**Run this first, before opening RUNBOOK.md** (added Dec 18, 2026 to save usage on nights with nothing to build):

```bash
python3 -c 'import json,datetime as d;e=json.load(open("episodes.json"));l=max(e,key=lambda x:x["publish_at"]) if e else None;print("QUEUED: %s %d goes public %s" % ("Video",l["episode"],l["publish_at_local"]) if l and d.datetime.fromisoformat(l["publish_at"].replace("Z","+00:00"))>d.datetime.now(d.timezone.utc) else "BUILD")'
```
If it prints `QUEUED`, stop right away without reading RUNBOOK.md, and reply with that line plus "nothing to do."
If it prints `BUILD`, follow RUNBOOK.md from step 0 (step 0 there also checks that Make picked up the last video).

This repo makes videos for the What Happens When You Quit YouTube channel (@WhatHappensWhenYouQuit: "What Happens When
You Quit ___", a day-by-day timeline of what changes in your body and life after quitting a habit). One video every other day (since Dec 13, 2026) and Shorts every day.

- Making the video: follow `RUNBOOK.md` step by step, including its content rules (accurate science from health
  agencies and studies, not medical advice, the alcohol safety note, no diet or body-shape content, no brands, nothing
  graphic). Do not skip the visual checks.
- `engine/` is the shared pipeline (from the sister channels); `engine/quitkit.py` is this channel's visual kit;
  `channel.json` holds the schedule, accent colour, labels and the Make ids.
- `reference/ep01-astronaut/` is a code reference from the sister channel Ten Levels Up, not a video for this channel.
- Generated files go in `episodes/*/build/` (git-ignored). Never commit video, audio or model files to `main`.
- The `media` branch holds only the latest video and is force-pushed by `engine/publish.py`. Make.com reads it every
  morning at 10:47 New York time (scenario 7349891, data store 221730).
- Never put passwords, API keys or tokens in this public repo.
- Automated GitHub Actions + Gemini builds live in `.github/workflows/build-video.yml` and `engine/build_episode.py` (see `GEMINI_ACTIONS.md`).
