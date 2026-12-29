import {cena,S} from './nucleo.js';import * as E from './cenarios.js';import * as L from './lugares.js';import * as H from './chuva.js';import {boneco,ELENCO} from './bonecos.js';
const v=(k,mk,A=[0,4.4,14],B=[0,3.4,0])=>()=>{const s=cena(k,{raio:15});E.chao(s);const f=mk(s);return{s,f:(t,c)=>{f?.(t,c);c.faz(t,0,{p:A,a:B,f:42},undefined,{abre:.3,foco:[0,3,0]})}}};
export default{
igreja:v('dia',s=>{const g=H.igreja(s);g.position.z=-6;const p=H.pomba(s,{s:1.2});p.position.set(0,10.2,-6);return t=>{g.userData.sino.userData.poe(t)}},[14,10,26],[0,6,-4]),
bichos:v('dia',s=>{const c=H.cachorro(s);c.position.set(-3,0,1);const g=H.galinha(s);g.position.set(0,0,2);const x=H.xicara(s,{quente:1});x.position.set(2,1,3);const b=H.bandeja(s);b.position.set(4.5,1,1);const d=H.dentadura(s);d.position.set(-1,1,4);H.chinelo(s).position.set(1,0,5);H.rolo(s).position.set(-5,0,3);const r=H.corda(s);r.userData.poe([-6,1,0],[6,3,0],1);return t=>{c.userData.poe(t,{corre:1});g.userData.poe(t);x.userData.poe?.(t)}},[0,5,13],[0,1.5,1]),
nuvem:v('manha',s=>{const n=H.cidadeNuvem(s);const q=boneco(s,ELENCO.pipo);return t=>{q.poe(t,{x:0,z:4,pose:'idle'})}},[0,8,22],[0,2,-8]),
pao:v('dia',s=>{const g=H.varalPao(s);const a=H.gotasSobe(s);return t=>g.userData.poe(t)},[0,4,14],[0,4,0])};
