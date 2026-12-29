// SOMBRAS VIVAS (30/12, "A corrida das sombras"): sombra que se solta do dono, levanta como recorte, corre, senta e estica até o sol.
// Também: torre do relógio da prefeitura com escada em caracol (112 degraus), patinete e sombra de poste.
import {T,S,C,PI,lerp,clamp,mat,luzm,bloco,cil,bola,tubo,grupo,texto} from './nucleo.js';
import {boneco} from './bonecos.js';
import * as L from './lugares.js';
const SOMBRA=new T.MeshBasicMaterial({color:'#1b1430',transparent:true,opacity:.9,depthWrite:true,side:T.DoubleSide});
const OLHO=new T.MeshBasicMaterial({color:'#fff6d8',toneMapped:false});
// tira a sombra de verdade (dono "sem sombra") ou devolve
export const semSombra=(q,sem=1)=>q.raiz.traverse(o=>{if(o.isMesh)o.castShadow=!sem});
// sombra viva de um boneco. poe(t,{x,y,z,ry, deita:0 em pé..1 no chão, perfil:1 de lado, pose, estica, larg, olhos})
export function sombraViva(s,o,{achata=.05,cor=null,op=.9}={}){
 const g=grupo(s),piv=grupo(g),q=boneco(piv,o),M=cor?new T.MeshBasicMaterial({color:cor,transparent:true,opacity:op,side:T.DoubleSide}):SOMBRA;
 q.raiz.traverse(m=>{if(m.isMesh){m.material=M;m.castShadow=false;m.receiveShadow=false}});
 piv.scale.z=achata;
 // olhos: ficam na frente do recorte (o achatamento é compensado)
 const ol=grupo(q.cabeca);const E=[-.3,.3].map(x=>bola(ol,OLHO,.15,x,.12,.95+.14/achata,1,1.25,.3));E.forEach(e=>e.castShadow=e.receiveShadow=false);
 g.userData={q,piv,ol,poe(t,p={}){const k=p.deita??0;piv.rotation.x=-PI/2*k;piv.scale.y=p.estica||1;piv.scale.x=p.larg||1;g.position.set(p.x||0,(p.y||0)+.03*k,p.z||0);g.rotation.y=p.ry||0;
  q.poe(t,{x:0,z:0,y:0,ry:p.perfil?PI/2*(p.perfil):0,pose:p.pose||'idle',cara:'neutro',up:p.up||0,sq:p.sq||0,incl:p.incl||0,lado:p.lado||0});
  const pisca=(t*.9+(p.fase||0))%3.1<.12;ol.visible=p.olhos!==0&&!p.perfil;ol.scale.y=pisca?.15:1;if(p.olha)ol.position.set(p.olha[0]*.18,p.olha[1]*.12,0);else ol.position.set(0,0,0)}};
 return g}
