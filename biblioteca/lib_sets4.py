"""SETS 4 – cenários do dia a dia de família pro formato 'E se...?' (mesma assinatura: f(img, cam, t, tod='dia', seed=0, **kw)).
sala_tv, quarto_madrugada, sob_cobertor, porta_fresta, carro_dentro, mesa_jantar, festa_aniversario, salao_beleza,
academia, piscina, shopping, escola_portao, cozinha_geladeira, varanda_rede, lan_house, sofa_pov
"""
import math, random
import numpy as np, cv2
from gfx import *
from chars import cloud, sparkle
from scenes8 import soft
from lib_sets2 import _wall, _floor, _window
import lib_game as G

def _tvglow(img, cam, x, y, r, a=0.35, col='#6fa8ff'):
    soft(img, cam, (x, y), r, hexc(col), a)

def sala_tv(img, cam, t, tod='noite', seed=0, tela=None, sofa='#c9573a'):
    night = tod == 'noite'
    _wall(img, cam, 1300, 0, '#3d3f66' if night else '#efdcc2', '#393b60' if night else '#e6d0b2')
    _floor(img, cam, 1300, '#5a4a5a' if night else '#b98a5e', '#4a3a4a' if night else '#a37650')
    rect(img, cam, 120, 1060, 960, 1140, hexc('#6b4630'), INK, 6)
    tela = tela or (lambda s, tt: G.tela_jogo(s, tt, 'mundo_blocos', 'noob'))
    G.tv(img, cam, 540, 760, 0.85, t, tela)
    for k, c in enumerate(('#f3c64b', '#5fb3a4', '#e9a3c0')): rect(img, cam, 160 + k * 50, 980, 200 + k * 50, 1060, hexc(c), INK, 4)
    circle(img, cam, (900, 1000), 50, hexc('#6fb36a'), INK, 5); rect(img, cam, 880, 1000, 920, 1060, hexc('#c27d55'), INK, 4)
    rrect(img, cam, 60, 1560, 1020, 1800, 50, hexc(sofa), INK, 7)
    rrect(img, cam, 30, 1460, 1050, 1600, 50, lerpc(hexc(sofa), INK, 0.12), INK, 7)
    if night: _tvglow(img, cam, 540, 900, 900, 0.3)

def quarto_madrugada(img, cam, t, tod='noite', seed=1, relogio='03:00'):
    img[:] = hexc('#141833')
    for x in range(-40, W + 40, 120): rect(img, cam, x, -20, x + 60, 1300, hexc('#171c3a'))
    _window(img, cam, 600, 220, 960, 560, t, 'noite', '#3a3f7a')
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#22203a'))
    rect(img, cam, 60, 1000, 880, 1280, hexc('#3a2e48'), INK, 7)
    rrect(img, cam, 260, 1030, 880, 1270, 26, hexc('#2f4a8a'), INK, 6)
    rrect(img, cam, 80, 1030, 280, 1130, 30, hexc('#b9b2c9'), INK, 5)
    rrect(img, cam, 900, 1120, 1050, 1280, 10, hexc('#3a2e48'), INK, 5)
    rrect(img, cam, 910, 1050, 1040, 1120, 12, hexc('#0b0d16'), INK, 4)
    px, py = cam.p(975, 1085)
    text(img, relogio, px, py, 'black', int(44 * cam.z), hexc('#ff4a4a'), 0)
    soft(img, cam, (975, 1085), 120, hexc('#ff4a4a'), 0.25)

def sob_cobertor(img, cam, t, tod='noite', seed=2, tela=None):
    """POV dentro do cobertor: cabaninha escura iluminada só pela tela do celular."""
    img[:] = hexc('#0e1226')
    for k in range(7):
        pts = [(k * 180 - 100, -50), (k * 180 + 20 + 30 * math.sin(t + k), 900), (k * 180 - 60, H + 50)]
        polyline(img, cam, pts, hexc('#1c2550'), 70)
    soft(img, cam, (540, 1000), 900, hexc('#4f8cff'), 0.55)
    G.celular(img, cam, 540, 1050, 1.3, t, tela or (lambda s, tt: G.tela_jogo(s, tt)), glow=False)

