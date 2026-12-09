"""예감 녹음실 #2 삑사리 나는 자리 (1080x1920, 30fps). 가이드 멜로디(피아노 롤) + 흉성/두성 비율 오토메이션."""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt'); sys.path.insert(0, '/home/claude/pix/lesson')
import studio2 as S
from studio2 import *
from bgm import piano

S.EP[:] = ['#2', '삑사리 나는 자리']
NOTES = 'CDEFGABc'; NAME = dict(zip(NOTES, ['도', '레', '미', '파', '솔', '라', '시', '도']))
HZ = {n: 440 * 2 ** ((m - 69) / 12) for n, m in zip(NOTES, (60, 62, 64, 65, 67, 69, 71, 72))}
AH = TY1 - TY0; GX0, GX1 = 150, 1000; RY0, RH = 64, 62
def ry(n): return RY0 + (7 - NOTES.index(n)) * RH

def roll(lt, melody, t0, step, zone=0.0, zone_lab=False, vol=None):
    im = Image.new('RGB', (W, AH), WIN); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45)); d.text((20, 6), '가이드 멜로디', font=NB(26), fill=DIMT)
    for i in range(9):
        x = GX0 + (GX1 - GX0) * i / 8; d.line((x, 30, x, 44), fill=DIMT, width=2)
    for n in NOTES:
        y = ry(n)
        d.rectangle((0, y, GX0 - 10, y + RH - 2), fill=(236, 236, 236) if n not in 'FGA' or zone <= 0 else (255, 214, 214))
        d.text((GX0 - 26, y + 12), NAME[n], font=NB(30), fill=(30, 30, 30), anchor='ra')
        d.rectangle((GX0, y, GX1, y + RH - 2), fill=LANE if NOTES.index(n) % 2 else (52, 58, 67))
    if zone > 0:
        ov = Image.new('RGBA', (int((GX1 - GX0) * ease(zone)) + 1, RH * 3 - 2), REC + (70,))
        im.paste(ov, (GX0, ry('A')), ov); d = ImageDraw.Draw(im)
        d.rectangle((GX0, ry('A'), GX0 + (GX1 - GX0) * ease(zone), ry('F') + RH - 2), outline=REC, width=4)
        if zone_lab and zone >= 1:
            d.rounded_rectangle((GX1 - 330, ry('A') - 50, GX1, ry('A') - 6), radius=8, fill=REC)
            d.text((GX1 - 165, ry('A') - 48), '파(F4) ~ 라(A4)', font=NB(32), fill=(255, 255, 255), anchor='ma')
    head = None; x = GX0 + 10; pps = (GX1 - GX0 - 20) / sum(b for _, b in melody)
    tt = t0
    for n, b in melody:
        w = b * pps; on = tt <= lt < tt + b * step
        inz = zone > 0 and n in 'FGA'
        col = (255, 196, 120) if on else ((236, 120, 110) if inz else (120, 200, 150))
        d.rounded_rectangle((x + 3, ry(n) + 6, x + w - 3, ry(n) + RH - 8), radius=8, fill=col, outline=(20, 20, 20), width=2)
        if on: head = x + w * (lt - tt) / (b * step)
        x += w; tt += b * step
    if vol is not None:   # 한 음 위의 볼륨 오토메이션 (작게-크게-작게)
        pts = [(GX0 + 10 + (GX1 - GX0 - 20) * i / 40, ry('G') - 30 - 150 * math.sin(math.pi * i / 40)) for i in range(41)]
        k = int(41 * ease(vol))
        if k > 1: d.line(pts[:k], fill=GOLD, width=6, joint='curve')
        for p in pts[:k][::8]: d.ellipse((p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7), fill=GOLD)
        if vol >= 1: d.text((GX0 + 20, ry('G') - 74), '볼륨', font=NB(28), fill=GOLD)
    if head: d.line((head, 44, head, AH), fill=(255, 255, 255), width=3)
    return im

def stamp(im, text, col, cx, cy, t):
    if t <= 0: return
    s = 1 + 0.8 * (1 - ease(t / 0.18))
    st = Image.new('RGBA', (320, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 314, 144), radius=14, outline=col, width=10); sd.text((160, 18), text, font=DH(104), fill=col, anchor='ma')
    st = st.rotate(-8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * s), int(st.height * s)))
    im.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), st)

def automation(lt, mode_t):
    """흉성/두성 두 레인의 비율 곡선. 0..1 = 한 번에 바뀜, 이후 = 조금씩 섞임"""
    im = Image.new('RGB', (W, AH), WIN); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45))
    for i, n in enumerate(NOTES):
        x = GX0 + (GX1 - GX0) * (i + 0.5) / 8; d.text((x, 6), NAME[n], font=NB(26), fill=DIMT, anchor='ma')
    lanes = (('흉성', C1, 64), ('두성', C2, 324))
    smooth = lt >= 3.4
    for k, (name, col, y) in enumerate(lanes):
        d.rectangle((0, y, W, y + 240), fill=LANE); d.rectangle((0, y, GX0 - 10, y + 240), fill=HEAD)
        d.rectangle((0, y, 10, y + 240), fill=col); d.text((30, y + 20), name, font=NB(40), fill=TXT)
        d.text((30, y + 80), '비율', font=NB(28), fill=DIMT)
        prog = (lt - 0.3) / 2.0 if not smooth else (lt - 3.4) / 2.0
        n = 60; pts = []
        for i in range(int((n + 1) * ease(prog))):
            u = i / n; x = GX0 + 10 + (GX1 - GX0 - 20) * u
            if not smooth: v = 1.0 if u < 0.69 else 0.0
            else: v = 1 / (1 + math.exp((u - 0.62) / 0.09))
            if k == 1: v = 1 - v
            pts.append((x, y + 30 + (1 - v) * 180))
        if len(pts) > 1: d.line(pts, fill=col, width=6)
        for p in pts[::10]: d.ellipse((p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8), fill=col)
    if not smooth:
        stamp(im, '다시', REC, 790, 300, lt - 2.5)
    else:
        stamp(im, 'OK', OK, 790, 300, lt - 5.6)
    return im

