"""Nesta Cidade 1812-18 — 'Os potes dos sonhos'. Storyboard + desenho de cada plano.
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
MAE = dict(skin='media', hair='long', hair_col='castanho', shirt='#c96a8a', pants='#3a3f52', blink_seed=2)
MENINA = dict(kid=True, skin='media', hair='pigtails', hair_col='castanho', shirt='#f7d26a', pants='#4a78c9', dress=True, blink_seed=3)
ARI = dict(skin='escura', hair='buzz', hair_col='branco', mustache=True, age=0.85, shirt='#4aa3a0', pants='#6a5a4a', blink_seed=21)
NEUSA = dict(skin='clara', hair='bun', hair_col='grisalho', glasses=True, age=0.75, shirt='#9a6ae0', dress=True, blink_seed=22)
BRUNO = dict(skin='parda', hair='curly', hair_col='preto', shirt='#e3252d', pants='#2f3157', blink_seed=24)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i, kid=(i % 3 == 2))
         for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'afro', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0'),
                                              ('clara', 'wavy', 'ruivo', '#e3252d'), ('media', 'side', 'preto', '#5a6fb0')])]
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d'); GOLD = hexc('#ffd84a'); WOOD = hexc('#7a4f32'); WOOD_L = hexc('#9a6a45')
GLASS = hexc('#cfe6ee'); DUST = hexc('#b9ad9a')
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'; MAE_SKIN = '#c98d62'; MAE_SLEEVE = '#c96a8a'
KCOLS = ['#e3252d', '#ffd84a', '#4a78c9', '#4f9b7a', '#c96a8a', '#f08a3c', '#9a6ae0', '#3fa7b0']
LABELS = ['DANÇAR', 'PINTAR', 'VIAJAR', 'NADAR', 'ESCREVER', 'CANTAR', 'FACULDADE', 'TEATRO', 'ABRIR LOJA', 'FUTEBOL',
          'MAR', 'INGLÊS', 'BOLO', 'DESENHO', 'PIANO', 'CIRCO']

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
def aviao_ic(img, cam, x, y, s=1.0, rot=0.0):
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda dx, dy: (x + (dx * cs - dy * sn) * s, y + (dx * sn + dy * cs) * s)
    poly(img, cam, [P(-90, -12), P(80, -14), P(100, 0), P(80, 14), P(-90, 12)], CREAM, INK, 4 * s)
    poly(img, cam, [P(-10, -10), P(-40, -80), P(-20, -80), P(30, -10)], hexc('#4a78c9'), INK, 4 * s)
    poly(img, cam, [P(-10, 10), P(-40, 80), P(-20, 80), P(30, 10)], hexc('#4a78c9'), INK, 4 * s)
    poly(img, cam, [P(-90, -10), P(-110, -45), P(-95, -45), P(-70, -10)], hexc('#e3252d'), INK, 3 * s)

def cnh_ic(img, cam, x, y, s=1.0):
    rrect(img, cam, x - 80 * s, y - 52 * s, x + 80 * s, y + 52 * s, 10 * s, hexc('#8fc79a'), INK, 4 * s)
    rect(img, cam, x - 66 * s, y - 36 * s, x - 18 * s, y + 24 * s, hexc('#e5c3a0'), INK, 3 * s)
    for k in range(3): line(img, cam, (x - 5 * s, y - 25 * s + k * 22 * s), (x + 62 * s, y - 25 * s + k * 22 * s), INK, 4 * s)

def micro_ic(img, cam, x, y, s=1.0):
    line(img, cam, (x, y), (x, y + 90 * s), hexc('#5a6070'), 12 * s)
    circle(img, cam, (x, y - 20 * s), 36 * s, hexc('#9aa1ad'), INK, 4 * s)
    for k in range(3): line(img, cam, (x - 26 * s, y - 34 * s + k * 14 * s), (x + 26 * s, y - 34 * s + k * 14 * s), INK, 2 * s)

def violao(img, cam, x, y, s=1.0, rot=0.0, dust=0.0, col='#c98a4a'):
    cs, sn = math.cos(rot), math.sin(rot)
    P = lambda dx, dy: (x + (dx * cs - dy * sn) * s, y + (dx * sn + dy * cs) * s)
    body = lerpc(hexc(col), DUST, 0.5 * dust)
    for (cx, cy, r) in ((0, 150, 150), (0, -20, 115)):
        poly(img, cam, [P(cx + r * math.cos(a), cy + r * 1.05 * math.sin(a)) for a in np.linspace(0, 6.283, 40)], body, INK, 6 * s)
    poly(img, cam, [P(-30, -60), P(30, -60), P(26, -420), P(-26, -420)], hexc('#5a3a22'), INK, 5 * s)
    poly(img, cam, [P(-40, -420), P(40, -420), P(34, -500), P(-34, -500)], hexc('#3a2416'), INK, 5 * s)
    circle(img, cam, P(0, 60), 46 * s, hexc('#2a1a12'), INK, 4 * s)
    rect(img, cam, P(-50, 190)[0], P(-50, 190)[1], P(50, 210)[0], P(50, 210)[1], hexc('#3a2416'))
    for k in (-15, -5, 5, 15): line(img, cam, P(k * 0.8, 200), P(k * 0.8, -480), hexc('#f4efe6'), 1.6 * s)
    if dust > 0.3:
        for j in range(4): polyline(img, cam, [P(80 + j * 12, -300 + j * 40), P(160, -380 + j * 50), P(200, -300 + j * 30)], hexc('#d8d2c8'), 2)

def notas(img, cam, x, y, t, n=6, spread=300, col=None, frozen=False):
    for i in range(n):
        ph = 0 if frozen else t * 1.2
        u = (i / n + ph * 0.25) % 1.0
        xx = x + spread * math.sin(i * 2.1 + (0 if frozen else t)) * (0.4 + u)
        yy = y - 420 * u if not frozen else y - 60 * i
        c = col or hexc(KCOLS[i % len(KCOLS)])
        circle(img, cam, (xx, yy), 22, c, INK, 4)
        line(img, cam, (xx + 18, yy), (xx + 18, yy - 80), INK, 6)
        line(img, cam, (xx + 18, yy - 80), (xx + 48, yy - 60), INK, 6)

def pote(img, cam, x, y, s=1.0, label='', inner=None, dust=0.0, lid=0.0, glow=0.0, t=0.0, shake=0.0):
    """pote de vidro com tampa (lid 0..1 = abrindo), etiqueta e um desenho dentro. y = fundo do pote."""
    x = x + shake * 10 * math.sin(t * 60)
    if glow > 0: soft(img, cam, (x, y - 150 * s), 300 * s, GOLD, 0.6 * glow)
    w, h = 110 * s, 300 * s
    rrect(img, cam, x - w, y - h, x + w, y, 34 * s, lerpc(GLASS, DUST, 0.55 * dust), INK, 6 * s)
    if inner: inner(img, cam, x, y - h * 0.55, s)
    line(img, cam, (x - w * 0.65, y - h * 0.85), (x - w * 0.65, y - h * 0.25), CREAM, 10 * s)
    ly = y - h - 10 * s - 160 * s * ease_out(clamp(lid)); lr = -0.5 * clamp(lid)
    rrect(img, cam, x - w * 0.85, ly - 36 * s, x + w * 0.85, ly + 8 * s, 10 * s, lerpc(hexc('#c9573a'), DUST, 0.5 * dust), INK, 5 * s)
    if label:
        rrect(img, cam, x - w * 0.88, y - h * 0.32, x + w * 0.88, y - h * 0.08, 8 * s, hexc('#fffaf0'), INK, 3 * s)
        text(img, label, *cam.p(x, y - h * 0.2), 'black', 32 * s, INK, 0, scale=cam.z, maxw=int(w * 1.7 * cam.z / max(cam.z, 1e-3)))
    if dust > 0.2:
        for j in range(int(10 * dust)):
            rr = random.Random(j + int(x))
            circle(img, cam, (x + rr.uniform(-w, w), y - h - 14 * s + rr.uniform(-6, 6) * s), rr.uniform(3, 7) * s, DUST)

def in_aviao(img, cam, x, y, s): aviao_ic(img, cam, x, y, 0.8 * s, -0.25)
def in_cnh(img, cam, x, y, s): cnh_ic(img, cam, x, y, 0.9 * s)
def in_micro(img, cam, x, y, s): micro_ic(img, cam, x, y - 20 * s, 1.0 * s)
def in_violao(img, cam, x, y, s): violao(img, cam, x, y + 40 * s, 0.32 * s, 0.35)
def in_menina(img, cam, x, y, s):
    chibi(img, cam, x, y + 110 * s, 0.38 * s, 0, **dict(MENINA, expr='scared', pose='hold'))
    violao(img, cam, x + 10 * s, y + 40 * s, 0.17 * s, 0.6)
def in_generic(kind):
    def f(img, cam, x, y, s):
        if kind == 0: circle(img, cam, (x, y), 40 * s, hexc('#ffd84a'), INK, 4 * s)
        elif kind == 1: fx.emoji(img, cam, x, y, 'star', 0.7 * s)
        elif kind == 2: fx.emoji(img, cam, x, y, 'heart', 0.7 * s)
        else: fx.emoji(img, cam, x, y, 'music', 0.7 * s)
    return f

def prateleiras(img, cam, t, dust=0.6, dark=0.0, gap=None, special=None, seed=3, rows=5, cols=5, x0=60, dx=200, y0=420, dy=360, sc=0.62):
    """parede de prateleiras de madeira com potes etiquetados. gap = (linha, coluna) vazio dourado. special = {(l,c): (label, inner)}."""
    img[:] = vgrad(hexc('#3a2c26'), hexc('#5a4536'))
    rr = random.Random(seed)
    for r in range(rows):
        y = y0 + r * dy
        for c in range(cols):
            x = x0 + c * dx + (r % 2) * 30
            if gap == (r, c):
                soft(img, cam, (x, y - 100), 160, GOLD, 0.7)
                rrect(img, cam, x - 70, y - 190, x + 70, y, 24, None, hexc('#ffe39a'), 4)
                continue
            if special and (r, c) in special:
                lab, inner = special[(r, c)]
                pote(img, cam, x, y, sc, lab, inner, dust, t=t)
            else:
                pote(img, cam, x, y, sc, LABELS[(r * cols + c + seed) % len(LABELS)], in_generic(rr.randint(0, 3)), dust, t=t)
        rect(img, cam, -60, y, W + 60, y + 28, WOOD_L, INK, 4)
        rect(img, cam, -60, y + 28, W + 60, y + 44, WOOD)
    darken(img, dark)

def SHELF(dust=0.6, dark=0.0, gap=None, special=None, seed=3):
    def f(i, c, t): prateleiras(i, c, t, dust, dark, gap, special, seed)
    return f

def corredor_potes(img, cam, t, pipo_x=None, pk=0.0):
    """corredor em perspectiva com prateleiras de potes dos dois lados (ponto de fuga no centro)."""
    img[:] = vgrad(hexc('#2e2420'), hexc('#4a3a30'))
    vx, vy = 540, 820
    soft(img, cam, (vx, vy), 260, hexc('#ffe39a'), 0.55)
    poly(img, cam, [(-100, 2000), (1180, 2000), (vx + 40, vy + 40), (vx - 40, vy + 40)], hexc('#6a5240'), INK, 4)
    for side in (-1, 1):
        for k in range(9):
            d = 1 - k / 9.5
            xo = vx + side * 600 * d; xi = vx + side * 600 * (1 - (k + 1) / 9.5)
            for r in range(4):
                yy = vy - 500 * d + r * 330 * d
                poly(img, cam, [(xo, yy), (xi, vy - 500 * (1 - (k + 1) / 9.5) + r * 330 * (1 - (k + 1) / 9.5)),
                                (xi, vy - 500 * (1 - (k + 1) / 9.5) + r * 330 * (1 - (k + 1) / 9.5) + 10), (xo, yy + 18 * d)], WOOD_L, INK, 2)
                for j in range(2):
                    px = lerp(xo, xi, 0.25 + j * 0.45); pdd = lerp(d, 1 - (k + 1) / 9.5, 0.25 + j * 0.45)
                    py = vy - 500 * pdd + r * 330 * pdd
                    rrect(img, cam, px - 40 * pdd, py - 120 * pdd, px + 40 * pdd, py, 10 * pdd, GLASS, INK, max(1, 3 * pdd))
                    rect(img, cam, px - 34 * pdd, py - 136 * pdd, px + 34 * pdd, py - 118 * pdd, hexc('#c9573a'))
    if pipo_x is not None:
        pipo(img, cam, pipo_x, 1820 - 400 * pk, 0.9 - 0.4 * pk, t, expr='determined', pose='walk')

def mapa_manaus(img, cam, t, k):
    img[:] = hexc('#8fd0f0')
    poly(img, cam, [(180, 300), (700, 220), (960, 520), (900, 1100), (720, 1500), (560, 1700), (420, 1450), (300, 1050), (140, 700)], hexc('#9fcf8a'), INK, 7)
    for (x, y, lab) in ((360, 600, 'MANAUS'), (760, 1350, 'AQUI')):
        fx2.map_pin(img, cam, x, y, 1.0, lab)
    q = clamp(k)
    pts = [(lerp(760, 360, u), lerp(1350, 600, u) - 260 * math.sin(u * math.pi)) for u in np.linspace(0, q, 30)]
    if len(pts) > 1: polyline(img, cam, pts, RED_, 8)
    if q < 0.55: aviao_ic(img, cam, pts[-1][0], pts[-1][1], 0.8, -0.9)
    else: fx2.stamp(img, cam, 560, 980, 'NUNCA FOI', clamp((q - 0.55) / 0.2), '#e3252d', -0.2, 1.1)

def palco(img, cam, t, tod='noite', crowd=True, lights=True, people=()):
    """palco na praça à noite (show), com varal de lâmpadas."""
    SETS['praca'](img, cam, t, 'noite', 6); darken(img, 0.25)
    rect(img, cam, 120, 1180, 960, 1380, hexc('#7a4f32'), INK, 7)
    rect(img, cam, 120, 600, 160, 1180, hexc('#5a3a22'), INK, 5); rect(img, cam, 920, 600, 960, 1180, hexc('#5a3a22'), INK, 5)
    rect(img, cam, 100, 560, 980, 640, hexc('#c9302c'), INK, 6)
    text(img, 'SHOW NA PRAÇA', *cam.p(540, 600), 'black', 52, CREAM, 0, scale=cam.z)
    if lights:
        for k in range(14):
            xx = 60 + k * 72; yy = 470 + 40 * math.sin(k / 13 * math.pi)
            circle(img, cam, (xx, yy), 14, hexc(KCOLS[k % 8]) if (int(t * 4) + k) % 3 else CREAM, INK, 3)
        polyline(img, cam, [(60 + k * 72, 470 + 40 * math.sin(k / 13 * math.pi)) for k in range(14)], INK, 3)
    for i, (ch, x, pose) in enumerate(people):
        chibi(img, cam, x, 1200, 1.0, t + i, **dict(ch, pose=pose))
    if crowd:
        for i in range(9):
            x = 60 + i * 120 + 30 * (i % 2); y = 1900 + 40 * (i % 2)
            chibi(img, cam, x, y, 0.75, t + i, **dict(CROWD[i % 8], expr='happy', pose='cheer' if (int(t * 2) + i) % 2 else 'arms_up'))

# ------------------------------------------------------------------ planos
SPEC_OPEN = {(1, 1): ('AVIÃO', in_aviao), (1, 3): ('PALCO', in_micro), (2, 2): ('VIOLÃO', in_violao), (3, 0): ('CARTEIRA', in_cnh)}

def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande + a parede de potes de sonhos visível atrás."""
    LC.close(img, tl, 'pipo', 'shock', 0.42, 400, 840, bg=SHELF(0.4, 0.0, None, SPEC_OPEN, 3), push=0.04, D=D + 1)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 540, 1080, 'DESISTIU = POTE', 1.0, '#c9573a', 0.85)

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle', look=(0, 0), cx=540):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, cx, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 62, shout=shout, col=YEL if shout else CREAM)
    f.__qualname__ = 's_close_' + (char if isinstance(char, str) else 'x') + '_' + expr
    return f

