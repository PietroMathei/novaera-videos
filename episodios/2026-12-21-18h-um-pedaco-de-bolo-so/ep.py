"""Nesta Cidade 2112-18 — 'Um pedaço de bolo só'. Storyboard + desenho de cada plano.
Cada plano: (início em segundos dentro da fala, estilo, função(img, tl, D, gt), é_close)."""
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
import lib_fx4 as F4, lib_close as LC
from scenes8 import soft, heart
import tito as T

# ------------------------------------------------------------------ elenco
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
VIZ = dict(skin='escura', hair='afro', hair_col='grisalho', glasses=True, dress=True, shirt='#e3a33a', age=0.6, blink_seed=11)
OUTRA = dict(skin='morena', hair='wavy', hair_col='preto', dress=True, shirt='#4f9b7a', blink_seed=15)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i)
         for i, (s, h, c, sh) in enumerate([('media', 'side', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0'),
                                              ('clara', 'curly', 'ruivo', '#e3252d'), ('media', 'bald', 'grisalho', '#5a6fb0')])]
YEL = hexc('#ffd84a'); GOLD = hexc('#ffc65a'); SKIN = '#e5a77f'; ASH = '#a9a9ad'; PIPO_SLEEVE = '#f08a3c'

def _label(img, cam, x, y, txt, k, col='#2f2a33', s=1.0):
    """etiqueta sem o corte da última letra que o label_pop da biblioteca faz com o espaçamento."""
    if k < 0: return
    q = back_out(clamp(k / 0.3), 2.0); c = Cam(cam.z * s * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt.upper(), 'black', 64, CREAM, 0, INK, 1400); w = rgba.shape[1] / 2 + 40
    rrect(img, c, x - w, y - 56, x + w, y + 56, 12, hexc(col), hexc('#c9a24a'), 8)
    blit_rgba(img, rgba, *c.p(x, y), c.z)
fx3.label_pop = _label

def C(): return Cam(1, 0, 0, 540, 900)
def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)
def tint(img, k, col=(16, 18, 52)):
    if k > 0: img[:] = cv2.addWeighted(img, 1 - k, np.full_like(img, col), k, 0)
def bg(name, tod='dia', seed=1, dark=0.0, blur=0):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed); tint(img, dark)
        if blur: fx.blur(img, blur)
    return f
def pop_k(tl, t0=0.0, d=0.25): return clamp((tl - t0) / d)
def named(fn, n): fn.__qualname__ = n; return fn

# ------------------------------------------------------------------ a regra: perder a cor
def cinza_mask(img, before, m):
    """dessatura (0..1 por pixel em m) só onde o personagem foi desenhado."""
    ch = (np.abs(img.astype(np.int16) - before).max(axis=2) > 2).astype(np.float32)
    m = np.clip(m, 0, 1) * ch
    ys, xs = np.where(m > 0.01)
    if not len(ys): return
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    r = img[y0:y1, x0:x1].astype(np.float32); mm = m[y0:y1, x0:x1, None]
    g = r @ np.array([0.3, 0.55, 0.15], np.float32)
    g = np.stack([g * 0.93 + 4, g * 0.95 + 5, g * 0.99 + 8], 2)
    img[y0:y1, x0:x1] = np.clip(r * (1 - mm) + g * mm, 0, 255).astype(np.uint8)

def gchibi(img, cam, x, y, s, t, g=None, **o):
    """chibi com partes cinza: g = dict(hand, arm, body, head, mouth) de 0 a 1 (ou um número = tudo)."""
    if not g: return chibi(img, cam, x, y, s, t, **o)
    if not isinstance(g, dict): g = dict(body=g, head=g)
    before = img.copy().astype(np.int16)
    a = chibi(img, cam, x, y, s, t, **o)
    R = a['r'] * cam.z; hx, hy = cam.p(*a['head']); cx, cy = cam.p(*a['chest'])
    m = np.zeros(img.shape[:2], np.float32)
    neck = int(clamp(hy + R * 0.98, 0, H))
    if g.get('body'): m[neck:] = g['body']
    if g.get('head'):
        hm = np.zeros_like(m); cv2.rectangle(hm, (0, 0), (W, neck), 1.0, -1)
        cv2.circle(hm, (int(hx), int(hy)), int(R * 1.05), 1.0, -1)
        m = np.maximum(m, hm * g['head'])
        if not g.get('body'): m[int(min(H, neck + 2)):] = 0
    for i, h_ in enumerate(a['hands']):
        px, py = cam.p(*h_)
        if g.get('hand'): 
            hm = np.zeros_like(m); cv2.circle(hm, (int(px), int(py)), int(R * 0.36), 1.0, -1); m = np.maximum(m, hm * g['hand'])
        if g.get('arm'):
            sh = cam.p(a['chest'][0] + (-1 if i == 0 else 1) * a['r'] * 0.72, a['chest'][1] + a['r'] * 0.3)
            hm = np.zeros_like(m); cv2.line(hm, (int(sh[0]), int(sh[1])), (int(px), int(py)), 1.0, int(R * 0.5)); m = np.maximum(m, hm * g['arm'])
    if g.get('mouth') and not g.get('head'):
        hm = np.zeros_like(m); cv2.ellipse(hm, (int(hx), int(hy + R * 0.55)), (int(R * 0.62), int(R * 0.36)), 0, 0, 360, 1.0, -1); m = np.maximum(m, hm * g['mouth'])
    if R > 30: m = cv2.blur(m, (int(R * 0.06) * 2 + 1,) * 2)
    cinza_mask(img, before, m)
    return a

# ------------------------------------------------------------------ desenhos próprios
def chama(img, cam, x, y, s, t, k=1.0):
    if k <= 0: return
    f = (1 + 0.12 * math.sin(t * 17) + 0.06 * math.sin(t * 31)) * k
    soft(img, cam, (x, y - 20 * s), 230 * s, GOLD, 0.55 * k)
    lean = 5 * s * math.sin(t * 6)
    poly(img, cam, [(x - 17 * s * f, y - 8 * s), (x - 12 * s, y - 34 * s * f), (x + lean, y - 74 * s * f), (x + 13 * s, y - 32 * s * f), (x + 17 * s * f, y - 8 * s), (x, y + 6 * s)], hexc('#ff9a2a'), INK, 4 * s)
    poly(img, cam, ellipse_pts(x + lean * 0.3, y - 16 * s, 8 * s, 18 * s * f), hexc('#fff0a0'))

