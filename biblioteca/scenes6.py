"""MAIS CINCO – sets, props and scenes."""
import math
import numpy as np, cv2
import chars
from gfx import *
from chars import *
from scenes import dust, clip_draw, handheld, ridge
from scenes3a import (cam3, keyed, moving, rnd, gray_down, tint, tf, text_left, person, arms, bubble, rays, room,
                      amanha, red_arm, cobweb, sc_smile, HERO_C, OLD_C, WALL, FLOOR, TEALISH, CHECK, PAPER, ICE)
from scenes5 import _bed, PJ, _stamp_row

DAWN = (hexc('#f6b07a'), hexc('#ffe3b0'))
CAP = hexc('#34406a')
BUS = hexc('#3f8f9a'); BUS_D = hexc('#2c6b74')
COFFEE = hexc('#6b4226')

def mais_cinco(img, cam, x, y, r, t, look=(0, 0), frost=0.0, squash=0.0, cap=True, fingers=False):
    amanha(img, cam, x, y, r, t, look=look, frost=frost, squash=squash)
    if cap:
        tip = (x + r * 0.95, y - r * 1.05 + math.sin(t * 4) * r * 0.06)
        poly(img, cam, [(x - r * 0.62, y - r * 0.62), (x + r * 0.55, y - r * 0.72), tip], CAP, INK, max(2.5, r * 0.05))
        line(img, cam, (x - r * 0.66, y - r * 0.6), (x + r * 0.6, y - r * 0.7), CREAM, max(4, r * 0.12))
        circle(img, cam, tip, r * 0.14, CREAM, INK, max(2, r * 0.04))
    if fingers:
        hx, hy = x + r * 1.15, y - r * 0.1
        circle(img, cam, (hx, hy), r * 0.28, RED, INK, max(2, r * 0.05))
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.32
            line(img, cam, (hx, hy), (hx + math.cos(a) * r * 0.42, hy + math.sin(a) * r * 0.42), INK, max(4, r * 0.11))
            line(img, cam, (hx, hy), (hx + math.cos(a) * r * 0.42, hy + math.sin(a) * r * 0.42), RED, max(2, r * 0.07))

def alarm(img, cam, x, y, s, t, label='06:00', ring=0.0, col=RED):
    sh = math.sin(t * 60) * 8 * s * ring
    x += sh
    for sx in (-1, 1):
        circle(img, cam, (x + sx * 120 * s, y - 150 * s), 46 * s, GOLD, INK, 5 * s)
        line(img, cam, (x + sx * 100 * s, y + 140 * s), (x + sx * 140 * s, y + 200 * s), INK, 14 * s)
    rrect(img, cam, x - 220 * s, y - 140 * s, x + 220 * s, y + 150 * s, 50 * s, hexc('#e9e4dc'), INK, 6 * s)
    rrect(img, cam, x - 180 * s, y - 95 * s, x + 180 * s, y + 105 * s, 24 * s, hexc('#111111'), INK, 4 * s)
    text(img, label, *cam.p(x, y + 5 * s), 'black', int(150 * s), col, 0)
    if ring > 0:
        for k in range(3):
            a = -math.pi / 2 + (k - 1) * 0.6
            for sx in (-1, 1):
                polyline(img, cam, ellipse_pts(x, y, (260 + k * 40) * s, (200 + k * 30) * s, 0, 6, -math.pi / 2 + sx * 0.9 - 0.25, -math.pi / 2 + sx * 0.9 + 0.25), CREAM, 7 * s)
        if (t * 6) % 1 < 0.5:
            text(img, 'TRIM!', *cam.p(x, y - 300 * s), 'black', int(80 * s), CREAM, 9, INK, rot=0.1 * math.sin(t * 20))

def snooze_button(img, cam, x, y, s, press=0.0, label='SONECA'):
    d = 26 * s * press
    ellipse(img, cam, x, y + 40 * s, 260 * s, 80 * s, hexc('#2a2a33'), 0, INK, 6 * s)
    ellipse(img, cam, x, y + 10 * s + d, 230 * s, 70 * s, hexc('#b8bec6'), 0, INK, 5 * s)
    rect(img, cam, x - 230 * s, y - 40 * s + d, x + 230 * s, y + 10 * s + d, hexc('#b8bec6'))
    ellipse(img, cam, x, y - 40 * s + d, 230 * s, 70 * s, hexc('#dfe3e8'), 0, INK, 5 * s)
    text(img, label, *cam.p(x, y - 40 * s + d), 'black', int(70 * s), INK, 0)
    line(img, cam, (x - 230 * s, y - 40 * s + d), (x - 230 * s, y + 10 * s + d), INK, 5 * s)
    line(img, cam, (x + 230 * s, y - 40 * s + d), (x + 230 * s, y + 10 * s + d), INK, 5 * s)

def slam_cycle(t, period=1.1):
    """returns (hand_y_offset 0..1 where 1=down, press 0..1, hit_age or None)."""
    ph = (t % period) / period
    if ph < 0.25: return 0.0, 0.0, None
    if ph < 0.38:
        q = (ph - 0.25) / 0.13; return ease_in(q), 0.0, None
    k = (ph - 0.38) * period
    up = ease_io(clamp((ph - 0.55) / 0.4))
    return 1 - up, 1 - up, k

def nightstand_bg(img, cam, t, night=0.35):
    wall = lerpc(lerpc(WALL, hexc('#f0c08e'), 0.3), hexc('#2f3a5c'), night)
    img[:] = vgrad(lerpc(wall, CREAM, 0.15), wall)
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, 1250, lerpc(wall, INK, 0.035))
    def sun(L, s): poly(L, s(cam), [(-100, 200), (300, 120), (900, 1500), (300, 1600)], hexc('#ffe3a0'))
    alpha_draw(img, sun, 0.12 * (1 - night))
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#8a5e3c'), INK, 6)
    for k in range(4):
        line(img, cam, (-60, 1320 + k * 140), (W + 60, 1320 + k * 140), hexc('#7a5234'), 5)

