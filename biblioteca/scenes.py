import math, functools
import numpy as np, cv2
from gfx import *
from chars import *

# ---------------- palettes ----------------
SKY = {
    'day': (hexc('#9fc6cf'), hexc('#f3dbb0')),
    'cool': (hexc('#b8c7d3'), hexc('#e7ebee')),
    'summer': (hexc('#f0a159'), hexc('#ffd99c')),
    'hot': (hexc('#fff0c4'), hexc('#fffaf0')),
    'dusk': (hexc('#e8a45f'), hexc('#f7d7a3')),
}
STRATA_DAY = [hexc(c) for c in ('#dca46a', '#cc9058', '#bd7f4c', '#ad6f42', '#9b6239', '#8a5634')]
ABYSS = hexc('#2b2e44')

def sky_cols(heat, cool=0.0):
    d0, d1 = SKY['day']; s0, s1 = SKY['summer']; h0, h1 = SKY['hot']
    if heat <= 0.5:
        a, b = lerpc(d0, s0, heat * 2), lerpc(d1, s1, heat * 2)
    else:
        a, b = lerpc(s0, h0, (heat - 0.5) * 2), lerpc(s1, h1, (heat - 0.5) * 2)
    if cool > 0:
        c0, c1 = SKY['cool']; a, b = lerpc(a, c0, cool), lerpc(b, c1, cool)
    return a, b

def strata(heat, cool=0.0):
    out = []
    for c in STRATA_DAY:
        c2 = lerpc(c, hexc('#f0b778'), heat * 0.35)
        if cool: c2 = lerpc(c2, hexc('#9aa3ab'), cool * 0.55)
        out.append(c2)
    return out

def handheld(t, amp=5.0, seed=0):
    return noise1(t * 0.7, seed) * amp, noise1(t * 0.6, seed + 9) * amp

def base_cam(t, D, push=0.05, amp=5.0, seed=0, punch=0.035, z0=1.0):
    hx, hy = handheld(t, amp, seed)
    z = z0 + push * ease_io(t / max(D, 0.01)) + punch * (1 - ease_out(t / 0.4))
    return Cam(z, hx, hy)

# ---------------- reusable pieces ----------------
@functools.lru_cache(maxsize=8)
def ridge(seed, n, amp, base, x0=-300, x1=1380):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = base + noise1(i * 0.35, seed) * amp + noise1(i * 1.3, seed + 3) * amp * 0.35
        pts.append((x, y))
    return tuple(pts)

def dust(img, cam, t, n=26, col=hexc('#fff4dc'), seed=1, area=(0, 0, W, H), speed=1.0, size=1.0):
    x0, y0, x1, y1 = area
    for i in range(n):
        r1 = ((i * 2654435761 + seed * 97) % 1000) / 1000
        r2 = ((i * 40503 + seed * 31) % 1000) / 1000
        r3 = ((i * 69069 + seed * 13) % 1000) / 1000
        x = x0 + ((r1 * (x1 - x0) + t * (18 + 30 * r3) * speed) % (x1 - x0))
        y = y0 + ((r2 * (y1 - y0) - t * (8 + 14 * r1) * speed + math.sin(t * 1.3 + i) * 12) % (y1 - y0))
        rr = (1.6 + 3 * r3) * size * (0.7 + 0.3 * math.sin(t * 3 + i))
        circle(img, cam, (x, y), rr, col)

def canyon(img, cam, t, heat=0.0, cool=0.0, ledges=True, sun=None, clouds=True, birds=True, rail_top=None, rail_low=None):
    """wide canyon set. ledge y: rival 880, hero 1110. Returns nothing; draws into img."""
    a, b = sky_cols(heat, cool)
    img[:] = vgrad(a, b)
    far = cam.layer(0.35)
    if sun is not None:
        sx, sy, sr = sun
        def glow(L, sh):
            circle(L, sh(far), (sx, sy), sr * 1.9, hexc('#fff3c9'))
        alpha_draw(img, glow, 0.35)
        circle(img, far, (sx, sy), sr, hexc('#fff6d8'))
    if clouds:
        for k, (cx, cy, s) in enumerate(((180, 300, 1.0), (760, 200, 0.8), (1040, 420, 0.7))):
            xx = (cx + t * (14 + k * 5)) % 1500 - 200
            cloud(img, far, xx, cy, s, lerpc(hexc('#fbf3e4'), a, 0.15 + cool * 0.2))
    # distant mesas
    m = list(ridge(11, 30, 50, 660))
    poly(img, far, m + [(1380, 900), (-300, 900)], lerpc(lerpc(STRATA_DAY[0], b, 0.55), hexc('#c5d0d6'), cool * 0.5))
    mid = cam.layer(0.7)
    st = strata(heat, cool)
    top = list(ridge(5, 36, 38, 735))
    poly(img, mid, top + [(1380, 1400), (-300, 1400)], st[0], INK, 3)
    ys = [790, 860, 960, 1040, 1160]
    for k, yb in enumerate(ys):
        r = list(ridge(20 + k, 30, 10, yb))
        poly(img, mid, r + [(1380, 1400), (-300, 1400)], st[min(k + 1, 5)])
        polyline(img, mid, r, lerpc(st[min(k + 1, 5)], INK, 0.25), 2)
    # crack lines
    for k in range(9):
        x = -200 + k * 170 + 40 * noise1(k, 4)
        polyline(img, mid, [(x, 760 + 30 * (k % 3)), (x + 12, 830), (x - 6, 900 + 20 * (k % 2))], lerpc(st[2], INK, 0.35), 2.5)
    # abyss bands
    for k in range(8):
        y0 = 1210 + k * 90
        c = lerpc(st[5], ABYSS, 0.25 + k / 7 * 0.75)
        r = list(ridge(40 + k, 24, 14, y0))
        poly(img, mid, r + [(1380, 2400), (-300, 2400)], lerpc(c, a, 0.08 * heat))
    # mist
    for k in range(3):
        mx = (k * 400 + t * (25 + k * 9)) % 1700 - 300
        my = 1420 + k * 140
        def fm(L, sh, mx=mx, my=my):
            ellipse(L, sh(mid), mx, my, 420, 55, hexc('#c9ccd8'))
        alpha_draw(img, fm, 0.18, None)
    if ledges:
        for ly, cold in ((880, True), (1110, False)):
            r = [(x, ly + 6 * noise1(x * 0.01, 77 + ly)) for x in range(-300, 1400, 60)]
            poly(img, mid, r + [(1380, ly + 26), (-300, ly + 26)], lerpc(st[0], hexc('#ffffff'), 0.15), INK, 3)
            poly(img, mid, [(x, y + 26) for x, y in r] + [(1380, ly + 60), (-300, ly + 60)], lerpc(st[3], INK, 0.3))
    if birds:
        for k in range(4):
            bx = (k * 300 + t * 70) % 1500 - 200
            bird(img, far, bx, 420 + k * 40 + 20 * math.sin(t + k), 1.3 - k * 0.15, t, k * 1.3)

def rails_wide(img, cam, ly, x0, x1, gaps=False, gap_every=170, offset=0.0, wave=None, col=hexc('#5d646c'), s=1.0, tremble=0.0, t=0.0):
    """thin side-view rail on a ledge at ly; wave(x)->dy for buckling."""
    mid = cam.layer(0.7) if cam is not None else ID
    def yy(x): return ly + (wave(x) if wave else 0) + tremble * math.sin(t * 60 + x * 0.1)
    # sleepers
    sx = x0 - ((x0 - offset) % (36 * s))
    while sx < x1:
        poly(img, mid, [(sx, yy(sx) + 3 * s), (sx + 18 * s, yy(sx) + 3 * s), (sx + 20 * s, yy(sx) + 14 * s), (sx - 2 * s, yy(sx) + 14 * s)], WOOD_D)
        sx += 36 * s
    # rail
    pts = []
    x = x0
    segs = []
    cur = []
    while x <= x1:
        if gaps and ((x - offset) % gap_every) < 6 * s:
            if cur: segs.append(cur); cur = []
        else:
            cur.append((x, yy(x)))
        x += 6 * s
    if cur: segs.append(cur)
    for sg in segs:
        if len(sg) > 1:
            polyline(img, mid, sg, INK, 10 * s)
            polyline(img, mid, sg, col, 5 * s)

