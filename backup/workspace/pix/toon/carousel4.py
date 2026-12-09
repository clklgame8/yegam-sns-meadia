import sys; sys.path.insert(0, '/home/claude/pix/toon')
from toonlib import *
CFG['T'] = 8
S = []

def myth(n, q, a_lines, sprite=None, sp2=None):
    im, d = base(n)
    sh(d, (90, 120), f'오해 {n - 1}', B(44), RED)
    card(d, (60, 190, W - 60, 380), RED)
    lines(d, W // 2, 220, q, size=55, gap=74)
    y = 420
    if sprite:
        card(d, (60, 420, W - 60, 760), TEAL)
        if sp2:
            d = put(im, sprite, (90, 440, 520, 690)); d = put(im, sp2, (560, 440, 990, 690))
        else:
            d = put(im, sprite, (200, 440, 880, 740))
        y = 800
    sh(d, (90, y), '사실은', B(44), TEAL)
    lines(d, W // 2, y + 80, a_lines)
    return im, d

# 1 cover
im, d = base(1)
sh(d, (W // 2, 160), '호흡,', B(88), CREAM, 'ma')
sh(d, (W // 2, 280), '이렇게 오해했다면', B(66), GOLD, 'ma')
for i, t in enumerate(['세게 밀어야 고음?', '폐활량이 부족해서?', '복식이 정답?']):
    y = 410 + i * 110
    card(d, (140, y, 940, y + 90), RED)
    sh(d, (W // 2, y + 22), t, B(44), CREAM, 'ma')
d = char(im, 0, 1, 1, x=355, scale=2)
S.append(im)

# 2 myth 1
im, d = myth(2, ['숨을 세게 밀어야', '고음이 난다?'],
             ['무작정 세게 밀면 성대가', '버티느라 더 꽉 조여요', '!필요한 만큼 모아서(압축)', '!정확하게 쓰는 게 핵심'], 'syringe')
S.append(im)

# 3 myth 2
im, d = myth(3, ['폐활량이 부족해서', '노래가 안 된다?'],
             ['마라톤 선수가 다 노래를', '잘하진 않죠', '!숨이 새는 건 양이 아니라', '!성대가 덜 닫혀서예요'], 'folds_open', 'folds_closed')
sh(d, (305, 696), '새는 숨', B(33), RED, 'ma'); sh(d, (775, 696), '잘 닫힌 성대', B(33), TEAL, 'ma')
S.append(im)

# 4 myth 3
im, d = myth(4, ['복식? 흉식?', '정답이 따로 있다?'],
             ['방식 이름보다 중요한 건', '!숨을 마셨을 때', '!목이 열리고 몸이 편한가', '', '~의식해서 꾸미지 않아도 되는', '~자연스러운 기본 숨이 목표'])
d = char(im, 0, 0, 0, x=355, scale=2)
S.append(im)

# 5 what inhale does
im, d = base(5, '좋은 들숨이 해주는 일')
items = [('목이 열려요', '목이 편하게 내려가고 넓어져요', TEAL), ('자세가 서요', '노래하기 좋은 몸이 세팅돼요', GOLD), ('긴장이 풀려요', '몸이 이완 모드로 바뀌어요', PINK)]
for i, (a, b, col) in enumerate(items):
    y = 210 + i * 230
    card(d, (60, y, W - 60, y + 200), col)
    sh(d, (100, y + 30), f'{i + 1}. {a}', B(55), col); sh(d, (100, y + 120), b, B(44), CREAM)
d = char(im, 0, 1, 2, x=600, scale=2)
S.append(im)

# 6 match the breath to the song
im, d = base(6, '곡에 어울리는 숨을 써요')
card(d, (60, 200, 525, 680), GOLD); card(d, (555, 200, W - 60, 680), TEAL)
sh(d, (292, 230), '고음 앞', B(55), GOLD, 'ma')
gauge(d, 110, 340, 365, 60, 0.95, GOLD, (18, 22, 30))
lines(d, 292, 450, ['빠르고 강하게', '마시고', '!꽉 모아서'], gap=66)
sh(d, (787, 230), '편한 구간', B(55), TEAL, 'ma')
gauge(d, 605, 340, 365, 60, 0.55, TEAL, (18, 22, 30))
lines(d, 787, 450, ['천천히', '편안하게', '~힘 빼고'], gap=66)
lines(d, W // 2, 740, ['한 곡 안에서도 숨이 달라요', '!어디서 어떤 숨을 쉴지', '!미리 정해 두세요'])
S.append(im)

# 7 emotion
im, d = base(7, '숨은 마음과 연결돼요')
card(d, (60, 200, 525, 560), RED); card(d, (555, 200, W - 60, 560), TEAL)
sh(d, (292, 230), '긴장하면', B(55), RED, 'ma'); lines(d, 292, 330, ['숨이 얕아지고', '목이 조여요'])
sh(d, (787, 230), '편안하면', B(55), TEAL, 'ma'); lines(d, 787, 330, ['숨이 깊어지고', '소리가 풀려요'])
lines(d, W // 2, 620, ['안 되는 걸 억지로', '계속 반복하면 더 굳어요', '', '!즐겁게, 편하게 연습하는 것도', '!실력의 일부예요'])
d = face(im, (380, 1000), 1, 3)
S.append(im)

# 8 summary
im, d = base(8, '정리하면')
rows = [('압력', '세게보다 정확하게', RED), ('양', '새지 않게 닫기', TEAL), ('방식', '목이 열리는 기본 숨', GOLD)]
for i, (a, b, col) in enumerate(rows):
    y = 220 + i * 120
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
card(d, (60, 610, W - 60, 820), CREAM)
sh(d, (W // 2, 640), '호흡은 혼자가 아니라', B(44), CREAM, 'ma')
sh(d, (W // 2, 710), '성대 · 공명과 한 팀이에요', B(44), GOLD, 'ma')
d = char(im, 0, 1, 1, x=355, scale=2)
S.append(im)

print(save(S, 'carousel4'))
