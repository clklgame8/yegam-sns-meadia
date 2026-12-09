from lib import *
def inhale(dur, g, curve=1.0):
    return g * noise_burst(dur, 250, 3800, lambda p: (min(1, p / 0.2) ** curve) * (1 - max(0, p - 0.85) / 0.15))
def env_hi(p): return min(1, p / 0.01) * (1.0 if p < 0.9 else 1 - (p - 0.9) / 0.1 * 0.8)
def env_soft(p): return min(1, p / 0.12) * 0.55 * (1 if p < 0.88 else 1 - (p - 0.88) / 0.12 * 0.8)
HI = note(1.6, 294, env_hi, '아'); SOFT = note(1.8, 196, env_soft, '어')

def gauge(d, x, y, w, h, lvl, col, flash=False):
    d.rectangle((x - 2, y - 2, x + w + 2, y + h + 2), outline=CREAM if flash else (80, 76, 82))
    d.rectangle((x, y, x + w, y + h), fill=(24, 22, 26))
    top = y + h - int(h * lvl)
    for yy in range(top, y + h + 1, 3):
        d.line((x + 1, yy, x + w - 1, yy), fill=col); d.line((x + 1, yy + 1, x + w - 1, yy + 1), fill=tuple(c * 3 // 4 for c in col))
    sh(d, (x + w // 2, y + h + 6), '숨', fS, GREY, 'ma')

def demo(tin, comp, tnote, dnote, col, envf, label, desc):
    def f(d, lt, T):
        sh(d, (18, 72), label, fM, col)
        lvl = 0; flash = False; stage = ''
        if lt >= 0.8: lvl = min(1, (lt - 0.8) / tin) ** (0.5 if comp else 1.0); stage = '마시기'
        if comp and 0.8 + tin <= lt < 0.8 + tin + comp:
            lvl = 1 - 0.12 * min(1, (lt - 0.8 - tin) / comp); flash = int(lt * 8) % 2 == 0; stage = '압축'
        ts = 0.8 + tin + comp
        if lt >= ts:
            pr = min(1, (lt - ts) / dnote); lvl = (0.88 if comp else 1) * (1 - 0.8 * pr); stage = '부르기'
            env_bars(d, 80, 250, 166, 120, envf, pr, col, 2, 1)
        else:
            env_bars(d, 80, 250, 166, 120, envf, 0, col, 2, 1)
        gauge(d, 28, 110, 30, 140, lvl, col, flash)
        if stage: sh(d, (163, 96), stage, fM, CREAM if stage != '압축' else GOLD, 'ma')
        if lt > ts + dnote: tc(d, 282, desc, fM, col)
    return f

SEC = [('벌스', 0.0, 0.34, 'soft'), ('벌스', 0.36, 0.64, 'soft'), ('후렴 고음', 0.66, 1.0, 'hard')]
def songmap(d, lt, T):
    x, w, y = 20, 230, 160
    prog = min(1, max(0, (lt - 0.5) / 6.5))
    for name, a, b, k in SEC:
        x0 = x + int(a * w); x1 = x + int(b * w)
        col = GOLD if k == 'hard' else TEAL
        block(d, x0, y, x1, y + 30, col if prog >= a else (52, 48, 52))
        sh(d, ((x0 + x1) // 2, y + 38), name, fS, CREAM if prog >= a else GREY, 'ma')
        mx = x0 + 3
        if k == 'hard':
            d.polygon([(mx, y - 22), (mx + 6, y - 22), (mx + 3, y - 14), (mx + 8, y - 14), (mx, y - 2), (mx + 2, y - 11), (mx - 2, y - 11)], fill=GOLD if prog >= a else GREY)
        else:
            for j in range(3): d.arc((mx - 2 + j * 4, y - 16, mx + 6 + j * 4, y - 8), 180, 360, fill=TEAL if prog >= a else GREY)
    d.line((x + int(prog * w), y - 28, x + int(prog * w), y + 34), fill=CREAM)
    d.rectangle((24, 82, 31, 89), fill=TEAL); sh(d, (36, 80), '편안한 숨', fM, TEAL); d.rectangle((24, 100, 31, 107), fill=GOLD); sh(d, (36, 98), '빠르고 강한 숨', fM, GOLD)

def goal(d, lt, T):
    for i, s in enumerate(['복식', '흉식']):
        x = 50 + i * 100
        d.rectangle((x, 84, x + 70, 106), outline=GREY); sh(d, (x + 35, 89), s, fM, CREAM, 'ma')
        if lt > 1.0 + i * 0.5: d.line((x + 12, 95, x + 58, 95), fill=RED)
    if lt > 2.2:
        d.rectangle((40, 130, W - 41, 178), fill=(40, 36, 30), outline=GOLD)
        tc(d, 140, '기본 숨', fT, GOLD)
    if lt > 3.4:
        tc(d, 200, '따로 의식해서 꾸미지 않아도', fM, CREAM)
        tc(d, 220, '자연스럽게 들어오는 숨만으로', fM, CREAM)
        tc(d, 244, '노래가 되는 소리', fM, GOLD)

def outro(d, lt, T):
    rows = [('고음 앞', '빠르고 강하게, 압축', GOLD), ('편안한 구간', '편안하게', TEAL), ('목표', '기본 숨으로 부르기', CREAM)]
    for i, (a, b, c) in enumerate(rows):
        if lt > 0.4 + i * 0.8:
            sh(d, (26, 92 + i * 44), a, fM, c); sh(d, (40, 110 + i * 44), '→ ' + b, fM, CREAM)

scenes = [
    dict(dur=6, draw=lambda d, lt, T: (tc(d, 110, '숨에도', fT, CREAM), tc(d, 142, '어울리는 숨이', fT, GOLD), tc(d, 174, '있어요', fT, CREAM)) and None,
         cap=['숨소리도 표현이에요', '곡에 따라 숨 쉬는 법이 달라요']),
    dict(dur=8, draw=demo(0.35, 0.45, None, 1.6, GOLD, env_hi, 'A. 고음 앞', '짧게 채우고, 꽉 모아서 한 번에'), cap=['고음 앞: 빠르고 강하게 마시고', '압축해서 한 번에 내보내요']),
    dict(dur=8, draw=demo(1.1, 0, None, 1.8, TEAL, env_soft, 'B. 편안한 구간', '힘을 빼고 자연스럽게'), cap=['편안한 구간: 편안하게 마시고', '힘 빼고 자연스럽게 불러요']),
    dict(dur=9, draw=songmap, cap=['한 곡 안에서도 숨이 달라져요', '어디서 어떤 숨을 쉴지 미리 정해요']),
    dict(dur=8, draw=goal, cap=['복식? 흉식? 따로 신경 쓰지 않아도', '기본 숨만으로 부를 수 있는 소리']),
    dict(dur=6, draw=outro, cap=['곡에 어울리는 숨', '레슨에서 같이 찾아요']),
]
ev = [(6 + 0.8, inhale(0.35, 0.9, 0.5), 1), (6 + 0.8 + 0.35 + 0.45, HI, 0.9),
      (14 + 0.8, inhale(1.1, 0.35), 1), (14 + 0.8 + 1.1, SOFT, 1),
      (22 + 0.5 + 0.0 * 6.5, inhale(0.8, 0.3), 1), (22 + 0.5 + 0.36 * 6.5, inhale(0.8, 0.3), 1), (22 + 0.5 + 0.66 * 6.5 - 0.3, inhale(0.3, 0.9, 0.5), 1)]
print(render('06_어울리는호흡', 6, '어울리는 호흡', scenes, ev))