def sc_slam(img, t, sh, ctx):
    """loop frame: alarm on top, giant SONECA button, red hand slamming."""
    D = ctx['D']; mode = sh['params'].get('mode', 'open')
    tl = t - D if mode == 'end' else t
    cam = cam3(tl, 1, amp=1.0)
    nightstand_bg(img, cam, tl)
    hy, press, hit = slam_cycle(tl + 1.1 * 40)
    alarm(img, cam, 540, 380, 0.85, tl, '06:00', ring=1.0 if hit is None else 0.0)
    snooze_button(img, cam, 540, 1240, 1.25, press)
    hx = 540; hy_ = lerp(760, 1060, hy)
    red_arm(img, cam, (1300, 380), (hx + 40, hy_), 60, 90)
    if hit is not None and hit < 0.35:
        rays(img, cam, 540, 1180, 300 + hit * 300, 380 + hit * 450, 12, CREAM, 10)
        text(img, 'PLAC!', *cam.p(280, 1500), 'black', 110, CREAM, 12, INK, scale=back_out(hit / 0.12), rot=-0.12)
        text(img, '+5', *cam.p(820, 940 - hit * 200), 'black', 100, RED, 10, INK, alpha=1 - hit / 0.35)

def sc_piggy(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 2); mode = sh['params']['mode']
    img[:] = vgrad(hexc('#f6efdd'), hexc('#e3d4b8'))
    px, py = 540, 1080
    crack = ease_out(seg(t, 0.4, 0.9)) if mode == 'lose' else 0.0
    ellipse(img, cam, px, py, 300, 230, hexc('#f4a3c0'), 0, INK, 7)
    circle(img, cam, (px + 270, py - 20), 70, hexc('#f4a3c0'), INK, 6)
    for dx in (250, 290):
        circle(img, cam, (px + dx, py - 20), 10, INK)
    poly(img, cam, [(px - 100, py - 210), (px - 40, py - 300), (px, py - 200)], hexc('#f4a3c0'), INK, 6)
    for lx in (-180, -60, 80, 180):
        rect(img, cam, px + lx - 30, py + 180, px + lx + 30, py + 290, hexc('#f4a3c0'), INK, 6)
    rect(img, cam, px - 80, py - 230, px + 80, py - 210, INK)
    text(img, 'TEMPO', *cam.p(px, py + 20), 'black', 80, hexc('#b8607e'), 0)
    if mode == 'gain':
        for k in range(4):
            q = seg(t, 0.2 + k * 0.45, 0.6 + k * 0.45)
            if 0 < q < 1:
                cx, cy = px, lerp(300, py - 220, ease_in(q))
                circle(img, cam, (cx, cy), 70, GOLD, INK, 6)
                text(img, '+5', *cam.p(cx, cy), 'black', 60, INK, 0)
            if 0.95 < q < 1.0 or (q >= 1 and t - (0.6 + k * 0.45) < 0.2):
                text(img, 'plim!', *cam.p(px + 230, 700), 'bold_it', 56, CREAM, 7, INK)
        amanha(img, cam, 900, 420 + math.sin(t * 5) * 10, 100, t, look=(-0.6, 0.8))
        text(img, 'economizando?', *cam.p(540, 300), 'bold_it', 64, INK, 0, alpha=seg(t, 1.2, 1.5))
    else:
        if crack > 0:
            pts = [(px - 40, py - 220), (px + 10, py - 120), (px - 30, py - 20), (px + 30, py + 80), (px - 10, py + 220)]
            polyline(img, cam, pts[:1 + int(crack * 4)], INK, 9)
        for k in range(7):
            q = seg(t, 0.8 + k * 0.28, 1.6 + k * 0.28)
            if q <= 0: continue
            cx = px + (k - 3) * 60 + q * (k - 3) * 120; cy = py + 200 + q * 900 + 400 * q * q
            if cy < 2100:
                circle(img, cam, (cx, cy), 46, GOLD, INK, 5)
                text(img, '-5', *cam.p(cx, cy), 'black', 42, RED, 0)
        if t > 0.9:
            text(img, 'CRACK!', *cam.p(540, 500), 'black', 110, CREAM, 12, INK, scale=back_out(seg(t, 0.9, 1.05)), rot=-0.1)

def sc_ring(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 4)
    room(img, cam, t, night=0.35, floor_y=1260, poster=False, window=True)
    rect(img, cam, 760, 960, 1000, 1260, hexc('#5a4a62'), INK, 5)
    rect(img, cam, 740, 940, 1020, 970, hexc('#6a5a72'), INK, 5)
    _bed(img, cam, t, sleepy=1.0)
    alarm(img, cam, 880, 830, 0.42, t, '06:00', ring=1.0)

def sc_eye(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 5)
    img[:] = SKIN
    poly(img, cam, ellipse_pts(540, 120, 900, 520, 0, 30, 0, math.pi), HAIR, INK, 8)
    o = ease_out(seg(t, 0.15, 0.55))
    for ex, open_ in ((300, 0.0), (780, o)):
        ellipse(img, cam, ex, 960, 190, 150 * max(0.05, open_), CREAM, 0, INK, 8)
        if open_ > 0.2:
            circle(img, cam, (ex + 10 * math.sin(t * 3), 960), 80 * open_, hexc('#5b3a24'), INK, 6)
            circle(img, cam, (ex + 10 * math.sin(t * 3), 960), 40 * open_, INK)
            circle(img, cam, (ex - 20, 930), 18 * open_, CREAM)
        polyline(img, cam, ellipse_pts(ex, 960, 200, 160 * max(0.06, open_), 0, 20, math.pi, 2 * math.pi), INK, 12)
        line(img, cam, (ex - 170, 740 - 40 * open_), (ex + 170, 720 - 60 * open_), HAIR, 26)
    if t > 0.5:
        text(img, 'hm?', *cam.p(820, 600), 'bold_it', 70, INK, 0)

