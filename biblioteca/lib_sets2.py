"""SETS 2 – 24 more detailed, parametric backdrops. Same signature: f(img, cam, t, tod='dia', seed=int)."""
import math, random
import numpy as np, cv2
from gfx import *
from chars import cloud, sparkle, WOOD
from scenes8 import soft
from lib_sets import sky, ground, house, tree, bunting, lamp, HOUSE_COLS, ROOF_COLS

def _wall(img, cam, base, top, col, stripe=None, step=140):
    img[:] = hexc(col)
    if stripe:
        for x in range(-40, W + 40, step): rect(img, cam, x, top, x + step // 2, base, hexc(stripe))

def _floor(img, cam, y, col, plank=None, tiles=False):
    rect(img, cam, -60, y, W + 60, H + 60, hexc(col))
    if tiles:
        for r in range(9):
            for c in range(10):
                if (r + c) % 2: rect(img, cam, c * 120 - 30, y + r * 70, c * 120 + 90, y + r * 70 + 70, lerpc(hexc(col), INK, 0.08))
    elif plank:
        for k in range(10): line(img, cam, (k * 130 - 60, y), (k * 130 - 260, H), hexc(plank), 4)

def _window(img, cam, x0, y0, x1, y1, t, tod='dia', curtain='#e9785f', rain=False):
    rect(img, cam, x0 - 16, y0 - 16, x1 + 16, y1 + 16, hexc('#ffffff'), INK, 6)
    skyc = {'dia': '#9fd6ee', 'tarde': '#ffb98a', 'noite': '#1d2348', 'aurora': '#d3b8ef'}[tod]
    rect(img, cam, x0, y0, x1, y1, hexc(skyc), INK, 3)
    if tod == 'noite': circle(img, cam, (x1 - 60, y0 + 60), 30, hexc('#fff3c9'))
    else: cloud(img, cam, x0 + 80 + 20 * math.sin(t * 0.4), y0 + 80, 0.6, hexc('#ffffff'))
    if rain:
        r = random.Random(3)
        for i in range(30):
            xx = x0 + r.random() * (x1 - x0); yy = y0 + ((r.random() * (y1 - y0) + t * 600) % (y1 - y0))
            line(img, cam, (xx, yy), (xx - 4, yy + 24), hexc('#cfe4f5'), 3)
        for i in range(8):
            xx = x0 + 30 + r.random() * (x1 - x0 - 60); yy = y0 + ((r.random() * (y1 - y0) + t * 60) % (y1 - y0))
            poly(img, cam, ellipse_pts(xx, yy, 7, 10), hexc('#e6f2fb'), INK, 2)
    line(img, cam, ((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), hexc('#ffffff'), 10)
    line(img, cam, (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2), hexc('#ffffff'), 10)
    if curtain:
        for sx, xe in ((-1, x0), (1, x1)):
            sw = 6 * math.sin(t * 1.2 + sx)
            poly(img, cam, [(xe - sx * 10, y0 - 30), (xe + sx * 90, y0 - 30), (xe + sx * 50 + sw, y1 + 40), (xe - sx * 20 + sw, y1 + 60)], hexc(curtain), INK, 5)

def feira(img, cam, t, tod='dia', seed=0):
    sky(img, cam, t, tod, seed=seed)
    house(img, cam, -40, 320, 420, 1150, '#86c7a8', '#8a5e3c', t, tod)
    house(img, cam, 760, 340, 460, 1150, '#f2c65a', '#c9563f', t, tod)
    rect(img, cam, -60, 1150, W + 60, H + 60, hexc('#b9b2a6'))
    fruits = [('#e9442e', 26), ('#f3a33b', 28), ('#f3d36b', 24), ('#6fbf4a', 30), ('#8a3f8f', 18)]
    for k, x in enumerate((60, 560)):
        cols = ['#e9785f', '#5fb3a4'][k]
        for i in range(8):
            poly(img, cam, [(x + i * 55, 760), (x + i * 55 + 55, 760), (x + i * 55 + 55, 830), (x + i * 55, 830)], hexc(cols) if i % 2 else CREAM, INK, 4)
        line(img, cam, (x + 10, 830), (x + 10, 1300), INK, 10); line(img, cam, (x + 430, 830), (x + 430, 1300), INK, 10)
        rect(img, cam, x - 10, 1120, x + 450, 1300, hexc('#a3754c'), INK, 6)
        for j in range(16):
            col, r = fruits[(j + k * 2) % 5]
            circle(img, cam, (x + 30 + (j % 8) * 52, 1100 - (j // 8) * 36), r, hexc(col), INK, 3)
        rrect(img, cam, x + 140, 1160, x + 300, 1230, 10, CREAM, INK, 4)
        text(img, ['R$ 5', 'R$ 3'][k], *cam.p(x + 220, 1195), 'black', 40, hexc('#c9302c'), 0)
    for i in range(4):
        x = (i * 300 + t * 40) % 1300 - 100
        poly(img, cam, ellipse_pts(x, 1420, 70, 18), lerpc(hexc('#b9b2a6'), INK, 0.2))

def festa_junina(img, cam, t, tod='noite', seed=1):
    sky(img, cam, t, 'noite', seed=seed)
    for k in range(3): bunting(img, cam, 300 + k * 160, t + k, sag=80, n=18)
    for k, x in enumerate((40, 760)):
        rect(img, cam, x, 900, x + 280, 1250, hexc(['#e9a3c0', '#86c7a8'][k]), INK, 6)
        poly(img, cam, [(x - 30, 900), (x + 310, 900), (x + 140, 780)], hexc('#c9563f'), INK, 6)
        rrect(img, cam, x + 30, 940, x + 250, 1010, 12, CREAM, INK, 4)
        text(img, ['PAMONHA', 'QUENTÃO'][k], *cam.p(x + 140, 975), 'black', 38, INK, 0)
        soft(img, cam, (x + 140, 1100), 200, hexc('#ffd27a'), 0.4)
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#8a6a4f'))
    fx_, fy = 540, 1420
    for k in range(6):
        a = k * math.pi / 3
        limb(img, cam, (fx_ + math.cos(a) * 110, fy + 30), (fx_ - math.cos(a) * 30, fy - 60), WOOD, 26, 4)
    for k in range(5):
        h = 160 + 60 * math.sin(t * 9 + k * 1.7)
        poly(img, cam, [(fx_ - 70 + k * 35, fy), (fx_ - 50 + k * 35 + 10 * math.sin(t * 7 + k), fy - h), (fx_ - 30 + k * 35, fy)], hexc(['#f7a541', '#f3d36b', '#e9442e'][k % 3]))
    soft(img, cam, (fx_, fy - 80), 420, hexc('#ffb34a'), 0.5)
    for k in range(10):
        ph = (t * 0.7 + k / 10) % 1
        circle(img, cam, (fx_ - 60 + rnd_(k) * 120 + 30 * math.sin(ph * 6), fy - 160 - ph * 600), 5 * (1 - ph), hexc('#ffd27a'))

def rnd_(k): return (math.sin(k * 12.9898) * 43758.5453) % 1

def morro(img, cam, t, tod='dia', seed=2):
    sky(img, cam, t, tod, seed=seed)
    poly(img, cam, [(-100, 1500), (300, 520), (800, 600), (1200, 1500)], hexc('#8fbf6a'), INK, 6)
    r = random.Random(seed)
    for row in range(7):
        y = 640 + row * 130
        x0 = 260 - row * 70; x1 = 840 + row * 50
        x = x0
        while x < x1:
            w = r.randint(90, 140); h = r.randint(90, 130)
            rect(img, cam, x, y - h, x + w, y, hexc(r.choice(HOUSE_COLS + ['#e9785f', '#5f9fe0'])), INK, 4)
            rect(img, cam, x + w * 0.2, y - h * 0.7, x + w * 0.45, y - h * 0.4, hexc('#ffe39a') if tod == 'noite' else hexc('#a9dcf2'), INK, 3)
            if r.random() < 0.4: rect(img, cam, x + w * 0.6, y - h - 30, x + w * 0.85, y - h, hexc('#3f63b8'), INK, 3)
            x += w + 6
    for k in range(4):
        pts = [(-40 + k * 30, 700 + k * 200), (1120, 640 + k * 210 + 30 * math.sin(t + k))]
        line(img, cam, pts[0], pts[1], INK, 3)
    px, py = 820 + 40 * math.sin(t * 0.8), 360 + 30 * math.cos(t * 1.1)
    poly(img, cam, [(px, py - 50), (px + 40, py), (px, py + 50), (px - 40, py)], hexc('#e9442e'), INK, 4)
    polyline(img, cam, [(px, py + 50)] + [(px - 10 * k + 12 * math.sin(t * 3 + k), py + 50 + k * 30) for k in range(1, 6)], INK, 3)
    line(img, cam, (px, py + 50), (540, 1100), INK, 2)

def parquinho(img, cam, t, tod='dia', seed=3):
    sky(img, cam, t, tod, seed=seed)
    for x in (-60, 900): tree(img, cam, x, 1200, 1.2, t)
    rect(img, cam, -60, 1200, W + 60, H + 60, hexc('#a9c97a'))
    poly(img, cam, ellipse_pts(540, 1500, 520, 170), hexc('#e9d2a6'), INK, 5)
    # swing
    line(img, cam, (100, 1350), (180, 760), INK, 12); line(img, cam, (480, 1350), (400, 760), INK, 12); line(img, cam, (160, 760), (420, 760), INK, 12)
    a = 0.35 * math.sin(t * 2.2)
    for sx in (230, 350):
        bx, by = sx + math.sin(a) * 380, 760 + math.cos(a) * 380
        line(img, cam, (sx, 760), (bx, by), INK, 4)
    rect(img, cam, 230 + math.sin(a) * 380 - 10, 760 + math.cos(a) * 380, 350 + math.sin(a) * 380 + 10, 760 + math.cos(a) * 380 + 20, hexc('#e9785f'), INK, 4)
    # slide
    rect(img, cam, 640, 900, 760, 1350, hexc('#5f9fe0'), INK, 6)
    for k in range(6): line(img, cam, (640, 950 + k * 70), (760, 950 + k * 70), INK, 5)
    poly(img, cam, [(760, 900), (800, 900), (1020, 1340), (980, 1350)], hexc('#f3c64b'), INK, 6)
    rect(img, cam, 620, 860, 780, 900, hexc('#e9442e'), INK, 5)
    poly(img, cam, ellipse_pts(260, 1520, 160, 50), hexc('#f3d9a6'), INK, 5)
    for k in range(3): rect(img, cam, 200 + k * 60, 1490 - k * 10, 240 + k * 60, 1520, hexc(['#e9785f', '#5fb3a4', '#f3d36b'][k]), INK, 3)

def biblioteca(img, cam, t, tod='dia', seed=4):
    _wall(img, cam, 1300, 0, '#e8d8bd')
    for c in range(3):
        x0 = 40 + c * 340
        rect(img, cam, x0, 160, x0 + 320, 1300, hexc('#8a5e3c'), INK, 7)
        for r_ in range(5):
            y = 220 + r_ * 210
            rect(img, cam, x0 + 16, y + 170, x0 + 304, y + 186, hexc('#6b4630'))
            x = x0 + 22; rr = random.Random(c * 10 + r_)
            while x < x0 + 290:
                w = rr.randint(18, 34); h = rr.randint(110, 165)
                col = hexc(rr.choice(['#c9563f', '#3f63b8', '#5fb36b', '#e9b949', '#8a6fd1', '#2f6f73', '#e78fa8']))
                if rr.random() < 0.15:
                    poly(img, cam, [(x, y + 170), (x + w, y + 170), (x + w + 30, y + 170 - h * 0.9), (x + 30, y + 170 - h * 0.9)], col, INK, 3)
                else:
                    rect(img, cam, x, y + 170 - h, x + w, y + 170, col, INK, 3)
                    line(img, cam, (x + 4, y + 170 - h * 0.7), (x + w - 4, y + 170 - h * 0.7), CREAM, 3)
                x += w + 2
    _floor(img, cam, 1300, '#a3754c', '#8a5e3c')
    rect(img, cam, 200, 1330, 880, 1380, hexc('#6b4630'), INK, 6)
    for k in range(3): circle(img, cam, (380 + k * 160, 200 - 10), 30, hexc('#fff3c9'), INK, 4)
    soft(img, cam, (540, 1300), 400, hexc('#ffe39a'), 0.3)
    for k in range(10):
        ph = (t * 0.2 + k / 10) % 1
        circle(img, cam, (100 + k * 95, 1200 - ph * 900), 3, hexc('#fff7d6'))

def supermercado(img, cam, t, tod='dia', seed=5):
    _wall(img, cam, 1250, 0, '#eef1f2')
    rect(img, cam, -60, 0, W + 60, 140, hexc('#e9442e'))
    text(img, 'SUPER', *cam.p(540, 70), 'black', 70, CREAM, 0)
    for k in range(5):
        x = k * 240 - 40
        soft(img, cam, (x + 100, 160), 120, hexc('#ffffff'), 0.6)
    for side, x0, x1 in ((-1, -60, 380), (1, 700, 1140)):
        for r_ in range(5):
            y = 300 + r_ * 190
            poly(img, cam, [(x0, y), (x1, y + 30 * side * 0), (x1, y + 20), (x0, y + 20)], hexc('#b9c2ca'), INK, 4)
            for c in range(7):
                col = hexc(['#e9b949', '#d96f5a', '#8fbf7a', '#9fd0e6', '#e78fa8', '#f3a33b', '#8a6fd1'][(c + r_) % 7])
                xx = x0 + 20 + c * 62
                rect(img, cam, xx, y - 90, xx + 50, y, col, INK, 3)
                rect(img, cam, xx + 8, y - 70, xx + 42, y - 50, CREAM)
    poly(img, cam, [(380, 1250), (700, 1250), (640, 300), (440, 300)], hexc('#dfe6ea'))
    _floor(img, cam, 1250, '#d9dfe2', tiles=True)
    cx = 540 + 30 * math.sin(t * 0.6)
    rect(img, cam, cx - 120, 1300, cx + 120, 1460, None or hexc('#c9d3da'), INK, 6)
    for k in range(5): line(img, cam, (cx - 120 + k * 60, 1300), (cx - 120 + k * 60, 1460), INK, 3)
    for wx in (cx - 90, cx + 90): circle(img, cam, (wx, 1500), 22, INK)
    line(img, cam, (cx + 120, 1300), (cx + 170, 1250), INK, 8)

def quadra(img, cam, t, tod='tarde', seed=6):
    sky(img, cam, t, tod, seed=seed)
    house(img, cam, -40, 300, 420, 1050, '#9fb7e8', '#6f7fa8', t, tod)
    house(img, cam, 760, 340, 380, 1050, '#e9a3c0', '#c9563f', t, tod)
    for x in range(-40, W + 40, 60):
        line(img, cam, (x, 700), (x, 1100), hexc('#7a7f88'), 3)
    for y in range(700, 1100, 60): line(img, cam, (-40, y), (W + 40, y), hexc('#7a7f88'), 3)
    rect(img, cam, -60, 1100, W + 60, H + 60, hexc('#d96f4a'))
    polyline(img, cam, [(60, 1150), (1020, 1150), (1060, 1880), (20, 1880)], CREAM, 8, True)
    polyline(img, cam, ellipse_pts(540, 1500, 150, 80), CREAM, 8, True)
    line(img, cam, (40, 1500), (1040, 1500), CREAM, 8)
    for gx in (540,):
        rect(img, cam, gx - 160, 1050, gx + 160, 1150, None, INK, 0)
        polyline(img, cam, [(gx - 160, 1150), (gx - 160, 1030), (gx + 160, 1030), (gx + 160, 1150)], CREAM, 12)
        for k in range(8): line(img, cam, (gx - 150 + k * 42, 1040), (gx - 150 + k * 42, 1150), hexc('#e8e2d0'), 2)
    bx = 540 + 300 * math.sin(t * 1.6); by = 1550 - abs(math.sin(t * 4)) * 200
    circle(img, cam, (bx, by), 40, CREAM, INK, 5)
    for k in range(5):
        a = k * 1.256
        circle(img, cam, (bx + math.cos(a + t * 6) * 22, by + math.sin(a + t * 6) * 22), 9, INK)

def banheiro(img, cam, t, tod='dia', seed=7):
    img[:] = hexc('#dff0f2')
    for r_ in range(0, 1300, 80):
        for c in range(0, W + 80, 80): rect(img, cam, c, r_, c + 76, r_ + 76, hexc('#cde6ea'))
    _floor(img, cam, 1300, '#9fbfc6', tiles=True)
    rrect(img, cam, 600, 280, 940, 700, 30, hexc('#bfe8f7'), INK, 8)
    line(img, cam, (640, 320), (700, 400), CREAM, 10)
    rect(img, cam, 580, 760, 960, 820, hexc('#ffffff'), INK, 6)
    rect(img, cam, 620, 820, 920, 1300, hexc('#e9f0f2'), INK, 6)
    poly(img, cam, ellipse_pts(770, 790, 120, 26), hexc('#bfe8f7'), INK, 4)
    line(img, cam, (770, 760), (770, 720), hexc('#9aa3ad'), 12)
    for k in range(4):
        ph = (t * 0.5 + k / 4) % 1
        soft(img, cam, (300 + 60 * math.sin(ph * 5 + k), 1100 - ph * 700), 80, hexc('#ffffff'), 0.5 * (1 - ph))
    rrect(img, cam, 60, 900, 420, 1300, 40, hexc('#ffffff'), INK, 6)
    line(img, cam, (100, 600), (100, 900), hexc('#9aa3ad'), 10)
    circle(img, cam, (100, 600), 30, hexc('#9aa3ad'), INK, 4)
    rect(img, cam, 160, 420, 260, 600, hexc('#e9785f'), INK, 4)

def lanchonete(img, cam, t, tod='dia', seed=8):
    _wall(img, cam, 1150, 0, '#f6e7c8', '#f1dcb2', 120)
    rect(img, cam, 80, 160, 1000, 560, hexc('#2b2f3a'), INK, 7)
    text(img, 'CARDÁPIO', *cam.p(540, 220), 'black', 52, hexc('#ffd84a'), 0)
    items = [('X-TUDO', '18'), ('PASTEL', '9'), ('COXINHA', '7'), ('SUCO', '6'), ('CAFÉ', '4')]
    for i, (a, b) in enumerate(items):
        text(img, a, *cam.p(320, 300 + i * 52), 'xbold', 40, CREAM, 0)
        text(img, 'R$ ' + b, *cam.p(780, 300 + i * 52), 'xbold', 40, hexc('#7ef07e'), 0)
    rect(img, cam, -60, 1150, W + 60, 1210, hexc('#e9442e'), INK, 6)
    rect(img, cam, -60, 1210, W + 60, 1500, hexc('#f3e3c6'), INK, 6)
    for k in range(4):
        x = 120 + k * 260
        line(img, cam, (x, 1500), (x, 1680), INK, 12)
        poly(img, cam, ellipse_pts(x, 1490, 70, 22), hexc('#e9442e'), INK, 5)
    _floor(img, cam, 1680, '#2b2f3a', tiles=True)
    rect(img, cam, 120, 1080, 300, 1150, hexc('#d99b52'), INK, 5)
    for k in range(3):
        poly(img, cam, ellipse_pts(200 + k * 30, 1070, 40, 18), hexc('#e9b949'), INK, 3)
    rrect(img, cam, 700, 900, 960, 1150, 20, hexc('#c0c4cc'), INK, 6)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        soft(img, cam, (830 + 20 * math.sin(ph * 6), 880 - ph * 200), 50, hexc('#ffffff'), 0.6 * (1 - ph))

def cinema(img, cam, t, tod='noite', seed=9):
    img[:] = hexc('#1a1626')
    glow = 0.6 + 0.4 * math.sin(t * 3)
    rect(img, cam, 80, 160, 1000, 760, lerpc(hexc('#6a7bd1'), hexc('#cfe0ff'), glow), INK, 8)
    soft(img, cam, (540, 460), 700, hexc('#a9b8ff'), 0.3 * glow)
    for sx in (-1, 1):
        poly(img, cam, [(540 + sx * 640, 80), (540 + sx * 470, 80), (540 + sx * 470, 840), (540 + sx * 640, 900)], hexc('#9b2c3a'), INK, 6)
    for row in range(5):
        y = 1050 + row * 170
        for c in range(7):
            x = 40 + c * 150 + (row % 2) * 40
            rrect(img, cam, x, y, x + 130, y + 150, 30, hexc('#7a2430'), INK, 5)
            if (row * 7 + c) % 3 == 0:
                circle(img, cam, (x + 65, y - 20), 44, hexc('#2b2320'), INK, 4)
    def beam(L, s): poly(L, s(cam), [(540, 1900), (520, 1900), (100, 160), (980, 160)], hexc('#cfe0ff'))
    alpha_draw(img, beam, 0.08)
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        circle(img, cam, (540 + (k - 3) * 60 * ph, 1800 - ph * 1500), 3, hexc('#fff7d6'))

def rodoviaria(img, cam, t, tod='dia', seed=10):
    _wall(img, cam, 1250, 0, '#dfe6ea', '#d4dde2', 200)
    rect(img, cam, 120, 140, 960, 520, hexc('#1f2333'), INK, 7)
    text(img, 'PARTIDAS', *cam.p(540, 200), 'black', 52, hexc('#ffd84a'), 0)
    rows = [('SÃO PAULO', '08:30'), ('RIO', '09:15'), ('BH', '10:00'), ('CURITIBA', '11:45')]
    for i, (a, b) in enumerate(rows):
        fl = (int(t * 2) + i) % 7 == 0
        text(img, a, *cam.p(380, 290 + i * 60), 'xbold', 40, CREAM if not fl else hexc('#ffd84a'), 0)
        text(img, b, *cam.p(780, 290 + i * 60), 'xbold', 40, hexc('#7ef07e'), 0)
    circle(img, cam, (900, 680), 80, hexc('#ffffff'), INK, 6)
    line(img, cam, (900, 680), (900 + 55 * math.sin(t), 680 - 55 * math.cos(t)), INK, 5)
    _floor(img, cam, 1250, '#c9ced2', tiles=True)
    for k in range(4):
        x = 80 + k * 240
        rect(img, cam, x, 1150, x + 200, 1180, hexc('#3f63b8'), INK, 4); rect(img, cam, x, 1080, x + 200, 1150, hexc('#5f7fd1'), INK, 4)
        line(img, cam, (x + 20, 1180), (x + 20, 1250), INK, 8); line(img, cam, (x + 180, 1180), (x + 180, 1250), INK, 8)
    rrect(img, cam, 760, 1300, 900, 1440, 20, hexc('#e9785f'), INK, 5); line(img, cam, (830, 1300), (830, 1250), INK, 8)

def estacao_trem(img, cam, t, tod='tarde', seed=11):
    sky(img, cam, t, tod, seed=seed)
    rect(img, cam, -60, 300, W + 60, 340, hexc('#8a5e3c'), INK, 6)
    for x in range(0, W + 120, 240): line(img, cam, (x, 340), (x, 1150), hexc('#6b4630'), 16)
    rrect(img, cam, 360, 380, 720, 480, 14, hexc('#2f6f73'), INK, 5); text(img, 'PLATAFORMA 2', *cam.p(540, 430), 'black', 40, CREAM, 0)
    ox = (t * 400) % 1600 - 300
    for k in range(3):
        x = ox - k * 560
        rrect(img, cam, x, 700, x + 540, 1100, 30, hexc('#3f63b8'), INK, 7)
        for j in range(4): rect(img, cam, x + 30 + j * 125, 760, x + 130 + j * 125, 900, hexc('#cfe8f5'), INK, 4)
        rect(img, cam, x, 960, x + 540, 990, hexc('#f3c64b'))
    rect(img, cam, -60, 1100, W + 60, 1160, hexc('#5a5d66'))
    for k in range(14): rect(img, cam, k * 80 - 20, 1110, k * 80 + 30, 1150, hexc('#7a5234'))
    rect(img, cam, -60, 1160, W + 60, H + 60, hexc('#c9c2b6'), INK, 6)
    rect(img, cam, -60, 1160, W + 60, 1190, hexc('#f3d36b'))

def fazenda(img, cam, t, tod='dia', seed=12):
    sky(img, cam, t, tod, seed=seed)
    poly(img, cam, ellipse_pts(300, 1150, 800, 260), hexc('#9cc86a'), INK, 6)
    rect(img, cam, -60, 1150, W + 60, H + 60, hexc('#8fbf5a'))
    rect(img, cam, 520, 700, 960, 1150, hexc('#c9302c'), INK, 7)
    poly(img, cam, [(490, 700), (990, 700), (740, 470)], hexc('#8a2a22'), INK, 7)
    rect(img, cam, 640, 900, 840, 1150, hexc('#f4ecdc'), INK, 6)
    line(img, cam, (640, 900), (840, 1150), INK, 6); line(img, cam, (840, 900), (640, 1150), INK, 6)
    rect(img, cam, 690, 570, 790, 660, hexc('#f4ecdc'), INK, 5)
    for k in range(9):
        x = -20 + k * 70
        rect(img, cam, x, 1180, x + 18, 1320, hexc('#e8d6b0'), INK, 3)
    line(img, cam, (-30, 1220), (560, 1220), hexc('#e8d6b0'), 12); line(img, cam, (-30, 1280), (560, 1280), hexc('#e8d6b0'), 12)
    cx = 300 + 20 * math.sin(t * 0.5)
    poly(img, cam, ellipse_pts(cx, 1500, 150, 90), CREAM, INK, 6)
    for dx, dy, r in ((-60, -30, 36), (40, 20, 30), (90, -40, 26)): poly(img, cam, ellipse_pts(cx + dx, 1500 + dy, r, r * 0.8), INK)
    circle(img, cam, (cx + 160, 1440 + 6 * math.sin(t * 3)), 56, CREAM, INK, 6)
    poly(img, cam, ellipse_pts(cx + 185, 1465, 30, 20), hexc('#f4b6c8'), INK, 4)
    for k in range(4): line(img, cam, (cx - 100 + k * 60, 1570), (cx - 100 + k * 60, 1650), INK, 14)
    for k in range(5):
        circle(img, cam, (720 + k * 60 + 10 * math.sin(t * 2 + k), 1560 + (k % 2) * 30), 22, hexc('#f3d36b'), INK, 3)

def acampamento(img, cam, t, tod='noite', seed=13):
    sky(img, cam, t, 'noite', seed=seed)
    for k in range(6): tree(img, cam, -40 + k * 220, 1150 + (k % 2) * 40, 1.0 + 0.2 * (k % 2), t, 'pine')
    rect(img, cam, -60, 1200, W + 60, H + 60, hexc('#3f5a3a'))
    poly(img, cam, [(560, 1400), (1000, 1400), (780, 1000)], hexc('#e9a23b'), INK, 7)
    poly(img, cam, [(740, 1400), (820, 1400), (780, 1180)], hexc('#5c3d27'), INK, 5)
    fx_, fy = 300, 1480
    for k in range(3): limb(img, cam, (fx_ - 90 + k * 20, fy + 20), (fx_ + 90 - k * 20, fy - 10), WOOD, 24, 4)
    for k in range(5):
        h = 150 + 50 * math.sin(t * 9 + k * 1.7)
        poly(img, cam, [(fx_ - 60 + k * 30, fy), (fx_ - 45 + k * 30 + 10 * math.sin(t * 7 + k), fy - h), (fx_ - 30 + k * 30, fy)], hexc(['#f7a541', '#f3d36b', '#e9442e'][k % 3]))
    soft(img, cam, (fx_, fy - 60), 500, hexc('#ffb34a'), 0.45)
    r = random.Random(5)
    for k in range(20):
        x = r.random() * W + 30 * math.sin(t * 0.7 + k); y = 700 + r.random() * 600 + 20 * math.cos(t + k)
        soft(img, cam, (x, y), 30, hexc('#fff3a0'), 0.7 * (0.5 + 0.5 * math.sin(t * 3 + k)))

def rio_ponte(img, cam, t, tod='dia', seed=14):
    sky(img, cam, t, tod, seed=seed)
    poly(img, cam, ellipse_pts(540, 1100, 900, 260), hexc('#8fbf6a'), INK, 5)
    poly(img, cam, [(-60, 1150), (W + 60, 1150), (W + 60, 1650), (-60, 1650)], hexc('#5fb3d9'))
    for k in range(10):
        x = (k * 150 + t * 80) % 1300 - 100; y = 1200 + (k % 5) * 90
        polyline(img, cam, [(x, y), (x + 40, y - 8), (x + 80, y)], CREAM, 5)
    rect(img, cam, -60, 1650, W + 60, H + 60, hexc('#8fbf6a'))
    pts = [(x, 1000 - 120 * math.sin(math.pi * (x + 60) / 1200)) for x in range(-60, W + 80, 40)]
    polyline(img, cam, pts, INK, 40); polyline(img, cam, pts, hexc('#c9563f'), 30)
    for x, y in pts[::2]:
        line(img, cam, (x, y), (x, y + 140), INK, 8)
    polyline(img, cam, [(x, y - 70) for x, y in pts], INK, 8)
    for k in range(3):
        x = (t * 70 + k * 400) % 1400 - 200
        poly(img, cam, [(x, 1400), (x + 160, 1400), (x + 130, 1440), (x + 30, 1440)], hexc('#8a5e3c'), INK, 4)
        line(img, cam, (x + 80, 1400), (x + 80, 1300), INK, 5)
        poly(img, cam, [(x + 84, 1300), (x + 140, 1360), (x + 84, 1380)], CREAM, INK, 3)

def janela_chuva(img, cam, t, tod='noite', seed=15):
    img[:] = hexc('#3a3f5c')
    for x in range(-40, W + 40, 140): rect(img, cam, x, -20, x + 70, 1350, hexc('#363a56'))
    _window(img, cam, 200, 260, 880, 1000, t, 'noite' if tod == 'noite' else 'dia', curtain='#6b7fb0', rain=True)
    soft(img, cam, (540, 630), 600, hexc('#7f9cf5'), 0.15)
    _floor(img, cam, 1350, '#4a4560', '#3f3b55')
    rect(img, cam, 160, 1040, 920, 1100, hexc('#8a8fa8'), INK, 6)
    rect(img, cam, 700, 960, 800, 1040, hexc('#ffffff'), INK, 4)
    for k in range(2):
        ph = (t * 0.5 + k / 2) % 1
        soft(img, cam, (750 + 10 * math.sin(ph * 6), 940 - ph * 140), 30, hexc('#ffffff'), 0.5 * (1 - ph))
    rect(img, cam, 220, 990, 420, 1040, hexc('#e9785f'), INK, 4)

def consultorio(img, cam, t, tod='dia', seed=16):
    _wall(img, cam, 1300, 0, '#e6f0ee', '#dbe8e5', 160)
    rect(img, cam, 120, 200, 420, 520, hexc('#ffffff'), INK, 6)
    for k in range(5):
        text(img, 'EOFZD'[:5 - k], *cam.p(270, 250 + k * 55), 'black', 60 - k * 9, INK, 0)
    rect(img, cam, 600, 220, 960, 600, hexc('#ffffff'), INK, 6)
    circle(img, cam, (780, 410), 110, hexc('#e9442e'), INK, 5)
    rect(img, cam, 760, 340, 800, 480, CREAM); rect(img, cam, 710, 390, 850, 430, CREAM)
    _floor(img, cam, 1300, '#c8d3d6', tiles=True)
    rect(img, cam, 80, 1050, 640, 1130, hexc('#7a5234'), INK, 6)
    rect(img, cam, 120, 1130, 160, 1300, INK); rect(img, cam, 560, 1130, 600, 1300, INK)
    rrect(img, cam, 160, 990, 320, 1050, 10, hexc('#ffffff'), INK, 4)
    polyline(img, cam, [(400, 1040), (430, 980), (470, 1000), (500, 960)], INK, 5)
    circle(img, cam, (500, 960), 16, hexc('#9aa3ad'), INK, 3)
    rrect(img, cam, 740, 900, 1000, 1300, 30, hexc('#5fb3a4'), INK, 6)

def horta(img, cam, t, tod='dia', seed=17):
    sky(img, cam, t, tod, seed=seed)
    house(img, cam, 600, 420, 500, 1100, '#f1d9b5', '#c9563f', t, tod)
    for k in range(10): rect(img, cam, -40 + k * 66, 900, -10 + k * 66, 1120, hexc('#e8d6b0'), INK, 3)
    rect(img, cam, -60, 1100, W + 60, H + 60, hexc('#8fbf5a'))
    for r_ in range(3):
        y = 1260 + r_ * 200
        poly(img, cam, [(40, y), (1040, y), (1000, y + 110), (80, y + 110)], hexc('#7a5234'), INK, 5)
        for c in range(8):
            x = 110 + c * 120
            kind = (r_ + c) % 3
            sw = 4 * math.sin(t * 2 + c + r_)
            if kind == 0:
                for j in range(3): poly(img, cam, [(x, y + 10), (x - 30 + j * 30 + sw, y - 70), (x - 10 + j * 30 + sw, y - 70)], hexc('#5fa85a'), INK, 3)
                circle(img, cam, (x, y + 20), 16, hexc('#f3a33b'), INK, 3)
            elif kind == 1:
                circle(img, cam, (x + sw, y - 30), 38, hexc('#6fbf4a'), INK, 4)
            else:
                line(img, cam, (x, y + 10), (x, y - 100), hexc('#5fa85a'), 6)
                for j in range(3): circle(img, cam, (x + (j - 1) * 20 + sw, y - 40 - j * 20), 13, hexc('#e9442e'), INK, 3)
    rrect(img, cam, 840, 1180, 960, 1260, 14, hexc('#5f9fe0'), INK, 5)
    line(img, cam, (960, 1200), (1020, 1170), INK, 8)

def laje(img, cam, t, tod='tarde', seed=18):
    sky(img, cam, t, tod, seed=seed)
    r = random.Random(seed)
    for k in range(10):
        x = k * 120 - 40; h = r.randint(200, 460)
        rect(img, cam, x, 1100 - h, x + 116, 1100, hexc(r.choice(HOUSE_COLS)), INK, 3)
        rect(img, cam, x + 30, 1100 - h + 30, x + 60, 1100 - h + 70, hexc('#ffe39a') if tod == 'noite' else hexc('#a9dcf2'))
    rect(img, cam, -60, 1100, W + 60, 1160, hexc('#c9c2b6'), INK, 5)
    rect(img, cam, -60, 1160, W + 60, H + 60, hexc('#b3aa9c'))
    rrect(img, cam, 700, 820, 940, 1100, 20, hexc('#3f63b8'), INK, 7)
    poly(img, cam, ellipse_pts(820, 820, 120, 30), hexc('#5f7fd1'), INK, 5)
    for k in range(4):
        line(img, cam, (80, 900 + k * 4), (620, 880 + k * 4), INK, 3)
        for j in range(4):
            x = 120 + j * 130; y = 890 - j * 3
            sw = 6 * math.sin(t * 3 + j)
            poly(img, cam, [(x, y), (x + 80, y), (x + 80 + sw, y + 110), (x + sw, y + 110)], hexc(['#e9785f', '#f3d36b', '#5fb3a4', '#e78fa8'][j]), INK, 3)
        break
    px, py = 300 + 60 * math.sin(t * 0.7), 300 + 40 * math.cos(t)
    poly(img, cam, [(px, py - 60), (px + 50, py), (px, py + 60), (px - 50, py)], hexc('#8a6fd1'), INK, 4)
    line(img, cam, (px, py + 60), (420, 1250), INK, 2)

def sorveteria(img, cam, t, tod='dia', seed=19):
    _wall(img, cam, 1150, 0, '#fde3ec', '#fbd3e1', 120)
    rrect(img, cam, 260, 160, 820, 280, 24, hexc('#e78fa8'), INK, 6)
    text(img, 'SORVETES', *cam.p(540, 220), 'black', 64, CREAM, 0)
    rect(img, cam, 60, 760, 1020, 1150, hexc('#bfe8f7'), INK, 7)
    rect(img, cam, 60, 760, 1020, 800, hexc('#ffffff'), INK, 6)
    flavors = ['#fff3d6', '#7a4a2a', '#f4b6c8', '#9fe0c0', '#f3d36b', '#b48bd6']
    for k in range(6):
        x = 110 + k * 150
        rect(img, cam, x, 860, x + 120, 1000, hexc('#e9f0f2'), INK, 4)
        poly(img, cam, ellipse_pts(x + 60, 870, 56, 30), hexc(flavors[k]), INK, 4)
    for k in range(3):
        x = 240 + k * 300
        poly(img, cam, [(x - 40, 520), (x + 40, 520), (x, 680)], hexc('#d99b52'), INK, 5)
        for j in range(3): circle(img, cam, (x, 500 - j * 50), 46, hexc(flavors[(k + j) % 6]), INK, 5)
        circle(img, cam, (x + 10, 340), 12, hexc('#e9442e'), INK, 3)
    _floor(img, cam, 1150, '#f4ecdc', tiles=True)

def quarto_infantil(img, cam, t, tod='dia', seed=20):
    _wall(img, cam, 1300, 0, '#cfe8f5', '#c2e0f0', 120)
    for k in range(8):
        x = 80 + k * 125; y = 160 + 40 * math.sin(k)
        from chibi import emo_star
        emo_star(img, cam, x, y, 24)
    _window(img, cam, 620, 300, 940, 620, t, tod, curtain='#f3d36b')
    for k, (dx, c) in enumerate(((0, '#e9785f'), (1, '#5fb3a4'), (2, '#8a6fd1'))):
        rect(img, cam, 100 + dx * 120, 760, 200 + dx * 120, 860, hexc(c), INK, 5)
        text(img, 'ABC'[k], *cam.p(150 + dx * 120, 810), 'black', 60, CREAM, 0)
    _floor(img, cam, 1300, '#e9d2a6', '#d9bf8f')
    poly(img, cam, ellipse_pts(540, 1560, 420, 140), hexc('#f4b6c8'), INK, 5)
    rect(img, cam, 100, 1100, 520, 1300, hexc('#5f9fe0'), INK, 6)
    rrect(img, cam, 120, 1060, 260, 1120, 20, CREAM, INK, 4)
    # teddy
    tx_, ty_ = 760, 1420
    circle(img, cam, (tx_, ty_), 70, hexc('#c98a54'), INK, 5)
    circle(img, cam, (tx_, ty_ - 100), 55, hexc('#c98a54'), INK, 5)
    for sx in (-1, 1): circle(img, cam, (tx_ + sx * 45, ty_ - 145), 20, hexc('#c98a54'), INK, 4)
    for sx in (-1, 1): circle(img, cam, (tx_ + sx * 18, ty_ - 108), 6, INK)
    poly(img, cam, ellipse_pts(tx_, ty_ - 85, 16, 11), hexc('#e8c29a'), INK, 3)
    # blocks + ball
    circle(img, cam, (380 + 10 * math.sin(t), 1600), 50, hexc('#e9442e'), INK, 5)
    line(img, cam, (330, 1600), (430, 1600), CREAM, 8)

def open_space(img, cam, t, tod='dia', seed=21):
    _wall(img, cam, 1250, 0, '#eef1f4')
    for k in range(4):
        rect(img, cam, 40 + k * 260, 160, 260 + k * 260, 700, hexc('#cfe8f5') if tod != 'noite' else hexc('#2b3157'), INK, 5)
    for k in range(4): line(img, cam, (150 + k * 260, 160), (150 + k * 260, 700), INK, 3)
    rrect(img, cam, 760, 760, 1000, 960, 16, hexc('#2f6f73'), INK, 5)
    for k in range(5):
        h = 30 + 100 * abs(math.sin(k * 1.4 + t))
        rect(img, cam, 790 + k * 40, 930 - h, 815 + k * 40, 930, hexc('#9fe0c0'))
    _floor(img, cam, 1250, '#9aa3ad', tiles=False)
    for k in range(2):
        x = 60 + k * 520
        rect(img, cam, x, 1140, x + 440, 1180, hexc('#ffffff'), INK, 5)
        rrect(img, cam, x + 120, 980, x + 320, 1130, 10, INK, INK, 0)
        rect(img, cam, x + 135, 995, x + 305, 1115, hexc('#5f9fe0'))
        rect(img, cam, x + 200, 1130, x + 240, 1140, INK)
    poly(img, cam, [(900, 1250), (960, 1250), (980, 1120), (880, 1120)], hexc('#c97b63'), INK, 4)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.4 + 0.05 * math.sin(t * 2 + k)
        poly(img, cam, [(930, 1120), (930 + math.cos(a) * 150, 1120 + math.sin(a) * 150), (930 + math.cos(a + 0.18) * 120, 1120 + math.sin(a + 0.18) * 120)], hexc('#5f9f5a'), INK, 3)

def natal(img, cam, t, tod='noite', seed=22):
    sky(img, cam, t, 'noite', seed=seed)
    from lib_sets import town_street
    for i, x in enumerate((-60, 320, 700)):
        house(img, cam, x, 360, 420, 1250, HOUSE_COLS[i + 2], ROOF_COLS[i], t, 'noite')
        poly(img, cam, [(x - 24, 1250 - 420), (x + 384, 1250 - 420), (x + 180, 1250 - 420 - 151)], CREAM)
        for k in range(10):
            on = (int(t * 4) + k) % 3 == 0
            circle(img, cam, (x + k * 38, 1250 - 420 + 6), 8, hexc(['#e3252d', '#f3d36b', '#5fb36b'][k % 3]) if on else hexc('#555a63'), INK, 2)
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#eef4f8'))
    tx_, ty_ = 540, 1650
    for k in range(4):
        w = 300 - k * 60
        poly(img, cam, [(tx_ - w, ty_ - k * 150), (tx_ + w, ty_ - k * 150), (tx_, ty_ - k * 150 - 260)], hexc('#2f8f5a'), INK, 6)
    rect(img, cam, tx_ - 30, ty_, tx_ + 30, ty_ + 80, WOOD, INK, 5)
    from chibi import emo_star
    emo_star(img, cam, tx_, ty_ - 710, 50)
    for k in range(14):
        a = k * 2.4
        x = tx_ + math.cos(a) * (40 + k * 14) * 0.9; y = ty_ - 80 - k * 38
        on = (int(t * 3) + k) % 2 == 0
        circle(img, cam, (x, y), 12, hexc(['#e3252d', '#f3d36b', '#5f9fe0', '#e78fa8'][k % 4]), INK, 3)
        if on: soft(img, cam, (x, y), 40, hexc('#fff3a0'), 0.6)
    for k, (x, c) in enumerate(((330, '#e3252d'), (720, '#5f9fe0'), (420, '#f3d36b'))):
        rect(img, cam, x, 1660, x + 110, 1760, hexc(c), INK, 5)
        rect(img, cam, x + 45, 1660, x + 65, 1760, CREAM)
    r = random.Random(2)
    for i in range(70):
        x = r.random() * W + 20 * math.sin(t + i); y = (r.random() * H + t * (60 + r.random() * 80)) % H
        circle(img, cam, (x, y), 3 + 3 * r.random(), hexc('#ffffff'))

def teatro(img, cam, t, tod='noite', seed=23):
    img[:] = hexc('#2a1a24')
    rect(img, cam, -60, 1150, W + 60, 1250, hexc('#8a5e3c'), INK, 6)
    for k in range(12): line(img, cam, (k * 100, 1150), (k * 100 - 40, 1250), hexc('#6b4630'), 4)
    def spot(L, s): poly(L, s(cam), [(480, 0), (600, 0), (820, 1200), (260, 1200)], hexc('#fff3c9'))
    alpha_draw(img, spot, 0.25)
    poly(img, cam, ellipse_pts(540, 1180, 300, 50), hexc('#fff3c9'))
    op = 0.5 + 0.5 * math.sin(t * 0.8)
    for sx in (-1, 1):
        x_in = 540 + sx * (80 + 380 * op)
        pts = [(540 + sx * 700, -40), (x_in, -40)]
        for k in range(8):
            y = k * 160
            pts.append((x_in + sx * 30 * math.sin(k * 1.4) + sx * k * 8, y))
        pts.append((540 + sx * 700, 1250))
        poly(img, cam, pts, hexc('#b8283a'), INK, 6)
        for k in range(4): polyline(img, cam, [(x_in + sx * (60 + k * 80), 0), (x_in + sx * (60 + k * 80) + sx * 30, 1200)], hexc('#8e1d2c'), 6)
    rect(img, cam, -60, -40, W + 60, 120, hexc('#8e1d2c'), INK, 6)
    for k in range(12): poly(img, cam, ellipse_pts(45 + k * 90, 120, 45, 30, 0, 12, 0, math.pi), hexc('#8e1d2c'), INK, 4)
    for row in range(3):
        for c in range(8):
            circle(img, cam, (c * 140 + 60 + (row % 2) * 70, 1400 + row * 170), 60, hexc('#1a1016'), INK, 3)

def espaco(img, cam, t, tod='noite', seed=24):
    img[:] = vgrad(hexc('#0b0d24'), hexc('#2a1f4f'))
    r = random.Random(seed)
    for i in range(140):
        circle(img, cam, (r.random() * W, r.random() * H), 1 + 2.5 * r.random() * (0.5 + 0.5 * math.sin(t * 3 + i)), hexc('#ffffff'))
    soft(img, cam, (300, 600), 400, hexc('#8a6fd1'), 0.3)
    circle(img, cam, (800, 500), 160, hexc('#e9944a'), INK, 6)
    polyline(img, cam, ellipse_pts(800, 500, 260, 60, -0.3), hexc('#f3d36b'), 10, True)
    circle(img, cam, (220, 1400), 300, hexc('#5f9fe0'), INK, 7)
    for k in range(5): poly(img, cam, ellipse_pts(150 + k * 50, 1300 + (k % 2) * 120, 70, 40), hexc('#6fbf4a'))
    x = 700 + 60 * math.sin(t * 0.8); y = 1100 + 40 * math.cos(t)
    poly(img, cam, [(x, y - 120), (x + 50, y), (x + 50, y + 100), (x - 50, y + 100), (x - 50, y)], CREAM, INK, 6)
    circle(img, cam, (x, y), 24, hexc('#5f9fe0'), INK, 4)
    for k in range(3):
        h = 60 + 30 * math.sin(t * 20 + k)
        poly(img, cam, [(x - 30 + k * 30, y + 100), (x - 15 + k * 30, y + 100 + h), (x + k * 30, y + 100)], hexc(['#f7a541', '#f3d36b', '#e9442e'][k]))

SETS2 = {'feira': feira, 'festa_junina': festa_junina, 'morro': morro, 'parquinho': parquinho, 'biblioteca': biblioteca,
         'supermercado': supermercado, 'quadra': quadra, 'banheiro': banheiro, 'lanchonete': lanchonete, 'cinema': cinema,
         'rodoviaria': rodoviaria, 'estacao_trem': estacao_trem, 'fazenda': fazenda, 'acampamento': acampamento, 'rio_ponte': rio_ponte,
         'janela_chuva': janela_chuva, 'consultorio': consultorio, 'horta': horta, 'laje': laje, 'sorveteria': sorveteria,
         'quarto_infantil': quarto_infantil, 'escritorio_moderno': open_space, 'natal': natal, 'teatro': teatro, 'espaco': espaco}
