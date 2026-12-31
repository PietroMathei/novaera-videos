// TODO MUNDO GRAVA NESTA CIDADE — Nesta Cidade 0101-18 — história única, comédia (ideia do Pietro: a cidade onde todo mundo grava "nesta cidade")
// Peças novas (motor3d/canal.js): paoGigante, samambaia (esconderijo da dona Filó), ventiladorTeto, palco (com microfone e cortina), oculosEscuros, paoFoguete;
// lugar novo: salaVo (a sala do vô com o ventilador de teto, a poltrona e o celular esquecido em cima da mesa).
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as K from '/criaturas.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as H from '/chuva.js';import * as F from '/festa.js';import * as X from '/canal.js';
export const GANCHO='';
export const CHAVES='grava celular padeiro pão queima prefeito reunião assiste casamento doze noivo sim errada cachorro late legenda dark rosto filó samambaia seis marido vô teto horas problema verdade carro estacionado vó manda pijama neto mesmo cima lado torto sol três dez ioiô semana chega narrador visualização sempre guerra pão-foguete explodiu fatias vaca óculos escuros desmaiou hino mês palco terceiro segundo primeiro novecentos milhões ventilador roncando ninguém gritava dormia microfone contrário pressa quarenta devagar uma cochila ouvindo único gravando';
const R=L.ELENCO26,PIPO=ELENCO.pipo,VO=ELENCO.vo,VOVO=ELENCO.vovo,PAD=R.padeiro,PREF=R.prefeito,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const FILO={pele:'parda',cabelo:'coque',cor:'grisalho',olho:'#5a3a6a',roupa:'vestido',estampa:'bolinha|#3fa86a|#d8f4e0',camisa:'#3fa86a',camisa2:'#d8f4e0',sapato:'#6a4a3a',oculos:'#a84a6a',idade:1,cilios:1,altura:.9,semente:91};
const MARIDO={pele:'parda',cabelo:'calvo',cor:'branco',olho:'#4a3a2a',roupa:'sueter',camisa:'#c8823a',camisa2:'#f4e8d0',calca:'#4a4a5a',sapato:'#3a2a20',bigode:1,idade:1,semente:92};
const NOIVA={pele:'clara',cabelo:'longo',cor:'ruivo',olho:'#3a6a8a',roupa:'vestido',camisa:'#fffaf4',camisa2:'#fff',sapato:'#fff',cilios:1,semente:93},NOIVO={pele:'escura',cabelo:'curto',cor:'preto',olho:'#4a3a2a',roupa:'terno',camisa:'#22202a',camisa2:'#fff',calca:'#22202a',sapato:'#1a1a1a',semente:94};
const PIJ={...PREF,roupa:'macacao',estampa:'bolinha|#8ab0e0|#ffd23a',camisa:'#8ab0e0',camisa2:'#ffd23a',calca:'#8ab0e0',chapeu:'gorro',corChapeu:'#ffd23a'};
const via=(t,D,c,A,Z0,o={})=>c.faz(t,io(t/D),A,Z0,{abre:.35,...o});
const N={nd:[90,520]};
const V=new T.Vector3(),mao=(q,m='D')=>{q.raiz.updateMatrixWorld(true);q[m=='D'?'maoD':'maoE'].getWorldPosition(V);return[V.x,V.y,V.z]};
const selfie=(q,tx='',o={rec:1})=>{const c=X.celularMao(q,{});c.userData.tela(tx,o);return c};
const telaCel=(s,txt,o={})=>{const ce=X.celular(s,{s:o.s||4.2});ce.userData.tela(txt,o);ce.userData.luz(o.luz??2);return ce};
// PRAÇA com palco e povo gravando
const praca=(cl='manha',o={})=>{const nt=cl=='noite',s=cena(cl,{raio:o.raio||22,foco:o.foco||[0,2,0],nuvens:o.nuvens??false,extra:{...N,...o.extra}});L.praca(s,{festa:o.festa??1,morros:0,leao:[9,-9.5],noite:nt});W.encosta(s,{prefZ:-30,noite:nt});
 if(o.palco){const pl=X.palco(s,{w:12});pl.position.set(0,0,-7);s.pl=pl}
 const n=o.povo??0;if(n){s.P=L.povinho(s,{n,pos:o.pos||(i=>{const u=i/(n-1);return[(u-.5)*24+.6*S(i*3),0,(o.povoZ||-4)-((i*7)%5)*1.1]}),ry:o.ry||(i=>.3*S(i*1.3)),pula:o.pula||(()=>0),bracos:o.bracos??2});if(o.tel!==0)s.tl=X.telinhas(s,s.P,{alto:o.alto||0})}
 return s};
const ruaPad=(cl='manha',o={})=>{const s=cena(cl,{raio:16,foco:[0,2,-2],nuvens:false,extra:{...N,...o.extra}});L.padaria(s);W.encosta(s,{prefZ:-26});return s};
// SALA DO VÔ (lugar novo): ventilador de teto, poltrona, mesinha com o celular esquecido, janela, quadros
const salaVo=(o={})=>{const s=cena(o.noite?'dentronoite':'dentro',{raio:9,foco:[0,2,0]});E.quarto(s,{parede:'papel|#e8e0c4|#d6cca8',jan:[3],cort:'#c8823a',noite:o.noite});E.tapete(s,0,1,6,4,'#a8543a','#ffe3b0');E.sofa(s,-2.6,-2.6,'#6a8a5a');E.estante(s,4.4,-4.6,{w:2.6});E.quadro(s,-2.6,5.6,-5.3,{});E.planta(s,4.6,1,1.2);
 const me=grupo(s,1.6,0,.6);bloco(me,mat('#fff',{t:'tabua|#a8743f|#8a5a30'}),1.8,.12,1.2,0,1.5,0,.03);for(const x of[-.7,.7])for(const z of[-.45,.45])cil(me,mat('#7a4a2a'),.06,.06,1.5,x,0,z,6);
 const ce=X.celular(s,{s:.6});ce.rotation.x=-PI/2;ce.position.set(1.6,1.68,.6);ce.userData.tela('',{rec:1,fundo:'#e8e0c4',fundo2:'#c8b890'});s.ce=ce;
 const vt=X.ventiladorTeto(s,{s:1.1});vt.position.set(0,8.2,0);s.vt=vt;s.ticks.push(t=>vt.userData.poe(t));if(o.sofa===0){}return s};
