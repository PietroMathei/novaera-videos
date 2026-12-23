"""Nesta Cidade 2312-18 — 'O nariz que pisca'. Storyboard + desenho de cada plano.
Cada plano: (início em segundos dentro da fala, estilo, função(img, tl, D, gt), é_close)."""
import sys, os, math, json, random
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
PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
VO = dict(skin='parda', hair='bun', hair_col='grisalho', glasses=True, dress=True, shirt='#8a6fc0', age=1.0, blink_seed=3)
NETO = dict(skin='parda', hair='buzz', hair_col='preto', kid=True, shirt='#4f9b7a', pants='#3a3f52', blink_seed=11)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i)
         for i, (s, h, c, sh) in enumerate([('media', 'side', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
YEL = hexc('#ffd84a'); GOLD = hexc('#ffc65a'); SKIN = '#e5a77f'; RED = hexc('#ff3b3b'); PAPER = hexc('#fbf3e2')
PAI_SLEEVE = '#3f6fb0'; PIPO_SLEEVE = '#f08a3c'; PAI_SKIN = '#c98d62'

def _label(img, cam, x, y, txt, k, col='#2f2a33', s=1.0):
    if k < 0: return
    q = back_out(clamp(k / 0.3), 2.0); c = Cam(cam.z * s * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt.upper(), 'black', 64, CREAM, 0, INK, 1400); w = rgba.shape[1] / 2 + 40
    rrect(img, c, x - w, y - 56, x + w, y + 56, 12, hexc(col), hexc('#c9a24a'), 8)
    blit_rgba(img, rgba, *c.p(x, y), c.z)
fx3.label_pop = _label

def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)
def tint(img, k, col=(16, 18, 52)):
    if k > 0: img[:] = cv2.addWeighted(img, 1 - k, np.full_like(img, col), k, 0)
def bg(name, tod='dia', seed=1, dark=0.0, blur=0, **kw):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed, **kw); tint(img, dark)
        if blur: fx.blur(img, blur)
    return f
def pop_k(tl, t0=0.0, d=0.25): return clamp((tl - t0) / d)
def named(fn, n): fn.__qualname__ = n; return fn
def SUN(c1, c2): return lambda i, c, t: fx.sunburst(i, t, c1, c2)

# ------------------------------------------------------------------ o nariz que pisca (a regra)
def blink(t, ph=0.0, hz=2.2):
    """pisca-pisca: liga/desliga com borda suave (0.25..1)."""
    v = math.sin((t + ph) * hz * 2 * math.pi)
    return 0.25 + 0.75 * clamp(0.5 + v * 2.5)
def nose(img, cam, a, t, k=1.0, kid=False, ph=0.0, big=1.0):
    if not a or k <= 0: return
    hx, hy = a['head']; R = a['r']
    x = hx + R * 0.05; y = hy + R * (0.36 if kid else 0.32)
    b = blink(t, ph) * k
    soft(img, cam, (x, y), R * 0.9 * big, RED, 0.55 * b)
    soft(img, cam, (x, y), R * 0.35 * big, hexc('#ffd0d0'), 0.5 * b)
    circle(img, cam, (x, y), R * 0.11, lerpc(hexc('#b0302a'), RED, b), INK, max(2, R * 0.025))
    if b > 0.6: circle(img, cam, (x - R * 0.03, y - R * 0.03), R * 0.035, CREAM)

def scene(n, setfn, draw, label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, dx=0, ly=300, lt=0.1, post=None):
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, 1200)
        setfn(img, cam, tl); draw(img, cam, tl, D)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, ly, label, pop_k(tl, lt) if tl >= lt else -1, lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def close(char, expr, bgf, extras=(), talk=False, tears=0.0, balao=None, cy=820, by=270, fill=0.42, cx=540, over=None, pose='idle',
          look=(0, 0), n=None, kw0=None, bsize=60, nk=0.0, big=1.0):
    def f(img, tl, D, gt):
        kw = dict(kw0 or {})
        if tears: kw['tears'] = tears * (0.4 + 0.6 * clamp(tl / max(D, .1)))
        ex = expr(tl, D) if callable(expr) else expr
        a = LC.close(img, tl, char, ex, fill, cx, cy, bg=bgf, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if nk:
            cam = Cam(1 + 0.06 * ease_io(clamp(tl / max(D, 1e-3))), 0, 0, cx, cy)
            nose(img, cam, a, gt, nk(tl) if callable(nk) else nk, char == 'pipo', big=big)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), bsize, col=CREAM, maxw=820)
    return named(f, n or 's_close')
def _lab(t, col, at=0.3, y=230, s=1.0): return lambda img, tl, D: fx3.label_pop(img, ID, 540, y, t, pop_k(tl, at) if tl > at else -1, col, s)

P_ = lambda expr, bgf=None, **k: close('pipo', expr, bgf, cy=860, **k)
PA_ = lambda expr, bgf=None, **k: close(PAI, expr, bgf, cy=880, **k)

