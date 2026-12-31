// O CANAL QUE NINGUÉM SABE QUEM É (parte 1) — Nesta Cidade 0101-12 — mistério engraçado em 2 partes (ideia do Pietro: todo mundo grava "nesta cidade")
// Peças novas (motor3d/canal.js): celular com tela viva, tripe, celularMao, cadeiraBalanco, lanterna, sapo + chuvaSapos, guardaChuva, boloAndares, estatuaCoberta, ponteCai, telinhas;
// lugar novo: relogioDentro (a sala atrás do mostrador gigante da torre, com engrenagens, pêndulo e a boca de engrenagem que fala).
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as K from '/criaturas.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as Z from '/sombras.js';import * as H from '/chuva.js';import * as F from '/festa.js';import * as X from '/canal.js';
export const GANCHO='';
export const CHAVES='grava padeiro pão milhões vó fila cachorro late seguidor dark verdade ninguém rosto mão rouca seguinte segunda ponte caiu vazia sapo choveu live guarda-chuva prêmio bolo estátua queria nina detetives tosse três tossiu lauro gato rouco tique-taque atrasado relógio torre fechada vinte meia-noite subiu cento doze degraus medo celular tripé balanço balançando postar some olhou atrás lanterna enorme dentro pararam falou apaga luz vivo trezentas cidade embaixo amanhã';
const R=L.ELENCO26,PIPO=ELENCO.pipo,VO=ELENCO.vo,NINA=R.nina,PAD=R.padeiro,PREF=R.prefeito,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const LAURO={pele:'clara',cabelo:'calvo',cor:'grisalho',olho:'#4a3a2a',roupa:'sueter',camisa:'#4a7aa8',camisa2:'#e8dcc0',calca:'#4a4a5a',sapato:'#3a2a20',bigode:1,idade:1,oculos:1,semente:61};
const via=(t,D,c,A,Z0,o={})=>c.faz(t,io(t/D),A,Z0,{abre:.35,...o});
const N={nd:[90,520]},TX=-15,TZ=-27;
const V=new T.Vector3(),mao=(q,m='D')=>{q.raiz.updateMatrixWorld(true);q[m=='D'?'maoD':'maoE'].getWorldPosition(V);return[V.x,V.y,V.z]};
// PRAÇA com a torre do relógio ao fundo (de dia ou de noite) e povo gravando
const praca=(cl='dia',o={})=>{const nt=cl=='noite'||cl=='terror',s=cena(cl,{raio:o.raio||22,foco:o.foco||[0,2,0],nuvens:false,extra:{...N,...o.extra}});L.praca(s,{festa:o.festa??1,morros:0,leao:[9,-9.5],noite:nt});W.encosta(s,{prefZ:-30,noite:nt});
 s.torre=Z.torreRelogio(s,{x:TX,z:TZ});s.torre.userData.hora(...(o.hora||[10,10]));
 const n=o.povo??0;if(n){s.P=L.povinho(s,{n,pos:o.pos||(i=>{const u=i/(n-1);return[(u-.5)*24+.6*S(i*3),0,(o.povoZ||-4)-((i*7)%5)*1.1]}),ry:o.ry||(i=>.3*S(i*1.3)),pula:o.pula||(()=>0),bracos:2});s.tl=X.telinhas(s,s.P)}
 return s};
const ruaPad=(cl='manha',o={})=>{const s=cena(cl,{raio:16,foco:[0,2,-2],nuvens:false,extra:{...N,...o.extra}});L.padaria(s);W.encosta(s,{prefZ:-26,noite:cl=='noite'});return s};
// casa da vó com fila na porta
const casaVo=(o={})=>{const s=cena('manha',{raio:16,foco:[0,2,-1],nuvens:false,extra:N});W.encosta(s,{prefZ:-30});E.chao(s,'grama|#86c95c|#6db548',30);bloco(s,mat('#fff',{t:'ladrilho|#d9d2c6|#cbc3b5',rx:30,ry:1}),120,.2,3,0,0,3.4,.0);
 E.casa(s,0,-4,{cor:'#f7b7cf',w:9,h:5,d:6,varanda:1});E.porta(s,0,0,-.95,{cor:'#7a4526',w:1.8,h:3.4});E.janela(s,-3,2.4,-.96,{});E.janela(s,3,2.4,-.96,{});E.casa(s,-12,-6,{cor:'#9ac4d4'});E.casa(s,12,-6,{cor:'#ffd27a'});E.arvore(s,-7.4,-1,{s:1.1,semente:3});for(let i=0;i<6;i++)E.flor(s,-3+i*1.2,-.5,['#ffd23a','#ff6f91','#fff'][i%3]);
 if(o.fila){s.F=[...Array(o.fila)].map((_,i)=>B(s,figurante(70+i)))}return s};
