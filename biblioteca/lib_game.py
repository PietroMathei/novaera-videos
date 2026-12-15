"""GAME – "BLOCOLÂNDIA", um jogo de blocos NOSSO (sem logo, nome ou boneco de marca nenhuma) + aparelhos.

Mundo:   block(img,cam,x,y,sz,kind)  kinds: grama terra pedra lava ouro madeira tijolo gelo nuvem caixa diamante agua
         mundo_blocos / lava_mundo / castelo_chefao / lobby_jogo / ilha_ceu / labirinto  (assinatura igual aos SETS)
Bonecos: avatar(img,cam,x,y,s,t, look=dict(...), expr, pose)  – boneco de peças (cabeça cubo arredondado + olhos chibi)
         AVATARES prontos: 'mae','vo','pai','vo_pai','pipo','irma','noob'  (cada parente ganha o avatar com a cara dele)
         chefao(img,cam,x,y,s,t,mood)  moods: bravo, assustado, envergonhado, chorando, apaixonado
Itens:   moeda_bloco (BLOCOINS), coracao_vida, bau, bandeira, espada_madeira, coroa_top1
HUD:     hud(img,t,vidas,moedas,nome,fase), botao_pular, game_over(img,k), vitoria(img,k,txt), ranking(img,cam,k,nomes,dest),
         chat_jogo(img,cam,k,msgs), level_up(img,k)
Aparelhos: celular(img,cam,x,y,s,t,tela) – tela(img_tela,t) pinta a tela; tv(img,cam,x,y,s,t,tela); controle(img,cam,x,y,s,t);
           tablet; TELAS prontas: tela_jogo, tela_bloqueio(hora), tela_bateria, tela_loja, tela_video_chamada(char), tela_feed
"""
import math, random, functools
import numpy as np, cv2
from gfx import *
from chibi import chibi, emo_star
import lib_fx as fx

BLK = {
    'grama': ('#6cc04a', '#8a5a3b'), 'terra': ('#a0693f', '#8a5a3b'), 'pedra': ('#9aa0a8', '#7a8088'), 'lava': ('#ff7a1a', '#e2401a'),
    'ouro': ('#ffd84a', '#e0a92a'), 'madeira': ('#c48a52', '#9c6a3c'), 'tijolo': ('#c9573a', '#a8442e'), 'gelo': ('#bfe6ff', '#8cc9ef'),
    'nuvem': ('#ffffff', '#dfe8f5'), 'caixa': ('#e8a34a', '#c27d2e'), 'diamante': ('#6fe0e8', '#3fb3c9'), 'agua': ('#4fa8f0', '#2f7fd0'),
    'roxo': ('#9a6ae0', '#7448b8'), 'neve': ('#f4f8ff', '#d4def0'),
}
SKY = {'dia': ('#7cc8ff', '#c9ecff'), 'tarde': ('#ff9f6a', '#ffd8a0'), 'noite': ('#1c2350', '#3a3f7a'), 'aurora': ('#9a7ae0', '#ffc0d0')}

def block(img, cam, x, y, sz, kind='grama', t=0.0, face=False):
    """bloco em 'meia-perspectiva': frente + topo + lateral. (x,y) = canto sup. esquerdo da frente."""
    top, side = BLK.get(kind, BLK['pedra'])
    top, side = hexc(top), hexc(side)
    d = sz * 0.28
    poly(img, cam, [(x, y), (x + d, y - d), (x + sz + d, y - d), (x + sz, y)], lerpc(top, CREAM, 0.25), INK, 4)
    poly(img, cam, [(x + sz, y), (x + sz + d, y - d), (x + sz + d, y + sz - d), (x + sz, y + sz)], lerpc(side, INK, 0.25), INK, 4)
    front = side if kind == 'grama' else top
    rect(img, cam, x, y, x + sz, y + sz, front, INK, 4)
    if kind == 'grama':
        rect(img, cam, x, y, x + sz, y + sz * 0.28, top)
        for k in range(4): rect(img, cam, x + k * sz / 4, y + sz * 0.28, x + k * sz / 4 + sz / 8, y + sz * 0.4, top)
        polyline(img, cam, [(x, y), (x + sz, y), (x + sz, y + sz), (x, y + sz)], INK, 4, True)
    elif kind == 'tijolo':
        for r in range(3):
            line(img, cam, (x, y + (r + 1) * sz / 3), (x + sz, y + (r + 1) * sz / 3), lerpc(top, INK, 0.4), 3)
            line(img, cam, (x + sz * (0.5 if r % 2 else 0.25), y + r * sz / 3), (x + sz * (0.5 if r % 2 else 0.25), y + (r + 1) * sz / 3), lerpc(top, INK, 0.4), 3)
    elif kind == 'lava':
        for k in range(3):
            q = (t * 0.7 + k * 0.33) % 1
            circle(img, cam, (x + sz * (0.2 + 0.3 * k), y + sz * (0.8 - 0.6 * q)), sz * 0.08 * (1 - q) + 1, hexc('#ffd84a'))
    elif kind in ('ouro', 'diamante'):
        rr = sz * 0.1
        cx, cy = x + sz * 0.7, y + sz * 0.3
        poly(img, cam, [(cx, cy - rr * 2), (cx + rr * 0.4, cy - rr * 0.4), (cx + rr * 2, cy), (cx + rr * 0.4, cy + rr * 0.4), (cx, cy + rr * 2),
                        (cx - rr * 0.4, cy + rr * 0.4), (cx - rr * 2, cy), (cx - rr * 0.4, cy - rr * 0.4)], CREAM)
    elif kind == 'caixa':
        line(img, cam, (x, y), (x + sz, y + sz), lerpc(side, INK, 0.3), 5); line(img, cam, (x + sz, y), (x, y + sz), lerpc(side, INK, 0.3), 5)
    elif kind == 'madeira':
        for k in range(3): line(img, cam, (x + sz * (0.25 + 0.25 * k), y + 4), (x + sz * (0.25 + 0.25 * k), y + sz - 4), lerpc(top, INK, 0.3), 3)
    if face:
        for sx in (-1, 1): circle(img, cam, (x + sz / 2 + sx * sz * 0.18, y + sz * 0.45), sz * 0.08, INK)
        polyline(img, cam, [(x + sz * 0.38, y + sz * 0.68), (x + sz * 0.5, y + sz * 0.75), (x + sz * 0.62, y + sz * 0.68)], INK, 4)

