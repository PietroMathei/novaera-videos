// BONECOS de bloquinho com cara de desenho: joelho, cotovelo, inércia, boca que segue a voz.
import {T,S,C,PI,lerp,clamp,mola,treme,io,out,sorteio,mat,luzm,bloco,cil,bola,plano,tubo,grupo,tela,ruido,texto} from './nucleo.js';
export const PELES={clara:'#ffd2ab',media:'#eeb083',parda:'#d59463',morena:'#b87446',escura:'#8a5030',retinta:'#5f3420',palida:'#ffe3cd'};
export const CABELOS={preto:'#241d22',castanho:'#5b3520',claro:'#9a6236',loiro:'#f2c04a',ruivo:'#d2562a',grisalho:'#c9c9cf',branco:'#f3f1ee',azul:'#3568d8',rosa:'#f07ab0',verde:'#3fae6a',roxo:'#8350cf'};
export const TIPOS=['curto','lado','espetado','cacheado','black','coque','longo','chanel','rabo','trancas','militar','careca','moicano','franja','ondulado','topete','calvo','dreads'];
export const CHAPEUS=[null,'bone','gorro','palha','capacete','chef','coroa','festa','natal','cartola'];
export const ROUPAS=['camiseta','moletom','camisa','terno','vestido','jaqueta','regata','macacao','sueter','avental'];
const mix=(a,b,t)=>{const h=x=>{const c=new T.Color(x).getHex();return[c>>16,c>>8&255,c&255]},p=h(a),q=h(b);return'#'+p.map((v,i)=>Math.round(v+(q[i]-v)*t).toString(16).padStart(2,'0')).join('')};

// expressões: so=altura sobrancelha, an=ângulo (+bravo), ol=abertura, arco=olho sorrindo, pu=pupila, bo=[tipo,abertura], co=corado
const X={neutro:{so:0,an:0,ol:1,arco:0,pu:1,sorri:.15,ab:0,co:0},feliz:{so:.25,an:-.05,ol:.95,arco:0,pu:1.08,sorri:.8,ab:0,co:.35},rindo:{so:.4,an:-.1,ol:.1,arco:1,pu:1,sorri:1,ab:.75,co:.5},sorriso:{so:.3,an:-.08,ol:.1,arco:1,pu:1,sorri:.9,ab:.0,co:.5},
 triste:{so:.12,an:-.5,ol:.82,arco:0,pu:1.12,sorri:-.7,ab:0,co:0},choro:{so:.2,an:-.62,ol:.7,arco:0,pu:1.2,sorri:-.8,ab:.35,co:.3,la:1},emocao:{so:.35,an:-.4,ol:.95,arco:0,pu:1.25,sorri:.45,ab:0,co:.5,la:1},alivio:{so:.3,an:-.4,ol:.1,arco:1,pu:1,sorri:.7,ab:.2,co:.5,la:1},
 susto:{so:.8,an:-.12,ol:1.25,arco:0,pu:.55,sorri:-.1,ab:.8,co:0},medo:{so:.5,an:-.55,ol:1.15,arco:0,pu:.6,sorri:-.5,ab:.3,co:0,su:1},bravo:{so:-.35,an:.62,ol:.8,arco:0,pu:.85,sorri:-.55,ab:.0,co:.15},decidido:{so:-.2,an:.42,ol:.88,arco:0,pu:1,sorri:.12,ab:0,co:0},
 duvida:{so:.35,an:-.2,ol:.95,arco:0,pu:1,sorri:-.2,ab:0,co:0,tor:1},vergonha:{so:.15,an:-.42,ol:.8,arco:0,pu:.95,sorri:-.15,ab:0,co:1.1,su:1},dormindo:{so:0,an:-.08,ol:0,arco:0,pu:1,sorri:.12,ab:.0,co:.2},esperto:{so:.1,an:.22,ol:.62,arco:0,pu:1,sorri:.6,ab:0,co:0,tor:1},encantado:{so:.6,an:-.15,ol:1.2,arco:0,pu:1.4,sorri:.7,ab:.45,co:.6},piscadinha:{so:.3,an:0,ol:1,arco:0,pu:1,sorri:.7,ab:.1,co:.3,pis:1}};
