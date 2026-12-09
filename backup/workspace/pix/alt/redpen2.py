"""빨간펜 레슨 #2 삑사리 나는 자리 (1080x1920, 30fps). 내용은 캐러셀 3편(선생님 자료 기반)과 같음."""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt'); sys.path.insert(0, '/home/claude/pix/lesson')
import redpen as R
from redpen import *
from bgm import piano

R.EP[:] = ['#2', '삑사리 나는 자리']; R.PAPER_IM = R._paper(); R.NSC = 4
NOTE_HZ = {n: 440 * 2 ** ((m - 69) / 12) for n, m in zip('CDEFGABc', (60, 62, 64, 65, 67, 69, 71, 72))}
NAMES = dict(zip('CDEFGABc', ['도', '레', '미', '파', '솔', '라', '시', '도']))

def keyboard(pp, x, y, w, h, lit=(), zone_t=0.0, names=True, octave=False):
    d = ImageDraw.Draw(pp); kw = w / 8
    for i, n in enumerate('CDEFGABc'):
        x0 = x + i * kw
        d.rectangle((x0, y, x0 + kw - 4, y + h), fill=(255, 196, 120) if n in lit else ((255, 236, 140) if (zone_t > 0 and n in 'FGA') else (255, 255, 255)), outline=INK, width=3)
        if names: d.text((x0 + kw / 2, y + h - 64), NAMES[n], font=BAT(44), fill=INK, anchor='ma')
        if octave and n in 'FGA': d.text((x0 + kw / 2, y + h + 22), f'{n}4', font=BATR(38), fill=(120, 126, 140), anchor='ma')
    for i in (0, 1, 3, 4, 5):
        bx = x + (i + 1) * kw - kw * 0.3
        d.rectangle((bx, y, bx + kw * 0.56, y + h * 0.58), fill=INK)

def ellipse(cx, cy, rx, ry): return R.ellipse_pts(cx, cy, rx, ry, 46)

