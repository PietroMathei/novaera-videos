// NÚCLEO: matemática, física, materiais, luz, céu, câmera e acabamento de cinema (AO, foco, brilho, cor)
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export {T};
export const lerp=(a,b,t)=>a+(b-a)*t, clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const io=t=>{t=clamp(t);return t*t*t*(t*(6*t-15)+10)}, out=t=>1-Math.pow(1-clamp(t),3), inn=t=>Math.pow(clamp(t),3), S=Math.sin, C=Math.cos, PI=Math.PI;
export const G=26; // gravidade: 1 unidade ~ 0,37 m
export const mola=(t,f=2.4,z=.42)=>{if(t<=0)return 0;const w=2*PI*f,d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(C(d*t)+z*w/d*S(d*t))};
export const treme=(t,f=12,k=5)=>t>0?Math.exp(-t*k)*S(t*f):0;
export function queda(t,h,e=.4,g=G){if(t<=0)return[h,0];const T0=Math.sqrt(2*h/g);let v=g*T0;if(t<T0)return[h-.5*g*t*t,-Math.min(.12,g*t/220)];let u=t-T0;for(;;){const a=Math.min(.32,v/60)*Math.exp(-u*10)*C(u*24);const v2=v*e,d=2*v2/g;if(v2<.8)return[0,a];if(u<d)return[v2*u-.5*g*u*u,u<.08?a:-.03];u-=d;v=v2}}
export function salto(t,h,prep=.16,g=G){if(t<0)return[0,0];if(t<prep)return[0,.2*S(PI/2*t/prep)];const v=Math.sqrt(2*g*h),D=2*v/g,u=t-prep;if(u<D)return[v*u-.5*g*u*u,lerp(.2,-.12*Math.abs(1-2*u/D),clamp(u/.05))];return[0,Math.min(.3,v/45)*Math.exp(-(u-D)*9)*C((u-D)*22)]}
export function joga(t,a,b,D,g=G){t=clamp(t,0,D);return a.map((p,i)=>i==1?p+((b[1]-p)/D+.5*g*D)*t-.5*g*t*t:p+(b[i]-p)*t/D)}
export const ruido=(x,s=0)=>{const h=n=>{let v=Math.sin(n*127.1+s*311.7)*43758.5453;return(v-Math.floor(v))*2-1},i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(h(i),h(i+1),u)};
export const sorteio=s=>{let a=s*2654435761>>>0||1;const r=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};r.de=v=>v[Math.floor(r()*v.length)];r.entre=(a,b)=>a+(b-a)*r();return r};