def porta_fresta(img, cam, t, tod='noite', seed=3, open_=0.35, face=None):
    """a porta do quarto entreaberta, faixa de luz do corredor e (opcional) um rosto espiando: face(img, cam, x, y)."""
    img[:] = hexc('#121530')
    gap = 40 + 360 * open_
    x0 = 540 - gap / 2
    rect(img, cam, x0, 80, x0 + gap, 1650, hexc('#ffd98a'))
    soft(img, cam, (x0 + gap / 2, 900), 600, hexc('#ffd98a'), 0.3)
    poly(img, cam, [(x0 + gap / 2, 1650), (x0 + gap / 2 - 500, H + 40), (x0 + gap / 2 + 500, H + 40)], hexc('#5a4a3a'))
    if face: face(img, cam, x0 + gap * 0.5, 820)
    rect(img, cam, -40, 60, x0, 1660, hexc('#2a2440'), INK, 8)
    rect(img, cam, x0 + gap, 60, W + 40, 1660, hexc('#2a2440'), INK, 8)
    circle(img, cam, (x0 + gap + 60, 900), 22, hexc('#c9a24a'), INK, 5)

def carro_dentro(img, cam, t, tod='dia', seed=4):
    """visto do banco de trás: dois bancos, painel, estrada correndo no para-brisa."""
    sk = {'dia': ('#8fd0ee', '#e6f6fb'), 'tarde': ('#f19a6b', '#ffe1a8'), 'noite': ('#1d2348', '#4a4f8a'), 'aurora': ('#b48bd6', '#ffd3b0')}[tod]
    img[:] = vgrad(hexc(sk[0]), hexc(sk[1]))
    c2 = cam.layer(0.3)
    poly(img, c2, [(540, 520), (-200, 900), (W + 200, 900)], hexc('#5a5f73'))
    for k in range(6):
        q = (t * 1.6 + k / 6) % 1
        y = 520 + q * q * 380; w = 4 + q * 30
        rect(img, c2, 540 - w / 2, y, 540 + w / 2, y + 6 + q * 40, hexc('#f4f1ea'))
    for k in range(4):
        q = (t * 0.8 + k / 4) % 1
        x = 540 + (q ** 2) * 900 * (1 if k % 2 else -1)
        circle(img, c2, (x, 520 - 40 - q * 260), 30 + q * 160, hexc('#6fb36a'), INK, 4)
    rect(img, cam, -40, -40, W + 40, 320, hexc('#2b2f3a'))
    rect(img, cam, -40, 860, W + 40, H + 40, hexc('#3a3f52'))
    poly(img, cam, [(-40, 320), (120, 320), (-40, 900)], hexc('#2b2f3a')); poly(img, cam, [(W + 40, 320), (W - 120, 320), (W + 40, 900)], hexc('#2b2f3a'))
    rrect(img, cam, -40, 820, W + 40, 980, 30, hexc('#4a4f63'), INK, 6)
    rrect(img, cam, 420, 190, 660, 260, 14, hexc('#1f2333'), INK, 5)
    for sx in (-1, 1):
        cx = 540 + sx * 270
        rrect(img, cam, cx - 200, 900, cx + 200, 1700, 80, hexc('#6a5a4a'), INK, 8)
        rrect(img, cam, cx - 120, 760, cx + 120, 940, 50, hexc('#6a5a4a'), INK, 7)
    circle(img, cam, (270, 880), 140, hexc('#2b2f3a'), INK, 8) if False else None