def MESA_B(i, c, t): SETS['mesa_jantar'](i, c, t, 'noite', 5); fx.blur(i, 7)
def SALA_B(i, c, t): SETS['sala'](i, c, t, 'noite', 6); fx.blur(i, 7)
def PORTA_B(i, c, t): SETS['corredor'](i, c, t, 'noite', 2); tint(i, 0.35); fx.blur(i, 7)
def NATAL_B(i, c, t):
    SETS['sala'](i, c, t, 'noite', 6); arvore(i, c, 820, 1500, 1.4, t); fx.blur(i, 7)
def CIDADE_B(i, c, t): SETS['cidade'](i, c, t, 'noite', 5); fx.blur(i, 6)
def LOJA_B(i, c, t): SETS['loja_dentro'](i, c, t, 'dia', 2); fx.blur(i, 7)

# ------------------------------------------------------------------ objetos
def prato(img, cam, x, y, s, comida=1.0, metade=False):
    poly(img, cam, ellipse_pts(x, y, 170 * s, 62 * s), CREAM, INK, max(3, 6 * s))
    poly(img, cam, ellipse_pts(x, y, 120 * s, 42 * s), hexc('#efe6d6'))
    if comida > 0:
        poly(img, cam, ellipse_pts(x - 35 * s, y - 6 * s, 60 * s * comida, 26 * s * comida), hexc('#f5f0e0'), INK, 3)   # arroz
        poly(img, cam, ellipse_pts(x + 40 * s, y - 2 * s, 50 * s * comida, 24 * s * comida), hexc('#5a3a22'), INK, 3)   # feijão
        circle(img, cam, (x + 5 * s, y + 18 * s), 22 * s * comida, hexc('#c9573a'), INK, 3)                               # bife
    if metade: line(img, cam, (x, y - 50 * s), (x, y + 50 * s), INK, 6 * s)

def sapato(img, cam, x, y, s, novo=False, rot=0.0):
    col = hexc('#3a2a22') if novo else hexc('#6b4a32')
    poly(img, cam, [(x - 150 * s, y + 40 * s), (x - 140 * s, y - 40 * s), (x - 40 * s, y - 60 * s), (x + 60 * s, y - 20 * s),
                    (x + 150 * s, y + 5 * s), (x + 155 * s, y + 40 * s)], col, INK, max(3, 6 * s))
    rect(img, cam, x - 155 * s, y + 40 * s, x + 160 * s, y + 62 * s, hexc('#1e1612') if novo else hexc('#3a2a22'), INK, 4)
    if novo:
        poly(img, cam, [(x - 120 * s, y - 30 * s), (x - 50 * s, y - 45 * s), (x - 30 * s, y - 25 * s)], hexc('#9a8070'))
    else:
        for k in range(3): line(img, cam, (x - 90 * s + k * 50 * s, y - 20 * s), (x - 70 * s + k * 50 * s, y + 10 * s), hexc('#9a7a5a'), 4 * s)

def sola(img, cam, x, y, s, furo=True):
    poly(img, cam, ellipse_pts(x, y, 150 * s, 330 * s), hexc('#3a2a22'), INK, 8)
    poly(img, cam, ellipse_pts(x, y + 10 * s, 120 * s, 290 * s), hexc('#5a4232'))
    for k in range(-5, 6): line(img, cam, (x - 90 * s, y + k * 50 * s), (x + 90 * s, y + k * 50 * s), hexc('#4a3426'), 5 * s)
    if furo:
        poly(img, cam, ellipse_pts(x + 20 * s, y - 60 * s, 55 * s, 70 * s), hexc('#e8b890'), INK, 6)   # a meia aparecendo
        polyline(img, cam, ellipse_pts(x + 20 * s, y - 60 * s, 62 * s, 78 * s), hexc('#2a1a12'), 6 * s, True)

def tenis(img, cam, x, y, s, t=0.0, shine=0.0):
    if shine: soft(img, cam, (x, y), 330 * s, GOLD, 0.6 * shine)
    poly(img, cam, [(x - 170 * s, y + 40 * s), (x - 160 * s, y - 70 * s), (x - 70 * s, y - 90 * s), (x + 10 * s, y - 40 * s),
                    (x + 160 * s, y - 5 * s), (x + 175 * s, y + 40 * s)], hexc('#f6f6f0'), INK, max(3, 6 * s))
    poly(img, cam, [(x - 100 * s, y - 20 * s), (x + 40 * s, y - 20 * s), (x + 120 * s, y + 20 * s), (x - 60 * s, y + 20 * s)], hexc('#f08a3c'), INK, 4)
    star(img, cam, x - 120 * s, y - 40 * s, 24 * s, YEL) if 'star' in globals() else circle(img, cam, (x - 120 * s, y - 40 * s), 18 * s, YEL, INK, 3)
    rect(img, cam, x - 175 * s, y + 40 * s, x + 180 * s, y + 66 * s, hexc('#ffd84a'), INK, 4)
    for k in range(3): line(img, cam, (x - 75 * s + k * 22 * s, y - 75 * s + k * 12 * s), (x - 40 * s + k * 22 * s, y - 85 * s + k * 12 * s), INK, 4 * s)

