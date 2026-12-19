"""Nesta Cidade 1912-18 — 'A campainha que toca sozinha'. Storyboard + desenho de cada plano.
Cada plano: (peso, estilo, função(img, tl, D, gt), é_close)."""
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
from chars import wheel
from scenes9 import smartphone
import tito as T


# ------------------------------------------------------------------ elenco
MAE = dict(skin='morena', hair='pony', hair_col='preto', shirt='#4f9b7a', pants='#3a3f52', blink_seed=2)
TELMA = dict(skin='clara', hair='bun', hair_col='grisalho', glasses=True, age=0.7, shirt='#e78fa8', dress=True, blink_seed=21)
JUNINHO = dict(kid=True, skin='escura', hair='afro', hair_col='preto', shirt='#f7d26a', pants='#4a78c9', blink_seed=23)
GERALDO = dict(skin='parda', hair='buzz', hair_col='grisalho', mustache=True, age=0.6, shirt='#c9573a', pants='#5a4a3a', blink_seed=24)
OSMAR = dict(skin='clara', hair='side', hair_col='branco', beard=True, age=0.9, shirt='#8fb6d8', pants='#8fb6d8', stripes='#5f86b0', blink_seed=25)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i, kid=(i % 3 == 2))
         for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'afro', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0'),
                                              ('clara', 'wavy', 'ruivo', '#e3252d'), ('media', 'side', 'preto', '#5a6fb0')])]
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d'); GOLD = hexc('#ffd84a'); WOOD = hexc('#7a4f32')
BLUE_H = '#6a9fd8'; OUR_H = '#f1d9b5'
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'; MAE_SKIN = '#b9805a'

def C(): return Cam(1, 0, 0, 540, 900)
def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)
def darken(img, k):
    if k > 0: img[:] = (img.astype(np.float32) * (1 - k) + np.array([8, 10, 30]) * k).astype(np.uint8)
def bg(name, tod='dia', seed=1, dark=0.0, blur=0):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed); darken(img, dark)
        if blur: fx.blur(img, blur)
    return f
def pop_k(tl, t0=0.0, d=0.25): return clamp((tl - t0) / d)
def named(fn, n): fn.__qualname__ = n; return fn

