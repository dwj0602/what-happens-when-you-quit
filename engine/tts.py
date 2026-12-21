"""Voice engines for make_vo.py.

Supports:
  1. Gemini Flash TTS (free tier / low-cost expressive narration via Google AI v1beta/interactions):
     Models verified against ai.google.dev/gemini-api/docs/speech-generation:
       - gemini-3.8-flash-lite-tts (fast workhorse single-speaker TTS)
       - gemini-3.8-flash-tts      (studio-grade expressive narration fallback)
     Batches multiple narration lines per request (e.g. per chapter, ~8-10 requests per episode
     instead of 50+) and splits the returned audio back into per-line clips via guided silence-valley
     detection so we stay well within free-tier daily request limits.
     If Gemini TTS is unavailable, rate-limited, or errors after retries, the WHOLE episode
     automatically falls back to Kokoro TTS so one video never mixes two different voices.

  2. Kokoro TTS (free, local ONNX, zero network/API keys) — always available as fallback/default.

  3. Qwen TTS (optional, if DASHSCOPE_API_KEY is set and engine == "qwen").
"""
import base64
import io
import json
import os
import time
import urllib.error
import urllib.request

import numpy as np
import soundfile as sf

SR = 24000
GEMINI_INTERACTIONS_URL = 'https://generativelanguage.googleapis.com/v1beta/interactions'
QWEN_URL = os.environ.get(
    'QWEN_TTS_URL', 'https://ap-southeast-1.maas.qwencloudapi.com/api/v1/services/audio/tts/SpeechSynthesizer')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_GEMINI_BATCH_LINES = 10
MAX_GEMINI_BATCH_CHARS = 1400


def _resample(x, sr):
    x = np.asarray(x, dtype=np.float32)
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr == SR or len(x) == 0:
        return x
    n = int(round(len(x) * SR / sr))
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)