// ---------- texturas desenhadas (nada de foto) ----------
const texC=new Map();
export function tela(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return c}
export function tex(nome,rx=1,ry=1){const k=nome+rx+','+ry;if(texC.has(k))return texC.get(k);const[tp,a='#fff',b='#ddd']=nome.split('|');
 const c=tela(512,512,(g,w,h)=>{const r=sorteio(nome.length*7+3);g.fillStyle=a;g.fillRect(0,0,w,h);
  const graos=(n,al,mx=3)=>{for(let i=0;i<n;i++){g.globalAlpha=al*r();g.fillStyle=r()<.5?b:'#fff';g.fillRect(r()*w,r()*h,1+r()*mx,1+r()*mx)}g.globalAlpha=1};
  if(tp=='tijolo'){for(let y=0;y<8;y++)for(let x=-1;x<5;x++){g.fillStyle=b;g.globalAlpha=.75+.25*r();g.beginPath();g.roundRect(x*128+(y%2)*64+4,y*64+4,120,56,7);g.fill()}g.globalAlpha=1;graos(2500,.10)}
  else if(tp=='tabua'){for(let y=0;y<4;y++){g.fillStyle=b;g.globalAlpha=.25+.5*r();g.fillRect(0,y*128,w,128);g.globalAlpha=.25;g.strokeStyle='#2b170c';for(let i=0;i<9;i++){g.lineWidth=1+2*r();g.beginPath();const yy=y*128+r()*128;g.moveTo(0,yy);for(let x=0;x<=w;x+=64)g.lineTo(x,yy+6*S(x*.02+i));g.stroke()}g.globalAlpha=.55;g.fillStyle='#2b170c';g.fillRect(0,y*128,w,5);g.fillRect((y*197)%512,y*128,5,128)}g.globalAlpha=1}
  else if(tp=='ladrilho'){for(let y=0;y<4;y++)for(let x=0;x<4;x++){g.fillStyle=(x+y)%2?a:b;g.fillRect(x*128,y*128,128,128)}g.strokeStyle='#0002';g.lineWidth=5;for(let i=0;i<=4;i++){g.strokeRect(-5,i*128,w+10,.1);g.strokeRect(i*128,-5,.1,h+10)}graos(900,.08)}
  else if(tp=='mosaico'){for(let y=0;y<4;y++)for(let x=0;x<4;x++){g.save();g.translate(x*128+64,y*128+64);g.fillStyle=b;g.rotate(PI/4);g.fillRect(-34,-34,68,68);g.rotate(PI/4);g.fillStyle='#f3c64b';g.beginPath();g.arc(0,0,17,0,7);g.fill();g.restore();g.strokeStyle='#0003';g.lineWidth=4;g.strokeRect(x*128,y*128,128,128)}}
  else if(tp=='grama'){for(let i=0;i<5200;i++){g.globalAlpha=.35*r();g.strokeStyle=r()<.5?b:'#e9ff9a';g.lineWidth=2;const x=r()*w,y=r()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+r()*6-3,y-6-r()*9);g.stroke()}g.globalAlpha=1}
  else if(tp=='asfalto'){graos(9000,.35);g.globalAlpha=.3;g.strokeStyle=b;g.lineWidth=2;for(let i=0;i<4;i++){g.beginPath();let x=r()*w,y=r()*h;g.moveTo(x,y);for(let j=0;j<7;j++)g.lineTo(x+=r()*80-40,y+=r()*80-40);g.stroke()}g.globalAlpha=1}
  else if(tp=='pedra'){for(let i=0;i<90;i++){g.fillStyle=r()<.5?b:a;g.globalAlpha=.55;g.beginPath();g.ellipse(r()*w,r()*h,24+r()*30,18+r()*22,r()*3,0,7);g.fill();g.strokeStyle='#0003';g.lineWidth=3;g.stroke()}g.globalAlpha=1}
  else if(tp=='telha'){for(let y=0;y<8;y++)for(let x=-1;x<9;x++){g.fillStyle=r()<.5?a:b;g.beginPath();g.roundRect(x*64+(y%2)*32+2,y*64-14,60,74,[0,0,28,28]);g.fill();g.strokeStyle='#0004';g.lineWidth=4;g.stroke()}}
  else if(tp=='listra'){g.fillStyle=b;for(let i=0;i<8;i++)g.fillRect(i*64,0,32,h)}
  else if(tp=='listrah'){g.fillStyle=b;for(let i=0;i<6;i++)g.fillRect(0,i*85.3,w,42)}
  else if(tp=='xadrez'){g.globalAlpha=.55;g.fillStyle=b;for(let i=0;i<4;i++){g.fillRect(i*128,0,56,h);g.fillRect(0,i*128,w,56)}g.globalAlpha=.5;g.strokeStyle='#fff';g.lineWidth=5;for(let i=0;i<4;i++){g.strokeRect(i*128+90,-9,.1,h+18);g.strokeRect(-9,i*128+90,w+18,.1)}g.globalAlpha=1}
  else if(tp=='bolinha'){g.fillStyle=b;for(let y=0;y<9;y++)for(let x=0;x<9;x++){g.beginPath();g.arc(x*64+(y%2)*32,y*64,13,0,7);g.fill()}}
  else if(tp=='flor'){for(let y=0;y<4;y++)for(let x=0;x<4;x++){const X=x*128+(y%2)*64+20,Y=y*128+50;g.fillStyle=b;for(let k=0;k<5;k++){g.beginPath();g.arc(X+15*C(k*1.257),Y+15*S(k*1.257),11,0,7);g.fill()}g.fillStyle='#ffd84a';g.beginPath();g.arc(X,Y,8,0,7);g.fill()}}
  else if(tp=='papel'){g.globalAlpha=.35;g.fillStyle=b;for(let i=0;i<6;i++)g.fillRect(i*85.3,0,34,h);g.globalAlpha=1;graos(1500,.05)}
  else graos(2600,.09);
 });
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;texC.set(k,t);return t}
const matC=new Map();
export function mat(cor='#fff',o={}){const k=cor+JSON.stringify(o);if(matC.has(k))return matC.get(k);const{t,rx=1,ry=1,...r}=o;
 const m=new T.MeshStandardMaterial({color:t?'#fff':cor,roughness:.62,metalness:0,envMapIntensity:.55,...r});if(t){m.map=tex(t,rx,ry)}matC.set(k,m);return m}
