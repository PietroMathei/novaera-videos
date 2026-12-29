// CHUVA PRA CIMA (30/12, "A chuva pra cima"): gotas que sobem da poça, igreja voadora com sino, cachorro, galinha, chinelo,
// xícara, bandeja de quarenta xícaras, corda (estica e arrebenta), dentadura, varal de pão e a CIDADE EM CIMA DA NUVEM (lugar).
import {T,S,C,PI,lerp,clamp,io,out,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto} from './nucleo.js';
import * as E from './cenarios.js';import * as L from './lugares.js';import * as F from './festa.js';
const rn=(i,k)=>{const x=S(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)};
// GOTAS PRA CIMA: saem do chão e sobem. o: {x,z,w,d,h,v,n,ini(t em que começa),dens 0..1 (quantas já sobem)}
export function gotasSobe(s,{x=0,z=0,w=26,d=18,h=22,v=9,n=500,dens=()=>1,y0=0}={}){
 return E.enxame(s,new T.BoxGeometry(.06,.55,.06),new T.MeshBasicMaterial({color:'#bfe0ff',transparent:true,opacity:.75}),n,(i,t,o)=>{
  if(rn(i,5)>dens(t)){o.s=.001;return}const vv=v*(.8+.5*rn(i,4));o.y=y0+((t*vv+rn(i,1)*h)%h);o.x=x+(rn(i,2)-.5)*w+o.y*.03;o.z=z+(rn(i,3)-.5)*d;o.s=1})}
// respingo da poça (anel que abre) — u 0..1
export function poca(p,{r=1.6}={}){const g=grupo(p);const a=new T.Mesh(new T.CircleGeometry(r,40),mat('#7fb6e6',{roughness:.05,metalness:.3}));a.rotation.x=-PI/2;a.position.y=.03;a.receiveShadow=true;g.add(a);
 const an=new T.Mesh(new T.TorusGeometry(.3,.03,6,40),new T.MeshBasicMaterial({color:'#eaf6ff',transparent:true}));an.rotation.x=PI/2;an.position.y=.06;g.add(an);
 g.userData.poe=u=>{an.scale.setScalar(.3+3*u);an.material.opacity=u>0&&u<1?1-u:0};return g}
// IGREJA (sobe inteira; o sino fica): poe(t,{sino:0..1 balanço})
export function igreja(p,{cor='#f4efe4',s=1,semSino=0}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#fff',{t:`tijolo|#e8dcc4|${cor}`,rx:3,ry:3,roughness:.85}),tl=mat('#c8523a',{roughness:.7});
 bloco(g,m,8,6,10,0,0,0,.08);const tt=new T.Mesh(new T.CylinderGeometry(0,6.4,3.6,4),tl);tt.rotation.y=PI/4;tt.scale.z=1.6;tt.position.set(0,7.8,0);tt.castShadow=true;g.add(tt);
 const to=grupo(g,0,0,5.8);bloco(to,m,3.6,11,3.6,0,0,0,.08);bloco(to,mat('#3a2e3a'),2,2.6,.2,0,7.4,1.81,.1);const pt=new T.Mesh(new T.ConeGeometry(2.7,4.2,4),tl);pt.rotation.y=PI/4;pt.position.y=13.1;pt.castShadow=true;to.add(pt);
 bloco(to,mat('#f2d27a',{metalness:.5,roughness:.3}),.2,1.6,.2,0,15.2,0,.02);bloco(to,mat('#f2d27a',{metalness:.5,roughness:.3}),1,.2,.2,0,15.9,0,.02);
 E.porta(g,0,0,5.05+3.6/2+.02,{cor:'#6a3a22',w:1.8,h:3.2});for(const x of[-2.6,2.6])bloco(g,mat('#7fb8dc',{roughness:.15}),1,2.4,.1,x,2.4,5.02,.4);
 for(const z of[-3,0,3])for(const x of[-4.02,4.02]){const j=bloco(g,mat('#8ac4e8',{roughness:.15}),.1,2.4,1,x,2.4,z,.4)}
 const si=sino(to);si.position.set(0,8.6,1.2);si.visible=!semSino;g.userData.sino=si;g.userData.torre=to;return g}
