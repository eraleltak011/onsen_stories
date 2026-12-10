// A retro (80s/90s cel animation) hero for 裏世界, drawn live: hard-edged two-tone shading, ink
// outlines, about four heads tall, angular hair locks with a zigzag shine, tall eyes with a heavy
// upper lash and one highlight, hatched blush. Poses come from chibi.js (joint angles) and time is
// stepped "on twos" (12 fps) like hand-drawn animation.
// Units are screen px at scale 1; origin between the feet; the hero faces +x.
import {heroPose} from './chibi.js';

export const CEL_STEP_MS=83;
const INK='#2b1a19';
const C={
 skin:'#f7d4b5',skinSh:'#dc9d88',
 hair:'#5b3427',hairSh:'#3b2019',hairHi:'#93604a',
 eye:'#3a211b',iris:'#8a4a32',white:'#fffaf0',
 jacket:'#e0a14a',jacketSh:'#ad6d2c',shirt:'#f3eada',shirtSh:'#cfc2ab',stripe:'#9a6a5a',
 pants:'#6c7549',pantsSh:'#4a5232',shoe:'#efe7d6',shoeSh:'#b6a993',sole:'#8a7a66',
 navy:'#2f3c6c',navySh:'#1d2548',navyHi:'#5d6ea6',wood:'#7c4d2c',tip:'#e8d8b4',mouth:'#8c3a34'
};
const rad=d=>d*Math.PI/180;

function path(ctx,pts,closed=true){
 // smooth curve through points (Catmull-Rom as Bezier); a point [x,y,1] makes a sharp corner
 const n=pts.length;ctx.beginPath();
 for(let i=0;i<(closed?n:n-1);i++){
  const p0=pts[(i-1+n)%n],p1=pts[i],p2=pts[(i+1)%n],p3=pts[(i+2)%n];
  if(i===0)ctx.moveTo(p1[0],p1[1]);
  const t1=p1[2]?0:1/6,t2=p2[2]?0:1/6;
  ctx.bezierCurveTo(p1[0]+(p2[0]-p0[0])*t1,p1[1]+(p2[1]-p0[1])*t1,p2[0]-(p3[0]-p1[0])*t2,p2[1]-(p3[1]-p1[1])*t2,p2[0],p2[1]);
 }
 if(closed)ctx.closePath();
}
function ink(ctx,w=2.2){ctx.strokeStyle=INK;ctx.lineWidth=w;ctx.lineJoin='round';ctx.lineCap='round';ctx.stroke();}
// fill a shape, then lay a hard shadow (another path) inside it, then outline
function cel(ctx,shape,fill,shadow,shade){
 shape();ctx.fillStyle=fill;ctx.fill();
 if(shadow){ctx.save();shape();ctx.clip();shadow();ctx.fillStyle=shade;ctx.fill();ctx.restore();}
 shape();ink(ctx);
}

