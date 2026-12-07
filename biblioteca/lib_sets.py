"""SETS – parametric backgrounds. Every set takes (img, cam, t, tod='dia'|'tarde'|'noite', seed=int, **kw).
Combining 30 sets x 4 times of day x weather x seeds gives thousands of distinct backdrops.
"""
import math, random
import numpy as np, cv2
from gfx import *
from chars import cloud, sparkle, WOOD
from scenes3a import rnd
from scenes8 import soft
from scenes9 import building, skyline as _skyline, street as _street, kitchen as _kitchen, apartment as _apartment, subway as _subway, rotary, smartphone, calendar_page

TOD = {'dia': ('#8fd0ee', '#e6f6fb'), 'tarde': ('#f19a6b', '#ffe1a8'), 'noite': ('#1d2348', '#4a4f8a'), 'aurora': ('#b48bd6', '#ffd3b0')}
HOUSE_COLS = ['#f2c65a', '#ef8f6b', '#86c7a8', '#9fb7e8', '#e9a3c0', '#f4a259', '#b9d27a', '#e6d3b3']
ROOF_COLS = ['#c9563f', '#8a5e3c', '#6f7fa8', '#b84a62', '#7a9a5a']
P = lambda: None

def sky(img, cam, t, tod='dia', stars=True, sun=True, clouds=True, seed=0):
    a, b = TOD[tod]
    img[:] = vgrad(hexc(a), hexc(b))
    if tod == 'noite':
        if stars:
            rr = random.Random(seed + 99)
            for k in range(60):
                x = rr.random() * W; y = rr.random() * 900
                circle(img, cam, (x, y), 2 + 2 * rr.random() + abs(math.sin(t * 2 + k)) * 1.5, hexc('#fff7d6'))
        circle(img, cam, (830, 260), 70, hexc('#fff3c9'))
        circle(img, cam, (860, 240), 60, hexc(a))
    elif sun:
        soft(img, cam, (840, 260), 300, hexc('#fff3c9'), 0.8)
        circle(img, cam, (840, 260), 80, hexc('#fff0b3'))
    if clouds and tod != 'noite':
        for k in range(5):
            x = (k * 290 + t * 12 * (1 + k % 2) + seed * 50) % 1500 - 200
            cloud(img, cam, x, 180 + 110 * (k % 3), 0.9 + 0.3 * (k % 2), hexc('#ffffff'))

def ground(img, cam, y, col='#c9c2b6', road=True, tod='dia'):
    rect(img, cam, -60, y, W + 60, y + 60, hexc('#d9d2c4'), INK, 5)
    if road:
        rect(img, cam, -60, y + 60, W + 60, H + 60, hexc('#6f737a') if tod != 'noite' else hexc('#45495a'))
        for k in range(7): rect(img, cam, k * 170 + 10, y + 330, k * 170 + 110, y + 346, hexc('#f1e9cf'))
    else:
        rect(img, cam, -60, y + 60, W + 60, H + 60, hexc(col))

def house(img, cam, x, w, h, base, col, roof, t, tod='dia', door=True, seed=0, flowers=True):
    lit = tod == 'noite'
    rect(img, cam, x, base - h, x + w, base, hexc(col), INK, 6)
    poly(img, cam, [(x - 24, base - h), (x + w + 24, base - h), (x + w / 2, base - h - w * 0.42)], hexc(roof), INK, 6)
    for k in range(4):
        line(img, cam, (x - 10 + k * (w + 20) / 4, base - h - 4), (x + w / 2, base - h - w * 0.4), lerpc(hexc(roof), INK, 0.2), 3)
    wc = hexc('#ffe39a') if lit else hexc('#a9dcf2')
    for wx in (x + w * 0.14, x + w * 0.58):
        rect(img, cam, wx, base - h * 0.78, wx + w * 0.28, base - h * 0.5, wc, INK, 5)
        line(img, cam, (wx + w * 0.14, base - h * 0.78), (wx + w * 0.14, base - h * 0.5), INK, 4)
        if flowers:
            rect(img, cam, wx - 6, base - h * 0.5, wx + w * 0.28 + 6, base - h * 0.45, WOOD, INK, 3)
            for k in range(4): circle(img, cam, (wx + 8 + k * w * 0.07, base - h * 0.51), 9, hexc(['#e9785f', '#f3d36b', '#e78fa8'][k % 3]), INK, 2)
    if door:
        dx = x + w * 0.38
        rect(img, cam, dx, base - h * 0.38, dx + w * 0.24, base, hexc('#7a5234'), INK, 5)
        circle(img, cam, (dx + w * 0.2, base - h * 0.19), 6, hexc('#e2b54a'), INK, 2)
        if lit: soft(img, cam, (dx + w * 0.12, base - h * 0.4), 60, hexc('#ffe39a'), 0.6)

