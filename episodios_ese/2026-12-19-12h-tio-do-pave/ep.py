"""Formato 'E se...?' — 19/12 12h 'E se o seu tio do pavê virasse comediante?'. Storyboard + desenho de cada plano.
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
TIO = dict(skin='morena', hair='side', hair_col='preto', mustache=True, age=0.25, shirt='#e3a03a', stripes='#f6d27a', pants='#3a3f52', blink_seed=7)
TIO_F = dict(TIO, outfit='terno', glasses=True, stripes=None)   # o tio famoso
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
VO = dict(skin='clara', hair='bun', hair_col='branco', glasses=True, age=0.8, shirt='#8a6fd1', dress=True, blink_seed=23)
PADRE = dict(skin='parda', hair='bald', hair_col='grisalho', age=0.6, shirt='#2b2320', pants='#2b2320', blink_seed=11)
NOIVA = dict(skin='clara', hair='long', hair_col='castanho', dress=True, shirt='#fbf6ee', blink_seed=12)
NOIVO = dict(skin='escura', hair='buzz', hair_col='preto', outfit='terno', blink_seed=13)
TIO_SKIN = '#c27d55'; TIO_SLEEVE = '#e3a03a'

# ------------------------------------------------------------------ objetos
def pave(img, cam, x, y, s=1.0, t=0.0, comido=0.0):
    """travessa de vidro de pavê: biscoito, creme, chocolate, chantilly e cerejas. (x, y) = centro da base."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    w0, w1, h = 230, 280, 260
    def trap(y0, y1, col):
        f0 = (y0 - (y - h)) / h; f1 = (y1 - (y - h)) / h
        a0 = lerp(w1, w0, f0); a1 = lerp(w1, w0, f1)
        poly(img, c, [(x - a0, y0), (x + a0, y0), (x + a1, y1), (x - a1, y1)], hexc(col))
    lay = [('#f3ecd8', 0.0, 0.16), ('#7a4a2a', 0.16, 0.34), ('#f7e08a', 0.34, 0.52), ('#d9a866', 0.52, 0.64), ('#f7e08a', 0.64, 0.82), ('#d9a866', 0.82, 1.0)]
    for col, a, b in lay: trap(y - h + a * h, y - h + b * h, col)
    polyline(img, c, [(x - w1, y - h), (x + w1, y - h), (x + w0, y), (x - w0, y)], INK, 8, closed=True)
    def glass(L, s_): poly(L, s_(c), [(x - w1 + 18, y - h + 10), (x - w1 + 50, y - h + 10), (x - w0 + 40, y - 12), (x - w0 + 14, y - 12)], CREAM)
    alpha_draw(img, glass, 0.45)
    for k in range(5):
        if k / 5 < comido: continue
        cx = x - 180 + k * 90
        circle(img, c, (cx, y - h - 8), 26, CREAM, INK, 4)
        circle(img, c, (cx, y - h - 34), 17, RED_C, INK, 4)
        line(img, c, (cx + 4, y - h - 50), (cx + 16, y - h - 76), hexc('#3a6a2a'), 4)