def _decode_audio_bytes(raw_bytes):
    if raw_bytes[:4] == b'RIFF':
        x, sr = sf.read(io.BytesIO(raw_bytes), dtype='float32')
        return _resample(x, sr)
    # Headerless 16-bit signed little-endian PCM at 24 kHz
    pcm = raw_bytes[:len(raw_bytes) // 2 * 2]
    return np.frombuffer(pcm, dtype='<i2').astype(np.float32) / 32768.0


def _is_fatal_gemini_error(msg):
    """Case-insensitive check for daily quota exhaustion (429 PerDay / per day) or auth/model errors."""
    low = str(msg).lower()
    if any(tok in low for tok in ('per day', 'perday', 'requests_per_day', 'daily limit', 'http 404', 'http 403', 'http 401')):
        return True
    if 'http 429' in low and any(tok in low for tok in ('quota', 'day', 'exhausted', 'resource_exhausted')):
        return True
    return False


def settings(S):
    """Voice settings: script.json "tts" wins over channel.json "tts"."""
    cfg = {}
    p = os.path.join(ROOT, 'channel.json')
    if os.path.exists(p):
        try:
            cfg.update(json.load(open(p)).get('tts') or {})
        except (ValueError, OSError):
            pass
    cfg.update((S or {}).get('tts') or {})
    return cfg


def kokoro_all(texts, S, models, cfg=None):
    from kokoro_onnx import Kokoro
    cfg = cfg or settings(S)
    k = Kokoro(os.path.join(models, 'kokoro-v1.0.onnx'), os.path.join(models, 'voices-v1.0.bin'))
    voice = S.get('voice') or cfg.get('kokoro_voice') or 'bm_george'
    speed = float(S.get('speed') or cfg.get('kokoro_speed') or 0.96)
    out = []
    for t in texts:
        s, sr = k.create(t, voice=voice, speed=speed, lang='en-us')
        out.append(_resample(s, sr))
    return out


def _gemini_tts_one(text, model, voice, style, key):
    content_item = {'type': 'text', 'text': text}
    if style:
        content_item['annotations'] = [{'type': 'speech_metadata', 'style': style}]
    payload = {
        'model': model,
        'input': [{'type': 'user_input', 'content': [content_item]}],
        'response_format': {'type': 'audio'},
        'generation_config': {'speech_config': [{'voice': voice}]},
    }
    url = '%s?key=%s' % (GEMINI_INTERACTIONS_URL, key)
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        err_txt = ''
        try:
            err_txt = e.read()[:400].decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            pass
        raise RuntimeError('HTTP %s (%s): %s' % (e.code, model, err_txt)) from None

    # Standard v1beta/interactions audio response extraction
    b64 = None
    out_audio = data.get('output_audio') or {}
    if isinstance(out_audio, dict) and out_audio.get('data'):
        b64 = out_audio['data']
    if not b64:
        for item in (data.get('outputs') or []):
            if isinstance(item, dict):
                if item.get('data'):
                    b64 = item['data']
                    break
                for part in (item.get('content') or []):
                    if isinstance(part, dict) and part.get('data'):
                        b64 = part['data']
                        break
    if not b64:
        raise RuntimeError('no audio data in Gemini TTS response (%s)' % model)
    return _decode_audio_bytes(base64.b64decode(b64))


def _build_batches(texts, S=None, max_lines=MAX_GEMINI_BATCH_LINES, max_chars=MAX_GEMINI_BATCH_CHARS):
    """Group texts by chapter (from S['scenes']) when lengths match, else chunk into ~8-10 batches."""
    groups = []
    scenes = (S or {}).get('scenes') or []
    if scenes:
        scene_lens = [len(sc.get('lines') or []) for sc in scenes]
        if sum(scene_lens) == len(texts):
            idx = 0
            for n in scene_lens:
                if n > 0:
                    groups.append(list(texts[idx:idx + n]))
                    idx += n
    if not groups:
        # Target ~8-10 batches for a typical episode
        target_sz = max(1, min(max_lines, (len(texts) + 8) // 9)) if len(texts) > 10 else max(1, len(texts))
        for i in range(0, len(texts), target_sz):
            groups.append(list(texts[i:i + target_sz]))

    # Sub-split any overly long group so TTS stays crisp and reliable
    final_batches = []
    for grp in groups:
        cur, cur_chars = [], 0
        for line in grp:
            lc = len(line)
            if cur and (len(cur) >= max_lines or cur_chars + lc > max_chars):
                final_batches.append(cur)
                cur, cur_chars = [], 0
            cur.append(line)
            cur_chars += lc + 6
        if cur:
            final_batches.append(cur)
    return final_batches


def _split_batch_audio(audio, batch_texts):
    """Split a batched TTS audio clip into len(batch_texts) per-line clips using guided silence valleys."""
    n = len(batch_texts)
    if n <= 1:
        return [audio]
    total_len = len(audio)
    if total_len < int(SR * 0.15 * n):
        raise RuntimeError('batched audio too short to split (%d samples for %d lines)' % (total_len, n))

    # Compute 20 ms RMS envelope
    win = int(0.02 * SR)
    hop = int(0.01 * SR)
    n_frames = max(1, (total_len - win) // hop + 1)
    rms = np.zeros(n_frames, dtype=np.float32)
    for fi in range(n_frames):
        seg = audio[fi * hop:fi * hop + win]
        rms[fi] = float(np.sqrt(np.mean(seg * seg) + 1e-12))

    # Smooth RMS slightly (3-frame moving average) so brief consonant dips don't look like pauses
    if n_frames >= 5:
        rms = np.convolve(rms, np.ones(3, dtype=np.float32) / 3.0, mode='same')

    # Expected cumulative split fractions weighted by spoken character count
    weights = [max(4, len(t.strip())) for t in batch_texts]
    total_w = float(sum(weights))
    cuts = [0]
    cum = 0.0
    min_seg_samples = int(0.12 * SR)

    for k in range(n - 1):
        cum += weights[k]
        exp_frac = cum / total_w
        exp_sample = int(exp_frac * total_len)
        # Search window: +/- 18% of total duration around expected boundary, bounded by prev cut & remaining lines
        half_w = max(int(0.45 * SR), int(0.18 * total_len / max(1.0, n / 3.0)))
        lo = max(cuts[-1] + min_seg_samples, exp_sample - half_w)
        hi = min(total_len - min_seg_samples * (n - 1 - k), exp_sample + half_w)
        if lo >= hi:
            cuts.append(max(cuts[-1] + min_seg_samples, min(total_len - min_seg_samples, exp_sample)))
            continue
        f_lo = max(0, min(n_frames - 1, lo // hop))
        f_hi = max(f_lo + 1, min(n_frames, hi // hop + 1))
        sub = rms[f_lo:f_hi]
        # Score combines quietness + mild proximity preference to expected boundary
        rel_pos = np.linspace(-1.0, 1.0, len(sub), dtype=np.float32)
        norm_rms = sub / (float(np.max(sub)) + 1e-6)
        score = norm_rms + 0.12 * (rel_pos * rel_pos)
        best_f = f_lo + int(np.argmin(score))
        best_sample = min(hi, max(lo, best_f * hop + win // 2))
        cuts.append(best_sample)

    cuts.append(total_len)
    parts = [audio[cuts[i]:cuts[i + 1]].copy() for i in range(n)]
    for i, part in enumerate(parts):
        if len(part) < int(0.08 * SR):
            raise RuntimeError('split line %d too short (%d samples)' % (i, len(part)))
    return parts


def gemini_all(texts, cfg, key, S=None):
    models_to_try = [cfg.get('model') or 'gemini-3.8-flash-lite-tts']
    fb = cfg.get('fallback_model') or 'gemini-3.8-flash-tts'
    if fb and fb not in models_to_try:
        models_to_try.append(fb)
    voice = cfg.get('voice') or 'Charon'
    style = cfg.get('style') or 'warm, immersive historical documentary narrator in second person'
    batches = _build_batches(texts, S=S)
    print('VOICE: Gemini TTS batching %d lines into %d request(s)' % (len(texts), len(batches)), flush=True)

    last_err = None
    for model in models_to_try:
        out = []
        ok = True
        for bi, batch in enumerate(batches):
            joined = '\n\n...\n\n'.join(batch)
            for attempt in range(3):
                try:
                    x = _gemini_tts_one(joined, model, voice, style, key)
                    if len(x) < SR * 0.08 * len(batch):
                        raise RuntimeError('batched audio too short')
                    parts = _split_batch_audio(x, batch)
                    out.extend(parts)
                    break
                except Exception as e:  # noqa: BLE001
                    last_err = e
                    msg = str(e)
                    # Daily quota exhausted (case-insensitive) or 404/403/401 -> fail fast to next model / Kokoro
                    if _is_fatal_gemini_error(msg):
                        ok = False
                        break
                    if attempt == 2:
                        ok = False
                        break
                    time.sleep(3 * (attempt + 1))
            if not ok:
                break
        if ok and len(out) == len(texts):
            return model, out
    raise RuntimeError('Gemini TTS failed (%s)' % last_err)


def _qwen_one(text, cfg, key):
    inp = {'text': text, 'voice': cfg['voice'], 'format': 'pcm', 'sample_rate': SR}
    if cfg.get('instruction'):
        inp['instruction'] = cfg['instruction']
    body = {'model': cfg.get('model', 'qwen-audio-3.1-tts-plus'), 'input': inp}
    req = urllib.request.Request(
        cfg.get('url', QWEN_URL), data=json.dumps(body).encode(),
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
                 'X-DashScope-SSE': 'enable'})
    chunks, url, err = [], None, None
    try:
        r = urllib.request.urlopen(req, timeout=120)
    except urllib.error.HTTPError as e:
        raise RuntimeError('HTTP %s %s' % (e.code, e.read()[:300].decode('utf-8', 'replace'))) from None
    with r:
        for raw in r:
            line = raw.decode('utf-8', 'replace').strip()
            if not line.startswith('data:'):
                continue
            try:
                ev = json.loads(line[5:].strip())
            except ValueError:
                continue
            if ev.get('code'):
                err = '%s: %s' % (ev.get('code'), ev.get('message'))
            audio = ((ev.get('output') or {}).get('audio') or {})
            if audio.get('data'):
                chunks.append(base64.b64decode(audio['data']))
            if audio.get('url'):
                url = audio['url']
    if chunks:
        return _decode_audio_bytes(b''.join(chunks))
    if url:
        with urllib.request.urlopen(url, timeout=120) as r:
            x, sr = sf.read(io.BytesIO(r.read()), dtype='float32')
        return _resample(x, sr)
    raise RuntimeError(err or 'no audio in response')


def qwen_all(texts, cfg, key):
    out = []
    for i, t in enumerate(texts):
        for attempt in range(4):
            try:
                x = _qwen_one(t, cfg, key)
                if len(x) < SR * 0.1:
                    raise RuntimeError('audio too short')
                out.append(x)
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 3:
                    raise RuntimeError('line %d failed: %s' % (i, e)) from e
                time.sleep(2 * (attempt + 1))
    return out


def synth_all(texts, S, models):
    """Return (engine name, list of float32 mono arrays at 24 kHz), one per text."""
    cfg = settings(S)
    eng = (cfg.get('engine') or 'kokoro').lower()

    if eng == 'gemini':
        gkey = os.environ.get('GEMINI_API_KEY', '').strip()
        if not gkey:
            print('!! VOICE: Gemini TTS configured but GEMINI_API_KEY not set; falling back to Kokoro', flush=True)
        else:
            try:
                model_used, clips = gemini_all(texts, cfg, gkey, S=S)
                return 'gemini:' + model_used, clips
            except Exception as e:  # noqa: BLE001
                print('!! VOICE: Gemini TTS failed (%s); falling back to Kokoro for whole episode' % e, flush=True)

    elif eng == 'qwen':
        key = os.environ.get('DASHSCOPE_API_KEY', '').strip()
        if not key:
            print('!! VOICE: Qwen TTS configured but DASHSCOPE_API_KEY not set; falling back to Kokoro', flush=True)
        elif not cfg.get('voice'):
            print('!! VOICE: Qwen TTS missing voice; falling back to Kokoro', flush=True)
        else:
            try:
                return 'qwen', qwen_all(texts, cfg, key)
            except Exception as e:  # noqa: BLE001
                print('!! VOICE: Qwen TTS failed (%s); falling back to Kokoro for whole episode' % e, flush=True)

    return 'kokoro', kokoro_all(texts, S, models, cfg)
