import sys,render as R,cv2,numpy as np
ts=[float(x) for x in sys.argv[2:]]
im=[cv2.resize(R.frame(t),(270,480),interpolation=cv2.INTER_AREA) for t in ts]
while len(im)%8: im.append(im[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])[:,:,::-1])
