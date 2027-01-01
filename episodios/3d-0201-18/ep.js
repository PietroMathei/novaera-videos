// QUEM RI FICA LEVE — Nesta Cidade 0201-18 — fantasia única, engraçada e emocionante. Detalhes que voltam: a gaita do seu Bené e o lenço roxo da gaveta.
// Peças novas (motor3d/leve.js): buracoCalcada, colher, gaita, piano, comoda, lencoRoxo, pedrinhas, bolhasRiso (criatura); lugares: ruaAmarela e salaAmarela.
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as H from '/chuva.js';import * as F from '/festa.js';import * as X from '/canal.js';import * as V from '/leve.js';
export const GANCHO='';
export const CHAVES='ri leve verdade risada peso flutua padeiro ventilador pedras voando outro pesado afunda areia calçada bené amarela joelho colher gaita piano ninguém gaveta lenço roxo lavanda lia rir pavê cintura bananeira gato riu não peito cabeça mãos queixo volta ajudar palhaço telhado nada ideia divide mão leveza palmo afundar pé barriga bolso dois repolho tremeu bigode enferrujada velha pipoca rolha gola praça rindo paletó doze sozinha voando dançando hoje';
const R=L.ELENCO26,PIPO=ELENCO.pipo,PAD=R.padeiro,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const BENE={pele:'escura',cabelo:'calvo',cor:'grisalho',olho:'#4a3a2a',roupa:'terno',camisa:'#8a6a4a',camisa2:'#f4ecd8',gravata:'#8a4fc8',calca:'#5a4a3a',sapato:'#3a2a20',bigode:1,idade:1,altura:1.02,semente:71};
const PROF={...figurante(31),roupa:'vestido',camisa:'#2f9f95',cabelo:'coque',oculos:1,semente:31},MED={...figurante(44),roupa:'camisa',camisa:'#f4f4f4',camisa2:'#dfeaff',oculos:1,semente:44};
const PALH={...figurante(52),roupa:'macacao',camisa:'#ffd23a',camisa2:'#e0483e',calca:'#4aa8ff',cabelo:'black',cor:'ruivo',semente:52};
const N={nd:[90,520]},BZ=3.2;
const via=(t,D,c,A,Z0,o={})=>c.faz(t,io(t/D),A,Z0,{abre:.35,...o});
const Vv=new T.Vector3(),mao=(q,m='D')=>{q.raiz.updateMatrixWorld(true);q[m=='D'?'maoD':'maoE'].getWorldPosition(Vv);return[Vv.x,Vv.y,Vv.z]};
// profundidade do afundado (adulto): joelho -1.3, cintura -2.3, peito -3.1, cabeça -3.5
const FUNDO={joelho:-1.3,cintura:-2.1,peito:-2.6,cabeca:-2.95};
const rua=(cl='manha',o={})=>{const s=cena(cl,{raio:o.raio||16,foco:o.foco||[0,2,BZ],nuvens:false,extra:{...N,...o.extra}});V.ruaAmarela(s,{noite:cl=='noite'});if(o.buraco!=null){const b=V.buracoCalcada(s,{r:o.r||1.3});b.position.set(o.bx||0,0,BZ);b.userData.poe(o.buraco);s.bu=b}return s};
const sala=(cl='dentro')=>{const s=cena(cl,{raio:9,foco:[0,3,-3]});s.A=V.salaAmarela(s);return s};
const praca=(cl='tarde',o={})=>{const s=cena(cl,{raio:o.raio||24,foco:o.foco||[0,4,0],nuvens:false,extra:{...N,...o.extra}});L.praca(s,{festa:1,morros:0,leao:[9,-9.5]});W.encosta(s,{prefZ:-30});return s};
const flu=(t,i,h)=>h+.25*S(t*2+i*1.7);
const bene=(s,o={})=>{const q=B(s,BENE);return q};
// ============ 1 — abertura: close no Pipo "nesta cidade" e a câmera se afasta: gente flutuando na rua
p(1,0,({D})=>{const s=rua('manha',{raio:30}),q=B(s,PIPO),Q=[11,12,13].map(k=>B(s,figurante(k)));return{s,f:(t,c,v)=>{const u=io((t-.5)/(D-.3));q.poe(t,{x:0,z:4,ry:.1,pose:[[0,'idle'],[1.4,'festa']],cara:[[0,'esperto'],[1.2,'rindo']],fala:v,up:.15*Math.max(0,S(t*3))});
 Q.forEach((f,i)=>f.poe(t+i,{x:-6+i*6,y:flu(t,i,2+i*1.4),z:1.6-i,ry:.4-i*.3,pose:i%2?'festa':'acenar',cara:'rindo'}));c.faz(t,u,{p:[-.3,3.4,8.2],a:[0,3.3,4],f:30},{p:[1,6,20],a:[0,4.6,1],f:44},{abre:lerp(.75,.15,u),foco:[0,3.3,4.2]})}}},{n:'abertura'});
p(1,'De',({D})=>{const s=rua('manha',{raio:20}),Q=[14,15,16,17].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Q.forEach((f,i)=>f.poe(t+i*.3,{x:-4.5+i*3,y:flu(t,i,1+i*.9),z:2+(i%2),ry:.3*S(i),pose:'festa',cara:'rindo'}));via(t,D,c,{p:[0,2,14],a:[0,4,2],f:40},{p:[2,1.6,12],a:[0,5,2],f:42},{foco:[0,4,2]})}}},{varre:1});
// 2 — cada risada tira um pouquinho do peso da pessoa (ela sobe um degrau a cada "ha")
p(2,0,({D})=>{const s=rua('manha'),f=B(s,figurante(18)),bo=V.bolhasRiso(s,{x:0,y:3.6,z:3,n:10,r:1.2,h:4});return{s,f:(t,c)=>{const k=Math.floor(t*2.2),y=k*.45+.45*io((t*2.2)%1);bo.userData.poe(t,0,1);bo.position.y=3.6+y;f.poe(t,{x:0,y,z:3,ry:.1,pose:'festa',cara:'rindo',sq:.06*treme((t*2.2)%1/2.2,12,5)});
 via(t,D,c,{p:[1.6,3,11],a:[0,3.2,3],f:40},{p:[.6,4,10],a:[0,4.4,3],f:40},{foco:[0,3.6,3]})}}},{varre:1});
// 3 — quem ri muito, flutua. O padeiro vai trabalhar a meio metro do chão.
p(3,0,({D})=>{const s=praca('manha',{raio:30}),Q=[21,22,23,24,25].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Q.forEach((f,i)=>f.poe(t+i*.4,{x:-8+i*4,y:flu(t,i,3+i%3*1.5),z:-1+(i%2)*3,ry:.3*S(i*2),pose:['festa','acenar','sentar','festa','cima'][i],cara:'rindo'}));
 via(t,D,c,{p:[0,1.6,16],a:[0,5,0],f:44},{p:[3,1.4,14],a:[0,7,0],f:46},{foco:[0,5,0]})}}},{varre:1});