export const luzm=(cor,i=2)=>mat(cor,{emissive:cor,emissiveIntensity:i,roughness:.4});
const geoC=new Map();const geo=(k,f)=>{if(!geoC.has(k))geoC.set(k,f());return geoC.get(k)};
const add=(pai,g,m,x=0,y=0,z=0,som=true)=>{const o=new T.Mesh(g,typeof m=='string'?mat(m):m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=som;pai?.add(o);return o};
// (x,y,z) = CENTRO DA BASE da peça
export const bloco=(p,m,w,h,d,x=0,y=0,z=0,r=.06)=>add(p,geo(`b${w},${h},${d},${r}`,()=>r?new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)):new T.BoxGeometry(w,h,d)),m,x,y+h/2,z);
export const cil=(p,m,r1,r2,h,x=0,y=0,z=0,n=24)=>add(p,geo(`c${r1},${r2},${h},${n}`,()=>new T.CylinderGeometry(r1,r2,h,n)),m,x,y+h/2,z);
export const bola=(p,m,r,x=0,y=0,z=0,sx=1,sy=1,sz=1)=>{const o=add(p,geo(`e${r}`,()=>new T.SphereGeometry(r,24,16)),m,x,y,z);o.scale.set(sx,sy,sz);return o};
export const plano=(p,m,w,h,x=0,y=0,z=0)=>add(p,geo(`p${w},${h}`,()=>new T.PlaneGeometry(w,h)),m,x,y,z,false);
export const tubo=(p,m,pts,r=.05,n=40)=>add(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(q=>new T.Vector3(...q))),n,r,10),m);
export const grupo=(p,x=0,y=0,z=0,ry=0)=>{const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;p?.add(g);return g};
export function texto(p,s,{h=.5,cor='#fff',fundo=null,borda='#1d1a22',x=0,y=0,z=0,fonte='900 110px Poppins',brilho=0,larg=0}={}){
 const L=String(s).split('\n');const c0=tela(4,4,()=>{}).getContext('2d');c0.font=fonte;const W=Math.max(larg,...L.map(l=>c0.measureText(l).width))+80,H=L.length*130+50;
 const c=tela(Math.ceil(W),H,(g)=>{if(fundo){g.fillStyle=fundo;g.fillRect(0,0,W,H)}g.font=fonte;g.textAlign='center';g.textBaseline='middle';L.forEach((l,i)=>{if(borda&&!fundo){g.lineJoin='round';g.lineWidth=26;g.strokeStyle=borda;g.strokeText(l,W/2,95+i*130)}g.fillStyle=cor;g.fillText(l,W/2,95+i*130)})});
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const m=new T.MeshStandardMaterial({map:t,transparent:!fundo,alphaTest:fundo?0:.05,roughness:.7,emissive:brilho?'#fff':'#000',emissiveMap:brilho?t:null,emissiveIntensity:brilho});
 const o=new T.Mesh(new T.PlaneGeometry(h*L.length*W/H,h*L.length),m);o.position.set(x,y,z);p?.add(o);return o}

