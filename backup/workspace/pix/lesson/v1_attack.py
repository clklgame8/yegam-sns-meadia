from lib import *
# 선생님 실제 녹음 (앞 어택 / 뒤 어택)
TA = np.load('rec/takeA.npy'); TB = np.load('rec/takeB.npy')
def _env(x):
    hop = int(0.02 * SR); e = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x) - hop, hop)])
    e = e / e.max()
    return lambda p, e=e: float(np.interp(p * (len(e) - 1), np.arange(len(e)), e))
front = _env(TA); back = _env(TB)
DA = len(TA) / SR; DB = len(TB) / SR
def _pk(f): ps = np.linspace(0, 1, 200); return float(ps[np.argmax([f(p) for p in ps])])
PK_F = _pk(front); PK_B = _pk(back)
D = DA
big = font(44)

def s1(d, lt, T):
    sh(d, (W // 2, 120), '어', big, CREAM, 'ma')
    if lt > 1.5:
        env_bars(d, 40, 270, 90, 50, front, 1, GOLD, 3)
        env_bars(d, 142, 270, 90, 50, back, 1, TEAL, 3)
        sh(d, (85, 278), '앞에서 크게', fS, GOLD, 'ma'); sh(d, (187, 278), '뒤에서 크게', fS, TEAL, 'ma')
        sh(d, (W // 2, 212), '?', fM, GREY, 'ma')

def single(env, pk, col, label, desc, D):
    def f(d, lt, T):
        sh(d, (20, 74), label, fM, col)
        sh(d, (20, 90), "같은 '어' 한 글자, 실제 목소리", fS, GREY)
        prog = -1
        for st in (1.0, 4.0):
            if lt >= st: prog = min(1, (lt - st) / D)
        env_bars(d, 24, 250, 222, 130, env, prog if prog >= 0 else 0, col)
        if prog >= pk:
            n = 222 // 5; px = 24 + int(pk * (n - 1)) * 5 + 2
            y = 250 - int(130 * env(pk)) - 10
            star(d, px, y, CREAM); sh(d, (px + 7 if pk < 0.5 else px - 7, y - 5), '← 가장 큰 곳' if pk < 0.5 else '가장 큰 곳 →', fS, CREAM, 'la' if pk < 0.5 else 'ra')
        d.line((24, 254, 246, 254), fill=GREY)
        sh(d, (24, 258), '시작', fS, GREY); sh(d, (246, 258), '끝', fS, GREY, 'ra')
        if lt > 2.5: sh(d, (W // 2, 284), desc, fM, col, 'ma')
    return f

def s4(d, lt, T):
    x, w = 24, 222
    for i, (env, pk, col, lab, st, D) in enumerate(((front, PK_F, GOLD, 'A', 1.0, DA), (back, PK_B, TEAL, 'B', 3.8, DB))):
        base = 160 + i * 110
        sh(d, (x, base - 84), lab, fM, col)
        for b in range(3):
            bx = x + int(w * b / 2)
            for yy in range(base - 72, base + 4, 3): d.point((bx, yy), fill=(80, 76, 84))
            sh(d, (bx, base + 6), f'{b + 1}박' if b < 2 else '', fS, GREY, 'ma')
        prog = min(1, max(0, (lt - st) / D)) if lt >= st else 0
        env_bars(d, x, base, w, 66, env, prog, col)
        if lt >= st + pk * D:
            n = w // 5; px = x + int(pk * (n - 1)) * 5 + 2
            star(d, px, base - int(66 * env(pk)) - 8, CREAM)

def s5(d, lt, T):
    rows = [('단호하게 말하는 가사', '앞 어택', front, GOLD), ('아련하게 남기는 가사', '뒤 어택', back, TEAL)]
    for i, (a, b, env, col) in enumerate(rows):
        y = 86 + i * 70
        if lt > 0.3 + i * 1.2:
            sh(d, (22, y), a, fM, CREAM); sh(d, (22, y + 16), '→ ' + b, fM, col)
            env_bars(d, 170, y + 34, 70, 34, env, 1, col, 3)
    if lt > 3.0:
        d.rectangle((22, 238, W - 23, 296), outline=GOLD2)
        tc(d, 248, '먼저 원곡 가수가', fM, CREAM)
        tc(d, 266, '어디서 키우는지 들어보세요', fM, GOLD)

def s6(d, lt, T):
    tc(d, 74, '얼마나 티 나게 할까?', fM, CREAM)
    rows = [('살짝', lambda p: 0.55 + 0.35 * front(p) ** 0.6, GREY),
            ('이 영상', front, GOLD),
            ('확실하게', lambda p: front(p) if p < 0.12 else front(p) * max(0.22, 1 - (p - 0.12) * 2.6), RED)]
    for i, (lab, env, col) in enumerate(rows):
        y = 140 + i * 56
        if lt > 0.4 + i * 0.7:
            sh(d, (22, y - 26), lab, fM, col)
            env_bars(d, 90, y, 156, 40, env, 1, col, 3)
    if lt > 3.0:
        tc(d, 292, '곡이 원하는 만큼', fS, CREAM)

def s7(d, lt, T):
    items = ['곡에 따라', '곡의 분위기에 따라', '곡이 요구하는 바에 따라']
    for i, t in enumerate(items):
        if lt > 0.3 + i * 0.6: tc(d, 86 + i * 22, t, fM, CREAM)
    if lt > 2.4:
        d.rectangle((22, 168, W - 23, 236), fill=(40, 36, 30), outline=GOLD)
        tc(d, 180, '타이밍을 조절할 수 있는', fM, CREAM)
        tc(d, 204, '가창자', fT, GOLD)
    if lt > 4.0:
        tc(d, 258, '살짝, 확실하게', fM, GREY)
        tc(d, 278, '자유롭게 오가는 연습', fM, CREAM)

scenes = [
    dict(dur=5, draw=s1, cap=["같은 '어' 한 글자도", '어디서 커지느냐가 달라요']),
    dict(dur=7, draw=single(front, PK_F, GOLD, 'A. 앞 어택', '단단하고 또렷하게 들려요', DA), cap=['A. 앞 어택', '들어가자마자 크게, 그리고 풀어줘요']),
    dict(dur=7, draw=single(back, PK_B, TEAL, 'B. 뒤 어택', '밀어 올리듯 감정이 실려요', DB), cap=['B. 뒤 어택', '작게 들어가서 뒤에서 차올라요']),
    dict(dur=8, draw=s4, cap=['박은 같아도 커지는 자리가 달라요', '이 차이가 노래의 표정이 돼요']),
    dict(dur=8, draw=s5, cap=['가사의 뜻에 맞춰 골라요', '원곡 가수의 선택부터 들어봐요']),
    dict(dur=8, draw=s6, cap=['노래에선 이만큼 티 안 낼 수도,', '이것보다 더 티 나게 할 수도 있어요']),
    dict(dur=9, draw=s7, cap=['곡이 원하는 만큼 조절하는 게 실력', '타이밍 조절 연습, 레슨에서 같이 해요']),
]
A, B = TA, TB
ev = [(5 + 1.0, A, 1), (5 + 4.0, A, 1), (12 + 1.0, B, 1), (12 + 4.0, B, 1), (19 + 1.0, A, 1), (19 + 3.8, B, 1)]
for k in range(3): ev.append((19 + 1.0 + k * DA / 2, click(0.2), 1))
for k in range(3): ev.append((19 + 3.8 + k * DB / 2, click(0.2), 1))
ev += [(27 + 1.4, A, 0.8), (27 + 3.2, B, 0.8)]
print(render('01_어택타이밍', 1, '어택 타이밍', scenes, ev))
