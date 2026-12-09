"""도트툰 캐러셀 #6: 어택 타이밍 (9장, 1080x1350). 막대는 선생님 실제 녹음(takeA/takeB)의 음량 곡선."""
import sys; sys.path.insert(0, '/home/claude/pix/toon'); sys.path.insert(0, '/home/claude/pix/lesson')
from toonlib import *
from attack_common import front, back, PK_F, PK_B
CFG['T'] = 9
S = []
GREYB = (120, 128, 140); EMPTY = (54, 62, 76)

def bars(d, x, yb, w, h, env, col, n=30, upto=1.0):
    bw = w / n
    for i in range(n):
        p = i / (n - 1); v = max(0.04, env(p)); hh = int(h * v)
        c = col if p <= upto else EMPTY
        x0 = int(x + i * bw); x1 = int(x + (i + 1) * bw) - 6
        d.rectangle((x0, yb - hh, x1, yb), fill=c)
        d.rectangle((x0, yb - hh, x1, yb - hh + 4), fill=tuple(min(255, k + 45) for k in c))
    d.rectangle((x - 6, yb + 4, x + w, yb + 10), fill=CREAM)

def peak(d, x, yb, w, h, env, pk, n=30, right=False):
    bw = w / n; i = max(range(n), key=lambda j: env(j / (n - 1))); pk = i / (n - 1); px = int(x + i * bw + bw / 2 - 3); py = yb - int(h * env(pk)) - 34
    for dx, dy in ((0, -14), (0, 14), (-14, 0), (14, 0)): d.line((px, py, px + dx, py + dy), fill=CREAM, width=6)
    if right: sh(d, (px - 30, py - 20), '가장 큰 곳', B(33), CREAM, 'ra')
    else: sh(d, (px + 30, py - 20), '가장 큰 곳', B(33), CREAM)

