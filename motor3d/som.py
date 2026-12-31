"""Mix do episódio 3D: voz na frente, trilha animada baixinha e efeitos nos eventos de SONS (ep.js). Uso: python3 som.py PASTA [clima=emocao|aventura|sem] [trilha.m4a]  (sem = sem música, PADRÃO desde 31/12; mistério/suspense: sem ../trilhas/misterio-numbers.m4a, volume TRILHA_VOL=.3 da narração)"""
import sys,os,re,json,wave,subprocess
import numpy as np
P=sys.argv[1]; CL=sys.argv[2] if len(sys.argv)>2 else 'emocao'; SR=48000; T=json.load(open(P+'/tempo.json')); N=int((T['total'])*SR); rng=np.random.RandomState(3)
w=wave.open(P+'/voz.wav'); voz=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; voz=np.pad(voz,(0,max(0,N-len(voz))))[:N]
t_=lambda d:np.arange(int(d*SR))/SR
def ex(d,k,a=.004): t=t_(d); return np.minimum(1,t/a)*np.exp(-t*k)
def sw(f0,f1,d,k,g=1): t=t_(d); f=f0*(f1/f0)**(t/d); return g*np.sin(2*np.pi*np.cumsum(f)/SR)*ex(d,k)
def rui(d,lo,hi,env):
    n=int(d*SR); X=np.fft.rfft(rng.randn(n)); f=np.fft.rfftfreq(n,1/SR); X*=np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/(np.log(hi/lo)/2+.01))**2); x=np.fft.irfft(X,n); return x/np.abs(x).max()*env
def soma(*a): n=max(map(len,a)); return sum(np.pad(x,(0,n-len(x))) for x in a)
def seq(L): n=max(int(t*SR)+len(x) for t,x in L); o=np.zeros(n); [o.__setitem__(slice(int(t*SR),int(t*SR)+len(x)),o[int(t*SR):int(t*SR)+len(x)]+x) for t,x in L]; return o
sino=lambda f,d=1.2,g=.4:sum(g/(i+1)*np.sin(2*np.pi*f*h*t_(d))*ex(d,3.5+i*2) for i,h in enumerate((1,2.01,3.02,5.1)))
FX={'sinao':lambda:soma(*[sino(f,3.0,g) for f,g in ((392,.5),(784,.3),(1176,.18),(523,.2))]),'alarme':lambda:seq([(i*.3,sw(f,f,.28,3,.35)) for i,f in enumerate((1250,900,1250,900,1250,900,1250,900))]),'tum':lambda:soma(sw(150,42,.35,11,1),rui(.12,200,2500,ex(.12,38)*.45)),'pop':lambda:sw(330,900,.10,26,.8),'uau':lambda:seq([(i*.055,sino(f,1.1,.22)) for i,f in enumerate((880,1109,1319,1760))]),
 'queda8':lambda:seq([(.62+i*.13,.6*soma(sw(190+15*i,70,.16,20),rui(.06,500,4000,ex(.06,55)*.5))) for i in range(8)]),'queda7':lambda:seq([(i*.24,sw(950-90*i,520-50*i,.13,18,.6)) for i in range(7)]),'piu':lambda:seq([(q,sw(2300,3300,.07,20,.35)) for q in(0,.1,.32)]),
 'porta':lambda:soma(rui(.3,150,900,ex(.3,12)*.5),sw(120,60,.2,16,.5)),'arrasta':lambda:rui(.7,90,500,np.sin(np.pi*t_(.7)/.7)*.6),'chama':lambda:seq([(0,.25*np.sin(2*np.pi*440*t_(.38))*np.minimum(1,(.38-t_(.38))*30)*np.minimum(1,t_(.38)*60))]),
 'desliga':lambda:soma(sw(420,45,.7,4,.7),rui(.05,900,6000,ex(.05,60)*.6)),'clique':lambda:rui(.04,1200,7000,ex(.04,90)),'zumbe':lambda:np.sign(np.sin(2*np.pi*100*t_(.5)))*.18*(np.sin(2*np.pi*13*t_(.5))>0),'festa':lambda:soma(rui(.5,800,9000,ex(.5,9)*.4),seq([(i*.07,sino(f,1.0,.25)) for i,f in enumerate((659,784,988,1319,1568))])),
 'sobe':lambda:sw(260,1250,.42,3,.45),'zip':lambda:rui(.3,900,8000,np.linspace(.2,1,int(.3*SR))*np.minimum(1,(.3-t_(.3))*40)*.6),'vupt':lambda:rui(.28,350,5000,np.sin(np.pi*t_(.28)/.28)**2*.5)}
