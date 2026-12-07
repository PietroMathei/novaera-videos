"""SÓ MAIS UM – sets, props and scenes."""
import math
import numpy as np, cv2
import chars
from gfx import *
from chars import *
from scenes import dust, clip_draw, handheld
from scenes3a import (cam3, keyed, moving, rnd, gray_down, tint, tf, text_left, person, arms, bubble, rays, room,
                      amanha, red_arm, cobweb, sc_smile, HERO_C, OLD_C, WALL, FLOOR, TEALISH, CHECK, PAPER, ICE)

SCREEN_BG = hexc('#f6f3ee')
BODY = hexc('#1d1d24')
BLUEGLOW = hexc('#7fb6ff')
PJ = (hexc('#5b7fc9'), hexc('#4767a8'))
NIGHT_WALL = hexc('#2f3a5c')

# ---------------- feed / phone ----------------
def thumb_art(img, cam, kind, x0, y0, x1, y1, t):
    w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bgs = {'cat': '#f7d9a8', 'recipe': '#ffe1c2', 'fight': '#ffd0d0', 'dance': '#d6e8ff', 'news': '#fff2b0'}
    rect(img, cam, x0, y0, x1, y1, hexc(bgs[kind]))
    s = min(w, h) / 300
    if kind == 'cat':
        bob = math.sin(t * 6) * 6 * s
        for sx in (-1, 1):
            poly(img, cam, [(cx + sx * 70 * s, cy - 40 * s + bob), (cx + sx * 100 * s, cy - 120 * s + bob), (cx + sx * 25 * s, cy - 80 * s + bob)], hexc('#f0a35e'), INK, 4 * s)
        circle(img, cam, (cx, cy + bob), 95 * s, hexc('#f0a35e'), INK, 5 * s)
        for sx in (-1, 1):
            poly(img, cam, ellipse_pts(cx + sx * 35 * s, cy - 10 * s + bob, 14 * s, 20 * s), INK)
            circle(img, cam, (cx + sx * 35 * s + 4 * s, cy - 16 * s + bob), 5 * s, CREAM)
            for k in (-1, 1):
                line(img, cam, (cx + sx * 60 * s, cy + 25 * s + bob), (cx + sx * 130 * s, cy + (25 + k * 14) * s + bob), INK, 3 * s)
        poly(img, cam, [(cx - 10 * s, cy + 18 * s + bob), (cx + 10 * s, cy + 18 * s + bob), (cx, cy + 30 * s + bob)], hexc('#e97f8f'))
        polyline(img, cam, ellipse_pts(cx, cy + 34 * s + bob, 22 * s, 12 * s, 0, 10, 0.2, math.pi - 0.2), INK, 4 * s)
    elif kind == 'recipe':
        ellipse(img, cam, cx, cy + 40 * s, 130 * s, 50 * s, hexc('#3b3f45'), 0, INK, 5 * s)
        line(img, cam, (cx + 120 * s, cy + 40 * s), (cx + 230 * s, cy + 20 * s), hexc('#3b3f45'), 22 * s)
        ellipse(img, cam, cx, cy + 32 * s, 80 * s, 32 * s, CREAM, 0, INK, 4 * s)
        circle(img, cam, (cx + 6 * s, cy + 28 * s), 26 * s, hexc('#ffc23a'), INK, 4 * s)
        for k in range(3):
            ph = (t * 1.2 + k / 3) % 1
            polyline(img, cam, [(cx - 50 * s + k * 50 * s, cy - 20 * s - ph * 90 * s), (cx - 40 * s + k * 50 * s, cy - 45 * s - ph * 90 * s), (cx - 50 * s + k * 50 * s, cy - 70 * s - ph * 90 * s)], hexc('#c9c2b6'), 6 * s)
    elif kind == 'fight':
        for sx, col in ((-1, '#f3c9a8'), (1, '#d9a27a')):
            jit = math.sin(t * 30 + sx) * 6 * s
            fx = cx + sx * 85 * s + jit
            circle(img, cam, (fx, cy + 10 * s), 70 * s, hexc(col), INK, 5 * s)
            for ex in (-22, 22):
                circle(img, cam, (fx + ex * s, cy - 4 * s), 8 * s, INK)
                line(img, cam, (fx + (ex - 16) * s, cy - (22 if ex * sx > 0 else 30) * s), (fx + (ex + 16) * s, cy - (30 if ex * sx > 0 else 22) * s), INK, 6 * s)
            poly(img, cam, ellipse_pts(fx, cy + 42 * s, 26 * s, 18 * s), hexc('#3a1f1a'), INK, 3 * s)
        text(img, 'VS', *cam.p(cx, cy - 90 * s), 'black', int(70 * s), hexc('#ffffff'), int(7 * s), INK)
        for k in range(3):
            poly(img, cam, [(cx - 8 * s + k * 4, cy + 80 * s), (cx + 12 * s, cy + 110 * s), (cx, cy + 112 * s), (cx + 14 * s, cy + 150 * s)], hexc('#ffd23a'), INK, 3 * s)
    elif kind == 'dance':
        a = math.sin(t * 8)
        limb(img, cam, (cx, cy - 20 * s), (cx + a * 60 * s, cy - 110 * s), INK, 10 * s, 0)
        limb(img, cam, (cx, cy - 20 * s), (cx - a * 60 * s, cy - 110 * s), INK, 10 * s, 0)
        line(img, cam, (cx, cy - 40 * s), (cx, cy + 60 * s), INK, 12 * s)
        limb(img, cam, (cx, cy + 60 * s), (cx - 40 * s, cy + 130 * s), INK, 10 * s, 0)
        limb(img, cam, (cx, cy + 60 * s), (cx + 40 * s + a * 20 * s, cy + 130 * s), INK, 10 * s, 0)
        circle(img, cam, (cx, cy - 70 * s), 30 * s, INK)
    else:
        text(img, '!!!', *cam.p(cx, cy), 'black', int(150 * s), hexc('#e3252d'), int(8 * s), INK)

