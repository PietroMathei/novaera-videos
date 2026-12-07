"""FX 2 – 28 more effects/inserts."""
import math, random
import numpy as np, cv2
from gfx import *
from chars import sparkle
from scenes8 import soft
from lib_fx import YEL, text_left
from chibi import emo_star, _heart

def speedlines(img, cam, t, horizontal=True, n=26, seed=0, col='#ffffff', a=0.8):
    r = random.Random(seed)
    def g(L, s):
        for i in range(n):
            y = r.random() * H; ln = 200 + r.random() * 500; x = (r.random() * W * 2 + t * 3000 * (0.6 + r.random())) % (W + ln * 2) - ln
            if horizontal: line(L, s(cam), (x, y), (x + ln, y), hexc(col), 4 + 6 * r.random())
            else: line(L, s(cam), (y * W / H, x * H / W), (y * W / H, x * H / W + ln), hexc(col), 4 + 6 * r.random())
    alpha_draw(img, g, a)

def focus_lines(img, cam, t, cx=540, cy=900, n=60, r0=420, col='#1a1a1a', a=0.85, seed=1):
    """manga 'impact' radial lines around a subject."""
    r = random.Random(seed + int(t * 12))
    def g(L, s):
        for i in range(n):
            ang = r.random() * 2 * math.pi; rr = r0 + r.random() * 200; w = 6 + r.random() * 18
            p0 = (cx + math.cos(ang) * rr, cy + math.sin(ang) * rr); p1 = (cx + math.cos(ang) * 2400, cy + math.sin(ang) * 2400)
            poly(L, s(cam), [p0, (p1[0] + math.sin(ang) * w, p1[1] - math.cos(ang) * w), (p1[0] - math.sin(ang) * w, p1[1] + math.cos(ang) * w)], hexc(col))
    alpha_draw(img, g, a)

def spotlight(img, cam, x, y, r=320, dark=0.75):
    m = np.full((H, W), dark, np.float32)
    cv2.circle(m, (int(cam.p(x, y)[0]), int(cam.p(x, y)[1])), int(r * cam.z), 0.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 40)[..., None]
    np.copyto(img, (img * (1 - m)).astype(np.uint8))

def heartbeat_vignette(img, t, bpm=70, col='#c9302c', strength=0.5):
    ph = (t * bpm / 60) % 1
    p = math.exp(-ph * 9) + 0.6 * math.exp(-max(0, ph - 0.18) * 9) * (ph > 0.18)
    yy, xx = np.mgrid[0:H:4, 0:W:4]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    m = cv2.resize(np.clip((d - 0.55) * 1.6, 0, 1).astype(np.float32), (W, H))[..., None] * strength * min(1, p)
    np.copyto(img, (img * (1 - m) + np.array(hexc(col), np.float32) * m).astype(np.uint8))

