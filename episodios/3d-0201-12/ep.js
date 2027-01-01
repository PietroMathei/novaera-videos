// O CANAL QUE NINGUÉM SABE QUEM É (parte 2, final) — Nesta Cidade 0201-12 — mistério engraçado; voltam a tosse das três, o tique-taque atrasado e "eu queria a estátua"
// Peças novas (motor3d/oleo.js): lataOleo, fitaPresente, boneCel, ferrugem, estatuaBronze, redemoinho (vento que puxa sapos); lugar novo: lago (o lago da cidade vizinha).
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as Z from '/sombras.js';import * as H from '/chuva.js';import * as F from '/festa.js';import * as X from '/canal.js';import * as O from '/oleo.js';
export const GANCHO='';
export const CHAVES='dark amanhã torre relógio some adivinha tossiu cima rachadura ponte sapos vinte avisa ninguém celular sumir ponteiro seis trezentas gravar padeiro boné vó fita banheiro quarenta meio-dia nada três tosse feia comprida devagar parou inteira abaixou olhou soltei óleo corri cento doze degraus sozinho engrenagem enferrujada ferrugem dentinho tique taque certo precisava todo vídeos some procurou poço rio padaria cama nina palco velha fila prêmio estátua queria moro voz minha rouca pisca';
const R=L.ELENCO26,PIPO=ELENCO.pipo,VO=ELENCO.vo,NINA=R.nina,PAD=R.padeiro,PREF=R.prefeito,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const via=(t,D,c,A,Z0,o={})=>c.faz(t,io(t/D),A,Z0,{abre:.35,...o});
const N={nd:[90,520]},TX=-15,TZ=-27;
const V=new T.Vector3(),mao=(q,m='D')=>{q.raiz.updateMatrixWorld(true);q[m=='D'?'maoD':'maoE'].getWorldPosition(V);return[V.x,V.y,V.z]};
// PRAÇA com a torre do relógio ao fundo e povo gravando
const praca=(cl='dia',o={})=>{const nt=cl=='noite'||cl=='terror',s=cena(cl,{raio:o.raio||22,foco:o.foco||[0,2,0],nuvens:false,extra:{...N,...o.extra}});L.praca(s,{festa:o.festa??1,morros:0,leao:[9,-9.5],noite:nt});W.encosta(s,{prefZ:-30,noite:nt});
 s.torre=Z.torreRelogio(s,{x:TX,z:TZ});s.torre.userData.hora(...(o.hora||[10,10]));
 const n=o.povo??0;if(n){s.P=L.povinho(s,{n,pos:o.pos||(i=>{const u=i/(n-1);return[(u-.5)*24+.6*S(i*3),0,(o.povoZ||-4)-((i*7)%5)*1.1]}),ry:o.ry||(i=>.3*S(i*1.3)),pula:o.pula||(()=>0),bracos:o.bracos??2});if((o.bracos??2)==2)s.tl=X.telinhas(s,s.P)}
 return s};
const ruaPad=(cl='manha',o={})=>{const s=cena(cl,{raio:16,foco:[0,2,-2],nuvens:false,extra:{...N,...o.extra}});L.padaria(s);W.encosta(s,{prefZ:-26,noite:cl=='noite'});return s};
const rio=(o={})=>{const s=cena(o.cl||'manha',{raio:26,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{prefZ:-60});const pt=X.ponteCai(s,{w:26,z:0,y:3.2});s.pt=pt;for(const a of[-1,1]){bloco(s,mat('#fff',{t:'grama|#7fc857|#6db548',rx:12,ry:30}),60,4.4,140,a*(13+30+3),-1.2,-20,.05)}
 for(let i=0;i<8;i++){const x=(i%2?1:-1)*(19+Math.floor(i/2)*6.4);const tr=E.arvore(s,x,-10-(i%3)*3,{s:1.1,semente:i+2,tipo:i%2?'bola':'pinho'});tr.position.y=3.2;const ca=E.casa(s,x+(i%2?1:-1)*2,-19,{cor:['#e8a27a','#d9c07a','#9ac4b4','#b9a2d8'][i%4],w:6,h:4.4});ca.position.y=3.2}
 if(o.povo){for(const a of[-1,1]){const P=L.povinho(s,{n:o.povo,pos:i=>[a*(17+(i%4)*1.3),3.2,-3+Math.floor(i/4)*1.6+.3*S(i)],ry:()=>-a*PI/2,bracos:2});X.telinhas(s,P)}}return s};
const quarto=()=>{const s=cena('dentronoite',{raio:9,foco:[0,2,0]});E.quarto(s,{noite:1,jan:[3],cort:'#5a63d8'});E.cama(s,0,-1.6,'#e0883a');E.estante(s,4.4,-4.6,{w:2.6});E.tapete(s,0,3,5,3,'#5a63d8','#ffd23a');lampadaLuz(s,'#7f9bff',5,9,3,5,-3);return s};
// VARANDA DO ALTO DA TORRE (cl: terror de noite, manha, tarde)
const topo=(o={})=>{const cl=o.cl||'terror',s=praca(cl,{raio:o.raio||14,foco:[TX,24,TZ+3],hora:o.hora||[0,0],povo:o.povo??0,povoZ:-2,pula:()=>0,extra:{nd:[40,320],exp:cl=='terror'?1.25:1}});const y=s.torre.userData.topo;s.y=y;
 const tr=X.tripe(s,{s:.62});tr.position.set(TX-1.6,y,TZ+3.4);tr.rotation.y=.25;s.tr=tr;const cb=X.cadeiraBalanco(s);cb.position.set(TX+1.8,y,TZ+3.3);cb.rotation.y=-.3;s.cb=cb;if(cl=='terror'||o.luz)lampadaLuz(s,'#ffc46b',o.luz??6,10,TX,y+4,TZ+6);return s};
const dentro=(o={})=>{const s=cena(o.cl||'terrordentro',{raio:o.raio||12,foco:[0,5,-4],extra:{exp:o.exp||1.2}});const r=X.relogioDentro(s,{luz:o.luz??1});s.r=r;if(o.sol){lampadaLuz(s,'#ffe0a0',o.sol,18,0,7.6,-7)}return s};
const comLanterna=(q,i=40)=>{const la=X.lanterna(null,{i});q.pega(la,'D',0,-.35,.25,[-1.45,0,0]);return la};
const selfie=(q)=>X.celularMao(q,{});
const telaCel=(s,txt,o={})=>{const ce=X.celular(s,{s:o.s||4.2});ce.userData.tela(txt,o);ce.userData.luz(o.luz??2);return ce};
const olhosTorre=(s,k=1)=>{const y=s.torre.userData.topo;const O2=[-.45,.45].map(x=>bola(s,luzm('#ffe7a0',3*k),.2,TX+x,y+2.55,TZ+2.58,1,.75,.4));lampadaLuz(s,'#ffe7a0',8*k,10,TX,y+3,TZ+4);return O2};
const RED={fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a'};
// subir a escada de fora da torre
const fora=(d,k=8,dy=2,da=0)=>{const a=Math.atan2(d.z-TZ,d.x-TX)+da;return[TX+C(a)*(3.65+k),d.y+dy,TZ+S(a)*(3.65+k)]};
const sobe=(i0,i1,k0,k1,o={})=>({D})=>{const s=praca(o.cl||'tarde',{povo:0,hora:[14,52]}),q=B(s,PIPO),tw=s.torre.userData,la=O.lataOleo(null,{s:.55});q.pega(la,'E',0,-.5,.2);return{s,f:(t,c)=>{const i=lerp(i0,i1,t/D),d=tw.degrau(i);
 q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry+PI,pose:'correr',cara:'decidido',fala:o.fala?.4*Math.abs(S(t*9)):0});const P0=fora(d,k0[0],k0[1],k0[2]||0),P1=fora(d,k1[0],k1[1],k1[2]||0);c.faz(t,io(t/D),{p:P0,a:[d.x,d.y+2.4,d.z],f:o.f||40},{p:P1,a:[d.x,d.y+2.4,d.z],f:o.f||40},{abre:.25,foco:[d.x,d.y+2.4,d.z]})}}};