def bunting(img, cam, y, t, x0=-40, x1=W + 40, sag=60, n=16):
    pts = [(x0 + (x1 - x0) * k / 40, y + sag * math.sin(math.pi * k / 40)) for k in range(41)]
    polyline(img, cam, pts, INK, 3)
    cols = ['#e9785f', '#f3d36b', '#5fb3a4', '#8a6fd1', '#e78fa8', '#5f9fe0']
    for k in range(n):
        u = (k + 0.5) / n; i = int(u * 40)
        px, py = pts[i]
        sw = 4 * math.sin(t * 3 + k)
        poly(img, cam, [(px - 18, py), (px + 18, py), (px + sw, py + 40)], hexc(cols[k % 6]), INK, 3)

def tree(img, cam, x, base, s=1.0, t=0.0, kind='round', col='#5fa85a'):
    limb(img, cam, (x, base), (x, base - 180 * s), hexc('#8a5e3c'), 34 * s, 5)
    if kind == 'round':
        for k, (dx, dy, r) in enumerate(((0, -260, 110), (-80, -200, 80), (80, -200, 80), (0, -180, 90))):
            circle(img, cam, (x + dx * s + 3 * math.sin(t * 1.5 + k), base + dy * s), r * s, hexc(col), INK, 5)
    elif kind == 'pine':
        for k in range(3):
            poly(img, cam, [(x - (110 - k * 25) * s, base - (130 + k * 90) * s), (x + (110 - k * 25) * s, base - (130 + k * 90) * s), (x, base - (260 + k * 90) * s)], hexc('#3f8f5a'), INK, 5)
    elif kind == 'blossom':
        for k, (dx, dy, r) in enumerate(((0, -260, 110), (-80, -200, 80), (80, -200, 80))):
            circle(img, cam, (x + dx * s, base + dy * s), r * s, hexc('#f4b6c8'), INK, 5)

def lamp(img, cam, x, base, h=640, tod='dia'):
    line(img, cam, (x, base), (x, base - h), INK, 14); line(img, cam, (x, base), (x, base - h), hexc('#4a4f5a'), 8)
    line(img, cam, (x, base - h), (x + 60, base - h), INK, 10)
    poly(img, cam, [(x + 30, base - h), (x + 90, base - h), (x + 80, base - h + 30), (x + 40, base - h + 30)], hexc('#4a4f5a'), INK, 4)
    if tod == 'noite': soft(img, cam, (x + 60, base - h + 60), 200, hexc('#ffe39a'), 0.6)

# ---------------- sets ----------------
def town_street(img, cam, t, tod='dia', seed=0, bunt=False, base=1320):
    sky(img, cam, t, tod, seed=seed)
    r = random.Random(seed)
    xs = -60; i = 0
    while xs < W + 60:
        w = r.randint(260, 360); h = r.randint(320, 460)
        house(img, cam, xs, w, h, base, r.choice(HOUSE_COLS), r.choice(ROOF_COLS), t, tod, seed=seed + i)
        if r.random() < 0.4: tree(img, cam, xs + w + 6, base, 0.8, t, r.choice(['round', 'pine']))
        xs += w + r.randint(16, 60); i += 1
    if bunt: bunting(img, cam, 420, t)
    lamp(img, cam, 120, base + 30, 700, tod)
    ground(img, cam, base, tod=tod)

