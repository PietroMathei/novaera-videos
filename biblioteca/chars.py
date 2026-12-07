"""Characters and props, all procedural."""
import math
import numpy as np
from gfx import *

SKIN = hexc('#e9b48c'); SKIN_D = hexc('#c98d66')
HAIR = hexc('#3b2a20')
TEAL = hexc('#2f6f73'); TEAL_D = hexc('#245759')
SHIRT = hexc('#f2e6cf')
BOOT = hexc('#3a2b22')
BROWN = hexc('#6b4a32'); BROWN_D = hexc('#553a27')
MUSTARD = hexc('#d4a23c')
GRAY_M = hexc('#e9e4dc')
HAT = hexc('#2b2522')
GOLD = hexc('#e2b54a'); GOLD_D = hexc('#b58a2c')
STEEL = hexc('#7e8790'); STEEL_L = hexc('#b9c2ca'); STEEL_D = hexc('#535a62')
WOOD = hexc('#7a5234'); WOOD_D = hexc('#5c3d27')
GREEN = hexc('#2e5b46'); GREEN_D = hexc('#22463a')
BRASS = hexc('#c9a24a')
SILVER = hexc('#c3ccd4'); SILVER_D = hexc('#8f9aa6'); NAVY = hexc('#34405a')
WIN = hexc('#ffe2a0')
OW = 3.2  # outline width in units-ish (scaled)


class Rig:
    """maps local character units to world with a camera; supports head rotation."""
    def __init__(self, cam, x, y, u, face=1):
        self.cam, self.x, self.y, self.u, self.f = cam, x, y, u, face
    def w(self, lx, ly):
        return (self.x + lx * self.u * self.f, self.y + ly * self.u)
    def ws(self, pts): return [self.w(*p) for p in pts]

def rot_about(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]

def _arm(img, R, sh, ang1, ang2, l1, l2, wsleeve, col, hand=SKIN, ow=None):
    """angles in radians from straight down (positive = forward for face=1)"""
    x0, y0 = sh
    ex, ey = x0 + math.sin(ang1) * l1, y0 + math.cos(ang1) * l1
    hx, hy = ex + math.sin(ang1 + ang2) * l2, ey + math.cos(ang1 + ang2) * l2
    o = (ow if ow is not None else OW) * R.u / 6
    limb(img, R.cam, R.w(x0, y0), R.w(ex, ey), col, wsleeve * R.u, o)
    limb(img, R.cam, R.w(ex, ey), R.w(hx, hy), col, wsleeve * 0.92 * R.u, o)
    circle(img, R.cam, R.w(hx, hy), 4.8 * R.u, hand, INK, o)
    return (hx, hy)


