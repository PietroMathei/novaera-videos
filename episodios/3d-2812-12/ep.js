// O ESPELHO ATRASADO (parte 1) — Nesta Cidade 2812-12 — mistério / terror leve
// Peças novas: banheiro com espelho de verdade (sala espelhada atrás do vidro, que pode agir sozinha), penteadeira coberta, escova de dentes, bilhete, "o comprido" (vulto alto), chuva de peixe.
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,joga,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as F from '/festa.js';
export const GANCHO='';
export const CHAVES='espelho atrasa segundo reflexo depois pedra papel tesoura perde regra antes cobre nunca olha vó dez viu terça escova escovando parei continuou cuspiu sorriu sorrindo chão escorreguei frente sabia quarta guarda-chuva peixe quinta bolo banheiro sortudo hora tarde inteiro pior magro rasgado trás domingo vidro gritando som três não abre porta apagou alta vazio ninguém pano menina esperando olhos devagar dedo essa sou rangeu pedi olhar bateram';
const PIPO=ELENCO.pipo,VO=ELENCO.vo,P=[],p=(l,ini,f,o={})=>P.push({l,ini,f,...o});
const PIJ={...PIPO,roupa:'camisa',camisa:'#a9c8ee',estampa:'listra|#a9c8ee|#e6f0fc',camisa2:'#ffffff',calca:'#a9c8ee',estrela:0,sapato:'#f1ead8'};
const RASG={...PIJ,estampa:'listra|#7f93ad|#b9c6d6',calca:'#7f93ad',camisa:'#7f93ad'};
const MENINA={pele:'parda',cabelo:'trancas',cor:'castanho',olho:'#6a4a8a',roupa:'vestido',estampa:'bolinha|#8f6fd0|#c9b4f2',camisa:'#8f6fd0',camisa2:'#f3e9ff',sapato:'#5a4580',crianca:1,cilios:1,fita:'#b48bea',semente:44};
const via=(t,D,c,A,Z,o={})=>c.faz(t,io(t/D),A,Z,{abre:.4,...o});
const atr=(L0,d)=>L0.map(([a,b])=>[a+d,b]);
const semSombra=g=>{g.traverse(o=>{if(o.isMesh)o.castShadow=false});return g};

// ---------- banheiro (coordenadas locais: espelho em z=0, sala para +z) ----------
const BW=12,BD=11,BH=8.2,MX=2.3,MY0=2.8,MY1=6.6;
function banheiro(g,{noite=0}={}){
 const az=mat('#fff',{t:'ladrilho|#bfe3e0|#e4f4f1',rx:5,ry:3,roughness:.35}),az2=mat('#fff',{t:'ladrilho|#bfe3e0|#e4f4f1',rx:4,ry:3,roughness:.35});
 const pis=mat('#fff',{t:'ladrilho|#efe6d6|#8fb8c8',rx:5,ry:5,roughness:.3}),br=mat('#f6f3ec',{roughness:.25});
 bloco(g,pis,BW,.12,BD,0,-.12,BD/2,0);
 const W=[bloco(g,az,BW/2-MX,BH,.3,-(MX+(BW/2-MX)/2),0,-.15,0),bloco(g,az,BW/2-MX,BH,.3,MX+(BW/2-MX)/2,0,-.15,0),bloco(g,az,2*MX,MY0,.3,0,0,-.15,0),bloco(g,az,2*MX,BH-MY1,.3,0,MY1,-.15,0),
  bloco(g,az2,.3,BH,BD,-BW/2,0,BD/2,0),bloco(g,az2,.3,BH,BD,BW/2,0,BD/2,0),bloco(g,az,BW/2+1.6,BH,.3,-BW/4+.8-1.6,0,BD,0),bloco(g,az,1.4,BH,.3,BW/2-.7,0,BD,0),bloco(g,az,2.4,BH-5.6,.3,3.6,5.6,BD,0),bloco(g,mat('#f4f1ea'),BW,.2,BD,0,BH,BD/2,0)];
 W.forEach(w=>w.castShadow=false);
 for(const z of[.2])bloco(g,mat('#8fb8c8'),BW,.35,.08,0,1.9,z,.02);
 // porta aberta do banheiro e o corredor quente lá fora
 const dp=grupo(g,2.4,0,BD-.1);const pt=bloco(dp,mat('#fff',{t:'tabua|#c98a55|#ad7040',rx:1,ry:2}),2.3,5.5,.18,1.15,0,0,.05);dp.rotation.y=1.1;bola(dp,mat('#d9a23a',{metalness:.6,roughness:.3}),.14,2.0,2.7,.2);
 const co=grupo(g,3.6,0,BD);bloco(co,mat('#fff',{t:'tabua|#b07a48|#9a6638',rx:3,ry:3}),8,.1,8,0,-.1,4,0);bloco(co,mat('#fff',{t:'papel|#f3c48a|#e8b070',rx:3,ry:2}),8,BH,.3,0,0,6,0).castShadow=false;
 E.quadro(co,-1.6,4.4,5.8,{w:1.4,h:1.7});E.quadro(co,1.4,4.8,5.8,{w:1.1,h:1.3,cor:'#8a5a9a'});E.planta(co,2.6,4.8,1);lampadaLuz(co,'#ffb868',noite?16:10,12,0,6.5,3);bola(co,luzm('#ffd9a0',3),.32,0,7.2,3.5);
 // pia, torneira, copo com escovas
 bloco(g,mat('#fff',{t:'tabua|#eadcc4|#dcc8a8',rx:1,ry:1}),3.6,2.0,1.5,0,0,.8,.06);bloco(g,br,4.0,.28,1.8,0,2.0,.9,.1);
 const cuba=cil(g,mat('#e8f2f4',{roughness:.2}),1.1,.9,.12,0,2.2,1.0,24);
 const tn=grupo(g,0,2.28,.3);cil(tn,mat('#cfd8e0',{metalness:.8,roughness:.2}),.12,.12,.7,0,0,0,12);const bico=bloco(tn,mat('#cfd8e0',{metalness:.8,roughness:.2}),.22,.18,.7,0,.6,.3,.06);
 const copo=grupo(g,-1.4,2.28,.6);cil(copo,mat('#7fd0c8',{roughness:.3,transparent:true,opacity:.85}),.25,.21,.6,0,0,0,14);for(const[k,c]of[[0,'#ff8a2b'],[1,'#5a8fd0']]){const e=grupo(copo,-.06+.12*k,.3,0);e.rotation.z=.2-.4*k;bloco(e,mat(c),.08,.9,.08,0,0,0,.03);bloco(e,mat('#fff'),.1,.18,.14,0,.82,.04,.02)}
 bloco(g,mat('#f9e9a8',{roughness:.5}),.5,.18,.32,1.3,2.28,.55,.06);
 // moldura do espelho e luz em cima
 const mo=mat('#c9963f',{metalness:.55,roughness:.35});bloco(g,mo,2*MX+.5,.28,.24,0,MY0-.28,.04,.06);bloco(g,mo,2*MX+.5,.28,.24,0,MY1,.04,.06);bloco(g,mo,.26,MY1-MY0+.3,.24,-MX-.12,MY0-.14,.04,.06);bloco(g,mo,.26,MY1-MY0+.3,.24,MX+.12,MY0-.14,.04,.06);
 bola(g,luzm('#fff1d0',2.4),.24,-1.2,7.15,.35,1,1,1);bola(g,luzm('#fff1d0',2.4),.24,1.2,7.15,.35,1,1,1);bloco(g,mo,3.2,.16,.3,0,7.1,.15,.04);
 const luz=lampadaLuz(g,'#ffe6c0',noite?20:26,14,0,6.6,3.2);
 // toalha, box com cortina, privada, tapete, relógio, plantinha
 const tg=grupo(g,4.2,5.6,.18);cil(tg,mat('#cfd8e0',{metalness:.8,roughness:.2}),.06,.06,2.2,0,0,0,8).rotation.z=PI/2;const toalha=bloco(tg,mat('#fff',{t:'listra|#4fb89a|#7fd8bd',rx:2}),1.9,2.4,.14,0,-2.4,.0,.06);
 const cg=grupo(g,-4.4,0,3.6);cil(cg,mat('#cfd8e0',{metalness:.8}),.05,.05,4.6,0,7.4,0,8).rotation.x=PI/2;const cort=[];for(let i=0;i<7;i++){const q=bloco(cg,mat('#fff',{t:'listra|#ffd2a8|#fff4e6',rx:.5}),.12,6.9,.7,(i%2?.1:-.1),.45,-2.0+i*.66,.04);cort.push(q)}
 const pv=grupo(g,-3.2,0,1.2);bloco(pv,br,1.3,1.6,1.6,0,0,.3,.3);bloco(pv,br,1.6,.22,2.0,0,1.6,.4,.12);bloco(pv,br,1.5,1.6,.6,0,1.6,-.4,.12);
 E.tapete(g,0,3.6,3.6,2.4,'#5aa0d0','#bfe3ff');
 const rel=L.relogio(g,-1.8,6.4,BD-.18,.7,7,0);rel.rotation.y=PI;E.planta(g,4.4,1.2,.8,0);
 const banq=bloco(g,mat('#e0483e'),1.9,.7,1.2,0,0,3.0,.12);
 return {g,luz,toalha,cort,rel,copo,banq,porta:dp}}