export function sino(p,{s=1}={}){const g=grupo(p),b=grupo(g);g.scale.setScalar(s);const m=mat('#d8a84a',{metalness:.75,roughness:.3});
 const pr=[[0,0],[.95,.02],[.92,.2],[.7,.55],[.62,1.1],[.5,1.5],[0,1.62]].map(([r,y])=>new T.Vector2(r,y));const sm=new T.Mesh(new T.LatheGeometry(pr,28),m);sm.position.y=-1.62;sm.castShadow=true;b.add(sm);
 bola(b,mat('#6a5a3a',{metalness:.6}),.22,0,-1.55,0);cil(b,mat('#5a4a3a'),.1,.1,.4,0,0,0,8);g.userData.poe=(t,k=1)=>{b.rotation.z=.45*k*S(t*6)};return g}
// CACHORRO caramelo
export function cachorro(p,{cor='#d8954a',s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat(cor,{roughness:.8}),cl=mat('#fff3e0',{roughness:.8}),pr=mat('#241d22');
 bloco(g,m,.9,.85,1.7,0,.6,0,.35);const pe=[];for(const[x,z]of[[-.3,.55],[.3,.55],[-.3,-.55],[.3,-.55]]){const l=grupo(g,x,.75,z);bloco(l,m,.26,.75,.26,0,-.75,0,.1);pe.push(l)}
 const c=grupo(g,0,1.35,.9);bloco(c,m,.85,.8,.85,0,-.2,0,.3);bloco(c,cl,.5,.36,.5,0,-.3,.45,.15);bola(c,pr,.1,0,-.05,.72);for(const x of[-.2,.2]){bola(c,mat('#fff'),.12,x,.12,.42);bola(c,pr,.07,x,.12,.5)}
 const or=[-1,1].map(s=>{const o=grupo(c,s*.42,.18,-.05);bloco(o,mat('#a8642a'),.18,.5,.35,0,-.45,0,.08);return o});
 const ra=grupo(g,0,1.1,-.85);bloco(ra,m,.14,.14,.7,0,0,-.3,.07);bloco(g,mat('#e0483e'),.95,.16,.16,0,1.05,.62,.06);
 g.userData={cab:c,rabo:ra,poe(t,{corre=0,late=0}={}){ra.rotation.y=.7*S(t*18);ra.rotation.x=-.5;pe.forEach((l,i)=>l.rotation.x=corre*.7*S(t*14+i*PI*(i%2?1:0)+(i>1?PI:0)));c.rotation.x=late?-.25*Math.abs(S(t*10)):.05*S(t*3);or.forEach((o,i)=>o.rotation.z=(i?-1:1)*.25*S(t*8))}};return g}
// GALINHA (bate asa)
export function galinha(p,{cor='#fff8ee',s=1}={}){const g=grupo(p);g.scale.setScalar(s);const w=mat(cor,{roughness:.8}),r=mat('#e0382f'),a=mat('#f3a52d');
 bola(g,w,.55,0,.85,0,1,.95,1.2);const c=grupo(g,0,1.35,.45);bola(c,w,.32,0,0,0);bloco(c,r,.08,.28,.3,0,.22,0,.04);const bi=new T.Mesh(new T.ConeGeometry(.1,.25,6),a);bi.rotation.x=PI/2;bi.position.set(0,-.02,.35);c.add(bi);bola(c,r,.07,0,-.18,.28);for(const x of[-.16,.16])bola(c,mat('#1d1a22'),.05,x,.08,.27);
 const as=[-1,1].map(s=>{const o=grupo(g,s*.5,1.0,0);bola(o,w,.32,s*.08,-.1,0,.4,.8,1.1);return o});bloco(g,w,.35,.4,.1,0,1.05,-.65,.05);for(const x of[-.2,.2]){cil(g,a,.04,.04,.45,x,.05,0,6)}
 g.userData={cab:c,poe(t,k=1){as.forEach((o,i)=>o.rotation.z=(i?-1:1)*(.3+.9*k*Math.abs(S(t*22))));c.rotation.x=.15*S(t*9)}};return g}
export function chinelo(p,{cor='#3fa9ff',s=1}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat('#fff6e6'),.55,.08,1.25,0,0,0,.04);bloco(g,mat(cor),.56,.08,1.25,0,.06,0,.04);
 tubo(g,mat(cor,{roughness:.5}),[[-.25,.12,-.05],[0,.38,.3],[.25,.12,-.05]],.05,12);return g}
