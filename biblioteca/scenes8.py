"""OS POTES – sets, props and scenes."""
import math
import numpy as np, cv2
import chars
from gfx import *
from chars import *
from scenes3a import cam3, rnd, gray_down, tint, text_left, person, arms, rays, room, PAPER, CHECK, HERO_C

KID = HERO_C
DAD = (hexc('#6b7280'), hexc('#555c68'))
ZE_C = (hexc('#8a6a4f'), hexc('#6f543e'))
BAKER = (hexc('#e8dcc4'), hexc('#cbbd9f'))
LADY = (hexc('#c96f9a'), hexc('#a8557c'))
GLASS = hexc('#cfeaf5')
LID = hexc('#c9a24a'); LID_D = hexc('#a07d2e')
GLOWS = [hexc(c) for c in ('#ffd36b', '#ff9fb2', '#9fd8ff', '#b9f28a', '#e0b0ff', '#ffb36b')]
WARM = hexc('#ffcf7a')
NIGHTWALL = hexc('#2f3a5c')

# ---------------- props ----------------
_SPR = None
def soft(img, cam, c, r, col, a):
    global _SPR
    if a <= 0.003: return
    if _SPR is None:
        yy, xx = np.mgrid[-128:128, -128:128] / 128.0
        _SPR = np.clip(np.exp(-(xx ** 2 + yy ** 2) * 3.2) - 0.02, 0, 1).astype(np.float32)
    cx, cy = cam.p(*c); R_ = int(cam.s(r))
    if R_ < 2: return
    x0, y0, x1, y1 = int(cx - R_), int(cy - R_), int(cx + R_), int(cy + R_)
    m = cv2.resize(_SPR, (x1 - x0, y1 - y0))
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(img.shape[1], x1), min(img.shape[0], y1)
    if X1 <= X0 or Y1 <= Y0: return
    m = m[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * a
    roi = img[Y0:Y1, X0:X1].astype(np.float32)
    img[Y0:Y1, X0:X1] = (roi * (1 - m) + np.array(col, np.float32) * m).astype(np.uint8)

def heart_pts(cx, cy, s, n=28):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        x = 16 * math.sin(a) ** 3
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((cx + x * s / 16, cy + y * s / 16))
    return pts

def heart(img, cam, cx, cy, s, col, ow=5):
    poly(img, cam, heart_pts(cx, cy, s), col, INK, ow)

def jar(img, cam, x, y, s, t=0.0, glow=0.0, col=GLOWS[0], lid=1.0, label=None, rot=0.0, content='heart', pivot=None, prot=0.0, alpha_glass=0.5, ow=6, lid_off=None):
    """jar with bottom-center at (x,y); s=scale (1 => 160x200). lid: 1 closed, 0 lifted off. rot: own tilt. pivot/prot: extra rotation about a world point."""
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py):
        dx, dy = px * s, py * s
        X, Y = x + dx * ca - dy * sa, y + dx * sa + dy * ca
        if pivot is not None and prot:
            c2, s2 = math.cos(prot), math.sin(prot)
            X, Y = pivot[0] + (X - pivot[0]) * c2 - (Y - pivot[1]) * s2, pivot[1] + (X - pivot[0]) * s2 + (Y - pivot[1]) * c2
        return (X, Y)
    TT = lambda pts: [T(*p) for p in pts]
    body = rrect_pts(-80, -200, 80, 0, 34)
    # glow inside
    if glow > 0:
        soft(img, cam, T(0, -100), 190 * s, lerpc(col, CREAM, 0.3), 0.85 * glow)
    def gl(L, sh): poly(L, sh(cam), TT(body), GLASS)
    alpha_draw(img, gl, alpha_glass)
    if glow > 0:
        pulse = 1 + 0.06 * math.sin(t * 5)
        if content == 'heart':
            poly(img, cam, TT(heart_pts(0, -98, 46 * glow * pulse)), col, INK, max(2, ow * 0.7))
        else:
            poly(img, cam, TT(ellipse_pts(0, -100, 52 * glow * pulse, 40 * glow * pulse)), col, INK, max(2, ow * 0.7))
            poly(img, cam, TT([(-14, -66), (6, -68), (-22, -44)]), col, INK, max(2, ow * 0.7))
            for k in range(3):
                poly(img, cam, TT(ellipse_pts(-24 + k * 24, -100, 6, 6)), INK)
    polyline(img, cam, TT(body), INK, ow * cam.z, True)
    polyline(img, cam, TT([(-52, -170), (-56, -60)]), CREAM, 9 * s * cam.z)
    polyline(img, cam, TT([(-38, -176), (-40, -150)]), CREAM, 6 * s * cam.z)
    # neck rim
    poly(img, cam, TT(rrect_pts(-66, -218, 66, -196, 8)), lerpc(GLASS, INK, 0.15), INK, ow)
    # lid
    if lid is None:
        lx_ = ly = lr = 0
    elif lid_off is None:
        lx_, ly = 0.0, -(1 - lid) * 120; lr = (1 - lid) * 0.35
    else:
        lx_, ly, lr = lid_off
    if lid is not None:
        def LT(px, py): return (lx_ + px * math.cos(lr) - py * math.sin(lr), px * math.sin(lr) + py * math.cos(lr) - 230 + ly)
        poly(img, cam, TT([LT(*p) for p in [(-74, -16), (74, -16), (74, 16), (-74, 16)]]), LID, INK, ow)
        for k in range(5):
            a = -60 + k * 30
            polyline(img, cam, TT([LT(a, -8), LT(a, 8)]), LID_D, 4 * s * cam.z)
    if label:
        poly(img, cam, TT(rrect_pts(-62, -66, 62, -22, 8)), PAPER, INK, max(2, ow * 0.6))
        c = T(0, -44)
        sz = int(max(10, 26 * s * cam.z * (1.0 if len(label) < 9 else 8.5 / len(label) * 1.05)))
        text(img, label, *cam.p(*c), 'black', sz, INK, 0, rot=-(rot + prot))

def shards(img, cam, t, x0, x1, y, n=40, seed=0, k=1.0):
    for i in range(n):
        px = x0 + rnd(i, seed) * (x1 - x0); py = y - rnd(i, seed + 1) * 40
        a = rnd(i, seed + 2) * 6.28; r = 18 + 30 * rnd(i, seed + 3)
        pts = [(px + math.cos(a + j * 2.1) * r * (0.6 + 0.4 * rnd(i * 3 + j, seed + 4)), py + math.sin(a + j * 2.1) * r * 0.6) for j in range(3)]
        def g(L, sh, pts=pts): poly(L, sh(cam), pts, GLASS, INK, 3)
        poly(img, cam, pts, lerpc(GLASS, CREAM, 0.3), INK, 3)
        if rnd(i, seed + 5) < 0.3:
            sparkle(img, cam, px, py - 10, 10 * abs(math.sin(t * 4 + i)) * k, CREAM)