// ---------------------------------------------------------------- limbs
function limb(ctx,x,y,a1,a2,l1,l2,w1,w2,col,sh){
 // one continuous shape through shoulder/hip, elbow/knee and the end, so no seam shows at the joint
 const d1=rad(a1),kx=x+Math.sin(d1)*l1,ky=y+Math.cos(d1)*l1,d2=rad(a1+a2),ex=kx+Math.sin(d2)*l2,ey=ky+Math.cos(d2)*l2;
 const n1=[-Math.cos(d1),Math.sin(d1)],n2=[-Math.cos(d2),Math.sin(d2)];
 let nk=[n1[0]+n2[0],n1[1]+n2[1]];const nl=Math.hypot(...nk)||1;nk=[nk[0]/nl,nk[1]/nl];
 const wk=(w1+w2)/2/Math.max(.6,nk[0]*n1[0]+nk[1]*n1[1]);
 const side=(sg,f=1)=>[[x+sg*n1[0]*w1/2*f,y+sg*n1[1]*w1/2*f],[kx+sg*nk[0]*wk/2*f,ky+sg*nk[1]*wk/2*f],[ex+sg*n2[0]*w2/2*f,ey+sg*n2[1]*w2/2*f]];
 const L=side(1),R=side(-1);
 const shape=()=>{
  ctx.beginPath();ctx.moveTo(...L[0]);ctx.lineTo(...L[1]);ctx.lineTo(...L[2]);
  ctx.arc(ex,ey,w2/2,Math.atan2(n2[1],n2[0]),Math.atan2(-n2[1],-n2[0]),Math.sin(d2)*0>1);
  ctx.lineTo(...R[1]);ctx.lineTo(...R[0]);
  ctx.arc(x,y,w1/2,Math.atan2(-n1[1],-n1[0]),Math.atan2(n1[1],n1[0]));
  ctx.closePath();
 };
 // hard shadow along the back edge (the side whose normal points to -x)
 const sg=n1[0]<0?1:-1,B=side(sg),M=side(sg,.1);
 cel(ctx,shape,col,()=>{ctx.beginPath();ctx.moveTo(...B[0]);ctx.lineTo(...B[1]);ctx.lineTo(...B[2]);ctx.lineTo(...M[2]);ctx.lineTo(...M[1]);ctx.lineTo(...M[0]);ctx.closePath();},sh);
 return {x:ex,y:ey,a:a1+a2};
}
function shoe(ctx,p,ang){
 ctx.save();ctx.translate(p.x,p.y);ctx.rotate(-rad(ang)*.4);
 const shape=()=>path(ctx,[[-7,-6],[5,-8],[14,-4],[16,2,1],[-8,2,1]]);
 cel(ctx,shape,C.shoe,()=>{ctx.beginPath();ctx.rect(-9,-1,26,4);},C.shoeSh);
 ctx.beginPath();ctx.moveTo(-8,2);ctx.lineTo(16,2);ink(ctx,2.6);
 ctx.beginPath();ctx.moveTo(2,-7);ctx.lineTo(8,-4);ink(ctx,1.2);
 ctx.restore();
}
function hand(ctx,p,dir){
 ctx.save();ctx.translate(p.x,p.y);ctx.rotate(-rad(dir));
 const shape=()=>path(ctx,[[-4,-3],[4,-3],[5,4],[0,7],[-4.5,4]]);
 cel(ctx,shape,C.skin,()=>{ctx.beginPath();ctx.rect(-6,-3,4,11);},C.skinSh);
 ctx.restore();
}
function umbrella(ctx,p,dir,open){
 ctx.save();ctx.translate(p.x,p.y);ctx.rotate(-rad(dir));
 if(open){
  ctx.beginPath();ctx.moveTo(0,-10);ctx.lineTo(0,30);ink(ctx,4.4);ctx.strokeStyle=C.wood;ctx.lineWidth=2.4;ctx.stroke();
  const shape=()=>path(ctx,[[0,22,1],[-40,50,1],[-20,46],[0,45],[20,46],[40,50,1]]);
  cel(ctx,shape,C.navy,()=>{ctx.beginPath();ctx.moveTo(0,22);ctx.lineTo(-40,50);ctx.lineTo(-14,48);ctx.closePath();},C.navySh);
  ctx.strokeStyle=C.navyHi;ctx.lineWidth=1.2;for(const x of [-26,-12,12,26]){ctx.beginPath();ctx.moveTo(0,24);ctx.lineTo(x,47);ctx.stroke();}
 }else{
  ctx.beginPath();ctx.moveTo(0,-12);ctx.quadraticCurveTo(-7,-14,-7,-8);ink(ctx,4.4);ctx.strokeStyle=C.wood;ctx.lineWidth=2.4;ctx.stroke();
  ctx.beginPath();ctx.moveTo(0,-12);ctx.lineTo(0,4);ink(ctx,4.4);ctx.strokeStyle=C.wood;ctx.lineWidth=2.4;ctx.stroke();
  const shape=()=>path(ctx,[[0,2,1],[5,12],[4,46],[0,64,1],[-4,46],[-5,12]]);
  cel(ctx,shape,C.navy,()=>{ctx.beginPath();ctx.rect(-6,0,5,66);},C.navySh);
  ctx.strokeStyle=C.navyHi;ctx.lineWidth=1.3;ctx.beginPath();ctx.moveTo(2,14);ctx.lineTo(2,40);ctx.stroke();
  ctx.beginPath();ctx.moveTo(-5,30);ctx.lineTo(5,30);ink(ctx,1.4);
  ctx.beginPath();ctx.moveTo(0,64);ctx.lineTo(0,70);ink(ctx,3.4);ctx.strokeStyle=C.tip;ctx.lineWidth=1.6;ctx.stroke();
 }
 ctx.restore();
}

