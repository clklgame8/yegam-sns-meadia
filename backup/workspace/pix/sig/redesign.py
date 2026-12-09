import math
"""새 디자인(한 화면 = 메시지 하나, BGM 없음): mat=발성은 노래의 재료, app=아포지오. 사용: python3 redesign.py mat|app [prev]"""
import sys, math, os
sys.path.insert(0, '/home/claude/pix/sig'); sys.path.insert(0, '/home/claude/pix/alt')
from passaggio_v2 import BG0, headline, footer, burst, TXT, CHEST, HEAD, RED_, GREEN, concept_card
from kit import *

SUB = (200, 210, 224)
ING = Image.open('/home/claude/pix/toon/assets/ingredients.png').convert('RGBA')
def _shadowed(path):
    im = Image.open(path).convert('RGBA'); w, h = im.size
    out = Image.new('RGBA', (w + 40, h + 50), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((40, h - 4, w, h + 22), fill=(0, 0, 0, 80))
    out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(8))); out.alpha_composite(im, (20, 10))
    return out
FL = '/home/claude/assets/gemini/'   # 제미나이 손그림 일러스트 (2026-12-05)
_F = {k: k + '.png' for k in ['meat', 'carrot', 'egg', 'onion', 'tomato', 'salt']}; _F['stew'] = 'stew_cut.png'
RAW = {k: _shadowed(FL + v) for k, v in _F.items()}

def sprite(im, img, cx, cy, w, t=1.0):
    if t <= 0: return
    s = ease_back(min(1, t / 0.4)); ww = max(1, int(w * s)); hh = max(1, int(img.height * ww / img.width))
    r = img.resize((ww, hh), Image.LANCZOS)
    im.paste(r, (int(cx - ww / 2), int(cy - hh / 2)), r)

def chip(d, cx, cy, text, col, t, size=62, pad=34):
    if t <= 0: return
    s = max(0.2, ease_back(min(1, t / 0.3))); f = DH(max(8, int(size * s)))
    tw = f.getlength(text); h = size * s * 1.5
    d.rounded_rectangle((cx - tw / 2 - pad, cy - h / 2, cx + tw / 2 + pad, cy + h / 2), radius=18, fill=col)
    d.text((cx, cy - size * s * 0.52), text, font=f, fill=(20, 22, 28), anchor='ma')

