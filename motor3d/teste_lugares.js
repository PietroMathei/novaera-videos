import {cena,S,C,PI,lampadaLuz} from './nucleo.js';import * as E from './cenarios.js';import * as K from './criaturas.js';import * as L from './lugares.js';import {boneco,ELENCO,abracados} from './bonecos.js';
const v=(k,mk,A=[0,4.4,13],B=[0,3.4,0],o={})=>()=>{const s=cena(k,{raio:15,...o});const f=mk(s);const b=o.sem?null:boneco(s,ELENCO.pipo);return{s,f:(t,c)=>{b?.poe(t,{x:o.x||0,z:o.z||1,y:o.y||0,cara:o.cara||'encantado',pose:o.pose||'idle'});f?.(t);c.faz(t,0,{p:A,a:B,f:o.f||42},undefined,{abre:o.abre??.35,foco:[o.x||0,2,o.z||1]})}}};
export default{
praca:v('sinistro',s=>{L.praca(s);L.povinho(s,{n:46,pos:i=>[(i%12-5.5)*1.5,0,-1.6-Math.floor(i/12)*1.6],ry:()=>0})},[0,5.5,17],[0,5,-6],{raio:24,z:4}),
pracanoite:v('terror',s=>{L.praca(s,{noite:1,nev:1,festa:0});return t=>s.leao.userData.poe(t,{rabo:0,fala:.5})},[-1,3.4,13],[0,4.4,-6],{raio:22,z:0,x:-3}),
poco:v('terror',s=>{L.quintalPoco(s)},[2,4,14],[0,2.6,-2],{raio:18,x:-2.6,z:1.5,cara:'medo'}),
estacao:v('sinistro',s=>{L.estacao(s);const w=L.vaca(s);w.position.set(3,0,3);w.rotation.y=-.6},[0,4,16],[0,4,-3],{raio:20,x:-1.5,z:2.5,cara:'duvida'}),
cofre:v('terrordentro',s=>{L.cofre(s)},[0,4.4,12],[0,3,-2],{z:2,x:-2}),
parede:v('terrordentro',s=>{L.parede400(s);lampadaLuz(s,'#ffc070',60,20,0,6,4)},[0,5,13],[0,5.4,-2],{z:1}),
padaria:v('dia',s=>{L.padaria(s);L.horta(s,2.6,1.4);const n=L.nuvem(s,{cor:'#8fa0b4'});n.position.set(2.6,5.6,1.4);L.chuvinha(s,2.6,5.4,1.4)},[0,4.6,14],[.4,3.6,-1],{x:-2.4,z:2.4}),
ladeira:v('terror',s=>{L.ladeira(s)},[0,3.4,14],[0,3.4,-4],{raio:20,cara:'susto'}),
ponte:v('terror',s=>{L.ponte(s)},[-3,3,13],[0,2.6,-2],{raio:18,z:0,cara:'susto'}),
gruta:v('cova',s=>{K.gruta(s);const p=K.portaGigante(s);p.position.z=-9;p.userData.abre(.1)},[0,3,17],[0,6,-6],{raio:24,x:-1.2,z:2,cara:'medo'}),
morro:v('noite',s=>{L.morro(s);const a=K.solVivo(s,{r:2.1});a.position.set(2.2,2.3,-1.6);const q=boneco(s,L.ELENCO26.amaro);L.poeChapeu(q);return t=>{a.userData.poe(t,{humor:.4});q.poe(t,{x:-1.2,z:.6,y:s.h(-1.2,.6),ry:.5,pose:'empurrar',cara:'sorriso'})}},[-3,5.4,15],[0,2.6,-3],{raio:18,x:-3.4,z:2,y:-.5}),
morrodia:v('manha',s=>{L.morro(s,{noite:0});const a=K.solVivo(s,{r:2.1});a.position.set(1,7,-8);return t=>a.userData.poe(t,{humor:1})},[3,6,16],[0,3.4,-6],{raio:18,z:2,y:-.5}),
fila:v('dia',s=>{L.campoVila(s);const a=boneco(s,L.ELENCO26.bruno),b=boneco(s,L.ELENCO26.catarina),c=L.vaca(s,1);const d=boneco(s,L.ELENCO26.prefeito);const l=L.barracaLimonada(s);l.position.set(4.4,0,4);return t=>{a.poe(t,{x:-3.4,z:2.2,pose:'acenar',cara:'orgulho'in{}?0:'esperto'});c.position.set(-5.2,5.2,2.4);b.poe(t,{x:-.6,z:2.2,pose:'orgulho',cara:'decidido'});d.poe(t,{x:2,z:2,cara:'esperto'})}},[0,5,17],[0,3.4,0],{raio:18,x:4.4,z:2.2}),
navio:v('dia',s=>{E.LUGARES;L.mar(s,{z:-42});E.chao(s,'pedra|#c9b896|#b5a380',14,0,8,200,24);const n=L.navio(s,1);n.position.set(4,.6,-9);return t=>n.rotation.z=.02*S(t*2)},[0,5,19],[0,4.4,-6],{raio:24,z:3,x:-3}),
bichos:v('dia',s=>{L.campoVila(s,{gelo:1});const g=L.galo(s,1.5);g.position.set(-2.8,0,3);const f=L.foguete(s,1);f.position.set(3.2,0,.8);const p=L.peixe(s);p.position.set(.2,.6,4.4);const a=L.poteAzeitona(s);a.position.set(1.4,0,4.4);const u=L.luneta(s);u.position.set(-1,0,4);return t=>f.userData.fogo(1,t)},[0,4,14],[0,2.6,0],{raio:18,z:2,x:.6}),
abraco:()=>{const s=cena('tarde',{raio:12});E.rua(s);const a=boneco(s,ELENCO.pai),b=boneco(s,ELENCO.pipo),c=boneco(s,ELENCO.tio),d=boneco(s,ELENCO.vo);return{s,f:(t,k)=>{abracados(t,a,b,{x:-2.6,z:1,y:0});abracados(t,c,d,{x:2.4,z:1});k.faz(t,0,{p:[0,4,14],a:[0,3,0],f:42},undefined,{abre:.3})}}},
};
