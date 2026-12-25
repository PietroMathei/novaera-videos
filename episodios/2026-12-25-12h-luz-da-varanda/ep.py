"""Nesta Cidade 2512-12 — A luz da varanda."""
import sys, os, math, json, random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','biblioteca'))
import numpy as np, cv2
from biblioteca import *
from lib_cena import *
R=Roteiro(HERE)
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
def s_open(img,tl,D,gt): mov.abertura(img,tl,fundo,regra,fala=R.at(1,'cidade',fim=True))
def loop_end(img,tl,D,gt): s_open(img,0,D,0)
def s_cta(*a): pass
TIO0=dict(skin='parda',hair='spiky',hair_col='preto',shirt='#4f9b7a',pants='#3a3f52',blink_seed=7)
TIO=dict(TIO0,hair='side',beard=True)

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
    T0=.55; H1,H2=150,235; d1=mov.salto_dur(H1); t2=T0+d1+.28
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

def fcasa(i,c,t): ceu(i,c,t); casa(i,c,t)
def fdia(i,c,t): quarto_luz(i,c,t,False,'#d8b48a')
def fnoite(i,c,t): quarto_luz(i,c,t,True,'#5f6fa5')
def fluz(i,c,t): ceu(i,c,t); casa(i,c,t); lampada(i,c,250,140,t,1,1.5)
def mochila(img,cam,x,y,t,s=1.0,col='#c9573a'):
    """balança atrasada em relação ao passo."""
    a=.10*math.sin(t*6.5-.9); c=mov.corpo(cam,x,y,14*abs(math.sin(t*6.5-.7)),0,a)
    rrect(img,c,x-70*s,y-190*s,x+70*s,y,34*s,hexc(col),INK,8*s); rrect(img,c,x-46*s,y-90*s,x+46*s,y-22*s,16*s,lerpc(hexc(col),INK,.2),INK,6*s); line(img,c,(x-40*s,y-186*s),(x+40*s,y-186*s),INK,8*s)

def s_retrato(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,900); quarto_luz(img,cam.layer(.4),gt,True,'#a8785a')
    a=mov.pendulo(tl,.16,420,1.1); px,py=540,430; ca,sa=math.cos(a),math.sin(a); Q=lambda u,v:(px+u*ca-v*sa,py+u*sa+v*ca)
    circle(img,cam,(px,py),14,GOLD,INK,5); line(img,cam,(px,py),Q(-150,130),INK,6); line(img,cam,(px,py),Q(150,130),INK,6)
    poly(img,cam,[Q(-290,130),Q(290,130),Q(290,870),Q(-290,870)],hexc('#c9a24a'),INK,10); poly(img,cam,[Q(-245,175),Q(245,175),Q(245,825),Q(-245,825)],hexc('#bfe0d8'),INK,6)
    x,y=Q(0,805); chibi(img,mov.CamF(cam,x,y,0,-a),x,y,1.12,tl,expr='happy',sombra=False,**TIO0)
    etiqueta(img,'TIO DAVI',gt-R.at(6,'Davi'),1500-190,'#2f6f4a')
def s_partida(img,tl,D,gt):
    cam=push_in(tl,D,.05,300,1500); ceu(img,cam.layer(.4),gt); casa(img,cam,gt); lampada(img,cam,640,430,gt)
    x,l,an=mov.anda(tl,560,150,D+.5); mochila(img,cam,x+66,1545,tl,1.25)
    chibi(img,cam,x,1690,1.4,tl,expr='worried',pose='walk',lean=l,dir=-1,look=(-.6,0),**TIO0)
    chibi(img,cam,880,1660,1.4,tl,expr='sad',pose='wave',look=(-.8,0),**VO); folhas(img,cam,gt,6)
def _prato(n,lab,line_,w):
    def f(img,tl,D,gt):
        cam=push_in(tl,D,.06,540,1300); quarto_luz(img,cam.layer(.4),gt,True,'#8a6f9a')
        cadeira(img,cam,540,1560,1.75); mesa(img,cam,1290); prato(img,cam,540,1345,1.75,tl)
        etiqueta(img,lab,tl-.1,260,('#2f6f4a','#c9573a')[n%2])
    return named(f,'s_prato')