p(3,'O',({D})=>{const s=cena('manha',{raio:16,foco:[0,2,-2],nuvens:false,extra:N});L.padaria(s);W.encosta(s,{prefZ:-26});const q=B(s,PAD),bj=H.bandeja(null,{n:0,s:1});q.pega(bj,'D',0,-.3,.6,[PI/2,0,0]);const pa=[...Array(5)].map((_,i)=>bola(bj,mat('#d89a4a',{roughness:.7}),.3,-.6+i*.3,.3,0,1.6,.8,1));
 return{s,f:(t,c)=>{const x=lerp(5,-1,t/D);q.poe(t,{x,y:flu(t,0,1.2),z:1.8,ry:-PI/2,pose:'andar',cara:'rindo'});q.bracoD.rotation.set(-1.5,0,0);E.poeira&&0;via(t,D,c,{p:[x+1,3.6,11],a:[x,4,1.8],f:40},{p:[x-1,3.4,10.4],a:[x,4.2,1.8],f:40},{foco:[x,4,1.8]})}}},{varre:1});
// 4 — a professora dá aula pendurada no ventilador
p(4,0,({D})=>{const s=cena('dentro',{raio:9,foco:[0,4,-2]});E.quarto(s,{parede:'papel|#cfe6d8|#b8d4c4',jan:[2.9]});const lo=bloco(s,mat('#2a4a3a'),7,3.2,.1,0,2.8,-5.4,.03);texto(s,'2 + 2',{h:.7,cor:'#fff',borda:null,x:-1.4,y:4.6,z:-5.3});
 const ve=X.ventiladorTeto(s,{s:1.2});ve.position.set(0,8.2,-1);const pr=B(s,PROF);const Al=[...Array(6)].map((_,i)=>{const a=B(s,figurante(60+i));a.raiz.scale.setScalar(.8);return a});for(let i=0;i<6;i++){E.mesa?.(s,-3+(i%3)*3,2.6+Math.floor(i/3)*2.6,{w:1.6,d:1})}
 return{s,f:(t,c)=>{ve.userData.poe(t*.35);const a=t*.35*3.2;pr.poe(t,{x:C(a)*1.9,y:3,z:-1+S(a)*1.9,ry:-a+PI,pose:'pendura',cara:'rindo',fala:.5*Math.abs(S(t*7))});Al.forEach((q,i)=>q.poe(t,{x:-3+(i%3)*3,z:3.4+Math.floor(i/3)*2.6,ry:PI,pose:'sentar',cara:'feliz',olha:[0,.6]}));
 via(t,D,c,{p:[3,5.4,8.4],a:[0,5,-1.6],f:54},{p:[-2,5.6,8.2],a:[0,5.2,-1.6],f:54},{foco:[0,5,-1]})}}},{varre:1});
// 5 — e eu? eu rio de tudo. Ando com duas pedras no bolso pra não sair voando.
p(5,0,({D})=>{const s=rua('manha'),q=B(s,PIPO);return{s,f:(t,c,v)=>{const y=.5*Math.abs(S(t*3))*clamp(t-.6);q.poe(t,{x:0,y,z:3.6,ry:.1,pose:[[0,'idle'],[.6,'festa']],cara:[[0,'esperto'],[.5,'rindo']],fala:v});via(t,D,c,{p:[-.6,3.6,9],a:[0,3.2,3.6],f:36},{p:[.4,4,9.6],a:[0,3.6,3.6],f:38},{foco:[0,3.2,3.8]})}}},{varre:1});
p(5,'Ando',({D,em})=>{const s=rua('manha'),q=B(s,PIPO),pd=V.pedrinhas(null,{n:2,s:1.4});q.pega(pd,'D',0,-.5,.3);return{s,f:(t,c)=>{const k=io(clamp((t-.4)/.8));q.poe(t,{x:0,y:.6*(1-k)+.2*S(t*4)*(1-k),z:3.6,ry:.3,pose:[[0,'segurar'],[1.2,'orgulho']],cara:'esperto',olha:[.3,-.4]});pd.userData.poe(t);pd.visible=t<1.1;
 via(t,D,c,{p:[2.4,3.6,10.4],a:[.3,2.6,3.6],f:36},{p:[1.6,3.4,9.6],a:[.3,2.5,3.6],f:34},{foco:[.2,2.5,3.8]})}}},{varre:1});
// 6 — só que tem o outro lado (o céu fecha; a casa amarela lá no fim da rua)
p(6,0,({D})=>{const s=rua('sepia',{raio:20});return{s,f:(t,c)=>{via(t,D,c,{p:[-10,3,14],a:[0,3,-3],f:40},{p:[-6,2.6,12],a:[0,3,-3],f:38},{foco:[0,3,-2]})}}},{varre:2});
// 7 — quem para de rir fica pesado. E afunda no chão.
p(7,0,({D})=>{const s=rua('sepia',{buraco:0}),f=B(s,figurante(33));return{s,f:(t,c)=>{f.poe(t,{x:0,z:BZ,ry:.1,pose:'triste',cara:'triste',sq:.05*clamp(t)});via(t,D,c,{p:[1.6,3.6,11],a:[0,3,BZ],f:38},{p:[.6,3.2,10],a:[0,3,BZ],f:36},{foco:[0,3,BZ]})}}},{varre:1});
p(7,'E',({D})=>{const s=rua('sepia',{buraco:1}),f=B(s,figurante(33));[0,.5].forEach(t0=>E.poeira(s,0,0,BZ,t0,{n:16,r:1.8,cor:'#cbc3b5'}));return{s,f:(t,c)=>{const k=io(clamp(t/1));s.bu.userData.poe(k);f.poe(t,{x:0,y:lerp(0,FUNDO.joelho,k),z:BZ,ry:.1,pose:'triste',cara:[[0,'triste'],[.3,'susto']],sq:.06*treme(t,12,3)});c.bate(t,.06);
 via(t,D,c,{p:[-1.6,4.4,10.6],a:[0,2,BZ],f:38},{p:[-.6,4,9.6],a:[0,1.6,BZ],f:36},{foco:[0,2,BZ]})}}},{varre:1});
// 8 — igual pé na areia. Só que na calçada.
p(8,0,({D})=>{const s=rua('sepia',{buraco:0,r:.7}),f=B(s,figurante(33));[0,.4,.8].forEach(t0=>E.poeira(s,0,0,BZ,t0,{n:10,r:1,cor:'#cbc3b5'}));return{s,f:(t,c)=>{const k=io(clamp(t/D));s.bu.userData.poe(k);f.poe(t,{x:0,y:lerp(0,-.8,k),z:BZ,ry:.1,pose:'idle',cara:'triste'});
 c.faz(t,io(t/D),{p:[3,1.8,10.6],a:[0,.9,BZ],f:36},{p:[2.2,1.5,9.6],a:[0,.7,BZ],f:34},{abre:.4,foco:[0,.6,BZ]})}}},{varre:1});
