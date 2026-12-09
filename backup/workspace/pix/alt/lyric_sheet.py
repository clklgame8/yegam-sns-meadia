"""대안 컨셉 샘플: '선생님의 가사지' (도트 아님). 1080x1920, 30fps, 24초.
종이 가사지 위에 실제 목소리 파형을 연필로, 선생님 빨간 펜 표시와 형광펜으로 '커지는 자리'를 표시."""
import sys, os, subprocess, math
sys.path.insert(0, '/home/claude/pix/lesson')
import numpy as np
import lib
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
FD = '/home/claude/fonts2/gf/ofl/'
BAT = lambda s: ImageFont.truetype(FD + 'gowunbatang/GowunBatang-Bold.ttf', s)
BATR = lambda s: ImageFont.truetype(FD + 'gowunbatang/GowunBatang-Regular.ttf', s)
PEN = lambda s: ImageFont.truetype(FD + 'nanumpenscript/NanumPenScript-Regular.ttf', s)
PAPER = (238, 240, 236); RULE = (201, 211, 220); MARGIN = (232, 170, 170)
INK = (29, 39, 64); RED = (208, 52, 44); HL = (255, 226, 74); PENCIL = (107, 114, 128); SOFT = (150, 156, 166)

TA = np.load('/home/claude/pix/lesson/rec/takeA.npy'); TB = np.load('/home/claude/pix/lesson/rec/takeB.npy')
DA, DB = len(TA) / SR, len(TB) / SR

def wave_cols(x, n):
    hop = len(x) // n
    v = np.array([np.abs(x[i * hop:(i + 1) * hop]).max() for i in range(n)])
    return v / v.max()
WA, WB = wave_cols(TA, 220), wave_cols(TB, 220)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def paper():
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    for y in range(330, 1640, 92): d.line((60, y, W - 60, y), fill=RULE, width=2)
    d.line((150, 260, 150, 1680), fill=MARGIN, width=3)
    return im

def wave(d, x, cy, w, h, cols, prog, col=SOFT, done=INK):
    n = len(cols); step = w / n
    for i, v in enumerate(cols):
        xx = x + i * step; a = max(2, v * h / 2)
        d.line((xx, cy - a, xx, cy + a), fill=done if i / n <= prog else col, width=3)
    if 0 < prog < 1:
        px = x + prog * w; d.line((px, cy - h / 2 - 20, px, cy + h / 2 + 20), fill=RED, width=4)

def pen_line(d, pts, t, col=RED, width=9):
    # 펜으로 긋는 애니메이션: 전체 길이 중 t 만큼만
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg) * ease(t); acc = 0
    for i, s in enumerate(seg):
        if acc >= L: break
        f = min(1, (L - acc) / s); a, b = pts[i], pts[i + 1]
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        d.line((a, e), fill=col, width=width, joint='curve')
        d.ellipse((e[0] - width / 2, e[1] - width / 2, e[0] + width / 2, e[1] + width / 2), fill=col)
        acc += s