def hero(img, cam, x, y, u, t, pose='idle', face=1, look=0.0, head_down=0.0, mouth='neutral',
         blink_seed=0, wind=1.0, breathe=1.0, nod=0.0, slump=0.0, age=0.0, headband=True, glasses=False, beard=0.0, hunch=0.0, spots=False, tremble=0.0, apron=None, stroke=0.0):
    """u = px per unit; ~100 units tall. (x,y)=feet."""
    R = Rig(cam, x, y, u, face)
    o = OW * u / 6
    br = math.sin(t * 2.4) * 0.6 * breathe
    sy = slump * 4  # shoulders drop
    # legs & boots
    for sx in (-1, 1):
        if pose == 'floor':
            c_ = TEAL_D if sx < 0 else TEAL
            limb(img, cam, R.w(sx * 5, -44), R.w(24 + sx * 3, -40 + 10), c_, 13 * u, o)
            limb(img, cam, R.w(24 + sx * 3, -30), R.w(40 + sx * 3, -6), c_, 12 * u, o)
            ellipse(img, cam, *R.w(44 + sx * 3, -4), 10 * u, 5.5 * u, BOOT, 0, INK, o)
            continue
        if pose == 'sit':
            c_ = TEAL_D if sx < 0 else TEAL
            limb(img, cam, R.w(sx * 5, -44), R.w(20 + sx * 3, -43), c_, 13 * u, o)
            limb(img, cam, R.w(20 + sx * 3, -43), R.w(22 + sx * 3, -7), c_, 12 * u, o)
            ellipse(img, cam, *R.w(25 + sx * 3, -3), 10 * u, 5.5 * u, BOOT, 0, INK, o)
            continue
        limb(img, cam, R.w(sx * 7, -44), R.w(sx * 9, -7), TEAL_D if sx < 0 else TEAL, 13 * u, o)
        ellipse(img, cam, *R.w(sx * 9 + 3 * face, -3), 10 * u, 5.5 * u, BOOT, 0, INK, o)
    # back arm (behind body)
    shoulderL = (-15, -74 + br + sy); shoulderR = (15, -74 + br + sy)
    if pose == 'idle':
        _arm(img, R, shoulderL, -0.12 + 0.03 * math.sin(t * 2), -0.05, 17, 16, 8.5, SHIRT)
    elif pose == 'clipboard':
        _arm(img, R, shoulderL, -0.15, -0.1, 17, 16, 8.5, SHIRT)
    elif pose == 'down':
        _arm(img, R, shoulderL, -0.04, 0.0, 17, 16, 8.5, SHIRT)
    elif pose in ('sit', 'floor'):
        _arm(img, R, shoulderL, 0.35, 0.9, 17, 15, 8.5, SHIRT)
    elif pose in ('paint', 'reach', 'brush'):
        _arm(img, R, shoulderL, -0.1, -0.1, 17, 16, 8.5, SHIRT)
    # torso
    poly(img, cam, R.ws(rrect_pts(-17, -81 + br + sy, 17, -40, 8)), SHIRT, INK, o)
    poly(img, cam, R.ws(rrect_pts(-12, -66 + br + sy, 12, -38, 4)), TEAL, INK, o)
    if spots:
        for k_, (px_, py_, c_) in enumerate(((-6, -58, '#e9b949'), (5, -50, '#5f8fc9'), (-3, -45, '#f0a35e'), (7, -61, '#8fbf7a'))):
            circle(img, cam, R.w(px_, py_ + br + sy), 1.8 * u, hexc(c_))
    line(img, cam, R.w(-10, -66 + br + sy), R.w(-13, -80 + br + sy), TEAL, 3.2 * u)
    line(img, cam, R.w(10, -66 + br + sy), R.w(13, -80 + br + sy), TEAL, 3.2 * u)
    circle(img, cam, R.w(-8, -62 + br + sy), 1.6 * u, BRASS)
    circle(img, cam, R.w(8, -62 + br + sy), 1.6 * u, BRASS)
    # head
    hc = (hunch * 6, -94 + br * 0.8 + sy * 1.4 + head_down * 6 + hunch * 5)
    hair_c = lerpc(HAIR, hexc('#dcd8d2'), age)
    tx_ = tremble * math.sin(t * 40) * 0.6
    tilt = (head_down * 0.42 + nod) * face
    def H_(pts): return R.ws(rot_about(pts, 0, -80 + sy, tilt / face if face else tilt))
    # neck
    limb(img, cam, R.w(0, -80 + sy), R.w(0, -86 + sy), SKIN, 8 * u, o)
    # headband tails (behind head)
    tails = []
    for k in range(9):
        q = k / 8
        tails.append((-12 - q * 26, hc[1] - 5 + q * 4 + math.sin(t * 9 * wind - q * 4) * 4 * q * wind + q * 3 * (1 - wind)))
    tails2 = [(px, py + 4 + math.sin(t * 8.3 - k * 0.5) * 1.5 * wind) for k, (px, py) in enumerate(tails)]
    if headband:
        polyline(img, cam, H_(tails), INK, 5.6 * u)
        polyline(img, cam, H_(tails), RED, 3.6 * u)
        polyline(img, cam, H_(tails2[:7]), INK, 5.0 * u)
        polyline(img, cam, H_(tails2[:7]), RED, 3.0 * u)
    poly(img, cam, H_(ellipse_pts(hc[0], hc[1], 13.5, 14.5)), SKIN, INK, o)
    # ear
    poly(img, cam, H_(ellipse_pts(hc[0] - 9, hc[1] + 1, 3, 4)), SKIN_D, INK, o * 0.7)
    # hair cap + fringe
    hair = ellipse_pts(hc[0], hc[1] - 1, 14.2, 14.6, 0, 24, math.pi, 2 * math.pi)
    fl = math.sin(t * 7 * wind) * 1.2 * wind
    hair += [(hc[0] + 14, hc[1] - 2), (hc[0] + 10, hc[1] - 6), (hc[0] + 5 + fl, hc[1] - 3), (hc[0] + 1, hc[1] - 7), (hc[0] - 6, hc[1] - 4), (hc[0] - 14, hc[1] - 1)]
    poly(img, cam, H_(hair), hair_c, INK, o)
    if age < 0.7:
        poly(img, cam, H_([(hc[0] - 4, hc[1] - 14), (hc[0] + 2 + fl * 2, hc[1] - 21), (hc[0] + 4, hc[1] - 13)]), hair_c, INK, o * 0.7)
    # headband
    band = [(hc[0] - 14.2, hc[1] - 6), (hc[0] + 14.2, hc[1] - 8), (hc[0] + 14.4, hc[1] - 3.5), (hc[0] - 14.4, hc[1] - 1.8)]
    if headband:
        poly(img, cam, H_(band), RED, INK, o * 0.8)
    if beard > 0:
        bd = ellipse_pts(hc[0] + 2, hc[1] + 6, 13.5, 9 + 3 * beard, 0, 16, 0.15, math.pi - 0.15)
        poly(img, cam, H_(bd + [(hc[0] - 9, hc[1] + 4), (hc[0] + 13, hc[1] + 3)]), hair_c, INK, o * 0.7)
    # face (facing right => features shifted right)
    ex = 4 + look * 2
    period = 3.1 + (blink_seed % 5) * 0.37
    ph = (t + blink_seed * 0.77) % period
    blink = ph < 0.12
    for k, dx in enumerate((ex - 2.5, ex + 5.5)):
        cx_, cy_ = hc[0] + dx, hc[1] + 1 + head_down * 1.0
        if blink:
            polyline(img, cam, H_([(cx_ - 2, cy_), (cx_ + 2, cy_)]), INK, 1.4 * u)
        else:
            poly(img, cam, H_(ellipse_pts(cx_, cy_, 1.6, 2.3)), INK)
            circle(img, cam, H_([(cx_ + 0.5, cy_ - 0.8)])[0], 0.55 * u, CREAM)
        # brows
        by = cy_ - 4.6 - (1.2 if mouth == 'smile' else 0)
        sad = 1.0 if mouth == 'sad' else 0.0
        polyline(img, cam, H_([(cx_ - 2.2, by + (sad * 1.4 if k == 0 else -sad * 0.6)), (cx_ + 2.2, by - (sad * 0.6 if k == 0 else -sad * 1.4))]), INK, 1.5 * u)
    if glasses:
        for dx in (ex - 2.5, ex + 5.5):
            polyline(img, cam, H_(ellipse_pts(hc[0] + dx, hc[1] + 1, 3.4, 3.0)), INK, 1.1 * u)
        polyline(img, cam, H_([(hc[0] + ex + 0.9, hc[1] + 0.5), (hc[0] + ex + 2.1, hc[1] + 0.5)]), INK, 1.0 * u)
    mx, my = hc[0] + ex + 1.5, hc[1] + 7.5
    if mouth == 'smile':
        polyline(img, cam, H_(ellipse_pts(mx, my - 2, 3.6, 2.4, 0, 10, 0.2, math.pi - 0.2)), INK, 1.4 * u)
    elif mouth == 'sad':
        polyline(img, cam, H_(ellipse_pts(mx, my + 1.6, 3.0, 1.8, 0, 10, math.pi + 0.3, 2 * math.pi - 0.3)), INK, 1.4 * u)
    elif mouth == 'firm':
        polyline(img, cam, H_([(mx - 3, my), (mx + 3, my - 0.4)]), INK, 1.5 * u)
    else:
        polyline(img, cam, H_([(mx - 2.4, my), (mx + 2.4, my + 0.2)]), INK, 1.3 * u)
    # front arm
    if pose == 'idle':
        _arm(img, R, shoulderR, 0.10 + 0.03 * math.sin(t * 2 + 1), 0.05, 17, 16, 8.5, SHIRT)
    elif pose == 'clipboard':
        h = _arm(img, R, shoulderR, 0.35, 1.25, 17, 15, 8.5, SHIRT)
        cb = [(h[0] - 9, h[1] - 16), (h[0] + 7, h[1] - 18), (h[0] + 9, h[1] + 6), (h[0] - 7, h[1] + 8)]
        poly(img, cam, R.ws(cb), WOOD, INK, o)
        poly(img, cam, R.ws([(p[0] * 0.8 + h[0] * 0.2, p[1] * 0.8 + h[1] * 0.2 - 1) for p in cb]), CREAM)
        for k in range(3):
            line(img, cam, R.w(h[0] - 5, h[1] - 10 + k * 5), R.w(h[0] + 4, h[1] - 11 + k * 5), STEEL, 1.0 * u)
        circle(img, cam, R.w(h[0] + 2, h[1] + 2), 4.6 * u, SKIN, INK, o)
    elif pose == 'crossed':
        limb(img, cam, R.w(-15, -73 + br), R.w(-17, -57 + br), SHIRT, 8.5 * u, o)
        limb(img, cam, R.w(15, -73 + br), R.w(17, -57 + br), SHIRT, 8.5 * u, o)
        limb(img, cam, R.w(-17, -57 + br), R.w(12, -61 + br), SHIRT, 8.2 * u, o)
        limb(img, cam, R.w(17, -55 + br), R.w(-12, -55 + br), SHIRT, 8.2 * u, o)
        circle(img, cam, R.w(13, -61 + br), 4.2 * u, SKIN, INK, o)
        circle(img, cam, R.w(-13, -55 + br), 4.2 * u, SKIN, INK, o)
    elif pose == 'down':
        _arm(img, R, shoulderR, 0.04, 0.0, 17, 16, 8.5, SHIRT)
    elif pose in ('sit', 'floor'):
        _arm(img, R, shoulderR, 0.45, 0.85, 17, 15, 8.5, SHIRT)
    elif pose == 'paint':
        _arm(img, R, shoulderR, 1.25 + stroke + tx_ * 0.05, 0.25, 17, 16, 8.5, SHIRT)
    elif pose == 'reach':
        _arm(img, R, shoulderR, 1.45, 0.05, 17, 17, 8.5, SHIRT)
    elif pose == 'brush':
        _arm(img, R, shoulderR, 0.6, 1.4, 17, 15, 8.5, SHIRT)