def zé(img, cam, x, y, u, t, face=1, look=0.0, mouth='smile', wink=False, arm=None):
    person(img, cam, x, y, u, t, cols=ZE_C, pose='none' if arm else 'idle', face=face, look=look, mouth=mouth, headband=False,
           age=1.0, beard=1.0, hunch=0.5, glasses=True, blink_seed=7, wind=0.0)
    R = Rig(cam, x, y, u, face)
    br = math.sin(t * 2.4) * 0.6
    # red apron
    poly(img, cam, R.ws([(-15, -70 + br), (15, -70 + br), (17, -26), (-17, -26)]), RED, INK, OW * u / 6)
    poly(img, cam, R.ws(rrect_pts(-8, -58 + br, 8, -46 + br, 2)), lerpc(RED, INK, 0.25))
    line(img, cam, R.w(-12, -70 + br), R.w(-6, -82 + br), RED, 2.6 * u)
    line(img, cam, R.w(12, -70 + br), R.w(6, -82 + br), RED, 2.6 * u)
    if wink:
        hc = R.w(3 + 4 + 5.5, -94 + br * 0.8 + 2.5 + 1)
        circle(img, cam, hc, 2.6 * u, SKIN)
        polyline(img, cam, [(hc[0] - 2.4 * u, hc[1]), (hc[0], hc[1] - 1.2 * u), (hc[0] + 2.4 * u, hc[1])], INK, 1.4 * u)
    # hat
    hc = R.w(3, -112 + br * 0.8)
    poly(img, cam, R.ws(rrect_pts(-12, -116 + br, 18, -106 + br, 3)), RED, INK, OW * u / 6)
    poly(img, cam, R.ws([(-12, -108 + br), (26, -108 + br), (26, -104 + br), (-12, -104 + br)]), lerpc(RED, INK, 0.3), INK, OW * u / 6)
    if arm is not None:
        return arms(img, cam, x, y, u, arm[0], arm[1], face)

def lady(img, cam, x, y, u, t, **kw):
    R = Rig(cam, x, y, u, kw.get('face', 1))
    circle(img, cam, R.w(-8, -112), 9 * u, hexc('#3b2a20'), INK, OW * u / 6)
    person(img, cam, x, y, u, t, cols=LADY, headband=False, **kw)
    poly(img, cam, R.ws([(-14, -98), (-13, -78), (-6, -80), (-8, -96)]), hexc('#3b2a20'), INK, OW * u / 6)

def baker(img, cam, x, y, u, t, **kw):
    person(img, cam, x, y, u, t, cols=BAKER, headband=False, beard=0.4, **kw)
    R = Rig(cam, x, y, u, kw.get('face', 1))
    br = math.sin(t * 2.4) * 0.6
    poly(img, cam, R.ws(rrect_pts(-11, -126 + br, 11, -106 + br, 6)), CREAM, INK, OW * u / 6)
    for k in range(3): circle(img, cam, R.w(-8 + k * 8, -126 + br), 6 * u, CREAM, INK, OW * u / 6)
    poly(img, cam, R.ws(rrect_pts(-11, -114 + br, 11, -106 + br, 2)), CREAM)

def dad(img, cam, x, y, u, t, **kw):
    kw.setdefault('glasses', True); kw.setdefault('beard', 0.25)
    person(img, cam, x, y, u, t, cols=DAD, headband=False, **kw)
    R = Rig(cam, x, y, u, kw.get('face', 1))
    br = math.sin(t * 2.4) * 0.6 * kw.get('breathe', 1)
    sy = kw.get('slump', 0) * 4
    poly(img, cam, R.ws([(-2, -80 + br + sy), (2, -80 + br + sy), (3, -60 + br + sy), (0, -56 + br + sy), (-3, -60 + br + sy)]), hexc('#7a2e3a'), INK, OW * u / 6 * 0.7)

def kid(img, cam, x, y, u, t, **kw):
    person(img, cam, x, y, u, t, cols=KID, headband=False, **kw)

def speech(img, cam, txt, x, y, s, size=46, col=CREAM, tail=None, fill=None):
    if s <= 0.02: return
    rgba = text_rgba(txt, 'black', size, INK, 0, INK, 640)
    h, w = rgba.shape[:2]
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    x0, y0, x1, y1 = x - w / 2 - 30, y - h / 2 - 22, x + w / 2 + 30, y + h / 2 + 22
    if tail:
        poly(img, c, [(x - 26, y1 - 6), (x + 18, y1 - 6), tail], col, INK, 5)
    rrect(img, c, x0, y0, x1, y1, 30, col, INK, 5)
    if tail: poly(img, c, [(x - 22, y1 - 9), (x + 14, y1 - 9), (lerp(x, tail[0], 0.85), lerp(y1, tail[1], 0.85))], col)
    blit_rgba(img, rgba, *c.p(x, y), cam.z * s)

def counter(img, cam, y0, y1=None, col=hexc('#9a6a44')):
    y1 = y1 or H + 60
    rect(img, cam, -60, y0, W + 60, y1, col, INK, 6)
    rect(img, cam, -60, y0, W + 60, y0 + 34, lerpc(col, CREAM, 0.25), INK, 6)
    for k in range(6):
        line(img, cam, (k * 200 + 40, y0 + 60), (k * 200 + 40, y1), lerpc(col, INK, 0.2), 4)

def shop_wall(img, cam, t, rows=4, y0=180, dy=300, blur=0, glow=0.8, seed=0):
    img[:] = hexc('#e9d9bd')
    for x in range(-40, W + 40, 90):
        rect(img, cam, x, -20, x + 40, H, hexc('#e2cfb0'))
    for r in range(rows):
        y = y0 + r * dy
        rect(img, cam, -40, y, W + 40, y + 26, WOOD, INK, 5)
        for k in range(6):
            jx = 70 + k * 190 + (r % 2) * 40
            i = r * 6 + k
            jar(img, cam, jx, y, 0.6 + 0.12 * rnd(i, seed), t + i, glow=glow * (0.6 + 0.4 * rnd(i, seed + 1)), col=GLOWS[i % 6],
                content='heart' if i % 3 else 'bubble', label=None, ow=4)
    if blur: cv2.GaussianBlur(img, (0, 0), blur, dst=img)

def living(img, cam, t, night=0.0, floor_y=1320):
    room(img, cam, t, night=night, floor_y=floor_y, poster=False, window=True)
    rect(img, cam, 760, 260, 960, 470, lerpc(hexc('#c9a24a'), NIGHTWALL, night * 0.6), INK, 5)
    rect(img, cam, 778, 278, 942, 452, lerpc(hexc('#9fd0e6'), NIGHTWALL, night * 0.7), INK, 3)
    kid(img, Cam(1, cam.ox, cam.oy), 830, 450, 1.3, 0, pose='idle', mouth='smile', blink_seed=9, breathe=0, wind=0)
    dad(img, Cam(1, cam.ox, cam.oy), 885, 450, 1.75, 0, pose='idle', mouth='smile', blink_seed=9, breathe=0, wind=0)

def sofa(img, cam, x, y, w=420, col=hexc('#5f8f8a')):
    rrect(img, cam, x - w / 2, y - 250, x + w / 2, y - 90, 40, lerpc(col, INK, 0.12), INK, 6)
    rrect(img, cam, x - w / 2 + 20, y - 130, x + w / 2 - 20, y - 40, 26, col, INK, 6)
    for sx in (-1, 1):
        rrect(img, cam, x + sx * w / 2 - 50, y - 180, x + sx * w / 2 + 50, y - 30, 30, col, INK, 6)
    rect(img, cam, x - w / 2 + 10, y - 40, x - w / 2 + 40, y, INK); rect(img, cam, x + w / 2 - 40, y - 40, x + w / 2 - 10, y, INK)