// casamento na praça (arco de flores)
const arco=(s,x=0,z=-1)=>{const g=grupo(s,x,0,z);const pts=[];for(let i=0;i<=20;i++){const a=i/20*PI;pts.push([C(a)*2.6,S(a)*4.6,0])}tubo(g,mat('#fff8ea'),pts,.14,40);for(let i=0;i<18;i++){const a=i/17*PI;bola(g,mat(['#ff8ab0','#fff','#ffd23a'][i%3]),.32,C(a)*2.6,S(a)*4.6,.1)}return g};
// cachorro com tripé
const caoTripe=(s,x=0,z=2,txt='')=>{const cao=H.cachorro(s,{s:1.5}),tr=X.tripe(s,{s:.5});cao.position.set(x,0,z);tr.position.set(x,0,z+3);tr.rotation.y=PI;tr.userData.cel.userData.tela(txt,{rec:1,fundo:'#d8954a',fundo2:'#6a3a1a',fs:26});return[cao,tr]};
const late=(cao,t,t0=0,k=1)=>{const a=t>t0?Math.abs(S((t-t0)*13))*k:0;cao.position.y=.25*a;cao.rotation.x=-.18*a};
const dorme=(q,t,o)=>{q.poe(t,{pose:'sentar',cara:'dormindo',...o});q.cabeca.rotation.z=.15+.04*S(t*1.2)};
// ---------- 1 — abertura: close no Pipo gravando "nesta cidade", a câmera se afasta: todo mundo gravando
p(1,0,({D,em})=>{const s=praca('manha',{povo:46}),q=B(s,PIPO),ce=selfie(q,'',{rec:1,cena:'#7fc857'}),tc=em(1,'cidade,',0,true);return{s,f:(t,c,v)=>{const u=io((t-tc+.1)/1.5);q.poe(t,{x:0,z:4.2,ry:.1,pose:[[0,'idle'],[.25,'olharcel']],cara:[[0,'esperto'],[tc,'feliz']],fala:v});
 c.faz(t,u,{p:[-.3,3.5,8.4],a:[0,3.4,4.2],f:32},{p:[1.4,5.6,19],a:[0,4.2,-3],f:43},{abre:lerp(.75,.22,u),foco:[0,3.4,4.6]})}}},{n:'abertura'});
p(1,'vídeo',({D})=>{const s=praca('manha',{povo:60,alto:1,bracos:1}),Q=[21,22,23].map(k=>B(s,figurante(k)));Q.forEach(q=>selfie(q,'NESTA\nCIDADE',{rec:1,fs:30}));return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t+i,{x:-4+i*4,z:3,ry:.2*S(i*2),pose:'olharcel',cara:'rindo',up:.15*Math.abs(S(t*5+i))}));via(t,D,c,{p:[-6,6,18],a:[0,3,0],f:42},{p:[5,6.4,17],a:[0,3,-1],f:42},{foco:[0,3,3]})}}},{varre:1});
// 2 — antes de dar bom dia, já liga o celular (portas abrindo, cada um sai gravando)
p(2,0,({D})=>{const s=cena('manha',{raio:16,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{prefZ:-30});E.chao(s,'pedra|#d9d2c6|#cbc3b5',30);const xs=[-7.5,0,7.5],cs=['#f7b7cf','#9ac4d4','#ffd27a'];xs.forEach((x,i)=>E.casa(s,x,-4,{cor:cs[i],w:7,h:5}));const Ps=xs.map(x=>E.porta(s,x,0,-.95,{w:1.8,h:3.4}));const Q=[31,32,33].map(k=>B(s,figurante(k)));Q.forEach(q=>selfie(q,'BOM\nDIA',{rec:1,fs:40}));
 return{s,f:(t,c)=>{Q.forEach((q,i)=>{const t0=.2+i*.35,k=io(clamp((t-t0)/.5));Ps[i].userData?.folha&&(Ps[i].userData.folha.rotation.y=-1.6*k);q.poe(t,{x:xs[i],z:lerp(-1.6,1.4,k),ry:0,pose:k<1&&k>0?'andar':'olharcel',cara:'feliz'});q.raiz.visible=t>t0})
  via(t,D,c,{p:[0,4,15],a:[0,3,0],f:44},{p:[0,3.6,13],a:[0,3,0],f:44},{foco:[0,3,1]})}}},{varre:1});
// 3 — o padeiro grava o pão nascendo e queima toda vez
p(3,0,({D})=>{const s=ruaPad('manha'),q=B(s,PAD),ce=selfie(q,'',{rec:1,cena:'#d89a4a'}),pa=[...Array(4)].map((_,i)=>bola(s,mat('#d89a4a',{roughness:.7}),.34,-1.6+i*1.05,2.3,2.6,1.6,.8,1)),bq=grupo(s,0,0,2.6);bloco(bq,mat('#e8dcc4'),5,2.2,1.4,0,0,0,.05);
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:.6,ry:.15,pose:'olharcel',cara:'encantado'});pa.forEach((b,i)=>{const k=mola(t-.2-i*.2,3,.5);b.scale.set(1.6*clamp(k,.01,1.2),.8*clamp(k,.01,1.2),clamp(k,.01,1.2))});via(t,D,c,{p:[2,4.6,10],a:[0,3.2,1.6],f:38},{p:[1,4.3,8.6],a:[0,3.2,1.6],f:37},{foco:[0,3.2,2]})}}},{varre:1});
p(3,'Queima',({D})=>{const s=ruaPad('manha'),q=B(s,PAD),ce=selfie(q,'',{rec:1,cena:'#2a1a10'}),pa=[...Array(4)].map((_,i)=>bola(s,mat('#2a1a14',{roughness:.9}),.34,-1.6+i*1.05,2.3,2.6,1.6,.8,1));E.vapor(s,0,2.6,2.6,{n:16,h:4,esc:1.6});const bq=grupo(s,0,0,2.6);bloco(bq,mat('#e8dcc4'),5,2.2,1.4,0,0,0,.05);
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:.6,ry:.15,pose:[[0,'olharcel'],[.6,'rosto']],cara:[[0,'sorriso'],[.5,'susto']],sq:.05*mola(t-.5,3,.4)});via(t,D,c,{p:[-1.6,4.4,9],a:[0,3.2,1.6],f:38},{p:[-.8,4.2,8],a:[0,3.2,1.6],f:37},{foco:[0,3.2,2]})}}},{varre:1});
// 4 — o prefeito narra a própria reunião; ninguém vai, todo mundo assiste
p(4,0,({D})=>{const s=cena('dentro',{raio:9,foco:[0,2,0]});E.quarto(s,{parede:'papel|#d8dce8|#c4cadc',jan:[3],cort:'#5a63d8'});E.mesa(s,0,-1,{w:7,d:2.6});for(let i=0;i<6;i++)E.cadeira(s,-2.6+(i%3)*2.6,i<3?-2.8:.8,i<3?0:PI);E.quadro(s,0,5.6,-5.3,{w:2,h:2.4});const q=B(s,PREF);selfie(q,'',{rec:1,cena:'#5a63d8'});
 return{s,f:(t,c)=>{q.poe(t,{x:-3.6,z:1.6,ry:.5,pose:'olharcel',cara:'esperto',lado:.03*S(t*3)});via(t,D,c,{p:[1,5.4,10],a:[-2.6,3,.6],f:42},{p:[0,5,9],a:[-2.8,3,.8],f:41},{foco:[-3.4,3,1.6]})}}},{varre:1});
