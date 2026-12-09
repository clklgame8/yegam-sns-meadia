from PIL import Image
import numpy as np, random, math
SK=(243,182,141); DK=(46,21,21); DK2=(60,34,32); WH=(247,245,250); LID=(30,6,1); LIP=(200,123,94)

BASE = None
def _load(path):
    global BASE
    BASE = np.array(Image.open(path).convert('RGBA')).astype(int)

def _put(a,x,y,c): a[y,x,:3]=c; a[y,x,3]=255

def _mouth(a, level):
    if level == 0: return
    for y in range(75, 81):
        for x in range(96, 112): _put(a, x, y, SK)
    if level == 1:   # small, natural
        rows = {75: (99, 108, 't'), 76: (99, 108, 'd'), 77: (101, 106, 'l')}
    else:            # medium
        rows = {75: (98, 109, 't'), 76: (97, 110, 'd'), 77: (98, 109, 'd'), 78: (100, 107, 'd'), 79: (101, 106, 'l')}
    for y, (x0, x1, k) in rows.items():
        for x in range(x0, x1 + 1):
            if k == 't': _put(a, x, y, WH if x0 < x < x1 else DK)
            elif k == 'd': _put(a, x, y, DK if x in (x0, x1) else DK2)
            else: _put(a, x, y, LIP)

def _blink(a):
    for y in range(45, 52):
        for x in list(range(82, 99)) + list(range(108, 124)):
            if a[y, x, 3] and not (a[y, x, 0] < 60 and y < 46): _put(a, x, y, SK)
    for (x0, x1) in ((84, 97), (110, 122)):
        for x in range(x0, x1):
            _put(a, x, 48 if x in (x0, x1 - 1) else 49, LID)

def _shift_region(a, src, pred, dx, dy):
    if dx == 0 and dy == 0: return
    H, W = src.shape[:2]
    pts = [(y, x) for y in range(H) for x in range(W) if src[y, x, 3] and pred(y, x, src[y, x])]
    for (y, x) in sorted(pts, key=lambda p: (-p[0] * (dy > 0) + p[0] * (dy <= 0))):
        ny, nx = y + dy, x + dx
        if 0 <= ny < H and 0 <= nx < W: a[ny, nx] = src[y, x]

HEAD = lambda y, x, c: y <= 91 and 40 <= x <= 140
HAND = lambda y, x, c: 124 <= y <= 178 and x >= 163 and not (c[2] > c[0] + 15)

_cache = {}
def frame(m, blink, head_dy, hdx, hdy):
    k = (m, blink, head_dy, hdx, hdy)
    if k in _cache: return _cache[k]
    a = BASE.copy()
    _mouth(a, m)
    if blink: _blink(a)
    if head_dy:
        src = a.copy(); _shift_region(a, src, HEAD, 0, head_dy)
    if hdx or hdy:
        src = a.copy(); _shift_region(a, src, HAND, hdx, hdy)
    im = Image.fromarray(a.astype('uint8'), 'RGBA')
    _cache[k] = im
    return im

HAND_ARC = [(0, 0), (0, -1), (1, -2), (1, -3), (1, -3), (1, -2), (0, -1), (0, 0)]
def state(fi, T, talking):
    """returns (m, blink, head_dy, hdx, hdy, body_dy) for frame index fi at 12fps"""
    blink = 1 if (T % 3.7) < 0.17 else 0
    body = -1 if math.sin(T * 2 * math.pi / 2.4) > 0.3 else 0   # slow breathing
    if not talking:
        return 0, 0, 0, 0, 0, body
    r = random.Random(fi // 2)
    m = r.choice([0, 1, 1, 2, 1, 2])
    head = 1 if (fi % 10) in (3, 4, 5) else 0          # gentle nod every ~0.8s
    hdx, hdy = HAND_ARC[(fi // 2) % len(HAND_ARC)]       # smooth hand arc
    return 0, 0, head, hdx, hdy, body

if __name__ == '__main__':
    import os, subprocess, shutil
    _load('/home/claude/pix/bust_cutout.png')
    fd = '/tmp/talk'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    W, H = BASE.shape[1], BASE.shape[0]
    for fi in range(12 * 7):
        T = fi / 12; talking = (T % 3.5) < 2.6
        m, b, hd, dx, dy, body = state(fi, T, talking)
        c = Image.new('RGBA', (W + 20, H + 10), (28, 26, 30, 255))
        c.alpha_composite(frame(m, b, hd, dx, dy), (10, 8 + body))
        c.convert('RGB').resize(((W + 20) * 4, (H + 10) * 4), Image.NEAREST).save(f'{fd}/f{fi:03d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{fd}/f%03d.png', '-vf', 'fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '/home/claude/pix/char_v2/말하는_캐릭터_미리보기.mp4'], check=True)
    for k, fi in (('a', 0), ('b', 5), ('c', 9)):
        pass
