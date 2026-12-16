"""Nesta Cidade 1612-18 — 'As pegadas de luz'. Storyboard + desenho de cada plano.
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
from scenes8 import soft
from lib_sets3 import cidade_vista_cima
import tito as T

# ------------------------------------------------------------------ elenco
MAE = dict(skin='media', hair='bun', hair_col='castanho', shirt='#4aa3a0', pants='#3a3f52', apron='#e9e2d2', blink_seed=2)
NILTON = dict(skin='escura', hair='buzz', hair_col='grisalho', outfit='macacao', shirt='#f08a3c', pants='#f08a3c', hat='bone', age=0.5, mustache=True, blink_seed=3)
JU = dict(skin='morena', hair='bun', hair_col='preto', shirt='#f4efe6', pants='#5a5f73', apron='#f7a541', hat='chef', age=0.3, blink_seed=4)
FABIO = dict(skin='clara', hair='side', hair_col='grisalho', outfit='terno', shirt='#2f3546', pants='#2f3546', glasses=True, age=0.5, blink_seed=5)
FABIO_HAT = dict(FABIO, hat='cartola')
PROF = dict(skin='parda', hair='long', hair_col='preto', shirt='#c96a8a', dress=True, age=0.3, blink_seed=6)
GUS = dict(kid=True, skin='clara', hair='spiky', hair_col='loiro', shirt='#4a78c9', pants='#3a3f52', blink_seed=7)
GUS_PAI = dict(skin='clara', hair='side', hair_col='castanho', outfit='terno', shirt='#3a3f52', pants='#3a3f52', blink_seed=8)
MEL = dict(kid=True, skin='escura', hair='braids', hair_col='preto', shirt='#c96a8a', pants='#3a3f52', dress=True, blink_seed=9)
MEL_MAE = dict(skin='escura', hair='long', hair_col='preto', outfit='jaleco', shirt='#f4f4f4', pants='#5a6fb0', blink_seed=10)
HOMEM = dict(skin='morena', hair='buzz', hair_col='preto', beard=True, shirt='#5a6fb0', pants='#3a3f52', age=0.3, blink_seed=11)
KIDS = [dict(kid=True, skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=i)
        for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                             ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                             ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
GOLD = hexc('#ffd84a'); GOLD_L = hexc('#fff3b0'); GOLD_C = hexc('#fffbe6')
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d')
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'; MAE_SKIN = '#d9a07a'; MAE_SLEEVE = '#4aa3a0'

def C(): return Cam(1, 0, 0, 540, 900)
def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)

def darken(img, k):
    if k > 0: img[:] = (img.astype(np.float32) * (1 - k) + np.array([8, 10, 30]) * k).astype(np.uint8)

def bg(name, tod='dia', seed=1, dark=0.0, blur=0):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed); darken(img, dark)
        if blur: fx.blur(img, blur)
    return f

# ------------------------------------------------------------------ pegadas de luz
def pegada(img, cam, x, y, s=1.0, rot=0.0, a=1.0, left=True):
    """pegada brilhante (x,y = centro). rot = direção do passo (rad, 0 = pra cima)."""
    if a <= 0.02: return
    soft(img, cam, (x, y), 95 * s, GOLD, 0.55 * a)
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda dx, dy: (x + dx * cs - dy * sn, y + dx * sn + dy * cs)
    col = lerpc(GOLD, GOLD_C, 0.3 * a); f = -1 if left else 1
    ellipse(img, cam, *P(0, -6 * s), 17 * s * a + 1, 26 * s * a + 1, col, rot)
    ellipse(img, cam, *P(f * -2 * s, 26 * s), 13 * s * a + 1, 15 * s * a + 1, col, rot)
    for k, (dx, r) in enumerate(((-12, 6), (-3, 7), (7, 6.5), (15, 5.5), (21, 4.5))):
        circle(img, cam, P(f * dx * s * 0.9, -40 * s + abs(dx) * 0.5 * s), r * s * a + 0.5, col)

def trilha(img, cam, pts, q=1.0, s=1.0, step=70, persp=None, fade=True):
    """pegadas alternadas ao longo de uma polilinha. q = quanto da trilha já acendeu. persp(y)->escala."""
    L = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(d / (step * s)))
        for i in range(n):
            u = i / n; L.append((lerp(x0, x1, u), lerp(y0, y1, u), math.atan2(x1 - x0, -(y1 - y0))))
    nshow = int(len(L) * clamp(q) + 0.999)
    for i, (x, y, r) in enumerate(L[:nshow]):
        sc = s * (persp(y) if persp else 1.0)
        off = (1 if i % 2 else -1) * 16 * sc
        a = 1.0 if not fade else clamp(0.75 + 0.25 * (i / max(1, nshow)) + (0.3 if nshow - i < 3 else 0))
        pegada(img, cam, x + off * math.cos(r), y + off * math.sin(r), sc, r, a, i % 2 == 0)

def sapato_brilho(img, cam, x, y, s, t):
    for k in range(3):
        fx.sparkle(img, cam, x + (k - 1) * 40 * s, y - 20 * s + 10 * math.sin(t * 6 + k), (14 + 8 * abs(math.sin(t * 5 + k))) * s, CREAM)

def casa(img, cam, x, y, s, col, lit=0.0, label=None):
    poly(img, cam, [(x - 120 * s, y - 120 * s), (x, y - 230 * s), (x + 120 * s, y - 120 * s)], hexc('#c9573a'), INK, 6 * s)
    rect(img, cam, x - 100 * s, y - 120 * s, x + 100 * s, y + 80 * s, hexc(col), INK, 6 * s)
    rect(img, cam, x - 30 * s, y - 10 * s, x + 30 * s, y + 80 * s, hexc('#8a5e3c'), INK, 5 * s)
    if lit > 0: soft(img, cam, (x, y - 20 * s), 190 * s, GOLD, 0.7 * lit)
    if label: text(img, label, *cam.p(x, y + 130 * s), 'black', int(48 * s * cam.z), CREAM, 7, INK)

def maos_dadas(img, cam, x, y, s=1.0):
    limb(img, cam, (x - 520 * s, y + 520 * s), (x - 40 * s, y + 20 * s), hexc(MAE_SLEEVE), 120 * s, 8 * s)
    limb(img, cam, (x + 480 * s, y + 620 * s), (x + 50 * s, y + 60 * s), hexc(PIPO_SLEEVE), 95 * s, 8 * s)
    ellipse(img, cam, x - 20 * s, y + 10 * s, 95 * s, 75 * s, hexc(MAE_SKIN), 0.3, INK, 7 * s)
    ellipse(img, cam, x + 40 * s, y + 40 * s, 70 * s, 58 * s, hexc(PIPO_SKIN), -0.4, INK, 7 * s)

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande (~42%) + a regra já visível (trilha de pegadas de luz atrás)."""
    def b(i, c, t):
        SETS['rua_noite'](i, c, t, 'noite', 3); darken(i, 0.35)
        trilha(i, c, [(640, 1900), (760, 1500), (980, 1180)], 1.0, 0.9)
    LC.close(img, tl, 'pipo', 'shock', 0.42, 400, 840, bg=b, push=0.04, D=D + 1)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 790, 1120, 'PEGADAS DE LUZ', 1.0, '#c98a1a', 0.8)