def mesa_jantar(img, cam, t, tod='noite', seed=5):
    _wall(img, cam, 1100, 0, '#f1d9b8' if tod != 'noite' else '#4a3f5a', '#ead0aa' if tod != 'noite' else '#433855')
    _floor(img, cam, 1100, '#b98a5e', '#a37650')
    rect(img, cam, 440, 0, 640, 300, hexc('#3a3f52'))
    poly(img, cam, [(380, 300), (700, 300), (620, 400), (460, 400)], hexc('#f3c64b'), INK, 6)
    soft(img, cam, (540, 600), 600, hexc('#ffe39a'), 0.35)
    poly(img, cam, [(80, 1250), (1000, 1250), (1080, 1700), (0, 1700)], hexc('#c48a52'), INK, 8)
    rect(img, cam, 0, 1700, W, 1760, hexc('#9c6a3c'), INK, 6)
    for x, y in ((280, 1380), (540, 1340), (800, 1380), (400, 1560), (700, 1560)):
        poly(img, cam, ellipse_pts(x, y, 110, 46), CREAM, INK, 5)
    poly(img, cam, ellipse_pts(540, 1470, 140, 60), hexc('#e9944a'), INK, 6)
    for k in range(3): circle(img, cam, (500 + k * 40, 1450), 22, hexc('#5a3a26'))

def festa_aniversario(img, cam, t, tod='dia', seed=6, idade='8'):
    _wall(img, cam, 1250, 0, '#ffe1ec', '#ffd3e3')
    _floor(img, cam, 1250, '#c9a27a', '#b38f69')
    for k in range(9):
        x = 60 + k * 120; y = 200 + 40 * math.sin(k * 1.3) + 10 * math.sin(t * 2 + k)
        c = ['#e3252d', '#ffd84a', '#4f8cff', '#5fe08a', '#c96ad8'][k % 5]
        line(img, cam, (x, y + 70), (x + 10, y + 300), INK, 3)
        poly(img, cam, ellipse_pts(x, y, 50, 64), hexc(c), INK, 5)
        circle(img, cam, (x - 16, y - 22), 10, CREAM)
    rect(img, cam, 160, 1120, 920, 1260, hexc('#f4f1ea'), INK, 6)
    rect(img, cam, 380, 900, 700, 1120, hexc('#c96a8a'), INK, 7)
    rect(img, cam, 380, 900, 700, 960, CREAM, INK, 5)
    for k in range(3):
        x = 460 + k * 80
        rect(img, cam, x - 8, 820, x + 8, 900, hexc('#4f8cff'), INK, 3)
        f = 1 + 0.2 * math.sin(t * 15 + k)
        poly(img, cam, ellipse_pts(x, 800, 12 * f, 24 * f), hexc('#ffb02a'), INK, 3)
    px, py = cam.p(540, 1020)
    text(img, idade, px, py, 'black', int(110 * cam.z), CREAM, 9, INK)
    for k in range(20):
        r = random.Random(k); x = r.random() * W; y = (r.random() * 900 + t * 120) % 1250
        rect(img, cam, x, y, x + 14, y + 22, hexc(['#e3252d', '#ffd84a', '#4f8cff', '#5fe08a'][k % 4]))

def salao_beleza(img, cam, t, tod='dia', seed=7):
    _wall(img, cam, 1300, 0, '#f6e6f0', '#efd6e6')
    _floor(img, cam, 1300, '#e9e2ec', tiles=True)
    for k in range(2):
        x = 280 + k * 520
        rrect(img, cam, x - 190, 260, x + 190, 860, 30, hexc('#dfe9f2'), INK, 8)
        poly(img, cam, [(x - 120, 300), (x - 60, 300), (x - 160, 600)], hexc('#ffffff'))
        for j in range(8): circle(img, cam, (x - 170 + j * 48, 245), 12, hexc('#ffe39a'), INK, 3)
        rrect(img, cam, x - 150, 1000, x + 150, 1300, 40, hexc('#2b2f3a'), INK, 6)
        rect(img, cam, x - 40, 1300, x + 40, 1500, hexc('#9aa0a8'), INK, 5)
    rect(img, cam, 0, 900, W, 960, hexc('#ffffff'), INK, 5)

