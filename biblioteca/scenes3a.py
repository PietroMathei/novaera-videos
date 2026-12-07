"""AMANHÃ – props, the enemy, and scenes for shots 1-15."""
import math, functools
import numpy as np, cv2
import chars
from gfx import *
from chars import *
from scenes import dust, clip_draw, handheld

YEL = hexc('#f7d64a'); YEL_D = hexc('#d9b52e')
CASE = hexc('#3d3230'); CASE_L = hexc('#6a5850'); LINING = hexc('#5b4a8a')
GTR = hexc('#dca050'); GTR_D = hexc('#a86a2c')
CHECK = hexc('#3f9b5f')
PAPER = hexc('#fbf7ee')
WALL = hexc('#e6dcc6'); FLOOR = hexc('#a9774c')
HERO_C = (hexc('#4b5fa8'), hexc('#3c4c88'))
OLD_C = (hexc('#8a6a4f'), hexc('#6f543e'))
TEALISH = hexc('#3f7f86')
ICE = hexc('#cfeaf5')


def cam3(t, seed=0, amp=2.0):
    hx, hy = handheld(t, amp, seed)
    return Cam(1.0, hx, hy)

def lerp2(a, b, q): return (lerp(a[0], b[0], q), lerp(a[1], b[1], q))

def keyed(t, keys):
    if t <= keys[0][0]: return keys[0][1]
    for (ta, ga), (tb, gb) in zip(keys, keys[1:]):
        if t <= tb: return lerp(ga, gb, ease_io(seg(t, ta, tb)))
    return keys[-1][1]

def moving(t, keys):
    return abs(keyed(t + 0.03, keys) - keyed(t - 0.03, keys)) > 0.06

def rnd(i, seed=0):
    return ((i * 2654435761 + seed * 40503 + 12345) % 100003) / 100003.0

def gray_down(img, amt):
    if amt <= 0.01: return
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    cv2.addWeighted(img, 1 - amt, cv2.merge([g, g, g]), amt, 0, dst=img)

def tint(img, col, a):
    if a <= 0.01: return
    cv2.addWeighted(img, 1 - a, np.full_like(img, col), a, 0, dst=img)

def tf(pts, cx, cy, rot, sy=1.0):
    c, s = math.cos(rot), math.sin(rot)
    return [(cx + x * c - y * s, cy + (x * s + y * c) * sy) for x, y in pts]

def text_left(img, s, pos, fname, size, fill, stroke=0, alpha=1.0):
    rgba = text_rgba(s, fname, size, tuple(fill), stroke, INK, 2000)
    blit_rgba(img, rgba, pos[0] + rgba.shape[1] / 2, pos[1], 1.0, alpha)

def person(img, cam, x, y, u, t, cols=HERO_C, **kw):
    a, b = chars.TEAL, chars.TEAL_D
    chars.TEAL, chars.TEAL_D = cols
    try: hero(img, cam, x, y, u, t, **kw)
    finally: chars.TEAL, chars.TEAL_D = a, b

def arms(img, cam, x, y, u, L, R_, face=1):
    R = Rig(cam, x, y, u, face)
    hl = chars._arm(img, R, (-15, -74), L[0], L[1], 17, 16, 8.5, SHIRT)
    hr = chars._arm(img, R, (15, -74), R_[0], R_[1], 17, 16, 8.5, SHIRT)
    return R.w(*hl), R.w(*hr)

def bubble(img, cam, txt, bx, by, src, s, size=52):
    if s <= 0.02: return
    rgba = text_rgba(txt, 'black', size, INK, 0, INK, 700)
    h, w = rgba.shape[:2]
    c = Cam(s, cam.ox, cam.oy, bx, by)
    x0, y0, x1, y1 = bx - w / 2 - 40, by - h / 2 - 30, bx + w / 2 + 40, by + h / 2 + 30
    tx, ty = src
    poly(img, c, [(bx - 50, y1 - 6), (bx + 20, y1 - 6), (bx + (tx - bx) * 0.6, by + (ty - by) * 0.6)], CREAM, INK, 6)
    rrect(img, c, x0, y0, x1, y1, 40, CREAM, INK, 6)
    poly(img, c, [(bx - 44, y1 - 10), (bx + 14, y1 - 10), (bx + (tx - bx) * 0.55, by + (ty - by) * 0.55)], CREAM)
    pc = c.p(bx, by)
    blit_rgba(img, rgba, pc[0], pc[1], s, 1.0)

def rays(img, cam, x, y, r0, r1, n=8, col=CREAM, w=7, a0=0.0):
    for j in range(n):
        a = a0 + j * 2 * math.pi / n
        line(img, cam, (x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1), INK, w + 6)
        line(img, cam, (x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1), col, w)

def note(img, cam, x, y, s, col=INK):
    ellipse(img, cam, x, y, 11 * s, 8 * s, col, -0.4)
    line(img, cam, (x + 9 * s, y - 2 * s), (x + 9 * s, y - 38 * s), col, 4 * s)
    line(img, cam, (x + 9 * s, y - 38 * s), (x + 24 * s, y - 30 * s), col, 6 * s)

def cobweb(img, cam, cx, cy, sx, sy, R, q, col=hexc('#f0ece4')):
    if q <= 0.02: return
    for k in range(6):
        a = k * (math.pi / 2) / 5
        line(img, cam, (cx, cy), (cx + sx * math.cos(a) * R * q, cy + sy * math.sin(a) * R * q), col, 2.5)
    for rr in (0.3, 0.55, 0.8):
        pts = [(cx + sx * math.cos(k * (math.pi / 2) / 5) * R * rr * q, cy + sy * math.sin(k * (math.pi / 2) / 5) * R * rr * q + 5) for k in range(6)]
        polyline(img, cam, pts, col, 2.5)

# ---------------- the enemy ----------------
def amanha(img, cam, x, y, r, t, look=(0, 0), frost=0.0, squash=0.0):
    """'Amanhã': friendly red blob whose toothy smile never changes."""
    if r < 3: return
    n = 32; pts = []
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        rr = r * (1 + 0.05 * math.sin(3 * a + t * 4) + 0.03 * math.sin(5 * a - t * 6))
        up = max(0.0, -math.sin(a)) ** 8
        rr *= 1 + 0.38 * up
        ax = a + up * 0.3 * math.sin(t * 5)
        pts.append((x + rr * math.cos(ax) * (1 + squash * 0.18), y + rr * math.sin(ax) * (1 - squash * 0.18)))
    def glow(L, shf): circle(L, shf(cam), (x, y), r * 1.6, RED)
    pc = cam.p(x, y); rp = r * 1.8
    alpha_draw(img, glow, 0.14, (pc[0] - rp, pc[1] - rp, pc[0] + rp, pc[1] + rp))
    poly(img, cam, pts, RED, INK, max(2.5, r * 0.07))
    poly(img, cam, ellipse_pts(x - r * 0.42, y + r * 0.2, r * 0.2, r * 0.13), hexc('#f0565c'))
    poly(img, cam, ellipse_pts(x + r * 0.42, y + r * 0.2, r * 0.2, r * 0.13), hexc('#f0565c'))
    lx, ly = look
    for sx in (-1, 1):
        ex, ey = x + sx * r * 0.3, y - r * 0.18
        poly(img, cam, ellipse_pts(ex, ey, r * 0.19, r * 0.23), CREAM, INK, max(2, r * 0.04))
        circle(img, cam, (ex + lx * r * 0.07, ey + ly * r * 0.08), r * 0.09, INK)
        circle(img, cam, (ex + lx * r * 0.07 + r * 0.03, ey + ly * r * 0.08 - r * 0.03), r * 0.03, CREAM)
        polyline(img, cam, ellipse_pts(ex, ey - r * 0.3, r * 0.17, r * 0.08, 0, 8, math.pi + 0.3, 2 * math.pi - 0.3), INK, max(2, r * 0.05))
    # the frozen smile: a fixed wall of teeth
    mw, mh, my = r * 0.5, r * 0.17, y + r * 0.36
    rrect(img, cam, x - mw, my - mh, x + mw, my + mh, mh * 0.95, CREAM, INK, max(2.5, r * 0.055))
    for k in range(1, 6):
        xx = x - mw + 2 * mw * k / 6
        line(img, cam, (xx, my - mh * 0.85), (xx, my + mh * 0.85), INK, max(1.5, r * 0.022))
    line(img, cam, (x - mw * 0.95, my), (x + mw * 0.95, my), INK, max(1.5, r * 0.022))
    if frost > 0:
        for k in range(7):
            xx = x - mw * 0.85 + 1.7 * mw * k / 6
            ln = r * (0.12 + 0.1 * rnd(k, 3)) * frost
            poly(img, cam, [(xx - r * 0.035, my + mh), (xx + r * 0.035, my + mh), (xx, my + mh + ln)], ICE, INK, max(1.5, r * 0.018))
        polyline(img, cam, ellipse_pts(x, my, mw * 1.12, mh * 1.5, 0, 16, math.pi + 0.5, 2 * math.pi - 0.5), ICE, max(2, r * 0.03 * frost))

