"""샘플 2 고도화: 예감 녹음실 #1 어택 타이밍. 도트 캐릭터 프로듀서 + 녹음 세션 화면 (1080x1920, 30fps)."""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt')
from kit import *

EP = ['#1', '어택 타이밍']
DESK = (30, 34, 40); WIN = (40, 45, 52); LANE = (48, 54, 62); HEAD = (38, 43, 50); TXT = (230, 234, 238); DIMT = (140, 150, 160)
C1 = (232, 168, 52); C2 = (84, 168, 232); REC = (232, 70, 74); OK = (90, 205, 122)
import kit
NB = lambda s: kit._f('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', s, 1)

def _bg():
    a = np.zeros((H, W, 3), np.int16); g = np.linspace(0, 1, H)[:, None]
    for i in range(3): a[:, :, i] = (DESK[i] + 10 * (1 - g)).astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
BG = _bg()

# 트랙 영역 (줌 대상): y 600..1190
TY0, TY1 = 600, 1190
CX0, CX1 = 300, 960          # 클립 x 범위
LY = (TY0 + 60, TY0 + 330)   # 레인 y
LH = 250

def wcols(x, n):
    hop = len(x) // n; v = np.array([np.abs(x[i * hop:(i + 1) * hop]).max() for i in range(n)]); return v / v.max()
