"""Shared helpers for the blocky story Shorts (blkNN projects)."""
import json, os

TAN = [0.96, 0.8, 0.6]; YEL = [0.98, 0.8, 0.15]; BRN = [0.55, 0.34, 0.2]; DRK = [0.3, 0.18, 0.11]
GREY = [0.62, 0.64, 0.68]; SILVER = [0.75, 0.78, 0.82]; GREEN = [0.45, 0.8, 0.4]; WHITE = [0.93, 0.93, 0.95]
BLU = [0.35, 0.6, 0.95]


def P(skin, shirt, pants, **kw):
    kw.setdefault('shoes', [0.12, 0.12, 0.14]); kw.setdefault('height', 1.0)
    return dict(skin=skin, shirt=shirt, pants=pants, rbx=True, **kw)


def NOOB(**kw):
    """yellow head and arms, blue shirt, green trousers, no hair"""
    kw = {**dict(hair='bald', shoes=[0.3, 0.55, 0.15]), **kw}
    return P(YEL, [0.05, 0.4, 0.85], [0.35, 0.6, 0.18], **kw)


def A(who, at, **kw): return dict(who=who, at=at, **kw)


def seq(rows):
    """(text, set, cam, subject, actors[, options]) rows -> shots back to back; the voice step stretches them to fit."""
    out, t = [], 0.0
    for r in rows:
        text, st, cam, sub, actors = r[:5]; o = dict(r[5]) if len(r) > 5 else {}
        d = o.pop('d', max(1.2, 0.3 * len(text.split()) + 0.3))
        out.append(dict(t0=round(t, 3), t1=round(t + d, 3), text=text, set=st, cam=cam, subject=sub, actors=actors,
                        mood=o.pop('mood', 'sunny'), **o)); t += d
    return out


def dump(file, cast, shots, keys=(), places=None, things=None, music=None):
    n = len(shots); p = os.path.join(os.path.dirname(os.path.abspath(file)), 'timed.json')
    json.dump(dict(dur=shots[-1]['t1'], voice='am_puck', voice_speed=1.15, voice_pitch=1.07, keys=list(keys),
                   music=music or [[0, 'playful'], [0.55, 'suspense'], [0.8, 'playful']], cast=cast,
                   places=places or {}, things=things or {}, shots=shots), open(p, 'w', encoding='utf8'), indent=1)
    print('timed.json:', n, 'shots', round(shots[-1]['t1'], 1), 's')