def red_arm(img, cam, a, b, w=24, hand=None):
    limb(img, cam, a, b, RED, w, max(3, w * 0.2))
    circle(img, cam, b, hand or w * 0.8, RED, INK, max(3, w * 0.2))

# ---------------- props ----------------
def postit(img, cam, x, y, s, rot=0.0, txt='AMANHÃ', faded=0.0, scale=1.0, lift=0.0, glow=0.0):
    s2 = s * scale / 2
    if s2 < 3: return
    col = lerpc(YEL, hexc('#ddd3a8'), faded); cold = lerpc(YEL_D, hexc('#b9b08a'), faded)
    c = 0.24 + lift * 0.22
    if glow > 0:
        def g(L, shf): circle(L, shf(cam), (x, y), s2 * 2.1, hexc('#fff3a0'))
        pc = cam.p(x, y)
        alpha_draw(img, g, 0.3 * glow, (pc[0] - s2 * 2.3, pc[1] - s2 * 2.3, pc[0] + s2 * 2.3, pc[1] + s2 * 2.3))
    pts = [(-s2, -s2), (s2, -s2), (s2, s2 * (1 - 2 * c)), (s2 * (1 - 2 * c), s2), (-s2, s2)]
    poly(img, cam, tf(pts, x, y, rot), col, INK, max(2, s * 0.014))
    poly(img, cam, tf([(s2, s2 * (1 - 2 * c)), (s2 * (1 - 2 * c), s2), (s2 * (1 - 2 * c), s2 * (1 - 2 * c))], x, y, rot), cold, INK, max(2, s * 0.012))
    if txt and s * scale > 46:
        rgba = text_rgba(txt, 'bold_it', max(10, int(s * 0.2)), lerpc(INK, hexc('#8a8268'), faded), 0, INK, 2000)
        pc = cam.p(x, y - s * 0.04 * scale)
        blit_rgba(img, rgba, pc[0], pc[1], scale, 1.0, -rot)

PROF = [(-1.0, 0.0), (-0.98, 0.4), (-0.9, 0.75), (-0.74, 0.95), (-0.55, 1.0), (-0.36, 0.93), (-0.2, 0.78), (-0.06, 0.74),
        (0.08, 0.76), (0.2, 0.66), (0.3, 0.46), (0.42, 0.36), (0.7, 0.34), (0.9, 0.36), (0.97, 0.3), (1.0, 0.0)]

def case_outline(L, scale=1.0):
    hw = L * 0.21
    top = [(px * L / 2 * scale, -py * hw * scale) for px, py in PROF]
    bot = [(px * L / 2 * scale, py * hw * scale) for px, py in PROF[-2:0:-1]]
    return top + bot

def case_pt(cx, cy, L, rot, lx, ly, sy=1.0):
    return tf([(lx * L / 2, ly * L * 0.21)], cx, cy, rot, sy)[0]

def gcase(img, cam, cx, cy, L, rot=0.0, sy=1.0, col=CASE, trim=CASE_L, latches=True):
    o = max(3, L * 0.007)
    poly(img, cam, tf(case_outline(L), cx, cy, rot, sy), col, INK, o)
    polyline(img, cam, tf(case_outline(L, 0.86), cx, cy, rot, sy), trim, max(2, L * 0.006), True)
    if latches:
        hw = L * 0.21
        hp = [(-0.2 * L / 2, 0.78 * hw), (-0.2 * L / 2, 0.78 * hw + L * 0.05), (0.1 * L / 2, 0.78 * hw + L * 0.05), (0.1 * L / 2, 0.76 * hw)]
        polyline(img, cam, tf(hp, cx, cy, rot, sy), INK, max(5, L * 0.024))
        polyline(img, cam, tf(hp, cx, cy, rot, sy), trim, max(2, L * 0.012))
        for lx, ly in ((-0.55, 1.0), (0.62, 0.34)):
            px, py = lx * L / 2, ly * hw
            pts = [(px - L * 0.03, py - L * 0.014), (px + L * 0.03, py - L * 0.014), (px + L * 0.03, py + L * 0.02), (px - L * 0.03, py + L * 0.02)]
            poly(img, cam, tf(pts, cx, cy, rot, sy), BRASS, INK, max(2, o * 0.6))

def guitar(img, cam, cx, cy, L, rot=0.0, sy=1.0):
    h = L / 2; o = max(2, L * 0.008)
    def P(pts, col, out=True):
        poly(img, cam, tf([(x * h, y * h) for x, y in pts], cx, cy, rot, sy), col, INK if out else None, o if out else 0)
    def E(lx, rx, ry, col, out=True):
        poly(img, cam, tf(ellipse_pts(lx * h, 0, rx * h, ry * h, 0, 28), cx, cy, rot, sy), col, INK if out else None, o if out else 0)
    P([(0.0, -0.05), (0.8, -0.045), (0.8, 0.045), (0.0, 0.05)], hexc('#5a3a24'))
    P([(0.78, -0.085), (0.97, -0.075), (0.97, 0.075), (0.78, 0.085)], hexc('#3b2a20'))
    E(-0.52, 0.42, 0.36, GTR); E(-0.1, 0.3, 0.27, GTR)
    E(-0.32, 0.3, 0.23, GTR, False)
    E(-0.2, 0.1, 0.1, hexc('#2b1e16'))
    P([(-0.7, -0.11), (-0.64, -0.11), (-0.64, 0.11), (-0.7, 0.11)], hexc('#3b2a20'))
    for yy in (-0.03, -0.01, 0.01, 0.03):
        a, b = tf([(-0.67 * h, yy * h * 2.2), (0.95 * h, yy * h)], cx, cy, rot, sy)
        line(img, cam, a, b, STEEL_L, max(1.5, L * 0.004))

def padlock(img, cam, hx, hy, s, rot=0.0, open_=0.0):
    """hangs from (hx,hy)."""
    def T(pts): return tf(pts, hx, hy, rot)
    lift = -70 * s * open_
    arc = ellipse_pts(0, 70 * s + lift, 62 * s, 74 * s, 0, 18, math.pi, 2 * math.pi)
    sh_ = [(-62 * s, 150 * s), (-62 * s, 70 * s + lift)] + arc + [(62 * s, 70 * s + lift), (62 * s, (150 if open_ < 0.3 else 60) * s + lift * 0.2)]
    polyline(img, cam, T(sh_), INK, 40 * s); polyline(img, cam, T(sh_), STEEL_L, 26 * s)
    poly(img, cam, T(rrect_pts(-110 * s, 140 * s, 110 * s, 330 * s, 26 * s)), GOLD, INK, 7 * s)
    poly(img, cam, T(rrect_pts(-110 * s, 140 * s, 110 * s, 180 * s, 16 * s)), GOLD_D, INK, 5 * s)
    c = T([(0, 245 * s)])[0]
    circle(img, cam, c, 20 * s, INK)
    poly(img, cam, T([(-9 * s, 250 * s), (9 * s, 250 * s), (13 * s, 300 * s), (-13 * s, 300 * s)]), INK)