def s_count(n, lab, c1, c2, draw=None, digits=3):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        if draw: draw(img, C(), tl)
        v = int(n * ease_out(clamp(tl / (D * 0.7))))
        fx3.flip_counter(img, ID, 540, 620, v, tl, 1, digits, 1.2, lab)
    f.__qualname__ = 's_count'
    return f

def s_lesson(txt, col, c1, c2, draw=None, y=500):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, y, 'black', 110, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=960)
    f.__qualname__ = 's_lesson'
    return f

def s_give_up(img, tl, D, gt):
    """alguém desiste: o sonho (estrela) sai do peito e entra num pote."""
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['rua'](img, cam, tl, 'tarde', 4)
    chibi(img, cam, 330, 1800, 1.2, tl, **dict(CROWD[3], expr='sad', pose='idle'))
    q = ease_out(clamp((tl - 0.15) / (D * 0.6)))
    sx = lerp(330, 800, q); sy = lerp(1300, 1500, q) - 300 * math.sin(q * math.pi)
    if q < 0.98: fx.emoji(img, cam, sx, sy, 'star', 1.1, tl)
    pote(img, cam, 800, 1800, 0.9, '', None, 0, lid=1 - clamp((tl - D * 0.7) / 0.2), t=tl)
    if q > 0.95: fx.ono(img, ID, 800, 1100, 'PLOC!', tl - D * 0.7, 0.9, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'DESISTIU POR MEDO', pop_k(tl), '#2f3157')

