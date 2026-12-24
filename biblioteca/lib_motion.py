"""MOTION (dez/2026): física de verdade para bonecos, objetos e câmera. No ep.py: mov.queda(...), mov.abertura(...).

Um boneco s=1 tem ~520 px (~1,2 m), então a gravidade real vira G ≈ 4250 px/s². Tudo que cai, pula ou é jogado usa esse valor.
Toda função é pura em t (segundos desde o começo do movimento): dá pra renderizar qualquer quadro em qualquer ordem.
"""
import math, random
from gfx import *
G = 4250.0

def mola(t, f=2.6, z=0.42):
    """0 -> 1 com mola amortecida (passa do ponto e assenta). f = Hz, z = amortecimento (0,3 solto; 0,7 firme)."""
    if t <= 0: return 0.0
    w = 2 * math.pi * f; wd = w * math.sqrt(1 - z * z)
    return 1 - math.exp(-z * w * t) * (math.cos(wd * t) + z * w / wd * math.sin(wd * t))

def _amassa(dt, v):
    """amassado depois de um impacto com velocidade v (px/s)."""
    if dt < 0: return 0.0
    return min(0.30, v / 9000) * math.exp(-dt * 9) * math.cos(dt * 24)

def queda(t, h, quique=0.42, g=G):
    """cai de h px e quica no chão. Devolve (altura, squash)."""
    if t <= 0: return float(h), 0.0
    T = math.sqrt(2 * h / g); v = g * T
    if t < T: return h - 0.5 * g * t * t, -min(0.16, g * t / 16000)
    u = t - T
    while True:
        v2 = v * quique; d = 2 * v2 / g
        if v2 < 120: return 0.0, _amassa(u, v)
        if u < d: return v2 * u - 0.5 * g * u * u, _amassa(u, v) if u < 0.09 else -min(0.1, abs(v2 - g * u) / 20000)
        u -= d; v = v2

def salto(t, h, s=1.0, prep=0.14, g=G):
    """agacha, pula h px com gravidade real e amortece a chegada. Devolve (altura, squash)."""
    if t < 0: return 0.0, 0.0
    if t < prep: return 0.0, 0.17 * math.sin(math.pi / 2 * t / prep)
    v = math.sqrt(2 * g * h); T = 2 * v / g; u = t - prep
    if u < T: return v * u - 0.5 * g * u * u, lerp(0.17, -0.13 * abs(1 - 2 * u / T), clamp(u / 0.05))
    return 0.0, _amassa(u - T, v * 1.3)
def salto_dur(h, prep=0.14, g=G): return prep + 2 * math.sqrt(2 * h / g)

def arremesso(t, p0, p1, T, g=G):
    """objeto jogado de p0 a p1 em T segundos (parábola real). Devolve (x, y, ângulo da velocidade)."""
    vx = (p1[0] - p0[0]) / T; vy = (p1[1] - p0[1]) / T - 0.5 * g * T
    t = clamp(t, 0, T)
    return p0[0] + vx * t, p0[1] + vy * t + 0.5 * g * t * t, math.atan2(vy + g * t, vx)

def pendulo(t, amp=0.12, comp=260, atrito=0.0, fase=0.0):
    """ângulo de algo pendurado (fio de comp px), com o período real do pêndulo."""
    return amp * math.exp(-atrito * t) * math.cos(math.sqrt(G / comp) * 0.55 * t + fase)

def atras(f, t, freq=2.4, z=0.35, dt=1 / 120):
    """inércia: segue f(t) com atraso de mola (cabelo, mochila, alça, orelha, fumaça)."""
    x = f(0.0); v = 0.0; w = 2 * math.pi * freq; n = int(max(0, t) / dt)
    for i in range(n): a = w * w * (f(i * dt) - x) - 2 * z * w * v; v += a * dt; x += v * dt
    return x

def anda(t, x0, x1, T):
    """deslocamento com arranque e freada. Devolve (x, inclinação, andando?)."""
    q = clamp(t / T); v = 6 * q * (1 - q); ac = 6 - 12 * q
    d = 1 if x1 > x0 else -1
    return lerp(x0, x1, ease_io(q)), (d * (0.012 * ac + 0.03 * v) if q < 1 else -d * 0.10 * math.exp(-(t - T) * 6) * math.cos((t - T) * 15)), q < 1