// 9 — o seu Bené, da casa amarela, tava afundado até o joelho
p(9,0,({D})=>{const s=rua('manha',{buraco:1,raio:24}),q=bene(s);return{s,f:(t,c)=>{q.poe(t,{x:0,y:FUNDO.joelho,z:BZ,ry:.05,pose:'triste',cara:'triste',olha:[0,-.2]});via(t,D,c,{p:[-4,8,18],a:[0,3,-2],f:42},{p:[-1.2,4.4,12.4],a:[0,2.6,BZ],f:38},{foco:[0,2.6,BZ]})}}},{varre:1});
// 10 — toda manhã ele cavava o próprio pé com uma colher
p(10,0,({D})=>{const s=rua('manha',{buraco:1}),q=bene(s),co=V.colher(null,{s:1.2});q.pega(co,'D',0,-.45,.2,[PI,0,0]);E.poeira(s,.6,0,BZ+.6,.3,{n:8,r:.6});E.poeira(s,.6,0,BZ+.6,1.1,{n:8,r:.6});return{s,f:(t,c)=>{q.poe(t,{x:0,y:FUNDO.joelho,z:BZ,ry:.2,pose:'agachar',cara:'triste',incl:.5,olha:[0,-.8]});q.bracoD.rotation.x=-1.2-.5*Math.abs(S(t*5));
 via(t,D,c,{p:[3.8,3.6,11],a:[.2,1.8,BZ],f:38},{p:[3,3.4,10.2],a:[.2,1.7,BZ],f:36},{foco:[.2,1.8,BZ]})}}},{varre:1});
// 11 — na sala dele tinha uma gaita em cima do piano. Ninguém lembrava dele tocando.
p(11,0,({D})=>{const s=sala();return{s,f:(t,c)=>{via(t,D,c,{p:[3,5,6],a:[-2.4,3,-4.6],f:42},{p:[.4,4.4,1],a:[-2.8,3.6,-4.5],f:38},{foco:[-2.8,3.6,-4.5]})}}},{varre:1});
p(11,'Ninguém',({D})=>{const s=sala();E.poeira(s,-2.9,3.6,-4.5,.2,{n:8,r:.5,cor:'#fff6de'});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-2.2,4.4,-2],a:[-2.9,3.7,-4.5],f:30},{p:[-2.6,4.2,-2.6],a:[-2.9,3.7,-4.5],f:28},{abre:.5,foco:[-2.9,3.7,-4.5]})}}},{varre:1});
// 12 — e na gaveta, guardado, um lenço roxo, dobrado, com cheiro de lavanda
p(12,0,({D})=>{const s=sala();return{s,f:(t,c)=>{s.A.co.userData.poe(io(clamp((t-.3)/.8))*.8);s.A.le.userData.poe(t,0);c.faz(t,io(t/D),{p:[5.8,5.6,1.8],a:[3.4,2.3,-3],f:40},{p:[5.4,5.2,1],a:[3.4,2.3,-3],f:38},{abre:.45,foco:[3.4,2.5,-3]})}}},{varre:1});
p(12,'com',({D})=>{const s=sala();s.A.co.userData.poe(.8);E.vapor(s,3.4,2.6,-3.4,{n:10,h:2.4,esc:.8});return{s,f:(t,c)=>{s.A.le.userData.poe(t,0);c.faz(t,io(t/D),{p:[6.2,4.8,1],a:[3.4,2.6,-3],f:40},{p:[5.8,5,.4],a:[3.4,2.9,-3],f:38},{abre:.45,foco:[3.4,2.7,-3]})}}},{varre:1});
// 13 — desde que a dona Lia foi embora, ele não ria (o retrato no piano; ele na janela)
p(13,0,({D})=>{const s=sala();return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[.4,4.6,.4],a:[-1.6,3.7,-4.7],f:38},{p:[0,4.4,-.6],a:[-1.4,3.8,-4.7],f:32},{abre:.5,foco:[-1,3.9,-4.7]})}}},{varre:1});
p(13,'ele',({D})=>{const s=rua('tarde',{buraco:1}),q=bene(s);return{s,f:(t,c)=>{q.poe(t,{x:0,y:FUNDO.joelho,z:BZ,ry:-.1,pose:'triste',cara:'triste',olha:[-.4,-.3]});c.faz(t,io(t/D),{p:[1.6,3.4,10.6],a:[0,2.6,BZ],f:34},{p:[1,3.3,9.8],a:[0,2.6,BZ],f:32},{abre:.55,foco:[0,2.6,BZ]})}}},{varre:1});
// 14 — eu resolvi fazer o seu Bené rir
p(14,0,({D})=>{const s=rua('manha',{buraco:1}),q=B(s,PIPO),b=bene(s);return{s,f:(t,c,v)=>{const x=lerp(-5,-2.2,io(clamp(t/.9)));q.poe(t,{x,z:BZ+1,ry:PI/2-.3,pose:[[0,'andar'],[.9,'orgulho']],cara:'decidido',fala:v});b.poe(t,{x:0,y:FUNDO.joelho,z:BZ,ry:-.5,pose:'triste',cara:'triste'});
 via(t,D,c,{p:[-4,3.8,13],a:[-1.4,2.6,BZ],f:40},{p:[-2.8,3.8,12.4],a:[-1.2,2.6,BZ],f:38},{foco:[-1.4,2.6,BZ+.6]})}}},{varre:1});
// 15 — primeiro dia, contei a piada do pavê. Ele afundou até a cintura.
p(15,0,({D})=>{const s=rua('manha',{buraco:1}),q=B(s,PIPO),b=bene(s);return{s,f:(t,c,v)=>{q.poe(t,{x:-2.4,z:BZ+1,ry:.9,pose:[[0,'apontar'],[.8,'festa'],[1.6,'apontar']],cara:'rindo',fala:v,up:.2*Math.abs(S(t*4))});b.poe(t,{x:0,y:FUNDO.joelho,z:BZ,ry:-.5,pose:'triste',cara:'neutro'});
 via(t,D,c,{p:[-5,3.8,12.4],a:[-1.2,2.6,BZ],f:40},{p:[-4,3.6,11.8],a:[-1,2.6,BZ],f:40},{foco:[-1.2,2.6,BZ]})}}},{varre:1});
p(15,'Ele',({D})=>{const s=rua('manha',{buraco:1,r:1.5}),b=bene(s);E.poeira(s,0,0,BZ,.1,{n:18,r:2});return{s,f:(t,c)=>{const k=io(clamp(t/.9));b.poe(t,{x:0,y:lerp(FUNDO.joelho,FUNDO.cintura,k),z:BZ,ry:-.1,pose:'triste',cara:'triste',sq:.04*treme(t-.9,10,4)});c.bate(t,.05);
 via(t,D,c,{p:[1.6,3.6,11.4],a:[0,2.2,BZ],f:38},{p:[.8,3.2,10.6],a:[0,2,BZ],f:36},{foco:[0,2,BZ]})}}},{varre:1});