// ============ 1 — abertura: close no Pipo na varanda da torre, de noite: "nesta cidade"; a câmera se afasta e mostra a torre com olhos
p(1,0,({D,em})=>{const s=topo({raio:30}),y=s.y,q=B(s,PIPO),la=comLanterna(q,10);olhosTorre(s,.8);lampadaLuz(s,'#ffc46b',7,5,TX-1,y+4,TZ+6.4);return{s,f:(t,c,v)=>{const u=io((t-.5)/(D-.4));q.poe(t,{x:TX-1,y,z:TZ+3.6,ry:.05,pose:[[0,'idle'],[.9,'apontar']],cara:[[0,'esperto'],[1,'susto']],fala:v,olha:[0,0]});
 c.faz(t,u,{p:[TX-1,y+3.5,TZ+7.6],a:[TX-1,y+3.4,TZ+3.6],f:30},{p:[TX+7,y+6,TZ+28],a:[TX,y+2.6,TZ],f:42},{abre:lerp(.75,.1,u),foco:[TX-1,y+3.4,TZ+3.8]})}}},{n:'abertura'});
p(1,'posta',({D})=>{const s=quarto(),ce=telaCel(s,'AMANHÃ',{...RED,fs:44});ce.position.set(0,3.6,2);return{s,f:(t,c)=>{ce.rotation.set(0,.12*S(t*1.4),0);c.faz(t,io(t/D),{p:[-.6,3.6,9.2],a:[0,3.5,2],f:32},{p:[.4,3.6,7.6],a:[0,3.5,2],f:28},{abre:.4,foco:[0,3.5,2]})}}},{varre:1});
// 2 — ontem descobri que quem grava é a torre; e ela postou que hoje eu sumo
p(2,0,({D})=>{const s=dentro({luz:.8}),q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,30);return{s,f:(t,c)=>{s.r.userData.poe(t*.3,{hora:[0,2],gira:.3,olho:1,pend:.4});q.poe(t,{x:-2.6,z:4,ry:PI+.3,pose:'idle',cara:'susto'});n.poe(t,{x:2.6,z:4.2,ry:PI-.3,pose:'idle',cara:'medo'});
 c.faz(t,io(t/D),{p:[-1,6.4,14],a:[0,5.6,-6],f:42},{p:[1,6.8,12.6],a:[0,6,-7],f:40},{abre:.12,foco:[0,6,-6]})}}},{varre:1});
p(2,'E',({D})=>{const s=topo(),ce=telaCel(s,'NESTA CIDADE,\nAMANHÃ,\nO PIPO SOME.',{...RED,fs:26,play:1,luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{ce.rotation.set(0,.06*S(t),0);c.faz(t,io(t/D),{p:[TX-1.2,s.y+4.2,TZ+12.6],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.6,s.y+4,TZ+10.6],a:[TX-1.6,s.y+4,TZ+5],f:26},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
// 3 — eu perguntei: você adivinha o futuro?
p(3,0,({D})=>{const s=dentro({luz:.9}),q=B(s,PIPO),la=comLanterna(q,20);lampadaLuz(s,'#ffc46b',6,5,0,5,8);return{s,f:(t,c,v)=>{s.r.userData.poe(0,{hora:[0,2],gira:0,pend:0,olho:1});q.poe(t,{x:0,z:4.4,ry:PI-.15,pose:[[0,'idle'],[.6,'apontar']],cara:[[0,'duvida'],[.8,'esperto']],fala:v,olha:[0,.5]});
 c.faz(t,io(t/D),{p:[1.6,3.4,-1.2],a:[0,3.5,4.4],f:34},{p:[.9,3.1,.2],a:[0,3.6,4.4],f:32},{abre:.5,foco:[0,3.6,4.4]})}}},{varre:1});
// 4 — e ele tossiu: eu não adivinho nada, menino. Eu só vejo de cima.
p(4,0,({D})=>{const s=dentro({luz:.8});return{s,f:(t,c,v)=>{const tos=t<.6?Math.abs(S(t*22)):0;s.r.userData.poe(t,{hora:[0,2],gira:.2,pend:.3,olho:1,fala:Math.max(tos,v*1.2)});if(t<.6)c.bate(t,.05);
 c.faz(t,io(t/D),{p:[1.8,7.4,4.6],a:[0,7.6,-9],f:46},{p:[1.2,7.5,2.8],a:[0,7.6,-9],f:42},{abre:.25,foco:[0,6.8,-8.4]})}}},{varre:1});
p(4,'Eu',({D})=>{const s=cena('noite',{raio:70,foco:[0,0,-50],nuvens:false,extra:{nd:[120,600]}});W.vale(s,{noite:1});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-4,52,34],a:[0,0,-40],f:42},{p:[4,46,26],a:[2,0,-50],f:40},{abre:.04,foco:[0,0,-40]})}}},{varre:2});
// 5 — lá de cima, ele viu a rachadura na ponte uma semana antes
p(5,0,({D})=>{const s=rio({cl:'tarde'}),rc=grupo(s,0,3.36,.2);for(let i=0;i<9;i++){const b=bloco(rc,mat('#1d1a22'),1.3,.05,.12,-4+i*.95,0,.3*S(i*2.3),.01);b.rotation.y=.6*S(i*1.7)}
 return{s,f:(t,c)=>{const k=io(t/D);c.faz(t,k,{p:[-8,42,26],a:[0,2,0],f:44},{p:[-1.4,12,6],a:[0,3.2,.2],f:36},{abre:.08,foco:[0,3.3,.2]})}}},{varre:1});
// 6 — viu o vento puxando os sapos do lago da cidade vizinha
p(6,0,({D})=>{const s=cena('tarde',{raio:40,foco:[0,4,-18],nuvens:false,extra:N});O.lago(s);const rd=O.redemoinho(s,{x:0,z:-18,h:18,sapos:22});W.montanhas?.(s,{z:-90});return{s,f:(t,c)=>{rd.userData.poe(t+2);c.faz(t,io(t/D),{p:[-14,6,14],a:[0,6,-18],f:42},{p:[-6,9,8],a:[0,9,-18],f:42},{abre:.1,foco:[0,6,-18]})}}},{varre:1});
p(6,'lago',({D})=>{const s=cena('tarde',{raio:30,foco:[0,8,-18],nuvens:false,extra:N});O.lago(s);const rd=O.redemoinho(s,{x:0,z:-18,h:18,sapos:22});return{s,f:(t,c)=>{rd.userData.poe(t+5);c.faz(t,io(t/D),{p:[8,3,-2],a:[0,6,-18],f:46},{p:[6,4,-5],a:[0,9,-18],f:48},{abre:.12,foco:[0,8,-18]})}}},{varre:1});
// 7 — faz vinte anos que ele avisa. Pra ver se alguém olha pra cima.
p(7,0,({D})=>{const s=topo(),ce=telaCel(s,'AVISOS',{...RED,fs:40,num:'7.300',luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{const n=Math.floor(clamp(t/1.4)*5);ce.userData.tela(['A PONTE CAI','CHOVE SAPO','O RIO SOBE','CAI GRANIZO','AVISOS'][n]||'AVISOS',{...RED,fs:30,num:['1','900','3.100','6.000','7.300','7.300'][n]});
 c.faz(t,io(t/D),{p:[TX-1.4,s.y+4,TZ+12.4],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.6,s.y+4.1,TZ+11],a:[TX-1.6,s.y+4,TZ+5],f:28},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
p(7,'Pra',({D})=>{const s=praca('terror',{povo:0,raio:40,foco:[TX,24,TZ]});s.torre.userData.hora(0,20);olhosTorre(s);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+12,1.6,TZ+34],a:[TX,14,TZ],f:42},{p:[TX+9,1.4,TZ+30],a:[TX,22,TZ],f:42},{abre:.08,foco:[TX,20,TZ]})}}},{varre:1});
// 8 — ninguém olhava. Todo mundo só olhava o celular.
p(8,0,({D})=>{const s=praca('dia',{povo:70,povoZ:2,ry:i=>.2*S(i)});s.torre.userData.hora(10,10);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+4,30,TZ+6],a:[0,1,0],f:42},{p:[TX+6,27,TZ+8],a:[2,1,-1],f:40},{abre:.05,foco:[0,1,0]})}}},{varre:1});
p(8,'Todo',({D})=>{const s=praca('dia',{povo:0,foco:[0,3,2]}),Q=[81,82,83,84,85].map(k=>B(s,figurante(k))),C0=Q.map(q=>X.celularMao(q,{selfie:0}));C0.forEach(c=>{c.userData.tela('',{play:1,cena:'#4a8ad8'});c.userData.luz(1)});
 return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t+i*.4,{x:-4+i*2,z:2+(i%2)*.8,ry:.2*S(i*2),pose:'olharcel',cara:i%2?'encantado':'neutro',olha:[0,-.6]}));c.faz(t,io(t/D),{p:[-5,3.4,10],a:[0,3.2,2.4],f:38},{p:[4,3.2,10],a:[0,3.2,2.4],f:38},{abre:.3,foco:[0,3.2,2.4]})}}},{varre:1});
