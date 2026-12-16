"""Formato 'E se...?' — 16/12 12h 'E se a sua mãe contasse até três de verdade?'. Storyboard + desenho de cada plano.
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
from roteiro import TITLE, WORD

MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
MAE_SKIN = '#e5a77f'; MAE_SLEEVE = '#d0577a'
PAI = dict(skin='media', hair='side', hair_col='preto', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
VIZ = dict(skin='escura', hair='afro', hair_col='preto', dress=True, shirt='#4fae7a', glasses=True, age=0.6, blink_seed=4)
YEL = hexc('#ffd84a')
RED_C = hexc('#e3252d')

def bg_sala(img, cam, t): SETS['sala_tv'](img, cam, t, 'noite', 0)
def bg_dark(img, cam, t): img[:] = vgrad(hexc('#2a1420'), hexc('#4a1e2a')); fx2.focus_lines(img, ID, t, 540, 900, 60, 560, '#000000', 0.5)
def bg_red(img, cam, t): fx.sunburst(img, t, '#c9302c', '#e8665a')
def bg_warm(img, cam, t): fx.sunburst(img, t, '#f2a0a8', '#f8d0c8')

# ------------------------------------------------------------------ desenhos próprios
def mao_conta(img, cam, x, y, s, n, t=0.0, skin=MAE_SKIN, sleeve=MAE_SLEEVE):
    """mão da mãe contando nos dedos; n fracionário = dedo meio levantado (2,5 / 2,75 / 2,9)."""
    limb(img, cam, (x + 40 * s, y + 520 * s), (x, y + 120 * s), hexc(sleeve), 170 * s, 8 * s)
    sk = hexc(skin)
    # polegar dobrado
    limb(img, cam, (x - 95 * s, y + 40 * s), (x - 30 * s, y - 10 * s), sk, 62 * s, 7 * s)
    for i, dx in enumerate((-60, 0, 60)):
        h = clamp(n - i)
        base = (x + dx * s, y - 60 * s)
        if h > 0.02:
            tip = (x + dx * s * 1.15, y - 60 * s - 260 * s * h)
            limb(img, cam, base, tip, sk, 58 * s, 7 * s)
            # unha
            if h > 0.3: poly(img, cam, ellipse_pts(tip[0], tip[1] + 6 * s, 16 * s, 20 * s), lerpc(sk, CREAM, 0.45))
    # anelar e mindinho dobrados
    circle(img, cam, (x + 118 * s, y - 40 * s), 32 * s, sk, INK, 6 * s)
    poly(img, cam, ellipse_pts(x, y + 20 * s, 150 * s, 120 * s), sk, INK, 7 * s)
    for k in range(3): line(img, cam, (x - 50 * s + k * 55 * s, y - 40 * s), (x - 40 * s + k * 55 * s, y - 70 * s), lerpc(sk, INK, 0.35), 4 * s)

def numerao(img, txt, k, col=YEL, y=520, size=260):
    if k < 0: return
    sh = 8 * math.sin(k * 55) * math.exp(-k * 5)
    text(img, txt, 540 + sh, y, 'black', size, col, 18, INK, scale=back_out(clamp(k / 0.18), 2.6) + 0.001, rot=-0.05)

def contagem(img, val, k=1.0, y=250, label='CONTAGEM DA MÃE'):
    """barra 0..3 que fica vermelha perto do 3."""
    rrect(img, ID, 120, y - 70, 960, y + 70, 30, hexc('#1f2333'), INK, 7)
    text(img, label, 540, y - 30, 'black', 40, CREAM, 0)
    rrect(img, ID, 160, y + 10, 920, y + 48, 18, hexc('#3a3f55'))
    q = clamp(val / 3)
    col = lerpc(hexc('#5fe08a'), RED_C, clamp((q - 0.5) / 0.4))
    if q > 0.01: rrect(img, ID, 160, y + 10, 160 + 760 * q, y + 48, 18, col)
    for m in (1, 2): line(img, ID, (160 + 760 * m / 3, y + 6), (160 + 760 * m / 3, y + 52), CREAM, 4)
    if q > 0.9 and (k * 6) % 1 < 0.5: polyline(img, ID, rrect_pts(116, y - 74, 964, y + 74, 32), RED_C, 8, True)

def cachorro(img, cam, x, y, s, t, expr='happy', mouth_item=None):
    """vira-lata caramelo (desenho próprio). (x, y) = patas no chão."""
    c = hexc('#d9944a'); cd = hexc('#b8743a'); cl = hexc('#f3d2a2')
    wag = math.sin(t * 16) * 0.5
    # rabo
    limb(img, cam, (x + 150 * s, y - 170 * s), (x + 230 * s + 40 * s * wag, y - 300 * s), c, 34 * s, 6 * s)
    # patas
    for dx in (-110, -60, 90, 140): limb(img, cam, (x + dx * s, y - 120 * s), (x + dx * s, y - 10 * s), c, 42 * s, 6 * s)
    # corpo
    poly(img, cam, ellipse_pts(x + 20 * s, y - 170 * s, 170 * s, 85 * s), c, INK, 7 * s)
    poly(img, cam, ellipse_pts(x - 10 * s, y - 140 * s, 90 * s, 45 * s), cl)
    # cabeça
    hx, hy = x - 170 * s, y - 280 * s
    for sx in (-1, 1): poly(img, cam, ellipse_pts(hx + sx * 75 * s, hy - 70 * s, 32 * s, 62 * s, sx * 0.4), cd, INK, 6 * s)
    poly(img, cam, ellipse_pts(hx, hy, 105 * s, 95 * s), c, INK, 7 * s)
    poly(img, cam, ellipse_pts(hx - 20 * s, hy + 40 * s, 62 * s, 42 * s), cl, INK, 5 * s)
    circle(img, cam, (hx - 30 * s, hy + 18 * s), 16 * s, INK)
    for sx in (-1, 1):
        ex = hx + sx * 40 * s - 10 * s
        if expr == 'scared':
            circle(img, cam, (ex, hy - 25 * s), 22 * s, CREAM, INK, 4 * s); circle(img, cam, (ex, hy - 25 * s), 7 * s, INK)
        else:
            circle(img, cam, (ex, hy - 25 * s), 13 * s, INK); circle(img, cam, (ex - 4 * s, hy - 30 * s), 4 * s, CREAM)
    if expr == 'scared': fx.emoji(img, cam, hx + 130 * s, hy - 120 * s, 'sweat', 1.2 * s, t)
    if mouth_item: mouth_item(img, cam, hx - 30 * s, hy + 70 * s)
    return (hx, hy)

def controle_remoto(img, cam, x, y, s=1.0):
    rrect(img, cam, x - 28 * s, y - 80 * s, x + 28 * s, y + 80 * s, 14 * s, hexc('#2b2f3a'), INK, 5 * s)
    circle(img, cam, (x, y - 50 * s), 12 * s, RED_C)
    for k in range(3): circle(img, cam, (x, y - 10 * s + k * 28 * s), 8 * s, hexc('#9aa0a8'))

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto da mãe GRANDE (~42% da altura), olhar fulminante + mão contando; o último quadro repete este."""
    LC.close(img, tl, MAE, 'fulminante', 0.42, 540, 800, bg=bg_sala, push=0.04, D=D + 1)
    mao_conta(img, ID, 860, 1560, 0.85, 1.0, tl)
    F4.ese_title(img, ID, tl + 0.6, TITLE, 250)  # já visível no 1º quadro

