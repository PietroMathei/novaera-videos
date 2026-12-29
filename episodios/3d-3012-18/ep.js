// A CORRIDA DAS SOMBRAS — Nesta Cidade 3012-18 — história única, fantasia de competição (fim de tarde que escurece; final à noite)
// Peças novas (motor3d/sombras.js): sombraViva (criatura), faixaSombra (sombra esticada até o sol), sombraPoste, patinete, bicicleta, carrinhoSorvete, olhosPoste; torreRelogio com escada de 112 degraus (lugar).
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as K from '/criaturas.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as Z from '/sombras.js';
export const GANCHO='';
export const CHAVES='sombras soltam corrida dono novo sempre padeiro sorveteiro ardido poste sossego ivo doze dormiu claro lenta passo atrás nasci cinco praça morro sol sumir costas pé velcro foram caio flecha prefeito patinete sentou corre cabeça meia palmo seis visto comprida cresce alto colo escorrega torre cento doze degraus dez encostou braços esticou padaria rio dedo quieta chiado ganhado escolhe olho aberto voltou escorreguei centésimo mão caí ninguém ela segurar bicicleta porta formato cansado catorze acordado';
const R=L.ELENCO26,PIPO=ELENCO.pipo,PREF=R.prefeito,PAD=R.padeiro,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const CAIO={pele:'clara',cabelo:'espetado',cor:'loiro',olho:'#3a6a8a',roupa:'camiseta',camisa:'#3fa9ff',camisa2:'#fff',calca:'#2e3a5a',sapato:'#ff4a3a',crianca:1,semente:21};
const SORV={pele:'morena',cabelo:'curto',cor:'preto',olho:'#5a3a22',roupa:'camisa',camisa:'#fff6f8',camisa2:'#ff8ab0',calca:'#ff8ab0',sapato:'#fff',chapeu:'bone',corChapeu:'#ff6a7a',bigode:1,semente:22};
const LURDES={pele:'clara',cabelo:'coque',cor:'grisalho',olho:'#4a6a8a',roupa:'vestido',camisa:'#9a7ae0',camisa2:'#fff',calca:'#5a4a6a',sapato:'#6a4a3a',oculos:'#c84a6a',idade:1,cilios:1,altura:.9,semente:23};
const IVO={pele:'parda',cabelo:'calvo',cor:'branco',olho:'#4a3a2a',roupa:'sueter',camisa:'#6a8a5a',camisa2:'#e8dcc0',calca:'#4a4a5a',sapato:'#3a2a20',bigode:1,idade:1,semente:24};
const PADQ={...PAD,pele:'#ff9070'},MINI={...PIPO,altura:.62,semente:2};
const via=(t,D,c,A,Z0,o={})=>c.faz(t,io(t/D),A,Z0,{abre:.35,...o});
const N={nd:[90,520]};
// k: 0 = cinco da tarde, 1 = seis e dez (sol encostando no morro)
const solXY=k=>[8,lerp(122,76,k),-150];
const ceu=(k,x={})=>({...N,dir:[.6,lerp(5.4,3.4,k),-9],topo:k<.55?'#5878d0':'#463c98',hor:k<.55?'#ffc08a':'#ff8250',si:lerp(3.5,3.0,k),exp:lerp(1.02,.98,k),...x});
// PRAÇA EM DIA DE CORRIDA: praça, encosta com a cidade subindo o morro, torre do relógio, sol vivo baixando, povo
const praca=(k=0,o={})=>{const nt=o.noite?1:0,s=cena(nt?'noite':'tarde',{raio:o.raio||22,foco:o.foco||[0,2,0],nuvens:false,extra:nt?{...N,...o.extra}:ceu(k,o.extra)});L.praca(s,{festa:1,morros:0,leao:[9,-9.5],noite:nt});W.encosta(s,{prefZ:-30,noite:nt});
 s.torre=Z.torreRelogio(s,{x:-15,z:-27});const sol=K.solVivo(s,{r:14}),[sx,sy,sz]=solXY(o.solk??k);sol.position.set(sx,sy,sz);s.sol=sol;sol.visible=!nt;
 const h=lerp(17,18+10/60,k);s.pref.userData.relogio?.userData.hora(Math.floor(h),(h%1)*60);s.torre.userData.hora(Math.floor(h),(h%1)*60);
 s.ticks.push(t=>sol.userData.poe(t,{humor:o.humor??.7,luz:.45,olha:o.olhaSol||[0,-.3]}));
 const n=o.povo??0;if(n)s.povo=L.povinho(s,{n,pos:i=>{const u=i/(n-1);return[(u-.5)*24+.6*S(i*3),0,(o.povoZ||-6)-((i*7)%5)*1.1]},ry:i=>.3*S(i*1.3),pula:(i,t)=>o.parado?0:.12*Math.abs(S(t*5+i))});
 return s};
// RUA DA PADARIA (dia)
const ruaPad=(cl='dia',o={})=>{const s=cena(cl,{raio:16,foco:[0,2,-2],nuvens:false,extra:{...N,...o.extra}});L.padaria(s);W.encosta(s,{prefZ:-26});return s};
// RIO com ponte de madeira (lugar)
const rio=(k=.9)=>{const s=cena('tarde',{raio:22,foco:[0,1,-4],nuvens:false,extra:ceu(k)});E.chao(s,'grama|#7fc857|#6db548',60);W.encosta(s,{prefZ:-26});
 const ag=bloco(s,mat('#3f8fd0',{roughness:.12,metalness:.1}),90,.1,9,0,-.06,-4,.01);for(const z of[-8.8,.8])bloco(s,mat('#fff',{t:'pedra|#b9b4a8|#a49e92',rx:20,ry:1}),90,.5,1,0,-.2,z,.05);
 const po=grupo(s,6,0,-4);for(let i=0;i<12;i++)bloco(po,mat('#fff',{t:'tabua|#b8763f|#9a5f30'}),2.8,.18,.85,0,.5+.3*S(i/11*PI),-5+i*.9,.03);for(const x of[-1.3,1.3])tubo(po,mat('#8a5a30'),[...Array(7)].map((_,i)=>[x,1.6+.3*S(i/6*PI),-5+i*1.66]),.08,20);
 for(let i=0;i<7;i++)E.arvore(s,-24+i*8,-14,{s:1.1,semente:i+2,tipo:i%2?'bola':'pinho',cor:'#6bbf4a'});for(let i=0;i<5;i++)E.casa(s,-22+i*11,-20,{cor:['#e8a27a','#d9c07a','#9ac4b4','#b9a2d8','#e0889a'][i],w:6,h:4.6});
 s.ag=ag;const b=E.enxame(s,new T.BoxGeometry(.5,.03,.08),new T.MeshBasicMaterial({color:'#e8f6ff'}),30,(i,t,o)=>{o.x=((i*7.3+t*1.6)%60)-30;o.z=-7.5+((i*3.1)%7);o.y=.02});return s};
// CASA DO PIPO À NOITE
const casaNoite=()=>{const s=cena('noite',{raio:12,foco:[0,2,0],nuvens:false,extra:N});W.encosta(s,{noite:1,prefZ:-22});E.chao(s,'pedra|#5a6674|#4a5664',30);E.casa(s,0,-3.4,{cor:'#e8a27a',w:11,h:6,d:5});
 const d=E.porta(s,0,0,-.85,{cor:'#7a4526',w:2.2,h:4.2});E.janela(s,-3.6,2.4,-.86,{acesa:1});E.janela(s,3.6,2.4,-.86,{acesa:1});E.casa(s,-12,-5,{cor:'#9ac4b4',acesa:1});E.casa(s,12,-5,{cor:'#d9c07a',acesa:1});
 const lp=grupo(s,1.8,4.9,-.7);bloco(lp,mat('#3a3440'),.5,.6,.5,0,0,0,.05);bola(lp,luzm('#ffc46b',3),.2,0,.3,.05);lampadaLuz(s,'#ffbe6a',26,12,1.6,4.6,1.6);E.poste(s,-7,2.6,{acesa:1,luz:14});E.planta(s,-2.2,.2,1);return[s,d]};