// 9 — eu perguntei: e por que eu vou sumir?
p(9,0,({D})=>{const s=dentro({luz:.8}),q=B(s,PIPO),la=comLanterna(q,10);lampadaLuz(s,'#ffc46b',7,5,0,5.4,8);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:4.4,ry:PI-.1,pose:[[0,'idle'],[.5,'rosto'],[1.2,'idle']],cara:[[0,'medo'],[.9,'triste']],fala:v,olha:[0,.5]});
 c.faz(t,io(t/D),{p:[-1.2,3.4,-.6],a:[0,3.1,4.4],f:34},{p:[-.7,3.3,.2],a:[0,3.1,4.4],f:32},{abre:.6,foco:[0,3.1,4.4]})}}},{varre:1});
// 10 — ele não respondeu. O ponteiro tremeu e voltou a andar.
p(10,0,({D,em})=>{const s=dentro({luz:.9});return{s,f:(t,c)=>{const tr=treme(t-.8,20,2.6)*6;s.r.userData.poe(t,{hora:[0,3+tr+(t>1.6?(t-1.6)*.6:0)],gira:t>1.6?1:0,pend:t>1.6?1:0,olho:clamp(1-t*1.2)});
 c.faz(t,io(t/D),{p:[2.6,6.6,7],a:[0,7.4,-9],f:48},{p:[1.8,7,4.6],a:[0,7.6,-9],f:44},{abre:.2,foco:[0,7.6,-9]})}}},{varre:1});
// 11 — seis da manhã, eu desci. Tinha trezentas mil pessoas na praça.
p(11,0,({D})=>{const s=praca('manha',{povo:0}),q=B(s,PIPO),tw=s.torre.userData;tw.hora(6,0);return{s,f:(t,c)=>{const d=tw.degrau(lerp(60,44,t/D));q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry,pose:'andar',cara:'medo'});c.faz(t,io(t/D),{p:[TX+9,d.y+4,TZ+14],a:[d.x,d.y+2,d.z],f:40},{p:[TX+6,d.y+2,TZ+13],a:[d.x,d.y+2,d.z],f:38},{abre:.2,foco:[d.x,d.y+2,d.z]})}}},{varre:1});
p(11,'Tinha',({D})=>{const s=praca('manha',{povo:0,raio:40}),Pv=L.povinho(s,{n:320,pos:i=>[(i%32-15.5)*1.2+.3*S(i*3),0,10-Math.floor(i/32)*1.4+.2*C(i)],ry:i=>PI*.15+.2*S(i),bracos:2});X.telinhas(s,Pv);s.torre.userData.hora(6,5);
 return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+1,26,TZ+5],a:[0,0,4],f:44},{p:[TX+3,30,TZ+7],a:[0,0,2],f:48},{abre:.04,foco:[0,0,4]})}}},{varre:1});
// 12 — todo mundo queria gravar o menino que ia sumir
p(12,0,({D})=>{const s=praca('manha',{povo:60,povoZ:-6}),q=B(s,PIPO),Q=[21,22,23,24,25,26].map(k=>B(s,figurante(k)));Q.forEach(f=>{const ce=X.celularMao(f,{selfie:0});ce.userData.tela('',{rec:1,cena:'#ff8a2b'})});
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:2,ry:.1,pose:'idle',cara:[[0,'medo'],[1,'vergonha']],olha:[.5*S(t*2),0]});Q.forEach((f,i)=>{const a=(i/6)*PI*2+.3,r=lerp(6,3.6,io(t/D));f.poe(t+i*.2,{x:C(a)*r,z:2+S(a)*r,ry:Math.atan2(-C(a),-S(a)),pose:'olharcel',cara:'encantado'})});
  c.faz(t,io(t/D),{p:[0,13,10],a:[0,2.4,2],f:42},{p:[1.6,11,8.4],a:[0,2.6,2],f:40},{abre:.3,foco:[0,2.8,2]})}}},{varre:1});
// 13 — o padeiro grudou um celular no meu boné
p(13,0,({D})=>{const s=praca('manha',{povo:40,povoZ:-6}),q=B(s,PIPO),pd=B(s,PAD),bn=O.boneCel(q);return{s,f:(t,c)=>{bn.position.y=1.18+lerp(2.4,0,io(clamp(t/.55)));bn.scale.setScalar(1+.15*treme(t-.55,14,4));bn.userData.rec(t);
 q.poe(t,{x:0,z:2,ry:.15,pose:'idle',cara:[[0,'neutro'],[.6,'susto'],[1.2,'vergonha']],sq:.08*treme(t-.55,10,5),olha:[0,.3]});pd.poe(t,{x:1.9,z:1.8,ry:-.7,pose:[[0,'cima'],[.7,'orgulho']],cara:'rindo'});
 c.faz(t,io(t/D),{p:[-1.6,4,10],a:[.4,3.6,2],f:38},{p:[-1,3.9,8.8],a:[.4,3.7,2],f:36},{abre:.45,foco:[0,3.6,2.2]})}}},{varre:1});
// 14 — a minha vó me amarrou nela com fita de presente
p(14,0,({D})=>{const s=praca('manha',{povo:40,povoZ:-6}),q=B(s,PIPO),v=B(s,VO),bn=O.boneCel(q),fi=O.fitaPresente(s,{w:2.2,d:1.1});fi.position.set(.2,2.2,2.2);fi.userData.y0=2.2;return{s,f:(t,c)=>{bn.userData.rec(t);const k=clamp(mola(t-.3,2.6,.5),0,1.2);fi.userData.poe(t,k);
 q.poe(t,{x:-.6,z:2.2,ry:.3,pose:'idle',cara:[[0,'duvida'],[.8,'vergonha']],sq:.03*k});v.poe(t,{x:1,z:2.2,ry:-.3,pose:[[0,'abraco'],[1,'orgulho']],cara:'feliz'});
 c.faz(t,io(t/D),{p:[1.6,4.4,10],a:[.2,3,2.2],f:38},{p:[.6,4.2,8.6],a:[.2,3.1,2.2],f:36},{abre:.4,foco:[.2,3,2.4]})}}},{varre:1});
// 15 — eu não podia nem ir no banheiro. Tinha quarenta câmeras na porta.
const banheiro=(s)=>{const g=grupo(s,0,0,-1);bloco(g,mat('#fff',{t:'ladrilho|#cfe6ee|#b8d4e0',rx:3,ry:3}),4,5,3,0,0,0,.08);bloco(g,mat('#4a8ad8'),4.4,.4,3.4,0,5,0,.06);E.porta(s,0,-1+1.52,0,{cor:'#4a8ad8',w:1.6,h:3.2});
 const pl=bloco(g,mat('#fff6de'),.9,.5,.05,0,3.7,1.56,.03);texto(g,'WC',{h:.34,cor:'#2a3a5a',borda:null,y:3.95,z:1.6,fonte:'900 110px Poppins'});return g};
