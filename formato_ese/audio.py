"""Áudio do formato 'E se...?': vozes + SFX em todo corte + trilha chiptune SEM buracos (ducking leve, -5 dB no máximo).
O vídeo de referência mostrou que buraco de 10–16 dB entre falas derruba retenção: aqui a trilha nunca some."""
import sys, os, subprocess, math, wave
HERE = os.path.dirname(os.path.abspath(__file__))
def _lib(h):
    d = h
    for _ in range(5):
        if os.path.isdir(os.path.join(d, 'biblioteca')): return os.path.join(d, 'biblioteca')
        d = os.path.dirname(d)
    return os.path.join(h, '..', 'biblioteca')
sys.path.insert(0, HERE); sys.path.insert(0, _lib(HERE))
import numpy as np
import ep
SR = 48000
LINES, SHOTS, TOTAL = ep.build()
N = int((TOTAL + 0.3) * SR)
voice = np.zeros(N); sfx = np.zeros(N)
rng = np.random.RandomState(7)

def load(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'])
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768

def add(buf, x, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(x))
    if 0 <= i < N: buf[i:j] += x[:j - i] * g

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def tone(f, dur, wave_='sq', g=0.3, d=0.15):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, n) if np.ndim(f) else np.full(n, f)) / SR
    x = np.sign(np.sin(ph)) * 0.6 if wave_ == 'sq' else np.sin(ph)
    return x * env(n, 0.003, d) * g

def pop(): n = int(0.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(900 * np.exp(-t * 30) + 200) / SR) * env(n, 0.001, 0.04) * 0.5
def whoosh(dur=0.3, g=0.3):
    n = int(dur * SR); x = rng.randn(n)
    k = np.exp(-np.linspace(0, 6, 64)); k /= k.sum()
    y = np.convolve(x, k, 'same')
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2 * g * 3
def thud(g=0.9): n = int(0.45 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(120 * np.exp(-t * 8) + 40) / SR) * env(n, 0.002, 0.15) * g
def coin(): return np.concatenate([tone(988, 0.07, 'sq', 0.25, 0.1), tone(1319, 0.25, 'sq', 0.25, 0.12)])
def boing(): n = int(0.35 * SR); t = np.arange(n) / SR; f = 300 + 500 * t / 0.35 + 60 * np.sin(2 * np.pi * 18 * t); return tone(f, 0.35, 'sq', 0.25, 0.2)
def gameover(): return np.concatenate([tone(f, 0.18, 'sq', 0.25, 0.15) for f in (523, 466, 415, 349)] + [tone(262, 0.5, 'sq', 0.25, 0.3)])
def fanfare(): return np.concatenate([tone(f, d, 'sq', 0.22, 0.2) for f, d in ((523, 0.1), (659, 0.1), (784, 0.1), (1047, 0.35))])
def roar():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = rng.randn(n); k = np.ones(40) / 40; x = np.convolve(x, k, 'same')
    return (x * 4 + np.sin(2 * np.pi * (70 + 20 * np.sin(t * 30)) * t)) * env(n, 0.05, 0.5) * 0.35
def slam(): return thud(1.0) + np.pad(tone(196, 0.3, 'sq', 0.15, 0.15), (0, int(0.45 * SR) - int(0.3 * SR)))
def click(): n = int(0.03 * SR); return rng.randn(n) * env(n, 0.0005, 0.006) * 0.4
def plim():
    n = int(0.7 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * w for f, w in ((1568, 1), (2352, 0.5), (3136, 0.3))) * env(n, 0.002, 0.2) * 0.3

