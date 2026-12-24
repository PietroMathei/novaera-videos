"""Tiny 2D flat-vector toolkit on top of OpenCV (anti-aliased) + PIL text."""
import math, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SH = 3  # subpixel shift bits
SC = 1 << SH

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerpc(c1, c2, t):
    t = clamp(t); return tuple(int(round(lerp(a, b, t))) for a, b in zip(c1, c2))
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 3
def ease_in(t): t = clamp(t); return t ** 3
def ease_io(t): t = clamp(t); return 3 * t * t - 2 * t * t * t
def back_out(t, s=1.7):
    t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def elastic(t):
    t = clamp(t)
    if t in (0, 1): return t
    return 2 ** (-10 * t) * math.sin((t * 10 - 0.75) * (2 * math.pi / 3)) + 1
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)

def noise1(x, seed=0):
    """smooth 1D value noise in [-1,1]"""
    i = math.floor(x); f = x - i
    def h(n):
        n = (n * 374761393 + seed * 668265263) & 0xffffffff
        n = (n ^ (n >> 13)) * 1274126177 & 0xffffffff
        return ((n ^ (n >> 16)) & 0xffff) / 32767.5 - 1
    u = f * f * (3 - 2 * f)
    return lerp(h(i), h(i + 1), u)

INK = hexc('#2a211c')
RED = hexc('#e3252d')
CREAM = hexc('#fff3df')

class Cam:
    def __init__(self, z=1.0, ox=0.0, oy=0.0, cx=W / 2, cy=H / 2):
        self.z, self.ox, self.oy, self.cx, self.cy = z, ox, oy, cx, cy
    def p(self, x, y):
        return ((x - self.cx) * self.z + self.cx + self.ox, (y - self.cy) * self.z + self.cy + self.oy)
    def s(self, v): return v * self.z
    def layer(self, f):
        """parallax layer: f=0 static, 1 full camera"""
        return Cam(1 + (self.z - 1) * f, self.ox * f, self.oy * f, self.cx, self.cy)

class CamF(Cam):
    """câmera de corpo: amassa/estica (volume constante), inclina e tira do chão em volta do pé (fx, fy)."""
    def __init__(self, base, fx, fy, squash=0.0, lean=0.0, up=0.0):
        self.b, self.fx, self.fy, self.lean, self.up = base, fx, fy, lean, up
        self.ay = max(0.5, 1 - squash); self.ax = 1 / math.sqrt(self.ay)
        self.z, self.ox, self.oy, self.cx, self.cy = base.z, base.ox, base.oy, base.cx, base.cy
    def loc(self, x, y):
        dx, dy = x - self.fx, y - self.fy
        return self.fx + dx * self.ax - self.lean * dy * self.ay, self.fy + dy * self.ay - self.up
    def p(self, x, y): return self.b.p(*self.loc(x, y))

ID = Cam()

def _pts(cam, pts):
    a = np.array([cam.p(x, y) for x, y in pts], dtype=np.float64)
    return (a * SC).round().astype(np.int32)

def poly(img, cam, pts, col, outline=None, ow=0):
    P = _pts(cam, pts)
    cv2.fillPoly(img, [P], col, cv2.LINE_AA, SH)
    if outline is not None and ow > 0:
        cv2.polylines(img, [P], True, outline, max(1, int(round(cam.s(ow)))), cv2.LINE_AA, SH)

def polyline(img, cam, pts, col, w, closed=False):
    P = _pts(cam, pts)
    cv2.polylines(img, [P], closed, col, max(1, int(round(cam.s(w)))), cv2.LINE_AA, SH)

def line(img, cam, a, b, col, w):
    pa = cam.p(*a); pb = cam.p(*b)
    cv2.line(img, (int(pa[0] * SC), int(pa[1] * SC)), (int(pb[0] * SC), int(pb[1] * SC)), col,
             max(1, int(round(cam.s(w)))), cv2.LINE_AA, SH)

def limb(img, cam, a, b, col, w, ow=7):
    if ow: line(img, cam, a, b, INK, w + 2 * ow)
    line(img, cam, a, b, col, w)

def circle(img, cam, c, r, col, outline=None, ow=0):
    pc = cam.p(*c); rr = cam.s(r)
    if rr <= 0.3: return
    if hasattr(cam, 'ay'):      # câmera de corpo (amassa/estica/inclina): o círculo deforma junto
        pts = [(c[0] + math.cos(i * math.pi / 24) * r, c[1] + math.sin(i * math.pi / 24) * r) for i in range(48)]
        poly(img, cam, pts, col, outline, ow); return
    C = (int(pc[0] * SC), int(pc[1] * SC))
    if outline is not None and ow > 0:
        cv2.circle(img, C, int((rr + cam.s(ow) / 2) * SC), outline, -1, cv2.LINE_AA, SH)
        cv2.circle(img, C, int(max(0.5, rr - cam.s(ow) / 2) * SC), col, -1, cv2.LINE_AA, SH)
    else:
        cv2.circle(img, C, int(rr * SC), col, -1, cv2.LINE_AA, SH)

def ellipse_pts(cx, cy, rx, ry, rot=0.0, n=40, a0=0, a1=2 * math.pi):
    cr, sr = math.cos(rot), math.sin(rot)
    out = []
    for i in range(n + 1 if a1 - a0 < 6.28 else n):
        a = a0 + (a1 - a0) * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return out

def ellipse(img, cam, cx, cy, rx, ry, col, rot=0.0, outline=None, ow=0):
    poly(img, cam, ellipse_pts(cx, cy, rx, ry, rot), col, outline, ow)

