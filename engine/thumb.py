"""Thumbnail generator (1280x720) -> build/thumbnail.jpg

Usage: python engine/thumb.py EP

Generates a bright, high-contrast "Your Life As..." historical hero thumbnail directly from
historykit payoff art (large >=40%-height hero, max 3 visual elements, bold 2-4 word uppercase
headline clear of YouTube's bottom-right timestamp corner, never clipping words mid-text).
"""
import os
import sys

import numpy as np
import PIL.Image as I
import skia

from common import CHANNEL, episode

EP, BUILD, S = episode(sys.argv[1])
import engine as E  # noqa: E402
import historykit as HK  # noqa: E402

TW, TH = 1280, 720
arr = np.zeros((TH, TW, 4), np.uint8)
surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
c = surf.getCanvas()
c.clear(skia.ColorBLACK)

th = S.get('thumb') or {}
topic = S.get('topic', '')
title = S.get('title', 'Your Life As ' + topic)
era = S.get('era') or HK.infer_era(title + ' ' + topic)
arch = th.get('archetype') or HK.infer_archetype(title + ' ' + topic)
lmark = th.get('landmark') or HK.infer_landmark(title + ' ' + topic, era)
badge = HK.fit_headline_words(th.get('badge') or S.get('years') or 'YOUR LIFE AS', max_words=4, max_chars=22)
raw_word = th.get('word') or topic
word = HK.fit_headline_words(raw_word, max_words=4, max_chars=24)

HK.payoff_hero_frame(
    c,
    era=era,
    archetype=arch,
    landmark=lmark,
    badge=badge,
    headline_text=word,
    t=2.5,
    w=TW,
    h=TH,
)

# Subtle "YOUR LIFE AS" eyebrow in top-left safe zone if badge is years/era
if badge and badge != 'YOUR LIFE AS':
    E.text(c, 'YOUR LIFE AS', TW * 0.055, TH * 0.078, 28, 'black', '#F3E5C8', 0.94, align='left',
           stroke=5, stroke_col='#0D0A09')

out = os.path.join(BUILD, 'thumbnail.jpg')
I.fromarray(arr[:, :, :3]).save(out, quality=92)
print(out, '%.0f KB' % (os.path.getsize(out) / 1024))