# heat shimmer
_GX = None
def shimmer(img, y0, y1, amp, t, freq=0.045):
    global _GX
    if amp <= 0.2: return
    y0, y1 = int(max(0, y0)), int(min(H, y1))
    if _GX is None:
        _GX = np.tile(np.arange(W, dtype=np.float32), (H, 1))
    ys = np.arange(y0, y1, dtype=np.float32)
    off = (amp * np.sin(ys * freq + t * 7.0) + amp * 0.5 * np.sin(ys * 0.11 - t * 11)).astype(np.float32)
    mx = _GX[y0:y1] + off[:, None]
    my = np.repeat(ys[:, None], W, axis=1)
    img[y0:y1] = cv2.remap(img[y0:y1].copy(), mx, my - y0, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

@functools.lru_cache(maxsize=2)
def gravel_tex(seed=3):
    rng = np.random.default_rng(seed)
    tex = np.zeros((760, W, 3), np.uint8)
    tex[:] = hexc('#8c7a68')
    cols = [hexc(c) for c in ('#a08b75', '#7a6a5a', '#b39d84', '#6c5d50', '#958270')]
    for _ in range(1500):
        x, y = int(rng.integers(0, W)), int(rng.integers(0, 760))
        r = int(rng.integers(6, 18))
        c = cols[int(rng.integers(0, len(cols)))]
        cv2.ellipse(tex, (x, y), (r, int(r * 0.7)), float(rng.integers(0, 180)), 0, 360, c, -1, cv2.LINE_AA)
        cv2.ellipse(tex, (x, y), (r, int(r * 0.7)), float(rng.integers(0, 180)), 200, 300, hexc('#4f443b'), 2, cv2.LINE_AA)
    return tex

def paste_gravel(img, y0, heat=0.0, dy=0):
    tex = gravel_tex()
    y0 = int(y0 + dy)
    h = min(H - y0, tex.shape[0])
    if h <= 0: return
    region = tex[:h]
    if heat > 0:
        region = cv2.addWeighted(region, 1 - heat * 0.3, np.full_like(region, hexc('#e6a35f')), heat * 0.3, 0)
    img[y0:y0 + h] = region

def clip_draw(img, fn, clip_polys):
    lay = img.copy()
    fn(lay)
    mask = np.zeros((H, W), np.uint8)
    for P in clip_polys:
        cv2.fillPoly(mask, [np.array(P, np.int32)], 255, cv2.LINE_AA)
    m = (mask.astype(np.float32) / 255)[..., None]
    np.copyto(img, (lay * m + img * (1 - m)).astype(np.uint8))

# =====================================================================
# SCENES: f(img, t, sh, ctx) ; ctx has D, gt, prev_meter etc.
# =====================================================================

def sc_rail_close(img, t, sh, ctx):
    p = sh['params']; D = ctx['D']; ev = sh.get('events', {})
    heat = p.get('heat', 0.0)
    g = p.get('gap', 30)
    if isinstance(g, list):
        if sh['id'] == 23:
            gap = lerp(g[0], g[1], ease_io(seg(t, 0.2, 3.35)))
        else:
            gap = lerp(g[0], g[1], ease_io(t / D))
    else:
        gap = g
    cam = base_cam(t, D, push=0.07, amp=4, seed=sh['id'])
    # micro shake on events
    for et in ev.get('ticks', []):
        k = t - et
        if 0 <= k < 0.25: cam.oy += math.sin(k * 90) * 6 * (1 - k / 0.25)
    if sh['id'] == 23:
        k = t - ev['click']
        if 0 <= k < 0.35: cam.ox += math.sin(k * 80) * 10 * (1 - k / 0.35)
    a, b = sky_cols(heat)
    img[:] = vgrad(a, b)
    far = cam.layer(0.3)
    # soft background canyon shapes (defocused look: low contrast, no outline)
    st = strata(heat)
    r = list(ridge(9, 20, 60, 520))
    poly(img, far, r + [(1380, 1400), (-300, 1400)], lerpc(st[1], b, 0.55))
    r2 = list(ridge(19, 20, 40, 760))
    poly(img, far, r2 + [(1380, 1400), (-300, 1400)], lerpc(st[3], b, 0.45))
    if heat > 0.3:
        def glow(L, sh_):
            circle(L, sh_(far), (230, 360), 220, hexc('#fff3c9'))
        alpha_draw(img, glow, 0.35 * heat)
        circle(img, far, (230, 360), 110, hexc('#fff7e0'))
    dust(img, far, t, 18, lerpc(hexc('#fff4dc'), b, 0.2), seed=sh['id'], area=(0, 200, W, 1100))
    # gravel + sleepers
    paste_gravel(img, 1180, heat, cam.oy * 0.3)
    for sx in (90, 860):
        rrect(img, cam, sx - 110, 1150, sx + 110, 1250, 8, WOOD, INK, 4)
        for k in range(3):
            line(img, cam, (sx - 90, 1172 + k * 24), (sx + 85, 1176 + k * 24), WOOD_D, 3)
    tremble = 0.0
    rail_side_big(img, cam, 1000, -200, 1300, gap, 540, heat, 0.0, tremble, t)
    # heat glints
    if heat > 0.2:
        for k in range(3):
            ph = (t * 0.6 + k * 0.33) % 1
            sparkle(img, cam, 200 + k * 330 + ph * 60, 1012, 26 * math.sin(ph * math.pi) * heat)

    # --- tape measure (shot 1)
    if p.get('tape'):
        L_ = ease_out(seg(t, 0.1, 1.2))
        x1 = lerp(-50, 540 - gap / 2, L_)
        rect(img, cam, -60, 968, x1, 998, hexc('#f1c84b'), INK, 3)
        k = -40
        while k < x1:
            line(img, cam, (k, 968), (k, 980 if int(k) % 100 < 50 else 986), INK, 2.5)
            k += 25
        rrect(img, cam, x1 - 30, 958, x1 + 4, 1008, 4, hexc('#d9a92d'), INK, 3)
        if L_ > 0.6:
            text(img, '12 m', *cam.p(300, 900), 'black', 60, CREAM, 8, INK, scale=back_out(seg(t, 0.8, 1.15)))
    # --- coin
    mode = p.get('coin')
    if mode == 'drop':
        land = ev.get('coin_land', 2.0)
        edge = 0.5
        r = 70
        yrest = 1000 + 46 - r * 0.0  # coin center when resting in gap
        yrest = 1000 - r + 58
        start = land - 0.75
        if t < start:
            # hand holding the coin
            hy = lerp(-200, 640, ease_out(seg(t, 0.4, start)))
            _hand_with_coin(img, cam, 540, hy, t, r, edge)
        else:
            q = seg(t, start, land)
            y = lerp(640 + 80, yrest, ease_in(q))
            spin = 1 - q
            e = lerp(0.9, edge, ease_out(q)) if q < 1 else edge
            if t > land:
                k = t - land
                y = yrest - abs(math.sin(k * 18)) * 18 * math.exp(-k * 7)
            hy = lerp(640, -300, ease_in(seg(t, start, start + 0.6)))
            _hand_with_coin(img, cam, 540, hy, t, r, edge, empty=True)
            # coin clipped: above rail head or inside gap
            gx0, gx1 = cam.p(540 - gap / 2, 0)[0], cam.p(540 + gap / 2, 0)[0]
            head_y = cam.p(0, 1000)[1]
            clip_draw(img, lambda L: coin(L, cam, 540, y, r, t, 0.0, e),
                      [[(0, 0), (W, 0), (W, head_y), (0, head_y)], [(gx0, head_y - 2), (gx1, head_y - 2), (gx1, H), (gx0, H)]])
            if t > land:
                k = t - land
                for j in range(5):
                    a_ = j * 1.25 + 0.3
                    d = 40 + k * 260
                    sparkle(img, cam, 540 + math.cos(a_) * d, 960 + math.sin(a_) * d * 0.6, 22 * max(0, 1 - k * 2.2))
                sparkle(img, cam, 560, 900, 40 * max(0, 1 - abs(k - 0.4) * 3))
    elif mode == 'bounce':
        hit = ev.get('coin_hit', 0.45)
        r = 70
        if t < hit:
            q = seg(t, 0.0, hit)
            y = lerp(500, 1000 - r, ease_in(q)); x = 540
            coin(img, cam, x, y, r, t, 0.0, 0.3 + 0.6 * abs(math.sin(t * 9)))
        else:
            k = t - hit
            x = 540 + k * 520
            y = 1000 - r - (300 * k - 0.5 * 2600 * k * k)
            if y < 1000 - r or k < 0.1:
                coin(img, cam, x, min(y, 1000 - r), r, t, k * 9, 0.3 + 0.6 * abs(math.sin(k * 14)))
            if k < 0.35:
                for j in range(4):
                    sparkle(img, cam, 540 + (j - 1.5) * 40, 990 - j % 2 * 30, 26 * (1 - k / 0.35))
                text(img, 'tink!', *cam.p(420, 880), 'black', 54, CREAM, 7, INK, scale=back_out(k / 0.2), alpha=1 - k / 0.35)
    if p.get('paper'):
        pt = ev.get('paper', 1.0)
        q = ease_out(seg(t, pt, pt + 0.9))
        if t > pt - 0.3:
            y = lerp(520, 905, q)
            wob = math.sin(t * 12) * 3 * (1 - q)
            pw = 5
            gx0, gx1 = cam.p(540 - gap / 2, 0)[0], cam.p(540 + gap / 2, 0)[0]
            head_y = cam.p(0, 1000)[1]
            def dp(L):
                poly(L, cam, [(540 - 70 + wob, y - 160), (540 + 70 + wob, y - 170), (540 + pw / 2 + 2, y + 120), (540 - pw / 2 - 2, y + 120)], hexc('#fbfbf7'), INK, 3)
                for j in range(4):
                    line(L, cam, (540 - 50 + wob, y - 130 + j * 22), (540 + 40 + wob, y - 134 + j * 22), hexc('#b9c2ca'), 3)
            clip_draw(img, dp, [[(0, 0), (W, 0), (W, head_y), (0, head_y)], [(gx0, head_y - 2), (gx1, head_y - 2), (gx1, H), (gx0, H)]])
    if sh['id'] == 23:
        ck = ev['click']
        gx0, gx1 = cam.p(540 - max(gap, 0.5) / 2, 0)[0], cam.p(540 + max(gap, 0.5) / 2, 0)[0]
        head_y = cam.p(0, 1000)[1]
        if t < ck:
            # pinched paper rises out as gap closes
            rise = 120 * ease_in(seg(t, 0.2, ck))
            y = 905 - rise
            def dp(L):
                poly(L, cam, [(540 - 70, y - 160 - rise * 0.2), (540 + 70, y - 170), (542, y + 120), (538, y + 120)], hexc('#fbfbf7'), INK, 3)
                for j in range(4):
                    line(L, cam, (540 - 50, y - 130 + j * 22), (540 + 40, y - 134 + j * 22), hexc('#b9c2ca'), 3)
            clip_draw(img, dp, [[(0, 0), (W, 0), (W, head_y), (0, head_y)], [(gx0, head_y - 2), (gx1, head_y - 2), (gx1, H), (gx0, H)]])
        else:
            k = t - ck
            # paper flies away
            px, py = 540 + k * 700, 700 - k * 900 + 0.5 * 1500 * k * k
            if k < 1.2:
                poly(img, cam, rot_about([(px - 70, py - 140), (px + 70, py - 150), (px + 60, py + 120), (px - 60, py + 120)], px, py, k * 6), hexc('#fbfbf7'), INK, 3)
            # flash ring at seam
            if k < 0.5:
                def ring(L, sh_):
                    polyline(L, sh_(cam), ellipse_pts(540, 1030, 60 + k * 600, 30 + k * 300), hexc('#fffbe8'), 14)
                alpha_draw(img, ring, 1 - k / 0.5)
            # coin rolls in and lies on seam
            q = ease_out(seg(t, ck + 0.15, ck + 1.0))
            r = 62
            x = lerp(-100, 540, q)
            if t < ck + 1.05:
                coin(img, cam, x, 1000 - r, r, t, 0.0, 1.0)
                # rolling streak
                if q < 0.95:
                    for j in range(3):
                        line(img, cam, (x - 90 - j * 40, 1000 - r + (j - 1) * 30), (x - 150 - j * 50, 1000 - r + (j - 1) * 30), hexc('#fff3c9'), 6)
            else:
                k2 = t - (ck + 1.05)
                # wobble then fall flat
                fall = ease_in(seg(k2, 0.0, 0.45))
                ry = lerp(r, 9, fall)
                wob = math.sin(k2 * 30) * 0.15 * (1 - fall)
                poly(img, cam, ellipse_pts(540, 1000 - ry, r * (1 if fall < 1 else 1), ry, wob), GOLD_D, INK, 3)
                poly(img, cam, ellipse_pts(540 - 3, 1000 - ry - 2, r * 0.8, ry * 0.8, wob), GOLD)
                if fall >= 1:
                    k3 = k2 - 0.45
                    sparkle(img, cam, 600, 970, 34 * max(0, math.sin(min(k3 * 4, math.pi))))
                    sparkle(img, cam, 480, 985, 22 * max(0, math.sin(min(max(k3 - 0.2, 0) * 4, math.pi))))
    ctx['wpos'] = (540, 640)

def _hand_with_coin(img, cam, x, y, t, r, edge, empty=False):
    # sleeve from top
    limb(img, cam, (x + 60, y - 500), (x + 30, y - 40), TEAL, 70, 5)
    poly(img, cam, ellipse_pts(x + 18, y + 6, 46, 40, 0.2), SKIN, INK, 5)
    if not empty:
        coin(img, cam, x, y + 70, r, t, 0.0, 0.9)
    # fingers over coin
    for k in range(3):
        circle(img, cam, (x - 14 + k * 20, y + 34 + (k % 2) * 4), 14, SKIN, INK, 4)
    circle(img, cam, (x + 52, y + 20), 15, SKIN, INK, 4)


def sc_canyon_race(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.06, amp=5, seed=2)
    canyon(img, cam, t, 0.0)
    mid = cam.layer(0.7)
    ev = sh['events']
    # progress
    pr = lerp(380, 820, ease_io(t / D)); ph = lerp(300, 700, ease_io(t / D))
    rails_wide(img, cam, 880, -300, pr, False, col=hexc('#6f7a86'))
    rails_wide(img, cam, 1110, -300, ph, True)
    # flags at start
    for ly, col, x in ((880, hexc('#7f93a8'), 60), (1110, GREEN, 40)):
        line(img, mid, (x, ly), (x, ly - 160), INK, 6)
        wav = [(x + i * 14, ly - 160 + 6 * math.sin(t * 7 - i * 0.8) * (i / 6)) for i in range(7)]
        poly(img, mid, wav + [(p[0], p[1] + 54) for p in wav[::-1]], col, INK, 3)
    # workers at fronts
    for ly, fx, cc, seed in ((880, pr, hexc('#7f93a8'), 0), (1110, ph, TEAL, 1)):
        for j in range(3):
            wx = fx - 30 - j * 46
            hit = (t * 2.5 + j * 0.33 + seed * 0.2) % 1
            arm = -2.6 + 2.0 * ease_in(hit)
            _tiny_worker(img, mid, wx, ly, cc, arm, t, j)
            if hit < 0.12:
                for q in range(4):
                    sparkle(img, mid, wx + 30 + q * 7, ly - 10 - q * 9, 12 * (1 - hit / 0.12))
        # handcar / crane at front
        rect(img, mid, fx - 8, ly - 60, fx + 6, ly, WOOD, INK, 3)
        line(img, mid, (fx, ly - 60), (fx + 70, ly - 90), WOOD, 8)
        line(img, mid, (fx + 70, ly - 90), (fx + 70, ly - 40 + 6 * math.sin(t * 3)), INK, 2)
    dust(img, cam, t, 22, seed=2)
    ctx['wpos'] = (540, 600)

def _tiny_worker(img, cam, x, y, col, arm, t, j):
    limb(img, cam, (x, y - 34), (x - 4, y), col, 9, 2.5)
    limb(img, cam, (x, y - 34), (x + 4, y), col, 9, 2.5)
    rrect(img, cam, x - 9, y - 66, x + 9, y - 30, 5, col, INK, 2.5)
    circle(img, cam, (x, y - 76), 9, SKIN, INK, 2.5)
    poly(img, cam, ellipse_pts(x, y - 82, 11, 4), hexc('#e2c27a'), INK, 2)
    ax = x + math.sin(arm) * 22; ay = y - 60 + math.cos(arm) * 22
    limb(img, cam, (x + 4, y - 60), (ax, ay), col, 6, 2.5)
    line(img, cam, (ax, ay), (ax + math.sin(arm + 1.4) * 18, ay + math.cos(arm + 1.4) * 18), INK, 4)
    rect(img, cam, ax + math.sin(arm + 1.4) * 18 - 6, ay + math.cos(arm + 1.4) * 18 - 5, ax + math.sin(arm + 1.4) * 18 + 6, ay + math.cos(arm + 1.4) * 18 + 5, STEEL_D)


def sc_abyss(img, t, sh, ctx):
    D = ctx['D']
    q = ease_io(t / D)
    scroll = lerp(0, 1900, q)
    hx, hy = handheld(t, 4, 3)
    cam = Cam(1.0, hx, hy - scroll)
    # sky→dark gradient screen-space by depth
    a = lerpc(hexc('#c79a6a'), ABYSS, clamp(q * 1.1))
    b = lerpc(hexc('#6b4a3a'), hexc('#14151f'), q)
    img[:] = vgrad(a, b)
    st = strata(0)
    # walls
    for side in (-1, 1):
        for layer, (f, dark) in enumerate(((0.6, 0.25), (1.0, 0.0))):
            c = Cam(1.0, hx * f, (hy - scroll) * f)
            pts = []
            for i in range(60):
                yy = -200 + i * 70
                depth = clamp((yy) / 3200)
                xw = 200 + 260 * depth + 50 * noise1(i * 0.6, 3 + side + layer * 5) + layer * 60
                pts.append((540 + side * (540 - xw + (90 if layer == 0 else 0)), yy))
            edge = [(540 + side * 900, -200)] + pts + [(540 + side * 900, 4000)]
            for k in range(14):
                y0 = -200 + k * 300
                band = [p for p in edge]
                col = lerpc(st[k % 5], hexc('#1a1b28'), clamp(k / 11) * 0.95)
                col = lerpc(col, INK, dark)
                # draw wall slice as polygon clipped by y band
                sl = [(540 + side * 900, y0)] + [p for p in pts if y0 - 70 <= p[1] <= y0 + 370] + [(540 + side * 900, y0 + 300)]
                if len(sl) > 3:
                    poly(img, c, sl, col)
            polyline(img, c, pts, INK, 4)
            # ledges/cracks
            if layer == 1:
                for k in range(16):
                    yy = 100 + k * 230
                    depth = clamp(yy / 3200)
                    xw = 200 + 260 * depth
                    x_ = 540 + side * (540 - xw)
                    polyline(img, c, [(x_, yy), (x_ + side * 60, yy + 20), (x_ + side * 110, yy + 10)], lerpc(INK, hexc('#000000'), 0.3), 3)
    # mist layers
    for k in range(5):
        my = 700 + k * 380
        mx = 540 + 200 * math.sin(t * 0.6 + k)
        def fm(L, sh_, mx=mx, my=my):
            ellipse(L, sh_(Cam(1.0, hx, hy - scroll * 0.8)), mx, my + scroll * 0.2, 520, 70, hexc('#9aa0b4'))
        alpha_draw(img, fm, 0.22)
    # pebble
    p0 = sh['events']['pebble']
    if t > p0:
        k = t - p0
        sy = 380 + 0.5 * 1400 * k * k * 0.55
        sx = 560 + 30 * math.sin(k * 2)
        sc = max(0.0, 1 - k / 2.6)
        al = clamp(1 - (k - 1.8) / 0.8)
        def fp(L, sh_):
            c = sh_(ID)
            for j in range(4):
                circle(L, c, (sx - j * 2, sy - 18 * j * sc - 10), (10 - j * 2) * sc, hexc('#d9cbb8'))
            circle(L, c, (sx, sy), 28 * sc, hexc('#cdbca6'), INK, 4 * sc)
        alpha_draw(img, fp, al)
    # depth particles
    dust(img, ID, t, 30, hexc('#c9c3cf'), seed=8, speed=-3.0, size=0.8)
    ctx['wpos'] = (540, 600)


def sc_map(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.08, amp=3, seed=4)
    img[:] = vgrad(hexc('#f3e6c8'), hexc('#e7d3a8'))
    # paper fibers
    for k in range(40):
        y = 60 + k * 47
        line(img, ID, (0, y), (W, y + 12 * math.sin(k)), lerpc(hexc('#e7d3a8'), hexc('#d8c191'), 0.4), 2)
    # country blob
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        r = 390 + 70 * noise1(i * 0.5, 2) + 40 * math.sin(3 * a)
        pts.append((540 + r * math.cos(a), 900 + r * 1.25 * math.sin(a)))
    poly(img, cam, [(x + 12, y + 14) for x, y in pts], hexc('#cdb589'))
    poly(img, cam, pts, hexc('#ecd7a8'), INK, 5)
    polyline(img, cam, [(540 + (x - 540) * 1.04, 900 + (y - 900) * 1.04) for x, y in pts], hexc('#b9a175'), 3, True)
    cities = [(300, 620), (760, 560), (860, 900), (700, 1270), (330, 1200), (250, 900), (540, 900)]
    edges = [(6, 0), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]
    for k, (i, j) in enumerate(edges):
        q = ease_out(seg(t, 0.2 + k * 0.22, 0.75 + k * 0.22))
        if q <= 0: continue
        a_, b_ = cities[i], cities[j]
        e = (lerp(a_[0], b_[0], q), lerp(a_[1], b_[1], q))
        line(img, cam, a_, e, INK, 7)
        n = int(math.hypot(e[0] - a_[0], e[1] - a_[1]) / 22)
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]; L_ = math.hypot(dx, dy)
        nx, ny = -dy / L_, dx / L_
        for m in range(1, n):
            px, py = a_[0] + dx / L_ * m * 22, a_[1] + dy / L_ * m * 22
            line(img, cam, (px - nx * 10, py - ny * 10), (px + nx * 10, py + ny * 10), INK, 3)
        if q < 1:
            circle(img, cam, e, 12, GOLD, INK, 3)
    for k, c in enumerate(cities[:-1]):
        pop = back_out(seg(t, 0.1 + k * 0.1, 0.45 + k * 0.1))
        circle(img, cam, c, 18 * pop, GOLD, INK, 4)
    # compass
    cx, cy = 900, 330
    circle(img, cam, (cx, cy), 80, hexc('#efe0bf'), INK, 4)
    ang = t * 0.6 + 0.2 * math.sin(t * 3)
    for k in range(4):
        a = ang + k * math.pi / 2
        poly(img, cam, [(cx + math.cos(a) * 70, cy + math.sin(a) * 70), (cx + math.cos(a + 0.5) * 16, cy + math.sin(a + 0.5) * 16), (cx, cy), (cx + math.cos(a - 0.5) * 16, cy + math.sin(a - 0.5) * 16)], INK if k == 0 else hexc('#b9a175'))
    # trophy at centre
    pop = back_out(seg(t, 0.5, 1.1))
    wob = math.sin(t * 3) * 0.08
    tx, ty = 540, 880
    s = 1.25 * pop
    if s > 0.02:
        def tr(pts): return rot_about([(tx + x * s, ty + y * s) for x, y in pts], tx, ty + 80 * s, wob)
        def glow(L, sh_):
            circle(L, sh_(cam), (tx, ty - 20), 200 * s, hexc('#fff3c0'))
        alpha_draw(img, glow, 0.45)
        cup = ellipse_pts(0, -70, 80, 90, 0, 20, 0, math.pi)
        cup = [(-80, -110), (80, -110)] + [(x, y) for x, y in cup[::-1]][::-1]
        poly(img, cam, tr([(-80, -110), (80, -110), (60, -10), (20, 20), (-20, 20), (-60, -10)]), GOLD, INK, 5)
        for sx in (-1, 1):
            polyline(img, cam, tr([(sx * 78, -95), (sx * 120, -90), (sx * 115, -40), (sx * 62, -25)]), INK, 16)
            polyline(img, cam, tr([(sx * 78, -95), (sx * 120, -90), (sx * 115, -40), (sx * 62, -25)]), GOLD, 8)
        poly(img, cam, tr([(-14, 20), (14, 20), (20, 70), (-20, 70)]), GOLD_D, INK, 5)
        poly(img, cam, tr([(-60, 70), (60, 70), (60, 100), (-60, 100)]), hexc('#5c3d27'), INK, 5)
        g = (t * 0.7) % 1.4
        if g < 1:
            gx = lerp(-70, 70, g)
            polyline(img, cam, tr([(gx, -105), (gx - 30, -10)]), hexc('#fff9dc'), 12)
        for k in range(5):
            ph = (t * 0.8 + k * 0.2) % 1
            a = k * 1.3
            sparkle(img, cam, tx + math.cos(a) * 190 * s, ty - 40 + math.sin(a) * 150 * s, 26 * math.sin(ph * math.pi))
    ctx['wpos'] = (540, 600)