p(15,0,({D})=>{const s=praca('manha',{povo:0}),bh=banheiro(s),q=B(s,PIPO),v=B(s,VO);return{s,f:(t,c)=>{q.poe(t,{x:-.6,z:3.6,ry:PI,pose:'andar',cara:'vergonha'});v.poe(t,{x:.9,z:3.8,ry:PI,pose:'idle',cara:'feliz'});const x=lerp(0,-.2,t/D);
 c.faz(t,io(t/D),{p:[2.8,4.4,11],a:[0,3,2],f:38},{p:[1.8,4,9.6],a:[0,3,2],f:36},{abre:.3,foco:[0,3,3]})}}},{varre:1});
p(15,'Tinha',({D})=>{const s=praca('manha',{povo:0}),bh=banheiro(s),Tr=[...Array(24)].map((_,i)=>{const tr=X.tripe(s,{s:.5+.1*(i%3)});const a=PI*.15+i/23*PI*.7,r=4+(i%3)*1.4;tr.position.set(C(a)*r*1.3,0,.6+S(a)*r);tr.rotation.y=Math.atan2(-C(a),-S(a))+PI;tr.userData.cel.userData.tela('',{rec:1,cena:'#4a8ad8'});return tr});
 return{s,f:(t,c)=>{Tr.forEach((tr,i)=>tr.userData.rec(t+i*.13));c.faz(t,io(t/D),{p:[0,6,14],a:[0,2.4,0],f:42},{p:[-3,4,12],a:[0,2.6,0],f:42},{abre:.2,foco:[0,2.6,1]})}}},{varre:1});
// 16 — meio-dia, nada. Eu continuava ali, cercado de gente.
p(16,0,({D})=>{const s=praca('dia',{povo:0});return{s,f:(t,c)=>{s.torre.userData.hora(11,58+clamp(t/.7)*2);c.faz(t,io(t/D),{p:[TX+1,26.4,TZ+11],a:[TX,25,TZ],f:30},{p:[TX+.4,26,TZ+8.6],a:[TX,25,TZ],f:26},{abre:.1,foco:[TX,25,TZ+2]})}}},{varre:1});
p(16,'Eu',({D})=>{const s=praca('dia',{povo:80,povoZ:-3,pos:i=>{const a=i/80*PI*2,r=5+(i%4)*1.4;return[C(a)*r,0,2+S(a)*r]},ry:i=>{const a=i/80*PI*2;return Math.atan2(-C(a),-S(a))}}),q=B(s,PIPO),v=B(s,VO),bn=O.boneCel(q),fi=O.fitaPresente(s,{w:2.2,d:1.1});fi.position.set(.2,2.2,2.2);
 return{s,f:(t,c)=>{bn.userData.rec(t);fi.userData.poe(t,1);q.poe(t,{x:-.6,z:2.2,ry:.3,pose:'idle',cara:'neutro',sq:.02*S(t*2)});v.poe(t,{x:1,z:2.2,ry:-.2,pose:'idle',cara:'dormindo',rz:.05*S(t*1.2)});
 c.faz(t,io(t/D),{p:[0,14,14],a:[0,1.4,2],f:42},{p:[3,10,11],a:[0,2.2,2],f:40},{abre:.2,foco:[0,2.4,2]})}}},{varre:1});
// 17 — aí, às três da tarde, a torre tossiu
p(17,0,({D})=>{const s=praca('tarde',{povo:0});return{s,f:(t,c)=>{s.torre.userData.hora(14,59+clamp(t/.6));c.faz(t,io(t/D),{p:[TX+1,26.4,TZ+11],a:[TX,25,TZ],f:30},{p:[TX+.4,26,TZ+8.6],a:[TX,25,TZ],f:26},{abre:.1,foco:[TX,25,TZ+2]})}}},{varre:1});
p(17,'torre',({D})=>{const s=praca('tarde',{povo:60,povoZ:0}),y=s.torre.userData.topo;s.torre.userData.hora(15,1);[0,.35,.7].forEach(t0=>E.poeira(s,TX,y+4,TZ+2.8,t0,{n:16,r:3,cor:'#c9a27a'}));
 return{s,f:(t,c)=>{s.torre.rotation.z=.012*S(t*30)*clamp(1-t);c.bate(t-.05,.14);c.faz(t,io(t/D),{p:[TX+10,12,TZ+30],a:[TX,20,TZ],f:40},{p:[TX+8,10,TZ+26],a:[TX,21,TZ],f:40},{abre:.06,foco:[TX,20,TZ]})}}},{varre:1});
// 18 — mas dessa vez, foi uma tosse feia. Comprida.
p(18,0,({D})=>{const s=praca('tarde',{povo:0}),y=s.torre.userData.topo,Pb=[...Array(8)].map(()=>H.pomba(s,{s:1.1}));[0,.4,.8,1.2].forEach(t0=>E.poeira(s,TX,y+3,TZ+2.8,t0,{n:14,r:2.6,cor:'#b8886a'}));
 return{s,f:(t,c)=>{s.torre.rotation.z=.015*S(t*26);Pb.forEach((b,i)=>{const u=clamp(t*.8+i*.03);b.position.set(TX-3+i*.9+u*(i-4)*3,y+4.8+u*8+.3*S(t*20+i),TZ+4+u*6);b.rotation.set(0,i,.3*S(t*30+i))});c.bate(t,.08);
 c.faz(t,io(t/D),{p:[TX+4,y+5,TZ+15],a:[TX,y+3,TZ+2],f:36},{p:[TX+3,y+4,TZ+12],a:[TX,y+3.2,TZ+2],f:34},{abre:.12,foco:[TX,y+3,TZ+2.6]})}}},{varre:1});
p(18,'Comprida.',({D})=>{const s=praca('tarde',{povo:60,povoZ:0,bracos:0});return{s,f:(t,c)=>{s.torre.rotation.z=.01*S(t*24);c.bate(t,.05);c.faz(t,io(t/D),{p:[-6,2,14],a:[TX,18,TZ],f:42},{p:[-4,1.6,12],a:[TX,20,TZ],f:42},{abre:.06,foco:[TX,18,TZ]})}}},{varre:1});
// 19 — o tique-taque ficou devagar. Devagar. E parou.
p(19,0,({D})=>{const s=praca('tarde',{povo:0});return{s,f:(t,c)=>{const m=1+Math.min(t,1.6)*.5-Math.max(0,t-1.6)*0;s.torre.userData.hora(15,m);c.faz(t,io(t/D),{p:[TX+.8,25.6,TZ+8.2],a:[TX,25,TZ],f:28},{p:[TX+.3,25.4,TZ+6.8],a:[TX,25,TZ],f:24},{abre:.12,foco:[TX,25,TZ+2.3]})}}},{varre:1});
p(19,'parou.',({D})=>{const s=dentro({luz:.6,cl:'dentro',sol:6}),fr=O.ferrugem(s,s.r);return{s,f:(t,c)=>{const k=Math.max(0,1-t/.6);s.r.userData.poe(.4+t*k*.3,{hora:[3,2],gira:k,pend:k});fr(t,1,1);c.faz(t,io(t/D),{p:[-8.6,5,2],a:[-9.6,3,-6.2],f:40},{p:[-8.2,4.6,.6],a:[-9.6,3,-6.2],f:38},{abre:.2,foco:[-9.6,3,-6.2]})}}},{varre:1});
// 20 — e aconteceu uma coisa que não acontecia há vinte anos
p(20,0,({D})=>{const s=praca('tarde',{povo:120,povoZ:2,pos:i=>[(i%20-9.5)*1.3+.3*S(i*3),0,8-Math.floor(i/20)*1.5]});s.torre.userData.hora(15,2);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[6,2.6,18],a:[0,2.6,4],f:40},{p:[-2,3,17],a:[0,2.8,4],f:40},{abre:.15,foco:[0,2.6,6]})}}},{varre:1});
// 21 — a cidade inteira abaixou o celular e olhou pra cima
p(21,0,({D})=>{const s=praca('tarde',{povo:0,foco:[0,3,2]}),Q=[41,42,43,44,45,46].map(k=>B(s,figurante(k))),C0=Q.map(q=>X.celularMao(q,{selfie:0}));C0.forEach(c=>{c.userData.tela('',{play:1,cena:'#4a8ad8'})});
 return{s,f:(t,c)=>{Q.forEach((q,i)=>{const k=io(clamp((t-.3-i*.12)/.6));q.poe(t,{x:-5+i*2,z:2+(i%2)*1,ry:PI*.2-.1*i,pose:[[0,'olharcel'],[.4+i*.12,'idle']],cara:[[0,'neutro'],[.6+i*.12,'susto']],olha:[0,lerp(-.6,.9,k)]})});
 c.faz(t,io(t/D),{p:[-3,1.8,11],a:[0,3.8,2],f:42},{p:[-1.6,1.6,10],a:[0,4.2,2],f:42},{abre:.25,foco:[0,3.6,2]})}}},{varre:1});
