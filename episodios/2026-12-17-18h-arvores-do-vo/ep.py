"""Nesta Cidade 1712-18 — 'As árvores do vô'. Storyboard + desenho de cada plano.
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
VO = dict(skin='parda', hair='bald', hair_col='branco', mustache=True, age=0.85, glasses=True, shirt='#e9d8a6', pants='#6a5a4a', blink_seed=21)
DITO = dict(skin='escura', hair='buzz', hair_col='branco', beard=True, age=0.8, shirt='#4aa3a0', pants='#3a5f80', blink_seed=22)
NAIR = dict(skin='clara', hair='bun', hair_col='branco', glasses=True, age=0.8, shirt='#d0577a', dress=True, apron='#f4efe6', blink_seed=23)
KENJI = dict(skin='palida', hair='side', hair_col='grisalho', glasses=True, age=0.7, outfit='macacao', shirt='#5a6fb0', pants='#5a6fb0', blink_seed=24)
MAE = dict(skin='media', hair='bun', hair_col='castanho', shirt='#4aa3a0', pants='#3a3f52', blink_seed=2)
KIDS = [dict(kid=True, skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=30 + i)
        for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                             ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'afro', 'preto', '#f7a541'),
                                             ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d'); GOLD = hexc('#ffd84a'); LEAF = hexc('#5fa85a'); LEAF_D = hexc('#3f7f44')
DRY = hexc('#c9a03a'); BARK = hexc('#7a4f32')
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'; VO_SKIN = '#d49a6a'; VO_SLEEVE = '#e9d8a6'
KCOLS = ['#e3252d', '#ffd84a', '#4a78c9', '#4f9b7a', '#c96a8a', '#f08a3c', '#9a6ae0', '#3fa7b0']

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

# ------------------------------------------------------------------ desenhos próprios
SKY = {'dia': ('#8fd0f0', '#e2f4fa'), 'tarde': ('#f2a26b', '#fbdcae'), 'noite': ('#1b2140', '#33406b'), 'cinza': ('#8a93a6', '#c4c9d2')}

def quintal(img, cam, t, tod='dia', seed=1, house=True):
    c0, c1 = SKY[tod]
    img[:] = vgrad(hexc(c0), hexc(c1))
    rnd = random.Random(seed)
    if tod in ('dia', 'tarde'):
        for k in range(3):
            x = (rnd.uniform(0, 1080) + t * 12) % 1300 - 110; y = rnd.uniform(150, 600)
            for dx, r in ((-50, 50), (0, 70), (55, 48)): circle(img, cam, (x + dx, y), r, hexc('#fbfbf6'))
    wall = '#e8c9a0' if tod != 'noite' else '#6d6577'
    rect(img, cam, -300, 1180, 1380, 1520, hexc(wall), INK, 6)
    for r in range(4):
        y = 1180 + r * 85
        line(img, cam, (-300, y), (1380, y), lerpc(hexc(wall), INK, 0.25), 3)
    ground = '#86b96e' if tod == 'dia' else ('#7ea35f' if tod == 'tarde' else ('#3d4a46' if tod == 'noite' else '#8f9a86'))
    rect(img, cam, -300, 1520, 1380, 2400, hexc(ground), INK, 6)
    for k in range(18):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(1560, 2200)
        line(img, cam, (x, y), (x - 8, y - 24), lerpc(hexc(ground), INK, 0.3), 4)
    if house:
        hc = '#f2d7b0' if tod != 'noite' else '#7a6a70'
        rect(img, cam, -300, 760, 230, 1620, hexc(hc), INK, 7)
        poly(img, cam, [(-330, 770), (-35, 560), (260, 770)], hexc('#c9573a'), INK, 7)
        rect(img, cam, 40, 1180, 190, 1620, hexc('#8a5e3c'), INK, 6)
        rect(img, cam, -200, 900, -20, 1060, hexc('#9fd0e8') if tod != 'noite' else hexc('#ffe39a'), INK, 6)
        if tod == 'noite': soft(img, cam, (-110, 980), 220, hexc('#ffe39a'), 0.5)

LEAVES = None
def _leaf_pts():
    global LEAVES
    if LEAVES is None:
        r = random.Random(3); L = []
        while len(L) < 170:
            u, v = r.uniform(-1, 1), r.uniform(-1, 1)
            if u * u + v * v <= 1: L.append((u, v, r.uniform(0, 6.28), r.random()))
        L.sort(key=lambda p: p[3]); LEAVES = L
    return LEAVES

def mangueira(img, cam, x, base, s=1.0, t=0.0, leaves=1.0, flowers=0.0, dry=0.0, sprout=0.0, glow=0.0):
    """mangueira velha. leaves 0..1 (quantas folhas), dry 0..1 (amarela), flowers 0..1, sprout 0..1 (broto)."""
    cy = base - 640 * s
    if glow > 0: soft(img, cam, (x, cy), 520 * s, GOLD, 0.5 * glow)
    limb(img, cam, (x, base), (x - 10 * s, base - 400 * s), BARK, 78 * s, 7 * s)
    limb(img, cam, (x - 10 * s, base - 360 * s), (x - 190 * s, base - 600 * s), BARK, 38 * s, 6 * s)
    limb(img, cam, (x - 10 * s, base - 380 * s), (x + 200 * s, base - 580 * s), BARK, 36 * s, 6 * s)
    limb(img, cam, (x - 10 * s, base - 400 * s), (x + 10 * s, base - 720 * s), BARK, 30 * s, 6 * s)
    ellipse(img, cam, x, base + 8 * s, 120 * s, 22 * s, lerpc(BARK, INK, 0.4))
    col = lerpc(LEAF, DRY, dry); cold = lerpc(LEAF_D, lerpc(DRY, BARK, 0.4), dry)
    if leaves > 0.45:
        a = (leaves - 0.45) / 0.55
        for dx, dy, r in ((0, -40, 260), (-200, 40, 170), (210, 40, 170), (-90, 120, 160), (110, 110, 160), (0, -210, 170)):
            circle(img, cam, (x + dx * s + 3 * math.sin(t * 1.3 + dx), cy + dy * s), r * s * (0.55 + 0.45 * a), cold if dy > 60 else col, INK, 6 * s)
    n = int(len(_leaf_pts()) * clamp(leaves))
    for (u, v, rot, _) in _leaf_pts()[:n]:
        lx = x + u * 330 * s + 4 * math.sin(t * 2 + rot); ly = cy + v * 240 * s
        ellipse(img, cam, lx, ly, 26 * s, 12 * s, lerpc(col, cold, (v + 1) / 3), rot + 0.15 * math.sin(t * 2 + rot), INK, 2.5 * s)
    nf = int(len(_leaf_pts()) * clamp(flowers) * 0.8)
    for i, (u, v, rot, _) in enumerate(_leaf_pts()[::-1][:nf]):
        fxp = x + u * 320 * s; fyp = cy + v * 230 * s
        circle(img, cam, (fxp, fyp), 15 * s, hexc('#fff3c9') if i % 3 else hexc('#ffd0dc'), INK, 2.5 * s)
        circle(img, cam, (fxp, fyp), 5 * s, YEL)
    if flowers > 0.3: soft(img, cam, (x, cy), 480 * s, hexc('#fff3c9'), 0.3 * flowers)
    if sprout > 0:
        bx, by = x + 60 * s, base - 300 * s
        soft(img, cam, (bx + 30 * s, by - 20 * s), 120 * s, hexc('#b8ff9a'), 0.6 * sprout)
        line(img, cam, (bx, by), (bx + 26 * s * sprout, by - 22 * s * sprout), hexc('#4f9b4a'), 7 * s)
        ellipse(img, cam, bx + 38 * s * sprout, by - 34 * s * sprout, 26 * s * sprout + 1, 13 * s * sprout + 1, hexc('#7fe06a'), -0.7, INK, 3 * s)

def arvore(img, cam, x, base, s=1.0, t=0.0, kind='round', col='#5fa85a', fruit=None, k=1.0):
    """árvore genérica que 'nasce' com k 0..1."""
    if k <= 0.01: return
    s = s * back_out(clamp(k)) if k < 1 else s
    limb(img, cam, (x, base), (x, base - 200 * s), BARK, 40 * s, 5 * s)
    c = hexc(col)
    for j, (dx, dy, r) in enumerate(((0, -290, 120), (-90, -220, 90), (90, -220, 90), (0, -200, 100))):
        circle(img, cam, (x + dx * s + 3 * math.sin(t * 1.5 + j), base + dy * s), r * s, c, INK, 5 * s)
    if fruit:
        rr = random.Random(int(x))
        for j in range(7):
            circle(img, cam, (x + rr.uniform(-150, 150) * s, base + rr.uniform(-360, -170) * s), 16 * s, hexc(fruit), INK, 3 * s)

def pipa(img, cam, x, y, s=1.0, col='#e3252d', rot=0.0, t=0.0, torta=0.0, tail=True, col2='#ffd84a', line_to=None):
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda dx, dy: (x + dx * cs - dy * sn, y + dx * sn + dy * cs)
    top, rt, bot, lf = P(0 + 30 * torta, -120 * s), P(95 * s, -10 * s + 40 * torta * s), P(-20 * torta, 130 * s), P(-95 * s, -10 * s - 30 * torta * s)
    if line_to: line(img, cam, P(0, 20 * s), line_to, hexc('#f4efe6'), 2.5)
    if tail:
        pts = [bot]
        for k in range(1, 9):
            pts.append((bot[0] + 22 * s * math.sin(t * 5 + k * 0.8), bot[1] + k * 34 * s))
        polyline(img, cam, pts, INK, 3 * s)
        for k in (2, 4, 6, 8):
            px, py = pts[k]
            poly(img, cam, [(px - 16 * s, py - 9 * s), (px + 16 * s, py + 9 * s), (px + 16 * s, py - 9 * s), (px - 16 * s, py + 9 * s)], hexc(col2), INK, 2 * s)
    poly(img, cam, [top, rt, bot, lf], hexc(col), INK, 5 * s)
    poly(img, cam, [top, rt, P(0, -10 * s)], lerpc(hexc(col), CREAM, 0.35))
    line(img, cam, top, bot, hexc('#8a5e3c'), 5 * s); line(img, cam, lf, rt, hexc('#8a5e3c'), 5 * s)

def bike(img, cam, x, y, s, t, spin=0.0):
    for sx in (-1, 1): wheel(img, cam, x + sx * 150 * s, y, 95 * s, spin * sx + t * 0)
    fr = hexc('#e3252d')
    for a, b in (((-150, 0), (-30, -130)), ((-30, -130), (120, -130)), ((120, -130), (150, 0)), ((-150, 0), (0, 0)), ((0, 0), (-30, -130)), ((0, 0), (120, -130))):
        line(img, cam, (x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s), fr, 12 * s)
    line(img, cam, (x + 120 * s, y - 130 * s), (x + 110 * s, y - 200 * s), INK, 10 * s)
    line(img, cam, (x + 80 * s, y - 205 * s), (x + 150 * s, y - 200 * s), INK, 12 * s)
    ellipse(img, cam, x - 40 * s, y - 150 * s, 45 * s, 14 * s, INK)

def cadeira_rodas(img, cam, x, y, s, ang=0.0):
    rect(img, cam, x - 90 * s, y - 330 * s, x - 60 * s, y - 120 * s, hexc('#5a6070'), INK, 4 * s)
    rect(img, cam, x - 90 * s, y - 150 * s, x + 90 * s, y - 120 * s, hexc('#3a5f80'), INK, 4 * s)
    wheel(img, cam, x - 30 * s, y - 70 * s, 110 * s, ang, hexc('#2c2a2a'), hexc('#c9c6c1'))
    circle(img, cam, (x + 90 * s, y - 20 * s), 22 * s, hexc('#2c2a2a'), INK, 3 * s)

def phone_screen(img, cam, x, y, s, mode='play', t=0.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 170, y - 330, x + 170, y + 330, 40, INK, INK, 0)
    rrect(img, c, x - 152, y - 310, x + 152, y + 310, 30, hexc('#1f2333'), None, 0)
    if mode == 'play':
        for i, lab in enumerate(('COMO FAZER PIPA', 'COMO NADAR', 'PÃO DE QUEIJO')):
            yy = y - 210 + i * 200
            rrect(img, c, x - 130, yy - 70, x + 130, yy + 60, 16, hexc(['#4a78c9', '#3fa7b0', '#f7a541'][i]))
            poly(img, c, [(x - 22, yy - 35), (x - 22, yy + 25), (x + 30, yy - 5)], CREAM)
            text(img, lab, *c.p(x, yy + 85), 'black', 24, CREAM, 0, scale=c.z)
    elif mode == 'call':
        rrect(img, c, x - 152, y - 310, x + 152, y + 310, 30, hexc('#7a2b2b'), None, 0)
        circle(img, c, (x, y - 120), 70, hexc('#c9c6c1'), CREAM, 4)
        text(img, 'HOSPITAL', *c.p(x, y + 10), 'black', 44, CREAM, 0, scale=c.z)
        text(img, 'chamando...', *c.p(x, y + 60), 'semi', 28, CREAM, 0, scale=c.z)

def papel_seda(img, cam, x, y, s, col, rot=0.0, t=0.0):
    w = 1 + 0.08 * math.sin(t * 4 + x)
    pts = [(-80, -100), (80, -95), (85, 100), (-75, 105)]
    cs, sn = math.cos(rot), math.sin(rot)
    poly(img, cam, [(x + (px * w * cs - py * sn) * s, y + (px * w * sn + py * cs) * s) for px, py in pts], hexc(col), INK, 4 * s)

def caderno_pipas(img, cam, x, y, s=1.0, t=0.0, k=1.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 430, y - 330, x + 430, y + 330, 18, hexc('#2f5a8a'), INK, 8)
    for sx in (-1, 1):
        rect(img, c, x + (0 if sx > 0 else -410), y - 310, x + (410 if sx > 0 else 0), y + 310, hexc('#f4ecd8'), INK, 4)
    for r in range(9): line(img, c, (x - 400, y - 250 + r * 64), (x + 400, y - 250 + r * 64), hexc('#b9c8dc'), 2)
    line(img, c, (x, y - 310), (x, y + 310), INK, 6)
    pipa(img, c, x - 210, y - 20, 1.2 * clamp(k / 0.3) + 0.01, '#e3252d', 0.1, t, tail=False)
    if k > 0.3: text(img, '60 cm', *c.p(x - 210, y + 230), 'black', 46, hexc('#2f3157'), 0, scale=c.z)
    if k > 0.3: line(img, c, (x - 320, y + 180), (x - 100, y + 180), hexc('#2f3157'), 4)
    for i, w in enumerate(('VENTO TERRAL', 'VENTO NORDESTE', 'VENTO DE AGOSTO')):
        if k > 0.45 + i * 0.15: text(img, w, *c.p(x + 210, y - 170 + i * 150), 'black', 40, hexc('#2f3157'), 0, scale=c.z)
    if k > 0.9:
        for j in range(3): line(img, c, (x + 80 + j * 60, y + 260), (x + 120 + j * 60, y + 230), hexc('#2f3157'), 4)

def sky_kites(img, cam, t, n=26, tod='tarde', city=True, seed=5, k=1.0):
    c0, c1 = SKY[tod]; img[:] = vgrad(hexc(c0), hexc(c1))
    if city:
        rr = random.Random(seed)
        for i in range(14):
            x0 = i * 85 - 40; hh = rr.uniform(160, 420)
            rect(img, cam, x0, 1900 - hh, x0 + 80, 2100, lerpc(hexc('#6b5a7a'), hexc('#a98aa0'), rr.random()), INK, 4)
            for j in range(int(hh / 70)): rect(img, cam, x0 + 18, 1900 - hh + 30 + j * 70, x0 + 40, 1900 - hh + 55 + j * 70, hexc('#ffe39a'))
    rr = random.Random(seed + 1)
    m = int(n * clamp(k))
    for i in range(m):
        x = rr.uniform(60, 1020); y = rr.uniform(160, 1350); s = rr.uniform(0.35, 0.75)
        x += 18 * math.sin(t * 1.4 + i); y += 10 * math.cos(t * 1.1 + i * 2)
        pipa(img, cam, x, y, s, KCOLS[i % len(KCOLS)], 0.25 * math.sin(t * 1.7 + i), t + i, col2=KCOLS[(i + 3) % len(KCOLS)], line_to=(x + rr.uniform(-200, 200), 2000))

def pao_queijo(img, cam, x, y, s=1.0):
    ellipse(img, cam, x, y + 20 * s, 300 * s, 60 * s, hexc('#9aa1ad'), 0, INK, 6 * s)
    rr = random.Random(4)
    for i in range(9):
        px = x + (i % 3 - 1) * 150 * s; py = y - 10 * s - (i // 3) * 40 * s
        circle(img, cam, (px + rr.uniform(-10, 10), py), 48 * s, hexc('#f2c46b'), INK, 4 * s)
        circle(img, cam, (px - 14 * s, py - 14 * s), 12 * s, hexc('#fbe3a8'))

# ------------------------------------------------------------------ planos
def YARD(tod='dia', leaves=1.0, dry=0.0, house=True, dark=0.0, flowers=0.0, sprout=0.0):
    def f(i, c, t):
        quintal(i, c, t, tod, 1, house); mangueira(i, c, 700, 1620, 1.0, t, leaves, flowers, dry, sprout); darken(i, dark)
    return f

def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande (~42%) + a regra visível (vô ensinando e árvore brotando atrás)."""
    def b(i, c, t):
        quintal(i, c, t, 'dia', 1, False)
        arvore(i, c, 860, 1560, 1.15, t, 'round', '#5fa85a', '#f2c46b')
        arvore(i, c, 230, 1520, 0.8, t, 'round', '#6fbf5f')
    LC.close(img, tl, 'pipo', 'shock', 0.42, 400, 840, bg=b, push=0.04, D=D + 1)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 800, 1150, 'AVÔ ENSINOU = ÁRVORE', 1.0, '#3f7f44', 0.75)