def s_hook(lt, fi, T):
    pp = R.PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 160), '노래방 삑사리,', font=BAT(100), fill=INK, anchor='ma')
    d.text((PW // 2, 300), '항상 여기서 나죠?', font=BAT(100), fill=INK, anchor='ma')
    lit = [n for i, n in enumerate('CDEFGABc') if 0.4 + i * 0.26 <= lt < 0.4 + i * 0.26 + 0.24]
    lit += [n for k, n in enumerate('FGA') if 3.3 + k * 0.36 <= lt < 3.3 + k * 0.36 + 0.32]
    keyboard(pp, 110, 520, 760, 330, lit, (lt - 2.8) / 0.5)
    pen_path(pp, ellipse(110 + 95 * 4.5, 690, 190, 230), (lt - 2.7) / 0.6)
    return R.frame(pp, 0, ['삑사리는 아무 데서나 안 나요', '자리가 거의 정해져 있어요'], lt, fi, T, 0.03, 5.6)

def s_zone(lt, fi, T):
    pp = R.PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '파(F4) ~ 라(A4)', font=BAT(92), fill=INK, anchor='ma')
    d.text((PW // 2, 270), '보통 이 근처에서 뒤집혀요', font=BATR(48), fill=(110, 116, 130), anchor='ma')
    lit = [n for k, n in enumerate('FGA') if 0.6 + k * 0.4 <= lt < 0.6 + k * 0.4 + 0.36]
    keyboard(pp, 110, 380, 760, 340, lit, 1.0, octave=True)
    kw = 95
    pen_path(pp, [(110 + kw * 3, 790), (110 + kw * 3, 815), (110 + kw * 6 - 4, 815), (110 + kw * 6 - 4, 790)], (lt - 1.8) / 0.5, 8)
    ink_text(pp, (PW // 2, 830), '말하는 음역보다 조금 위', PEN(86), RED, (lt - 2.4) / 0.7, 'ma')
    if lt > 3.6: d.text((PW // 2, 960), '사람마다 조금씩 달라요', font=BATR(44), fill=(110, 116, 130), anchor='ma')
    return R.frame(pp, 1, ['보통 파(F4)~라(A4) 근처', '흉성만으로 버거워지는 자리예요'], lt, fi, T, 0.03, 6.5)

def s_why(lt, fi, T):
    pp = R.PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '왜 뒤집힐까?', font=BAT(86), fill=INK, anchor='ma')
    for k, (y0, title) in enumerate(((300, '한 번에 바뀌면'), (640, '조금씩 섞이면'))):
        d.text((140, y0), title, font=BAT(56), fill=INK)
        d.line((140, y0 + 90, 140, y0 + 290), fill=(150, 156, 168), width=3); d.line((140, y0 + 290, 880, y0 + 290), fill=(150, 156, 168), width=3)
        d.text((150, y0 + 300), '낮은 음', font=BATR(36), fill=(120, 126, 140)); d.text((880, y0 + 300), '높은 음', font=BATR(36), fill=(120, 126, 140), anchor='ra')
        d.text((150, y0 + 84), '두성 비율', font=BATR(34), fill=(120, 126, 140))
    step = [(150, 590), (480, 590), (520, 590), (520, 420), (870, 420)]
    pen_path(pp, step, (lt - 0.6) / 0.9)
    if lt > 1.7: ink_text(pp, (600, 300), '뒤집혀요', PEN(90), RED, (lt - 1.7) / 0.5)
    slide = [(150 + i * 18, 930 - 170 / (1 + math.exp(-(i * 18 - 360) / 70))) for i in range(41)]
    pen_path(pp, slide, (lt - 2.6) / 1.0)
    if lt > 3.8: ink_text(pp, (600, 640), '이어져요', PEN(90), RED, (lt - 3.8) / 0.5)
    return R.frame(pp, 2, ['흉성으로 버티다 한 번에 놓으면', '비율이 확 뒤집혀요'], lt, fi, T, 0.03, 6.5)

def s_practice(lt, fi, T):
    pp = R.PAPER_IM.copy(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '연습 두 가지', font=BAT(86), fill=INK, anchor='ma')
    d.text((140, 300), '① 위에서 아래로', font=BAT(62), fill=INK)
    lit = [n for k, n in enumerate('AGFED') if 0.8 + k * 0.35 <= lt < 0.8 + k * 0.35 + 0.32]
    pen_path(pp, [(640, 330), (870, 470)], (lt - 0.8) / 1.6, 9)
    pen_path(pp, [(830, 432), (870, 470), (815, 474)], (lt - 2.3) / 0.25, 9, False)
    ink_text(pp, (140, 400), '가벼운 두성 그대로 내려오기', PEN(80), RED, (lt - 1.2) / 0.8)
    if lt > 2.8:
        d.text((140, 600), '② 한 음에서 작게, 크게, 작게', font=BAT(60), fill=INK)
        pen_path(pp, [(880, 740), (510, 695), (140, 740), (510, 785), (880, 740)], (lt - 3.1) / 1.2)
        ink_text(pp, (140, 840), '두 소리를 섞는 감각', PEN(84), RED, (lt - 4.4) / 0.7)
    return R.frame(pp, 3, ['위에서 아래로, 모양 그대로', '한 음에서 작게, 크게, 다시 작게'], lt, fi, T, 0.03, 6.5)

SC = [(5.6, s_hook), (6.5, s_zone), (6.5, s_why), (6.5, s_practice), (3.6, R.endcard)]
starts = np.cumsum([0] + [s[0] for s in SC]); O = dict(zip(['hook', 'zone', 'why', 'pr', 'end'], starts))
P = lambda n, dur=0.6, v=0.9: piano(NOTE_HZ[n], dur, v)
VOICE = [(O['hook'] + 0.4 + i * 0.26, P(n, 0.5), 0.55) for i, n in enumerate('CDEFGABc')]
VOICE += [(O['hook'] + 3.3 + k * 0.36, P(n), 0.8) for k, n in enumerate('FGA')]
VOICE += [(O['zone'] + 0.6 + k * 0.4, P(n, 0.8), 0.8) for k, n in enumerate('FGA')]
VOICE += [(O['pr'] + 0.8 + k * 0.35, P(n, 0.5), 0.6) for k, n in enumerate('AGFED')]
SFX = [(O['end'], sfx_pop(), 0.7)]
SFX += [(O[k], sfx_swipe(), 0.6) for k in ('zone', 'why', 'pr', 'end')]
SFX += [(O['hook'] + 2.7, sfx_pen(0.6), 0.8), (O['zone'] + 1.8, sfx_pen(0.5), 0.7), (O['zone'] + 2.4, sfx_pen(0.7), 0.6),
        (O['why'] + 0.6, sfx_pen(0.9), 0.8), (O['why'] + 1.7, sfx_pen(0.5), 0.6), (O['why'] + 2.6, sfx_pen(1.0), 0.8), (O['why'] + 3.8, sfx_pen(0.5), 0.6),
        (O['pr'] + 0.8, sfx_pen(1.0), 0.7), (O['pr'] + 1.2, sfx_pen(0.8), 0.6), (O['pr'] + 3.1, sfx_pen(1.2), 0.8), (O['pr'] + 4.4, sfx_pen(0.7), 0.6)]

if __name__ == '__main__':
    total = float(starts[-1])
    if len(sys.argv) > 1:
        picks = [(0, 1.8), (1, 4.0), (2, 4.5), (3, 5.0), (4, 5.6), (5, 2.0)]
        sh = Image.new('RGB', (360 * len(picks), 640))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((360, 640)), (j * 360, 0))
        sh.save('/tmp/rp2_prev.png'); sys.exit()
    print(encode('/home/claude/out/삑사리/빨간펜레슨_2_삑사리나는자리.mp4', SC, total, mix(total, VOICE, SFX)), total)