def academia(img, cam, t, tod='dia', seed=8):
    _wall(img, cam, 1300, 0, '#3a3f52', '#343848')
    _floor(img, cam, 1300, '#2b2f3a', tiles=True)
    rect(img, cam, 0, 300, W, 360, hexc('#e3252d'))
    for k in range(3):
        x = 200 + k * 340
        rect(img, cam, x - 120, 1150, x + 120, 1180, hexc('#9aa0a8'), INK, 5)
        for sx in (-1, 1):
            rrect(img, cam, x + sx * 130 - 20, 1080, x + sx * 130 + 20, 1250, 8, hexc('#1f2333'), INK, 5)
    rrect(img, cam, 120, 520, 960, 900, 20, hexc('#cfe0ee'), INK, 8)

def piscina(img, cam, t, tod='dia', seed=9):
    from lib_sets import sky
    sky(img, cam, t, tod)
    rect(img, cam, -40, 900, W + 40, H + 40, hexc('#e9dcc6'))
    rect(img, cam, 60, 1050, 1020, 1800, hexc('#4fb3e8'), INK, 8)
    for k in range(14):
        y = 1100 + k * 50
        pts = [(x, y + 8 * math.sin(x * 0.03 + t * 3 + k)) for x in range(80, 1010, 40)]
        polyline(img, cam, pts, hexc('#9fe0ff'), 5)
    for k in range(3):
        x = 300 + k * 240
        poly(img, cam, ellipse_pts(x, 1000, 100, 24), hexc(['#e3252d', '#ffd84a', '#5fe08a'][k]), INK, 5)
        line(img, cam, (x, 1000), (x, 700), INK, 8)
        poly(img, cam, [(x - 180, 720), (x + 180, 720), (x, 600)], hexc(['#e3252d', '#ffd84a', '#5fe08a'][k]), INK, 6)

def shopping(img, cam, t, tod='dia', seed=10):
    img[:] = vgrad(hexc('#f4efe6'), hexc('#e6dccb'))
    for k in range(4):
        x = k * 290 - 40
        rect(img, cam, x, 300, x + 260, 1200, hexc(['#ffd3e3', '#cfe7ff', '#d6f5d6', '#ffe9b0'][k]), INK, 7)
        rect(img, cam, x + 20, 400, x + 240, 1100, hexc('#ffffff'), INK, 4)
        rrect(img, cam, x + 30, 320, x + 230, 380, 10, hexc(['#c96a8a', '#4f8cff', '#5fa85a', '#e0a92a'][k]), INK, 4)
        px, py = cam.p(x + 130, 350)
        text(img, ['MODA', 'GAMES', 'SUCOS', 'SAPATOS'][k], px, py, 'black', int(34 * cam.z), CREAM, 0)
    _floor(img, cam, 1200, '#e9e2d8', tiles=True)
    rect(img, cam, -40, 0, W + 40, 200, hexc('#d6cbb8'))

def escola_portao(img, cam, t, tod='dia', seed=11):
    from lib_sets import sky
    sky(img, cam, t, tod)
    rect(img, cam, 60, 400, 1020, 1300, hexc('#f2c65a'), INK, 8)
    for r in range(3):
        for c in range(4): rect(img, cam, 120 + c * 230, 480 + r * 230, 270 + c * 230, 620 + r * 230, hexc('#9fd6ee'), INK, 5)
    rect(img, cam, 200, 330, 880, 430, hexc('#2f6f73'), INK, 6)
    px, py = cam.p(540, 380)
    text(img, 'ESCOLA MUNICIPAL', px, py, 'black', int(46 * cam.z), CREAM, 0)
    rect(img, cam, -40, 1300, W + 40, H + 40, hexc('#c9c2b6'))
    for k in range(14): rect(img, cam, k * 80, 1100, k * 80 + 14, 1400, hexc('#3a3f52'))
    rect(img, cam, 0, 1100, W, 1124, hexc('#3a3f52')); rect(img, cam, 0, 1380, W, 1400, hexc('#3a3f52'))

