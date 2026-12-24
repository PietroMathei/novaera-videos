"""CHIBI – big-head character rig in the style of the viral 'Nesta cidade' references.

chibi(img, cam, x, y, s, t, **opts)  -> dict with anchor points (head, chest, hands, mouth)
  x, y   : feet position (world px). s: scale (s=1 -> ~520 px tall, head radius 92 px)
  opts   : see DEFAULTS below. Everything is parametric, so combinations are practically endless.
"""
import math
import numpy as np
from gfx import *

SKINS = {'clara': '#f6cfae', 'media': '#e5a77f', 'morena': '#c27d55', 'escura': '#8a5235', 'parda': '#d49a6a', 'palida': '#fbe3d0', 'oliva': '#c9a27a'}
HAIRC = {'preto': '#2b2320', 'castanho': '#5a3a26', 'loiro': '#e5b84f', 'ruivo': '#c4572e', 'grisalho': '#c9c6c1', 'branco': '#eeebe6', 'azul': '#3a5bb0'}
HAIRS = ['spiky', 'curly', 'bun', 'bald', 'pony', 'cap', 'long', 'afro', 'side', 'buzz', 'pigtails', 'bangs', 'mohawk', 'braids', 'wavy', 'topknot', 'mullet', 'beanie']
EXPRS = ['neutral', 'happy', 'laugh', 'sad', 'cry', 'scared', 'angry', 'love', 'sleep', 'shock', 'smug', 'wink', 'determined', 'worried', 'cringe', 'evil', 'dizzy', 'embarrassed', 'cry_laugh', 'starstruck']
POSES = ['idle', 'wave', 'point', 'hands_face', 'arms_up', 'cross', 'hold', 'sit', 'walk', 'run', 'think', 'shrug', 'hug', 'facepalm', 'cheer', 'dance', 'pray', 'jump', 'salute', 'phone']
HATS = [None, 'bone', 'palha', 'coroa', 'capacete', 'chef', 'gorro', 'festa', 'cartola', 'formatura']
OUTFITS = [None, 'hoodie', 'terno', 'escolar', 'jaleco', 'macacao', 'time', 'xadrez']

DEFAULTS = dict(skin='media', hair='spiky', hair_col='castanho', shirt='#3fa7b0', pants='#d9c49a', shoes='#2b2320',
                expr='neutral', pose='idle', look=(0.0, 0.0), face=0.0, blink_seed=0, talk=False, blush=0.0,
                glasses=False, mustache=False, beard=False, age=0.0, tears=0.0, sweat=0.0, kid=False, dress=False,
                stripes=None, apron=None, sash=None, badge=None, alpha=1.0, wobble=1.0, hold_item=None, mood_fx=True, hat=None, outfit=None, plaque=None, shade=True)

def _c(v): return hexc(v) if isinstance(v, str) else v

# ---- fluidez (dez/2026) ----
MOUTH = None      # 0..1: abertura da boca vinda do volume da voz (o render.py preenche a cada quadro); None = boca automática
FLUID = True      # False volta ao movimento antigo
def _settle(t, d=0.42):
    """0->1 com leve passada do ponto e acomodação: os braços CHEGAM na pose em vez de nascer nela."""
    return back_out(clamp(t / d), 1.25) if FLUID else 1.0
def _lid(t, seed):
    """piscada com a pálpebra descendo e subindo (1 = aberto, 0 = fechado)."""
    u = (t + seed * 0.71 + 1.0) % 3.3
    return 1 - math.sin(math.pi * u / 0.2) if u < 0.2 else 1.0
def _boca(t):
    if MOUTH is not None: return MOUTH
    return clamp(0.5 + 0.38 * math.sin(t * 15) + 0.22 * math.sin(t * 9.3 + 1))

