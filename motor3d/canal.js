// CANAL (01/01/2027, "O canal que ninguém sabe quem é" e "Todo mundo grava Nesta cidade"): a cidade onde todo mundo grava vídeo.
// celular (tela que muda: texto, AO VIVO, contador), tripe (celular no tripé), celularMao (o boneco segura o celular gravando),
// cadeiraBalanco (balança sozinha), lanterna (com facho de luz), sapo + chuvaSapos, guardaChuva, boloAndares, estatuaCoberta,
// ponteCai (ponte que desaba em pedaços), relogioDentro (LUGAR: a sala atrás do mostrador gigante da torre, com engrenagens, pêndulo e boca de engrenagem que fala),
// paoGigante (pão do tamanho de um carro), samambaia (esconderijo da dona Filó), ventiladorTeto, palco (com microfone e cortina), oculosEscuros, paoFoguete.
import {T,S,C,PI,lerp,clamp,mat,luzm,bloco,cil,bola,tubo,grupo,texto,tela,lampadaLuz} from './nucleo.js';
import * as E from './cenarios.js';

// ---------- CELULAR com tela viva ----------
// tela(linhas,{fundo,cor,aovivo,rec,num}) redesenha. linhas = 'texto\ncom quebra'
export function celular(p,{s=1,cor='#2a2633',fundo='#1d2a44'}={}){const g=grupo(p);g.scale.setScalar(s);
 bloco(g,mat(cor,{metalness:.35,roughness:.35}),.62,1.18,.08,0,-.59,0,.06);
 const cv=document.createElement('canvas');cv.width=256;cv.height=480;const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;
 const sc=new T.Mesh(new T.PlaneGeometry(.54,1.02),new T.MeshBasicMaterial({map:tx,toneMapped:false}));sc.position.set(0,0,.045);g.add(sc);
 const bri=new T.PointLight('#bcd4ff',0,2.2);bri.position.set(0,0,.5);g.add(bri);
 let ult='';
 g.userData.tela=(txt='',o={})=>{const k=txt+JSON.stringify(o);if(k==ult)return;ult=k;const x=cv.getContext('2d');const w=256,h=480;
  const gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,o.fundo||fundo);gr.addColorStop(1,o.fundo2||'#0c1020');x.fillStyle=gr;x.fillRect(0,0,w,h);
  if(o.cena){x.fillStyle=o.cena;x.fillRect(0,h*.55,w,h*.45);x.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<6;i++)x.fillRect(20+i*38,h*.42-((i*37)%60),26,h*.13+((i*37)%60))}
  if(o.rec||o.aovivo){x.fillStyle='#ff2d3d';x.beginPath();x.roundRect(14,16,o.aovivo?120:70,40,10);x.fill();x.fillStyle='#fff';x.font='900 26px Poppins';x.fillText(o.aovivo?'AO VIVO':'REC',26,46)}
  if(o.num){x.fillStyle='rgba(0,0,0,.45)';x.beginPath();x.roundRect(w-118,16,104,40,10);x.fill();x.fillStyle='#fff';x.font='800 22px Poppins';x.fillText('👁 '+o.num,w-110,44)}
  x.fillStyle=o.cor||'#fff';x.textAlign='center';const ls=txt.split('\n');const fs=o.fs||34;x.font=`900 ${fs}px Poppins`;ls.forEach((l,i)=>x.fillText(l,w/2,h/2-(ls.length-1)*fs*.6+i*fs*1.2));x.textAlign='left';
  if(o.play){x.fillStyle='rgba(255,255,255,.9)';x.beginPath();x.moveTo(w/2-26,h*.78-30);x.lineTo(w/2+30,h*.78);x.lineTo(w/2-26,h*.78+30);x.fill()}
  tx.needsUpdate=true};
 g.userData.luz=(i)=>{bri.intensity=i};g.userData.tela('');return g}
