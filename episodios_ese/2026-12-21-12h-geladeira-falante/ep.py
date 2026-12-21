"""Formato 'E se...?' — 21/12 12h 'E se a geladeira da sua casa falasse?'. Storyboard + desenho de cada plano.
Cada plano: (peso, estilo, função(img, tl, D, gt), é_close). é_close=True conta pro alvo de 'rosto grande' (~1/3 do tempo)."""
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
def _lib(h):
    d = h
    for _ in range(5):
        if os.path.isdir(os.path.join(d, 'biblioteca')): return os.path.join(d, 'biblioteca')
        d = os.path.dirname(d)
    return os.path.join(h, '..', 'biblioteca')
sys.path.insert(0, _lib(HERE))
import numpy as np, cv2
from biblioteca import *
import lib_game as G, lib_fx4 as F4, lib_close as LC
import tito as T
from scenes8 import soft
from roteiro import TITLE, WORD

PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
VO = dict(skin='parda', hair='bun', hair_col='grisalho', glasses=True, dress=True, shirt='#8a6fc0', age=1.0, blink_seed=3)
YEL = hexc('#ffd84a'); RED_C = hexc('#e3252d')
MINT = hexc('#8fd6c4'); MINT_D = hexc('#6bb8a6'); MINT_L = hexc('#c2eee2'); METAL = hexc('#dfe4e8')

# ------------------------------------------------------------------ fundos
def _sb(a, b):
    def f(img, cam, t): fx.sunburst(img, t, a, b)
    return f
bg_warm = _sb('#f7c46a', '#ffe3a0'); bg_gold = _sb('#e3a03a', '#f8d070'); bg_rosa = _sb('#f2a0a8', '#f8d0c8')
bg_lilas = _sb('#b9a0f0', '#ddd0ff'); bg_azul = _sb('#8ab8e8', '#c8e0f8'); bg_verde = _sb('#8fd08a', '#cfeec8')
bg_cinza = _sb('#9a9aa6', '#c4c4cc'); bg_coral = _sb('#f08a6a', '#f8b89a'); bg_noite = _sb('#3a4270', '#5a6498')
def bg_praia(img, cam, t): SETS['praia'](img, cam, t, 'dia', 2)

def bg_coz(img, cam, t, night=False):
    """cozinha de azulejo da família: janela, prateleira, fogão e chão quadriculado."""
    w0, w1 = (hexc('#4a4f78'), hexc('#5a608c')) if night else (hexc('#f6e3b8'), hexc('#efd6a0'))
    img[:] = w0
    for x in range(-240, 1320, 120): rect(img, cam, x, -300, x + 6, 1400, w1)
    for y in range(-300, 1400, 120): rect(img, cam, -240, y, 1320, y + 6, w1)
    for r in range(8):
        for c in range(-2, 11):
            y = 1400 + r * 110
            rect(img, cam, c * 120, y, c * 120 + 120, y + 110, hexc('#d98a5a' if (r + c) % 2 else '#f4e4cc') if not night else hexc('#4a3a5a' if (r + c) % 2 else '#6a5a78'))
    rect(img, cam, -240, 1376, 1320, 1404, hexc('#a5643e'), INK, 5)
    # janela
    rrect(img, cam, 70, 420, 330, 760, 16, hexc('#8a5e3c'), INK, 6)
    rect(img, cam, 92, 442, 308, 738, hexc('#26305e') if night else hexc('#a8def2'), INK, 4)
    circle(img, cam, (240, 520), 34, hexc('#fff3c9'))
    line(img, cam, (200, 442), (200, 738), hexc('#8a5e3c'), 12)
    # prateleira com potes
    rect(img, cam, 760, 640, 1120, 664, hexc('#8a5e3c'), INK, 5)
    for k, c in enumerate(('#e3252d', '#f7a541', '#5fa85a')):
        rrect(img, cam, 780 + k * 100, 550, 855 + k * 100, 640, 12, hexc(c), INK, 5)
        rect(img, cam, 776 + k * 100, 536, 859 + k * 100, 556, CREAM, INK, 4)
    # fogão
    rrect(img, cam, 30, 1090, 330, 1430, 14, CREAM, INK, 7)
    rrect(img, cam, 70, 1200, 290, 1380, 14, hexc('#3a3f52'), INK, 5)
    for k in range(4): circle(img, cam, (85 + k * 63, 1145), 16, hexc('#5a5f73'), INK, 4)

