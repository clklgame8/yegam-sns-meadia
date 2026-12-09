"""샘플 1: 보컬 RPG 채널 안의 '곡 분석 코너' (가사지 포맷). 도트 오프닝 2.5초 + 가사지 본편."""
import sys, os, subprocess
sys.path.insert(0, '/home/claude/pix/alt'); sys.path.insert(0, '/home/claude/pix/char_code')
import lyric_sheet as L
import rig
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
DH = lambda s: ImageFont.truetype('/home/claude/fonts2/gf/ofl/dohyeon/DoHyeon-Regular.ttf', s)
NAVY = (36, 46, 60); GOLD = (240, 184, 72); CREAM = (250, 242, 224)
CH = rig.frame(0, 0, 1); CHB = CH.resize((CH.width * 4, CH.height * 4), Image.NEAREST)
FACE = rig.frame(0, 0, 0).crop((45, 15, 135, 115)); FACE = FACE.resize((FACE.width * 2, FACE.height * 2), Image.NEAREST)

def bumper(lt):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    for y in range(0, H, 24):
        for x in range((y // 24) % 2 * 12, W, 48): d.rectangle((x, y, x + 3, y + 3), fill=(44, 56, 72))
    pop = min(1, lt / 0.35)
    bw = int(820 * pop); x0 = (W - bw) // 2
    if bw > 40:
        d.rectangle((x0, 360, x0 + bw, 760), fill=(20, 26, 36), outline=GOLD, width=10)
        if pop >= 1:
            d.text((W // 2, 400), '보컬 RPG', font=DH(64), fill=GOLD, anchor='ma')
            d.text((W // 2, 490), '곡 분석 코너', font=DH(150), fill=CREAM, anchor='ma', stroke_width=6, stroke_fill=(0, 0, 0))
            d.text((W // 2, 670), '한 소절 뜯어보기', font=DH(64), fill=CREAM, anchor='ma')
    bob = -4 if int(lt * 3) % 2 else 0
    im.paste(CHB, ((W - CHB.width) // 2, H - CHB.height + 60 + bob), CHB)
    return im

_fb = L.frame_base
def frame_base(cap):
    im, d = _fb(cap)
    # 채널 연결: '레슨 노트' 자리에 코너 이름 + 도트 캐릭터 스티커
    d.rectangle((W - 420, 262, W - 60, 380), fill=L.PAPER); d.line((W - 420, 330, W - 60, 330), fill=L.RULE, width=2)
    im.paste(FACE, (W - 250, 190), FACE); d = ImageDraw.Draw(im)
    d.text((W - 270, 300), '곡 분석 코너', font=L.PEN(60), fill=L.RED, anchor='ra')
    return im, d
L.frame_base = frame_base

SC = [(2.5, bumper)] + L.SC
EV = [(t + 2.5, a, g) for t, a, g in L.EV]

if __name__ == '__main__':
    if len(sys.argv) > 1:
        ims = [bumper(1.0), L.SC[1][1](4.5)]
        sh = Image.new('RGB', (720, 640))
        for i, x in enumerate(ims): sh.paste(x.resize((360, 640)), (i * 360, 0))
        sh.save('/tmp/corner_prev.png'); sys.exit()
    total = sum(s[0] for s in SC)
    wav = '/tmp/corner.wav'; L.lib.write_wav(wav, L.lib.mix(total, EV))
    out = '/home/claude/out/어택타이밍/샘플1_보컬RPG_곡분석코너.mp4'; tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], stdin=subprocess.PIPE)
    for dur, fn in SC:
        for k in range(int(dur * FPS)): p.stdin.write(fn(k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); print(out, total)