// CELULAR NO TRIPÉ
export function tripe(p,{s=1,h=3.2}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#2c2a33',{metalness:.5,roughness:.4});
 for(let i=0;i<3;i++){const a=i*PI*2/3,pe=grupo(g,0,h,0);pe.rotation.y=a;const t=cil(pe,m,.04,.05,h*1.04,0,0,0,8);t.rotation.x=PI;t.position.set(0,0,0);pe.rotation.z=.24;pe.rotation.order='YXZ'}
 cil(g,m,.07,.07,.9,0,h-.2,0,8);const ce=celular(g,{s:1.25});ce.rotation.y=0;ce.position.set(0,h+1.15,0);g.userData.cel=ce;
 const lu=bola(g,luzm('#ff2d3d',3),.05,.32,h+1.28,-.06);g.userData.rec=(t)=>{lu.visible=(t%1)<.6};return g}
// O BONECO SEGURA O CELULAR NA FRENTE (gravando a si mesmo ou a cena)
export function celularMao(q,{s=.9,m='D',selfie=1}={}){const c=celular(null,{s});q.pega(c,m,0,-.42,.12,[selfie?.2:-.2,selfie?PI:0,0]);return c}
// CADEIRA DE BALANÇO que balança sozinha
export function cadeiraBalanco(p,{cor='#7a4a2a'}={}){const g=grupo(p),pv=grupo(g,0,0,0),m=mat('#fff',{t:`tabua|${cor}|#5e3820`,roughness:.85});
 for(const x of[-.75,.75]){const pts=[];for(let i=0;i<=12;i++){const a=(i/12-.5)*1.5;pts.push([x,.9-C(a)*.9+.05,S(a)*1.3])}tubo(pv,m,pts,.07,20);cil(pv,m,.06,.06,1.2,x,.22,.55,6);cil(pv,m,.06,.06,2.6,x,.22,-.55,6)}
 bloco(pv,m,1.7,.14,1.3,0,1.2,0,.04);for(let i=0;i<5;i++)bloco(pv,m,.16,1.7,.08,-.6+i*.3,1.35,-.62,.02);bloco(pv,m,1.7,.16,.12,0,2.95,-.62,.04);
 for(const x of[-.8,.8])bloco(pv,m,.14,.12,1.2,x,1.95,-.05,.03);bloco(pv,mat('#a8543a',{t:'tecido|#a8543a|#8a3a2a'}),1.4,.12,1.1,0,1.34,0,.04);
 g.userData.poe=(t,amp=.22)=>{pv.rotation.x=amp*S(t*3.1)};g.userData.pv=pv;return g}
// LANTERNA na mão, com facho de verdade
export function lanterna(p,{i=40}={}){const g=grupo(p);cil(g,mat('#ffcf3a',{roughness:.4}),.09,.12,.6,0,-.3,0,12);cil(g,mat('#dfe6ee',{metalness:.6,roughness:.3}),.15,.12,.12,0,.28,0,12);bola(g,luzm('#fff6d8',4),.11,0,.36,0,1,.4,1);
 const sl=new T.SpotLight('#fff1cc',i,40,.42,.5,1.2);sl.position.set(0,.4,0);const al=new T.Object3D();al.position.set(0,6,0);g.add(al);sl.target=al;g.add(sl);g.userData.sl=sl;
 const fa=new T.Mesh(new T.ConeGeometry(1.4,6,24,1,true),new T.MeshBasicMaterial({color:'#fff3c8',transparent:true,opacity:.09,depthWrite:false,side:T.DoubleSide}));fa.position.y=3.4;fa.rotation.x=PI;g.add(fa);g.userData.fa=fa;return g}