def _hl(img, cam, a, b, col, w, side=-1):
    """soft highlight stripe along a limb (cel shading like the references)."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L * side, dx / L * side
    o = w * 0.22
    line(img, cam, (a[0] + nx * o + dx * 0.12, a[1] + ny * o + dy * 0.12), (b[0] + nx * o - dx * 0.12, b[1] + ny * o - dy * 0.12), lerpc(col, CREAM, 0.32), max(1.5, w * 0.2))

def chibi(img, cam, x, y, s, t, up=0.0, squash=0.0, lean=0.0, sombra=True, **o):
    """boneco com peso. up = altura do pé acima do chão (px); squash > 0 amassa, < 0 estica; lean = inclinação.
    Troca de pose no meio do plano: pose0 = pose anterior, pose_t = segundos desde a troca."""
    if not FLUID: return _chibi(img, cam, x, y, s, t, **o)
    import lib_motion as M
    pose = o.get('pose', 'idle')
    if pose == 'jump': u_, q_ = M.salto(t % 1.0, 110 * s, s); up += u_; squash += q_
    if pose in ('run', 'walk'): lean += (0.13 if pose == 'run' else 0.045) * o.get('dir', 1)
    if t > 0: lean += 0.035 * math.exp(-t * 4.5) * math.sin(t * 15); squash += 0.03 * math.exp(-t * 6) * math.cos(t * 17)
    if sombra and o.get('pose') != 'sit':
        k = clamp(1 - up / (420 * s)); r = 95 * s * (0.55 + 0.45 * k); c = cam.p(x, y + 10 * s); w = r * cam.z * 1.2
        alpha_draw(img, lambda L, sh: poly(L, sh(cam), ellipse_pts(x, y + 16 * s, r, r * 0.2), INK), 0.30 * k, (c[0] - w, c[1] - w * 0.6, c[0] + w, c[1] + w * 0.6))
    cf = CamF(cam, x, y, squash, lean, up)
    a = _chibi(img, cf, x, y, s, t, **o)
    r = dict(a); r['raw'] = a; r['cam'] = cf; r['head'] = cf.loc(*a['head']); r['chest'] = cf.loc(*a['chest']); r['mouth'] = cf.loc(*a['mouth'])
    r['hands'] = tuple(cf.loc(*h) for h in a['hands'])
    return r

def _chibi(img, cam, x, y, s, t, **o):
    O = dict(DEFAULTS); O.update(o)
    skin = _c(SKINS.get(O['skin'], O['skin'])); hc = _c(HAIRC.get(O['hair_col'], O['hair_col']))
    shirt = _c(O['shirt']); pants = _c(O['pants']); shoes = _c(O['shoes'])
    ow = max(2.0, 6.5 * s)
    kid = O['kid']
    k = 0.85 if kid else 1.0                     # body proportion
    pose = O['pose']; expr = O['expr']
    breathe = math.sin(t * 2.3 + O['blink_seed']) * 3 * s * O['wobble']
    walk = pose in ('walk', 'run'); spd = 11 if pose == 'run' else 6.5
    ph = t * spd
    bob = (abs(math.sin(ph)) * (18 if pose == 'run' else 8) * s) if walk else 0
    if pose == 'jump' and not FLUID: bob = abs(math.sin(t * 5)) * 90 * s
    if pose == 'dance': bob = abs(math.sin(t * 8)) * 14 * s
    sit = pose == 'sit'
    P = lambda dx, dy: (x + dx * s, y + dy * s)
    # ---------- legs ----------
    hip_y = -150 * k if not sit else -110
    legL = 150 * k
    def leg(sx, ang):
        hx, hy = P(sx * 26, hip_y)
        hy -= bob
        if sit:
            kx, ky = hx + 70 * s, hy + 6 * s
            fx, fy = kx + 4 * s, ky + 70 * s
            limb(img, cam, (hx, hy), (kx, ky), pants, 46 * s, ow)
            limb(img, cam, (kx, ky), (fx, fy), pants, 44 * s, ow)
        else:
            fx, fy = hx + math.sin(ang) * legL * s, hy + math.cos(ang) * legL * s
            if walk and FLUID:      # passada com joelho: a perna que avança dobra e levanta o pé
                lift = max(0.0, math.cos(ph) * sx) * (0.34 if pose == 'run' else 0.2) * legL * s
                fy -= lift
                kx, ky = (hx + fx) / 2 + lift * 0.55, (hy + fy) / 2 - lift * 0.1
                limb(img, cam, (hx, hy), (kx, ky), pants, 46 * s, ow); limb(img, cam, (kx, ky), (fx, fy), pants, 44 * s, ow)
                circle(img, cam, (kx, ky), 19 * s, pants)
            else: limb(img, cam, (hx, hy), (fx, fy), pants, 44 * s, ow)
            if O['shade'] and not (walk and FLUID): _hl(img, cam, (hx, hy), (fx, fy), pants, 44 * s)
        poly(img, cam, ellipse_pts(fx + 14 * s, fy + 6 * s, 30 * s, 17 * s), shoes, INK, ow)
        return (fx, fy)
    if walk:
        a = math.sin(ph) * (0.75 if pose == 'run' else 0.45)
        leg(-1, -a); leg(1, a)
    else:
        leg(-1, 0.04); leg(1, -0.04)
    # ---------- torso ----------
    ty0 = (hip_y - 150 * k) * s + y - bob + breathe * 0.3; ty1 = y + hip_y * s - bob + 14 * s
    tx0, tx1 = x - 62 * s, x + 62 * s
    bar_ = 0.0
    if FLUID: bar_ = 4 * math.sin(t * 1.9 + O['blink_seed']) + 16 * math.exp(-t * 3.5) * math.sin(t * 12) + (12 * math.sin(ph - 0.8) if walk else 0)   # a barra do vestido chega depois
    if O['dress']:
        poly(img, cam, [(tx0 + 6 * s, ty0), (tx1 - 6 * s, ty0), (tx1 + (26 + bar_) * s, ty1 + 40 * s), (tx0 - (26 - bar_) * s, ty1 + 40 * s)], shirt, INK, ow)
    else:
        rrect(img, cam, tx0, ty0, tx1, ty1, 34 * s, shirt, INK, ow)
    if O['shade'] and not O['dress']:
        def shd(L, sh_):
            rrect(L, sh_(cam), tx0 + 6 * s, ty1 - 34 * s, tx1 - 6 * s, ty1 - 6 * s, 20 * s, lerpc(shirt, INK, 0.35))
        alpha_draw(img, shd, 0.35)
        rrect(img, cam, tx0 + 14 * s, ty0 + 14 * s, tx0 + 34 * s, ty1 - 40 * s, 10 * s, lerpc(shirt, CREAM, 0.28))
    if O['stripes']:
        sc = _c(O['stripes'])
        for i in range(4):
            yy = ty0 + (i + 0.6) * (ty1 - ty0) / 4.4
            rect(img, cam, tx0 + 4 * s, yy, tx1 - 4 * s, yy + 16 * s, sc)
        rrect(img, cam, tx0, ty0, tx1, ty1, 34 * s, None, INK, ow) if False else polyline(img, cam, rrect_pts(tx0, ty0, tx1, ty1, 34 * s), INK, ow, True)
    if O['apron']:
        ac = _c(O['apron'])
        poly(img, cam, [(x - 40 * s, ty0 + 40 * s), (x + 40 * s, ty0 + 40 * s), (x + 50 * s, ty1 + 30 * s), (x - 50 * s, ty1 + 30 * s)], ac, INK, ow * 0.8)
    if O['sash']:
        poly(img, cam, [(tx0 + 10 * s, ty0 + 8 * s), (tx0 + 40 * s, ty0), (tx1 - 6 * s, ty1 - 20 * s), (tx1 - 30 * s, ty1 - 4 * s)], _c(O['sash']), INK, ow * 0.7)
    if O['badge']:
        rrect(img, cam, x - 34 * s, ty0 + 50 * s, x + 34 * s, ty0 + 100 * s, 8 * s, CREAM, INK, ow * 0.6)
        text(img, str(O['badge']), *cam.p(x, ty0 + 75 * s), 'black', max(10, int(34 * s * cam.z)), INK, 0)
    of = O['outfit']
    if of == 'hoodie':
        poly(img, cam, [(x - 30 * s, ty0 + 4 * s), (x + 30 * s, ty0 + 4 * s), (x, ty0 + 40 * s)], lerpc(shirt, INK, 0.25), INK, ow * 0.6)
        rrect(img, cam, x - 40 * s, ty0 + 80 * s, x + 40 * s, ty0 + 120 * s, 10 * s, lerpc(shirt, INK, 0.15), INK, ow * 0.6)
        for sx in (-1, 1): line(img, cam, (x + sx * 12 * s, ty0 + 30 * s), (x + sx * 14 * s, ty0 + 70 * s), CREAM, ow * 0.7)
    elif of == 'terno':
        poly(img, cam, [(x - 22 * s, ty0 + 2 * s), (x + 22 * s, ty0 + 2 * s), (x + 10 * s, ty0 + 90 * s), (x - 10 * s, ty0 + 90 * s)], CREAM, INK, ow * 0.6)
        poly(img, cam, [(x - 7 * s, ty0 + 10 * s), (x + 7 * s, ty0 + 10 * s), (x + 10 * s, ty0 + 70 * s), (x, ty0 + 82 * s), (x - 10 * s, ty0 + 70 * s)], hexc('#c9302c'), INK, ow * 0.5)
        for sx in (-1, 1): poly(img, cam, [(x + sx * 22 * s, ty0 + 2 * s), (x + sx * 40 * s, ty0 + 4 * s), (x + sx * 12 * s, ty0 + 70 * s)], lerpc(shirt, INK, 0.2), INK, ow * 0.5)
    elif of == 'escolar':
        rect(img, cam, tx0 + 4 * s, ty0 + 20 * s, tx1 - 4 * s, ty0 + 34 * s, hexc('#3f63b8'))
        circle(img, cam, (x + 30 * s, ty0 + 60 * s), 14 * s, hexc('#f3c64b'), INK, ow * 0.5)
    elif of == 'jaleco':
        poly(img, cam, [(tx0 - 4 * s, ty0), (tx1 + 4 * s, ty0), (tx1 + 10 * s, ty1 + 50 * s), (tx0 - 10 * s, ty1 + 50 * s)], hexc('#ffffff'), INK, ow)
        line(img, cam, (x, ty0 + 20 * s), (x, ty1 + 50 * s), INK, ow * 0.6)
        rect(img, cam, x + 18 * s, ty0 + 40 * s, x + 44 * s, ty0 + 70 * s, hexc('#e9f0f6'), INK, ow * 0.5)
    elif of == 'macacao':
        rect(img, cam, x - 46 * s, ty0 + 50 * s, x + 46 * s, ty1, pants, INK, ow * 0.7)
        for sx in (-1, 1): line(img, cam, (x + sx * 36 * s, ty0 + 52 * s), (x + sx * 30 * s, ty0 + 4 * s), pants, 14 * s)
    elif of == 'time':
        for i in range(3): rect(img, cam, tx0 + 6 * s + i * 40 * s, ty0 + 6 * s, tx0 + 26 * s + i * 40 * s, ty1 - 6 * s, CREAM)
        text(img, '10', *cam.p(x, ty0 + 75 * s), 'black', max(10, int(50 * s * cam.z)), CREAM, 5, INK)
    elif of == 'xadrez':
        for i in range(5):
            line(img, cam, (tx0 + 8 * s + i * 26 * s, ty0 + 6 * s), (tx0 + 8 * s + i * 26 * s, ty1 - 6 * s), lerpc(shirt, INK, 0.3), 5 * s)
            line(img, cam, (tx0 + 6 * s, ty0 + 16 * s + i * 24 * s), (tx1 - 6 * s, ty0 + 16 * s + i * 24 * s), lerpc(shirt, CREAM, 0.35), 5 * s)
    chest = (x, ty0 + 50 * s)
    # ---------- arms ----------
    shL = (x - 56 * s, ty0 + 30 * s); shR = (x + 56 * s, ty0 + 30 * s)
    armL = 120 * k * s
    sway = 0.0
    if FLUID:       # a cabeça balança devagar, atrasada em relação ao corpo, e acomoda depois do corte
        sway = O['wobble'] * s * (3.2 * math.sin(t * 1.35 + O['blink_seed']) + 1.6 * math.sin(t * 2.6 + 1.3 * O['blink_seed']))
        breathe += O['wobble'] * s * 9 * math.exp(-t * 5.5) * math.sin(t * 13) if t > 0 else 0
        if O['talk']: breathe -= _boca(t) * 9 * s
    headc = (x + O['face'] * 10 * s + sway, ty0 - 92 * s + breathe * 0.45)
    HR = 92 * s
    def arm(sh, ang, ang2=0.0, sgn=1):
        ex, ey = sh[0] + math.sin(ang) * armL * 0.52 * sgn, sh[1] + math.cos(ang) * armL * 0.52
        hx, hy = ex + math.sin(ang + ang2) * armL * 0.5 * sgn, ey + math.cos(ang + ang2) * armL * 0.5
        limb(img, cam, sh, (ex, ey), shirt, 30 * s, ow)
        limb(img, cam, (ex, ey), (hx, hy), shirt if not O['dress'] else skin, 28 * s, ow)
        if O['shade']:
            _hl(img, cam, sh, (ex, ey), shirt, 30 * s, sgn); _hl(img, cam, (ex, ey), (hx, hy), shirt if not O['dress'] else skin, 28 * s, sgn)
        circle(img, cam, (hx, hy), 19 * s, skin, INK, ow)
        return (hx, hy)
    sw = math.sin(ph) * (1.0 if pose == 'run' else 0.5)
    TAB = {'idle': ((0.2, 0.1), (0.2, 0.1)), 'wave': ((0.2, 0.1), (2.6 + 0.35 * math.sin(t * 10), 0.4)), 'point': ((0.2, 0.1), (1.6, 0.0)),
         'hands_face': ((2.0, 1.0), (2.0, 1.0)), 'arms_up': ((2.35 + 0.1 * math.sin(t * 8), 0.25), (2.35 + 0.1 * math.sin(t * 8 + 1), 0.25)),
         'cross': ((0.5, -2.2), (0.5, -2.2)), 'hold': ((1.0, 1.0), (1.0, 1.0)), 'sit': ((0.6, 0.6), (0.6, 0.6)),
         'walk': ((sw, 0.3), (-sw, 0.3)), 'run': ((sw * 1.2, 1.2), (-sw * 1.2, 1.2)), 'think': ((0.3, 0.1), (1.4, 2.0)),
         'shrug': ((1.9, -1.2), (1.9, -1.2)), 'hug': ((1.4, 0.6), (1.4, 0.6)), 'facepalm': ((0.2, 0.1), (2.0, 1.9)),
         'cheer': ((2.35 + 0.25 * math.sin(t * 12), 0.25), (2.35 + 0.25 * math.sin(t * 12 + 2), 0.25)),
         'dance': ((1.6 + 0.9 * math.sin(t * 8), 0.6), (1.6 - 0.9 * math.sin(t * 8), 0.6)), 'pray': ((1.2, 1.7), (1.2, 1.7)),
         'jump': ((2.4, 0.3), (2.4, 0.3)), 'salute': ((0.2, 0.1), (2.3, 2.3)), 'phone': ((0.25, 0.1), (2.1, 2.0))}; A = TAB[pose]
    if FLUID and not walk:
        q = _settle(O.get('pose_t', t)); br = O['wobble'] * 0.045
        rest = TAB[O.get('pose0', 'idle')]; f1 = br * math.sin(t * 1.9 + O['blink_seed']); f2 = br * math.sin(t * 1.9 + O['blink_seed'] + 0.9)
        A = tuple((lerp(r[0], a[0], q) + f, lerp(r[1], a[1], clamp(q * 0.9 + 0.1 * clamp(t / 0.6))) + f * 1.4) for r, a, f in zip(rest, A, (f1, f2)))
    if pose in ('arms_up', 'cheer', 'wave'): armL *= (lerp(1.0, 1.45, clamp(_settle(O.get('pose_t', t)))) if FLUID else 1.45)
    hands_after = pose in ('hands_face', 'facepalm', 'think')
    if not hands_after:
        hl = arm(shL, A[0][0], A[0][1], -1); hr = arm(shR, A[1][0], A[1][1], 1)
    # ---------- head ----------
    hx, hy = headc
    hy -= bob
    _hair_back(img, cam, hx, hy, HR, O['hair'], hc, ow, t)
    circle(img, cam, (hx, hy), HR, skin, INK, ow)
    # ears
    for sx in (-1, 1):
        circle(img, cam, (hx + sx * HR * 0.97, hy + HR * 0.1), HR * 0.2, skin, INK, ow * 0.8)
    if O['age'] > 0.3:
        for sx in (-1, 1):
            polyline(img, cam, [(hx + sx * HR * 0.55, hy + HR * 0.18), (hx + sx * HR * 0.45, hy + HR * 0.3)], lerpc(skin, INK, 0.4), ow * 0.5)
    if O['shade']:
        def hs(L, sh_):
            poly(L, sh_(cam), ellipse_pts(hx + HR * 0.08, hy + HR * 0.55, HR * 0.86, HR * 0.42, 0, 24, 0, math.pi), lerpc(skin, INK, 0.3))
        alpha_draw(img, hs, 0.18)
        circle(img, cam, (hx - HR * 0.5, hy - HR * 0.45), HR * 0.16, lerpc(skin, CREAM, 0.45))
    _face(img, cam, hx, hy, HR, t, O, ow, skin)
    _hair_front(img, cam, hx, hy, HR, O['hair'], hc, ow, t)
    if hands_after:
        hl = arm(shL, A[0][0], A[0][1], -1); hr = arm(shR, A[1][0], A[1][1], 1)
    if pose == 'phone':
        rrect(img, cam, hr[0] - 16 * s, hr[1] - 40 * s, hr[0] + 16 * s, hr[1] + 20 * s, 6 * s, INK, INK, 0)
    if pose == 'pray':
        circle(img, cam, (x, ty0 + 30 * s), 18 * s, skin, INK, ow)
    if O['hat']: _hat(img, cam, hx, hy, HR, O['hat'], ow, t)
    if O['plaque']:
        py = ty0 + 70 * s
        rgba = text_rgba(str(O['plaque']).upper(), 'black', max(10, int(30 * s * cam.z)), CREAM, 0, INK, 2000, 1.0, 'center', 6)
        pw = rgba.shape[1] / cam.z / 2 + 16 * s
        line(img, cam, (x - pw * 0.7, py - 20 * s), (x - 22 * s, ty0 + 2 * s), INK, 3 * s); line(img, cam, (x + pw * 0.7, py - 20 * s), (x + 22 * s, ty0 + 2 * s), INK, 3 * s)
        rrect(img, cam, x - pw, py - 24 * s, x + pw, py + 24 * s, 6 * s, hexc('#2f2a33'), hexc('#c9a24a'), ow * 0.6)
        blit_rgba(img, rgba, *cam.p(x, py), 1.0)
    if O['hold_item']:
        O['hold_item'](img, cam, (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2)
    return dict(head=(hx, hy), r=HR, chest=chest, hands=(hl, hr), mouth=(hx + O['look'][0] * HR * 0.2, hy + HR * 0.45))

def _hair_back(img, cam, hx, hy, R, kind, col, ow, t):
    if kind in ('long', 'pigtails'):
        poly(img, cam, [(hx - R * 1.05, hy - R * 0.2), (hx + R * 1.05, hy - R * 0.2), (hx + R * 1.15, hy + R * 1.35), (hx - R * 1.15, hy + R * 1.35)], col, INK, ow)
    if kind == 'bun':
        circle(img, cam, (hx, hy - R * 1.05), R * 0.42, col, INK, ow)
    if kind == 'pony':
        sw = math.sin(t * 4) * 0.15
        poly(img, cam, [(hx + R * 0.7, hy - R * 0.6), (hx + R * 1.4, hy - R * 0.2 + sw * R), (hx + R * 1.5, hy + R * 0.7 + sw * R), (hx + R * 0.9, hy + R * 0.1)], col, INK, ow)
    if kind == 'afro':
        for k in range(14):
            a = k / 14 * 2 * math.pi
            circle(img, cam, (hx + math.cos(a) * R * 0.95, hy - R * 0.15 + math.sin(a) * R * 0.85), R * 0.42, col, INK, ow * 0.7)
    if kind == 'pigtails':
        for sx in (-1, 1):
            circle(img, cam, (hx + sx * R * 1.15, hy - R * 0.1), R * 0.38, col, INK, ow)
    if kind == 'braids':
        for sx in (-1, 1):
            for k in range(4): circle(img, cam, (hx + sx * R * 0.95, hy + R * (0.1 + k * 0.32)), R * 0.2, col, INK, ow * 0.7)
    if kind == 'wavy':
        for k in range(7):
            circle(img, cam, (hx + (k - 3) * R * 0.34, hy + R * 0.55 + abs(k - 3) * -R * 0.1), R * 0.32, col, INK, ow * 0.7)
    if kind == 'mullet':
        poly(img, cam, [(hx - R * 0.9, hy - R * 0.1), (hx - R * 0.5, hy + R * 0.9), (hx + R * 0.5, hy + R * 0.9), (hx + R * 0.9, hy - R * 0.1)], col, INK, ow)
    if kind == 'topknot':
        circle(img, cam, (hx, hy - R * 1.2), R * 0.3, col, INK, ow)

def _hair_front(img, cam, hx, hy, R, kind, col, ow, t):
    cap = lambda pts: poly(img, cam, pts, col, INK, ow)
    if kind == 'spiky':
        pts = []
        for k in range(9):
            a = math.pi + k * math.pi / 8
            r = R * (1.06 if k % 2 == 0 else 1.32)
            pts.append((hx + math.cos(a) * r, hy - R * 0.08 + math.sin(a) * r * 0.95))
        pts += [(hx + R * 1.0, hy - R * 0.05), (hx + R * 0.55, hy - R * 0.45), (hx, hy - R * 0.55), (hx - R * 0.55, hy - R * 0.45), (hx - R * 1.0, hy - R * 0.05)]
        cap(pts)
        poly(img, cam, [(hx - R * 0.1, hy - R * 1.2), (hx + R * 0.15, hy - R * 1.55), (hx + R * 0.3, hy - R * 1.12)], col, INK, ow)
    elif kind in ('curly', 'bangs', 'long', 'pigtails', 'pony', 'bun', 'side'):
        top = ellipse_pts(hx, hy - R * 0.3, R * 1.04, R * 0.82, 0, 30, math.pi, 2 * math.pi)
        if kind == 'curly':
            for k in range(9):
                a = math.pi + k * math.pi / 8
                circle(img, cam, (hx + math.cos(a) * R * 0.95, hy - R * 0.3 + math.sin(a) * R * 0.78), R * 0.3, col, INK, ow * 0.7)
            cap(top)
        elif kind == 'side':
            cap(top + [(hx + R * 0.95, hy - R * 0.1), (hx - R * 0.2, hy - R * 0.55), (hx - R * 0.98, hy - R * 0.1)])
        else:
            cap(top + [(hx + R * 1.0, hy - R * 0.15), (hx + R * 0.3, hy - R * 0.42), (hx - R * 0.4, hy - R * 0.38), (hx - R * 1.0, hy - R * 0.15)])
    elif kind == 'cap':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.38, R * 1.02, R * 0.72, 0, 30, math.pi, 2 * math.pi), col, INK, ow)
        poly(img, cam, [(hx - R * 0.2, hy - R * 0.4), (hx + R * 1.5, hy - R * 0.42), (hx + R * 1.4, hy - R * 0.28), (hx - R * 0.2, hy - R * 0.28)], lerpc(col, INK, 0.2), INK, ow)
    elif kind == 'buzz':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.2, R * 1.0, R * 0.85, 0, 30, math.pi, 2 * math.pi), lerpc(col, CREAM, 0.15), INK, ow * 0.6)
    elif kind == 'bald':
        for sx in (-1, 1):
            poly(img, cam, ellipse_pts(hx + sx * R * 0.85, hy - R * 0.15, R * 0.28, R * 0.38), col, INK, ow * 0.7)
        circle(img, cam, (hx - R * 0.35, hy - R * 0.55), R * 0.16, CREAM)
    elif kind == 'mohawk':
        for sx in (-1, 1): poly(img, cam, ellipse_pts(hx + sx * R * 0.7, hy - R * 0.35, R * 0.3, R * 0.25), lerpc(col, CREAM, 0.3), INK, ow * 0.5)
        pts = [(hx - R * 0.22, hy - R * 0.85)] + [(hx + (k - 3) * R * 0.08, hy - R * (1.25 + 0.25 * (k % 2))) for k in range(7)] + [(hx + R * 0.22, hy - R * 0.85)]
        poly(img, cam, pts, col, INK, ow)
    elif kind in ('braids', 'wavy', 'topknot', 'mullet'):
        cap(ellipse_pts(hx, hy - R * 0.3, R * 1.04, R * 0.82, 0, 30, math.pi, 2 * math.pi) + [(hx + R * 1.0, hy - R * 0.15), (hx, hy - R * 0.45), (hx - R * 1.0, hy - R * 0.15)])
    elif kind == 'beanie':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.35, R * 1.06, R * 0.85, 0, 30, math.pi, 2 * math.pi), col, INK, ow)
        rrect(img, cam, hx - R * 1.08, hy - R * 0.45, hx + R * 1.08, hy - R * 0.18, R * 0.1, lerpc(col, INK, 0.2), INK, ow)
        circle(img, cam, (hx, hy - R * 1.2), R * 0.2, lerpc(col, CREAM, 0.5), INK, ow * 0.7)
    elif kind == 'afro':
        pass

def _hat(img, cam, hx, hy, R, kind, ow, t):
    if kind == 'bone':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.45, R * 1.02, R * 0.65, 0, 30, math.pi, 2 * math.pi), hexc('#e9785f'), INK, ow)
        poly(img, cam, [(hx, hy - R * 0.5), (hx + R * 1.5, hy - R * 0.5), (hx + R * 1.4, hy - R * 0.34), (hx, hy - R * 0.34)], hexc('#c9563f'), INK, ow)
    elif kind == 'palha':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.55, R * 1.7, R * 0.3), hexc('#e9c46a'), INK, ow)
        poly(img, cam, ellipse_pts(hx, hy - R * 0.7, R * 0.85, R * 0.55, 0, 24, math.pi, 2 * math.pi), hexc('#e9c46a'), INK, ow)
        rect(img, cam, hx - R * 0.85, hy - R * 0.75, hx + R * 0.85, hy - R * 0.6, hexc('#c9563f'))
    elif kind == 'coroa':
        pts = [(hx - R * 0.7, hy - R * 0.75), (hx - R * 0.7, hy - R * 1.3), (hx - R * 0.35, hy - R * 1.0), (hx, hy - R * 1.45), (hx + R * 0.35, hy - R * 1.0), (hx + R * 0.7, hy - R * 1.3), (hx + R * 0.7, hy - R * 0.75)]
        poly(img, cam, pts, hexc('#f3c64b'), INK, ow)
        for k in range(3): circle(img, cam, (hx + (k - 1) * R * 0.35, hy - R * 0.9), R * 0.08, hexc(['#e3252d', '#3f63b8', '#5fb36b'][k]))
    elif kind == 'capacete':
        poly(img, cam, ellipse_pts(hx, hy - R * 0.4, R * 1.1, R * 0.8, 0, 30, math.pi, 2 * math.pi), hexc('#f3c64b'), INK, ow)
        rect(img, cam, hx - R * 1.25, hy - R * 0.46, hx + R * 1.25, hy - R * 0.32, hexc('#e9b03b'), INK, ow)
    elif kind == 'chef':
        rect(img, cam, hx - R * 0.6, hy - R * 1.0, hx + R * 0.6, hy - R * 0.6, CREAM, INK, ow)
        for k in range(3): circle(img, cam, (hx + (k - 1) * R * 0.45, hy - R * 1.15), R * 0.38, CREAM, INK, ow)
        rect(img, cam, hx - R * 0.58, hy - R * 1.05, hx + R * 0.58, hy - R * 0.62, CREAM)
    elif kind == 'gorro':
        poly(img, cam, [(hx - R * 0.95, hy - R * 0.45), (hx + R * 0.95, hy - R * 0.45), (hx + R * 0.9 + R * 0.4, hy - R * 1.3)], hexc('#e3252d'), INK, ow)
        rrect(img, cam, hx - R * 1.05, hy - R * 0.6, hx + R * 1.05, hy - R * 0.35, R * 0.12, CREAM, INK, ow)
        circle(img, cam, (hx + R * 1.3, hy - R * 1.3), R * 0.2, CREAM, INK, ow)
    elif kind == 'festa':
        poly(img, cam, [(hx - R * 0.4, hy - R * 0.8), (hx + R * 0.4, hy - R * 0.8), (hx + R * 0.1, hy - R * 1.7)], hexc('#8a6fd1'), INK, ow)
        for k in range(3): circle(img, cam, (hx - R * 0.15 + k * R * 0.15, hy - R * (0.95 + k * 0.22)), R * 0.06, hexc('#f3d36b'))
        circle(img, cam, (hx + R * 0.1, hy - R * 1.72), R * 0.1, hexc('#f3d36b'), INK, ow * 0.6)
    elif kind == 'cartola':
        rect(img, cam, hx - R * 0.6, hy - R * 1.6, hx + R * 0.6, hy - R * 0.7, INK)
        rect(img, cam, hx - R * 0.6, hy - R * 0.95, hx + R * 0.6, hy - R * 0.8, hexc('#c9302c'))
        rect(img, cam, hx - R * 1.0, hy - R * 0.78, hx + R * 1.0, hy - R * 0.66, INK)
    elif kind == 'formatura':
        poly(img, cam, [(hx - R * 1.2, hy - R * 0.9), (hx, hy - R * 1.25), (hx + R * 1.2, hy - R * 0.9), (hx, hy - R * 0.6)], INK)
        rect(img, cam, hx - R * 0.55, hy - R * 0.85, hx + R * 0.55, hy - R * 0.55, INK)
        line(img, cam, (hx + R * 0.1, hy - R * 0.95), (hx + R * 1.0, hy - R * 0.6), hexc('#f3c64b'), ow)

def _face(img, cam, hx, hy, R, t, O, ow, skin):
    e = O['expr']; lx, ly = O['look']; fx = O['face'] * R * 0.12
    extra = None
    if e in ('evil', 'dizzy', 'embarrassed', 'cry_laugh', 'starstruck'):
        extra = e
        e = {'evil': 'smug', 'dizzy': 'shock', 'embarrassed': 'cringe', 'cry_laugh': 'laugh', 'starstruck': 'shock'}[e]
        O = dict(O); O['expr'] = e
        if extra == 'embarrassed': O['blush'] = O['blush'] + 1.5
        if extra == 'cry_laugh': O['tears'] = 1.0
    lid = _lid(t, O['blink_seed']) if FLUID else 1.0
    blink = (lid < 0.22 if FLUID else ((t + O['blink_seed'] * 0.71) % 3.3) < 0.12) and e not in ('sleep',)
    ex = R * 0.36; eyy = hy + R * 0.02
    er = R * (0.27 if O['kid'] else 0.24)
    if e in ('shock', 'scared'): er *= 1.25
    for sx in (-1, 1):
        cx = hx + fx + sx * ex
        if e in ('sleep',) or blink:
            polyline(img, cam, [(cx - er, eyy), (cx, eyy + er * 0.35), (cx + er, eyy)], INK, ow)
        elif e in ('happy', 'laugh') or (e == 'wink' and sx == 1) or (e == 'love' and False):
            polyline(img, cam, [(cx - er, eyy + er * 0.2), (cx, eyy - er * 0.55), (cx + er, eyy + er * 0.2)], INK, ow * 1.1)
        elif e == 'love':
            poly(img, cam, _heart(cx, eyy, er * 1.1), hexc('#e8415a'), INK, ow * 0.7)
        elif e == 'smug':
            poly(img, cam, ellipse_pts(cx, eyy, er, er * 1.1), CREAM, INK, ow)
            rect(img, cam, cx - er - 2, eyy - er * 1.2, cx + er + 2, eyy - er * 0.1, skin)
            line(img, cam, (cx - er, eyy - er * 0.1), (cx + er, eyy - er * 0.1), INK, ow)
            circle(img, cam, (cx + lx * er * 0.4, eyy + er * 0.35), er * 0.42, INK)
        else:
            poly(img, cam, ellipse_pts(cx, eyy, er, er * 1.15 * lid), CREAM, INK, ow)
            pr = min(er * 1.0 * lid, er * (0.38 if e in ('shock', 'scared') else 0.55))
            px, py = cx + lx * er * 0.4 + (er * 0.05 * math.sin(t * 0.9 + O['blink_seed']) if FLUID else 0), eyy + ly * er * 0.4 * lid
            circle(img, cam, (px, py), pr, INK)
            circle(img, cam, (px - pr * 0.35, py - pr * 0.4), pr * 0.35, CREAM)
    if extra == 'dizzy':
        for sx in (-1, 1):
            cx = hx + fx + sx * ex
            poly(img, cam, ellipse_pts(cx, eyy, er, er * 1.15), CREAM, INK, ow)
            pts = [(cx + math.cos(a + t * 6) * er * a / 12, eyy + math.sin(a + t * 6) * er * a / 12) for a in np.linspace(0, 12, 30)]
            polyline(img, cam, pts, INK, ow * 0.7)
        for k in range(3):
            a = t * 3 + k * 2.1
            emo_star(img, cam, hx + math.cos(a) * R * 1.1, hy - R * 1.05 + math.sin(a) * R * 0.25, R * 0.14)
    if extra == 'starstruck':
        for sx in (-1, 1):
            cx = hx + fx + sx * ex
            emo_star(img, cam, cx, eyy, er * 1.1 * (1 + 0.1 * math.sin(t * 8)))
    if extra == 'evil':
        for sx in (-1, 1):
            cx = hx + fx + sx * ex
            poly(img, cam, [(cx - er * 0.9, eyy - er * 0.55 - sx * er * 0.3), (cx + er * 0.9, eyy - er * 0.55 + sx * er * 0.3), (cx + er * 0.9, eyy - er * 1.4), (cx - er * 0.9, eyy - er * 1.4)], skin)
            line(img, cam, (cx - er * 0.9, eyy - er * 0.55 - sx * er * 0.3), (cx + er * 0.9, eyy - er * 0.55 + sx * er * 0.3), INK, ow * 1.2)
    # brows
    by = eyy - er * 1.55
    bro = {'angry': (0.5, -1), 'determined': (0.35, -1), 'sad': (-0.45, 1), 'cry': (-0.5, 1), 'worried': (-0.4, 1), 'scared': (-0.3, 1),
           'shock': (0, 0), 'smug': (0.15, -1), 'cringe': (-0.3, 1)}.get(e, (0.0, 0))
    for sx in (-1, 1):
        cx = hx + fx + sx * ex
        tilt = bro[0] * sx * er * 0.6
        lift = -er * 0.5 if e in ('shock', 'scared') else 0
        line(img, cam, (cx - er * 0.8, by + tilt + lift), (cx + er * 0.8, by - tilt + lift), INK, ow * 1.2)
    # glasses
    if O['glasses']:
        for sx in (-1, 1):
            cx = hx + fx + sx * ex
            polyline(img, cam, ellipse_pts(cx, eyy, er * 1.45, er * 1.4), INK, ow * 1.1, True)
        line(img, cam, (hx + fx - ex + er * 1.45, eyy), (hx + fx + ex - er * 1.45, eyy), INK, ow)
    # blush
    bl = O['blush'] + (0.6 if e in ('love', 'laugh', 'cringe') else 0) + (0.9 if e == 'angry' else 0)
    if bl > 0:
        for sx in (-1, 1):
            def g(L, sh, sx=sx): poly(L, sh(cam), ellipse_pts(hx + fx + sx * ex * 1.25, eyy + er * 1.35, er * 0.75, er * 0.42), hexc('#ee6b6b'))
            alpha_draw(img, g, min(0.7, 0.4 * bl))
    # nose
    circle(img, cam, (hx + fx + R * 0.05, eyy + er * 1.25), R * 0.07, lerpc(skin, INK, 0.25))
    # mouth
    my = hy + R * 0.5; mx = hx + fx
    ab = _boca(t)
    talk = O['talk'] and (ab > 0.12 if FLUID else math.sin(t * 22) > -0.1)
    mw = R * 0.32
    if O['mustache']:
        poly(img, cam, [(mx - mw * 1.3, my - R * 0.08), (mx, my - R * 0.2), (mx + mw * 1.3, my - R * 0.08), (mx + mw * 0.9, my + R * 0.02), (mx, my - R * 0.06), (mx - mw * 0.9, my + R * 0.02)],
             _c(HAIRC.get(O['hair_col'], O['hair_col'])), INK, ow * 0.7)
    if O['beard']:
        poly(img, cam, ellipse_pts(hx, hy + R * 0.55, R * 0.8, R * 0.5, 0, 24, 0, math.pi), _c(HAIRC.get(O['hair_col'], O['hair_col'])), INK, ow)
    if e in ('laugh', 'shock', 'scared') or talk:
        if FLUID and O['talk']: h_ = R * ((0.10 + 0.24 * ab) if e == 'laugh' else (0.05 + 0.20 * ab)); mw *= 1.12 - 0.22 * ab
        else: h_ = R * (0.32 if e == 'laugh' else 0.26 if e == 'shock' else 0.18 if e == 'scared' else 0.16 + 0.06 * math.sin(t * 30))
        poly(img, cam, ellipse_pts(mx, my, mw * (1.2 if e == 'laugh' else 0.8), h_, 0, 24, 0 if e == 'laugh' else 0, math.pi if e == 'laugh' else 2 * math.pi), hexc('#7a2430'), INK, ow)
        if e == 'laugh': rect(img, cam, mx - mw * 0.9, my, mx + mw * 0.9, my + h_ * 0.25, CREAM)
        if e == 'scared':
            for k in range(5): line(img, cam, (mx - mw * 0.8 + k * mw * 0.4, my - h_), (mx - mw * 0.8 + k * mw * 0.4, my + h_), CREAM, ow * 0.5)
    elif extra == 'evil':
        poly(img, cam, ellipse_pts(mx, my - R * 0.02, mw * 1.2, R * 0.16, 0, 20, 0, math.pi), CREAM, INK, ow)
        for k in range(5): line(img, cam, (mx - mw + k * mw * 0.5, my - R * 0.02), (mx - mw + k * mw * 0.5, my + R * 0.1), INK, ow * 0.4)
    elif e in ('happy', 'love', 'wink', 'smug'):
        polyline(img, cam, [(mx - mw, my - R * 0.04), (mx, my + R * 0.13), (mx + mw, my - R * 0.04)] if e != 'smug' else [(mx - mw, my + R * 0.04), (mx + mw * 0.4, my + R * 0.06), (mx + mw, my - R * 0.08)], INK, ow * 1.1)
    elif e in ('sad', 'cry', 'worried'):
        polyline(img, cam, [(mx - mw * 0.8, my + R * 0.1), (mx, my - R * 0.02), (mx + mw * 0.8, my + R * 0.1)], INK, ow * 1.1)
    elif e == 'angry':
        rrect(img, cam, mx - mw, my - R * 0.06, mx + mw, my + R * 0.1, R * 0.05, CREAM, INK, ow)
        for k in range(3): line(img, cam, (mx - mw + (k + 1) * mw * 0.5, my - R * 0.06), (mx - mw + (k + 1) * mw * 0.5, my + R * 0.1), INK, ow * 0.5)
    elif e == 'cringe':
        polyline(img, cam, [(mx - mw, my), (mx - mw * 0.5, my + R * 0.06), (mx, my), (mx + mw * 0.5, my + R * 0.06), (mx + mw, my)], INK, ow)
    elif e == 'sleep':
        circle(img, cam, (mx, my), R * 0.07, INK)
    else:
        line(img, cam, (mx - mw * 0.6, my), (mx + mw * 0.6, my), INK, ow * 1.1)
    # tears / sweat / fx
    if e == 'cry' or O['tears'] > 0:
        for sx in (-1, 1):
            cx = hx + fx + sx * ex
            for k in range(3):
                ph = (t * 1.6 + k / 3 + (sx > 0) * 0.5) % 1
                ty = eyy + er + ph * R * 1.1
                poly(img, cam, [(cx + sx * er * 0.3, ty - R * 0.09), (cx + sx * er * 0.3 + R * 0.06, ty), (cx + sx * er * 0.3, ty + R * 0.07), (cx + sx * er * 0.3 - R * 0.06, ty)], hexc('#7cc8f2'), INK, ow * 0.5)
    if O['sweat'] > 0 or e in ('worried', 'cringe', 'scared'):
        sy = hy - R * 0.45 + ((t * 0.8) % 1) * R * 0.5
        poly(img, cam, [(hx + R * 0.85, sy - R * 0.14), (hx + R * 0.95, sy + R * 0.02), (hx + R * 0.85, sy + R * 0.08), (hx + R * 0.75, sy + R * 0.02)], hexc('#9fdcff'), INK, ow * 0.6)
    if O['mood_fx']:
        if e == 'sleep':
            for k in range(3):
                ph = (t * 0.6 + k / 3) % 1
                text(img, 'z', *cam.p(hx + R * (0.9 + ph * 0.6), hy - R * (0.8 + ph * 1.0)), 'black', int(40 * R / 92 * cam.z * (0.6 + ph)), CREAM, 5, INK, alpha=math.sin(math.pi * ph))
        if e == 'angry':
            text(img, '#@!', *cam.p(hx + R * 1.0, hy - R * 1.2), 'black', int(44 * R / 92 * cam.z), CREAM, 6, INK, rot=0.15 * math.sin(t * 20))
        if e == 'love':
            for k in range(2):
                ph = (t * 0.8 + k / 2) % 1
                poly(img, cam, _heart(hx + R * (1.1 - k * 2.2), hy - R * (0.9 + ph * 0.8), R * 0.18 * math.sin(math.pi * ph)), hexc('#e8415a'), INK, ow * 0.5)

def emo_star(img, cam, x, y, r):
    pts = [(x + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45), y + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45)) for i in range(10)]
    poly(img, cam, pts, hexc('#ffd84a'), INK, max(2, r * 0.12))

def _heart(cx, cy, s, n=24):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        pts.append((cx + 16 * math.sin(a) ** 3 * s / 16, cy - (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * s / 16))
    return pts

def random_cast(seed):
    """deterministic random character options -> dict, for crowds and extras."""
    import random
    r = random.Random(seed)
    hair = r.choice(HAIRS)
    return dict(skin=r.choice(list(SKINS)), hair=hair, hair_col=r.choice(['preto', 'castanho', 'loiro', 'ruivo', 'preto', 'castanho']),
                shirt=r.choice(['#3fa7b0', '#e9785f', '#f3c64b', '#8a6fd1', '#5fb36b', '#e78fa8', '#4a78c9', '#f29b38']),
                pants=r.choice(['#3d4f7a', '#d9c49a', '#5c4a3a', '#2f3b52']), glasses=r.random() < 0.2,
                mustache=r.random() < 0.15, dress=hair in ('long', 'pigtails', 'bun', 'pony') and r.random() < 0.5,
                stripes=r.choice([None, None, None, '#ffffff']), blink_seed=seed,
                hat=r.choice([None] * 14 + HATS[1:]), outfit=r.choice([None] * 6 + OUTFITS[1:]))
