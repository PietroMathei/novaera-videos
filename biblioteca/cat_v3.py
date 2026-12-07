import numpy as np, cv2, traceback, math
from biblioteca import *
from chibi import chibi, random_cast
import lib_fx3 as f3, lib_fx2 as f2
def ch(img, **k):
    c=dict(random_cast(k.pop('seed',3)),hat=None); c.update(k); return chibi(img, ID, c.pop('x',540), c.pop('y',1700), c.pop('s',1.3), 1.3, **c)
D=[
('corredor', lambda i: (SETS['corredor'](i,ID,1), ch(i,s=0.8,y=1650,expr='sad',pose='idle'))),
('corredor escuro + giz', lambda i: (SETS['corredor_escuro'](i,ID,1), ch(i,s=0.6,y=1500,expr='scared'))),
('corredor longo', lambda i: (SETS['corredor_longo'](i,ID,1))),
('ônibus de frente', lambda i: SETS['onibus_frente'](i,ID,1)),
('dentro do ônibus', lambda i: (SETS['onibus_dentro'](i,ID,1), ch(i,s=1.1,expr='happy',pose='hold',outfit='escolar'))),
('jardim florido', lambda i: (SETS['jardim_florido'](i,ID,1), ch(i,x=380,expr='happy',plaque='ESQUISITO'), ch(i,x=760,seed=9,age=1,hair='bald',hair_col='branco',glasses=True,mustache=True,hat='palha',plaque='PERIGOSO',expr='laugh'))),
('buraco de luz', lambda i: (SETS['buraco_luz'](i,ID,1), ch(i,x=300,s=1.0,y=1700,age=1,hair='bald',hair_col='branco',expr='shock',pose='hands_face'))),
('retrovisor (POV)', lambda i: SETS['retrovisor'](i,ID,1,draw_face=lambda im,c,x,y: chibi(im,c,x,y+420,1.3,1,**dict(random_cast(4),expr='love',hat=None)))),
('parede de potes', lambda i: (SETS['parede_potes'](i,ID,1), ch(i,s=1.0,expr='starstruck'))),
('mapa de cima', lambda i: SETS['mapa_cima'](i,ID,2.5)),
('contador de virar', lambda i: (fx.sunburst(i,1,*fx.BURSTS[3]), f3.flip_counter(i,ID,540,800,62,1,0.1,label='DIAS'))),
('despertador (todo dia)', lambda i: (i.__setitem__(slice(None),hexc('#f4c9a8')), f3.alarm_slam(i,ID,1,0.05))),
('riscos de giz', lambda i: (i.__setitem__(slice(None),hexc('#2a2f45')), f3.tally_marks(i,ID,90,300,180,1,1.0))),
('estações (tempo)', lambda i: (fx.sunburst(i,1,*fx.BURSTS[2]), f3.seasons(i,ID,1,0.4))),
('carta com laço', lambda i: (i.__setitem__(slice(None),hexc('#8a6a4f')), f3.envelope(i,ID,540,900,1.4,0.7))),
('olho macro + reflexo', lambda i: f3.macro_eye(i,ID,1,reflect=lambda im,c,x,y,r: chibi(im,c,x,y+r*0.9,0.22,1,**dict(random_cast(2),hat=None)))),
('lupa', lambda i: (SETS['jardim_florido'](i,ID,1,gate=False), f3.magnifier(i,ID,540,1000,lambda im,c: SETS['jardim_florido'](im,c,1,gate=False),1))),
('mão entrando', lambda i: (SETS['cozinha'](i,ID,1), f3.hand_insert(i,ID,1,'right',(560,1000),item=lambda im,c,x,y: f3.envelope(im,c,x-120,y-60,0.5)))),
('plateia com placas', lambda i: (SETS['onibus_dentro'](i,ID,1), f3.crowd_signs(i,ID,1,['OBRIGADO','POR','ESPERAR','40','ANOS'],2.0))),
('camisa de time', lambda i: (fx.sunburst(i,1,*fx.BURSTS[0]), f3.jersey(i,ID,540,900,'Valdir',47,1.4))),
('flash vermelho (choque)', lambda i: (SETS['escola'](i,ID,1), ch(i,expr='shock',pose='hands_face'), f3.color_flash(i,0.05))),
('zoom blur (transição)', lambda i: (SETS['rua'](i,ID,1), ch(i,pose='run'), f3.zoom_blur(i,0.8))),
('flashback de filme', lambda i: (SETS['praca'](i,ID,1), ch(i,expr='laugh',pose='cheer',kid=True), f3.film_flashback(i,1.0))),
('LOOK final (antes→depois)', lambda i: f2.before_after(i, lambda a,t:(SETS['rua_festa'](a,ID,t), chibi(a,ID,540,1700,1.3,t,**dict(random_cast(5),hat=None,expr='happy'))), lambda b,t:(SETS['rua_festa'](b,ID,t), chibi(b,ID,540,1700,1.3,t,**dict(random_cast(5),hat=None,expr='happy')), finish(b,t,'quente')),1.0,0.5)),
]
T=[]
for n,f in D:
    img=np.zeros((H,W,3),np.uint8)
    try: f(img)
    except Exception: traceback.print_exc(); img[:]=(255,0,0)
    if 'LOOK' not in n: finish(img,1.0,'quente')
    text(img,n,540,1840,'black',62,hexc('#ffd84a'),9,INK)
    T.append(cv2.resize(img,(270,480),interpolation=cv2.INTER_AREA))
while len(T)%6: T.append(np.zeros_like(T[0]))
g=np.vstack([np.hstack(T[r:r+6]) for r in range(0,len(T),6)])
cv2.imwrite('catalogo_v3.jpg',g[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,84])