def _sky(img, cam, t, tod, seed=0):
    c0, c1 = SKY.get(tod, SKY['dia'])
    img[:] = vgrad(hexc(c0), hexc(c1))
    rnd = random.Random(seed)
    if tod == 'noite':
        for k in range(60): circle(img, cam.layer(0.1), (rnd.random() * W, rnd.random() * 1100), 2 + rnd.random() * 3, CREAM)
    for k in range(5):
        cx = (rnd.random() * W * 1.4 + t * 18 * (k + 1)) % (W * 1.4) - 200; cy = 180 + rnd.random() * 600
        c = cam.layer(0.2)
        for j in range(4): rect(img, c, cx + j * 60, cy - (j % 2) * 40, cx + j * 60 + 80, cy + 50, hexc('#ffffff') if tod != 'noite' else hexc('#5a5f9a'))

def mundo_blocos(img, cam, t, tod='dia', seed=0):
    _sky(img, cam, t, tod, seed)
    c2 = cam.layer(0.5)
    for k in range(9): block(img, c2, -60 + k * 140, 1120 - (k % 3) * 70, 140, 'pedra' if k % 4 == 0 else 'grama', t)
    rnd = random.Random(seed + 3)
    for k in range(6):
        x = 80 + k * 170 + rnd.uniform(-30, 30); y = 820 - rnd.random() * 400
        block(img, cam.layer(0.8), x, y, 110, rnd.choice(['grama', 'madeira', 'ouro', 'pedra']), t)
    for k in range(8): block(img, cam, -40 + k * 160, 1500, 160, 'grama', t)
    for k in range(8): block(img, cam, -40 + k * 160, 1660, 160, 'terra', t)
    for k in range(8): block(img, cam, -40 + k * 160, 1820, 160, 'pedra', t)
    # árvore de blocos
    for j in range(3): block(img, cam, 840, 1180 + j * 110, 110, 'madeira', t)
    for dx in (-110, 0, 110):
        for dy in (-110, 0):
            block(img, cam, 840 + dx, 1070 + dy, 110, 'grama', t)

def lava_mundo(img, cam, t, tod='tarde', seed=1):
    img[:] = vgrad(hexc('#3a1a2a'), hexc('#c9442a'))
    c2 = cam.layer(0.4)
    for k in range(7): block(img, c2, -60 + k * 170, 980 + (k % 2) * 60, 170, 'pedra', t)
    for k in range(9): block(img, cam, -60 + k * 130, 1480, 130, 'lava', t)
    # superfície da lava ondulando
    pts = [(x, 1470 + 14 * math.sin(x * 0.02 + t * 3)) for x in range(-20, W + 40, 30)] + [(W + 40, H), (-20, H)]
    poly(img, cam, pts, hexc('#ff6a1a'))
    for k in range(10):
        q = (t * 0.8 + k * 0.1) % 1
        x = (k * 113) % W
        circle(img, cam, (x, 1480 - q * 60), 18 * (1 - q) + 2, hexc('#ffd84a'))
    for x, y in ((160, 1250), (520, 1130), (880, 1250)): block(img, cam, x, y, 120, 'pedra', t)
    def glow(L, s_): rect(L, s_(cam), 0, 1300, W, H, hexc('#ffb04a'))
    alpha_draw(img, glow, 0.18)

def castelo_chefao(img, cam, t, tod='noite', seed=2):
    img[:] = vgrad(hexc('#1a1430'), hexc('#4a2a5a'))
    c2 = cam.layer(0.4)
    for k in range(5):
        x = 60 + k * 210
        for j in range(5 + (k % 2) * 2): block(img, c2, x, 1300 - j * 120, 120, 'roxo' if j % 3 else 'pedra', t)
    circle(img, cam.layer(0.1), (820, 300), 120, hexc('#f4e9c8'))
    for k in range(8): block(img, cam, -40 + k * 160, 1500, 160, 'tijolo', t)
    for k in range(8): block(img, cam, -40 + k * 160, 1660, 160, 'pedra', t)
    for x in (120, 960):
        rect(img, cam, x - 10, 1100, x + 10, 1500, hexc('#4a3a2a'), INK, 4)
        f = 1 + 0.15 * math.sin(t * 13 + x)
        poly(img, cam, ellipse_pts(x, 1080, 30 * f, 50 * f), hexc('#ff9a2a'), INK, 4)
        poly(img, cam, ellipse_pts(x, 1090, 14 * f, 26 * f), hexc('#ffe07a'))