def _ledge_set(img, cam, t, heat=0.0, cool=0.0, rail_y=1500, gaps=True, sky_only=False, ground_col=None, rails=True):
    """medium-shot set: hero standing on a ledge in front of canyon."""
    a, b = sky_cols(heat, cool)
    img[:] = vgrad(a, b)
    far = cam.layer(0.3)
    st = strata(heat, cool)
    for k, (cx, cy, s) in enumerate(((150, 260, 0.9), (820, 380, 0.7))):
        xx = (cx + t * (16 + k * 6)) % 1500 - 200
        cloud(img, far, xx, cy, s, lerpc(hexc('#fbf3e4'), a, 0.15))
    m = list(ridge(31, 24, 60, 700))
    poly(img, far, m + [(1380, 2000), (-300, 2000)], lerpc(st[1], b, 0.45))
    mid = cam.layer(0.6)
    r = list(ridge(32, 24, 40, 980))
    poly(img, mid, r + [(1380, 2000), (-300, 2000)], lerpc(st[3], b, 0.25), INK, 3)
    for k in range(3):
        rr = list(ridge(33 + k, 24, 10, 1060 + k * 70))
        polyline(img, mid, rr, lerpc(st[3], INK, 0.3), 2.5)
    # dark gap (abyss) band below far wall
    poly(img, mid, [(-300, 1240), (1380, 1240), (1380, 2000), (-300, 2000)], lerpc(ABYSS, st[5], 0.25))
    for k in range(2):
        mx = (k * 600 + t * 30) % 1700 - 300
        def fm(L, sh_, mx=mx, k=k):
            ellipse(L, sh_(mid), mx, 1300 + k * 50, 480, 45, hexc('#c9ccd8'))
        alpha_draw(img, fm, 0.2)
    # near ledge (ground)
    gcol = ground_col or lerpc(st[0], hexc('#ffffff'), 0.1)
    edge = [(x, rail_y + 30 + 10 * noise1(x * 0.02, 5)) for x in range(-300, 1400, 40)]
    poly(img, cam, edge + [(1380, 2100), (-300, 2100)], gcol, INK, 4)
    poly(img, cam, [(x, y + 60) for x, y in edge] + [(1380, 2100), (-300, 2100)], lerpc(gcol, st[3], 0.5))
    for k in range(10):
        x = -100 + k * 140
        circle(img, cam, (x + 40 * noise1(k, 9), rail_y + 160 + 50 * noise1(k, 10)), 10 + 6 * (k % 3), lerpc(gcol, INK, 0.25))
    # rail on the ledge (perspective-less side view)
    if not rails: return
    sx = -300
    while sx < 1400:
        rect(img, cam, sx, rail_y + 10, sx + 50, rail_y + 34, WOOD, INK, 3)
        sx += 90
    segs = []
    x = -300
    while x < 1400:
        x2 = x + 300
        segs.append((x, x2 - (12 if gaps else 0)))
        x = x2
    for x0, x1 in segs:
        rect(img, cam, x0, rail_y - 18, x1, rail_y + 10, hexc('#6d757e'), INK, 3)
        line(img, cam, (x0 + 4, rail_y - 11), (x1 - 4, rail_y - 11), hexc('#b9c2ca'), 4)