def bolo(img, cam, x, y, s, t, lit=1.0, vela=True, smoke=None, prato=True):
    """um pedaço de bolo (base em y) com UMA vela. ~150*s de altura + vela."""
    if prato:
        poly(img, cam, ellipse_pts(x, y, 185 * s, 30 * s), CREAM, INK, 6 * s)
    p = [(x - 120 * s, y - 8 * s), (x + 125 * s, y - 8 * s), (x + 125 * s, y - 140 * s), (x - 120 * s, y - 112 * s)]
    poly(img, cam, p, hexc('#e9b36a'), INK, 6 * s)
    poly(img, cam, [(x - 120 * s, y - 52 * s), (x + 125 * s, y - 58 * s), (x + 125 * s, y - 82 * s), (x - 120 * s, y - 72 * s)], hexc('#f58fa8'))
    poly(img, cam, [(x - 130 * s, y - 104 * s), (x + 132 * s, y - 128 * s), (x + 132 * s, y - 166 * s), (x - 20 * s, y - 176 * s), (x - 130 * s, y - 132 * s)], hexc('#fff3e4'), INK, 6 * s)
    for k, dx in enumerate((-90, -30, 40, 100)):
        poly(img, cam, ellipse_pts(x + dx * s, y - (100 + dx * 0.1) * s, 17 * s, (20 + 7 * (k % 2)) * s), hexc('#fff3e4'))
    circle(img, cam, (x + 88 * s, y - 180 * s), 24 * s, hexc('#e3252d'), INK, 5 * s)
    if vela:
        vx = x + 5 * s
        rect(img, cam, vx - 11 * s, y - 275 * s, vx + 11 * s, y - 165 * s, hexc('#7fc6e8'), INK, 4 * s)
        for q in range(3): line(img, cam, (vx - 10 * s, y - (185 + q * 32) * s), (vx + 10 * s, y - (200 + q * 32) * s), CREAM, 7 * s)
        line(img, cam, (vx, y - 275 * s), (vx, y - 288 * s), INK, 4 * s)
        chama(img, cam, vx, y - 290 * s, s, t, lit)
        if smoke is not None and smoke > 0:
            for q in range(4):
                u = (smoke * 0.9 + q * 0.22) % 1
                xx = vx + 26 * s * math.sin(u * 7 + q); yy = y - (300 + u * 260) * s
                alpha_draw(img, lambda L, sh, xx=xx, yy=yy, u=u: circle(L, sh(cam), (xx, yy), (16 + 26 * u) * s, hexc('#e9e4f0')), 0.55 * (1 - u))

def nota(img, cam, x, y, s, col=YEL, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    P = lambda a, b: (x + (a * ca - b * sa) * s, y + (a * sa + b * ca) * s)
    for c_, w in ((INK, 20), (col, 10)):
        polyline(img, cam, [P(16, 0), P(16, -86), P(48, -66)], c_, w * s)
    poly(img, cam, [P(26 * math.cos(a), 18 * math.sin(a)) for a in np.linspace(0, 6.28, 20)], col, INK, 5 * s)

def notas(img, cam, t, x, y, n=4, s=1.0, spread=420, rise=420, torta=0.2, col=YEL):
    for i in range(n):
        u = (t * 0.55 + i / n) % 1
        a = math.sin(i * 2.4) 
        k = math.sin(u * math.pi)
        if k > 0.08: nota(img, cam, x + a * spread * (0.4 + 0.6 * u) + 25 * math.sin(t * 4 + i), y - u * rise, s * (0.5 + 0.6 * k), col, torta * math.sin(t * 5 + i * 1.7))

def coz(img, cam, t, tod='noite', dark=0.52, glow=None):
    """a cozinha de casa; de noite a janela fica escura."""
    SETS['cozinha'](img, cam, t, 'dia', 3)
    if tod == 'noite':
        rect(img, cam, 295, 150, 830, 740, hexc('#dfe9e2'))
        rect(img, cam, 350, 190, 750, 620, hexc('#1a2150'), hexc('#f7ead0'), 22)
        circle(img, cam, (650, 290), 42, hexc('#fff3c9'))
        for k in range(9): circle(img, cam, (385 + (k * 97) % 340, 230 + (k * 61) % 350), 4, CREAM)
        line(img, cam, (550, 190), (550, 620), hexc('#f7ead0'), 12); line(img, cam, (350, 405), (750, 405), hexc('#f7ead0'), 12)
        for sx in (0, 1):
            x0 = 330 if sx == 0 else 770; d = 1 if sx == 0 else -1
            poly(img, cam, [(x0, 160), (x0 + d * 110, 160), (x0 + d * 50, 400), (x0 + d * 15, 640), (x0 - d * 30, 640)], hexc('#e8b94a'), INK, 6)
        tint(img, dark)
    if glow: soft(img, cam, glow, 620, GOLD, 0.42 + 0.04 * math.sin(t * 13))

def mesa(img, cam, y=1420):
    rect(img, cam, 60, y, 1020, y + 60, hexc('#a5703f'), INK, 7)
    rect(img, cam, 110, y + 60, 160, y + 480, hexc('#8a5a32'), INK, 6); rect(img, cam, 920, y + 60, 970, y + 480, hexc('#8a5a32'), INK, 6)

def COZ_N(i, c, t): coz(i, c, t, glow=(540, 1500)); 
def COZ_NB(i, c, t): coz(i, c, t, dark=0.55, glow=(540, 1600)); fx.blur(i, 6)
def COZ_APAG(i, c, t): coz(i, c, t, dark=0.6); fx.blur(i, 6)
def COZ_D(i, c, t): coz(i, c, t, 'dia'); fx.blur(i, 6)
def QUARTO(i, c, t): SETS['quarto_madrugada'](i, c, t, 'noite', 2); fx.blur(i, 6)
def FESTA(i, c, t): coz(i, c, t, dark=0.22, glow=(540, 1400)); fx.blur(i, 6)

def calendario(img, cam, x, y, s, mes, dia=None, label=None, k=1.0, q='', col='#e3252d'):
    rrect(img, cam, x - 330 * s, y - 330 * s, x + 330 * s, y + 360 * s, 24 * s, CREAM, INK, 9 * s)
    rrect(img, cam, x - 330 * s, y - 330 * s, x + 330 * s, y - 190 * s, 24 * s, hexc(col), INK, 9 * s)
    text(img, mes, *cam.p(x, y - 260 * s), 'black', int(76 * s), CREAM, 0, scale=cam.z)
    for r in range(4):
        for c_ in range(6):
            n = r * 6 + c_ + 1; px, py = x + (c_ - 2.5) * 100 * s, y + (-115 + r * 125) * s
            text(img, str(n), *cam.p(px, py), 'black', int(54 * s), INK if n != dia else hexc('#e3252d'), 0, scale=cam.z)
            if n == dia and k > 0:
                m = max(3, int(34 * k)); pts = [(px + math.cos(a - 1.5) * 58 * s, py + math.sin(a - 1.5) * 52 * s) for a in np.linspace(0, 6.5 * k, m)]
                polyline(img, cam, pts, hexc('#e3252d'), 11 * s)

# ------------------------------------------------------------------ fábrica de planos
def scene(n, setfn, draw, label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, dx=0, ly=330, lt=0.1):
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, 1200)
        setfn(img, cam, tl); draw(img, cam, tl, D)
        if label: fx3.label_pop(img, ID, 540, ly, label, pop_k(tl, lt) if tl >= lt else -1, lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def SUN(c1, c2): return lambda i, c, t: fx.sunburst(i, t, c1, c2)

def close(char, expr, bgf, extras=(), talk=False, g=None, tears=0.0, balao=None, cy=820, by=270, fill=0.42, cx=540, over=None, pose='idle', look=(0, 0), n=None, kw0=None):
    def f(img, tl, D, gt):
        kw = dict(kw0 or {})
        if tears: kw['tears'] = tears * (0.4 + 0.6 * clamp(tl / max(D, .1)))
        gg = g(tl, D) if callable(g) else g
        ex = expr(tl, D) if callable(expr) else expr
        dr = (lambda i, c, x, y, s, t, **o: gchibi(i, c, x, y, s, t, g=gg, **o)) if gg else None
        LC.close(img, tl, char, ex, fill, cx, cy, bg=bgf, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, draw=dr, **kw)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), 60, col=CREAM, maxw=800)
    return named(f, n or 's_close')
