"""Nesta Cidade 2512-18 — A última vez no colo."""
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','biblioteca'))
from lib_cena import *
R=Roteiro(HERE); Q='quente'
def pipo(img,cam,x,y,s,t,**k): return T.tito(img,cam,x,y,s,t,**k)
AZ='#3f6fb0'; PELE='#e5a77f'; LAR='#f08a3c'; PELEP='#f6cfae'
VIZ=dict(skin='escura',hair='buzz',hair_col='preto',shirt='#4f9b7a',pants='#5c4a3a',blink_seed=12)
KID=dict(skin='escura',hair='pigtails',hair_col='preto',kid=True,dress=True,shirt='#f3c64b',blink_seed=5)
def num(img,cam,x,y,txt,s=1.0,t=0,a=1.0,col='#fff0a8'):
    """o número brilhando na pele."""
    soft(img,cam,(x,y),110*s,GOLD,.45*a*(.85+.15*math.sin(t*5)))
    r=text_rgba(str(txt),'black',72,hexc(col),10,INK,2000); blit_rgba(img,r,*cam.p(x,y),s*cam.z)
def tag(img,cam,a,n,t,s=.8,lado=1):
    """número no antebraço do boneco a (dict devolvido pelo chibi)."""
    hx,hy=a['hands'][lado]; cx,cy=a['chest']; num(img,cam,lerp(hx,cx,.25),lerp(hy,cy,.25)-8,n,s,t)
def colo(img,cam,x,y,s,t,pai=PAI,exp='happy',filho=None,fexp='happy',n=None,anda=True,lean=0.0,fs=.62,flook=(0,0),d=1,talk=False,tears=0):
    """pai andando com o filho no colo: o filho vai no ritmo do passo, com atraso, e os braços seguram por cima."""
    a=chibi(img,cam,x,y,s,t,expr=exp,pose='walk' if anda else 'idle',lean=lean,dir=d,talk=talk,tears=tears,**pai)
    b=(8*abs(math.sin(t*6.5-.5))*s if anda else 3*math.sin(t*2)); px,py=x+100*s,y-192*s-b; w=.05*math.sin(t*6.5-.9) if anda else .02*math.sin(t*1.6)
    if filho: chibi(img,cam,px,py+66*s,s*fs*1.05,t,expr=fexp,pose='sit',lean=w,sombra=False,look=flook,**filho)
    else: pipo(img,cam,px,py+66*s,s*fs,t,expr=fexp,pose='sit',lean=w,sombra=False,look=flook)
    sh=hexc(pai['shirt']); pe=hexc({'escura':'#8a5235'}.get(pai['skin'],PELE)); y1=py-14*s
    limb(img,cam,(x-54*s,y-262*s-b*.4),(x-30*s,y1+30*s),sh,30*s,6.5*s); limb(img,cam,(x-30*s,y1+30*s),(px+44*s,y1+34*s),sh,28*s,6.5*s); circle(img,cam,(px+52*s,y1+34*s),19*s,pe,INK,6.5*s)
    if n is not None: num(img,cam,x+10*s,y1+32*s,n,.62*s,t)
    return a
def braco(img,cam,y=960,inclina=0.0,manga=0.0,cor=PELE,mg=AZ,dx=0):
    """macro do antebraço. manga 0..1 = o quanto a manga cobre."""
    c=mov.CamF(cam,-200,y,0,inclina)
    limb(img,cam,(-300,y+60),(760+dx,y),hexc(cor),330,13); circle(img,cam,(870+dx,y-4),190,hexc(cor),INK,13)
    for k in range(4): limb(img,cam,(930+dx,y-110+k*72),(1130+dx,y-120+k*78),hexc(cor),66,11)
    limb(img,cam,(860+dx,y-130),(960+dx,y-270),hexc(cor),70,11); circle(img,cam,(872+dx,y-4),172,hexc(cor))
    line(img,cam,(-300,y-96),(700+dx,y-150),lerpc(hexc(cor),CREAM,.35),26)
    x=lerp(60,690,manga); limb(img,cam,(-400,y+66),(x,y+8),hexc(mg),400,13); rrect(img,cam,x-36,y-222,x+70,y+230,34,lerpc(hexc(mg),INK,.18),INK,12)
def pq(i,c,t): parque(i,c,t)
def pt(i,c,t): parque(i,c,t,True)
def qd(i,c,t): quarto_luz(i,c,t,False,'#e0b98a')
def qn(i,c,t): quarto_luz(i,c,t,True,'#5f6fa5')
def coz(i,c,t): SETS['cozinha'](i,c,t,'dia',4)
def esc(cam,c1,c2,img,t): fx.sunburst(img,t*.5,c1,c2)

# 1 abertura
def regra(img,cam,t):
    x=760+16*math.sin(t*.8); colo(img,cam,x,1660,1.5,t,anda=True,n=312 if t<2.6 else 311,filho=KID,pai=VIZ,fexp='laugh',fs=.72)
