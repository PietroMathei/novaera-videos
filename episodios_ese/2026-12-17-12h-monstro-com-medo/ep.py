"""Formato 'E se...?' — 17/12 12h 'E se o monstro de baixo da cama tivesse medo de você?'. Storyboard + desenho de cada plano.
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
import lib_fx4 as F4, lib_close as LC
import tito as T
from scenes8 import soft
from roteiro import TITLE, WORD

YEL = hexc('#ffd84a'); RED_C = hexc('#e3252d')
MON = '#8a6ad8'; MON_MAE = '#d66fae'
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'

# ------------------------------------------------------------------ o monstro (desenho próprio)
def monstro(img, cam, x, y, R, t, expr='scared', talk=False, col=MON, mom=False, arms='up', shake=None, look=(0.0, 0.0)):
    """monstrinho peludo redondo, com chifrinhos e dentinhos. (x, y) = centro do corpo, R = raio."""
    if shake is None: shake = expr in ('scared', 'panic')
    if shake: x += 0.012 * R * math.sin(t * 53); y += 0.008 * R * math.cos(t * 41)
    c = hexc(col); cd = lerpc(c, INK, 0.25); cl = lerpc(c, CREAM, 0.45)
    ow = max(3, R * 0.03)
    # pés
    for sx in (-1, 1): poly(img, cam, ellipse_pts(x + sx * R * 0.45, y + R * 0.95, R * 0.28, R * 0.14), cd, INK, ow)
    # braços
    for sx in (-1, 1):
        a = (x + sx * R * 0.85, y + R * 0.1)
        if arms == 'up': b = (x + sx * R * 1.25, y - R * 0.55 + 0.05 * R * math.sin(t * 20 + sx))
        elif arms == 'face': b = (x + sx * R * 0.55, y - R * 0.05)
        elif arms == 'pray': b = (x + sx * R * 0.12, y + R * 0.35)
        else: b = (x + sx * R * 1.1, y + R * 0.55)
        limb(img, cam, a, b, c, R * 0.22, ow)
        circle(img, cam, b, R * 0.14, c, INK, ow)
    # chifrinhos
    for sx in (-1, 1):
        poly(img, cam, [(x + sx * R * 0.35, y - R * 0.82), (x + sx * R * 0.62, y - R * 0.7), (x + sx * R * 0.6, y - R * 1.22)], hexc('#f3e6c8'), INK, ow)
    # corpo peludo (borda com tufinhos)
    pts = []
    for i in range(72):
        a = i / 72 * 2 * math.pi
        r = 1 + 0.045 * math.sin(a * 14 + 0.6)
        pts.append((x + math.cos(a) * R * 1.0 * r, y + math.sin(a) * R * 0.95 * r))
    poly(img, cam, pts, c, INK, ow * 1.3)
    poly(img, cam, ellipse_pts(x, y + R * 0.42, R * 0.6, R * 0.42), cl)
    # pelinhos na barriga
    for k in range(5): line(img, cam, (x - R * 0.3 + k * R * 0.15, y + R * 0.28), (x - R * 0.33 + k * R * 0.15, y + R * 0.38), cd, ow * 0.8)
    # mãe: laço + cílios
    if mom:
        for sx in (-1, 1): poly(img, cam, [(x, y - R * 0.95), (x + sx * R * 0.42, y - R * 1.2), (x + sx * R * 0.42, y - R * 0.72)], hexc('#ffd84a'), INK, ow)
        circle(img, cam, (x, y - R * 0.95), R * 0.1, hexc('#ffd84a'), INK, ow)
    # olhos
    ey = y - R * 0.2
    lx, ly = look
    for sx in (-1, 1):
        ex = x + sx * R * 0.36
        if expr == 'sleepy':
            poly(img, cam, ellipse_pts(ex, ey, R * 0.25, R * 0.25), CREAM, INK, ow)
            poly(img, cam, ellipse_pts(ex, ey - R * 0.1, R * 0.27, R * 0.17), cd, INK, ow)  # pálpebra pesada
            circle(img, cam, (ex, ey + R * 0.1), R * 0.07, INK)
            continue
        if expr == 'happy':
            polyline(img, cam, ellipse_pts(ex, ey + R * 0.05, R * 0.18, R * 0.14, 0, 12, math.pi, 2 * math.pi), INK, ow * 1.6)
            continue
        er = R * (0.3 if expr in ('scared', 'panic', 'shout') else 0.27)
        poly(img, cam, ellipse_pts(ex, ey, er, er * 1.08), CREAM, INK, ow)
        if expr == 'plead':
            circle(img, cam, (ex + lx * er * 0.2, ey + er * 0.15), er * 0.62, hexc('#2b2140'))
            circle(img, cam, (ex - er * 0.18, ey - er * 0.05), er * 0.22, CREAM)
            circle(img, cam, (ex + er * 0.2, ey + er * 0.35), er * 0.1, CREAM)
        elif expr == 'angry' or expr == 'shout':
            circle(img, cam, (ex + lx * er * 0.3, ey + er * 0.1), er * 0.32, INK)
            circle(img, cam, (ex - er * 0.08, ey - er * 0.05), er * 0.1, CREAM)
        else:
            pr = er * (0.18 if expr in ('scared', 'panic') else 0.32)
            circle(img, cam, (ex + lx * er * 0.3, ey + ly * er * 0.3), pr, INK)
            circle(img, cam, (ex - pr * 0.3, ey - pr * 0.35), pr * 0.35, CREAM)
        # sobrancelha
        if expr in ('scared', 'panic', 'plead', 'worried'):
            line(img, cam, (ex - sx * R * 0.05, ey - er * 1.25), (ex + sx * R * 0.2, ey - er * 1.05), INK, ow * 1.4)
        elif expr in ('angry', 'shout'):
            line(img, cam, (ex - sx * R * 0.2, ey - er * 1.35), (ex + sx * R * 0.12, ey - er * 1.0), INK, ow * 1.6)
        if mom: line(img, cam, (ex + sx * er * 0.8, ey - er * 0.7), (ex + sx * er * 1.15, ey - er * 1.05), INK, ow)
    # boca
    my = y + R * 0.18
    op = (0.5 + 0.5 * math.sin(t * 22)) if talk else 0.0
    if expr in ('scared', 'panic', 'shout') or talk:
        h = R * (0.1 + 0.18 * op + (0.12 if expr in ('panic', 'shout') else 0))
        poly(img, cam, ellipse_pts(x, my + h * 0.4, R * 0.22, h), hexc('#5a1d3a'), INK, ow)
        for sx in (-1, 1): poly(img, cam, [(x + sx * R * 0.1 - R * 0.04, my - h * 0.5), (x + sx * R * 0.1 + R * 0.04, my - h * 0.5), (x + sx * R * 0.1, my - h * 0.5 + R * 0.09)], CREAM, INK, ow * 0.6)
    elif expr == 'sleepy' or expr == 'plead' or expr == 'worried':
        polyline(img, cam, [(x - R * 0.18, my + R * 0.04), (x - R * 0.06, my - R * 0.02), (x + R * 0.06, my + R * 0.04), (x + R * 0.18, my - R * 0.02)], INK, ow * 1.3)
        for sx in (-1, 1): poly(img, cam, [(x + sx * R * 0.1 - R * 0.035, my), (x + sx * R * 0.1 + R * 0.035, my), (x + sx * R * 0.1, my + R * 0.08)], CREAM, INK, ow * 0.6)
    else:
        polyline(img, cam, ellipse_pts(x, my - R * 0.05, R * 0.2, R * 0.14, 0, 12, 0.2, math.pi - 0.2), INK, ow * 1.4)
        for sx in (-1, 1): poly(img, cam, [(x + sx * R * 0.1 - R * 0.035, my + R * 0.07), (x + sx * R * 0.1 + R * 0.035, my + R * 0.07), (x + sx * R * 0.1, my + R * 0.15)], CREAM, INK, ow * 0.6)
    # bochechas
    for sx in (-1, 1):
        def bl(L, s_, sx=sx): poly(L, s_(cam), ellipse_pts(x + sx * R * 0.62, y + R * 0.08, R * 0.12, R * 0.07), hexc('#ff8fb0'))
        alpha_draw(img, bl, 0.5)
    return dict(head=(x, y - R * 0.05), r=R * 0.85)

def m_close(expr, bg=None, extras=(), talk=False, col=MON, mom=False, arms='up', fill=0.42, balao=None, shout=False, by=300, cy=900, txt=None):
    def f(img, tl, D, gt):
        z = 1 + 0.05 * ease_io(clamp(tl / max(D, 1e-3)))
        lay = list(extras)
        sh = (8 * math.sin(tl * 47), 6 * math.cos(tl * 39)) if 'tremor' in lay else (0, 0)
        cam = Cam(z, sh[0], sh[1], 540, cy)
        (bg or bg_sob_cama)(img, Cam(1 + 0.02 * ease_io(clamp(tl / D)), 0, 0, 540, 900), tl)
        if 'linhas_choque' in lay: fx2.focus_lines(img, ID, tl, 540, cy, 70, 520, '#2a211c', 0.7)
        R = fill * H / 2
        a = monstro(img, cam, 540, cy, R, tl, expr, talk, col, mom, arms)
        LC.overlay(img, cam, a, tl, lay)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), 70, shout=shout, col=YEL if shout else CREAM)
        if txt: F4.texto_impacto(img, txt, tl - 0.35, YEL, 1560, 130)
    return f

# ------------------------------------------------------------------ fundos
def bg_sob_cama(img, cam, t):
    """visão por baixo da cama: estrado em cima, chão de madeira, poeira e uma meia perdida."""
    img[:] = vgrad(hexc('#1c1830'), hexc('#3a2b3a'))
    for k in range(9):
        y0 = 1150 + k * k * 14
        line(img, cam, (-60, y0), (W + 60, y0), hexc('#4a3640'), 6)
    for k in range(-6, 7):
        line(img, cam, (540 + k * 40, 1150), (540 + k * 260, H + 80), hexc('#43303a'), 5)
    rect(img, cam, -60, -60, W + 60, 260, hexc('#2a1f2e'), INK, 8)
    for k in range(7): rect(img, cam, -40 + k * 170, 200, 60 + k * 170, 290, hexc('#5a3e34'), INK, 6)
    rect(img, cam, -60, 270, W + 60, 300, hexc('#1a1422'))
    soft(img, cam, (540, 900), 700, hexc('#7a6ad8'), 0.18)
    poly(img, cam, ellipse_pts(170, 1640, 90, 34, -0.2), hexc('#e9e2d2'), INK, 5)
    for k in range(4):
        circle(img, cam, (880 + 30 * math.sin(k * 2.3), 1560 + k * 22), 26 + k * 3, hexc('#6a5a6a'))

def bg_quarto(img, cam, t): SETS['quarto_infantil'](img, cam, t, 'noite', 0)
def bg_quarto_dia(img, cam, t): SETS['quarto_infantil'](img, cam, t, 'dia', 0)
def bg_dark(img, cam, t): img[:] = vgrad(hexc('#1a1430'), hexc('#3a1e4a')); fx2.focus_lines(img, ID, t, 540, 900, 60, 560, '#000000', 0.5)
def bg_warm(img, cam, t): fx.sunburst(img, t, '#f7c46a', '#ffe3a0')
def bg_lilas(img, cam, t): fx.sunburst(img, t, '#b9a0f0', '#ddd0ff')

def abajur(img, cam, x, y, s, on=1.0, t=0.0):
    """abajurzinho (y = base)."""
    if on > 0: soft(img, cam, (x, y - 260 * s), 520 * s, hexc('#ffd98a'), 0.55 * on)
    rrect(img, cam, x - 70 * s, y - 30 * s, x + 70 * s, y, 12 * s, hexc('#6a4a8a'), INK, 6 * s)
    line(img, cam, (x, y - 30 * s), (x, y - 190 * s), hexc('#3a2b3a'), 14 * s)
    col = lerpc(hexc('#c9b48a'), hexc('#fff0b0'), on)
    poly(img, cam, [(x - 70 * s, y - 180 * s), (x + 70 * s, y - 180 * s), (x + 110 * s, y - 330 * s) if False else (x + 45 * s, y - 320 * s), (x - 45 * s, y - 320 * s)], col, INK, 6 * s)

def chinelo(img, cam, x, y, s, col='#4f8cff'):
    poly(img, cam, ellipse_pts(x, y, 230 * s, 95 * s, -0.12), hexc(col), INK, 7 * s)
    poly(img, cam, ellipse_pts(x, y - 8 * s, 205 * s, 76 * s, -0.12), lerpc(hexc(col), CREAM, 0.35))

def pipo_dorme(img, cam, x, y, s, t, ronco=0.0):
    """Pipo dormindo na cama, coberta até o peito. (x, y) = pé da cama."""
    rect(img, cam, x - 430 * s, y - 230 * s, x + 430 * s, y, hexc('#7a5440'), INK, 8 * s)
    rrect(img, cam, x - 470 * s, y - 520 * s, x - 400 * s, y, 14 * s, hexc('#7a5440'), INK, 8 * s)
    rrect(img, cam, x - 390 * s, y - 330 * s, x - 170 * s, y - 220 * s, 40 * s, CREAM, INK, 6 * s)
    tmp = np.zeros_like(img)
    hd = T.tito(tmp, ID, 540, 1500, 1.0, t, expr='sleep', pose='idle')['head']
    tx, ty = cam.p(x - 250 * s, y - 320 * s)   # travesseiro
    M = cv2.getRotationMatrix2D(hd, 90, 1.25 * s * cam.z)  # deitado, cabeça pra esquerda
    M[0, 2] += tx - hd[0]; M[1, 2] += ty - hd[1]
    lay = cv2.warpAffine(tmp, M, (W, H)); m = lay.max(axis=2) > 0; img[m] = lay[m]
    bounce = 10 * s * abs(math.sin(t * 9)) * ronco
    rrect(img, cam, x - 330 * s, y - 300 * s - bounce, x + 430 * s, y - 150 * s, 40 * s, hexc('#4f8cff'), INK, 7 * s)
    for k in range(4): circle(img, cam, (x - 150 * s + k * 160 * s, y - 230 * s - bounce), 18 * s, hexc('#ffd84a'))

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto do monstro GRANDE (~42%), apavorado debaixo da cama + título. O último quadro repete este."""
    m_close('scared', extras=('suor',), cy=1010)(img, tl, D + 1, gt)
    F4.ese_title(img, ID, tl + 0.6, TITLE, 300)

