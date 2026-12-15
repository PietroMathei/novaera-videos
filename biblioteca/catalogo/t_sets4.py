import sys; sys.path.insert(0,'/home/claude/lib_nc')
import numpy as np, cv2, traceback
from biblioteca import *
import lib_sets4 as S4, lib_fx4 as F4, lib_close as LC, lib_game as G
import tito as T
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a')
D=[(n, lambda i,f=f: f(i,ID,1.0)) for n,f in S4.SETS4.items()]
D[3]=('porta_fresta + rosto', lambda i: S4.porta_fresta(i,ID,1,face=lambda im,c,x,y: LC.overlay(im,c,chibi(im,c,x+60,y+520,1.4,1,**MAE,expr='angry'),1,['sombra_olhos','brilho_olho'])))
D+=[('dia_card', lambda i:(G.mundo_blocos(i,ID,1), F4.dia_card(i,1,3,0.5,'ELA SÓ OLHA PRO CHEFÃO'))),
 ('ese_title', lambda i:(S4.sala_tv(i,ID,1), F4.ese_title(i,ID,0.5))),
 ('comment_panel', lambda i:(S4.sala_tv(i,ID,1), F4.comment_panel(i,1,'vó',0.6,prompt='COMENTA "VÓ"'))),
 ('balão + grito', lambda i:(S4.mesa_jantar(i,ID,1), F4.balao(i,ID,540,500,'Já comeu, meu filho?',1,(0.3,1)), F4.balao(i,ID,540,1000,'SÓ MAIS UMA FASE!',1,(-0.3,1),shout=True,col=hexc('#ffd84a')))),
 ('paciência', lambda i:(S4.sala_tv(i,ID,1), F4.paciencia(i,ID,1,0.18), F4.circulo(i,ID,540,760,330,1))),
 ('impacto + relógio', lambda i:(S4.quarto_madrugada(i,ID,1), F4.texto_impacto(i,'3 DA MANHÃ',0.5,hexc('#ff4a4a')), F4.relogio_canto(i,ID,'03:00',1))),
 ('REC + setinha', lambda i:(S4.varanda_rede(i,ID,1), F4.rec_frame(i,3), F4.setinha_olha(i,ID,540,1200,'olha a vó',1))),
 ('pontos + emojis', lambda i:(G.ilha_ceu(i,ID,1), F4.pontos(i,ID,540,900,'+1000',0.3), F4.emoji_burst(i,ID,540,900,'heart',0.4))),
]
T_=[]
for n,f in D:
    img=np.zeros((H,W,3),np.uint8)
    try: f(img)
    except Exception: traceback.print_exc(); img[:]=(255,0,0)
    finish(img,1,'quente'); text(img,n,540,1840,'black',62,hexc('#ffd84a'),9,INK)
    T_.append(cv2.resize(img,(270,480)))
while len(T_)%6: T_.append(np.zeros_like(T_[0]))
g=np.vstack([np.hstack(T_[r:r+6]) for r in range(0,len(T_),6)])
cv2.imwrite('./sets4.jpg',g[:,:,::-1])