def school(img, cam, t, tod='dia', seed=1):
    sky(img, cam, t, tod, seed=seed)
    rect(img, cam, 60, 520, 1020, 1320, hexc('#e8907a'), INK, 7)
    rect(img, cam, 40, 500, 1040, 540, hexc('#b8574a'), INK, 6)
    rrect(img, cam, 360, 400, 720, 500, 16, hexc('#3f63b8'), INK, 6)
    text(img, 'ESCOLA', *cam.p(540, 450), 'black', 64, CREAM, 0)
    for r_ in range(2):
        for c in range(5):
            if r_ == 1 and c == 2: continue
            x = 110 + c * 185; y = 600 + r_ * 300
            rect(img, cam, x, y, x + 130, y + 170, hexc('#ffe39a') if tod == 'noite' else hexc('#a9dcf2'), INK, 5)
            line(img, cam, (x + 65, y), (x + 65, y + 170), INK, 4)
    rect(img, cam, 450, 1000, 630, 1320, hexc('#7a5234'), INK, 6)
    line(img, cam, (540, 1000), (540, 1320), INK, 4)
    line(img, cam, (980, 1320), (980, 280), INK, 8)
    sw = math.sin(t * 3) * 8
    poly(img, cam, [(980, 290), (1060, 300 + sw), (1060, 360 + sw), (980, 350)], hexc('#3fa76a'), INK, 4)
    ground(img, cam, 1320, tod=tod, road=False, col='#cdbf9e')

def classroom(img, cam, t, tod='dia', seed=2, eq='2 + 2 = ?'):
    img[:] = hexc('#f3e3c6')
    for x in range(-40, W + 40, 140): rect(img, cam, x, -20, x + 70, 1300, hexc('#ecd8b4'))
    rect(img, cam, 120, 230, 960, 720, hexc('#2f5d4a'), INK, 10)
    rect(img, cam, 100, 720, 980, 750, hexc('#8a5e3c'), INK, 6)
    text(img, eq, *cam.p(540, 470), 'xbold', 90, hexc('#f2f2ea'), 0)
    circle(img, cam, (900, 140), 70, hexc('#ffffff'), INK, 6)
    line(img, cam, (900, 140), (900 + 50 * math.sin(t * 0.5), 140 - 50 * math.cos(t * 0.5)), INK, 5)
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#c9a27a'))
    for k in range(3):
        x = 80 + k * 340
        rect(img, cam, x, 1260, x + 260, 1300, hexc('#c9a27a'), INK, 5)
        rect(img, cam, x + 20, 1300, x + 40, 1500, hexc('#8a5e3c'), INK, 4); rect(img, cam, x + 220, 1300, x + 240, 1500, hexc('#8a5e3c'), INK, 4)

def bedroom(img, cam, t, tod='noite', seed=3, blanket='#5f9fe0'):
    night = tod == 'noite'
    img[:] = hexc('#3b3f6b') if night else hexc('#f1e3d0')
    for x in range(-40, W + 40, 120): rect(img, cam, x, -20, x + 60, 1350, hexc('#363a63') if night else hexc('#ead8c0'))
    rect(img, cam, 620, 220, 960, 560, hexc('#7a5234'), INK, 7)
    sub = img[0:1, 0:1]
    rect(img, cam, 640, 240, 940, 540, hexc('#1d2348') if night else hexc('#9fd6ee'), INK, 3)
    if night:
        circle(img, cam, (860, 320), 40, hexc('#fff3c9')); circle(img, cam, (880, 305), 36, hexc('#1d2348'))
        for k in range(6): circle(img, cam, (670 + k * 45, 280 + (k % 3) * 70), 3, hexc('#fff7d6'))
    line(img, cam, (790, 240), (790, 540), hexc('#7a5234'), 10)
    rect(img, cam, -60, 1350, W + 60, H + 60, hexc('#5a4a6a') if night else hexc('#c9a27a'))
    rect(img, cam, 80, 1000, 900, 1300, hexc('#8a5e3c'), INK, 7)
    rrect(img, cam, 100, 1040, 300, 1140, 30, CREAM, INK, 5)
    rrect(img, cam, 280, 1050, 880, 1290, 26, hexc(blanket), INK, 6)
    for k in range(4): line(img, cam, (320 + k * 140, 1060), (300 + k * 140, 1280), lerpc(hexc(blanket), INK, 0.2), 4)
    rect(img, cam, 80, 820, 120, 1350, hexc('#6b4630'), INK, 5)
    rect(img, cam, 920, 1140, 1040, 1300, hexc('#8a5e3c'), INK, 5)
    rect(img, cam, 950, 1060, 1010, 1140, hexc('#f3d36b'), INK, 4)
    if night: soft(img, cam, (980, 1060), 150, hexc('#ffe39a'), 0.5)