# ------------------------------------------------------------------ a geladeira (personagem)
W2 = 235  # meia largura com s=1
def item(img, c, x, y, kind, s=1.0):
    """comidas dentro da geladeira; (x, y) = base."""
    if kind == 'alface':
        for dx, dy, r in ((-42, -40, 42), (42, -40, 42), (0, -80, 48), (0, -34, 46)): circle(img, c, (x + dx * s, y + dy * s), r * s, hexc('#7ac25a'), INK, 5 * s)
        for dx in (-24, 0, 24): line(img, c, (x, y - 8 * s), (x + dx * s, y - 84 * s), hexc('#cdeaa0'), 5 * s)
    elif kind == 'cenoura':
        poly(img, c, [(x - 26 * s, y - 100 * s), (x + 26 * s, y - 100 * s), (x, y)], hexc('#f0883a'), INK, 5 * s)
        for dx in (-22, 0, 22): line(img, c, (x, y - 100 * s), (x + dx * s, y - 140 * s), hexc('#5fa85a'), 11 * s)
    elif kind == 'brocolis':
        rect(img, c, x - 15 * s, y - 60 * s, x + 15 * s, y, hexc('#a8d080'), INK, 5 * s)
        for dx, dy in ((-34, -76), (34, -76), (0, -104)): circle(img, c, (x + dx * s, y + dy * s), 34 * s, hexc('#3f8a4a'), INK, 5 * s)
    elif kind == 'refri':
        rrect(img, c, x - 36 * s, y - 150 * s, x + 36 * s, y, 14 * s, hexc('#7a3a1e'), INK, 5 * s)
        rrect(img, c, x - 15 * s, y - 192 * s, x + 15 * s, y - 145 * s, 5 * s, hexc('#7a3a1e'), INK, 5 * s)
        rect(img, c, x - 18 * s, y - 208 * s, x + 18 * s, y - 188 * s, YEL, INK, 4 * s)
        rect(img, c, x - 36 * s, y - 108 * s, x + 36 * s, y - 50 * s, YEL, INK, 4 * s)
    elif kind == 'leite':
        poly(img, c, [(x - 34 * s, y), (x + 34 * s, y), (x + 34 * s, y - 100 * s), (x, y - 140 * s), (x - 34 * s, y - 100 * s)], CREAM, INK, 5 * s)
        rect(img, c, x - 34 * s, y - 72 * s, x + 34 * s, y - 34 * s, hexc('#4f8cff'))
    elif kind == 'pote':
        rrect(img, c, x - 48 * s, y - 60 * s, x + 48 * s, y, 10 * s, hexc('#9fb7e8'), INK, 5 * s)
        rrect(img, c, x - 54 * s, y - 80 * s, x + 54 * s, y - 56 * s, 8 * s, hexc('#4f6cc0'), INK, 5 * s)
    elif kind == 'pudim': pudim(img, c, x, y, 0.42 * s, 0)

def pudim(img, c, x, y, s=1.0, bites=0):
    """pudim na travessa; bites = quantas colheradas já saíram (0..2)."""
    snap = img.copy() if bites else None
    ellipse(img, c, x, y, 260 * s, 52 * s, CREAM, 0, INK, 7 * s)
    ellipse(img, c, x, y - 8 * s, 215 * s, 34 * s, hexc('#b8702a'))
    poly(img, c, [(x - 175 * s, y - 10 * s), (x + 175 * s, y - 10 * s), (x + 128 * s, y - 205 * s), (x - 128 * s, y - 205 * s)], hexc('#f4c55c'), INK, 7 * s)
    for dx, h in ((-90, 60), (-25, 95), (45, 50), (98, 80)): limb(img, c, (x + dx * s, y - 200 * s), (x + dx * 1.12 * s, y - (200 - h) * s), hexc('#8a4a1a'), 30 * s, 0)
    ellipse(img, c, x, y - 205 * s, 128 * s, 32 * s, hexc('#8a4a1a'), 0, INK, 7 * s)
    ellipse(img, c, x, y - 205 * s, 40 * s, 10 * s, hexc('#5a2c0e'))
    if bites:
        body = np.zeros(img.shape[:2], np.uint8); tmp = np.zeros_like(img)
        poly(tmp, c, [(x - 180 * s, y + 4 * s), (x + 180 * s, y + 4 * s), (x + 132 * s, y - 240 * s), (x - 132 * s, y - 240 * s)], (255, 255, 255)); body = tmp[:, :, 0] > 0
        for k in range(bites):   # mordida de verdade: recorta o pudim e mostra o fundo
            bx, by = (x + 142 * s, y - 185 * s) if k == 0 else (x - 145 * s, y - 165 * s)
            for rr, col in ((100, INK), (92, hexc('#fbe09a')), (76, INK), (70, None)):
                m = np.zeros_like(img); circle(m, c, (bx, by), rr * s, (255, 255, 255)); m = (m[:, :, 0] > 0) & (body if rr > 70 else (body | (m[:, :, 0] > 0)))
                img[m] = snap[m] if col is None else np.array(col, np.uint8)

