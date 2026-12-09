"""도트툰 캐러셀 개념 시리즈: 발성은 노래의 재료 / 파사지오 / 아포지오 (각 8장, 1080x1350).
근거: day03(발성 요소·아포지오), 보컬 교수법 PDF(파사지오), 캐러셀 3·5편 표현."""
import sys, math
sys.path.insert(0, '/home/claude/pix/toon')
from toonlib import *

GR = (140, 148, 160)

def axes(d, x0, y0, x1, y1, yl, xl):
    d.line((x0, y0, x0, y1), fill=GR, width=4); d.line((x0, y1, x1, y1), fill=GR, width=4)
    sh(d, (x0 + 12, y0 - 6), yl, B(30), GR); sh(d, (x1, y1 + 10), xl, B(30), GR, 'ra')

def curve(d, pts, col, w=10):
    d.line(pts, fill=col, width=w, joint='curve')

def keys(d, x, y, w, h, hl=(3, 4, 5), names=True, oct_=False):
    kw = w / 8
    for i, n in enumerate(['도', '레', '미', '파', '솔', '라', '시', '도']):
        x0 = x + i * kw
        d.rectangle((x0, y, x0 + kw - 6, y + h), fill=(255, 226, 120) if i in hl else (250, 246, 236), outline=INK, width=4)
        if names: sh(d, (x0 + kw / 2 - 3, y + h - 58), n, B(33), INK, 'ma')
        if oct_ and i in hl: sh(d, (x0 + kw / 2 - 3, y + h + 16), ['F4', 'G4', 'A4'][i - 3], B(30), CREAM, 'ma')
    for i in (0, 1, 3, 4, 5):
        bx = x + (i + 1) * kw - kw * 0.3
        d.rectangle((bx, y, bx + kw * 0.5, y + h * 0.58), fill=INK)

