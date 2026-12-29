import json,subprocess as sp,numpy as np,wave,sys,os
D='/home/claude/pietromathei/novaera-videos/episodios/3d-longo-sol/'; L=json.load(open(D+'tempo.json'))['L']; SR=48000
P=[(1,17,'e-se-o-sol-nao-nascesse'),(18,29,'as-estrelas-sumindo'),(30,40,'o-sol-de-mil-lampadas'),(41,58,'nenhuma-luz'),(59,73,'a-porta-do-forno'),(74,90,'quem-escondeu-o-sol'),(91,101,'tres-segundos'),(102,116,'as-velas'),(117,140,'amanheceu')]
so=[int(x) for x in sys.argv[1:]] or range(1,10)
w=wave.open(D+'mix.wav'); M=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
cama=np.load('/tmp/cama.npy'); mr=np.load('/tmp/mr.npy'); r=lambda x:np.sqrt(np.mean(x**2)); g=r(M)/r(mr)
def fade(a,i,o):
    a=a.copy(); i=int(i*SR);o=int(o*SR)
    if i:a[:i]*=np.linspace(0,1,i)[:,None]
    if o:a[-o:]*=np.linspace(1,0,o)[:,None]
    return a
os.makedirs('/tmp/C',exist_ok=True); INTRO=137/24
import datetime as dt
for n in so:
    a,b,slug=P[n-1]; q=lambda t:round(t*24)/24
    s=0 if n==1 else q(L[a-1]['ini']-.04); e=q(L[b-1]['fim']+.27) if n<9 else 471.5; H=1.25 if n<9 else 0
    corpo=fade(M[int(s*SR):int(e*SR)],0 if n==1 else .05,.04); A=[corpo]
    if n>1: A=[fade(M[:int(INTRO*SR)],0,.06)]+A
    if H:
        N=int(H*SR); c=cama[int(e*SR):int(e*SR)+N]*g*1.3; t=np.arange(N)/SR; boom=.30*np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*7))))*np.exp(-t*2.6)*np.minimum(1,t*200); x=c*np.linspace(1,0,N)+boom*np.linspace(1,0,N)**.5; A.append(np.stack([x,x],1))
    A=np.clip(np.concatenate(A),-.97,.97); o=wave.open('/tmp/C/a.wav','wb'); o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((A*32767).astype(np.int16).tobytes());o.close()
    dia=dt.date(2026,12,30)+dt.timedelta(n-1); out=f'/tmp/C/{dia}-21h-sol-parte-{n}-{slug}.mp4'; T=e-s
    V='/tmp/pe.mp4'; inp=[] ; fc=''
    if n>1: inp+=['-t',f'{INTRO:.4f}','-i',V]; fc+='[0:v]setpts=PTS-STARTPTS[i];'
    k=1 if n>1 else 0; X=.5 if n in(2,4,7) else 0; inp+=['-ss',f'{s:.4f}','-t',f'{T-X:.4f}','-i',V]
    fc+=f'[{k}:v]setpts=PTS-STARTPTS'+(f',tpad=stop_mode=clone:stop_duration={H+X},fade=t=out:st={T+H-.55:.3f}:d=0.5' if H else '')+'[c];'
    fc+='[i][c]concat=n=2:v=1[v]' if n>1 else '[c]null[v]'
    sp.run(['ffmpeg','-v','error','-y',*inp,'-i','/tmp/C/a.wav','-filter_complex',fc,'-map','[v]','-map',f'{k+1}:a','-r','24','-c:v','libx264','-preset','fast','-b:v','5M','-maxrate','8M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
    print(n,sp.getoutput(f'ffprobe -v error -show_entries format=duration,size -of csv=p=0 {out}'),out.split('/')[-1])
