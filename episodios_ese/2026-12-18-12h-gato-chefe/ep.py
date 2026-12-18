"""Formato 'E se...?' — 18/12 12h 'E se o gato da casa fosse o chefe da família?'. Storyboard + desenho de cada plano.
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

YEL = hexc('#ffd84a'); RED_C = hexc('#e3252d')
GATO = '#f0a04b'; GATO_D = '#c8742e'; GATO_L = '#fbe6c6'; PINK = '#ff9fb0'
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
PAI = dict(skin='media', hair='side', hair_col='preto', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
NOV_A = dict(skin='clara', hair='long', hair_col='loiro', dress=True, shirt='#e05a8a', blink_seed=1)
NOV_B = dict(skin='escura', hair='side', hair_col='preto', shirt='#2f3157', blink_seed=3)
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'

# ------------------------------------------------------------------ o gato (desenho próprio)
def _tail(img, cam, pts, R, c):
    for a, b in zip(pts[:-1], pts[1:]): limb(img, cam, a, b, c, R * 0.2, max(3, R * 0.035))

def gato(img, cam, x, y, R, t, expr='boss', talk=False, tie=True, crown=False, body='sit', paws='down', napkin=False, look=(0.0, 0.0), wag=1.0):
    """gato laranja rajado, chefe da casa. (x, y) = centro da cabeça, R = raio da cabeça."""
    c = hexc(GATO); cd = hexc(GATO_D); cl = hexc(GATO_L)
    ow = max(3, R * 0.035)
    sw = math.sin(t * 3.2) * 0.35 * wag
    if body == 'sit':
        tp = [(x + R * 0.7, y + R * 2.1), (x + R * 1.25, y + R * 1.95), (x + R * 1.45, y + R * (1.5 - 0.1 * sw)), (x + R * (1.35 + 0.25 * sw), y + R * 1.05)]
        _tail(img, cam, tp, R, c)
        poly(img, cam, ellipse_pts(x, y + R * 1.45, R * 0.95, R * 0.88), c, INK, ow * 1.2)
        poly(img, cam, ellipse_pts(x, y + R * 1.55, R * 0.52, R * 0.6), cl)
        for k in range(3): line(img, cam, (x - R * 0.95 + k * R * 0.08, y + R * (1.2 + k * 0.22)), (x - R * 0.7 + k * R * 0.06, y + R * (1.25 + k * 0.22)), cd, ow * 1.8)
        if paws == 'down':
            for sx in (-1, 1): poly(img, cam, ellipse_pts(x + sx * R * 0.34, y + R * 2.24, R * 0.26, R * 0.17), cl, INK, ow)
        elif paws == 'up':
            for sx in (-1, 1):
                b = (x + sx * R * 0.95, y + R * (0.45 + 0.06 * math.sin(t * 9 + sx)))
                limb(img, cam, (x + sx * R * 0.55, y + R * 1.2), b, c, R * 0.28, ow)
                circle(img, cam, b, R * 0.2, cl, INK, ow)
        elif paws == 'one':
            poly(img, cam, ellipse_pts(x - R * 0.34, y + R * 2.24, R * 0.26, R * 0.17), cl, INK, ow)
            b = (x + R * 0.75, y + R * 0.75 - R * 0.1 * abs(math.sin(t * 6)))
            limb(img, cam, (x + R * 0.45, y + R * 1.35), b, c, R * 0.26, ow)
            circle(img, cam, b, R * 0.19, cl, INK, ow)
    elif body == 'long':  # deitado esparramado pro lado direito
        tp = [(x + R * 3.3, y + R * 0.7), (x + R * 3.8, y + R * (0.5 - 0.15 * sw)), (x + R * 4.1, y + R * (0.1 + 0.1 * sw))]
        _tail(img, cam, tp, R, c)
        poly(img, cam, ellipse_pts(x + R * 1.7, y + R * 0.7, R * 1.85, R * 0.62), c, INK, ow * 1.2)
        poly(img, cam, ellipse_pts(x + R * 1.6, y + R * 0.95, R * 1.2, R * 0.3), cl)
        for k in range(4): line(img, cam, (x + R * (1.2 + k * 0.45), y + R * 0.12), (x + R * (1.1 + k * 0.45), y + R * 0.45), cd, ow * 2)
        for dx in (0.4, 0.85, 2.6, 3.0): poly(img, cam, ellipse_pts(x + R * dx, y + R * 1.3, R * 0.22, R * 0.13), cl, INK, ow)
    if tie:
        poly(img, cam, [(x - R * 0.12, y + R * 0.86), (x + R * 0.12, y + R * 0.86), (x + R * 0.08, y + R * 1.02), (x - R * 0.08, y + R * 1.02)], hexc('#d8343a'), INK, ow)
        poly(img, cam, [(x - R * 0.09, y + R * 1.0), (x + R * 0.09, y + R * 1.0), (x + R * 0.17, y + R * 1.62), (x, y + R * 1.8), (x - R * 0.17, y + R * 1.62)], hexc('#d8343a'), INK, ow)
        line(img, cam, (x - R * 0.1, y + R * 1.3), (x + R * 0.12, y + R * 1.2), hexc('#a8242a'), ow * 1.5)
    if napkin:
        poly(img, cam, [(x - R * 0.55, y + R * 0.85), (x + R * 0.55, y + R * 0.85), (x, y + R * 1.6)], CREAM, INK, ow)
    # orelhas
    for sx in (-1, 1):
        poly(img, cam, [(x + sx * R * 0.92, y - R * 0.25), (x + sx * R * 0.22, y - R * 0.78), (x + sx * R * 0.86, y - R * 1.22)], c, INK, ow * 1.2)
        poly(img, cam, [(x + sx * R * 0.78, y - R * 0.38), (x + sx * R * 0.4, y - R * 0.72), (x + sx * R * 0.8, y - R * 1.0)], hexc(PINK))
    # cabeça
    poly(img, cam, ellipse_pts(x, y, R * 1.1, R * 0.93), c, INK, ow * 1.3)
    for dx in (-0.22, 0.0, 0.22):
        line(img, cam, (x + R * dx, y - R * 0.9), (x + R * dx * 0.7, y - R * 0.6), cd, ow * 2.4)
    for sx in (-1, 1):
        line(img, cam, (x + sx * R * 1.08, y + R * 0.05), (x + sx * R * 0.85, y + R * 0.08), cd, ow * 2.2)
    # focinho
    for sx in (-1, 1): poly(img, cam, ellipse_pts(x + sx * R * 0.18, y + R * 0.37, R * 0.25, R * 0.19), cl)
    # olhos
    ey = y - R * 0.06; lx, ly = look
    for sx in (-1, 1):
        ex = x + sx * R * 0.42
        if expr == 'happy':
            polyline(img, cam, ellipse_pts(ex, ey + R * 0.06, R * 0.2, R * 0.15, 0, 12, math.pi, 2 * math.pi), INK, ow * 1.8)
            continue
        if expr == 'sleep':
            polyline(img, cam, ellipse_pts(ex, ey, R * 0.2, R * 0.12, 0, 12, 0, math.pi), INK, ow * 1.8)
            continue
        er = R * (0.33 if expr == 'plead' else 0.24)
        poly(img, cam, ellipse_pts(ex, ey, er, er * 1.08), CREAM, INK, ow)
        if expr == 'plead':
            circle(img, cam, (ex + lx * er * 0.2, ey + er * 0.1), er * 0.78, hexc('#3a2b20'))
            circle(img, cam, (ex - er * 0.25, ey - er * 0.22), er * 0.28, CREAM)
            circle(img, cam, (ex + er * 0.25, ey + er * 0.35), er * 0.12, CREAM)
        else:
            circle(img, cam, (ex + lx * er * 0.25, ey + ly * er * 0.2), er * 0.72, hexc('#9bd14a'))
            pw = er * (0.32 if expr == 'shock' else 0.13)
            poly(img, cam, ellipse_pts(ex + lx * er * 0.25, ey + ly * er * 0.2, pw, er * 0.55), INK)
            circle(img, cam, (ex - er * 0.25, ey - er * 0.3), er * 0.15, CREAM)
            if expr in ('boss', 'angry'):  # pálpebra pesada: olhar de chefe
                tilt = 0.25 if expr == 'angry' else 0.0
                lid = [(ex - er * 1.15, ey - er * (0.05 - sx * tilt)), (ex + er * 1.15, ey - er * (0.05 + sx * tilt)), (ex + er * 1.15, ey - er * 1.4), (ex - er * 1.15, ey - er * 1.4)]
                poly(img, cam, lid, c)
                line(img, cam, lid[0], lid[1], INK, ow * 1.6)
    # nariz e boca
    poly(img, cam, [(x - R * 0.09, y + R * 0.2), (x + R * 0.09, y + R * 0.2), (x, y + R * 0.3)], hexc('#e86a8a'), INK, ow * 0.8)
    op = (0.5 + 0.5 * math.sin(t * 22)) if talk else 0.0
    if talk or expr == 'shock':
        h = R * (0.08 + 0.12 * op + (0.1 if expr == 'shock' else 0))
        poly(img, cam, ellipse_pts(x, y + R * 0.42 + h * 0.4, R * 0.13, h), hexc('#7a2a3a'), INK, ow)
        poly(img, cam, ellipse_pts(x, y + R * 0.45 + h * 0.8, R * 0.08, h * 0.35), hexc('#ff7f9a'))
    else:
        polyline(img, cam, [(x - R * 0.2, y + R * 0.36), (x - R * 0.1, y + R * 0.44), (x, y + R * 0.31), (x + R * 0.1, y + R * 0.44), (x + R * 0.2, y + R * 0.36)], INK, ow * 1.2)
    # bigodes
    for sx in (-1, 1):
        for k in range(3):
            line(img, cam, (x + sx * R * 0.45, y + R * (0.28 + k * 0.08)), (x + sx * R * 1.3, y + R * (0.12 + k * 0.17)), INK, ow * 0.8)
    for sx in (-1, 1):
        def bl(L, s_, sx=sx): poly(L, s_(cam), ellipse_pts(x + sx * R * 0.68, y + R * 0.2, R * 0.13, R * 0.07), hexc(PINK))
        alpha_draw(img, bl, 0.55)
    if crown:
        cx0, cy0 = x + R * 0.15, y - R * 0.88
        pts = [(cx0 - R * 0.42, cy0 + R * 0.05), (cx0 - R * 0.46, cy0 - R * 0.35), (cx0 - R * 0.22, cy0 - R * 0.12), (cx0, cy0 - R * 0.45), (cx0 + R * 0.22, cy0 - R * 0.12), (cx0 + R * 0.46, cy0 - R * 0.35), (cx0 + R * 0.42, cy0 + R * 0.05)]
        poly(img, cam, pts, YEL, INK, ow)
        for px in (-0.46, 0.0, 0.46): circle(img, cam, (cx0 + R * px, cy0 - R * (0.38 if px else 0.48)), R * 0.06, RED_C, INK, ow * 0.6)
    return dict(head=(x, y), r=R * 0.9)

def g_close(expr='boss', bg=None, extras=(), talk=False, tie=True, crown=False, fill=0.42, paws='down', balao=None, shout=False, by=250, cy=780, txt=None, txt_y=1640, look=(0.0, 0.0)):
    def f(img, tl, D, gt):
        lay = list(extras)
        sh = (8 * math.sin(tl * 47), 6 * math.cos(tl * 39)) if 'tremor' in lay else (0, 0)
        cam = Cam(1 + 0.05 * ease_io(clamp(tl / max(D, 1e-3))), sh[0], sh[1], 540, cy)
        (bg or bg_warm)(img, Cam(1 + 0.02 * ease_io(clamp(tl / D)), 0, 0, 540, 900), tl)
        if 'linhas_choque' in lay: fx2.focus_lines(img, ID, tl, 540, cy, 70, 520, '#2a211c', 0.7)
        R = fill * H / 2 * 0.95
        a = gato(img, cam, 540, cy, R, tl, expr, talk, tie, crown, 'sit', paws, look=look)
        LC.overlay(img, cam, a, tl, lay)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), 66, shout=shout, col=YEL if shout else CREAM)
        if txt: F4.texto_impacto(img, txt, tl - 0.3, YEL, txt_y, 120)
    return f

# ------------------------------------------------------------------ telas, fundos e objetos
def tela_novela(scr, t):
    """novela romântica (inventada): casal se olhando, coração no meio. Desenha na faixa y 600–1270 (é o que a TV mostra)."""
    scr[:] = vgrad(hexc('#f2a0b8'), hexc('#b05a8a'))
    for ch, cx in ((NOV_A, 330), (NOV_B, 750)):
        x, y, s = LC.place(ch, 0.2, cx, 900)
        chibi(scr, ID, x, y, s, t, **ch, expr='love', look=(0.6 if cx < 540 else -0.6, 0))
    fx.emoji(scr, ID, 540, 820, 'heart', 1.6 + 0.15 * math.sin(t * 8), t)
    text(scr, 'CAPÍTULO 182', 540, 1200, 'black', 46, CREAM, 6, INK)

def tela_preta(scr, t):
    scr[:] = hexc('#0b0b12')
    text(scr, 'FIM', 540, 935, 'black', 90, hexc('#3a3a4a'), 0)

def bg_sala(img, cam, t, tela=tela_novela): SETS['sala_tv'](img, cam, t, 'noite', 0, tela)
def bg_sala_off(img, cam, t): SETS['sala_tv'](img, cam, t, 'noite', 0, tela_preta)
def bg_warm(img, cam, t): fx.sunburst(img, t, '#f7c46a', '#ffe3a0')
def bg_boss(img, cam, t): fx.sunburst(img, t, '#e3a03a', '#f8d070')
def bg_rosa(img, cam, t): fx.sunburst(img, t, '#f2a0a8', '#f8d0c8')
def bg_lilas(img, cam, t): fx.sunburst(img, t, '#b9a0f0', '#ddd0ff')
def bg_red(img, cam, t): fx.sunburst(img, t, '#c9302c', '#e8665a')
def bg_noite(img, cam, t): SETS['quarto_madrugada'](img, cam, t, 'noite', 1, '03:00')
def bg_doc(img, cam, t): img[:] = vgrad(hexc('#e9d3b0'), hexc('#cfae84'))
def bg_mesa(img, cam, t): SETS['mesa_jantar'](img, cam, t, 'noite', 5)

def controle_remoto(img, cam, x, y, s=1.0, rot=0.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    pts = [(x - 40, y - 120), (x + 40, y - 120), (x + 40, y + 120), (x - 40, y + 120)]
    ca, sa = math.cos(rot), math.sin(rot)
    rp = [(x + (px - x) * ca - (py - y) * sa, y + (px - x) * sa + (py - y) * ca) for px, py in pts]
    poly(img, c, rp, hexc('#2b2f3a'), INK, 6)
    for k, col in enumerate((RED_C, hexc('#9aa0a8'), hexc('#9aa0a8'), hexc('#9aa0a8'))):
        oy = -80 + k * 50
        circle(img, c, (x - oy * sa, y + oy * ca), 13 if k else 16, col)

def sache(img, cam, x, y, s=1.0, rot=0.0):
    """sachê de ração (marca inventada)."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 110, y - 150, x + 110, y + 150, 18, hexc('#7a4ad0'), INK, 7)
    rect(img, c, x - 110, y - 150, x + 110, y - 120, hexc('#5a2ab0'))
    for k in range(9): line(img, c, (x - 100 + k * 25, y - 150), (x - 88 + k * 25, y - 138), INK, 4)
    circle(img, c, (x, y - 20), 60, hexc(GATO), INK, 5)
    for sx in (-1, 1): poly(img, c, [(x + sx * 50, y - 45), (x + sx * 20, y - 75), (x + sx * 55, y - 95)], hexc(GATO), INK, 4)
    text(img, 'SACHÊ', *c.p(x, y + 90), 'black', int(48 * c.z), YEL, 5, INK)

