"""예감 녹음실 개념 시리즈 (쇼츠): mat=발성은 노래의 재료, pas=파사지오, app=아포지오. 어택 녹음은 쓰지 않음.
사용: python3 studio_concepts.py mat|pas|app [prev]"""
import sys, math
sys.path.insert(0, '/home/claude/pix/alt'); sys.path.insert(0, '/home/claude/pix/lesson')
import studio2 as S
from studio2 import *
import studio_ep3 as E3
import studio_ep2 as E2
from bgm import piano

BODY = [None]
S.tracks = lambda lt, plays, solo, mute, hl, marks, stamps: BODY[0](lt)
AH = TY1 - TY0; GX0, GX1 = 300, 1000

def scr(lt, fi, T, banner, talk, cap, **kw):
    return S.screen(lt, fi, T, banner, talk, cap, talking=True, **kw)

# ---------------- 1. 발성은 노래의 재료 ----------------
def perf_with_stamp(lt):
    im = E3.performance(10)
    E2.stamp(im, 'OK', OK, 800, 360, lt - 2.2)
    return im

def mat_hook(lt, fi, T):
    BODY[0] = lambda l: E3.performance(-10)
    talk = '소리는 좋은데…' if lt < 2.8 else '연주 트랙이 비어 있네요.'
    return scr(lt, fi, T, ('발성 연습만 1년,', '노래는 그대로?'), talk, ['소리는 좋은데 노래가 밋밋하다면', '재료만 있고 연주가 없는 거예요'])
def mat_mat(lt, fi, T):
    BODY[0] = E3.materials
    return scr(lt, fi, T, ('발성은', '노래의 재료'), '호흡, 성구, 공명.' if lt < 3.0 else '여기까지는 재료예요.', ['호흡, 성구, 공명', '좋은 소리를 만드는 재료예요'])
def mat_perf(lt, fi, T):
    BODY[0] = E3.performance
    return scr(lt, fi, T, ('노래는', '재료로 하는 연주'), '여기서부터가 노래예요.' if lt < 4.3 else '재료를 어떻게 쓰느냐죠.', ['어택, 강약, 박자, 발음, 숨', '이걸 다루는 게 노래 실력이에요'])
def mat_end(lt, fi, T):
    BODY[0] = perf_with_stamp
    return scr(lt, fi, T, ('발성은', '시작일 뿐이에요'), '곡의 분위기에 따라 연주가 달라져요.' if lt > 1.5 else '같은 재료로도',
               ['같은 재료로도 곡의 분위기에 따라', '완전히 다르게 부를 수 있어요'])

# ---------------- 2. 파사지오 ----------------
def pas_hook(lt, fi, T):
    BODY[0] = lambda l: E2.roll(l, E2.MEL, 0.4, E2.STEP, (lt - 3.5) / 0.5, True)
    talk = '가이드부터 들어볼게요.' if lt < 3.5 else '여기가 파사지오예요.'
    return scr(lt, fi, T, ('고음에서 소리 바뀌는 구간,', '이름이 있어요'), talk, ['파사지오(passaggio)', '흉성과 두성의 비율이 바뀌는 구간'])
def pas_mean(lt, fi, T):
    fga = [('F', 1), ('G', 1), ('A', 2)]
    BODY[0] = lambda l: E2.roll(l, fga, 0.8, 0.45, 1.0, True)
    z = zoom_curve(lt, 2.4, 5.4, 1.18)
    talk = "이탈리아어로 '통로'예요." if lt < 2.6 else '보통 파에서 라 근처예요.'
    return scr(lt, fi, T, ('파사지오', "'통로'라는 뜻"), talk, ['보통 파(F4)~라(A4) 근처', '사람마다 조금씩 달라요'], zoom=(W / 2, z))
def pas_auto(lt, fi, T):
    BODY[0] = lambda l: E2.automation(l, 0)
    if lt < 3.4: return scr(lt, fi, T, ('한 번에 넘기면', '뒤집혀요'), '한 번에 확 넘기면 뒤집혀요.', ['흉성으로 버티다 한 번에 놓으면', '비율이 확 뒤집혀요'])
    return scr(lt, fi, T, ('조금씩 섞으면', '이어져요'), '조금씩 섞어서 갈게요.', ['잘 부르는 사람은', '그 전부터 두성을 조금씩 섞어 가요'])