export function xicara(p,{cor='#fff8ee',s=1,cafe=1,quente=0}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat(cor,{roughness:.25});cil(g,m,.32,.24,.5,0,.06,0,18);cil(g,mat('#fff8ee',{roughness:.3}),.48,.4,.06,0,0,0,20);
 if(cafe)cil(g,mat('#3a2014',{roughness:.15}),.29,.29,.02,0,.5,0,18);const a=new T.Mesh(new T.TorusGeometry(.13,.04,6,14,PI*1.2),m);a.position.set(.34,.3,0);a.rotation.z=-PI*.6;g.add(a);
 if(quente){const v=[0,1,2].map(i=>{const b=bola(g,new T.MeshStandardMaterial({color:'#fff',transparent:true,opacity:.35,depthWrite:false}),.12,(i-1)*.1,.7+i*.2,0);return b});g.userData.poe=t=>v.forEach((b,i)=>{const u=(t*.8+i/3)%1;b.position.y=.6+u*.9;b.scale.setScalar(.5+u);b.material.opacity=.35*(1-u)})}
 return g}
// BANDEJA com N xícaras frias (fileiras)
export function bandeja(p,{n=40,s=1}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat('#c9cdd4',{metalness:.7,roughness:.25}),3.4,.08,2.4,0,0,0,.04);for(const sx of[-1,1])bloco(g,mat('#b4b9c2',{metalness:.7,roughness:.25}),.08,.2,2.4,sx*1.7,0,0,.02);
 const C0=['#fff8ee','#ffd9e0','#d9ecff','#fff2c4','#e2f2d6'];for(let i=0;i<n;i++){const c=i%8,r=Math.floor(i/8);xicara(g,{cor:C0[(i*3)%5],s:.42}).position.set(-1.4+c*.4+.04*(r%2),.08,-.95+r*.48)}return g}
// CORDA entre pontos (refeita a cada quadro); poe([[x,y,z],...]) ; tensão alta = reta, folga = barriga
export function corda(s,{r=.07,cor='#d8b57a'}={}){const m=mat(cor,{roughness:.9});let me=null;const g=grupo(s);
 g.userData.poe=(a,b,folga=0,n=10)=>{if(me){g.remove(me);me.geometry.dispose()}const P=[...Array(n+1)].map((_,i)=>{const u=i/n;return new T.Vector3(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-folga*4*u*(1-u),lerp(a[2],b[2],u))});
  me=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P),n*2,r,6),m);me.castShadow=true;g.add(me)};return g}
// rolo de corda (no chão ou no ombro)
export function rolo(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);for(let i=0;i<5;i++){const t=new T.Mesh(new T.TorusGeometry(.6-i*.02,.07,6,30),mat('#d8b57a',{roughness:.9}));t.rotation.x=PI/2;t.position.y=.07+i*.12;t.castShadow=true;g.add(t)}return g}
export function dentadura(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);for(const[y,k]of[[0,1],[.32,-1]]){const a=new T.Mesh(new T.TorusGeometry(.4,.13,8,20,PI),mat('#ff8a9a',{roughness:.4}));a.rotation.x=PI/2*k;a.position.y=y;g.add(a);
 for(let i=0;i<8;i++){const u=PI*(i+.5)/8;bloco(g,mat('#fffdf6',{roughness:.2}),.12,.18,.1,C(u)*.42,y+(k>0?.06:-.18),S(u)*.42*(k>0?1:1),.03)}}return g}