p(4,'Ninguém',({D})=>{const s=praca('manha',{povo:80,povoZ:2,ry:()=>PI*.0});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-2,7,16],a:[0,2,0],f:42},{p:[2,8,15],a:[0,2,-1],f:42},{abre:.12,foco:[0,2,2]})}}},{varre:1});
// 5 — o casamento tem doze narradores; o noivo disse sim pra câmera errada
p(5,0,({D})=>{const s=praca('tarde',{povo:0,festa:1}),a=arco(s,0,-1),nv=B(s,NOIVA),no=B(s,NOIVO),Q=[...Array(12)].map((_,i)=>B(s,figurante(40+i)));Q.forEach(q=>selfie(q,'NESTA\nCIDADE',{rec:1,fs:30}));
 return{s,f:(t,c)=>{nv.poe(t,{x:.9,z:-.6,ry:-.3,pose:'idle',cara:'sorriso'});no.poe(t,{x:-.9,z:-.6,ry:.3,pose:'idle',cara:'sorriso'});Q.forEach((q,i)=>{const a=-1.1+i/11*2.2;q.poe(t+i,{x:S(a)*6,z:-.6+C(a)*5.4,ry:a+PI,pose:'olharcel',cara:'feliz',up:.05*Math.abs(S(t*4+i))})});
  via(t,D,c,{p:[-9,13,20],a:[0,2,0],f:42},{p:[8,13.4,19],a:[0,2,0],f:42},{foco:[0,2.6,0]})}}},{varre:1});
p(5,'noivo',({D})=>{const s=praca('tarde',{povo:0}),a=arco(s,0,-1),nv=B(s,NOIVA),no=B(s,NOIVO),q=B(s,figurante(47));selfie(q,'',{rec:1});return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.5));nv.poe(t,{x:.9,z:-.6,ry:-.3,pose:'idle',cara:k>.5?'bravo':'sorriso'});no.poe(t,{x:-.9,z:-.6,ry:lerp(.3,-1.2,k),pose:k>.5?'acenar':'idle',cara:'feliz'});q.poe(t,{x:-5,z:2,ry:2.2,pose:'olharcel',cara:'feliz'});
 via(t,D,c,{p:[1.6,4.4,9.6],a:[-.6,3.4,-.6],f:38},{p:[.6,4.2,8.6],a:[-.8,3.4,-.6],f:37},{foco:[0,3.4,-.6]})}}},{varre:1});
// 6 — até o cachorro narra; ele late, e a legenda traduz
p(6,0,({D,em})=>{const s=praca('manha',{povo:0}),[cao,tr]=caoTripe(s,0,2),tl=em(6,'late,');return{s,f:(t,c)=>{late(cao,t,tl);tr.userData.rec(t);via(t,D,c,{p:[-3.4,3.2,9],a:[0,1.4,2],f:38},{p:[-2,2.6,8],a:[0,1.4,2],f:37},{foco:[0,1.4,2]})}}},{varre:1});
p(6,'legenda',({D})=>{const s=praca('manha',{povo:0}),ce=telaCel(s,'"AU AU."',{rec:1,fundo:'#d8954a',fundo2:'#6a3a1a',fs:34});ce.position.set(0,3.6,2);return{s,f:(t,c)=>{ce.userData.tela(t<.7?'"AU AU."':'"NESTA CIDADE,\nO CARTEIRO\nÉ SUSPEITO."',{rec:1,fundo:'#d8954a',fundo2:'#6a3a1a',fs:t<.7?40:26});c.faz(t,io(t/D),{p:[.6,3.6,10.6],a:[0,3.6,2],f:32},{p:[.2,3.6,9.6],a:[0,3.6,2],f:30},{abre:.4,foco:[0,3.6,2]})}}},{varre:1});
// 7 — e tem os canais dark, que não mostram o rosto
p(7,0,({D})=>{const s=salaVo({noite:1}),ce=telaCel(s,'?',{fundo:'#0a0a0e',fundo2:'#000',cor:'#ff3a4a',fs:120,luz:3});ce.position.set(0,3.8,2);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[1,3.8,9.6],a:[0,3.8,2],f:32},{p:[.4,3.8,8.6],a:[0,3.8,2],f:30},{abre:.45,foco:[0,3.8,2]})}}},{varre:1});
// 8 — a dona Filó grava escondida atrás de uma samambaia há seis anos
const salaFilo=()=>{const s=cena('dentro',{raio:9,foco:[0,2,0]});E.quarto(s,{parede:'papel|#f4d8e0|#e8c4d0',jan:[-3],cort:'#3fa86a'});E.sofa(s,-1.4,-.4,'#c8643a');E.tapete(s,0,2.4,6,3,'#3fa86a','#ffe3b0');E.quadro(s,2,5.6,-5.3,{});E.estante(s,4.4,-4.6,{w:2.4});const sm=X.samambaia(s,{s:1.5});sm.position.set(2.6,0,-2.2);s.sm=sm;s.ticks.push(t=>sm.userData.poe(t,.06));return s};
p(8,0,({D})=>{const s=salaFilo(),f=B(s,FILO),ce=selfie(f,'',{rec:1,fundo:'#0a0a0e'});return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.6));f.poe(t,{x:2.6+1.5*k,z:-3.6,ry:-.4,pose:'olharcel',cara:'esperto',olha:[-.6,0]});via(t,D,c,{p:[-2,4.4,8.6],a:[2.6,3.4,-2.6],f:38},{p:[-1,4.2,7.6],a:[2.8,3.4,-2.6],f:37},{foco:[2.8,3.4,-2.6]})}}},{varre:1});
// 9 — ninguém sabe que é ela; nem o marido
p(9,0,({D})=>{const s=salaFilo(),f=B(s,FILO),m=B(s,MARIDO);selfie(f,'',{rec:1,fundo:'#0a0a0e'});const cm=selfie(m,'?',{fundo:'#0a0a0e',cor:'#ff3a4a',fs:80});return{s,f:(t,c)=>{f.poe(t,{x:3.9,z:-3.4,ry:-.6,pose:'olharcel',cara:'esperto'});m.poe(t,{x:-1.4,z:.2,y:.9,ry:.2,pose:'sentar',cara:[[0,'duvida'],[1.3,'rindo']]});
 via(t,D,c,{p:[-1,4.6,9.6],a:[.6,3,-1.4],f:42},{p:[0,4.4,8.6],a:[.8,3,-1.4],f:41},{foco:[0,3,-.6]})}}},{varre:1});