def s_open(img,tl,D,gt): mov.abertura(img,tl,pq,regra,fala=R.at(1,'cidade',fim=True))
def loop_end(img,tl,D,gt): s_open(img,0,D,0)
def s_cta(*a): pass
# 2
def s_bebe(img,tl,D,gt):
    cam=push_in(tl,D,.08,540,1100); quarto_luz(img,cam.layer(.4),gt,False,'#a9cfe0'); feixe(img,cam,gt)
    w=.05*math.sin(tl*2.2); a=chibi(img,cam,540,1700,1.95,tl,expr='happy',pose='hold',lean=w,look=(.1,.9),tears=.5,**PAI)
    c=mov.CamF(cam,540,1330,0,w*1.6); poly(img,c,ellipse_pts(550,1255,190,96,-.12),hexc('#fbf6e6'),INK,11); circle(img,c,(690,1205),78,hexc(PELEP),INK,10)
    for sx in(-1,1): polyline(img,c,[(690+sx*30-15,1202),(690+sx*30,1212),(690+sx*30+15,1202)],INK,7)
    polyline(img,c,[(676,1236),(690,1244),(704,1236)],INK,6); polyline(img,c,[(690,1130),(684,1092),(712,1084),(714,1108)],hexc('#5a3a26'),13)
    limb(img,c,(330,1300),(610,1330),hexc(AZ),58,11); circle(img,c,(640,1328),36,hexc(PELE),INK,10)
    k=ease_out(tl/1.9); up,sq=mov.queda(tl-.25,500,.35); 
    if up<480: cc=mov.corpo(cam,540,620,up,sq); soft(img,cam,(540,540),330,GOLD,.5); text(img,f'{int(6000*k):,}'.replace(',','.'),*cc.p(540,540),'black',190,hexc('#fff0a8'),18,INK)
# 3
def s_chora(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); quarto_luz(img,cam.layer(.4),gt,False,'#e0b98a'); colo(img,cam,480,1690,1.75,tl,exp='worried',fexp='cry',anda=False,n='5.214',lean=.05*math.sin(tl*6))
def s_dorme(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); qn(img,cam.layer(.4),gt); colo(img,cam,480,1690,1.75,tl,exp='happy',fexp='sleep',anda=False,n='4.870',lean=.05*math.sin(tl*2.4))
def s_pula(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); parque(img,cam.layer(.5),gt); t0=.30; fly=.52; u=tl-t0
    if u<fly:
        chibi(img,cam,380,1690,1.75,tl,expr='laugh',pose='hug',pose_t=tl,**PAI)
        if u<0: _,q=mov.salto(tl-t0+.14,10); pipo(img,cam,800,1690,1.05,tl,expr='laugh',pose='arms_up',squash=max(0,q))
        else: x,y,a=mov.arremesso(u,(800,1690),(556,1410),fly); pipo(img,cam,x,y,1.05,tl,expr='laugh',pose='arms_up',sombra=False,squash=-.12,lean=-.25)
    else: b=u-fly; colo(img,cam,380,1690,1.75,b,exp='laugh',fexp='laugh',anda=False,n='4.306',lean=-.16*math.exp(-b*5)*math.cos(b*13))
# 4
def _passeio(setf,n,fe,extra=None,frente=None):
    def f(img,tl,D,gt):
        cam=push_in(tl,D,.04,540,1200); setf(img,mov.Cam(1.06,60-150*tl/max(D,1)*1.0,0,540,1200),gt)
        if extra: extra(img,cam,tl)
        colo(img,cam,470,1690,1.75,tl+.3,fexp=fe,n=n)
        if frente: frente(img,cam,tl)
    return named(f,'s_passeio')
def _chuva(img,cam,t):
    rr=random.Random(3)
    for k in range(80): v=2500; x=rr.uniform(-60,1140); y=(rr.uniform(0,1900)+v*t)%1950-60; line(img,cam,(x-y*.05,y),(x-y*.05-3,y+60),hexc('#c8dcf6'),4)
def _guarda(img,cam,t):
    w=.05*math.sin(t*6.5-.8); c=mov.CamF(cam,590,1330,0,-w); line(img,c,(610,1330),(610,560),INK,22); line(img,c,(610,1330),(610,560),hexc('#e9d9b8'),10)
    top=ellipse_pts(570,770,400,290,0,30,math.pi,2*math.pi); poly(img,c,top,hexc('#d9423a'),INK,11)
    for k in(-1,0,1): polyline(img,c,[(570+k*133+a*133/2,770-60*math.cos(a*math.pi/2)) for a in(-1,-.5,0,.5,1)],INK,8)
def _chuvab(i,c,t): parque(i,c,t); tint(i,.42,(70,86,120))
s_merc=_passeio(lambda i,c,t:SETS['supermercado'](i,c,t,'dia',2),'3.518','happy')
s_chuv=_passeio(_chuvab,'2.044','laugh',_guarda,_chuva)
s_portao=_passeio(lambda i,c,t:SETS['rua'](i,c,t,'tarde',3),'987','starstruck')
# 5
def s_cai(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,960); esc(cam,'#3f6fb0','#7fa8dc',img,tl); braco(img,cam,dx=0,manga=.06)
    N=['987','741','512','308','154','63','20']; p=.27; k=min(int(tl/p),len(N)-1); u=tl-k*p
    for j in range(max(0,k-4),k):      # cada número velho solta do braço e despenca
        v=tl-(j+1)*p; y=940-260*v+.5*mov.G*.62*v*v; x=430+(160 if j%2 else -150)*v
        if y<2100: r=text_rgba(N[j],'black',150,hexc('#cfd6e6'),14,INK,2000); blit_rgba(img,r,x,y,1.0,1.0,(3 if j%2 else -3)*v)
    q=mov.mola(u+.03,4.2,.4); num(img,cam,430,945,N[k],2.2*max(.05,q),tl)
