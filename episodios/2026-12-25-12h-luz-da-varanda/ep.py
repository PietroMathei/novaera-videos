"""Nesta Cidade 2512-12 — A luz da varanda."""
import sys, os, math, json, random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','biblioteca'))
import numpy as np, cv2
from biblioteca import *
import lib_close as LC, tito as T
from scenes8 import soft
VO=dict(skin='parda',hair='bun',hair_col='grisalho',glasses=True,dress=True,shirt='#8a6fc0',age=1.0,blink_seed=3)
GOLD=hexc('#ffc65a'); MAD=hexc('#8a5e3c')
def named(f,n): f.__qualname__=n; return f

def ceu(img,cam,t,chuva=False):
    img[:]=grad_bg(hexc('#1c2350'),hexc('#4a4a80'))
    rr=random.Random(4)
    for k in range(40):
        a=0.5+0.5*math.sin(t*1.6+k*1.7); circle(img,cam,(rr.uniform(-200,1280),rr.uniform(-100,900)),2+2.2*a,lerpc(hexc('#5a5f95'),CREAM,a))
    circle(img,cam,(860,330),80,hexc('#f7ecc8'))
    for k in range(9):
        x=-260+k*190; h=300+90*math.sin(k*2.3)
        poly(img,cam,[(x,1500),(x,1500-h),(x+85,1500-h-80),(x+170,1500-h),(x+170,1500)],hexc('#2a2f5a'))
        if k%3==0: rect(img,cam,x+60,1500-h+60,x+110,1500-h+120,hexc('#e8b45a'))
def lampada(img,cam,x,y,t,on=1.0,s=1.0,ang=None):
    """lâmpada pendurada no fio: balança como pêndulo real; o halo vai junto."""
    a=mov.pendulo(t,0.10,300*s)+0.015*math.sin(t*1.1) if ang is None else ang; L=250*s
    p=(x+math.sin(a)*L,y+math.cos(a)*L)
    line(img,cam,(x,y),p,INK,7*s)
    if on: soft(img,cam,p,520*s,GOLD,0.42*on); soft(img,cam,p,190*s,hexc('#fff3c0'),0.6*on)
    c,q=math.cos(-a),math.sin(-a); R=lambda u,v:(p[0]+(u*c-v*q)*s,p[1]+(u*q+v*c)*s)
    poly(img,cam,[R(-22,-14),R(22,-14),R(78,42),R(-78,42)],hexc('#2f6f73'),INK,6*s)
    circle(img,cam,R(0,58),36*s,lerpc(hexc('#777777'),hexc('#fff0a8'),on),INK,5*s)
    for k in range(3):
        w=t*(2.1+k*.5)+k*2.1; circle(img,cam,(p[0]+math.cos(w)*(100+22*k)*s,p[1]+(60+math.sin(w*1.7)*55)*s),6*s,hexc('#e9e0c8'))
    return p
def casa(img,cam,t):
    rect(img,cam,430,420,1500,1560,hexc('#c98f6a'),INK,8)
    for k in range(14): line(img,cam,(430,480+k*80),(1500,480+k*80),hexc('#b87d5a'),5)
    poly(img,cam,[(330,430),(1500,430),(1500,250),(480,250)],hexc('#8a3f3a'),INK,8)
    rrect(img,cam,810,860,1050,1540,16,hexc('#5a3a26'),INK,9); circle(img,cam,(850,1210),14,GOLD,INK,4)
    rrect(img,cam,500,800,720,1080,12,hexc('#f0c878'),INK,9); line(img,cam,(610,800),(610,1080),INK,7)
    v=14*math.sin(t*1.2)+7*math.sin(t*2.3)     # cortina com vento
    for sx,x in ((1,506),(-1,714)): poly(img,cam,[(x,806),(x+sx*70,806),(x+sx*46+v,950),(x+sx*62+v*1.6,1072),(x,1072)],hexc('#d0577a'))
    rect(img,cam,-600,1530,1700,2200,MAD,INK,8)
    for k in range(6): line(img,cam,(-600,1600+k*75),(1700,1600+k*75),hexc('#754c2e'),6)
