"""Piloto Nesta Cidade — 'As pedras do depois'. Storyboard + desenho de cada plano."""
import sys, math, json, random
sys.path.insert(0, '/home/claude/lib_nc')
import numpy as np
from biblioteca import *
import tito as T
import lib_sets3
from lib_sets3 import sparkle

# ---------------------------------------------------------------- personagens
BIRA = dict(skin='morena', hair='bald', mustache=True, hat='chef', shirt='#f4efe6', pants='#5a5f73', apron='#e9e2d2', age=0.5)
CIDA = dict(skin='clara', hair='bun', hair_col='grisalho', glasses=True, dress=True, shirt='#c96a8a', age=0.8)
PAI = dict(skin='media', hair='side', hair_col='preto', beard=True, shirt='#3f6fb0', pants='#3a3f52')
VO = dict(skin='parda', hair='bun', hair_col='branco', glasses=True, dress=True, shirt='#8a6fc0', age=1.0)
STONE = hexc('#9d978c'); STONE_D = hexc('#7b756b'); STONE_L = hexc('#c9c3b7')
GOLD = hexc('#ffd84a')

def C(): return Cam(1, 0, 0, 540, 900)

def stone(img, cam, x, y, r, label=None, glow=0.0, seed=0):
    rnd = random.Random(seed)
    if glow > 0:
        circle(img, cam, (x, y), r * 1.9, lerpc(GOLD, CREAM, 0.5))
    rot = rnd.uniform(-0.4, 0.4)
    ellipse(img, cam, x, y + r * 0.12, r * 1.05, r * 0.82, STONE_D, rot)
    ellipse(img, cam, x, y, r, r * 0.78, STONE, rot, INK, max(2, r * 0.09))
    ellipse(img, cam, x - r * 0.35, y - r * 0.3, r * 0.32, r * 0.16, STONE_L, rot - 0.3)
    if label:
        px, py = cam.p(x, y + r * 0.1)
        text(img, label, px, py, 'black', int(max(14, r * 0.55 * cam.z)), fill=STONE_D, stroke=0)