def s_prefeitura(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1200)
    SETS['prefeitura'](img, cam, tl, 'dia', 2)
    for i in range(3): pote(img, cam, 760 + i * 90 - 90, 1900 - i * 10, 0.45, '', None, 0, t=tl)
    fx3.label_pop(img, ID, 540, 330, 'PRATELEIRA DA PREFEITURA', pop_k(tl, 0.15), '#2f6f9a', 0.85)

def s_shelves(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1000)
    prateleiras(img, cam, tl, 0.3, 0.0, None, None, 5)
    fx2.god_rays(img, ID, tl, 900, -100, 6, '#fff3c9', 0.12)
    fx3.label_pop(img, ID, 540, 250, 'MILHARES', pop_k(tl, 0.1), '#c9573a')

def s_label(img, tl, D, gt):
    fx.sunburst(img, tl, '#c9573a', '#e98a6a')
    cam = push_in(tl, D, 0.08)
    pote(img, cam, 540, 1500, 2.2, 'TEATRO', in_generic(1), 0.2, t=tl)
    fx3.hand_insert(img, cam, tl, 'right', (720, 1300), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)
    fx3.label_pop(img, ID, 540, 300, 'COM ETIQUETA', pop_k(tl, 0.2), '#2f3157')

def s_ari(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala'](img, cam, tl, 'tarde', 5)
    chibi(img, cam, 420, 1800, 1.25, tl, **dict(ARI, expr='sad', pose='sit'))
    pote(img, cam, 800, 1700, 0.75, 'AVIÃO', in_aviao, 0.5, t=tl)
    fx3.label_pop(img, ID, 540, 330, 'SEU ARI', pop_k(tl), '#2f6f9a')

def s_map(img, tl, D, gt):
    cam = push_in(tl, D, 0.04)
    mapa_manaus(img, cam, tl, tl / (D * 0.8))
    fx3.label_pop(img, ID, 540, 180, 'O FILHO MORA LÁ', pop_k(tl, 0.1), '#2f3157', 0.85)

def s_ari_photo(img, tl, D, gt):
    fx.sunburst(img, tl, '#4aa3a0', '#7cc8c4')
    cam = push_in(tl, D, 0.06)
    def ph(i, t):
        SETS['cidade'](i, C(), 0, 'dia', 5)
        chibi(i, C(), 540, 1650, 1.4, 0, **dict(CROWD[7], expr='happy', pose='wave', kid=False))
    fx.polaroid(img, cam, 540, 900, ph, tl, 1.3, -0.06, 0.6, 'MEU FILHO')
    fx.emoji(img, cam, 820, 560, 'heart', 1.0, tl)

def s_neusa(img, tl, D, gt):
    cam = drift(tl, D, 40)
    SETS['onibus_dentro'](img, cam, tl, 'dia', 2)
    chibi(img, cam, 540, 1850, 1.2, tl, **dict(NEUSA, expr='neutral', pose='sit'))
    fx3.label_pop(img, ID, 540, 330, 'DONA NEUSA', pop_k(tl), '#9a6ae0')

def s_cnh(img, tl, D, gt):
    fx.sunburst(img, tl, '#9a6ae0', '#c0a0f0')
    cam = push_in(tl, D, 0.07)
    pote(img, cam, 540, 1600, 2.0, 'CARTEIRA', in_cnh, 0.5, t=tl)
    fx3.label_pop(img, ID, 540, 300, 'CARTEIRA DE MOTORISTA', pop_k(tl, 0.15), '#2f3157', 0.85)

def s_bus(img, tl, D, gt):
    cam = drift(tl, D, 80)
    SETS['ponto_onibus'](img, cam, tl, 'tarde', 3)
    chibi(img, cam, 700, 1800, 1.05, tl, **dict(NEUSA, expr='sad', pose='idle'))
    fx.ono(img, ID, 300, 900, 'FOM FOM', tl, 0.8, col=YEL)

def s_bruno(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['rua'](img, cam, tl, 'dia', 8)
    chibi(img, cam, 540, 1820, 1.25, tl, **dict(BRUNO, expr='embarrassed', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'O BRUNO', pop_k(tl), '#e3252d')

def s_stage_empty(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    SETS['teatro'](img, cam, tl, 'noite', 2); darken(img, 0.3)
    fx2.spotlight(img, ID, 540, 1300, 300, 0.6)
    pote(img, cam, 540, 1500, 0.9, 'PALCO', in_micro, 0.4, t=tl)
    fx3.label_pop(img, ID, 540, 330, 'GUARDOU O PALCO', pop_k(tl, 0.2), '#e3252d')

def s_shower(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['banheiro'](img, cam, tl, 'dia', 3)
    chibi(img, cam, 540, 1820, 1.2, tl, **dict(BRUNO, expr='happy', pose='arms_up', talk=True))
    fx2.bubbles(img, cam, tl, 22, 6)
    notas(img, cam, 540, 1100, tl, 5, 260)
    if tl > D * 0.5: fx.ono(img, ID, 800, 700, 'NO CHUVEIRO', tl - D * 0.5, 0.75, col=CREAM)

def s_dust(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 540, 1000)
    prateleiras(img, cam, tl, 0.9, 0.15, None, None, 7)
    fx2.fog(img, ID, tl, 0.35, 900, 5)
    fx.snow(img, ID, tl * 0.4, 60, 3)
    fx3.label_pop(img, ID, 540, 300, 'POEIRA', pop_k(tl, 0.2), '#6a5a4a')

def s_someday(img, tl, D, gt):
    fx.sunburst(img, tl, '#8a93a6', '#c4c9d2')
    cam = C()
    fx2.clock_ff(img, cam, 540, 1250, tl, 10, 240, None)
    F4.balao(img, ID, 540, 520, 'UM DIA EU VOLTO PRA BUSCAR!', tl - 0.05, (0, 1), 60)

def s_door_guitar(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 600, 1250)
    SETS['porta_fresta'](img, cam, tl, 'tarde', 2)
    violao(img, cam, 820, 1600, 0.9, 0.12, 1.0)
    fx3.label_pop(img, ID, 540, 330, 'ATRÁS DA PORTA', pop_k(tl, 0.15), '#8a5e3c')

def s_guitar_macro(img, tl, D, gt):
    fx.sunburst(img, tl, '#8a5e3c', '#a8784e', 14)
    cam = push_in(tl, D, 0.08, 540, 900)
    violao(img, cam, 540, 1300, 1.9, 0.0, 1.0)
    for k in range(3):
        y = 500 + ((tl * 120 + k * 140) % 500)
        circle(img, cam, (640 + 40 * math.sin(k + tl), y), 8, DUST)
    fx3.label_pop(img, ID, 540, 300, 'NINGUÉM TOCA', pop_k(tl, 0.3), '#2f3157')

def s_ask(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala'](img, cam, tl, 'tarde', 3)
    violao(img, cam, 160, 1650, 0.55, 0.1, 1.0)
    pipo(img, cam, 400, 1850, 1.05, tl, expr='worried', pose='point', talk=True)
    chibi(img, cam, 800, 1800, 1.15, tl, **dict(MAE, expr='neutral', pose='hold'))
    fx.emoji(img, cam, 400, 1050, 'question', 1.0, tl)

def s_era(img, tl, D, gt):
    fx.sunburst(img, tl, '#5a6070', '#8a93a6')
    F4.texto_impacto(img, 'ERA', clamp(tl / 0.25), CREAM, 820, 260)
    if tl > D * 0.45:
        q = clamp((tl - D * 0.45) / 0.25)
        polyline(img, ID, [(360, 640), (480, 780), (430, 860), (600, 960), (560, 1060)], INK, 10 * q + 0.1)
        fx.ono(img, ID, 780, 1180, 'CRAC', tl - D * 0.45, 0.8, col=CREAM)

def s_saturday(img, tl, D, gt):
    cam = drift(tl, D, 80)
    SETS['rua'](img, cam, tl, 'dia', 9)
    x = lerp(150, 900, clamp(tl / D))
    pipo(img, cam, x, 1800, 1.1, tl, move='segredo', pose='run')
    fx3.label_pop(img, ID, 540, 330, 'SÁBADO', pop_k(tl), '#c96a2a')
    fx.ono(img, ID, 820, 1000, 'SHHH!', tl - 0.2, 0.7, col=CREAM)

def s_corridor(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 820)
    corredor_potes(img, cam, tl, 540, clamp(tl / D))
    fx3.label_pop(img, ID, 540, 250, 'O CORREDOR DOS POTES', pop_k(tl, 0.1), '#2f3157', 0.85)

def s_found(img, tl, D, gt):
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    cam = push_in(tl, D, 0.07)
    pote(img, cam, 540, 1650, 2.2, 'VIOLÃO', in_violao, 0.6, glow=0.4, t=tl)
    if tl > 0.3: text(img, 'SOLANGE', 540, 1720, 'black', 96, YEL, 12, INK, scale=back_out(clamp((tl - 0.3) / 0.2)) + 0.001)
    F4.circulo(img, ID, 540, 1250, 360, clamp((tl - 0.5) / 0.4))

def s_magnify(img, tl, D, gt):
    cam = push_in(tl, D, 0.05)
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    pote(img, cam, 540, 1700, 2.3, 'VIOLÃO', None, 0.6, t=tl)
    def inside(i, c):
        in_menina(i, c, 540, 1250, 2.3)
    fx3.magnifier(img, cam, 540, 1100, inside, tl, 1.0, 290)
    fx3.label_pop(img, ID, 540, 300, 'LÁ DENTRO', pop_k(tl, 0.1), '#2f3157')

def party_past(img, cam, tl, laugh=0.0):
    SETS['festa_aniversario'](img, cam, tl, 'tarde', 4)
    for i in range(4):
        e = 'laugh' if laugh > 0.3 and i == 1 else 'happy'
        chibi(img, cam, 120 + i * 280 if i < 2 else 420 + i * 170, 1920, 0.72, tl + i, **dict(CROWD[i], expr=e, pose='idle'))
    a = chibi(img, cam, 540, 1700, 1.15, tl, **dict(MENINA, expr='scared', pose='hold'))
    violao(img, cam, 560, 1450, 0.5, 0.65)

def s_girl(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    shake = 6 * math.sin(tl * 50)
    cam2 = Cam(cam.z, cam.ox + shake, cam.oy, 540, 900)
    party_past(img, cam2, tl)
    notas(img, cam, 540, 1100, tl, 4, 220)
    fx3.label_pop(img, ID, 540, 330, '12 ANOS', pop_k(tl), '#c98a4a')

def s_hands_shake(img, tl, D, gt):
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    cam = push_in(tl, D, 0.06)
    violao(img, cam, 540, 1400, 1.4, 0.5)
    for sx in (-1, 1):
        x = 540 + sx * 160 + 8 * math.sin(tl * 55 + sx)
        rrect(img, cam, x - 70, 1100, x + 70, 1210, 50, hexc(MAE_SKIN), INK, 6)
        for k in range(3): line(img, cam, (x + 80, 1110 + k * 35), (x + 110, 1100 + k * 35), INK, 4)
    fx.ono(img, ID, 540, 420, 'TREMENDO', tl, 0.9, col=CREAM)

def s_frozen(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1300)
    party_past(img, cam, 0.0)
    notas(img, cam, 540, 1150, 0, 4, 220, frozen=True)
    fx3.label_pop(img, ID, 540, 330, 'PAROU', pop_k(tl, 0.2), '#e3252d')

def s_laugh(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    party_past(img, cam, tl, laugh=1.0)
    for k in range(3):
        if tl > 0.15 + k * 0.25: fx.ono(img, ID, 250 + k * 280, 800 + 120 * (k % 2), 'HAHA', tl - 0.15 - k * 0.25, 0.8, col=CREAM)

def s_pull(img, tl, D, gt):
    fx.sunburst(img, tl, '#c9573a', '#e98a6a')
    cam = push_in(tl, D, 0.06)
    rect(img, cam, -60, 1500, W + 60, 1540, WOOD_L, INK, 5)
    pote(img, cam, 540, 1500, 1.8, 'VIOLÃO', in_violao, 0.6, t=tl, shake=1.0 if tl > 0.3 else 0.0)
    fx3.hand_insert(img, cam, tl, 'right', (760, 1150), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)
    fx3.hand_insert(img, cam, tl, 'left', (320, 1150), None, PIPO_SKIN, PIPO_SLEEVE, 1.0)
    if tl > 0.4: fx.ono(img, ID, 540, 420, 'NÃO SAI!', tl - 0.4, 1.0, col=YEL)

def s_hard(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['mesa_jantar'](img, cam, tl, 'noite', 3)
    pipo(img, cam, 330, 1850, 1.05, tl, expr='worried', pose='idle')
    chibi(img, cam, 760, 1820, 1.1, tl, **dict(MAE, expr='neutral', pose='sit'))
    F4.relogio_canto(img, ID, '20:47', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'A COISA MAIS DIFÍCIL', pop_k(tl, 0.2), '#2f3157', 0.85)

def s_quiet(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['mesa_jantar'](img, cam, tl, 'noite', 3); darken(img, 0.25)
    chibi(img, cam, 540, 1820, 1.3, tl, **dict(MAE, expr='neutral', pose='sit'))
    fx2.clock_ff(img, ID, 860, 420, tl, 6, 120, None)
    fx.ono(img, ID, 300, 600, '...', tl, 1.0, col=CREAM)

def s_coat(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['porta_fresta'](img, cam, tl, 'noite', 2)
    x = lerp(300, 700, ease_out(clamp(tl / D)))
    a = chibi(img, cam, x, 1820, 1.2, tl, **dict(MAE, shirt='#5a6fb0', expr='determined', pose='walk'))
    fx3.label_pop(img, ID, 540, 330, 'PEGOU O CASACO', pop_k(tl, 0.1), '#5a6fb0')

def s_mom_shelf(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    corredor_potes(img, cam, tl)
    chibi(img, cam, 600, 1850, 1.25, tl, **dict(MAE, shirt='#5a6fb0', expr='scared', pose='point'))
    pipo(img, cam, 260, 1900, 0.85, tl, expr='worried', pose='idle')
    fx3.label_pop(img, ID, 540, 330, 'NA PREFEITURA', pop_k(tl), '#2f6f9a')

def _hands(img, t, skin, sleeve, label, sep=False):
    fx.sunburst(img, t, '#c98a4a', '#f0c48a') if sep else fx.sunburst(img, t, '#5a6fb0', '#8a9bd0')
    cam = C()
    for sx in (-1, 1):
        x = 540 + sx * 170 + 10 * math.sin(t * 50 + sx)
        limb(img, cam, (540 + sx * 420, 1300), (x, 900), hexc(sleeve), 110, 6)
        rrect(img, cam, x - 80, 830, x + 80, 960, 55, hexc(skin), INK, 6)
    if sep: fx.sepia(img, 0.7)

def s_two_hands(img, tl, D, gt):
    fx2.split_screen(img, lambda i, t: _hands(i, t, MAE_SKIN, '#f7d26a', '', True), lambda i, t: _hands(i, t, MAE_SKIN, '#5a6fb0', ''), tl,
                     False, 'COM 12 ANOS', 'HOJE')

def s_grab(img, tl, D, gt):
    fx.sunburst(img, tl, '#ffd84a', '#fff0a8')
    cam = push_in(tl, D, 0.06)
    q = ease_out(clamp((tl - 0.2) / 0.4))
    rect(img, cam, -60, 1620, W + 60, 1660, WOOD_L, INK, 5)
    pote(img, cam, 540, 1620 - 260 * q, 1.7, 'VIOLÃO', in_violao, 0.6 * (1 - q), glow=q, t=tl, shake=1 - q)
    fx3.hand_insert(img, cam, tl, 'right', (740, 1250 - 260 * q), None, MAE_SKIN, '#5a6fb0', 1.0)
    if q > 0.6: fx.ono(img, ID, 540, 420, 'PEGOU!', tl - 0.45, 1.1, col=YEL)

def s_lid(img, tl, D, gt):
    fx.sunburst(img, tl, '#ffd84a', '#fff0a8')
    cam = push_in(tl, D, 0.08, 540, 1100)
    q = clamp((tl - 0.25) / 0.35)
    fx2.god_rays(img, ID, tl, 540, 900, 9, '#fff3c9', 0.3 * q)
    pote(img, cam, 540, 1700, 2.0, 'VIOLÃO', in_violao, 0.0, lid=q, glow=q, t=tl)
    if q > 0.3: notas(img, cam, 540, 1000, tl, 8, 360)
    if tl > 0.25: fx.ono(img, ID, 820, 420, 'PLOP!', tl - 0.25, 0.9, col=YEL)

def s_music_on(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    party_past(img, cam, tl)
    fx.sepia(img, 0.5)
    notas(img, cam, 540, 1150, tl, 7, 300)
    fx3.label_pop(img, ID, 540, 330, 'CONTINUOU', pop_k(tl, 0.1), '#c98a4a')

def s_one_by_one(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    spec = {(1, 1): ('AVIÃO', in_aviao), (2, 3): ('CARTEIRA', in_cnh), (3, 2): ('PALCO', in_micro)}
    gone = [k for i, k in enumerate(spec) if tl > 0.3 + i * D * 0.22]
    sp = {k: v for k, v in spec.items() if k not in gone}
    prateleiras(img, cam, tl, 0.6, 0.0, None, sp, 3)
    for i, (r, c) in enumerate(gone):
        k = tl - 0.3 - i * D * 0.22
        fx2.poof(img, cam, 60 + c * 200 + (r % 2) * 30, 420 + r * 360 - 100, k, 1.2)
    fx3.label_pop(img, ID, 540, 250, 'UM ATRÁS DO OUTRO', pop_k(tl), '#c9573a', 0.85)

def s_ari_fly(img, tl, D, gt):
    cam = drift(tl, D, 60)
    img[:] = vgrad(hexc('#8fd0f0'), hexc('#e2f4fa'))
    for k in range(4):
        x = (k * 320 - tl * 200) % 1400 - 160
        for dx, r in ((-50, 50), (0, 70), (55, 48)): circle(img, cam, (x + dx, 1500 + 80 * (k % 2)), r, CREAM)
    x = lerp(200, 800, clamp(tl / D))
    aviao_ic(img, cam, x, 900, 3.0, -0.12)
    circle(img, cam, (x + 120, 880), 40, hexc('#9fd0e8'), INK, 5)
    chibi(img, cam, x + 120, 930, 0.22, tl, **dict(ARI, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'SEU ARI: MANAUS!', pop_k(tl), '#2f6f9a')

def s_neusa_drive(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['carro_dentro'](img, cam, tl, 'dia', 2)
    chibi(img, cam, 540, 1850, 1.2, tl, **dict(NEUSA, expr='starstruck', pose='hold'))
    fx.ono(img, ID, 800, 600, 'VRUUM!', tl, 0.9, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'DONA NEUSA', pop_k(tl), '#9a6ae0')

def s_bruno_stage(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['teatro'](img, cam, tl, 'noite', 2)
    fx2.spotlight(img, ID, 540, 1450, 380, 0.5)
    chibi(img, cam, 540, 1800, 1.2, tl, **dict(BRUNO, expr='laugh', pose='arms_up', talk=True))
    micro_ic(img, cam, 700, 1450, 1.2)
    fx3.label_pop(img, ID, 540, 330, 'O BRUNO NO PALCO', pop_k(tl), '#e3252d')

def s_show(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    palco(img, cam, tl, people=((dict(BRUNO, expr='laugh', talk=True), 380, 'arms_up'), (dict(MAE, expr='happy'), 720, 'hold')))
    violao(img, cam, 740, 1000, 0.42, 0.7)
    notas(img, cam, 540, 900, tl, 6, 320)

def s_oops(img, tl, D, gt):
    LC.close(img, tl, MAE, 'gargalhada', 0.42, 540, 840, bg=lambda i, c, t: (palco(i, c, t, crowd=False), fx.blur(i, 7)), push=0.05, D=D)
    for k in range(3):
        if tl > 0.1 + k * D / 3.2: fx.ono(img, ID, 250 + k * 280, 380 + 90 * (k % 2), 'PLÉM?' if k == 1 else 'PLIM', tl - 0.1 - k * D / 3.2, 0.75, col=YEL if k == 1 else CREAM)

def s_cheer(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1500)
    palco(img, cam, tl, people=((dict(BRUNO, expr='laugh'), 380, 'arms_up'), (dict(MAE, expr='happy'), 720, 'hold')))
    fx2.live_hearts(img, ID, tl, 14, 900, 7)
    fx3.label_pop(img, ID, 540, 330, 'NINGUÉM LIGOU', pop_k(tl, 0.1), '#c9573a')

def s_gap(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 500, 900)
    prateleiras(img, cam, tl, 0.4, 0.0, (1, 2), None, 3)
    F4.circulo(img, ID, 470, 680, 210, clamp((tl - 0.3) / 0.4), YEL)
    fx3.label_pop(img, ID, 540, 250, 'UM ESPAÇO VAZIO', pop_k(tl, 0.2), '#c9573a')

def s_camera(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'neutral', 0.42, 540, 840, bg=lambda i, c, t: (palco(i, c, t), fx.blur(i, 9)), talk=True, push=0.06, D=D)

def s_aqui_fora(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['cidade'](img, cam, tl, 'tarde', 5)
    fx3.label_pop(img, ID, 540, 330, 'AQUI FORA', pop_k(tl), '#2f3157')
    text(img, 'NÃO TEM PRATELEIRA.', 540, 620, 'black', 86, CREAM, 12, INK, scale=back_out(clamp((tl - 0.3) / 0.2)) + 0.001)

def _jar_draw(img, cam, tl): pote(img, cam, 540, 1880, 1.3, 'SONHO', in_generic(1), 0.5, t=tl)
def _jar_open(img, cam, tl): pote(img, cam, 540, 1880, 1.3, 'SONHO', in_generic(1), 0.0, lid=1.0, glow=0.8, t=tl)

def s_final_q(img, tl, D, gt):
    palco(img, push_in(tl + 3, D + 3, 0.05, 540, 1300), tl, people=((dict(BRUNO, expr='laugh'), 380, 'arms_up'), (dict(MAE, expr='happy'), 720, 'hold')))
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? QUE SONHO VOCÊ GUARDOU PORQUE TEVE MEDO?', clamp(tl / 0.25) * 0.9 + 0.1)

def s_final_q2(img, tl, D, gt):
    LC.close(img, tl, MAE, 'orgulho', 0.42, 540, 1000, bg=lambda i, c, t: (palco(i, c, t, crowd=False), fx.blur(i, 6)), push=0.05, D=D)
    fx.question_box(img, C(), 540, 520, 'E VOCÊ? QUE SONHO VOCÊ GUARDOU PORQUE TEVE MEDO?', 1.0)

def s_end(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'happy', 0.42, 400, 840, bg=SHELF(0.4, 0.0, None, SPEC_OPEN, 3), push=0.04, D=D + 1, talk=True)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
MAEC = lambda expr, **kw: s_close(MAE, expr, **kw)
SH = SHELF(0.5); SH_D = SHELF(0.9, 0.2, seed=7); SH_GAP = SHELF(0.4, 0.0, (1, 2))
SALA_T = bg('sala', 'tarde', 3); SALA_N = bg('mesa_jantar', 'noite', 3, 0.2)
PRAÇA = lambda i, c, t: palco(i, c, t, crowd=False)
FESTA = lambda i, c, t: (SETS['festa_aniversario'](i, c, t, 'tarde', 4), fx.sepia(i, 0.6))
CORR = lambda i, c, t: corredor_potes(i, c, t)

SB = [
 [(1.0, 'quente', s_open, True), (1.3, 'quente', s_give_up, False), (1.0, 'quente', s_prefeitura, False), (0.9, 'quente', PIPOC('deslumbrado', bg=SH), True)],   # 0 regra
 [(1.2, 'quente', s_shelves, False), (0.9, 'quente', s_count(4827, 'POTES', '#c9573a', '#e98a6a', digits=4), False), (0.9, 'quente', s_label, False)],
 [(1.2, 'quente', s_ari, False), (1.3, 'quente', s_map, False), (0.8, 'quente', s_ari_photo, False), (0.9, 'frio', s_close(ARI, 'sad', bg=SALA_T), True)],
 [(1.1, 'quente', s_neusa, False), (0.9, 'quente', s_cnh, False), (0.8, 'quente', s_count(30, 'ANOS DE ÔNIBUS', '#9a6ae0', '#c0a0f0', digits=2), False), (1.0, 'quente', s_bus, False)],
 [(1.0, 'quente', s_bruno, False), (1.1, 'noite', s_stage_empty, False), (0.9, 'quente', s_close(BRUNO, 'happy', bg=bg('rua', 'dia', 8), talk=True), True), (1.3, 'quente', s_shower, False)],
 [(1.5, 'frio', s_dust, False), (1.2, 'frio', s_someday, False), (1.0, 'frio', s_lesson('NINGUÉM VOLTA.', CREAM, '#5a6070', '#8a93a6', _jar_draw), False)],
 [(1.4, 'quente', s_door_guitar, False), (1.0, 'quente', s_guitar_macro, False), (0.8, 'quente', PIPOC('desconfiado', bg=SALA_T), True)],
 [(1.0, 'quente', PIPOC('worried', bg=SALA_T, talk=True, balao='DE QUEM É?'), True), (0.9, 'quente', s_ask, False)],
 [(1.0, 'frio', MAEC('sad', bg=SALA_T, talk=True, balao='ERA MEU.'), True)],
 [(1.0, 'frio', s_era, False), (0.9, 'frio', PIPOC('sad', bg=SALA_T, tears=0.4), True)],
 [(1.1, 'quente', s_saturday, False), (1.5, 'noite', s_corridor, False), (1.4, 'quente', s_found, False), (0.8, 'quente', PIPOC('shock', bg=CORR), True)],
 [(1.2, 'sepia', s_magnify, False), (1.3, 'sepia', s_girl, False), (0.9, 'sepia', s_hands_shake, False), (1.0, 'sepia', s_close(MENINA, 'panico', bg=FESTA), True), (1.0, 'sepia', s_frozen, False)],
 [(0.9, 'frio', PIPOC('sad', bg=CORR), True), (1.4, 'sepia', s_laugh, False), (1.0, 'sepia', s_close(MENINA, 'chorando_rio', bg=FESTA), True), (1.0, 'frio', s_lesson('E NUNCA MAIS COMEÇOU.', CREAM, '#5a6070', '#8a93a6'), False)],
 [(1.3, 'quente', s_pull, False), (0.9, 'quente', PIPOC('furia', bg=CORR), True), (1.4, 'quente', s_lesson('SÓ QUEM GUARDOU PODE BUSCAR.', YEL, '#c9573a', '#e98a6a', _jar_draw), False)],
 [(1.0, 'drama', PIPOC('panico', bg=SALA_N), True), (1.3, 'noite', s_hard, False), (0.9, 'noite', PIPOC('determined', bg=SALA_N, talk=True), True)],
 [(1.0, 'noite', PIPOC('determined', bg=SALA_N, talk=True, balao='ACHEI O SEU POTE.'), True), (0.9, 'drama', MAEC('congelado', bg=SALA_N), True)],
 [(1.4, 'noite', s_quiet, False), (1.0, 'noite', MAEC('neutral', bg=SALA_N, tears=0.3), True), (1.2, 'noite', s_coat, False)],
 [(1.2, 'noite', s_mom_shelf, False), (1.3, 'drama', s_two_hands, False), (0.9, 'noite', MAEC('determined', bg=CORR), True), (1.2, 'sonho', s_grab, False)],
 [(1.6, 'sonho', s_lid, False), (1.3, 'sepia', s_music_on, False), (1.0, 'sonho', MAEC('chorando_rio', bg=CORR), True)],
 [(1.3, 'quente', s_one_by_one, False), (1.0, 'quente', s_ari_fly, False), (1.0, 'quente', s_neusa_drive, False), (1.1, 'noite', s_bruno_stage, False)],
 [(1.5, 'noite', s_show, False), (1.0, 'noite', s_close(BRUNO, 'gargalhada', bg=PRAÇA, talk=True), True), (1.4, 'noite', s_oops, True), (1.3, 'noite', s_cheer, False)],
 [(1.5, 'sonho', s_gap, False), (0.9, 'sonho', s_count(100, 'ANOS', '#c9573a', '#e98a6a'), False), (0.9, 'sonho', PIPOC('orgulho', bg=SH_GAP), True)],
 [(1.3, 'quente', s_camera, True), (1.0, 'quente', s_aqui_fora, False),
  (1.0, 'quente', s_lesson('TEM SONHO GUARDADO.', CREAM, '#5a6070', '#8a93a6', _jar_draw), False),
  (1.0, 'quente', s_lesson('SONHO NÃO TEM VALIDADE.', YEL, '#c9573a', '#e98a6a', _jar_open), False),
  (1.0, 'quente', PIPOC('happy', bg=PRAÇA, talk=True), True)],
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
