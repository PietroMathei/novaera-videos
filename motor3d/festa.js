// FESTA DA CIDADE (27/12, "O espirro que volta o tempo"): cacho de mil balões, barraca de balões, coreto com banda,
// trave de gol, piscina, ventilador do circo, gato, saco de pimenta, travesseiro de pena, meia fedida, lenço, bolo,
// nariz vermelho de resfriado e a ONDA DO ESPIRRO (bolha que volta o tempo).
import {T,S,C,PI,lerp,clamp,mat,luzm,bloco,cil,bola,tubo,grupo,texto,sorteio,lampadaLuz} from './nucleo.js';
import * as E from './cenarios.js';
const CORES=['#ff4a5a','#ffd23a','#3fa9ff','#5ad07a','#ff8ad0','#b48bea','#ff8a2b','#fff6e6'];
// CACHO DE BALÕES: o nó (onde se segura) fica na origem; os balões ficam em cima. poe(t,{vento,sobe})
export function baloes(p,{n=46,s=1,alto=5.2,larg=2.6,sem=3}={}){const g=grupo(p),r=sorteio(sem),B=[],fio=mat('#f4f1ea',{roughness:1});g.scale.setScalar(s);
 const geo=new T.SphereGeometry(.62,18,14);
 for(let i=0;i<n;i++){const a=r()*PI*2,k=Math.sqrt(r()),x=C(a)*larg*k,z=S(a)*larg*k*.8,y=alto+r()*2.4-k*.6;const m=new T.MeshPhysicalMaterial({color:CORES[i%CORES.length],roughness:.18,clearcoat:1,clearcoatRoughness:.1,sheen:.3});const b=new T.Mesh(geo,m);b.scale.set(1,1.18,1);b.position.set(x,y,z);b.castShadow=true;g.add(b);
  const no=new T.Mesh(new T.ConeGeometry(.09,.16,8),m);no.position.set(x,y-.76,z);no.rotation.x=PI;g.add(no);
  const f=tubo(g,fio,[[0,0,0],[x*.3,y*.45,z*.3],[x,y-.8,z]],.012,10);B.push({b,no,x,y,z,f,ph:r()*9})}
 const nozinho=bola(g,mat('#f4f1ea'),.1);
 g.userData.poe=(t,{vento=1}={})=>{B.forEach(q=>{const dx=.12*vento*S(t*1.3+q.ph),dz=.08*vento*C(t*1.1+q.ph*1.3),dy=.06*S(t*2+q.ph);q.b.position.set(q.x+dx,q.y+dy,q.z+dz);q.no.position.set(q.x+dx,q.y+dy-.76,q.z+dz);q.b.rotation.z=dx*.6})};
 return g}
// BARRACA DE BALÕES: balcão listrado, toldo, placa e um cacho preso no poste
export function barracaBaloes(p,{cacho=1}={}){const g=grupo(p);const m=mat('#fff',{t:'listra|#ff6a7a|#fff6e6',rx:3,ry:1});bloco(g,m,3.6,1.9,1.3,0,0,0,.06);bloco(g,mat('#fff8ea'),3.9,.18,1.6,0,1.9,0,.05);
 for(const x of[-1.8,1.8])cil(g,mat('#fff8ea'),.08,.08,5.2,x,0,-.45);for(let i=0;i<6;i++){const b=bloco(g,mat(i%2?'#fff8ea':'#3fa9ff'),.66,.12,2.1,(i-2.5)*.66,5.1,.1,.03);b.rotation.x=.28}
 bloco(g,mat('#ffe27a'),2.9,.9,.1,0,.6,.7,.06);texto(g,'BALÕES',{h:.52,cor:'#d8384a',borda:null,y:1.05,z:.77});
 for(let i=0;i<5;i++)bola(g,mat(CORES[i],{roughness:.2}),.3,-1.3+i*.62,2.4,.1,1,1.2,1);
 if(cacho){const c=baloes(g,{n:30,s:.62,alto:4.4,larg:2.2,sem:7});c.position.set(1.8,5.2,-.45);g.userData.cacho=c}return g}
