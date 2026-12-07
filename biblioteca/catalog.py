import numpy as np, cv2, sys, math
from gfx import *
from chibi import chibi, random_cast, EXPRS, POSES
from lib_sets import SETS
import lib_fx as fx
def save(name, tiles, cols):
    while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
    g = np.vstack([np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)])
    cv2.imwrite(name, g[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 82])
def tile(fn, label):
    img = np.zeros((H, W, 3), np.uint8); fn(img)
    text(img, label, 540, 1840, 'black', 70, YEL if False else fx.YEL, 9, INK)
    return cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
what = sys.argv[1]
if what == 'sets':
    tods = ['dia', 'tarde', 'noite']
    tiles = []
    for i, (name, f) in enumerate(SETS.items()):
        tod = tods[i % 3] if name not in ('quarto', 'telhados_noite', 'rua_noite') else 'noite'
        def draw(img, f=f, i=i, tod=tod):
            f(img, ID, 1.0 + i * 0.3, tod=tod) if name != 'explosao' else f(img, ID, 1.0)
            if tod == 'tarde': fx.grade(img, 'tarde')
            chibi(img, ID, 380, 1700, 0.85, 1 + i * 0.2, **dict(random_cast(i + 3), expr=EXPRS[i % len(EXPRS)], pose=['idle', 'wave', 'walk', 'point', 'cheer'][i % 5]))
        tiles.append(tile(draw, f'{name} · {tod}'))
    save('catalogo_cenarios.jpg', tiles, 6)
elif what == 'fx':
    T = []
    T.append(tile(lambda img: (fx.sunburst(img, 0.5, *fx.BURSTS[0]), fx.counter_badge(img, ID, 540, 700, 'R$ 300', title='SALÁRIO'), chibi(img, ID, 540, 1700, 1.1, 1, expr='shock', pose='hands_face')), 'sunburst + contador'))
    T.append(tile(lambda img: (fx.sunburst(img, 0.2, *fx.BURSTS[1]), fx.big_number(img, ID, 540, 600, '3x'), chibi(img, ID, 540, 1700, 1.1, 1, expr='cringe', pose='shrug', blush=1)), 'número gigante'))
    T.append(tile(lambda img: (img.__setitem__(slice(None), hexc('#2b3157')), fx.doc_card(img, ID, 540, 900, 'extrato', 1.6, [('PASSAGEM', '-R$ 9.999')] * 5 + [('SALDO', 'R$ 0')])), 'documento: extrato'))
    T.append(tile(lambda img: (img.__setitem__(slice(None), hexc('#e8dcc8')), fx.doc_card(img, ID, 540, 900, 'jornal', 1.6, [('Garoto', 'herói'), ('salva', 'gato')], rot=0)), 'documento: jornal'))
    T.append(tile(lambda img: (img.__setitem__(slice(None), hexc('#f3e3c6')), fx.doc_card(img, ID, 540, 900, 'lista', 1.6, [('Dona Neide', '37'), ('Seu Bira', '112'), ('Cleiton', '480'), ('Jéssica', '15')])), 'documento: fiado'))
    T.append(tile(lambda img: (img.__setitem__(slice(None), hexc('#8a6a4f')), fx.polaroid(img, ID, 540, 900, lambda p, t: (SETS['praca'](p, ID, t), chibi(p, ID, 540, 1500, 1.4, t, expr='happy', hair='bald', hair_col='grisalho', age=1, glasses=True)), 1.0, s=1.4, caption='1959')), 'flashback polaroid'))
    T.append(tile(lambda img: (SETS['quarto'](img, ID, 1, 'noite'), fx.ono(img, ID, 540, 500, 'RONC!', 0.3), chibi(img, ID, 540, 1500, 1.0, 1, expr='sleep', pose='idle')), 'onomatopeia'))
    T.append(tile(lambda img: (SETS['sala'](img, ID, 1), chibi(img, ID, 400, 1700, 1.1, 1, expr='worried', pose='think'), fx.thought(img, ID, 720, 520, 1.0, lambda im, c, x, y: chibi(im, c, x, y + 80, 0.32, 1, expr='happy', hair='bun', hair_col='grisalho', age=1, glasses=True), src=(450, 900))), 'balão de pensamento'))
    T.append(tile(lambda img: (SETS['rua'](img, ID, 1), chibi(img, ID, 540, 1700, 1.0, 1, expr='happy'), fx.arrow(img, ID, 540, 640, 1.0)), 'seta apontando'))
    T.append(tile(lambda img: (SETS['rua_festa'](img, ID, 1), fx.cta_bar(img, ID, 1, 734, 2000)), 'meta de comentários'))
    T.append(tile(lambda img: (SETS['escola'](img, ID, 1), fx.question_box(img, ID, 540, 360, 'Pra quem a sua seta apontaria?')), 'pergunta na tela'))
    T.append(tile(lambda img: (SETS['rua'](img, ID, 1, 'tarde'), fx.grade(img, 'cinza'), fx.rain(img, ID, 1.0), chibi(img, ID, 540, 1700, 1.0, 1, expr='cry', pose='idle')), 'chuva + tom triste'))
    T.append(tile(lambda img: (SETS['campo'](img, ID, 1), fx.leaves(img, ID, 1.0), chibi(img, ID, 540, 1700, 1.0, 1, expr='love', pose='hug', hair='pony', hair_col='ruivo', dress=True, shirt='#e78fa8')), 'folhas caindo'))
    T.append(tile(lambda img: (SETS['rua_noite'](img, ID, 1), fx.snow(img, ID, 1.0), chibi(img, ID, 540, 1700, 1.0, 1, expr='happy', pose='arms_up')), 'neve'))
    T.append(tile(lambda img: (SETS['estadio'](img, ID, 1), fx.confetti(img, ID, 1, 0.4), chibi(img, ID, 540, 1700, 1.0, 1, expr='laugh', pose='cheer', stripes='#ffffff', shirt='#3f9f5a')), 'confete'))
    T.append(tile(lambda img: (SETS['rua'](img, ID, 1), fx.whip(img, 0.6), chibi(img, ID, 540, 1700, 1.0, 1, expr='determined', pose='run')), 'transição chicote'))
    T.append(tile(lambda img: (fx.sunburst(img, 0.3, *fx.BURSTS[2]), fx.tag(img, ID, 540, 300, '1ª NOITE'), [fx.emoji(img, ID, 300 + k * 160, 700, e) for k, e in enumerate(('heart', 'star', 'idea', 'question'))]), 'etiqueta + emojis'))
    T.append(tile(lambda img: (SETS['hospital'](img, ID, 1), chibi(img, ID, 760, 1700, 1.0, 1, expr='sad', pose='idle', shirt='#ffffff', glasses=True, hair='side')), 'hospital'))
    save('catalogo_efeitos.jpg', T, 6)
elif what == 'chars':
    T = []
    for i in range(24):
        def draw(img, i=i):
            img[:] = vgrad(hexc('#f3e7cf'), hexc('#e8d8bd'))
            c = random_cast(i * 7 + 1); c.update(expr=EXPRS[i % len(EXPRS)], pose=POSES[i % len(POSES)], kid=i % 3 == 0, age=1.0 if i % 7 == 3 else 0)
            if c['age']: c.update(hair_col='grisalho', glasses=True)
            chibi(img, ID, 540, 1650, 1.6, 1 + i * 0.37, **c)
        T.append(tile(draw, f'{EXPRS[i % len(EXPRS)]} · {POSES[i % len(POSES)]}'))
    save('catalogo_personagens.jpg', T, 6)