// cena do banheiro: sala de verdade + sala espelhada atrás do vidro
function ban(cl='dentro',o={}){const s=cena(cl,{raio:12,foco:[0,3,-1],nuvens:false,extra:o.extra});s.userData.sol.intensity*=.35;
 const R=grupo(s,0,0,0),M=grupo(s,0,0,0);M.scale.z=-1;s.A=banheiro(R,o);s.Bm=banheiro(M,o);s.R=R;s.M=M;
 const vm=new T.MeshStandardMaterial({color:'#dff2ff',transparent:true,opacity:.07,roughness:.05,metalness:.2,depthWrite:false});const v=new T.Mesh(new T.PlaneGeometry(2*MX,MY1-MY0),vm);v.position.set(0,(MY0+MY1)/2,.03);R.add(v);s.vidro=vm;
 for(let i=0;i<5;i++){const r=new T.Mesh(new T.PlaneGeometry(.06,1.4+i*.2),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.07,depthWrite:false,fog:false}));r.position.set(-1.6+i*.4,MY1-1.1-i*.15,.04);r.rotation.z=.7;R.add(r)}
 const bm=new T.MeshBasicMaterial({color:'#03050a',transparent:true,opacity:0,depthWrite:false,fog:false});const bp=new T.Mesh(new T.PlaneGeometry(2*MX,MY1-MY0),bm);bp.position.set(0,(MY0+MY1)/2,-.02);R.add(bp);s.breu=bm;
 s.ticks.push(t=>{for(const a of[s.A,s.Bm])a.cort.forEach((q,i)=>q.rotation.y=.12*S(t*1.3+i)) ;s.A.toalha.rotation.x=.03*S(t*1.7);s.Bm.toalha.rotation.x=.03*S(t*1.7)});
 return s}
// boneco na sala real (R) ou na espelhada (M); Pipo no banquinho olhando o espelho
const PZ=3.0,PY=.7;
const noBanq=(q,t,o={})=>q.poe(t,{x:0,y:PY,z:PZ,ry:PI,...o});
// escova de dentes na mão
const escova=(cor='#ff8a2b')=>{const e=grupo(null);bloco(e,mat(cor),.09,1.0,.09,0,-.2,0,.03);bloco(e,mat('#fff'),.11,.22,.16,0,.72,.05,.02);return e};
const espuma=(q)=>{const g=grupo(q.cabeca,0,-.55,.8);for(let i=0;i<7;i++)bola(g,mat('#ffffff',{roughness:.3}),.14+.05*S(i*3),.35*S(i*2.2),.06*C(i*3),.04*i,1,1,1);return g};
// "o comprido": vulto alto e magro com olhinhos brancos
function comprido(p,k=1){const g=grupo(p),m=new T.MeshStandardMaterial({color:'#1c1f2a',roughness:.8});g.scale.setScalar(k);
 bloco(g,m,.9,6.4,.6,0,1.6,0,.3);bloco(g,m,1.1,1.5,.9,0,8.0,0,.45);for(const x of[-1,1]){const a=grupo(g,x*.6,7.6,0);bloco(a,m,.28,5.8,.28,0,-5.8,0,.12);a.rotation.z=x*.06;g.userData['b'+(x>0?'D':'E')]=a}
 for(const x of[-1,1])bloco(g,m,.34,2.0,.34,x*.25,0,0,.1);const O=[-1,1].map(x=>bola(g,luzm('#f4f8ff',6),.09,x*.24,8.8,.46,1,1.6,.5));g.userData.olhos=O;return g}
// penteadeira da vó com o espelho (sala espelhada também) e o pano
function quartoVo(cl='terrordentro',{pano=1,menina=0}={}){const s=cena(cl,{raio:12,foco:[0,3,-1],nuvens:false});s.userData.sol.intensity*=.4;
 const mont=(g,esp)=>{E.chao(g,'tabua|#a8744a|#8a5a34',1,0,5,BW,BD+2,0);const mp=mat('#fff',{t:'papel|#d9c2e8|#c9aedc',rx:3,ry:2,roughness:.95});
  const W2=[bloco(g,mp,BW/2-1.6,BH,.3,-(1.6+(BW/2-1.6)/2),0,-.15,0),bloco(g,mp,BW/2-1.6,BH,.3,1.6+(BW/2-1.6)/2,0,-.15,0),bloco(g,mp,3.2,.3,.3,0,0,-.15,0),bloco(g,mp,3.2,BH-7.4,.3,0,7.4,-.15,0),bloco(g,mp,.3,BH,BD,-BW/2,0,BD/2,0),bloco(g,mp,.3,BH,BD,BW/2,0,BD/2,0),bloco(g,mp,6.3,BH,.3,-2.85,0,BD,0),bloco(g,mp,3.1,BH,.3,4.45,0,BD,0),bloco(g,mp,2.6,BH-5.6,.3,1.6,5.6,BD,0),bloco(g,mat('#efe6f4'),BW,.2,BD,0,BH,BD/2,0)];W2.forEach(w=>w.castShadow=false);
  const md=mat('#fff',{t:'tabua|#7a4a2a|#5e3820',rx:1,ry:1});for(const[w,h,x,y]of[[4.0,.5,0,7.4],[.45,7.6,-1.85,0],[.45,7.6,1.85,0]])bloco(g,md,w,h,.36,x,y,.1,.08);bloco(g,md,1.0,.6,.4,0,7.85,.1,.1);
  const me=grupo(g,-3.6,0,1.0);bloco(me,md,2.2,2.4,1.3,0,0,0,.06);for(const x of[-.5,.5])cil(me,mat(x<0?'#c98fd0':'#8ac0d0',{roughness:.3}),.22,.16,.7,x,2.4,0,12);
  const co=grupo(g,1.6,0,BD);bloco(co,mat('#fff',{t:'tabua|#b07a48|#9a6638',rx:3,ry:3}),8,.1,8,0,-.1,4,0);bloco(co,mat('#fff',{t:'papel|#f3c48a|#e8b070',rx:3,ry:2}),8,BH,.3,0,0,4.5,0).castShadow=false;E.quadro(co,-1.6,4.6,4.3);lampadaLuz(co,'#ffb868',8,10,0,6.5,2.4);bola(co,luzm('#ffd9a0',2.4),.28,0,7.3,2.4);
  E.cama(g,-3.6,6.2,'#8f6fd0',PI/2,1);E.quadro(g,4.2,5.0,.2,{w:1.4,h:1.7,cor:'#d9a23a'});E.lustre(g,0,BH,5,{cor:'#b48bea',on:1,i:esp?10:16});const cad=grupo(g,4.0,0,4.4);E.cadeira(cad,0,0,-.6);
  E.janelao(g,BW/2-.1,2.7,6.6,{noite:1,ry:-PI/2});lampadaLuz(g,'#ffcf90',12,12,-3,4,6)};
 const R=grupo(s,0,0,0),M=grupo(s,0,0,0);M.scale.z=-1;mont(R,0);mont(M,1);s.R=R;s.M=M;
 const vm=new T.MeshStandardMaterial({color:'#dfe6ff',transparent:true,opacity:.09,roughness:.05,depthWrite:false});const v=new T.Mesh(new T.PlaneGeometry(3.2,7.1),vm);v.position.set(0,3.85,.03);R.add(v);s.vidro=vm;
 const bm=new T.MeshBasicMaterial({color:'#08060f',transparent:true,opacity:.35,depthWrite:false,fog:false});const bp=new T.Mesh(new T.PlaneGeometry(3.2,7.1),bm);bp.position.set(0,3.85,-.02);R.add(bp);s.breu=bm;
 // o pano: um lençol que cobre a moldura
 const pg=grupo(R,0,7.6,.3),pm=mat('#fff',{t:'listra|#efe2cc|#e6d6bc',rx:.6,roughness:1,side:T.DoubleSide});const pn=[];for(let i=0;i<9;i++){const q=bloco(pg,pm,.46,7.6,.08,-1.86+i*.465,-7.6,.06*S(i*2),.02);pn.push(q)}s.pano=pg;s.panoF=pn;pg.visible=!!pano;
 if(menina){s.men=B(M,MENINA)}return s}
