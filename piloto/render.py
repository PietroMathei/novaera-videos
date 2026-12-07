import sys, re, math, subprocess, os
sys.path.insert(0, '/home/claude/piloto'); sys.path.insert(0, '/home/claude/lib_nc')
import numpy as np
import ep
from biblioteca import *
from roteiro import KEYWORDS

LINES, SHOTS, TOTAL = ep.build()
KW = set(k.lower() for k in KEYWORDS)
WORDS = []
for ln in LINES:
    ws = ln['words']
    # quebra a legenda em cada frase do roteiro
    import re as _re
    ends = set()
    acc = 0
    for sent in _re.split(r'(?<=[.!?,:])\s+', ln['text'].replace('"', '')):
        acc += len(sent.split()); ends.add(acc - 1)
    for k, (w, a, b) in enumerate(ws):
        clean = re.sub(r'[^\wà-úÀ-Ú]', '', w.lower())
        wt = w.lower() + ('.' if (k in ends or k == len(ws) - 1) and w[-1:] not in '.,?!:' else '')
        WORDS.append((wt.rstrip('.') if False else wt, a, b + 0.05, clean in KW))
FPS = 30
import lib_fx
from gfx import text_rgba, blit_rgba, back_out, INK, CREAM
CHUNKS = []; _cur = []
for w in WORDS:
    if _cur and (len(_cur) >= 3 or len(' '.join(x[0].rstrip('.') for x in _cur + [w])) > 16 or _cur[-1][0].endswith('.')):
        CHUNKS.append(_cur); _cur = []
    _cur.append(w)
CHUNKS.append(_cur)
def captions(img, gt, y=1500, size=78):
    for i, ch in enumerate(CHUNKS):
        a = ch[0][1]; b = ch[-1][2] + 0.15
        if i + 1 < len(CHUNKS): b = min(b, CHUNKS[i + 1][0][1] - 0.01)
        if a - 0.02 <= gt < b:
            k = gt - a; sc = 0.75 + 0.25 * back_out(min(1, k / 0.14))
            parts = [text_rgba(w[0].rstrip('.'), 'black', size, lib_fx.YEL if w[3] else CREAM, 9, INK, 2000) for w in ch]
            gap = size * 0.28; tot = sum(p.shape[1] for p in parts) + gap * (len(parts) - 1); x = 540 - tot * sc / 2
            for p in parts:
                blit_rgba(img, p, x + p.shape[1] * sc / 2, y, sc); x += (p.shape[1] + gap) * sc
            return

def frame(gt, caption=True):
    img = np.zeros((H, W, 3), np.uint8)
    sh = next((s for s in SHOTS if s['a'] <= gt < s['b']), SHOTS[-1])
    tl = gt - sh['a']; D = sh['b'] - sh['a']
    sh['fn'](img, tl, D, gt)
    r = finish(img, gt, sh['style'])
    if r is not None: img = r
    img = np.clip(img, 0, 255).astype(np.uint8)
    if caption and not (sh['fn'] is ep.final_q):
        captions(img, gt)
    return img

def render_range(f0, f1, out):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    part, nparts = int(sys.argv[1]), int(sys.argv[2])
    N = int(TOTAL * FPS)
    f0 = N * part // nparts; f1 = N * (part + 1) // nparts
    render_range(f0, f1, f'/home/claude/piloto/part{part}.mp4')
    print('ok', part, f0, f1)
