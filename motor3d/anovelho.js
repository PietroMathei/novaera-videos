// ANO VELHO (31/12, "O saco do ano velho"): barba até o chão (encolhe), o SACO DOS DIAS (pesado, cochicha, murcha),
// diaFolha (o dia ruim: folhinha de calendário com rostinho, que pode ser de chuva, de prova, de pão queimado...), fogos (esperando no telhado e estourando),
// trator que empina, bebê-ano-novo de fralda na bicicleta de rodinha, mangueira com mangas, cicatriz que brilha; lugar: estradaSaida (a estrada que sai da cidade à noite).
import {T,S,C,PI,lerp,clamp,io,out,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto} from './nucleo.js';
import * as E from './cenarios.js';import * as L from './lugares.js';import * as W from './panorama.js';
const rn=(i,k)=>{const x=S(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)};
// BARBA comprida presa no queixo de um boneco: poe(comp) comprimento em unidades (até o chão ~3.6)
export function barbaLonga(q,{cor='#f4f4f0'}={}){const g=grupo(q.cabeca,0,-.55,.55),m=mat(cor,{roughness:1});const pc=[...Array(7)].map((_,i)=>bola(g,m,.62-.05*i,0,0,0,1,1,.5));
 g.userData.poe=(comp,t=0)=>{pc.forEach((b,i)=>{const u=i/6;b.position.set(.04*S(t*2+i),-u*comp,.12*u+.04*S(t*1.6+i));b.scale.set(1.1-.35*u,1.3*comp/3.6+.3,.55)})};g.userData.poe(3.6);return g}
// SACO DOS DIAS: origem no chão. poe(t,{cheio 0..1, cochicho 0..1}); folhas de dia saindo pela boca
export function sacoDias(p,{s=1}={}){const g=grupo(p),k=grupo(g);g.scale.setScalar(s);const lo=mat('#fff',{t:'tabua|#a8864e|#977544',rx:3,ry:3,roughness:1});
 const pr=[[0,0],[1.6,.1],[2.3,.8],[2.5,1.9],[2.2,3],[1.4,3.7],[.7,3.95],[.55,4.2],[.75,4.6],[0,4.7]].map(([r,y])=>new T.Vector2(r,y));const me=new T.Mesh(new T.LatheGeometry(pr,30),lo);me.castShadow=true;k.add(me);
 const no=new T.Mesh(new T.TorusGeometry(.62,.13,8,22),mat('#6a4a2a'));no.rotation.x=PI/2;no.position.y=4.15;k.add(no);
 for(let i=0;i<9;i++)bloco(k,mat('#8a6a3a'),.4,.4,.06,C(i*.7)*2.36,1.2+i*.3,S(i*.7)*2.36,.02).rotation.y=-i*.7;
 const fo=[...Array(6)].map((_,i)=>{const d=diaFolha(k,{s:.5,num:[3,14,22,9,17,28][i],cara:i%2?'triste':'bravo'});d.position.set(-.5+i*.2,4.45+.1*(i%3),-.1+.05*i);d.rotation.set(-.3,0,-.6+i*.24);return d});
 const luz=new T.PointLight('#ffc070',0,8,1.6);luz.position.set(0,4.8,1);k.add(luz);
 g.userData.poe=(t,{cheio=1,cochicho=0,luzk=0}={})=>{const a=.75+.25*cheio;k.scale.set(a*(1+.02*S(t*3)),.55+.45*cheio,a*(1+.02*C(t*2.6)));k.rotation.z=cochicho*.03*S(t*20);fo.forEach((d,i)=>{d.visible=cheio>.3;d.rotation.z=-.6+i*.24+cochicho*.15*S(t*9+i)});luz.intensity=luzk*6};return g}
