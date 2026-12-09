"""무한 루프용 배경음 2안. 루프를 두 번 연주해 두 번째 바퀴만 잘라내서 리버브 꼬리까지 이음매 없이 이어지게 함."""
import pretty_midi as pm, subprocess, os, random
OUT = '/home/claude/out/시그니처리프/루프'; os.makedirs(OUT, exist_ok=True)
SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
N = pm.note_name_to_number

def add(ins, notes, bpm, vel, hum, off_beats, rnd):
    b = 60 / bpm
    for n, st, du in notes:
        for nn in (n if isinstance(n, (list, tuple)) else [n]):
            v = max(15, min(127, vel + rnd.randint(-hum, hum)))
            j = rnd.uniform(-0.006, 0.006) if hum else 0
            ins.notes.append(pm.Note(v, N(nn), max(0, (st + off_beats) * b + j), (st + du + off_beats) * b))

def build(name, bpm, parts, beats, laps=3):
    rnd = random.Random(5)
    insts = {}
    for lap in range(laps):           # 같은 루프를 3바퀴 연주
        for prog, pname, notes, vel, hum in parts:
            ins = insts.setdefault(pname, pm.Instrument(program=prog, name=pname))
            add(ins, notes, bpm, vel, hum, lap * beats, rnd)
    m = pm.PrettyMIDI(initial_tempo=bpm); m.instruments = list(insts.values())
    full = f'/tmp/{name}_full.mid'; m.write(full)
    one = pm.PrettyMIDI(initial_tempo=bpm)   # DAW용은 한 바퀴만
    for prog, pname, notes, vel, hum in parts:
        ins = pm.Instrument(program=prog, name=pname); add(ins, notes, bpm, vel, hum, 0, random.Random(5)); one.instruments.append(ins)
    one.write(f'{OUT}/{name}.mid')
    wav = f'/tmp/{name}.wav'
    subprocess.run(['fluidsynth', '-ni', '-g', '0.6', '-R', '1', '-r', '44100', '-F', wav, SF, full], check=True, capture_output=True)
    L = beats * 60 / bpm
    # 두 번째 바퀴만 잘라냄 = 앞 바퀴 리버브가 섞여 있어서 반복해도 이음매가 안 보임
    import numpy as np, soundfile as sf
    a, sr = sf.read(wav); n = int(round(L * sr)); k = int(0.03 * sr)
    out = a[n:2 * n].copy()
    fade = np.linspace(0, 1, k)[:, None]
    out[-k:] = out[-k:] * (1 - fade) + a[n - k:n] * fade   # 끝을 '루프 시작 직전 소리'로 넘겨서 이음매 제거
    tmp = f'/tmp/{name}_cut.wav'; sf.write(tmp, out, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-18:TP=-2', '-ar', '44100',
                    '-c:a', 'pcm_s16le', f'{OUT}/{name}_루프.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '3', '-i', f'{OUT}/{name}_루프.wav', '-b:a', '192k', f'{OUT}/{name}_4번반복_미리듣기.mp3'], check=True)
    return round(L, 2)

# 공통: 2마디씩 4개 코드, 8마디(32박). 멜로디는 거의 없이 깔리는 소리 위주.
def calm_piano():
    bpm = 76; beats = 32
    chords = [(['D2', 'A2'], ['F#3', 'A3', 'C#4', 'E4']), (['B1', 'F#2'], ['D3', 'F#3', 'A3', 'C#4']),
              (['G1', 'D2'], ['B2', 'D3', 'F#3', 'A3']), (['A1', 'E2'], ['D3', 'E3', 'G3', 'A3'])]
    pno, pad, low = [], [], []
    for i, (bass, up) in enumerate(chords):
        s = i * 8
        low.append((bass, s, 8))
        pad.append((up, s, 8))
        patt = [up[0], up[2], up[1], up[3], up[2], up[1], up[3], up[2]]
        for k in range(16): pno.append((patt[k % 8], s + k * 0.5, 0.9))
    pno += [('F#5', 6, 1.5), ('E5', 7.5, 0.5), ('D5', 22, 1.5), ('E5', 23.5, 0.5)]   # 아주 짧은 꾸밈만
    return build('루프1_잔잔한피아노', bpm, [(0, 'Piano', pno, 44, 5), (49, 'Strings', pad, 34, 0), (32, 'Bass', low, 40, 0)], beats)

def warm_guitar():
    bpm = 80; beats = 32
    chords = [(['A2'], ['E3', 'B3', 'C4', 'E4']), (['F2'], ['C3', 'E3', 'A3', 'C4']),
              (['C2'], ['E3', 'G3', 'C4', 'D4']), (['G2'], ['D3', 'G3', 'B3', 'D4'])]
    gtr, vc, pad = [], [], []
    for i, (bass, up) in enumerate(chords):
        s = i * 8
        vc.append((bass, s, 8))
        pad.append((up[1:], s, 8))
        for bar in range(2):
            for k, nn in enumerate([bass[0]] + up + up[2:0:-1]):
                if k < 8: gtr.append((nn, s + bar * 4 + k * 0.5, 0.9))
    return build('루프2_따뜻한기타', bpm, [(24, 'Nylon Guitar', gtr, 52, 6), (42, 'Cello', vc, 38, 0), (89, 'Warm Pad', pad, 26, 0)], beats)

if __name__ == '__main__':
    print(calm_piano(), warm_guitar())