def estante(img, cam, x0, x1, yb, levels=4, dy=230, jars=None, bend=0.0, pivot=None, prot=0.0, t=0.0, crammed=0):
    """bookcase; jars: list of (level, x, glow, colidx, label)."""
    def P(px, py):
        if pivot is None or not prot: return (px, py)
        c, s = math.cos(prot), math.sin(prot)
        return (pivot[0] + (px - pivot[0]) * c - (py - pivot[1]) * s, pivot[1] + (px - pivot[0]) * s + (py - pivot[1]) * c)
    top = yb - levels * dy - 30
    poly(img, cam, [P(x0, top), P(x1, top), P(x1, yb), P(x0, yb)], hexc('#8a5e3c'), INK, 7)
    poly(img, cam, [P(x0 + 24, top + 24), P(x1 - 24, top + 24), P(x1 - 24, yb - 10), P(x0 + 24, yb - 10)], hexc('#6b4630'))
    for lv in range(levels + 1):
        y = yb - lv * dy
        pts = []
        for k in range(13):
            xx = x0 + (x1 - x0) * k / 12
            pts.append(P(xx, y + bend * (1 if lv else 0) * math.sin(math.pi * k / 12)))
        polyline(img, cam, pts, INK, 30 * cam.z); polyline(img, cam, pts, hexc('#a8754c'), 20 * cam.z)
    if jars:
        for i, (lv, jx, gl, ci, lab) in enumerate(jars):
            y = yb - lv * dy - 8 + bend * (1 if lv else 0) * math.sin(math.pi * (jx - x0) / (x1 - x0))
            jar(img, cam, jx, y, 0.62, t + i, glow=gl, col=GLOWS[ci % 6], label=lab, content='heart' if i % 3 else 'bubble', pivot=pivot, prot=prot, ow=4)

LABELS = ['orgulho', 'te amo', 'desculpa', 'saudade', 'obrigado', 'parabéns', 'me perdoa', 'confio', 'te admiro', 'senti falta']

def full_jars(x0, x1, levels, per=4, seed=0, n=None):
    out = []
    for lv in range(levels):
        for k in range(per):
            jx = x0 + 80 + (x1 - x0 - 160) * (k / max(1, per - 1))
            out.append((lv, jx, 0.6 + 0.4 * rnd(lv * 9 + k, seed), lv * per + k, LABELS[(lv * per + k) % len(LABELS)]))
    return out[:n] if n else out

def fly_bubble(img, cam, t, txt, a, b, t0, dur=0.7, size=44, col=CREAM):
    """speech bubble from a (mouth) shrinking into b (jar)."""
    q = seg(t, t0, t0 + dur)
    if q <= 0 or q >= 1: return
    x = lerp(a[0], b[0], ease_in(q)); y = lerp(a[1], b[1], ease_in(q)) - 80 * math.sin(math.pi * q)
    s = back_out(seg(q, 0, 0.25)) * lerp(1.0, 0.15, ease_in(seg(q, 0.45, 1)))
    speech(img, cam, txt, x, y, s, size, col)

# ---------------- scenes ----------------
def _jar_view(img, tl, D=None):
    cam = cam3(tl, 1, amp=1.0)
    shop_wall(img, cam, tl, rows=5, y0=120, dy=330, blur=9, glow=0.8)
    def d(L, s): rect(L, s(ID), 0, 0, W, H, hexc('#3a2b22'))
    alpha_draw(img, d, 0.25)
    counter(img, cam, 1500)
    # Zé's hand holding the jar (sleeve from right)
    bob = 8 * math.sin(tl * 2.2)
    limb(img, cam, (1180, 1160), (740, 960 + bob), SHIRT, 90, 7)
    poly(img, cam, [(1180, 1100), (1040, 1030 + bob), (1060, 1140), (1180, 1210)], RED, INK, 7)
    return cam, bob

def sc_jar(img, t, sh, ctx):
    D = ctx['D']; mode = sh['params'].get('mode', 'open'); ev = sh['events']
    tl = t - D if mode == 'end' else t
    cam, bob = _jar_view(img, tl)
    jx, jy = 540, 1260 + bob
    hq = seg(tl, ev.get('heart', 99), ev.get('heart', 99) + 0.6) if mode == 'open' else 0
    lq = seg(tl, ev.get('lid', 99), ev.get('lid', 99) + 0.35) if mode == 'close' else 0
    if mode == 'open': glow = ease_out(seg(tl, ev.get('heart', 99) + 0.45, ev.get('heart', 99) + 0.75))
    else: glow = 1.0 if mode == 'close' else 0.0
    lab = 'DEPOIS' if (mode == 'close' and tl >= ev.get('label', 99)) else None
    # lid travels from the counter (rest) to the jar mouth
    rest = (-150, 108 - bob / 2.6 + 230 + 18, -0.12)
    if lq <= 0: lo = rest
    else:
        e = ease_io(lq)
        lo = (lerp(rest[0], 0, e), lerp(rest[1], 0, e) - 120 * math.sin(math.pi * e), lerp(rest[2], 0, e) + 0.6 * math.sin(math.pi * e) * (1 - e))
    jar(img, cam, jx, jy, 2.6, tl, glow=glow, col=GLOWS[1], lid=1.0, lid_off=lo, label=lab, rot=0.03 * math.sin(tl * 1.7))
    circle(img, cam, (770, 960 + bob), 70, SKIN, INK, 7)
    for k in range(3):
        limb(img, cam, (730, 890 + k * 40 + bob), (670, 880 + k * 44 + bob), SKIN, 34, 6)
    if 0 < hq < 1:
        hx = lerp(860, 540, ease_io(hq)); hy = lerp(380, 1050, ease_in(hq)) - 160 * math.sin(math.pi * hq)
        soft(img, cam, (hx, hy), 220, lerpc(GLOWS[1], CREAM, 0.4), 0.8)
        heart(img, cam, hx, hy, 70, GLOWS[1], 6)
        for k in range(4):
            sparkle(img, cam, hx - 60 + 40 * k, hy + 60 - 20 * (k % 2), 16 * abs(math.sin(tl * 6 + k)), CREAM)
    if mode == 'close' and lab:
        k = tl - ev['label']
        if k < 0.3: rays(img, cam, 540, 1145 + bob, 160 + k * 300, 220 + k * 400, 10, CREAM, 7)
    if mode == 'close' and 0 < tl - ev.get('lid', 99) < 0.35:
        rays(img, cam, 540, 650 + bob, 120, 200, 8, CREAM, 6)

def _square_bg(img, cam, t):
    img[:] = vgrad(hexc('#9fd3ea'), hexc('#fbe6c4'))
    for k, (x, w, h, c) in enumerate(((-40, 260, 700, '#e8b48c'), (900, 260, 760, '#b5c9a0'))):
        rect(img, cam, x, 1250 - h, x + w, 1250, hexc(c), INK, 5)
        for r in range(4):
            for cc in range(2):
                rect(img, cam, x + 40 + cc * 110, 1250 - h + 60 + r * 150, x + 110 + cc * 110, 1250 - h + 150 + r * 150, hexc('#ffe9b0'), INK, 3)
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#d9c7a8'))
    for r in range(8):
        y = 1270 + r * r * 9 + r * 26
        for c in range(14):
            x = (c * 90 + (r % 2) * 45) - 40
            rrect(img, cam, x, y, x + 80, y + 18 + r * 4, 8, hexc('#cbb796'))

