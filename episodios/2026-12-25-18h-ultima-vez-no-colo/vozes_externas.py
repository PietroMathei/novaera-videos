"""Usa áudios gravados fora (CapCut, etc.) no lugar do Edge TTS.
Uso: python3 vozes_externas.py <pasta_com_audios> [pasta_do_episodio]
A pasta tem um arquivo por fala: <CODIGO>_NN.mp3/.wav (ex.: 1512-18_07.mp3), na ordem do roteiro.py (LINES).
Gera vo/NN.wav + vo/words.json igual ao gen_voz.py: corta o silêncio das pontas e distribui o tempo das palavras
pelas sílabas (o alinhamento fica bom porque cada arquivo é uma fala só)."""
import sys, os, re, glob, json, subprocess, importlib.util
import numpy as np
SRC = os.path.abspath(sys.argv[1])
EP = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(__file__))
spec = importlib.util.spec_from_file_location('roteiro', os.path.join(EP, 'roteiro.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
VO = os.path.join(EP, 'vo'); os.makedirs(VO, exist_ok=True)
SR = 48000
files = sorted(glob.glob(os.path.join(SRC, '*.mp3')) + glob.glob(os.path.join(SRC, '*.wav')) + glob.glob(os.path.join(SRC, '*.m4a')),
               key=lambda p: int(re.findall(r'(\d+)\.\w+$', p)[0]))
assert len(files) == len(R.LINES), f'{len(files)} áudios para {len(R.LINES)} falas'

def silabas(w):
    w = re.sub(r'[^a-zà-ú]', '', w.lower())
    return max(1, len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w)))

out = []
TJ = os.path.join(SRC, 'tempos.json'); TEMPOS = json.load(open(TJ)) if os.path.exists(TJ) else {}   # do separa_vozes.py
for i, (path, L) in enumerate(zip(files, R.LINES)):
    spk, txt, gap = L[:3]
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    env = np.convolve(np.abs(x), np.ones(480) / 480, 'same')
    on = np.where(env > max(0.01, env.max() * 0.04))[0]
    a, b = (max(0, on[0] - 1200), min(len(x), on[-1] + 2400)) if len(on) else (0, len(x))
    y = x[a:b]
    wav = os.path.join(VO, f'{i:02d}.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', wav],
                   input=(np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
    dur = len(y) / SR
    words = txt.replace('"', '').split()
    pesos = [silabas(w) + (0.6 if w[-1:] in '.,?!:' else 0) for w in words]
    tot = sum(pesos); t0 = 0.05; fala = dur - 0.1; ws = []
    for w, p in zip(words, pesos):
        d = fala * p / tot
        ws.append([w.strip('.,?!:'), t0, t0 + d * 0.9]); t0 += d
    k = re.findall(r'(\d+)\.\w+$', path)[0]
    if k in TEMPOS and len(TEMPOS[k]) == len(words): ws = [[w, max(0.0, s - a / SR), max(0.02, e - a / SR)] for w, s, e in TEMPOS[k]]
    out.append(dict(i=i, spk=spk, text=txt, gap=gap, words=ws, dur=dur, speech_end=dur))
json.dump(out, open(os.path.join(VO, 'words.json'), 'w'), ensure_ascii=False, indent=0)
print('vozes externas ok:', len(out), 'falas,', round(sum(o['dur'] + o['gap'] for o in out), 1), 's')
