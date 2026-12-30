// GOTA (31/12, "A chuva pra cima", parte 2): gota gigante que nasce do chão da nuvem (barriga -> bico -> gota) com gente dentro,
// fiozinho de chiclete que segura a gota, saco de cartas + carta, mar lá embaixo com espuma (lugar: beira da nuvem sobre o mar),
// estouro de gota (respingo) e o cheiro de café (vapor marrom).
import {T,S,C,PI,lerp,clamp,io,out,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto} from './nucleo.js';
import * as E from './cenarios.js';import * as L from './lugares.js';
const rn=(i,k)=>{const x=S(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)};
// GOTA GIGANTE: origem no ponto mais alto (onde ela gruda na nuvem). poe(k) 0 = chão reto, .33 barriga, .66 bico, 1 gota redonda pendurada
export function gotaGigante(p,{r=5,cor='#bfe4ff'}={}){const g=grupo(p),m=new T.MeshPhysicalMaterial({color:cor,roughness:.05,metalness:0,transparent:true,opacity:.38,depthWrite:false,side:T.DoubleSide,clearcoat:1,emissive:'#9fd0ff',emissiveIntensity:.08});
 const N=44,par=k=>{const q1=clamp(k/.33),q2=clamp((k-.33)/.33),q3=clamp((k-.66)/.34);const n=k<.33?r*1.25:k<.66?lerp(r*1.25,r*.35,q2):lerp(r*.35,r*.07,q3),H=k<.33?r*1.3*q1:k<.66?lerp(r*1.3,r*2.8,q2):lerp(r*2.8,r*2.7,q3),Rb=k<.33?r*.15*q1:k<.66?lerp(r*.15,r*.75,q2):lerp(r*.75,r*1.0,q3);return[n,H,Rb]};
 const geo=k=>{const[n,H,Rb]=par(k),P=[];for(let i=0;i<=N;i++){const u=i/N;P.push(new T.Vector2(Math.max(.005,n*(1-u)+Rb*S(PI*Math.pow(u,.75))),-H*(1-C(PI*u))/2))}return new T.LatheGeometry(P,40)};
 const me=new T.Mesh(geo(1),m);me.renderOrder=5;g.add(me);const br=bola(g,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.55}),r*.12,-r*.5,-r*1.6,r*.8,1,1.6,.4);
 let kk=-1;g.userData.poe=(k,t=0)=>{k=clamp(k,0,1);if(Math.abs(k-kk)>.004){me.geometry.dispose();me.geometry=geo(k);kk=k}br.visible=k>.7;me.scale.set(1+.02*S(t*3),1+.03*S(t*2.2),1+.02*C(t*3))};
 g.userData.centro=k=>-par(k??1)[1]*.62;return g}
// FIOZINHO de chiclete entre a gota e a nuvem: poe(a,b,esp 0..1,treme)
export function fio(s,{cor='#e8f6ff'}={}){const m=new T.MeshStandardMaterial({color:cor,roughness:.3,transparent:true,opacity:.8});let me=null;const g=grupo(s);
 g.userData.poe=(a,b,esp=1,tr=0,t=0)=>{if(me){g.remove(me);me.geometry.dispose()}const n=12,P=[...Array(n+1)].map((_,i)=>{const u=i/n,w=tr*.4*S(u*PI)*S(t*40+u*6);return new T.Vector3(lerp(a[0],b[0],u)+w,lerp(a[1],b[1],u),lerp(a[2],b[2],u)+w*.6)});
  me=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),24,.04+.07*esp,6),m);g.add(me)};return g}
// CARTA (envelope com selo)
export function carta(p,{s=1,cor='#fff6e2'}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat(cor,{roughness:.8}),.9,.6,.04,0,0,0,.01);
 const ab=new T.Mesh(new T.ConeGeometry(.52,.32,3),mat('#efe2c4',{roughness:.8}));ab.rotation.set(0,0,PI);ab.scale.z=.05;ab.position.set(0,.43,.03);g.add(ab);bloco(g,mat('#e0483e'),.16,.18,.05,.3,.33,.03,.01);return g}
// SACO DE CARTAS de carteiro (no ombro ou no chão)
export function sacoCartas(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const lo=mat('#9a7a4a',{roughness:.95});bola(g,lo,.8,0,.75,0,1,1.05,.75);cil(g,mat('#6a4a2a'),.55,.62,.25,0,1.55,0,14);
 for(let i=0;i<7;i++){const c=carta(g,{s:.9,cor:['#fff6e2','#e8f2ff','#ffe8ee'][i%3]});c.position.set(-.4+i*.13,1.75+.12*(i%2),-.1+.04*i);c.rotation.set(-.2,0,-.5+i*.17)}
 tubo(g,mat('#5a3a22'),[[-.6,1.2,0],[0,2.6,-.1],[.6,1.2,0]],.05,10);texto(g,'CARTAS',{h:.22,cor:'#fff2d0',borda:null,y:.8,z:.62});return g}