def _facade(img, cam, t, sw=0.0):
    x0, x1, yb = 180, 900, 1250
    rect(img, cam, x0, 330, x1, yb, hexc('#f4d6c6'), INK, 7)
    poly(img, cam, [(x0 - 30, 330), (x1 + 30, 330), (x1, 260), (x0, 260)], hexc('#9b5a46'), INK, 6)
    # sign
    a = 0.05 * math.sin(t * 2.2) + sw
    sx, sy = 540, 420
    pts = [(sx - 300, sy - 60), (sx + 300, sy - 60), (sx + 300, sy + 60), (sx - 300, sy + 60)]
    pts = [(sx + (px - sx) * math.cos(a) - (py - sy) * math.sin(a), sy + (px - sx) * math.sin(a) + (py - sy) * math.cos(a)) for px, py in pts]
    poly(img, cam, pts, hexc('#2f6f73'), INK, 6)
    text(img, 'LOJA DOS POTES', *cam.p(sx, sy), 'black', 64, CREAM, 0, rot=-a)
    # awning stripes
    for k in range(9):
        xa = x0 - 20 + k * (x1 - x0 + 40) / 9
        poly(img, cam, [(xa, 520), (xa + (x1 - x0 + 40) / 9, 520), (xa + (x1 - x0 + 40) / 9, 600), (xa, 600)], RED if k % 2 == 0 else CREAM, INK, 4)
    for k in range(9):
        xa = x0 - 20 + k * (x1 - x0 + 40) / 9 + (x1 - x0 + 40) / 18
        poly(img, cam, ellipse_pts(xa, 600, (x1 - x0 + 40) / 18, 30, 0, 12, 0, math.pi), RED if k % 2 == 0 else CREAM, INK, 4)
    # windows with jars
    for wx in (230, 640):
        rect(img, cam, wx, 680, wx + 210, 1000, hexc('#3d5a6b'), INK, 6)
        for r in range(2):
            line(img, cam, (wx, 840 + r * 150 - 150), (wx + 210, 840 + r * 150 - 150), WOOD, 10)
            for k in range(2):
                jar(img, cam, wx + 55 + k * 100, 835 + r * 150 - 150 + 150, 0.38, t + k + r, glow=0.9, col=GLOWS[(k + r * 2 + wx) % 6], ow=3)
    # door
    rect(img, cam, 455, 860, 625, yb, hexc('#6b4630'), INK, 6)
    rect(img, cam, 470, 880, 610, 1000, hexc('#ffe3a0'), INK, 4)
    circle(img, cam, (600, 1080), 10, LID, INK, 3)

def sc_square(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 2)
    _square_bg(img, cam, t)
    _facade(img, cam, t)
    # people walking out with jars
    for i in range(4):
        ph = (t * 0.22 + i / 4 + 0.1) % 1
        d = 1 if i % 2 else -1
        x = 540 + d * lerp(0, 620, ph)
        y = 1400 + 120 * (i % 2) + abs(math.sin(t * 7 + i)) * -8
        u = 3.6 + 0.4 * (i % 2)
        cols = [LADY, BAKER, DAD, KID][i]
        person(img, cam, x, y, u, t, cols=cols, pose='none', face=d, look=0.3, mouth='smile', headband=False, blink_seed=i, wind=0, age=0.6 if i == 2 else 0)
        h = arms(img, cam, x, y, u, (0.2, 0.3), (0.9, 1.3), d)[1]
        jar(img, cam, h[0], h[1] + 50, 0.42, t + i, glow=0.9, col=GLOWS[i + 1], ow=3)

def sc_ze(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 3); ev = sh['events']
    shop_wall(img, cam, t, rows=4, y0=170, dy=300, blur=4, glow=0.85)
    pop = back_out(seg(t, 0.05, 0.45), 1.6)
    zx, zy = 520, lerp(2300, 1720, pop)
    wave_ = math.sin(t * 9) * 0.35 * (t < 1.4)
    zé(img, cam, zx, zy, 9.0, t, face=1, look=0.2, mouth='smile', arm=((-0.15, -0.05), (2.6 + wave_, 0.3 + wave_)))
    counter(img, cam, 1330)
    for k in range(3):
        jar(img, cam, 180 + k * 360, 1330, 0.75, t + k, glow=0.9, col=GLOWS[k * 2], label=LABELS[k], ow=4)
    k = t - ev['age']
    if k > 0:
        rrect(img, cam, 600, 290, 1010, 470, 26, PAPER, INK, 6)
        text(img, 'IDADE:', *cam.p(805, 335), 'black', 46, INK, 0)
        if k < 1.0:
            n = int(rnd(int(k * 18), 4) * 900) + 30
            s = str(n)
        else:
            s = '???'
        text(img, s, *cam.p(805, 415), 'black', 76, RED, 0, scale=1.0 + 0.15 * (k >= 1.0) * (1 - seg(k, 1.0, 1.2)))
    if t < 0.9 and pop > 0.5:
        text(img, 'oi!', *cam.p(330, 520), 'bold_it', 70, CREAM, 8, INK, scale=back_out(seg(t, 0.35, 0.55)))

def sc_queue(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 4)
    _square_bg(img, cam, t)
    _facade(img, cam, t)
    for i in range(7):
        x = 1060 - i * 150 + (t * 120) % 150
        y = 1520
        cols = [LADY, BAKER, DAD, KID, ZE_C, LADY, DAD][i]
        bob = abs(math.sin(t * 6 + i)) * 8
        person(img, cam, x, y - bob, 3.9, t, cols=cols, pose='none', face=1, look=0.2, mouth='smile', headband=False, blink_seed=i, wind=0)
        h = arms(img, cam, x, y - bob, 3.9, (0.2, 0.3), (1.0, 1.2), 1)[1]
        jar(img, cam, h[0] + 10, h[1] + 52, 0.42, t + i, glow=0.9, col=GLOWS[i % 6], ow=3)
    for k in range(3):
        q = (t * 1.4 + k / 3) % 1
        text(img, '+1', *cam.p(560 + 120 * (k - 1), 820 - q * 160), 'black', 56, CREAM, 7, INK, alpha=math.sin(math.pi * q))

def sc_baker(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 5); ev = sh['events']
    img[:] = vgrad(hexc('#f6dfb8'), hexc('#efc993'))
    for k in range(4):
        rect(img, cam, -40, 260 + k * 200, W + 40, 280 + k * 200, WOOD, INK, 4)
        for j in range(6):
            poly(img, cam, ellipse_pts(90 + j * 180, 240 + k * 200, 70, 34), hexc('#d99b52'), INK, 4)
            line(img, cam, (60 + j * 180, 232 + k * 200), (100 + j * 180, 222 + k * 200), hexc('#f6dfb8'), 6)
    baker(img, cam, 420, 1700, 8.6, t, face=1, look=0.6, mouth='sad', pose='none', blink_seed=5, wind=0)
    jx, jy = 800, 1330
    h = arms(img, cam, 420, 1700, 8.6, (0.15, 0.1), (1.35, 0.5), 1)[1]
    counter(img, cam, 1330)
    lid = ease_in(seg(t, ev['lid'], ev['lid'] + 0.3))
    jar(img, cam, jx, jy, 1.25, t, glow=ease_out(seg(t, ev['in'], ev['in'] + 0.3)), col=GLOWS[2], lid=lid, label='desculpa' if t > ev['lid'] + 0.3 else None, content='bubble')
    mouth = Rig(cam, 420, 1700, 8.6, 1).w(12, -88)
    fly_bubble(img, cam, t, 'desculpa', (mouth[0] + 160, mouth[1] - 160), (jx, jy - 120), ev['say'], ev['in'] - ev['say'] + 0.1, 54)