# 1 표지
im, d = base(1)
sh(d, (W // 2, 140), "같은 '어',", B(77), CREAM, 'ma')
sh(d, (W // 2, 240), '왜 다르게 들릴까?', B(66), GOLD, 'ma')
bars(d, 90, 600, 400, 230, front, GOLD, 22); bars(d, 590, 600, 400, 230, back, TEAL, 22)
sh(d, (290, 630), 'A', B(55), GOLD, 'ma'); sh(d, (790, 630), 'B', B(55), TEAL, 'ma')
d = char(im, 0, 0, 1, x=330, scale=3, bottom=H + 210)
S.append(im)

# 2 문제
im, d = base(2, '박자는 맞는데 밋밋하다면')
card(d, (60, 220, W - 60, 640), TEAL)
lines(d, W // 2, 270, ['음정도 맞고', '박자도 맞는데', '노래가 평평하게 들린다면', '', '!커지는 자리를 안 본 거예요'])
lines(d, W // 2, 720, ['한 글자 안에서도', '어디서 가장 커지는지,', '!그게 어택 타이밍이에요'])
d = face(im, (405, 1010), 0, 3)
S.append(im)

# 3 앞 어택
im, d = base(3, 'A. 앞 어택')
card(d, (60, 200, W - 60, 720), GOLD)
sh(d, (100, 230), "선생님이 실제로 부른 '어'", B(33), GREYB)
bars(d, 110, 640, 860, 300, front, GOLD); peak(d, 110, 640, 860, 300, front, PK_F)
sh(d, (110, 664), '시작', B(33), GREYB); sh(d, (970, 664), '끝', B(33), GREYB, 'ra')
lines(d, W // 2, 790, ['들어가자마자 크게,', '그리고 풀어줘요', '', '!단단하고 또렷하게 들려요'])
S.append(im)

# 4 뒤 어택
im, d = base(4, 'B. 뒤 어택')
card(d, (60, 200, W - 60, 720), TEAL)
sh(d, (100, 230), "같은 '어', 다르게 부른 녹음", B(33), GREYB)
bars(d, 110, 640, 860, 300, back, TEAL); peak(d, 110, 640, 860, 300, back, PK_B, right=True)
sh(d, (110, 664), '시작', B(33), GREYB); sh(d, (970, 664), '끝', B(33), GREYB, 'ra')
lines(d, W // 2, 790, ['작게 들어가서', '뒤에서 차올라요', '', '~밀어 올리듯 감정이 실려요'])
S.append(im)

# 5 같은 박, 다른 자리
im, d = base(5, '박은 같아도 자리가 달라요')
for r, (env, col, lab) in enumerate(((front, GOLD, 'A'), (back, TEAL, 'B'))):
    y0 = 220 + r * 400
    card(d, (60, y0, W - 60, y0 + 360), col)
    sh(d, (100, y0 + 24), lab, B(55), col)
    for b in range(3):
        bx = 180 + int(780 * b / 2)
        for yy in range(y0 + 70, y0 + 290, 14): d.rectangle((bx - 2, yy, bx + 2, yy + 6), fill=GREYB)
        if b < 2: sh(d, (bx + 12, y0 + 300), f'{b + 1}박', B(33), GREYB)
    bars(d, 180, y0 + 280, 780, 190, env, col, 34)
lines(d, W // 2, 1060, ['!이 차이가 노래의 표정이 돼요'])
S.append(im)

# 6 가사에 맞게
im, d = base(6, '가사의 뜻에 맞춰 골라요')
for r, (a, b_, env, col) in enumerate((('단호하게 말하는 가사', '앞 어택', front, GOLD), ('아련하게 남기는 가사', '뒤 어택', back, TEAL))):
    y0 = 220 + r * 300
    card(d, (60, y0, W - 60, y0 + 260), col)
    sh(d, (100, y0 + 50), a, B(44), CREAM); sh(d, (100, y0 + 130), '→ ' + b_, B(55), col)
    bars(d, 700, y0 + 220, 300, 170, env, col, 16)
card(d, (60, 860, W - 60, 1100), GOLD, (44, 40, 34))
lines(d, W // 2, 900, ['먼저 원곡 가수가', '!어디서 키우는지 들어보세요'], gap=70)
S.append(im)

# 7 얼마나 티 나게
im, d = base(7, '얼마나 티 나게 할까?')
rows = [('살짝', lambda p: 0.55 + 0.35 * front(p) ** 0.6, GREYB),
        ('중간', front, GOLD),
        ('확실하게', lambda p: front(p) if p < 0.12 else front(p) * max(0.22, 1 - (p - 0.12) * 2.6), RED)]
for i, (lab, env, col) in enumerate(rows):
    y0 = 220 + i * 260
    card(d, (60, y0, W - 60, y0 + 230), col)
    sh(d, (100, y0 + 90), lab, B(55), col)
    bars(d, 400, y0 + 190, 600, 150, env, col, 26)
lines(d, W // 2, 1040, ['정답은 없어요', '!곡이 원하는 만큼 조절하는 게 실력'])
S.append(im)

# 8 정리 (캡처용)
im, d = base(8, '한 장 정리')
items = [('앞', '들어가자마자 크게, 그리고 풀기', GOLD), ('뒤', '작게 시작해서 뒤에서 차오르기', TEAL),
         ('가사', '단호하면 앞, 아련하면 뒤', PINK), ('원곡', '가수가 어디서 키우는지 듣기', GOLD), ('정도', '살짝부터 확실하게까지 연습', RED)]
for i, (a, b_, col) in enumerate(items):
    y = 230 + i * 165
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b_, B(44), CREAM)
lines(d, W // 2, 1110, ['!캡처해 두고 연습할 때 꺼내 보세요'])
S.append(im)

# 9 마무리
im, d = base(9)
sh(d, (W // 2, 150), '오늘 연습할 노래,', B(66), CREAM, 'ma')
sh(d, (W // 2, 240), '어디서 커지나요?', B(66), GOLD, 'ma')
d = char(im, 0, 0, 1, x=40, scale=3)
bubble(d, (430, 420, W - 50, 760), ['한 소절만 골라', '앞·뒤로', '!바꿔 불러보세요'], (520, 840))
card(d, (430, 820, W - 50, 1100), TEAL)
lines(d, (430 + W - 50) // 2, 860, ['저장해 두고', '!연습할 때 꺼내 보세요'], size=44, gap=70)
S.append(im)

print(save(S, 'carousel6_어택타이밍'))
