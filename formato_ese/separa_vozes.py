"""Separa UM áudio por personagem (CapCut) nas falas do roteiro e acha o tempo das palavras, sem internet.
Uso: python3 separa_vozes.py <CODIGO> PIPO=arq.mp3 VÓ=arq.mp3 ...   -> vozes/<CODIGO>/<CODIGO>_NN.mp3 + tempos.json
Alinha as frases (cortadas na pontuação) com as pausas da gravação por programação dinâmica, com a taxa de sílabas."""
import sys,os,re,json,subprocess
import numpy as np
SR=16000; HOP=160
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def sil(w):
    w=re.sub(r'[^a-zà-ú]','',w.lower()); return max(1,len(re.findall(r'(?:ão|ãe|õe|ai|ei|oi|ui|au|eu|ou|ia(?=\b)|[aeiouáéíóúâêôãõàü])',w)))
def load(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-']),np.int16).astype(np.float32)/32768
def pausas(x,mind=.06):
    n=len(x)//HOP; e=np.sqrt((x[:n*HOP].reshape(n,HOP)**2).mean(1)); th=np.percentile(e,90)*.035
    q=e<th; out=[]; i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if (j-i)*.01>=mind: out.append((i*.01,j*.01))
            i=j
        else: i+=1
    return out,n*.01
def alinha(x,falas):
    P,T=pausas(x); F=[]
    for li,txt in enumerate(falas):
        ph=[p for p in re.split(r'(?<=[.!?,:])\s+',txt.strip()) if p]
        for k,p in enumerate(ph): F.append((li,p.split(),'L' if k==len(ph)-1 else p[-1]))
    ini=P[0][1] if P and P[0][0]<.02 else 0.; fim=P[-1][0] if P and P[-1][1]>T-.03 else T
    P=[p for p in P if p[0]>ini and p[1]<fim]
    S=[sum(map(sil,w)) for _,w,_ in F]; rate=.17
    for it in range(4):
        N,M=len(F),len(P); INF=1e9
        C=np.full((N+1,M+2),INF); B=np.zeros((N+1,M+2,2),int); C[0,0]=0
        st=[ini]+[p[1] for p in P]; en=[None]+[p[0] for p in P]+[fim]
        for i in range(1,N+1):
            for j in range(1,M+2):
                if (j==M+1)!=(i==N): continue
                for m in range(1,5):          # m frases ditas sem pausa entre elas
                    if i-m<0: break
                    if m>1 and F[i-m][2]=='L': break      # nunca junta duas falas
                    Sm=sum(S[i-m:i])
                    junta=sum({',':.35,':':.6}.get(F[q][2],1.8) for q in range(i-m,i-1))
                    for k in range(max(0,j-14),j):
                        if C[i-m,k]>=INF: continue
                        gol=[P[q][1]-P[q][0] for q in range(k,min(j-1,M))]; d=en[j]-st[k]
                        if d<=0: continue
                        c=C[i-m,k]+junta+(d-sum(gol)-Sm*rate)**2/(.03+.02*Sm*rate)+sum(max(0,g-.1)*22 for g in gol)
                        if i<N:
                            g=P[j-1][1]-P[j-1][0]; c+={'L':3.,',':.6,':':1.2}.get(F[i-1][2],2.)*max(0,(.30 if F[i-1][2]!=',' else .15)-g)*6
                        if c<C[i,j]: C[i,j]=c; B[i,j]=(k,m)
        i,j=N,M+1; seg=[]
        while i>0:
            k,m=B[i,j]; t=en[j]; Sm=sum(S[i-m:i]); w=(en[j]-st[k])/Sm
            for q in range(i-1,i-m-1,-1): seg.append((t-S[q]*w,t)); t-=S[q]*w
            i-=m; j=k
        seg=seg[::-1]; rate=float(np.median([(b-a)/s for (a,b),s in zip(seg,S)]))
    out={}
    for (li,ws,_),(a,b),s in zip(F,seg,S):
        t=a; L=out.setdefault(li,[])
        for w in ws: d=(b-a)*sil(w)/s; L.append([w.strip('.,?!:'),t,t+d*.97]); t+=d
    return out,rate,[(F[i][0]," ".join(F[i][1]),round(a,2),round(b,2),round((b-a)/S[i]/rate,2)) for i,(a,b) in enumerate(seg)],float(C[N,M+1])
if __name__=='__main__':
    cod=sys.argv[1]; arq=dict(a.split('=',1) for a in sys.argv[2:])
    L=re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(f'{R}/roteiros/{cod}.md').read(),re.M); D=f'{R}/vozes/{cod}'; os.makedirs(D,exist_ok=True); T={}
    for papel,p in arq.items():
        meus=[(int(n),t) for n,r,t in L if r==papel]; x=load(p); o,rate,seg,c=alinha(x,[t for _,t in meus]); T_=len(x)/SR
        print(f'== {papel}: {len(meus)} falas, {rate:.3f} s/sílaba, custo {c:.1f}')
        for li,tx,a,b,r in seg: print(f'  {meus[li][0]:02d} {a:6.2f}-{b:6.2f} x{r:.2f} {"<<<" if not .6<r<1.6 else ""} {tx}')
        for k,(n,_) in enumerate(meus):
            ws=o[k]; a=max(0,ws[0][1]-.05); b=min(T_,ws[-1][2]+.12)
            subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',p,'-af',f'afade=t=in:d=0.015,afade=t=out:st={b-a-.05:.3f}:d=0.05','-ar','48000','-b:a','192k',f'{D}/{cod}_{n:02d}.mp3'],check=True)
            T[f'{n:02d}']=[[w,round(s-a,3),round(e-a,3)] for w,s,e in ws]
    json.dump(T,open(f'{D}/tempos.json','w'),ensure_ascii=False); print(cod,len(T),'falas separadas de',len(L))