// CORETO com banda: 4 músicos de blocos, tuba, tambor e trompete. poe(t,{toca, ao contrario: -1})
export function coreto(p,{bonecos=null}={}){const g=grupo(p);cil(g,mat('#fff',{t:'pedra|#e8dcc8|#d2c4aa'}),3.6,3.8,.9,0,0,0,8);
 for(let i=0;i<8;i++){const a=i*PI/4;cil(g,mat('#fff8ea'),.13,.13,4.4,C(a)*3.2,.9,S(a)*3.2,10)}
 const tel=new T.Mesh(new T.ConeGeometry(4.3,1.8,8),mat('#d8484a',{roughness:.6}));tel.position.y=6.2;tel.castShadow=true;g.add(tel);cil(g,mat('#fff8ea'),4.25,4.25,.25,0,5.2,0,8);bola(g,mat('#ffd23a',{metalness:.6,roughness:.3}),.3,0,7.2,0);
 const ouro=mat('#e8b23a',{metalness:.75,roughness:.28});const ins=[];
 const tuba=grupo(null);const t1=tubo(tuba,ouro,[[0,-.4,0],[0,.4,0],[.2,.7,.1],[.35,1.0,.15]],.18,14);const sino=new T.Mesh(new T.CylinderGeometry(.55,.2,.5,20,1,true),ouro);sino.position.set(.42,1.25,.2);sino.material.side=T.DoubleSide;tuba.add(sino);ins.push(tuba);
 const tam=grupo(null);cil(tam,mat('#fff',{t:'listra|#c8323a|#fff6e6',rx:4}),.55,.55,.7,0,-.3,0,20).rotation.x=PI/2;ins.push(tam);
 const tro=grupo(null);cil(tro,ouro,.05,.05,.9,0,0,0,8).rotation.x=PI/2;const s2=new T.Mesh(new T.CylinderGeometry(.22,.05,.3,16,1,true),ouro);s2.rotation.x=-PI/2;s2.position.z=.55;tro.add(s2);ins.push(tro);
 const pratos=grupo(null);cil(pratos,ouro,.4,.4,.03,0,0,0,20).rotation.x=PI/2;ins.push(pratos);
 g.userData.ins=ins;
 // notinhas musicais saindo do coreto
 const no=[...Array(10)].map((_,i)=>{const n=grupo(g);bola(n,luzm(['#ffd23a','#fff','#ff8ad0'][i%3],1.4),.16,0,0,0,1.2,1,.5);cil(n,luzm('#ffd23a',1.4),.03,.03,.5,.13,0,0,6);return n});
 g.userData.poe=(t,{dir=1}={})=>{no.forEach((n,i)=>{let u=((t*.45*dir+i*.1)%1+1)%1;n.position.set(S(i*2.3)*3.6+.4*S(t+i),5+u*5,C(i*1.7)*2.6);n.scale.setScalar(.6+.8*S(PI*u))})};
 return g}
// TRAVE DE GOL com rede
export function trave(p,{w=7.2,h=2.6,d=2.2}={}){const g=grupo(p),b=mat('#f8f8f8',{roughness:.4});for(const x of[-w/2,w/2]){cil(g,b,.12,.12,h,x,0,0,10);cil(g,b,.06,.06,h,x,0,-d,8)}const tr=cil(g,b,.12,.12,w,0,h,0,10);tr.rotation.z=PI/2;const tr2=cil(g,b,.06,.06,w,0,h,-d,8);tr2.rotation.z=PI/2;
 const rede=new T.Mesh(new T.PlaneGeometry(w,h,14,6),new T.MeshStandardMaterial({color:'#fff',wireframe:true,transparent:true,opacity:.55}));rede.position.set(0,h/2,-d);g.add(rede);const r2=rede.clone();r2.geometry=new T.PlaneGeometry(w,d,14,5);r2.rotation.x=PI/2;r2.position.set(0,h,-d/2);g.add(r2);g.userData.rede=rede;return g}