// rua com cidade no fundo
const rua=(cl='chuva',o={})=>{const s=cena(cl,{raio:22,foco:[0,2,-2],nuvens:false,extra:{nd:[60,400],...o.extra}});L.praca(s,{festa:0,morros:0,leao:null});W.encosta(s,{prefZ:-40});return s};

// ================= PLANOS =================
// câmeras padrão (espelho em z=0; Pipo de verdade em z=3, rosto ~2; reflexo em z=-3, rosto ~-2)
const FR={p:[.25,4.15,-.5],a:[0,4.05,3],f:34},FR2={p:[.18,4.12,-.3],a:[0,4.05,3],f:31};
const RC={p:[1.8,4.5,1.8],a:[0,4.05,-3],f:37},RC2={p:[1.4,4.4,1.3],a:[0,4.05,-3],f:33};
const OM={p:[2.6,5.6,7.4],a:[0,4.2,-3],f:40},OM2={p:[2.0,5.3,6.2],a:[0,4.2,-3],f:38};
const LD={p:[4.6,5.4,6.4],a:[-.3,4.0,1.0],f:46},LD2={p:[4.0,5.2,5.8],a:[-.3,4.0,1.0],f:44};
const FC={foco:[0,4.1,-3]},FP={foco:[0,4.1,2]};
// 1 — abertura: close no rosto, câmera se afasta e mostra o espelho atrasando
p(1,0,({D,em})=>{const s=ban(),q=B(s.R,PIJ),r=B(s.M,PIJ),tc=em(1,'cidade,',0,true),ta=em(1,'espelho')-.1;const Pz=[[0,'idle'],[ta,'acenar']];return{s,f:(t,c,v)=>{noBanq(q,t,{pose:Pz,cara:[[0,'neutro'],[ta+.4,'esperto']],fala:v,olha:[0,0]});noBanq(r,t,{pose:atr(Pz,1),cara:[[0,'neutro'],[ta+1.4,'esperto']],olha:[0,0]});const u=io((t-tc+.15)/1.6);
 c.faz(t,u,{p:[.35,4.2,-1.0],a:[0,4.05,3],f:34},{p:[4.8,5.6,6.4],a:[-.4,4.0,-1.4],f:44},{abre:lerp(.7,.3,u),foco:t<tc?[0,4.1,2]:[0,4.1,0]})}}},{n:'abertura'});
// 2 — a mão e o reflexo; a família acostumada
p(2,0,({D,em})=>{const s=ban(),q=B(s.R,PIJ),r=B(s.M,PIJ),tl=em(2,'levanta')-.1,td=em(2,'depois');const Pz=[[0,'idle'],[tl,'cima']];return{s,f:(t,c)=>{noBanq(q,t,{pose:Pz,cara:'feliz'});noBanq(r,t,{pose:atr(Pz,td-tl),cara:'feliz'});via(t,D,c,OM,OM2,FC)}}});
p(2,'A',({D})=>{const s=ban('dentro'),a=B(s.R,ELENCO.pai),b=B(s.M,ELENCO.pai);espuma(a);espuma(b);const ml=mat('#cfd8e0',{metalness:.8,roughness:.2});a.pega(bloco(null,ml,.5,.12,.08,0,0,0,.02),'D',0,-.4,.3,[0,0,1.3]);b.pega(bloco(null,ml,.5,.12,.08,0,0,0,.02),'D',0,-.4,.3,[0,0,1.3]);const m=B(s.R,ELENCO.mae),mm=B(s.M,ELENCO.mae);return{s,f:(t,c)=>{a.poe(t,{x:-1.1,z:3.4,ry:PI,pose:[[0,'idle'],[.1,'rosto']]});a.bracoD.rotation.z-=.25*S(t*7);b.poe(t,{x:-1.1,z:3.4,ry:PI,pose:[[0,'idle'],[1.1,'rosto']]});if(t>1.1)b.bracoD.rotation.z-=.25*S((t-1)*7);
 m.poe(t,{x:2.0,z:4.6,ry:PI+.2,pose:'pensar',cara:'sorriso'});mm.poe(t,{x:2.0,z:4.6,ry:PI+.2,pose:'pensar',cara:'sorriso'});via(t,D,c,{p:[3.4,6.0,9.6],a:[-.8,4.6,-3],f:42},{p:[2.6,5.8,8.6],a:[-.6,4.7,-3],f:40},{foco:[-.8,4.6,-3.4]})}}},{varre:1});
// 3 — pedra, papel e tesoura, e perde
const ppt=(o={})=>({D})=>{const s=ban(),a=B(s.R,ELENCO.tio),b=B(s.M,ELENCO.tio);return{s,f:(t,c)=>{a.poe(t,{x:.3,z:3.6,ry:PI,pose:o.perde?[[0,'idle'],[.4,'rosto']]:'apontar',cara:o.perde?[[0,'susto'],[.5,'bravo']]:'decidido'});if(!o.perde)a.bracoD.rotation.x=-1.2-Math.abs(S(t*7))*.5;
 b.poe(t,{x:.3,z:3.6,ry:PI,pose:o.perde?'festa':'apontar',cara:o.perde?'rindo':'esperto'});if(!o.perde)b.bracoD.rotation.x=-1.2-Math.abs(S((t-.5)*7))*.5;b.raiz.position.y=o.perde?salto(t%.7,.5,.06)[0]:0;
 via(t,D,c,o.A||{p:[-2.8,6.0,8.2],a:[.4,4.4,-3.4],f:40},o.Z||{p:[-2.2,5.7,7.0],a:[.4,4.5,-3.4],f:38},{foco:[.3,4.4,-3.6]})}}};
