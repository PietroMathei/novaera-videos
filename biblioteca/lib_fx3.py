"""FX 3 – techniques measured in the 5 most viral references: transitions, macro inserts, time devices, payoff crowds."""
import math, random
import numpy as np, cv2
from gfx import *
from chars import sparkle
from scenes8 import soft
from lib_fx import YEL, text_left

# ---------- transitions ----------
def zoom_blur(img, amt, cx=540, cy=900):
    """radial zoom-blur used to enter/leave a shot (amt 0..1)."""
    if amt <= 0.02: return
    acc = img.astype(np.float32); n = 6
    for k in range(1, n + 1):
        z = 1 + amt * 0.12 * k / n
        M = cv2.getRotationMatrix2D((cx, cy), 0, z)
        acc += cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    np.copyto(img, (acc / (n + 1)).astype(np.uint8))

def color_flash(img, k, col='#c9302c', dur=0.35, max_a=0.55):
    """tinted flash for shock moments ('Fui eu.' in red)."""
    if k < 0 or k > dur: return
    a = max_a * (1 - k / dur)
    np.copyto(img, (img * (1 - a) + np.array(hexc(col), np.float32) * a).astype(np.uint8))

def dip(img, k, dur=0.3, col='#0b0b12'):
    """dip to black/color between scenes (k from -dur to +dur around the cut)."""
    a = clamp(1 - abs(k) / dur)
    if a > 0: np.copyto(img, (img * (1 - a) + np.array(hexc(col), np.float32) * a).astype(np.uint8))

def iris(img, q, cx=540, cy=900):
    """iris in/out: q=1 open, q=0 closed."""
    m = np.zeros((H, W), np.uint8)
    cv2.circle(m, (int(cx), int(cy)), int(q * 1300), 255, -1, cv2.LINE_AA)
    img[m == 0] = (12, 12, 18)

def film_flashback(img, t, amt=1.0):
    """old-film flashback: sepia + scratches + flicker + rounded vignette."""
    from lib_fx import sepia
    sepia(img, amt)
    r = random.Random(int(t * 24))
    fl = 1 + 0.06 * (r.random() - 0.5)
    np.copyto(img, np.clip(img * fl, 0, 255).astype(np.uint8))
    for i in range(3):
        x = r.randint(0, W)
        cv2.line(img, (x, 0), (x + r.randint(-20, 20), H), (235, 225, 200), 1, cv2.LINE_AA)
    for i in range(6):
        cv2.circle(img, (r.randint(0, W), r.randint(0, H)), r.randint(1, 4), (60, 50, 40), -1)

# ---------- time devices ----------
def flip_counter(img, cam, x, y, value, t, k, digits=3, s=1.0, label=None):
    """split-flap counter (like '062'): the last digit flips when k<0.25."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    sv = str(value).zfill(digits)
    w = 120
    for i, ch in enumerate(sv):
        cx = x + (i - (digits - 1) / 2) * (w + 14)
        rrect(img, c, cx - w / 2, y - 90, cx + w / 2, y + 90, 14, hexc('#2b2f3a'), INK, 6)
        line(img, c, (cx - w / 2, y), (cx + w / 2, y), hexc('#11131a'), 6)
        flip = i == digits - 1 and 0 <= k < 0.25
        sy = abs(math.cos(k / 0.25 * math.pi)) if flip else 1
        text(img, ch, *c.p(cx, y), 'black', 140, CREAM, 0, scale=c.z * max(0.05, sy) if False else c.z)
    if label: text(img, label, *c.p(x, y + 150), 'black', 54, YEL, 8, INK, scale=c.z)

def alarm_slam(img, cam, t, k, x=540, y=1100, s=1.0, wall='#f4c9a8'):
    """hand slamming an alarm clock (repeat 3x with different wall colors = 'todo dia')."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    shake = 8 * math.sin(t * 70) if k < 0 else 0
    circle(img, c, (x + shake, y), 150, hexc('#e3252d'), INK, 8)
    circle(img, c, (x + shake, y), 118, CREAM, INK, 5)
    for sx in (-1, 1):
        circle(img, c, (x + shake + sx * 100, y - 140), 40, hexc('#e3252d'), INK, 6)
        line(img, c, (x + shake + sx * 80, y + 120), (x + shake + sx * 110, y + 180), INK, 12)
    line(img, c, (x + shake, y), (x + shake, y - 85), INK, 8); line(img, c, (x + shake, y), (x + shake + 60, y + 20), INK, 8)
    q = ease_in(clamp((k + 0.25) / 0.25)) if k < 0.3 else 1
    hy = lerp(y - 700, y - 150, q)
    limb(img, c, (x + 300, hy - 600), (x + 20, hy), hexc('#9aa3ad'), 70, 6)
    poly(img, c, ellipse_pts(x + 10, hy + 10, 85, 55), hexc('#e5a77f'), INK, 6)
    if 0 <= k < 0.3:
        for j in range(6):
            a = j * math.pi / 3
            line(img, c, (x + math.cos(a) * 190, y - 150 + math.sin(a) * 70), (x + math.cos(a) * 250, y - 150 + math.sin(a) * 90), INK, 6)

