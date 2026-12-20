"""Formato 'E se...?' — 20/12 12h 'E se o seu pai voltasse a ter dez anos?'. Storyboard + desenho de cada plano.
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

import random
YEL = hexc('#ffd84a'); RED_C = hexc('#e3252d')
PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
PAI_K = dict(skin='media', hair='side', hair_col='castanho', kid=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)  # o pai com 10 anos
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
PROF = dict(skin='parda', hair='bun', hair_col='preto', glasses=True, shirt='#5fa85a', dress=True, blink_seed=14)
CAIXA = dict(skin='clara', hair='buzz', hair_col='ruivo', apron=True, shirt='#f4efe6', blink_seed=19)
PAI_SKIN = '#d9a074'; PAI_SLEEVE = '#3f6fb0'
BARK = hexc('#8a5e3c'); LEAF = hexc('#5fa85a'); LEAF_D = hexc('#3f8a4a')

# ------------------------------------------------------------------ fundos
def bg_warm(img, cam, t): fx.sunburst(img, t, '#f7c46a', '#ffe3a0')
def bg_gold(img, cam, t): fx.sunburst(img, t, '#e3a03a', '#f8d070')
def bg_rosa(img, cam, t): fx.sunburst(img, t, '#f2a0a8', '#f8d0c8')
def bg_lilas(img, cam, t): fx.sunburst(img, t, '#b9a0f0', '#ddd0ff')
def bg_azul(img, cam, t): fx.sunburst(img, t, '#8ab8e8', '#c8e0f8')
def bg_verde(img, cam, t): fx.sunburst(img, t, '#8fd08a', '#cfeec8')
def bg_cinza(img, cam, t): fx.sunburst(img, t, '#9a9aa6', '#c4c4cc')
def bg_noite(img, cam, t): fx.sunburst(img, t, '#3a4270', '#5a6498')
def bg_mesa(img, cam, t): SETS['mesa_jantar'](img, cam, t, 'dia', 5)
def bg_mercearia(img, cam, t): SETS['mercearia'](img, cam, t, 'dia', 4)
def bg_aula(img, cam, t): SETS['sala_aula'](img, cam, t, 'dia', 3)
def bg_quadra(img, cam, t): SETS['quadra'](img, cam, t, 'tarde', 2)
def bg_quarto(img, cam, t): SETS['quarto_madrugada'](img, cam, t, 'noite', 1, '22:47')
def bg_sala(img, cam, t): SETS['sala'](img, cam, t, 'dia', 6)

def bg_quintal(img, cam, t):
    img[:] = vgrad(hexc('#8fd0f0'), hexc('#e2f4fa'))
    for k in range(3):
        x = (180 + k * 380 + t * 12) % 1300 - 110; y = 220 + 120 * (k % 2)
        for dx, r in ((-50, 50), (0, 70), (55, 48)): circle(img, cam, (x + dx, y), r, hexc('#fbfbf6'))
    rect(img, cam, -300, 1180, 1380, 1520, hexc('#e8c9a0'), INK, 6)
    for r in range(4): line(img, cam, (-300, 1180 + r * 85), (1380, 1180 + r * 85), lerpc(hexc('#e8c9a0'), INK, 0.25), 3)
    rect(img, cam, -300, 1520, 1380, 2400, hexc('#86b96e'), INK, 6)

# ------------------------------------------------------------------ objetos
def arvore(img, cam, x, base, s=1.0, t=0.0):
    """árvore grande do quintal com um galho comprido pra direita (onde o pai fica preso)."""
    limb(img, cam, (x, base), (x - 10 * s, base - 520 * s), BARK, 90 * s, 7 * s)
    limb(img, cam, (x - 10 * s, base - 470 * s), (x + 330 * s, base - 640 * s), BARK, 40 * s, 6 * s)
    limb(img, cam, (x - 10 * s, base - 480 * s), (x - 250 * s, base - 700 * s), BARK, 36 * s, 6 * s)
    cy = base - 820 * s
    for j, (dx, dy, r) in enumerate(((0, -40, 280), (-230, 60, 180), (240, 50, 190), (-90, 160, 170), (120, 150, 170), (0, -230, 180))):
        circle(img, cam, (x + dx * s + 3 * math.sin(t * 1.3 + j), cy + dy * s), r * s, LEAF_D if dy > 60 else LEAF, INK, 6 * s)
    rr = random.Random(5)
    for j in range(9):
        circle(img, cam, (x + rr.uniform(-280, 280) * s, cy + rr.uniform(-200, 160) * s), 18 * s, hexc('#f2a03a'), INK, 3 * s)

def doce(img, cam, x, y, kind, s=1.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    if kind == 'pudim':
        ellipse(img, c, x, y, 130, 30, hexc('#f4efe6'), 0, INK, 5)
        poly(img, c, [(x - 90, y - 10), (x + 90, y - 10), (x + 60, y - 120), (x - 60, y - 120)], hexc('#f2c45a'), INK, 6)
        ellipse(img, c, x, y - 120, 60, 16, hexc('#8a4a1a'), 0, INK, 4)
    elif kind == 'sorvete':
        poly(img, c, [(x - 70, y - 120), (x + 70, y - 120), (x, y + 40)], hexc('#e0a868'), INK, 6)
        for k, col in enumerate(('#f6b3c8', '#fbf6ee', '#7a4a2a')):
            circle(img, c, (x - 40 + k * 40, y - 150 - 50 * (k == 1)), 58, hexc(col), INK, 5)
    else:  # bolo
        rect(img, c, x - 110, y - 130, x + 110, y, hexc('#7a4a2a'), INK, 6)
        rect(img, c, x - 110, y - 150, x + 110, y - 110, hexc('#fbf6ee'), INK, 5)
        circle(img, c, (x, y - 175), 22, RED_C, INK, 4)

def figurinha(img, cam, x, y, s=1.0, rot=0.0, col='#4f8cff'):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 60, y - 80, x + 60, y + 80, 10, hexc('#fbf6ee'), INK, 5)
    rect(img, c, x - 46, y - 64, x + 46, y + 40, hexc(col))
    circle(img, c, (x, y - 18), 26, hexc('#f2c9a0'), INK, 3)
    text(img, '10', *c.p(x, y + 60), 'black', int(30 * c.z), INK, 0)

def bola(img, cam, x, y, r=50, t=0.0):
    circle(img, cam, (x, y), r, CREAM, INK, 6)
    for k in range(5):
        a = t * 4 + k * 1.256
        circle(img, cam, (x + 0.55 * r * math.cos(a), y + 0.55 * r * math.sin(a)), r * 0.2, INK)

def placar(img, cam, x, y, a, b):
    rrect(img, cam, x - 230, y - 80, x + 230, y + 80, 18, hexc('#2b2f3a'), INK, 7)
    text(img, f'{a}  x  {b}', *cam.p(x, y), 'black', int(96 * cam.z), YEL, 0)

def carrinho(img, cam, x, y, col='#e3252d', s=1.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 90, y - 70, x + 90, y, 20, hexc(col), INK, 6)
    rrect(img, c, x - 50, y - 120, x + 40, y - 60, 16, hexc('#9fd0e8'), INK, 5)
    for dx in (-55, 55): circle(img, c, (x + dx, y + 5), 26, hexc('#2b2f3a'), INK, 5)

def flash(img, k, a=0.6):
    if 0 <= k < 0.12:
        img[:] = (img.astype(np.float32) * (1 - a) + 255 * a).astype(np.uint8)

# ------------------------------------------------------------------ closes
def c_kid(expr, bg=None, talk=False, balao=None, shout=True, extras=(), txt=None, ono=None, by=290, bsize=70, pts=None):
    def f(img, tl, D, gt):
        LC.close(img, tl, PAI_K, expr, 0.42, 540, 860, bg=bg or bg_azul, talk=talk, push=0.05, D=D, extras=extras)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.2, 1), bsize, shout=shout, col=YEL if shout else CREAM)
        if ono: fx.ono(img, ID, 540, 300, ono, tl - 0.1, 1.0, col=CREAM)
        if txt: F4.texto_impacto(img, txt, tl - 0.3, YEL, 300, 120)
        if pts and tl > 0.4: F4.pontos(img, ID, 540, 330, pts, tl - 0.4, '#2f3157')
    return f

def c_pipo(expr, balao=None, bg=None, shout=True, ono=None, extras=()):
    def f(img, tl, D, gt):
        LC.close(img, tl, 'pipo', expr, 0.44, 540, 860, bg=bg or bg_lilas, push=0.05, D=D,
                 extras=tuple(extras) + (('linhas_choque',) if expr == 'shock' else ()))
        if balao: F4.balao(img, ID, 540, 290, balao, tl - 0.08, (0.2, 1), 80, shout=shout, col=YEL if shout else CREAM)
        if ono: fx.ono(img, ID, 540, 300, ono, tl - 0.1, 1.0, col=CREAM)
    return f

def c_char(ch, expr, bg=None, talk=False, balao=None, shout=False, ono=None, txt=None, extras=(), by=290, bsize=70):
    def f(img, tl, D, gt):
        LC.close(img, tl, ch, expr, 0.42, 540, 860, bg=bg or bg_warm, talk=talk, push=0.05, D=D, extras=extras)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.2, 1), bsize, shout=shout, col=YEL if shout else CREAM)
        if ono: fx.ono(img, ID, 540, 300, ono, tl - 0.1, 1.0)
        if txt: F4.texto_impacto(img, txt, tl - 0.3, YEL, 300, 120)
    return f

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: o pai com 10 anos, rosto GRANDE (~42%), sorriso de moleque + título. O último quadro repete este."""
    LC.close(img, tl, PAI_K, 'malandro', 0.42, 540, 1020, bg=bg_azul, push=0.05, D=D + 1)
    figurinha(img, ID, 880, 1720, 1.1, 0, '#e3252d')
    F4.ese_title(img, ID, tl + 0.6, TITLE, 270)