def living_room(img, cam, t, tod='dia', seed=4, sofa='#5fb3a4'):
    _apartment(img, cam, t, night=0.6 if tod == 'noite' else 0.0)
    rrect(img, cam, 120, 1150, 960, 1330, 40, hexc(sofa), INK, 6)
    rrect(img, cam, 100, 1040, 980, 1180, 40, lerpc(hexc(sofa), INK, 0.12), INK, 6)
    for sx in (100, 880): rrect(img, cam, sx, 1100, sx + 110, 1350, 40, hexc(sofa), INK, 6)
    rect(img, cam, 300, 1500, 780, 1540, hexc('#8a5e3c'), INK, 5)

def kitchen(img, cam, t, tod='dia', seed=5): _kitchen(img, cam, t, sun=0.4 if tod == 'dia' else 0.0)

def shop_front(img, cam, t, tod='dia', seed=6, name='MERCEARIA', kind='mercearia'):
    sky(img, cam, t, tod, seed=seed)
    house(img, cam, -80, 240, 380, 1320, '#86c7a8', '#8a5e3c', t, tod, seed=seed)
    house(img, cam, 860, 260, 420, 1320, '#e9a3c0', '#6f7fa8', t, tod, seed=seed + 1)
    rect(img, cam, 180, 540, 900, 1320, hexc('#f4d6a8'), INK, 7)
    for k in range(9):
        xa = 160 + k * 82
        poly(img, cam, [(xa, 700), (xa + 82, 700), (xa + 82, 770), (xa, 770)], hexc('#e9785f') if k % 2 == 0 else CREAM, INK, 4)
    rrect(img, cam, 260, 580, 820, 680, 16, hexc('#2f6f73'), INK, 6)
    text(img, name, *cam.p(540, 630), 'black', 58, CREAM, 0)
    rect(img, cam, 230, 820, 520, 1150, hexc('#a9dcf2') if tod != 'noite' else hexc('#ffe39a'), INK, 5)
    goods = {'mercearia': ['#e9b949', '#d96f5a', '#8fbf7a'], 'padaria': ['#d99b52', '#e9c07a', '#c98a44'], 'farmacia': ['#ffffff', '#5fb3e0', '#e9785f']}[kind]
    for r_ in range(3):
        line(img, cam, (230, 920 + r_ * 100), (520, 920 + r_ * 100), WOOD, 8)
        for c in range(4):
            if kind == 'padaria': poly(img, cam, ellipse_pts(270 + c * 70, 900 + r_ * 100, 30, 16), hexc(goods[c % 3]), INK, 3)
            else: rect(img, cam, 250 + c * 70, 870 + r_ * 100, 290 + c * 70, 918 + r_ * 100, hexc(goods[(c + r_) % 3]), INK, 3)
    rect(img, cam, 600, 900, 820, 1320, hexc('#7a5234'), INK, 6)
    rect(img, cam, 620, 920, 800, 1080, hexc('#ffe39a'), INK, 4)
    ground(img, cam, 1320, tod=tod)

def shop_inside(img, cam, t, tod='dia', seed=7, kind='mercearia'):
    img[:] = hexc('#f3e3c6')
    for r_ in range(4):
        y = 240 + r_ * 220
        rect(img, cam, -40, y, W + 40, y + 24, WOOD, INK, 5)
        for c in range(9):
            col = hexc(['#e9b949', '#d96f5a', '#8fbf7a', '#9fd0e6', '#e78fa8'][(c + r_) % 5])
            if kind == 'padaria': poly(img, cam, ellipse_pts(70 + c * 120, y - 30, 50, 26), hexc('#d99b52'), INK, 4)
            else: rect(img, cam, 40 + c * 120, y - 110, 100 + c * 120, y, col, INK, 4)
    rect(img, cam, -60, 1180, W + 60, 1240, hexc('#e9e1d2'), INK, 6)
    rect(img, cam, -60, 1240, W + 60, H + 60, hexc('#9a6a44'), INK, 6)
    rrect(img, cam, 760, 1080, 960, 1180, 12, hexc('#555a63'), INK, 5)
    rect(img, cam, 780, 1096, 940, 1130, hexc('#9fe0c0'))

