import {cena,S} from './nucleo.js';import * as E from './cenarios.js';import * as L from './lugares.js';import * as H from './chuva.js';import * as G from './gota.js';import * as SB from './sombras.js';import {boneco,ELENCO} from './bonecos.js';
const v=(k,mk,A=[0,4.4,14],B=[0,3.4,0])=>()=>{const s=cena(k,{raio:15});E.chao(s);const f=mk(s);return{s,f:(t,c)=>{f?.(t,c);c.faz(t,0,{p:A,a:B,f:42},undefined,{abre:.3,foco:[0,3,0]})}}};
const gt=k=>v('manha',s=>{const g=G.gotaGigante(s,{r:3});g.position.set(0,12,0);g.userData.poe(k);const q=boneco(s,ELENCO.pipo);return t=>{q.poe(t,{x:0,y:12+g.userData.centro(k)-2,z:0,pose:'idle'})}},[0,8,26],[0,7,0]);
export default{g0:gt(.2),g3:gt(.45),g6:gt(.7),g1:gt(1),
coisas:v('dia',s=>{G.sacoCartas(s).position.set(-3,0,1);G.carta(s).position.set(0,2,3);const b=G.bikeCao(s,H,SB);b.position.set(3,0,1);return t=>b.userData.poe(t)},[0,5,13],[0,1.5,1]),
mar:()=>{const s=cena('manha',{raio:30,nuvens:false});G.marLonge(s);H.cidadeNuvem(s,{povo:4});return{s,f:(t,c)=>c.faz(t,0,{p:[0,6,30],a:[0,-60,-140],f:42},undefined,{abre:.05,foco:[0,-60,-120]})}},
estouro:v('dia',s=>{const e=G.estouro(s,{r:8});G.cheiroCafe(s,[[-3,2],[3,1]]);return t=>e.poe(.4)},[0,8,22],[0,1,0])};