KINDS = ['cat', 'recipe', 'fight', 'dance', 'news']

def feed(img, cam, x0, y0, x1, y1, off, t, start=0):
    w = x1 - x0; ch = w * 1.25
    i0 = int(off // ch) - 1
    for i in range(i0, i0 + int((y1 - y0) / ch) + 3):
        yy = y0 + i * ch - off
        if yy > y1 or yy + ch < y0: continue
        kind = KINDS[(i + start) % 5]
        thumb_art(img, cam, kind, x0 + 14, yy + 14, x1 - 14, yy + ch * 0.74, t)
        rect(img, cam, x0 + 14, yy + ch * 0.74, x1 - 14, yy + ch - 14, CREAM)
        hx, hy = x0 + 50, yy + ch * 0.83
        circle(img, cam, (hx - 9, hy), 13, hexc('#e3252d')); circle(img, cam, (hx + 9, hy), 13, hexc('#e3252d'))
        poly(img, cam, [(hx - 21, hy + 4), (hx + 21, hy + 4), (hx, hy + 28)], hexc('#e3252d'))
        rect(img, cam, x0 + 90, hy - 10, x0 + 90 + w * 0.35, hy + 8, hexc('#c9c2b6'))
        rect(img, cam, x0 + 40, hy + 34, x1 - 60, hy + 50, hexc('#ddd6ca'))

def phone(img, cam, x0, y0, x1, y1, t, off=0.0, on=1.0, content='feed', start=0, refl=None):
    r = (x1 - x0) * 0.12
    rrect(img, cam, x0, y0, x1, y1, r, BODY, INK, 6)
    sx0, sy0, sx1, sy1 = x0 + 22, y0 + 60, x1 - 22, y1 - 60
    rrect(img, cam, (x0 + x1) / 2 - 50, y0 + 22, (x0 + x1) / 2 + 50, y0 + 36, 7, hexc('#3a3a44'))
    a = cam.p(sx0, sy0); b = cam.p(sx1, sy1)
    clipP = [[(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])]]
    if on > 0:
        def fn(L):
            rect(L, cam, sx0, sy0, sx1, sy1, SCREEN_BG)
            if content == 'feed':
                feed(L, cam, sx0, sy0, sx1, sy1, off, t, start)
            elif callable(content):
                content(L, sx0, sy0, sx1, sy1)
            if on < 1:
                tint_rect = np.full_like(L, (8, 8, 12))
                cv2.addWeighted(L, on, tint_rect, 1 - on, 0, dst=L)
        clip_draw(img, fn, clipP)
    else:
        def fn(L):
            rect(L, cam, sx0, sy0, sx1, sy1, hexc('#0b0b10'))
            if refl: refl(L, sx0, sy0, sx1, sy1)
            for k in range(2):
                poly(L, cam, [(sx0 + 40 + k * 140, sy0), (sx0 + 110 + k * 140, sy0), (sx0 - 60 + k * 140, sy1), (sx0 - 130 + k * 140, sy1)], hexc('#1c1c26'))
        clip_draw(img, fn, clipP)
    return (sx0, sy0, sx1, sy1)

def screen_glow(img, cam, x, y, r, a=0.3, col=BLUEGLOW):
    def g(L, sh): circle(L, sh(cam), (x, y), r, col)
    pc = cam.p(x, y)
    alpha_draw(img, g, a, (pc[0] - r, pc[1] - r, pc[0] + r, pc[1] + r))

def hand_holding(img, cam, x0, y0, x1, y1, thumb_y, skin=SKIN, sleeve=PJ[0], grab=0.0, t=0.0, red_from=(1250, 700)):
    """big hand from bottom holding phone; thumb tip at (x1-140, thumb_y)."""
    limb(img, cam, ((x0 + x1) / 2 + 120, y1 + 160), ((x0 + x1) / 2 + 300, H + 400), sleeve, 260, 7)
    poly(img, cam, ellipse_pts((x0 + x1) / 2 + 60, y1 + 60, 260, 170, -0.25), skin, INK, 7)
    for k in range(4):
        fy = y0 + 420 + k * 150
        rrect(img, cam, x0 - 46, fy, x0 + 30, fy + 120, 36, skin, INK, 6)
    tx, ty = x1 - 150, thumb_y
    limb(img, cam, (x1 + 10, y1 - 40), (tx, ty), skin, 104, 7)
    poly(img, cam, ellipse_pts(tx - 10, ty - 6, 30, 22, -0.6), lerpc(skin, CREAM, 0.5))
    if grab > 0:
        hx = lerp(red_from[0], tx + 70, ease_out(grab)); hy = lerp(red_from[1], ty + 10, ease_out(grab))
        red_arm(img, cam, red_from, (hx, hy), 44, 46)
    return (tx, ty)

def swipe_y(t, base=1200, period=0.75, amp=520):
    ph = (t % period) / period
    if ph < 0.45: return base - amp * ease_in(ph / 0.45)
    return base - amp + amp * ease_io((ph - 0.45) / 0.55)

# ---------------- scenes ----------------
def sc_swipe(img, t, sh, ctx):
    """the loop frame: phone close-up, thumb swiping, red hand holding the thumb."""
    D = ctx['D']; mode = sh['params'].get('mode', 'open')
    tl = t - D if mode == 'end' else t
    cam = cam3(tl, 1, amp=1.0)
    room(img, cam, tl, night=1.0, poster=False, window=False)
    tint(img, hexc('#0d1020'), 0.35)
    screen_glow(img, cam, 540, 820, 700, 0.22)
    per = 0.75
    off = (math.floor(tl / per) + seg((tl % per) / per, 0, 0.45)) * 700
    sy = swipe_y(tl)
    phone(img, cam, 250, 220, 830, 1420, tl, off=off)
    hand_holding(img, cam, 250, 220, 830, 1420, sy, grab=1.0, t=tl)
    amanha(img, cam, 1010, 470 + math.sin(tl * 5) * 8, 120, tl, look=(-0.7, 0.8))
    ph = (tl % per) / per
    if 0.2 < ph < 0.5:
        text(img, 'zip!', *cam.p(900, 1040), 'bold_it', 64, CREAM, 8, INK, rot=0.15)