P_ = lambda expr, bgf=QUARTO, **k: close('pipo', expr, bgf, cy=860, **k)
M_ = lambda expr, bgf=COZ_NB, **k: close(MAE, expr, bgf, **k)

# ------------------------------------------------------------------ planos especiais
G_OPEN = dict(body=1.0)
def _aniv(img, t, lit=1.0):
    bolo(img, ID, 540, 1890, 1.0, t, lit)
def s_open(img, tl, D, gt):
    """1º quadro: rosto da mãe grande, cantando baixinho, corpo já cinza, bolo com uma vela só."""
    LC.close(img, tl, MAE, 'sad', 0.42, 540, 800, bg=COZ_NB, push=0.04, D=D + 1, talk=True, tears=0.5,
             draw=lambda i, c, x, y, s, t, **o: gchibi(i, c, x, y, s, t, g=G_OPEN, **o))
    soft(img, ID, (540, 1560), 620, GOLD, 0.30)
    notas(img, ID, tl + 0.4, 540, 620, 4, 1.0, 460, 380)
    _aniv(img, tl)
def s_end(img, tl, D, gt): s_open(img, tl * 0.98 - D, D, gt) if False else s_open(img, tl, D, gt)
def loop_end(img, tl, D, gt): s_open(img, 0.0, 1.8, 0.0)
def s_cta(img, tl, D, gt): pass

def _wide(g, expr='sad', talk=True, lit=1.0, char=MAE):
    def d(img, cam, tl, D):
        gchibi(img, cam, 430, 1800, 1.6, tl, g=g, **dict(char, expr=expr, pose='idle', talk=talk))
        mesa(img, cam); bolo(img, cam, 790, 1425, 0.85, tl, lit)
        if talk: notas(img, cam, tl, 560, 900, 3, 0.8, 300, 380)
    return d
s_wide = scene('s_wide', COZ_N, _wide(dict(body=1.0)), 'SOZINHA', '#5a6070')

def _dorme(img, cam, tl, D):
    pipo(img, cam, 540, 1700, 1.6, tl, expr='sleep', pose='idle')
    for k in range(3):
        u = (tl * 0.6 + k / 3) % 1; text(img, 'Z', 720 + u * 160, 900 - u * 260, 'black', int(70 + 50 * u), hexc('#bcd3ff'), 6, INK, alpha=1 - u)
s_dorme = scene('s_dorme', bg('quarto_madrugada', 'noite', 2), _dorme, 'PRA NINGUÉM ACORDAR', '#2f3157', 0.8)
s_vela = scene('s_vela', lambda i, c, t: (coz(i, c, t, dark=0.62, glow=(540, 800)), fx.blur(i, 8)), lambda i, c, tl, D: bolo(i, c, 540, 1370, 2.1, tl), None, push=0.09)
def _cal(mes, dia, q=''):
    return lambda i, c, tl, D: calendario(i, c, 540, 880, 1.15, mes, dia, k=clamp((tl - 0.15) / 0.45))
s_cal = scene('s_cal', SUN('#8a3a52', '#d0577a'), _cal('DEZEMBRO', 21), 'ANIVERSÁRIO DELA', '#d0577a', 0.92, ly=330)

# a escolha
def _lado(img, x0, c1, c2, wd, on, t, k):
    sub = np.zeros_like(img); fx.sunburst(sub, t, c1, c2)
    img[:, x0:x0 + 540] = sub[:, 270:810]
def s_escolha(hi):
    def f(img, tl, D, gt):
        on = hi(tl)
        _lado(img, 0, '#3f5fa8', '#7f9fe0', '', 0, tl, 0); _lado(img, 540, '#d9822a', '#f7c46a', '', 0, tl, 0)
        rect(img, ID, 534, 0, 546, H, INK)
        pipo(img, ID, 270, 1650, 1.35, tl, expr='sad', pose='pray')
        pipo(img, ID, 810, 1650, 1.35, tl + 1, expr='laugh', pose='arms_up', hat='festa')
        for i, (x, wd, col) in enumerate(((290, 'DESCULPA', '#2f4a90'), (790, 'SURPRESA', '#c9573a'))):
            big = 1.0 + (0.06 * back_out(clamp((tl - on[1]) / 0.2)) if on and on[0] == i else 0)
            y = 560; w = 192 * big
            rrect(img, ID, x - w, y - 105 * big, x + w, y + 105 * big, 30, CREAM if not (on and on[0] == i) else YEL, INK, 10)
            text(img, wd, x, y, 'black', int(60 * big), hexc(col), 0, maxw=2000)
        text(img, 'OU', 540, 780, 'black', 100, CREAM, 14, INK)
    return named(f, 's_escolha')
s_esc1 = s_escolha(lambda tl: (0, 0.0) if tl < 0.75 else (1, 0.75))
s_esc2 = s_escolha(lambda tl: (1, 0.0))
s_esc3 = s_escolha(lambda tl: None)
s_esc4 = s_escolha(lambda tl: (0, 0.0))

# a regra
def _rua(img, cam, tl, D):
    for i in range(4):
        gchibi(img, cam, 130 + i * 275, 1690 + 30 * (i % 2), 1.05, tl + i, g=clamp((tl - 0.3) / max(0.3, D - 0.5)) if i == 2 else None,
               **dict(CROWD[i] if i != 2 else CROWD[4], expr='happy' if i != 2 else 'sad', pose='walk' if i != 2 else 'idle'))