def sc_plan(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 6)
    img[:] = vgrad(*DAWN)
    sy = lerp(1100, 560, ease_out(seg(t, 0.0, D)))
    circle(img, cam, (540, sy), 180, hexc('#fff3c9'))
    for i in range(12):
        a = i * math.pi / 6 + t * 0.4
        line(img, cam, (540 + math.cos(a) * 220, sy + math.sin(a) * 220), (540 + math.cos(a) * 300, sy + math.sin(a) * 300), hexc('#fff3c9'), 12)
    r = list(ridge(61, 20, 50, 1150))
    poly(img, cam, r + [(1380, 2200), (-300, 2200)], hexc('#c9a27a'))
    q = back_out(seg(t, 0.75, 1.1))
    if q > 0.02:
        c = Cam(q, cam.ox, cam.oy, 540, 1000)
        rrect(img, c, 220, 760, 860, 1240, 20, YEL if False else hexc('#f7d64a'), INK, 6)
        text(img, 'PLANO', *c.p(540, 830), 'black', 64, INK, 0)
        for k, s_ in enumerate(('acordar cedo', 'café com calma', 'chegar no horário')):
            text_left(img, '☐ ' + s_ if False else '- ' + s_, c.p(270, 920 + k * 90), 'xbold', 48, INK)
    for k in range(4):
        ph = (t * 0.8 + k / 4) % 1
        bird(img, cam, -100 + ph * 1300, 380 + k * 40, 1.4, t, k)

def sc_pop(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 7)
    room(img, cam, t, night=0.35, floor_y=1260, poster=False, window=True)
    _bed(img, cam, t, head_up=0.0, sleepy=0.0)
    q = seg(t, 0.3, 0.85)
    y = lerp(1040, 640, back_out(q, 1.4))
    if q > 0:
        mais_cinco(img, cam, 520, y, lerp(30, 130, ease_out(q)), t, look=(0, 0.6), squash=-0.3 * math.sin(math.pi * q))
    k = t - 0.85
    if 0 < k < 0.8:
        text(img, 'bom dia!', *cam.p(540, 330), 'black', 84, CREAM, 10, INK, scale=back_out(k / 0.14))
    if t > 0.9:
        red_arm(img, cam, (630, 650), (740 + math.sin(t * 14) * 50, 500), 26, 30)

def sc_smile5(img, t, sh, ctx):
    sc_smile(img, t, sh, ctx)
    D = ctx['D']; cam = cam3(t, 7)
    r = 285 if sh['params']['mode'] == 'a' else 270
    x = 540 if sh['params']['mode'] == 'a' else 470
    y = 740 if sh['params']['mode'] == 'a' else 760
    tip = (x + r * 0.95, y - r * 1.05)
    poly(img, cam, [(x - r * 0.62, y - r * 0.62), (x + r * 0.55, y - r * 0.72), tip], CAP, INK, 8)
    line(img, cam, (x - r * 0.66, y - r * 0.6), (x + r * 0.6, y - r * 0.7), CREAM, 30)
    circle(img, cam, tip, r * 0.14, CREAM, INK, 6)

def sc_whisper(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 9)
    nightstand_bg(img, cam, t)
    n_press = min(3, int(max(0, t - 0.3) / 1.1) + 1)
    hy, press, hit = slam_cycle(t + 1.1 * 40 - 0.3) if t > 0.3 else (0.0, 0.0, None)
    label = ['06:00', '06:05', '06:10', '06:15'][min(3, int(max(0, t - 0.75) / 1.1) + (1 if t > 0.75 else 0))]
    alarm(img, cam, 540, 560, 1.0, t, label, ring=1.0 if t < 0.7 else 0.0)
    snooze_button(img, cam, 540, 1240, 1.25, press)
    red_arm(img, cam, (1300, 380), (580, lerp(760, 1060, hy)), 60, 90)
    if hit is not None and hit < 0.35:
        rays(img, cam, 540, 1180, 300 + hit * 300, 380 + hit * 450, 12, CREAM, 10)
        text(img, 'PLAC!', *cam.p(280, 1500), 'black', 100, CREAM, 12, INK, scale=back_out(hit / 0.12), rot=-0.12)
    k = t - 1.6
    if k > 0:
        s = 'mais cinco minutinhos...'
        full = text_rgba(s, 'bold_it', 66, RED, 6, INK, 2000)
        part = text_rgba(s[:int(k * 15) + 1], 'bold_it', 66, RED, 6, INK, 2000)
        blit_rgba(img, part, 540 - full.shape[1] / 2 + part.shape[1] / 2 + noise1(t * 14, 3) * 4, 160)

def _bedroom_cozy(img, cam, t, warm=0.0, pillow=0.0):
    room(img, cam, t, night=0.35, floor_y=1260, poster=False, window=True)
    if warm > 0:
        def w(L, s): circle(L, s(cam), (420, 1000), 640, hexc('#ffb36b'))
        alpha_draw(img, w, 0.25 * warm)
    _bed(img, cam, t, sleepy=1.0)