def pile(img, cam, x, y, n, r=22, label=None, seed=1, w=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        row = int((math.sqrt(8 * k + 1) - 1) / 2)
        stone(img, cam, x + (rnd.uniform(-1, 1) * (n ** 0.5) * r * 0.9 * w), y - row * r * 0.9 + rnd.uniform(-4, 4), r * rnd.uniform(0.75, 1.15), label if k % 3 == 0 else None, 0, seed * 50 + k)

def pocket(img, cam, a, s, n, label=None, seed=3):
    """bolso cheio: pedras saindo do lado do quadril"""
    cx, cy = a['chest']
    x, y = cx + 60 * s, cy + 120 * s
    if n <= 0: return
    pile(img, cam, x, y, min(n, 14), 20 * s * (1 + 0.04 * min(n, 30)), label, seed, 0.7)

def plim(img, cam, x, y, k, label=None):
    """pedra nascendo: pop + brilho + PLIM"""
    if k < 0: return
    sc = back_out(clamp(k / 0.22), 2.6)
    if k < 0.5: circle(img, cam, (x, y), 70 * (1 + k * 3), lerpc(GOLD, CREAM, 0.4 + k))
    stone(img, cam, x, y, 34 * sc + 0.01, label, glow=max(0, 0.6 - k), seed=7)
    if k < 0.9: sparkle(img, cam, x + 46, y - 40, 22 * (1 - k), GOLD)
    if 0.05 < k < 1.0: fx.ono(img, cam, x + 120, y - 120, 'PLIM!', clamp((k - 0.05) / 0.2), 0.8, col=GOLD)

def wheelbarrow(img, cam, x, y, s, t, n=30):
    poly(img, cam, [(x - 180 * s, y - 150 * s), (x + 120 * s, y - 150 * s), (x + 80 * s, y - 40 * s), (x - 150 * s, y - 40 * s)], hexc('#c9573a'), INK, 6 * s)
    pile(img, cam, x - 30 * s, y - 165 * s, n, 26 * s, None, 4, 1.4)
    line(img, cam, (x - 150 * s, y - 60 * s), (x - 300 * s, y - 120 * s), INK, 12 * s)
    line(img, cam, (x + 80 * s, y - 50 * s), (x + 150 * s, y + 10 * s), INK, 10 * s)
    circle(img, cam, (x + 150 * s, y + 20 * s), 46 * s, hexc('#3a3f52'), INK, 6 * s)
    circle(img, cam, (x + 150 * s, y + 20 * s), 14 * s, CREAM)

def ball(img, cam, x, y, r, t=0):
    circle(img, cam, (x, y), r, CREAM, INK, max(2, r * 0.1))
    for a in range(5):
        ang = a * 1.2566 + t * 3
        circle(img, cam, (x + math.cos(ang) * r * 0.55, y + math.sin(ang) * r * 0.55), r * 0.22, INK)
    circle(img, cam, (x, y), r * 0.24, INK)

def big_text(img, s, y=520, col=None, k=1.0, size=120):
    fx.label_pop if False else None
    text(img, s, 540, y, 'black', size, fill=col or CREAM, stroke=12, scale=back_out(clamp(k / 0.2)) + 0.001)

def pipo(img, cam, x, y, s, t, **kw):
    return T.tito(img, cam, x, y, s, t, **kw)

# ---------------------------------------------------------------- planos
# cada plano: (peso, estilo, função(img, tl, D, gt))
def sh_hook(img, tl, D, gt):
    def rule(im, t2):
        cam = push_in(t2, 3, 0.04)
        SETS['rua'](im, cam, t2, 'dia', 3)
        a = chibi(im, cam, 300, 1560, 1.25, t2, **BIRA, expr='worried', pose='walk')
        pocket(im, cam, a, 1.25, 9)
        b = chibi(im, cam, 760, 1600, 1.3, t2 + 1, **CIDA, expr='neutral', pose='phone')
        plim(im, cam, 860, 1180, t2 - 0.3)
    T.hook(img, tl, D, rule)

def close_stone(img, tl, D, gt):
    fx.sunburst(img, tl, '#9fc3d8', '#c8e0ea')
    cam = push_in(tl, D, 0.06)
    stone(img, cam, 540, 900, 120 + 6 * math.sin(tl * 3), None, 0.3, 2)
    fx3.label_pop(img, cam, 540, 1180, 'QUASE NÃO PESA', clamp((tl - 0.6) / 0.3))

def hand_stone(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    SETS['rua'](img, cam, tl, 'dia', 5)
    a = chibi(img, cam, 540, 2150, 2.4, tl, **random_cast(51), expr='neutral' if tl < 0.4 else 'shock', pose='idle')
    plim(img, cam, a['chest'][0] + 160, a['chest'][1] + 250, tl - 0.15)

def bira_says(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['padaria_dentro'](img, cam, tl, 'dia', 7)
    chibi(img, cam, 520, 1750, 1.7, tl, **BIRA, expr='smug', pose='shrug', talk=True)
    fx.ono(img, cam, 220, 760, 'DEPOIS...', clamp(tl / 0.25), 0.8, col=CREAM)

def bira_oven(img, tl, D, gt):
    cam = push_in(tl, D, 0.04)
    SETS['padaria_dentro'](img, cam, tl, 'dia', 7)
    rrect(img, cam, 260, 820, 820, 1280, 30, hexc('#4b4f5c'), INK, 8)
    rrect(img, cam, 330, 900, 750, 1130, 20, hexc('#22252d'), INK, 6)
    fx2.poof(img, cam, 540, 820, (tl * 0.8) % 1, 1.3, '#9a9aa0')
    fx.ono(img, cam, 760, 760, 'CLONC!', clamp(tl / 0.2), 0.7, col=hexc('#e3252d'))

def bira_plim(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['padaria_dentro'](img, cam, tl, 'dia', 7)
    a = chibi(img, cam, 540, 2150, 2.4, tl, **BIRA, expr='shock' if tl > 0.3 else 'neutral', pose='idle')
    plim(img, cam, a['chest'][0] + 150, a['chest'][1] + 260, tl - 0.05)
    fx3.flip_counter(img, cam, 540, 330, 1, tl, clamp(tl / 0.3), 3, 0.9, 'PEDRAS')

def cida_says(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    chibi(img, cam, 540, 1760, 1.7, tl, **CIDA, expr='worried', pose='phone', talk=True)
    fx3.label_pop(img, cam, 540, 420, 'IRMÃ: 0 LIGAÇÕES', clamp((tl - 0.4) / 0.3))

def cida_plim(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1250)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    a = chibi(img, cam, 540, 2150, 2.4, tl, **CIDA, expr='worried', pose='phone')
    plim(img, cam, a['chest'][0] + 150, a['chest'][1] + 260, tl - 0.05)
    fx3.flip_counter(img, cam, 540, 330, 2, tl, clamp(tl / 0.3), 3, 0.9, 'PEDRAS')

def month(img, tl, D, gt):
    SETS['rua'](img, C(), tl, 'tarde', 3)
    fx2.clock_ff(img, C(), tl, 540, 760, 1.2) if False else None
    fx3.seasons(img, C(), tl, clamp(tl / D), 540, 1500, 1.0)
    fx3.label_pop(img, C(), 540, 420, 'UM MÊS DEPOIS', clamp(tl / 0.25))

def bira_torto(img, tl, D, gt):
    cam = drift(tl, D, 60)
    SETS['rua'](img, cam, tl, 'tarde', 3)
    a = chibi(img, cam, 300 + tl * 90, 1620, 1.5, tl, **BIRA, expr='worried', pose='walk', sweat=0.6)
    pocket(img, cam, a, 1.5, 22, None, 5)
    fx.arrow(img, cam, a['chest'][0] + 200, a['chest'][1] + 60, tl, 0.8, hexc('#e3252d'), True)

def year(img, tl, D, gt):
    SETS['rua'](img, C(), tl, 'dia', 9)
    fx3.flip_counter(img, C(), 540, 900, int(1 + 364 * clamp(tl / (D * 0.8))), tl, 1, 3, 1.6, 'DIAS')

def bira_cart(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1300)
    SETS['rua'](img, cam, tl, 'dia', 9)
    chibi(img, cam, 260, 1640, 1.3, tl, **BIRA, expr='cringe', pose='walk', sweat=1.0)
    wheelbarrow(img, cam, 620 + tl * 30, 1640, 1.3, tl, 30)
    fx.ono(img, cam, 820, 1060, 'NHÉC', clamp((tl % 0.8) / 0.2), 0.6, col=CREAM)

def crowd_bent(img, tl, D, gt):
    cam = drift(tl, D, -70)
    SETS['rua'](img, cam, tl, 'dia', 11)
    for k in range(6):
        cast = random_cast(30 + k)
        x = 120 + k * 170
        a = chibi(img, cam, x, 1560 + (k % 2) * 90, 0.95, tl + k, **cast, expr='worried', pose='walk')
        pocket(img, cam, a, 0.95, 6 + k * 2, None, k)

def adult_close(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1100)
    SETS['ponto_onibus'](img, cam, tl, 'dia', 2)
    a = chibi(img, cam, 540, 2000, 2.1, tl, **random_cast(44), expr='neutral', pose='idle', sweat=0.5)
    pocket(img, cam, a, 2.1, 12, None, 9)

def pai_strong(img, tl, D, gt):
    fx.sunburst(img, tl, '#f7a541', '#ffcf7a')
    cam = push_in(tl, D, 0.05)
    chibi(img, cam, 400, 1640, 1.6, tl, **PAI, expr='happy', pose='cheer')
    pipo(img, cam, 760, 1640, 1.05, tl, expr='starstruck', pose='jump')
    fx3.label_pop(img, cam, 540, 380, 'O MAIS FORTE DA RUA', clamp(tl / 0.3))

def ask_ball(img, tl, D, gt, bg='#4a5a8c', n=1):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['sala'](img, cam, tl, 'noite', 4)
    a = pipo(img, cam, 540, 1900, 1.9, tl, expr='happy', pose='hold', talk=True)
    hx, hy = a['hands'][1]
    ball(img, cam, 540, a['chest'][1] + 150, 70, tl)
    fx3.label_pop(img, cam, 540, 380, ['SEGUNDA', 'TERÇA', 'QUARTA'][n % 3], 1)

def pai_tired(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1150)
    SETS['sala'](img, cam, tl, 'noite', 4)
    a = chibi(img, cam, 540, 1900, 2.0, tl, **PAI, expr='sleep' if tl < D * 0.3 else 'worried', pose='sit', talk=True)
    fx.ono(img, cam, 780, 720, 'AFF...', clamp((tl - 0.2) / 0.2), 0.6, col=CREAM)

def pai_plim(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1300)
    SETS['sala'](img, cam, tl, 'noite', 4)
    a = chibi(img, cam, 540, 2150, 2.4, tl, **PAI, expr='neutral', pose='sit')
    plim(img, cam, a['chest'][0] + 170, a['chest'][1] + 230, tl - 0.05, 'PIPO')

def weekday(img, tl, D, gt, n=0):
    cols = [('#4a78c9', '#6f9ae0'), ('#c96a8a', '#e398b0'), ('#4f9b7a', '#7cc1a1')][n % 3]
    fx.sunburst(img, tl, cols[0], cols[1])
    cam = C()
    stone(img, cam, 540, 1000, 110, 'PIPO', 0.2, 10 + n)
    big_text(img, ['SEGUNDA', 'TERÇA', 'QUARTA'][n % 3], 520, None, tl)
    fx.ono(img, cam, 760, 1250, 'PLIM!', clamp(tl / 0.15), 0.9, col=GOLD)

def sofa_stuck(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1150)
    SETS['sala'](img, cam, tl, 'noite', 4)
    pile(img, cam, 540, 1880, 28, 34, 'PIPO', 12, 2.2)
    chibi(img, cam, 540, 1800, 1.8, tl, **PAI, expr='sad', pose='sit')
    fx.ono(img, cam, 820, 820, 'NHHH!', clamp((tl - 0.6) / 0.2), 0.6, col=CREAM)

def count312(img, tl, D, gt):
    SETS['sala'](img, C(), tl, 'noite', 4)
    fx.blur(img, 13)
    fx3.flip_counter(img, C(), 540, 860, int(312 * clamp(tl / (D * 0.6))), tl, 1, 3, 1.7, 'PEDRAS')

def name_macro(img, tl, D, gt, label='PIPO'):
    fx.sunburst(img, tl, '#3a3f52', '#565c74', 14)
    cam = push_in(tl, D, 0.08)
    stone(img, cam, 540, 920, 230, label, 0, 21)
    fx2.heartbeat_vignette(img, tl, 70, '#c9302c', 0.35)

def angry(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.04, 540, 1150), tl, clamp(1 - tl / 0.6), 14)
    SETS['quarto_infantil'](img, cam, tl, 'noite', 20)
    pipo(img, cam, 540, 1880, 1.9, tl, expr='angry', pose='cross')
    fx.ono(img, cam, 800, 700, 'BAM!', clamp(tl / 0.15), 1.0, col=hexc('#e3252d'))

def phone_ring(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1150)
    SETS['quarto_infantil'](img, cam, tl, 'noite', 20)
    pipo(img, cam, 540, 1880, 1.9, tl, expr='neutral' if tl < 0.6 else 'happy', pose='phone')
    fx.ono(img, cam, 820, 720, 'TRIM!', clamp((tl % 0.7) / 0.15), 0.8, col=GOLD)
    fx2.notification(img, cam, clamp(tl / 0.3), 'Telefone', 'Vó chamando...', 'heart', 240)

def vo_call(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1150)
    SETS['jardim_florido'](img, cam, tl, 'tarde', 3)
    chibi(img, cam, 540, 1900, 2.0, tl, **VO, expr='love', pose='phone', talk=True)

def pipo_depois(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1050)
    SETS['quarto_infantil'](img, cam, tl, 'noite', 20)
    pipo(img, cam, 540, 2100, 2.6, tl, expr='neutral', pose='phone', talk=True)

def pipo_plim(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['quarto_infantil'](img, cam, tl, 'noite', 20)
    a = pipo(img, cam, 540, 2150, 2.4, tl, expr='shock' if tl > 0.2 else 'neutral', pose='phone')
    plim(img, cam, a['chest'][0] + 160, a['chest'][1] + 250, tl - 0.02, 'VÓ')
    fx3.color_flash(img, tl, '#c9302c', 0.35, 0.5)

def pov_pocket(img, tl, D, gt):
    cam = push_in(tl, D, 0.08, 540, 1000)
    img[:] = hexc('#3b2a22')
    ellipse(img, cam, 540, 980, 470, 640, hexc('#24170f'))
    pile(img, cam, 540, 1350, 41 if tl > D * 0.4 else 1, 52, 'VÓ', 31, 3.0)
    fx3.flip_counter(img, cam, 540, 300, 1 if tl < D * 0.4 else int(1 + 40 * clamp((tl - D * 0.4) / 0.8)), tl, 1, 3, 0.9, 'PEDRAS')

def split_same(img, tl, D, gt):
    def a(im, _t):
        SETS['sala'](im, C(), tl, 'noite', 4)
        b = chibi(im, C(), 540, 1750, 1.5, tl, **PAI, expr='sad', pose='sit'); pocket(im, C(), b, 1.5, 14, 'PIPO', 2)
    def b(im, _t):
        SETS['quarto_infantil'](im, C(), tl, 'noite', 20)
        c = pipo(im, C(), 540, 1750, 1.5, tl, expr='sad', pose='idle'); pocket(im, C(), c, 1.5, 14, 'VÓ', 4)
    fx2.split_screen(img, a, b, tl, True, 'PAI', 'EU')

def pipo_sad_long(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1000)
    SETS['janela_chuva'](img, cam, tl, 'noite', 15)
    pipo(img, cam, 540, 2150, 2.6, tl, expr='sad', pose='idle', tears=clamp(tl / D))
    fx.rain(img, cam, tl, 60, 0, 0.6)

def carry_stone(img, tl, D, gt):
    cam = drift(tl, D, 50)
    SETS['sala'](img, cam, tl, 'noite', 4)
    a = pipo(img, cam, 300 + tl * 70, 1700, 1.4, tl, expr='determined', pose='hold', sweat=0.8)
    stone(img, cam, a['chest'][0], a['chest'][1] + 120, 110, 'PIPO', 0, 40)
    chibi(img, cam, 860, 1700, 1.3, tl, **PAI, expr='worried', pose='sit')

def thud(img, tl, D, gt):
    cam = fx2.shake_cam(C(), tl, clamp(1 - tl / 0.5), 22)
    SETS['sala'](img, cam, tl, 'noite', 4)
    stone(img, cam, 540, 1500, 150, 'PIPO', 0, 40)
    fx.ono(img, cam, 540, 1150, 'TUM!', clamp(tl / 0.12), 1.1, col=CREAM)
    fx2.poof(img, cam, 540, 1620, clamp(tl / 0.6), 1.2)

def pipo_now(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    SETS['sala'](img, cam, tl, 'noite', 4)
    pipo(img, cam, 540, 2150, 2.6, tl, expr='determined', pose='point', talk=True)

def pai_surprised(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    SETS['sala'](img, cam, tl, 'noite', 4)
    chibi(img, cam, 540, 2150, 2.6, tl, **PAI, expr='shock', pose='sit')

def pai_laugh(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['sala'](img, cam, tl, 'noite', 4)
    chibi(img, cam, 540, 2000, 2.1, tl, **PAI, expr='laugh', pose='sit')
    fx.ono(img, cam, 820, 700, 'HAHA!', clamp(tl / 0.2), 0.7, col=GOLD)

def sand(img, tl, D, gt):
    SETS['sala'](img, C(), tl, 'noite', 4)
    k = clamp((tl - 0.25) / 0.6)
    if k < 0.5: stone(img, C(), 540, 1450, 150 * (1 - k), 'PIPO', 0, 40)
    fx2.poof(img, C(), 540, 1450, k, 1.6, '#e8d9a8')
    fx2.magic_trail(img, C(), tl) if False else None
    for i in range(18):
        sparkle(img, C(), 540 + 260 * math.cos(i + tl * 2) * k, 1450 + 220 * math.sin(i * 1.7 + tl) * k, 18 * (1 - k * 0.5), GOLD)

def play_ball(img, tl, D, gt):
    cam = drift(tl, D, 40)
    SETS['quadra'](img, cam, tl, 'tarde', 6)
    chibi(img, cam, 300, 1640, 1.3, tl, **PAI, expr='laugh', pose='run')
    pipo(img, cam, 780, 1640, 1.0, tl, expr='laugh', pose='run')
    ball(img, cam, 540 + 200 * math.sin(tl * 2.4), 1400 - abs(math.sin(tl * 4.8)) * 260, 40, tl)
    fx.confetti(img, cam, tl, 0.3, 20) if False else None

def lighter(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1250)
    SETS['quadra'](img, cam, tl, 'tarde', 6)
    a = chibi(img, cam, 540, 2100, 2.3, tl, **PAI, expr='happy', pose='idle')
    n = int(14 * (1 - clamp(tl / D)))
    pocket(img, cam, a, 2.3, n, 'PIPO', 2)
    fx3.flip_counter(img, cam, 540, 330, int(312 * (1 - clamp(tl / D))), tl, 1, 3, 0.9, 'PEDRAS')
    if (tl * 3) % 1 < 0.5: fx2.poof(img, cam, a['chest'][0] + 140, a['chest'][1] + 230, (tl * 3) % 1, 0.6)

def praca_empty(img, tl, D, gt):
    cam = drift(tl, D, -50)
    SETS['praca'](img, cam, tl, 'dia', 8)
    pile(img, cam, 540, 1700, 40, 30, None, 77, 4.0)
    for k in range(7):
        c = random_cast(60 + k)
        chibi(img, cam, 80 + k * 155, 1560 + (k % 2) * 110, 0.9, tl + k, **c, expr='happy', pose='cheer' if k % 2 else 'arms_up')
    fx.confetti(img, cam, tl, clamp(tl / D), 50)

def bira_happy(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['padaria_dentro'](img, cam, tl, 'dia', 7)
    rrect(img, cam, 600, 1050, 1000, 1380, 24, hexc('#4b4f5c'), INK, 6)
    circle(img, cam, (800, 1215), 90, hexc('#ff8a3c'))
    chibi(img, cam, 360, 1800, 1.6, tl, **BIRA, expr='happy', pose='cheer')

def cida_happy(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    chibi(img, cam, 540, 1800, 1.7, tl, **CIDA, expr='cry_laugh', pose='phone', tears=0.5)
    fx.emoji(img, cam, 820, 760, 'coração', 1.0, tl)

def path_map(img, tl, D, gt):
    cam = push_in(tl, D, 0.05)
    k = clamp(tl / (D * 0.85))
    path = [(160, 1650), (300, 1400), (520, 1300), (600, 1050), (820, 900), (880, 600)]
    n = max(2, int(len(path) * k + 1))
    lib_sets3.cidade_vista_cima(img, cam, tl, 'dia', 7, path[:n])
    for i in range(int(30 * k)):
        u = i / 30
        j = min(int(u * (len(path) - 1)), len(path) - 2); f = u * (len(path) - 1) - j
        x = lerp(path[j][0], path[j + 1][0], f); y = lerp(path[j][1], path[j + 1][1], f)
        stone(img, cam, x, y, 16, None, 0, i)
    fx2.map_pin(img, cam, 880, 600, clamp((tl - D * 0.7) / 0.3), 'CASA DA VÓ')

def hug_vo(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 540, 1150)
    SETS['jardim_florido'](img, cam, tl, 'tarde', 3)
    for i in range(10): stone(img, cam, 120 + i * 90, 1880 - i * 18, 26, None, 0, i)
    chibi(img, cam, 640, 1800, 1.6, tl, **VO, expr='cry_laugh', pose='hug', tears=0.4)
    pipo(img, cam, 430, 1800, 1.15, tl, expr='love', pose='hug')
    fx2.god_rays(img, cam, tl, 880, -100, 7, '#fff3c9', 0.2)

def pipo_camera(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    SETS['rua'](img, cam, tl, 'tarde', 3)
    fx.blur(img, 7)
    pipo(img, cam, 540, 2150, 2.6, tl, expr='neutral', pose='idle', talk=True, look=(0, 0))

def today(img, tl, D, gt, n=0):
    fx.sunburst(img, tl, *[('#4a78c9', '#6f9ae0'), ('#f7a541', '#ffcf7a'), ('#4f9b7a', '#7cc1a1')][n])
    cam = C()
    if n == 0: fx.emoji(img, cam, 540, 950, 'coração', 3.0, tl); pipo(img, cam, 540, 1900, 1.4, tl, expr='happy', pose='phone')
    if n == 1: chibi(img, cam, 540, 1900, 1.4, tl, **VO, expr='love', pose='wave')
    if n == 2: pipo(img, cam, 540, 1900, 1.4, tl, expr='laugh', pose='jump'); ball(img, cam, 820, 1100 - abs(math.sin(tl * 5)) * 200, 60, tl)
    big_text(img, ['LIGA HOJE', 'VISITA HOJE', 'BRINCA HOJE'][n], 470, GOLD, tl, 130)

def final_q(img, tl, D, gt):
    hug_vo(img, tl + 3, D + 3, gt)
    fx.question_box(img, C(), 540, 600, 'E VOCÊ? QUANTAS PEDRAS TEM NO SEU BOLSO?', clamp(tl / 0.25) * 0.9 + 0.1)

def loop_end(img, tl, D, gt):
    # volta pro primeiro quadro do gancho (loop)
    T.hook(img, min(0.9, 0.12 + tl * 0.6), 30, lambda im, t: None)

# storyboard: uma lista de planos por fala (peso relativo, estilo)
SB = [
 [(1.35, 'quente', sh_hook), (1, 'quente', hand_stone)],
 [(1, 'quente', close_stone), (0.8, 'quente', hand_stone)],
 [(1.2, 'quente', bira_says), (1, 'quente', bira_oven)],
 [(1, 'quente', bira_plim)],
 [(1.2, 'quente', cida_says), (0.8, 'quente', lambda i, t, D, g: hand_stone(i, t, D, g))],
 [(1, 'quente', cida_plim)],
 [(0.6, 'sepia', month), (1, 'quente', bira_torto)],
 [(0.6, 'quente', year), (1.6, 'quente', bira_cart)],
 [(1.2, 'quente', crowd_bent), (1, 'quente', adult_close)],
 [(1, 'quente', pai_strong)],
 [(1, 'noite', lambda i, t, D, g: ask_ball(i, t, D, g, n=0)), (0.6, 'noite', lambda i, t, D, g: ask_ball(i, t, D, g, n=1))],
 [(1, 'noite', pai_tired)],
 [(1, 'drama', pai_plim)],
 [(1, 'quente', lambda i, t, D, g: weekday(i, t, D, g, 0)), (1, 'quente', lambda i, t, D, g: weekday(i, t, D, g, 1)), (1, 'quente', lambda i, t, D, g: weekday(i, t, D, g, 2)), (1.2, 'noite', pai_plim)],
 [(1.4, 'frio', sofa_stuck)],
 [(1, 'frio', count312), (1.1, 'drama', name_macro)],
 [(1.4, 'drama', angry)],
 [(1.2, 'noite', phone_ring)],
 [(1, 'quente', vo_call)],
 [(1, 'noite', pipo_depois)],
 [(1, 'drama', pipo_plim)],
 [(2.2, 'drama', pov_pocket)],
 [(1, 'drama', lambda i, t, D, g: name_macro(i, t, D, g, 'VÓ'))],
 [(1.1, 'frio', split_same), (1.3, 'frio', pipo_sad_long)],
 [(1.6, 'noite', carry_stone), (0.7, 'noite', thud)],
 [(1, 'noite', pipo_now), (0.8, 'noite', pai_surprised)],
 [(0.9, 'quente', pai_laugh), (1.1, 'sonho', sand)],
 [(1.4, 'quente', play_ball), (1.4, 'quente', lighter)],
 [(1, 'quente', praca_empty)],
 [(1, 'quente', bira_happy), (1, 'quente', cida_happy)],
 [(1.1, 'quente', path_map), (1.6, 'sonho', hug_vo)],
 [(1, 'frio', pipo_camera)],
 [(1, 'quente', lambda i, t, D, g: today(i, t, D, g, 0)), (1, 'quente', lambda i, t, D, g: today(i, t, D, g, 1)), (1, 'quente', lambda i, t, D, g: today(i, t, D, g, 2))],
 [(1, 'sonho', final_q)],
 [(1, 'quente', loop_end)],
]

# ---------------------------------------------------------------- timeline
def build(words_json='/home/claude/piloto/vo/words.json', lead=0.15):
    d = json.load(open(words_json))
    t = lead; lines = []
    for x in d:
        st = t; sp = x['speech_end']
        lines.append(dict(start=st, dur=x['dur'], speech_end=st + sp, words=[(w[0], st + w[1], st + w[2]) for w in x['words']], spk=x['spk'], text=x['text']))
        t = st + sp + 0.12 + x['gap']
    total = t + 0.25
    shots = []
    for i, ln in enumerate(lines):
        a = ln['start'] if i else 0.0
        b = lines[i + 1]['start'] if i + 1 < len(lines) else total
        plan = SB[i]; tw = sum(p[0] for p in plan); u = a
        for w, style, fn in plan:
            dd = (b - a) * w / tw
            shots.append(dict(a=u, b=u + dd, style=style, fn=fn, line=i)); u += dd
    return lines, shots, total