def boss(img, cam, x, y, u, t, pose='stand', face=-1, fury=0.0, mouth='closed', open_amt=0.0,
         crouch=0.0, lean=0.0, look=0.0, sweat=0.0, shake=0.0, blink_seed=3, hat='bowler'):
    R = Rig(cam, x + shake * math.sin(t * 61) * u * 1.2, y, u, face)
    o = OW * u / 6
    cy0 = crouch * 26
    br = math.sin(t * 2.0) * 0.8
    L = lean * 10  # forward lean shift of upper body
    skin = lerpc(SKIN, hexc('#d9875a'), fury)
    # legs
    for sx in (-1, 1):
        limb(img, cam, R.w(sx * 11, -30 + cy0), R.w(sx * 12, -5), BROWN_D, 15 * u, o)
        ellipse(img, cam, *R.w(sx * 12 + 4, -3), 11 * u, 5.5 * u, HAT, 0, INK, o)
    # back arm
    shL = (-25 + L * 0.8, -70 + cy0 + br); shR = (25 + L * 0.8, -70 + cy0 + br)
    if pose == 'stand': _arm(img, R, shL, -0.2, -0.1, 20, 18, 12, BROWN)
    elif pose == 'shout': _arm(img, R, shL, -2.55 + 0.15 * math.sin(t * 13), -0.4, 20, 18, 12, BROWN)
    elif pose == 'crossed': pass
    elif pose == 'point': _arm(img, R, shL, -0.3, -0.2, 20, 18, 12, BROWN)
    elif pose == 'lean': _arm(img, R, shL, -0.35, -0.6, 20, 18, 12, BROWN)
    # body
    poly(img, cam, R.ws(ellipse_pts(L * 0.6, -52 + cy0 + br * 0.5, 31, 31)), BROWN, INK, o)
    poly(img, cam, R.ws(ellipse_pts(L * 0.6 + 6, -50 + cy0 + br * 0.5, 15, 25)), MUSTARD, INK, o * 0.8)
    for k in range(3):
        circle(img, cam, R.w(L * 0.6 + 7, -64 + k * 10 + cy0 + br * 0.5), 1.8 * u, INK)
    polyline(img, cam, R.ws([(L * 0.6 + 7, -50 + cy0), (L * 0.6 + 16, -44 + cy0), (L * 0.6 + 20, -50 + cy0)]), GOLD, 1.4 * u)
    # head
    hx, hy = L, -96 + cy0 + br * 0.7
    poly(img, cam, R.ws(ellipse_pts(hx, hy, 17, 17)), skin, INK, o)
    poly(img, cam, R.ws(ellipse_pts(hx - 11, hy + 1, 3.5, 4.5)), lerpc(SKIN_D, skin, 0.3), INK, o * 0.7)
    # eyes / brows
    period = 2.7 + (blink_seed % 4) * 0.4
    blink = ((t + blink_seed) % period) < 0.12
    for k, dx in enumerate((3 + look, 11 + look)):
        ex, ey = hx + dx, hy - 2
        if blink or (mouth == 'grin' and k == 0 and False):
            polyline(img, cam, R.ws([(ex - 2, ey), (ex + 2, ey)]), INK, 1.5 * u)
        else:
            poly(img, cam, R.ws(ellipse_pts(ex, ey, 1.7 + fury * 0.4, 1.9 + fury * 0.6)), INK)
        bt = fury * 3.2 - (1.5 if mouth == 'grin' else 0)
        a = (ex - 3.2, ey - 5 - (bt if k == 0 else -bt * 0.3) + (1 if k == 0 else 0) * 0)
        b = (ex + 3.2, ey - 5 - (-bt * 0.3 if k == 0 else bt))
        if k == 0: a, b = (ex - 3.2, ey - 6), (ex + 3.2, ey - 5 + bt)
        else: a, b = (ex - 3.2, ey - 5 + bt), (ex + 3.2, ey - 6)
        polyline(img, cam, R.ws([a, b]), hexc('#9a948c'), 3.4 * u)
    # nose
    poly(img, cam, R.ws(ellipse_pts(hx + 14, hy + 3, 4.6, 4.0)), lerpc(SKIN_D, skin, 0.2), INK, o * 0.7)
    # mouth
    mx, my = hx + 9, hy + 11
    if mouth == 'shout':
        oa = 0.55 + 0.45 * open_amt
        poly(img, cam, R.ws(ellipse_pts(mx, my + 2, 7.5, 7.5 * oa)), hexc('#3a1f1a'), INK, o * 0.7)
        poly(img, cam, R.ws(ellipse_pts(mx, my + 2 + 4 * oa, 4.5, 2.4 * oa)), hexc('#c77f78'))
    elif mouth == 'grin':
        poly(img, cam, R.ws(ellipse_pts(mx, my, 8, 4.5, 0, 14, 0, math.pi)), CREAM, INK, o * 0.7)
    else:
        polyline(img, cam, R.ws([(mx - 4, my + 1), (mx + 4, my + 1 - fury * 1.5)]), INK, 1.4 * u)
    # mustache
    flap = math.sin(t * 22) * 2 * open_amt
    for sx in (-1, 1):
        m = [(hx + 10, hy + 6), (hx + 10 + sx * 7, hy + 4 - flap), (hx + 10 + sx * 14, hy + 7 - flap * 1.4),
             (hx + 10 + sx * 17, hy + 4 - flap * 1.6), (hx + 10 + sx * 15, hy + 10 - flap), (hx + 10 + sx * 6, hy + 10)]
        poly(img, cam, R.ws(m), GRAY_M, INK, o * 0.8)
    # hat
    hb = hy - 13
    if hat == 'bowler':
        poly(img, cam, R.ws(ellipse_pts(hx, hb, 23, 4.2)), HAT, INK, o)
        poly(img, cam, R.ws(ellipse_pts(hx, hb - 1, 14, 13, 0, 18, math.pi, 2 * math.pi)), HAT, INK, o)
        line(img, cam, R.w(hx - 13.5, hb - 3), R.w(hx + 13.5, hb - 3), hexc('#4a3f3a'), 2.6 * u)
    elif hat == 'crown':
        poly(img, cam, R.ws(ellipse_pts(hx, hb + 2, 16.5, 12, 0, 18, math.pi, 2 * math.pi)), hexc('#9aa0a8'), INK, o)
        cr = [(hx - 15, hb + 2), (hx - 15, hb - 12), (hx - 9, hb - 5), (hx - 3, hb - 16), (hx + 3, hb - 5), (hx + 9, hb - 16), (hx + 15, hb - 5), (hx + 15, hb + 2)]
        poly(img, cam, R.ws(cr), GOLD, INK, o)
        line(img, cam, R.w(hx - 15, hb - 1), R.w(hx + 15, hb - 1), GOLD_D, 2.6 * u)
        for px_ in (-9, 0, 9):
            circle(img, cam, R.w(hx + px_, hb - 1), 1.6 * u, hexc('#5fa8d3'), INK, o * 0.5)
    # front arm
    if pose == 'stand': _arm(img, R, shR, 0.15, 0.1, 20, 18, 12, BROWN)
    elif pose == 'shout': _arm(img, R, shR, 2.5 + 0.15 * math.sin(t * 13 + 1), 0.4, 20, 18, 12, BROWN)
    elif pose == 'point': _arm(img, R, shR, 0.55, 0.5, 20, 19, 12, BROWN)
    elif pose == 'lean': _arm(img, R, shR, 0.6, 0.6, 20, 17, 12, BROWN)
    elif pose == 'crossed':
        yy = -58 + cy0 + br
        limb(img, cam, R.w(-26 + L, yy - 6), R.w(22 + L, yy - 2), BROWN, 12 * u, o)
        limb(img, cam, R.w(26 + L, yy - 4), R.w(-20 + L, yy + 4), BROWN, 12 * u, o)
        circle(img, cam, R.w(23 + L, yy - 2), 5.5 * u, SKIN, INK, o)
        circle(img, cam, R.w(-21 + L, yy + 4), 5.5 * u, SKIN, INK, o)
    # fury steam
    if fury > 0.05:
        for k in range(6):
            ph = (t * 1.6 + k / 6) % 1
            sx = (-1 if k % 2 else 1)
            px = hx + sx * (14 + ph * 16 + math.sin(ph * 9 + k) * 3)
            py = hy - 8 - ph * 34
            circle(img, cam, R.w(px, py), (3 + ph * 7) * u * fury, lerpc(hexc('#ffffff'), hexc('#d8d2c8'), ph), INK, o * 0.5 * (1 - ph))
    if sweat > 0:
        for k in range(3):
            ph = (t * 0.9 + k * 0.37) % 1
            px = hx + (-14, 17, 6)[k]; py = hy - 6 + ph * 18
            poly(img, cam, R.ws([(px, py - 4), (px + 2.2, py + 1), (px, py + 3), (px - 2.2, py + 1)]), hexc('#bfe3f2'), INK, o * 0.5)