def impacto(t, amp=14):
    """tremor de câmera depois de uma batida (dx, dy)."""
    if t < 0 or t > 0.6: return 0.0, 0.0
    k = amp * math.exp(-t * 9); return k * 0.5 * math.sin(t * 61), k * math.cos(t * 52)

def poeira(img, cam, x, y, t, s=1.0, n=7, col=(240, 228, 205)):
    """poeirinha na hora que alguma coisa bate no chão."""
    if t < 0 or t > 0.5: return
    q = ease_out(t / 0.5)
    for i in range(n):
        d = (i - (n - 1) / 2) / ((n - 1) / 2)
        circle(img, cam, (x + d * (60 + 110 * q) * s, y - (1 - abs(d)) * 26 * q * s), 38 * s * (1 - q) ** 1.5 + 0.3, col)

def corpo(cam, x, y, up=0.0, squash=0.0, lean=0.0):
    """câmera para desenhar um OBJETO com peso: desenhe como se ele estivesse no chão em (x, y)."""
    return CamF(cam, x, y, squash, lean, up)

def folha(t, x0, y0, y1, seed=0):
    """papel ou folha caindo: a resistência do ar freia e ela balança. Devolve (x, y, ângulo)."""
    vt = 420 + 60 * math.sin(seed * 2.1); y = min(y1, y0 + vt * (t - 0.12 * (1 - math.exp(-t / 0.12)))); k = 1.0 if y < y1 else 0.0
    return x0 + 90 * math.sin(t * 3.1 + seed) + 14 * seed % 40, y, 0.55 * math.cos(t * 3.1 + seed) * k

# ---------------- a abertura de todo vídeo ----------------
def _cam_rosto(q, x, y, s, fill=0.42, alvo=(540, 840)):
    import lib_close as LC
    dx, dy, R = LC._anchor(True, 'idle', False); hx, hy = x + dx * s, y + dy * s
    z = math.exp(lerp(math.log(fill * H / 2 / (R * s)), 0.0, q))
    ox, oy = lerp(alvo[0] - hx, 0, q), lerp(alvo[1] - hy, 0, q)
    return Cam(z, ox, oy, hx, hy), Cam(z ** 0.42, ox * 0.42, oy * 0.42, hx, hy)

def abertura(img, t, fundo, regra, fala=0.95, afasta=1.15, x=290, y=1640, s=1.35, expr='happy', mao='point', inverso=False, D=None):
    """CLOSE no rosto do Pipo dizendo "Nesta cidade" -> a câmera se afasta e mostra a regra acontecendo.
    fundo(img, cam, t) = cenário (anda menos que os bonecos: parallax); regra(img, cam, t) = a família e a magia.
    fala = segundo em que termina o "Nesta cidade". inverso=True: a última fala volta pro rosto (fecha o loop em D segundos)."""
    import tito as T, lib_fx as fx
    if inverso:
        q = 1 - ease_io(clamp((t - (D - afasta - 0.25)) / afasta))
    else:
        u = clamp((t - fala + 0.15) / afasta); q = 0.03 * clamp(t / fala) * (1 - u) + (u ** 3 * (u * (6 * u - 15) + 10))
    cam, cf = _cam_rosto(q, x, y, s)
    fundo(img, cf, t); fx.blur(img, 9 * (1 - q) ** 2)
    if q > 0.02: regra(img, cam, max(0.0, t - fala))
    solto = t >= fala + 0.25 and not inverso
    vira = D is not None and inverso and t > D - afasta
    kw = dict(pose=mao if solto else 'idle', pose_t=t - fala - 0.25) if solto else dict(pose='idle')
    olha = 0.0 if inverso else 0.6 * ease_io((t - fala - 0.2) / 0.3)
    T.tito(img, cam, x, y, s, 0.0 if t <= 0 else (max(0.0, t) if not vira else t), expr=expr, talk=True, look=(olha, 0), wobble=clamp(t / 0.3) if not inverso else clamp((D - t) / 0.3), **kw)
    return cam
