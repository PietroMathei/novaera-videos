"""Mix do episódio 3D: voz na frente, trilha animada baixinha e efeitos nos eventos de SONS (ep.js). Uso: python3 som.py PASTA [clima=emocao|aventura]"""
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
FX={'tum':lambda:soma(sw(150,42,.35,11,1),rui(.12,200,2500,ex(.12,38)*.45)),'pop':lambda:sw(330,900,.10,26,.8),'uau':lambda:seq([(i*.055,sino(f,1.1,.22)) for i,f in enumerate((880,1109,1319,1760))]),
 'queda8':lambda:seq([(.62+i*.13,.6*soma(sw(190+15*i,70,.16,20),rui(.06,500,4000,ex(.06,55)*.5))) for i in range(8)]),'queda7':lambda:seq([(i*.24,sw(950-90*i,520-50*i,.13,18,.6)) for i in range(7)]),'piu':lambda:seq([(q,sw(2300,3300,.07,20,.35)) for q in(0,.1,.32)]),
 'porta':lambda:soma(rui(.3,150,900,ex(.3,12)*.5),sw(120,60,.2,16,.5)),'arrasta':lambda:rui(.7,90,500,np.sin(np.pi*t_(.7)/.7)*.6),'chama':lambda:seq([(0,.25*np.sin(2*np.pi*440*t_(.38))*np.minimum(1,(.38-t_(.38))*30)*np.minimum(1,t_(.38)*60))]),
 'desliga':lambda:soma(sw(420,45,.7,4,.7),rui(.05,900,6000,ex(.05,60)*.6)),'clique':lambda:rui(.04,1200,7000,ex(.04,90)),'zumbe':lambda:np.sign(np.sin(2*np.pi*100*t_(.5)))*.18*(np.sin(2*np.pi*13*t_(.5))>0),'festa':lambda:soma(rui(.5,800,9000,ex(.5,9)*.4),seq([(i*.07,sino(f,1.0,.25)) for i,f in enumerate((659,784,988,1319,1568))])),
 'sobe':lambda:sw(260,1250,.42,3,.45),'zip':lambda:rui(.3,900,8000,np.linspace(.2,1,int(.3*SR))*np.minimum(1,(.3-t_(.3))*40)*.6),'vupt':lambda:rui(.28,350,5000,np.sin(np.pi*t_(.28)/.28)**2*.5)}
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
mus=mus[:N]; f=int(.5*SR); mus[-f:]*=np.linspace(1,.35,f); rms=lambda x:np.sqrt(np.mean(x**2)+1e-12); fala=voz[np.abs(voz)>.02]
v=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); at=np.convolve(np.clip(v/.03,0,1),np.ones(9600)/9600,'same'); m=voz+mus/rms(mus)*rms(fala)*.24*(1-.5*at)+sfx[:N]*rms(fala)*1.15
m=m/np.abs(m).max()*.9; o=wave.open('/tmp/mr.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m*32767).astype(np.int16).tobytes()); o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/mr.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=7','-ar','48000','-ac','2',P+'/mix.wav'],check=True); print('mix ok',P,round(T['total'],1),'s')
