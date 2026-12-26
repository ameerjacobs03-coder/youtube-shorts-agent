"""Batch 4 story engine: compact story lines -> timed.json, one project per story (see s1.py ... s4.py)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); sys.path.insert(0, PROJ)
from _rbxlib import *

STORIES = {}
HB, HBL, HBR, HG = [0.3, 0.18, 0.08], [0.95, 0.75, 0.25], [0.45, 0.25, 0.12], [0.86, 0.86, 0.88]
INK = [0.1, 0.07, 0.05]
LIB = {
    'Dad': P(TAN, [0.2, 0.55, 0.9], [0.25, 0.25, 0.35], hair='short', hair_color=HB, extras=['glasses']),
    'Mom': P(BRN, [0.9, 0.3, 0.45], [0.3, 0.3, 0.45], hair='long', hair_color=INK),
    'Mia': P(YEL, [1.0, 0.45, 0.2], [0.3, 0.3, 0.6], hair='pigtails', hair_color=HBR, height=0.8),
    'Leo': P(TAN, [0.25, 0.75, 0.35], [0.2, 0.25, 0.6], hair='spiky', hair_color=HBL, height=0.8),
    'Nia': P(DRK, [1.0, 0.75, 0.2], [0.5, 0.2, 0.6], hair='pigtails', hair_color=INK, height=0.8),
    'Sam': P(BRN, [0.9, 0.2, 0.2], [0.2, 0.2, 0.3], hair='cap', cap_color=[0.2, 0.4, 0.9], hair_color=INK, height=0.8),
    'Zoe': P(YEL, [0.65, 0.35, 0.9], [0.2, 0.5, 0.6], hair='long', hair_color=[0.85, 0.3, 0.15], height=0.8),
    'Max': P(DRK, [0.2, 0.8, 0.85], [0.25, 0.25, 0.3], hair='curly', hair_color=INK, height=0.8),
    'Noob': NOOB(height=0.8), 'Guy': NOOB(),
    'Grandpa': P(TAN, [0.55, 0.35, 0.25], [0.3, 0.3, 0.32], hair='grey_old', hair_color=HG, extras=['cardigan']),
    'Grandma': P(TAN, [0.75, 0.4, 0.7], [0.4, 0.3, 0.4], hair='bun', hair_color=HG, extras=['glasses', 'cardigan'], height=0.92),
    'Teacher': P(TAN, [0.5, 0.3, 0.8], [0.2, 0.2, 0.28], hair='bun', hair_color=HBR, extras=['glasses'], sleeves='long'),
    'Boss': P(TAN, [0.12, 0.16, 0.3], [0.12, 0.14, 0.2], hair='grey_old', hair_color=HG, extras=['collar', 'tie'], sleeves='long'),
    'Cop': P(BRN, [0.15, 0.25, 0.6], [0.1, 0.12, 0.25], hair='cap', cap_color=[0.08, 0.12, 0.35], hair_color=INK, extras=['tie', 'pocket'],
             tie_color=[0.05, 0.05, 0.1]),
    'Chef': P(YEL, [0.95, 0.95, 0.95], [0.25, 0.25, 0.3], hair='curly', hair_color=HB, extras=['apron'], apron_color=[0.9, 0.25, 0.2]),
    'Clerk': P(BRN, [0.2, 0.65, 0.4], [0.25, 0.25, 0.3], hair='short', hair_color=INK, extras=['apron'], apron_color=[0.95, 0.8, 0.3]),
    'Doc': P(DRK, [0.95, 0.97, 1.0], [0.5, 0.7, 0.8], hair='short', hair_color=INK, extras=['glasses', 'collar'], sleeves='long'),
    'Creep': P([0.82, 0.84, 0.8], [0.2, 0.2, 0.24], [0.12, 0.12, 0.14], hair='bald', extras=['tie'], sleeves='long', height=1.12),
    'Robot': P(SILVER, [0.55, 0.6, 0.7], [0.35, 0.4, 0.5], hair='bald', shoes=[0.2, 0.2, 0.25]),
}
VOICE = {'Dad': 'am_michael', 'Mom': 'af_bella', 'Mia': 'af_nicole', 'Zoe': 'af_nicole', 'Nia': 'af_heart', 'Leo': 'am_fenrir', 'Grandpa': 'bm_george',
         'Grandma': 'bf_emma', 'Teacher': 'bf_isabella', 'Boss': 'am_fenrir', 'Cop': 'am_michael', 'Chef': 'bm_fable', 'Clerk': 'am_michael',
         'Doc': 'bm_george', 'Creep': 'bm_george', 'Robot': 'bm_fable', 'Guy': 'am_michael', 'Sam': 'am_fenrir', 'Max': 'am_fenrir', 'Noob': 'am_fenrir'}
POS = {'C': ([0, -0.4], 0), 'L': ([-3.2, 0.5], 25), 'R': ([3.2, 0.5], -25), 'l': ([-1.9, 0.0], 25), 'r': ([1.9, 0.2], -25),
       'B': ([0, 2.6], 0), 'X': ([-5.6, 0.0], 90), 'Y': ([5.6, 0.0], -90)}
ROOMS = {
    'Kitchen': dict(wall='#fff4dc', lower='#3a8ad8', floor='tiles', windows=[-4, 4], light='warm', props=[
        ['fridge', -11.5, 6.0, 0], ['stove', -7.0, 6.5, 0], ['sink_unit', 7.0, 6.5, 0], ['clock', 0, 7.9, 0, {'z': 10}]]),
    'Living': dict(base='LivingRoom', props=[]), 'Bed': dict(base='Bedroom', props=[]), 'Class': dict(base='Classroom', props=[]),
    'Hall': dict(wall='#c9d7e8', lower='#3a5a9a', floor='checker', floor_color='#3a5a7a', light='panel', props=[
        ['lockers', -9.5, 7.2, 0, {'color': '#2f7ad8'}], ['lockers', 9.5, 7.2, 0, {'color': '#d83a3a'}], ['door', 0, 7.7, 0, {'color': '#3c6a4a'}],
        ['clock', 0, 7.9, 0, {'z': 10.5}]]),
    'Office': dict(base='Office', props=[]), 'Store': dict(base='Store', props=[]), 'Bath': dict(base='Bathroom', props=[]),
    'Park': dict(base='Park', props=[]), 'Yard': dict(base='Backyard', props=[]), 'Play': dict(base='Playground', props=[]),
    'Street': dict(kind='outdoor', ground='pavers', backdrop='houses', props=[['lamp_post', -10, 6, 0], ['tree', 13, 8, 0], ['bench', 9, 6, 0],
                                                                             ['hydrant', -8, 3.5, 0], ['car', -15, 14, 0]]),
    'City': dict(kind='outdoor', ground='asphalt', backdrop='city', props=[['car', 12, 9, 0], ['lamp_post', -10, 6, 0], ['trash_can', 9, 4.5, 0]]),
    'Dark': dict(wall='#3a3550', lower='#221e30', floor='wood', light='warm', windows=[-6, 6], props=[
        ['picture', 0, 7.9, 0, {'z': 7.5}], ['floor_lamp', -12, 5.5, 0], ['bookshelf', 11, 6.6, 0], ['armchair', -9, 5, 20]]),
    'Hotel': dict(wall='#7a3a3a', lower='#3a1e1e', floor='carpet', floor_color='#8a6a2a', light='warm', props=[
        ['door', -9, 7.7, 0, {'color': '#caa24a'}], ['door', 9, 7.7, 0, {'color': '#caa24a'}], ['door', 0, 7.7, 0, {'color': '#2a2a2a'}],
        ['plant', -12.6, 3, 0], ['plant', 12.6, 3, 0]]),
    'Court': dict(wall='#c8a878', lower='#5a3a22', floor='wood', light='panel', props=[
        ['bookshelf', -10.5, 6.8, 0, {'h': 8}], ['bookshelf', 10.5, 6.8, 0, {'h': 8}], ['counter', 0, 5.4, 0, {'w': 8, 'register': False, 'color': '#6a4226'}]]),
    'Lab': dict(wall='#e6f2f4', lower='#3ab0b8', floor='tiles', light='panel', props=[
        ['shelves', -10.5, 6.8, 0], ['desk', 10, 5.4, 0], ['whiteboard', 0, 7.85, 0, {'w': 8, 'z': 4.5}]]),
}


def T(*parts, top=2.0, h=3.0, col='#c8a070'):
    """small object on a stand: its parts sit on z = 0 of the table top"""
    out = [['block', col, [top, top * 0.8, h], [0, 0, h / 2]]]
    for p in parts:
        p = list(p); o = [p.pop()] if isinstance(p[-1], dict) else []
        x, y, z = p[-1]; out.append(p[:-1] + [[x, y, z + h]] + o)
    return out


def actor(tok):
    """Name@pos[>pos][:anim[/face]][*|**]   * = mouth moves, ** = the line is in this character's own voice"""
    own = tok.endswith('**'); talk = tok.endswith('*'); tok = tok.rstrip('*')
    who, _, rest = tok.partition('@'); pos, _, act = rest.partition(':')
    p0, _, p1 = pos.partition('>'); anim, _, face = (act or 'idle').partition('/')
    at, yaw = POS[p0]; a = A(who, list(at), anim=anim, face=face or 'neutral', yaw=yaw)
    if p1: a['walkTo'] = list(POS[p1][0])
    if talk: a['talk'] = [0, 99]
    return a, (VOICE.get(who, 'am_michael') if own else None)


