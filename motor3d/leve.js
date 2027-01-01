// LEVE (02/01/2027, "Quem ri fica leve"): buracoCalcada (calçada rachada em volta de quem afunda), colher, gaita, piano, comoda (gaveta que abre sozinha),
// lencoRoxo (dança no ar), pedrinhas (as pedras do bolso, pulam feito pipoca), bolhasRiso (criatura: bolhinhas de risada com carinha que sobem);
// lugares: ruaAmarela (calçada de ladrilho, casa amarela com varanda, vizinhos e morro atrás) e salaAmarela (a sala do seu Bené: piano, retrato, cômoda, janela)
import {T,S,C,PI,lerp,clamp,io,out,mola,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import * as E from '/cenarios.js';import * as W from '/panorama.js';
const rn=(i,k=1)=>{const v=S(i*127.1+k*311.7)*43758.5;return v-Math.floor(v)};
// CALÇADA RACHADA: anel de ladrilhos quebrados e levantados em volta do buraco. poe(k) 0 = fechado, 1 = buraco aberto
export function buracoCalcada(p,{r=1.2}={}){const g=grupo(p),m=mat('#fff',{t:'ladrilho|#d9d2c6|#cbc3b5',rx:1,ry:1}),esc=mat('#2a2220',{roughness:1});
 const fu=cil(g,esc,r,r,.02,0,.2,0,24);const Q=[...Array(14)].map((_,i)=>{const a=i/14*PI*2,b=bloco(g,m,.7,.14,.5,0,0,0,.02);b.userData.a=a;return b});
 const R=[...Array(10)].map((_,i)=>{const a=i/10*PI*2+.3,l=bloco(g,esc,.06,.02,.9+rn(i)*.8,0,.21,0,.005);l.rotation.y=-a;l.position.set(C(a)*(r+.5),.21,S(a)*(r+.5));return l});
 g.userData.poe=(k=1)=>{fu.scale.setScalar(Math.max(.01,k));Q.forEach((b,i)=>{const a=b.userData.a;b.position.set(C(a)*(r+.2)*k,.2+.1*k,S(a)*(r+.2)*k);b.rotation.set(S(a)*.5*k,-a,-C(a)*.5*k);b.visible=k>.05});R.forEach(l=>l.visible=k>.2)};g.userData.poe(1);return g}
// COLHER de sopa
export function colher(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const m=mat('#d8dce4',{metalness:.85,roughness:.2});cil(g,m,.05,.06,.9,0,0,0,8);bola(g,m,.18,0,.98,0,1,1.3,.45);return g}
// GAITA de boca (prata e madeira)
export function gaita(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);bloco(g,mat('#a8743f',{roughness:.6}),1,.22,.24,0,0,0,.02);bloco(g,mat('#d8dce4',{metalness:.85,roughness:.2}),1.04,.09,.26,0,.17,0,.02);bloco(g,mat('#d8dce4',{metalness:.85,roughness:.2}),1.04,.09,.26,0,-.05,0,.02);
 for(let i=0;i<10;i++)bloco(g,mat('#2a2220'),.05,.07,.02,-.42+i*.094,.06,.13,.005);return g}
// PIANO de armário com teclado e tampa
export function piano(p,{cor='#3a2418'}={}){const g=grupo(p),m=mat(cor,{roughness:.35,metalness:.1});bloco(g,m,4.2,3.4,1.2,0,0,0,.06);bloco(g,m,4.2,.3,1.9,0,2,.2,.04);bloco(g,mat('#f4f0e4'),3.8,.12,.5,0,2.3,.75,.01);
 for(let i=0;i<22;i++)bloco(g,mat('#1d1a22'),.08,.1,.3,-1.8+i*.17+(i%7==2||i%7==6?.5:0)*0,2.42,.68,.005).visible=i%7!=2&&i%7!=6;for(const x of[-1.9,1.9])bloco(g,m,.3,2,.5,x,0,.9,.02);
 bloco(g,m,4.3,.15,1.3,0,3.4,0,.03);return g}
