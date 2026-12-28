// O ESPELHO ATRASADO (parte 2, final) — Nesta Cidade 2912-12 — mistério / terror leve
// Peças novas: sala do espelhão (porta da frente, janela da chuva, espelho de corpo inteiro com a sala do lado de lá), mão de pedra-papel-tesoura, TV antiga, pudim, o comprido farejando (criaturas.js).
import {T,S,C,PI,lerp,clamp,io,out,inn,mola,treme,queda,salto,joga,ruido,cena,mat,luzm,bloco,cil,bola,plano,tubo,grupo,texto,lampadaLuz} from '/nucleo.js';
import {boneco as B,ELENCO,figurante,abracados} from '/bonecos.js';
import * as E from '/cenarios.js';import * as L from '/lugares.js';import * as W from '/panorama.js';import * as F from '/festa.js';import * as K from '/criaturas.js';
export const GANCHO='';
export const CHAVES='espelho atrasa segundo reflexo frente gritou sumiu vó menina olhos essa não sou eu bateram porta três sorriu abre sim seis batidas quadros mentindo tio pedra papel tesoura joga riu dez vitórias antes ninguém só parou doze envergou corri primeiro pano magro rasgado ensopado vizinho trancar entrar alta esquina cheirando mão gelada atrasada devolve puxou sessenta mexeu empurrou voz mãe vidro piscina cá poeira janela velha voltou certo quarto televisão bruxaria pudim ganhei obrigado vez ajudar';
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
const papel=(s,tx,cor='#2a2440')=>{const g=grupo(s,0,0,0);bloco(g,mat('#fffaf0',{roughness:.95}),2.6,1.7,.05,0,-.85,0,.02);tx.split('\n').forEach((l,i)=>texto(g,l,{h:.48,cor,borda:null,y:.25-i*.55,z:.05,fonte:'900 110px Fredoka'}));return g};
const GZ=1.3;
const grito=(o={})=>({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.22;lampadaLuz(s.M,'#9ad0c8',14,8,0,4.6,3);return{s,f:(t,c)=>{r.poe(t,{x:0,y:PY,z:GZ,ry:PI,pose:'empurrar',cara:'medo',fala:.75+.25*S(t*21),lado:.03*S(t*30)});r.bracoE.rotation.x=r.bracoD.rotation.x=-2.2;
 via(t,D,c,o.A||{p:[.5,4.4,4.0],a:[0,4.2,-1],f:36},o.Z||{p:[.3,4.3,3.2],a:[0,4.2,-1],f:32},{abre:.5,foco:[0,4.2,-.4]});c.bate(t-.05,.15)}}};
// 23, 24 — li a boca: não, abre, porta
const boca=(cara)=>({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.2;lampadaLuz(s.M,'#9ad0c8',14,8,0,4.6,3);return{s,f:(t,c)=>{r.poe(t,{x:0,y:PY,z:GZ,ry:PI,pose:'empurrar',cara,fala:Math.abs(S(PI*clamp(t/.5)))});r.bracoE.rotation.x=r.bracoD.rotation.x=-2.2;via(t,D,c,{p:[.1,4.1,3.4],a:[0,4.0,-1],f:28},{p:[.05,4.1,3.0],a:[0,4.0,-1],f:26},{abre:.5,foco:[0,3.9,-.4]})}}};

// ---------- SALA DO ESPELHÃO (nova): espelho de corpo inteiro em z=0, sala pra +z, porta da frente na parede direita, janela na esquerda ----------
const SW=14,SD=12,SH=8.4,EX=1.9,EY0=.3,EY1=7.4,DZ=5.0;
function salaMont(g){const mp=mat('#fff',{t:'papel|#b9d4c0|#a6c6ae',rx:3,ry:2,roughness:.95}),md=mat('#fff',{t:'tabua|#7a4a2a|#5e3820',rx:1,ry:1});
 E.chao(g,'tabua|#9a6a42|#7e5434',1,0,SD/2+3,SW,SD+8,0);
 const W=[bloco(g,mp,SW/2-EX,SH,.3,-(EX+(SW/2-EX)/2),0,-.15,0),bloco(g,mp,SW/2-EX,SH,.3,EX+(SW/2-EX)/2,0,-.15,0),bloco(g,mp,2*EX,EY0,.3,0,0,-.15,0),bloco(g,mp,2*EX,SH-EY1,.3,0,EY1,-.15,0),
  bloco(g,mp,.3,SH,SD,-SW/2,0,SD/2,0),bloco(g,mp,.3,SH,DZ,SW/2,0,DZ/2,0),bloco(g,mp,.3,SH,SD-DZ-2.4,SW/2,0,DZ+2.4+(SD-DZ-2.4)/2,0),bloco(g,mp,.3,SH-5.8,2.4,SW/2,5.8,DZ+1.2,0),bloco(g,mat('#e6efe6'),SW,.2,SD,0,SH,SD/2,0)];W.forEach(w=>w.castShadow=false);
 bloco(g,mat('#5e3820'),SW,.5,.1,0,0,.05,.02);
 // moldura dourada do espelhão
 const mo=mat('#c9963f',{metalness:.55,roughness:.35});bloco(g,mo,2*EX+.6,.36,.3,0,EY1,.06,.08);bloco(g,mo,.34,EY1+.2,.3,-EX-.15,0,.06,.08);bloco(g,mo,.34,EY1+.2,.3,EX+.15,0,.06,.08);bola(g,mo,.4,0,EY1+.5,.1,1.4,1,.5);
 // porta da frente (dobradiça em z=DZ), batente e trinco
 bloco(g,md,.4,6.0,.3,SW/2-.05,0,DZ-.1,.05);bloco(g,md,.4,6.0,.3,SW/2-.05,0,DZ+2.5,.05);bloco(g,md,.4,.3,2.9,SW/2-.05,5.8,DZ+1.2,.05);
 const dp=grupo(g,SW/2,0,DZ);const fol=grupo(dp,0,0,0);bloco(fol,mat('#fff',{t:'tabua|#6b3f2a|#4c2a1c',rx:1,ry:2}),.2,5.75,2.38,0,0,1.19,.05);bola(fol,mat('#d9a23a',{metalness:.6,roughness:.3}),.15,-.18,2.8,2.0);for(const y of[1.2,3.4])bloco(fol,mat('#4c2a1c'),.24,.12,2.2,0,y,1.19,.03);
 // janela da chuva na parede esquerda
 E.janelao(g,-SW/2+.12,2.6,6.4,{noite:1,ry:PI/2,cort:'#6a8a7a'});
 // quadros, cômoda, sofá, tapete, lustre, relógio, abajur
 const Q=[E.quadro(g,-4.4,6.4,.45,{w:1.5,h:1.9,cor:'#d9a23a'}),E.quadro(g,4.4,6.2,.45,{w:1.3,h:1.5,cor:'#8a5a9a'}),E.quadro(g,-SW/2+.15,5.0,2.6,{ry:PI/2,cor:'#3f9f95',w:1.2,h:1.4}),E.quadro(g,SW/2-.15,4.8,9.4,{ry:-PI/2,cor:'#c85a4a',w:1.3,h:1.6})];
 const cm=grupo(g,-4.6,0,1.0);bloco(cm,md,2.6,2.2,1.2,0,0,0,.06);for(const x of[-.7,.7])cil(cm,mat(x<0?'#c98fd0':'#8ac0d0',{roughness:.3}),.22,.16,.7,x,2.2,0,12);
 E.sofa(g,-5.2,8.0,'#8f4a5a',PI/2);E.tapete(g,0,6.2,6.5,4.2,'#6a3a4a','#e8c89a');E.lustre(g,0,SH,6,{cor:'#d9a23a',on:1,i:10});E.planta(g,5.6,1.0,1.1);
 const rel=L.relogio(g,4.2,2.0,1.0,.8,5.2,0);
 const ab=grupo(g,-5.6,0,10.6);cil(ab,mat('#5e3820'),.5,.6,2.2,0,0,0,10);cil(ab,mat('#f3d9a8',{emissive:'#ffb860',emissiveIntensity:.8}),.5,.8,.9,0,2.2,0,12);lampadaLuz(ab,'#ffc890',10,11,0,3,0);
 // varanda lá fora (chão, poste, cerca, árvore e casa)
 bloco(g,mat('#fff',{t:'pedra|#5a5f6a|#4a4f5a',rx:3,ry:4}),9,.1,14,SW/2+4.5,-.1,6,.02);E.cerca(g,SW/2+1,SW/2+9,12.5,'#c8c0b0');
 const ps=grupo(g,SW/2+5,0,3.2);cil(ps,mat('#2a2a30'),.12,.16,6,0,0,0,8);bola(ps,luzm('#ffd890',3),.35,0,6.2,0);lampadaLuz(ps,'#ffd28a',26,18,0,6,0);
 E.arvore(g,SW/2+8,0,{s:1.3,cor:'#2f5a3a',tipo:'pinho',semente:3});E.casa(g,SW/2+14,8,{cor:'#6a7a9a',ry:-PI/2,acesa:1});
 const pn=grupo(g,1.2,0,2.4);for(let i=0;i<5;i++)bloco(pn,mat('#fff',{t:'listra|#efe2cc|#e6d6bc',rx:.6,roughness:1}),.9,.06,1.4,-1.8+i*.8,.02+.03*(i%2),.2*S(i*2),.03);pn.rotation.y=.4;
 return {g,porta:dp,Q,rel,pn}}
function sala(cl='terrordentro',o={}){const s=cena(cl,{raio:14,foco:[0,3,3],nuvens:false});s.userData.sol.intensity*=.4;
 const R=grupo(s,0,0,0),M=grupo(s,0,0,0);M.scale.z=-1;s.A=salaMont(R);s.Bm=salaMont(M);s.R=R;s.M=M;
 const vm=new T.MeshStandardMaterial({color:'#dfe6ff',transparent:true,opacity:.08,roughness:.05,depthWrite:false});const v=new T.Mesh(new T.PlaneGeometry(2*EX,EY1-EY0),vm);v.position.set(0,(EY0+EY1)/2,.03);R.add(v);s.vidro=vm;
 for(let i=0;i<5;i++){const r=new T.Mesh(new T.PlaneGeometry(.06,1.6+i*.2),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.06,depthWrite:false,fog:false}));r.position.set(-1.4+i*.4,EY1-1.4-i*.2,.04);r.rotation.z=.7;R.add(r)}
 const bm=new T.MeshBasicMaterial({color:'#08060f',transparent:true,opacity:o.br??.18,depthWrite:false,fog:false});const bp=new T.Mesh(new T.PlaneGeometry(2*EX,EY1-EY0),bm);bp.position.set(0,(EY0+EY1)/2,-.02);R.add(bp);s.breu=bm;
 // ondas no vidro (quem atravessa o espelho)
 const OND=[0,1,2,3].map(i=>{const m=new T.Mesh(new T.TorusGeometry(1,.035,6,48),new T.MeshBasicMaterial({color:'#e8f6ff',transparent:true,opacity:0,depthWrite:false,fog:false}));m.position.set(0,3.6,.06);R.add(m);return m});
 s.onda=(t,t0,x=0,y=3.6)=>OND.forEach((m,i)=>{const u=t-t0-i*.18;m.visible=u>0&&u<1.4;if(!m.visible)return;m.position.set(x,y,.06);m.scale.setScalar(.2+u*1.6);m.material.opacity=.7*(1-u/1.4)});
 // chuva só lá fora (porta) e luz quente perto dos rostos
 E.enxame(s,new T.BoxGeometry(.025,.8,.025),new T.MeshBasicMaterial({color:'#cfe2ff',transparent:true,opacity:.45}),160,(i,t,o)=>{const u=((t*1.3+i*.0731)%1);o.x=SW/2+.8+((i*.618)%1)*9;o.z=((i*.377)%1)*13;o.y=10-11*u});
 E.enxame(s,new T.BoxGeometry(.025,.8,.025),new T.MeshBasicMaterial({color:'#cfe2ff',transparent:true,opacity:.4}),90,(i,t,o)=>{const u=((t*1.3+i*.0913)%1);o.x=-SW/2-1-((i*.618)%1)*6;o.z=2+((i*.377)%1)*9;o.y=10-11*u});
 lampadaLuz(R,'#ffc890',o.quente??16,12,0,5.8,7.4);lampadaLuz(R,'#ffb878',8,12,-3,4,10);
 s.ticks.push(t=>{for(const a of[s.A,s.Bm])a.rel.userData.hora?.(3,(t*20)%60)});
 if(o.menina)s.men=B(M,MENINA);return s}