def pas_goal(lt, fi, T):
    BODY[0] = lambda l: E2.automation(10, 0)
    return scr(lt, fi, T, ('목표는 전환이 아니라', '하나의 목소리'), '처음부터 끝까지 한 목소리로.', ['목표는 매끄러운 전환이 아니라', '처음부터 끝까지 하나의 목소리'])

# ---------------- 3. 아포지오 ----------------
def lanes2(names, cols):
    im = Image.new('RGB', (W, AH), WIN); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 44), fill=(34, 38, 45)); d.text((20, 6), '호흡 세션', font=NB(26), fill=DIMT)
    for k, (name, col) in enumerate(zip(names, cols)):
        y = 64 + k * 260
        d.rectangle((0, y, W, y + 240), fill=LANE); d.rectangle((0, y, GX0 - 20, y + 240), fill=HEAD)
        d.rectangle((0, y, 10, y + 240), fill=col); d.text((30, y + 20), name[0], font=NB(40), fill=TXT)
        if name[1]: d.text((30, y + 80), name[1], font=NB(28), fill=DIMT)
    return im, d

def draw_curve(d, fn, y, prog, col, n=80):
    pts = []
    for i in range(int((n + 1) * ease(prog))):
        u = i / n; pts.append((GX0 + 10 + (GX1 - GX0 - 20) * u, y + 30 + (1 - fn(u)) * 180))
    if len(pts) > 1: d.line(pts, fill=col, width=6, joint='curve')
    return pts

def vib(d, y, prog, steady, col):
    """성대 진동: 일정하면 고른 파형, 흔들리면 크기가 들쭉날쭉"""
    n = 260; cy = y + 120
    for i in range(int(n * ease(prog))):
        u = i / n; x = GX0 + 10 + (GX1 - GX0 - 20) * u
        if steady: a = 70
        else: a = 95 * max(0.08, (1 - u * 1.3)) * (0.6 + 0.4 * math.sin(u * 37) * math.sin(u * 11))
        d.line((x, cy - abs(a) * abs(math.sin(i * 0.9)), x, cy + abs(a) * abs(math.sin(i * 0.9))), fill=col, width=2)