// 16 — segundo dia, plantei bananeira. Caí em cima do gato.
p(16,0,({D})=>{const s=rua('manha',{buraco:1,r:1.5}),q=B(s,PIPO),b=bene(s),g=F.gato(s,{s:1.4});return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.5));q.poe(t,{x:-2.6,y:k*3.9,z:BZ+1.2,ry:.6,rx:0,rz:k*PI,pose:[[0,'agachar'],[.5,'cima']],cara:'rindo'});b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.5,pose:'triste',cara:'neutro',olha:[-.5,0]});g.position.set(-4.4,0,BZ+1.6);g.rotation.y=.8;
 via(t,D,c,{p:[-1,3.4,11],a:[-2.4,2.4,BZ+1],f:40},{p:[-.4,3,10],a:[-2.6,2.2,BZ+1],f:38},{foco:[-2.6,2.2,BZ+1]})}}},{varre:1});
p(16,'Caí',({D})=>{const s=rua('manha',{buraco:1,r:1.5}),q=B(s,PIPO),g=F.gato(s,{s:1.4});return{s,f:(t,c)=>{const k=io(clamp(t/.45));q.poe(t,{x:lerp(-2.6,-4.1,k),y:lerp(3.9,.8,k*k),z:BZ+1.4,ry:.6,rz:lerp(PI,PI/2,k),pose:'caido',cara:[[0,'susto'],[.5,'vergonha']]});g.position.set(-4.4,0,BZ+1.6);g.scale.set(1.4,1.4*(1-.5*clamp((t-.4)*4)*(t<1.2?1:0)),1.4);g.rotation.y=.8;
 if(t>.45)c.bate(t-.45,.1);via(t,D,c,{p:[-1,3.6,12],a:[-3.8,1.4,BZ+1.4],f:40},{p:[-1.6,3.4,11.2],a:[-3.8,1.4,BZ+1.4],f:38},{foco:[-3.8,1.2,BZ+1.4]})}}},{varre:1});
// 17 — o gato riu. O seu Bené, não.
p(17,0,({D})=>{const s=rua('manha',{buraco:1,r:1.5}),g=F.gato(s,{s:1.4}),bo=V.bolhasRiso(s,{x:-4.4,y:1.6,z:BZ+1.6,n:6,r:.6,h:3});return{s,f:(t,c)=>{const y=.9*io(clamp(t/1))+.15*S(t*6);g.position.set(-4.4,y,BZ+1.6);g.rotation.set(.2*S(t*14),.6,.15*S(t*10));bo.userData.poe(t,0,1);bo.position.y=1.6+y;
 via(t,D,c,{p:[-2,3,11.6],a:[-4.4,1.6,BZ+1.6],f:38},{p:[-2.6,2.8,10.8],a:[-4.4,1.8,BZ+1.6],f:36},{foco:[-4.4,1.4,BZ+1.6]})}}},{varre:1});
p(17,['O',1],({D})=>{const s=rua('manha',{buraco:1,r:1.5}),b=bene(s);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:0,pose:'triste',cara:'neutro',olha:[0,0]});c.faz(t,io(t/D),{p:[.3,2.4,9.6],a:[0,2.1,BZ],f:30},{p:[.2,2.4,8.8],a:[0,2.1,BZ],f:28},{abre:.55,foco:[0,2.1,BZ]})}}},{varre:1});
// 18 — terceiro dia, ele tava afundado até o peito (chuvinha)
p(18,0,({D})=>{const s=rua('chuva',{buraco:1,r:1.7}),b=bene(s),gc=X.guardaChuva(s,{s:1,cor:'#8a4fc8'});return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.peito,z:BZ,ry:.1,pose:'triste',cara:'triste'});gc.position.set(.9,.2,BZ+.4);gc.rotation.z=-.25;
 via(t,D,c,{p:[-3,4,12],a:[0,1.4,BZ],f:40},{p:[-1.6,3.4,10],a:[0,1.2,BZ],f:38},{foco:[0,1.2,BZ]})}}},{varre:1});
// 19 — só a cabeça e as mãos pra fora da calçada
p(19,0,({D})=>{const s=rua('chuva',{buraco:1,r:1.7}),b=bene(s);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cabeca,z:BZ,ry:0,pose:'cima',cara:'triste',olha:[0,.2]});c.faz(t,io(t/D),{p:[1.6,1.8,7],a:[0,1.1,BZ],f:34},{p:[.8,1.4,6.4],a:[0,1.1,BZ],f:32},{abre:.5,foco:[0,1.1,BZ]})}}},{varre:1});
// 20 — o médico falou: se chegar no queixo, não tem mais volta
p(20,0,({D})=>{const s=rua('chuva',{buraco:1,r:1.7}),b=bene(s),m=B(s,MED);return{s,f:(t,c,v)=>{b.poe(t,{x:0,y:FUNDO.cabeca,z:BZ,ry:.3,pose:'cima',cara:'triste',olha:[.4,.3]});m.poe(t,{x:1.8,z:BZ+.6,ry:-.9,pose:[[0,'agachar'],[.8,'apontar']],cara:'duvida',fala:v});
 via(t,D,c,{p:[-2.4,3,9],a:[.8,1.6,BZ],f:38},{p:[-1.6,2.8,8.2],a:[.8,1.8,BZ],f:36},{foco:[.8,1.6,BZ+.3]})}}},{varre:1});
// 21 — a cidade inteira veio ajudar
p(21,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:30}),b=bene(s),Pv=L.povinho(s,{n:70,pos:i=>{const a=PI*.1+i/70*PI*.8,r=7+(i%4)*1.3;return[C(a)*r*1.6,0,BZ+S(a)*r]},ry:i=>{const a=PI*.1+i/70*PI*.8;return Math.atan2(-C(a),-S(a))},pula:(i,t)=>.2*Math.abs(S(t*4+i))});
 return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cabeca,z:BZ,ry:0,pose:'cima',cara:'triste'});via(t,D,c,{p:[0,19,14],a:[0,1,BZ],f:42},{p:[4,16,13],a:[0,1,BZ+1],f:40},{foco:[0,1,BZ]})}}},{varre:1});
// 22 — o palhaço da praça fez o show inteiro. Flutuou até o telhado. O seu Bené, nada.
p(22,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),pa=B(s,PALH);F.narizVermelho(pa,{r:.2});const Bo=[0,1,2].map(i=>bola(s,mat(['#e0483e','#ffd23a','#4aa8ff'][i]),.28,0,0,0));return{s,f:(t,c)=>{pa.poe(t,{x:-2.8,z:BZ+2.4,ry:.3,pose:'cima',cara:'rindo',up:.2*Math.abs(S(t*5))});
 const m=mao(pa,'D'),n=mao(pa,'E');Bo.forEach((b,i)=>{const u=(t*1.6+i/3)%1;b.position.set(lerp(m[0],n[0],u),m[1]+.3+2.2*S(PI*u),m[2]+.2)});via(t,D,c,{p:[-5.4,3.6,11],a:[-2.8,3.6,BZ+2.4],f:38},{p:[-4,3.4,10.4],a:[-2.8,3.8,BZ+2.4],f:36},{foco:[-2.8,3.4,BZ+2.4]})}}},{varre:1});