def s_nemolha(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); parque(img,cam.layer(.5),gt); u,q=mov.salto(tl%0.9-.1,60); colo(img,cam,470,1690-u,1.75,tl,exp='laugh',fexp='laugh',n='12',lean=.08*math.sin(tl*7))
# 6
def s_cresci(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); quarto_luz(img,cam.layer(.4),gt,False,'#e0b98a'); g=mov.mola(tl-.3,1.5,.38); s=lerp(.85,1.62,g)
    rect(img,cam,770,700,850,1660,hexc('#fbf3e2'),INK,8)
    for k in range(9): line(img,cam,(770,1640-k*110),(770+(56 if k%2==0 else 34),1640-k*110),INK,7)
    pipo(img,cam,500,1690,s,tl,expr='happy',pose='idle',squash=-.10*math.sin(min(1,max(0,tl-.3)/.5)*math.pi)); h=1690-470*s; line(img,cam,(500,h),(850,h),RED,9)
# 7
def s_escola(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,1200); SETS['escola_portao'](img,cam.layer(.5),gt,'dia',11)
    for j,(x,h,c) in enumerate(((90,'curly','#e9785f'),(905,'pony','#5fb36b'),(1010,'cap','#8a6fd1'))): u,_=mov.salto((gt+j*.37)%1.1,34); chibi(img,cam,x,1560,1.0,gt+j,expr='laugh',pose='point',kid=True,hair=h,shirt=c,up=u,dir=1,blink_seed=j+2)
    colo(img,cam,430,1700,1.75,tl,fexp='embarrassed',anda=False,n='2',fs=.8,flook=(.8*math.sin(tl*5),0))
# 9
def s_desce(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); SETS['escola_portao'](img,cam.layer(.5),gt,'dia',11); u=tl-.35; up,sq=mov.queda(u,150,.14) if u>0 else(150,0)
    chibi(img,cam,360,1700,1.75,tl,expr='sad',pose='hold' if u<.25 else 'idle',pose0='idle' if u<.25 else 'hold',pose_t=max(0,u-.25) if u>=.25 else tl+.5,look=(.7,.4),lean=.07*(1-ease_io(u/.4)),**PAI)
    pipo(img,cam,lerp(560,740,ease_io(u/.5)),1700,1.35,tl,expr='embarrassed',up=up,squash=sq,look=(-.4,0)); mov.poeira(img,cam,740,1700,u-.27)
def s_manga(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,960); esc(cam,'#5a6070','#8a93a6',img,tl); q=ease_io((gt-R.at(9,'puxou'))/.5); r=mov.mola(gt-R.at(9,'puxou')-.42,4,.35) if q>=1 else 0
    braco(img,cam,manga=lerp(.02,1.0,q)+.05*(r-1 if r else 0)*(q>=1),dx=-10*math.sin(min(1,q)*math.pi)) ; 
    if q<.6: num(img,cam,430,945,'1',2.4,tl)
    # número por baixo da manga: redesenha a manga em cima
    x=lerp(60,690,lerp(.02,1.0,q)); 
    if q>.2: limb(img,cam,(-400,1026),(x,968),hexc(AZ),400,13); rrect(img,cam,x-36,738,x+70,1190,34,lerpc(hexc(AZ),INK,.18),INK,12)
    if q>.05: hx=x+30; limb(img,cam,(hx+260,2050),(hx+40,1230),hexc(PELE),150,12); circle(img,cam,(hx+20,1180),105,hexc(PELE),INK,12)
# 10
def s_espia(img,tl,D,gt):
    cam=push_in(tl,D,.10,640,1200); quarto_luz(img,cam.layer(.4),gt,True,'#4f5f95'); br=8*math.sin(gt*1.7)
    rrect(img,cam,330,1180,1150,1600,60,hexc('#c9573a'),INK,11); rrect(img,cam,300,1330,1170,1640,50,hexc('#d96a4a'),INK,11)
    chibi(img,cam,800,1560,1.55,gt,expr='sleep',pose='sit',lean=.12+br*.001,sombra=False,**PAI); num(img,cam,905,1400,'?',.9,gt)
    rect(img,cam,-200,-200,250,2300,hexc('#2b2540'),INK,10); x=lerp(60,250,mov.mola(tl-.2,1.6,.55)); pipo(img,cam,x,1720,1.5,tl,expr='worried',lean=.16*mov.mola(tl-.2,1.6,.55),look=(.9,0))
