import sys; sys.path.insert(0,'/home/claude/lib_nc')
import numpy as np, cv2, traceback
from biblioteca import *
import lib_game as G, lib_close as LC
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a')
D=[]
for n,f in G.GSETS.items(): D.append((n, lambda i,f=f: f(i,ID,1.0)))
D+= [('avatares', lambda i: (G.mundo_blocos(i,ID,1), [G.avatar(i,ID,140+k*200,1500-(k%2)*300,0.8,1.0,a,['happy','angry','shock','laugh','neutral','cool','happy'][k],['idle','jump','run','cheer','point','dance','phone'][k],name=a.upper()) for k,a in enumerate(G.AVATARES)])),
 ('chefão bravo', lambda i:(G.castelo_chefao(i,ID,1), G.chefao(i,ID,540,1600,1.0,1,'bravo'), G.avatar(i,ID,200,1700,0.6,1,'mae','angry'))),
 ('chefão envergonhado', lambda i:(G.castelo_chefao(i,ID,1), G.chefao(i,ID,540,1600,1.0,1,'envergonhado'))),
 ('chefão chorando', lambda i:(G.castelo_chefao(i,ID,1), G.chefao(i,ID,540,1600,1.0,1,'chorando'))),
 ('HUD', lambda i:(G.tela_jogo(i,1.0,'lava_mundo','vo',2,980,'jump'))),
 ('ranking', lambda i:(G.lobby_jogo(i,ID,1), G.ranking(i,ID,2,['VOVÓ_LURDES','xXProXx','pipo123','noob_99'],0))),
 ('celular jogo', lambda i:(SETS['quarto'](i,ID,1,'noite'), G.celular(i,ID,540,950,1.4,1.0,lambda s,t:G.tela_jogo(s,t)))),
 ('celular 03:00', lambda i:(SETS['quarto'](i,ID,1,'noite'), G.celular(i,ID,540,950,1.4,1.0,G.tela_bloqueio()))),
 ('bateria', lambda i:(i.__setitem__(slice(None),20), G.celular(i,ID,540,950,1.4,1.0,G.tela_bateria()))),
 ('loja', lambda i:(SETS['sala'](i,ID,1), G.celular(i,ID,540,950,1.4,1.0,G.tela_loja()))),
 ('video chamada', lambda i:(SETS['sala'](i,ID,1), G.celular(i,ID,540,950,1.4,1.0,G.tela_video_chamada(lambda s,t: LC.close(s,t,MAE,'fulminante'))))),
 ('feed', lambda i:(SETS['sala'](i,ID,1), G.celular(i,ID,540,950,1.4,1.0,G.tela_feed(12400)))),
 ('tv + controle', lambda i:(SETS['sala'](i,ID,1), G.tv(i,ID,540,700,1.0,1,lambda s,t:G.tela_jogo(s,t,'castelo_chefao')), G.controle(i,ID,540,1500,1.3,1,'A'))),
 ('itens', lambda i:(G.ilha_ceu(i,ID,1), G.bau(i,ID,300,1500,1.2,1,0.4), G.bandeira(i,ID,800,1500,1,1), G.espada_madeira(i,ID,540,1100,1.2,0.4), G.coroa_top1(i,ID,540,600,150))),
 ('game over', lambda i:(G.lava_mundo(i,ID,1), G.avatar(i,ID,540,1450,1,1,'mae','shock','fall'), G.game_over(i,0.5))),
]
T=[]
for n,f in D:
    img=np.zeros((H,W,3),np.uint8)
    try: f(img)
    except Exception: traceback.print_exc(); img[:]=(255,0,0)
    finish(img,1,'quente'); text(img,n,540,1840,'black',66,hexc('#ffd84a'),9,INK)
    T.append(cv2.resize(img,(270,480)))
while len(T)%6: T.append(np.zeros_like(T[0]))
g=np.vstack([np.hstack(T[r:r+6]) for r in range(0,len(T),6)])
cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else './game.jpg',g[:,:,::-1])
