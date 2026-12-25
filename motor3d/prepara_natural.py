"""Voz de UM narrador, inteira e na velocidade original (desde 26/12: acelerar e cortar pausa deixou a voz robótica).
Uso: python3 prepara_natural.py CODIGO PASTA audio.mp3
Acha o tempo das palavras pelo roteiro, mantém todas as pausas do áudio e só SOMA silêncio onde pausas.json pedir ({"29":0.5} = meio segundo a mais depois da fala 29).
corta.json (opcional): {"linhas":["39"]} tira falas inteiras. ajuste.json (opcional): {"35":[111.0,111.67]} corrige à mão início e fim de uma fala no áudio original."""
import sys,os,re,json,subprocess,wave
import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,R+'/formato_ese')
from separa_vozes import load,alinha,sil
cod,pasta,arq=sys.argv[1:4]; SR=48000
L=re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(f'{R}/roteiros/{cod}.md').read(),re.M); J=lambda n:json.load(open(f'{pasta}/{n}')) if os.path.exists(f'{pasta}/{n}') else {}
P,A=J('pausas.json'),J('ajuste.json'); X=set((J('corta.json') or {}).get('linhas',[])); o,rate,seg,c=alinha(load(arq),[t for *_,t in L])
for n,(a,b) in A.items():
    k=[x[0] for x in L].index(n); ws=o[k]; s=sum(sil(w) for w,_,_ in ws); t=a
    for w in ws: d=(b-a)*sil(w[0])/s; w[1],w[2]=t,t+d*.97; t+=d
for k,(n,_,tx) in enumerate(L): o[k]=[[a,s,e] for a,(_,s,e) in zip(tx.split(),o[k])]
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',arq,'-af','highpass=f=70,equalizer=f=250:t=q:w=1:g=-1,acompressor=threshold=-18dB:ratio=1.8:attack=15:release=220:makeup=1.5dB','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
out=[];pcs=[];off=.05-max(0,o[0][0][1]-.05);ant=max(0,o[0][0][1]-.05)
for k,(n,papel,tx) in enumerate(L):
    if n in X: # fala cortada: some do áudio e da legenda, mas o número das outras não muda
        prox=o[k+1][0][1]; corte=(o[k][-1][2]+prox)/2; i=round(ant+off,3); out.append(dict(ini=i,fim=i,papel=papel,w=[],env=[])); off-=corte-ant; ant=corte; continue
    ws=o[k]; prox=o[k+1][0][1] if k+1<len(L) else len(x)/SR; corte=(ws[-1][2]+prox)/2 if k+1<len(L) else len(x)/SR
    s=x[int(ws[0][1]*SR):int(ws[-1][2]*SR)]; h=SR//50; e=np.sqrt((s[:len(s)//h*h].reshape(-1,h)**2).mean(1)); e=np.clip(e/(np.percentile(e,93)+1e-6),0,1); env=[];v=0
    for q in e: v+=(q-v)*(.75 if q>v else .5); env.append(round(float(v),3))
    out.append(dict(ini=round(ws[0][1]+off,3),fim=round(ws[-1][2]+off,3),papel=papel,w=[[a,round(i+off,3),round(f+off,3)] for a,i,f in ws],env=env))
    y=x[int(ant*SR):int(corte*SR)].copy(); f=240; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); pcs.append((ant+off,y)); ant=corte; off+=P.get(n,0)
tot=out[-1]['fim']+P.get('fim',.8); m=np.zeros(int((tot+.5)*SR),np.float32)
for a,y in pcs: i=max(0,int(a*SR)); y=y[:len(m)-i]; m[i:i+len(y)]+=y
if tot>178: print('PASSOU DE 2min58: corte falas (corta.json) ou pausas. O Pietro não quer NENHUM vídeo de 3 minutos ou mais.')
json.dump(dict(L=out,total=round(tot,3)),open(f'{pasta}/tempo.json','w'),ensure_ascii=False)
m=m/np.abs(m).max()*.92; w=wave.open(f'{pasta}/voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close(); print(cod,'total',round(tot,1),'s, custo',round(c,1))
