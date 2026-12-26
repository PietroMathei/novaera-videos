// PANORAMA (27/12): cidade de verdade com PROFUNDIDADE. Pedido do Pietro: "morro tem que parecer morrão, com a cidade lá embaixo no fundo".
// vale(s)      = cidade inteira vista de cima ou de um mirante: centenas de casas, avenida, rio, carros, árvores, encostas com casas, 3 filas de montanhas.
// encosta(s)   = o que fica atrás da praça: avenida de casas, morro cheio de casinhas e montanhas ao longe.
// s.alt(x,z)   = altura do terreno (para pousar gente, casa, árvore)
import {T,S,C,PI,lerp,clamp,mat,luzm,bloco,cil,bola,grupo,sorteio} from './nucleo.js';
import * as E from './cenarios.js';import * as L from './lugares.js';
const suave=(a,b,x)=>{const u=clamp((x-a)/(b-a));return u*u*(3-2*u)};
const PAR=['#f2d9a8','#e8a27a','#f4ece0','#9ac4b4','#e6b8c0','#d9c07a','#a9c4e0','#f0c89a','#c9b4dc'],TEL=['#b85a44','#c9694c','#a84a3c','#d07a50','#8a4a42','#5a7a94'],VER=['#5aa04a','#6bb04a','#4a8f4a','#7fb850','#3f8050'];
// malha repetida parada (barata): L = [{x,y,z,sx,sy,sz,ry,cor}]
export function muitos(p,geo,m,L,sombra=1){const I=new T.InstancedMesh(geo,m,L.length),o=new T.Object3D(),c=new T.Color();L.forEach((q,i)=>{o.position.set(q.x,q.y,q.z);o.rotation.set(q.rx||0,q.ry||0,0);o.scale.set(q.sx??1,q.sy??1,q.sz??1);o.updateMatrix();I.setMatrixAt(i,o.matrix);I.setColorAt(i,c.set(q.cor||'#fff'))});I.castShadow=!!sombra;I.receiveShadow=true;I.frustumCulled=false;p.add(I);return I}
const branco=(o={})=>new T.MeshStandardMaterial({color:'#fff',roughness:.85,...o});
// casinhas: corpo, telhado de duas águas, janelas e porta
export function casinhas(p,Q,{noite=0}={}){const cx=new T.BoxGeometry(1,1,1);cx.translate(0,.5,0);
 const sh=new T.Shape();sh.moveTo(-.58,0);sh.lineTo(.58,0);sh.lineTo(0,.5);sh.closePath();const tg=new T.ExtrudeGeometry(sh,{depth:1.16,bevelEnabled:false});tg.translate(0,0,-.58);
 const jan=[],por=[],ch=[];Q.forEach((q,i)=>{const c=C(q.ry),s=S(q.ry),pt=(a,y,b)=>({x:q.x+a*c+b*s,y:q.y+y,z:q.z-a*s+b*c,ry:q.ry});const f=q.d/2+.03;
  for(const a of[-.27,.27])for(let y=.42*Math.min(q.h,4);y<q.h-.8;y+=2.4)jan.push({...pt(a*q.w,y,f),sx:q.w*.2,sy:1.1,sz:.1,cor:noite&&(i*7+Math.round(a*9))%3?'#ffd27a':'#4a6a8a'});por.push({...pt(0,0,f),sx:q.w*.17,sy:1.9,sz:.1,cor:'#7a4a30'});if(i%3==0)ch.push({...pt(q.w*.25,q.h+.6,0),sx:.6,sy:1.5,sz:.6,cor:'#9a5a48'})});
 muitos(p,cx,branco(),Q.map(q=>({x:q.x,y:q.y-2,z:q.z,ry:q.ry,sx:q.w,sy:q.h+2,sz:q.d,cor:q.cor})));muitos(p,tg,branco(),Q.map(q=>({x:q.x,y:q.y+q.h,z:q.z,ry:q.ry,sx:q.w,sy:q.w*.72,sz:q.d,cor:q.tel})));
 muitos(p,cx,noite?new T.MeshBasicMaterial({color:'#fff'}):branco({roughness:.3}),jan,0);muitos(p,cx,branco(),por,0);muitos(p,cx,branco(),ch)}