p(21,'olhou',({D})=>{const s=praca('tarde',{povo:0,raio:40}),Pv=L.povinho(s,{n:300,pos:i=>[(i%30-14.5)*1.2+.3*S(i*3),0,10-Math.floor(i/30)*1.4],ry:i=>PI+.5+.1*S(i),bracos:0});const y=s.torre.userData.topo;s.torre.userData.hora(15,2);
 return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+.4,y+4.6,TZ+4.6],a:[0,0,4],f:40},{p:[TX+.4,y+6.4,TZ+4],a:[2,0,4],f:44},{abre:.04,foco:[0,0,4]})}}},{varre:1});
// 22 — ninguém tava mais olhando pra mim
p(22,0,({D})=>{const s=praca('tarde',{povo:70,bracos:0,povoZ:-3,pos:i=>{const a=i/70*PI*2,r=5+(i%4)*1.4;return[C(a)*r,0,2+S(a)*r]},ry:i=>PI*1.2}),q=B(s,PIPO),v=B(s,VO),bn=O.boneCel(q),fi=O.fitaPresente(s,{w:2.2,d:1.1});fi.position.set(.2,2.2,2.2);
 return{s,f:(t,c)=>{bn.userData.rec(t);fi.userData.poe(t,1);q.poe(t,{x:-.6,z:2.2,ry:.3*S(t*1.6),pose:'idle',cara:[[0,'duvida'],[1,'esperto']],olha:[.6*S(t*1.6),0]});v.poe(t,{x:1,z:2.2,ry:PI*1.2,pose:'idle',cara:'susto',olha:[0,.9]});
 c.faz(t,io(t/D),{p:[-1.8,4,6.2],a:[-.2,3.1,2.2],f:40},{p:[-1.4,4.3,5.8],a:[-.2,3.1,2.2],f:38},{abre:.45,foco:[-.4,3.3,2.4]})}}},{varre:1});
// 23 — então eu soltei a fita da vó, peguei a lata de óleo do padeiro e corri
p(23,0,({D})=>{const s=praca('tarde',{povo:30,bracos:0,povoZ:-5,ry:i=>PI*1.2}),q=B(s,PIPO),v=B(s,VO),fi=O.fitaPresente(s,{w:2.2,d:1.1});fi.position.set(.2,2.2,2.2);fi.userData.y0=2.2;
 return{s,f:(t,c)=>{const k=1-io(clamp((t-.2)/.5));fi.userData.poe(t,k);const sa=salto(t-.55,1.2)[0];q.poe(t,{x:lerp(-1,-3,io(clamp((t-.4)/.6))),y:Math.max(0,sa),z:2.2,ry:-.6,pose:[[0,'puxar'],[.5,'correr']],cara:'decidido'});v.poe(t,{x:1.8,z:2.2,ry:PI*1.2,pose:'idle',cara:'susto',olha:[0,.9]});
 c.faz(t,io(t/D),{p:[-2,3.4,9.6],a:[-1.2,2.8,2.2],f:38},{p:[-3,3.4,9],a:[-2.2,2.8,2.2],f:38},{abre:.35,foco:[-1.6,2.8,2.4]})}}},{varre:1});
p(23,'peguei',({D})=>{const s=ruaPad('tarde'),pd=B(s,PAD),la=O.lataOleo(null,{s:.6}),q=B(s,PIPO);pd.pega(la,'D',0,-.5,.2);return{s,f:(t,c)=>{pd.poe(t,{x:.8,z:1.6,ry:-.5,pose:'idle',cara:[[0,'susto'],[.5,'duvida']],olha:[0,.6]});q.poe(t,{x:lerp(-3,-.2,io(clamp(t/.6))),z:1.9,ry:PI/2,pose:[[0,'correr'],[.6,'puxar']],cara:'decidido'});if(t>.7){q.pega(la,'E',0,-.5,.2)}
 c.faz(t,io(t/D),{p:[0,3.8,9],a:[.2,2.6,1.8],f:36},{p:[.6,3.6,8],a:[.2,2.6,1.8],f:34},{abre:.4,foco:[.2,2.6,2]})}}},{varre:1});
p(23,'corri.',({D})=>{const s=praca('tarde',{povo:60,bracos:0,povoZ:-8,ry:i=>PI*1.2}),q=B(s,PIPO),la=O.lataOleo(null,{s:.55});q.pega(la,'E',0,-.5,.2);return{s,f:(t,c)=>{const z=lerp(6,-6,t/D),x=lerp(0,TX*.5,t/D);q.poe(t,{x,z,ry:PI+.55,pose:'correr',cara:'decidido'});
 c.faz(t,io(t/D),{p:[x+4,2.6,z+7],a:[x,2.4,z],f:40},{p:[x+2,2.4,z+6],a:[x-2,3,z-4],f:40},{abre:.25,foco:[x,2.4,z]})}}},{varre:1});
// 24 — cento e doze degraus. Dessa vez eu contei sozinho.
p(24,0,sobe(20,62,[12,9,-.1],[14,12,.1],{f:44}),{varre:2});
p(24,'Dessa',sobe(84,100,[5,1.4,.35],[4.6,1.6,.3],{f:36,fala:1}),{varre:1});
// 25 — lá dentro, a engrenagem grande tava toda enferrujada
p(25,0,({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.6,exp:1.1}),fr=O.ferrugem(s,s.r),q=B(s,PIPO),la=O.lataOleo(null,{s:.55});q.pega(la,'E',0,-.5,.2);return{s,f:(t,c)=>{s.r.userData.poe(.4,{hora:[3,2],gira:0,pend:0});fr(t,1,.3);q.poe(t,{x:lerp(2,4,io(t/D)),z:2,ry:PI-.6,pose:'andar',cara:'duvida'});
 c.faz(t,io(t/D),{p:[9,5,6],a:[7,3.6,-6.6],f:40},{p:[8,4.4,3],a:[7.2,3.6,-6.6],f:36},{abre:.2,foco:[7.2,3.6,-6.6]})}}},{varre:1});
p(25,'toda',({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.6}),fr=O.ferrugem(s,s.r);return{s,f:(t,c)=>{s.r.userData.poe(.4,{hora:[3,2],gira:0,pend:0});fr(t,1,.3);c.faz(t,io(t/D),{p:[9.6,4.8,1],a:[7.2,3.6,-6.6],f:40},{p:[8.6,4.4,-.6],a:[7.2,3.6,-6.6],f:38},{abre:.35,foco:[7.2,3.6,-6.6]})}}},{varre:1});
// 26 — a tosse dele era isso. Ferrugem. Vinte anos sem ninguém subir.
p(26,0,({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.6}),fr=O.ferrugem(s,s.r),q=B(s,PIPO);return{s,f:(t,c)=>{const g=t>.4&&t<1.1?S(t*40)*.04:0;s.r.userData.poe(.4+g,{hora:[3,2],gira:1,pend:0,fala:t>.4&&t<1.1?Math.abs(S(t*22)):0});fr(t,1,1);if(t>.4&&t<1.1)c.bate(t-.4,.06);
 q.poe(t,{x:4.6,z:1.6,ry:PI-.4,pose:[[0,'idle'],[.6,'rosto']],cara:[[0,'duvida'],[.5,'susto'],[1.2,'esperto']]});c.faz(t,io(t/D),{p:[1,4.8,10],a:[5,3.8,-4],f:42},{p:[2,4.4,8.6],a:[5.4,3.6,-4],f:40},{abre:.2,foco:[5,3.4,-2]})}}},{varre:1});