// RIO com a ponte
const rio=(o={})=>{const s=cena(o.cl||'manha',{raio:26,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{prefZ:-60});const pt=X.ponteCai(s,{w:26,z:0,y:3.2});s.pt=pt;for(const a of[-1,1]){bloco(s,mat('#fff',{t:'grama|#7fc857|#6db548',rx:12,ry:30}),60,4.4,140,a*(13+30+3),-1.2,-20,.05)}
 for(let i=0;i<8;i++){const x=(i%2?1:-1)*(19+Math.floor(i/2)*6.4);const tr=E.arvore(s,x,-10-(i%3)*3,{s:1.1,semente:i+2,tipo:i%2?'bola':'pinho'});tr.position.y=3.2;const ca=E.casa(s,x+(i%2?1:-1)*2,-19,{cor:['#e8a27a','#d9c07a','#9ac4b4','#b9a2d8'][i%4],w:6,h:4.4});ca.position.y=3.2}
 if(o.povo){for(const a of[-1,1]){const P=L.povinho(s,{n:o.povo,pos:i=>[a*(17+(i%4)*1.3),3.2,-3+Math.floor(i/4)*1.6+.3*S(i)],ry:()=>-a*PI/2,bracos:2});X.telinhas(s,P)}}return s};
// QUARTO DO PIPO à noite (celular iluminando o rosto)
const quarto=()=>{const s=cena('dentronoite',{raio:9,foco:[0,2,0]});E.quarto(s,{noite:1,jan:[3],cort:'#5a63d8'});E.cama(s,0,-1.6,'#e0883a');E.estante(s,4.4,-4.6,{w:2.6});E.tapete(s,0,3,5,3,'#5a63d8','#ffd23a');lampadaLuz(s,'#7f9bff',5,9,3,5,-3);return s};
// TOPO DA TORRE (varanda), meia-noite, a cidade lá embaixo
const topo=(o={})=>{const s=praca('terror',{raio:o.raio||14,foco:[TX,24,TZ+3],hora:[0,0],povo:o.povo??0,povoZ:-2,pula:()=>0,extra:{nd:[40,320],exp:1.25}});s.torre.userData.hora(23,59);const y=s.torre.userData.topo;s.y=y;
 const tr=X.tripe(s,{s:.62});tr.position.set(TX-1.6,y,TZ+3.4);tr.rotation.y=.25;s.tr=tr;const cb=X.cadeiraBalanco(s);cb.position.set(TX+1.8,y,TZ+3.3);cb.rotation.y=-.3;s.cb=cb;lampadaLuz(s,'#ffc46b',o.luz??6,10,TX,y+4,TZ+6);return s};
// SALA DO RELÓGIO POR DENTRO
const dentro=(o={})=>{const s=cena('terrordentro',{raio:o.raio||12,foco:[0,5,-4],extra:{exp:1.2}});const r=X.relogioDentro(s,{luz:o.luz??1});s.r=r;return s};
const comLanterna=(q,i=40)=>{const la=X.lanterna(null,{i});q.pega(la,'D',0,-.35,.25,[-1.45,0,0]);return la};
const selfie=(q)=>X.celularMao(q,{});
const telaCel=(s,txt,o={})=>{const ce=X.celular(s,{s:o.s||4.2});ce.userData.tela(txt,o);ce.userData.luz(o.luz??2);return ce};
// ---------- 1 — abertura: close no Pipo gravando "nesta cidade" e a câmera se afasta (a praça inteira gravando)
p(1,0,({D,em})=>{const s=praca('manha',{povo:40}),q=B(s,PIPO),ce=selfie(q),tc=em(1,'cidade,',0,true);ce.userData.tela('',{rec:1,cena:'#7fc857'});return{s,f:(t,c,v)=>{const u=io((t-tc+.1)/1.6);q.poe(t,{x:0,z:4.2,ry:.1,pose:[[0,'idle'],[.25,'olharcel']],cara:[[0,'esperto'],[tc,'feliz']],fala:v,olha:[0,0]});
 c.faz(t,u,{p:[-.3,3.5,8.4],a:[0,3.4,4.2],f:32},{p:[1.4,5.6,19],a:[0,4.2,-3],f:43},{abre:lerp(.75,.22,u),foco:[0,3.4,4.6]})}}},{n:'abertura'});
p(1,'vídeo',({D})=>{const s=praca('manha',{povo:70,povoZ:-1}),Q=[11,12,13,14].map(k=>B(s,figurante(k))),C0=Q.map(q=>selfie(q));C0.forEach(c=>c.userData.tela('NESTA\nCIDADE',{rec:1,fs:30}));return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t+i*.3,{x:-6+i*4,z:3+(i%2)*1.2,ry:.3*S(i*2),pose:i%2?'andar':'olharcel',cara:'feliz'}));Q.forEach((q,i)=>{if(i%2)q.raiz.position.x+=t*.8});
 via(t,D,c,{p:[-8,7,20],a:[0,3,0],f:42},{p:[6,7.4,20],a:[0,3,-1],f:42},{foco:[0,3,3]})}}},{varre:1});
// 2 — o padeiro grava o pão
p(2,0,({D,em})=>{const s=ruaPad('manha'),q=B(s,PAD),ce=selfie(q),bj=H.bandeja(s,{n:0,s:1});const pa=[...Array(6)].map((_,i)=>bola(s,mat('#d89a4a',{roughness:.7}),.32,0,0,0,1.6,.8,1));ce.userData.tela('',{rec:1,cena:'#d89a4a'});
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.6,ry:.2,pose:'olharcel',cara:[[0,'sorriso'],[1,'rindo']]});q.bracoE.rotation.set(-1.3,0,.2);const m=mao(q,'E');pa.forEach((b,i)=>{const k=mola(t-.2-i*.15,3,.5);b.position.set(m[0]+.6+(i%3)*.55,m[1]+.15+.3*Math.floor(i/3),m[2]+.5);b.scale.setScalar(clamp(k,.01,1.2))});bj.position.set(m[0]+1.1,m[1]+.05,m[2]+.5);
  via(t,D,c,{p:[2.6,4.6,9],a:[.4,3.4,1.6],f:38},{p:[1.4,4.2,7.8],a:[.4,3.4,1.6],f:37},{foco:[.4,3.4,2]})}}},{varre:1});
p(2,'Quatro',({D})=>{const s=ruaPad('manha',{extra:{exp:1.05}}),ce=telaCel(s,'O PÃO SAI\nÀS SEIS',{num:'4 mi',fundo:'#c87a2a',fundo2:'#5a2a10',fs:30});ce.position.set(0,4.2,1.6);return{s,f:(t,c)=>{ce.rotation.set(.05*S(t*2),.12*S(t*1.3),0);const n=Math.floor(clamp(t/1.2)*4);ce.userData.tela('O PÃO SAI\nÀS SEIS',{num:['10 mil','300 mil','2 mi','4 mi'][n]||'4 mi',fundo:'#c87a2a',fundo2:'#5a2a10',fs:30,play:1});
 c.faz(t,io(t/D),{p:[1.4,2.4,9],a:[0,2.6,1.6],f:36},{p:[.6,2.2,7.4],a:[0,2.6,1.6],f:34},{abre:.6,foco:[0,2.6,1.8]})}}},{varre:1});
// 3 — a vó grava; fila na porta
p(3,0,({D})=>{const s=casaVo(),q=B(s,VO),ce=selfie(q);ce.userData.tela('',{rec:1,cena:'#f7b7cf'});return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:1.4,ry:.15,pose:[[0,'olharcel'],[1.6,'acenar']],cara:[[0,'triste'],[1.8,'esperto']]});via(t,D,c,{p:[-3.4,4.6,8.4],a:[0,3.6,1.4],f:36},{p:[-2.6,4.4,7.4],a:[0,3.7,1.4],f:35},{abre:.5,foco:[0,3.7,1.8]})}}},{varre:1});
p(3,'Tem',({D})=>{const s=casaVo({fila:9}),q=B(s,VO);return{s,f:(t,c)=>{q.poe(t,{x:0,z:.2,ry:.2,pose:'orgulho',cara:'esperto'});s.F.forEach((f,i)=>{const z=1.6+i*1.5+.3*S(i);f.poe(t+i*.2,{x:1.4+.3*S(i*2),z,ry:PI-.2,pose:i%3==0?'olharcel':i%3==1?'acenar':'idle',cara:'feliz',up:.06*Math.abs(S(t*4+i))})});
 via(t,D,c,{p:[12,8,22],a:[1,2.6,6],f:42},{p:[10,7,18],a:[.6,2.8,5],f:40},{foco:[1,2.6,4]})}}},{varre:1});