def caixa(img, cam, x, y, s, aberta=0.0, col='#c9302c'):
    rect(img, cam, x - 150 * s, y - 100 * s, x + 150 * s, y + 100 * s, hexc(col), INK, 7)
    rect(img, cam, x - 22 * s, y - 100 * s, x + 22 * s, y + 100 * s, YEL)
    ly = y - 100 * s - 180 * s * ease_out(aberta)
    rect(img, cam, x - 165 * s, ly - 40 * s, x + 165 * s, ly + 5 * s, hexc(col), INK, 7)
    rect(img, cam, x - 22 * s, ly - 40 * s, x + 22 * s, ly + 5 * s, YEL)
    if aberta < 0.2:
        poly(img, cam, ellipse_pts(x - 45 * s, ly - 60 * s, 50 * s, 26 * s), YEL, INK, 4); poly(img, cam, ellipse_pts(x + 45 * s, ly - 60 * s, 50 * s, 26 * s), YEL, INK, 4)

LUZES = ['#ff3b3b', '#ffd84a', '#4fd06a', '#4aa8ff', '#ff7ad0']
def arvore(img, cam, x, y, s, t, dim=1.0):
    rect(img, cam, x - 30 * s, y - 40 * s, x + 30 * s, y + 40 * s, hexc('#6b4a2e'), INK, 5)
    for k in range(3):
        w = (230 - k * 55) * s; yb = y - 30 * s - k * 150 * s
        poly(img, cam, [(x - w, yb), (x, yb - 260 * s), (x + w, yb)], hexc('#2f7a4a'), INK, 6)
    poly(img, cam, [(x, y - 640 * s), (x + 18 * s, y - 600 * s), (x - 18 * s, y - 600 * s)], YEL, INK, 3)
    circle(img, cam, (x, y - 610 * s), 26 * s, YEL, INK, 4)
    rr = random.Random(3)
    for k in range(16):
        u = rr.random(); v = rr.uniform(-1, 1)
        py = y - 60 * s - u * 480 * s; px = x + v * (200 * s) * (1 - u * 0.8)
        b = blink(t, k * 0.37, 1.6) * dim
        c = hexc(LUZES[k % 5])
        soft(img, cam, (px, py), 40 * s, c, 0.5 * b); circle(img, cam, (px, py), 11 * s, lerpc(hexc('#555555'), c, b), INK, 2)

def varal_luz(img, cam, y, t, x0=-40, x1=1120, n=11, s=1.0, ph=0.0):
    pts = [(lerp(x0, x1, u / 20), y + 50 * s * math.sin(math.pi * u / 20)) for u in range(21)]
    polyline(img, cam, pts, hexc('#2a3a2a'), 6 * s)
    for k in range(n):
        u = (k + 0.5) / n; px = lerp(x0, x1, u); py = y + 50 * s * math.sin(math.pi * u) + 30 * s
        b = blink(t, k * 0.23 + ph, 2.0); c = hexc(LUZES[k % 5])
        soft(img, cam, (px, py), 70 * s, c, 0.55 * b)
        poly(img, cam, ellipse_pts(px, py, 18 * s, 28 * s), lerpc(hexc('#444444'), c, b), INK, 3)

# ------------------------------------------------------------------ abertura (e o loop)
def s_open(img, tl, D, gt):
    """1º quadro: rosto do pai grande, sorrindo, com o nariz vermelho piscando e o prato na frente."""
    a = LC.close(img, tl, PAI, 'happy', 0.42, 540, 840, bg=MESA_B, push=0.04, D=D + 1)
    cam = Cam(1 + 0.04 * ease_io(clamp(tl / (D + 1))), 0, 0, 540, 840)
    nose(img, cam, a, tl, 1.0)
    varal_luz(img, ID, 40, tl, n=9, s=0.8)
def s_end(img, tl, D, gt): s_open(img, tl, D, gt)
def loop_end(img, tl, D, gt): s_open(img, 0.0, 1.8, 0.0)
def s_cta(img, tl, D, gt): pass

def _mesa(dar=False, pexpr='happy', paexpr='happy', nk=1.0, metade=False):
    def d(img, cam, tl, D):
        a = chibi(img, cam, 290, 1500, 1.15, tl, **dict(PAI, expr=paexpr, pose='sit'))
        nose(img, cam, a, tl, nk)
        pipo(img, cam, 790, 1520, 1.0, tl, expr=pexpr, pose='sit')
        rect(img, cam, -40, 1330, 1120, 1420, hexc('#c48a52'), INK, 7); rect(img, cam, -40, 1420, 1120, 1960, hexc('#8a5a32'), INK, 7)
        q = ease_out(clamp((tl - 0.3) / 0.8)) if dar else 0
        if metade:
            prato(img, cam, 540, 1370, 1.0, 1.0, metade=tl > 0.4)
        else:
            prato(img, cam, lerp(330, 720, q), 1370, 0.8, 1.0)
    return d
s_mesa = scene('s_mesa', bg('mesa_jantar', 'noite', 5), _mesa(), None, push=0.05, post=lambda i, tl, D: F4.balao(i, ID, 330, 760, 'NÃO TÔ COM FOME', tl - 0.1, (0.0, 1), 52, col=CREAM, maxw=560))
s_mesa_fim = scene('s_mesa_fim', bg('mesa_jantar', 'noite', 5), _mesa(paexpr='happy', pexpr='smug'), 'HOJE', '#c9573a', ly=300)

