import {cena,S,PI,grupo} from './nucleo.js';import * as N from './nucleo.js';import * as E from './cenarios.js';import {boneco,ELENCO} from './bonecos.js';
const v=(k,mk,A,B,o={})=>()=>{const s=cena(k,o);const f=mk(s);const b=o.sem?null:boneco(s,ELENCO.pipo);return{s,f:(t,c)=>{b?.poe(t,{x:o.x||0,z:o.z||0,cara:'feliz',pose:'acenar'});f?.(t);c.faz(t,0,{p:A,a:B,f:o.f||42},undefined,{abre:.35,foco:[o.x||0,2,o.z||0]})}}};
export default{
rua:v('dia',s=>{E.rua(s,{sem:2});const c=E.carro(s,-6,-3,{ry:PI/2});return t=>E.rodando(c,t)},[4,4.5,15],[0,3,-2],{raio:16,z:4,x:-1}),
ruanoite:v('noite',s=>{E.rua(s,{sem:4,acesa:1})},[-4,3.5,14],[1,3.5,-3],{raio:16,z:4}),
parque:v('tarde',s=>{E.parque(s);E.folhas(s)},[2,3.6,12],[0,3,0],{raio:14}),
cozinha:v('dentro',s=>{E.cozinha(s);E.mesa(s,1.5,-.5,{toalha:'xadrez|#fff6ea|#e0483e'});E.prato(s,1.5,2.22,-.3)},[-.5,4.6,12.5],[.2,2.8,-2],{x:-2.4}),
quarto:v('dentronoite',s=>{E.quarto(s,{noite:1,parede:'papel|#7f8fd8|#7383cc'});E.cama(s,-3.2,-1.5);E.estante(s,.2,-5);E.tapete(s,2.2,1);const l=E.lustre(s,1.5,8.2,0);return t=>E.balancaFio(l,t)},[1.5,4.8,13],[-.4,2.8,-1],{x:2.2,z:1}),
escola:v('manha',s=>{E.chao(s);E.escola(s)},[5,4,17],[0,4.5,-6],{raio:18,z:3}),
mercado:v('dentro',s=>{E.mercado(s)},[0,4.4,13],[0,3.4,-2]),
cidade:v('noite',s=>{E.cidade(s)},[0,17,24],[0,8,-16],{raio:30,sem:1}),
chuva:v('chuva',s=>{E.rua(s,{sem:3});E.chuva(s);const g=E.guardachuva(s);g.position.set(-1,4.9,4)},[1,3.5,14],[-.6,3,0],{raio:14,z:4,x:-1.0}),
objetos:v('dentro',s=>{E.quarto(s);const c=E.calendario(s,2019);c.position.set(-3,0,2);const p=E.passaro(s);p.position.set(-1.2,0,2.6);const n=E.ninho(s);n.position.set(.3,0,2.6);const k=E.celular(s,{des:(g,w,h)=>{g.fillStyle='#4fae5a';g.fillRect(0,0,w,h)}});k.position.set(1.8,1.2,2.4);const q=E.pote(s);q.position.set(3.6,0,1.6);const m=E.mao(s);m.position.set(-4.4,4.5,1);E.cadeira(s,4.4,-1.5);E.sofa(s,-3,-3);E.geladeira},[0,4,12],[0,2.4,0],{sem:1})};