p(26,'Vinte',({D})=>{const s=dentro({cl:'dentro',sol:6,luz:.5}),fr=O.ferrugem(s,s.r);[0,.6].forEach(t0=>E.poeira(s,0,6,-3,t0,{n:20,r:5,cor:'#b8a088'}));return{s,f:(t,c)=>{s.r.userData.poe(.4,{hora:[3,2],gira:0,pend:0});fr(t,1,.6);c.faz(t,io(t/D),{p:[-3,10,12],a:[0,5,-6],f:46},{p:[3,10.4,12],a:[0,5,-6],f:46},{abre:.1,foco:[0,5,-6]})}}},{varre:1});
// 27 — eu passei óleo em cada dentinho da engrenagem
p(27,0,({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.6}),fr=O.ferrugem(s,s.r),q=B(s,PIPO),la=O.lataOleo(null,{s:.7});q.pega(la,'D',0,-.45,.25,[0,0,-.9]);lampadaLuz(s,'#ffc46b',6,6,6,5,1);return{s,f:(t,c)=>{s.r.userData.poe(.4,{hora:[3,2],gira:0,pend:0});fr(t,lerp(1,.75,t/D),.2);la.userData.poe(t,t>.4?1:0);
 q.poe(t,{x:4.4,z:-4.2,ry:2.2,pose:[[0,'idle'],[.3,'segurar']],cara:'decidido',olha:[-.2,.3]});q.bracoD.rotation.set(-1.9,0,.4);c.faz(t,io(t/D),{p:[11.6,5,1.8],a:[5.4,3.2,-4.8],f:42},{p:[10.8,4.8,1],a:[5.6,3.2,-5],f:40},{abre:.4,foco:[4.8,3.2,-4.6]})}}},{varre:1});
p(27,'dentinho',({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.6}),fr=O.ferrugem(s,s.r),la=O.lataOleo(s,{s:.9});la.position.set(8.4,6.8,-5.2);la.rotation.z=.9;return{s,f:(t,c)=>{const e=s.r.userData.eng[2];s.r.userData.poe(.4+t*.25,{hora:[3,2],gira:1,pend:0});fr(t,lerp(.75,.35,t/D),0);la.userData.poe(t,1);
 c.faz(t,io(t/D),{p:[11.4,7,.6],a:[8.2,5.4,-6.2],f:38},{p:[10.6,6.6,-.6],a:[8.2,5.4,-6.2],f:36},{abre:.4,foco:[8.2,5.6,-6.2]})}}},{varre:1});
// 28 — tique. Taque. Tique-taque. No horário certo, pela primeira vez.
p(28,0,({D})=>{const s=dentro({cl:'dentro',sol:10,luz:.8}),fr=O.ferrugem(s,s.r);return{s,f:(t,c)=>{const u=Math.floor(t*1.3)+clamp((t*1.3%1)*5);s.r.userData.poe(u*.7,{hora:[3,0],gira:1,pend:1});fr(t,lerp(.35,0,clamp(t/D*1.4)),0);
 c.faz(t,io(t/D),{p:[0,5.4,11],a:[0,5.4,-6],f:46},{p:[0,5,8.6],a:[0,5.6,-6],f:44},{abre:.15,foco:[0,5.4,-6]})}}},{varre:1});
p(28,'No',({D})=>{const s=praca('tarde',{povo:80,povoZ:2,bracos:0,ry:i=>PI*1.2});return{s,f:(t,c)=>{s.torre.userData.hora(15,0);c.faz(t,io(t/D),{p:[TX+1,25.8,TZ+10],a:[TX,25,TZ],f:30},{p:[TX+4,22,TZ+18],a:[TX,24,TZ],f:36},{abre:.08,foco:[TX,25,TZ+2]})}}},{varre:1});
// 29 — e o relógio falou baixinho: eu precisava de alguém aqui em cima
p(29,0,({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.8}),q=B(s,PIPO),la=O.lataOleo(null,{s:.55});q.pega(la,'E',0,-.5,.2);return{s,f:(t,c,v)=>{s.r.userData.poe(t,{hora:[3,1],gira:1,pend:1,olho:io(clamp(t/.5))*.8,fala:t>.6?v*.6:0});q.poe(t,{x:0,z:4.2,ry:PI,pose:'idle',cara:[[0,'duvida'],[1,'emocao']]});
 c.faz(t,io(t/D),{p:[.8,3.2,13],a:[0,6.4,-6],f:40},{p:[.3,3.6,11.4],a:[0,6.6,-7],f:38},{abre:.12,foco:[0,6,-6]})}}},{varre:1});
// 30 — alguém que viesse todo dia, às três, com óleo
p(30,0,sobe(70,88,[6,3,-.2],[6,2,.2],{f:40}),{varre:1});
// 31 — e que não aparecesse nunca nos vídeos. Senão, todo mundo ia saber.
p(31,0,({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.8});return{s,f:(t,c,v)=>{s.r.userData.poe(t,{hora:[3,1],gira:1,pend:1,olho:.8,fala:v*.7});c.faz(t,io(t/D),{p:[-1.4,7.4,3.6],a:[0,7.6,-9],f:44},{p:[-.9,7.5,2.4],a:[0,7.6,-9],f:42},{abre:.25,foco:[0,6.8,-8.4]})}}},{varre:1});
p(31,'Senão,',({D})=>{const s=dentro({cl:'dentro',sol:8,luz:.8}),q=B(s,PIPO);lampadaLuz(s,'#ffc46b',6,5,0,5,9);return{s,f:(t,c)=>{s.r.userData.poe(t,{hora:[3,1],gira:1,pend:1,olho:.8});q.poe(t,{x:0,z:4.4,ry:PI-.1,pose:[[0,'idle'],[.6,'pensar']],cara:[[0,'duvida'],[.7,'esperto']],olha:[0,.5]});
 c.faz(t,io(t/D),{p:[-1.2,3.4,-.6],a:[0,3.1,4.4],f:34},{p:[-.6,3.3,.2],a:[0,3.1,4.4],f:32},{abre:.6,foco:[0,3.1,4.4]})}}},{varre:1});
// 32 — aí eu entendi o vídeo. O Pipo some.
p(32,0,({D})=>{const s=dentro({cl:'dentro',sol:6,luz:.8}),q=B(s,PIPO);lampadaLuz(s,'#ffe7a0',7,5,0,5,9);return{s,f:(t,c)=>{s.r.userData.poe(t,{hora:[3,1],gira:1,pend:1,olho:.8});q.poe(t,{x:0,z:4.4,ry:PI,pose:[[0,'pensar'],[.9,'idle']],cara:[[0,'duvida'],[.8,'encantado']],olha:[0,.4]});
 c.faz(t,io(t/D),{p:[1,3.4,-.8],a:[0,3.1,4.4],f:34},{p:[.5,3.3,.4],a:[0,3.1,4.4],f:30},{abre:.6,foco:[0,3.1,4.4]})}}},{varre:1});