def cozinha_geladeira(img, cam, t, tod='noite', seed=12, open_=1.0):
    """geladeira aberta de madrugada: única luz da cozinha."""
    img[:] = hexc('#1a1d33')
    rect(img, cam, -40, 1400, W + 40, H + 40, hexc('#26243a'))
    rect(img, cam, 300, 300, 780, 1500, hexc('#e8eef5'), INK, 8)
    if open_ > 0:
        soft(img, cam, (540, 900), 700, hexc('#eaf6ff'), 0.45 * open_)
        rect(img, cam, 330, 330, 750, 1470, hexc('#f8fbff'), INK, 5)
        for k in range(4): rect(img, cam, 330, 560 + k * 230, 750, 575 + k * 230, hexc('#cfe0ee'), INK, 3)
        for x, y, c in ((400, 540, '#e3252d'), (520, 520, '#ffd84a'), (640, 540, '#5fe08a'), (420, 760, '#c48a52'), (600, 780, '#4f8cff'), (500, 1000, '#e9944a')):
            rrect(img, cam, x - 40, y - 70, x + 40, y, 10, hexc(c), INK, 4)
        poly(img, cam, [(780, 300), (980, 380), (980, 1440), (780, 1500)], hexc('#d6dde6'), INK, 8)

def varanda_rede(img, cam, t, tod='tarde', seed=13):
    from lib_sets import sky
    sky(img, cam, t, tod)
    rect(img, cam, -40, 1200, W + 40, H + 40, hexc('#c27d55'))
    for k in range(12): rect(img, cam, k * 95, 1050, k * 95 + 20, 1250, hexc('#f4efe6'), INK, 3)
    rect(img, cam, 0, 1040, W, 1070, hexc('#f4efe6'), INK, 4)
    rect(img, cam, 40, 200, 90, 1250, hexc('#8a5e3c'), INK, 5); rect(img, cam, 990, 200, 1040, 1250, hexc('#8a5e3c'), INK, 5)
    sw = 30 * math.sin(t * 1.4)
    pts = [(90, 500)] + [(90 + k * 90, 500 + 380 * math.sin(math.pi * k / 10) + sw * math.sin(math.pi * k / 10)) for k in range(1, 10)] + [(990, 500)]
    for j in range(5):
        polyline(img, cam, [(x, y + j * 14) for x, y in pts], hexc(['#e3252d', '#ffd84a', '#5fe08a', '#4f8cff', '#e9944a'][j]), 16)

def lan_house(img, cam, t, tod='noite', seed=14):
    img[:] = hexc('#1a1d33')
    for r in range(2):
        for c in range(3):
            x = 180 + c * 360; y = 600 + r * 560
            rrect(img, cam, x - 140, y - 110, x + 140, y + 90, 10, hexc('#0b0d16'), INK, 6)
            G._screen(img, cam, x - 126, y - 96, x + 126, y + 76, lambda s, tt, c=c: G.GSETS[list(G.GSETS)[c]](s, ID, tt), t + r)
            soft(img, cam, (x, y), 260, hexc('#4f8cff'), 0.2)
            rect(img, cam, x - 180, y + 120, x + 180, y + 150, hexc('#3a3f52'), INK, 4)

def sofa_pov(img, cam, t, tod='noite', seed=15, tela=None):
    """por cima do ombro: encosto do sofá em primeiro plano escuro, TV lá na frente."""
    sala_tv(img, cam.layer(0.6), t, tod, seed, tela)
    rrect(img, cam, -100, 1480, W + 100, H + 100, 120, hexc('#3a1f24'), INK, 8)

SETS4 = {'sala_tv': sala_tv, 'quarto_madrugada': quarto_madrugada, 'sob_cobertor': sob_cobertor, 'porta_fresta': porta_fresta,
         'carro_dentro': carro_dentro, 'mesa_jantar': mesa_jantar, 'festa_aniversario': festa_aniversario, 'salao_beleza': salao_beleza,
         'academia': academia, 'piscina': piscina, 'shopping': shopping, 'escola_portao': escola_portao,
         'cozinha_geladeira': cozinha_geladeira, 'varanda_rede': varanda_rede, 'lan_house': lan_house, 'sofa_pov': sofa_pov}