export function bolaFutebol(p,s=1){const g=grupo(p),r=.42*s;bola(g,mat('#fff',{roughness:.4}),r);const q=(1+Math.sqrt(5))/2,P=mat('#22202a',{roughness:.5});for(const a of[-1,1])for(const b of[-q,q])for(const v of[[0,a,b],[a,b,0],[b,0,a]]){const d=new T.Vector3(...v).normalize(),c=new T.Mesh(new T.CylinderGeometry(r*.34,r*.36,r*.08,5),P);c.position.copy(d).multiplyScalar(r*.965);c.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d);g.add(c)}return g}
// PISCINA: borda azulejada e água transparente (agua.position.y = nível)
export function piscina(p,{w=9,d=6,h=2.8}={}){const g=grupo(p);const az=mat('#fff',{t:'mosaico|#bfe6f2|#9fd2e6',rx:6,ry:3});bloco(g,az,w+1.2,h,.6,0,0,-(d/2+.3),.05);bloco(g,az,.6,h,d,-(w/2+.3),0,0,.05);bloco(g,az,.6,h,d,w/2+.3,0,0,.05);
 bloco(g,mat('#e8f6fb'),w+1.4,.25,.9,0,h,-(d/2+.3),.06);bloco(g,mat('#e8f6fb'),.9,.25,d+1.2,-(w/2+.3),h,0,.06);bloco(g,mat('#e8f6fb'),.9,.25,d+1.2,w/2+.3,h,0,.06);bloco(g,mat('#e8f6fb'),w+1.4,.25,.5,0,h,d/2+.25,.06);
 const vid=new T.Mesh(new T.BoxGeometry(w,h,.12),new T.MeshPhysicalMaterial({color:'#cfefff',transparent:true,opacity:.16,roughness:.02,metalness:0}));vid.position.set(0,h/2,d/2+.05);g.add(vid);
 bloco(g,mat('#5fc8e8'),w,.1,d,0,0,0,.02);const ag=new T.Mesh(new T.BoxGeometry(w,h-.35,d),new T.MeshPhysicalMaterial({color:'#4fc0ee',transparent:true,opacity:.28,roughness:.05,depthWrite:false}));ag.position.y=(h-.35)/2;g.add(ag);g.userData.agua=ag;
 for(const k of[0,1])tubo(g,mat('#d8dde4',{metalness:.7,roughness:.25}),[[w/2+.9,0,-.6+k*1.2],[w/2+.9,h+1,-.6+k*1.2],[w/2+.3,h+1.3,-.6+k*1.2]],.07,10);g.userData.h=h;return g}
// VENTILADOR GIGANTE DO CIRCO: hélice gira com poe(t,v)
export function ventilador(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);cil(g,mat('#c8323a'),1.2,1.5,.4);cil(g,mat('#e8e0d0'),.25,.25,3.4,0,.3);const c=grupo(g,0,3.9,0);const gr=new T.Mesh(new T.TorusGeometry(2.1,.08,8,40),mat('#d8dde4',{metalness:.7}));c.add(gr);const h=grupo(c,0,0,.05);for(let i=0;i<4;i++){const b=bloco(h,mat(i%2?'#ffd23a':'#fff6e6'),.75,1.9,.06,0,.95,0,.2);b.rotation.y=.4;const a=grupo(h);a.rotation.z=i*PI/2;a.add(b)}bola(c,mat('#c8323a'),.32,0,0,.15);
 for(let k=0;k<3;k++){const f=new T.Mesh(new T.TorusGeometry(2.1,.03,6,40),mat('#d8dde4',{metalness:.7}));f.position.z=.2;f.rotation.y=0;f.scale.setScalar(.35+.3*k);c.add(f)}
 g.userData.poe=(t,v=1)=>{h.rotation.z=-t*14*v};g.userData.cab=c;return g}
