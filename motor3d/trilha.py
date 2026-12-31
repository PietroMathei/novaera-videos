"""Põe a trilha de fundo (estéreo, sem mexer no som dela) por baixo do mix.wav já pronto (voz + efeitos, sem música).
Uso: python3 trilha.py PASTA trilha.m4a [vol=.3]  -> PASTA/mix.wav (guarda o original em PASTA/mix_sem_trilha.wav)
Volume = fração do volume médio da narração (pedido do Pietro: 1/4 a 1/3). Usa só os primeiros 47 s da trilha, antes da voz da música (CORTE=47) e repete em loop com fusão de 1,5 s,
entra em 1 s e some nos 3 s finais; abaixa um pouco (-3 dB) enquanto o narrador fala, sem 'bombear'."""
import sys,os,subprocess as sp,numpy as np,shutil
P,TR=sys.argv[1:3]; VOL=float(sys.argv[3]) if len(sys.argv)>3 else .3; SR=48000
src=P+'/mix_sem_trilha.wav'
if not os.path.exists(src): shutil.copy(P+'/mix.wav',src)
rd=lambda f:np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-']),np.float32).reshape(-1,2).astype(float)
CORTE=float(os.environ.get('CORTE','47'))   # pedido do Pietro: só a parte sem voz (do 0:00 até no máximo 0:50; a voz da música entra aos 48 s), depois loop
v=rd(src); t0=rd(TR)[:int(CORTE*SR)]; N=len(v); cf=int(1.5*SR); t=t0.copy()
while len(t)<N: r=np.linspace(0,1,cf)[:,None]; t=np.concatenate([t[:-cf],t[-cf:]*(1-r)+t0[:cf]*r,t0[cf:]])
t=t[:N].copy(); t[:SR]*=np.linspace(0,1,SR)[:,None]; t[-3*SR:]*=np.linspace(1,0,3*SR)[:,None]
vm=v.mean(1); fala=vm[np.abs(vm)>.02]; rms=lambda x:np.sqrt(np.mean(x**2)+1e-12)
env=np.convolve(np.abs(vm),np.ones(SR//10)/(SR//10),'same'); at=np.clip(env/.04,0,1); at=np.convolve(at,np.ones(SR//2)/(SR//2),'same')   # suave (meio segundo)
g=rms(fala)/rms(t.mean(1))*VOL*(1-.3*at)
m=v+t*g[:,None]; pk=np.abs(m).max(); m=m/max(pk/.97,1)
sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le',P+'/mix.wav'],input=m.astype(np.float32).tobytes(),check=True)
print('trilha ok',P,'vol',VOL,'pico',round(pk,2))