BODY = [None]
S.tracks = lambda lt, plays, solo, mute, hl, marks, stamps: BODY[0](lt)

MEL = [('D', 1), ('E', 1), ('F', 1), ('G', 1), ('A', 2), ('G', 1), ('E', 1)]; STEP = 0.36
def s_hook(lt, fi, T):
    BODY[0] = lambda l: roll(l, MEL, 0.4, STEP, (lt - 3.5) / 0.5, True)
    talk = '가이드부터 들어볼게요.' if lt < 3.5 else '여기, 파부터 조심할게요.'
    return S.screen(lt, fi, T, ('삑사리 나는 자리,', '정해져 있어요'), talk, ['노래방 삑사리, 항상 같은 데서 나죠?', '자리가 거의 정해져 있어요'],
                    plays=[(0.4, TB)], talking=True)

def s_zone(lt, fi, T):
    fga = [('F', 1), ('G', 1), ('A', 2)]
    BODY[0] = lambda l: roll(l, fga, 0.8, 0.45, 1.0, True)
    z = zoom_curve(lt, 2.4, 5.6, 1.18)
    talk = '보통 이 세 음이에요.' if lt < 2.6 else '흉성만으로 버거워지는 자리예요.'
    return S.screen(lt, fi, T, ('보통', '파(F4) ~ 라(A4)'), talk, ['말하는 음역보다 조금 위', '사람마다 조금씩 달라요'],
                    plays=[(0.8, TA)], zoom=(W / 2, z), talking=True)

def s_auto(lt, fi, T):
    BODY[0] = lambda l: automation(l, 0)
    talk = '한 번에 확 넘기면 뒤집혀요.' if lt < 3.4 else '조금씩 섞어서 갈게요.'
    ban = ('한 번에 넘기면', '뒤집혀요') if lt < 3.4 else ('조금씩 섞으면', '이어져요')
    return S.screen(lt, fi, T, ban, talk, ['흉성으로 버티다 한 번에 놓으면', '비율이 확 뒤집혀요'] if lt < 3.4 else ['흉성과 두성을 조금씩 섞으면', '한 목소리처럼 이어져요'],
                    talking=True)

DOWN = [('A', 1), ('G', 1), ('F', 1), ('E', 1), ('D', 2)]
def s_practice(lt, fi, T):
    if lt < 3.5:
        BODY[0] = lambda l: roll(l, DOWN, 0.6, 0.42, 1.0)
        talk = '위에서부터 내려올게요.'; ban = ('연습 1', '위에서 아래로')
        cap = ['가벼운 두성으로 높은 데서 시작', '모양 바꾸지 말고 그대로 내려와요']
    else:
        BODY[0] = lambda l: roll(l, [('G', 6)], 99, 1, 1.0, vol=(lt - 3.8) / 1.6)
        talk = '한 음에서 작게, 크게, 작게.'; ban = ('연습 2', '한 음에서 크게 작게')
        cap = ['커질 땐 흉성이 더 섞이고', '작아질 땐 두성 쪽으로']
    return S.screen(lt, fi, T, ban, talk, cap, plays=[(0.6, TB)], talking=True)

SC = [(5.8, s_hook), (6.5, s_zone), (7.2, s_auto), (7.4, s_practice), (3.6, S.endcard)]
starts = np.cumsum([0] + [s[0] for s in SC]); O = dict(zip(['hook', 'zone', 'auto', 'pr', 'end'], starts))
def mel_ev(t0, mel, step, v=0.7):
    out, t = [], t0
    for n, b in mel: out.append((t, piano(HZ[n], b * step + 0.25, 0.9), v)); t += b * step
    return out
VOICE = mel_ev(O['hook'] + 0.4, MEL, STEP) + mel_ev(O['zone'] + 0.8, [('F', 1), ('G', 1), ('A', 2)], 0.45, 0.8) + mel_ev(O['pr'] + 0.6, DOWN, 0.42)
SFX = [(O['end'], sfx_pop(), 0.7)]
SFX += [(O[k], sfx_swipe(), 0.6) for k in ('zone', 'auto', 'pr', 'end')]
SFX += [(O[k] + 0.05, sfx_beep(), 0.5) for k in ('hook', 'zone', 'auto', 'pr')]
SFX += [(O['hook'] + 3.5, sfx_beep(), 0.5), (O['zone'] + 2.6, sfx_beep(), 0.5), (O['auto'] + 3.4, sfx_beep(), 0.5), (O['pr'] + 3.5, sfx_beep(), 0.5)]
SFX += [(O['auto'] + 2.5, sfx_stamp(), 1.0), (O['auto'] + 5.6, sfx_stamp(), 1.0)]

if __name__ == '__main__':
    total = float(starts[-1])
    if len(sys.argv) > 1:
        picks = [(1, 2.0), (1, 5.0), (2, 4.5), (3, 2.9), (3, 6.4), (4, 2.0), (4, 6.2)]
        sh = Image.new('RGB', (360 * len(picks), 640))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((360, 640)), (j * 360, 0))
        sh.save('/tmp/st2_prev.png'); sys.exit()
    print(encode('/home/claude/out/삑사리/예감녹음실_2_삑사리나는자리.mp4', SC, total, mix(total, VOICE, SFX)), total)
