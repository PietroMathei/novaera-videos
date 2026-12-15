"""Nesta Cidade 1512-18 — 'A mochila que pesa'. Storyboard + desenho de cada plano.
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
import tito as T

# ------------------------------------------------------------------ elenco
KAUE = dict(kid=True, skin='escura', hair='afro', hair_col='preto', shirt='#e3553a', pants='#3a3f52', blink_seed=2)
LARA = dict(kid=True, skin='clara', hair='pigtails', hair_col='ruivo', shirt='#f2c94c', pants='#5a6fb0', dress=True, blink_seed=4)
ROSA = dict(skin='morena', hair='bun', hair_col='preto', shirt='#e9e2d2', pants='#5a5f73', apron='#7fb3d5', age=0.6, hat='gorro', blink_seed=5)
TEO = dict(kid=True, skin='parda', hair='curly', hair_col='castanho', glasses=True, shirt='#5fa86a', pants='#3d4f7a', blink_seed=6)
PROF = dict(skin='clara', hair='side', hair_col='grisalho', glasses=True, shirt='#7a5fa8', pants='#3a3f52', mustache=True, age=0.5)
PROF2 = dict(skin='media', hair='long', hair_col='castanho', shirt='#c96a8a', dress=True, age=0.3)
KIDS = [dict(kid=True, skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=i)
        for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                             ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'buzz', 'preto', '#f7a541'),
                                             ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0')])]
BRICK = hexc('#c9573a'); BRICK_D = hexc('#9c3f28'); BRICK_L = hexc('#e07a58')
BAG = hexc('#3f63b8'); BAG_D = hexc('#2c4785')
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d'); GREEN = hexc('#4fbf6a')
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'

def C(): return Cam(1, 0, 0, 540, 900)
def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)

# ------------------------------------------------------------------ objetos
def tijolo(img, cam, x, y, s=1.0, label=None, glow=0.0, rot=0.0, col=None):
    if glow > 0: circle(img, cam, (x, y), 150 * s, lerpc(YEL, CREAM, 0.4))
    w, h = 110 * s, 52 * s
    pts = [(-w, -h), (w, -h), (w, h), (-w, h)]
    cs, sn = math.cos(rot), math.sin(rot)
    P = [(x + px * cs - py * sn, y + px * sn + py * cs) for px, py in pts]
    poly(img, cam, [(p[0] + 8 * s, p[1] + 10 * s) for p in P], BRICK_D)
    poly(img, cam, P, col or BRICK, INK, max(2, 6 * s))
    for u in (-0.33, 0.33):
        a = (x + u * w * cs - (-h * 0.9) * sn, y + u * w * sn + (-h * 0.9) * cs)
        line(img, cam, a, (a[0] - 6 * s * sn, a[1] + 6 * s * cs), BRICK_L, 5 * s)
    if label:
        px, py = cam.p(x, y)
        text(img, label, px, py, 'black', int(max(12, 44 * s * cam.z)), CREAM, int(max(2, 5 * s * cam.z)), INK, rot=-rot)

def mochila(img, cam, x, y, s=1.0, n=0, labels=(), t=0.0, open_=0.0, seed=1, col=None, sag=0.0):
    """mochila escolar de frente (x,y = centro). n tijolos saindo pelo zíper. sag = deformação de peso."""
    c = col or BAG
    w, h = 170 * s * (1 + 0.15 * sag), 210 * s * (1 - 0.08 * sag)
    limb(img, cam, (x - 100 * s, y - h + 10 * s), (x - 60 * s, y - h - 70 * s), BAG_D, 26 * s, 5 * s)
    limb(img, cam, (x + 100 * s, y - h + 10 * s), (x + 60 * s, y - h - 70 * s), BAG_D, 26 * s, 5 * s)
    rrect(img, cam, x - w, y - h, x + w, y + h, 70 * s, c, INK, 8 * s)
    rnd = random.Random(seed)
    if n > 0:
        for k in range(min(n, 9)):
            bx = x + (k % 3 - 1) * 95 * s + rnd.uniform(-10, 10) * s
            by = y - h + 10 * s - (k // 3) * 60 * s
            tijolo(img, cam, bx, by, 0.75 * s, labels[k] if k < len(labels) else None, rot=rnd.uniform(-0.25, 0.25))
    rrect(img, cam, x - w * 0.95, y - h * 0.62, x + w * 0.95, y - h * 0.5, 10 * s, BAG_D)
    rrect(img, cam, x - w * 0.7, y + h * 0.05, x + w * 0.7, y + h * 0.8, 40 * s, lerpc(c, CREAM, 0.15), INK, 6 * s)
    line(img, cam, (x - w * 0.55, y + h * 0.18), (x + w * 0.55, y + h * 0.18), INK, 5 * s)
    circle(img, cam, (x + w * 0.4, y + h * 0.18), 12 * s, YEL, INK, 4 * s)

def kid_bag(img, cam, ch, x, y, s, t, n=0, labels=(), expr='neutral', pose='idle', bend=0.0, drag=False, bagcol=None, **kw):
    """criança (ou adulto) com a mochila do lado. bend 0..1 = curvatura (abaixa o corpo)."""
    yy = y + bend * 60 * s
    if ch == 'pipo': a = pipo(img, cam, x, yy, s, t, expr=expr, pose=pose, **kw)
    else: a = chibi(img, cam, x, yy, s, t, **dict(ch, expr=expr, pose=pose, **kw))
    cx, cy = a['chest']
    bs = s * (0.55 + 0.05 * min(n, 8))
    by = (y - 120 * s) if drag else cy + 30 * s + bend * 50 * s
    bx = cx + 170 * s + (60 * s if drag else 0)
    mochila(img, cam, bx, by, bs, n, labels, t, seed=hash(str(x)) % 99, col=bagcol, sag=min(1, n / 8))
    return a

def bg_escola(tod='dia', seed=3):
    return lambda img, cam, t: SETS['escola'](img, cam, t, tod, seed)
def bg_sala(tod='dia'):
    return lambda img, cam, t: SETS['sala_aula'](img, cam, t, tod, 4)
def bg_cinza(img, cam, t):
    img[:] = vgrad(hexc('#5a6274'), hexc('#2f3546'))

def degraus(img, cam, t, n=7, y0=1880):
    """escada da escola vista de frente (fundo + degraus)."""
    SETS['escola'](img, cam, t, 'tarde', 3)
    for k in range(n):
        y = y0 - k * 150; w = 520 - k * 40
        rect(img, cam, 540 - w, y - 150, 540 + w, y, lerpc(hexc('#b9aa94'), hexc('#d8cbb6'), k / n), INK, 6)
        rect(img, cam, 540 - w, y - 150, 540 + w, y - 128, hexc('#e9dfcd'))
    line(img, cam, (540 - 520, y0), (540 - 520 + 6 * 40 + 40, y0 - 7 * 150), hexc('#6b5d4c'), 14)
    line(img, cam, (540 + 520, y0), (540 + 520 - 6 * 40 - 40, y0 - 7 * 150), hexc('#6b5d4c'), 14)

def haha(img, cam, tl, n=6, seed=2):
    rnd = random.Random(seed)
    for i in range(n):
        k = tl - i * 0.12
        if k > 0: fx.ono(img, cam, rnd.uniform(150, 930), rnd.uniform(380, 900), rnd.choice(['HAHA!', 'KKKK', 'HAHAHA']), k, 0.65, col=CREAM, rot=rnd.uniform(-0.2, 0.2))

def brick_fall(img, cam, x, y, tl, label=None, t0=0.0, s=1.0):
    k = tl - t0
    if k < 0: return
    q = ease_in(clamp(k / 0.3))
    yy = lerp(y - 700, y, q)
    tijolo(img, cam, x, yy, s, label, rot=0.3 * (1 - q))
    if k > 0.3: fx.ono(img, cam, x + 150, y - 150, 'PLOFT!', k - 0.3, 0.7, col=YEL)
    if 0.3 < k < 0.9: fx2.poof(img, cam, x, y + 40, (k - 0.3) / 0.6, 0.8)

def hold_brick(img, cam, x, y, k, label='PIPO', s=1.0):
    fx3.hand_insert(img, cam, k, 'right', (x, y), lambda im, c, hx, hy: tijolo(im, c, hx, hy - 40 * s, 0.9 * s, label), PIPO_SKIN, PIPO_SLEEVE, s)

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande (~42%) + a regra já visível (mochila com tijolos ao lado + etiqueta)."""
    LC.close(img, tl, 'pipo', 'shock', 0.42, 430, 840, bg=bg_escola('dia', 3), push=0.04, D=D + 1)
    mochila(img, ID, 860, 1500, 0.85, 5, ('HAHA',), tl, seed=3, sag=0.6)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 820, 1180, '+1 TIJOLO', 1.0, '#c9302c')