def sc_hero_intro(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.09, amp=4, seed=5, z0=1.0)
    _ledge_set(img, cam, t, rail_y=1500)
    nod = 0.12 * math.sin(math.pi * seg(t, 1.0, 1.5))
    hero(img, cam, 540, 1490, 9.0, t, pose='clipboard', look=0.6, mouth='smile', nod=nod, blink_seed=1, wind=1.2)
    dust(img, cam, t, 24, seed=5, area=(0, 300, W, 1700))
    # name tag
    q = back_out(seg(t, 0.3, 0.7))
    ctx['wpos'] = (540, 400)


def sc_boss_finger(img, t, sh, ctx):
    D = ctx['D']; fu = sh['events']['furious']
    fury = ease_out(seg(t, fu - 0.2, fu + 0.4))
    cam = base_cam(t, D, push=0.06, amp=4, seed=6)
    if t > fu:
        cam.ox += math.sin(t * 55) * 5 * fury
    _ledge_set(img, cam, t, rail_y=1460)
    # hero at left, worried
    hero(img, cam, 110, 1450, 6.8, t, pose='idle', look=0.4, mouth='neutral' if fury < 0.5 else 'sad', blink_seed=2)
    crouch = 1.0 - ease_out(seg(t, fu, fu + 0.5)) * 0.7
    GX = 380
    boss(img, cam, 820, 1520 + crouch * 40, 8.5, t, pose='point' if fury < 0.5 else 'stand', face=-1, fury=fury,
         mouth='closed', crouch=crouch, shake=fury, look=-1)
    rect(img, cam, -100, 1450, 1300, 1600, lerpc(strata(0)[0], hexc('#ffffff'), 0.1))
    line(img, cam, (-100, 1490), (1300, 1490), INK, 4)
    for x0, x1 in ((-100, GX - 7), (GX + 7, 1300)):
        rect(img, cam, x0, 1442, x1, 1470, hexc('#6d757e'), INK, 3)
        line(img, cam, (x0 + 4, 1449), (x1 - 4, 1449), hexc('#b9c2ca'), 4)
    if fury < 0.5:
        limb(img, cam, (GX, 1405), (GX, 1452), SKIN, 11, 3)
    # highlight ring around gap
    ring = 0.5 + 0.5 * math.sin(t * 5)
    if fury < 0.3:
        polyline(img, cam, ellipse_pts(GX, 1456, 50 + ring * 8, 36 + ring * 6), CREAM, 5)
    dust(img, cam, t, 18, seed=6)
    ctx['wpos'] = (540, 400)