// 4 — o cachorro tem canal
p(4,0,({D,em})=>{const s=casaVo(),cao=H.cachorro(s,{s:1.5}),tr=X.tripe(s,{s:.5});tr.position.set(0,0,5.6);tr.rotation.y=PI;tr.userData.cel.userData.tela('',{rec:1,cena:'#d8954a'});const tl=em(4,'late.');
 return{s,f:(t,c)=>{const k=t>tl?Math.abs(S((t-tl)*14)):0;cao.position.set(0,.3*k,2.6);cao.rotation.set(-.2*k,0,0);cao.userData?.poe?.(t,1);tr.userData.rec(t);via(t,D,c,{p:[-3,3.4,10],a:[0,1.4,2.6],f:38},{p:[-1.6,2.6,8.6],a:[0,1.3,2.6],f:37},{foco:[0,1.4,2.6]})}}},{varre:1});
p(4,'Tem',({D})=>{const s=praca('dia',{povo:0}),q=B(s,PREF),ce=selfie(q);ce.userData.tela('',{num:'312',fundo:'#3a4a6a'});return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:.1,pose:'olharcel',cara:[[0,'neutro'],[.8,'triste']],lado:.04*S(t*1.4)});via(t,D,c,{p:[1.6,4.4,9.4],a:[0,3.6,3],f:36},{p:[.6,4.2,8.2],a:[0,3.7,3],f:35},{abre:.5,foco:[0,3.7,3.4]})}}},{varre:1});
// 5 — o maior canal é um canal dark (a cidade ao anoitecer, toda janela acesa de celular)
p(5,0,({D})=>{const s=cena('noite',{raio:70,foco:[0,0,-50],nuvens:false,extra:{nd:[120,600]}});W.vale(s,{noite:1});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-20,46,40],a:[0,0,-40],f:42},{p:[-6,40,30],a:[4,0,-50],f:40},{abre:.04,foco:[0,0,-40]})}}},{varre:2});
// 6 — Nesta Cidade de Verdade (tela preta, letra vermelha)
p(6,0,({D})=>{const s=quarto(),ce=telaCel(s,'NESTA CIDADE\nDE VERDADE',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:28,luz:3});ce.position.set(0,3.6,2);return{s,f:(t,c)=>{ce.rotation.set(0,.1*S(t),0);c.faz(t,io(t/D),{p:[0,3.4,9],a:[0,3.2,2],f:30},{p:[0,3.3,7.4],a:[0,3.2,2],f:28},{abre:.4,foco:[0,3.2,2]})}}},{varre:1});
// 7 — ninguém sabe quem grava; só uma voz rouca
p(7,0,({D})=>{const s=quarto(),q=B(s,PIPO),n=B(s,NINA),ce=X.celular(s,{s:1.3});ce.userData.tela('?',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:120});ce.userData.luz(4);return{s,f:(t,c)=>{q.poe(t,{x:-.8,z:.2,y:1.4,ry:.1,pose:'sentar',cara:'medo',olha:[.3,-.3]});n.poe(t,{x:.9,z:.2,y:1.4,ry:-.1,pose:'sentar',cara:'medo',olha:[-.3,-.3]});ce.position.set(0,2.5,1.9);ce.rotation.set(-.6,PI,0);
 via(t,D,c,{p:[.4,4.8,8.4],a:[0,3.4,0],f:38},{p:[0,4.2,7],a:[0,3.4,0],f:36},{abre:.45,foco:[0,3.6,.6]})}}},{varre:1});
p(7,'Só',({D})=>{const s=quarto(),ce=telaCel(s,'"...cof."',{fundo:'#0a0a0e',fundo2:'#000',cor:'#9aa0b0',fs:40,luz:3});ce.position.set(0,3.6,2);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[1,3.6,7.6],a:[0,3.5,2],f:30},{p:[.4,3.6,6.6],a:[0,3.5,2],f:26},{abre:.5,foco:[0,3.5,2]});c.bate(t-.9,.06)}}},{varre:1});
// 8 — tudo que ele posta acontece no dia seguinte (o calendário vira)
p(8,0,({D})=>{const s=praca('manha',{povo:0}),ce=telaCel(s,'AMANHÃ',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:44});return{s,f:(t,c)=>{const k=io(clamp(t/D));ce.position.set(0,3.6+.2*S(t*2),3);ce.rotation.y=.25*S(k*PI*2);c.faz(t,io(t/D),{p:[-1,4.2,12],a:[0,3.6,3],f:36},{p:[1,3.8,10],a:[0,3.6,3],f:34},{abre:.3,foco:[0,3.6,3]})}}},{varre:1});
// 9 — segunda: a ponte cai amanhã
p(9,0,({D})=>{const s=rio(),ce=telaCel(s,'NESTA CIDADE,\nA PONTE\nCAI AMANHÃ',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:26,luz:1.5});ce.position.set(0,8.6,14);return{s,f:(t,c)=>{ce.rotation.set(0,.1,0);c.faz(t,io(t/D),{p:[-.6,8.8,24],a:[0,7.6,8],f:40},{p:[.4,8.6,22.4],a:[0,7.6,8],f:38},{abre:.18,foco:[0,8.6,14]})}}},{varre:1});
// 10 — terça: a ponte caiu, vazia; todo mundo tinha visto
p(10,0,({D})=>{const s=rio({povo:12});return{s,f:(t,c)=>{const k=clamp((t-.3)/1.4);s.pt.userData.poe(k);c.bate(t-.4,.25);c.faz(t,io(t/D),{p:[0,8,30],a:[0,2,0],f:40},{p:[3,10,32],a:[0,1.5,0],f:42},{abre:.1,foco:[0,2,0]})}}},{varre:1});
p(10,'Todo',({D})=>{const s=rio({povo:16});s.pt.userData.poe(1);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-4,14,26],a:[14,4,0],f:42},{p:[-8,13,24],a:[14,4,0],f:42},{abre:.12,foco:[18,4,0]})}}},{varre:1});
// 11 — terça à noite: amanhã chove sapo
p(11,0,({D})=>{const s=quarto(),q=B(s,PIPO),ce=X.celular(s,{s:1.3});ce.userData.tela('AMANHÃ\nCHOVE\nSAPO',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:40});ce.userData.luz(4);return{s,f:(t,c)=>{q.poe(t,{x:0,z:.4,y:1.4,ry:0,pose:'sentar',cara:[[0,'neutro'],[1,'susto']],olha:[0,-.3]});ce.position.set(0,2.7,2.4);ce.rotation.set(-.15,0,0);
 c.faz(t,io(t/D),{p:[.3,3.8,8.2],a:[0,3.4,1.6],f:34},{p:[.1,3.7,7.2],a:[0,3.4,1.6],f:32},{abre:.4,foco:[0,3.2,1.8]})}}},{varre:1});