// sombra deitada presa ao pé do dono: direção (dx,dz) e comprimento
export function sombraNoChao(g,t,dono,{dx=0,dz=1,estica=1,pose='idle',ry=null}={}){const r=dono.raiz.position;g.userData.poe(t,{x:r.x,z:r.z,ry:ry??Math.atan2(dx,dz)+PI,deita:1,estica,pose})}
// TORRE DO RELÓGIO (lugar novo): cilindro de tijolo, relógio nos 4 lados, varanda no topo, escada em caracol por fora
export function torreRelogio(p,{x=0,z=0,H=22.4,r=2.6,noite=0,n=112,voltas=4}={}){
 const g=grupo(p,x,0,z),tij=mat('#fff',{t:'tijolo|#c98a6a|#dca07a',rx:6,ry:12,roughness:.9}),pe=mat('#e8dcc0'),fe=mat('#3a3440',{metalness:.5,roughness:.45});
 cil(g,tij,r,r*1.08,H+.6,0,0,0,28);cil(g,pe,r*1.25,r*1.25,.5,0,0,0,28);
 for(let i=0;i<5;i++)cil(g,pe,r*1.04,r*1.04,.16,0,3.5+i*4,0,28);
 // varanda
 const vy=H+.6;cil(g,pe,r+2.1,r+2.1,.45,0,vy,0,32);for(let i=0;i<28;i++){const a=i/28*PI*2;cil(g,fe,.06,.06,1.25,C(a)*(r+1.9),vy+.45,S(a)*(r+1.9),6)}
 const an=new T.Mesh(new T.TorusGeometry(r+1.9,.07,6,64),fe);an.rotation.x=PI/2;an.position.y=vy+1.7;g.add(an);
 // cabine do relógio e telhado
 bloco(g,tij,4.4,4.2,4.4,0,vy+.45,0,.12);bloco(g,pe,4.8,.4,4.8,0,vy+4.6,0,.08);
 const te=new T.Mesh(new T.ConeGeometry(3.6,4.6,4),mat('#5a7f78',{roughness:.6}));te.position.y=vy+7.2;te.rotation.y=PI/4;te.castShadow=true;g.add(te);
 bola(g,luzm('#ffd25a',1.2),.35,0,vy+9.7,0);
 const R=[];for(let i=0;i<4;i++){const a=i*PI/2,rl=L.relogio(g,S(a)*2.25,vy+2.55,C(a)*2.25,1.35);rl.rotation.y=a;R.push(rl)}
 g.userData.hora=(h,m=0)=>R.forEach(rl=>rl.userData.hora(h,m));
 // escada: n degraus, helicoidal, sobe até a varanda
 const dg=mat('#fff',{t:'tabua|#a8743f|#8a5a30',roughness:.85}),rs=r+1.05,ang=i=>i/n*voltas*PI*2+PI/2,hy=i=>(i+1)*vy/n;
 for(let i=0;i<n;i++){const a=ang(i),d=bloco(g,dg,1.7,.18,.78,C(a)*rs,hy(i)-.18,S(a)*rs,.03);d.rotation.y=-a;if(i%3==0)cil(g,fe,.05,.05,1.2,C(a)*(rs+.8),hy(i),S(a)*(rs+.8),6)}
 const pts=[];for(let i=0;i<=n;i+=2){const a=ang(i);pts.push([C(a)*(rs+.8),hy(i)+1.15,S(a)*(rs+.8)])}tubo(g,fe,pts,.06,n*2);
 // degrau(i): posição no mundo (local da torre) e direção de subida
 g.userData.degrau=(i)=>{const a=ang(i),k=clamp(i,0,n-1);return{x:x+C(ang(k))*rs,y:hy(k),z:z+S(ang(k))*rs,ry:-a+PI}};
 g.userData.topo=vy+.45;g.userData.n=n;g.userData.r=r;return g}
// PATINETE (item novo): a sombra do prefeito vai de patinete
export function patinete(p,{cor='#e04a5a',s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat(cor,{metalness:.3,roughness:.4}),pr=mat('#2a2630');
 bloco(g,m,2.6,.14,.6,0,.32,0,.05);for(const x of[-1.15,1.15]){const r=cil(g,pr,.3,.3,.22,x,.3-.11,0,18);r.rotation.x=PI/2;r.position.y=.3}
 const h=cil(g,m,.07,.07,2.6,1.15,.4,0,10);h.rotation.z=-.12;bloco(g,pr,.12,.12,1.3,1.32,2.9,0,.04);return g}
// SOMBRA DE POSTE (criatura): recorte escuro de poste com olhos, que anda pulando
export function sombraPoste(p,{h=6.4}={}){const g=grupo(p),piv=grupo(g);bloco(piv,SOMBRA,.36,h,.04,0,0,0,.02);bloco(piv,SOMBRA,1.5,.22,.04,.6,h-.2,0,.02);bloco(piv,SOMBRA,.7,.5,.04,1.3,h-.6,0,.02);
 const ol=grupo(piv,0,h-1.4,.06);[-.13,.13].forEach(x=>bola(ol,OLHO,.1,x,0,0,1,1.3,.3));
 g.userData={piv,poe(t,{x=0,y=0,z=0,ry=0,deita=0,pulo=0}={}){g.position.set(x,y+pulo*Math.abs(S(t*6)),z);g.rotation.y=ry;piv.rotation.x=-PI/2*deita;piv.rotation.z=pulo?.08*S(t*6):0;ol.scale.y=(t*.8)%2.7<.1?.15:1}};return g}
// FAIXA DE SOMBRA: a sombra do Pipo esticada de braços pra cima, deitada no chão, seguindo o terreno (alt). poe(k) = quanto já esticou (0..1)
export function faixaSombra(s,{x0=0,z0=0,x1=0,z1=-100,larg=1.6,alt=null,cor='#1b1430',op=.88,y0=.06,n=160}={}){
 // três tiras (corpo+cabeça e os dois braços), cada uma com n fatias: acompanha o terreno sem atravessar o morro
 const corpo=v=>v<.1?lerp(.42,.64,v/.1):v<.44?.64:v<.5?lerp(.64,.3,(v-.44)/.06):v<.53?.3:v<.66?.46*Math.sqrt(Math.max(0,1-((v-.595)/.068)**2))+.02:0;
 const braco=(v,fim)=>v<.42||v>fim?0:v>fim-.04?lerp(.16,.07,(v-fim+.04)/.04):.16;
 const T3=[[0,.68,corpo],[-.86,1.0,v=>braco(v,1.0)],[.86,.93,v=>braco(v,.93)]];
 const pos=new Float32Array(T3.length*(n+1)*2*3),idx=[];let k=0;T3.forEach((_,j)=>{const o=j*(n+1)*2;for(let i=0;i<n;i++){const a=o+i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2)}});
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.BufferAttribute(pos,3));geo.setIndex(idx);
 const m=new T.Mesh(geo,new T.MeshBasicMaterial({color:cor,transparent:true,opacity:op,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,side:T.DoubleSide}));m.frustumCulled=false;m.renderOrder=2;s.add(m);
 const dx=x1-x0,dz=z1-z0,Lg=Math.hypot(dx,dz),ux=dx/Lg,uz=dz/Lg,px=-uz,pz=ux;
 const pt=(w,u)=>{const x=x0+ux*u+px*w,z=z0+uz*u+pz*w;return[x,Math.max(0,alt?alt(x,z):0)+y0,z]};
 m.userData.poe=(kk)=>{const Lt=Math.max(.01,kk)*Lg;let q=0;T3.forEach(([cx,fim,wf])=>{for(let i=0;i<=n;i++){const v=i/n*fim,w=wf(v)*larg;for(const sg of[-1,1]){const P=pt(cx*larg+sg*w,v*Lt);pos[q++]=P[0];pos[q++]=P[1];pos[q++]=P[2]}}});geo.attributes.position.needsUpdate=true;m.visible=kk>0};
 m.userData.ponta=(kk)=>{const u=kk*Lg,w=-.86*larg;return[x0+ux*u+px*w,z0+uz*u+pz*w]};m.userData.poe(1);return m}
