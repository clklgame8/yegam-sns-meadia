from lib import *
HZ = 220; D = 1.8
def env(p): return min(1, p / 0.03) * (0.85 if p < 0.92 else 0.85 * (1 - (p - 0.92) / 0.08 * 0.6))
def direct(p): return 0.0
def bendA(p):
    t = p * D
    if t < 0.35: return -2.0
    if t < 0.8: return -2.0 + 2.0 * (0.5 - 0.5 * math.cos(math.pi * (t - 0.35) / 0.45))
    return 0.0
def bendB(p):
    t = p * D
    return -1.6 + 1.6 * (t / 0.07) if t < 0.07 else 0.0
LAB = [(0, '목표 음'), (-2, '출발 음')]

def row(d, y, label, fn, prog, col, active, br=None):
    sh(d, (18, y), label, fM, col if active else GREY)
    pitch_graph(d, 64, y + 18, 180, 62, fn, prog, -2.6, 0.6, col, grid=True, labels=LAB)
    if br and prog >= 1:
        a, b, txt = br
        x0 = 64 + int(a / D * 179); x1 = 64 + int(b / D * 179); yy = y + 88
        d.line((x0, yy, x1, yy), fill=CREAM); d.line((x0, yy - 3, x0, yy), fill=CREAM); d.line((x1, yy - 3, x1, yy), fill=CREAM)
        sh(d, (x0, yy + 3), txt, fS, CREAM)

def prog_of(lt, st): return min(1, max(0, (lt - st) / D)) if lt >= st else 0

def intro(d, lt, T):
    row(d, 76, '바로 꽂기', direct, prog_of(lt, 0.6), GREY if lt > 2.8 else CREAM, lt < 2.8)
    row(d, 190, '밴딩', bendA, prog_of(lt, 3.0), GOLD, lt >= 3.0)

def single(fn, col, label, desc, br):
    def f(d, lt, T):
        pr = prog_of(lt, 1.0) if lt < 4.0 else prog_of(lt, 4.0)
        row(d, 90, label, fn, pr, col, True, br)
        if lt > 3.0: tc(d, 250, desc, fM, col)
    return f

def comp(d, lt, T):
    row(d, 76, 'A. 구분되는 밴딩', bendA, prog_of(lt, 0.8), GOLD, True, (0, 0.8, '꺾는 길이: 길게'))
    row(d, 190, 'B. 짧게 붙는 밴딩', bendB, prog_of(lt, 3.4), TEAL, lt >= 3.4, (0, 0.12, '꺾는 길이: 아주 짧게'))

def outro(d, lt, T):
    items = ['① 어디서 꺾는지', '② 얼마나 아래에서 출발하는지', '③ 얼마나 길게 올라가는지']
    tc(d, 84, '원곡에서 들어볼 세 가지', fM, GOLD)
    for i, s in enumerate(items):
        if lt > 0.6 + i * 0.9: sh(d, (28, 116 + i * 30), s, fM, CREAM)
    if lt > 3.6:
        d.rectangle((22, 230, W - 23, 296), outline=GOLD2)
        tc(d, 242, '들은 그대로 따라 하고,', fM, CREAM)
        tc(d, 262, '안 되면 내 방법을 찾아요', fM, GOLD)

scenes = [
    dict(dur=6.5, draw=intro, cap=['밴딩: 아래에서 음을 밀어 올려요', '같은 밴딩도 길이에 따라 달라요']),
    dict(dur=7.5, draw=single(bendA, GOLD, 'A. 구분되는 밴딩', '꺾는 맛이 또렷하게 살아요', (0, 0.8, '출발 음이 들려요')), cap=['A. 구분되는 밴딩', '출발 음이 들리고, 올라가는 길이 보여요']),
    dict(dur=7.5, draw=single(bendB, TEAL, 'B. 짧게 붙는 밴딩', '꾸밈음처럼 한 음에 붙어요', (0, 0.12, '아주 짧게 스쳐요')), cap=['B. 짧게 붙는 밴딩', '살짝 스치고 바로 목표 음으로']),
    dict(dur=7.5, draw=comp, cap=['같은 밴딩, 다른 느낌', '곡의 분위기에 맞게 골라 써요']),
    dict(dur=8, draw=outro, cap=['밴딩도 원곡부터', '레슨에서 길이까지 같이 맞춰요']),
]
S = lambda fn: note(D, HZ, env, '아', pitch_fn=fn)
ev = [(0.6, S(direct), 1), (3.0, S(bendA), 1),
      (6.5 + 1.0, S(bendA), 1), (6.5 + 4.0, S(bendA), 1),
      (14 + 1.0, S(bendB), 1), (14 + 4.0, S(bendB), 1),
      (21.5 + 0.8, S(bendA), 1), (21.5 + 3.4, S(bendB), 1)]
print(render('03_밴딩', 3, '밴딩', scenes, ev))
