import {cena,S} from './nucleo.js';import * as L from './lugares.js';import * as P from './panorama.js';import {boneco,ELENCO} from './bonecos.js';
const N={nd:[90,520]};
const v=(k,mk,A,B,f=44,x={})=>()=>{const s=cena(k,{nuvens:false,raio:x.raio||60,foco:x.foco||[0,0,-40],extra:N});const g=mk(s);return{s,f:(t,c)=>{g?.(t);c.faz(t,0,{p:A,a:B,f},undefined,{abre:.05,foco:B})}}};
export default{
valedia:v('dia',s=>{P.vale(s)},[0,42,34],[0,2,-60]),
valetarde:v('tarde',s=>{P.vale(s)},[-14,16,10],[4,8,-80]),
mirante:v('manha',s=>{P.vale(s,{mirante:1});const b=boneco(s,ELENCO.pipo);return t=>b.poe(t,{x:0,z:0,y:s.alt(0,0),ry:Math.PI-.3})},[3.4,56,14],[-.6,40,-16],44,{raio:20,foco:[0,46,0]}),
noite:v('noite',s=>{P.vale(s,{noite:1})},[0,30,24],[0,4,-60]),
praca:v('tarde',s=>{L.praca(s,{leao:[9,-9.5],morros:0});P.encosta(s);const b=boneco(s,ELENCO.pipo);return t=>b.poe(t,{x:0,z:3})},[1.4,5,16],[0,5,-6],44,{raio:24,foco:[0,2,-4]}),
praca2:v('dia',s=>{L.praca(s,{leao:[9,-9.5],morros:0});P.encosta(s);},[-3,12,20],[0,7,-20],44,{raio:24,foco:[0,2,-4]})};