// SAPO e CHUVA DE SAPOS
export function sapo(p,{cor='#5fc04a',s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat(cor,{roughness:.5}),b=mat('#e8f4c0');bola(g,m,.42,0,.32,0,1.1,.75,1);bola(g,b,.32,0,.24,.16,1,.6,1);
 for(const x of[-.2,.2]){bola(g,m,.15,x,.62,.12);bola(g,mat('#fff'),.1,x,.68,.2);bola(g,mat('#1d1a22'),.055,x,.69,.28)}
 for(const x of[-.34,.34]){bola(g,m,.16,x,.12,-.12,1,.6,1.5);bola(g,m,.08,x*.9,.06,.32,1.4,.5,1)}bloco(g,mat('#2a4a1a'),.26,.03,.04,0,.36,.4,.01);return g}
export function chuvaSapos(s,{n=60,w=24,d=16,h=20,x=0,z=0,vel=9,cores=['#5fc04a','#3fa43a','#8ad04a','#c8d84a']}={}){const G=[];for(let i=0;i<n;i++){const q=sapo(s,{cor:cores[i%cores.length],s:.7+.4*Math.abs(S(i*3.3))});G.push(q)}
 const r=i=>{const v=S(i*127.1)*43758.5;return v-Math.floor(v)};
 return t=>G.forEach((q,i)=>{const T0=h/vel,u=(t+r(i)*T0)%(T0*1.25);const y=Math.max(0,h-u*vel);q.position.set(x+(r(i+9)-.5)*w,y,z+(r(i+3)-.5)*d);q.rotation.set(y>0?S(t*4+i)*1.2:0,i,y>0?C(t*3+i):0);if(y<=0){const k=(u*vel-h)/vel;q.position.y=Math.max(0,1.2*S(clamp(k*3)*PI));q.position.x+=k*3*(r(i+5)-.5)}})}
// GUARDA-CHUVA aberto (para o padeiro fazer live)
export function guardaChuva(p,{cor='#e0483e',cor2='#ffd23a',s=1}={}){const g=grupo(p);g.scale.setScalar(s);cil(g,mat('#3a3440'),.04,.04,2.4,0,0,0,6);
 for(let i=0;i<8;i++){const c=new T.Mesh(new T.ConeGeometry(1.5,.7,2,1,true,i*PI/4,PI/4),mat(i%2?cor:cor2,{side:T.DoubleSide,roughness:.6}));c.position.y=2.6;g.add(c)}tubo(g,mat('#3a3440'),[[0,0,0],[0,-.2,0],[.15,-.32,0],[.25,-.2,0]],.04,8);return g}
// BOLO DE TRÊS ANDARES
export function boloAndares(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const cs=['#fff1f4','#ffd6e2','#ffe9b8'];[1.5,1.1,.75].forEach((r,i)=>{cil(g,mat(cs[i]),r,r,.8,0,i*.82,0,32);cil(g,mat('#ff7aa8'),r*1.03,r*1.03,.12,0,i*.82+.72,0,32);for(let k=0;k<10;k++)bola(g,mat(['#e0304a','#ffd23a','#5ac0ff'][k%3]),.08,C(k*PI/5)*r*1.02,i*.82+.45,S(k*PI/5)*r*1.02)});
 bola(g,mat('#e0304a',{roughness:.3}),.2,0,2.66,0);cil(g,mat('#fff6d8'),.04,.04,.4,0,2.8,0,6);bola(g,luzm('#ffb03a',3),.06,0,3.25,0,1,1.6,1);return g}
// ESTÁTUA COBERTA NA PRAÇA (o prêmio): pedestal + pano
export function estatuaCoberta(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat('#fff',{t:'pedra|#d9d2c4|#c4bcae'}),2.4,1.6,2.4,0,0,0,.08);bloco(g,mat('#d9a23a',{metalness:.6,roughness:.3}),2.5,.16,2.5,0,1.6,0,.04);
 const pa=new T.Mesh(new T.ConeGeometry(1.1,3.6,9,1),mat('#c8323a',{roughness:.8}));pa.position.y=3.5;pa.castShadow=true;g.add(pa);bola(g,mat('#c8323a',{roughness:.8}),.6,0,5.2,0);
 const f=bloco(g,mat('#ffd23a'),.12,.6,1.4,0,3,1.04,.02);f.rotation.x=-.25;return g}
// PONTE QUE DESABA: poe(k) 0 inteira -> 1 caída (pedaços com queda e giro)
export function ponteCai(s,{w=30,z=0,y=4}={}){const g=grupo(s,0,0,z),m=mat('#fff',{t:'pedra|#a89a86|#8f8270',rx:3,ry:1}),g2=mat('#7a6a58');
 for(const x of[-w/2-3,w/2+3])bloco(g,m,6,y+.6,7,x,0,0,.1);
 const P=[];const n=10;for(let i=0;i<n;i++){const pc=grupo(g,-w/2+(i+.5)*w/n,y,0);bloco(pc,m,w/n-.08,.7,5,0,0,0,.05);for(const zz of[-2.3,2.3]){bloco(pc,g2,w/n-.1,.9,.25,0,.7,zz,.03)}P.push(pc)}
 const ag=bloco(s,mat('#3f8fd0',{roughness:.12,metalness:.1}),w+2,.1,160,0,.05,z-20,.01);
 g.userData.poe=(k)=>P.forEach((pc,i)=>{const d=Math.abs(i-(n-1)/2)/((n-1)/2),kk=clamp((k*1.3-(1-d)*.3)/1);pc.position.y=y-(y+1.2)*kk*kk;pc.rotation.set((i%2?1:-1)*.6*kk,0,(i-(n-1)/2)*.12*kk)});g.userData.poe(0);return g}