def calendar(img, cam, nx, ny, w, h, rot, header, big, size, big_col=RED, sub=None, hcol=TEALISH):
    def T(pts): return tf(pts, nx, ny, rot)
    poly(img, cam, T([(-w / 2 + 14, 50), (w / 2 + 14, 50), (w / 2 + 14, h + 60), (-w / 2 + 14, h + 60)]), hexc('#c9bfae'))
    poly(img, cam, T([(-w / 2, 40), (w / 2, 40), (w / 2, h + 40), (-w / 2, h + 40)]), PAPER, INK, 6)
    poly(img, cam, T([(-w / 2, 40), (w / 2, 40), (w / 2, 40 + h * 0.17), (-w / 2, 40 + h * 0.17)]), hcol, INK, 6)
    circle(img, cam, (nx, ny), 13, INK)
    line(img, cam, (nx, ny), T([(-w * 0.2, 40)])[0], INK, 3); line(img, cam, (nx, ny), T([(w * 0.2, 40)])[0], INK, 3)
    c1 = T([(0, 40 + h * 0.085)])[0]
    text(img, header, *cam.p(*c1), 'black', int(h * 0.085), CREAM, 0, rot=-rot)
    c2 = T([(0, 40 + h * (0.56 if sub is None else 0.5))])[0]
    text(img, big, *cam.p(*c2), 'black', size, big_col, 0, rot=-rot)
    if sub:
        c3 = T([(0, 40 + h * 0.84)])[0]
        text(img, sub, *cam.p(*c3), 'semi_it', int(h * 0.075), INK, 0, rot=-rot)

def floor_top(img, cam, tone=0.0):
    base = lerpc(hexc('#b98958'), hexc('#8f8478'), tone)
    img[:] = base
    for k in range(-1, 12):
        y = k * 190 + 40
        line(img, cam, (-60, y), (W + 60, y), lerpc(base, INK, 0.22), 4)
        for j in range(4):
            x = ((k * 370 + j * 290) % 1200) - 60
            line(img, cam, (x, y), (x, y + 190), lerpc(base, INK, 0.16), 3)
    ellipse(img, cam, 540, 860, 520, 600, lerpc(hexc('#dccaa6'), hexc('#bdb6aa'), tone), 0, lerpc(TEALISH, hexc('#7d8a8c'), tone), 16)
    polyline(img, cam, ellipse_pts(540, 860, 455, 535), lerpc(hexc('#c7b38a'), hexc('#aaa39a'), tone), 6, True)

def room(img, cam, t, night=0.0, tone=0.0, floor_y=980, poster=True, window=True):
    wall = lerpc(lerpc(WALL, hexc('#bdb6aa'), tone), hexc('#2f3a5c'), night)
    img[:] = wall
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, floor_y, lerpc(wall, INK, 0.035))
    fl = lerpc(lerpc(FLOOR, hexc('#857c72'), tone), hexc('#35304a'), night)
    rect(img, cam, -60, floor_y, W + 60, H + 60, fl)
    rect(img, cam, -60, floor_y - 28, W + 60, floor_y, lerpc(fl, INK, 0.28), INK, 3)
    for k in range(1, 9):
        y = floor_y + k * k * 13 + k * 18
        line(img, cam, (-60, y), (W + 60, y), lerpc(fl, INK, 0.18), 3)
    fr = lerpc(lerpc(hexc('#7a5234'), hexc('#6d6359'), tone), hexc('#2a2438'), night)
    if window:
        sky = lerpc(lerpc(hexc('#b9dbe6'), hexc('#aab3b8'), tone), hexc('#151b36'), night)
        rect(img, cam, 80, 230, 430, 690, fr, INK, 5); rect(img, cam, 100, 250, 410, 670, sky, INK, 3)
        if night > 0.5:
            circle(img, cam, (330, 350), 48, hexc('#fff3c9'))
            circle(img, cam, (350, 338), 40, sky)
            for k in range(6):
                sparkle(img, cam, 130 + rnd(k, 1) * 250, 280 + rnd(k, 2) * 330, 9 + 6 * math.sin(t * 3 + k), hexc('#fff3c9'))
        else:
            cx = 100 + (t * 18 + 60) % 300
            for dx, r in ((0, 26), (30, 34), (64, 24)):
                circle(img, cam, (min(cx + dx, 380), 350), r, lerpc(hexc('#ffffff'), sky, 0.2))
            for k in range(3):
                rect(img, cam, 120 + k * 95, 560 - (k % 2) * 50, 200 + k * 95, 670, lerpc(hexc('#d6b48c'), sky, 0.45))
        line(img, cam, (255, 250), (255, 670), fr, 12); line(img, cam, (100, 460), (410, 460), fr, 12)
    if poster:
        pc = lerpc(lerpc(TEALISH, hexc('#7d8a8c'), tone), hexc('#26304a'), night)
        rect(img, cam, 700, 250, 950, 600, pc, INK, 5)
        guitar(img, cam, 825, 430, 240, -1.0)
        sparkle(img, cam, 760, 300, 20, CREAM); sparkle(img, cam, 900, 540, 16, CREAM)

def open_case(img, cam, cx, cy, L, k, glow=0.0, t=0.0):
    sy = 0.6; hw = L * 0.21
    out = tf(case_outline(L), cx, cy, 0.0, sy)
    if k <= 0.03:
        gcase(img, cam, cx, cy, L, 0.0, sy); return
    hinge = cy - hw * sy
    if glow > 0:
        def g(Lr, shf):
            c = shf(cam)
            for j in range(9):
                a = -math.pi + 0.35 + j * (math.pi - 0.7) / 8 + 0.06 * math.sin(t * 2 + j)
                poly(Lr, c, [(cx, cy), (cx + math.cos(a - 0.07) * 620, cy + math.sin(a - 0.07) * 620), (cx + math.cos(a + 0.07) * 620, cy + math.sin(a + 0.07) * 620)], hexc('#fff1b8'))
        alpha_draw(img, g, 0.4 * glow)
    lid = [(x, hinge - (y - hinge) * 0.85 * k) for x, y in out]
    poly(img, cam, lid, LINING, INK, 5)
    inner = [(x, hinge - (y - hinge) * 0.85 * k) for x, y in tf(case_outline(L, 0.86), cx, cy, 0, sy)]
    polyline(img, cam, inner, lerpc(LINING, CREAM, 0.25), 4, True)
    poly(img, cam, out, lerpc(LINING, INK, 0.25), INK, 5)
    guitar(img, cam, cx + L * 0.02, cy, L * 0.84, 0.0, sy)
    low = out[len(PROF) - 1:] + [out[0]]
    polyline(img, cam, low, INK, 24); polyline(img, cam, low, CASE, 14)

# =====================================================================
CASE_C = (560, 820); CASE_LEN = 1040; CASE_ROT = -0.5
HP0 = (800, 380); SHO = (1210, 30)

