"""Voz grátis (Edge TTS) no mesmo formato da narração do Pietro. Uso: python3 voz_gratis.py CODIGO  -> vozes/CODIGO (não commitar)
Depois: python3 prepara.py CODIGO PASTA 1.0   (a velocidade já vem daqui)"""
import certifi; certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import asyncio,edge_tts,json,os,re,sys
cod=sys.argv[1]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); D=f'{R}/vozes/{cod}'; os.makedirs(D,exist_ok=True)
V={'PIPO':('pt-BR-AntonioNeural','+24%','+12Hz'),'PAI':('pt-BR-AntonioNeural','+10%','-20Hz'),'HOMEM':('pt-BR-AntonioNeural','+12%','-14Hz'),'VILÃO':('pt-BR-AntonioNeural','+2%','-38Hz'),'VÔ':('pt-BR-AntonioNeural','+4%','-30Hz'),'MÃE':('pt-BR-FranciscaNeural','+18%','+0Hz'),'MULHER':('pt-BR-FranciscaNeural','+20%','+6Hz'),'VÓ':('pt-BR-FranciscaNeural','+6%','-14Hz'),'MENINA':('pt-BR-ThalitaMultilingualNeural','+20%','+8Hz'),'CRIANÇA':('pt-BR-ThalitaMultilingualNeural','+20%','+14Hz'),'MENINO 2':('pt-BR-AntonioNeural','+24%','+45Hz')}
async def uma(n,p,t):
    v,r,h=V.get(p,V['HOMEM'])
    for k in range(4):
        try:
            W=[]; c=edge_tts.Communicate(t,v,rate=r,pitch=h,boundary='WordBoundary')
            with open(f'{D}/{cod}_{n}.mp3','wb') as f:
                async for m in c.stream():
                    if m['type']=='audio': f.write(m['data'])
                    elif m['type']=='WordBoundary': W.append([m['text'],m['offset']/1e7,(m['offset']+m['duration'])/1e7])
            break
        except Exception as e: print('de novo',n,e); await asyncio.sleep(3)
    ws=t.split()
    if len(W)!=len(ws):                 # número por extenso etc.: redistribui pelas sílabas
        a,b=W[0][1],W[-1][2]; s=[max(1,len(re.findall('[aeiouáéíóúâêôãõ]+',w.lower()))) for w in ws]; q=a; W=[]
        for w,k in zip(ws,s): d=(b-a)*k/sum(s); W.append([w,q,q+d*.95]); q+=d
    return [[w,round(x[1],3),round(x[2],3)] for w,x in zip(ws,W)]
async def main():
    T={}
    for n,p,t in re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(f'{R}/roteiros/{cod}.md').read(),re.M): T[n]=await uma(n,p,t)
    json.dump(T,open(f'{D}/tempos.json','w'),ensure_ascii=False); print('voz ok',len(T),'falas')
asyncio.run(main())
