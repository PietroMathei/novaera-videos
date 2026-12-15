"""FX 4 – efeitos do formato 'E se...?' (ritmo de short de milhões).
dia_card(img,t,n,k,sub)          cartão 'DIA 1' que bate na tela (folha de calendário + carimbo)
ese_title(img,cam,k,txt)          etiqueta 'E SE...?' com a pergunta (título = 1ª frase)
comment_panel(img,t,word,k,...)   painel de comentário: a mão do personagem digita a PALAVRA letra por letra (CTA do fim)
balao(img,cam,x,y,txt,k,tail)     balão de fala com rabinho (fala de personagem na tela)
paciencia(img,cam,k,val,label)    barra 'PACIÊNCIA DA MÃE' esvaziando
circulo(img,cam,x,y,r,k)          círculo vermelho desenhado à mão (destaque de youtuber)
pontos(img,cam,x,y,txt,k)         '+100' subindo
punch(t, k, amt)                  zoom-soco de 0,15 s (Cam) — use nos cortes de piada
emoji_burst(img,cam,x,y,kind,k)   explosão de emojis
rec_frame(img,t,label)            moldura de câmera 'REC' (POV de vídeo caseiro)
texto_impacto(img,txt,k,col)      palavra gigante tremendo (KKKKK, NÃÃÃO, 3 DA MANHÃ)
relogio_canto(img,cam,hora,k)     relógio digital pequeno no canto (passagem de tempo)
setinha_olha(img,cam,x,y,txt,k)   seta curva + legenda apontando um detalhe
"""
import math, random
import numpy as np, cv2
from gfx import *
import lib_fx as fx
YEL = hexc('#ffd84a'); RED_ = hexc('#e3252d')

def dia_card(img, t, n, k, sub=None, col='#e3252d', y=520):
    """k = segundos desde que o cartão entrou. Folha de calendário cai e o 'DIA n' carimba."""
    if k < 0: return
    q = back_out(clamp(k / 0.22), 2.2)
    rot = -0.06 + 0.02 * math.sin(k * 20) * math.exp(-k * 6)
    c = Cam(q, 0, (1 - clamp(k / 0.18)) * -300, 540, y)
    rrect(img, c, 300, y - 190, 780, y + 170, 30, CREAM, INK, 9)
    rrect(img, c, 300, y - 190, 780, y - 80, 30, hexc(col), INK, 9)
    rect(img, c, 300, y - 120, 780, y - 80, hexc(col))
    for sx in (-1, 1): rrect(img, c, 540 + sx * 120 - 16, y - 230, 540 + sx * 120 + 16, y - 150, 10, hexc('#9aa0a8'), INK, 5)
    text(img, 'DIA', *c.p(540, y - 135), 'black', int(56 * c.z), CREAM, 0)
    text(img, str(n), *c.p(540, y + 45), 'black', int(190 * c.z), INK, 0, rot=rot)
    if sub and k > 0.15:
        text(img, sub, 540, y + 260, 'black', 58, YEL, 9, INK, scale=back_out(clamp((k - 0.15) / 0.2)) + 0.001)

def ese_title(img, cam, k, txt='E SE SUA VÓ VIRASSE GAMER?', y=330, col='#2f3157'):
    if k < 0: return
    q = back_out(clamp(k / 0.25), 2.0)
    c = Cam(cam.z * q, cam.ox, cam.oy, 540, y)
    rgba = text_rgba(txt, 'black', 66, CREAM, 0, INK, 860)
    w, h = rgba.shape[1] / 2 + 46, rgba.shape[0] / 2 + 30
    rrect(img, c, 540 - w, y - h, 540 + w, y + h, 28, hexc(col), INK, 8)
    rrect(img, c, 540 - w + 30, y - h - 44, 540 - w + 250, y - h + 16, 18, RED_, INK, 6)
    text(img, 'E SE...?', *c.p(540 - w + 140, y - h - 14), 'black', int(44 * c.z), CREAM, 0)
    blit_rgba(img, rgba, *c.p(540, y), c.z)

def balao(img, cam, x, y, txt, k, tail=(0, 1), size=54, maxw=640, col=CREAM, fg=INK, shout=False):
    """tail=(dx,dy) direção do rabinho (pra quem fala)."""
    if k < 0: return
    q = back_out(clamp(k / 0.18), 2.4)
    c = Cam(cam.z * q, cam.ox, cam.oy, x, y)
    rgba = text_rgba(txt, 'black', size, tuple(fg), 0, INK, maxw)
    w, h = rgba.shape[1] / 2 + 40, rgba.shape[0] / 2 + 30
    tx, ty = x + tail[0] * w * 0.5, y + tail[1] * h
    poly(img, c, [(tx - 40, ty - 10 * tail[1]), (tx + 40, ty - 10 * tail[1]), (tx + tail[0] * 90 + 10, ty + tail[1] * 100)], tuple(col), INK, 6)
    if shout:
        pts = []
        for i in range(28):
            a = i * math.pi / 14; r = 1.0 if i % 2 == 0 else 0.86
            pts.append((x + math.cos(a) * (w + 30) * r, y + math.sin(a) * (h + 30) * r))
        poly(img, c, pts, tuple(col), INK, 6)
    else:
        rrect(img, c, x - w, y - h, x + w, y + h, min(h, 60), tuple(col), INK, 6)
        poly(img, c, [(tx - 34, ty - 14 * tail[1]), (tx + 34, ty - 14 * tail[1]), (tx, ty + 6 * tail[1])], tuple(col))
    blit_rgba(img, rgba, *c.p(x, y), c.z)