def microfone(img, cam, x, y, s=1.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    line(img, c, (x, y), (x, y + 520), hexc('#2b2f3a'), 12)
    line(img, c, (x - 90, y + 520), (x + 90, y + 520), hexc('#2b2f3a'), 14)
    rrect(img, c, x - 22, y - 10, x + 22, y + 90, 12, hexc('#3a3f52'), INK, 5)
    circle(img, c, (x, y - 30), 44, hexc('#9aa0a8'), INK, 6)
    for k in (-20, 0, 20): line(img, c, (x - 34, y - 30 + k), (x + 34, y - 30 + k), hexc('#6a707a'), 3)

def faixa(img, cam, x, y, txt, w=760, col='#e3252d'):
    rrect(img, cam, x - w / 2, y - 70, x + w / 2, y + 70, 16, hexc(col), INK, 7)
    text(img, txt, *cam.p(x, y), 'black', int(62 * cam.z), CREAM, 6, INK)

def flash(img, k, a=0.6):
    if 0 <= k < 0.12:
        img[:] = (img.astype(np.float32) * (1 - a) + 255 * a).astype(np.uint8)

def mesa_frente(img, cam, y=1380, col='#f4efe6'):
    rect(img, cam, -40, y, 1120, 2000, hexc('#8a5a3a'), INK, 8)
    rect(img, cam, -40, y - 30, 1120, y + 120, hexc(col), INK, 7)
    for k in range(12): line(img, cam, (k * 100, y + 120), (k * 100 + 40, y + 160), hexc('#d9cdb8'), 6)

# ------------------------------------------------------------------ fundos
def bg_warm(img, cam, t): fx.sunburst(img, t, '#f7c46a', '#ffe3a0')
def bg_gold(img, cam, t): fx.sunburst(img, t, '#e3a03a', '#f8d070')
def bg_rosa(img, cam, t): fx.sunburst(img, t, '#f2a0a8', '#f8d0c8')
def bg_lilas(img, cam, t): fx.sunburst(img, t, '#b9a0f0', '#ddd0ff')
def bg_azul(img, cam, t): fx.sunburst(img, t, '#8ab8e8', '#c8e0f8')
def bg_cinza(img, cam, t): fx.sunburst(img, t, '#9a9aa6', '#c4c4cc')
def bg_mesa(img, cam, t): SETS['mesa_jantar'](img, cam, t, 'dia', 5)
def bg_mesa_noite(img, cam, t): SETS['mesa_jantar'](img, cam, t, 'noite', 5)
def bg_igreja(img, cam, t): SETS['igreja'](img, cam, t, 'dia', 2)
def bg_padaria(img, cam, t): SETS['padaria'](img, cam, t, 'dia', 6)
def bg_pad_dentro(img, cam, t): SETS['padaria_dentro'](img, cam, t, 'dia', 7)
def bg_teatro(img, cam, t): SETS['teatro'](img, cam, t, 'noite', 23)
def bg_natal(img, cam, t): SETS['natal'](img, cam, t, 'noite', 22)
def bg_estadio(img, cam, t): SETS['estadio'](img, cam, t, 'noite', 3)

def tela_show(scr, t):
    """o tio na TV (o canal é inventado): fundo de palco, ele no microfone, selo AO VIVO."""
    fx.sunburst(scr, t, '#4f8cff', '#9ac0ff')
    x, y, s = LC.place(TIO_F, 0.24, 540, 930)
    chibi(scr, ID, x, y, s, t, **TIO_F, expr='laugh', talk=True, pose='point')
    rrect(scr, ID, 90, 640, 330, 720, 14, RED_C, INK, 5)
    text(scr, 'AO VIVO', 210, 680, 'black', 44, CREAM, 0)
def bg_sala(img, cam, t): SETS['sala_tv'](img, cam, t, 'noite', 0, tela_show)

# ------------------------------------------------------------------ closes
def c_tio(expr, bg=None, talk=False, balao=None, shout=True, fill=0.42, cy=860, ch=None, extras=(), txt=None, item=None, by=290, bsize=70):
    def f(img, tl, D, gt):
        LC.close(img, tl, ch or TIO, expr, fill, 540, cy, bg=bg or bg_warm, talk=talk, push=0.05, D=D, extras=extras)
        if item: item(img, tl)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.2, 1), bsize, shout=shout, col=YEL if shout else CREAM)
        if txt: F4.texto_impacto(img, txt, tl - 0.3, YEL, 300, 120)
    return f

def c_pipo(expr, balao=None, bg=None, shout=True, ono=None):
    def f(img, tl, D, gt):
        LC.close(img, tl, 'pipo', expr, 0.44, 540, 860, bg=bg or bg_lilas, push=0.05, D=D, extras=('linhas_choque',) if expr == 'shock' else ())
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
    """1º quadro: rosto do tio GRANDE (~42%), sorriso de quem vai contar a piada + título. O último quadro repete este."""
    LC.close(img, tl, TIO, 'malandro', 0.42, 540, 1020, bg=bg_gold, push=0.05, D=D + 1)
    pave(img, ID, 860, 1780, 0.75, tl)
    F4.ese_title(img, ID, tl + 0.6, TITLE, 270)