def sc_pillow(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 10)
    room(img, cam, t, night=0.35, floor_y=1260, poster=False, window=True)
    rect(img, cam, 60, 1080, 740, 1240, hexc('#4a3f5e'), INK, 5)
    rect(img, cam, 60, 960, 100, 1240, hexc('#4a3f5e'), INK, 5)
    p = ease_out(seg(t, 0.1, 1.2))
    rrect(img, cam, 100 - 30 * p, 1010 - 90 * p, 300 + 60 * p, 1090, 30 + 40 * p, hexc('#eeecf6'), INK, 5)
    for k in range(5):
        ph = (t * 0.8 + k / 5) % 1
        cloud(img, cam, 220 + (k - 2) * 90, 860 - ph * 260, 0.25 * math.sin(ph * math.pi) + 0.05, hexc('#ffffff'))
    hx, hy = 210, 960 - 90 * p
    circle(img, cam, (hx, hy), 60, SKIN, INK, 5)
    poly(img, cam, ellipse_pts(hx - 6, hy - 12, 62, 54, 0, 20, math.pi * 0.9, math.pi * 2.05), HAIR, INK, 5)
    for dx in (14, 38): line(img, cam, (hx + dx - 8, hy + 2), (hx + dx + 8, hy + 2), INK, 5)
    polyline(img, cam, ellipse_pts(hx + 26, hy + 22, 14, 8, 0, 8, 0.2, math.pi - 0.2), INK, 4)
    top = [(250, 1060)] + [(280 + i * 38, 1010 - 50 * math.sin(math.pi * i / 12)) for i in range(13)] + [(740, 1080)]
    poly(img, cam, top + [(740, 1150), (250, 1150)], PJ[0], INK, 6)
    mais_cinco(img, cam, 520, 820 - abs(math.sin(t * 6)) * 14, 80, t, look=(-0.8, 0.6))
    red_arm(img, cam, (460, 840), (330, 920 - 20 * abs(math.sin(t * 9))), 18)
    text(img, 'fofinho', *cam.p(620, 600), 'bold_it', 56, CREAM, 7, INK, alpha=seg(t, 0.5, 0.8))

def sc_blanket(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 11)
    _bedroom_cozy(img, cam, t, warm=ease_out(seg(t, 0.1, 0.9)))
    for k in range(5):
        ph = (t * 0.7 + k / 5) % 1
        polyline(img, cam, [(320 + k * 90, 980 - ph * 220), (340 + k * 90, 950 - ph * 220), (320 + k * 90, 920 - ph * 220)], hexc('#ffe3b0'), 7)
    tx, ty = 900, 640
    rrect(img, cam, tx - 30, ty - 260, tx + 30, ty + 160, 30, CREAM, INK, 5)
    circle(img, cam, (tx, ty + 180), 56, CREAM, INK, 5); circle(img, cam, (tx, ty + 180), 42, RED)
    lv = ease_out(seg(t, 0.2, 1.3))
    rrect(img, cam, tx - 14, lerp(ty + 140, ty - 220, lv), tx + 14, ty + 170, 14, RED)
    mais_cinco(img, cam, 600, 880 - abs(math.sin(t * 5)) * 10, 70, t, look=(-0.8, 0.4))
    red_arm(img, cam, (560, 910), (470, 1010 + 10 * math.sin(t * 10)), 16)

def sc_world(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 12)
    img[:] = WALL
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, H + 20, lerpc(WALL, INK, 0.035))
    rect(img, cam, 140, 260, 940, 1260, hexc('#7a5234'), INK, 6)
    rect(img, cam, 170, 290, 910, 1230, hexc('#9fd0e6'), INK, 4)
    rect(img, cam, 170, 1000, 910, 1230, hexc('#9a9a9a'))
    for k in range(4):
        x = (k * 300 + t * 900) % 1100 - 150
        rrect(img, cam, x, 1060, x + 200, 1150, 20, hexc(('#e3252d', '#3f63b8', '#f7d64a', '#3f8f5a')[k]) if k else hexc('#f08a3c'), INK, 4)
        circle(img, cam, (x + 40, 1155), 20, INK); circle(img, cam, (x + 160, 1155), 20, INK)
    for k in range(5):
        x = (k * 230 - t * 500) % 1100 - 100
        bob = abs(math.sin(t * 10 + k)) * 10
        circle(img, cam, (x, 920 - bob), 24, SKIN, INK, 3)
        rrect(img, cam, x - 22, 945 - bob, x + 22, 1010 - bob, 10, hexc(('#5f8fc9', '#8fbf7a', '#9a7fa6', '#e9b949', '#f0a35e')[k]), INK, 3)
    text(img, 'zum!', *cam.p(300, 880), 'bold_it', 50, INK, 0, alpha=0.7)
    line(img, cam, (540, 260), (540, 1230), hexc('#7a5234'), 16); line(img, cam, (170, 760), (910, 760), hexc('#7a5234'), 16)
    q = seg(t, 0.2, 0.7)
    cy = lerp(-200, 520, back_out(q, 1.3)); sw = 0.12 * math.sin(t * 5) * (q >= 1)
    line(img, cam, (540, 260), (540, cy - 100), INK, 5)
    pts = tf([(-280, -100), (280, -100), (280, 100), (-280, 100)], 540, cy, sw)
    poly(img, cam, pts, CREAM, INK, 6)
    c = tf([(0, 0)], 540, cy, sw)[0]
    text(img, 'O MUNDO PODE ESPERAR', *cam.p(*c), 'black', 38, INK, 0, rot=-sw, maxw=500)
    mais_cinco(img, cam, 860, 1450 - abs(math.sin(t * 6)) * 12, 110, t, look=(-0.6, -0.8))

def _kitchen(img, cam, t):
    wall = hexc('#e8dcc4'); img[:] = wall
    for r in range(14):
        for c in range(8):
            rect(img, cam, c * 140, r * 140, c * 140 + 136, r * 140 + 136, lerpc(wall, CREAM, 0.3 if (r + c) % 2 else 0), lerpc(wall, INK, 0.15), 2)
    rect(img, cam, -60, 1150, W + 60, 1240, hexc('#8a5e3c'), INK, 6)
    rect(img, cam, -60, 1240, W + 60, H + 60, hexc('#a8794f'))