def cta(n, rows):
    im, d = base(n)
    sh(d, (W // 2, 150), '저장해 두고', B(66), CREAM, 'ma')
    sh(d, (W // 2, 240), '연습할 때 꺼내 보세요', B(66), GOLD, 'ma')
    d = char(im, 0, 0, 1, x=40, scale=3)
    bubble(d, (430, 440, W - 50, 780), rows, (520, 860))
    return im

# =============== 1. 발성은 노래의 재료 ===============
def mat():
    CFG['T'] = 8; S = []
    im, d = base(1)
    sh(d, (W // 2, 140), '발성은 좋은데', B(77), CREAM, 'ma')
    sh(d, (W // 2, 240), '노래는 밋밋한 이유', B(66), GOLD, 'ma')
    put(im, 'ingredients', (300, 360, 780, 700)); d = ImageDraw.Draw(im); d.fontmode = '1'
    d = char(im, 0, 0, 1, x=330, scale=3, bottom=H + 210); S.append(im)

    im, d = base(2, '이런 말 들어보셨나요?')
    bubble(d, (90, 220, 620, 400), ['소리는 좋은데…'], (200, 450))
    bubble(d, (440, 470, 990, 650), ['뭔가 심심해'], (860, 700))
    card(d, (60, 760, W - 60, 1040), GOLD)
    lines(d, W // 2, 800, ['재료는 있는데', '!연주가 없는 거예요', '~발성과 노래는 달라요'], gap=72)
    d = face(im, (420, 1080), 0, 3); S.append(im)

    im, d = base(3, '발성 = 노래의 재료')
    for i, (a, b, c, col) in enumerate((('호흡', '몸통', '횡격막·늑간근·복벽근', TEAL), ('성구', '성대', '흉성과 두성의 비율', GOLD), ('공명', '성도', '소리가 울리는 통로', PINK))):
        y = 230 + i * 250
        card(d, (60, y, W - 60, y + 220), col)
        chip(d, 100, y + 30, a, col, 170); sh(d, (300, y + 40), b, B(44), CREAM)
        sh(d, (100, y + 130), c, B(44), CREAM)
    lines(d, W // 2, 1010, ['!좋은 소리를 만드는 재료예요'])
    S.append(im)

    im, d = base(4, '노래 = 재료로 하는 연주')
    rows = (('어택', '소리가 어디서 커지는지', GOLD), ('강약', '크고 작게 조절하기', TEAL), ('박자', '언제 들어가고 나오는지', PINK),
            ('발음', '가사가 어떻게 들리는지', GOLD), ('숨', '어디서 어떻게 쉬는지', TEAL))
    for i, (a, b, col) in enumerate(rows):
        y = 220 + i * 160
        chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
    lines(d, W // 2, 1060, ['!이걸 다루는 게 노래 실력이에요'])
    S.append(im)

    im, d = base(5, '요리로 치면')
    put(im, 'ingredients', (80, 230, 500, 560)); put(im, 'burnt', (580, 230, 1000, 560)); d = ImageDraw.Draw(im); d.fontmode = '1'
    sh(d, (290, 590), '최고급 재료', B(44), TEAL, 'ma'); sh(d, (790, 590), '요리를 못 하면', B(44), RED, 'ma')
    card(d, (60, 720, W - 60, 1010), GOLD)
    lines(d, W // 2, 760, ['재료가 좋아도', '!요리를 해야 음식이 돼요', '~발성도 노래로 연주해야 해요'], gap=72)
    S.append(im)

    im, d = base(6, '같은 재료, 다른 노래')
    for i, (a, b1, b2, col) in enumerate((('단호한 분위기의 곡', '앞에서 또렷하게', '박을 딱딱 맞춰서', GOLD), ('잔잔한 분위기의 곡', '작게 시작해서', '천천히 키워 가며', TEAL))):
        y = 230 + i * 360
        card(d, (60, y, W - 60, y + 320), col)
        sh(d, (100, y + 30), a, B(55), col)
        lines(d, 100, y + 130, [b1, b2], anchor='la', gap=70)
    lines(d, W // 2, 1000, ['!같은 재료로도', '!곡의 분위기에 따라 다르게 불러요'], gap=66)
    S.append(im)

    im, d = base(7, '한 장 정리')
    for i, (a, b, col) in enumerate((('발성', '좋은 소리를 만드는 재료', TEAL), ('노래', '재료로 하는 연주', GOLD), ('연주', '어택 강약 박자 발음 숨', PINK), ('실력', '곡에 맞게 골라 쓰기', RED))):
        y = 240 + i * 190
        chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
    lines(d, W // 2, 1080, ['!캡처해 두고 연습할 때 꺼내 보세요'])
    S.append(im)

    S.append(cta(8, ['발성 연습하고', '꼭 노래로', '!연주까지!']))
    return save(S, 'carousel7_발성은노래의재료')

# =============== 2. 파사지오 ===============
def pas():
    CFG['T'] = 8; S = []
    im, d = base(1)
    sh(d, (W // 2, 140), '고음에서 소리가', B(77), CREAM, 'ma')
    sh(d, (W // 2, 240), '확 바뀌는 구간', B(77), GOLD, 'ma')
    keys(d, 140, 380, 800, 300)
    d.ellipse((140 + 300 - 30, 340, 140 + 600 + 10, 720), outline=RED, width=10)
    d = char(im, 0, 0, 1, x=330, scale=3, bottom=H + 260); S.append(im)

    im, d = base(2, '이름이 있어요')
    card(d, (60, 230, W - 60, 620), GOLD)
    sh(d, (W // 2, 280), '파사지오', B(88), GOLD, 'ma'); sh(d, (W // 2, 400), 'passaggio', B(55), CREAM, 'ma')
    sh(d, (W // 2, 500), "이탈리아어로 '통로'", B(44), TEAL, 'ma')
    lines(d, W // 2, 720, ['흉성과 두성의', '!비율이 바뀌는 구간이에요'], gap=72)
    d = face(im, (420, 1010), 0, 3); S.append(im)

    im, d = base(3, '어디쯤일까?')
    keys(d, 120, 260, 840, 340, oct_=True)
    lines(d, W // 2, 700, ['!보통 파(F4) ~ 라(A4) 근처', '말하는 음역보다 조금 위,', '흉성만으로 버거워지는 자리', '~사람마다 조금씩 달라요'], gap=72)
    S.append(im)

    im, d = base(4, '이렇게 넘으면 뒤집혀요')
    card(d, (60, 220, W - 60, 720), RED)
    axes(d, 140, 280, 960, 640, '두성 비율', '높은 음')
    curve(d, [(150, 620), (560, 620), (600, 620), (600, 340), (950, 340)], RED)
    sh(d, (625, 372), '여기서 갑자기!', B(44), RED)
    lines(d, W // 2, 790, ['흉성으로 끝까지 버티다', '한계에서 한 번에 놓으면', '!비율이 확 뒤집혀요 (삑사리)'], gap=72)
    S.append(im)

    im, d = base(5, '잘 부르는 사람은')
    card(d, (60, 220, W - 60, 720), TEAL)
    axes(d, 140, 280, 960, 640, '두성 비율', '높은 음')
    curve(d, [(150 + i * 20, 620 - 280 / (1 + math.exp(-(i * 20 - 400) / 90))) for i in range(41)], TEAL)
    lines(d, W // 2, 790, ['그 전부터', '두성을 조금씩 섞어 가요', '~그래서 넘어가는 티가 안 나요'], gap=72)
    S.append(im)

    im, d = base(6, '그래서 목표는')
    card(d, (60, 260, W - 60, 640), GOLD)
    lines(d, W // 2, 310, ['매끄러운 전환이 아니라', '', '!처음부터 끝까지', '!하나의 목소리'], size=55, gap=74)
    d = char(im, 0, 0, 1, x=330, scale=3, bottom=H + 260); S.append(im)

    im, d = base(7, '한 장 정리')
    for i, (a, b, col) in enumerate((('이름', "파사지오 = '통로'", GOLD), ('자리', '보통 파(F4)~라(A4) 근처', TEAL), ('원인', '한 번에 넘기면 뒤집힘', RED), ('목표', '처음부터 하나의 목소리', PINK))):
        y = 240 + i * 190
        chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
    lines(d, W // 2, 1080, ['!캡처해 두고 연습할 때 꺼내 보세요'])
    S.append(im)

    S.append(cta(8, ['파에서 라 근처,', '한 번에 말고', '!조금씩 섞어 가기']))
    return save(S, 'carousel8_파사지오')

# =============== 3. 아포지오 ===============
def app():
    CFG['T'] = 8; S = []
    im, d = base(1)
    sh(d, (W // 2, 140), '숨 많이 마시면', B(77), CREAM, 'ma')
    sh(d, (W // 2, 240), '노래 잘 될까?', B(77), GOLD, 'ma')
    gauge(d, 160, 400, 760, 90, 1.0, TEAL, TEAL, '숨의 양', 'MAX')
    d = char(im, 0, 0, 1, x=330, scale=3, bottom=H + 210); S.append(im)

    im, d = base(2, '양보다 중요한 건')
    card(d, (60, 260, W - 60, 620), GOLD)
    lines(d, W // 2, 330, ['많이 마시는 것보다', '', '!버티는 거예요'], size=66, gap=86)
    d = face(im, (420, 1000), 0, 3); S.append(im)

    im, d = base(3, '그걸 이렇게 불러요')
    card(d, (60, 230, W - 60, 620), TEAL)
    sh(d, (W // 2, 280), '아포지오', B(88), TEAL, 'ma'); sh(d, (W // 2, 400), 'appoggio', B(55), CREAM, 'ma')
    sh(d, (W // 2, 500), "'기대다, 지지하다, 버티다'", B(44), GOLD, 'ma')
    lines(d, W // 2, 720, ['호흡에 기대서', '!소리를 지지한다는 뜻이에요'], gap=72)
    S.append(im)

    im, d = base(4, '어떻게 하냐면')
    card(d, (60, 230, W - 60, 900), GOLD)
    lines(d, W // 2, 280, ['숨을 들이마시면', '몸이 넓어지죠', '', '!그 넓어진 자세를', '!노래하는 동안 그대로', '', '~유지하는 거예요'], gap=80)
    S.append(im)

    im, d = base(5, '세게 밀기 vs 기대서 버티기')
    for k, (y0, title, col) in enumerate(((220, '세게 밀면', RED), (650, '기대서 버티면', TEAL))):
        card(d, (60, y0, W - 60, y0 + 400), col)
        sh(d, (100, y0 + 24), title, B(55), col)
        axes(d, 140, y0 + 130, 960, y0 + 350, '호흡 압력', '시간')
    curve(d, [(150 + i * 20, 550 - 200 * (math.exp(-((i - 6) / 4) ** 2) + 0.25 * (1 - i / 40))) for i in range(41)], RED)
    curve(d, [(150 + i * 20, 980 - (150 if i > 3 else 150 * i / 3)) for i in range(41)], TEAL)
    sh(d, (960, 250), '흔들려요', B(44), RED, 'ra'); sh(d, (960, 680), '일정해요', B(44), TEAL, 'ra')
    S.append(im)

    im, d = base(6, '버티면 좋아지는 것')
    for i, (a, b, col) in enumerate((('진동', '성대가 안정적으로 떨려요', TEAL), ('긴장', '목을 조이는 힘이 줄어요', GOLD), ('레가토', '소리가 끊김 없이 이어져요', PINK))):
        y = 240 + i * 230
        card(d, (60, y, W - 60, y + 200), col)
        chip(d, 100, y + 64, a, col, 210); sh(d, (340, y + 78), b, B(44), CREAM)
    lines(d, W // 2, 1000, ['!세게 미는 게 아니라', '!기대서 버티는 것'], gap=66)
    S.append(im)

    im, d = base(7, '한 장 정리')
    for i, (a, b, col) in enumerate((('뜻', "'기대다, 지지하다'", TEAL), ('방법', '들숨 자세를 그대로 유지', GOLD), ('핵심', '압력을 일정하게', PINK), ('주의', '세게 밀지 않기', RED))):
        y = 240 + i * 190
        chip(d, 70, y, a, col, 170); sh(d, (270, y + 13), b, B(44), CREAM)
    lines(d, W // 2, 1080, ['!캡처해 두고 연습할 때 꺼내 보세요'])
    S.append(im)

    S.append(cta(8, ['숨은 많이보다', '기대서', '!버티기!']))
    return save(S, 'carousel9_아포지오')

if __name__ == '__main__':
    for f in sys.argv[1:] or ['mat', 'pas', 'app']: print(globals()[f]())