// par: personagem de verdade (R) e o reflexo (M), atrasado um segundo
const par=(s,o,om=o)=>{const a=B(s.R,o),b=B(s.M,om);return{a,b,poe(t,f,bf){a.poe(t,f(t));b.poe(t-1,(bf||f)(t-1))}}};
const molhado=(s,q)=>E.enxame(s,new T.SphereGeometry(.07,6,4),new T.MeshStandardMaterial({color:'#bfe0ff',roughness:.05,transparent:true,opacity:.8}),26,(i,t,o)=>{q.raiz.updateMatrixWorld(true);const p=q.raiz.position,u=((t*1.6+i*.13)%1);o.x=p.x+.6*S(i*2.3);o.z=p.z+.4*C(i*1.7);o.y=4.2-4.2*u;o.s=1-.5*u});
// câmeras da sala
const SV={p:[2.6,5.6,11.2],a:[-.2,3.6,1],f:42},SV2={p:[1.6,5.2,10.2],a:[-.2,3.6,1],f:40};      // a sala toda, espelho no fundo
const SP={p:[6.0,4.6,10.0],a:[6.2,3.0,5.6],f:42};                                            // porta
const RF={p:[1.6,4.6,9.4],a:[0,3.8,-3],f:38},RF2={p:[1.0,4.4,8.4],a:[0,3.8,-3],f:36};          // olhando o espelho (reflexos de frente)
const RA={p:[.6,4.2,-.2],a:[0,3.6,5],f:36},RA2={p:[.4,4.1,.4],a:[0,3.6,5],f:34};              // do espelho pra sala (rostos de verdade)
const VO_=ELENCO.vo;
const VX=-1.6,VZ=3.4,PXp=1.5,PZp=3.6;
const CL=(x,y,z,dx,dz,d=4.4,f=32,o={})=>{const n=Math.hypot(dx,dz)||1;dx/=n;dz/=n;return[{p:[x+dx*d*1.06,y+.2,z+dz*d*1.06],a:[x,y,z],f},{p:[x+dx*d*.93,y+.12,z+dz*d*.93],a:[x,y,z],f:f-2},{abre:.55,foco:[x,y,z],...o}]};   // marcas da vó e do Pipo
// a vó e a menina no espelho (a menina imita a vó, atrasada)
const voPar=(s,f,o={})=>{const v=B(s.R,VO_),m=B(s.M,MENINA);return{v,m,poe(t){v.poe(t,f(t));if(o.parada)m.poe(t,{x:VX,z:VZ,ry:PI*.85,pose:'idle',cara:o.cm||'neutro',olha:[0,0],...(o.mp||{})});else{const g=f(t-1);m.poe(t-1,{...g,cara:o.cm||g.cara})}}}};
// pedra, papel e tesoura
const SEQ=['pedra','papel','tesoura','pedra'];
const jogoMao=(q,pele,s=1.3)=>{const h=K.maoJogo(null,pele,{s});q.pega(h,'D',0,-.45,.15,[0,0,PI]);return h};
const balanca=(q,h,t,tr,tipo)=>{const a=t-tr;if(a<0){q.bracoD.rotation.x=-1.0-.55*Math.abs(S((t-tr)*PI*2.2));h.userData.tipo('pedra')}else{q.bracoD.rotation.x=-1.35;h.userData.tipo(tipo)}};

// ================= PLANOS =================
// 1 — abertura: close no Pipo de pijama na sala, câmera se afasta: o espelhão, a vó e a menina lá dentro
p(1,0,({D,em})=>{const s=sala('terrordentro',{quente:14}),q=par(s,PIJ),V=voPar(s,t=>({x:VX,z:VZ,ry:.3,pose:'idle',cara:'sorriso',olha:[.3,0]})),tc=em(1,'cidade',0,true);lampadaLuz(s,'#ffc890',10,6,1.8,4.6,8.2);
 return{s,f:(t,c,v)=>{q.poe(t,u=>({x:PXp,z:PZp,ry:0,pose:'idle',cara:[[0,'medo'],[tc,'neutro']],fala:u==t?v:0,olha:[0,0]}));V.poe(t);const u=io((t-tc+.15)/1.7);
 c.faz(t,u,{p:[1.5,3.5,PZp+3.6],a:[PXp,3.3,PZp],f:32},{p:[3.2,5.8,14.2],a:[-.2,3.6,1.2],f:42},{abre:lerp(.7,.3,u),foco:t<tc?[PXp,3.3,PZp]:[0,3.6,2]})}}},{n:'abertura'});