// 10 — e o meu vô? não sabe gravar
p(10,0,({D})=>{const s=praca('manha',{povo:20,povoZ:-8}),q=B(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:3,ry:.1,pose:[[0,'idle'],[.3,'pensar']],cara:'esperto',fala:v});via(t,D,c,{p:[.6,3.6,9.2],a:[0,3.4,3],f:36},{p:[.3,3.5,8.2],a:[0,3.45,3],f:35},{abre:.5,foco:[0,3.4,3.6]})}}},{varre:1});
p(10,'O',({D})=>{const s=salaVo(),q=B(s,VOVO),ce=X.celularMao(q,{selfie:0});ce.userData.tela('',{fundo:'#e8e0c4'});return{s,f:(t,c)=>{q.poe(t,{x:-.4,z:1,ry:.2,pose:'olharcel',cara:'duvida'});const m=q.maoD;m.parent.rotation.z=PI*io(clamp((t-.5)/.6));via(t,D,c,{p:[1.6,4.6,9],a:[-.4,3.6,1],f:36},{p:[.8,4.4,8],a:[-.4,3.6,1],f:35},{abre:.5,foco:[-.4,3.6,1.4]})}}},{varre:1});
// 11 — esquece o celular ligado e grava o teto, horas de teto
p(11,0,({D})=>{const s=salaVo(),q=B(s,VOVO);return{s,f:(t,c)=>{const x=lerp(1.4,-2,io(clamp(t/D)));q.poe(t,{x,z:1.8,ry:-PI/2,pose:'andar',cara:'sorriso'});via(t,D,c,{p:[3.6,5.6,8],a:[1.6,1.8,.6],f:38},{p:[2.6,6,7],a:[1.6,1.8,.6],f:37},{foco:[1.6,1.8,.6]})}}},{varre:1});
p(11,'Horas',({D})=>{const s=salaVo();return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[1.6,1.9,.6],a:[1.6,9,.55],f:56},{p:[1.6,1.9,.6],a:[1.7,9,.5],f:52},{abre:.1,foco:[0,8,0]})}}},{varre:1});
// 12 — só que tem um problema nesta cidade
p(12,0,({D})=>{const s=praca('tarde',{povo:20,povoZ:-8}),q=B(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:3,ry:-.1,pose:'idle',cara:'decidido',fala:v,olha:[0,-.1]});via(t,D,c,{p:[-.6,3.6,8.6],a:[0,3.45,3],f:34},{p:[-.2,3.5,7.4],a:[0,3.45,3],f:32},{abre:.55,foco:[0,3.4,3.6]})}}},{varre:1});
// 13 — tudo que alguém grava vira verdade no dia seguinte (o sol nasce rápido sobre a cidade)
p(13,0,({D})=>{const s=cena('noite',{raio:70,foco:[0,0,-50],nuvens:false,extra:{nd:[120,600]}});W.vale(s,{noite:1});const sol=K.solVivo(s,{r:10});s.ticks.push(t=>sol.userData.poe(t,{humor:.6,luz:.4}));return{s,f:(t,c)=>{sol.position.set(30,lerp(-20,40,io(t/D)),-200);c.faz(t,io(t/D),{p:[-10,40,40],a:[10,10,-80],f:42},{p:[-4,36,30],a:[14,16,-90],f:40},{abre:.04,foco:[0,0,-60]})}}},{varre:2});
// 14 — o padeiro gravou: o pão é do tamanho de um carro
p(14,0,({D})=>{const s=ruaPad('tarde'),q=B(s,PAD),ce=selfie(q,'',{rec:1});return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.6,ry:.1,pose:[[0,'olharcel'],[1.4,'festa']],cara:'rindo'});via(t,D,c,{p:[1.4,4.3,8.6],a:[0,3.6,1.6],f:36},{p:[.6,4.1,7.6],a:[0,3.7,1.6],f:35},{abre:.5,foco:[0,3.7,2]})}}},{varre:1});
// 15 — no dia seguinte, era: pão estacionado na rua
const ruaCarros=(o={})=>{const s=cena('manha',{raio:20,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{prefZ:-34});E.rua(s,{z:-2});const pg=X.paoGigante(s,{s:1});pg.position.set(0,0,3);pg.rotation.y=PI/2*0;E.carro(s,-7.2,3,{cor:'#3fa9ff'});E.carro(s,7.2,3,{cor:'#e0423a'});s.pg=pg;return s};
p(15,0,({D})=>{const s=ruaCarros(),Q=[51,52,53].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t,{x:-3+i*3,z:7.2,ry:PI,pose:i==1?'rosto':'idle',cara:'susto'}));c.faz(t,io(t/D),{p:[-10,8,20],a:[0,2,3],f:42},{p:[-5,7,18],a:[0,2.4,3],f:40},{abre:.15,foco:[0,2,3]})}}},{varre:1});
p(15,'Tinha',({D})=>{const s=ruaCarros(),q=B(s,figurante(54)),bl=grupo(s);bloco(bl,mat('#fffaf0'),.5,.7,.03,0,0,0,.01);return{s,f:(t,c)=>{q.poe(t,{x:-3.4,z:6.4,ry:2.4,pose:'apontar',cara:'duvida'});bl.position.set(1.8,2.6,4.6);c.faz(t,io(t/D),{p:[6,4,12],a:[0,2,3],f:40},{p:[4,3.4,10],a:[0,2,3],f:39},{abre:.2,foco:[0,2,3]})}}},{varre:1});
// 16 — a minha vó gravou: quem manda é vó
p(16,0,({D})=>{const s=praca('tarde',{povo:24,povoZ:-6}),q=B(s,VO);selfie(q,'',{rec:1,cena:'#f7b7cf'});return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:.15,pose:[[0,'olharcel'],[1.4,'orgulho']],cara:'esperto'});via(t,D,c,{p:[1.6,3.2,9.4],a:[0,3.4,3],f:38},{p:[.6,3,8.4],a:[0,3.5,3],f:37},{abre:.5,foco:[0,3.4,3.4]})}}},{varre:1});
// 17 — o prefeito acordou de pijama de neto
p(17,0,({D})=>{const s=cena('dentro',{raio:9,foco:[0,2,0]});E.quarto(s,{parede:'papel|#d8e8f8|#c4d8f0',jan:[3],cort:'#ffd23a'});E.cama(s,-.4,-1.6,'#5a8fd0');E.tapete(s,0,2.4,5,3,'#ffd23a','#5a8fd0');const q=B(s,PIJ);return{s,f:(t,c)=>{const k=io(clamp((t-.2)/.6));q.poe(t,{x:-.4,z:-.4+1.4*k,y:1.2*(1-k),ry:0,pose:k<1?'sentar':'idle',cara:[[0,'dormindo'],[.6,'susto']],olha:[0,-.5]});
 via(t,D,c,{p:[.8,4.4,8.6],a:[-.4,3.2,0],f:38},{p:[.4,4,7.6],a:[-.4,3,0],f:37},{foco:[-.4,3,.6]})}}},{varre:1});