# ------------------------------------------------------------------ desenhos próprios
def ondas(img, cam, x, y, t, s=1.0, col=None, n=3):
    """ondas de som saindo dos dois lados."""
    col = col or YEL
    for k in range(n):
        r = (60 + ((t * 2.2 + k / n) % 1.0) * 160) * s
        for sd in (-1, 1):
            pts = [(x + sd * r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(-0.7, 0.7, 12)]
            polyline(img, cam, pts, col, max(2, 9 * s))

def campainha(img, cam, x, y, s=1.0, t=0.0, ring=0.0, cut=0.0, glow=0.0):
    """campainha na parede: placa, botão, fio embaixo. ring 0..1 = tocando (treme + ondas). cut = fio arrancado."""
    sh = 8 * s * ring * math.sin(t * 70)
    xx = x + sh
    if glow > 0: soft(img, cam, (xx, y), 200 * s, GOLD, 0.6 * glow)
    if cut < 0.5:
        polyline(img, cam, [(x, y + 80 * s), (x, y + 260 * s)], INK, 7 * s)
    else:
        polyline(img, cam, [(x, y + 80 * s), (x + 10 * s, y + 120 * s)], INK, 7 * s)
        polyline(img, cam, [(x + 30 * s, y + 200 * s), (x + 50 * s, y + 280 * s), (x + 20 * s, y + 360 * s)], INK, 7 * s)
        for k in range(3): line(img, cam, (x + 10 * s, y + 122 * s), (x + (10 + 22 * math.cos(k * 2)) * s, y + (122 + 22 * math.sin(k * 2)) * s), hexc('#e3a33a'), 3 * s)
    rrect(img, cam, xx - 60 * s, y - 90 * s, xx + 60 * s, y + 90 * s, 18 * s, hexc('#e9e2d4'), INK, 6 * s)
    circle(img, cam, (xx, y - 10 * s), 34 * s, hexc('#e3a33a') if ring > 0.3 else hexc('#c9c2b6'), INK, 5 * s)
    circle(img, cam, (xx - 10 * s, y - 20 * s), 9 * s, CREAM)
    rrect(img, cam, xx - 40 * s, y + 42 * s, xx + 40 * s, y + 68 * s, 6 * s, hexc('#fffaf0'), INK, 3 * s)
    if ring > 0.3: ondas(img, cam, xx, y - 10 * s, t, s * 1.4)

def casa(img, cam, t, tod='dia', wall=OUR_H, door=0.0, ring=0.0, cut=0.0, plate=None):
    """frente de uma casa (tela cheia) com a campainha ao lado da porta (x=820, y=1060)."""
    night = tod == 'noite'
    img[:] = vgrad(hexc('#1c2348'), hexc('#3a3f6a')) if night else vgrad(hexc('#9fd6ee'), hexc('#fdf0d0'))
    if night:
        for k in range(18): circle(img, cam, ((k * 157) % 1080, 60 + (k * 97) % 300), 3, CREAM)
    else: soft(img, cam, (900, 240), 300, hexc('#fff3c9'), 0.8)
    rect(img, cam, -60, 1500, W + 60, H + 60, hexc('#56704a') if night else hexc('#9cbf6a'))
    wc = lerpc(hexc(wall), hexc('#1c2348'), 0.45) if night else hexc(wall)
    rect(img, cam, 80, 380, 1000, 1500, wc, INK, 8)
    poly(img, cam, [(30, 400), (1050, 400), (540, 120)], lerpc(hexc('#b8574a'), INK, 0.35 if night else 0), INK, 8)
    win = hexc('#ffe39a') if night else hexc('#a9dcf2')
    for wx in (150, 760):
        rect(img, cam, wx, 560, wx + 180, 800, win, INK, 6)
        line(img, cam, (wx + 90, 560), (wx + 90, 800), INK, 5); line(img, cam, (wx, 680), (wx + 180, 680), INK, 5)
        if night: soft(img, cam, (wx + 90, 680), 160, hexc('#ffe39a'), 0.25)
    if plate: rrect(img, cam, 160, 880, 340, 950, 10, hexc('#fffaf0'), INK, 4); text(img, plate, *cam.p(250, 915), 'black', 34, INK, 0, scale=cam.z)
    rect(img, cam, 390, 860, 690, 1500, hexc('#3a2a20'), INK, 7)
    q = ease_io(door)
    rect(img, cam, 410, 880, 670, 1500, hexc('#ffe39a'))
    if q > 0: soft(img, cam, (540, 1180), 380, hexc('#ffe39a'), 0.5 * q)
    if q < 0.98:
        poly(img, cam, [(410, 880), (410 + 260 * (1 - q), 880 + 20 * q), (410 + 260 * (1 - q), 1500 - 20 * q), (410, 1500)], hexc('#7a5234'), INK, 6)
        circle(img, cam, (410 + 230 * (1 - q), 1200), 12, GOLD, INK, 3)
    rect(img, cam, 340, 1500, 740, 1540, hexc('#c9c2b6'), INK, 5)
    campainha(img, cam, 820, 1060, 0.9, t, ring, cut)

def CASA(**kw):
    def f(i, c, t): casa(i, c, t, **kw)
    return f

def fones(img, cam, d, col='#e3252d'):
    hx, hy = d['head']; r = d['r']
    pts = [(hx + r * 1.02 * math.cos(a), hy + r * 1.02 * math.sin(a)) for a in np.linspace(math.pi * 1.05, math.pi * 1.95, 14)]
    polyline(img, cam, pts, INK, max(3, r * 0.14))
    for sd in (-1, 1): rrect(img, cam, hx + sd * r * 0.98 - r * 0.18, hy - r * 0.2, hx + sd * r * 0.98 + r * 0.18, hy + r * 0.3, r * 0.1, hexc(col), INK, max(2, r * 0.06))

def tipoia(img, cam, d):
    cx, cy = d['chest']; r = d['r']
    poly(img, cam, [(cx - r * 0.9, cy - r * 0.5), (cx + r * 0.7, cy + r * 0.2), (cx - r * 0.7, cy + r * 0.45)], CREAM, INK, max(2, r * 0.07))

def pirata(img, cam, x, y, s, t, happy=True):
    """o cachorro Pirata: caramelo com mancha no olho e rabo abanando."""
    wag = math.sin(t * 14) * 0.5 if happy else 0
    tx, ty = x + 120 * s, y - 120 * s
    polyline(img, cam, [(tx - 20 * s, ty + 20 * s), (tx + 50 * s * math.cos(-1 + wag), ty + 50 * s * math.sin(-1 + wag) - 20 * s)], INK, 22 * s)
    polyline(img, cam, [(tx - 20 * s, ty + 20 * s), (tx + 50 * s * math.cos(-1 + wag), ty + 50 * s * math.sin(-1 + wag) - 20 * s)], hexc('#d89a52'), 14 * s)
    poly(img, cam, ellipse_pts(x + 30 * s, y - 90 * s, 120 * s, 70 * s), hexc('#d89a52'), INK, 6 * s)
    for dx in (-50, 0, 60, 100): rrect(img, cam, x + dx * s - 14 * s, y - 60 * s, x + dx * s + 14 * s, y, 10 * s, hexc('#d89a52'), INK, 5 * s)
    hx, hy = x - 90 * s, y - 170 * s + 6 * s * math.sin(t * 6)
    poly(img, cam, ellipse_pts(hx - 50 * s, hy - 10 * s, 26 * s, 50 * s), hexc('#9a6a3a'), INK, 5 * s)
    circle(img, cam, (hx, hy), 70 * s, hexc('#e9b06a'), INK, 6 * s)
    poly(img, cam, ellipse_pts(hx + 50 * s, hy - 10 * s, 26 * s, 50 * s), hexc('#9a6a3a'), INK, 5 * s)
    poly(img, cam, ellipse_pts(hx + 20 * s, hy - 12 * s, 30 * s, 26 * s), hexc('#3a2a20'))
    circle(img, cam, (hx + 20 * s, hy - 12 * s), 10 * s, CREAM); circle(img, cam, (hx - 24 * s, hy - 12 * s), 10 * s, INK)
    poly(img, cam, ellipse_pts(hx - 2 * s, hy + 30 * s, 40 * s, 26 * s), CREAM, INK, 4 * s)
    circle(img, cam, (hx - 2 * s, hy + 20 * s), 11 * s, INK)
    if happy: poly(img, cam, ellipse_pts(hx - 2 * s, hy + 58 * s, 12 * s, 16 * s), hexc('#e87a8a'), INK, 3 * s)

def panela(img, cam, x, y, s, t):
    rrect(img, cam, x - 90 * s, y - 80 * s, x + 90 * s, y, 20 * s, hexc('#b8c2cc'), INK, 5 * s)
    rect(img, cam, x - 110 * s, y - 70 * s, x - 90 * s, y - 55 * s, INK); rect(img, cam, x + 90 * s, y - 70 * s, x + 110 * s, y - 55 * s, INK)
    for k in range(3):
        u = (t * 0.8 + k / 3) % 1
        polyline(img, cam, [(x - 40 * s + k * 40 * s + 12 * s * math.sin(u * 8 + j), y - 90 * s - j * 25 * s - u * 60 * s) for j in range(4)], CREAM, 6 * s)

def xicara(img, cam, x, y, s, t):
    rrect(img, cam, x - 50 * s, y - 70 * s, x + 50 * s, y, 18 * s, CREAM, INK, 5 * s)
    poly(img, cam, ellipse_pts(x + 60 * s, y - 35 * s, 18 * s, 22 * s), None, INK, 6 * s)
    poly(img, cam, ellipse_pts(x, y - 66 * s, 44 * s, 10 * s), hexc('#6a3a1a'), INK, 3 * s)
    for k in range(2):
        u = (t * 0.7 + k / 2) % 1
        polyline(img, cam, [(x - 12 * s + k * 24 * s + 10 * s * math.sin(u * 8 + j), y - 80 * s - j * 22 * s - u * 40 * s) for j in range(4)], CREAM, 5 * s)

def marmita(img, cam, x, y, s):
    rrect(img, cam, x - 110 * s, y - 70 * s, x + 110 * s, y, 14 * s, hexc('#c9ccd2'), INK, 5 * s)
    rrect(img, cam, x - 118 * s, y - 92 * s, x + 118 * s, y - 64 * s, 10 * s, hexc('#dfe2e6'), INK, 5 * s)
    text(img, 'MARMITA', *cam.p(x, y - 32 * s), 'black', 34 * s, INK, 0, scale=cam.z)

def sacola(img, cam, x, y, s):
    poly(img, cam, [(x - 100 * s, y - 180 * s), (x + 100 * s, y - 180 * s), (x + 120 * s, y), (x - 120 * s, y)], hexc('#f4efe6'), INK, 5 * s)
    for sd in (-1, 1): poly(img, cam, ellipse_pts(x + sd * 50 * s, y - 200 * s, 26 * s, 40 * s), None, INK, 6 * s)
    circle(img, cam, (x - 40 * s, y - 200 * s), 34 * s, hexc('#e3252d'), INK, 4 * s)
    rrect(img, cam, x + 10 * s, y - 260 * s, x + 60 * s, y - 170 * s, 8 * s, hexc('#f7d26a'), INK, 4 * s)
    poly(img, cam, ellipse_pts(x - 70 * s, y - 190 * s, 22 * s, 40 * s), hexc('#5fa04a'), INK, 3 * s)

def caderno(img, cam, x, y, s, rot=0.0):
    rrect(img, cam, x - 100 * s, y - 140 * s, x + 100 * s, y + 140 * s, 10 * s, hexc('#4a78c9'), INK, 6 * s)
    rect(img, cam, x - 100 * s, y - 140 * s, x - 70 * s, y + 140 * s, hexc('#2f4f8f'), INK, 4 * s)
    rrect(img, cam, x - 40 * s, y - 60 * s, x + 70 * s, y - 10 * s, 6 * s, CREAM, INK, 3 * s)

def lanterna(img, cam, x, y, s, t, dirx=1):
    poly(img, cam, [(x, y - 30 * s), (x + dirx * 700 * s, y - 260 * s), (x + dirx * 700 * s, y + 260 * s), (x, y + 30 * s)], hexc('#fff3b0'))
    rrect(img, cam, x - dirx * 110 * s - 30 * s, y - 28 * s, x + 30 * s, y + 28 * s, 10 * s, hexc('#e3252d'), INK, 5 * s)
    circle(img, cam, (x + dirx * 10 * s, y), 36 * s, hexc('#fff8d0'), INK, 5 * s)

def predio_noite(img, cam, t, lit_row=None):
    img[:] = vgrad(hexc('#141a3a'), hexc('#2a3060'))
    for k in range(20): circle(img, cam, ((k * 131) % 1080, 40 + (k * 83) % 260), 3, CREAM)
    rect(img, cam, 120, 300, 960, 2000, hexc('#4a4f6a'), INK, 8)
    for r in range(5):
        for c in range(3):
            y = 420 + r * 300; x = 200 + c * 260
            lit = (r != 2) or (lit_row is not None and lit_row(c))
            rect(img, cam, x, y, x + 160, y + 200, hexc('#ffe39a') if lit else hexc('#10142a'), INK, 6)
    text(img, '3º', *cam.p(80, 1100), 'black', 60, YEL, 8, INK, scale=cam.z)

def contas(img, cam, x, y, s, t):
    fx.doc_card(img, cam, x - 200 * s, y, 'boleto', 0.8 * s, rot=-0.15)
    fx.doc_card(img, cam, x + 180 * s, y - 40 * s, 'extrato', 0.8 * s, rot=0.12)
    fx.doc_card(img, cam, x, y + 120 * s, 'boleto', 0.8 * s, rot=0.03)

# ------------------------------------------------------------------ fábrica de planos
def scene(n, setfn, actors=(), label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, pcy=1300, dx=0, extra=None, dark=0.0, post=None):
    """setfn(img, cam, t); actors = [(char|'pipo'|'dog', x, y, s, kw)]; extra(img, cam, tl, D, out) desenha por cima."""
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, pcy)
        setfn(img, cam, tl); darken(img, dark)
        out = []
        for i, (ch, x, y, s, kw) in enumerate(actors):
            if ch == 'pipo': out.append(pipo(img, cam, x, y, s, tl, **kw))
            elif ch == 'dog': pirata(img, cam, x, y, s, tl); out.append(None)
            else:
                o = dict(ch); o.update(kw); out.append(chibi(img, cam, x, y, s, tl + i, **o))
        if extra: extra(img, cam, tl, D, out)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, 330, label, pop_k(tl, 0.1), lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle', look=(0, 0), cx=540, n=None, over=None):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, cx, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 62, shout=shout, col=YEL if shout else CREAM)
    return named(f, n or ('s_close_' + (char if isinstance(char, str) else 'x') + '_' + expr))