def s_rule(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['escola'](img, cam, tl, 'dia', 3)
    for i, kx in enumerate((160, 340, 760, 930)):
        chibi(img, cam, kx, 1560 + (i % 2) * 60, 0.85, tl + i, **dict(KIDS[i], expr='laugh', pose='point' if i % 2 else 'cry_laugh' if False else 'point'))
    a = kid_bag(img, cam, KIDS[4], 540, 1720, 1.2, tl, n=1 + int(tl > 0.8), expr='embarrassed', blush=0.8)
    haha(img, cam, tl, 4)
    brick_fall(img, cam, a['chest'][0] + 220, a['chest'][1] - 80, tl, None, 0.5, 0.8)

def s_brick_insert(img, tl, D, gt):
    fx.sunburst(img, tl, '#9fc3d8', '#c8e0ea')
    cam = push_in(tl, D, 0.06)
    mochila(img, cam, 540, 1150, 1.6, 3 if tl > 0.35 else 2, (), tl, seed=5, sag=0.4)
    brick_fall(img, cam, 540, 820, tl, 'HAHA', 0.05, 1.3)
    fx3.flip_counter(img, ID, 540, 330, 3 if tl > 0.35 else 2, tl, 1, 2, 0.9, 'TIJOLOS')

def s_junto(img, tl, D, gt):
    cam = push_in(tl, D, 0.05)
    SETS['parquinho'](img, cam, tl, 'dia', 2)
    chibi(img, cam, 330, 1650, 1.15, tl, **dict(KIDS[0], expr='laugh', pose='cheer'))
    chibi(img, cam, 750, 1650, 1.15, tl, **dict(KIDS[1], expr='cry_laugh', pose='arms_up'))
    fx3.label_pop(img, ID, 540, 420, 'RIR JUNTO', clamp(tl / 0.25), '#2f7a4a')
    if tl > 0.3: fx.emoji(img, ID, 540, 640, 'heart', back_out(clamp((tl - 0.3) / 0.2)) + 0.01, tl)

def s_de(img, tl, D, gt):
    cam = push_in(tl, D, 0.06)
    SETS['parquinho'](img, cam, tl, 'dia', 2)
    fx2.spotlight(img, cam, 540, 1500, 320, 0.45)
    for i, kx in enumerate((170, 360, 720, 910)):
        chibi(img, cam, kx, 1500, 0.8, tl + i, **dict(KIDS[(i + 2) % 6], expr='evil', pose='point'))
    kid_bag(img, cam, KIDS[5], 540, 1760, 1.15, tl, n=2, expr='sad', tears=0.5)
    fx3.label_pop(img, ID, 540, 420, 'RIR DE VOCÊ', clamp(tl / 0.25), '#c9302c')
    brick_fall(img, cam, 740, 1380, tl, None, 0.4, 0.8)

def s_kaue_trip(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.05, 540, 1300), tl, clamp((tl - 0.45) / 0.1) * clamp(1 - (tl - 0.55) / 0.4), 16)
    SETS['quadra'](img, cam, tl, 'dia', 6)
    fall = ease_in(clamp((tl - 0.25) / 0.3))
    a = chibi(img, cam, 400 + tl * 160, 1650 + fall * 120, 1.25, tl, **dict(KAUE, expr='shock' if fall > 0 else 'happy', pose='run' if fall < 0.5 else 'arms_up'))
    circle(img, cam, (560, 1660), 26, hexc('#7a6a55'))
    if tl > 0.5: fx.ono(img, cam, 760, 1250, 'TUM!', tl - 0.5, 0.9, col=CREAM)
    fx3.label_pop(img, ID, 540, 330, 'RECREIO', 1.0, '#2f3157')

