"""빨간펜 레슨 개념 시리즈 (릴스): mat / pas / app. 사용: python3 redpen_concepts.py mat|pas|app [prev]"""
import sys, math, os
sys.path.insert(0, '/home/claude/pix/alt'); sys.path.insert(0, '/home/claude/pix/lesson')
import redpen as R
import redpen2 as R2
from redpen import *
from bgm import piano

P = lambda: R.PAPER_IM.copy()
GRAY = (110, 116, 130)

def check(pp, x, y, t):
    d = ImageDraw.Draw(pp); d.rectangle((x, y, x + 54, y + 54), outline=INK, width=4)
    pen_path(pp, [(x + 8, y + 26), (x + 24, y + 44), (x + 58, y - 6)], t, 9)

# ---------------- 발성은 노래의 재료 ----------------
def mat_hook(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 160), '발성 연습만 1년,', font=BAT(98), fill=INK, anchor='ma')
    d.text((PW // 2, 300), '노래는 그대로?', font=BAT(98), fill=INK, anchor='ma')
    d.text((200, 560), '재료', font=BAT(84), fill=INK); check(pp, 110, 580, (lt - 1.0) / 0.4)
    d.text((200, 740), '연주', font=BAT(84), fill=INK)
    d.rectangle((110, 760, 164, 814), outline=INK, width=4)
    ink_text(pp, (420, 700), '비어 있어요', PEN(110), RED, (lt - 2.2) / 0.7)
    return R.frame(pp, 0, ['소리는 좋은데 노래가 밋밋하다면', '재료만 있고 연주가 없는 거예요'], lt, fi, T, 0.03, 5.4)

def mat_mat(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '발성 = 재료', font=BAT(92), fill=INK, anchor='ma')
    for i, (a, b) in enumerate((('호흡', '몸통'), ('성구', '성대'), ('공명', '성도'))):
        y = 340 + i * 170
        d.text((210, y), a, font=BAT(80), fill=INK); d.text((420, y + 22), b, font=BATR(52), fill=GRAY)
        check(pp, 120, y + 18, (lt - 0.5 - i * 0.6) / 0.4)
    ink_text(pp, (PW // 2, 880), '좋은 소리를 만드는 재료', PEN(92), RED, (lt - 2.6) / 0.8, 'ma')
    return R.frame(pp, 1, ['호흡, 성구, 공명', '여기까지는 재료예요'], lt, fi, T, 0.03, 6.4)

def mat_perf(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '노래 = 연주', font=BAT(92), fill=INK, anchor='ma')
    for i, a in enumerate(('어택', '강약', '박자', '발음', '숨')):
        y = 300 + i * 112; x = 180 if i % 2 == 0 else 520
        y = 300 + (i // 2) * 170
        d.text((x, y), a, font=BAT(80), fill=INK)
        w = BAT(80).getlength(a)
        pen_path(pp, [(x, y + 108), (x + w, y + 102)], (lt - 0.4 - i * 0.5) / 0.35, 8, True)
    ink_text(pp, (PW // 2, 860), '이걸 다루는 게 노래 실력', PEN(92), RED, (lt - 3.2) / 0.8, 'ma')
    return R.frame(pp, 2, ['어택, 강약, 박자, 발음, 숨', '재료로 하는 연주예요'], lt, fi, T, 0.03, 7.0)

def mat_end(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    highlight(pp, (150, 260, 810, 370), (lt - 0.2) / 0.5); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 262), '발성은 재료,', font=BAT(88), fill=INK, anchor='ma')
    d.text((PW // 2, 400), '노래는 연주', font=BAT(88), fill=INK, anchor='ma')
    pen_path(pp, [(280, 520), (680, 512)], (lt - 0.8) / 0.4, 10)
    for i, s in enumerate(('같은 재료로도', '곡의 분위기에 따라', '완전히 다르게 불러요')):
        if lt > 1.4 + i * 0.4: d.text((PW // 2, 600 + i * 100), s, font=BATR(58), fill=INK, anchor='ma')
    return R.frame(pp, 3, ['발성은 시작일 뿐이에요', '저장해 두고 연습할 때 꺼내 보세요'], lt, fi, T, 0.03, 6.0)

# ---------------- 파사지오 ----------------
def pas_hook(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 160), '소리 확 바뀌는 구간,', font=BAT(92), fill=INK, anchor='ma')
    d.text((PW // 2, 290), '이름이 있어요', font=BAT(92), fill=INK, anchor='ma')
    lit = [n for i, n in enumerate('CDEFGABc') if 0.4 + i * 0.26 <= lt < 0.4 + i * 0.26 + 0.24]
    R2.keyboard(pp, 110, 500, 760, 330, lit, 1.0 if lt > 2.8 else 0)
    pen_path(pp, R2.ellipse(110 + 95 * 4.5, 670, 190, 230), (lt - 2.7) / 0.6)
    if lt > 3.6: ink_text(pp, (PW // 2, 920), '파사지오(passaggio)', PEN(96), RED, (lt - 3.6) / 0.7, 'ma')
    return R.frame(pp, 0, ['파사지오(passaggio)', '흉성과 두성의 비율이 바뀌는 구간'], lt, fi, T, 0.03, 5.6)

def pas_mean(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '파사지오', font=BAT(96), fill=INK, anchor='ma')
    ink_text(pp, (PW // 2, 290), "이탈리아어로 '통로'", PEN(92), RED, (lt - 0.4) / 0.8, 'ma')
    lit = [n for k, n in enumerate('FGA') if 1.4 + k * 0.4 <= lt < 1.4 + k * 0.4 + 0.36]
    R2.keyboard(pp, 110, 430, 760, 320, lit, 1.0, octave=True)
    if lt > 3.2: d.text((PW // 2, 900), '보통 파(F4) ~ 라(A4) 근처', font=BATR(52), fill=INK, anchor='ma')
    return R.frame(pp, 1, ['보통 파(F4)~라(A4) 근처', '사람마다 조금씩 달라요'], lt, fi, T, 0.03, 6.0)

def pas_goal(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 170), '목표는 전환이 아니라', font=BAT(76), fill=INK, anchor='ma')
    highlight(pp, (170, 290, 790, 400), (lt - 0.5) / 0.5); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 292), '하나의 목소리', font=BAT(92), fill=INK, anchor='ma')
    d.line((140, 520, 140, 820), fill=(150, 156, 168), width=3); d.line((140, 820, 880, 820), fill=(150, 156, 168), width=3)
    d.text((150, 490), '두성 비율', font=BATR(36), fill=GRAY); d.text((880, 830), '높은 음', font=BATR(36), fill=GRAY, anchor='ra')
    pts = [(150 + i * 18, 800 - 250 * (i / 40) ** 1.2) for i in range(41)]
    pen_path(pp, pts, (lt - 1.2) / 1.4)
    if lt > 2.8: ink_text(pp, (PW // 2, 880), '처음부터 끝까지 조금씩', PEN(84), RED, (lt - 2.8) / 0.7, 'ma')
    return R.frame(pp, 3, ['잘 부르는 사람은 미리 섞어 가요', '목표는 처음부터 끝까지 하나의 목소리'], lt, fi, T, 0.03, 6.0)

# ---------------- 아포지오 ----------------
def app_hook(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 170), '숨 많이 마시면,', font=BAT(98), fill=INK, anchor='ma')
    d.text((PW // 2, 310), '노래 잘 될까요?', font=BAT(98), fill=INK, anchor='ma')
    if lt > 1.6:
        d.text((PW // 2, 500), '숨의 양', font=BAT(80), fill=INK, anchor='ma')
        pen_path(pp, [(260, 545), (700, 545)], (lt - 1.8) / 0.4, 10)
    ink_text(pp, (PW // 2, 700), '양보다 버티기', PEN(130), RED, (lt - 2.6) / 0.8, 'ma')
    return R.frame(pp, 0, ['숨을 많이 마시는 것보다', '버티는 게 더 중요해요'], lt, fi, T, 0.03, 5.6)

def app_mean(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 150), '아포지오', font=BAT(96), fill=INK, anchor='ma')
    ink_text(pp, (PW // 2, 290), "'기대다, 지지하다'", PEN(96), RED, (lt - 0.4) / 0.8, 'ma')
    if lt > 1.6:
        d.text((PW // 2, 480), '들숨 때 넓어진 몸의 자세를', font=BAT(60), fill=INK, anchor='ma')
    if lt > 2.2:
        d.text((PW // 2, 590), '노래하는 동안', font=BAT(60), fill=INK, anchor='ma')
        highlight(pp, (230, 690, 730, 790), (lt - 2.6) / 0.5); d = ImageDraw.Draw(pp)
        d.text((PW // 2, 692), '그대로 유지', font=BAT(76), fill=INK, anchor='ma')
    return R.frame(pp, 1, ['들이마셨을 때 넓어진 몸의 자세를', '노래하는 동안 그대로 유지해요'], lt, fi, T, 0.03, 6.0)

def app_cmp(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    for k, (y0, title) in enumerate(((150, '세게 밀면'), (560, '기대서 버티면'))):
        d.text((140, y0), title, font=BAT(60), fill=INK)
        d.line((140, y0 + 100, 140, y0 + 330), fill=(150, 156, 168), width=3); d.line((140, y0 + 330, 880, y0 + 330), fill=(150, 156, 168), width=3)
        d.text((150, y0 + 96), '호흡 압력', font=BATR(34), fill=GRAY); d.text((880, y0 + 340), '시간', font=BATR(34), fill=GRAY, anchor='ra')
    bad = [(150 + i * 18, 470 - 200 * (math.exp(-((i - 6) / 4) ** 2) + 0.25 * (1 - i / 40))) for i in range(41)]
    pen_path(pp, bad, (lt - 0.4) / 1.2)
    if lt > 1.7: ink_text(pp, (620, 150), '흔들려요', PEN(90), RED, (lt - 1.7) / 0.5)
    good = [(150 + i * 18, 860 - (150 if i > 3 else 150 * i / 3)) for i in range(41)]
    pen_path(pp, good, (lt - 2.8) / 1.2)
    if lt > 4.1: ink_text(pp, (620, 560), '안정돼요', PEN(90), RED, (lt - 4.1) / 0.5)
    return R.frame(pp, 2, ['숨을 세게 미는 게 아니라', '일정한 압력으로 기대서 버티기'], lt, fi, T, 0.03, 7.0)

def app_end(lt, fi, T):
    pp = P(); d = ImageDraw.Draw(pp)
    d.text((PW // 2, 200), '압력이 일정하면', font=BAT(80), fill=INK, anchor='ma')
    d.text((PW // 2, 330), '성대도 안정적으로 떨려요', font=BAT(64), fill=INK, anchor='ma')
    highlight(pp, (200, 540, 760, 650), (lt - 1.2) / 0.5); d = ImageDraw.Draw(pp)
    if lt > 1.2: d.text((PW // 2, 542), '그게 아포지오', font=BAT(84), fill=INK, anchor='ma')
    return R.frame(pp, 3, ['기대서 버티는 것,', '그게 아포지오예요'], lt, fi, T, 0.03, 5.6)

EPS = {
    'mat': (['#3', '발성은 노래의 재료'], [(5.4, mat_hook), (6.4, mat_mat), (7.0, mat_perf), (6.0, mat_end), (3.6, R.endcard)], '빨간펜레슨_3_발성은노래의재료',
            [(0, 1.0, 0.4), (0, 2.2, 0.7), (1, 0.5, 0.4), (1, 1.1, 0.4), (1, 1.7, 0.4), (1, 2.6, 0.8), (2, 0.4, 0.4), (2, 0.9, 0.4), (2, 1.4, 0.4), (2, 1.9, 0.4), (2, 2.4, 0.4), (2, 3.2, 0.8), (3, 0.8, 0.4)]),
    'pas': (['#4', '파사지오란?'], [(5.6, pas_hook), (6.0, pas_mean), (6.5, R2.s_why), (6.0, pas_goal), (3.6, R.endcard)], '빨간펜레슨_4_파사지오',
            [(0, 2.7, 0.6), (0, 3.6, 0.7), (1, 0.4, 0.8), (2, 0.6, 0.9), (2, 1.7, 0.5), (2, 2.6, 1.0), (2, 3.8, 0.5), (3, 1.2, 1.4), (3, 2.8, 0.7)]),
    'app': (['#5', '아포지오란?'], [(5.6, app_hook), (6.0, app_mean), (7.0, app_cmp), (5.6, app_end), (3.6, R.endcard)], '빨간펜레슨_5_아포지오',
            [(0, 1.6, 0.4), (0, 1.8, 0.4), (0, 2.6, 0.8), (1, 0.4, 0.8), (2, 0.4, 1.2), (2, 1.7, 0.5), (2, 2.8, 1.2), (2, 4.1, 0.5)]),
}

if __name__ == '__main__':
    key = sys.argv[1]; ep, SC, name, pens = EPS[key]
    R.EP[:] = ep; R.PAPER_IM = R._paper(); R.NSC = 4
    starts = np.cumsum([0] + [s[0] for s in SC]); total = float(starts[-1])
    if len(sys.argv) > 2:
        picks = [(i, d * f) for i, (d, _) in enumerate(SC) for f in (0.4, 0.9)]
        sh = Image.new('RGB', (270 * len(picks), 480))
        for j, (i, lt) in enumerate(picks): sh.paste(SC[i][1](lt, 10, lt).resize((270, 480)), (j * 270, 0))
        sh.save(f'/tmp/rc_{key}.png'); sys.exit()
    VOICE = []
    if key == 'pas':
        VOICE += [(0.4 + i * 0.26, piano(R2.NOTE_HZ[n], 0.5, 0.9), 0.55) for i, n in enumerate('CDEFGABc')]
        VOICE += [(starts[1] + 1.4 + k * 0.4, piano(R2.NOTE_HZ[n], 0.8, 0.9), 0.8) for k, n in enumerate('FGA')]
    SFX = [(starts[-2], sfx_pop(), 0.7)] + [(s, sfx_swipe(), 0.6) for s in starts[1:-1]]
    SFX += [(starts[i] + t, sfx_pen(d), 0.7) for i, t, d in pens]
    os.makedirs('/home/claude/out/콘텐츠3종/릴스', exist_ok=True)
    print(encode(f'/home/claude/out/콘텐츠3종/릴스/{name}.mp4', SC, total, mix(total, VOICE, SFX)), total)