def sc_boss_shout(img, t, sh, ctx):
    D = ctx['D']
    k = t
    cam = base_cam(t, D, push=0.08, amp=3, seed=7, punch=0.08)
    sk = 22 * math.exp(-k * 2.2)
    cam.ox += math.sin(t * 47) * sk; cam.oy += math.cos(t * 39) * sk
    img[:] = vgrad(hexc('#c9844f'), hexc('#7a4a33'))
    # burst lines
    for i in range(18):
        a = i * 2 * math.pi / 18 + t * 0.4
        poly(img, ID, [(540, 760), (540 + math.cos(a) * 1800, 760 + math.sin(a) * 1800), (540 + math.cos(a + 0.12) * 1800, 760 + math.sin(a + 0.12) * 1800)], hexc('#b77446'))
    boss(img, cam, 470, 2900, 20.0, t, pose='shout', face=1, fury=1.0, mouth='shout',
         open_amt=0.6 + 0.4 * abs(math.sin(t * 9)), shake=0.4)
    # spit droplets
    for j in range(10):
        ph = (t * 1.8 + j * 0.13) % 1
        a = -0.9 + j * 0.18
        d = 200 + ph * 500
        circle(img, cam, (700 + math.cos(a) * d, 1250 + math.sin(a) * d * 0.6 + ph * ph * 200), 9 * (1 - ph), hexc('#eaf6fb'))
    ctx['bubble_from'] = (720, 1130)


def sc_hero_still(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.06, amp=3, seed=8)
    _ledge_set(img, cam, t, rail_y=1520)
    # boss stomping off to the right in background
    bx = 760 + t * 260
    stomp = abs(math.sin(t * 7))
    boss(img, cam.layer(0.8), bx, 1360 - stomp * 10, 4.6, t, pose='stand', face=1, fury=0.6, shake=0.3)
    if stomp > 0.95:
        for j in range(3):
            circle(img, cam.layer(0.8), (bx - 30 + j * 30, 1355), 14, hexc('#e8d5b3'))
    hero(img, cam, 470, 1510, 9.2, t, pose='crossed', look=0.2, mouth='firm', wind=0.8, blink_seed=4)
    ein = sh['events']['enemy_in']
    r = 70 * elastic(seg(t, ein, ein + 0.8))
    perfeito(img, cam, 720, 560, r, t, look=(-1, 0.6))
    dust(img, cam, t, 20, seed=8)
    ctx['wpos'] = (640, 400)


def sc_rival_build(img, t, sh, ctx):
    D = ctx['D']; ev = sh['events']
    cam = base_cam(t, D, push=0.05, amp=3, seed=9)
    for st_ in ev['snaps']:
        k = t - st_ - 0.28
        if 0 <= k < 0.2: cam.oy += math.sin(k * 120) * 7 * (1 - k / 0.2)
    _ledge_set(img, cam, t, cool=1.0, rail_y=1236, gaps=False, ground_col=hexc('#b9bec4'), rails=False)
    for k in range(14):
        rect(img, cam, -80 + k * 90, 1236, -30 + k * 90, 1262, WOOD, INK, 3)
    # segments sliding in
    segw = 200
    for i, st_ in enumerate(ev['snaps']):
        x0 = -60 + i * segw
        q = ease_out(seg(t, st_, st_ + 0.28))
        if q <= 0: continue
        off = (1 - q) * 900
        rect(img, cam, x0 + off, 1172, x0 + segw + off, 1236, hexc('#8a96a3'), INK, 5)
        line(img, cam, (x0 + off + 8, 1186), (x0 + segw + off - 8, 1186), hexc('#dfe6ec'), 8)
        line(img, cam, (x0 + off + 8, 1214), (x0 + segw + off - 8, 1214), hexc('#6f7a86'), 6)
        k = t - st_ - 0.28
        if 0 <= k < 0.3:
            for j in range(6):
                a = -math.pi / 2 + (j - 2.5) * 0.4
                d = 20 + k * 300
                sparkle(img, cam, x0 + math.cos(a) * d, 1210 + math.sin(a) * d, 20 * (1 - k / 0.3), hexc('#fff3c9'))
            text(img, 'TUC!', *cam.p(x0, 1090 - k * 80), 'black', 64, hexc('#e6edf3'), 6, NAVY, scale=back_out(k / 0.12), alpha=1 - k / 0.3)
    # seamless highlight sweep
    if t > ev['snaps'][-1] + 0.4:
        g = seg(t, ev['snaps'][-1] + 0.4, ev['snaps'][-1] + 1.0)
        gx = lerp(-60, 1140, g)
        line(img, cam, (gx, 1203), (gx + 120, 1203), hexc('#ffffff'), 8)
    # flag
    fq = ease_out(seg(t, ev['flag'], ev['flag'] + 0.6))
    if t > ev['flag'] - 0.1:
        px = 860
        line(img, cam, (px, 1200), (px, 820), INK, 10)
        fy = lerp(1160, 830, fq)
        wav = [(px + i * 34, fy + 14 * math.sin(t * 8 - i * 0.7) * (i / 6)) for i in range(7)]
        poly(img, cam, wav + [(p[0], p[1] + 120) for p in wav[::-1]], hexc('#7f93a8'), INK, 4)
        text(img, '1º', *cam.p(px + 100, fy + 62 + 6 * math.sin(t * 8 - 2)), 'black', 70, NAVY, 0)
        if 0 < t - ev['flag'] < 0.8:
            k = t - ev['flag']
            for j in range(8):
                a = j * math.pi / 4
                sparkle(img, cam, px + 100 + math.cos(a) * (60 + k * 200), fy + 60 + math.sin(a) * (60 + k * 200), 24 * (1 - k / 0.8), hexc('#fff3c9'))
    ctx['wpos'] = (540, 500)


def sc_rival_train(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.04, amp=2, seed=10)
    canyon(img, cam, t, 0.0, cool=0.35)
    mid = cam.layer(0.7)
    x = lerp(-200, 1500, t / D)
    rails_wide(img, cam, 880, -300, 1400, False, col=hexc('#6f7a86'))
    rails_wide(img, cam, 1110, -300, 1400, True)
    # speed lines
    for j in range(7):
        ph = (t * 2.2 + j * 0.31) % 1
        ly = 760 + j * 18
        def fl(L, sh_, ph=ph, ly=ly):
            line(L, sh_(mid), (x - 1300 + ph * 300, ly), (x - 1100 + ph * 300 + 200, ly), hexc('#ffffff'), 5)
        alpha_draw(img, fl, 0.5 * math.sin(ph * math.pi))
    streamliner(img, mid, x, 882, 0.55, t, cars=3, glint=(t * 0.8) % 1)
    dust(img, cam, t, 20, seed=10)
    ctx['wpos'] = (540, 500)


