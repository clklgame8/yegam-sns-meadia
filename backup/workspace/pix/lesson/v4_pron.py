from lib import *
import random
HZ = 196
big = font(33)
def ve(p): return min(1, p / 0.04) * (0.85 if p < 0.9 else 0.85 * (1 - (p - 0.9) / 0.1 * 0.7))
def hard(p): return min(1, p / 0.008) * (0.9 if p < 0.9 else 0.9 * (1 - (p - 0.9) / 0.1 * 0.7))
def soft(p): return min(1, p / 0.18) * 0.7 * (1 if p < 0.9 else 1 - (p - 0.9) / 0.1 * 0.7)
cat = lambda *a: np.concatenate(a)
sil = lambda s: np.zeros(int(s * SR))
hiss = lambda s, g=0.5: g * noise_burst(s, 4500, 11000, lambda p: min(1, p / 0.15) * (1 - p) ** 0.5)
burst = lambda g=0.8: g * noise_burst(0.03, 400, 5000, lambda p: (1 - p) ** 3)

COL = dict(sib=TEAL, plo=RED, clo=(60, 56, 62), vow=GOLD)
def seg_bar(d, x, y, w, h, segs, prog, blur=False):
    d.rectangle((x - 1, y - 1, x + w, y + h), outline=(60, 56, 62))
    for a, b, k in segs:
        x0 = x + int(a * w); x1 = x + int(min(b, prog) * w) - 1
        if prog < a or x1 < x0: continue
        if k == 'sib':
            rnd = random.Random(int(a * 1000))
            for xx in range(x0, x1 + 1):
                for yy in range(y, y + h):
                    if rnd.random() < 0.45: d.point((xx, yy), fill=TEAL)
        elif k == 'fade':
            for xx in range(x0, x1 + 1):
                q = (xx - x0) / max(1, (x + int(b * w)) - x0)
                c = tuple(int(GOLD[i] * (1 - q) + GREY[i] * q) for i in range(3))
                d.line((xx, y + int(q * h * 0.35), xx, y + h - 1 - int(q * h * 0.35)), fill=c)
        elif k == 'grow':
            for xx in range(x0, x1 + 1):
                q = 1 - min(1, (xx - x) / (w * 0.45))
                c = tuple(int(GOLD[i] * (1 - q) + GREY[i] * q) for i in range(3))
                d.line((xx, y + int(q * h * 0.4), xx, y + h - 1 - int(q * h * 0.4)), fill=c)
        elif k == 'plo':
            d.rectangle((x0, y, x1, y + h - 1), fill=RED)
            for j in range(4): d.point((x1 + 2 + j * 2, y + h // 2 - 4 + j * 3), fill=RED)
        else:
            block(d, x0, y, x1, y + h - 1, COL[k])
    if blur:
        for a, b, k in segs[1:]:
            xx = x + int(a * w)
            if prog >= a:
                for dx in range(-4, 5):
                    d.line((xx + dx, y, xx + dx, y + h - 1), fill=tuple((COL.get(k, GOLD)[i] + COL['vow'][i]) // 2 for i in range(3)))
    if 0 < prog < 1:
        px = x + int(prog * w); d.line((px, y - 4, px, y + h + 3), fill=CREAM)

def legend(d, y, items):
    x = 18
    for k, t in items:
        d.rectangle((x, y + 2, x + 7, y + 9), fill=COL[k]); sh(d, (x + 11, y), t, fS, CREAM)
        x += 22 + int(d.textlength(t, font=fS))

def pg(lt, st, dur): return min(1, max(0, (lt - st) / dur)) if lt >= st else 0

def intro(d, lt, T):
    sh(d, (W // 2, 84), '사', big, CREAM, 'ma')
    if lt > 1.0:
        sh(d, (72, 132), 'ㅅ', fM, TEAL, 'ma'); sh(d, (170, 132), 'ㅏ', fM, GOLD, 'ma')
        seg_bar(d, 40, 150, 190, 22, [(0, 0.18, 'sib'), (0.18, 1, 'vow')], 1)
        sh(d, (40, 178), '자음', fS, TEAL); sh(d, (230, 178), '모음', fS, GOLD, 'ra')
    if lt > 2.5:
        tc(d, 210, '한 글자 = 자음 + 모음', fM, CREAM)
        tc(d, 232, '둘 다 또렷해야 가사가 들려요', fS, GREY)
        legend(d, 280, [('sib', '치찰음'), ('plo', '파열음'), ('vow', '모음')])

def two(top, bot, segA, segB, durA, durB, tip, blur=(False, False), letters=None):
    def f(d, lt, T):
        if letters:
            for p, ch in letters:
                sh(d, (24 + int(p * 222), 84), ch, fS, CREAM, 'ma'); sh(d, (24 + int(p * 222), 160), ch, fS, CREAM, 'ma')
        sh(d, (18, 72 if not letters else 67), top, fM, GREY if lt >= 3.6 else CREAM)
        seg_bar(d, 24, 96, 222, 30, segA, pg(lt, 0.8, durA), blur[0])
        sh(d, (18, 150 if not letters else 140), bot, fM, GOLD if lt >= 3.6 else GREY)
        seg_bar(d, 24, 172, 222, 30, segB, pg(lt, 3.6, durB), blur[1])
        if lt > 5.8:
            d.rectangle((22, 236, W - 23, 300), outline=GOLD2)
            for i, s in enumerate(tip): tc(d, 248 + i * 20, s, fM, GOLD if i == len(tip) - 1 else CREAM)
    return f

def outro(d, lt, T):
    tc(d, 90, '발음 체크 세 가지', fM, GOLD)
    for i, (k, s) in enumerate([('sib', '치찰음은 짧고 정확하게'), ('plo', '파열음은 막았다가 박에 터뜨리기'), ('vow', '모음은 입 모양 끝까지')]):
        if lt > 0.5 + i * 0.8:
            d.rectangle((26, 124 + i * 28, 33, 131 + i * 28), fill=COL[k]); sh(d, (40, 122 + i * 28), s, fM, CREAM)
    if lt > 3.2:
        d.rectangle((22, 222, W - 23, 300), outline=GOLD2)
        tc(d, 234, '가사와 발음을 선명하게 다듬고', fM, CREAM)
        tc(d, 254, '그 발음을 박자와', fM, CREAM)
        tc(d, 274, '멜로디 위에 얹어요', fM, GOLD)

A_S = [(0, 0.32, 'sib'), (0.32, 1, 'vow')]; B_S = [(0, 0.08, 'sib'), (0.08, 1, 'vow')]
A_P = [(0, 1, 'grow')]; B_P = [(0, 0.06, 'clo'), (0.06, 0.09, 'plo'), (0.09, 1, 'vow')]
A_V = [(0, 0.45, 'vow'), (0.45, 1, 'fade')]; B_V = [(0, 1, 'vow')]
A_W = [(0, 1, 'vow')]
B_W = [(0, 0.03, 'plo'), (0.04, 0.31, 'vow'), (0.34, 0.37, 'plo'), (0.37, 0.64, 'vow'), (0.67, 0.7, 'plo'), (0.7, 1, 'vow')]

scenes = [
    dict(dur=6, draw=intro, cap=['발음이 선명해야', '멜로디 위에 또렷하게 얹혀요']),
    dict(dur=9, draw=two('A. 길게 끄는 ㅅ', 'B. 짧고 정확한 ㅅ', A_S, B_S, 1.4, 1.4, ['녹음하면 길게 끈 ㅅ은', '쉭 하고 튀어서 귀가 아파요']), cap=['치찰음 ㅅ ㅆ ㅈ ㅊ', '짧고 정확하게, 바로 모음으로']),
    dict(dur=9, draw=two('A. 흐리게 시작', 'B. 막았다가 터뜨리기', A_P, B_P, 1.4, 1.4, ['터지는 순간을', '박의 시작에 맞춰요']), cap=['파열음 ㅂ ㄷ ㄱ ㅍ ㅌ ㅋ', '입을 막았다가 한 번에 터뜨려요']),
    dict(dur=9, draw=two('A. 중간에 무너지는 아', 'B. 끝까지 지키는 아', A_V, B_V, 1.6, 1.6, ['아 · 에 · 이 · 오 · 우', '입 모양을 음 끝까지 유지해요']), cap=['모음: 소리가 머무는 자리', '모양이 무너지면 가사가 뭉개져요']),
    dict(dur=9, draw=two('A. 뭉개진 발음', 'B. 각진 발음', A_W, B_W, 1.8, 1.8, ['글자와 글자 사이', '경계가 또렷하게 들리게'], (False, False), [(0.17, '바'), (0.5, '다'), (0.84, '가')]), cap=['각진 발음', '글자마다 모서리를 세워요']),
    dict(dur=8, draw=outro, cap=['발음이 먼저, 그다음이 멜로디', '레슨에서 한 글자씩 다듬어요']),
]
V = lambda s, e=ve, v='아': note(s, HZ, e, v)
def fade_vowel(s):
    a = note(s, HZ, ve, '아'); b = note(s, HZ, ve, '어') * 0.55
    w = np.clip((np.arange(len(a)) / len(a) - 0.45) / 0.4, 0, 1)
    return a * (1 - w) + b * w
snd = {
    'sA': cat(hiss(0.45), V(0.95)), 'sB': cat(hiss(0.11), V(1.29)),
    'pA': V(1.4, soft), 'pB': cat(sil(0.08), burst(), V(1.3, hard)),
    'vA': fade_vowel(1.6), 'vB': V(1.6),
    'wA': note(1.8, HZ, lambda p: min(1, p / 0.15) * (0.7 + 0.1 * math.sin(p * 9)), '아'),
    'wB': cat(burst(0.6), V(0.5, hard), sil(0.03), burst(0.6), V(0.5, hard, '아'), sil(0.03), burst(0.6), V(0.55, hard, '아')),
}
ev = [(0.9, cat(hiss(0.2), V(0.9)), 1)]
t0 = 6
for k in 'svw' if False else ['s', 'p', 'v', 'w']:
    ev += [(t0 + 0.8, snd[k + 'A'], 1), (t0 + 3.6, snd[k + 'B'], 1)]; t0 += 9
print(render('04_발음', 4, '발음 다듬기', scenes, ev))
