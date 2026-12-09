"""예감 녹음실 #3 발성은 노래의 재료 (1080x1920, 30fps).
근거: 발성 요소(호흡·성구·공명, day03 자료), 연주 요소(어택·강약·박자·발음·숨, 캐러셀 5편). 증명은 선생님 실제 녹음 A/B."""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt')
import studio2 as S
from studio2 import *

S.EP[:] = ['#3', '발성은 노래의 재료']
TAKES = S.tracks
AH = TY1 - TY0; GX0, GX1 = 300, 1000
BODY = [None]
S.tracks = lambda lt, plays, solo, mute, hl, marks, stamps: BODY[0](lt, plays, solo, mute, hl, marks, stamps)

def lane_head(d, y, h, name, sub, col):
    d.rectangle((0, y, W, y + h), fill=LANE); d.rectangle((0, y, GX0 - 20, y + h), fill=HEAD)
    d.rectangle((0, y, 10, y + h), fill=col)
    d.text((30, y + 18), name, font=NB(40), fill=TXT)
    if sub: d.text((30, y + 72), sub, font=NB(28), fill=DIMT)

def materials(lt, *a):
    im = Image.new('RGB', (W, AH), WIN); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45)); d.text((20, 6), '재료 트랙', font=NB(26), fill=DIMT)
    rows = (('호흡', '몸통', (120, 200, 150)), ('성구', '성대', C1), ('공명', '성도', C2))
    for i, (name, sub, col) in enumerate(rows):
        y = 60 + i * 176; lane_head(d, y, 160, name, sub, col)
        t = (lt - 0.4 - i * 0.7) / 0.5
        if t > 0:
            x1 = GX0 + (GX1 - GX0) * ease(t)
            body = tuple(int(c * 0.3 + LANE[j] * 0.7) for j, c in enumerate(col))
            d.rounded_rectangle((GX0, y + 14, x1, y + 146), radius=10, fill=body, outline=col, width=3)
            if t >= 1:
                wv = wave_img('A', TA, GX1 - GX0 - 20, 100, tuple(int(c * 0.8 + 50) for c in col) + (255,))
                im.paste(wv, (GX0 + 10, y + 30), wv); d = ImageDraw.Draw(im)
                d.text((GX1 - 16, y + 20), '재료', font=NB(28), fill=col, anchor='ra')
    return im

PERF = ('어택', '강약', '박자', '발음', '숨')
def performance(lt, *a):
    im = Image.new('RGB', (W, AH), WIN); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45)); d.text((20, 6), '보컬 트랙 + 연주', font=NB(26), fill=DIMT)
    lane_head(d, 50, 130, '보컬', '재료', C1)
    body = tuple(int(c * 0.3 + LANE[j] * 0.7) for j, c in enumerate(C1))
    d.rounded_rectangle((GX0, 62, GX1, 170), radius=10, fill=body, outline=C1, width=3)
    wv = wave_img('A', TA, GX1 - GX0 - 20, 90, (250, 250, 250, 255)); im.paste(wv, (GX0 + 10, 72), wv); d = ImageDraw.Draw(im)
    for i, name in enumerate(PERF):
        y = 190 + i * 80; on = lt > 0.5 + i * 0.75
        d.rectangle((0, y, W, y + 74), fill=LANE if on else (40, 45, 52)); d.rectangle((0, y, GX0 - 20, y + 74), fill=HEAD)
        d.rectangle((0, y, 10, y + 74), fill=GOLD if on else (70, 76, 86))
        d.text((30, y + 16), name, font=NB(36), fill=TXT if on else (100, 108, 118))
        if not on: continue
        t = ease((lt - 0.5 - i * 0.75) / 0.6); xr = GX0 + (GX1 - GX0) * t
        if name == '어택':
            for k in range(3):
                x = GX0 + 40 + k * 260
                if x < xr: d.polygon([(x, y + 62), (x + 18, y + 12), (x + 36, y + 62)], fill=GOLD)
        elif name == '강약':
            pts = [(GX0 + u, y + 40 - 26 * math.sin(u / 70)) for u in range(0, int(xr - GX0), 6)]
            if len(pts) > 1: d.line(pts, fill=GOLD, width=5)
        elif name == '박자':
            for k in range(17):
                x = GX0 + k * (GX1 - GX0) / 16
                if x < xr: d.line((x, y + (14 if k % 4 == 0 else 34), x, y + 62), fill=GOLD, width=4 if k % 4 == 0 else 2)
        elif name == '발음':
            for k in range(6):
                x = GX0 + 20 + k * 112
                if x + 70 < xr: d.rounded_rectangle((x, y + 18, x + 70, y + 56), radius=8, fill=GOLD)
        else:
            for x in (GX0 + 250, GX0 + 560):
                if x < xr: d.text((x, y + 8), 'V', font=DH(60), fill=GOLD, anchor='ma')
    return im