// QUARTO DO SEU IVO
const quartoIvo=(noite=1,claro=0)=>{const s=cena(noite?'dentronoite':'dentro',{raio:9,foco:[0,2,0]});E.quarto(s,{noite,jan:[3],cort:'#6a8a5a',parede:'papel|#d6e2c8|#c4d4b2'});E.cama(s,-.6,-1.8,'#5a8fd0');E.estante(s,4.4,-4.6,{w:2.6});E.tapete(s,0,3,5,3,'#5a63d8','#ffd23a');
 const r=L.relogio(s,-3.6,6.2,-5.3,.8);if(claro)lampadaLuz(s,'#f4fbff',claro,14,-.6,4,1);else lampadaLuz(s,'#ffb468',noite?10:4,9,2.6,3.4,1.6);s.rel=r;return s};
const deitado=(q,t,o={})=>{q.poe(t,{x:-.6,z:.2,y:1.75,ry:0,pose:'idle',...o});q.raiz.rotation.x=-PI/2};
// sombra viva com pose inicial
const SV=(s,o,x={})=>Z.sombraViva(s,o,x);
const V=new T.Vector3();
// ---------- 1 — a regra
p(1,0,({D,em})=>{const s=praca(0,{povo:46}),q=B(s,PIPO),tc=em(1,'cidade,',0,true);return{s,f:(t,c,v)=>{const u=io((t-tc+.15)/1.7);q.poe(t,{x:-.4,z:4.4,ry:.12,pose:[[0,'idle'],[tc+.3,'apontar']],cara:[[0,'esperto'],[tc,'feliz']],fala:v,olha:[0,-.1]});
 c.faz(t,u,{p:[-.2,3.45,8.7],a:[-.4,3.35,4.4],f:32},{p:[1.6,5.4,18.5],a:[.2,4.4,-3],f:43},{abre:lerp(.75,.22,u),foco:[-.4,3.4,4.8]})}}},{n:'abertura'});
p(1,'sombras',({D})=>{const s=praca(.1),Q=[31,32,33,34].map(k=>B(s,figurante(k))),G=[31,32,33,34].map(k=>SV(s,figurante(k)));const xs=[-3.3,-1.1,1.1,3.3];return{s,f:(t,c)=>{Q.forEach((q,i)=>{q.poe(t,{x:xs[i],z:-.5,ry:PI,pose:'idle'});Z.semSombra(q)});
 G.forEach((g,i)=>{const k=i==2?io((t-.5)/.6):0;g.userData.poe(t,{x:xs[i],z:-.5,ry:PI,deita:1-.25*k,estica:1.5,pose:i==2&&t>.6?'acenar':'idle'})});via(t,D,c,{p:[.8,6.4,16.6],a:[0,1.8,1.6],f:40},{p:[-.6,6,15.4],a:[0,1.8,1.8],f:40},{foco:[0,1.6,2.4]})}}},{varre:1});
// 2 — escolher um dono novo
p(2,0,({D})=>{const s=praca(.15,{povo:40}),g=SV(s,figurante(50)),pd=grupo(s,0,0,1.2);bloco(pd,mat('#ffd23a',{roughness:.4}),2.4,1.4,2,0,0,0,.08);bloco(pd,mat('#d9d4c8'),2.2,.9,2,-2.3,0,0,.08);bloco(pd,mat('#d9d4c8'),2.2,.6,2,2.3,0,0,.08);
 return{s,f:(t,c)=>{const k=mola(t,2.4,.5);g.userData.poe(t,{x:0,z:1.2,y:1.4,pose:[[0,'idle'],[.5,'festa']],up:.4*Math.abs(S(t*5))*clamp(t-.5),sq:.06*treme(t,8,4)});g.scale.setScalar(clamp(k,.01,1.2));via(t,D,c,{p:[-1.4,3.0,12],a:[0,3.6,1],f:40},{p:[.6,2.6,10.6],a:[0,3.8,1],f:40},{foco:[0,3.4,1.2]})}}});
p(2,'Pra',({D})=>{const s=praca(.15,{povo:30}),q=B(s,figurante(52)),g=SV(s,figurante(50));Z.semSombra(q,0);return{s,f:(t,c)=>{const u=io(clamp((t-.15)/.55));q.poe(t,{x:0,z:2.6,ry:.2,pose:[[0,'idle'],[.6,'rosto']],cara:[[0,'neutro'],[.65,'susto']]});q.raiz.updateMatrixWorld(true);
 g.userData.poe(t,{x:lerp(-4,0,u),z:2.6,ry:PI,deita:u,pose:u<1?'correr':'idle',estica:1.3,perfil:u<1?1:0});c.bate(t-.7,.15);via(t,D,c,{p:[3.6,6.4,13.4],a:[0,2.4,3.4],f:40},{p:[2,6,12.4],a:[0,2.4,3.6],f:40},{foco:[0,2.2,3]})}}},{varre:1});
// 3 — padeiro e sorveteiro
p(3,0,({D})=>{const s=ruaPad('dia'),q=B(s,SORV),cs=Z.carrinhoSorvete(s),g1=SV(s,SORV),g2=SV(s,PAD),pa=B(s,PAD);return{s,f:(t,c)=>{const x=lerp(-5.5,-.5,t/D);cs.position.set(x+2.6,0,1.6);cs.rotation.y=0;q.poe(t,{x,z:1.6,ry:PI/2,pose:'empurrar',cara:'sorriso'});Z.semSombra(q);
 g1.userData.poe(t,{x,z:1.6,ry:PI,deita:1,estica:1.2,pose:'empurrar'});g2.userData.poe(t,{x:x-1.4,z:1.9,ry:PI-.3,deita:1,estica:1.3,pose:'andar',fase:.3});pa.poe(t,{x:3.6,z:-2.6,ry:-.6,pose:'triste',cara:'triste'});Z.semSombra(pa);
 via(t,D,c,{p:[-4,4.6,15],a:[-1.4,2.4,0],f:41},{p:[1,4.2,14],a:[.2,2.4,0],f:41},{foco:[-1,2.4,1.6]})}}},{varre:1});
p(3,'Agora',({D})=>{const s=ruaPad('dia',{extra:{si:4.4,exp:1.06}}),q=B(s,PADQ);Z.semSombra(q);const su=E.enxame(s,new T.SphereGeometry(.08,8,6),new T.MeshStandardMaterial({color:'#bfe8ff',roughness:.1}),10,(i,t,o)=>{const u=(t*.9+i*.31)%1;o.x=-.4+.8*S(i*5);o.y=4.4-1.2*u;o.z=1.6+.3*C(i);o.s=1-u*.5});
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.2,ry:.1,pose:[[0,'idle'],[.3,'rosto']],cara:'triste',lado:.04*S(t*3)});q.bracoD.rotation.set(-2.4+.5*S(t*14),0,.3);via(t,D,c,{p:[-1.0,4.0,9.6],a:[0,3.5,1.2],f:37},{p:[.6,3.8,8.6],a:[0,3.5,1.2],f:36},{abre:.45,foco:[0,3.6,1.8]})}}},{varre:1});
// 4 — dona Lurdes e o poste
p(4,0,({D})=>{const s=ruaPad('dia'),po=E.poste(s,2.4,1.6),q=B(s,LURDES),g=SV(s,LURDES,{});Z.semSombra(q);return{s,f:(t,c)=>{const u=io(clamp((t-.2)/.9));g.userData.poe(t,{x:lerp(-2,2.4,u),z:lerp(2.4,1.7,u),ry:PI-.4+.4*u,deita:1,estica:lerp(1,1.3,u),pose:u<1?'andar':'idle'});
 q.poe(t,{x:-2.4,z:2.4,ry:.5,pose:[[0,'idle'],[1.1,'acenar']],cara:'sorriso'});via(t,D,c,{p:[-2.4,5.4,14],a:[0,2.4,1.4],f:41},{p:[-.4,5.0,12.6],a:[.4,2.2,1.6],f:41},{foco:[0,2.4,1.8]})}}});