def sc_coffee(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 13)
    _kitchen(img, cam, t)
    cold = ease_io(seg(t, 0.3, D - 0.2))
    cx, cy = 540, 980
    rrect(img, cam, cx - 190, cy - 200, cx + 190, cy + 170, 40, CREAM, INK, 7)
    polyline(img, cam, ellipse_pts(cx + 230, cy - 10, 70, 90, 0, 16, -math.pi / 2, math.pi / 2), INK, 30)
    polyline(img, cam, ellipse_pts(cx + 230, cy - 10, 70, 90, 0, 16, -math.pi / 2, math.pi / 2), CREAM, 16)
    ellipse(img, cam, cx, cy - 190, 180, 34, lerpc(COFFEE, hexc('#8a8f96'), cold), 0, INK, 4)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        a = (1 - cold) * math.sin(ph * math.pi)
        if a > 0.05:
            polyline(img, cam, [(cx - 60 + k * 60, cy - 230 - ph * 200), (cx - 40 + k * 60, cy - 270 - ph * 200), (cx - 60 + k * 60, cy - 310 - ph * 200)], hexc('#ffffff'), 10 * a)
    if cold > 0.5:
        for k in range(6):
            poly(img, cam, [(cx - 170 + k * 64, cy - 200), (cx - 150 + k * 64, cy - 200), (cx - 160 + k * 64, cy - 160 - 30 * rnd(k, 3))], ICE, INK, 3)
    rrect(img, cam, 640, 400, 960, 560, 16, hexc('#f7d64a'), INK, 5)
    text(img, 'depois', *cam.p(800, 480), 'bold_it', 56, INK, 0)
    text(img, '06:30', *cam.p(260, 470), 'black', 110, RED, 9, INK)

def sc_shower(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 14)
    img[:] = hexc('#cfe6ee')
    for r in range(14):
        for c in range(8):
            rect(img, cam, c * 140, r * 140, c * 140 + 136, r * 140 + 136, hexc('#dff0f5'), hexc('#a9cbd6'), 2)
    circle(img, cam, (540, 240), 80, STEEL_L, INK, 6)
    line(img, cam, (540, 160), (540, 60), STEEL_D, 18)
    for k in range(30):
        ph = (t * 2.2 + rnd(k, 1)) % 1
        x = 440 + rnd(k, 2) * 200 + (rnd(k, 3) - 0.5) * 300 * ph
        line(img, cam, (x, 300 + ph * 1100), (x, 340 + ph * 1100), hexc('#5aa6d6'), 6)
    sp = t * 14
    x = 540 + math.sin(sp) * 60
    person(img, cam, x, 1500 - abs(math.sin(t * 16)) * 30, 7.0, t, cols=PJ, pose='none', face=1 if math.cos(sp) > 0 else -1,
           look=0.4, mouth='sad', headband=False, blink_seed=4, wind=1.0)
    arms(img, cam, x, 1500, 7.0, (-2.4 + math.sin(sp) * 0.4, -0.3), (2.4 - math.sin(sp) * 0.4, 0.3), face=1 if math.cos(sp) > 0 else -1)
    tq = seg(t, 0.4, 1.4)
    if tq > 0:
        tx, ty = lerp(600, 1200, tq), lerp(800, 300, tq) - math.sin(tq * math.pi) * 200
        poly(img, cam, tf([(-90, -50), (90, -50), (90, 50), (-90, 50)], tx, ty, tq * 8), hexc('#f4a3c0'), INK, 5)
    text(img, 'CORRE!', *cam.p(540, 1720), 'black', 90, CREAM, 10, INK, rot=0.06 * math.sin(t * 20))

def _street(img, cam, t, sign=True):
    img[:] = vgrad(hexc('#bfe0ea'), hexc('#f3e7cf'))
    for k in range(5):
        bx = -40 + k * 230; h = 380 + 140 * rnd(k, 5)
        rect(img, cam, bx, 1150 - h, bx + 210, 1150, hexc(('#e8c9a0', '#d9b48c', '#efd8b5')[k % 3]), INK, 4)
        for j in range(3):
            rect(img, cam, bx + 40, 1150 - h + 60 + j * 110, bx + 90, 1150 - h + 120 + j * 110, hexc('#8fb3c2'), INK, 2)
    rect(img, cam, -60, 1150, W + 60, 1330, hexc('#cfc6b8')); line(img, cam, (-60, 1150), (W + 60, 1150), INK, 5)
    rect(img, cam, -60, 1330, W + 60, H + 60, hexc('#6f737a')); rect(img, cam, -60, 1320, W + 60, 1344, hexc('#a9a399'), INK, 4)
    for k in range(4):
        rect(img, cam, 80 + k * 300, 1640, 240 + k * 300, 1662, hexc('#d9d6cf'))
    if sign:
        line(img, cam, (900, 1330), (900, 780), INK, 12)
        rrect(img, cam, 800, 700, 1000, 820, 18, hexc('#3f63b8'), INK, 5)
        text(img, 'ÔNIBUS', *cam.p(900, 760), 'black', 40, CREAM, 0)

def bus(img, cam, x, y, s, t):
    rrect(img, cam, x - 420 * s, y - 360 * s, x + 420 * s, y, 40 * s, BUS, INK, 6)
    for k in range(5):
        rrect(img, cam, x - 380 * s + k * 150 * s, y - 320 * s, x - 270 * s + k * 150 * s, y - 200 * s, 12 * s, hexc('#bfe0ea'), INK, 4)
    rect(img, cam, x - 420 * s, y - 150 * s, x + 420 * s, y - 120 * s, BUS_D)
    for wx in (-260, 260):
        circle(img, cam, (x + wx * s, y), 70 * s, INK); circle(img, cam, (x + wx * s, y), 30 * s, STEEL_L)
    rrect(img, cam, x + 360 * s, y - 120 * s, x + 410 * s, y - 70 * s, 8, GOLD, INK, 3)

