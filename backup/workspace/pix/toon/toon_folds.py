import sys, math
sys.path.insert(0, '/home/claude/pix/char_code')
from PIL import Image, ImageDraw, ImageFont
import rig

F = '/home/claude/pix/fontdl/package/dist/'
fB = lambda s: ImageFont.truetype(F + 'Galmuri11-Bold.ttf', s)
fR = lambda s: ImageFont.truetype(F + 'Galmuri11.ttf', s)
W, H = 540, 675
INK = (34, 24, 26); PAPER = (246, 240, 228); CREAM = (240, 228, 200); GOLD = (214, 160, 60); TEAL = (90, 190, 180)
BG1 = (52, 46, 60); BG2 = (40, 52, 66); PINK = (226, 140, 140); PINK_D = (176, 86, 92); MUC = (250, 214, 206)

def sh(d, xy, s, f, fill, anchor='la'):
    d.text((xy[0] + 1, xy[1] + 1), s, font=f, fill=(0, 0, 0), anchor=anchor); d.text(xy, s, font=f, fill=fill, anchor=anchor)

def bubble(d, box, lines, tail, f=None):
    f = f or fB(11)
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=8, fill=PAPER, outline=INK, width=2)
    tx, ty = tail
    d.polygon([(tx - 7, y1 - 1), (tx + 7, y1 - 1), (tx + 2, ty)], fill=PAPER, outline=INK)
    d.line([(tx - 6, y1 - 1), (tx + 6, y1 - 1)], fill=PAPER, width=2)
    lh = 16; y = (y0 + y1) // 2 - lh * len(lines) // 2 + 2
    for i, ln in enumerate(lines):
        d.text(((x0 + x1) // 2, y + i * lh), ln, font=f, fill=GOLD if ln.startswith('*') is False and i == len(lines) - 1 and len(lines) > 2 else INK, anchor='ma')

def panel_bg(im, box, col):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=col)
    for y in range(y0, y1, 6):                       # subtle pixel dither stripes
        for x in range(x0 + (y // 6) % 2 * 3, x1, 12): d.point((x, y), fill=tuple(c + 8 for c in col))
    return d

def folds(d, cx, cy, open_, vib=0, s=1.0):
    """top view of the glottis: front at top, folds meet at the front and open toward the back."""
    L = int(78 * s)
    d.ellipse((cx - 70, cy - 18, cx + 70, cy + L + 22), fill=PINK_D, outline=INK, width=2)
    d.ellipse((cx - 58, cy - 8, cx + 58, cy + L + 12), fill=(150, 66, 74))
    back = int(6 + open_ * 26)                     # half-width of the opening at the back
    for side in (-1, 1):
        inner = [(cx + side * 1, cy), (cx + side * back, cy + L)]
        outer = [(cx + side * 44, cy + L + 2), (cx + side * 40, cy + 10)]
        d.polygon(inner + outer, fill=MUC, outline=INK)
        d.line([(cx + side * 4, cy + 8), (cx + side * (back + 4), cy + L - 6)], fill=(255, 240, 236), width=2)   # fold edge highlight
    if open_ > 0.05:
        d.polygon([(cx, cy + 3), (cx - back + 2, cy + L), (cx + back - 2, cy + L)], fill=(36, 14, 20))
    else:
        d.line([(cx, cy + 3), (cx, cy + L)], fill=(36, 14, 20), width=2)              # closed: a thin slit
    for side in (-1, 1):
        d.ellipse((cx + side * (back + 10) - 10, cy + L - 4, cx + side * (back + 10) + 10, cy + L + 14), fill=PINK, outline=INK)

def paste_clip(im, sprite, xy, box):
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(sprite, xy, sprite)
    layer = layer.crop(box); im.paste(layer, box[:2], layer)

def face_crop(eye=0, mouth=0):
    im = rig.frame(eye, mouth, 0)
    return im.crop((45, 15, 135, 115))

def make(path):
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im); d.fontmode = '1'
    # title strip
    sh(d, (W // 2, 12), '보컬 RPG · 도트툰', fB(11), GOLD, 'ma')
    sh(d, (W // 2, 28), '노래할 때 성대는 어떻게 움직일까?', fB(22), CREAM, 'ma')
    P = [(10, 64, 266, 360), (274, 64, 530, 360), (10, 366, 266, 656), (274, 366, 530, 656)]
    # 1: question
    d = panel_bg(im, P[0], BG1)
    ch = rig.frame(0, 1, 0); paste_clip(im, ch, (P[0][0] + 40, P[0][3] - ch.height + 8), P[0])
    d = ImageDraw.Draw(im); d.fontmode = '1'
    bubble(d, (P[0][0] + 14, P[0][1] + 14, P[0][2] - 14, P[0][1] + 70), ['노래할 때 목 안에서', '무슨 일이 일어날까요?'], (P[0][0] + 150, P[0][1] + 92))
    # 2: breathing - open
    d = panel_bg(im, P[1], BG2)
    folds(d, (P[1][0] + P[1][2]) // 2, P[1][1] + 70, 1.0)
    sh(d, ((P[1][0] + P[1][2]) // 2, P[1][1] + 14), '① 숨 쉴 때', fB(22), TEAL, 'ma')
    sh(d, ((P[1][0] + P[1][2]) // 2, P[1][1] + 178), '성대가 활짝 열려요', fB(11), CREAM, 'ma')
    sh(d, ((P[1][0] + P[1][2]) // 2, P[1][1] + 196), '공기가 편하게 지나가요', fR(11), CREAM, 'ma')
    fc = face_crop(); paste_clip(im, fc, (P[1][2] - fc.width + 6, P[1][3] - fc.height + 18), P[1])
    d = ImageDraw.Draw(im); d.fontmode = '1'
    for i in range(3):                                   # airflow arrows
        x = P[1][0] + 30 + i * 8
        d.line([(x, P[1][3] - 30), (x, P[1][3] - 70)], fill=CREAM, width=2); d.polygon([(x - 4, P[1][3] - 66), (x + 4, P[1][3] - 66), (x, P[1][3] - 74)], fill=CREAM)
    # 3: phonation - closed + vibrating
    d = panel_bg(im, P[2], BG2)
    cx = (P[2][0] + P[2][2]) // 2
    folds(d, cx, P[2][1] + 70, 0.0, vib=1)
    for k in range(3):                                   # vibration marks
        for side in (-1, 1):
            x = cx + side * (84 + k * 9)
            d.arc((x - 6, P[2][1] + 90 + k * 6, x + 6, P[2][1] + 130 - k * 6), 270 if side > 0 else 90, 90 if side > 0 else 270, fill=GOLD, width=2)
    sh(d, (cx, P[2][1] + 14), '② 소리 낼 때', fB(22), GOLD, 'ma')
    sh(d, (cx, P[2][1] + 186), '성대가 닫히고', fB(11), CREAM, 'ma')
    sh(d, (cx, P[2][1] + 204), '그 사이로 숨이 지나가며 떨려요', fR(11), CREAM, 'ma')
    sh(d, (cx, P[2][1] + 226), '이 떨림이 소리가 돼요', fB(11), GOLD, 'ma')
    # 4: takeaway
    d = panel_bg(im, P[3], BG1)
    ch = rig.frame(0, 2, 2); paste_clip(im, ch, (P[3][0] + 40, P[3][3] - ch.height + 8), P[3])
    d = ImageDraw.Draw(im); d.fontmode = '1'
    bubble(d, (P[3][0] + 10, P[3][1] + 12, P[3][2] - 10, P[3][1] + 88), ['얼마나 잘 닫느냐,', '얼마나 편하게 떨리느냐', '이게 발성의 시작이에요!'], (P[3][0] + 150, P[3][1] + 110))
    for b in P: ImageDraw.Draw(im).rectangle(b, outline=CREAM, width=2)
    sh(ImageDraw.Draw(im), (W - 12, H - 12), '@yegam2020', fR(11), GOLD, 'ra')
    im.resize((W * 2, H * 2), Image.NEAREST).crop((0, 0, 1080, 1350)).save(path)

if __name__ == '__main__':
    import os; os.makedirs('/home/claude/pix/toon/out', exist_ok=True)
    make('/home/claude/pix/toon/out/도트툰_성대_4컷.png')