DENTRO = [['leite', 'refri', 'pote'], ['pudim', 'alface']]
def gela(img, cam, x, base, s, t, expr='feliz', talk=False, open_=0.0, itens=None, arms='idle', chapeu=False, oculos=False, mao=None, look=(0, 0)):
    """a geladeira viva: porta de cima (freezer) = rosto; porta de baixo abre (open_ 0..1) e mostra as prateleiras. (x, base) = pés."""
    c = cam
    P = lambda u, v: (x + u * s, base + v * s)
    wob = 4 * math.sin(t * 5) if talk else 2 * math.sin(t * 2.2)
    ellipse(img, c, x, base + 4 * s, 270 * s, 26 * s, lerpc(hexc('#6a4a3a'), INK, 0.3))
    for sx in (-1, 1): rrect(img, c, x + (sx * 170 - 40) * s, base - 50 * s, x + (sx * 170 + 40) * s, base + 4 * s, 12 * s, hexc('#5a5f73'), INK, 6 * s)
    # braços atrás do corpo
    GLO = CREAM
    def braco(sx, hx, hy):
        a = P(sx * (W2 - 10), -500); m = ((a[0] + x + hx * s) / 2 + sx * 36 * s, (a[1] + base + hy * s) / 2 + 30 * s); h = P(hx, hy)
        limb(img, c, a, m, MINT_D, 34 * s, 6 * s); limb(img, c, m, h, MINT_D, 34 * s, 6 * s)
        circle(img, c, h, 44 * s, GLO, INK, 6 * s)
        return h
    hands = {'idle': ((-330, -330), (330, -330)), 'quadril': ((-260, -330), (260, -330)), 'cima': ((-370, -900 + 30 * math.sin(t * 9)), (370, -900 - 30 * math.sin(t * 9))),
             'aponta': ((-260, -330), (430, -620 + 14 * math.sin(t * 9))), 'boca': ((-300, -330), (300, -690)), 'placa': ((-300, -330), (330, -760))}[arms]
    hs = []
    for sx, (hx, hy) in zip((-1, 1), hands): hs.append(braco(sx, hx, hy + wob))
    if arms == 'aponta': limb(img, c, hs[1], (hs[1][0] + 78 * s, hs[1][1] + 10 * s), GLO, 24 * s, 5 * s)
    # corpo
    rrect(img, c, x - W2 * s, base - 1000 * s, x + W2 * s, base - 30 * s, 70 * s, MINT, INK, 9 * s)
    # porta de baixo
    if open_ > 0.03:
        rrect(img, c, x - 205 * s, base - 520 * s, x + 205 * s, base - 60 * s, 24 * s, hexc('#f6fbff'), INK, 7 * s)
        for r, row in enumerate(itens or DENTRO):
            y = base - (300 - r * 215) * s
            n = len(row)
            for j, kd in enumerate(row): item(img, c, x + (-205 + 410 * (j + 0.5) / n) * s, y, kd, 0.8 * s)
            rect(img, c, x - 205 * s, y, x + 205 * s, y + 13 * s, hexc('#b8d8ea'), INK, 4 * s)
        soft(img, c, P(0, -290), 420 * s, hexc('#dff4ff'), 0.35)
        dx = 250 * open_ * s
        x0 = x + W2 * s
        poly(img, c, [(x0, base - 540 * s), (x0 + dx, base - 580 * s), (x0 + dx, base - 0 * s), (x0, base - 40 * s)], MINT_D, INK, 8 * s)
        line(img, c, (x0 + dx * 0.8, base - 420 * s), (x0 + dx * 0.8, base - 250 * s), METAL, 20 * s)
    else:
        line(img, c, P(-W2 + 5, -548), P(W2 - 5, -548), INK, 11 * s)
        limb(img, c, P(-180, -470), P(-180, -310), METAL, 26 * s, 6 * s)
        for u, v, col, kd in ((60, -430, '#f7a541', 0), (140, -330, '#e3252d', 1), (20, -270, '#ffd84a', 0)):  # ímãs
            if kd: circle(img, c, P(u, v), 24 * s, hexc(col), INK, 5 * s)
            else: rrect(img, c, x + (u - 34) * s, base + (v - 26) * s, x + (u + 34) * s, base + (v + 26) * s, 8 * s, hexc(col), INK, 5 * s)
    # brilho
    limb(img, c, P(-195, -920), P(-195, -760), MINT_L, 20 * s, 0)
    # rosto
    f = lambda u, v: P(u, -790 + v)
    ex = 92
    fechado = expr == 'feliz' or (expr != 'shock' and (t * 0.37) % 1 < 0.035)
    lx, ly = look
    for sx in (-1, 1):
        ox, oy = f(sx * ex, -12)
        if fechado:
            polyline(img, c, [(ox + u * 50 * s, oy + (14 - 42 * math.cos(u * 1.4)) * s) for u in np.linspace(-1, 1, 11)], INK, 14 * s)
        else:
            r = 70 if expr == 'shock' else 58
            circle(img, c, (ox, oy), r * s, hexc('#fffdf6'), INK, 7 * s)
            pr = 20 if expr == 'shock' else 31
            px, py = ox + (lx * 20 - sx * 6) * s, oy + (ly * 18 + 4) * s
            circle(img, c, (px, py), pr * s, INK)
            circle(img, c, (px - 10 * s, py - 12 * s), 10 * s, CREAM)
            if expr == 'triste': circle(img, c, (px + 9 * s, py + 12 * s), 7 * s, CREAM)
            if expr in ('malandro', 'bravo'):   # pálpebra
                cut = -4 if expr == 'malandro' else -14
                sl = 0 if expr == 'malandro' else 16
                poly(img, c, [(ox - 66 * s, oy - 68 * s), (ox + 66 * s, oy - 68 * s), (ox + 62 * s, oy + (cut - sx * sl) * s), (ox - 62 * s, oy + (cut + sx * sl) * s)], MINT)
                line(img, c, (ox - 60 * s, oy + (cut + sx * sl) * s), (ox + 60 * s, oy + (cut - sx * sl) * s), INK, 9 * s)
        # sobrancelhas (sx=1: lado de fora à direita)
        dy_in, dy_out = {'bravo': (20, -22), 'triste': (-24, 12), 'shock': (-14, -8), 'malandro': ((4, 0) if sx < 0 else (-22, -26)), 'feliz': (-8, 0)}.get(expr, (0, 0))
        limb(img, c, f(sx * 42, -98 + dy_in), f(sx * 145, -98 + dy_out), hexc('#2f6a5c'), 21 * s, 0)
        if expr in ('feliz', 'triste', 'malandro'): ellipse(img, c, *f(sx * 172, 62), 30 * s, 18 * s, hexc('#f29aa0'))
    # boca
    op = (0.35 + 0.65 * abs(math.sin(t * 13))) if talk else 0
    mx, my = f(0, 105)
    if expr == 'shock' and not talk: ellipse(img, c, mx, my + 8 * s, 36 * s, 50 * s, hexc('#7a2230'), 0, INK, 7 * s)
    elif talk:
        h = 52 * op + 10
        rrect(img, c, mx - 68 * s, my - h * 0.6 * s, mx + 68 * s, my + h * s, min(38, h * 0.75) * s, hexc('#7a2230'), INK, 8 * s)
        if op > 0.5: ellipse(img, c, mx, my + (h - 16) * s, 38 * s, 14 * s, hexc('#e8707a'))
    elif expr == 'feliz':
        poly(img, c, [(mx + u * 82 * s, my - 26 * s) for u in (-1, 1)] + [(mx + 82 * math.cos(a) * s, my + (-26 + 78 * math.sin(a)) * s) for a in np.linspace(0, math.pi, 16)], hexc('#7a2230'), INK, 8 * s)
    else:
        k = {'bravo': 24, 'triste': 26, 'malandro': -22}.get(expr, 0)
        polyline(img, c, [(mx + u * 66 * s, my + (k * u * u + (-14 * u if expr == 'malandro' else 0)) * s) for u in np.linspace(-1, 1, 13)], INK, 14 * s)
    if expr == 'triste': circle(img, c, f(118, 58 + 20 * ((t * 0.8) % 1)), 14 * s, hexc('#8fd0f5'), INK, 4 * s)
    if oculos:
        for sx in (-1, 1): rrect(img, c, *f(sx * ex - 72, -64), *f(sx * ex + 72, 40), 26 * s, hexc('#2b2f3a'), INK, 7 * s); line(img, c, f(sx * ex - 40, -40), f(sx * ex - 10, 0), hexc('#6a7090'), 10 * s)
        line(img, c, f(-30, -30), f(30, -30), INK, 16 * s)
    if chapeu:
        ellipse(img, c, x, base - 1000 * s, 330 * s, 48 * s, hexc('#ecc878'), 0, INK, 7 * s)
        poly(img, c, [P(-165, -1006), P(165, -1006), P(125, -1150), P(-125, -1150)], hexc('#ecc878'), INK, 7 * s)
        poly(img, c, [P(-165, -1006), P(165, -1006), P(154, -1052), P(-154, -1052)], RED_C, INK, 5 * s)
    return hs