def sc_thief(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 2)
    img[:] = vgrad(hexc('#141a38'), hexc('#3a3f6a'))
    for k in range(18):
        sparkle(img, cam, rnd(k, 1) * W, rnd(k, 2) * 600, (6 + 6 * rnd(k, 3)) * (0.6 + 0.4 * math.sin(t * 3 + k)), hexc('#fff3c9'))
    circle(img, cam, (830, 260), 64, hexc('#fff3c9')); circle(img, cam, (856, 246), 56, hexc('#141a38'))
    rect(img, cam, 160, 700, 920, 1500, hexc('#c9b9a4'), INK, 6)
    poly(img, cam, [(110, 720), (970, 720), (540, 380)], hexc('#6a4a3a'), INK, 6)
    rect(img, cam, 220, 820, 420, 1000, hexc('#ffd36b'), INK, 5)
    line(img, cam, (320, 820), (320, 1000), INK, 6); line(img, cam, (220, 910), (420, 910), INK, 6)
    rect(img, cam, 600, 1080, 800, 1500, hexc('#7a5234'), INK, 6)
    circle(img, cam, (770, 1300), 12, GOLD, INK, 3)
    rect(img, cam, -60, 1500, W + 60, H + 60, hexc('#2f3a4a'))
    x = keyed(t, [(0, 230), (D, 700)])
    hop = abs(math.sin(t * 7)) * 34
    poly(img, cam, ellipse_pts(x - 170, 1680 - hop, 110, 125), hexc('#d9cfc0'), INK, 6)
    text(img, 'SEU', *cam.p(x - 170, 1645 - hop), 'black', 44, INK, 0)
    text(img, 'TEMPO', *cam.p(x - 170, 1695 - hop), 'black', 44, INK, 0)
    amanha(img, cam, x, 1700 - hop, 140, t, look=(1, 0.2))
    poly(img, cam, [(x - 80, 1640 - hop), (x + 80, 1640 - hop), (x + 74, 1668 - hop), (x - 74, 1668 - hop)], INK)
    if (t * 2) % 1 < 0.4:
        text(img, 'shh...', *cam.p(x + 60, 1500 - hop), 'bold_it', 56, CREAM, 7, INK)

def sc_door(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 3)
    img[:] = WALL
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, 1500, lerpc(WALL, INK, 0.035))
    rect(img, cam, -60, 1500, W + 60, H + 60, FLOOR)
    op = ease_out(seg(t, 1.0, 1.7))
    rect(img, cam, 260, 260, 860, 1500, hexc('#141a38'), INK, 6)
    for k in range(8):
        sparkle(img, cam, 300 + rnd(k, 4) * 500, 320 + rnd(k, 5) * 600, 10, hexc('#fff3c9'))
    dw = 600 * (1 - op * 0.82)
    poly(img, cam, [(260, 260), (260 + dw, 260 + 30 * op), (260 + dw, 1500 - 30 * op), (260, 1500)], hexc('#8a5e3c'), INK, 6)
    if op < 0.4:
        ky = 900
        rot = -math.pi / 2 * ease_io(seg(t, 0.25, 0.85))
        circle(img, cam, (780, ky), 16, GOLD_D, INK, 4)
        kp = tf([(0, 0), (90, 0)], 780, ky, rot)
        line(img, cam, kp[0], kp[1], GOLD, 14)
        circle(img, cam, kp[1], 30, GOLD, INK, 5)
        limb(img, cam, (kp[1][0] + 40, kp[1][1] + 40), (1300, 1300), PJ[0], 120, 6)
        poly(img, cam, ellipse_pts(kp[1][0] + 30, kp[1][1] + 20, 60, 46, 0.5), SKIN, INK, 6)
        if 0.6 < t < 1.0:
            text(img, 'clic', *cam.p(640, 760), 'bold_it', 56, CREAM, 7, INK)
    ex = keyed(t, [(0, 560), (1.6, 560), (2.6, 560), (3.6, 1200)])
    if op > 0.2:
        bow = math.sin(math.pi * seg(t, 1.8, 2.5))
        amanha(img, cam, ex, 1080 - abs(math.sin(t * 7)) * 20 * (t > 2.6) + bow * 40, 120, t, look=(0.6, 0.6) if t < 2.6 else (1, 0), squash=bow * 0.5)
        if 1.8 < t < 2.6:
            text(img, 'com licença!', *cam.p(ex, 850), 'bold_it', 54, CREAM, 7, INK)
        if t > 2.6:
            sparkle(img, cam, ex - 20, 1050, 40 * abs(math.sin(t * 6)))

def _bedroom(img, cam, t, tone=0.0, night=1.0):
    room(img, cam, t, night=night, tone=tone, floor_y=1260, poster=False, window=True)
    rect(img, cam, 760, 960, 1000, 1260, hexc('#5a4a62'), INK, 5)
    rect(img, cam, 740, 940, 1020, 970, hexc('#6a5a72'), INK, 5)