def sc_neighbor(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 6); ev = sh['events']
    img[:] = vgrad(hexc('#b9dbe6'), hexc('#e8f2f2'))
    rect(img, cam, -60, -60, W + 60, H + 60, hexc('#e3b8a0'))
    for r in range(14):
        for c in range(9):
            rect(img, cam, c * 130 + (65 if r % 2 else 0) - 30, r * 140, c * 130 + (65 if r % 2 else 0) + 90, r * 140 + 60, hexc('#d6a88f'))
    rect(img, cam, 120, 300, 960, 1330, hexc('#7a5234'), INK, 10)
    rect(img, cam, 150, 330, 930, 1300, hexc('#fff0cf'), INK, 5)
    rect(img, cam, 640, 820, 860, 1080, hexc('#c9a24a'), INK, 5)
    rect(img, cam, 662, 842, 838, 1058, hexc('#9fd0e6'), INK, 3)
    person(img, Cam(1, cam.ox, cam.oy), 720, 1050, 1.8, 0, cols=KID, headband=False, pose='idle', mouth='smile', breathe=0, wind=0, blink_seed=9)
    lady(img, cam, 380, 1820, 8.0, t, face=1, look=0.8, mouth='sad', pose='none', blink_seed=4, wind=0)
    arms(img, cam, 380, 1820, 8.0, (0.1, 0.0), (1.2, 0.6), 1)
    rect(img, cam, 80, 1300, 1000, 1360, hexc('#8a5e3c'), INK, 7)
    jx, jy = 640, 1300
    lid = ease_in(seg(t, ev['lid'], ev['lid'] + 0.3))
    jar(img, cam, jx, jy, 1.1, t, glow=ease_out(seg(t, ev['in'], ev['in'] + 0.3)), col=GLOWS[1], lid=lid, label='saudade' if t > ev['lid'] + 0.3 else None)
    mouth = Rig(cam, 380, 1820, 8.0, 1).w(12, -88)
    fly_bubble(img, cam, t, 'senti sua falta', (mouth[0] + 200, mouth[1] - 200), (jx, jy - 110), ev['say'], ev['in'] - ev['say'] + 0.1, 48)
    for k in range(5):
        circle(img, cam, (980 + 30 * math.sin(k), 300 + k * 230), 70, hexc('#7fb36a'), INK, 4)

def sc_dadin(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 7)
    living(img, cam, t, night=0.55)
    rect(img, cam, 120, 640, 400, 1320, hexc('#1c1a28'), INK, 7)
    op = ease_out(seg(t, 0.0, 0.5))
    poly(img, cam, [(400, 640), (400 - 230 * op, 600), (400 - 230 * op, 1360), (400, 1320)], hexc('#8a5e3c'), INK, 7)
    def light(L, s): poly(L, s(cam), [(140, 660), (380, 660), (700, 1700), (60, 1700)], WARM)
    alpha_draw(img, light, 0.14, (0, 600, 760, H))
    x = lerp(240, 560, ease_out(seg(t, 0.15, D)))
    dad(img, cam, x, 1600, 8.2, t, face=1, look=0.0, mouth='sad', pose='none', slump=1.0, head_down=0.5, blink_seed=2, wind=0, nod=0.04 * math.sin(t * 5))
    h = arms(img, cam, x, 1600, 8.2, (0.05, 0.0), (0.12, 0.0), 1)[1]
    rrect(img, cam, h[0] - 70, h[1] + 10, h[0] + 90, h[1] + 130, 14, hexc('#5c3d27'), INK, 6)
    rect(img, cam, h[0] - 10, h[1] - 6, h[0] + 30, h[1] + 14, INK)
    for k in range(5):
        ph = (t * 0.6 + k / 5) % 1
        sx = x + 40 + math.sin(k * 2 + t) * 120; sy = 600 - ph * 300
        heart(img, cam, sx, sy, 24 * math.sin(math.pi * ph), GLOWS[k % 6], 3)

def sc_shelve(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 8); ev = sh['events']
    img[:] = hexc('#e6dcc6')
    for x in range(-40, W + 40, 96): rect(img, cam, x, -20, x + 44, H, hexc('#ddd2bb'))
    rect(img, cam, -40, 360, W + 40, 1700, hexc('#6b4630'), INK, 7)
    for lv in range(3):
        y = 740 + lv * 440
        rect(img, cam, -40, y, W + 40, y + 34, hexc('#a8754c'), INK, 6)
    slots = [(0, x) for x in (140, 330, 520, 710, 900)] + [(1, x) for x in (140, 330, 520, 710, 900)] + [(2, x) for x in (140, 330, 520, 710, 900)]
    per = ev['per']; n = int(clamp(t / per, 0, len(slots) - 0.001)) + 1
    for i in range(min(n, len(slots))):
        lv, x = slots[i]; y = 740 + lv * 440
        k = t - i * per
        drop = 0 if k > 0.18 else (1 - k / 0.18) * 90
        jar(img, cam, x, y - drop, 0.95, t + i, glow=0.85, col=GLOWS[i % 6], label=LABELS[i % len(LABELS)], content='heart' if i % 2 else 'bubble', ow=5)
        if 0 < k < 0.18:
            # dad's hand placing it
            limb(img, cam, (x + 260, y - 600), (x + 70, y - 120 - drop), SHIRT, 70, 6)
            circle(img, cam, (x + 70, y - 110 - drop), 44, SKIN, INK, 6)
    if 0 < (t % per) < per:
        i = n - 1
        lv, x = slots[min(i, len(slots) - 1)]; y = 740 + lv * 440
        k = t - i * per
        if k >= 0.18:
            pass

def sc_overflow(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 9)
    living(img, cam, t, night=0.15)
    bend = 26 + 6 * math.sin(t * 5) + 14 * ease_out(seg(t, 1.2, 1.6))
    js = full_jars(200, 880, 5, per=4, seed=3)
    estante(img, cam, 200, 880, 1360, levels=5, dy=200, jars=js, bend=bend, t=t)
    # stacked on top
    for k in range(5):
        jar(img, cam, 260 + k * 130, 330 - 10 * math.sin(k + t * 4) * 0.2, 0.55, t + k, glow=0.8, col=GLOWS[k % 6], ow=4)
    q = seg(t, 0.4, 1.2)
    if q > 0:
        x = lerp(1250, 590, ease_out(q))
        limb(img, cam, (1300, 120), (x + 60, 160), SHIRT, 70, 6)
        jar(img, cam, x, 270 - 40 * (1 - q), 0.55, t, glow=0.9, col=GLOWS[2], ow=4)
        circle(img, cam, (x + 60, 165), 44, SKIN, INK, 6)
    if t > 1.2:
        k = t - 1.2
        text(img, 'nhééc...', *cam.p(780, 1480), 'bold_it', 64, CREAM, 8, INK, alpha=clamp(1 - (k - 0.8) / 0.4), rot=0.05 * math.sin(t * 12))

def sc_goodnight(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 10); ev = sh['events']
    living(img, cam, t, night=0.85)
    soft(img, cam, (800, 1000), 700, WARM, 0.3)
    js = full_jars(40, 380, 5, per=2, seed=5)
    estante(img, cam, 40, 380, 1360, levels=5, dy=200, jars=js, bend=26, t=t)
    sofa(img, cam, 850, 1470, 420)
    kid(img, cam, 850, 1430, 6.0, t, pose='sit', face=-1, look=0.5, mouth='smile' if t < ev['boa1'] + 0.4 else 'neutral', blink_seed=3, wind=0)
    # dad walks in from left then stops
    x = lerp(-150, 520, ease_out(seg(t, 0.0, ev['boa0'] - 0.1)))
    away = ease_io(seg(t, ev['away'], ev['away'] + 1.0))
    x = lerp(x, 330, away)
    face = -1 if away > 0.05 else 1
    dad(img, cam, x, 1560, 8.2, t, face=face, look=0.4, mouth='neutral', pose='none', slump=0.9, head_down=0.3, blink_seed=2, wind=0)
    R = Rig(cam, x, 1560, 8.2, face)
    pat = ev['boa0'] < t < ev['boa1'] + 0.2
    h = arms(img, cam, x, 1560, 8.2, (0.05, 0.0), ((1.5 + 0.12 * math.sin(t * 14)) if pat else 0.6, 0.6 if pat else 1.4), face)[1]
    # jar in hand fills
    gq = seg(t, ev['fill'], ev['fill'] + 0.9)
    jar(img, cam, h[0] + 10 * face, h[1] + 70, 0.55, t, glow=0.35 + 0.65 * ease_out(gq), col=GLOWS[0], ow=4) if not pat else None
    if 0 < gq < 1:
        chest = R.w(0, -62)
        hx = lerp(chest[0], h[0], ease_in(gq)); hy = lerp(chest[1], h[1] + 40, ease_in(gq)) - 60 * math.sin(math.pi * gq)
        heart(img, cam, hx, hy, 30 * (1 - 0.5 * gq), GLOWS[0], 4)
    if ev['boa0'] - 0.05 < t < ev['boa1'] + 0.5:
        sp = back_out(seg(t, ev['boa0'] - 0.05, ev['boa0'] + 0.15)) * (1 - seg(t, ev['boa1'] + 0.3, ev['boa1'] + 0.5))
        speech(img, cam, 'boa noite, filho.', 560, 560, sp, 54, hexc('#fff3c9'), tail=(520, 700))