p(3,0,ppt());p(3,'E',ppt({perde:1,A:{p:[2.4,5.0,2.4],a:[.3,4.5,-3.6],f:40},Z:{p:[2.0,4.9,1.8],a:[.3,4.5,-3.6],f:37}}),{varre:1});
// 4 — a regra: a vó avisa, cobre o espelho, nunca mais olha
p(4,0,({D})=>{const s=quartoVo('dentronoite',{pano:1}),v=B(s.R,VO);lampadaLuz(s,'#ffc890',14,10,.4,4.6,6.4);return{s,f:(t,c,f)=>{v.poe(t,{x:.9,z:3.6,ry:-.2,pose:[[0,'idle'],[.3,'apontar']],cara:'bravo',fala:f,olha:[.1,0]});via(t,D,c,{p:[.2,4.6,9.8],a:[.8,4.0,3.6],f:42},{p:[.4,4.5,9.2],a:[.9,4.1,3.6],f:40},{abre:.5,foco:[.9,4,4.2]})}}},{varre:1});
p(4,'Se',({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ),q=B(s.R,PIJ);s.breu.opacity=.15;return{s,f:(t,c)=>{noBanq(q,t,{pose:'idle',cara:'neutro',olha:[0,0]});noBanq(r,t,{pose:[[0,'idle'],[.4,'acenar']],cara:[[0,'neutro'],[.5,'esperto']],olha:[0,0]});via(t,D,c,RC,RC2,FC)}}},{varre:1});
p(4,'cobre',({D})=>{const s=quartoVo('dentronoite',{pano:1});lampadaLuz(s,'#ffc890',18,12,-2,5,6);return{s,f:(t,c)=>{const u=clamp(t/.55);s.pano.position.y=lerp(14,7.6,1-(1-u)*(1-u));s.panoF.forEach((q,i)=>{q.rotation.x=.5*(1-u)*S(i+t*9);q.position.z=.06*S(i*2)+.4*(1-u)});via(t,D,c,{p:[-1.6,4.2,9.6],a:[0,4.2,0],f:44},{p:[-1.2,4.4,8.8],a:[0,4.4,0],f:43},{foco:[0,4,0]});c.bate(t-.55,.25)}}});
p(4,'E',({D})=>{const s=quartoVo('terrordentro',{pano:1});lampadaLuz(s,'#9ad0c8',10,10,0,4,4);return{s,f:(t,c)=>{s.panoF.forEach((q,i)=>{q.rotation.x=.04*S(t*1.4+i)});via(t,D,c,{p:[0,4.4,9.6],a:[0,4.2,0],f:40},{p:[0,4.6,6.2],a:[0,4.4,0],f:38},{abre:.3,foco:[0,4.2,0]})}}},{varre:1});
// 5 — a vó aos dez anos cobrindo o dela
p(5,0,({D})=>{const s=quartoVo('sepia',{pano:1}),m=B(s.R,MENINA);return{s,f:(t,c)=>{const u=clamp((t-.5)/.6);s.pano.position.y=lerp(12,7.6,1-(1-u)*(1-u));m.poe(t,{x:-.4,z:2.4,ry:PI,pose:[[0,'cima'],[1.1,'rosto']],cara:'medo'});s.breu.opacity=.1;via(t,D,c,{p:[3.4,4.4,9.6],a:[0,3.6,0],f:43},{p:[2.6,4.2,8.6],a:[0,3.8,0],f:41},{foco:[-.4,3,2.4]});c.sat=.6}}},{varre:1});
p(5,'Ela',({D})=>{const s=quartoVo('dentronoite',{pano:1}),v=B(s.R,VO);lampadaLuz(s,'#ffc890',12,9,2.6,4.6,7.4);return{s,f:(t,c)=>{v.poe(t,{x:4.0,z:4.4,y:.75,ry:-.6,pose:'sentar',cara:[[0,'neutro'],[.8,'triste']],olha:[-.5,.1]});via(t,D,c,{p:[.6,4.4,9.8],a:[3.6,3.6,4.4],f:38},{p:[1.0,4.3,9.2],a:[3.8,3.7,4.4],f:36},{abre:.5,foco:[4,3.8,4.4]})}}});
// 6 — terça-feira, escovar os dentes
p(6,0,({D})=>{const s=ban('manha'),q=B(s.R,PIJ),r=B(s.M,PIJ);return{s,f:(t,c)=>{const sub=(t0)=>{const u=clamp((t-t0)/1.3);return[lerp(2.6,0,io(u)),lerp(9.6,PZ,io(u)),u]};const[x,z,u]=sub(0),j=t>1.3?salto(t-1.3,.8,.08):[0,0];const Pz=[[0,'andar'],[1.25,'idle']];q.poe(t,{x,z,y:t>1.45?PY:j[0]*PY*1.4,ry:t<1.2?PI+.3:PI,pose:Pz,cara:[[0,'dormindo'],[1.2,'neutro']],sq:j[1]});const[x2,z2]=sub(1);r.poe(t,{x:x2,z:z2,y:t>2.45?PY:0,ry:PI+.3,pose:atr(Pz,1),cara:'dormindo'});
 via(t,D,c,{p:[-4.0,5.6,9.6],a:[.6,3.6,2],f:44},{p:[-3.4,5.6,8.8],a:[0,4.0,0],f:42},{foco:[0,3.8,3]})}}},{varre:1});
// 7 — peguei a escova; ele já tava escovando
p(7,0,({D})=>{const s=ban('manha'),q=B(s.R,PIJ),e=escova();s.R.add(e);return{s,f:(t,c)=>{noBanq(q,t,{pose:[[0,'idle'],[.2,'estica']],cara:'neutro'});if(t>.7&&e.parent===s.R){q.pega(e,'D',0,-.5,.25,[-.6,0,0])}else if(t<=.7){e.position.set(-1.46,3.1,.6);e.rotation.set(0,0,.2)}via(t,D,c,{p:[-3.6,4.6,4.0],a:[-1.3,2.8,.6],f:34},{p:[-3.2,4.6,3.4],a:[-1.2,2.9,.6],f:32},{abre:.6,foco:[-1.3,3,.6]})}}});
p(7,'E',({D})=>{const s=ban('manha'),q=B(s.R,PIJ),r=B(s.M,PIJ);q.pega(escova(),'D',0,-.5,.25,[-.6,0,0]);r.pega(escova(),'D',0,-.5,.25,[-1.6,0,0]);const f=espuma(r);return{s,f:(t,c)=>{noBanq(q,t,{pose:'estica',cara:[[0,'neutro'],[.6,'susto']],olha:[0,0]});noBanq(r,t,{pose:'rosto',cara:'feliz',olha:[0,0]});r.bracoD.rotation.z-=.35*S(t*16);f.scale.setScalar(.8+.2*S(t*9));via(t,D,c,OM,OM2,FC)}}},{varre:1});
// 8 — eu parei, ele continuou
p(8,0,({D})=>{const s=ban('manha'),q=B(s.R,PIJ);q.pega(escova(),'D',0,-.5,.25,[-.6,0,0]);lampadaLuz(s,'#ffe6c0',10,7,.6,4.6,.6);return{s,f:(t,c)=>{noBanq(q,t,{pose:'estica',cara:'medo',olha:[0,0]});via(t,D,c,{p:[.4,4.3,-1.6],a:[0,4.0,3],f:38},{p:[.3,4.25,-1.3],a:[0,4.0,3],f:36},{abre:.6,...FP})}}});
p(8,'Ele',({D})=>{const s=ban('manha'),q=B(s.R,PIJ),r=B(s.M,PIJ);q.pega(escova(),'D',0,-.5,.25,[-.6,0,0]);r.pega(escova(),'D',0,-.5,.25,[-1.6,0,0]);const f=espuma(r);return{s,f:(t,c)=>{noBanq(q,t,{pose:'estica',cara:'medo'});noBanq(r,t,{pose:'rosto',cara:'rindo'});r.bracoD.rotation.z-=.4*S(t*18);f.scale.setScalar(1+.25*S(t*11));via(t,D,c,LD,LD2,{foco:[0,4.1,0]})}}},{varre:1});
// 9 — cuspiu, lavou, sorriu pra mim
p(9,0,({D,em})=>{const s=ban('manha'),r=B(s.M,PIJ),tc=em(9,'cuspiu,')-.1,ts=em(9,'sorriu');const f=espuma(r);const cu=bola(s.M,mat('#ffffff'),.18,0,3,1.4);return{s,f:(t,c)=>{const ag=t>tc&&t<ts;noBanq(r,t,{pose:ag?'rosto':'idle',cara:t<ts?'neutro':'sorriso',olha:[0,0],incl:ag?.3:0});f.visible=t<tc+.1;const k=t-tc;cu.visible=k>0&&k<.5;cu.position.set(0,lerp(3.6,2.3,clamp(k/.4)),1.3);via(t,D,c,RC,RC2,FC)}}});
// 10 — eu não tava sorrindo
p(10,0,({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ);lampadaLuz(s,'#ffe6c0',9,7,.5,4.3,.8);return{s,f:(t,c,v)=>{noBanq(q,t,{pose:'idle',cara:'medo',olha:[0,0],fala:v});via(t,D,c,FR,FR2,{abre:.7,...FP})}}},{varre:1});
p(10,'sorrindo.',({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ);return{s,f:(t,c)=>{noBanq(r,t,{pose:'idle',cara:'sorriso',olha:[0,0]});r.cabeca.rotation.z=.15*io(t/1);via(t,D,c,{p:[1.2,4.3,1.6],a:[0,4.05,-3],f:30},{p:[1.0,4.25,1.2],a:[0,4.05,-3],f:27},{abre:.6,...FC})}}});
// 11 — ia cobrir, mas ele apontou pro chão
p(11,0,({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ),r=B(s.M,PIJ);return{s,f:(t,c)=>{const u=io(t/1.2);q.poe(t,{x:lerp(0,2.6,u),y:t<.4?PY:lerp(PY,0,clamp((t-.4)/.3)),z:lerp(PZ,2.2,u),ry:lerp(PI,PI*.75,u),pose:[[0,'andar'],[1,'estica']],cara:'decidido'});noBanq(r,t,{pose:'idle',cara:'esperto',olha:[0,0]});via(t,D,c,{p:[-3.6,5.6,9.4],a:[1.6,4,1.6],f:44},{p:[-3.0,5.4,8.6],a:[1.6,4.2,1.6],f:42},{foco:[2,4,2.4]})}}},{varre:1});
p(11,'Mas',({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ);return{s,f:(t,c)=>{noBanq(r,t,{pose:[[0,'idle'],[.25,'apontar']],cara:'esperto',olha:[0,.8]});r.bracoD.rotation.x=-.4;r.cabeca.rotation.x=.4;via(t,D,c,{p:[-1.4,5.0,2.6],a:[0,3.6,-3],f:44},{p:[-1.1,4.8,2.0],a:[0,3.5,-3],f:41},FC)}}});
// 12 — dez segundos depois, escorreguei
p(12,0,({D,em})=>{const s=ban('dentro'),q=B(s.R,PIJ),ts=em(12,'escorreguei')-.1;const po=new T.Mesh(new T.CircleGeometry(1.1,24),new T.MeshStandardMaterial({color:'#bfe8ff',roughness:.02,metalness:.3,transparent:true,opacity:.55}));po.rotation.x=-PI/2;po.position.set(1.4,.03,3.4);s.R.add(po);const sb=bloco(s.R,mat('#ffb0d0',{roughness:.2}),.6,.25,.4,1.3,.04,3.5,.12);
 return{s,f:(t,c)=>{const k=t-ts;let rx=0,y=0;if(k>0){const a=clamp(k/.35);rx=-1.45*io(a);y=k<.35?.9*S(PI*a):.2}q.poe(t,{x:lerp(4.2,1.4,clamp(t/Math.max(.3,ts))),z:3.4,y,ry:-PI/2,rx,pose:k>0?'cima':'andar',cara:k>0?'susto':'neutro'});sb.position.x=k>0?1.3-3*clamp(k/.5):1.3;sb.rotation.y=Math.max(0,k)*9;
 via(t,D,c,{p:[1.2,1.8,9.8],a:[1.6,1.6,3.4],f:42},{p:[1.0,2.0,9.2],a:[1.6,1.4,3.4],f:40},{foco:[1.4,1,3.4]});c.bate(k-.35,.4)}}},{varre:1});
