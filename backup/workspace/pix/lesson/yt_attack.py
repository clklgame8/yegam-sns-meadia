"""유튜브 가로 영상: 어택 타이밍 (1920x1080). youtube-agent script/chapters 모드로 짠 구성.
레이아웃: 왼쪽 = 제목·챕터·자막·캐릭터, 오른쪽 = 도트 그림 패널. 640x360으로 그리고 3배 확대."""
import sys, os, subprocess
sys.path.insert(0, '/home/claude/pix/lesson')
import lib
lib.BG = (36, 46, 60); lib.PANEL = (26, 32, 44)
from attack_common import *
from PIL import Image, ImageDraw

HW, HH, K = 640, 360, 3
NAVY = (36, 46, 60); INK = (18, 22, 30)
fBig = font(33); fMid = font(11); fSm = font(10, False)

def outro(d, lt, T):
    tc(d, 80, '연습 방법', fT, CREAM)
    rows = ['원곡에서 커지는 자리 찾기', '같은 소절을 앞·뒤로 불러보기', '살짝, 확실하게 오가기']
    for i, r in enumerate(rows):
        if lt > 0.4 + i * 0.6:
            y = 128 + i * 40
            d.rectangle((22, y - 4, 40, y + 14), outline=GOLD)
            sh(d, (31, y), str(i + 1), fM, GOLD, 'ma')
            sh(d, (50, y), r, fM, CREAM)
    if lt > 2.8:
        d.rectangle((22, 252, W - 23, 300), fill=(40, 36, 30), outline=GOLD)
        tc(d, 262, '예감스튜디오 · 대치동', fM, CREAM)
        tc(d, 280, '레슨 문의는 설명란 링크', fM, GOLD)

CH = ['같은 \'어\', 다른 표정', '앞 어택 vs 뒤 어택', '가사에 맞게 고르기', '타이밍 조절이 실력']
scenes = [
    dict(dur=10, ch=0, draw=s1, cap=["같은 '어' 한 글자도", '어디서 커지느냐가 달라요']),
    dict(dur=7, ch=1, draw=single(front, PK_F, GOLD, 'A. 앞 어택', '단단하고 또렷하게 들려요', DA), cap=['A. 앞 어택', '들어가자마자 크게, 그리고 풀어줘요']),
    dict(dur=7, ch=1, draw=single(back, PK_B, TEAL, 'B. 뒤 어택', '밀어 올리듯 감정이 실려요', DB), cap=['B. 뒤 어택', '작게 들어가서 뒤에서 차올라요']),
    dict(dur=8, ch=1, draw=s4, cap=['박은 같아도 커지는 자리가 달라요', '이 차이가 노래의 표정이 돼요']),
    dict(dur=8, ch=2, draw=s5, cap=['가사의 뜻에 맞춰 골라요', '원곡 가수의 선택부터 들어봐요']),
    dict(dur=8, ch=2, draw=s6, cap=['노래에선 이만큼 티 안 낼 수도,', '이것보다 더 티 나게 할 수도 있어요']),
    dict(dur=9, ch=3, draw=s7, cap=['곡이 원하는 만큼 조절하는 게 실력', '타이밍 조절 연습, 레슨에서 같이 해요']),
    dict(dur=7, ch=3, draw=outro, cap=['오늘 바로 해볼 연습 세 가지', '좋아하는 노래 한 곡으로 시작해요']),
]
A, B = TA, TB
ev = [(2.0, A, 1), (4.6, B, 1), (7.4, A, 0.8)]
o = 10
ev += [(o + 1.0, A, 1), (o + 4.0, A, 1), (o + 8.0, B, 1), (o + 11.0, B, 1), (o + 15.0, A, 1), (o + 17.8, B, 1)]
for k in range(3): ev.append((o + 15.0 + k * DA / 2, click(0.2), 1))
for k in range(3): ev.append((o + 17.8 + k * DB / 2, click(0.2), 1))
ev += [(32 + 1.4, A, 0.8), (32 + 3.2, B, 0.8)]