p(4,'Ela',({D})=>{const s=ruaPad('dia'),po=E.poste(s,0,1.2),g=SV(s,LURDES);return{s,f:(t,c)=>{g.userData.poe(t,{x:1.0,z:1.1,ry:-.35,pose:'dorme',olhos:0,sq:.02*S(t*2),incl:-.12});via(t,D,c,{p:[-1.6,4.4,11],a:[0,3.4,1.2],f:38},{p:[-.6,4.2,10],a:[0,3.4,1.2],f:37},{abre:.4,foco:[.3,3.4,1.4]})}}},{varre:1});
// 5 — seu Ivo sem sombra, sem sono
p(5,0,({D})=>{const s=praca(.05,{povo:0}),q=B(s,IVO),Q=[61,62,63,64].map(k=>B(s,figurante(k)));return{s,f:(t,c)=>{Z.semSombra(q);q.poe(t,{x:0,z:2.4,ry:.1,pose:[[0,'andar'],[1.0,'idle']],cara:'triste',olha:[0,.5]});if(t<1)q.raiz.position.x=lerp(-2,0,t);
 Q.forEach((b,i)=>b.poe(t+i,{x:[-6,-3.6,3.6,6][i],z:[-.6,1,1,-.6][i],ry:[.5,.3,-.3,-.5][i],pose:'andar'}));via(t,D,c,{p:[-1.6,6.4,13.6],a:[0,1.4,2.6],f:41},{p:[.4,5.8,12.4],a:[0,1.4,2.6],f:41},{foco:[0,2,2.6]})}}},{varre:1});
p(5,'Desde',({D})=>{const s=cena('noite',{raio:30,foco:[0,2,-10],nuvens:false,extra:N});W.encosta(s,{noite:1,prefZ:-18});E.chao(s,'pedra|#4a5664|#3a4654',40);
 for(let i=0;i<5;i++)E.casa(s,-16+i*8,-6,{cor:['#7a8aa8','#8a7aa0','#6a8a9a','#9a8a7a','#7a9a8a'][i],w:6.4,h:i==2?6:4.6});const ja=[...Array(4)].map((_,i)=>E.janela(s,i%2?1.4:-1.4,i<2?1.4:3.8,-2.9,{acesa:3}));lampadaLuz(s,'#f4fbff',70,18,0,3,1.5);
 return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-8,9,20],a:[0,3,-6],f:42},{p:[-3,6,15],a:[0,3.2,-6],f:40},{abre:.15,foco:[0,3,-6]})}}},{varre:2});
p(5,'Fica',({D})=>{const s=quartoIvo(1,40),q=B(s,IVO);const bri=new T.PointLight('#ffffff',6,6);s.add(bri);return{s,f:(t,c)=>{q.poe(t,{x:-.6,z:.6,y:1.0,pose:'sentar',cara:'susto',olha:[S(t*1.4)*.6,0]});bri.position.set(-.6,3.6,1.6);c.exp=1.12;via(t,D,c,{p:[.4,4.4,9.6],a:[-.6,3.4,.6],f:38},{p:[-.2,4.2,8.2],a:[-.6,3.5,.6],f:36},{abre:.4,foco:[-.6,3.6,1.2]})}}},{varre:1});
// 6, 7 — a sombra mais lenta
const lenta=(cl,k,o={})=>({D})=>{const s=o.sepia?ruaPad('sepia'):praca(k,{povo:20}),q=B(s,o.mini?MINI:PIPO),g=SV(s,o.mini?MINI:PIPO);Z.semSombra(q);return{s,f:(t,c)=>{const x=lerp(-4,2,t/D),xs=lerp(-4,2,clamp((t-.45)/D));
 q.poe(t,{x,z:2.6,ry:PI/2,pose:'andar',cara:o.mini?'feliz':'neutro'});g.userData.poe(t-.45,{x:xs-.4,z:2.7,ry:PI*.6,deita:1,estica:1.4,pose:'andar'});via(t,D,c,o.A||{p:[-2,8,14.4],a:[-.6,1,2.6],f:41},o.B||{p:[2,7.6,13.6],a:[1.4,1,2.6],f:41},{foco:[x,1.6,2.6]})}}};
p(6,0,lenta('tarde',.1),{varre:1});
p(7,0,({D})=>{const s=praca(.1,{povo:0}),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{const n=Math.floor(t/.55),u=(t%.55)/.55,x=-2+n*.9+.9*io(u);q.poe(t,{x,z:3,ry:PI/2,pose:'andar',cara:'neutro'});
 const n2=Math.floor((t-.55)/.55),u2=((t-.55+5.5)%.55)/.55,x2=t<.55?-2:-2+n2*.9+.9*io(u2);g.userData.poe(t,{x:x2-.9,z:2.4,ry:0,perfil:1,pose:'andar',olhos:0});via(t,D,c,{p:[0,3.6,12.4],a:[-.4,3,3],f:40},{p:[1.2,3.4,11.6],a:[.4,3,3],f:40},{foco:[x,3,3]})}}},{varre:1});
p(7,'Desde',lenta('sepia',0,{sepia:1,mini:1,A:{p:[-2,4.4,15],a:[-1,2,2.6],f:40},B:{p:[2,4.2,14.4],a:[1,2,2.6],f:40}}),{varre:1});
// 8 — largada e chegada
p(8,0,({D})=>{const s=praca(0,{povo:90,povoZ:-3}),r=s.pref.userData.relogio;return{s,f:(t,c)=>{r?.userData.hora(4+clamp(t/1.2),(clamp(t/1.2)*60)%60);c.faz(t,io(t/D),{p:[0,9,18],a:[0,6,-24],f:42},{p:[0,13,-4],a:[0,13.2,-28],f:36},{abre:.08,foco:[0,13,-28]})}}},{varre:1});
p(8,'chegada',({D})=>{const s=praca(.05,{raio:60,foco:[0,30,-90],humor:.8}),ch=grupo(s,0,0,-118);const y=s.alt(0,-118);for(const x of[-3,3])cil(ch,mat('#fff'),.18,.18,6,x,y,0,8);const fa=bloco(ch,mat('#e0483e'),6,.9,.1,0,y+4.6,0,.03);
 return{s,f:(t,c)=>{fa.rotation.x=.15*S(t*4);c.faz(t,io(t/D),{p:[-10,22,30],a:[0,40,-110],f:42},{p:[-4,28,8],a:[2,52,-120],f:40},{abre:.04,foco:[0,50,-118]})}}},{varre:2});
// 9 — encostar no sol
p(9,0,({D})=>{const s=praca(.1,{raio:60,foco:[0,60,-130],humor:1,olhaSol:[0,-.6]});return{s,f:(t,c)=>{s.sol.position.y=solXY(.1)[1]-3*t;c.faz(t,io(t/D),{p:[6,60,-60],a:[8,100,-150],f:40},{p:[7,64,-74],a:[8,98,-150],f:36},{abre:.03,foco:[8,98,-150]})}}},{varre:1});
// 10 — de costas pro sol, puxar pelo pé
const fila=[[-3.6,CAIO],[-1.2,PIPO],[1.2,PREF],[3.6,figurante(70)]];
p(10,0,({D})=>{const s=praca(.2,{povo:40,povoZ:-8}),Q=fila.map(([x,o])=>B(s,o));return{s,f:(t,c)=>{Q.forEach((q,i)=>{const k=io(clamp((t-.2-i*.12)/.6));q.poe(t,{x:fila[i][0],z:2.4,ry:lerp(PI,0,k),pose:k<1&&k>0?'andar':'idle',cara:'decidido'})});
 via(t,D,c,{p:[0,3.8,14],a:[0,3.4,0],f:41},{p:[0,4.4,12.6],a:[0,3.0,2],f:41},{foco:[0,3.2,2.4]})}}},{varre:1});
p(10,'puxou',({D})=>{const s=praca(.2,{povo:20,povoZ:-8}),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.6,pose:'agachar',cara:'decidido',olha:[0,-.8]});q.bracoD.rotation.set(-1.4,0,0);q.bracoE.rotation.set(-1.4,0,0);
 g.userData.poe(t,{x:0,z:1.9,ry:PI,deita:1,estica:1.5,pose:'idle',olhos:0,lado:.02*S(t*30)});via(t,D,c,{p:[1.6,3.6,8.6],a:[0,1.6,3],f:38},{p:[.8,3.0,7.6],a:[0,1.4,3],f:38},{foco:[0,1.8,3]})}}});