// GATO de blocos (cores variadas)
export function gato(p,{cor='#f39a2d',s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat(cor,{roughness:.8}),b=mat('#fff6e6');bloco(g,m,.9,.6,1.3,0,.45,0,.22);const c=grupo(g,0,1.05,.65);bloco(c,m,.8,.66,.7,0,0,0,.2);for(const a of[-1,1]){const o=new T.Mesh(new T.ConeGeometry(.16,.3,4),m);o.position.set(a*.26,.42,0);c.add(o);bola(c,mat('#2a2a30'),.07,a*.18,.06,.36);bola(c,b,.08,a*.07,-.14,.36,1.4,1,1)}bola(c,mat('#ff8aa0'),.05,0,-.06,.37);for(const[x,z]of[[-.3,.45],[.3,.45],[-.3,-.45],[.3,-.45]])bloco(g,m,.22,.4,.22,x,0,z,.08);const r=grupo(g,0,.7,-.62);tubo(r,m,[[0,0,0],[0,.4,-.25],[0,.9,-.2]],.08,10);g.userData.cab=c;g.userData.rabo=r;return g}
// SACO DE PIMENTA (pó vermelho), TRAVESSEIRO DE PENA, MEIA FEDIDA, LENÇO
export function sacoPimenta(p){const g=grupo(p);const m=mat('#fff',{t:'tabua|#c9a46a|#b48e56',roughness:1});cil(g,m,.95,.75,1.6,0,0,0,10);cil(g,mat('#d8383a',{roughness:1}),.82,.82,.08,0,1.6,0,14);for(let i=0;i<5;i++)bola(g,mat('#c8202a'),.18,.4*S(i*2),1.66,.4*C(i*2));texto(g,'PIMENTA',{h:.3,cor:'#8a2a20',borda:null,y:.9,z:.92});return g}
export function travesseiro(p){const g=grupo(p);bloco(g,mat('#fff',{t:'listra|#f4f1ea|#bcd4ee',rx:2}),2.2,.6,1.3,0,0,0,.28);return g}
export function meia(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#fff',{t:'listrah|#8a8f7a|#6f745e',rx:1,ry:3,roughness:1});bloco(g,m,.5,1.5,.5,0,.4,0,.2);bloco(g,m,.5,.45,.95,0,0,.25,.2);bola(g,mat('#5a5f4e'),.12,0,.06,.72);return g}
export function lenco(p){const g=grupo(p);const m=new T.Mesh(new T.PlaneGeometry(.9,.9,6,6),mat('#fff',{t:'xadrez|#fff6e6|#8ad0ff',rx:2,ry:2,side:T.DoubleSide}));g.add(m);const pos=m.geometry.attributes.position;for(let i=0;i<pos.count;i++)pos.setZ(i,.08*S(pos.getX(i)*6)+.05*C(pos.getY(i)*5));m.geometry.computeVertexNormals();g.userData.pano=m;return g}
export function bolo(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);cil(g,mat('#fff6e6'),1.2,1.2,.08,0,0,0,28);cil(g,mat('#c98a5a'),.9,.9,.7,0,.08,0,28);cil(g,mat('#ff9ac0'),.93,.93,.2,0,.68,0,28);for(let i=0;i<8;i++)bola(g,mat('#e0304a'),.1,C(i*PI/4)*.6,.92,S(i*PI/4)*.6);return g}
// NARIZ VERMELHO de resfriado, preso no rosto do boneco
export function narizVermelho(q,{cor='#ff5a5a',r=.15}={}){const n=bola(q.cabeca,mat(cor,{roughness:.35,emissive:'#d02a2a',emissiveIntensity:.25}),r,0,.56,.86,1.1,.9,.8);return n}
// ONDA DO ESPIRRO: bolha transparente que nasce no nariz e engole tudo. poe(u 0..1) — 0 some, 1 = raio máximo
export function onda(p,{cor='#bfe8ff',rmax=30}={}){const g=grupo(p);const m=new T.MeshBasicMaterial({color:cor,transparent:true,opacity:.35,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending,toneMapped:false});const b=new T.Mesh(new T.SphereGeometry(1,40,24),m);g.add(b);const an=new T.Mesh(new T.TorusGeometry(1,.02,8,60),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.7,toneMapped:false,depthWrite:false}));g.add(an);
 g.userData.poe=(u,cam)=>{g.visible=u>0&&u<1;const r=Math.max(.01,rmax*u*u*(3-2*u));b.scale.setScalar(r);an.scale.setScalar(r);if(cam)an.lookAt(cam.position);m.opacity=.24*(1-u);an.material.opacity=.8*(1-u)};return g}
// HUD do tempo voltando: listras horizontais e cor fria (u 0..1 = força)
export function rebobina(g,t,u){if(u<=0)return;g.save();g.globalAlpha=.22*u;g.fillStyle='#bfe8ff';for(let i=0;i<9;i++){const y=((t*900+i*233)%1920);g.fillRect(0,y,1080,6+8*(i%3))}g.globalAlpha=.12*u;g.fillStyle='#3a5aa0';g.fillRect(0,0,1080,1920);g.restore()}