s_rua = scene('s_rua', bg('rua', 'dia', 4), _rua, 'NESTA CIDADE', '#2f3157')
def mao(img, cam, x, y, s, k, sleeve=None):
    """mão aberta grande: o cinza sobe da ponta dos dedos (k 0..1)."""
    b = img.copy().astype(np.int16)
    limb(img, cam, (x, y + 900 * s), (x, y + 180 * s), hexc(sleeve or SKIN), 200 * s, 10 * s)
    for dx, h_, r in ((-120, 300, -0.16), (-42, 360, -0.05), (40, 345, 0.05), (118, 270, 0.17)):
        limb(img, cam, (x + dx * s, y - 20 * s), (x + dx * s + math.sin(r) * h_ * s, y - h_ * s), hexc(SKIN), 72 * s, 10 * s)
    limb(img, cam, (x + 120 * s, y + 110 * s), (x + 260 * s, y - 60 * s), hexc(SKIN), 74 * s, 10 * s)
    rrect(img, cam, x - 160 * s, y - 60 * s, x + 158 * s, y + 220 * s, 80 * s, hexc(SKIN), INK, 10 * s)
    rrect(img, cam, x - 150 * s, y - 50 * s, x + 148 * s, y + 120 * s, 60 * s, hexc(SKIN))
    for q in (-40, 40): polyline(img, cam, [(x - 90 * s, y + (90 + q) * s), (x, y + (70 + q) * s), (x + 80 * s, y + (95 + q) * s)], lerpc(hexc(SKIN), INK, 0.35), 6 * s)
    yy = np.arange(H, dtype=np.float32)[:, None]; edge = cam.p(0, lerp(y - 460 * s, y + 520 * s, k))[1]
    cinza_mask(img, b, np.broadcast_to(np.clip((edge - yy) / 60, 0, 1), (H, W)).copy())
s_dedos = scene('s_dedos', SUN('#c98a4a', '#f0c48a'), lambda i, c, tl, D: mao(i, c, 520, 1080, 1.25, 0.05 + 0.38 * clamp((tl - 0.3) / max(0.3, D - 0.6))), 'PELA PONTA DOS DEDOS', '#5a6070', 0.8, ly=290)
def _cor(img, cam, tl, D):
    gchibi(img, cam, 540, 1800, 1.9, tl, g=clamp(tl / max(0.2, D * 0.8)), **dict(CROWD[4], expr='worried', pose='shrug'))
s_cor = scene('s_cor', SUN('#e98a6a', '#f7c4a6'), _cor, 'PERDENDO A COR', '#5a6070', 0.95)

# manhã / almoço / noite
def _manha(img, cam, tl, D):
    gchibi(img, cam, 380, 1800, 1.6, tl, g=dict(hand=1.0), **dict(MAE, expr='happy', pose='wave'))
    mesa(img, cam); 
    rrect(img, cam, 720, 1310, 830, 1420, 16, hexc('#e9785f'), INK, 6); polyline(img, cam, [(830, 1335), (870, 1350), (830, 1395)], INK, 10)
    for k in range(2): polyline(img, cam, [(755 + k * 40 + 10 * math.sin(tl * 4 + j), 1295 - j * 22) for j in range(5)], CREAM, 7)
s_manha = scene('s_manha', lambda i, c, t: coz(i, c, t, 'dia'), _manha, 'DE MANHÃ', '#e3a33a')
s_mao = scene('s_mao', SUN('#8a93a6', '#c2c9d6'), lambda i, c, tl, D: mao(i, c, 520, 1080, 1.25, 0.66), 'JÁ ESTAVA CINZA', '#5a6070', 0.9, ly=290, push=0.09)
def _unif(img, cam, tl, D):
    d = gchibi(img, cam, 760, 1800, 1.6, tl, g=dict(hand=1.0), **dict(MAE, expr='sad', pose='idle'))
    pipo(img, cam, 320, 1770, 1.45, tl, expr='neutral', pose='point', talk=True)
s_unif = scene('s_unif', lambda i, c, t: coz(i, c, t, 'dia'), _unif)
def s_unif_b(img, tl, D, gt):
    s_unif(img, tl, D, gt); F4.balao(img, ID, 420, 600, 'CADÊ O MEU UNIFORME?', tl - 0.05, (-0.3, 1), 62, maxw=620)
s_unif_b.__qualname__ = 's_unif'
def _almoco(img, cam, tl, D):
    gchibi(img, cam, 540, 1800, 1.75, tl, g=dict(hand=1.0, arm=clamp((tl - 0.3) / 0.8)), **dict(MAE, expr='worried', pose='hold'))
    fx2.bubbles(img, cam, tl, 14, 6)
s_almoco = scene('s_almoco', lambda i, c, t: coz(i, c, t, 'dia'), _almoco, 'NO ALMOÇO, O BRAÇO', '#5a6070', 0.85)
def _braco(img, cam, tl, D):
    b = img.copy().astype(np.int16)
    limb(img, cam, (1250, 620), (420, 1080), hexc(SKIN), 210, 11)
    circle(img, cam, (400, 1090), 125, hexc(SKIN), INK, 11)
    cinza_mask(img, b, np.ones((H, W), np.float32) * 1.0)
    for k in range(9):
        a = k * 0.8; circle(img, cam, (330 + 170 * math.cos(a) + k * 12, 1180 + 60 * math.sin(a * 1.7)), 50 + 14 * math.sin(k * 2.1), hexc('#eaf6ff'), hexc('#8fb8d0'), 5)
    fx2.bubbles(img, cam, tl, 18, 3)
s_sabao = scene('s_sabao', SUN('#4f8fa8', '#9fd0e0'), _braco, 'SABÃO DA LOUÇA?', '#2f6f73', 0.95)
def _compra(img, cam, tl, D):
    chibi(img, cam, 800, 1560, 1.1, tl, **dict(CROWD[7], hat='chef', expr='happy', pose='idle', shirt='#ffffff'))
    rect(img, cam, -40, 1420, 1120, 1500, hexc('#c48a52'), INK, 7); rect(img, cam, -40, 1500, 1120, 1960, hexc('#8a5a32'), INK, 7)
    gchibi(img, cam, 330, 1860, 1.65, tl, g=dict(hand=1, arm=1, body=0.5), **dict(MAE, expr='happy', pose='point'))
s_compra = scene('s_compra', bg('padaria_dentro', 'noite', 3, 0.15), _compra, 'DE NOITE', '#2f3157')
s_umso = scene('s_umso', SUN('#6b4a7a', '#a884b8'), lambda i, c, tl, D: bolo(i, c, 540, 1290, 2.3, tl, vela=False), 'UM PEDAÇO SÓ', '#d0577a', ly=420)
def _uma(img, cam, tl, D):
    bolo(img, cam, 540, 1370, 2.1, tl, clamp((tl - 0.45) / 0.15))