// 18 — todo mundo quis gravar ao mesmo tempo
p(18,0,({D})=>{const s=praca('tarde',{povo:160,povoZ:2,alto:1,bracos:1,pula:(i,t)=>.2*Math.abs(S(t*6+i))});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[0,12,22],a:[0,2,-2],f:44},{p:[-4,10,18],a:[0,2,-2],f:42},{abre:.08,foco:[0,2,0]})}}},{varre:1});
// 19 — chovia pra cima; outro, pro lado
p(19,0,({D})=>{const s=praca('chuva',{povo:20,povoZ:-2,tel:0,bracos:1});H.gotasSobe(s,{w:30,d:20,h:20,n:700});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[0,2,14],a:[0,4,0],f:42},{p:[0,2.4,12],a:[0,9,0],f:46},{abre:.12,foco:[0,4,2]})}}},{varre:1});
const chuvaLado=(s,ang=PI/2)=>E.enxame(s,new T.BoxGeometry(.025,.9,.025),new T.MeshBasicMaterial({color:'#cfe2ff',transparent:true,opacity:.55}),600,(i,t,o)=>{const r=k=>{const v=S(i*127.1+k*311.7)*43758.5;return v-Math.floor(v)};const L0=34,u=(t*24+r(1)*L0)%L0;o.x=-17+u*S(ang);o.y=(r(2))*12+.2-u*C(ang);o.z=(r(3)-.5)*20;o.rz=-ang});
p(19,'Outro',({D})=>{const s=praca('chuva',{povo:0}),Q=[61,62,63].map(k=>B(s,figurante(k)));chuvaLado(s,PI/2-.08);return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t,{x:-3+i*3,z:2,ry:-.4,pose:'idle',cara:'susto',lado:-.25}));c.faz(t,io(t/D),{p:[0,4,13],a:[0,3,0],f:42},{p:[1,4,12],a:[0,3,0],f:42},{abre:.2,foco:[0,3,2]})}}},{varre:1});
// 20 — choveu torto
p(20,0,({D})=>{const s=praca('chuva',{povo:0}),q=B(s,PIPO),gc=X.guardaChuva(s,{s:1.1});chuvaLado(s,PI/4);return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:.2,pose:'segurar',cara:'duvida'});gc.position.set(1.4,.2,3.2);gc.rotation.z=-PI/4;via(t,D,c,{p:[1.4,4.4,10],a:[0,3.2,3],f:38},{p:[.6,4.2,9],a:[0,3.2,3],f:37},{foco:[0,3.2,3.4]})}}},{varre:1});
// 21 — o sol nascia às três; outro, às dez
const ceuSol=(o={})=>{const s=praca('manha',{povo:o.povo??30,povoZ:-2,raio:60,foco:[0,30,-100],alto:1});const sol=K.solVivo(s,{r:22});s.sol=sol;s.ticks.push(t=>sol.userData.poe(t,{humor:o.humor??.8,luz:.45}));return s};
p(21,0,({D})=>{const s=ceuSol();return{s,f:(t,c)=>{s.sol.position.set(0,lerp(24,70,io(t/D)),-100);c.faz(t,io(t/D),{p:[0,4,18],a:[0,40,-100],f:50},{p:[0,4.4,16],a:[0,44,-100],f:50},{abre:.04,foco:[0,30,-100]})}}},{varre:1});
p(21,'Outro',({D})=>{const s=ceuSol({humor:.2});return{s,f:(t,c)=>{s.sol.position.set(0,lerp(70,24,io(t/D)),-100);c.faz(t,io(t/D),{p:[0,4,18],a:[0,44,-100],f:50},{p:[0,4,17],a:[0,40,-100],f:50},{abre:.04,foco:[0,30,-100]})}}},{varre:1});
// 22 — o sol subindo e descendo, igual ioiô
p(22,0,({D})=>{const s=ceuSol({humor:-.2,povo:60});return{s,f:(t,c)=>{const y=50+24*S(t*5);s.sol.position.set(0,y,-100);s.sol.scale.set(1+.1*C(t*5),1-.1*C(t*5),1);c.faz(t,io(t/D),{p:[-6,3,20],a:[0,46,-100],f:52},{p:[6,3,20],a:[0,46,-100],f:52},{abre:.04,foco:[0,30,-100]})}}},{varre:1});
// 23 — uma semana disso, o prefeito gritou: chega! só um narrador!
p(23,0,({D,em})=>{const s=praca('tarde',{povo:50,povoZ:2,ry:()=>PI,tel:0}),q=B(s,PREF),tc=em(23,'chega!');return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:-11.6,y:1.4,ry:0,pose:t>tc?'cima':'idle',cara:t>tc?'bravo':'decidido',sq:t>tc?.06*treme(t-tc,10,4):0});c.bate(t-tc,.18);c.faz(t,io(t/D),{p:[2,4,-2],a:[0,4.6,-11.6],f:38},{p:[.6,4.4,-4.4],a:[0,4.8,-11.6],f:36},{abre:.3,foco:[0,4.6,-11.6]})}}},{varre:1});
p(23,'Só',({D})=>{const s=praca('tarde',{povo:30,povoZ:2,ry:()=>PI,tel:0}),q=B(s,PREF);return{s,f:(t,c)=>{q.poe(t,{x:0,z:-11.6,y:1.4,ry:0,pose:'apontar',cara:'bravo'});q.bracoD.rotation.set(-2.9,0,0);c.faz(t,io(t/D),{p:[.8,6.2,-6.4],a:[0,6,-11.6],f:34},{p:[.4,6.2,-7.2],a:[0,6,-11.6],f:32},{abre:.5,foco:[0,6,-11.6]})}}},{varre:1});
// 24 — quem tiver mais visualização narra a cidade pra sempre (povo pulando)
p(24,0,({D})=>{const s=praca('tarde',{povo:120,povoZ:3,alto:1,bracos:1,pula:(i,t)=>.35*Math.abs(S(t*6+i))});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-10,5,18],a:[0,3,0],f:42},{p:[10,5,18],a:[0,3,0],f:42},{abre:.1,foco:[0,3,0]})}}},{varre:1});
// 25 — foi uma guerra
p(25,0,({D})=>{const s=praca('tarde',{povo:0}),Q=[...Array(8)].map((_,i)=>B(s,figurante(70+i)));Q.forEach(q=>selfie(q,'',{rec:1}));E.poeira(s,0,0,2,.05,{n:30,r:4,cor:'#efe2c4'});return{s,f:(t,c)=>{Q.forEach((q,i)=>{const a=i*.8+t*(i%2?1.6:-1.6);q.poe(t,{x:C(a)*4,z:2+S(a)*3,ry:-a+(i%2?0:PI),pose:'correr',cara:'bravo'})});c.bate(t,.1);c.faz(t,io(t/D),{p:[0,9,15],a:[0,2,2],f:42},{p:[2,8,14],a:[0,2,2],f:42},{abre:.15,foco:[0,2,2]})}}},{varre:1});
// 26 — o pão-foguete; explodiu em fatias
p(26,0,({D})=>{const s=ruaPad('tarde'),pf=X.paoFoguete(s,{s:1}),q=B(s,PAD);selfie(q,'',{rec:1});E.vapor(s,0,0,2,{n:16,h:3,esc:2});return{s,f:(t,c)=>{const y=Math.max(0,4*(t-.4)*(t-.4)*3);pf.position.set(0,y,2);pf.userData.poe(t,0);q.poe(t,{x:-3,z:3.6,ry:.6,pose:'olharcel',cara:'rindo'});c.bate(t-.4,.15);c.faz(t,io(t/D),{p:[2,2.4,13],a:[0,3,2],f:42},{p:[2,3,13],a:[0,8,2],f:46},{abre:.15,foco:[0,3,2]})}}},{varre:1});
p(26,'Explodiu',({D})=>{const s=ruaPad('tarde',{extra:{exp:1.06}}),pf=X.paoFoguete(s,{s:1.4});return{s,f:(t,c)=>{pf.position.set(0,16,-2);pf.userData.poe(t,clamp(t/1.2));c.faz(t,io(t/D),{p:[0,10,16],a:[0,17,-2],f:44},{p:[0,10.6,14],a:[0,16,-2],f:46},{abre:.1,foco:[0,16,-2]});c.bate(t,.12)}}},{varre:1});
// 27 — a vó dançou com a vaca, as duas de óculos escuros
p(27,0,({D})=>{const s=praca('tarde',{povo:30,povoZ:-6}),q=B(s,VO),va=L.vaca(s,1.2);X.oculosEscuros(q.cabeca);const ov=X.oculosEscuros(va,{y:2.75,z:2.3,w:1.35});return{s,f:(t,c)=>{const a=t*2.2;q.poe(t,{x:C(a)*1.4,z:2+S(a)*1,ry:-a,pose:'festa',cara:'rindo',up:.2*Math.abs(S(t*6))});va.position.set(-C(a)*1.6,.15*Math.abs(S(t*6)),2-S(a)*1.2);va.rotation.y=-a+PI;
 via(t,D,c,{p:[-3,4.6,12],a:[0,2.6,2],f:40},{p:[3,4.4,11],a:[0,2.6,2],f:40},{foco:[0,2.6,2]})}}},{varre:1});