// 11 — velcro
p(11,0,({D})=>{const s=praca(.22,{povo:30,povoZ:-8}),Q=fila.map(([x,o])=>B(s,o)),G=fila.map(([x,o])=>SV(s,o));return{s,f:(t,c)=>{Q.forEach((q,i)=>{const t0=.35+i*.09,k=t>t0;Z.semSombra(q);const tb=t-t0;q.poe(t,{x:fila[i][0],z:k?2.4-.6*io(tb/.3):2.4,y:k?Math.max(0,1.2*S(PI*clamp(tb/.4)))*0:0,pose:k?'sentar':'agachar',cara:k?'susto':'decidido'});if(k&&tb<.3)q.raiz.rotation.x=-.4*S(PI*tb/.3)});
 G.forEach((g,i)=>{const t0=.35+i*.09,u=clamp((t-t0)/.45);g.userData.poe(t,{x:fila[i][0]*(1+.35*u),z:3.2+2.6*u,ry:lerp(PI,.7,out(u)),deita:1-out(u),estica:lerp(1.4,1,u),pose:'idle',up:.25*Math.abs(S(PI*u))})});c.bate(t-.35,.2);
 via(t,D,c,{p:[6,11,18],a:[0,1.4,2.8],f:42},{p:[5,10.4,18.4],a:[0,1.4,2.8],f:42},{foco:[0,2,3.4]})}}},{varre:1});
// 12 — e foram
p(12,0,({D})=>{const s=praca(.25,{povo:60,povoZ:-6}),G=fila.map(([x,o])=>SV(s,o));const poe=E.poeira(s,0,0,4,.05,{n:26,r:2.4,cor:'#efe2c4'});return{s,f:(t,c)=>{G.forEach((g,i)=>{const sp=i==1?0:1;const z=4.6-sp*(14*t*t*(1+.2*i));g.userData.poe(t,{x:fila[i][0]*(1+.3*sp*t),z,ry:sp?.0:0,pose:sp?'correr':'idle',up:sp?.3*Math.abs(S(t*9+i)):0})});
 c.faz(t,io(t/D),{p:[0,2.4,15.6],a:[0,2.8,0],f:40},{p:[0,2.6,14.4],a:[0,3.4,-10],f:44},{abre:.2,foco:[0,2,2]});c.bate(t,.12)}}},{varre:1});
// 13 — flecha e patinete
p(13,0,({D})=>{const s=praca(.3,{povo:50,povoZ:-6}),g=SV(s,CAIO),q=B(s,CAIO);Z.semSombra(q);const ra=E.enxame(s,new T.BoxGeometry(1.6,.05,.05),new T.MeshBasicMaterial({color:'#fffbe8',transparent:true,opacity:.6}),12,(i,t,o)=>{o.x=((t*30+i*5)%50)-25;o.y=1+(i%4)*.7;o.z=2.6+.4*S(i)});
 return{s,f:(t,c)=>{const x=lerp(-12,12,t/D);g.userData.poe(t,{x,z:2.6,ry:0,perfil:1,pose:'correr',incl:.3});q.poe(t,{x:4,z:5.6,ry:-.4,pose:'festa',cara:'rindo'});c.faz(t,io(t/D),{p:[x-5,2.8,12],a:[x,2.4,2.6],f:40},{p:[x+3,2.8,12],a:[x+1,2.4,2.6],f:40},{abre:.4,foco:[x,2.4,2.6]})}}},{varre:1});
p(13,'prefeito',({D})=>{const s=praca(.3,{povo:40,povoZ:-6}),g=SV(s,PREF),pa=Z.patinete(s,{s:1.1}),q=B(s,PREF);Z.semSombra(q);return{s,f:(t,c)=>{const x=lerp(-6,4,io(t/D));pa.position.set(x,0,2.4);g.userData.poe(t,{x:x-.2,z:2.4,y:.47,ry:0,perfil:1,pose:'orgulho',lado:.03*S(t*6)});pa.children.forEach(o=>{});
 q.poe(t,{x:-5.6,z:1.2,ry:.6,pose:'orgulho',cara:'esperto'});via(t,D,c,{p:[-1,3.8,14.6],a:[x*.6,2.6,2.4],f:41},{p:[1.4,3.6,13.6],a:[x*.6,2.6,2.4],f:41},{foco:[x,2.6,2.4]})}}},{varre:1});
// 14 — dois passos e sentou
p(14,0,({D,em})=>{const s=praca(.32,{povo:30,povoZ:-8}),g=SV(s,PIPO),q=B(s,PIPO);Z.semSombra(q);const ts=em(14,'sentou.')-.1;return{s,f:(t,c)=>{const n=Math.min(2,Math.floor(t/.45)),z=3.6-n*.9-.9*io((t%.45)/.45)*(n<2?1:0);
 g.userData.poe(t,{x:0,z:t<ts?Math.max(1.8,z):1.8,ry:t<ts?PI:0,pose:t<ts?'andar':'sentar',olha:[0,.2]});q.poe(t,{x:-1.4,z:5.4,ry:.3,pose:'idle',cara:t>ts?'susto':'neutro'});via(t,D,c,{p:[1.8,4.2,12],a:[0,2.2,2],f:40},{p:[.8,3.6,10.4],a:[0,2,2],f:39},{foco:[0,2,2]})}}},{varre:1});
// 15 — corre! ela balança a cabeça
p(15,0,({D})=>{const s=praca(.34,{povo:30,povoZ:-8}),q=B(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:3,ry:PI-.3,pose:[[0,'apontar'],[.5,'cima']],cara:'bravo',fala:v,up:.2*Math.abs(S(t*7))});via(t,D,c,{p:[1.6,3.2,-4],a:[0,3.6,3],f:36},{p:[1.0,3.4,-2.8],a:[0,3.6,3],f:35},{abre:.5,foco:[0,3.6,3]})}}});
p(15,'Ela',({D})=>{const s=praca(.35,{povo:20,povoZ:-8}),g=SV(s,PIPO);return{s,f:(t,c)=>{g.userData.poe(t,{x:0,z:1.8,pose:'sentar',olha:[S(t*9)*.9,0]});g.userData.q.cabeca.rotation.y=.5*S(t*9)*clamp(t/.2);via(t,D,c,{p:[.6,3.2,10.2],a:[0,2.0,1.8],f:36},{p:[.3,3.1,9.4],a:[0,2.0,1.8],f:35},{abre:.55,foco:[0,2,2]})}}});
// 16 — cinco e meia
p(16,0,({D})=>{const s=praca(.45,{povo:0}),r=s.pref.userData.relogio;return{s,f:(t,c)=>{r?.userData.hora(5,30);c.faz(t,io(t/D),{p:[1,10,-8],a:[0,12.6,-30],f:36},{p:[0,11.6,-14],a:[0,12.8,-30],f:30},{abre:.06,foco:[0,12.6,-30]})}}},{varre:1});
p(16,'sol',({D})=>{const s=praca(.45,{raio:60,humor:.4});return{s,f:(t,c)=>{s.sol.position.y=solXY(.4)[1]-14*io(t/D);c.faz(t,io(t/D),{p:[-4,8,30],a:[4,50,-130],f:42},{p:[-4,7,26],a:[4,46,-130],f:42},{abre:.03,foco:[4,50,-130]})}}},{varre:1});
// 17 — seis horas, Caio no meio do morro (a subida do morro, com a cidade embaixo)
const rampa=(k)=>{const s=cena('tarde',{raio:30,foco:[0,8,-20],nuvens:false,extra:ceu(k)});const h=(x,z)=>z<0?Math.pow(-z,1.25)*.32+.6*S(x*.2)*Math.min(1,-z/8):0;s.alt=h;
 const g=new T.PlaneGeometry(160,160,80,80);g.rotateX(-PI/2);g.translate(0,0,-60);const a=g.attributes.position;for(let i=0;i<a.count;i++)a.setY(i,h(a.getX(i),a.getZ(i)));g.computeVertexNormals();const m=new T.Mesh(g,mat('#fff',{t:'grama|#8fd45c|#6cb846',rx:20,ry:20,roughness:.95}));m.receiveShadow=true;s.add(m);
 for(let i=0;i<14;i++){const x=(i%2?1:-1)*(9+((i*7)%5)*2.6),z=-6-i*4.6,c=E.casa(s,x,z,{cor:['#e8a27a','#d9c07a','#9ac4b4','#b9a2d8','#e0889a'][i%5],w:5,h:4,ry:(i%2?-1:1)*.3});c.position.y=h(x,z)-.3}
 for(let i=0;i<16;i++){const x=(i%2?-1:1)*(5+((i*5)%4)*1.6),z=-10-i*3.6,t=E.arvore(s,x,z,{s:.9,semente:i+3,tipo:i%3?'bola':'pinho'});t.position.y=h(x,z)-.2}
 W.montanhas(s,{z:-205,base:20});const sol=K.solVivo(s,{r:12});sol.position.set(4,lerp(90,60,k),-150);s.ticks.push(t=>sol.userData.poe(t,{humor:.7,luz:.4}));return s};