def rrect_pts(x0, y0, x1, y1, r, n=6):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    pts = []
    for (cx, cy, a0) in ((x1 - r, y0 + r, -math.pi / 2), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, math.pi / 2), (x0 + r, y0 + r, math.pi)):
        for i in range(n + 1):
            a = a0 + (math.pi / 2) * i / n
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def rrect(img, cam, x0, y0, x1, y1, r, col, outline=None, ow=0):
    poly(img, cam, rrect_pts(x0, y0, x1, y1, r), col, outline, ow)

def rect(img, cam, x0, y0, x1, y1, col, outline=None, ow=0):
    poly(img, cam, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, outline, ow)

def alpha_draw(img, fn, alpha, bbox=None):
    """fn(layer, shift) draws on a copy; shift(cam) offsets a camera into layer coords. Blended with alpha."""
    if alpha <= 0.003: return
    if bbox is None:
        x0, y0, x1, y1 = 0, 0, W, H
    else:
        x0, y0, x1, y1 = [int(v) for v in bbox]
        x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0: return
    roi = img[y0:y1, x0:x1]
    lay = roi.copy()
    fn(lay, lambda c: c if not (x0 or y0) else Cam(c.z, c.ox - x0, c.oy - y0, c.cx, c.cy))
    cv2.addWeighted(lay, alpha, roi, 1 - alpha, 0, dst=roi)

# ---------------- backgrounds ----------------
@functools.lru_cache(maxsize=64)
def vgrad(c0, c1, h=H, w=W):
    t = np.linspace(0, 1, h)[:, None, None]
    g = (np.array(c0)[None, None, :] * (1 - t) + np.array(c1)[None, None, :] * t)
    return np.repeat(g, w, axis=1).astype(np.uint8)

def grad_bg(c0, c1):
    return vgrad(tuple(c0), tuple(c1)).copy()

_VIG = None
def vignette(img, strength=0.35):
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _VIG = np.clip(d, 0, 1.4).astype(np.float32)
    m = (1 - strength * _VIG ** 2.2)
    m = np.clip(m * 255, 0, 255).astype(np.uint8)
    m3 = cv2.merge([m, m, m])
    cv2.multiply(img, m3, dst=img, scale=1 / 255)

# ---------------- text ----------------
FONTS = {
    'black': '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',
    'xbold': '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',
    'semi_it': '/usr/share/fonts/opentype/inter/InterDisplay-SemiBoldItalic.otf',
    'bold_it': '/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf',
    'semi': '/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf',
    'serif': '/usr/share/fonts/truetype/dejavu/DejaVuSerifCondensed-Bold.ttf',
}

@functools.lru_cache(maxsize=32)
def font(name, size):
    return ImageFont.truetype(FONTS[name], size)

def wrap(text, fnt, maxw, track=0):
    words = text.split(' '); lines = []; cur = ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if fnt.getlength(t) + track * len(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

@functools.lru_cache(maxsize=512)
def text_rgba(text, fname, size, fill, stroke=0, stroke_fill=INK, maxw=920, spacing=1.12, align='center', track=0):
    fnt = font(fname, size)
    lines = wrap(text, fnt, maxw, track)
    asc, desc = fnt.getmetrics()
    lh = int((asc + desc) * spacing)
    def lw(l): return fnt.getlength(l) + track * max(0, len(l) - 1)
    wmax = int(max(lw(l) for l in lines)) + 2 * stroke + 8
    hh = lh * len(lines) + 2 * stroke + 8
    im = Image.new('RGBA', (wmax, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (wmax - lw(l)) / 2 if align == 'center' else stroke + 4
        y = stroke + 4 + i * lh
        if track:
            for pas in ((0, 1) if stroke else (1,)):
                xx = x
                for ch in l:
                    if pas == 0:
                        d.text((xx, y), ch, font=fnt, fill=stroke_fill + (255,), stroke_width=stroke, stroke_fill=stroke_fill + (255,))
                    else:
                        d.text((xx, y), ch, font=fnt, fill=fill + (255,))
                    xx += fnt.getlength(ch) + track
        else:
            d.text((x, y), l, font=fnt, fill=fill + (255,), stroke_width=stroke, stroke_fill=stroke_fill + (255,))
    return np.array(im)

def blit_rgba(img, rgba, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.003 or scale <= 0.01: return
    src = rgba
    if abs(scale - 1) > 1e-3 or abs(rot) > 1e-3:
        h, w = src.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), math.degrees(rot), scale)
        cos, sin = abs(M[0, 0]), abs(M[0, 1])
        nw, nh = int(h * sin + w * cos) + 2, int(h * cos + w * sin) + 2
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
        src = cv2.warpAffine(src, M, (nw, nh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    h, w = src.shape[:2]
    x0 = int(round(cx - w / 2)); y0 = int(round(cy - h / 2))
    sx0, sy0 = max(0, -x0), max(0, -y0)
    dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = min(W, x0 + w), min(H, y0 + h)
    if dx1 <= dx0 or dy1 <= dy0: return
    s = src[sy0:sy0 + (dy1 - dy0), sx0:sx0 + (dx1 - dx0)]
    a = (s[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    roi = img[dy0:dy1, dx0:dx1]
    roi[:] = (s[:, :, :3] * a + roi * (1 - a)).astype(np.uint8)

def text(img, s, cx, cy, fname='black', size=64, fill=CREAM, stroke=8, stroke_fill=INK, scale=1.0, alpha=1.0, rot=0.0, maxw=920, track=0):
    rgba = text_rgba(s, fname, size, tuple(fill), stroke, tuple(stroke_fill), maxw, 1.12, 'center', track)
    blit_rgba(img, rgba, cx, cy, scale, alpha, rot)
    return rgba.shape[1], rgba.shape[0]