def s_poof(img, tl, D, gt, back=False):
    """sala: o pai adulto vira criança numa nuvem de fumaça (back=True: o contrário)."""
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_sala(img, cam, tl)
    k = tl - D * 0.35
    a, b = (PAI_K, PAI) if back else (PAI, PAI_K)
    if k < 0.15: chibi(img, cam, 540, 1700, 1.2 if not back else 1.5, tl, **a, expr='shock' if not back else 'happy')
    else: chibi(img, cam, 540, 1700, 1.5 if not back else 1.2, tl, **b, expr='starstruck' if not back else 'happy', pose='arms_up' if not back else 'idle')
    fx2.poof(img, cam, 540, 1350, k / 0.5 * 0.8, 1.6)
    if not back: T.tito(img, cam, 900, 1780, 0.6, tl, expr='shock' if k > 0 else 'neutral')
    if tl > D * 0.55:
        fx3.label_pop(img, cam, 540, 470, 'NO DIA SEGUINTE' if back else 'DEZ ANOS!', tl - D * 0.55, '#2f3157' if back else '#e3252d')

def s_kid_oba(img, tl, D, gt):
    c_kid('gargalhada', bg=bg_gold, talk=True, balao='OBA!', extras=('estrelas',))(img, tl, D, gt)

def s_boletos(img, tl, D, gt):
    """o pai-criança joga os boletos pro alto."""
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_sala(img, cam, tl)
    chibi(img, cam, 540, 1720, 1.5, tl, **PAI_K, expr='laugh', pose='arms_up')
    for j in range(6):
        u = tl * 1.4 + j * 0.37
        x = 540 + math.sin(j * 2.1) * (200 + 260 * (u % 1)); y = 860 - 420 * math.sin(math.pi * (u % 1))
        fx.doc_card(img, cam, x, y, 'boleto', 0.55, rot=math.sin(u * 4 + j) * 0.5)
    if tl > 0.35: F4.texto_impacto(img, 'TCHAU, BOLETO!', tl - 0.35, YEL, 380, 110)