def story(n, title, desc, tags, lines, cast=None, rooms=None, things=None, keys='', music=None, mood='sunny'):
    """lines: 'Room[+thing[@x,y]] cam actors... | text | opts'"""
    C, places, rows = {}, {}, []
    things = things or {}
    for ln in lines.strip().splitlines():
        ln = ln.strip()
        if not ln: continue
        head, text, *op = [x.strip() for x in ln.split('|')]
        rm, cam, *acts = head.split()
        room, *ths = rm.split('+'); pn = 'B' + rm.replace('+', '_').replace('@', '_').replace(',', '_').replace('.', '_').replace('-', 'm')
        if pn not in places:
            base = (rooms or {}).get(room) or ROOMS[room]
            if isinstance(base, str): base = ROOMS[base]
            sp = dict(base, props=[list(p) for p in base.get('props', [])])
            for th in ths:
                nm, _, xy = th.partition('@'); x, y = map(float, xy.split(',')) if xy else (0.0, 1.8)
                sp['props'].append([nm, x, y, 0, {'in_clear': True}])
            places[pn] = sp
        o, al, voice = {}, [], None
        if cam == 'ins':
            o['focus'] = acts[0]; sub = ''; o['move'] = 'push'
        else:
            for t in acts:
                a, v = actor(t); al.append(a); voice = voice or v
                if a['who'] not in C: C[a['who']] = (cast or {}).get(a['who']) or LIB[a['who']]
            sub = al[0]['who']
        if voice: o['voice'] = voice
        for kv in (op[0].split() if op else []):
            k, _, v = kv.partition('=')
            if k == 'crash': o['move'] = 'crash_in'; o['impact'] = 0.1
            elif k == 'night': o['mood'] = 'night'
            elif k in ('push', 'creep', 'reveal_push', 'lock'): o['move'] = k
            elif k in ('d', 'impact', 'side'): o[k] = float(v)
            elif k == 'fx': o['_fx'] = v
            else: raise ValueError(k)
        if '_fx' in o: al[0]['fx'] = [o.pop('_fx')]
        o.setdefault('mood', mood); rows.append((text, pn, cam, sub, al, o))
    rows = [(a, b, c, d or next(iter(C)), e, f) for a, b, c, d, e, f in rows]; rows[0][5].setdefault('move', 'reveal_push')
    STORIES[n] = dict(title=title, description=desc, hashtags=['#' + t for t in tags.split()] + ['#funny', '#animation', '#story', '#blocky'],
                      cast=C, shots=seq(rows), keys=keys.split(), places=places, things=things, music=music)


