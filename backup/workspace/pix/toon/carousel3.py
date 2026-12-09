import sys; sys.path.insert(0, '/home/claude/pix/toon')
from toonlib import *
CFG['T'] = 8
S = []
DIM = (70, 80, 96)

def keyboard(d, x, y, w, h, start=0, n=15, hl=None, col=GOLD):
    """white keys from C3; hl = set of white-key indices to highlight"""
    kw = w // n
    for i in range(n):
        c = col if hl and i in hl else (246, 244, 238)
        d.rectangle((x + i * kw, y, x + (i + 1) * kw - 2, y + h), fill=c, outline=INK, width=3)
    for i in range(n - 1):
        if (start + i) % 7 in (0, 1, 3, 4, 5):
            bx = x + (i + 1) * kw - kw // 3
            d.rectangle((bx, y, bx + kw * 2 // 3, y + h * 6 // 10), fill=INK)

def steps_graph(d, x, y, w, h, levels, col, smooth=False):
    n = 40
    for i in range(n):
        p = i / (n - 1)
        if smooth: v = p
        else: v = levels[min(len(levels) - 1, int(p * len(levels)))]
        bh = int(h * (0.12 + 0.88 * v))
        d.rectangle((x + i * (w // n), y + h - bh, x + (i + 1) * (w // n) - 4, y + h), fill=col)
    d.line([(x, y + h + 4), (x + w, y + h + 4)], fill=CREAM, width=3)

# 1 cover
im, d = base(1)
sh(d, (W // 2, 160), '삑사리가', B(88), CREAM, 'ma')
sh(d, (W // 2, 270), '나는 이유', B(77), GOLD, 'ma')
card(d, (90, 390, 990, 690), RED)
steps_graph(d, 140, 430, 800, 200, [0.1, 0.15, 0.2, 0.25, 0.9, 1.0], RED)
sh(d, (520, 470), '삑!', B(66), CREAM)
d = char(im, 0, 1, 1, x=330, scale=2)
S.append(im)

# 2 levels by skill
im, d = base(2, '실력마다 다르게 느껴져요')
rows = [('처음', '구분 자체를 못 느껴요', [1.0], CREAM), ('초보', '흉성 / 두성 2개', [0.5, 0.5], TEAL),
        ('중급', '흉성 / 중간 / 두성 3개', [0.34, 0.33, 0.33], GOLD), ('고수', '하나처럼 매끄럽게', None, RED)]
for i, (a, b, segs, col) in enumerate(rows):
    y = 220 + i * 250
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
    x, w = 80, 920
    if segs:
        cx = x
        for j, s in enumerate(segs):
            sw = int(w * s) - (16 if j < len(segs) - 1 else 0)
            d.rounded_rectangle((cx, y + 100, cx + sw, y + 160), radius=10, fill=col, outline=INK, width=3)
            cx += sw + 16
    else:
        for k in range(w):
            t = k / w; c = tuple(int(TEAL[m] * (1 - t) + RED[m] * t) for m in range(3))
            d.line([(x + k, y + 100), (x + k, y + 160)], fill=c)
        d.rounded_rectangle((x, y + 100, x + w, y + 160), radius=10, outline=INK, width=3)
S.append(im)

# 3 where it breaks
im, d = base(3, '삑사리가 나기 쉬운 자리')
card(d, (60, 200, W - 60, 560), GOLD)
keyboard(d, 100, 240, 880, 220, 0, 15, hl={10, 11, 12})
sh(d, (W // 2, 485), '보통 파(F4) ~ 라(A4) 근처', B(44), GOLD, 'ma')
lines(d, W // 2, 620, ['말하는 음역보다 조금 위,', '흉성만으로는 버거워지기', '시작하는 자리예요', '', '!여기서 소리가 잘 뒤집혀요', '~사람마다 조금씩 달라요'])
S.append(im)

# 4 stairs vs ramp
im, d = base(4, '계단 vs 미끄럼틀')
card(d, (60, 200, W - 60, 600), RED); card(d, (60, 640, W - 60, 1040), TEAL)
steps_graph(d, 120, 280, 840, 220, [0.15, 0.2, 0.3, 0.85, 0.95], RED)
sh(d, (100, 220), 'X  한 번에 확 바뀌면', B(44), RED); sh(d, (W // 2, 530), '소리가 뒤집혀요', B(44), CREAM, 'ma')
steps_graph(d, 120, 720, 840, 220, [], TEAL, smooth=True)
sh(d, (100, 660), 'O  조금씩 섞여 가면', B(44), TEAL); sh(d, (W // 2, 970), '한 목소리처럼 이어져요', B(44), CREAM, 'ma')
lines(d, W // 2, 1100, ['!목표는 미끄럼틀이에요'])
S.append(im)

# 5 why it snaps
im, d = base(5, '왜 뒤집힐까?')
for i, (lab, fr) in enumerate((('파', 0.85), ('솔', 0.82), ('라', 0.8), ('시', 0.2))):
    y = 220 + i * 150
    sh(d, (90, y + 12), lab, B(44), CREAM)
    gauge(d, 170, y, 820, 64, fr, TEAL, RED)
sh(d, (500, 760), '↑ 여기서 갑자기!', B(44), RED)
card(d, (60, 840, W - 60, 1160), CREAM)
lines(d, W // 2, 870, ['흉성으로 끝까지 버티다가', '한계에서 갑자기 놓으면', '!비율이 한 번에 뒤집혀요'])
S.append(im)

# 6 practice 1: descending
im, d = base(6, '연습 ① 위에서 아래로')
card(d, (60, 200, W - 60, 560), TEAL)
for i in range(9):
    v = 1 - i / 8; x = 120 + i * 95; bh = int(40 + 220 * v)
    d.rounded_rectangle((x, 500 - bh, x + 70, 500), radius=8, fill=TEAL, outline=INK, width=3)
arrow(d, 150, 230, 900, 470, CREAM, 8)
lines(d, W // 2, 610, ['가벼운 두성으로 높은 데서 시작', '그 느낌 그대로 천천히 내려와요', '', '!삑사리 나는 자리를 지날 때', '!모양을 바꾸지 말고 그대로', '~\'우\'나 \'오\' 모음이 편해요'])
S.append(im)

# 7 practice 2: crescendo on one note
im, d = base(7, '연습 ② 한 음에서 크게 작게')
card(d, (60, 200, W - 60, 560), GOLD)
n = 30
for i in range(n):
    p = i / (n - 1); v = math.sin(math.pi * p)
    bh = int(30 + 200 * v); x = 110 + i * 29
    d.rectangle((x, 530 - bh, x + 22, 530), fill=GOLD)
sh(d, (110, 230), '작게', B(33), CREAM); sh(d, (W // 2, 230), '크게', B(33), CREAM, 'ma'); sh(d, (970, 230), '작게', B(33), CREAM, 'ra')
lines(d, W // 2, 610, ['삑사리 나기 쉬운 음에서', '작게 → 크게 → 다시 작게', '', '!커질 땐 흉성이 더 섞이고', '!작아질 땐 두성 쪽으로', '두 소리를 섞는 감각을 길러요'])
S.append(im)

# 8 summary
im, d = base(8, '정리하면')
rows = [('원인', '비율이 한 번에 뒤집힘', RED), ('목표', '조금씩 섞이는 미끄럼틀', TEAL), ('연습', '위에서 아래로 · 크게 작게', GOLD)]
for i, (a, b, col) in enumerate(rows):
    y = 220 + i * 120
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
card(d, (60, 610, W - 60, 820), CREAM)
sh(d, (W // 2, 640), '저장해 두고', B(44), CREAM, 'ma')
sh(d, (W // 2, 710), '연습할 때 다시 보세요', B(44), GOLD, 'ma')
d = char(im, 0, 1, 1, x=355, scale=2)
S.append(im)

print(save(S, 'carousel3'))