// DIA (folhinha de calendário com rostinho): num, cara feliz|triste|bravo|choro|dormindo, quente (brilho)
export function diaFolha(p,{s=1,num=13,cara='triste',cor='#fff8ea',topo='#e0483e',quente=0,clima=null}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat(cor,{roughness:.8,emissive:quente?'#ffb050':'#000',emissiveIntensity:quente?.22:0}),1.4,1.7,.12,0,0,0,.06);
 bloco(g,mat(topo),1.42,.42,.14,0,1.3,0,.05);for(const x of[-.4,.4])cil(g,mat('#5a5a66',{metalness:.6}),.06,.06,.3,x,1.6,0,6);
 texto(g,String(num),{h:.62,cor:'#2a2630',borda:null,y:.78,z:.08});const ol=[-1,1].map(x=>{bola(g,mat('#1d1a22'),.07,x*.28,.42,.08);return x});
 const b=new T.Mesh(new T.TorusGeometry(.16,.03,6,14,PI),mat('#1d1a22'));b.position.set(0,cara=='feliz'?.24:.14,.08);b.rotation.z=cara=='feliz'?PI:0;g.add(b);
 if(cara=='bravo')for(const x of[-1,1]){const c=bloco(g,mat('#1d1a22'),.22,.04,.03,x*.28,.58,.08,.01);c.rotation.z=x*-.4}
 if(cara=='choro'){const l=bola(g,mat('#8ad0ff',{roughness:.1}),.06,.32,.3,.1,1,1.4,1);g.userData.lag=l}
 if(clima=='chuva'){const n=L.nuvem(g,{s:.35,cor:'#9aa6b8'});n.position.set(.5,1.9,.2);g.userData.nuvem=n}
 if(quente){const l=new T.PointLight('#ffb050',1.4,4,1.6);l.position.set(0,.4,.8);g.add(l)}
 g.userData.poe=t=>{g.rotation.z=.08*S(t*3);if(g.userData.lag){const u=(t*.8)%1;g.userData.lag.position.y=.3-u*.4}};return g}
// FOGOS: foguetes esperando num telhado (com pavio) e estouros. fogos(s,{x,y,z,n}) -> {poe(t,{sobe:t0})}
export function fogos(s,{x=0,y=6,z=-8,n=6,cores=['#ffd23a','#ff5a7a','#5ad0ff','#9aff6a','#ff9a3a','#c88aff']}={}){const F=[...Array(n)].map((_,i)=>{const g=grupo(s,x+(i-(n-1)/2)*.8,y,z);cil(g,mat(cores[i%cores.length]),.12,.12,.9,0,0,0,8);const pt=new T.Mesh(new T.ConeGeometry(.16,.3,8),mat('#fff'));pt.position.y=1.05;g.add(pt);cil(g,mat('#8a6a3a'),.02,.02,1.4,0,-.7,0,4);return g});
 const B=E.enxame(s,new T.SphereGeometry(.3,6,5),new T.MeshBasicMaterial({color:'#ffffff',toneMapped:false}),n*60,(i,t,o)=>{const f=Math.floor(i/60),u=(s.__fu??-1)-f*.25;if(u<.6||u>2.6){o.s=.001;return}const k=u-.6,a=i*2.399,b=(i%60)/60*PI,r=9*(1-Math.exp(-k*2));
  o.x=x+(f-(n-1)/2)*5+C(a)*S(b)*r;o.y=y+16+f%3*3+C(b)*r-1.2*k*k;o.z=z+S(a)*S(b)*r;o.s=(1-k/2)*1.4;o.cor=new T.Color(cores[f%cores.length]).multiplyScalar(3)});
 return{F,poe(t,u=-1){s.__fu=u;B.at(t);F.forEach((g,i)=>{const k=u-i*.25;g.position.y=y+(k>0?Math.min(16+i%3*3,30*k*k):0);g.visible=k<.6})}}}
// TRATOR (empina): poe(t,empina 0..1)
export function trator(p,{cor='#e0423a'}={}){const g=grupo(p),k=grupo(g),m=mat(cor,{roughness:.5});bloco(k,m,2.4,1.4,4,0,1.2,.2,.2);bloco(k,m,2.2,1.6,1.6,0,2.6,-1,.15);bloco(k,mat('#9ad8ff',{roughness:.1}),2.25,1,1.2,0,2.9,-1,.05);
 cil(k,mat('#3a3a40'),.14,.14,1.4,.6,2.6,1.4,8);const rd=[];for(const[x,z,r]of[[-1.4,-1.4,1.3],[1.4,-1.4,1.3],[-1.3,1.6,.7],[1.3,1.6,.7]]){const w=cil(k,mat('#2a2630'),r,r,.6,x,r,z,18);w.rotation.z=PI/2;rd.push(w);cil(k,mat('#ffd23a'),r*.45,r*.45,.62,x,r,z,14).rotation.z=PI/2}
 g.userData.poe=(t,e=0)=>{k.rotation.x=-.6*e;k.position.y=1.5*e;rd.forEach(w=>w.rotation.x=t*6)};return g}