def s_rule(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['rua_noite'](img, cam, tl, 'noite', 3); darken(img, 0.3)
    x = lerp(200, 760, clamp(tl / D))
    trilha(img, cam, [(80, 1820), (x - 40, 1820)], 1.0, 0.9, 85)
    chibi(img, cam, x, 1760, 1.15, tl, **dict(NILTON, hat=None, outfit=None, shirt='#7a5fa8', pants='#3a3f52', expr='happy', pose='walk'))
    fx3.label_pop(img, ID, 540, 330, 'TRABALHA COM AMOR', clamp(tl / 0.25), '#c98a1a')

def s_foot_macro(img, tl, D, gt):
    fx.sunburst(img, tl, '#1d2a4a', '#2a3a63', 14)
    cam = push_in(tl, D, 0.08)
    q = ease_out(clamp(tl / 0.4))
    pegada(img, cam, 540, 960, 4.0 * (0.6 + 0.4 * q), 0.15, q)
    for k in range(6):
        fx.sparkle(img, cam, 540 + 300 * math.cos(k + tl * 2), 960 + 380 * math.sin(k * 1.7 + tl), 24, GOLD_C)

def s_far(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['telhados_noite'](img, cam, tl, 'noite', 2); darken(img, 0.2)
    q = clamp(tl / (D * 0.8))
    trilha(img, cam, [(-40, 1500), (300, 1420), (600, 1480), (1120, 1380)], q, 0.55, 60)
    trilha(img, cam, [(1120, 1700), (700, 1650), (380, 1720), (-40, 1640)], q, 0.55, 60)
    trilha(img, cam, [(200, 1950), (420, 1560), (520, 1250)], q, 0.5, 60)
    fx3.label_pop(img, ID, 540, 330, 'À NOITE', clamp((tl - 0.4) / 0.25), '#2f3157')

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle', look=(0, 0), cx=540):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, cx, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 62, shout=shout, col=YEL if shout else CREAM)
    f.__qualname__ = 's_close_' + (char if isinstance(char, str) else 'x') + '_' + expr
    return f

def s_nilton(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['praca'](img, cam, tl, 'aurora', 4); darken(img, 0.25)
    x = lerp(150, 700, clamp(tl / D))
    trilha(img, cam, [(-40, 1840), (x - 60, 1840)], 1.0, 0.85, 80)
    a = chibi(img, cam, x, 1780, 1.2, tl, **dict(NILTON, expr='happy', pose='walk'))
    hx, hy = a['hands'][1]
    line(img, cam, (hx, hy), (hx + 90, hy + 280), hexc('#8a5e3c'), 12)
    for k in range(5): line(img, cam, (hx + 60 + k * 14, hy + 280), (hx + 40 + k * 22, hy + 340), hexc('#d8b45a'), 6)
    fx.ono(img, cam, 860, 1450, 'SHHH', (tl * 1.4) % 1, 0.6, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'SEU NILTON, O GARI', clamp(tl / 0.25), '#c96a2a')

MAP_ROUTE = [(110, 1700), (110, 1250), (470, 1250), (470, 810), (830, 810), (830, 370)]
def s_map(route=MAP_ROUTE, labels=(('PRAÇA', 0, 1780), ('MERCADO', 5, 290)), dark=0.45, title=None):
    def f(img, tl, D, gt):
        cam = push_in(tl, D, 0.05)
        cidade_vista_cima(img, cam, tl, 'dia', 7, None); darken(img, dark)
        q = clamp(tl / (D * 0.85))
        trilha(img, cam, route, q, 0.6, 62, fade=False)
        for i, (lb, pi, yy) in enumerate(labels):
            k = q * (len(route) - 1) - pi + 0.3
            if k > 0 or pi == 0: fx3.label_pop(img, cam, route[pi][0] if route[pi][0] > 250 else 260, yy, lb, clamp(max(k, 0.3) / 0.3), '#2f3157', 0.9)
        if title: fx3.label_pop(img, ID, 540, 200, title, clamp(tl / 0.25), '#c98a1a')
    f.__qualname__ = 's_map'
    return f

def s_clock(img, tl, D, gt):
    fx.sunburst(img, tl, '#1d2a4a', '#2a3a63', 14)
    text(img, '04:00', 540, 860, 'black', 260, CREAM, 16, INK, scale=back_out(clamp(tl / 0.2)) + 0.001)
    fx3.label_pop(img, ID, 540, 1120, 'DA MANHÃ', clamp((tl - 0.25) / 0.25), '#c96a2a')
    if tl > 0.3: fx.ono(img, ID, 820, 560, 'TRIM!', tl - 0.3, 0.8, col=YEL)

def s_ju(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['padaria'](img, cam, tl, 'aurora', 2); darken(img, 0.3)
    q = clamp(tl / (D * 0.7))
    for row in range(3):
        trilha(img, cam, [(-40, 1700 + row * 90), (1120, 1700 + row * 90)] if row % 2 == 0 else [(1120, 1700 + row * 90), (-40, 1700 + row * 90)], q, 0.7, 75)
    chibi(img, cam, 540, 1680, 1.15, tl, **dict(JU, expr='happy', pose='hold'))
    fx3.label_pop(img, ID, 540, 330, 'DONA JU DA PADARIA', clamp(tl / 0.25), '#c96a2a')

def s_fabio_walk(img, tl, D, gt):
    cam = drift(tl, D, -60)
    SETS['cidade'](img, cam, tl, 'dia', 5)
    x = lerp(250, 760, clamp(tl / D))
    chibi(img, cam, x, 1760, 1.25, tl, **dict(FABIO, expr='smug', pose='walk'))
    sapato_brilho(img, cam, x, 1770, 1.0, tl)
    fx3.label_pop(img, ID, 540, 330, 'DR. FÁBIO', clamp(tl / 0.25), '#2f3157')
    fx3.label_pop(img, ID, 540, 470, 'MAIOR EMPRESA', clamp((tl - 0.4) / 0.25), '#4a78c9', 0.8)

def s_shoe(img, tl, D, gt):
    fx.sunburst(img, tl, '#4a78c9', '#6f9ae0')
    cam = push_in(tl, D, 0.07)
    for sx in (-1, 1):
        ellipse(img, cam, 540 + sx * 200, 1080, 190, 90, hexc('#1c1f2b'), 0, INK, 10)
        ellipse(img, cam, 540 + sx * 200 - 40, 1050, 90, 30, hexc('#6a7390'))
        rect(img, cam, 540 + sx * 200 - 60, 760, 540 + sx * 200 + 60, 1010, hexc('#2f3546'), INK, 8)
    for k in range(5):
        fx.sparkle(img, cam, 380 + k * 80, 1030 + 20 * math.sin(tl * 7 + k), 30 + 16 * abs(math.sin(tl * 6 + k)), CREAM)
    if tl > 0.2: fx.ono(img, cam, 540, 620, 'BLING!', tl - 0.2, 0.9, col=YEL)

def s_no_print(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['cidade'](img, cam, tl, 'tarde', 5); darken(img, 0.15)
    chibi(img, cam, 800, 1700, 1.1, tl, **dict(FABIO, expr='neutral', pose='walk'))
    F4.circulo(img, cam, 400, 1780, 260, tl - 0.2)
    fx3.flip_counter(img, ID, 540, 360, 0, tl, 1, 1, 1.0, 'PEGADAS')

def s_mae_intro(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['sala'](img, cam, tl, 'dia', 3)
    a = chibi(img, cam, 520, 1780, 1.35, tl, **dict(MAE, expr='happy', pose='hold'))
    hx, hy = a['hands'][1]
    sw = 50 * math.sin(tl * 6)
    line(img, cam, (hx, hy - 40), (hx + 80 + sw, hy + 330), hexc('#8a5e3c'), 12)
    ellipse(img, cam, hx + 80 + sw, hy + 350, 70, 24, hexc('#9fc3d8'), 0, INK, 5)
    for k in range(3): fx.sparkle(img, cam, 300 + k * 260, 1880 + 10 * math.sin(tl * 5 + k), 22, CREAM)
    fx3.label_pop(img, ID, 540, 330, 'DIARISTA', clamp((tl - 0.3) / 0.25), '#2f7a7a')

def s_three_houses(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc1a1', '#b7e2cc')
    cam = push_in(tl, D, 0.05)
    for i in range(3):
        k = tl - 0.2 - i * D * 0.25
        casa(img, cam, 220 + i * 320, 1100, 1.0, ['#e9c46a', '#9fc3d8', '#e398b0'][i], clamp(k / 0.3) if k > 0 else 0)
        if k > 0.1: fx.emoji(img, cam, 220 + i * 320, 820, 'star', back_out(clamp((k - 0.1) / 0.2)) + 0.01, tl)
    n = min(3, max(1, int((tl - 0.2) / (D * 0.25)) + 1)) if tl > 0.2 else 0
    fx3.flip_counter(img, ID, 540, 420, n, tl, 1, 1, 1.0, 'CASAS POR DIA')

def s_class_prof(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    rrect(img, cam, 140, 480, 940, 900, 20, hexc('#2f5a46'), hexc('#8a5e3c'), 18)
    text(img, 'SEMANA DAS', *cam.p(540, 610), 'black', int(80 * cam.z), CREAM, 0)
    text(img, 'PROFISSÕES', *cam.p(540, 740), 'black', int(96 * cam.z), YEL, 0)
    chibi(img, cam, 820, 1800, 1.3, tl, **dict(PROF, expr='happy', pose='point', talk=True))
    for i in range(3): chibi(img, cam, 130 + i * 190, 1900, 0.8, tl + i, **dict(KIDS[i], expr='happy', pose='idle'))

def s_bring_parents(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    F4.balao(img, ID, 540, 520, 'TRAGAM OS PAIS!', tl - 0.05, (0.3, 1), 70)
    chibi(img, C(), 540, 1900, 1.5, tl, **dict(PROF, expr='happy', pose='arms_up', talk=True))

def s_parent(kid, par, lab, col):
    def f(img, tl, D, gt):
        cam = push_in(tl, D, 0.05, 540, 1250)
        SETS['sala_aula'](img, cam, tl, 'dia', 4)
        chibi(img, cam, 400, 1840, 1.4, tl, **dict(par, expr='smug', pose='wave'))
        chibi(img, cam, 760, 1880, 1.0, tl, **dict(kid, expr='starstruck', pose='cheer'))
        fx3.label_pop(img, ID, 540, 330, lab, clamp(tl / 0.25), col)
        if tl > 0.3: fx.emoji(img, ID, 820, 1150, 'star', back_out(clamp((tl - 0.3) / 0.2)) + 0.01, tl)
    f.__qualname__ = 's_parent'
    return f

def s_kitchen(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['cozinha'](img, cam, tl, 'noite', 2); darken(img, 0.1)
    chibi(img, cam, 330, 1820, 1.35, tl, **dict(MAE, expr='happy', pose='hold', talk=True))
    pipo(img, cam, 790, 1860, 1.0, tl, expr='worried', pose='idle')
    F4.balao(img, ID, 440, 760, 'QUER QUE EU VÁ?', tl - 0.6, (-0.3, 1), 54)

def s_mae_back(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1250)
    SETS['cozinha'](img, cam, tl, 'noite', 2); darken(img, 0.25)
    chibi(img, cam, 540, 1840, 1.45, tl, **dict(MAE, expr='sad', pose='idle'))
    F4.balao(img, ID, 540, 760, '...', tl - 0.3, (0, 1), 70)

def s_bed(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['quarto_madrugada'](img, cam, tl, 'noite', 2)
    pipo(img, cam, 540, 1800, 1.2, tl, expr='sad', pose='hug')
    fx3.label_pop(img, ID, 540, 330, 'NAQUELA NOITE', clamp(tl / 0.25), '#2f3157')

def s_blackout(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1100)
    SETS['rua_noite'](img, cam, tl, 'noite', 6)
    q = clamp((tl - 0.3) / 0.15)
    fl = 1.0 if (0.08 < tl % 0.5 < 0.16 and tl < 0.3) else 0.0
    darken(img, max(0.2 + 0.72 * q, 0.75 * fl))
    if tl > 0.3: fx.ono(img, ID, 540, 760, 'PLAFT!', tl - 0.3, 1.1, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'APAGOU', clamp((tl - 0.35) / 0.2), '#2f3157')

def s_nothing(img, tl, D, gt):
    img[:] = hexc('#07080f')
    for i, w in enumerate(['NENHUM POSTE.', 'NENHUMA JANELA.']):
        k = tl - i * D * 0.45
        if k > 0: text(img, w, 540, 800 + i * 220, 'black', 110, CREAM if i == 0 else hexc('#8a93b0'), 12, INK, scale=back_out(clamp(k / 0.2)) + 0.001)
    for k0 in (0.0, 0.45, 0.8):
        k = tl - k0 * D
        if 0 <= k < 0.12:
            SETS['rua_noite'](img, ID, tl, 'noite', 6); darken(img, 0.3)

def s_stumble(img, tl, D, gt):
    img[:] = hexc('#07080f')
    rnd = random.Random(5)
    for i in range(5):
        x, y = rnd.uniform(200, 880), rnd.uniform(700, 1500)
        bl = (int(tl * 3 + i) % 4) == 0
        for sx in (-1, 1): ellipse(img, ID, x + sx * 28, y, 14, 3 if bl else 20, CREAM)
    for i, (w, x, y) in enumerate((('TUM!', 280, 600), ('AI!', 800, 900), ('CRASH!', 330, 1300), ('BUÁÁÁ', 760, 1550))):
        k = tl - i * D * 0.2
        if k > 0: fx.ono(img, ID, x, y, w, k, 0.85, col=YEL if i != 3 else hexc('#9fc3d8'))

def s_man_shout(img, tl, D, gt):
    LC.close(img, tl, HOMEM, 'panico', 0.42, 540, 860, bg=lambda i, c, t: (i.__setitem__(slice(None), hexc('#0b0d18')), trilha(i, c, [(100, 1950), (500, 1500), (900, 1300)], 1.0, 1.0)),
             talk=True, push=0.05, D=D, pose='point')
    F4.balao(img, ID, 540, 290, 'OLHA O CHÃO!', tl - 0.05, (0, 1), 76, shout=True, col=YEL)

def s_trails(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['rua_noite'](img, cam, tl, 'noite', 6); darken(img, 0.85)
    q = clamp(tl / (D * 0.8))
    paths = [[(-40, 1520), (1120, 1560)], [(1120, 1700), (-40, 1650)], [(180, 1950), (500, 1450), (560, 1150)],
             [(-40, 1850), (600, 1780), (1120, 1880)], [(950, 1950), (760, 1400), (820, 1150)]]
    for i, p in enumerate(paths): trilha(img, cam, p, clamp(q * 1.4 - i * 0.12), 0.6, 60)
    fx3.label_pop(img, ID, 540, 330, 'RISCADAS DE LUZ', clamp((tl - 0.3) / 0.25), '#c98a1a')

def s_map_night(img, tl, D, gt):
    cam = drift(tl, D, 50)
    cidade_vista_cima(img, cam, tl, 'dia', 3, None); darken(img, 0.85)
    q = clamp(tl / (D * 0.8)); rnd = random.Random(8)
    for i in range(7):
        x0 = rnd.choice([110, 290, 470, 650, 830]); y0 = rnd.choice([370, 810, 1250, 1700])
        p = [(x0, -40), (x0, y0), (1120 if i % 2 else -40, y0)]
        trilha(img, cam, p, clamp(q * 1.5 - i * 0.08), 0.45, 55)
    fx3.label_pop(img, ID, 540, 250, 'TRILHAS E MAIS TRILHAS', clamp(tl / 0.25), '#c98a1a')

def s_door(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 900)
    img[:] = vgrad(hexc('#0b0d18'), hexc('#151a2c'))
    casa(img, cam, 540, 900, 2.2, '#3a3f52', lit=clamp(tl / 0.6))
    fx2.god_rays(img, cam, tl, 540, 800, 9, '#fff3c9', 0.25 * clamp(tl / 0.6))
    per = lambda y: 0.6 + (y - 1080) / 840 * 1.6
    trilha(img, cam, [(540, 1090), (520, 1400), (560, 1700), (540, 1990)], clamp(tl / (D * 0.7)), 1.15, 70, persp=per)
    fx3.label_pop(img, ID, 540, 330, 'A MAIS FORTE', clamp((tl - 0.3) / 0.25), '#c98a1a')

ROUTE2 = [(470, 1700), (470, 1250), (110, 1250), (110, 810), (650, 810), (650, 370), (830, 370)]
def s_route(img, tl, D, gt):
    cam = push_in(tl, D, 0.05)
    cidade_vista_cima(img, cam, tl, 'dia', 7, None); darken(img, 0.8)
    q = clamp(tl / (D * 0.9))
    trilha(img, cam, ROUTE2, q, 0.75, 55, fade=False)
    soft(img, cam, (470, 1720), 150, GOLD, 0.8)
    labs = [('CASA', 0, 1830), ('D. CÉLIA', 2, 1130), ('DR. FÁBIO', 4, 930), ('ESCOLA', 6, 250)]
    for lb, pi, yy in labs:
        k = q * (len(ROUTE2) - 1) - pi + 0.4
        if k > 0: fx3.label_pop(img, cam, clamp(ROUTE2[pi][0], 240, 840), yy, lb, clamp(k / 0.3), '#2f3157', 0.85)

def s_mae_trail(img, tl, D, gt):
    fx.sunburst(img, tl, '#2a3a63', '#3a4f80', 14)
    cam = push_in(tl, D, 0.07)
    trilha(img, cam, [(540, 1950), (540, 700)], clamp(tl / 0.6), 2.0, 90, fade=False)
    fx3.label_pop(img, ID, 540, 470, 'A TRILHA DA MINHA MÃE', clamp((tl - 0.3) / 0.25), '#c98a1a')

def s_years(img, tl, D, gt):
    q = clamp(tl / D)
    cam = Cam(1, 0, 0, 540, 900)
    SETS['rua'](img, cam, tl, ['dia', 'tarde', 'noite', 'aurora'][int(q * 12) % 4], 7)
    x = lerp(-60, 1140, (tl * 1.6) % 1)
    chibi(img, cam, x, 1760, 1.15, tl, **dict(MAE, expr='neutral', pose='walk', age=0.2))
    fx3.seasons(img, cam, tl, (q * 4) % 1, 880, 1450, 0.7)
    fx3.flip_counter(img, ID, 540, 360, int(1 + 14 * q), tl, 1, 2, 1.0, 'ANOS')
    fx3.film_flashback(img, tl, 0.8)

def s_tally(img, tl, D, gt):
    img[:] = hexc('#2f3546')
    fx3.tally_marks(img, ID, 140, 620, 120, tl, 1.0, '#ffe9a8', clamp(tl / D))
    fx3.label_pop(img, ID, 540, 330, 'TODO SANTO DIA', clamp((tl - 0.2) / 0.25), '#c98a1a')

def s_crowd_follow(img, tl, D, gt):
    cam = drift(tl, D, 80)
    SETS['rua_noite'](img, cam, tl, 'noite', 6); darken(img, 0.8)
    trilha(img, cam, [(-200, 1820), (1300, 1820)], 1.0, 0.9, 85)
    for i in range(7):
        ch = random_cast(60 + i) if i != 5 else FABIO
        x = 40 + i * 160 + tl * 90
        a = chibi(img, cam, x, 1720 + (i % 2) * 30, 0.95, tl + i, **dict(ch, expr='starstruck' if i % 2 else 'happy', pose='walk'))
        soft(img, cam, (x, 1650), 160, GOLD, 0.25)
    fx3.label_pop(img, ID, 540, 330, 'A CIDADE INTEIRA', clamp(tl / 0.25), '#c98a1a')

def s_fabio_in_crowd(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['rua_noite'](img, cam, tl, 'noite', 6); darken(img, 0.8)
    trilha(img, cam, [(-100, 1880), (1200, 1880)], 1.0, 0.9, 85)
    soft(img, cam, (540, 1500), 380, GOLD, 0.35)
    chibi(img, cam, 540, 1820, 1.4, tl, **dict(FABIO_HAT, expr='worried', pose='walk'))
    F4.setinha_olha(img, ID, 640, 1100, 'ATÉ ELE', tl - 0.2, -1)

def s_fabio_door(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    img[:] = vgrad(hexc('#0b0d18'), hexc('#151a2c'))
    casa(img, cam, 760, 1500, 2.0, '#3a3f52', lit=1.0)
    trilha(img, cam, [(760, 1660), (520, 1900)], 1.0, 0.9, 80, fade=False)
    off = tl > D * 0.45
    a = chibi(img, cam, 330, 1850, 1.35, tl, **dict(FABIO_HAT if not off else FABIO, expr='neutral' if not off else 'sad', pose='idle' if not off else 'hold'))
    if off:
        hx, hy = a['hands'][1]
        rect(img, cam, hx - 50, hy - 110, hx + 50, hy, hexc('#1c1f2b'), INK, 6)
        ellipse(img, cam, hx, hy, 85, 20, hexc('#1c1f2b'), 0, INK, 6)
    fx3.label_pop(img, ID, 540, 330, 'TIROU O CHAPÉU', clamp((tl - D * 0.45) / 0.25), '#2f3157')

def s_bow(img, tl, D, gt):
    q = ease_io(clamp(tl / (D * 0.6)))
    LC.close(img, tl, FABIO, 'sad', 0.42, 540, 840 + 120 * q, bg=lambda i, c, t: (i.__setitem__(slice(None), hexc('#11152a')), soft(i, ID, (540, 1700), 600, GOLD, 0.35)),
             push=0.05, D=D, look=(0, 0.8 * q))
    F4.balao(img, ID, 540, 290, '...', tl - 0.4, (0, 1), 70)

def s_next_day(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    text(img, 'NO DIA', 540, 760, 'black', 140, CREAM, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001)
    text(img, 'SEGUINTE', 540, 940, 'black', 150, YEL, 14, INK, scale=back_out(clamp((tl - 0.15) / 0.2)) + 0.001)

def s_school_walk(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['escola_portao'](img, cam, tl, 'dia', 11)
    x = lerp(260, 620, clamp(tl / D))
    trilha(img, cam, [(-60, 1880), (x - 100, 1880)], 1.0, 0.85, 80)
    a = chibi(img, cam, x, 1800, 1.3, tl, **dict(MAE, expr='happy', pose='walk'))
    pipo(img, cam, x + 230, 1850, 0.95, tl, expr='happy', pose='walk')
    fx3.label_pop(img, ID, 540, 330, 'DE UNIFORME', clamp(tl / 0.25), '#2f7a7a')

def s_hands(img, tl, D, gt):
    fx.sunburst(img, tl, '#f2b880', '#f8d7a8')
    cam = push_in(tl, D, 0.08)
    maos_dadas(img, cam, 540, 980, 1.0)
    if tl > 0.3: fx.emoji(img, ID, 760, 560, 'heart', back_out(clamp((tl - 0.3) / 0.2)) + 0.01, tl)
    fx3.label_pop(img, ID, 540, 330, 'DE MÃO DADA', clamp((tl - 0.1) / 0.25), '#c96a2a')

def class_floor(img, cam, tl, q=1.0):
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    rnd = random.Random(11)
    for i in range(9):
        y = 1560 + (i % 3) * 120; x0 = rnd.uniform(-100, 300); x1 = rnd.uniform(800, 1180)
        trilha(img, cam, [(x0, y), (x1, y + rnd.uniform(-80, 80))] if i % 2 else [(x1, y), (x0, y + rnd.uniform(-80, 80))], clamp(q * 1.3 - i * 0.05), 0.55, 55)

def s_class_floor(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    class_floor(img, cam, tl, clamp(tl / (D * 0.8)))
    chibi(img, cam, 460, 1750, 1.25, tl, **dict(MAE, expr='love', pose='idle'))
    pipo(img, cam, 700, 1800, 0.9, tl, expr='happy', pose='arms_up')
    fx3.label_pop(img, ID, 540, 330, 'PEGADAS DOURADAS', clamp((tl - 0.2) / 0.25), '#c98a1a')

def s_applause(img, tl, D, gt):
    cam = drift(tl, D, -60)
    class_floor(img, cam, tl, 1.0)
    for i in range(6):
        chibi(img, cam, 90 + i * 185, 1600 + (i % 2) * 110, 0.85, tl * 1.3 + i, **dict(KIDS[i] if i % 2 else random_cast(80 + i), expr='happy', pose='cheer'))
    chibi(img, cam, 540, 1880, 1.0, tl, **dict(MAE, expr='cry_laugh', pose='hands_face'))
    fx.confetti(img, ID, tl, clamp(tl / D), 50)
    if tl > 0.2: fx.ono(img, ID, 540, 640, 'CLAP CLAP!', tl - 0.2, 0.9, col=YEL)

def s_camera(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'neutral', 0.42, 540, 840, bg=lambda i, c, t: (SETS['rua'](i, c, t, 'tarde', 3), fx.blur(i, 9)), talk=True, push=0.06, D=D, look=(0, 0))

def s_glow_hidden(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1300)
    SETS['rua'](img, cam, tl, 'dia', 3)
    a = clamp((tl - D * 0.4) / 0.3)
    for i, ((x0, y0), (x1, y1)) in enumerate((((-40, 1650), (1120, 1700)), ((300, 1950), (700, 1400)))):
        L = int(14 * a)
        for k in range(L):
            u = k / 14
            pegada(img, cam, lerp(x0, x1, u), lerp(y0, y1, u), 0.6, math.atan2(x1 - x0, -(y1 - y0)), 0.55 * a, k % 2 == 0)
    fx3.label_pop(img, ID, 540, 330, 'MAS ELA TÁ LÁ', clamp((tl - D * 0.4) / 0.25), '#c98a1a')

def s_lesson(txt, col, c1, c2, draw=None):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, 500, 'black', 120, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=980)
    f.__qualname__ = 's_lesson'
    return f

def _who(ch, pose='hold'):
    def d(img, cam, tl):
        trilha(img, cam, [(-40, 1880), (1120, 1880)], 1.0, 0.8, 80)
        chibi(img, cam, 540, 1800, 1.45, tl, **dict(ch, expr='happy', pose=pose))
    return d

def s_final_q(img, tl, D, gt):
    s_applause(img, tl + 2.0, D + 2.0, gt)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? JÁ SENTIU VERGONHA DE ALGO QUE DEVIA TE DAR ORGULHO?', clamp(tl / 0.25) * 0.9 + 0.1)

SALA_ = lambda i, c, t: (SETS['sala_aula'](i, c, t, 'dia', 4))

def s_final_q2(img, tl, D, gt):
    s_class_floor(img, tl + 3.0, D + 3.0, gt)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? JÁ SENTIU VERGONHA DE ALGO QUE DEVIA TE DAR ORGULHO?', 1.0)

def s_final_q3(img, tl, D, gt):
    LC.close(img, tl, MAE, 'orgulho', 0.42, 540, 980, bg=SALA_, push=0.05, D=D)
    fx.question_box(img, C(), 540, 520, 'E VOCÊ? JÁ SENTIU VERGONHA DE ALGO QUE DEVIA TE DAR ORGULHO?', 1.0)

def s_end(img, tl, D, gt):
    def b(i, c, t):
        SETS['rua_noite'](i, c, t, 'noite', 3); darken(i, 0.35)
        trilha(i, c, [(640, 1900), (760, 1500), (980, 1180)], 1.0, 0.9)
    LC.close(img, tl, 'pipo', 'happy', 0.42, 400, 840, bg=b, push=0.04, D=D + 1, talk=True)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
NIGHT = bg('rua_noite', 'noite', 3, 0.35)
DARK = lambda i, c, t: (i.__setitem__(slice(None), hexc('#0b0d18')), soft(i, ID, (540, 1900), 700, GOLD, 0.45))
SALA = bg('sala_aula', 'dia', 4)

COZ = bg('cozinha', 'noite', 2, 0.15)
SB = [
 [(1.0, 'noite', s_open, True), (1.3, 'noite', s_rule, False), (0.9, 'noite', s_foot_macro, False)],                               # 0 regra
 [(1.2, 'noite', s_far, False), (0.9, 'noite', PIPOC('deslumbrado', bg=bg('telhados_noite', 'noite', 2, 0.25)), True)],          # 1
 [(1.2, 'quente', s_nilton, False), (1.1, 'quente', s_map(), False), (0.8, 'quente', s_close(NILTON, 'orgulho', bg=bg('praca', 'aurora', 4, 0.2)), True)],
 [(0.7, 'noite', s_clock, False), (1.3, 'quente', s_ju, False), (0.8, 'quente', s_close(JU, 'happy', bg=bg('padaria', 'aurora', 2, 0.2)), True)],
 [(1.2, 'quente', s_fabio_walk, False), (0.8, 'quente', s_shoe, False), (0.9, 'quente', s_close(FABIO, 'desconfiado', bg=bg('cidade', 'dia', 5)), True), (1.1, 'frio', s_no_print, False), (0.8, 'quente', PIPOC('desconfiado', bg=bg('cidade', 'tarde', 5)), True)],
 [(1.2, 'quente', s_mae_intro, False), (1.0, 'quente', s_close(MAE, 'happy', bg=bg('sala', 'dia', 3)), True), (1.3, 'quente', s_three_houses, False)],
 [(1.3, 'quente', s_class_prof, False), (1.0, 'quente', s_bring_parents, False)],
 [(1.0, 'quente', s_parent(GUS, GUS_PAI, 'DE TERNO', '#2f3157'), False), (1.0, 'quente', s_parent(MEL, MEL_MAE, 'DE JALECO', '#2f7a7a'), False), (1.4, 'frio', PIPOC('vergonha', bg=SALA), True)],
 [(1.1, 'noite', s_kitchen, False), (1.0, 'noite', s_close(MAE, 'happy', bg=COZ, talk=True, balao='QUER QUE EU VÁ?'), True)],
 [(1.0, 'noite', PIPOC('worried', bg=COZ, talk=True, balao='NÃO PRECISA, MÃE.'), True), (0.9, 'noite', s_mae_back, False)],
 [(1.0, 'frio', s_close(MAE, 'sad', bg=COZ), True), (0.8, 'frio', s_close(MAE, 'sad', bg=COZ, tears=0.5, fill=0.6), True), (1.0, 'noite', s_bed, False), (1.6, 'frio', PIPOC('sad', tears=0.7, bg=bg('quarto_madrugada', 'noite', 2)), True)],
 [(1.2, 'drama', s_blackout, False), (1.3, 'drama', s_nothing, False)],
 [(1.4, 'drama', s_stumble, False), (0.9, 'drama', PIPOC('scared', bg=DARK), True)],
 [(1.0, 'drama', s_man_shout, True)],
 [(1.4, 'noite', s_trails, False), (1.0, 'noite', PIPOC('deslumbrado', bg=DARK), True), (1.1, 'noite', s_map_night, False)],
 [(1.6, 'sonho', s_door, False)],
 [(2.2, 'noite', s_route, False), (0.9, 'sonho', s_mae_trail, False), (1.1, 'sonho', PIPOC('chorando_rio', bg=DARK), True)],
 [(1.5, 'sepia', s_years, False), (0.9, 'noite', s_tally, False)],
 [(1.6, 'noite', s_crowd_follow, False), (1.0, 'noite', s_fabio_in_crowd, False)],
 [(1.4, 'noite', s_fabio_door, False), (1.3, 'drama', s_bow, True), (0.8, 'noite', s_close(MAE, 'shock', bg=DARK), True)],
 [(0.7, 'quente', s_next_day, False), (1.3, 'quente', s_school_walk, False), (0.9, 'quente', s_hands, False), (0.8, 'quente', s_close(MAE, 'orgulho', bg=bg('escola_portao', 'dia', 11)), True)],
 [(1.3, 'sonho', s_class_floor, False), (1.2, 'sonho', s_applause, False), (0.9, 'sonho', PIPOC('orgulho', bg=SALA), True)],
 [(1.6, 'quente', s_camera, True), (1.0, 'quente', s_glow_hidden, False), (0.8, 'quente', s_lesson('AGRADECE QUEM LIMPA.', YEL, '#4aa3a0', '#7cc8c4', _who(MAE)), False),
  (0.8, 'quente', s_lesson('AGRADECE QUEM VARRE.', CREAM, '#f08a3c', '#ffb36b', _who(NILTON, 'walk')), False), (0.8, 'quente', s_lesson('AGRADECE QUEM SERVE.', YEL, '#c96a8a', '#e398b0', _who(JU)), False)],
 [(1.0, 'sonho', s_final_q, False), (1.0, 'sonho', s_final_q2, False), (1.0, 'sonho', s_final_q3, True)],
 [(1.0, 'noite', s_end, True), (0.06, 'noite', loop_end, True)],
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
