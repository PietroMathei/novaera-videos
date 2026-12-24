"""TITO – the series mascot / narrator. Same look in every episode = instant recognition in the first second.

Signature (never change):
  • big curly cowlick that bounces (the 'antena') – readable as a silhouette even tiny
  • orange hoodie with a yellow star patch on the chest, yellow sneakers
  • freckles + gap-tooth smile, round eyes with a double highlight
  • little blue notebook ('caderno de observações') sticking out of the pocket – he writes down the rules of each city
Signature moves for the hook: 'apresenta' (pops in, points to the city behind him), 'segredo' (hand by the mouth, leans in),
'choque' (hands on face), 'anota' (writes in the notebook).
"""
import math
from gfx import *
from chibi import chibi, emo_star

TITO = dict(skin='media', hair='spiky', hair_col='castanho', shirt='#f08a3c', pants='#3d4f7a', shoes='#f3c64b',
            outfit='hoodie', kid=True, blink_seed=1, shade=True)
ORANGE = hexc('#f08a3c'); STAR = hexc('#ffd84a'); NOTE = hexc('#3f63b8')

def tito(img, cam, x, y, s, t, expr='happy', pose='idle', look=(0.0, 0.0), talk=False, move=None, **kw):
    """move: None | 'apresenta' | 'segredo' | 'choque' | 'anota' (overrides pose with the signature gestures)."""
    o = dict(TITO); o.update(kw)
    if move == 'apresenta': pose = 'point'; expr = expr if expr != 'idle' else 'happy'
    elif move == 'segredo': pose = 'think'; expr = 'smug'
    elif move == 'choque': pose = 'hands_face'; expr = 'shock'
    elif move == 'anota': pose = 'hold'; expr = 'determined'
    a = chibi(img, cam, x, y, s, t, expr=expr, pose=pose, look=look, talk=talk, **o)
    ret = a
    if 'raw' in a: cam = a['cam']; a = a['raw']       # desenha topete e estrela no corpo deformado
    hx, hy = a['head']; R = a['r']; cx, cy = a['chest']
    # star patch
    emo_star(img, cam, cx - 18 * s, cy + 6 * s, 22 * s)
    # notebook in pocket
    if move != 'anota':
        rrect(img, cam, cx + 22 * s, cy + 40 * s, cx + 50 * s, cy + 78 * s, 4 * s, NOTE, INK, 3 * s)
        line(img, cam, (cx + 26 * s, cy + 46 * s), (cx + 46 * s, cy + 46 * s), CREAM, 2 * s)
    else:
        hl, hr = a['hands']
        mx, my = (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2
        rrect(img, cam, mx - 46 * s, my - 60 * s, mx + 46 * s, my + 10 * s, 6 * s, NOTE, INK, 4 * s)
        rect(img, cam, mx - 38 * s, my - 52 * s, mx + 38 * s, my + 2 * s, CREAM)
        for k in range(3): line(img, cam, (mx - 30 * s, my - 40 * s + k * 14 * s), (mx - 30 * s + (30 + 20 * math.sin(t * 9 + k)) * s, my - 40 * s + k * 14 * s), INK, 2.5 * s)
        line(img, cam, (hr[0], hr[1]), (hr[0] + 18 * s, hr[1] - 40 * s), hexc('#f3c64b'), 6 * s)
    # freckles
    for sx in (-1, 1):
        for k in range(3):
            circle(img, cam, (hx + sx * R * (0.48 + 0.09 * k) + R * 0.05, hy + R * (0.3 + 0.05 * (k % 2))), R * 0.035, lerpc(hexc('#c27d55'), INK, 0.2))
    # gap tooth when smiling/laughing
    if expr in ('happy', 'laugh', 'smug') or talk:
        rect(img, cam, hx - R * 0.03, hy + R * 0.5, hx + R * 0.05, hy + R * 0.6, CREAM) if expr == 'laugh' else None
    # signature cowlick: a big '?' curl (curiosity). On discoveries (shock/starstruck/excl=True) it snaps into a '!'
    from chibi import HAIRC
    hc = hexc(HAIRC['castanho'])
    excl = kw.get('excl', expr in ('shock', 'starstruck', 'scared'))
    wob = math.sin(t * 3.1) * 0.09 + 0.45 * math.sin(t * 13) * math.exp(-t * 3.2) + 0.06 * math.sin(t * 22) * math.exp(-((t % 2.5) * 3))
    bx, by = hx + R * 0.05, hy - R * 1.02
    if not excl:
        pts = [(bx, by)]
        for k in range(1, 26):
            u = k / 25
            if u < 0.35:
                pts.append((bx - R * 0.05 * u / 0.35, by - R * 0.55 * u / 0.35))
            else:
                v = (u - 0.35) / 0.65
                ang = math.pi + v * 4.0 + wob
                cxq, cyq = bx + R * 0.18, by - R * 0.85
                rr = R * (0.32 - 0.06 * v)
                pts.append((cxq + math.cos(ang) * rr, cyq + math.sin(ang) * rr))
        polyline(img, cam, pts, INK, 30 * s); polyline(img, cam, pts, hc, 18 * s)
        polyline(img, cam, pts[3:12], lerpc(hc, CREAM, 0.35), 5 * s)
    else:
        top = (bx + R * 0.02 * math.sin(t * 30), by - R * 1.05)
        polyline(img, cam, [(bx, by), top], INK, 32 * s); polyline(img, cam, [(bx, by), top], hc, 20 * s)
        circle(img, cam, (bx, by - R * 1.3), R * 0.11, hc, INK, 5 * s)
        for k in range(3):
            a_ = -math.pi / 2 + (k - 1) * 0.6
            line(img, cam, (top[0] + math.cos(a_) * R * 0.25, top[1] + math.sin(a_) * R * 0.25), (top[0] + math.cos(a_) * R * 0.45, top[1] + math.sin(a_) * R * 0.45), STAR, 6 * s)
    return ret

# ---------------- the hook template ----------------
def hook(img, t, D, rule_draw, title='NESTA CIDADE', bg=None, flip=1.2):
    """First ~2 s of every episode:
       0.00–0.25  Tito pops in (squash/stretch) in a close-up, looking at camera
       0.25–flip  'apresenta': points back at the city, cowlick bounces, title tag pops; slow push-in
       flip–+0.3  zoom-blur whip into rule_draw(img, t_rule) – the rule of the city, already visible
    rule_draw(img, tl) must paint the full frame. bg(img, cam, t) paints the backdrop behind Tito (default: dusk skyline)."""
    from lib_look import push_in
    import lib_fx as fx, lib_fx3 as fx3
    if t < flip:
        cam = push_in(t, flip + 1.0, 0.05, 540, 1000)
        if bg: bg(img, cam, t)
        else:
            from biblioteca import SETS
            SETS['cidade'](img, cam, t)
        pop = back_out(clamp(t / 0.25), 2.4)
        sq = 1 + 0.12 * math.sin(clamp(t / 0.3) * math.pi)
        c2 = Cam(cam.z * pop, cam.ox, cam.oy, 540, 1700)
        tito(img, c2, 540, 2050, 3.2 * sq, t, expr='happy', talk=t > 0.25, move='apresenta' if t > 0.25 else None, look=(-0.3, -0.2))
        if t > 0.3: fx.tag(img, cam, 540, 330, title, back_out(clamp((t - 0.3) / 0.25)) + 0.001, col='#2f3157')
        if t > flip - 0.25: fx3.zoom_blur(img, (t - (flip - 0.25)) / 0.25, 540, 900)
    else:
        tl = t - flip
        rule_draw(img, tl)
        if tl < 0.3: fx3.zoom_blur(img, 1 - tl / 0.3, 540, 900)
