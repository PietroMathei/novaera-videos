"""Nesta Cidade 2012-18 — 'Os abraços no casaco'. Storyboard + desenho de cada plano.
Cada plano: (peso, estilo, função(img, tl, D, gt), é_close)."""
import sys, os, math, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
def _lib(h):
    d = h
    for _ in range(5):
        if os.path.isdir(os.path.join(d, 'biblioteca')): return os.path.join(d, 'biblioteca')
        d = os.path.dirname(d)
    return os.path.join(h, '..', 'biblioteca')
sys.path.insert(0, _lib(HERE))
import numpy as np, cv2
from biblioteca import *
import lib_fx4 as F4, lib_close as LC
from scenes8 import soft, heart
from chars import wheel
from scenes9 import smartphone
import tito as T


# ------------------------------------------------------------------ elenco
PAI = dict(skin='parda', hair='buzz', hair_col='preto', mustache=True, hat='bone', shirt='#c9573a', stripes='#8a3a24', pants='#3a4f7a', blink_seed=2)
RUTE = dict(skin='clara', hair='bun', hair_col='grisalho', glasses=True, age=0.8, shirt='#9a6ae0', dress=True, blink_seed=21)
RAFAEL = dict(skin='escura', hair='afro', hair_col='preto', beard=True, shirt='#4f9b7a', pants='#3a3f52', blink_seed=23)
LAZARO = dict(skin='clara', hair='side', hair_col='branco', age=0.9, shirt='#a9b4c0', pants='#5a5f6a', blink_seed=25)
CROWD = [dict(skin=s, hair=h, hair_col=c, shirt=sh, pants='#3a3f52', blink_seed=40 + i, kid=(i % 3 == 2))
         for i, (s, h, c, sh) in enumerate([('media', 'bangs', 'preto', '#4a78c9'), ('morena', 'braids', 'preto', '#c96a8a'),
                                              ('clara', 'spiky', 'loiro', '#4f9b7a'), ('escura', 'afro', 'preto', '#f7a541'),
                                              ('parda', 'pony', 'castanho', '#9a6ae0'), ('oliva', 'cap', 'castanho', '#3fa7b0'),
                                              ('clara', 'wavy', 'ruivo', '#e3252d'), ('media', 'side', 'preto', '#5a6fb0')])]
TRUCKERS = [dict(PAI, hat='bone', shirt=c, stripes=None, mustache=(i % 2 == 0), skin=sk, blink_seed=60 + i)
            for i, (c, sk) in enumerate([('#4a78c9', 'clara'), ('#5fa04a', 'escura'), ('#e3a33a', 'morena')])]
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d'); GOLD = hexc('#ffd84a')
LEATHER = '#6b4630'; THIN = '#b9c3cf'
PIPO_SKIN = '#e5a77f'; PIPO_SLEEVE = '#f08a3c'

def C(): return Cam(1, 0, 0, 540, 900)
def pipo(img, cam, x, y, s, t, **kw): return T.tito(img, cam, x, y, s, t, **kw)
def darken(img, k):
    if k > 0: img[:] = (img.astype(np.float32) * (1 - k) + np.array([8, 10, 30]) * k).astype(np.uint8)
def bg(name, tod='dia', seed=1, dark=0.0, blur=0):
    def f(img, cam, t):
        SETS[name](img, cam, t, tod, seed); darken(img, dark)
        if blur: fx.blur(img, blur)
    return f
def pop_k(tl, t0=0.0, d=0.25): return clamp((tl - t0) / d)
def named(fn, n): fn.__qualname__ = n; return fn

# ------------------------------------------------------------------ desenhos próprios
HUGP = {'ombro': (-0.62, -0.78), 'peito': (0.05, -0.25), 'bolso': (0.5, 0.62), 'manga': (-1.28, 0.45), 'gola': (0.32, -0.98),
        'a': (-0.4, 0.3), 'b': (0.55, -0.1), 'c': (-0.1, 0.85), 'd': (1.25, 0.4), 'e': (-0.55, -0.35)}

def hug_mark(img, cam, x, y, s, t, k=1.0, big=1.0):
    """um abraço guardado: brilho dourado + coraçãozinho pulsando."""
    if k <= 0: return
    q = back_out(clamp(k / 0.3)); p = 1 + 0.08 * math.sin(t * 5 + x * 0.01)
    soft(img, cam, (x, y), 120 * s * big * q, GOLD, 0.55)
    heart(img, cam, x, y, 34 * s * big * q * p, hexc('#ff8a7a'), max(2, 4 * s))

def casaco(img, cam, x, y, s, t, col=LEATHER, fat=0.0, hugs=(), hk=None, glow=0.0, thin=False, sway=0.0):
    """casaco de frente (cabide). fat 0..1 = mais grosso/pesado. hugs = nomes de HUGP (ou (dx,dy)). hk(i) -> k de cada abraço."""
    w = (150 + 70 * fat) * s * (0.8 if thin else 1.0)
    sw = sway * math.sin(t * 5) * 30 * s
    if glow > 0: soft(img, cam, (x, y), 420 * s, GOLD, 0.6 * glow)
    c = hexc(THIN if thin else col); dk = lerpc(c, INK, 0.3); lt = lerpc(c, CREAM, 0.25)
    for sd in (-1, 1):
        poly(img, cam, [(x + sd * w * 0.72, y - 200 * s), (x + sd * w * 1.55 + sw, y + 150 * s), (x + sd * w * 1.2 + sw, y + 205 * s), (x + sd * w * 0.95, y - 30 * s)], c, INK, 6 * s)
        rect(img, cam, min(x + sd * w * 1.55 + sw, x + sd * w * 1.2 + sw) - 4 * s, y + 150 * s, max(x + sd * w * 1.55 + sw, x + sd * w * 1.2 + sw) + 4 * s, y + 205 * s, dk)
    poly(img, cam, [(x - w * 0.72, y - 200 * s), (x + w * 0.72, y - 200 * s), (x + w + sw * 0.5, y + 240 * s), (x - w + sw * 0.5, y + 240 * s)], c, INK, 6 * s)
    for sd in (-1, 1):
        poly(img, cam, [(x + sd * 20 * s, y - 200 * s), (x + sd * w * 0.72, y - 200 * s), (x + sd * w * 0.5, y - 60 * s), (x + sd * 6 * s, y + 10 * s)], lt, INK, 5 * s)
        rrect(img, cam, x + sd * w * 0.55 - 50 * s, y + 110 * s, x + sd * w * 0.55 + 50 * s, y + 170 * s, 8 * s, dk, INK, 4 * s)
    line(img, cam, (x, y + 10 * s), (x, y + 240 * s), INK, 4 * s)
    if not thin and fat > 0.3:
        for k in range(3): line(img, cam, (x - w * 0.8, y + (40 + k * 60) * s), (x - w * 0.55, y + (40 + k * 60) * s), dk, 4 * s)
    if thin:
        for k in range(3):
            u = (t * 1.5 + k / 3) % 1
            line(img, cam, (x + w * 1.6 + u * 200 * s, y + (k * 90 - 120) * s), (x + w * 1.6 + u * 200 * s + 90 * s, y + (k * 90 - 120) * s), CREAM, 5 * s)
    for i, h in enumerate(hugs):
        dx, dy = HUGP[h] if isinstance(h, str) else h
        hug_mark(img, cam, x + dx * w * 1.0, y + dy * 220 * s, s, t, hk(i) if hk else 1.0)
    return dict(x=x, y=y, w=w)