s_umavela = scene('s_umavela', lambda i, c, t: (coz(i, c, t, dark=0.62), fx.blur(i, 8)), _uma, 'UMA VELA SÓ', '#d0577a', ly=330)

# o que ela sabe
def _sabe(mes, dia, icon):
    def d(img, cam, tl, D):
        calendario(img, cam, 540, 800, 0.92, mes, dia, k=clamp((tl - 0.05) / 0.25), col='#2f6f73')
        icon(img, cam, tl)
    return d
def _vac(img, cam, t):
    c = Cam(cam.z, 0, 0, 540, 900); x, y = 800, 1230
    rrect(img, cam, x - 170, y - 34, x + 40, y + 34, 10, hexc('#d9f0ff'), INK, 7); rect(img, cam, x - 150, y - 24, x - 40, y + 24, hexc('#6fc0f0'))
    line(img, cam, (x - 170, y), (x - 270, y), INK, 8); rect(img, cam, x + 40, y - 8, x + 100, y + 8, hexc('#8a93a6'), INK, 5); rect(img, cam, x + 100, y - 40, x + 118, y + 40, hexc('#8a93a6'), INK, 5)
def _prv(img, cam, t):
    rect(img, cam, 690, 1110, 920, 1380, CREAM, INK, 7); text(img, '10', *cam.p(805, 1200), 'black', 100, hexc('#e3252d'), 0, scale=cam.z)
    for k in range(3): line(img, cam, (720, 1280 + k * 30), (890, 1280 + k * 30), hexc('#8a93a6'), 6)
def _dnt(img, cam, t):
    x, y = 800, 1210
    poly(img, cam, [(x - 80, y - 70), (x - 30, y - 90), (x, y - 72), (x + 30, y - 90), (x + 80, y - 70), (x + 85, y), (x + 55, y + 110), (x + 25, y + 110), (x, y + 30), (x - 25, y + 110), (x - 55, y + 110), (x - 85, y)], hexc('#ffffff'), INK, 9)
    for sx in (-1, 1): circle(img, cam, (x + sx * 28, y - 20), 9, INK)
    polyline(img, cam, [(x - 20, y + 5), (x, y + 18), (x + 20, y + 5)], INK, 6)
s_vacina = scene('s_vacina', SUN('#2f6f73', '#5fb3a4'), _sabe('MARÇO', 8, _vac), 'A MINHA VACINA', '#2f6f73', 0.95, lt=0.02)
s_prova = scene('s_prova', SUN('#c98a2a', '#f7c46a'), _sabe('JUNHO', 17, _prv), 'A MINHA PROVA', '#c9573a', 0.95, lt=0.02)
s_dente = scene('s_dente', SUN('#5a6fb0', '#9fb3e8'), _sabe('AGOSTO', 3, _dnt), 'O MEU PRIMEIRO DENTE', '#5a6fb0', 0.8, lt=0.02)
def _naosei(img, cam, tl, D):
    calendario(img, cam, 540, 860, 1.1, 'O DIA DELA', None, col='#6a6a72')
    text(img, '?', *cam.p(540, 940), 'black', 520, hexc('#e3252d'), 24, INK, scale=cam.z * (back_out(clamp(tl / 0.2)) + .001))
s_naosei = scene('s_naosei', SUN('#4a4a55', '#7a7a86'), _naosei)

# manda pra alguém
def _fone(img, cam, tl, D):
    x, y = 540, 860; q = clamp((tl - 0.35) / 0.5)
    rrect(img, cam, x - 250, y - 480, x + 250, y + 480, 54, INK); rrect(img, cam, x - 225, y - 450, x + 225, y + 450, 40, hexc('#e9dfd0'))
    rect(img, cam, x - 225, y - 400, x + 225, y - 290, hexc('#2f6f73')); circle(img, cam, (x - 160, y - 345), 40, hexc('#d0577a'), CREAM, 5); heart(img, cam, x - 160, y - 345, 18, CREAM, 0)
    text(img, 'QUEM VOCÊ AMA', *cam.p(x + 52, y - 345), 'black', 33, CREAM, 0, scale=cam.z)
    yy = lerp(y + 520, y - 40, back_out(q))
    if q > 0:
        rrect(img, cam, x - 130, yy - 200, x + 205, yy + 200, 24, hexc('#c8f0c0'), INK, 5); rrect(img, cam, x - 110, yy - 180, x + 185, yy + 130, 16, hexc('#3a2f5a'))
        bolo(img, cam, x + 38, yy + 110, 0.62, tl)
        poly(img, cam, [(x + 15, yy - 60), (x + 15, yy + 20), (x + 80, yy - 20)], CREAM, INK, 5)
        text(img, '✓✓', *cam.p(x + 150, yy + 166), 'black', 34, hexc('#3f8fe0'), 0, scale=cam.z)
    if tl > 0.8: 
        for k in range(4): heart(img, cam, x + 300 * math.sin(k * 1.9 + 1), y - 200 - ((tl * 260 + k * 140) % 560), 30, hexc('#e8415a'), 5)
s_fone = scene('s_fone', SUN('#c9573a', '#f2a07a'), _fone, 'MANDA PRA ESSA PESSOA', '#2f3157', 0.76, ly=290)

# a porta
def s_porta(img, tl, D, gt):
    op = 0.1 + 0.75 * ease_out(clamp((tl - 0.1) / 0.5))
    cam = push_in(tl, D, 0.05)
    SETS['porta_fresta'](img, cam, tl, 'noite', 3, open_=op, face=lambda i, c, x, y: pipo(i, c, 540, 1690, 1.5, tl, expr='shock' if tl > 0.7 else 'worried', pose='idle') if tl > 0.25 else None)
    fx.ono(img, ID, 800, 520, 'NHEEEC', tl - 0.1, 0.8, col=YEL)
def s_apaga(img, tl, D, gt):
    q = clamp((tl - 0.25) / 0.1)
    LC.close(img, tl, MAE, 'shock', 0.40, 540, 790, bg=COZ_NB if q < 1 else COZ_APAG, push=0.05, D=D, extras=('gota',),
             draw=lambda i, c, x, y, s, t, **o: gchibi(i, c, x, y, s, t, g=dict(body=1, head=0.75), **o))
    bolo(img, ID, 540, 1880, 0.95, tl, 1 - q, smoke=tl - 0.25 if q >= 1 else None)
    fx.ono(img, ID, 800, 330, 'FUUU!', tl - 0.2, 0.95, col=CREAM)
