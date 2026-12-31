"""Junta imagem + som, comprime e confere. Uso: python3 monta.py PASTA cru.mp4 [saida=PASTA/final.mp4]"""
import sys,subprocess as sp,json,os,numpy as np
P,cru=sys.argv[1:3]; S=sys.argv[3] if len(sys.argv)>3 else P+'/final.mp4'; T=json.load(open(P+'/tempo.json'))
sp.run(['ffmpeg','-y','-v','error','-i',cru,'-i',P+'/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v',f'{min(9.0,80*8/T["total"]):.1f}M','-maxrate','14M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',S],check=True)
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',S,'-vf','scale=108:192,format=gray','-f','rawvideo','-']),np.uint8).reshape(-1,192,108).astype(float); d=np.abs(np.diff(x,axis=0)).mean((1,2)); dur=len(x)/30; mb=os.path.getsize(S)/1e6
a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',S,'-ac','1','-ar','16000','-f','s16le','-']),np.int16)/32768.; e=np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1))
ds=[]
for l in [x for x in T['L'][1:] if x['w']]:
    k=int(l['w'][0][1]*100); th=.4*np.percentile(e[k:k+70],85); ds.append((max(0,k-12)+int(np.argmax(e[max(0,k-12):k+70]>th))-k)/100)
par=int(sum(d<.05)); R=dict(duracao=round(dur,1),mb=round(mb,1),cortes=int((d>22).sum()),movimento_medio=round(float(d.mean()),2),quadros_parados=par,preto=int((x.mean((1,2))<4).sum()),laco=round(float(np.abs(x[0]-x[-1]).mean()),2),legenda_desvio=round(float(np.median(np.abs(ds))),3))
err=sp.run(['ffmpeg','-hide_banner','-v','error','-i',S,'-f','null','-'],capture_output=True,text=True).stderr.strip(); R['erros_decodificacao']=len(err.splitlines()) if err else 0
print(json.dumps(R,ensure_ascii=False)); ok=R['erros_decodificacao']==0 and mb<95 and dur<179 and (R['laco']<6 or 'LACO=1' not in open(P+'/ep.js').read()) and par<12 and R['preto']<8 and R['legenda_desvio']<.09 and abs(dur-T['total'])<.3; print('OK' if ok else 'FALHOU')