def s_hook(lt, fi, T):
    BODY[0] = TAKES
    talk = "같은 목소리, 같은 '어'예요." if lt < 4.6 else '근데 왜 다르게 들릴까요?'
    return S.screen(lt, fi, T, ('발성 좋은데', '노래는 밋밋하다면?'), talk, ['소리는 좋은데 노래가 밋밋하다면', '재료만 있고 연주가 없는 거예요'],
                    plays=[(0.4, TA), (2.5, TB)])

def s_mat(lt, fi, T):
    BODY[0] = materials
    talk = '호흡, 성구, 공명.' if lt < 3.0 else '여기까지는 재료예요.'
    return S.screen(lt, fi, T, ('발성은', '노래의 재료'), talk, ['호흡, 성구, 공명', '좋은 소리를 만드는 재료예요'])

def s_perf(lt, fi, T):
    BODY[0] = performance
    talk = '여기서부터가 노래예요.' if lt < 4.3 else '재료를 어떻게 쓰느냐죠.'
    return S.screen(lt, fi, T, ('노래는', '재료로 하는 연주'), talk, ['어택, 강약, 박자, 발음, 숨', '이걸 다루는 게 노래 실력이에요'])

def s_proof(lt, fi, T):
    BODY[0] = TAKES
    mk = (((GX0 + GX1) / 2 - 120, '재료 같음') if lt > 0.3 else None, ((GX0 + GX1) / 2 - 120, '커지는 자리만 다름') if lt > 2.4 else None)
    hl = ((0.0, 0.42) if lt > 2.4 else None, (0.55, 0.97) if lt > 2.4 else None)
    talk = '재료는 똑같아요.' if lt < 2.4 else '곡의 분위기에 따라 골라 써요.'
    return S.screen(lt, fi, T, ('재료는 같고', '연주만 달라요'), talk, ["같은 목소리, 같은 '어'", '어디서 키우느냐만 달라요'],
                    plays=[(0.4, TA), (2.6, TB)], marks=mk, hl=hl)

SC = [(5.8, s_hook), (6.4, s_mat), (7.0, s_perf), (6.6, s_proof), (3.6, S.endcard)]
starts = np.cumsum([0] + [s[0] for s in SC]); O = dict(zip(['hook', 'mat', 'perf', 'proof', 'end'], starts))
VOICE = [(O['hook'] + 0.4, TA, 1), (O['hook'] + 2.5, TB, 1), (O['proof'] + 0.4, TA, 0.9), (O['proof'] + 2.6, TB, 0.9)]
SFX = [(O['end'], sfx_pop(), 0.7)] + [(O[k], sfx_swipe(), 0.6) for k in ('mat', 'perf', 'proof', 'end')]
SFX += [(O[k] + 0.05, sfx_beep(), 0.5) for k in ('hook', 'mat', 'perf', 'proof')]
SFX += [(O['mat'] + 0.4 + i * 0.7, sfx_click(), 0.8) for i in range(3)] + [(O['perf'] + 0.5 + i * 0.75, sfx_click(), 0.8) for i in range(5)]

if __name__ == '__main__':
    total = float(starts[-1])
    if len(sys.argv) > 1:
        picks = [(0, 3.0), (1, 4.0), (2, 5.5), (3, 4.0), (4, 2.0)]
        sh = Image.new('RGB', (360 * len(picks), 640))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((360, 640)), (j * 360, 0))
        sh.save('/tmp/st3_prev.png'); sys.exit()
    print(encode('/home/claude/out/발성은재료/예감녹음실_3_발성은노래의재료.mp4', SC, total, mix(total, VOICE, SFX)), total)