export const EXPR=Object.keys(X);
function expr(t,ks){let e={...X[ks[0][1]]};for(let i=1;i<ks.length;i++){const[t0,n]=ks[i];if(t<t0)break;const k=clamp(mola(t-t0+.02,4.2,.62),0,1.15),b=X[n];const r={};for(const q in{...e,...b})r[q]=lerp(e[q]||0,b[q]||0,k);e=r}return e}
class Rosto{constructor(o){this.o=o;this.c=tela(640,560,()=>{});this.g=this.c.getContext('2d');this.t=new T.CanvasTexture(this.c);this.t.colorSpace=T.SRGBColorSpace;this.t.anisotropy=4;this.k=''}
 pinta(e,boca,pisca,ox,oy,t){const q=[...Object.values(e).map(v=>Math.round(v*24)),Math.round(boca*14),Math.round(pisca*8),Math.round(ox*14),Math.round(oy*14),e.la>.3?Math.round(t*15):0].join();if(q==this.k)return;this.k=q;const g=this.g,o=this.o,N='#2a1c22',pele=PELES[o.pele]||o.pele;g.clearRect(0,0,640,560);g.lineCap=g.lineJoin='round';
  const kid=o.crianca?1.1:1,ew=64*kid,eh=82*kid,ey=236,dx=128;
  if(e.co>.05)for(const s of[-1,1]){const r=g.createRadialGradient(320+s*205,344,4,320+s*205,344,62);r.addColorStop(0,`rgba(255,84,84,${Math.min(.75,.55*e.co)})`);r.addColorStop(1,'rgba(255,84,84,0)');g.fillStyle=r;g.fillRect(320+s*205-64,280,128,128)}
  for(const s of[-1,1]){const x=320+s*dx,fe=(e.pis>.5&&s>0)?1:0,ab=clamp(e.ol*(1-pisca)*(1-fe),0,1.3);
   if(e.arco>.5||fe){g.strokeStyle=N;g.lineWidth=21;g.beginPath();g.moveTo(x-ew*.82,ey+22);g.quadraticCurveTo(x,ey-62,x+ew*.82,ey+22);g.stroke()}
   else if(ab<.16){g.strokeStyle=N;g.lineWidth=18;g.beginPath();g.moveTo(x-ew*.86,ey+10);g.quadraticCurveTo(x,ey+44,x+ew*.86,ey+10);g.stroke()}
   else{const H=eh*ab;g.save();g.beginPath();g.ellipse(x,ey+(1-Math.min(1,ab))*10,ew,H,0,0,7);g.fillStyle='#fffdf8';g.fill();g.clip();const ix=x+ox*24,iy=ey+oy*26+4,ir=43*kid*lerp(1,e.pu,.8);const r=g.createRadialGradient(ix,iy+ir*.4,3,ix,iy,ir);r.addColorStop(0,mix(o.olho,'#ffffff',.45));r.addColorStop(.75,o.olho);r.addColorStop(1,mix(o.olho,'#000000',.55));g.fillStyle=r;g.beginPath();g.ellipse(ix,iy,ir,ir*1.14,0,0,7);g.fill();g.fillStyle='#140c14';g.beginPath();g.ellipse(ix,iy,ir*.52,ir*.62,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(ix-ir*.34,iy-ir*.46,ir*.29,0,7);g.arc(ix+ir*.4,iy+ir*.42,ir*.13,0,7);g.fill();g.fillStyle='rgba(60,30,60,.20)';g.fillRect(x-90,ey-H-4,180,H*.42);g.restore();
    g.strokeStyle=N;g.lineWidth=8;g.beginPath();g.ellipse(x,ey+(1-Math.min(1,ab))*10,ew,H,0,0,7);g.stroke();g.lineWidth=19;g.beginPath();g.ellipse(x,ey+(1-Math.min(1,ab))*10,ew,H,0,PI*1.1,PI*1.9);g.stroke();if(o.cilios){g.lineWidth=11;for(const k of[0,1]){const a=s>0?-.35-k*.33:PI+.35+k*.33;g.beginPath();g.moveTo(x+C(a)*ew,ey+S(a)*H);g.lineTo(x+C(a)*(ew+24),ey+S(a)*(H+20));g.stroke()}}}
   g.strokeStyle=o.sobr;g.lineWidth=o.barba||o.bigode?26:21;const by=ey-eh-38-e.so*34-(e.tor&&s>0?26*e.tor:0),d=e.an*40*s;g.beginPath();g.moveTo(x-ew*.8,by+d*.9);g.quadraticCurveTo(x,by-14,x+ew*.8,by-d*.9);g.save();g.restore();g.stroke()}
  if(o.oculos){g.strokeStyle=o.oculos===true?'#33272e':o.oculos;g.lineWidth=15;for(const s of[-1,1]){g.fillStyle='rgba(200,235,255,.16)';g.beginPath();g.roundRect(320+s*dx-92,ey-98,184,190,62);g.fill();g.stroke()}g.beginPath();g.moveTo(284,ey-10);g.quadraticCurveTo(320,ey-30,356,ey-10);g.stroke()}
  if(o.idade>.4){g.strokeStyle=mix(pele,'#5a2a1a',.38);g.lineWidth=7;for(const s of[-1,1]){g.beginPath();g.moveTo(320+s*96,352);g.quadraticCurveTo(320+s*132,392,320+s*118,430);g.stroke();for(const k of[0,1]){g.beginPath();g.moveTo(320+s*222,ey+20+k*22);g.lineTo(320+s*250,ey+12+k*36);g.stroke()}}}
  if(o.sardas){g.fillStyle=mix(pele,'#8a3a1a',.42);for(const s of[-1,1])for(const[a,b]of[[178,342],[204,356],[230,340],[192,372],[220,374]]){g.beginPath();g.arc(320+s*a,b,6.5,0,7);g.fill()}}
  g.fillStyle=mix(pele,'#8a3a2a',.3);g.beginPath();g.ellipse(320,330,17,11,0,0,7);g.fill();
  const my=420,ab=Math.max(e.ab*(o.fala?0.55:1),boca),w=lerp(62,98,clamp(Math.abs(e.sorri)))*(1-.22*boca);
  if(o.barba){g.fillStyle=o.sobr;g.beginPath();g.moveTo(40,270);g.lineTo(40,560);g.lineTo(600,560);g.lineTo(600,270);g.lineTo(560,318);g.quadraticCurveTo(538,452,430,474);g.quadraticCurveTo(320,496,210,474);g.quadraticCurveTo(102,452,80,318);g.closePath();g.fill();g.beginPath();g.moveTo(320,368);g.bezierCurveTo(390,346,452,366,476,424);g.quadraticCurveTo(410,392,320,394);g.quadraticCurveTo(230,392,164,424);g.bezierCurveTo(188,366,250,346,320,368);g.fill()}
  if(o.bigode){g.fillStyle=o.sobr;g.beginPath();g.moveTo(320,366);g.quadraticCurveTo(410,350,462,404);g.quadraticCurveTo(390,412,320,394);g.quadraticCurveTo(250,412,178,404);g.quadraticCurveTo(230,350,320,366);g.fill()}
  const cv=e.sorri*34;if(ab>.07){const h=18+74*ab;g.beginPath();g.moveTo(320-w,my-cv*.5);g.quadraticCurveTo(320,my-cv*.5-10+(e.sorri<0?-26*ab:0),320+w,my-cv*.5);g.bezierCurveTo(320+w*.95,my+h*1.05,320-w*.95,my+h*1.05,320-w,my-cv*.5);g.closePath();g.fillStyle='#6d1626';g.fill();g.save();g.clip();g.fillStyle='#ff7d86';g.beginPath();g.ellipse(320,my+h*.86,w*.62,h*.4,0,0,7);g.fill();g.fillStyle='#fffdf6';g.beginPath();g.roundRect(320-w*.78,my-cv*.5-16,w*1.56,14+h*.2,9);g.fill();g.restore();g.strokeStyle=N;g.lineWidth=12;g.stroke()}
  else{g.strokeStyle=N;g.lineWidth=15;g.beginPath();g.moveTo(320-w*.86,my-cv*.45+(e.tor?8:0));g.quadraticCurveTo(320,my+cv,320+w*.86,my-cv*.45-(e.tor?12:0));g.stroke()}
  if(e.la>.3)for(const s of[-1,1])for(let k=0;k<2;k++){const u=(t*.75+k*.5+(s>0?.27:0))%1,x=320+s*(dx+34),y=ey+70+u*210;g.globalAlpha=Math.min(1,(1-u)*2.4)*e.la;g.fillStyle='#7fd2ff';g.strokeStyle='#3a8fd0';g.lineWidth=5;g.beginPath();g.moveTo(x,y-28);g.bezierCurveTo(x+26,y+6,x+15,y+24,x,y+24);g.bezierCurveTo(x-15,y+24,x-26,y+6,x,y-28);g.fill();g.stroke();g.globalAlpha=1}
  if(e.su>.4){g.fillStyle='#a5e2ff';g.strokeStyle='#4a9ad0';g.lineWidth=5;g.beginPath();g.moveTo(562,96);g.bezierCurveTo(590,136,578,156,560,156);g.bezierCurveTo(542,156,534,136,562,96);g.fill();g.stroke()}
  this.t.needsUpdate=true}}

// ---------- poses: [frente, abre, cotovelo] braços E/D · [frente, joelho, abre] pernas e/d · t tronco [inclina, gira, lado] · h cabeça [baixa, gira, lado]
const B0={E:[.05,.10,.18],D:[.05,.10,.18],e:[0,0,.03],d:[0,0,.03],t:[0,0,0],h:[0,0,0],y:0};
const P={
 idle:t=>({E:[.05+.03*S(t*1.7),.11+.02*S(t*1.5),.18],D:[.05+.03*S(t*1.7+1),.11,.18]}),
 andar:(t,v=1)=>{const p=t*7*v,s=S(p);return{E:[-.62*s,.12,.42+.2*s],D:[.62*s,.12,.42-.2*s],e:[.58*s,.75*Math.max(0,C(p))+.06],d:[-.58*s,.75*Math.max(0,-C(p))+.06],t:[.05,.10*s,.03*C(p)],h:[0,-.08*s,0],y:.07*Math.abs(C(p))-.05}},
 correr:t=>{const p=t*12.5,s=S(p);return{E:[-1.15*s,.18,1.5],D:[1.15*s,.18,1.5],e:[1.0*s+.2,1.45*Math.max(0,C(p))+.15],d:[-1.0*s+.2,1.45*Math.max(0,-C(p))+.15],t:[.32,.2*s,0],h:[-.2,-.15*s,0],y:.24*Math.abs(C(p))-.06}},
 acenar:t=>({D:[.2,2.55+.10*S(t*9),.45*S(t*9)],h:[0,0,-.08]}),apontar:t=>({E:[1.45,.28,.02],D:[.1,.12,.3],t:[.04,-.12,0],h:[0,.18,0]}),
 cima:t=>({E:[2.75+.08*S(t*7),.32,.18],D:[2.75+.08*S(t*7+1),.32,.18],h:[-.22,0,0]}),festa:t=>({E:[2.7+.35*S(t*11),.35,.4],D:[2.7+.35*S(t*11+2),.35,.4],y:.16*Math.abs(S(t*5.5)),e:[.1,.25*Math.abs(S(t*5.5))],d:[.1,.25*Math.abs(S(t*5.5))]}),
 abraco:t=>({E:[1.42,-.30,.62],D:[1.36,-.34,.62],t:[.13,0,.02*S(t*1.8)],h:[.12,.0,.18]}),segurar:t=>({E:[.72,-.12,1.12],D:[.72,-.12,1.12],h:[.12,0,0]}),colo:t=>({E:[.62,-.05,1.35],D:[.95,-.38,1.0],t:[-.10,0,.03*S(t*1.6)],h:[.05,.32,.08]}),
 sentar:t=>({E:[.55,.06,.62],D:[.55,.06,.62],e:[1.5,1.5],d:[1.5,1.5],y:-1.12,t:[.03,0,0]}),pensar:t=>({D:[.95,-.45,1.75],E:[.5,-.3,1.4],h:[.06,.12,.1]}),rosto:t=>({E:[1.2,-.22,2.05],D:[1.2,-.22,2.05],h:[.12,0,.03*S(t*9)]}),
 telefone:t=>({E:[1.15,.32,2.35],D:[.05,.12,.25],h:[.02,-.05,.16]}),olharcel:t=>({E:[.75,-.25,1.35],D:[.72,-.3,1.4],h:[.38,0,0]}),triste:t=>({E:[.08,.03,.1],D:[.08,.03,.1],t:[.16,0,0],h:[.38,0,.05]}),
 empurrar:t=>({E:[1.5,.05,.18+.05*S(t*20)],D:[1.5,.05,.18+.05*S(t*20)],t:[.42,0,0],e:[.35,.3],d:[-.55,.2],h:[-.3,0,0]}),varrer:t=>{const s=S(t*4.2);return{E:[.85,-.25,.8],D:[1.05,-.3,.55],t:[.14,.32*s,.05*s],h:[.18,.25*s,0]}},
 agachar:t=>({E:[.9,.1,.6],D:[.9,.1,.6],e:[1.45,2.2],d:[1.25,2.1],y:-.82,t:[.35,0,0],h:[-.2,0,0]}),caido:t=>({E:[2.5,.3,.3],D:[2.4,.4,.2],e:[-.1,.3],d:[-.25,.5],h:[-.35,0,0]}),estica:t=>({E:[1.35,.05,.1],D:[.1,.2,.3],t:[.25,0,0],h:[.1,0,0]}),
 orgulho:t=>({E:[-.25,.55,1.35],D:[-.25,.55,1.35],t:[-.08,0,0],h:[-.1,0,0]}),dirigir:t=>({E:[1.15,-.1,.35+.05*S(t*2)],D:[1.15,-.1,.35-.05*S(t*2)],e:[1.5,1.4],d:[1.5,1.4],y:-1.12}),olhabraco:t=>({E:[.95,-.45,1.05],D:[.2,.08,.4],h:[.42,.22,.05],t:[.06,0,0]}),dorme:t=>({E:[.4,.02,.9],D:[.4,.02,.9],h:[.18,.1,.32]}),dormecolo:t=>({E:[1.2,-.1,.5],D:[1.0,.25,.6],e:[1.35,1.1,.35],d:[1.35,1.1,.35],h:[.1,.1,.42]}),pendura:t=>({E:[1.6,-.2,.5],D:[1.35,.15,.7],e:[1.3,1.0+.12*S(t*5),.35],d:[1.3,1.0-.12*S(t*5),.35]}),puxar:t=>({E:[1.35,-.1,.15],D:[1.35,-.1,.15],t:[-.35,0,0],e:[.5,.2],d:[-.3,.3]}),frio:t=>({E:[.9,-.5,1.6],D:[.8,-.5,1.7],t:[.1,0,.015*S(t*38)],h:[.15,0,0]})};
P.andarcolo=(t,v)=>({...P.andar(t,v),E:P.colo(t).E,D:P.colo(t).D,h:[.05,.3,.06]});P.girar=t=>({E:[1.7,.25,.12],D:[1.7,.25,.12],t:[-.22,0,0],h:[-.15,0,0],e:[.15+.2*S(t*8),.25],d:[.15-.2*S(t*8),.25]});P.voa=t=>({E:[1.6,1.25,.1],D:[1.6,1.25,.1],e:[-.9,.3+.2*S(t*9),.2],d:[-.9,.3-.2*S(t*9),.2],h:[-.5,0,0],t:[.2,0,0]});
export const POSES=Object.keys(P);
const J=(n,t,a)=>{const p=P[n](t,a),r={y:p.y||0};for(const k of['E','D','e','d','t','h'])r[k]=B0[k].map((b,i)=>p[k]?.[i]??b);return r};
const Jl=(a,b,k)=>{const r={y:lerp(a.y,b.y,k)};for(const q of['E','D','e','d','t','h'])r[q]=a[q].map((v,i)=>lerp(v,b[q][i],k));return r};

export function boneco(pai,o0={}){
 const o={pele:'media',cabelo:'curto',cor:'castanho',olho:'#6b3f22',roupa:'camiseta',camisa:'#3f8fd0',camisa2:'#ffffff',calca:'#3b4a72',sapato:'#f4f1ea',altura:1,idade:0,...o0};
 const pele=PELES[o.pele]||o.pele,hc=CABELOS[o.cor]||o.cor;o.sobr=o.sobr||(o.idade>.4?mix(hc,'#777',.25):mix(hc,'#1a1015',.35));
 const mp=mat(pele,{roughness:.55}),mh=mat(hc,{roughness:.6}),mc=o.estampa?mat('#fff',{t:o.estampa}):mat(o.camisa,{roughness:.78}),mc2=mat(o.camisa2,{roughness:.75}),ml=mat(o.calca,{roughness:.8}),ms=mat(o.sapato,{roughness:.5});
 const raiz=grupo(pai),corpo=grupo(raiz),saiaV=o.roupa=='vestido'||o.saia;const PL=1.45,q=grupo(corpo,0,PL,0),tr=grupo(q),k=o.crianca?.86:1;
 const perna=s=>{const a=grupo(q,s*.44,0,0);bloco(a,saiaV?mp:ml,.8,.86,.84,0,-.80,0,.12);const b=grupo(a,0,-.72,0);bloco(b,o.bermuda||saiaV?mp:ml,.77,.60,.80,0,-.52,0,.12);bloco(b,ms,.86,.30,1.14,0,-.73,.12,.12);bloco(b,mat('#fff'),.88,.09,1.17,0,-.75,.12,.03);return[a,b]};
 const pe=perna(1),pd=perna(-1);
 bloco(tr,mc,1.72,1.72,.96,0,-.06,0,.15);
 if(saiaV){const g=new T.CylinderGeometry(.98,1.5,1.25,4,1);g.rotateY(PI/4);const m=new T.Mesh(g,mc);m.scale.z=.74;m.position.y=-.42;m.castShadow=m.receiveShadow=true;const sg=grupo(q);sg.add(m);raiz.userData.saia=sg}
 const R=o.roupa;
 if(R=='moletom'){bloco(tr,mat(mix(o.camisa,'#000',.12),{roughness:.85}),1.0,.5,.12,0,.16,.46,.06);const c=new T.Mesh(new T.TorusGeometry(.52,.17,10,24),mc);c.rotation.x=PI/2-.25;c.position.set(0,1.66,-.03);c.castShadow=true;tr.add(c);for(const s of[-1,1])tubo(tr,mc2,[[s*.2,1.5,.48],[s*.23,1.25,.53],[s*.22,1.0,.51]],.035,10);bloco(tr,mat(mix(o.camisa,'#000',.15)),1.76,.16,1.0,0,-.07,0,.06)}
 if(R=='camisa'){for(let i=0;i<4;i++)bola(tr,mc2,.05,0,.3+i*.34,.49,1,1,.5);for(const s of[-1,1]){const g=bloco(tr,mc,.42,.2,.12,s*.24,1.5,.46,.04);g.rotation.z=s*.45}}
 if(R=='terno'){bloco(tr,mc2,.52,1.0,.06,0,.68,.47,.02);const g=bloco(tr,mat(o.gravata||'#c8323a'),.17,.9,.07,0,.66,.50,.03);for(const s of[-1,1]){const l=bloco(tr,mat(mix(o.camisa,'#fff',.1)),.3,1.05,.08,s*.36,.62,.47,.03);l.rotation.z=-s*.22}}
 if(R=='jaqueta'){bloco(tr,mc2,.5,1.66,.05,0,0,.475,.01);for(const s of[-1,1])bloco(tr,mat(mix(o.camisa,'#fff',.18)),.09,1.66,.09,s*.3,0,.48,.02)}
 if(R=='macacao'){bloco(tr,ml,1.3,.95,.1,0,.0,.46,.06);for(const s of[-1,1]){bloco(tr,ml,.22,1.0,.1,s*.46,.75,.46,.04);bola(tr,luzm('#f3c64b',.1),.09,s*.46,.85,.54,1,1,.5)}bloco(tr,ml,1.76,.5,1.0,0,-.08,0,.1)}
 if(R=='vestido'||R=='sueter')bloco(tr,mc2,1.76,.14,1.0,0,R=='vestido'?.12:-.06,0,.05);
 if(o.gola)bloco(tr,mat(o.gola),1.0,.2,1.02,0,1.56,0,.07);
 if(o.avental){const ma=mat(o.avental===true?'#fff6e6':o.avental,{roughness:.9});bloco(tr,ma,1.15,1.35,.08,0,.05,.5,.03);const a=bloco(raiz.userData.saia||q,ma,1.4,.95,.07,0,-.88,saiaV?.93:.5,.03);a.rotation.x=saiaV?-.34:-.04;for(const s of[-1,1])bloco(tr,ma,.13,.5,.07,s*.42,1.28,.5,.02);bloco(tr,mat(mix(o.avental===true?'#fff6e6':o.avental,'#c97',.35)),.55,.32,.06,0,.22,.55,.03)}
 if(o.estrela){const f=new T.Shape();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,r=i%2?.17:.37;f[i?'lineTo':'moveTo'](C(a)*r,-S(a)*r)}const g=new T.ExtrudeGeometry(f,{depth:.05,bevelSize:.025,bevelThickness:.02,bevelSegments:2});const m=new T.Mesh(g,mat('#ffd23a',{roughness:.35}));m.position.set(0,1.02,.47);m.castShadow=true;tr.add(m)}
 if(o.mochila){const g=grupo(tr,0,0,-.5);const mm=mat(o.mochila);bloco(g,mm,1.25,1.5,.62,0,.05,-.33,.2);bloco(g,mat(mix(o.mochila,'#000',.2)),.85,.6,.2,0,.15,-.68,.1);for(const s of[-1,1])bloco(tr,mat(mix(o.mochila,'#000',.25)),.2,1.5,1.04,s*.52,.18,0,.05);raiz.userData.mochila=g}
 const braco=s=>{const a=grupo(tr,s*1.16,1.42,0),curta=['camiseta','regata','vestido','macacao'].includes(R)&&!o.longa;bloco(a,R=='regata'?mp:mc,.64,.98,.72,0,-.76,0,.14);const b=grupo(a,0,-.68,0);bloco(b,curta?mp:mc,.59,.68,.66,0,-.62,0,.13);if(!curta)bloco(b,mat(mix(o.camisa,'#000',.16)),.64,.14,.71,0,-.62,0,.05);const m=grupo(b,0,-.60,0);bloco(m,mp,.60,.40,.64,0,-.36,0,.15);bloco(m,mp,.2,.3,.24,-s*.32,-.24,.14,.08);return[a,b,m]};
 const be=braco(1),bd=braco(-1);
 const ca=grupo(tr,0,1.66,0);cil(tr,mp,.32,.34,.2,0,1.58,0);const cb=grupo(ca);bloco(cb,mp,1.9,1.62,1.56,0,.04,0,.36);for(const s of[-1,1])bloco(cb,mp,.2,.42,.42,s*1.0,.62,-.02,.09);
 const ro=new Rosto({...o,sobr:o.sobr,olho:o.olho});const fm=new T.MeshStandardMaterial({map:ro.t,transparent:true,roughness:.5,envMapIntensity:.4,polygonOffset:true,polygonOffsetFactor:-2});const fp=new T.Mesh(new T.PlaneGeometry(1.74,1.52),fm);fp.position.set(0,.685,.786);fp.receiveShadow=true;cb.add(fp);
 if(o.barba){bloco(cb,mh,1.94,.52,1.3,0,-.02,-.10,.2);bloco(cb,mh,.9,.24,.24,0,-.10,.70,.1)}
 const balanca=cabelo(cb,o,mh,hc);chapeu(cb,o);
 const G0=o.altura*(o.crianca?.74:1);raiz.scale.setScalar(G0);if(o.crianca)cb.scale.setScalar(1.2);
 const api={raiz,corpo,tronco:tr,cabeca:cb,maoE:be[2],maoD:bd[2],anteE:be[1],anteD:bd[1],bracoE:be[0],bracoD:bd[0],o,quadril:q,
 // t = segundos do plano; opções: pose:[[0,'idle'],[1.2,'acenar']], cara:[[0,'feliz']], fala:0..1, olha:[x,y], x,y,z, ry, up, sq, incl
 poe(t,p={}){const ks=typeof p.pose=='string'?[[0,p.pose]]:p.pose||[[0,'idle']];let j=J(ks[0][1],t+(p.fase||0),ks[0][2]);for(let i=1;i<ks.length;i++){const[t0,n,a]=ks[i];if(t<t0)break;j=Jl(j,J(n,t-t0+(p.fase||0),a),clamp(mola(t-t0+.015,2.7,.56),0,1.2))}
  const vivo=p.parado?0:1,res=vivo*.018*S(t*2.1+(o.semente||0));const se=o.semente||0;
  for(const[b,v,s]of[[be,j.E,1],[bd,j.D,-1]]){b[0].rotation.set(-v[0],0,s*v[1]);b[1].rotation.x=-v[2]}for(const[b,v,s]of[[pe,j.e,1],[pd,j.d,-1]]){b[0].rotation.set(-v[0],0,s*(v[2]||.03));b[1].rotation.x=v[1]}
  const cor=vivo*(.05*treme(t,14,4));tr.rotation.set(j.t[0]+(p.incl||0)+res*.6,j.t[1]+(p.gira||0),j.t[2]+cor*.5+(p.lado||0));tr.scale.set(1+res*.35,1+res,1+res*.5);const f=p.fala||0;
  const ol=typeof p.olha=='function'?p.olha(t):p.olha||[.35*ruido(t*.45,se+3),.15*ruido(t*.4,se+7)];
  cb.rotation.set(j.h[0]+ol[1]*.16+vivo*(.02*S(t*1.6+se)+f*-.05+.03*S(t*7.3)*f),j.h[1]+ol[0]*.34+vivo*.035*S(t*.9+se*2)+.04*f*S(t*4.1),j.h[2]+vivo*(.03*S(t*1.1+se)+cor)+.03*f*S(t*5.3));
  const sq=p.sq||0;corpo.scale.set(1/Math.sqrt(1-sq),1-sq,1/Math.sqrt(1-sq));corpo.position.y=(p.up||0)+j.y;raiz.position.set(p.x??raiz.position.x,p.y??raiz.position.y,p.z??raiz.position.z);if(p.ry!=null)raiz.rotation.y=p.ry;raiz.rotation.x=p.rx||0;raiz.rotation.z=p.rz||0;
  if(raiz.userData.saia){raiz.userData.saia.rotation.set(.06*S(t*1.8+se)+(j.e[0]+j.d[0])*.12,0,.05*S(t*2.1+se)+.12*treme(t,10,3)+.05*(j.e[0]-j.d[0]));}
  if(raiz.userData.mochila)raiz.userData.mochila.rotation.x=-.05-.06*Math.abs(S(t*7-.8))*(ks.at(-1)[1]=='andar'?1:.1);
  balanca.forEach(([g,a,w,fz,ei])=>g.rotation[ei||'x']=a*(S(t*w+fz)*.5+ruido(t*.8,fz)*.5)+a*2.2*treme(t,12,3.2)+(ks.at(-1)[1]=='correr'?-.25:0));
  const e=expr(t,typeof p.cara=='string'?[[0,p.cara]]:p.cara||[[0,'neutro']]);const u=(t+1.1+se*.73)%3.4,pi=u<.2?S(PI*u/.2):0;ro.o.fala=f>0;ro.pinta(e,f,pi,clamp(ol[0],-1,1),clamp(ol[1],-1,1),t);return api},
 // cola um objeto na mão ('E' ou 'D')
 pega(obj,m='E',x=0,y=-.3,z=.15,r=[0,0,0]){const g=m=='E'?be[2]:bd[2];g.add(obj);obj.position.set(x,y,z);obj.rotation.set(...r);return obj}};
 return api}