// CÔMODA com gaveta de cima que abre: poe(k 0..1)
export function comoda(p,{cor='#8a5a30'}={}){const g=grupo(p),m=mat('#fff',{t:`tabua|${cor}|#6a4222`,roughness:.7});bloco(g,m,3,2.6,1.4,0,0,0,.05);for(let i=0;i<2;i++){bloco(g,m,2.7,.8,.08,0,.3+i*.95,.72,.02);bola(g,mat('#d8b24a',{metalness:.7}),.08,0,.7+i*.95,.8)}
 const gv=grupo(g,0,2.02,.35);bloco(gv,m,2.7,.5,1.3,0,0,0,.02);bloco(gv,mat('#e8dcc0'),2.5,.06,1.1,0,.38,-.05,.01);bola(gv,mat('#d8b24a',{metalness:.7}),.08,0,.25,.68);g.userData.gv=gv;g.userData.topo=2.6;
 g.userData.poe=(k=0)=>{gv.position.z=.35+k*.9};return g}
// LENÇO ROXO: pano que ondula; poe(t,voa 0..1) dobrado -> aberto e dançando
export function lencoRoxo(p,{s=1}={}){const g=grupo(p);g.scale.setScalar(s);const geo=new T.PlaneGeometry(1.2,1.2,10,10),m=new T.Mesh(geo,mat('#8a4fc8',{roughness:.6,side:T.DoubleSide}));g.add(m);
 const bo=new T.Mesh(new T.PlaneGeometry(1.24,1.24),mat('#ffd23a',{side:T.DoubleSide}));bo.position.z=-.005;m.add(bo);const P0=geo.attributes.position.array.slice();
 g.userData.poe=(t,v=1)=>{const a=geo.attributes.position;for(let i=0;i<a.count;i++){const x=P0[i*3],y=P0[i*3+1];a.setXYZ(i,x*(.35+.65*v),y*(.35+.65*v),v*(.22*S(x*4+t*5)+.16*C(y*3+t*4)))}a.needsUpdate=true;geo.computeVertexNormals();bo.visible=false};g.userData.poe(0,0);return g}
// PEDRINHAS do bolso: poe(t,t0) antes de t0 ficam na mão/bolso; depois pulam feito pipoca e caem
export function pedrinhas(p,{n=2,s=1}={}){const g=grupo(p),m=mat('#8a8c94',{roughness:.9});const Q=[...Array(n)].map((_,i)=>bola(g,i%2?m:mat('#a8a49c',{roughness:.9}),.22*s,0,0,0,1.1,.8,1));
 g.userData.poe=(t,t0=99)=>Q.forEach((q,i)=>{const u=t-t0-i*.08;if(u<0){q.position.set(i*.35*s-.15,0,0);return}const v=7+i*2,x=(i?1:-1)*1.4*u;q.position.set(x,v*u-13*u*u,.6*u);q.rotation.set(u*9,u*7,0)});return g}
// BOLHAS DE RISO (criatura): bolhinhas amarelas com olhinhos fechados e boca aberta que sobem e estouram
export function bolhasRiso(s,{n=14,x=0,y=3,z=0,r=2,h=6}={}){const g=grupo(s,x,y,z),Q=[...Array(n)].map((_,i)=>{const b=grupo(g),k=.22+.2*rn(i,3);bola(b,mat('#fff3a8',{roughness:.15,transparent:true,opacity:.85,emissive:'#ffd23a',emissiveIntensity:.35}),k,0,0,0);
 for(const a of[-1,1]){const o=new T.Mesh(new T.TorusGeometry(k*.18,k*.04,4,10,PI),mat('#2a1c22'));o.position.set(a*k*.35,k*.18,k*.92);b.add(o)}bola(b,mat('#c8304a'),k*.22,0,-k*.25,k*.9,1.3,1,.4);return b});
 g.userData.poe=(t,t0=0,on=1)=>Q.forEach((b,i)=>{const u=((t-t0)*.35+rn(i,1))%1;b.visible=on&&t>=t0;const a=rn(i,2)*PI*2;b.position.set(C(a)*r*(.3+u),u*h,S(a)*r*.5*(.3+u));b.scale.setScalar(S(PI*Math.min(1,u*1.3))*1.1+.01);b.rotation.y=-a*.2;b.lookAt?.(0,b.position.y,20)});return g}