// O RELÓGIO POR DENTRO (lugar): sala atrás do mostrador gigante (vidro leitoso iluminado pela lua), engrenagens, pêndulo, vigas e a "boca" de engrenagem
export function relogioDentro(s,{R=6.4,luz=1}={}){const g=grupo(s,0,0,0),ma=mat('#fff',{t:'tabua|#6a4a32|#553a26',rx:4,ry:4,roughness:.9}),fe=mat('#b8863a',{metalness:.7,roughness:.35}),fe2=mat('#8a8a96',{metalness:.7,roughness:.4});
 bloco(g,ma,26,.3,20,0,-.3,-2,.05);bloco(g,mat('#fff',{t:'tijolo|#6a4a44|#5a3a36',rx:6,ry:5}),26,16,.6,0,0,-9.4,.05);for(const x of[-13,13])bloco(g,mat('#fff',{t:'tijolo|#6a4a44|#5a3a36',rx:5,ry:5}),.6,16,20,x,0,-2,.05);
 for(let i=0;i<5;i++)bloco(g,ma,.5,.5,20,-10+i*5,11.4,-2,.04);for(const x of[-11,11])bloco(g,ma,.5,12,.5,x,0,6,.04);
 // mostrador visto por trás (z=-9): disco claro, números ao contrário
 const md=grupo(g,0,R+1.2,-9.05);const dm=new T.Mesh(new T.CircleGeometry(R,64),new T.MeshBasicMaterial({color:'#e8eef8',toneMapped:true}));md.add(dm);
 const aro=new T.Mesh(new T.TorusGeometry(R,.3,10,64),fe);md.add(aro);for(let i=0;i<12;i++){const a=i*PI/6;const n=texto(md,String(((12-i)%12)||12),{h:.9,cor:'#3a3a4a',borda:null,x:S(a)*R*.8,y:C(a)*R*.8,z:.05,fonte:'900 110px Poppins'});n.scale.x=-1}
 const H=grupo(md,0,0,.3),M=grupo(md,0,0,.36);bloco(H,mat('#22202a'),.4,R*.5,.1,0,R*.22,0,.03);bloco(M,mat('#22202a'),.26,R*.8,.1,0,R*.38,0,.03);bola(md,fe,.5,0,0,.4);
 // luz da lua atrás do vidro
 const lu=new T.PointLight('#bcd0ff',luz*40,30);lu.position.set(0,R+1.2,-6);g.add(lu);
 // engrenagens
 const eng=(x,y,z,r,cor=fe)=>{const e=grupo(g,x,y,z);cil(e,cor,r,r,.4,0,-.2,0,32).rotation.x=PI/2;const n=Math.round(r*9);for(let i=0;i<n;i++){const d=bloco(e,cor,.32,.34,.36,0,0,0,.03);d.position.set(C(i/n*PI*2)*(r+.12),S(i/n*PI*2)*(r+.12),0);d.rotation.z=i/n*PI*2}cil(e,fe2,r*.25,r*.25,.6,0,-.3,0,16).rotation.x=PI/2;for(let i=0;i<4;i++){const b=bloco(e,cor,r*1.7,.22,.3,0,0,.05,.03);b.rotation.z=i*PI/4}return e};
 const G=[eng(-7,4,-6.6,2.2),eng(-4.1,2.2,-6.2,1.2,fe2),eng(7.2,3.6,-6.6,2.6),eng(4.3,6.6,-6.4,1.4,fe2),eng(-8.6,9.2,-6.8,1.6),eng(9,9.6,-6.8,1.2,fe2)];
 // pêndulo
 const pe=grupo(g,-9.6,R*2-1,-6.2);cil(pe,fe2,.06,.06,R*1.6,0,-R*1.6,0,6);cil(pe,fe,.9,.9,.2,0,-R*1.6-.2,0,32).rotation.x=PI/2;
 // a boca (duas engrenagens que abrem e fecham) e os olhos (furos de luz)
 const bo=grupo(g,0,R+1.2-2.6,-8.4);const lab=[bloco(bo,fe,3.2,.35,.4,0,.2,0,.08),bloco(bo,fe,3.2,.35,.4,0,-.2,0,.08)];
 const olhos=[-1.7,1.7].map(x=>bola(g,luzm('#ffe7a0',0),.38,x,R+1.2+1.4,-8.6,1,.75,.4));
 let par=0;g.userData={eng:G,md,lu,
  poe(t,{gira=1,fala=0,olho=0,hora=[11,59],pend=1}={}){G.forEach((e,i)=>{e.rotation.z=(i%2?-1:1)*t*gira*(.5/(1+i%3))});pe.rotation.z=pend*.28*S(t*2.4);
   const[h,m]=hora;H.rotation.z=-(h%12+m/60)/12*PI*2;M.rotation.z=-m/60*PI*2;lab[0].position.y=.2+.55*fala;lab[1].position.y=-.2-.55*fala;olhos.forEach(o=>{o.material.emissiveIntensity=olho*3;o.visible=olho>.02})}};
 return g}