def s_um(img,tl,D,gt):
    cam=push_in(tl,D,.12,430,945); esc(cam,'#1e2650','#2f3a70',img,tl); braco(img,cam,manga=.02); q=mov.mola(gt-R.at(10,'um') if gt<R.at(11,'ninguém') else tl+.3,3,.35); num(img,cam,430,945,'1',max(.05,3.2*q)*(1+.05*math.sin(tl*5)),tl)
# 11
def s_zero(img,tl,D,gt):
    cam=push_in(tl,D,.10,540,900); esc(cam,'#1a1a30','#2f2f50',img,tl); up,sq=mov.queda(tl,1100,.45); a=.5*math.exp(-tl*1.6)*math.sin(tl*9); c=mov.CamF(cam,540,1250,sq,a,up)
    poly(img,c,ellipse_pts(540,930,250,320),hexc('#e9e0c8'),INK,16); poly(img,c,ellipse_pts(540,930,120,190),hexc('#2a2a48'),INK,14); mov.poeira(img,cam,540,1260,tl-.72,2,col=(120,120,160))
    for k in range(3): w=gt*1.1+k*2.1; text(img,'?',540+400*math.cos(w),880+330*math.sin(w),'black',130,YEL,14,INK,rot=.3*math.sin(gt*3+k))
# 13
def s_parou(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); parque(img,cam.layer(.5),gt); q=mov.mola(tl-.5,2,.5)
    pipo(img,cam,790,1700,1.4,tl,expr='happy',pose='arms_up',look=(-.7,-.3)); a=chibi(img,cam,350-30*q,1700,1.75,tl,expr='sad',pose='idle',lean=-.10*q,look=(.7,.2),**PAI); hx,hy=a['hands'][1]; num(img,cam,hx-10,hy-46,'1',.9,tl)
def s_tropeca(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1300); parque(img,cam.layer(.5),gt); poly(img,cam,ellipse_pts(440,1705,46,28),hexc('#8a8f9a'),INK,7)
    m=R.at(13,'mão')-R.L[12]['start']-(R.at(13,'Eu')-.08-R.L[12]['start'])
    if tl<.35: x=lerp(180,440,tl/.35); pipo(img,cam,x,1700,1.4,tl,expr='happy',pose='run')
    else:
        u=tl-.35; T1=.42; up=max(0,480*u-.5*2600*u*u) if u<T1 else 0; r=ease_io((u-.85)/.45); ln=lerp(1.15*ease_out(u/T1)+(.12*math.exp(-(u-T1)*7)*math.cos((u-T1)*18) if u>T1 else 0),0,r); sq=mov._amassa(u-T1,1500)
        x=440+110*ease_out(u/T1); pipo(img,cam,x-150*(1-r)*0,1700-26*(1-r)*(u>T1),1.4,tl,expr='shock' if u<T1 else('worried' if r<.5 else 'happy'),pose='arms_up' if u<.8 else 'point',pose_t=u if u<.8 else u-.8,lean=ln,squash=sq,up=up,excl=u<T1); mov.poeira(img,cam,x+190,1705,u-T1,1.2)
    x2,l2,a2=mov.anda(tl-.55,-200,215,.55); chibi(img,cam,x2,1700,1.75,tl,expr='worried' if tl<1.3 else 'happy',pose='run' if a2 else 'point',pose_t=tl-1.1 if not a2 else tl,lean=l2,look=(.7,.3),**PAI)
def s_devagar(img,tl,D,gt):
    c=Cam(1.05,0,0,540,1200); parque(img,Cam(1.05,70-60*tl,0,540,1200),gt,True); folhas(img,c,gt,5)
    chibi(img,c,390,1700,1.75,tl*.62,expr='happy',pose='walk',look=(.6,.2),**PAI); pipo(img,c,760,1700,1.4,tl*.62+.2,expr='sleep' if (tl%1.6)<.12 else 'worried',pose='walk',lean=.05)
# 15
def s_guarda(img,tl,D,gt):
    cam=push_in(tl,D,.10,540,1150); pt(img,cam.layer(.5),gt); tint(img,.3,(40,30,60)); a=chibi(img,cam,540,1760,2.1,tl,expr='happy',pose='pray',look=(0,.8),**PAI); y=1290+10*math.sin(tl*3); num(img,cam,540,y,'1',1.7,tl)
    for k in range(9): w=tl*1.4+k*.7; circle(img,cam,(540+190*math.cos(w),y+110*math.sin(w*1.2)),6,hexc('#ffe9a0'))
# 16
def _da(i,c,t): u,q=mov.salto(t%1.15-.2,70); colo(i,c,250,1420-u,.92,t,anda=False,fexp='laugh',exp='laugh',n='1',lean=.05*math.sin(t*5))
def _db(i,c,t):
    a=.05*math.sin(t*2.4); cc=mov.CamF(c,810,1330,0,a); rrect(i,cc,680,1030,940,1330,40,hexc('#cfe6f2'),INK,10); rect(i,cc,700,985,920,1035,hexc('#c9a24a'),INK,9); num(i,cc,810+12*math.sin(t*1.7),1180+14*math.sin(t*2.6),'1',1.5,t)