def _nariz_macro(skin='#c98d62', txt=None, kid=False):
    def d(img, cam, tl, D):
        circle(img, cam, (540, 980), 620, hexc(skin))
        for sx in (-1, 1): circle(img, cam, (540 + sx * 280, 520), 70, INK)
        a = dict(head=(540, 980 - 0.32 * 1100 if not kid else 980 - 0.36 * 1100), r=1100)
        nose(img, cam, a, tl + 0.2, 1.0, kid)
        if txt and tl > 0.2: fx.ono(img, ID, 540, 1300, txt, tl - 0.2, 1.0, col=YEL)
    return d
s_macro = scene('s_macro', SUN('#2a1d2e', '#4a2d3e'), _nariz_macro(), 'PISCOU', '#c9302c', ly=300, lt=0.6, push=0.07)
s_macro2 = scene('s_macro2', SUN('#2a1d2e', '#4a2d3e'), _nariz_macro(txt='PISCOU!'), None, push=0.07)
s_macro3 = scene('s_macro3', SUN('#2a1d2e', '#4a2d3e'), _nariz_macro(), 'DE NOVO', '#c9302c', ly=300, lt=0.3, push=0.07)
s_macro_pipo = scene('s_macro_pipo', SUN('#3a2d4e', '#5a3d6e'), _nariz_macro('#f6cfae', kid=True), 'ACENDEU', '#c9302c', ly=300, lt=0.15, push=0.08)

def _pisca(img, cam, tl, D):
    for j, y in enumerate((520, 900, 1280)): varal_luz(img, cam, y, tl, ph=j * 0.4)
s_pisca = scene('s_pisca', SUN('#1e2a4a', '#2e3a6a'), _pisca, 'IGUAL LUZ DE NATAL', '#2f6f4a', 0.9, ly=300)
s_pisca2 = scene('s_pisca2', SUN('#1e2a4a', '#2e3a6a'), _pisca, 'PISCA-PISCA', '#c9302c', 1.0, ly=300)

def _empurra(img, cam, tl, D):
    rect(img, cam, -40, 900, 1120, 1960, hexc('#c48a52'), INK, 7)
    q = ease_io(clamp((tl - 0.15) / 1.0)); px = lerp(330, 720, q)
    prato(img, cam, px, 1150, 1.9, 1.0)
    limb(img, cam, (-200, 1700), (px - 280, 1210), hexc(PAI_SLEEVE), 170, 9)
    circle(img, cam, (px - 290, 1200), 100, hexc(PAI_SKIN), INK, 9)
s_empurra = scene('s_empurra', bg('mesa_jantar', 'noite', 5, 0.2), _empurra, 'PRA MIM', '#c9573a', ly=300, lt=0.9)

# a escolha
def _lado(img, x0, c1, c2, t):
    sub = np.zeros_like(img); fx.sunburst(sub, t, c1, c2)
    img[:, x0:x0 + 540] = sub[:, 270:810]
def s_escolha(hi):
    def f(img, tl, D, gt):
        on = hi(tl)
        _lado(img, 0, '#4f9b7a', '#9fd8b8', tl); _lado(img, 540, '#c9573a', '#f2a07a', tl)
        rect(img, ID, 534, 0, 546, H, INK)
        caixa(img, ID, 270, 1220, 0.9, 0.0)
        caixa(img, ID, 810, 1220, 0.9, 0.0, '#3f6fb0')
        fx2.price_tag(img, ID, 400, 1080, 'R$ ???', 0.9)
        for i, (x, wd, col) in enumerate(((270, 'ACEITO', '#2f6f4a'), (810, 'DEVOLVO', '#8a3a22'))):
            big = 1.0 + (0.08 * back_out(clamp((tl - on[1]) / 0.2)) if on and on[0] == i else 0)
            y = 560; w = 230 * big
            rrect(img, ID, x - w, y - 105 * big, x + w, y + 105 * big, 30, CREAM if not (on and on[0] == i) else YEL, INK, 10)
            text(img, wd, x, y, 'black', int(68 * big), hexc(col), 0, maxw=2000)
        text(img, 'OU', 540, 780, 'black', 100, CREAM, 14, INK)
    return named(f, 's_escolha')
s_esc1 = s_escolha(lambda tl: (0, 0.0) if tl < 1.2 else (1, 1.2))
s_esc2 = s_escolha(lambda tl: (0, 0.0) if tl < 0.65 else (1, 0.65))

def _presente(img, cam, tl, D):
    caixa(img, cam, 540, 1000, 2.0, 0.0)
    fx2.price_tag(img, cam, 760, 760, 'R$ ???', 1.4)
    if tl > 0.6: fx.emoji(img, ID, 300, 640, '?', 1.3, tl)
s_presente = scene('s_presente', SUN('#c9302c', '#f26a5a'), _presente, 'UM PRESENTE', '#2f3157', ly=300)

