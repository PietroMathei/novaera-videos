"""CLOSE – rostos GRANDES na tela (o que mais faltava: os vídeos de milhões passam até 1/3 do tempo com rosto em close).

close(img, t, char, expr='fulminante', fill=0.42, ...)  -> desenha QUALQUER personagem (chibi ou Pipo) com a cabeça
ocupando `fill` da altura da tela (0.42 = 42% da tela, o alvo do primeiro quadro), já com fundo, luz e efeitos.

Expressões extras (PRESETS) montadas em cima das 20 do chibi com camadas de efeito:
  fulminante (olhar de mãe), furia, panico, chorando_rio, gargalhada, apaixonado, tonto, vergonha, sono, malandro,
  deslumbrado, nojo, desconfiado, congelado, viciado (olho no celular), orgulho, chocada_mae, suspeita
Camadas avulsas (extras=[...]): veia, fumaca, suor, gota, brilho_olho, sombra_olhos, linhas_choque, lagrimas_rio,
  coracoes, estrelas, zzz, tremor, luz_celular, raios, verde, gelo, olheiras, faisca
"""
import math, functools
import numpy as np, cv2
from gfx import *
from chibi import chibi
import lib_fx as fx, lib_fx2 as fx2

PRESETS = {
    'fulminante':   ('angry',      ['sombra_olhos', 'brilho_olho', 'veia']),
    'furia':        ('angry',      ['fumaca', 'veia', 'tremor', 'raios']),
    'panico':       ('scared',     ['suor', 'linhas_choque', 'tremor']),
    'chorando_rio': ('cry',        ['lagrimas_rio']),
    'gargalhada':   ('cry_laugh',  ['tremor', 'faisca']),
    'apaixonado':   ('love',       ['coracoes']),
    'tonto':        ('dizzy',      ['estrelas']),
    'vergonha':     ('embarrassed', ['gota']),
    'sono':         ('sleep',      ['zzz', 'olheiras']),
    'malandro':     ('evil',       ['brilho_olho', 'sombra_olhos']),
    'deslumbrado':  ('starstruck', ['faisca']),
    'nojo':         ('cringe',     ['verde', 'gota']),
    'desconfiado':  ('smug',       ['sombra_olhos']),
    'congelado':    ('shock',      ['gelo', 'linhas_choque']),
    'viciado':      ('neutral',    ['luz_celular', 'olheiras']),
    'orgulho':      ('happy',      ['faisca', 'coracoes']),
    'chocada_mae':  ('shock',      ['linhas_choque', 'raios']),
    'suspeita':     ('smug',       ['gota', 'sombra_olhos']),
}

@functools.lru_cache(maxsize=64)
def _anchor(kid, pose, dress):
    """mede onde fica a cabeça em relação aos pés com s=1 (desenha uma vez num rascunho)."""
    tmp = np.zeros((H, W, 3), np.uint8)
    a = chibi(tmp, ID, 540, 1700, 1.0, 0.0, kid=kid, pose=pose, dress=dress, mood_fx=False)
    hx, hy = a['head']
    return hx - 540, hy - 1700, a['r']

def place(char, fill=0.42, cx=540, cy=820, pose='idle'):
    """devolve (x_pés, y_pés, s) para a cabeça ficar centrada em (cx, cy) ocupando `fill` da altura."""
    dx, dy, R = _anchor(bool(char.get('kid', False)), pose, bool(char.get('dress', False)))
    s = (fill * H / 2) / R
    return cx - dx * s, cy - dy * s, s

def close(img, t, char, expr='fulminante', fill=0.42, cx=540, cy=820, bg=None, extras=(), look=(0.0, 0.0), talk=False,
          pose='idle', draw=None, push=0.0, D=2.0, tilt=0.0, **kw):
    """char: dict de opções do chibi (ex.: MAE) ou o string 'pipo'. draw: função própria (img, cam, x, y, s, t, **o).
    bg(img, cam, t) pinta o fundo (default: sunburst suave). push = quanto de push-in durante D segundos."""
    base_expr, lay = PRESETS.get(expr, (expr, []))
    lay = list(lay) + list(extras)
    q = clamp(t / max(D, 1e-3)); z = 1 + push * ease_io(q)
    shake = (8 * math.sin(t * 47), 6 * math.cos(t * 39)) if 'tremor' in lay else (0, 0)
    cam = Cam(z, shake[0], shake[1], cx, cy)
    if bg: bg(img, Cam(1 + push * 0.4 * ease_io(q), 0, 0, 540, 900), t)
    else: fx.sunburst(img, t, '#f2b880', '#f8d7a8', 16, cx, cy)
    if 'linhas_choque' in lay: fx2.focus_lines(img, ID, t, cx, cy, 70, 520, '#2a211c', 0.7)
    if 'raios' in lay: _bolts(img, cam, cx, cy, t)
    isp = char == 'pipo'
    x, y, s = place({'kid': True} if isp else char, fill, cx, cy, pose)
    o = {} if isp else dict(char)
    o.update(kw)
    if isp:
        import tito as T
        a = T.tito(img, cam, x, y, s, t, expr=base_expr, pose=pose, look=look, talk=talk, **o)
    elif draw:
        a = draw(img, cam, x, y, s, t, expr=base_expr, pose=pose, look=look, talk=talk, **o)
    else:
        a = chibi(img, cam, x, y, s, t, expr=base_expr, pose=pose, look=look, talk=talk, **o)
    overlay(img, cam, a, t, lay)
    return a

