from PIL import Image
import numpy as np, math, random

SRC = '/home/claude/pix/char_code/캐릭터_도트_원본.png'
BASE = np.array(Image.open(SRC).convert('RGBA')).astype(int)
DARK = (40, 22, 24); MOUTH = (112, 44, 46); INNER = (150, 72, 72); TEETH = (248, 242, 236); LIP = (212, 128, 112)

def _blink(a):
    from collections import Counter
    for (x0, x1) in ((66, 80), (90, 107)):
        seg = [tuple(c) for c in a[68, x0:x1]]
        base = Counter(seg).most_common(1)[0][0]
        for y in range(61, 67):
            for x in range(x0, x1):
                a[y, x] = base
        for x in range(x0 + 2, x1 - 2):
            t = (x - x0) / (x1 - x0)
            a[64 + (1 if 0.3 < t < 0.7 else 0), x] = DARK + (255,)
        a[65, x0 + 1] = a[65, x1 - 2] = (196, 130, 110, 255)

def _mouth(a, level):
    if level == 0: return
    if level == 1:
        rows = {90: (78, 94, 'D'), 91: (79, 93, 'T'), 92: (80, 92, 'M'), 93: (82, 90, 'L')}
    else:
        rows = {90: (77, 95, 'D'), 91: (78, 94, 'T'), 92: (78, 94, 'M'), 93: (79, 93, 'I'), 94: (81, 91, 'M'), 95: (83, 89, 'L')}
    col = {'D': DARK, 'T': TEETH, 'M': MOUTH, 'I': INNER, 'L': LIP}
    for y, (x0, x1, k) in rows.items():
        for x in range(x0, x1 + 1):
            c = col[k]
            if k in 'TMI' and x in (x0, x1): c = DARK
            a[y, x] = c + (255,)

def _shift(a, box, dx, dy, pred):
    if not dx and not dy: return
    x0, y0, x1, y1 = box
    src = a.copy()
    pts = [(y, x) for y in range(y0, y1) for x in range(x0, x1) if src[y, x, 3] and pred(src[y, x])]
    for (y, x) in pts:
        ny, nx = y + dy, x + dx
        if 0 <= ny < a.shape[0] and 0 <= nx < a.shape[1]: a[ny, nx] = src[y, x]

skin = lambda c: c[0] > 170 and c[0] > c[2] + 35
_cache = {}
def frame(eye=0, mouth=0, hand=0):
    k = (eye, mouth, hand)
    if k not in _cache:
        a = BASE.copy()
        if eye: _blink(a)
        _mouth(a, mouth)
        if hand: _shift(a, (98, 150, 150, 206), 0, -hand, skin)
        _cache[k] = Image.fromarray(a.astype('uint8'), 'RGBA')
    return _cache[k]

def state(fi, T, talking):
    eye = 1 if (T % 3.6) < 0.15 else 0
    body = -1 if math.sin(T * 2 * math.pi / 2.6) > 0.35 else 0
    if not talking: return 0, 0, 0, body
    mouth = random.Random(fi // 2).choice([0, 1, 1, 2, 1, 2])
    hand = [0, 1, 2, 2, 1, 0][(fi // 2) % 6]
    if (fi % 9) in (3, 4): body -= 1
    return 0, 0, hand, body  # 눈 깜빡임·입 움직임은 쓰지 않음 (선생님 요청)

if __name__ == '__main__':
    import os, shutil, subprocess
    fd = '/tmp/rig'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    W, H = BASE.shape[1], BASE.shape[0]
    for fi in range(12 * 8):
        T = fi / 12; talking = (T % 4) < 3
        e, m, h, b = state(fi, T, talking)
        c = Image.new('RGBA', (W, H + 4), (28, 26, 30, 255))
        c.alpha_composite(frame(e, m, h), (0, 2 + b))
        c.convert('RGB').resize((W * 4, (H + 4) * 4), Image.NEAREST).save(f'{fd}/f{fi:03d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{fd}/f%03d.png', '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '/home/claude/pix/char_code/캐릭터_말하는_움직임.mp4'], check=True)
    s = Image.new('RGBA', (3 * 60, 50), (28, 26, 30, 255))
    for i, k in enumerate([(0, 1, 0), (0, 2, 0), (1, 0, 0)]):
        s.alpha_composite(frame(*k).crop((58, 52, 118, 102)), (i * 60, 0))
    s.resize((s.width * 6, s.height * 6), Image.NEAREST).save('/tmp/rigface.png')