// 28 — a dona Filó apareceu pela primeira vez sem a samambaia
p(28,0,({D})=>{const s=praca('tarde',{povo:40,povoZ:-4,tel:1}),f=B(s,FILO),sm=X.samambaia(s,{s:1.2});selfie(f,'',{aovivo:1});return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.7));sm.position.set(0,0,3);f.poe(t,{x:1.8*k,z:2.4,ry:-.2,pose:k<1?'andar':'festa',cara:'rindo'});sm.userData.poe(t,.1);
 via(t,D,c,{p:[1,4.2,11],a:[.6,3.2,2.4],f:40},{p:[1.4,4,10],a:[1,3.4,2.4],f:39},{foco:[1,3.2,2.6]})}}},{varre:1});
// 29 — o marido dela desmaiou ao vivo
p(29,0,({D})=>{const s=praca('tarde',{povo:20,povoZ:-6}),m=B(s,MARIDO);selfie(m,'',{aovivo:1});return{s,f:(t,c)=>{const k=clamp((t-.4)/.5);m.poe(t,{x:0,z:2.6,ry:.2,pose:k>0?'caido':'olharcel',cara:k>0?'susto':'duvida'});m.raiz.rotation.x=-PI/2*io(k);m.raiz.position.y=.4*io(k);c.faz(t,io(t/D),{p:[1.6,4,9],a:[0,2.4,2.6],f:38},{p:[1,5.4,8],a:[0,1.2,2.6],f:38},{abre:.35,foco:[0,2,2.6]})}}},{varre:1});
// 30 — o cachorro latiu o hino inteiro (em cima do coreto/palco)
p(30,0,({D})=>{const s=praca('tarde',{povo:40,povoZ:15,ry:()=>PI,palco:1}),cao=H.cachorro(s,{s:1.6});return{s,f:(t,c)=>{cao.position.set(0,1.4,-6.4);late(cao,t,0,.9);c.faz(t,io(t/D),{p:[-2,4,2],a:[0,2.6,-6.4],f:40},{p:[2,4,1],a:[0,2.6,-6.4],f:40},{abre:.2,foco:[0,2.6,-6.4]})}}},{varre:1});
// 31 — um mês depois, o prefeito sobe no palco pra contar
p(31,0,({D})=>{const s=praca('noite',{povo:90,povoZ:15,ry:()=>PI,palco:1}),q=B(s,PREF);return{s,f:(t,c)=>{const k=io(clamp(t/1.4));q.poe(t,{x:lerp(-5,-1.2,k),z:-5.4,y:1.4,ry:PI/2*(1-k),pose:k<1?'andar':'idle',cara:'esperto'});c.faz(t,io(t/D),{p:[-6,6,8],a:[-1,3,-6],f:42},{p:[-3,5,6],a:[-1,3.6,-6],f:40},{abre:.15,foco:[-1,3.4,-6]})}}},{varre:1});
// 32 — terceiro, o cachorro; segundo, a vaca (pódio em frente ao palco)
const podio=(s)=>{const g=grupo(s,0,0,-1.6);bloco(g,mat('#d9a23a',{metalness:.4}),2.4,2.2,2,0,0,0,.05);bloco(g,mat('#c0c4cc',{metalness:.4}),2.4,1.6,2,-2.5,0,0,.05);bloco(g,mat('#c8823a',{metalness:.4}),2.4,1,2,2.5,0,0,.05);return g};
p(32,0,({D})=>{const s=praca('noite',{povo:60,povoZ:15,ry:()=>PI,palco:1}),po=podio(s),cao=H.cachorro(s,{s:1.3});lampadaLuz(s,'#ffd23a',14,10,2.5,6,2);return{s,f:(t,c)=>{cao.position.set(2.5,1+.5*Math.abs(S(clamp(t/.6)*PI)),-1.6);c.faz(t,io(t/D),{p:[3.4,4.4,9],a:[2.4,2.2,-1.6],f:38},{p:[3,4.2,8],a:[2.4,2.2,-1.6],f:37},{abre:.2,foco:[2.5,1.8,-1.6]})}}},{varre:1});
p(32,['Em',1],({D})=>{const s=praca('noite',{povo:60,povoZ:15,ry:()=>PI,palco:1}),po=podio(s),cao=H.cachorro(s,{s:1.3}),va=L.vaca(s,.9);X.oculosEscuros(va,{y:2.75,z:2.3,w:1.35});cao.position.set(2.5,1,-1.6);lampadaLuz(s,'#e8eef8',14,10,-2.5,6,2);return{s,f:(t,c)=>{va.position.set(-2.5,1.6+.6*Math.abs(S(clamp(t/.6)*PI)),-1.6);va.rotation.y=.4;c.faz(t,io(t/D),{p:[0,5,11.4],a:[0,2.4,-1.6],f:42},{p:[0,4.8,10.6],a:[0,2.4,-1.6],f:41},{abre:.2,foco:[-2.5,2.6,-1.6]})}}},{varre:1});
// 33 — e em primeiro, com novecentos milhões...
p(33,0,({D})=>{const s=praca('noite',{povo:120,povoZ:15,ry:()=>PI,palco:1,tel:1}),q=B(s,PREF),env=grupo(s);bloco(env,mat('#fffaf0'),.9,.6,.03,0,0,0,.01);bloco(env,mat('#c8323a'),.2,.2,.04,0,.2,.01,.01);return{s,f:(t,c)=>{q.poe(t,{x:0,z:-5.4,y:1.4,ry:0,pose:'segurar',cara:'esperto'});const m=mao(q,'D');env.position.set(m[0]-.3,m[1]+.1,m[2]+.3);c.faz(t,io(t/D),{p:[0,4,8],a:[0,4.4,-5.4],f:40},{p:[0,4.2,4],a:[0,4.4,-5.4],f:36},{abre:.3,foco:[0,4.4,-5.4]})}}},{varre:1});
p(33,'novecentos',({D})=>{const s=praca('noite',{povo:0,palco:1}),ce=telaCel(s,'',{num:'900 mi',fundo:'#e8e0c4',fundo2:'#c8b890',play:1,luz:2});ce.position.set(0,4,2);return{s,f:(t,c)=>{const n=Math.floor(clamp(t/1.2)*4);ce.userData.tela('',{num:['100 mi','400 mi','700 mi','900 mi','900 mi'][n],fundo:'#e8e0c4',fundo2:'#c8b890',play:1});c.faz(t,io(t/D),{p:[.4,4,11],a:[0,4,2],f:32},{p:[.2,4,10],a:[0,4,2],f:30},{abre:.4,foco:[0,4,2]})}}},{varre:1});
// 34 — o vídeo do teto do meu vô
p(34,0,({D})=>{const s=praca('noite',{povo:60,povoZ:15,ry:()=>PI,palco:1,tel:0}),q=B(s,VOVO),pp=B(s,PIPO);lampadaLuz(s,'#ffc46b',10,8,0,5,6);return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:PI+.2,pose:[[0,'idle'],[.4,'rosto']],cara:[[0,'neutro'],[.3,'susto']]});pp.poe(t,{x:1.8,z:3.2,ry:PI-.3,pose:'festa',cara:'rindo'});c.faz(t,io(t/D),{p:[.6,4,-2.6],a:[.4,3.4,3],f:38},{p:[.4,3.8,-1.4],a:[.4,3.4,3],f:36},{abre:.45,foco:[.4,3.4,3]})}}},{varre:1});
// 35 — nove horas de teto; ventilador girando; o vô roncando baixinho
p(35,0,({D})=>{const s=salaVo({noite:1});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[1.6,1.9,.6],a:[1.6,9,.55],f:58},{p:[1.6,1.9,.6],a:[1.5,9,.5],f:54},{abre:.1,foco:[0,8,0]})}}},{varre:1});
p(35,'Ventilador',({D})=>{const s=salaVo({noite:1});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[3,5,5],a:[0,7.1,0],f:40},{p:[2.4,5.4,4],a:[0,7.1,0],f:38},{abre:.3,foco:[0,7.1,0]})}}},{varre:1});
p(35,'E',({D})=>{const s=salaVo({noite:1}),q=B(s,VOVO);const zz=E.enxame(s,new T.BoxGeometry(.3,.3,.04),new T.MeshBasicMaterial({color:'#ffffff'}),3,(i,t,o)=>{const u=(t*.5+i/3)%1;o.x=-2+u*1.2;o.y=4.8+u*1.8;o.z=-1.4;o.s=.5+u});lampadaLuz(s,'#ffc46b',8,8,-1,5,2);return{s,f:(t,c)=>{dorme(q,t,{x:-2.6,z:-2.2,y:1,ry:.1});c.faz(t,io(t/D),{p:[-1,4.6,5],a:[-2.6,3.4,-2],f:38},{p:[-1.6,4.4,4.2],a:[-2.6,3.4,-2],f:36},{abre:.45,foco:[-2.6,3.4,-2]})}}},{varre:1});
// 36 — o único vídeo onde ninguém gritava; a cidade inteira dormia assistindo
p(36,0,({D})=>{const s=praca('noite',{povo:80,povoZ:4,ry:()=>PI*.0,tel:1});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[0,6,18],a:[0,2,2],f:42},{p:[0,5,15],a:[0,2,2],f:40},{abre:.12,foco:[0,2,4]})}}},{varre:1});
p(36,'A',({D})=>{const s=praca('noite',{povo:0}),Q=[...Array(7)].map((_,i)=>B(s,figurante(100+i)));Q.forEach(q=>{const c=X.celularMao(q,{selfie:0});c.userData.tela('',{fundo:'#e8e0c4'});c.userData.luz(1)});for(let i=0;i<4;i++)E.banco(s,-6+i*4,2.4,0);lampadaLuz(s,'#ffc46b',12,14,0,5,6);
 return{s,f:(t,c)=>{Q.forEach((q,i)=>dorme(q,t+i,{x:-6.8+i*2,z:2.6,y:1.1,ry:0}));c.faz(t,io(t/D),{p:[-6,4.4,10],a:[-1,2.8,2.6],f:40},{p:[4,4.4,10],a:[1,2.8,2.6],f:40},{abre:.2,foco:[0,2.8,2.6]})}}},{varre:1});