def sc_bus(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 15)
    _street(img, cam, t)
    bx = lerp(520, 1700, ease_in(seg(t, 0.2, D)))
    bus(img, cam, bx, 1360, 0.9, t)
    for k in range(6):
        ph = (t * 2 + k / 6) % 1
        circle(img, cam, (bx - 420 - ph * 200, 1320 - ph * 60), 30 * (1 - ph) + 6, hexc('#d9d3c8'))
    x = keyed(t, [(0, -100), (D, 380)])
    bob = abs(math.sin(t * 12)) * 26
    person(img, cam, x, 1500 - bob, 6.6, t, cols=PJ, pose='reach', face=1, look=0.8, mouth='sad', headband=False, blink_seed=4, wind=1.0)
    if t > 1.2:
        text(img, 'ESPERA!', *cam.p(x + 60, 640), 'black', 80, CREAM, 10, INK, rot=-0.08)

def _senhor(img, cam, x, y, u, t, pose='idle', face=1, look=0.4, mouth='sad', run=0.0):
    bob = abs(math.sin(t * 11)) * 20 * run
    person(img, cam, x, y - bob, u, t, cols=OLD_C, pose=pose, face=face, age=1.0, headband=False, glasses=True, beard=0.6,
           hunch=0.5, mouth=mouth, look=look, wind=0.6 * run, blink_seed=31)
    R = Rig(cam, x, y - bob, u, face)
    tie = [(1, -78), (4, -74), (8, -60), (2, -46), (-2, -60), (-1, -74)]
    poly(img, cam, R.ws([(px + 4 * math.sin(t * 6) * run * (i > 1), py) for i, (px, py) in enumerate(tie)]), hexc('#b8343a'), INK, OW * u / 6)

def sc_senhor(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 16)
    _street(img, cam, t)
    x = keyed(t, [(0, 1250), (0.8, 640)])
    _senhor(img, cam, x, 1500, 6.6, t, face=-1, run=1.0 if t < 0.8 else 0.0, mouth='sad')
    person(img, cam, 260, 1500, 6.4, t, cols=PJ, pose='idle', face=1, look=0.9, mouth='neutral', headband=False, blink_seed=4, wind=0.2)

def sc_tieface(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 17)
    img[:] = vgrad(hexc('#bfe0ea'), hexc('#f3e7cf'))
    if t < 0.85:
        person(img, cam, 540, 3400, 26.0, t, cols=OLD_C, pose='none', age=1.0, headband=False, glasses=True, beard=0.6, hunch=0.0, mouth='sad', look=0.0, blink_seed=31)
        R = Rig(cam, 540, 3400, 26.0, 1)
        tie = [(1, -78), (4 + 3 * math.sin(t * 5), -74), (12, -58), (6, -44), (2, -58), (-1, -74)]
        poly(img, cam, R.ws(tie), hexc('#b8343a'), INK, 6)
        text(img, 'torta', *cam.p(820, 900), 'bold_it', 70, INK, 0, alpha=seg(t, 0.2, 0.4))
    else:
        person(img, cam, 520, 2600, 18.0, t, cols=OLD_C, pose='none', age=1.0, headband=False, glasses=True, beard=0.6, hunch=0.0, mouth='sad', look=0.0, blink_seed=3)
        for k in range(5):
            polyline(img, cam, [(380 + k * 60, 760), (400 + k * 60, 790), (380 + k * 60, 820)], INK, 4)
        text(img, 'amassada', *cam.p(800, 560), 'bold_it', 64, INK, 0, alpha=seg(t, 0.95, 1.15))
        ellipse(img, cam, 470, 930, 70, 26, hexc('#c98d66'))
        ellipse(img, cam, 690, 930, 70, 26, hexc('#c98d66'))

def sc_chase(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 18)
    _street(img, cam, t, sign=False)
    bx = lerp(820, 1500, ease_in(seg(t, 0.0, D)))
    bus(img, cam, bx, 1360, 0.8, t)
    x = keyed(t, [(0, 80), (D, 520)])
    _senhor(img, cam, x, 1520, 6.4, t, pose='reach', face=1, run=1.0, look=0.9)
    for k in range(4):
        ph = (t * 3 + k / 4) % 1
        line(img, cam, (x - 120 - ph * 120, 1100 + k * 60), (x - 60 - ph * 120, 1100 + k * 60), INK, 5)
    for k in range(3):
        ph = (t * 1.5 + k / 3) % 1
        circle(img, cam, (x - 60, 820 - ph * 100), 10 * (1 - ph), hexc('#bfe3f2'), INK, 2)

def sc_oldshoulder(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 19)
    _street(img, cam, t)
    _senhor(img, cam, 540, 1520, 7.2, t, face=1, look=0.5, mouth='neutral')
    mais_cinco(img, cam, 420, 520 - abs(math.sin(t * 4)) * 8, 70, t, look=(1, 0.6), fingers=True)
    rrect(img, cam, 690, 1080, 760, 1140, 10, GOLD, INK, 4)
    red_arm(img, cam, (470, 560), (720, 1100 + 10 * abs(math.sin(t * 9))), 16)

