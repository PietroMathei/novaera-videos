import {T,S,C,PI,cena,mat,bloco,bola,grupo,lampadaLuz} from './nucleo.js';
import {boneco as B,ELENCO} from './bonecos.js';import * as E from './cenarios.js';import * as L from './lugares.js';import * as N from './noite.js';
const cam=(c,q)=>{c.faz(0,0,{p:[0,3.0,13.2],a:[0,3.7,0],f:35},undefined,{mao:0,abre:.1,foco:[0,3,6]});c.cine=1};
export default{
 a(){const s=cena('tarde',{raio:14,extra:{topo:'#3f7fe0',hor:'#ffc46a',sat:1.32,nd:[60,220],si:3.4}});L.campoVila(s,{rio:0});const q=B(s,ELENCO.pipo);E.confete(s,0,{y:4,z:3,n:260,f:13});return{s,f:(t,c)=>{q.poe(t,{x:0,z:5.4,pose:'cima',cara:'rindo',up:.15});cam(c)}}},
 b(){const s=cena('breu',{raio:14,nuvens:false,extra:{estrelas:.001,ai:.85,si:.8,topo:'#03061a',hor:'#15225c',nev:'#0c1440',nd:[30,120],sat:1.05}});L.campoVila(s,{noite:1,rio:0});N.luzes(s)(0);const q=B(s,ELENCO.pipo),m=N.mariposa(s,{s:1.55}),nv=mat('#eef6ff',{roughness:.9});
  for(let i=0;i<7;i++)bola(q.cabeca,nv,.24+.08*S(i*3),-.8+i*.27,1.72-.04*Math.abs(i-3),.35+.25*C(i*2),1.2,.45,1);for(const a of[-1,1])bola(q.tronco,nv,.32,a*1.05,1.5,.05,1.2,.4,1);
  for(let i=0;i<26;i++)bola(s,nv,1.3+.5*S(i*3),-14+i*1.15,-.55,4+2.4*S(i*5),1.6,.6,1.2);E.neve(s,{n:260,w:20,h:12,d:12});lampadaLuz(s,'#9fb8ff',34,18,-3.4,4.6,10);lampadaLuz(s,'#a9b8ff',60,40,0,9,2);
  return{s,f:(t,c)=>{q.poe(t,{x:0,z:5.4,pose:'frio',cara:'medo',olha:[0,-.5]});m.position.set(0,9.1,-4);m.rotation.set(.85,0,0);m.userData.poe(1.1,{vel:1,amp:.1,base:.16,boca:.8,cab:[0,-.1]});cam(c)}}}};