def lobby_jogo(img, cam, t, tod='dia', seed=3):
    _sky(img, cam, t, 'aurora', seed)
    for k in range(8): block(img, cam, -40 + k * 160, 1500, 160, 'neve' if k % 2 else 'gelo', t)
    for k in range(8): block(img, cam, -40 + k * 160, 1660, 160, 'pedra', t)
    rrect(img, cam, 220, 360, 860, 560, 30, hexc('#2f3157'), INK, 8)
    text(img, 'BLOCOLÂNDIA', *cam.p(540, 460), 'black', int(86 * cam.z), hexc('#ffd84a'), 10, INK)
    for k in range(3):
        x = 220 + k * 320
        rrect(img, cam, x - 120, 760, x + 120, 900, 24, hexc(['#5fe08a', '#5f9fe0', '#f7a541'][k]), INK, 7)
        text(img, ['JOGAR', 'LOJA', 'AMIGOS'][k], *cam.p(x, 830), 'black', int(46 * cam.z), CREAM, 7, INK)

def ilha_ceu(img, cam, t, tod='dia', seed=4):
    _sky(img, cam, t, tod, seed)
    for i, (x, y, n) in enumerate(((120, 900, 3), (600, 700, 4), (300, 1300, 5), (760, 1450, 3))):
        yy = y + 14 * math.sin(t * 1.5 + i)
        for k in range(n): block(img, cam, x + k * 100, yy, 100, 'grama', t)
        for k in range(n - 1): block(img, cam, x + 50 + k * 100, yy + 100, 100, 'terra', t)
    for k in range(6): block(img, cam.layer(0.3), (k * 210 + t * 30) % (W + 200) - 100, 1800, 90, 'nuvem', t)

def labirinto(img, cam, t, tod='dia', seed=5):
    img[:] = vgrad(hexc('#5aa84a'), hexc('#3f8a3a'))
    rnd = random.Random(seed)
    for r in range(14):
        for c in range(9):
            if rnd.random() < 0.42: block(img, cam, c * 125, 200 + r * 125, 120, 'grama', t)

GSETS = {'mundo_blocos': mundo_blocos, 'lava_mundo': lava_mundo, 'castelo_chefao': castelo_chefao, 'lobby_jogo': lobby_jogo,
         'ilha_ceu': ilha_ceu, 'labirinto': labirinto}

# ------------------------------------------------------------------ bonecos de peças
AVATARES = {
    'mae':    dict(head='#e5a77f', shirt='#d0577a', pants='#3d4f7a', hair='coque', hair_col='#5a3a26'),
    'vo':     dict(head='#d49a6a', shirt='#8a6fc0', pants='#5a5f73', hair='coque', hair_col='#eeebe6', glasses=True),
    'pai':    dict(head='#e5a77f', shirt='#3f6fb0', pants='#3a3f52', hair='curto', hair_col='#2b2320', beard=True),
    'vo_pai': dict(head='#c27d55', shirt='#5f9b6a', pants='#5a5f73', hair='careca', hair_col='#c9c6c1', glasses=True, mustache=True),
    'pipo':   dict(head='#e5a77f', shirt='#f08a3c', pants='#3d4f7a', hair='topete', hair_col='#5a3a26'),
    'irma':   dict(head='#c27d55', shirt='#5fc1b0', pants='#f7a541', hair='marias', hair_col='#2b2320'),
    'noob':   dict(head='#ffd84a', shirt='#4f8cff', pants='#5fbf5a', hair='careca', hair_col='#2b2320'),
}