def s_hand_insert(img, tl, D, gt):
    fx.sunburst(img, tl, '#e8665a', '#f8b0a0')
    cam = push_in(tl, D, 0.06)
    n = min(3.0, 0.6 + tl * 3.2)
    mao_conta(img, cam, 540, 1250, 1.5, n, tl)
    numerao(img, '1, 2, 3...', tl - 0.1, YEL, 380, 150)

def s_mae_close(expr, extras=(), balao=None, talk=True, bg=None, fill=0.42, shout=False, num=None, num_k=0.15, hand=None):
    def f(img, tl, D, gt):
        LC.close(img, tl, MAE, expr, fill, 540, 820, bg=bg, extras=extras, talk=talk, push=0.05, D=D)
        if hand is not None: mao_conta(img, ID, 860, 1580, 0.8, hand, tl)
        if num: numerao(img, num, tl - num_k, YEL, 1450 if balao else 330, 220)
        if balao: F4.balao(img, ID, 540, 330, balao, tl - 0.12, (-0.3, 1), 72, shout=shout, col=YEL if shout else CREAM)
    return f

def s_pipo_close(expr, extras=(), balao=None, bg=None, shout=False):
    def f(img, tl, D, gt):
        LC.close(img, tl, 'pipo', expr, 0.44, 540, 820, bg=bg, extras=extras, talk=balao is not None, push=0.05, D=D)
        if balao: F4.balao(img, ID, 540, 300, balao, tl - 0.08, (0.2, 1), 76, shout=shout, col=YEL if shout else CREAM)
    return f