s_p1=_prato(0,'1º NATAL',8,''); s_p2=_prato(1,'2º NATAL',8,'')
def s_jantar(img,tl,D,gt):
    cam=push_in(tl,D,.08,700,900); ceu(img,cam.layer(.3),gt)
    rect(img,cam,-200,-200,1300,330,hexc('#8a6f9a')); rect(img,cam,-200,-200,230,2300,hexc('#8a6f9a')); rect(img,cam,1010,-200,1300,2300,hexc('#8a6f9a')); rect(img,cam,-200,1050,1300,2300,hexc('#8a6f9a'))
    for k in range(6): line(img,cam,(560+k*66,1040),(560+k*66,800),hexc('#1c1f3a'),13)
    line(img,cam,(530,850),(930,850),hexc('#1c1f3a'),13); rrect(img,cam,230,330,1010,1050,10,None,INK,14) if False else polyline(img,cam,rrect_pts(230,330,1010,1050,10),INK,16,True)
    v=12*math.sin(gt*1.3); poly(img,cam,[(215,320),(400,320),(330+v,700),(370+v*1.7,1090),(215,1090)],hexc('#c9573a'),INK,7)
    chibi(img,cam,330,1700,1.6,tl,expr='sad',pose='hold',look=(.9*ease_io(tl/.9),-.1),**VO); mesa(img,cam,1420)
    prato(img,cam,470,1475,1.05,9); prato(img,cam,840,1475,1.05,9,False); etiqueta(img,'3º NATAL',tl-.1,230,'#5a6070')
def s_cadeira(img,tl,D,gt):
    cam=push_in(tl,D,.09,540,1150); quarto_luz(img,cam.layer(.4),gt,True,'#6a628f'); tint(img,.25)
    def g(L,sh): poly(L,sh(cam),[(430,-60),(650,-60),(900,1660),(180,1660)],hexc('#ffe9a8'))
    alpha_draw(img,g,.28); poly(img,cam,ellipse_pts(540,1640,330,56),hexc('#c79a62')); cadeira(img,cam,540,1640,2.0)
    for k in range(14): circle(img,cam,(330+(k*97)%420+22*math.sin(gt+k),1560-(gt*34+k*83)%1150),4,CREAM)
    u=clamp((tl-.35)/2.6)*2.6; x,y,a=mov.folha(u,520,120,1168,1); poly(img,cam,ellipse_pts(x,y,40,17,a),hexc('#d98a3a'),INK,5)
def s_ninguem(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); quarto_luz(img,cam.layer(.4),gt,True,'#6a628f'); cadeira(img,cam,720,1640,1.75)
    if tl<1.15: x,l,an=mov.anda(tl,-60,430,.8); e,p='neutral',('walk' if an else 'idle'); d=1
    else: x,l,an=mov.anda(tl-1.15,430,150,1.0); e,p='sad','walk' if an else 'idle'; d=-1
    pipo(img,cam,x,1690,1.5,tl,expr=e,pose=p,lean=l,dir=d,look=(.7 if tl<1.7 else -.4,.1)); etiqueta(img,'NINGUÉM SENTA',gt-R.at(9,'senta'),260,'#5a6070')
def pipo(img,cam,x,y,s,t,**k): return T.tito(img,cam,x,y,s,t,**k)
def s_varre(img,tl,D,gt):
    cam=push_in(tl,D,.06,500,1300); ceu(img,cam.layer(.4),gt); casa(img,cam,gt); lampada(img,cam,470,330,gt,1,1.15)
    chibi(img,cam,640+18*math.sin(tl*4.4-.5),1690,1.55,tl,expr='happy',pose='hold',lean=.05*math.sin(tl*4.4),hold_item=vassoura(tl),**VO)
    P=2*math.pi/4.4
    for k in range(10):
        n=(k%3); t0=n*P+.25+.03*k; u=(tl-t0)
        x0,y0=520-14*k,1690+(k%4)*16
        if u<0: x,y,a=x0,y0,k
        else: x,y,a=mov.arremesso(min(u,.62),(x0,y0),(x0-330-30*k,y0+20),.62); a+=u*7*(u<.62)
        poly(img,cam,ellipse_pts(x,y,26,12,a),hexc(('#d98a3a','#c9573a','#e3b04a')[k%3]),INK,4)
