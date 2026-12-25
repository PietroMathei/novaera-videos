"""CENAS prontas e vivas (dez/2026), usadas nos episódios de 25/12: from lib_cena import *
Relógio: use Roteiro(HERE) -> R.at(linha, 'palavra') = segundo exato em que a palavra é dita (linha começa em 1)."""
import math, random, json, os
import numpy as np, cv2
from biblioteca import *
import lib_close as LC, tito as T, lib_motion as mov
from scenes8 import soft, heart
MAE=dict(skin='media',hair='bun',hair_col='castanho',dress=True,shirt='#d0577a',blink_seed=2)
PAI=dict(skin='media',hair='side',hair_col='castanho',beard=True,shirt='#3f6fb0',pants='#3a3f52',blink_seed=5)
VO=dict(skin='parda',hair='bun',hair_col='grisalho',glasses=True,dress=True,shirt='#8a6fc0',age=1.0,blink_seed=3)
GOLD=hexc('#ffc65a'); MAD=hexc('#8a5e3c'); RED=hexc('#d9423a'); YEL=hexc('#ffd84a')
def named(f,n): f.__qualname__=n; return f
def tint(img,k,col=(16,18,52)):
    if k>0: img[:]=cv2.addWeighted(img,1-k,np.full_like(img,col),k,0)

class Roteiro:
    def __init__(s,here,lead=.12):
        d=json.load(open(os.path.join(here,'vo','words.json'))); t=lead; s.L=[]
        for x in d:
            sp=x['speech_end']; s.L.append(dict(start=t,dur=x['dur'],speech_end=t+sp,words=[(w[0],t+w[1],t+w[2]) for w in x['words']],spk=x['spk'],text=x['text'])); t+=sp+.06+x['gap']
        s.total=t
    def at(s,i,w,k=0,fim=False):
        c=[x for x in s.L[i-1]['words'] if x[0].lower()==w.lower()]; return c[k][2 if fim else 1]
    def build(s,SB,loop):
        S=[]
        for i,ln in enumerate(s.L):
            a=ln['start'] if i else 0.; b=s.L[i+1]['start'] if i+1<len(s.L) else s.total
            for off,st,fn,cl in SB[i]:
                u=b-2/30 if fn is loop else a+off if not isinstance(off,str) else s.at(i+1,off.rstrip('0123456789'),int(off[-1])-1 if off[-1].isdigit() else 0)-.08
                if S: S[-1]['b']=u
                S.append(dict(a=u,b=b,style=st,fn=fn,line=i,close=cl))
        return s.L,S,s.total

# ------------------------------------------------ textos e cartões com mola
def etiqueta(img,txt,t,y=250,col='#2f3157',s=1.0,x=540):
    if t<0: return
    q=mov.mola(t,2.8,.45); c=Cam(max(.01,q*s),0,(1-min(1,q))*-60,x,y)
    r=text_rgba(txt.upper(),'black',62,CREAM,0,INK,1600); w=r.shape[1]/2+38; k=min(1,480/w); c.z*=k
    rrect(img,c,x-w,y-54,x+w,y+54,20,hexc(col),INK,7); blit_rgba(img,r,*c.p(x,y),c.z)
def balao(img,txt,t,y=250):
    import lib_fx4 as F4
    if t>0: F4.balao(img,ID,540,y,txt,t,(0,1),58,col=CREAM,maxw=820)
def escolha(A,B,ta,tb,da,db,ca=('#c9573a','#f2a07a'),cb=('#3f6fb0','#9fc4ff')):
    """dois cartões que caem com peso; o da vez pula quando é falado. ta/tb: função -> segundo absoluto; da/db(img,cam,t) = desenho de cada lado."""
    def f(img,tl,D,gt):
        for x0,(c1,c2) in ((0,ca),(540,cb)):
            sub=np.zeros_like(img); fx.sunburst(sub,tl*.6,c1,c2); img[:,x0:x0+540]=sub[:,270:810]
        rect(img,ID,534,0,546,H,INK); da(img,Cam(1,0,0),tl); db(img,Cam(1,0,0),tl)
        for x,wd,t0,fa,col in((270,A,.05,ta,ca[0]),(810,B,.2,tb,cb[0])):
            up,sq=mov.queda(tl-t0,700,.35); hits=[gt-h for h in fa() if gt>=h]; h=hits[-1] if hits else -1
            if h>=0: u2,q2=mov.salto(h,70); up+=u2; sq+=q2
            c=mov.corpo(ID,x,640,up,sq,.04*math.sin(tl*3+x)*math.exp(-tl)); on=0<=h<1.4
            rrect(img,c,x-235,440,x+235,640,34,YEL if on else CREAM,INK,10); text(img,wd,*c.p(x,540),'black',76 if len(wd)<7 else 66,hexc(col),0,maxw=2000)
        q=mov.mola(tl-.35,3,.4)
        if q>0: circle(img,Cam(q,0,0,540,760),(540,760),70,CREAM,INK,8); text(img,'OU',540,760,'black',max(8,int(58*q)),INK,0)
    return named(f,'s_escolha')