def _esconde(img, cam, tl, D):
    q = ease_out(clamp(tl / 0.35))
    bolo(img, cam, lerp(860, 625, q), lerp(1330, 1440, q), 0.75, tl, 0, smoke=tl)
    gchibi(img, cam, 520, 1800, 1.75, tl, g=dict(body=1, head=0.75), **dict(MAE, expr='cringe', pose='shrug', sweat=1.0))
s_esconde = scene('s_esconde', lambda i, c, t: coz(i, c, t, dark=0.5), _esconde, 'ESCONDEU O BOLO', '#5a6070', 0.9)
GQ = dict(body=1, head=0.85)
def _cinza_wide(img, cam, tl, D):
    fx2.god_rays(img, cam, tl)
    gchibi(img, cam, 540, 1800, 1.75, tl, g=GQ, **dict(MAE, expr='sad', pose='idle'))
s_cinza = scene('s_cinza', lambda i, c, t: coz(i, c, t, dark=0.45), _cinza_wide, 'QUASE TODA CINZA', '#5a6070', 0.9, push=0.07)
def _copo(img, cam, tl, D):
    x = lerp(900, 560, ease_out(clamp(tl / 0.4))); b = img.copy().astype(np.int16)
    limb(img, cam, (1300, 1300), (x + 120, 1010), hexc(SKIN), 170, 10); circle(img, cam, (x + 70, 1000), 110, hexc(SKIN), INK, 10)
    cinza_mask(img, b, np.ones((H, W), np.float32))
    poly(img, cam, [(x - 130, 760), (x + 130, 760), (x + 100, 1180), (x - 100, 1180)], hexc('#d9f0ff'), INK, 9)
    poly(img, cam, [(x - 118, 880 + 8 * math.sin(tl * 6)), (x + 118, 880 - 8 * math.sin(tl * 6)), (x + 95, 1172), (x - 95, 1172)], hexc('#7fc6f0'))
    for j in range(4): limb(img, cam, (x + 105, 910 + j * 58), (x + 5, 915 + j * 58), hexc(ASH), 46, 7)
s_copo = scene('s_copo', SUN('#3a4a70', '#6a7fae'), _copo, 'E ELA PERGUNTOU DE MIM', '#5a6070', 0.76)

# acende e canta
def _fosforo(img, cam, tl, D):
    q = ease_out(clamp(tl / 0.45)); lit = clamp((tl - 0.6) / 0.15)
    bolo(img, cam, 440, 1390, 2.0, tl, lit)
    hx, hy = lerp(1100, 560, q), lerp(1200, 790, q)
    line(img, cam, (hx, hy), (hx + 170, hy + 130), hexc('#d9b07a'), 16); chama(img, cam, hx, hy, 0.8, tl + 3)
    limb(img, cam, (hx + 700, hy + 760), (hx + 220, hy + 190), hexc(PIPO_SLEEVE), 130, 9); circle(img, cam, (hx + 190, hy + 160), 80, hexc(SKIN), INK, 9)
s_acende = scene('s_acende', lambda i, c, t: (coz(i, c, t, dark=0.6, glow=(480, 800)), fx.blur(i, 8)), _fosforo, 'DE NOVO', '#c9573a', ly=300)
def _canta(img, cam, tl, D):
    notas(img, cam, tl * 1.4, 400, 950, 6, 1.1, 520, 620, 0.6)
    pipo(img, cam, 360, 1760, 1.6, tl, expr='laugh', pose='arms_up', talk=True)
    gchibi(img, cam, 790, 1800, 1.5, tl, g=GQ, **dict(MAE, expr='shock', pose='idle'))
s_canta = scene('s_canta', lambda i, c, t: coz(i, c, t, dark=0.35, glow=(400, 1300)), _canta, 'ALTO!', '#e3252d', 1.3)
def _over_notes(img, tl, D): notas(img, ID, tl * 1.5, 540, 700, 7, 1.2, 560, 600, 0.9)
def _over_desaf(img, tl, D):
    _over_notes(img, tl, D); fx.ono(img, ID, 540, 270, 'LÁÁÁ-LÁ-LÍÍÍ!', tl - 0.05, 0.95, col=YEL)

# a rua inteira
def janela(img, cam, x, y, w, h, who=None, on=1.0, t=0.0, sc=0.7, g=None, wall='#c96a5a'):
    rect(img, cam, x - w, y - h, x + w, y + h, lerpc(hexc('#2a3060'), hexc('#ffe39a'), on), INK, 8)
    if who and on > 0.3:
        gchibi(img, cam, x, y + h + 215 * sc, sc, t, g=g, **dict(who, expr='laugh', pose='arms_up', talk=True))
        rect(img, cam, x - w - 14, y + h, x + w + 14, y + h + 300 * sc, hexc(wall))
    rect(img, cam, x - w - 18, y + h - 4, x + w + 18, y + h + 26, CREAM, INK, 7)
def s_vizinha(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 900)
    img[:] = hexc('#8a4f5a')
    for r in range(24):
        for c_ in range(8): rect(img, cam, c_ * 160 - 80 * (r % 2), r * 84, c_ * 160 - 80 * (r % 2) + 150, r * 84 + 76, hexc('#99606a') if (r + c_) % 3 else hexc('#a56a72'))
    on = clamp((tl - 0.25) / 0.1)
    rect(img, cam, 180, 330, 900, 1240, lerpc(hexc('#2a3060'), hexc('#ffe39a'), on), INK, 12)
    chibi(img, cam, 540, 1690, 2.0, tl, **dict(VIZ, expr='sleep' if tl < 0.35 else 'laugh', pose='idle' if tl < 0.35 else 'arms_up', talk=tl > 0.35))
    rect(img, cam, -40, 1262, 1120, 1960, hexc('#99606a')); rect(img, cam, 140, 1236, 940, 1300, CREAM, INK, 9)
    for sx in (-1, 1): rect(img, cam, 540 + sx * 450 - 85, 330, 540 + sx * 450 + 85, 1240, hexc('#4f9b7a'), INK, 9)
    if tl > 0.6: notas(img, cam, tl, 540, 620, 5, 1.0, 460, 480, 0.4)
    fx3.label_pop(img, ID, 540, 210, 'A VIZINHA', pop_k(tl, 0.1) if tl > .1 else -1, '#e3a33a')