def s_crowd_laugh(img, tl, D, gt):
    cam = drift(tl, D, -60)
    SETS['escola'](img, cam, tl, 'dia', 5)
    for i in range(9):
        ch = KIDS[i % 6] if i < 6 else random_cast(70 + i)
        chibi(img, cam, 60 + i * 120, 1500 + (i % 3) * 90, 0.8, tl * 1.3 + i, **dict(ch, expr='cry_laugh' if i % 2 else 'laugh', pose='point' if i % 3 == 0 else 'hands_face' if i % 3 == 1 else 'cheer'))
    F4.texto_impacto(img, 'HAHAHAHA', tl - 0.1, YEL, 640, 150)

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle'):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, 540, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, **kw)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 64, shout=shout, col=YEL if shout else CREAM)
    f.__qualname__ = 's_close_' + (char if isinstance(char, str) else 'x') + '_' + expr
    return f

def s_into_bag(label, n, col_bg=('#f7a541', '#ffcf7a'), who=None):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, *col_bg)
        cam = push_in(tl, D, 0.06)
        if who: fx3.label_pop(img, ID, 540, 330, who, 1.0, '#2f3157')
        mochila(img, cam, 540, 1250, 1.5, n if tl > 0.35 else n - 1, (label,) * n, tl, seed=n, sag=min(1, n / 6))
        brick_fall(img, cam, 540, 900, tl, label, 0.05, 1.2)
    f.__qualname__ = 's_into_bag'
    return f

def s_lara_board(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    rrect(img, cam, 140, 480, 940, 980, 20, hexc('#2f5a46'), hexc('#8a5e3c'), 18)
    text(img, '7 + 5 = 13', *cam.p(540, 720), 'black', int(120 * cam.z), CREAM, 0)
    F4.circulo(img, cam, 760, 720, 150, tl - 0.5)
    chibi(img, cam, 300, 1800, 1.3, tl, **dict(LARA, expr='worried' if tl < 0.6 else 'embarrassed', pose='point'))
    haha(img, cam, tl - 0.7, 3, 5)

def s_rosa_tray(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.05, 540, 1150), tl, clamp((tl - 0.5) / 0.1) * clamp(1 - (tl - 0.6) / 0.4), 18)
    SETS['lanchonete'](img, cam, tl, 'dia', 3)
    a = chibi(img, cam, 420, 1820, 1.45, tl, **dict(ROSA, expr='neutral' if tl < 0.45 else 'shock', pose='hold' if tl < 0.45 else 'hands_face'))
    q = ease_in(clamp((tl - 0.3) / 0.3))
    hx, hy = a['hands'][1]
    tx, ty = lerp(hx + 60, 760, q), lerp(hy - 20, 1820, q)
    rrect(img, cam, tx - 160, ty - 18, tx + 160, ty + 18, 10, hexc('#9aa0a8'), INK, 5)
    for k in range(3):
        circle(img, cam, (tx - 90 + k * 90 + q * (k - 1) * 120, ty - 40 - q * 200 * math.sin(k + 1)), 34, hexc('#f4efe6'), INK, 4)
    if tl > 0.55: fx.ono(img, cam, 800, 1400, 'CRASH!', tl - 0.55, 1.0, col=RED_)