def s_count(n, lab, c1, c2, draw=None, digits=3):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        if draw: draw(img, C(), tl)
        v = int(n * ease_out(clamp(tl / (D * 0.7))))
        fx3.flip_counter(img, ID, 540, 620, v, tl, 1, digits, 1.2, lab)
    return named(f, 's_count')

def s_lesson(txt, col, c1, c2, draw=None, y=500, n='s_lesson'):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, y, 'black', 110, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=960)
    return named(f, n)

def s_insert(n, c1, c2, draw, label=None, lcol='#2f3157', ono=None, push=0.07):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = push_in(tl, D, push)
        draw(img, cam, tl, D)
        if label: fx3.label_pop(img, ID, 540, 300, label, pop_k(tl, 0.15), lcol, 0.9)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - 0.25, 0.9, col=YEL)
    return named(f, n)

# ------------------------------------------------------------------ planos especiais
def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande + a casa com a campainha tocando atrás."""
    LC.close(img, tl, 'pipo', 'shock', 0.42, 400, 840, bg=CASA(ring=1.0), push=0.04, D=D + 1)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 540, 1080, 'PRECISOU = TOCA', 1.0, '#c9573a', 0.85)

def s_end(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'happy', 0.42, 400, 840, bg=CASA(ring=1.0), push=0.04, D=D + 1, talk=True)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

def _bell_big(ring=1.0, cut=0.0, glow=0.0):
    def d(img, cam, tl, D): campainha(img, cam, 540, 1050, 3.2, tl, ring, cut, glow)
    return d

def _press(img, cam, tl, D):
    q = clamp((tl - 0.3) / 0.25)
    campainha(img, cam, 540, 1050, 3.2, tl, 1.0 if q >= 1 else 0.0)
    fx3.hand_insert(img, cam, tl, 'right', (560 + 30 * (1 - q), 1020), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)

def _press_osmar(img, cam, tl, D):
    q = clamp((tl - 0.3) / 0.25)
    campainha(img, cam, 540, 1050, 3.2, tl, 1.0 if q >= 1 else 0.0)
    fx3.hand_insert(img, cam, tl, 'right', (560 + 30 * (1 - q), 1020), None, '#f0c8a8', '#8fb6d8', 1.0)

def s_esquina(img, tl, D, gt):
    cam = drift(tl, D, 90)
    SETS['rua'](img, cam, tl, 'dia', 3)
    casa_peq = 0
    campainha(img, cam, 880, 1150, 0.7, tl, 1.0)
    d = pipo(img, cam, 300, 1820, 1.1, tl, expr='shock', pose='hands_face')
    fx.ono(img, ID, 760, 800, 'TRIIIM!', tl - 0.1, 0.9, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'DA ESQUINA', pop_k(tl, 0.1), '#2f3157')

def s_telma(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala'](img, cam, tl, 'tarde', 5)
    d = chibi(img, cam, 540, 1820, 1.3, tl, **dict(TELMA, expr='worried', pose='idle'))
    tipoia(img, cam, d)
    fx.ono(img, ID, 820, 900, 'AI!', tl - 0.3, 0.8, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'DONA TELMA', pop_k(tl), '#c96a8a')

def s_soup(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    casa(img, cam, tl, 'dia', '#f3c6d4', door=1.0)
    d = chibi(img, cam, 540, 1560, 0.75, tl, **dict(TELMA, expr='happy', pose='idle')); tipoia(img, cam, d)
    for i, x in enumerate((180, 360, 900)):
        chibi(img, cam, x, 1900, 0.95, tl + i, **dict(CROWD[i * 2], expr='happy', pose='hold'))
        panela(img, cam, x, 1560, 0.6, tl)
    fx3.label_pop(img, ID, 540, 330, 'COM SOPA', pop_k(tl, 0.1), '#c9573a')

def s_dark(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    predio_noite(img, cam, tl)
    chibi(img, cam, 540, 1080, 0.5, tl, **dict(JUNINHO, expr='scared', pose='idle'))
    fx.ono(img, ID, 820, 700, 'TLEC', tl - 0.1, 0.8, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'SEM LUZ NO 3º', pop_k(tl, 0.1), '#2f3157')

def s_bell_night(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 540, 1060)
    predio_noite(img, cam, tl); darken(img, 0.3)
    campainha(img, cam, 540, 1050, 2.4, tl, 1.0, glow=0.5)
    fx.ono(img, ID, 540, 420, 'TRIIIM!', tl - 0.1, 1.0, col=YEL)

def s_geraldo(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['corredor_escuro'](img, cam, tl, 'noite', 3); darken(img, 0.3)
    d = chibi(img, cam, 300, 1820, 1.2, tl, **dict(GERALDO, expr='happy', pose='point'))
    lanterna(img, cam, d['hands'][1][0], d['hands'][1][1], 1.0, tl)
    chibi(img, cam, 820, 1820, 0.9, tl, **dict(JUNINHO, expr='starstruck', pose='arms_up'))
    fx3.label_pop(img, ID, 540, 330, 'SEU GERALDO', pop_k(tl), '#c9573a')

def s_busy(img, tl, D, gt):
    cam = drift(tl, D, 120)
    SETS['cidade'](img, cam, tl, 'dia', 4)
    for i in range(6):
        x = (i * 230 + tl * 520 * (1 if i % 2 else -1)) % 1400 - 160
        chibi(img, cam, x, 1850 + 30 * (i % 2), 0.85, tl + i, **dict(CROWD[i], expr='neutral', pose='phone' if i % 2 else 'run'))
    F4.relogio_canto(img, ID, '07:58', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'A CIDADE FICOU OCUPADA', pop_k(tl, 0.1), '#2f3157', 0.85)

def s_osmar_house(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    casa(img, cam, tl, 'tarde', BLUE_H, ring=1.0, plate='OSMAR')
    fx.ono(img, ID, 820, 820, 'TRIIIM', tl - 0.1, 0.75, col=YEL)
    fx3.label_pop(img, ID, 540, 300, 'A CASA AZUL', pop_k(tl, 0.1), '#2f6f9a')

def s_headphones(img, tl, D, gt):
    cam = drift(tl, D, 100)
    casa(img, cam, tl, 'tarde', BLUE_H, ring=1.0)
    for i in range(3):
        x = (i * 380 + tl * 300) % 1300 - 120
        d = chibi(img, cam, x, 1900, 1.0, tl + i, **dict(CROWD[i + 3], expr='neutral', pose='walk'))
        fones(img, cam, d)
    fx.emoji(img, ID, 300, 600, 'music', 0.9, tl)
    fx3.label_pop(img, ID, 540, 330, 'FONE DE OUVIDO', pop_k(tl, 0.1), '#e3252d')

def s_osmar_window(img, tl, D, gt):
    LC.close(img, tl, OSMAR, 'sad', 0.40, 540, 860, bg=CASA(wall=BLUE_H, ring=1.0, tod='noite'), push=0.05, D=D)
    fx.rain(img, ID, tl, 60, 2, 0.6)
    fx3.label_pop(img, ID, 540, 300, 'SEU OSMAR, VIÚVO', pop_k(tl, 0.1), '#2f6f9a', 0.9)

def s_home(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala'](img, cam, tl, 'tarde', 3)
    pipo(img, cam, 360, 1850, 1.05, tl, expr='happy', pose='wave')
    chibi(img, cam, 760, 1820, 1.15, tl, **dict(MAE, expr='happy', pose='hug'))
    fx3.label_pop(img, ID, 540, 330, 'SÓ EU E A MINHA MÃE', pop_k(tl), '#4f9b7a', 0.85)

def s_mae_day(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['supermercado'](img, cam, tl, 'dia', 3)
    chibi(img, cam, 540, 1820, 1.2, tl, **dict(MAE, expr='happy', pose='hold', apron='#e3252d'))
    F4.relogio_canto(img, ID, '08:00', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'DE DIA: TRABALHA', pop_k(tl, 0.1), '#c9573a')

def s_mae_night(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['mesa_jantar'](img, cam, tl, 'noite', 3); darken(img, 0.15)
    soft(img, cam, (540, 1200), 380, hexc('#ffe39a'), 0.35)
    chibi(img, cam, 540, 1880, 1.3, tl, **dict(MAE, expr='determined', pose='hold'))
    caderno(img, cam, 540, 1640, 0.6)
    F4.relogio_canto(img, ID, '23:10', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'DE NOITE: ESTUDA', pop_k(tl, 0.1), '#4a78c9')

def s_our_door(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 700, 1080)
    casa(img, cam, tl, 'tarde', OUR_H, ring=0.0)
    fx.ono(img, ID, 300, 700, '...', tl, 1.0, col=CREAM)
    fx3.label_pop(img, ID, 540, 300, 'A NOSSA', pop_k(tl, 0.1), '#2f3157')

def s_thirsty(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['quarto_madrugada'](img, cam, tl, 'noite', 2)
    pipo(img, cam, 540, 1850, 1.1, tl, expr='sleep' if tl < D * 0.35 else 'neutral', pose='idle')
    F4.relogio_canto(img, ID, '02:13', pop_k(tl))
    fx.ono(img, ID, 800, 800, 'SEDE...', tl - 0.3, 0.8, col=CREAM)

def s_peek(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 900)
    SETS['porta_fresta'](img, cam, tl, 'noite', 3)
    fx3.label_pop(img, ID, 540, 330, 'LUZ NA COZINHA', pop_k(tl, 0.1), '#2f3157')

def _bills(img, cam, tl, D):
    contas(img, cam, 540, 1100, 1.0, tl)
    for k in range(4):
        if tl > 0.2 + k * 0.25: fx.ono(img, ID, 200 + k * 230, 1650 + 60 * (k % 2), 'R$', tl - 0.2 - k * 0.25, 0.7, col=CREAM)

def s_kitchen(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['cozinha'](img, cam, tl, 'noite', 2); darken(img, 0.35)
    soft(img, cam, (540, 1200), 380, hexc('#ffe39a'), 0.3)
    chibi(img, cam, 600, 1820, 1.2, tl, **dict(MAE, expr='cry', pose='sit'))
    contas(img, cam, 600, 1560, 0.45, tl)
    pipo(img, cam, 140, 1900, 0.7, tl, expr='worried', pose='idle')

def s_ask(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['cozinha'](img, cam, tl, 'noite', 2); darken(img, 0.35)
    pipo(img, cam, 360, 1850, 1.05, tl, expr='worried', pose='point', talk=True)
    chibi(img, cam, 780, 1800, 1.15, tl, **dict(MAE, expr='sad', pose='sit'))
    fx.emoji(img, cam, 360, 1050, 'question', 1.0, tl)

def s_bed(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['quarto_madrugada'](img, cam, tl, 'noite', 2); darken(img, 0.2)
    pipo(img, cam, 540, 1850, 1.1, tl, expr='worried', pose='think')
    fx2.clock_ff(img, ID, 860, 420, tl, 8, 120, None)
    fx3.label_pop(img, ID, 540, 330, 'SEM DORMIR', pop_k(tl, 0.1), '#2f3157')

def s_thought(img, tl, D, gt):
    fx.sunburst(img, tl, '#5a6070', '#8a93a6')
    cam = C()
    def ph(i, t):
        casa(i, C(), 0, 'noite', BLUE_H, ring=1.0)
    fx.polaroid(img, cam, 540, 950, ph, tl, 1.15, -0.05, 0.3, 'SEU OSMAR')
    fx.emoji(img, cam, 840, 520, 'idea', 1.0, tl)

def s_osmar_wire(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1200)
    SETS['sala'](img, cam, tl, 'noite', 5); darken(img, 0.45)
    campainha(img, cam, 840, 1050, 1.3, tl, 1.0)
    d = chibi(img, cam, 420, 1850, 1.2, tl, **dict(OSMAR, expr='sad', pose='point'))
    fx3.label_pop(img, ID, 540, 330, 'TALVEZ...', pop_k(tl, 0.1), '#2f6f9a')

def s_morning(img, tl, D, gt):
    cam = drift(tl, D, 100)
    SETS['rua'](img, cam, tl, 'aurora', 9)
    x = lerp(150, 900, clamp(tl / D))
    pipo(img, cam, x, 1820, 1.1, tl, expr='determined', pose='run')
    F4.relogio_canto(img, ID, '06:50', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'ANTES DA ESCOLA', pop_k(tl, 0.1), '#c96a2a')

def s_door_slow(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    casa(img, cam, tl, 'dia', BLUE_H, door=0.6 * clamp(tl / D))
    pipo(img, cam, 900, 1950, 0.8, tl, expr='worried', pose='idle')
    fx.ono(img, ID, 260, 760, 'NHEEEC', tl - 0.2, 0.8, col=CREAM)
    fx3.label_pop(img, ID, 540, 300, 'DEVAGAR', pop_k(tl, 0.2), '#2f6f9a')

def s_osmar_reveal(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    casa(img, cam, tl, 'dia', BLUE_H, door=1.0)
    chibi(img, cam, 540, 1520, 0.9, tl, **dict(OSMAR, expr='neutral', pose='idle'))
    pipo(img, cam, 880, 1950, 0.8, tl, expr='neutral', pose='wave')
    fx3.label_pop(img, ID, 540, 300, 'DE PIJAMA', pop_k(tl, 0.1), '#5f86b0')

def s_coffee(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    chibi(img, cam, 760, 1820, 1.15, tl, **dict(OSMAR, expr='happy', pose='sit'))
    pipo(img, cam, 300, 1850, 1.0, tl, expr='happy', pose='sit')
    xicara(img, cam, 540, 1560, 0.9, tl)
    fx3.label_pop(img, ID, 540, 330, 'CAFÉ', pop_k(tl, 0.1), '#8a5e3c')

def s_photo(img, tl, D, gt):
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    cam = push_in(tl, D, 0.06)
    def ph(i, t):
        SETS['jardim_florido'](i, C(), 0, 'dia', 5)
        chibi(i, C(), 380, 1650, 1.2, 0, **dict(OSMAR, beard=False, age=0.3, hair_col='castanho', shirt='#5a6fb0', expr='happy', pose='hug'))
        chibi(i, C(), 720, 1650, 1.2, 0, skin='clara', hair='wavy', hair_col='castanho', shirt='#e78fa8', dress=True, expr='laugh', pose='hug')
    fx.polaroid(img, cam, 540, 900, ph, tl, 1.3, -0.06, 0.6, 'A ESPOSA')
    fx.emoji(img, cam, 820, 560, 'heart', 1.0, tl)

def s_night_home(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    casa(img, cam, tl, 'noite', OUR_H)
    fx3.label_pop(img, ID, 540, 300, 'À NOITE', pop_k(tl, 0.1), '#2f3157')
    if tl > D * 0.5: fx.ono(img, ID, 800, 820, '?!', tl - D * 0.5, 0.9, col=YEL)

def s_our_ring(img, tl, D, gt):
    fx.sunburst(img, tl, '#2f3157', '#5a6fb0')
    cam = push_in(tl, D, 0.08)
    campainha(img, cam, 540, 1050, 3.2, tl, 1.0, glow=0.7)
    fx.ono(img, ID, 540, 380, 'DIM-DOM!', tl - 0.05, 1.1, col=YEL)

def s_osmar_out(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    casa(img, cam, tl, 'noite', OUR_H, ring=1.0, door=0.3)
    chibi(img, cam, 640, 1900, 1.05, tl, **dict(OSMAR, beard=True, shirt='#5a6fb0', stripes=None, pants='#3a3f52', expr='happy', pose='point'))
    fx3.label_pop(img, ID, 540, 300, 'POR FORA', pop_k(tl, 0.2), '#e3252d')

def _gang(img, cam, tl, items=False, mom=False):
    casa(img, cam, tl, 'noite', OUR_H, door=1.0)
    if mom: chibi(img, cam, 540, 1520, 0.85, tl, **dict(MAE, expr='cry', pose='hands_face'))
    pp = [(TELMA, 140, 'hold'), (GERALDO, 900, 'hold'), (OSMAR | dict(shirt='#5a6fb0', stripes=None, pants='#3a3f52'), 360, 'hold'), (JUNINHO, 720, 'hold')]
    for i, (ch, x, pose) in enumerate(pp):
        d = chibi(img, cam, x, 1960 + 40 * (i % 2), 0.95, tl + i, **dict(ch, expr='happy', pose=pose))
        if items and i < 3: [marmita, sacola, caderno][i](img, cam, d['hands'][1][0], d['hands'][1][1] + 60, 0.45)
    pirata(img, cam, 560, 1960, 0.7, tl)

def s_gang(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1350)
    _gang(img, cam, tl)
    fx3.label_pop(img, ID, 540, 300, 'ATRÁS DELE...', pop_k(tl, 0.1), '#2f3157')

def s_pirata(img, tl, D, gt):
    fx.sunburst(img, tl, '#d89a52', '#f0c48a')
    cam = push_in(tl, D, 0.07)
    pirata(img, cam, 560, 1500, 2.4, tl)
    fx.ono(img, ID, 800, 520, 'AU AU!', tl - 0.2, 1.0, col=YEL)
    fx3.label_pop(img, ID, 540, 300, 'O PIRATA', pop_k(tl, 0.1), '#8a5e3c')

def s_gang_items(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1350)
    _gang(img, cam, tl, items=True)
    fx2.live_hearts(img, ID, tl, 8, 900, 7)

def s_hug(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1350)
    _gang(img, cam, tl, items=True, mom=True)
    fx2.god_rays(img, ID, tl, 540, 900, 8, '#fff3c9', 0.25)
    fx2.live_hearts(img, ID, tl, 14, 900, 7)

def s_camera(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'neutral', 0.42, 540, 840, bg=lambda i, c, t: (casa(i, c, t, 'noite', OUR_H, door=1.0), fx.blur(i, 9)), talk=True, push=0.06, D=D)

def s_aqui_fora(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['cidade'](img, cam, tl, 'tarde', 5)
    fx3.label_pop(img, ID, 540, 330, 'AQUI FORA', pop_k(tl), '#2f3157')
    text(img, 'NINGUÉM TEM CAMPAINHA MÁGICA.', 540, 640, 'black', 80, CREAM, 12, INK, scale=back_out(clamp((tl - 0.3) / 0.2)) + 0.001, maxw=940)

def _knock(img, cam, tl):
    k = (tl * 3) % 1
    rect(img, cam, 300, 1300, 780, 2000, hexc('#7a5234'), INK, 7)
    fx3.hand_insert(img, cam, tl, 'right', (560 + 30 * math.sin(k * 6.28), 1500), None, '#c98d62', '#4a78c9', 1.0)

def s_knock(img, tl, D, gt):
    fx.sunburst(img, tl, '#c9573a', '#e98a6a')
    cam = C()
    _knock(img, cam, tl)
    text(img, 'BATE VOCÊ NA PORTA.', 540, 520, 'black', 110, YEL, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=960)
    for k in range(3):
        if tl > 0.2 + k * 0.3: fx.ono(img, ID, 300 + k * 240, 1000 + 60 * (k % 2), 'TOC', tl - 0.2 - k * 0.3, 0.8, col=CREAM)

def s_final_q(img, tl, D, gt):
    _gang(img, push_in(tl + 3, D + 3, 0.05, 540, 1350), tl, items=True, mom=True)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? TEM ALGUÉM PERTO DE VOCÊ QUE PAROU DE PEDIR AJUDA?', clamp(tl / 0.25) * 0.9 + 0.1)

def s_final_q2(img, tl, D, gt):
    LC.close(img, tl, OSMAR, 'happy', 0.42, 540, 1000, bg=lambda i, c, t: (casa(i, c, t, 'noite', OUR_H, door=1.0), fx.blur(i, 6)), push=0.05, D=D)
    fx.question_box(img, C(), 540, 520, 'E VOCÊ? TEM ALGUÉM PERTO DE VOCÊ QUE PAROU DE PEDIR AJUDA?', 1.0)

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
MAEC = lambda expr, **kw: s_close(MAE, expr, **kw)
OSC = lambda expr, **kw: s_close(OSMAR, expr, **kw)
CASA_R = CASA(ring=1.0); CASA_AZ = CASA(wall=BLUE_H, ring=1.0); CASA_AZ_D = CASA(wall=BLUE_H, door=1.0)
SALA_T = bg('sala', 'tarde', 3); COZ_N = bg('cozinha', 'noite', 2, 0.35); QUARTO_N = bg('quarto_madrugada', 'noite', 2)
CASA_N = CASA(tod='noite', door=1.0); RUA = bg('rua', 'dia', 3); COZ_D = bg('cozinha', 'dia', 5)

s_bell_macro = s_insert('s_bell_macro', '#e3a33a', '#f7d26a', _bell_big(1.0), 'TOCA SOZINHA', ono=('TRIIIM!', 540, 1650))
s_bell_loud = s_insert('s_bell_loud', '#c9573a', '#e98a6a', _bell_big(1.0, glow=0.6), 'TOCA ALTO', ono=('TRIIIIIM!', 540, 1700))
s_street_ring = scene('s_street_ring', lambda i, c, t: SETS['rua'](i, c, t, 'dia', 3), [('pipo', 300, 1850, 1.0, dict(expr='starstruck', pose='point'))],
                      'QUANDO ALGUÉM PRECISA', '#c9573a', 0.85, ono=('TRIIIM', 820, 900), extra=lambda i, c, tl, D, o: campainha(i, c, 820, 1150, 0.8, tl, 1.0))
s_telma_bell = scene('s_telma_bell', CASA(wall='#f3c6d4', ring=1.0), (), None, ono=('TRIIIM!', 820, 820), push=0.08, pcy=1060)
s_wire = s_insert('s_wire', '#5a6070', '#8a93a6', _bell_big(0.0, cut=1.0), 'ARRANQUEI O FIO', '#e3252d', ono=('CRAC', 760, 1500))
s_press = s_insert('s_press', '#e3a33a', '#f7d26a', _press, 'EU MESMO', ono=('DIM-DOM!', 540, 1650))
s_press_osmar = s_insert('s_press_osmar', '#2f3157', '#5a6fb0', _press_osmar, 'POR FORA', '#e3252d', ono=('DIM-DOM!', 540, 1650))
s_marmita = s_insert('s_marmita', '#4f9b7a', '#8fd0a8', lambda i, c, tl, D: marmita(i, c, 540, 1300, 2.6), 'MARMITA')
s_sacola = s_insert('s_sacola', '#c9573a', '#e98a6a', lambda i, c, tl, D: sacola(i, c, 540, 1450, 2.4), 'SACOLA DE MERCADO')
s_caderno = s_insert('s_caderno', '#4a78c9', '#8aa8e0', lambda i, c, tl, D: caderno(i, c, 540, 1150, 2.6), 'ATÉ UM CADERNO')

SB = [
 [(1.0, 'quente', s_open, True), (1.2, 'quente', s_bell_macro, False), (1.2, 'quente', s_street_ring, False), (0.9, 'quente', PIPOC('deslumbrado', bg=CASA_R), True)],   # 0 regra
 [(1.0, 'quente', s_bell_loud, False), (1.2, 'quente', s_esquina, False)],
 [(1.2, 'quente', s_telma, False), (0.9, 'quente', s_telma_bell, False), (0.8, 'quente', s_count(3, 'VIZINHOS', '#c96a8a', '#e78fa8', digits=1), False), (1.2, 'quente', s_soup, False)],
 [(1.2, 'noite', s_dark, False), (0.8, 'noite', s_bell_night, False), (1.3, 'noite', s_geraldo, False), (0.9, 'noite', s_close(JUNINHO, 'starstruck', bg=bg('corredor_escuro', 'noite', 3, 0.3)), True)],
 [(1.5, 'frio', s_busy, False), (1.1, 'frio', s_lesson('BARULHO DE FUNDO.', CREAM, '#5a6070', '#8a93a6', lambda i, c, t: campainha(i, c, 540, 1300, 1.8, t, 1.0)), False), (0.9, 'frio', PIPOC('desconfiado', bg=RUA), True)],
 [(1.2, 'frio', s_osmar_house, False), (1.0, 'frio', s_osmar_window, True), (0.9, 'frio', s_count(6, 'MESES TOCANDO', '#5a6070', '#8a93a6', digits=1), False), (1.4, 'frio', s_headphones, False)],
 [(1.3, 'quente', s_home, False), (1.2, 'quente', s_mae_day, False), (1.2, 'noite', s_mae_night, False), (1.0, 'quente', MAEC('happy', bg=SALA_T, balao='TÁ TUDO BEM!'), True)],
 [(1.2, 'quente', s_our_door, False), (0.9, 'quente', s_count(0, 'TOQUES', '#4f9b7a', '#8fd0a8', digits=1), False), (1.0, 'quente', PIPOC('happy', bg=CASA()), True)],
 [(1.2, 'noite', s_thirsty, False), (0.9, 'noite', s_peek, False), (1.2, 'noite', s_insert('s_bills', '#5a6070', '#8a93a6', _bills, 'CONTAS'), False), (1.2, 'frio', s_kitchen, False), (1.0, 'frio', MAEC('chorando_rio', bg=COZ_N), True)],
 [(1.0, 'noite', PIPOC('worried', bg=COZ_N, talk=True, balao='POR QUE NÃO TOCA?'), True), (0.9, 'noite', s_ask, False)],
 [(1.1, 'drama', MAEC('sad', bg=COZ_N, talk=True, balao='EU ARRANQUEI O FIO.'), True), (1.0, 'drama', s_wire, False), (1.1, 'frio', MAEC('vergonha', bg=COZ_N, talk=True, balao='NÃO QUERIA INCOMODAR.'), True)],
 [(1.2, 'noite', s_bed, False), (0.9, 'noite', PIPOC('worried', bg=QUARTO_N), True), (1.1, 'frio', s_thought, False)],
 [(1.3, 'frio', s_osmar_wire, False), (1.2, 'frio', OSC('sad', bg=CASA(wall=BLUE_H, ring=1.0, tod='noite'), tears=0.4), True),
  (1.3, 'sonho', s_lesson('ESPERANDO ALGUÉM TOCAR POR FORA.', YEL, '#2f3157', '#5a6fb0'), False)],
 [(1.2, 'quente', s_morning, False), (1.2, 'quente', s_press, False), (0.9, 'quente', PIPOC('orgulho', bg=CASA_AZ), True)],
 [(1.4, 'quente', s_door_slow, False), (1.2, 'quente', s_osmar_reveal, False), (1.0, 'quente', OSC('congelado', bg=CASA_AZ_D), True)],
 [(1.0, 'frio', OSC('sad', bg=CASA_AZ_D, talk=True, balao='HÁ DOIS ANOS.'), True), (0.8, 'frio', s_count(2, 'ANOS SEM TOCAR', '#5a6070', '#8a93a6', digits=1), False)],
 [(1.0, 'quente', PIPOC('orgulho', bg=CASA_AZ_D, talk=True, balao='POR ISSO.'), True), (0.9, 'sonho', OSC('chorando_rio', bg=CASA_AZ_D), True)],
 [(1.3, 'quente', s_coffee, False), (1.2, 'sepia', s_photo, False), (1.1, 'quente', OSC('gargalhada', bg=COZ_D), True)],
 [(1.2, 'noite', s_night_home, False), (1.0, 'noite', s_our_ring, False), (0.8, 'drama', PIPOC('shock', bg=CASA_N), True), (1.0, 'noite', s_press_osmar, False), (1.2, 'noite', s_osmar_out, False)],
 [(1.3, 'noite', s_gang, False), (1.0, 'noite', s_pirata, False)],
 [(1.0, 'quente', s_gang_items, False), (0.9, 'quente', s_marmita, False), (0.9, 'quente', s_sacola, False), (1.1, 'quente', s_caderno, False)],
 [(1.0, 'sonho', MAEC('chorando_rio', bg=CASA_N), True), (1.3, 'sonho', s_hug, False)],
 [(1.2, 'quente', s_camera, True), (1.0, 'quente', s_aqui_fora, False),
  (1.0, 'quente', s_lesson('QUEM MAIS PRECISA QUASE NUNCA AVISA.', CREAM, '#5a6070', '#8a93a6', lambda i, c, t: campainha(i, c, 540, 1350, 1.8, t, 0.0, 1.0)), False),
  (1.2, 'quente', s_knock, False)],
 [(1.0, 'noite', s_final_q, False), (1.1, 'noite', s_final_q2, True)],
 [(1.0, 'quente', s_end, True), (0.06, 'quente', loop_end, True)],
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
