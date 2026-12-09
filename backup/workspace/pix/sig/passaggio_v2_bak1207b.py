"""파사지오 v2: 한 화면 = 메시지 하나. 캐릭터가 음 계단을 올라가며 직접 보여줌. 1080x1920 30fps."""
import sys, math, os
sys.path.insert(0, '/home/claude/pix/alt')
from kit import *
import soundfile as sf

BGc = (30, 38, 52); STEP = (58, 70, 88); STEP_HI = (86, 64, 70); TXT = (255, 255, 255)
CHEST = (240, 178, 64); HEAD = (96, 196, 224); RED_ = (236, 76, 70); GREEN = (96, 210, 130)
NOTES = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5']; NAME = ['도', '레', '미', '파', '솔', '라', '시', '도']
SX0, SW, SBASE, SRISE = 60, 120, 1440, 96
def step_top(i): return SBASE - i * SRISE

def _bg():
    im = Image.new('RGB', (W, H), BGc); d = ImageDraw.Draw(im)
    for y in range(0, H, 32):
        for x in range((y // 32) % 2 * 16, W, 64): d.rectangle((x, y, x + 3, y + 3), fill=(38, 48, 64))
    return im
BG0 = _bg()

def headline(d, l1, l2=None, c2=GOLD, size=104, y=230):
    d.text((W // 2, y), l1, font=DH(size), fill=TXT, anchor='ma', stroke_width=5, stroke_fill=(0, 0, 0))
    if l2: d.text((W // 2, y + size + 24), l2, font=DH(int(size * 1.08)), fill=c2, anchor='ma', stroke_width=5, stroke_fill=(0, 0, 0))

def stairs(d, zone=False, lit=None):
    for i in range(8):
        x0 = SX0 + i * SW; y0 = step_top(i)
        inz = zone and 3 <= i <= 5
        d.rectangle((x0, y0, x0 + SW - 6, SBASE + 100), fill=STEP_HI if inz else STEP)
        d.rectangle((x0, y0, x0 + SW - 6, y0 + 10), fill=(255, 214, 120) if lit == i else (RED_ if inz else (110, 126, 150)))
        d.text((x0 + SW / 2 - 3, y0 + 24), NAME[i], font=DH(48), fill=TXT if not inz else (255, 190, 186), anchor='ma')
    if zone:
        x0, x1 = SX0 + 3 * SW, SX0 + 6 * SW - 6
        d.rounded_rectangle((x0, step_top(5) - 330, x1, step_top(5) - 262), radius=14, fill=RED_)
        d.text(((x0 + x1) / 2, step_top(5) - 322), '파 ~ 라', font=DH(50), fill=TXT, anchor='ma')

def ratio_row(d, ratios, upto=8, y=1625):
    """각 계단 아래 목소리 비율 칸: 왼쪽 금색=흉성, 오른쪽 하늘색=두성"""
    d.text((SX0, y - 52), '목소리 비율', font=DH(40), fill=(200, 210, 224))
    for i in range(min(upto, 8)):
        x0 = SX0 + i * SW; r = ratios[i]
        d.rectangle((x0, y, x0 + SW - 6, y + 70), fill=HEAD)
        d.rectangle((x0, y, x0 + (SW - 6) * r, y + 70), fill=CHEST)
    d.text((SX0, y + 86), '■ 흉성', font=DH(40), fill=CHEST); d.text((SX0 + 200, y + 86), '■ 두성', font=DH(40), fill=HEAD)

def put_char(im, fi, T, i_float, scale=1, talking=False):
    ch, bob = character(fi, T, talking, scale)
    i0 = int(math.floor(i_float)); f = i_float - i0
    x = SX0 + (i0 + f) * SW + SW / 2 - ch.width / 2
    y_top = step_top(min(7, i0)) * (1 - f) + step_top(min(7, i0 + 1)) * f
    hop = -40 * math.sin(math.pi * f) if f > 0 else 0
    im.paste(ch, (int(x), int(y_top - ch.height + 8 + hop + bob)), ch)
    return x + ch.width / 2, y_top - ch.height

def burst(d, cx, cy, t):
    if t <= 0 or t > 1.4: return
    s = 1 + 0.4 * (1 - ease(t / 0.15))
    pts = []
    for k in range(16):
        r = (110 if k % 2 == 0 else 55) * s; a = k * math.pi / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=RED_, outline=(255, 255, 255))
    d.text((cx, cy - 34), '삑!', font=DH(64), fill=TXT, anchor='ma')

def footer(d):
    d.text((W // 2, 1790), '보컬 트레이너 김준성  @yegam2020', font=DH(40), fill=(170, 180, 196), anchor='ma')

CLIMB = 0.42   # 한 계단 시간
HOOKSTEP = 0.3

# ---------- 장면 ----------
def s1(lt, fi, T):   # 후킹: 올라가다 라에서 삑
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '고음만 올라가면', '목소리가 뒤집히는 이유')
    pos = min(5, 2 + lt / HOOKSTEP)          # 미에서 출발해 1초 안에 '삑'
    stairs(d, lit=int(pos) if lt < 3 * HOOKSTEP + 0.3 else None)
    cx, cy = put_char(im, fi, T, pos); d = ImageDraw.Draw(im)
    burst(d, cx + 70, cy + 20, lt - 3 * HOOKSTEP)
    footer(d); return im

def s2(lt, fi, T):   # 이름
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '그 구간의 이름은', '파사지오', size=110)
    stairs(d, zone=lt > 0.6)
    put_char(im, fi, T, 5); d = ImageDraw.Draw(im)
    if lt > 1.4: d.text((W // 2, 1600), "이탈리아어로 '통로'", font=DH(60), fill=(200, 210, 224), anchor='ma')
    footer(d); return im

def s3(lt, fi, T):   # 범위
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '보통 파(F4)~라(A4)', '흉성과 두성이 바뀌는 곳', c2=TXT, size=88)
    stairs(d, zone=True)
    put_char(im, fi, T, 4); d = ImageDraw.Draw(im)
    if lt > 1.2: d.text((W // 2, 1600), '사람마다 조금씩 달라요', font=DH(56), fill=(200, 210, 224), anchor='ma')
    footer(d); return im

BAD = [1, 1, 1, 1, 1, 0.05, 0.05, 0.05]
GOOD = [1, 0.9, 0.78, 0.62, 0.48, 0.34, 0.22, 0.12]
def climb_scene(ratios, title, bad):
    def f(lt, fi, T):
        im = BG0.copy(); d = ImageDraw.Draw(im)
        headline(d, title[0], title[1], c2=RED_ if bad else GREEN)
        t = lt - 0.5; pos = max(0, min(7, t / CLIMB))
        stairs(d, zone=True, lit=int(pos) if 0 <= t < 7 * CLIMB + 0.3 else None)
        cx, cy = put_char(im, fi, T, pos); d = ImageDraw.Draw(im)
        ratio_row(d, ratios, int(pos) + 1 if t >= 0 else 0)
        if bad: burst(d, cx + 110, cy + 40, t - 5 * CLIMB)
        footer(d); return im
    return f

def s6(lt, fi, T):
    im = BG0.copy(); d = ImageDraw.Draw(im)
    headline(d, '목표는 전환이 아니라', '하나의 목소리', c2=GREEN, size=96, y=300)
    ch, bob = character(fi, T, False, 3)
    im.paste(ch, ((W - ch.width) // 2, H - ch.height + 60 + bob), ch); d = ImageDraw.Draw(im)
    if lt > 0.8:
        d.rounded_rectangle((120, 700, W - 120, 860), radius=24, fill=(255, 255, 255))
        d.text((W // 2, 722), '저장해 두고', font=DH(56), fill=(20, 22, 26), anchor='ma')
        d.text((W // 2, 790), '연습할 때 꺼내 보세요', font=DH(56), fill=(200, 120, 20), anchor='ma')
    return im

SC = [(3.0, s1), (3.6, s2), (3.8, s3), (5.4, climb_scene(BAD, ('흉성으로 끝까지 버티면', '한 번에 뒤집혀요'), True)),
      (5.4, climb_scene(GOOD, ('미리 조금씩 섞으면', '하나로 이어져요'), False)), (4.0, s6)]

def build_audio(total):
    out = np.zeros(int((total + 1) * SR))
    loop, sr = sf.read('/home/claude/out/시그니처리프/루프/루프1_잔잔한피아노_루프.wav')
    loop = loop.mean(axis=1) if loop.ndim > 1 else loop
    reps = int(np.ceil(len(out) / len(loop))); bed = np.tile(loop, reps)[:len(out)] * 0.0  # BGM 없음 (선생님 결정)
    def put(t, name, g):
        a, _ = sf.read(f'/home/claude/pix/sig/pno_{name}.wav'); a = a.mean(axis=1) if a.ndim > 1 else a
        i = int(t * SR); out[i:i + len(a)] += a[:len(out) - i] * g
    st = np.cumsum([0] + [s[0] for s in SC])
    for k in range(2, 6): put(st[0] + (k - 2) * HOOKSTEP, NOTES[k] if k < 5 else 'cluster', 0.5)
    for k in range(8): put(st[3] + 0.5 + k * CLIMB, NOTES[k] if k != 5 else 'cluster', 0.45)
    for k in range(8): put(st[4] + 0.5 + k * CLIMB, NOTES[k], 0.45)
    for s in st[1:-1]: i = int(s * SR); sw = sfx_swipe(); out[i:i + len(sw)] += sw * 0.06
    mixd = out + bed
    return mixd * 0.6

# ---------- 마무리: 보컬 개념 정리 카드 (교과서 정의 상자 느낌) ----------
CARD = (248, 244, 232); INKC = (30, 34, 44); REDC = (200, 52, 44); BLUEC = (40, 96, 170)
def concept_card(no, term, sub, defs, core):
    def f(lt, fi, T):
        im = BG0.copy(); d = ImageDraw.Draw(im)
        e = ease(min(1, lt / 0.4)); y0 = int(260 + (1 - e) * 80)
        hh = 470 + len(defs) * 82 + 100 + 96 * len(core) + 30 + 50
        d.rounded_rectangle((60, y0, W - 60, y0 + hh), radius=18, fill=CARD)
        d.rectangle((60, y0, W - 60, y0 + 110), fill=INKC)
        d.text((100, y0 + 26), '보컬 개념 정리', font=DH(56), fill=(255, 255, 255))
        d.text((W - 100, y0 + 26), no, font=DH(56), fill=(255, 210, 110), anchor='ra')
        d.text((100, y0 + 160), term, font=DH(104), fill=INKC)
        if sub: d.text((104 + DH(104).getlength(term) + 24, y0 + 200), sub, font=DH(52), fill=(120, 124, 136))
        d.line((100, y0 + 300, W - 100, y0 + 300), fill=(200, 196, 184), width=4)
        if lt > 0.3:
            d.rounded_rectangle((100, y0 + 340, 230, y0 + 410), radius=10, fill=REDC)
            d.text((165, y0 + 348), '정의', font=DH(50), fill=(255, 255, 255), anchor='ma')
            for k, s in enumerate(defs): d.text((100, y0 + 440 + k * 82), s, font=DH(58), fill=INKC)
        if lt > 0.8:
            yc = y0 + 470 + len(defs) * 82
            d.rounded_rectangle((100, yc, 230, yc + 70), radius=10, fill=BLUEC)
            d.text((165, yc + 8), '핵심', font=DH(50), fill=(255, 255, 255), anchor='ma')
            d.rectangle((100, yc + 100, W - 100, yc + 100 + 96 * len(core) + 30), outline=BLUEC, width=5)
            for k, s in enumerate(core): d.text((W // 2, yc + 124 + k * 96), s, font=DH(62), fill=BLUEC, anchor='ma')
        ch, bob = character(fi, T, False, 2)
        im.paste(ch, (W - ch.width - 20, H - ch.height + 60 + bob), ch)
        return im
    return f

SC[-1] = (4.0, concept_card('02', '파사지오', 'passaggio',
                            ['흉성과 두성의 비율이 바뀌는 구간', '보통 파(F4)~라(A4) 근처', '사람마다 조금씩 다름'],
                            ['한 번에 넘기지 말고', '미리 조금씩 섞어 하나의 목소리로']))

if __name__ == '__main__':
    import redesign as _RD
    SC.append((2.6, _RD.remember('한 번에 말고, 미리 섞기!')))
    import cta as _CTA; SC.append((3.4, _CTA.cta_scene(BG0)))
    total = sum(s[0] for s in SC)
    if len(sys.argv) > 1:
        picks = [(0, 1.0), (0, 2.6), (1, 2.0), (2, 2.0), (3, 2.8), (4, 3.8), (5, 2.0)]
        sh = Image.new('RGB', (270 * len(picks), 480))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((270, 480)), (j * 270, 0))
        sh.save('/tmp/p2.png'); sys.exit()
    os.makedirs('/home/claude/out/새디자인', exist_ok=True)
    print(encode('/home/claude/out/새디자인/보컬개념정리_02_파사지오.mp4', SC, total, build_audio(total)), total)