def perfeito(img, cam, x, y, r, t, look=(0, 0), mood='smirk', alpha=1.0):
    """The inner enemy: red flame-blob with eyes. r=radius px."""
    if r < 2: return
    n = 30
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        rr = r * (1 + 0.08 * math.sin(3 * a + t * 5) + 0.05 * math.sin(5 * a - t * 7.3))
        up = max(0.0, -math.sin(a)) ** 6
        rr *= 1 + 0.55 * up
        ax = a + up * 0.25 * math.sin(t * 6)
        pts.append((x + rr * math.cos(ax), y + rr * math.sin(ax) * (1 + 0.1 * up)))
    def glow(L, sh):
        c = sh(cam); circle(L, c, (x, y), r * 1.7, RED)
    pc = cam.p(x, y); rp = cam.s(r * 1.9)
    alpha_draw(img, glow, 0.16 * alpha, (pc[0] - rp, pc[1] - rp, pc[0] + rp, pc[1] + rp))
    poly(img, cam, pts, RED, INK, max(2.0, r * 0.07))
    poly(img, cam, ellipse_pts(x - r * 0.25, y + r * 0.35, r * 0.45, r * 0.28), hexc('#c41d25'))
    lx, ly = look
    for sx in (-1, 1):
        ex, ey = x + sx * r * 0.33, y - r * 0.05
        poly(img, cam, ellipse_pts(ex, ey, r * 0.2, r * 0.25), CREAM, INK, max(1.5, r * 0.04))
        circle(img, cam, (ex + lx * r * 0.08, ey + ly * r * 0.08 + r * 0.04), r * 0.09, INK)
        # angry brow
        polyline(img, cam, [(ex - sx * r * 0.24, ey - r * 0.36), (ex + sx * r * 0.2, ey - r * 0.22)], INK, max(2, r * 0.07))
    if mood == 'smirk':
        polyline(img, cam, ellipse_pts(x + r * 0.08, y + r * 0.28, r * 0.24, r * 0.12, 0.15, 10, 0.2, math.pi - 0.4), INK, max(2, r * 0.06))
    else:  # grin wide
        poly(img, cam, ellipse_pts(x, y + r * 0.3, r * 0.34, r * 0.18, 0, 14, 0, math.pi), INK)