p(1,'atrasa',({D})=>{const s=ban('dentronoite'),q=B(s.R,PIJ),r=B(s.M,PIJ),Pz=[[0,'idle'],[.15,'acenar']];return{s,f:(t,c)=>{noBanq(q,t,{pose:Pz,cara:'neutro'});noBanq(r,t-1,{pose:Pz,cara:'neutro'});via(t,D,c,OM,OM2,FC)}}},{varre:1});
// 2 — recapitulação: o reflexo na frente, gritando, e sumiu
p(2,0,({D})=>{const s=ban('terrordentro'),r=B(s.M,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.25;const pp=papel(s,'LEVA\nGUARDA-CHUVA');return{s,f:(t,c)=>{noBanq(r,t,{pose:'estica',cara:'esperto',olha:[0,0]});r.bracoE.rotation.x=r.bracoD.rotation.x=-1.4;pp.position.set(0,lerp(3.4,4.3,out(clamp(t/.5))),-1.1);via(t,D,c,{p:[1.6,4.5,2.6],a:[0,4.0,-1.1],f:44},{p:[1.2,4.4,2.0],a:[0,4.0,-1.1],f:41},{foco:[0,4,-1.1]});c.sat=.7}}},{varre:1});
p(2,'gritou',grito({A:{p:[1.8,4.6,4.8],a:[0,4.0,-1],f:38},Z:{p:[1.3,4.5,4.0],a:[0,4.0,-1],f:36}}),{varre:1});
// 3 — a menina no espelho da vó escreveu: essa aí não sou eu
p(3,0,({D})=>{const s=quartoVo('terrordentro',{pano:0,menina:1});s.breu.opacity=.22;lampadaLuz(s.M,'#9ad0c8',14,10,0,4.4,1);lampadaLuz(s.M,'#ffd0a0',6,6,.6,3.6,.2);const q=B(s.R,PIJ);return{s,f:(t,c)=>{s.men.poe(t,{x:.2,z:1.0,ry:PI,pose:'idle',cara:'neutro',olha:[0,0]});q.poe(t,{x:-1.4,z:3.2,ry:PI-.15,pose:'idle',cara:'medo'});via(t,D,c,{p:[2.4,4.8,8.4],a:[0,3.4,-1.6],f:40},{p:[1.6,4.4,6.6],a:[0,3.4,-1.6],f:37},{foco:[0,3.2,-1.2]})}}},{varre:1});
p(3,'escreveu',({D})=>{const s=quartoVo('terrordentro',{pano:0,menina:1});s.breu.opacity=.2;lampadaLuz(s.M,'#9ad0c8',14,10,0,4.4,1);const bm=new T.Mesh(new T.PlaneGeometry(3.0,3.4),new T.MeshBasicMaterial({color:'#dfe8ee',transparent:true,opacity:.35,depthWrite:false}));bm.position.set(0,3.6,.05);s.add(bm);['ESSA AÍ','NÃO','SOU EU'].forEach((w,i)=>texto(s,w,{h:.5,cor:'#2a3340',borda:null,x:0,y:4.6-i*.62,z:.07,fonte:'900 110px Fredoka'}));
 return{s,f:(t,c)=>{s.men.poe(t,{x:.2,z:1.0,ry:PI,pose:'apontar',cara:'neutro',olha:[0,0]});s.men.bracoD.rotation.x=-1.6;via(t,D,c,{p:[.3,4.0,4.4],a:[0,3.8,-1],f:34},{p:[.2,4.0,3.6],a:[0,3.8,-1],f:30},{abre:.4,foco:[0,3.9,.1]})}}});
// 4 — bateram na porta de novo, três vezes
const bate=(s,t,lista,forca=1)=>{const k=lista.reduce((a,d)=>a+(t>d?Math.exp(-(t-d)*12):0),0);s.A.porta.children[0].position.x=-.12*k*forca;s.Bm.porta.children[0].position.x=-.12*k*forca;return k};
p(4,0,({D,em})=>{const s=sala('terrordentro'),q=par(s,PIJ),tb=em(4,'bateram');return{s,f:(t,c)=>{const L0=[tb,tb+.35,tb+.7];bate(s,t,L0);q.poe(t,u=>({x:PXp+.6,z:PZp+1,ry:lerp(-.2,PI/2+.2,io(clamp((u-tb)/.4))),pose:'idle',cara:'susto'}));via(t,D,c,{p:[-2.6,5.0,11.2],a:[4.4,3.4,5.6],f:42},{p:[-1.6,4.8,10.4],a:[4.8,3.2,5.8],f:40},{foco:[3,3.4,5.6]});L0.forEach(d=>c.bate(t-d,.15))}}},{varre:1});
p(4,'Três',({D})=>{const s=sala('terrordentro');lampadaLuz(s,'#ffd28a',8,6,6.2,3.0,6.4);const L0=[.05,.4,.75];return{s,f:(t,c)=>{bate(s,t,L0);via(t,D,c,{p:[3.6,3.4,7.8],a:[7,3.0,6.2],f:40},{p:[4.2,3.3,7.4],a:[7,3.0,6.2],f:36},{abre:.45,foco:[7,3,6.2]});L0.forEach(d=>c.bate(t-d,.2))}}});
// 5 — a vó sorriu: não abre, meu amor
p(5,0,({D})=>{const s=sala('terrordentro'),V=voPar(s,t=>({x:VX,z:VZ,ry:.5,pose:'idle',cara:[[0,'neutro'],[.5,'sorriso']],olha:[.4,0]}));lampadaLuz(s,'#ffc890',10,6,-.6,5,7.6);return{s,f:(t,c)=>{V.poe(t);via(t,D,c,...CL(VX,3.9,VZ,.55,.85,6.4,36))}}},{varre:1});
p(5,'Não',({D})=>{const s=sala('terrordentro'),V=voPar(s,t=>({x:VX,z:VZ,ry:.5,pose:[[0,'idle'],[.4,'apontar']],cara:'sorriso',olha:[.4,0]}));lampadaLuz(s,'#ffc890',10,5,-1.0,4.8,7.2);return{s,f:(t,c,v)=>{V.v.poe(t,{x:VX,z:VZ,ry:.5,pose:[[0,'idle'],[.4,'acenar']],cara:'sorriso',olha:[.4,0],fala:v});V.m.poe(t-1,{x:VX,z:VZ,ry:.5,pose:'idle',cara:'neutro'});via(t,D,c,...CL(VX,3.9,VZ,.4,1,4.6,32))}}});
// 6 — dentro do vidro, a menina fazia que sim: abre
p(6,0,({D})=>{const s=sala('terrordentro',{menina:1,br:.25}),v=B(s.R,VO_),q=B(s.R,PIJ);lampadaLuz(s.M,'#9ad0c8',12,8,VX,4.4,2.6);return{s,f:(t,c)=>{v.poe(t,{x:VX,z:VZ,ry:.5,pose:'idle',cara:'sorriso',olha:[.4,0]});q.poe(t,{x:PXp+.6,z:PZp+1,ry:-.6,pose:'idle',cara:'medo'});s.men.poe(t,{x:VX+.8,z:1.6,ry:PI,pose:'idle',cara:'neutro',olha:[0,0]});s.men.cabeca.rotation.x=.25*Math.abs(S(t*4));via(t,D,c,{p:[-3.4,5.0,11.4],a:[VX+.8,3.2,-1.6],f:38},{p:[-2.8,4.8,10.4],a:[VX+.8,3.2,-1.6],f:36},{foco:[VX+.8,3,-1.6]})}}},{varre:1});
p(6,'Abre.',({D})=>{const s=sala('terrordentro',{menina:1,br:.2});lampadaLuz(s.M,'#9ad0c8',12,8,VX+.8,3.4,.2);return{s,f:(t,c)=>{s.men.poe(t,{x:VX+.8,z:1.4,ry:PI,pose:'idle',cara:'decidido',olha:[0,0],fala:Math.abs(S(PI*clamp(t/.5)))});s.men.cabeca.rotation.x=.3*Math.abs(S(t*5));via(t,D,c,{p:[VX+.9,3.2,4.6],a:[VX+.8,3.0,-1.4],f:34},{p:[VX+.85,3.15,3.9],a:[VX+.8,3.0,-1.4],f:32},{abre:.5,foco:[VX+.8,3,-1.2]})}}});
// 7 — seis batidas; os quadros entortaram
p(7,0,({D})=>{const s=sala('terrordentro'),q=par(s,PIJ),V=voPar(s,t=>({x:VX,z:VZ,ry:.5,pose:'idle',cara:'sorriso',olha:[.5,0]}));const L0=[.1,.42,.74,1.06,1.38,1.7];return{s,f:(t,c)=>{bate(s,t,L0,1.5);q.poe(t,()=>({x:PXp,z:PZp,ry:PI/2,pose:'idle',cara:'medo',lado:.04*S(t*20)}));V.poe(t);via(t,D,c,SV,SV2,{foco:[2,3.6,4.6]});L0.forEach(d=>c.bate(t-d,.18))}}},{varre:1});
p(7,'Os',({D})=>{const s=sala('terrordentro');return{s,f:(t,c)=>{const k=io(clamp(t/.8));for(const a of[s.A,s.Bm])a.Q.forEach((q,i)=>{if(q)q.rotation.z=(i%2?1:-1)*.35*k+.05*S(t*20)*(1-k)});via(t,D,c,{p:[-.4,4.6,8.4],a:[-4.4,5.2,0],f:42},{p:[-1.4,4.8,7.4],a:[-4.4,5.2,0],f:40},{foco:[-4.4,5.2,0]});c.bate(t-.1,.15)}}});
// 8 — quem tava mentindo? o Pipo entre a vó e o espelho
p(8,0,({D})=>{const s=sala('terrordentro',{menina:1,br:.22}),q=B(s.R,PIJ),v=B(s.R,VO_);lampadaLuz(s,'#ffc890',12,6,.6,5,8.4);return{s,f:(t,c)=>{const o=S(t*3.2);q.poe(t,{x:.4,z:4.8,ry:PI+.9*o,pose:'pensar',cara:'duvida',olha:[o,0]});v.poe(t,{x:VX,z:VZ,ry:.5,pose:'idle',cara:'sorriso'});s.men.poe(t,{x:VX,z:VZ,ry:.5,pose:'idle',cara:'neutro'});via(t,D,c,{p:[2.4,5.2,13.6],a:[-.4,3.4,2],f:42},{p:[1.6,5.0,12.6],a:[-.4,3.4,2],f:40},{foco:[.4,3.3,4.8]})}}},{varre:1});
// 9 — o tio perdendo pro espelho (lembrança, sépia)
p(9,0,({D})=>{const s=sala('terrordentro'),q=B(s.R,PIJ);lampadaLuz(s,'#ffc890',12,5,1.4,4.6,7.2);return{s,f:(t,c)=>{q.poe(t,{x:PXp,z:PZp,ry:.2,pose:[[0,'pensar'],[.9,'apontar']],cara:[[0,'duvida'],[.9,'esperto']],olha:[.2,.3]});via(t,D,c,...CL(PXp,3.3,PZp,-.15,1,4.6,32))}}});
p(9,'perdendo',({D})=>{const s=ban('sepia'),a=B(s.R,ELENCO.tio),b=B(s.M,ELENCO.tio),ha=jogoMao(a,'#d59463'),hb=jogoMao(b,'#d59463');return{s,f:(t,c)=>{a.poe(t,{x:.3,z:3.6,ry:PI,pose:'apontar',cara:t<.9?'decidido':'bravo'});b.poe(t,{x:.3,z:3.6,ry:PI,pose:'apontar',cara:t<.9?'esperto':'rindo'});balanca(a,ha,t,.9,'tesoura');balanca(b,hb,t,.6,'pedra');c.sat=.5;via(t,D,c,{p:[-2.8,6.0,8.2],a:[.4,4.4,-3.4],f:40},{p:[-2.2,5.7,7.0],a:[.4,4.5,-3.4],f:38},{foco:[.3,4.4,-3.6]})}}},{varre:1});
// 10, 11 — vó, joga comigo? ela riu: agora, menino?
p(10,0,({D})=>{const s=sala('terrordentro'),q=par(s,PIJ),hq=jogoMao(q.a,'#eeb083');jogoMao(q.b,'#eeb083');return{s,f:(t,c,v)=>{q.poe(t,u=>({x:lerp(PXp,.9,io(clamp(u/.6))),z:PZp,ry:-PI/2,pose:'apontar',cara:'decidido',olha:[0,0],fala:u==t?v:0}));q.a.bracoD.rotation.x=-1.3;via(t,D,c,{p:[-1.4,4.0,10.4],a:[.9,3.2,PZp],f:36},{p:[-1.0,3.9,9.6],a:[.9,3.2,PZp],f:34},{abre:.55,foco:[.9,3.2,PZp]})}}},{varre:1});
p(11,0,({D})=>{const s=sala('terrordentro'),V=voPar(s,t=>({x:VX,z:VZ,ry:PI/2,pose:[[0,'idle'],[.1,'festa']],cara:'rindo',olha:[0,0],up:.12*Math.abs(S(t*9))}));lampadaLuz(s,'#ffc890',12,5,-.6,4.6,6.6);return{s,f:(t,c)=>{V.poe(t);via(t,D,c,...CL(VX,3.9,VZ,.75,.65,5.0,34))}}});
// 12–15 — o jogo: a mão dela sempre abre antes
const JX=-1.55,JP=1.55;
const partida=(tP,tV,tipoP,tipoV,o={})=>({D,em})=>{const s=sala('terrordentro',{menina:o.men?1:0}),q=B(s.R,PIJ),v=B(s.R,VO_),hq=jogoMao(q,'#eeb083',1.3),hv=jogoMao(v,'#d59463',1.3);lampadaLuz(s,'#ffc890',12,6,0,5.2,7);const r=o.men?null:B(s.M,PIJ),hr=r&&jogoMao(r,'#eeb083',1.3);const m=o.men?s.men:B(s.M,MENINA),hm=jogoMao(m,'#d59463',1.3);
 const T1=typeof tP=='function'?tP(em):tP,T2=typeof tV=='function'?tV(em):tV;
 return{s,f:(t,c)=>{q.poe(t,{x:JP,z:PZp,ry:-PI/2,pose:'apontar',cara:t>T1?(o.cp||'susto'):'decidido',olha:[0,-.2]});v.poe(t,{x:JX,z:PZp,ry:PI/2,pose:'apontar',cara:t>T2?(o.cv||'rindo'):'esperto',olha:[0,-.2],up:t>T2&&o.pula?.15*Math.abs(S(t*9)):0});balanca(q,hq,t,T1,tipoP);balanca(v,hv,t,T2,tipoV);
  if(r){r.poe(t-1,{x:JP,z:PZp,ry:-PI/2,pose:'apontar',cara:'decidido'});balanca(r,hr,t-1,T1,tipoP)}m.poe(t-1,{x:JX,z:PZp,ry:PI/2,pose:'apontar',cara:'neutro'});balanca(m,hm,t-1,T2,tipoV);
  via(t,D,c,o.A||{p:[.2,4.4,10.8],a:[0,3.1,PZp],f:36},o.Z||{p:[.1,4.2,9.8],a:[0,3.1,PZp],f:34},{abre:.45,foco:[0,3.1,PZp]})}}};
const MAOS={p:[.3,5.0,PZp+4.6],a:[0,2.8,PZp],f:36},MAOS2={p:[.2,4.8,PZp+4.1],a:[0,2.8,PZp],f:34};
p(12,0,partida(em=>em(12,'pedra')-1.25,em=>em(12,'pedra')-1.35,'pedra','pedra',{A:{p:[2.6,5.4,12.6],a:[0,3.2,2.5],f:40},Z:{p:[1.8,5.0,11.6],a:[0,3.2,2.5],f:38}}),{varre:1});
p(12,'Ela',partida(.25,.05,'pedra','papel',{A:MAOS,Z:MAOS2}));
p(13,0,partida(em=>em(13,'tesoura')-1.0,em=>em(13,'tesoura')-1.2,'tesoura','pedra',{cp:'bravo',A:{p:[-2.4,4.8,12],a:[0,3.2,2],f:38},Z:{p:[-1.6,4.6,11],a:[0,3.2,2],f:36}}),{varre:1});
p(13,'Ela',partida(.25,.05,'tesoura','pedra',{A:{p:[-.3,5.0,PZp+4.6],a:[0,2.8,PZp],f:36},Z:{p:[-.2,4.8,PZp+4.1],a:[0,2.8,PZp],f:34}}));
p(14,0,({D})=>{const s=sala('terrordentro',{menina:1}),q=B(s.R,PIJ),v=B(s.R,VO_),hq=jogoMao(q,'#eeb083',1.3),hv=jogoMao(v,'#d59463',1.3),hm=jogoMao(s.men,'#d59463',1.3);lampadaLuz(s,'#ffc890',12,6,0,5.2,7);const ti=['pedra','papel','tesoura'];
 return{s,f:(t,c)=>{const k=Math.floor(t/.42),a=t-k*.42,meu=ti[k%3],dela=ti[(k+1)%3];q.poe(t,{x:JP,z:PZp,ry:-PI/2,pose:'apontar',cara:k%2?'bravo':'susto'});v.poe(t,{x:JX,z:PZp,ry:PI/2,pose:'apontar',cara:'rindo'});balanca(q,hq,a,.3,meu);balanca(v,hv,a,.18,dela);s.men.poe(t,{x:JX,z:PZp,ry:PI/2,pose:'apontar',cara:'neutro'});balanca(s.men,hm,a-.1,.18,dela);
 c.faz(t,io(t/D),{p:[3.6,5.6,12.4],a:[0,3.2,3],f:40},{p:[-3.0,5.2,12],a:[0,3.2,3],f:40},{abre:.4,foco:[0,3.2,PZp]})}}},{varre:2});
p(15,0,partida(1.6,.6,'papel','tesoura',{cv:'esperto',A:{p:[0,5.4,PZp+5.6],a:[0,2.9,PZp],f:32},Z:{p:[0,5.0,PZp+5.0],a:[0,2.9,PZp],f:30}}),{varre:1});
p(15,'abria',({D})=>{const s=sala('terrordentro'),q=B(s.R,PIJ),v=B(s.R,VO_),hq=jogoMao(q,'#eeb083',1.3),hv=jogoMao(v,'#d59463',1.3);lampadaLuz(s,'#ffc890',12,6,0,5.2,7);return{s,f:(t,c)=>{const tt=t*.45;q.poe(t,{x:JP,z:PZp,ry:-PI/2,pose:'apontar',cara:'decidido'});v.poe(t,{x:JX,z:PZp,ry:PI/2,pose:'apontar',cara:'esperto'});balanca(q,hq,tt,.75,'pedra');balanca(v,hv,tt,.3,'papel');c.sat=.6;
 via(t,D,c,{p:[.2,4.8,PZp+4.2],a:[0,2.8,PZp],f:32},{p:[.1,4.6,PZp+3.8],a:[0,2.8,PZp],f:30},{abre:.4,foco:[0,2.8,PZp]})}}});
// 16 — ninguém aqui fora ganha dez vezes seguidas: só reflexo
p(16,0,({D})=>{const s=sala('terrordentro'),q=B(s.R,PIJ);lampadaLuz(s,'#ffc890',10,5,1.6,4.6,7.8);return{s,f:(t,c)=>{q.poe(t,{x:JP+.3,z:PZp,ry:-.3,pose:[[0,'idle'],[1.6,'rosto']],cara:[[0,'duvida'],[1.4,'medo']],olha:[-.3,0]});via(t,D,c,...CL(JP+.3,3.3,PZp,.25,1,4.4,32))}}},{varre:1});
p(16,'Só',({D})=>{const s=sala('terrordentro',{br:.28}),V=voPar(s,t=>({x:VX,z:VZ,ry:PI*.85,pose:'idle',cara:'sorriso',olha:[0,0]}));lampadaLuz(s.M,'#9ad0c8',12,8,VX,4.4,2.6);return{s,f:(t,c)=>{V.poe(t);via(t,D,c,{p:[-3.6,5.0,10],a:[VX,3.8,-3],f:40},{p:[-3.0,4.8,9.0],a:[VX,3.6,-3],f:36},{foco:[VX,3.4,-4]})}}},{varre:1});
// 17 — ela parou de sorrir
p(17,0,({D})=>{const s=sala('terrordentro',{quente:6}),v=B(s.R,VO_);lampadaLuz(s,'#9ad0c8',10,5,-1.0,4.8,7.2);return{s,f:(t,c)=>{v.poe(t,{x:VX,z:VZ,ry:.5,pose:'idle',cara:[[0,'sorriso'],[.35,'neutro']],olha:[.4,0]});via(t,D,c,...CL(VX,3.9,VZ,.55,.85,4.4,30))}}});
// 18 — doze batidas; a porta envergou
p(18,0,({D})=>{const s=sala('terrordentro');const L0=[...Array(12)].map((_,i)=>.05+i*.17);return{s,f:(t,c)=>{bate(s,t,L0,2);via(t,D,c,{p:[-1.6,4.8,10.6],a:[6.4,3.4,6],f:38},{p:[.4,4.6,10.2],a:[6.6,3.2,6],f:36},{foco:[6.6,3.2,6]});L0.forEach(d=>c.bate(t-d,.12))}}},{varre:1});
p(18,'A',({D})=>{const s=sala('terrordentro');lampadaLuz(s,'#ffd28a',10,7,6.0,3.0,6.4);return{s,f:(t,c)=>{const k=io(clamp(t/.5));for(const a of[s.A,s.Bm]){const f=a.porta.children[0];f.scale.set(1,1,1);f.rotation.y=0;f.position.x=-.45*k-.06*Math.abs(S(t*14));f.scale.x=1+2*k}via(t,D,c,{p:[3.4,3.0,8.4],a:[7,3.0,6.2],f:38},{p:[3.8,2.8,7.6],a:[7,3.0,6.2],f:34},{abre:.4,foco:[7,3,6.2]});c.bate(t-.1,.35)}}});
// 19 — eu corri; ela chegou primeiro, ela sempre chega primeiro
p(19,0,({D})=>{const s=sala('terrordentro'),q=par(s,PIJ);return{s,f:(t,c)=>{q.poe(t,u=>{const k=clamp(u/D);return{x:lerp(PXp,5.2,k),z:lerp(PZp,6.4,k),ry:PI/2-.2,pose:'correr',cara:'decidido'}});via(t,D,c,{p:[-3.6,4.4,10.6],a:[3,3.4,5.6],f:40},{p:[-2.0,4.2,10.8],a:[4.6,3.4,6],f:38},{foco:[3.6,3.4,5.8]})}}},{varre:1});
p(19,'Ela',({D})=>{const s=sala('terrordentro'),v=B(s.R,VO_),q=B(s.R,PIJ);lampadaLuz(s,'#ffc890',12,6,4.6,4.8,7.8);return{s,f:(t,c)=>{const k=out(clamp(t/.25));v.poe(t,{x:lerp(4.4,6.0,k),z:6.3,ry:-PI/2,pose:'idle',cara:'sorriso',olha:[0,0],sq:t>.25?.15*Math.exp(-(t-.25)*8):0});q.poe(t,{x:3.6,z:6.9,ry:PI/2,pose:[[0,'correr'],[.2,'cima']],cara:'susto'});via(t,D,c,{p:[2.2,4.6,10.6],a:[5.2,3.8,6.4],f:36},{p:[2.6,4.4,9.6],a:[5.4,3.8,6.4],f:33},{foco:[5.6,3.8,6.4]});c.bate(t-.25,.2)}}},{varre:2});
p(19,'sempre',({D})=>{const s=sala('terrordentro'),v=B(s.R,VO_);lampadaLuz(s,'#ffc890',10,5,4.4,4.6,6.6);return{s,f:(t,c)=>{v.poe(t,{x:6.0,z:6.3,ry:-PI/2,pose:'idle',cara:'sorriso',olha:[0,.1]});v.cabeca.rotation.z=.2*io(clamp(t/1));via(t,D,c,...CL(6,3.9,6.3,-1,.2,4.4,30))}}});
// 20 — joguei o pano do espelho em cima dela
const panoSolto=(p)=>{const g=grupo(p),m=mat('#fff',{t:'listra|#efe2cc|#e6d6bc',rx:.6,roughness:1,side:T.DoubleSide}),F0=[];for(let i=0;i<7;i++)F0.push(bloco(g,m,.5,3.6,.06,-1.5+i*.5,-3.6,0,.02));return{g,F0}};
p(20,0,({D})=>{const s=sala('terrordentro'),v=B(s.R,VO_),q=B(s.R,PIJ),P0=panoSolto(s.R);lampadaLuz(s,'#ffc890',12,7,4.4,5.0,8.4);return{s,f:(t,c)=>{const k=clamp((t-.5)/.8),y=lerp(3.2,8.4,k)-6*k*k+ (k>=1?0:0);
 v.poe(t,{x:6.0,z:6.3,ry:-PI/2,pose:t<1.3?'idle':'cima',cara:t<1.2?'sorriso':'susto'});q.poe(t,{x:3.8,z:6.8,ry:PI/2,pose:[[0,'agachar'],[.4,'cima'],[.9,'idle']],cara:'decidido'});
 P0.g.position.set(lerp(3.8,6.0,k),k<1?lerp(3.6,9.6,k)-4*k*k*1.2:5.2,lerp(6.8,6.3,k));P0.g.rotation.set(.0,PI/2,0);P0.F0.forEach((f,i)=>{f.rotation.x=(1-k)*.6*S(i+t*10)+(k>=1?.15*(i%2?1:-1):0);f.scale.y=k>=1?1:.4+.6*k});
 via(t,D,c,{p:[1.4,4.8,10.8],a:[5.2,3.8,6.4],f:38},{p:[2.0,4.6,10.0],a:[5.4,3.8,6.4],f:36},{foco:[5.4,3.8,6.4]})}}},{varre:1});
// 21 — e abri a porta
p(21,0,({D})=>{const s=sala('terrordentro'),q=B(s.R,PIJ),v=B(s.R,VO_),P0=panoSolto(s.R);P0.g.position.set(5.0,5.2,6.3);P0.g.rotation.y=PI/2;lampadaLuz(s,'#ffd28a',14,9,8,4,6.2);return{s,f:(t,c)=>{const k=io(clamp(t/.55));for(const a of[s.A,s.Bm])a.porta.rotation.y=-1.5*k;v.poe(t,{x:5.0,z:6.3,ry:-PI/2,pose:'cima',cara:'susto',lado:.1*S(t*7)});q.poe(t,{x:6.2,z:5.4,ry:PI/2+.6,pose:'puxar',cara:'decidido'});
 via(t,D,c,{p:[1.8,4.6,9.6],a:[6.6,3.6,5.8],f:38},{p:[2.4,4.4,9.0],a:[6.6,3.6,5.8],f:35},{foco:[6.4,3.6,5.8]});c.bate(t-.5,.2)}}});
// 22 — era eu: magro, de pijama rasgado, ensopado
const portaAberta=(s)=>{for(const a of[s.A,s.Bm])a.porta.rotation.y=-1.5};
p(22,0,({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG),q=B(s.R,PIJ);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#9ad0c8',14,8,9.6,4.6,6.2);lampadaLuz(s,'#ffc890',8,5,5.6,4.4,6.4);return{s,f:(t,c)=>{r.poe(t,{x:8.0,z:6.2,ry:-PI/2,pose:'frio',cara:'medo',lado:.03*S(t*30)});q.poe(t,{x:5.6,z:5.4,ry:PI/2+.3,pose:'cima',cara:'susto'});
 via(t,D,c,{p:[3.0,4.4,8.8],a:[8,3.8,6.2],f:38},{p:[3.6,4.2,8.0],a:[8,3.6,6.2],f:34},{foco:[8,3.6,6.2]})}}},{varre:2});