def sc_case(img, t, sh, ctx):
    D = ctx['D']; mode = sh['params']['mode']; ev = sh['events']
    tt = t - D if mode == 'next' else t
    cam = cam3(tt, 1)
    floor_top(img, cam)
    dust(img, cam, tt, 16, hexc('#fff4dc'), seed=1, speed=0.5)
    cx, cy = CASE_C; rot = CASE_ROT
    slap = ev.get('slap', 1e9)
    if mode == 'next':
        q = seg(t, 0.0, 0.7)
        cx = lerp(-800, cx, back_out(q, 1.1)); rot += 0.25 * (1 - ease_out(q))
    k = t - slap
    if k >= 0: rot += 0.035 * math.sin(k * 42) * math.exp(-k * 7)
    gcase(img, cam, cx, cy, CASE_LEN, rot)
    P = case_pt(cx, cy, CASE_LEN, rot, -0.52, 0.0)
    if mode in ('hook', 'next'):
        a = case_pt(cx, cy, CASE_LEN, rot, 0.62, 0.34)
        sw = 0.22 * math.sin(tt * 3.1) + (0.7 * math.sin(t * 14) * math.exp(-t * 3) if mode == 'next' else 0)
        b = (a[0] + math.sin(sw) * 90, a[1] + math.cos(sw) * 90)
        line(img, cam, a, b, CREAM, 4)
        poly(img, cam, tf([(-78, 0), (78, 0), (78, 86), (-78, 86)], b[0], b[1], -sw), CREAM, INK, 4)
        c = tf([(0, 43)], b[0], b[1], -sw)[0]
        text(img, 'NOVO', *cam.p(*c), 'black', 42, INK, 0, rot=sw)
    wob = 0.25 + 0.08 * math.sin(tt * 9)
    txt = 'AMANHÃ'
    body = None
    if mode == 'hook':
        if t < slap:
            q = ease_in(seg(t, 0, slap)); hp = lerp2(HP0, P, q); held = True
        else:
            hp = lerp2(P, (1280, 240), ease_io(seg(t, slap + 0.1, slap + 0.5))); held = False
        bx = lerp(1400, 850, back_out(seg(t, 1.0, 1.45), 1.2)); by = 470 + math.sin(t * 5) * 8
        if t > 1.0: body = (bx, by)
        if t > 2.3:
            ext = 0.5 + 0.5 * math.sin((t - 2.3) * 2 * math.pi / 0.45 - math.pi / 2)
            hp = lerp2((bx - 110, by + 60), (P[0] + 90, P[1] - 110), 0.72 + 0.28 * ext)
        elif t > 1.3:
            hp = (bx - 110, by + 60)
        src = SHO if t < 1.3 else (bx - 90, by + 40)
    elif mode == 'next':
        q = ease_out(seg(t, 1.0, D - 0.25)); hp = lerp2((1330, 110), HP0, q); held = True; src = SHO
    else:  # stick
        bx, by = 850, 470 + abs(math.sin(t * 6)) * 8
        body = (bx, by)
        Wp = (650, 560)
        if t < slap - 0.5: hp = Wp
        elif t < slap - 0.15: hp = lerp2(Wp, (730, 400), ease_io(seg(t, slap - 0.5, slap - 0.15)))
        elif t < slap: hp = lerp2((730, 400), P, ease_in(seg(t, slap - 0.15, slap)))
        else: hp = lerp2(P, (bx - 110, by + 70), ease_io(seg(t, slap + 0.1, slap + 0.5)))
        held = t < slap
        txt = 'AMANHÃ'[:int(6 * seg(t, 0.3, 1.5) + 0.001)]
        src = (bx - 90, by + 40)
    if body:
        lookv = (-0.8, 0.8) if (mode == 'stick' and t < slap + 0.6) or (mode == 'hook' and (t < 1.9 or t > 2.3)) else (0, 0.2)
        amanha(img, cam, body[0], body[1], 150, t, look=lookv)
    # post-it
    if held:
        if mode == 'hook': q = ease_in(seg(t, 0, slap))
        elif mode == 'stick': q = ease_in(seg(t, slap - 0.15, slap))
        else: q = 0
        pp = lerp2((hp[0] - 10, hp[1] + 75), P, q)
        postit(img, cam, pp[0], pp[1], 240, lerp(wob, 0.12, q), txt)
        if mode == 'stick' and t < 1.6 and t > 0.25:
            px, py = pp[0] - 60 + 150 * seg(t, 0.3, 1.5) + 8 * math.sin(t * 40), pp[1] + 10 * math.sin(t * 33)
            red_arm(img, cam, (body[0] - 60, body[1] + 90), (px + 60, py + 90), 22)
            limb(img, cam, (px + 60, py + 90), (px, py), INK, 12, 0)
    else:
        postit(img, cam, P[0], P[1], 240, 0.12, 'AMANHÃ', scale=1 + 0.14 * (1 - ease_out(k / 0.18)), lift=0.5 * abs(math.sin(k * 9)) * math.exp(-k * 3))
        if k < 0.22:
            rays(img, cam, P[0], P[1], 190 + k * 300, 250 + k * 420, 8, CREAM, 8, 0.3)
        if k < 0.6:
            pc = cam.p(P[0] - 10, P[1] - 330)
            text(img, 'PLACT!', pc[0], pc[1], 'black', 84, CREAM, 10, INK, scale=back_out(k / 0.14), alpha=clamp(1 - (k - 0.4) / 0.2), rot=0.15)
    red_arm(img, cam, src, hp, 46 if src == SHO else 30, 36 if src == SHO else 28)
    if mode == 'stick' and k > 0.5 and k < 1.2:
        for j in range(3):
            circle(img, cam, (body[0] - 130 - j * 26, body[1] + 90 - (k - 0.5) * 120 - j * 14), 16 * (1 - (k - 0.5) / 0.7), hexc('#f4efe6'))


def sc_todo(img, t, sh, ctx):
    cam = cam3(t, 2); ev = sh['events']
    base = hexc('#9a6b45'); img[:] = base
    for k in range(13):
        line(img, cam, (-60, 60 + k * 165), (W + 60, 40 + k * 165), lerpc(base, INK, 0.18), 5)
    px = 230 + 40 * math.sin(t * 1.6)
    limb(img, cam, (px, 1345), (px + 430, 1310), hexc('#e9b949'), 26, 5)
    poly(img, cam, [(px - 46, 1349), (px, 1332), (px, 1358)], hexc('#f0d7b0'), INK, 4)
    rrect(img, cam, 150, 250, 930, 1250, 24, PAPER, INK, 6)
    for k in range(9):
        circle(img, cam, (220 + k * 80, 252), 17, STEEL_D, INK, 3)
    text(img, 'PRA FAZER', *cam.p(540, 372), 'black', 80, INK, 0)
    line(img, cam, (250, 432), (830, 432), INK, 6)
    items = ['academia', 'curso de inglês', 'ligar pra vó', 'violão']
    slaps = ev['slaps']
    tg = [(610 + (i % 2) * 70, 560 + i * 172) for i in range(4)]
    for i, it in enumerate(items):
        y = 560 + i * 172
        line(img, cam, (210, y + 64), (870, y + 64), hexc('#c9d6e2'), 3)
        rrect(img, cam, 215, y - 36, 287, y + 36, 8, PAPER, INK, 5)
        text_left(img, it, cam.p(320, y), 'semi_it', 66, INK)
    ax, ay = 925, 215
    rest = (ax - 90, ay + 90)
    hand = rest; carry = None; hop = 0.0
    for i, st in enumerate(slaps):
        k = t - st
        if -0.24 < k < 0:
            hand = lerp2(rest, tg[i], ease_in(seg(t, st - 0.24, st))); carry = i
        elif 0 <= k < 0.24:
            hand = lerp2(tg[i], rest, ease_out(k / 0.24))
        if k >= 0: hop += 16 * math.exp(-k * 7) * abs(math.sin(k * 16))
    for i, st in enumerate(slaps):
        k = t - st
        if k < 0: continue
        postit(img, cam, tg[i][0], tg[i][1], 186, (-0.1, 0.12, -0.06, 0.1)[i], scale=1 + 0.16 * (1 - ease_out(k / 0.16)), lift=0.5 * math.exp(-k * 4))
        if k < 0.2: rays(img, cam, tg[i][0], tg[i][1], 150 + k * 250, 200 + k * 380, 8, CREAM, 6, 0.2)
    amanha(img, cam, ax, ay - hop, 108, t, look=(-0.8, 0.9))
    if carry is not None:
        postit(img, cam, hand[0] - 6, hand[1] + 50, 186, 0.2)
    red_arm(img, cam, (ax - 70, ay + 50), hand, 26)