function cabelo(c,o,m,hc){const B=[],k=o.cabelo,base=(h=.62,d=1.68,y=1.12)=>bloco(c,m,2.04,h,d,0,y,-.06,.26),nuca=(h=.9)=>bloco(c,m,2.02,h,.5,0,1.5-h,-.62,.2),fr=(x,y,w,h,z=.80,r=0)=>{const b=bloco(c,m,w,h,.24,x,y,z,.09);b.rotation.z=r;return b};
 const m2=mat(mix(hc,'#ffb070',.13),{roughness:.55});
 if(k=='careca')return B;
 if(k=='calvo'){for(const s of[-1,1])bloco(c,m,.26,.62,1.2,s*.95,.62,-.22,.12);nuca(.85);return B}
 if(k=='militar'){base(.42,1.62,1.2);nuca(.6);return B}
 if(k=='pipo'){base();nuca(.8);[[-.80,1.20,.5,.34,.28],[-.38,1.14,.52,.42,.14],[.08,1.17,.5,.36,-.08],[.50,1.12,.5,.44,-.2],[.86,1.21,.36,.34,-.34]].forEach(([x,y,w,h,r],i)=>{const g=grupo(c,x,y+.3,.80);const b=bloco(g,i%2?m2:m,w,h,.28,0,-.3,0,.1);b.rotation.z=r;B.push([g,.05,3+i*.3,i])});[[-.98,.9,-.1],[.98,.9,-.1],[-.98,.72,-.45],[.98,.72,-.45]].forEach(([x,y,z])=>bloco(c,m,.22,.52,.4,x,y,z,.08));
  const g=grupo(c,.05,1.66,.05);const p=[];for(let i=0;i<=26;i++){const u=i/26;if(u<.3)p.push([-.04*u/.3,.62*u/.3,0]);else{const v=(u-.3)/.7,a=PI+v*4.1;p.push([.26+C(a)*(.34-.03*v),.95-S(a-PI)*-.0-S(a)*(.36-.05*v)-.0,0])}}const tb=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(q=>new T.Vector3(...q))),50,.165,14),m);tb.castShadow=true;g.add(tb);bola(g,m,.165,...p.at(-1));g.scale.set(.82,.74,.82);B.push([g,.16,3.4,0,'z'],[g,.10,2.7,2,'x']);return B}
 if(k=='curto'){base(.55);nuca(.72);fr(-.5,1.24,1.0,.26,.76,.05);fr(.46,1.26,1.0,.24,.76,-.07)}
 if(k=='lado'){base(.6);nuca(.75);const g=grupo(c,-.6,1.5,.72);const b=bloco(g,m2,1.5,.36,.34,.42,-.26,.06,.14);b.rotation.z=.16;fr(-.72,1.08,.5,.42,.78,-.3);B.push([g,.03,2,1])}
 if(k=='topete'){base(.5);nuca(.7);for(let i=0;i<4;i++){const g=grupo(c,-.6+i*.4,1.6,.45);const b=bloco(g,i%2?m2:m,.48,.62,.6,0,-.1,.1,.18);b.rotation.x=.35;B.push([g,.04,3,i])}}
 if(k=='espetado'){base(.5);nuca(.8);const r=sorteio(4);for(let i=0;i<15;i++){const g=grupo(c,-.85+(i%5)*.42,1.52,.55-Math.floor(i/5)*.55);const s=new T.Mesh(new T.ConeGeometry(.27,.85,6),i%3?m:m2);s.position.y=.25;s.castShadow=true;g.add(s);g.rotation.z=-(-.85+(i%5)*.42)*.5;g.rotation.x=.3-Math.floor(i/5)*.35;s.rotation.y=r()*3}for(let i=0;i<4;i++){const s=new T.Mesh(new T.ConeGeometry(.22,.42,5),m);s.position.set(-.62+i*.42,1.27,.80);s.rotation.x=PI-.1;s.castShadow=true;c.add(s)}}
 if(k=='cacheado'||k=='black'){const G=k=='black'?1:0,r=sorteio(9);base(.5);nuca(.8);for(let i=0;i<(G?46:34);i++){const a=r()*2*PI,e=r()*1.25,R=G?1.38:1.06;bola(c,i%4?m:m2,r.entre(.28,.4)*(G?1.25:1),C(a)*C(e)*R*1.0,1.02+S(e)*R*.72+(S(a)>0?.12:-.15),S(a)*C(e)*R*.84-.1)}}
 if(k=='coque'){base(.58);nuca(.78);fr(-.5,1.12,1.0,.32,.79,.2);fr(.5,1.12,1.0,.32,.79,-.2);for(const s of[-1,1])bloco(c,m,.2,.55,.6,s*.98,.78,.2,.09);const g=grupo(c,0,1.72,-.2);bola(g,m2,.52,0,.28,0,1,.86,1);const a=new T.Mesh(new T.TorusGeometry(.34,.08,8,20),mat(o.fita||'#d0577a'));a.rotation.x=PI/2;a.position.y=.0;g.add(a);B.push([g,.05,3,0,'z'])}
 if(k=='longo'||k=='franja'||k=='ondulado'){base(.6);for(let i=0;i<5;i++)fr(-.8+i*.4,1.04,.44,k=='franja'?.46:.34,.80,(i-2)*-.06);for(const s of[-1,1]){const g=grupo(c,s*.96,1.4,.05);bloco(g,m,.32,2.1,1.2,0,-2.1,-.1,.14);if(k=='ondulado')for(let i=0;i<4;i++)bola(g,m2,.3,s*.06,-.5-i*.5,.35);B.push([g,.06,2.2,s,'x'],[g,.04,2.6,s+1,'z'])}const g=grupo(c,0,1.4,-.72);bloco(g,m,2.0,2.3,.36,0,-2.3,0,.16);B.push([g,.07,2.1,2])}
 if(k=='chanel'){base(.62);for(let i=0;i<5;i++)fr(-.8+i*.4,1.02,.44,.42,.80,0);for(const s of[-1,1])bloco(c,m,.34,1.3,1.3,s*.97,.15,-.05,.14);bloco(c,m,2.0,1.35,.4,0,.12,-.72,.16)}
 if(k=='rabo'){base(.58);nuca(.7);for(let i=0;i<4;i++)fr(-.66+i*.44,1.08,.48,.36,.80,.18-i*.1);const g=grupo(c,0,1.35,-.95);bola(g,mat(o.fita||'#ffd23a'),.2);const b=bloco(g,m2,.6,1.6,.5,0,-1.55,-.2,.2);b.rotation.x=.2;B.push([g,.18,3.1,0],[g,.12,2.4,1,'z'])}
 if(k=='trancas'){base(.58);nuca(.7);for(let i=0;i<5;i++)fr(-.8+i*.4,1.08,.42,.34,.80,0);for(const s of[-1,1]){const g=grupo(c,s*1.04,1.0,-.1);for(let i=0;i<4;i++)bola(g,i%2?m:m2,.27-.02*i,s*.08,-.2-i*.4,0);bola(g,mat(o.fita||'#e8415a'),.17,s*.08,-1.72,0);B.push([g,.16,3.3,s],[g,.12,2.7,s+2,'z'])}}
 if(k=='moicano'){base(.2,1.5,1.42);for(let i=0;i<6;i++){const g=grupo(c,0,1.6,.6-i*.26);const b=bloco(g,i%2?m:m2,.34,.85-Math.abs(i-2)*.07,.36,0,-.1,0,.1);B.push([g,.05,4,i])}}
 if(k=='dreads'){base(.5);const r=sorteio(3);for(let i=0;i<20;i++){const a=PI*.12+i/19*PI*1.76+PI/2;const g=grupo(c,C(a)*1.0,1.42,S(a)*.8-.05);const h=r.entre(.7,1.25)*(S(a)>.55?.36:1);bloco(g,i%3?m:m2,.24,h,.24,0,-h,0,.1);B.push([g,.08,3,i])}for(let i=0;i<8;i++)bloco(c,m2,.3,.3,.5,-.7+(i%4)*.46,1.56,-.35+Math.floor(i/4)*.6,.12)}
 return B}
