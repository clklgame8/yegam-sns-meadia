"""Calm nocturne-style piano BGM (original composition in the style of a Romantic nocturne), synthesized soft piano + reverb."""
import numpy as np
SR = 44100
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def M(s):
    n = NAMES[s[0]]; rest = s[1:]
    if rest.startswith('b'): n -= 1; rest = rest[1:]
    elif rest.startswith('#'): n += 1; rest = rest[1:]
    return 12 * (int(rest) + 1) + n

# 12/8, each bar = 12 eighths. (left-hand chord tones low->high), melody [(note, eighths)]
SONG = [
    ('Eb2 Bb2 G3 Eb4', [('Bb4', 3), ('G5', 5), ('F5', 1), ('Eb5', 1), ('F5', 2)]),
    ('C2 G2 Eb3 C4',   [('G5', 3), ('Eb5', 3), ('C5', 4), ('D5', 2)]),
    ('Ab1 Eb2 C3 Ab3', [('Eb5', 3), ('C6', 5), ('Bb5', 1), ('Ab5', 1), ('G5', 2)]),
    ('Bb1 F2 D3 Ab3',  [('F5', 6), ('D5', 2), ('Eb5', 1), ('F5', 3)]),
    ('Eb2 Bb2 G3 Eb4', [('G5', 3), ('Bb5', 5), ('Ab5', 1), ('G5', 1), ('F5', 2)]),
    ('Ab1 Eb2 C3 Ab3', [('Eb5', 3), ('Ab5', 3), ('C6', 4), ('Bb5', 2)]),
    ('F2 C3 Ab3 Eb4',  [('Ab5', 3), ('G5', 2), ('F5', 1), ('Eb5', 3), ('D5', 3)]),
    ('Bb1 F2 D3 Ab3',  [('D5', 3), ('F5', 3), ('Bb4', 6)]),
]

def piano(f, dur, vel, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 10):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 8000: break
        amp = (1.0 / k ** (1.5 - 0.3 * bright))
        decay = 0.9 + 0.8 * k + f / 700
        x += amp * np.sin(2 * np.pi * fk * t) * np.exp(-t * decay)
    att = np.minimum(1, t / 0.006)
    rel = np.ones(n); r = min(n, int(0.25 * SR)); rel[-r:] = np.linspace(1, 0, r)
    return x * att * rel * vel

def reverb(x):
    out = x.copy()
    for d, g in ((0.029, 0.32), (0.043, 0.28), (0.067, 0.24), (0.101, 0.2), (0.149, 0.15), (0.223, 0.11), (0.31, 0.08)):
        k = int(d * SR); y = np.zeros_like(x); y[k:] = x[:-k] * g; out += y
    tail = np.zeros_like(out); k = int(0.11 * SR)
    for i in range(1, 10):
        s = k * i
        if s < len(out): tail[s:] += out[:-s] * (0.4 ** i)
    return out + tail * 0.7

def bgm(total, bpm=48, seed=2):
    rng = np.random.default_rng(seed)
    e8 = 60 / bpm / 3                       # eighth note (dotted-quarter = bpm)
    bar = e8 * 12
    out = np.zeros(int((total + 6) * SR))
    def add(x, t):
        i = int(max(0, t) * SR); j = min(len(out), i + len(x))
        if i < len(out): out[i:j] += x[:j - i]
    t, k = 0.0, 0
    while t < total:
        lh, mel = SONG[k % len(SONG)]
        tones = [M(s) for s in lh.split()]
        # nocturne left hand: wide broken chord, 4 groups of 3 eighths
        order = [0, 1, 2, 1, 3, 2, 0, 1, 2, 1, 3, 2]
        for j, idx in enumerate(order):
            ring = e8 * (12 - j) if j == 0 else e8 * 4
            vel = (0.38 if idx == 0 else 0.22) * rng.uniform(0.9, 1.05)
            add(piano(hz(tones[idx]), ring, vel, 0.6), t + j * e8 + rng.uniform(-0.005, 0.005))
        # singing right-hand melody with slight rubato
        pos = 0
        for note, ln in mel:
            add(piano(hz(M(note)), e8 * ln + 0.5, 0.62 * rng.uniform(0.94, 1.04), 1.0), t + pos * e8 + rng.uniform(0, 0.02))
            pos += ln
        t += bar; k += 1
    out = reverb(out)[:int(total * SR)]
    fi, fo = int(1.2 * SR), int(3.0 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out / (np.abs(out).max() + 1e-9)

if __name__ == '__main__':
    import wave
    x = bgm(45)
    with wave.open('/tmp/bgm_test.wav', 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 0.8 * 32767).astype(np.int16).tobytes())
