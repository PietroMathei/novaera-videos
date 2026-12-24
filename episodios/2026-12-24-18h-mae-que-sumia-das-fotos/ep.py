"""Nesta Cidade 2412-18 — 'A mãe que sumia das fotos'. Storyboard + desenho de cada plano.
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
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
MAE_AV = dict(MAE, apron='#f4efe4')
PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
VO = dict(skin='parda', hair='bun', hair_col='grisalho', glasses=True, dress=True, shirt='#8a6fc0', age=1.0, blink_seed=3)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i)
         for i, (s, h, c, sh) in enumerate([('media', 'side', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
YEL = hexc('#ffd84a'); GOLD = hexc('#ffc65a'); RED = hexc('#ff3b3b'); PAPER = hexc('#fbf3e2')
MAE_SKIN = '#e5a77f'; MAE_SLEEVE = '#d0577a'; PIPO_SLEEVE = '#f08a3c'; PIPO_SKIN = '#f6cfae'

def _label(img, cam, x, y, txt, k, col='#2f2a33', s=1.0):
    if k < 0: return
    q = back_out(clamp(k / 0.3), 2.0); c = Cam(cam.z * s * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt.upper(), 'black', 64, CREAM, 0, INK, 1400); w = rgba.shape[1] / 2 + 40
    rrect(img, c, x - w, y - 56, x + w, y + 56, 12, hexc(col), hexc('#c9a24a'), 8)
    blit_rgba(img, rgba, *c.p(x, y), c.z)
fx3.label_pop = _label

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
NOBG = lambda i, c, t: None

# ------------------------------------------------------------------ a regra: quem fica atrás da câmera se apaga
def faded(img, fn, vis, warm=(222, 214, 200)):
    """desenha fn numa cópia e mistura: vis=1 normal; vis->0 a pessoa vira névoa (sem cor, quase sumindo)."""
    if vis >= 0.999: fn(img); return
    lay = img.copy(); fn(lay)
    g = lay.astype(np.float32).mean(axis=2, keepdims=True)
    k = 1 - vis
    des = lay.astype(np.float32) * (1 - k) + (g * 0.5 + np.array(warm, np.float32) * 0.5) * k
    m = (np.abs(lay.astype(np.int16) - img.astype(np.int16)).sum(axis=2) > 4).astype(np.float32)[..., None]
    a = m * (0.15 + 0.85 * vis)
    img[:] = (img.astype(np.float32) * (1 - a) + des * a).astype(np.uint8)

def celular_mao(img, cam, x, y, s=1.0, tela='#9fd0ff', selfie=False):
    rrect(img, cam, x - 70 * s, y - 120 * s, x + 70 * s, y + 120 * s, 18 * s, hexc('#1f2333'), INK, max(3, 6 * s))
    rrect(img, cam, x - 58 * s, y - 104 * s, x + 58 * s, y + 100 * s, 10 * s, hexc(tela))
    if selfie: circle(img, cam, (x, y - 10 * s), 34 * s, hexc(MAE_SKIN), INK, 3)
def hold_cel(sel=False):
    return lambda img, cam, x, y: celular_mao(img, cam, x, y - 30, 0.9, selfie=sel)

def foto(img, cam, x, y, w, h, draw_fn, t, rot=0.0, sep=0.0, crop=(300, 1600), border=26):
    """porta-retrato/foto: draw_fn(pic_1080x1920, t) pinta a cena; cortada em crop (y0,y1) e encolhida pra w x h."""
    pic = np.zeros((H, W, 3), np.uint8); draw_fn(pic, t)
    if sep: fx.sepia(pic, sep) if hasattr(fx, 'sepia') else None
    ch = int(W * h / w); y1 = 1790; y0 = max(0, y1 - ch)
    sub = pic[y0:y1, :]
    pw, ph = max(8, int(w * cam.z)), max(8, int(h * cam.z)); b = int(border * cam.z)
    small = cv2.resize(sub, (pw, ph), interpolation=cv2.INTER_AREA)
    card = np.full((ph + 2 * b, pw + 2 * b, 3), 250, np.uint8); card[b:b + ph, b:b + pw] = small
    cv2.rectangle(card, (0, 0), (card.shape[1] - 1, card.shape[0] - 1), (60, 40, 30), max(3, int(6 * cam.z)))
    rgba = np.dstack([card, np.full(card.shape[:2], 255, np.uint8)])
    blit_rgba(img, rgba, *cam.p(x, y), 1.0, 1.0, rot)

def moldura(img, cam, x, y, w, h, draw_fn, t, rot=0.0, col='#8a5a32'):
    rrect(img, cam, x - w / 2 - 40, y - h / 2 - 40, x + w / 2 + 40, y + h / 2 + 40, 10, hexc(col), INK, 8)
    foto(img, cam, x, y, w, h, draw_fn, t, rot, border=8)

def familia(vis_mae=1.0, mae_expr='happy', mae_meio=False, tod='noite', set_='mesa_jantar', mae_av=True):
    """a foto da ceia: pai, vó, Pipo e a mãe (na ponta ou no meio)."""
    def d(pic, t):
        SETS[set_](pic, ID, t, tod, 5)
        if mae_meio:
            chibi(pic, ID, 210, 1640, 1.15, t, **dict(PAI, expr='laugh', pose='hug'))
            chibi(pic, ID, 880, 1640, 1.05, t, **dict(VO, expr='laugh', pose='hug'))
            chibi(pic, ID, 545, 1660, 1.3, t, **dict(MAE_AV, expr=mae_expr, pose='arms_up'))
            pipo(pic, ID, 690, 1700, 0.85, t, expr='laugh', pose='cheer')
            for k in range(6): circle(pic, ID, (510 + k * 14, 1000 + (k % 2) * 10), 9, CREAM)    # farinha no nariz
        else:
            chibi(pic, ID, 230, 1640, 1.15, t, **dict(PAI, expr='happy', pose='idle'))
            pipo(pic, ID, 520, 1690, 0.95, t, expr='happy', pose='cheer')
            chibi(pic, ID, 780, 1640, 1.05, t, **dict(VO, expr='happy', pose='idle'))
            faded(pic, lambda L: chibi(L, ID, 1010, 1660, 1.15, t, **dict(MAE_AV if mae_av else MAE, expr=mae_expr, pose='hold')), vis_mae)
    return d

def scene(n, setfn, draw, label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, dx=0, ly=300, lt=0.1, post=None):
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, 1200)
        setfn(img, cam, tl); draw(img, cam, tl, D)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, ly, label, pop_k(tl, lt) if tl >= lt else -1, lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def close(char, expr, bgf, extras=(), talk=False, tears=0.0, balao=None, cy=820, by=270, fill=0.42, cx=540, over=None, pose='idle',
          look=(0, 0), n=None, kw0=None, bsize=60, vis=None):
    def f(img, tl, D, gt):
        kw = dict(kw0 or {})
        if tears: kw['tears'] = tears * (0.4 + 0.6 * clamp(tl / max(D, .1)))
        ex = expr(tl, D) if callable(expr) else expr
        if vis is None:
            LC.close(img, tl, char, ex, fill, cx, cy, bg=bgf, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        else:
            bgf(img, Cam(1 + 0.024 * ease_io(clamp(tl / max(D, .1))), 0, 0, 540, 900), tl)
            v = vis(tl, D) if callable(vis) else vis
            faded(img, lambda L: LC.close(L, tl, char, ex, fill, cx, cy, bg=NOBG, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw), v)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), bsize, col=CREAM, maxw=820)
    return named(f, n or 's_close')
def _lab(t, col, at=0.3, y=230, s=1.0): return lambda img, tl, D: fx3.label_pop(img, ID, 540, y, t, pop_k(tl, at) if tl > at else -1, col, s)

P_ = lambda expr, bgf=None, **k: close('pipo', expr, bgf, cy=860, **k)
M_ = lambda expr, bgf=None, **k: close(MAE_AV, expr, bgf, cy=880, **k)

def COZ_B(i, c, t): SETS['cozinha'](i, c, t, 'noite', 4); fx.blur(i, 7)
def MESA_B(i, c, t): SETS['mesa_jantar'](i, c, t, 'noite', 5); fx.blur(i, 7)
def SALA_B(i, c, t): SETS['sala'](i, c, t, 'noite', 6); fx.blur(i, 7)
def CIDADE_B(i, c, t): SETS['cidade'](i, c, t, 'noite', 5); fx.blur(i, 6)
def NATAL_B(i, c, t): SETS['natal'](i, c, t, 'noite', 2); fx.blur(i, 7)

# ------------------------------------------------------------------ abertura (e o loop)
def s_open(img, tl, D, gt):
    """1º quadro: rosto da mãe grande, sorrindo, já meio apagada, com o celular na mão e as luzes da ceia."""
    MESA_B(img, ID, tl)
    v = 0.72 - 0.1 * clamp(tl / 2.0)
    faded(img, lambda L: LC.close(L, tl, MAE_AV, 'happy', 0.42, 540, 840, bg=NOBG, push=0.04, D=D + 1, pose='hold',
                                  hold_item=hold_cel()), v)
def s_end(img, tl, D, gt):
    LC.close(img, tl, MAE_AV, 'cry_laugh', 0.42, 540, 840, bg=MESA_B, push=0.04, D=D + 1)
    fx.confetti(img, ID, tl, 1.0, 30)
def loop_end(img, tl, D, gt): s_open(img, 0.0, 1.8, 0.0)
def s_cta(img, tl, D, gt): pass

def _foto_ceia(vis0=0.6, vis1=0.3, mae_meio=False, expr='happy'):
    def d(img, cam, tl, D):
        v = lerp(vis0, vis1, clamp(tl / max(D, .1)))
        moldura(img, cam, 540, 1000, 820, 1000, familia(v, expr, mae_meio), tl, -0.02)
    return d
s_foto_ceia = scene('s_foto_ceia', bg('sala', 'noite', 6, 0.3, 6), _foto_ceia(0.7, 0.4), 'A FOTO DA CEIA', '#2f6f4a', ly=230)
def _velha(img, cam, tl, D):
    def p(pic, t):
        SETS['mesa_jantar'](pic, ID, t, 'noite', 5)
        faded(pic, lambda L: LC.close(L, t, MAE_AV, 'happy', 0.5, 540, 900, bg=NOBG), lerp(0.45, 0.12, clamp(tl / D)))
    foto(img, cam, 540, 980, 760, 900, p, tl, 0.04)
    for k in range(5): line(img, cam, (200 + k * 160, 560), (230 + k * 150, 1420), hexc('#c8b8a0'), 3)    # risco de foto velha
s_velha = scene('s_velha', SUN('#8a7a66', '#b8a88f'), _velha, 'IGUAL FOTO VELHA', '#5a4a3a', 0.95, ly=230, lt=0.15)

# a escolha
def _lado(img, x0, c1, c2, t):
    sub = np.zeros_like(img); fx.sunburst(sub, t, c1, c2)
    img[:, x0:x0 + 540] = sub[:, 270:810]
def s_escolha(hi):
    def f(img, tl, D, gt):
        on = hi(tl)
        _lado(img, 0, '#c9573a', '#f2a07a', tl); _lado(img, 540, '#3f6fb0', '#9fc4ff', tl)
        rect(img, ID, 534, 0, 546, H, INK)
        # esquerda: o celular já apontado pra mãe de avental; direita: relógio esperando ela se arrumar
        chibi(img, ID, 270, 1500, 0.95, tl, **dict(MAE_AV, expr='embarrassed', pose='hands_face'))
        for k in range(5): circle(img, ID, (230 + k * 18, 1010 + (k % 2) * 12), 8, CREAM)
        celular_mao(img, ID, 430, 1240, 0.8, selfie=True)
        circle(img, ID, (810, 1120), 170, CREAM, INK, 10)
        a = tl * 2.2
        line(img, ID, (810, 1120), (810 + 120 * math.sin(a), 1120 - 120 * math.cos(a)), INK, 12)
        line(img, ID, (810, 1120), (810 + 70 * math.sin(a / 12), 1120 - 70 * math.cos(a / 12)), INK, 14)
        text(img, '...', 810, 1380, 'black', 120, CREAM, 10, INK)
        for i, (x, wd, col) in enumerate(((270, 'ASSIM', '#8a3a22'), (810, 'ESPERO', '#2f3f72'))):
            big = 1.0 + (0.08 * back_out(clamp((tl - on[1]) / 0.2)) if on and on[0] == i else 0)
            y = 560; w = 230 * big
            rrect(img, ID, x - w, y - 105 * big, x + w, y + 105 * big, 30, CREAM if not (on and on[0] == i) else YEL, INK, 10)
            text(img, wd, x, y, 'black', int(70 * big), hexc(col), 0, maxw=2000)
        text(img, 'OU', 540, 780, 'black', 100, CREAM, 14, INK)
    return named(f, 's_escolha')
s_esc1 = s_escolha(lambda tl: (0, 2.05) if tl < 3.15 else (1, 3.15))
s_esc2 = s_escolha(lambda tl: (0, 0.08) if tl < 0.9 else (1, 0.9))

def _avental(img, cam, tl, D):
    chibi(img, cam, 540, 1800, 1.5, tl, **dict(MAE_AV, expr='happy', pose='hold', hold_item=lambda i, c, x, y: travessa(i, c, x, y - 20, 0.8)))
    if tl > 0.7:
        q = clamp((tl - 0.7) / 0.6)
        for k in range(14):
            ang = k * 0.45; r = 60 + 260 * ease_out(q)
            circle(img, cam, (540 + math.cos(ang) * r, 1130 + math.sin(ang) * r * 0.6), 14 * (1 - 0.5 * q), CREAM)
s_avental = scene('s_avental', bg('cozinha', 'noite', 4), _avental, 'DE AVENTAL', '#d0577a', ly=300, ono=('PUF!', 800, 760, 0.8))

def travessa(img, cam, x, y, s=1.0):
    poly(img, cam, ellipse_pts(x, y, 150 * s, 50 * s), hexc('#e9e4da'), INK, max(3, 6 * s))
    poly(img, cam, ellipse_pts(x, y - 12 * s, 115 * s, 34 * s), hexc('#fbf8ee'), INK, 3)
    for k in range(5): circle(img, cam, (x - 60 * s + k * 30 * s, y - 18 * s - (k % 2) * 6 * s), 9 * s, hexc('#e7462f'))

# a regra
def _rua(img, cam, tl, D):
    for i, (x, ch) in enumerate(((170, CROWD[1]), (420, CROWD[3]), (660, CROWD[5]))):
        chibi(img, cam, x, 1760, 0.9, tl + i, **dict(ch, expr='happy', pose='cheer'))
    v = 1 - 0.75 * clamp((tl - 0.3) / 1.2)
    faded(img, lambda L: chibi(L, cam, 920, 1760, 1.0, tl, **dict(CROWD[0], expr='happy', pose='hold', hold_item=hold_cel())), v)
    if tl > 0.4: fx3.color_flash(img, tl - 0.4, '#ffffff', 0.3, 0.6)
s_rua = scene('s_rua', bg('rua_noite', 'noite', 3), _rua, 'NESTA CIDADE', '#2f3157', ly=300)
def _atras(img, cam, tl, D):
    v = 1 - 0.85 * clamp(tl / max(D, .1))
    faded(img, lambda L: chibi(L, cam, 540, 1820, 1.6, tl, **dict(CROWD[4], expr='happy', pose='hold', hold_item=hold_cel())), v)
    rrect(img, cam, 120, 520, 360, 680, 20, hexc('#1e1e28'), INK, 6); text(img, 'REC', *cam.p(240, 600), 'black', 70, RED, 0, scale=cam.z)
s_atras = scene('s_atras', bg('praca', 'noite', 2, 0.3), _atras, 'ATRÁS DA CÂMERA', '#c9302c', 0.95, ly=300)
def _parede(cor=False):
    def d(img, cam, tl, D):
        rect(img, cam, -40, -40, 1120, 1960, hexc('#e8d8bf'))
        for k in range(14): line(img, cam, (k * 90, -40), (k * 90, 1960), hexc('#dcc9ab'), 18)
        pos = [(270, 560, 360, 300, 'sala'), (790, 600, 320, 380, 'praia'), (300, 1060, 340, 420, 'igreja'), (790, 1100, 360, 300, 'mesa_jantar')]
        for j, (x, y, w, h, st) in enumerate(pos):
            if cor:
                v = clamp((tl - 0.25 - j * 0.35) / 0.35)
            else:
                v = 0.35 - 0.2 * clamp(tl / max(D, .1))
            def p(pic, t, st=st, v=v, j=j):
                SETS[st](pic, ID, t, 'dia' if st == 'praia' else 'noite', 3)
                pipo(pic, ID, 380, 1700, 1.1, t, expr='happy', pose='cheer')
                faded(pic, lambda L: chibi(L, ID, 720, 1680, 1.25, t, **dict(MAE, expr='laugh' if cor else 'happy', pose='hug')), max(0.05, v))
            moldura(img, cam, x, y, w, h, p, tl, (-0.04, 0.03, 0.02, -0.03)[j], ('#8a5a32', '#c9a24a', '#5a3a26', '#8a5a32')[j])
            if cor and v > 0 and v < 1: soft(img, cam, (x, y), 300, GOLD, 0.5 * math.sin(math.pi * v))
    return d
s_parede = scene('s_parede', NOBG, _parede(), 'SE APAGANDO', '#5a6070', ly=1720, lt=0.15)
s_parede_cor = scene('s_parede_cor', NOBG, _parede(True), 'TODOS OS PORTA-RETRATOS', '#c9573a', 0.8, ly=1720, lt=0.2)

# a volta no tempo: as 3 fotos, sempre ela segurando o celular
def _flash(pic_draw, cap, rot=-0.05):
    def d(img, cam, tl, D):
        q = back_out(clamp(tl / 0.35))
        fx.polaroid(img, Cam(cam.z * (0.6 + 0.4 * q), cam.ox, cam.oy, 540, 950), 540, 950, pic_draw, tl, 1.45, rot, 0.0, None)
        fx3.color_flash(img, tl, '#ffffff', 0.25, 0.7)
    return d
def _aniv(pic, t):
    SETS['festa_aniversario'](pic, ID, t, 'dia', 6)
    pipo(pic, ID, 540, 1700, 1.3, t, expr='happy', pose='cheer')
    fx3.hand_insert(pic, ID, 1.0, 'right', (900, 1200), item=lambda i, c, x, y: celular_mao(i, c, x, y - 60, 1.2), skin=MAE_SKIN, sleeve=MAE_SLEEVE)
def _praia(pic, t):
    SETS['praia'](pic, ID, t, 'dia', 3)
    chibi(pic, ID, 380, 1700, 1.2, t, **dict(PAI, expr='laugh', pose='wave'))
    pipo(pic, ID, 640, 1720, 1.0, t, expr='laugh', pose='jump')
    fx3.hand_insert(pic, ID, 1.0, 'left', (170, 1250), item=lambda i, c, x, y: celular_mao(i, c, x, y - 60, 1.2), skin=MAE_SKIN, sleeve=MAE_SLEEVE)
def _natal_f(pic, t):
    SETS['natal'](pic, ID, t, 'noite', 2)
    chibi(pic, ID, 300, 1700, 1.15, t, **dict(VO, expr='happy', pose='wave'))
    pipo(pic, ID, 600, 1720, 1.0, t, expr='starstruck', pose='cheer')
    fx3.hand_insert(pic, ID, 1.0, 'right', (900, 1250), item=lambda i, c, x, y: celular_mao(i, c, x, y - 60, 1.2), skin=MAE_SKIN, sleeve=MAE_SLEEVE)
s_aniv = scene('s_aniv', SUN('#e3a33a', '#f7d26a'), _flash(_aniv, None), 'MEU ANIVERSÁRIO', '#c9573a', ly=250, lt=0.2)
s_praia = scene('s_praia', SUN('#3fa7b0', '#9fe0e0'), _flash(_praia, None, 0.05), 'NA PRAIA', '#2f6f73', ly=250, lt=0.2)
s_natal_f = scene('s_natal_f', SUN('#2f6f4a', '#7fc08f'), _flash(_natal_f, None, -0.03), 'NO NATAL', '#2f6f4a', ly=250, lt=0.2)
def _mao_cel(img, cam, tl, D):
    fx3.hand_insert(img, cam, tl, 'right', (600, 1000), item=lambda i, c, x, y: celular_mao(i, c, x, y - 150, 2.4, '#ffe8a8'), skin=MAE_SKIN, sleeve=MAE_SLEEVE, s=2.0)
    if tl > 0.45: fx3.color_flash(img, tl - 0.45, '#ffffff', 0.25, 0.6)
s_mao_cel = scene('s_mao_cel', SUN('#d0577a', '#f0a0b8'), _mao_cel, 'ELA SEGURAVA', '#2f3157', ly=300, lt=0.3, ono=('CLIC!', 300, 640, 0.5))
s_mao_cel2 = scene('s_mao_cel2', SUN('#3f6fb0', '#9fc4ff'), _mao_cel, 'O CELULAR', '#2f3157', ly=300, lt=0.2)
def _travessa(img, cam, tl, D):
    rect(img, cam, -40, 1250, 1120, 1960, hexc('#8a5a32'), INK, 7)
    fx3.hand_insert(img, cam, tl, 'left', (330, 1100), item=lambda i, c, x, y: travessa(i, c, x, y - 60, 1.7), skin=MAE_SKIN, sleeve=MAE_SLEEVE, s=1.6)
    fx3.hand_insert(img, cam, tl - 0.3, 'right', (780, 900), item=lambda i, c, x, y: celular_mao(i, c, x, y - 120, 1.8), skin=MAE_SKIN, sleeve=MAE_SLEEVE, s=1.6)
s_travessa = scene('s_travessa', bg('cozinha', 'noite', 4, 0.15), _travessa, 'E A TRAVESSA', '#c9573a', ly=300, lt=0.5)

def _so_mao(img, cam, tl, D):
    def p(pic, t):
        SETS['sala'](pic, ID, t, 'noite', 6)
        chibi(pic, ID, 300, 1700, 1.2, t, **dict(PAI, expr='happy', pose='idle'))
        pipo(pic, ID, 600, 1720, 1.0, t, expr='happy', pose='cheer')
        fx3.hand_insert(pic, ID, 1.0, 'right', (980, 1300), skin=MAE_SKIN, sleeve=MAE_SLEEVE)
    moldura(img, cam, 540, 980, 760, 900, p, tl, 0.02)
    if tl > 0.5: F4.circulo(img, ID, 900, 1280, 150, tl - 0.5) if hasattr(F4, 'circulo') else None
s_so_mao = scene('s_so_mao', bg('sala', 'noite', 6, 0.4, 6), _so_mao, 'SÓ A MÃO DELA', '#c9302c', ly=230, lt=0.6)
def _pedaco(img, cam, tl, D):
    def p(pic, t):
        SETS['sala'](pic, ID, t, 'noite', 6)
        pipo(pic, ID, 420, 1720, 1.3, t, expr='happy', pose='wave')
        rrect(pic, ID, 900, 1050, 1200, 1700, 30, hexc('#f4efe4'), INK, 8)        # o pedacinho do avental
        for k in range(3): line(pic, ID, (930, 1150 + k * 120), (1080, 1150 + k * 120), hexc('#d8cdb8'), 8)
    foto(img, cam, 540, 980, 820, 980, p, tl, -0.03)
    if tl > 0.6: fx.emoji(img, ID, 860, 560, '!', 1.2, tl)
s_pedaco = scene('s_pedaco', SUN('#8a93a6', '#c2c9d6'), _pedaco, 'UM PEDACINHO DO AVENTAL', '#5a6070', 0.8, ly=230, lt=0.5, push=0.07)

def _casamento(img, cam, tl, D):
    def p(pic, t):
        SETS['igreja'](pic, ID, t, 'dia', 2)
        chibi(pic, ID, 380, 1700, 1.25, t, **dict(PAI, expr='happy', pose='hug', outfit='terno'))
        faded(pic, lambda L: chibi(L, ID, 700, 1700, 1.2, t, **dict(MAE, shirt='#fbf8f0', expr='love', pose='hug')), lerp(0.5, 0.2, clamp(tl / D)))
    moldura(img, cam, 540, 1000, 780, 940, p, tl, -0.02, '#c9a24a')
s_casamento = scene('s_casamento', SUN('#5a6070', '#8a93a6'), _casamento, 'ATÉ DO CASAMENTO', '#5a6070', ly=230, lt=0.4, push=0.07)

def _galeria(img, cam, tl, D):
    x, y = 540, 950
    rrect(img, cam, x - 300, y - 560, x + 300, y + 560, 60, INK); rrect(img, cam, x - 272, y - 530, x + 272, y + 530, 44, hexc('#f3efe8'))
    rr = random.Random(4); n = int(clamp(tl / 1.2) * 24)
    cols = ['#f2a07a', '#9fd8b8', '#9fc4ff', '#f7d26a', '#c9a0e0', '#f0a0b8']
    for k in range(n):
        gx, gy = x - 250 + (k % 4) * 125, y - 470 + (k // 4) * 125
        rect(img, cam, gx, gy, gx + 115, gy + 115, hexc(cols[rr.randrange(6)]), INK, 3)
        circle(img, cam, (gx + 57, gy + 60), 26, hexc(PIPO_SKIN), INK, 2)
    text(img, '1.000 FOTOS', *cam.p(x, y + 330), 'black', 64, INK, 0, scale=cam.z)
    if tl > 1.4: text(img, '0 COM A MÃE', *cam.p(x, y + 430), 'black', 60, RED, 0, scale=cam.z)
s_galeria = scene('s_galeria', SUN('#2f6f73', '#5fb3a4'), _galeria, 'MANDA PRA QUEM...', '#2f3157', ly=230, lt=0.3)

# a ceia e o celular virado
def _ceia(img, cam, tl, D):
    chibi(img, cam, 220, 1640, 1.0, tl, **dict(PAI, expr='happy', pose='sit'))
    chibi(img, cam, 450, 1640, 0.95, tl, **dict(VO, expr='happy', pose='sit'))
    pipo(img, cam, 660, 1660, 0.85, tl, expr='smug', pose='sit')
    rect(img, cam, -40, 1580, 1120, 1660, hexc('#c48a52'), INK, 7); rect(img, cam, -40, 1660, 1120, 1960, hexc('#8a5a32'), INK, 7)
    travessa(img, cam, 420, 1600, 0.9)
    faded(img, lambda L: chibi(L, cam, 930, 1780, 1.25, tl, **dict(MAE_AV, expr='happy', pose='hold', hold_item=hold_cel())), 0.35)
s_ceia = scene('s_ceia', bg('mesa_jantar', 'noite', 5), _ceia, 'HORA DA CEIA', '#2f6f4a', ly=300)
def _pega(img, cam, tl, D):
    q = ease_io(clamp((tl - 0.3) / 0.8))
    fx3.hand_insert(img, cam, 1.0, 'right', (lerp(700, 560, q), 1000), skin=MAE_SKIN, sleeve=MAE_SLEEVE, s=1.6)
    celular_mao(img, cam, lerp(640, 470, q), lerp(900, 880, q), 2.0)
    fx3.hand_insert(img, cam, tl, 'left', (430, 1000), skin=PIPO_SKIN, sleeve=PIPO_SLEEVE, s=1.5)
s_pega = scene('s_pega', bg('mesa_jantar', 'noite', 5, 0.25, 6), _pega, 'PEGUEI O CELULAR', '#c9573a', ly=300, lt=0.6)
def _vira(img, cam, tl, D):
    q = ease_io(clamp((tl - 0.15) / 0.5))
    sx = abs(math.cos(q * math.pi)) + 0.05
    x, y = 540, 950; w, h = 260 * sx, 520
    rrect(img, cam, x - w, y - h, x + w, y + h, 50, hexc('#1f2333'), INK, 10)
    if q > 0.5:
        rrect(img, cam, x - w + 26, y - h + 30, x + w - 26, y + h - 30, 36, hexc('#ffe8a8'))
        if sx > 0.6:
            circle(img, cam, (x, y - 80), 150, hexc(MAE_SKIN), INK, 8)
            circle(img, cam, (x - 50, y - 100), 16, INK); circle(img, cam, (x + 50, y - 100), 16, INK)
            text(img, '!', *cam.p(x + 170, y - 300), 'black', 160, RED, 10, INK, scale=cam.z)
    else:
        circle(img, cam, (x, y - h + 110), 50 * sx + 5, hexc('#3a3f52'), INK, 6)
s_vira = scene('s_vira', SUN('#d0577a', '#f0a0b8'), _vira, 'VIREI A CÂMERA', '#c9302c', ly=250, lt=0.55, ono=('VUPT!', 840, 1480, 0.1))

def _corre(img, cam, tl, D):
    q = ease_out(clamp(tl / 1.2))
    chibi(img, cam, lerp(-150, 300, q), 1780, 1.2, tl, **dict(PAI, expr='laugh', pose='run' if q < 1 else 'cheer'))
    chibi(img, cam, lerp(1250, 760, q), 1780, 1.1, tl, **dict(VO, expr='happy', pose='walk' if q < 1 else 'cheer'))
s_corre = scene('s_corre', bg('cozinha', 'noite', 4), _corre, 'AGORA!', '#c9302c', 1.2, ly=300, lt=1.4)
def _foge(img, cam, tl, D):
    q = ease_out(clamp(tl / 1.2))
    chibi(img, cam, lerp(540, 860, q), 1790, 1.4, tl, **dict(MAE_AV, expr='embarrassed', pose='run'))
s_foge = scene('s_foge', bg('cozinha', 'noite', 4), _foge, 'TENTOU FUGIR', '#5a6070', ly=300, lt=0.3)
def _segura(img, cam, tl, D):
    chibi(img, cam, 700, 1790, 1.35, tl, **dict(MAE_AV, expr='embarrassed', pose='shrug'))
    chibi(img, cam, 330, 1790, 1.2, tl, **dict(VO, expr='smug', pose='hug'))
s_segura = scene('s_segura', bg('cozinha', 'noite', 4), _segura, 'A VÓ SEGUROU', '#8a6fc0', ly=300, lt=0.2)
def _cocegas(img, cam, tl, D):
    sh = 10 * math.sin(tl * 40)
    chibi(img, cam, 600 + sh, 1790, 1.35, tl, **dict(MAE_AV, expr='cry_laugh', pose='arms_up'))
    chibi(img, cam, 290, 1790, 1.3, tl, **dict(PAI, expr='laugh', pose='point'))
s_cocegas = scene('s_cocegas', bg('cozinha', 'noite', 4), _cocegas, 'CÓCEGAS', '#3f6fb0', ly=300, lt=0.3, ono=('HAHAHA!', 780, 820, 0.5))
def _aperta(img, cam, tl, D):
    celular_mao(img, cam, 540, 950, 3.6, '#ffe8a8', selfie=True)
    q = clamp((tl - 0.3) / 0.25)
    poly(img, cam, ellipse_pts(540, lerp(1560, 1400, q), 80, 110), hexc(PIPO_SKIN), INK, 8)
s_aperta = scene('s_aperta', SUN('#e3a33a', '#f7d26a'), _aperta, 'E EU APERTEI', '#c9573a', ly=230, lt=0.4)

# o clique e a cor voltando
def _clique(img, cam, tl, D):
    fx.polaroid(img, cam, 540, 960, familia(1.0, 'cry_laugh', True), tl, 1.5, -0.04, 0.0, None)
    w = clamp(1 - tl / 0.6)
    if w > 0: img[:] = cv2.addWeighted(img, 1 - w, np.full_like(img, 255), w, 0)
s_clique = scene('s_clique', SUN('#ffe8a8', '#fff6d8'), _clique, None, ono=('CLIQUE!', 540, 1500, 0.15))
def _cor(img, cam, tl, D):
    v = clamp((tl - 0.2) / 1.6)
    lay = img.copy()
    chibi(lay, cam, 540, 1820, 1.65, tl, **dict(MAE_AV, expr='cry_laugh', pose='arms_up'))
    faded(img, lambda L: chibi(L, cam, 540, 1820, 1.65, tl, **dict(MAE_AV, expr='cry_laugh', pose='arms_up')), 0.15)
    yb = int(lerp(1950, 300, ease_io(v)))   # a cor sobe de baixo pra cima: avental, depois o sorriso
    img[yb:] = lay[yb:]
    if 0 < v < 1: soft(img, cam, (540, yb), 380, GOLD, 0.5)
    fx2.god_rays(img, cam, tl, 540, -100)
s_cor = scene('s_cor', bg('cozinha', 'noite', 4), _cor, 'A COR VOLTOU', '#c9573a', 1.1, ly=230, lt=0.5, push=0.06)

def _primeira(img, cam, tl, D):
    moldura(img, cam, 540, 1000, 820, 1000, familia(1.0, 'cry_laugh', True), tl, 0.0, '#c9a24a')
    soft(img, cam, (540, 1000), 600, GOLD, 0.25)
s_primeira = scene('s_primeira', SUN('#e3a33a', '#f7d26a'), _primeira, '1ª FOTO EM 10 ANOS', '#c9573a', 0.95, ly=230, lt=0.3, push=0.07)

# aqui fora
def _aqui(img, cam, tl, D):
    text(img, 'AQUI FORA', *cam.p(540, 700), 'black', 130, CREAM, 14, INK, scale=cam.z * (back_out(clamp((tl - 0.1) / 0.25)) + .001))
s_aqui = scene('s_aqui', bg('cidade', 'noite', 5), _aqui, None)
def _album(img, cam, tl, D):
    rect(img, cam, 90, 520, 990, 1420, hexc('#7a3a2a'), INK, 10); rect(img, cam, 130, 560, 950, 1380, hexc('#fbf3e2'), INK, 5)
    line(img, cam, (540, 560), (540, 1380), hexc('#c8b8a0'), 8)
    cols = ['#f2a07a', '#9fd8b8', '#9fc4ff', '#f7d26a']
    for k in range(8):
        gx, gy = 170 + (k % 4) * 195 + (40 if k % 4 > 1 else 0), 620 + (k // 4) * 380
        n = int(clamp((tl - k * 0.12) / 0.15) > 0)
        if n:
            rect(img, cam, gx, gy, gx + 160, gy + 300, hexc(cols[k % 4]), INK, 4)
            circle(img, cam, (gx + 80, gy + 150), 40, hexc(PIPO_SKIN), INK, 3)
            circle(img, cam, (gx + 80, gy + 250), 30, hexc('#c8c2b8'), None) if k == 5 else None
s_album = scene('s_album', SUN('#8a93a6', '#c2c9d6'), _album, 'SE APAGA DO ÁLBUM', '#5a6070', 0.9, ly=230, lt=0.2)
def _vira2(img, cam, tl, D): _vira(img, cam, tl, D)
s_vira2 = scene('s_vira2', SUN('#4f9b7a', '#9fd8b8'), _vira2, 'VIRA A CÂMERA', '#2f6f4a', 1.1, ly=250, lt=0.55)
def _puxa(img, cam, tl, D):
    q = ease_io(clamp((tl - 0.2) / 0.9))
    pipo(img, cam, 330, 1780, 1.25, tl, expr='happy', pose='point')
    faded(img, lambda L: chibi(L, cam, lerp(1150, 760, q), 1790, 1.3, tl, **dict(MAE_AV, expr='love', pose='walk' if q < 1 else 'hug')), lerp(0.3, 1.0, q))
    if q >= 1: fx2.live_hearts(img, ID, tl, 10, 900, 5)
s_puxa = scene('s_puxa', bg('sala', 'noite', 6), _puxa, 'PUXA QUEM TÁ ATRÁS', '#d0577a', 0.85, ly=300, lt=0.3)

def _foto_fim(img, cam, tl, D):
    moldura(img, cam, 540, 1000, 820, 1000, familia(1.0, 'cry_laugh', True), tl, -0.02)
    fx.snow(img, ID, tl, 40)
s_foto_fim = scene('s_foto_fim', bg('sala', 'noite', 6, 0.3, 6), _foto_fim, 'BEM NO MEIO', '#2f6f4a', ly=230, lt=1.2)

# ------------------------------------------------------------------ storyboard
SB = [
 [(0, 'quente', s_open, True), (1.75, 'quente', s_foto_ceia, False), (3.4, 'sepia', s_velha, False)],
 [(0, 'quente', M_('happy', COZ_B, talk=True, balao='DEIXA, FILHO. EU TIRO.', vis=0.5, pose='hold', kw0=dict(hold_item=hold_cel())), True),
  (2.0, 'quente', M_('happy', COZ_B, talk=True, balao='ALGUÉM TEM QUE TIRAR.', vis=lambda tl, D: lerp(0.6, 0.4, tl / D)), True)],
 [(0, 'quente', P_('worried', COZ_B, talk=True), True), (1.2, 'quente', s_avental, False), (2.0, 'quente', s_esc1, False),
  (6.95, 'quente', P_('determined', SUN('#c9573a', '#f2a07a'), talk=True), True), (7.75, 'quente', s_esc2, False)],
 [(0, 'noite', s_rua, False), (1.15, 'noite', s_atras, False), (2.95, 'noite', s_parede, False)],
 [(0, 'quente', s_aniv, False), (1.15, 'quente', s_mao_cel, False), (3.1, 'quente', s_praia, False), (4.3, 'quente', s_mao_cel2, False)],
 [(0, 'noite', s_natal_f, False), (2.4, 'noite', s_travessa, False)],
 [(0, 'frio', s_so_mao, False), (3.3, 'frio', s_pedaco, False)],
 [(0, 'frio', s_casamento, False), (2.3, 'drama', P_('congelado', SALA_B), True)],
 [(0, 'quente', P_('happy', SUN('#2f6f73', '#5fb3a4'), talk=True), True), (1.4, 'quente', s_galeria, False)],
 [(0, 'noite', s_ceia, False), (1.7, 'noite', s_pega, False), (3.0, 'quente', P_('determined', MESA_B, talk=True, pose='hold', kw0=dict(hold_item=hold_cel())), True), (4.15, 'quente', s_vira, False)],
 [(0, 'quente', M_('chocada_mae', COZ_B, talk=True, balao='PIPO, NÃO!'), True), (0.95, 'quente', M_('vergonha', COZ_B, talk=True, balao='TÔ DESCABELADA!'), True)],
 [(0, 'quente', P_('determined', COZ_B, talk=True, balao='TODO MUNDO PRA COZINHA!', bsize=56), True), (1.6, 'quente', s_corre, False)],
 [(0, 'quente', s_foge, False), (1.9, 'quente', s_segura, False), (4.25, 'quente', s_cocegas, False), (6.35, 'quente', s_aperta, False)],
 [(0, 'quente', s_clique, False), (1.4, 'sonho', s_cor, False), (4.35, 'sonho', M_('orgulho', COZ_B), True), (5.3, 'sonho', s_parede_cor, False)],
 [(0, 'sonho', M_('cry_laugh', COZ_B, talk=True, tears=0.7, balao='EU NEM LEMBRAVA DA MINHA CARA RINDO.', bsize=54), True)],
 [(0, 'quente', s_primeira, False), (1.3, 'quente', P_('love', SALA_B, tears=0.5), True)],
 [(0, 'quente', s_aqui, False), (0.95, 'quente', P_('neutral', CIDADE_B, over=_lab('NINGUÉM SE APAGA DA FOTO', '#5a6070', 0.3, 230, 0.8)), True),
  (3.4, 'frio', s_album, False), (5.65, 'quente', s_vira2, False), (7.85, 'quente', s_puxa, False)],
 [(0, 'quente', s_foto_fim, False), (2.2, 'quente', P_('happy', MESA_B, talk=True), True), (4.6, 'quente', s_end, True), (99, 'quente', loop_end, True)],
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