# a regra
def _rua(img, cam, tl, D):
    for i, (x, ch) in enumerate(((210, CROWD[1]), (540, CROWD[3]), (870, CROWD[5]))):
        a = chibi(img, cam, x, 1760, 1.0, tl + i, **dict(ch, expr='happy', pose='walk'))
        nose(img, cam, a, tl, 1.0 if i != 1 else 0.0, ph=i * 0.3)
    varal_luz(img, cam, 600, tl, n=9, s=0.8)
s_rua = scene('s_rua', bg('rua_noite', 'noite', 3), _rua, 'NESTA CIDADE', '#2f3157', ly=300)
def _avo(img, cam, tl, D):
    a = chibi(img, cam, 330, 1780, 1.3, tl, **dict(VO, expr='happy', pose='hold'))
    chibi(img, cam, 760, 1780, 0.95, tl, **dict(NETO, expr='happy', pose='idle'))
    nose(img, cam, a, tl, clamp((tl - 0.4) / 0.2))
    if tl > 0.3: F4.balao(img, ID, 330, 820, 'EU NÃO TÔ COM FRIO', tl - 0.3, (0.0, 1), 50, col=CREAM, maxw=560)
    rrect(img, cam, 560, 1300, 700, 1480, 20, hexc('#c9573a'), INK, 6)   # o casaco que ela dá
s_avo = scene('s_avo', bg('rua_noite', 'noite', 3), _avo, 'MENTE PRA CUIDAR', '#c9302c', 0.95, ly=300)

def _aceso(img, cam, tl, D):
    a = chibi(img, cam, 540, 1800, 1.6, tl, **dict(PAI, expr='happy', pose='wave'))
    nose(img, cam, a, tl, 1.0, big=1.6)
s_aceso = scene('s_aceso', bg('sala', 'noite', 6, 0.35), _aceso, 'VIVIA ACESO', '#c9302c', ly=300, push=0.06)

def _marmita(img, cam, tl, D):
    rect(img, cam, -40, 1300, 1120, 1960, hexc('#7a8a96'), INK, 6)
    q = ease_out(clamp((tl - 0.2) / 0.5))
    rrect(img, cam, 280, 1000, 800, 1300, 30, hexc('#c8ccd2'), INK, 8)
    rrect(img, cam, 260, lerp(980, 820, q), 820, lerp(1040, 880, q), 20, hexc('#a8aeb6'), INK, 8)
    if q > 0.2:
        poly(img, cam, ellipse_pts(430, 1080, 120, 50), hexc('#f5f0e0'), INK, 4); poly(img, cam, ellipse_pts(650, 1090, 110, 50), hexc('#5a3a22'), INK, 4)
s_marmita = scene('s_marmita', SUN('#5a6070', '#8a93a6'), _marmita, 'A MARMITA VOLTOU CHEIA', '#2f3157', 0.8, ly=300, lt=0.5)

def _sola(img, cam, tl, D):
    sola(img, cam, 540, 1000, 1.3 + 0.03 * tl)
    if tl > 0.6: fx.emoji(img, ID, 800, 640, '!', 1.2, tl)
s_sola = scene('s_sola', SUN('#8a93a6', '#c2c9d6'), _sola, 'FURO NA SOLA', '#c9302c', ly=300, lt=0.6)

def _chega(img, cam, tl, D):
    q = ease_out(clamp(tl / 0.8))
    a = chibi(img, cam, lerp(1000, 540, q), 1790, 1.45, tl, **dict(PAI, expr='sad' if tl < 1.0 else 'happy', pose='walk' if q < 1 else 'idle', sweat=1.0))
    nose(img, cam, a, tl, 1.0 if tl > 1.0 else 0.0)
    rrect(img, cam, 120, 560, 420, 720, 20, hexc('#1e1e28'), INK, 6); text(img, '23:40', *cam.p(270, 640), 'black', 90, hexc('#ff4a4a'), 0, scale=cam.z)
s_chega = scene('s_chega', bg('corredor', 'noite', 2, 0.35), _chega, None, push=0.05)

def _corredor(bright):
    def d(img, cam, tl, D):
        a = chibi(img, cam, 540, 1700, 1.0, tl, **dict(PAI, expr='happy', pose='walk'))
        k = (0.35 + 0.5 * clamp(tl / 1.0)) if bright else 0.3
        b = blink(tl, 0)
        img[:] = cv2.addWeighted(img, 1.0, np.full_like(img, (int(255 * k * b), 20, 20)), 0.35, 0)
        nose(img, cam, a, tl, 1.0, big=2.5 if bright else 1.4)
    return d
s_corr1 = scene('s_corr1', bg('corredor', 'noite', 2, 0.6), _corredor(False), 'PISCOU TANTO', '#c9302c', ly=300, push=0.06)
s_corr2 = scene('s_corr2', bg('corredor', 'noite', 2, 0.45), _corredor(True), 'ILUMINOU O CORREDOR', '#c9302c', 0.85, ly=300, push=0.07)

