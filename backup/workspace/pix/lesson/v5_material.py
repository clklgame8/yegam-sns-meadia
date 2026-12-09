from lib import *
HZ = 196; D = 2.4
ING = [('음역', '넓게'), ('볼륨', '크게'), ('음색', '좋게'), ('호흡', '안정적')]
TECH = ['어택', '바이브레이션', '밴딩', '발음']
def flat_env(p): return min(1, p / 0.03) * (0.8 if p < 0.94 else 0.8 * (1 - (p - 0.94) / 0.06))
def flat_pitch(p): return 0.0
def cook_env(p):
    v = 0.3 + 0.7 * min(1, p / 0.55) ** 1.4
    if p > 0.6: v = 1 - 0.35 * (p - 0.6) / 0.4
    return min(1, p / 0.03) * v * (1 if p < 0.95 else 1 - (p - 0.95) / 0.05)
def cook_pitch(p):
    t = p * D
    b = -1.5 + 1.5 * min(1, t / 0.22) if t < 0.22 else 0.0
    vs = min(1, max(0, (p - 0.55) / 0.15))
    return b + vs * 0.45 * math.sin(2 * math.pi * 5.5 * t)
def cook_amp(p):
    t = p * D; vs = min(1, max(0, (p - 0.55) / 0.15))
    return cook_env(p) * (1 - 0.2 * vs * (0.5 + 0.5 * math.sin(2 * math.pi * 5.5 * t)))
RAW = note(D, HZ, flat_env)
COOK = note(D, HZ, cook_env, vib=(5.5, 45, 0.2, lambda p: min(1, max(0, (p - 0.55) / 0.15))), pitch_fn=lambda p: (-1.5 + 1.5 * min(1, p * D / 0.22)) if p * D < 0.22 else 0.0)

def ing_box(d, x, y, name, sub, on, col=GOLD):
    d.rectangle((x, y, x + 52, y + 40), fill=(40, 36, 30) if on else (32, 30, 34), outline=col if on else (70, 66, 70))
    sh(d, (x + 26, y + 8), name, fM, CREAM if on else GREY, 'ma'); sh(d, (x + 26, y + 24), sub, fS, col if on else GREY, 'ma')

def pot(d, cx, cy, steam_t=None):
    d.rectangle((cx - 50, cy, cx + 50, cy + 44), fill=(70, 66, 72), outline=(30, 28, 32))
    d.rectangle((cx - 56, cy - 4, cx + 56, cy + 2), fill=(96, 92, 98))
    d.rectangle((cx - 64, cy + 10, cx - 51, cy + 16), fill=(70, 66, 72)); d.rectangle((cx + 51, cy + 10, cx + 64, cy + 16), fill=(70, 66, 72))
    if steam_t is not None:
        for k in range(3):
            for j in range(5):
                yy = cy - 10 - j * 6 - int((steam_t * 18) % 6)
                xx = cx - 24 + k * 24 + (2 if (j + k) % 2 else -2)
                d.rectangle((xx, yy, xx + 1, yy + 2), fill=(150, 146, 150))

def s1(d, lt, T):
    tc(d, 90, '발성', fT, CREAM); tc(d, 126, 'VS', fM, GREY); tc(d, 152, '노래', fT, GOLD)
    if lt > 2.0:
        tc(d, 210, '발성은 재료', fM, CREAM); tc(d, 232, '노래는 그 재료로 만든 요리', fM, GOLD)

def s2(d, lt, T):
    tc(d, 72, '재료: 발성으로 키우는 것', fM, CREAM)
    for i, (n, s) in enumerate(ING):
        ing_box(d, 20 + i * 59, 96, n, s, lt > 0.4 + i * 0.5)
    if lt > 2.6:
        pitch_graph(d, 30, 170, 210, 40, flat_pitch, min(1, (lt - 2.6) / D), -2, 1, GREY, grid=False)
        env_bars(d, 30, 280, 210, 50, flat_env, min(1, (lt - 2.6) / D), (150, 146, 150), 2, 1)
        sh(d, (30, 158), '재료 그대로의 소리', fS, GREY)

def s3(d, lt, T):
    tc(d, 72, '요리: 재료로 하는 연주', fM, GOLD)
    pot(d, W // 2, 140, lt)
    x = 22
    for i, n in enumerate(TECH):
        w = int(d.textlength(n, font=fS)) + 8
        if lt > 0.4 + i * 0.5:
            d.rectangle((x, 96, x + w, 110), fill=GOLD); d.text((x + 4, 98), n, font=fS, fill=BG)
        x += w + 8
    if lt > 2.6:
        pr = min(1, (lt - 2.6) / D)
        pitch_graph(d, 30, 196, 210, 40, cook_pitch, pr, -2, 1, GOLD, grid=False)
        env_bars(d, 30, 290, 210, 44, cook_amp, pr, GOLD, 2, 1)

def s4(d, lt, T):
    for i, (lab, pf, af, col, st) in enumerate((('재료만', flat_pitch, flat_env, GREY, 0.6), ('요리한 소리', cook_pitch, cook_amp, GOLD, 3.6))):
        y = 70 + i * 118
        sh(d, (18, y), lab, fM, col if lt >= st else (70, 66, 70))
        pr = min(1, max(0, (lt - st) / D)) if lt >= st else 0
        pitch_graph(d, 30, y + 18, 210, 36, pf, pr, -2, 1, col, grid=False)
        env_bars(d, 30, y + 104, 210, 40, af, pr, col if col != GREY else (150, 146, 150), 2, 1)

def s5(d, lt, T):
    d.rectangle((22, 84, W - 23, 170), outline=GOLD2)
    tc(d, 98, '발성은 재료,', fT, CREAM); tc(d, 130, '노래는 연주', fT, GOLD)
    if lt > 1.5:
        sh(d, (28, 196), '· 재료를 키우는 발성 연습', fM, CREAM)
        sh(d, (28, 220), '· 재료로 요리하는 연주 연습', fM, GOLD)
    if lt > 3.0: tc(d, 262, '둘 다 있어야 노래가 돼요', fM, CREAM)

scenes = [
    dict(dur=5, draw=s1, cap=['발성과 노래, 뭐가 다를까요?', '재료와 요리의 차이예요']),
    dict(dur=7, draw=s2, cap=['발성은 재료예요', '넓은 음역, 큰 볼륨, 좋은 음색']),
    dict(dur=7, draw=s3, cap=['노래는 그 재료로 하는 연주예요', '어택, 바이브, 밴딩, 발음으로 요리해요']),
    dict(dur=8, draw=s4, cap=['재료가 좋아도 요리를 안 하면', '그냥 큰 소리로 끝나요']),
    dict(dur=7, draw=s5, cap=['레슨에선 둘을 같이 다뤄요', '재료도 키우고, 요리도 배워요']),
]
ev = [(5 + 2.6, RAW, 1), (12 + 2.6, COOK, 1), (19 + 0.6, RAW, 1), (19 + 3.6, COOK, 1)]
print(render('05_발성과노래', 5, '발성과 노래', scenes, ev))
