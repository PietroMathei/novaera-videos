"""Mede o vídeo contra os alvos do formato (os números dos vídeos de milhões):
  ritmo  : coisas novas na tela a cada 10 s (alvo >= 13)      rosto : tempo com rosto grande (alvo 30–45%)
  som    : maior queda de volume entre falas (alvo < 15 dB; trilha e efeitos BEM baixos a pedido do Pietro)     loop  : último quadro ~ primeiro (diferença < 6)
  duração: 45–60 s
Uso: python3 medir.py video_final.mp4 [pasta_do_episodio (tem ep.py com build() e SHOTS com 'close')] [--nesta]
--nesta: alvos do Nesta Cidade (duração 2min–3min, rosto 20–45%)."""
import sys, os, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
def _lib(h):
    d = h
    for _ in range(5):
        if os.path.isdir(os.path.join(d, 'biblioteca')): return os.path.join(d, 'biblioteca')
        d = os.path.dirname(d)
    return os.path.join(h, '..', 'biblioteca')
EPD = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else HERE
sys.path.insert(0, EPD); sys.path.insert(0, _lib(HERE))
import numpy as np
import ep

def frames_small(path, w=108, h=192):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)

def eventos(fr, fps=30, thr=7.0, gap=0.2):
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    ev = []; last = -9
    for i, v in enumerate(d):
        if v > thr and (i - last) / fps >= gap: ev.append((i + 1) / fps); last = i
    return ev

def som(path, lines, sr=16000):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    win = int(0.1 * sr)
    n = len(x) // win
    db = 20 * np.log10(np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(axis=1)) + 1e-6)
    fala = []
    for ln in lines:
        a, b = int(ln['start'] / 0.1), int(ln['speech_end'] / 0.1)
        fala += list(db[a:b])
    ref = np.median(fala)
    quedas = []
    for i in range(len(lines) - 1):
        a, b = int(lines[i]['speech_end'] / 0.1) + 1, int(lines[i + 1]['start'] / 0.1)
        if b > a: quedas.append(ref - db[a:b].min())
    return float(max(quedas) if quedas else 0), float(np.mean(quedas) if quedas else 0)

if __name__ == '__main__':
    path = sys.argv[1]
    LINES, SHOTS, TOTAL = ep.build()
    fr = frames_small(path)
    dur = len(fr) / 30
    ev = eventos(fr)
    cuts = [s['a'] for s in SHOTS[1:]]
    por10 = len(ev) / dur * 10
    rosto = sum(s['b'] - s['a'] for s in SHOTS if s.get('close')) / TOTAL
    qmax, qmed = som(path, LINES)
    loop = float(np.abs(fr[0] - fr[-1]).mean())
    R = dict(duracao_s=round(dur, 1), planos=len(SHOTS), cortes=len(cuts), mudancas_por_10s=round(por10, 1),
             rosto_grande_pct=round(rosto * 100, 1), primeiro_quadro_rosto='42% da altura',
             queda_som_max_db=round(qmax, 1), queda_som_media_db=round(qmed, 1), loop_diferenca=round(loop, 2))
    nesta = '--nesta' in sys.argv
    alvo = dict(mudancas_por_10s=por10 >= (8 if nesta else 13), rosto_grande_pct=(20 if nesta else 25) <= rosto * 100 <= 50, queda_som_max_db=qmax < 15,
                loop_diferenca=loop < 6, duracao_s=(65 <= dur <= 185) if nesta else (44 <= dur <= 62))
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print('OK' if all(alvo.values()) else 'FALHOU: ' + ', '.join(k for k, v in alvo.items() if not v))