// VARAL DE PÃO pendurado entre dois postes (barbante + pães balançando)
export function varalPao(s,{x0=-8,x1=8,y=5,z=0,n=12}={}){const g=grupo(s);tubo(g,mat('#e8dcc0'),[...Array(9)].map((_,i)=>[lerp(x0,x1,i/8),y-1.2*4*(i/8)*(1-i/8),z]),.03,24);const P0=[];
 for(let i=0;i<n;i++){const u=(i+.5)/n,h=grupo(g,lerp(x0,x1,u),y-1.2*4*u*(1-u),z);cil(h,mat('#e8dcc0'),.015,.015,.7,0,-.7,0,4);const b=grupo(h,0,-.7,0);
  if(i%3==2){const r=new T.Mesh(new T.TorusGeometry(.32,.16,8,16),mat('#d0904a',{roughness:.7}));b.add(r);r.position.y=-.45}else{const pn=bola(b,mat(i%3?'#e0a050':'#c8823a',{roughness:.7}),.32,0,-.4,0,1,1.7,1);pn.rotation.z=.1}P0.push(b)}
 g.userData.poe=(t,k=1)=>P0.forEach((b,i)=>b.parent.rotation.z=k*(.12*S(t*3+i)));return g}
// CIDADE EM CIMA DA NUVEM: chão fofo de nuvem (y=0 em cima), coisas que caíram pra cima, ilhas de nuvem ao redor
export function cidadeNuvem(s,{coisas=1,povo=24,sem=4}={}){const g=grupo(s),mN=mat('#ffffff',{roughness:1,emissive:'#eaf2ff',emissiveIntensity:.18}),mS=mat('#e6eefa',{roughness:1});
 for(let i=0;i<70;i++){const a=i*2.399,r=2+Math.sqrt(i)*4.2,x=C(a)*r,z=S(a)*r*.8-6;bola(g,i%3?mN:mS,3.4+2.4*rn(i,1),x,-1.6-1.2*rn(i,2),z,1.3,.55,1.2)}
 const top=plano(g,mN,90,70,0,-.05,-8);top.rotation.x=-PI/2;top.receiveShadow=true;
 for(let i=0;i<26;i++){const a=i*2.1,r=36+rn(i,3)*12;bola(g,mN,3+3*rn(i,4),C(a)*r,-2.4-2*rn(i,1),S(a)*r*.8-8,1.2,.5,1.2)}
 // ilhas de nuvem longe, com coisas
 const ilhas=[[-48,6,-70,1],[52,10,-80,1.2],[0,18,-120,1.6],[-80,-6,-30,.9],[78,-4,-20,.9]];ilhas.forEach(([x,y,z,k],i)=>{const n=L.nuvem(g,{s:9*k,cor:'#ffffff'});n.position.set(x,y,z);
  if(i==0){const a=E.arvore(g,x,z,{s:1.6,semente:7});a.position.y=y+3}if(i==1){E.casa(g,x,z,{cor:'#9ac4d4',s:1.1}).position.y=y+4}if(i==2){const b=L.vaca(g,2);b.position.set(x,y+6,z)}});
 const it={};if(coisas){
  const co=F.coreto(g);co.position.set(-9,0,-14);co.rotation.y=.4;it.coreto=co;
  const ar=E.arvore(g,9,-16,{s:1.5,semente:11,cor:'#6bbf4a'});ar.rotation.z=PI;ar.position.y=9.6;it.arvore=ar;
  const ra=grupo(g,9,0,-16);cil(ra,mat('#8a5634'),.1,.25,1.4,0,0,0,6);for(let k=0;k<4;k++){const q=cil(ra,mat('#8a5634'),.06,.1,1,0,.2,0,5);q.rotation.set(.9*C(k*1.6),0,.9*S(k*1.6))}
  const CH=['#3fa9ff','#ff6a7a','#ffd23a','#4fae5a','#9a5fd6','#ff8a2b'];it.chin=[];for(let i=0;i<40;i++){const c=chinelo(g,{cor:CH[i%6],s:1.1});c.position.set(-5+rn(i,1)*10,.1+.25*rn(i,7)*(i%4),-4-rn(i,2)*5);c.rotation.set(.3*rn(i,3),rn(i,4)*6,.3*rn(i,5));it.chin.push(c)}
  it.bike=[];for(let i=0;i<4;i++){const b=grupo(g,4.5+i*1.8,0,-7-i*.8,.3*i);bike(b,['#3fa9ff','#e04a5a','#4fae5a','#ffd23a'][i]);b.rotation.z=i==2?PI/2.2:0;b.position.y=i==2?.8:1;it.bike.push(b)}
  const cr=E.carro(g,-15,-4,{cor:'#4fae5a',ry:.6});it.carro=cr;const ca=E.casa(g,16,-26,{cor:'#e8a27a',w:7});const c2=E.casa(g,-18,-28,{cor:'#d9c07a',w:7,ry:.3});
  for(let i=0;i<6;i++){const gl=galinha(g,{s:1});gl.position.set(-3+i*1.3,0,1-i*.7+(i%2));gl.rotation.y=i;(it.gal??=[]).push(gl)}
  const ig=igreja(g,{s:.7,semSino:1});ig.position.set(2,0,-30);it.igreja=ig}
 if(povo)it.povo=L.povinho(g,{n:povo,pos:i=>[(rn(i,1)-.5)*28,0,-10-rn(i,2)*14],ry:i=>rn(i,3)*6,pula:(i,t)=>.06*Math.abs(S(t*3+i))});
 s.ticks.push(t=>{it.gal?.forEach((q,i)=>q.userData.poe(t+i,.3*Math.abs(S(t+i))))});g.userData=it;return g}