p(32,'O',({D})=>{const s=topo({cl:'tarde',hora:[15,2]}),ce=telaCel(s,'NESTA CIDADE,\nAMANHÃ,\nO PIPO SOME.',{...RED,fs:26,luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{ce.rotation.set(0,.05*S(t),0);c.faz(t,io(t/D),{p:[TX-1.2,s.y+4.2,TZ+12.6],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.6,s.y+4,TZ+10.2],a:[TX-1.6,s.y+4,TZ+5],f:25},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
// 33 — lá embaixo, a cidade me procurou a tarde inteira
p(33,0,({D})=>{const s=praca('tarde',{povo:0}),Q=[51,52,53,54].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Q.forEach((q,i)=>{const a=i*1.6+t*.4*(i%2?1:-1);q.poe(t+i*.3,{x:C(a)*4,z:2+S(a)*3,ry:a+PI/2*(i%2?1:-1),pose:i%2?'andar':'acenar',cara:'duvida',fala:.5*Math.abs(S(t*6+i))})});
 c.faz(t,io(t/D),{p:[0,10,17],a:[0,2.2,2],f:42},{p:[-3,9,15],a:[0,2.2,2],f:42},{abre:.2,foco:[0,2.6,2]})}}},{varre:1});
// 34 — gravaram o poço, o rio, a padaria, embaixo de cada cama
p(34,0,({D})=>{const s=cena('tarde',{raio:14,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{prefZ:-26});E.chao(s,'grama|#86c95c|#6db548',30);L.poco(s,0,0);const Q=[61,62].map(k=>B(s,figurante(k)));Q.forEach(f=>{const ce=X.celularMao(f,{selfie:0});ce.userData.tela('',{rec:1,cena:'#2a3a4a'})});
 return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t,{x:(i?1:-1)*2.9,z:-.4,ry:(i?-1:1)*PI/2,pose:'olharcel',cara:'duvida',incl:.3,olha:[0,-.6]}));c.faz(t,io(t/D),{p:[0,8.6,9],a:[0,1.4,0],f:42},{p:[1,7.6,7.6],a:[0,1.4,0],f:40},{abre:.3,foco:[0,1.6,0]})}}},{varre:1});
p(34,'rio,',({D})=>{const s=rio({cl:'tarde',povo:6});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-6,6,18],a:[10,3,0],f:40},{p:[-2,6,16],a:[14,3,0],f:40},{abre:.12,foco:[16,3,0]})}}},{varre:1});
p(34,'padaria,',({D})=>{const s=ruaPad('tarde'),Q=[63,64,65].map(k=>B(s,figurante(k)));Q.forEach(f=>{const ce=X.celularMao(f,{selfie:0});ce.userData.tela('',{rec:1,cena:'#d89a4a'})});return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t+i*.2,{x:-3+i*2.6,z:1.4,ry:PI,pose:'olharcel',cara:'duvida'}));c.faz(t,io(t/D),{p:[8,3.8,3],a:[-1,3,-3],f:42},{p:[7,3.6,1.6],a:[-1,3,-3],f:40},{abre:.3,foco:[0,3,1.4]})}}},{varre:1});
p(34,'embaixo',({D})=>{const s=quarto(),f=B(s,figurante(66)),ce=X.celularMao(f,{selfie:0});ce.userData.tela('',{rec:1,cena:'#2a3a4a'});ce.userData.luz(2);return{s,f:(t,c)=>{f.poe(t,{x:1.6,z:1.6,ry:-2.4,pose:'agachar',cara:'duvida',incl:.4,olha:[0,-.5]});c.faz(t,io(t/D),{p:[-2.6,3.6,5.4],a:[.8,1.4,0],f:42},{p:[-2,3.2,4.6],a:[.8,1.4,0],f:40},{abre:.3,foco:[1,1.4,.6]})}}},{varre:1});
// 35 — até que a Nina subiu no palco e disse: eu sei quem grava o canal dark
p(35,0,({D})=>{const s=praca('tarde',{povo:80,povoZ:12,bracos:0,ry:()=>PI}),pl=X.palco(s,{w:12});pl.position.set(0,0,-4);const n=B(s,NINA);return{s,f:(t,c)=>{const sa=salto(t-.1,1.6)[0];n.poe(t,{x:lerp(-3,0,io(clamp(t/.6))),y:1.4+Math.max(0,sa),z:-2.6,ry:0,pose:[[0,'correr'],[.6,'idle']],cara:'decidido'});
 c.faz(t,io(t/D),{p:[2.4,5,8],a:[0,3.8,-2.6],f:40},{p:[1.4,4.8,6.6],a:[0,4,-2.6],f:38},{abre:.2,foco:[0,3.6,-2.6]})}}},{varre:1});
p(35,'eu',({D})=>{const s=praca('tarde',{povo:40,povoZ:6,bracos:0,ry:()=>PI}),pl=X.palco(s,{w:12});pl.position.set(0,0,-4);const n=B(s,NINA);return{s,f:(t,c,v)=>{n.poe(t,{x:0,y:1.4,z:-2.6,ry:0,pose:[[0,'idle'],[.8,'orgulho']],cara:'esperto',fala:v});
 c.faz(t,io(t/D),{p:[.8,4.6,3.4],a:[0,4.6,-2.6],f:32},{p:[.4,4.6,2.4],a:[0,4.6,-2.6],f:30},{abre:.55,foco:[0,4.6,-2.4]})}}},{varre:1});
// 36 — é a torre. E ela tá velha. Alguém tem que subir lá de vez em quando.
p(36,0,({D})=>{const s=praca('tarde',{povo:0}),pl=X.palco(s,{w:12});pl.position.set(0,0,-4);const n=B(s,NINA);const Pv=L.povinho(s,{n:60,pos:i=>[(i%12-5.5)*1.4,0,12+Math.floor(i/12)*1.5],ry:i=>PI+clamp(0)*0,bracos:0});
 return{s,f:(t,c)=>{n.poe(t,{x:0,y:1.4,z:-2.6,ry:-.6,pose:'apontar',cara:'decidido'});c.faz(t,io(t/D),{p:[3,5,8],a:[0,3.6,-2.6],f:40},{p:[4,9,13],a:[TX*.5,10,TZ*.5],f:44},{abre:.1,foco:[0,3.6,-2]})}}},{varre:1});
p(36,'Alguém',({D})=>{const s=praca('tarde',{povo:0}),y=s.torre.userData.topo;s.torre.userData.hora(15,6);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+8,3,TZ+20],a:[TX,10,TZ],f:40},{p:[TX+6,8,TZ+16],a:[TX,18,TZ],f:42},{abre:.1,foco:[TX,14,TZ]})}}},{varre:1});
// 37 — pela primeira vez, a cidade inteira fez fila na escada da torre
p(37,0,({D})=>{const s=praca('tarde',{povo:0,raio:40}),tw=s.torre.userData,Pv=L.povinho(s,{n:104,pos:i=>{const d=tw.degrau(i+1);return[d.x,d.y,d.z]},ry:i=>tw.degrau(i+1).ry+PI,bracos:0});const Pc=L.povinho(s,{n:60,pos:i=>[TX+4+(i%6)*1.2,0,TZ+8+Math.floor(i/6)*1.3],ry:()=>PI+.6,bracos:0});s.torre.userData.hora(15,10);
 return{s,f:(t,c)=>{const a=lerp(-.6,.5,io(t/D));c.faz(t,io(t/D),{p:[TX+S(a)*34,10,TZ+C(a)*34],a:[TX,11,TZ],f:42},{p:[TX+S(a)*30,16,TZ+C(a)*30],a:[TX,13,TZ],f:42},{abre:.05,foco:[TX,12,TZ]})}}},{varre:1});
// 38 — e o prêmio foi pra Nina. O bolo de três andares e a estátua na praça.
p(38,0,({D})=>{const s=praca('tarde',{povo:40,povoZ:-6,bracos:1}),n=B(s,NINA),bo=X.boloAndares(s,{s:1.2});bo.position.set(1.8,1,2.4);const me=bloco(s,mat('#e8dcc4'),2.4,1,2,1.8,0,2.4,.05);E.confete(s,.3,{x:0,y:6,z:2});
 return{s,f:(t,c)=>{n.poe(t,{x:-.6,z:2.6,ry:.4,pose:[[0,'festa'],[1.2,'orgulho']],cara:'rindo',up:Math.max(0,salto(t-.1,1.3)[0])});c.faz(t,io(t/D),{p:[-2,4,10],a:[.4,2.8,2.4],f:38},{p:[0,3.8,8.4],a:[.4,2.8,2.4],f:36},{abre:.35,foco:[.4,2.8,2.6]})}}},{varre:1});
p(38,'estátua',({D})=>{const s=praca('tarde',{povo:30,povoZ:-6,bracos:1}),es=O.estatuaBronze(s,NINA,{x:0,z:2}),pa=new T.Mesh(new T.ConeGeometry(1.5,5,9,1),mat('#c8323a',{roughness:.8}));pa.castShadow=true;s.add(pa);
 return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.7));pa.position.set(0,4.9+k*9,2);pa.rotation.set(k*1.2,k*2,0);pa.visible=k<.98;es.userData.q.poe(t,{x:0,y:2.36,z:2,pose:'orgulho',cara:'esperto',parado:1,olha:[0,0]});
 c.faz(t,io(t/D),{p:[-1,2,11],a:[0,4.6,2],f:40},{p:[1,1.6,9.6],a:[0,5,2],f:42},{abre:.2,foco:[0,4.6,2]})}}},{varre:1});