// 37 — o vô subiu no palco; pegou o microfone ao contrário
p(37,0,({D})=>{const s=praca('noite',{povo:90,povoZ:15,ry:()=>PI,palco:1,tel:0}),q=B(s,VOVO);lampadaLuz(s,'#ffc46b',10,10,-3,6,-2);return{s,f:(t,c)=>{const k=clamp(t/D);q.poe(t*.5,{x:lerp(-5.4,-1.6,k),z:-5.4,y:1.4,ry:PI/2,pose:'andar',cara:'sorriso'});c.faz(t,io(t/D),{p:[-8,5,4],a:[-3,3,-6],f:42},{p:[-6,4.4,3],a:[-2,3.4,-6],f:40},{abre:.2,foco:[-2,3.4,-6]})}}},{varre:1});
p(37,'Pegou',({D})=>{const s=praca('noite',{povo:40,povoZ:15,ry:()=>PI,palco:1,tel:0}),q=B(s,VOVO),mi=grupo(null);cil(mi,mat('#2a2630'),.08,.06,.9,0,-.45,0,10);bola(mi,mat('#9a9aa8',{metalness:.7,roughness:.3}),.2,0,-.6,0,1,1.3,1);q.pega(mi,'D',0,-.3,.15,[0,0,0]);s.pl.userData.mic.visible=false;lampadaLuz(s,'#ffc46b',10,8,0,6,-2);
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:-5.4,y:1.4,ry:0,pose:'telefone',cara:'duvida'});q.bracoD.rotation.set(-1.4,0,.3);c.faz(t,io(t/D),{p:[1,5.6,-.4],a:[0,5,-5.4],f:36},{p:[.6,5.5,-1.2],a:[0,5,-5.4],f:34},{abre:.5,foco:[0,5,-5.4]})}}},{varre:1});
// 38 — e narrou: nesta cidade... ninguém tem pressa
p(38,0,({D})=>{const s=praca('noite',{povo:40,povoZ:15,ry:()=>PI,palco:1,tel:0}),q=B(s,VOVO);lampadaLuz(s,'#ffc46b',10,8,0,6,-2);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:-5.4,y:1.4,ry:0,pose:'idle',cara:'sorriso',fala:v*.7,olha:[0,.1]});c.faz(t,io(t/D),{p:[.4,5.4,-1],a:[0,5.2,-5.4],f:34},{p:[.2,5.35,-1.8],a:[0,5.2,-5.4],f:32},{abre:.55,foco:[0,5.2,-5.4]})}}},{varre:1});
// 39 — quarenta minutos pra terminar a frase (o relógio da prefeitura corre; o povo senta)
p(39,0,({D})=>{const s=praca('noite',{povo:90,povoZ:15,ry:()=>PI,palco:1,tel:0,pula:(i,t)=>-.8*clamp(t-.4)}),r=s.pref?.userData?.relogio;return{s,f:(t,c)=>{r?.userData.hora(21,t*20);c.faz(t,io(t/D),{p:[0,8,14],a:[0,10,-19],f:42},{p:[0,10,8],a:[0,12,-19],f:38},{abre:.1,foco:[0,10,-19]})}}},{varre:1});
// 40 — no dia seguinte, a cidade acordou devagar
p(40,0,({D})=>{const s=cena('manha',{raio:70,foco:[0,0,-50],nuvens:false,extra:{nd:[120,600]}});W.vale(s,{});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-20,40,40],a:[0,0,-40],f:42},{p:[-17,39,37],a:[2,0,-42],f:41},{abre:.04,foco:[0,0,-40]})}}},{varre:2});
// 41 — o pão voltou ao tamanho de pão; o sol nasceu uma vez só
p(41,0,({D})=>{const s=ruaPad('manha'),q=B(s,PAD),pa=bola(s,mat('#d89a4a',{roughness:.7}),.36,0,0,0,1.6,.8,1);return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.6,ry:.1,pose:'segurar',cara:'alivio'});const m=mao(q,'D'),e=mao(q,'E');pa.position.set((m[0]+e[0])/2,(m[1]+e[1])/2-.1,(m[2]+e[2])/2+.4);via(t,D,c,{p:[1.6,4.4,10],a:[0,3.6,1.6],f:38},{p:[1,4.2,9],a:[0,3.6,1.6],f:37},{abre:.25,foco:[0,4.2,1.8]})}}},{varre:1});
p(41,'O',({D})=>{const s=ceuSol({humor:.9,povo:0});return{s,f:(t,c)=>{s.sol.position.set(0,lerp(26,46,io(t/D)),-100);c.faz(t,io(t/D),{p:[0,4,18],a:[0,38,-100],f:50},{p:[0,4,17.4],a:[0,40,-100],f:50},{abre:.04,foco:[0,30,-100]})}}},{varre:1});
// 42 — às três da tarde, a cidade inteira cochila na praça, ouvindo o meu vô
p(42,0,({D})=>{const s=praca('tarde',{povo:0,palco:1}),q=B(s,VOVO),Q=[...Array(9)].map((_,i)=>B(s,i==4?PIPO:i==6?VO:figurante(110+i))),va=L.vaca(s,1);for(let i=0;i<3;i++)E.banco(s,-6+i*6,3.4,PI);
 return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:-5.4,y:1.4,ry:0,pose:'idle',cara:'sorriso'});Q.forEach((b,i)=>dorme(b,t+i,{x:-7+i*1.75,z:i%2?3.4:5.6,y:i%2?1.1:0,ry:PI}));va.position.set(7,0,6);va.rotation.y=PI+.6;
  c.faz(t,io(t/D),{p:[-6,6,14],a:[0,2.6,0],f:44},{p:[5,6.4,13],a:[0,2.6,-1],f:44},{abre:.12,foco:[0,2.6,2]})}}},{varre:1});