p(22,'Flutuou',({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:24}),pa=B(s,PALH);F.narizVermelho(pa,{r:.2});return{s,f:(t,c)=>{const y=lerp(0,6.4,io(clamp(t/D)));pa.poe(t,{x:-2,y,z:-3.2+y*.15,ry:.3,pose:'festa',cara:'rindo'});via(t,D,c,{p:[3,2,12],a:[-2,3+y*.7,-2],f:42},{p:[2,1.6,11],a:[-2,4+y,-3],f:44},{foco:[-2,3+y,-2]})}}},{varre:1});
p(22,['O',3],({D})=>{const s=rua('manha',{buraco:1,r:1.7}),b=bene(s);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cabeca,z:BZ,ry:0,pose:'cima',cara:'neutro',olha:[0,0]});c.faz(t,io(t/D),{p:[0,1.3,6.6],a:[0,1.1,BZ],f:30},{p:[0,1.3,6],a:[0,1.1,BZ],f:28},{abre:.6,foco:[0,1.1,BZ]})}}},{varre:1});
// 23 — aí eu tive uma ideia. Leveza se divide.
p(23,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:-2.6,z:BZ+1.2,ry:.5,pose:[[0,'pensar'],[1,'apontar']],cara:[[0,'duvida'],[.9,'esperto']],fala:v,up:.3*salto(t-.9,.6)[0]});c.faz(t,io(t/D),{p:[-3.4,3.2,9.6],a:[-2.6,2.8,BZ+1.2],f:34},{p:[-3,3.1,8.8],a:[-2.6,2.8,BZ+1.2],f:32},{abre:.6,foco:[-2.6,2.8,BZ+1.4]})}}},{varre:1});
// 24 — quando duas pessoas dão a mão, o peso das duas vira um só
p(24,0,({D})=>{const s=rua('manha',{raio:20}),a=B(s,figurante(71)),b=B(s,figurante(72));return{s,f:(t,c)=>{const k=io(clamp((t-.6)/1.2));a.poe(t,{x:-1,y:lerp(2.2,.4,k),z:BZ,ry:.6,pose:'festa',cara:'rindo'});b.poe(t,{x:1,y:lerp(-1.4,.4,k),z:BZ,ry:-.6,pose:'triste',cara:[[0,'triste'],[1.4,'feliz']]});
 a.bracoD.rotation.set(-.8,0,-.6);b.bracoE.rotation.set(-.8,0,.6);via(t,D,c,{p:[0,3.6,12],a:[0,2.6,BZ],f:40},{p:[.6,3.4,11],a:[0,2.6,BZ],f:38},{foco:[0,2.6,BZ]})}}},{varre:1});
// 25 — eu segurei a mão do seu Bené, com toda a minha leveza
p(25,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b=bene(s);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cabeca,z:BZ,ry:-.5,pose:'cima',cara:'duvida'});q.poe(t,{x:-1.7,z:BZ+.5,ry:.9,pose:[[0,'agachar'],[.4,'puxar']],cara:'decidido',incl:.3});
 via(t,D,c,{p:[2.6,3.6,10.4],a:[-.8,1.8,BZ],f:38},{p:[2,3.4,9.6],a:[-.8,1.8,BZ],f:36},{foco:[-.8,1.8,BZ]})}}},{varre:1});
// 26 — ele subiu um palmo. Saiu da calçada até a cintura.
p(26,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b=bene(s);E.poeira(s,0,0,BZ,.2,{n:14,r:1.6});return{s,f:(t,c)=>{const k=io(clamp((t-.2)/1.4));b.poe(t,{x:0,y:lerp(FUNDO.cabeca,FUNDO.cintura,k),z:BZ,ry:-.5,pose:'puxar',cara:[[0,'susto'],[1,'emocao']]});q.poe(t,{x:-1.7,z:BZ+.5,ry:.9,pose:'puxar',cara:'decidido'});
 via(t,D,c,{p:[-4,3.4,10],a:[-.8,2,BZ],f:40},{p:[-3,3.2,9.4],a:[-.8,2.2,BZ],f:38},{foco:[-.8,2.2,BZ]})}}},{varre:1});
// 27 — e eu comecei a afundar
p(27,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b2=V.buracoCalcada(s,{r:.9});b2.position.set(-1.7,0,BZ+.5);E.poeira(s,-1.7,0,BZ+.5,.1,{n:10,r:1});return{s,f:(t,c)=>{const k=io(clamp(t/D));b2.userData.poe(k);q.poe(t,{x:-1.7,y:lerp(0,-.8,k),z:BZ+.5,ry:.9,pose:'puxar',cara:[[0,'decidido'],[.5,'susto']]});
 c.faz(t,io(t/D),{p:[-4.6,2.6,10.6],a:[-1.7,1.5,BZ+.5],f:38},{p:[-4,2.4,9.8],a:[-1.7,1.3,BZ+.5],f:36},{abre:.4,foco:[-1.7,1.4,BZ+.5]})}}},{varre:1});
// 28 — o peso dele era muito. Pé, joelho, barriga.
const pipoAfunda=(y0,y1,cam)=>({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b=bene(s),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+.5);return{s,f:(t,c)=>{const k=io(clamp(t/(D*.7)));q.poe(t,{x:-1.7,y:lerp(y0,y1,k),z:BZ+.5,ry:.9,pose:y1<-1.6?'cima':'puxar',cara:'medo',sq:.05*treme(t,10,4)});b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.5,pose:'puxar',cara:'susto'});c.bate(t,.03);via(t,D,c,cam[0],cam[1],{foco:cam[1].a})}}};
p(28,0,pipoAfunda(-.8,-.8,[{p:[-5,3.6,11],a:[-.8,2,BZ],f:40},{p:[-4,3.4,10],a:[-.8,2,BZ],f:38}]),{varre:1});
p(28,'Pé,',pipoAfunda(-.8,-1.1,[{p:[-4,2,9],a:[-1.7,1.6,BZ],f:36},{p:[-3.6,1.8,8.4],a:[-1.7,1.4,BZ],f:34}]),{varre:1});
p(28,'joelho,',pipoAfunda(-1.1,-1.5,[{p:[-1,2,9],a:[-1.7,1.4,BZ],f:36},{p:[-.6,1.8,8.4],a:[-1.7,1.2,BZ],f:34}]),{varre:1});
p(28,'barriga.',pipoAfunda(-1.5,-1.9,[{p:[-3.6,3,10.6],a:[-1.2,1.6,BZ],f:38},{p:[-3,2.8,10],a:[-1.2,1.5,BZ],f:36}]),{varre:1});
// 29 — fiquei só com a cabeça pra fora, bem na frente dele. As pedras ainda no bolso.
p(29,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b=bene(s),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);return{s,f:(t,c)=>{q.poe(t,{x:-1.7,y:-2.2,z:BZ+1.6,ry:2.33,pose:'idle',cara:'medo',olha:[0,.3]});b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.8,pose:'triste',cara:'susto',olha:[0,-.5]});
 via(t,D,c,{p:[-5.6,3.6,11],a:[-.8,1.4,BZ+.8],f:40},{p:[-4.8,3.2,10.2],a:[-.8,1.4,BZ+.8],f:38},{foco:[-.8,1.4,BZ+.8]})}}},{varre:1});