def _fone(img, cam, tl, D):
    x, y = 540, 900; q = clamp((tl - 0.35) / 0.5)
    rrect(img, cam, x - 250, y - 480, x + 250, y + 480, 54, INK); rrect(img, cam, x - 225, y - 450, x + 225, y + 450, 40, hexc('#e9dfd0'))
    rect(img, cam, x - 225, y - 400, x + 225, y - 290, hexc('#2f6f73')); circle(img, cam, (x - 160, y - 345), 40, hexc(PAI_SKIN), CREAM, 5)
    text(img, 'QUEM DIZ QUE JÁ COMEU', *cam.p(x + 52, y - 345), 'black', 28, CREAM, 0, scale=cam.z)
    yy = lerp(y + 520, y - 40, back_out(q))
    if q > 0:
        rrect(img, cam, x - 130, yy - 200, x + 205, yy + 200, 24, hexc('#c8f0c0'), INK, 5)
        prato(img, cam, x + 38, yy - 40, 0.75, 1.0, metade=True)
        text(img, 'DIVIDE COMIGO?', *cam.p(x + 40, yy + 150), 'black', 30, hexc('#2f6f4a'), 0, scale=cam.z)
    if tl > 0.8:
        for k in range(4): heart(img, cam, x + 300 * math.sin(k * 1.9 + 1), y - 200 - ((tl * 260 + k * 140) % 560), 30, hexc('#e8415a'), 5)
s_fone = scene('s_fone', SUN('#2f6f73', '#5fb3a4'), _fone, 'MANDA PRA QUEM JÁ COMEU', '#2f3157', 0.8, ly=290)

# natal e o tênis
def _arv(dar=True, abre=False, sapato_novo=False):
    def d(img, cam, tl, D):
        arvore(img, cam, 830, 1560, 1.25, tl)
        a = chibi(img, cam, 300, 1790, 1.25, tl, **dict(PAI, expr='happy', pose='hold' if dar else 'idle'))
        nose(img, cam, a, tl, 1.0 if not sapato_novo else 0.0)
        pipo(img, cam, 640, 1760, 1.05, tl, expr='starstruck' if not sapato_novo else 'happy', pose='idle')
        if dar: caixa(img, cam, 460, 1370, 0.5, clamp((tl - 0.8) / 0.4) if abre else 0)
    return d
s_arvore = scene('s_arvore', bg('sala', 'noite', 6), _arv(), 'NATAL', '#2f6f4a', 1.1, ly=300)
def _tenis(img, cam, tl, D):
    caixa(img, cam, 540, 1330, 1.6, clamp(tl / 0.4))
    q = ease_out(clamp((tl - 0.3) / 0.6))
    tenis(img, cam, 540, lerp(1300, 900, q), 1.8, tl, shine=q)
    fx2.god_rays(img, cam, tl, 540, -100)
s_tenis = scene('s_tenis', SUN('#e3a33a', '#f7d26a'), _tenis, 'O TÊNIS QUE EU QUERIA', '#c9573a', 0.85, ly=300, lt=0.6)
def _vitrine(img, cam, tl, D):
    rect(img, cam, 80, 380, 1000, 1350, hexc('#cfe9f5'), INK, 12)
    tenis(img, cam, 540, 900, 1.3, tl, shine=0.4)
    fx2.price_tag(img, cam, 800, 700, 'R$ 399', 1.2)
    pipo(img, cam, 540, 1830, 1.25, tl, expr='love', pose='idle', look=(0, -1))
    poly(img, cam, [(120, 420), (260, 420), (120, 600)], hexc('#ffffff'))
s_vitrine = scene('s_vitrine', bg('shopping', 'dia', 2), _vitrine, 'DA VITRINE', '#2f3157', ly=230, lt=0.4)

def _brilho(img, cam, tl, D):
    arvore(img, cam, 820, 1600, 1.2, tl, dim=1.0)
    a = chibi(img, cam, 330, 1790, 1.4, tl, **dict(PAI, expr='happy', pose='idle'))
    nose(img, cam, a, tl, 1.0, big=1.0 + 2.5 * clamp(tl / 1.4))
s_brilho = scene('s_brilho', bg('sala', 'noite', 6, 0.5), _brilho, 'MAIS QUE A ÁRVORE', '#c9302c', 0.9, ly=300, push=0.07)

def _calca(img, cam, tl, D):
    rect(img, cam, -40, 1250, 1120, 1960, hexc('#8a6a52'), INK, 6)
    q = ease_out(clamp(tl / 0.6))
    for sx in (-1, 1):
        limb(img, cam, (540 + sx * 150, 300), (540 + sx * 150, lerp(800, 1000, q)), hexc('#3a3f52'), 150, 9)
        tenis(img, cam, 540 + sx * 170 + 60, lerp(1030, 1230, q), 0.9, tl)
s_calca = scene('s_calca', bg('sala', 'noite', 6), _calca, None, push=0.05, ono=('TUM!', 820, 900, 0.5))
def _anda(img, cam, tl, D):
    a = chibi(img, cam, 260, 1790, 1.3, tl, **dict(PAI, expr='happy', pose='sit'))
    nose(img, cam, a, tl, 0.6)
    q = ease_out(clamp(tl / 1.0))
    pipo(img, cam, lerp(1000, 700, q), 1760, 1.1, tl, expr='determined', pose='walk' if q < 1 else 'idle')