// 13 — ele não tava atrasado, tava na frente, já sabia
p(13,0,({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ);return{s,f:(t,c)=>{q.poe(t,{x:1.6,z:4.6,y:.5,ry:-PI/2,rx:-1.45,pose:'caido',cara:[[0,'susto'],[.9,'medo']],olha:[0,-.6]});via(t,D,c,{p:[4.6,2.6,8.4],a:[1.2,1.0,4.6],f:40},{p:[4.0,2.4,7.8],a:[1.2,1.0,4.6],f:38},{foco:[1.4,1,4.6]})}}});
p(13,['Ele',1],({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ);s.breu.opacity=.12;return{s,f:(t,c)=>{noBanq(r,t,{pose:'orgulho',cara:'esperto',olha:[0,.5]});r.cabeca.rotation.x=.3+.12*Math.abs(S(t*3));via(t,D,c,{p:[-1.8,3.2,3.6],a:[0,4.5,-3],f:46},{p:[-1.5,3.3,3.0],a:[0,4.5,-3],f:43},FC)}}},{varre:1});
p(13,'já',({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ);s.breu.opacity=.15;return{s,f:(t,c)=>{noBanq(r,t,{pose:'idle',cara:'piscadinha',olha:[0,0]});via(t,D,c,{p:[1.2,4.3,1.6],a:[0,4.05,-3],f:30},{p:[1.0,4.25,1.2],a:[0,4.05,-3],f:27},{abre:.6,...FC})}}});
// 14 — na quarta, o papel: leva guarda-chuva
const papel=(s,tx,cor='#2a2440')=>{const g=grupo(s,0,0,0);bloco(g,mat('#fffaf0',{roughness:.95}),2.6,1.7,.05,0,-.85,0,.02);tx.split('\n').forEach((l,i)=>texto(g,l,{h:.48,cor,borda:null,y:.25-i*.55,z:.05,fonte:'900 110px Fredoka'}));return g};
const bilhete=(tx,o={})=>({D})=>{const s=ban('manha'),r=B(s.M,PIJ),pp=papel(s,tx);return{s,f:(t,c)=>{const u=out(clamp(t/.4));noBanq(r,t,{pose:'estica',cara:'esperto',olha:[0,0]});r.bracoE.rotation.x=r.bracoD.rotation.x=-1.4;pp.position.set(0,lerp(2.4,4.3,u),-1.1);pp.rotation.z=.04*S(t*2);
 via(t,D,c,o.A||{p:[1.6,4.5,2.6],a:[0,4.0,-1.1],f:44},o.Z||{p:[1.2,4.4,2.0],a:[0,4.0,-1.1],f:41},{foco:[0,4,-1.1]})}}};
p(14,0,({D})=>{const s=ban('manha'),q=B(s.R,PIPO),r=B(s.M,PIPO);return{s,f:(t,c)=>{q.poe(t,{x:-.3,z:4.2,ry:PI,pose:'idle',cara:'duvida'});noBanq(r,t,{pose:[[0,'idle'],[.6,'cima']],cara:'esperto',olha:[0,0]});via(t,D,c,LD,LD2,{foco:[0,4.2,-1]})}}},{varre:1});
p(14,'Leva',bilhete('LEVA\nGUARDA-CHUVA'));
// 15 — choveu peixe
const chuvaPeixe=(s,n=120,w=26)=>E.enxame(s,new T.SphereGeometry(.32,10,8),new T.MeshStandardMaterial({color:'#ff8a3a',roughness:.4,metalness:.1}),n,(i,t,o)=>{const u=((t*.55+i*.0137*7.3)%1);o.x=w*(((i*.618)%1)-.5);o.z=-6+18*(((i*.377)%1)-.3);o.y=26-26*u;o.sx=.7;o.sy=.9;o.sz=1.5;o.rx=t*6+i;o.ry=i});
p(15,0,({D})=>{const s=rua('chuva'),q=B(s,PIPO),g=E.guardachuva(s,'#e0423a');chuvaPeixe(s,220,30);E.chuva(s,{n:260});L.povinho(s,{n:14,pos:i=>[-10+i*1.6,0,-2-2*(i%3)],ry:()=>PI/2,pula:(i,t)=>.25*Math.abs(S(t*8+i))});const PX=[...Array(6)].map((_,i)=>L.peixe(s,['#ff8a3a','#ffb03a','#e0583c'][i%3],.9));
 return{s,f:(t,c)=>{q.poe(t,{x:0,z:3,ry:.2,pose:'segurar',cara:'rindo'});g.position.set(.2,6.4,3.1);PX.forEach((x,i)=>{const k=(t*.9+i*.17)%1.4;x.position.set(-2.4+i*1.1,Math.max(.4,7-12*k*k),2.0+(i%2)*1.6);x.rotation.set(t*4+i,i,0);if(x.position.y<=.45){x.rotation.set(0,i,PI/2+.3*S(t*20+i));x.userData.rabo.rotation.y=.6*S(t*25+i)}});
 via(t,D,c,{p:[-2.4,2.6,12],a:[0,3.8,0],f:42},{p:[1.6,2.2,10.4],a:[0,4.6,0],f:44},{abre:.25,foco:[0,4,3]})}}},{varre:2});
// 16 — na quinta: não come o bolo
p(16,0,bilhete('NÃO COME\nO BOLO',{A:{p:[-1.6,4.5,2.6],a:[0,4.0,-1.1],f:44},Z:{p:[-1.2,4.4,2.0],a:[0,4.0,-1.1],f:41}}),{varre:1});
p(16,'Não',({D})=>{const s=cena('dentro',{raio:12,nuvens:false});E.quarto(s,{parede:'papel|#ffe7a8|#ffd98a',jan:[-3,3]});E.mesa(s,0,1.2,{w:7,toalha:'xadrez|#fff6ea|#e79a3c'});const q=B(s,PIPO),bo=F.bolo(s,{s:.9});const Q=[11,23,37,52].map(i=>B(s,figurante(i)));return{s,f:(t,c)=>{const u=io(clamp((t-.3)/.6));q.poe(t,{x:0,z:4.0,ry:PI,pose:[[0,'idle'],[.3,'empurrar']],cara:'decidido'});bo.position.set(0,2.2,lerp(2.4,1.0,u));Q.forEach((b,i)=>b.poe(t+i,{x:-3.4+i*2.3,z:-1.2,ry:0,pose:'segurar',cara:'rindo',fala:.5+.5*S(t*8+i)}));
 via(t,D,c,{p:[2.4,5.6,10],a:[0,2.8,1],f:40},{p:[1.4,5.0,9],a:[0,2.6,1.4],f:38},{foco:[0,2.6,2]})}}});
