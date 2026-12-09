"""샘플 2: '예감 녹음실' 컨셉. 현역 프로듀서의 녹음 세션 화면(트랙, 미터, 토크백)으로 레슨을 진행.
1080x1920, 30fps. 테이크 1 = 앞 어택(takeA), 테이크 2 = 뒤 어택(takeB), 둘 다 선생님 실제 녹음."""
import sys, os, subprocess, math
sys.path.insert(0, '/home/claude/pix/lesson')
import numpy as np, lib
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
NB = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', s, index=1)
NK = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', s, index=1)
MONO = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', s)
DESK = (34, 40, 46); LANE = (44, 51, 58); GRID = (56, 64, 72); TXT = (226, 230, 234); DIMT = (140, 150, 160)
CLIP1 = (224, 160, 48); CLIP2 = (79, 163, 224); REC = (229, 72, 77); OK = (88, 200, 120)

TA = np.load('/home/claude/pix/lesson/rec/takeA.npy'); TB = np.load('/home/claude/pix/lesson/rec/takeB.npy')
DA, DB = len(TA) / SR, len(TB) / SR
def cols(x, n=200):
    hop = len(x) // n; v = np.array([np.abs(x[i * hop:(i + 1) * hop]).max() for i in range(n)]); return v / v.max()
CA, CB = cols(TA), cols(TB)
def rms_at(x, t):
    i = int(t * SR); seg = x[max(0, i - 1100):i + 1100]
    return 0 if len(seg) == 0 else float(np.sqrt((seg ** 2).mean()))
NORM = max(rms_at(TA, t) for t in np.linspace(0, DA, 80)) * 1.05

def lane(d, y, name, clip, col, prog, solo, mute, hl=None, label=None):
    d.rectangle((40, y, W - 40, y + 300), fill=LANE)
    d.rectangle((40, y, 250, y + 300), fill=(38, 44, 51))
    d.text((60, y + 24), name, font=NB(44), fill=TXT)
    for i, (k, on, c) in enumerate((('S', solo, (230, 200, 60)), ('M', mute, (90, 140, 230)))):
        bx = 60 + i * 76
        d.rounded_rectangle((bx, y + 90, bx + 60, y + 150), radius=8, fill=c if on else (60, 68, 76))
        d.text((bx + 30, y + 98), k, font=NB(36), fill=(20, 20, 20) if on else DIMT, anchor='ma')
    # 클립
    cx0, cx1 = 280, W - 130; cy = y + 150
    alpha = 0.35 if mute else 1
    cc = tuple(int(c * alpha + LANE[j] * (1 - alpha)) for j, c in enumerate(col))
    d.rounded_rectangle((cx0, y + 20, cx1, y + 280), radius=10, fill=tuple(int(c * 0.28 + LANE[j] * 0.72) for j, c in enumerate(cc)), outline=cc, width=3)
    d.text((cx0 + 16, y + 28), clip, font=NB(30), fill=cc)
    if hl: d.rectangle((cx0 + (cx1 - cx0) * hl[0], y + 70, cx0 + (cx1 - cx0) * hl[1], y + 270), fill=tuple(min(255, int(c * 0.5 + 60)) for c in cc))
    n = len(CA); step = (cx1 - cx0 - 20) / n; cl = CA if 'TAKE 1' in clip else CB
    for i, v in enumerate(cl):
        xx = cx0 + 10 + i * step; a = max(2, v * 95)
        d.line((xx, cy + 20 - a, xx, cy + 20 + a), fill=(250, 250, 250) if not mute else cc, width=2)
    if label:
        lx = cx0 + (cx1 - cx0) * label[0]
        d.polygon([(lx - 14, y + 6), (lx + 14, y + 6), (lx, y + 26)], fill=REC)
        d.text((lx, y - 46), label[1], font=NB(34), fill=REC, anchor='ma')
    if 0 < prog < 1:
        px = cx0 + 10 + (cx1 - cx0 - 20) * prog
        d.line((px, y + 10, px, y + 290), fill=TXT, width=4)

def meter(d, x, y, level):
    n = 20
    for i in range(n):
        yy = y + 280 - i * 14; on = level * n > i
        c = OK if i < 13 else (240, 200, 60) if i < 17 else REC
        d.rectangle((x, yy, x + 44, yy + 9), fill=c if on else (52, 58, 66))