def sc_fall(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 11); ev = sh['events']
    living(img, cam, t, night=0.85)
    q = seg(t, ev['tip'], ev['crash'])
    prot = -0.02 * math.sin(t * 30) * (t < ev['tip']) * (t > 0.2) + ease_in(q) * 1.35
    js = full_jars(100, 600, 5, per=3, seed=7)
    if t < ev['crash']:
        estante(img, cam, 100, 600, 1360, levels=5, dy=200, jars=js, bend=30, pivot=(600, 1360), prot=prot, t=t)
        if t > 0.2:
            for k in range(3):
                line(img, cam, (880 + k * 20, 400 + k * 60), (930 + k * 20, 380 + k * 60), CREAM, 6)
    else:
        k = t - ev['crash']
        # fallen bookcase lying on floor
        estante(img, cam, 100, 600, 1360, levels=5, dy=200, jars=None, bend=0, pivot=(600, 1360), prot=1.5 + 0.03 * math.sin(k * 30) * (k < 0.3), t=t)
        shards(img, cam, t, 60, 1040, 1600, n=60, seed=2, k=1.0)
        if k < 0.6:
            for i in range(26):
                a = rnd(i, 3) * math.pi - math.pi
                r = 200 + k * 1400 * (0.5 + rnd(i, 4))
                px = 540 + math.cos(a) * r; py = 1350 + math.sin(a) * r * 0.6 + 900 * k * k
                poly(img, cam, [(px, py), (px + 30, py + 10), (px + 8, py + 34)], lerpc(GLASS, CREAM, 0.3), INK, 3)
        for i in range(10):
            ph = seg(k, 0.2 + i * 0.08, 2.5)
            if ph <= 0: continue
            gx = 120 + i * 90 + 40 * math.sin(t * 2 + i); gy = 1400 - ph * 700
            soft(img, cam, (gx, gy), 110, GLOWS[i % 6], 0.9 * (1 - ph))
        if k < 0.25:
            def f(L, s): rect(L, s(ID), 0, 0, W, H, CREAM)
            alpha_draw(img, f, 0.8 * (1 - k / 0.25))
            text(img, 'CRASH!', *cam.p(540, 760), 'black', 150, CREAM, 12, INK, scale=back_out(k / 0.12), rot=0.1)

COMP = ['tenho orgulho de você', 'eu te amo', 'me perdoa', 'você é o melhor filho', 'obrigado por existir', 'eu acredito em você',
        'desculpa por não estar lá', 'você me faz feliz', 'eu te admiro', 'tenho orgulho de você', 'eu te amo', 'senti sua falta']

def sc_burst(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 12); ev = sh['events']
    living(img, cam, t, night=0.85)
    poly(img, cam, [(-60, 1280), (1100, 1280), (1100, 1400), (-60, 1400)], hexc('#8a5e3c'), INK, 7) if False else None
    shards(img, cam, t, 60, 1040, 1620, n=60, seed=2, k=1.0 + 2 * seg(t, 0, ev['b0']))
    pre = seg(t, 0.0, ev['b0'])
    soft(img, cam, (540, 1400), 600 + 500 * pre, WARM, 0.3 + 0.4 * pre)
    kid(img, cam, 560, 1520, 6.4, t, pose='idle', face=-1, look=0.6, mouth='neutral', blink_seed=3, wind=0.2)
    dad(img, cam, 180, 1560, 8.0, t, face=1, look=0.4, mouth='neutral', pose='idle', blink_seed=2, wind=0)
    for i, txt in enumerate(COMP + COMP[:8]):
        st = ev['b0'] + i * (ev['b1'] - ev['b0'] - 0.6) / 20
        k = t - st
        if k <= 0: continue
        life = 2.6
        q = clamp(k / life)
        a0 = rnd(i, 11) * 6.28
        sx = 120 + rnd(i, 12) * 840; sy = 1400
        x = sx + math.sin(k * 1.6 + a0) * 90 + (rnd(i, 13) - 0.5) * 300 * q
        y = sy - (180 + 1100 * rnd(i, 14)) * ease_out(q)
        s = back_out(seg(k, 0, 0.25)) * (1 - seg(t, ev['b1'] - 0.2, ev['b1'] + 0.6)) * (0.75 + 0.35 * rnd(i, 15))
        speech(img, cam, txt, x, y, s, 40, lerpc(GLOWS[i % 6], CREAM, 0.45))
    k = t - ev['b1']
    if k > 0:
        for j in range(8):
            sparkle(img, cam, 200 + j * 100, 500 + 300 * rnd(j, 3) - k * 60, 18 * abs(math.sin(t * 4 + j)), CREAM)

def _close(img, cam, t, who, cheeks=0.0, scratch=0.0, look=0.0):
    u = 21.0
    if who == 'dad':
        x, y = 470, 2950
        dad(img, cam, x, y, u, t, face=1, look=look, mouth='neutral' if cheeks < 0.5 else 'smile', pose='none', blink_seed=2, wind=0, head_down=0.15 * cheeks)
    else:
        x, y = 560, 2950
        kid(img, cam, x, y, u, t, face=-1, look=look, mouth='neutral', pose='none', blink_seed=11, wind=0.1, breathe=0.3)
    R = Rig(cam, x, y, u, 1 if who == 'dad' else -1)
    if cheeks > 0:
        ex = 4 + look * 2
        for dx in (ex - 7.5, ex + 10.5):
            c = R.w(dx, -94 + 7.5)
            soft(img, cam, c, 5.5 * u, RED, 0.75 * cheeks)
    if scratch > 0:
        h = arms(img, cam, x, y, u, (-2.95, -2.7 + 0.25 * math.sin(t * 16)), (0.05, 0.0), 1)
    return R

def sc_blush(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 13)
    living(img, cam, t, night=0.85)
    soft(img, cam, (540, 900), 1100, WARM, 0.3)
    q = ease_out(seg(t, 0.15, 0.9))
    _close(img, cam, t, 'dad', cheeks=q, scratch=1.0 if t > 0.4 else 0, look=-0.3)
    for k in range(3):
        ph = (t * 1.3 + k / 3) % 1
        if q > 0.6:
            circle(img, cam, (700 + k * 60, 360 - ph * 160), 26 * (1 - ph), lerpc(CREAM, WARM, 0.3), INK, 3)

def sc_frozen(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 14)
    living(img, cam, t, night=0.85)
    R = _close(img, cam, t, 'kid', look=0.0)
    for i in range(6):
        ph = (t * 0.35 + i / 6) % 1
        x = 140 + i * 170; y = 1500 - ph * 1300
        speech(img, cam, COMP[i], x, y, 0.55 * math.sin(math.pi * ph), 36, lerpc(GLOWS[i], CREAM, 0.5))
    if t > 0.5:
        e = R.w(4 + 2, -94 + 4)
        q = seg(t, 0.5, 1.1)
        ty_ = e[1] + q * 90
        poly(img, cam, [(e[0], ty_ - 26), (e[0] + 14, ty_), (e[0], ty_ + 14), (e[0] - 14, ty_)], hexc('#9fd8ff'), INK, 4)

