"""보컬 개념 정리 카드뉴스 01~03 — 1080x1440(3:4, 인스타 최대 규격). 릴스 장면을 그림으로 재사용 + 설명 보강."""
import sys, os
sys.path.insert(0, '/home/claude/pix/sig'); sys.path.insert(0, '/home/claude/pix/alt')
import kit
from kit import DH, character
from PIL import Image, ImageDraw
import passaggio_v2 as P, redesign as R
W, H = 1080, 1350
BG = (28, 32, 40); BAND = (12, 14, 18); WHITE = (246, 247, 249); GRAY = (170, 178, 190); DIM = (110, 118, 130)
YEL, RED, GRN = (255, 214, 120), (236, 84, 76), (110, 214, 140)
def _nohead(*a, **k): pass
for m in (P, R): m.headline = _nohead; m.footer = _nohead

def fit(d, t, size, maxw):
    while size > 40 and d.textlength(t, font=DH(size)) > maxw: size -= 2
    return DH(size)

def frame(fn, lt): return fn(lt, 10, lt).convert('RGB')

def visual(img, crop=(0, 400, 1080, 1920), scale=0.5, y=36):
    src = img.crop(crop); src = src.resize((int(src.width * scale), int(src.height * scale)), Image.LANCZOS)
    c = P.BG0.crop((0, 0, W, H)).copy()
    m = Image.new('L', src.size, 0); ImageDraw.Draw(m).rectangle((50, 50, src.width - 50, src.height - 50), fill=255)
    from PIL import ImageFilter; m = m.filter(ImageFilter.GaussianBlur(28))
    c.paste(src, ((W - src.width) // 2, y), m); return c

def band(c, l1, l2, col, sub, idx, n, top=770):
    g = Image.linear_gradient('L').resize((W, 140))
    c.paste(Image.new('RGB', (W, 140), BAND), (0, top), g); c.paste(BAND, (0, top + 140, W, H))
    d = ImageDraw.Draw(c)
    y = top + 150
    d.text((70, y), l1, font=fit(d, l1, 82, W - 140), fill=WHITE)
    if l2: d.text((70, y + 100), l2, font=fit(d, l2, 92, W - 140), fill=col); y += 100
    y += 128
    for s in sub: d.text((70, y), s, font=fit(d, s, 44, W - 140), fill=GRAY); y += 58
    meta(c, idx, n)
    return c

def meta(c, idx, n, force=False):
    if not force: return
    d = ImageDraw.Draw(c)
    d.text((W - 50, 36), f'{idx:02d} / {n:02d}', font=DH(38), fill=DIM, anchor='ra')
    d.text((70, H - 62), '@yegam2020', font=DH(34), fill=DIM)
    for k in range(n):
        x = W // 2 - (n - 1) * 14 + k * 28
        d.ellipse((x - 6, H - 50, x + 6, H - 38), fill=WHITE if k == idx - 1 else (80, 86, 98))

def cover(fn, lt, no, l1, l2, col, sub, n, crop=(0, 400, 1080, 1500), scale=0.62, char=False):
    c = visual(frame(fn, lt), crop, scale, 150)
    if char: ch, _ = character(10, 0.3, False, 2); ch = ch.resize((int(ch.width * 0.8), int(ch.height * 0.8)), Image.LANCZOS); c.paste(ch.convert('RGB'), (W - ch.width - 10, 880 - ch.height + 30), ch)
    g = Image.linear_gradient('L').resize((W, 120))
    c.paste(Image.new('RGB', (W, 120), BAND), (0, 760), g); c.paste(BAND, (0, 880, W, H))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((70, 50, 420, 122), radius=14, fill=YEL)
    d.text((245, 86), f'보컬 개념 정리 {no}', font=DH(44), fill=(20, 22, 26), anchor='mm')
    d.text((70, 900), l1, font=fit(d, l1, 128, W - 140), fill=WHITE)
    d.text((70, 1050), l2, font=fit(d, l2, 136, W - 140), fill=col)
    d.text((70, 1225), sub, font=fit(d, sub, 50, W - 140), fill=GRAY)
    meta(c, 1, n); return c

def card_slide(fn, idx, n):
    img = frame(fn, 3.0).crop((0, 230, 1080, 1920)); img = img.resize((int(1080 * 0.75), int(1690 * 0.75)), Image.LANCZOS)
    c = P.BG0.crop((0, 0, W, H)).copy(); c.paste(img, ((W - img.width) // 2, 86))
    meta(c, idx, n); return c

def remember_slide(fn, idx, n):
    img = frame(fn, 2.0).crop((0, 300, 1080, 1920)).resize((int(1080 * 0.8), int(1620 * 0.8)), Image.LANCZOS)
    c = P.BG0.crop((0, 0, W, H)).copy(); c.paste(img, ((W - img.width) // 2, 20)); meta(c, idx, n); return c

def text_slide(idx, n, title, rows, foot=None, title_col=YEL):
    c = P.BG0.crop((0, 0, W, H)).copy(); d = ImageDraw.Draw(c)
    d.text((70, 150), title, font=fit(d, title, 84, W - 140), fill=title_col)
    y = 300
    for a, b in rows:
        d.rounded_rectangle((70, y, W - 70, y + 120), radius=18, fill=(44, 52, 66))
        d.text((110, y + 60), a, font=DH(54), fill=WHITE, anchor='lm')
        d.text((W - 110, y + 60), b, font=fit(d, b, 50, 600), fill=(214, 220, 230), anchor='rm')
        y += 128
    if foot: d.text((W // 2, y + 40), foot, font=fit(d, foot, 50, W - 160), fill=WHITE, anchor='ma')
    ch, _ = character(10, 0.3, False, 2); ch = ch.resize((int(ch.width * 0.72), int(ch.height * 0.72)), Image.LANCZOS)
    c.paste(ch.convert('RGB'), (W - ch.width + 20, H - ch.height - 10), ch)
    meta(c, idx, n); return c


from PIL import ImageFont
def BHS(n): return ImageFont.truetype('/home/claude/fonts2/gf/ofl/blackhansans/BlackHanSans-Regular.ttf', n)
def fitb(d, t, size, maxw):
    while size > 50 and d.textlength(t, font=BHS(size)) > maxw: size -= 2
    return BHS(size)

def cover2(fn, lt, no, topic, l1, l2, l3, n, crop=(0, 400, 1080, 1500), scale=0.5, char=False):
    """강한 표지: 흰 줄 + 노란 띠 줄 + 아주 큰 빨간 줄"""
    c = visual(frame(fn, lt), crop, scale * 0.85, 50)
    if char: ch, _ = character(10, 0.3, False, 2); ch = ch.resize((int(ch.width * 0.62), int(ch.height * 0.62)), Image.LANCZOS); c.paste(ch.convert('RGB'), (W - ch.width - 30, 480 - ch.height + 20), ch)
    g = Image.linear_gradient('L').resize((W, 90))
    c.paste(Image.new('RGB', (W, 90), BAND), (0, 420), g); c.paste(BAND, (0, 510, W, H))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((60, 40, 420, 110), radius=14, fill=YEL)
    d.text((240, 75), f'보컬 개념 정리 {no}', font=DH(42), fill=(20, 22, 26), anchor='mm')
    x = 60; mw = W - 120
    f1 = fitb(d, l1, 118, mw); d.text((x, 530), l1, font=f1, fill=WHITE)
    f2 = fitb(d, l2, 150, mw - 40); tw = d.textlength(l2, font=f2)
    d.rectangle((x - 10, 685, x + tw + 30, 685 + 172), fill=YEL)
    d.text((x + 10, 698), l2, font=f2, fill=(16, 16, 18))
    f3 = fitb(d, l3, 250, mw); d.text((x - 4, 880), l3, font=f3, fill=(255, 72, 60), stroke_width=4, stroke_fill=(40, 6, 4))
    d.text((x, 1190), topic, font=DH(46), fill=GRAY)
    meta(c, 1, n); return c

import cta as _CTA
def cta_slide():
    c = P.BG0.crop((0, 0, W, H)).copy()
    _CTA.draw_cta(c, 190)
    ch, _ = character(10, 0.3, False, 2); ch = ch.resize((int(ch.width * 0.6), int(ch.height * 0.6)), Image.LANCZOS)
    c.paste(ch.convert('RGB'), (W - ch.width - 10, H - ch.height - 10), ch)
    return c

OUT = '/home/claude/out/카드뉴스_4대5'

def save(name, slides):
    os.makedirs(f'{OUT}/{name}', exist_ok=True)
    import glob as _g
    for f in _g.glob(f'{OUT}/{name}/*.png'): os.remove(f)
    for i, s in enumerate(slides, 1):
        meta(s, i, len(slides), force=True); s.save(f'{OUT}/{name}/{i:02d}.png')

# ---------- 01 발성 ----------
def c01():
    S = R.EPS['mat'][0]; f = {fn.__name__: (d, fn) for d, fn in S if hasattr(fn, '__name__')}
    n = 9; L = []
    L.append(cover2(R.m1, 2.5, '01', '발성 편, 발성 연습만 하면 노래가 늘까?', '발성만 연습하면', '노래가 는다는 건', '착각이에요', n, crop=(0, 380, 1080, 1250), scale=0.56, char=True))
    L.append(band(visual(frame(R.mis, 3.0)), '많은 분들이', '발성 = 노래라고 생각해요', RED,
                  ['발성은 소리를 내는 모든 행위예요.', '그래서 노래의 재료 중 하나일 뿐이에요.'], 2, n))
    L.append(band(visual(frame(R.n2, 3.0)), '노래에 들어가는', '재료는 이렇게 많아요', YEL,
                  ['발성 말고도 발음, 어택, 볼륨, 박자, 숨...', '노래는 여러 재료가 함께 들어가야 완성돼요.'], 4, n))
    L.append(text_slide(5, n, '재료마다 하는 일이 달라요',
                        [('발성', '소리를 만드는 것'), ('발음', '가사를 또렷하게 전달'), ('어택', '소리를 시작하는 순간'),
                         ('볼륨', '소리의 크기 조절'), ('박자', '정확한 타이밍')]))
    L.append(band(visual(frame(R.n3, 3.5)), '이 재료들로', '만들어내는 게 노래예요', GRN,
                  ['재료를 어떻게 섞고 조절하느냐에 따라', '같은 곡도 전혀 다른 노래가 돼요.'], 6, n))
    card = [fn for d, fn in S][4]; rem = [fn for d, fn in S][5]
    L.append(card_slide(card, 8, n)); L.append(remember_slide(rem, 9, n)); L.append(cta_slide())
    save('01_발성과노래', L)

# ---------- 02 파사지오 ----------
def c02():
    S = P.SC; n = 9; L = []
    L.append(cover2(P.s1, 2.0, '02', '파사지오 편, 고음 삑사리가 나는 구간', '고음 올라갈 때', '다들 하는 실수', '1위', n, crop=(0, 380, 1080, 1500), scale=0.46))
    L.append(band(visual(frame(P.s3, 3.0)), '보통 파(F4)~라(A4)', '이 근처에서 뒤집혀요', YEL,
                  ['정확한 위치는 사람마다 조금씩 달라요.', '내 목소리가 뒤집히는 음을 먼저 찾아보세요.'], 2, n))
    L.append(band(visual(frame(P.s2, 3.0)), '그 구간의 이름은', '파사지오 (passaggio)', YEL,
                  ["이탈리아어로 '통로, 넘어가는 길'이라는 뜻이에요.", '목소리가 다른 쪽으로 넘어가는 길목이죠.'], 3, n))
    L.append(text_slide(4, n, '흉성과 두성, 비율이 바뀌어요',
                        [('낮은 음', '흉성 비율이 많아요'), ('파사지오', '비율이 바뀌는 구간'), ('높은 음', '두성 비율이 많아요')],
                        '이 비율을 어떻게 바꾸느냐가 핵심이에요'))
    bad, good = S[3][1], S[4][1]
    L.append(band(visual(frame(bad, 3.0)), '흉성으로 끝까지 버티면', '한 번에 뒤집혀요', RED,
                  ['낮은 소리 그대로 밀고 올라가다', '버틸 수 없는 지점에서 확 바뀌는 게 삑사리예요.'], 5, n))
    L.append(band(visual(frame(good, 4.2)), '미리 조금씩 섞으면', '하나로 이어져요', GRN,
                  ['뒤집히는 음 전부터 두성 비율을 조금씩 늘리면', '넘어가는 순간이 티 나지 않아요.'], 6, n))
    L.append(card_slide(S[-1][1], 8, n)); L.append(remember_slide(R.remember('한 번에 말고, 미리 섞기!'), 9, n)); L.append(cta_slide())
    save('02_파사지오', L)

# ---------- 03 아포지오 ----------
def c03():
    S = R.EPS['app'][0]; n = 9; L = []
    L.append(cover2(S[4][1], 3.5, '03', '아포지오 편, 숨의 양보다 중요한 것', '숨이 부족해서', '흔들리는 게', '아니에요', n, crop=(0, 560, 1080, 1500), scale=0.55))
    L.append(band(visual(frame(R.a2, 2.5)), '숨을 많이 마시는 것보다', '버티는 게 중요해요', YEL,
                  ['마신 숨을 노래하는 동안', '어떻게 쓰느냐가 더 중요해요.'], 3, n))
    L.append(band(visual(frame(R.a3, 3.0)), '그걸 이렇게 불러요', '아포지오 (appoggio)', YEL,
                  ["이탈리아어로 '기대다, 지지하다'라는 뜻이에요.", '숨에 기대서 소리를 받쳐 주는 거예요.'], 4, n))
    L.append(band(visual(frame(R.a4, 3.5)), '들숨 때 넓어진 자세를', '노래하는 동안 그대로', GRN,
                  ['숨을 마시면 갈비뼈 주변이 넓어져요.', '노래하는 동안 그 넓이를 쉽게 무너뜨리지 않는 거예요.'], 5, n))
    L.append(band(visual(frame(S[4][1], 4.0)), '숨을 세게 밀면', '소리가 흔들려요', RED,
                  ['한 번에 숨을 밀어내면 압력이 들쭉날쭉해지고', '소리도 같이 흔들려요.'], 6, n))
    L.append(band(visual(frame(S[5][1], 4.0)), '기대서 버티면', '소리가 안정돼요', GRN,
                  ['압력이 고르게 유지되니까', '소리도 고르게 이어져요.'], 7, n))
    L.append(card_slide(S[6][1], 8, n)); L.append(remember_slide(S[7][1], 9, n)); L.append(cta_slide())
    save('03_아포지오', L)

def c04():
    S = R.EPS['hi'][0]; n = 9; L = []
    L.append(cover2(R.h1, 2.5, '04', '고음과 노래 편, 고음은 되는데 노래가 별로라면', '고음 잘하는 사람 vs', '노래 잘하는 사람', '결정적 차이', n, crop=(0, 380, 1080, 1250), scale=0.56, char=True))
    L.append(band(visual(frame(R.h1, 2.5)), '고음은 잘 올라가는데', '노래는 별로라는 말', RED,
                  ['고음이 되면 노래도 잘하는 거라고', '생각하기 쉬워요.'], 2, n))
    L.append(band(visual(frame(R.h2, 2.5)), '고음은', '발성이에요', YEL,
                  ['높은 음을 내는 것도 소리를 내는 행위,', '그래서 노래의 재료 중 하나일 뿐이에요.'], 3, n))
    L.append(text_slide(4, n, '노래 잘하는 사람은 이걸 연주해요',
                        [('발음', '가사를 선명하게'), ('어택', '어디서 커지는지'), ('볼륨', '필요한 만큼만'),
                         ('박자', '멜로디 위에 정확히'), ('숨 자리', '원곡 그대로')]))
    L.append(band(visual(frame(R.h4, 3.0)), '볼륨은', '최대의 70%만', GRN,
                  ['최대 볼륨은 연습으로 키우되,', '실제 노래에서는 그 70% 정도만 써요.'], 5, n))
    L.append(band(visual(frame(R.h5, 3.0)), '가사는 선명하게', '박자 위에 얹기', GRN,
                  ['발음을 또렷하게 다듬고,', '그 발음을 박자와 멜로디에 얹어서 불러요.'], 6, n))
    L.append(card_slide(S[5][1], 7, n)); L.append(remember_slide(S[6][1], 8, n)); L.append(cta_slide())
    save('04_고음과노래', L)

import sys as _s
def c05():
    S = R.EPS['music'][0]; n = 8; L = []
    L.append(cover2(R.e1, 2.5, '05', '노래와 음악 편, 소리 크기보다 중요한 것', '언제까지', '소리만 빽빽', '지를 거예요?', n, crop=(0, 380, 1080, 1250), scale=0.56, char=True))
    L.append(band(visual(frame(R.e2, 2.5)), '노래는 몸을 쓰는 일,', '운동과 비슷해요', YEL,
                  ['몸을 쓰는 일이라', '꾸준히 연습해야 늘어요.'], 2, n))
    L.append(band(visual(frame(R.e3, 2.5)), '하지만 노래는', '음악에 속해 있어요', GRN,
                  ['음악에는 지켜야 할 약속이 있어요.', '소리만 크게 낸다고 노래가 되진 않아요.'], 3, n))
    L.append(text_slide(4, n, '노래가 지켜야 할 세 가지',
                        [('음', '정확한 높이로'), ('리듬', '정확한 자리에'), ('가사', '발음까지 정확하게')]))
    L.append(band(visual(frame(R.e6, 3.6)), '소리 크기보다', '정확함이 먼저예요', GRN,
                  ['소리만 지르면 음이 흔들리고, 박자가 밀리고,', '가사가 뭉개져요.'], 5, n))
    L.append(card_slide(S[6][1], 6, n)); L.append(remember_slide(S[7][1], 7, n)); L.append(cta_slide())
    save('05_소리와음악', L)

for f in (c01, c02, c03, c04, c05): f()
print('ok')