p(17,0,({D})=>{const s=rampa(.7),G=[CAIO,figurante(41),figurante(43)].map(o=>SV(s,o));return{s,f:(t,c)=>{G.forEach((g,i)=>{const z=-22-i*3.2-3.2*t,x=-1.6+i*1.8;g.userData.poe(t,{x,z,y:s.alt(x,z),ry:PI/2,perfil:1,pose:'correr',estica:1+.1*i,up:.3*Math.abs(S(t*9+i)),incl:.2})});
 const y0=s.alt(0,-26);c.faz(t,io(t/D),{p:[12,y0+5,-16],a:[0,y0+3,-27],f:42},{p:[10,y0+5,-19],a:[0,y0+4,-30],f:40},{abre:.12,foco:[0,y0+3,-26]})}}},{varre:2});
// 18 — o Pipo viu
p(18,0,({D})=>{const s=praca(.72,{povo:30,povoZ:-8}),q=B(s,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:-.3,pose:[[0,'idle'],[1.1,'pensar']],cara:[[0,'neutro'],[.8,'susto'],[1.5,'esperto']],olha:[.5,.6]});via(t,D,c,{p:[.7,3.6,9],a:[0,3.4,3],f:35},{p:[.3,3.5,7.8],a:[0,3.45,3],f:34},{abre:.55,foco:[0,3.4,3.6]})}}},{varre:1});
// 19 — a sombra cresce
p(19,0,({D})=>{const s=rampa(.75),g=SV(s,CAIO),q=B(s,CAIO),x=0,z=-30,y0=s.alt(x,z);Z.semSombra(q);return{s,f:(t,c)=>{q.poe(t,{x,z,y:y0,ry:PI,pose:'cima',cara:'feliz',up:.2*Math.abs(S(t*6))});g.userData.poe(t,{x,z:z+.3,y:y0+.04,ry:PI,deita:1,estica:1.6+2.8*io(t/D),pose:'cima',olhos:0});g.rotation.x=-.25;
 c.faz(t,io(t/D),{p:[6,y0+9,z+18],a:[0,y0+1,z+5],f:42},{p:[4,y0+11,z+21],a:[0,y0,z+7],f:42},{abre:.1,foco:[0,y0+1,z+5]})}}},{varre:1});
p(19,'Toda',({D})=>{const s=praca(.78,{povo:0}),ks=[71,72,73,74,75],Q=ks.map(k=>B(s,figurante(k))),G=ks.map(k=>SV(s,figurante(k),{op:.8}));Q.forEach(q=>Z.semSombra(q));return{s,f:(t,c)=>{Q.forEach((q,i)=>{q.poe(t,{x:-5+i*2.5,z:-1,ry:PI,pose:'idle'});G[i].userData.poe(t,{x:-5+i*2.5,z:-.8,ry:PI,deita:1,estica:1.3+2.2*io(t/D),pose:'idle',olhos:0})});
 c.faz(t,io(t/D),{p:[-5,10.6,21],a:[0,2.6,3.2],f:42},{p:[4,11,21],a:[0,2.6,4],f:42},{abre:.1,foco:[0,1,5]})}}},{varre:1});
// 20 — esperar no lugar mais alto
p(20,0,({D})=>{const s=praca(.8,{povo:20,povoZ:-8}),q=B(s,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:.2,pose:[[0,'pensar'],[1.2,'apontar']],cara:[[0,'duvida'],[1.1,'esperto']]});via(t,D,c,{p:[-1,3.8,10],a:[0,3.4,3],f:37},{p:[-.4,3.5,8.8],a:[0,3.4,3],f:36},{abre:.45,foco:[0,3.4,3.6]})}}});
p(20,['Precisava',1],({D})=>{const s=praca(.8);return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[-5,2,-10],a:[-15,8,-27],f:40},{p:[-5,2.6,-11],a:[-15,30,-27],f:46},{abre:.06,foco:[-15,16,-27]})}}},{varre:1});
// 21 — no colo
const noColo=(q,g,t,e=0)=>{q.raiz.updateMatrixWorld(true);q.maoD.getWorldPosition(V);const a=V.clone();q.maoE.getWorldPosition(V);a.add(V).multiplyScalar(.5);g.userData.poe(t,{x:a.x,z:a.z+.25,y:a.y-1.0-1.3*e,ry:q.raiz.rotation.y,pose:'idle',olha:[.2,.3-.6*e],larg:.55,estica:.55+.45*e});g.rotation.z=.25+.3*e};
p(21,0,({D})=>{const s=praca(.82,{povo:20,povoZ:-8}),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{const k=io(clamp((t-.2)/.5));q.poe(t,{x:0,z:3,pose:[[0,'agachar'],[.5,'colo']],cara:[[0,'decidido'],[.8,'sorriso']]});if(k<1)g.userData.poe(t,{x:0,z:3.4,ry:PI,deita:1-k,pose:'sentar',estica:lerp(1.3,.6,k),larg:lerp(1,.6,k)});else noColo(q,g,t);
 via(t,D,c,{p:[-1.2,4.4,11],a:[0,2.8,3],f:39},{p:[-.4,4.0,9.6],a:[0,3.0,3],f:38},{abre:.4,foco:[0,3,3.4]})}}});
p(21,'Ela',({D,em})=>{const s=praca(.82,{povo:20,povoZ:-8}),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);const te=em(21,'escorrega.')-.2;return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,pose:'colo',cara:t>te?'susto':'sorriso',sq:t>te?.04*S(t*20):0});const e=t>te?S(clamp((t-te)/.6)*PI):0;noColo(q,g,t,e);
 via(t,D,c,{p:[.8,3.6,8.4],a:[0,2.8,3],f:36},{p:[.4,3.4,7.6],a:[0,2.6,3],f:36},{abre:.5,foco:[0,2.8,3.6]})}}},{varre:1});
// 22 — subir a torre (câmera sempre do lado de fora da escada)
const TX=-15,TZ=-27,fora=(d,k=8,dy=2,da=0)=>{const a=Math.atan2(d.z-TZ,d.x-TX)+da;return[TX+C(a)*(3.65+k),d.y+dy,TZ+S(a)*(3.65+k)]};
const sobe=(i0,i1,k0,k1,o={})=>({D})=>{const s=praca(o.k??.86,o.cl||{}),q=B(s,o.quem||PIPO),g=o.quem?null:SV(s,PIPO),tw=s.torre.userData;if(!o.quem)Z.semSombra(q);const lp=lampadaLuz(s,'#ffc46b',o.luz??0,10,0,0,0);return{s,f:(t,c)=>{const i=lerp(i0,i1,t/D),d=tw.degrau(i);q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry+(o.vira||0),pose:o.pose||'andarcolo',cara:o.cara||'decidido',lado:o.lado?.05*S(t*20):0});if(g)noColo(q,g,t);
 const P0=fora(d,k0[0],k0[1],k0[2]||0),P1=fora(d,k1[0],k1[1],k1[2]||0);lp.position.set(P0[0]*.5+d.x*.5,d.y+3,P0[2]*.5+d.z*.5);c.faz(t,io(t/D),{p:P0,a:[d.x,d.y+2.6,d.z],f:o.f||40},{p:P1,a:[d.x,d.y+2.6,d.z],f:o.f||40},{abre:.25,foco:[d.x,d.y+2.6,d.z]})}}};