def praca(img, cam, t, tod='dia', seed=8):
    sky(img, cam, t, tod, seed=seed)
    for k, x in enumerate((-40, 300, 700, 1000)): tree(img, cam, x, 1200, 1.1, t, 'round')
    rect(img, cam, -60, 1200, W + 60, H + 60, hexc('#a9c97a'))
    poly(img, cam, ellipse_pts(540, 1500, 500, 160), hexc('#d9cdb8'), INK, 5)
    poly(img, cam, ellipse_pts(540, 1440, 220, 70), hexc('#b9b2a6'), INK, 6)
    poly(img, cam, ellipse_pts(540, 1430, 190, 52), hexc('#7fc6df'), INK, 4)
    rect(img, cam, 520, 1240, 560, 1430, hexc('#b9b2a6'), INK, 5)
    for k in range(6):
        ph = (t * 1.5 + k / 6) % 1
        a = k * math.pi / 3
        circle(img, cam, (540 + math.cos(a) * 120 * ph, 1240 + ph * 180 - 200 * ph * (1 - ph)), 8, hexc('#bfe8f7'), INK, 2)
    for bx in (120, 820):
        rect(img, cam, bx, 1300, bx + 180, 1320, WOOD, INK, 4); rect(img, cam, bx, 1250, bx + 180, 1270, WOOD, INK, 4)
        line(img, cam, (bx + 20, 1320), (bx + 20, 1370), INK, 8); line(img, cam, (bx + 160, 1320), (bx + 160, 1370), INK, 8)

def church(img, cam, t, tod='dia', seed=9):
    sky(img, cam, t, tod, seed=seed)
    poly(img, cam, ellipse_pts(540, 1500, 800, 320), hexc('#8fbf6a'), INK, 6)
    rect(img, cam, 380, 760, 700, 1280, hexc('#f4ecdc'), INK, 7)
    poly(img, cam, [(360, 760), (720, 760), (540, 600)], hexc('#c9563f'), INK, 6)
    rect(img, cam, 470, 420, 610, 760, hexc('#f4ecdc'), INK, 7)
    poly(img, cam, [(450, 420), (630, 420), (540, 300)], hexc('#c9563f'), INK, 6)
    line(img, cam, (540, 300), (540, 220), INK, 8); line(img, cam, (510, 250), (570, 250), INK, 8)
    circle(img, cam, (540, 520), 40, hexc('#ffffff'), INK, 5)
    rrect(img, cam, 490, 1080, 590, 1280, 40, hexc('#7a5234'), INK, 6)
    for wx in (420, 620): rrect(img, cam, wx, 860, wx + 40, 980, 20, hexc('#a9dcf2'), INK, 4)

def stadium(img, cam, t, tod='dia', seed=10, team=('#3f9f5a', '#ffffff')):
    sky(img, cam, t, tod, clouds=False, seed=seed)
    rect(img, cam, -60, 300, W + 60, 1100, hexc('#c9c2b6'), INK, 5)
    r = random.Random(seed)
    for row in range(14):
        y = 330 + row * 54
        for c in range(24):
            x = c * 46 + (row % 2) * 23 + 10
            jump = abs(math.sin(t * 6 + c * 0.7 + row)) * 10 if r.random() < 0.6 else 0
            circle(img, cam, (x, y - jump), 18, hexc(r.choice(['#f6cfae', '#e5a77f', '#c27d55', '#8a5235'])), INK, 2)
            rect(img, cam, x - 16, y + 14 - jump, x + 16, y + 34 - jump, hexc(r.choice([team[0], team[1], '#e9785f', '#3f63b8'])))
    rect(img, cam, -60, 1100, W + 60, H + 60, hexc('#4fae5a'))
    for k in range(8): rect(img, cam, -60, 1100 + k * 110, W + 60, 1155 + k * 110, hexc('#46a052'))
    polyline(img, cam, [(-60, 1500), (W + 60, 1500)], CREAM, 8)
    polyline(img, cam, ellipse_pts(540, 1500, 160, 70), CREAM, 8, True)