def overlay(img, cam, a, t, lay):
    hx, hy = a['head']; R = a['r']
    ex = R * 0.36; ey = hy + R * 0.02
    if 'sombra_olhos' in lay:
        def sh(L, s_):
            poly(L, s_(cam), ellipse_pts(hx, hy - R * 0.28, R * 0.95, R * 0.42), hexc('#2a1d2e'))
        alpha_draw(img, sh, 0.42)
    if 'olheiras' in lay:
        for sx in (-1, 1):
            polyline(img, cam, [(hx + sx * ex - R * 0.2, ey + R * 0.3), (hx + sx * ex, ey + R * 0.38), (hx + sx * ex + R * 0.2, ey + R * 0.3)], hexc('#7a5a8a'), R * 0.05)
    if 'brilho_olho' in lay:
        for sx in (-1, 1):
            k = (t * 2.2 + (0.15 if sx > 0 else 0)) % 1.6
            if k < 0.5:
                r = R * 0.16 * math.sin(k / 0.5 * math.pi)
                cx_, cy_ = hx + sx * ex + R * 0.08, ey - R * 0.08
                poly(img, cam, [(cx_, cy_ - r * 2), (cx_ + r * 0.35, cy_ - r * 0.35), (cx_ + r * 2, cy_), (cx_ + r * 0.35, cy_ + r * 0.35),
                                (cx_, cy_ + r * 2), (cx_ - r * 0.35, cy_ + r * 0.35), (cx_ - r * 2, cy_), (cx_ - r * 0.35, cy_ - r * 0.35)], CREAM)
    if 'veia' in lay:
        # marca de raiva estilo mangá: 4 arcos espelhados virados pra fora (simetria de espelho)
        p = 1 + 0.15 * math.sin(t * 14)
        vx, vy = hx + R * 0.58, hy - R * 0.6
        d = R * 0.15 * p; r = R * 0.1 * p
        for sx in (-1, 1):
            for sy in (-1, 1):
                cxa, cya = vx + sx * d, vy + sy * d
                a0 = math.atan2(sy, sx)
                pts = [(cxa - math.cos(a0 + u) * r, cya - math.sin(a0 + u) * r) for u in np.linspace(-1.1, 1.1, 9)]
                polyline(img, cam, pts, INK, R * 0.075); polyline(img, cam, pts, hexc('#e3252d'), R * 0.045)
    if 'fumaca' in lay:
        for k in range(6):
            q = ((t * 0.9 + k / 6) % 1)
            for sx in (-1, 1):
                px = hx + sx * (R * 0.95 + q * R * 0.5); py = hy - R * 0.2 - q * R * 1.1
                def pf(L, s_, px=px, py=py, q=q): circle(L, s_(cam), (px, py), R * (0.12 + 0.25 * q), hexc('#f4f1ea'))
                alpha_draw(img, pf, 0.75 * (1 - q))
    if 'suor' in lay or 'gota' in lay:
        n = 3 if 'suor' in lay else 1
        for k in range(n):
            q = ((t * 0.8 + k * 0.33) % 1)
            gx = hx + (R * 0.78 if k % 2 == 0 else -R * 0.8); gy = hy - R * 0.5 + q * R * (0.5 if 'gota' in lay else 1.2)
            r = R * (0.13 if 'gota' in lay else 0.08)
            poly(img, cam, [(gx, gy - r * 2.2)] + ellipse_pts(gx, gy, r, r, 0, 20, -0.3, math.pi + 0.3), hexc('#8fd0f5'), INK, R * 0.025)
            circle(img, cam, (gx - r * 0.35, gy - r * 0.2), r * 0.25, CREAM)
    if 'lagrimas_rio' in lay:
        for sx in (-1, 1):
            x0 = hx + sx * ex
            for k in range(7):
                q = ((t * 1.6 + k / 7) % 1)
                xx = x0 + sx * q * R * 1.6; yy = ey + R * 0.2 + (q ** 1.6) * R * 2.2
                circle(img, cam, (xx, yy), R * (0.09 + 0.05 * q), hexc('#7cc6f2'), INK, R * 0.015)
            polyline(img, cam, [(x0, ey + R * 0.25), (x0 + sx * R * 0.4, ey + R * 0.9), (x0 + sx * R * 0.6, ey + R * 1.6)], hexc('#9fd6f5'), R * 0.12)
    if 'coracoes' in lay:
        for k in range(5):
            q = ((t * 0.6 + k / 5) % 1)
            ang = k * 1.26 + t * 0.3
            fx.emoji(img, cam, hx + math.cos(ang) * R * 1.35, hy - R * 0.2 + math.sin(ang) * R * 0.9 - q * R * 0.6, 'heart', 0.55 * R / 92 * (1 - 0.4 * q), t)
    if 'estrelas' in lay:
        for k in range(5):
            ang = t * 3 + k * 1.256
            sx_, sy_ = hx + math.cos(ang) * R * 0.95, hy - R * 1.05 + math.sin(ang) * R * 0.25
            from chibi import emo_star
            emo_star(img, cam, sx_, sy_, R * 0.14)
    if 'faisca' in lay:
        for k in range(8):
            q = ((t * 1.3 + k / 8) % 1)
            ang = k * 0.785 + 0.3
            rr = R * (1.25 + 0.4 * q)
            px, py = hx + math.cos(ang) * rr, hy + math.sin(ang) * rr * 0.9
            r = R * 0.1 * math.sin(q * math.pi)
            poly(img, cam, [(px, py - r * 2), (px + r * 0.4, py - r * 0.4), (px + r * 2, py), (px + r * 0.4, py + r * 0.4),
                            (px, py + r * 2), (px - r * 0.4, py + r * 0.4), (px - r * 2, py), (px - r * 0.4, py - r * 0.4)], hexc('#ffd84a'), INK, R * 0.015)
    if 'zzz' in lay:
        for k in range(3):
            q = ((t * 0.5 + k / 3) % 1)
            px, py = cam.p(hx + R * (0.9 + q * 0.6), hy - R * (0.8 + q * 0.9))
            text(img, 'Z', px, py, 'black', int(R * cam.z * (0.35 + 0.3 * q)), hexc('#bcd3ff'), max(2, int(R * cam.z * 0.04)), INK, alpha=1 - q)
    if 'luz_celular' in lay:
        y0 = int(clamp(cam.p(0, hy - R * 1.2)[1], 0, H - 2))
        m = np.linspace(0, 0.5, H - y0, dtype=np.float32)[:, None, None]
        roi = img[y0:].astype(np.float32)
        img[y0:] = (roi * (1 - m) + np.array(hexc('#4f8cff'), np.float32) * m).astype(np.uint8)
    if 'verde' in lay:
        def gr(L, s_): poly(L, s_(cam), ellipse_pts(hx, hy + R * 0.3, R * 0.85, R * 0.55), hexc('#8fd36a'))
        alpha_draw(img, gr, 0.35)
    if 'gelo' in lay:
        def ic(L, s_):
            g = np.zeros_like(L); g[:] = hexc('#bfe6ff')
            cv2.addWeighted(L, 0.6, g, 0.4, 0, dst=L)
        alpha_draw(img, ic, 0.7)
        for k in range(4):
            px = hx - R + k * R * 0.66
            poly(img, cam, [(px - R * 0.1, hy - R * 1.02), (px + R * 0.1, hy - R * 1.02), (px, hy - R * 0.7)], hexc('#e8f7ff'), INK, R * 0.02)