// 12 — quarta: choveu sapo; o padeiro fez live de guarda-chuva
p(12,0,({D})=>{const s=praca('chuva',{povo:0}),ch=X.chuvaSapos(s,{n:70,w:26,d:16,z:0});return{s,f:(t,c)=>{ch(t+3);c.faz(t,io(t/D),{p:[-2,3,16],a:[0,4,0],f:40},{p:[1,2.4,14],a:[0,6,0],f:42},{abre:.15,foco:[0,3,2]})}}},{varre:1});
p(12,'padeiro',({D})=>{const s=praca('chuva',{povo:0}),ch=X.chuvaSapos(s,{n:40,w:14,d:10,z:2}),q=B(s,PAD),ce=selfie(q),gc=X.guardaChuva(null,{s:1.1});s.add(gc);ce.userData.tela('',{aovivo:1,cena:'#5fc04a'});return{s,f:(t,c)=>{ch(t+5);q.poe(t,{x:0,z:3,ry:.15,pose:'olharcel',cara:'rindo'});gc.position.set(-1.4,0,2.4);gc.rotation.z=-.25;
 via(t,D,c,{p:[1.8,4.4,11],a:[0,3.6,3],f:38},{p:[.8,4.2,9.6],a:[0,3.8,3],f:37},{foco:[0,3.6,3.4]})}}},{varre:1});
// 13 — o prefeito oferece um prêmio
p(13,0,({D})=>{const s=praca('dia',{povo:50,povoZ:2,ry:()=>PI}),q=B(s,PREF);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:-11.6,y:1.4,ry:0,pose:[[0,'idle'],[.5,'apontar'],[1.6,'orgulho']],cara:'esperto',olha:[0,-.2]});c.faz(t,io(t/D),{p:[2,4,-1],a:[0,4.6,-11.6],f:38},{p:[-1,3.6,-3],a:[0,4.8,-11.6],f:38},{abre:.25,foco:[0,4.6,-11.6]})}}},{varre:1});
// 14 — bolo de três andares e uma estátua
p(14,0,({D})=>{const s=praca('dia',{povo:30,povoZ:-2}),bo=X.boloAndares(s,{s:1.3}),ca=grupo(s,0,0,3);bloco(ca,mat('#e8dcc4'),3.8,.4,3.8,0,.6,0,.06);for(const x of[-1.5,1.5])for(const z of[-1.5,1.5])cil(ca,mat('#3a3440'),.3,.3,.2,x,.3,z,12).rotation.z=PI/2;
 return{s,f:(t,c)=>{const x=lerp(-6,0,io(clamp(t/1.1)));ca.position.x=x;bo.position.set(x,1,3);bo.scale.y=1.3*(1+.05*S(t*12)*(1-clamp(t/1.1)));via(t,D,c,{p:[-4,4,12],a:[x,2.6,3],f:40},{p:[2,4.6,11],a:[0,2.8,3],f:40},{foco:[x,2.6,3]})}}},{varre:1});
p(14,'estátua',({D})=>{const s=praca('dia',{povo:24,povoZ:-3}),es=X.estatuaCoberta(s,{s:1.1});es.position.set(0,0,2);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-1,1.2,10],a:[0,4,2],f:38},{p:[1,1,9],a:[0,4.6,2],f:40},{abre:.15,foco:[0,4,2]})}}},{varre:1});
// 15 — eu queria a estátua
p(15,0,({D})=>{const s=praca('tarde',{povo:20,povoZ:-6}),es=X.estatuaCoberta(s,{s:1.1}),q=B(s,PIPO);es.position.set(0,0,2);es.children.forEach(o=>{if(o.geometry?.type=='ConeGeometry'||o.geometry?.type=='SphereGeometry'||o.geometry?.type=='BoxGeometry'&&o.position.y>2.5)o.visible=false});
 return{s,f:(t,c)=>{const k=mola(t,2.6,.5);q.poe(t,{x:0,z:2,y:1.95,ry:0,pose:'orgulho',cara:'esperto',sq:-.05*clamp(k)});via(t,D,c,{p:[-1.4,3,9],a:[0,4.4,2],f:38},{p:[-.6,2.6,8],a:[0,4.6,2],f:38},{foco:[0,4.4,2.4]})}}},{varre:1});
// 16 — eu e a Nina viramos detetives
p(16,0,({D})=>{const s=praca('tarde',{povo:0}),q=B(s,PIPO),n=B(s,NINA),la=comLanterna(n,0),lu=F.lenco?null:null;return{s,f:(t,c)=>{const z=lerp(-1,3,io(t/D));q.poe(t,{x:-1,z,ry:0,pose:'andar',cara:'decidido'});n.poe(t,{x:1,z,ry:0,pose:'andar',cara:'decidido',fase:.5});
 c.faz(t,io(t/D),{p:[0,1.6,12],a:[0,2.8,0],f:38},{p:[0,2,10],a:[0,3,2],f:38},{abre:.3,foco:[0,3,z]})}}},{varre:1});
// 17 — primeira pista: a voz rouca sempre tosse, às três da tarde
p(17,0,({D})=>{const s=praca('tarde',{povo:0}),q=B(s,PIPO),n=B(s,NINA),ce=X.celular(s,{s:1.4});ce.userData.tela('"...cof, cof."',{fundo:'#0a0a0e',fundo2:'#000',cor:'#9aa0b0',fs:30});return{s,f:(t,c)=>{q.poe(t,{x:-.8,z:3,ry:.3,pose:'olharcel',cara:'esperto'});n.poe(t,{x:.8,z:3,ry:-.3,pose:'pensar',cara:'duvida'});const m=mao(q,'D');ce.position.set(m[0]+.1,m[1]+.4,m[2]+.4);ce.rotation.set(0,.5,0);
 via(t,D,c,{p:[.6,4.4,11.4],a:[0,3.4,3],f:38},{p:[0,4.2,10.4],a:[0,3.4,3],f:37},{abre:.45,foco:[0,3.4,3.4]})}}},{varre:1});
p(17,'Às',({D})=>{const s=praca('tarde',{hora:[15,0]});return{s,f:(t,c)=>{s.torre.userData.hora(14,59+clamp(t/.5));c.faz(t,io(t/D),{p:[TX+1,27,TZ+12],a:[TX,25,TZ],f:32},{p:[TX+.5,26.4,TZ+9],a:[TX,25,TZ],f:28},{abre:.1,foco:[TX,25,TZ+2]})}}},{varre:1});
// 18 — rodamos a cidade às três, escutando
p(18,0,({D})=>{const s=ruaPad('tarde'),q=B(s,PIPO),n=B(s,NINA);return{s,f:(t,c)=>{const x=lerp(-5,3,t/D);q.poe(t,{x,z:2.4,ry:PI/2,pose:'andar',cara:'esperto'});n.poe(t,{x:x-1.6,z:2,ry:PI/2,pose:'andar',cara:'decidido',fase:.4});for(const b of[q,n]){b.bracoD.rotation.set(-2.6,0,-.3)}
 via(t,D,c,{p:[x-2,4.2,12],a:[x,2.8,2],f:40},{p:[x+1,4,11],a:[x,2.8,2],f:40},{foco:[x,2.8,2.2]})}}},{varre:1});