def sc_hero_train(img, t, sh, ctx):
    D = ctx['D']; ev = sh['events']
    cam = base_cam(t, D, push=0.03, amp=3, seed=11)
    # bounce spring
    b = 0.0
    for ct in ev['clac']:
        k = t - ct
        if k >= 0: b += 26 * math.exp(-k * 9) * abs(math.sin(k * 30))
    cam.oy += b * 0.25
    scroll = t * 420
    a, bb = sky_cols(0.05)
    img[:] = vgrad(a, bb)
    far = Cam(cam.z, cam.ox - scroll * 0.15, cam.oy)
    st = strata(0)
    m = list(ridge(41, 40, 60, 640, -300, 3000))
    poly(img, far, m + [(3000, 2000), (-300, 2000)], lerpc(st[1], bb, 0.45))
    mid = Cam(cam.z, cam.ox - scroll * 0.45, cam.oy)
    r = list(ridge(42, 60, 40, 900, -300, 4000))
    poly(img, mid, r + [(4000, 2000), (-300, 2000)], st[2], INK, 3)
    for k in range(3):
        rr = list(ridge(43 + k, 60, 10, 980 + k * 90, -300, 4000))
        polyline(img, mid, rr, lerpc(st[2], INK, 0.3), 2.5)
    poly(img, ID, [(0, 1290), (W, 1290), (W, H), (0, H)], lerpc(ABYSS, st[5], 0.3))
    near = Cam(cam.z, cam.ox - scroll, cam.oy)
    # trestle + rails
    ry = 1250
    x0 = scroll - 200; x1 = scroll + 1400
    k = math.floor(x0 / 160) * 160
    while k < x1:
        line(img, near, (k, ry + 20), (k + 80, H + 200), WOOD_D, 12)
        line(img, near, (k + 80, ry + 20), (k, H + 200), WOOD_D, 12)
        k += 160
    rect(img, near, x0, ry + 14, x1, ry + 40, WOOD, INK, 3)
    gap_every = 240
    k = math.floor(x0 / gap_every) * gap_every
    while k < x1:
        rect(img, near, k + 8, ry - 22, k + gap_every - 8, ry + 14, hexc('#6d757e'), INK, 3)
        line(img, near, (k + 12, ry - 14), (k + gap_every - 12, ry - 14), hexc('#b9c2ca'), 4)
        k += gap_every
    # train (world x so it stays near center)
    tx = scroll + 760
    stack = steam_train(img, near, tx, ry - 22, 0.95, t, scroll, bounce=b, cars=1)
    smoke_trail(img, near, stack, t, 420, 0.95, rate=6, life=1.4)
    # CLAC words
    for i, ct in enumerate(ev['clac']):
        k = t - ct
        if 0 <= k < 0.5:
            wx = (tx - 60) if i % 2 == 0 else (tx - 330)
            p_ = near.p(wx, ry - 140 - k * 160)
            text(img, 'CLAC', p_[0], p_[1], 'black', 64 if i % 2 == 0 else 56, CREAM, 9, INK,
                 scale=back_out(k / 0.12) * (1.0 if i % 2 == 0 else 0.9), alpha=1 - k / 0.5, rot=(-0.15 if i % 2 else 0.12))
    perfeito(img, cam, 870, 440, 82, t, look=(-0.6, 0.8))
    dust(img, cam, t, 16, seed=11, speed=3)
    ctx['wpos'] = (430, 300)


@functools.lru_cache(maxsize=1)
def newspaper_img():
    from PIL import Image, ImageDraw
    w, h = 880, 1160
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w - 6, h - 6), 10, fill=(244, 236, 216, 255), outline=INK + (255,), width=6)
    f1 = font('serif', 78); f2 = font('serif', 116); f3 = font('semi', 28)
    d.text((w / 2, 70), 'O DIÁRIO DO CÂNION', font=f1, fill=INK + (255,), anchor='mm')
    d.line((40, 120, w - 40, 120), fill=INK + (255,), width=5)
    d.text((w / 2, 145), 'EDIÇÃO EXTRA  ·  5 CENTAVOS', font=f3, fill=INK + (255,), anchor='mm')
    d.line((40, 170, w - 40, 170), fill=INK + (255,), width=3)
    d.text((w / 2, 260), 'A LINHA DO', font=f2, fill=INK + (255,), anchor='mm')
    d.text((w / 2, 380), 'CLAC-CLAC', font=f2, fill=INK + (255,), anchor='mm')
    # illustration box
    d.rectangle((60, 460, w - 60, 840), outline=INK + (255,), width=5, fill=(232, 222, 196, 255))
    # sketch train bouncing
    for k in range(3):
        x = 140 + k * 220; y = 700 - (40 if k == 1 else 0)
        d.rounded_rectangle((x, y - 110, x + 200, y), 16, outline=INK + (255,), width=6)
        d.ellipse((x + 20, y - 20, x + 70, y + 30), outline=INK + (255,), width=6)
        d.ellipse((x + 130, y - 20, x + 180, y + 30), outline=INK + (255,), width=6)
        for j in range(3):
            d.arc((x + 40 + j * 40, y - 190, x + 80 + j * 40, y - 140), 200, 340, fill=INK + (255,), width=4)
    d.line((80, 760, w - 80, 760), fill=INK + (255,), width=5)
    d.text((w / 2, 520), 'clac!   clac!   clac!', font=font('bold_it', 44), fill=INK + (255,), anchor='mm')
    # columns
    for c in range(3):
        x0 = 60 + c * 260
        for r in range(9):
            ln = 200 if r % 4 != 3 else 120
            d.rectangle((x0, 880 + r * 28, x0 + ln, 892 + r * 28), fill=(160, 150, 130, 255))
    return np.array(im)


def sc_newspaper(img, t, sh, ctx):
    D = ctx['D']
    img[:] = vgrad(hexc('#3a2e26'), hexc('#1f1814'))
    for i in range(16):
        a = i * 2 * math.pi / 16 - t * 0.5
        poly(img, ID, [(540, 900), (540 + math.cos(a) * 1800, 900 + math.sin(a) * 1800), (540 + math.cos(a + 0.14) * 1800, 900 + math.sin(a + 0.14) * 1800)], hexc('#4a3a30'))
    land = sh['events']['land']
    q = seg(t, 0.0, land)
    rot = (1 - ease_out(q)) * 4 * math.pi - 0.06
    sc = 0.1 + 0.9 * back_out(q) + 0.05 * seg(t, land, D)
    # Perfeito peeks over the top edge (drawn before paper)
    pk = ease_out(seg(t, land + 0.5, land + 1.1))
    ny = 960 - 1160 * sc / 2
    perfeito(img, ID, 760, ny + 110 - pk * 150, 95, t, look=(-0.8, 0.9))
    blit_rgba(img, newspaper_img(), 540, 960 + (1 - ease_out(q)) * 400, sc, 1.0, rot)
    if t > land:
        k = t - land
        for j in range(10):
            a = j * 0.63
            d = 500 + k * 400
            circle(img, ID, (540 + math.cos(a) * d, 960 + math.sin(a) * d * 1.3), 10 * max(0, 1 - k * 2), hexc('#e8dcc4'))
    ctx['wpos'] = (540, 150)


def sc_station(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.04, amp=3, seed=13)
    # top half: rival platform (cool), bottom: hero platform (warm, empty)
    img[:960] = vgrad(hexc('#b7c4d0'), hexc('#dde4ea'), 960)
    img[960:] = vgrad(hexc('#e9c995'), hexc('#d9ae74'), 960)
    top = cam
    # roof & sign
    poly(img, top, [(-100, 80), (1180, 80), (1180, 150), (-100, 150)], hexc('#5d6b7c'), INK, 4)
    rrect(img, top, 250, 180, 830, 270, 10, hexc('#34405a'), INK, 4)
    text(img, 'EXPRESSO SILENCIOSO', *top.p(540, 225), 'black', 44, hexc('#e6edf3'), 0)
    poly(img, top, [(-100, 820), (1180, 820), (1180, 960), (-100, 960)], hexc('#8f9aa6'), INK, 4)
    # queue of people
    for i in range(14):
        x = 1100 - i * 78 + 14 * math.sin(t * 2 + i) + t * 30
        h_ = 230 + 50 * ((i * 37) % 5) / 4
        bob = abs(math.sin(t * 4 + i * 0.7)) * 8
        col = lerpc(hexc('#4d5a6c'), hexc('#6c7a8c'), (i % 3) / 2)
        rrect(img, top, x - 28, 820 - h_ + 60 - bob, x + 28, 820, 18, col, INK, 3)
        circle(img, top, (x, 820 - h_ + 30 - bob), 30, col, INK, 3)
        if i % 3 == 0:
            poly(img, top, [(x - 40, 820 - h_ + 10 - bob), (x + 40, 820 - h_ + 10 - bob), (x + 26, 820 - h_ - bob), (x - 26, 820 - h_ - bob)], INK)
            rect(img, top, x - 22, 820 - h_ - 40 - bob, x + 22, 820 - h_ - bob, INK)
        if i % 4 == 1:
            rrect(img, top, x + 26, 760, x + 70, 815, 6, hexc('#7a5234'), INK, 3)
    line(img, ID, (0, 960), (W, 960), INK, 8)
    # bottom: hero platform
    poly(img, cam, [(-100, 1000), (1180, 1000), (1180, 1060), (-100, 1060)], hexc('#7a5234'), INK, 4)
    rrect(img, cam, 290, 1085, 790, 1160, 10, GREEN, INK, 4)
    text(img, 'LINHA DO CLAC-CLAC', *cam.p(540, 1122), 'black', 40, CREAM, 0)
    fy = 1790
    poly(img, cam, [(-100, fy), (1180, fy), (1180, 1990), (-100, 1990)], hexc('#b98b55'), INK, 4)
    u = 5.2
    seat = fy - 44 * u
    rect(img, cam, 80, seat, 520, seat + 26, WOOD, INK, 4)
    for lx in (110, 490):
        rect(img, cam, lx - 10, seat + 26, lx + 10, fy, WOOD_D, INK, 3)
    rect(img, cam, 80, seat - 150, 520, seat - 126, WOOD, INK, 4)
    for lx in (110, 490):
        rect(img, cam, lx - 8, seat - 150, lx + 8, seat, WOOD_D, INK, 3)
    hero(img, cam, 250, fy, u, t, pose='sit', head_down=0.9, mouth='sad', slump=1.0, blink_seed=6, wind=0.2)
    # tumbleweed
    tw = lerp(-200, 1300, t / D)
    by = fy - 55 - abs(math.sin(t * 5)) * 70
    for k in range(7):
        a = t * 6 + k * 0.9
        polyline(img, cam, ellipse_pts(tw, by, 60, 54, a, 14), hexc('#8b6b42'), 5, True)
    perfeito(img, cam, 840, 1480, 100, t, look=(-1, 0.5))
    ctx['wpos'] = (560, 1225)