def s_pave_insert(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1100)
    bg_mesa(img, cam, tl)
    mesa_frente(img, cam, 1300)
    pave(img, cam, 540, 1330, 1.35, tl)
    fx2.spotlight(img, cam, 540, 1150, 520, 0.55)
    if tl > 0.25: fx3.label_pop(img, cam, 540, 520, 'O PAVÊ', tl - 0.25, '#7a4a2a')

def s_tio_piada(img, tl, D, gt):
    c_tio('happy', bg=bg_gold, talk=True, balao='É PAVÊ OU PA COMÊ?', extras=('faisca',),
          item=lambda im, t: pave(im, ID, 830, 1800, 0.7, t))(img, tl, D, gt)

def s_dia(n, sub=None, bg=None):
    def f(img, tl, D, gt):
        (bg or bg_mesa)(img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_almoco(img, tl, D, gt, so_ele=True):
    """almoço de domingo: a família sentada, o tio em pé com o pavê, rindo sozinho."""
    cam = push_in(tl, D, 0.05, 540, 1200)
    bg_mesa(img, cam, tl)
    for ch, x, ex in ((VO, 170, 'neutral'), (MAE, 400, 'neutral'), (PAI, 640, 'neutral')):
        chibi(img, cam, x, 1600, 1.1, tl, **ch, expr=ex if so_ele else 'cry_laugh')
    T.tito(img, cam, 880, 1640, 0.72, tl, expr='neutral' if so_ele else 'laugh')
    mesa_frente(img, cam, 1380)
    pave(img, cam, 540, 1500, 0.55, tl)
    if so_ele:
        chibi(img, cam, 860, 1240, 0.95, tl, **TIO, expr='cry_laugh', pose='arms_up')
        if tl > 0.35: fx.ono(img, cam, 300, 760, 'CRI CRI...', tl - 0.35, 0.9, col=CREAM)
        if tl > 0.7: F4.texto_impacto(img, 'SÓ ELE RI', tl - 0.7, YEL, 380, 120)

def s_tio_ri(img, tl, D, gt):
    c_tio('gargalhada', bg=bg_gold, txt='HA HA HA!')(img, tl, D, gt)

def s_igreja(img, tl, D, gt):
    """casamento da prima: noivos e o padre no altar, o tio no microfone."""
    cam = push_in(tl, D, 0.05, 540, 1200)
    img[:] = vgrad(hexc('#f6ead8'), hexc('#e8d4b8'))
    for x in (120, 960): rrect(img, cam, x - 70, 300, x + 70, 1300, 30, hexc('#a8d0f0'), INK, 7)
    rect(img, cam, -40, 1300, 1120, 2000, hexc('#c9a27a'), INK, 7)
    rect(img, cam, 470, 1300, 610, 2000, hexc('#c9302c'))
    for k, x in enumerate(range(80, 1040, 140)):
        if 470 < x < 610: continue
        circle(img, cam, (x, 420 + 30 * math.sin(k)), 40, hexc(['#f2a0a8', '#fbf6ee', '#f7e08a'][k % 3]), INK, 4)
    chibi(img, cam, 540, 1280, 0.75, tl, **PADRE, expr='laugh' if tl > D * 0.5 else 'neutral')
    chibi(img, cam, 470, 1500, 0.85, tl, **NOIVA, expr='laugh')
    chibi(img, cam, 820, 1500, 0.85, tl, **NOIVO, expr='laugh')
    microfone(img, cam, 330, 1300, 0.85)
    chibi(img, cam, 190, 1760, 0.85, tl, **TIO, expr='happy', talk=True, pose='point')
    if tl > 0.3: fx.ono(img, cam, 760, 760, 'HA HA!', tl - 0.3, 0.9)

def s_noivos(img, tl, D, gt):
    LC.two_shot(img, tl, NOIVA, NOIVO, 'gargalhada', 'gargalhada', bg=bg_rosa)
    fx.confetti(img, ID, tl, tl, 40)

def s_padaria_show(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_pad_dentro(img, cam, tl)
    faixa(img, cam, 540, 560, 'SHOW DO TIO HOJE!')
    rrect(img, cam, 380, 1450, 700, 1620, 10, hexc('#b98a5e'), INK, 7)
    text(img, 'PÃO', *cam.p(540, 1535), 'black', int(48 * cam.z), CREAM, 5, INK)
    chibi(img, cam, 540, 1460, 0.85, tl, **TIO, expr='laugh', talk=True, pose='point')
    microfone(img, cam, 720, 1000, 0.8)
    for k, x in enumerate((110, 280, 820, 980)):
        chibi(img, cam, x, 1960, 0.7, tl + k, **random_cast(40 + k), expr='laugh', pose='arms_up' if tl * 3 % 2 > 1 else 'idle')
    if tl > 0.4: fx.ono(img, cam, 830, 820, 'HA HA!', tl - 0.4, 0.8)

def s_fila(img, tl, D, gt):
    """a fila sai da padaria e vai até a esquina."""
    cam = Cam(1.05, -160 * ease_io(clamp(tl / D)), 0, 540, 1100)
    bg_padaria(img, cam, tl)
    for k in range(10):
        x = 560 + k * 120
        chibi(img, cam, x, 1600 + 10 * (k % 2), 0.55, tl + k * 0.3, **random_cast(60 + k), expr='happy', pose='idle')
    rect(img, cam, 1640, 1100, 1700, 1640, hexc('#6a707a'), INK, 5)
    rrect(img, cam, 1560, 1040, 1800, 1120, 10, hexc('#3a8a4a'), INK, 5)
    text(img, 'ESQUINA', *cam.p(1680, 1080), 'black', int(36 * cam.z), CREAM, 0)
    if tl > 0.5: F4.texto_impacto(img, 'FILA ATÉ A ESQUINA', tl - 0.5, YEL, 380, 105)

def s_tv(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 900)
    bg_sala(img, cam, tl)
    for ch, x in ((MAE, 360), (PAI, 620)):
        chibi(img, cam, x, 1820, 0.85, tl, **ch, expr='shock', pose='hands_face')
    T.tito(img, cam, 860, 1820, 0.6, tl, expr='starstruck')
    if tl > 0.4: fx3.label_pop(img, cam, 540, 380, 'NA TV!', tl - 0.4, RED_C if False else '#e3252d')

def _janela(ch, seed, bg):
    def d(im, t):
        bg(im, ID, t)
        x, y, s = LC.place(ch, 0.3, 540, 960)
        chibi(im, ID, x, y, s, t + seed, **ch, expr='laugh', talk=True)
        F4.balao(im, ID, 540, 620, 'PA COMÊ!', t - 0.05 - seed * 0.08, (0, 1), 64, shout=True, col=YEL)
    return d

def s_brasil(img, tl, D, gt):
    """o Brasil inteiro respondendo junto: três casas diferentes gritando 'PA COMÊ!'."""
    fx2.comic_panels(img, [_janela(random_cast(81), 0, bg_azul), _janela(VO, 1, bg_rosa), _janela(random_cast(83), 2, bg_warm)], tl)

def s_premio(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    bg_teatro(img, cam, tl)
    chibi(img, cam, 480, 1560, 1.25, tl, **TIO_F, expr='starstruck', pose='arms_up')
    fx2.trophy(img, cam, 800, 1420, 0.9, tl)
    fx.confetti(img, cam, tl, tl, 50)
    if tl > 0.4: fx3.label_pop(img, cam, 540, 420, 'PRÊMIO INTERNACIONAL', tl - 0.4, '#2f3157', 0.8)

def s_tio_ingles(img, tl, D, gt):
    c_tio('happy', bg=bg_gold, talk=True, ch=TIO_F, balao='IS IT PAVÊ OR PA EAT?', extras=('faisca',),
          item=lambda im, t: fx2.trophy(im, ID, 860, 1760, 0.8, t))(img, tl, D, gt)

def s_plateia(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1100)
    bg_teatro(img, cam, tl)
    fx3.crowd_signs(img, cam, tl, ['HA', 'HA', 'HA', 'BIS!', 'TIO!'], tl, 1050)
    if tl > 0.3: fx.ono(img, cam, 540, 420, 'CLAP CLAP!', tl - 0.3, 1.0)

def s_natal_chega(img, tl, D, gt):
    """Natal: o tio chega famoso, de terno e óculos, com flash de foto."""
    cam = Cam(1.0 + 0.04 * ease_io(clamp(tl / D)), 0, 0, 540, 1300)
    bg_natal(img, cam, tl)
    x = lerp(1250, 800, ease_out(clamp(tl / (D * 0.6))))
    chibi(img, cam, x, 1800, 1.1, tl, **TIO_F, expr='smug', pose='walk' if tl < D * 0.6 else 'wave')
    if tl > 0.5: fx3.label_pop(img, cam, 540, 420, 'FAMOSO!', tl - 0.5, '#c9302c')
    flash(img, (tl - D * 0.65), 0.5)

def s_mesa_natal(img, tl, D, gt, rindo=False):
    cam = push_in(tl, D, 0.04, 540, 1200)
    bg_mesa_noite(img, cam, tl)
    for k in range(6): circle(img, cam, (120 + k * 170, 360 + 30 * (k % 2)), 26, hexc(['#ffd84a', '#e3252d', '#5fe08a'][k % 3]), INK, 4)
    for ch, x in ((VO, 170), (MAE, 380), (TIO_F, 610), (PAI, 840)):
        ex = 'cry_laugh' if rindo else ('neutral' if ch is TIO_F else 'worried')
        chibi(img, cam, x, 1560, 0.9, tl, **ch, expr=ex)
    mesa_frente(img, cam, 1380, '#c9302c')
    pave(img, cam, 610, 1520, 0.6, tl)
    if rindo:
        fx.confetti(img, cam, tl, tl, 50)
        if tl > 0.2: F4.texto_impacto(img, 'HA HA HA!', tl - 0.2, YEL, 330, 130)
    elif tl > 0.6: F4.pontos(img, cam, 610, 1060, '...', tl - 0.6, '#ffffff')

def s_olha_pave(img, tl, D, gt):
    """macro: o pavê na mesa de Natal, a luz descendo devagar."""
    cam = push_in(tl, D, 0.08, 540, 1150)
    bg_mesa_noite(img, cam, tl)
    mesa_frente(img, cam, 1300, '#c9302c')
    pave(img, cam, 540, 1330, 1.35, tl)
    fx2.spotlight(img, cam, 540, 1150, 480, 0.7)
    if tl > 0.4: fx3.label_pop(img, cam, 540, 520, 'A SOBREMESA', tl - 0.4, '#7a4a2a')

def s_tio_quieto(img, tl, D, gt):
    LC.close(img, tl, TIO_F, 'neutral', 0.42, 540, 860, bg=bg_cinza, push=0.06, D=D, extras=('gota',))
    if tl > 0.5: F4.pontos(img, ID, 540, 330, '...', tl - 0.5, '#2f3157')

def s_familia_espera(img, tl, D, gt):
    LC.two_shot(img, tl, MAE, 'pipo', 'worried', 'worried', bg=bg_cinza)
    if tl > 0.3: fx.ono(img, ID, 540, 330, 'E AÍ?', tl - 0.3, 0.9, col=CREAM)

def s_vo_fala(img, tl, D, gt):
    c_char(VO, 'happy', bg=bg_rosa, talk=True, balao='FALA, MEU FILHO.', extras=('coracoes',), bsize=66)(img, tl, D, gt)

def s_tio_chora(img, tl, D, gt):
    LC.close(img, tl, TIO_F, 'chorando_rio', 0.42, 540, 860, bg=bg_rosa, push=0.06, D=D)
    if tl > 0.3: F4.balao(img, ID, 540, 290, 'SENTIU... FALTA?', tl - 0.3, (0.2, 1), 64, col=CREAM)

def s_cta(img, tl, D, gt):
    fase = int(max(0.0, tl - 1.4) / 1.0) if tl > 1.4 else -1
    bgs = [bg_warm, bg_lilas, bg_gold, bg_rosa]
    (bg_gold if fase < 0 else bgs[fase % 4])(img, push_in(tl, D + 2, 0.04), tl)
    x, y, s = LC.place(TIO, 0.3, 540, 560)
    chibi(img, ID, x, y, s, tl, **TIO, expr='laugh' if fase % 2 else 'happy', talk=fase >= 0 and fase % 2 == 1)
    if fase >= 0 and fase % 2 == 1: fx.ono(img, ID, 860, 330, 'PA COMÊ!', tl - 1.4 - fase, 0.8)
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.18, prompt=f'COMENTA "{WORD}"', y=1080, skin=TIO_SKIN, sleeve=TIO_SLEEVE)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala (4º campo True = close de rosto)
SB = [
 [(1.0, 'quente', s_open, True), (0.6, 'quente', s_pave_insert, False), (0.5, 'quente', c_pipo('shock', 'O TIO?!'), True)],
 [(1.0, 'quente', s_tio_piada, True), (0.6, 'quente', c_char(MAE, 'desconfiado', bg=bg_lilas, ono='AFF...'), True)],
 [(0.5, 'quente', s_dia(1, 'O ALMOÇO'), False), (1.3, 'quente', s_almoco, False), (0.7, 'quente', s_tio_ri, True),
  (0.6, 'quente', c_pipo('desconfiado', bg=bg_cinza, ono='CRI CRI...'), True)],
 [(0.5, 'quente', s_dia(2, 'O CASAMENTO', bg_igreja), False), (1.2, 'quente', s_igreja, False),
  (0.7, 'quente', c_char(PADRE, 'gargalhada', bg=bg_gold, txt='ATÉ O PADRE'), True), (0.6, 'quente', s_noivos, False)],
 [(0.5, 'quente', s_dia(3, 'A PADARIA', bg_padaria), False), (1.1, 'quente', s_padaria_show, False), (1.2, 'quente', s_fila, False),
  (0.5, 'quente', c_pipo('deslumbrado', 'ELE TÁ FAMOSO!', bg_gold, False), True)],
 [(0.5, 'noite', s_dia(4, 'A TELEVISÃO', bg_sala), False), (1.1, 'noite', s_tv, False), (1.3, 'quente', s_brasil, False),
  (0.5, 'quente', c_char(PAI, 'gargalhada', bg=bg_azul, ono='PA COMÊ!'), True)],
 [(0.5, 'noite', s_dia(5, 'O PRÊMIO', bg_teatro), False), (1.3, 'noite', s_premio, False),
  (0.7, 'quente', c_tio('orgulho', bg=bg_gold, ch=TIO_F, item=lambda im, t: fx2.trophy(im, ID, 860, 1760, 0.8, t)), True)],
 [(1.2, 'quente', s_tio_ingles, True), (0.8, 'noite', s_plateia, False)],
 [(1.1, 'noite', s_natal_chega, False), (1.2, 'noite', s_mesa_natal, False), (1.0, 'noite', s_olha_pave, False),
  (1.0, 'frio', s_tio_quieto, True), (0.7, 'frio', s_familia_espera, True)],
 [(1.1, 'quente', s_vo_fala, True), (0.9, 'quente', s_tio_chora, True), (0.8, 'quente', lambda i, t, D, g: s_mesa_natal(i, t, D, g, True), False)],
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