def s_teach(img, tl, D, gt):
    cam = drift(tl, D, 50)
    quintal(img, cam, tl, 'dia', 2, True)
    chibi(img, cam, 470, 1760, 1.2, tl, **dict(VO, expr='happy', pose='point', talk=True))
    chibi(img, cam, 780, 1800, 0.9, tl, **dict(KIDS[0], expr='starstruck', pose='idle'))
    fx3.label_pop(img, ID, 540, 330, 'ENSINOU!', pop_k(tl, 0.1), '#c96a2a')

def s_grow(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1300)
    quintal(img, cam, tl, 'dia', 2, False)
    k = clamp((tl - 0.15) / 0.5)
    fx2.poof(img, cam, 540, 1560, tl - 0.1, 1.4)
    arvore(img, cam, 540, 1600, 1.6, tl, 'round', '#5fa85a', k=k)
    if tl > 0.2: fx.ono(img, ID, 820, 700, 'PLIM!', tl - 0.2, 0.9, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'NASCE UMA ÁRVORE', pop_k(tl, 0.35), '#3f7f44')

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle', look=(0, 0), cx=540):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, cx, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 62, shout=shout, col=YEL if shout else CREAM)
    f.__qualname__ = 's_close_' + (char if isinstance(char, str) else 'x') + '_' + expr
    return f