def chapters():
    t, out = 0, []
    for s in scenes:
        if not out or out[-1][1] != s['ch']: out.append((t, s['ch']))
        t += s['dur']
    return out, t

def hframe(s, lt, T, fi):
    v = Image.new('RGB', (W, H), lib.PANEL); vd = ImageDraw.Draw(v); vd.fontmode = '1'
    s['draw'](vd, lt, T)
    pnl = v.crop((8, 62, 262, 312))
    im = Image.new('RGB', (HW, HH), NAVY); d = ImageDraw.Draw(im); d.fontmode = '1'
    for y in range(0, HH, 6):
        for x in range((y // 6) % 2 * 3, HW, 12): d.point((x, y), fill=(42, 53, 68))
    # 오른쪽 패널
    d.rectangle((358, 26, 358 + 257, 26 + 253), fill=lib.PANEL, outline=(70, 80, 96))
    im.paste(pnl, (360, 28)); d = ImageDraw.Draw(im); d.fontmode = '1'
    sh(d, (615, 292), '보컬 트레이너 김준성  @yegam2020', fSm, CREAM, 'ra')
    # 왼쪽: 시리즈, 제목
    sh(d, (28, 28), '도트 레슨 노트 #1', fMid, GOLD)
    sh(d, (28, 48), '어택 타이밍', fBig, CREAM)
    # 챕터 진행 (실제 순서라 번호 사용)
    for i, name in enumerate(CH):
        x = 28 + i * 74; cur = i == s['ch']; done = i < s['ch']
        d.rectangle((x, 96, x + 66, 99), fill=GOLD if (cur or done) else (70, 80, 96))
    sh(d, (28, 108), f"{s['ch'] + 1}/4  {CH[s['ch']]}", fMid, GOLD)
    # 자막 (타자기)
    d.rectangle((24, 134, 330, 190), fill=INK, outline=lib.GOLD2)
    n = int(lt * 16); used = 0
    for i, line in enumerate(s['cap']):
        vis = line[:max(0, n - used)]; used += len(line)
        sh(d, (177, 144 + i * 22), vis, fMid, GOLD if i == 0 else CREAM, 'ma')
    big = im.resize((HW * K, HH * K), Image.NEAREST)
    talk = lt < sum(len(x) for x in s['cap']) / 16 + 0.4
    CF, bob = lib.char_frame(fi, T, talk)
    big.paste(CF, (60, HH * K - CF.height + 40 + bob), CF)
    return big

def render(name, outdir='/home/claude/out/어택타이밍', preview=None):
    os.makedirs(outdir, exist_ok=True)
    total = sum(s['dur'] for s in scenes)
    if preview:
        return [hframe(scenes[si], lt, lt, 10) for si, lt in preview]
    wav = '/tmp/yt_attack.wav'; lib.write_wav(wav, lib.mix(total, ev))
    tmp = f'{outdir}/{name}.tmp.mp4'; out = f'{outdir}/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{HW * K}x{HH * K}', '-r', str(lib.FPS), '-i', '-',
                          '-i', wav, '-vf', 'fps=30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], stdin=subprocess.PIPE)
    fi, t0 = 0, 0
    for s in scenes:
        for k in range(int(round(s['dur'] * lib.FPS))):
            lt = k / lib.FPS
            p.stdin.write(hframe(s, lt, t0 + lt, fi).tobytes()); fi += 1
        t0 += s['dur']
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, out); return out, total

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'preview':
        ims = render('x', preview=[(0, 6.0), (3, 7.0), (5, 6.0), (7, 5.0)])
        sheet = Image.new('RGB', (960 * 2, 540 * 2))
        for i, x in enumerate(ims): sheet.paste(x.resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
        sheet.save('/tmp/yt_prev.png'); print(chapters())
    else:
        print(render('유튜브_어택타이밍_가로'), chapters())