// 39 — eu queria a estátua. Mas tudo bem.
p(39,0,({D})=>{const s=topo({cl:'tarde',hora:[15,20],raio:20}),y=s.y,q=B(s,PIPO),la=O.lataOleo(s,{s:.6});la.position.set(TX-2.6,y,TZ+3.4);return{s,f:(t,c)=>{q.poe(t,{x:TX-.4,y,z:TZ+3.7,ry:.2,pose:[[0,'idle'],[.9,'triste'],[1.7,'orgulho']],cara:[[0,'triste'],[1.6,'sorriso']],olha:[.3,-.6],sq:.04*S(PI*clamp((t-1)/.6))});
 c.faz(t,io(t/D),{p:[TX+1.6,y+3.4,TZ+9.6],a:[TX-.4,y+2.9,TZ+3.7],f:36},{p:[TX+.8,y+3.3,TZ+8.6],a:[TX-.4,y+2.9,TZ+3.7],f:34},{abre:.5,foco:[TX-.4,y+2.9,TZ+3.9]})}}},{varre:1});
// 40 — agora eu moro um pouquinho lá em cima, todo dia às três
p(40,0,({D})=>{const s=topo({cl:'tarde',hora:[15,0],raio:34}),y=s.y,q=B(s,PIPO),la=O.lataOleo(s,{s:.6});la.position.set(TX+2.9,y,TZ+3.8);return{s,f:(t,c)=>{s.cb.userData.poe(t,.2);s.cb.userData.pv.add?.(q.raiz);q.poe(t,{x:0,y:1.1,z:.1,ry:0,pose:'sentar',cara:'sorriso',olha:[.3,-.2]});s.cb.rotation.y=-.5;
 const a=lerp(-.3,.4,io(t/D));c.faz(t,io(t/D),{p:[TX+1.8+S(a)*9,y+4,TZ+3.3+C(a)*9],a:[TX+1.8,y+2.6,TZ+3.3],f:38},{p:[TX+1.8+S(a)*16,y+6,TZ+3.3+C(a)*16],a:[TX+1,y+1,TZ],f:44},{abre:.1,foco:[TX+1.8,y+2.6,TZ+3.3]})}}},{varre:1});
// 41 — e o canal continua. Sem rosto, sem mão. Só uma voz.
p(41,0,({D})=>{const s=topo({cl:'terror',hora:[20,0],raio:20}),y=s.y,ce=s.tr.userData.cel;ce.userData.tela('',{aovivo:1,cena:'#2a3a4a'});ce.userData.luz(3);return{s,f:(t,c)=>{s.tr.userData.rec(t);s.cb.userData.poe(t,.1);const a=lerp(.8,-.2,io(t/D));c.faz(t,io(t/D),{p:[TX-1.6+S(a)*5,y+3.4,TZ+3.4+C(a)*5],a:[TX-1.6,y+3,TZ+3.4],f:36},{p:[TX-1.6+S(a)*4.4,y+3.6,TZ+3.4+C(a)*4.4],a:[TX-1.6,y+3,TZ+3.4],f:34},{abre:.4,foco:[TX-1.6,y+3,TZ+3.4]})}}},{varre:1});
// 42 — só que agora a voz é a minha. Rouca, de tanto vento.
p(42,0,({D})=>{const s=topo({cl:'terror',hora:[20,0]}),y=s.y,q=B(s,PIPO);lampadaLuz(s,'#ffc46b',8,5,TX-.4,y+4.4,TZ+7.6);E.folhas?.(s,{n:20});return{s,f:(t,c,v)=>{q.poe(t,{x:TX-.4,y,z:TZ+3.8,ry:-.2,pose:'idle',cara:[[0,'esperto'],[1.2,'piscadinha']],fala:v,lado:.03*S(t*5),olha:[.3,0]});
 c.faz(t,io(t/D),{p:[TX-1.2,y+3.4,TZ+8.6],a:[TX-.4,y+3.1,TZ+3.8],f:34},{p:[TX-.9,y+3.4,TZ+7.6],a:[TX-.4,y+3.1,TZ+3.8],f:30},{abre:.6,foco:[TX-.4,y+3.1,TZ+4]})}}},{varre:1});
// 43 — e no vídeo de hoje, eu postei: nesta cidade, amanhã, a estátua da Nina pisca
p(43,0,({D})=>{const s=topo(),ce=telaCel(s,'NESTA CIDADE,\nAMANHÃ,\nA ESTÁTUA DA\nNINA PISCA.',{...RED,fs:22,play:1,luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{ce.rotation.set(0,.05*S(t),0);c.faz(t,io(t/D),{p:[TX-1.2,s.y+4.2,TZ+12.6],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.6,s.y+4,TZ+10.4],a:[TX-1.6,s.y+4,TZ+5],f:26},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
p(43,'estátua',({D})=>{const s=praca('terror',{povo:0,raio:20}),es=O.estatuaBronze(s,NINA,{x:0,z:2});lampadaLuz(s,'#ffc46b',10,8,2,3,7);E.poste?.(s,3,4.6);return{s,f:(t,c)=>{es.userData.q.poe(t,{x:0,y:2.36,z:2,pose:'orgulho',cara:'esperto',parado:1,olha:[0,0]});
 c.faz(t,io(t/D),{p:[-4,3,14],a:[0,4.6,2],f:40},{p:[-2,3.6,11],a:[0,4.8,2],f:38},{abre:.2,foco:[0,4.6,2]})}}},{varre:1});
// 44 — não sei como. Eu só vejo de cima. (a estátua pisca; a torre lá atrás, com o Pipo na varanda)
p(44,0,({D})=>{const s=praca('terror',{povo:0,raio:20}),es=O.estatuaBronze(s,NINA,{x:0,z:2});lampadaLuz(s,'#ffc46b',10,6,1.4,6,6);return{s,f:(t,c)=>{es.userData.q.poe(t,{x:0,y:2.36,z:2,pose:'orgulho',cara:[[0,'esperto'],[.7,'piscadinha'],[1.2,'esperto']],parado:1,olha:[0,0]});
 c.faz(t,io(t/D),{p:[.4,5.6,8.4],a:[0,5.9,2],f:32},{p:[.2,5.7,7.4],a:[0,5.9,2],f:30},{abre:.6,foco:[0,6.1,2.4]})}}},{varre:1});
p(44,'Eu',({D})=>{const s=topo({raio:40}),y=s.y,q=B(s,PIPO);olhosTorre(s,.6);lampadaLuz(s,'#ffc46b',7,5,TX-1,y+4,TZ+6.4);const es=O.estatuaBronze(s,NINA,{x:0,z:2});lampadaLuz(s,'#ffc46b',10,8,2,3,7);
 return{s,f:(t,c)=>{es.userData.q.poe(t,{x:0,y:2.36,z:2,pose:'orgulho',cara:'esperto',parado:1});q.poe(t,{x:TX-2.2,y,z:TZ+4.2,ry:.9,pose:'idle',cara:'sorriso',olha:[.2,-.5]});
 c.faz(t,io(t/D),{p:[TX-9,y+3.8,TZ+8],a:[TX-2.2,y+2.8,TZ+4.2],f:40},{p:[TX-10,y+6,TZ+11],a:[0,2,4],f:46},{abre:.08,foco:[TX-2.2,y+3,TZ+4.2]})}}},{varre:1});
export const planos=()=>P;
export const SONS=[[4,'tossiu:',-.1,'tum',.3],[17,'tossiu.',-.2,'tum',.6],[18,'feia.',0,'tum',.4],[19,'parou.',0,'tum',.5],[23,'corri.',0,'vupt',.3],[28,'Tique.',0,'tum',.2],[38,'estátua',0,'vupt',.3]];
