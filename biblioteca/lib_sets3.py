"""SETS 3 – detailed sets inspired by the most viral references (one-point perspective, POV, macro, light)."""
import math, random
import numpy as np, cv2
from gfx import *
from chars import cloud, sparkle, WOOD
from scenes8 import soft
from lib_sets import sky, ground, house, tree, lamp, HOUSE_COLS

def _persp(vx, vy, x, y, k):
    """point between (x,y) and vanishing point by fraction k."""
    return (lerp(x, vx, k), lerp(y, vy, k))

def corredor(img, cam, t, tod='dia', seed=0, length=1.0, dark=0.0, doors=True, chalk=0):
    """one-point perspective corridor (like 'A Casa Estica'). length>1 stretches it; dark 0..1 night; chalk = tally-mark walls."""
    vx, vy = 540, 820
    wall = lerpc(hexc('#cfe3d6'), hexc('#2a2f45'), dark); wall2 = lerpc(hexc('#b9d3c4'), hexc('#232838'), dark)
    flo = lerpc(hexc('#c9a27a'), hexc('#2a2430'), dark)
    img[:] = wall
    poly(img, cam, [(-60, -60), (W + 60, -60), (vx + 60, vy - 70), (vx - 60, vy - 70)], lerpc(hexc('#f4ecdc'), hexc('#1d2133'), dark))
    poly(img, cam, [(-60, H + 60), (W + 60, H + 60), (vx + 60, vy + 70), (vx - 60, vy + 70)], flo)
    poly(img, cam, [(-60, -60), (vx - 60, vy - 70), (vx - 60, vy + 70), (-60, H + 60)], wall)
    poly(img, cam, [(W + 60, -60), (vx + 60, vy - 70), (vx + 60, vy + 70), (W + 60, H + 60)], wall2)
    # wainscot
    for side in (-1, 1):
        x0 = -60 if side < 0 else W + 60
        poly(img, cam, [(x0, 1250), (vx + side * 60, vy + 20), (vx + side * 60, vy + 70), (x0, H + 60)], lerpc(wall, INK, 0.12))
        line(img, cam, (x0, 1250), (vx + side * 60, vy + 20), lerpc(wall, INK, 0.35), 5)
    # carpet runner
    poly(img, cam, [(300, H + 60), (780, H + 60), (vx + 22, vy + 70), (vx - 22, vy + 70)], lerpc(hexc('#c9564f'), hexc('#3a2230'), dark), INK, 3)
    for k in range(1, 8):
        q = 1 - 1 / (1 + k * 0.6 * length)
        a = _persp(vx, vy + 70, 300, H, q); b = _persp(vx, vy + 70, 780, H, q)
        poly(img, cam, [(a[0] + 40 * (1 - q), a[1]), ((a[0] + b[0]) / 2, a[1] - 30 * (1 - q)), (b[0] - 40 * (1 - q), a[1]), ((a[0] + b[0]) / 2, a[1] + 30 * (1 - q))], lerpc(hexc('#e9a3a0'), hexc('#4a2a38'), dark))
    # door at the end
    dw = 50 / length; dh = 110 / length
    rect(img, cam, vx - dw, vy + 70 - dh * 1.6, vx + dw, vy + 70, lerpc(hexc('#8a5e3c'), hexc('#3a2a20'), dark * 0.5), INK, 3)
    circle(img, cam, (vx + dw * 0.6, vy + 70 - dh * 0.7), 4, hexc('#e2b54a'))
    # side doors + frames, receding
    if doors:
        for k in range(5):
            q0 = 1 - 1 / (1 + (k + 0.4) * 0.55 * length); q1 = 1 - 1 / (1 + (k + 0.9) * 0.55 * length)
            for side in (-1, 1):
                x0 = -60 if side < 0 else W + 60
                p0t = _persp(vx + side * 60, vy - 30, x0, 220, q0); p1t = _persp(vx + side * 60, vy - 30, x0, 220, q1)
                p0b = _persp(vx + side * 60, vy + 70, x0, H + 60, q0); p1b = _persp(vx + side * 60, vy + 70, x0, H + 60, q1)
                if k % 2 == 0:
                    poly(img, cam, [p0t, p1t, p1b, p0b], lerpc(hexc('#7a5234'), hexc('#2a2026'), dark), INK, 3)
                else:
                    fr = [lerp(p0t[0], p1t[0], 0.15), lerp(p0t[0], p1t[0], 0.85)]
                    rect(img, cam, min(fr), lerp(p0t[1], p1t[1], 0.5) + 80 * (1 - q0), max(fr), lerp(p0t[1], p1t[1], 0.5) + 200 * (1 - q0), lerpc(hexc('#e9d2a6'), hexc('#2a2f45'), dark), INK, 3)
    # ceiling lamps with light pools
    for k in range(4):
        q = 1 - 1 / (1 + (k + 0.5) * 0.7 * length)
        lx, ly = _persp(vx, vy - 70, 540, -40, q)
        sc = 1 - q
        poly(img, cam, [(lx - 60 * sc, ly + 40 * sc), (lx + 60 * sc, ly + 40 * sc), (lx + 30 * sc, ly), (lx - 30 * sc, ly)], lerpc(hexc('#3a3f4a'), INK, 0.3), INK, 2)
        line(img, cam, (lx, ly), (lx, ly - 60 * sc), INK, 3)
        if dark < 0.9:
            soft(img, cam, (lx, ly + 300 * sc), 260 * sc + 30, hexc('#fff3c9'), 0.35 * (1 - dark * 0.7))
    if chalk:
        r = random.Random(seed)
        for i in range(int(chalk)):
            side = -1 if i % 2 else 1
            q = r.random() * 0.85
            x0 = -60 if side < 0 else W + 60
            p = _persp(vx + side * 60, vy, x0, 500 + r.random() * 900, q)
            s = (1 - q) * 1.2
            for j in range(4): line(img, cam, (p[0] + j * 10 * s, p[1] - 30 * s), (p[0] + j * 10 * s, p[1] + 30 * s), hexc('#e8e4da'), 3 * s + 1)
            line(img, cam, (p[0] - 6 * s, p[1] + 20 * s), (p[0] + 40 * s, p[1] - 20 * s), hexc('#e8e4da'), 3 * s + 1)

