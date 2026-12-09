import sys; sys.path.insert(0, '/home/claude/pix/toon')
from toonlib import *
CFG['T'] = 9
S = []

def status(d, box, title, stats, col):
    x0, y0, x1, y1 = box
    card(d, box, col)
    sh(d, ((x0 + x1) // 2, y0 + 24), title, B(44), col, 'ma')
    for i, (k, v) in enumerate(stats):
        y = y0 + 100 + i * 78
        sh(d, (x0 + 24, y), k, B(33), CREAM)
        bx0, bx1 = x0 + 120, x1 - 24
        d.rectangle((bx0, y + 6, bx1, y + 34), fill=(18, 22, 30), outline=(90, 96, 110), width=2)
        d.rectangle((bx0 + 3, y + 9, bx0 + 3 + int((bx1 - bx0 - 6) * v), y + 31), fill=col if v < 0.99 else GOLD)

# 1 cover
im, d = base(1)
sh(d, (W // 2, 150), '고음만 잘 내면', B(77), CREAM, 'ma')
sh(d, (W // 2, 250), '노래를 잘하는 걸까?', B(66), GOLD, 'ma')
d = char(im, 0, 1, 1, x=290, scale=3)
S.append(im)

# 2 consultation stats
im, d = base(2, '레슨 상담을 해보면')
sh(d, (W // 2, 200), '10명 중 8~9명이 하는 말', B(44), CREAM, 'ma')
fc = rig.frame(0, 0, 0).crop((45, 15, 135, 115)); fc = fc.resize((150, 167), Image.NEAREST)
def sbubble(d, box, text, tail, col=INK, up=False):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=14, fill=PAPER, outline=INK, width=4)
    tx, ty = tail
    if up:
        d.polygon([(tx - 12, y0 + 3), (tx + 12, y0 + 3), (tx, ty)], fill=PAPER, outline=INK); d.line([(tx - 10, y0 + 3), (tx + 10, y0 + 3)], fill=PAPER, width=5)
    else:
        d.polygon([(tx - 12, y1 - 3), (tx + 12, y1 - 3), (tx, ty)], fill=PAPER, outline=INK); d.line([(tx - 10, y1 - 3), (tx + 10, y1 - 3)], fill=PAPER, width=5)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2 - 17), text, font=B(33), fill=col, anchor='ma')
for i in range(10):
    x = 75 + (i % 5) * 190; y = 370 + (i // 5) * 330
    col = GOLD if i < 9 else (80, 90, 106)
    d.rounded_rectangle((x - 8, y - 8, x + fc.width + 8, y + fc.height + 8), radius=14, fill=CARD, outline=col, width=5)
    im.paste(fc, (x, y), fc)
    d = ImageDraw.Draw(im); d.fontmode = '1'
    if i < 9:
        sbubble(d, (x - 14, y - 100, x + fc.width + 14, y - 34), '고음이요!', (x + fc.width // 2, y - 12), (196, 110, 20))
d = ImageDraw.Draw(im); d.fontmode = '1'
x9 = 75 + 4 * 190; y9 = 370 + 330
sbubble(d, (430, y9 + fc.height + 40, W - 50, y9 + fc.height + 130), '노래를 잘하고 싶어요', (x9 + fc.width // 2, y9 + fc.height + 14), INK, up=True)
lines(d, W // 2, 1190, ['!다들 고음부터 말해요'])
S.append(im)

# 3 common saying
im, d = base(3)
sh(d, (W // 2, 170), '"노래는', B(77), CREAM, 'ma')
sh(d, (W // 2, 270), '고음이 다가 아니다"', B(77), GOLD, 'ma')
lines(d, W // 2, 430, ['많이 들어보셨죠?', '', '그런데 막상 연습할 땐', '!다들 고음부터 붙잡아요'])
d = char(im, 0, 0, 0, x=355, scale=2)
S.append(im)

# 4 thought experiment
im, d = base(4, '이렇게 생각해 볼까요')
card(d, (60, 200, W - 60, 480), TEAL)
lines(d, W // 2, 230, ['고음을 크게 지르지 않는', '유명 가수도 정말 많아요', '!그런데도 다들 노래를 잘하죠'])
sh(d, (90, 540), '최고음 비교', B(44), CREAM)
sh(d, (90, 620), '그 가수', B(44), TEAL); gauge(d, 300, 615, 690, 60, 0.6, TEAL, (18, 22, 30))
sh(d, (90, 720), '나', B(44), GOLD); gauge(d, 300, 715, 690, 60, 0.85, GOLD, (18, 22, 30))
card(d, (60, 840, W - 60, 1150), RED)
lines(d, W // 2, 870, ['내가 그 가수보다', '더 높이 올라간다면', '!그 가수보다 노래를', '!더 잘하는 걸까요?'])
S.append(im)

# 5 RPG status compare
im, d = base(5, '스테이터스로 보면')
status(d, (60, 200, 525, 680), '고음만 MAX', [('고음', 1.0), ('발음', 0.25), ('박자', 0.3), ('강약', 0.2), ('숨', 0.25)], RED)
status(d, (555, 200, W - 60, 680), '노래 잘하는 사람', [('고음', 0.6), ('발음', 0.9), ('박자', 0.9), ('강약', 0.85), ('숨', 0.85)], TEAL)
lines(d, W // 2, 760, ['듣는 사람 마음을 움직이는 건', '!고음 하나가 아니라', '!모든 능력치의 합이에요'])
S.append(im)

# 5b great ingredients, burnt dish
im, d = base(6, '고음 · 발성은 좋은데 노래를 못하면?')
card(d, (60, 200, 525, 650), TEAL); card(d, (555, 200, W - 60, 650), RED)
d = put(im, 'ingredients', (80, 220, 505, 520)); d = put(im, 'burnt', (575, 220, W - 80, 520))
sh(d, (292, 545), '최고급 재료', B(44), TEAL, 'ma'); sh(d, (292, 598), '고음 · 발성', B(33), CREAM, 'ma')
sh(d, (787, 545), '완성된 요리', B(44), RED, 'ma'); sh(d, (787, 598), '내 노래', B(33), CREAM, 'ma')
arrow(d, 512, 380, 568, 380, CREAM, 8)
lines(d, W // 2, 710, ['재료가 아무리 좋아도', '굽는 법을 모르면', '!새까맣게 타버려요', '', '고음과 발성은 재료일 뿐,', '!노래는 그걸로 하는 요리예요'])
d = face(im, (405, 1050), 0, 3)
S.append(im)

# 6 what they have
im, d = base(7, '그 가수들이 가진 것')
items = [('발음', '가사가 또렷하게 들려요'), ('어택', '어디서 커질지 알아요'), ('강약', '한 소절 안에서 크고 작게'), ('꾸밈', '바이브레이션 · 밴딩'), ('숨', '숨 자리까지 연주해요')]
cols = [TEAL, GOLD, RED, PINK, TEAL, GOLD]
for i, ((a, b), col) in enumerate(zip(items, cols)):
    y = 230 + i * 165
    chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
lines(d, W // 2, 1140, ['!고음이 없어도 노래는 충분히 좋아요'])
S.append(im)

# 7 high notes are one weapon
im, d = base(8, '고음은 무기 중 하나')
card(d, (60, 200, W - 60, 560), GOLD)
lines(d, W // 2, 240, ['고음도 물론 중요해요', '', '하지만 고음은', '!여러 무기 중 하나일 뿐'])
lines(d, W // 2, 640, ['발성은 재료,', '!노래는 그 재료로 하는 연주', '', '높은 음을 내는 것보다', '!그 음을 어떻게 부르느냐가', '!노래를 결정해요'])
d = face(im, (405, 1010), 1, 3)
S.append(im)

# 8 closing
im, d = base(9)
sh(d, (W // 2, 150), '내 노래에', B(66), CREAM, 'ma')
sh(d, (W // 2, 240), '정말 필요한 건 뭘까?', B(66), GOLD, 'ma')
d = char(im, 0, 1, 1, x=40, scale=3)
bubble(d, (430, 420, W - 50, 760), ['고음 말고도', '키울 능력치가', '!정말 많아요'], (520, 840))
card(d, (430, 820, W - 50, 1100), TEAL)
lines(d, (430 + W - 50) // 2, 850, ['저장해 두고', '!내 노래를 점검해 보세요'], size=44, gap=70)
S.append(im)

print(save(S, 'carousel5'))