// 43 — o único celular ligado é o do cachorro
p(43,0,({D})=>{const s=praca('tarde',{povo:0,palco:1}),[cao,tr]=caoTripe(s,0,3.4,'');tr.userData.cel.userData.tela('',{rec:1,fundo:'#c8643a',fundo2:'#5a2a1a'});const Q=[120,121,122].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{tr.userData.rec(t);Q.forEach((b,i)=>dorme(b,t+i,{x:-4+i*4,z:1,y:0,ry:0}));c.faz(t,io(t/D),{p:[2,2.6,11],a:[0,1.6,3.6],f:38},{p:[1,2.4,10],a:[0,1.6,3.6],f:37},{abre:.35,foco:[0,1.6,3.6]})}}},{varre:1});
// 44 — gravando o teto (o celular do cachorro apontado pro teto do coreto)
p(44,0,({D})=>{const s=praca('tarde',{povo:0,festa:1}),co=F.coreto(s);co.position.set(0,0,0);const cao=H.cachorro(s,{s:1.3}),ce=X.celular(s,{s:.8});ce.rotation.x=-PI/2;ce.position.set(.8,1.62,1);ce.userData.tela('',{rec:1,fundo:'#f4efe4'});cao.position.set(-2,1.4,.4);cao.rotation.set(0,.6,0);
 return{s,f:(t,c)=>{cao.scale.y=1.3*(1+.02*S(t*2));c.faz(t,io(t/D),{p:[4.4,4.4,9],a:[-.6,2.4,.6],f:40},{p:[3.4,3.6,7],a:[-.8,2.4,.6],f:40},{abre:.1,foco:[0,2,1]})}}},{varre:1});
export const planos=()=>P;
export const SONS=[[3,'Queima',0,'tum',.3],[23,'chega!',0,'tum',.5],[26,'Explodiu',0,'tum',.6],[29,'desmaiou',.1,'tum',.5]];