def watch(img, cam, x, y, s, rot=0.0, cracked=0.0, t=0.0, stopped=True):
    def T(p): return tf(p, x, y, rot)
    poly(img, cam, T([(-60 * s, -260 * s), (60 * s, -260 * s), (60 * s, 260 * s), (-60 * s, 260 * s)]), hexc('#5c3d27'), INK, 5 * s)
    circle(img, cam, (x, y), 150 * s, GOLD, INK, 7 * s)
    circle(img, cam, (x, y), 125 * s, CREAM, INK, 4 * s)
    for k in range(12):
        a = k * math.pi / 6 + rot
        line(img, cam, (x + math.cos(a) * 100 * s, y + math.sin(a) * 100 * s), (x + math.cos(a) * 116 * s, y + math.sin(a) * 116 * s), INK, 5 * s)
    ah = math.radians(6 * 30 + 2.5) - math.pi / 2 + rot
    am = math.radians(5 * 6) - math.pi / 2 + rot
    line(img, cam, (x, y), (x + math.cos(ah) * 60 * s, y + math.sin(ah) * 60 * s), INK, 10 * s)
    line(img, cam, (x, y), (x + math.cos(am) * 95 * s, y + math.sin(am) * 95 * s), INK, 7 * s)
    asec = (-math.pi / 2 + 0.4 + (0 if stopped else t * 6)) + rot
    line(img, cam, (x, y), (x + math.cos(asec) * 105 * s, y + math.sin(asec) * 105 * s), RED, 3 * s)
    circle(img, cam, (x, y), 9 * s, INK)
    if cracked > 0:
        for a in (0.3, 1.4, 2.6, 4.0, 5.2):
            pts = [(x + 10 * s, y - 20 * s)]
            for j in range(1, 4):
                rr = 120 * s * cracked * j / 3
                pts.append((x + 10 * s + math.cos(a + 0.2 * j) * rr, y - 20 * s + math.sin(a + 0.2 * j) * rr))
            polyline(img, cam, pts, hexc('#ffffff'), 4 * s)
            polyline(img, cam, pts, INK, 2 * s)

def sc_trip(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 21)
    _street(img, cam, t, sign=False)
    fall = ease_in(seg(t, 0.3, 0.8))
    x = keyed(t, [(0, 200), (0.8, 520)])
    if fall < 1:
        _senhor(img, cam, x, 1520, 6.4, t, pose='reach', face=1, run=1.0 - fall, look=0.9)
    else:
        bob = abs(math.sin((t - 0.8) * 14)) * 30 * math.exp(-(t - 0.8) * 5)
        poly(img, cam, ellipse_pts(560, 1500 - bob, 260, 70), OLD_C[0], INK, 6)
        circle(img, cam, (820, 1470 - bob), 60, SKIN, INK, 5)
        poly(img, cam, ellipse_pts(820, 1460 - bob, 62, 56, 0, 14, math.pi, 2 * math.pi), hexc('#dcd8d2'), INK, 4)
        if t - 0.8 < 0.5:
            text(img, 'TUM!', *cam.p(540, 1200), 'black', 100, CREAM, 11, INK, scale=back_out((t - 0.8) / 0.12))
        for j in range(3):
            a = t * 5 + j * 2.1
            sparkle(img, cam, 820 + math.cos(a) * 100, 1350 + math.sin(a) * 40, 22, GOLD)
    q = seg(t, 0.6, 1.6)
    if q > 0:
        wx = lerp(560, 300, q); wy = lerp(1300, 1560, q) - math.sin(q * math.pi) * 400
        watch(img, cam, wx, wy, 0.35, rot=q * 9, cracked=1.0 if q >= 1 else 0.0)
        if q >= 1 and t < 2.1:
            text(img, 'crec', *cam.p(300, 1400), 'bold_it', 56, INK, 0)

def sc_pickup(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 22)
    img[:] = hexc('#6f737a')
    for k in range(10):
        circle(img, cam, (rnd(k, 1) * W, rnd(k, 2) * H), 6, hexc('#7d8189'))
    q = ease_io(seg(t, 0.0, 0.6))
    watch(img, cam, 540, lerp(1300, 960, q), 0.9, rot=lerp(1.0, 0.0, q), cracked=1.0)
    hx = lerp(1300, 760, q)
    limb(img, cam, (hx + 60, lerp(1300, 960, q) + 40), (1400, 1600), PJ[0], 150, 7)
    poly(img, cam, ellipse_pts(hx, lerp(1300, 960, q) + 40, 110, 85, -0.3), SKIN, INK, 7)

def sc_stopped(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 23)
    img[:] = vgrad(hexc('#3a3f4a'), hexc('#1e2028'))
    def g(L, s): circle(L, s(cam), (540, 900), 560, hexc('#fff3c9'))
    alpha_draw(img, g, 0.12)
    watch(img, cam, 540, 900, 2.6, cracked=1.0, t=t, stopped=True)
    q = seg(t, 0.6, 0.9)
    if q > 0:
        rrect(img, cam, 300, 1570, 780, 1750, 30, INK, CREAM, 5)
        text(img, '06:05', *cam.p(540, 1660), 'black', 120, RED, 0, scale=back_out(q))

def coin5(img, cam, x, y, r, col=GOLD):
    circle(img, cam, (x, y), r, col, INK, max(2, r * 0.08))
    if r > 18: text(img, '5', *cam.p(x, y), 'black', int(r * 1.0), INK, 0)

