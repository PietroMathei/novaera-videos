import sys, subprocess, math
sys.path.insert(0, '/home/claude/piloto'); sys.path.insert(0, '/home/claude/lib_nc')
import numpy as np, wave
import ep
SR = 48000
LINES, SHOTS, TOTAL = ep.build()
N = int((TOTAL + 0.5) * SR)
voice = np.zeros(N); sfx = np.zeros(N)

def load(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'])
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768

def add(buf, x, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(x))
    if i < N: buf[i:j] += x[:j - i] * g

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def plim():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * w for f, w in ((1568, 1), (2352, 0.5), (3136, 0.3), (4704, 0.15)))
    return x * env(n, 0.002, 0.22) * 0.35

def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 200
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.04) * 0.5

def noise_sweep(dur=0.45, f0=300, f1=3000, g=0.25):
    n = int(dur * SR); x = np.random.RandomState(1).randn(n)
    out = np.zeros(n); y = 0
    for k in range(n):
        fc = f0 + (f1 - f0) * math.sin(math.pi * k / n)
        a = math.exp(-2 * math.pi * fc / SR); y = (1 - a) * x[k] + a * y; out[k] = y
    return out * np.sin(np.linspace(0, np.pi, n)) * g * 4

def thud(g=0.9):
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 8) + 40
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.15) * g

def ring():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1300 * t) + np.sin(2 * np.pi * 1700 * t)) * (np.sin(2 * np.pi * 22 * t) > 0)
    return x * np.where(t < 0.4, 1, np.where(t < 0.55, 0, 1)) * env(n, 0.005, 0.6) * 0.12

def music():
    """trilha leve: acordes C-Am-F-G em pad + plucks, 90 bpm"""
    out = np.zeros(N); t = np.arange(N) / SR
    chords = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    bar = 60 / 90 * 4
    for b in range(int(TOTAL / bar) + 1):
        ch = chords[b % 4]; i0 = int(b * bar * SR); n = int(bar * SR)
        if i0 >= N: break
        tt = np.arange(min(n, N - i0)) / SR
        pad = sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2 * tt) for f in ch)
        pad *= np.minimum(1, tt / 0.6) * np.minimum(1, (bar - tt) / 0.6) * 0.05
        out[i0:i0 + len(tt)] += pad
        for q in range(8):
            f = ch[q % 3] * 2; j = i0 + int(q * bar / 8 * SR); m = int(0.4 * SR)
            if j + m < N:
                ts = np.arange(m) / SR
                out[j:j + m] += np.sin(2 * np.pi * f * ts) * env(m, 0.003, 0.12) * 0.05
    return out

for i, ln in enumerate(LINES):
    add(voice, load(f'/home/claude/piloto/vo/{i:02d}.wav'), ln['start'])
    for w, a, b in ln['words']:
        if w.lower().strip('.,!') == 'plim': add(sfx, plim(), a, 0.8)

name = lambda s: getattr(s['fn'], '__name__', '')
add(sfx, pop(), 0.02); add(sfx, noise_sweep(0.35), 1.05, 0.6)
for s in SHOTS:
    n = name(s); a = s['a']
    if n in ('bira_plim', 'cida_plim', 'pai_plim', 'pipo_plim', 'hand_stone') and s['line'] not in (3, 5, 12, 20):
        add(sfx, plim(), a + 0.1, 0.6)
    if n == 'angry': add(sfx, thud(1.0), a + 0.02)
    if n == 'thud': add(sfx, thud(1.2), a + 0.02)
    if n == 'phone_ring': add(sfx, ring(), a + 0.05); add(sfx, ring(), a + 1.0)
    if n in ('month', 'year', 'count312', 'path_map'): add(sfx, noise_sweep(0.3, 500, 2500), a, 0.4)
    if n in ('weekday', 'today', 'close_stone', 'pai_strong'): add(sfx, pop(), a + 0.02, 0.7)
    if n == 'sand': add(sfx, noise_sweep(0.9, 2000, 6000, 0.15), a + 0.25, 0.8)
    if n == 'final_q': add(sfx, pop(), a + 0.02, 0.8)

mus = music()
# ducking: música abaixa quando tem voz
envv = np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same')
duck = 1 - 0.55 * np.clip(envv / 0.03, 0, 1)
mix = voice * 1.0 + sfx * 0.7 + mus * duck * 0.9
fade = int(0.4 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.9, -1, 1)
with wave.open('/home/claude/piloto/mix_raw.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/home/claude/piloto/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', '/home/claude/piloto/mix.wav'], check=True)
print('audio ok %.1fs' % TOTAL)