// ---------- clima: sol, céu, névoa e cor de cada momento ----------
export const CLIMA={
 dia:{topo:'#2f8fe8',hor:'#c9ecff',sol:'#fff1d6',si:3.3,amb:'#cfe6ff',chao:'#9bbf74',ai:1.25,dir:[7,12,8],nev:'#cfeaff',nd:[45,150],exp:1.0,sat:1.14,quente:.03},
 manha:{topo:'#5fb0f0',hor:'#ffe9c4',sol:'#ffe2a8',si:3.6,amb:'#dfe9ff',chao:'#d8b88a',ai:1.05,dir:[-9,7,6],nev:'#ffeccb',nd:[40,130],exp:1.02,sat:1.12,quente:.07},
 tarde:{topo:'#5a5fc0',hor:'#ff9d5c',sol:'#ffab62',si:4.0,amb:'#c9a6e6',chao:'#c98a5a',ai:.95,dir:[-10,5,3],nev:'#ffb07a',nd:[28,120],exp:1.0,sat:1.2,quente:.10},
 noite:{topo:'#0b1236',hor:'#33459a',sol:'#8fb2ff',si:1.35,amb:'#5a72c8',chao:'#2a2f55',ai:.85,dir:[-6,12,6],nev:'#26357c',nd:[25,110],exp:1.12,sat:1.14,quente:-.02,estrelas:1},
 breu:{topo:'#04071a',hor:'#141c45',sol:'#6d8de0',si:.75,amb:'#33457f',chao:'#141a35',ai:.6,dir:[-5,12,4],nev:'#0c1433',nd:[18,80],exp:1.15,sat:1.05,quente:-.03,estrelas:1.4},
 chuva:{topo:'#54647a',hor:'#93a4b5',sol:'#cfdcf0',si:1.3,amb:'#a9bcd6',chao:'#6f7f78',ai:1.35,dir:[4,12,6],nev:'#8d9eb0',nd:[14,70],exp:.98,sat:.92,quente:-.03},
 sepia:{topo:'#c9a878',hor:'#f0d9ae',sol:'#ffd9a0',si:3.0,amb:'#e6cfa6',chao:'#a98a5e',ai:1.1,dir:[-8,8,6],nev:'#ecd2a2',nd:[20,90],exp:1.0,sat:.42,quente:.14},
 // terror (26/12): 'terror' = noite fria esverdeada com névoa; 'sinistro' = dia estranho, desbotado; 'cova' = fundo da terra
 terror:{topo:'#04080d',hor:'#24484a',sol:'#a8e0d0',si:1.25,amb:'#4a7472',chao:'#12241f',ai:.72,dir:[-7,9,-3],nev:'#1b3a3a',nd:[14,70],exp:1.18,sat:.80,quente:-.045,estrelas:.5,vin:1.15,grao:.045},
 sinistro:{topo:'#54707c',hor:'#e2d3a4',sol:'#ffe0a6',si:2.7,amb:'#b4c4c2',chao:'#7a7458',ai:.95,dir:[8,7,6],nev:'#c2c0a4',nd:[30,120],exp:1.0,sat:.86,quente:.035,vin:.85,grao:.03},
 cova:{topo:'#020308',hor:'#0c1420',sol:'#7fa8d0',si:.55,amb:'#35506a',chao:'#161220',ai:.62,dir:[-4,12,5],nev:'#0c1822',nd:[16,60],exp:1.2,sat:.88,quente:-.02,estrelas:.01,vin:1.2,grao:.05},
 terrordentro:{topo:'#04080d',hor:'#1b3436',sol:'#9ad0c8',si:.9,amb:'#486a6c',chao:'#241c20',ai:.62,dir:[6,8,7],nev:'#16282a',nd:[40,140],exp:1.15,sat:.82,quente:-.03,estrelas:.4,vin:1.15,grao:.045},
 dentro:{topo:'#ffd9a8',hor:'#ffe9cc',sol:'#ffdca8',si:2.5,amb:'#ffe6cc',chao:'#b98a66',ai:1.1,dir:[5,9,9],nev:'#ffe2c0',nd:[60,200],exp:1.0,sat:1.12,quente:.05},
 dentronoite:{topo:'#1a2250',hor:'#3a4a8a',sol:'#9ab4ff',si:1.1,amb:'#6c7cc4',chao:'#3a3560',ai:.8,dir:[5,9,8],nev:'#2a3568',nd:[60,200],exp:1.12,sat:1.1,quente:0},
};
export function cena(clima='dia',{raio=11,foco=[0,2,0],nuvens=true,extra={}}={}){const K={...CLIMA[clima],...extra},s=new T.Scene();s.userData.K=K;
 s.fog=new T.Fog(K.nev,...K.nd);
 const ceu=new T.Mesh(geo('ceu',()=>new T.SphereGeometry(300,32,20)),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color(K.topo)},b:{value:new T.Color(K.hor)},t:{value:0},e:{value:K.estrelas||0},sd:{value:new T.Vector3(...K.dir).normalize()},sc:{value:new T.Color(K.sol)}},
  vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 p;uniform vec3 a,b,sd,sc;uniform float t,e;float h(vec3 q){return fract(sin(dot(q,vec3(12.98,78.2,37.7)))*43758.5);}
  void main(){vec3 d=normalize(p);float y=clamp(d.y*1.5+.04,0.,1.);vec3 c=mix(b,a,pow(y,.62));vec3 g=floor(d*95.);float r=h(g);vec3 f=fract(d*95.)-.5;if(e>0.&&r>.985&&d.y>0.)c+=e*smoothstep(.3,.0,length(f))*(.6+.4*sin(t*2.+r*900.))*1.3;c+=sc*pow(max(dot(d,sd),0.),40.)*.25*(1.-min(e,1.));float l=dot(c,vec3(.33));gl_FragColor=vec4(max(vec3(0.),mix(vec3(l),c,1.22))*1.12,1.);}`}));
 s.add(ceu);s.userData.ceu=ceu;
 const h=new T.HemisphereLight(K.amb,K.chao,K.ai*1.02);s.add(h);const d=new T.DirectionalLight(K.sol,K.si*.74);d.castShadow=true;d.shadow.mapSize.set(2048,2048);const q=d.shadow.camera;q.left=q.bottom=-raio;q.right=q.top=raio;q.near=1;q.far=70;d.shadow.bias=-.0006;d.shadow.normalBias=.035;d.shadow.radius=3.2;
 s.userData.sol=d;s.userData.hemi=h;s.mirar=(x,y,z)=>{d.target.position.set(x,y,z);d.position.set(x+K.dir[0]*2,y+K.dir[1]*2,z+K.dir[2]*2)};s.add(d,d.target);s.mirar(...foco);
 const contra=new T.DirectionalLight(K.estrelas?'#6f8dff':'#bfe0ff',K.estrelas?.7:.55);contra.position.set(-K.dir[0],K.dir[1]*.6,-K.dir[2]*1.3);s.add(contra);
 s.ticks=[(t)=>ceu.material.uniforms.t.value=t];if(nuvens&&!K.estrelas)s.ticks.push(nuvensDe(s,K));
 s.environment=s.environmentIntensity=undefined;s.background=null;s.anima=t=>s.ticks.forEach(f=>f(t));return s}
function nuvensDe(s,K){const r=sorteio(5),N=[],m=new T.MeshStandardMaterial({color:'#fff',roughness:1,emissive:K.hor,emissiveIntensity:.42,fog:false});for(let i=0;i<13;i++){const g=grupo(s,r.entre(-75,75),r.entre(20,42),r.entre(-95,-55));for(let k=0;k<6;k++){const o=bola(g,m,1,(k-2.5)*3+r()*1.5,r()*2,r()*3,r.entre(2.4,4.2),r.entre(1.6,3),2.6);o.castShadow=o.receiveShadow=false}bloco(g,m,17,1.8,5,0,-1.6,0,.8).castShadow=false;g.scale.setScalar(r.entre(.55,1.15));N.push([g,g.position.x])}return t=>N.forEach(([g,x],i)=>g.position.x=x+t*(.35+.05*(i%4)))}
export function lampadaLuz(p,cor='#ffc46b',i=30,dist=16,x=0,y=0,z=0,sombra=false){const l=new T.PointLight(cor,i,dist,1.7);l.position.set(x,y,z);if(sombra){l.castShadow=true;l.shadow.mapSize.set(512,512);l.shadow.bias=-.004;l.shadow.radius=4}p.add(l);return l}

// ---------- câmera ----------
export class Camera{constructor(deit,pe){this.k=deit?1.2:pe?1.62:1.34;this.cine=deit||pe?1:0;this.c=new T.PerspectiveCamera(38,deit?16/9:9/16,.1,600);this.foco=0;this.abre=0;this.borrao=[0,0];this.exp=1}
 // de/para: {p:[x,y,z], a:[x,y,z], f:fov, r:giro}  k = 0..1; mao = tremido de câmera na mão
 faz(t,k,A,B=A,{mao=1,foco=null,abre=.55}={}){const m=(u,v)=>u.map((n,i)=>lerp(n,v[i],k)),p=m(A.p,B.p),a=m(A.a,B.a);const h=.018*mao;p[0]+=h*ruido(t*.9,1)*3;p[1]+=h*ruido(t*.8,2)*3;a[0]+=h*ruido(t*.7,3)*2.4;a[1]+=h*ruido(t*.75,4)*2.4;
  this.c.position.set(...p);this.c.up.set(0,1,0);this.c.lookAt(...a);this.c.rotateZ(lerp(A.r||0,B.r||0,k)+h*.12*ruido(t*.5,6));this.c.fov=this.k*lerp(A.f||38,B.f||38,k);this.c.updateProjectionMatrix();const f=foco||a;this.foco=Math.hypot(p[0]-f[0],p[1]-f[1],p[2]-f[2]);this.abre=abre;this.borrao=[0,0];this.exp=1;return this}
 bate(t,amp=.25){if(t>0&&t<.7){const k=amp*Math.exp(-t*7);this.c.position.x+=k*S(t*61)*.6;this.c.position.y+=k*C(t*53);this.c.rotateZ(k*.05*S(t*47))}return this}}

// ---------- pintor: cena -> quadro com acabamento ----------
export class Pintor{constructor(w,h){this.w=w;this.h=h;const r=this.r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});r.setPixelRatio(1);r.setSize(w,h,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.NoToneMapping;r.info.autoReset=true;
 const pm=new T.PMREMGenerator(r);this.env=pm.fromScene(new RoomEnvironment(),.04).texture;
 const op={type:T.HalfFloatType,depthBuffer:false};this.A=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:4,depthTexture:new T.DepthTexture(w,h,T.UnsignedIntType)});
 const m=(k)=>new T.WebGLRenderTarget(Math.round(w/k),Math.round(h/k),op);this.AO=m(2);this.AO2=m(2);this.B1=m(4);this.B2=m(4);this.D1=m(10);this.D2=m(10);this.F1=m(8);this.F2=m(8);
 this.cq=new T.OrthographicCamera(-1,1,1,-1,0,1);this.sq=new T.Scene();this.q=new T.Mesh(new T.PlaneGeometry(2,2));this.sq.add(this.q);
 const V='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',sh=(f,un)=>new T.ShaderMaterial({vertexShader:V,fragmentShader:'varying vec2 u;'+f,uniforms:un,depthTest:false,depthWrite:false}),U=v=>({value:v});
 const Z='uniform sampler2D z;uniform vec2 nf;float L(vec2 p){float d=texture2D(z,p).x;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}';
 this.mao=sh(Z+`uniform vec2 px;uniform float ta;vec3 P(vec2 p){float d=L(p);return vec3((p*2.-1.)*vec2(ta*px.y/px.x,ta)*d,-d);}
 void main(){vec3 p=P(u);if(-p.z>90.){gl_FragColor=vec4(1.);return;}vec3 n=normalize(cross(dFdx(p),dFdy(p)));float a=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)*6.28,o=0.;float R=.75/(ta*-p.z);for(int i=0;i<12;i++){float f=(float(i)+.5)/12.,g=a+float(i)*2.4;vec2 k=vec2(cos(g)*px.y/px.x,sin(g))*R*f*.5;vec3 v=P(u+k)-p;float l=dot(v,v);o+=max(0.,dot(v,n)-.02*-p.z*.05)/(l+.02)*step(l,1.6);}gl_FragColor=vec4(clamp(1.-o*.16,0.,1.));}`,{z:U(null),nf:U(new T.Vector2()),px:U(new T.Vector2(w,h)),ta:U(1)});
 this.mb=sh('uniform sampler2D c;uniform vec2 d;void main(){vec4 s=texture2D(c,u)*.227;s+=(texture2D(c,u+d*1.38)+texture2D(c,u-d*1.38))*.316;s+=(texture2D(c,u+d*3.23)+texture2D(c,u-d*3.23))*.0703;gl_FragColor=s;}',{c:U(null),d:U(new T.Vector2())});
 this.mt=sh('uniform sampler2D c;void main(){vec3 s=texture2D(c,u).rgb;float l=max(s.r,max(s.g,s.b));gl_FragColor=vec4(min(s*smoothstep(.95,1.8,l),6.),1.);}',{c:U(null)});
 this.mf=sh(Z+`uniform sampler2D c,ao,b1,b2,fl;uniform float ci;uniform vec2 px,bo;uniform float fo,ab,ex,sat,qu,t,br,neg,vin,gr;vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float coc(float d){return clamp(abs(d-fo)/d*ab*1.9-.05,0.,1.);}
 void main(){float d=L(u),k=coc(d);vec3 s=texture2D(c,u).rgb;if(ci>.5){vec2 e=(u-.5)*dot(u-.5,u-.5)*.011;s.r=texture2D(c,u+e).r;s.b=texture2D(c,u-e).b;}float w=1.;float R=k*px.x*.0165;if(length(bo)>.001){for(int i=1;i<14;i++){s+=texture2D(c,u+bo*(float(i)/13.-.5)).rgb;w+=1.;}}
 else if(R>.7){for(int i=0;i<30;i++){float f=sqrt((float(i)+.5)/30.),g=float(i)*2.39996;vec2 q=u+vec2(cos(g),sin(g))*f*R/px;float dq=L(q),kq=coc(dq);float e=dq>=d-.4?1.:smoothstep(.0,.6,kq/max(k,.01));e=max(e*step(.04,kq+(dq>d?0.:0.)),.02);vec3 cc=min(texture2D(c,q).rgb,vec3(5.));s+=cc*e;w+=e;}}
 s/=w;float o=(texture2D(ao,u+vec2(.7)/px).x+texture2D(ao,u-vec2(.7)/px).x+texture2D(ao,u+vec2(.7,-.7)/px).x)/3.;s*=mix(vec3(.42,.36,.5),vec3(1.),mix(o,1.,k*.7));
 if(ci>.5)s+=texture2D(fl,u).rgb*vec3(.55,.8,1.35)*.34;s+=texture2D(b1,u).rgb*.34*br+texture2D(b2,u).rgb*.42*br;s*=ex*.92;{float m=max(s.r,max(s.g,s.b))+1e-4;s=mix(aces(s),aces(vec3(m)).x*pow(s/m,vec3(.92)),.55);}s=pow(s,vec3(1./2.2));float l=dot(s,vec3(.3,.59,.11));s=mix(vec3(l),s,sat);s+=qu*vec3(.55,.12,-.5)*(1.-abs(l*2.-1.)*.5);s=mix(s,s*s*(3.-2.*s),.22);
 vec2 v=u-.5;s*=max(0.,1.-dot(v,v)*vin);s+=(fract(sin(dot(gl_FragCoord.xy+t*61.,vec2(12.98,78.23)))*43758.5)-.5)*gr;s=mix(s,vec3(1.),br>9.?1.:0.);s*=1.-neg;gl_FragColor=vec4(s,1.);}`,{z:U(null),nf:U(new T.Vector2()),c:U(null),ao:U(null),b1:U(null),b2:U(null),fl:U(null),ci:U(0),px:U(new T.Vector2(w,h)),bo:U(new T.Vector2()),fo:U(10),ab:U(.5),ex:U(1),sat:U(1),qu:U(0),t:U(0),br:U(1),neg:U(0),vin:U(.44),gr:U(.018)})}
 passa(m,alvo){this.q.material=m;this.r.setRenderTarget(alvo);this.r.render(this.sq,this.cq)}
 pinta(s,cam,t){const r=this.r,c=cam.c,K=s.userData.K;s.environment=this.env;s.environmentIntensity=K.estrelas?.20:.30;s.userData.ceu.position.copy(c.position);r.setRenderTarget(this.A);r.clear();r.render(s,c);
  const nf=new T.Vector2(c.near,c.far),z=this.A.depthTexture;let u=this.mao.uniforms;u.z.value=z;u.nf.value=nf;u.ta.value=Math.tan(c.fov*PI/360);this.passa(this.mao,this.AO);
  this.mb.uniforms.c.value=this.AO.texture;this.mb.uniforms.d.value.set(2/this.w,0);this.passa(this.mb,this.AO2);this.mb.uniforms.c.value=this.AO2.texture;this.mb.uniforms.d.value.set(0,2/this.h);this.passa(this.mb,this.AO);
  this.mt.uniforms.c.value=this.A.texture;this.passa(this.mt,this.B1);const bl=(a,b,k)=>{const x=this.mb.uniforms;x.c.value=a.texture;x.d.value.set(k/this.w,0);this.passa(this.mb,b);x.c.value=b.texture;x.d.value.set(0,k/this.h);this.passa(this.mb,a)};bl(this.B1,this.B2,5);
  this.mb.uniforms.c.value=this.B1.texture;this.mb.uniforms.d.value.set(0,0);this.passa(this.mb,this.D1);bl(this.D1,this.D2,11);bl(this.D1,this.D2,17);
  if(cam.cine){const x=this.mb.uniforms;let a=this.B1,b=this.F1;for(const k of[7,16,34,60]){x.c.value=a.texture;x.d.value.set(k/this.w,0);this.passa(this.mb,b);a=b;b=b===this.F1?this.F2:this.F1}this.mf.uniforms.fl.value=a.texture}this.mf.uniforms.ci.value=cam.cine||0;u=this.mf.uniforms;u.z.value=z;u.nf.value=nf;u.c.value=this.A.texture;u.ao.value=this.AO.texture;u.b1.value=this.B1.texture;u.b2.value=this.D1.texture;u.fo.value=cam.foco;u.ab.value=cam.abre;u.bo.value.set(...cam.borrao);u.ex.value=K.exp*cam.exp;u.sat.value=K.sat*(cam.sat??1);u.qu.value=K.quente;u.t.value=t%7;u.neg.value=cam.preto||0;u.vin.value=K.vin||.44;u.gr.value=K.grao||.018;this.passa(this.mf,null)}}
