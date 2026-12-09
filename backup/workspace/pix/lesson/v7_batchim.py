from lib import *
HZ = 196; TT = 2.4; CUT = 1.2
PURP = (170, 120, 210); WALL = (200, 200, 205)
X0, XW = 30, 214
tx = lambda t: X0 + int(t / TT * XW)

def seg(d, y, a, b, kind, prog_t, h=14):
    if prog_t < a: return
    b2 = min(b, prog_t); x0, x1 = tx(a), tx(b2) - 1
    if x1 < x0: return
    if kind == 'tail':
        for xx in range(x0, x1 + 1):
            q = (xx - tx(a)) / max(1, tx(b) - tx(a))
            c = tuple(int(GOLD[i] * (1 - q) + 60 * q) for i in range(3))
            d.line((xx, y + int(q * h * 0.4), xx, y + h - int(q * h * 0.4)), fill=c)
    else:
        block(d, x0, y, x1, y + h, dict(vow=GOLD, hum=PURP, next=TEAL)[kind])
    if kind == 'stop': pass

def lanes(d, y, label, word, segs1, nxt, prog_t, active, wall=None):
    sh(d, (18, y), label, fM, CREAM if active else GREY)
    d.line((tx(CUT), y + 14, tx(CUT), y + 66), fill=CREAM)
    sh(d, (12, y + 22), word, fS, CREAM); sh(d, (12, y + 44), '이', fS, CREAM)
    for a, b, k in segs1: seg(d, y + 20, a, b, k, prog_t)
    seg(d, y + 42, nxt[0], nxt[1], 'next', prog_t)
    if wall and prog_t >= wall:
        d.rectangle((tx(wall), y + 17, tx(wall) + 2, y + 37), fill=WALL)

def pt(lt, st): return max(0, lt - st) if lt >= st else -1

def intro(d, lt, T):
    tc(d, 96, '받침은', fT, CREAM); tc(d, 128, '소리의 브레이크', fT, GOLD)
    if lt > 1.8:
        d.rectangle((tx(CUT), 190, tx(CUT), 240), fill=CREAM)
        sh(d, (tx(CUT), 244), '여기서 멈춰야 해요', fS, CREAM, 'ma')
        seg(d, 205, 0.1, CUT - 0.15, 'vow', 9); seg(d, 205, CUT - 0.15, CUT, 'hum', 9)
        d.rectangle((20, 270, 27, 277), fill=GOLD); sh(d, (31, 268), '모음', fS, CREAM)
        d.rectangle((80, 270, 87, 277), fill=PURP); sh(d, (91, 268), '받침', fS, CREAM)
        d.rectangle((140, 270, 147, 277), fill=TEAL); sh(d, (151, 268), '다음 글자', fS, CREAM)

A_SEG = [(0.0, CUT, 'vow'), (CUT, CUT + 0.6, 'tail')]
B_SEG = [(0.0, CUT - 0.18, 'vow'), (CUT - 0.18, CUT, 'hum')]
NXT = (CUT, 2.1)