// 17 — a escola inteira no banheiro, menos eu
p(17,0,({D})=>{const s=cena('noite',{raio:22,foco:[0,2,-4],nuvens:false,extra:{nd:[60,400]}});W.encosta(s,{noite:1,prefZ:-40});E.chao(s,'pedra|#7a7f8e|#6a6f7e',30);E.escola(s,0,-12);E.porta(s,0,0,-5.8,{cor:'#3f78c8'});lampadaLuz(s,'#ffe9b0',40,14,0,5,-4);bola(s,luzm('#fff1c0',4),.3,0,5.4,-5.6);
 L.povinho(s,{n:36,pos:i=>{const a=i*.5,r=2.2+i*.42;return[S(a)*r*.9,0,-3.6+i*.55+.6*C(a)]},ry:i=>PI+.3*S(i),pula:(i,t)=>.15*Math.abs(S(t*10+i)),bracos:2});return{s,f:(t,c)=>{via(t,D,c,{p:[6,7,14],a:[0,2.4,-4],f:44},{p:[3.6,5.6,12],a:[0,2.6,-4],f:42},{abre:.2,foco:[0,2,-2]})}}},{varre:2});
p(17,'Menos',({D})=>{const s=cena('dentronoite',{raio:12,nuvens:false});E.quarto(s,{noite:1,jan:[2.9]});E.cama(s,0,.6,'#ff8a2b');E.estante(s,-4.6,-4.4);const q=B(s,PIJ);lampadaLuz(s,'#ffcf90',10,9,2,4,3);return{s,f:(t,c)=>{q.poe(t,{x:0,y:1.6,z:.4,ry:0,rx:-PI/2,pose:'dorme',cara:'dormindo'});via(t,D,c,{p:[3.4,5.6,5.6],a:[0,1.8,0],f:38},{p:[2.6,5.2,4.8],a:[0,1.8,.2],f:36},{abre:.5,foco:[0,1.8,.4]})}}});
// 18 — o menino mais sortudo da cidade
p(18,0,({D})=>{const s=rua('dia');const q=B(s,PIPO),va=grupo(s,0,0,0);cil(va,mat('#c8643a'),.6,.45,1.0,0,0,0,12);bola(va,mat('#4fb84a'),.6,0,1.2,0,1,.8,1);const pp=papel(s,'DÁ UM\nPASSO');pp.scale.setScalar(.35);q.pega(pp,'D',0,-.5,.4,[-1.2,0,0]);L.povinho(s,{n:22,pos:i=>[-9+i*.85,0,-3.5-1.2*(i%3)],ry:()=>0,pula:(i,t)=>t>1.6?.4*Math.abs(S(t*9+i)):0,bracos:1});
 return{s,f:(t,c)=>{q.poe(t,{x:t<.9?lerp(-2,0,t/.9):0,z:2.6,ry:t<.9?PI/2:PI/2+.6,pose:t<.9?'andar':[[0,'idle'],[1.2,'orgulho']],cara:t<1.1?'neutro':'esperto'});const k=t-.6;va.position.set(-.6,Math.max(0,9-8*Math.max(0,k)**2),2.6);va.visible=t>.6;
 via(t,D,c,{p:[-1.6,3.4,11],a:[0,4,0],f:42},{p:[1.4,4.2,10],a:[0,3.6,0],f:40},{foco:[0,3.4,2.6]});c.bate(t-1.22,.25)}}},{varre:1});
p(18,'menino',({D})=>{const s=cena('dia',{raio:70,foco:[0,0,-50],nuvens:false,extra:{nd:[90,520]}});W.vale(s,{});return{s,f:(t,c)=>{via(t,D,c,{p:[0,40,30],a:[0,0,-40],f:42},{p:[8,46,24],a:[0,0,-46],f:44},{abre:.08,foco:[0,0,-40]})}}},{varre:2});
// 19 — cada dia ele tava mais na frente: uma hora, uma tarde, um dia
const relogios=(hm,cor,op,o={})=>({D})=>{const s=ban('manha'),q=o.q?B(s.R,PIJ):null,r=B(s.M,PIJ);s.A.rel.userData.hora(7,0);s.Bm.rel.userData.hora(hm,0);return{s,f:(t,c)=>{s.breu.color.set(cor);s.breu.opacity=op;if(q)noBanq(q,t,{pose:'idle',cara:'medo'});noBanq(r,t,{pose:o.pr||'rosto',cara:o.cr||'neutro'});
 via(t,D,c,o.A||{p:[2.6,5.4,6.4],a:[-.4,4.8,-6],f:42},o.Z||{p:[2.2,5.3,5.6],a:[-.4,4.8,-6],f:40},{foco:[-.8,5,-6]})}}};
p(19,0,relogios(7,'#000',0,{q:1,A:OM,Z:OM2}),{varre:1});
p(19,'Uma',relogios(8,'#ffd27a',.08));
p(19,'tarde.',relogios(15,'#ff7a2a',.3,{pr:'pensar',A:{p:[-2.4,5.4,6.4],a:[-.4,4.8,-6],f:42},Z:{p:[-2.0,5.3,5.6],a:[-.4,4.8,-6],f:40}}));
p(19,['dia',1],relogios(23,'#050a20',.85,{pr:'rosto',cr:'dormindo'}));
// 20 — cada dia pior: magro, pijama rasgado, olhando pra trás
const pior=(o={})=>({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);s.breu.opacity=o.br??.25;r.raiz.scale.set(o.mg||1,1,o.mg||1);return{s,f:(t,c)=>{noBanq(r,t,{pose:o.pose||'idle',cara:o.cara||'triste',olha:o.olha||[0,0]});if(o.tras)r.cabeca.rotation.y=1.3*io(clamp((t-.3)/.4));
 via(t,D,c,o.A||RC,o.Z||RC2,{abre:.5,...FC})}}};