def avatar(img, cam, x, y, s, t, look='noob', expr='happy', pose='idle', crown=False, name=None, walk=False, **kw):
    """boneco de peças. (x,y)=pés. s=1 -> ~430 px. pose: idle, jump, run, fall, dance, sit, cheer, point, phone."""
    L = dict(AVATARES.get(look, AVATARES['noob'])) if isinstance(look, str) else dict(look)
    L.update(kw)
    hd, sh, pa = hexc(L['head']), hexc(L['shirt']), hexc(L['pants'])
    bob = 0
    if pose == 'jump': bob = abs(math.sin(t * 5)) * 120 * s
    if pose in ('run',) or walk: bob = abs(math.sin(t * 11)) * 12 * s
    if pose == 'dance': bob = abs(math.sin(t * 8)) * 18 * s
    rot = 0.0
    if pose == 'fall': rot = t * 6
    P = lambda dx, dy: (x + dx * s, y - bob + dy * s)
    sw = math.sin(t * (11 if pose == 'run' else 6)) if (pose == 'run' or walk) else 0
    # pernas
    for sx, ph in ((-1, sw), (1, -sw)):
        hx_, hy_ = P(sx * 32, -150)
        fx_ = hx_ + ph * 50 * s
        poly(img, cam, [(hx_ - 28 * s, hy_), (hx_ + 28 * s, hy_), (fx_ + 28 * s, y - bob), (fx_ - 28 * s, y - bob)], pa, INK, 5 * s)
    # tronco
    rect(img, cam, *P(-70, -310), *P(70, -145), sh, INK, 6 * s)
    rect(img, cam, *P(-58, -296), *P(-38, -170), lerpc(sh, CREAM, 0.3))
    # braços
    # ângulo de cada braço medido a partir de "pra baixo"; positivo = pra fora do corpo
    A = {'idle': (0.18, 0.18), 'jump': (2.6, 2.6), 'cheer': (2.75, 2.75), 'point': (0.18, 1.55), 'phone': (0.18, 2.75),
         'dance': (1.4 + 0.9 * math.sin(t * 8), 1.4 - 0.9 * math.sin(t * 8)), 'fall': (2.3 + 0.4 * math.sin(t * 9), 2.3 - 0.4 * math.sin(t * 9)),
         'run': (0.25 + 0.7 * sw, 0.25 - 0.7 * sw), 'sit': (0.5, 0.5), 'hug': (1.3, 1.3)}.get(pose, (0.18, 0.18))
    for sx, ang in ((-1, A[0]), (1, A[1])):
        ax, ay = P(sx * 92, -290)
        tx, ty = ax + sx * math.sin(ang) * 140 * s, ay + math.cos(ang) * 140 * s
        limb(img, cam, (ax, ay), (tx, ty), sh, 46 * s, 5 * s)
        rect(img, cam, tx - 22 * s, ty - 20 * s, tx + 22 * s, ty + 22 * s, hd, INK, 4 * s)
        if pose == 'phone' and sx > 0:
            rrect(img, cam, tx - 30 * s, ty - 80 * s, tx + 30 * s, ty + 10 * s, 8 * s, hexc('#2b2f3a'), INK, 4 * s)
            rect(img, cam, tx - 22 * s, ty - 72 * s, tx + 22 * s, ty, hexc('#7fd0ff'))
    # cabeça cubo arredondado
    hx, hy = P(0, -400)
    R = 92 * s
    rrect(img, cam, hx - R, hy - R * 0.95, hx + R, hy + R * 0.9, R * 0.3, hd, INK, 6 * s)
    rrect(img, cam, hx - R * 0.8, hy - R * 0.8, hx - R * 0.45, hy + R * 0.2, R * 0.1, lerpc(hd, CREAM, 0.3))
    hc = hexc(L.get('hair_col', '#2b2320'))
    hk = L.get('hair', 'curto')
    if hk == 'coque':
        rrect(img, cam, hx - R * 1.02, hy - R * 1.05, hx + R * 1.02, hy - R * 0.45, R * 0.25, hc, INK, 5 * s)
        rrect(img, cam, hx - R * 0.35, hy - R * 1.55, hx + R * 0.35, hy - R * 0.95, R * 0.2, hc, INK, 5 * s)
    elif hk == 'curto':
        rrect(img, cam, hx - R * 1.02, hy - R * 1.05, hx + R * 1.02, hy - R * 0.5, R * 0.25, hc, INK, 5 * s)
    elif hk == 'topete':
        rrect(img, cam, hx - R * 1.02, hy - R * 1.05, hx + R * 1.02, hy - R * 0.5, R * 0.25, hc, INK, 5 * s)
        pts = [(hx, hy - R), (hx - R * 0.05, hy - R * 1.5), (hx + R * 0.3, hy - R * 1.75), (hx + R * 0.45, hy - R * 1.45), (hx + R * 0.2, hy - R * 1.35)]
        polyline(img, cam, pts, INK, 28 * s); polyline(img, cam, pts, hc, 16 * s)
    elif hk == 'marias':
        rrect(img, cam, hx - R * 1.02, hy - R * 1.05, hx + R * 1.02, hy - R * 0.5, R * 0.25, hc, INK, 5 * s)
        for sx in (-1, 1): rrect(img, cam, hx + sx * R * 1.0 - R * 0.25, hy - R * 0.6, hx + sx * R * 1.0 + R * 0.25, hy + R * 0.2, R * 0.12, hc, INK, 5 * s)
    # rosto (olhos chibi, mesma linguagem da série)
    ey = hy - R * 0.05
    for sx in (-1, 1):
        cx = hx + sx * R * 0.38
        if expr in ('happy', 'laugh'):
            polyline(img, cam, [(cx - R * 0.17, ey + R * 0.05), (cx, ey - R * 0.12), (cx + R * 0.17, ey + R * 0.05)], INK, 7 * s)
        elif expr == 'angry':
            circle(img, cam, (cx, ey), R * 0.16, CREAM, INK, 5 * s); circle(img, cam, (cx, ey + R * 0.04), R * 0.08, INK)
            line(img, cam, (cx - R * 0.22 * sx, ey - R * 0.3), (cx + R * 0.2 * sx, ey - R * 0.16), INK, 9 * s)
        elif expr in ('shock', 'scared'):
            circle(img, cam, (cx, ey), R * 0.21, CREAM, INK, 5 * s); circle(img, cam, (cx, ey), R * 0.07, INK)
        elif expr == 'cool':
            rrect(img, cam, hx - R * 0.65, ey - R * 0.15, hx + R * 0.65, ey + R * 0.15, R * 0.08, INK)
        else:
            circle(img, cam, (cx, ey), R * 0.16, CREAM, INK, 5 * s); circle(img, cam, (cx, ey + R * 0.03), R * 0.09, INK)
            circle(img, cam, (cx - R * 0.03, ey - R * 0.02), R * 0.035, CREAM)
    if L.get('glasses'):
        for sx in (-1, 1): circle(img, cam, (hx + sx * R * 0.38, ey), R * 0.25, None if False else hd, INK, 5 * s) if False else polyline(img, cam, ellipse_pts(hx + sx * R * 0.38, ey, R * 0.26, R * 0.24), INK, 5 * s, True)
        line(img, cam, (hx - R * 0.12, ey), (hx + R * 0.12, ey), INK, 5 * s)
    my = hy + R * 0.45
    if expr in ('happy', 'cool'):
        polyline(img, cam, [(hx - R * 0.25, my - R * 0.05), (hx, my + R * 0.12), (hx + R * 0.25, my - R * 0.05)], INK, 7 * s)
    elif expr == 'laugh':
        poly(img, cam, [(hx - R * 0.3, my - R * 0.08), (hx + R * 0.3, my - R * 0.08), (hx, my + R * 0.25)], hexc('#8a2a2a'), INK, 5 * s)
    elif expr in ('shock', 'scared'):
        poly(img, cam, ellipse_pts(hx, my + R * 0.05, R * 0.13, R * 0.18), hexc('#8a2a2a'), INK, 5 * s)
    elif expr == 'angry':
        polyline(img, cam, [(hx - R * 0.25, my + R * 0.08), (hx, my - R * 0.05), (hx + R * 0.25, my + R * 0.08)], INK, 7 * s)
    else:
        line(img, cam, (hx - R * 0.18, my), (hx + R * 0.18, my), INK, 7 * s)
    if L.get('mustache'): poly(img, cam, ellipse_pts(hx, my - R * 0.12, R * 0.3, R * 0.09), hc, INK, 4 * s)
    if L.get('beard'): rrect(img, cam, hx - R * 0.7, hy + R * 0.35, hx + R * 0.7, hy + R * 0.9, R * 0.25, hc, INK, 4 * s) if False else polyline(img, cam, [(hx - R * 0.8, hy + R * 0.3), (hx, hy + R * 0.95), (hx + R * 0.8, hy + R * 0.3)], hc, 18 * s)
    if crown: coroa_top1(img, cam, hx, hy - R * (1.25 if hk == 'coque' else 1.0), R * 0.9, t)
    if name:
        px, py = cam.p(hx, hy - R * 1.9)
        text(img, name, px, py, 'black', int(42 * s * cam.z), CREAM, max(3, int(6 * s * cam.z)), INK)
    return dict(head=(hx, hy), r=R, hands=None)