_wc = {}
def wave_img(key, x, w, h, col):
    k = (key, w, h, col)
    if k not in _wc:
        S = 3; c = wcols(x, w // 3); n = len(c)
        pts_t = [(i * w * S / (n - 1), h * S / 2 - v * h * S / 2 * 0.92) for i, v in enumerate(c)]
        pts_b = [(px, h * S - py) for px, py in reversed(pts_t)]
        im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.polygon(pts_t + pts_b, fill=col); d.line((0, h * S / 2, w * S, h * S / 2), fill=col, width=S)
        _wc[k] = im.resize((w, h), Image.LANCZOS)
    return _wc[k]

def rms_at(x, t):
    i = int(t * SR); seg = x[max(0, i - 1100):i + 1100]
    return 0.0 if len(seg) == 0 else float(np.sqrt((seg ** 2).mean()))
NORM = max(rms_at(TA, t) for t in np.linspace(0, DA, 80)) * 1.05
PEAK = [0.0, 0.0]

def peak_x(x):
    c = wcols(x, 200); return CX0 + (CX1 - CX0) * int(np.argmax(c)) / 199

def tracks(lt, plays, solo, mute, hl, marks, stamps):
    """트랙 영역을 그린 이미지 (W x (TY1-TY0))"""
    im = Image.new('RGB', (W, TY1 - TY0), WIN); d = ImageDraw.Draw(im)
    # 눈금자
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45))
    for i in range(0, 9):
        x = CX0 + (CX1 - CX0) * i / 8
        d.line((x, 26 if i % 2 else 14, x, 44), fill=DIMT, width=2)
        if i % 2 == 0: d.text((x + 6, 4), f'{i // 2 + 1}', font=MONO(24), fill=DIMT)
    head_x = None
    for li, (name, x, D, col) in enumerate((('테이크 1', TA, DA, C1), ('테이크 2', TB, DB, C2))):
        y = LY[li] - TY0
        d.rectangle((0, y, W, y + LH), fill=LANE)
        d.rectangle((0, y, CX0 - 20, y + LH), fill=HEAD)
        d.rectangle((0, y, 10, y + LH), fill=col)
        d.text((34, y + 22), name, font=NB(42), fill=TXT)
        for bi, (k, on, cc) in enumerate((('S', solo[li], (236, 204, 60)), ('M', mute[li], (96, 148, 236)), ('●', False, REC))):
            bx = 34 + bi * 74; pressed = on
            d.rounded_rectangle((bx, y + 100, bx + 60, y + 160), radius=10, fill=cc if pressed else (62, 70, 80))
            d.text((bx + 30, y + 110), k, font=NB(34), fill=(22, 22, 22) if pressed else (DIMT if k != '●' else (150, 70, 72)), anchor='ma')
        a = 0.3 if mute[li] else 1.0
        cc = tuple(int(c * a + LANE[j] * (1 - a)) for j, c in enumerate(col))
        body = tuple(int(c * 0.26 + LANE[j] * 0.74) for j, c in enumerate(cc))
        d.rounded_rectangle((CX0, y + 14, CX1, y + LH - 14), radius=10, fill=body, outline=cc, width=3)
        d.rectangle((CX0 + 2, y + 16, CX1 - 2, y + 50), fill=tuple(int(c * 0.6 + LANE[j] * 0.4) for j, c in enumerate(cc)))
        d.text((CX0 + 14, y + 18), f"TAKE {li + 1} · '어'", font=NB(26), fill=(20, 20, 20))
        if hl[li]:
            hx0, hx1 = CX0 + (CX1 - CX0) * hl[li][0], CX0 + (CX1 - CX0) * hl[li][1]
            ov = Image.new('RGBA', (int(hx1 - hx0), LH - 80), cc + (90,)); im.paste(ov, (int(hx0), y + 52), ov)
        wv = wave_img('A' if li == 0 else 'B', x, CX1 - CX0 - 20, LH - 90, (250, 250, 250, 255) if not mute[li] else cc + (255,))
        im.paste(wv, (CX0 + 10, y + 56), wv); d = ImageDraw.Draw(im)
        # 재생
        lvl = 0
        for st, aa in plays:
            if aa is x and st <= lt < st + D:
                p = (lt - st) / D; head_x = CX0 + 10 + (CX1 - CX0 - 20) * p
                lvl = min(1, rms_at(x, lt - st) / NORM)
        PEAK[li] = max(lvl, PEAK[li] - 0.025)
        mx = W - 72
        for i in range(18):
            yy = y + LH - 24 - i * 12; on = lvl * 18 > i
            c = OK if i < 12 else (240, 204, 60) if i < 15 else REC
            d.rectangle((mx, yy, mx + 40, yy + 8), fill=c if on else (58, 64, 72))
        ph = int(PEAK[li] * 18)
        if ph > 0: d.rectangle((mx, y + LH - 24 - (ph - 1) * 12, mx + 40, y + LH - 24 - (ph - 1) * 12 + 3), fill=(255, 255, 255))
        if marks[li]:
            px = peak_x(x) if marks[li] == '피크' else marks[li][0]
            lab = marks[li] if isinstance(marks[li], str) else marks[li][1]
            d.polygon([(px - 16, y + 2), (px + 16, y + 2), (px, y + 26)], fill=REC)
            tw = d.textlength(lab, font=NB(32)); d.rounded_rectangle((px - tw / 2 - 12, y - 46, px + tw / 2 + 12, y - 4), radius=8, fill=REC)
            d.text((px, y - 44), lab, font=NB(32), fill=(255, 255, 255), anchor='ma')
        if stamps[li] is not None and stamps[li] > 0:
            s = 1 + 0.8 * (1 - ease(stamps[li] / 0.18))
            st_im = Image.new('RGBA', (300, 140), (0, 0, 0, 0)); sd = ImageDraw.Draw(st_im)
            sd.rounded_rectangle((6, 6, 294, 134), radius=14, outline=REC, width=10)
            sd.text((150, 14), 'OK', font=DH(110), fill=REC, anchor='ma')
            st_im = st_im.rotate(-8, expand=True, resample=Image.BICUBIC)
            st_im = st_im.resize((int(st_im.width * s), int(st_im.height * s)))
            im.paste(st_im, (int((CX0 + CX1) / 2 + 120 - st_im.width / 2), int(y + LH / 2 - st_im.height / 2)), st_im)
            d = ImageDraw.Draw(im)
    if head_x:
        d.line((head_x, 44, head_x, TY1 - TY0), fill=(255, 255, 255), width=3)
        d.polygon([(head_x - 12, 30), (head_x + 12, 30), (head_x, 46)], fill=(255, 255, 255))
    return im

