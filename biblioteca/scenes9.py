"""NESTA CIDADE #2 – OS FIOS. sets, props and scenes."""
import math
import numpy as np, cv2
import chars
from gfx import *
from chars import *
from scenes3a import cam3, rnd, gray_down, text_left, person, arms, rays, PAPER, CHECK, HERO_C
from scenes8 import soft, heart, speech, zé, counter, KID, DAD, LADY, BAKER, ZE_C, WARM, GLOWS, _ico_today

BOY = (hexc('#4a78c9'), hexc('#355da3'))
VO_C = (hexc('#9b7fc0'), hexc('#7e64a3'))
GOLDT = hexc('#ffc94a'); GOLDL = hexc('#fff1b8')
TILE = hexc('#e9f0ea'); TILE_L = hexc('#d4e0d8')
NIGHT = hexc('#2b3157')

# ---------------- thread ----------------
def bez(a, b, c, n=48):
    out = []
    for k in range(n + 1):
        u = k / n
        out.append(((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]))
    return out

def thread(img, cam, a, b, w, t, sag=80, glow=1.0, pulses=(), vib=0.0, fray=0.0, seed=0, col=GOLDT, n=48):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    c = (mx + 14 * math.sin(t * 1.3 + seed), my + sag + 10 * math.sin(t * 1.7 + seed * 2))
    pts = bez(a, b, c, n)
    if vib:
        L = len(pts)
        pts = [(x, y + vib * math.sin(math.pi * k / (L - 1)) * math.sin(t * 60 + seed)) for k, (x, y) in enumerate(pts)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    pad = w * 4 + 40
    bb = tuple(int(v) for v in (*cam.p(min(xs) - pad, min(ys) - pad), *cam.p(max(xs) + pad, max(ys) + pad)))
    bb = (max(0, bb[0]), max(0, bb[1]), min(W, bb[2]), min(H, bb[3]))
    if glow > 0 and bb[2] > bb[0] and bb[3] > bb[1]:
        def g(L, s): polyline(L, s(cam), pts, lerpc(col, GOLDL, 0.4), w * 5 + 18)
        alpha_draw(img, g, 0.16 * glow, bb)
        def g2(L, s): polyline(L, s(cam), pts, lerpc(col, GOLDL, 0.2), w * 2.4 + 6)
        alpha_draw(img, g2, 0.3 * glow, bb)
    if fray > 0:
        for k in range(3):
            fp = [(x + fray * 6 * math.sin(i * 0.9 + k * 2 + t * 3), y + fray * 6 * math.cos(i * 1.1 + k)) for i, (x, y) in enumerate(pts)]
            polyline(img, cam, fp, lerpc(col, INK, 0.25), max(1, w * 0.35))
    polyline(img, cam, pts, lerpc(col, INK, 0.35), w + 3)
    polyline(img, cam, pts, col, w)
    if w > 5: polyline(img, cam, [(x, y - w * 0.22) for x, y in pts], GOLDL, max(1.5, w * 0.25))
    for p in pulses:
        if 0 <= p <= 1:
            i = int(p * (len(pts) - 1)); x, y = pts[i]
            soft(img, cam, (x, y), 40 + w * 5, GOLDL, 0.9)
            sparkle(img, cam, x, y, 14 + w, GOLDL)
    return pts

def knot(img, cam, c, r, t, glow=1.0):
    soft(img, cam, c, r * 5, GOLDL, 0.55 * glow)
    circle(img, cam, c, r, GOLDT, INK, 3)
    circle(img, cam, (c[0] - r * 0.3, c[1] - r * 0.3), r * 0.35, GOLDL)

def chest(cam, x, y, u, face=1):
    return Rig(cam, x, y, u, face).w(3, -64)

# ---------------- characters ----------------
def boy(img, cam, x, y, u, t, **kw):
    kw.setdefault('headband', False)
    person(img, cam, x, y, u, t, cols=BOY, **kw)

def vovo(img, cam, x, y, u, t, **kw):
    face = kw.get('face', 1)
    R = Rig(cam, x, y, u, face)
    br = math.sin(t * 2.4) * 0.6
    circle(img, cam, R.w(-9, -110 + br), 8 * u, hexc('#e4e1dc'), INK, OW * u / 6)
    kw.setdefault('headband', False); kw.setdefault('glasses', True)
    person(img, cam, x, y, u, t, cols=VO_C, age=1.0, hunch=0.35, **kw)
    poly(img, cam, R.ws([(-13, -66 + br), (13, -66 + br), (15, -24), (-15, -24)]), CREAM, INK, OW * u / 6)
    for k in range(6):
        circle(img, cam, R.w(-8 + (k % 3) * 8, -56 + (k // 3) * 14 + br), 1.6 * u, hexc('#e78fa8'))
    poly(img, cam, R.ws([(-14, -98 + br), (-14, -84 + br), (-9, -86 + br), (-9, -98 + br)]), hexc('#e4e1dc'), INK, OW * u / 6 * 0.7)

# ---------------- sets ----------------
def sky(img, top='#2f356a', mid='#c1739a', bot='#ffb36b'):
    a = np.array(hexc(top), np.float32); b = np.array(hexc(mid), np.float32); c = np.array(hexc(bot), np.float32)
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    col = np.where(y < 0.5, a + (b - a) * (y / 0.5), b + (c - b) * ((y - 0.5) / 0.5))
    img[:] = np.repeat(col[:, None, :], W, axis=1).reshape(H, W, 3).astype(np.uint8)

def building(img, cam, x0, x1, top, base, col, t, seed, lit=0.6, win=(36, 50), gap=(26, 30), roof=True):
    rect(img, cam, x0, top, x1, base, col, INK, 5)
    rect(img, cam, x0 - 8, top - 16, x1 + 8, top, lerpc(col, INK, 0.25), INK, 5)
    ww, wh = win; gx, gy = gap
    nx = int((x1 - x0 - gx) // (ww + gx)); ox = x0 + (x1 - x0 - (nx * (ww + gx) - gx)) / 2
    r = 0
    y = top + 30
    while y + wh < base - 30:
        for c in range(nx):
            on = rnd(r * 17 + c, seed) < lit
            fl = on and rnd(r * 5 + c, seed + 9) < 0.06 and math.sin(t * 3 + c + r) > 0.6
            wc = hexc('#ffe39a') if on and not fl else hexc('#4a4f73')
            rect(img, cam, ox + c * (ww + gx), y, ox + c * (ww + gx) + ww, y + wh, wc, INK, 2)
            if on: line(img, cam, (ox + c * (ww + gx) + ww / 2, y), (ox + c * (ww + gx) + ww / 2, y + wh), lerpc(wc, INK, 0.2), 2)
        y += wh + gy; r += 1
    if roof:
        k = rnd(seed, 3)
        if k < 0.4:
            tx = x0 + (x1 - x0) * 0.25
            rect(img, cam, tx, top - 90, tx + 70, top - 16, hexc('#8a6a4f'), INK, 4)
            poly(img, cam, [(tx - 6, top - 90), (tx + 76, top - 90), (tx + 35, top - 120)], hexc('#6f543e'), INK, 4)
            line(img, cam, (tx + 8, top - 16), (tx + 8, top), INK, 4); line(img, cam, (tx + 62, top - 16), (tx + 62, top), INK, 4)
        elif k < 0.75:
            ax = x0 + (x1 - x0) * 0.7
            line(img, cam, (ax, top - 16), (ax, top - 150), INK, 5)
            line(img, cam, (ax - 30, top - 120), (ax + 30, top - 120), INK, 4); line(img, cam, (ax - 20, top - 95), (ax + 20, top - 95), INK, 4)
            if math.sin(t * 4 + seed) > 0: circle(img, cam, (ax, top - 154), 7, RED)
        else:
            rect(img, cam, x0 + 20, top - 50, x0 + 90, top - 16, hexc('#b7bcc4'), INK, 4)
            circle(img, cam, (x0 + 55, top - 33), 12, hexc('#8b9099'), INK, 3)

def skyline(img, cam, t, seed=0, house=True):
    sky(img)
    soft(img, cam, (760, 1180), 520, hexc('#ffd18a'), 0.8)
    circle(img, cam, (760, 1180), 120, hexc('#ffe7b0'))
    for k in range(10):
        x = (k * 260 + t * 8 * (1 + k % 3)) % 1500 - 200
        cloud(img, cam, x, 260 + 90 * (k % 4), 0.9 + 0.3 * (k % 2), lerpc(hexc('#f7c7c0'), hexc('#ffffff'), 0.3))
    if house:
        poly(img, cam, ellipse_pts(860, 1420, 520, 200), hexc('#7b6aa0'), INK, 5)
        hx, hy = 860, 1250
        rect(img, cam, hx - 60, hy - 70, hx + 60, hy, hexc('#f1d9b5'), INK, 4)
        poly(img, cam, [(hx - 80, hy - 70), (hx + 80, hy - 70), (hx, hy - 130)], hexc('#b8574a'), INK, 4)
        rect(img, cam, hx - 40, hy - 50, hx - 10, hy - 22, hexc('#ffe39a'), INK, 3)
        rect(img, cam, hx + 30, hy - 125, hx + 48, hy - 92, hexc('#8a6a4f'), INK, 3)
        for k in range(4):
            ph = (t * 0.4 + k / 4) % 1
            soft(img, cam, (hx + 39 + 20 * math.sin(ph * 6), hy - 130 - ph * 160), 30 + 30 * ph, hexc('#e9e4ee'), 0.7 * (1 - ph))
    # far layer
    xs = 0
    i = 0
    while xs < W + 100:
        w_ = 90 + 70 * rnd(i, seed + 1); h_ = 260 + 380 * rnd(i, seed + 2)
        rect(img, cam, xs - 40, 1500 - h_, xs - 40 + w_, 1500, hexc('#5b5d8f'))
        for r in range(int(h_ // 46)):
            for c in range(int(w_ // 30)):
                if rnd(i * 97 + r * 7 + c, seed + 3) < 0.35:
                    rect(img, cam, xs - 30 + c * 30, 1500 - h_ + 20 + r * 46, xs - 16 + c * 30, 1500 - h_ + 40 + r * 46, hexc('#ffd77a'))
        xs += w_ + 6; i += 1
    # near layer
    xs = -60; i = 0
    cols = ['#c97b63', '#e0b36b', '#7fa38f', '#b884a8', '#d99a6c', '#8aa0c9']
    while xs < W + 60:
        w_ = 200 + 90 * rnd(i, seed + 5); h_ = 420 + 360 * rnd(i, seed + 6)
        building(img, cam, xs, xs + w_, 1720 - h_, 1720, hexc(cols[(i + seed) % 6]), t, i * 13 + seed)
        xs += w_ + 14; i += 1
    rect(img, cam, -60, 1720, W + 60, H + 60, hexc('#3b3a4a'))
    for k in range(7): rect(img, cam, k * 170 + 20, 1800, k * 170 + 110, 1814, hexc('#d9d6cf'))

def street(img, cam, t, seed=2, day=True):
    if day: img[:] = vgrad(hexc('#8fcbe8'), hexc('#fde9c8'))
    else: sky(img)
    for k in range(6):
        x = (k * 230 + t * 10) % 1400 - 180
        cloud(img, cam, x, 180 + 60 * (k % 3), 0.8, hexc('#ffffff'))
    cols = ['#e0a07a', '#9cc0a4', '#e6c36f', '#a79ad0', '#d68f8f']
    xs = -80; i = 0
    while xs < W + 80:
        w_ = 260 + 80 * rnd(i, seed); h_ = 900 + 300 * rnd(i, seed + 1)
        building(img, cam, xs, xs + w_, 1300 - h_, 1300, hexc(cols[(i + seed) % 5]), t, seed * 7 + i, lit=0.2 if day else 0.6, win=(60, 80), gap=(34, 46), roof=False)
        # awning + door
        poly(img, cam, [(xs + 30, 1150), (xs + w_ - 30, 1150), (xs + w_ - 10, 1200), (xs + 10, 1200)], hexc(['#e9785f', '#5f9fb3', '#86b36b'][i % 3]), INK, 4)
        rect(img, cam, xs + w_ / 2 - 50, 1200, xs + w_ / 2 + 50, 1300, hexc('#6b4630'), INK, 4)
        xs += w_ + 10; i += 1
    rect(img, cam, -60, 1300, W + 60, 1360, hexc('#c9c2b6'), INK, 4)
    rect(img, cam, -60, 1360, W + 60, H + 60, hexc('#6f737a'))
    for k in range(6): rect(img, cam, k * 200 + 30, 1600, k * 200 + 140, 1616, hexc('#e8e2d0'))
    # lamp posts
    for lx in (120, 760):
        line(img, cam, (lx, 1340), (lx, 700), INK, 14); line(img, cam, (lx, 1340), (lx, 700), hexc('#4a4f5a'), 8)
        poly(img, cam, [(lx - 40, 700), (lx + 40, 700), (lx + 24, 660), (lx - 24, 660)], hexc('#4a4f5a'), INK, 4)
        if not day: soft(img, cam, (lx, 720), 180, hexc('#ffe39a'), 0.6)

_WINCITY = None
def apartment(img, cam, t, night=0.0, window_city=True):
    img[:] = lerpc(hexc('#efe2cc'), NIGHT, night * 0.6)
    for x in range(-40, W + 40, 120): rect(img, cam, x, -20, x + 60, 1400, lerpc(hexc('#e8d8bd'), NIGHT, night * 0.6))
    rect(img, cam, -60, 1400, W + 60, H + 60, lerpc(hexc('#b98a5e'), NIGHT, night * 0.5))
    for k in range(9): line(img, cam, (k * 140 - 40, 1400), (k * 140 - 200, H), lerpc(hexc('#a37650'), NIGHT, night * 0.5), 4)
    if window_city:
        rect(img, cam, 560, 260, 1000, 900, hexc('#7a5234'), INK, 8)
        x0, y0, x1, y1 = [int(v) for v in (*cam.p(584, 284), *cam.p(976, 876))]
        global _WINCITY
        if _WINCITY is None:
            tmp = np.zeros((H, W, 3), np.uint8); skyline(tmp, ID, 0.0, seed=1, house=True); _WINCITY = tmp
        if x1 > x0 and y1 > y0:
            img[y0:y1, x0:x1] = cv2.resize(_WINCITY[700:1720, 200:1080], (x1 - x0, y1 - y0))
        line(img, cam, (780, 284), (780, 876), hexc('#7a5234'), 12); line(img, cam, (584, 580), (976, 580), hexc('#7a5234'), 12)
        for sx in (-1, 1):
            poly(img, cam, [(780 + sx * 240, 230), (780 + sx * 200, 230), (780 + sx * 170, 940), (780 + sx * 250, 940)], hexc('#d96f5a'), INK, 5)
    # shelf + plant
    rect(img, cam, 80, 520, 420, 544, hexc('#8a5e3c'), INK, 5)
    for k, c in enumerate(('#6b9fd1', '#e9b949', '#d96f5a', '#8fbf7a')):
        rect(img, cam, 110 + k * 45, 420 - 20 * (k % 2), 146 + k * 45, 520, hexc(c), INK, 3)
    poly(img, cam, [(320, 520), (380, 520), (370, 460), (330, 460)], hexc('#c97b63'), INK, 4)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.45 + 0.05 * math.sin(t * 2 + k)
        poly(img, cam, [(350, 460), (350 + math.cos(a) * 90, 460 + math.sin(a) * 90), (350 + math.cos(a + 0.2) * 70, 460 + math.sin(a + 0.2) * 70)], hexc('#5f9f5a'), INK, 3)

def kitchen(img, cam, t, sun=0.0):
    img[:] = TILE
    for r in range(0, 1400, 70):
        for c in range(0, W + 70, 70):
            rect(img, cam, c - 35 * ((r // 70) % 2), r, c - 35 * ((r // 70) % 2) + 64, r + 64, TILE_L if (r // 70 + c // 70) % 2 else TILE)
    rect(img, cam, -60, 1400, W + 60, H + 60, hexc('#c9a27a'))
    for r in range(8):
        for c in range(9):
            rect(img, cam, c * 130 - 20 + (r % 2) * 65, 1400 + r * 70, c * 130 + 100 + (r % 2) * 65, 1462 + r * 70, hexc('#b98f66') if (r + c) % 2 else hexc('#c9a27a'))
    # window with curtains
    rect(img, cam, 360, 180, 760, 620, hexc('#ffffff'), INK, 8)
    rect(img, cam, 380, 200, 740, 600, hexc('#9fd6ee'), INK, 3)
    cloud(img, cam, 500 + 20 * math.sin(t * 0.5), 330, 0.7, hexc('#ffffff'))
    poly(img, cam, ellipse_pts(560, 640, 280, 70), hexc('#7fb36a'))
    line(img, cam, (560, 200), (560, 600), hexc('#ffffff'), 10); line(img, cam, (380, 400), (740, 400), hexc('#ffffff'), 10)
    for sx in (-1, 1):
        sw = 6 * math.sin(t * 1.2 + sx)
        poly(img, cam, [(560 + sx * 230, 160), (560 + sx * 120, 160), (560 + sx * 150 + sw, 520), (560 + sx * 250 + sw, 640)], hexc('#f3d36b'), INK, 5)
        for k in range(4): circle(img, cam, (560 + sx * (150 + k * 20), 260 + k * 90), 10, hexc('#e9785f'))
    rect(img, cam, 330, 160, 790, 176, hexc('#8a5e3c'), INK, 4)
    # counter + stove
    rect(img, cam, -60, 1000, W + 60, 1040, hexc('#e9e1d2'), INK, 6)
    rect(img, cam, -60, 1040, W + 60, 1400, hexc('#7fa38f'), INK, 6)
    for k in range(4):
        rect(img, cam, k * 280 + 20, 1080, k * 280 + 250, 1360, lerpc(hexc('#7fa38f'), CREAM, 0.12), INK, 4)
        circle(img, cam, (k * 280 + 230, 1220), 10, LID if 'LID' in globals() else GOLD, INK, 3)
    rect(img, cam, 620, 960, 1000, 1000, hexc('#3a3d46'), INK, 5)
    for k in range(2): poly(img, cam, ellipse_pts(700 + k * 200, 982, 70, 14), hexc('#555'), INK, 3) if False else poly(img, cam, ellipse_pts(700 + k * 200, 982, 70, 14), hexc('#555a63'), INK, 3)
    # pot with steam
    rect(img, cam, 820, 860, 980, 970, hexc('#c0c4cc'), INK, 6)
    rect(img, cam, 806, 846, 994, 866, hexc('#d6d9de'), INK, 5)
    line(img, cam, (790, 900), (820, 900), INK, 10); line(img, cam, (980, 900), (1010, 900), INK, 10)
    for k in range(5):
        ph = (t * 0.6 + k / 5) % 1
        soft(img, cam, (900 + 30 * math.sin(ph * 7 + k), 820 - ph * 300), 50 + 50 * ph, hexc('#ffffff'), 0.8 * (1 - ph))
    # spice jars
    for k in range(4):
        rect(img, cam, 80 + k * 70, 920, 130 + k * 70, 1000, hexc(['#e9785f', '#e9b949', '#8fbf7a', '#b884a8'][k]), INK, 3)
        rect(img, cam, 80 + k * 70, 906, 130 + k * 70, 922, hexc('#8a5e3c'), INK, 3)
    # wall clock
    cx, cy = 900, 300
    circle(img, cam, (cx, cy), 100, hexc('#ffffff'), INK, 7)
    for k in range(12):
        a = k * math.pi / 6
        line(img, cam, (cx + math.cos(a) * 80, cy + math.sin(a) * 80), (cx + math.cos(a) * 90, cy + math.sin(a) * 90), INK, 4)
    am = t * 0.6; ah = t * 0.05
    line(img, cam, (cx, cy), (cx + math.sin(am) * 72, cy - math.cos(am) * 72), INK, 6)
    line(img, cam, (cx, cy), (cx + math.sin(ah + 0.3) * 48, cy - math.cos(ah + 0.3) * 48), INK, 9)
    circle(img, cam, (cx, cy), 9, RED)
    if sun:
        def beam(L, s): poly(L, s(cam), [(380, 200), (740, 200), (1000, 1400), (200, 1400)], hexc('#fff3c9'))
        alpha_draw(img, beam, 0.18 * sun, (0, 200, W, 1400))

def rotary(img, cam, x, y, s, t, ring=0.0, lifted=0.0):
    j = ring * 6 * math.sin(t * 70)
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    X = lambda dx, dy: (x + dx + j, y + dy)
    rrect(img, c, *X(-110, -80), *X(110, 120), 40, hexc('#6f9f7a'), INK, 6)
    circle(img, c, X(0, 40), 70, hexc('#e9e1d2'), INK, 5)
    for k in range(10):
        a = -math.pi * 0.9 + k * math.pi * 1.5 / 9
        circle(img, c, (x + j + math.cos(a) * 48, y + 40 + math.sin(a) * 48), 11, hexc('#6f9f7a'), INK, 3)
    circle(img, c, X(0, 40), 18, hexc('#ffffff'), INK, 3)
    hy = -lifted * 260
    poly(img, c, [X(-150, -110 + hy), X(150, -110 + hy), X(130, -70 + hy), X(90, -80 + hy), X(-90, -80 + hy), X(-130, -70 + hy)], hexc('#5a8a66'), INK, 6)
    pts = [(x + j + 120 + 14 * math.sin(k * 1.2), y + 100 + k * 12) for k in range(20)]
    polyline(img, c, pts, hexc('#3b5a44'), 6)
    if ring > 0.05:
        for k in range(3):
            a = -0.9 + k * 0.4
            polyline(img, c, [(x + math.cos(a + d) * (180 + 20 * k) * 0 + x * 0 + math.cos(a) * 0 + x + 160 * math.cos(-0.6 + d), y - 60 + 160 * math.sin(-0.6 + d)) for d in np.linspace(0, 0.5, 6)], INK, 0) if False else None
        for sx in (-1, 1):
            for k in range(3):
                r_ = 190 + k * 40
                pts = [(x + sx * r_ * math.cos(a), y - 20 + r_ * math.sin(a)) for a in np.linspace(-0.5, 0.3, 8)]
                polyline(img, c, pts, INK, 7 * ring)

def smartphone(img, cam, x, y, s, t, mode='call', glow=1.0, label='VÓ ❤'):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 120, y - 230, x + 120, y + 230, 34, INK, INK, 0)
    scr = hexc('#2f6f73') if mode == 'call' else hexc('#1f2333')
    rrect(img, c, x - 106, y - 214, x + 106, y + 214, 26, lerpc(hexc('#11131c'), scr, glow), None, 0)
    rrect(img, c, x - 30, y - 206, x + 30, y - 192, 7, INK)
    if mode == 'call':
        circle(img, c, (x, y - 90), 52, hexc('#9b7fc0'), CREAM, 4)
        heart(img, c, x, y - 92, 24, CREAM, 3)
        text(img, 'vó', *c.p(x, y - 10), 'black', 44, CREAM, 0, scale=c.z)
        text(img, 'chamando...', *c.p(x, y + 30), 'semi', 26, CREAM, 0, scale=c.z)
        for sx, col in ((-1, hexc('#e3473d')), (1, hexc('#3fbf6a'))):
            circle(img, c, (x + sx * 55, y + 140), 32, col, INK, 3)
    else:
        text(img, '12:00', *c.p(x, y - 110), 'black', 64, CREAM, 0, scale=c.z)
        text(img, 'domingo', *c.p(x, y - 55), 'semi', 28, CREAM, 0, scale=c.z)
        rrect(img, c, x - 86, y + 10, x + 86, y + 70, 14, hexc('#2e3448'))
        text(img, '0 chamadas', *c.p(x, y + 40), 'xbold', 26, hexc('#c8cbd6'), 0, scale=c.z)

def calendar_page(img, cam, x, y, s, day, label, flip=0.0, col=None):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    sy = abs(math.cos(flip * math.pi)) if flip else 1.0
    def Y(v): return y + (v - y) * sy
    rrect(img, c, x - 230, Y(y - 260), x + 230, Y(y + 260), 30, PAPER, INK, 7)
    rect(img, c, x - 230, Y(y - 260), x + 230, Y(y - 140), col or hexc('#2f6f73'), INK, 7)
    for k in range(4): circle(img, c, (x - 150 + k * 100, Y(y - 260)), 16, hexc('#c0c4cc'), INK, 4)
    if sy > 0.3:
        text(img, label, *c.p(x, Y(y - 200)), 'black', 54, CREAM, 0, scale=c.z * sy if False else c.z)
        text(img, str(day), *c.p(x, Y(y + 40)), 'black', 220, INK, 0, scale=c.z)

def kiosk(img, cam, t):
    street(img, cam, t, seed=4, day=True)
    x0, x1 = 160, 920
    rect(img, cam, x0, 640, x1, 1340, hexc('#3f7a5a'), INK, 7)
    for k in range(9):
        xa = x0 - 30 + k * (x1 - x0 + 60) / 9
        poly(img, cam, [(xa, 560), (xa + (x1 - x0 + 60) / 9, 560), (xa + (x1 - x0 + 60) / 9, 640), (xa, 640)], RED if k % 2 == 0 else CREAM, INK, 4)
    rect(img, cam, x0 - 40, 520, x1 + 40, 560, hexc('#2f5a43'), INK, 6)
    rrect(img, cam, 300, 420, 780, 520, 18, CREAM, INK, 6)
    text(img, 'TESOURAS', *cam.p(540, 470), 'black', 62, INK, 0)
    rect(img, cam, x0 + 30, 680, x1 - 30, 1000, hexc('#1f3b2c'), INK, 5)
    # rack of tiny scissors
    for r in range(2):
        line(img, cam, (x0 + 40, 740 + r * 140), (x1 - 40, 740 + r * 140), hexc('#b7bcc4'), 6)
        for k in range(7):
            sx = x0 + 90 + k * 95; sy = 760 + r * 140
            sw = 0.15 * math.sin(t * 2 + k + r)
            scissors(img, cam, sx, sy + 30, 0.42, sw, 0.25 + 0.1 * math.sin(t * 3 + k))
    rrect(img, cam, 700, 1050, 900, 1150, 14, PAPER, INK, 5)
    text(img, 'só um', *cam.p(800, 1082), 'xbold', 34, INK, 0)
    text(img, 'DEPOIS', *cam.p(800, 1124), 'black', 40, RED, 0)

def scissors(img, cam, x, y, s, rot=0.0, open_=0.3, col=None):
    col = col or hexc('#d6dbe3')
    for sgn in (-1, 1):
        a = rot + sgn * open_ * 0.5
        ca, sa = math.cos(a), math.sin(a)
        T = lambda px, py: (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
        poly(img, cam, [T(-8 * sgn, 0), T(6 * sgn, -150), T(18 * sgn, -150), T(10 * sgn, 0)], col, INK, max(2, 4 * s))
        c = T(-20 * sgn, 40)
        circle(img, cam, c, 30 * s, None or hexc('#e3473d') if False else RED, INK, max(2, 4 * s))
        circle(img, cam, c, 16 * s, hexc('#1f3b2c') if False else CREAM)
    circle(img, cam, (x, y), 6 * s + 2, INK)

def subway(img, cam, t, gray=0.0):
    img[:] = hexc('#cfd5dc')
    for k in range(3):
        x0 = 60 + k * 340
        rrect(img, cam, x0, 260, x0 + 280, 760, 30, hexc('#20242e'), INK, 7)
        ph = (t * 900 + k * 300) % 1400
        for j in range(3):
            lx = x0 + 300 - (ph + j * 460) % 1400 * 0.25
            if x0 + 10 < lx < x0 + 270:
                line(img, cam, (lx, 300), (lx - 60, 300), hexc('#ffe39a'), 8)
                line(img, cam, (lx + 30, 700), (lx - 50, 700), hexc('#ffe39a'), 6)
    rect(img, cam, -60, 230, W + 60, 250, hexc('#9aa3ad'), INK, 4)
    rect(img, cam, -60, 120, W + 60, 140, hexc('#9aa3ad'), INK, 4)
    for k in range(5):
        line(img, cam, (k * 240 + 60, 140), (k * 240 + 60, 200 + 20 * math.sin(t * 2 + k)), INK, 3)
        circle(img, cam, (k * 240 + 60, 215 + 20 * math.sin(t * 2 + k)), 18, None or hexc('#e9e1d2'), INK, 4)
    rect(img, cam, -60, 1180, W + 60, 1260, hexc('#e9785f'), INK, 6)
    rect(img, cam, -60, 1260, W + 60, 1330, hexc('#b85a48'), INK, 6)
    rect(img, cam, -60, 1330, W + 60, H + 60, hexc('#8b9099'))
    for px in (300, 780):
        line(img, cam, (px, 0), (px, 1330), INK, 22); line(img, cam, (px, 0), (px, 1330), hexc('#d6d9de'), 14)

# ---------------- scenes ----------------
def _city_threads(img, cam, t, tl, thick=1.0):
    pairs = [((110, 1330), (520, 1240)), ((330, 1480), (760, 1400)), ((520, 1240), (960, 1330)), ((110, 1600), (560, 1560)), ((700, 1600), (1000, 1500)),
             ((330, 1480), (110, 1600)), ((760, 1400), (960, 1330))]
    for i, (a, b) in enumerate(pairs):
        q = clamp((tl + 0.6 - i * 0.12) / 0.5) if tl < 99 else 1
        if q <= 0: continue
        bb = (lerp(a[0], b[0], q), lerp(a[1], b[1], q))
        thread(img, cam, a, bb, (5 + 3 * (i % 3)) * thick, t + i, sag=60 + 30 * (i % 2), pulses=(((t * 0.4 + i * 0.3) % 1.4),), seed=i)
    for a, b in pairs:
        for p in (a, b):
            knot(img, cam, p, 9, t, 0.8)

def sc_city(img, t, sh, ctx):
    D = ctx['D']; mode = sh['params'].get('mode', 'open')
    tl = t - D if mode == 'end' else t
    cam = cam3(tl, 1, amp=1.0)
    skyline(img, cam, tl, seed=0)
    _city_threads(img, cam, tl, 99)
    for k in range(7):
        ph = (tl * 0.25 + k / 7) % 1
        sparkle(img, cam, 120 + k * 140, 900 - ph * 500, 12 * math.sin(math.pi * ph), GOLDL)

def sc_people(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 2)
    street(img, cam, t, seed=1, day=False)
    P = [(150, 1560, 4.6, LADY, 1), (420, 1640, 5.2, BOY, -1), (690, 1580, 4.4, DAD, 1), (950, 1660, 5.4, BAKER, -1)]
    pos = []
    for i, (x, y, u, cols, f) in enumerate(P):
        x2 = x + 40 * math.sin(t * 0.8 + i)
        person(img, cam, x2, y - abs(math.sin(t * 5 + i)) * 6, u, t, cols=cols, pose='idle', face=f, look=0.4, mouth='smile', headband=False, blink_seed=i, wind=0, age=0.5 if i == 2 else 0)
        pos.append(chest(cam, x2, y - abs(math.sin(t * 5 + i)) * 6, u, f))
    links = [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3)]
    for k, (a, b) in enumerate(links):
        q = ease_out(seg(t, 0.1 + k * 0.18, 0.6 + k * 0.18))
        if q <= 0: continue
        pa, pb = pos[a], pos[b]
        thread(img, cam, pa, (lerp(pa[0], pb[0], q), lerp(pa[1], pb[1], q)), 6 + 2 * (k % 2), t + k, sag=-120 - 60 * (k % 2), seed=k, pulses=((t * 0.5 + k * 0.2) % 1.3,))
    for p in pos: knot(img, cam, p, 10, t)

def sc_macro(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 3)
    img[:] = vgrad(hexc('#2b3157'), hexc('#5a4a7a'))
    soft(img, cam, (540, 1000), 900, hexc('#9b6fb0'), 0.4)
    u = 20.0
    boy(img, cam, 470, 2700, u, t, pose='none', face=1, look=0.5, mouth='neutral', blink_seed=2, wind=0)
    c = chest(cam, 470, 2700, u, 1)
    q = ease_out(seg(t, 0.15, 0.9))
    knot(img, cam, c, 26 + 6 * math.sin(t * 4), t, 1.0)
    thread(img, cam, c, (lerp(c[0], 1300, q), lerp(c[1], 700, q)), 14, t, sag=60, pulses=((t * 0.7) % 1.2, (t * 0.7 + 0.5) % 1.2))
    tx = sh['events'].get('txt', 0.9)
    if t > tx:
        text(img, 'um fio dourado', *cam.p(540, 380), 'bold_it', 74, GOLDL, 8, INK, scale=back_out(seg(t, tx, tx + 0.25)))

def sc_balcony(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 4)
    sky(img, '#3a3f78', '#c97b9a', '#ffc28a')
    building(img, cam, -80, 380, 300, H + 60, hexc('#c97b63'), t, 11, lit=0.5, win=(70, 90))
    building(img, cam, 700, 1160, 420, H + 60, hexc('#7fa38f'), t, 12, lit=0.5, win=(70, 90))
    for (x0, x1, y), (px, f, who) in (((-20, 400, 1180), (230, 1, 'boy')), ((680, 1100, 1300), (850, -1, 'vo'))):
        rect(img, cam, x0, y, x1, y + 30, hexc('#8b9099'), INK, 5)
        if who == 'boy': boy(img, cam, px, y, 4.8, t, pose='idle', face=f, look=0.3, mouth='smile', blink_seed=1, wind=0)
        else: vovo(img, cam, px, y, 4.6, t, pose='idle', face=f, look=0.3, mouth='smile', blink_seed=5, wind=0)
        for k in range(8): line(img, cam, (x0 + 20 + k * 52, y + 30), (x0 + 20 + k * 52, y + 200), INK, 6)
        rect(img, cam, x0, y + 190, x1, y + 214, hexc('#8b9099'), INK, 5)
    a = chest(cam, 230, 1180, 4.8, 1); b = chest(cam, 850, 1300, 4.6, -1)
    q = ease_io(seg(t, 0.1, D - 0.1))
    thread(img, cam, a, b, 10, t, sag=140, pulses=(q,))
    knot(img, cam, a, 10, t); knot(img, cam, b, 10, t)
    if q > 0.95: heart(img, cam, b[0], b[1] - 60 - 60 * seg(q, 0.95, 1), 26, GLOWS[1], 3)

def sc_cafe(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 5)
    img[:] = hexc('#f3e3c6')
    for x in range(-40, W + 40, 160): rect(img, cam, x, -20, x + 80, 1200, hexc('#ead6b4'))
    rect(img, cam, 80, 220, 1000, 620, hexc('#5c3d27'), INK, 6)
    text(img, 'CAFÉ', *cam.p(540, 300), 'black', 70, CREAM, 0)
    for k in range(5):
        rect(img, cam, 130 + k * 170, 380, 230 + k * 170, 560, hexc(['#e9b949', '#d96f5a', '#8fbf7a', '#9fd0e6', '#b884a8'][k]), INK, 4)
    for k in range(3):
        line(img, cam, (240 + k * 300, 0), (240 + k * 300, 120), INK, 4)
        poly(img, cam, [(200 + k * 300, 120), (280 + k * 300, 120), (300 + k * 300, 170), (180 + k * 300, 170)], hexc('#e9785f'), INK, 4)
        soft(img, cam, (240 + k * 300, 200), 120, hexc('#ffe39a'), 0.5)
    rect(img, cam, -60, 1200, W + 60, H + 60, hexc('#b98a5e'))
    L_, R_ = (300, 1560, 6.6, LADY, 1), (780, 1560, 6.6, BOY, -1)
    talk = math.sin(t * 9) > 0
    person(img, cam, 300, 1560, 6.6, t, cols=LADY, pose='idle', face=1, look=0.5, mouth='smile' if talk else 'neutral', headband=False, blink_seed=3, wind=0, nod=0.04 * math.sin(t * 6))
    boy(img, cam, 780, 1560, 6.6, t, pose='idle', face=-1, look=0.5, mouth='neutral' if talk else 'smile', blink_seed=4, wind=0, nod=0.04 * math.sin(t * 6 + 1))
    rect(img, cam, 260, 1240, 820, 1280, hexc('#ffffff'), INK, 5)
    line(img, cam, (540, 1280), (540, 1560), INK, 12)
    for cx in (400, 680):
        rect(img, cam, cx - 30, 1180, cx + 30, 1240, hexc('#ffffff'), INK, 4)
        for k in range(2):
            ph = (t * 0.7 + k / 2 + cx) % 1
            soft(img, cam, (cx + 10 * math.sin(ph * 6), 1160 - ph * 120), 30, hexc('#ffffff'), 0.7 * (1 - ph))
    a = chest(cam, 300, 1560, 6.6, 1); b = chest(cam, 780, 1560, 6.6, -1)
    w_ = lerp(4, 22, ease_io(seg(t, 0.2, D - 0.2)))
    thread(img, cam, a, b, w_, t, sag=50, glow=0.6 + 0.6 * seg(t, 0.2, D), pulses=((t * 0.8) % 1.2, (t * 0.8 + 0.6) % 1.2))
    knot(img, cam, a, 8 + w_ / 3, t); knot(img, cam, b, 8 + w_ / 3, t)
    for k in range(4):
        ph = (t * 0.9 + k / 4) % 1
        x = lerp(380, 700, (k % 2)) ; y = 860 - ph * 260
        if k % 2: text(img, 'haha', *cam.p(x, y), 'bold_it', 44, CREAM, 6, INK, alpha=math.sin(math.pi * ph))
        else: heart(img, cam, x, y, 24 * math.sin(math.pi * ph), GLOWS[1], 3)

def sc_decline(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 6); ev = sh['events']
    apartment(img, cam, t, night=0.4)
    rrect(img, cam, 120, 1150, 760, 1330, 40, hexc('#5f8f8a'), INK, 6)
    rrect(img, cam, 100, 1060, 220, 1350, 40, hexc('#5f8f8a'), INK, 6)
    boy(img, cam, 420, 1520, 7.6, t, pose='none', face=1, look=0.9, mouth='neutral', blink_seed=4, wind=0)
    hl, hr = arms(img, cam, 420, 1520, 7.6, (0.3, 0.2), (1.25, 1.4), 1)
    k = t - ev['decline']
    smartphone(img, cam, hr[0] + 60, hr[1] - 100, 0.75, t, 'call', glow=1.0 if k < 0 else clamp(1 - k / 0.3))
    if k < 0:
        rays(img, cam, hr[0] + 60, hr[1] - 100, 220, 250, 10, CREAM, 4) if (t * 6) % 1 < 0.5 else None
    c = chest(cam, 420, 1520, 7.6, 1)
    w_ = 14 if k < 0 else lerp(14, 6, ease_out(clamp(k / 0.25)))
    vib = 0 if k < 0 else 30 * math.exp(-k * 4)
    thread(img, cam, c, (1150, 640), w_, t, sag=80, vib=vib)
    knot(img, cam, c, 10, t)
    if 0 < k < 0.6:
        text(img, 'tóing!', *cam.p(860, 700), 'bold_it', 64, GOLDL, 8, INK, scale=back_out(k / 0.14))
    q = seg(t, ev['say'], ev['say'] + 0.2)
    if q > 0: speech(img, cam, 'depois eu ligo.', 400, 620, back_out(q), 52, CREAM, tail=(430, 740))

def sc_kiosk(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 7)
    kiosk(img, cam, t)
    zé(img, cam, 540, 1700, 6.4, t, face=1, look=0.6, mouth='smile', arm=((-0.1, 0.0), (2.4 + 0.3 * math.sin(t * 6), 0.4)))
    rect(img, cam, 160, 1340, 920, 1380, hexc('#2f5a43'), INK, 6)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        x = 100 + k * 400 + ph * 200; y = 1500 - abs(math.sin(ph * 12)) * 30
        poly(img, cam, ellipse_pts(x, y, 34, 24), hexc('#9aa3ad'), INK, 4)
        circle(img, cam, (x + 28, y - 18), 14, hexc('#9aa3ad'), INK, 3)
        poly(img, cam, [(x + 40, y - 20), (x + 54, y - 16), (x + 40, y - 12)], hexc('#e9b949'), INK, 2)

def sc_snip(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 8)
    kiosk(img, cam, t)
    def d(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#1a1d2a'))
    alpha_draw(img, d, 0.35)
    zé(img, cam, 440, 2900, 19.0, t, face=1, look=0.8, mouth='smile', wink=0.8 < t < 1.1)
    op = 0.5 + 0.5 * math.cos(min(t, 1.6) * 9)
    scissors(img, cam, 860, 1200, 1.5, -0.5, 0.15 + 0.5 * op)
    circle(img, cam, (935, 1370), 70, SKIN, INK, 7)
    for k in range(3):
        if 0 < (t * 9 / (2 * math.pi) - k) < 0.3 and t < 1.6:
            text(img, 'snip!', *cam.p(820, 880), 'black', 76, CREAM, 9, INK)

def sc_rope(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 9)
    apartment(img, cam, t, night=0.15)
    boy(img, cam, 360, 1560, 7.4, t, pose='idle', face=1, look=0.6, mouth='smile', blink_seed=4, wind=0)
    c = chest(cam, 360, 1560, 7.4, 1)
    thread(img, cam, c, (900, 700), 26, t, sag=40, glow=1.3, pulses=((t * 0.6) % 1.2, (t * 0.6 + 0.4) % 1.2, (t * 0.6 + 0.8) % 1.2))
    knot(img, cam, c, 18, t)
    for k in range(4):
        thread(img, cam, (c[0] + 4, c[1] + 10 + k * 6), (130 - k * 20, 1100 + k * 60), 3, t + k, sag=30, glow=0.3, seed=k + 5)
    if t > 0.8:
        rrect(img, cam, 620, 1000, 1020, 1100, 20, PAPER, INK, 5)
        text(img, 'vó ❤', *cam.p(820, 1050), 'black', 56, INK, 0, scale=back_out(seg(t, 0.8, 1.0)))

def sc_sunday(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 10)
    img[:] = vgrad(hexc('#fff3dc'), hexc('#f6d9a8'))
    soft(img, cam, (540, 700), 800, hexc('#ffe39a'), 0.6)
    rays(img, cam, 540, 900, 380, 900, 16, hexc('#fff3c9'), 18)
    days = [(3, 'DOMINGO'), (10, 'DOMINGO'), (17, 'DOMINGO')]
    per = D / 3
    i = min(2, int(t / per)); k = t - i * per
    calendar_page(img, cam, 540, 950, 1.5, days[i][0], days[i][1], col=hexc('#2f6f73'))
    if k < 0.25 and i > 0:
        calendar_page(img, cam, 540, 950 - k * 1800, 1.5, days[i - 1][0], days[i - 1][1], col=hexc('#2f6f73'))

def sc_vo_call(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 11); ev = sh['events']
    kitchen(img, cam, t, sun=0.6)
    rotary(img, cam, 250, 760, 1.0, t, ring=0, lifted=1.0)
    vovo(img, cam, 520, 1640, 8.2, t, pose='none', face=-1, look=0.6, mouth='smile', blink_seed=5, wind=0)
    hl, hr = arms(img, cam, 520, 1640, 8.2, (0.2, 0.1), (2.3, 2.0), -1)
    R = Rig(cam, 520, 1640, 8.2, -1)
    ear = R.w(-4, -96)
    rrect(img, cam, ear[0] - 40, ear[1] - 70, ear[0] + 20, ear[1] + 70, 20, hexc('#5a8a66'), INK, 5)
    pts = [(lerp(ear[0], 250, k / 24) + 10 * math.sin(k * 1.4), lerp(ear[1] + 60, 870, k / 24) + 40 * math.sin(math.pi * k / 24)) for k in range(25)]
    polyline(img, cam, pts, hexc('#3b5a44'), 6)
    q = seg(t, ev['v0'] - 0.05, ev['v0'] + 0.15) * (1 - seg(t, ev['v1'] + 0.3, ev['v1'] + 0.5))
    if q > 0:
        speech(img, cam, 'já almoçou, meu filho?', 560, 430, back_out(min(1, q)), 50, hexc('#fff3c9'), tail=(600, 560))
    c = chest(cam, 520, 1640, 8.2, -1)
    thread(img, cam, c, (1200, 900), 16, t, sag=60, pulses=((t * 0.6) % 1.2,))
    knot(img, cam, c, 12, t)

def sc_office(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 13)
    img[:] = hexc('#dfe6ec')
    for k in range(4):
        rect(img, cam, 80 + k * 260, 180, 280 + k * 260, 520, hexc('#c6d3de'), INK, 4)
        for j in range(4): line(img, cam, (100 + k * 260, 230 + j * 70), (260 + k * 260, 230 + j * 70), hexc('#a9b8c6'), 6)
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#9aa3ad'))
    rect(img, cam, 40, 1100, 1040, 1150, hexc('#8a6a4f'), INK, 6)
    rect(img, cam, 100, 1150, 140, 1600, hexc('#6f543e'), INK, 5); rect(img, cam, 940, 1150, 980, 1600, hexc('#6f543e'), INK, 5)
    rrect(img, cam, 560, 760, 960, 1040, 16, INK, INK, 0)
    rect(img, cam, 580, 780, 940, 1020, hexc('#2f6f73'))
    for k in range(6):
        hh = 40 + 120 * abs(math.sin(k * 1.7 + t * 2))
        rect(img, cam, 610 + k * 54, 1000 - hh, 640 + k * 54, 1000, hexc('#9fe0c0'))
    rect(img, cam, 740, 1040, 780, 1100, INK)
    for k in range(5):
        x = 140 + 30 * math.sin(k * 3 + t * 2); y = 1100 - k * 26
        poly(img, cam, [(x, y), (x + 220, y - 6), (x + 224, y + 20), (x + 4, y + 26)], PAPER, INK, 3)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        x = 120 + ph * 900; y = 400 + 200 * math.sin(ph * 6 + k)
        poly(img, cam, [(x, y), (x + 80, y + 20 * math.sin(t * 8 + k)), (x + 70, y + 90), (x - 10, y + 70)], PAPER, INK, 3)
    boy(img, cam, 440, 1560, 7.2, t, pose='none', face=1, look=0.8, mouth='neutral', blink_seed=4, wind=0, head_down=0.1)
    arms(img, cam, 440, 1560, 7.2, (0.4, 0.6), (2.3, 2.2), 1)
    R = Rig(cam, 440, 1560, 7.2, 1); ear = R.w(10, -96)
    rrect(img, cam, ear[0] - 10, ear[1] - 60, ear[0] + 30, ear[1] + 60, 12, INK, INK, 0)
    c = chest(cam, 440, 1560, 7.2, 1)
    thread(img, cam, c, (-200, 800), 10, t, sag=60)
    knot(img, cam, c, 9, t)

def sc_busy(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 14); ev = sh['events']
    sc_office(img, t + 3, sh, ctx)
    cam = cam3(t + 3, 13)
    if t > 0.05:
        speech(img, cam, 'tô ocupado, vó.', 560, 520, back_out(seg(t, 0.05, 0.25)) * (1 - seg(t, ev['bye'] - 0.2, ev['bye'])), 54, CREAM, tail=(520, 650))
    k = t - ev['bye']
    if k > 0:
        speech(img, cam, 'depois eu ligo.', 560, 520, back_out(seg(k, 0, 0.2)), 54, CREAM, tail=(520, 650))
        c = chest(cam, 440, 1560, 7.2, 1)
        if k > 0.4:
            thread(img, cam, c, (-200, 800), lerp(10, 5, clamp((k - 0.4) / 0.2)), t, sag=60, vib=26 * math.exp(-(k - 0.4) * 4), glow=0.6)
            if k < 1.0: text(img, 'tóing!', *cam.p(220, 820), 'bold_it', 60, GOLDL, 8, INK)

def sc_crossout(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 15)
    img[:] = vgrad(hexc('#fbf2e0'), hexc('#eedcbd'))
    rrect(img, cam, 90, 280, 990, 1240, 30, PAPER, INK, 7)
    rect(img, cam, 90, 280, 990, 400, hexc('#2f6f73'), INK, 7)
    text(img, 'DOMINGOS', *cam.p(540, 340), 'black', 64, CREAM, 0)
    lab = 'DSTQQSS'
    for c in range(7):
        text(img, lab[c], *cam.p(160 + c * 127, 450), 'black', 40, RED if c == 0 else INK, 0)
    for r in range(5):
        for c in range(7):
            x = 100 + c * 127; y = 490 + r * 145
            rect(img, cam, x, y, x + 120, y + 138, hexc('#fffaf0') if c else hexc('#fde3dc'), hexc('#d9cdb8'), 3)
            text(img, str(r * 7 + c + 1), *cam.p(x + 30, y + 30), 'xbold', 30, INK, 0)
            if c == 0:
                k = t - (0.1 + r * (D - 0.4) / 5)
                if k > 0:
                    s = back_out(min(1, k / 0.14), 2.0)
                    cc = Cam(s, cam.ox, cam.oy, x + 60, y + 70)
                    line(img, cc, (x + 20, y + 20), (x + 100, y + 118), RED, 14); line(img, cc, (x + 100, y + 20), (x + 20, y + 118), RED, 14)
    n = sum(1 for r in range(5) if t > 0.1 + r * (D - 0.4) / 5)
    thread(img, cam, (-60, 1450), (W + 60, 1420), lerp(18, 4, n / 5), t, sag=40, vib=14 * math.exp(-((t - 0.1) % ((D - 0.4) / 5)) * 6), fray=n / 5)

def sc_thin(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 16)
    skyline(img, cam, t, seed=3, house=True)
    q = ease_io(seg(t, 0.1, D - 0.1))
    w_ = lerp(22, 3, q)
    thread(img, cam, (-40, 1300), (860, 1210), w_, t, sag=-160, glow=1 - 0.7 * q, fray=q, pulses=((t * 0.5) % 1.2,) if q < 0.5 else ())
    for k in range(int(q * 8)):
        ph = (t * 0.8 + k / 8) % 1
        x = 100 + k * 90; y = 1150 + ph * 300
        line(img, cam, (x, y), (x + 20, y + 30), GOLDT, 3)

def sc_needle(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 17)
    img[:] = vgrad(hexc('#f3e3c6'), hexc('#e6cfa6'))
    for r in range(0, H, 60):
        line(img, cam, (-40, r), (W + 40, r + 30), hexc('#ead6b4'), 18)
    # sewing tin
    poly(img, cam, ellipse_pts(540, 1400, 460, 160), hexc('#3f63b8'), INK, 7)
    poly(img, cam, ellipse_pts(540, 1380, 420, 130), hexc('#2b4a8f'), INK, 4)
    for k in range(9):
        a = k * 0.7; r = 120 + 140 * rnd(k, 4)
        x = 540 + math.cos(a) * r * 1.6; y = 1380 + math.sin(a) * r * 0.45
        circle(img, cam, (x, y), 26, hexc(['#e9b949', '#d96f5a', '#8fbf7a', '#ffffff'][k % 4]), INK, 4)
        for j in range(4): circle(img, cam, (x + (j % 2) * 12 - 6, y + (j // 2) * 12 - 6), 3, INK)
    # spool
    rect(img, cam, 160, 700, 360, 1060, hexc('#e9785f'), INK, 6)
    for k in range(16): line(img, cam, (160, 712 + k * 22), (360, 718 + k * 22), lerpc(hexc('#e9785f'), INK, 0.2), 3)
    rect(img, cam, 140, 670, 380, 710, hexc('#c9a27a'), INK, 6); rect(img, cam, 140, 1050, 380, 1090, hexc('#c9a27a'), INK, 6)
    # needle
    nx = 760; ny = 900
    poly(img, cam, [(nx - 14, 380), (nx + 14, 380), (nx + 8, 1240), (nx, 1290), (nx - 8, 1240)], hexc('#d6dbe3'), INK, 5)
    poly(img, cam, ellipse_pts(nx, 450, 6, 40), hexc('#f3e3c6'), INK, 3)
    q = ease_out(seg(t, 0.1, 0.8))
    polyline(img, cam, [(360, 880), (520, 700 + 40 * math.sin(t * 2)), (nx, 450)], hexc('#e9785f'), 4)
    pts = thread(img, cam, (W + 60, 560), (lerp(W + 60, nx + 4, q), lerp(560, 452, q)), 3.5, t, sag=50, glow=0.8)
    if t > 0.8:
        text(img, '=', *cam.p(560, 560), 'black', 90, INK, 0, alpha=seg(t, 0.8, 1.0))

def sc_waiting(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 18)
    kitchen(img, cam, t * 0.3 + 20, sun=0.9)
    rotary(img, cam, 250, 760, 1.0, t, ring=0, lifted=0)
    rect(img, cam, 560, 1240, 1000, 1290, hexc('#8a5e3c'), INK, 6)
    vovo(img, cam, 760, 1640, 7.6, t, pose='idle', face=-1, look=0.9, mouth='neutral', blink_seed=5, wind=0, head_down=0.1)
    k = int(t * 2)
    text(img, 'tic', *cam.p(1000, 470 + 12 * (k % 2)), 'bold_it', 40, INK, 0, alpha=0.6 if (t * 2) % 1 < 0.5 else 0)
    for j in range(6):
        ph = (t * 0.2 + j / 6) % 1
        circle(img, cam, (300 + j * 120, 500 + ph * 800), 4, hexc('#fff3c9'))

def sc_silent(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 19)
    img[:] = hexc('#8a6a4f')
    for k in range(12): line(img, cam, (-60, k * 170 + 20), (W + 60, k * 170 + 60), hexc('#7f6047'), 10)
    soft(img, cam, (540, 900), 700, hexc('#1f2333'), 0.3)
    smartphone(img, cam, 540, 900, 2.2, t, 'silent', glow=0.9)
    rect(img, cam, 800, 1450, 1000, 1700, hexc('#ffffff'), INK, 6)
    poly(img, cam, ellipse_pts(900, 1450, 100, 26), hexc('#5c3d27'), INK, 5)
    for k in range(2):
        ph = (t * 0.5 + k / 2) % 1
        soft(img, cam, (900 + 10 * math.sin(ph * 6), 1400 - ph * 160), 40, hexc('#ffffff'), 0.5 * (1 - ph))
    poly(img, cam, ellipse_pts(1000, 1560, 40, 60), hexc('#ffffff'), INK, 6)
    thread(img, cam, (60, 1900), (60, -100), 3, t, sag=60, glow=0.4, fray=0.6)

def sc_run(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 20)
    off = t * 1100
    img[:] = vgrad(hexc('#8fcbe8'), hexc('#fde9c8'))
    cols = ['#e0a07a', '#9cc0a4', '#e6c36f', '#a79ad0', '#d68f8f']
    for i in range(-1, 9):
        x = i * 300 - (off % 300); j = i + int(off // 300)
        h_ = 700 + 300 * rnd(j, 3)
        building(img, cam, x, x + 280, 1300 - h_, 1300, hexc(cols[j % 5]), t, j, lit=0.2, win=(60, 80), gap=(34, 46), roof=False)
    rect(img, cam, -60, 1300, W + 60, 1360, hexc('#c9c2b6'), INK, 4)
    rect(img, cam, -60, 1360, W + 60, H + 60, hexc('#6f737a'))
    for k in range(8):
        x = k * 200 - (off * 1.3 % 200)
        rect(img, cam, x, 1600, x + 110, 1616, hexc('#e8e2d0'))
    bob = abs(math.sin(t * 16)) * 26
    x = 500; y = 1640 - bob
    boy(img, cam, x, y, 7.0, t, pose='none', face=1, look=0.2, mouth='firm', blink_seed=4, wind=1.0, hunch=0.4)
    sw = math.sin(t * 16)
    arms(img, cam, x, y, 7.0, (sw * 1.4, 1.2), (-sw * 1.4, 1.2), 1)
    for k in range(7):
        a = t * 30 + k * 0.9
        poly(img, cam, ellipse_pts(x - 10 + math.cos(a) * 80, 1560 + math.sin(a) * 60, 110, 70), hexc('#e8e2d0'), INK, 4)
    for k in range(4):
        ph = (t * 2 + k / 4) % 1
        soft(img, cam, (x - 150 - ph * 300, 1600 - ph * 60), 60 + 60 * ph, hexc('#e8e2d0'), 0.8 * (1 - ph))
    for k in range(6):
        y2 = 1000 + k * 90
        line(img, cam, (x - 200 - k * 30, y2), (x - 420 - k * 40, y2), INK, 5)
    c = chest(cam, x, y, 7.0, 1)
    thread(img, cam, c, (1300, 900), 3, t, sag=40, glow=0.6, fray=0.6)
    knot(img, cam, c, 8, t)

def sc_hand(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 21)
    off = t * 300
    img[:] = vgrad(hexc('#8fcbe8'), hexc('#fde9c8'))
    for i in range(-1, 7):
        x = i * 360 - (off % 360); j = i + int(off // 360)
        building(img, cam, x, x + 340, 300, 1500, hexc(['#e0a07a', '#9cc0a4', '#e6c36f', '#a79ad0'][j % 4]), t, j + 40, lit=0.2, win=(60, 80), gap=(34, 46), roof=False)
    cv2.GaussianBlur(img, (0, 0), 7, dst=img)
    def d(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#2b3157'))
    alpha_draw(img, d, 0.2)
    bob = 20 * math.sin(t * 14)
    limb(img, cam, (-100, 1700), (430, 1180 + bob), BOY[0], 150, 8)
    circle(img, cam, (480, 1150 + bob), 110, SKIN, INK, 8)
    for k in range(4):
        limb(img, cam, (470 + k * 10, 1080 + k * 40 + bob), (580, 1070 + k * 46 + bob), SKIN, 46, 6)
    thread(img, cam, (560, 1140 + bob), (W + 80, 700), 3, t, sag=50, glow=1.0, fray=0.8, pulses=((t * 0.5) % 1.2,))
    thread(img, cam, (430, 1150 + bob), (300, 1500 + bob), 2.5, t, sag=20, glow=0.3, seed=4)

def _house_front(img, cam, t, door=0.0):
    img[:] = vgrad(hexc('#9fd6ee'), hexc('#fdf0d0'))
    soft(img, cam, (900, 240), 300, hexc('#fff3c9'), 0.8)
    rect(img, cam, -60, 1500, W + 60, H + 60, hexc('#9cbf6a'))
    rect(img, cam, 80, 380, 1000, 1500, hexc('#f1d9b5'), INK, 8)
    poly(img, cam, [(30, 400), (1050, 400), (540, 120)], hexc('#b8574a'), INK, 8)
    for k in range(6): line(img, cam, (60 + k * 160, 400 - k * 0), (540, 130), lerpc(hexc('#b8574a'), INK, 0.2), 3)
    for wx in (150, 760):
        rect(img, cam, wx, 640, wx + 180, 880, hexc('#ffe39a'), INK, 6)
        line(img, cam, (wx + 90, 640), (wx + 90, 880), INK, 5); line(img, cam, (wx, 760), (wx + 180, 760), INK, 5)
        rect(img, cam, wx - 20, 880, wx + 200, 920, hexc('#8a5e3c'), INK, 5)
        for k in range(5): circle(img, cam, (wx + 10 + k * 42, 870), 22, hexc(['#e9785f', '#f3d36b', '#e78fa8'][k % 3]), INK, 3)
    rect(img, cam, 390, 820, 690, 1500, hexc('#5c3d27'), INK, 7)
    q = ease_io(door)
    # interior light
    rect(img, cam, 410, 840, 670, 1500, hexc('#ffe39a'))
    soft(img, cam, (540, 1150), 400, hexc('#ffe39a'), 0.6 * q)
    if q < 0.98:
        poly(img, cam, [(410, 840), (410 + 260 * (1 - q), 840 + 20 * q), (410 + 260 * (1 - q), 1500 - 20 * q), (410, 1500)], hexc('#7a5234'), INK, 6)
        circle(img, cam, (410 + 230 * (1 - q), 1180), 12, GOLD, INK, 3)
    rect(img, cam, 340, 1500, 740, 1540, hexc('#c9c2b6'), INK, 5)
    for k in range(4):
        poly(img, cam, ellipse_pts(160 + k * 70, 1490, 50, 34), hexc('#5f9f5a'), INK, 4)
        poly(img, cam, ellipse_pts(780 + k * 70, 1490, 50, 34), hexc('#5f9f5a'), INK, 4)

def sc_door(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 22); ev = sh['events']
    _house_front(img, cam, t, door=seg(t, ev['open'], ev['open'] + 0.6))
    if t > ev['open'] + 0.3:
        vovo(img, cam, 540, 1500, 6.2, t, pose='idle', face=1, look=0.0, mouth='smile', blink_seed=5, wind=0)
        cvo = chest(cam, 540, 1500, 6.2, 1)
        knot(img, cam, cvo, 9, t)
    thread(img, cam, (-60, 1650), (540, 1100) if t > ev['open'] + 0.3 else (480, 1300), 3, t, sag=80, glow=0.7, fray=0.6)

def sc_vo_close(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 23); ev = sh['events']
    _house_front(img, cam, t + 5, door=1.0)
    def d(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#ffe39a'))
    alpha_draw(img, d, 0.25)
    soft(img, cam, (540, 900), 900, WARM, 0.4)
    vovo(img, cam, 540, 2800, 19.0, t, pose='none', face=1, look=-0.2, mouth='smile', blink_seed=5, wind=0, nod=0.03 * math.sin(t * 2))
    q = seg(t, ev['v0'] - 0.05, ev['v0'] + 0.15)
    if q > 0: speech(img, cam, 'eu tava esperando você ligar.', 540, 330, back_out(min(1, q)), 46, hexc('#fff3c9'), tail=(560, 460))
    for k in range(3):
        sparkle(img, cam, 300 + k * 240, 600 + 40 * math.sin(t * 2 + k), 14 * abs(math.sin(t * 3 + k)), GOLDL)

def sc_lunch(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 24); ev = sh['events']
    kitchen(img, cam, t, sun=0.9)
    a = chest(cam, 280, 1620, 7.0, 1); b = chest(cam, 800, 1640, 6.8, -1)
    boy(img, cam, 280, 1620, 7.0, t, pose='idle', face=1, look=0.3, mouth='smile', blink_seed=4, wind=0)
    vovo(img, cam, 800, 1640, 6.8, t, pose='idle', face=-1, look=0.3, mouth='smile', blink_seed=5, wind=0)
    q = ease_out(seg(t, ev['glow'], ev['glow'] + 0.8))
    w_ = lerp(3, 40, q)
    soft(img, cam, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), 300 + 500 * q, GOLDL, 0.2 + 0.35 * q)
    thread(img, cam, a, b, w_, t, sag=30, glow=0.4 + 1.2 * q, pulses=((t * 0.9) % 1.2, (t * 0.9 + 0.6) % 1.2) if q > 0.3 else ())
    knot(img, cam, a, 9 + q * 16, t); knot(img, cam, b, 9 + q * 16, t)
    if q > 0.4:
        for k in range(10):
            ph = (t * 0.8 + k / 10) % 1
            sparkle(img, cam, 200 + k * 75, 1150 - ph * 600, 20 * math.sin(math.pi * ph), GOLDL)
    # table
    rect(img, cam, 120, 1300, 960, 1340, hexc('#ffffff'), INK, 6)
    poly(img, cam, [(110, 1340), (970, 1340), (990, 1560), (90, 1560)], hexc('#e9785f'), INK, 6)
    for r in range(3):
        for c in range(12):
            if (r + c) % 2: rect(img, cam, 110 + c * 73, 1340 + r * 73, 183 + c * 73, 1413 + r * 73, hexc('#ffffff'))
    poly(img, cam, [(110, 1340), (970, 1340), (990, 1560), (90, 1560)], None or hexc('#e9785f'), INK, 6) if False else None
    for px in (300, 780):
        poly(img, cam, ellipse_pts(px, 1300, 130, 34), hexc('#ffffff'), INK, 5)
        poly(img, cam, ellipse_pts(px - 30, 1288, 60, 20), hexc('#fff6e0'), INK, 3)
        poly(img, cam, ellipse_pts(px + 40, 1290, 50, 18), hexc('#6b3e2a'), INK, 3)
    rect(img, cam, 460, 1180, 620, 1300, hexc('#c0c4cc'), INK, 6)
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        soft(img, cam, (540 + 20 * math.sin(ph * 6), 1150 - ph * 220), 50, hexc('#ffffff'), 0.7 * (1 - ph))

def sc_neighbors(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 25)
    street(img, cam, t, seed=5, day=True)
    hx = 540
    rect(img, cam, 300, 600, 780, 1300, hexc('#f1d9b5'), INK, 7)
    poly(img, cam, [(260, 620), (820, 620), (540, 400)], hexc('#b8574a'), INK, 7)
    for wx in (340, 600):
        rect(img, cam, wx, 760, wx + 140, 940, hexc('#fff3c9'), INK, 5)
    rect(img, cam, 470, 1040, 610, 1300, hexc('#fff3c9'), INK, 5)
    q = ease_out(seg(t, 0.0, 0.6))
    soft(img, cam, (540, 900), 600 * q + 100, GOLDL, 0.6 * q)
    rays(img, cam, 540, 880, 360, 1100, 10, GOLDL, 6 * q) if q > 0.1 else None
    P = [(90, BAKER, 1), (240, LADY, 1), (860, DAD, -1), (1000, KID, -1)]
    for i, (x, cols, f) in enumerate(P):
        person(img, cam, x, 1680, 4.8, t, cols=cols, pose='none', face=f, look=0.6, mouth='smile', headband=False, blink_seed=i, wind=0)
        arms(img, cam, x, 1680, 4.8, (0.1, 0.0), (2.2 + 0.2 * math.sin(t * 5 + i), 0.2), f)
        if t > 0.5 and i % 2 == 0:
            text(img, 'uau!', *cam.p(x, 1680 - 4.8 * 135), 'bold_it', 48, CREAM, 6, INK, scale=back_out(seg(t, 0.5 + i * 0.1, 0.7 + i * 0.1)))

def sc_metro(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 26); mode = sh['params']['mode']
    subway(img, cam, t)
    P = [(150, 1640, 6.0, DAD, 1), (430, 1660, 5.6, LADY, -1), (680, 1640, 6.2, BOY, 1), (930, 1660, 5.8, BAKER, -1)]
    pos = []
    for i, (x, y, u, cols, f) in enumerate(P):
        person(img, cam, x, y, u, t, cols=cols, pose='none', face=f, look=0.8, mouth='neutral', headband=False, blink_seed=i, wind=0, head_down=0.6)
        hl, hr = arms(img, cam, x, y, u, (0.9, 1.6), (0.9, 1.4), f)
        rrect(img, cam, hr[0] - 22, hr[1] - 50, hr[0] + 22, hr[1] + 20, 8, INK, INK, 0)
        soft(img, cam, (hr[0], hr[1] - 50), 60, hexc('#9fd8ff'), 0.6)
        pos.append(chest(cam, x, y, u, f))
    gray_down(img, 0.45)
    if mode == 'see':
        for k, (a, b) in enumerate(((0, 2), (1, 3), (2, 3), (0, 1))):
            fl = 0.5 + 0.5 * math.sin(t * 9 + k * 2)
            q = ease_out(seg(t, 0.1 + k * 0.15, 0.4 + k * 0.15))
            if q > 0:
                thread(img, cam, pos[a], (lerp(pos[a][0], pos[b][0], q), lerp(pos[a][1], pos[b][1], q)), 1.6 + fl, t + k, sag=-160, glow=0.25 + 0.3 * fl, fray=0.6, seed=k)
        for p in pos: knot(img, cam, p, 6, t, 0.4)

def sc_calls(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 27); ev = sh['events']
    img[:] = vgrad(hexc('#fff3dc'), hexc('#f6d9a8'))
    def ic_heart(img, c, x, y): heart(img, c, x, y, 46, GLOWS[1], 5)
    def ic_phone(img, c, x, y):
        rrect(img, c, x - 34, y - 56, x + 34, y + 56, 12, INK, INK, 0)
        rrect(img, c, x - 26, y - 46, x + 26, y + 40, 8, hexc('#3fbf6a'))
        circle(img, c, (x, y - 4), 14, CREAM)
    rows = [(_ico_today, 'liga hoje.', ev['s1']), (ic_heart, 'liga sem motivo.', ev['s2']), (ic_phone, 'mas liga.', ev['s3'])]
    for i, (ic, lab, st) in enumerate(rows):
        a = seg(t, st - 0.25, st)
        if a <= 0: continue
        y = 480 + i * 330
        c = Cam(1.0, cam.ox + (1 - ease_out(a)) * 300, cam.oy)
        rrect(img, c, 120, y - 120, 960, y + 120, 30, PAPER, INK, 6)
        ic(img, c, 240, y)
        text_left(img, lab, c.p(340, y), 'black', 64, INK)
        k = t - st - 0.15
        if k > 0:
            s = back_out(min(1, k / 0.18), 2.2)
            cc = Cam(s, c.ox, c.oy, 880, y)
            pts = [(845, y - 2), (872, y + 30), (925, y - 42)]
            polyline(img, cc, pts, INK, 26); polyline(img, cc, pts, CHECK, 15)
    if t > ev['s3'] + 0.3:
        thread(img, cam, (-60, 1500), (W + 60, 1480), 16, t, sag=40, pulses=((t * 0.7) % 1.2,))

def sc_zturn(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 28)
    kiosk(img, cam, t)
    f = 1 if t > 0.25 else -1
    zé(img, cam, 540, 1700, 6.4, t, face=f, look=0.9 if f > 0 else 0.3, mouth='smile', arm=((-0.1, 0.0), (0.2, 0.1)))
    if 0.25 < t < 0.6:
        text(img, '!', *cam.p(620, 820), 'black', 110, CREAM, 9, INK, scale=back_out(seg(t, 0.25, 0.4)))
    rect(img, cam, 160, 1340, 920, 1380, hexc('#2f5a43'), INK, 6)

def sc_grind(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 29)
    kiosk(img, cam, t)
    def d(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#1a1d2a'))
    alpha_draw(img, d, 0.45)
    zé(img, cam, 300, 2300, 13.0, t, face=1, look=0.9, mouth='smile', wink=1.4 < t < 1.7)
    cx, cy = 760, 1250
    rect(img, cam, 560, 1450, 960, 1520, hexc('#6f543e'), INK, 6)
    line(img, cam, (640, 1450), (700, 1300), INK, 12); line(img, cam, (880, 1450), (820, 1300), INK, 12)
    circle(img, cam, (cx, cy), 170, hexc('#9aa3ad'), INK, 8)
    circle(img, cam, (cx, cy), 150, hexc('#b7bcc4'), INK, 4)
    for k in range(6):
        a = t * 14 + k * math.pi / 3
        line(img, cam, (cx + math.cos(a) * 40, cy + math.sin(a) * 40), (cx + math.cos(a) * 140, cy + math.sin(a) * 140), hexc('#8b9099'), 6)
    circle(img, cam, (cx, cy), 30, INK)
    sx, sy = 640, 1090
    scissors(img, cam, sx, sy, 1.0, 0.9 + 0.05 * math.sin(t * 20), 0.1)
    for k in range(14):
        ph = (t * 3 + k / 14) % 1
        a = -2.4 + rnd(k, 2) * 0.9
        r = 40 + ph * 320
        x = cx - 120 + math.cos(a) * r; y = cy - 120 + math.sin(a) * r + 400 * ph * ph
        line(img, cam, (x, y), (x - math.cos(a) * 30, y - math.sin(a) * 30), lerpc(GOLDL, hexc('#ffffff'), ph), 5)
    soft(img, cam, (cx - 120, cy - 120), 120, hexc('#fff3c9'), 0.7)
    text(img, 'shhhk', *cam.p(820, 860), 'bold_it', 60, CREAM, 8, INK, alpha=0.6 + 0.4 * math.sin(t * 10))

SCENES = {'city': sc_city, 'people': sc_people, 'macro': sc_macro, 'balcony': sc_balcony, 'cafe': sc_cafe, 'decline': sc_decline,
          'kiosk': sc_kiosk, 'snip': sc_snip, 'rope': sc_rope, 'sunday': sc_sunday, 'vocall': sc_vo_call, 'office': sc_office,
          'busy': sc_busy, 'crossout': sc_crossout, 'thin': sc_thin, 'needle': sc_needle, 'waiting': sc_waiting, 'silent': sc_silent,
          'run': sc_run, 'hand': sc_hand, 'door': sc_door, 'voclose': sc_vo_close, 'lunch': sc_lunch, 'neighbors': sc_neighbors,
          'metro': sc_metro, 'calls': sc_calls, 'zturn': sc_zturn, 'grind': sc_grind}