def tally_marks(img, cam, x0, y0, n, t, s=1.0, col='#e8e4da', reveal=1.0):
    """chalk tally marks ('Riscos de giz. Centenas.')."""
    shown = int(n * reveal)
    for i in range(shown):
        g, j = divmod(i, 5)
        gx = x0 + (g % 8) * 120 * s; gy = y0 + (g // 8) * 110 * s
        if j < 4: line(img, cam, (gx + j * 18 * s, gy), (gx + j * 18 * s + 4 * s, gy + 70 * s), hexc(col), 6 * s)
        else: line(img, cam, (gx - 10 * s, gy + 55 * s), (gx + 70 * s, gy + 12 * s), hexc(col), 6 * s)

def seasons(img, cam, t, q, x=540, y=1500, s=1.0):
    """a tree cycling through the seasons (q 0..1 = one year) — shows time passing."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    limb(img, c, (x, y), (x, y - 360), hexc('#8a5e3c'), 60, 6)
    for a in (-0.6, 0.5):
        limb(img, c, (x, y - 260), (x + math.sin(a) * 200, y - 420), hexc('#8a5e3c'), 26, 5)
    ph = (q * 4) % 4
    cols = ['#f4b6c8', '#5fa85a', '#e9944a', None]
    i = int(ph); f = ph - i
    col = cols[i]
    if col:
        for k in range(14):
            a = k * 0.45
            circle(img, c, (x + math.cos(a) * 170 * (0.6 + 0.4 * (k % 3) / 2), y - 480 + math.sin(a) * 110), 70, hexc(col), INK, 4)
    else:
        for k in range(20):
            circle(img, c, (x - 200 + (k * 47) % 400, y - 600 + ((k * 91 + t * 100) % 600)), 6, CREAM)

# ---------- inserts ----------
def envelope(img, cam, x, y, s=1.0, open_=0.0, ribbon=True, rot=0.0):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 220, y - 140, x + 220, y + 140, 14, hexc('#fff3df'), INK, 7)
    if open_ < 0.5:
        poly(img, c, [(x - 220, y - 140), (x + 220, y - 140), (x, y + 20 - 160 * open_ * 2)], hexc('#f4e3c6'), INK, 6)
    else:
        poly(img, c, [(x - 220, y - 140), (x + 220, y - 140), (x, y - 140 - 200 * (open_ - 0.5) * 2)], hexc('#f4e3c6'), INK, 6)
        rrect(img, c, x - 170, y - 140 - 220 * (open_ - 0.5) * 2, x + 170, y + 40, 8, hexc('#ffffff'), INK, 4)
    polyline(img, c, [(x - 220, y + 140), (x, y - 10), (x + 220, y + 140)], lerpc(hexc('#f4e3c6'), INK, 0.3), 5)
    if ribbon:
        line(img, c, (x, y - 140), (x, y + 140), hexc('#e78fa8'), 22)
        for sx in (-1, 1): poly(img, c, ellipse_pts(x + sx * 40, y - 20, 44, 26, sx * 0.4), hexc('#e78fa8'), INK, 4)
        circle(img, c, (x, y - 20), 16, hexc('#d4708f'), INK, 4)

def macro_eye(img, cam, t, iris_col='#4a78c9', reflect=None, x=540, y=900, s=1.0):
    """extreme close-up of an eye; reflect(img, cam, cx, cy, r) paints a reflection in the pupil."""
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    img[:] = hexc('#e5a77f')
    poly(img, c, ellipse_pts(x, y, 480, 260), CREAM, INK, 10)
    blink = ((t % 3.2) < 0.12)
    r = 230
    circle(img, c, (x, y), r, hexc(iris_col), INK, 8)
    for k in range(24):
        a = k * math.pi / 12
        line(img, c, (x + math.cos(a) * 110, y + math.sin(a) * 110), (x + math.cos(a) * 215, y + math.sin(a) * 215), lerpc(hexc(iris_col), CREAM, 0.25), 6)
    circle(img, c, (x, y), 105, INK)
    if reflect: reflect(img, c, x, y, 90)
    circle(img, c, (x - 70, y - 80), 46, CREAM); circle(img, c, (x + 60, y + 60), 16, CREAM)
    polyline(img, c, ellipse_pts(x, y - 80, 520, 320, 0, 30, math.pi * 1.15, math.pi * 1.85), INK, 18)
    if blink: poly(img, c, ellipse_pts(x, y, 500, 280), hexc('#e5a77f'), INK, 10)

def magnifier(img, cam, x, y, draw_inside, t, s=1.0, r=230):
    """magnifying glass that shows draw_inside(img, cam_zoomed) bigger inside the lens."""
    sub = img.copy(); zc = Cam(cam.z * 2.0, cam.ox, cam.oy, x, y); draw_inside(sub, zc)
    m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(cam.p(x, y)[0]), int(cam.p(x, y)[1])), int(r * s * cam.z), 255, -1, cv2.LINE_AA)
    img[m > 0] = sub[m > 0]
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    polyline(img, c, ellipse_pts(x, y, r, r), INK, 34); polyline(img, c, ellipse_pts(x, y, r, r), hexc('#c9a24a'), 20)
    limb(img, c, (x + r * 0.72, y + r * 0.72), (x + r * 1.5, y + r * 1.5), hexc('#8a5e3c'), 50, 6)
    line(img, c, (x - r * 0.5, y - r * 0.55), (x - r * 0.2, y - r * 0.75), CREAM, 12)

def hand_insert(img, cam, k, side='right', target=(540, 900), item=None, skin='#e5a77f', sleeve='#4a78c9', s=1.0):
    """a hand entering from the frame edge to grab/place something (insert shots)."""
    q = ease_out(clamp(k / 0.35))
    sx = W + 200 if side == 'right' else -200
    hx = lerp(sx, target[0], q); hy = lerp(target[1] + 500, target[1], q)
    limb(img, cam, (sx, target[1] + 900), (hx + (80 if side == 'right' else -80) * s, hy + 60 * s), hexc(sleeve), 110 * s, 7)
    if item: item(img, cam, hx, hy)
    poly(img, cam, ellipse_pts(hx, hy, 70 * s, 50 * s), hexc(skin), INK, 6)
    for j in range(4):
        line(img, cam, (hx - 50 * s + j * 30 * s, hy - 40 * s), (hx - 56 * s + j * 30 * s, hy - 80 * s), INK, 30 * s)
        line(img, cam, (hx - 50 * s + j * 30 * s, hy - 40 * s), (hx - 56 * s + j * 30 * s, hy - 80 * s), hexc(skin), 18 * s)

def crowd_signs(img, cam, t, words, k, y=1100, seed=8):
    """payoff crowd: people raise cards that spell a sentence one card at a time."""
    from chibi import chibi, random_cast
    n = len(words)
    for i, wd in enumerate(words):
        x = 120 + i * (840 / max(1, n - 1)) if n > 1 else 540
        up = ease_out(clamp((k - i * 0.18) / 0.25))
        chibi(img, cam, x, y + 640, 0.62, t + i, **dict(random_cast(seed + i), pose='arms_up' if up > 0.5 else 'idle', expr='happy', hat=None))
        cy = lerp(y + 300, y, up)
        rrect(img, cam, x - 72, cy - 60, x + 72, cy + 60, 10, hexc(['#f3d36b', '#e9785f', '#5fb3a4', '#b48bd6', '#7fc6e8'][i % 5]), INK, 5)
        text(img, wd, *cam.p(x, cy), 'black', 40 if len(wd) < 6 else 30, INK, 0)

def jersey(img, cam, x, y, name, num, s=1.0, col='#f7a541'):
    c = Cam(cam.z * s, cam.ox, cam.oy, x, y)
    poly(img, c, [(x - 150, y - 200), (x - 60, y - 230), (x, y - 200), (x + 60, y - 230), (x + 150, y - 200), (x + 230, y - 110), (x + 170, y - 60), (x + 150, y - 90), (x + 150, y + 230), (x - 150, y + 230), (x - 150, y - 90), (x - 170, y - 60), (x - 230, y - 110)], hexc(col), INK, 8)
    text(img, name.upper(), *c.p(x, y - 110), 'black', 54, CREAM, 6, INK, scale=c.z)
    text(img, str(num), *c.p(x, y + 70), 'black', 200, CREAM, 10, INK, scale=c.z)

def label_pop(img, cam, x, y, txt, k, col='#2f2a33', s=1.0):
    """the hanging chest label as a standalone pop-in (e.g. 'ESQUISITO' flies onto someone)."""
    if k < 0: return
    q = back_out(clamp(k / 0.3), 2.0)
    c = Cam(cam.z * s * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt.upper(), 'black', 56, CREAM, 0, INK, 1400, 1.0, 'center', 10)
    w = rgba.shape[1] / 2 + 34
    rrect(img, c, x - w, y - 52, x + w, y + 52, 10, hexc(col), hexc('#c9a24a'), 8)
    blit_rgba(img, rgba, *c.p(x, y), c.z)

FX3 = ['zoom_blur', 'color_flash', 'dip', 'iris', 'film_flashback', 'flip_counter', 'alarm_slam', 'tally_marks', 'seasons', 'envelope',
       'macro_eye', 'magnifier', 'hand_insert', 'crowd_signs', 'jersey', 'label_pop']