# ------------------------------------------------ closes
def rosto(char,expr,fundo,talk=False,tears=0,cy=850,over=None,pose='idle',fill=.42,**kw):
    def f(img,tl,D,gt):
        def b(i,c,t): fundo(i,c.layer(.5),gt); fx.blur(i,8)
        k=dict(kw); 
        if tears: k['tears']=tears
        lk=k.pop('look',None); lk=lk(tl) if callable(lk) else (lk or (.22*math.sin(tl*.8),0))
        LC.close(img,tl,char,expr(tl,gt) if callable(expr) else expr,fill,540,cy,bg=b,talk=talk,push=.07,D=D,pose=pose,look=lk,**k)
        if over: over(img,tl,gt)
    return named(f,'s_close')

# ------------------------------------------------ cenários vivos
def nuvem(img,cam,x,y,s,col=(255,250,240)):
    for dx,dy,r in((-70,8,46),(0,-14,66),(74,6,50)): circle(img,cam,(x+dx*s,y+dy*s),r*s,col)
    rrect(img,cam,x-112*s,y,x+120*s,y+56*s,28*s,col)
def arvore(img,cam,x,y,s,t,col='#5f9f5a'):
    v=.035*math.sin(t*1.3+x)+.015*math.sin(t*2.9+x); top=(x+v*420*s,y-330*s)
    line(img,cam,(x,y),top,INK,52*s); line(img,cam,(x,y),top,hexc('#8a5e3c'),38*s)
    for dx,dy,r in((-90,30,92),(90,34,88),(0,-46,120)):
        w=1+.6*math.sin(t*1.7+dx); circle(img,cam,(top[0]+dx*s+w*6*s,top[1]+dy*s),r*s,hexc(col),INK,7*s)
    circle(img,cam,(top[0]-30*s,top[1]-80*s),40*s,lerpc(hexc(col),CREAM,.25))
def folhas(img,cam,t,n=7,y1=1640,seed=1,cor=('#d98a3a','#c9573a','#e3b04a')):
    rr=random.Random(seed)
    for k in range(n):
        T0=rr.uniform(0,3.4); u=(t+T0)%3.6; x,y,a=mov.folha(u,rr.uniform(60,1020),-60,y1+rr.uniform(0,180),k)
        poly(img,cam,ellipse_pts(x,y,20,9,a),hexc(cor[k%3]),INK,3)
def parque(img,cam,t,tarde=False):
    img[:]=grad_bg(*((hexc('#f6b27a'),hexc('#fbe3b8')) if tarde else (hexc('#8fd0ea'),hexc('#e9f6ee'))))
    if tarde: circle(img,cam,(800,760),130,hexc('#fff0c0'))
    for k in range(4): nuvem(img,cam,(k*380+t*16)%1500-200,300+90*(k%3),.9+.2*(k%2))
    poly(img,cam,[(-300,1320),(120,1180),(520,1290),(900,1170),(1400,1300),(1400,1700),(-300,1700)],hexc('#a9cf8a'))
    for x,s in((30,1.0),(1010,1.1),(620,.62)): arvore(img,cam,x,1420,s,t)
    rect(img,cam,-600,1400,1700,2300,hexc('#8fbf6a'),INK,6); rect(img,cam,-600,1560,1700,1800,hexc('#e6cfa2'),INK,5)
    for k in range(14):
        x=-100+k*96; v=8*math.sin(t*2+k); line(img,cam,(x,1530),(x+v,1496),hexc('#6fa050'),7)
def quarto_luz(img,cam,t,noite=True,cor='#6f7fb5'):
    base=hexc(cor); rect(img,cam,-400,-300,1500,2300,base)
    for k in range(9): rect(img,cam,-200+k*170,-300,-140+k*170,1500,lerpc(base,CREAM,.06))
    rrect(img,cam,640,420,960,860,14,hexc('#1e2650') if noite else hexc('#bfe3f2'),INK,10); line(img,cam,(800,420),(800,860),INK,8)
    if noite: circle(img,cam,(885,530),42,hexc('#f7ecc8'))
    else: nuvem(img,cam,730+20*math.sin(t*.4),560,.5)
    for sx,x in((1,626),(-1,974)):
        v=12*math.sin(t*1.2+x)+6*math.sin(t*2.4); poly(img,cam,[(x,400),(x+sx*90,400),(x+sx*62+v,640),(x+sx*80+v*1.6,900),(x-sx*10,900)],hexc('#e9a08a'),INK,6)
    rect(img,cam,-400,1480,1500,2300,hexc('#a8744a'),INK,8)
    for k in range(5): line(img,cam,(-400,1570+k*80),(1500,1570+k*80),hexc('#94633d'),5)