def screen(t, lt, cap, talk, plays, solo=(False, False), mute=(False, False), hl=(None, None), labels=(None, None), banner=None):
    im = Image.new('RGB', (W, H), DESK); d = ImageDraw.Draw(im)
    # 트랜스포트 바
    d.rectangle((0, 150, W, 300), fill=(26, 30, 35))
    playing = any(st <= lt < st + (DA if a is TA else DB) for st, a in plays)
    d.ellipse((50, 195, 110, 255), fill=REC if playing else (90, 40, 44))
    tc = f"00:{int(t) // 60:02d}:{int(t) % 60:02d}:{int(t * 30) % 30:02d}"
    d.text((140, 190), tc, font=MONO(60), fill=TXT)
    d.text((W - 50, 182), '예감스튜디오', font=NB(38), fill=TXT, anchor='ra')
    d.text((W - 50, 232), '세션 · 어택 타이밍', font=NB(30), fill=DIMT, anchor='ra')
    if banner:
        d.text((W // 2, 352), banner[0], font=NK(88), fill=TXT, anchor='ma')
        d.text((W // 2, 466), banner[1], font=NK(88), fill=CLIP1, anchor='ma')
    for i, (name, clip, col, a, D) in enumerate((('테이크 1', 'TAKE 1 · 어', CLIP1, TA, DA), ('테이크 2', 'TAKE 2 · 어', CLIP2, TB, DB))):
        y = 620 + i * 340
        prog, lvl = 0, 0
        for st, aa in plays:
            if aa is a and st <= lt < st + D + 0.5:
                prog = min(1, (lt - st) / D); lvl = rms_at(a, lt - st) / NORM if lt - st < D else 0
        lane(d, y, name, clip, col, prog, solo[i], mute[i], hl[i], labels[i])
        meter(d, W - 100, y + 10, min(1, lvl))
    # 토크백 (프로듀서 코멘트)
    if talk:
        d.rounded_rectangle((40, 1300, W - 40, 1420), radius=16, fill=(26, 30, 35), outline=CLIP1, width=3)
        d.ellipse((66, 1336, 106, 1376), fill=OK if int(lt * 4) % 2 else (40, 90, 60))
        d.text((126, 1326), 'TALKBACK', font=NB(28), fill=DIMT)
        d.text((126, 1360), talk, font=NB(40), fill=TXT)
    # 자막
    d.rectangle((40, 1450, W - 40, 1640), fill=(14, 16, 19))
    d.text((W // 2, 1470), cap[0], font=NK(60), fill=CLIP1, anchor='ma')
    d.text((W // 2, 1556), cap[1], font=NB(56), fill=(255, 255, 255), anchor='ma')
    d.text((W // 2, 1700), '프로듀서 · 보컬 트레이너 김준성   @yegam2020', font=NB(34), fill=DIMT, anchor='ma')
    return im

def S1(lt, t0):
    return screen(t0 + lt, lt, ["같은 '어' 한 글자, 테이크 두 개", '어느 쪽이 OK일까요?'], '둘 다 들어볼게요.',
                  [(0.3, TA), (2.4, TB)], banner=('프로듀서는', '뭘 고를까요?'))
def S2(lt, t0):
    return screen(t0 + lt, lt, ['테이크 1 · 앞 어택', '들어가자마자 크게, 그리고 풀어줘요'],
                  '앞에서 확 터지네요. 단단해요.' if lt > 2.5 else '테이크 1, 솔로로 들어볼게요.',
                  [(1.0, TA), (3.6, TA)], solo=(True, False), mute=(False, True),
                  hl=((0.0, 0.4) if lt > 2.5 else None, None), labels=((0.15, '피크'), None) if lt > 2.5 else (None, None),
                  banner=('테이크 1', '앞에서 크게'))
def S3(lt, t0):
    return screen(t0 + lt, lt, ['테이크 2 · 뒤 어택', '작게 들어가서 뒤에서 차올라요'],
                  '뒤에서 차오르네요. 감정이 실려요.' if lt > 2.5 else '이번엔 테이크 2.',
                  [(1.0, TB), (3.8, TB)], solo=(False, True), mute=(True, False),
                  hl=(None, (0.55, 0.95) if lt > 2.5 else None), labels=(None, (0.8, '피크')) if lt > 2.5 else (None, None),
                  banner=('테이크 2', '뒤에서 크게'))
def S4(lt, t0):
    return screen(t0 + lt, lt, ['OK 테이크는 가사가 정해요', '저장해 두고 원곡에서 찾아보세요'],
                  '가사 보고 고를게요. 한 번 더 갈게요!' if lt > 3.4 else '둘 다 좋아요. 정답은 가사에 있어요.',
                  [(0.5, TA), (2.4, TB)],
                  labels=((0.15, '단호한 가사엔 이거'), (0.8, '아련한 가사엔 이거')) if lt > 1.2 else (None, None),
                  banner=('정답은', '가사에 있어요'))

SC = [(5.0, S1), (6.0, S2), (6.5, S3), (6.5, S4)]
EV = [(0.3, TA, 1), (2.4, TB, 1), (6.0, TA, 1), (8.6, TA, 1), (12.0, TB, 1), (14.8, TB, 1), (18.0, TA, 0.8), (19.9, TB, 0.8)]

if __name__ == '__main__':
    if len(sys.argv) > 1:
        t0s = [0, 5, 11, 17.5]; ims = [SC[i][1](lt, t0s[i]) for i, lt in ((0, 1.0), (1, 4.0), (2, 4.0), (3, 4.0))]
        sh = Image.new('RGB', (1440, 640))
        for i, x in enumerate(ims): sh.paste(x.resize((360, 640)), (i * 360, 0))
        sh.save('/tmp/studio_prev.png'); sys.exit()
    total = sum(s[0] for s in SC)
    wav = '/tmp/studio.wav'; lib.write_wav(wav, lib.mix(total, EV))
    out = '/home/claude/out/어택타이밍/샘플2_예감녹음실.mp4'; tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], stdin=subprocess.PIPE)
    t0 = 0
    for dur, fn in SC:
        for k in range(int(dur * FPS)): p.stdin.write(fn(k / FPS, t0).tobytes())
        t0 += dur
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, total)