# ---------------- trains ----------------
def wheel(img, cam, cx, cy, r, ang, col=hexc('#2c2a2a'), rim=BRASS):
    circle(img, cam, (cx, cy), r, col, INK, r * 0.14)
    for k in range(6):
        a = ang + k * math.pi / 3
        line(img, cam, (cx, cy), (cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85), rim, r * 0.12)
    circle(img, cam, (cx, cy), r * 0.22, rim, INK, r * 0.06)


def steam_train(img, cam, x, y, s, t, dist, bounce=0.0, cars=2, smoke=True):
    """x = front of loco, y = rail top. s = scale (1 => loco ~ 360px). dist = travelled px (for wheels)."""
    o = 3.2 * s
    by = y - bounce
    # cars behind
    cx = x - 380 * s
    for k in range(cars):
        x1 = cx - 12 * s; x0 = x1 - 300 * s
        rrect(img, cam, x0, by - 150 * s, x1, by - 40 * s, 14 * s, GREEN, INK, o)
        rect(img, cam, x0 - 6 * s, by - 162 * s, x1 + 6 * s, by - 146 * s, GREEN_D, INK, o)
        for j in range(4):
            wx = x0 + 22 * s + j * 68 * s
            rrect(img, cam, wx, by - 128 * s, wx + 46 * s, by - 88 * s, 6 * s, WIN, INK, o * 0.7)
        line(img, cam, (x0, by - 62 * s), (x1, by - 62 * s), BRASS, 4 * s)
        for wx in (x0 + 50 * s, x1 - 50 * s):
            wheel(img, cam, wx, y - 22 * s - bounce * 0.3, 22 * s, dist / (22 * s))
        line(img, cam, (x1, by - 70 * s), (x1 + 12 * s, by - 70 * s), INK, 6 * s)
        cx = x0
    # loco
    x0 = x - 360 * s
    # cab
    rrect(img, cam, x0, by - 200 * s, x0 + 120 * s, by - 50 * s, 10 * s, GREEN, INK, o)
    rect(img, cam, x0 - 10 * s, by - 214 * s, x0 + 132 * s, by - 196 * s, GREEN_D, INK, o)
    rrect(img, cam, x0 + 24 * s, by - 180 * s, x0 + 96 * s, by - 132 * s, 8 * s, WIN, INK, o * 0.8)
    # boiler
    rrect(img, cam, x0 + 110 * s, by - 160 * s, x - 30 * s, by - 62 * s, 46 * s, GREEN, INK, o)
    for k in range(3):
        bx = x0 + 160 * s + k * 55 * s
        line(img, cam, (bx, by - 158 * s), (bx, by - 64 * s), BRASS, 4 * s)
    # dome & stack
    poly(img, cam, ellipse_pts(x0 + 220 * s, by - 160 * s, 24 * s, 20 * s, 0, 16, math.pi, 2 * math.pi), BRASS, INK, o)
    sx = x - 80 * s
    poly(img, cam, [(sx - 14 * s, by - 158 * s), (sx - 24 * s, by - 226 * s), (sx + 24 * s, by - 226 * s), (sx + 14 * s, by - 158 * s)], hexc('#2c2a2a'), INK, o)
    rect(img, cam, sx - 28 * s, by - 236 * s, sx + 28 * s, by - 222 * s, hexc('#2c2a2a'), INK, o)
    # lamp
    rrect(img, cam, x - 50 * s, by - 150 * s, x - 22 * s, by - 120 * s, 6 * s, BRASS, INK, o * 0.8)
    circle(img, cam, (x - 30 * s, by - 135 * s), 8 * s, hexc('#fff6cc'))
    # frame + cowcatcher
    rect(img, cam, x0, by - 64 * s, x - 20 * s, by - 44 * s, hexc('#2c2a2a'), INK, o)
    poly(img, cam, [(x - 30 * s, by - 64 * s), (x + 14 * s, by - 10 * s), (x - 30 * s, by - 10 * s)], BRASS, INK, o)
    # wheels + rod
    ang = dist / (34 * s)
    ws_ = [x0 + 170 * s, x0 + 245 * s, x0 + 320 * s]
    for wx in ws_:
        wheel(img, cam, wx, y - 34 * s - bounce * 0.3, 34 * s, ang)
    wheel(img, cam, x0 + 60 * s, y - 24 * s - bounce * 0.3, 24 * s, dist / (24 * s))
    rx = math.cos(ang) * 16 * s; ry = math.sin(ang) * 16 * s
    line(img, cam, (ws_[0] + rx, y - 34 * s + ry - bounce * 0.3), (ws_[2] + rx, y - 34 * s + ry - bounce * 0.3), STEEL_L, 7 * s)
    return (sx, by - 236 * s)  # stack top