p(22,0,sobe(6,34,[7,2,-.25],[7,3,.1]),{varre:1});
p(22,'Cento',sobe(66,92,[14,16,-.1],[16,20,.1],{f:44}),{varre:2});
// 23 — seis e dez
p(23,0,({D})=>{const s=praca(.97);return{s,f:(t,c)=>{s.torre.userData.hora(6,9+clamp(t/.6));c.faz(t,io(t/D),{p:[-15,27,-12],a:[-15,25.5,-27],f:30},{p:[-14,26.5,-16],a:[-15,25.5,-27],f:26},{abre:.1,foco:[-15,25.5,-24.6]})}}},{varre:1});
p(23,'sol',({D})=>{const s=praca(1,{raio:60,humor:.3,olhaSol:[0,-.4]});return{s,f:(t,c)=>{const y0=solXY(.92)[1],y1=solXY(1)[1];s.sol.position.y=lerp(y0,y1,io(t/.8));s.sol.scale.set(1+.06*clamp((t-.8)*3),1-.08*clamp((t-.8)*3),1);c.faz(t,io(t/D),{p:[0,40,-10],a:[8,70,-150],f:36},{p:[2,44,-24],a:[8,72,-150],f:32},{abre:.03,foco:[8,72,-150]})}}},{varre:1});
// 24 — levantei os braços (no topo, de frente pro sol)
const topo=(s)=>{const tw=s.torre.userData;return[TX,tw.topo,TZ-3.7]};
const balcao=(s)=>{const[x,y,z]=topo(s);lampadaLuz(s,'#ffc46b',4,12,x+3,y+5,z-4);return[x,y,z]};
p(24,0,({D})=>{const s=praca(1),q=B(s,PIPO),[x,y,z]=balcao(s);return{s,f:(t,c)=>{q.poe(t,{x,y,z,ry:PI,pose:[[0,'idle'],[.4,'cima']],cara:'decidido',sq:-.05*io(t/.5)});
 c.faz(t,io(t/D),{p:[x+5,y-5,z-9],a:[x,y+3,z],f:40},{p:[x+3.4,y-3.4,z-8],a:[x,y+3.4,z],f:40},{abre:.15,foco:[x,y+3,z]})}}},{varre:1});
// 25 — a sombra se esticou (vista do alto: começa na torre e vai crescendo morro acima)
const faixa=(s)=>Z.faixaSombra(s,{x0:TX,z0:TZ-4.6,x1:9.5,z1:-141,larg:4.6,alt:s.alt,op:.92,y0:1.1});
p(25,0,({D})=>{const s=praca(1,{raio:60,foco:[-6,20,-80]}),q=B(s,PIPO),[x,y,z]=topo(s),f=faixa(s);return{s,f:(t,c)=>{q.poe(t,{x,y,z,ry:PI,pose:'cima'});f.userData.poe(.12+.6*inn(t/D));c.faz(t,io(t/D),{p:[x+5,y+7,z+3],a:[x+5,0,z-30],f:44},{p:[x+6,y+10,z+4],a:[x+9,6,z-50],f:46},{abre:.04,foco:[x+5,4,z-30]})}}},{varre:1});
// 26 — praça, padaria, rio, por cima do Caio
const varre=(mk,cam,o={})=>({D})=>{const s=mk(),f=Z.faixaSombra(s,{x0:o.x0??-30,z0:o.z0??4,x1:o.x1??40,z1:o.z1??-2,larg:3.2,y0:.3}),Q=(o.povo||[]).map(([k,x,z])=>[B(s,figurante(k)),x,z]);return{s,f:(t,c)=>{const k=.2+.8*io(t/D);f.userData.poe(k);const[px]=f.userData.ponta(k);
 Q.forEach(([q,x,z],i)=>{const d=px-x,pu=d>-1.5&&d<3;q.poe(t,{x,z,ry:-.6,pose:pu?'cima':'idle',cara:pu||d>3?'susto':'neutro',up:pu?.9*S(clamp((d+1.5)/4.5)*PI):0})});c.faz(t,io(t/D),cam.A,cam.B,{abre:.15,foco:cam.B.a})}}};
p(26,0,varre(()=>praca(1,{povo:30,povoZ:-10}),{A:{p:[-8,15,16],a:[-3,0,0],f:42},B:{p:[6,15,16],a:[5,0,0],f:42}},{z0:2,z1:-1,povo:[[81,-4,-1.4],[82,1,-1.6],[83,6,-1.2]]}),{varre:1});
p(26,'padaria',varre(()=>ruaPad('tarde',{extra:ceu(1)}),{A:{p:[-7,11,15],a:[-4,0,1.4],f:42},B:{p:[3,11,15],a:[3,0,1.4],f:42}},{x0:-30,z0:3,x1:30,z1:1,povo:[[84,0,-.2]]}),{varre:1});
p(26,'rio',varre(()=>rio(1),{A:{p:[-12,14,9],a:[-5,0,-4],f:42},B:{p:[2,14,9],a:[5,0,-4],f:42}},{x0:-34,z0:-3,x1:30,z1:-5}),{varre:1});
p(26,'cima',({D})=>{const s=cena('tarde',{raio:20,foco:[0,0,0],nuvens:false,extra:ceu(1)});E.chao(s,'grama|#7fc857|#6db548',60);W.encosta(s,{prefZ:-16});for(let i=0;i<6;i++)E.arvore(s,-14+i*5.6,-8-(i%2)*2,{s:1,semente:i+5,tipo:i%2?'bola':'pinho'});
 const g=SV(s,CAIO),f=Z.faixaSombra(s,{x0:-34,z0:1.4,x1:30,z1:-.6,larg:3.2,y0:.3});return{s,f:(t,c)=>{const k=.25+.75*io(t/D);f.userData.poe(k);const[px]=f.userData.ponta(k),d=px-0;g.userData.poe(t,{x:0,z:-1.2,ry:PI*.62,deita:1,estica:2.2,pose:d>-6?'rosto':'idle',olha:[0,1]});
 c.faz(t,io(t/D),{p:[-3,13,13],a:[0,0,-.6],f:42},{p:[2,12,12],a:[1,0,-.6],f:42},{abre:.1,foco:[0,0,0]})}}},{varre:1});
// 27 — encostou no sol
p(27,0,({D})=>{const s=praca(1,{raio:60,foco:[0,50,-120],humor:.5}),f=faixa(s);return{s,f:(t,c)=>{f.userData.poe(.8+.2*out(t/D));c.faz(t,io(t/D),{p:[24,84,-96],a:[6,64,-138],f:42},{p:[20,80,-104],a:[7,66,-140],f:40},{abre:.04,foco:[8,66,-140]})}}},{varre:1});
p(27,'Com',({D})=>{const s=praca(1,{raio:30,foco:[8,64,-141],humor:.2,olhaSol:[0,-.8]}),f=faixa(s);const[tx,tz]=f.userData.ponta(1);E.vapor(s,tx,64.4,tz,{n:10,h:3,esc:1.2});return{s,f:(t,c)=>{f.userData.poe(1);c.faz(t,io(t/D),{p:[tx+24,74,tz+44],a:[tx,70,tz-6],f:38},{p:[tx+20,72,tz+38],a:[tx,69,tz-6],f:36},{abre:.12,foco:[tx,65,tz]})}}},{varre:1});
// 28 — silêncio e chiado
p(28,0,({D})=>{const s=praca(1,{povo:0});L.povinho(s,{n:240,pos:i=>[(i%24-11.5)*1.2+.3*S(i*3),0,3-Math.floor(i/24)*1.3],ry:()=>PI,pula:()=>0});return{s,f:(t,c)=>{c.faz(t,io(t/D),{p:[0,3,14],a:[0,6,-20],f:42},{p:[0,4,12],a:[-6,14,-26],f:44},{abre:.1,foco:[0,3,0]})}}},{varre:1});
p(28,'sol',({D})=>{const s=praca(1,{raio:30,foco:[8,72,-150],humor:-.1,olhaSol:[0,0]});E.vapor(s,4,66,-138,{n:16,h:6,esc:2.4});E.vapor(s,12,66,-138,{n:16,h:6,esc:2.4});return{s,f:(t,c)=>{s.sol.position.x=8+.25*S(t*40)*Math.exp(-t*1.5);c.faz(t,io(t/D),{p:[8,82,-86],a:[8,75,-150],f:40},{p:[8,81,-92],a:[8,75,-150],f:38},{abre:.05,foco:[8,75,-150]})}}},{varre:1});
// 29 — ganhou
p(29,0,({D})=>{const s=praca(1),q=B(s,PIPO),[x,y,z]=balcao(s),g=SV(s,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:x+.9,y,z,ry:PI,pose:'festa',cara:'rindo',up:.3*Math.abs(S(t*6))});g.userData.poe(t,{x:x-.9,y,z,ry:PI,pose:'festa',up:.3*Math.abs(S(t*6+1))});c.faz(t,io(t/D),{p:[x+3,y+2.6,z-8],a:[x,y+2.6,z],f:38},{p:[x+1.6,y+2.4,z-7],a:[x,y+2.6,z],f:37},{abre:.25,foco:[x,y+2.6,z]})}}},{varre:1});
// 30 — o prefeito sobe correndo
p(30,0,sobe(78,98,[8,2.4,-.2],[7,2.6,.05],{quem:PREF,pose:'correr',cara:'medo',k:1,lado:1}),{varre:1});
p(30,'Escolhe',({D})=>{const s=praca(1),[x,y,z]=balcao(s),q=B(s,PREF),pp=B(s,PIPO),g=SV(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:x+2.4,y,z:z+.2,ry:-1.9,pose:'apontar',cara:'sorriso',fala:v,lado:.04*S(t*12)});pp.poe(t,{x:x-2,y,z:z+.4,ry:-.6+PI,pose:'idle',cara:'duvida'});g.userData.poe(t,{x:x+.2,y,z:z+1.2,ry:PI,pose:'idle',olha:[.6,0]});
 via(t,D,c,{p:[x+.5,y+3.8,z-9],a:[x+.2,y+2.4,z],f:38},{p:[x-.4,y+3.6,z-8],a:[x+.2,y+2.4,z],f:37},{foco:[x+.2,y+2.4,z]})}}});