// ---------------- peças do 18h ----------------
// PÃO DO TAMANHO DE UM CARRO (com rodinha de estacionado)
export function paoGigante(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#d89a4a',{roughness:.75}),cr=mat('#b8742e',{roughness:.8});bola(g,m,2.6,0,1.5,0,1.7,.6,.9);for(let i=0;i<4;i++){const c=bola(g,cr,.5,-2.4+i*1.6,2.85,0,.4,.12,1.4);c.rotation.y=.5}
 for(const x of[-2.6,2.6])for(const z of[-1.6,1.6]){const r=cil(g,mat('#22202a'),.42,.42,.3,x,.42,z,16);r.rotation.x=PI/2}return g}
// SAMAMBAIA enorme num vaso (esconderijo de canal dark)
export function samambaia(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);cil(g,mat('#c8643a',{roughness:.7}),.9,.7,1.4,0,0,0,18);const fo=mat('#4aa83a',{roughness:.7,side:T.DoubleSide});
 const F=[];for(let i=0;i<22;i++){const a=i*2.4,r=grupo(g,0,1.4,0);r.rotation.set(0,a,0);const f=grupo(r,0,0,0);f.rotation.x=-.4-.7*Math.abs(S(i*1.7));for(let k=0;k<9;k++){const l=bloco(f,fo,.9-k*.08,.03,.26,0,0,0,.01);l.position.set(0,.05,.3+k*.3);l.rotation.y=(k%2?1:-1)*.3}F.push(f)}
 g.userData.poe=(t,k=.1)=>F.forEach((f,i)=>{f.rotation.z=k*S(t*2+i)});return g}
// VENTILADOR DE TETO
export function ventiladorTeto(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);cil(g,mat('#d8d0c0'),.08,.08,1,0,-1,0,8);const h=grupo(g,0,-1.1,0);cil(h,mat('#e8e0d0'),.35,.4,.4,0,-.2,0,16);for(let i=0;i<4;i++){const b=bloco(h,mat('#fff',{t:'tabua|#a8743f|#8a5a30'}),2.2,.05,.5,1.3,-.05,0,.02);const k=grupo(h);k.rotation.y=i*PI/2;k.add(b)}
 bola(h,luzm('#fff0c8',1),.2,0,-.45,0);g.userData.poe=t=>{h.rotation.y=t*3.2};return g}