def comp(d, lt, T):
    lanes(d, 76, 'A. 받침을 흐리게', '맘', A_SEG, NXT, pt(lt, 0.8), lt < 3.9)
    lanes(d, 172, 'B. ㅁ으로 닫기', '맘', B_SEG, NXT, pt(lt, 3.9), lt >= 3.9)
    if lt > 3.4: sh(d, (W // 2, 150), '소리가 안 멈추고 다음 글자로 번져요', fS, RED, 'ma')
    if lt > 6.6: sh(d, (tx(CUT) - 4, 250), '박에서 딱 멈춰요 →', fS, GOLD, 'ra')

def kind_rows(words, segs, wall, title, sub):
    def f(d, lt, T):
        tc(d, 72, title, fM, GOLD); tc(d, 88, sub, fS, GREY)
        for i, w in enumerate(words):
            y = 112 + i * 56; p = pt(lt, 0.8 + i * 1.8)
            sh(d, (18, y + 3), w, fM, CREAM if p >= 0 else GREY)
            d.line((tx(CUT), y - 2, tx(CUT), y + 22), fill=(120, 116, 120))
            for a, b, k in segs: seg(d, y + 2, a, b, k, p if p >= 0 else -1)
            if wall and p >= CUT: d.rectangle((tx(CUT), y - 1, tx(CUT) + 2, y + 19), fill=WALL)
    return f

def outro(d, lt, T):
    d.rectangle((22, 84, W - 23, 150), outline=GOLD2)
    tc(d, 96, '울림 받침: 짧게 울리고 멈춤', fM, CREAM)
    tc(d, 120, '막힘 받침: 막는 순간 멈춤', fM, CREAM)
    if lt > 1.8:
        tc(d, 184, '받침을 정확히 닫으면', fM, CREAM)
        tc(d, 204, '끝나는 박이 정확해지고', fM, CREAM)
        tc(d, 224, '다음 소리가 깨끗하게 시작돼요', fM, GOLD)

R_SEG = [(0.0, CUT - 0.22, 'vow'), (CUT - 0.22, CUT, 'hum')]
S_SEG = [(0.0, CUT, 'vow')]
scenes = [
    dict(dur=6, draw=intro, cap=['받침이 소리를 멈춰요', '제대로 안 닫으면 계속 흘러가요']),
    dict(dur=9, draw=comp, cap=['같은 "맘", 다른 끝', '받침을 닫아야 소리가 멈춰요']),
    dict(dur=7.5, draw=kind_rows(['난', '맘', '강'], R_SEG, False, '울림 받침  ㄴ ㅁ ㅇ', '닫은 뒤 울림을 짧게 남겨요'), cap=['울림 받침 ㄴ ㅁ ㅇ', '닫고, 짧게 울리고, 멈춰요']),
    dict(dur=7.5, draw=kind_rows(['각', '닫', '밥'], S_SEG, True, '막힘 받침  ㄱ ㄷ ㅂ', '혀나 입술로 막아서 끊어요'), cap=['막힘 받침 ㄱ ㄷ ㅂ', '막는 순간 소리가 딱 멈춰요']),
    dict(dur=7, draw=outro, cap=['받침까지가 한 글자예요', '레슨에서 끝처리까지 다듬어요']),
]
def vowel(dur, v='아', g=0.85): return note(dur, HZ, lambda p: min(1, p / 0.04) * g, v)
def tail(dur): return note(dur, HZ, lambda p: 0.85 * (1 - p) ** 1.5, '아')
def hum(dur): return 0.55 * note(dur, HZ, lambda p: 0.7 * (1 - max(0, p - 0.8) / 0.2), '우')
def nxt(): return note(0.9, HZ * 9 / 8, lambda p: min(1, p / 0.04) * 0.75 * (1 - max(0, p - 0.85) / 0.15), '이')
cat = lambda *a: np.concatenate(a)
A_SND = cat(vowel(CUT), tail(0.6))
B_SND = cat(vowel(CUT - 0.18), hum(0.18))
R_SND = cat(vowel(CUT - 0.22), hum(0.22))
S_SND = vowel(CUT) * np.minimum(1, (CUT * SR - np.arange(int(CUT * SR))) / 80)
ev = [(1.9, cat(vowel(CUT - 0.15), hum(0.15)), 1),
      (6 + 0.8, A_SND, 1), (6 + 0.8 + CUT, nxt(), 1), (6 + 3.9, B_SND, 1), (6 + 3.9 + CUT, nxt(), 1)]
for i in range(3): ev.append((15 + 0.8 + i * 1.8, R_SND, 1))
for i in range(3): ev.append((22.5 + 0.8 + i * 1.8, S_SND, 1))
print(render('07_받침처리', 7, '받침 처리', scenes, ev))
