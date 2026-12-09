"""도트툰 캐러셀 #1 (고퀄 버전): 1080x1350 native, big pixel fonts, Gemini pixel-art illustrations."""
import sys, math, os
sys.path.insert(0, '/home/claude/pix/char_code')
from PIL import Image, ImageDraw, ImageFont
import rig

F = '/home/claude/pix/fontdl/package/dist/'
B = lambda s: ImageFont.truetype(F + 'Galmuri11-Bold.ttf', s)
W, H = 1080, 1350
INK = (24, 20, 26); BG = (36, 46, 60); CARD = (26, 32, 44); CREAM = (250, 242, 224); GOLD = (240, 184, 72)
TEAL = (110, 210, 196); PINK = (240, 150, 150); RED = (240, 112, 96); PAPER = (250, 246, 236)
A = '/home/claude/pix/toon/assets/'
SP = {k: Image.open(A + k + '.png') for k in ('syringe', 'folds_open', 'folds_closed', 'folds_long', 'folds_short', 'head')}
OUT = '/home/claude/pix/toon/out/carousel1'; os.makedirs(OUT, exist_ok=True)
T = 9

def sh(d, xy, s, f, fill, anchor='la'):
    d.text((xy[0] + 3, xy[1] + 3), s, font=f, fill=(0, 0, 0), anchor=anchor); d.text(xy, s, font=f, fill=fill, anchor=anchor)