def chefao(img, cam, x, y, s, t, mood='bravo'):
    """chefão de blocos gigante (x,y = pés). s=1 -> ~900 px."""
    br = 1 + 0.02 * math.sin(t * 2)
    body = hexc('#5a3a7a'); dark = hexc('#3a2450'); eye = hexc('#ff3a3a') if mood == 'bravo' else CREAM
    P = lambda dx, dy: (x + dx * s, y + dy * s * br)
    for sx in (-1, 1): rect(img, cam, *P(sx * 150 - 70, -300), *P(sx * 150 + 70, 0), dark, INK, 8 * s)
    rect(img, cam, *P(-260, -720), *P(260, -280), body, INK, 9 * s)
    for k in range(3): rect(img, cam, *P(-220 + k * 160, -680), *P(-120 + k * 160, -620), lerpc(body, CREAM, 0.2))
    arm = {'bravo': -0.3, 'assustado': 2.4, 'envergonhado': 0.9, 'chorando': 1.2, 'apaixonado': 0.4}.get(mood, 0)
    for sx in (-1, 1):
        ax, ay = P(sx * 300, -680)
        tx, ty = ax + sx * math.sin(arm) * 260 * s, ay + math.cos(arm) * 260 * s
        limb(img, cam, (ax, ay), (tx, ty), dark, 120 * s, 8 * s)
        rect(img, cam, tx - 70 * s, ty - 40 * s, tx + 70 * s, ty + 70 * s, dark, INK, 7 * s)
    hx, hy = P(0, -950)
    rect(img, cam, hx - 230 * s, hy - 220 * s, hx + 230 * s, hy + 230 * s, body, INK, 9 * s)
    for sx in (-1, 1):
        poly(img, cam, [(hx + sx * 170 * s, hy - 220 * s), (hx + sx * 260 * s, hy - 420 * s), (hx + sx * 90 * s, hy - 220 * s)], hexc('#e8e2d0'), INK, 7 * s)
    if mood in ('envergonhado', 'chorando', 'apaixonado'):
        for sx in (-1, 1): poly(img, cam, ellipse_pts(hx + sx * 140 * s, hy + 60 * s, 60 * s, 30 * s), hexc('#ee6b6b'))
    for sx in (-1, 1):
        ex_, ey_ = hx + sx * 100 * s, hy - 30 * s
        if mood == 'apaixonado':
            fx.emoji(img, cam, ex_, ey_, 'heart', 1.2 * s, t)
        elif mood == 'chorando':
            rect(img, cam, ex_ - 50 * s, ey_ - 10 * s, ex_ + 50 * s, ey_ + 20 * s, INK)
            for k in range(4):
                q = (t * 1.5 + k / 4) % 1
                circle(img, cam, (ex_ + sx * q * 40 * s, ey_ + 40 * s + q * 300 * s), 18 * s, hexc('#7cc6f2'), INK, 3 * s)
        else:
            sz = 50 if mood != 'assustado' else 70
            rect(img, cam, ex_ - sz * s, ey_ - sz * s, ex_ + sz * s, ey_ + sz * s, eye, INK, 6 * s)
            if mood != 'bravo': rect(img, cam, ex_ - 18 * s, ey_ - 18 * s, ex_ + 18 * s, ey_ + 18 * s, INK)
            if mood == 'bravo': line(img, cam, (ex_ - sx * 80 * s, ey_ - 110 * s), (ex_ + sx * 70 * s, ey_ - 60 * s), INK, 26 * s)
    my = hy + 130 * s
    if mood == 'bravo':
        rect(img, cam, hx - 140 * s, my - 30 * s, hx + 140 * s, my + 40 * s, INK)
        for k in range(5): poly(img, cam, [(hx - 130 * s + k * 60 * s, my - 30 * s), (hx - 100 * s + k * 60 * s, my - 30 * s), (hx - 115 * s + k * 60 * s, my + 10 * s)], CREAM)
    elif mood == 'assustado':
        poly(img, cam, ellipse_pts(hx, my + 10 * s, 60 * s, 80 * s), INK)
    else:
        polyline(img, cam, [(hx - 80 * s, my + 20 * s), (hx, my - 10 * s), (hx + 80 * s, my + 20 * s)] if mood != 'apaixonado' else [(hx - 80 * s, my - 10 * s), (hx, my + 30 * s), (hx + 80 * s, my - 10 * s)], INK, 16 * s)
    coroa_top1(img, cam, hx, hy - 240 * s, 180 * s, t, col='#9a9aa0')
    return dict(head=(hx, hy), r=230 * s)