def split_screen(img, draw_a, draw_b, t, vertical=False, label_a=None, label_b=None):
    a = np.zeros_like(img); b = np.zeros_like(img); draw_a(a, t); draw_b(b, t)
    if vertical:
        img[:, :W // 2] = a[:, W // 4:W // 4 + W // 2]; img[:, W // 2:] = b[:, W // 4:W // 4 + W // 2]
        line(img, ID, (W / 2, 0), (W / 2, H), INK, 16)
    else:
        img[:H // 2] = a[H // 4:H // 4 + H // 2]; img[H // 2:] = b[H // 4:H // 4 + H // 2]
        line(img, ID, (0, H / 2), (W, H / 2), INK, 16)
    for lab, (x, y) in ((label_a, (540, 80) if not vertical else (270, 120)), (label_b, (540, H / 2 + 80) if not vertical else (810, 120))):
        if lab:
            rgba = text_rgba(lab, 'black', 56, CREAM, 0, INK, 900); w = rgba.shape[1] / 2 + 30
            rrect(img, ID, x - w, y - 44, x + w, y + 44, 18, INK); blit_rgba(img, rgba, x, y)

def comic_panels(img, draws, t, gap=20):
    """2-3 stacked comic panels; draws = list of fn(img, t)."""
    n = len(draws); img[:] = CREAM; ph = (H - gap * (n + 1)) // n
    for i, d in enumerate(draws):
        tmp = np.zeros_like(img); d(tmp, t)
        y0 = gap + i * (ph + gap); src = tmp[(H - ph) // 2:(H - ph) // 2 + ph, gap:W - gap]
        img[y0:y0 + ph, gap:W - gap] = src
        cv2.rectangle(img, (gap, y0), (W - gap, y0 + ph), (35, 31, 32), 10)

def stamp(img, cam, x, y, txt, k, col='#c9302c', rot=-0.2, s=1.0):
    if k < 0: return
    sc = lerp(2.2, 1.0, ease_out(min(1, k / 0.12))) * s
    c = Cam(cam.z * sc, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt, 'black', 96, hexc(col), 0, INK, 1400)
    w, h = rgba.shape[1] / 2 + 40, rgba.shape[0] / 2 + 30
    pts = [(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)]
    pts = [(x + (px - x) * math.cos(rot) - (py - y) * math.sin(rot), y + (px - x) * math.sin(rot) + (py - y) * math.cos(rot)) for px, py in pts]
    polyline(img, c, pts, hexc(col), 12, True)
    blit_rgba(img, rgba, *c.p(x, y), c.z, min(1, k / 0.05), rot)

STAMPS = ['APROVADO', 'REPROVADO', 'PAGO', 'URGENTE', 'CANCELADO', 'VENDIDO', 'PROIBIDO', 'VERDADE', 'MENTIRA']

def clock_ff(img, cam, x, y, t, speed=8, r=180, label=None):
    circle(img, cam, (x, y), r, hexc('#ffffff'), INK, 10)
    for k in range(12):
        a = k * math.pi / 6
        line(img, cam, (x + math.cos(a) * r * 0.82, y + math.sin(a) * r * 0.82), (x + math.cos(a) * r * 0.93, y + math.sin(a) * r * 0.93), INK, 6)
    am = t * speed; ah = am / 12
    line(img, cam, (x, y), (x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75), INK, 8)
    line(img, cam, (x, y), (x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5), INK, 12)
    circle(img, cam, (x, y), 12, hexc('#c9302c'))
    for k in range(3):
        a = am - 0.3 - k * 0.25
        polyline(img, cam, [(x + math.sin(a - d) * r * 1.1, y - math.cos(a - d) * r * 1.1) for d in np.linspace(0, 0.2, 5)], INK, 6 - k * 1.5)
    if label: text(img, label, *cam.p(x, y + r + 60), 'black', 56, YEL, 8, INK)

def notification(img, cam, k, app='Instagram', msg='curtiu sua foto', icon='heart', y=240):
    if k < 0: return
    yy = lerp(-120, y, ease_out(min(1, k / 0.25))) - max(0, k - 2.2) * 800
    rrect(img, cam, 70, yy - 70, 1010, yy + 70, 34, hexc('#ffffff'), INK, 5)
    circle(img, cam, (150, yy), 44, hexc('#e8415a' if icon == 'heart' else '#3fbf6a'), INK, 4)
    if icon == 'heart': poly(img, cam, _heart(150, yy, 26), CREAM)
    else: text(img, '✓', *cam.p(150, yy), 'black', 48, CREAM, 0)
    text_left(img, app.upper(), cam.p(220, yy - 22), 'xbold', 28, hexc('#888c96'))
    text_left(img, msg, cam.p(220, yy + 20), 'xbold', 38, INK)

def chat(img, cam, msgs, k, y0=300, name='Mãe'):
    """WhatsApp-style chat. msgs: list of (side 'l'|'r', text, at_seconds)."""
    img[:] = hexc('#e9dfd3')
    rect(img, cam, -60, -60, W + 60, 170, hexc('#2f7d6a'))
    circle(img, cam, (130, 90), 50, hexc('#e9a3c0'), CREAM, 4)
    text_left(img, name, cam.p(210, 70), 'black', 46, CREAM)
    text_left(img, 'online' if (k * 2) % 2 < 1.6 else 'digitando...', cam.p(210, 120), 'semi', 30, hexc('#d9f2ea'))
    y = y0
    for side, txt, at in msgs:
        if k < at: continue
        q = ease_out(min(1, (k - at) / 0.2))
        rgba = text_rgba(txt, 'xbold', 42, INK, 0, INK, 640)
        w, h = rgba.shape[1] + 50, rgba.shape[0] + 40
        x0 = 60 if side == 'l' else W - 60 - w
        c = Cam(cam.z * q, cam.ox, cam.oy, x0 + (0 if side == 'l' else w), y)
        rrect(img, c, x0, y, x0 + w, y + h, 24, hexc('#ffffff') if side == 'l' else hexc('#d6f5c3'), INK, 3)
        blit_rgba(img, rgba, *c.p(x0 + w / 2, y + h / 2), c.z)
        y += h + 30
    rrect(img, cam, 40, 1780, 900, 1880, 50, hexc('#ffffff'), INK, 3)
    circle(img, cam, (980, 1830), 50, hexc('#2f7d6a'))

def map_pin(img, cam, x, y, k, label=None, col='#e3252d'):
    if k < 0: return
    yy = y - (1 - ease_out(min(1, k / 0.3))) * 400
    poly(img, cam, ellipse_pts(x, y + 10, 50 * min(1, k / 0.3), 14), hexc('#00000000'[:7]) if False else lerpc(INK, CREAM, 0.6))
    pts = [(x, yy)] + [(x + math.cos(a) * 60, yy - 110 + math.sin(a) * 60) for a in np.linspace(math.pi * 0.15, math.pi * 0.85, 10)][::-1]
    poly(img, cam, [(x, yy)] + [(x + math.cos(a) * 60, yy - 110 + math.sin(a) * 60) for a in np.linspace(math.pi * 0.8, math.pi * 2.2, 24)], hexc(col), INK, 6)
    circle(img, cam, (x, yy - 110), 24, CREAM, INK, 4)
    if label: text(img, label, *cam.p(x, yy - 210), 'black', 52, CREAM, 8, INK)

def trophy(img, cam, x, y, s=1.0, t=0.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    poly(img, c, [(x - 110, y - 260), (x + 110, y - 260), (x + 80, y - 120), (x + 20, y - 80), (x - 20, y - 80), (x - 80, y - 120)], hexc('#f3c64b'), INK, 7)
    for sx in (-1, 1): polyline(img, c, [(x + sx * 105, y - 240), (x + sx * 170, y - 230), (x + sx * 160, y - 160), (x + sx * 85, y - 140)], INK, 16)
    rect(img, c, x - 22, y - 80, x + 22, y - 20, hexc('#e2a52a'), INK, 6)
    rect(img, c, x - 90, y - 20, x + 90, y + 20, hexc('#6b4630'), INK, 6)
    emo_star(img, c, x, y - 185, 40)
    sparkle(img, c, x - 60, y - 230, 22 * abs(math.sin(t * 4)), CREAM)

def coin_rain(img, cam, t, n=40, seed=2):
    r = random.Random(seed)
    for i in range(n):
        x = r.random() * W; sp = 500 + r.random() * 600
        y = (r.random() * H + t * sp) % (H + 100) - 50
        sq = abs(math.cos(t * 6 + i))
        poly(img, cam, ellipse_pts(x, y, 30 * max(0.15, sq), 30), hexc('#f3c64b'), INK, 4)
        if sq > 0.5: text(img, '$', *cam.p(x, y), 'black', 32, hexc('#c98a20'), 0)

def fireworks(img, cam, t, seed=3, n=4):
    r = random.Random(seed)
    for i in range(n):
        per = 1.6 + r.random(); off = r.random() * per
        k = (t + off) % per
        cx = 150 + r.random() * 780; cy = 300 + r.random() * 600
        col = hexc(r.choice(['#ffd84a', '#e8415a', '#5fe0d0', '#b48bd6', '#7ef07e']))
        if k < 0.4:
            line(img, cam, (cx, H), (cx, lerp(H, cy, k / 0.4)), col, 4)
        else:
            q = (k - 0.4) / (per - 0.4)
            for j in range(18):
                a = j * math.pi / 9
                rr = ease_out(q) * 220
                p = (cx + math.cos(a) * rr, cy + math.sin(a) * rr + 120 * q * q)
                line(img, cam, (cx + math.cos(a) * rr * 0.7, cy + math.sin(a) * rr * 0.7 + 120 * q * q), p, col, 5 * (1 - q) + 1)
            soft(img, cam, (cx, cy), 200, col, 0.5 * (1 - q))

def poof(img, cam, x, y, k, s=1.0, col='#e8e2d0'):
    """smoke puff for appear/disappear."""
    if k < 0 or k > 0.8: return
    q = k / 0.8
    for i in range(9):
        a = i * 2 * math.pi / 9
        rr = 40 + ease_out(q) * 160 * s
        circle(img, cam, (x + math.cos(a) * rr, y + math.sin(a) * rr * 0.7), (70 - 50 * q) * s, hexc(col), INK, 4)
    if q < 0.4: circle(img, cam, (x, y), 120 * s * (1 - q), hexc(col), INK, 5)

def ghost(img, draw_fn, t, alpha=0.45, tint='#9fc4ff'):
    """semi-transparent memory/ghost layer (draw_fn paints onto a copy)."""
    lay = img.copy(); draw_fn(lay, t)
    m = (np.abs(lay.astype(np.int16) - img.astype(np.int16)).sum(axis=2) > 6).astype(np.float32)[..., None] * alpha
    tinted = lay * 0.7 + np.array(hexc(tint), np.float32) * 0.3
    np.copyto(img, (img * (1 - m) + tinted * m).astype(np.uint8))

def god_rays(img, cam, t, x=760, y=-100, n=7, col='#fff3c9', a=0.18):
    def g(L, s):
        for i in range(n):
            ang = math.pi / 2 + (i - n / 2) * 0.16 + 0.03 * math.sin(t * 0.8 + i)
            w = 0.04 + 0.03 * (i % 2)
            p1 = (x + math.cos(ang - w) * 2600, y + math.sin(ang - w) * 2600); p2 = (x + math.cos(ang + w) * 2600, y + math.sin(ang + w) * 2600)
            poly(L, s(cam), [(x, y), p1, p2], hexc(col))
    alpha_draw(img, g, a)

def rainbow(img, cam, x=540, y=1300, r=700, a=0.7):
    cols = ['#e8415a', '#f7a541', '#f3d36b', '#7ef07e', '#5fb3e0', '#8a6fd1']
    def g(L, s):
        for i, c in enumerate(cols):
            polyline(L, s(cam), ellipse_pts(x, y, r - i * 34, r - i * 34, 0, 40, math.pi, 2 * math.pi), hexc(c), 34)
    alpha_draw(img, g, a)

def lightning(img, cam, t, k, seed=4):
    if k < 0 or k > 0.35: return
    r = random.Random(seed)
    def f(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#ffffff'))
    alpha_draw(img, f, 0.6 * (1 - k / 0.35))
    x = 300 + r.random() * 500; pts = [(x, -20)]
    for i in range(9):
        x += (r.random() - 0.5) * 160; pts.append((x, (i + 1) * 120))
    polyline(img, cam, pts, hexc('#fff7b0'), 14); polyline(img, cam, pts, CREAM, 5)

def fog(img, cam, t, a=0.5, y0=1200, seed=5):
    r = random.Random(seed)
    for i in range(10):
        x = (r.random() * W + t * (30 + r.random() * 40)) % (W + 600) - 300
        soft(img, cam, (x, y0 + r.random() * 600), 380, hexc('#eef2f6'), a)

def bubbles(img, cam, t, n=30, seed=6):
    r = random.Random(seed)
    for i in range(n):
        x = r.random() * W + 20 * math.sin(t * 2 + i); y = H - ((r.random() * H + t * (120 + 140 * r.random())) % (H + 60))
        rr = 8 + 18 * r.random()
        polyline(img, cam, ellipse_pts(x, y, rr, rr), hexc('#dff4ff'), 3, True)
        circle(img, cam, (x - rr * 0.35, y - rr * 0.35), rr * 0.25, hexc('#ffffff'))

def live_hearts(img, cam, t, n=14, x0=900, seed=7):
    """TikTok-live style hearts floating up from the corner."""
    r = random.Random(seed)
    for i in range(n):
        per = 1.6 + r.random(); off = r.random() * per; k = ((t + off) % per) / per
        x = x0 + 60 * math.sin(k * 6 + i) - k * 80; y = 1750 - k * 900
        col = hexc(r.choice(['#e8415a', '#f58fb0', '#ffd84a', '#b48bd6', '#5fb3e0']))
        poly(img, cam, _heart(x, y, 34 * (0.6 + 0.4 * math.sin(math.pi * k))), col, INK, 3)

def vs_screen(img, t, draw_a, draw_b, label='VS'):
    a = np.zeros_like(img); b = np.zeros_like(img); draw_a(a, t); draw_b(b, t)
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array([[0, 0], [W, 0], [W, int(H * 0.42)], [0, int(H * 0.58)]], np.int32)], 255)
    mm = (m > 0)[..., None]
    np.copyto(img, np.where(mm, a, b))
    line(img, ID, (0, H * 0.58), (W, H * 0.42), INK, 26); line(img, ID, (0, H * 0.58), (W, H * 0.42), YEL, 12)
    text(img, label, 540, 960, 'black', 220, YEL, 16, INK, scale=1 + 0.05 * math.sin(t * 10))

def countdown(img, cam, t, k, start=3, per=0.6, x=540, y=900):
    if k < 0: return
    n = start - int(k / per)
    if n < 1: text(img, 'JÁ!', *cam.p(x, y), 'black', 260, YEL, 16, INK, scale=back_out(min(1, (k - start * per) / 0.15))); return
    q = (k % per) / per
    circle(img, cam, (x, y), 230, hexc('#2b2f3a'), INK, 10)
    polyline(img, cam, [(x + math.sin(a) * 230, y - math.cos(a) * 230) for a in np.linspace(0, 2 * math.pi * (1 - q), 40)], YEL, 18)
    text(img, str(n), *cam.p(x, y), 'black', 260, CREAM, 0, scale=back_out(min(1, q / 0.2)))

def price_tag(img, cam, x, y, txt, s=1.0, rot=0.15, old=None):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    pts = [(x - 150, y - 70), (x + 120, y - 70), (x + 180, y), (x + 120, y + 70), (x - 150, y + 70)]
    pts = [(x + (px - x) * math.cos(rot) - (py - y) * math.sin(rot), y + (px - x) * math.sin(rot) + (py - y) * math.cos(rot)) for px, py in pts]
    poly(img, c, pts, hexc('#f3c64b'), INK, 7)
    circle(img, c, (x + 120 * math.cos(rot), y + 120 * math.sin(rot)), 14, CREAM, INK, 4)
    text(img, txt, *c.p(x - 20, y + 4), 'black', 64, INK, 0, rot=rot, scale=c.z)
    if old:
        text(img, old, *c.p(x - 20, y - 110), 'xbold', 44, hexc('#c9302c'), 0, scale=c.z)
        line(img, c, (x - 110, y - 110), (x + 70, y - 110), hexc('#c9302c'), 6)

def loading_bar(img, cam, k, total=2.0, y=900, label='CARREGANDO...', col='#5fe08a'):
    q = clamp(k / total)
    rrect(img, cam, 140, y - 50, 940, y + 50, 26, hexc('#2b2f3a'), INK, 6)
    n = int(q * 12)
    for i in range(n): rrect(img, cam, 160 + i * 64, y - 32, 214 + i * 64, y + 32, 10, hexc(col))
    text(img, f'{label} {int(q * 100)}%', *cam.p(540, y - 110), 'black', 54, CREAM, 8, INK)

def magic_trail(img, cam, t, pts_fn, n=14, col='#fff3a0'):
    for i in range(n):
        tt = t - i * 0.04
        x, y = pts_fn(tt)
        soft(img, cam, (x, y), 40 * (1 - i / n), hexc(col), 0.8 * (1 - i / n))
        if i % 3 == 0: sparkle(img, cam, x + 10 * math.sin(i), y, 16 * (1 - i / n), CREAM)

def glitch(img, t, amt=1.0, seed=8):
    r = random.Random(seed + int(t * 20))
    for i in range(int(6 * amt)):
        y = r.randint(0, H - 60); h = r.randint(10, 60); dx = r.randint(-60, 60)
        img[y:y + h] = np.roll(img[y:y + h], dx, axis=1)
    b = img[:, :, 2].copy(); img[:, :, 2] = np.roll(b, int(8 * amt), axis=1)

def shake_cam(cam, t, k, amp=18):
    if k < 0 or k > 0.5: return cam
    a = amp * (1 - k / 0.5)
    return Cam(cam.z, cam.ox + a * math.sin(t * 90), cam.oy + a * math.cos(t * 77), cam.cx, cam.cy) if hasattr(cam, 'cx') else Cam(cam.z, cam.ox + a * math.sin(t * 90), cam.oy + a * math.cos(t * 77))

def before_after(img, draw_a, draw_b, t, k=1.0):
    """wipe from ANTES to DEPOIS; k 0..1 = wipe position."""
    a = np.zeros_like(img); b = np.zeros_like(img); draw_a(a, t); draw_b(b, t)
    xw = int(W * clamp(k)); img[:] = a; img[:, :xw] = b[:, :xw]
    line(img, ID, (xw, 0), (xw, H), CREAM, 14); line(img, ID, (xw, 0), (xw, H), INK, 4)
    for lab, x in (('ANTES', 800), ('DEPOIS', 280)):
        rrect(img, ID, x - 150, 80, x + 150, 170, 20, INK); text(img, lab, x, 125, 'black', 52, YEL, 0)

FX2 = ['speedlines', 'focus_lines', 'spotlight', 'heartbeat_vignette', 'split_screen', 'comic_panels', 'stamp', 'clock_ff', 'notification', 'chat',
       'map_pin', 'trophy', 'coin_rain', 'fireworks', 'poof', 'ghost', 'god_rays', 'rainbow', 'lightning', 'fog', 'bubbles', 'live_hearts',
       'vs_screen', 'countdown', 'price_tag', 'loading_bar', 'magic_trail', 'glitch', 'shake_cam', 'before_after']
