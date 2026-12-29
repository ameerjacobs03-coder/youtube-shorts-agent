"""Repair finished batch 4 videos: re-render only the shots in rooms with a checkered floor (it flickered) and
hold the frame before each cut one frame longer (the first frame of a shot came out as a blurred stray). Voice, music and every other frame stay.
Usage: python fix_floor.py QUEUE_DIR [story numbers...]   -> QUEUE_DIR/fixed/<same name>.mp4   (finished ones are skipped)"""
import json, math, os, shutil, subprocess, sys, time
KIT = os.path.dirname(os.path.abspath(__file__)); BLOX = os.path.join(KIT, 'blox'); sys.path[:0] = [KIT, BLOX]
import run, post
from PIL import Image
FPS, W, H = 30, 1080, 1920
SLOT = {46: 14, 14: 46, 1: 18, 18: 1}   # story -> queue number where they differ


def checker(places, name):
    p = places.get(name, {})
    return p.get('floor') == 'checker' or (not p.get('floor') and (p.get('base') or name) in ('Hallway', 'Bathroom'))


def ranges(spec):
    n = math.ceil(spec['dur'] * FPS); cuts = [round(s['t0'] * FPS) for s in spec['shots']] + [n]
    return n, cuts, [(a, b - 1) for s, a, b in zip(spec['shots'], cuts, cuts[1:]) if checker(spec['places'], s['set'])]


def splice(d, src, out, n, cuts, new):
    """Copy src with the re-rendered frames put in and the stray frame at each cut replaced by the one before it."""
    post._init(d); shutil.rmtree(os.path.join(d, 'comp'), ignore_errors=True); os.makedirs(os.path.join(d, 'comp'))
    hold = set(cuts[1:-1]); size = W * H * 3; ff = post.FFMPEG
    r = subprocess.Popen([ff, '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    w = subprocess.Popen([ff, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', src,
                          '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                          '-c:a', 'copy', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    prev = None; i = 0
    while True:
        f = r.stdout.read(size)
        if len(f) < size: break
        if i in hold and prev: f = prev
        elif i in new:
            post.comp_frame(i, n); f = Image.open(os.path.join(d, 'comp', f'{i:05d}.jpg')).convert('RGB').tobytes()
        w.stdin.write(f); prev = f; i += 1
    w.stdin.close(); r.wait()
    if w.wait() or abs(i - n) > 1: raise RuntimeError(f'splice failed: {i} of {n} frames')


def fix(q, story):
    name = f'2026-12-26_{SLOT.get(story, story):02d}.mp4'; src = os.path.join(q, name); out = os.path.join(q, 'fixed', name)
    d = os.path.join(KIT, 'projects', f'blk{44 + story}'); spec = json.load(open(os.path.join(d, 'timed.json'), encoding='utf8'))
    n, cuts, rng = ranges(spec)
    if not rng or os.path.exists(out): return
    t = time.time(); fr = os.path.join(d, 'frames'); shutil.rmtree(fr, ignore_errors=True)
    run.sh([run.blender(), '-b', '--factory-startup', '-P', os.path.join(BLOX, 'compile.py'), '--', d], log=os.path.join(d, 'compile.log'))
    run.sh([sys.executable, os.path.join(BLOX, 'render_par.py'), d, str(run.procs()), '--frames', ','.join(f'{a}..{b}' for a, b in rng), '--out', 'frames'])
    new = {i for a, b in rng for i in range(a, b + 1)}
    miss = [i for i in new if not os.path.exists(os.path.join(fr, f'{i:05d}.jpg'))]
    if miss: raise RuntimeError(f'{len(miss)} frames did not render')
    splice(d, src, out + '.part.mp4', n, cuts, new); os.replace(out + '.part.mp4', out)
    for x in ('frames', 'comp'): shutil.rmtree(os.path.join(d, x), ignore_errors=True)
    print(f'story {story} {name}: {len(new)} frames redone in {time.time() - t:.0f} s', flush=True)


if __name__ == '__main__':
    q = os.path.abspath(sys.argv[1]); os.makedirs(os.path.join(q, 'fixed'), exist_ok=True)
    os.environ.setdefault('BLENDER', run.blender())
    for s in map(int, sys.argv[2:] or range(1, 61)):
        try: fix(q, s)
        except (Exception, SystemExit) as e: print(f'story {s} FAILED: {e}', flush=True)
    print('ALL FIXED', flush=True)