def app_hook_body(lt):
    im, d = lanes2((('들숨', '숨의 양'), ('', '')), (TEAL, C2))
    lvl = ease(lt / 2.4)
    x1 = GX0 + (GX1 - GX0) * lvl
    d.rounded_rectangle((GX0, 100, x1, 260), radius=12, fill=TEAL)
    d.text((GX1 - 10, 74), f'{int(lvl * 100)}%', font=MONO(40), fill=TXT, anchor='ra')
    if lt > 3.0:
        d.rectangle((0, 324, W, 564), fill=LANE); d.text((W // 2, 380), '중요한 건 양이 아니라', font=DH(70), fill=TXT, anchor='ma')
        d.text((W // 2, 470), '버티는 거예요', font=DH(80), fill=GOLD, anchor='ma')
    return im
def app_mean_body(lt):
    im, d = lanes2((('들숨 자세', '몸이 넓어진 상태'), ('호흡 압력', '일정하게')), (TEAL, C1))
    draw_curve(d, lambda u: 0.85 if u > 0.06 else 0.85 * u / 0.06, 64, (lt - 0.4) / 2.0, TEAL)
    draw_curve(d, lambda u: 0.6 if u > 0.08 else 0.6 * u / 0.08, 324, (lt - 1.6) / 2.0, C1)
    if lt > 2.6: d.text((GX1 - 10, 74), '유지', font=DH(48), fill=TEAL, anchor='ra')
    if lt > 3.8: d.text((GX1 - 10, 334), '일정', font=DH(48), fill=C1, anchor='ra')
    return im
def app_cmp_body(lt):
    good = lt >= 3.4
    im, d = lanes2((('호흡 압력', '세게 밀기' if not good else '기대서 버티기'), ('성대 진동', '')), (C1, C2))
    t0 = 0.3 if not good else 3.5
    if not good:
        draw_curve(d, lambda u: 0.95 * math.exp(-((u - 0.12) / 0.08) ** 2) + 0.25 * (1 - u), 64, (lt - t0) / 1.6, REC)
        vib(d, 324, (lt - t0) / 1.6, False, (230, 230, 230))
        E2.stamp(im, '다시', REC, 820, 300, lt - 2.4)
    else:
        draw_curve(d, lambda u: 0.6 if u > 0.08 else 0.6 * u / 0.08, 64, (lt - t0) / 1.6, OK)
        vib(d, 324, (lt - t0) / 1.6, True, (230, 230, 230))
        E2.stamp(im, 'OK', OK, 820, 300, lt - 5.4)
    return im

def app_hook(lt, fi, T):
    BODY[0] = app_hook_body
    return scr(lt, fi, T, ('숨 많이 마시면', '노래 잘 될까요?'), '숨부터 채워볼게요.' if lt < 3.0 else '양보다 중요한 게 있어요.', ['숨을 많이 마시는 것보다', '버티는 게 더 중요해요'])
def app_mean(lt, fi, T):
    BODY[0] = app_mean_body
    return scr(lt, fi, T, ('아포지오', "'기대다, 지지하다'"), '들숨 때 넓어진 자세 그대로.' if lt < 3.0 else '압력을 일정하게 유지해요.',
               ['들이마셨을 때 넓어진 몸의 자세를', '노래하는 동안 그대로 유지해요'])
def app_cmp(lt, fi, T):
    BODY[0] = app_cmp_body
    if lt < 3.4: return scr(lt, fi, T, ('세게 밀면', '흔들려요'), '세게 밀면 진동이 흔들려요.', ['숨을 세게 미는 게 아니라', '기대서 버티는 거예요'])
    return scr(lt, fi, T, ('기대서 버티면', '안정돼요'), '압력을 일정하게 갈게요.', ['압력이 일정하게 유지되면', '성대도 안정적으로 떨려요'])

EPS = {
    'mat': (['#3', '발성은 노래의 재료'], [(5.4, mat_hook), (6.4, mat_mat), (7.0, mat_perf), (6.0, mat_end), (3.6, S.endcard)], '예감녹음실_3_발성은노래의재료'),
    'pas': (['#4', '파사지오란?'], [(5.8, pas_hook), (6.0, pas_mean), (7.2, pas_auto), (5.6, pas_goal), (3.6, S.endcard)], '예감녹음실_4_파사지오'),
    'app': (['#5', '아포지오란?'], [(5.6, app_hook), (6.0, app_mean), (7.4, app_cmp), (3.6, S.endcard)], '예감녹음실_5_아포지오'),
}

if __name__ == '__main__':
    key = sys.argv[1]; ep, SC, name = EPS[key]; S.EP[:] = ep
    starts = np.cumsum([0] + [s[0] for s in SC]); total = float(starts[-1])
    if len(sys.argv) > 2:
        picks = [(i, d * f) for i, (d, _) in enumerate(SC) for f in (0.35, 0.85)]
        sh = Image.new('RGB', (270 * len(picks), 480))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((270, 480)), (j * 270, 0))
        sh.save(f'/tmp/sc_{key}.png'); sys.exit()
    VOICE = []
    if key == 'pas':
        t = 0.4
        for n, b in E2.MEL: VOICE.append((t, piano(E2.HZ[n], b * E2.STEP + 0.25, 0.9), 0.7)); t += b * E2.STEP
        t = starts[1] + 0.8
        for n, b in [('F', 1), ('G', 1), ('A', 2)]: VOICE.append((t, piano(E2.HZ[n], b * 0.45 + 0.25, 0.9), 0.8)); t += b * 0.45
    SFX = [(starts[-2], sfx_pop(), 0.7)] + [(s, sfx_swipe(), 0.6) for s in starts[1:-1]] + [(s + 0.05, sfx_beep(), 0.5) for s in starts[:-2]]
    if key == 'mat': SFX += [(starts[1] + 0.4 + i * 0.7, sfx_click(), 0.8) for i in range(3)] + [(starts[2] + 0.5 + i * 0.75, sfx_click(), 0.8) for i in range(5)] + [(starts[3] + 2.2, sfx_stamp(), 1.0)]
    if key == 'pas': SFX += [(starts[2] + 2.5, sfx_stamp(), 1.0), (starts[2] + 5.6, sfx_stamp(), 1.0)]
    if key == 'app': SFX += [(starts[2] + 2.4, sfx_stamp(), 1.0), (starts[2] + 5.4, sfx_stamp(), 1.0)]
    import os; os.makedirs('/home/claude/out/콘텐츠3종/쇼츠', exist_ok=True)
    print(encode(f'/home/claude/out/콘텐츠3종/쇼츠/{name}.mp4', SC, total, mix(total, VOICE, SFX)), total)