s_esc=escolha('USO','GUARDO',lambda:[R.at(16,'Usava'),R.at(16,'uso')],lambda:[R.at(16,'guardava'),R.at(16,'guardo')],_da,_db)
# 17
def s_carro(img,tl,D,gt):
    img[:]=grad_bg(hexc('#141a3c'),hexc('#3a4078')); cam=ID; rr=random.Random(5)
    for k in range(40): circle(img,cam,(rr.uniform(0,1080),rr.uniform(0,900)),2+1.5*math.sin(gt*2+k)**2,CREAM)
    circle(img,cam,(840-tl*8,360),90,hexc('#f7ecc8'))
    for k in range(9): x=(k*230-tl*130)%2070-300; h=250+110*math.sin(k*2.2); rect(img,cam,x,1330-h,x+200,1500,hexc('#232a55'))
    for k in range(4): x=(k*560-tl*900)%2240-300; line(img,cam,(x,1500),(x,760),INK,18); line(img,cam,(x,770),(x+110,770),INK,16); soft(img,cam,(x+110,800),210,GOLD,.5); circle(img,cam,(x+110,790),24,hexc('#fff4c0'))
    rect(img,cam,-20,1470,1100,2000,hexc('#3a3f60'),INK,8)
    for k in range(6): x=(k*300-tl*1300)%1800-300; rect(img,cam,x,1690,x+160,1716,hexc('#c9cce0'))
    b=9*math.sin(tl*9)*math.exp(-((tl%1.1))*3)+3*math.sin(tl*23); r=.012*math.sin(tl*9)
    c=mov.CamF(cam,540,1600,0,0,-b); soft(img,cam,(1080,1500),420,hexc('#fff0b0'),.45)
    poly(img,c,[(330,1290),(430,1090),(760,1090),(880,1290)],hexc('#bcd6e6'),INK,12); rrect(img,c,170,1280,970,1540,70,hexc('#d9423a'),INK,13); line(img,c,(610,1095),(610,1530),INK,9); rrect(img,c,905,1360,965,1420,20,hexc('#fff4c0'),INK,7)
    circle(img,c,(500,1215),60,hexc(PELEP),INK,8); poly(img,c,ellipse_pts(500,1200,64,56,0,20,math.pi,2*math.pi),hexc('#5a3a26'),INK,7); circle(img,c,(715,1205),64,hexc(PELE),INK,8); poly(img,c,ellipse_pts(715,1190,68,58,0,20,math.pi,2*math.pi),hexc('#5a3a26'),INK,7)
    for x in(340,800):
        circle(img,cam,(x,1550),94,hexc('#2b2320'),INK,8); circle(img,cam,(x,1550),46,hexc('#c9cce0'),INK,7)
        for k in range(4): w=tl*15+k*math.pi/2; line(img,cam,(x,1550),(x+44*math.cos(w),1550+44*math.sin(w)),INK,7)
def bancocarro(i,c,t):
    i[:]=hexc('#3a3040'); rrect(i,c,-100,240,1180,820,60,hexc('#1a2146'),INK,14)
    for k in range(3): x=(k*640-t*900)%1920-300; soft(i,c,(x,480),240,GOLD,.6)
    rrect(i,c,40,560,1040,2300,120,hexc('#5a4a5a'),INK,12)
# 19
def s_abre(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,1200); qf=ease_io((tl-.15)/.5); ceu2(img,cam,gt)
    rrect(img,cam,-260,820,820,1640,90,hexc('#d9423a'),INK,14); rrect(img,cam,-60,900,560,1220,40,hexc('#2a2f50'),INK,12)
    rrect(img,cam,150,1000,560,1590,40,hexc('#5a4a5a'),INK,10); pipo(img,cam,330,1590,1.3,tl,expr='sleep',pose='sit',lean=.10+.01*math.sin(tl*2),sombra=False)
    w=lerp(420,70,qf); poly(img,cam,[(150,1220),(150+w,1220+40*qf),(150+w,1600+50*qf),(150,1600)],hexc('#c9372f'),INK,12)
    chibi(img,cam,840,1720,1.85,tl,expr='happy' if tl<.8 else 'worried',pose='point' if tl<.8 else 'hold',pose0='idle' if tl<.8 else 'point',pose_t=tl if tl<.8 else tl-.8,look=(-.8,.2),dir=-1,**PAI)
def ceu2(img,cam,t):
    quarto=0; img[:]=grad_bg(hexc('#141a3c'),hexc('#3a4078')); rr=random.Random(5)
    for k in range(40): a=.5+.5*math.sin(t*1.8+k); circle(img,cam,(rr.uniform(-60,1140),rr.uniform(-50,900)),1.6+2*a,CREAM)
    circle(img,cam,(200,360),84,hexc('#f7ecc8')); rect(img,cam,-200,1500,1300,2300,hexc('#4a4f72'),INK,8)
def s_olha1(img,tl,D,gt): 
    cam=push_in(tl,D,.10,430,945); ceu2(img,cam.layer(.4),gt); fx.blur(img,8); braco(img,cam,manga=.02+.01*math.sin(tl*2)); num(img,cam,430,945,'1',3*(1+.06*math.sin(tl*6)),tl)
