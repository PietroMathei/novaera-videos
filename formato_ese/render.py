"""Render (E se e Nesta Cidade) 'E se...?'. Uso: python3 render.py PARTE NPARTES  |  python3 render.py folha (1 quadro por plano)"""
import sys, os, re, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__))
def _lib(h):
    d = h
    for _ in range(5):
        if os.path.isdir(os.path.join(d, 'biblioteca')): return os.path.join(d, 'biblioteca')
        d = os.path.dirname(d)
    return os.path.join(h, '..', 'biblioteca')
sys.path.insert(0, HERE); sys.path.insert(0, _lib(HERE))
import numpy as np, cv2
import ep
from biblioteca import *
from roteiro import KEYWORDS
try:
    from roteiro import HOOK
except ImportError:
    HOOK = ''
try:
    from roteiro import WORD as _WORD
except ImportError:
    _WORD = ''
import lib_fx
CH = sys.modules['chibi']

LINES, SHOTS, TOTAL = ep.build()

# ---- boca seguindo a voz de verdade: volume de cada fala, suavizado (sobe rápido, desce macio) ----
import wave
ENV = {}
def _env(i):
    if i not in ENV:
        p = os.path.join(HERE, 'vo', f'{i:02d}.wav')
        with wave.open(p) as w:
            sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        n = sr // 100; m = len(x) // n; e = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)); e = e / (np.percentile(e, 92) + 1e-6)
        o = []; v = 0.0
        for q in np.clip(e, 0, 1): v += (q - v) * (0.45 if q > v else 0.22); o.append(v)
        ENV[i] = np.array(o)
    return ENV[i]
def boca(gt, line):
    e = _env(line); k = int((gt - LINES[line]['start'] + 0.065 * (not EXTERNA)) * 100)
    return float(e[k]) if 0 <= k < len(e) else 0.0
EXTERNA = not os.path.exists(os.path.join(HERE, 'vo', '00.mp3'))     # o gen_voz.py deixa mp3; vozes_externas.py não
KW = set(k.lower() for k in KEYWORDS)
FPS = 30
WORDS = []
for ln in LINES:
    ws = ln['words']; ends = set(); acc = 0
    for sent in re.split(r'(?<=[.!?,:])\s+', ln['text'].replace('"', '')):
        acc += len(sent.split()); ends.add(acc - 1)
    for k, (w, a, b) in enumerate(ws):
        clean = re.sub(r'[^\wà-úÀ-Ú]', '', w.lower())
        wt = w.lower() + ('.' if (k in ends or k == len(ws) - 1) and w[-1:] not in '.,?!:' else '')
        WORDS.append((wt, a, b + 0.05, clean in KW))
CHUNKS = []; _cur = []
for w in WORDS:
    if _cur and (len(_cur) >= 3 or len(' '.join(x[0].rstrip('.') for x in _cur + [w])) > 15 or _cur[-1][0][-1:] in '.?!:,'):
        CHUNKS.append(_cur); _cur = []
    _cur.append(w)
CHUNKS.append(_cur)

def captions(img, gt, y=1520, size=84):
    for i, ch in enumerate(CHUNKS):
        a = ch[0][1]; b = ch[-1][2] + 0.15
        if i + 1 < len(CHUNKS): b = min(b, CHUNKS[i + 1][0][1] - 0.01)
        if a - 0.02 <= gt < b:
            k = gt - a; sc = 0.75 + 0.25 * back_out(min(1, k / 0.12))
            parts = [text_rgba(w[0].rstrip('.,').upper(), 'black', size, lib_fx.YEL if w[3] else CREAM, 10, INK, 2000) for w in ch]
            gap = size * 0.28; tot = sum(p.shape[1] for p in parts) + gap * (len(parts) - 1)
            sc = min(sc, 1000 / max(1, tot)); x = 540 - tot * sc / 2
            for p in parts:
                blit_rgba(img, p, x + p.shape[1] * sc / 2, y, sc); x += (p.shape[1] + gap) * sc
            return