// 19 — tossiu o padeiro, o seu Lauro, um gato
const tosse=(o)=>({D})=>{const s=o.s(),q=o.gato?null:B(s,o.q),g=o.gato?F.gato(s,{s:1.6}):null;return{s,f:(t,c)=>{const k=Math.abs(S(t*9))*clamp(t-.15)*(t<1?1:0);if(q){q.poe(t,{x:0,z:2,ry:.2,pose:k>.1?'rosto':'idle',cara:'vergonha',sq:.06*k});}else{g.position.set(0,0,2.6);g.rotation.set(-.15*k,.4,0);g.scale.y=1.6*(1-.08*k)}
 via(t,D,c,o.A,o.B,{foco:o.B.a})}}};
p(19,0,tosse({s:()=>ruaPad('tarde'),q:PAD,A:{p:[1.4,4.2,8.6],a:[0,3.5,2],f:36},B:{p:[.6,4,7.6],a:[0,3.5,2],f:35}}),{varre:1});
p(19,'seu',tosse({s:()=>casaVo(),q:LAURO,A:{p:[-1.4,4.2,8.6],a:[0,3.4,2],f:36},B:{p:[-.6,4,7.6],a:[0,3.4,2],f:35}}),{varre:1});
p(19,'gato.',tosse({s:()=>casaVo(),gato:1,A:{p:[2.4,3,10],a:[0,1.2,2.6],f:36},B:{p:[1.4,2.6,9],a:[0,1.2,2.6],f:35}}),{varre:1});
// 20 — nenhum era rouco
p(20,0,({D})=>{const s=ruaPad('tarde'),q=B(s,PIPO),n=B(s,NINA);return{s,f:(t,c)=>{q.poe(t,{x:-.8,z:2.4,ry:.2,pose:'triste',cara:'triste',sq:.04*io(t/D)});n.poe(t,{x:.8,z:2.4,ry:-.2,pose:'triste',cara:'triste'});via(t,D,c,{p:[0,3.4,8],a:[0,3,2.4],f:36},{p:[0,3.8,9],a:[0,3,2.4],f:37},{foco:[0,3,2.6]})}}},{varre:1});
// 21 — segunda pista: um tique-taque no fundo
p(21,0,({D})=>{const s=quarto(),q=B(s,PIPO),n=B(s,NINA),ce=X.celular(null,{s:.9});ce.userData.tela('"...tic... tac..."',{fundo:'#0a0a0e',cor:'#9aa0b0',fs:24});q.pega(ce,'D',0,-.4,.1,[0,PI/2,0]);return{s,f:(t,c)=>{q.poe(t,{x:-.6,z:1.6,ry:.2,pose:'telefone',cara:'esperto',olha:[.3,0]});n.poe(t,{x:.9,z:1.8,ry:-.4,pose:'idle',cara:'duvida',olha:[-.6,0]});n.raiz.rotation.z=-.08;
 via(t,D,c,{p:[.4,4,8],a:[0,3.4,1.6],f:36},{p:[0,3.9,7],a:[0,3.4,1.6],f:35},{abre:.45,foco:[0,3.5,2]})}}},{varre:1});
// 22 — um tique-taque atrasado, de relógio velho (o ponteiro volta)
p(22,0,({D})=>{const s=cena('dentro',{raio:8,foco:[0,4,-3]});E.quarto(s,{parede:'papel|#e8d8b8|#d6c4a0'});const r=L.relogio(s,-2.2,4.4,-5.3,1.6);return{s,f:(t,c)=>{const m=Math.floor(t*1.5)%2?14:15;r.userData.hora(3,m+(t%.66)*.4);c.faz(t,io(t/D),{p:[-2.2,4.4,3],a:[-2.2,4.4,-5.3],f:34},{p:[-2.2,4.4,1],a:[-2.2,4.4,-5.3],f:30},{abre:.25,foco:[-2.2,4.4,-5.3]})}}},{varre:1});
// 23 — só um relógio atrasa: o da torre
p(23,0,({D})=>{const s=praca('tarde',{povo:0,hora:[15,0]}),q=B(s,PIPO),n=B(s,NINA);return{s,f:(t,c)=>{q.poe(t,{x:-.6,z:4,ry:.5,pose:[[0,'pensar'],[1.4,'apontar']],cara:[[0,'duvida'],[1.3,'esperto']]});n.poe(t,{x:2.2,z:3.6,ry:-.3,pose:'idle',cara:'duvida'});s.torre.userData.hora(14,52);
 via(t,D,c,{p:[1,3.4,13],a:[0,3.6,4],f:38},{p:[.4,3.6,12],a:[-1,4,3],f:38},{foco:[0,3.4,4]})}}},{varre:1});
p(23,'O',({D})=>{const s=praca('tarde',{povo:0});s.torre.userData.hora(14,52);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+10,3,TZ+26],a:[TX,12,TZ],f:40},{p:[TX+8,3.4,TZ+22],a:[TX,22,TZ],f:42},{abre:.1,foco:[TX,14,TZ]})}}},{varre:1});
// 24 — a torre tá fechada há vinte anos (porta com tábuas e corrente)
p(24,0,({D})=>{const s=praca('tarde',{povo:0}),g=grupo(s,TX,0,TZ+2.75);bloco(g,mat('#5a3a26'),2,3.6,.2,0,0,0,.05);for(const[a,y]of[[.5,1],[-.5,2.2],[.3,3]]){const b=bloco(g,mat('#fff',{t:'tabua|#9a6a3a|#7a4a26'}),2.6,.35,.12,0,y,.16,.02);b.rotation.z=a}
 const co=tubo(g,mat('#8a8a96',{metalness:.7}),[[-.9,1.8,.3],[-.3,1.4,.35],[.3,1.4,.35],[.9,1.8,.3]],.06,20);bloco(g,mat('#c89a3a',{metalness:.6}),.35,.45,.15,0,1.15,.4,.04);E.planta?.(s,TX+1.6,TZ+3.3,1.2);
 return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+3,2.4,TZ+9],a:[TX,2,TZ+2.7],f:36},{p:[TX+1.6,2.2,TZ+7],a:[TX,2,TZ+2.7],f:34},{abre:.25,foco:[TX,2,TZ+2.7]})}}},{varre:1});