def s_predio(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 900)
    img[:] = vgrad(hexc('#1c2348'), hexc('#4a3f7a'))
    rect(img, cam, 90, 200, 990, 2000, hexc('#c96a5a'), INK, 10); rect(img, cam, 60, 160, 1020, 220, hexc('#8a4038'), INK, 8)
    k = 0
    for r in range(3):
        for c_ in range(3):
            o = clamp((tl - 0.08 * ((r * 5 + c_ * 7) % 12)) / 0.1)
            janela(img, cam, 250 + c_ * 290, 400 + r * 335, 95, 110, CROWD[k % 8], o, tl + k, 0.5); k += 1
    rect(img, cam, 430, 1420, 650, 1800, hexc('#5a2f2a'), INK, 8); rect(img, cam, -40, 1800, 1120, 2000, hexc('#3a3a4a'), INK, 8)
    notas(img, cam, tl, 540, 900, 8, 0.8, 520, 700, 0.5)
    fx3.label_pop(img, ID, 540, 160, 'O PRÉDIO', pop_k(tl, 0.1) if tl > .1 else -1, '#c9573a')
def _ruainteira(img, cam, tl, D):
    for i in range(6): chibi(img, cam, 90 + i * 180, 1600, 0.85, tl + i, **dict(CROWD[(i + 3) % 8], expr='laugh', pose='arms_up', talk=True))
    for i in range(4): chibi(img, cam, 130 + i * 275, 1790, 1.2, tl + i * 2, **dict(CROWD[i], expr='happy', pose='cheer', talk=True))
    notas(img, cam, tl, 540, 1000, 8, 1.0, 540, 700, 0.5); fx.confetti(img, ID, tl, 1.0, 50, 3)
s_rint = scene('s_rint', bg('rua_noite', 'noite', 4), _ruainteira, 'A RUA INTEIRA', '#e3252d')

# a cor volta
def _volta(img, cam, tl, D):
    q = clamp((tl - 0.4) / 1.0)
    gchibi(img, cam, 540, 1800, 1.75, tl, g=dict(body=1 - 0.25 * q, head=0.85), **dict(MAE, expr='shock', pose='hands_face'))
    fx2.magic_trail(img, cam, tl, lambda u: (540 + 300 * math.cos(u * 4), 1250 + 260 * math.sin(u * 4)), 14)
s_volta = scene('s_volta', lambda i, c, t: coz(i, c, t, dark=0.3, glow=(540, 1300)), _volta, 'A COR VOLTANDO', '#d0577a', 0.95)
def _vest(img, cam, tl, D):
    q = clamp((tl - 0.45) / 0.6)
    gchibi(img, cam, 540, 2120, 2.9, tl, g=dict(body=1 - q, head=0.9), **dict(MAE, expr='worried', pose='idle', blink_seed=9))
    soft(img, cam, (540, 1500), 520 * q + 10, GOLD, 0.22 * q)
s_vest = scene('s_vest', FESTA, _vest, 'O VESTIDO', '#d0577a', ly=250, lt=0.45)
def _g_rosto(tl, D):
    q = clamp((tl - 0.45) / 0.6); return dict(head=0.9 * (1 - q), mouth=0.9)
def _lab(t, col, at=0.4, y=230): return lambda img, tl, D: fx3.label_pop(img, ID, 540, y, t, pop_k(tl, at) if tl > at else -1, col)
s_rosto = close(MAE, 'worried', FESTA, g=_g_rosto, tears=0.5, over=_lab('O ROSTO', '#c9573a'), n='s_rosto')
def s_sorriso(img, tl, D, gt):
    q = tl > 0.75
    LC.close(img, tl, MAE, 'happy' if q else 'worried', 0.42, 540, 820, bg=FESTA, push=0.07, D=D, extras=('faisca', 'coracoes') if q else (), tears=0.8,
             draw=lambda i, c, x, y, s, t, **o: gchibi(i, c, x, y, s, t, g=None if q else dict(mouth=0.9), **o))
    if tl > 0.7: fx3.label_pop(img, ID, 540, 230, 'O SORRISO', pop_k(tl, 0.7), '#e3a33a')
def _abraco(img, cam, tl, D):
    chibi(img, cam, 620, 1800, 1.65, tl, **dict(MAE, expr='love' if tl > .6 else 'happy', pose='hug'))
    pipo(img, cam, 400, 1790, 1.4, tl, expr='happy', pose='hug'); fx2.live_hearts(img, ID, tl, 10, 900, 7)
s_abraco = scene('s_abraco', lambda i, c, t: coz(i, c, t, dark=0.2, glow=(540, 1300)), _abraco)

# aqui fora
s_cidade = scene('s_cidade', bg('cidade', 'tarde', 5), lambda i, c, tl, D: text(i, 'NINGUÉM FICA CINZA.', 540, 640, 'black', 100, CREAM, 14, INK, scale=back_out(clamp((tl - 0.9) / 0.2)) + .001, maxw=900), 'AQUI FORA', '#2f3157')
def _quieta(img, cam, tl, D):
    chibi(img, cam, 540, 1790, 1.7, tl, **dict(OUTRA, expr='sad', pose='idle'))
s_quieta = scene('s_quieta', bg('janela_chuva', 'noite', 3), _quieta, 'SÓ FICA QUIETO', '#5a6070', 0.95)
def _pergunta(img, cam, tl, D):
    chibi(img, cam, 760, 1800, 1.55, tl, **dict(OUTRA, expr='shock' if tl < .9 else 'happy', pose='idle'))
    chibi(img, cam, 330, 1800, 1.6, tl, **dict(CROWD[2], expr='happy', pose='point', talk=True))
def s_pergunta(img, tl, D, gt):
    scene('s_pergunta', bg('sala', 'tarde', 6), _pergunta)(img, tl, D, gt)
    F4.balao(img, ID, 440, 560, 'QUE DIA É O SEU ANIVERSÁRIO?', tl - 0.3, (-0.3, 1), 62, maxw=700)
def _anota(img, cam, tl, D):
    k = clamp((tl - 0.1) / 0.5); calendario(img, cam, 540, 880, 1.15, 'O DIA DELA', 14, k=k, col='#d0577a')
    a = 6.5 * k - 1.5; px, py = 540 + (1 - 2.5) * 115 + math.cos(a) * 66, 880 + (-115 + 250) * 1.15 + math.sin(a) * 60
    line(img, cam, (px, py), (px + 120, py + 150), hexc('#e3252d'), 30); limb(img, cam, (px + 700, py + 800), (px + 190, py + 230), hexc('#4a78c9'), 130, 9); circle(img, cam, (px + 140, py + 180), 78, hexc(SKIN), INK, 9)
s_anota = scene('s_anota', SUN('#c9573a', '#f2a07a'), _anota, 'ANOTA', '#d0577a', 1.2, ly=290)
def _cantaalto(img, cam, tl, D):
    chibi(img, cam, 540, 1700, 1.35, tl, **dict(OUTRA, expr='cry_laugh', pose='pray'))
    for x, ch in ((180, CROWD[2]), (900, CROWD[0])): chibi(img, cam, x, 1780, 1.4, tl + x, **dict(ch, expr='laugh', pose='idle', talk=True, hat='festa'))
    notas(img, cam, tl * 1.3, 540, 900, 7, 1.0, 520, 560, 0.6); fx.confetti(img, ID, tl, 1.0, 50, 5)
