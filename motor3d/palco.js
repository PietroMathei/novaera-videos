// PALCO: junta roteiro (words.json) + episódio (ep.js), monta cada plano sob demanda e entrega quadros prontos com legenda.
import {T,Pintor,Camera,mola,clamp,lerp,tela} from './nucleo.js';
const Q=new URLSearchParams(location.search),DEIT=!!Q.get('wide'),PE=!!Q.get('pe'),W=DEIT?1920:1080,H=DEIT?1080:1920,w3=+Q.get('w')||810,h3=Math.round(w3*H/W);
await Promise.all(['900 40px Poppins','700 40px Poppins','700 40px Fredoka'].map(f=>document.fonts.load(f)));
const pin=new Pintor(w3,h3),cam=new Camera(DEIT,PE),sai=tela(W,H,()=>{}),g=sai.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';document.body.append(sai);
const ep=Q.get('ep')?await import('/eps/'+Q.get('ep')+'/ep.js'):null;const R=ep?await (await fetch('/eps/'+Q.get('ep')+'/tempo.json')).json():{L:[],total:10};
const lim=s=>s.toLowerCase().replace(/[^\wà-ú-]/g,'');
export const em=(l,p,k=0,fim=false)=>{const c=R.L[l-1].w.filter(x=>lim(x[0])==lim(p)&&(!(DEIT||PE)||p[0]==p[0].toLowerCase()||x[0][0]==p[0]));if(!c[k])throw Error(`linha ${l}: "${p}" não achada`);return c[k][fim?2:1]};
window.__em=em;
const planos=ep?ep.planos({em,R}).map(p=>({...p,a:p.ini==null?R.L[p.l-1].ini:typeof p.ini=='number'?R.L[p.l-1].ini+p.ini:em(p.l,...[].concat(p.ini))-.06})):[];if(planos[0])planos[0].a=0;planos.sort((a,b)=>a.a-b.a);planos.forEach((p,i)=>p.b=planos[i+1]?.a??R.total);
let atual=-1,vivo=null;const fala=t=>{const l=R.L.findIndex(x=>t>=x.ini-.02&&t<x.fim+.05);if(l<0)return[0,0];const e=R.L[l].env,k=Math.floor((t-R.L[l].ini)*50);return[l+1,e[clamp(k,0,e.length-1)]||0]};
function monta(i){if(vivo){vivo.s.traverse(o=>{if(o.material?.map?.isCanvasTexture&&o.material.map.repeat.x==1&&!o.material.map.__k)0});}atual=i;const p=planos[i];vivo=p.f({D:p.b-p.a,a:p.a,b:p.b,em:(l,x,k,f)=>em(l,x,k,f)-p.a});return vivo}
// legenda: 1 a 3 palavras, palavra-chave amarela, entra com mola
const CH=[];for(const l of R.L){let c=[];for(const x of l.w){if(c.length&&(c.length>=3||(c.map(y=>y[0]).join(' ')+x[0]).length>13||/[.,!?:]$/.test(c.at(-1)[0]))){CH.push(c);c=[]}c.push(x)}if(c.length)CH.push(c)}
const KW=new Set((ep?.CHAVES||'').split(' ').map(lim));
function legenda(t){for(let i=0;i<CH.length;i++){const c=CH[i],a=c[0][1]-.02,b=Math.min(c.at(-1)[2]+.18,CH[i+1]?CH[i+1][0][1]-.02:9e9);if(t<a||t>=b)continue;const q=mola(t-a+.03,5.2,.5),s=c.map(x=>x[0].replace(/[.,:]$/,'').replace(/^["“]|["”]$/g,''));g.save();g.font=DEIT?'900 50px Poppins':'900 82px Poppins';const sp=DEIT?17:24,W0=s.map(x=>g.measureText(x).width),tot=W0.reduce((x,y)=>x+y,0)+sp*(s.length-1),z=Math.min(1,960/tot)*lerp(.72,1,q);g.translate(W/2,(ep.LEG_Y||(DEIT?1026:1440)));g.scale(z,z);g.textBaseline='middle';g.lineJoin='round';let x=-tot/2;s.forEach((p,k)=>{const f=KW.has(lim(p));g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=16;g.shadowOffsetY=7;g.strokeStyle='#15101a';g.lineWidth=DEIT?12:20;g.strokeText(p,x,0);g.shadowColor='transparent';g.fillStyle=f?'#ffe03a':'#fff';g.fillText(p,x,0);x+=W0[k]+sp});g.restore();return}}
function gancho(t){const s=ep?.GANCHO;if(!s||t>2.6)return;const q=t<=.0?1:1,a=clamp((2.6-t)/.25);g.save();g.globalAlpha=a;g.font='900 58px Poppins';const P=s.split(' '),L=[''];for(const p of P){if(g.measureText(L.at(-1)+' '+p).width>820)L.push(p);else L[L.length-1]+=(L.at(-1)?' ':'')+p}const h=L.length*72+44,y=230;g.fillStyle='#ffe03a';g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=24;g.shadowOffsetY=10;g.beginPath();g.roundRect(W/2-450,y,900,h,30);g.fill();g.shadowColor='transparent';g.fillStyle='#1b1420';g.textAlign='center';g.textBaseline='middle';L.forEach((l,i)=>g.fillText(l,W/2,y+60+i*72));g.restore()}
const bk=tela(96,96,q=>{const r=q.createRadialGradient(48,48,6,48,48,46);r.addColorStop(0,'rgba(255,235,200,.5)');r.addColorStop(.8,'rgba(255,225,180,.42)');r.addColorStop(1,'rgba(255,220,170,0)');q.fillStyle=r;q.fillRect(0,0,96,96)});
function cine(t,cam){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<12;i++){const a=Math.sin(i*91.7)*.5+.5,b=Math.sin(i*47.3+2)*.5+.5,z=22+70*b,x=(a*2200+t*(9+16*b)*(i%2?1:-1)+4400)%2200-140,y=110+((b*7919)%1)*860+34*Math.sin(t*.4+i*2);g.globalAlpha=(.05+.07*(.5+.5*Math.sin(t*.7+i*3)))*(1-(cam.preto||0));g.drawImage(bk,x,y,z,z)}g.restore();g.fillStyle='#000';g.fillRect(0,0,W,103);g.fillRect(0,H-103,W,103)}
export function quadro(t,legendas=true){let i=planos.findIndex(p=>t>=p.a&&t<p.b);if(i<0)i=planos.length-1;const laco=ep?.LACO&&t>=R.total-2/30;if(laco){i=0;t=0}if(i!=atual)monta(i);const p=planos[i],tl=t-p.a,[l,v]=laco?[0,0]:fala(t);cam.preto=0;cam.sat=1;cam.exp=1;vivo.s.anima(tl);vivo.f(tl,cam,l==p.l||p.fala?v:0);
 // passagem rápida: borrão de câmera nos cortes marcados
 if(p.varre&&tl<.16&&i)cam.borrao=[.22*(1-tl/.16)*(p.varre==2?0:1),.16*(1-tl/.16)*(p.varre==2?1:0)];const n=planos[i+1];if(n?.varre&&p.b-t<.12)cam.borrao=[.2*(1-(p.b-t)/.12)*(n.varre==2?0:1),.15*(1-(p.b-t)/.12)*(n.varre==2?1:0)];
 pin.pinta(vivo.s,cam,t);g.globalAlpha=1;g.drawImage(pin.r.domElement,0,0,W,H);if(DEIT)cine(t,cam);if(vivo.hud)vivo.hud(g,tl);if(legendas&&!laco)legenda(t);gancho(t)}
window.quadro=(t,l)=>{quadro(t,l);return sai.toDataURL('image/jpeg',.94)};
window.planosInfo=()=>planos.map((p,i)=>[i,p.l,+p.a.toFixed(2),+p.b.toFixed(2),p.n||'']);window.TOTAL=R.total;
// catálogo e testes soltos
if(Q.get('teste')){const m=await import('/'+Q.get('teste'));window.cena=async(n,t)=>{const v=m.default[n]();v.s.anima(t);cam.borrao=[0,0];v.f(t,cam,.5);pin.pinta(v.s,cam,t);g.drawImage(pin.r.domElement,0,0,W,H);v.hud?.(g,t);return sai.toDataURL('image/jpeg',.94)};window.nomes=Object.keys(m.default)}
window.pronto=1;