def sc_buy(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 3)
    img[:] = hexc('#dcc7a4')
    rect(img, cam, -60, 1300, W + 60, H + 60, hexc('#cbbfae'))
    for k in range(8):
        line(img, cam, (k * 170 - 40, 1300), (k * 190 - 120, H + 40), hexc('#b7ab9a'), 3)
    line(img, cam, (-60, 1300), (W + 60, 1300), INK, 5)
    rrect(img, cam, 180, 170, 900, 310, 14, hexc('#2f5f66'), INK, 6)
    text(img, 'LOJA DE MÚSICA', *cam.p(540, 240), 'black', 66, CREAM, 0)
    for k in range(10):
        x0 = 60 + k * 96
        sway = 8 * math.sin(t * 3 + k * 0.5)
        poly(img, cam, [(x0, 330), (x0 + 96, 330), (x0 + 96 + sway * 0.3, 450), (x0 + sway * 0.3, 450)], TEALISH if k % 2 else CREAM, INK, 4)
    rect(img, cam, 100, 520, 600, 1160, hexc('#bfe0ea'), INK, 6)
    guitar(img, cam, 240, 830, 420, -math.pi / 2 + 0.06 * math.sin(t * 2))
    guitar(img, cam, 450, 850, 380, -math.pi / 2 - 0.05 * math.sin(t * 2.3))
    def glass(L, shf):
        poly(L, shf(cam), [(180, 520), (300, 520), (160, 1160), (100, 1160), (100, 700)], hexc('#ffffff'))
    alpha_draw(img, glass, 0.3)
    rect(img, cam, 700, 500, 960, 1300, hexc('#7a5234'), INK, 6)
    rect(img, cam, 740, 560, 920, 900, hexc('#bfe0ea'), INK, 4)
    sw = 0.3 * math.sin(t * 9) * math.exp(-t * 1.5)
    poly(img, cam, tf([(-70, 0), (70, 0), (70, 70), (-70, 70)], 830, 640, sw), CREAM, INK, 4)
    c = tf([(0, 35)], 830, 640, sw)[0]
    text(img, 'ABERTO', *cam.p(*c), 'black', 30, INK, 0, rot=-sw)
    u = 6.0
    x = lerp(740, 300, t / D)
    bob = abs(math.sin(t * 10)) * 26
    y = 1300 - bob
    person(img, cam, x, y, u, t, pose='none', face=-1, look=0.6, mouth='smile', blink_seed=3, wind=1.2)
    hl, hr = arms(img, cam, x, y, u, (-2.75, -0.15), (2.75, 0.15), face=-1)
    cy = y - u * 132
    gcase(img, cam, x, cy, 620, 0.06 * math.sin(t * 10) + math.pi, col=CASE)
    for k in range(4):
        ph = (t * 1.3 + k * 0.25) % 1
        note(img, cam, x + 180 + k * 40 + ph * 60, cy - 60 - ph * 200 + 30 * math.sin(k), 1.6 * math.sin(ph * math.pi) + 0.2, INK)
    for k in range(5):
        ph = (t * 1.5 + k / 5) % 1
        sparkle(img, cam, x - 300 + k * 150, cy - 140 + 60 * math.sin(k * 2), 30 * math.sin(ph * math.pi))


def sc_day(img, t, sh, ctx):
    cam = cam3(t, 4)
    wall = WALL; img[:] = wall
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, H + 20, lerpc(wall, INK, 0.035))
    sw = 0.1 * math.sin(t * 18) * math.exp(-t * 5)
    calendar(img, cam, 540, 300, 640, 860, sw, 'DIA', '1', 430)
    q = seg(t, 0.0, 0.3)
    if q < 1:
        px, py = 540 + q * 700, 780 - 500 * q + 700 * q * q
        poly(img, cam, tf([(-320, -360), (320, -360), (320, 360), (-320, 360)], px, py, q * 2.2), PAPER, INK, 6)
    k = t - 0.18
    if 0 < k < 0.3: rays(img, cam, 540, 800, 380 + k * 300, 440 + k * 420, 10, CREAM, 8)


def _rug(img, cam):
    ellipse(img, cam, 640, 1135, 440, 120, hexc('#d9c7a3'), 0, TEALISH, 10)

def sc_promise(img, t, sh, ctx):
    cam = cam3(t, 5); ev = sh['events']; say = ev['say']
    room(img, cam, t)
    _rug(img, cam)
    k = max(0.0, back_out(seg(t, 0.15, 0.6), 1.2))
    open_case(img, cam, 640, 1100, 660, k, glow=seg(t, 0.4, 0.9), t=t)
    for j in range(6):
        ph = (t * 1.2 + j / 6) % 1
        if t > 0.5: sparkle(img, cam, 420 + j * 90, 1010 - ph * 240, 30 * math.sin(ph * math.pi))
    x, u = 200, 6.2
    if t < 0.62:
        person(img, cam, x, 1300, u, t, pose='reach', look=0.9, mouth='smile', blink_seed=5, wind=0.5)
    else:
        jump = abs(math.sin((t - say) * 8)) * 34 if t > say else abs(math.sin((t - 0.62) * 9)) * 14
        y = 1300 - jump
        person(img, cam, x, y, u, t, pose='none', look=0.7, mouth='smile', blink_seed=5, wind=0.9)
        w_ = 0.18 * math.sin(t * 12)
        arms(img, cam, x, y, u, (-2.7 + w_, -0.2), (2.7 - w_, 0.2))
    bubble(img, cam, 'vou aprender!', 470, 470, (270, 660), back_out(seg(t, say - 0.05, say + 0.22)), 60)

def sc_appear(img, t, sh, ctx):
    cam = cam3(t, 6); ev = sh['events']; land = ev['land']
    room(img, cam, t)
    _rug(img, cam)
    k = 1.0 if t < land else 1 - ease_out((t - land) / 0.1)
    open_case(img, cam, 640, 1100, 660, k, glow=1.0 if t < land else 0.0, t=t)
    x, u = 200, 6.2
    kk = t - land
    if t < land:
        y = 1300 - abs(math.sin(t * 8)) * 16
        person(img, cam, x, y, u, t, pose='none', look=0.7, mouth='smile', blink_seed=5, wind=0.9)
        arms(img, cam, x, y, u, (-2.7, -0.2), (2.7, 0.2))
        q = seg(t, 0.2, land)
        ax = lerp(1250, 640, q); ay = lerp(300, 905, q) - math.sin(q * math.pi) * 300; sq = -0.5 * math.sin(q * math.pi)
    else:
        hop = math.sin(math.pi * seg(kk, 0.02, 0.4)) * 70
        person(img, cam, x, 1300 - hop, u, t, pose='idle', look=0.9, mouth='neutral', blink_seed=5, wind=0.5)
        if kk < 0.8:
            text(img, '?!', *cam.p(x + 30, 1300 - u * 128 - hop), 'black', 84, CREAM, 9, INK, scale=back_out(kk / 0.15))
        ax = 640; ay = 905 - abs(math.sin(kk * 7)) * 34 * math.exp(-kk * 3); sq = 0.7 * math.exp(-kk * 9)
        if kk < 0.5:
            for j in range(5):
                for sx in (-1, 1):
                    circle(img, cam, (640 + sx * (330 + kk * 260 + j * 24), 1120 - j * 16 - kk * 60), 26 * (1 - kk / 0.5), hexc('#f4efe6'))
            pc = cam.p(640, 760 - kk * 120)
            text(img, 'TUM!', pc[0], pc[1] - 120, 'black', 76, CREAM, 9, INK, scale=back_out(kk / 0.12), alpha=clamp(1 - (kk - 0.3) / 0.2))
    amanha(img, cam, ax, ay, 118, t, look=(-0.8, 0.3) if t > land else (-0.3, 0.9), squash=sq)
    if kk > 0.3:
        red_arm(img, cam, (ax + 95, ay + 10), (ax + 205, ay - 120 + 34 * math.sin(t * 13)), 22)