s_cantaalto = scene('s_cantaalto', bg('sala', 'tarde', 6), _cantaalto, 'CANTA ALTO', '#e3252d', 1.1)
def s_janelaultima(img, tl, D, gt):
    """uma janela acesa só, na rua dormindo: outra mãe cantando."""
    cam = push_in(tl, D, 0.16, 540, 900)
    img[:] = hexc('#232a55')
    for r in range(24):
        for c_ in range(8): rect(img, cam, c_ * 160 - 80 * (r % 2), r * 84, c_ * 160 - 80 * (r % 2) + 150, r * 84 + 76, hexc('#2a3263') if (r + c_) % 3 else hexc('#303a70'))
    soft(img, cam, (540, 850), 640, GOLD, 0.4)
    rect(img, cam, 260, 480, 820, 1200, hexc('#e8b45a'), CREAM, 24)
    gchibi(img, cam, 470, 1500, 1.35, tl, g=dict(body=1.0), **dict(OUTRA, expr='sad', pose='idle', talk=True))
    bolo(img, cam, 700, 1195, 0.55, tl)
    rect(img, cam, 200, 1212, 880, 1960, hexc('#2a3263')); rect(img, cam, 220, 1196, 860, 1250, CREAM, INK, 8)
    notas(img, cam, tl, 640, 700, 3, 0.7, 220, 300)

CARD = lambda e, **k: P_(e, **k)
# ------------------------------------------------------------------ storyboard
SB = [
 [(0, 'noite', s_open, True), (1.44, 'noite', M_('sad', g=G_OPEN, talk=True, tears=0.9, fill=0.47, cy=730, look=(0.0, 0.9)), True), (2.72, 'noite', s_wide, False), (3.8, 'noite', s_vela, False), (4.55, 'noite', s_dorme, False)],
 [(0, 'quente', s_cal, False), (1.5, 'quente', s_umso, False), (2.24, 'drama', P_('shock'), True)],
 [(0, 'quente', P_('worried', SUN('#5a6fb0', '#9fb3e8'), talk=True), True), (0.8, 'quente', s_esc1, False), (3.3, 'quente', P_('desconfiado', SUN('#d9822a', '#f7c46a'), talk=True), True), (4.5, 'quente', s_esc4, False), (5.45, 'quente', s_esc2, False)],
 [(0, 'quente', s_rua, False), (1.57, 'quente', s_cor, False), (3.6, 'quente', s_dedos, False)],
 [(0, 'quente', s_manha, False), (1.1, 'frio', s_mao, False), (2.5, 'quente', M_('happy', COZ_D, g=dict(hand=1.0, arm=0.0)), True), (3.35, 'quente', P_('shock', COZ_D), True), (4.6, 'quente', s_unif_b, False), (5.9, 'quente', P_('neutral', COZ_D, talk=True), True)],
 [(0, 'quente', s_almoco, False), (1.6, 'frio', s_sabao, False), (2.7, 'quente', M_('cringe', COZ_D, g=dict(body=0.5), talk=True, balao='É O SABÃO DA LOUÇA.', cy=860), True)],
 [(0, 'noite', s_compra, False), (1.4, 'noite', M_('sad', bg('padaria', 'noite', 3, 0.1, 5), g=dict(body=0.8)), True), (3.0, 'quente', s_umso, False), (4.65, 'noite', s_umavela, False)],
 [(0, 'quente', M_('love', SUN('#d0577a', '#f0a0b8')), True), (0.9, 'quente', s_vacina, False), (1.95, 'quente', s_prova, False), (2.95, 'quente', s_dente, False), (4.4, 'frio', P_('sad', tears=0.6), True), (5.55, 'frio', s_naosei, False)],
 [(0, 'quente', P_('happy', SUN('#c9573a', '#f2a07a'), talk=True), True), (1.9, 'quente', s_fone, False)],
 [(0, 'noite', s_porta, False), (1.25, 'noite', P_('shock'), True), (2.2, 'noite', s_apaga, True), (3.5, 'noite', s_esconde, False)],
 [(0, 'frio', M_('happy', COZ_APAG, g=GQ, talk=True, balao='QUER ÁGUA?', cy=860, extras=('gota',)), True)],
 [(0, 'frio', s_cinza, False), (1.42, 'frio', M_('sad', COZ_APAG, g=GQ, tears=0.4), True), (2.76, 'frio', s_copo, False), (4.4, 'drama', P_('chorando_rio'), True)],
 [(0, 'noite', s_acende, False), (1.55, 'quente', P_('determined', COZ_NB), True), (2.4, 'quente', P_('laugh', COZ_NB, talk=True, over=_over_notes), True), (3.7, 'quente', s_canta, False), (4.95, 'quente', P_('gargalhada', SUN('#e3a33a', '#f7d26a'), talk=True, over=_over_desaf), True)],
 [(0, 'noite', s_vizinha, False), (1.55, 'noite', close(VIZ, 'laugh', SUN('#e3a33a', '#f7d26a'), talk=True, over=_over_notes), True), (2.75, 'noite', s_predio, False), (4.45, 'noite', s_rint, False)],
 [(0, 'sonho', s_volta, False), (2.2, 'sonho', s_vest, False), (4.35, 'sonho', s_rosto, True), (6.35, 'sonho', s_sorriso, True)],
 [(0, 'quente', M_('cry_laugh', FESTA, talk=True, tears=1.0), True)],
 [(0, 'quente', P_('happy', FESTA, talk=True, tears=0.8), True), (1.05, 'sonho', s_abraco, False)],
 [(0, 'quente', s_cidade, False), (2.0, 'quente', P_('happy', bg('cidade', 'tarde', 5, 0, 4), talk=True), True), (3.85, 'frio', s_quieta, False), (5.0, 'frio', close(OUTRA, 'sad', bg('janela_chuva', 'noite', 3, 0, 5), tears=0.5), True),
  (5.95, 'quente', s_pergunta, False), (8.15, 'quente', s_anota, False), (9.7, 'quente', s_cantaalto, False)],
 [(0, 'noite', s_janelaultima, False), (1.75, 'noite', s_end, True), (99, 'noite', loop_end, True)],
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
        for off, style, fn, cl in SB[i]:
            u = a + off if fn is not loop_end else b - 2 / 30
            if shots: shots[-1]['b'] = u
            shots.append(dict(a=u, b=b, style=style, fn=fn, line=i, close=cl))
    return lines, shots, total
