"""예감스튜디오 시그니처 리프 3안. MIDI(선생님 DAW용) + 미리듣기 오디오(FluidR3 GM)."""
import pretty_midi as pm, subprocess, os, random
random.seed(3)
OUT = '/home/claude/out/시그니처리프'; os.makedirs(OUT, exist_ok=True)
SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
N = pm.note_name_to_number

def inst(prog, name, ch_is_drum=False):
    return pm.Instrument(program=prog, name=name, is_drum=ch_is_drum)

def add(ins, notes, bpm, vel=80, hum=6):
    b = 60 / bpm
    for n, st, du in notes:   # st/du in beats
        for nn in (n if isinstance(n, (list, tuple)) else [n]):
            v = max(20, min(127, vel + random.randint(-hum, hum)))
            jitter = random.uniform(-0.008, 0.008) if hum else 0
            ins.notes.append(pm.Note(v, N(nn), max(0, st * b + jitter), (st + du) * b))

def render(name, insts, bpm, tail=2.5):
    m = pm.PrettyMIDI(initial_tempo=bpm); m.instruments = insts
    mid = f'{OUT}/{name}.mid'; m.write(mid)
    wav = f'/tmp/{name}.wav'
    subprocess.run(['fluidsynth', '-ni', '-g', '0.7', '-R', '1', '-r', '44100', '-F', wav, SF, mid], check=True, capture_output=True)
    dur = m.get_end_time() + tail
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-t', f'{dur:.2f}', '-af',
                    f'afade=t=out:st={dur - 1.2:.2f}:d=1.2,loudnorm=I=-16:TP=-1.5', '-b:a', '192k', f'{OUT}/{name}.mp3'], check=True)
    return f'{OUT}/{name}.mp3', round(dur, 1)

# ---------- A안: 예감 (피아노 + 현악) : 올라가며 미리 '예감'하다가 add9로 풀림 ----------
def plan_a():
    bpm = 84
    pno, strg, cel = inst(0, 'Piano'), inst(49, 'Strings'), inst(8, 'Celesta')
    add(pno, [('D3', 0, 2), ('A3', 0, 2), ('B2', 2, 2), ('F#3', 2, 2), ('G2', 4, 2), ('D3', 4, 2), ('A2', 6, 1.5), ('E3', 6, 1.5), ('D2', 8, 4), ('A2', 8, 4)], bpm, 62)
    mel = [('F#4', 0, 0.5), ('A4', 0.5, 0.5), ('D5', 1, 1), ('C#5', 2, 0.5), ('D5', 2.5, 0.5), ('F#5', 3, 1),
           ('E5', 4, 0.5), ('D5', 4.5, 0.5), ('B4', 5, 1), ('A4', 6, 0.75), ('B4', 6.75, 0.25), ('C#5', 7, 1), (['D5', 'E5'], 8, 4)]
    add(pno, mel, bpm, 84)
    add(strg, [(['D4', 'F#4', 'A4'], 0, 2), (['D4', 'F#4', 'B4'], 2, 2), (['D4', 'G4', 'B4'], 4, 2), (['D4', 'G4', 'A4'], 6, 2), (['D4', 'F#4', 'A4', 'E5'], 8, 4)], bpm, 48, 2)
    add(cel, [('D6', 8, 2), ('A6', 8.5, 1.5), ('E6', 9, 2)], bpm, 60)
    return render('A_예감_피아노현악', [pno, strg, cel], bpm)

# ---------- B안: 노래하는 리프 (어쿠스틱 기타 + 첼로) : '예-감-스-튜-디-오' 6음 ----------
def plan_b():
    bpm = 92
    gtr, vc, pno = inst(24, 'Nylon Guitar'), inst(42, 'Cello'), inst(0, 'Piano')
    # 아르페지오 Am9 - Fmaj7 - C/E - G
    arp = []
    for bar, ch in enumerate((['A2', 'E3', 'B3', 'C4'], ['F2', 'C3', 'E3', 'A3'], ['E2', 'C3', 'G3', 'C4'], ['G2', 'D3', 'G3', 'B3'])):
        for k, nn in enumerate(ch + ch[2:0:-1]): arp.append((nn, bar * 2 + k * 0.33, 0.6))
    add(gtr, arp, bpm, 66)
    motif = [('E5', 0, 0.5), ('A5', 0.5, 0.5), ('G5', 1, 0.5), ('E5', 1.5, 0.5), ('D5', 2, 0.5), ('E5', 2.5, 1.5),
             ('E5', 4, 0.5), ('A5', 4.5, 0.5), ('B5', 5, 0.5), ('C6', 5.5, 0.5), ('B5', 6, 0.5), ('G5', 6.5, 1.5), ('A5', 8, 3)]
    add(pno, motif, bpm, 82)
    add(vc, [('A2', 0, 2), ('F2', 2, 2), ('E2', 4, 2), ('G2', 6, 2), ('A2', 8, 3)], bpm, 70, 2)
    add(gtr, [(['A2', 'E3', 'A3', 'C4', 'E4'], 8, 3)], bpm, 70)
    return render('B_노래하는리프_기타첼로', [gtr, vc, pno], bpm)

# ---------- C안: 짧은 로고 (피아노 한 손 + 벨) : 2초 안에 끝나는 알림음 같은 시그니처 ----------
def plan_c():
    bpm = 100
    pno, bell, pad = inst(0, 'Piano'), inst(14, 'Tubular Bell'), inst(89, 'Warm Pad')
    add(pno, [('G4', 0, 0.25), ('C5', 0.25, 0.25), ('E5', 0.5, 0.25), ('D5', 0.75, 0.5), ('G5', 1.25, 2.5)], bpm, 86, 3)
    add(pno, [(['C3', 'G3', 'E4'], 0, 3.5), (['F2', 'C3', 'A3'], 1.25, 2.5)], bpm, 58, 2)
    add(bell, [('G5', 1.25, 2)], bpm, 54, 0)
    add(pad, [(['C4', 'E4', 'G4', 'D5'], 1.25, 2.5)], bpm, 40, 0)
    return render('C_짧은로고_피아노벨', [pno, bell, pad], bpm, 2.0)

if __name__ == '__main__':
    for f in (plan_a, plan_b, plan_c): print(f())