def sc_tiny(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 24)
    img[:] = vgrad(hexc('#f6efdd'), hexc('#e3d4b8'))
    line(img, cam, (540, 500), (540, 1300), INK, 14)
    rect(img, cam, 380, 1300, 700, 1340, INK)
    tilt = 0.0
    line(img, cam, (200, 600), (880, 600), INK, 10)
    for sx in (-1, 1):
        x = 540 + sx * 340
        line(img, cam, (x, 600), (x - 70, 800), INK, 4); line(img, cam, (x, 600), (x + 70, 800), INK, 4)
        ellipse(img, cam, x, 810, 120, 26, STEEL_L, 0, INK, 5)
    q = seg(t, 0.2, 0.6)
    coin5(img, cam, 200, lerp(300, 770, ease_in(q)), 30)
    text(img, '5 min', *cam.p(200, 900), 'xbold', 50, INK, 0, alpha=seg(t, 0.6, 0.9))
    text(img, '1 dia', *cam.p(880, 900), 'xbold', 50, INK, 0, alpha=seg(t, 0.6, 0.9))
    rrect(img, cam, 800, 640, 960, 790, 20, hexc('#9fd0e6'), INK, 5)
    text(img, 'nada?', *cam.p(540, 300), 'bold_it', 90, INK, 0, alpha=seg(t, 1.0, 1.3))
    mais_cinco(img, cam, 540, 1600 - abs(math.sin(t * 5)) * 12, 110, t, look=(0, -0.8), fingers=True)

def sc_year(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 25)
    img[:] = vgrad(hexc('#2a3358'), hexc('#0d1020'))
    q = ease_in(seg(t, 0.1, 2.3))
    n = int(1 + 364 * q)
    rrect(img, cam, 270, 120, 810, 300, 30, INK, CREAM, 5)
    text(img, f'DIA {n}', *cam.p(540, 210), 'black', 100, RED, 0)
    cols = 9
    for i in range(min(n, 365)):
        if i % 4: continue
        k = i // 4
        x = 140 + (k % cols) * 100 + (rnd(k, 3) - 0.5) * 20
        y = 1680 - (k // cols) * 34 - rnd(k, 4) * 10
        coin5(img, cam, x, y, 32, GOLD if k % 2 else GOLD_D)
    k = t - 2.3
    if k > 0:
        s = lerp(2.0, 1.0, ease_out(k / 0.18))
        c = Cam(s, cam.ox, cam.oy, 540, 520)
        rrect(img, c, 170, 410, 910, 640, 40, CREAM, INK, 8)
        text(img, '+30 HORAS', *c.p(540, 525), 'black', 120, RED, 0, scale=s)
        if k < 0.3: rays(img, cam, 540, 525, 420, 480 + k * 300, 12, CREAM, 9)

def _ico_cup(img, cam, x, y):
    rrect(img, cam, x - 34, y - 30, x + 30, y + 40, 12, CREAM, INK, 5)
    polyline(img, cam, ellipse_pts(x + 38, y + 4, 16, 20, 0, 10, -1.5, 1.5), INK, 6)

def _ico_calm(img, cam, x, y):
    for k in range(3):
        polyline(img, cam, [(x - 40 + j * 10, y - 26 + k * 26 + 8 * math.sin(j)) for j in range(9)], INK, 6)

def _ico_sun(img, cam, x, y):
    circle(img, cam, (x, y), 26, GOLD, INK, 4)
    for k in range(8):
        a = k * math.pi / 4
        line(img, cam, (x + math.cos(a) * 34, y + math.sin(a) * 34), (x + math.cos(a) * 48, y + math.sin(a) * 48), INK, 5)

def sc_stamps(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 26); ev = sh['events']
    img[:] = vgrad(hexc('#f6efdd'), hexc('#e3d4b8'))
    rows = [(_ico_cup, 'sem café', ev['s1']), (_ico_calm, 'sem calma', ev['s2']), (_ico_sun, 'sem manhã', ev['s3'])]
    for i, (ic, lab, st) in enumerate(rows):
        a = seg(t, st - 0.3, st)
        if a <= 0: continue
        _stamp_row(img, Cam(1.0, cam.ox + (1 - ease_out(a)) * -300, cam.oy), 520 + i * 330, ic, lab, t - st)
    k = t - ev['s3']
    if k > 0: gray_down(img, 0.5 * ease_out(k / 0.4))

def sc_tomorrow(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 27); ev = sh['events']
    nightstand_bg(img, cam, t, night=0.7)
    alarm(img, cam, 540, 560, 0.9, t, '06:00')
    rrect(img, cam, 330, 760, 750, 840, 20, INK, CREAM, 4)
    text(img, 'AMANHÃ', *cam.p(540, 800), 'black', 56, CREAM, 0)
    snooze_button(img, cam, 540, 1240, 1.25, 0.0)
    hy = keyed(t, [(0, 0.0), (1.0, 0.7)]) + 0.04 * math.sin(t * 8)
    mais_cinco(img, cam, 900, 420, 120, t, look=(-0.6, 0.9), frost=ease_out(seg(t, 1.4, 1.7)))
    red_arm(img, cam, (860, 520), (560, lerp(760, 1040, hy)), 40, 56)
    if t > 1.4 and t < 2.0:
        sparkle(img, cam, 930, 470, 60 * math.sin(math.pi * seg(t, 1.4, 1.9)), hexc('#ffffff'))
        text(img, 'ting!', *cam.p(780, 260), 'bold_it', 64, CREAM, 8, INK)

SCENES = {
    'slam': sc_slam, 'piggy': sc_piggy, 'ring': sc_ring, 'eye': sc_eye, 'plan': sc_plan, 'pop': sc_pop, 'smile': sc_smile5,
    'whisper': sc_whisper, 'pillow': sc_pillow, 'blanket': sc_blanket, 'world': sc_world, 'coffee': sc_coffee,
    'shower': sc_shower, 'bus': sc_bus, 'senhor': sc_senhor, 'tieface': sc_tieface, 'chase': sc_chase,
    'oldshoulder': sc_oldshoulder, 'trip': sc_trip, 'pickup': sc_pickup, 'stopped': sc_stopped, 'tiny': sc_tiny,
    'year': sc_year, 'stamps': sc_stamps, 'tomorrow': sc_tomorrow,
}
