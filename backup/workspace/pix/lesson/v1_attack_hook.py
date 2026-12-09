"""기존 01_어택타이밍(쇼츠용) 그대로 + 첫 5초만 후킹 장면으로 교체. 릴스·쇼츠 공용."""
import sys; sys.path.insert(0, '/home/claude/pix/lesson')
src = open('/home/claude/pix/lesson/v1_attack.py').read()
src = src.replace("print(render('01_어택타이밍', 1, '어택 타이밍', scenes, ev))", "")
exec(src)
fH = font(33)

def hook(d, lt, T):
    # 첫 프레임부터 큰 질문 + 바로 소리
    tc(d, 76, '이 두 소리,', fH, CREAM)
    tc(d, 118, '뭐가 달라요?', fH, GOLD)
    for i, (env, col, lab, st, D_) in enumerate(((front, GOLD, 'A', 0.2, DA), (back, TEAL, 'B', 2.3, DB))):
        x = 24 + i * 116
        prog = min(1, max(0, (lt - st) / D_)) if lt >= st else 0
        on = st <= lt < st + D_
        sh(d, (x + 50, 170), lab, fT, CREAM if on else col, 'ma')
        env_bars(d, x, 296, 100, 96, env, prog, col, 4)

scenes[0] = dict(dur=5, draw=hook, cap=["같은 '어' 한 글자인데", '느낌이 완전히 달라요'])
ev = [(0.2, A, 1), (2.3, B, 1)] + ev
print(render('쇼츠_릴스_어택타이밍_새폰트', 1, '어택 타이밍', scenes, ev, outdir='/home/claude/out/어택타이밍'))