def _bed(img, cam, t, head_up=0.0, glow=0.0, sleepy=0.0):
    rect(img, cam, 60, 1080, 740, 1240, hexc('#4a3f5e'), INK, 5)
    rect(img, cam, 60, 960, 100, 1240, hexc('#4a3f5e'), INK, 5)
    rrect(img, cam, 100, 1010, 300, 1090, 30, hexc('#d8d6e6'), INK, 5)
    hx, hy = 210, 1000 - head_up * 40
    if glow > 0: screen_glow(img, cam, hx + 120, hy, 260, 0.35 * glow)
    circle(img, cam, (hx, hy), 60, lerpc(SKIN, BLUEGLOW, 0.25 * glow), INK, 5)
    poly(img, cam, ellipse_pts(hx - 6, hy - 12, 62, 54, 0, 20, math.pi * 0.9, math.pi * 2.05), HAIR, INK, 5)
    for dx in (14, 38):
        if sleepy > 0.5: line(img, cam, (hx + dx - 8, hy + 2), (hx + dx + 8, hy + 2), INK, 5)
        else: circle(img, cam, (hx + dx, hy + 2), 7, INK)
    polyline(img, cam, ellipse_pts(hx + 26, hy + 26, 14, 8, 0, 8, 0.2, math.pi - 0.2), INK, 4)
    bl = PJ[0]
    top = [(250, 1060)] + [(280 + i * 38, 1010 - 50 * math.sin(math.pi * i / 12)) for i in range(13)] + [(740, 1080)]
    poly(img, cam, top + [(740, 1150), (250, 1150)], bl, INK, 6)

def sc_bed(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 4)
    _bedroom(img, cam, t)
    _bed(img, cam, t)
    flop = 1 - ease_out(seg(t, 0.0, 0.35))
    if flop > 0.01:
        rect(img, cam, 0, 0, 0, 0, INK)
    rrect(img, cam, 770, 820, 990, 930, 18, hexc('#111111'), INK, 5)
    text(img, '22:00', *cam.p(880, 876), 'black', 70, RED, 0)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        text(img, 'z', *cam.p(320 + k * 60, 900 - ph * 160), 'black', int(40 + 30 * ph), CREAM, 6, INK, alpha=math.sin(ph * math.pi) * (t < 1.4))
    if t > 1.3:
        rrect(img, cam, 830, 900, 940, 940, 10, BODY, INK, 4)
        if t % 0.5 < 0.25:
            rays(img, cam, 885, 920, 70, 100, 8, BLUEGLOW, 5)
            text(img, 'bzz', *cam.p(885, 780), 'bold_it', 50, CREAM, 7, INK)

def sc_grab_phone(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 5)
    _bedroom(img, cam, t)
    q = ease_out(seg(t, 0.0, 0.5))
    _bed(img, cam, t, head_up=q, glow=q)
    px = lerp(880, 400, q); py = lerp(920, 880, q)
    rrect(img, cam, px - 55, py - 100, px + 55, py + 100, 16, BODY, INK, 5)
    rrect(img, cam, px - 45, py - 85, px + 45, py + 85, 10, lerpc(hexc('#111111'), BLUEGLOW, q), None, 0)
    limb(img, cam, (px + 40, py + 60), (lerp(1000, 520, q), 1060), PJ[0], 40, 5)
    circle(img, cam, (px + 30, py + 50), 30, SKIN, INK, 4)
    if q > 0.6: sparkle(img, cam, px, py - 120, 40 * math.sin(t * 8))

def sc_five(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 6)
    _bedroom(img, cam, t)
    _bed(img, cam, t, head_up=1, glow=1)
    rrect(img, cam, 345, 780, 455, 980, 16, BODY, INK, 5)
    rrect(img, cam, 355, 795, 445, 965, 10, BLUEGLOW)
    s = back_out(seg(t, 0.05, 0.35))
    bubble(img, cam, 'só 5 minutinhos', 560, 420, (330, 900), s, 64)
    cx, cy = 560, 620
    if s > 0.5:
        circle(img, cam, (cx, cy), 70, CREAM, INK, 6)
        a = -math.pi / 2 + t * 1.2
        line(img, cam, (cx, cy), (cx + math.cos(a) * 50, cy + math.sin(a) * 50), INK, 8)
        text(img, '5', *cam.p(cx, cy - 2), 'black', 60, INK, 0, alpha=0.25)

def sc_pop(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 7)
    img[:] = vgrad(hexc('#1a2140'), hexc('#2f3a5c'))
    screen_glow(img, cam, 540, 1000, 700, 0.25)
    phone(img, cam, 300, 520, 780, 1520, t, off=t * 80)
    q = seg(t, 0.35, 0.9)
    y = lerp(1100, 470, back_out(q, 1.4)); r = lerp(30, 150, ease_out(q))
    if q > 0:
        amanha(img, cam, 540, y, r, t, look=(0, 0.5), squash=-0.3 * math.sin(math.pi * q))
        if q < 1:
            rays(img, cam, 540, 640, 180, 260 + q * 200, 12, BLUEGLOW, 8)
    k = t - 0.9
    if 0 < k < 0.7:
        text(img, 'TCHARAM!', *cam.p(540, 230), 'black', 90, CREAM, 10, INK, scale=back_out(k / 0.14), rot=-0.08)
    if t > 1.0:
        w_ = math.sin(t * 15) * 50
        red_arm(img, cam, (650, 500), (760 + w_, 340), 30, 34)

def sc_thumbgrab(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 9)
    room(img, cam, t, night=1.0, poster=False, window=False)
    tint(img, hexc('#0d1020'), 0.35)
    screen_glow(img, cam, 540, 820, 700, 0.22)
    phone(img, cam, 250, 220, 830, 1420, t, off=t * 30)
    gq = seg(t, 0.2, 0.75)
    sy = 1200 if t < 1.6 else swipe_y(t - 1.6)
    hand_holding(img, cam, 250, 220, 830, 1420, sy, grab=gq, t=t)
    amanha(img, cam, 1010, 470 + math.sin(t * 5) * 8, 120, t, look=(-0.7, 0.8))
    k = t - 1.15
    if k > 0:
        rgba = text_rgba('só mais um...', 'bold_it', 72, RED, 6, INK, 900)
        n = int(k * 14) + 1
        part = text_rgba('só mais um...'[:n], 'bold_it', 72, RED, 6, INK, 900)
        jx = noise1(t * 14, 9) * 4
        blit_rgba(img, part, 540 - rgba.shape[1] / 2 + part.shape[1] / 2 + jx, 160)

