"""Som de vídeo longo: igual ao som.py, mas a trilha muda de clima ao longo da história (mapa.json = [[segundo,clima],...]) e os cortes vêm de cortes.json."""
import sys,json,numpy as np,subprocess,wave
P=sys.argv[1]; src=open('som.py').read(); i=src.index('# trilha:'); j=src.index('mus=mus[:N]'); mapa=json.load(open(P+'/mapa.json')); cortes=json.load(open(P+'/cortes.json'))
sys.argv=['som.py',P,'emocao']; G={}
cab=src[:i]; a=cab.index("for m in re.finditer"); cab=cab[:a]; exec(cab,G); N=G['N'];SR=G['SR'];sfx=G['sfx'];voz=G['voz']
for t in cortes: G['poe']('vupt',t-.16,.32)
B={}
for c in {x[1] for x in mapa}: G['CL']=c; exec(src[i:j],G); m=G['mus'][:N]; B[c]=(m/np.sqrt(np.mean(m**2)+1e-12)).astype(np.float32); print(c)
mus=np.zeros(N,np.float32); X=int(1.6*SR)
for k,(t,c) in enumerate(mapa):
    e=np.zeros(N,np.float32); a=int(t*SR); b=int(mapa[k+1][0]*SR) if k+1<len(mapa) else N; e[a:b]=1
    if k: a0=max(0,a-X); e[a0:a]=np.linspace(0,1,a-a0)**.7
    if b<N: b1=min(N,b+X); e[b:b1]=np.linspace(1,0,b1-b)**.7
    mus+=B[c]*e*{'aventura':.8,'terror':1.15}.get(c,1)
f=int(2*SR); mus[-f:]*=np.linspace(1,0,f); rms=lambda x:np.sqrt(np.mean(x**2)+1e-12); fala=rms(voz[np.abs(voz)>.02])
v=np.convolve(np.abs(voz),np.ones(4800)/4800,'same'); at=np.convolve(np.clip(v/.03,0,1),np.ones(9600)/9600,'same')
m=voz+mus*fala*.22*(1-.5*at)+sfx[:N]*fala*.95; np.save('/tmp/cama.npy',(mus*fala*.22+0*voz)/np.abs(m).max()*.9);m=m/np.abs(m).max()*.9;np.save('/tmp/mr.npy',m)
o=wave.open('/tmp/mr.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m*32767).astype(np.int16).tobytes()); o.close()
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/mr.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-ac','2',P+'/mix.wav'],check=True)
r=lambda x:20*np.log10(rms(x)); print('voz',round(20*np.log10(fala),1),'musica',round(r(mus*fala*.22*(1-.5*at)),1),'efeito pico/voz pico',round(float(np.abs(sfx[:N]*fala*.95).max()/np.abs(voz).max()),2))