def freezer(img, cam, x, base, s, t):
    """o freezer horizontal (o amigo da geladeira), de óculos escuros."""
    rrect(img, cam, x - 260 * s, base - 380 * s, x + 260 * s, base, 30 * s, CREAM, INK, 8 * s)
    rrect(img, cam, x - 275 * s, base - 450 * s, x + 275 * s, base - 370 * s, 24 * s, hexc('#dfe9f2'), INK, 8 * s)
    for sx in (-1, 1): rrect(img, cam, x + (sx * 80 - 62) * s, base - 300 * s, x + (sx * 80 + 62) * s, base - 212 * s, 24 * s, hexc('#2b2f3a'), INK, 6 * s)
    line(img, cam, (x - 24 * s, base - 270 * s), (x + 24 * s, base - 270 * s), INK, 14 * s)
    polyline(img, cam, [(x + u * 60 * s, base + (-120 - 30 * u * u) * s) for u in np.linspace(-1, 1, 11)], INK, 12 * s)
    limb(img, cam, (x + 255 * s, base - 260 * s), (x + 350 * s, base - (420 + 20 * math.sin(t * 6)) * s), hexc('#dfe9f2'), 34 * s, 6 * s)
    coco(img, cam, x + 360 * s, base - (450 + 20 * math.sin(t * 6)) * s, s)

def coco(img, cam, x, y, s=1.0):
    line(img, cam, (x + 10 * s, y), (x + 50 * s, y - 110 * s), RED_C, 12 * s)
    circle(img, cam, (x, y), 60 * s, hexc('#5fa85a'), INK, 6 * s)
    ellipse(img, cam, x, y - 44 * s, 36 * s, 12 * s, CREAM, 0, INK, 4 * s)

def colher(img, cam, x, y, s=1.0, cheia=True):
    limb(img, cam, (x, y), (x + 250 * s, y - 330 * s), METAL, 26 * s, 6 * s)
    ellipse(img, cam, x - 14 * s, y + 18 * s, 78 * s, 50 * s, METAL, -0.7, INK, 7 * s)
    if cheia: circle(img, cam, (x - 14 * s, y - 8 * s), 50 * s, hexc('#f4c55c'), INK, 6 * s); ellipse(img, cam, x - 14 * s, y - 40 * s, 40 * s, 16 * s, hexc('#8a4a1a'))
    limb(img, cam, (x + 620 * s, y + 40 * s), (x + 270 * s, y - 330 * s), hexc('#f0883a'), 120 * s, 7 * s)
    circle(img, cam, (x + 250 * s, y - 330 * s), 72 * s, hexc('#d9a074'), INK, 7 * s)