# 20
def s_ergue(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,1200); ceu2(img,cam.layer(.4),gt); p=.55; q=mov.mola(tl-p,1.5,.42); tr=.012*math.sin(tl*42)*math.exp(-((tl-p-.25)*3)**2); sq=.20*ease_io(tl/p)*(1-min(1,q))
    y=1700; s=1.85; x=500
    a=chibi(img,cam,x,y,s,tl,expr='determined' if tl<p+.6 else 'happy',pose='hold',squash=sq,lean=tr-.05*min(1,q),talk=True,look=(.4,.4),**PAI)
    px,py=x+104*s,lerp(y-8,y-128*s,q)-3*math.sin(tl*2); pipo(img,cam,px+40*(1-min(1,q)),py,s*.78,tl,expr='sleep',pose='sit',lean=.12+tr,sombra=False)
    limb(img,cam,(x-54*s,y-262*s*(1-sq)),(x-30*s,py-50*s),hexc(AZ),30*s,6.5*s); limb(img,cam,(x-30*s,py-50*s),(px+44*s,py-46*s),hexc(AZ),28*s,6.5*s); circle(img,cam,(px+52*s,py-46*s),19*s,hexc(PELE),INK,6.5*s); num(img,cam,x+14*s,py-48*s,'1',1.15,tl)
# 21
def s_corredor(img,tl,D,gt):
    q=tl/D; cam=Cam(1.0+.06*q,0,0,540,1200); b=Cam(1.05,120-240*q,0,540,1200); rect(img,b,-500,-100,1700,2100,hexc('#7a6a9a'))
    for k in range(16): rect(img,b,-460+k*140,-100,-410+k*140,1450,hexc('#84749f'))
    for k,x in enumerate((-260,240,760,1260)): moldurinha(img,b,x,760+40*(k%2),k,gt)
    rect(img,b,-500,1450,1700,1500,CREAM,INK,6); rect(img,b,-500,1500,1700,2300,hexc('#9a6a48'),INK,8); soft(img,ID,(1080,1050),760,GOLD,.42)
    colo(img,cam,470,1700,1.85,tl*.55,exp='happy',fexp='sleep',n='1',fs=.78,tears=.5)
def moldurinha(img,c,x,y,k,t): 
    a=.02*math.sin(t*1.1+k); cc=mov.CamF(c,x,y-150,0,a); rrect(img,cc,x-110,y-140,x+110,y+140,8,hexc('#c9a24a'),INK,9); rect(img,cc,x-84,y-114,x+84,y+114,hexc(('#bfe0d8','#f6d9b0','#cfd8f6','#f3c6cf')[k])); circle(img,cc,(x-26,y-6),40,hexc(PELE),INK,6); circle(img,cc,(x+34,y+26),30,hexc(PELEP),INK,6)
# 22
def s_passos(img,tl,D,gt):
    cam=Cam(1.03,60-120*tl/D,-140,540,1200); rect(img,cam,-300,-100,1500,1330,hexc('#7a6a9a')); rect(img,cam,-300,1290,1500,1340,CREAM,INK,6); rect(img,cam,-300,1340,1500,2300,hexc('#9a6a48'),INK,8); soft(img,ID,(1050,1100),800,GOLD,.4)
    for k in range(8): line(img,cam,(-260+k*220,1340),(-420+k*220,2300),hexc('#8a5c3c'),7)
    for j in(0,1):
        ph=tl*4.2+j*math.pi; lift=max(0,math.cos(ph))*90; x=540+math.sin(ph)*200; y=1450+j*46-lift
        alpha_draw(img,lambda L,sh:poly(L,sh(cam),ellipse_pts(x+30,1490+j*46,190-lift*.5,24),INK),.3); limb(img,cam,(540+math.sin(ph)*40,-100),(x-16,y-74),hexc('#4a5068'),165,11); poly(img,cam,ellipse_pts(x+34,y,146,66,-.35*max(0,math.cos(ph))),hexc('#2b2320'),INK,10)
    v=R.at(22,'vinte'); n=19 if gt<v-.3 else 20 if gt<v else 21 if gt<R.at(22,'dois')-.02 else 22; ts={19:tl,20:gt-v+.3,21:gt-v,22:gt-R.at(22,'dois')+.02}[n]; q=mov.mola(ts+.02,3.4,.38); r=text_rgba(str(n),'black',230,hexc('#fff0a8'),20,INK,2000); blit_rgba(img,r,540,560,max(.05,q))
# 23
def s_zero2(img,tl,D,gt):
    cam=push_in(tl,D,.08,430,945); coz(img,cam.layer(.4),gt); fx.blur(img,9); braco(img,cam,manga=.03); z=R.at(23,'zero')-.05
    if gt<z: num(img,cam,430,945,'1',3,tl,a=clamp((z-gt)*3))
    v=gt-z
    if v>=0:
        y=945-200*v+.5*mov.G*.5*v*v
        if y<2100: r=text_rgba('1','black',216,hexc('#cfd6e6'),16,INK,2000); blit_rgba(img,r,430+140*v,y,1,1,2.4*v)
        q=mov.mola(v,3,.4); r=text_rgba('0','black',230,hexc('#9aa0b4'),18,INK,2000); blit_rgba(img,r,*cam.p(430,945),max(.05,q)*cam.z)