// 25 — meia-noite, subimos pela escada de incêndio (a escada de fora da torre)
p(25,0,({D})=>{const s=praca('terror',{povo:0,hora:[0,0]});s.torre.userData.hora(23,59);return{s,f:(t,c)=>{s.torre.userData.hora(t<.6?23:0,t<.6?59:0);c.faz(t,io(t/D),{p:[TX-2,14,TZ+18],a:[TX,24,TZ],f:36},{p:[TX-1,18,TZ+14],a:[TX,25,TZ],f:32},{abre:.1,foco:[TX,25,TZ+2]})}}},{varre:2});
const fora=(d,k=8,dy=2,da=0)=>{const a=Math.atan2(d.z-TZ,d.x-TX)+da;return[TX+C(a)*(3.65+k),d.y+dy,TZ+S(a)*(3.65+k)]};
const sobe=(i0,i1,k0,k1,o={})=>({D})=>{const s=praca('terror',{povo:0,hora:[0,1]}),q=B(s,PIPO),n=B(s,NINA),tw=s.torre.userData,la=comLanterna(q,20);const lp=lampadaLuz(s,'#ffc46b',8,10,0,0,0);return{s,f:(t,c,v)=>{const i=lerp(i0,i1,t/D),d0=tw.degrau(i),e0=tw.degrau(i-2.2),d=d0,e=e0;
 q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry+PI,pose:'andar',cara:'decidido'});n.poe(t,{x:e.x,y:e.y,z:e.z,ry:e.ry+PI,pose:'andar',cara:o.nc||'medo',fala:o.nf?v:0,fase:.4});const P0=o.frente?fora(e,6.4,2.4,.32):o.fix?o.fix[0]:fora(d,k0[0],k0[1],k0[2]||0),P1=o.frente?fora(e,6,2.4,.3):o.fix?o.fix[1]:fora(d,k1[0],k1[1],k1[2]||0);lp.position.set((P0[0]+d.x)/2,d.y+3,(P0[2]+d.z)/2);
 const A=o.nf?e:d;c.faz(t,io(t/D),{p:P0,a:[A.x,A.y+2.4,A.z],f:o.f||40},{p:P1,a:[A.x,A.y+2.4,A.z],f:o.f||40},{abre:.25,foco:[A.x,A.y+2.4,A.z]})}}};
p(25,'subiu',sobe(1,9,null,null,{fix:[[TX-9.6,5,TZ+6.6],[TX-9,6.4,TZ+5.4]]}),{varre:1});
// 26 — cento e doze degraus; a Nina contou em voz alta
p(26,0,sobe(40,70,[12,10,-.1],[14,13,.1],{f:44}),{varre:2});
p(26,'Nina',sobe(80,90,null,null,{f:36,nf:1,frente:1}),{varre:1});
// 27 — lá em cima: um celular no tripé, filmando a cidade inteira
p(27,0,({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,25);s.tr.userData.cel.userData.tela('',{rec:1,cena:'#2a3a4a'});return{s,f:(t,c)=>{s.tr.userData.rec(t);s.cb.userData.poe(t,.18);const z=lerp(TZ+1.2,TZ+2.2,io(t/D));q.poe(t,{x:TX+.6,y,z,ry:PI*.85,pose:'andar',cara:'susto'});n.poe(t,{x:TX-.4,y,z:z-.6,ry:PI*.9,pose:'andar',cara:'medo'});
 c.faz(t,io(t/D),{p:[TX+.4,y+3.6,TZ+9.4],a:[TX,y+2.4,TZ+2.6],f:38},{p:[TX-.4,y+3.2,TZ+8.6],a:[TX-.6,y+2.6,TZ+2.8],f:36},{abre:.3,foco:[TX-.6,y+2.4,TZ+3]})}}},{varre:1});
p(27,'filmando',({D})=>{const s=topo({raio:40,povo:60}),y=s.y;s.tr.userData.cel.userData.tela('',{rec:1,cena:'#2a3a4a'});return{s,f:(t,c)=>{s.tr.userData.rec(t);c.faz(t,io(t/D),{p:[TX-1.4,y+3.3,TZ+2.6],a:[0,2,4],f:36},{p:[TX-1.5,y+3.7,TZ+2.4],a:[0,2,0],f:44},{abre:.03,foco:[TX-1.6,y+2.8,TZ+3.4]})}}},{varre:1});
// 28 — do lado, uma cadeira de balanço, ainda balançando
p(28,0,({D})=>{const s=topo({luz:4}),y=s.y;return{s,f:(t,c)=>{s.cb.userData.poe(t,.24*Math.exp(-t*.15));c.faz(t,io(t/D),{p:[TX+3.6,y+2.6,TZ+7.6],a:[TX+1.8,y+1.4,TZ+3.3],f:36},{p:[TX+2.8,y+2.2,TZ+6.4],a:[TX+1.8,y+1.4,TZ+3.3],f:34},{abre:.35,foco:[TX+1.8,y+1.4,TZ+3.3]})}}},{varre:1});
p(28,'Ainda',({D})=>{const s=topo({luz:4}),y=s.y;return{s,f:(t,c)=>{s.cb.userData.poe(t+1,.22);c.faz(t,io(t/D),{p:[TX+.6,y+2,TZ+7],a:[TX+1.8,y+1,TZ+3.3],f:32},{p:[TX+1,y+1.8,TZ+6.2],a:[TX+1.8,y+1,TZ+3.3],f:30},{abre:.5,foco:[TX+1.8,y+1,TZ+3.3]})}}},{varre:1});
// 29 — na tela, um vídeo pronto pra postar
p(29,0,({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),la=comLanterna(q,10);const ce=s.tr.userData.cel;ce.userData.tela('',{play:1,fundo:'#0a0a0e',fundo2:'#000'});ce.userData.luz(3);return{s,f:(t,c)=>{s.cb.userData.poe(t,.16);q.poe(t,{x:TX-1.0,y,z:TZ+2.5,ry:-.4,pose:'idle',cara:'duvida',olha:[0,.1]});
 c.faz(t,io(t/D),{p:[TX+1.6,y+3.4,TZ+6.6],a:[TX-1.3,y+3.1,TZ+3],f:34},{p:[TX+1.2,y+3.3,TZ+6],a:[TX-1.3,y+3.1,TZ+3],f:32},{abre:.45,foco:[TX-1.6,y+2.8,TZ+3]})}}},{varre:1});
// 30 — "nesta cidade, amanhã, o Pipo some."
p(30,0,({D})=>{const s=topo(),ce=telaCel(s,'NESTA CIDADE,\nAMANHÃ,\nO PIPO SOME.',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:26,play:1,luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{ce.rotation.set(0,.05*S(t),0);c.faz(t,io(t/D),{p:[TX-1.6,s.y+4,TZ+12],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.6,s.y+4,TZ+10.6],a:[TX-1.6,s.y+4,TZ+5],f:26},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
p(30,'Pipo',({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),la=comLanterna(q,0);lampadaLuz(s,'#ff6a7a',6,5,TX-1.5,y+3.2,TZ+5.2);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.5,y,z:TZ+3.2,ry:0,pose:'idle',cara:'susto',olha:[0,-.1],sq:.05*mola(t,3,.4)});
 c.faz(t,io(t/D),{p:[TX-1.5,y+3.5,TZ+9],a:[TX-1.5,y+3.4,TZ+3.2],f:34},{p:[TX-1.5,y+3.5,TZ+7.2],a:[TX-1.5,y+3.4,TZ+3.2],f:30},{abre:.6,foco:[TX-1.5,y+3.4,TZ+3.6]})}}},{varre:1});