def base(n, title=None):
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im); d.fontmode = '1'
    d.rectangle((20, 20, W - 20, H - 20), fill=BG)
    for y in range(20, H - 20, 12):
        for x in range(20 + (y // 12) % 2 * 6, W - 20, 24): d.point((x, y), fill=(44, 56, 72))
    d.rectangle((20, 20, W - 20, H - 20), outline=CREAM, width=4)
    sh(d, (50, 46), '보컬 RPG · 도트툰', B(33), GOLD)
    sh(d, (W - 50, 46), f'{n}/{T}', B(33), CREAM, 'ra')
    if title: sh(d, (W // 2, 112), title, B(55), CREAM, 'ma')
    return im, d

def put(im, key, box, keep=True):
    sp = SP[key]; x0, y0, x1, y1 = box
    s = min((x1 - x0) / sp.width, (y1 - y0) / sp.height)
    r = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
    im.paste(r, (x0 + (x1 - x0 - r.width) // 2, y0 + (y1 - y0 - r.height) // 2), r)
    d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def char(im, eye=0, mouth=0, hand=0, x=0, scale=3, bottom=H - 20):
    ch = rig.frame(eye, mouth, hand); ch = ch.resize((ch.width * scale, ch.height * scale), Image.NEAREST)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(ch, (x, bottom - ch.height + 12), ch)
    layer = layer.crop((20, 20, W - 20, H - 20)); im.paste(layer, (20, 20), layer)
    d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def face(im, xy, mouth=0, scale=3):
    fc = rig.frame(0, mouth, 0).crop((45, 15, 135, 115)); fc = fc.resize((fc.width * scale, fc.height * scale), Image.NEAREST)
    im.paste(fc, xy, fc); d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def card(d, box, col=CREAM, fill=CARD):
    d.rounded_rectangle(box, radius=18, fill=fill, outline=col, width=4)

def lines(d, x, y, rows, size=44, gap=62, anchor='ma'):
    for i, r in enumerate(rows):
        col = CREAM
        if r.startswith('!'): col, r = GOLD, r[1:]
        elif r.startswith('~'): col, r = TEAL, r[1:]
        elif r.startswith('^'): col, r = PINK, r[1:]
        sh(d, (x, y + i * gap), r, B(size), col, anchor)

def bubble(d, box, rows, tail):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=20, fill=PAPER, outline=INK, width=5)
    tx, ty = tail; d.polygon([(tx - 18, y1 - 3), (tx + 18, y1 - 3), (tx + 4, ty)], fill=PAPER, outline=INK)
    d.line([(tx - 15, y1 - 3), (tx + 15, y1 - 3)], fill=PAPER, width=6)
    y = (y0 + y1) // 2 - 31 * len(rows) + 8
    for i, r in enumerate(rows):
        col = INK
        if r.startswith('!'): col, r = (196, 120, 20), r[1:]
        d.text(((x0 + x1) // 2, y + i * 62), r, font=B(44), fill=col, anchor='ma')

def arrow(d, x0, y0, x1, y1, col=CREAM, w=10):
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 10 * math.cos(a), y1 + 10 * math.sin(a)), (x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5)), (x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5))], fill=col)

def chip(d, x, y, label, col, w=180):
    d.rounded_rectangle((x, y, x + w, y + 70), radius=12, fill=col, outline=INK, width=4)
    d.text((x + w // 2, y + 13), label, font=B(44), fill=INK, anchor='ma')

S = []
# 1 cover
im, d = base(1)
sh(d, (W // 2, 150), '목소리는', B(77), CREAM, 'ma')
sh(d, (W // 2, 250), '어떻게', B(77), GOLD, 'ma')
sh(d, (W // 2, 350), '만들어질까?', B(77), GOLD, 'ma')
for i, (lab, col) in enumerate((('호흡', TEAL), ('성대', PINK), ('성도', GOLD))): chip(d, 210 + i * 230, 480, lab, col)
d = char(im, 0, 1, 1, x=290)
S.append(im)

# 2 overview
im, d = base(2, '목소리 = 3단계')
rows = [('syringe', '호흡', '힘', '숨을 밀어 올려요', TEAL), ('folds_closed', '성대', '원재료', '떨리며 소리를 만들어요', PINK), ('head', '성도', '모양', '울리고 다듬어요', GOLD)]
for i, (sp, a, b, c, col) in enumerate(rows):
    y = 220 + i * 300
    card(d, (60, y, W - 60, y + 250), col)
    d = put(im, sp, (80, y + 20, 320, y + 230))
    sh(d, (350, y + 40), a, B(66), col); sh(d, (560, y + 52), b, B(44), CREAM)
    sh(d, (350, y + 150), c, B(44), CREAM)
    if i < 2: arrow(d, W // 2, y + 254, W // 2, y + 294, col, 10)
sh(d, (W // 2, 1150), '숨 → 성대 떨림 → 목·입에서 울림', B(44), GOLD, 'ma')
sh(d, (W // 2, 1220), '이렇게 목소리가 완성돼요', B(44), CREAM, 'ma')
S.append(im)

# 3 breath
im, d = base(3, '① 호흡 = 힘')
card(d, (60, 200, W - 60, 640), TEAL)
_box = (200, 250, 620, 610); d = put(im, 'syringe', _box)
_sp = SP['syringe']; _s = min((_box[2] - _box[0]) / _sp.width, (_box[3] - _box[1]) / _sp.height); _w, _h = int(_sp.width * _s), int(_sp.height * _s)
_x0, _y0 = _box[0] + (_box[2] - _box[0] - _w) // 2, _box[1] + (_box[3] - _box[1] - _h) // 2
arrow(d, _x0 + 110, _y0 - 20, _x0 + 200, _y0 + 50, TEAL, 12); sh(d, (_x0 + 220, _y0 - 10), '꾹 누르면', B(44), TEAL)
for k in range(3): arrow(d, _x0 + _w + 10, _y0 + _h - 30 + k * 26, _x0 + _w + 110, _y0 + _h - 30 + k * 26, CREAM, 6)
sh(d, (_x0 + _w + 30, _y0 + _h - 110), '공기가 쭉!', B(44), CREAM)
lines(d, W // 2, 690, ['주사기를 누르면', '안의 공기가 밀려 나가죠', '', '우리 몸에선', '!횡격막 · 배 · 갈비뼈 근육이', '!이 피스톤 역할을 해요'])
S.append(im)

# 4 folds open/closed
im, d = base(4, '② 성대 = 원재료')
card(d, (60, 200, 525, 680), TEAL); card(d, (555, 200, W - 60, 680), GOLD)
d = put(im, 'folds_open', (80, 220, 505, 560)); d = put(im, 'folds_closed', (575, 230, W - 80, 560))
sh(d, (292, 580), '숨 쉴 때', B(44), TEAL, 'ma'); sh(d, (787, 580), '소리 낼 때', B(44), GOLD, 'ma')
sh(d, (292, 628), '활짝 열림', B(33), CREAM, 'ma'); sh(d, (787, 628), '꼭 닫힘', B(33), CREAM, 'ma')
lines(d, W // 2, 730, ['목 안의 작은 두 장의 주름', '', '닫힌 성대 사이로', '숨이 지나가며 떨리면', '!그게 소리의 시작이에요'])
S.append(im)

# 5 vibration cycle
im, d = base(5, '성대는 어떻게 떨릴까?')
seq = [('folds_closed', '닫힘', '숨이 모이고'), ('folds_open', '열림', '퍽! 터지고'), ('folds_closed', '닫힘', '다시 붙어요')]
for i, (sp, a, b) in enumerate(seq):
    x = 60 + i * 330
    card(d, (x, 210, x + 300, 560), GOLD if i != 1 else TEAL)
    d = put(im, sp, (x + 20, 230, x + 280, 440))
    sh(d, (x + 150, 452), a, B(44), GOLD if i != 1 else TEAL, 'ma'); sh(d, (x + 150, 508), b, B(33), CREAM, 'ma')
    if i < 2: arrow(d, x + 304, 385, x + 326, 385, CREAM, 8)
card(d, (60, 620, W - 60, 980), GOLD)
lines(d, W // 2, 660, ['이걸 1초에 수백 번 반복!', '', '!\'라(A3)\' 음이면', '!1초에 220번 떨려요'])
lines(d, W // 2, 1040, ['이 빠른 떨림이', '공기를 울려 소리가 돼요'])
S.append(im)

# 6 pitch
im, d = base(6, '높은 음은 어떻게 낼까?')
card(d, (60, 200, 525, 700), TEAL); card(d, (555, 200, W - 60, 700), RED)
d = put(im, 'folds_short', (80, 230, 505, 540)); d = put(im, 'folds_long', (575, 230, W - 80, 540))
sh(d, (292, 570), '짧고 두껍게', B(44), TEAL, 'ma'); sh(d, (292, 630), '→ 낮은 음', B(44), CREAM, 'ma')
sh(d, (787, 570), '길고 얇게', B(44), RED, 'ma'); sh(d, (787, 630), '→ 높은 음', B(44), CREAM, 'ma')
lines(d, W // 2, 760, ['기타 줄을 당기면', '음이 올라가는 것처럼', '!성대도 늘어날수록 높아져요'])
lines(d, W // 2, 990, ['두껍게 닿으면 묵직한 흉성', '얇게 닿으면 가벼운 두성'], gap=62)
S.append(im)

# 7 vocal tract
im, d = base(7, '③ 성도 = 모양')
card(d, (60, 200, W - 60, 760), GOLD)
d = put(im, 'head', (120, 220, 700, 740))
for k in range(4): d.arc((640 + k * 40, 380, 720 + k * 40, 520), 300, 60, fill=GOLD, width=8)
sh(d, (780, 280), '목 → 입', B(44), GOLD); sh(d, (780, 340), '→ (코)', B(44), GOLD)
lines(d, W // 2, 810, ['성대의 날것 소리가', '목과 입을 지나며 울려요', '', '!이 길의 모양을 바꾸면', '!\'아\' \'이\'가 되고 음색이 바뀌어요'])
S.append(im)

# 8 summary
im, d = base(8, '정리하면')
rows = [('호흡', '힘', '얼마나 밀어 주느냐', TEAL), ('성대', '원재료', '어떻게 닫고 떨리느냐', PINK), ('성도', '모양', '어떻게 울리느냐', GOLD)]
for i, (a, b, c, col) in enumerate(rows):
    y = 210 + i * 120
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), c, B(44), CREAM)
card(d, (60, 590, W - 60, 790), GOLD)
sh(d, (W // 2, 620), '발성은 이 셋으로 만든 재료', B(44), CREAM, 'ma')
sh(d, (W // 2, 700), '노래는 그 재료로 하는 연주', B(55), GOLD, 'ma')
d = char(im, 0, 2, 2, x=355, scale=2)
S.append(im)

# 9 CTA
im, d = base(9)
sh(d, (W // 2, 140), '오늘의 한 줄', B(44), GOLD, 'ma')
sh(d, (W // 2, 210), '발성은 재료,', B(66), CREAM, 'ma')
sh(d, (W // 2, 300), '노래는 연주', B(66), GOLD, 'ma')
d = char(im, 0, 1, 1, x=40, scale=3)
bubble(d, (430, 420, W - 50, 760), ['저장해 두고', '연습할 때', '다시 보세요!'], (520, 840))
card(d, (430, 820, W - 50, 1100), TEAL)
lines(d, (430 + W - 50) // 2, 850, ['궁금한 건', '!카카오 채널로', '~대치동 예감스튜디오'], size=44, gap=70)
S.append(im)

for i, s in enumerate(S, 1): s.save(f'{OUT}/{i:02d}.png')
sheet = Image.new('RGB', (216 * 5, 270 * 2), INK)
for i, s in enumerate(S): sheet.paste(s.resize((216, 270)), ((i % 5) * 216, (i // 5) * 270))
sheet.save('/tmp/c1_sheet.png'); print('ok')