def cabide(img, cam, x, y, s):
    polyline(img, cam, [(x, y - 250 * s), (x, y - 280 * s), (x + 20 * s, y - 300 * s)], INK, 6 * s)
    polyline(img, cam, [(x - 140 * s, y - 200 * s), (x, y - 250 * s), (x + 140 * s, y - 200 * s)], INK, 8 * s)

def coat_on(img, cam, d, glow=0.0, hugs=(), hk=None, t=0.0):
    """casaco ENORME por cima do Pipo (mangas cobrindo as mãos, até o joelho)."""
    cx, cy = d['chest']; r = d['r']
    if glow > 0: soft(img, cam, (cx, cy + r * 0.6), r * 2.6, GOLD, 0.55 * glow)
    c = hexc(LEATHER); lt = lerpc(c, CREAM, 0.25)
    top = cy - r * 0.45; bot = cy + r * 1.9
    for sd in (-1, 1):
        poly(img, cam, [(cx + sd * r * 0.75, top), (cx + sd * r * 1.55, cy + r * 1.35), (cx + sd * r * 1.05, cy + r * 1.5), (cx + sd * r * 0.8, cy + r * 0.3)], c, INK, r * 0.06)
    poly(img, cam, [(cx - r * 0.85, top), (cx + r * 0.85, top), (cx + r * 1.12, bot), (cx - r * 1.12, bot)], c, INK, r * 0.06)
    for sd in (-1, 1):
        poly(img, cam, [(cx + sd * r * 0.1, top), (cx + sd * r * 0.85, top - r * 0.05), (cx + sd * r * 0.55, cy + r * 0.25), (cx + sd * r * 0.05, cy + r * 0.45)], lt, INK, r * 0.05)
    line(img, cam, (cx, cy + r * 0.45), (cx, bot), INK, r * 0.04)
    for i, h in enumerate(hugs):
        dx, dy = HUGP[h] if isinstance(h, str) else h
        hug_mark(img, cam, cx + dx * r * 0.85, cy + r * 0.6 + dy * r * 1.0, r / 110, t, hk(i) if hk else 1.0)

def baby(img, cam, x, y, s):
    poly(img, cam, ellipse_pts(x, y, 80 * s, 50 * s), hexc('#f3e3f0'), INK, 5 * s)
    circle(img, cam, (x - 60 * s, y - 20 * s), 40 * s, hexc('#8a5a3a'), INK, 5 * s)
    line(img, cam, (x - 72 * s, y - 22 * s), (x - 62 * s, y - 22 * s), INK, 3 * s); line(img, cam, (x - 52 * s, y - 22 * s), (x - 42 * s, y - 22 * s), INK, 3 * s)

def estrada(img, cam, t, night=False):
    img[:] = vgrad(hexc('#141a3a'), hexc('#3a3f6a')) if night else vgrad(hexc('#8fc9ee'), hexc('#fde6b8'))
    if night:
        for k in range(26): circle(img, cam, ((k * 157) % 1080, 60 + (k * 97) % 500), 3, CREAM)
        circle(img, cam, (820, 300), 70, hexc('#fff3c9'))
    else: soft(img, cam, (860, 300), 320, hexc('#fff3c9'), 0.8)
    hill = hexc('#3a4a5a') if night else hexc('#c9a46a')
    poly(img, cam, [(-100, 1250)] + [(x, 1050 + 90 * math.sin(x * 0.006)) for x in range(-100, 1200, 60)] + [(1200, 1250)], hill)
    rect(img, cam, -100, 1250, 1200, 2100, hexc('#2c3a24') if night else hexc('#b9a05a'))
    rect(img, cam, -100, 1380, 1200, 1700, hexc('#2a2a32') if night else hexc('#5a5a64'), INK, 5)
    for k in range(8):
        x = (k * 260 - t * 700) % 1560 - 240
        rect(img, cam, x, 1530, x + 150, 1550, hexc('#f7d26a'))

def caminhao(img, cam, x, y, s, t, lights=False, sz=1.0):
    s = s * sz
    rrect(img, cam, x - 520 * s, y - 360 * s, x + 60 * s, y - 70 * s, 12 * s, hexc('#e9e2d4'), INK, 7 * s)
    text(img, 'CARGA', *cam.p(x - 230 * s, y - 215 * s), 'black', int(70 * s), hexc('#c9573a'), 0, scale=cam.z)
    rrect(img, cam, x + 70 * s, y - 330 * s, x + 300 * s, y - 70 * s, 26 * s, hexc('#c9302c'), INK, 7 * s)
    rrect(img, cam, x + 150 * s, y - 300 * s, x + 280 * s, y - 190 * s, 12 * s, hexc('#a9dcf2'), INK, 5 * s)
    rect(img, cam, x - 520 * s, y - 80 * s, x + 300 * s, y - 50 * s, INK)
    for wx in (-420, -300, 160, 240):
        circle(img, cam, (x + wx * s, y - 40 * s), 48 * s, hexc('#2a2a32'), INK, 6 * s)
        a = t * 12
        line(img, cam, (x + wx * s - 30 * s * math.cos(a), y - 40 * s - 30 * s * math.sin(a)), (x + wx * s + 30 * s * math.cos(a), y - 40 * s + 30 * s * math.sin(a)), hexc('#8a8a92'), 6 * s)
    if lights:
        poly(img, cam, [(x + 300 * s, y - 120 * s), (x + 1100 * s, y - 300 * s), (x + 1100 * s, y + 120 * s)], hexc('#fff3b0'))
    circle(img, cam, (x + 295 * s, y - 115 * s), 18 * s, hexc('#fff8d0'), INK, 3 * s)

def luzinhas(img, cam, t, y0=480, sag=90, x0=-60, x1=1140, n=14):
    pts = [(lerp(x0, x1, k / 40), y0 + sag * math.sin(math.pi * k / 40)) for k in range(41)]
    polyline(img, cam, pts, INK, 4)
    cols = ['#e3252d', '#ffd84a', '#3fbf6a', '#5fb3e0', '#f58fb0']
    for i in range(n):
        u = (i + 0.5) / n; x = lerp(x0, x1, u); y = y0 + sag * math.sin(math.pi * u) + 18
        on = (int(t * 3) + i) % 3 != 0
        c = hexc(cols[i % 5])
        if on: soft(img, cam, (x, y), 46, c, 0.6)
        poly(img, cam, ellipse_pts(x, y, 12, 18), c if on else lerpc(c, INK, 0.5), INK, 3)