def sc_smile(img, t, sh, ctx):
    mode = sh['params']['mode']; ev = sh['events']; cam = cam3(t, 7)
    bgc = {'a': hexc('#e9dcc0'), 'b': hexc('#b7ad9f'), 'c': hexc('#cfc4b2')}[mode]
    img[:] = vgrad(lerpc(bgc, CREAM, 0.35), lerpc(bgc, INK, 0.18))
    for k in range(7):
        circle(img, cam, (80 + k * 170 + 30 * math.sin(t * 0.8 + k), 300 + 240 * rnd(k, 5) + 20 * math.sin(t + k)), 70 + 30 * rnd(k, 6), lerpc(bgc, CREAM, 0.55))
    x, y, r = 540, 740, 285
    f = ev['freeze']
    if mode == 'c':
        y = lerp(2300, 740, back_out(seg(t, 0.08, 0.5), 1.15))
    if mode == 'b':
        poly(img, cam, ellipse_pts(420, 1560, 900, 480), OLD_C[0], INK, 7)
        poly(img, cam, ellipse_pts(1130, 640, 330, 380), hexc('#dcd8d2'), INK, 7)
        x, y, r = 470, 760, 270
    fr = ease_out(seg(t, f, f + 0.25))
    tb = min(t, f)
    bob = math.sin(tb * 5) * 12 * (1 - fr)
    look = (math.sin((t - f - 0.25) * 6.5), 0.15) if t > f + 0.25 else (0, 0)
    if mode == 'a' and t < f + 0.1:
        w_ = math.sin(t * 15) * 60
        red_arm(img, cam, (x + r * 0.8, y + 60), (x + r * 1.25 + w_, y - r * 0.75), 40, 44)
        for j in range(4):
            ph = (t * 1.6 + j / 4) % 1
            sparkle(img, cam, 180 + j * 230, 360 - ph * 160 + 60 * (j % 2), 34 * math.sin(ph * math.pi), CREAM)
    amanha(img, cam, x, y + bob, r, tb, look=look, frost=fr)
    if t > f:
        k = t - f
        tx, ty = x + r * 0.27, y + r * 0.3
        sparkle(img, cam, tx, ty, 120 * math.sin(math.pi * seg(k, 0.03, 0.55)), hexc('#ffffff'))
        if k < 0.7:
            pc = cam.p(x + r * 0.95, y + r * 0.05 - k * 60)
            text(img, 'ting!', pc[0], pc[1], 'bold_it', 70, CREAM, 8, INK, scale=back_out(k / 0.15), alpha=clamp(1 - (k - 0.5) / 0.2))
        for j in range(8):
            ph = (k * 0.9 + j / 8) % 1
            a = j * 0.8 + 0.3
            sparkle(img, cam, x + math.cos(a) * r * (1.15 + 0.3 * ph), y + r * 0.35 + math.sin(a) * r * (0.75 + 0.2 * ph), 26 * math.sin(ph * math.pi) * fr, ICE)


def sc_couch(img, t, sh, ctx):
    cam = cam3(t, 9)
    room(img, cam, t)
    cc = hexc('#7f9a8f')
    rrect(img, cam, 250, 800, 890, 1140, 50, cc, INK, 6)
    rrect(img, cam, 210, 940, 330, 1250, 40, lerpc(cc, INK, 0.12), INK, 6)
    rrect(img, cam, 810, 940, 930, 1250, 40, lerpc(cc, INK, 0.12), INK, 6)
    q = seg(t, 0.0, 0.3)
    drop = (1 - ease_in(q)) * 260 if q < 1 else -abs(math.sin((t - 0.3) * 11)) * 46 * math.exp(-(t - 0.3) * 5)
    sink = 26 * math.exp(-max(0, t - 0.3) * 6) * (t > 0.3)
    rrect(img, cam, 300, 1085 + sink, 840, 1220, 36, lerpc(cc, CREAM, 0.12), INK, 6)
    u = 6.0
    person(img, cam, 520, 1340 - drop + sink * 0.6, u, t, pose='sit', look=0.3, mouth='smile', blink_seed=9, wind=0.4, nod=-0.14 * seg(t, 0.35, 0.7), slump=0.5 * seg(t, 0.35, 0.8))
    k = t - 0.35
    if k > 0:
        pc = cam.p(690, 640 - k * 90)
        text(img, 'aaah...', pc[0], pc[1], 'bold_it', 66, CREAM, 8, INK, scale=back_out(k / 0.18))
        for j in range(3):
            note(img, cam, 300 + j * 60, 760 - k * 120 - j * 50, 1.3, INK)
    amanha(img, cam, 870, 870 - abs(math.sin(t * 7)) * 22, 82, t, look=(-0.9, 0.5))


def _icon(img, cam, kind, x, y, tone=0.0):
    circle(img, cam, (x, y), 62, lerpc(hexc('#e9dcc0'), hexc('#cfc8bb'), tone), INK, 5)
    if kind == 0:
        rrect(img, cam, x - 17, y - 44, x + 17, y + 44, 17, SKIN, INK, 4)
        rect(img, cam, x - 21, y - 16, x + 21, y + 12, CREAM, INK, 3)
        for dx in (-9, 0, 9): circle(img, cam, (x + dx, y - 2), 2.5, INK)
    elif kind == 1:
        note(img, cam, x - 12, y + 22, 1.5, INK)
        line(img, cam, (x + 14, y - 30), (x + 40, y - 4), INK, 6); line(img, cam, (x + 40, y - 30), (x + 14, y - 4), INK, 6)
    else:
        guitar(img, cam, x, y, 100, -0.7)
        line(img, cam, (x - 42, y - 42), (x + 42, y + 42), INK, 9)

def _check(img, cam, x, y, k):
    rrect(img, cam, x - 42, y - 42, x + 42, y + 42, 10, PAPER, INK, 5)
    if k < 0: return
    s = back_out(k / 0.16, 2.2)
    c = Cam(s * cam.z, cam.ox, cam.oy, x, y)
    pts = [(x - 34, y - 2), (x - 8, y + 26), (x + 44, y - 44)]
    polyline(img, c, pts, INK, 26); polyline(img, c, pts, CHECK, 15)
    if k < 0.25: rays(img, cam, x, y, 70 + k * 200, 100 + k * 320, 8, CHECK, 6)

def sc_board(img, t, sh, ctx):
    mode = sh['params']['mode']; ev = sh['events']; cam = cam3(t, 10)
    three = mode == 'three'
    stamp3 = ev.get('stamp', 1e9)
    k3 = t - stamp3
    tone = 0.55 if three else 0.0
    wall = lerpc(WALL, hexc('#b3ada3'), tone)
    img[:] = vgrad(lerpc(wall, CREAM, 0.2), lerpc(wall, INK, 0.12))
    jy = (math.sin(k3 * 50) * 16 * math.exp(-k3 * 8)) if k3 > 0 else 0
    bc = Cam(1.0, cam.ox, cam.oy + jy)
    bcol = lerpc(hexc('#f6efdd'), hexc('#d9d3c6'), tone)
    line(img, bc, (300, 60), (540, 300), INK, 6); line(img, bc, (780, 60), (540, 300), INK, 6)
    rrect(img, bc, 130, 300, 950, 1215, 26, bcol, INK, 7)
    rrect(img, bc, 130, 300, 950, 440, 26, INK, INK, 7)
    text(img, 'PLANO', *bc.p(300, 372), 'black', 70, CREAM, 0)
    text(img, 'AMANHÃ', *bc.p(610, 372), 'black', 70, RED, 0)
    rows = [('sem dedo doendo', 0), ('sem errar nota', 1), ('sem música', 2)]
    if three:
        st = [-1e9, -1e9, stamp3]; appear = [-1, -1, ev['write']]; pulse = [ev['p1'], ev['p2'], None]
    else:
        st = [ev['stamp1'], ev['stamp2'], 1e9]; appear = [0.08, 1.45, 1e9]; pulse = [None, None, None]
    cur = 0
    for i, (lab, ic) in enumerate(rows):
        y = 580 + i * 215
        line(img, bc, (170, y + 105), (910, y + 105), lerpc(bcol, INK, 0.2), 4)
        a = seg(t, appear[i], appear[i] + 0.25)
        if a > 0:
            pu = 0.0
            if pulse[i] is not None and t > pulse[i]:
                pu = math.exp(-(t - pulse[i]) * 5)
                cur = max(cur, i)
            ox = (1 - ease_out(a)) * -80
            _icon(img, bc, ic, 240 + ox, y - pu * 14, tone)
            n = len(lab) if not (three and i == 2) else int(len(lab) * seg(t, appear[i], appear[i] + 0.4) + 0.001)
            if n > 0:
                rg = text_rgba(lab[:n], 'xbold', 50, INK, 0, INK, 2000)
                pc = bc.p(330 + ox, y - pu * 14)
                blit_rgba(img, rg, pc[0] + rg.shape[1] / 2 * (1 + pu * 0.08), pc[1], 1 + pu * 0.08, clamp(a * 2))
            if t >= appear[i]: cur = max(cur, i)
        else:
            for d in range(7):
                line(img, bc, (250 + d * 70, y), (290 + d * 70, y), lerpc(bcol, INK, 0.3), 7)
        _check(img, bc, 860, y, t - st[i])
    if three:
        cobweb(img, bc, 130, 440, 1, 1, 200, 1.0)
        dust(img, cam, t, 40, hexc('#e6e2da'), seed=28, speed=0.4)
        if k3 > 0:
            gray_down(img, 0.55 * ease_out(k3 / 0.5))
            if k3 < 0.5:
                pc = bc.p(540, 1010 - k3 * 50)
                text(img, 'TUM.', pc[0] - 250, pc[1] + 150, 'black', 70, CREAM, 9, INK, scale=back_out(k3 / 0.12), alpha=clamp(1 - (k3 - 0.3) / 0.2))
    ax, ay = 915, 225 + jy - abs(math.sin(t * 6)) * 10
    ty = 580 + cur * 215
    amanha(img, cam, ax, ay, 100, t, look=(-0.5, 1))
    hand = (775 + 10 * math.sin(t * 8), ty - 70)
    red_arm(img, cam, (ax - 60, ay + 60), (ax - 80, ay + 170), 20, 14)
    limb(img, cam, (ax - 80, ay + 170), hand, WOOD, 10, 3)