def hospital(img, cam, t, tod='dia', seed=11):
    img[:] = hexc('#e6f0ee')
    for x in range(-40, W + 40, 160): rect(img, cam, x, -20, x + 80, 1300, hexc('#dbe8e5'))
    rect(img, cam, 660, 240, 960, 520, hexc('#ffffff'), INK, 6); rect(img, cam, 680, 260, 940, 500, hexc('#a9dcf2'), INK, 3)
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#c8d3d6'))
    rect(img, cam, 120, 1050, 860, 1250, hexc('#ffffff'), INK, 6)
    rrect(img, cam, 140, 1000, 360, 1080, 30, CREAM, INK, 5)
    rect(img, cam, 120, 1250, 150, 1400, hexc('#9aa3ad'), INK, 4); rect(img, cam, 830, 1250, 860, 1400, hexc('#9aa3ad'), INK, 4)
    line(img, cam, (960, 1400), (960, 700), hexc('#9aa3ad'), 10)
    rrect(img, cam, 920, 700, 1000, 820, 20, hexc('#bfe8f7'), INK, 4)
    rrect(img, cam, 120, 600, 400, 800, 16, hexc('#1f2333'), INK, 6)
    pts = [(140 + k * 10, 700 - (60 if k % 9 == 4 else 0) + ((t * 60 + k) % 9 == 0) * 0) for k in range(25)]
    polyline(img, cam, pts, hexc('#5fe08a'), 4)

def office(img, cam, t, tod='dia', seed=12, flag=True):
    img[:] = hexc('#e8dcc8')
    for x in range(-40, W + 40, 120): rect(img, cam, x, -20, x + 60, 1300, hexc('#e0d2ba'))
    if flag:
        line(img, cam, (160, 1300), (160, 300), INK, 8)
        poly(img, cam, [(160, 310), (360, 330 + 6 * math.sin(t * 3)), (360, 450 + 6 * math.sin(t * 3)), (160, 430)], hexc('#3f9f5a'), INK, 5)
        poly(img, cam, [(260, 340), (330, 390), (260, 440), (190, 390)], hexc('#f3d36b'))
        circle(img, cam, (260, 390), 26, hexc('#3f63b8'))
    rect(img, cam, 560, 240, 940, 560, hexc('#7a5234'), INK, 6)
    rect(img, cam, 580, 260, 920, 540, hexc('#a9dcf2'), INK, 3)
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#9a6a44'))
    rect(img, cam, 120, 1120, 960, 1180, hexc('#6b4630'), INK, 6)
    rect(img, cam, 160, 1180, 920, 1400, hexc('#7a5234'), INK, 6)

def bus_stop(img, cam, t, tod='dia', seed=13, bus_x=None):
    town_street(img, cam, t, tod, seed=seed)
    rect(img, cam, 640, 900, 1000, 930, hexc('#3f63b8'), INK, 5)
    line(img, cam, (660, 930), (660, 1320), INK, 8); line(img, cam, (980, 930), (980, 1320), INK, 8)
    rrect(img, cam, 700, 960, 940, 1040, 12, CREAM, INK, 4); text(img, 'ÔNIBUS', *cam.p(820, 1000), 'black', 40, INK, 0)
    if bus_x is not None:
        x = bus_x
        rrect(img, cam, x, 1100, x + 700, 1460, 30, hexc('#f3c64b'), INK, 7)
        for k in range(5): rect(img, cam, x + 40 + k * 130, 1140, x + 140 + k * 130, 1260, hexc('#a9dcf2'), INK, 4)
        for wx in (x + 120, x + 560): circle(img, cam, (wx, 1460), 60, INK); circle(img, cam, (wx, 1460), 26, hexc('#b9c2ca'))

