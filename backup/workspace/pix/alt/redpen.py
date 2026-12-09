"""샘플 1 고도화: 보컬 RPG · 빨간펜 레슨 #1 어택 타이밍 (1080x1920, 30fps)."""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt')
from kit import *

PW, PH, PX, PY = 960, 1080, 60, 240
EP = ['#1', '어택 타이밍']   # 편 번호, 제목 (다음 편에서 바꿔 씀)
PAPER = (240, 241, 236); RULE = (205, 214, 222); MARGIN = (232, 168, 168)
INK = (29, 39, 64); RED = (206, 46, 40); HL = (255, 222, 60); SOFT = (176, 182, 192)

# ---------- 캐시 ----------
def _paper():
    a = np.full((PH, PW, 3), PAPER, np.int16) + rng.integers(-5, 6, (PH, PW, 1))
    im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); d = ImageDraw.Draw(im)
    for y in range(150, PH - 20, 86): d.line((24, y, PW - 24, y), fill=RULE, width=2)
    d.line((100, 20, 100, PH - 20), fill=MARGIN, width=3)
    d.text((120, 30), '빨간펜 레슨', font=PEN(76), fill=RED)
    d.text((PW - 40, 46), f'{EP[0]} {EP[1]}', font=BAT(42), fill=INK, anchor='ra')
    return im
PAPER_IM = _paper()
SHADOW = Image.new('RGBA', (PW + 80, PH + 80), (0, 0, 0, 0))
ImageDraw.Draw(SHADOW).rounded_rectangle((40, 50, PW + 40, PH + 50), radius=10, fill=(0, 0, 0, 120))
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(18))
BG = dots_bg()

def wcols(x, n):
    hop = len(x) // n; v = np.array([np.abs(x[i * hop:(i + 1) * hop]).max() for i in range(n)]); return v / v.max()
_wc = {}
def wave_img(key, x, w, h, col):
    k = (key, w, h, col)
    if k not in _wc:
        S = 2; n = int(w / 6); c = wcols(x, n)
        im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, v in enumerate(c):
            xx = (i + 0.5) * w * S / n; a = max(3, v * h * S / 2 * 0.95)
            d.rounded_rectangle((xx - 4 * S / 2, h * S / 2 - a, xx + 4 * S / 2, h * S / 2 + a), radius=3, fill=col)
        _wc[k] = im.resize((w, h), Image.LANCZOS)
    return _wc[k]
def wave(pp, key, x, X, Y, w, h, prog):
    """X,Y = 왼쪽 위. prog 0..1 재생된 만큼 진하게"""
    base = wave_img(key, x, w, h, SOFT + (255,)); pp.paste(base, (X, Y), base)
    if prog > 0:
        ink = wave_img(key, x, w, h, INK + (255,)); cw = int(w * min(1, prog))
        if cw > 0: pp.paste(ink.crop((0, 0, cw, h)), (X, Y), ink.crop((0, 0, cw, h)))
    if 0 < prog < 1:
        d = ImageDraw.Draw(pp); px = X + w * prog; d.line((px, Y - 14, px, Y + h + 14), fill=RED, width=4)

_tc = {}
def ink_text(pp, xy, s, font, fill, t=1.0, anchor='la'):
    """손으로 쓰듯 왼쪽부터 드러나는 글씨"""
    if t <= 0: return
    k = (s, id(font), fill)
    if k not in _tc:
        bb = font.getbbox(s); im = Image.new('RGBA', (bb[2] + 10, bb[3] + 20), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 0), s, font=font, fill=fill); _tc[k] = im
    im = _tc[k]; x, y = xy
    if anchor == 'ma': x -= im.width // 2
    if anchor == 'ra': x -= im.width
    cw = int(im.width * ease(t)) if t < 1 else im.width
    if cw > 0: c = im.crop((0, 0, cw, im.height)); pp.paste(c, (int(x), int(y)), c)

def pen_sprite(d, tip, ang=55):
    a = math.radians(ang); u = (math.cos(a), -math.sin(a)); n = (-u[1], u[0])
    P = lambda s, o: (tip[0] + u[0] * s + n[0] * o, tip[1] + u[1] * s + n[1] * o)
    d.polygon([P(0, 0), P(34, -11), P(34, 11)], fill=(40, 36, 40))
    d.polygon([P(30, -14), P(200, -14), P(200, 14), P(30, 14)], fill=RED, outline=(120, 20, 20))
    d.polygon([P(200, -15), P(250, -15), P(250, 15), P(200, 15)], fill=(70, 70, 80))
    d.line((P(60, -7), P(190, -7)), fill=(240, 120, 110), width=4)