def sc_summer(img, t, sh, ctx):
    D = ctx['D']
    heat = lerp(0.05, 0.55, ease_io(t / D))
    cam = base_cam(t, D, push=0.05, amp=3, seed=14)
    sy = lerp(900, 420, ease_out(t / D))
    canyon(img, cam, t, heat, sun=(560, sy, 190), birds=False)
    rails_wide(img, cam, 880, -300, 1400, False, col=hexc('#6f7a86'))
    rails_wide(img, cam, 1110, -300, 1400, True)
    # rotating rays
    far = cam.layer(0.35)
    def rays(L, sh_):
        c = sh_(far)
        for i in range(12):
            a = i * math.pi / 6 + t * 0.3
            poly(L, c, [(560, sy), (560 + math.cos(a) * 900, sy + math.sin(a) * 900), (560 + math.cos(a + 0.12) * 900, sy + math.sin(a + 0.12) * 900)], hexc('#fff3c9'))
    alpha_draw(img, rays, 0.22 * seg(t, 0.2, 1.0))
    shimmer(img, 700, 1300, 3 + 3 * seg(t, 0.5, D), t)
    dust(img, cam, t, 20, hexc('#fff0cf'), seed=14)
    ctx['wpos'] = (540, 500)


def sc_boss_smug(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.07, amp=3, seed=18)
    _ledge_set(img, cam, t, heat=0.7, rail_y=1560)
    rock = math.sin(t * 4.5)
    boss(img, cam, 540 + rock * 8, 1560, 10.5, t, pose='crossed', face=1, mouth='grin', lean=rock * 0.25, sweat=1.0, look=0.5)
    # "hmpf" puffs
    for j in range(2):
        ph = (t * 1.2 + j * 0.5) % 1
        circle(img, cam, (700 + ph * 90, 640 - ph * 60), 16 * (1 - ph) + 4, hexc('#fff6e6'), INK, 2)
    shimmer(img, 1100, 1350, 2.5, t)
    dust(img, cam, t, 16, hexc('#fff0cf'), seed=18)


def sc_boss_mock(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.1, amp=3, seed=19)
    _ledge_set(img, cam, t, heat=0.75, rail_y=1560)
    # darken
    dark = np.full_like(img, hexc('#2a1a14'))
    cv2.addWeighted(img, 0.62, dark, 0.38, 0, dst=img)
    wa = sh['events']['whisper_at']
    grow = ease_out(seg(t, 0, wa + 0.4))
    r = lerp(170, 320, grow) * (1 + 0.04 * math.sin(t * 6))
    perfeito(img, cam, 220, 780, r, t, look=(0.4, 0.8), mood='grin')
    hero(img, cam, 230, 1560, 6.6, t, pose='down', head_down=1.0, mouth='sad', slump=1.0, blink_seed=7, wind=0.3)
    lean = 0.5 + 0.3 * ease_out(seg(t, 0, 0.6))
    boss(img, cam, 870, 1560, 8.6, t, pose='lean', face=-1, mouth='grin', lean=lean, sweat=0.6, look=-1)
    ctx['wpos'] = (540, 1745)
    ctx['bubble_from'] = (720, 640)


def sc_rival_heat(img, t, sh, ctx):
    D = ctx['D']
    cam = base_cam(t, D, push=0.08, amp=3, seed=20)
    _ledge_set(img, cam, t, heat=0.8, rail_y=1236, gaps=False, ground_col=hexc('#c9b9a4'), rails=False)
    a = 0.6 + 2.2 * seg(t, 0, D)
    # vibrating cold rail strip
    for k in range(14):
        rect(img, cam, -80 + k * 90, 1236, -30 + k * 90, 1262, WOOD, INK, 3)
    for x in range(-100, 1200, 200):
        dy = math.sin(t * 60 + x) * a
        rect(img, cam, x, 1172 + dy, x + 200, 1236 + dy, hexc('#8a96a3'), INK, 5)
        line(img, cam, (x + 8, 1186 + dy), (x + 192, 1186 + dy), lerpc(hexc('#dfe6ec'), hexc('#ffd7a8'), 0.6), 8)
    # sun glare
    far = cam.layer(0.3)
    def glow(L, sh_):
        circle(L, sh_(far), (860, 330), 260, hexc('#fff3c9'))
    alpha_draw(img, glow, 0.5)
    circle(img, far, (860, 330), 130, hexc('#fff8e6'))
    # creak marks
    for j in range(3):
        ph = (t * 1.3 + j * 0.33) % 1
        x = 200 + j * 330
        polyline(img, cam, [(x - 50, 1120 - ph * 70), (x - 17, 1145 - ph * 70), (x + 17, 1120 - ph * 70), (x + 50, 1145 - ph * 70)], CREAM, 9)
        text(img, 'nhéééc', *cam.p(x, 1060 - ph * 70), 'xbold', 40, CREAM, 6, INK, alpha=math.sin(ph * math.pi))
    shimmer(img, 800, 1400, 4 + 4 * seg(t, 0, D), t)
    dust(img, cam, t, 18, hexc('#fff0cf'), seed=20)
    ctx['wpos'] = (540, 500)


def sc_rival_joint(img, t, sh, ctx):
    D = ctx['D']; ev = sh['events']
    q = seg(t, 0, D)
    cam = base_cam(t, D, push=0.1, amp=3, seed=21)
    sk = 3 + 12 * q
    cam.ox += math.sin(t * 53) * sk; cam.oy += math.cos(t * 41) * sk * 0.7
    a, b = sky_cols(0.85)
    img[:] = vgrad(a, b)
    far = cam.layer(0.3)
    st = strata(0.85)
    r = list(ridge(9, 20, 60, 520))
    poly(img, far, r + [(1380, 1400), (-300, 1400)], lerpc(st[1], b, 0.55))
    paste_gravel(img, 1180, 0.8, cam.oy * 0.3)
    for sx in (90, 860):
        rrect(img, cam, sx - 110, 1150, sx + 110, 1250, 8, WOOD, INK, 4)
    bump = 70 * ease_in(q) + 6 * math.sin(t * 9) * q
    rail_side_big(img, cam, 1000, -200, 1300, 0, 540, 0.8, bump, 1.5 + 3 * q, t, col=hexc('#8a96a3'))
    # bolts popping
    for i, bt in enumerate(ev['bolts']):
        k = t - bt
        bx0 = (430, 650, 590)[i]
        if k >= 0:
            bx = bx0 + (-1) ** i * k * 500
            by = 1100 - bump * 0.85 - (900 * k - 0.5 * 3000 * k * k)
            if by < 1900:
                poly(img, cam, ellipse_pts(bx, by, 13, 13, k * 20, 6), STEEL_L, INK, 3)
            if k < 0.3:
                for j in range(6):
                    aa = j * 1.05
                    sparkle(img, cam, bx0 + math.cos(aa) * (20 + k * 260), 1100 - bump + math.sin(aa) * (20 + k * 200), 18 * (1 - k / 0.3), hexc('#fff3c9'))
    # stress lines
    for j in range(4):
        ph = (t * 2 + j * 0.25) % 1
        polyline(img, cam, [(540 - 200 - ph * 80, 940 - bump), (540 - 230 - ph * 80, 900 - bump)], INK, 5)
        polyline(img, cam, [(540 + 200 + ph * 80, 940 - bump), (540 + 230 + ph * 80, 900 - bump)], INK, 5)
    shimmer(img, 700, 1200, 3, t)
    ctx['wpos'] = (540, 500)