function chapeu(c,o){const k=o.chapeu;if(!k)return;const m=mat(o.corChapeu||{bone:'#e0483e',gorro:'#3f8f7a',palha:'#e9c46a',capacete:'#f3b62e',chef:'#ffffff',coroa:'#ffcf3a',festa:'#8a5fd6',natal:'#d8303a',cartola:'#2a2530'}[k],k=='coroa'?{metalness:.8,roughness:.25}:{}),g=grupo(c,0,1.34,-.05);
 if(k=='bone'){bloco(g,m,2.12,.62,1.74,0,0,0,.28);bloco(g,m,1.8,.12,.95,0,.02,1.15,.05);bola(g,m,.13,0,.64,0)}if(k=='gorro'){bloco(g,m,2.14,.72,1.76,0,0,0,.32);bloco(g,mat('#fff6e6'),2.2,.32,1.82,0,-.12,0,.13);bola(g,mat('#fff6e6'),.3,0,.86,0)}
 if(k=='palha'){cil(g,m,1.75,1.8,.12);cil(g,m,.95,1.08,.62,0,.05);cil(g,mat('#c8323a'),1.1,1.1,.18,0,.1)}if(k=='capacete'){bloco(g,m,2.16,.7,1.8,0,0,0,.34);bloco(g,m,2.35,.12,2.1,0,-.02,.12,.05);bloco(g,m,.4,.14,1.7,0,.64,0,.06)}
 if(k=='chef'){cil(g,m,.95,.95,.6);for(let i=0;i<7;i++)bola(g,m,.5,C(i*.9)*.6,.8,S(i*.9)*.5)}if(k=='coroa'){for(let i=0;i<8;i++){const a=i*PI/4,b=bloco(g,m,.62,i%2?.75:.5,.16,C(a)*.95,.1,S(a)*.76,.05);b.rotation.y=PI/2-a;bola(g,luzm(i%2?'#e0304a':'#3f8fe8',.8),.1,C(a)*.99,i%2?.92:.66,S(a)*.8)}}
 if(k=='festa'){cil(g,m,.02,.62,1.3,0,.1);bola(g,mat('#ffd23a'),.2,0,1.45,0)}if(k=='natal'){bloco(g,mat('#fff'),2.2,.36,1.84,0,-.1,0,.15);cil(g,m,.35,.98,.8,0,.15);const b=cil(g,m,.14,.38,.8,.35,.8);b.rotation.z=-.9;bola(g,mat('#fff'),.27,.98,.92,0)}if(k=='cartola'){cil(g,m,1.3,1.3,.1);cil(g,m,.85,.82,1.2);cil(g,mat('#c8323a'),.86,.86,.22,0,.08)}}