p(20,0,pior({br:.2,cara:'neutro'}),{varre:1});
p(20,'Mais',pior({mg:.72,cara:'triste',A:{p:[-1.6,4.8,2.0],a:[0,3.8,-3],f:38},Z:{p:[-1.2,4.7,1.4],a:[0,3.8,-3],f:36}}));
p(20,'Com',pior({mg:.72,br:.3,cara:'choro',A:{p:[1.4,3.6,1.6],a:[0,3.2,-3],f:34},Z:{p:[1.1,3.6,1.1],a:[0,3.3,-3],f:32}}));
p(20,'Olhando',pior({mg:.72,br:.32,cara:'medo',tras:1,A:{p:[1.6,4.6,2.4],a:[0,4.0,-3],f:42},Z:{p:[1.3,4.5,1.8],a:[0,4.0,-3],f:39}}),{varre:1});
// 21 — domingo, sem papel
p(21,0,({D})=>{const s=ban('sinistro'),q=B(s.R,PIJ),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.3;return{s,f:(t,c)=>{const u=io(clamp(t/1.2));q.poe(t,{x:lerp(2.4,.4,u),z:lerp(9.4,PZ+.8,u),ry:PI+.25*(1-u),pose:[[0,'andar'],[1.1,'idle']],cara:'duvida'});noBanq(r,t,{pose:'idle',cara:'medo'});via(t,D,c,{p:[-4.0,5.4,9.6],a:[0,4,-1],f:42},{p:[-3.4,5.2,8.8],a:[0,4,-1],f:40},{foco:[0,4,0]})}}},{varre:1});
// 22 — duas mãos no vidro, gritando; espelho não tem som
const GZ=1.3;
const grito=(o={})=>({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.22;lampadaLuz(s.M,'#9ad0c8',14,8,0,4.6,3);return{s,f:(t,c)=>{r.poe(t,{x:0,y:PY,z:GZ,ry:PI,pose:'empurrar',cara:'medo',fala:.75+.25*S(t*21),lado:.03*S(t*30)});r.bracoE.rotation.x=r.bracoD.rotation.x=-2.2;
 via(t,D,c,o.A||{p:[.5,4.4,4.0],a:[0,4.2,-1],f:36},o.Z||{p:[.3,4.3,3.2],a:[0,4.2,-1],f:32},{abre:.5,foco:[0,4.2,-.4]});c.bate(t-.05,.15)}}};
p(22,0,grito(),{varre:2});
p(22,'Mas',({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ);lampadaLuz(s,'#9ad0c8',9,7,.5,4.3,.8);return{s,f:(t,c)=>{noBanq(q,t,{pose:'idle',cara:'medo',olha:[0,0]});via(t,D,c,{p:[-.5,4.2,-.4],a:[0,4.05,3],f:36},{p:[-.3,4.15,-.2],a:[0,4.05,3],f:33},{abre:.6,...FP})}}});
// 23, 24 — li a boca: não, abre, porta
p(23,0,grito({A:{p:[1.8,4.8,2.4],a:[0,4.0,-1],f:38},Z:{p:[1.3,4.6,1.8],a:[0,4.1,-1],f:34}}));
p(23,'Eram',grito({A:{p:[.15,4.1,3.4],a:[0,4.0,-1],f:30},Z:{p:[.1,4.1,3.0],a:[0,4.0,-1],f:27}}));
const boca=(cara)=>({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.2;lampadaLuz(s.M,'#9ad0c8',14,8,0,4.6,3);return{s,f:(t,c)=>{r.poe(t,{x:0,y:PY,z:GZ,ry:PI,pose:'empurrar',cara,fala:Math.abs(S(PI*clamp(t/.5)))});r.bracoE.rotation.x=r.bracoD.rotation.x=-2.2;via(t,D,c,{p:[.1,4.1,3.4],a:[0,4.0,-1],f:28},{p:[.05,4.1,3.0],a:[0,4.0,-1],f:26},{abre:.5,foco:[0,3.9,-.4]})}}};
p(24,0,boca('medo'));p(24,'Abre.',boca('bravo'),{varre:1});
p(24,'Porta.',({D})=>{const s=ban('terrordentro');return{s,f:(t,c)=>{s.A.porta.rotation.y=1.1+.06*S(t*1.3);via(t,D,c,{p:[0,4.4,1.4],a:[3.0,3.4,11],f:36},{p:[0,4.4,2.0],a:[3.1,3.2,11],f:32},{abre:.4,foco:[3,3,11]})}}},{varre:1});
// 25 — a luz do lado de lá apagou; uma coisa alta passou atrás dele
p(25,0,({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG),q=B(s.R,PIJ);r.raiz.scale.set(.72,1,.72);return{s,f:(t,c)=>{const pis=t>.3&&t<.7?(Math.floor(t*25)%2):(t>=.7?1:0);s.Bm.luz.intensity=pis?0:20;s.breu.opacity=lerp(.15,.72,pis);noBanq(r,t,{pose:'empurrar',cara:'medo'});noBanq(q,t,{pose:'idle',cara:'susto'});via(t,D,c,OM,OM2,FC)}}});
p(25,'E',({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG),g=comprido(s.M,.72);r.raiz.scale.set(.72,1,.72);s.Bm.luz.intensity=0;s.breu.opacity=.35;lampadaLuz(s.M,'#9ad0c8',30,12,0,5,9);return{s,f:(t,c)=>{noBanq(r,t,{pose:'empurrar',cara:'medo',lado:.03*S(t*30)});const u=clamp(t/(D*.9));g.position.set(lerp(-6.5,6.5,u),0,6.4);g.rotation.y=PI/2;g.userData.bE.rotation.x=.3*S(t*3);g.userData.bD.rotation.x=-.3*S(t*3);
 via(t,D,c,{p:[2.4,5.4,6.6],a:[0,5.0,-5],f:42},{p:[2.0,5.3,5.8],a:[0,5.0,-5],f:40},{abre:.3,foco:[0,4.4,-5]})}}},{varre:1});
// 26, 27 — o espelho vazio; levantei a mão, ninguém levantou
p(26,0,({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ);return{s,f:(t,c)=>{const ac=t>.5;s.Bm.luz.intensity=ac?20:0;s.breu.opacity=ac?lerp(.6,.08,clamp((t-.5)/.3)):.7;noBanq(q,t,{pose:'idle',cara:'susto'});via(t,D,c,OM,OM2,FC)}}},{varre:2});
p(27,0,({D})=>{const s=ban('terrordentro'),q=B(s.R,PIJ);s.breu.opacity=.06;return{s,f:(t,c)=>{noBanq(q,t,{pose:[[0,'idle'],[.15,'cima']],cara:[[0,'medo'],[1.2,'choro']]});via(t,D,c,LD,LD2,{foco:[0,4.1,0]})}}});
p(27,'Ninguém',({D})=>{const s=ban('terrordentro');s.breu.opacity=.06;return{s,f:(t,c)=>{via(t,D,c,{p:[.4,4.4,2.6],a:[0,4.2,-6],f:36},{p:[.2,4.3,1.4],a:[0,4.2,-6],f:32},{abre:.3,foco:[0,4,-4]})}}});
// 28 — corri pro quarto da vó e arranquei o pano
p(28,0,({D})=>{const s=cena('terrordentro',{raio:14,nuvens:false});const g=grupo(s);E.chao(g,'tabua|#a8744a|#8a5a34',1,0,0,6,40,0);const mp=mat('#fff',{t:'papel|#f3c48a|#e8b070',rx:6,ry:2});for(const x of[-3,3]){const w=bloco(g,mp,.3,8,40,x,0,0,0);w.castShadow=false}for(let i=0;i<5;i++){E.quadro(g,-2.8,4.6,-14+i*7,{ry:PI/2,cor:['#d9a23a','#8a5a9a','#3f9f95'][i%3]});lampadaLuz(g,'#ffb868',8,8,0,6.4,-14+i*7);bola(g,luzm('#ffd9a0',2.4),.25,0,7.6,-14+i*7)}E.porta(g,0,0,-19.6,{cor:'#6a4a8a'});const q=B(s,PIJ);
 return{s,f:(t,c)=>{const z=lerp(6,-12,t/D);q.poe(t,{x:.3,z,ry:PI,pose:'correr',cara:'medo'});c.faz(t,t/D,{p:[.8,4.6,z-5.6],a:[.3,3.2,z],f:42},{p:[.6,4.4,z-5.2],a:[.3,3.2,z],f:42},{abre:.25,foco:[.3,3,z]})}}},{varre:2});
p(28,'arranquei',({D})=>{const s=quartoVo('terrordentro',{pano:1}),q=B(s.R,PIJ);lampadaLuz(s,'#ffc890',12,9,1.6,4.6,5);return{s,f:(t,c)=>{const k=clamp((t-.15)/.6);q.poe(t,{x:.4,z:2.8,ry:PI,pose:[[0,'cima'],[.2,'puxar']],cara:'decidido'});s.pano.position.set(lerp(0,3.4,io(k)),7.6-2*k*k,.3+3.4*k);s.pano.rotation.set(-1.2*k,0,.5*k);s.panoF.forEach((f,i)=>f.rotation.x=.6*k*S(i+t*12));
 via(t,D,c,{p:[-3.4,4.6,9.6],a:[.4,4.2,0],f:42},{p:[-2.8,4.8,8.8],a:[.4,4.4,0],f:40},{foco:[0,4.2,1.4]});c.bate(t-.2,.2)}}});
// 29 — lá dentro, uma menina de dez anos, sentada, esperando
const MQ=(o={})=>{const s=quartoVo('terrordentro',{pano:0,menina:1});s.breu.opacity=o.br??.25;lampadaLuz(s.M,'#9ad0c8',14,10,0,4.4,1);lampadaLuz(s.M,'#ffd0a0',6,6,.6,3.6,.2);return s};
p(29,0,({D})=>{const s=MQ();return{s,f:(t,c)=>{s.men.poe(t,{x:.3,z:3.0,ry:PI,pose:'sentar',cara:'neutro',olha:[0,.1]});s.men.raiz.position.y=-.35;via(t,D,c,{p:[.8,5.4,8.6],a:[0,2.6,-3],f:40},{p:[.5,4.8,6.6],a:[0,2.4,-3],f:36},{abre:.3,foco:[0,2.4,-3]})}}},{varre:1});
p(29,'sentada',({D})=>{const s=MQ(),q=B(s.R,PIJ);return{s,f:(t,c)=>{s.men.poe(t,{x:.3,z:3.0,ry:PI,pose:'sentar',cara:'neutro',olha:[0,.3]});s.men.raiz.position.y=-.35;q.poe(t,{x:-1.6,z:3.4,ry:PI-.2,pose:'idle',cara:'susto'});via(t,D,c,{p:[2.8,4.6,8.4],a:[0,2.8,-3],f:40},{p:[2.2,4.4,7.6],a:[0,2.8,-3],f:38},{foco:[0,2.6,-3]})}}});
// 30 — com os olhos da minha vó
p(30,0,({D})=>{const s=MQ({br:.12});return{s,f:(t,c)=>{s.men.poe(t,{x:0,z:1.5,ry:PI,pose:'idle',cara:'neutro',olha:[0,0]});via(t,D,c,{p:[.06,3.05,1.6],a:[0,3.0,-1.5],f:24},{p:[.04,3.03,1.3],a:[0,3.0,-1.5],f:20},{abre:.5,foco:[0,3.0,-.6]})}}},{varre:1});
// 31 — levantou devagar, chegou bem perto, escreveu com o dedo
p(31,0,({D,em})=>{const s=MQ(),q=B(s.R,PIJ),tp=em(31,'chegou'),te=em(31,'escreveu');return{s,f:(t,c)=>{const z=lerp(3.0,1.0,io(clamp((t-tp)/(te-tp))));s.men.poe(t,{x:.2,z,ry:PI,pose:t<tp?'sentar':t<te?'andar':'apontar',cara:'neutro',olha:[0,0]});s.men.raiz.position.y=t<tp?lerp(-.35,0,io(clamp(t/tp))):0;if(t>te)s.men.bracoD.rotation.x=-1.6;
 q.poe(t,{x:-1.4,z:3.2,ry:PI-.15,pose:'idle',cara:'medo'});via(t,D,c,{p:[2.0,4.6,7.4],a:[0,3.0,-2],f:40},{p:[1.4,4.4,5.8],a:[0,3.2,-1.6],f:36},{foco:[0,3,-1.6]})}}});
// 32 — "essa aí não sou eu", escrito no vidro embaçado
p(32,0,({D,em})=>{const s=MQ({br:.2});const ws=['ESSA AÍ','NÃO','SOU EU'],T0=[em(32,'Essa'),em(32,'não'),em(32,'sou')];const bm=new T.Mesh(new T.PlaneGeometry(3.0,3.4),new T.MeshBasicMaterial({color:'#dfe8ee',transparent:true,opacity:0,depthWrite:false}));bm.position.set(0,3.6,.05);s.add(bm);const tx=ws.map((w,i)=>{const m=texto(s,w,{h:.5,cor:'#2a3340',borda:null,x:0,y:4.6-i*.62,z:.07,fonte:'900 110px Fredoka'});m.visible=false;return m});
 return{s,f:(t,c)=>{bm.material.opacity=.35*clamp(t/.4);tx.forEach((m,i)=>{const k=clamp((t-T0[i]+.05)/.25);m.visible=k>0;m.scale.set(Math.max(k,.01),1,1)});s.men.poe(t,{x:.2,z:1.0,ry:PI,pose:'apontar',cara:'neutro',olha:[0,0]});s.men.bracoD.rotation.x=-1.6;s.men.bracoD.rotation.z=.3*S(t*6);
 via(t,D,c,{p:[.3,4.0,4.4],a:[0,3.8,-1],f:34},{p:[.2,4.0,3.6],a:[0,3.8,-1],f:30},{abre:.4,foco:[0,3.9,.1]})}}});
// 33 — o chão rangeu atrás de mim
p(33,0,({D})=>{const s=MQ({br:.2}),q=B(s.R,PIJ),v=B(s.R,VO);lampadaLuz(s,'#9ad0c8',8,8,2,1,8);return{s,f:(t,c)=>{s.men.poe(t,{x:.2,z:1.0,ry:PI,pose:'idle',cara:'neutro'});q.poe(t,{x:-.3,z:3.0,ry:PI,pose:'idle',cara:'medo'});v.poe(t,{x:1.6,z:lerp(12.4,10.2,io(t/D)),ry:PI,pose:'andar',cara:'neutro'});
 via(t,D,c,{p:[3.4,1.0,5.0],a:[1.6,.4,10.4],f:46},{p:[3.0,1.1,5.6],a:[1.6,.5,10.4],f:44},{foco:[1.6,.8,10.4]})}}},{varre:1});
// 34 — eu pedi pra você não olhar, a minha vó falou
p(34,0,({D})=>{const s=quartoVo('terrordentro',{pano:0}),v=B(s.R,VO);lampadaLuz(s,'#9ad0c8',9,6,1.6,1.6,8.6);lampadaLuz(s,'#ffb848',3,5,1.8,3.6,8.8);return{s,f:(t,c,f)=>{v.poe(t,{x:1.6,z:10.2,ry:PI,pose:'idle',cara:[[0,'neutro'],[.7,'esperto']],fala:f,olha:[0,-.1]});via(t,D,c,{p:[1.3,3.6,4.6],a:[1.6,4.0,10.2],f:38},{p:[1.4,3.7,5.4],a:[1.6,4.0,10.2],f:35},{abre:.6,foco:[1.6,4.1,9.4]})}}},{varre:1});
p(34,'a',({D})=>{const s=quartoVo('terrordentro',{pano:0}),v=B(s.R,VO),q=B(s.R,PIJ);lampadaLuz(s,'#9ad0c8',10,8,1.6,1.6,8.6);return{s,f:(t,c)=>{v.poe(t,{x:1.6,z:10.2,ry:PI,pose:'idle',cara:'sorriso',olha:[0,-.2]});q.poe(t,{x:-.3,z:3.0,ry:lerp(PI,.3,io(t/.5)),pose:'idle',cara:'medo'});via(t,D,c,{p:[-2.8,4.4,1.0],a:[.4,3.6,8],f:42},{p:[-2.2,4.6,1.6],a:[.4,3.8,8],f:40},{foco:[0,3.6,6]})}}});
// 35 — e aí bateram na porta
p(35,0,({D,em})=>{const s=cena('terrordentro',{raio:12,nuvens:false});E.quarto(s,{parede:'papel|#f3c48a|#e8b070',jan:[],noite:1});const g=grupo(s,0,0,-5.4);bloco(g,mat('#fff',{t:'tabua|#6b3f2a|#4c2a1c',rx:1,ry:2}),3.2,6.4,.4,0,0,0,.06);bola(g,mat('#d9a23a',{metalness:.6}),.18,1.1,3.0,.3);E.quadro(s,-3.4,4.4,-5.3);E.planta(s,3.4,-4.2,1.1);lampadaLuz(s,'#9ad0c8',8,10,0,6,2);const tb=em(35,'bateram')-.05;const fr=lampadaLuz(s,'#ffb848',0,6,0,.4,-5);
 return{s,f:(t,c)=>{const k=[0,.32,.64].reduce((a,d)=>a+(t>tb+d?Math.exp(-(t-tb-d)*14):0),0);g.position.z=-5.4+.08*k;fr.intensity=6*clamp((t-tb)/.3);via(t,D,c,{p:[-.8,3.4,6.4],a:[0,3.4,-5.4],f:42},{p:[-.4,3.4,3.2],a:[0,3.4,-5.4],f:40},{abre:.3,foco:[0,3.4,-5]});[0,.32,.64].forEach(d=>c.bate(t-tb-d,.2));c.preto=clamp((t-D+.5)/.4)}}},{varre:1});
export const planos=()=>P;
export const SONS=[[1,'atrasa',0,'vupt',.3],[4,'cobre',.5,'tum',.5],[12,'escorreguei',.3,'tum',.9],[12,'escorreguei',-.1,'zip',.4],[18,'semana,',.9,'tum',.6],[22,'gritando.',-.4,'grave',.6],[25,'apagou.',-.3,'desliga',.7],[25,'alta',0,'respira',.8],[26,'vazio.',0,'grave',.6],[28,'arranquei',.15,'vupt',.6],[30,'olhos',0,'grave',.5],[33,'rangeu',0,'arrasta',.6],[35,'bateram',-.05,'batidas',1]];
