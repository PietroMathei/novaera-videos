"""Nesta Cidade 2212-18 — 'O varal da vó'. Storyboard + desenho de cada plano.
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
VO_JOVEM = dict(skin='parda', hair='bun', hair_col='preto', dress=True, shirt='#8a6fc0', blink_seed=3)
PIPO_BB = dict(skin='clara', hair='spiky', hair_col='castanho', kid=True, shirt='#f08a3c', pants='#3a3f52', blink_seed=9)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i)
         for i, (s, h, c, sh) in enumerate([('media', 'side', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
YEL = hexc('#ffd84a'); GOLD = hexc('#ffc65a'); SKIN = '#e5a77f'; ORANGE = hexc('#ffb02e'); PAPER = hexc('#fbf3e2')
VO_SLEEVE = '#8a6fc0'; MAE_SLEEVE = '#d0577a'; PIPO_SLEEVE = '#f08a3c'; VO_SKIN = '#d49a6a'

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
def bg(name, tod='dia', seed=1, dark=0.0, blur=0, **kw):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed, **kw); tint(img, dark)
        if blur: fx.blur(img, blur)
    return f
def pop_k(tl, t0=0.0, d=0.25): return clamp((tl - t0) / d)
def named(fn, n): fn.__qualname__ = n; return fn
def SUN(c1, c2): return lambda i, c, t: fx.sunburst(i, t, c1, c2)

# ------------------------------------------------------------------ fábrica de planos
def scene(n, setfn, draw, label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, dx=0, ly=330, lt=0.1, post=None):
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, 1200)
        setfn(img, cam, tl); draw(img, cam, tl, D)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, ly, label, pop_k(tl, lt) if tl >= lt else -1, lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def close(char, expr, bgf, extras=(), talk=False, tears=0.0, balao=None, cy=820, by=270, fill=0.42, cx=540, over=None, pose='idle', look=(0, 0), n=None, kw0=None, bsize=60, sepia=False):
    def f(img, tl, D, gt):
        kw = dict(kw0 or {})
        if tears: kw['tears'] = tears * (0.4 + 0.6 * clamp(tl / max(D, .1)))
        ex = expr(tl, D) if callable(expr) else expr
        LC.close(img, tl, char, ex, fill, cx, cy, bg=bgf, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), bsize, col=CREAM, maxw=820)
        if sepia: fx3.film_flashback(img, gt, 0.9)
    return named(f, n or 's_close')
def _lab(t, col, at=0.3, y=230, s=1.0): return lambda img, tl, D: fx3.label_pop(img, ID, 540, y, t, pop_k(tl, at) if tl > at else -1, col, s)


P_ = lambda expr, bgf=None, **k: close('pipo', expr, bgf, cy=860, **k)
V_ = lambda expr, bgf=None, **k: close(VO, expr, bgf, **k)
M_ = lambda expr, bgf=None, **k: close(MAE, expr, bgf, **k)

def PORTA_B(i, c, t): SETS['sala'](i, c, t, 'dia', 2); fx.blur(i, 7)
def SALA_B(i, c, t): SETS['sala'](i, c, t, 'tarde', 6); fx.blur(i, 7)
def COZ_B(i, c, t): SETS['cozinha'](i, c, t, 'dia', 3); fx.blur(i, 7)
def RUA_B(i, c, t): SETS['rua'](i, c, t, 'tarde', 4); fx.blur(i, 7)
def MESA_B(i, c, t): SETS['mesa_jantar'](i, c, t, 'tarde', 5); fx.blur(i, 7)
def CIDADE_B(i, c, t): SETS['cidade'](i, c, t, 'tarde', 5); fx.blur(i, 6)

# ------------------------------------------------------------------ a regra: o varal de fotos
def _icone(img, cam, x, y, s, kind, t):
    """desenho dentro da foto (centro x,y; área ~ 120x110 * s)."""
    if kind == 'bolo':
        rect(img, cam, x - 50 * s, y - 5 * s, x + 50 * s, y + 40 * s, hexc('#f0a0b8'), INK, 4)
        rect(img, cam, x - 50 * s, y - 25 * s, x + 50 * s, y - 5 * s, CREAM, INK, 4)
        line(img, cam, (x, y - 25 * s), (x, y - 55 * s), hexc('#5fb3a4'), 8 * s); circle(img, cam, (x, y - 62 * s), 8 * s, YEL)
    elif kind == 'padaria':
        rect(img, cam, x - 55 * s, y - 30 * s, x + 55 * s, y + 45 * s, hexc('#f3d6a0'), INK, 4)
        for k in range(4): rect(img, cam, x - 55 * s + k * 27.5 * s, y - 50 * s, x - 27.5 * s + k * 27.5 * s, y - 30 * s, hexc('#e3252d' if k % 2 else '#fbf3e2'), INK, 3)
        ellipse(img, cam, x, y + 10 * s, 32 * s, 16 * s, hexc('#d08a3a'), outline=INK, ow=3)
    elif kind == 'pipo':
        circle(img, cam, (x, y + 8 * s), 40 * s, hexc('#f6cfae'), INK, 4)
        text(img, '?', *cam.p(x, y - 50 * s), 'black', int(70 * s), hexc('#7a4a2a'), 4, INK, scale=cam.z)
        circle(img, cam, (x - 13 * s, y + 4 * s), 5 * s, INK); circle(img, cam, (x + 13 * s, y + 4 * s), 5 * s, INK)
        polyline(img, cam, ellipse_pts(x, y + 18 * s, 14 * s, 9 * s, a0=0.2, a1=2.9, n=10), INK, 4 * s)
        rect(img, cam, x - 50 * s, y + 46 * s, x + 50 * s, y + 55 * s, hexc('#f08a3c'))
    elif kind == 'maos':
        circle(img, cam, (x - 22 * s, y + 5 * s), 38 * s, hexc(VO_SKIN), INK, 4)
        circle(img, cam, (x + 22 * s, y + 5 * s), 30 * s, hexc(SKIN), INK, 4)
        heart(img, cam, x, y - 52 * s, 16 * s, hexc('#e8415a'), 3)
    elif kind == 'assobio':
        for k in range(3): text(img, '♪', *cam.p(x - 35 * s + k * 35 * s, y - 10 * s + 18 * s * math.sin(t * 4 + k)), 'black', int(60 * s), hexc('#3f6fb0'), 0, scale=cam.z)
    elif kind == 'pao':
        rrect(img, cam, x - 45 * s, y - 40 * s, x + 45 * s, y + 40 * s, 18 * s, hexc('#b8742e'), INK, 4)
        rrect(img, cam, x - 33 * s, y - 28 * s, x + 33 * s, y + 30 * s, 12 * s, hexc('#fbe7b8'))
    elif kind == 'casamento':
        heart(img, cam, x - 22 * s, y, 26 * s, hexc('#e8415a'), 3); heart(img, cam, x + 22 * s, y + 8 * s, 22 * s, hexc('#f0a0b8'), 3)
    elif kind == 'praia':
        circle(img, cam, (x + 30 * s, y - 25 * s), 22 * s, YEL); rect(img, cam, x - 55 * s, y + 15 * s, x + 55 * s, y + 50 * s, hexc('#4a9fd0'))
    elif kind == 'pai':
        circle(img, cam, (x, y + 5 * s), 38 * s, hexc('#e5a77f'), INK, 4)
        poly(img, cam, ellipse_pts(x, y + 30 * s, 32 * s, 16 * s, a0=0, a1=math.pi), hexc('#5a3a22'))
        circle(img, cam, (x - 12 * s, y - 2 * s), 5 * s, INK); circle(img, cam, (x + 12 * s, y - 2 * s), 5 * s, INK)
    elif kind == 'casa':
        poly(img, cam, [(x - 50 * s, y - 5 * s), (x, y - 50 * s), (x + 50 * s, y - 5 * s)], hexc('#c9573a'), INK, 4)
        rect(img, cam, x - 40 * s, y - 5 * s, x + 40 * s, y + 45 * s, hexc('#f3d6a0'), INK, 4)

FUNDO = {'bolo': '#fde7d0', 'padaria': '#e8f0ff', 'pipo': '#cfe9ff', 'maos': '#ffe7a0', 'assobio': '#e6f7e6', 'pao': '#fff3d6',
         'casamento': '#ffe0ea', 'praia': '#bfe6ff', 'pai': '#e9e0ff', 'casa': '#e6f7e6'}
def foto(img, cam, x, y, s, kind, t=0.0, rot=0.0, glow=0.0, gray=False):
    """foto pendurada: (x, y) = ponto do pregador (topo da foto)."""
    w, hh = 75 * s, 95 * s; cx, cy = x, y + hh
    if glow > 0: soft(img, cam, (cx, cy), 220 * s, GOLD, 0.6 * glow)
    pts = [(-w, -hh), (w, -hh), (w, hh), (-w, hh)]
    c, sn = math.cos(rot), math.sin(rot)
    P = [(cx + px * c - py * sn, cy + px * sn + py * c) for px, py in pts]
    poly(img, cam, P, CREAM, INK, 5)
    ins = [(cx + px * 0.82 * c - (py * 0.78 - 12 * s) * sn, cy + px * 0.82 * sn + (py * 0.78 - 12 * s) * c) for px, py in pts]
    poly(img, cam, ins, hexc('#cfcfd4') if gray else hexc(FUNDO.get(kind, '#ffffff')))
    if not gray: _icone(img, cam, cx - 12 * s * sn, cy - 12 * s * c + 5 * s, s * 0.95, kind, t)
    # pregador
    rect(img, cam, x - 9 * s, y - 22 * s, x + 9 * s, y + 12 * s, hexc('#c9a24a'), INK, 3)

def varal(img, cam, x0, x1, y, t, kinds, s=1.0, fall=None, sag=50, gone=(), glow=None, sway=1.0):
    """corda com fotos; fall = {índice: k 0..1} faz a foto cair; gone = índices que já caíram (não desenha)."""
    fall = fall or {}; n = len(kinds)
    rope = [(lerp(x0, x1, u / 20), y + sag * math.sin(math.pi * u / 20)) for u in range(21)]
    polyline(img, cam, rope, hexc('#6b4a2e'), max(3, 7 * s))
    for i, kd in enumerate(kinds):
        if i in gone or kd is None: continue
        u = (i + 0.5) / n; px = lerp(x0, x1, u); py = y + sag * math.sin(math.pi * u)
        sw = 0.08 * sway * math.sin(t * 2.2 + i * 1.3)
        k = fall.get(i, 0.0)
        if k > 0:
            q = ease_in(clamp(k))
            foto(img, cam, px + 120 * s * math.sin(k * 3 + i) * q, py + 1300 * q, s, kd, t, sw + 2.2 * q * (1 if i % 2 else -1), gray=k > 0.4)
        else:
            foto(img, cam, px, py, s, kd, t, sw, glow=(glow or {}).get(i, 0.0))

VO_FOTOS = ['casamento', 'bolo', 'padaria', 'praia', 'pai', 'casa', 'pipo', 'maos']
def over_varal(kinds=VO_FOTOS, y=150, s=0.9, fall=None, gone=(), glow=None, x0=40, x1=1040):
    def f(img, tl, D):
        fl = fall(tl, D) if callable(fall) else fall
        varal(img, ID, x0, x1, y, tl, kinds, s, fl, 45, gone, glow)
    return f

# ------------------------------------------------------------------ abertura (e o loop)
def s_open(img, tl, D, gt):
    """1º quadro: rosto da vó grande na porta, sorrindo, com o varal de fotos em cima da cabeça (uma balançando, quase caindo)."""
    LC.close(img, tl, VO, 'happy', 0.42, 540, 840, bg=PORTA_B, push=0.04, D=D + 1)
    varal(img, ID, 40, 1040, 120, tl, VO_FOTOS, 0.85, {2: 0.03 + 0.02 * math.sin(tl * 6)}, 45)
def s_end(img, tl, D, gt): s_open(img, tl, D, gt)
def loop_end(img, tl, D, gt): s_open(img, 0.0, 1.8, 0.0)
def s_cta(img, tl, D, gt): pass

def _porta(img, cam, tl, D):
    chibi(img, cam, 380, 1760, 1.35, tl, **dict(VO, expr='happy', pose='wave'))
    pipo(img, cam, 790, 1720, 1.1, tl, expr='happy', pose='wave')
    varal(img, cam, 120, 560, 420, tl, VO_FOTOS[:5], 0.6, sag=30)
s_porta = scene('s_porta', bg('rua', 'tarde', 4), _porta, None, push=0.05)
def _nome(img, cam, tl, D):
    text(img, 'O NOME DO', *cam.p(540, 640), 'black', 110, CREAM, 12, INK, scale=cam.z * (back_out(clamp(tl / 0.25)) + .001))
    text(img, 'MEU PAI', *cam.p(540, 800), 'black', 160, YEL, 14, INK, scale=cam.z * (back_out(clamp((tl - 0.2) / 0.25)) + .001))
    foto(img, cam, 540, 900, 2.2 * (0.6 + 0.4 * back_out(clamp((tl - 0.35) / 0.3))), 'pai', tl, -0.05)
s_nome = scene('s_nome', SUN('#3f6fb0', '#8fb3e8'), _nome, None, push=0.06)

def _calend(img, cam, tl, D):
    rrect(img, cam, 160, 520, 920, 1300, 24, CREAM, INK, 10); rect(img, cam, 160, 520, 920, 650, hexc('#c9573a'), INK, 10)
    text(img, 'ESSA SEMANA', *cam.p(540, 588), 'black', 64, CREAM, 0, scale=cam.z)
    for d in range(7):
        x = 220 + d * 107; y = 820
        rrect(img, cam, x - 45, y - 60, x + 45, y + 60, 10, hexc('#f3ead8'), INK, 4)
        text(img, 'DSTQQSS'[d], *cam.p(x, y), 'black', 52, INK, 0, scale=cam.z)
    for j, d in enumerate((0, 2, 4)):
        k = clamp((tl - 0.15 - j * 0.35) / 0.2)
        if k > 0:
            x = 220 + d * 107
            line(img, cam, (x - 40 * k, 770), (x + 40 * k, 870), hexc('#e3252d'), 16); line(img, cam, (x + 40 * k, 770), (x - 40 * k, 870), hexc('#e3252d'), 16)
    if tl > 1.0: text(img, '3ª VEZ', *cam.p(540, 1120), 'black', 150, hexc('#e3252d'), 12, INK, scale=cam.z * (back_out(clamp((tl - 1.0) / 0.2)) + .001))
s_calend = scene('s_calend', SUN('#8a93a6', '#c2c9d6'), _calend, None, push=0.05)

# a escolha
def _lado(img, x0, c1, c2, t):
    sub = np.zeros_like(img); fx.sunburst(sub, t, c1, c2)
    img[:, x0:x0 + 540] = sub[:, 270:810]
def s_escolha(hi):
    def f(img, tl, D, gt):
        on = hi(tl)
        _lado(img, 0, '#3f6fb0', '#8fb3e8', tl); _lado(img, 540, '#c9573a', '#f2a07a', tl)
        rect(img, ID, 534, 0, 546, H, INK)
        pipo(img, ID, 270, 1650, 1.35, tl, expr='determined', pose='point', talk=True)
        chibi(img, ID, 810, 1680, 1.25, tl + 1, **dict(VO, expr='happy', pose='wave'))
        for i, (x, wd, col) in enumerate(((270, 'CORRIJO', '#2f3f7a'), (810, 'DEIXO', '#8a3a22'))):
            big = 1.0 + (0.08 * back_out(clamp((tl - on[1]) / 0.2)) if on and on[0] == i else 0)
            y = 560; w = 220 * big
            rrect(img, ID, x - w, y - 105 * big, x + w, y + 105 * big, 30, CREAM if not (on and on[0] == i) else YEL, INK, 10)
            text(img, wd, x, y, 'black', int(70 * big), hexc(col), 0, maxw=2000)
        text(img, 'OU', 540, 780, 'black', 100, CREAM, 14, INK)
    return named(f, 's_escolha')
s_esc1 = s_escolha(lambda tl: (0, 0.0) if tl < 1.05 else (1, 1.05))
s_esc2 = s_escolha(lambda tl: (0, 0.0) if tl < 1.95 else (1, 1.95))

# a regra
def _rua(img, cam, tl, D):
    kinds = [['bolo', 'praia', 'casa'], ['pai', 'casamento', 'pao'], ['assobio', 'casa', 'bolo']]
    for i, (x, ch) in enumerate(((210, CROWD[1]), (540, CROWD[3]), (870, CROWD[5]))):
        chibi(img, cam, x, 1760, 1.0, tl + i, **dict(ch, expr='happy', pose='walk'))
        varal(img, cam, x - 150, x + 150, 980, tl + i, kinds[i], 0.55, sag=18)
        line(img, cam, (x - 150, 980), (x - 150, 1180), hexc('#6b4a2e'), 5); line(img, cam, (x + 150, 980), (x + 150, 1180), hexc('#6b4a2e'), 5)
s_rua = scene('s_rua', bg('rua', 'tarde', 4), _rua, 'NESTA CIDADE', '#2f3157', ly=300)
def _cada(img, cam, tl, D):
    pipo(img, cam, 540, 1640, 1.4, tl, expr='starstruck', pose='point')
    ks = ['bolo', 'praia', 'assobio', 'casa', 'pao']
    n = int(clamp(tl / 0.9) * 5.99)
    varal(img, cam, 120, 960, 560, tl, [k if i < n else None for i, k in enumerate(ks)], 1.1, sag=40)
s_cada = scene('s_cada', SUN('#e3a33a', '#f7d26a'), _cada, 'CADA LEMBRANÇA', '#c9573a', 1.0, ly=300)
def _cabeca(img, cam, tl, D):
    for i, (x, ch) in enumerate(((180, CROWD[0]), (420, CROWD[2]), (660, CROWD[4]), (900, MAE))):
        chibi(img, cam, x, 1700, 0.85, tl + i, **dict(ch, expr='happy', pose='idle'))
        varal(img, cam, x - 110, x + 110, 1010, tl + i, [['casa', 'pao'], ['praia', 'bolo'], ['casamento', 'pai'], ['pipo', 'maos']][i], 0.45, sag=14)
s_cabeca = scene('s_cabeca', bg('praca', 'tarde', 3), _cabeca, 'EM CIMA DA CABEÇA', '#2f3157', 0.9, ly=300)
def _caindo_vo(img, tl, D):
    varal(img, ID, 40, 1040, 120, tl, VO_FOTOS, 0.85, {1: clamp((tl - 0.2) / 1.3), 5: clamp((tl - 0.6) / 1.3)}, 45)

# receita e padaria
def _cai(kind, lab, lcol):
    def d(img, cam, tl, D):
        varal(img, cam, 60, 1020, 380, tl, ['praia', kind, 'casa'], 1.4, {1: clamp((tl - 0.2) / 1.0)}, 40)
        if tl > 1.0: fx.ono(img, ID, 540, 1250, 'PLOFT!', tl - 1.0, 0.8, col=YEL)
    return d
s_cai_bolo = scene('s_cai_bolo', SUN('#c98a2a', '#f7c46a'), _cai('bolo', 0, 0), 'A RECEITA DO BOLO', '#c9573a', 0.9, ly=1650)
s_cai_pad = scene('s_cai_pad', SUN('#3f6fb0', '#8fb3e8'), _cai('padaria', 0, 0), 'O CAMINHO DA PADARIA', '#2f3157', 0.85, ly=1650)
def _cozinha(img, cam, tl, D):
    chibi(img, cam, 540, 1780, 1.5, tl, **dict(VO, expr='worried', pose='think'))
    if tl > 0.3: fx.emoji(img, ID, 760, 900, '?', 1.2, tl)
    ellipse(img, cam, 300, 1500, 110, 50, hexc('#d6e4f0'), outline=INK, ow=6)
s_cozinha = scene('s_cozinha', bg('cozinha', 'dia', 3), _cozinha, None, push=0.06)

# correria
def _corre(img, cam, tl, D):
    fx2.speedlines(img, cam, tl, True, 20, 3, '#ffffff', 0.6)
    pipo(img, cam, 420 + 80 * math.sin(tl * 3), 1650, 1.3, tl, expr='determined', pose='run', sweat=1.0)
    for i, kd in enumerate(('bolo', 'padaria', 'praia')):
        foto(img, cam, 700 + i * 120 - tl * 60, 900 + 260 * ((tl * 1.6 + i * 0.4) % 1.0), 1.0, kd, tl, math.sin(tl * 6 + i))
s_corre = scene('s_corre', SUN('#e3a33a', '#f7d26a'), _corre, None, push=0.04)
def _pendura(img, cam, tl, D):
    varal(img, cam, -40, 1120, 620, tl, ['casa', 'bolo', None], 1.6, sag=30)
    q = ease_out(clamp(tl / 0.5)); px = 920; py = lerp(1300, 760, q)
    foto(img, cam, px, py, 1.6, 'padaria', tl, 0.1 * (1 - q))
    limb(img, cam, (1150, 1900), (px + 60, py + 230), hexc(PIPO_SLEEVE), 150, 9)
    circle(img, cam, (px + 50, py + 200), 80, hexc(SKIN), INK, 8)
s_pendura = scene('s_pendura', SUN('#4f9b7a', '#9fd8b8'), _pendura, 'DE VOLTA', '#2f6f4a', ly=300)
def _caem(img, cam, tl, D):
    varal(img, cam, 60, 1020, 420, tl, ['bolo', 'padaria', 'praia', 'casa'], 1.15, {i: clamp((tl - 0.05 - i * 0.12) / 0.8) for i in range(4)}, 40)
    pipo(img, cam, 540, 1650, 1.3, tl, expr='shock', pose='hands_face')
s_caem = scene('s_caem', bg('sala', 'tarde', 6), _caem, 'DE NOVO', '#e3252d', ly=300, ono=('PLOFT!', 800, 1100, 0.5))

# caiu a minha
def _minha(img, cam, tl, D):
    varal(img, cam, 60, 1020, 520, tl, ['maos', 'pipo', None], 1.7, {1: clamp((tl - 0.35) / 1.4)}, 40, sway=0.3)
s_minha = scene('s_minha', bg('sala', 'noite', 6, 0.45, 6), _minha, None, push=0.07)
def _chao(img, cam, tl, D):
    rect(img, cam, -40, 1300, 1120, 1960, hexc('#8a6a52'), INK, 6)
    q = ease_out(clamp(tl / 0.4))
    foto(img, cam, 540, lerp(500, 1040, q), 2.4, 'pipo', tl, -0.2 * q, gray=tl > 0.5)
    if tl > 0.4: fx.ono(img, ID, 760, 900, 'PLOFT!', tl - 0.4, 0.7, col=CREAM)
s_chao = scene('s_chao', bg('sala', 'noite', 6, 0.5, 8), _chao, None, push=0.06)

# mãe
def _maos(img, cam, tl, D):
    q = ease_out(clamp(tl / 0.5))
    limb(img, cam, (-160, 1900), (lerp(150, 430, q), lerp(1500, 1050, q)), hexc(MAE_SLEEVE), 170, 9)
    limb(img, cam, (1240, 1900), (650, 1080), hexc(PIPO_SLEEVE), 150, 9)
    circle(img, cam, (620, 1040), 110, hexc(SKIN), INK, 9)
    circle(img, cam, (lerp(170, 480, q), lerp(1460, 1000, q)), 125, hexc('#e5a77f'), INK, 9)
    if q > 0.95: soft(img, cam, (550, 1020), 300, GOLD, 0.4)
s_maos = scene('s_maos', SUN('#d0577a', '#f0a0b8'), _maos, 'SEGUROU A MINHA MÃO', '#d0577a', 0.85, ly=300)

# manda
def _fone(img, cam, tl, D):
    x, y = 540, 900; q = clamp((tl - 0.35) / 0.5)
    rrect(img, cam, x - 250, y - 480, x + 250, y + 480, 54, INK); rrect(img, cam, x - 225, y - 450, x + 225, y + 450, 40, hexc('#e9dfd0'))
    rect(img, cam, x - 225, y - 400, x + 225, y - 290, hexc('#2f6f73')); circle(img, cam, (x - 160, y - 345), 40, hexc('#d49a6a'), CREAM, 5); heart(img, cam, x - 160, y - 345, 18, CREAM, 0)
    text(img, 'QUEM CUIDA JUNTO', *cam.p(x + 52, y - 345), 'black', 32, CREAM, 0, scale=cam.z)
    yy = lerp(y + 520, y - 40, back_out(q))
    if q > 0:
        rrect(img, cam, x - 130, yy - 200, x + 205, yy + 200, 24, hexc('#c8f0c0'), INK, 5); rrect(img, cam, x - 110, yy - 180, x + 185, yy + 130, 16, hexc('#3a2f5a'))
        foto(img, cam, x + 38, yy - 150, 0.9, 'maos', tl)
        text(img, 'VAMOS JUNTOS', *cam.p(x + 40, yy + 166), 'black', 30, hexc('#2f6f4a'), 0, scale=cam.z)
    if tl > 0.8:
        for k in range(4): heart(img, cam, x + 300 * math.sin(k * 1.9 + 1), y - 200 - ((tl * 260 + k * 140) % 560), 30, hexc('#e8415a'), 5)
s_fone = scene('s_fone', SUN('#2f6f73', '#5fb3a4'), _fone, 'MANDA PRA QUEM CUIDA', '#2f3157', 0.8, ly=290)

# contando
def _sofa(talker, vexpr='happy', pexpr='happy'):
    def d(img, cam, tl, D):
        rrect(img, cam, 60, 1320, 1020, 1560, 40, hexc('#7a8fc0'), INK, 8); rrect(img, cam, 20, 1250, 140, 1600, 30, hexc('#6a7fb0'), INK, 8); rrect(img, cam, 940, 1250, 1060, 1600, 30, hexc('#6a7fb0'), INK, 8)
        chibi(img, cam, 340, 1420, 1.15, tl, **dict(VO, expr=vexpr, pose='sit', talk=talker == 'vo'))
        pipo(img, cam, 740, 1430, 1.0, tl, expr=pexpr, pose='sit', talk=talker == 'pipo')
        varal(img, cam, 150, 530, 420, tl, ['casamento', 'pai', 'maos'], 0.6, sag=25)
    return d
s_sofa = scene('s_sofa', bg('sala', 'tarde', 6), _sofa('pipo'), 'EU CONTEI', '#2f3157', ly=300)
s_sofa2 = scene('s_sofa2', bg('sala', 'tarde', 6), _sofa(None, 'laugh', 'laugh'), 'E RIA', '#c9573a', ly=300, lt=1.0)
def SEPIA(fn):
    def f(img, tl, D, gt): fn(img, tl, D, gt); fx3.film_flashback(img, gt, 0.9)
    return named(f, fn.__qualname__)
def _assobio(img, cam, tl, D):
    chibi(img, cam, 360, 1780, 1.4, tl, **dict(VO_JOVEM, expr='happy', pose='point'))
    chibi(img, cam, 760, 1790, 0.95, tl, **dict(PIPO_BB, expr='happy', pose='idle'))
    for k in range(4):
        y = 1000 - ((tl * 200 + k * 120) % 480)
        text(img, '♪', *cam.p(440 + k * 70 + 30 * math.sin(tl * 3 + k), y), 'black', 110, YEL, 8, INK, scale=cam.z)
s_assobio = SEPIA(scene('s_assobio', bg('varanda_rede', 'tarde', 2), _assobio, 'ME ENSINOU A ASSOBIAR', '#8a5a32', 0.85, ly=300))
def _casca(gold=False):
    def d(img, cam, tl, D):
        rect(img, cam, -40, 1350, 1120, 1960, hexc('#a5703f'), INK, 7)
        poly(img, cam, ellipse_pts(540, 1330, 360, 70), CREAM, INK, 7)
        q = clamp((tl - 0.2) / 1.2)
        rrect(img, cam, 330, 900, 750, 1300, 40, hexc('#b8742e'), INK, 8)
        rrect(img, cam, 365, 935, 715, 1265, 26, hexc('#fbe7b8'))
        # tira de casca saindo
        pts = [(750 - 10, 900 + 400 * (1 - q)), (750 + 30, 900 + 400 * (1 - q)), (790 + 140 * q, 1290 - 60 * q), (760 + 140 * q, 1300 - 60 * q)]
        poly(img, cam, pts, hexc('#b8742e'), INK, 5)
        limb(img, cam, (1240, 1900), (820 + 130 * q, 1280 - 60 * q), hexc(VO_SLEEVE), 150, 9)
        circle(img, cam, (800 + 130 * q, 1270 - 60 * q), 85, hexc(VO_SKIN), INK, 8)
        if gold: soft(img, cam, (540, 1100), 520, GOLD, 0.35); fx2.god_rays(img, cam, tl, 540, -100)
    return d
s_casca_ant = SEPIA(scene('s_casca_ant', SUN('#c98a4a', '#f0c48a'), _casca(), 'A CASCA DO MEU PÃO', '#8a5a32', 0.9, ly=300))
s_casca_hoje = scene('s_casca_hoje', SUN('#e3a33a', '#f7d26a'), _casca(True), 'E TIROU A CASCA', '#c9573a', 0.95, ly=300, push=0.07)
def _lanche(img, cam, tl, D):
    rect(img, cam, -40, 1400, 1120, 1480, hexc('#c48a52'), INK, 7); rect(img, cam, -40, 1480, 1120, 1960, hexc('#8a5a32'), INK, 7)
    poly(img, cam, ellipse_pts(540, 1420, 170, 34), CREAM, INK, 6)
    q = ease_out(clamp((tl - 0.3) / 0.6))
    chibi(img, cam, 280, 1400, 1.1, tl, **dict(VO, expr='happy', pose='hold'))
    rrect(img, cam, lerp(470, 380, q), lerp(1330, 1180, q), lerp(610, 520, q), lerp(1420, 1270, q), 16, hexc('#b8742e'), INK, 6)
    pipo(img, cam, 800, 1390, 0.95, tl, expr='happy', pose='idle')
s_lanche = scene('s_lanche', bg('mesa_jantar', 'tarde', 5), _lanche, 'NA HORA DO LANCHE', '#c9573a', 0.9, ly=300)
def _sempedir(img, cam, tl, D):
    chibi(img, cam, 540, 1800, 1.65, tl, **dict(VO, expr='love', pose='hold'))
    rrect(img, cam, 470, 1180, 610, 1290, 16, hexc('#fbe7b8'), INK, 6)
    fx2.live_hearts(img, ID, tl, 8, 860, 7)
s_sempedir = scene('s_sempedir', SUN('#d0577a', '#f0a0b8'), _sempedir, 'SEM NINGUÉM PEDIR', '#d0577a', 0.9, ly=300, push=0.07)

# a foto que sobrou
def _olha(img, cam, tl, D):
    chibi(img, cam, 330, 1780, 1.3, tl, **dict(VO, expr='happy', pose='idle'))
    pipo(img, cam, 760, 1720, 1.1, tl, expr='worried', pose='idle', look=(0, -1))
    varal(img, cam, 60, 1020, 360, tl, [None, None, 'maos', None], 1.2, sag=60, glow={2: 0.5})
s_olha = scene('s_olha', bg('sala', 'tarde', 6), _olha, None, push=0.05)
def _ultima(img, cam, tl, D):
    fx2.god_rays(img, cam, tl, 540, -100)
    varal(img, cam, -60, 1140, 380, tl, [None, 'maos', None], 2.6, sag=70, glow={1: 0.8 + 0.2 * math.sin(tl * 4)}, sway=0.4)
s_ultima = scene('s_ultima', SUN('#c98a2a', '#f7c46a'), _ultima, 'SOBROU UMA SÓ', '#c9573a', 0.95, ly=1650, push=0.07)
def _maos2(img, cam, tl, D):
    limb(img, cam, (-160, 1900), (430, 1050), hexc(VO_SLEEVE), 170, 9)
    limb(img, cam, (1240, 1900), (650, 1080), hexc(PIPO_SLEEVE), 150, 9)
    circle(img, cam, (620, 1040), 110, hexc(SKIN), INK, 9)
    circle(img, cam, (480, 1000), 125, hexc(VO_SKIN), INK, 9)
    soft(img, cam, (550, 1020), 380, GOLD, 0.5 + 0.1 * math.sin(tl * 5))
    fx2.live_hearts(img, ID, tl, 8, 900, 4)
s_maos2 = scene('s_maos2', SUN('#e3a33a', '#f7d26a'), _maos2, 'A MINHA MÃO NA DELA', '#c9573a', 0.85, ly=300, push=0.06)

# aqui fora
def _aqui(img, cam, tl, D):
    text(img, 'AQUI FORA', *cam.p(540, 700), 'black', 130, CREAM, 14, INK, scale=cam.z * (back_out(clamp((tl - 0.1) / 0.25)) + .001))
s_aqui = scene('s_aqui', bg('cidade', 'tarde', 5), _aqui, None)
def _vai(img, cam, tl, D):
    chibi(img, cam, 540, 1800, 1.5, tl, **dict(VO, expr='neutral', pose='idle'))
    varal(img, cam, 120, 960, 560, tl, ['bolo', 'praia', 'casa', 'pao'], 1.0, {i: clamp((tl - 0.3 - i * 0.35) / 1.2) for i in range(4)}, 40)
s_vai = scene('s_vai', bg('sala', 'tarde', 6, 0.3), _vai, 'A MEMÓRIA VAI EMBORA', '#5a6070', 0.85, ly=300)
def _carinho(img, cam, tl, D):
    chibi(img, cam, 400, 1800, 1.5, tl, **dict(VO, expr='love', pose='hug'))
    pipo(img, cam, 650, 1680, 1.25, tl, expr='happy', pose='hug')
    fx2.live_hearts(img, ID, tl, 14, 900, 5)
s_carinho = scene('s_carinho', SUN('#d0577a', '#f0a0b8'), _carinho, 'O CARINHO DEMORA MAIS', '#d0577a', 0.85, ly=300)
def _visita(img, cam, tl, D):
    pipo(img, cam, 540, 1650, 1.4, tl, expr='happy', pose='wave')
s_visita = scene('s_visita', bg('rua', 'tarde', 4), _visita, 'VISITA', '#2f6f4a', 1.2, ly=300, ono=('TOC TOC!', 760, 900, 0.3))
s_senta = scene('s_senta', bg('sala', 'tarde', 6), _sofa('pipo', 'happy', 'happy'), 'SENTA', '#2f3157', 1.2, ly=300)

# amanhã
def _amanha(img, cam, tl, D):
    pipo(img, cam, 540, 1650, 1.35, tl, expr='happy', pose='idle')
    if tl > 0.3: fx.ono(img, ID, 800, 900, 'TOC TOC!', tl - 0.3, 0.75, col=YEL)
s_amanha = scene('s_amanha', bg('rua', 'aurora', 4), _amanha, 'AMANHÃ', '#e3a33a', 1.1, ly=300)

# ------------------------------------------------------------------ storyboard
SB = [
 [(0, 'quente', s_open, True), (1.7, 'quente', V_('happy', PORTA_B, talk=True, balao='OI, TONINHO!', by=270, cy=900), True), (2.75, 'quente', s_porta, False), (3.45, 'quente', s_nome, False)],
 [(0, 'frio', s_calend, False), (1.35, 'frio', P_('sad', PORTA_B), True)],
 [(0, 'quente', P_('worried', SUN('#3f6fb0', '#8fb3e8'), talk=True), True), (0.3, 'quente', s_esc1, False), (2.5, 'quente', V_('happy', PORTA_B, balao='OI, TONINHO!', by=270, cy=900), True), (3.5, 'quente', s_esc2, False)],
 [(0, 'quente', s_rua, False), (1.3, 'quente', s_cada, False), (3.2, 'quente', s_cabeca, False), (5.4, 'frio', V_('worried', PORTA_B, cy=900, over=_caindo_vo), True)],
 [(0, 'quente', s_cai_bolo, False), (1.3, 'quente', s_cozinha, False), (2.55, 'quente', s_cai_pad, False), (3.7, 'frio', V_('worried', RUA_B, extras=('gota',), over=_lab('?', '#2f3157', 0.1, 230, 1.4)), True)],
 [(0, 'quente', s_corre, False), (1.3, 'quente', s_pendura, False), (2.9, 'quente', s_caem, False), (3.8, 'quente', P_('worried', SALA_B, kw0=dict(sweat=1.0)), True)],
 [(0, 'noite', s_minha, False), (1.15, 'noite', s_chao, False)],
 [(0, 'frio', V_('neutral', SALA_B, talk=True, balao='MENINO, VOCÊ É FILHO DE QUEM?', by=270, cy=900, bsize=54), True), (1.5, 'drama', P_('congelado', SALA_B), True)],
 [(0, 'frio', P_('cry', SALA_B, tears=1.0), True), (1.65, 'quente', s_maos, False), (3.35, 'quente', M_('happy', SALA_B, talk=True, over=_lab('BAIXINHO', '#d0577a', 0.2, 230)), True)],
 [(0, 'quente', M_('happy', SALA_B, talk=True, balao='NÃO PERGUNTA SE ELA LEMBRA.', by=270, cy=900, bsize=56), True), (1.85, 'quente', M_('love', SALA_B, talk=True, balao='CONTA PRA ELA.', by=270, cy=900), True)],
 [(0, 'quente', P_('happy', SUN('#2f6f73', '#5fb3a4'), talk=True), True), (2.25, 'quente', s_fone, False)],
 [(0, 'quente', s_sofa, False), (1.4, 'quente', P_('happy', SALA_B, talk=True, extras=('faisca',)), True), (2.7, 'sepia', s_assobio, False), (4.9, 'sepia', s_casca_ant, False)],
 [(0, 'quente', V_('happy', SALA_B, over=_lab('A HISTÓRIA DE OUTRA PESSOA', '#2f3157', 0.6, 230, 0.75)), True), (2.4, 'quente', s_sofa2, False), (3.5, 'quente', V_('laugh', SALA_B), True)],
 [(0, 'quente', s_lanche, False), (2.0, 'quente', V_('happy', MESA_B, cy=900), True), (3.3, 'sonho', s_casca_hoje, False), (4.6, 'sonho', P_('deslumbrado', MESA_B, tears=0.6), True), (5.2, 'sonho', s_sempedir, False)],
 [(0, 'sonho', V_('love', MESA_B, talk=True, balao='NÃO SEI O SEU NOME, MENINO.', by=270, cy=900, bsize=56), True), (2.2, 'sonho', V_('love', MESA_B, talk=True, tears=0.8, balao='MAS EU SEI QUE GOSTO DE VOCÊ.', by=270, cy=900, bsize=56), True), (3.65, 'sonho', P_('chorando_rio', MESA_B), True)],
 [(0, 'quente', s_olha, False), (1.9, 'sonho', s_ultima, False), (4.5, 'sonho', s_maos2, False)],
 [(0, 'quente', s_aqui, False), (1.0, 'frio', s_vai, False), (3.6, 'quente', s_carinho, False), (5.1, 'quente', P_('love', CIDADE_B, talk=True), True), (6.4, 'quente', s_visita, False), (8.3, 'quente', s_senta, False),
  (9.8, 'quente', P_('happy', SALA_B, talk=True, over=_lab('CONTA DE NOVO', '#c9573a', 0.1, 230)), True)],
 [(0, 'quente', s_amanha, False), (1.6, 'quente', V_('happy', PORTA_B, talk=True, balao='OI, TONINHO!', by=270, cy=900), True), (4.6, 'quente', P_('love', PORTA_B, talk=True, tears=0.5), True), (6.1, 'quente', s_end, True), (99, 'quente', loop_end, True)],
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