def highlight(im, box, t):
    if t <= 0: return
    x0, y0, x1, y1 = box; x1 = x0 + (x1 - x0) * ease(t)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((x0, y0, x1, y1), fill=HL + (140,))
    im.paste(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'))

def frame_base(cap):
    im = paper(); d = ImageDraw.Draw(im)
    d.text((180, 270), '어택 타이밍', font=BAT(74), fill=INK)
    d.text((W - 80, 292), '레슨 노트 1', font=PEN(64), fill=RED, anchor='ra')
    # 자막: 종이 위 진한 잉크, 큰 명조
    if cap:
        d.rectangle((60, 1372, W - 60, 1582), fill=(250, 251, 248), outline=INK, width=4)
        d.text((W // 2, 1400), cap[0], font=BAT(64), fill=RED, anchor='ma')
        d.text((W // 2, 1490), cap[1], font=BAT(60), fill=INK, anchor='ma')
    d.text((W // 2, 1680), '보컬 트레이너 김준성  @yegam2020', font=PEN(62), fill=INK, anchor='ma')
    return im, d

def s_hook(lt):
    im, d = frame_base(["같은 '어' 한 글자인데", '느낌이 완전히 달라요'])
    d.text((W // 2, 430), '이 두 소리,', font=BAT(118), fill=INK, anchor='ma')
    d.text((W // 2, 580), '뭐가 달라요?', font=BAT(118), fill=INK, anchor='ma')
    for i, (cols, st, D, lab) in enumerate(((WA, 0.2, DA, 'A'), (WB, 2.3, DB, 'B'))):
        cy = 900 + i * 230
        d.text((110, cy - 50), lab, font=PEN(96), fill=RED, anchor='ma')
        wave(d, 180, cy, 820, 170, cols, (lt - st) / D if lt >= st else 0)
    return im

def s_single(cols, st, D, title, note, kind):
    def f(lt):
        im, d = frame_base([title, '들어가자마자 크게, 그리고 풀어줘요' if kind == 'A' else '작게 들어가서 뒤에서 차올라요'])
        d.text((180, 440), title, font=BAT(84), fill=INK)
        d.text((180, 560), "같은 '어', 실제 녹음", font=BATR(48), fill=PENCIL)
        x, cy, w, h = 180, 900, 820, 380
        n = len(cols); pk = int(np.argmax(cols))
        if kind == 'A': hb = (x, cy - h / 2 - 10, x + w * 0.42, cy + h / 2 + 10)
        else: hb = (x + w * 0.55, cy - h / 2 - 10, x + w * 0.96, cy + h / 2 + 10)
        highlight(im, hb, (lt - 2.6) / 0.8); d = ImageDraw.Draw(im)
        prog = max(((lt - s) / D for s in st if lt >= s), default=0)
        wave(d, x, cy, w, h, cols, prog if prog <= 1 else 1)
        if kind == 'A':   # 악센트 기호 >
            pen_line(d, [(x + 10, 640), (x + 120, 670), (x + 10, 700)], (lt - 1.6) / 0.5)
        else:             # 크레셴도 <
            pen_line(d, [(x + w * 0.96, 1130), (x + 40, 1160), (x + w * 0.96, 1190)], (lt - 1.6) / 0.9)
        if lt > 3.3:
            d.text((x + w * (0.05 if kind == 'A' else 0.35), 1210 if kind == 'B' else 1110), note, font=PEN(78), fill=RED)
        return im
    return f

def s_lyric(lt):
    im, d = frame_base(['가사의 뜻에 맞춰 골라요', '저장해 두고 원곡에서 찾아보세요'])
    d.text((180, 470), '단호하게 말하는 가사', font=BAT(70), fill=INK)
    pen_line(d, [(70, 478), (132, 505), (70, 532)], (lt - 0.4) / 0.4)
    if lt > 0.9: d.text((190, 560), '여기선 앞 어택', font=PEN(84), fill=RED)
    if lt > 1.4:
        d.text((180, 720), '아련하게 남기는 가사', font=BAT(70), fill=INK)
        pen_line(d, [(900, 820), (190, 848), (900, 876)], (lt - 1.6) / 0.8)
        if lt > 2.5: d.text((190, 885), '여기선 뒤 어택', font=PEN(84), fill=RED)
    if lt > 3.2:
        highlight(im, (170, 1110, 920, 1220), (lt - 3.2) / 0.6); d = ImageDraw.Draw(im)
        d.text((W // 2, 1120), '정답은 곡이 정해요', font=BAT(76), fill=INK, anchor='ma')
    return im

SC = [(5.0, s_hook), (6.0, s_single(WA, (1.0, 3.6), DA, 'A. 앞 어택', '들어가자마자 크게!', 'A')),
      (6.5, s_single(WB, (1.0, 3.8), DB, 'B. 뒤 어택', '뒤에서 차오르게', 'B')), (6.0, s_lyric)]
EV = [(0.2, TA, 1), (2.3, TB, 1), (5 + 1.0, TA, 1), (5 + 3.6, TA, 1), (11 + 1.0, TB, 1), (11 + 3.8, TB, 1), (17.5 + 0.5, TA, 0.8), (17.5 + 1.8, TB, 0.8)]

if __name__ == '__main__':
    if len(sys.argv) > 1:
        ims = [SC[i][1](t) for i, t in ((0, 3.0), (1, 4.5), (2, 5.0), (3, 5.0))]
        sh = Image.new('RGB', (360 * 4, 640))
        for i, x in enumerate(ims): sh.paste(x.resize((360, 640)), (i * 360, 0))
        sh.save('/tmp/alt_prev.png'); sys.exit()
    total = sum(s[0] for s in SC)
    wav = '/tmp/alt.wav'; lib.write_wav(wav, lib.mix(total, EV))
    out = '/home/claude/out/어택타이밍/대안컨셉_가사지_샘플.mp4'; tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], stdin=subprocess.PIPE)
    for dur, fn in SC:
        for k in range(int(dur * FPS)): p.stdin.write(fn(k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, total)