// 31 — a Nina me olhou; eu olhei a Nina
p(31,0,({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),n=B(s,NINA);lampadaLuz(s,'#7f9bff',6,6,TX,y+3.6,TZ+5);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.9,y,z:TZ+3.2,ry:.25,pose:'idle',cara:'susto',olha:[.2,0]});n.poe(t,{x:TX-.2,y,z:TZ+3.2,ry:-.1-clamp(t*2)*.3,pose:'idle',cara:'medo',olha:[-.6,0]});
 c.faz(t,io(t/D),{p:[TX+.4,y+3.5,TZ+10],a:[TX-.6,y+3.3,TZ+3.2],f:36},{p:[TX+.1,y+3.5,TZ+9.2],a:[TX-.6,y+3.3,TZ+3.2],f:34},{abre:.55,foco:[TX-.2,y+3.3,TZ+3.4]})}}},{varre:1});
p(31,'Eu',({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),n=B(s,NINA);lampadaLuz(s,'#7f9bff',6,6,TX-2,y+3.6,TZ+5);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.9,y,z:TZ+3.2,ry:.1+clamp(t*2)*.3,pose:'idle',cara:'medo',olha:[.6,0]});n.poe(t,{x:TX-.2,y,z:TZ+3.2,ry:-.4,pose:'idle',cara:'medo',olha:[-.3,0]});
 c.faz(t,io(t/D),{p:[TX-2.6,y+3.5,TZ+10],a:[TX-1.4,y+3.3,TZ+3.2],f:36},{p:[TX-2.3,y+3.5,TZ+9.2],a:[TX-1.4,y+3.3,TZ+3.2],f:34},{abre:.55,foco:[TX-1.9,y+3.3,TZ+3.4]})}}},{varre:1});
// 32 — aí, atrás da gente, alguém tossiu (câmera atrás deles, no escuro da cabine)
p(32,0,({D})=>{const s=topo({luz:3}),y=s.y,q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,0);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.6,y,z:TZ+3.3,ry:0,pose:'idle',cara:'medo'});n.poe(t,{x:TX-.2,y,z:TZ+3.3,ry:0,pose:'idle',cara:'medo'});c.bate(t-1.3,.08);
 c.faz(t,io(t/D),{p:[TX-10,y+3.8,TZ+8],a:[TX-.4,y+2.8,TZ+2.2],f:38},{p:[TX-9.4,y+3.7,TZ+7.6],a:[TX-.4,y+2.8,TZ+2.2],f:37},{abre:.3,foco:[TX-.9,y+2.8,TZ+3.3]})}}},{varre:1});
// 33 — uma tosse rouca, igualzinha à dos vídeos
p(33,0,({D})=>{const s=topo({luz:4}),y=s.y,q=B(s,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.6,y,z:TZ+3.3,ry:0,pose:'idle',cara:[[0,'medo'],[.9,'susto']],olha:[-.8,0],sq:.03*S(t*30)});c.faz(t,io(t/D),{p:[TX-1.2,y+3.6,TZ+8.6],a:[TX-1.6,y+3.45,TZ+3.3],f:32},{p:[TX-1.4,y+3.6,TZ+7.8],a:[TX-1.6,y+3.45,TZ+3.3],f:30},{abre:.65,foco:[TX-1.6,y+3.5,TZ+3.6]})}}},{varre:1});
// 34 — virei com a lanterna
p(34,0,({D})=>{const s=topo({luz:2}),y=s.y,q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,60);return{s,f:(t,c)=>{const k=io(clamp(t/.5));q.poe(t,{x:TX-1.6,y,z:TZ+3.3,ry:lerp(0,PI,k),pose:'apontar',cara:'medo'});n.poe(t,{x:TX-.2,y,z:TZ+3.4,ry:lerp(0,PI-.3,io(clamp((t-.2)/.5))),pose:'idle',cara:'medo'});
 c.faz(t,io(t/D),{p:[TX+2.4,y+4.8,TZ+9],a:[TX-1,y+2.8,TZ+2],f:38},{p:[TX+1.8,y+4.6,TZ+8.4],a:[TX-1,y+2.8,TZ+1.6],f:36},{abre:.3,foco:[TX-1,y+2.8,TZ+3]})}}},{varre:1});
// 35 — não tinha ninguém. Só o relógio, enorme, por dentro
p(35,0,({D})=>{const s=dentro({luz:.4}),q=B(s,PIPO),la=comLanterna(q,70);return{s,f:(t,c)=>{s.r.userData.poe(t,{hora:[11,58],gira:1});q.poe(t,{x:0,z:5,ry:PI+.5*S(t*1.6),pose:'apontar',cara:'medo'});c.faz(t,io(t/D),{p:[1.6,4.6,11],a:[0,3.6,2],f:40},{p:[.6,4.2,10],a:[0,4,0],f:40},{abre:.25,foco:[0,3.6,4]})}}},{varre:1});
p(35,'Só',({D})=>{const s=dentro(),q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,30);return{s,f:(t,c)=>{s.r.userData.poe(t,{hora:[11,58]});q.poe(t,{x:-.8,z:4,ry:PI,pose:'idle',cara:'susto'});n.poe(t,{x:.8,z:4.2,ry:PI,pose:'idle',cara:'medo'});c.faz(t,io(t/D),{p:[0,1.4,12.4],a:[0,6,-6],f:40},{p:[0,2,15],a:[0,7,-8],f:44},{abre:.08,foco:[0,4,0]})}}},{varre:1});
// 36 — os ponteiros pararam
p(36,0,({D})=>{const s=dentro();return{s,f:(t,c)=>{const k=clamp(1-t/.5);s.r.userData.poe(t*k+.5*(1-k),{hora:[11,58+clamp(t/.4)],gira:k,pend:k});c.faz(t,io(t/D),{p:[2.4,6.8,8],a:[0,7.4,-9],f:52},{p:[2,7,6],a:[0,7.4,-9],f:50},{abre:.2,foco:[0,7.6,-9]})}}},{varre:1});
// 37 — e o relógio falou: apaga essa luz, menino
p(37,0,({D,em})=>{const s=dentro({luz:.8}),q=B(s,PIPO),n=B(s,NINA),la=comLanterna(q,30);const ta=em(37,'apaga');return{s,f:(t,c,v)=>{const ol=io(clamp((t-.2)/.4));s.r.userData.poe(0,{hora:[11,59],gira:0,pend:0,olho:ol,fala:t>.9?v*1.2:0});q.poe(t,{x:-.8,z:4,ry:PI,pose:'idle',cara:'susto',sq:-.04*ol});n.poe(t,{x:.8,z:4.2,ry:PI,pose:'idle',cara:'medo'});
 c.faz(t,io(t/D),{p:[2,3,13],a:[0,6.4,-6],f:40},{p:[1,3.4,11],a:[0,6.6,-7],f:38},{abre:.12,foco:[0,6,-6]})}}},{varre:1});