def casa_laz(img, cam, t, door=0.0, window=True, lights=True):
    """casinha do Seu Lázaro à noite, janela acesa, luzinhas nas casas vizinhas (não na dele)."""
    img[:] = vgrad(hexc('#1c2348'), hexc('#3a3f6a'))
    for k in range(18): circle(img, cam, ((k * 157) % 1080, 60 + (k * 97) % 300), 3, CREAM)
    for hx, col in ((-260, '#c96a8a'), (1000, '#4f9b7a')):
        rect(img, cam, hx, 640, hx + 340, 1500, lerpc(hexc(col), hexc('#1c2348'), 0.4), INK, 6)
        if lights: luzinhas(img, cam, t, 650, 40, hx, hx + 340, 7)
    rect(img, cam, -60, 1500, W + 60, H + 60, hexc('#56704a'))
    rect(img, cam, 120, 560, 960, 1500, lerpc(hexc('#d8c9a8'), hexc('#1c2348'), 0.45), INK, 8)
    poly(img, cam, [(70, 580), (1010, 580), (540, 330)], lerpc(hexc('#8a6a5a'), INK, 0.35), INK, 8)
    rect(img, cam, 200, 760, 470, 1050, hexc('#ffe39a'), INK, 6)
    soft(img, cam, (335, 905), 200, hexc('#ffe39a'), 0.3)
    if window: chibi(img, cam, 335, 1280, 0.55, t, **dict(LAZARO, expr='sad', pose='idle'))
    rect(img, cam, 200, 1050, 470, 1080, hexc('#7a5234'), INK, 5)
    line(img, cam, (335, 760), (335, 1050), INK, 5); line(img, cam, (200, 905), (470, 905), INK, 5)
    rect(img, cam, 600, 930, 860, 1500, hexc('#3a2a20'), INK, 7)
    q = ease_io(door)
    rect(img, cam, 620, 950, 840, 1500, hexc('#ffe39a'))
    if q < 0.98: poly(img, cam, [(620, 950), (620 + 220 * (1 - q), 965), (620 + 220 * (1 - q), 1490), (620, 1500)], hexc('#7a5234'), INK, 6)

def armario(img, cam, t, glow=0.0, hugs=()):
    rect(img, cam, 120, 260, 960, 1780, hexc('#8a5e3c'), INK, 9)
    rect(img, cam, 170, 310, 910, 1730, hexc('#2e2218'), INK, 5)
    line(img, cam, (170, 420), (910, 420), hexc('#c9c2b6'), 12)
    for sd, x0 in ((-1, 120), (1, 960)):
        poly(img, cam, [(x0, 260), (x0 + sd * 120, 200), (x0 + sd * 120, 1840), (x0, 1780)], hexc('#a8754c'), INK, 7)
    cabide(img, cam, 340, 720, 0.8); casaco(img, cam, 340, 720, 0.8, t, col=PIPO_SLEEVE)
    cabide(img, cam, 690, 760, 1.05); casaco(img, cam, 690, 760, 1.05, t, col=LEATHER, fat=0.6, glow=glow, hugs=hugs)

def bicicleta(img, cam, x, y, s):
    for wx in (-130, 130): polyline(img, cam, [(x + wx * s + 90 * s * math.cos(a), y + 90 * s * math.sin(a)) for a in np.linspace(0, 6.3, 30)], INK, 10 * s)
    polyline(img, cam, [(x - 130 * s, y), (x - 20 * s, y - 120 * s), (x + 100 * s, y - 120 * s), (x + 130 * s, y), (x, y), (x - 130 * s, y)], hexc('#e3252d'), 10 * s)
    line(img, cam, (x - 20 * s, y - 120 * s), (x, y), hexc('#e3252d'), 10 * s)

def termometro(img, cam, x, y, s):
    rrect(img, cam, x - 14 * s, y - 120 * s, x + 14 * s, y + 60 * s, 14 * s, CREAM, INK, 4 * s)
    rect(img, cam, x - 6 * s, y - 100 * s, x + 6 * s, y + 50 * s, RED_)
    circle(img, cam, (x, y + 70 * s), 26 * s, RED_, INK, 4 * s)
    text(img, '39°', *cam.p(x + 90 * s, y - 60 * s), 'black', int(60 * s), RED_, int(6 * s), INK, scale=cam.z)

