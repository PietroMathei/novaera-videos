import sys; sys.path.insert(0,'/home/claude/lib_nc')
import numpy as np, cv2, traceback
from biblioteca import *
import lib_close as LC
MAE = dict(skin='media', hair='bun', hair_col='castanho', dress=True, shirt='#d0577a', blink_seed=2)
T=[]
for i,e in enumerate(LC.CLOSES):
    img=np.zeros((H,W,3),np.uint8)
    try: LC.close(img, 1.1, 'pipo' if i%3==0 else MAE, e)
    except Exception: traceback.print_exc(); img[:]=(255,0,0)
    finish(img,1,'quente'); text(img,e,540,1800,'black',70,hexc('#ffd84a'),9,INK)
    T.append(cv2.resize(img,(270,480)))
while len(T)%6: T.append(np.zeros_like(T[0]))
g=np.vstack([np.hstack(T[r:r+6]) for r in range(0,len(T),6)])
cv2.imwrite('./close.jpg',g[:,:,::-1])
