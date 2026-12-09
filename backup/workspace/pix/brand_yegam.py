from PIL import Image, ImageDraw, ImageFont
import random, math, os
F = '/home/claude/pix/fontdl/package/dist/'
fB = lambda s: ImageFont.truetype(F + 'Galmuri11-Bold.ttf', s)
fR = lambda s: ImageFont.truetype(F + 'Galmuri9.ttf', s)
GOLD = (214, 160, 60); GOLD2 = (150, 104, 34); CREAM = (240, 228, 200); BG = (18, 17, 20); GREY = (110, 106, 102); TEAL = (90, 190, 180)
bust = Image.open('bust_cutout.png').convert('RGBA')
os.makedirs('brand_rpg', exist_ok=True)
import numpy as np
def px_logo(n, w, col=GOLD, shadow=GOLD2):
    m = Image.open(f'logo/mask_{n}.png').convert('L')
    h = round(m.height * w / m.width)
    a = np.array(m.resize((w, h), Image.BOX)) / 255 > 0.38
    L = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0)); px = L.load()
    for y in range(h):
        for x in range(w):
            if a[y, x]:
                px[x + 1, y + 1] = (0, 0, 0, 255) if px[x + 1, y + 1][3] == 0 else px[x + 1, y + 1]
    for y in range(h):
        for x in range(w):
            if a[y, x]: px[x, y] = col + (255,)
    return L


def sh(d, xy, s, f, fill, anchor='la', o=(0, 0, 0)):
    x, y = xy
    d.text((x + 1, y + 1), s, font=f, fill=o, anchor=anchor); d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def note_icon(d, x, y, c):
    d.rectangle((x, y + 6, x + 3, y + 8), fill=c); d.rectangle((x + 3, y, x + 3, y + 7), fill=c); d.rectangle((x + 4, y, x + 6, y + 1), fill=c)

def dust(d, w, h, n, seed):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.randrange(w), r.randrange(h)
        d.point((x, y), fill=r.choice([(60, 54, 44), (80, 70, 50), (46, 44, 52)]))

# ---------- profile 128 -> 1024 ----------
S = 128
p = Image.new('RGBA', (S, S), BG); d = ImageDraw.Draw(p)
for r in range(64, 0, -1):
    c = tuple(int(BG[i] + (46 - BG[i]) * (1 - r / 64) * 0.9) for i in range(3))
    d.ellipse((64 - r, 64 - r, 64 + r, 64 + r), fill=(c[0] + 8, c[1] + 4, c[2]))
dust(d, S, S, 60, 3)
for k in range(0):  # no equalizer
    hgt = [10, 18, 26, 14, 30, 20, 12, 24, 16][k]
    x = 16 + k * 11
    for yy in range(104 - hgt, 104, 3): d.rectangle((x, yy, x + 7, yy + 1), fill=(70, 52, 24))
lg = px_logo('v', 62)
p.paste(lg, ((S - lg.width) // 2 + 1, (S - lg.height) // 2), lg)
d = ImageDraw.Draw(p)
d.ellipse((1, 1, S - 2, S - 2), outline=GOLD, width=2); d.ellipse((4, 4, S - 5, S - 5), outline=GOLD2)
p.convert('RGB').resize((1024, 1024), Image.NEAREST).save('brand_rpg/프로필_예감로고_도트.png')

# ---------- banner 640x360 -> 2560x1440 ----------
W, H = 640, 360
b = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(b); d.fontmode = '1'
for y in range(H):
    t = 1 - abs(y - 180) / 180
    d.line((0, y, W, y), fill=(int(18 + 14 * t), int(17 + 11 * t), int(20 + 8 * t)))
dust(d, W, H, 500, 7)
r = random.Random(11)
for x in range(0, W, 8):  # equalizer across the full strip
    if 120 < x < 520: continue
    dist = min(abs(x - 120), abs(x - 520)) / 120
    hgt = int(r.randint(10, 60) * max(0.25, 1 - dist))
    for yy in range(232 - hgt, 232, 3):
        d.rectangle((x, yy, x + 5, yy + 1), fill=GOLD2 if yy > 232 - hgt + 6 else GOLD)
d.line((0, 233, W, 233), fill=(60, 50, 36))
for _ in range(14):
    x, y = r.randrange(10, W - 10), r.randrange(135, 205)
    if 115 < x < 525: continue
    note_icon(d, x, y, r.choice([GOLD2, (120, 100, 70), TEAL]))
# safe-area window (127..513 x 127..233)
x0, y0, x1, y1 = 128, 128, 512, 232
d.rectangle((x0, y0, x1, y1), fill=(14, 13, 16), outline=GOLD)
d.rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 2), outline=GOLD2)
for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
    d.rectangle((cx - 2, cy - 2, cx + 2, cy + 2), fill=GOLD)
bs = bust.resize((bust.width * 2 // 5, bust.height * 2 // 5), Image.NEAREST)
b.paste(bs, (x0 + 6, y1 - 2 - bs.height), bs)
tx = x0 + 96
lg = px_logo('h', 160, CREAM, GREY)
b.paste(lg, (tx - 4, y0 + 8), lg)
sh(d, (tx, y0 + 72), '보컬 RPG · 노래 레벨업 퀘스트', fB(11), GOLD)
sh(d, (tx, y0 + 88), '보컬트레이너 김준성 · 현역 프로듀서', fR(10), CREAM)
# status window
sx0, sy0, sx1 = 399, y0 + 7, 510
d.rectangle((sx0, sy0, sx1, sy0 + 90), fill=(24, 22, 26), outline=GREY)
sh(d, (sx0 + 5, sy0 + 3), 'STATUS', fR(10), GOLD); sh(d, (sx1 - 5, sy0 + 3), 'Lv.99', fR(10), CREAM, 'ra')
STATS = ['발성', '음정', '박자', '발음', '호흡', '표현']
for i, k in enumerate(STATS):
    yy = sy0 + 17 + i * 12
    c = GOLD if i % 2 == 0 else TEAL
    sh(d, (sx0 + 5, yy), k, fR(10), CREAM)
    bx0, bx1 = sx0 + 29, sx1 - 29
    d.rectangle((bx0, yy + 3, bx1, yy + 8), fill=c)
    d.line((bx0, yy + 3, bx1, yy + 3), fill=tuple(min(255, v + 40) for v in c))
    sh(d, (sx1 - 5, yy), 'MAX', fR(10), GOLD, 'ra')
b.resize((2560, 1440), Image.NEAREST).save('brand_rpg/채널아트_예감로고_도트_2560x1440.png')
# previews
b.crop((0, 127, W, 233)).resize((2560, 424), Image.NEAREST).save('/tmp/banner_desktop.png')