def sc_hottest(img, t, sh, ctx):
    D = ctx['D']; bt = sh['events']['burst']
    cam = base_cam(t, D, push=0.08, amp=3, seed=22)
    if 0 <= t - bt < 0.4:
        k = t - bt; cam.ox += math.sin(k * 90) * 16 * (1 - k / 0.4)
    img[:] = vgrad(hexc('#fff3cc'), hexc('#fffdf5'))
    far = cam.layer(0.4)
    pul = 1 + 0.05 * math.sin(t * 6)
    def glow(L, sh_):
        circle(L, sh_(far), (540, 520), 430 * pul, hexc('#ffe9a3'))
    alpha_draw(img, glow, 0.55)
    for i in range(16):
        a = i * math.pi / 8 + t * 0.5
        poly(img, far, [(540 + math.cos(a) * 260, 520 + math.sin(a) * 260), (540 + math.cos(a + 0.09) * 520 * pul, 520 + math.sin(a + 0.09) * 520 * pul), (540 + math.cos(a - 0.09) * 520 * pul, 520 + math.sin(a - 0.09) * 520 * pul)], hexc('#ffe39a'))
    circle(img, far, (540, 520), 240 * pul, hexc('#fffbe8'))
    st = strata(1.0)
    r = list(ridge(9, 20, 60, 1250))
    poly(img, far, r + [(1380, 2400), (-300, 2400)], lerpc(st[1], hexc('#fff3cc'), 0.4))
    # big thermometer centre
    lv = lerp(0.85, 1.08, ease_in(seg(t, 0, bt)))
    thermometer(img, cam, 540, 700, 1460, min(lv, 1.0), t, scale=1.6, cracked=ease_out(seg(t, bt, bt + 0.15)))
    if t > bt:
        k = t - bt
        for j in range(14):
            a = -math.pi / 2 + (j - 6.5) * 0.22
            d = k * (500 + 60 * (j % 4))
            x = 540 + math.cos(a) * d; y = 700 + math.sin(a) * d + 0.5 * 2400 * k * k
            if j % 2:
                circle(img, cam, (x, y), 14 * max(0.2, 1 - k), RED, INK, 2)
            else:
                poly(img, cam, rot_about([(x - 12, y - 6), (x + 12, y - 2), (x, y + 12)], x, y, k * 12), hexc('#e8f4f8'), INK, 2)
        text(img, 'PING!', *cam.p(540, 560 - k * 60), 'black', 70, CREAM, 9, INK, scale=back_out(k / 0.15), alpha=clamp(1 - (k - 0.4) / 0.4))
    shimmer(img, 0, H, 3.5, t)
    ctx['meter_hidden'] = True
    ctx['wpos'] = (540, 500)


def sc_snake(img, t, sh, ctx):
    D = ctx['D']
    q = seg(t, 0, D)
    cam = base_cam(t, D, push=0.1, amp=3, seed=24)
    sk = 2 + 10 * q
    cam.ox += math.sin(t * 47) * sk; cam.oy += math.cos(t * 37) * sk * 0.6
    canyon(img, cam, t, 0.95, birds=False)
    amp = 70 * ease_io(seg(t, 0.2, 3.0))
    def wave(x):
        d = (x - 620) / 230
        return -amp * math.exp(-d * d) * math.sin((x - 620) / 75) * 1.4
    rails_wide(img, cam, 880, -300, 1400, False, wave=wave, col=hexc('#7a8692'), tremble=1.5 * q, t=t)
    rails_wide(img, cam, 1110, -300, 1400, True)
    mid = cam.layer(0.7)
    # train approaching from left
    tx = lerp(-80, 380, ease_out(seg(t, 0.4, D)))
    streamliner(img, mid, tx, 882, 0.5, t, cars=2)
    # popping sleepers & dust
    for j in range(5):
        ph = (t * 1.5 + j * 0.2) % 1
        x = 520 + j * 50
        y = 880 + wave(x) - ph * 120
        def fd(L, sh_, x=x, y=y, ph=ph):
            circle(L, sh_(mid), (x, y), 14 + ph * 30, hexc('#e8d5b3'))
        alpha_draw(img, fd, (1 - ph) * 0.7 * q)
    shimmer(img, 600, 1300, 4, t)
    ctx['wpos'] = (540, 500)


def sc_split_end(img, t, sh, ctx):
    D = ctx['D']; fr = sh['events']['freeze']
    tf = min(t, fr)
    # ---- top half (rival, freezes) ----
    top = np.zeros_like(img)
    camT = base_cam(tf, D, push=0.05, amp=3, seed=25)
    camT.oy -= 380
    canyon(top, camT, tf, 0.9, birds=False)
    amp = 70
    def wave(x):
        d = (x - 620) / 230
        return -amp * math.exp(-d * d) * math.sin((x - 620) / 75) * 1.4
    rails_wide(top, camT, 880, -300, 1400, False, wave=wave, col=hexc('#7a8692'))
    mid = camT.layer(0.7)
    tx = lerp(380, 470, ease_out(tf / fr))
    streamliner(top, mid, tx, 882, 0.5, tf, cars=2)
    for j in range(8):
        ph = (tf * 3 + j * 0.125) % 1
        sparkle(top, mid, tx - 40 - ph * 120, 870 - ph * 40, 18 * (1 - ph), hexc('#fff3c9'))
    if t >= fr:
        g = cv2.cvtColor(top, cv2.COLOR_RGB2GRAY)
        g3 = cv2.merge([g, g, g])
        k = ease_out(seg(t, fr, fr + 0.25))
        cv2.addWeighted(top, 1 - 0.85 * k, g3, 0.85 * k, 0, dst=top)
    img[:952] = top[380:380 + 952] if False else top[0:952]
    # ---- bottom half (hero line, golden, smooth) ----
    bot = np.zeros_like(img)
    camB = base_cam(t, D, push=0.05, amp=2, seed=26)
    _ledge_set(bot, camB, t, heat=0.55, rail_y=1500, gaps=False)
    trx = lerp(-200, 1500, t / D)
    stack = steam_train(bot, camB, trx, 1482, 0.62, t, trx * 1.6, 0.0, cars=1)
    smoke_trail(bot, camB, stack, t, 300, 0.62, rate=5, life=1.6)
    up = ease_out(seg(t, 0.6, 1.6))
    hero(bot, camB, 180, 1680, 5.2, t, pose='idle', head_down=1 - up, mouth='smile' if up > 0.6 else 'neutral', look=0.8, blink_seed=9, wind=0.6)
    r = lerp(60, 26, ease_out(seg(t, 0.3, 2.0)))
    perfeito(bot, camB, 300, 1150, r, t, look=(-1, 0.3))
    img[968:] = bot[968:]
    img[952:968] = INK
    ctx['meter_hidden'] = True


def sc_title(img, t, sh, ctx):
    D = ctx['D']; pt = sh['events']['punch']
    cam = base_cam(t, D, push=0.03, amp=2, seed=27, punch=0.0)
    if 0 <= t - pt < 0.3:
        k = t - pt; cam.ox += math.sin(k * 90) * 12 * (1 - k / 0.3)
    img[:] = vgrad(hexc('#211d22'), hexc('#141217'))
    dust(img, ID, t, 34, hexc('#5a4f48'), seed=27, speed=0.6)
    # rail motif with gaps
    y = 1180
    for k in range(5):
        x0 = 90 + k * 182
        rect(img, cam, x0, y, x0 + 170, y + 20, hexc('#6d757e'), None)
        line(img, cam, (x0 + 4, y + 4), (x0 + 166, y + 4), hexc('#b9c2ca'), 3)
    coin(img, cam, 90 + 182 * 2 + 176, y - 34, 34, t, 0.0, 1.0)
    word = 'FOLGA'
    fnt = font('black', 210)
    total = sum(fnt.getlength(ch) for ch in word) + 30 * (len(word) - 1)
    x = 540 - total / 2
    for i, ch in enumerate(word):
        wch = fnt.getlength(ch)
        q = seg(t, 0.05 + i * 0.09, 0.45 + i * 0.09)
        yy = lerp(-200, 820, ease_out(q))
        if q >= 1:
            k = t - (0.45 + i * 0.09)
            yy = 820 - abs(math.sin(k * 14)) * 30 * math.exp(-k * 6)
        if q > 0:
            text(img, ch, *cam.p(x + wch / 2, yy), 'black', 210, CREAM, 0)
        x += wch + 30
    sa = ease_out(seg(t, 0.8, 1.2))
    text(img, 'pareciam falhas. eram folgas.', *cam.p(540, 1010), 'semi_it', 54, lerpc(hexc('#211d22'), hexc('#d9cfc4'), sa), 0)
    if t > pt:
        k = t - pt
        sc = lerp(1.7, 1.0, ease_out(k / 0.18))
        text(img, 'quem não deixa espaço, entorta.', *cam.p(540, 1330), 'black', 62, RED, 0, scale=sc, alpha=clamp(k / 0.08), maxw=960)
    perfeito(img, cam, 930, 1700, 34, t, look=(-1, -0.5))


SCENES = {
    'rail_close': sc_rail_close, 'canyon_race': sc_canyon_race, 'abyss': sc_abyss, 'map': sc_map,
    'hero_intro': sc_hero_intro, 'boss_finger': sc_boss_finger, 'boss_shout': sc_boss_shout,
    'hero_still': sc_hero_still, 'rival_build': sc_rival_build, 'rival_train': sc_rival_train,
    'hero_train': sc_hero_train, 'newspaper': sc_newspaper, 'station': sc_station, 'summer': sc_summer,
    'boss_smug': sc_boss_smug, 'boss_mock': sc_boss_mock, 'rival_heat': sc_rival_heat,
    'rival_joint': sc_rival_joint, 'hottest': sc_hottest, 'snake': sc_snake, 'split_end': sc_split_end,
    'title': sc_title,
}