def pata_print(img, cam, x, y, r, col='#c9302c', a=1.0):
    def d(L, s_):
        cc = s_(cam)
        poly(L, cc, ellipse_pts(x, y + r * 0.35, r * 0.75, r * 0.6), hexc(col))
        for dx, dy in ((-0.75, -0.45), (-0.27, -0.85), (0.27, -0.85), (0.75, -0.45)): circle(L, cc, (x + dx * r, y + dy * r), r * 0.28, hexc(col))
    alpha_draw(img, d, a)

def papel(img, cam, x, y, s=1.0, title='ESCRITURA DA CASA'):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 300, y - 400, x + 300, y + 400, 14, hexc('#fffaf0'), INK, 7)
    text(img, title, *c.p(x, y - 320), 'black', int(44 * c.z), INK, 0)
    for k in range(7): line(img, c, (x - 230, y - 220 + k * 60), (x + (230 if k % 3 else 120), y - 220 + k * 60), hexc('#c9c0b0'), 8)
    line(img, c, (x - 200, y + 300), (x + 200, y + 300), INK, 4)
    text(img, 'ASSINATURA', *c.p(x, y + 340), 'black', int(28 * c.z), hexc('#8a8070'), 0)

def mao_pipo(img, cam, x, y, s=1.0, side=1):
    """mão do Pipo (manga laranja) entrando pela borda até (x, y)."""
    limb(img, cam, (x + side * 700 * s, y + 650 * s), (x + side * 60 * s, y + 40 * s), hexc(PIPO_SLEEVE), 160 * s, 8 * s)
    poly(img, cam, ellipse_pts(x, y, 110 * s, 80 * s, 0.3 * side), hexc(PIPO_SKIN), INK, 7 * s)
    for j in range(4):
        fx0 = x - side * (20 + j * 38) * s
        limb(img, cam, (fx0, y - 20 * s), (fx0 - side * 40 * s, y - 90 * s + j * 8 * s), hexc(PIPO_SKIN), 40 * s, 6 * s)

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto do gato GRANDE (~42%), olhar de chefe, gravata e coroa + título. O último quadro repete este."""
    g_close('boss', bg=bg_boss, crown=True, cy=1020, extras=('brilho_olho',))(img, tl, D + 1, gt)
    F4.ese_title(img, ID, tl + 0.6, TITLE, 270)

def s_retrato(img, tl, D, gt):
    """retrato da família: o gato no trono no meio, a família em pé atrás."""
    cam = push_in(tl, D, 0.05, 540, 1000)
    img[:] = vgrad(hexc('#e9d3b0'), hexc('#d8bc92'))
    rrect(img, cam, 60, 380, 1020, 1640, 20, hexc('#a8742e'), INK, 12)
    rrect(img, cam, 110, 430, 970, 1590, 10, hexc('#7a9ac0'), INK, 6)
    chibi(img, cam, 260, 1560, 1.05, tl, **MAE, expr='worried', pose='idle')
    chibi(img, cam, 820, 1560, 1.05, tl, **PAI, expr='worried', pose='idle')
    rrect(img, cam, 330, 1050, 750, 1590, 40, hexc('#c9302c'), INK, 8)
    rrect(img, cam, 380, 1300, 700, 1590, 20, hexc('#e3504a'), INK, 6)
    gato(img, cam, 540, 1110, 125, tl, 'boss', crown=True)
    T.tito(img, cam, 760, 1600, 0.6, tl, expr='shock', pose='idle')
    if tl > 0.3: fx3.label_pop(img, cam, 540, 1720, 'O CHEFE', tl - 0.3)

def s_pipo(expr, balao, bg=None, shout=True):
    def f(img, tl, D, gt):
        LC.close(img, tl, 'pipo', expr, 0.44, 540, 860, bg=bg or bg_lilas, push=0.05, D=D, extras=('linhas_choque',) if expr == 'shock' else ())
        F4.balao(img, ID, 540, 290, balao, tl - 0.08, (0.2, 1), 80, shout=shout, col=YEL if shout else CREAM)
    return f

def s_olhos_gato(img, tl, D, gt):
    """macro: só os olhões do gato pedindo, brilhando."""
    def bgl(i, c, t): i[:] = vgrad(hexc('#2a2440'), hexc('#3a2e55'))
    g_close('plead', bg=bgl, tie=False, fill=0.78, cy=1080)(img, tl, D, gt)
    if tl > D * 0.5:
        for sx in (-1, 1): fx.emoji(img, ID, 540 + sx * 330, 560, 'star', 0.8, tl)

def s_dia(n, sub=None, bg=None):
    def f(img, tl, D, gt):
        (bg or bg_sala)(img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_sofa(img, tl, D, gt):
    """o gato esparramado no sofá inteiro; a família em pé do lado, sem lugar."""
    cam = push_in(tl, D, 0.04, 540, 1300)
    bg_sala(img, cam, tl)
    gato(img, cam, 180, 1390, 130, tl, 'boss', tie=False, body='long')
    T.tito(img, cam, 960, 1900, 0.62, tl, expr='shock', pose='idle')
    if tl > 0.35: fx.ono(img, cam, 800, 1180, 'ZZZ...', tl - 0.35, 0.8, col=CREAM)
    F4.circulo(img, cam, 560, 1450, 330, tl - 0.25)
    if tl > 0.5: F4.texto_impacto(img, 'O MELHOR LUGAR', tl - 0.5, YEL, 380, 120)

def s_familia_chao(img, tl, D, gt):
    """a família sentada no chão, quietinha."""
    cam = push_in(tl, D, 0.05, 540, 1300)
    bg_sala(img, cam, tl)
    gato(img, cam, 180, 1390, 130, tl, 'boss', tie=False, body='long')
    chibi(img, cam, 200, 1880, 1.05, tl, **MAE, expr='worried', pose='sit')
    chibi(img, cam, 530, 1880, 1.05, tl, **PAI, expr='worried', pose='sit')
    T.tito(img, cam, 850, 1880, 0.85, tl, expr='sad', pose='sit')
    if tl > 0.3: F4.texto_impacto(img, 'NINGUÉM DISCUTE', tl - 0.3, YEL, 420, 115)

def s_controle_pata(img, tl, D, gt):
    """insert: a pata empurra o controle devagar até a beira da mesa."""
    cam = push_in(tl, D, 0.07, 540, 1000)
    img[:] = vgrad(hexc('#3d3f66'), hexc('#2a2c4a'))
    rect(img, cam, -60, 1100, 860, 1260, hexc('#8a5a3a'), INK, 9)
    rect(img, cam, -60, 1260, 860, 1330, hexc('#6b4630'), INK, 7)
    q = ease_io(clamp(tl / (D * 0.9)))
    rx = lerp(420, 790, q)
    controle_remoto(img, cam, rx, 1050, 1.25, math.pi / 2 + 0.2 * q)
    px = rx - 260
    limb(img, cam, (-200, 980), (px, 1040), hexc(GATO), 110, 7)
    for k in range(3): line(img, cam, (px - 230 + k * 60, 990), (px - 210 + k * 60, 1080), hexc(GATO_D), 10)
    poly(img, cam, ellipse_pts(px, 1040, 85, 66), hexc(GATO_L), INK, 7)
    for dx in (-35, 0, 35): line(img, cam, (px + 50, 1040 + dx), (px + 80, 1040 + dx), INK, 5)
    fx.ono(img, cam, 760, 700, 'TEC...', tl - 0.15, 0.8)

def s_controle_cai(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    bg_sala(img, cam, tl, tela_novela if tl < D * 0.45 else tela_preta)
    q = clamp(tl / (D * 0.4))
    controle_remoto(img, cam, 760, lerp(1150, 1560, q * q), 1.0, q * 3.5)
    gato(img, cam, 300, 1250, 120, tl, 'boss')
    if tl > D * 0.4: fx.ono(img, cam, 800, 1400, 'PLOFT!', tl - D * 0.4, 1.0)
    if tl > D * 0.5: F4.texto_impacto(img, 'ACABOU A NOVELA', tl - D * 0.5, YEL, 330, 110)

def s_mae_grita(img, tl, D, gt):
    LC.close(img, tl, MAE, 'chocada_mae', 0.42, 540, 840, bg=bg_red, talk=True, push=0.05, D=D)
    F4.balao(img, ID, 540, 290, 'MAS EU TAVA VENDO!', tl - 0.08, (-0.2, 1), 70, shout=True, col=YEL)

def s_gato_ignora(img, tl, D, gt):
    g_close('boss', bg=bg_lilas, paws='one', look=(-0.8, 0), txt='E DAÍ?', txt_y=300)(img, tl, D, gt)

def s_mesa(img, tl, D, gt):
    """o gato na cabeceira da mesa, de guardanapo, com o cardápio."""
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_mesa(img, cam, tl)
    rrect(img, cam, 380, 900, 700, 1300, 30, hexc('#7a4a2a'), INK, 8)
    gato(img, cam, 540, 1000, 120, tl, 'boss', napkin=True, paws='one')
    rrect(img, cam, 700, 760, 1000, 1080, 14, CREAM, INK, 6)
    text(img, 'CARDÁPIO', *cam.p(850, 820), 'black', int(40 * cam.z), INK, 0)
    text(img, 'SACHÊ', *cam.p(850, 920), 'black', int(52 * cam.z), hexc('#7a4ad0'), 0)
    text(img, 'SACHÊ', *cam.p(850, 1010), 'black', int(52 * cam.z), hexc('#7a4ad0'), 0)
    F4.circulo(img, cam, 850, 960, 190, tl - 0.4)

def s_saches(img, tl, D, gt):
    """os sachês caindo nos pratos, um por um."""
    cam = push_in(tl, D, 0.05, 540, 1300)
    bg_mesa(img, cam, tl)
    for k, (x, y) in enumerate(((280, 1380), (540, 1340), (800, 1380))):
        q = clamp((tl - k * 0.22) / 0.25)
        if q > 0:
            sache(img, cam, x, lerp(200, y - 90, back_out(q, 1.6)), 0.75, 0)
            if q >= 1: fx.ono(img, cam, x, y - 300, 'PLOFT!', tl - k * 0.22 - 0.25, 0.6)
    if tl > 0.7: F4.texto_impacto(img, 'PRA TODO MUNDO', tl - 0.7, YEL, 420, 115)

def s_pipo_nojo(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'nojo', 0.44, 540, 840, bg=bg_lilas, push=0.05, D=D)
    sache(img, ID, 860, 1550, 0.9, 0.2)
    F4.balao(img, ID, 540, 290, 'SACHÊ?!', tl - 0.08, (0.2, 1), 80, shout=True, col=YEL)

def s_pai_come(img, tl, D, gt):
    LC.close(img, tl, PAI, 'happy', 0.42, 540, 840, bg=bg_warm, talk=True, push=0.05, D=D, extras=('faisca',))
    sache(img, ID, 210, 1520, 0.8, -0.3)
    F4.balao(img, ID, 540, 290, 'GOSTOSINHO...', tl - 0.1, (0.2, 1), 70)

def s_mae_nojo(img, tl, D, gt):
    LC.close(img, tl, MAE, 'nojo', 0.42, 540, 840, bg=bg_lilas, push=0.06, D=D)
    fx.ono(img, ID, 540, 300, 'ECA!', tl - 0.1, 1.0)

def s_relogio(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 540, 900)
    img[:] = hexc('#141833')
    rrect(img, cam, 170, 640, 910, 1100, 50, hexc('#2b2f3a'), INK, 10)
    rrect(img, cam, 220, 690, 860, 1050, 30, hexc('#0b0d18'))
    blink = (tl * 2) % 1 < 0.7
    text(img, '03:00' if blink else '03 00', *cam.p(540, 875), 'black', int(220 * cam.z), hexc('#ff4a4a'), 0)
    gato(img, cam, 540, 1420, 150, tl, 'boss', paws='one')
    fx.ono(img, cam, 820, 1250, 'MIAU!', tl - 0.3, 0.9)

def s_na_cara(img, tl, D, gt):
    """reunião em cima da sua cara: o Pipo dormindo e o gato sentado no rosto dele, de gravata."""
    LC.close(img, tl, 'pipo', 'sono', 0.44, 540, 1180, bg=bg_noite, push=0.04, D=D)
    gato(img, ID, 540, 560, 170, tl, 'boss', talk=True)
    F4.balao(img, ID, 540, 210, 'REUNIÃO!', tl - 0.1, (0, 1), 70, shout=True, col=YEL)

def s_familia_pijama(img, tl, D, gt):
    """a família de pijama, morta de sono, ouvindo o gato com o quadro da pauta."""
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_noite(img, cam, tl)
    rrect(img, cam, 560, 520, 1000, 960, 14, CREAM, INK, 7)
    text(img, 'PAUTA', *cam.p(780, 580), 'black', int(48 * cam.z), RED_C, 0)
    for k, it in enumerate(('1. RAÇÃO', '2. SACHÊ', '3. CARINHO')):
        text(img, it, *cam.p(780, 670 + k * 90), 'black', int(42 * cam.z), INK, 0)
    gato(img, cam, 300, 760, 120, tl, 'boss', talk=True, paws='one')
    chibi(img, cam, 200, 1900, 0.85, tl, **MAE, expr='sleep', pose='sit')
    chibi(img, cam, 520, 1900, 0.85, tl, **PAI, expr='sleep', pose='sit')
    T.tito(img, cam, 840, 1900, 0.72, tl, expr='sleep', pose='sit')
    fx.ono(img, cam, 540, 1250, 'ZZZ...', tl - 0.4, 0.8, col=CREAM)

def s_mesa_doc(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    img[:] = vgrad(hexc('#e9d3b0'), hexc('#cfae84'))
    rrect(img, cam, 120, 300, 960, 700, 20, hexc('#a8742e'), INK, 10)
    text(img, 'DIRETORIA', *cam.p(540, 500), 'black', int(90 * cam.z), CREAM, 8, INK)
    gato(img, cam, 540, 1000, 140, tl, 'boss', paws='one')
    rect(img, cam, 40, 1250, 1040, 1420, hexc('#7a4a2a'), INK, 9)
    rect(img, cam, 40, 1420, 1040, 1900, hexc('#6a3e22'), INK, 9)
    for k in range(4): rrect(img, cam, 150 + k * 22, 1120 - k * 26, 450 + k * 22, 1250 - k * 26, 6, hexc('#fffaf0'), INK, 5)
    if tl > 0.4: fx.ono(img, cam, 800, 1150, 'TUM!', tl - 0.4, 0.7)

def s_carimbo(img, tl, D, gt):
    """insert: a pata carimba o documento da casa."""
    cam = push_in(tl, D, 0.06, 540, 1000)
    img[:] = hexc('#6a3e22')
    papel(img, cam, 540, 1000, 1.1)
    k = tl - 0.35
    if k < 0:
        py = lerp(300, 1240, ease_io(clamp(tl / 0.35)))
        limb(img, cam, (540, -200), (540, py - 60), hexc(GATO), 180, 8)
        poly(img, cam, ellipse_pts(540, py, 120, 100), hexc(GATO_L), INK, 8)
    else:
        pata_print(img, cam, 540, 1260, 95, a=min(1, 0.4 + k * 3))
        if k < 0.25:
            limb(img, cam, (540, -200), (540, 1180 - 600 * k), hexc(GATO), 180, 8)
            poly(img, cam, ellipse_pts(540, 1240 - 600 * k, 120, 100), hexc(GATO_L), INK, 8)
        fx2.stamp(img, cam, 560, 600, 'ASSINADO', k - 0.1, s=0.85)

def s_dia5_close(img, tl, D, gt):
    g_close('boss', bg=bg_boss, crown=True, extras=('brilho_olho',), paws='one', txt='COM A PATA', txt_y=260)(img, tl, D, gt)

def s_sala_noite(img, tl, D, gt):
    """virada: a casa em silêncio, a família dormindo no sofá; o gato sozinho, olhando pra eles."""
    cam = push_in(tl, D, 0.05, 540, 1300)
    bg_sala_off(img, cam, tl)
    chibi(img, cam, 260, 1760, 0.85, tl, **MAE, expr='sleep', pose='sit')
    chibi(img, cam, 560, 1760, 0.85, tl, **PAI, expr='sleep', pose='sit')
    T.tito(img, cam, 830, 1760, 0.7, tl, expr='sleep', pose='sit')
    def lua(L, s_): circle(L, s_(cam), (540, 1300), 520, hexc('#2a3060'))
    alpha_draw(img, lua, 0.25)
    gato(img, cam, 540, 1060, 95, tl, 'plead', tie=True, crown=False, wag=0.3)
    if tl > 0.6: fx.emoji(img, cam, 700, 900, 'question', 1.0, tl)

def s_pede(img, tl, D, gt):
    def bgl(i, c, t):
        bg_sala_off(i, c, t); soft(i, c, (540, 800), 700, hexc('#ffd98a'), 0.35)
    g_close('plead', bg=bgl, tie=False)(img, tl, D, gt)

def s_carinho_aqui(img, tl, D, gt):
    g_close('plead', bg=bg_rosa, tie=False, paws='up', talk=True, balao='FAZ CARINHO AQUI, Ó.', by=230, cy=860)(img, tl, D, gt)

def s_carinho(img, tl, D, gt):
    """a mão do Pipo faz carinho na cabeça; o gato derrete."""
    def f(img2, tl2, D2, gt2):
        g_close('happy', bg=bg_rosa, tie=False, extras=('coracoes',), cy=900)(img2, tl2, D2, gt2)
    f(img, tl, D, gt)
    hx = 540 + 90 * math.sin(tl * 7)
    mao_pipo(img, ID, hx, 440, 1.2, 1)
    F4.emoji_burst(img, ID, 540, 700, 'heart', tl - 0.2)
    fx.ono(img, ID, 820, 1550, 'RON RON', tl - 0.3, 0.8)

def s_cta(img, tl, D, gt):
    fase = int(max(0.0, tl - 1.4) / 1.0) if tl > 1.4 else -1
    bgs = [bg_warm, bg_lilas, bg_boss, bg_rosa]
    (bg_rosa if fase < 0 else bgs[fase % 4])(img, push_in(tl, D + 2, 0.04), tl)
    gato(img, ID, 540, 560, 210, tl, 'happy' if fase % 2 else 'boss', tie=True, crown=fase >= 0 and fase % 2 == 0, talk=fase >= 0 and fase % 2 == 1)
    if fase >= 0 and fase % 2 == 1: fx.ono(img, ID, 860, 330, 'MIAU!', tl - 1.4 - fase, 0.9)
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.18, prompt=f'COMENTA "{WORD}"', y=1080, skin=GATO_L, sleeve=GATO)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.0, 'quente', s_open, True), (0.7, 'quente', s_retrato, False), (0.5, 'quente', s_pipo('shock', 'O GATO?!'), True)],
 [(0.5, 'noite', s_dia(1, 'O SOFÁ'), False), (1.1, 'noite', s_sofa, False), (0.9, 'noite', s_familia_chao, False),
  (0.6, 'quente', g_close('boss', bg=bg_boss, crown=True, extras=('brilho_olho',)), True), (0.45, 'quente', s_pipo('sad', 'E A GENTE?', bg_rosa, False), True)],
 [(0.5, 'noite', s_dia(2, 'O CONTROLE'), False), (1.0, 'noite', s_controle_pata, False), (1.0, 'noite', s_controle_cai, False)],
 [(1.0, 'drama', s_mae_grita, True), (0.6, 'quente', s_gato_ignora, True)],
 [(0.5, 'noite', s_dia(3, 'O JANTAR', bg_mesa), False), (1.0, 'quente', s_mesa, False), (0.9, 'quente', s_saches, False), (0.7, 'quente', s_pipo_nojo, True)],
 [(1.0, 'quente', s_pai_come, True), (0.6, 'quente', s_mae_nojo, True)],
 [(0.5, 'noite', s_dia(4, 'A REUNIÃO', bg_noite), False), (0.7, 'noite', s_relogio, False), (1.1, 'noite', s_na_cara, True), (0.9, 'noite', s_familia_pijama, False)],
 [(0.5, 'noite', s_dia(5, 'OS DOCUMENTOS', bg_doc), False),
  (0.9, 'quente', s_mesa_doc, False), (1.0, 'quente', s_carimbo, False), (0.6, 'quente', s_dia5_close, True)],
 [(1.3, 'noite', s_sala_noite, False), (0.6, 'noite', s_olhos_gato, True), (0.9, 'noite', s_pede, True)],
 [(1.0, 'quente', s_carinho_aqui, True), (0.8, 'quente', s_carinho, True)],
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