def sc_sleep(img, t, sh, ctx):
    cam = cam3(t, 11)
    room(img, cam, t, night=1.0, poster=False)
    gcase(img, cam, 900, 700, 600, -math.pi / 2 + 0.1, col=hexc('#2a2533'), trim=hexc('#443c52'))
    P = case_pt(900, 700, 600, -math.pi / 2 + 0.1, -0.52, 0)
    postit(img, cam, P[0], P[1], 130, 0.1, glow=0.8 + 0.2 * math.sin(t * 4))
    bc = hexc('#4a3f5e')
    rect(img, cam, 130, 880, 180, 1260, bc, INK, 5); rect(img, cam, 940, 960, 985, 1260, bc, INK, 5)
    rrect(img, cam, 150, 1010, 970, 1150, 30, hexc('#6a6486'), INK, 6)
    rrect(img, cam, 190, 940, 420, 1030, 36, hexc('#d8d6e6'), INK, 5)
    br = math.sin(t * 2.2) * 10
    hx, hy = 330, 945
    circle(img, cam, (hx, hy), 64, lerpc(SKIN, hexc('#8a84a8'), 0.35), INK, 5)
    poly(img, cam, ellipse_pts(hx - 6, hy - 14, 66, 56, 0, 20, math.pi * 0.9, math.pi * 2.05), lerpc(HAIR, hexc('#1c1a2e'), 0.3), INK, 5)
    poly(img, cam, [(hx - 62, hy - 26), (hx + 60, hy - 34), (hx + 62, hy - 10), (hx - 64, hy - 2)], RED, INK, 4)
    polyline(img, cam, ellipse_pts(hx + 22, hy + 10, 12, 7, 0, 8, 0.2, math.pi - 0.2), INK, 5)
    polyline(img, cam, ellipse_pts(hx + 30, hy + 34, 14, 9, 0, 8, 0.2, math.pi - 0.2), INK, 4)
    pull = ease_out(seg(t, 0.25, 0.8))
    bl = hexc('#4f63a8')
    top = [(lerp(470, 400, pull), 1000)]
    for i in range(13):
        xx = 470 + i * 40
        top.append((xx, 930 - 46 * math.sin(math.pi * i / 12) - br * math.sin(math.pi * i / 12)))
    poly(img, cam, top + [(970, 1000), (970, 1100), (lerp(470, 400, pull), 1100)], bl, INK, 6)
    for i in range(4):
        line(img, cam, (560 + i * 110, 960), (560 + i * 110, 1094), lerpc(bl, CREAM, 0.3), 8)
    for j in range(3):
        ph = (t * 0.7 + j / 3) % 1
        pc = cam.p(400 + ph * 130 + j * 10, 860 - ph * 260)
        text(img, 'Z', pc[0], pc[1], 'black', int(46 + 50 * ph), CREAM, 7, INK, alpha=math.sin(ph * math.pi))
    ax = keyed(t, [(0, 760), (0.25, 620), (0.8, 470), (1.2, 520)])
    ay = 835 - abs(math.sin(t * 8)) * 26
    amanha(img, cam, ax, ay, 84, t, look=(-0.9, 0.6))
    if t < 0.85:
        red_arm(img, cam, (ax - 60, ay + 40), (lerp(470, 400, pull) + 10, 985), 18)
    else:
        red_arm(img, cam, (ax - 60, ay + 30), (ax - 120, ay + 70 + 14 * math.sin(t * 12)), 18)


def _dusty_case(img, cam, q, seed=3):
    cx, cy = CASE_C
    def spk(L, shf):
        c = shf(cam)
        for i in range(int(170 * q)):
            lx = -0.95 + 1.9 * rnd(i, seed); ly = (-0.9 + 1.8 * rnd(i, seed + 1)) * (1.0 if lx < 0.2 else 0.36)
            p = case_pt(cx, cy, CASE_LEN, CASE_ROT, lx, ly)
            circle(L, c, p, 5 + 10 * rnd(i, seed + 2), hexc('#d9d3c8'))
    alpha_draw(img, spk, 0.5)

def sc_dust(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 12)
    q = seg(t, 0, D)
    floor_top(img, cam, 0.5 * q)
    cx, cy = CASE_C
    gcase(img, cam, cx, cy, CASE_LEN, CASE_ROT, col=lerpc(CASE, hexc('#5a5450'), 0.4 * q))
    P = case_pt(cx, cy, CASE_LEN, CASE_ROT, -0.52, 0.0)
    postit(img, cam, P[0], P[1], 240, 0.12, faded=0.5 * q, lift=0.3 + 0.2 * math.sin(t * 4))
    _dusty_case(img, cam, ease_out(q))
    hd = case_pt(cx, cy, CASE_LEN, CASE_ROT, 0.97, 0.0)
    wq = ease_out(seg(t, 0.2, 1.6))
    cobweb(img, cam, W + 10, -10, -1, 1, 520, wq)
    line(img, cam, (W + 10, -10), lerp2((W + 10, -10), hd, wq), hexc('#f0ece4'), 3)
    sy = keyed(t, [(0, -80), (0.35, -80), (1.25, 470)]) + (math.sin(t * 7) * 14 if t > 1.25 else 0)
    sx = 300
    line(img, cam, (sx, -20), (sx, sy), hexc('#f0ece4'), 3)
    for j in range(4):
        for s_ in (-1, 1):
            a = 0.5 + j * 0.42 + 0.12 * math.sin(t * 14 + j)
            polyline(img, cam, [(sx, sy), (sx + s_ * 34 * math.cos(a - 0.9), sy - 26 * math.sin(a - 0.3) + 6), (sx + s_ * 58 * math.cos(a - 1.0), sy + 30 * math.sin(a))], INK, 5)
    circle(img, cam, (sx, sy), 26, INK)
    circle(img, cam, (sx - 9, sy + 6), 6, CREAM); circle(img, cam, (sx + 9, sy + 6), 6, CREAM)
    for j in range(10):
        ph = (t * 0.5 + rnd(j, 9)) % 1
        circle(img, cam, (rnd(j, 7) * W, ph * 1300), 5 + 5 * rnd(j, 8), hexc('#e6e0d4'))