def music():
    """chiptune alegre 124 bpm: baixo + acordes em pulso + chimbal. Nunca para."""
    out = np.zeros(N); beat = 60 / 124
    prog = [(262, 330, 392), (220, 262, 330), (175, 220, 262), (196, 247, 294)]
    nb = int(TOTAL / beat) + 2
    for b in range(nb):
        ch = prog[(b // 4) % 4]; t0 = b * beat
        add(out, tone(ch[0] / 2, beat * 0.9, 'sq', 0.12, 0.25), t0)
        for q in range(2):
            add(out, tone(ch[(b * 2 + q) % 3] * 2, beat * 0.45, 'sq', 0.05, 0.08), t0 + q * beat / 2)
        n = int(0.04 * SR); add(out, rng.randn(n) * env(n, 0.0005, 0.01) * 0.12, t0 + beat / 2)
        if b % 2 == 0: add(out, thud(0.25)[:int(0.2 * SR)], t0)
    # pad contínuo (acordes sustentados com crossfade): é ele que tapa os buracos entre as notas
    bar = beat * 4; t = np.arange(N) / SR
    pad = np.zeros(N)
    for b in range(int(TOTAL / bar) + 2):
        ch = prog[b % 4]; i0 = int(b * bar * SR); n = int(bar * 1.25 * SR)
        if i0 >= N: break
        tt = np.arange(min(n, N - i0)) / SR
        w = np.minimum(1, tt / 0.15) * np.minimum(1, np.maximum(0, (bar * 1.25 - tt)) / 0.3)
        sig = sum(np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2 * tt + 0.3) + 0.15 * np.sin(2 * np.pi * f * 3 * tt) for f in ch)
        pad[i0:i0 + len(tt)] += sig * w * 0.045 * (1 + 0.15 * np.sin(2 * np.pi * 5 * tt))
    return out + pad

for i, ln in enumerate(LINES):
    add(voice, load(os.path.join(HERE, 'vo', f'{i:02d}.wav')), ln['start'])

name = lambda s: getattr(s['fn'], '__qualname__', getattr(s['fn'], '__name__', ''))
for k, s in enumerate(SHOTS):
    n = name(s); a = s['a']
    if k > 0 and n != 'loop_end': add(sfx, whoosh(0.22, 0.18), a - 0.08)          # todo corte tem som
    if n.startswith('s_dia'): add(sfx, slam(), a + 0.18, 0.9); add(sfx, pop(), a + 0.02)
    if n == 's_open': add(sfx, pop(), 0.0, 0.8); add(sfx, plim(), 0.05, 0.6)
    if n == 's_ctrl_insert':
        for q in range(4): add(sfx, click(), a + 0.1 + q * 0.12)
    if n == 's_radio': add(sfx, pop(), a + 0.5)
    if n == 's_pipo_frozen': add(sfx, plim(), a + 0.05, 0.6)
    if n == 's_upside': add(sfx, whoosh(0.35, 0.35), a + 0.02); add(sfx, pop(), a + 0.4)
    if n == 's_tv_backwards': add(sfx, gameover(), a + (s['b'] - a) * 0.85)
    if n == 's_feijao': add(sfx, boing(), a + 0.3)
    if n == 's_lava_jump':
        add(sfx, boing(), a + 0.05); add(sfx, coin(), a + 0.25); add(sfx, fanfare(), a + 0.45)
    if n == 's_boss_roar': add(sfx, roar(), a + 0.1)
    if n == 's_eyes': add(sfx, thud(1.1), a + 0.02); add(sfx, plim(), a + 0.3, 0.5)
    if n == 's_boss_blush': add(sfx, pop(), a + 0.05)
    if n == 's_boss_leaves': add(sfx, whoosh(0.8, 0.25), a + 0.3)
    if n == 's_ranking':
        for q in range(5): add(sfx, click() * 2, a + q * 0.09)
        add(sfx, coin(), a + 0.55)
    if n == 's_crown': add(sfx, fanfare(), a + 0.05)
    if n == 's_3am': add(sfx, slam(), a + 0.35)
    if n == 's_fridge': add(sfx, thud(0.7), a + 0.8); add(sfx, pop(), a + 0.82)
    if n == 's_tub_reveal': add(sfx, pop(), a + 0.05); add(sfx, plim(), a + 0.35, 0.7)
    if n == 's_cta':
        for q in range(2): add(sfx, click() * 2.5, a + 0.3 + q * 0.28)
        add(sfx, pop(), a + 0.1)

# todo respiro entre falas ganha um efeito (como nos vídeos de milhões: 'sempre tem música, efeito, alguma coisa')
for i in range(len(LINES) - 1):
    g0, g1 = LINES[i]['speech_end'], LINES[i + 1]['start']
    if g1 - g0 > 0.08: add(sfx, whoosh(min(0.45, g1 - g0 + 0.15), 0.16), g0 - 0.05)
mus = music()
# ganho automático: entre as falas a trilha sobe pra ~4 dB abaixo da voz; debaixo da voz ela abaixa (som sempre cheio)
rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-9)
speech = np.concatenate([voice[int(l['start'] * SR):int(l['speech_end'] * SR)] for l in LINES])
g_gap = rms(speech) * 0.8 / rms(mus)
envv = np.convolve(np.abs(voice), np.ones(4800) / 4800, 'same')
vact = np.clip(envv / 0.02, 0, 1)
sm = np.convolve(vact, np.ones(9600) / 9600, 'same')      # transição suave (~0,2 s)
gain = g_gap * (1 - 0.72 * sm)
mix = voice * 1.0 + sfx * 0.75 + mus * gain
mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.9, -1, 1)
raw = os.path.join(HERE, 'mix_raw.wav')
with wave.open(raw, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=7', '-ar', '48000', '-ac', '2', os.path.join(HERE, 'mix.wav')], check=True)
print('audio ok %.1fs' % TOTAL)