p(37,'apaga',({D})=>{const s=dentro({luz:.8});return{s,f:(t,c,v)=>{s.r.userData.poe(0,{hora:[11,59],gira:0,pend:0,olho:1,fala:v*1.2});c.faz(t,io(t/D),{p:[1.6,7.2,4],a:[0,7.8,-9],f:46},{p:[1.3,7.3,2.6],a:[0,7.8,-9],f:44},{abre:.25,foco:[0,6.6,-8.4]})}}});
// 38 — que a gente tá ao vivo (no tripé, a luz vermelha acende)
p(38,0,({D})=>{const s=topo({luz:4}),y=s.y,ce=s.tr.userData.cel;ce.userData.tela('',{aovivo:1,fundo:'#2a0a10',fundo2:'#000'});ce.userData.luz(4);return{s,f:(t,c)=>{s.tr.userData.rec(t*2);c.faz(t,io(t/D),{p:[TX-1.3,y+3.3,TZ+5.6],a:[TX-1.6,y+3.1,TZ+3.4],f:30},{p:[TX-1.4,y+3.3,TZ+4.9],a:[TX-1.6,y+3.1,TZ+3.4],f:26},{abre:.5,foco:[TX-1.6,y+3.1,TZ+3.4]})}}},{varre:1});
// 39 — o maior canal dark da cidade era a torre (por fora, os olhos acesos no mostrador)
const olhosTorre=(s,k=1)=>{const y=s.torre.userData.topo;for(const x of[-.45,.45]){const o=bola(s,luzm('#ffe7a0',3*k),.2,TX+x,y+2.55,TZ+2.58,1,.75,.4)}lampadaLuz(s,'#ffe7a0',8*k,10,TX,y+3,TZ+4)};
p(39,0,({D})=>{const s=praca('terror',{povo:0,raio:40,foco:[TX,24,TZ]});s.torre.userData.hora(11,59);olhosTorre(s);return{s,f:(t,c)=>{const a=lerp(-.5,.4,io(t/D));c.faz(t,io(t/D),{p:[TX+S(a)*26,18,TZ+C(a)*26],a:[TX,25,TZ],f:38},{p:[TX+S(a)*24,20,TZ+C(a)*24],a:[TX,25.5,TZ],f:36},{abre:.05,foco:[TX,25,TZ]})}}},{varre:1});
// 40 — ao vivo, trezentas mil pessoas assistindo
p(40,0,({D})=>{const s=topo(),ce=telaCel(s,'',{aovivo:1,num:'300 mil',fundo:'#2a0a10',fundo2:'#000',luz:2});ce.position.set(TX-1.6,s.y+4,TZ+5);return{s,f:(t,c)=>{const n=Math.floor(clamp(t/1.6)*5);ce.userData.tela('ASSISTINDO',{fs:30,aovivo:1,num:['12 mil','80 mil','150 mil','240 mil','300 mil','300 mil'][n],fundo:'#2a0a10',fundo2:'#000'});
 c.faz(t,io(t/D),{p:[TX-1.4,s.y+4,TZ+13],a:[TX-1.6,s.y+4,TZ+5],f:30},{p:[TX-1.5,s.y+4,TZ+12],a:[TX-1.6,s.y+4,TZ+5],f:28},{abre:.4,foco:[TX-1.6,s.y+4,TZ+5]})}}},{varre:1});
p(40,'trezentas',({D})=>{const s=topo(),y=s.y,q=B(s,PIPO),n=B(s,NINA);lampadaLuz(s,'#ff5a6a',8,6,TX-.9,y+3.6,TZ+5.4);return{s,f:(t,c)=>{q.poe(t,{x:TX-1.6,y,z:TZ+3.3,ry:0,pose:'idle',cara:'susto',olha:[.2,-.1]});n.poe(t,{x:TX-.2,y,z:TZ+3.3,ry:0,pose:'rosto',cara:'medo'});
 c.faz(t,io(t/D),{p:[TX-.9,y+3.4,TZ+8],a:[TX-.9,y+3.3,TZ+3.3],f:36},{p:[TX-.9,y+3.4,TZ+7],a:[TX-.9,y+3.3,TZ+3.3],f:33},{abre:.55,foco:[TX-.9,y+3.3,TZ+3.5]})}}},{varre:1});
// 41 — lá embaixo, a cidade inteira olhava pra cima, com o celular na mão
p(41,0,({D})=>{const s=praca('terror',{povo:0,raio:40,foco:[0,0,0]});olhosTorre(s,.6);const Pv=L.povinho(s,{n:260,pos:i=>[(i%26-12.5)*1.25+.3*S(i*3),0,6-Math.floor(i/26)*1.5],ry:i=>PI+.6+.1*S(i),bracos:2});X.telinhas(s,Pv,{alto:0});const y=s.torre.userData.topo;
 return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[TX+.4,y+4.6,TZ+4.6],a:[0,0,2],f:40},{p:[TX+.4,y+6.4,TZ+4],a:[2,0,4],f:44},{abre:.04,foco:[0,0,2]})}}},{varre:1});
p(41,'celular',({D})=>{const s=praca('terror',{povo:0,foco:[0,3,2]}),Q=[81,82,83,84,85].map(k=>B(s,figurante(k))),C0=Q.map(q=>X.celularMao(q,{selfie:0}));C0.forEach(c=>{c.userData.tela('',{aovivo:1,fundo:'#2a0a10'});c.userData.luz(1.5)});lampadaLuz(s,'#9ab0ff',10,12,0,4,6);
 return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t,{x:-4+i*2,z:2+(i%2)*.8,ry:PI+.6,pose:'olharcel',cara:'encantado',olha:[0,.7]}));c.faz(t,io(t/D),{p:[-5,2.6,-3],a:[0,3.4,2.4],f:38},{p:[-4,2.4,-2.4],a:[0,3.6,2.4],f:38},{abre:.3,foco:[0,3.4,2.4]})}}},{varre:1});
// 42 — parte dois, amanhã (a torre pisca um olho)
p(42,0,({D})=>{const s=praca('terror',{povo:0,raio:30,foco:[TX,25,TZ]}),y=s.torre.userData.topo,o=[-.45,.45].map(x=>bola(s,luzm('#ffe7a0',3),.2,TX+x,y+2.55,TZ+2.58,1,.75,.4));lampadaLuz(s,'#ffe7a0',8,10,TX,y+3,TZ+4);s.torre.userData.hora(11,59);
 return{s,f:(t,c)=>{const k=t>.7&&t<1.0?.1:1;o[1].scale.y=.75*k;c.faz(t,io(t/D),{p:[TX+1,y+3.4,TZ+11],a:[TX,y+3,TZ],f:34},{p:[TX+.6,y+3.3,TZ+8],a:[TX,y+3,TZ],f:30},{abre:.15,foco:[TX,y+3,TZ+2.3]})}}},{varre:1});
export const planos=()=>P;
export const SONS=[[10,'caiu.',-.2,'tum',.6],[12,'choveu',0,'vupt',.3],[32,'tossiu.',-.3,'tum',.3],[36,'pararam.',0,'tum',.5],[38,'vivo.',0,'zumbe',.3]];
