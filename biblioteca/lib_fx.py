"""FX – graphic inserts, transitions, weather and word-by-word captions in the style of the references."""
import math, random
import numpy as np, cv2
from gfx import *
from chars import sparkle
from scenes8 import soft

YEL = hexc('#ffd84a')

# ---------- backgrounds / grading ----------
def sunburst(img, t, c1='#f7a541', c2='#ffcf7a', n=18, cx=540, cy=820, spin=0.15):
    img[:] = hexc(c2)
    R = 2600
    for k in range(n):
        a0 = k * 2 * math.pi / n + t * spin; a1 = a0 + math.pi / n
        poly(img, ID, [(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R), (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], hexc(c1))
    soft(img, ID, (cx, cy), 700, hexc('#fff6d8'), 0.6)

BURSTS = [('#f7a541', '#ffcf7a'), ('#f58fb0', '#ffc6d9'), ('#7fc96a', '#c9efb3'), ('#7f9cf5', '#c3d1ff'), ('#b48bd6', '#e2cff5'), ('#f2d04b', '#fff0a6')]

def sepia(img, amt=1.0):
    g = img.astype(np.float32)
    m = np.array([[0.393, 0.769, 0.189], [0.349, 0.686, 0.168], [0.272, 0.534, 0.131]], np.float32)
    s = np.clip(g @ m.T, 0, 255) * 0.92 + 12
    np.copyto(img, np.clip(g * (1 - amt) + s * amt, 0, 255).astype(np.uint8))

def grade(img, mode):
    """'tarde' warm, 'noite' cool dark, 'sepia' flashback, 'cinza' sadness, 'sonho' dreamy"""
    g = img.astype(np.float32)
    if mode == 'tarde': g = g * np.array([1.06, 0.97, 0.86]) + np.array([12, 4, 0])
    elif mode == 'noite': g = g * np.array([0.55, 0.6, 0.85])
    elif mode == 'cinza':
        l = g.mean(axis=2, keepdims=True); g = g * 0.3 + l * 0.7
    elif mode == 'sonho': g = g * 0.85 + np.array([40, 30, 50])
    elif mode == 'sepia': sepia(img); return
    np.copyto(img, np.clip(g, 0, 255).astype(np.uint8))

def blur(img, k):
    if k > 0.5: cv2.GaussianBlur(img, (0, 0), k, dst=img)

def whip(img, amt, horizontal=True):
    """motion-blur whip pan transition (amt 0..1)."""
    if amt <= 0.02: return
    k = int(5 + amt * 90) | 1
    ker = np.zeros((k, k), np.float32)
    if horizontal: ker[k // 2, :] = 1.0 / k
    else: ker[:, k // 2] = 1.0 / k
    np.copyto(img, cv2.filter2D(img, -1, ker))

# ---------- inserts ----------
def counter_badge(img, cam, x, y, txt, s=1.0, col='#2b2f3a', fg=None, title=None):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt, 'black', 96, fg or hexc('#7ef07e'), 0, INK, 1200)
    w = rgba.shape[1] / 2 + 50
    rrect(img, c, x - w - 10, y - 90, x + w + 10, y + 90, 30, hexc('#f3c64b'), INK, 8)
    rrect(img, c, x - w, y - 70, x + w, y + 70, 22, hexc(col), INK, 5)
    if title:
        rrect(img, c, x - w + 30, y - 130, x + w - 30, y - 80, 14, CREAM, INK, 5)
        text(img, title, *c.p(x, y - 105), 'black', 34, INK, 0, scale=c.z)
    blit_rgba(img, rgba, *c.p(x, y), c.z)

def tag(img, cam, x, y, txt, s=1.0, col='#2f6f73', fg=None):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt, 'black', 56, fg or CREAM, 0, INK, 1000)
    w = rgba.shape[1] / 2 + 34
    rrect(img, c, x - w, y - 50, x + w, y + 50, 18, hexc(col), INK, 6)
    blit_rgba(img, rgba, *c.p(x, y), c.z)

def big_number(img, cam, x, y, txt, s=1.0, col=YEL, ring=False):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    if ring: polyline(img, c, ellipse_pts(x, y, 170, 150), hexc('#e3252d'), 14, True)
    text(img, txt, *c.p(x, y), 'black', 190, col, 14, INK, scale=c.z)

def doc_card(img, cam, x, y, kind='extrato', s=1.0, rows=None, title=None, rot=0.0):
    """kinds: extrato, jornal, prova, contracheque, lista, carta, receita, boleto"""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rr = lambda *a, **k: rrect(img, c, *a, **k)
    rr(x - 230, y - 300, x + 230, y + 300, 18, hexc('#fffaf0'), INK, 7)
    head = {'extrato': ('#c9302c', 'EXTRATO'), 'jornal': ('#2b2f3a', 'JORNAL DA CIDADE'), 'prova': ('#3f63b8', 'PROVA'),
            'contracheque': ('#2f8f5a', 'CONTRACHEQUE'), 'lista': ('#8a5e3c', 'FIADO'), 'carta': ('#b884a8', 'CARTA'),
            'receita': ('#3fa7b0', 'RECEITA'), 'boleto': ('#e9a23b', 'BOLETO')}[kind]
    rect(img, c, x - 230, y - 300, x + 230, y - 200, hexc(head[0]), INK, 7)
    text(img, title or head[1], *c.p(x, y - 250), 'black', 40, CREAM, 0, scale=c.z)
    rows = rows or [('—', '—')] * 6
    for i, (a, b) in enumerate(rows[:7]):
        yy = y - 150 + i * 62
        text_left(img, str(a), c.p(x - 200, yy), 'xbold', 30, INK)
        rgba = text_rgba(str(b), 'xbold', 30, hexc('#c9302c') if str(b).startswith('-') else INK, 0, INK, 400)
        blit_rgba(img, rgba, *c.p(x + 200 - rgba.shape[1] / 2, yy), c.z)
        line(img, c, (x - 200, yy + 26), (x + 200, yy + 26), hexc('#e3dccd'), 3)
    if kind == 'jornal':
        rect(img, c, x - 200, y - 170, x + 20, y + 40, hexc('#d9d6cf'), INK, 4)

def text_left(img, s, p, font_, size, col):
    rgba = text_rgba(s, font_, size, col, 0, INK, 1400)
    blit_rgba(img, rgba, p[0] + rgba.shape[1] / 2, p[1])

def polaroid(img, cam, x, y, draw_fn, t, s=1.0, rot=-0.06, sepia_amt=1.0, caption=None):
    """draws a polaroid photo; draw_fn(sub_img, t) paints the picture at full res."""
    pic = np.zeros((H, W, 3), np.uint8); draw_fn(pic, t)
    if sepia_amt: sepia(pic, sepia_amt)
    pw, ph = int(560 * s * cam.z), int(620 * s * cam.z)
    small = cv2.resize(pic[250:1750], (pw - int(60 * s), int(ph * 0.78)))
    card = np.full((ph, pw, 3), 250, np.uint8); card[int(30 * s):int(30 * s) + small.shape[0], int(30 * s):int(30 * s) + small.shape[1]] = small
    cv2.rectangle(card, (0, 0), (pw - 1, ph - 1), (40, 40, 40), max(3, int(6 * s)))
    rgba = np.dstack([card, np.full(card.shape[:2], 255, np.uint8)])
    blit_rgba(img, rgba, *cam.p(x, y), 1.0, 1.0, rot)
    if caption: text(img, caption, *cam.p(x, y + 250 * s), 'bold_it', int(40 * s), INK, 0, rot=rot)

ONO = ['TOC!', 'TOC TOC!', 'PLOFT!', 'RONC!', 'SHHH!', 'BZZZZ', 'PRIIII!', 'CRASH!', 'POW!', 'TRIM!', 'SNIF', 'UAU!', 'TCHAU!', 'BUM!', 'NHAC!', 'PLIM!']

def ono(img, cam, x, y, txt, k, s=1.0, col=YEL, rot=-0.08):
    """onomatopoeia burst; k = seconds since it started."""
    if k < 0 or k > 1.0: return
    sc = back_out(min(1, k / 0.14), 2.2) * s * (1 - 0.3 * seg(k, 0.7, 1.0))
    c = Cam(cam.z * sc, cam.ox, cam.oy, x, y)
    pts = []
    for i in range(20):
        a = i * math.pi / 10; r = 190 if i % 2 == 0 else 130
        pts.append((x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 0.8))
    poly(img, c, pts, CREAM, INK, 7)
    text(img, txt, *c.p(x, y), 'black', 84, col, 10, INK, scale=c.z, rot=rot + 0.04 * math.sin(k * 30))

def thought(img, cam, x, y, s, draw_fn=None, t=0.0, src=None):
    if s <= 0.02: return
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    for i, (dx, dy, r) in enumerate(((-140, 0, 110), (-60, -70, 120), (60, -70, 120), (140, 0, 110), (60, 60, 110), (-60, 60, 110), (0, 0, 130))):
        circle(img, c, (x + dx, y + dy), r, CREAM, INK, 6)
    for i, (dx, dy, r) in enumerate(((-140, 0, 106), (-60, -70, 116), (60, -70, 116), (140, 0, 106), (60, 60, 106), (-60, 60, 106), (0, 0, 126))):
        circle(img, c, (x + dx, y + dy), r, CREAM)
    if src:
        for k in range(3):
            circle(img, c, (lerp(x, src[0], 0.6 + k * 0.15), lerp(y + 140, src[1], 0.6 + k * 0.15)), 26 - k * 7, CREAM, INK, 4)
    if draw_fn: draw_fn(img, c, x, y)

def arrow(img, cam, x, y, t, s=1.0, col=YEL, down=True):
    b = 18 * math.sin(t * 6)
    d = 1 if down else -1
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    pts = [(x - 30, y - 90 * d + b * d), (x + 30, y - 90 * d + b * d), (x + 30, y - 20 * d + b * d), (x + 70, y - 20 * d + b * d), (x, y + 50 * d + b * d), (x - 70, y - 20 * d + b * d), (x - 30, y - 20 * d + b * d)]
    poly(img, c, pts, col, INK, 7)

def cta_bar(img, cam, t, got, goal, items=(('curtida', '+1'), ('comentário', '+5'), ('salvar', '+10'), ('compartilhar', '+20')), y=260):
    rrect(img, cam, 120, y - 70, 960, y + 70 + 60 * len(items), 26, hexc('#1f2333'), INK, 6)
    text(img, f'{got:,} / {goal:,}'.replace(',', '.'), *cam.p(540, y - 20), 'black', 54, YEL, 0)
    rrect(img, cam, 160, y + 20, 920, y + 50, 14, hexc('#3a3f55'))
    rrect(img, cam, 160, y + 20, 160 + 760 * clamp(got / goal), y + 50, 14, hexc('#5fe08a'))
    for i, (a, b) in enumerate(items):
        yy = y + 100 + i * 60
        text_left(img, a.upper(), cam.p(180, yy), 'xbold', 34, CREAM)
        text(img, b, *cam.p(880, yy), 'black', 38, hexc('#5fe08a'), 0)

def question_box(img, cam, x, y, txt, s=1.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt, 'black', 50, INK, 0, INK, 760)
    w, h = rgba.shape[1] / 2 + 40, rgba.shape[0] / 2 + 34
    rrect(img, c, x - w, y - h, x + w, y + h, 28, CREAM, INK, 6)
    circle(img, c, (x - w + 10, y - h + 10), 36, hexc('#5f9fe0'), INK, 5)
    text(img, '…', *c.p(x - w + 10, y - h + 4), 'black', 44, CREAM, 0, scale=c.z)
    blit_rgba(img, rgba, *c.p(x, y), c.z)

def emoji(img, cam, x, y, kind, s=1.0, t=0.0):
    """heart, star, question, exclaim, idea, anger, sweat, music, money"""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    if kind == 'heart':
        from chibi import _heart
        poly(img, c, _heart(x, y, 50), hexc('#e8415a'), INK, 6)
    elif kind == 'star':
        pts = [(x + math.cos(-math.pi / 2 + i * math.pi / 5) * (60 if i % 2 == 0 else 26), y + math.sin(-math.pi / 2 + i * math.pi / 5) * (60 if i % 2 == 0 else 26)) for i in range(10)]
        poly(img, c, pts, YEL, INK, 6)
    elif kind in ('question', 'exclaim'):
        text(img, '?' if kind == 'question' else '!', *c.p(x, y), 'black', 140, YEL, 12, INK, scale=c.z)
    elif kind == 'idea':
        circle(img, c, (x, y), 50, YEL, INK, 6); rect(img, c, x - 22, y + 40, x + 22, y + 70, hexc('#9aa3ad'), INK, 5)
        for k in range(8):
            a = k * math.pi / 4
            line(img, c, (x + math.cos(a) * 70, y + math.sin(a) * 70), (x + math.cos(a) * 95, y + math.sin(a) * 95), YEL, 8)
    elif kind == 'anger':
        for k in range(4):
            a = k * math.pi / 2 + math.pi / 4
            polyline(img, c, [(x + math.cos(a) * 18, y + math.sin(a) * 18), (x + math.cos(a) * 50, y + math.sin(a) * 50)], hexc('#e3252d'), 14)
    elif kind == 'music':
        text(img, '♪', *c.p(x, y + 10 * math.sin(t * 5)), 'black', 120, CREAM, 10, INK, scale=c.z)
    elif kind == 'money':
        rrect(img, c, x - 80, y - 44, x + 80, y + 44, 10, hexc('#7fc96a'), INK, 6)
        circle(img, c, (x, y), 28, hexc('#5fa84a'), INK, 4); text(img, '$', *c.p(x, y), 'black', 44, CREAM, 0, scale=c.z)

# ---------- particles / weather ----------
def rain(img, cam, t, n=90, seed=0, heavy=1.0):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.random() * (W + 200); sp = 1400 + r.random() * 600
        y = (r.random() * H + t * sp) % (H + 100) - 50; x = (x0 - t * 200) % (W + 200) - 100
        line(img, cam, (x, y), (x - 14, y + 46), hexc('#bcd7ee'), 3 * heavy)

def snow(img, cam, t, n=80, seed=1):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.random() * W; sp = 80 + r.random() * 120
        y = (r.random() * H + t * sp) % (H + 40) - 20
        x = x0 + 30 * math.sin(t + i)
        circle(img, cam, (x, y), 4 + 4 * r.random(), hexc('#ffffff'))

def leaves(img, cam, t, n=24, seed=2, col='#e9944a'):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.random() * W; sp = 120 + r.random() * 160
        y = (r.random() * H + t * sp) % (H + 60) - 30; x = x0 + 60 * math.sin(t * 1.3 + i)
        a = t * 3 + i
        poly(img, cam, ellipse_pts(x, y, 18, 9, a, 12), hexc(col), INK, 2)

def confetti(img, cam, t, k, n=60, seed=3):
    if k < 0: return
    r = random.Random(seed)
    for i in range(n):
        x0 = 540 + (r.random() - 0.5) * 300; vx = (r.random() - 0.5) * 1600; vy = -900 - r.random() * 900
        x = x0 + vx * k; y = 1000 + vy * k + 1300 * k * k
        if y > H + 40: continue
        poly(img, cam, ellipse_pts(x, y, 14, 7, t * 8 + i, 8), hexc(['#e9785f', '#f3d36b', '#5fb3a4', '#8a6fd1', '#e78fa8'][i % 5]))

def papers(img, cam, t, n=30, seed=4):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.random() * W; sp = 200 + r.random() * 300
        y = (r.random() * H + t * sp) % (H + 120) - 60; x = x0 + 80 * math.sin(t * 1.5 + i)
        a = math.sin(t * 2 + i) * 0.6
        poly(img, cam, [(x + math.cos(a) * dx - math.sin(a) * dy, y + math.sin(a) * dx + math.cos(a) * dy) for dx, dy in ((-36, -26), (36, -26), (36, 26), (-36, 26))], hexc('#fffaf0'), INK, 3)

def fireflies(img, cam, t, n=24, seed=5):
    r = random.Random(seed)
    for i in range(n):
        x = r.random() * W + 40 * math.sin(t * 0.7 + i); y = 600 + r.random() * 1100 + 30 * math.cos(t * 0.9 + i)
        a = 0.5 + 0.5 * math.sin(t * 3 + i * 2)
        soft(img, cam, (x, y), 40, hexc('#fff3a0'), 0.8 * a)

WEATHER = {'nenhum': None, 'chuva': rain, 'neve': snow, 'folhas': leaves, 'papeis': papers, 'vagalumes': fireflies}

# ---------- word-by-word captions (reference style) ----------
def caption_words(img, words, gt, y=1430, size=74, chunk=3, maxchars=16):
    """words: list of (text, start, end, highlight_bool). Shows 1–3 words at a time; the
    keyword is yellow, the rest white; each new chunk pops in."""
    chunks = []; cur = []
    for w in words:
        if cur and (len(cur) >= chunk or len(' '.join(x[0] for x in cur + [w])) > maxchars or cur[-1][0][-1:] in '.,?!:'):
            chunks.append(cur); cur = []
        cur.append(w)
    if cur: chunks.append(cur)
    for ch in chunks:
        a = ch[0][1]; b = ch[-1][2] + 0.15
        if a - 0.02 <= gt < b:
            k = gt - a
            sc = 0.75 + 0.25 * back_out(min(1, k / 0.14))
            parts = [text_rgba(w[0], 'black', size, YEL if w[3] else CREAM, 9, INK, 2000) for w in ch]
            gap = size * 0.28
            tot = sum(p.shape[1] for p in parts) + gap * (len(parts) - 1)
            x = 540 - tot * sc / 2
            for p in parts:
                blit_rgba(img, p, x + p.shape[1] * sc / 2, y, sc)
                x += (p.shape[1] + gap) * sc
            return

def words_from_lines(lines, keywords=()):
    """split each line's time span over its words by syllable count -> word list for caption_words."""
    import re
    def syl(s): return max(1, len(re.findall(r'[aeiouáéíóúâêôãõ]+', s.lower())))
    out = []
    kw = set(k.lower() for k in keywords)
    for l in lines:
        ws = l['text'].replace('"', '').split()
        if not ws: continue
        tot = sum(syl(w) for w in ws); t0 = l['start']; d = l['end'] - l['start']
        for w in ws:
            dt = d * syl(w) / tot
            clean = re.sub(r'[^\wà-úÀ-Ú]', '', w.lower())
            out.append((w.lower(), t0, t0 + dt, clean in kw))
            t0 += dt
    return out