// BICICLETA (item)
export function bicicleta(p,{cor='#3fa9ff'}={}){const g=grupo(p),m=mat(cor,{metalness:.3,roughness:.4}),pr=mat('#2a2630');for(const x of[-1.25,1.25]){const r=new T.Mesh(new T.TorusGeometry(.75,.09,8,28),pr);r.position.set(x,.8,0);g.add(r);r.castShadow=true}
 tubo(g,m,[[-1.25,.8,0],[-.3,1.9,0],[.9,1.95,0],[1.25,.8,0]],.08,20);tubo(g,m,[[-.3,1.9,0],[.1,.85,0],[-1.25,.8,0]],.08,12);tubo(g,m,[[.9,1.95,0],[1.0,2.7,0]],.07,6);bloco(g,pr,.16,.1,1.3,1.0,2.7,0,.04);bloco(g,pr,.7,.16,.35,-.35,2.0,0,.06);return g}
// CARRINHO DE SORVETE
export function carrinhoSorvete(p){const g=grupo(p);bloco(g,mat('#fff'),2.6,1.6,1.5,0,.6,0,.12);bloco(g,mat('#ff8ab0'),2.7,.3,1.6,0,2.2,0,.06);for(let i=0;i<4;i++)bola(g,mat(['#ffd0e0','#b88a5a','#fff6d0','#9ad8a0'][i]),.24,-.9+i*.6,2.6,0);for(const x of[-.9,.9]){const r=cil(g,mat('#2a2630'),.32,.32,.2,x,.32,.8,16);r.rotation.x=PI/2}
 cil(g,mat('#c9c4b8'),.05,.05,3.4,1.0,2.2,0,6);const gu=new T.Mesh(new T.ConeGeometry(2,1,10),mat('#ff6a7a'));gu.position.set(1.0,5.6,0);gu.castShadow=true;g.add(gu);return g}
// olhos num poste (o poste que ficou sem sombra)
export function olhosPoste(po){const g=grupo(po,1.4,6.25,.36);const E=[-.13,.13].map(x=>{const b=bola(g,mat('#fffdf4'),.13,x,0,0,1,1.15,.5);bola(b,mat('#1b1626'),.07,0,-.01,.12,1,1,.4);return b});return t=>{const p=(t*.7)%3.4<.09;g.scale.y=p?.2:1}}