def fundo(img,cam,t): ceu(img,cam,t)
def vassoura(t):
    def d(img,cam,x,y):
        a=0.28*math.sin(t*4.4); L=360
        p=(x+math.sin(a)*L,y+math.cos(a)*L*0.72); q=(x-math.sin(a)*150,y-150)
        line(img,cam,q,p,INK,24); line(img,cam,q,p,hexc('#d9a45a'),14)
        g=0.16*math.cos(t*4.4)      # as cerdas ficam pra trás
        poly(img,cam,[(p[0]-32,p[1]-6),(p[0]+32,p[1]-6),(p[0]+62-g*260,p[1]+88),(p[0]-62-g*260,p[1]+88)],hexc('#e9c46a'),INK,6)
    return d
def regra(img,cam,t):
    casa(img,cam,t); lampada(img,cam,640,430,t+.2)
    chibi(img,cam,770,1660,1.45,t,expr='happy',pose='hold',look=(-.6,0),**VO)
def s_open(img,tl,D,gt): mov.abertura(img,tl,fundo,regra,fala=1.0)
def loop_end(img,tl,D,gt): s_open(img,0,D,0)
def s_cta(*a): pass

def s_oito(img,tl,D,gt):
    """a lâmpada em primeiro plano, os anos despencando e empilhando com peso."""
    cam=push_in(tl,D,.05,540,900); ceu(img,cam.layer(.4),gt); rect(img,cam,-100,-60,1200,190,hexc('#8a3f3a'),INK,8)
    lampada(img,cam,540,170,tl+.4,1,1.5)
    rect(img,cam,-100,1330,1200,2000,MAD,INK,8)
    for k in range(8):
        t0=.08+k*.13; col,row=k%4,k//4; x=210+col*220+(12 if row else 0); y=1330-row*132
        up,sq=mov.queda(tl-t0,1500-row*132,.30)
        if up>1450: continue
        c=mov.corpo(cam,x,y,up,sq,.05*math.exp(-max(0,tl-t0-.8)*5)*math.sin(tl*22))
        rrect(img,c,x-92,y-124,x+92,y,14,CREAM,INK,7); rect(img,c,x-92,y-124,x+92,y-86,hexc('#c9573a'),INK,5)
        text(img,str(2019+k),*c.p(x,y-42),'black',56,INK,0)
        mov.poeira(img,cam,x,y,tl-t0-math.sqrt(2*(1500-row*132)/mov.G),.7)
def passaro(img,cam,x,y,t,s=1.0,up=0,sq=0,col='#4a9bd0'):
    c=mov.corpo(cam,x,y,up,sq,.0)
    for sx in(-1,1): line(img,c,(x+sx*12*s,y-24*s),(x+sx*14*s,y),hexc('#e9944a'),6*s)
    f=(-.9 if up>6 else .25)+(.9*math.sin(t*38) if up>6 else 0)
    poly(img,c,ellipse_pts(x-6*s,y-62*s,56*s,46*s),hexc(col),INK,6*s); circle(img,c,(x+34*s,y-106*s),36*s,hexc(col),INK,6*s)
    poly(img,c,ellipse_pts(x-22*s,y-66*s,36*s,20*s,f),hexc('#2f6f9a'),INK,5*s)
    poly(img,c,[(x+66*s,y-114*s),(x+98*s,y-102*s),(x+66*s,y-92*s)],hexc('#f3b13a'),INK,5*s); circle(img,c,(x+44*s,y-112*s),7*s,INK)