def s_pipo_olha(img, tl, D, gt):
    """Pipo de cabeça pra baixo espiando debaixo da cama, sorrindo."""
    bg_sob_cama(img, push_in(tl, D, 0.04), tl)
    q = ease_out(clamp(tl / 0.35))
    a = LC.close(img, tl, 'pipo', 'happy', 0.4, 540, 640 - 300 * (1 - q), bg=lambda i, c, t: None, push=0.04, D=D)
    F4.balao(img, ID, 540, 1180, 'OI!', tl - 0.3, (0, -1), 90)

def s_olhos_escuro(img, tl, D, gt):
    img[:] = hexc('#0c0a16')
    cam = push_in(tl, D, 0.08, 540, 900)
    for sx in (-1, 1):
        ex = 540 + sx * 120 + 6 * math.sin(tl * 50)
        poly(img, cam, ellipse_pts(ex, 900, 80, 90), CREAM, INK, 6)
        circle(img, cam, (ex, 905), 18, INK)
    fx.ono(img, cam, 540, 560, 'TREM TREM', tl - 0.1, 0.9, col=CREAM)

def s_socorro(img, tl, D, gt):
    m_close('panic', extras=('linhas_choque', 'tremor', 'suor'), talk=True, balao='SOCORRO!', shout=True)(img, tl, D, gt)