def _bolts(img, cam, cx, cy, t):
    for k in range(6):
        ang = k * 1.047 + 0.4
        if (int(t * 10) + k) % 3 == 0: continue
        pts = []; r = 380
        for j in range(5):
            rr = r + j * 90
            pts.append((cx + math.cos(ang + (0.08 if j % 2 else -0.08)) * rr, cy + math.sin(ang + (0.08 if j % 2 else -0.08)) * rr))
        polyline(img, cam, pts, INK, 26); polyline(img, cam, pts, hexc('#ffd84a'), 14)

def eyes_only(img, t, char, expr='fulminante', bg=None, extras=()):
    """macro de olhos: a faixa dos olhos enche a tela (o 'olhar de mãe' clássico)."""
    return close(img, t, char, expr, fill=1.25, cx=540, cy=960 + 70, bg=bg, extras=extras)

def two_shot(img, t, a_char, b_char, a_expr='happy', b_expr='shock', bg=None, a_talk=False, b_talk=False):
    """dois rostos grandes lado a lado (reação x reação)."""
    if bg: bg(img, ID, t)
    else: fx.sunburst(img, t, '#9fc3d8', '#c8e0ea')
    for ch, ex, cx, tk in ((a_char, a_expr, 300, a_talk), (b_char, b_expr, 790, b_talk)):
        def bgn(i, c, tt): pass
        base_expr, lay = PRESETS.get(ex, (ex, []))
        x, y, s = place({'kid': True} if ch == 'pipo' else ch, 0.27, cx, 900)
        if ch == 'pipo':
            import tito as T
            a = T.tito(img, ID, x, y, s, t, expr=base_expr, talk=tk)
        else:
            a = chibi(img, ID, x, y, s, t, **dict(ch, expr=base_expr, talk=tk))
        overlay(img, ID, a, t, [l for l in lay if l not in ('tremor',)])

CLOSES = list(PRESETS)