def beach(img, cam, t, tod='dia', seed=14):
    sky(img, cam, t, tod, seed=seed)
    rect(img, cam, -60, 1000, W + 60, 1300, hexc('#3fb0c9'))
    for k in range(6):
        x = (k * 230 + t * 60) % 1400 - 160
        polyline(img, cam, [(x, 1080 + k * 30), (x + 60, 1070 + k * 30), (x + 120, 1080 + k * 30)], CREAM, 5)
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#f3d9a6'))
    polyline(img, cam, [(-60, 1300 + 10 * math.sin(t * 2 + k * 0.5)) if False else (-60 + k * 60, 1300 + 12 * math.sin(t * 2 + k * 0.6)) for k in range(22)], CREAM, 10)
    limb(img, cam, (880, 1500), (930, 950), hexc('#8a5e3c'), 34, 5)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.6 + 0.08 * math.sin(t * 3 + k)
        poly(img, cam, [(930, 950), (930 + math.cos(a) * 240, 950 + math.sin(a) * 130 + 70), (930 + math.cos(a + 0.12) * 220, 950 + math.sin(a + 0.12) * 120 + 80)], hexc('#3f8f5a'), INK, 4)
    poly(img, cam, [(140, 1450), (420, 1450), (280, 1250)], hexc('#e9785f'), INK, 5)
    line(img, cam, (280, 1250), (280, 1560), INK, 6)

def countryside(img, cam, t, tod='dia', seed=15):
    sky(img, cam, t, tod, seed=seed)
    poly(img, cam, [(-100, 1100), (300, 650), (700, 1100)], hexc('#8a9ac9'), INK, 5)
    poly(img, cam, [(400, 1100), (800, 700), (1200, 1100)], hexc('#9aa9d6'), INK, 5)
    poly(img, cam, [(220, 790), (300, 650), (380, 790)], CREAM)
    poly(img, cam, ellipse_pts(200, 1250, 700, 260), hexc('#8fbf6a'), INK, 6)
    poly(img, cam, ellipse_pts(900, 1300, 600, 240), hexc('#7fb35a'), INK, 6)
    rect(img, cam, -60, 1350, W + 60, H + 60, hexc('#8fbf6a'))
    for k in range(5): tree(img, cam, 80 + k * 240, 1250 + (k % 2) * 40, 0.6, t, 'pine' if k % 2 else 'round')
    for k in range(10):
        x = 60 + k * 100; y = 1500 + 60 * (k % 3)
        for j in range(5): circle(img, cam, (x + math.cos(j * 1.26) * 14, y + math.sin(j * 1.26) * 14), 10, hexc(['#f3d36b', '#e78fa8', '#ffffff'][k % 3]))

def rooftop_night(img, cam, t, tod='noite', seed=16):
    _skyline(img, cam, t, seed=seed, house=False)

def city_night(img, cam, t, tod='noite', seed=17): _street(img, cam, t, seed=seed, day=False)
def metro(img, cam, t, tod='dia', seed=18): _subway(img, cam, t)
def city_skyline(img, cam, t, tod='tarde', seed=19): _skyline(img, cam, t, seed=seed)

def void_burst(img, cam, t, tod='dia', seed=20, c1='#f7a541', c2='#ffcf7a'):
    """the radial 'sunburst' background used for emphasis / reveals."""
    from lib_fx import sunburst
    sunburst(img, t, c1, c2)

SETS = {'rua': town_street, 'rua_festa': lambda img, cam, t, tod='dia', seed=0: town_street(img, cam, t, tod, seed, bunt=True),
        'escola': school, 'sala_aula': classroom, 'quarto': bedroom, 'sala': living_room, 'cozinha': kitchen,
        'mercearia': lambda img, cam, t, tod='dia', seed=6: shop_front(img, cam, t, tod, seed, 'MERCEARIA', 'mercearia'),
        'padaria': lambda img, cam, t, tod='dia', seed=6: shop_front(img, cam, t, tod, seed, 'PADARIA', 'padaria'),
        'farmacia': lambda img, cam, t, tod='dia', seed=6: shop_front(img, cam, t, tod, seed, 'FARMÁCIA', 'farmacia'),
        'loja_dentro': shop_inside, 'padaria_dentro': lambda img, cam, t, tod='dia', seed=7: shop_inside(img, cam, t, tod, seed, 'padaria'),
        'praca': praca, 'igreja': church, 'estadio': stadium, 'hospital': hospital, 'prefeitura': office, 'ponto_onibus': bus_stop,
        'onibus': lambda img, cam, t, tod='dia', seed=13: bus_stop(img, cam, t, tod, seed, bus_x=200 - (t * 80) % 300),
        'praia': beach, 'campo': countryside, 'telhados_noite': rooftop_night, 'rua_noite': city_night, 'metro': metro,
        'cidade': city_skyline, 'explosao': void_burst}
