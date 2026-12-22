"""Nesta Cidade 2212-12 — 'As letras que fogem'. Storyboard + desenho de cada plano.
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
PAI = dict(skin='media', hair='side', hair_col='castanho', beard=True, shirt='#3f6fb0', pants='#3a3f52', blink_seed=5)
PAI_KID = dict(skin='media', hair='side', hair_col='castanho', kid=True, shirt='#c9a46a', pants='#6a5a42', hat='palha', blink_seed=6)
IRMAOS = [dict(skin='media', hair='curly', hair_col='castanho', kid=True, outfit='escolar', blink_seed=21),
          dict(skin='media', hair='pony', hair_col='castanho', kid=True, outfit='escolar', blink_seed=22),
          dict(skin='media', hair='buzz', hair_col='preto', kid=True, outfit='escolar', blink_seed=23)]
OUTRA = dict(skin='morena', hair='wavy', hair_col='grisalho', dress=True, shirt='#4f9b7a', age=0.6, blink_seed=15)
AJUDA = dict(skin='clara', hair='pony', hair_col='castanho', shirt='#e3a33a', pants='#3a3f52', blink_seed=17)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i)
         for i, (s, h, c, sh) in enumerate([('media', 'side', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0'),
                                              ('clara', 'curly', 'ruivo', '#e3252d'), ('media', 'bald', 'grisalho', '#5a6fb0')])]
YEL = hexc('#ffd84a'); GOLD = hexc('#ffc65a'); SKIN = '#e5a77f'; ORANGE = hexc('#ffb02e'); PAPER = hexc('#fbf3e2')
PAI_SLEEVE = '#3f6fb0'; PIPO_SLEEVE = '#f08a3c'

def _label(img, cam, x, y, txt, k, col='#2f2a33', s=1.0):
    """etiqueta sem o corte da última letra que o label_pop da biblioteca faz com o espaçamento."""
    if k < 0: return
    q = back_out(clamp(k / 0.3), 2.0); c = Cam(cam.z * s * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt.upper(), 'black', 64, CREAM, 0, INK, 1400); w = rgba.shape[1] / 2 + 40
    rrect(img, c, x - w, y - 56, x + w, y + 56, 12, hexc(col), hexc('#c9a24a'), 8)
    blit_rgba(img, rgba, *c.p(x, y), c.z)
fx3.label_pop = _label

def C(): return Cam(1, 0, 0, 540, 900)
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

# ------------------------------------------------------------------ a regra: letras que fogem
def letras(img, cam, x, y, txt, size, t, flee, col=INK, keep=(), seed=0, spread=1.0, glow=None, legs=True, gap=0.62, rot0=0.0):
    """escreve txt centrado em (x,y); com flee>0 cada letra ganha perninhas e corre pra fora (keep = índices que ficam)."""
    n = len(txt); r = random.Random(seed)
    for i, ch in enumerate(txt):
        dirx = (-1 if i < (n - 1) / 2 else 1) * (0.5 + r.random()); diry = -0.4 - r.random() * 0.9
        if ch == ' ': continue
        bx = x + (i - (n - 1) / 2) * size * gap; by = y
        stay = i in keep
        q = 0.0 if stay else ease_out(clamp(flee * 1.25 - (i % 5) * 0.05))
        hop = abs(math.sin(t * 13 + i * 1.7)) * size * 0.18 if (q > 0.02 and q < 0.999 or (flee > 0 and not stay)) else 0
        px = bx + dirx * q * 520 * spread; py = by + diry * q * 380 * spread - hop
        rot = (0.25 * math.sin(t * 9 + i) if q > 0.02 else 0) + rot0
        if glow is not None and stay: soft(img, cam, (bx, by), size * 1.6, GOLD, 0.5 * glow)
        if legs and q > 0.02:
            ph = t * 22 + i
            for sgn in (-1, 1):
                line(img, cam, (px + sgn * size * 0.12, py + size * 0.34), (px + sgn * size * 0.12 + size * 0.16 * math.sin(ph * sgn), py + size * 0.62), INK, max(3, size * 0.07))
            if r.random() < 0.5:
                poly(img, cam, ellipse_pts(px + size * 0.42, py - size * 0.42, size * 0.07, size * 0.11), hexc('#bfe6ff'), INK, 3)
        text(img, ch, *cam.p(px, py), 'black', int(size), col if not (stay and glow) else YEL, 6 if col != INK or (stay and glow) else 0, INK, scale=cam.z, rot=rot)

def pagina(img, cam, x, y, w, h, col=PAPER, linhas=True, rot=0.0):
    rrect(img, cam, x - w, y - h, x + w, y + h, 18, col, INK, 8)
    if linhas:
        for k in range(int(h * 2 / 70)):
            yy = y - h + 60 + k * 70
            if yy < y + h - 20: line(img, cam, (x - w + 40, yy), (x + w - 40, yy), hexc('#bcd3ff'), 4)

def placa(img, cam, x, y, t, flee, w=380, h=95, txt='CENTRO', keep=(), legs=True):
    """letreiro de destino do ônibus (LED laranja)."""
    rrect(img, cam, x - w, y - h, x + w, y + h, 18, hexc('#1e1f2a'), INK, 10)
    for k in range(int(w * 2 / 18)): line(img, cam, (x - w + 9 + k * 18, y - h + 10), (x - w + 9 + k * 18, y + h - 10), hexc('#262838'), 2)
    letras(img, cam, x, y + 8, txt, 120, t, flee, ORANGE, keep, seed=3, legs=legs, gap=0.78)

def PONTO(i, c, t): SETS['ponto_onibus'](i, c, t, 'dia', 13)
def PONTO_B(i, c, t): SETS['ponto_onibus'](i, c, t, 'dia', 13); fx.blur(i, 7)
def LANCHE_B(i, c, t): SETS['lanchonete'](i, c, t, 'dia', 8); fx.blur(i, 7)
def SALA_B(i, c, t): SETS['sala'](i, c, t, 'tarde', 4); fx.blur(i, 7)
def NOITE_B(i, c, t): SETS['mesa_jantar'](i, c, t, 'noite', 5); fx.blur(i, 7)
def MANHA_B(i, c, t): SETS['cozinha'](i, c, t, 'dia', 3); fx.blur(i, 7)
def ROCA_B(i, c, t): SETS['campo'](i, c, t, 'tarde', 15); fx.blur(i, 6)
def CIDADE_B(i, c, t): SETS['cidade'](i, c, t, 'tarde', 5); fx.blur(i, 6)

# ------------------------------------------------------------------ fábrica de planos
def scene(n, setfn, draw, label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, dx=0, ly=330, lt=0.1, post=None):
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, 1200)
        setfn(img, cam, tl); draw(img, cam, tl, D)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, ly, label, pop_k(tl, lt) if tl >= lt else -1, lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def close(char, expr, bgf, extras=(), talk=False, tears=0.0, balao=None, cy=820, by=270, fill=0.42, cx=540, over=None, pose='idle', look=(0, 0), n=None, kw0=None, bsize=60, sepia=False):
    def f(img, tl, D, gt):
        kw = dict(kw0 or {})
        if tears: kw['tears'] = tears * (0.4 + 0.6 * clamp(tl / max(D, .1)))
        ex = expr(tl, D) if callable(expr) else expr
        LC.close(img, tl, char, ex, fill, cx, cy, bg=bgf, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.08, (0.0, 1), bsize, col=CREAM, maxw=820)
        if sepia: fx3.film_flashback(img, gt, 0.9)
    return named(f, n or 's_close')
P_ = lambda expr, bgf=NOITE_B, **k: close('pipo', expr, bgf, cy=860, **k)
D_ = lambda expr, bgf=PONTO_B, **k: close(PAI, expr, bgf, **k)
def _lab(t, col, at=0.3, y=230, s=1.0): return lambda img, tl, D: fx3.label_pop(img, ID, 540, y, t, pop_k(tl, at) if tl > at else -1, col, s)

# ------------------------------------------------------------------ abertura (e o loop)
def s_open(img, tl, D, gt):
    """1º quadro: rosto do pai grande no ponto, olhando pra placa; as letras já tremendo pra fugir."""
    LC.close(img, tl, PAI, 'worried', 0.42, 540, 830, bg=PONTO_B, push=0.04, D=D + 1, look=(0.0, -0.8), extras=('gota',))
    placa(img, ID, 540, 215, tl, 0.10 + 0.05 * math.sin(tl * 5))
def s_end(img, tl, D, gt): s_open(img, tl, D, gt)
def loop_end(img, tl, D, gt): s_open(img, 0.0, 1.8, 0.0)
def s_cta(img, tl, D, gt): pass

def _onibus(img, cam, tl, D):
    placa(img, cam, 540, 330, tl, clamp((tl - 0.15) / 0.9), 400, 110)
    chibi(img, cam, 250, 1800, 1.25, tl, **dict(PAI, expr='worried', pose='point'))
    pipo(img, cam, 760, 1780, 1.05, tl, expr='shock', pose='idle')
s_onibus = scene('s_onibus', bg('onibus_frente', 'dia', 1, 0.0, 0, num='47', driver=False), _onibus, None, push=0.05)
def _over_placa(img, tl, D): placa(img, ID, 540, 215, tl, clamp(tl / 0.6), 360, 90)
def _oculos(img, cam, tl, D):
    q = back_out(clamp(tl / 0.25))
    for sx in (-1, 1): polyline(img, cam, ellipse_pts(540 + sx * 170 * q, 900, 140 * q + 1, 110 * q + 1), INK, 22)
    line(img, cam, (540 - 30 * q, 880), (540 + 30 * q, 880), INK, 18)
    for sx in (-1, 1): line(img, cam, (540 + sx * 310 * q, 870), (540 + sx * 430 * q, 820), INK, 16)
    if tl > 0.3: text(img, '?', *cam.p(540, 620), 'black', 300, hexc('#e3252d'), 18, INK, scale=cam.z * (back_out(clamp((tl - 0.3) / 0.2)) + .001))
s_oculos = scene('s_oculos', SUN('#3f6fb0', '#8fb3e8'), _oculos, 'ESQUECI OS ÓCULOS', '#2f3157', 0.95, ly=1300, lt=0.05)

# a escolha
def _lado(img, x0, c1, c2, t):
    sub = np.zeros_like(img); fx.sunburst(sub, t, c1, c2)
    img[:, x0:x0 + 540] = sub[:, 270:810]
def s_escolha(hi):
    def f(img, tl, D, gt):
        on = hi(tl)
        _lado(img, 0, '#3f8f6a', '#8fd0a8', tl); _lado(img, 540, '#7a4f9a', '#b89ae0', tl)
        rect(img, ID, 534, 0, 546, H, INK)
        pipo(img, ID, 270, 1650, 1.35, tl, expr='determined', pose='point', talk=True)
        pipo(img, ID, 810, 1650, 1.35, tl + 1, expr='smug', pose='cross')
        for i, (x, wd, col) in enumerate(((270, 'CONTO', '#2f6f4a'), (810, 'FINJO', '#5a3a7a'))):
            big = 1.0 + (0.08 * back_out(clamp((tl - on[1]) / 0.2)) if on and on[0] == i else 0)
            y = 560; w = 200 * big
            rrect(img, ID, x - w, y - 105 * big, x + w, y + 105 * big, 30, CREAM if not (on and on[0] == i) else YEL, INK, 10)
            text(img, wd, x, y, 'black', int(76 * big), hexc(col), 0, maxw=2000)
        text(img, 'OU', 540, 780, 'black', 100, CREAM, 14, INK)
    return named(f, 's_escolha')
s_esc1 = s_escolha(lambda tl: (0, 0.0) if tl < 1.0 else (1, 1.0))
s_esc2 = s_escolha(lambda tl: (1, 0.0))
s_esc4 = s_escolha(lambda tl: (0, 0.0))

# a regra
def _jornal(img, cam, tl, D):
    for i, (x, ch) in enumerate(((130, CROWD[1]), (950, CROWD[3]))): chibi(img, cam, x, 1720, 0.95, tl + i, **dict(ch, expr='happy', pose='walk'))
    chibi(img, cam, 540, 1800, 1.5, tl, **dict(CROWD[7], expr='worried', pose='hold'))
    pagina(img, cam, 540, 1330, 230, 130, hexc('#ecebe4'), False)
    letras(img, cam, 540, 1270, 'JORNAL', 64, tl, clamp((tl - 0.3) / 0.8), seed=1)
    for k in range(3): line(img, cam, (350, 1335 + k * 40), (730, 1335 + k * 40), hexc('#9a9aa2'), 10)
s_rua = scene('s_rua', bg('rua', 'dia', 4), _jornal, 'NESTA CIDADE', '#2f3157', ly=300)
def _fogem(img, cam, tl, D):
    pagina(img, cam, 540, 1000, 400, 420)
    letras(img, cam, 540, 860, 'LETRAS', 150, tl, clamp((tl - 0.15) / 1.0), seed=5)
    letras(img, cam, 540, 1080, 'FOGEM', 150, tl, clamp((tl - 0.45) / 1.0), seed=7)
s_fogem = scene('s_fogem', SUN('#c9573a', '#f2a07a'), _fogem, 'DE QUEM NÃO ESTUDOU', '#2f3157', 0.8, ly=300, lt=0.6)
def _orbita(img, tl, D):
    for i, ch in enumerate('ABCDEFGH'):
        a = tl * 1.8 + i * 0.785; rr = 470 + 30 * math.sin(tl * 3 + i)
        text(img, ch, 540 + rr * math.cos(a), 830 + rr * 0.9 * math.sin(a), 'black', 110, ORANGE, 8, INK, rot=0.3 * math.sin(tl * 5 + i))

# cardápio
def _cardapio(img, cam, tl, D):
    rrect(img, cam, 200, 260, 880, 900, 20, hexc('#2d3b2f'), hexc('#8a5a32'), 16)
    for k, w in enumerate(('X-TUDO', 'PASTEL', 'SUCO')):
        letras(img, cam, 540, 420 + k * 170, w, 96, tl + k, clamp((tl - 0.2 - k * 0.15) / 0.8), CREAM, seed=k + 11, spread=0.6)
    chibi(img, cam, 300, 1800, 1.4, tl, **dict(PAI, expr='worried', pose='think'))
    pipo(img, cam, 780, 1790, 1.15, tl, expr='happy', pose='idle')
s_cardapio = scene('s_cardapio', bg('lanchonete', 'dia', 8), _cardapio, None)
def _menu(img, cam, tl, D):
    pagina(img, cam, 540, 950, 330, 470, hexc('#fff6dc'), False)
    text(img, 'CARDÁPIO', *cam.p(540, 580), 'black', 80, hexc('#c9573a'), 0, scale=cam.z)
    for k, w in enumerate(('PRATO FEITO', 'COXINHA', 'REFRI')):
        letras(img, cam, 540, 760 + k * 170, w, 72, tl + k, clamp((tl - 0.1 - k * 0.1) / 0.6), seed=k + 21, spread=0.7)
    for sx in (-1, 1):
        limb(img, cam, (540 + sx * 520, 1900), (540 + sx * 330, 1380), hexc(PAI_SLEEVE), 150, 9)
        circle(img, cam, (540 + sx * 320, 1360), 85, hexc(SKIN), INK, 9)
s_menu = scene('s_menu', SUN('#c98a2a', '#f7c46a'), _menu, 'O CARDÁPIO', '#c9573a', ly=300, push=0.07)
def _lanche(img, cam, tl, D):
    rect(img, cam, -40, 1420, 1120, 1500, hexc('#c48a52'), INK, 7); rect(img, cam, -40, 1500, 1120, 1960, hexc('#8a5a32'), INK, 7)
    for x in (330, 750):
        poly(img, cam, ellipse_pts(x, 1440, 170, 34), CREAM, INK, 6)
        poly(img, cam, ellipse_pts(x, 1395, 110, 55), hexc('#e9a54a'), INK, 6); rect(img, cam, x - 115, 1400, x + 115, 1420, hexc('#6fbf5a'), INK, 4)
    chibi(img, cam, 280, 1400, 1.1, tl, **dict(PAI, expr='happy', pose='idle'))
    pipo(img, cam, 800, 1390, 0.95, tl, expr='laugh', pose='idle')
s_lanche = scene('s_lanche', bg('lanchonete', 'dia', 8), _lanche, 'O MESMO', '#c9573a', ly=300, lt=0.25)

# bilhete da escola
def _bilhete(img, cam, tl, D):
    pagina(img, cam, 540, 960, 360, 430)
    text(img, 'ESCOLA', *cam.p(540, 620), 'black', 70, hexc('#3f6fb0'), 0, scale=cam.z)
    for k, w in enumerate(('REUNIÃO', 'DE PAIS', 'SEXTA')):
        letras(img, cam, 540, 790 + k * 160, w, 90, tl + k, clamp((tl - 0.25 - k * 0.12) / 0.7), seed=k + 31, spread=0.7)
s_bilhete = scene('s_bilhete', SUN('#3f6fb0', '#8fb3e8'), _bilhete, 'BILHETE DA ESCOLA', '#3f6fb0', 0.9, ly=300)
def _entrega(img, cam, tl, D):
    chibi(img, cam, 320, 1800, 1.45, tl, **dict(PAI, expr='happy', pose='hold'))
    pagina(img, cam, 560, 1250, 120, 150, linhas=True)
    letras(img, cam, 560, 1200, 'LEIA', 58, tl, clamp((tl - 0.1) / 0.5), seed=41)
    pipo(img, cam, 790, 1790, 1.2, tl, expr='starstruck', pose='arms_up')
s_entrega = scene('s_entrega', bg('sala', 'tarde', 4), _entrega)

# vergonha
def _esconde(img, cam, tl, D):
    chibi(img, cam, 540, 1800, 1.7, tl, **dict(PAI, expr='embarrassed', pose='hands_face'))
    letras(img, cam, 540, 700, 'VERGONHA', 100, tl, 0.0, hexc('#9aa3c0'), legs=False)
s_vergonha = scene('s_vergonha', bg('sala', 'noite', 4, 0.35), _esconde, None, push=0.07)

# a roça (flashback)
def _roca(img, cam, tl, D):
    sw = math.sin(tl * 5)
    chibi(img, cam, 540, 1780, 1.5, tl, **dict(PAI_KID, expr='determined', pose='hold', sweat=1.0))
    line(img, cam, (430, 1050 + 40 * sw), (760, 1650), hexc('#8a5e3c'), 26)
    poly(img, cam, [(400, 1010 + 40 * sw), (500, 1060 + 40 * sw), (470, 1130 + 40 * sw), (370, 1090 + 40 * sw)], hexc('#9aa0a8'), INK, 6)
    fx3.label_pop(img, ID, 540, 1300, '8 ANOS', pop_k(tl, 0.25) if tl > 0.25 else -1, '#8a5a32', 1.1)
def SEPIA(fn):
    def f(img, tl, D, gt): fn(img, tl, D, gt); fx3.film_flashback(img, gt, 0.9)
    return named(f, fn.__qualname__)
s_roca = SEPIA(scene('s_roca', bg('campo', 'tarde', 15), _roca, 'NA ROÇA', '#8a5a32', ly=300))
def _sol(img, cam, tl, D):
    circle(img, cam, (540, 760), 220, hexc('#ffcf5a'), INK, 10)
    for k in range(12):
        a = k * 0.5236 + tl * 0.4; line(img, cam, (540 + 270 * math.cos(a), 760 + 270 * math.sin(a)), (540 + 360 * math.cos(a), 760 + 360 * math.sin(a)), hexc('#ffcf5a'), 22)
    fx3.tally_marks(img, cam, 250, 1180, int(5 + tl * 22), tl, 1.3, '#5a3a22')
s_sol = SEPIA(scene('s_sol', SUN('#c98a4a', '#f0c48a'), _sol, 'TODO DIA', '#8a5a32', ly=300))
def _irmaos(img, cam, tl, D):
    for i, k in enumerate(IRMAOS): chibi(img, cam, 560 + i * 170 + tl * 40, 1700, 0.95, tl + i, **dict(k, expr='happy', pose='walk'))
    chibi(img, cam, 220, 1800, 1.2, tl, **dict(PAI_KID, expr='happy', pose='wave'))
s_irmaos = SEPIA(scene('s_irmaos', bg('escola', 'dia', 1), _irmaos, 'PROS IRMÃOS ESTUDAREM', '#8a5a32', 0.8, ly=300))
K_ = lambda expr, **k: SEPIA(close(PAI_KID, expr, ROCA_B, **k))

# manda pra alguém
def _fone(img, cam, tl, D):
    x, y = 540, 860; q = clamp((tl - 0.35) / 0.5)
    rrect(img, cam, x - 250, y - 480, x + 250, y + 480, 54, INK); rrect(img, cam, x - 225, y - 450, x + 225, y + 450, 40, hexc('#e9dfd0'))
    rect(img, cam, x - 225, y - 400, x + 225, y - 290, hexc('#2f6f73')); circle(img, cam, (x - 160, y - 345), 40, hexc('#c9a46a'), CREAM, 5); heart(img, cam, x - 160, y - 345, 18, CREAM, 0)
    text(img, 'QUEM TRABALHOU CEDO', *cam.p(x + 52, y - 345), 'black', 30, CREAM, 0, scale=cam.z)
    yy = lerp(y + 520, y - 40, back_out(q))
    if q > 0:
        rrect(img, cam, x - 130, yy - 200, x + 205, yy + 200, 24, hexc('#c8f0c0'), INK, 5); rrect(img, cam, x - 110, yy - 180, x + 185, yy + 130, 16, hexc('#3a2f5a'))
        text(img, 'A B C', *cam.p(x + 38, yy - 30), 'black', 70, ORANGE, 0, scale=cam.z)
        poly(img, cam, [(x + 15, yy + 30), (x + 15, yy + 100), (x + 75, yy + 65)], CREAM, INK, 5)
        text(img, 'OBRIGADO', *cam.p(x + 40, yy + 166), 'black', 34, hexc('#2f6f4a'), 0, scale=cam.z)
    if tl > 0.8:
        for k in range(4): heart(img, cam, x + 300 * math.sin(k * 1.9 + 1), y - 200 - ((tl * 260 + k * 140) % 560), 30, hexc('#e8415a'), 5)
s_fone = scene('s_fone', SUN('#2f6f73', '#5fb3a4'), _fone, 'MANDA PRA ESSA PESSOA', '#2f3157', 0.76, ly=290)

# a lição
def _licao(img, cam, tl, D):
    rect(img, cam, 40, 1380, 1040, 1440, hexc('#a5703f'), INK, 7)
    rect(img, cam, 90, 1440, 140, 1960, hexc('#8a5a32'), INK, 6); rect(img, cam, 940, 1440, 990, 1960, hexc('#8a5a32'), INK, 6)
    chibi(img, cam, 250, 1380, 1.15, tl, **dict(PAI, expr='neutral', pose='idle'))
    pipo(img, cam, 790, 1370, 1.0, tl, expr='worried', pose='idle', talk=True)
    op = ease_out(clamp((tl - 0.2) / 0.5))
    poly(img, cam, [(540, 1395), (540 - 210 * op - 10, 1395 - 30 * op), (540 - 210 * op - 10, 1290), (540, 1310)], PAPER, INK, 6)
    poly(img, cam, [(540, 1395), (540 + 210 * op + 10, 1395 - 30 * op), (540 + 210 * op + 10, 1290), (540, 1310)], PAPER, INK, 6)
    soft(img, cam, (540, 1100), 420, GOLD, 0.25)
s_licao = scene('s_licao', bg('mesa_jantar', 'noite', 5, 0.2), _licao, 'NAQUELA NOITE', '#2f3157', ly=300)
def _livro(img, cam, tl, D):
    pagina(img, cam, 540, 960, 420, 520)
    letras(img, cam, 540, 760, 'LIÇÃO', 120, tl, 0.0, hexc('#3f6fb0'), legs=False)
    for k in range(4): letras(img, cam, 540, 950 + k * 120, 'O GATO BEBE', 64, tl + k, clamp((tl - 0.3 - k * 0.1) / 0.6) * 0.35, seed=50 + k, spread=0.25)
s_livro = scene('s_livro', SUN('#5a6fb0', '#9fb3e8'), _livro, 'ME AJUDA?', '#2f3157', ly=300, lt=0.2)

# lendo junto
def _juntos(img, cam, tl, D):
    rect(img, cam, 40, 1380, 1040, 1440, hexc('#a5703f'), INK, 7)
    rect(img, cam, 90, 1440, 140, 1960, hexc('#8a5a32'), INK, 6); rect(img, cam, 940, 1440, 990, 1960, hexc('#8a5a32'), INK, 6)
    chibi(img, cam, 330, 1380, 1.15, tl, **dict(PAI, expr='determined', pose='idle'))
    pipo(img, cam, 720, 1370, 1.0, tl, expr='happy', pose='point', talk=True)
    pagina(img, cam, 540, 1330, 230, 80, linhas=False)
    letras(img, cam, 540, 1330, 'B O L A', 60, tl, 0.08 * abs(math.sin(tl * 3)), seed=60, spread=0.2)
    soft(img, cam, (540, 1150), 520, GOLD, 0.3)
s_juntos = scene('s_juntos', bg('mesa_jantar', 'noite', 5, 0.2), _juntos, 'BEM DEVAGAR', '#2f3157', ly=300)
def _dedo(img, cam, tl, D):
    pagina(img, cam, 540, 950, 480, 380, linhas=False)
    word = 'C A S A'; idx = int(clamp(tl / max(0.3, D - 0.2)) * 3.99)
    letras(img, cam, 540, 900, word, 170, tl, 0.06 + 0.04 * math.sin(tl * 7), seed=70, spread=0.15)
    xs = [540 + (i - 3) * 170 * 0.62 for i in (0, 2, 4, 6)]; fx_ = xs[idx]
    limb(img, cam, (fx_ + 380, 1900), (fx_ + 20, 1090), hexc(PIPO_SLEEVE), 150, 9)
    rrect(img, cam, fx_ - 32, 1000, fx_ + 32, 1150, 30, hexc(SKIN), INK, 8)
    circle(img, cam, (fx_ + 60, 1200), 90, hexc(SKIN), INK, 9)
s_dedo = scene('s_dedo', SUN('#c9a24a', '#f7dc8a'), _dedo, 'CADA LETRA', '#2f3157', ly=300, push=0.06)
def _noites(img, cam, tl, D):
    fx2.clock_ff(img, cam, 540, 820, tl, 10, 240)
    fx3.tally_marks(img, cam, 260, 1200, int(3 + tl * 14), tl, 1.2, '#2f3157')
s_noites = scene('s_noites', SUN('#2f3157', '#5a6fb0'), _noites, 'TODA NOITE', '#2f3157', ly=300)

# A, P, I
def _semana(keep, lab):
    def d(img, cam, tl, D):
        pagina(img, cam, 540, 960, 430, 460)
        n = len(keep)
        # letras que ainda fogem
        letras(img, cam, 540, 760, 'SEMANA', 100, tl, clamp((tl - 0.1) / 0.7), seed=80 + n, spread=0.8)
        letras(img, cam, 540, 1240, 'ESCOLA', 100, tl, clamp((tl - 0.25) / 0.7), seed=90 + n, spread=0.8)
        # o P A I que vai ficando (ordem de aparecer: A, P, I)
        slot = {'P': 380, 'A': 540, 'I': 700}
        for ch in 'PAI':
            if ch in keep:
                pop = back_out(clamp((tl - (0.35 if ch == keep[-1] else -1)) / 0.25)) if ch == keep[-1] else 1.0
                soft(img, cam, (slot[ch], 1000), 170, GOLD, 0.55)
                text(img, ch, *cam.p(slot[ch], 1000), 'black', 230, YEL, 14, INK, scale=cam.z * (pop + .001))
            else:
                line(img, cam, (slot[ch] - 55, 1110), (slot[ch] + 55, 1110), hexc('#8a93a6'), 10)
    return d
s_sem1 = scene('s_semA', SUN('#5a6fb0', '#9fb3e8'), _semana('A', ''), '1ª SEMANA', '#2f3157', ly=300)
s_sem2 = scene('s_semP', SUN('#4f9b7a', '#9fd8b8'), _semana('AP', ''), 'DEPOIS', '#2f6f4a', ly=300)
s_sem3 = scene('s_semI', SUN('#c9573a', '#f2a07a'), _semana('API', ''), 'DEPOIS', '#c9573a', ly=300)
def _over_pa(img, tl, D):
    text(img, 'PA...', 540, 250, 'black', 150, YEL, 14, INK, scale=back_out(clamp((tl - 0.15) / 0.25)) + .001)
def _palavra(img, cam, tl, D):
    pagina(img, cam, 540, 950, 430, 300, linhas=False)
    soft(img, cam, (540, 950), 520, GOLD, 0.55 + 0.1 * math.sin(tl * 6))
    text(img, 'PAI', *cam.p(540, 950), 'black', 330, YEL, 18, INK, scale=cam.z * (back_out(clamp(tl / 0.3)) + .001))
    fx2.god_rays(img, cam, tl, 540, -100)
s_palavra = scene('s_palavra', SUN('#c98a2a', '#f7c46a'), _palavra, None, push=0.08)

# as letras voltam
def _olhando(img, cam, tl, D):
    fx2.god_rays(img, cam, tl)
    rect(img, cam, 40, 1380, 1040, 1440, hexc('#a5703f'), INK, 7)
    chibi(img, cam, 540, 1380, 1.3, tl, **dict(PAI, expr='love', pose='hold', tears=0.6))
    pagina(img, cam, 540, 1250, 200, 90, linhas=False)
    text(img, 'PAI', *cam.p(540, 1255), 'black', 110, YEL, 9, INK, scale=cam.z)
    soft(img, cam, (540, 1250), 300, GOLD, 0.4)
s_olhando = scene('s_olhando', bg('mesa_jantar', 'noite', 5, 0.25), _olhando, 'UM TEMPÃO', '#2f3157', ly=300, push=0.07, lt=1.2)
def _voltam(img, cam, tl, D):
    pagina(img, cam, 540, 960, 430, 460)
    q = clamp(tl / max(0.4, D * 0.7))
    for k, w in enumerate(('O PAI', 'LÊ', 'SOZINHO')):
        letras(img, cam, 540, 780 + k * 190, w, 130, tl, 1 - q, seed=100 + k, spread=0.9, legs=q < 0.95)
    if q > 0.95: fx.confetti(img, ID, tl, 1.0, 40, 3)
s_voltam = scene('s_voltam', SUN('#e3a33a', '#f7d26a'), _voltam, 'NÃO FUGIRAM MAIS', '#c9573a', 0.9, ly=300, lt=0.6)

# o bilhete torto
def torto(img, cam, x, y, txt, size, k, maxw=760, col=hexc('#2f3a8a'), seed=3):
    r = random.Random(seed); words = txt.split(); lines_ = []; cur = ''
    for w in words:
        if len(cur + ' ' + w) * size * 0.58 > maxw and cur: lines_.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines_.append(cur)
    total = sum(len(l) for l in lines_); shown = int(total * k + 0.999); c = 0
    for j, l in enumerate(lines_):
        for i, ch in enumerate(l):
            c += 1
            if c > shown: return
            px = x + (i - (len(l) - 1) / 2) * size * 0.58 + r.uniform(-5, 5); py = y + j * size * 1.25 + r.uniform(-9, 9) + 6 * math.sin(i * 0.9)
            if ch != ' ': text(img, ch, *cam.p(px, py), 'black', int(size * r.uniform(0.85, 1.15)), col, 0, scale=cam.z, rot=r.uniform(-0.25, 0.25))
def _manha(img, cam, tl, D):
    rect(img, cam, -40, 1420, 1120, 1490, hexc('#a5703f'), INK, 7)
    poly(img, cam, [(420, 1440), (680, 1425), (690, 1470), (410, 1480)], PAPER, INK, 6)
    pipo(img, cam, 820, 1400, 1.05, tl, expr='sleep' if tl < 0.6 else 'shock', pose='idle')
    if tl > 0.6: fx.ono(img, ID, 820, 560, '!', tl - 0.6, 1.0, col=YEL)
s_manha = scene('s_manha', bg('cozinha', 'dia', 3), _manha, 'UM DIA', '#e3a33a', ly=300)
def _papel_torto(txt, size=74, speed=1.2, sig=False):
    def d(img, cam, tl, D):
        pagina(img, cam, 540, 960, 440, 520, PAPER, True, 0)
        torto(img, cam, 540, 640, txt, size, clamp(tl * speed / max(0.5, D * 0.75)) if speed else 1.0)
        if sig and tl > D * 0.6: torto(img, cam, 700, 1350, 'PAI', 90, 1.0, seed=9)
    return d
s_torta = scene('s_torta', SUN('#c9a24a', '#f7dc8a'), _papel_torto('PIPO', 150, 0), 'LETRA TORTA', '#2f3157', ly=300, push=0.07)
s_bil1 = scene('s_bil1', SUN('#c9a24a', '#f7dc8a'), _papel_torto('FILHO, EU SABIA QUE VOCÊ SABIA.', 84, 1.3), None, push=0.06)
s_bil2 = scene('s_bil2', SUN('#d0577a', '#f0a0b8'), _papel_torto('OBRIGADO POR SENTAR DO MEU LADO.', 84, 1.2, True), None, push=0.06)
def _abraco(img, cam, tl, D):
    chibi(img, cam, 620, 1800, 1.65, tl, **dict(PAI, expr='love' if tl > .5 else 'happy', pose='hug', tears=0.6))
    pipo(img, cam, 400, 1790, 1.4, tl, expr='happy', pose='hug'); fx2.live_hearts(img, ID, tl, 10, 900, 7)
s_abraco = scene('s_abraco', bg('cozinha', 'dia', 3, 0.05), _abraco)

# aqui fora
s_cidade = scene('s_cidade', bg('cidade', 'tarde', 5), lambda i, c, tl, D: text(i, 'AS LETRAS NÃO FOGEM.', 540, 640, 'black', 92, CREAM, 14, INK, scale=back_out(clamp((tl - 0.9) / 0.2)) + .001, maxw=900), 'AQUI FORA', '#2f3157', ly=300)
def _balcao(img, cam, tl, D):
    rect(img, cam, -40, 1420, 1120, 1500, hexc('#c9cfd8'), INK, 7); rect(img, cam, -40, 1500, 1120, 1960, hexc('#8a93a6'), INK, 7)
    chibi(img, cam, 820, 1400, 1.0, tl, **dict(AJUDA, expr='neutral', pose='point', talk=True))
    chibi(img, cam, 330, 1800, 1.5, tl, **dict(OUTRA, expr='embarrassed', pose='hold', sweat=1.0))
    pagina(img, cam, 520, 1270, 150, 110, linhas=True)
    text(img, 'FICHA', *cam.p(520, 1215), 'black', 46, INK, 0, scale=cam.z)
s_balcao = scene('s_balcao', bg('farmacia', 'dia', 2), _balcao, 'GENTE GRANDE', '#2f3157', ly=300)
def _naori(img, cam, tl, D):
    chibi(img, cam, 540, 1800, 1.7, tl, **dict(CROWD[2], expr='cry_laugh', pose='point'))
    if tl > 0.25:
        k = clamp((tl - 0.25) / 0.25)
        line(img, cam, (200, 700), (200 + 680 * k, 700 + 900 * k), hexc('#e3252d'), 46)
        if k >= 1: line(img, cam, (880, 700), (880 - 680 * clamp((tl - 0.5) / 0.25), 700 + 900 * clamp((tl - 0.5) / 0.25)), hexc('#e3252d'), 46)
s_naori = scene('s_naori', SUN('#8a93a6', '#c2c9d6'), _naori, 'NÃO RI', '#e3252d', 1.2, ly=300)
def _senta(img, cam, tl, D):
    rect(img, cam, 120, 1500, 960, 1560, hexc('#8a5a32'), INK, 7)
    chibi(img, cam, 380, 1520, 1.15, tl, **dict(OUTRA, expr='happy', pose='sit'))
    chibi(img, cam, 720, 1520, 1.15, tl, **dict(CROWD[0], expr='happy', pose='sit', talk=True))
    pagina(img, cam, 550, 1270, 130, 90, linhas=True)
    fx2.live_hearts(img, ID, tl, 6, 900, 3)
s_senta = scene('s_senta', bg('praca', 'tarde', 3), _senta, 'SENTA DO LADO', '#4f9b7a', 1.1, ly=300)

# hoje, no ponto
def _hoje(img, cam, tl, D):
    placa(img, cam, 540, 330, tl, 0.0, 400, 110, legs=False)
    soft(img, cam, (540, 330), 420, GOLD, 0.3)
    chibi(img, cam, 300, 1800, 1.35, tl, **dict(PAI, expr='happy', pose='point', talk=True))
    pipo(img, cam, 760, 1780, 1.1, tl, expr='love', pose='idle')
s_hoje = scene('s_hoje', bg('onibus_frente', 'dia', 1, 0.0, 0, num='47', driver=False), _hoje, None, push=0.05)
def _over_placa_ok(img, tl, D):
    placa(img, ID, 540, 215, tl, 0.0, 360, 90, legs=False)
    soft(img, ID, (540, 215), 380, GOLD, 0.25)

# ------------------------------------------------------------------ storyboard
SB = [
 [(0, 'quente', s_open, True), (1.55, 'quente', s_onibus, False), (3.35, 'quente', D_('vergonha', talk=True, balao='ESQUECI OS ÓCULOS...', by=250, cy=900), True), (4.75, 'quente', s_oculos, False)],
 [(0, 'quente', P_('desconfiado', PONTO_B), True), (1.15, 'drama', D_('neutral', SUN('#3f6fb0', '#8fb3e8'), over=_lab('ELE NÃO USA ÓCULOS', '#e3252d', 0.1, 230, 0.85)), True)],
 [(0, 'quente', P_('worried', SUN('#3f8f6a', '#8fd0a8'), talk=True), True), (0.85, 'quente', s_esc1, False), (3.6, 'quente', P_('desconfiado', SUN('#7a4f9a', '#b89ae0'), talk=True), True), (4.7, 'quente', s_esc4, False), (5.45, 'quente', s_esc2, False)],
 [(0, 'quente', s_rua, False), (1.2, 'quente', s_fogem, False), (2.95, 'frio', D_('sad', SUN('#5a6070', '#8a93a6'), over=_orbita), True)],
 [(0, 'quente', s_cardapio, False), (1.5, 'quente', s_menu, False), (2.4, 'quente', D_('happy', LANCHE_B, talk=True, balao='QUERO O MESMO QUE O MENINO.', by=250, cy=900), True), (4.0, 'quente', s_lanche, False)],
 [(0, 'quente', s_bilhete, False), (1.3, 'quente', s_entrega, False), (2.4, 'quente', D_('happy', SALA_B, talk=True, balao='LÊ VOCÊ, QUE EU GOSTO DA SUA VOZ.', by=250, cy=900), True), (4.4, 'quente', P_('happy', SALA_B, talk=True, extras=('faisca',)), True)],
 [(0, 'quente', P_('love', SALA_B, over=_lab('EU ACHAVA BONITO', '#d0577a', 0.3)), True), (2.1, 'frio', s_vergonha, False), (3.2, 'frio', D_('vergonha', bg('sala', 'noite', 4, 0.35, 7), over=_lab('VERGONHA', '#5a6070', 0.1)), True)],
 [(0, 'sepia', s_roca, False), (1.25, 'sepia', K_('sad', kw0=dict(sweat=1.0)), True), (2.3, 'sepia', s_sol, False), (3.4, 'sepia', s_irmaos, False), (5.0, 'sepia', K_('happy'), True)],
 [(0, 'quente', P_('happy', SUN('#2f6f73', '#5fb3a4'), talk=True), True), (2.5, 'quente', s_fone, False)],
 [(0, 'noite', s_licao, False), (1.9, 'noite', P_('worried', NOITE_B, talk=True, balao='PAI, NÃO ENTENDI.', by=250), True), (4.5, 'noite', s_livro, False)],
 [(0, 'noite', D_('shock', NOITE_B, balao='EU?', by=250, extras=('linhas_choque',)), True), (1.3, 'noite', D_('congelado', NOITE_B, talk=True, balao='AJUDAR VOCÊ?', by=250), True)],
 [(0, 'noite', s_juntos, False), (1.4, 'noite', s_dedo, False), (3.6, 'noite', P_('happy', NOITE_B, talk=True), True), (4.8, 'noite', s_noites, False)],
 [(0, 'quente', s_sem1, False), (1.4, 'quente', D_('determined', NOITE_B), True), (3.05, 'quente', s_sem2, False), (4.2, 'quente', P_('happy', NOITE_B), True), (5.15, 'quente', s_sem3, False)],
 [(0, 'noite', D_('worried', NOITE_B, talk=True, tears=0.6, over=_over_pa), True), (1.6, 'quente', s_palavra, False), (3.0, 'sonho', D_('deslumbrado', SUN('#e3a33a', '#f7d26a'), talk=True, tears=1.0, balao='AQUI TÁ ESCRITO PAI?', by=250), True)],
 [(0, 'sonho', s_olhando, False), (3.1, 'sonho', s_voltam, False), (4.6, 'sonho', D_('orgulho', NOITE_B, tears=0.9), True)],
 [(0, 'quente', s_manha, False), (1.5, 'quente', P_('shock', MANHA_B), True), (3.3, 'quente', s_torta, False)],
 [(0, 'quente', s_bil1, False), (2.2, 'quente', P_('chorando_rio', MANHA_B), True), (3.7, 'quente', s_bil2, False), (5.5, 'sonho', s_abraco, False)],
 [(0, 'quente', s_cidade, False), (1.6, 'quente', P_('happy', CIDADE_B, talk=True), True), (3.2, 'frio', s_balcao, False), (4.85, 'frio', close(OUTRA, 'vergonha', bg('farmacia', 'dia', 2, 0, 7)), True),
  (7.1, 'quente', s_naori, False), (8.7, 'quente', s_senta, False)],
 [(0, 'quente', s_hoje, False), (1.6, 'quente', D_('orgulho', PONTO_B, talk=True, over=_over_placa_ok), True), (3.3, 'quente', P_('love', PONTO_B, tears=0.6), True), (5.35, 'quente', s_end, True), (99, 'quente', loop_end, True)],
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