def screen(lt, fi, T, banner, talk, cap, plays=(), solo=(False, False), mute=(False, False), hl=(None, None),
           marks=(None, None), stamps=(None, None), zoom=None, talking=None):
    im = BG.copy(); d = ImageDraw.Draw(im)
    # 트랜스포트
    d.rectangle((0, 130, W, 260), fill=(22, 25, 30))
    playing = any(st <= lt < st + (DA if a is TA else DB) for st, a in plays)
    d.ellipse((46, 166, 104, 224), fill=REC if playing else (92, 40, 44))
    d.text((128, 166), f"{int(T) // 60:02d}:{int(T) % 60:02d}:{int(T * 30) % 30:02d}", font=MONO(56), fill=TXT)
    d.text((W - 46, 156), '예감 녹음실', font=DH(52), fill=GOLD, anchor='ra')
    d.text((W - 46, 214), f'세션 · {EP[1]}', font=NB(28), fill=DIMT, anchor='ra')
    # 배너
    d.text((W // 2, 304), banner[0], font=DH(98), fill=TXT, anchor='ma', stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((W // 2, 420), banner[1], font=DH(98), fill=GOLD, anchor='ma', stroke_width=4, stroke_fill=(0, 0, 0))
    tr = tracks(lt, plays, solo, mute, hl, marks, stamps)
    if zoom:
        zx, zs = zoom
        if zs > 1.001:
            w2, h2 = int(W / zs), int(tr.height / zs)
            x0 = int(max(0, min(W - w2, zx - w2 / 2))); y0 = (tr.height - h2) // 2
            tr = tr.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, tr.height), Image.BICUBIC)
    im.paste(tr, (0, TY0)); d = ImageDraw.Draw(im)
    d.rectangle((0, TY0, W - 1, TY1), outline=(70, 78, 88), width=3)
    # 자막
    d.rounded_rectangle((40, 1218, W - 40, 1398), radius=22, fill=(12, 14, 18), outline=GOLD, width=5)
    d.text((W // 2, 1236), cap[0], font=DH(66), fill=GOLD, anchor='ma', stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((W // 2, 1316), cap[1], font=DH(60), fill=(255, 255, 255), anchor='ma', stroke_width=3, stroke_fill=(0, 0, 0))
    # 캐릭터 + 토크백 말풍선
    ch, bob = character(fi, T, talk is not None if talking is None else talking, 2)
    im.paste(ch, (10, H - ch.height + 30 + bob), ch); d = ImageDraw.Draw(im)
    if talk:
        bubble(d, (330, 1440, W - 30, 1590), (290, 1610), r=24)
        d.ellipse((362, 1462, 388, 1488), fill=OK if int(lt * 4) % 2 else (40, 110, 66))
        d.text((400, 1460), 'TALKBACK', font=NB(26), fill=(110, 116, 126))
        d.text((362, 1502), talk, font=DH(50), fill=(20, 22, 26))
    d.text((W - 46, 1640), '프로듀서 겸 보컬 트레이너 김준성', font=DH(40), fill=CREAM, anchor='ra')
    d.text((W - 46, 1690), '@yegam2020', font=DH(40), fill=GOLD, anchor='ra')
    return im

def zoom_curve(lt, a, b, s=1.32):
    if lt < a or lt > b + 0.5: return 1.0
    if lt < a + 0.5: return 1 + (s - 1) * ease((lt - a) / 0.5)
    if lt > b: return 1 + (s - 1) * (1 - ease((lt - b) / 0.5))
    return s

# ---------- 장면 ----------
def opening(lt, fi, T):
    im = BG.copy(); d = ImageDraw.Draw(im)
    on = lt > 0.5 and int(lt * 3) % 2 == 0 or lt > 1.4
    box = (W // 2 - 300, 420, W // 2 + 300, 590)
    d.rounded_rectangle(box, radius=24, fill=(60, 16, 18) if not on else REC, outline=(255, 120, 120) if on else (110, 40, 44), width=6)
    d.text((W // 2, 446), 'ON AIR', font=DH(110), fill=(255, 255, 255) if on else (140, 70, 74), anchor='ma')
    e = ease_back((lt - 0.3) / 0.5)
    if e > 0:
        d.text((W // 2, 680), '예감 녹음실', font=DH(int(150 * min(1.2, max(0.2, e)))), fill=GOLD, anchor='ma', stroke_width=5, stroke_fill=(0, 0, 0))
    if lt > 1.0: d.text((W // 2, 880), f'{EP[0]} {EP[1]}', font=DH(72), fill=TXT, anchor='ma')
    pe = ease_back((lt - 0.1) / 0.5)
    ch, bob = character(fi, T, False, 3)
    im.paste(ch, ((W - ch.width) // 2, int(H - ch.height * pe) + 120 + bob), ch)
    return im

def s_hook(lt, fi, T):
    return screen(lt, fi, T, ('프로듀서는', '뭘 고를까요?'), '둘 다 들어볼게요.' if lt < 4.6 else '느낌이 완전 다르죠?',
                  ["같은 '어' 한 글자, 테이크 두 개", '어느 쪽이 OK일까요?'], plays=[(0.4, TA), (2.5, TB)])

def s_take(li):
    x, D = (TA, DA) if li == 0 else (TB, DB)
    def f(lt, fi, T):
        z = zoom_curve(lt, 2.6, 5.6)
        solo = (lt > 0.5, False) if li == 0 else (False, lt > 0.5)
        mute = (False, lt > 0.5) if li == 0 else (lt > 0.5, False)
        hl = [None, None]; mk = [None, None]
        if lt > 2.8: hl[li] = (0.0, 0.42) if li == 0 else (0.55, 0.97); mk[li] = '피크'
        talk = (f'테이크 {li + 1}만 들어볼게요.' if lt < 2.6 else
                ('앞에서 확 터지네요. 단단해요.' if li == 0 else '뒤에서 차오르네요. 감정이 실려요.'))
        cap = ['테이크 1, 앞 어택', '들어가자마자 크게, 그리고 풀어줘요'] if li == 0 else ['테이크 2, 뒤 어택', '작게 들어가서 뒤에서 차올라요']
        ban = ('테이크 1', '앞에서 크게') if li == 0 else ('테이크 2', '뒤에서 크게')
        return screen(lt, fi, T, ban, talk, cap, plays=[(1.0, x), (3.9, x)], solo=solo, mute=mute, hl=tuple(hl), marks=tuple(mk),
                      zoom=(peak_x(x), z))
    return f

def s_choose(lt, fi, T):
    mk = (((CX0 + CX1) / 2 - 120, '단호한 가사라면') if lt > 0.4 else None, ((CX0 + CX1) / 2 - 120, '아련한 가사라면') if lt > 2.4 else None)
    st = (lt - 2.0 if lt > 2.0 else None, lt - 4.6 if lt > 4.6 else None)
    return screen(lt, fi, T, ('정답은', '가사에 있어요'), '가사 보고 고를게요.' if lt < 5.0 else '한 번 더 갈게요!',
                  ['OK 테이크는 가사가 정해요', '원곡 가수는 어디서 키울까요?'], plays=[(0.3, TA), (2.4, TB)], marks=mk, stamps=st)

def endcard(lt, fi, T):
    im = BG.copy(); d = ImageDraw.Draw(im)
    d.text((W // 2, 250), f'예감 녹음실 {EP[0]}', font=DH(70), fill=GOLD, anchor='ma')
    d.text((W // 2, 340), EP[1], font=DH(110), fill=TXT, anchor='ma')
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
    d.rounded_rectangle((W // 2 - 300, 1600, W // 2 + 300, 1690), radius=16, fill=(12, 14, 18), outline=GOLD, width=4)
    d.text((W // 2, 1616), '@yegam2020', font=DH(58), fill=GOLD, anchor='ma')
    return im

SC = [(2.2, opening), (5.6, s_hook), (7.0, s_take(0)), (7.0, s_take(1)), (6.6, s_choose), (3.6, endcard)]
starts = np.cumsum([0] + [s[0] for s in SC]); O = dict(zip(['op', 'hook', 't1', 't2', 'ch', 'end'], starts))
VOICE = [(O['hook'] + 0.4, TA, 1), (O['hook'] + 2.5, TB, 1), (O['t1'] + 1.0, TA, 1), (O['t1'] + 3.9, TA, 1),
         (O['t2'] + 1.0, TB, 1), (O['t2'] + 3.9, TB, 1), (O['ch'] + 0.3, TA, 0.9), (O['ch'] + 2.4, TB, 0.9)]
SFX = [(0.1, sfx_pop(), 0.7), (O['end'], sfx_pop(), 0.7)]
SFX += [(O[k], sfx_swipe(), 0.6) for k in ('hook', 't1', 't2', 'ch', 'end')]
SFX += [(O[k] + 0.05, sfx_beep(), 0.5) for k in ('hook', 't1', 't2', 'ch')]
SFX += [(O['t1'] + 2.6, sfx_beep(), 0.5), (O['t2'] + 2.6, sfx_beep(), 0.5), (O['ch'] + 5.0, sfx_beep(), 0.5)]
SFX += [(O['t1'] + 0.5, sfx_click(), 0.9), (O['t2'] + 0.5, sfx_click(), 0.9), (O['ch'] + 2.0, sfx_stamp(), 1.0), (O['ch'] + 4.6, sfx_stamp(), 1.0)]

if __name__ == '__main__':
    total = float(starts[-1])
    if len(sys.argv) > 1:
        picks = [(0, 1.6), (1, 3.0), (2, 4.4), (3, 4.4), (4, 5.4), (5, 2.0)]
        sh = Image.new('RGB', (360 * len(picks), 640))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((360, 640)), (j * 360, 0))
        sh.save('/tmp/studio2_prev.png'); sys.exit()
    print(encode('/home/claude/out/어택타이밍/샘플2_예감녹음실_고도화.mp4', SC, total, mix(total, VOICE, SFX)), total)
