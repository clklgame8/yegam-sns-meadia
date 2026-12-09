"""인스타 릴스: 어택 타이밍 (29초, 1080x1920). instagram-agent reel 모드로 짠 구성."""
import sys; sys.path.insert(0, '/home/claude/pix/lesson')
import lib
lib.BG = (36, 46, 60); lib.PANEL = (26, 32, 44)   # 캐러셀과 같은 '밤 무대' 남색으로 통일
from attack_common import *

def hook(d, lt, T):
    # 첫 프레임부터 움직임: A, B 실제 녹음이 차례로 재생되며 막대가 차오름
    tc(d, 74, '실제 목소리, 두 번', fM, CREAM)
    for i, (env, col, lab, st, D_) in enumerate(((front, GOLD, 'A', 0.3, DA), (back, TEAL, 'B', 2.1, DB))):
        x = 24 + i * 116
        prog = min(1, max(0, (lt - st) / D_)) if lt >= st else 0
        sh(d, (x + 50, 112), lab, fT, col, 'ma')
        env_bars(d, x, 260, 100, 110, env, prog, col, 4)
    if lt > 2.0: tc(d, 278, '어느 쪽이 더 아련하게?', fM, GOLD)

def payoff(d, lt, T):
    tc(d, 80, '앞일까, 뒤일까?', fT, CREAM)
    env_bars(d, 30, 210, 96, 70, front, 1, GOLD, 3)
    env_bars(d, 144, 210, 96, 70, back, 1, TEAL, 3)
    sh(d, (78, 218), '앞 어택', fS, GOLD, 'ma'); sh(d, (192, 218), '뒤 어택', fS, TEAL, 'ma')
    if lt > 1.2:
        d.rectangle((22, 244, W - 23, 300), fill=(40, 36, 30), outline=GOLD)
        tc(d, 254, '원곡 가수는', fM, CREAM)
        tc(d, 274, '어디서 키울까?', fM, GOLD)

scenes = [
    dict(dur=4.5, draw=hook, cap=['A와 B, 같은 \'어\' 한 글자', '어느 쪽이 더 아련하게 들려요?']),
    dict(dur=6, draw=single(front, PK_F, GOLD, 'A. 앞 어택', '단단하고 또렷하게 들려요', DA), cap=['A. 앞 어택', '들어가자마자 크게, 그리고 풀어줘요']),
    dict(dur=6.5, draw=single(back, PK_B, TEAL, 'B. 뒤 어택', '밀어 올리듯 감정이 실려요', DB), cap=['B. 뒤 어택', '작게 들어가서 뒤에서 차올라요']),
    dict(dur=7, draw=s5, cap=['가사의 뜻에 맞춰 골라요', '단호하면 앞, 아련하면 뒤']),
    dict(dur=5, draw=payoff, cap=['정답은 곡이 정해요', '저장해 두고 원곡에서 찾아보세요']),
]
A, B = TA, TB
ev = [(0.3, A, 1), (2.1, B, 1),
      (4.5 + 1.0, A, 1), (4.5 + 4.0, A, 1),
      (10.5 + 1.0, B, 1), (10.5 + 4.0, B, 1),
      (17 + 1.4, A, 0.8), (17 + 3.2, B, 0.8)]
print(lib.render('IG릴스_어택타이밍', 1, '어택 타이밍', scenes, ev, outdir='/home/claude/out/어택타이밍'))