def s_msg(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,900); parque(img,cam.layer(.35),gt,True); tint(img,.35,(40,30,70))
    r=.05*math.sin(tl*1.6)*1; 
    def tela(im,c,Q):
        q=mov.mola(tl-.15,2.6,.42)
        if q>0:
            x,y=Q(0,-120); cc=Cam(max(.01,q),0,0,x,y); rrect(im,cc,x-215,y-120,x+215,y+120,34,hexc('#c8f0c0'),INK,6); circle(im,cc,(x-120,y-6),46,hexc('#fff0a8'),INK,6)
            soft(im,cc,(x-120,y-6),100,GOLD,.4+.2*math.sin(tl*6)); text(im,'A LUZ TÁ',x+60,y-34,'black',max(6,int(46*q)),hexc('#2f6f4a'),0); text(im,'ACESA',x+60,y+26,'black',max(6,int(46*q)),hexc('#2f6f4a'),0)
        q=mov.mola(tl-1.0,2.6,.42)
        if q>0:
            x,y=Q(40,150); cc=Cam(max(.01,q),0,0,x,y); rrect(im,cc,x-160,y-70,x+160,y+70,34,CREAM,INK,6)
            for k in range(3): circle(im,cc,(x-60+k*60,y-14*max(0,math.sin(tl*8-k*.9))),16,hexc('#8a8f9a'))
    telefone(img,cam,540,880,1.02,r,'#e9dfd0',tela); coracoes(img,cam,850,1100,tl,5); etiqueta(img,'MANDA PRA QUEM MORA LONGE',tl-.1,250,'#2f6f73')
def s_geladeira(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1300); SETS['cozinha'](img,cam.layer(.4),gt,'dia',4)
    q=mov.mola(tl-.35,1.7,.5); lean=.07*q; c=mov.corpo(cam,840,1680,0,0,lean)
    rrect(img,c,560,560,960,1680,40,hexc('#e9efe9'),INK,11); line(img,c,(560,980),(960,980),INK,9); line(img,c,(610,840),(610,930),INK,16); line(img,c,(610,1030),(610,1200),INK,16)
    for k,(a,b,h) in enumerate(((760,700,'#c9573a'),(860,800,'#f3c64b'),(730,1130,'#4a9bd0'))): rrect(img,c,a-40,b-36,a+40,b+36,8,hexc(h),INK,5)
    pipo(img,cam,390+14*q,1690,1.55,tl,expr='determined',pose='hold',lean=.16*q+.01*math.sin(tl*30)*(tl<1))
    if tl>.75: x,y,a=mov.folha(tl-.75,500,720,1700,2); poly(img,cam,[(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)) for u,v in((-70,-46),(70,-46),(70,46),(-70,46))],CREAM,INK,6)
def s_papel(img,tl,D,gt):
    cam=push_in(tl,D,.09,540,950); SETS['cozinha'](img,cam.layer(.4),gt,'dia',4); fx.blur(img,8)
    up,sq=mov.queda(tl,60,.3); a=.05*math.sin(tl*2.2); c=mov.CamF(cam,540,1250,sq,a,up)
    limb(img,cam,(-120,1900),(250,1330),hexc('#f08a3c'),190,10); limb(img,cam,(1200,1900),(830,1330),hexc('#f08a3c'),190,10)
    poly(img,c,[(190,690),(900,660),(880,1270),(210,1290)],CREAM,INK,9); 
    for k in range(4): line(img,c,(250,810+k*110),(830,800+k*110),hexc('#a8c4e0'),4)
    text(img,'TIO DAVI',*c.p(540,770),'black',88,hexc('#c9573a'),0,rot=.03)
    n=int(clamp((tl-.25)/.8)*9)
    for k in range(n): line(img,c,(270+k*62,960+14*math.sin(k*2)),(300+k*62,890+18*math.cos(k*3)),INK,12); circle(img,c,(292+k*62,965),9,INK)
    for x in(235,845): circle(img,cam,(x,1300),82,hexc('#f6cfae'),INK,10)
def s_dedo(img,tl,D,gt):
    cam=push_in(tl,D,.07,540,900); fdia(img,cam.layer(.4),gt); fx.blur(img,8); tr=5*math.sin(tl*38)
    def tela(im,c,Q):
        text(im,'TIO DAVI',*Q(0,-250),'black',74,CREAM,0); k=1+.07*math.sin(tl*7); circle(im,c,Q(0,210),105*k,hexc('#4fbf6a'),INK,8); rrect(im,c,*Q(-46,190),*Q(46,230),18,CREAM)
    telefone(img,cam,540,880,1.1,.02*math.sin(tl*2),'#2f3a5a',tela)
    limb(img,cam,(1150,1950),(700+tr,1330+tr),hexc('#f08a3c'),190,10); limb(img,cam,(760+tr,1360),(585+tr,1235+14*math.sin(tl*3)),hexc('#f6cfae'),100,9)