def sc_hug(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 15)
    living(img, cam, t, night=0.85)
    q = ease_io(seg(t, 0.0, 0.7))
    soft(img, cam, (540, 1100), 700 + 600 * q, WARM, 0.3 + 0.25 * q)
    shards(img, cam, t, 60, 1040, 1700, n=30, seed=9, k=0.5)
    dx = lerp(-200, 0, q)
    dad(img, cam, 390 + dx, 2120, 9.6, t, face=1, look=0.0, mouth='smile', pose='none', blink_seed=2, wind=0, head_down=0.6, slump=0.4)
    kid(img, cam, 680, 1700, 7.4, t, face=-1, look=0.0, mouth='smile' if q > 0.8 else 'neutral', pose='none', blink_seed=3, wind=0, head_down=0.2)
    arms(img, cam, 680, 1700, 7.4, (1.3, 0.9), (1.5, 0.8), -1)
    a = lerp(0.3, 1.15, q)
    arms(img, cam, 390 + dx, 2120, 9.6, (a, -0.1 * q), (a + 0.1, -0.2 * q), 1)
    for k in range(6):
        ph = (t * 0.5 + k / 6) % 1
        heart(img, cam, 300 + k * 90 + 30 * math.sin(t * 2 + k), 900 - ph * 600, 30 * math.sin(math.pi * ph) * q, GLOWS[k % 6], 3)

def sc_outside(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 16); ev = sh['events']
    img[:] = vgrad(hexc('#f2a46b'), hexc('#ffd8a0'))
    for k, (x, w, h, c) in enumerate(((-40, 220, 900, '#8b8fa3'), (190, 200, 1100, '#a3a7b8'), (700, 230, 980, '#8b8fa3'), (920, 200, 1150, '#a3a7b8'))):
        rect(img, cam, x, 1250 - h, x + w, 1250, hexc(c), INK, 5)
        for r in range(int(h / 130)):
            for cc in range(2):
                rect(img, cam, x + 30 + cc * 95, 1250 - h + 40 + r * 130, x + 85 + cc * 95, 1250 - h + 110 + r * 130, hexc('#ffe3a0') if rnd(r * 2 + cc, k) > 0.4 else hexc('#5a6278'), INK, 2)
    rect(img, cam, -60, 1250, W + 60, H + 60, hexc('#b8b2a8'))
    # empty lot where the shop would be
    sq = 1 - ease_in(seg(t, ev['gone'], ev['gone'] + 0.6))
    if sq > 0.01:
        c = Cam(1, cam.ox, cam.oy + (1 - sq) * 300)
        def ghost(L, s): _facade(L, s(c), t)
        alpha_draw(img, ghost, 0.85 * sq, (100, 200, 980, 1300))
    if t > ev['gone'] - 0.3 and sq > 0.01:
        k = t - (ev['gone'] - 0.3)
        s = lerp(2.0, 1.0, ease_out(clamp(k / 0.16)))
        cc = Cam(s, cam.ox, cam.oy, 540, 760)
        line(img, cc, (220, 440), (860, 1080), RED, 40 * sq); line(img, cc, (860, 440), (220, 1080), RED, 40 * sq)
    k = t - ev['people']
    if k > -0.5:
        for i in range(5):
            d = 1 if i % 2 else -1
            ph = (t * 0.12 + i / 5) % 1
            x = 540 - d * 700 + d * ph * 1400
            y = 1500 + 90 * (i % 3)
            u = 4.6 + 0.4 * (i % 2)
            cols = [DAD, LADY, KID, BAKER, ZE_C][i]
            person(img, cam, x, y - abs(math.sin(t * 7 + i)) * 8, u, t, cols=cols, pose='idle', face=d, look=0.0, mouth='neutral', headband=False, blink_seed=i, wind=0)
            if k > 0:
                c = Rig(cam, x, y, u, d).w(0, -56)
                a = clamp(k / 0.4)
                jar(img, cam, c[0], c[1] + 40, 0.32 * u / 4.6, t + i, glow=0.9 * a, col=GLOWS[i], alpha_glass=0.35 * a, ow=3)
                if a < 1: rays(img, cam, c[0], c[1] - 20, 40 + 60 * a, 70 + 80 * a, 6, CREAM, 4)

def _ico_today(img, cam, x, y):
    rrect(img, cam, x - 56, y - 52, x + 56, y + 56, 12, PAPER, INK, 5)
    rect(img, cam, x - 56, y - 52, x + 56, y - 18, hexc('#2f6f73'), INK, 5)
    text(img, 'HOJE', *cam.p(x, y + 20), 'black', 34, INK, 0)

def _ico_awk(img, cam, x, y):
    circle(img, cam, (x, y), 52, SKIN, INK, 5)
    for dx in (-18, 18): circle(img, cam, (x + dx, y - 8), 6, INK)
    polyline(img, cam, [(x - 22, y + 22), (x - 8, y + 16), (x + 6, y + 24), (x + 22, y + 18)], INK, 5)
    poly(img, cam, ellipse_pts(x + 46, y - 30, 8, 12), hexc('#9fd8ff'), INK, 3)

def _ico_talk(img, cam, x, y):
    rrect(img, cam, x - 60, y - 44, x + 60, y + 30, 22, CREAM, INK, 5)
    poly(img, cam, [(x - 20, y + 28), (x - 40, y + 56), (x + 4, y + 28)], CREAM, INK, 5)
    poly(img, cam, [(x - 18, y + 26), (x + 2, y + 26), (x - 30, y + 44)], CREAM)
    heart(img, cam, x, y - 8, 26, GLOWS[1], 4)

def sc_three(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 17); ev = sh['events']
    img[:] = vgrad(hexc('#fff3dc'), hexc('#f6d9a8'))
    rows = [(_ico_today, 'fala hoje.', ev['s1']), (_ico_awk, 'fala sem jeito.', ev['s2']), (_ico_talk, 'mas fala.', ev['s3'])]
    for i, (ic, lab, st) in enumerate(rows):
        a = seg(t, st - 0.25, st)
        if a <= 0: continue
        y = 480 + i * 330
        c = Cam(1.0, cam.ox + (1 - ease_out(a)) * 300, cam.oy)
        rrect(img, c, 120, y - 120, 960, y + 120, 30, PAPER, INK, 6)
        ic(img, c, 240, y)
        text_left(img, lab, c.p(340, y), 'black', 68, INK)
        k = t - st - 0.15
        if k > 0:
            s = back_out(min(1, k / 0.18), 2.2)
            cc = Cam(s, c.ox, c.oy, 880, y)
            pts = [(845, y - 2), (872, y + 30), (925, y - 42)]
            polyline(img, cc, pts, INK, 26); polyline(img, cc, pts, CHECK, 15)
    if t > ev['s3'] + 0.3:
        for k in range(8):
            ph = (t * 0.7 + k / 8) % 1
            heart(img, cam, 120 + k * 120, 1420 - ph * 200, 22 * math.sin(math.pi * ph), GLOWS[k % 6], 3)