def feixe(img,cam,t,a=.16):
    fx2.god_rays(img,cam,t,860,-60); 
    for k in range(16):
        x=300+((k*137)%560)+30*math.sin(t*.6+k); y=(1500-(t*36+k*91)%1200); circle(img,cam,(x,y),4,CREAM)

# ------------------------------------------------ objetos
def vapor(img,cam,x,y,t,s=1.0):
    def g(L,sh):
        for j in range(3):
            pts=[(x+(j-1)*52*s+18*s*math.sin(u*.9-t*4+j)*(u/9),y-u*20*s) for u in range(10)]; polyline(L,sh(cam),pts,CREAM,12*s)
    alpha_draw(img,g,.45)
def prato(img,cam,x,y,s=1.0,t=9,quente=True):
    """prato que cai na mesa e a comida cai nele em seguida."""
    up,sq=mov.queda(t,240*s,.3); c=mov.corpo(cam,x,y,up,sq)
    poly(img,c,ellipse_pts(x,y-14*s,190*s,56*s),hexc('#e6ded0'),INK,7*s); poly(img,c,ellipse_pts(x,y-24*s,140*s,36*s),CREAM,INK,3*s)
    for k,(dx,w,h,col) in enumerate(((-58,62,30,'#fbf6e6'),(48,58,28,'#6a3f26'),(4,44,22,'#c9573a'))):
        u,q=mov.queda(t-.32-.13*k,330*s,.25)
        if u<320*s: c2=mov.corpo(cam,x+dx*s,y-26*s,u,q*1.6); poly(img,c2,ellipse_pts(x+dx*s,y-(38+6*k)*s,w*s,h*s),hexc(col),INK,5*s)
    if quente and t>.9: vapor(img,cam,x,y-70*s,t,s*clamp((t-.9)/.4))
def mesa(img,cam,y=1330):
    rect(img,cam,-300,y,1400,y+80,hexc('#c48a52'),INK,8); rect(img,cam,-300,y+80,1400,2300,hexc('#9a6a40'),INK,8)
def telefone(img,cam,x,y,s=1.0,rot=0.0,tela='#2f6f73',conteudo=None):
    c=Cam(cam.z,cam.ox,cam.oy,cam.cx,cam.cy); R=lambda u,v:(x+(u*math.cos(rot)-v*math.sin(rot))*s,y+(u*math.sin(rot)+v*math.cos(rot))*s)
    poly(img,c,[R(*p) for p in rrect_pts(-250,-480,250,480,56)],INK); poly(img,c,[R(*p) for p in rrect_pts(-224,-452,224,452,40)],hexc(tela))
    if conteudo: conteudo(img,c,R)
def cadeira(img,cam,x,y,s=1.0,col='#a8683a'):
    k=hexc(col); d=lerpc(k,INK,.25)
    for sx in(-1,1): line(img,cam,(x+sx*92*s,y-210*s),(x+sx*100*s,y),INK,34*s); line(img,cam,(x+sx*92*s,y-210*s),(x+sx*100*s,y),d,20*s)
    for sx in(-1,1): line(img,cam,(x+sx*92*s,y-210*s),(x+sx*92*s,y-520*s),INK,36*s); line(img,cam,(x+sx*92*s,y-210*s),(x+sx*92*s,y-520*s),k,22*s)
    for j in range(3): rrect(img,cam,x-104*s,y-(520-j*82)*s,x+104*s,y-(470-j*82)*s,14*s,k,INK,6*s)
    rrect(img,cam,x-125*s,y-235*s,x+125*s,y-190*s,16*s,lerpc(k,CREAM,.2),INK,7*s)
def ondas(img,cam,x,y,t,col=CREAM):
    for k in range(3):
        u=(t*1.4+k/3)%1
        alpha_draw(img,lambda L,sh:polyline(L,sh(cam),ellipse_pts(x,y,120+260*u,120+260*u),col,12,True),.7*(1-u))
def coracoes(img,cam,x,y,t,n=6):
    for k in range(n):
        u=(t*.55+k/n)%1; heart(img,cam,x+120*math.sin(k*2.4)+26*math.sin(t*3+k),y-u*420,30*math.sin(math.pi*u)+1,hexc('#e8415a'),5)
