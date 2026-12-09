from lib import *
HZ = 196; D = 2.4
def flat(p): return 0.85 if p < 0.95 else 0.85 * (1 - (p - 0.95) / 0.05 * 0.6)

def P(rate, depth, am, onset=0.0):
    vs = (lambda p: 1.0) if onset == 0 else (lambda p: min(1, max(0, (p - onset) / 0.15)))
    return dict(rate=rate, depth=depth, am=am, vs=vs)

def semi(pr, p): return pr['vs'](p) * pr['depth'] / 100 * math.sin(2 * math.pi * pr['rate'] * p * D)
def amp(pr, p): return flat(p) * (1 - pr['am'] * pr['vs'](p) * (0.5 + 0.5 * math.sin(2 * math.pi * pr['rate'] * p * D)))
def snd(pr): return note(D, HZ, flat, vib=(pr['rate'], pr['depth'], pr['am'], pr['vs']))

def row(d, y, label, pr, prog, col, active):
    sh(d, (18, y), label, fM, col if active else GREY)
    gx, gw = 46, 200
    sh(d, (40, y + 20), '음높이', fS, GREY, 'ra'); sh(d, (40, y + 66), '세기', fS, GREY, 'ra')
    for xx in range(gx, gx + gw, 4): d.point((xx, y + 40), fill=(70, 66, 72))
    pitch_graph(d, gx, y + 16, gw, 48, lambda p: semi(pr, p), prog, -1.0, 1.0, col, grid=False)
    env_bars(d, gx, y + 104, gw, 30, lambda p: amp(pr, p), prog, col, 1, 1)

CHIPS = ['① 펄스', '② 폭', '③ 간격']
def chips(d, on):
    x = 18
    for i, c in enumerate(CHIPS):
        w = int(d.textlength(c, font=fS)) + 10
        if i == on: d.rectangle((x, 68, x + w, 82), fill=GOLD); d.text((x + 5, 70), c, font=fS, fill=BG)
        else: d.rectangle((x, 68, x + w, 82), outline=GREY); d.text((x + 5, 70), c, font=fS, fill=GREY)
        x += w + 6

def compare(on, pa, pb, la, lb):
    def f(d, lt, T):
        chips(d, on)
        pa_ = min(1, max(0, (lt - 1.0) / D)) if lt >= 1.0 else 0
        pb_ = min(1, max(0, (lt - 4.6) / D)) if lt >= 4.6 else 0
        row(d, 90, la, pa, pa_, GOLD, 1.0 <= lt < 3.6 or lt >= 7.2)
        row(d, 200, lb, pb, pb_, TEAL, 4.6 <= lt < 7.2 or lt >= 7.2)
    return f

def intro(d, lt, T):
    chips(d, -1)
    pa_ = min(1, max(0, (lt - 0.6) / D)); pb_ = min(1, max(0, (lt - 3.4) / D)) if lt >= 3.4 else 0
    row(d, 90, '곧게 뻗은 소리', P(5.5, 0, 0), pa_, GREY if lt > 3.4 else CREAM, lt < 3.4)
    row(d, 200, '바이브레이션', P(5.5, 45, 0.25), pb_, GOLD, lt >= 3.4)

def outro(d, lt, T):
    chips(d, -1)
    pr = P(5.5, 50, 0.25, onset=0.5)
    p_ = min(1, max(0, (lt - 0.6) / D))
    row(d, 90, '처음엔 곧게, 끝에서만 살짝', pr, p_, GOLD, True)
    if lt > 3.4:
        d.rectangle((18, 222, W - 19, 300), outline=GOLD2)
        tc(d, 232, '펄스 · 폭 · 간격', fM, GOLD)
        tc(d, 252, '원곡 가수는 셋을', fM, CREAM)
        tc(d, 270, '어떻게 섞었는지 들어보세요', fM, CREAM)

scenes = [
    dict(dur=6.5, draw=intro, cap=['바이브레이션은', '세 가지를 따로 조절할 수 있어요']),
    dict(dur=9, draw=compare(0, P(5.5, 30, 0.04), P(5.5, 30, 0.5), '펄스 약하게', '펄스 강하게'), cap=['① 펄스: 소리의 세기가 출렁여요', '음높이는 같고, 세기만 달라요']),
    dict(dur=9, draw=compare(1, P(5.5, 18, 0.08), P(5.5, 90, 0.08), '폭 좁게', '폭 넓게'), cap=['② 폭: 음높이가 오르내리는 크기', '좁으면 단정하게, 넓으면 진하게']),
    dict(dur=9, draw=compare(2, P(4.0, 45, 0.1), P(7.2, 45, 0.1), '간격 넓게 (느리게)', '간격 좁게 (빠르게)'), cap=['③ 간격: 흔들리는 빠르기', '느리면 여유, 빠르면 긴장감']),
    dict(dur=8.5, draw=outro, cap=['세 가지를 섞어서 곡에 맞춰요', '레슨에서 하나씩 나눠 연습해요']),
]
ev = [(0.6, snd(P(5.5, 0, 0)), 1), (3.4, snd(P(5.5, 45, 0.25)), 1)]
t0 = 6.5
for pa, pb in [(P(5.5, 30, 0.04), P(5.5, 30, 0.5)), (P(5.5, 18, 0.08), P(5.5, 90, 0.08)), (P(4.0, 45, 0.1), P(7.2, 45, 0.1))]:
    ev += [(t0 + 1.0, snd(pa), 1), (t0 + 4.6, snd(pb), 1)]; t0 += 9
ev += [(t0 + 0.6, snd(P(5.5, 50, 0.25, onset=0.5)), 1)]
print(render('02_바이브레이션', 2, '바이브레이션', scenes, ev))