def _da(i,c,t):
    a=.12*math.sin(t*46)*(math.sin(t*5)>-.2); telefone(i,c,270,1110,.52,a,'#4fbf6a',lambda im,cc,Q:text(im,'LIGAR',*Q(0,0),'black',52,CREAM,0)); ondas(i,c,270,1110,t)
def _db(i,c,t):
    circle(i,c,(810,1060),120,hexc('#f7ecc8'),INK,8); circle(i,c,(862,1030),104,hexc('#6f98d8'))
    for k in range(3):
        u=(t*.4+k/3)%1; text(i,'z',int(880+60*u),int(980-200*u),'black',int(40+50*u),CREAM,8,INK,alpha=math.sin(math.pi*u))
s_esc=escolha('LIGO','RESPEITO',lambda:[R.at(14,'Ligava'),R.at(14,'ligo')],lambda:[R.at(14,'respeitava'),R.at(14,'respeito')],_da,_db)
def s_liga(img,tl,D,gt):
    cam=push_in(tl,D,.07,540,1000); fluz(img,cam.layer(.5),gt); a=pipo(img,cam,540,1700,1.9,tl,expr='worried',pose='phone',look=(.5,-.2))
    for w in(0,1):
        h=gt-R.at(15,'Chamou',w)
        if 0<h<.7: ondas(img,cam,a['hands'][1][0],a['hands'][1][1]-30,h,YEL)