def _resp(): t=t_(2.4); return rui(2.4,60,420,np.where(t<1.1,np.sin(np.pi*t/1.1)**2*.55,np.sin(np.pi*np.clip((t-1.2)/1.2,0,1))**2)*.8)
FX.update({'respira':_resp,'tremor':lambda:rui(1.6,28,130,np.sin(np.pi*t_(1.6)/1.6)**.6*(.7+.3*np.sin(2*np.pi*11*t_(1.6)))),'treme':lambda:seq([(i*.055,rui(.03,900,5000,ex(.03,90)*(.35+.3*rng.rand()))) for i in range(18)]),'grave':lambda:soma(sw(70,34,1.8,1.8,.9),sw(105,52,1.6,2.4,.4)),'tranca':lambda:seq([(0,rui(.05,300,3000,ex(.05,60))),(.09,soma(sw(160,60,.25,16,.8),rui(.06,600,5000,ex(.06,60)*.7)))]),'palmas':lambda:seq([(i*.8,rui(.09,700,3800,ex(.09,42)*.9)) for i in range(2)]),'batidas':lambda:seq([(i*.34,soma(sw(170,70,.2,22,1),rui(.05,200,1800,ex(.05,60)*.6))) for i in range(3)]),'galo':lambda:seq([(0,sw(520,700,.16,4,.35)),(.18,sw(700,980,.22,3,.4)),(.42,sw(980,430,.5,3.4,.4))]),'gelo':lambda:seq([(i*.05,sino(1500+i*170,.5,.12)) for i in range(9)]),'choro':lambda:seq([(0,sw(900,640,.32,5,.3)),(.42,sw(860,560,.38,5,.3))]),'foguete':lambda:rui(2.2,70,1600,np.minimum(1,t_(2.2)*3)*np.exp(-t_(2.2)*.9)*.9)})
sfx=np.zeros(N+SR*3)
def poe(n,t,g): x=FX[n](); i=max(0,int(t*SR)); sfx[i:i+len(x)]+=x[:len(sfx)-i]*g
lim=lambda s:re.sub(r'[^\wà-ú-]','',s.lower()); js=open(P+'/ep.js').read(); em=lambda l,p,k=0:[a for a in T['L'][l-1]['w'] if lim(a[0])==lim(p)][k][1]
vis={}
for l,p,d,n,g in json.loads(re.sub(r"'",'"',re.sub(r'(?<![\d])\.(\d)',r'0.\1',re.search(r'SONS=(\[\[.*?\]\]);',js,re.S)[1]))): poe(n,em(l,p)+d,g)
for m in re.finditer(r"^p\((\d+),(0|'[^']+'|\['[^']+',\d\]),.*varre:[12]\}\);$",js,re.M):
    l=int(m[1]); q=m[2]; a=T['L'][l-1]['ini'] if q=='0' else em(l,*([q.strip("'")] if q[0]=="'" else [re.findall(r"'(.+?)'",q)[0],int(q[-2])])); poe('vupt',a-.16,.55)