def remember(line, sub=None):
    def f(lt, fi, T):
        im = BG0.copy(); d = ImageDraw.Draw(im)
        e = 1.0   # 빈 말풍선이 보이지 않게 처음부터 완성된 상태로
        if e > 0.05:
            bw, bh = int(900 * e), int(420 * e); x0, y0 = (W - bw) // 2, 360
            d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=36, fill=(255, 255, 255))
            d.polygon([(W // 2 - 40, y0 + bh - 2), (W // 2 + 40, y0 + bh - 2), (W // 2, y0 + bh + 80)], fill=(255, 255, 255))
            if True:
                d.text((W // 2, y0 + 70), '이것만 꼭 기억해 두세요!', font=DH(70), fill=(20, 22, 26), anchor='ma')
                ls = line.split('\n'); fs = 76 if len(ls) == 1 else 66
                for j, l in enumerate(ls): d.text((W // 2, y0 + (220 if len(ls) == 1 else 172 + j * 84)), l, font=DH(fs), fill=(214, 120, 20), anchor='ma')
                if sub: d.text((W // 2, y0 + 345), sub, font=DH(44), fill=(90, 96, 108), anchor='ma')
        ch, bob = character(fi, T, True, 3)
        im.paste(ch, ((W - ch.width) // 2, H - ch.height + 40 + bob), ch)
        return im
    return f

def char_at(im, fi, T, x, bottom, scale=2, talking=False, t=1.0):
    ch, bob = character(fi, T, talking, scale)
    off = int((1 - ease_back(min(1, t / 0.5))) * 300)
    im.paste(ch, (int(x), int(bottom - ch.height + bob + off)), ch)
    return ch

def save_bubble(d, lt):
    if lt > 0.6:
        d.rounded_rectangle((120, 760, W - 120, 940), radius=26, fill=(255, 255, 255))
        d.text((W // 2, 786), '저장해 두고', font=DH(60), fill=(20, 22, 26), anchor='ma')
        d.text((W // 2, 860), '연습할 때 꺼내 보세요', font=DH(60), fill=(200, 120, 20), anchor='ma')
        d.polygon([(W // 2 - 30, 938), (W // 2 + 30, 938), (W // 2, 990)], fill=(255, 255, 255))

# ======================= 발성은 노래의 재료 =======================
def m1(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '발성 연습 늘린다고', '노래가 늘진 않아요')
    for k, (a, mark, col, t0) in enumerate((('발성', '완료', GREEN, 0.0), ('노래', '?', RED_, 0.6))):
        y = 720 + k * 220
        if lt > t0:
            d.rounded_rectangle((140, y, W - 140, y + 170), radius=24, fill=(44, 56, 76))
            d.text((200, y + 40), a, font=DH(90), fill=TXT)
            chip(d, W - 300, y + 85, mark, col, lt - t0 - 0.2, 70)
    char_at(im, fi, T, (W - 555) // 2, H + 80, 3, lt > 2.0); d = ImageDraw.Draw(im)
    return im

def m2(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '발성은', '노래의 재료예요')
    for k, (key, a, x) in enumerate((('meat', '호흡', 210), ('carrot', '성구', W // 2), ('egg', '공명', W - 210))):
        t = lt - 0.2 - k * 0.45
        if t > 0:
            d.rounded_rectangle((x - 155, 700, x + 155, 1110), radius=30, fill=(52, 66, 88), outline=(78, 96, 124), width=4); d = ImageDraw.Draw(im)
            sprite(im, RAW[key], x, 870, 250, t); d = ImageDraw.Draw(im)
            chip(d, x, 1040, a, (255, 214, 120), t - 0.25)
    if lt > 2.2: d.text((W // 2, 1220), '좋은 소리를 만드는 재료', font=DH(62), fill=SUB, anchor='ma')
    footer(d); return im

def m3(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '재료만 있으면', '아직 요리가 아니에요', c2=TXT)
    for key, x, y in (('meat', 190, 900), ('carrot', 420, 880), ('egg', 300, 1060)): sprite(im, RAW[key], x, y, 200)
    d = ImageDraw.Draw(im)
    if lt > 0.8:
        d.line((540, 960, 650, 960), fill=SUB, width=12); d.polygon([(650, 930), (700, 960), (650, 990)], fill=SUB)
    if lt > 1.2:
        d.ellipse((730, 820, 1010, 1100), fill=(236, 238, 242), outline=(170, 176, 186), width=8)
        d.ellipse((790, 880, 950, 1040), outline=(200, 204, 212), width=4)
        d.text((870, 900), '?', font=DH(120), fill=RED_, anchor='ma')
    if lt > 2.0: d.text((W // 2, 1300), '요리를 해야 음식이 돼요', font=DH(64), fill=SUB, anchor='ma')
    footer(d); return im

PERF = (('어택', '어디서 커지는지', CHEST), ('강약', '크고 작게', HEAD), ('박자', '언제 들어가고 나오는지', (240, 150, 150)),
        ('발음', '가사가 어떻게 들리는지', CHEST), ('숨', '어디서 쉬는지', HEAD))
def m4(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '노래는', '재료로 하는 연주')
    for k, (a, b, col) in enumerate(PERF):
        t = lt - 0.5 - k * 0.55; y = 640 + k * 170
        if t > 0:
            chip(d, 220, y + 60, a, col, t, 64)
            if t > 0.25: d.text((360, y + 30), b, font=DH(58), fill=TXT)
    footer(d); return im

def m5(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '같은 재료로도', '곡마다 다르게')
    for k, (a, b1, b2, col) in enumerate((('단호한 곡', '앞에서 또렷하게', '박을 딱딱', CHEST), ('잔잔한 곡', '작게 시작해서', '천천히 키우기', HEAD))):
        t = lt - 0.5 - k * 0.9
        if t <= 0: continue
        y = 640 + k * 420
        d.rounded_rectangle((90, y, W - 90, y + 360), radius=28, fill=(44, 56, 76), outline=col, width=6)
        d.text((140, y + 40), a, font=DH(76), fill=col)
        d.text((140, y + 160), b1, font=DH(62), fill=TXT); d.text((140, y + 250), b2, font=DH(62), fill=TXT)
    footer(d); return im

def m6(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '발성은', '시작일 뿐이에요', c2=GREEN, y=300)
    save_bubble(d, lt)
    char_at(im, fi, T, (W - 555) // 2, H + 60, 3, lt < 2.0)
    return im

# ======================= 아포지오 =======================
CX, CB = 40, 1500     # 캐릭터 위치 (scale 2)
def gauge(d, val, col, label='호흡 압력', y=1560):
    d.text((90, y - 60), label, font=DH(48), fill=SUB)
    d.rounded_rectangle((90, y, W - 90, y + 70), radius=16, fill=(44, 56, 76))
    if val > 0.01: d.rounded_rectangle((90, y, 90 + (W - 180) * min(1, val), y + 70), radius=16, fill=col)

def voice_wave(d, lt, steady, col, y0=1080):
    """캐릭터 입 쪽에서 오른쪽으로 나가는 소리 줄"""
    pts = []
    for i in range(0, 600, 6):
        x = 430 + i; u = i / 600
        if steady: a = 46
        else: a = 70 * max(0.05, 1 - u * 1.25) * (0.55 + 0.45 * math.sin(i * 0.05 + lt * 9) * math.sin(i * 0.013))
        pts.append((x, y0 + a * math.sin(i * 0.11 - lt * 12)))
    d.line(pts, fill=col, width=7, joint='curve')

def a1(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '숨이 부족해서', '흔들리는 게 아니에요')
    gauge(d, ease(lt / 1.3), HEAD, '숨의 양', y=820)
    if lt > 1.4: chip(d, W - 220, 790, 'MAX', HEAD, lt - 1.4, 54)
    char_at(im, fi, T, (W - 555) // 2, H + 60, 3, False)
    return im

def a2(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '숨을 많이 마시는 것보다', '버티는 게 중요해요', y=420)
    char_at(im, fi, T, (W - 555) // 2, H + 60, 3, True)
    return im

def a3(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '그걸 이렇게 불러요', '아포지오', size=110, y=300)
    if lt > 0.8: chip(d, W // 2, 720, "'기대다, 지지하다'", (255, 214, 120), lt - 0.8, 68)
    char_at(im, fi, T, (W - 555) // 2, H + 60, 3, True)
    return im

def a4(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '들숨 때 넓어진 자세를', '노래하는 동안 그대로', size=88)
    ch = char_at(im, fi, T, (W - 555) // 2, 1560, 3, False)
    # 넓어진 몸통 표시 (들숨에 커지고 그대로 유지)
    e = ease(lt / 1.0); cx, cy = W // 2, 1560 - 210
    rx, ry = 220 + 70 * e, 150 + 40 * e
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=HEAD + (255,), width=8)
    im.paste(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')); d = ImageDraw.Draw(im)
    if lt > 1.4: chip(d, W // 2, 1680, '유지', HEAD, lt - 1.4, 64)
    return im

def cmp_scene(bad):
    def f(lt, fi, T):
        im = BG0.copy(); d = ImageDraw.Draw(im)
        if bad: headline(d, '숨을 세게 밀면', '소리가 흔들려요', c2=RED_)
        else: headline(d, '기대서 버티면', '소리가 안정돼요', c2=GREEN)
        char_at(im, fi, T, CX, CB, 2, True); d = ImageDraw.Draw(im)
        t = lt - 0.4
        if t > 0:
            if bad: val = 0.95 * math.exp(-((t - 0.5) / 0.35) ** 2) + 0.25 * max(0, 1 - t / 3.5)
            else: val = 0.6 * min(1, t / 0.4)
            voice_wave(d, lt, not bad, RED_ if bad else GREEN)
            gauge(d, val, RED_ if bad else GREEN)
        return im
    return f

def a7(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '세게 미는 게 아니라', '기대서 버티기', c2=GREEN, y=300)
    save_bubble(d, lt)
    char_at(im, fi, T, (W - 555) // 2, H + 60, 3, lt < 2.0)
    return im


# ---- 01 수정: 발성은 여러 재료 중 하나, 그 재료들로 만드는 게 노래 ----
INGS = (('meat', '발성'), ('carrot', '발음'), ('onion', '어택'), ('tomato', '볼륨'), ('egg', '박자'), ('salt', '숨'))
def _grid(k):
    c, r = k % 3, k // 3
    return 200 + c * 340, 760 + r * 380
def n2(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '노래에 들어가는', '재료는 이렇게 많아요')
    for k, (key, a) in enumerate(INGS):
        x, y = _grid(k); t = lt - 0.25 - k * 0.15
        if t <= 0: continue
        hi = k == 0
        d.rounded_rectangle((x - 150, y - 170, x + 150, y + 170), radius=28, fill=(52, 66, 88), outline=(255, 210, 110) if hi else (78, 96, 124), width=8 if hi else 4)
        sprite(im, RAW[key], x, y - 30, 200, t); d = ImageDraw.Draw(im)
        chip(d, x, y + 110, a, (255, 214, 120) if hi else (210, 222, 236), t - 0.2, 58)
    if lt > 1.5: d.text((W // 2, 1560), '그리고 더 많은 재료들', font=DH(54), fill=SUB, anchor='ma')
    footer(d); return im

def n3(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '이 재료들로', '만들어내는 게 노래예요')
    m = ease((lt - 0.4) / 1.4)          # 재료가 가운데 접시로 모임
    cx, cy = W // 2, 1120
    for k, (key, a) in enumerate(INGS):
        x0, y0 = _grid(k); x = x0 + (cx - x0) * m; y = y0 - 30 + (cy - y0 + 30) * m
        if m < 0.98: sprite(im, RAW[key], x, y, int(200 * (1 - 0.6 * m)))
    if m >= 0.98:
        sprite(im, RAW['stew'], cx, cy, 520, lt - 1.8); d = ImageDraw.Draw(im)
        chip(d, cx, cy + 320, '노래', GREEN, lt - 2.3, 80)
    d = ImageDraw.Draw(im); footer(d); return im

def n4(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '발성 하나만으로는', '요리가 안 돼요', c2=RED_)
    sprite(im, RAW['meat'], 330, 1000, 260); d = ImageDraw.Draw(im)
    chip(d, 330, 1180, '발성', (255, 214, 120), 1.0, 58)
    if lt > 0.8:
        d.line((520, 1000, 640, 1000), fill=SUB, width=12); d.polygon([(640, 970), (690, 1000), (640, 1030)], fill=SUB)
    if lt > 1.2:
        d.ellipse((720, 860, 1000, 1140), fill=(236, 238, 242), outline=(170, 176, 186), width=8)
        d.text((860, 930), '?', font=DH(120), fill=RED_, anchor='ma')
    footer(d); return im

def mis(lt, fi, T):   # 오해 바로잡기: 발성 = 노래 (X) → 재료 중 하나
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '많은 분들이', '이렇게 오해해요', c2=TXT)
    if lt > 0.3:
        d.text((W // 2, 760), '발성 = 노래', font=DH(170), fill=(255, 214, 120), anchor='ma')
    if lt > 1.3:   # 빨간 X 스탬프
        s = ease_back(min(1, (lt - 1.3) / 0.25)); r = int(150 * s)
        cx, cy = W // 2, 850
        d.line((cx - r, cy - r, cx + r, cy + r), fill=RED_, width=34); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED_, width=34)
    if lt > 2.0:
        d.rounded_rectangle((90, 1120, W - 90, 1420), radius=30, fill=(44, 56, 76))
        d.text((W // 2, 1160), '발성은 노래의 전부가 아니라', font=DH(68), fill=TXT, anchor='ma')
        d.text((W // 2, 1265), '재료 중 하나일 뿐', font=DH(92), fill=GREEN, anchor='ma')
    char_at(im, fi, T, W - 470, H + 80, 2, lt > 2.0)
    return im

import cta as _CTA
_cta = _CTA.cta_scene(BG0)
EPS = {'mat': ([(3.6, m1), (4.0, mis), (3.2, n2), (3.8, n3), (4.6, concept_card('01', '발성', '', ['발성은 소리를 내는 모든 행위,', '그래서 노래의 원재료 중 하나일 뿐'], ['발성, 발음, 어택, 볼륨 등', '다양한 재료로', '만들어내는 것이 노래'])), (2.8, remember('발성은 노래의 전부가 아니라\n재료 중 하나일 뿐!', '오늘 노래할 땐 이 개념을 가지고 불러 보세요')), (3.4, _cta)], '보컬개념정리_01_발성과노래'),
       'app': ([(2.8, a1), (2.8, a2), (3.6, a3), (4.0, a4), (4.6, cmp_scene(True)), (4.6, cmp_scene(False)), (4.0, concept_card('03', '아포지오', 'appoggio', ["'기대다, 지지하다'", '들숨 때 넓어진 몸의 자세를', '노래하는 동안 유지하는 것'], ['세게 미는 게 아니라', '기대서 버티기'])), (2.6, remember('세게 밀지 말고, 기대서 버티기!')), (3.4, _cta)], '보컬개념정리_03_아포지오')}


# ======================= 04 고음 vs 노래 (비교 후킹) =======================
def h1(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '고음 잘하는 사람 vs', '노래 잘하는 사람')
    for k, (a, mark, col, t0) in enumerate((('고음', '완료', GREEN, 0.0), ('노래', '?', RED_, 0.6))):
        y = 720 + k * 220
        if lt > t0:
            d.rounded_rectangle((140, y, W - 140, y + 170), radius=24, fill=(44, 56, 76))
            d.text((200, y + 40), a, font=DH(90), fill=TXT)
            chip(d, W - 300, y + 85, mark, col, lt - t0 - 0.2, 70)
    char_at(im, fi, T, (W - 555) // 2, H + 80, 3, lt > 2.0)
    return im

def h2(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '고음은', '발성이에요')
    sprite(im, RAW['meat'], W // 2, 900, 360, lt); d = ImageDraw.Draw(im)
    chip(d, W // 2, 1150, '고음 = 발성', (255, 214, 120), lt - 0.3, 70)
    if lt > 1.0: d.text((W // 2, 1300), '노래의 재료 중 하나일 뿐이에요', font=DH(62), fill=SUB, anchor='ma')
    footer(d); return im

PLAY = (('발음', '가사를 선명하게', CHEST), ('어택', '어디서 커지는지', HEAD), ('볼륨', '필요한 만큼만', (240, 150, 150)),
        ('박자', '멜로디 위에 정확히', CHEST), ('숨 자리', '원곡 그대로', HEAD))
def h3(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '노래 잘하는 사람은', '이걸 연주해요')
    for k, (a, b, col) in enumerate(PLAY):
        t = lt - 0.3 - k * 0.35; y = 640 + k * 170
        if t > 0:
            chip(d, 230, y + 60, a, col, t, 62)
            if t > 0.2: d.text((400, y + 30), b, font=DH(58), fill=TXT)
    footer(d); return im

def h4(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '볼륨은', '최대의 70%만', c2=GREEN)
    for k, (lab, v, col, t0) in enumerate((('연습할 때 키운 최대 볼륨', 1.0, RED_, 0.2), ('실제 노래에서', 0.7, GREEN, 0.9))):
        t = lt - t0
        if t <= 0: continue
        y = 760 + k * 300
        d.text((90, y), lab, font=DH(54), fill=SUB)
        d.rounded_rectangle((90, y + 80, W - 90, y + 170), radius=18, fill=(44, 56, 76))
        d.rounded_rectangle((90, y + 80, 90 + (W - 180) * v * ease(min(1, t / 0.6)), y + 170), radius=18, fill=col)
        if t > 0.6: d.text((W - 110, y + 125), f'{int(v * 100)}%', font=DH(60), fill=(20, 22, 28), anchor='rm')
    if lt > 1.8: d.text((W // 2, 1440), '너무 크면 노래를 방해해요', font=DH(62), fill=TXT, anchor='ma')
    footer(d); return im

def h5(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '가사는 선명하게', '박자 위에 얹기')
    sy = ['가', '사', '를', '또', '렷', '이']
    for k, c in enumerate(sy):
        x = 150 + k * 156
        d.line((x, 1080, x, 1140), fill=SUB, width=6)           # 박자 눈금
        t = lt - 0.3 - k * 0.25
        if t > 0:
            yy = 960 - 40 * max(0, 1 - t / 0.25)
            d.rounded_rectangle((x - 62, yy - 62, x + 62, yy + 62), radius=18, fill=(255, 214, 120))
            d.text((x, yy), c, font=DH(78), fill=(20, 22, 28), anchor='mm')
    d.line((90, 1110, W - 90, 1110), fill=SUB, width=4)
    if lt > 2.0: d.text((W // 2, 1260), '발음이 들려야 노래가 들려요', font=DH(62), fill=TXT, anchor='ma')
    footer(d); return im

EPS['hi'] = ([(3.4, h1), (3.2, h2), (3.8, h3), (3.6, h4), (3.6, h5),
              (4.6, concept_card('04', '고음과 노래', '', ['고음은 높은 음을 내는 발성,', '그래서 노래의 재료 중 하나'],
                                 ['고음 위에 발음, 어택, 볼륨, 박자를', '연주하는 것이 노래'])),
              (2.8, remember('고음은 재료, 노래는 연주!', '오늘 노래할 땐 이 개념을 가지고 불러 보세요')), (3.4, _cta)],
             '보컬개념정리_04_고음과노래')


# ======================= 05 소리 vs 음악 (패턴 깨기 후킹) =======================
def _jag(d, x0, x1, cy, amp, col, lt, w=10, seed=3):
    import random; r = random.Random(seed); pts = []
    n = 40; k = int(n * min(1, max(0, lt) / 0.6))
    for i in range(k + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, cy + (amp if i % 2 else -amp) * (0.5 + r.random() * 0.5)))
    if len(pts) > 1: d.line(pts, fill=col, width=w, joint='curve')

def _staff(d, x0, x1, y0, gap=34, col=(90, 104, 128)):
    for i in range(5): d.line((x0, y0 + i * gap, x1, y0 + i * gap), fill=col, width=4)

def _note(d, x, y, col, r=26):
    d.ellipse((x - r, y - r * 0.75, x + r, y + r * 0.75), fill=col)
    d.line((x + r - 3, y, x + r - 3, y - 120), fill=col, width=7)

def e1(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '언제까지', '소리만 빽빽 지를 거예요?', c2=RED_)
    _jag(d, 120, W - 120, 800, 150 + 20 * math.sin(lt * 9), RED_, lt)
    if lt > 0.5: chip(d, W // 2, 1040, '소리만 크게', RED_, lt - 0.5, 70)
    char_at(im, fi, T, (W - 555) // 2, H + 80, 3, False)
    return im

def e2(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '노래는 몸을 쓰는 일,', '운동과 비슷해요')
    for k, (a, t0) in enumerate((('운동', 0.2), ('노래', 0.8))):
        y = 700 + k * 230; t = lt - t0
        if t <= 0: continue
        d.rounded_rectangle((120, y, W - 120, y + 170), radius=24, fill=(44, 56, 76))
        d.text((180, y + 85), a, font=DH(84), fill=TXT, anchor='lm')
        if t > 0.25: d.text((W - 170, y + 85), '몸을 쓰는 일', font=DH(62), fill=(255, 214, 120), anchor='rm')
    if lt > 1.8: d.text((W // 2, 1250), '그래서 꾸준히 연습해야 늘어요', font=DH(60), fill=SUB, anchor='ma')
    footer(d); return im

def e3(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '하지만 노래는', '음악에 속해 있어요', c2=GREEN)
    _staff(d, 110, W - 110, 760)
    ys = [862, 828, 794, 760, 794, 828, 862]
    for i, y in enumerate(ys):
        t = lt - 0.3 - i * 0.18
        if t > 0: _note(d, 190 + i * 118, y, GREEN if t > 0.1 else TXT)
    if lt > 1.8: d.text((W // 2, 1080), '음악에는 지켜야 할 약속이 있어요', font=DH(60), fill=TXT, anchor='ma')
    footer(d); return im

def e4(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '음악의 약속,', '음과 리듬')
    _staff(d, 110, W - 110, 700)
    ys = [802, 768, 734, 768]
    for i, y in enumerate(ys):
        x = 230 + i * 210
        d.line((x, 900, x, 950), fill=SUB, width=6)
        t = lt - 0.3 - i * 0.3
        if t > 0: _note(d, x, y, (255, 214, 120))
    d.line((110, 925, W - 110, 925), fill=SUB, width=4)
    if lt > 1.6:
        chip(d, W // 2, 1060, '음 = 정확한 높이', CHEST, lt - 1.6, 60)
        chip(d, W // 2, 1180, '리듬 = 정확한 자리', HEAD, lt - 1.8, 60)
    footer(d); return im

def e5(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '노래는 유일하게 하나 더,', '가사를 정확하게', c2=(255, 214, 120))
    for k, (a, col, t0) in enumerate((('음', CHEST, 0.2), ('리듬', HEAD, 0.5), ('+ 가사', (255, 214, 120), 1.0))):
        chip(d, 240 + k * 300, 780, a, col, lt - t0, 76 if k < 2 else 84)
    sy = ['가', '사', '를', '정', '확', '히']
    for k, c in enumerate(sy):
        x = 150 + k * 156; t = lt - 1.4 - k * 0.15
        d.line((x, 1080, x, 1130), fill=SUB, width=6)
        if t > 0:
            d.rounded_rectangle((x - 60, 940, x + 60, 1060), radius=18, fill=(255, 214, 120))
            d.text((x, 1000), c, font=DH(76), fill=(20, 22, 28), anchor='mm')
    d.line((90, 1105, W - 90, 1105), fill=SUB, width=4)
    footer(d); return im

def e6(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '소리 크기보다', '정확함이 먼저예요', c2=GREEN)
    d.text((120, 640), '소리만 지른 노래', font=DH(56), fill=SUB)
    _jag(d, 120, W - 120, 800, 90, RED_, lt, 8)
    for k, a in enumerate(('음 흔들림', '박자 밀림', '가사 뭉개짐')):
        if lt > 0.5 + k * 0.2: chip(d, 250 + k * 290, 950, a, RED_, lt - 0.5 - k * 0.2, 50)
    if lt > 1.5:
        d.text((120, 1060), '정확하게 지킨 노래', font=DH(56), fill=SUB)
        pts = [(120 + i * 21, 1200 + 40 * math.sin(i / 3.0)) for i in range(41)]
        d.line(pts[:int(41 * min(1, (lt - 1.5) / 0.5))] or pts[:2], fill=GREEN, width=8)
    for k, a in enumerate(('음 정확', '박자 정확', '가사 선명')):
        if lt > 2.1 + k * 0.2: chip(d, 250 + k * 290, 1340, a, GREEN, lt - 2.1 - k * 0.2, 50)
    footer(d); return im

EPS['music'] = ([(3.4, e1), (3.4, e2), (3.4, e3), (3.6, e4), (3.8, e5), (4.2, e6),
                 (4.6, concept_card('05', '노래와 음악', '', ['노래는 몸을 쓰는 일이라', '운동과 비슷하지만,', '결국 음악에 속해 있어요'],
                                    ['음, 리듬, 그리고 가사를', '정확하게 지키는 것이', '가장 중요한 가치'])),
                 (2.8, remember('소리 지르기보다\n정확하게 지키기!', '오늘 노래할 땐 이 개념을 가지고 불러 보세요')), (3.4, _cta)],
                '보컬개념정리_05_소리와음악')

if __name__ == '__main__':
    key = sys.argv[1]; SC, name = EPS[key]
    st = np.cumsum([0] + [s[0] for s in SC]); total = float(st[-1])
    if len(sys.argv) > 2:
        picks = [(i, d * 0.8) for i, (d, _) in enumerate(SC)]
        sh = Image.new('RGB', (270 * len(picks), 480))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((270, 480)), (j * 270, 0))
        sh.save(f'/tmp/rd_{key}.png'); sys.exit()
    out = np.zeros(int((total + 1) * SR))
    def put(t, a, g): i = int(t * SR); out[i:i + len(a)] += a[:len(out) - i] * g
    for s in st[1:-1]: put(s, sfx_swipe(), 0.12)
    if key == 'mat':
        put(st[0] + 0.15, sfx_pop(), 0.22); put(st[0] + 0.75, sfx_pop(), 0.22)
        put(st[1] + 1.3, sfx_stamp(), 0.2)                                   # 오해 X 스탬프
        for k in range(6): put(st[2] + 0.25 + k * 0.15, sfx_pop(), 0.15)      # 재료 카드 6장
        put(st[3] + 1.8, sfx_pop(), 0.22)                                    # 요리 완성
        put(st[5] + 0.0, sfx_pop(), 0.2)                                     # 기억해 두세요
        put(st[6] + 0.4, sfx_pop(), 0.18)                                    # 카톡 검색창
    else:
        put(st[2] + 0.8, sfx_pop(), 0.22); put(st[3] + 1.4, sfx_pop(), 0.22); put(st[-3], sfx_pop(), 0.2); put(st[-2] + 0.4, sfx_pop(), 0.18)
    out = out * 0.5   # 효과음 전체 볼륨 낮춤 (정규화로 다시 키우지 않음)
    os.makedirs('/home/claude/out/새디자인', exist_ok=True)
    print(encode(f'/home/claude/out/새디자인/{name}.mp4', SC, total, out), total)