// ---------- elenco fixo da série e sorteio de milhares ----------
export const ELENCO={
 pipo:{pele:'media',cabelo:'pipo',cor:'castanho',olho:'#7a4a22',roupa:'moletom',camisa:'#ff8a2b',camisa2:'#fff3df',estrela:1,calca:'#3f62b8',sapato:'#ffd23a',crianca:1,sardas:1,semente:1},
 mae:{pele:'media',cabelo:'coque',cor:'castanho',olho:'#5a7a3a',roupa:'vestido',camisa:'#e0557f',camisa2:'#ffe1ea',sapato:'#8a3a55',cilios:1,semente:2},
 pai:{pele:'media',cabelo:'lado',cor:'castanho',olho:'#4a6a8a',roupa:'camisa',camisa:'#3f78c8',camisa2:'#dfeaff',calca:'#4a4f68',sapato:'#6b4028',barba:1,altura:1.04,semente:3},
 vo:{pele:'parda',cabelo:'coque',cor:'grisalho',olho:'#6a4a8a',roupa:'vestido',estampa:'bolinha|#8f6fd0|#c9b4f2',camisa:'#8f6fd0',camisa2:'#f3e9ff',sapato:'#5a4580',oculos:'#8a4a2a',idade:1,cilios:1,altura:.94,fita:'#b48bea',semente:4,longa:1},
 vovo:{pele:'parda',cabelo:'calvo',cor:'grisalho',olho:'#4a5a3a',roupa:'sueter',camisa:'#5f8f5a',camisa2:'#e9e3c8',calca:'#7a6248',sapato:'#4a3526',oculos:true,bigode:1,idade:1,altura:.97,semente:5},
 tio:{pele:'parda',cabelo:'curto',cor:'preto',olho:'#5a3a22',roupa:'jaqueta',camisa:'#2f8f6a',camisa2:'#f4efe4',calca:'#3a3f58',sapato:'#4a3526',barba:1,altura:1.05,semente:6}};