# trilha: marimba + cordas + bumbo leve
bpm=96 if CL=='emocao' else 126; b=60/bpm; A=[(57,60,64),(53,57,60),(48,52,55),(55,59,62)] if CL=='emocao' else [(50,53,57),(58,62,65),(53,57,60),(48,52,55)]; hz=lambda m:440*2**((m-69)/12); mus=np.zeros(N+SR*6)
def mk(f,d,g,k): t=t_(d); return g*(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*14))*ex(d,k)
def ad(x,t): i=int(t*SR); mus[i:i+len(x)]+=x[:len(mus)-i]
bar=0
while bar*4*b<T['total']:
    c=A[bar%4]; t0=bar*4*b; d=4*b*1.12; t=t_(d); en=np.minimum(1,t/.35)*np.minimum(1,(d-t)/.5)
    ad(sum(np.sin(2*np.pi*hz(m+12)*t+.6*np.sin(2*np.pi*5*t)*.05)+.4*np.sin(2*np.pi*hz(m+12)*2.003*t) for m in c)*en*.045,t0); ad(np.sin(2*np.pi*hz(c[0]-12)*t)*en*.13,t0)
    for q in range(8):
        m=(c+(c[0]+12,))[[0,2,1,3,2,1,3,2][q]]+12; ad(mk(hz(m),.6,.11 if q%2 else .15,7),t0+q*b/2)
    for q in((0,2) if CL=='emocao' else (0,1,2,3)): ad(sw(110,45,.22,16,.20),t0+q*b)
    for q in range(4): ad(rui(.05,5000,12000,ex(.05,70)*.05),t0+(q+.5)*b)
    bar+=1
if CL=='terror':
    mus[:]=0; t=np.arange(len(mus))/SR; dr=sum(g*np.sin(2*np.pi*f*t+1.3*np.sin(2*np.pi*.07*t+i)) for i,(f,g) in enumerate(((49,.5),(73.6,.28),(98.3,.16),(146.8,.07)))); mus+=dr*(.75+.25*np.sin(2*np.pi*.11*t))
    q=1.2; k=0
    while q<T['total']:
        for f in ([587,622],[440,466],[523,554],[392,415])[k%4][:1+(k%3==2)]: ad(mk(f,3.2,.16,1.5),q)
        q+=(2.6,3.4,2.2,4.1)[k%4]; k+=1
if CL=='sonho':
    mus[:]=0; q=0.; k=0
    while q<T['total']:
        c=((60,64,67,71),(57,60,64,67),(53,57,60,64),(55,59,62,65))[k%4]; d=5.2; t=t_(d); en=np.minimum(1,t/.9)*np.minimum(1,(d-t)/1.2); ad(sum(np.sin(2*np.pi*hz(m)*t)+.3*np.sin(2*np.pi*hz(m)*2.002*t) for m in c)*en*.05,q)
        for i in range(8): ad(mk(hz(c[(0,2,1,3,2,3,1,2)[i]]+12),1.3,.10,3.4),q+i*.55)
        q+=4.4; k+=1
if CL=='sem' or os.environ.get('SEM_MUSICA'): mus[:]=0   # pedido do Pietro em 31/12: sem música, só voz e efeitos
mus=mus[:N]; f=int(.5*SR); mus[-f:]*=np.linspace(1,.35,f); rms=lambda x:np.sqrt(np.mean(x**2)+1e-12); fala=voz[np.abs(voz)>.02]
v=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); at=np.convolve(np.clip(v/.03,0,1),np.ones(9600)/9600,'same'); m=voz+mus/rms(mus)*rms(fala)*.24*(1-.5*at)+sfx[:N]*rms(fala)*1.15
TR=sys.argv[3] if len(sys.argv)>3 else os.environ.get('TRILHA')   # trilha de fundo (pedido do Pietro em 31/12: mistério/suspense com trilhas/misterio-numbers.m4a a ~1/3 do volume da narração)
if TR:
    tr=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',TR,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float); cf=2*SR
    while len(tr)<N:   # repete com 2 s de fusão
        r=np.linspace(0,1,cf); tr=np.concatenate([tr[:-cf],tr[-cf:]*(1-r)+tr[:cf]*r,tr[cf:]])
    tr=tr[:N]; tr[:SR//2]*=np.linspace(0,1,SR//2); tr[-2*SR:]*=np.linspace(1,0,2*SR)
    m=m+tr/rms(tr)*rms(fala)*float(os.environ.get('TRILHA_VOL','.3'))
m=m/np.abs(m).max()*.9; o=wave.open('/tmp/mr.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m*32767).astype(np.int16).tobytes()); o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/mr.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=7','-ar','48000','-ac','2',P+'/mix.wav'],check=True); print('mix ok',P,round(T['total'],1),'s')