def sc_screen(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 10); kind = sh['params']['kind']
    img[:] = vgrad(hexc('#1a2140'), hexc('#0d1020'))
    screen_glow(img, cam, 540, 900, 760, 0.25)
    idx = KINDS.index(kind)
    w = 1080 - 160
    ch = w * 1.25
    q = ease_out(seg(t, 0.0, 0.3))
    off = (idx - 1 + q) * ch
    phone(img, cam, 60, 80, 1020, 1840, t, off=off, start=0)
    if t < 0.3:
        text(img, 'zip!', *cam.p(880, 1500 - q * 400), 'bold_it', 70, CREAM, 8, INK, rot=0.12)
    labels = {'cat': 'miau', 'recipe': 'hmm!', 'fight': 'BAFÃO!'}
    k = t - 0.3
    if k > 0 and kind in labels:
        text(img, labels[kind], *cam.p(540, 230), 'black', 76, CREAM, 9, INK, scale=back_out(k / 0.15))

def sc_cozy(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 13)
    _bedroom(img, cam, t)
    def warm(L, s): circle(L, s(cam), (400, 960), 600, hexc('#ffb36b'))
    alpha_draw(img, warm, 0.18)
    _bed(img, cam, t, head_up=0.6, glow=1.0)
    rrect(img, cam, 345, 800, 455, 990, 16, BODY, INK, 5)
    rrect(img, cam, 355, 815, 445, 975, 10, BLUEGLOW)
    ax = keyed(t, [(0, 700), (0.8, 560), (1.6, 300)])
    amanha(img, cam, ax, 960 - abs(math.sin(t * 6)) * 14, 74, t, look=(-0.6, 0.6))
    red_arm(img, cam, (ax - 50, 1000), (ax - 120, 1050 + 10 * math.sin(t * 10)), 18)
    for k in range(5):
        ph = (t * 0.7 + k / 5) % 1
        x = 250 + k * 90; y = 900 - ph * 300
        s = 18 * math.sin(ph * math.pi)
        circle(img, cam, (x - s * 0.5, y), s * 0.6, hexc('#ff8fa3')); circle(img, cam, (x + s * 0.5, y), s * 0.6, hexc('#ff8fa3'))
        poly(img, cam, [(x - s, y + 2), (x + s, y + 2), (x, y + s * 1.2)], hexc('#ff8fa3'))

def sc_free(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 14)
    img[:] = vgrad(hexc('#f6efdd'), hexc('#e3d4b8'))
    sw = 0.12 * math.sin(t * 3)
    line(img, cam, (540, 120), (540, 420), INK, 6)
    pts = tf([(-250, 0), (250, 0), (330, 320), (250, 640), (-250, 640), (-330, 320)], 540, 440, sw)
    poly(img, cam, pts, hexc('#ffd36b'), INK, 7)
    c = tf([(0, 30)], 540, 440, sw)[0]
    circle(img, cam, c, 22, CREAM, INK, 5)
    c2 = tf([(0, 220)], 540, 440, sw)[0]
    text(img, 'R$ 0,00', *cam.p(*c2), 'black', 110, INK, 0, rot=-sw)
    c3 = tf([(0, 420)], 540, 440, sw)[0]
    text(img, 'não pede nada', *cam.p(*c3), 'bold_it', 56, INK, 0, rot=-sw)
    k = t - 0.5
    if k > 0:
        s = lerp(2.2, 1.0, ease_out(k / 0.18))
        c4 = Cam(s, cam.ox, cam.oy, 540, 1220)
        pts2 = tf([(-330, -100), (330, -100), (330, 100), (-330, 100)], 540, 1220, -0.12)
        polyline(img, c4, pts2, CHECK, 16, True)
        text(img, 'GRÁTIS', *c4.p(540, 1220), 'black', 140, CHECK, 0, rot=0.12, scale=s)
    amanha(img, cam, 900, 1700 - abs(math.sin(t * 6)) * 14, 100, t, look=(-0.6, -0.8))

