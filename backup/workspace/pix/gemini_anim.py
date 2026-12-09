from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math, random, os, subprocess, shutil

SRC = '/home/claude/pix/char_gemini/gemini_원본.png'
base = Image.open(SRC).convert('RGB')
a = np.array(base).astype(int)
g = (a[:, :, 1] > 170) & (a[:, :, 0] < 140) & (a[:, :, 2] < 140)
gm = (a[:, :, 1] > a[:, :, 0] + 25) & (a[:, :, 1] > a[:, :, 2] + 25)
a2 = a.copy(); a2[:, :, 1] = np.where(gm, np.maximum(a[:, :, 0], a[:, :, 2]), a[:, :, 1])
alpha = Image.fromarray(np.where(g | gm & (a[:, :, 1] > 140), 0, 255).astype('uint8')).filter(ImageFilter.MinFilter(3))
BASE = Image.fromarray(a2.astype('uint8')).convert('RGBA'); BASE.putalpha(alpha)
P = 5  # art pixel size

def px_patch(box, draw_fn):
    """draw on a coarse grid (P px cells) inside box and return RGBA patch at full res"""
    x0, y0, x1, y1 = box
    w, h = (x1 - x0) // P, (y1 - y0) // P
    small = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(small), w, h)
    return small.resize((w * P, h * P), Image.NEAREST)

SKIN = (240, 184, 152); SKIN_SH = (222, 160, 128)
DARK = (58, 24, 24); MOUTH = (110, 40, 40); TEETH = (246, 240, 236); LIP = (200, 112, 100)

def mouth(img, level):
    if level == 0: return img
    box = (375, 430, 500, 480)
    def f(d, w, h):
        # cells: w=25, h=10 ; lip line around row 2
        if level == 1:
            d.polygon([(6, 2), (18, 2), (16, 4), (8, 4)], fill=MOUTH)
            d.line([(8, 2), (16, 2)], fill=TEETH)
            d.line([(9, 4), (15, 4)], fill=DARK)
        else:
            d.polygon([(5, 2), (19, 2), (17, 6), (7, 6)], fill=MOUTH)
            d.line([(7, 2), (17, 2)], fill=TEETH)
            d.polygon([(8, 4), (16, 4), (15, 5), (9, 5)], fill=(150, 70, 70))
            d.line([(8, 6), (16, 6)], fill=DARK)
            d.line([(9, 7), (15, 7)], fill=LIP)
    patch = px_patch(box, f)
    out = img.copy()
    # soften old lower lip shading under the open mouth
    cover = Image.new('RGBA', patch.size, SKIN + (0,))
    out.alpha_composite(patch, box[:2])
    return out

def blink(img):
    out = img.copy(); A = np.array(out)
    for (x0, y0, x1, y1, ly) in ((335, 306, 405, 336, 324), (452, 306, 535, 336, 324)):
        src = A[y1 + 2, x0:x1].copy()
        for y in range(y0, y1): A[y, x0:x1] = src
        out = Image.fromarray(A)
        d = ImageDraw.Draw(out)
        # closed lid: gentle downward arc, pixel-blocky
        for x in range(x0 + 6, x1 - 4, P):
            t = (x - x0) / (x1 - x0); dy = int(round(math.sin(t * math.pi) * 1)) * P
            d.rectangle((x, ly + dy, x + P - 1, ly + dy + P - 1), fill=DARK)
        A = np.array(out)
    return out

FR = {}
def frame(m, b):
    k = (m, b)
    if k not in FR:
        im = mouth(BASE, m)
        if b: im = blink(im)
        FR[k] = im
    return FR[k]

def state(T, talking, fi):
    b = 1 if (T % 3.6) < 0.15 else 0
    m = random.Random(fi // 2).choice([0, 1, 1, 2, 1, 2]) if talking else 0
    breath = math.sin(T * 2 * math.pi / 2.6)            # -1..1
    sh = 0.5 * (math.sin(T * 2 * math.pi / 0.9) if talking else 0)
    return m, b, breath, sh

def compose(T, talking, fi, scale=1.0):
    m, b, breath, sh = state(T, talking, fi)
    im = frame(m, b)
    W, H = im.size
    k = 1 + 0.006 * breath + 0.004 * sh                   # chest/shoulders rise
    nh = int(H * k)
    im2 = im.resize((W, nh), Image.BICUBIC)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im2, (0, H - nh))               # anchored at bottom
    if scale != 1.0:
        canvas = canvas.resize((int(W * scale), int(H * scale)), Image.LANCZOS)
    return canvas

if __name__ == '__main__':
    fd = '/tmp/gtalk'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    FPS = 24
    for fi in range(FPS * 8):
        T = fi / FPS; talking = (T % 4) < 3
        im = compose(T, talking, fi * 12 // FPS)
        bg = Image.new('RGBA', im.size, (28, 26, 30, 255)); bg.alpha_composite(im)
        bg.convert('RGB').resize((im.width // 2 * 2 // 1, im.height // 2 * 2 // 1)).save(f'{fd}/f{fi:03d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fd}/f%03d.png', '-vf', 'scale=640:-2', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '/home/claude/pix/char_gemini/말하는_움직임_미리보기.mp4'], check=True)
    sheet = Image.new('RGBA', (3 * 260, 220), (28, 26, 30, 255))
    for i, k in enumerate([(1, 0), (2, 0), (0, 1)]):
        c = frame(*k).crop((300, 260, 560, 480))
        sheet.alpha_composite(c, (i * 260, 0))
    sheet.resize((sheet.width * 2, sheet.height * 2)).save('/tmp/gsheet.png')