def s_teachers_laugh(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    SETS['lanchonete'](img, cam, tl, 'dia', 3)
    chibi(img, cam, 320, 1800, 1.3, tl, **dict(PROF, expr='laugh', pose='point'))
    chibi(img, cam, 770, 1800, 1.3, tl + 1, **dict(PROF2, expr='cry_laugh', pose='hands_face'))
    fx3.label_pop(img, ID, 540, 330, 'ATÉ OS PROFESSORES', clamp(tl / 0.25), '#2f3157')
    haha(img, cam, tl - 0.3, 3, 9)

def s_rosa_drag(img, tl, D, gt):
    cam = drift(tl, D, 70)
    SETS['corredor'](img, cam, tl, 'tarde', 2)
    a = chibi(img, cam, 640 - tl * 60, 1720, 1.3, tl, **dict(ROSA, expr='sad', pose='walk', sweat=0.6))
    by = 1640
    for k in range(6): line(img, cam, (a['chest'][0] + 300 + k * 50, by + 140), (a['chest'][0] + 520 + k * 60, by + 140), hexc('#8a7a65'), 6)
    mochila(img, cam, a['chest'][0] + 280, by, 1.2, 9, ('HAHA', '', 'KKK'), tl, seed=8, sag=1.0)
    days = ['SEG', 'TER', 'QUA', 'QUI', 'SEX']
    d = min(4, int(tl / D * 5))
    fx3.label_pop(img, ID, 540, 330, days[d], 1.0, '#c9302c')
    fx.ono(img, cam, 900, 1450, 'SHHRK', (tl * 1.5) % 1, 0.6, col=CREAM)

def s_crowd_bent(img, tl, D, gt):
    cam = drift(tl, D, -70)
    SETS['rua'](img, cam, tl, 'tarde', 11)
    for k in range(6):
        ch = random_cast(30 + k)
        kid_bag(img, cam, ch, 90 + k * 180, 1560 + (k % 2) * 90, 0.85, tl + k, n=3 + k, expr='worried', pose='walk', bend=0.8)
    fx3.label_pop(img, ID, 540, 330, 'METADE DA CIDADE', clamp(tl / 0.3), '#2f3157')

def s_normal(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1150)
    SETS['ponto_onibus'](img, cam, tl, 'tarde', 2)
    kid_bag(img, cam, random_cast(44), 380, 1850, 1.4, tl, n=7, expr='neutral', bend=1.0)
    chibi(img, cam, 820, 1850, 1.3, tl + 2, **dict(random_cast(47), expr='neutral', pose='phone'))
    F4.balao(img, ID, 760, 700, 'NORMAL...', tl - 0.3, (0, 1), 56)

def s_door_teo(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    x = lerp(1150, 600, ease_out(clamp(tl / 0.6)))
    kid_bag(img, cam, TEO, x, 1840, 1.4, tl, n=0, expr='worried', pose='walk' if tl < 0.6 else 'wave')
    fx3.label_pop(img, ID, 540, 330, 'ALUNO NOVO', clamp((tl - 0.3) / 0.25), '#2f7a4a')

def s_teo_label(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc1a1', '#b7e2cc')
    cam = push_in(tl, D, 0.06, 540, 1000)
    chibi(img, cam, 540, 2000, 2.0, tl, **dict(TEO, expr='embarrassed', pose='idle', blush=0.8))
    F4.setinha_olha(img, ID, 640, 780, 'GAGUEJAVA', tl - 0.2, 1)

def s_teo_talk(img, tl, D, gt):
    LC.close(img, tl, TEO, 'vergonha', 0.42, 540, 840, bg=bg_sala(), talk=True, push=0.05, D=D)
    txt = 'ME... MEU NOME É T... TÉO'
    n = int(len(txt) * clamp(tl / (D * 0.85))) + 1
    F4.balao(img, ID, 540, 300, txt[:n], 0.5, (0, 1), 60)

def s_class_explodes(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.05), tl, clamp(1 - tl / 0.9), 16)
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    for i in range(6):
        chibi(img, cam, 110 + i * 172, 1550 + (i % 2) * 140, 0.9, tl * 1.4 + i, **dict(KIDS[i], expr='cry_laugh', pose='hands_face' if i % 2 else 'point'))
    F4.texto_impacto(img, 'KKKKKKK', tl - 0.05, YEL, 620, 170)

def s_pipo_tiny_laugh(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'laugh', 0.4, 540, 840, bg=bg_sala(), push=0.05, D=D)
    F4.balao(img, ID, 820, 330, 'hihi', tl - 0.2, (-0.4, 1), 44)

def s_tiny_brick(img, tl, D, gt):
    """o tijolinho do Pipo caindo na mochila do Téo (ninguém percebe)"""
    cam = push_in(tl, D, 0.07, 540, 1300)
    SETS['sala_aula'](img, cam, tl, 'dia', 4)
    a = kid_bag(img, cam, TEO, 420, 2000, 1.7, tl, n=4, expr='sad', bend=0.3)
    k = tl - 0.2
    if k > 0:
        q = ease_in(clamp(k / 0.35)); bx = a['chest'][0] + 290; by = lerp(400, a['chest'][1] - 150, q)
        tijolo(img, cam, bx, by, 0.35, None, rot=0.4)
    fx3.label_pop(img, ID, 540, 330, 'SÓ UM POUQUINHO', clamp(tl / 0.25), '#2f3157')

def s_dia(n, sub, col):
    def f(img, tl, D, gt):
        SETS['escola_portao'](img, push_in(tl, D, 0.05), tl, 'dia', 11)
        F4.dia_card(img, tl, n, tl, sub, col, 760)
    f.__qualname__ = 's_dia'
    return f

def s_cement(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['escola_portao'](img, cam, tl, 'dia', 11)
    a = chibi(img, cam, 380, 1800, 1.35, tl, **dict(TEO, expr='worried', pose='walk', sweat=0.8))
    cx, cy = a['chest']
    rrect(img, cam, cx + 80, cy - 220, cx + 470, cy + 260, 60, hexc('#cfc6b4'), INK, 8)
    text(img, 'CIMENTO', *cam.p(cx + 275, cy - 30), 'black', int(56 * cam.z), hexc('#6b5d4c'), 0)
    text(img, '50 KG', *cam.p(cx + 275, cy + 60), 'black', int(80 * cam.z), RED_, 0)
    fx.ono(img, cam, 820, 900, 'UFF!', (tl % 0.9) / 0.9, 0.7, col=CREAM)

def s_cart(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['rua'](img, cam, tl, 'dia', 9)
    a = chibi(img, cam, 300 + tl * 60, 1700, 1.25, tl, **dict(TEO, expr='worried', pose='walk', sweat=1.0))
    x = a['chest'][0] + 330
    line(img, cam, (a['hands'][1][0], a['hands'][1][1]), (x - 120, 1300), INK, 10)
    rect(img, cam, x - 150, 1300, x + 150, 1620, hexc('#c9302c'), INK, 7)
    for gx in range(5): line(img, cam, (x - 150 + gx * 75, 1300), (x - 150 + gx * 75, 1620), hexc('#8a1f1c'), 5)
    for k in range(6): tijolo(img, cam, x - 90 + (k % 3) * 90, 1270 - (k // 3) * 55, 0.7, None, rot=0.1 * (k - 2))
    for sx in (-1, 1): circle(img, cam, (x + sx * 110, 1660), 40, hexc('#3a3f52'), INK, 6)
    fx.ono(img, cam, 820, 1050, 'NHEC', (tl % 0.7) / 0.7, 0.6, col=CREAM)

def s_alone(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala_aula'](img, cam, tl, 'tarde', 4)
    for i in range(4):
        chibi(img, cam, 120 + i * 130, 1550, 0.75, tl + i, **dict(KIDS[i], expr='happy', pose='idle', talk=(int(tl * 3 + i) % 2 == 0)))
    kid_bag(img, cam, TEO, 830, 1750, 1.05, tl, n=8, expr='sad', bend=0.6)
    F4.balao(img, ID, 830, 1000, '...', tl - 0.2, (0, 1), 70)
    fx3.label_pop(img, ID, 540, 330, 'PAROU DE FALAR', clamp(tl / 0.25), '#2f3546')

def s_quinta(img, tl, D, gt):
    fx.sunburst(img, tl, '#4a78c9', '#6f9ae0')
    text(img, 'QUINTA-FEIRA', 540, 860, 'black', 130, CREAM, 12, INK, scale=back_out(clamp(tl / 0.2)) + 0.001)
    fx3.flip_counter(img, ID, 540, 1150, 15, tl, 1, 2, 1.0, 'DEZEMBRO') if False else None

def s_stairs(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1200)
    degraus(img, cam, tl)
    rnd = random.Random(3)
    for i in range(4):
        chibi(img, cam, 300 + i * 160, 1420 - i * 150, 0.6, tl + i, **dict(KIDS[i], expr='happy', pose='walk'))
    q = math.sin(tl * 3) * 0.5 + 0.5
    kid_bag(img, cam, TEO, 420, 1880, 1.1, tl, n=9, expr='worried', pose='walk', bend=1.0, drag=True, sweat=1.0)
    fx.ono(img, cam, 820, 1650, 'NHHH!', (tl % 0.9) / 0.9, 0.7, col=CREAM)

def s_sit_step(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1400)
    degraus(img, cam, tl)
    a = chibi(img, cam, 540, 1840, 1.35, tl, **dict(TEO, expr='sad', pose='hug', tears=0.3))
    mochila(img, cam, a['chest'][0], a['chest'][1] + 120, 0.95, 9, (), tl, seed=9, sag=1)
    fx3.label_pop(img, ID, 540, 330, '1º DEGRAU', clamp((tl - 0.6) / 0.25), '#2f3546')

def s_pipo_pull(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    degraus(img, cam, tl)
    chibi(img, cam, 300, 1840, 1.1, tl, **dict(TEO, expr='worried', pose='sit'))
    wob = 12 * math.sin(tl * 25)
    a = pipo(img, cam, 760, 1860, 1.15, tl, expr='determined', pose='hold', sweat=0.9)
    mochila(img, cam, 520 + wob, 1700, 0.9, 9, (), tl, seed=9, sag=1)
    fx.ono(img, cam, 800, 1150, 'NHHH!', (tl % 0.8) / 0.8, 0.8, col=YEL)

def s_inside(img, tl, D, gt):
    """POV: dentro da mochila, um monte de tijolos — e um com o nome PIPO"""
    cam = push_in(tl, D, 0.08, 540, 1000)
    img[:] = hexc('#1d2a4a')
    ellipse(img, cam, 540, 980, 500, 700, hexc('#101828'))
    rnd = random.Random(4)
    names = ['HAHA', 'KKK', 'TÉ-TÉO', 'HIHI', 'HAHA', 'KKK', 'HAHA', 'HIHI', 'KKK', 'HAHA', 'HAHA', 'KKK']
    for k in range(12):
        tijolo(img, cam, 300 + (k % 3) * 240 + rnd.uniform(-20, 20), 760 + (k // 3) * 140, 0.95, names[k], rot=rnd.uniform(-0.2, 0.2), col=hexc('#9c4a35'))
    tijolo(img, cam, 560, 1230, 0.7, 'PIPO', glow=clamp((tl - 0.5) / 0.3) * 0.8, rot=-0.1)
    if tl > 0.6: F4.circulo(img, ID, 560, 1230, 160, tl - 0.6)

def s_name_macro(img, tl, D, gt):
    fx.sunburst(img, tl, '#3a3f52', '#565c74', 14)
    cam = push_in(tl, D, 0.08)
    tijolo(img, cam, 540, 920, 3.2, 'PIPO', rot=-0.06)
    fx2.heartbeat_vignette(img, tl, 70, '#c9302c', 0.45)
    fx3.color_flash(img, tl, '#c9302c', 0.35, 0.5)

def s_small(img, tl, D, gt):
    fx.sunburst(img, tl, '#9a8a7a', '#c2b5a6', 14)
    cam = push_in(tl, D, 0.06)
    hold_brick(img, cam, 540, 1050, tl, 'PIPO', 0.9)
    fx3.label_pop(img, ID, 540, 420, 'PEQUENO. MAS MEU.', clamp((tl - 0.4) / 0.25), '#2f3546')

def s_take(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    mochila(img, cam, 540, 1400, 1.5, 6, (), tl, seed=9, sag=0.8)
    q = ease_out(clamp(tl / 0.6))
    hold_brick(img, cam, 540, lerp(1150, 650, q), 1.0, 'PIPO', 1.0)

def s_put_own(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    a = kid_bag(img, cam, 'pipo', 420, 1900, 1.4, tl, n=1 if tl > 0.45 else 0, labels=('PIPO',), expr='determined')
    brick_fall(img, cam, a['chest'][0] + 240, a['chest'][1] - 60, tl, 'PIPO', 0.15, 0.7)

def s_why(img, tl, D, gt):
    LC.close(img, tl, TEO, 'shock', 0.42, 540, 840, bg=lambda i, c, t: degraus(i, c, t), talk=True, push=0.05, D=D)
    F4.balao(img, ID, 540, 300, 'POR QUÊ?', tl - 0.05, (0, 1), 70)

def s_mine(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'determined', 0.44, 540, 840, bg=lambda i, c, t: degraus(i, c, t), talk=True, push=0.05, D=D)
    F4.balao(img, ID, 540, 290, 'ERA MEU.', tl - 0.05, (0, 1), 70)

def s_one_by_one(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    mochila(img, cam, 540, 1500, 1.0, max(0, 9 - int(tl * 3)), (), tl, seed=9, sag=max(0, 1 - tl / D))
    names = ['KAUÊ', 'LARA', 'BIA', 'JOÃO', 'DUDA', 'NINA', 'RAFA', 'LEO']
    for i in range(6):
        x = 110 + i * 172 + (60 if i >= 3 else 0)
        chibi(img, cam, x if i < 3 else x + 60, 1880, 0.8, tl + i, **dict(KIDS[i], expr='sad' if i % 2 else 'embarrassed', pose='hold'))
    for j in range(8):
        k = tl - 0.25 - j * 0.3
        if 0 < k < 0.7:
            q = ease_out(k / 0.7); tx = lerp(540, 150 + (j % 6) * 160, q); ty = lerp(1350, 1650, q) - math.sin(q * math.pi) * 300
            tijolo(img, cam, tx, ty, 0.7, names[j], rot=q)
    fx3.flip_counter(img, ID, 540, 330, max(0, 30 - int(tl * 6)), tl, 1, 2, 0.9, 'TIJOLOS')

def s_pile(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    rnd = random.Random(7)
    n = int(6 + 24 * clamp(tl / D))
    names = ['KAUÊ', 'LARA', 'HAHA', 'KKK', 'BIA']
    for k in range(n):
        row = int((math.sqrt(8 * k + 1) - 1) / 2)
        tijolo(img, cam, 540 + rnd.uniform(-1, 1) * 380 * (1 - row * 0.12), 1780 - row * 70, 0.7, names[k % 5] if k % 4 == 0 else None, rot=rnd.uniform(-0.3, 0.3))
    fx3.label_pop(img, ID, 540, 330, 'UM POR UM', clamp(tl / 0.25), '#2f7a4a')

def s_sunset(img, tl, D, gt):
    cam = drift(tl, D, 40)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    fx2.god_rays(img, cam, tl, 880, -100, 7, '#fff3c9', 0.22)
    for i in range(5):
        chibi(img, cam, 160 + i * 190, 1700, 0.9, tl + i, **dict(KIDS[i] if i != 2 else TEO, expr='neutral', pose='idle'))
    fx3.label_pop(img, ID, 540, 330, 'FIM DA TARDE', clamp(tl / 0.25), '#c96a2a')

def s_joke(img, tl, D, gt):
    LC.close(img, tl, TEO, 'happy', 0.42, 540, 840, bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3), talk=True, push=0.05, D=D)
    txt = 'S-sabe o que o... o tijolo disse?'
    n = int(len(txt) * clamp(tl / (D * 0.9))) + 1
    F4.balao(img, ID, 540, 300, txt[:n], 0.5, (0, 1), 52)

def s_devagar(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc1a1', '#b7e2cc')
    for i, w in enumerate(['DEVAGAR.', 'TRAVANDO.']):
        k = tl - i * D * 0.45
        if k > 0: text(img, w, 540, 720 + i * 220, 'black', 120, CREAM if i == 0 else YEL, 12, INK, scale=back_out(clamp(k / 0.2)) + 0.001)

def s_laugh_with(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['escola'](img, cam, tl, 'tarde', 3)
    for i in range(5):
        x = 140 + i * 200
        if i == 2: chibi(img, cam, x, 1760, 1.05, tl, **dict(TEO, expr='cry_laugh', pose='cheer'))
        elif i == 3: pipo(img, cam, x, 1760, 0.95, tl, expr='laugh', pose='arms_up')
        else: chibi(img, cam, x, 1700 + (i % 2) * 80, 0.9, tl + i, **dict(KIDS[i], expr='laugh', pose='cheer'))
    fx3.label_pop(img, ID, 540, 330, 'COM ELE', clamp((tl - 0.2) / 0.25), '#2f7a4a')
    fx.confetti(img, ID, tl, clamp(tl / D), 40)

def s_fly(img, tl, D, gt):
    q = clamp(tl / D)
    cam = Cam(1, 0, -260 * ease_io(q), 540, 900)
    SETS['escola'](img, Cam(1, 0, -120 * ease_io(q), 540, 900), tl, 'tarde', 3)
    by = lerp(1450, 650, ease_out(q))
    line(img, ID, (540 + 10 * math.sin(tl * 3), by + 230), (500, 1900), CREAM, 5)
    mochila(img, ID, 540 + 20 * math.sin(tl * 2), by, 1.0, 0, (), tl, col=hexc('#5fb0e8'))
    for k in range(5): fx.sparkle(img, ID, 540 + 260 * math.cos(k * 1.3 + tl * 2), by + 200 * math.sin(k * 2.1 + tl), 20, YEL)
    fx3.label_pop(img, ID, 540, 330, 'LEVE COMO UM BALÃO', clamp((tl - 0.3) / 0.25), '#2f7a4a')

def s_camera(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'neutral', 0.42, 540, 840, bg=lambda i, c, t: (SETS['rua'](i, c, t, 'tarde', 3), fx.blur(i, 9)), talk=True, push=0.06, D=D, look=(0, 0))

def s_heart(img, tl, D, gt):
    fx.sunburst(img, tl, '#3a3f52', '#565c74', 14)
    cam = push_in(tl, D, 0.06)
    from chibi import _heart
    poly(img, cam, _heart(540, 980, 330), hexc('#e8415a'), INK, 10)
    k = tl - 0.3
    if k > 0: tijolo(img, cam, 540, lerp(400, 960, ease_in(clamp(k / 0.35))), 1.0, 'KKK')
    fx3.label_pop(img, ID, 540, 330, 'PESA POR DENTRO', clamp((tl - 0.6) / 0.25), '#c9302c')

def s_lesson(txt, col, c1, c2, draw=None):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, 520, 'black', 140, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001)
    f.__qualname__ = 's_lesson'
    return f

def _two_laugh(img, cam, tl):
    chibi(img, cam, 330, 1750, 1.2, tl, **dict(KIDS[0], expr='laugh', pose='cheer'))
    chibi(img, cam, 750, 1750, 1.2, tl, **dict(TEO, expr='cry_laugh', pose='arms_up'))

def _no_point(img, cam, tl):
    chibi(img, cam, 540, 1800, 1.3, tl, **dict(KIDS[2], expr='determined', pose='cross'))
    if tl > 0.25: F4.circulo(img, ID, 540, 1350, 330, tl - 0.25)

def s_final_q(img, tl, D, gt):
    s_laugh_with(img, tl + 2.5, D + 2.5, gt)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? JÁ RIU DE ALGUÉM SÓ PRA NÃO FICAR DE FORA?', clamp(tl / 0.25) * 0.9 + 0.1)

def s_end(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'happy', 0.42, 430, 840, bg=bg_escola('dia', 3), push=0.04, D=D + 1, talk=True)
    mochila(img, ID, 860, 1500, 0.85, 5, ('HAHA',), tl, seed=3, sag=0.6)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
SB = [
 [(1.0, 'quente', s_open, True), (1.3, 'quente', s_rule, False), (0.9, 'quente', s_brick_insert, False)],                       # 0 regra
 [(1.0, 'quente', s_junto, False), (1.1, 'quente', s_de, False)],                                                                   # 1
 [(1.1, 'quente', s_kaue_trip, False), (1.0, 'quente', s_crowd_laugh, False), (0.9, 'quente', s_close(KAUE, 'vergonha', bg=lambda i, c, t: SETS['quadra'](i, c, t, 'dia', 6)), True), (0.9, 'quente', s_into_bag('KAUÊ', 1, who='KAUÊ'), False)],
 [(1.2, 'quente', s_lara_board, False), (0.8, 'quente', s_close(LARA, 'vergonha', bg=bg_sala()), True), (0.8, 'quente', s_into_bag('LARA', 2, ('#c96a8a', '#e398b0'), 'LARA'), False)],
 [(1.0, 'quente', s_rosa_tray, False), (1.0, 'quente', s_teachers_laugh, False), (0.9, 'frio', s_close(ROSA, 'sad', tears=0.6, bg=lambda i, c, t: SETS['lanchonete'](i, c, t, 'dia', 3)), True), (1.4, 'frio', s_rosa_drag, False)],
 [(1.3, 'frio', s_crowd_bent, False), (0.9, 'frio', s_normal, False), (0.9, 'quente', PIPOC('worried', bg=lambda i, c, t: SETS['rua'](i, c, t, 'tarde', 11)), True)],
 [(1.2, 'quente', s_door_teo, False), (0.9, 'quente', s_close(TEO, 'worried', bg=bg_sala()), True), (1.0, 'quente', s_teo_label, False)],
 [(1.0, 'quente', s_teo_talk, True)],
 [(1.1, 'quente', s_class_explodes, False), (0.8, 'quente', s_pipo_tiny_laugh, True), (1.0, 'quente', s_tiny_brick, False)],
 [(0.6, 'quente', s_dia(1, 'SACO DE CIMENTO', '#e3252d'), False), (1.2, 'quente', s_cement, False)],
 [(0.6, 'quente', s_dia(2, 'CARRINHO DE FEIRA', '#f7a541'), False), (1.2, 'quente', s_cart, False)],
 [(0.55, 'frio', s_dia(10, 'SILÊNCIO', '#2f3157'), False), (1.1, 'frio', s_alone, False), (0.8, 'frio', s_close(TEO, 'sad', bg=bg_sala('tarde')), True)],
 [(0.6, 'frio', s_quinta, False), (1.4, 'frio', s_stairs, False), (1.3, 'frio', s_sit_step, False), (1.0, 'frio', s_close(TEO, 'sad', tears=0.8, bg=lambda i, c, t: degraus(i, c, t), pose='hug'), True)],
 [(1.2, 'quente', s_pipo_pull, False), (0.8, 'drama', PIPOC('congelado', bg=lambda i, c, t: degraus(i, c, t)), True)],
 [(1.4, 'drama', s_inside, False), (1.0, 'drama', s_name_macro, False)],
 [(0.9, 'frio', s_small, False), (2.2, 'frio', PIPOC('sad', tears=0.7, bg=lambda i, c, t: degraus(i, c, t)), True)],
 [(1.0, 'quente', s_take, False), (1.0, 'quente', s_put_own, False)],
 [(1.0, 'quente', s_why, True)],
 [(1.0, 'quente', s_mine, True)],
 [(0.8, 'quente', s_close(KAUE, 'worried', bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3)), True), (0.8, 'quente', s_close(LARA, 'worried', bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3)), True), (1.6, 'quente', s_one_by_one, False), (1.1, 'quente', s_pile, False)],
 [(1.3, 'sonho', s_sunset, False), (0.9, 'sonho', PIPOC('deslumbrado', bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3)), True)],
 [(1.1, 'quente', s_joke, True), (0.9, 'quente', s_devagar, False), (1.2, 'quente', s_laugh_with, False), (0.9, 'quente', s_close(TEO, 'gargalhada', bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3)), True)],
 [(1.6, 'sonho', s_fly, False), (0.8, 'sonho', s_close(TEO, 'deslumbrado', bg=lambda i, c, t: SETS['escola'](i, c, t, 'tarde', 3)), True)],
 [(1.2, 'quente', s_camera, True), (1.0, 'drama', s_heart, False), (0.8, 'quente', s_lesson('RI JUNTO.', YEL, '#4f9b7a', '#7cc1a1', _two_laugh), False), (0.8, 'quente', s_lesson('NUNCA RI DE.', CREAM, '#c9302c', '#e3646a', _no_point), False)],
 [(1.0, 'sonho', s_final_q, False)],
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
