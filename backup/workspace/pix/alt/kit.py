"""두 샘플 공용: 폰트, 도트 캐릭터 애니메이션, 효과음, 장면 인코더(스와이프 전환)."""
import sys, os, subprocess, math
sys.path.insert(0, '/home/claude/pix/lesson'); sys.path.insert(0, '/home/claude/pix/char_code')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import rig
import lib

W, H, FPS, SR = 1080, 1920, 30, 44100
G = '/home/claude/fonts2/gf/ofl/'
_fc = {}
def _f(path, s, idx=0):
    k = (path, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, s, index=idx)
    return _fc[k]
DH = lambda s: _f(G + 'dohyeon/DoHyeon-Regular.ttf', s)
BAT = lambda s: _f(G + 'gowunbatang/GowunBatang-Bold.ttf', s)
BATR = lambda s: _f(G + 'gowunbatang/GowunBatang-Regular.ttf', s)
PEN = lambda s: _f(G + 'nanumpenscript/NanumPenScript-Regular.ttf', s)
MONO = lambda s: _f('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', s)

NAVY = (36, 46, 60); NAVY2 = (28, 36, 48); GOLD = (240, 184, 72); CREAM = (250, 242, 224); TEAL = (110, 210, 196)

TA = np.load('/home/claude/pix/lesson/rec/takeA.npy'); TB = np.load('/home/claude/pix/lesson/rec/takeB.npy')
DA, DB = len(TA) / SR, len(TB) / SR

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_back(t):
    t = max(0.0, min(1.0, t)); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

def dots_bg(col=NAVY, dot=(44, 56, 72)):
    im = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(im)
    for y in range(0, H, 24):
        for x in range((y // 24) % 2 * 12, W, 48): d.rectangle((x, y, x + 3, y + 3), fill=dot)
    return im

# ---- 도트 캐릭터 (눈 깜빡임·입 움직임 없음, 손·끄덕임·숨만) ----
_cc = {}
def character(fi, T, talking, scale=2):
    _, _, hand, body = rig.state(fi, T, talking)
    k = (hand, scale)
    if k not in _cc:
        c = rig.frame(0, 0, hand); _cc[k] = c.resize((c.width * scale, c.height * scale), Image.NEAREST)
    return _cc[k], body * scale

def bubble(d, box, tail, fill=(255, 255, 255), outline=(20, 20, 24), w=5, r=26):
    x0, y0, x1, y1 = box; tx, ty = tail
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=w)
    bx = max(x0 + 40, min(x1 - 40, tx))
    if ty > y1:
        d.polygon([(bx - 22, y1 - 2), (bx + 22, y1 - 2), (tx, ty)], fill=fill, outline=outline)
        d.line((bx - 19, y1 - w // 2 - 1, bx + 19, y1 - w // 2 - 1), fill=fill, width=w + 2)
    else:
        d.polygon([(x0 + 2, y0 + 40), (x0 + 2, y0 + 84), (tx, ty)], fill=fill, outline=outline)
        d.line((x0 + w // 2 + 1, y0 + 43, x0 + w // 2 + 1, y0 + 81), fill=fill, width=w + 2)

# ---- 효과음 ----
rng = np.random.default_rng(7)
def _bp(x, lo, hi):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)
def sfx_pen(dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    y = _bp(rng.standard_normal(n), 2500, 9000)
    am = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 9 * t)) * (0.6 + 0.4 * rng.random(n))
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08)
    return y * am * env * 0.5
def sfx_swipe(dur=0.32):
    n = int(dur * SR); t = np.arange(n) / SR
    y = _bp(rng.standard_normal(n), 300, 4000)
    env = np.sin(np.pi * t / dur) ** 2
    return y * env * 0.6
def sfx_pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 520 + 900 * t / 0.12
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28) * 0.7
def sfx_click():
    n = int(0.04 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) * 0.6 + _bp(rng.standard_normal(n), 2000, 8000) * 0.4) * np.exp(-t * 160)
def sfx_beep(dur=0.16):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1000 * t) * np.minimum(1, np.minimum(t, dur - t) / 0.01) * 0.35
def sfx_stamp():
    n = int(0.35 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    return (thump + _bp(rng.standard_normal(n), 200, 3000) * np.exp(-t * 40) * 0.5) * 0.9

def mix(total, voice, sfx, bgm_vol=0.15):
    """voice: [(t, arr, gain)] 목소리(BGM 덕킹), sfx: [(t, arr, gain)] 효과음(덕킹 없음)"""
    from bgm import bgm as _bgm
    out = np.zeros(int(total * SR) + SR); duck = np.ones_like(out)
    for st, a, g in voice:
        i = int(st * SR); a = a / (np.abs(a).max() + 1e-9) * 0.85; out[i:i + len(a)] += a[:len(out) - i] * g
        a0, a1 = max(0, i - int(0.15 * SR)), min(len(out), i + len(a) + int(0.25 * SR)); duck[a0:a1] = 0.35
    for st, a, g in sfx:
        i = int(st * SR); out[i:i + len(a)] += a[:len(out) - i] * g * 0.5
    k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode='same')
    m = _bgm(total); out[:len(m)] += m * bgm_vol * duck[:len(m)]
    return out / max(1, np.abs(out).max() / 0.95)

def encode(out, scenes, total, wavarr, swipe=0.35):
    """scenes: [(dur, fn(lt, fi, T) -> Image)]. 장면 사이 위로 밀어 올리는 전환."""
    wav = out[:-4] + '.wav'; lib.write_wav(wav, wavarr)
    tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], stdin=subprocess.PIPE)
    fi, T, prev = 0, 0.0, None
    for si, (dur, fn) in enumerate(scenes):
        for k in range(int(round(dur * FPS))):
            lt = k / FPS; im = fn(lt, fi, T + lt)
            if prev is not None and lt < swipe:
                e = ease(lt / swipe); f = prev.copy()
                f.paste(im.crop((0, 0, W, H)), (0, int(H * (1 - e))))
                im = f
            p.stdin.write(im.tobytes()); fi += 1
            last = im
        prev = last; T += dur
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); os.remove(wav)
    return out