// BEBÊ ANO NOVO de fralda numa bicicleta de rodinha. Precisa do boneco já criado (q) e de SB (sombras.js)
export function bikeRodinha(p,SB,{cor='#ff8ab0'}={}){const g=grupo(p),b=SB.bicicleta(g,{cor});b.scale.setScalar(.62);b.rotation.y=PI/2;for(const x of[-.6,.6]){cil(g,mat('#5a5a66'),.04,.04,.6,x,.3,-.9,4);const r=cil(g,mat('#fff'),.22,.22,.12,x,.22,-.95,12);r.rotation.z=PI/2}return g}
export function fralda(q){const f=grupo(q.raiz,0,1.2,0);bloco(f,mat('#ffffff',{roughness:.9}),1.25,.9,.9,0,0,0,.3);bola(f,mat('#ffd0e0'),.12,.5,.25,.46);bola(f,mat('#ffd0e0'),.12,-.5,.25,.46);return f}
// MANGUEIRA com mangas
export function mangueira(p,x,z,{s=1.3}={}){const a=E.arvore(p,x,z,{s,semente:21,cor:'#3f9a3a'});for(let i=0;i<14;i++){const m=bola(a,mat(i%3?'#ffb030':'#e0602a',{roughness:.5}),.18,1.8*S(i*2.4),2.8+.7*S(i*1.7),1.6*C(i*2.4),1,1.25,1)}return a}
// CICATRIZ no antebraço direito do boneco (brilha com k)
export function cicatriz(q){const g=grupo(q.anteD,0,-.35,.22);const m=new T.MeshBasicMaterial({color:'#ffd9b0',toneMapped:false});const c=bloco(g,m,.07,.42,.04,0,0,0,.01);c.rotation.z=.4;const l=new T.PointLight('#ffd060',0,3,1.6);l.position.z=.4;g.add(l);
 return{poe(k=0,t=0){m.color.set('#ffd9b0').lerp(new T.Color('#ffd23a'),k).multiplyScalar(1+3*k*(1+.3*S(t*12)));l.intensity=k*4}}}
// POSTO (de saúde) com cruz
export function posto(p,x,z){const g=grupo(p,x,0,z);bloco(g,mat('#fff',{t:'tijolo|#e6eef2|#f4f8fa',rx:3,ry:2}),8,4.6,5,0,0,0,.05);bloco(g,mat('#3a8a5a'),8.4,.5,5.4,0,4.6,0,.05);
 const c=grupo(g,0,5.8,2.6);bloco(c,luzm('#ff4a4a',1.4),.4,1.4,.2,0,-.7,0,.05);bloco(c,luzm('#ff4a4a',1.4),1.4,.4,.2,0,-.2,0,.05);E.porta(g,0,0,2.52,{cor:'#7fb8dc',w:1.8,h:3});texto(g,'POSTO',{h:.55,cor:'#2a5a3a',borda:null,y:3.7,z:2.6});return g}
// ESTRADA saindo da cidade à noite: asfalto com faixa até o horizonte, postes acesos, placa, morros e a cidade atrás
export function estradaSaida(s,{z0=10,z1=-260}={}){const g=grupo(s);E.chao(s,'grama|#4f8f4a|#3f7a3a',80);const L0=z0-z1;bloco(g,mat('#fff',{t:'asfalto|#4a4f5e|#5a5f6e',rx:2,ry:L0/8}),8,.05,L0,0,0,(z0+z1)/2,.0);
 for(let i=0;i<40;i++)bloco(g,mat('#fff6d0',{emissive:'#fff6d0',emissiveIntensity:.4}),.22,.06,1.6,0,.03,z0-i*6.5,.0);
 for(let i=0;i<14;i++){const z=z0-6-i*16;for(const sx of[-1,1]){if((i+(sx>0?1:0))%2)continue;E.poste(g,sx*5.4,z,{ry:sx>0?-PI/2:PI/2,acesa:1})}}
 const pl=grupo(g,5.4,0,z0-14);cil(pl,mat('#8a8a96'),.07,.07,2.6,0,0,0,6);bloco(pl,mat('#2f8f5a'),2.6,.9,.1,0,2.6,0,.05);texto(pl,'ATÉ LOGO',{h:.4,cor:'#fff',borda:null,y:2.6,z:.06});
 for(let i=0;i<30;i++)E.arvore(g,(i%2?1:-1)*(9+rn(i,1)*14),z0-rn(i,2)*240,{s:1+rn(i,3),semente:i});W.montanhas(s,{z:-300});return g}