// 31 — olhou pro Caio, pro prefeito, pro seu Ivo
p(31,0,({D})=>{const s=praca(1,{povo:20,povoZ:-12}),[x,y,z]=balcao(s),g=SV(s,PIPO),q=B(s,CAIO);return{s,f:(t,c)=>{g.userData.poe(t,{x,y,z,ry:PI,pose:'idle',olha:[-.6,-.8]});q.poe(t,{x:-6,z:-36,ry:PI,pose:'cima',cara:'encantado',up:.3*Math.abs(S(t*6))});
 c.faz(t,io(t/D),{p:[x+3,y+3.8,z-8.6],a:[x,y+2.2,z],f:38},{p:[x+2.4,y+3.6,z-8],a:[x,y+2.2,z],f:36},{abre:.3,foco:[x,y+2.2,z]})}}},{varre:1});
p(31,['Olhou',1],({D})=>{const s=praca(1),[x,y,z]=balcao(s),q=B(s,PREF),g=SV(s,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:x+2.4,y,z:z+.2,ry:-1.9,pose:'orgulho',cara:'sorriso',olha:[-.5,0]});g.userData.poe(t,{x:x+.2,y,z:z+1.2,ry:PI-.4,pose:'idle',olha:[.7,0]});via(t,D,c,{p:[x+1,y+3.4,z-7],a:[x+1.2,y+3,z],f:36},{p:[x+1.6,y+3.2,z-6.4],a:[x+1.3,y+3,z],f:34},{foco:[x+1,y+3,z]})}}});
p(31,['Olhou',2],({D})=>{const s=praca(1,{povo:0,extra:{exp:.94}}),q=B(s,IVO);Z.semSombra(q);lampadaLuz(s,'#ffc46b',10,10,2,4,4);return{s,f:(t,c)=>{q.poe(t,{x:0,z:2,ry:PI,pose:'idle',cara:'triste',olha:[0,-.9]});q.cabeca.rotation.x=-.5;c.faz(t,io(t/D),{p:[-1,10.4,-2.2],a:[0,3.4,2],f:42},{p:[-.6,9.8,-1.6],a:[0,3.6,2],f:40},{abre:.3,foco:[0,3.6,2]})}}},{varre:1});
// 32 — voltou pro meu pé
p(32,0,({D})=>{const s=praca(1),[x,y,z]=balcao(s),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{const u=io(clamp((t-.3)/1.1));q.poe(t,{x,y,z,ry:PI,pose:'idle',cara:[[0,'duvida'],[1.2,'emocao']]});g.userData.poe(t,{x:lerp(x+2.6,x,u),y,z:z+.3*(1-u),ry:lerp(PI,PI/2,u),deita:clamp((u-.6)/.4),estica:1.3,pose:u<.9?'andar':'idle'});
 via(t,D,c,{p:[x+2.4,y+4.4,z-7],a:[x+.6,y+1.4,z],f:40},{p:[x+1.6,y+4.6,z-6.4],a:[x+.6,y+1.2,z],f:40},{foco:[x,y+1.6,z]})}}});
p(32,'Um',({D})=>{const s=praca(1),[x,y,z]=balcao(s),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{q.poe(t,{x,y,z,ry:PI,pose:'idle',cara:'sorriso'});g.userData.poe(t,{x,y,z,ry:PI/2,deita:1,estica:1.3,pose:'idle',olha:[0,.4]});c.faz(t,io(t/D),{p:[x+3,y+7,z-7.4],a:[x+1,y+.6,z],f:38},{p:[x+2.4,y+6.4,z-6.8],a:[x+1,y+.6,z],f:38},{abre:.2,foco:[x+1,y,z]})}}});
// 33 — escorregou no centésimo degrau (já escurecendo)
const anoite={extra:{topo:'#2b2d6a',hor:'#d8607a',si:2.0,exp:1.02},solk:1.3};
const degrauCena=(i,fn,cam)=>({D,em})=>{const s=praca(1,anoite),tw=s.torre.userData,d=tw.degrau(i),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);const P0=fora(d,cam[0],cam[1],cam[2]),P1=fora(d,cam[3],cam[4],cam[5]);lampadaLuz(s,'#ffc46b',5,12,(P0[0]+d.x)/2,d.y+4.5,(P0[2]+d.z)/2);const fx=fn(s,tw,d,q,g,em);
 return{s,f:(t,c)=>{const a=fx(t)||[d.x,d.y+3,d.z];c.faz(t,io(t/D),{p:P0,a,f:cam[6]||36},{p:P1,a,f:cam[6]||36},{abre:.35,foco:a})}}};
p(33,0,degrauCena(70,(s,tw,d,q,g,em)=>{const te=em(33,'escorreguei')+.1;g.visible=false;return t=>{const i=t<te?lerp(76,70,t/te):70,e=tw.degrau(i),k=clamp((t-te)/.4);q.poe(t,{x:e.x,y:e.y+.5*S(PI*k),z:e.z,ry:e.ry+PI,pose:t<te?'andar':'caido',cara:t<te?'feliz':'susto'});q.raiz.rotation.x=-.9*k;return[e.x,e.y+2.4,e.z]}},[10,3,.25,9.4,2.6,.18,40]),{varre:1});
// 34 — a mão nas costas
p(34,0,degrauCena(70,(s,tw,d,q,g)=>{const dd=tw.degrau(72.5);return t=>{const k=io(clamp((t-.3)/1.2));q.poe(t,{x:d.x,y:d.y+.3*(1-k),z:d.z,ry:d.ry+PI,pose:k<.8?'caido':'idle',cara:k<.9?'susto':'alivio'});q.raiz.rotation.x=-.9*(1-k);g.userData.poe(t,{x:dd.x,y:dd.y,z:dd.z,ry:d.ry+PI,pose:'empurrar',olha:[0,0]})}},[8.6,3,.35,8,3,.3,38]));
// 35 — ninguém. Só ela.
p(35,0,degrauCena(70,(s,tw,d,q,g)=>{g.visible=false;return t=>{const k=io(clamp(t/.5));q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry+PI-PI*k,pose:'idle',cara:'duvida',olha:[S(t*3)*.6,0]})}},[8.4,3,-.35,8,3,-.3,38]),{varre:1});
p(35,'Só',degrauCena(70,(s,tw,d,q,g)=>{const d2=tw.degrau(74);return t=>{q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry,pose:'idle',cara:'emocao'});g.userData.poe(t,{x:d2.x,y:d2.y+.02,z:d2.z,ry:d.ry,deita:1,estica:1.0,pose:[[0,'idle'],[.6,'acenar']],olha:[0,.6]});return[d2.x,d2.y,d2.z]}},[6,8,.12,5.6,7.6,.12,40]),{varre:1});
// 36 — ela segurava (lembrança: aprendendo a andar)
p(36,0,({D})=>{const s=ruaPad('sepia'),q=B(s,MINI),g=SV(s,MINI);Z.semSombra(q);return{s,f:(t,c)=>{const k=clamp((t-.6)/.8);q.poe(t,{x:0,z:2.6,ry:.3,pose:'andar',cara:k>0&&k<1?'susto':'feliz'});q.raiz.rotation.x=-.35*S(PI*k);g.userData.poe(t,{x:-.3,z:1.6,ry:.3,pose:'segurar',olha:[0,.3]});
 via(t,D,c,{p:[3,3.4,10],a:[0,1.6,2],f:40},{p:[2.4,3.2,9],a:[0,1.6,2],f:40},{foco:[0,1.6,2.2]})}}},{varre:1});