// ---------------------------------------------------------------- head (centre about (6,-134))
function backHair(ctx,sw){
 const shape=()=>path(ctx,[[-4,-156],[16,-154],[26,-142],[27,-126],[26,-110],[22,-104,1],[16,-110],[10,-108,1],[-2,-110],[-12,-104+sw*.2,1],[-16+sw*.5,-110],[-22+sw,-104,1],[-22,-120],[-20,-142]]);
 cel(ctx,shape,C.hair,()=>{ctx.beginPath();ctx.rect(-30,-124,70,30);},C.hairSh);
}
function face(ctx,p){
 const shape=()=>path(ctx,[[-12,-140],[6,-150],[22,-144],[26,-132],[24,-123],[18,-114],[13,-110,1],[6,-112],[-4,-118],[-11,-126]]);
 cel(ctx,shape,C.skin,()=>{path(ctx,[[-16,-150],[30,-150],[30,-138],[10,-136],[-2,-134],[-6,-120],[-2,-110],[-16,-110]]);},C.skinSh);
 // ear
 const ear=()=>path(ctx,[[-11,-131],[-6,-132],[-5,-124],[-9,-121]]);
 cel(ctx,ear,C.skin,()=>{ctx.beginPath();ctx.rect(-12,-132,4,12);},C.skinSh);
 // hatched blush
 ctx.strokeStyle='#d9705e';ctx.lineWidth=1.2;
 for(const cx of [1,19])for(let i=0;i<3;i++){ctx.beginPath();ctx.moveTo(cx+i*2.6-2,-119);ctx.lineTo(cx+i*2.6,-122.5);ctx.stroke();}
 // nose and mouth
 ctx.beginPath();ctx.moveTo(23.5,-126);ctx.lineTo(24.5,-122.5);ctx.lineTo(22.5,-122);ink(ctx,1.3);
 const f=p.face;
 if(f==='shout'){const m=()=>path(ctx,[[13,-118],[19,-118.5],[18,-113],[14.5,-112.5]]);cel(ctx,m,C.mouth,null);ctx.fillStyle=C.white;ctx.fillRect(13.5,-118,5,1.4);}
 else if(f==='hurt'||f==='dizzy'){ctx.beginPath();ctx.moveTo(12,-115);ctx.lineTo(15,-117);ctx.lineTo(18,-115);ink(ctx,1.5);}
 else if(f==='focus'){ctx.beginPath();ctx.moveTo(13,-116.5);ctx.lineTo(18.5,-117);ink(ctx,1.6);}
 else{ctx.beginPath();ctx.moveTo(13,-117);ctx.quadraticCurveTo(16,-115,18.5,-117.5);ink(ctx,1.5);}
}
function eyes(ctx,p){
 const f=p.face,E=[[5,-129,1],[18.5,-129,.72]];
 if(f==='hurt'||p.blink||f==='squint'){
  for(const [x,y,s] of E){ctx.beginPath();if(f==='hurt'){ctx.moveTo(x-4*s,y-3);ctx.lineTo(x+3*s,y);ctx.lineTo(x-4*s,y+2);}else{ctx.moveTo(x-4.5*s,y+1);ctx.quadraticCurveTo(x,y+3,x+4.5*s,y);}ink(ctx,2.2);}
  if(f==='hurt'){ // sweat drop
   const d=()=>path(ctx,[[-15,-146,1],[-12,-138],[-15,-135],[-18,-138]]);cel(ctx,d,'#cfe6f4',null);
  }
  return;
 }
 if(f==='dizzy'){for(const [x,y,s] of E){ctx.beginPath();for(let a=0;a<11;a+=.35)ctx.lineTo(x+Math.cos(a)*a*.45*s,y+Math.sin(a)*a*.45);ink(ctx,1.3);}return;}
 const narrow=f==='focus'||f==='shout';
 for(const [x,y,s] of E){
  const w=4.6*s,h=narrow?5.6:7.4,top=y-h*.55;
  // white of the eye, iris with a hard lower crescent, one highlight
  ctx.fillStyle=C.white;ctx.beginPath();ctx.ellipse(x,y,w+.6,h*.62,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle=C.eye;ctx.beginPath();ctx.ellipse(x+.6*s,y+.4,w*.78,h*.6,0,0,Math.PI*2);ctx.fill();
  ctx.save();ctx.beginPath();ctx.ellipse(x+.6*s,y+.4,w*.78,h*.6,0,0,Math.PI*2);ctx.clip();
  ctx.fillStyle=C.iris;ctx.beginPath();ctx.ellipse(x+.6*s,y+h*.45,w,h*.35,0,0,Math.PI*2);ctx.fill();ctx.restore();
  ctx.fillStyle=C.white;ctx.beginPath();ctx.ellipse(x-w*.25,y-h*.22,w*.3,h*.17,-.3,0,Math.PI*2);ctx.fill();
  // heavy upper lash with an outer flick, light lower lash
  ctx.beginPath();ctx.moveTo(x-w-.8,top+1.6);ctx.quadraticCurveTo(x,top-1.6,x+w+1.4,top+.6);ctx.lineTo(x+w+2.6*s,top-1);ink(ctx,narrow?3:2.6);
  ctx.beginPath();ctx.moveTo(x-w*.4,y+h*.62);ctx.lineTo(x+w*.6,y+h*.58);ink(ctx,1);
  // brow
  ctx.beginPath();
  if(narrow){ctx.moveTo(x-w,top-5.5);ctx.lineTo(x+w+1,top-3);}else{ctx.moveTo(x-w,top-5);ctx.quadraticCurveTo(x,top-7,x+w+1,top-5.5);}
  ink(ctx,1.6);
 }
}
function frontHair(ctx,sw){
 // crown cap down to an angular fringe of locks; a long lock down the far cheek
 const shape=()=>path(ctx,[[-17,-138],[-14,-152],[0,-161],[16,-159],[27,-148],[29,-132],[27,-118,1],[24,-128],[22,-135],[18,-131,1],[15,-139],[10,-133,1],[6,-141],[1,-135,1],[-3,-142],[-7,-136,1],[-11,-142],[-14,-132,1]]);
 cel(ctx,shape,C.hair,()=>{path(ctx,[[-20,-146],[30,-146],[30,-120],[-20,-120]]);},C.hairSh);
 // zigzag shine across the crown
 ctx.fillStyle=C.hairHi;
 path(ctx,[[-8,-154,1],[-2,-156,1],[0,-152,1],[5,-157,1],[8,-153,1],[13,-157,1],[17,-152,1],[13,-150,1],[9,-152,1],[5,-149,1],[1,-152,1],[-3,-149,1],[-7,-151,1]]);ctx.fill();
 // near-side lock over the ear, swinging
 const lock=()=>path(ctx,[[-15,-142],[-8,-138],[-9,-124],[-13+sw*.6,-108,1],[-18,-122]]);
 cel(ctx,lock,C.hair,()=>{ctx.beginPath();ctx.rect(-20,-128,20,24);},C.hairSh);
 // ahoge-free crown line detail
 ctx.beginPath();ctx.moveTo(2,-158);ctx.quadraticCurveTo(-4,-148,-6,-140);ink(ctx,1.1);
}
function head(ctx,p){
 const sw=p.hairSwing||0;
 backHair(ctx,sw);face(ctx,p);eyes(ctx,p);frontHair(ctx,sw);
}

// ---------------------------------------------------------------- body
function torso(ctx){
 const shape=()=>path(ctx,[[-11,-112],[11,-112],[16,-100],[16,-80],[19,-70,1],[-17,-70,1],[-15,-82],[-15,-102]]);
 cel(ctx,shape,C.jacket,()=>{path(ctx,[[-20,-115],[-3,-112],[-5,-90],[-2,-72],[-20,-68]]);},C.jacketSh);
 // the striped shirt in the open front
 const shirt=()=>path(ctx,[[8,-111],[14,-109],[16,-96],[15,-78,1],[10,-78,1],[9,-96]]);
 ctx.save();shirt();ctx.fillStyle=C.shirt;ctx.fill();ctx.clip();ctx.fillStyle=C.stripe;for(let y=-108;y<-78;y+=4.4)ctx.fillRect(6,y,14,1.6);ctx.restore();
 shirt();ink(ctx,1.6);
 // lapel and fold lines, pocket, buttons
 ctx.beginPath();ctx.moveTo(8,-111);ctx.lineTo(4,-100);ctx.lineTo(9,-96);ink(ctx,1.5);
 ctx.beginPath();ctx.moveTo(-9,-84);ctx.lineTo(1,-84);ink(ctx,1.3);
 ctx.beginPath();ctx.moveTo(-12,-96);ctx.quadraticCurveTo(-6,-92,-4,-98);ink(ctx,1.1);
 ctx.fillStyle=INK;for(const y of [-100,-90,-80]){ctx.beginPath();ctx.arc(7.4,y,1.3,0,Math.PI*2);ctx.fill();}
 // neck
 const neck=()=>path(ctx,[[2,-116],[9,-116],[9,-110],[2,-110]]);cel(ctx,neck,C.skin,()=>{ctx.beginPath();ctx.rect(0,-117,10,4);},C.skinSh);
}

// ---------------------------------------------------------------- whole figure
export function celHeroPose(h,t,combo){
 const step=v=>Math.floor(v/CEL_STEP_MS)*CEL_STEP_MS;
 return heroPose({...h,timer:step(h.timer),walk:step(h.walk)},step(t),combo);
}
export function drawCelHero(ctx,p,{x,y,face=1,k=1,alpha=1,flash=false}={}){
 ctx.save();ctx.globalAlpha*=alpha;
 ctx.translate(x,y);ctx.scale(face*k,k);ctx.translate(p.x,p.y);
 const pivot=p.rot>0?-76:0;
 ctx.translate(0,pivot);ctx.rotate(rad(p.rot));ctx.translate(0,-pivot);
 ctx.scale(1/Math.sqrt(p.squash),p.squash);
 if(flash)ctx.filter='brightness(1.6) contrast(.8)';
 const hip={x:0,y:-72},lean=rad(p.lean);
 const at=(px,py)=>{const dx=px-hip.x,dy=py-hip.y;return {x:hip.x+dx*Math.cos(lean)-dy*Math.sin(lean),y:hip.y+dx*Math.sin(lean)+dy*Math.cos(lean)};};
 const sN=at(-5,-106),sF=at(5,-107);
 const umbDir=p.armN[0]+p.armN[1]+p.umb-p.lean;
 const behind=!p.open&&(umbDir<-20||umbDir>160);
 // far arm and leg
 const hF=limb(ctx,sF.x,sF.y,p.armF[0]-p.lean,p.armF[1],23,21,9,7.5,C.jacketSh,C.jacketSh);hand(ctx,hF,hF.a);
 const fF=limb(ctx,4,-72,p.legF[0],-p.legF[1],32,31,13,10,C.pantsSh,C.pantsSh);shoe(ctx,fF,p.legF[0]-p.legF[1]);
 const d1=rad(p.armN[0]-p.lean),d2=rad(p.armN[0]+p.armN[1]-p.lean);
 const hand0={x:sN.x+Math.sin(d1)*23+Math.sin(d2)*21,y:sN.y+Math.cos(d1)*23+Math.cos(d2)*21};
 if(behind)umbrella(ctx,hand0,umbDir,p.open);
 const fN=limb(ctx,-3,-72,p.legN[0],-p.legN[1],32,31,13.5,10.5,C.pants,C.pantsSh);shoe(ctx,fN,p.legN[0]-p.legN[1]);
 ctx.save();ctx.translate(hip.x,hip.y);ctx.rotate(lean);ctx.translate(-hip.x,-hip.y);
 torso(ctx);
 ctx.save();ctx.translate(6,-113);ctx.rotate(rad(p.head));ctx.translate(-6,113);head(ctx,p);ctx.restore();
 ctx.restore();
 const hN=limb(ctx,sN.x,sN.y,p.armN[0]-p.lean,p.armN[1],23,21,9.6,8,C.jacket,C.jacketSh);
 if(!behind)umbrella(ctx,hN,umbDir,p.open);
 hand(ctx,hN,hN.a);
 ctx.restore();
}