def sc_strings(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 13); snap = sh['events']['snap']
    img[:] = GTR
    for k in range(9):
        line(img, cam, (-60, 150 + k * 230 + 10 * math.sin(k)), (W + 60, 130 + k * 230), lerpc(GTR, GTR_D, 0.35), 5)
    circle(img, cam, (140, 800), 430, hexc('#8a5a2c'), INK, 7)
    circle(img, cam, (140, 800), 395, GTR)
    circle(img, cam, (140, 800), 350, hexc('#2b1e16'), INK, 7)
    rust = hexc('#a8552a')
    kk = t - snap
    for i in range(6):
        y0 = 520 + i * 112
        w = 13 - i * 1.4
        vib = (math.sin(t * 70 + i) * 7 * math.exp(-kk * 4)) if kk > 0 else 0
        front = lerp(-120, 1300, seg(t, 0.05 + i * 0.05, D * 0.8 + i * 0.04))
        if i == 2 and kk > 0:
            c1 = [(-60, y0)] + [(lerp(-60, 430, j / 10) , y0 - (j / 10) ** 2 * 300 * ease_out(kk / 0.25) * (1 + 0.15 * math.sin(t * 20))) for j in range(1, 11)]
            c2 = [(W + 60, y0)] + [(lerp(W + 60, 640, j / 10), y0 + (j / 10) ** 2 * 280 * ease_out(kk / 0.25) * (1 + 0.15 * math.sin(t * 17))) for j in range(1, 11)]
            for c in (c1, c2):
                polyline(img, cam, c, INK, w + 6); polyline(img, cam, c, rust, w)
            continue
        line(img, cam, (-60, y0 + 12), (W + 60, y0 + 12), lerpc(GTR, INK, 0.3), w)
        line(img, cam, (-60, y0 + vib), (W + 60, y0 + vib), INK, w + 6)
        line(img, cam, (-60, y0 + vib), (W + 60, y0 + vib), STEEL_L, w)
        if front > -60:
            line(img, cam, (-60, y0 + vib), (front, y0 + vib), rust, w)
            for j in range(int(max(0, front) / 46)):
                circle(img, cam, (j * 46 + 30 * rnd(j, i), y0 + vib + (rnd(j, i + 9) - 0.5) * 10), w * (0.5 + 0.5 * rnd(j, i + 4)), hexc('#7d3c1c'))
            circle(img, cam, (front, y0 + vib), w * 0.9, hexc('#d9813f'))
    for j in range(16):
        ph = (t * 0.8 + rnd(j, 21)) % 1
        circle(img, cam, (rnd(j, 22) * W, 500 + rnd(j, 23) * 500 + ph * 500), 6 * (1 - ph), hexc('#8a4520'))
    if 0 < kk < 0.7:
        rays(img, cam, 540, 744, 60 + kk * 300, 110 + kk * 480, 8, CREAM, 8, 0.4)
        pc = cam.p(600, 330 - kk * 50)
        text(img, 'PLING!', pc[0], pc[1], 'black', 96, CREAM, 10, INK, scale=back_out(kk / 0.14), alpha=clamp(1 - (kk - 0.5) / 0.2), rot=-0.1)


def sc_pile(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 14)
    floor_top(img, cam, 0.5)
    cx, cy = CASE_C
    gcase(img, cam, cx, cy, CASE_LEN, CASE_ROT, col=lerpc(CASE, hexc('#5a5450'), 0.4))
    _dusty_case(img, cam, 1.0)
    N = 30
    fq = seg(t, 0.0, D - 0.3) ** 1.5 * N
    n = int(fq) + 1
    last = None
    for i in range(min(n, N)):
        if i == 0: lx, ly = -0.52, 0.0
        else:
            lx = -0.9 + 1.75 * rnd(i, 31); ly = (-0.75 + 1.5 * rnd(i, 32)) * (1.0 if lx < 0.15 else 0.3)
        p = case_pt(cx, cy, CASE_LEN, CASE_ROT, lx, ly)
        age = fq - i
        sc = 1 + 0.25 * (1 - ease_out(clamp(age / 0.7))) if i > 0 else 1
        postit(img, cam, p[0], p[1], 200 if i else 240, (rnd(i, 33) - 0.5) * 0.9 if i else 0.12, faded=clamp((n - i) / 40) * 0.6, scale=sc, lift=0.3 * rnd(i, 34))
        last = (p, age)
    ax, ay = 905, 265 - abs(math.sin(t * 16)) * 14
    amanha(img, cam, ax, ay, 108, t, look=(-0.8, 0.9))
    if last and n <= N:
        p, age = last
        hand = (p[0] + 30, p[1] - 60 - 120 * clamp(age))
        red_arm(img, cam, (ax - 75, ay + 50), hand, 26)
        if age < 0.5:
            rays(img, cam, p[0], p[1], 130, 190, 6, CREAM, 6, n * 0.7)
        if n % 3 == 0 and age < 0.8:
            pc = cam.p(150 + (n * 137) % 500, 330 + (n * 71) % 160)
            text(img, 'plact!', pc[0], pc[1], 'bold_it', 60, CREAM, 8, INK, rot=(rnd(n, 2) - 0.5) * 0.4)
    else:
        red_arm(img, cam, (ax - 75, ay + 50), (ax - 150, ay + 120), 26)


def sc_cal365(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 15); stop = sh['events']['stop']
    wall = lerpc(WALL, hexc('#bdb6aa'), 0.4); img[:] = wall
    for x in range(-40, W + 40, 96):
        rect(img, cam, x, -20, x + 44, 1300, lerpc(wall, INK, 0.035))
    fl = lerpc(FLOOR, hexc('#857c72'), 0.4)
    rect(img, cam, -60, 1300, W + 60, H + 60, fl); rect(img, cam, -60, 1272, W + 60, 1300, lerpc(fl, INK, 0.28), INK, 3)
    q = ease_io(seg(t, 0.15, stop))
    n = int(1 + 364 * q)
    k = t - stop
    sw = 0.12 * math.sin(k * 9) * math.exp(-k * 2.5) if k > 0 else 0.015 * math.sin(t * 30)
    calendar(img, cam, 560, 300, 640, 800, sw, 'DIA', str(n), 300)
    for j in range(8):
        st = 0.1 + j * (stop - 0.2) / 8
        kk = t - st
        if kk < 0 or kk > 1.1: continue
        dr = 1 if j % 2 else -1
        px = 560 + dr * (330 + kk * (500 + 200 * rnd(j, 41))); py = 900 - 420 * kk + 950 * kk * kk
        ro = kk * 6 * dr
        poly(img, cam, tf([(-200, -220), (200, -220), (200, 220), (-200, 220)], px, py, ro), PAPER, INK, 5)
        text(img, str(int(1 + 364 * ease_io(seg(st, 0.15, stop)))), *cam.p(px, py), 'black', 150, lerpc(RED, PAPER, 0.35), 0, rot=-ro, scale=0.9)
    if 0 < k < 0.4:
        rays(img, cam, 560, 760, 420 + k * 260, 480 + k * 400, 10, CREAM, 8)
    ax, ay = 800, 250 - abs(math.sin(t * 9)) * 12 * (k < 0)
    amanha(img, cam, ax, ay, 92, t, look=(-0.8, 0.9))
    fl_ = math.sin(t * 22) * 50 if k < 0 else 0
    red_arm(img, cam, (ax - 70, ay + 40), (ax - 150 + fl_, ay + 150 + abs(fl_) * 0.5), 20)
    u = 4.6
    person(img, cam, 150, 1300, u, t, pose='idle', look=0.9, mouth='sad' if k > 0 else 'neutral', blink_seed=15, wind=0.3,
           head_down=-0.0, slump=0.6 * ease_out(seg(k, 0, 0.5)), nod=-0.18 * (1 - ease_out(seg(k, 0, 0.5))))
