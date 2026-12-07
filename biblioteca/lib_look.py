"""LOOK – the finishing pass that makes frames look hand-made instead of flat vector:
paper grain, muted warm grade, bloom on highlights, floating dust motes, soft vignette, gentle lens softness.
Usage per frame (after drawing the scene, before captions):  finish(img, t, style='quente')
Styles: 'quente' (default, warm pastel like the references), 'noite', 'sepia', 'sonho', 'frio', 'drama'.
"""
import math
import numpy as np, cv2
from gfx import W, H

_GRAIN = None
def _grain():
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(7)
        frames = []
        for k in range(6):
            n = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
            n = cv2.GaussianBlur(n, (0, 0), 0.8)
            fib = cv2.GaussianBlur(rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 1.5)
            fib = cv2.resize(fib, (W // 2, H // 2), interpolation=cv2.INTER_CUBIC)
            frames.append(cv2.resize(n * 0.7 + fib * 0.6, (W, H), interpolation=cv2.INTER_LINEAR))
        _GRAIN = frames
    return _GRAIN

STYLES = {
    'quente': dict(mul=(1.0, 0.97, 0.92), add=(10, 6, 0), sat=0.82, lift=14, grain=5.0, bloom=0.22, vig=0.28, dust=18, soft=0.0),
    'noite': dict(mul=(0.82, 0.86, 1.0), add=(0, 4, 18), sat=0.78, lift=10, grain=6.0, bloom=0.32, vig=0.4, dust=10, soft=0.0),
    'sepia': dict(mul=(1.0, 0.92, 0.78), add=(18, 10, 0), sat=0.35, lift=20, grain=9.0, bloom=0.15, vig=0.45, dust=26, soft=0.6),
    'sonho': dict(mul=(1.0, 0.96, 1.02), add=(18, 12, 22), sat=0.85, lift=24, grain=4.0, bloom=0.45, vig=0.25, dust=30, soft=0.9),
    'frio': dict(mul=(0.92, 0.97, 1.04), add=(0, 4, 10), sat=0.75, lift=12, grain=5.0, bloom=0.18, vig=0.3, dust=8, soft=0.0),
    'drama': dict(mul=(1.02, 0.95, 0.9), add=(0, 0, 0), sat=0.9, lift=0, grain=7.0, bloom=0.3, vig=0.55, dust=6, soft=0.0),
}

_VIG = None
def _vig():
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.6)) ** 2)
        _VIG = np.clip(d - 0.55, 0, 1)[..., None] ** 1.6
    return _VIG

def finish(img, t, style='quente', strength=1.0):
    S = STYLES[style]
    f = img.astype(np.float32)
    # soft lens (dreamy styles)
    if S['soft'] > 0:
        f = f * (1 - 0.35 * S['soft']) + cv2.GaussianBlur(f, (0, 0), 3) * 0.35 * S['soft']
    # bloom on highlights
    if S['bloom'] > 0:
        lum = f.mean(axis=2, keepdims=True)
        hi = np.clip((lum - 222) / 33, 0, 1) * f
        small = cv2.resize(hi, (W // 6, H // 6), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0, 0), 6)
        f = f + cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR) * S['bloom'] * 1.6 * strength
    # grade: desaturate, warm, lift blacks
    lum = f.mean(axis=2, keepdims=True)
    f = lum + (f - lum) * (1 - (1 - S['sat']) * strength)
    f = f * np.array(S['mul'], np.float32) + np.array(S['add'], np.float32) * strength
    f = S['lift'] * strength + f * (1 - S['lift'] * strength / 255)
    # vignette
    f = f * (1 - _vig() * S['vig'] * strength)
    # dust motes
    if S['dust']:
        rng = np.random.default_rng(3)
        n = int(S['dust'])
        xs = rng.random(n) * W; ys = rng.random(n) * H; sp = 10 + rng.random(n) * 25; ph = rng.random(n) * 6.28; r = 1.5 + rng.random(n) * 3
        for i in range(n):
            x = (xs[i] + 30 * math.sin(t * 0.4 + ph[i])) % W; y = (ys[i] - t * sp[i]) % H
            a = 0.25 + 0.25 * math.sin(t * 1.3 + ph[i])
            cv2.circle(f, (int(x), int(y)), int(r[i] * 2), (255, 245, 220), -1, cv2.LINE_AA) if a > 0.45 else None
    # paper grain (animated at 12 fps like real film)
    g = _grain()[int(t * 12) % 6]
    f = f + g[..., None] * S['grain'] * strength
    np.copyto(img, np.clip(f, 0, 255).astype(np.uint8))

def push_in(t, D, amt=0.05, cx=540, cy=900, ease=True):
    """subtle slow push-in camera (the references use it on ~40% of shots). Returns a Cam."""
    from gfx import Cam
    q = t / max(D, 1e-3)
    if ease: q = q * q * (3 - 2 * q)
    z = 1.0 + amt * q
    return Cam(z, 0, 0, cx, cy)

def drift(t, D, dx=40, dy=0, amt=0.0):
    """slow lateral pan (dx px over the shot)."""
    from gfx import Cam
    q = t / max(D, 1e-3)
    return Cam(1.0 + amt * q, -dx * q, -dy * q, 540, 960)