def puff(img, cam, x, y, r, col=hexc('#f4efe6'), shade=hexc('#d9d2c6')):
    circle(img, cam, (x, y), r, shade, INK, max(1.5, r * 0.06))
    circle(img, cam, (x - r * 0.18, y - r * 0.18), r * 0.78, col)


def smoke_trail(img, cam, stack, t, speed_px, s=1.0, rate=7, life=1.6, wind=-1.0, seed=0):
    """puffs emitted at stack; they drift backwards (world) and up"""
    sx, sy = stack
    n = int(life * rate) + 1
    base = math.floor(t * rate)
    items = []
    for k in range(n):
        idx = base - k
        age = t - idx / rate
        if age < 0 or age > life: continue
        q = age / life
        px = sx + wind * speed_px * age * 0.55 - 30 * s * q + math.sin(idx * 1.7 + seed) * 10 * s
        py = sy - (age * 110 + 20) * s * (1 - 0.35 * q)
        r = (16 + 46 * q) * s * (0.85 + 0.3 * ((idx * 7919) % 13) / 13)
        items.append((q, px, py, r))
    for q, px, py, r in sorted(items, key=lambda a: -a[0]):
        def fn(L, sh, px=px, py=py, r=r):
            puff(L, sh(cam), px, py, r)
        pc = cam.p(px, py); rr = cam.s(r) * 1.3 + 4
        alpha_draw(img, fn, 1.0 - q ** 1.5 * 0.9, (pc[0] - rr, pc[1] - rr, pc[0] + rr, pc[1] + rr))