function bike(g,cor){const m=mat(cor,{metalness:.3,roughness:.4}),pr=mat('#2a2630');for(const x of[-1.1,1.1]){const r=new T.Mesh(new T.TorusGeometry(.62,.08,8,24),pr);r.position.set(x,0,0);r.castShadow=true;g.add(r)}
 tubo(g,m,[[-1.1,0,0],[-.2,.9,0],[.8,.9,0],[1.1,0,0]],.06,12);tubo(g,m,[[-.2,.9,0],[0,0,0],[-1.1,0,0]],.06,8);bloco(g,pr,.5,.12,.25,-.25,1.05,0,.05);tubo(g,m,[[.8,.9,0],[.85,1.3,0]],.05,4);bloco(g,pr,.08,.08,.9,.85,1.3,0,.02)}
// pomba (no telhado da igreja voadora)
export function pomba(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const w=mat('#c9ccd8',{roughness:.8});bola(g,w,.3,0,.3,0,1,.85,1.3);bola(g,w,.18,0,.55,.3);for(const x of[-.07,.07])bola(g,mat('#1d1a22'),.04,x,.6,.45);const b=new T.Mesh(new T.ConeGeometry(.05,.14,5),mat('#f3a52d'));b.rotation.x=PI/2;b.position.set(0,.53,.5);g.add(b);
 const as=[-1,1].map(s=>{const o=grupo(g,s*.25,.35,0);bola(o,mat('#aab0c0'),.2,s*.05,0,0,.35,.7,1.2);return o});g.userData.poe=t=>as.forEach((o,i)=>o.rotation.z=(i?-1:1)*.15*S(t*4));return g}
