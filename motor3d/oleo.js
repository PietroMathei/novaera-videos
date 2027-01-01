// OLEO (02/01/2027, "O canal que ninguém sabe quem é" parte 2): lataOleo, fitaPresente, boneCel, ferrugem (nas engrenagens do relogioDentro),
// estatuaBronze (a estátua da Nina, que pisca), redemoinho (vento que puxa sapos); lugar: lago (o lago da cidade vizinha, com vitórias-régias, taboas e casinhas longe)
import {T,S,C,PI,lerp,clamp,io,out,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import * as E from '/cenarios.js';import * as X from '/canal.js';import {boneco as B} from '/bonecos.js';
const rn=(i,k=1)=>{const v=S(i*127.1+k*311.7)*43758.5;return v-Math.floor(v)};
// LATA DE ÓLEO verde com bico fino; poe(t,pinga 0..1) solta gotinhas douradas pelo bico
export function lataOleo(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#3f8a4a',{metalness:.55,roughness:.35}),d=mat('#d8b24a',{metalness:.7,roughness:.3});
 cil(g,m,.42,.46,.9,0,0,0,20);cil(g,d,.47,.47,.08,0,.2,0,20);cil(g,d,.47,.47,.08,0,.7,0,20);const to=new T.Mesh(new T.ConeGeometry(.42,.32,20),m);to.position.y=1.06;g.add(to);
 const bi=grupo(g,0,1.18,0);const bc=cil(bi,d,.03,.07,1.1,0,0,0,10);bc.rotation.z=-1.05;bc.position.set(.46,.22,0);
 tubo(g,mat('#2a2630',{metalness:.5}),[[-.42,.75,0],[-.7,.95,0],[-.7,.35,0],[-.44,.2,0]],.04,12);
 const rot=bloco(g,mat('#f4e6b8'),.5,.34,.02,0,.45,.47,.02);texto(g,'ÓLEO',{h:.14,cor:'#3a2a10',borda:null,y:.45,z:.49,fonte:'900 90px Poppins'});
 const ouro=mat('#ffcf4a',{metalness:.4,roughness:.15,emissive:'#a87a10',emissiveIntensity:.35});const G=[...Array(6)].map(()=>bola(g,ouro,.06,0,0,0,1,1.4,1));
 g.userData.poe=(t,k=0)=>G.forEach((q,i)=>{const u=(t*1.6+i/6)%1;q.visible=k>.05;q.position.set(.98+.05*u,1.62-u*1.8,0);q.scale.setScalar(k*(1-u*.4))});return g}
// FITA DE PRESENTE que amarra a vó no Pipo (anel achatado + laço grande). poe(t,k) k=1 amarrada, 0 caída no chão
export function fitaPresente(p,{w=1.7,d=.9,cor='#e0304a'}={}){const g=grupo(p),m=mat(cor,{roughness:.35,metalness:.1,side:T.DoubleSide});
 const an=new T.Mesh(new T.TorusGeometry(1,.06,6,48),m);an.scale.set(w,d,1.6);an.rotation.x=PI/2;g.add(an);
 const la=grupo(g,0,0,d+.02);for(const a of[-1,1]){const o=new T.Mesh(new T.TorusGeometry(.32,.07,6,20),m);o.scale.set(1,.6,1);o.position.x=a*.3;o.rotation.z=a*.2;la.add(o);const r=bloco(la,m,.1,.6,.03,a*.18,-.38,0,.01);r.rotation.z=a*.35}bola(la,m,.11,0,0,0);
 g.userData.poe=(t,k=1)=>{const c=1-k;an.scale.set(w*(1+c*.5),d*(1+c*.5),1.6*(1-c*.6));g.position.y=lerp(g.userData.y0??g.position.y,.05,c);la.rotation.z=.1*S(t*3)*k;la.position.y=-c*.2};g.userData.y0=null;return g}
// BONÉ COM CELULAR grudado em cima (o padeiro fez) — na cabeça do boneco
export function boneCel(q,{cor='#3f62b8'}={}){const g=grupo(q.cabeca,0,1.18,0),m=mat(cor,{roughness:.6});const c=new T.Mesh(new T.SphereGeometry(.7,20,12,0,PI*2,0,PI/2),m);c.scale.set(1,.62,1);g.add(c);
 const ab=bloco(g,m,1.1,.06,.7,0,.02,.72,.03);ab.rotation.x=.08;const ce=X.celular(g,{s:.55});ce.position.set(0,.98,.05);ce.rotation.x=-.15;ce.userData.tela('',{rec:1,cena:'#ffcf4a'});
 const fi=bloco(g,mat('#d9d2c6',{roughness:.9}),.5,.5,.03,0,.5,.12,.01);const lu=bola(g,luzm('#ff2d3d',3),.05,.2,1.0,.09);g.userData={ce,rec:t=>{lu.visible=(t%1)<.6}};return g}
// FERRUGEM nas engrenagens do relogioDentro: manchas laranjas e lascas que caem. poe(t,k 1..0, treme) k=0 limpinha e brilhando
export function ferrugem(s,r,{n=10}={}){const ru=mat('#a8542a',{roughness:1}),ru2=mat('#7a3a1a',{roughness:1});const M=[];
 r.userData.eng.forEach((e,j)=>{for(let i=0;i<n;i++){const a=rn(i,j)*PI*2,k=.4+rn(i,j+5)*.9;const b=bola(e,i%2?ru:ru2,.28+.3*rn(i,j+2),C(a)*k*1.6,S(a)*k*1.6,.22,1,1,.25);M.push(b)}});
 const L=[...Array(40)].map((_,i)=>{const b=bloco(s,i%2?ru:ru2,.12,.03,.1,0,0,0,.01);return b});const brilho=lampadaLuz(s,'#ffe7a0',0,10,0,6,-3);
 return(t,k=1,fl=1)=>{M.forEach(b=>{b.visible=k>.02;b.scale.set(k,k,.25*k)});brilho.intensity=(1-k)*10;L.forEach((b,i)=>{const u=(t*.5+rn(i,4))%1,e=r.userData.eng[i%r.userData.eng.length];b.visible=fl>.05;b.position.set(e.position.x+(rn(i,6)-.5)*3,e.position.y-u*8,e.position.z+.6);b.rotation.set(t*3+i,t*2,i)})}}
// ESTÁTUA DE BRONZE de um boneco (o rosto continua vivo, pra piscar no fim)
export function estatuaBronze(s,el,{x=0,z=0,pose='orgulho'}={}){const g=grupo(s,x,0,z);bloco(g,mat('#fff',{t:'pedra|#d9d2c4|#c4bcae'}),3,2.2,3,0,0,0,.08);bloco(g,mat('#b8893a',{metalness:.6,roughness:.3}),3.1,.16,3.1,0,2.2,0,.04);
 texto(g,'NINA',{h:.5,cor:'#8a6a2a',borda:null,y:1.2,z:1.52,fonte:'900 110px Poppins'});const q=B(s,el);const bz=mat('#c8963f',{metalness:.75,roughness:.28});
 q.raiz.traverse(o=>{if(o.isMesh&&!o.material.map)o.material=bz});q.poe(0,{x,y:2.36,z,pose,parado:1});g.userData.q=q;return g}
// REDEMOINHO de vento (anéis girando) que puxa sapos do lago. poe(t) gira; sapos sobem em espiral
export function redemoinho(s,{x=0,z=0,h=16,n=14,sapos=18}={}){const g=grupo(s,x,0,z),A=[];for(let i=0;i<n;i++){const r=.8+i*.38,a=new T.Mesh(new T.TorusGeometry(r,.05+i*.006,6,40),new T.MeshBasicMaterial({color:'#eef6ff',transparent:true,opacity:.28-i*.012,depthWrite:false}));a.rotation.x=PI/2;a.position.y=i*h/n;g.add(a);A.push(a)}
 const Q=[...Array(sapos)].map((_,i)=>X.sapo(g,{cor:['#5fc04a','#3fa43a','#8ad04a'][i%3],s:.6+.3*rn(i,2)}));
 g.userData.poe=t=>{A.forEach((a,i)=>{a.rotation.z=t*(3-i*.1);a.position.x=.5*S(t*1.3+i*.4)*i/n;a.scale.setScalar(1+.06*S(t*5+i))});Q.forEach((q,i)=>{const u=(t*.18+rn(i,1))%1,y=u*h,r=.8+y/h*n*.38*.9,a=t*3+i*2.1;q.position.set(C(a)*r,y,S(a)*r);q.rotation.set(t*4+i,a,t*2)})};return g}
// LUGAR: LAGO DA CIDADE VIZINHA (água que brilha, vitórias-régias, taboas, pier, casinhas do outro lado e morros)
export function lago(s,{r=30}={}){E.chao(s,'grama|#7fc857|#6db548',60);const ag=new T.Mesh(new T.CircleGeometry(r,64),mat('#3a8ac8',{metalness:.35,roughness:.12}));ag.rotation.x=-PI/2;ag.position.set(0,.04,-r*.6);ag.receiveShadow=true;s.add(ag);
 const bo=new T.Mesh(new T.RingGeometry(r,r+1.4,64),mat('#d8c48a',{roughness:1}));bo.rotation.x=-PI/2;bo.position.set(0,.05,-r*.6);s.add(bo);
 const vr=mat('#4fae5a',{roughness:.7}),fl=mat('#ff8ac0',{roughness:.5});for(let i=0;i<34;i++){const a=rn(i,1)*PI*2,k=Math.sqrt(rn(i,2))*r*.92;const v=cil(s,vr,.8+rn(i,3)*.6,.8+rn(i,3)*.6,.06,C(a)*k,.08,-r*.6+S(a)*k,16);if(i%4==0)bola(s,fl,.22,C(a)*k,.3,-r*.6+S(a)*k,1,.7,1)}
 const tb=mat('#6a8a3a',{roughness:.8}),tc=mat('#7a4a2a');for(let i=0;i<60;i++){const a=PI*.15+rn(i,4)*PI*.7,k=r-.2+rn(i,5)*1.2,x=C(a)*k*(i%2?1:-1),z=-r*.6+S(a)*k*.2+8+rn(i,6)*3;const h=1.6+rn(i,7)*1.6;cil(s,tb,.05,.06,h,x,0,z,5);cil(s,tc,.12,.12,.5,x,h-.2,z,8)}
 const pi=grupo(s,6,0,-2);for(let i=0;i<8;i++)bloco(pi,mat('#fff',{t:'tabua|#a8743f|#8a5a30'}),2,.2,.9,0,.6,-i*.95,.03);for(let i=0;i<4;i++)for(const a of[-.9,.9])cil(pi,mat('#6a4a2a'),.1,.1,1.4,a,0,-i*2.2,6);
 for(let i=0;i<14;i++){const x=-34+i*5.2+2*rn(i,8),z=-r*1.6-4-rn(i,9)*6;E.casa(s,x,z,{cor:['#e8a27a','#d9c07a','#9ac4b4','#b9a2d8','#f7b7cf','#ffd27a'][i%6],w:4+rn(i,1)*2,h:3.6+rn(i,2)*2})}
 for(let i=0;i<10;i++)E.arvore(s,-40+i*9,-r*1.6-14-rn(i,3)*4,{s:1.4,semente:i+30,tipo:i%2?'bola':'pinho'});return{agua:ag}}