def s_dia(n, sub=None, bg=None):
    def f(img, tl, D, gt):
        (bg or bg_sala)(img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_arvore(img, tl, D, gt):
    """quintal: o pai-criança agarrado no galho, lá no alto; o Pipo olhando de baixo."""
    cam = Cam(1.0 + 0.05 * ease_io(clamp(tl / D)), 0, -60 * ease_io(clamp(tl / D)), 540, 900)
    bg_quintal(img, cam, tl)
    arvore(img, cam, 380, 1760, 1.15, tl)
    sw = 8 * math.sin(tl * 9)
    chibi(img, cam, 700 + sw, 1180, 0.8, tl, **PAI_K, expr='scared', pose='arms_up', sweat=0.8)
    T.tito(img, cam, 820, 1900, 0.6, tl, expr='worried', pose='think')
    if tl > 0.3: F4.balao(img, cam, 760, 640, 'SOCORRO!', tl - 0.3, (-0.3, 1), 64, shout=True, col=YEL)

def s_sobremesa(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_mesa(img, cam, tl)
    chibi(img, cam, 540, 1420, 1.35, tl, **PAI_K, expr='starstruck', talk=True)
    rect(img, cam, -40, 1380, 1120, 2000, hexc('#8a5a3a'), INK, 8)
    rect(img, cam, -40, 1350, 1120, 1500, hexc('#f4efe6'), INK, 7)
    doce(img, cam, 250, 1470, 'pudim', 0.9); doce(img, cam, 540, 1480, 'bolo', 0.95); doce(img, cam, 830, 1470, 'sorvete', 0.9)
    if tl > 0.3: fx3.label_pop(img, cam, 540, 470, 'SÓ SOBREMESA', tl - 0.3, '#d0577a')
    if tl > 0.7:
        rrect(img, cam, 620, 1600, 860, 1740, 14, hexc('#5fa85a'), INK, 5)
        text(img, 'ARROZ?', *cam.p(740, 1670), 'black', int(36 * cam.z), CREAM, 0)
    if tl > 0.9: fx2.stamp(img, cam, 740, 1670, 'NÃO!', tl - 0.9, '#c9302c', -0.2, 0.7)

def s_mercado(img, tl, D, gt):
    """no caixa da mercearia: o pai-criança paga com um bolo de figurinhas."""
    cam = push_in(tl, D, 0.05, 540, 1150)
    bg_mercearia(img, cam, tl)
    chibi(img, cam, 800, 1500, 1.0, tl, **CAIXA, expr='shock')
    rect(img, cam, -40, 1420, 1120, 2000, hexc('#b98a5e'), INK, 8)
    chibi(img, cam, 300, 1900, 1.1, tl, **PAI_K, expr='happy', pose='point')
    for j in range(5):
        kk = clamp((tl - 0.2 - j * 0.12) / 0.2)
        if kk > 0: figurinha(img, cam, 470 + j * 70, 1340 - 18 * j, 0.8 * back_out(kk), 0, ['#e3252d', '#4f8cff', '#5fa85a', '#9a6ae0', '#f7a541'][j])
    if tl > 0.9: fx.ono(img, cam, 820, 760, 'HEIN?!', tl - 0.9, 0.9)

def s_escola(img, tl, D, gt):
    """sala de aula: o Pipo na frente, o pai-criança no fundão com o boné virado."""
    cam = Cam(1.0 + 0.06 * ease_io(clamp(tl / D)), 0, 0, 720, 1100)
    bg_aula(img, cam, tl)
    for j, x in enumerate((200, 560, 900)):
        chibi(img, cam, x, 1960, 0.75, tl + j, **random_cast(90 + j), expr='neutral')
    T.tito(img, cam, 360, 1900, 0.62, tl, expr='embarrassed')
    chibi(img, cam, 760, 1560, 0.8, tl, **PAI_K, expr='smug', hat='bone')
    if tl > 0.4: fx3.label_pop(img, cam, 760, 1040, 'FUNDÃO', tl - 0.4, '#9a6ae0')

def s_kid_mao(img, tl, D, gt):
    c_kid('happy', bg=bg_verde, talk=True, balao='PROFESSORA, POSSO IR NO BANHEIRO?', shout=False, bsize=58)(img, tl, D, gt)
    if tl > 0.2:
        x0, y0 = 860, 1350
        limb(img, ID, (x0, y0 + 300), (x0 + 30, y0 - 40 - 30 * math.sin(tl * 8)), hexc('#3f6fb0'), 60, 6)
        circle(img, ID, (x0 + 30, y0 - 70 - 30 * math.sin(tl * 8)), 46, hexc(PAI_SKIN), INK, 6)

def s_futebol(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_quadra(img, cam, tl)
    placar(img, cam, 540, 460, 0, 5)
    for j, x in enumerate((180, 360)):
        chibi(img, cam, x, 1700, 0.8, tl + j, **random_cast(70 + j), expr='laugh', pose='arms_up')
    chibi(img, cam, 760, 1760, 1.0, tl, **PAI_K, expr='sad', tears=0.6)
    bola(img, cam, 560, 1840, 50, tl)
    if tl > 0.5: fx.ono(img, cam, 760, 1000, 'BUÁÁÁ!', tl - 0.5, 0.9, col=CREAM)

def s_colo(img, tl, D, gt):
    """a mãe pega o pai-criança no colo."""
    cam = push_in(tl, D, 0.06, 540, 1100)
    bg_rosa(img, cam, tl)
    chibi(img, cam, 540, 1800, 1.6, tl, **MAE, expr='happy', pose='hug')
    chibi(img, cam, 560, 1500, 0.95, tl, **PAI_K, expr='cry', tears=0.8)
    if tl > 0.4: F4.emoji_burst(img, cam, 540, 900, 'coracao', tl - 0.4, 6, 300)
    if tl > 0.6: F4.texto_impacto(img, 'COLO DA MÃE', tl - 0.6, YEL, 380, 110)

def s_licao(img, tl, D, gt):
    """madrugada: o Pipo sozinho na mesa, cheio de caderno, quase dormindo."""
    cam = push_in(tl, D, 0.05, 540, 1250)
    bg_quarto(img, cam, tl)
    soft(img, cam, (540, 1350), 420, hexc('#ffd98a'), 0.35)
    T.tito(img, cam, 540, 1560, 1.15, tl, expr='tired')
    rect(img, cam, 120, 1500, 960, 1580, hexc('#8a5a3a'), INK, 7)
    for j in range(4):
        rrect(img, cam, 220 + j * 30, 1400 - j * 26, 520 + j * 30, 1470 - j * 26, 8, hexc(['#4f8cff', '#e3252d', '#5fa85a', '#f7a541'][j]), INK, 5)
    F4.relogio_canto(img, cam, '22:47', tl)
    if tl > 0.5: fx3.label_pop(img, cam, 540, 470, 'SOZINHO', tl - 0.5, '#2f3157')

def s_porta(img, tl, D, gt):
    def face(im, cam, x, y):
        chibi(im, cam, x + 10, y + 640, 1.5, tl, **PAI_K, expr='worried')
    SETS['porta_fresta'](img, push_in(tl, D, 0.06, 540, 900), tl, 'noite', 3, 0.35, face)
    if tl > 0.5: F4.pontos(img, ID, 540, 330, '...', tl - 0.5, '#ffd98a')

def s_entende(img, tl, D, gt):
    LC.two_shot(img, tl, PAI_K, 'pipo', 'worried', 'sono', bg=bg_noite)

def s_chao(img, tl, D, gt):
    """o pai adulto sentado no chão da sala, brincando de carrinho com o Pipo."""
    cam = push_in(tl, D, 0.06, 540, 1300)
    bg_sala(img, cam, tl)
    soft(img, cam, (540, 1500), 600, hexc('#ffe3a0'), 0.4)
    chibi(img, cam, 360, 1800, 1.25, tl, **PAI, expr='laugh', pose='sit')
    T.tito(img, cam, 780, 1820, 0.85, tl, expr='laugh', pose='sit')
    x = 560 + 90 * math.sin(tl * 2.5)
    carrinho(img, cam, x, 1880, '#e3252d', 0.8)
    carrinho(img, cam, 1120 - x, 1960, '#4f8cff', 0.7)
    if tl > 0.6: F4.emoji_burst(img, cam, 540, 1200, 'coracao', tl - 0.6, 6, 320)
    if tl > 0.3: fx3.label_pop(img, cam, 540, 470, 'NO CHÃO', tl - 0.3, '#e3a03a')

def s_abraco(img, tl, D, gt):
    LC.two_shot(img, tl, PAI, 'pipo', 'gargalhada', 'gargalhada', bg=bg_gold)
    if tl > 0.3: F4.emoji_burst(img, ID, 540, 700, 'coracao', tl - 0.3, 8, 360)

def s_cta(img, tl, D, gt):
    fase = int(max(0.0, tl - 1.4) / 1.0) if tl > 1.4 else -1
    bgs = [bg_azul, bg_lilas, bg_gold, bg_rosa]
    (bg_azul if fase < 0 else bgs[fase % 4])(img, push_in(tl, D + 2, 0.04), tl)
    x, y, s = LC.place(PAI_K, 0.3, 540, 560)
    chibi(img, ID, x, y, s, tl, **PAI_K, expr='laugh' if fase % 2 else 'happy', talk=fase >= 0 and fase % 2 == 1)
    if fase >= 0 and fase % 2 == 1: fx.ono(img, ID, 860, 330, 'DEZ!', tl - 1.4 - fase, 0.8)
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.18, prompt=f'COMENTA "{WORD}"', y=1080, skin=PAI_SKIN, sleeve=PAI_SLEEVE)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.0, 'quente', s_open, True), (0.9, 'quente', s_poof, False), (0.5, 'quente', c_pipo('shock', 'PAI?!'), True)],
 [(1.0, 'quente', s_kid_oba, True), (0.9, 'quente', s_boletos, False), (0.6, 'quente', c_char(MAE, 'fulminante', bg=bg_rosa), True)],
 [(0.5, 'quente', s_dia(1, 'A ÁRVORE', bg_quintal), False), (1.4, 'quente', s_arvore, False), (0.6, 'quente', c_kid('panico', bg=bg_verde), True),
  (0.5, 'quente', c_pipo('desconfiado', bg=bg_cinza, ono='E AGORA?'), True)],
 [(0.5, 'quente', s_dia(2, 'A SOBREMESA', bg_mesa), False), (1.2, 'quente', s_sobremesa, False), (1.2, 'quente', s_mercado, False),
  (0.6, 'quente', c_char(CAIXA, 'desconfiado', bg=bg_azul, balao='FIGURINHA?!', shout=True), True)],
 [(0.5, 'quente', s_dia(3, 'A ESCOLA', bg_aula), False), (1.4, 'quente', s_escola, False), (0.6, 'quente', c_pipo('vergonha', bg=bg_rosa), True)],
 [(1.1, 'quente', s_kid_mao, True), (0.7, 'quente', c_char(PROF, 'suspeita', bg=bg_verde, ono='DE NOVO?'), True)],
 [(0.5, 'quente', s_dia(4, 'O FUTEBOL', bg_quadra), False), (1.1, 'quente', s_futebol, False), (0.7, 'quente', c_kid('chorando_rio', bg=bg_azul), True),
  (1.0, 'quente', s_colo, False)],
 [(0.5, 'noite', s_dia(5, 'A LIÇÃO', bg_quarto), False), (1.4, 'noite', s_licao, False), (0.8, 'noite', c_pipo('sono', bg=bg_noite), True),
  (0.9, 'noite', s_porta, False), (0.8, 'frio', c_kid('neutral', bg=bg_cinza, extras=('gota',), pts='...'), True)],
 [(1.3, 'frio', c_kid('worried', bg=bg_cinza, talk=True, balao='SER CRIANÇA TAMBÉM É DIFÍCIL...', shout=False, bsize=58), True),
  (0.9, 'noite', s_entende, True)],
 [(0.9, 'quente', lambda i, t, D, g: s_poof(i, t, D, g, True), False), (1.5, 'quente', s_chao, False), (1.0, 'quente', s_abraco, True)],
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