def s_dia(n, sub=None, bgset='sala_tv', tod='noite'):
    def f(img, tl, D, gt):
        SETS[bgset](img, push_in(tl, D, 0.05), tl, tod, 0)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_mae_conta_sala(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['sala_tv'](img, cam, tl, 'noite', 0)
    a = chibi(img, cam, 300, 1850, 1.55, tl, **MAE, expr='angry', pose='point', talk=tl < 0.5)
    numerao(img, '2', tl - 0.2, YEL, 520, 360)
    fx.emoji(img, cam, 760, 900, 'anger', 1.4, tl)

def s_pipo_pula(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['sala_tv'](img, cam, tl, 'noite', 0)
    q = clamp(tl / 0.45)
    y = 1560 - 420 * math.sin(math.pi * min(1, q)) if q < 1 else 1560
    x = lerp(700, 300, ease_out(q))
    fx2.speedlines(img, ID, tl, False, 20, 3, '#ffffff', 0.5)
    T.tito(img, cam, x, y, 1.3, tl, expr='shock', pose='jump' if q < 1 else 'salute')
    fx.ono(img, cam, 760, 640, 'VUPT!', tl - 0.15, 1.1)
    if tl > 0.6: F4.setinha_olha(img, ID, 600, 1000, 'NA HORA', tl - 0.6, 1)

def s_mae_meio(img, tl, D, gt):
    LC.close(img, tl, MAE, 'desconfiado', 0.4, 540, 760, push=0.05, D=D, talk=False)
    mao_conta(img, ID, 820, 1620, 0.85, lerp(2.0, 2.5, ease_out(clamp(tl / 0.6))), tl)
    numerao(img, '2 E MEIO', tl - 0.3, YEL, 250, 150)

def s_cachorro_cama(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['quarto'](img, cam, tl, 'dia', 3)
    q = ease_io(clamp(tl / (D * 0.7)))
    # lençol bagunçado -> esticado
    for k in range(6):
        ox = (1 - q) * 60 * math.sin(k * 2.1); oy = (1 - q) * 50 * math.cos(k * 1.7)
        poly(img, cam, ellipse_pts(340 + k * 95 + ox, 1170 + oy, 80, 60 + 30 * (1 - q)), hexc('#5f9fe0'), INK, 4)
    rrect(img, cam, 280, 1050, 280 + 600 * q, 1290, 26, hexc('#e9c0d8'), INK, 6)
    dx = 280 + 600 * q
    cachorro(img, cam, 620 + 300 * q, 1600, 0.95, tl, 'happy',
             mouth_item=lambda im, c, mx, my: line(im, c, (mx, my - 10), (dx, 1100), hexc('#e9c0d8'), 22))
    if q > 0.95: F4.texto_impacto(img, 'SOZINHO!', (tl - D * 0.7), YEL, 520, 140)
    fx.ono(img, cam, 820, 760, 'ZÁS!', tl - 0.2, 0.8)

def s_dog_close(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc8ff', '#c9ecff')
    cam = push_in(tl, D, 0.06, 540, 900)
    cachorro(img, cam, 700, 1500, 2.4, tl, 'scared')
    F4.balao(img, ID, 540, 330, 'AU! (SIM, SENHORA)', tl - 0.1, (0.3, 1), 60)

def s_olho_mae(img, tl, D, gt):
    LC.eyes_only(img, tl, MAE, 'fulminante', bg=bg_dark)
    numerao(img, '2 E 3/4', tl - 0.2, YEL, 330, 190)

def s_dia3_num(img, tl, D, gt):
    cam = fx2.shake_cam(ID, tl, 1.0, 10)
    bg_red(img, cam, tl)
    mao_conta(img, cam, 540, 1350, 1.4, lerp(2.5, 2.9, ease_out(clamp(tl / 0.5))), tl)
    contagem(img, lerp(2.5, 2.9, ease_out(clamp(tl / 0.5))), tl, 300)
    numerao(img, '2,9', tl - 0.25, YEL, 640, 260)

def tela_novela(scr, t):
    scr[:] = vgrad(hexc('#f4b6c2'), hexc('#c96a8a'), scr.shape[0], scr.shape[1])
    hh, ww = scr.shape[:2]
    for k, col in enumerate(('#e5a77f', '#c27d55')):
        cx = int(ww * (0.33 + 0.34 * k)); cy = int(hh * 0.55)
        cv2.circle(scr, (cx, cy), int(hh * 0.18), tuple(int(v) for v in hexc(col)), -1)
    cv2.putText(scr, '<3', (int(ww * 0.44), int(hh * 0.3)), cv2.FONT_HERSHEY_SIMPLEX, hh / 160, (227, 37, 45), max(2, hh // 60))

def s_vizinha_tv(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    off = tl > 0.55
    SETS['sala_tv'](img, cam, tl, 'noite', 1, (lambda s, tt: s.__setitem__(slice(None), 12)) if off else tela_novela, '#5fb3a4')
    a = chibi(img, cam, 330, 1900, 1.55, tl, **VIZ, expr='scared' if off else 'worried', pose='point')
    hx, hy = a['hands'][1]
    controle_remoto(img, cam, hx, hy - 30, 1.0)
    if off:
        fx.ono(img, cam, 760, 520, 'CLICK!', tl - 0.55, 0.9)
        F4.texto_impacto(img, 'DE MEDO', tl - 0.85, YEL, 330, 130)

def s_viz_close(img, tl, D, gt):
    LC.close(img, tl, VIZ, 'panico', 0.42, 540, 820, push=0.05, D=D, bg=lambda i, c, t: SETS['janela_chuva'](i, c, t, 'noite', 0))
    F4.balao(img, ID, 540, 300, 'É A MÃE DO PIPO!', tl - 0.1, (-0.2, 1), 62)

def s_rua_silencio(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['rua'](img, cam, tl, 'tarde', 2)
    for k, (x, o) in enumerate(((220, dict(skin='clara', hair='cap', shirt='#e9944a')),
                                (540, dict(skin='morena', hair='curly', shirt='#6fb36a', kid=True)),
                                (850, dict(skin='escura', hair='buzz', mustache=True, shirt='#5a7ad0')))):
        chibi(img, cam, x, 1750 - (60 if k == 1 else 0), 0.95, tl, **o, expr='scared', pose='idle', wobble=0.0)
    fx.ono(img, cam, 540, 640, 'SHHH!', tl - 0.15, 1.2, col=CREAM)
    if tl > 0.5: F4.texto_impacto(img, 'SILÊNCIO', tl - 0.5, YEL, 380, 140)

def mini_quarto(seed, q, col):
    def f(img, t):
        SETS['quarto'](img, ID, t, 'dia', seed)
        rrect(img, ID, 280, 1050, 880, 1290, 26, hexc(col), INK, 6)
        for k in range(5):
            y0 = 600 + k * 120
            if q < k / 5: rrect(img, ID, 200 + k * 140, y0 + 700, 330 + k * 140, y0 + 760, 10, hexc(['#e3252d', '#4f8cff', '#f3c64b', '#6fb36a', '#9a6ae0'][k]), INK, 4)
        if q > 0.8: fx2.stamp(img, ID, 540, 700, 'ARRUMADO', (q - 0.8) * 3, '#2f8f5a')
    return f

def s_bairro(img, tl, D, gt):
    q = clamp(tl / (D * 0.85))
    fx2.comic_panels(img, [mini_quarto(1, q, '#5f9fe0'), mini_quarto(2, clamp(q * 1.2), '#e9944a'), mini_quarto(3, clamp(q * 1.4), '#9a6ae0')], tl)
    F4.texto_impacto(img, 'O BAIRRO TODO', tl - 0.15, YEL, 880, 120)

def s_pai_louca(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    a = chibi(img, cam, 540, 1950, 1.9, tl, **PAI, expr='worried', pose='hold', sweat=0.8, apron='#e9e2d2')
    hx, hy = a['hands'][0]
    ang = tl * 9
    poly(img, cam, ellipse_pts(hx + 60 + 20 * math.cos(ang), hy - 20 + 10 * math.sin(ang), 90, 34), CREAM, INK, 6)
    fx2.bubbles(img, cam, tl, 24, 6)
    if tl > 0.35: F4.texto_impacto(img, 'ATÉ O PAI', tl - 0.35, YEL, 400, 140)

def s_pai_close(img, tl, D, gt):
    LC.close(img, tl, PAI, 'panico', 0.42, 540, 820, push=0.05, D=D, talk=True, bg=lambda i, c, t: SETS['cozinha'](i, c, t, 'dia', 5))
    F4.balao(img, ID, 540, 300, 'EU NEM FIZ NADA!', tl - 0.08, (0.2, 1), 72, shout=True, col=YEL)

def s_jornal(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    cam = push_in(tl, D, 0.06)
    q = ease_out(clamp(tl / 0.35))
    rot = (1 - q) * 6.0
    c = Cam(cam.z * max(0.05, q), cam.ox, cam.oy, 540, 950)
    lay = np.zeros_like(img)
    rrect(lay, c, 140, 450, 940, 1450, 20, hexc('#fffaf0'), INK, 8)
    rect(lay, c, 140, 450, 940, 590, hexc('#2b2f3a'), INK, 8)
    text(lay, 'JORNAL DA CIDADE', *c.p(540, 520), 'black', int(56 * c.z), CREAM, 0)
    text(lay, 'EXTRA!', *c.p(540, 680), 'black', int(110 * c.z), hexc('#c9302c'), 0)
    text(lay, 'MÃE CHEGA NO TRÊS', *c.p(540, 850), 'black', int(86 * c.z), INK, 0, maxw=int(760 * c.z))
    text(lay, 'PELA 1ª VEZ NA HISTÓRIA', *c.p(540, 990), 'xbold', int(52 * c.z), hexc('#5a5f73'), 0)
    for k in range(5): line(lay, c, (200, 1100 + k * 60), (880 - (k % 2) * 120, 1100 + k * 60), hexc('#d9d6cf'), 14)
    M = cv2.getRotationMatrix2D((540, 950), math.degrees(rot), 1.0)
    lay = cv2.warpAffine(lay, M, (W, H)); m = lay.max(axis=2) > 0; img[m] = lay[m]
    if tl > 0.45: fx2.stamp(img, ID, 540, 1530, 'HISTÓRICO', tl - 0.45, '#c9302c')

def s_tres(img, tl, D, gt):
    cam = fx2.shake_cam(ID, tl, 1.0, 16)
    LC.close(img, tl, MAE, 'determined', 0.42, 540, 840, bg=bg_dark, push=0.06, D=D, talk=tl < 0.4)
    mao_conta(img, cam, 860, 1600, 0.85, 3.0, tl)
    F4.texto_impacto(img, '3', tl - 0.05, RED_C, 340, 420, 0.0)
    fx3.color_flash(img, tl, '#c9302c', 0.3, 0.4)

def s_abraco(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 540, 1000)
    fx.sunburst(img, tl, '#f7a0b0', '#ffd8d0')
    q = ease_out(clamp(tl / 0.4))
    T.tito(img, cam, 700, 1850, 1.6, tl, expr='shock' if tl < 0.45 else 'happy', pose='idle' if tl < 0.45 else 'hug')
    chibi(img, cam, lerp(100, 400, q), 1950, 2.1, tl, **MAE, expr='happy', pose='hug')
    fx2.live_hearts(img, ID, tl, 10, 860)
    if tl > 0.5: F4.texto_impacto(img, 'ABRAÇO', tl - 0.5, YEL, 380, 160)

def s_cta(img, tl, D, gt):
    SETS['sala_tv'](img, push_in(tl, D + 2, 0.04), tl, 'noite', 0)
    chibi(img, ID, 540, 1500, 1.25, tl, **MAE, expr='smug', pose='idle')
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.22, prompt=f'COMENTA "{WORD}"', y=1080, skin=MAE_SKIN, sleeve=MAE_SLEEVE)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.0, 'quente', s_open, True), (0.6, 'quente', s_hand_insert, False)],
 [(1.0, 'noite', s_mae_close('fulminante', balao='UM...', bg=bg_sala, hand=1.0), True), (0.6, 'frio', s_pipo_close('panico'), True)],
 [(0.55, 'noite', s_dia(1, 'NO DOIS'), False), (0.9, 'noite', s_mae_conta_sala, False), (1.0, 'noite', s_pipo_pula, False)],
 [(0.5, 'quente', s_dia(2, 'DOIS E MEIO', 'quarto', 'dia'), False), (0.8, 'quente', s_mae_meio, True), (1.1, 'quente', s_cachorro_cama, False), (0.5, 'quente', s_dog_close, False)],
 [(0.65, 'drama', s_olho_mae, True), (0.45, 'frio', s_pipo_close('congelado'), True)],
 [(0.45, 'noite', s_dia(3, '2,9'), False), (0.8, 'drama', s_dia3_num, False), (1.1, 'noite', s_vizinha_tv, False), (0.6, 'noite', s_viz_close, True)],
 [(0.45, 'quente', s_dia(4, 'A RUA', 'rua', 'tarde'), False), (0.8, 'quente', s_rua_silencio, False), (0.9, 'quente', s_bairro, False), (0.9, 'quente', s_pai_louca, False)],
 [(1.0, 'quente', s_pai_close, True)],
 [(0.45, 'noite', s_dia(5, 'O TRÊS'), False), (0.9, 'quente', s_jornal, False), (0.6, 'drama', s_mae_close('determined', talk=False, bg=bg_dark, hand=2.95), True)],
 [(0.7, 'drama', s_tres, True), (0.4, 'frio', s_pipo_close('panico'), True)],
 [(1.0, 'sonho', s_abraco, False), (0.45, 'sonho', s_pipo_close('apaixonado', bg=bg_warm), True)],
 [(1.0, 'quente', s_mae_close('orgulho', balao='TAVA COM SAUDADE, UÉ.', bg=bg_warm), True)],
 [(1.0, 'noite', s_cta, False), (0.06, 'quente', loop_end, True)],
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