def pen_path(pp, pts, t, width=9, show_pen=True, sfx=None):
    if t <= 0: return
    d = ImageDraw.Draw(pp)
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg) * ease(t); acc = 0; e = pts[0]
    for i, s in enumerate(seg):
        if acc >= L: break
        f = min(1, (L - acc) / s); a, b = pts[i], pts[i + 1]
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        d.line((a, e), fill=RED, width=width, joint='curve')
        d.ellipse((e[0] - width / 2, e[1] - width / 2, e[0] + width / 2, e[1] + width / 2), fill=RED)
        acc += s
    if show_pen and t < 1.15: pen_sprite(d, e)

def highlight(pp, box, t):
    if t <= 0: return
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * ease(t)
    ov = Image.new('RGBA', (int(x1 - x0) + 1, int(y1 - y0)), HL + (120,)); pp.paste(ov, (int(x0), int(y0)), ov)

def ellipse_pts(cx, cy, rx, ry, n=40, start=-2.4):
    return [(cx + rx * math.cos(start + 2 * math.pi * 1.08 * i / n), cy + ry * math.sin(start + 2 * math.pi * 1.08 * i / n)) for i in range(n + 1)]

# ---------- 공통 프레임 ----------
NSC = 5
def frame(pp, idx, cap, lt, fi, T, zoom=0.04, dur=6):
    im = BG.copy(); d = ImageDraw.Draw(im)
    d.text((PX, 150), '보컬 RPG', font=DH(46), fill=GOLD)
    d.text((PX + 190, 150), '빨간펜 레슨', font=DH(46), fill=CREAM)
    for i in range(NSC):
        x = W - PX - (NSC - i) * 62
        d.rectangle((x, 168, x + 50, 178), fill=GOLD if i <= idx else (70, 82, 98))
    s = 1 + zoom * ease(lt / dur)
    if s > 1.001:
        z = pp.resize((int(PW * s), int(PH * s)), Image.BICUBIC)
        ox, oy = (z.width - PW) // 2, int((z.height - PH) * 0.35); pp = z.crop((ox, oy, ox + PW, oy + PH))
    im.paste(SHADOW, (PX - 40, PY - 40), SHADOW); im.paste(pp, (PX, PY))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 1346, W - 40, 1528), radius=22, fill=(14, 18, 26), outline=GOLD, width=5)
    d.text((W // 2, 1366), cap[0], font=DH(66), fill=GOLD, anchor='ma', stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((W // 2, 1446), cap[1], font=DH(60), fill=(255, 255, 255), anchor='ma', stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((W - 50, 1570), '보컬 트레이너 김준성', font=DH(42), fill=CREAM, anchor='ra')
    d.text((W - 50, 1622), '@yegam2020', font=DH(42), fill=GOLD, anchor='ra')
    ch, bob = character(fi, T, lt < 2.4, 2)
    im.paste(ch, (14, H - ch.height + 30 + bob), ch)
    return im

# ---------- 장면 ----------
def bumper(lt, fi, T):
    im = BG.copy(); d = ImageDraw.Draw(im)
    e = ease_back(lt / 0.45)
    cw, chh = int(800 * e), int(440 * e)
    if cw > 20:
        cx, cy = W // 2, 640
        card = PAPER_IM.crop((0, 120, 800, 560)).resize((max(1, cw), max(1, chh)))
        im.paste(SHADOW.resize((cw + 60, chh + 60)), (cx - cw // 2 - 30, cy - chh // 2 - 20), SHADOW.resize((cw + 60, chh + 60)))
        im.paste(card, (cx - cw // 2, cy - chh // 2))
        if lt > 0.45:
            c = Image.new('RGB', (800, 440)); c.paste(PAPER_IM.crop((0, 120, 800, 560)))
            dc = ImageDraw.Draw(c)
            dc.text((400, 70), '보컬 RPG', font=DH(58), fill=INK, anchor='ma')
            ink_text(c, (400, 150), '빨간펜 레슨', PEN(170), RED, (lt - 0.45) / 0.5, 'ma')
            pen_path(c, [(150, 350), (650, 342)], (lt - 0.95) / 0.45, 12)
            im.paste(c, (cx - 400, cy - 220))
    d = ImageDraw.Draw(im)
    if lt > 1.2: d.text((W // 2, 920), f'{EP[0]} {EP[1]}', font=DH(72), fill=CREAM, anchor='ma')
    pe = ease_back((lt - 0.15) / 0.5)
    ch, bob = character(fi, T, False, 3)
    im.paste(ch, ((W - ch.width) // 2, int(H - ch.height * pe) + 120 + bob), ch)
    return im

def s_hook(lt, fi, T):
    pp = PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 160), '이 두 소리,', font=BAT(106), fill=INK, anchor='ma')
    d.text((PW // 2, 300), '뭐가 달라요?', font=BAT(106), fill=INK, anchor='ma')
    for i, (x, st, D, lab) in enumerate(((TA, 0.25, DA, 'A'), (TB, 2.25, DB, 'B'))):
        y = 520 + i * 230
        d.text((50, y + 30), lab, font=PEN(100), fill=RED, anchor='ma')
        wave(pp, lab, x, 130, y, 780, 170, (lt - st) / D if lt >= st else 0)
    pen_path(pp, ellipse_pts(700, 835, 230, 125), (lt - 4.5) / 0.6)
    return frame(pp, 0, ["같은 '어' 한 글자인데", '느낌이 완전히 달라요'], lt, fi, T, 0.03, 5.2)

def single(kind):
    def f(lt, fi, T):
        pp = PAPER_IM.copy(); d = ImageDraw.Draw(pp)
        A = kind == 'A'; x, D = (TA, DA) if A else (TB, DB)
        d.text((130, 150), 'A. 앞 어택' if A else 'B. 뒤 어택', font=BAT(88), fill=INK)
        d.text((132, 262), "같은 '어', 실제 녹음", font=BATR(44), fill=(130, 136, 148))
        st = [s for s in (0.8, 3.7) if lt >= s]; prog = min(1, (lt - st[-1]) / D) if st else 0
        hb = (130, 400, 130 + 780 * 0.40, 740) if A else (130 + 780 * 0.56, 400, 130 + 780 * 0.97, 740)
        highlight(pp, hb, (lt - 2.7) / 0.6)
        wave(pp, kind + 'big', x, 130, 400, 780, 340, prog)
        if A:
            pen_path(pp, [(130, 345), (225, 368), (130, 391)], (lt - 2.3) / 0.45)
            ink_text(pp, (140, 770), '들어가자마자 크게!', PEN(96), RED, (lt - 3.1) / 0.7)
        else:
            pen_path(pp, [(905, 770), (140, 800), (905, 830)], (lt - 2.3) / 0.8)
            ink_text(pp, (420, 860), '뒤에서 차오르게', PEN(96), RED, (lt - 3.3) / 0.7)
        cap = ['A. 앞 어택', '들어가자마자 크게, 그리고 풀어줘요'] if A else ['B. 뒤 어택', '작게 들어가서 뒤에서 차올라요']
        return frame(pp, 1 if A else 2, cap, lt, fi, T, 0.05, 6.5)
    return f

def s_compare(lt, fi, T):
    pp = PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '박은 같아도', font=BAT(84), fill=INK, anchor='ma')
    for i, (x, key, st, D, lab) in enumerate(((TA, 'Ac', 0.6, DA, 'A'), (TB, 'Bc', 2.6, DB, 'B'))):
        y = 340 + i * 300
        for b, name in ((0, '1박'), (0.5, '2박'), (1, '')):
            bx = 130 + 780 * b
            for yy in range(y - 20, y + 240, 16): d.line((bx, yy, bx, yy + 8), fill=(150, 156, 168), width=3)
            if name: d.text((bx + 10, y + 214), name, font=PEN(54), fill=(120, 126, 140))
        d.text((50, y + 60), lab, font=PEN(90), fill=RED, anchor='ma')
        wave(pp, key, x, 130, y, 780, 200, (lt - st) / D if lt >= st else 0)
        c = wcols(x, 130); pk = int(np.argmax(c)) / 129; px = 130 + 780 * pk
        pen_path(pp, [(px, y - 70), (px, y - 6)], (lt - (1.9 if i == 0 else 4.4)) / 0.3, 8)
        pen_path(pp, [(px - 18, y - 30), (px, y - 6), (px + 18, y - 30)], (lt - (2.15 if i == 0 else 4.65)) / 0.25, 8, False)
    ink_text(pp, (PW // 2, 950), '커지는 자리가 달라요', PEN(100), RED, (lt - 4.9) / 0.7, 'ma')
    return frame(pp, 3, ['박은 같아도 커지는 자리가 달라요', '이 차이가 노래의 표정이 돼요'], lt, fi, T, 0.03, 6.5)

def s_lyric(lt, fi, T):
    pp = PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((130, 170), '단호하게 말하는 가사', font=BAT(70), fill=INK)
    pen_path(pp, [(30, 188), (88, 212), (30, 236)], (lt - 0.3) / 0.4)
    ink_text(pp, (140, 280), '여기선 앞 어택', PEN(88), RED, (lt - 0.8) / 0.6)
    if lt > 1.7:
        d.text((130, 470), '아련하게 남기는 가사', font=BAT(70), fill=INK)
        pen_path(pp, [(880, 568), (140, 594), (880, 620)], (lt - 1.9) / 0.8)
        ink_text(pp, (140, 640), '여기선 뒤 어택', PEN(88), RED, (lt - 2.8) / 0.6)
    highlight(pp, (150, 850, 810, 960), (lt - 3.7) / 0.6)
    if lt > 3.7: d.text((PW // 2, 862), '정답은 곡이 정해요', font=BAT(76), fill=INK, anchor='ma')
    return frame(pp, 4, ['가사의 뜻에 맞춰 골라요', '원곡 가수는 어디서 키울까요?'], lt, fi, T, 0.03, 6.5)

def endcard(lt, fi, T):
    im = BG.copy(); d = ImageDraw.Draw(im)
    d.text((W // 2, 260), f'빨간펜 레슨 {EP[0]}', font=DH(70), fill=GOLD, anchor='ma')
    d.text((W // 2, 350), EP[1], font=DH(110), fill=CREAM, anchor='ma')
    e = ease_back(lt / 0.4)
    if e > 0.05:
        bw, bh = int(760 * e), int(300 * e); x0, y0 = (W - bw) // 2, 600
        bubble(d, (x0, y0, x0 + bw, y0 + bh), (W // 2 - 40, y0 + bh + 70))
        if lt > 0.4:
            d.text((W // 2, y0 + 60), '저장해 두고', font=DH(76), fill=(20, 20, 24), anchor='ma')
            d.text((W // 2, y0 + 160), '연습할 때 꺼내 보세요', font=DH(76), fill=(196, 120, 20), anchor='ma')
    ch, bob = character(fi, T, lt < 2.0, 3)
    im.paste(ch, ((W - ch.width) // 2, H - ch.height + 100 + bob), ch)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((W // 2 - 300, 1600, W // 2 + 300, 1690), radius=16, fill=(14, 18, 26), outline=GOLD, width=4)
    d.text((W // 2, 1616), '@yegam2020', font=DH(58), fill=GOLD, anchor='ma')
    return im

SC = [(2.4, bumper), (5.4, s_hook), (6.5, single('A')), (6.5, single('B')), (6.5, s_compare), (6.5, s_lyric), (3.6, endcard)]
starts = np.cumsum([0] + [s[0] for s in SC])
O = dict(zip(['bump', 'hook', 'A', 'B', 'cmp', 'lyr', 'end'], starts))
VOICE = [(O['hook'] + 0.25, TA, 1), (O['hook'] + 2.25, TB, 1), (O['A'] + 0.8, TA, 1), (O['A'] + 3.7, TA, 1),
         (O['B'] + 0.8, TB, 1), (O['B'] + 3.7, TB, 1), (O['cmp'] + 0.6, TA, 0.9), (O['cmp'] + 2.6, TB, 0.9),
         (O['lyr'] + 0.3, TA, 0.8), (O['lyr'] + 1.9, TB, 0.8)]
SFX = [(0.0, sfx_pop(), 0.7), (O['bump'] + 0.95, sfx_pen(0.45), 0.8), (O['end'], sfx_pop(), 0.7)]
SFX += [(O[k], sfx_swipe(), 0.6) for k in ('hook', 'A', 'B', 'cmp', 'lyr', 'end')]
SFX += [(O['hook'] + 4.5, sfx_pen(0.6), 0.8), (O['A'] + 2.3, sfx_pen(0.45), 0.8), (O['A'] + 3.1, sfx_pen(0.7), 0.6),
        (O['B'] + 2.3, sfx_pen(0.8), 0.8), (O['B'] + 3.3, sfx_pen(0.7), 0.6), (O['cmp'] + 1.9, sfx_pen(0.5), 0.7),
        (O['cmp'] + 4.4, sfx_pen(0.5), 0.7), (O['cmp'] + 4.9, sfx_pen(0.7), 0.6), (O['lyr'] + 0.3, sfx_pen(0.4), 0.7),
        (O['lyr'] + 0.8, sfx_pen(0.6), 0.6), (O['lyr'] + 1.9, sfx_pen(0.8), 0.7), (O['lyr'] + 2.8, sfx_pen(0.6), 0.6)]

if __name__ == '__main__':
    total = float(starts[-1])
    if len(sys.argv) > 1:
        picks = [(0, 1.6), (1, 5.0), (2, 4.2), (3, 4.6), (4, 5.6), (5, 5.0), (6, 2.0)]
        sh = Image.new('RGB', (360 * len(picks), 640))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((360, 640)), (j * 360, 0))
        sh.save('/tmp/redpen_prev.png'); sys.exit()
    print(encode('/home/claude/out/어택타이밍/샘플1_빨간펜레슨_고도화.mp4', SC, total, mix(total, VOICE, SFX)), total)