export function arvoredo(p,Q){const g=new T.IcosahedronGeometry(1,2),t=new T.CylinderGeometry(.16,.22,1,7),c=new T.ConeGeometry(1,1,9);const R=Q.filter((_,i)=>i%3),N=Q.filter((_,i)=>i%3==0);
 muitos(p,t,branco(),Q.map(q=>({x:q.x,y:q.y+.8*q.s,z:q.z,sx:q.s,sy:2*q.s,sz:q.s,cor:'#7a5236'})));muitos(p,g,branco(),R.map(q=>({x:q.x,y:q.y+2.5*q.s,z:q.z,sx:1.35*q.s,sy:1.45*q.s,sz:1.35*q.s,cor:q.cor})));
 for(const k of[0,1])muitos(p,c,branco(),N.map(q=>({x:q.x,y:q.y+(2.1+1.3*k)*q.s,z:q.z,sx:(1.3-.35*k)*q.s,sy:2.2*q.s,sz:(1.3-.35*k)*q.s,cor:k?'#4f9a56':'#3f8050'})))}
// montanhas em 3 filas, cada vez mais azuladas, com neve no topo
export function montanhas(p,{z=-190,n=11,base=0,cores=['#7a8f72','#8f9fb4','#b4bfd8'],alt=[46,74,104],larg=380,sem=5}={}){const r=sorteio(sem),geo=new T.ConeGeometry(1,1,7,5);const a=geo.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i);if(y>-.49&&y<.49){const k=1+.22*S(a.getX(i)*31+y*17)+.12*C(a.getZ(i)*23);a.setX(i,a.getX(i)*k);a.setZ(i,a.getZ(i)*k)}}geo.computeVertexNormals();const ng=new T.ConeGeometry(.27,.27,7);
 for(let f=0;f<3;f++){const Q=[...Array(n)].map((_,i)=>{const h=alt[f]*r.entre(.7,1.25),w=h*r.entre(.75,1.1);return{x:(i/(n-1)-.5)*larg*(1+f*.35)+r.entre(-9,9),y:base+h/2-6,z:z-f*70+r.entre(-12,12),sx:w,sy:h,sz:w*.8,ry:r()*6,cor:cores[f]}});muitos(p,geo,branco({flatShading:true,roughness:1}),Q,0);
  if(f)muitos(p,ng,branco({flatShading:true}),Q.map(q=>({...q,y:q.y+q.sy*.372,sx:q.sx*1.02,sz:q.sz*1.02,sy:q.sy,cor:'#f4f6ff'})),0)}}