s_anda = scene('s_anda', bg('sala', 'noite', 6), _anda, None, push=0.05)
def _troca(img, cam, tl, D):
    tenis(img, cam, 270, 900, 0.95, tl)
    q = clamp((tl - 0.2) / 0.3)
    if q > 0: text(img, '→', *cam.p(540, 890), 'black', int(160 * back_out(q)) + 1, YEL, 10, INK, scale=cam.z)
    if tl > 0.45: sapato(img, cam, 810, 900, 0.95 * back_out(clamp((tl - 0.45) / 0.3)), novo=True)
s_troca = scene('s_troca', SUN('#4f9b7a', '#9fd8b8'), _troca, 'TROCAR?', '#2f6f4a', 1.1, ly=300)

def _rindo(img, cam, tl, D):
    a = chibi(img, cam, 360, 1790, 1.35, tl, **dict(PAI, expr='cry_laugh', pose='hug'))
    nose(img, cam, a, tl, 1.0)
    b = pipo(img, cam, 690, 1740, 1.15, tl, expr='laugh', pose='hug')
    nose(img, cam, b, tl, 1.0, True, ph=0.22)
    fx2.live_hearts(img, ID, tl, 10, 900, 5)
s_rindo = scene('s_rindo', SUN('#d0577a', '#f0a0b8'), _rindo, 'OS DOIS', '#c9302c', 1.1, ly=300, lt=2.3)
def _loja(img, cam, tl, D):
    rect(img, cam, -40, 1360, 1120, 1960, hexc('#8a5a32'), INK, 7); rect(img, cam, -40, 1300, 1120, 1380, hexc('#c48a52'), INK, 7)
    chibi(img, cam, 280, 1300, 1.0, tl, **dict(CROWD[4], expr='happy', pose='hold'))
    q = ease_io(clamp((tl - 0.2) / 0.8))
    caixa(img, cam, lerp(720, 460, q), 1220, 0.45)
    caixa(img, cam, lerp(460, 720, q), 1220, 0.45, 0, '#3a2a22')
s_loja = scene('s_loja', bg('loja_dentro', 'dia', 2), _loja, 'E TROCOU', '#2f6f4a', ly=300)
s_natal2 = scene('s_natal2', bg('sala', 'noite', 6), _arv(True, True, True), 'NOITE DE NATAL', '#2f6f4a', 0.95, ly=300)
def _sapato_novo(img, cam, tl, D):
    fx2.god_rays(img, cam, tl, 540, -100)
    soft(img, cam, (540, 1000), 450, GOLD, 0.5)
    sapato(img, cam, 540, 1000, 2.4 * (0.8 + 0.2 * back_out(clamp(tl / 0.4))), novo=True)
s_sapato_novo = scene('s_sapato_novo', SUN('#e3a33a', '#f7d26a'), _sapato_novo, 'SEM FURO', '#c9573a', 1.1, ly=300, lt=0.9, push=0.07)

# aqui fora
def _aqui(img, cam, tl, D):
    text(img, 'AQUI FORA', *cam.p(540, 700), 'black', 130, CREAM, 14, INK, scale=cam.z * (back_out(clamp((tl - 0.1) / 0.25)) + .001))
s_aqui = scene('s_aqui', bg('cidade', 'noite', 5), _aqui, None)
def _vazio(img, cam, tl, D):
    rect(img, cam, -40, 900, 1120, 1960, hexc('#c48a52'), INK, 7)
    prato(img, cam, 540, 1150, 2.2, 0.0)
    polyline(img, cam, ellipse_pts(540, 1150, 420, 160), hexc('#e3252d'), 10, True) if tl > 0.5 else None
s_vazio = scene('s_vazio', bg('mesa_jantar', 'noite', 5, 0.2), _vazio, 'O PRATO VAZIO', '#2f3157', ly=300)
def _gasto(img, cam, tl, D):
    sapato(img, cam, 540, 1000, 2.3)
    polyline(img, cam, ellipse_pts(540, 1010, 420, 160), hexc('#e3252d'), 10, True) if tl > 0.5 else None
s_gasto = scene('s_gasto', SUN('#8a93a6', '#c2c9d6'), _gasto, 'O SAPATO GASTO', '#2f3157', ly=300)
def _cuida(img, cam, tl, D):
    a = chibi(img, cam, 380, 1790, 1.45, tl, **dict(PAI, expr='love', pose='hug'))
    pipo(img, cam, 680, 1740, 1.2, tl, expr='happy', pose='hug')
    fx2.live_hearts(img, ID, tl, 14, 900, 5)
s_cuida = scene('s_cuida', SUN('#d0577a', '#f0a0b8'), _cuida, 'CUIDA DE VOLTA', '#d0577a', 0.95, ly=300)
def _divide(img, cam, tl, D):
    rect(img, cam, -40, 900, 1120, 1960, hexc('#c48a52'), INK, 7)
    q = ease_out(clamp((tl - 0.2) / 0.5))
    prato(img, cam, 540, 1150, 2.2, 1.0, metade=q > 0)
    if q > 0: line(img, cam, (540, lerp(850, 1050, q)), (540, 1260), hexc('#9aa3b0'), 22)