// PALCO da praça com microfone e cortina vermelha
export function palco(p,{w=12}={}){const g=grupo(p);bloco(g,mat('#fff',{t:'tabua|#7a4a2a|#5e3820',rx:4}),w,1.4,6,0,0,0,.06);bloco(g,mat('#e0483e'),w+.2,.3,.2,0,1.2,3,.02);
 for(const x of[-w/2,w/2]){bloco(g,mat('#8a1a2a',{t:'tecido|#a8243a|#8a1a2a',rx:1,ry:4}),2,8,.4,x-(x>0?1:-1)*.6,1.4,-2.4,.05)}bloco(g,mat('#a8243a',{t:'tecido|#a8243a|#8a1a2a',rx:4,ry:1}),w+2,1.4,.4,0,8.8,-2.4,.05);
 const mi=grupo(g,0,1.4,1.4);cil(mi,mat('#2a2630',{metalness:.5}),.05,.05,3.2,0,0,0,8);cil(mi,mat('#2a2630'),.5,.5,.08,0,0,0,16);bola(mi,mat('#9a9aa8',{metalness:.7,roughness:.3}),.2,0,3.3,0,1,1.3,1);g.userData.mic=mi;
 for(let i=0;i<5;i++){const l=lampadaLuz(g,['#ffd23a','#ff6a8a','#6ad0ff','#ffd23a','#ff6a8a'][i],8,14,-w/2+1+i*(w-2)/4,9.6,1);bola(g,luzm('#fff6d8',3),.25,-w/2+1+i*(w-2)/4,9.6,-1.6)}return g}
// ÓCULOS ESCUROS na cabeça de um boneco (ou da vaca: passe o grupo da cabeça e a altura)
export function oculosEscuros(cab,{y=.62,z=.86,w=1}={}){const g=grupo(cab,0,y,z);g.scale.setScalar(w);const m=mat('#14121a',{metalness:.5,roughness:.15});for(const x of[-.32,.32])bloco(g,m,.5,.32,.06,x,0,0,.08);bloco(g,m,.25,.06,.05,0,.08,0,.02);for(const x of[-.6,.6])bloco(g,m,.04,.05,.5,x,.08,-.26,.01);return g}
// PÃO-FOGUETE: baguete com aletas e fogo; poe(t,exp) exp 0..1 explode em fatias
export function paoFoguete(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#d89a4a',{roughness:.75});const F=[];for(let i=0;i<8;i++){const f=grupo(g,0,.4+i*.5,0);cil(f,m,.55,.55,.48,0,0,0,18);cil(f,mat('#f4e2b8'),.5,.5,.5,0,0,0,18);F.push(f)}
 const ponta=new T.Mesh(new T.ConeGeometry(.55,1.1,18),m);ponta.position.y=4.6;g.add(ponta);for(let i=0;i<3;i++){const a=bloco(g,mat('#e0483e'),.08,1,.8,0,0,0,.02);a.position.set(C(i*PI*2/3)*.6,.3,S(i*PI*2/3)*.6);a.rotation.y=-i*PI*2/3}
 const fo=new T.Mesh(new T.ConeGeometry(.45,1.6,12),new T.MeshBasicMaterial({color:'#ffb03a',transparent:true,opacity:.85}));fo.position.y=-.6;fo.rotation.x=PI;g.add(fo);const fl=new T.PointLight('#ffa03a',10,8);fl.position.y=-.8;g.add(fl);
 g.userData.poe=(t,ex=0)=>{fo.scale.set(1,1+.3*S(t*30),1);fo.visible=ex<.05;fl.intensity=ex<.05?10:0;ponta.visible=ex<.05;F.forEach((f,i)=>{const a=i*2.4;f.position.set(C(a)*ex*6,.4+i*.5+ex*(3-i*.2)-ex*ex*4,S(a)*ex*6);f.rotation.set(ex*(i+1)*1.3,0,ex*S(i)*2)})};return g}
// TELINHAS: um celular aceso na frente de cada pessoa do povinho (use povinho com bracos:2). P = retorno do povinho
export function telinhas(s,P,{cor='#cfe0ff',y=1.62,fr=.95,alto=0}={}){const I=E.enxame(s,new T.BoxGeometry(.34,.58,.05),new T.MeshBasicMaterial({color:new T.Color(cor).multiplyScalar(1.6),toneMapped:false}),P.length,(i,t,o)=>{const q=P[i];o.x=q.x+S(q.a)*fr*q.k;o.z=q.z+C(q.a)*fr*q.k;o.y=q.y+(alto?2.9:y)*q.k+.02*S(t*3+i*2);o.ry=q.a;o.s=q.k});return I}
