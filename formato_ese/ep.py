"""Formato 'E se...?' — episódio-teste 'E se a sua vó virasse gamer?'. Storyboard + desenho de cada plano.
Cada plano: (peso, estilo, função(img, tl, D, gt), é_close). é_close=True conta pro alvo de 'rosto grande' (~1/3 do tempo)."""
import sys, os, math, json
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
import lib_game as G, lib_fx4 as F4, lib_close as LC
import tito as T
from roteiro import TITLE, WORD

VO = dict(skin='parda', hair='bun', hair_col='grisalho', glasses=True, dress=True, shirt='#8a6fc0', age=1.0, blink_seed=3)
VO_SKIN = '#d49a6a'; VO_SLEEVE = '#8a6fc0'
YEL = hexc('#ffd84a')

def C(): return Cam(1, 0, 0, 540, 900)
def bg_sala(img, cam, t): SETS['sala_tv'](img, cam, t, 'noite', 0)
def bg_dark(img, cam, t): img[:] = vgrad(hexc('#1a1430'), hexc('#3a2450')); fx2.focus_lines(img, ID, t, 540, 900, 60, 560, '#000000', 0.5)

def mãos_controle(img, cam, x, y, s, t, rot=0.0, press='A'):
    """controle nas mãos da vó (insert)."""
    if abs(rot) > 1e-3:
        lay = np.zeros_like(img); m = np.zeros(img.shape[:2], np.uint8)
        G.controle(lay, cam, x, y, s, t, press)
        for sx in (-1, 1): poly(lay, cam, ellipse_pts(x + sx * 190 * s, y + 90 * s, 80 * s, 70 * s), hexc(VO_SKIN), INK, 6 * s)
        M = cv2.getRotationMatrix2D(cam.p(x, y), math.degrees(rot), 1.0)
        lay = cv2.warpAffine(lay, M, (W, H))
        mask = lay.max(axis=2) > 0
        img[mask] = lay[mask]
        return
    for sx in (-1, 1): limb(img, cam, (x + sx * 330 * s, y + 520 * s), (x + sx * 200 * s, y + 110 * s), hexc(VO_SLEEVE), 120 * s, 7 * s)
    G.controle(img, cam, x, y, s, t, press)
    for sx in (-1, 1): poly(img, cam, ellipse_pts(x + sx * 190 * s, y + 90 * s, 80 * s, 70 * s), hexc(VO_SKIN), INK, 6 * s)

def tela_vo(mundo='mundo_blocos', pose='run', mirror=False, moedas=120, vidas=3, crown=False, fall=0.0):
    def f(scr, t):
        G.GSETS[mundo](scr, ID, t)
        y = 1500 + (fall * 700)
        G.avatar(scr, ID, 540, y, 1.4, t, 'vo', 'shock' if fall > 0 else 'happy', 'fall' if fall > 0 else pose, crown=crown)
        if mirror: scr[:] = scr[:, ::-1].copy()
        G.hud(scr, t, vidas, moedas, botao=False)
    return f

# ------------------------------------------------------------------ planos
def s_open(img, tl, D, gt):
    """1º quadro: rosto da vó GRANDE (~42% da altura), já deslumbrada com a TV — e o último quadro repete este."""
    LC.close(img, tl, VO, 'deslumbrado', 0.42, 540, 800, bg=bg_sala, push=0.04, D=D + 1)
    mãos_controle(img, ID, 540, 1560, 0.95, tl)
    F4.ese_title(img, ID, tl + 0.6, TITLE, 250)  # já visível no 1º quadro

def s_ctrl_insert(img, tl, D, gt):
    fx.sunburst(img, tl, '#9a7ae0', '#c9b0ff')
    cam = push_in(tl, D, 0.06)
    mãos_controle(img, cam, 540, 950, 1.7, tl, press='ABXY'[int(tl * 8) % 4])
    F4.emoji_burst(img, cam, 540, 700, 'exclaim', tl - 0.1, 6, 300)