p(36,'ficava',degrauCena(66,(s,tw,d,q,g)=>{const d2=tw.degrau(69);return t=>{const i=lerp(66,63,t/2.5),e=tw.degrau(i),e2=tw.degrau(i+2.6);q.poe(t,{x:e.x,y:e.y,z:e.z,ry:e.ry+PI,pose:'andar',cara:'emocao'});g.userData.poe(t,{x:e2.x,y:e2.y,z:e2.z,ry:e.ry+PI,pose:'segurar',olha:[0,-.2]});return[e.x,e.y+2.6,e.z]}},[8,3,.3,7.4,3,.25,40]));
// 37 — nunca caiu; bicicleta
p(37,0,({D})=>{const s=praca(.3,{povo:20,povoZ:-10}),q=B(s,PIPO);return{s,f:(t,c,v)=>{q.poe(t,{x:0,z:3,ry:.15,pose:'orgulho',cara:'sorriso',fala:v});via(t,D,c,{p:[.6,3.6,9.2],a:[0,3.4,3],f:36},{p:[.3,3.5,8.2],a:[0,3.45,3],f:35},{abre:.5,foco:[0,3.4,3.6]})}}},{varre:1});
p(37,'Nem',({D})=>{const s=ruaPad('dia'),b=Z.bicicleta(s),q=B(s,PIPO),g=SV(s,PIPO);Z.semSombra(q);return{s,f:(t,c)=>{const x=lerp(-5,2,t/D),w=.18*S(t*5);b.position.set(x,0,2.2);b.rotation.set(w,0,0);q.poe(t,{x:x-.3,z:2.2,y:1.3,ry:PI/2,pose:'dirigir',cara:'medo',rx:w});
 g.userData.poe(t,{x:x-1.9,z:1.5,ry:0,perfil:1,pose:'empurrar',olhos:0});via(t,D,c,{p:[x-1,4,13],a:[x-.6,2.4,2],f:40},{p:[x+1,4,12],a:[x-.4,2.4,2],f:40},{foco:[x,2.4,2.2]})}}},{varre:1});
p(37,'Agora',degrauCena(50,(s,tw,d,q,g)=>{const d2=tw.degrau(52.5);return t=>{q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry+PI,pose:'idle',cara:'sorriso'});g.userData.poe(t,{x:d2.x,y:d2.y,z:d2.z,ry:d.ry+PI,pose:'idle',olha:[.3,0],fase:1});return[d.x,d.y+3.2,d.z]}},[6.6,2.4,.4,6,2.2,.35,36]));
// 38 — batem na porta
p(38,0,({D,em})=>{const[s,d]=casaNoite(),q=B(s,PIPO),ta=.9;return{s,f:(t,c)=>{d.userData.folha.rotation.y=-1.6*io(clamp((t-ta)/.5));q.poe(t,{x:0,z:lerp(-2,-.4,io(clamp((t-ta)/.5))),ry:0,pose:'andar',cara:'duvida'});q.raiz.visible=t>ta+.1;
 c.bate(t-.2,.08);c.bate(t-.5,.08);via(t,D,c,{p:[-2,4,11],a:[0,2.6,-1],f:40},{p:[-1,3.8,9.6],a:[0,2.6,-1],f:39},{foco:[0,2.6,-.6]})}}});
p(38,'Era',({D})=>{const[s,d]=casaNoite(),q=B(s,IVO);d.userData.folha.rotation.y=-1.6;return{s,f:(t,c)=>{q.poe(t,{x:0,z:4.2,ry:PI,pose:'idle',cara:'vergonha',olha:[0,.2]});via(t,D,c,{p:[.5,4.2,-.6],a:[0,3.6,4.2],f:46},{p:[.3,4.15,-.4],a:[0,3.6,4.2],f:45},{abre:.45,foco:[0,3.8,3.2]})}}},{varre:1});
// 39 — a sombra com formato de poste
p(39,0,({D})=>{const[s,d]=casaNoite(),q=B(s,IVO),pp=B(s,PIPO),sp=Z.sombraPoste(s);d.userData.folha.rotation.y=-1.6;return{s,f:(t,c)=>{q.poe(t,{x:0,z:1.6,ry:PI,pose:'idle',cara:'vergonha'});pp.poe(t,{x:0,z:-.6,ry:0,pose:'idle',cara:[[0,'duvida'],[.8,'susto']]});sp.userData.poe(t,{x:1.4,z:3.4,ry:0});
 c.faz(t,io(t/D),{p:[-1.6,4.4,10],a:[0,3.2,1],f:40},{p:[5,4.4,9],a:[.6,3.6,2.4],f:40},{abre:.3,foco:[.6,3.4,2.4]})}}},{varre:1});
p(39,'formato',({D})=>{const[s,d]=casaNoite(),sp=Z.sombraPoste(s),q=B(s,IVO);d.userData.folha.rotation.y=-1.6;return{s,f:(t,c)=>{sp.userData.poe(t,{x:0,z:3.4,ry:-.2,pulo:t<.6?0:.0});sp.userData.piv.rotation.z=.12*S(t*2);q.poe(t,{x:-1.2,z:1.6,ry:PI-.4,pose:'idle',cara:'vergonha'});c.faz(t,io(t/D),{p:[1.6,2,10],a:[0,4.4,3.4],f:38},{p:[.6,1.6,9],a:[0,5.2,3.4],f:38},{abre:.35,foco:[0,4.4,3.4]})}}});
// 40 — a sombra da dona Lurdes cansou do sossego
p(40,0,({D})=>{const s=praca(1,{noite:1}),po=E.poste(s,0,3,{acesa:1,luz:14}),sp=Z.sombraPoste(s);lampadaLuz(s,'#ffc46b',8,10,3,4,6);return{s,f:(t,c)=>{const u=clamp((t-.4)/.8);sp.userData.poe(t,{x:u*2.6,z:3.6+u*.6,ry:0,deita:1-u,pulo:u>=1?1:0});if(u>=1)sp.position.x=2.6+.9*(t-1.2);
 via(t,D,c,{p:[-2,5,13],a:[1,3,3],f:40},{p:[.6,5,12.4],a:[2.4,3.4,3.4],f:40},{foco:[2,3,3.4]})}}},{varre:1});
// 41 — dormiu catorze horas
p(41,0,({D})=>{const s=quartoIvo(1),q=B(s,IVO),sp=Z.sombraPoste(s);return{s,f:(t,c)=>{deitado(q,t,{cara:'dormindo'});q.cabeca.rotation.z=.05*S(t*1.4);sp.userData.poe(t,{x:-.9,y:2.6,z:-2.2,ry:PI,deita:1});sp.scale.setScalar(.62);s.rel.userData.hora((t*6)%12,(t*360)%60);
 via(t,D,c,{p:[2.4,7.4,8],a:[-.6,1.8,0],f:40},{p:[1.6,6.6,6.4],a:[-.6,1.8,0],f:38},{abre:.25,foco:[-.6,2,0]})}}},{varre:1});
// 42 — o poste acordado
const pracaNoite=()=>{const s=praca(1,{noite:1});const po=E.poste(s,0,3,{acesa:1,luz:16});po.traverse(o=>{if(o.isMesh)o.castShadow=false});const ol=Z.olhosPoste(po);po.rotation.y=-PI/2;return[s,po,ol]};
p(42,0,({D})=>{const[s,po,ol]=pracaNoite();return{s,f:(t,c)=>{ol(t);via(t,D,c,{p:[-4,8,7],a:[0,4.4,3],f:38},{p:[-2,7,6],a:[0,5.4,3],f:36},{abre:.25,foco:[0,6,3]})}}},{varre:1});
p(42,'passou',({D})=>{const[s,po,ol]=pracaNoite();return{s,f:(t,c)=>{ol(t);c.faz(t,io(t/(D+.5)),{p:[1.4,6.4,6.2],a:[0,6.2,3],f:30},{p:[3,8,20],a:[0,5.4,0],f:42},{abre:.3,foco:[0,6.2,3]})}}});
export const planos=()=>P;
export const SONS=[[11,'velcro.',-.3,'zip',.6],[12,'foram!',-.1,'vupt',.5],[13,'flecha.',-.3,'vupt',.4],[22,'subi',0,'sobe',.4],[25,'esticou.',-.3,'sobe',.5],[27,'dedo.',0,'uau',.4],[28,'chiado',0,'zumbe',.4],[33,'escorreguei',.1,'tum',.6],[38,'bateram',0,'batidas',.5]];