def vento(img, cam, x, y, t, dx=1, n=7):
    for j in range(n):
        q = (t * 1.3 + j / n) % 1
        yy = y + (j * 83) % 420 - 200 + 16 * math.sin(t * 5 + j); xx = x + dx * q * 620
        polyline(img, cam, [(xx + dx * u * 130, yy + 12 * math.sin(u * 6)) for u in np.linspace(0, 1, 8)], hexc('#ffffff'), 11 * math.sin(math.pi * q) + 1)
        circle(img, cam, (xx, yy - 40), 9, hexc('#eaf6ff'))

# ------------------------------------------------------------------ closes
def c_gela(expr, bg=None, talk=False, balao=None, shout=True, bsize=74, txt=None, pts=None, arms='quadril', look=(0, 0), **kw):
    def f(img, tl, D, gt):
        (bg or bg_azul)(img, ID, tl)
        cam = push_in(tl, D, 0.05, 540, 900)
        s = 1.86; j = 5 * math.sin(tl * 40) if expr == 'bravo' else 0
        gela(img, cam, 540 + j, 900 + 790 * s, s, tl, expr, talk, arms=arms, look=look, **kw)
        if balao: F4.balao(img, ID, 540, 270, balao, tl - 0.08, (0.2, 1), bsize, shout=shout, col=YEL if shout else CREAM)
        if txt: F4.texto_impacto(img, txt, tl - 0.3, YEL, 300, 110)
        if pts and tl > 0.3: F4.pontos(img, ID, 540, 400, pts, tl - 0.3, '#ffd84a')
    return f