export function figurante(s){const r=sorteio(s+17),c=r()<.3,v=!c&&r()<.18,mul=r()<.5,hs=mul?['coque','longo','chanel','rabo','trancas','franja','ondulado','cacheado','black','dreads']:['curto','lado','espetado','cacheado','black','militar','topete','moicano','calvo','dreads'];
 const cores=['#e0483e','#f39a2d','#f3c93a','#4fae5a','#2f9f95','#3f8fe0','#5a63d8','#9a5fd6','#ef7fb0','#e9e3d6','#3a3f58','#8a5a3a'],a=r.de(cores);let b=r.de(cores);const est=r()<.45?r.de(['listra','listrah','xadrez','bolinha','flor'])+`|${a}|${b}`:null;
 return{pele:r.de(Object.keys(PELES)),cabelo:r.de(hs),cor:v?r.de(['grisalho','branco']):r.de(['preto','preto','castanho','castanho','claro','loiro','ruivo','azul','rosa']),olho:r.de(['#5a3a22','#3a6a8a','#4a7a3a','#7a4a22','#3a3a3a']),roupa:mul&&r()<.45?'vestido':r.de(ROUPAS.filter(x=>x!='vestido')),estampa:est,camisa:a,camisa2:b,calca:r.de(['#3b4a72','#5a4636','#2e3340','#7a6a4a','#4a6a5a','#8a3a4a']),sapato:r.de(['#f4f1ea','#2b2530','#c8323a','#6b4028','#ffd23a']),crianca:c,idade:v?1:0,oculos:r()<.22,barba:!mul&&!c&&r()<.3,bigode:!mul&&!c&&r()<.15,cilios:mul,chapeu:r()<.22?r.de(CHAPEUS):null,corChapeu:r()<.5?r.de(cores):undefined,altura:r.entre(.9,1.1),semente:s%50}}