def s_radio(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['sala_tv'](img, cam, tl, 'noite', 0)
    a = chibi(img, cam, 540, 1880, 1.7, tl, **VO, expr='worried', pose='phone', talk=True)
    hx, hy = a['hands'][1]
    G.controle(img, cam, hx, hy - 40, 0.45, tl)
    F4.balao(img, cam, 560, 420, 'RÁDIO??', tl - 0.5, (-0.2, 1), 80)

def s_pipo_frozen(img, tl, D, gt):
    LC.close(img, tl, 'pipo', 'congelado', 0.44, 540, 820, push=0.05, D=D)

def s_dia(n, sub=None, mundo='mundo_blocos'):
    def f(img, tl, D, gt):
        G.GSETS[mundo](img, push_in(tl, D, 0.05), tl)
        F4.dia_card(img, tl, n, tl, sub, ['#e3252d', '#f7a541', '#9a6ae0', '#4f8cff', '#2f3157'][n - 1], 760)
    return f

def s_upside(img, tl, D, gt):
    fx.sunburst(img, tl, '#7cc8ff', '#c9ecff')
    cam = push_in(tl, D, 0.05)
    rot = math.pi * ease_out(clamp(tl / 0.35))
    mãos_controle(img, cam, 540, 980, 1.5, tl, rot=rot)
    F4.circulo(img, ID, 540, 980, 400, tl - 0.35)
    F4.setinha_olha(img, ID, 760, 640, 'AO CONTRÁRIO', tl - 0.45, 1)

def s_tv_backwards(img, tl, D, gt):
    q = clamp(tl / D)
    fall = clamp((q - 0.62) / 0.3)
    SETS['sofa_pov'](img, push_in(tl, D, 0.08, 540, 760), tl, 'noite', 0, tela_vo('lava_mundo', 'run', mirror=True, vidas=1, fall=fall))
    if q > 0.85: G.game_over(img, (q - 0.85) * D, 'GAME OVER')

def s_vo_close(expr, extras=(), balao=None, talk=True, bg=None, fill=0.42, tail=(-0.3, 1), shout=False):
    def f(img, tl, D, gt):
        LC.close(img, tl, VO, expr, fill, 540, 820, bg=bg, extras=extras, talk=talk, push=0.05, D=D)
        if balao: F4.balao(img, ID, 540, 330, balao, tl - 0.12, tail, 70, shout=shout, col=YEL if shout else CREAM)
    return f

def s_pipo_close(expr, extras=(), balao=None, bg=None, shout=False):
    def f(img, tl, D, gt):
        LC.close(img, tl, 'pipo', expr, 0.44, 540, 820, bg=bg, extras=extras, talk=balao is not None, push=0.05, D=D)
        if balao: F4.balao(img, ID, 540, 300, balao, tl - 0.08, (0.2, 1), 76, shout=shout, col=YEL if shout else CREAM)
    return f

def s_feijao(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1100)
    SETS['cozinha'](img, cam, tl, 'dia', 5)
    a = chibi(img, cam, 400, 1880, 1.6, tl, **VO, expr='happy', pose='hold')
    # panela com feijão e colher mexendo
    px, py = 760, 1260
    rrect(img, cam, px - 190, py - 30, px + 190, py + 170, 30, hexc('#5a5f73'), INK, 8)
    poly(img, cam, ellipse_pts(px, py - 20, 180, 50), hexc('#5a3326'), INK, 6)
    for k in range(9): circle(img, cam, (px - 120 + (k * 53) % 240, py - 30 + (k % 3) * 12), 14, hexc('#3a1f18'))
    ang = tl * 7
    line(img, cam, (px + 70 * math.cos(ang), py - 20 + 20 * math.sin(ang)), (px + 160 * math.cos(ang) + 120, py - 260), hexc('#c48a52'), 18)
    fx2.poof(img, cam, px, py - 140, (tl * 0.9) % 1, 1.1, '#f4f1ea')
    hx, hy = a['hands'][0]
    G.controle(img, cam, hx - 40, hy - 10, 0.5, tl, 'A')
    fx.ono(img, cam, 300, 620, 'PULA!', tl - 0.3, 0.75, col=YEL)

def s_lava_jump(img, tl, D, gt):
    G.tela_jogo(img, tl, 'lava_mundo', 'vo', 3, int(120 + 880 * clamp(tl / D)), 'jump')
    F4.pontos(img, ID, 760, 900, '+1000', tl - 0.2)
    G.level_up(img, tl - 0.45, 'FASE COMPLETA!')

def s_boss_roar(img, tl, D, gt):
    cam = fx2.shake_cam(push_in(tl, D, 0.06, 540, 800), tl, 1.0, 14)
    G.castelo_chefao(img, cam, tl)
    G.chefao(img, cam, 540, 1700, 1.0, tl, 'bravo')
    F4.texto_impacto(img, 'ROOOAR!', tl - 0.15, hexc('#ff4a4a'), 380, 150)

def s_eyes(img, tl, D, gt):
    LC.eyes_only(img, tl, VO, 'fulminante', bg=bg_dark)
    F4.relogio_canto(img, ID, '...', -1)

def s_boss_blush(img, tl, D, gt):
    G.castelo_chefao(img, ID, tl)
    cam = Cam(2.1, 0, 520, 540, 700)
    G.chefao(img, cam, 540, 1700, 1.0, tl, 'envergonhado')
    fx.emoji(img, ID, 860, 420, 'sweat', 1.6, tl)

def s_boss_leaves(img, tl, D, gt):
    q = ease_io(clamp(tl / D))
    G.castelo_chefao(img, ID, tl)
    G.chefao(img, ID, 540 + 520 * q, 1700, 1.0 - 0.5 * q, tl, 'chorando')
    G.avatar(img, ID, 200, 1700, 0.75, tl, 'vo', 'cool', 'idle')
    F4.balao(img, ID, 330, 900, 'Vai com Deus!', tl - 0.3, (-0.4, 1), 48)

def s_ranking(img, tl, D, gt):
    G.lobby_jogo(img, push_in(tl, D, 0.04), tl)
    G.ranking(img, ID, tl * 1.4, ['VOVÓ_LURDES', 'xXProXx', 'pipo_123', 'noob_99', 'MestreBloco'], 0, 820)
    F4.circulo(img, ID, 540, 870, 430, tl - 0.6)

def s_crown(img, tl, D, gt):
    cam = push_in(tl, D, 0.06, 540, 1200)
    G.mundo_blocos(img, cam, tl)
    G.avatar(img, cam, 540, 1500, 1.5, tl, 'vo', 'cool', 'dance', crown=True)
    fx.confetti(img, ID, tl, tl)
    fx2.fireworks(img, ID, tl)

def s_3am(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['sala_tv'](img, cam, tl, 'noite', 0, tela_vo('castelo_chefao', 'run', moedas=99999, crown=True))
    a = chibi(img, cam, 540, 2050, 1.6, tl, **VO, expr='determined', pose='hold')
    F4.relogio_canto(img, ID, '03:00', tl - 0.1, 830, 230)
    F4.texto_impacto(img, '3 DA MANHÃ', tl - 0.35, hexc('#ff4a4a'), 470, 130)

def s_fridge(img, tl, D, gt):
    cam = push_in(tl, D, 0.05, 540, 1000)
    SETS['cozinha_geladeira'](img, cam, tl, 'noite', 0)
    q = ease_out(clamp(tl / 0.4))
    op = clamp(1 - (tl - 0.45) / 0.3)
    pote(img, cam, 540, 1250, 1.35, tl, open_=op, label='SORVETE')
    if op > 0.05:
        G.controle(img, cam, 540, lerp(700, 1140, q), 0.55, tl)
    for sx in (-1, 1):
        hx = 540 + sx * 105; hy = lerp(760, 1200, q) - 40 * (1 - op)
        limb(img, cam, (540 + sx * 520, 300), (hx, hy), hexc(VO_SLEEVE), 110, 7)
        poly(img, cam, ellipse_pts(hx, hy, 70, 56), hexc(VO_SKIN), INK, 6)
    F4.circulo(img, ID, 540, 1250, 330, tl - 0.75)
    F4.texto_impacto(img, 'ESCONDEU!', tl - 0.8, YEL, 420, 130)

def pote(img, cam, x, y, s, t, open_=0.0, label='SORVETE', inside=None):
    rrect(img, cam, x - 230 * s, y - 120 * s, x + 230 * s, y + 160 * s, 30 * s, CREAM, INK, 8 * s)
    if inside: inside(img, cam, x, y)
    rect(img, cam, x - 230 * s, y - 40 * s, x + 230 * s, y + 40 * s, hexc('#e3252d'))
    px, py = cam.p(x, y)
    text(img, label, px, py, 'black', int(56 * s * cam.z), CREAM, 0)
    ly = y - 120 * s - 180 * s * open_
    rrect(img, cam, x - 245 * s, ly - 40 * s, x + 245 * s, ly + 14 * s, 18 * s, hexc('#e9e2d0'), INK, 7 * s)

def s_tub_reveal(img, tl, D, gt):
    fx.sunburst(img, tl, '#c9573a', '#f3a27a')
    cam = push_in(tl, D, 0.06)
    def inside(im, c, x, y):
        poly(im, c, ellipse_pts(x, y - 110, 220, 50), hexc('#5a3326'), INK, 5)
        for k in range(10): circle(im, c, (x - 170 + (k * 47) % 340, y - 120 + (k % 3) * 14), 16, hexc('#3a1f18'))
        G.controle(im, c, x + 30, y - 150, 0.42, tl)
    pote(img, cam, 540, 1050, 1.4, tl, open_=clamp(tl / 0.25), inside=inside)
    F4.label_pop(img, ID, 540, 520, 'É FEIJÃO', tl - 0.35) if hasattr(F4, 'label_pop') else fx3.label_pop(img, ID, 540, 520, 'É FEIJÃO', tl - 0.35, '#5a3326')

def s_cta(img, tl, D, gt):
    SETS['sala_tv'](img, push_in(tl, D + 2, 0.04), tl, 'noite', 0)
    a = chibi(img, ID, 540, 1500, 1.25, tl, **VO, expr='smug', pose='idle')
    F4.comment_panel(img, gt, WORD.lower(), tl, speed=0.28, prompt=f'COMENTA "{WORD}"', y=1080, skin=VO_SKIN, sleeve=VO_SLEEVE)

def loop_end(img, tl, D, gt):
    s_open(img, 0.0, 2.0, gt)

# storyboard: planos por fala
SB = [
 [(1.0, 'quente', s_open, True), (0.55, 'quente', s_ctrl_insert, False)],
 [(1.0, 'noite', s_radio, False), (0.6, 'frio', s_pipo_frozen, True)],
 [(0.55, 'quente', s_dia(1, 'O CONTROLE', 'mundo_blocos'), False), (0.9, 'quente', s_upside, False), (0.6, 'quente', s_vo_close('determined', ['suor']), True)],
 [(1.1, 'noite', s_tv_backwards, False), (0.6, 'quente', s_vo_close('desconfiado', balao='DE COSTAS?'), True)],
 [(0.5, 'quente', s_dia(2, 'A LAVA', 'lava_mundo'), False), (0.9, 'quente', s_feijao, False), (0.8, 'quente', s_lava_jump, False)],
 [(0.45, 'noite', s_dia(3, 'O CHEFÃO', 'castelo_chefao'), False), (0.8, 'drama', s_boss_roar, False), (0.9, 'drama', s_eyes, True)],
 [(1.0, 'quente', s_vo_close('suspeita', balao='JÁ ALMOÇOU?'), True), (0.55, 'quente', s_boss_blush, False)],
 [(0.9, 'noite', s_boss_leaves, False), (0.6, 'quente', s_pipo_close('gargalhada'), True)],
 [(0.45, 'quente', s_dia(4, 'O SERVIDOR', 'lobby_jogo'), False), (0.9, 'quente', s_ranking, False), (0.7, 'quente', s_crown, False)],
 [(0.45, 'noite', s_dia(5, '3 DA MANHÃ', 'ilha_ceu'), False), (0.8, 'noite', s_3am, False), (0.7, 'noite', s_vo_close('viciado', talk=False, bg=bg_sala), True)],
 [(1.0, 'noite', s_pipo_close('furia', ['olheiras'], 'VAI DORMIR!', bg=lambda i, c, t: SETS['porta_fresta'](i, c, t, 'noite', 0, 0.6), shout=True), True)],
 [(1.0, 'noite', s_vo_close('malandro', balao='SÓ MAIS UMA!', bg=bg_sala), True)],
 [(0.7, 'noite', s_fridge, False), (0.55, 'quente', s_tub_reveal, False), (0.5, 'quente', s_pipo_close('panico'), True), (0.45, 'quente', s_vo_close('malandro', ['brilho_olho'], talk=False), True)],
 [(1.0, 'noite', s_cta, False), (0.06, 'quente', loop_end, True)],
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