def look(name, **kw):
    """a library character with changes, e.g. look('Dad', height=0.4)"""
    return {**LIB[name], **kw}


CREEPY = [[0, 'suspense'], [0.6, 'dark']]


def load(n=None):
    for f in ([f's{(n - 1) // 15 + 1}.py'] if n else sorted(os.listdir(HERE))):
        if f.startswith('s') and f.endswith('.py'):
            exec(compile(open(os.path.join(HERE, f), encoding='utf8').read(), f, 'exec'), globals())
    return STORIES


def write(n, file):
    s = load(n)[n]; dump(file, s['cast'], s['shots'], keys=s['keys'], places=s['places'], things=s['things'], music=s['music'])


if __name__ == '__main__':   # engine.py [QUEUE_DIR]: make the 60 project folders and the queue json files
    load(); q = sys.argv[1] if len(sys.argv) > 1 else None
    for n, s in sorted(STORIES.items()):
        d = os.path.join(PROJ, f'blk{44 + n}'); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'shots.py'), 'w', encoding='utf8').write(
            f'"""{s["title"]}"""\nimport os, sys\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_b4"))\n'
            f'from engine import write\nwrite({n}, __file__)\n')
        if q:
            os.makedirs(q, exist_ok=True)
            json.dump({k: s[k] for k in ('title', 'description', 'hashtags')}, open(os.path.join(q, f'2026-12-26_{n:02d}.json'), 'w', encoding='utf8'),
                      ensure_ascii=False, indent=1)
    print(len(STORIES), 'stories')