def quartod(i,c,t):
    img=i; rect(img,c,-300,-300,1400,2300,hexc('#6d7a8a')); rrect(img,c,120,330,620,900,8,hexc('#1a2146'),INK,12)
    rr=random.Random(6)
    for k in range(7):
        h=150+rr.random()*280; rect(img,c,126+k*70,894-h,190+k*70,894,hexc('#2a3568'))
        for m in range(int(h//60)): circle(img,c,(158+k*70,880-m*56),7,YEL if math.sin(t*.7+k*3+m*5)>-.3 else hexc('#3a4578'))
    rect(img,c,-300,1480,1400,2300,hexc('#4f5866'),INK,8); lampada(img,c,860,-40,t,.6,1.3)
def s_atende(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1300); quartod(img,cam.layer(.5),gt); rect(img,cam,-80,1300,440,1360,hexc('#8a5a32'),INK,7); rect(img,cam,-20,1360,30,1900,hexc('#8a5a32'),INK,7)
    b=gt-R.at(15,'atendeu')+.25
    if b<0: u=(tl%.34); up,_=mov.salto(u,26,1,.02); c=mov.corpo(cam,280,1300,up,0,.12*math.sin(tl*50)); rrect(img,c,200,1270,360,1300,10,INK); ondas(img,cam,280,1270,tl)
    chibi(img,cam,700,1700,1.65,tl,expr='shock' if b<0 else 'worried',pose='phone' if b>=0 else 'idle',pose0='idle',pose_t=max(0,b),look=(-.8 if b<0 else 0,.2),**TIO)
def s_mudo(img,tl,D,gt):
    cam=push_in(tl,D,.07,540,1000); quartod(img,cam.layer(.5),gt); q=ease_io((gt-R.at(18,'nada'))/.6)
    chibi(img,cam,540,1700,1.85,tl,expr='sad',pose='phone' if q<=0 else 'idle',pose0='phone' if q>0 else 'idle',pose_t=max(0,gt-R.at(18,'nada')),look=(0,.9*q),tears=1.0*(q>.5),**TIO)
def s_desligou(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); quartod(img,cam.layer(.5),gt); up,sq=mov.queda(tl,620,.38)
    ds=60*math.exp(-max(0,tl-.54)*5)*(tl>.54); poly(img,cam,[(-100,1330),(300,1322),(540,1330+ds),(800,1322),(1200,1330),(1200,2100),(-100,2100)],hexc('#7f9ac0'),INK,9)
    for k in range(5): line(img,cam,(-100,1450+k*110),(1200,1450+k*110+ds*.3),hexc('#6d88b0'),10)
    c=mov.corpo(cam,540,1345+ds*.6,up,sq,.25*math.exp(-tl*3)*math.sin(tl*17)); rrect(img,c,270,1060,810,1340+ds*.6,44,INK); rrect(img,c,300,1084,780,1316+ds*.6,28,hexc('#3a2430'))
    text(img,'CHAMADA',*c.p(540,1160),'black',58,CREAM,0); text(img,'ENCERRADA',*c.p(540,1235),'black',58,RED,0)
def s_degrau(img,tl,D,gt):
    cam=push_in(tl,D,.10,540,1200); ceu(img,cam.layer(.4),gt); casa(img,cam,gt); lampada(img,cam,700,430,gt,1,1.1)
    rect(img,cam,120,1560,820,1660,hexc('#a06c46'),INK,8); pipo(img,cam,430,1665,1.75,tl,expr='sad',pose='sit',look=(.2,.9),squash=.05*ease_io((tl-.3)/.8)); folhas(img,cam,gt,6)
    rrect(img,cam,560,1395,625,1505,12,INK)
def cidade_noite(img,cam,gt,morro=True):
    """a cidade inteira acesa e o apagão que varre da direita pra esquerda; só a varanda fica."""
    f0=R.at(20,'faltou'); rr=random.Random(9)
    img[:]=grad_bg(hexc('#141a3c'),hexc('#343a68'))
    for k in range(46): a=.5+.5*math.sin(gt*1.5+k); circle(img,cam,(rr.uniform(-100,1180),rr.uniform(-100,800)),1.6+(2.8 if gt>R.at(20,'apagado') else 1.6)*a,CREAM)
    def lit(x,y): 
        t0=f0+.25+(1080-x)/1080*1.15+.12*math.sin(x*9+y); d=gt-t0
        return 1.0 if d<0 else (1.0 if (d<.22 and math.sin(d*70)>0) else 0.0)
    for row,(yb,sc,col) in enumerate(((1080,.8,'#262c56'),(1330,1.0,'#2f3668'),(1640,1.25,'#3a4278'))):
        n=8
        for k in range(n):
            w=170*sc; x=-60+k*w+30*row; h=(250+150*math.sin(k*1.9+row*2))*sc
            rect(img,cam,x,yb-h,x+w-8,yb+500,hexc(col),INK,5)
            for a in range(2):
                for b in range(int(h//(95*sc))):
                    wx,wy=x+(26+a*66)*sc,yb-h+(30+b*92)*sc; L=lit(wx,wy); rect(img,cam,wx,wy,wx+42*sc,wy+52*sc,lerpc(hexc('#1b2046'),hexc('#ffd98a'),L),INK,3)
                    if L and row==2: soft(img,cam,(wx+20*sc,wy+26*sc),60,GOLD,.18)
        if row<2:
            for k in range(12):
                x=-40+k*105; y=yb+30+26*math.sin(k*1.4); L=lit(x,y); circle(img,cam,(x,y+6*math.sin(gt*2+k)),9,lerpc(hexc('#2a2f50'),hexc(('#ff5a5a','#ffd84a','#5fe08a','#6fb0ff')[k%4]),L*(.6+.4*math.sin(gt*5+k*2))),INK,2)
    hx,hy=300,1010; soft(img,cam,(hx+75,hy-20),260+14*math.sin(gt*3),GOLD,.62); poly(img,cam,[(hx-60,hy-60),(hx+40,hy-140),(hx+140,hy-60)],hexc('#8a3f3a'),INK,5); rect(img,cam,hx-44,hy-60,hx+124,hy+70,hexc('#c98f6a'),INK,5); circle(img,cam,(hx+75,hy-20),16,hexc('#fff4c0'),INK,3)
    k=clamp((gt-f0-1.4)/.8); tint(img,.0)
def s_apagao(img,tl,D,gt):
    cam=drift(tl,D,46); cam.z=1.04; cidade_noite(img,cam,gt)
def s_menos(img,tl,D,gt):
    q=ease_io(tl/D); z=lerp(1.04,3.0,q); cam=Cam(z,lerp(-46,165,q),lerp(0,-50,q),375,990); cidade_noite(img,cam,gt)
def rua_escura(img,cam,t):
    img[:]=grad_bg(hexc('#10142e'),hexc('#2a3058')); rr=random.Random(4)
    for k in range(40): a=.5+.5*math.sin(t*1.6+k); circle(img,cam,(rr.uniform(-200,1280),rr.uniform(-100,800)),2+2.4*a,CREAM)
    for k in range(4):
        for sx in(-1,1): w=220-k*34; x=540+sx*(620-k*150); h=640-k*120; rect(img,cam,x-w/2,1240-h*.75,x+w/2,1300+(3-k)*24,hexc(('#222a52','#1d2448','#192040','#161c3a')[k]),INK,5)
    poly(img,cam,[(430,1230),(650,1230),(1500,2300),(-420,2300)],hexc('#3a3f60'),INK,6)
    for k in range(6):
        u=((k/6)+0)%1; y=1250+900*u**1.8; w=8+30*u; poly(img,cam,[(540-w/2,y),(540+w/2,y),(540+w*.7,y+20+70*u),(540-w*.7,y+20+70*u)],hexc('#8a8fae'))
def s_chegada(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); rua_escura(img,cam.layer(.6),gt); q=ease_io(tl/(D+.6)); s=lerp(.34,1.25,q); y=lerp(1262,1680,q)
    soft(img,cam,(540,1950),900,GOLD,.34+.03*math.sin(gt*3)); mochila(img,cam,540+44*s,y-120*s,tl,s)
    chibi(img,cam,540,y,s,tl,expr='worried',pose='walk',dir=0,**TIO); tint(img,.18*(1-q))
def s_pes(img,tl,D,gt):
    cam=drift(tl,D,170); img[:]=hexc('#2a3058'); rect(img,cam,-300,1300,1700,2300,hexc('#4a4f72'),INK,8); soft(img,cam,(1150,1150),1100,GOLD,.5)
    for k in range(9): line(img,cam,(-200+k*220,1300),(-420+k*220,2300),hexc('#3e4366'),7)
    for j in(0,1):
        ph=tl*6.2+j*math.pi; lift=max(0,math.cos(ph))*120; x=560+math.sin(ph)*250; y=1440+j*50-lift; roll=-.45*max(0,math.cos(ph))*1
        def som(L,sh): poly(L,sh(cam),ellipse_pts(x-90,1480+j*50,210-lift*.6,26),INK)
        alpha_draw(img,som,.35); limb(img,cam,(560+math.sin(ph)*90,520),(x-20,y-80),hexc('#5a6590'),170,11)
        poly(img,cam,ellipse_pts(x+36,y,150,70,roll),hexc('#5a3a26'),INK,10); poly(img,cam,ellipse_pts(x+36,y+44,156,20,roll),hexc('#2b2320'))
def s_abraco(img,tl,D,gt):
    pi,ap=R.at(25,'piscou'),R.at(25,'apagou'); on=1.0
    if gt>=pi: on=.35+.65*(math.sin((gt-pi)*42)>0)
    if gt>=ap: on=math.exp(-(gt-ap)*7)
    cam=push_in(tl,D,.13,540,1150); ceu(img,cam.layer(.4),gt); casa(img,cam,gt); lampada(img,cam,540,170,tl,on,1.5)
    h=R.at(25,'abraçou')-R.L[24]['start']; x1,l1,a1=mov.anda(tl,-60,425,h); x2,l2,a2=mov.anda(tl,900,655,h); b=tl-h; sq=.12*math.exp(-b*5)*math.cos(b*16) if b>0 else 0; sw=.045*math.sin(b*1.8) if b>0 else 0
    if b<.1: mochila(img,cam,x1-80,1560,tl,1.3)
    else: u,q=mov.queda(b-.1,150,.3); mochila(img,mov.corpo(cam,190,1700,u,q),190,1700,0,1.3); mov.poeira(img,cam,190,1700,b-.36,.8)
    chibi(img,cam,x2,1680,1.5,tl,expr='worried' if b<0 else 'happy',pose='walk' if a2 else 'hug',pose0='walk' if not a2 else 'idle',pose_t=max(0,b),lean=l2+sw,squash=sq,tears=.9*(b>.2),dir=-1,**dict(VO))
    chibi(img,cam,x1,1700,1.65,tl,expr='worried' if b<0 else 'cry',pose='walk' if a1 else 'hug',pose0='idle',pose_t=max(0,b),lean=l1+sw,squash=sq,**TIO)
    if gt>ap: k=.42*ease_io((gt-ap)/.5); tint(img,k,(30,38,84)); soft(img,cam,(860,330),420,hexc('#cfd8ff'),.35*k*2)
    if gt>R.at(25,'Depois'): coracoes(img,cam,540,1000,gt,5)
def s_esquenta(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,1300); quarto_luz(img,cam.layer(.4),gt,True,'#b07a5a'); cadeira(img,cam,540,1560,1.75); mesa(img,cam,1290); prato(img,cam,540,1345,1.75,tl+.25)
    for x in(170,910): l=.5+.5*math.sin(gt*11+x); rect(img,cam,x-16,1200,x+16,1300,CREAM,INK,5); soft(img,cam,(x,1160),170,GOLD,.4+.1*l); poly(img,cam,ellipse_pts(x+3*math.sin(gt*7),1168,13,30+5*l),hexc('#ffb13a'),INK,4)
def s_sentou(img,tl,D,gt):
    cam=push_in(tl,D,.07,540,1150); quarto_luz(img,cam.layer(.4),gt,True,'#b07a5a'); cadeira(img,cam,560,1620,1.8)
    t0=R.at(26,'sentou')-.25; u=gt-t0; up,sq=mov.queda(u,170,.12) if u>0 else (170,0)
    chibi(img,cam,210,1560,1.35,tl,expr='happy',pose='pray',look=(.7,0),**VO); pipo(img,cam,930,1600,1.3,tl,expr='happy' if u<.3 else 'laugh',pose='idle' if u<.3 else 'cheer',pose_t=max(0,u-.3))
    chibi(img,cam,560,1590,1.6,tl,expr='worried' if u<.3 else 'happy',pose='idle' if u<0 else 'sit',pose_t=max(0,u),up=up,squash=sq,sombra=False,**TIO); mesa(img,cam,1470); prato(img,cam,560,1530,1.3,9,False)
    dx,dy=mov.impacto(u-.28,8)
def s_dormiu(img,tl,D,gt):
    cam=push_in(tl,D,.08,480,1000); fnoite(img,cam.layer(.5),gt); br=14*math.sin(gt*1.7)
    rrect(img,cam,-60,760,150,1700,40,hexc('#8a5a32'),INK,10); rrect(img,cam,60,1080,480,1340,90,CREAM,INK,9)
    c=mov.CamF(cam,300,1250,0,0); R_=175; hx,hy=330,1110+br*.25
    circle(img,cam,(hx-70,hy-R_*.95),76,hexc('#c9c6c1'),INK,9); circle(img,cam,(hx,hy),R_,hexc('#d49a6a'),INK,10); poly(img,cam,ellipse_pts(hx,hy-50,R_*1.04,R_*.82,0,30,math.pi,2*math.pi),hexc('#c9c6c1'),INK,9)
    for sx in(-1,1): polyline(img,cam,[(hx+sx*66-34,hy+14),(hx+sx*66,hy+30),(hx+sx*66+34,hy+14)],INK,9)
    polyline(img,cam,[(hx-44,hy+86),(hx,hy+106),(hx+44,hy+86)],INK,9)
    poly(img,cam,[(120,1330),(330,1250-br),(560,1190-br*1.6),(800,1230-br),(1200,1300),(1200,2100),(120,2100)],hexc('#8a6fc0'),INK,10)
    for k in range(4): polyline(img,cam,[(260+k*230,1290-br*.8),(300+k*230,1560),(250+k*230,2000)],hexc('#7a5fb0'),9)
    for k in range(3): u=(tl*.42+k/3)%1; text(img,'z',*cam.p(560+150*u+20*math.sin(u*9),980-330*u),'black',int(60+70*u),CREAM,9,INK,alpha=math.sin(math.pi*u))
def s_ligar2(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,900); parque(img,cam.layer(.35),gt,True); tint(img,.3,(40,30,70)); a=.09*math.sin(tl*46)
    telefone(img,cam,540,900,1.0,a,'#4fbf6a',lambda im,c,Q:(text(im,'LIGA',*Q(0,-60),'black',150,CREAM,12,INK),circle(im,c,Q(0,220),90,CREAM,INK,8))); ondas(img,cam,540,900,tl)
def s_semjeito(img,tl,D,gt):
    cam=push_in(tl,D,.07,540,1200); parque(img,cam.layer(.5),gt,True); T1=.75; x1,l1,a1=mov.anda(tl,-80,415,T1); x2,l2,a2=mov.anda(tl,1160,665,T1); b=tl-T1-.55
    A=dict(skin='escura',hair='buzz',hair_col='preto',shirt='#f7a541',pants='#3a3f52',blink_seed=12); B=dict(skin='escura',hair='bald',hair_col='grisalho',shirt='#4f9b7a',pants='#5c4a3a',age=1.0,mustache=True,blink_seed=4)
    j=30*ease_io(b/.35); sq=.1*math.exp(-b*5)*math.cos(b*17) if b>0 else 0
    for ch,x,l,a,d in((B,x2-j,l2,a2,-1),(A,x1+j,l1,a1,1)): chibi(img,cam,x,1700,1.6,tl,expr='embarrassed' if b<.1 else 'happy',pose='walk' if a else('idle' if b<0 else 'hug'),pose_t=max(0,b) if not a else tl,lean=l+(.05*d if b>0 else 0),squash=sq,dir=d,look=(.6*d,0),**ch)
    if b>.2: coracoes(img,cam,540,1000,tl,6)
    etiqueta(img,'VOLTA',gt-R.at(28,'Volta'),250,'#d0577a',1.15)
def fim_regra(img,cam,t):
    casa(img,cam,t); lampada(img,cam,640,430,t,0)
    chibi(img,cam,950,1660,1.45,t,expr='happy',pose='wave',**TIO); chibi(img,cam,680,1650,1.4,t,expr='happy',pose='hug',look=(-.5,0),**VO)
def fim_fundo(img,cam,t):
    ceu(img,cam,t)
    for k,(x,y) in enumerate(((-120,1120),(90,1040),(300,1130),(20,1290))): soft(img,cam,(x,y),130,GOLD,.5+.12*math.sin(t*2+k)); circle(img,cam,(x,y),15,hexc('#fff4c0'),INK,3)
def s_fim(img,tl,D,gt): mov.abertura(img,tl,fim_fundo,fim_regra,inverso=True,D=D)

Q='quente'
SB=[
 [(0,Q,s_open,True)],[(0,Q,s_oito,False)],[(0,Q,s_chuva,False)],[(0,Q,s_apagar,False)],[(0,Q,s_vo,True)],
 [(0,Q,s_retrato,False),('Ele','sepia',s_partida,False)],
 [(0,'sepia',rosto(TIO0,'happy',fluz,True),True)],
 [(0,Q,s_p1,False),('No2',Q,s_p2,False),('No3','frio',s_jantar,False)],
 [(0,'frio',s_cadeira,False),('Ninguém','frio',s_ninguem,False)],
 [(0,Q,s_varre,False),('Vai',Q,rosto(VO,'happy',fluz,look=lambda t:(.9*math.sin(t*1.8),0)),True)],
 [(0,Q,rosto('pipo','happy',fluz,True),True),('quem',Q,s_msg,False)],
 [(0,Q,s_geladeira,False),('num',Q,s_papel,False)],
 [(0,Q,s_dedo,False),('Porque',Q,rosto('pipo','worried',fdia,True),True)],
 [(0,Q,rosto('pipo','neutral',fdia,True),True),('Ligava',Q,s_esc,False)],
 [(0,Q,s_liga,False),('E',Q,s_atende,False)],
 [(0,'frio',rosto(TIO,'worried',quartod,True),True),('Eu','frio',rosto(TIO,'sad',quartod,True,tears=.8,cy=880),True)],
 [(0,Q,rosto('pipo','happy',fluz,True),True)],
 [(0,'frio',s_mudo,False),('Só','frio',s_desligou,False)],
 [(0,'frio',s_degrau,False),('achando','frio',rosto('pipo','sad',fcasa,True,tears=.8),True)],
 [(0,'noite',s_apagao,False)],[(0,Q,s_menos,False)],
 [(0,'noite',s_chegada,False),('andando',Q,s_pes,False)],
 [(0,Q,rosto(TIO,'cry',fluz,True),True)],[(0,Q,rosto(VO,'happy',fluz,True,tears=.7),True)],
 [(0,Q,s_abraco,False)],
 [(0,Q,s_esquenta,False),('E',Q,s_sentou,False)],
 [(0,'noite',s_dormiu,False)],
 [(0,Q,rosto('pipo','neutral',lambda i,c,t:parque(i,c,t,True),True),True),('Então',Q,s_ligar2,False),('Volta',Q,s_semjeito,False)],
 [(0,Q,s_fim,True),(0,Q,loop_end,True)],
]
def build(): return R.build(SB,loop_end)