p(29,'As',({D})=>{const s=cena('cova',{raio:6,foco:[0,-2,0]});bloco(s,mat('#fff',{t:'pedra|#6a5a4a|#5a4a3a'}),14,8,4,0,-8,-3.2,.05);bloco(s,mat('#fff',{t:'ladrilho|#d9d2c6|#cbc3b5',rx:4,ry:2}),14,.3,6,0,-.3,0,.02);for(const x of[-7,7])bloco(s,mat('#fff',{t:'pedra|#6a5a4a|#5a4a3a'}),.4,8,6,x,-8,0,.05);const q=B(s,PIPO),pd=V.pedrinhas(s,{n:2,s:1.2});lampadaLuz(s,'#ffc46b',14,8,1,-1.6,4);return{s,f:(t,c)=>{q.poe(t,{x:0,y:-3.55,z:0,ry:0,pose:'idle',cara:'medo'});pd.position.set(-.2,-2.15,.62);pd.userData.poe(t);
 c.faz(t,io(t/D),{p:[2.6,-1.4,6],a:[.2,-1.6,0],f:40},{p:[2.2,-1.6,5.4],a:[.2,-1.7,0],f:38},{abre:.4,foco:[.2,-1.6,.3]})}}},{varre:1});
// 30 — e eu, sem pensar, falei: seu Bené, agora o senhor tem que rir por dois
p(30,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);lampadaLuz(s,'#ffe0a0',4,5,-1.7,2,BZ+4);return{s,f:(t,c,v)=>{q.poe(t,{x:-1.7,y:-2.2,z:BZ+1.6,ry:2.33,pose:'idle',cara:[[0,'duvida'],[1.4,'esperto'],[3,'sorriso']],fala:v,olha:[0,.1]});
 c.faz(t,io(t/D),{p:[.8,1.5,BZ-.2],a:[-1.7,1.1,BZ+1.6],f:36},{p:[.5,1.4,BZ+.2],a:[-1.7,1.1,BZ+1.6],f:32},{abre:.6,foco:[-1.7,1.1,BZ+1.6]})}}},{varre:1});
// 31 — ele olhou pra minha cabeça, plantada na calçada que nem repolho
p(31,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),b=bene(s);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.8,pose:'triste',cara:'duvida',olha:[0,-.7]});c.faz(t,io(t/D),{p:[-2.6,1.6,BZ+4.4],a:[0,2,BZ],f:34},{p:[-2.3,1.5,BZ+3.8],a:[0,2,BZ],f:30},{abre:.55,foco:[0,2,BZ]})}}},{varre:1});
p(31,'plantada',({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:20}),q=B(s,PIPO),b=bene(s),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);const rp=grupo(s,-4.6,0,BZ+2.2);for(let i=0;i<7;i++){const f=bola(rp,mat('#7fc857',{roughness:.7}),.55,0,.45,0,1,.8,1);f.rotation.set(i,i*2,0);f.scale.setScalar(1-i*.06)}
 return{s,f:(t,c)=>{q.poe(t,{x:-1.7,y:-2.2,z:BZ+1.6,ry:.2,pose:'idle',cara:'sorriso'});b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-1.4,pose:'triste',cara:'duvida',olha:[0,-.6]});c.faz(t,io(t/D),{p:[-3,9,12],a:[-2,.6,BZ+1.4],f:40},{p:[-2,10,10],a:[-2,.6,BZ+1.4],f:40},{abre:.3,foco:[-2,.6,BZ+1.4]})}}},{varre:1});
// 32 — e o canto da boca dele tremeu
p(32,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),b=bene(s);lampadaLuz(s,'#ffe0a0',4,5,-1,3,BZ+4);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.6,pose:'triste',cara:[[0,'neutro'],[.5,'sorriso'],[.65,'neutro'],[.85,'sorriso']],olha:[-.3,-.6]});c.faz(t,io(t/D),{p:[-2.2,2.3,BZ+6.4],a:[0,2.1,BZ],f:30},{p:[-2,2.3,BZ+5.8],a:[0,2.1,BZ],f:27},{abre:.7,foco:[0,2.1,BZ]})}}},{varre:1});
// 33 — depois tremeu o bigode
p(33,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),b=bene(s);lampadaLuz(s,'#ffe0a0',4,5,-1,3,BZ+4);return{s,f:(t,c)=>{b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.6,pose:'triste',cara:'sorriso',olha:[-.3,-.6]});b.cabeca.rotation.z=.04*S(t*40);c.faz(t,io(t/D),{p:[-2,2.2,BZ+5.6],a:[0,2.1,BZ],f:26},{p:[-1.8,2.2,BZ+5.2],a:[0,2.1,BZ],f:23},{abre:.7,foco:[0,2.1,BZ]})}}},{varre:1});
// 34 — e saiu uma risada enferrujada, que parecia porta velha
p(34,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),b=bene(s),bo=V.bolhasRiso(s,{x:0,y:2.6,z:BZ+.6,n:10,r:1.2,h:5});return{s,f:(t,c,v)=>{bo.userData.poe(t,.3,1);b.poe(t,{x:0,y:FUNDO.cintura,z:BZ,ry:-.4,pose:[[0,'triste'],[.3,'festa']],cara:[[0,'sorriso'],[.25,'rindo']],fala:t>.3?.8*Math.abs(S(t*9)):0,sq:.05*Math.abs(S(t*9))});c.bate(t-.3,.04);
 via(t,D,c,{p:[-2,3.4,9],a:[0,2.6,BZ],f:36},{p:[-1.2,3.2,8],a:[0,2.8,BZ],f:34},{foco:[0,2.6,BZ]})}}},{varre:1});
// 35 — a risada encheu a gente de leveza de uma vez só
p(35,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:20}),q=B(s,PIPO),b=bene(s),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);const bo=V.bolhasRiso(s,{x:-.8,y:0,z:BZ+1,n:26,r:3,h:9});return{s,f:(t,c)=>{bo.userData.poe(t,0,1);q.poe(t,{x:-1.7,y:-2.2+.2*S(t*8),z:BZ+1.6,ry:.2,pose:'idle',cara:'rindo'});b.poe(t,{x:0,y:FUNDO.cintura+.2*S(t*8+1),z:BZ,ry:-.6,pose:'festa',cara:'rindo'});
 via(t,D,c,{p:[-1,6,13],a:[-.8,2.4,BZ],f:42},{p:[0,8,12],a:[-.8,3.4,BZ],f:44},{foco:[-.8,2,BZ]})}}},{varre:1});