p(22,'Magro',({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#ffc890',10,5,6.4,4.6,6.4);lampadaLuz(s,'#9ad0c8',14,8,10,5,6);return{s,f:(t,c)=>{r.poe(t,{x:8.0,z:6.2,ry:-PI/2,pose:'frio',cara:'choro',lado:.03*S(t*30)});via(t,D,c,{p:[3.6,2.6,6.8],a:[8,3.0,6.2],f:36},{p:[4.0,3.0,6.6],a:[8,3.1,6.2],f:34},{abre:.5,foco:[8,3.1,6.2]})}}});
// 23 — o meu reflexo; tinha fugido pelo espelho da casa do vizinho
p(23,0,({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#ffc890',10,4,6.6,4.4,6.4);return{s,f:(t,c)=>{r.poe(t,{x:8.0,z:6.2,ry:-PI/2,pose:'frio',cara:'triste'});via(t,D,c,...CL(8,3.2,6.2,-1,.1,4.0,30))}}});
p(23,'Ele',({D})=>{const s=ban('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);s.breu.opacity=.3;s.A.luz.intensity=4;lampadaLuz(s,'#9ad0c8',14,10,0,5,4);return{s,f:(t,c)=>{const k=io(clamp(t/1.6));r.poe(t,{x:0,z:lerp(-3.2,3.4,k),y:lerp(3,0,clamp((t-.9)/.4))*(t>.6?1:1),ry:0,pose:t<1.3?'correr':'andar',cara:'medo'});
 via(t,D,c,{p:[3.6,5.2,9.6],a:[0,4,0],f:40},{p:[3.0,5.0,8.6],a:[0,3.6,1.6],f:38},{foco:[0,3.8,1]});c.sat=.55}}},{varre:2});
// 24 — Não. Abre. Porta. Não era trancar: era pedindo pra entrar
p(24,0,boca('medo'),{varre:1});
p(24,'Porta.',({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#ffc890',10,5,6.4,4.6,6.4);return{s,f:(t,c)=>{r.poe(t,{x:8.0,z:6.2,ry:-PI/2,pose:'empurrar',cara:'medo',fala:Math.abs(S(PI*clamp(t/.5)))});via(t,D,c,{p:[4.4,3.8,7.4],a:[8,3.2,6.2],f:34},{p:[4.8,3.7,7.1],a:[8,3.2,6.2],f:32},{abre:.5,foco:[8,3.2,6.2]})}}},{varre:1});
p(24,'Ele',({D})=>{const s=sala('terrordentro'),q=B(s.R,PIJ);portaAberta(s);lampadaLuz(s,'#ffc890',10,5,4.4,4.4,6.2);return{s,f:(t,c)=>{q.poe(t,{x:6.0,z:5.9,ry:PI/2,pose:[[0,'idle'],[.8,'rosto']],cara:[[0,'susto'],[.8,'triste']]});via(t,D,c,{p:[10.2,3.6,6.1],a:[6,3.3,5.9],f:34},{p:[9.6,3.5,6.0],a:[6,3.3,5.9],f:32},{abre:.6,foco:[6,3.3,5.9]})}}});
p(24,'pedindo',({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#ffc890',10,5,6.4,4.4,6.4);return{s,f:(t,c)=>{r.poe(t,{x:7.8,z:6.2,ry:-PI/2,pose:'segurar',cara:'choro',olha:[0,.2]});r.raiz.position.y=-.15*io(clamp(t/.6));via(t,D,c,{p:[4.4,3.5,6.8],a:[7.8,3.0,6.2],f:32},{p:[4.8,3.4,6.6],a:[7.8,3.0,6.2],f:30},{abre:.6,foco:[7.8,3.0,6.2]})}}});
// 25 — a coisa alta virando a esquina, cheirando o chão (rua na chuva)
const ruaNoite=()=>{const s=cena('terror',{raio:24,foco:[0,2,-4],nuvens:false,extra:{nd:[40,260]}});W.encosta(s,{noite:1,prefZ:-46});E.chao(s,'pedra|#4a4f5a|#3e434e',30);
 for(let i=0;i<5;i++)E.casa(s,-16+i*8,-9,{cor:['#6a7a9a','#8a6a5a','#5a7a6a','#7a6a8a','#6a6a6a'][i],acesa:i%2,s:.9});E.casa(s,14,2,{cor:'#7a8aaa',ry:-PI/2,acesa:1});E.poste(s,-3,-4,{acesa:1,luz:1});E.poste(s,7,-4,{acesa:1,luz:1});lampadaLuz(s,'#ffd28a',30,16,2,6,-3);E.chuva(s,{n:360});E.cerca(s,-14,6,-5.2,'#a8a090');return s};
p(25,0,({D})=>{const s=ruaNoite(),g=K.comprido(s,.95);return{s,f:(t,c)=>{const k=clamp(t/D);g.position.set(lerp(-15,-8,k),0,-6.4);g.rotation.y=PI/2;g.userData.poe(t,{anda:1,fareja:0});via(t,D,c,{p:[2,1.4,10],a:[-9,4.6,-6],f:42},{p:[0,1.6,9],a:[-8,5.2,-6],f:40},{foco:[-9,4,-6.4]})}}},{varre:2});
p(25,'cheirando',({D})=>{const s=ruaNoite(),g=K.comprido(s,.95);lampadaLuz(s,'#9ad0c8',18,10,-5,2,-2);return{s,f:(t,c)=>{g.position.set(lerp(-7,-5.6,t/D),0,-5.4);g.rotation.y=PI/2+.4;g.userData.poe(t,{anda:.4,fareja:io(clamp(t/.6))});via(t,D,c,{p:[-1,1.0,4.4],a:[-5.6,2.4,-5.4],f:40},{p:[-1.6,.9,3.8],a:[-5.6,2.2,-5.4],f:36},{abre:.4,foco:[-5.4,2.6,-5.4]})}}});
// 26 — pegou a minha mão: gelada, e um segundo atrasada
p(26,0,({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG),q=B(s.R,PIJ);r.raiz.scale.set(.72,1,.72);portaAberta(s);molhado(s,r);lampadaLuz(s,'#ffc890',12,6,5.6,4.6,7.4);return{s,f:(t,c)=>{const k=io(clamp((t-.3)/.6));r.poe(t,{x:lerp(6.8,5.9,k),z:6.1,ry:-PI/2,pose:'estica',cara:'triste'});q.poe(t,{x:4.6,z:6.1,ry:PI/2,pose:[[0,'idle'],[.9,'estica']],cara:'susto'});
 via(t,D,c,{p:[5.4,5.2,15.6],a:[5.25,3.0,6.1],f:46},{p:[5.3,5.0,14.6],a:[5.25,3.0,6.1],f:44},{abre:.45,foco:[5.25,2.9,6.1]})}}},{varre:1});
p(26,'Gelada',({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG),q=B(s.R,PIJ);r.raiz.scale.set(.72,1,.72);portaAberta(s);lampadaLuz(s,'#9ad0c8',10,6,6.2,3.2,8);E.vapor(s,5.25,2.6,6.1,{n:10,h:1.6,esc:.6});return{s,f:(t,c)=>{r.poe(t,{x:5.9,z:6.1,ry:-PI/2,pose:'estica',cara:'triste'});q.poe(t,{x:4.6,z:6.1,ry:PI/2,pose:'estica',cara:[[0,'susto'],[1.2,'medo']]});q.bracoD.rotation.x=-1.3+(t>1.4?.25*io(clamp((t-1.4)/.3)):0);
 via(t,D,c,{p:[5.25,4.2,12.4],a:[5.25,2.8,6.1],f:38},{p:[5.25,4.0,11.6],a:[5.25,2.8,6.1],f:36},{abre:.45,foco:[5.25,2.8,6.1]})}}});
// 27 — só um reflexo devolve outro, ele falou
p(27,0,({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);portaAberta(s);lampadaLuz(s,'#ffc890',8,7,3.6,4.8,8.6);return{s,f:(t,c,v)=>{r.poe(t,{x:5.9,z:6.1,ry:-PI/2+.5,pose:'idle',cara:'decidido',fala:.6+.4*S(t*14),olha:[0,0]});via(t,D,c,...CL(5.9,3.2,6.1,-.7,.7,5.0,34))}}},{varre:1});
// 28 — foi direto na minha vó e puxou o pano
p(28,0,({D})=>{const s=sala('terrordentro'),r=B(s.R,RASG),v=B(s.R,VO_),P0=panoSolto(s.R);r.raiz.scale.set(.72,1,.72);portaAberta(s);P0.g.rotation.y=PI/2;return{s,f:(t,c)=>{const k=clamp((t-.9)/.5);v.poe(t,{x:3.2,z:5.6,ry:PI/2,pose:'cima',cara:'bravo',lado:.12*S(t*6)});P0.g.position.set(3.2+k*1.8,5.2+k*2,5.6+k*2);P0.g.rotation.z=-k*1.2;
 r.poe(t,{x:lerp(6.4,4.2,io(clamp(t/.9))),z:5.8,ry:-PI/2,pose:t<.9?'andar':'puxar',cara:'decidido'});via(t,D,c,{p:[3.6,5.2,11],a:[3.8,3.6,5.6],f:38},{p:[3.2,5.0,10.2],a:[3.6,3.8,5.6],f:35},{foco:[3.6,3.6,5.6]})}}},{varre:1});
// 29 — ela olhou pro espelho; a imagem dela não se mexeu junto
p(29,0,({D})=>{const s=sala('terrordentro',{br:.25}),V=voPar(s,t=>({x:-.4,z:3.2,ry:PI,pose:'idle',cara:'susto',olha:[0,0]}));lampadaLuz(s.M,'#9ad0c8',12,8,-.4,4.4,1.6);return{s,f:(t,c)=>{V.poe(t);via(t,D,c,{p:[1.6,4.8,9.6],a:[-.4,3.8,-3],f:40},{p:[1.0,4.6,8.4],a:[-.4,3.8,-3],f:37},{foco:[-.4,3.8,-3]})}}},{varre:1});
p(29,'E',({D})=>{const s=sala('terrordentro',{br:.25}),V=voPar(s,t=>({x:-.4,z:3.2,ry:PI,pose:[[0,'idle'],[.8,'cima'],[2.0,'rosto']],cara:[[0,'susto'],[1.6,'medo']]}),{parada:1,mp:{x:-.4,z:3.2,ry:PI,cara:'decidido'}});lampadaLuz(s.M,'#9ad0c8',14,8,-.4,4.0,1.4);return{s,f:(t,c)=>{V.poe(t);via(t,D,c,{p:[-2.8,4.4,7.0],a:[-.4,3.6,-3],f:36},{p:[-2.2,4.3,6.2],a:[-.4,3.6,-3],f:33},{foco:[-.4,3.4,-3]})}}});
p(29,'não',({D})=>{const s=sala('terrordentro',{br:.2});s.men=B(s.M,MENINA);lampadaLuz(s.M,'#9ad0c8',12,6,-.4,3.6,.6);return{s,f:(t,c)=>{s.men.poe(t,{x:-.4,z:3.2,ry:PI,pose:'idle',cara:'decidido',olha:[0,0]});via(t,D,c,{p:[-.35,3.1,1.0],a:[-.4,3.0,-3.2],f:26},{p:[-.38,3.05,.6],a:[-.4,3.0,-3.2],f:22},{abre:.5,foco:[-.4,3,-3.2]})}}},{varre:1});
// 30 — ele empurrou; ela gritou com a minha voz, depois com a da minha mãe
p(30,0,({D})=>{const s=sala('terrordentro',{br:.2,menina:1}),v=B(s.R,VO_),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);return{s,f:(t,c)=>{const k=io(clamp((t-.2)/.4));v.poe(t,{x:-.4,z:lerp(3.2,2.0,k),ry:PI*.85,pose:'cima',cara:'medo',incl:-.25*k});r.poe(t,{x:.4,z:lerp(4.6,3.4,k),ry:PI*1.1,pose:'empurrar',cara:'bravo'});s.men.poe(t,{x:-.4,z:3.2,ry:PI,pose:'idle',cara:'decidido'});
 via(t,D,c,{p:[3.2,5.0,9.2],a:[0,3.6,1.6],f:38},{p:[2.6,4.8,8.4],a:[0,3.6,1.6],f:36},{foco:[0,3.6,2.4]});c.bate(t-.3,.2)}}},{varre:1});
const gritoVo=(cor)=>({D})=>{const s=sala('terrordentro',{br:.2}),v=B(s.R,VO_);lampadaLuz(s,cor,12,5,-.4,4.4,5.2);return{s,f:(t,c)=>{v.poe(t,{x:-.4,z:2.0,ry:0,pose:'cima',cara:'medo',fala:.85+.15*S(t*24),lado:.04*S(t*30)});via(t,D,c,...CL(-.4,3.9,2.0,.1,1,4.6,32));c.bate(t,.12)}}};
p(30,'gritou',gritoVo('#ff9a5a'));p(30,'Depois',({D})=>{const s=sala('terrordentro',{br:.2}),v=B(s.R,VO_);lampadaLuz(s,'#ff6aa0',12,6,-.4,4.4,5.6);return{s,f:(t,c)=>{v.poe(t,{x:-.4,z:2.0,ry:0,pose:'cima',cara:'medo',fala:.85+.15*S(t*24),lado:.04*S(t*30)});via(t,D,c,...CL(-.4,3.9,2.0,-.5,1,6.0,36));c.bate(t,.12)}}},{varre:1});
// 31 — e entrou no vidro, igual quem cai na piscina
p(31,0,({D})=>{const s=sala('terrordentro',{br:.15}),v=B(s.R,VO_),r=B(s.R,RASG);r.raiz.scale.set(.72,1,.72);lampadaLuz(s,'#9ad0c8',12,8,0,4.6,4);return{s,f:(t,c)=>{const k=inn(clamp((t-.2)/.9));v.poe(t,{x:-.4,z:lerp(2.0,-2.6,k),y:-.6*k,ry:0,pose:'cima',cara:'medo',incl:-.6*k});r.poe(t,{x:.4,z:3.4,ry:PI*1.1,pose:'empurrar',cara:'decidido'});s.onda(t,.55,-.4,3.6);
 via(t,D,c,{p:[3.8,4.4,7.4],a:[0,3.6,0],f:38},{p:[3.2,4.2,6.6],a:[0,3.6,0],f:35},{foco:[0,3.6,.4]})}}},{varre:1});
p(31,'igual',({D})=>{const s=sala('terrordentro',{br:.25});lampadaLuz(s,'#9ad0c8',12,8,0,4.6,4);const BU=E.enxame(s,new T.SphereGeometry(.1,8,6),new T.MeshPhysicalMaterial({color:'#f2fdff',transparent:true,opacity:.7,roughness:0}),30,(i,t,o)=>{const u=((t*.7+i*.137)%1);o.x=-.4+.8*S(i*3);o.z=-1.4-.4*C(i);o.y=1+u*5;o.s=.5+.8*u});return{s,f:(t,c)=>{s.onda(t,0,-.4,3.6);s.onda(t,.6,-.6,4.2);via(t,D,c,{p:[.4,4.2,5.4],a:[-.4,3.8,-1],f:32},{p:[.3,4.1,4.4],a:[-.4,3.8,-1],f:29},{abre:.4,foco:[-.4,3.8,0]})}}});
// 32 — do outro lado, a menina atravessou pro lado de cá
p(32,0,({D})=>{const s=sala('terrordentro',{br:.2}),m=B(s.R,MENINA);lampadaLuz(s,'#ffc890',10,8,0,4.6,5);return{s,f:(t,c)=>{const k=out(clamp((t-.2)/1.4));m.poe(t,{x:-.4,z:lerp(-2.2,2.6,k),ry:0,pose:t<1.4?'andar':'idle',cara:[[0,'neutro'],[1.3,'encantado']],olha:[0,.1]});s.onda(t,.5,-.4,3.0);
 via(t,D,c,{p:[2.4,3.8,9.4],a:[-.4,3.0,1],f:38},{p:[1.6,3.6,8.2],a:[-.4,3.0,1.4],f:36},{foco:[-.4,3,1.6]})}}},{varre:1});
// 33 — dez anos, cheiro de poeira, os olhos da minha vó
p(33,0,({D})=>{const s=sala('terrordentro',{br:.2}),m=B(s.R,MENINA),q=B(s.R,PIJ);E.poeira(s,-.4,2.6,2.6,.1,{n:22,r:1.6});lampadaLuz(s,'#ffc890',10,5,.6,4,5.6);return{s,f:(t,c)=>{m.poe(t,{x:-.4,z:2.6,ry:.4,pose:[[0,'idle'],[.6,'pensar']],cara:'encantado',olha:[.3,.2]});m.raiz.position.y=0;q.poe(t,{x:1.4,z:3.8,ry:-1.0,pose:'idle',cara:'susto'});via(t,D,c,{p:[.4,3.6,7.8],a:[0,3.2,3],f:34},{p:[.2,3.5,6.8],a:[0,3.2,3],f:31},{foco:[0,3.2,3]})}}},{varre:1});
p(33,'olhos',({D})=>{const s=sala('terrordentro',{br:.2}),m=B(s.R,MENINA);lampadaLuz(s,'#ffc890',8,4,-.2,3.4,4.4);return{s,f:(t,c)=>{m.poe(t,{x:-.4,z:2.6,ry:0,pose:'idle',cara:'neutro',olha:[0,0]});via(t,D,c,...CL(-.4,3.0,2.6,0,1,3.6,28))}}});
// 34 — a coisa alta encostou o rosto na janela e olhou o espelho
p(34,0,({D})=>{const s=sala('terrordentro',{br:.2}),g=K.comprido(s.R,.95);lampadaLuz(s,'#9ad0c8',14,10,-5,4,6.4);return{s,f:(t,c)=>{const k=io(clamp(t/1.2));g.position.set(lerp(-11,-8.2,k),-2.6,6.4);g.rotation.y=PI/2;g.userData.poe(t,{anda:0,fareja:.25*k});
 via(t,D,c,{p:[-1.0,4.2,8.4],a:[-6.9,4.4,6.4],f:36},{p:[-1.8,4.3,7.8],a:[-6.9,4.4,6.4],f:34},{abre:.4,foco:[-6.9,4.4,6.4]})}}},{varre:1});
p(34,'Olhou',({D})=>{const s=sala('terrordentro',{br:.2}),g=K.comprido(s.R,.95);lampadaLuz(s,'#9ad0c8',12,8,-5,5,6);return{s,f:(t,c)=>{g.position.set(-8.2,-2.6,6.4);g.rotation.y=PI/2-.6*io(clamp(t/.6));g.userData.poe(t,{fareja:.25});via(t,D,c,{p:[3.0,4.6,10.4],a:[-4,4.6,3],f:42},{p:[2.4,4.6,9.6],a:[-4.6,4.6,3],f:40},{foco:[-6.4,5,5.6]})}}});
// 35 — e levou a velha embora, pelo lado de lá
p(35,0,({D})=>{const s=sala('terrordentro',{br:.3}),v=B(s.M,VO_),g=K.comprido(s.M,.9);lampadaLuz(s.M,'#9ad0c8',14,10,0,5,4);return{s,f:(t,c)=>{const k=io(clamp(t/D));v.poe(t,{x:lerp(-.4,-1.0,k),z:lerp(3.0,8.0,k),y:.6+.2*S(t*6),ry:PI*.8,pose:'cima',cara:'medo'});g.position.set(lerp(-1.6,-2.0,k),0,lerp(3.6,8.8,k));g.rotation.y=PI*.95;g.userData.poe(t,{anda:1});g.userData.bD.rotation.x=-1.6;
 via(t,D,c,{p:[1.0,4.8,9.0],a:[-.8,4.0,-5],f:38},{p:[.6,4.6,8.0],a:[-.8,4.0,-5],f:36},{foco:[-.8,4.0,-5]})}}},{varre:1});
// 36 — o meu reflexo voltou pro meu espelho: atrasado, do jeito certo
p(36,0,({D})=>{const s=ban('dentronoite'),q=B(s.R,PIJ),r=B(s.M,PIJ),Pz=[[0,'idle'],[.1,'acenar']];return{s,f:(t,c)=>{noBanq(q,t,{pose:Pz,cara:'rindo'});noBanq(r,t-1,{pose:Pz,cara:'rindo'});via(t,D,c,RC,RC2,FC)}}});
// 37 — agora a minha vó tem dez anos e dorme no meu quarto
const meuQuarto=(cl='dentronoite')=>{const s=cena(cl,{raio:12,nuvens:false});E.quarto(s,{noite:cl.includes('noite'),jan:[2.9],cort:'#6ab0d8'});E.estante(s,-4.6,-4.4);E.planta(s,5.2,-4,1);E.quadro(s,-1.6,5.4,-5.2,{w:1.6,h:1.2,cor:'#ff8a2b'});lampadaLuz(s,'#ffcf90',12,10,0,5.6,3);return s};
p(37,0,({D})=>{const s=meuQuarto(),m=B(s,MENINA),q=B(s,PIJ);E.cama(s,-2.2,.4,'#b48bea');E.cama(s,2.6,.4,'#ff8a2b');lampadaLuz(s,'#ffcf90',8,5,0,3.6,3);return{s,f:(t,c)=>{m.poe(t,{x:-2.2,y:1.6,z:.2,ry:0,rx:-PI/2,pose:'dorme',cara:'dormindo'});q.poe(t,{x:2.6,y:1.6,z:.2,ry:0,rx:-PI/2,pose:'dorme',cara:t<1.4?'sorriso':'dormindo'});via(t,D,c,{p:[0,6.8,7.6],a:[0,1.6,0],f:40},{p:[.6,6.0,6.6],a:[0,1.6,.2],f:38},{abre:.4,foco:[0,1.6,.3]})}}},{varre:2});
// 38 — a televisão é bruxaria; come o pudim com a mão
const salaDia=()=>{const s=cena('dentro',{raio:12,nuvens:false});E.quarto(s,{parede:'papel|#ffe7a8|#ffd98a',jan:[-3.4,3.4]});E.sofa(s,0,3.6,'#5a8fd0',PI);E.tapete(s,0,1.8,6,3.6);E.estante(s,-5,-4.6);return s};
p(38,0,({D})=>{const s=salaDia(),m=B(s,MENINA),tv=K.tvAntiga(s,{s:1.1}),vs=E.vassoura?E.vassoura(s):null;tv.position.set(0,0,-3.6);return{s,f:(t,c)=>{tv.userData.poe(t,1);const k=t%1.2;m.poe(t,{x:-.8,z:.6,ry:-.2,pose:k<.6?'apontar':'cima',cara:k<.6?'decidido':'susto',up:k>.6?.15:0});m.bracoD.rotation.x=-1.4;if(vs){m.pega(vs,'D',0,-.3,.2,[1.4,0,0])}
 via(t,D,c,{p:[3.4,3.6,7.2],a:[-.2,2.4,-1.6],f:40},{p:[2.6,3.4,6.4],a:[-.2,2.4,-1.6],f:38},{foco:[-.4,2.6,-.6]})}}},{varre:1});
p(38,'come',({D})=>{const s=salaDia(),m=B(s,MENINA),pu=K.pudim(s,{s:.9});E.mesa(s,0,-.4,{w:4,d:2.4,toalha:'xadrez|#fff6ea|#e79a3c'});pu.position.set(.4,2.25,-.4);const pd=bola(null,mat('#f2c35a'),.22);m.pega(pd,'D',0,-.5,.2);return{s,f:(t,c)=>{m.poe(t,{x:-.6,z:1.4,ry:-.2,pose:[[0,'estica'],[.6,'rosto']],cara:[[0,'decidido'],[.6,'rindo']],fala:t>.7?.5+.5*S(t*12):0});pd.visible=t>.5;
 via(t,D,c,{p:[.8,4.0,7.6],a:[-.4,2.9,.6],f:36},{p:[.5,3.8,6.8],a:[-.4,2.9,.6],f:34},{foco:[-.5,2.9,1.2]})}}});
// 39–41 — pedra, papel e tesoura no banheiro; ganhei três vezes; o reflexo dela ri um segundo depois
const banJogo=(o={})=>({D})=>{const s=ban('manha'),q=B(s.R,PIPO),m=B(s.R,MENINA),rq=B(s.M,PIPO),rm=B(s.M,MENINA),hq=jogoMao(q,'#eeb083',1.3),hm=jogoMao(m,'#d59463',1.3),hrq=jogoMao(rq,'#eeb083',1.3),hrm=jogoMao(rm,'#d59463',1.3);
 return{s,f:(t,c)=>{const ti=['pedra','papel','tesoura'],k=Math.floor(t/.8),a=t-k*.8,meu=ti[k%3],dela=ti[(k+2)%3];
  const P1=u=>({x:1.05,z:2.6,ry:-PI/2-.2,pose:o.ganhei&&u>.4?'festa':'apontar',cara:o.ganhei?'rindo':'decidido',up:o.ganhei?.25*Math.abs(S(u*8)):0}),P2=u=>({x:-1.05,z:2.6,ry:PI/2+.2,pose:o.ri&&u>.2?'festa':'apontar',cara:o.ri&&u>.2?'rindo':o.ganhei?'triste':'esperto',up:o.ri&&u>.2?.15*Math.abs(S(u*9)):0});
  q.poe(t,P1(t));m.poe(t,P2(t));rq.poe(t-1,P1(t-1));rm.poe(t-1,P2(t-1));if(!o.ri){balanca(q,hq,a,.5,meu);balanca(m,hm,a,.5,dela);balanca(rq,hrq,a-1,.5,meu);balanca(rm,hrm,a-1,.5,dela)}
  via(t,D,c,o.A||{p:[0,6.2,10.4],a:[0,3.4,-3],f:40},o.Z||{p:[0,5.8,9.6],a:[0,3.4,-3],f:38},{foco:[0,3.4,-3]})}}};
p(39,0,banJogo({A:{p:[3.4,6.0,10.4],a:[0,3.4,-2],f:40},Z:{p:[2.6,5.6,9.6],a:[0,3.4,-2],f:38}}),{varre:2});
p(40,0,banJogo({ganhei:1}));
p(41,0,({D})=>{const s=ban('manha'),m=B(s.R,MENINA),rm=B(s.M,MENINA);return{s,f:(t,c)=>{const P2=u=>({x:-.4,z:3.4,ry:PI,pose:u>0?'festa':'idle',cara:u>0?'rindo':'neutro',up:u>0?.15*Math.abs(S(u*9)):0});m.poe(t,P2(t));rm.poe(t-1,P2(t-1));via(t,D,c,{p:[1.6,4.4,7.6],a:[-.4,3.6,-3],f:38},{p:[1.2,4.2,6.8],a:[-.4,3.6,-3],f:35},FC)}}});
// 42 — hoje de manhã, no banheiro, o meu reflexo levantou um papel
p(42,0,({D})=>{const s=ban('manha'),q=B(s.R,PIJ),r=B(s.M,PIJ);const e1=escova(),e2=escova();q.pega(e1,'D',0,-.5,.25,[-.6,0,0]);r.pega(e2,'D',0,-.5,.25,[-1.6,0,0]);return{s,f:(t,c)=>{noBanq(q,t,{pose:'estica',cara:'dormindo'});noBanq(r,t-1,{pose:'estica',cara:'dormindo'});via(t,D,c,{p:[-4.0,5.6,9.6],a:[0,3.8,0],f:44},{p:[-3.4,5.4,8.6],a:[0,4.0,0],f:42},{foco:[0,3.8,2]})}}},{varre:2});
p(42,'levantou',({D})=>{const s=ban('sinistro'),r=B(s.M,PIJ),q=B(s.R,PIJ),pp=papel(s,'OBRIGADO.');s.breu.opacity=.15;return{s,f:(t,c)=>{const u=out(clamp(t/.6));noBanq(q,t,{pose:'idle',cara:'susto'});noBanq(r,t,{pose:'estica',cara:'sorriso',olha:[0,0]});r.bracoE.rotation.x=r.bracoD.rotation.x=-1.4*u;pp.position.set(0,lerp(2.4,4.3,u),-1.1);
 via(t,D,c,OM,OM2,{foco:[0,4,-1.1]})}}});
// 43 — obrigado. agora é a sua vez de me ajudar. (e o comprido atrás dele)
p(43,0,({D})=>{const s=ban('sinistro'),r=B(s.M,PIJ),pp=papel(s,'OBRIGADO.');s.breu.opacity=.15;return{s,f:(t,c)=>{noBanq(r,t,{pose:'estica',cara:'sorriso',olha:[0,0]});r.bracoE.rotation.x=r.bracoD.rotation.x=-1.4;pp.position.set(0,4.3,-1.1);via(t,D,c,{p:[1.6,4.5,2.6],a:[0,4.0,-1.1],f:44},{p:[1.2,4.4,2.0],a:[0,4.0,-1.1],f:41},{foco:[0,4,-1.1]})}}},{varre:1});
p(43,'Agora',({D})=>{const s=ban('terrordentro'),r=B(s.M,PIJ),g=K.comprido(s.M,.72),pp=(()=>{const g=grupo(s,0,0,0);bloco(g,mat('#fffaf0',{roughness:.95}),2.9,2.5,.05,0,-1.25,0,.02);['AGORA É A','SUA VEZ','DE ME AJUDAR'].forEach((l,i)=>texto(g,l,{h:.42,cor:'#2a2440',borda:null,y:.6-i*.6-.55,z:.05,fonte:'900 110px Fredoka'}));return g})();s.breu.opacity=.2;s.Bm.luz.intensity=6;lampadaLuz(s.M,'#9ad0c8',20,12,0,5,8);return{s,f:(t,c)=>{noBanq(r,t,{pose:'estica',cara:[[0,'sorriso'],[1.4,'medo']],olha:[0,0]});r.bracoE.rotation.x=r.bracoD.rotation.x=-1.4;pp.position.set(0,5.4,-1.1);
 g.position.set(lerp(-5,-1.6,io(clamp((t-.6)/1.6))),0,8.6);g.rotation.y=PI/2+.4;g.userData.poe(t,{anda:.6,fareja:.3});via(t,D,c,{p:[1.4,4.6,3.2],a:[0,4.4,-4],f:42},{p:[1.0,4.6,4.2],a:[0,4.6,-5],f:40},{abre:.3,foco:[0,4.4,-1.1]});c.preto=clamp((t-D+.6)/.5)}}},{varre:1});
export const planos=()=>P;
export const SONS=[[4,'bateram',0,'batidas',1],[7,'seis',0,'batidas',1],[7,'quadros',0,'arrasta',.5],[18,'doze',0,'batidas',1],[18,'envergou.',-.3,'tum',.8],[20,'joguei',.2,'vupt',.6],[21,'abri',.1,'arrasta',.6],[25,'alta',0,'respira',.8],[29,'não',0,'grave',.6],[30,'empurrou.',0,'tum',.6],[31,'vidro,',0,'zip',.5],[34,'janela.',-.2,'grave',.6],[36,'voltou',0,'vupt',.4],[42,'papel.',-.2,'grave',.5],[43,'ajudar.',0,'grave',.7]];