const terreno=(p,h,{w=460,d=420,x=0,z=-110,seg=130,cor=['#8fc862','#6fae52','#a9c878'],cinza=null}={})=>{const g=new T.PlaneGeometry(w,d,seg,seg);g.rotateX(-PI/2);g.translate(x,0,z);const a=g.attributes.position,K=new Float32Array(a.count*3),c=new T.Color(),c2=new T.Color();for(let i=0;i<a.count;i++){const X=a.getX(i),Z=a.getZ(i),y=h(X,Z);a.setY(i,y);const k=.5+.5*S(X*.13+C(Z*.09)*2);c.set(cor[0]).lerp(c2.set(cor[1]),k).lerp(c2.set(cor[2]),clamp(y/40)*.5);K[i*3]=c.r;K[i*3+1]=c.g;K[i*3+2]=c.b}g.setAttribute('color',new T.BufferAttribute(K,3));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:1}));m.receiveShadow=true;p.add(m);return m};
const carros=(s,n,fx)=>{const g=new T.BoxGeometry(1,1,1);const cor=['#e0423a','#3f8fd0','#ffd23a','#f4f1ea','#5aa866'];E.enxame(s,g,branco({roughness:.4}),n,(i,t,o)=>{fx(i,t,o);o.sx=1.7;o.sy=.9;o.sz=3.2;o.y+=.6;o.cor=cor[i%5]});E.enxame(s,g,branco({roughness:.3}),n,(i,t,o)=>{fx(i,t,o);o.sx=1.4;o.sy=.7;o.sz=1.7;o.y+=1.35;o.cor='#a9d4ea'})};
export const nuvensAltas=(s,{y=64,z=-150,n=7,esc=6,cor='#eef3f8',larg=230}={})=>{for(let i=0;i<n;i++){const b=L.nuvem(s,{s:esc*(.7+.5*Math.abs(S(i*4))),cor}),x0=(i/(n-1)-.5)*larg,y0=y+13*S(i*2.7);s.ticks.push(t=>b.position.set(x0+t*1.1,y0,z-20*(i%3)))}};
// CIDADE NO VALE. centro da cidade em (0,0,-60). mirante=1 cria um morro alto em primeiro plano (topo em x0,z0, altura s.topo) para gente olhar lá de cima
export function vale(s,{noite=0,mirante=0,alto=46,sem=2}={}){const r=sorteio(sem);
 const h=(x,z)=>{const dx=x*.92,dz=(z+60)*.8,d=Math.hypot(dx,dz);let y=34*suave(58,150,d)*(1+.25*S(x*.05)+.2*C(z*.06))+.0;if(mirante){const m=Math.hypot(x*.8,(z-6)*1.0);y=Math.max(y,0)*(z>-14?.2:1);y+=alto*(1-suave(4,26,m))}return y};s.alt=h;s.topo=mirante?h(0,0):0;
 terreno(s,h,noite?{cor:['#35604e','#2b5044','#3f6a5a']}:{});
 const rua=mat(noite?'#3c4258':'#8a8d96',{roughness:.95}),fx=mat(noite?'#cfc48a':'#fff4c8');bloco(s,rua,6,.12,150,0,0,-62,.02);for(let i=0;i<22;i++)bloco(s,fx,.3,.05,2.6,0,.12,-126+i*6,.01);for(let k=0;k<6;k++)bloco(s,rua,104,.1,3.6,0,0,-20-k*19,.02);
 const Q=[],A=[];for(let k=0;k<13;k++)for(let i=-13;i<=13;i++){const z=-11.5-k*9.4+r.entre(-.5,.5),x=i*7.6+(i<0?-1.5:i>0?1.5:0);if(!i||Math.hypot(x*.92,(z+60)*.8)>66)continue;if(Math.abs(x)<15&&z<-48&&z>-82)continue;const w=r.entre(4.2,5.6);if(r()<.86)Q.push({x,z,y:h(x,z),w,d:r.entre(4.2,5.4),h:r.entre(2.8,r()<.18?8:4.6),ry:[0,0,PI/2,-PI/2][Math.floor(r()*4)],cor:r.de(PAR),tel:r.de(TEL)});else A.push({x,z,y:h(x,z),s:r.entre(1,1.6),cor:r.de(VER)})}
 for(let i=0;i<150;i++){const a=r()*PI*2,d=r.entre(66,118),x=C(a)*d/.92,z=-60+S(a)*d/.8;if(mirante&&z>-14)continue;Q.push({x,z,y:h(x,z),w:r.entre(4,5.6),d:r.entre(4,5),h:r.entre(2.8,4.4),ry:Math.atan2(-x,-60-z)+r.entre(-.3,.3),cor:r.de(PAR),tel:r.de(TEL)})}
 for(let i=0;i<620;i++){const a=r()*PI*2,d=r.entre(24,150),x=C(a)*d,z=-60+S(a)*d*1.1;if(Math.abs(x)<5||(mirante&&Math.hypot(x*.8,z-6)<13))continue;A.push({x:x+3.6,z:z+4.4,y:h(x+3.6,z+4.4),s:r.entre(.8,1.7),cor:r.de(VER)})}
 casinhas(s,Q,{noite});arvoredo(s,A);const pf=L.prefeitura(s,0,-66,{noite});s.pref=pf;bloco(s,mat('#e3d4b4'),26,.16,18,0,0,-53,.05);
 // rio que corta a cidade
 const cu=new T.CatmullRomCurve3([[-150,-20],[-80,-34],[-40,-29.5],[0,-29.5],[40,-29.5],[80,-26],[150,-10]].map(([x,z])=>new T.Vector3(x,0,z))),n=80,v=[],ix=[];for(let i=0;i<=n;i++){const q=cu.getPoint(i/n),t=cu.getTangent(i/n);for(const a of[-1,1])v.push(q.x-t.z*2.6*a,.2+Math.max(0,h(q.x,q.z)),q.z+t.x*2.6*a);if(i<n){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}const rg=new T.BufferGeometry();rg.setAttribute('position',new T.Float32BufferAttribute(v,3));rg.setIndex(ix);rg.computeVertexNormals();s.add(new T.Mesh(rg,new T.MeshStandardMaterial({color:noite?'#2a5a9a':'#4fb4e8',roughness:.12,metalness:.2,side:T.DoubleSide})));bloco(s,mat('#cbb89a'),7,.5,8,0,.1,-29.5,.1);
 carros(s,14,(i,t,o)=>{const d=i%2?1:-1,u=((t*(5+i%3)+i*21)%130);o.x=d*1.6;o.z=d>0?-u:-130+u;o.y=.1;if(o.z>-8)o.s=.001});
 montanhas(s,noite?{cores:['#2c3f6a','#34487c','#42568e']}:{});
 nuvensAltas(s,noite?{cor:'#5a6ab0'}:{});for(let i=0;i<9;i++){const b=E.passaro(s,'#ffffff',.8);s.ticks.push(t=>b.position.set(-34+((t*4+i*9)%70),20+3*S(i*2+t),-26-i*5))}return s}
// ATRÁS DA PRAÇA: a prefeitura vai pra longe, no fim de uma avenida de casas; atrás dela o morro cheio de casinhas e as montanhas
export function encosta(s,{noite=0,prefZ=-44,sem=6}={}){const r=sorteio(sem);if(s.pref)s.pref.position.z=prefZ;const z0=prefZ-10,h=(x,z)=>{const k=suave(0,95,z0-z)*52+suave(24,95,Math.abs(x))*24;return k*(1+.16*S(x*.07+1)+.1*C(z*.08))-.35};s.alt=h;
 terreno(s,h,{z:-120,d:300,w:420,...(noite?{cor:['#35604e','#2b5044','#3f6a5a']}:{})});const Q=[],A=[];
 for(const a of[-1,1])for(let i=0;i<5;i++)Q.push({x:a*(12.8+.4*(i%2)),z:-15-i*6.4,y:0,w:5.8,d:5.6,h:r.entre(4.4,7.6),ry:-a*PI/2,cor:r.de(PAR),tel:r.de(TEL)});
 for(let i=0;i<210;i++){const z=z0-r.entre(4,92),x=r.entre(-74,74);Q.push({x,z,y:h(x,z),w:r.entre(4,6),d:r.entre(4,5.4),h:r.entre(3,5.6),ry:r.entre(-.35,.35),cor:r.de(PAR),tel:r.de(TEL)})}
 for(let i=0;i<300;i++){const z=z0-r.entre(2,110),x=r.entre(-95,95);A.push({x,z,y:h(x,z),s:r.entre(.9,1.9),cor:r.de(VER)})}for(const a of[-1,1])for(let i=0;i<6;i++)A.push({x:a*8.6,z:-13-i*6.4,y:0,s:.95,cor:VER[i%5]});
 casinhas(s,Q,{noite});arvoredo(s,A);montanhas(s,{z:-205,base:20,...(noite?{cores:['#2c3f6a','#34487c','#42568e']}:{})});nuvensAltas(s,{y:78,z:-170,...(noite?{cor:'#5a6ab0'}:{})});return s}