// 36 — as minhas pedras pularam do bolso feito pipoca
p(36,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7}),q=B(s,PIPO),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);const pd=V.pedrinhas(s,{n:2,s:1.3});pd.position.set(-1.4,.4,BZ+1.9);return{s,f:(t,c)=>{pd.userData.poe(t,.3);q.poe(t,{x:-1.7,y:lerp(-2.2,-1.8,clamp(t)),z:BZ+1.6,ry:.2,pose:'idle',cara:[[0,'rindo'],[.4,'susto']]});
 via(t,D,c,{p:[.6,3,10.6],a:[-1.4,2,BZ+1.6],f:40},{p:[.2,3.2,10],a:[-1.4,2.8,BZ+1.6],f:40},{foco:[-1.4,2,BZ+1.6]})}}},{varre:1});
// 37 — o seu Bené saiu do chão feito rolha de garrafa
p(37,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:22}),b=bene(s);E.poeira(s,0,0,BZ,.25,{n:24,r:2.4});E.confete&&0;return{s,f:(t,c)=>{const u=t-.25,y=u<0?FUNDO.cintura:Math.min(FUNDO.cintura+26*u-13*u*u*0,FUNDO.cintura+9*out(clamp(u/.6)));b.poe(t,{x:0,y,z:BZ,ry:-.3,pose:'festa',cara:'rindo',sq:u>0&&u<.15?-.15:0});if(u>0)c.bate(u,.12);
 via(t,D,c,{p:[-1,2,12],a:[0,2+Math.max(0,y)*.6,BZ],f:42},{p:[0,1.8,12],a:[0,4+Math.max(0,y)*.7,BZ],f:44},{foco:[0,3+Math.max(0,y),BZ]})}}},{varre:1});
// 38 — e me puxou junto, pela gola
p(38,0,({D})=>{const s=rua('manha',{buraco:1,r:1.7,raio:22}),q=B(s,PIPO),b=bene(s),b2=V.buracoCalcada(s,{r:1});b2.position.set(-1.7,0,BZ+1.6);E.poeira(s,-1.7,0,BZ+1.6,.3,{n:14,r:1.4});return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.9));b.poe(t,{x:-1.7+1.1,y:4+k*1.5,z:BZ+1.6,ry:-.3,pose:'puxar',cara:'rindo'});q.poe(t,{x:-1.7,y:lerp(-2.2,1.6,k),z:BZ+1.6,ry:.3,pose:'cima',cara:[[0,'susto'],[.8,'rindo']]});
 via(t,D,c,{p:[-5,3,11],a:[-1.2,3.4,BZ+1.6],f:42},{p:[-4,4,11],a:[-1.2,4.6,BZ+1.6],f:42},{foco:[-1.2,4,BZ+1.6]})}}},{varre:1});
// 39 — a gente subiu por cima da praça, os dois rindo, as pedras caindo do meu bolso
p(39,0,({D})=>{const s=praca('tarde',{raio:40,foco:[0,14,0]}),q=B(s,PIPO),b=bene(s),Pv=L.povinho(s,{n:90,pos:i=>[(i%15-7)*1.6,0,4-Math.floor(i/15)*1.6],ry:()=>PI*.9,bracos:1,pula:(i,t)=>.15*Math.abs(S(t*4+i))});const pd=V.pedrinhas(s,{n:2,s:1.3});
 return{s,f:(t,c)=>{const y=lerp(8,12,t/D);b.poe(t,{x:.8,y,z:0,ry:.3,pose:'festa',cara:'rindo'});q.poe(t,{x:-1,y:y-.6,z:.2,ry:.2,pose:'festa',cara:'rindo'});pd.position.set(-1,y-.4,.4);pd.userData.poe(t,.2);pd.position.y=y+1;
 via(t,D,c,{p:[6,y+4,14],a:[0,y,0],f:40},{p:[-4,y+6,16],a:[0,y-1,0],f:46},{foco:[0,y+1,0]})}}},{varre:1});
p(39,'os',({D})=>{const s=cena('tarde',{raio:70,foco:[0,0,-40],nuvens:false,extra:{nd:[120,600]}});W.vale(s);const q=B(s,PIPO),b=bene(s);return{s,f:(t,c)=>{const y=38;b.poe(t,{x:1,y:y+.2*S(t*3),z:10,ry:.4,pose:'festa',cara:'rindo'});q.poe(t,{x:-.8,y:y-.5+.2*S(t*3+1),z:10.4,ry:.2,pose:'festa',cara:'rindo'});
 c.faz(t,io(t/D),{p:[-2,y+6,24],a:[0,y+2,10],f:40},{p:[3,y+5,22],a:[0,y+1.6,10],f:40},{abre:.2,foco:[0,y+2,10]})}}},{varre:1});
// 40 — lá de cima, ele tirou a gaita do paletó
p(40,0,({D})=>{const s=cena('tarde',{raio:70,foco:[0,0,-40],nuvens:false,extra:{nd:[120,600]}});W.vale(s);const b=bene(s),ga=V.gaita(null,{s:1});b.pega(ga,'D',0,-.45,.25,[0,PI/2,0]);const y=38;return{s,f:(t,c)=>{const k=io(clamp((t-.2)/.9));b.poe(t,{x:0,y:y+.2*S(t*2),z:10,ry:.2,pose:[[0,'idle'],[.3,'segurar']],cara:[[0,'rindo'],[1,'emocao']],olha:[0,-.3]});b.bracoD.rotation.set(lerp(0,-2.2,k),0,lerp(0,.5,k));
 c.faz(t,io(t/D),{p:[-1.4,y+4,18.4],a:[0,y+3.2,10],f:34},{p:[-1,y+4,17.6],a:[0,y+3.4,10],f:32},{abre:.5,foco:[0,y+3.4,10]})}}},{varre:1});
