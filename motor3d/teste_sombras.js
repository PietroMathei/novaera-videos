import {cena,S,PI} from './nucleo.js';import * as L from './lugares.js';import * as W from './panorama.js';import * as K from './criaturas.js';import * as Z from './sombras.js';import {boneco,ELENCO} from './bonecos.js';
const N={nd:[90,520]};
const praca=(cl='tarde',x={})=>{const s=cena(cl,{nuvens:false,raio:x.raio||24,foco:x.foco||[0,2,-2],extra:{...N,...x.extra}});L.praca(s,{morros:0,leao:[9,-9.5]});W.encosta(s,{prefZ:-30});s.torre=Z.torreRelogio(s,{x:-15,z:-27});const sol=K.solVivo(s,{r:16});sol.position.set(0,x.solY||62,-250);s.sol=sol;return s};
const v=(mk,A,B,f=44,x={})=>()=>{const s=praca(x.cl||'tarde',x);const g=mk(s);return{s,f:(t,c)=>{s.sol.userData.poe(t,{humor:.6,luz:.6});g?.(t);c.faz(t,0,{p:A,a:B,f},undefined,{abre:.15,foco:B})}}};
export default{get faixa(){return extra.faixa},
largada:v(s=>{const q=boneco(s,ELENCO.pipo);Z.semSombra(q);const g=Z.sombraViva(s,ELENCO.pipo);return t=>{q.poe(t,{x:0,z:3,pose:'agachar'});g.userData.poe(t,{x:0,z:3.6,deita:.4,pose:'idle'})}},[2,5,16],[0,3,0],42,{extra:{dir:[1,4,-12]}}),
correr:v(s=>{const g=Z.sombraViva(s,ELENCO.pipo),h=Z.sombraViva(s,{...ELENCO.pipo,semente:4});const pa=Z.patinete(s);pa.position.set(3,0,1);const po=Z.sombraPoste(s);return t=>{g.userData.poe(t,{x:-2,z:2,perfil:1,pose:'correr'});h.userData.poe(t,{x:1,z:2,pose:'sentar'});po.userData.poe(t,{x:5,z:0,pulo:1})}},[0,4,14],[0,3,0],42),
cidade:v(s=>{},[-10,40,40],[0,10,-80],44,{raio:70,foco:[0,0,-40]}),
torre:v(s=>{const q=boneco(s,ELENCO.pipo),d=s.torre.userData.degrau(40);return t=>q.poe(t,{x:d.x,y:d.y,z:d.z,ry:d.ry,pose:'andar'})},[-4,14,-12],[-15,12,-27],44,{raio:30,foco:[-15,10,-27]}),
topo:v(s=>{const T0=s.torre,y=T0.userData.topo;const q=boneco(s,ELENCO.pipo);const g=Z.sombraViva(s,ELENCO.pipo);return t=>{q.poe(t,{x:-15,z:-24,y,ry:PI,pose:'cima'});g.userData.poe(t,{x:-15,z:-24.6,y:y,ry:0,deita:1,estica:30,pose:'cima'})}},[-12,40,6],[-12,10,-90],46,{raio:60,foco:[-15,20,-40],solY:48}),
};
export const extra={
faixa:v(s=>{const f=Z.faixaSombra(s,{x0:-15,z0:-31,x1:9.5,z1:-141,larg:2.4,alt:s.alt});const g=Z.faixaSombra(s,{x0:-20,z0:4,x1:20,z1:2,larg:2.6});return t=>{f.userData.poe(.8);g.userData.poe(.9)}},[0,30,30],[-4,8,-40],44,{raio:60,foco:[0,10,-40]}),
};
