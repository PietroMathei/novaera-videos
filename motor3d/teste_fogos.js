import {cena,S,PI} from './nucleo.js';import * as E from './cenarios.js';import * as A from './anovelho.js';
export default{f:()=>{const s=cena('noite',{raio:15});E.chao(s);const f=A.fogos(s,{x:0,y:2,z:-4});return{s,f:(t,c)=>{f.poe(t,1.5);c.faz(t,0,{p:[0,6,30],a:[0,16,-4],f:42},undefined,{abre:.1,foco:[0,16,-4]})}}}};