def celular(img, cam, x, y, s, t, mode='call', arms=0.0):
    """celular com o pai: 'call' (chamando) ou 'video' (pai no posto, braços abrindo com arms 0..1)."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 230, y - 430, x + 230, y + 430, 50, INK, INK, 0)
    if mode == 'call':
        rrect(img, c, x - 205, y - 400, x + 205, y + 400, 38, hexc('#2f6f73'))
        soft(img, c, (x, y - 140), 160, hexc('#5fe08a'), 0.3 + 0.2 * math.sin(t * 8))
        circle(img, c, (x, y - 140), 100, hexc('#c9573a'), CREAM, 6)
        text(img, 'PAI', *c.p(x, y - 140), 'black', 70, CREAM, 0, scale=c.z)
        text(img, 'chamando...', *c.p(x, y + 20), 'semi', 46, CREAM, 0, scale=c.z)
        for sx, col in ((-1, '#e3473d'), (1, '#3fbf6a')): circle(img, c, (x + sx * 110, y + 260), 60, hexc(col), INK, 4)
    else:
        sub = np.zeros_like(img)
        estrada(sub, ID, t, night=True)
        rect(sub, ID, 0, 700, 1080, 860, hexc('#c9302c'), INK, 6)
        text(sub, 'POSTO', 540, 780, 'black', 90, CREAM, 6, INK)
        for i, tk in enumerate(TRUCKERS):
            chibi(sub, ID, 200 + i * 340, 1900, 0.95, t + i, **dict(tk, expr='happy', pose='wave'))
        chibi(sub, ID, 540, 1760, 1.35, t, **dict(PAI, expr='happy' if arms < 0.5 else 'cry_laugh', pose='arms_up' if arms > 0.5 else 'wave'))
        sub = cv2.resize(sub, (int(410 * c.z), int(800 * c.z * 1.0)))
        px, py = c.p(x, y)
        x0 = int(px - sub.shape[1] / 2); y0 = int(py - sub.shape[0] / 2)
        xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + sub.shape[1]), min(H, y0 + sub.shape[0])
        if xb > xa and yb > ya: img[ya:yb, xa:xb] = sub[ya - y0:yb - y0, xa - x0:xb - x0]
        rrect(img, c, x + 60, y - 380, x + 190, y - 330, 20, hexc('#e3252d'))
        text(img, 'AO VIVO', *c.p(x + 125, y - 355), 'black', 28, CREAM, 0, scale=c.z)
    rrect(img, c, x - 50, y - 420, x + 50, y - 404, 8, INK)

def fade_gold(img, a):
    if a > 0: img[:] = (img.astype(np.float32) * (1 - a) + np.array([255, 216, 74]) * a).astype(np.uint8)
# ------------------------------------------------------------------ fábrica de planos
def scene(n, setfn, actors=(), label=None, lcol='#2f3157', ls=1.0, ono=None, push=0.05, pcy=1300, dx=0, extra=None, dark=0.0, post=None):
    """setfn(img, cam, t); actors = [(char|'pipo'|'dog', x, y, s, kw)]; extra(img, cam, tl, D, out) desenha por cima."""
    def f(img, tl, D, gt):
        cam = drift(tl, D, dx) if dx else push_in(tl, D, push, 540, pcy)
        setfn(img, cam, tl); darken(img, dark)
        out = []
        for i, (ch, x, y, s, kw) in enumerate(actors):
            if ch == 'pipo': out.append(pipo(img, cam, x, y, s, tl, **kw))
            elif ch == 'coat': out.append(casaco(img, cam, x, y, s, tl, **kw))
            else:
                o = dict(ch); o.update(kw); out.append(chibi(img, cam, x, y, s, tl + i, **o))
        if extra: extra(img, cam, tl, D, out)
        if post: post(img, tl, D)
        if label: fx3.label_pop(img, ID, 540, 330, label, pop_k(tl, 0.1), lcol, ls)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - (ono[3] if len(ono) > 3 else 0.2), 0.85, col=YEL)
    return named(f, n)

def s_close(char, expr, extras=(), balao=None, bg=None, fill=0.42, talk=False, shout=False, tears=0.0, by=330, pose='idle', look=(0, 0), cx=540, n=None, over=None):
    def f(img, tl, D, gt):
        kw = {}
        if tears: kw['tears'] = clamp(tl / max(D, 0.1)) * tears
        LC.close(img, tl, char, expr, fill, cx, 840, bg=bg, extras=extras, talk=talk, push=0.06, D=D, pose=pose, look=look, **kw)
        if over: over(img, tl, D)
        if balao: F4.balao(img, ID, 540, by, balao, tl - 0.1, (0.0, 1), 62, shout=shout, col=YEL if shout else CREAM)
    return named(f, n or ('s_close_' + (char if isinstance(char, str) else 'x') + '_' + expr))

def s_count(n, lab, c1, c2, draw=None, digits=3):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        if draw: draw(img, C(), tl)
        v = int(n * ease_out(clamp(tl / (D * 0.7))))
        fx3.flip_counter(img, ID, 540, 620, v, tl, 1, digits, 1.2, lab)
    return named(f, 's_count')

def s_lesson(txt, col, c1, c2, draw=None, y=500, n='s_lesson'):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = C()
        if draw: draw(img, cam, tl)
        text(img, txt, 540, y, 'black', 110, col, 14, INK, scale=back_out(clamp(tl / 0.2)) + 0.001, maxw=960)
    return named(f, n)

def s_insert(n, c1, c2, draw, label=None, lcol='#2f3157', ono=None, push=0.07):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, c1, c2)
        cam = push_in(tl, D, push)
        draw(img, cam, tl, D)
        if label: fx3.label_pop(img, ID, 540, 300, label, pop_k(tl, 0.15), lcol, 0.9)
        if ono: fx.ono(img, ID, ono[1], ono[2], ono[0], tl - 0.25, 0.9, col=YEL)
    return named(f, n)

# ------------------------------------------------------------------ planos especiais
NATAL_RUA = bg('rua_noite', 'noite', 4)
def RUA_LUZ(i, c, t): SETS['rua_noite'](i, c, t, 'noite', 4); luzinhas(i, c, t, 420, 70)

def _open_bg(i, c, t):
    RUA_LUZ(i, c, t)
    cabide(i, c, 850, 960, 0.75)
    casaco(i, c, 850, 960, 0.75, t, hugs=('ombro', 'peito', 'bolso', 'manga', 'gola'), glow=0.6)

def s_open(img, tl, D, gt):
    """1º quadro: rosto do Pipo grande + o casaco cheio de abraços brilhando atrás."""
    LC.close(img, tl, 'pipo', 'starstruck', 0.42, 380, 840, bg=_open_bg, push=0.04, D=D + 1)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')
    fx3.label_pop(img, ID, 540, 1090, 'ABRAÇO FICA NO CASACO', 1.0, '#c9573a', 0.78)

def s_end(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'happy', 0.42, 380, 840, bg=_open_bg, push=0.04, D=D + 1, talk=True)
    fx.tag(img, ID, 540, 250, 'NESTA CIDADE', 1.0, col='#2f3157')

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

def s_cta(img, tl, D, gt):  # não usado no Nesta Cidade (o render.py referencia)
    pass

def s_hug_into(img, tl, D, gt):
    """duas pessoas se abraçam e o brilho voa pro casaco."""
    cam = push_in(tl, D, 0.05, 540, 1300)
    RUA_LUZ(img, cam, tl)
    chibi(img, cam, 400, 1850, 1.05, tl, **dict(CROWD[0], expr='happy', pose='hug'))
    chibi(img, cam, 640, 1850, 0.95, tl + 1, **dict(CROWD[4], expr='love', pose='hug'))
    q = clamp((tl - 0.3) / 0.6)
    if 0 < q < 1: hug_mark(img, cam, lerp(520, 520, q), lerp(1250, 1500, q), 1.0, tl, 1.0, 1.4 - 0.6 * q)
    if q >= 1: hug_mark(img, cam, 470, 1500, 1.0, tl, tl - 0.9)
    fx.ono(img, ID, 820, 900, 'APERTO!', tl - 0.2, 0.8, col=YEL)

def _coat_fill(n, fat0=0.0, fat1=0.0):
    keys = list(HUGP.keys())
    def d(img, cam, tl, D):
        f = lerp(fat0, fat1, clamp(tl / max(D, 0.1)))
        casaco(img, cam, 540, 1080, 1.45, tl, fat=f, hugs=keys[:n], hk=lambda i: tl - 0.15 - i * 0.18)
    return d

def s_rute(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['praca'](img, cam, tl, 'tarde', 4)
    fx.snow(img, ID, tl, 70, 2)
    d = chibi(img, cam, 540, 1760, 1.7, tl, **dict(RUTE, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'DONA RUTE', pop_k(tl), '#9a6ae0')

def s_netos(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1350)
    SETS['praca'](img, cam, tl, 'tarde', 4)
    chibi(img, cam, 540, 1700, 1.0, tl, **dict(RUTE, expr='laugh', pose='arms_up'))
    for i in range(10):
        x = 80 + (i % 5) * 230; y = 1880 + (i // 5) * 90
        if tl > 0.1 + i * 0.07: chibi(img, cam, x, y, 0.6, tl + i, **dict(CROWD[i % 8], kid=True, expr='happy', pose='hug'))
    fx.snow(img, ID, tl, 60, 3)

def s_rafael(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['sala'](img, cam, tl, 'tarde', 6)
    d = chibi(img, cam, 540, 1760, 1.7, tl, **dict(RAFAEL, expr='love', pose='hold'))
    baby(img, cam, d['hands'][1][0] - 40, d['hands'][1][1] - 30, 1.0)
    fx3.label_pop(img, ID, 540, 330, 'RAFAEL, PAI NOVO', pop_k(tl), '#4f9b7a', 0.9)

def _pocket(img, cam, tl, D):
    rrect(img, cam, 200, 700, 880, 1500, 40, hexc('#4f9b7a'), INK, 10)
    rrect(img, cam, 300, 1000, 780, 1400, 30, lerpc(hexc('#4f9b7a'), INK, 0.3), INK, 8)
    q = clamp((tl - 0.3) / 0.5)
    hug_mark(img, cam, 540, lerp(700, 1050, q), 1.0, tl, 1.0, 0.7)
    fx.ono(img, ID, 800, 650, 'PLIM', tl - 0.8, 0.7, col=YEL)

def s_lazaro(img, tl, D, gt):
    cam = drift(tl, D, 80)
    SETS['rua'](img, cam, tl, 'tarde', 7); darken(img, 0.25)
    x = lerp(700, 480, clamp(tl / D))
    chibi(img, cam, x, 1760, 1.6, tl, **dict(LAZARO, expr='sad', pose='walk'))
    fx3.label_pop(img, ID, 540, 330, 'SEU LÁZARO', pop_k(tl), '#5a6070')

def s_truck(img, tl, D, gt):
    cam = push_in(tl, D, 0.04, 540, 1300)
    estrada(img, cam, tl)
    caminhao(img, cam, 600, 1600, 0.95, tl)
    fx3.label_pop(img, ID, 540, 330, 'CAMINHONEIRO', pop_k(tl), '#c9302c')

def s_pai(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    estrada(img, cam, 0)
    caminhao(img, cam, 300, 1560, 0.8, 0)
    chibi(img, cam, 760, 1760, 1.6, tl, **dict(PAI, expr='happy', pose='wave'))
    fx3.label_pop(img, ID, 540, 330, 'O MEU PAI', pop_k(tl), '#c9573a')

def s_calendar(n, lab, c1, c2):
    return s_count(n, lab, c1, c2, digits=2)

def s_tree(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['natal'](img, cam, tl, 'noite', 3)
    pipo(img, cam, 540, 1760, 1.7, tl, expr='sad', pose='idle')
    F4.relogio_canto(img, ID, '24/12', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'SEM ELE NO NATAL', pop_k(tl, 0.1), '#2f3157', 0.9)

def s_map(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 900)
    SETS['mapa_cima'](img, cam, tl, 'dia', 3)
    fx2.map_pin(img, ID, 380, 820, pop_k(tl, 0.2), 'MATO GROSSO')
    fx.ono(img, ID, 760, 1300, 'ATRASOU', tl - 0.5, 0.85, col=CREAM)

def s_phone_call(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['natal'](img, cam, tl, 'noite', 3); darken(img, 0.2)
    pipo(img, cam, 540, 1760, 1.75, tl, expr='worried', pose='phone')
    fx.ono(img, ID, 820, 900, 'TRIM', tl - 0.1, 0.7, col=YEL)

def s_hangup(img, tl, D, gt):
    fx.sunburst(img, tl, '#2f3157', '#5a6fb0')
    cam = push_in(tl, D, 0.07)
    celular(img, cam, 540, 1000, 1.3, tl, 'call')
    if tl > D * 0.5:
        fx.ono(img, ID, 540, 1500, 'CLIC', tl - D * 0.5, 1.0, col=CREAM)

def s_stomp(img, tl, D, gt):
    cam = drift(tl, D, 90)
    SETS['quarto'](img, cam, tl, 'noite', 2); darken(img, 0.2)
    x = lerp(250, 700, clamp(tl / D))
    pipo(img, cam, x, 1760, 1.7, tl, expr='angry', pose='walk')
    fx.ono(img, ID, 820, 800, 'PLOFT!', tl - 0.3, 0.9, col=YEL)

def _rage(word, col):
    def f(img, tl, D, gt):
        fx.sunburst(img, tl, '#8a1f1a', '#c9302c')
        cam = push_in(tl, D, 0.06)
        if word == 'CAMINHÃO': caminhao(img, cam, 640, 1300, 1.2, tl)
        elif word == 'ESTRADA': estrada(img, cam, tl); darken(img, 0.3)
        else: SETS['natal'](img, cam, tl, 'noite', 3); darken(img, 0.4)
        F4.texto_impacto(img, word + '.', clamp(tl / 0.2), YEL, 600, 150)
    return named(f, 's_rage_' + word.lower())

def s_wardrobe(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['quarto'](img, cam, tl, 'noite', 2); darken(img, 0.3)
    armario(img, cam, tl)
    fx3.label_pop(img, ID, 540, 160, 'O CASACO DELE', pop_k(tl, 0.4), '#6b4630')

def _leather(img, cam, tl, D):
    cabide(img, cam, 540, 1080, 1.5); casaco(img, cam, 540, 1080, 1.5, tl, fat=0.6)

def s_wear(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['quarto'](img, cam, tl, 'noite', 2); darken(img, 0.2)
    d = pipo(img, cam, 540, 1760, 1.8, tl, expr='shock' if tl > D * 0.5 else 'neutral', pose='arms_up', excl=False)
    coat_on(img, cam, d, t=tl)
    fx3.label_pop(img, ID, 540, 330, 'ENORME', pop_k(tl, 0.2), '#6b4630')

def s_heavy(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['quarto'](img, cam, tl, 'noite', 2); darken(img, 0.2)
    d = pipo(img, cam, 540, 1760 + 30 * ease_out(clamp(tl / 0.4)), 1.8, tl, expr='dizzy', pose='idle')
    coat_on(img, cam, d, t=tl)
    fx.ono(img, ID, 820, 900, 'TUM!', tl - 0.1, 0.9, col=YEL)
    fx3.label_pop(img, ID, 540, 330, 'PESADO', pop_k(tl, 0.1), '#2f3157')

def _shoulder(img, cam, tl, D):
    casaco(img, cam, 640, 1250, 2.2, tl, fat=0.6, hugs=('ombro',), hk=lambda i: tl - 0.2)

def _chest(img, cam, tl, D):
    casaco(img, cam, 540, 1150, 2.0, tl, fat=0.6, hugs=('peito',), hk=lambda i: tl - 0.2)

def _part(h, cx, cy, sc):
    def d(img, cam, tl, D): casaco(img, cam, cx, cy, sc, tl, fat=0.6, hugs=(h,), hk=lambda i: tl - 0.1)
    return d

def s_bike(img, tl, D, gt):
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    cam = push_in(tl, D, 0.06)
    def ph(i, t):
        SETS['rua'](i, C(), 0, 'dia', 3)
        bicicleta(i, C(), 520, 1700, 1.3)
        pipo(i, C(), 520, 1700, 0.85, 0, expr='scared', pose='arms_up')
        chibi(i, C(), 820, 1880, 1.1, 0, **dict(PAI, hat=None, expr='happy', pose='hug'))
    fx.polaroid(img, cam, 540, 900, ph, tl, 1.25, -0.05, 0.6, 'A BICICLETA')

def s_fever_road(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    estrada(img, cam, tl, night=True)
    caminhao(img, cam, 520, 1620, 0.8, tl, lights=True)
    F4.relogio_canto(img, ID, '03:40', pop_k(tl))
    fx3.label_pop(img, ID, 540, 330, 'A NOITE INTEIRA', pop_k(tl, 0.1), '#2f3157')

def s_fever_bed(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['quarto_madrugada'](img, cam, tl, 'noite', 2)
    pipo(img, cam, 330, 1760, 1.45, tl, expr='sleep', pose='idle')
    termometro(img, cam, 220, 1300, 1.2)
    if tl > D * 0.35: chibi(img, cam, 760, 1760, 1.5, tl, **dict(PAI, expr='love', pose='hug'))
    fx3.label_pop(img, ID, 540, 330, 'FEBRE', pop_k(tl), '#e3252d')

def s_coat_full(img, tl, D, gt):
    fx.sunburst(img, tl, '#e3a33a', '#f7d26a')
    cam = push_in(tl, D, 0.06)
    casaco(img, cam, 540, 1080, 1.45, tl, fat=0.7, hugs=list(HUGP.keys()), hk=lambda i: tl - i * 0.08, glow=0.5)
    fx3.label_pop(img, ID, 540, 280, 'CHEIO', pop_k(tl, 0.2), '#c9573a')

def s_truck_alone(img, tl, D, gt):
    cam = drift(tl, D, 60)
    estrada(img, cam, tl, night=True)
    caminhao(img, cam, 520, 1620, 0.8, tl, lights=True)
    fx3.label_pop(img, ID, 540, 330, 'SEM O CASACO', pop_k(tl, 0.1), '#2f3157')

def s_hanging(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1000)
    SETS['quarto'](img, cam, tl, 'noite', 2); darken(img, 0.35)
    armario(img, cam, tl, glow=0.7, hugs=('ombro', 'peito', 'bolso', 'gola', 'a', 'b'))
    fx3.label_pop(img, ID, 540, 160, 'CHEIO DE MIM', pop_k(tl, 0.3), '#c9573a')

def s_walk(img, tl, D, gt):
    cam = drift(tl, D, 100)
    RUA_LUZ(img, cam, tl)
    x = lerp(200, 800, clamp(tl / D))
    d = pipo(img, cam, x, 1760, 1.7, tl, expr='determined', pose='walk')
    coat_on(img, cam, d, t=tl)

def s_laz_window(img, tl, D, gt):
    cam = push_in(tl, D, 0.07, 335, 1000)
    casa_laz(img, cam, tl)
    fx3.label_pop(img, ID, 540, 330, 'SOZINHO', pop_k(tl, 0.2), '#5a6070')

def _laz_bg(i, c, t): casa_laz(i, c, t, window=False); fx.blur(i, 7)
def _laz_door(i, c, t): casa_laz(i, c, t, door=1.0, window=False); fx.blur(i, 7)

def s_laz_lights(img, tl, D, gt):
    LC.close(img, tl, LAZARO, 'sad', 0.40, 540, 900, bg=_laz_bg, push=0.05, D=D)
    luzinhas(img, ID, tl, 1550, 60, -60, 1140, 12)
    fx3.label_pop(img, ID, 540, 300, 'AS LUZINHAS DOS OUTROS', pop_k(tl, 0.2), '#2f3157', 0.8)

def _knock(img, cam, tl, D):
    k = (tl * 3) % 1
    rect(img, cam, 300, 1300, 780, 2000, hexc('#7a5234'), INK, 7)
    fx3.hand_insert(img, cam, tl, 'right', (560 + 30 * math.sin(k * 6.28), 1500), None, PIPO_SKIN, LEATHER, 1.0)
    for j in range(2):
        if tl > 0.25 + j * 0.3: fx.ono(img, ID, 330 + j * 300, 1050, 'TOC', tl - 0.25 - j * 0.3, 0.85, col=CREAM)

def s_hug_laz(img, tl, D, gt, tight=False):
    cam = push_in(tl, D, 0.05, 540, 1250)
    casa_laz(img, cam, tl, door=1.0, window=False)
    chibi(img, cam, 680, 1760, 1.6, tl, **dict(LAZARO, expr='cry' if tight else 'shock', pose='hug' if tight else 'idle'))
    d = pipo(img, cam, 400, 1760, 1.25, tl, expr='happy', pose='hug')
    coat_on(img, cam, d, t=tl)
    if tight:
        fx2.live_hearts(img, ID, tl, 8, 900, 7)
        fx.ono(img, ID, 830, 800, 'FORTE!', tl - 0.3, 0.9, col=YEL)
    else:
        fx3.label_pop(img, ID, 540, 300, 'SEM MOTIVO', pop_k(tl, 0.2), '#c9573a')
def s_hug_laz2(img, tl, D, gt): s_hug_laz(img, tl, D, gt, True)

def s_line(img, tl, D, gt):
    cam = drift(tl, D, 90)
    casa_laz(img, cam, tl, door=1.0, window=False)
    luzinhas(img, cam, tl, 560, 50, 120, 960, 10)
    for i in range(7):
        x = 950 - i * 150 + 0 * tl
        chibi(img, cam, x, 1950 + 20 * (i % 2), 0.78, tl + i, **dict(CROWD[i % 8], expr='happy', pose='walk' if i else 'hug', hat='gorro' if i % 3 == 0 else None))
    fx3.label_pop(img, ID, 540, 300, 'A RUA INTEIRA', pop_k(tl, 0.1), '#c9302c')

def s_laz_coat(img, tl, D, gt):
    fx.sunburst(img, tl, '#e3a33a', '#f7d26a')
    cam = push_in(tl, D, 0.06)
    f = clamp(tl / D)
    casaco(img, cam, 540, 1080, 1.45, tl, col='#5a6fb0' if f > 0.5 else THIN, thin=f < 0.5, fat=f, hugs=list(HUGP.keys()), hk=lambda i: tl - 0.1 - i * 0.12, glow=f * 0.6)
    fx3.label_pop(img, ID, 540, 280, 'PESADO DE VERDADE', pop_k(tl, 0.1), '#c9573a', 0.85)

def s_midnight(img, tl, D, gt):
    fx.sunburst(img, tl, '#1c2348', '#3a3f6a')
    fx2.fireworks(img, ID, tl, 3, 4)
    fx2.clock_ff(img, ID, 540, 900, tl * 0.2, 1, 260, None)
    text(img, '00:00', 540, 1350, 'black', 150, YEL, 12, INK)

def s_ring(img, tl, D, gt):
    fx.sunburst(img, tl, '#2f6f73', '#5fb3a4')
    cam = push_in(tl, D, 0.07)
    celular(img, cam, 540, 1000, 1.35, tl, 'call')
    fx.ono(img, ID, 820, 420, 'TRIM!', tl - 0.1, 0.9, col=YEL)

def s_posto(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    estrada(img, cam, 0, night=True)
    rect(img, cam, 40, 700, 1040, 860, hexc('#c9302c'), INK, 6)
    text(img, 'POSTO', *cam.p(540, 780), 'black', 90, CREAM, 6, INK, scale=cam.z)
    for x in (200, 880): rect(img, cam, x - 20, 860, x + 20, 1400, hexc('#c9c2b6'), INK, 5)
    caminhao(img, cam, 520, 1450, 0.7, 0)
    for i, tk in enumerate(TRUCKERS):
        chibi(img, cam, 150 + i * 330, 1900, 0.95, tl + i, **dict(tk, expr='happy', pose='wave'))
    chibi(img, cam, 540, 1950, 1.05, tl, **dict(PAI, expr='happy', pose='phone'))
    fx3.label_pop(img, ID, 540, 300, 'POSTO DE ESTRADA', pop_k(tl, 0.1), '#2f3157')

def s_video(img, tl, D, gt):
    fx.sunburst(img, tl, '#c98a4a', '#f0c48a')
    cam = push_in(tl, D, 0.06)
    celular(img, cam, 540, 980, 1.6, tl, 'video', arms=clamp((tl - 0.4) / 0.4))

def s_feel(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1300)
    SETS['natal'](img, cam, tl, 'noite', 3)
    g = clamp((tl - 0.3) / 0.8)
    d = pipo(img, cam, 540, 1760, 1.8, tl, expr='cry_laugh' if g > 0.5 else 'shock', pose='hug')
    coat_on(img, cam, d, glow=g, hugs=('ombro', 'peito', 'a', 'b'), hk=lambda i: tl - 0.4 - i * 0.12, t=tl)
    fx3.label_pop(img, ID, 540, 330, 'EU SENTI', pop_k(tl, 0.3), '#c9573a')

def s_aqui_fora(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1200)
    SETS['cidade'](img, cam, tl, 'tarde', 5)
    fx3.label_pop(img, ID, 540, 330, 'AQUI FORA', pop_k(tl), '#2f3157')
    text(img, 'ABRAÇO FICA NA GENTE.', 540, 660, 'black', 90, CREAM, 12, INK, scale=back_out(clamp((tl - 0.3) / 0.2)) + 0.001, maxw=940)

def _two_hugs(img, cam, t):
    chibi(img, cam, 300, 1850, 0.95, t, **dict(CROWD[1], expr='happy', pose='hug'))
    chibi(img, cam, 470, 1850, 0.8, t + 1, **dict(CROWD[2], expr='love', pose='hug'))
    celular(img, cam, 800, 1450, 0.6, t, 'video', arms=1.0)

def s_final_q(img, tl, D, gt):
    cam = push_in(tl + 3, D + 3, 0.05, 540, 1350)
    casa_laz(img, cam, tl, door=1.0, window=False)
    luzinhas(img, cam, tl, 560, 50, 120, 960, 10)
    chibi(img, cam, 640, 1900, 1.1, tl, **dict(LAZARO, shirt='#5a6fb0', expr='happy', pose='hug'))
    d = pipo(img, cam, 400, 1950, 0.85, tl, expr='happy', pose='hug'); coat_on(img, cam, d, glow=0.5, t=tl)
    fx.question_box(img, C(), 540, 620, 'E VOCÊ? QUEM VOCÊ ABRAÇARIA AGORA, SE PUDESSE?', clamp(tl / 0.25) * 0.9 + 0.1)

def s_final_q2(img, tl, D, gt):
    LC.close(img, tl, dict(LAZARO, shirt='#5a6fb0'), 'orgulho', 0.42, 540, 1000, bg=_laz_door, push=0.05, D=D)
    fx.question_box(img, C(), 540, 520, 'E VOCÊ? QUEM VOCÊ ABRAÇARIA AGORA, SE PUDESSE?', 1.0)

# ------------------------------------------------------------------ storyboard (planos por fala)
PIPOC = lambda expr, **kw: s_close('pipo', expr, **kw)
PAIC = lambda expr, **kw: s_close(PAI, expr, **kw)
LAZC = lambda expr, **kw: s_close(LAZARO, expr, **kw)
QUARTO_N = bg('quarto', 'noite', 2, 0.25); NATAL = bg('natal', 'noite', 3); PRACA = bg('praca', 'tarde', 4)
EST_N = lambda i, c, t: estrada(i, c, t, night=True); EST_D = lambda i, c, t: estrada(i, c, t)
SALA = bg('sala', 'tarde', 6); RUA_T = bg('rua', 'tarde', 7, 0.25)

s_coat_macro = s_insert('s_coat_macro', '#e3a33a', '#f7d26a', _coat_fill(5), 'GUARDADO NO CASACO', '#c9573a', ono=('PLIM!', 820, 1650))
s_heavier = s_insert('s_heavier', '#8a5e3c', '#c98a4a', _coat_fill(8, 0.0, 1.0), 'MAIS PESADO', '#6b4630', ono=('TUM', 820, 1650))
s_warm = s_insert('s_warm', '#e98a4a', '#f7c46a', lambda i, c, tl, D: (casaco(i, c, 540, 1080, 1.45, tl, fat=1.0, hugs=list(HUGP.keys()), glow=0.4 + 0.3 * math.sin(tl * 4))), 'MAIS QUENTINHO', '#c9573a')
s_pocket = s_insert('s_pocket', '#4f9b7a', '#8fd0a8', _pocket, 'COUBE NO BOLSO', '#4f9b7a')
s_thin = s_insert('s_thin', '#5a6070', '#8a93a6', lambda i, c, tl, D: (cabide(i, c, 540, 1080, 1.6), casaco(i, c, 540, 1080, 1.6, tl, thin=True, sway=1.0)), 'LEVE DEMAIS', '#5a6070')
s_leather = s_insert('s_leather', '#6b4630', '#a8754c', _leather, 'COURO VELHO', '#6b4630')
s_shoulder = s_insert('s_shoulder', '#e3a33a', '#f7d26a', _shoulder, 'NO OMBRO', '#c9573a', ono=('TUM-TUM', 300, 1700))
s_chest = s_insert('s_chest', '#e98a6a', '#f7c4a6', _chest, 'NO PEITO', '#c9573a')
s_bolso = s_insert('s_bolso', '#e3a33a', '#f7d26a', _part('bolso', 300, 900, 2.6), 'BOLSO', '#c9573a', push=0.1)
s_manga = s_insert('s_manga', '#e98a4a', '#f7c46a', _part('manga', 900, 900, 2.6), 'MANGA', '#c9573a', push=0.1)
s_gola = s_insert('s_gola', '#e3a33a', '#f7d26a', _part('gola', 420, 1400, 2.6), 'GOLA', '#c9573a', push=0.1)
s_knock = s_insert('s_knock', '#c9573a', '#e98a6a', _knock, 'TOC TOC', '#2f3157')

SB = [
 [(1.0, 'quente', s_open, True), (1.2, 'noite', s_hug_into, False), (1.2, 'quente', s_coat_macro, False), (0.9, 'quente', PIPOC('deslumbrado', bg=RUA_LUZ), True)],   # 0 regra
 [(1.2, 'quente', s_heavier, False), (1.1, 'quente', s_warm, False), (0.9, 'quente', PIPOC('happy', bg=RUA_LUZ, extras=['coracoes']), True)],
 [(1.2, 'quente', s_rute, False), (0.8, 'quente', s_count(40, 'NETOS', '#9a6ae0', '#c9a6f0', digits=2), False), (1.2, 'quente', s_netos, False), (0.9, 'quente', s_close(RUTE, 'gargalhada', bg=PRACA), True)],
 [(1.2, 'quente', s_rafael, False), (1.1, 'quente', s_pocket, False), (0.9, 'quente', s_close(RAFAEL, 'apaixonado', bg=SALA), True)],
 [(1.4, 'frio', s_lazaro, False), (1.1, 'frio', s_thin, False), (1.0, 'frio', LAZC('sad', bg=RUA_T, extras=['gelo']), True)],
 [(1.2, 'quente', s_truck, False), (1.1, 'quente', s_pai, False), (0.8, 'quente', s_count(20, 'DIAS NA ESTRADA', '#c9573a', '#e98a6a', digits=2), False), (0.8, 'quente', s_count(4, 'DIAS EM CASA', '#4f9b7a', '#8fd0a8', digits=1), False), (0.9, 'quente', PAIC('happy', bg=EST_D), True)],
 [(1.2, 'noite', s_tree, False), (1.1, 'frio', s_map, False), (0.9, 'frio', PIPOC('sad', bg=NATAL), True)],
 [(1.0, 'noite', s_phone_call, False), (1.3, 'noite', PAIC('sad', bg=EST_N, talk=True, balao='ANO QUE VEM EU COMPENSO.'), True)],
 [(1.2, 'frio', PIPOC('sad', bg=NATAL, talk=True, balao='TÁ BOM, PAI.', tears=0.4), True), (0.8, 'frio', s_hangup, False)],
 [(1.1, 'noite', s_stomp, False), (0.9, 'drama', PIPOC('furia', bg=QUARTO_N), True), (0.7, 'drama', _rage('CAMINHÃO', 0), False), (0.7, 'drama', _rage('ESTRADA', 0), False), (0.7, 'drama', _rage('NATAL', 0), False)],
 [(1.3, 'noite', s_wardrobe, False), (1.1, 'noite', s_leather, False), (0.9, 'noite', PIPOC('shock', bg=QUARTO_N), True)],
 [(1.1, 'noite', s_wear, False), (1.0, 'noite', s_heavy, False)],
 [(1.0, 'sonho', PIPOC('congelado', bg=QUARTO_N, extras=['faisca']), True), (1.0, 'sonho', s_shoulder, False), (1.4, 'sepia', s_bike, False)],
 [(1.0, 'sonho', s_chest, False), (1.2, 'noite', s_fever_road, False), (1.3, 'sepia', s_fever_bed, False)],
 [(0.6, 'quente', s_bolso, False), (0.6, 'quente', s_manga, False), (0.6, 'quente', s_gola, False), (1.1, 'sonho', s_coat_full, False), (1.1, 'sonho', PIPOC('chorando_rio', bg=QUARTO_N), True)],
 [(1.2, 'noite', s_truck_alone, False), (1.2, 'sonho', s_hanging, False), (1.2, 'sonho', PIPOC('orgulho', bg=QUARTO_N, tears=0.5), True)],
 [(1.3, 'noite', s_walk, False), (1.2, 'noite', s_laz_window, False), (1.4, 'frio', s_laz_lights, True)],
 [(1.0, 'noite', s_knock, False), (1.3, 'noite', s_hug_laz, False), (0.9, 'quente', PIPOC('happy', bg=_laz_door), True)],
 [(1.1, 'frio', LAZC('congelado', bg=_laz_door), True), (1.3, 'sonho', s_hug_laz2, False), (1.0, 'sonho', LAZC('chorando_rio', bg=_laz_door), True)],
 [(1.4, 'noite', s_line, False), (1.2, 'quente', s_laz_coat, False), (1.0, 'quente', LAZC('gargalhada', bg=_laz_door), True)],
 [(1.0, 'noite', s_midnight, False), (0.9, 'noite', s_ring, False), (1.3, 'noite', s_posto, False), (0.9, 'quente', PAIC('cry_laugh', bg=EST_N), True)],
 [(1.4, 'quente', s_video, False), (1.3, 'sonho', s_feel, False), (1.1, 'sonho', PIPOC('chorando_rio', bg=NATAL, extras=['coracoes']), True)],
 [(1.2, 'quente', PIPOC('happy', bg=RUA_LUZ, talk=True), True), (1.0, 'quente', s_aqui_fora, False),
  (1.0, 'quente', s_lesson('ENTÃO DÁ. HOJE.', YEL, '#c9573a', '#e98a6a'), False),
  (1.2, 'quente', s_lesson('PERTO E LONGE.', CREAM, '#4f9b7a', '#8fd0a8', _two_hugs, y=420, n='s_lesson2'), False)],
 [(1.0, 'noite', s_final_q, False), (1.1, 'noite', s_final_q2, True)],
 [(1.0, 'quente', s_end, True), (0.06, 'quente', loop_end, True)],
]

def build(words_json=os.path.join(HERE, 'vo', 'words.json'), lead=0.12):
    d = json.load(open(words_json))
    t = lead; lines = []
    for x in d:
        st = t; sp = x['speech_end']
        lines.append(dict(start=st, dur=x['dur'], speech_end=st + sp, words=[(w[0], st + w[1], st + w[2]) for w in x['words']], spk=x['spk'], text=x['text']))
        t = st + sp + 0.06 + x['gap']
    total = t
    shots = []
    for i, ln in enumerate(lines):
        a = ln['start'] if i else 0.0
        b = lines[i + 1]['start'] if i + 1 < len(lines) else total
        plan = SB[i]; tw = sum(p[0] for p in plan); u = a
        for w, style, fn, cl in plan:
            dd = (b - a) * w / tw
            if fn is loop_end: dd = 1 / 30 * 2; u = b - dd
            shots.append(dict(a=u, b=u + dd, style=style, fn=fn, line=i, close=cl)); u += dd
    if shots[-1]['fn'] is loop_end: shots[-2]['b'] = shots[-1]['a']
    return lines, shots, total