def sc_clock(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 15)
    _bedroom(img, cam, t)
    tint(img, hexc('#0b0d1a'), 0.4)
    rrect(img, cam, 140, 560, 940, 1060, 50, hexc('#111111'), INK, 8)
    q = seg(t, 0.4, 2.4)
    mins = int(22 * 60 + 180 * ease_in(q))
    hh = (mins // 60) % 24; mm = mins % 60
    s = f'{hh:02d}:{mm:02d}'
    jy = math.sin((t - 2.4) * 40) * 12 * math.exp(-(t - 2.4) * 6) if t > 2.4 else 0
    text(img, s, *cam.p(540, 810 + jy), 'black', 250, RED, 0)
    if t > 2.4 and t < 2.8:
        rays(img, cam, 540, 810, 420, 470 + (t - 2.4) * 200, 12, CREAM, 8)
    _bed(img, cam, t, head_up=1, glow=1)
    rrect(img, cam, 345, 800, 455, 990, 16, BODY, INK, 5) if False else None

def sc_battery(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 16)
    img[:] = vgrad(hexc('#1a2140'), hexc('#0d1020'))
    lvl = lerp(0.62, 0.05, ease_io(seg(t, 0.1, 1.3)))
    rrect(img, cam, 220, 620, 800, 1200, 50, hexc('#2a2a33'), CREAM, 12)
    rrect(img, cam, 800, 790, 870, 1030, 18, CREAM)
    col = CHECK if lvl > 0.3 else (GOLD if lvl > 0.12 else RED)
    blink = (lvl < 0.1 and (t * 3) % 1 < 0.5)
    if not blink:
        rrect(img, cam, 250, 650, 250 + 520 * lvl + 0.1, 1170, 30, col)
    text(img, f'{int(lvl * 100)}%', *cam.p(510, 430), 'black', 150, RED if lvl < 0.12 else CREAM, 10, INK)
    amanha(img, cam, 860, 1620 - abs(math.sin(t * 5)) * 10, 100, t, look=(-0.6, -0.8))
    red_arm(img, cam, (810, 1560), (700 + 20 * math.sin(t * 8), 1190), 20)

def sc_book(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 17)
    room(img, cam, t, night=1.0, floor_y=1300, poster=False, window=False)
    rect(img, cam, 200, 1000, 880, 1300, hexc('#5a4a62'), INK, 6)
    rect(img, cam, 170, 970, 910, 1010, hexc('#6a5a72'), INK, 6)
    rect(img, cam, 300, 880, 760, 970, hexc('#3f7f86'), INK, 6)
    rect(img, cam, 320, 860, 740, 885, PAPER, INK, 4)
    text(img, 'LIVRO', *cam.p(530, 926), 'black', 48, CREAM, 0)
    q = ease_out(seg(t, 0.1, D))
    def dusty(L, s):
        c = s(cam)
        for i in range(int(90 * q)):
            circle(L, c, (310 + rnd(i, 3) * 440, 860 + rnd(i, 4) * 110), 5 + 7 * rnd(i, 5), hexc('#cfc8bb'))
    alpha_draw(img, dusty, 0.65)
    cobweb(img, cam, 910, 970, -1, -1, 300, q)
    sy = keyed(t, [(0, -60), (0.4, -60), (1.4, 760)]) + (math.sin(t * 7) * 12 if t > 1.4 else 0)
    line(img, cam, (620, -20), (620, sy), hexc('#f0ece4'), 3)
    circle(img, cam, (620, sy), 24, INK)
    for j in range(4):
        for s_ in (-1, 1):
            polyline(img, cam, [(620, sy), (620 + s_ * 32, sy - 18 + j * 10), (620 + s_ * 54, sy + 10 + j * 10)], INK, 5)
    for j in range(12):
        ph = (t * 0.5 + rnd(j, 9)) % 1
        circle(img, cam, (rnd(j, 7) * W, ph * 1300), 4 + 4 * rnd(j, 8), hexc('#9aa3c2'))
    # glow of the phone off-screen
    screen_glow(img, cam, 0, 800, 600, 0.18)

def _livingroom(img, cam, t):
    room(img, cam, t, night=1.0, floor_y=1320, poster=False, window=True)
    tint(img, hexc('#0b0d1a'), 0.35)
    sc = hexc('#5d6a8a')
    rrect(img, cam, 120, 820, 960, 1180, 60, sc, INK, 6)
    rrect(img, cam, 90, 1000, 220, 1330, 40, lerpc(sc, INK, 0.15), INK, 6)
    rrect(img, cam, 860, 1000, 990, 1330, 40, lerpc(sc, INK, 0.15), INK, 6)
    rrect(img, cam, 180, 1130, 900, 1300, 40, lerpc(sc, CREAM, 0.1), INK, 6)

def _grandpa(img, cam, t, x=540, scroll=True, enemy=False, look=0.3):
    person(img, cam, x, 1440, 6.4, t, cols=OLD_C, pose='sit', age=1.0, headband=False, glasses=True, beard=1.0,
           hunch=0.6, mouth='neutral', look=look, head_down=0.35, wind=0.0, blink_seed=19)
    px, py = x + 150, 1030
    screen_glow(img, cam, x + 110, 900, 230, 0.28)
    rrect(img, cam, px - 45, py - 80, px + 45, py + 80, 14, BODY, INK, 4)
    rrect(img, cam, px - 36, py - 66, px + 36, py + 66, 8, BLUEGLOW)
    if scroll:
        ty = py + 40 - 70 * ((t * 1.4) % 1)
        circle(img, cam, (px + 20, ty), 20, SKIN, INK, 4)
    if enemy:
        amanha(img, cam, x - 90, 640 - abs(math.sin(t * 4)) * 8, 64, t, look=(1, 0.8))
        red_arm(img, cam, (x - 40, 680), (px + 20, py + 30), 16)

def sc_grandpa(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 18)
    _livingroom(img, cam, t)
    _grandpa(img, cam, t)
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        text(img, 'zip', *cam.p(780 + k * 20, 900 - ph * 220), 'bold_it', 40, BLUEGLOW, 0, alpha=math.sin(ph * math.pi))

def sc_blueface(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 19)
    img[:] = hexc('#0d1020')
    screen_glow(img, cam, 540, 1000, 900, 0.3)
    person(img, cam, 520, 2700, 19.0, t, cols=OLD_C, pose='idle', age=1.0, headband=False, glasses=True, beard=1.0,
           hunch=0.2, mouth='neutral', look=0.0, head_down=0.0, wind=0.0, blink_seed=99)
    tint(img, hexc('#3f6fd0'), 0.25)
    flick = (t * 1.4) % 1
    for ex in (548, 700):
        rrect(img, cam, ex - 26, 915, ex + 26, 950, 6, lerpc(BLUEGLOW, CREAM, flick))
    for j in range(5):
        ph = (t * 0.9 + j / 5) % 1
        rect(img, cam, 120 + j * 190, 1700 - ph * 300, 200 + j * 190, 1760 - ph * 300, lerpc(BLUEGLOW, hexc('#0d1020'), ph))

def sc_thumbs_up(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 20)
    img[:] = vgrad(hexc('#1a2140'), hexc('#0d1020'))
    screen_glow(img, cam, 540, 820, 700, 0.22)
    per = D / 3
    k = min(2, int(t / per))
    local = t - k * per
    sy = swipe_y(local, period=per, amp=600)
    off = (k + seg(local / per, 0, 0.45)) * 900
    phone(img, cam, 250, 220, 830, 1420, t, off=off, start=2)
    hand_holding(img, cam, 250, 220, 830, 1420, sy, skin=lerpc(SKIN, hexc('#e9c7ad'), 0.6), sleeve=OLD_C[0], grab=0.0, t=t)
    for i in range(k + 1):
        a = 1.0 if i < k else back_out(seg(local, 0.0, 0.2))
        text(img, 'subindo', *cam.p(240 + i * 300, 120 + i * 40), 'bold_it', 52, CREAM, 7, INK, scale=a)

def sc_shoulder(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 21)
    _livingroom(img, cam, t)
    _grandpa(img, cam, t, enemy=True)

def sc_call(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 23)
    _livingroom(img, cam, t)
    _grandpa(img, cam, t, x=620)
    rect(img, cam, -60, 300, 160, 1330, hexc('#ffd36b'), INK, 6)
    yx = keyed(t, [(0, -40), (0.4, 120)])
    person(img, cam, yx, 1460, 6.2, t, cols=PJ, pose='idle', face=1, look=0.8, mouth='neutral', headband=False, blink_seed=5, wind=0.0)
    bubble(img, cam, 'vô?', 330, 520, (190, 760), back_out(seg(t, 0.15, 0.4)), 70)

def sc_noanswer(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 24)
    _livingroom(img, cam, t)
    _grandpa(img, cam, t, x=540, look=0.3)
    n = int(t / 0.25) % 4
    bubble(img, cam, '.' * max(1, n) + ' ' * (3 - max(1, n)), 340, 520, (480, 700), 1.0, 80)
    for k in range(2):
        line(img, cam, (900, 300 + k * 60), (980, 300 + k * 60), hexc('#9aa3c2'), 4)

def sc_off(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 25)
    img[:] = hexc('#0d1020')
    q = seg(t, 0.15, 0.4)
    screen_glow(img, cam, 540, 900, 760, 0.25 * (1 - q))
    if q < 1:
        def collapse(L, x0, y0, x1, y1):
            pass
        phone(img, cam, 160, 120, 920, 1800, t, off=200, on=1 - q)
        if 0 < q < 1:
            hh = lerp(800, 4, ease_in(q))
            rect(img, cam, 200, 960 - hh, 880, 960 + hh, hexc('#ffffff'))
    else:
        phone(img, cam, 160, 120, 920, 1800, t, on=0.0)
        k = t - 0.4
        if k < 0.4:
            text(img, 'clic.', *cam.p(540, 960), 'bold_it', 80, CREAM, 8, INK, alpha=1 - k / 0.4)

def sc_reflection(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 26)
    img[:] = hexc('#0d1020')
    rv = seg(t, 0.2, 1.4)
    def refl(L, x0, y0, x1, y1):
        lay = L.copy()
        lay[:] = hexc('#0b0b10')
        person(lay, cam, 540, 2600, 17.0, t, cols=PJ, pose='idle', look=0.0, mouth='sad' if t > 1.6 else 'neutral',
               headband=False, blink_seed=7, wind=0.0, age=0.0)
        if t > 1.8:
            amanha(lay, cam, 840, 520 + math.sin(t * 4) * 10, 90, t, look=(-0.8, 0.3))
            red_arm(lay, cam, (780, 560), (700 + 40 * math.sin(t * 10), 470), 18)
        g = cv2.cvtColor(lay, cv2.COLOR_RGB2GRAY)
        g3 = cv2.merge([g, g, g])
        g3 = (g3.astype(np.float32) * 0.42 * rv).astype(np.uint8)
        np.copyto(L, np.maximum(L, cv2.addWeighted(g3, 1.0, np.full_like(g3, (6, 8, 18)), 1.0, 0)))
    phone(img, cam, 160, 120, 920, 1800, t, on=0.0, refl=refl)
    if t > 1.8:
        sparkle(img, cam, 850, 480, 40 * abs(math.sin(t * 5)), RED)

def sc_infinite(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 27)
    img[:] = vgrad(hexc('#1a2140'), hexc('#05060c'))
    off = t * 900
    for col_x, sc_, sp in ((200, 0.55, 0.6), (540, 1.0, 1.0), (880, 0.55, 0.7)):
        w = 340 * sc_
        x0 = col_x - w / 2
        def fn(L, x0=x0, w=w, sp=sp):
            feed(L, cam, x0, -200, x0 + w, H + 200, off * sp, t, start=int(col_x))
        clip_draw(img, fn, [[(x0, 0), (x0 + w, 0), (x0 + w, H), (x0, H)]])
        line(img, cam, (x0 - 4, 0), (x0 - 4, H), INK, 8); line(img, cam, (x0 + w + 4, 0), (x0 + w + 4, H), INK, 8)
    def fade(L, s):
        rect(L, s(ID), 0, 1500, W, H, hexc('#05060c'))
    alpha_draw(img, fade, 0.6)
    n = int(1000 + t * 4800)
    rrect(img, cam, 270, 120, 810, 300, 30, INK, CREAM, 5)
    text(img, f'{n:,}'.replace(',', '.'), *cam.p(540, 205), 'black', 110, RED, 0)
    text(img, 'vídeos', *cam.p(540, 360), 'black', 64, CREAM, 8, INK)
    text(img, '∞', *cam.p(540, 1700), 'black', 220, CREAM, 10, INK)

def sc_lastpage(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 28)
    img[:] = vgrad(hexc('#2a3358'), hexc('#0d1020'))
    for k in range(14):
        y = 1100 + k * k * 6 + k * 30
        line(img, cam, (-60, y), (W + 60, y), hexc('#3a4470'), 3)
    for k in range(9):
        line(img, cam, (540, 1100), (540 + (k - 4) * 400, H + 100), hexc('#3a4470'), 3)
    rect(img, cam, -60, 1100, W + 60, 1104, INK)
    s = lerp(1.0, 0.45, ease_out(t / D))
    dx, dy = 540, lerp(1000, 1080, t / D)
    rect(img, cam, dx - 110 * s, dy - 280 * s, dx + 110 * s, dy, hexc('#ffd36b'), INK, 6)
    rect(img, cam, dx - 90 * s, dy - 260 * s, dx + 90 * s, dy, hexc('#7a5234'), INK, 4)
    text(img, 'ÚLTIMA', *cam.p(dx, dy - 400 * s), 'black', max(14, int(64 * s)), CREAM, 7, INK)
    text(img, 'PÁGINA', *cam.p(dx, dy - 330 * s), 'black', max(14, int(64 * s)), CREAM, 7, INK)
    bob = abs(math.sin(t * 10)) * 20
    person(img, cam, 540, 1900 - bob, 8.0, t, cols=PJ, pose='reach', face=1, look=0.6, mouth='sad' if t > 1.5 else 'neutral',
           headband=False, blink_seed=3, wind=0.6)
    amanha(img, cam, dx + 160 * s, dy - 60 * s, 60 * s + 10, t, look=(-0.6, 0.6))
    red_arm(img, cam, (dx + 140 * s, dy - 50 * s), (dx + 60 * s, dy - 120 * s + 10 * math.sin(t * 12)), max(6, 14 * s))
    for j in range(4):
        ph = (t * 1.4 + j / 4) % 1
        line(img, cam, (100 + j * 260, 1600 + ph * 200), (100 + j * 260, 1680 + ph * 200), hexc('#5a6490'), 6)

def _stamp_row(img, cam, y, icon, label, k):
    rrect(img, cam, 140, y - 120, 940, y + 120, 30, PAPER, INK, 6)
    icon(img, cam, 260, y)
    text_left(img, label, cam.p(370, y), 'black', 76, INK)
    if k > 0:
        s = lerp(2.0, 1.0, ease_out(k / 0.16))
        c = Cam(s, cam.ox, cam.oy, 860, y)
        pts = [(800, y - 50), (920, y + 50)]
        line(img, c, (800, y - 50), (920, y + 50), RED, 22)
        line(img, c, (920, y - 50), (800, y + 50), RED, 22)
        if k < 0.25: rays(img, cam, 860, y, 80 + k * 200, 120 + k * 300, 8, CREAM, 6)

def _ico_inf(img, cam, x, y):
    polyline(img, cam, [(x + 50 * math.cos(a) / (1 + math.sin(a) ** 2), y + 50 * math.sin(a) * math.cos(a) / (1 + math.sin(a) ** 2)) for a in np.linspace(0, 2 * math.pi, 40)], INK, 12, True)

def _ico_pause(img, cam, x, y):
    rect(img, cam, x - 34, y - 46, x - 10, y + 46, INK); rect(img, cam, x + 10, y - 46, x + 34, y + 46, INK)

def _ico_you(img, cam, x, y):
    circle(img, cam, (x, y - 28), 26, hexc('#c9c2b6'), INK, 5)
    rrect(img, cam, x - 40, y + 4, x + 40, y + 60, 24, hexc('#c9c2b6'), INK, 5)

def sc_stamps(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 29); ev = sh['events']
    img[:] = vgrad(hexc('#f6efdd'), hexc('#e3d4b8'))
    rows = [(_ico_inf, 'sem fim', ev['s1']), (_ico_pause, 'sem pausa', ev['s2']), (_ico_you, 'sem você', ev['s3'])]
    for i, (ic, lab, st) in enumerate(rows):
        a = seg(t, st - 0.3, st)
        if a <= 0: continue
        _stamp_row(img, Cam(1.0, cam.ox + (1 - ease_out(a)) * -300, cam.oy), 520 + i * 330, ic, lab, t - st)
    k = t - ev['s3']
    if k > 0:
        gray_down(img, 0.5 * ease_out(k / 0.4))

def sc_again(img, t, sh, ctx):
    D = ctx['D']; ev = sh['events']
    if t < ev['cut']:
        cam = cam3(t, 30)
        img[:] = vgrad(hexc('#2a3358'), hexc('#0d1020'))
        r = 260
        amanha(img, cam, 540, 820 + math.sin(t * 5) * 10, r, t, look=(0, 0.2), frost=ease_out(seg(t, 0.25, 0.5)))
        if t > 0.25 and t < 0.9:
            sparkle(img, cam, 610, 900, 110 * math.sin(math.pi * seg(t, 0.25, 0.8)), hexc('#ffffff'))
            text(img, 'ting!', *cam.p(820, 700), 'bold_it', 70, CREAM, 8, INK)
    else:
        sh2 = dict(sh); sh2['params'] = {'mode': 'open'}
        sc_swipe(img, t - ev['cut'], sh2, {'D': D - ev['cut']})
        k = t - ev['cut']
        if k < 0.6:
            text(img, 'peguei!', *ID.p(540, 1600), 'black', 90, CREAM, 10, INK, scale=back_out(k / 0.14))

SCENES = {
    'swipe': sc_swipe, 'thief': sc_thief, 'door': sc_door, 'bed': sc_bed, 'grab_phone': sc_grab_phone, 'five': sc_five,
    'pop': sc_pop, 'smile': sc_smile, 'thumbgrab': sc_thumbgrab, 'screen': sc_screen, 'cozy': sc_cozy, 'free': sc_free,
    'clock': sc_clock, 'battery': sc_battery, 'book': sc_book, 'grandpa': sc_grandpa, 'blueface': sc_blueface,
    'thumbs_up': sc_thumbs_up, 'shoulder': sc_shoulder, 'call': sc_call, 'noanswer': sc_noanswer, 'off': sc_off,
    'reflection': sc_reflection, 'infinite': sc_infinite, 'lastpage': sc_lastpage, 'stamps': sc_stamps, 'again': sc_again,
}
