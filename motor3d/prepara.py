"""Voz do Pietro -> tempo.json + voz.wav. Uso: python3 prepara.py CODIGO PASTA [velocidade=1.15]
Lê roteiros/CODIGO.md e vozes/CODIGO/ (feito pelo separa_vozes.py), acelera sem mudar o tom e encurta as pausas."""
import sys,os,re,json,subprocess,wave
import numpy as np
cod,pasta=sys.argv[1:3]; V=float(sys.argv[3]) if len(sys.argv)>3 else 1.15; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); SR=48000
L=re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(f'{R}/roteiros/{cod}.md').read(),re.M); T=json.load(open(f'{R}/vozes/{cod}/tempos.json')); P=json.load(open(f'{pasta}/pausas.json')) if os.path.exists(f'{pasta}/pausas.json') else {}
t=.10; out=[]; pcs=[]
for n,papel,txt in L:
    f=f'{R}/vozes/{cod}/{cod}_{n}.mp3'
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-af',f'rubberband=tempo={V}:pitch=1:transients=crisp,highpass=f=85,equalizer=f=3200:t=q:w=1:g=2.5,equalizer=f=220:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
    ws=txt.split(); w=[[a,round(t+s/V,3),round(t+e/V,3)] for a,(_,s,e) in zip(ws,T[n])]; fim=w[-1][2]; h=SR//50
    e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); e=np.clip(e/(np.percentile(e,93)+1e-6),0,1); s=[]; v=0
    for q in e: v+=(q-v)*(.75 if q>v else .5); s.append(round(float(v),3))
    out.append(dict(ini=round(t,3),fim=round(fim,3),papel=papel,w=w,env=s)); pcs.append((t,x)); t=fim+P.get(n,.16)
json.dump(dict(L=out,total=round(t,3)),open(f'{pasta}/tempo.json','w'),ensure_ascii=False)
m=np.zeros(int((t+.5)*SR),np.float32)
for a,x in pcs: i=int(a*SR); x=x[:len(m)-i]; m[i:i+len(x)]+=x
m=m/np.abs(m).max()*.92; w=wave.open(f'{pasta}/voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close(); print(cod,'total',round(t,1),'s')