def paciencia(img, cam, k, val, label='PACIÊNCIA DA MÃE', y=260, col_ok='#5fe08a', col_low='#e3252d'):
    """val 0..1; pisca vermelho abaixo de 0,25."""
    rrect(img, cam, 120, y - 70, 960, y + 70, 30, hexc('#1f2333'), INK, 7)
    text(img, label, *cam.p(540, y - 30), 'black', int(40 * cam.z), CREAM, 0)
    rrect(img, cam, 160, y + 10, 920, y + 48, 18, hexc('#3a3f55'))
    low = val < 0.25 and (k * 6) % 1 < 0.5
    if val > 0.01: rrect(img, cam, 160, y + 10, 160 + 760 * clamp(val), y + 48, 18, hexc(col_low if (val < 0.25) else col_ok))
    if low: rrect(img, cam, 116, y - 74, 964, y + 74, 32, None, RED_, 0) if False else polyline(img, cam, rrect_pts(116, y - 74, 964, y + 74, 32), RED_, 8, True)

def circulo(img, cam, x, y, r, k, col=RED_, w=12):
    if k < 0: return
    q = ease_out(clamp(k / 0.35))
    pts = [(x + math.cos(a) * r * (1 + 0.06 * math.sin(a * 3)), y + math.sin(a) * r * 0.85 * (1 + 0.05 * math.cos(a * 2))) for a in np.linspace(-1.2, -1.2 + 6.9 * q, 50)]
    if len(pts) > 1: polyline(img, cam, pts, col, w)

def pontos(img, cam, x, y, txt, k, col='#5fe08a'):
    if k < 0 or k > 1.1: return
    yy = y - 180 * ease_out(clamp(k / 1.0))
    text(img, txt, *cam.p(x, yy), 'black', int(80 * cam.z), hexc(col), 9, INK, alpha=1 - seg(k, 0.8, 1.1), scale=back_out(clamp(k / 0.2)) + 0.001)

def punch(t, k, amt=0.12, cx=540, cy=900, base=None):
    """zoom-soco: entra +amt em 0,08 s e volta em 0,2 s. k = tempo desde o soco."""
    z = 1.0
    if 0 <= k < 0.08: z = 1 + amt * (k / 0.08)
    elif 0.08 <= k < 0.28: z = 1 + amt * (1 - ease_out((k - 0.08) / 0.2)) * 0.6
    if base is not None: return Cam(base.z * z, base.ox, base.oy, base.cx, base.cy)
    return Cam(z, 0, 0, cx, cy)

def emoji_burst(img, cam, x, y, kind, k, n=8, dist=320):
    if k < 0 or k > 1.0: return
    q = ease_out(clamp(k / 0.7))
    for i in range(n):
        a = i * 2 * math.pi / n + 0.3
        fx.emoji(img, cam, x + math.cos(a) * dist * q, y + math.sin(a) * dist * q - 80 * q, kind, 0.9 * (1 - 0.5 * seg(k, 0.6, 1.0)), k)

def rec_frame(img, t, label='REC'):
    for (x0, y0, dx, dy) in ((60, 60, 1, 1), (W - 60, 60, -1, 1), (60, H - 60, 1, -1), (W - 60, H - 60, -1, -1)):
        polyline(img, ID, [(x0, y0 + dy * 110), (x0, y0), (x0 + dx * 110, y0)], CREAM, 10)
    if (t * 2) % 1 < 0.6: circle(img, ID, (130, 150), 22, RED_)
    fx.text_left(img, label, (170, 150), 'black', 52, CREAM)
    s = int(t); fx.text_left(img, f'00:{s // 60:02d}:{s % 60:02d}', (720, 150), 'xbold', 46, CREAM)

def texto_impacto(img, txt, k, col=YEL, y=820, size=170, rot=-0.06):
    if k < 0: return
    sh = 10 * math.sin(k * 60) * math.exp(-k * 4)
    text(img, txt, 540 + sh, y, 'black', size, col, 16, INK, scale=back_out(clamp(k / 0.16), 2.6) + 0.001, rot=rot, maxw=1000)

def relogio_canto(img, cam, hora, k, x=830, y=230):
    if k < 0: return
    q = back_out(clamp(k / 0.2))
    c = Cam(cam.z * q, cam.ox, cam.oy, x, y)
    rrect(img, c, x - 170, y - 70, x + 170, y + 70, 20, hexc('#0b0d16'), INK, 6)
    text(img, hora, *c.p(x, y), 'black', int(84 * c.z), hexc('#ff4a4a'), 0)