def hook_text(img, a=1.0, y=300):
    """texto-gancho de curiosidade nos 2,6 s iniciais (e no quadro final, pra manter o loop)."""
    if not HOOK or a <= 0.01: return
    rgba = text_rgba(HOOK.upper(), 'black', 62, INK, 0, INK, 900)
    h, w = rgba.shape[:2]
    lay = img.copy()
    rrect(lay, ID, 540 - w / 2 - 34, y - h / 2 - 26, 540 + w / 2 + 34, y + h / 2 + 26, 26, CREAM, INK, 7)
    blit_rgba(lay, rgba, 540, y, 1.0)
    img[:] = (img.astype(np.float32) * (1 - a) + lay.astype(np.float32) * a).astype(np.uint8)

def zoom(img, z):
    if abs(z - 1) < 1e-3: return img
    M = cv2.getRotationMatrix2D((540, 900), 0, z)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

FUSAO = 0.2      # segundos de fusão macia na troca de fala
def desenha(sh, gt):
    """desenha um plano com a câmera fluida: aproxima devagar e sem degrau, com um respiro mínimo de mão."""
    img = np.zeros((H, W, 3), np.uint8)
    tl = gt - sh['a']; D = sh['b'] - sh['a']
    CH.MOUTH = boca(gt, sh['line'])
    sh['fn'](img, tl, D, gt)
    r = finish(img, gt, sh['style'])
    if r is not None: img = r
    if sh['fn'] in (ep.loop_end, ep.s_open, ep.s_cta): return img
    entra = 0.045 * (1 - ease_out(tl / 0.45))                     # chega no corte e assenta
    k = SHOTS.index(sh); u = ease_io(tl / max(D, 0.1))
    anda = min(0.085, 0.03 * D) * (u if k % 3 else 1 - u)          # aproxima (2 de 3) ou afasta, sempre contínuo
    dx = 3.0 * math.sin(gt * 0.9) + 1.5 * math.sin(gt * 1.7 + 1); dy = 2.5 * math.sin(gt * 1.1 + 2)
    M = cv2.getRotationMatrix2D((540, 820 if sh['close'] else 900), 0, 1.012 + entra + anda)
    M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def frame(gt, caption=True):
    sh = next((s for s in SHOTS if s['a'] <= gt < s['b']), SHOTS[-1])
    tl = gt - sh['a']; img = desenha(sh, gt); k = SHOTS.index(sh)
    if k and tl < FUSAO and sh['fn'] is not ep.loop_end and sh['line'] != SHOTS[k - 1]['line']:
        a = ease_io((tl + 1 / FPS) / (FUSAO + 1 / FPS))
        img = cv2.addWeighted(img, a, desenha(SHOTS[k - 1], gt), 1 - a, 0)
    if sh['fn'] is ep.loop_end: hook_text(img, 1.0)
    elif gt < 2.7: hook_text(img, 1.0 if gt < 2.4 else 1 - (gt - 2.4) / 0.3)
    if caption and sh['fn'] not in (ep.s_cta, ep.loop_end) and not (_WORD and sh['line'] == len(LINES) - 1):
        captions(img, gt)
    return img

def render_range(f0, f1, out):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()

def folha(out=os.path.join(HERE, 'folha.jpg')):
    T_ = []
    for i, s in enumerate(SHOTS):
        gt = s['a'] + (s['b'] - s['a']) * 0.6
        im = frame(gt)
        text(im, f"{i} {s['a']:.1f}s {'CLOSE' if s['close'] else ''}", 540, 80, 'black', 64, hexc('#ffd84a'), 9, INK)
        T_.append(cv2.resize(im, (216, 384), interpolation=cv2.INTER_AREA))
    while len(T_) % 8: T_.append(np.zeros_like(T_[0]))
    g = np.vstack([np.hstack(T_[r:r + 8]) for r in range(0, len(T_), 8)])
    cv2.imwrite(out, g[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 85])

if __name__ == '__main__':
    if sys.argv[1] == 'folha': folha(); print(len(SHOTS), 'planos', round(TOTAL, 2), 's'); sys.exit()
    part, nparts = int(sys.argv[1]), int(sys.argv[2])
    N = int(TOTAL * FPS)
    f0 = N * part // nparts; f1 = N * (part + 1) // nparts
    render_range(f0, f1, os.path.join(HERE, f'part{part}.mp4'))
    print('ok', part, f0, f1)