def onibus_frente(img, cam, t, tod='dia', seed=1, num='47', driver=True):
    """front view of a city bus on an avenue with palm trees, vanishing road."""
    sky(img, cam, t, tod, seed=seed)
    vx, vy = 540, 700
    r = random.Random(seed)
    for side in (-1, 1):
        for k in range(6):
            q = k / 6
            x = lerp(540 + side * 560, vx + side * 80, q); h = lerp(1500, 120, q) * (0.8 + 0.4 * r.random())
            w = lerp(260, 30, q)
            rect(img, cam, x - w / 2, vy + 20 - h * 0.6, x + w / 2, vy + 20 + lerp(900, 20, q), hexc(r.choice(['#b9c2d6', '#c9b7d6', '#9fb3c9', '#d6c2b7'])), INK, 3)
        for k in range(4):
            q = k / 4
            px, py = lerp(540 + side * 470, vx + side * 70, q), lerp(1400, vy + 30, q); sc = 1 - q * 0.85
            line(img, cam, (px, py), (px, py - 620 * sc), hexc('#8a6a4f'), 18 * sc)
            for j in range(6):
                a = -math.pi / 2 + (j - 2.5) * 0.5 + 0.06 * math.sin(t * 2 + j + k)
                poly(img, cam, [(px, py - 620 * sc), (px + math.cos(a) * 180 * sc, py - 620 * sc + math.sin(a) * 90 * sc + 50 * sc), (px + math.cos(a + 0.15) * 160 * sc, py - 620 * sc + math.sin(a + 0.15) * 80 * sc + 60 * sc)], hexc('#3f8f5a'), INK, 2)
    poly(img, cam, [(-60, H + 60), (W + 60, H + 60), (vx + 40, vy + 20), (vx - 40, vy + 20)], hexc('#6f737a'))
    for k in range(6):
        q0 = 1 - 1 / (1 + (k + (t * 2) % 1) * 0.5); q1 = 1 - 1 / (1 + (k + (t * 2) % 1 + 0.4) * 0.5)
        a0 = _persp(vx, vy + 20, 540, H, q0); a1 = _persp(vx, vy + 20, 540, H, q1)
        poly(img, cam, [(a0[0] - 14 * (1 - q0), a0[1]), (a0[0] + 14 * (1 - q0), a0[1]), (a1[0] + 14 * (1 - q1), a1[1]), (a1[0] - 14 * (1 - q1), a1[1])], hexc('#f3d36b'))
    # bus
    bx, by = 540, 1450 + 6 * math.sin(t * 8)
    rrect(img, cam, bx - 360, by - 900, bx + 360, by, 50, hexc('#f4ecdc'), INK, 8)
    rrect(img, cam, bx - 330, by - 870, bx + 330, by - 800, 16, hexc('#1f2333'), INK, 5)
    text(img, num, *cam.p(bx, by - 835), 'black', 52, hexc('#f7a541'), 0)
    rrect(img, cam, bx - 320, by - 770, bx + 320, by - 380, 30, hexc('#8fb3cf'), INK, 6)
    rr = random.Random(4)
    for k in range(12):
        circle(img, cam, (bx - 260 + (k % 6) * 104, by - 620 + (k // 6) * 70), 30, hexc(rr.choice(['#2b2320', '#5a3a26', '#c9c6c1', '#3a5bb0', '#e5a77f'])))
    if driver:
        from chibi import chibi
        chibi(img, cam, bx + 140, by - 160, 0.42, t, skin='media', hair='bald', hair_col='branco', glasses=True, mustache=True, age=1, shirt='#6f9fd1', expr='happy', mood_fx=False)
        rrect(img, cam, bx - 320, by - 400, bx + 320, by - 380, 6, INK)
        polyline(img, cam, ellipse_pts(bx + 140, by - 420, 70, 20), INK, 8)
    rect(img, cam, bx - 360, by - 330, bx + 360, by - 280, hexc('#e9442e'), INK, 4)
    rect(img, cam, bx - 360, by - 280, bx + 360, by - 255, hexc('#2f9f8f'))
    for sx in (-1, 1):
        rrect(img, cam, bx + sx * 290 - 50, by - 230, bx + sx * 290 + 50, by - 180, 14, hexc('#fff3c9'), INK, 4)
        soft(img, cam, (bx + sx * 290, by - 205), 90, hexc('#fff3c9'), 0.5 if tod == 'noite' else 0.2)
        polyline(img, cam, [(bx + sx * 360, by - 700), (bx + sx * 420, by - 690), (bx + sx * 420, by - 560)], INK, 8)
        rrect(img, cam, bx + sx * 420 - 24, by - 560, bx + sx * 420 + 24, by - 470, 10, hexc('#2f9f8f'), INK, 4)
    rect(img, cam, bx - 90, by - 120, bx + 90, by - 70, hexc('#ffffff'), INK, 4)
    for sx in (-1, 1): rrect(img, cam, bx + sx * 260 - 60, by - 10, bx + sx * 260 + 60, by + 70, 16, INK)

def onibus_dentro(img, cam, t, tod='dia', seed=2):
    """inside a bus: aisle in perspective, poles, seats with passengers, windows with moving city."""
    vx, vy = 540, 760
    img[:] = hexc('#f4ecdc')
    poly(img, cam, [(-60, -60), (W + 60, -60), (vx + 120, vy - 140), (vx - 120, vy - 140)], hexc('#e9e1d2'))
    for k in range(5):
        q = 1 - 1 / (1 + (k + 0.5) * 0.8)
        a = _persp(vx, vy - 140, 300, -40, q); b = _persp(vx, vy - 140, 780, -40, q)
        rrect(img, cam, a[0], a[1], b[0], a[1] + 30 * (1 - q) + 6, 6, hexc('#ffffff'), INK, 2)
    for side in (-1, 1):
        x0 = -60 if side < 0 else W + 60
        poly(img, cam, [(x0, -60), (vx + side * 120, vy - 140), (vx + side * 120, vy + 140), (x0, H + 60)], hexc('#e3d8c4'))
        for k in range(4):
            q0 = 1 - 1 / (1 + (k + 0.2) * 0.6); q1 = 1 - 1 / (1 + (k + 0.75) * 0.6)
            t0 = _persp(vx + side * 120, vy - 100, x0, 250, q0); t1 = _persp(vx + side * 120, vy - 100, x0, 250, q1)
            b0 = _persp(vx + side * 120, vy + 0, x0, 900, q0); b1 = _persp(vx + side * 120, vy + 0, x0, 900, q1)
            poly(img, cam, [t0, t1, b1, b0], hexc('#9fc4dd'), INK, 3)
            off = (t * 300 * (1 - q0)) % 200
            for j in range(3):
                xa = lerp(t0[0], t1[0], ((j * 0.33 + off / 200) % 1)); ya = lerp(t0[1], t1[1], ((j * 0.33 + off / 200) % 1))
                line(img, cam, (xa, ya + 40 * (1 - q0)), (xa, lerp(b0[1], b1[1], 0.5)), hexc('#c9d6e3'), 8 * (1 - q0) + 2)
    poly(img, cam, [(200, H + 60), (880, H + 60), (vx + 120, vy + 140), (vx - 120, vy + 140)], hexc('#8b9099'))
    for k in range(6):
        q = 1 - 1 / (1 + (k + 0.3) * 0.5)
        for side in (-1, 1):
            p = _persp(vx + side * 100, vy + 120, 540 + side * 420, H, q); sc = 1 - q
            rrect(img, cam, p[0] - (side > 0) * 170 * sc, p[1] - 260 * sc, p[0] + (side < 0) * 170 * sc, p[1], 26 * sc, hexc('#2f9f8f'), INK, 3)
    for side in (-1, 1):
        for k in range(3):
            q = 1 - 1 / (1 + (k + 0.6) * 0.7)
            p = _persp(vx + side * 80, vy, 540 + side * 300, H, q); sc = 1 - q
            line(img, cam, (p[0], -60), (p[0], p[1]), hexc('#e9b949'), 18 * sc + 3)
    line(img, cam, (-60, 140), (W + 60, 140), hexc('#e9b949'), 12)

def jardim_florido(img, cam, t, tod='dia', seed=3, gate=True):
    """dense flower garden behind a wall with a gate (like 'Perigoso')."""
    sky(img, cam, t, tod, seed=seed)
    for k in range(5): circle(img, cam, (k * 260 + 40, 520), 180, hexc('#7fb36a'), INK, 5)
    rect(img, cam, -60, 600, W + 60, H + 60, hexc('#8fc06a'))
    r = random.Random(seed)
    cols = ['#f4b6c8', '#f3d36b', '#ffffff', '#e9785f', '#b48bd6', '#7fc6e8']
    for i in range(170):
        y = 640 + (i / 170) ** 0.8 * 1250; x = r.random() * W
        s = 0.4 + (y - 640) / 1250 * 1.0
        sw = 5 * math.sin(t * 2 + i)
        line(img, cam, (x, y), (x + sw, y - 60 * s), hexc('#4f8f4a'), 4 * s)
        c = hexc(r.choice(cols))
        for j in range(5):
            a = j * 1.2566 + i
            circle(img, cam, (x + sw + math.cos(a) * 12 * s, y - 60 * s + math.sin(a) * 12 * s), 10 * s, c, INK, 1.5)
        circle(img, cam, (x + sw, y - 60 * s), 6 * s, hexc('#f3a33b'))
    for k in range(6):
        ph = (t * 0.6 + k / 6) % 1
        x = 100 + k * 170 + 60 * math.sin(t * 2 + k); y = 900 - ph * 300 + 30 * math.sin(t * 5 + k)
        wing = abs(math.sin(t * 14 + k))
        for sx in (-1, 1): poly(img, cam, ellipse_pts(x + sx * 14 * wing, y, 14 * wing + 2, 10), hexc(cols[k % 6]), INK, 2)
    if gate:
        rect(img, cam, -60, 560, 300, 1180, hexc('#d9cdb8'), INK, 6); rect(img, cam, 780, 560, W + 60, 1180, hexc('#d9cdb8'), INK, 6)
        for k in range(8): line(img, cam, (320 + k * 60, 560), (320 + k * 60, 1180), hexc('#3a4a3f'), 10)
        for vx_ in (40, 860):
            for k in range(6):
                a = k * 1.1 + t * 0.3
                poly(img, cam, ellipse_pts(vx_ + 80 * math.cos(a), 640 + k * 90, 30, 16, a), hexc('#5fa85a'), INK, 2)

def buraco_luz(img, cam, t, tod='noite', seed=4, glow=1.0):
    """a hole in the ground pouring golden light upward (magic portal)."""
    img[:] = vgrad(hexc('#2a3157'), hexc('#4a5a7a'))
    rect(img, cam, -60, 1150, W + 60, H + 60, hexc('#4f6a4a'))
    for k in range(40):
        x = (k * 97) % W; y = 1170 + (k * 53) % 700
        line(img, cam, (x, y), (x + 6, y - 24), hexc('#6f8f5a'), 4)
    poly(img, cam, ellipse_pts(540, 1500, 260, 80), hexc('#2a1f1a'), INK, 6)
    poly(img, cam, ellipse_pts(540, 1500, 220, 62), hexc('#ffd77a'))
    def beam(L, s): poly(L, s(cam), [(330, 1500), (750, 1500), (700, -60), (380, -60)], hexc('#ffe9a0'))
    alpha_draw(img, beam, 0.35 * glow)
    soft(img, cam, (540, 1450), 500, hexc('#ffd77a'), 0.7 * glow)
    for k in range(30):
        ph = (t * 0.5 + k / 30) % 1
        x = 400 + (k * 37) % 280 + 20 * math.sin(t * 2 + k); y = 1480 - ph * 1400
        circle(img, cam, (x, y), 3 + 3 * (1 - ph), hexc('#fff3c9'))
    for k in range(3):
        a = k * 2.1
        limb(img, cam, (540 + math.cos(a) * 300, 1520), (540 + math.cos(a) * 360, 1420), hexc('#8a6a4f'), 14, 3)

def retrovisor(img, cam, t, tod='dia', seed=5, draw_face=None):
    """POV: the bus driver's rear-view mirror, with whatever is behind (draw_face(img, cam, cx, cy))."""
    img[:] = vgrad(hexc('#9fc4dd'), hexc('#f4ecdc'))
    for k in range(8):
        x = (k * 190 - t * 400) % 1400 - 200
        rect(img, cam, x, 1000, x + 150, 1400, hexc(['#c9b7d6', '#b9c2d6', '#d6c2b7'][k % 3]), INK, 3)
    rect(img, cam, -60, 1400, W + 60, H + 60, hexc('#6f737a'))
    rrect(img, cam, -60, -60, W + 60, 260, 0, hexc('#3a3f4a'), INK, 6)
    line(img, cam, (540, 260), (540, 380), INK, 18)
    rrect(img, cam, 120, 380, 960, 820, 80, hexc('#1f2333'), INK, 10)
    rrect(img, cam, 150, 410, 930, 790, 64, hexc('#e9e1d2'))
    if draw_face:
        sub = np.zeros_like(img); sub[:] = hexc('#e9e1d2'); draw_face(sub, cam, 540, 600)
        m = np.zeros((H, W), np.uint8)
        p0 = cam.p(150, 410); p1 = cam.p(930, 790)
        cv2.rectangle(m, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), 255, -1)
        img[m > 0] = sub[m > 0]
    line(img, cam, (220, 440), (330, 760), hexc('#ffffff'), 10)
    rrect(img, cam, 120, 380, 960, 820, 80, None or hexc('#1f2333'), INK, 0) if False else None

def parede_potes(img, cam, t, tod='dia', seed=6, eyes=True):
    """wall of labeled jars with body parts (noses, eyes, smiles) – the 'Casa das Trocas'."""
    img[:] = hexc('#4a3a32')
    r = random.Random(seed)
    for row in range(7):
        y = 230 + row * 240
        rect(img, cam, -60, y, W + 60, y + 18, hexc('#8a6a4f'), INK, 3)
        for c in range(7):
            x = 40 + c * 150 + (row % 2) * 20
            rrect(img, cam, x, y - 170, x + 120, y, 18, hexc('#cfe0e6'), INK, 4)
            rrect(img, cam, x + 8, y - 196, x + 112, y - 166, 8, hexc(r.choice(['#e9785f', '#8a6fd1', '#5fb3a4', '#e9b949'])), INK, 3)
            kind = r.randint(0, 3)
            cx, cy = x + 60, y - 95
            if kind == 0: poly(img, cam, ellipse_pts(cx, cy, 22, 30), hexc('#e5a77f'), INK, 3)
            elif kind == 1 and eyes:
                for sx in (-1, 1):
                    circle(img, cam, (cx + sx * 20, cy), 16, CREAM, INK, 3)
                    circle(img, cam, (cx + sx * 20 + 4 * math.sin(t + c), cy + 2), 7, hexc(r.choice(['#3a5bb0', '#5a3a26', '#3f8f5a'])))
            elif kind == 2: polyline(img, cam, [(cx - 30, cy - 4), (cx, cy + 16), (cx + 30, cy - 4)], hexc('#c9563f'), 8)
            else:
                for j in range(4): line(img, cam, (cx - 24 + j * 16, cy - 30), (cx - 30 + j * 16, cy + 30), hexc(r.choice(['#2b2320', '#e5b84f', '#c4572e'])), 6)
            rect(img, cam, x + 20, y - 50, x + 100, y - 24, hexc('#fffaf0'), INK, 2)
    for k in range(5):
        line(img, cam, (30 + k * 6, -60), (30 + k * 6, H + 60), hexc('#6b4a32'), 4) if False else None
    rect(img, cam, 0, -60, 30, H + 60, hexc('#6b4a32'), INK, 3)
    for k in range(20): line(img, cam, (0, k * 100), (30, k * 100), INK, 3)

def cidade_vista_cima(img, cam, t, tod='dia', seed=7, path=None):
    """top-down city map (bus route / walk route drawn as a red path)."""
    img[:] = hexc('#e9e1d2')
    for x in range(0, W + 160, 180): rect(img, cam, x - 20, -60, x + 20, H + 60, hexc('#f7f3ea'))
    for y in range(0, H + 160, 220): rect(img, cam, -60, y - 20, W + 60, y + 20, hexc('#f7f3ea'))
    r = random.Random(seed)
    for i in range(7):
        for j in range(10):
            x = i * 180 + 30; y = j * 220 + 30
            kind = r.random()
            if kind < 0.15: rect(img, cam, x, y, x + 120, y + 160, hexc('#9fcf8a'), INK, 2); circle(img, cam, (x + 60, y + 80), 30, hexc('#5fa85a'))
            else:
                rect(img, cam, x, y, x + 120, y + 160, hexc(r.choice(['#a9b8c9', '#c9b7a6', '#b7c9b2', '#d6c2b7'])), INK, 2)
                rect(img, cam, x + 15, y + 15, x + 105, y + 60, lerpc(hexc('#a9b8c9'), CREAM, 0.4))
    if path:
        q = clamp(t / 3.0); n = max(2, int(len(path) * q))
        polyline(img, cam, path[:n], hexc('#e3252d'), 18)
        circle(img, cam, path[n - 1], 22, hexc('#e3252d'), INK, 4)

SETS3 = {'corredor': corredor, 'corredor_escuro': lambda img, cam, t, tod='noite', seed=0: corredor(img, cam, t, tod, seed, 2.2, 0.85, True, 60),
         'corredor_longo': lambda img, cam, t, tod='dia', seed=0: corredor(img, cam, t, tod, seed, 3.0, 0.2),
         'onibus_frente': onibus_frente, 'onibus_dentro': onibus_dentro, 'jardim_florido': jardim_florido, 'buraco_luz': buraco_luz,
         'retrovisor': retrovisor, 'parede_potes': parede_potes, 'mapa_cima': lambda img, cam, t, tod='dia', seed=7: cidade_vista_cima(img, cam, t, tod, seed,
         [(110, 1700), (110, 1250), (470, 1250), (470, 810), (290, 810), (290, 370), (650, 370), (650, 590), (830, 590)])}