RIO = lambda i, c, t: (SETS['rio_ponte'](i, c, t, 'dia', 3))
def s_dito(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['rio_ponte'](img, cam, tl, 'dia', 3)
    rect(img, cam, -100, 1500, 1200, 2100, hexc('#5aa9d6'))
    for k in range(8):
        y = 1540 + k * 60
        polyline(img, cam, [(x, y + 10 * math.sin(x / 60 + tl * 4 + k)) for x in range(-100, 1200, 40)], hexc('#9fd6f0'), 5)
    chibi(img, cam, 540, 1830, 1.15, tl, **dict(DITO, expr='happy', pose='arms_up'))
    for i in range(3):
        x = 220 + i * 320 if i != 1 else 860
        chibi(img, cam, [200, 860, 340][i], 1900, 0.75, tl + i, **dict(KIDS[i + 1], expr='laugh', pose='cheer'))
    rect(img, cam, -100, 1680, 1200, 2100, hexc('#5aa9d6'))
    for k in range(4):
        y = 1700 + k * 70
        polyline(img, cam, [(x, y + 10 * math.sin(x / 60 + tl * 4 + k)) for x in range(-100, 1200, 40)], hexc('#9fd6f0'), 5)
    if tl > 0.3: fx.ono(img, ID, 820, 1300, 'SPLASH!', tl - 0.3, 0.8, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'VÔ DITO', pop_k(tl), '#2f6f9a')

def s_count(n, lab, c1, c2, draw=None, digits=3):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        if draw: draw(img, C(), tl)
        v = int(n * ease_out(clamp(tl / (D * 0.7))))
        fx3.flip_counter(img, ID, 540, 620, v, tl, 1, digits, 1.2, lab)
    f.__qualname__ = 's_count'
    return f

def s_forest(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1300)
    quintal(img, cam, tl, 'dia', 3, True)
    rr = random.Random(9)
    pts = sorted([(rr.uniform(150, 1050), rr.uniform(1480, 1700)) for _ in range(11)], key=lambda p: p[1])
    for i, (x, y) in enumerate(pts):
        arvore(img, cam, x, y, rr.uniform(0.7, 1.05), tl, 'round', ['#5fa85a', '#4f9b4a', '#6fbf5f'][i % 3], k=clamp((tl - i * 0.05) / 0.3))
    chibi(img, cam, 540, 1900, 0.9, tl, **dict(DITO, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'UMA FLORESTA', pop_k(tl, 0.4), '#3f7f44')

def s_nair(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['cozinha'](img, cam, tl, 'dia', 4)
    a = chibi(img, cam, 540, 1800, 1.3, tl, **dict(NAIR, expr='happy', pose='hold'))
    pao_queijo(img, cam, 540, 1420, 0.8)
    for k in range(3): fx.sparkle(img, cam, 400 + k * 140, 1330 + 10 * math.sin(tl * 5 + k), 20, CREAM)
    fx3.label_pop(img, ID, 540, 330, 'VÓ NAIR', pop_k(tl), '#d0577a')

def s_three_gen(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    cam = C()
    GENS = [dict(skin='clara', hair='long', hair_col='castanho', shirt='#4a78c9', pants='#3a3f52', dress=True, age=0.4, blink_seed=40),
            dict(skin='clara', hair='wavy', hair_col='loiro', shirt='#4f9b7a', pants='#3a3f52', blink_seed=41),
            dict(KIDS[2])]
    for i, g in enumerate(GENS):
        k = tl - i * D * 0.22
        if k > 0: chibi(img, cam, 220 + i * 320, 1750, [1.15, 1.0, 0.8][i], tl + i, **dict(g, expr='happy', pose='cheer' if i == 2 else 'hold'))
    n = min(3, int(tl / (D * 0.22)) + 1)
    fx3.flip_counter(img, ID, 540, 520, n, tl, 1, 1, 1.0, 'GERAÇÕES')

def s_roof(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    img[:] = vgrad(hexc('#8fd0f0'), hexc('#e2f4fa'))
    rect(img, cam, 200, 1050, 880, 1750, hexc('#f2d7b0'), INK, 7)
    poly(img, cam, [(150, 1060), (540, 820), (930, 1060)], hexc('#c9573a'), INK, 7)
    for i, (x, b, s) in enumerate(((330, 950, 0.55), (560, 830, 0.6), (760, 960, 0.5), (170, 1500, 0.8), (930, 1520, 0.85))):
        arvore(img, cam, x, b, s, tl, 'round', '#6fbf5f', '#f0d060', k=clamp((tl - i * 0.08) / 0.3))
    rect(img, cam, -100, 1750, 1200, 2100, hexc('#86b96e'), INK, 6)
    yy = 900 + 900 * clamp((tl - 0.5) / 0.5)
    if tl > 0.5: circle(img, cam, (700, yy), 24, hexc('#f0d060'), INK, 4)
    if tl > 0.95: fx.ono(img, ID, 760, 1700, 'TOC!', tl - 0.95, 0.8, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'ATÉ NO TELHADO', pop_k(tl, 0.2), '#3f7f44')

def s_kenji(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    img[:] = vgrad(hexc('#5b5f6e'), hexc('#8a8f9e'))
    rect(img, cam, -100, 1600, 1200, 2100, hexc('#6a6f7e'), INK, 6)
    for k in range(5): rect(img, cam, 80 + k * 200, 700, 200 + k * 200, 760, hexc('#9aa1ad'), INK, 4)
    bike(img, cam, 680, 1720, 1.1, tl, tl * 8)
    chibi(img, cam, 330, 1820, 1.2, tl, **dict(KENJI, expr='happy', pose='hold'))
    if tl > 0.4: fx.ono(img, ID, 800, 1250, 'TRIM TRIM!', tl - 0.4, 0.8, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'SEU KENJI', pop_k(tl), '#5a6fb0')

def s_wheel(img, tl, D, gt):
    fx.sunburst(img, tl, '#5a6fb0', '#8a9bd0')
    cam = push_in(tl, D, 0.08)
    wheel(img, cam, 540, 960, 330, tl * 9, hexc('#2c2a2a'), hexc('#c9c6c1'))
    fx3.hand_insert(img, cam, tl, 'right', (760, 760), None, '#fbe3d0', '#5a6fb0', 1.0)
    for k in range(4): fx.sparkle(img, cam, 300 + k * 160, 600 + 40 * math.sin(tl * 5 + k), 24, CREAM)

def s_ipe(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1200)
    img[:] = vgrad(hexc('#8fd0f0'), hexc('#e2f4fa'))
    rect(img, cam, 120, 900, 960, 1750, hexc('#9aa1ad'), INK, 7)
    rect(img, cam, 220, 1100, 860, 1750, hexc('#5b5f6e'), INK, 5)
    k = ease_out(clamp((tl - 0.1) / 0.6))
    limb(img, cam, (540, 1750), (540, 1750 - 700 * k), BARK, 50, 6)
    rr = random.Random(2)
    for j in range(16):
        dx, dy = rr.uniform(-260, 260), rr.uniform(-180, 140)
        circle(img, cam, (540 + dx * k, 1750 - 760 * k + dy * k), (60 + rr.uniform(0, 40)) * k + 1, hexc(['#9a6ae0', '#b78be8', '#7d4fc4'][j % 3]), INK, 4)
    if tl > 0.4: fx.ono(img, ID, 820, 760, 'CRAC!', tl - 0.4, 0.8, col=YEL)
    fx.leaves(img, ID, tl, 18, 4, '#b78be8')
    bike(img, cam, 800, 1720, 0.6, tl)
    fx3.label_pop(img, ID, 540, 330, 'IPÊ ROXO NA GARAGEM', pop_k(tl, 0.3), '#7d4fc4')

def s_ze(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    quintal(img, cam, tl, 'tarde', 1, True)
    mangueira(img, cam, 700, 1620, 1.0, tl, 1.0)
    chibi(img, cam, 520, 1800, 1.1, tl, **dict(VO, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'MEU VÔ ZÉ', pop_k(tl), '#c96a2a')

def s_one_tree(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1100)
    quintal(img, cam, tl, 'tarde', 1, False)
    mangueira(img, cam, 540, 1700, 1.2, tl, 1.0)
    fx3.flip_counter(img, ID, 540, 300, 1, tl, 1, 1, 1.0, 'ÁRVORE SÓ')

def s_alone(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['sala'](img, cam, tl, 'noite', 3); darken(img, 0.3)
    chibi(img, cam, 540, 1780, 1.3, tl, **dict(VO, expr='sad', pose='sit'))
    soft(img, cam, (540, 1300), 420, hexc('#ffe39a'), 0.25)
    fx3.label_pop(img, ID, 540, 330, 'SOZINHO', pop_k(tl, 0.2), '#2f3157')

def s_no_calls(img, tl, D, gt):
    fx.sunburst(img, tl, '#2a3a63', '#3a4f80', 14)
    cam = push_in(tl, D, 0.07)
    smartphone(img, cam, 540, 960, 1.6, tl, 'idle', 1.0)
    fx3.label_pop(img, ID, 540, 330, 'NINGUÉM PEDE', pop_k(tl, 0.2), '#2f3157')

def s_video(img, tl, D, gt):
    fx.sunburst(img, tl, '#4a78c9', '#6f9ae0')
    cam = push_in(tl, D, 0.06)
    phone_screen(img, cam, 540, 1000, 1.25, 'play', tl)
    fx3.label_pop(img, ID, 540, 270, 'TEM VÍDEO PRA TUDO', pop_k(tl, 0.1), '#e3252d')

def s_vo_kite(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    quintal(img, cam, tl, 'dia', 1, True); mangueira(img, cam, 820, 1560, 0.85, tl, 1.0)
    a = chibi(img, cam, 400, 1800, 1.2, tl, **dict(VO, expr='happy', pose='hold', talk=True))
    hx, hy = a['hands'][1]
    pipa(img, cam, hx + 60, hy - 80, 0.9, '#e3252d', 0.2, tl)
    pipo(img, cam, 830, 1860, 0.9, tl, expr='neutral', pose='phone')
    F4.balao(img, ID, 400, 620, 'QUER APRENDER?', tl - 0.1, (0, 1), 58)

def s_store(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['loja_dentro'](img, cam, tl, 'dia', 3)
    for i in range(6):
        pipa(img, cam, 200 + (i % 3) * 340, 650 + (i // 3) * 420, 0.75, KCOLS[i], 0, tl, tail=False)
    fx2.price_tag(img, cam, 760, 1400, 'R$ 5', 1.0, 0.12)
    fx3.label_pop(img, ID, 540, 300, 'JÁ VEM PRONTA', pop_k(tl), '#e3252d')

def s_leaf(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    quintal(img, cam, tl, 'tarde', 1, False)
    mangueira(img, cam, 540, 1900, 1.3, tl, 0.92)
    q = clamp(tl / D)
    lx = 640 + 120 * math.sin(tl * 3); ly = 800 + 900 * q
    ellipse(img, cam, lx, ly, 44, 20, LEAF, tl * 2.5, INK, 4)
    fx3.label_pop(img, ID, 540, 300, '-1 FOLHA', pop_k(tl, 0.25), '#e3252d')

EXC = ['TENHO PROVA', 'TÔ CANSADO', 'DEPOIS, VÔ', 'TEM JOGO']
def s_sundays(img, tl, D, gt):
    q = clamp(tl / D); n = min(3, int(q * 4))
    img[:] = hexc(['#f2b880', '#9fc3d8', '#c9a0d8', '#a8d8a0'][n])
    cam = C()
    rrect(img, cam, 290, 420, 790, 900, 30, CREAM, INK, 9)
    rect(img, cam, 290, 420, 790, 540, RED_, INK, 9)
    text(img, 'DOMINGO', 540, 480, 'black', 70, CREAM, 0)
    text(img, str(6 + 7 * n), 540, 730, 'black', 200, INK, 0, scale=back_out(clamp((tl - n * D / 4) / 0.15)) + 0.01)
    pipo(img, cam, 540, 1880, 1.1, tl, expr='smug', pose='shrug', talk=True)
    F4.balao(img, ID, 540, 1080, EXC[n], (tl - n * D / 4) - 0.05, (0, 1), 64)

def s_drying(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1150)
    q = clamp(tl / D)
    quintal(img, cam, tl, 'tarde', 1, True)
    mangueira(img, cam, 640, 1640, 1.05, tl, 0.85 - 0.45 * q, dry=0.2 + 0.5 * q)
    fx.leaves(img, ID, tl, 14, 7, '#c9a03a')
    fx3.label_pop(img, ID, 540, 330, 'SECANDO', pop_k(tl, 0.2), '#a8742a')

def s_mom_door(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['sala'](img, cam, tl, 'noite', 3); darken(img, 0.2)
    a = chibi(img, cam, 480, 1800, 1.3, tl, **dict(MAE, expr='cry', pose='phone'))
    pipo(img, cam, 840, 1860, 0.9, tl, expr='worried', pose='idle')
    fx3.label_pop(img, ID, 540, 330, 'UM DIA', pop_k(tl), '#2f3157')

def s_call(img, tl, D, gt):
    fx.sunburst(img, tl, '#7a2b2b', '#a84040', 14)
    cam = push_in(tl, D, 0.06)
    phone_screen(img, cam, 540, 980, 1.25, 'call', tl)
    if (tl * 3) % 1 < 0.5: fx.ono(img, ID, 820, 420, 'TRRRIM', 0.3, 0.8, col=CREAM)

def s_hospital(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['hospital'](img, cam, tl, 'noite', 11); darken(img, 0.2)
    fl = 0.3 + 0.3 * abs(math.sin(tl * 6))
    soft(img, ID, (540, 400), 300, RED_, fl)
    fx3.label_pop(img, ID, 540, 330, 'HOSPITAL', pop_k(tl, 0.15), '#e3252d')

def s_run(img, tl, D, gt):
    cam = drift(tl, D, 80)
    SETS['rua'](img, cam, tl, 'tarde', 7)
    x = lerp(150, 900, clamp(tl / D))
    pipo(img, cam, x, 1800, 1.1, tl, expr='worried', pose='run')
    fx3.label_pop(img, ID, 540, 330, 'CORRI', pop_k(tl), '#c96a2a')

def s_bare(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    quintal(img, cam, tl, 'cinza', 1, True)
    mangueira(img, cam, 640, 1640, 1.1, tl, 0.08, dry=0.85)
    fx.leaves(img, ID, tl * 0.6, 5, 7, '#c9a03a')
    fx3.label_pop(img, ID, 540, 330, 'QUASE SEM FOLHAS', pop_k(tl, 0.3), '#5a6070')

def s_drawer(img, tl, D, gt):
    fx.sunburst(img, tl, '#8a5e3c', '#a8784e', 14)
    cam = push_in(tl, D, 0.07)
    rect(img, cam, 120, 1050, 960, 1700, hexc('#8a5e3c'), INK, 9)
    o = 250 * ease_out(clamp(tl / 0.4))
    rect(img, cam, 160, 1100 + o, 920, 1380 + o, hexc('#a8784e'), INK, 8)
    rrect(img, cam, 440, 1200 + o, 640, 1250 + o, 12, hexc('#c9c6c1'), INK, 5)
    rrect(img, cam, 300, 1000 + o * 0.6 - 60, 780, 1180 + o * 0.6 - 60, 14, hexc('#2f5a8a'), INK, 7) if tl > 0.3 else None
    if tl > 0.3: text(img, 'PIPAS', *cam.p(540, 1030 + o * 0.6), 'black', 70, YEL, 6, INK, scale=cam.z)
    fx3.hand_insert(img, cam, tl - 0.4, 'right', (700, 1000), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)
    fx3.label_pop(img, ID, 540, 330, 'NA GAVETA', pop_k(tl), '#8a5e3c')

def s_notebook(img, tl, D, gt):
    fx.sunburst(img, tl, '#f2b880', '#f8d7a8')
    cam = push_in(tl, D, 0.06)
    caderno_pipas(img, cam, 540, 960, 1.15, tl, clamp(tl / (D * 0.85)))

def s_porch(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['varanda_rede'](img, cam, tl, 'tarde', 13)
    pipo(img, cam, 540, 1840, 1.15, tl, expr='determined', pose='sit')
    for i in range(3): papel_seda(img, cam, 260 + i * 60, 1880 - i * 10, 0.7, KCOLS[i], 0.2 * i, tl)
    line(img, cam, (720, 1890), (960, 1840), hexc('#c9a26a'), 12); line(img, cam, (740, 1860), (950, 1900), hexc('#c9a26a'), 12)
    fx3.label_pop(img, ID, 540, 330, 'SOZINHO', pop_k(tl), '#c96a2a')

def s_fail(kind):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, '#e3252d', '#f07070') if kind != 'torto' else fx.sunburst(img, tl, '#9a6ae0', '#c0a0f0')
        cam = push_in(tl, D, 0.06)
        if kind == 'vareta':
            q = clamp(tl / 0.3)
            line(img, cam, (200, 1000), (520, 960 + 60 * q), hexc('#c9a26a'), 26)
            line(img, cam, (560, 960 + 60 * q), (880, 1000), hexc('#c9a26a'), 26)
            txt = 'CREC!'
        elif kind == 'papel':
            q = clamp(tl / 0.3)
            papel_seda(img, cam, 420 - 60 * q, 960, 2.2, '#e3252d', -0.2 * q, tl)
            papel_seda(img, cam, 660 + 60 * q, 960, 2.2, '#e3252d', 0.2 * q, tl)
            txt = 'RASGOU!'
        else:
            pipa(img, cam, 540, 900, 2.4, '#ffd84a', 0.35, tl, torta=1.0, col2='#e3252d')
            txt = 'TORTO'
        fx.ono(img, ID, 540, 420, txt, tl, 1.1, col=YEL)
        fx3.hand_insert(img, cam, tl, 'left', (300, 1300), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)
    f.__qualname__ = 's_fail_' + kind
    return f

def s_lift(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    quintal(img, cam, tl, 'tarde', 1, True); mangueira(img, cam, 860, 1560, 0.8, tl, 0.08, dry=0.85)
    a = pipo(img, cam, 450, 1840, 1.15, tl, expr='determined', pose='arms_up')
    y = lerp(1100, 600, ease_out(clamp(tl / D)))
    pipa(img, cam, 460, y, 1.0, '#ffd84a', 0.3, tl, torta=1.0, col2='#e3252d')
    for k in range(4): line(img, ID, (80 + k * 30, 500 + k * 120), (330 + k * 30, 470 + k * 120), CREAM, 5)
    fx.ono(img, ID, 820, 600, 'FUUU', tl, 0.8, col=CREAM)

def s_sprout(img, tl, D, gt):
    cam = push_in(tl, D, 0.1, 600, 1000)
    img[:] = vgrad(hexc('#c4c9d2'), hexc('#e8e2d0'))
    limb(img, cam, (300, 1800), (560, 900), BARK, 160, 9)
    limb(img, cam, (520, 1000), (980, 640), BARK, 90, 8)
    for j in range(8): line(img, cam, (380 + j * 20, 1600 - j * 90), (420 + j * 22, 1560 - j * 90), lerpc(BARK, INK, 0.4), 6)
    k = back_out(clamp((tl - 0.35) / 0.4))
    bx, by = 700, 840
    if tl > 0.3:
        soft(img, cam, (bx + 60, by - 50), 260, hexc('#b8ff9a'), 0.7 * clamp((tl - 0.3) / 0.3))
        line(img, cam, (bx, by), (bx + 50 * k, by - 50 * k), hexc('#4f9b4a'), 14)
        ellipse(img, cam, bx + 80 * k, by - 80 * k, 60 * k + 1, 28 * k + 1, hexc('#7fe06a'), -0.7, INK, 6)
        for j in range(4): fx.sparkle(img, cam, bx + 80 + 140 * math.cos(j * 1.6 + tl * 2), by - 80 + 120 * math.sin(j * 1.6 + tl * 2), 24, CREAM)
    fx3.label_pop(img, ID, 540, 330, 'UM BROTO', pop_k(tl, 0.55), '#3f9b3a')

def s_nail(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc1a1', '#b7e2cc')
    cam = push_in(tl, D, 0.07)
    limb(img, cam, (-100, 1300), (1200, 1200), BARK, 200, 9)
    line(img, cam, (560, 1140), (600, 1080), hexc('#4f9b4a'), 14)
    ellipse(img, cam, 630, 1040, 60, 28, hexc('#7fe06a'), -0.7, INK, 6)
    q = ease_out(clamp(tl / 0.4))
    hx = lerp(1300, 820, q)
    limb(img, cam, (1400, 1500), (hx + 120, 1100), hexc(PIPO_SLEEVE), 160, 8)
    rrect(img, cam, hx - 30, 1010, hx + 160, 1110, 45, hexc(PIPO_SKIN), INK, 7)
    rrect(img, cam, hx - 20, 1025, hx + 45, 1095, 18, hexc('#f8d8c8'), INK, 4)
    fx3.label_pop(img, ID, 540, 330, 'DO TAMANHO DE UMA UNHA', pop_k(tl, 0.3), '#3f9b3a')

def s_lesson(txt, col, c1, c2, draw=None, y=500):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, y, 'black', 110, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=960)
    f.__qualname__ = 's_lesson'
    return f

def _tree_draw(sprout=0.0, flowers=0.0, leaves=0.08, dry=0.85):
    def d(img, cam, tl): mangueira(img, cam, 540, 1880, 0.95, tl, leaves, flowers, dry, sprout, glow=0.4)
    return d

def _kid_learn(img, cam, tl):
    pipo(img, cam, 540, 1880, 1.2, tl, expr='happy', pose='hold')
    pipa(img, cam, 720, 1280, 0.9, '#ffd84a', 0.3, tl, torta=1.0)

def s_next_week(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    text(img, 'NA SEMANA', 540, 760, 'black', 130, CREAM, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001)
    text(img, 'SEGUINTE', 540, 940, 'black', 150, YEL, 14, INK, scale=back_out(clamp((tl - 0.15) / 0.2)) + 0.001)

def s_wheelchair(img, tl, D, gt):
    cam = drift(tl, D, 50)
    quintal(img, cam, tl, 'dia', 1, True); mangueira(img, cam, 860, 1560, 0.8, tl, 0.15, dry=0.6, sprout=1.0)
    x = lerp(300, 520, ease_out(clamp(tl / D)))
    chibi(img, cam, x - 30, 1720, 1.05, tl, **dict(VO, expr='happy', pose='sit'))
    cadeira_rodas(img, cam, x, 1800, 1.05, -tl * 2)
    chibi(img, cam, x - 280, 1820, 1.15, tl, **dict(MAE, expr='happy', pose='walk'))
    fx3.label_pop(img, ID, 540, 330, 'O VÔ VOLTOU', pop_k(tl), '#c96a2a')

def crowd_yard(img, cam, tl, papers=True):
    quintal(img, cam, tl, 'dia', 1, True); mangueira(img, cam, 700, 1500, 0.8, tl, 0.2, dry=0.5, sprout=1.0)
    people = [NAIR, KENJI, DITO] + KIDS
    for i, ch in enumerate(people):
        x = 90 + (i % 5) * 225 + (60 if i >= 5 else 0); y = 1700 + (i // 5) * 170
        a = chibi(img, cam, x, y, 0.85 if i < 3 else 0.7, tl + i, **dict(ch, expr='happy', pose='hold'))
        if papers:
            hx, hy = a['hands'][1]
            papel_seda(img, cam, hx, hy - 30, 0.45, KCOLS[i % len(KCOLS)], 0.2 * math.sin(i), tl)

def s_crowd(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1400)
    crowd_yard(img, cam, tl)
    fx3.label_pop(img, ID, 540, 330, 'O QUINTAL CHEIO', pop_k(tl, 0.1), '#c96a2a')

def s_named(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    quintal(img, cam, tl, 'dia', 4, False)
    chibi(img, cam, 330, 1800, 1.15, tl, **dict(KENJI, expr='happy', pose='wave'))
    chibi(img, cam, 760, 1800, 1.15, tl, **dict(NAIR, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 330, 1050, 'SEU KENJI', pop_k(tl, 0.1), '#5a6fb0', 0.8)
    fx3.label_pop(img, ID, 760, 1050, 'VÓ NAIR', pop_k(tl, 0.4), '#d0577a', 0.8)

def s_papers(img, tl, D, gt):
    fx.sunburst(img, tl, '#f2b880', '#f8d7a8')
    cam = push_in(tl, D, 0.06)
    for i in range(7):
        k = tl - i * 0.12
        if k <= 0: continue
        x = 120 + i * 140; y = 1500 - 80 * (i % 2)
        q = ease_out(clamp(k / 0.3))
        limb(img, cam, (x, 2100), (x, lerp(2100, y + 150, q)), hexc(KCOLS[(i + 2) % 8]), 90, 6)
        papel_seda(img, cam, x, lerp(2100, y, q), 0.9, KCOLS[i % 8], 0.15 * math.sin(i + tl), tl)
    fx3.label_pop(img, ID, 540, 400, 'PAPEL DE SEDA NA MÃO', pop_k(tl, 0.3), '#c96a2a')

def s_teach_wc(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1400)
    quintal(img, cam, tl, 'dia', 1, True); mangueira(img, cam, 860, 1480, 0.75, tl, 0.35, dry=0.3, flowers=0.0, sprout=1.0)
    chibi(img, cam, 510, 1700, 1.05, tl, **dict(VO, expr='happy', pose='point', talk=True))
    cadeira_rodas(img, cam, 540, 1780, 1.05, 0)
    for i in range(4):
        chibi(img, cam, 120 + i * 260 if i < 2 else 560 + i * 130, 1940, 0.72, tl + i, **dict(KIDS[i], expr='happy', pose='hold'))
    pipo(img, cam, 250, 1930, 0.8, tl, expr='happy', pose='hold')
    F4.balao(img, ID, 540, 620, 'DEVAGAR.', tl - D * 0.4, (0, 1), 70)

def s_bloom(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    quintal(img, cam, tl, 'dia', 1, False)
    q = ease_out(clamp(tl / (D * 0.7)))
    mangueira(img, cam, 540, 1800, 1.25, tl, 0.3 + 0.7 * q, q, 0.0, 1.0, glow=q)
    if tl > 0.3: fx.ono(img, ID, 820, 560, 'FLORIU!', tl - 0.3, 0.9, col=YEL)
    fx.confetti(img, ID, tl, q, 30)

def s_sky(img, tl, D, gt):
    cam = drift(tl, D, 40)
    sky_kites(img, cam, tl, 34, 'tarde', True, 5, clamp(tl / (D * 0.6)) * 0.85 + 0.15)
    fx3.label_pop(img, ID, 540, 330, 'O CÉU CHEIO DE PIPA', pop_k(tl, 0.2), '#c96a2a')

def s_camera(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'neutral', 0.42, 540, 840, bg=lambda i, c, t: (sky_kites(i, c, t, 20), fx.blur(i, 9)), talk=True, push=0.06, D=D)

def s_aqui_fora(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['cidade'](img, cam, tl, 'dia', 5)
    fx3.label_pop(img, ID, 540, 330, 'AQUI FORA', pop_k(tl), '#2f3157')
    text(img, 'NÃO NASCE ÁRVORE.', 540, 620, 'black', 90, CREAM, 12, INK, scale=back_out(clamp((tl - 0.3) / 0.2)) + 0.001)

def _vo_pipo(img, cam, tl):
    chibi(img, cam, 380, 1860, 1.2, tl, **dict(VO, expr='happy', pose='point', talk=True))
    pipo(img, cam, 760, 1880, 1.0, tl, expr='starstruck', pose='sit')

def _vo_ask(img, cam, tl):
    chibi(img, cam, 540, 1860, 1.3, tl, **dict(VO, expr='happy', pose='think'))
    fx.emoji(img, cam, 800, 1150, '?', 1.0, tl)

def s_final_q(img, tl, D, gt):
    s_sky(img, tl + 3.0, D + 3.0, gt)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? O QUE O SEU AVÔ OU A SUA AVÓ SABE FAZER QUE VOCÊ NUNCA PEDIU PRA APRENDER?', clamp(tl / 0.25) * 0.9 + 0.1)

def s_final_q2(img, tl, D, gt):
    LC.close(img, tl, VO, 'orgulho', 0.42, 540, 1000, bg=lambda i, c, t: (quintal(i, c, t, 'dia', 1, False), mangueira(i, c, 760, 1700, 1.0, t, 1.0, 1.0)), push=0.05, D=D)
    fx.question_box(img, C(), 540, 520, 'E VOCÊ? O QUE O SEU AVÔ OU A SUA AVÓ SABE FAZER QUE VOCÊ NUNCA PEDIU PRA APRENDER?', 1.0)

def s_end(img, tl, D, gt):
    def b(i, c, t):
        quintal(i, c, t, 'dia', 1, False)
        arvore(i, c, 860, 1560, 1.15, t, 'round', '#5fa85a', '#f2c46b')
        arvore(i, c, 230, 1520, 0.8, t, 'round', '#6fbf5f')
    LC.close(img, tl, 'pipo', 'happy', 0.42, 400, 840, bg=b, push=0.04, D=D + 1, talk=True)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
VOC = lambda expr, **kw: s_close(VO, expr, **kw)
Y_D = YARD('dia'); Y_T = YARD('tarde'); Y_SECA = YARD('tarde', 0.4, 0.5); Y_NUA = YARD('cinza', 0.08, 0.85)
Y_BROTO = YARD('tarde', 0.08, 0.85, sprout=1.0); Y_FLOR = YARD('dia', 1.0, 0.0, flowers=1.0, sprout=1.0)
SALA_N = bg('sala', 'noite', 3, 0.2)
HOSP = bg('hospital', 'noite', 11, 0.3)
VARANDA = bg('varanda_rede', 'tarde', 13)
SKYB = lambda i, c, t: sky_kites(i, c, t, 30)

SB = [
 [(1.0, 'quente', s_open, True), (1.2, 'quente', s_teach, False), (1.1, 'quente', s_grow, False), (0.8, 'quente', PIPOC('deslumbrado', bg=Y_D), True)],        # 0 regra
 [(1.3, 'quente', s_dito, False), (0.9, 'quente', s_count(87, 'APRENDERAM A NADAR', '#3fa7b0', '#7cc8c4', digits=2), False), (1.2, 'quente', s_forest, False), (0.8, 'quente', s_close(DITO, 'orgulho', bg=RIO), True)],
 [(1.2, 'quente', s_nair, False), (1.0, 'quente', s_three_gen, False), (1.3, 'quente', s_roof, False), (0.8, 'quente', s_close(NAIR, 'happy', bg=bg('cozinha', 'dia', 4)), True)],
 [(1.2, 'quente', s_kenji, False), (0.8, 'quente', s_wheel, False), (1.3, 'quente', s_ipe, False), (0.8, 'quente', s_close(KENJI, 'deslumbrado', bg=bg('cidade', 'dia', 5)), True)],
 [(1.2, 'quente', s_ze, False), (0.9, 'quente', s_one_tree, False), (1.0, 'quente', VOC('happy', bg=Y_T), True)],
 [(1.3, 'frio', s_alone, False), (1.0, 'frio', s_no_calls, False), (1.0, 'frio', s_video, False), (1.1, 'frio', VOC('sad', bg=SALA_N), True)],
 [(1.2, 'quente', s_vo_kite, False), (1.0, 'quente', VOC('happy', bg=Y_D, talk=True, balao='A PIPA DO PIPO!'), True)],
 [(1.1, 'quente', PIPOC('desconfiado', bg=Y_D, talk=True, balao='JÁ VEM PRONTA NA LOJA.'), True), (0.9, 'quente', s_store, False)],
 [(1.0, 'quente', VOC('laugh', bg=Y_T), True), (1.3, 'frio', s_leaf, False)],
 [(1.5, 'quente', s_sundays, False), (1.2, 'frio', s_drying, False), (0.8, 'frio', PIPOC('viciado', bg=bg('quarto', 'noite', 2, 0.3)), True)],
 [(1.2, 'drama', s_mom_door, False), (0.8, 'drama', s_close(MAE, 'chorando_rio', bg=SALA_N), True), (0.9, 'drama', s_call, False), (1.0, 'drama', s_hospital, False), (0.8, 'drama', PIPOC('panico', bg=SALA_N), True)],
 [(1.0, 'frio', s_run, False), (1.6, 'frio', s_bare, False), (1.0, 'frio', PIPOC('sad', bg=Y_NUA, tears=0.6), True)],
 [(1.1, 'quente', s_drawer, False), (1.8, 'quente', s_notebook, False), (0.9, 'quente', PIPOC('deslumbrado', bg=bg('sala', 'tarde', 3)), True)],
 [(1.4, 'quente', s_porch, False), (0.75, 'quente', s_fail('vareta'), False), (0.75, 'quente', s_fail('papel'), False), (0.75, 'quente', s_fail('torto'), False), (0.9, 'quente', PIPOC('determined', bg=VARANDA), True)],
 [(1.3, 'sonho', s_lift, False), (0.8, 'sonho', PIPOC('shock', bg=Y_NUA), True)],
 [(2.0, 'sonho', s_sprout, False), (1.2, 'sonho', s_nail, False), (1.0, 'sonho', PIPOC('chorando_rio', bg=Y_BROTO), True)],
 [(1.0, 'sonho', s_lesson('NÃO NASCE QUANDO O AVÔ ENSINA.', CREAM, '#5a6070', '#8a93a6', _tree_draw()), False),
  (1.2, 'sonho', s_lesson('NASCE QUANDO ALGUÉM APRENDE.', YEL, '#3f9b3a', '#7fe06a', _tree_draw(1.0, 0, 0.3, 0.3)), False),
  (0.9, 'sonho', PIPOC('orgulho', bg=Y_BROTO), True)],
 [(0.8, 'quente', s_next_week, False), (1.5, 'quente', s_wheelchair, False), (1.0, 'quente', VOC('sad', bg=Y_BROTO, extras=['olheiras']), True)],
 [(1.5, 'quente', s_crowd, False), (1.2, 'quente', s_named, False), (1.1, 'quente', s_papers, False), (1.0, 'quente', VOC('cry_laugh', bg=Y_BROTO), True)],
 [(1.0, 'quente', VOC('happy', bg=Y_BROTO, talk=True, balao='PRIMEIRO A VARETA...'), True), (1.4, 'quente', s_teach_wc, False)],
 [(1.5, 'sonho', s_bloom, False), (1.5, 'sonho', s_sky, False), (0.9, 'sonho', VOC('orgulho', bg=Y_FLOR), True)],
 [(1.3, 'quente', s_camera, True), (1.0, 'quente', s_aqui_fora, False),
  (0.9, 'quente', s_lesson('PERGUNTA COMO ELE FAZIA.', YEL, '#f08a3c', '#ffb36b', _vo_ask), False),
  (0.9, 'quente', s_lesson('SENTA E APRENDE.', CREAM, '#3f9b3a', '#7fe06a', _vo_pipo), False),
  (0.9, 'quente', PIPOC('happy', bg=SKYB), True)],
 [(1.0, 'sonho', s_final_q, False), (1.1, 'sonho', s_final_q2, True)],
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