def s_cozinha(img,tl,D,gt):
    cam=push_in(tl,D,.09,540,1100); quarto_luz(img,cam.layer(.4),gt,False,'#d8c09a'); feixe(img,cam,gt); a=chibi(img,cam,540,1690,1.95,tl,expr='sad',pose='hold',look=(.35,.9),lean=.03+.01*math.sin(tl*1.7),**PAI); mesa(img,cam,1420)
    rrect(img,cam,760,1330,880,1440,18,hexc('#d0577a'),INK,9); vapor(img,cam,820,1310,gt,.55); r=text_rgba('0','black',84,hexc('#b4bacb'),10,INK,2000); hx,hy=a['hands'][1]; blit_rgba(img,r,hx-34,hy-34,1)
# 24
def s_abraca(img,tl,D,gt):
    cam=push_in(tl,D,.08,540,1150); quarto_luz(img,cam.layer(.4),gt,False,'#d8c09a'); feixe(img,cam,gt); h=.62; x,l,an=mov.anda(tl,1200,680,h); b=tl-h; sq=.11*math.exp(-b*5)*math.cos(b*16) if b>0 else 0
    chibi(img,cam,440,1700,1.85,tl,expr='shock' if b<.35 else 'happy',pose='idle' if b<.15 else 'hug',pose_t=max(0,b-.15),lean=-.12*math.exp(-b*4)*math.cos(b*11) if b>0 else 0,squash=sq,look=(.5,.4),**PAI)
    pipo(img,cam,x-60*(b>0)*ease_io(b/.2),1710,1.42,tl,expr='determined' if b<0 else 'happy',pose='run' if an else 'hug',pose_t=max(0,b),lean=l,dir=-1,squash=sq)
def esforco(img,tl,gt):
    for k in range(3): u=(tl*1.3+k/3)%1; x=540+(-1)**k*(330+90*u); y=620-150*u+300*u*u; poly(img,ID,ellipse_pts(x,y,14,22),hexc('#8fd0f5'),INK,5)
# 25
def s_pesinho(img,tl,D,gt):
    cam=push_in(tl,D,.10,540,1350); cam.oy=-190; coz(img,Cam(1.7,0,-430,540,1200),gt); fx.blur(img,6); rect(img,cam,-100,1500,1200,2300,hexc('#c79a6a'),INK,10)
    t0=R.at(25,'saíram')-.2; v=gt-t0; L=70*mov.mola(v,1.3,.5) if v>0 else 0; L+=5*math.sin(tl*34)*(v>0); 
    for j,x in((0,330),(1,640)):
        l=L+(6*math.sin(tl*29+j*2) if v>0 else 0); 
        def som(M,sh): poly(M,sh(cam),ellipse_pts(x+30,1560,190-l*.7,30),INK)
        alpha_draw(img,som,.42-.002*l); limb(img,cam,(x,-300),(x,1440-l),hexc('#4a5068'),190,13); poly(img,cam,ellipse_pts(x+44,1500-l,176,78,.10*(l/70)),hexc('#2b2320'),INK,12)
    if gt>R.at(25,'dedinho')-.3: q=mov.mola(gt-R.at(25,'dedinho')+.3,3,.4); line(img,cam,(930,1560),(930,1560-70*q-1),RED,12); line(img,cam,(895,1560),(965,1560),RED,12); line(img,cam,(895,1560-70*q),(965,1560-70*q),RED,12); etiqueta(img,'SÓ UM DEDINHO',gt-R.at(25,'dedinho')+.3,300,'#c9573a')
def s_nasce(img,tl,D,gt):
    cam=push_in(tl,D,.10,430,945); esc(cam,'#e3a33a','#f7d26a',img,tl); braco(img,cam,cor=PELEP,mg=LAR,manga=.04); v=gt-R.at(25,'nasceu')
    if v<0: soft(img,cam,(430,945),260*clamp(1+v/.7),hexc('#fff4c0'),.8*clamp(1+v/.7))
    else:
        soft(img,cam,(430,945),420,GOLD,.6); num(img,cam,430,945,'6.000',max(.05,mov.mola(v,2.4,.32))*2.1,tl)
        for k in range(16):
            w=k*.39+.2; d=v; x=430+math.cos(w)*900*d*(1-.3*d); y=945+math.sin(w)*700*d+.5*1500*d*d
            if d<1.3: circle(img,cam,(x,y),16*(1-d/1.3)+1,hexc(('#fff0a8','#f08a3c','#d0577a')[k%3]),INK,3)
# 27
def s_pede(img,tl,D,gt):
    cam=push_in(tl,D,.05,540,1200); parque(img,cam.layer(.5),gt,True); g=gt-R.at(27,'dá')+.12
    if g<0: u,q=mov.salto(tl%.62,46); chibi(img,cam,380,1700,1.8,tl,expr='happy',pose='idle',look=(.6,.5),**MAE); chibi(img,cam,750,1700,1.05,tl,expr='happy',pose='arms_up',up=u,squash=q,**dict(KID,skin='media',hair_col='castanho'))
    else: L=mov.mola(g,1.7,.4); colo(img,cam,380,1700,1.8,tl,pai=MAE,exp='laugh',filho=dict(KID,skin='media',hair_col='castanho'),fexp='laugh',anda=False,fs=.72,lean=-.10*(L-1)+.04*math.sin(g*4)); coracoes(img,cam,560,1000,g,5)
