from PIL import Image, ImageDraw, ImageFont
import math, numpy as np, os, subprocess, shutil, wave

W, H, FPS, SR = 270, 480, 12, 44100
F = '/home/claude/pix/fontdl/package/dist/'
def font(s, b=True): return ImageFont.truetype(F + ('Galmuri11-Bold.ttf' if b else 'Galmuri9.ttf'), s)
fT = font(22); fM = font(11); fS = font(11)  # 가독성: 작은 글씨도 굵게
GOLD = (214, 160, 60); GOLD2 = (150, 104, 34); DIM = (90, 70, 40); CREAM = (240, 228, 200)
BG = (18, 17, 20); PANEL = (28, 26, 30); GREY = (168, 164, 158); RED = (220, 96, 72); TEAL = (90, 190, 180)
bust = Image.open('/home/claude/pix/bust_cutout.png')
BS = bust.resize((bust.width * 45 // 100, bust.height * 45 // 100), Image.NEAREST)
BIG = bust.resize((bust.width * 2, bust.height * 2), Image.NEAREST)
import sys as _sys
_sys.path.insert(0, '/home/claude/pix/char_code')
import rig as _rig
_big = {}
def char_frame(fi, T, talking):
    e, m, h, body = _rig.state(fi, T, talking)
    k = (e, m, h)
    if k not in _big:
        im = _rig.frame(*k); _big[k] = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
    return _big[k], body * 2

# ---- 글자는 고해상도로 따로 그림 (도트 그림은 그대로, 글씨만 선명한 폰트) ----
HIF = ('/home/claude/fonts2/gf/ofl/dohyeon/DoHyeon-Regular.ttf', 0)
HIK = 1.15         # 폰트별 크기 보정
TEXT = None        # 리스트면 글자를 모아뒀다가 확대 후에 그림
_hif = {}
def HI(px):
    k = (HIF, px)
    if k not in _hif: _hif[k] = ImageFont.truetype(HIF[0], px, index=HIF[1])
    return _hif[k]
def flush_text(big, scale=4):
    d = ImageDraw.Draw(big)
    for (x, y, s, size, fill, anchor) in TEXT:
        px = int(size * scale * HIK)
        d.text((x * scale, y * scale), s, font=HI(px), fill=fill, anchor=anchor,
               stroke_width=max(3, px // 12), stroke_fill=(0, 0, 0))

def sh(d, xy, s, f, fill, anchor='la'):
    x, y = xy
    if TEXT is not None:
        TEXT.append((x, y, s, f.size, fill, anchor)); return
    d.text((x + 1, y + 1), s, font=f, fill=(0, 0, 0), anchor=anchor)
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def tc(d, y, s, f, fill): sh(d, (W // 2, y), s, f, fill, 'ma')

def header(d, n, title):
    d.rectangle((0, 0, W, 54), fill=(12, 11, 14)); d.line((0, 54, W, 54), fill=GOLD2)
    sh(d, (12, 9), f'도트 레슨 노트 #{n}', fS, GOLD)
    sh(d, (12, 23), title, fT, CREAM)

def panel(d, y0=62, y1=312):
    d.rectangle((8, y0, W - 9, y1), fill=PANEL, outline=(60, 50, 36))

def caption(d, lines, lt, y=320):
    d.rectangle((10, y, W - 11, y + 52), fill=(12, 11, 14), outline=GOLD2)
    n = int(lt * 16)  # typewriter 16 chars/s
    used = 0
    for i, s in enumerate(lines):
        vis = s[:max(0, n - used)]; used += len(s)
        col = GOLD if i == 0 else CREAM
        tc(d, y + 9 + i * 19, vis, fM, col)

CAP_F = ImageFont.truetype(F + 'Galmuri11-Bold.ttf', 55)
def caption_hi(big, lines):
    # 가독성: 자막은 1080 해상도에서 55px로 직접 그림, 타자기 효과 없이 한 번에, 검은 테두리
    d = ImageDraw.Draw(big); d.fontmode = '1'
    y0 = 1262; h = 66 + 84 * len(lines)
    d.rectangle((28, y0, 1052, y0 + h), fill=(8, 8, 10), outline=GOLD, width=6)
    for i, s in enumerate(lines):
        d.text((540, y0 + 38 + i * 84), s, font=HI(int(58 * HIK)), fill=GOLD if i == 0 else (255, 250, 238), anchor='ma',
               stroke_width=4, stroke_fill=(0, 0, 0))

def footer(im, d):
    sh(d, (W - 10, H - 30), '보컬 트레이너 김준성', fS, CREAM, 'ra')
    sh(d, (W - 10, H - 16), '@yegam2020', fS, GOLD, 'ra')

def star(d, x, y, c=GOLD):
    for dx, dy in ((0, -3), (0, 3), (-3, 0), (3, 0)):
        d.line((x, y, x + dx, y + dy), fill=c)
    d.point((x, y), fill=CREAM)

def block(d, x0, y0, x1, y1, col):
    if x1 < x0 or y1 <= y0: return
    d.rectangle((x0, y0, x1, y1), fill=col)
    d.line((x0, y0, x1, y0), fill=tuple(min(255, c + 35) for c in col))
    d.line((x1, y0, x1, y1), fill=tuple(max(0, c - 55) for c in col))

def env_bars(d, x, y_base, w, h, env, prog, col=GOLD, bw=4, gap=1):
    """env: function 0..1 -> 0..1 ; draws columns up to prog"""
    n = w // (bw + gap)
    for i in range(n):
        p = i / (n - 1)
        v = env(p)
        c = col if p <= prog else (52, 48, 52)
        hh = max(2, int(h * v))
        block(d, x + i * (bw + gap), y_base - hh, x + i * (bw + gap) + bw - 1, y_base, c)
    if 0 <= prog <= 1:
        px = x + int(prog * (n - 1)) * (bw + gap) + bw // 2
        d.line((px, y_base - h - 6, px, y_base + 3), fill=CREAM)

def pitch_graph(d, x, y, w, h, fn, prog, lo, hi, col=GOLD, grid=True, labels=None):
    """fn: 0..1 -> semitone ; draws pixel staircase line"""
    if grid:
        for s in range(int(math.ceil(lo)), int(hi) + 1):
            yy = y + h - int((s - lo) / (hi - lo) * h)
            for xx in range(x, x + w, 4): d.point((xx, yy), fill=(58, 54, 60))
    if labels:
        for s, lab in labels:
            yy = y + h - int((s - lo) / (hi - lo) * h)
            sh(d, (x - 2, yy - 5), lab, fS, GREY, 'ra')
    prev = None
    for i in range(0, w, 2):
        p = i / (w - 1)
        if p > prog: break
        yy = y + h - int((fn(p) - lo) / (hi - lo) * h)
        if prev is not None:
            d.rectangle((x + i - 1, min(prev, yy), x + i, max(prev, yy) + 1), fill=col)
        prev = yy
    if prev is not None and prog < 1:
        d.rectangle((x + int(prog * (w - 1)) - 2, prev - 2, x + int(prog * (w - 1)) + 2, prev + 2), fill=CREAM)

# ---------------- audio ----------------
FORM = {'어': [(600, 90), (950, 120), (2500, 200)], '아': [(800, 100), (1200, 120), (2600, 200)],
        '이': [(300, 60), (2300, 150), (3000, 200)], '우': [(320, 60), (800, 100), (2400, 200)], '오': [(480, 80), (850, 100), (2500, 200)]}

def voice(f0, amp, vowel='어', breath=0.015):
    """f0, amp: numpy arrays per sample"""
    ph = 2 * np.pi * np.cumsum(f0) / SR
    out = np.zeros_like(f0)
    fm = FORM[vowel]
    for k in range(1, 40):
        fk = k * f0.mean()
        if fk > 5000: break
        g = sum(math.exp(-((fk - c) / bw) ** 2 / 2) * (1.0 if j == 0 else 0.7 if j == 1 else 0.25) for j, (c, bw) in enumerate(fm)) + 0.02 / k
        out += g * np.sin(k * ph)
    out = out / (np.abs(out).max() + 1e-9)
    out += breath * np.random.randn(len(out))
    return out * amp

def note(dur, hz, env_fn, vowel='어', vib=None, pitch_fn=None):
    n = int(dur * SR); t = np.arange(n) / SR; p = t / dur
    semi = np.zeros(n) if pitch_fn is None else np.vectorize(pitch_fn)(p)
    if vib:
        rate, depth_c = vib[0], vib[1]
        vs = np.vectorize(vib[3])(p) if len(vib) > 3 else 1
        semi = semi + vs * depth_c / 100 * np.sin(2 * np.pi * rate * t)
    f0 = hz * 2 ** (semi / 12)
    a = np.vectorize(env_fn)(p)
    if vib and vib[2]:
        a = a * (1 - vib[2] * vs * (0.5 + 0.5 * np.sin(2 * np.pi * vib[0] * t)))
    edge = np.minimum(1, np.minimum(t / 0.015, (dur - t) / 0.03))
    return voice(f0, a * edge, vowel)

def noise_burst(dur, lo, hi, env_fn):
    n = int(dur * SR); x = np.random.randn(n)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(X, n); y /= np.abs(y).max() + 1e-9
    p = np.arange(n) / n
    return y * np.vectorize(env_fn)(p)

def click(vol=0.35):
    n = int(0.03 * SR); t = np.arange(n) / SR
    return vol * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 180)

def mix(total, events, bgm_vol=0.16):
    out = np.zeros(int(total * SR) + SR)
    duck = np.ones_like(out)
    for st, arr, g in events:
        i = int(st * SR); out[i:i + len(arr)] += arr[:len(out) - i] * g
        a0, a1 = max(0, i - int(0.15 * SR)), min(len(out), i + len(arr) + int(0.25 * SR))
        duck[a0:a1] = 0.35
    k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode='same')
    if np.abs(out).max() > 0: out /= np.abs(out).max() / 0.85
    from bgm import bgm as _bgm
    m = _bgm(total); out[:len(m)] += m * bgm_vol * duck[:len(m)]
    out /= max(1, np.abs(out).max() / 0.95)
    return out

def write_wav(path, x):
    x = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())

# ---------------- render ----------------
def render(name, n, title, scenes, events, outdir='/home/claude/pix/lesson/out'):
    fd = f'/tmp/frames_{n}'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd); os.makedirs(outdir, exist_ok=True)
    total = sum(s['dur'] for s in scenes)
    fi = 0; t0 = 0
    for s in scenes:
        for k in range(int(round(s['dur'] * FPS))):
            lt = k / FPS
            global TEXT
            TEXT = []
            im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); d.fontmode = '1'
            header(d, n, title); panel(d)
            s['draw'](d, lt, t0 + lt)
            footer(im, d)
            big = im.resize((W * 4, H * 4), Image.NEAREST); flush_text(big); TEXT = None; caption_hi(big, s['cap']); talk = lt < sum(len(x) for x in s['cap']) / 16 + 0.4; CF, bob = char_frame(fi, t0 + lt, talk); big.paste(CF, (-20, H * 4 - CF.height + 40 + bob), CF); big.save(f'{fd}/f{fi:04d}.png'); fi += 1
        t0 += s['dur']
    wav = f'/tmp/a_{n}.wav'; write_wav(wav, mix(total, events))
    out = f'{outdir}/{name}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fd}/f%04d.png', '-i', wav,
                    '-vf', 'fps=30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    return out, total