def sc_offer(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 18); ev = sh['events']
    shop_wall(img, cam, t, rows=4, y0=170, dy=300, blur=5, glow=0.85)
    lean = ease_out(seg(t, 0.0, 0.6))
    zé(img, cam, 420 + 30 * lean, 2050, 10.5, t, face=1, look=1.0, mouth='smile', wink=ev['wink'] < t < ev['wink'] + 0.5, arm=((-0.1, 0.0), (1.1, 0.5)))
    counter(img, cam, 1420)
    s = lerp(1.2, 1.7, lean)
    jx, jy = lerp(800, 780, lean), lerp(1400, 1340, lean)
    jar(img, cam, jx, jy, s, t, glow=0.0, lid=None)
    circle(img, cam, (jx + 70 * s, jy - 100 * s), 60, SKIN, INK, 7)
    k = t - ev['ting']
    if 0 < k < 0.9:
        sparkle(img, cam, jx + 60 * s, jy - 160 * s, 120 * math.sin(math.pi * seg(k, 0, 0.8)), CREAM)
        text(img, 'ting!', *cam.p(860, jy - 520), 'bold_it', 70, CREAM, 8, INK)
    if t > 0.5:
        text(img, 'novinho!', *cam.p(300, 420), 'bold_it', 64, CREAM, 8, INK, alpha=seg(t, 0.5, 0.8), rot=0.08)

def sc_pull(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 21)
    img[:] = vgrad(hexc('#f3d9b8'), hexc('#e9c49a'))
    soft(img, cam, (540, 700), 900, WARM, 0.35)
    u = 11.0; x, y = 430, 2050
    person(img, cam, x, y, u, t, cols=(hexc('#3f7f86'), hexc('#2f6670')), pose='none', face=1, look=0.8, mouth='neutral', headband=False, blink_seed=4, wind=0)
    R = Rig(cam, x, y, u, 1)
    chars._arm(img, R, (-15, -74), -0.12, -0.05, 17, 16, 8.5, SHIRT)
    jx, jy = 830, 1200 + 6 * math.sin(t * 3)
    sho = R.w(15, -74)
    limb(img, cam, sho, (jx - 95, jy - 110), SHIRT, 8.5 * u, OW * u / 6)
    jar(img, cam, jx, jy, 1.2, t, glow=ease_out(seg(t, 1.2, 1.6)), col=GLOWS[1], lid=None)
    circle(img, cam, (jx - 95, jy - 110), 46, SKIN, INK, 6)
    q = seg(t, 0.25, 1.35)
    chest = R.w(2, -62)
    soft(img, cam, chest, 220, lerpc(GLOWS[1], CREAM, 0.4), 0.6 * (1 - q))
    if q < 1:
        hx = lerp(chest[0], jx, ease_io(q)); hy = lerp(chest[1], jy - 130, ease_io(q)) - 220 * math.sin(math.pi * q)
        soft(img, cam, (hx, hy), 200, lerpc(GLOWS[1], CREAM, 0.4), 0.8)
        heart(img, cam, hx, hy, 64 * (1 - 0.25 * q), GLOWS[1], 6)
        for k in range(5):
            tq = clamp(q - 0.06 * (k + 1))
            if tq <= 0: continue
            px = lerp(chest[0], jx, ease_io(tq)); py = lerp(chest[1], jy - 130, ease_io(tq)) - 220 * math.sin(math.pi * tq)
            sparkle(img, cam, px, py, 16 - 2 * k, CREAM)

def sc_plaza(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 22)
    img[:] = hexc('#d9c7a8')
    for r in range(22):
        for c in range(13):
            x = c * 90 + (r % 2) * 45 - 40; y = r * 90 - 20
            rrect(img, cam, x, y, x + 82, y + 82, 10, hexc('#cfbb98'), hexc('#bfa984'), 3)
    # fountain (top-down)
    poly(img, cam, ellipse_pts(540, 880, 330, 330), hexc('#b9b2a6'), INK, 8)
    poly(img, cam, ellipse_pts(540, 880, 280, 280), hexc('#7fc6df'), INK, 5)
    for k in range(3):
        r_ = 60 + ((t * 120 + k * 70) % 210)
        polyline(img, cam, ellipse_pts(540, 880, r_, r_), lerpc(hexc('#7fc6df'), CREAM, 0.6), 4, True)
    poly(img, cam, ellipse_pts(540, 880, 60, 60), hexc('#b9b2a6'), INK, 6)
    # people seen from above (heads) walking with glowing jars
    for i in range(7):
        a0 = i * 0.9 + rnd(i, 3); rr = 440 + 140 * rnd(i, 4); sp = (0.25 + 0.2 * rnd(i, 5)) * (1 if i % 2 else -1)
        a = a0 + t * sp
        px, py = 540 + math.cos(a) * rr, 880 + math.sin(a) * rr * 1.25
        poly(img, cam, ellipse_pts(px + 10, py + 14, 80, 60), lerpc(INK, hexc('#d9c7a8'), 0.6))
        poly(img, cam, ellipse_pts(px, py, 78, 50, a), [KID, LADY, DAD, BAKER, ZE_C][i % 5][0], INK, 6)
        circle(img, cam, (px, py), 40, HAIR if i % 4 else hexc('#dcd8d2'), INK, 5)
        jx, jy = px + math.cos(a + 1.57 * (1 if sp > 0 else -1)) * 95, py + math.sin(a + 1.57 * (1 if sp > 0 else -1)) * 95
        soft(img, cam, (jx, jy), 110, GLOWS[i % 6], 0.9)
        circle(img, cam, (jx, jy), 30, GLOWS[i % 6], INK, 5)
        circle(img, cam, (jx, jy), 18, LID, INK, 3)
    # signpost
    rrect(img, cam, 560, 1420, 1000, 1540, 20, hexc('#2f6f73'), INK, 6)
    text(img, 'LOJA DOS POTES →', *cam.p(780, 1480), 'black', 44, CREAM, 0)

def sc_zeclose(img, t, sh, ctx):
    D = ctx['D']; cam = cam3(t, 23); ev = sh['events']
    shop_wall(img, cam, t, rows=4, y0=170, dy=300, blur=6, glow=0.85)
    tilt = 0.06 * math.sin(t * 2.5)
    zé(img, cam, 480, 2700, 19.0, t, face=1, look=0.4 + 0.3 * math.sin(t * 1.5), mouth='smile', wink=ev['wink'] < t < ev['wink'] + 0.35)
    k = t - ev['age']
    if k > -0.3:
        a = back_out(seg(k, -0.3, 0.0))
        c = Cam(a, cam.ox, cam.oy, 800, 330)
        rrect(img, c, 590, 230, 1010, 440, 26, PAPER, INK, 6)
        text(img, 'IDADE:', *c.p(800, 285), 'black', 50, INK, 0, scale=a)
        s_ = str(int(rnd(int(max(k, 0) * 20), 4) * 900) + 30) if k < 1.0 else '???'
        text(img, s_, *c.p(800, 375), 'black', 84, RED, 0, scale=a * (1.0 + 0.2 * (k >= 1.0) * (1 - seg(k, 1.0, 1.2))))
    if k > 1.0:
        for j in range(3):
            q = (t * 0.9 + j / 3) % 1
            text(img, '?', *cam.p(220 + j * 120, 520 - q * 120), 'black', 70, CREAM, 7, INK, alpha=math.sin(math.pi * q))

SCENES = {'jar': sc_jar, 'square': sc_square, 'ze': sc_ze, 'queue': sc_queue, 'baker': sc_baker, 'neighbor': sc_neighbor, 'dadin': sc_dadin,
          'shelve': sc_shelve, 'overflow': sc_overflow, 'goodnight': sc_goodnight, 'fall': sc_fall, 'burst': sc_burst, 'blush': sc_blush,
          'frozen': sc_frozen, 'hug': sc_hug, 'outside': sc_outside, 'three': sc_three, 'offer': sc_offer, 'pull': sc_pull, 'plaza': sc_plaza, 'zeclose': sc_zeclose}