# ------------------------------------------------------------------ itens
def coroa_top1(img, cam, x, y, w, t=0.0, col='#ffd84a'):
    c = hexc(col)
    poly(img, cam, [(x - w, y), (x - w, y - w * 0.7), (x - w * 0.5, y - w * 0.35), (x, y - w * 0.85), (x + w * 0.5, y - w * 0.35), (x + w, y - w * 0.7), (x + w, y)], c, INK, max(3, w * 0.06))
    for k, dx in enumerate((-0.5, 0, 0.5)): circle(img, cam, (x + dx * w, y - w * 0.15), w * 0.1, hexc(['#e3252d', '#4f8cff', '#5fe08a'][k]), INK, max(2, w * 0.03))

def moeda_bloco(img, cam, x, y, r, t=0.0):
    sq = abs(math.cos(t * 4))
    rrect(img, cam, x - r * max(0.15, sq), y - r, x + r * max(0.15, sq), y + r, r * 0.3, hexc('#ffd84a'), INK, max(3, r * 0.1))
    if sq > 0.5:
        px, py = cam.p(x, y)
        text(img, 'B', px, py, 'black', int(r * 1.2 * cam.z), hexc('#e0a92a'), 0)

def coracao_vida(img, cam, x, y, s=1.0, full=True):
    pts = [(x + 34 * s * (16 * math.sin(a) ** 3) / 16, y - 34 * s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in np.linspace(0, 6.283, 30)]
    poly(img, cam, pts, hexc('#e3252d') if full else hexc('#5a5f73'), INK, 4)

def bau(img, cam, x, y, s=1.0, open_=0.0, t=0.0):
    rect(img, cam, x - 120 * s, y - 120 * s, x + 120 * s, y, hexc('#c48a52'), INK, 6 * s)
    if open_ > 0:
        for k in range(8):
            q = (t * 1.2 + k / 8) % 1
            moeda_bloco(img, cam, x + (k - 4) * 26 * s, y - 140 * s - q * 260 * s * open_, 26 * s, t + k)
    ly = y - 120 * s - 70 * s * open_
    rect(img, cam, x - 125 * s, ly - 60 * s, x + 125 * s, ly + 10 * s, hexc('#b07a42'), INK, 6 * s)
    rect(img, cam, x - 20 * s, y - 135 * s, x + 20 * s, y - 85 * s, hexc('#ffd84a'), INK, 4 * s)

def bandeira(img, cam, x, y, s=1.0, t=0.0, col='#5fe08a'):
    rect(img, cam, x - 8 * s, y - 420 * s, x + 8 * s, y, hexc('#e8e2d0'), INK, 4 * s)
    pts = [(x + 8 * s, y - 420 * s)] + [(x + 8 * s + k * 30 * s, y - 420 * s + 10 * s * math.sin(t * 6 + k)) for k in range(1, 7)] + \
          [(x + 8 * s + k * 30 * s, y - 300 * s + 10 * s * math.sin(t * 6 + k)) for k in range(6, 0, -1)] + [(x + 8 * s, y - 300 * s)]
    poly(img, cam, pts, hexc(col), INK, 5 * s)

def espada_madeira(img, cam, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(rot), math.sin(rot)
    R_ = lambda dx, dy: (x + dx * c - dy * sn, y + dx * sn + dy * c)
    poly(img, cam, [R_(-22 * s, 0), R_(22 * s, 0), R_(22 * s, -300 * s), R_(0, -340 * s), R_(-22 * s, -300 * s)], hexc('#c48a52'), INK, 5 * s)
    poly(img, cam, [R_(-70 * s, 0), R_(70 * s, 0), R_(70 * s, 30 * s), R_(-70 * s, 30 * s)], hexc('#8a5a3b'), INK, 5 * s)
    poly(img, cam, [R_(-16 * s, 30 * s), R_(16 * s, 30 * s), R_(16 * s, 110 * s), R_(-16 * s, 110 * s)], hexc('#6a4a2b'), INK, 5 * s)

# ------------------------------------------------------------------ HUD do jogo
def hud(img, t, vidas=3, moedas=0, nome=None, fase=None, max_vidas=3, botao=True):
    for k in range(max_vidas): coracao_vida(img, ID, 90 + k * 90, 150, 1.0, k < vidas)
    rrect(img, ID, 660, 110, 1010, 200, 40, hexc('#1f2333'), INK, 6)
    moeda_bloco(img, ID, 710, 155, 30, t)
    text(img, f'{moedas:,}'.replace(',', '.'), 880, 155, 'black', 54, hexc('#ffd84a'), 0)
    if nome: text(img, nome, 540, 250, 'black', 44, CREAM, 7, INK)
    if fase: rrect(img, ID, 360, 40, 720, 100, 24, hexc('#2f3157'), INK, 5); text(img, fase, 540, 70, 'black', 38, CREAM, 0)
    if botao: botao_pular(img, ID, 900, 1620, 1.0, t)

def botao_pular(img, cam, x, y, s=1.0, t=0.0, press=0.0):
    r = 95 * s * (1 - 0.12 * press)
    def a(L, s_): circle(L, s_(cam), (x, y), r, hexc('#ffffff'))
    alpha_draw(img, a, 0.55)
    polyline(img, cam, ellipse_pts(x, y, r, r), INK, 6 * s, True)
    poly(img, cam, [(x - 40 * s, y + 20 * s), (x, y - 35 * s), (x + 40 * s, y + 20 * s)], INK)

def game_over(img, k, txt='GAME OVER'):
    if k < 0: return
    def d(L, s_): L[:] = (L * 0.35).astype(np.uint8)
    alpha_draw(img, d, min(1, k / 0.2))
    text(img, txt, 540, 900, 'black', 140, hexc('#e3252d'), 14, INK, scale=back_out(clamp(k / 0.3)) + 0.001)

def vitoria(img, k, txt='VOCÊ VENCEU!', t=0.0):
    if k < 0: return
    fx.confetti(img, ID, t, k)
    text(img, txt, 540, 700, 'black', 120, hexc('#ffd84a'), 14, INK, scale=back_out(clamp(k / 0.3)) + 0.001, rot=-0.05)

def level_up(img, k, txt='LEVEL UP!'):
    if k < 0 or k > 1.4: return
    y = 900 - 200 * ease_out(clamp(k / 1.2))
    text(img, txt, 540, y, 'black', 110, hexc('#5fe08a'), 12, INK, alpha=1 - seg(k, 1.0, 1.4), scale=back_out(clamp(k / 0.25)) + 0.001)

def ranking(img, cam, k, nomes, dest=0, y0=420, title='TOP DO SERVIDOR'):
    """placar; dest = índice que brilha (ex.: a mãe em 1º)."""
    rrect(img, cam, 110, y0 - 120, 970, y0 + 110 * len(nomes) + 20, 34, hexc('#1f2333'), INK, 8)
    text(img, title, *cam.p(540, y0 - 55), 'black', int(58 * cam.z), hexc('#ffd84a'), 0)
    for i, n in enumerate(nomes):
        q = clamp((k - i * 0.12) / 0.25)
        if q <= 0: continue
        yy = y0 + 50 + i * 110
        col = hexc('#ffd84a') if i == dest else hexc('#3a3f55')
        rrect(img, cam, 150 + (1 - q) * 300, yy - 42, 930, yy + 42, 20, col, INK, 5)
        text(img, f'{i + 1}º', *cam.p(220, yy), 'black', int(50 * cam.z), INK if i == dest else CREAM, 0)
        text(img, n, *cam.p(560, yy), 'black', int(50 * cam.z), INK if i == dest else CREAM, 0)
        if i == dest: coroa_top1(img, cam, 860, yy + 18, 40, k)

def chat_jogo(img, cam, k, msgs, y0=1250):
    """chat do jogo: msgs = [(nome, texto, cor)]"""
    rrect(img, cam, 40, y0, 760, y0 + 70 + 70 * len(msgs), 20, hexc('#1f2333'), None)
    def bg(L, s_): rrect(L, s_(cam), 40, y0, 760, y0 + 70 + 70 * len(msgs), 20, hexc('#0b0d16'))
    for i, (n, tx, c) in enumerate(msgs):
        if k < i * 0.35: continue
        fx.text_left(img, f'{n}: ', cam.p(70, y0 + 40 + i * 70), 'black', int(38 * cam.z), hexc(c))
        fx.text_left(img, tx, cam.p(70 + 25 * len(n) + 40, y0 + 40 + i * 70), 'xbold', int(38 * cam.z), CREAM)

# ------------------------------------------------------------------ aparelhos
def _screen(img, cam, x0, y0, x1, y1, tela, t):
    p0 = cam.p(x0, y0); p1 = cam.p(x1, y1)
    ox, oy = int(round(p0[0])), int(round(p0[1])); ex, ey = int(round(p1[0])), int(round(p1[1]))
    sw, sh_ = ex - ox, ey - oy
    if sw < 4 or sh_ < 4 or tela is None: return
    a0, b0, a1, b1 = max(0, ox), max(0, oy), min(W, ex), min(H, ey)
    if a1 <= a0 or b1 <= b0: return
    scr = np.zeros((H, W, 3), np.uint8)
    tela(scr, t)
    scr = cv2.resize(scr, (sw, sh_), interpolation=cv2.INTER_AREA)
    img[b0:b1, a0:a1] = scr[b0 - oy:b1 - oy, a0 - ox:a1 - ox]

def celular(img, cam, x, y, s, t, tela=None, rot=0.0, glow=True):
    """celular em pé centrado em (x,y); s=1 -> 420x860 px. tela(img_tela_1080x1920, t)."""
    w, h = 210 * s, 430 * s
    if glow:
        def g(L, s_): circle(L, s_(cam), (x, y), h * 1.1, hexc('#7fb0ff'))
        alpha_draw(img, g, 0.12)
    rrect(img, cam, x - w, y - h, x + w, y + h, 46 * s, hexc('#1f2333'), INK, 8 * s)
    _screen(img, cam, x - w + 18 * s, y - h + 22 * s, x + w - 18 * s, y + h - 22 * s, tela, t)
    rrect(img, cam, x - 50 * s, y - h + 22 * s, x + 50 * s, y - h + 46 * s, 12 * s, hexc('#1f2333'))

def tv(img, cam, x, y, s, t, tela=None):
    """TV de sala centrada em (x,y); s=1 -> 900x560."""
    w, h = 450 * s, 280 * s
    def g(L, s_): rrect(L, s_(cam), x - w * 1.4, y - h * 1.5, x + w * 1.4, y + h * 1.6, 60, hexc('#7fb0ff'))
    alpha_draw(img, g, 0.15)
    rrect(img, cam, x - w, y - h, x + w, y + h, 18 * s, hexc('#1f2333'), INK, 8 * s)
    if tela is not None:
        # a tela da TV é horizontal: desenha o mundo vertical e recorta o meio
        def tl(scr, tt):
            full = np.zeros((H, W, 3), np.uint8); tela(full, tt)
            band = full[600:600 + int(W * 0.62)]
            scr[:] = cv2.resize(band, (W, H), interpolation=cv2.INTER_AREA)
        _screen(img, cam, x - w + 16 * s, y - h + 16 * s, x + w - 16 * s, y + h - 16 * s, tl, t)
    rect(img, cam, x - 30 * s, y + h, x + 30 * s, y + h + 60 * s, hexc('#2b2f3a'), INK, 5 * s)
    rrect(img, cam, x - 180 * s, y + h + 50 * s, x + 180 * s, y + h + 80 * s, 10 * s, hexc('#2b2f3a'), INK, 5 * s)

def controle(img, cam, x, y, s, t, press=None):
    """controle de videogame genérico (x,y centro); press = 'A'|'B'|None."""
    poly(img, cam, ellipse_pts(x - 150 * s, y + 30 * s, 110 * s, 130 * s), hexc('#3a3f55'), INK, 7 * s)
    poly(img, cam, ellipse_pts(x + 150 * s, y + 30 * s, 110 * s, 130 * s), hexc('#3a3f55'), INK, 7 * s)
    rrect(img, cam, x - 200 * s, y - 90 * s, x + 200 * s, y + 70 * s, 60 * s, hexc('#3a3f55'), INK, 7 * s)
    rect(img, cam, x - 190 * s, y - 20 * s, x - 90 * s, y + 10 * s, INK); rect(img, cam, x - 155 * s, y - 55 * s, x - 125 * s, y + 45 * s, INK)
    for nm, dx, dy, c in (('A', 150, 30, '#5fe08a'), ('B', 200, -15, '#e3252d'), ('X', 100, -15, '#4f8cff'), ('Y', 150, -60, '#ffd84a')):
        pr = press == nm and (t * 8) % 1 < 0.5
        circle(img, cam, (x + dx * s, y + dy * s), (26 if not pr else 21) * s, hexc(c), INK, 5 * s)

def tablet(img, cam, x, y, s, t, tela=None):
    w, h = 330 * s, 450 * s
    rrect(img, cam, x - w, y - h, x + w, y + h, 40 * s, hexc('#e8e2d0'), INK, 8 * s)
    _screen(img, cam, x - w + 26 * s, y - h + 30 * s, x + w - 26 * s, y + h - 30 * s, tela, t)

# ------------------------------------------------------------------ telas prontas (pintam um quadro 1080x1920)
def tela_jogo(scr, t, mundo='mundo_blocos', av='noob', vidas=3, moedas=120, pose='run'):
    GSETS[mundo](scr, ID, t)
    avatar(scr, ID, 540, 1500, 1.4, t, av, 'happy', pose)
    hud(scr, t, vidas, moedas)

def tela_bloqueio(hora='03:00', data='terça-feira, 15 de dezembro'):
    def f(scr, t):
        scr[:] = vgrad(hexc('#1c2350'), hexc('#5a3a7a'))
        text(scr, hora, 540, 560, 'black', 300, CREAM, 0)
        text(scr, data, 540, 780, 'xbold', 60, CREAM, 0)
    return f

def tela_bateria(pct=3):
    def f(scr, t):
        scr[:] = hexc('#0b0d16')
        rrect(scr, ID, 290, 760, 790, 1020, 40, hexc('#0b0d16'), CREAM, 14); rect(scr, ID, 790, 840, 830, 940, CREAM)
        if (t * 3) % 1 < 0.6: rrect(scr, ID, 310, 780, 310 + 460 * pct / 100 + 20, 1000, 26, hexc('#e3252d'))
        text(scr, f'{pct}%', 540, 1160, 'black', 160, hexc('#e3252d'), 0)
    return f

def tela_loja(item='1.000 BLOCOINS', preco='R$ 49,90'):
    def f(scr, t):
        scr[:] = vgrad(hexc('#2f3157'), hexc('#1f2333'))
        text(scr, 'LOJA', 540, 260, 'black', 120, hexc('#ffd84a'), 0)
        for k in range(6): moeda_bloco(scr, ID, 540 + 180 * math.cos(k * 1.05 + t), 800 + 120 * math.sin(k * 1.05 + t), 70, t + k)
        text(scr, item, 540, 1180, 'black', 90, CREAM, 0)
        rrect(scr, ID, 220, 1340, 860, 1520, 60, hexc('#5fe08a'), INK, 10)
        text(scr, 'COMPRAR ' + preco, 540, 1430, 'black', 66, INK, 0)
    return f

def tela_video_chamada(char_fn, nome='Mãe'):
    """char_fn(scr, t) desenha a pessoa (use lib_close.close)."""
    def f(scr, t):
        char_fn(scr, t)
        rrect(scr, ID, 0, 0, W, 220, 0, hexc('#0b0d16'))
        text(scr, nome, 540, 120, 'black', 80, CREAM, 0)
        for k, (c, dx) in enumerate((('#e3252d', -200), ('#5a5f73', 0), ('#5a5f73', 200))):
            circle(scr, ID, (540 + dx, 1700), 90, hexc(c), INK, 6)
    return f

def tela_feed(likes=0, user='@vovo_gamer'):
    def f(scr, t):
        mundo_blocos(scr, ID, t)
        avatar(scr, ID, 540, 1500, 1.6, t, 'vo', 'laugh', 'dance', crown=True)
        text(scr, user, 300, 1720, 'black', 54, CREAM, 7, INK)
        n = int(likes * min(1, t / 1.2))
        fx.emoji(scr, ID, 980, 1000, 'heart', 1.4, t)
        text(scr, (f'{n/1000:.1f} mil' if n >= 1000 else str(n)), 980, 1120, 'black', 48, CREAM, 7, INK)
    return f

TELAS = ['tela_jogo', 'tela_bloqueio', 'tela_bateria', 'tela_loja', 'tela_video_chamada', 'tela_feed']