def s_foge(img, tl, D, gt):
    cam = push_in(tl, D, 0.04)
    bg_quarto(img, cam, tl)
    fx2.speedlines(img, ID, tl, True, 22, 3, '#ffffff', 0.55)
    q = clamp(tl / (D * 0.8))
    monstro(img, cam, lerp(1300, -250, ease_io(q)), 1450 - 60 * abs(math.sin(tl * 14)), 190, tl, 'panic', True, arms='up')
    T.tito(img, cam, 820, 1850, 1.2, tl, expr='shock', pose='idle')
    fx.ono(img, cam, 400, 700, 'VRUUM!', tl - 0.2, 1.0)

def s_dia(n, sub=None, bg=None, tod='noite'):
    def f(img, tl, D, gt):
        (bg or bg_quarto)(img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_interruptor(img, tl, D, gt):
    on = tl > 0.35
    img[:] = hexc('#f3e2b0') if on else hexc('#2a2440')
    cam = push_in(tl, D, 0.06)
    rrect(img, cam, 380, 640, 700, 1120, 30, CREAM, INK, 8)
    ang = -0.35 if on else 0.35
    rrect(img, cam, 495, 800 - 90 * (1 if on else -0.2), 585, 960 - 90 * (1 if on else -0.2), 20, hexc('#e9e2d2'), INK, 6)
    q = ease_out(clamp(tl / 0.3))
    limb(img, cam, (1250, 1500), (lerp(1000, 640, q), lerp(1300, 880, q)), hexc(PIPO_SLEEVE), 170, 8)
    poly(img, cam, ellipse_pts(lerp(950, 600, q), lerp(1250, 860, q), 95, 75), hexc(PIPO_SKIN), INK, 7)
    if on:
        fx3.color_flash(img, tl - 0.35, '#fff3c9', 0.35, 0.7)
        fx.ono(img, cam, 540, 420, 'CLIC!', tl - 0.35, 1.0)

def s_chinelo(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    bg_quarto_dia(img, cam, tl)
    q = ease_out(clamp(tl / 0.35))
    monstro(img, cam, lerp(200, 560, q), lerp(1500, 1420 + 40 * q, q), 120 * (1 - 0.35 * q), tl, 'scared', arms='down')
    chinelo(img, cam, 560, 1520, 1.3)
    rrect(img, cam, 420, 1430, 700, 1490, 24, hexc('#2f5fc0'), INK, 6)
    fx.ono(img, cam, 760, 1150, 'ZIP!', tl - 0.1, 0.8)
    if tl > 0.5: F4.texto_impacto(img, 'NO CHINELO', tl - 0.5, YEL, 520, 130)

def s_chinelo_macro(img, tl, D, gt):
    bg_warm(img, ID, tl)
    cam = push_in(tl, D, 0.07, 540, 1000)
    sh = 10 * math.sin(tl * 48)
    # olhinhos tremendo por cima da tira do chinelo
    for sx in (-1, 1):
        poly(img, cam, ellipse_pts(540 + sx * 120 + sh, 900, 95, 105), CREAM, INK, 7)
        circle(img, cam, (540 + sx * 120 + sh, 915), 22, INK)
        line(img, cam, (540 + sx * 60 + sh, 760), (540 + sx * 200 + sh, 790), INK, 10)
    poly(img, cam, ellipse_pts(540, 1180, 640, 260), hexc('#4f8cff'), INK, 9)
    rrect(img, cam, 120, 960, 960, 1090, 50, hexc('#2f5fc0'), INK, 8)
    fx.emoji(img, cam, 850, 700, 'sweat', 1.4, tl)

def s_ronco(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['quarto_madrugada'](img, cam, tl, 'noite', 1, '02:00')
    pipo_dorme(img, cam, 560, 1600, 1.0, tl, 1.0)
    fx.ono(img, cam, 760, 700, 'RONC!', tl - 0.1, 1.1)
    fx.ono(img, cam, 330, 560, 'RONC!', tl - 0.55, 1.3)

def s_armario(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    img[:] = hexc('#181430')
    rect(img, cam, 160, 300, 920, 1750, hexc('#6a4a3a'), INK, 9)
    rect(img, cam, 200, 340, 880, 1710, hexc('#1a1220'))
    line(img, cam, (200, 520), (880, 520), hexc('#8a6a5a'), 12)
    for k in range(5): line(img, cam, (260 + k * 120, 520), (250 + k * 120, 760), hexc('#5a7ad0' if k % 2 else '#d06a5a'), 40)
    q = ease_out(clamp(tl / 0.4))
    monstro(img, cam, 540, 1350, 260, tl, 'scared', arms='down')
    rrect(img, cam, 330, 1450, 750, 1580, 50, CREAM, INK, 7)  # travesseiro abraçado
    # porta fechando
    rect(img, cam, 880 - 340 * q, 300, 920, 1750, hexc('#7a5a48'), INK, 9)
    if tl > 0.45: F4.texto_impacto(img, 'DE TANTO MEDO', tl - 0.45, YEL, 330, 110)

def s_dia3_pipo(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'shock', 0.44, 540, 860, bg=bg_quarto, push=0.05, D=D, talk=True)
    F4.balao(img, ID, 540, 300, 'MÃÃÃE!', tl - 0.08, (0.2, 1), 90, shout=True, col=YEL)

def s_dia3_mon(img, tl, D, gt):
    m_close('panic', extras=('tremor',), talk=True, balao='MAMÃÃÃE!', shout=True)(img, tl, D, gt)

def s_duas_maes(img, tl, D, gt):
    """mãe do monstro puxando o filho pelo braço de baixo da cama."""
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_quarto(img, cam, tl)
    rect(img, cam, -60, 1080, W + 60, 1260, hexc('#7a5440'), INK, 8)
    rect(img, cam, -60, 1260, W + 60, 1300, hexc('#1a1422'))
    q = ease_out(clamp(tl / 0.6))
    monstro(img, cam, lerp(820, 640, q), 1560, 240, tl, 'scared', arms='up')
    monstro(img, cam, 260, 1450, 330, tl, 'angry', talk=tl < 1.0, col=MON_MAE, mom=True, arms='down', shake=False)
    if tl > 0.5: F4.texto_impacto(img, 'É SÓ UMA CRIANÇA!', tl - 0.5, YEL, 600, 110)

_FOTO = []
def _foto_pipo():
    if not _FOTO:
        tmp = np.zeros((H, W, 3), np.uint8)
        LC.close(tmp, 0.0, 'pipo', 'happy', 0.42, 540, 820, bg=bg_warm)
        _FOTO.append(tmp[380:1420, 120:960].copy())
    return _FOTO[0]

def s_reuniao(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['corredor_escuro'](img, cam, tl, 'noite', 0)
    # quadro com a foto do Pipo
    rrect(img, cam, 200, 300, 880, 860, 20, hexc('#2f4a3a'), hexc('#7a5440'), 16)
    rrect(img, cam, 400, 380, 680, 700, 8, CREAM, INK, 6)
    ph = _foto_pipo()
    x0, y0 = cam.p(410, 390); x1, y1 = cam.p(670, 690)
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    if x1 > x0 and y1 > y0 and x0 >= 0 and y0 >= 0 and x1 <= W and y1 <= H: img[y0:y1, x0:x1] = cv2.resize(ph, (x1 - x0, y1 - y0))
    rrect(img, cam, 360, 700, 720, 860, 0, hexc('#2f4a3a'))
    text(img, 'ELE', *cam.p(540, 790), 'black', int(70 * cam.z), CREAM, 0)
    F4.circulo(img, cam, 540, 540, 200, tl - 0.3)
    # mesa e monstros
    rrect(img, cam, 60, 1350, 1020, 1480, 30, hexc('#6a4a3a'), INK, 8)
    for k, (x, col) in enumerate(((180, '#5fb36a'), (420, '#e9944a'), (660, '#4f8cff'), (900, MON))):
        monstro(img, cam, x, 1300 - 25 * abs(math.sin(tl * 6 + k)), 130, tl + k, 'scared' if k % 2 else 'worried', talk=(int(tl * 3) % 4 == k), col=col, arms='down', shake=False)
    rrect(img, cam, 60, 1400, 1020, 1480, 30, hexc('#6a4a3a'), INK, 8)
    fx.ono(img, cam, 820, 1100, 'BLÁ BLÁ', tl - 0.4, 0.7, col=CREAM)

def s_reuniao_close(img, tl, D, gt):
    m_close('worried', bg=bg_dark, col='#5fb36a', arms='face', balao='ELE RONCA!', talk=True)(img, tl, D, gt)

def s_placa(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    img[:] = hexc('#1e1a34')
    rect(img, cam, 220, 160, 860, 1800, hexc('#c98a5a'), INK, 10)
    for k in range(2): rrect(img, cam, 290, 260 + k * 700, 790, 860 + k * 700, 20, hexc('#b77a4c'), INK, 6)
    circle(img, cam, (790, 1000), 28, hexc('#c9a24a'), INK, 5)
    q = back_out(clamp((tl - 0.15) / 0.3), 2.0)
    if tl > 0.15:
        c = Cam(cam.z * max(0.05, q), cam.ox, cam.oy, 540, 700)
        rrect(img, c, 160, 470, 920, 930, 20, hexc('#ffd84a'), INK, 10)
        rrect(img, c, 190, 500, 890, 900, 12, hexc('#ffd84a'), INK, 4)
        text(img, 'CUIDADO!', *c.p(540, 590), 'black', int(110 * c.z), hexc('#c9302c'), 0)
        text(img, 'MENINO', *c.p(540, 720), 'black', int(96 * c.z), INK, 0)
        text(img, 'ACORDADO', *c.p(540, 835), 'black', int(96 * c.z), INK, 0)
    # monstrinhos espiando da beira
    for k, (x, col) in enumerate(((150, '#5fb36a'), (930, '#4f8cff'))):
        monstro(img, cam, x, 1650, 150, tl + k, 'scared', col=col, arms='face')
    if tl > 0.5: fx.ono(img, cam, 540, 1250, 'TOC! TOC!', tl - 0.5, 0.9)

def s_pipo_placa(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'smug', 0.44, 540, 860, bg=bg_warm, push=0.05, D=D, extras=('brilho_olho',))
    F4.setinha_olha(img, ID, 620, 300, 'ACORDADO', tl - 0.2, 1)

def s_pipo_choque(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'shock', 0.44, 540, 860, bg=bg_lilas, push=0.05, D=D, extras=('linhas_choque',))
    F4.balao(img, ID, 540, 300, 'SÓ?!', tl - 0.08, (0.2, 1), 90, shout=True, col=YEL)

def s_mon_abajur(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    bg_sob_cama(img, cam, tl)
    abajur(img, cam, 820, 1650, 1.2, 1.0, tl)
    monstro(img, cam, 420, 1320, 260, tl, 'scared', arms='down')
    rrect(img, cam, 100, 1340, 760, 1700, 60, hexc('#ff9fb0'), INK, 8)  # cobertorzinho
    for k in range(4): circle(img, cam, (200 + k * 150, 1500), 22, hexc('#ffd84a'))
    if tl > 0.4: F4.texto_impacto(img, 'LUZ ACESA', tl - 0.4, YEL, 420, 140)

def s_pipo_dorme_close(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'sleep', 0.44, 540, 860, bg=lambda i, c, t: SETS['quarto_madrugada'](i, c, t, 'noite', 1, '03:00'), push=0.05, D=D)
    fx.ono(img, ID, 760, 380, 'RONC!', tl - 0.2, 1.0)

def s_pede(img, tl, D, gt):
    def bgl(i, c, t):
        bg_sob_cama(i, c, t); soft(i, c, (880, 1200), 700, hexc('#ffd98a'), 0.45)
    m_close('plead', bg=bgl, arms='pray', talk=True, balao='SÓ HOJE?', by=280)(img, tl, D, gt)

def s_abajur_insert(img, tl, D, gt):
    img[:] = hexc('#14102a')
    cam = push_in(tl, D, 0.07, 540, 1100)
    on = clamp((tl - 0.25) / 0.15)
    abajur(img, cam, 540, 1500, 2.4, on, tl)
    if on > 0: fx.ono(img, cam, 820, 500, 'CLIC!', tl - 0.25, 1.0)

def s_cta(img, tl, D, gt):
    bg_sob_cama(img, push_in(tl, D + 2, 0.04), tl)
    abajur(img, ID, 900, 1000, 0.9, 1.0, tl)
    monstro(img, ID, 540, 720, 230, tl, 'plead', arms='down')
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.18, prompt=f'COMENTA "{WORD}"', y=1080, skin=MON, sleeve=MON)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.0, 'noite', s_open, True), (0.6, 'noite', s_pipo_olha, True)],
 [(0.5, 'drama', s_olhos_escuro, False), (1.0, 'noite', s_socorro, True), (0.8, 'noite', s_foge, False)],
 [(0.5, 'noite', s_dia(1, 'A LUZ'), False), (0.6, 'quente', s_interruptor, False), (0.9, 'quente', s_chinelo, False), (0.6, 'quente', s_chinelo_macro, True)],
 [(0.5, 'noite', s_dia(2, 'O RONCO', lambda i, c, t: SETS['quarto_madrugada'](i, c, t, 'noite', 1, '02:00')), False), (0.9, 'noite', s_ronco, False),
  (1.0, 'noite', s_armario, False), (0.5, 'noite', m_close('sleepy', extras=('suor',), arms='down'), True)],
 [(0.45, 'noite', s_dia(3, 'A MÃE'), False), (0.8, 'quente', s_dia3_pipo, True), (0.8, 'noite', s_dia3_mon, True)],
 [(0.8, 'noite', m_close('shout', col=MON_MAE, mom=True, arms='down', talk=True, balao='FILHO, SAI DAÍ!', shout=True, bg=bg_lilas, extras=('veia',)), True),
  (1.0, 'noite', s_duas_maes, False), (0.45, 'quente', s_pipo_choque, True)],
 [(0.45, 'noite', s_dia(4, 'A REUNIÃO', lambda i, c, t: SETS['corredor_escuro'](i, c, t, 'noite', 0)), False), (1.2, 'noite', s_reuniao, False), (0.6, 'drama', s_reuniao_close, True)],
 [(0.45, 'noite', s_dia(5, 'A PLACA'), False), (1.2, 'noite', s_placa, False), (0.6, 'quente', s_pipo_placa, True)],
 [(1.0, 'quente', s_mon_abajur, False), (0.45, 'drama', s_olhos_escuro, False), (0.6, 'noite', s_pipo_dorme_close, True)],
 [(0.5, 'noite', s_abajur_insert, False), (1.0, 'quente', s_pede, True)],
 [(1.0, 'noite', s_cta, False), (0.06, 'noite', loop_end, True)],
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