def streamliner(img, cam, x, y, s, t, cars=2, glint=0.0):
    o = 3.2 * s
    # nose car
    x1 = x; x0 = x - 420 * s
    nose = [(x0, y - 170 * s), (x1 - 150 * s, y - 170 * s)]
    nose += ellipse_pts(x1 - 150 * s, y - 40 * s, 150 * s, 130 * s, 0, 16, -math.pi / 2, 0)
    nose += [(x1, y - 34 * s), (x0, y - 34 * s)]
    poly(img, cam, nose, SILVER, INK, o)
    line(img, cam, (x0, y - 80 * s), (x1 - 8 * s, y - 80 * s), NAVY, 14 * s)
    poly(img, cam, [(x1 - 160 * s, y - 158 * s), (x1 - 70 * s, y - 135 * s), (x1 - 60 * s, y - 112 * s), (x1 - 160 * s, y - 112 * s)], hexc('#29324a'), INK, o * 0.7)
    for j in range(3):
        wx = x0 + 30 * s + j * 72 * s
        rrect(img, cam, wx, y - 145 * s, wx + 52 * s, y - 108 * s, 8 * s, WIN, INK, o * 0.6)
    rect(img, cam, x0, y - 40 * s, x1 - 10 * s, y - 14 * s, SILVER_D, INK, o)
    cx = x0
    for k in range(cars):
        x1c = cx - 10 * s; x0c = x1c - 360 * s
        rrect(img, cam, x0c, y - 170 * s, x1c, y - 34 * s, 24 * s, SILVER, INK, o)
        line(img, cam, (x0c + 4 * s, y - 80 * s), (x1c - 4 * s, y - 80 * s), NAVY, 14 * s)
        for j in range(5):
            wx = x0c + 22 * s + j * 68 * s
            rrect(img, cam, wx, y - 145 * s, wx + 48 * s, y - 108 * s, 8 * s, WIN, INK, o * 0.6)
        rect(img, cam, x0c + 6 * s, y - 40 * s, x1c - 6 * s, y - 14 * s, SILVER_D, INK, o)
        cx = x0c
    if glint > 0:
        gx = x0 + (x - x0) * glint
        line(img, cam, (gx, y - 165 * s), (gx - 30 * s, y - 40 * s), hexc('#ffffff'), 10 * s)
    return cx  # rear x