// CARTAS VOANDO (enxame): saem de um ponto e se espalham
export function cartasVoando(s,{n=30,x=0,y=2,z=0}={}){return E.enxame(s,new T.BoxGeometry(.6,.4,.03),mat('#fff6e2',{roughness:.8}),n,(i,t,o)=>{const u=Math.max(0,t-rn(i,1)*.6);o.x=x+(rn(i,2)-.5)*u*5;o.y=y+u*(1.5+rn(i,3)*2)-.6*u*u;o.z=z+(rn(i,4)-.5)*u*4;o.rx=t*3*rn(i,5);o.ry=t*2+i;o.rz=t*rn(i,6)*4;o.s=t<rn(i,1)*.6?.001:1})}
// MAR LÁ EMBAIXO, visto da beira da nuvem: plano enorme, espuma andando, um navio e a praia com a cidade
export function marLonge(s,{y=-70,z=-120,praia=1}={}){const g=grupo(s);const ge=new T.PlaneGeometry(900,600,60,40);ge.rotateX(-PI/2);const m=new T.Mesh(ge,mat('#2f8fc8',{roughness:.2,metalness:.2}));m.position.set(0,y,z);m.receiveShadow=true;g.add(m);
 const a=ge.attributes.position,b=a.array.slice();s.ticks.push(t=>{for(let i=0;i<a.count;i++)a.setY(i,1.2*S(b[i*3]*.04+t*1.2)+.9*S(b[i*3+2]*.05+t*.9));a.needsUpdate=true});
 E.enxame(g,new T.BoxGeometry(26,.3,5),new T.MeshBasicMaterial({color:'#ffffff'}),500,(i,t,o)=>{const u=(t*.05+rn(i,1))%1;o.x=(rn(i,2)-.5)*500+3*t;o.z=z+(rn(i,3)-.5)*500;o.y=y+3.4;o.sx=.4+1.6*S(u*PI);o.s=1;o.ry=rn(i,4)});
 const nv=L.navio(g,1.4);nv.position.set(40,y+.5,z+60);nv.rotation.y=.6;s.ticks.push(t=>{nv.position.x=40+2*t;nv.rotation.z=.04*S(t)});
 if(praia){const ar=plano(g,mat('#f2d8a0',{roughness:1}),900,60,0,y+.6,z+300);ar.rotation.x=-PI/2;for(let i=0;i<40;i++){E.casa(g,-200+i*10+4*rn(i,1),z+320+8*rn(i,2),{cor:['#f0cc7a','#9ac4d4','#e8a27a','#c9a2d8'][i%4],s:1.4}).position.y=y+.6}}
 return g}
// RESPINGO da gota gigante estourando (no chão): u 0..1
export function estouro(s,{x=0,z=0,r=10,n=220}={}){const an=new T.Mesh(new T.TorusGeometry(1,.12,8,48),new T.MeshPhysicalMaterial({color:'#bfe4ff',transparent:true,opacity:.6,roughness:.05}));an.rotation.x=PI/2;an.position.set(x,.3,z);s.add(an);
 const go=E.enxame(s,new T.SphereGeometry(.22,8,6),new T.MeshPhysicalMaterial({color:'#cfeaff',transparent:true,opacity:.75,roughness:.05}),n,(i,t,o)=>{const u=s.__u??0,a=i*2.399,v=r*(.4+.8*rn(i,1));o.x=x+C(a)*v*u;o.z=z+S(a)*v*u;o.y=.2+(6+8*rn(i,2))*u-14*u*u;o.s=u>0&&o.y>0?1+rn(i,3):.001});
 const g={poe(u){s.__u=u;an.scale.setScalar(.5+r*u);an.material.opacity=u>0&&u<1?.6*(1-u):0;an.visible=u>0}};return g}
// CHEIRO DE CAFÉ: fumacinhas marrons subindo de vários pontos (x,z lista)
export function cheiroCafe(s,pts,{h=4}={}){return E.enxame(s,new T.SphereGeometry(.35,8,6),new T.MeshBasicMaterial({color:'#c8a080',transparent:true,opacity:.35,depthWrite:false}),pts.length*6,(i,t,o)=>{const p=pts[Math.floor(i/6)],u=(t*.45+(i%6)/6)%1;o.x=p[0]+.6*S(u*6+i);o.z=p[1]+.4*C(u*5+i);o.y=.3+u*h;o.s=.4+1.4*u})}
// CACHORRO DE BICICLETA (cachorro sentado no selim, pedalando com as patas da frente)
export function bikeCao(p,H,SB){const g=grupo(p),b=SB.bicicleta(g,{cor:'#ff8a2b'});b.rotation.y=PI/2;const c=H.cachorro(g,{s:.8});c.position.set(0,1.45,-.35);c.rotation.x=-.3;g.userData.poe=t=>{c.userData.poe(t,{corre:1});g.rotation.z=.04*S(t*6)};return g}