def s_aceita(img,tl,D,gt):
    cam=push_in(tl,D,.06,540,1200); parque(img,cam.layer(.5),gt,True); g=gt-R.at(27,'aceita')+.15; q=mov.mola(g,1.6,.45) if g>0 else 0; J=dict(skin='parda',hair='curly',hair_col='preto',shirt='#f7a541',pants='#3a3f52',blink_seed=9)
    chibi(img,cam,350,1700,1.75,tl,expr='happy',pose='point' if g<0 else 'hug',pose_t=tl if g<0 else g,look=(.6,0),lean=.04*q,**J); u=26*q; chibi(img,cam,lerp(790,600,min(1.1,q)),1700,1.6,tl,expr='worried' if g<0 else 'laugh',pose='idle' if g<0 else 'arms_up',pose_t=max(0,g),up=u,lean=.05*math.sin(tl*3),look=(-.6,0),**VO)
    if g>.2: coracoes(img,cam,540,980,g,5)
# 28
def fim_regra(img,cam,t):
    b=6*math.sin(t*2); a=chibi(img,cam,780,1660,1.5,t,expr='laugh',pose='hug',look=(-.6,.2),**PAI)
def s_fim(img,tl,D,gt): mov.abertura(img,tl,pq,fim_regra,inverso=True,D=D)

SB=[
 [(0,Q,s_open,True)],[(0,Q,s_bebe,False)],
 [(0,Q,rosto(PAI,'laugh',pq,cy=880),True),('Quando',Q,s_chora,False),('Quando2','noite',s_dorme,False),('Quando3',Q,s_pula,False)],
 [(0,Q,s_merc,False),('Colo2','frio',s_chuv,False),('Colo3',Q,s_portao,False)],
 [(0,Q,s_cai,False),('Ele',Q,s_nemolha,False)],
 [(0,Q,s_cresci,False),('E',Q,rosto('pipo','embarrassed',qd,True),True)],
 [(0,Q,s_escola,False),('Tá',Q,rosto('pipo','embarrassed',pq,True,look=lambda t:(.9*math.sin(t*5),0)),True)],
 [(0,Q,rosto(PAI,'sad',pq,True,cy=880),True)],
 [(0,Q,s_desce,False),('puxou','frio',s_manga,False)],
 [(0,'noite',s_espia,False),('O','noite',s_um,False)],
 [(0,'noite',rosto('pipo','shock',qn,True,excl=False),True),('acontece','noite',s_zero,False)],
 [(0,Q,rosto('pipo','happy',pq,True,over=lambda i,tl,gt:etiqueta(i,'MANDA PRA QUEM TE CARREGOU',tl-.7,250,'#d0577a')),True)],
 [(0,Q,s_parou,False),('Eu',Q,s_tropeca,False),('Eu2',Q,s_devagar,False)],
 [(0,Q,rosto(PAI,'happy',pt,True,cy=880),True)],
 [(0,Q,rosto('pipo','worried',pt,True),True),('Ele2',Q,s_guarda,False)],
 [(0,Q,rosto('pipo','neutral',pt,True),True),('Usava',Q,s_esc,False)],
 [(0,Q,s_carro,False),('e',Q,rosto('pipo','sleep',bancocarro,cy=880,tilt=.1),True)],
 [(0,Q,rosto('pipo','wink',bancocarro,True),True)],
 [(0,'noite',s_abre,False),('Olhou',Q,s_olha1,False),('E',Q,rosto(PAI,'worried',ceu2,cy=880,tears=.6,look=(0,.7)),True)],
 [(0,Q,s_ergue,False)],
 [(0,Q,s_corredor,False)],
 [(0,Q,rosto('pipo','happy',lambda i,c,t:s_corbg(i,c,t),True,cy=880),True),('contando',Q,s_passos,False)],
 [(0,Q,s_zero2,False),('Ele',Q,s_cozinha,False)],
 [(0,Q,s_abraca,False),('E',Q,rosto('pipo','determined',qd,True,over=esforco,extras=('tremor',)),True)],
 [(0,Q,s_pesinho,False),('E',Q,s_nasce,False)],
 [(0,Q,rosto(PAI,'cry_laugh',qd,True,cy=880),True)],
 [(0,Q,rosto('pipo','neutral',pt,True),True),('se',Q,s_pede,False),('E',Q,s_aceita,False)],
 [(0,Q,s_fim,True),(0,Q,loop_end,True)],
]
def s_corbg(i,c,t): rect(i,c,-300,-300,1400,2300,hexc('#7a6a9a')); soft(i,c,(900,900),900,GOLD,.45); [moldurinha(i,c,x,700,k,t) for k,x in enumerate((120,520,940))]
def build(): return R.build(SB,loop_end)