def c_char(ch, expr, bg=None, balao=None, shout=True, ono=None, extras=(), bsize=78, talk=False):
    def f(img, tl, D, gt):
        ex = tuple(extras) + (('linhas_choque',) if expr == 'shock' else ())
        LC.close(img, tl, ch, expr, 0.44 if ch == 'pipo' else 0.42, 540, 860, bg=bg or bg_lilas, talk=talk, push=0.05, D=D, extras=ex)
        if balao: F4.balao(img, ID, 540, 290, balao, tl - 0.08, (0.2, 1), bsize, shout=shout, col=YEL if shout else CREAM)
        if ono: fx.ono(img, ID, 540, 300, ono, tl - 0.1, 1.0, col=CREAM)
    return f

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: o rosto da geladeira GRANDE (~42%), olhando pra você + título. O último quadro repete este."""
    bg_azul(img, ID, tl)
    cam = push_in(tl, D + 1, 0.05, 540, 1000)
    gela(img, cam, 540, 1000 + 790 * 1.8, 1.8, tl + 0.4, 'malandro', arms='quadril')
    F4.ese_title(img, ID, tl + 0.6, TITLE, 270)

def s_abre(img, tl, D, gt):
    """o Pipo abre a porta e a geladeira acorda."""
    cam = push_in(tl, D, 0.06, 540, 1100)
    bg_coz(img, cam, tl)
    k = tl - D * 0.4
    gela(img, cam, 600, 1640, 1.0, tl, 'feliz' if k < 0 else 'shock', open_=ease_out(clamp(tl / 0.35)))
    T.tito(img, cam, 220, 1820, 0.95, tl, expr='happy' if k < 0 else 'shock', pose='point' if k < 0 else 'idle')
    if k > 0: fx.ono(img, cam, 600, 420, 'EI!', k, 1.2)

def s_frio(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.05, 540, 1100), tl, 1.0, 5)
    bg_coz(img, cam, tl)
    gela(img, cam, 330, 1640, 1.0, tl, 'bravo', True, open_=1.0, arms='idle')
    vento(img, cam, 420, 1300, tl)
    T.tito(img, cam, 860, 1840, 0.9, tl, expr='scared')
    if tl > 0.25: fx.ono(img, cam, 800, 760, 'BRRR!', tl - 0.25, 1.0, col=hexc('#bfe6ff'))

def s_dia(n, sub=None, bg=None):
    def f(img, tl, D, gt):
        (bg or bg_coz)(img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_abrefecha(img, tl, D, gt):
    """abre, olha, fecha, abre, olha, fecha: contador subindo."""
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_coz(img, cam, tl)
    per = 0.62; q = (tl / per) % 1; n = int(tl / per) + 1
    op = clamp(math.sin(q * math.pi) * 1.7)
    gela(img, cam, 610, 1640, 1.0, tl, 'bravo', op > 0.5, open_=op, arms='idle')
    T.tito(img, cam, 220, 1820, 0.95, tl, expr='think' if op > 0.5 else 'neutral', pose='point' if op > 0.5 else 'idle')
    fx3.label_pop(img, cam, 540, 440, f'ABRIU {n * 3}X', q * per, '#e3252d')
    if q > 0.8: fx.ono(img, cam, 830, 1000, 'BLAM!', (q - 0.8) * per, 0.8)

def s_nada(img, tl, D, gt):
    """insert: a mão do Pipo volta vazia."""
    bg_verde(img, ID, tl)
    cam = push_in(tl, D, 0.05)
    x = 640 - 120 * ease_out(clamp(tl / 0.3))
    limb(img, cam, (1150, 1500), (x + 60, 1010), hexc('#f0883a'), 190, 9)
    circle(img, cam, (x, 960), 130, hexc('#d9a074'), INK, 9)
    for j in range(4): limb(img, cam, (x - 90 + j * 52, 880), (x - 130 + j * 76, 740 - 26 * (j in (1, 2))), hexc('#d9a074'), 46, 8)
    limb(img, cam, (x + 90, 960), (x + 190, 860), hexc('#d9a074'), 46, 8)
    circle(img, cam, (x, 955), 112, hexc('#d9a074'))
    F4.texto_impacto(img, 'NADA!', tl - 0.12, YEL, 430, 190)

def s_pudim(img, tl, D, gt):
    bg_warm(img, ID, tl)
    cam = push_in(tl, D, 0.07, 540, 1050)
    pudim(img, cam, 540, 1250, 1.75, 2)
    F4.circulo(img, cam, 765, 965, 170, tl - 0.25)
    if tl > 0.4: F4.setinha_olha(img, cam, 760, 860, 'QUEM FOI?', tl - 0.4, -1)

def s_fofoca(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    bg_coz(img, cam, tl)
    gela(img, cam, 330, 1660, 1.0, tl, 'malandro', True, arms='boca', look=(1, 0))
    chibi(img, cam, 850, 1840, 1.35, tl, **MAE, expr='angry' if tl > D * 0.5 else 'shock')
    if tl > 0.15: F4.balao(img, cam, 560, 480, 'PSIU... SABE O PUDIM?', tl - 0.15, (-0.4, 1), 58)

def s_dedo(img, tl, D, gt):
    """a geladeira aponta pro Pipo, que tem a colher na mão."""
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_coz(img, cam, tl)
    gela(img, cam, 320, 1660, 1.0, tl, 'malandro', True, arms='aponta', look=(1, 0.2))
    T.tito(img, cam, 850, 1840, 1.0, tl, expr='scared')
    fx2.focus_lines(img, cam, tl, 850, 1500, 50, 400, '#2a211c', 0.55)
    if tl > 0.15: fx.ono(img, cam, 800, 700, 'FOI ELE!', tl - 0.15, 1.0)

def s_colheradas(img, tl, D, gt):
    fx.sunburst(img, tl, '#c9573a', '#f3a27a')
    cam = push_in(tl, D, 0.05, 540, 1100)
    n = 0 if tl < D * 0.2 else 1 if tl < D * 0.6 else 2
    pudim(img, cam, 500, 1330, 1.5, n)
    q = (tl / D * 2.5 + 0.5) % 1
    if n < 2 or tl < D * 0.85: colher(img, cam, (690 if n < 2 else 330) + 40 * q, 1080 - 190 * q, 0.9, True)
    if n: fx.big_number(img, cam, 250, 600, f'{n}', 1.0); fx3.label_pop(img, cam, 640, 420, 'COLHERADAS', tl - D * 0.2, '#8a4a1a')

def s_alface(img, tl, D, gt):
    """dentro da geladeira: o refrigerante escorrega pra trás da alface."""
    img[:] = hexc('#eef7fc')
    cam = push_in(tl, D, 0.06, 540, 1100)
    for y in (760, 1340): soft(img, cam, (540, y - 200), 500, hexc('#ffffff'), 0.8)
    for j, kd in enumerate(('leite', 'pote', 'cenoura', 'leite')): item(img, cam, 160 + j * 250, 740, kd, 1.5)
    rect(img, cam, -60, 740, 1140, 775, hexc('#b8d8ea'), INK, 6)
    q = ease_io(clamp((tl - 0.15) / (D * 0.45)))
    rx = 860 - 340 * q
    item(img, cam, rx, 1370, 'refri', 2.2)
    for dx, sc in ((-150, 2.2), (0, 2.7), (160, 2.2)): item(img, cam, 520 + dx, 1390, 'alface', sc)
    if q < 0.95: limb(img, cam, (1150, 1250), (rx + 130, 1210), MINT_D, 80, 8); circle(img, cam, (rx + 105, 1210), 66, CREAM, INK, 8)
    else:
        for sx in (-1, 1): circle(img, cam, (rx + sx * 24, 1010), 7, INK)
    rect(img, cam, -60, 1390, 1140, 1425, hexc('#b8d8ea'), INK, 6)
    rect(img, cam, -60, 1425, 1140, 2100, hexc('#dcebf4'))
    if q > 0.9: fx3.label_pop(img, cam, 540, 420, 'NINGUÉM ACHA', tl - D * 0.5, '#3f8a4a')

def s_procura(img, tl, D, gt):
    """POV de dentro da geladeira: o Pipo procurando, só alface na frente."""
    LC.close(img, tl, 'pipo', 'shock' if tl > D * 0.5 else 'worried', 0.4, 540 + 26 * math.sin(tl * 5), 860, bg=lambda i, c, t: i.__setitem__(slice(None), np.array(hexc('#cfe6f2'), np.uint8)), D=D, look=(math.sin(tl * 6), 0))
    for x in (70, 1010): item(img, ID, x, 1960, 'alface', 3.4)
    item(img, ID, 540, 2010, 'alface', 2.6)
    F4.balao(img, ID, 540, 290, 'CADÊ O REFRI?!', tl - 0.1, (0.2, 1), 74, shout=True, col=YEL)

def placa(img, cam, x, y, txt, s=1.0, col='#e3252d', rot=0.0):
    limb(img, cam, (x, y + 330 * s), (x, y), hexc('#b98a5e'), 26 * s, 6 * s)
    rrect(img, cam, x - 210 * s, y - 110 * s, x + 210 * s, y + 70 * s, 14 * s, CREAM, INK, 8 * s)
    text(img, txt, *cam.p(x, y - 20 * s), 'black', int(96 * s * cam.z), hexc(col), 0)

def s_greve(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_coz(img, cam, tl)
    b = 14 * abs(math.sin(tl * 7))
    gela(img, cam, 430, 1660 - b, 1.0, tl, 'bravo', True, arms='placa')
    placa(img, cam, 790, 720 - 2 * b, 'GREVE!', 1.05)
    circle(img, cam, (775, 900 - 2 * b), 46, CREAM, INK, 6)
    T.tito(img, cam, 900, 1880, 0.75, tl, expr='worried')
    if tl > 0.35: fx.ono(img, cam, 270, 480, 'CHEGA!', tl - 0.35, 0.95)

VERDE = [['alface', 'brocolis', 'alface'], ['brocolis', 'cenoura', 'brocolis']]
def s_verdura(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1250)
    bg_coz(img, cam, tl)
    gela(img, cam, 470, 1750, 1.35, tl, 'malandro', open_=ease_out(clamp(tl / 0.25)), itens=VERDE, arms='quadril')
    if tl > 0.35: fx3.label_pop(img, cam, 560, 330, 'SÓ VERDURA', tl - 0.35, '#3f8a4a')

def s_mala(img, tl, D, gt):
    """a geladeira sai de casa de chapéu e mala."""
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_coz(img, cam, tl)
    x = 340 + 260 * clamp(tl / D); b = 24 * abs(math.sin(tl * 9))
    hs = gela(img, cam, x, 1660 - b, 0.95, tl, 'feliz', arms='idle', chapeu=True)
    mx, my = hs[1]
    rrect(img, cam, mx - 110, my + 30, mx + 130, my + 210, 22, hexc('#c27d55'), INK, 7)
    rrect(img, cam, mx - 30, my + 2, mx + 50, my + 40, 12, None, INK, 0) if False else polyline(img, cam, [(mx - 30, my + 30), (mx - 24, my), (mx + 40, my), (mx + 46, my + 30)], INK, 11)
    circle(img, cam, (mx + 10, my + 120), 34, YEL, INK, 5)
    fx3.label_pop(img, cam, 540, 400, 'FÉRIAS!', tl - 0.1, '#e3a03a')

def s_praia(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_praia(img, cam, tl)
    # guarda-sol
    line(img, cam, (560, 1640), (560, 560), hexc('#f4efe6'), 20)
    cols = ['#e3252d', '#fbf6ee', '#e3252d', '#fbf6ee', '#e3252d']
    for j, c in enumerate(cols):
        a0 = math.pi + j * math.pi / 5; a1 = a0 + math.pi / 5
        poly(img, cam, [(560, 640)] + [(560 + 480 * math.cos(a), 640 + 270 * math.sin(a)) for a in np.linspace(a0, a1, 6)], hexc(c), INK, 6)
    gela(img, cam, 310, 1690, 0.92, tl, 'feliz', oculos=True, chapeu=False, arms='cima')
    freezer(img, cam, 745, 1410, 0.72, tl)
    if tl > 0.45: fx3.label_pop(img, cam, 540, 300, 'ELA E O FREEZER', tl - 0.45, '#2f6f73')

def s_familia(img, tl, D, gt):
    """a família em volta da geladeira, esperando a resposta."""
    cam = push_in(tl, D, 0.07, 540, 1100)
    bg_coz(img, cam, tl)
    gela(img, cam, 540, 1560, 0.95, tl, 'triste', look=(0, 0.6))
    chibi(img, cam, 170, 1790, 1.25, tl, **MAE, expr='worried')
    chibi(img, cam, 920, 1790, 1.25, tl, **PAI, expr='worried')
    T.tito(img, cam, 540, 1960, 0.7, tl, expr='worried')
    for j, xx in enumerate((170, 920)):
        if tl > 0.3 + j * 0.35: fx.emoji(img, cam, xx, 960, 'question', 1.1, tl)

def s_casal(img, tl, D, gt):
    LC.two_shot(img, tl, MAE, PAI, 'worried', 'worried', bg=bg_cinza)

def s_mesa(img, tl, D, gt):
    """payoff: todo mundo na mesa, a geladeira feliz atrás."""
    cam = push_in(tl, D, 0.07, 540, 1150)
    bg_coz(img, cam, tl, True)
    soft(img, cam, (540, 1100), 850, hexc('#ffd98a'), 0.6)
    gela(img, cam, 540, 1420, 0.88, tl, 'feliz', tl < D * 0.45)
    chibi(img, cam, 195, 1700, 1.05, tl, **PAI, expr='laugh')
    chibi(img, cam, 420, 1710, 1.05, tl, **MAE, expr='happy')
    T.tito(img, cam, 665, 1700, 0.95, tl, expr='laugh')
    chibi(img, cam, 890, 1700, 1.05, tl, **VO, expr='happy')
    rect(img, cam, -60, 1600, 1140, 2100, hexc('#8a5a3a'), INK, 8)
    rect(img, cam, -60, 1570, 1140, 1690, hexc('#f4efe6'), INK, 7)
    pudim(img, cam, 540, 1680, 0.62, 0)
    for xx in (150, 930): ellipse(img, cam, xx, 1640, 110, 28, CREAM, 0, INK, 6); ellipse(img, cam, xx, 1628, 70, 24, hexc('#e9944a'), 0, INK, 4)
    if tl > 0.5: F4.emoji_burst(img, cam, 540, 800, 'coracao', tl - 0.5, 8, 380)
    if tl > 0.3: fx3.label_pop(img, cam, 540, 330, 'TODO MUNDO JUNTO', tl - 0.3, '#d0577a')

def s_cta(img, tl, D, gt):
    fase = int(max(0.0, tl - 1.6) / 0.9) if tl > 1.6 else -1
    bgs = [bg_azul, bg_lilas, bg_gold, bg_rosa]
    (bg_azul if fase < 0 else bgs[fase % 4])(img, push_in(tl, D + 2, 0.04), tl)
    gela(img, ID, 540, 1500, 1.22, tl, 'feliz' if fase % 2 and fase > 0 else 'malandro', arms='quadril')
    if fase >= 0 and fase % 2 == 1: fx.ono(img, ID, 860, 210, 'FOI ELE!', tl - 1.6 - fase * 0.9, 0.7)
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.18, prompt=f'COMENTA "{WORD}"', y=1080, skin='#fbf6ee', sleeve='#6bb8a6')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.1, 'quente', s_open, True), (0.9, 'quente', s_abre, False), (0.6, 'quente', c_char('pipo', 'shock', balao='FALOU?!'), True)],
 [(1.1, 'quente', c_gela('bravo', bg=bg_coral, talk=True, balao='FECHA A PORTA!'), True), (1.0, 'quente', s_frio, False), (0.6, 'frio', c_char('pipo', 'congelado', bg=bg_azul), True)],
 [(0.5, 'quente', s_dia(1, 'A PORTA'), False), (1.7, 'quente', s_abrefecha, False), (0.7, 'quente', s_nada, False),
  (0.7, 'quente', c_gela('bravo', bg=bg_rosa, balao='DE NOVO?!'), True), (0.6, 'quente', c_char('pipo', 'vergonha', bg=bg_verde, balao='SÓ OLHANDO...', shout=False, bsize=66), True)],
 [(0.5, 'quente', s_dia(2, 'O PUDIM'), False), (1.2, 'quente', s_fofoca, False), (0.9, 'quente', s_pudim, False), (0.7, 'drama', c_char(MAE, 'fulminante', bg=bg_rosa), True)],
 [(0.9, 'quente', s_dedo, False), (1.3, 'quente', s_colheradas, False), (0.9, 'quente', c_gela('malandro', bg=bg_lilas, talk=True, balao='DA TRAVESSA!', look=(-0.4, 0)), True),
  (0.6, 'quente', c_char('pipo', 'panico', bg=bg_verde), True)],
 [(0.5, 'quente', s_dia(3, 'O REFRI'), False), (1.6, 'quente', s_alface, False), (0.9, 'quente', s_procura, True), (0.6, 'quente', c_gela('malandro', bg=bg_verde, look=(0.6, 0), txt='HEHEHE'), True)],
 [(0.5, 'quente', s_dia(4, 'A GREVE'), False), (1.1, 'quente', s_greve, False), (0.9, 'quente', s_verdura, False), (0.7, 'quente', c_char(PAI, 'nojo', bg=bg_verde, ono='ECA!'), True)],
 [(0.5, 'quente', s_dia(5, 'AS FÉRIAS', bg_praia), False), (1.0, 'quente', s_mala, False), (1.4, 'quente', s_praia, False), (0.6, 'quente', c_char('pipo', 'chorando_rio', bg=bg_azul, balao='VOLTA!'), True)],
 [(1.5, 'quente', s_familia, False), (1.0, 'frio', s_casal, True), (0.9, 'frio', c_gela('triste', bg=bg_cinza, pts='...', look=(0, 0.5)), True)],
 [(1.1, 'sonho', c_gela('triste', bg=bg_noite, talk=True), True), (1.7, 'quente', s_mesa, False), (0.6, 'quente', c_gela('feliz', bg=bg_gold), True)],
 [(1.0, 'quente', s_cta, False), (0.06, 'quente', loop_end, True)],
]

def build(words_json=os.path.join(HERE, 'vo', 'words.json'), lead=0.12):
    d = json.load(open(words_json))
    t = lead; lines = []
    for x in d:
        st = t; sp = x['speech_end']
        lines.append(dict(start=st, dur=x['dur'], speech_end=st + sp, words=[(w[0], st + w[1], st + w[2]) for w in x['words']], spk=x['spk'], text=x['text']))
        t = st + sp + 0.06 + x['gap']
    total = t
    shots = []
    for i, ln in enumerate(lines):
        a = ln['start'] if i else 0.0
        b = lines[i + 1]['start'] if i + 1 < len(lines) else total
        plan = SB[i]; tw = sum(p[0] for p in plan); u = a
        for w, style, fn, cl in plan:
            dd = (b - a) * w / tw
            if fn is loop_end: dd = 1 / 30 * 2; u = b - dd
            shots.append(dict(a=u, b=u + dd, style=style, fn=fn, line=i, close=cl)); u += dd
    if shots[-1]['fn'] is loop_end: shots[-2]['b'] = shots[-1]['a']
    return lines, shots, total