def s_chuva(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,800); ceu(img,cam.layer(.4),gt); tint=np.full_like(img,(18,22,50)); cv2.addWeighted(img,.75,tint,.25,0,dst=img)
    p=lampada(img,cam,540,60,tl+.3,1,2.3,ang=.05*math.sin(tl*2.2))
    nx,ny=p[0],p[1]-20           # ninho em cima da cúpula: vai junto com o balanço
    poly(img,cam,ellipse_pts(nx,ny,150,56),hexc('#8a6238'),INK,7)
    for k in range(9): line(img,cam,(nx-140+k*34,ny-16+(k%3)*9),(nx-96+k*30,ny+14-(k%2)*18),hexc('#c79a5a'),6)
    if tl<2.0: u,q=0,0
    else: u,q=mov.salto(tl-2.0,95)
    u2,q2=mov.salto((tl-.7)%1.1 if tl>.7 else -1,70); passaro(img,cam,nx-10,ny-34,tl,1.25,u2,q2)
    rr=random.Random(2)
    for k in range(90):           # chuva com velocidade constante e respingo no chão
        x=rr.uniform(-60,1140); v=2300+rr.random()*700; y=(rr.uniform(0,1900)+v*tl)%1900-80; z=rr.random()
        line(img,cam,(x-y*.05,y),(x-y*.05-3,y+46+30*z),lerpc(hexc('#5a6aa0'),hexc('#bcd0ff'),z),3+2*z)
    rect(img,cam,-60,1480,1140,2000,hexc('#6a4630'),INK,8)
    for k in range(16):
        ph=(tl*2.6+k*.37)%1; x=rr.uniform(0,1080); poly(img,cam,ellipse_pts(x,1540+(k%5)*70,60*ph,14*ph),None or hexc('#8f6a50'))
        for sx in(-1,1):
            g=ph*.32; circle(img,cam,(x+sx*170*g,1540+(k%5)*70-(520*g-.5*mov.G*.6*g*g*1.3)),7*(1-ph),hexc('#cfe0ff'))
def s_apagar(img,tl,D,gt):
    """o Pipo agacha, pula com gravidade real tentando alcançar o cordão da lâmpada."""
    cam=push_in(tl,D,.05,540,1300); ceu(img,cam.layer(.4),gt); casa(img,cam,gt)
    T0=.75; H1,H2=150,235; d1=mov.salto_dur(H1); t2=T0+d1+.28
    if tl<t2: u,q=mov.salto(tl-T0,H1)
    else: u,q=mov.salto(tl-t2,H2)
    x,ln,and_=mov.anda(tl,-120,430,.7)
    toque=t2+.14+math.sqrt(2*H2/mov.G); ang=mov.pendulo(max(0,tl-toque),.34,300,.5,-math.pi/2) if tl>toque else .02*math.sin(tl*2)
    p=lampada(img,cam,430,330,tl,1,1.15,ang=ang)
    cx=mov.atras(lambda v:p[0] if v<=0 else p[0],0); line(img,cam,(p[0],p[1]+100),(p[0]+math.sin(ang)*90,p[1]+290),INK,7); circle(img,cam,(p[0]+math.sin(ang)*90,p[1]+300),15,GOLD,INK,5)
    ar=u>4
    T.tito(img,cam,x,1660,1.45,tl,expr='determined' if tl<toque else 'shock',pose='walk' if and_ else('arms_up' if tl>T0 else 'idle'),up=u,squash=q,lean=ln,pose_t=tl-T0 if not and_ and tl>T0 else tl,excl=tl>=toque)
    for a,h in((T0,H1),(t2,H2)): mov.poeira(img,cam,x,1665,tl-a-mov.salto_dur(h),1.1)
def s_vo(img,tl,D,gt):
    def b(i,c,t): ceu(i,c.layer(.5),gt); casa(i,c,gt); fx.blur(i,8); soft(i,ID,(540,120),900,GOLD,.30+.03*math.sin(gt*9))
    LC.close(img,tl,VO,'worried',.42,540,840,bg=b,talk=True,push=.07,D=D,look=(.35*math.sin(tl*.9),0))
SB=[[(0,'quente',s_open,True)],[(0,'quente',s_oito,False)],[(0,'quente',s_chuva,False)],[(0,'quente',s_apagar,False)],[(0,'quente',s_vo,True)]]
def build(lead=.12):
    d=json.load(open(os.path.join(HERE,'vo','words.json'))); t=lead; L=[]
    for x in d:
        sp=x['speech_end']; L.append(dict(start=t,dur=x['dur'],speech_end=t+sp,words=[(w[0],t+w[1],t+w[2]) for w in x['words']],spk=x['spk'],text=x['text'])); t+=sp+.06+x['gap']
    S=[]
    for i,ln in enumerate(L):
        a=ln['start'] if i else 0.; b=L[i+1]['start'] if i+1<len(L) else t
        for off,st,fn,cl in SB[i]:
            if S: S[-1]['b']=a+off
            S.append(dict(a=a+off,b=b,style=st,fn=fn,line=i,close=cl))
    return L,S,t