// 41 — e tocou uma música que ninguém na cidade ouvia fazia doze anos
const notas=(s,x,y,z)=>{const Q=[...Array(8)].map((_,i)=>{const g=grupo(s);bola(g,mat('#fff3a8',{emissive:'#ffd23a',emissiveIntensity:.6}),.22,0,0,0,1.2,1,.5);cil(g,mat('#fff3a8',{emissive:'#ffd23a',emissiveIntensity:.6}),.04,.04,.7,.2,0,0,5);return g});return t=>Q.forEach((g,i)=>{const u=(t*.4+i/8)%1;g.position.set(x+(i%2?1:-1)*u*4+S(t*2+i)*.6,y+u*3,z+u*2);g.scale.setScalar(S(PI*u)+.01)})};
p(41,0,({D})=>{const s=cena('tarde',{raio:70,foco:[0,0,-40],nuvens:false,extra:{nd:[120,600]}});W.vale(s);const b=bene(s),ga=V.gaita(null,{s:1});b.pega(ga,'D',0,-.45,.25,[0,PI/2,0]);const y=38,nt=notas(s,0,y+4,10);return{s,f:(t,c)=>{nt(t);b.poe(t,{x:0,y:y+.2*S(t*2),z:10,ry:.2,pose:'segurar',cara:'dormindo',olha:[0,0]});b.bracoD.rotation.set(-2.5,0,.7);b.bracoE.rotation.set(-2.3,0,-.6);
 c.faz(t,io(t/D),{p:[2,y+4,16],a:[0,y+3.4,10],f:34},{p:[-1,y+4.4,15.4],a:[0,y+3.6,10],f:34},{abre:.4,foco:[0,y+3.4,10]})}}},{varre:1});
p(41,'ninguém',({D})=>{const s=praca('tarde',{raio:40,foco:[0,2,2]}),Q=[81,82,83,84,85].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Q.forEach((q,i)=>q.poe(t+i*.3,{x:-4+i*2,z:2+(i%2)*1,ry:PI*.15,pose:i==2?'rosto':'idle',cara:i==2?'emocao':'encantado',olha:[0,.9]}));
 c.faz(t,io(t/D),{p:[-3,1.6,11],a:[0,4,2],f:40},{p:[-1.6,1.4,10],a:[0,4.4,2],f:40},{abre:.25,foco:[0,3.6,2]})}}},{varre:1});
// 42 — lá embaixo, na casa amarela, a gaveta abriu sozinha
p(42,0,({D})=>{const s=rua('tarde',{buraco:1,r:1.7,raio:24});return{s,f:(t,c)=>{via(t,D,c,{p:[-6,12,16],a:[0,2.4,-3],f:42},{p:[-2,5,10],a:[0,3,-2],f:40},{foco:[0,3,-2]})}}},{varre:1});
p(42,'a',({D})=>{const s=sala('tarde');return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.9));s.A.co.userData.poe(k*.9);s.A.le.userData.poe(t,0);s.A.co.rotation.z=.01*S(t*30)*(t<.4?1:0);c.faz(t,io(t/D),{p:[1.4,4,1.4],a:[3.4,2.4,-4],f:38},{p:[1.8,4,.6],a:[3.4,2.4,-4],f:36},{abre:.4,foco:[3.4,2.4,-4]})}}},{varre:1});
// 43 — e o lenço roxo saiu voando, dançando atrás da música
p(43,0,({D})=>{const s=sala('tarde');s.A.co.userData.poe(.9);const le=V.lencoRoxo(s,{s:1.4});s.A.le.visible=false;return{s,f:(t,c)=>{const u=io(clamp(t/D));le.userData.poe(t,clamp(t*1.5));le.position.set(lerp(3.4,-.4,u)+.4*S(t*3),lerp(3,5.6,u)+.3*S(t*4),lerp(-3.6,-5.2,u));le.rotation.set(-PI/2*(1-clamp(t*1.5))+.3*S(t*2),.4*S(t*3),.2*C(t*2));
 via(t,D,c,{p:[-1.6,4,4],a:[2,3.6,-4],f:40},{p:[-2,4.6,3],a:[0,4.6,-4.6],f:40},{foco:[le.position.x,le.position.y,le.position.z]})}}},{varre:1});
p(43,'dançando',({D})=>{const s=rua('tarde',{buraco:1,r:1.7,raio:24}),le=V.lencoRoxo(s,{s:1.6});return{s,f:(t,c)=>{const u=io(clamp(t/D));le.userData.poe(t,1);le.position.set(lerp(-3.2,2,u)+S(t*3),lerp(3,12,u)+.5*S(t*4),-1+lerp(0,2,u));le.rotation.set(.5*S(t*2),t*1.4,.4*C(t*2));
 via(t,D,c,{p:[0,2,14],a:[-1,4,0],f:42},{p:[1,2.4,13],a:[1,10,0],f:46},{foco:[0,8,0]})}}},{varre:1});
// 44 — até hoje, o lenço e o seu Bené passeiam juntos em cima da praça, toda tarde
p(44,0,({D})=>{const s=praca('tarde',{raio:40,foco:[0,12,0]}),b=bene(s),ga=V.gaita(null,{s:1}),le=V.lencoRoxo(s,{s:1.6}),q=B(s,PIPO);b.pega(ga,'D',0,-.45,.25,[0,PI/2,0]);const nt=notas(s,0,14,0);return{s,f:(t,c)=>{nt(t);const x=lerp(-3,3,t/D);b.poe(t,{x,y:10+.3*S(t*2),z:0,ry:PI/2-.3,pose:'segurar',cara:'dormindo'});b.bracoD.rotation.set(-2.5,0,.7);b.bracoE.rotation.set(-2.3,0,-.6);
 le.userData.poe(t,1);le.position.set(x+1.8+.5*S(t*3),13.2+.5*S(t*4),.6);le.rotation.set(.4*S(t*2),t,.3*C(t*2));q.poe(t,{x:-2,z:6,ry:PI-.2,pose:'acenar',cara:'rindo',olha:[0,.9],up:.25*Math.abs(S(t*3))});
 via(t,D,c,{p:[-4,3,18],a:[0,9,0],f:44},{p:[2,2.4,17],a:[0,11,0],f:44},{foco:[x,12,0]})}}},{varre:1});
p(44,'toda',({D})=>{const s=praca('tarde',{raio:40,foco:[0,12,0]}),b=bene(s),ga=V.gaita(null,{s:1}),le=V.lencoRoxo(s,{s:1.6});b.pega(ga,'D',0,-.45,.25,[0,PI/2,0]);const nt=notas(s,0,14,0);return{s,f:(t,c)=>{nt(t);b.poe(t,{x:0,y:10+.3*S(t*2),z:0,ry:.3,pose:'segurar',cara:'dormindo'});b.bracoD.rotation.set(-2.5,0,.7);b.bracoE.rotation.set(-2.3,0,-.6);
 le.userData.poe(t,1);le.position.set(1.6*C(t*1.4),12.6+.6*S(t*2),1.6*S(t*1.4));le.rotation.set(.4*S(t*2),t,.3);c.faz(t,io(t/D),{p:[-2,14,9],a:[0,12.4,0],f:34},{p:[3,16,14],a:[0,12,0],f:44},{abre:.2,foco:[0,12.4,0]})}}},{varre:1});
export const planos=()=>P;
export const SONS=[[7,'afunda',0,'tum',.4],[15,'afundou',0,'tum',.4],[16,'Caí',0,'tum',.5],[34,'risada',0,'porta',.4],[36,'pularam',0,'pop',.5],[37,'rolha',-.1,'pop',.7],[42,'gaveta',0,'arrasta',.4]];