s_divide = scene('s_divide', bg('mesa_jantar', 'noite', 5, 0.2), _divide, 'NO MEIO', '#c9573a', 1.1, ly=300, lt=0.4)

# ------------------------------------------------------------------ storyboard
blk = lambda tl: 1.0
SB = [
 [(0, 'quente', s_open, True), (1.75, 'quente', s_mesa, False), (2.95, 'noite', s_macro, False), (5.15, 'noite', s_pisca, False)],
 [(0, 'quente', s_empurra, False), (1.85, 'quente', PA_('happy', MESA_B, nk=1.0), True)],
 [(0, 'quente', P_('worried', MESA_B, talk=True), True), (1.15, 'quente', s_presente, False), (2.9, 'quente', s_esc1, False),
  (5.5, 'quente', P_('determined', SUN('#4f9b7a', '#9fd8b8'), talk=True), True), (6.35, 'quente', s_esc2, False)],
 [(0, 'noite', s_rua, False), (1.5, 'noite', s_avo, False), (3.0, 'noite', close(VO, 'happy', CIDADE_B, nk=1.0, cy=900), True), (4.45, 'noite', s_pisca2, False)],
 [(0, 'quente', P_('desconfiado', SALA_B, look=(-1, 0)), True), (0.85, 'noite', s_aceso, False)],
 [(0, 'quente', PA_('happy', MESA_B, talk=True, nk=1.0, balao='JÁ JANTEI NO SERVIÇO.', bsize=56), True), (1.7, 'frio', s_marmita, False)],
 [(0, 'noite', s_macro2, False), (1.2, 'frio', s_sola, False), (3.3, 'quente', PA_('happy', SALA_B, talk=True, nk=1.0, balao='TÁ ÓTIMO!'), True), (5.3, 'noite', s_macro3, False)],
 [(0, 'noite', s_chega, False), (1.65, 'noite', PA_('happy', PORTA_B, talk=True, extras=('olheiras',), kw0=dict(sweat=1.0), nk=1.0, balao='CANSADO? EU?'), True),
  (2.9, 'noite', PA_('happy', PORTA_B, talk=True, extras=('olheiras',), nk=1.0, big=1.5, balao='NADA!'), True)],
 [(0, 'noite', s_corr1, False), (1.15, 'noite', s_corr2, False)],
 [(0, 'quente', P_('happy', SUN('#2f6f73', '#5fb3a4'), talk=True), True), (1.95, 'quente', s_fone, False)],
 [(0, 'noite', s_arvore, False), (2.0, 'quente', s_tenis, False), (3.8, 'quente', s_vitrine, False)],
 [(0, 'noite', PA_('happy', NATAL_B, talk=True, nk=1.0, balao='TAVA NA PROMOÇÃO.'), True), (2.0, 'noite', PA_('happy', NATAL_B, talk=True, nk=1.0, big=1.6, balao='SOBROU DINHEIRO.'), True)],
 [(0, 'noite', s_brilho, False), (1.85, 'drama', P_('congelado', NATAL_B, tears=0.4), True)],
 [(0, 'noite', s_calca, False), (1.4, 'noite', s_anda, False), (2.55, 'quente', P_('happy', SALA_B, talk=True, balao='PAI, FICOU APERTADO.'), True),
  (5.45, 'quente', s_troca, False), (6.4, 'quente', P_('happy', SALA_B, talk=True, balao='UM SAPATO PRA VOCÊ?'), True)],
 [(0, 'drama', P_('shock', SALA_B, nk=1.0), True), (0.8, 'noite', s_macro_pipo, False)],
 [(0, 'sonho', PA_('love', NATAL_B, talk=True, tears=0.7, nk=0.5, balao='AH, FILHO.'), True), (2.25, 'sonho', PA_('cry_laugh', NATAL_B, talk=True, tears=0.8, nk=0.5, balao='VOCÊ APRENDEU COMIGO, NÉ?', bsize=54), True),
  (4.1, 'sonho', P_('cry_laugh', NATAL_B, nk=1.0), True)],
 [(0, 'quente', s_rindo, False), (3.7, 'quente', s_loja, False), (5.15, 'noite', s_natal2, False), (6.9, 'sonho', s_sapato_novo, False)],
 [(0, 'quente', s_aqui, False), (1.0, 'quente', P_('neutral', CIDADE_B, over=_lab('NÃO ACENDE', '#5a6070', 0.6, 230)), True),
  (3.1, 'quente', P_('desconfiado', CIDADE_B, over=_lab('REPARA', '#c9573a', 0.5, 230, 1.2)), True), (5.05, 'frio', s_vazio, False),
  (7.15, 'frio', s_gasto, False), (9.2, 'quente', s_cuida, False)],
 [(0, 'quente', s_mesa_fim, False), (2.85, 'quente', P_('smug', MESA_B, talk=True), True), (5.3, 'quente', s_divide, False), (6.45, 'quente', s_end, True), (99, 'quente', loop_end, True)],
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