def setinha_olha(img, cam, x, y, txt, k, side=1):
    if k < 0: return
    q = ease_out(clamp(k / 0.3))
    sx, sy = x + side * 260, y - 260
    pts = [(lerp(sx, x + side * 40, u * q) + side * 50 * math.sin(u * math.pi), lerp(sy, y - 40, u * q)) for u in np.linspace(0, 1, 16)]
    polyline(img, cam, pts, YEL, 14)
    if q > 0.9:
        ex, ey = pts[-1]
        poly(img, cam, [(ex - 30, ey - 30), (ex + side * 10 + 20, ey + 10), (ex - 34 + side * 20, ey + 30)], YEL, INK, 4)
    text(img, txt, *cam.p(sx + side * 30, sy - 60), 'black', int(54 * cam.z), YEL, 9, INK, alpha=q)

def comment_panel(img, t, word, k, char_draw=None, prompt=None, y=1050, skin='#e5a77f', sleeve='#d0577a', title='Adicionar comentário...', speed=0.09):
    """CTA final do formato: painel de comentário por cima da cena, a mão (do personagem) digita a PALAVRA letra por letra.
    k = segundos desde que o painel entrou. Uma letra a cada 0,09 s. prompt = texto grande acima (ex.: 'COMENTA VÓ')."""
    if k < 0: return
    q = ease_out(clamp(k / 0.25))
    yy = y + (1 - q) * 900
    c = Cam(1, 0, yy - y, 540, y)
    # teclado
    rrect(img, c, 40, y + 160, 1040, y + 760, 30, hexc('#2b2f3a'), INK, 7)
    keys = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']
    typed = max(0, int((k - 0.3) / speed) + (1 if k > 0.3 else 0))
    cur = word[:min(len(word), typed)]
    last = word[len(cur) - 1].upper() if cur else None
    for r, row in enumerate(keys):
        for i, ch in enumerate(row):
            x = 540 - len(row) * 47 + 47 + i * 94; ky = y + 240 + r * 120
            hit = last is not None and __import__('unicodedata').normalize('NFD', last)[0] == ch and ((k - 0.3) % speed) < speed * 0.6 and typed <= len(word)
            rrect(img, c, x - 40, ky - 46, x + 40, ky + 46, 12, hexc('#5a5f73') if hit else hexc('#4a4f63'), INK, 3)
            text(img, ch, *c.p(x, ky), 'black', 44, CREAM, 0)
    rrect(img, c, 300, y + 600, 780, y + 690, 14, hexc('#4a4f63'), INK, 3)
    # caixa de comentário
    rrect(img, c, 40, y - 40, 1040, y + 120, 40, CREAM, INK, 7)
    circle(img, c, (120, y + 40), 50, hexc(skin), INK, 5)
    shown = cur + ('|' if (t * 2.5) % 1 < 0.6 else '')
    if cur: fx.text_left(img, shown.upper(), c.p(200, y + 40), 'black', 72, INK)
    else: fx.text_left(img, title + ('|' if (t * 2.5) % 1 < 0.6 else ''), c.p(200, y + 40), 'xbold', 46, hexc('#9aa0a8'))
    rrect(img, c, 880, y, 1010, y + 80, 30, hexc('#4f8cff') if cur else hexc('#9aa0a8'), INK, 5)
    poly(img, c, [(915, y + 18), (985, y + 40), (915, y + 62), (930, y + 40)], CREAM)
    # mão digitando
    if k > 0.25 and (k - 0.3) < speed * len(word) + 1.4:
        import unicodedata
        idx = min(len(word), max(1, typed)) - 1
        ch = unicodedata.normalize('NFD', word[idx].upper())[0]
        hx, hy = 540, y + 360
        for r, row in enumerate(keys):
            if ch in row:
                i = row.index(ch); hx = 540 - len(row) * 47 + 47 + i * 94; hy = y + 240 + r * 120
        tap = 18 * abs(math.sin((k - 0.3) / speed * math.pi)) if typed <= len(word) else 0
        limb(img, c, (hx + 300, y + 1100), (hx + 60, hy + 120 - tap), hexc(sleeve), 120, 7)
        poly(img, c, ellipse_pts(hx + 40, hy + 90 - tap, 70, 56), hexc(skin), INK, 6)
        limb(img, c, (hx + 10, hy + 60 - tap), (hx, hy + 10 - tap), hexc(skin), 34, 6)
    if prompt and k > 0.2:
        text(img, prompt, 540, y - 220, 'black', 96, YEL, 12, INK, scale=back_out(clamp((k - 0.2) / 0.25)) + 0.001, rot=-0.04)

FX4 = ['dia_card', 'ese_title', 'comment_panel', 'balao', 'paciencia', 'circulo', 'pontos', 'punch', 'emoji_burst', 'rec_frame',
       'texto_impacto', 'relogio_canto', 'setinha_olha']
