import sys; sys.path.insert(0, '/home/claude/pix/toon')
from toonlib import *
CFG['T'] = 8
S = []

# 1 cover
im, d = base(1)
sh(d, (W // 2, 160), '흉성 · 두성', B(88), CREAM, 'ma')
sh(d, (W // 2, 280), '대체 뭐가 다를까?', B(66), GOLD, 'ma')
card(d, (90, 400, 520, 720), TEAL); card(d, (560, 400, 990, 720), RED)
d = put(im, 'folds_short', (110, 420, 500, 640)); d = put(im, 'folds_long', (580, 420, 970, 640))
sh(d, (305, 650), '흉성', B(44), TEAL, 'ma'); sh(d, (775, 650), '두성', B(44), RED, 'ma')
d = char(im, 0, 1, 1, x=290, scale=3)
S.append(im)

# 2 two forces
im, d = base(2, '성대엔 두 가지 힘이 있어요')
card(d, (60, 210, 525, 720), TEAL); card(d, (555, 210, W - 60, 720), RED)
d = put(im, 'folds_closed', (80, 240, 505, 520)); d = put(im, 'folds_long', (575, 240, W - 80, 520))
sh(d, (292, 545), '꼭 닫는 힘', B(44), TEAL, 'ma'); sh(d, (787, 545), '길게 당기는 힘', B(44), RED, 'ma')
sh(d, (292, 610), '→ 흉성 쪽', B(44), CREAM, 'ma'); sh(d, (787, 610), '→ 두성 쪽', B(44), CREAM, 'ma')
lines(d, W // 2, 790, ['어느 힘이 더 강하게', '주도하느냐에 따라', '!흉성 느낌, 두성 느낌이 나뉘어요'])
S.append(im)

# 3 chest
im, d = base(3, '흉성 (가슴 소리)')
card(d, (60, 200, W - 60, 620), TEAL)
d = put(im, 'folds_short', (200, 220, 880, 600))
rows = [('닿는 면', '두껍게'), ('소리', '묵직하고 단단하게'), ('주로', '낮은 음 · 말하는 음역'), ('느낌', '또렷하고 힘 있게')]
for i, (a, b) in enumerate(rows):
    y = 680 + i * 120
    chip(d, 90, y, a, TEAL, 220); sh(d, (350, y + 13), b, B(44), CREAM)
S.append(im)

# 4 head
im, d = base(4, '두성 (머리 소리)')
card(d, (60, 200, W - 60, 620), RED)
d = put(im, 'folds_long', (200, 220, 880, 600))
rows = [('닿는 면', '얇게'), ('소리', '가볍고 부드럽게'), ('주로', '높은 음'), ('느낌', '띄우듯, 숨이 섞인 듯')]
for i, (a, b) in enumerate(rows):
    y = 680 + i * 120
    chip(d, 90, y, a, RED, 220); sh(d, (350, y + 13), b, B(44), CREAM)
S.append(im)

# 5 ratio
im, d = base(5, '정답은 둘 중 하나가 아니라')
sh(d, (W // 2, 200), '섞는 비율이에요', B(66), GOLD, 'ma')
for i, (lab, fr) in enumerate((('낮은 음', 0.8), ('중간 음', 0.55), ('높은 음', 0.25))):
    y = 340 + i * 200
    sh(d, (90, y), lab, B(44), CREAM)
    gauge(d, 90, y + 60, 900, 70, fr, TEAL, RED, f'흉성 {int(fr * 100)}', f'두성 {100 - int(fr * 100)}')
lines(d, W // 2, 1000, ['모든 소리엔 둘이 다 들어있어요', '!음이 올라갈수록', '!두성 쪽으로 주도권을 넘겨줘요'])
S.append(im)

# 6 why high notes get stuck
im, d = base(6, '고음이 막히는 이유')
sh(d, (90, 210), '높은 음인데', B(44), CREAM)
gauge(d, 90, 270, 900, 70, 0.9, TEAL, RED, '흉성 90', '두성 10')
d.line([(90, 420), (990, 420)], fill=(70, 80, 96), width=4)
card(d, (60, 460, W - 60, 830), RED)
lines(d, W // 2, 500, ['흉성이 주도권을', '끝까지 안 놓으면', '', '!목이 조이고', '!소리가 뒤집혀요'])
d = face(im, (90, 900), 0, 3)
bubble(d, (400, 900, W - 60, 1160), ['소리를 세게', '미는 게 아니라', '!넘겨주는 거예요'], (420, 1220))
S.append(im)

# 7 practice direction
im, d = base(7, '그래서 이렇게 연습해요')
card(d, (60, 200, W - 60, 420), GOLD)
lines(d, W // 2, 230, ['흉성을 위로 끌어올리지 말고', '!두성의 모양에서', '!흉성의 힘을 더해요'])
steps = [('1', '가벼운 두성으로 편하게', TEAL), ('2', '그 모양 그대로 조금씩 단단하게', GOLD), ('3', '높은 음에서도 같은 모양 유지', RED)]
for i, (n, t, col) in enumerate(steps):
    y = 480 + i * 150
    d.ellipse((80, y, 170, y + 90), fill=col, outline=INK, width=4)
    d.text((125, y + 22), n, font=B(44), fill=INK, anchor='ma')
    sh(d, (200, y + 22), t, B(44), CREAM)
d = char(im, 0, 1, 2, x=600, scale=2)
S.append(im)

# 8 summary + next
im, d = base(8, '정리하면')
rows = [('흉성', '닫는 힘 · 묵직하게', TEAL), ('두성', '당기는 힘 · 가볍게', RED), ('핵심', '둘의 비율을 조절', GOLD)]
for i, (a, b, col) in enumerate(rows):
    y = 220 + i * 120
    chip(d, 90, y, a, col, 200); sh(d, (330, y + 13), b, B(44), CREAM)
card(d, (60, 610, W - 60, 820), CREAM)
sh(d, (W // 2, 640), '저장해 두고', B(44), CREAM, 'ma')
sh(d, (W // 2, 710), '연습할 때 다시 보세요', B(44), GOLD, 'ma')
d = char(im, 0, 1, 1, x=355, scale=2)
S.append(im)

print(save(S, 'carousel2'))