export const combinacoes=()=>Object.keys(PELES).length*TIPOS.length*Object.keys(CABELOS).length*ROUPAS.length*CHAPEUS.length*12*6*2*2;

// ABRAÇO SEM CARA DE BEIJO: os dois de lado um pro outro, corpos desencontrados, cada rosto passa por cima do ombro do outro e olha pra FORA.
// abracados(t,a,b,{x,y,z,cara}) -> a fica à esquerda, b à direita. a = o mais alto, de preferência.
export function abracados(t,a,b,{x=0,y=0,z=0,ca='sorriso',cb='alivio',k=1}={}){const kid=b.o.crianca,d=lerp(2.4,kid?.95:.86,k),dz=lerp(0,.52,k),r=.05*S(t*1.7);
 a.poe(t,{x:x-d,y,z:z-dz,ry:PI/2-.22*k,pose:k<.5?'estica':'abraco',cara:ca,olha:[0,.1],incl:kid?.32*k:0,lado:r});a.cabeca.rotation.y=.62*k;a.cabeca.rotation.z=.20*k;
 b.poe(t,{x:x+d*.92,y,z:z+dz,ry:-PI/2-.22*k,pose:k<.5?'cima':'abraco',cara:cb,olha:[0,.1],lado:-r});b.cabeca.rotation.y=.95*k;b.cabeca.rotation.z=-.16*k}
