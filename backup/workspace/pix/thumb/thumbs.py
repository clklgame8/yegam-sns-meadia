"""보컬 개념 정리 01~03 썸네일 (1080x1920, 그리드 3:4 안전영역 y240~1680)"""
import sys
sys.path.insert(0, '/home/claude/pix/sig'); sys.path.insert(0, '/home/claude/pix/alt')
from kit import *
from passaggio_v2 import BG0
from PIL import Image, ImageDraw, ImageFilter
import redesign as R
W, H = 1080, 1920
YEL, WHITE, GRAY, RED = (255, 214, 120), (245, 246, 248), (186, 194, 206), (236, 84, 76)
OUT = '/home/claude/out/썸네일'
import os; os.makedirs(OUT, exist_ok=True)

def band(im, l1, l2, key, sub):
    # 레퍼런스처럼 아래쪽 어두운 띠 + 큰 두 줄 + 작은 설명
    g = Image.new('L', (1, 700)); [g.putpixel((0, i), min(255, int(i * 1.2))) for i in range(700)]
    dark = Image.new('RGBA', (W, 700), (12, 14, 18, 255)); dark.putalpha(g.resize((W, 700)))
    im.alpha_composite(dark, (0, 1000))
    d = ImageDraw.Draw(im); f = DH(118); x = 80; y = 1240
    for line in (l1, l2):
        if key and key in line:
            a, b = line.split(key, 1); cx = x
            for seg, col in ((a, WHITE), (key, YEL), (b, WHITE)):
                d.text((cx, y), seg, font=f, fill=col); cx += d.textlength(seg, font=f)
        else: d.text((x, y), line, font=f, fill=WHITE)
        y += 140
    d.text((x, y + 30), sub, font=DH(56), fill=GRAY)

def tag(im, no):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((80, 280, 470, 360), radius=14, fill=(255, 214, 120))
    d.text((275, 320), f'보컬 개념 정리 {no}', font=DH(48), fill=(20, 22, 26), anchor='mm')
    d.text((W - 80, 320), '@yegam2020', font=DH(42), fill=GRAY, anchor='rm')

def t01():
    im = BG0.copy().convert('RGBA'); tag(im, '01')
    d = ImageDraw.Draw(im)
    f = DH(190); txt = ['발성', '=', '노래']
    d.text((540, 560), '발성 = 노래', font=f, fill=YEL, anchor='mm')
    s_ = 70; cx, cy = 540, 565
    d.line((cx - s_, cy - s_, cx + s_, cy + s_), fill=RED, width=22); d.line((cx - s_, cy + s_, cx + s_, cy - s_), fill=RED, width=22)
    d.text((540, 820), '발성은 노래의 재료 중 하나일 뿐', font=DH(62), fill=WHITE, anchor='mm')
    band(im, '발성 연습만 1년째인데', '노래는 그대로라면', '노래는 그대로', '보컬 개념 정리, 발성 편')
    return im

def crop_from(video, t, box, y):
    os.system(f"ffmpeg -v error -y -ss {t} -i '/home/claude/out/새디자인/{video}' -frames:v 1 /tmp/_f.png")
    return Image.open('/tmp/_f.png').convert('RGBA').crop(box)

def t02():
    im = BG0.copy().convert('RGBA'); tag(im, '02')
    v = crop_from('보컬개념정리_02_파사지오.mp4', 14, (0, 540, 1080, 1320), 0)
    v = v.resize((int(1080 * 0.82), int(780 * 0.82)), Image.LANCZOS); im.alpha_composite(v, ((W - v.width) // 2, 410))
    band(im, '고음만 가면', '소리가 확 뒤집힌다면', '뒤집힌다면', '파(F4)~라(A4) 근처, 파사지오 이야기')
    return im

def t03():
    im = BG0.copy().convert('RGBA'); tag(im, '03')
    import math, random; random.seed(3)
    d = ImageDraw.Draw(im); pts = []
    for i in range(0, 560, 4):
        a = 120 * math.exp(-i / 260) * (0.6 + 0.4 * random.random()) + 18
        pts.append((440 + i, 640 + a * math.sin(i / 17)))
    d.line(pts, fill=RED, width=12, joint='curve')
    d.text((720, 860), '소리가 흔들려요', font=DH(58), fill=RED, anchor='mm')
    ch, _ = character(10, 0.3, False, 2); im.alpha_composite(ch, (-20, 1040 - ch.height))
    band(im, '숨을 많이 마셔도', '소리가 흔들린다면', '흔들린다면', '양보다 버티기, 아포지오 이야기')
    return im

for n, fn in (('01_발성과노래', t01), ('02_파사지오', t02), ('03_아포지오', t03)):
    fn().convert('RGB').save(f'{OUT}/썸네일_{n}.png')
print('ok')