// LUGAR: RUA DA CASA AMARELA (calçada de ladrilho, rua, casa amarela com varanda, vizinhos, postes, morro atrás)
export function ruaAmarela(s,{noite=0,sem=0}={}){W.encosta(s,{prefZ:-34,noite});E.chao(s,'grama|#86c95c|#6db548',60);bloco(s,mat('#fff',{t:'asfalto|#5a5a64|#4e4e58',rx:30,ry:2}),120,.08,7,0,0,9,.0);for(let i=0;i<14;i++)bloco(s,mat('#fff6de'),2,.1,.3,-40+i*6,.02,9,.0);
 bloco(s,mat('#fff',{t:'ladrilho|#d9d2c6|#cbc3b5',rx:40,ry:2}),120,.2,5,0,0,3.4,.0);bloco(s,mat('#bdb6a8'),120,.3,.3,0,0,5.9,.0);
 const ca=E.casa(s,0,-5,{cor:'#ffd23a',w:10,h:5.4,d:6,varanda:1});E.porta(s,0,0,-1.95,{cor:'#7a4526',w:1.8,h:3.4});E.janela(s,-3.2,2.5,-1.96,{});E.janela(s,3.2,2.5,-1.96,{});
 for(const[x,c]of[[-13,'#9ac4d4'],[13,'#f7b7cf'],[-25,'#b9a2d8'],[25,'#9ac4b4']]){E.casa(s,x,-6,{cor:c,w:8,h:4.6});}for(const x of[-7,7,-19,19])E.arvore(s,x,-1.6,{s:1.1,semente:Math.abs(x),tipo:x>0?'bola':'pinho'});
 for(const x of[-9,9])E.poste?.(s,x,5.4);for(let i=0;i<5;i++)E.flor(s,-4+i*2,-1.2,['#ffd23a','#ff6f91','#fff','#8a4fc8','#ff6f91'][i]);
 for(let i=0;i<4;i++){const c=E.carro?.(s,-46+i*26+(i>1?40:0),10.4,{cor:['#e0483e','#4aa8ff','#e0483e','#4aa8ff'][i],ry:PI/2});}return ca}
// LUGAR: SALA DO SEU BENÉ (paredes amarelinhas, piano com a gaita e o retrato, cômoda com o lenço, janela pra rua, tapete, poltrona)
export function salaAmarela(s,{noite=0}={}){E.quarto(s,{parede:'papel|#f4e2a0|#e8d088',jan:[2],noite,cort:'#8a4fc8'});const pi=piano(s);pi.position.set(-2.4,0,-4.6);const ga=gaita(s,{s:.9});ga.position.set(-2.9,3.62,-4.5);ga.rotation.y=.2;
 const rt=grupo(s,-1,3.55,-4.7);bloco(rt,mat('#d8b24a',{metalness:.6}),1.1,1.3,.1,0,0,0,.03);bloco(rt,mat('#f4e6d0'),.9,1.1,.02,0,.1,.06,.01);bola(rt,mat('#c98a5a'),.15,-.2,.78,.08,1,1,.3);bola(rt,mat('#5a3a2a'),.15,.2,.82,.08,1,1,.3);bloco(rt,mat('#8a4fc8'),.32,.42,.03,-.2,.22,.07,.01);bloco(rt,mat('#6a5a4a'),.32,.46,.03,.2,.24,.07,.01);bloco(rt,mat('#5a3a2a'),.34,.1,.03,-.2,.88,.08,.01);rt.rotation.x=-.1;
 const co=comoda(s);co.position.set(3.4,0,-4.4);const le=lencoRoxo(null,{s:.8});co.userData.gv.add(le);le.position.set(0,.45,0);le.rotation.x=-PI/2;
 E.tapete(s,0,1,6,4,'#8a4fc8','#ffd23a');E.planta?.(s,5.4,-3.6,1.2);lampadaLuz(s,'#ffe0a0',6,12,0,6,0);return{pi,ga,co,le,rt}}
