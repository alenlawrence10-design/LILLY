<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>something special for you</title>
<meta name="claude:search" content="A romantic ASCII-art night garden. Glowing characters fly in from every edge to spell a message, then a button opens a pond of red spider lilies (higanbana) that bloom, shoot golden filaments and melt into embers. Honey bees drift between flowers and follow your finger. Tap the water to plant more lilies.">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
:root{color-scheme:dark;--ink:#ffe3d6;--rose:rgba(255,70,90,.8);--bg:#050309;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
html,body{height:100%;margin:0;background:var(--bg);overflow:hidden;font-family:"Courier New",monospace}
canvas{position:fixed;inset:0;width:100%;height:100%;touch-action:none}
#go{position:fixed;left:50%;bottom:calc(13vh + env(safe-area-inset-bottom,0px));transform:translateX(-50%);font:inherit;font-size:18px;letter-spacing:.2em;color:var(--ink);background:rgba(255,60,80,.12);border:1px solid rgba(255,200,170,.55);border-radius:40px;padding:14px 38px;opacity:0;pointer-events:none;transition:opacity 1.4s,background .3s;cursor:pointer;animation:pl 2.6s ease-in-out infinite}
#go.show{opacity:1;pointer-events:auto}
#go:hover,#go:focus-visible{background:rgba(255,60,80,.3);outline:2px solid var(--ink);outline-offset:4px}
@keyframes pl{50%{box-shadow:0 0 26px rgba(255,70,90,.55)}}
#msg,#hint{position:fixed;left:0;right:0;text-align:center;pointer-events:none;color:var(--ink)}
#msg{bottom:calc(6vh + env(safe-area-inset-bottom,0px));font-size:clamp(19px,4.6vw,32px);font-weight:bold;letter-spacing:.14em;text-shadow:0 0 14px var(--rose),0 2px 4px #000,0 0 3px #000;min-height:1.4em}
#hint{bottom:calc(2.4vh + env(safe-area-inset-bottom,0px));font-size:13px;letter-spacing:.1em;opacity:0;transition:opacity 2s;color:#e6cdd8;text-shadow:0 1px 3px #000}
@media (prefers-reduced-motion:reduce){#go{animation:none}}
</style></head><body>
<canvas id="c"></canvas>
<button id="go">go ahead</button>
<div id="msg" aria-live="polite"></div><div id="hint">tap the water to grow another lily</div>
<script>
const $=i=>document.getElementById(i),C=$('c'),X=C.getContext('2d',{alpha:false}),btn=$('go'),msg=$('msg'),hint=$('hint');
let W,H,CELL,WL,mode=0,T=0,last=0,t1=0,skip=1,cnt=0,acc=0,fr=0,GA=1,P=[],L=[],RP=[],SP=[],typed=-1;
const ptr={x:0,y:0,t:-9};
const R=(a,b)=>a+Math.random()*(b-a),cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),sm=(a,b,v)=>{v=cl((v-a)/(b-a));return v*v*(3-2*v)},eo=v=>1-Math.pow(1-cl(v),3);
const lp=(p,b)=>{b=cl(b)*(p.length-1);const i=Math.min(b|0,p.length-2),f=b-i;return p[i].map((v,k)=>v+(p[i+1][k]-v)*f)};
const mk=p=>Array.from({length:16},(_,i)=>'rgb('+lp(p,i/15).map(Math.round)+')');
const RED=mk([[40,0,14],[120,4,24],[214,16,40],[255,84,72],[255,176,156]]),GOLD=mk([[90,40,6],[190,110,16],[255,176,40],[255,226,130],[255,248,214]]),STEM=mk([[14,18,10],[40,50,22],[110,96,40],[214,160,70]]),WAT=mk([[10,6,30],[40,30,90],[120,90,170],[220,200,240]]),LEAF=mk([[6,20,8],[20,70,24],[70,140,50],[170,210,110]]),YEL=mk([[40,60,10],[150,170,30],[255,225,70],[255,250,200]]),ORG=mk([[80,30,6],[200,90,20],[255,170,70],[255,225,160]]);
const mkSp=(c,s)=>{const z=Math.ceil(CELL*2.2),cv=document.createElement('canvas');cv.width=cv.height=z*DD;const q=cv.getContext('2d');q.scale(DD,DD);q.font=X.font;q.textAlign='center';q.textBaseline='middle';q.fillStyle=s;q.fillText(c,z/2,z/2);return{cv,z}};
const g=(c,x,y,s,a)=>{a*=GA;if(a<.03)return;let m=SPR.get(s);if(!m)SPR.set(s,m={});let sp=m[c];if(!sp)sp=m[c]=mkSp(c,s);X.globalAlpha=a>1?1:a;X.drawImage(sp.cv,x-sp.z/2,y-sp.z/2,sp.z,sp.z)};
const gOld=(c,x,y,s,a)=>{a*=GA;if(a<.03)return;const k=c+s;let sp=SPR.get(k);
 if(!sp){if(SPR.size>6000)SPR.clear();const z=Math.ceil(CELL*2.2),cv=document.createElement('canvas');cv.width=cv.height=z*DD;const q=cv.getContext('2d');q.scale(DD,DD);q.font=X.font;q.textAlign='center';q.textBaseline='middle';q.fillStyle=s;q.fillText(c,z/2,z/2);sp={cv,z};SPR.set(k,sp)}
 X.globalAlpha=a>1?1:a;X.drawImage(sp.cv,x-sp.z/2,y-sp.z/2,sp.z,sp.z)};
const SC='-/|\\',st=(dx,dy)=>{let a=Math.atan2(-dy,dx)*57.3;a=((a%180)+180)%180;return SC[a<22.5||a>157.5?0:a<67.5?1:a<112.5?2:3]};
const STARS=Array.from({length:130},()=>({x:Math.random(),y:Math.random()*.62,m:R(.5,2),p:R(0,6)}));
const FLY=Array.from({length:22},()=>({a:R(.2,.9),b:R(.2,.9),m:R(.05,.2),p:R(0,6),y:R(.25,.8)}));
let bees=[],koi=[],DD=1,LOW=matchMedia('(pointer:coarse)').matches,rt,WJ=null;const SPR=new Map(),WS=Array.from({length:90},()=>({x:Math.random(),u:Math.random(),p:Math.random()*6}));

function rs(){const D=DD=Math.min(devicePixelRatio||1,1.5);SPR.clear();WJ=null;W=innerWidth;H=innerHeight;C.width=Math.round(W*D);C.height=Math.round(H*D);X.setTransform(D,0,0,D,0,0);
 CELL=cl(Math.min(W,H)/92,6.5,10);WL=H*.66;X.font='bold '+(CELL+1)+'px "Courier New",monospace';X.textAlign='center';X.textBaseline='middle';if(mode==0)buildText()}

function buildText(){
 const o=document.createElement('canvas'),q=o.getContext('2d');o.width=W;o.height=H;
 const ln=W<640?['something','special','for you']:['something special','for you'];
 const fs=Math.min(W/(Math.max(...ln.map(s=>s.length))*.62),H*.15);
 q.font='bold '+fs+'px "Courier New",monospace';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#fff';
 ln.forEach((s,i)=>q.fillText(s,W/2,H*.4+(i-(ln.length-1)/2)*fs*1.25));
 const d=q.getImageData(0,0,W,H).data,s=Math.max(5,fs/12|0);P=[];
 for(let y=0;y<H;y+=s)for(let x=0;x<W;x+=s)if(d[(y*W+x)*4+3]>140){
  const a=R(0,6.28),r=Math.hypot(W,H)*R(.6,1);
  P.push({tx:x,ty:y,sx:W/2+Math.cos(a)*r,sy:H/2+Math.sin(a)*r,d:R(0,1.8)+x/W*.8,sp:R(-1,1),ch:'#@%8&'[Math.random()*5|0],c:Math.random()<.15,r:Math.random(),dx:R(-1,1)})}}

function mkL(x,y0,born,hero){const s=.45+cl((y0-WL)/(H-WL))*.8;
 return{x,y0,s,h:H*(hero?.62:.42)*s,born,life:R(20,25),bend:R(-.05,.05)*H,seed:R(0,9),nf:hero?8:6,hero,j:Array.from({length:60},()=>R(.85,1.15)),hx:x,hy:y0,bl:0}}

const TONEC='.:-=+*o%#@';
function drawL(l,t){
 const a=t-l.born;if(a<0)return;
 if(a>l.life+3.4){l.born=t+R(0,2);l.life=R(20,25);l.bl=0;return}
 const grow=eo(a/3),bl=sm(2.2,6.5,a),melt=sm(l.life,l.life+3.4,a),al=1-melt,h=l.h,y0=l.y0,hi=l.s>.7;
 let i=0;const hs=k=>{const v=Math.sin(k*127.1+l.seed*311.7)*43758.5;return v-Math.floor(v)};
 const pt=(c,x,y,col,q)=>{i++;const r=hs(i);if(melt>0){y+=melt*melt*(20+60*r);x+=melt*(r-.5)*40}
  g(c,x,y,col,q*al);if(i%3==0&&!LOW){const ry=y0+(y0-y)*.8+Math.sin(t*2+y*.05)*2;g(c,x+Math.sin(t*1.6+y*.04)*3,ry,col,q*al*.3)}};
 const nl=hi?(LOW?7:9):5,NL=hi?(LOW?9:12):7;const ST=[[l.x,y0]];
 for(let k=0;k<nl;k++){const sd=k%2?1:-1,ang=sd*(.1+.85*((k>>1)/(nl/2)))*(.9+.2*l.j[k]),Ll=h*.6*grow*(.75+.25*l.j[k+10]);let px=l.x+sd*CELL*(.4+k*.18),py=y0;const LE=[[px,py]],RE=[[px,py]];
  for(let m=1;m<=NL;m++){const u=m/NL,a2=ang+sd*.9*u*u*(1+.3*l.j[k+20]),sp=Ll/NL,dx=Math.sin(a2)*sp,dy=-Math.cos(a2)*sp;px+=dx;py+=dy;
   const w=Math.pow(Math.sin(Math.PI*Math.min(1,u*.96+.04)),.6)*h*.02*(1-.3*u)*(.5+.5*grow);LE.push([px-Math.cos(a2)*w,py-Math.sin(a2)*w]);RE.push([px+Math.cos(a2)*w,py+Math.sin(a2)*w]);
   for(const v of hi?[-1,-.6,-.2,.2,.6,1]:[-1,0,1]){const b=.28+.28*u+(Math.abs(v)<.5?.1:0)+.06*Math.sin(m+k);pt(st(dx,dy),px+Math.cos(a2)*v*w,py+Math.sin(a2)*v*w,LEAF[cl(b)*15|0],.95)}}fillBlade(LE,RE,al,LEAF[4])}
 const n=Math.max(8,h*grow/(CELL*.7)|0),sw=Math.sin(t*1.1+l.seed)*.01*H*grow;let hx=l.x,hy=y0;
 for(let k=0;k<=n;k++){const u=k/n;hx=l.x+l.bend*Math.sin(u*2.8)*.5+sw*u*u;hy=y0-u*h*grow;if(k)ST.push([hx,hy]);pt('|',hx,hy,LEAF[5+(u*4|0)],.95);pt(u>.5?'!':'|',hx+CELL*.5,hy,LEAF[3+(u*4|0)],.7)}
 if(al>.05){X.globalAlpha=GA*al*.8;X.strokeStyle=LEAF[4];X.lineWidth=Math.max(2,CELL*.5);X.beginPath();ST.forEach((p,q)=>q?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.stroke()}
 l.hx=hx;l.hy=hy;l.bl=bl*al;
 for(const b of hi?[[-.1,.03,-.7],[.09,0,.6]]:[[.08,0,.6]]){const bx=hx+b[0]*h*.3,by=hy+b[1]*h*.3,an=b[2],bL=h*.13*grow;
  for(let m=0;m<=7;m++){const u=m/7,cx=bx+Math.sin(an)*bL*u,cy=by-Math.cos(an)*bL*u,w=Math.sin(Math.PI*(.1+.8*u))*h*.03;for(let q=0;q<3;q++){const v=q-1;pt(m<3&&q!=1?':':u>.5?'#':'%',cx+Math.cos(an)*v*w,cy+Math.sin(an)*v*w,u>.45?RED[cl(.35+.3*u)*15|0]:LEAF[8],.95)}}}
 const FO=[[0,-.1,.8,0],[-.17,.02,.55,-.3],[.17,-.01,.62,.3]],nfl=hi?3:2,Rp0=h*.2,NU=hi?(LOW?8:11):6,NV=hi?(LOW?6:8):4;
 for(let k=0;k<nfl;k++){
  const o=FO[k],bkF=sm(0,1,bl*1.5-k*.35);if(bkF<=0)continue;
  const gx=hx+o[0]*h*(.3+.7*bkF),gy=hy+o[1]*h*(.3+.7*bkF)-CELL*.5;
  const pn=Math.max(2,Math.hypot(gx-hx,gy-hy)/(CELL*.7)|0);for(let m=0;m<pn;m++){const u=m/pn;pt(st(gx-hx,gy-hy),hx+(gx-hx)*u,hy+(gy-hy)*u,LEAF[6],.9)}
  const Rp=Rp0*(.35+.65*bkF),tl=1+(o[2]-1)*bkF,shx=o[3]*bkF,rot=k*.9+l.seed;
  for(let j=0;j<6;j++){
   const p0=rot+j*1.0472,psi=Math.atan2(Math.sin(p0+1.5708),Math.cos(p0+1.5708)),ph=-1.5708+psi*Math.pow(bkF,.6),c=Math.cos(ph),s=Math.sin(ph),ww=(j%2?1.15:.9)*(.5+.5*bkF);const PE=[[gx,gy]],PF=[[gx,gy]];
   for(let m=1;m<=NU;m++){const u=m/NU,r=u*Rp*(j%2?.92:1),wd=ww*.26*Math.pow(Math.sin(Math.PI*(.1+.84*u)),.8)*Rp;
    for(let q=0;q<NV;q++){const v=q/(NV-1)*2-1,lat=v*wd+Math.sin(u*14+j*3)*Rp*.012*bkF*Math.abs(v),rx=c*r-s*lat,ry=s*r+c*lat+Rp*.18*u*u*(s>0?1:.3)*bkF,X1=gx+rx+shx*ry,Y1=gy+ry*tl;if(q==0)PE.push([X1,Y1]);else if(q==NV-1)PF.push([X1,Y1]);
     const b=.32+.3*Math.sin(Math.PI*(.12+.8*u))+.09*(-c*.5-s*.8)-.1*Math.exp(-v*v*60)+.05*Math.sin(v*13+j)+(Math.abs(v)>.85?.08:0)+.05*Math.sin(t*2+u*5+j)+.08*Math.abs(Math.sin(v*9+j))*u-.06*(j%2),th=u<.22;
     const fk=u<.6&&u>.2&&Math.sin(u*47+v*19+j*7+k)>.92;pt(th?'*':fk?':':TONEC[cl(b)*9.99|0],X1,Y1,th?YEL[cl(.25+u*3)*15|0]:fk?RED[2]:RED[cl(b*1.15)*15|0],.97)}}fillBlade(PE,PF,al,RED[5])}
  if(bkF>.5){const sb=sm(.5,1,bkF),Ls=Rp*.62*sb;
   for(let j=0;j<6;j++){const ps=rot+.5+j*1.0472+.3*Math.sin(j*5),ca=Math.cos(ps),sa=Math.sin(ps);let px=gx,py=gy;
    for(let m=1;m<=6;m++){const u=m/6,nx=gx+ca*Ls*u*.7*(1+.2*Math.sin(t*1.4+j)*u),ny=gy+sa*Ls*u*.7*tl-Ls*.55*u*u;pt(m==6?'@':st(nx-px,ny-py),nx,ny,m==6?ORG[9]:ORG[4+m%3],1);if(m==6)pt('%',nx+CELL*.4,ny-CELL*.2,ORG[7],.9);px=nx;py=ny}
    if(Math.random()<.0008)SP.push({x:px,y:py,vx:R(-20,20),vy:R(-40,-10),l:1})}
   for(let m=1;m<=7;m++){const u=m/7;pt(m==7?'*':'|',gx+Math.sin(t*1.2)*u*u*3-Ls*.2*u,gy-Ls*.85*u,m==7?YEL[15]:LEAF[11],1)}}}
}
function drawLOld(l,t){
 const a=t-l.born;if(a<0)return;
 if(a>l.life+3.4){l.born=t+R(0,2);l.life=R(20,25);l.bend=R(-.05,.05)*H;l.bl=0;return}
 const grow=eo(a/3),bl=sm(2.4,6,a),shoot=sm(4.2,7,a),melt=sm(l.life,l.life+3.4,a),al=1-melt,h=l.h,y0=l.y0;
 let i=0;const hs=k=>{const v=Math.sin(k*127.1+l.seed*311.7)*43758.5;return v-Math.floor(v)};
 const pt=(c,x,y,col,q)=>{i++;const r=hs(i);if(melt>0){y+=melt*melt*(20+60*r);x+=melt*(r-.5)*40}
  g(c,x,y,col,q*al);if(i%2){const ry=y0+(y0-y)*.8+Math.sin(t*2+y*.05)*2;g(c,x+Math.sin(t*1.6+y*.04)*3,ry,col,q*al*.3)}};
 const NU=9,RW=[-1,-.5,0,.5,1];const n=Math.max(8,h*grow/(CELL*.7)|0),sw=Math.sin(t*1.1+l.seed)*.012*H*grow;let hx=l.x,hy=y0;
 for(let k=0;k<=n;k++){const u=k/n;hx=l.x+l.bend*Math.sin(u*2.8)*.6+sw*u*u;hy=y0-u*h*grow;pt('|',hx,hy,STEM[Math.min(15,4+u*10|0)],.95);pt(u>.5?'!':'|',hx+CELL*.55,hy,STEM[Math.min(15,2+u*8|0)],.7)}
 l.hx=hx;l.hy=hy;l.bl=bl*al;for(let k=0;k<5;k++){const aa=(k-2)*.45;pt('^',hx+Math.sin(aa)*CELL*1.2,hy+CELL*(1.4-Math.abs(k-2)*.3),STEM[11],.9)}
 for(let k=0;k<l.nf;k++){
  const th=(k/(l.nf-1)-.5)*2.5+(l.j[k+40]-1)*.6+Math.sin(t*.8+k+l.seed)*.04,bk=sm(0,1,bl*1.3-k*.09);if(bk<=0)continue;
  const fx=hx+Math.sin(th)*h*.05*bk,fy=hy-Math.cos(th)*h*.05*bk;
  for(let j=0;j<6;j++){
   const ph=(j-2.5)*.46,Lp=h*.31*bk*l.j[k*6+j],sg=ph<0?-1:1;let x=fx,y=fy;
   for(let m=1;m<=NU;m++){const u=m/NU,al2=th+ph*(.5+.9*u)+sg*(1.5+2.5*(l.j[k*6+j]-.85))*u*u*u*bk+Math.sin(t*1.1+j*1.7+k)*.04*u,sp=Lp/NU,dx=Math.sin(al2)*sp,dy=-Math.cos(al2)*sp;x+=dx;y+=dy;
    const w=Math.pow(Math.sin(Math.PI*Math.min(1,u*.92+.04)),.55)*h*.014*(.6+.4*bk),rf=Math.sin(u*17+j*2+k)*h*.0035*bk*u;
    for(const v of RW){const b=.22+.4*u*(1-.25*v*v)+(v==0?.18:0)+v*v*.08+.1*Math.sin(t*3-u*6+j)+.06*((k+j)%3);pt(Math.abs(v)>.9&&u>.8?'~':st(dx,dy),x+Math.cos(al2)*(v*w+rf),y+Math.sin(al2)*(v*w+rf),RED[cl(b)*15|0],.97)}}}
  if(shoot>0)for(let j=0;j<0;j++){
   const ps=(j-(l.hero?4:3))*.15,Lf=h*.56*shoot*bk*l.j[k*6+j%6];let px=fx,py=fy;
   for(let m=1;m<=12;m++){const u=m/12,al2=th+ps*(1-u*.4),nx=fx+Math.sin(al2)*Lf*u+Math.sin(t*1.9+j+k)*u*u*6,ny=fy-Math.cos(al2)*Lf*u-Lf*.3*u*u;
    pt(m==12?'*':st(nx-px,ny-py),nx,ny,m==12?GOLD[11+Math.sin(t*3+j)*2|0]:RED[5+(u*7|0)],m==12?1:.8);if(m==12){pt('@',nx,ny,GOLD[14],1);pt('o',nx+CELL*.6,ny-CELL*.4,GOLD[9],.8)}px=nx;py=ny}
   if(shoot>.9&&melt==0&&Math.random()<.0025)SP.push({x:px,y:py,vx:R(-30,30),vy:R(-60,-10),l:1})}}}

function water(t){
 const sx=CELL*1.1,sy=CELL*1.25,mx=W*.78;
 for(let y=WL+sy*.5;y<H;y+=sy)for(let x=sx*.5;x<W;x+=sx){
  const nr=(y-WL)/(H-WL),b=.1+.1*Math.sin(x*.03+t*1.3+y*.05)+.5*Math.exp(-Math.pow((x-mx)/(W*.035),2))*(.5+.5*Math.sin(y*.12+t*2))*(1-nr*.4);
  if(b>.12)g(b>.5?'=':b>.3?'~':'-',x+Math.sin(t+y*.1)*2,y,WAT[cl(b*1.3)*15|0],.75)}}

function fillBlade(E,F,al,col){if(al<.05||E.length<2)return;X.globalAlpha=GA*al*.5;X.fillStyle=col;X.beginPath();X.moveTo(E[0][0],E[0][1]);for(const p of E)X.lineTo(p[0],p[1]);for(let i=F.length-1;i>=0;i--)X.lineTo(F[i][0],F[i][1]);X.closePath();X.fill()}
function warmUp(){if(!WJ){WJ=[];const ch='.:-=+*o%#@|/\\~^!,&8';for(const p of[RED,GOLD,STEM,WAT,LEAF,YEL,ORG])for(const s of p)for(const c of ch)WJ.push([c,s])}
 for(let n=0;n<70&&WJ.length;n++){const[c,s]=WJ.pop();let m=SPR.get(s);if(!m)SPR.set(s,m={});if(!m[c])m[c]=mkSp(c,s)}}
function water2(t){
 const mx=W*.78,hw=H-WL;X.globalAlpha=GA;
 let gr=X.createLinearGradient(0,WL,0,H);gr.addColorStop(0,'#2a0f2c');gr.addColorStop(.2,'#160b30');gr.addColorStop(1,'#04030c');X.fillStyle=gr;X.fillRect(0,WL,W,hw);
 const hg=X.createLinearGradient(0,WL,0,WL+hw*.2);hg.addColorStop(0,'rgba(255,100,130,.28)');hg.addColorStop(1,'rgba(255,100,130,0)');X.fillStyle=hg;X.fillRect(0,WL,W,hw*.2);
 X.save();X.translate(mx,WL);X.scale(1,.28);let rg=X.createRadialGradient(0,0,0,0,0,W*.26);rg.addColorStop(0,'rgba(225,205,255,.14)');rg.addColorStop(1,'rgba(225,205,255,0)');X.fillStyle=rg;X.beginPath();X.arc(0,0,W*.26,0,6.283);X.fill();X.restore();
 const l0=L[0];if(l0&&l0.bl>0){X.save();X.translate(l0.x,l0.y0);X.scale(1,.3);rg=X.createRadialGradient(0,0,0,0,0,H*.4);rg.addColorStop(0,'rgba(255,40,70,'+(.3*l0.bl*GA)+')');rg.addColorStop(1,'rgba(255,40,70,0)');X.fillStyle=rg;X.beginPath();X.arc(0,0,H*.4,0,6.283);X.fill();X.restore()}
 X.globalAlpha=GA;
 for(let k=0;k<26;k++){const y=WL+3+Math.pow(k/26,1.7)*hw*.9,wd=(16+k*5)*(.65+.35*Math.sin(k*2.1+t*1.4)),xo=Math.sin(t*1.3+k*1.7)*(5+k*1.1);X.fillStyle='rgba(255,238,215,'+(.42*(1-k/30))+')';X.fillRect(mx+xo-wd/2,y,wd*.55,1.5+k*.1);X.fillRect(mx+xo+wd*.12,y,wd*.4,1.5+k*.1)}
 X.lineCap='round';const nL=LOW?9:16;
 for(let k=1;k<=nL;k++){const u=k/nL,y=WL+hw*u*u*.97+6,am=1+u*5,fq=.02/(.3+u),ph=t*(.6+u*.8)*(k%2?1:-1)+k*3;
  X.strokeStyle='rgba(190,170,255,'+(.05+.14*u)+')';X.lineWidth=.6+u*1.5;X.setLineDash([30+u*70,40+u*90]);X.lineDashOffset=-t*(14+u*30)*(k%2?1:-1);
  X.beginPath();for(let x=0;x<=W;x+=20){const yy=y+Math.sin(x*fq+ph)*am+Math.sin(x*fq*2.3+ph*1.3)*am*.4;x?X.lineTo(x,yy):X.moveTo(x,yy)}X.stroke()}
 X.setLineDash([]);
 for(let k=0;k<60;k++){const s=STARS[k],ry=WL+(WL-s.y*H)*.55;if(ry>H*.9)continue;X.fillStyle='rgba(235,215,240,'+(.15+.3*Math.max(0,Math.sin(t*s.m+s.p)))+')';X.fillRect(s.x*W+Math.sin(t*2+s.p)*3,ry,1.6,1)}
 for(const w of WS){const y=WL+w.u*w.u*hw*.95+8;g(w.u>.5?'~':'-',w.x*W+Math.sin(t*.8+w.p)*6,y,WAT[9+(w.p|0)%4],.12+.3*Math.max(0,Math.sin(t*1.5+w.p*3)))}
}
function moon(t){const mx=W*.78,my=H*.17,rm=Math.min(W,H)*.09,s=CELL*.9;
 for(let dy=-rm;dy<=rm;dy+=s)for(let dx=-rm;dx<=rm;dx+=s){const d=Math.hypot(dx,dy);if(d>rm||Math.hypot(dx-rm*.5,dy+rm*.12)<rm*.86)continue;const b=.55+.35*Math.sin(dx*.07)*Math.cos(dy*.06);g(b>.7?'@':b>.5?'o':':',mx+dx,my+dy,'rgb(240,225,200)',.85-d/rm*.3)}}

function bgfx(t){
 const gr=X.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#050309');gr.addColorStop(WL/H,'#1a0614');gr.addColorStop(1,'#07040f');
 X.globalAlpha=1;X.fillStyle=gr;X.fillRect(0,0,W,H);
 if(mode==1&&L[0]&&L[0].bl>0){const l=L[0],rg=X.createRadialGradient(l.hx,l.hy,0,l.hx,l.hy,H*.5);rg.addColorStop(0,'rgba(255,40,70,'+(.2*l.bl)+')');rg.addColorStop(1,'rgba(255,40,70,0)');X.fillStyle=rg;X.fillRect(0,0,W,H)}
 for(const s of STARS)g(s.m>1.4?'+':'.',s.x*W,s.y*H,'rgb(235,215,240)',.2+.45*(.5+.5*Math.sin(t*s.m+s.p)))}

const KW=[.5,.8,1,.98,.88,.74,.6,.5,.4,.32,.26,.22,.2,.2,.22,.26];
function koiUpd(t,dt){for(const k of koi){
  let tg=k.tg&&t-k.tg.t<5?k.tg:null;if(tg&&Math.hypot(tg.x-k.x,(tg.y-k.y)/.45)<25)tg=k.tg=null;
  let ta=tg?Math.atan2((tg.y-k.y)/.45,tg.x-k.x):k.a+Math.sin(t*.45+k.p)*.7;
  if(k.x<W*.08||k.x>W*.92||k.y<WL+(H-WL)*.12||k.y>H*.93)ta=Math.atan2((WL+(H-WL)*.55-k.y)/.45,W/2-k.x);
  let d=ta-k.a;d=Math.atan2(Math.sin(d),Math.cos(d));k.a+=cl(d,-1,1)*dt*1.4;
  const sp=(tg?60:34)*(.6+(k.y-WL)/(H-WL)*.8);k.x+=Math.cos(k.a)*sp*dt;k.y+=Math.sin(k.a)*sp*dt*.45}}
function koiDraw(t){
 for(const k of koi){
  const nr=(k.y-WL)/(H-WL),sz=CELL*(.6+nr*.8),n=16,ux=Math.cos(k.a),uy=Math.sin(k.a)*.45,lx=-Math.sin(k.a),ly=Math.cos(k.a)*.45;let ex=k.x,ey=k.y,fx=k.x,fy=k.y,fw=0;
  for(let i=0;i<n;i++){
   const u=i/n,wig=Math.sin(t*4.5-u*5+k.p)*sz*(.15+1.6*u*u),w=KW[i]*sz*.75,cx=k.x-ux*i*sz*.9+lx*wig,cy=k.y-uy*i*sz*.9+ly*wig;ex=cx;ey=cy;if(i==3){fx=cx;fy=cy;fw=w}
   for(const v of[-1,-.5,0,.5,1]){const sp=Math.sin(i*.85+k.p*3+v*1.4)>.25;let col;
    if(k.kind==0)col=GOLD[7+(v==0?3:0)+(sp?1:0)+(i<3?2:0)];
    else if(k.kind==1)col=sp?RED[12]:'rgb(246,240,232)';
    else col=i<3?'rgb(40,36,40)':(Math.sin(i*.7+v*2+k.p)>.6?'rgb(255,120,30)':'rgb(244,240,235)');
    g(i<2?'@':i<5?'#':i<11?'%':'=',cx+lx*v*w,cy+ly*v*w,col,.85)}}
  const fc=k.kind==1?'rgb(255,200,190)':'rgb(255,190,110)';
  for(const sd of[-1,1])for(let f=1;f<=3;f++)g(sd<0?'/':'\\',fx+lx*sd*(fw+f*sz*.5)-ux*f*sz*.5,fy+ly*sd*(fw+f*sz*.5)-uy*f*sz*.5,fc,.6);
  for(let f=1;f<=4;f++)for(const sd of[-1,0,1])g(sd?(sd<0?'/':'\\'):'-',ex-ux*f*sz*.8+lx*sd*f*sz*.6,ey-uy*f*sz*.8+ly*sd*f*sz*.6,fc,.75-f*.12)}}
function beesUpd(t,dt){
 for(const b of bees){
  let tx,ty;const act=t-ptr.t<3;
  if(b.f&&act){tx=ptr.x+Math.cos(t*3+b.p)*26;ty=ptr.y+Math.sin(t*4+b.p)*18}
  else{const ok=L.filter(l=>l.bl>.3);
   if(ok.length){const l=ok[(b.i+Math.floor(t/6+b.p))%ok.length],r=l.h*.16;tx=l.hx+Math.cos(t*1.3+b.p)*r;ty=l.hy+Math.sin(t*2.1+b.p)*r*.6-6}
   else{tx=W/2+Math.cos(t*.5+b.p)*W*.3;ty=H*.3+Math.sin(t*.7+b.p)*H*.1}}
  b.vx+=((tx-b.x)*3-b.vx*1.8+Math.sin(t*5+b.p)*40)*dt;b.vy+=((ty-b.y)*3-b.vy*1.8+Math.cos(t*6+b.p)*40)*dt;
  const sp=Math.hypot(b.vx,b.vy);if(sp>260){b.vx*=260/sp;b.vy*=260/sp}
  b.x+=b.vx*dt;b.y+=b.vy*dt;if(Math.random()<.5){b.tr.push([b.x,b.y]);if(b.tr.length>26)b.tr.shift()}}}
const gb=(c,x,y,s,a)=>{a*=GA;if(a<.03)return;X.globalAlpha=a>1?1:a;X.fillStyle=s;X.fillText(c,x,y)};
function beesDraw(t){
 const u=CELL*.75,big='bold '+(CELL*2.2|0)+'px "Courier New",monospace',small='bold '+(CELL+1)+'px "Courier New",monospace';
 for(const b of bees){
  b.tr.forEach((p,i)=>gb(i%3?'.':'*',p[0],p[1],GOLD[12],i/b.tr.length*.8));
  const rg=X.createRadialGradient(b.x,b.y,0,b.x,b.y,u*4);rg.addColorStop(0,'rgba(255,205,70,.6)');rg.addColorStop(1,'rgba(255,205,70,0)');
  X.globalAlpha=GA;X.fillStyle=rg;X.fillRect(b.x-u*4,b.y-u*4,u*8,u*8);
  const an=Math.atan2(b.vy,b.vx),ux=Math.cos(an),uy=Math.sin(an),fl=Math.sin(t*70+b.p)>0;
  X.font=big;
  const seg=[['o',1.5,'rgb(90,45,8)'],['@',0,GOLD[15]],['#',-1.3,GOLD[13]],['=',-2.3,'rgb(70,34,6)'],['#',-3.2,GOLD[12]]];
  for(const[c,o,col]of seg){gb(c,b.x+ux*o*u,b.y+uy*o*u,col,1);if(b.y<WL)gb(c,b.x+ux*o*u,2*WL-b.y-uy*o*u,col,.25)}
  for(const sd of[-1,1]){const wx=b.x-uy*sd*1.6*u,wy=b.y+ux*sd*1.6*u-u*.9;gb(fl?(sd<0?'\\':'/'):'-',wx,wy,'rgb(235,245,255)',.95);if(fl)gb(',',wx-uy*sd*u,wy+ux*sd*u-u*.6,'rgb(200,225,255)',.6)}
  X.font=small}
}
function beesDrawOld(t){
 for(const b of bees){
  b.tr.forEach((p,i)=>g('.',p[0],p[1],GOLD[10],i/b.tr.length*.5));
  const an=Math.atan2(b.vy,b.vx),ux=Math.cos(an),uy=Math.sin(an),fl=Math.sin(t*70+b.p)>0,s=CELL*.6;
  const seg=[['o',5,GOLD[6]],['@',0,GOLD[13]],['#',-5,GOLD[9]],['=',-9,'rgb(120,70,14)']];
  for(const[c,o,col]of seg){g(c,b.x+ux*o,b.y+uy*o,col,1);if(b.y<WL)g(c,b.x+ux*o,2*WL-b.y-uy*o,col,.2)}
  for(const sd of[-1,1])g(fl?(sd<0?'\\':'/'):'-',b.x-uy*sd*6,b.y+ux*sd*6-5,'rgb(225,238,255)',.85)}}

function loop(ms){
 const t=ms/1000,raw=t-last,dt=Math.min(.05,raw);last=t;T+=dt;acc+=raw;
 if(++fr==40){const f=40/acc;LOW=f<30?true:f>52?false:LOW;fr=acc=0}
 GA=1;warmUp();bgfx(T);
 if(mode==0||T-t1<2.4){
  const k=mode?T-t1:0;
  for(const p of P){const e=eo((T-p.d)/2.4);if(e<=0)continue;
   let x=p.tx,y=p.ty,ch=p.ch,col,a;
   if(e<1){x=p.sx+(p.tx-p.sx)*e+Math.sin(T*3+p.sp*5)*60*(1-e);y=p.sy+(p.ty-p.sy)*e+Math.cos(T*3+p.sp*5)*60*(1-e);ch='*+o.:#@%'[(T*20+p.r*9|0)%8];a=.9;col=GOLD[12]}
   else{const w=.5+.5*Math.sin(T*2.4-p.tx/W*8-p.ty*.01);col=p.c?RED[12+w*3|0]:GOLD[9+w*6|0];a=.8+.2*w;if(Math.random()<.004)ch=p.ch='#@%8&'[Math.random()*5|0]}
   if(mode){x+=p.dx*k*k*90;y-=k*k*(40+120*p.r);a*=1-k/2.4}
   g(ch,x,y,col,a)}
  if(mode==0&&T>4.5)btn.classList.add('show')}
 if(mode==1){
  const sc=sm(0,2.5,T-t1);GA=sc;
  moon(T);water2(T);
  for(let i=RP.length-1;i>=0;i--){const r=RP[i],age=T-r.t;if(age>3){RP.splice(i,1);continue}
   for(let q=0;q<3;q++){const ag=age-q*.22;if(ag<=0)continue;X.globalAlpha=GA*Math.max(0,1-age/3)*(.6-q*.17);X.strokeStyle='rgb(200,185,255)';X.lineWidth=1.4-q*.3;X.beginPath();X.ellipse(r.x,r.y,ag*90,ag*90*.3,0,0,6.283);X.stroke()}}
  koiUpd(T,dt);koiDraw(T);[...L].sort((p,q)=>p.y0-q.y0).forEach(l=>drawL(l,T));
  for(let i=SP.length-1;i>=0;i--){const s=SP[i];s.l-=dt*.6;if(s.l<=0){SP.splice(i,1);continue}s.x+=s.vx*dt;s.y+=s.vy*dt;s.vy+=40*dt;g(s.l>.5?'*':'+',s.x,s.y,GOLD[13],s.l)}
  for(const f of FLY)g(Math.sin(T*2+f.p)>.3?'o':'.',W*(f.a+.12*Math.sin(T*f.m+f.p)),H*f.y*.8+Math.sin(T*.7+f.p)*18,GOLD[11],.3+.5*Math.sin(T*2+f.p)**2);
  if(L[0]&&Math.floor(T*.3)!=Math.floor((T-dt)*.3))RP.push({x:L[0].x,y:L[0].y0,t:T});beesUpd(T,dt);beesDraw(T);
  const e=T-t1;if(e>5&&hint.style.opacity!='0.8')hint.style.opacity=.8;
  if(e>7){const n=Math.min(16,(e-7)*6|0);if(n!=typed){typed=n;msg.textContent='FOR MY KUNJIPENN'.slice(0,n)+(n<16?'_':'')}}}
 requestAnimationFrame(loop)}

btn.onclick=()=>{mode=1;t1=T;btn.classList.remove('show');btn.style.pointerEvents='none';
 const hero=mkL(W/2,WL+(H-WL)*.42,T+.3,true);L=[hero];[[.18,.15],[.82,.2],[.34,.05],[.68,.07]].forEach((p,i)=>L.push(mkL(W*p[0],WL+(H-WL)*p[1],T+2.2+i*1.2,false)));
 []
 bees=Array.from({length:4},(_,i)=>({i,x:R(0,W),y:-20,vx:0,vy:0,p:R(0,9),tr:[],f:i<2}));koi=[{x:W*.3,y:WL+(H-WL)*.5,a:0,p:1,kind:0},{x:W*.7,y:WL+(H-WL)*.72,a:3,p:3,kind:1},{x:W*.5,y:WL+(H-WL)*.3,a:1.5,p:5,kind:2}]};
C.addEventListener('pointermove',e=>{ptr.x=e.clientX;ptr.y=e.clientY;ptr.t=T});
C.addEventListener('pointerdown',e=>{ptr.x=e.clientX;ptr.y=e.clientY;ptr.t=T;if(mode!=1)return;
 RP.push({x:e.clientX,y:e.clientY,t:T});
 if(e.clientY>WL){let m=null,d0=1e9;for(const k of koi){const d=Math.hypot(k.x-e.clientX,k.y-e.clientY);if(d<d0){d0=d;m=k}}if(m)m.tg={x:e.clientX,y:e.clientY,t:T}}
 if(e.clientY>WL+8&&e.clientY<H*.94){if(L.length>=5)L.splice(1,1);L.push(mkL(e.clientX,e.clientY,T,false))}});
addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(rs,200)});rs();requestAnimationFrame(t=>{last=t/1000;loop(t)});
</script></body></html>