# ---------------- rails ----------------
def rail_side_big(img, cam, y, x0, x1, gap, gx=540, heat=0.0, bump=0.0, tremble=0.0, t=0.0, plate=True, col=None):
    """big side-profile rail with a joint at gx. y = rail head top."""
    sc = col or lerpc(STEEL, hexc('#b07a5a'), heat * 0.45)
    hl = lerpc(STEEL_L, hexc('#ffd7a8'), heat * 0.6)
    dk = lerpc(STEEL_D, hexc('#6a4636'), heat * 0.4)
    hh, wh, fh = 64, 70, 30
    def bumpy(xa, xb, yy):
        pts = []
        for i in range(25):
            xx = xa + (xb - xa) * i / 24
            d = (xx - gx) / 260
            pts.append((xx, yy - bump * math.exp(-d * d) + tremble * math.sin(t * 70 + xx * 0.05)))
        return pts
    for (xa, xb) in ((x0, gx - gap / 2), (gx + gap / 2, x1)):
        if xb - xa < 1: continue
        top = bumpy(xa, xb, y); bot = bumpy(xa, xb, y + hh)
        poly(img, cam, top + bot[::-1], sc, INK, 4)
        polyline(img, cam, [(p[0], p[1] + 8) for p in top], hl, 7)
        tw = bumpy(xa, xb, y + hh); bw = bumpy(xa, xb, y + hh + wh)
        poly(img, cam, [(p[0], p[1]) for p in tw] + [(p[0], p[1]) for p in bw[::-1]], dk, INK, 4)
        tf = bumpy(xa, xb, y + hh + wh); bf = bumpy(xa, xb, y + hh + wh + fh)
        poly(img, cam, tf + bf[::-1], sc, INK, 4)
    if plate:
        px0, px1 = gx - 150, gx + 150
        pb = bump * 0.85
        rrect(img, cam, px0, y + hh + 10 - pb, px1, y + hh + wh - 8 - pb, 10, lerpc(dk, sc, 0.5), INK, 4)
        for bx in (gx - 110, gx - 50, gx + 50, gx + 110):
            poly(img, cam, ellipse_pts(bx, y + hh + wh / 2 - pb, 13, 13, math.pi / 6, 6), hl, INK, 3)
            circle(img, cam, (bx, y + hh + wh / 2 - pb), 4, dk)


def thermometer(img, cam, x, y0, y1, level, t, scale=1.0, cracked=0.0):
    """vertical; level 0..1"""
    o = 4 * scale
    w = 46 * scale
    rrect(img, cam, x - w / 2, y0, x + w / 2, y1, w / 2, hexc('#f7f2ea'), INK, o)
    circle(img, cam, (x, y1 + 30 * scale), 46 * scale, hexc('#f7f2ea'), INK, o)
    circle(img, cam, (x, y1 + 30 * scale), 34 * scale, RED)
    top = lerp(y1 - 10 * scale, y0 + 26 * scale, clamp(level))
    top += math.sin(t * 9) * 2 * scale * (level > 0.9)
    rrect(img, cam, x - 11 * scale, top, x + 11 * scale, y1 + 20 * scale, 11 * scale, RED)
    for k in range(9):
        ty = lerp(y1 - 10 * scale, y0 + 26 * scale, k / 8)
        line(img, cam, (x + w / 2 + 4 * scale, ty), (x + w / 2 + (22 if k % 2 == 0 else 13) * scale, ty), INK, 3.5 * scale)
    line(img, cam, (x - 8 * scale, y0 + 30 * scale), (x - 8 * scale, y1 - 30 * scale), hexc('#ffffff'), 5 * scale)
    if cracked > 0:
        cx, cy = x, y0 + 10 * scale
        for a in (-0.9, -0.3, 0.4, 1.1):
            polyline(img, cam, [(cx, cy), (cx + math.sin(a) * 30 * scale * cracked, cy + math.cos(a) * 20 * scale * cracked)], INK, 3 * scale)


def coin(img, cam, x, y, r, t, rot=0.0, edge=1.0):
    """edge: 1 = face-on, ~0.15 = edge-on (squashed)"""
    rx = max(r * edge, r * 0.12)
    poly(img, cam, ellipse_pts(x, y, rx, r, rot), GOLD_D, INK, 3)
    poly(img, cam, ellipse_pts(x - rx * 0.06, y - r * 0.04, rx * 0.8, r * 0.8, rot), GOLD)
    if edge > 0.5:
        poly(img, cam, ellipse_pts(x - rx * 0.06, y - r * 0.04, rx * 0.5, r * 0.5, rot), GOLD_D)
        polyline(img, cam, ellipse_pts(x - rx * 0.06, y - r * 0.04, rx * 0.5, r * 0.5, rot, 16, 3.6, 5.4), hexc('#fff0b8'), 4)


def sparkle(img, cam, x, y, r, col=hexc('#fff7d6')):
    if r < 1: return
    poly(img, cam, [(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
                    (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], col)


def bird(img, cam, x, y, s, t, ph=0):
    f = math.sin(t * 9 + ph)
    polyline(img, cam, [(x - 14 * s, y - 6 * s * f), (x - 5 * s, y + 2 * s), (x, y), (x + 5 * s, y + 2 * s), (x + 14 * s, y - 6 * s * f)], INK, 3 * s)


def cloud(img, cam, x, y, s, col=hexc('#fbf3e4')):
    for dx, dy, r in ((-60, 10, 42), (-10, -12, 58), (50, 6, 46), (95, 18, 30), (-100, 22, 28)):
        circle(img, cam, (x + dx * s, y + dy * s), r * s, col)
    rect(img, cam, x - 112 * s, y + 18 * s, x + 118 * s, y + 48 * s, col)
