// A hand-drawn (vector) chibi hero for 裏世界, drawn live every frame instead of from sprites.
// Sticker style: warm dark outline, soft two-tone fills, a big head turned three-quarters to
// the camera so both eyes show, and an expression for each battle state.
// Units are screen px at scale 1; the origin is between the feet, the hero faces +x.

const INK='#3d2722';
const COL={
 skin:'#ffe1c8',skinSh:'#f6c3a5',blush:'rgba(255,120,120,.45)',
 hair:'#6a4130',hairHi:'#8c5a42',hairSh:'#4e2f24',
 eye:'#3a221c',eyeIris:'#6b3a2a',
 jacket:'#eaa93c',jacketSh:'#c98a26',shirt:'#fbf3e2',stripe:'#a9786a',
 pants:'#6f7a4a',pantsSh:'#58613a',shoe:'#fff8ec',shoeSh:'#e2d6c2',
 navy:'#2c3c70',navyHi:'#4a5ea0',wood:'#8a5a35',tip:'#f0e2c0'
};

const rad=d=>d*Math.PI/180;
const lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;

// ---------------------------------------------------------------- poses
// Angles in degrees; for limbs 0 = straight down, + = swung forward (toward +x).
export const REST=Object.freeze({
 x:0,y:0,rot:0,lean:0,head:0,squash:1,
 armN:[8,20],armF:[-6,20],legN:[0,0],legF:[0,0],
 umb:20,open:false,face:'normal',hairSwing:0,flip:0
});
export function mix(a,b,t){
 const out={};
 for(const k in a){
  const va=a[k],vb=b[k]??va;
  if(Array.isArray(va))out[k]=va.map((v,i)=>lerp(v,vb[i],t));
  else if(typeof va==='number')out[k]=lerp(va,vb,t);
  else out[k]=t<.5?va:vb;
 }
 return out;
}
const P=o=>({...REST,...o});

const POSES={
 guard:P({lean:3,armN:[24,36],armF:[-10,40],umb:-14,legN:[6,8],legF:[-6,6]}),
 // umbrella direction (deg from down, + forward) = arm[0] + arm[1] + umb - lean
 a1wind:P({lean:-8,head:-4,armN:[-130,10],armF:[30,40],umb:-30,legN:[12,10],legF:[-14,10],face:'focus',hairSwing:-4}),
 a1hit:P({lean:12,head:4,x:5,armN:[86,6],armF:[-40,30],umb:10,legN:[26,16],legF:[-22,8],face:'shout',hairSwing:6,squash:.97}),
 a1end:P({lean:6,armN:[50,20],armF:[-14,30],umb:0,legN:[16,12],legF:[-12,8],face:'focus'}),
 a2wind:P({lean:12,armN:[-30,20],armF:[20,40],umb:-50,legN:[14,18],legF:[-12,12],face:'focus',squash:.95}),
 a2hit:P({lean:-6,head:-6,y:-4,x:5,armN:[130,10],armF:[-30,30],umb:10,legN:[22,10],legF:[-18,6],face:'shout',hairSwing:-5,squash:1.04}),
 a3wind:P({lean:-8,x:-4,armN:[10,90],armF:[40,70],umb:-2,open:true,legN:[6,28],legF:[-18,26],face:'focus',squash:.94}),
 a3hit:P({lean:16,x:10,armN:[92,8],armF:[-50,20],umb:6,open:true,legN:[36,24],legF:[-34,6],face:'shout',hairSwing:7}),
 hurt:P({lean:-18,head:-10,x:-4,armN:[-40,30],armF:[-60,40],umb:50,legN:[-10,10],legF:[14,20],face:'hurt',hairSwing:-8}),
 downA:P({rot:-60,x:-10,y:-6,lean:-10,armN:[-80,20],armF:[-100,20],umb:60,legN:[20,30],legF:[30,20],face:'hurt'}),
 downB:P({rot:-90,x:-48,y:-10,lean:0,armN:[-160,10],armF:[-170,10],umb:30,legN:[6,10],legF:[12,14],face:'dizzy'})
};
export {POSES};

function runPose(t){
 const ph=t/430*Math.PI*2,s=Math.sin(ph),c=Math.cos(ph);
 return P({lean:9,head:-3,y:-Math.abs(c)*4,
  legN:[34*s,18+28*Math.max(0,-s)],legF:[-34*s,18+28*Math.max(0,s)],
  armN:[-26*s,50],armF:[30*s,60],umb:-100-10*s,hairSwing:-3+2*c,squash:1-Math.abs(c)*.03});
}
function idlePose(t){
 const b=Math.sin(t/520);
 return {...POSES.guard,y:b*.8,squash:1+b*.012,armN:[24+b*2,36],umb:-14-b*2,blink:(t%3400)>3270};
}

// Pose for a battle hero at time t (ms). combo/hit windows come from combat.js.
export function heroPose(h,t,combo){
 switch(h.state){
  case 'walk':return runPose(h.walk);
  case 'attack':{
   const s=combo[h.combo],[a0,a1]=s.active,k=h.timer;
   const [w,hit,end]=[[POSES.a1wind,POSES.a1hit,POSES.a1end],[POSES.a2wind,POSES.a2hit,POSES.a1end],[POSES.a3wind,POSES.a3hit,{...POSES.a3hit,lean:8,x:6}]][h.combo];
   if(k<a0)return mix(POSES.guard,w,ease(Math.min(1,k/(a0*.7))));
   if(k<a1)return mix(w,hit,ease(Math.min(1,(k-a0)/((a1-a0)*.45))));
   return mix(hit,end,ease(Math.min(1,(k-a1)/(s.ms-a1))));
  }
  case 'dodge':{
   const p=Math.min(1,h.timer/340);
   return P({rot:p*360,lean:30,head:-10,y:-Math.sin(p*Math.PI)*14,x:0,armN:[60,100],armF:[60,100],umb:-60,
    legN:[80,120],legF:[70,120],face:'squint',squash:.92});
  }
  case 'hurt':return mix(POSES.hurt,POSES.guard,Math.max(0,(h.timer-220)/200));
  case 'down':return h.timer<200?mix(POSES.hurt,POSES.downA,h.timer/200):mix(POSES.downA,POSES.downB,Math.min(1,(h.timer-200)/260));
  default:return idlePose(t);
 }
}

// ---------------------------------------------------------------- drawing helpers
function limb(ctx,x,y,a1,a2,l1,l2,w,col,sh){
 // two segments from (x,y); returns the end point and the direction of the last segment
 const d1=rad(a1),x1=x+Math.sin(d1)*l1,y1=y+Math.cos(d1)*l1;
 const d2=rad(a1+a2*(a1>=0?1:1)),x2=x1+Math.sin(d2)*l2,y2=y1+Math.cos(d2)*l2;
 ctx.lineCap='round';ctx.lineJoin='round';
 ctx.strokeStyle=INK;ctx.lineWidth=w+4.5;
 ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();
 ctx.strokeStyle=col;ctx.lineWidth=w;ctx.stroke();
 if(sh){ctx.strokeStyle=sh;ctx.lineWidth=w*.35;ctx.beginPath();ctx.moveTo(x-w*.22,y);ctx.lineTo(x1-w*.22,y1);ctx.stroke();}
 return {x:x2,y:y2,a:a1+a2,knee:{x:x1,y:y1}};
}
function blobPath(ctx,pts){
 // smooth closed curve through points
 ctx.beginPath();
 const n=pts.length;
 for(let i=0;i<n;i++){
  const p0=pts[(i-1+n)%n],p1=pts[i],p2=pts[(i+1)%n],p3=pts[(i+2)%n];
  if(i===0)ctx.moveTo(p1[0],p1[1]);
  const c1=[p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],c2=[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6];
  ctx.bezierCurveTo(c1[0],c1[1],c2[0],c2[1],p2[0],p2[1]);
 }
 ctx.closePath();
}
function fillInk(ctx,fill,w=2.6){ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=INK;ctx.lineWidth=w;ctx.lineJoin='round';ctx.stroke();}
function grad(ctx,y0,y1,top,bottom){const g=ctx.createLinearGradient(0,y0,0,y1);g.addColorStop(0,top);g.addColorStop(1,bottom);return g;}

function shoe(ctx,p,ang){
 ctx.save();ctx.translate(p.x,p.y);ctx.rotate(-rad(ang)*.35);
 blobPath(ctx,[[-6,-5],[4,-7],[13,-3],[14,3],[0,4],[-8,3]]);
 fillInk(ctx,grad(ctx,-7,4,COL.shoe,COL.shoeSh),2.3);
 ctx.strokeStyle=COL.shoeSh;ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(-6,1);ctx.lineTo(13,1);ctx.stroke();
 ctx.restore();
}
function hand(ctx,p){ctx.beginPath();ctx.arc(p.x,p.y,5.4,0,Math.PI*2);fillInk(ctx,COL.skin,2.3);}

function umbrella(ctx,p,dir,open){
 // dir: degrees from straight down, + forward
 ctx.save();ctx.translate(p.x,p.y);ctx.rotate(-rad(dir));
 ctx.lineCap='round';
 if(open){
  ctx.strokeStyle=INK;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(0,-8);ctx.lineTo(0,26);ctx.stroke();
  ctx.strokeStyle=COL.wood;ctx.lineWidth=2.6;ctx.stroke();
  // canopy, rim facing along +y (the direction of the stick)
  ctx.beginPath();ctx.moveTo(0,20);ctx.quadraticCurveTo(-30,26,-38,44);ctx.quadraticCurveTo(0,38,38,44);ctx.quadraticCurveTo(30,26,0,20);ctx.closePath();
  fillInk(ctx,grad(ctx,20,44,COL.navyHi,COL.navy),2.6);
  ctx.strokeStyle='rgba(240,226,192,.8)';ctx.lineWidth=1.2;
  for(const x of [-22,-8,8,22]){ctx.beginPath();ctx.moveTo(0,22);ctx.lineTo(x,40);ctx.stroke();}
 }else{
  ctx.strokeStyle=INK;ctx.lineWidth=5.5;ctx.beginPath();ctx.moveTo(0,-9);ctx.lineTo(0,54);ctx.stroke();
  ctx.strokeStyle=COL.wood;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,-9);ctx.lineTo(0,4);ctx.stroke();
  blobPath(ctx,[[0,2],[5,10],[4.5,36],[0,52],[-4.5,36],[-5,10]]);
  fillInk(ctx,grad(ctx,0,52,COL.navyHi,COL.navy),2.3);
  ctx.fillStyle=COL.tip;ctx.beginPath();ctx.arc(0,56,2.2,0,Math.PI*2);ctx.fill();
  ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(-1.5,12);ctx.lineTo(-1.5,34);ctx.stroke();
 }
 ctx.restore();
}

// ---------------------------------------------------------------- head
function eyes(ctx,face,blink){
 const E=[[3,-92,1],[24,-92,.82]];
 ctx.lineCap='round';
 if(face==='hurt'){
  ctx.strokeStyle=INK;ctx.lineWidth=2.6;
  for(const [x,y,s] of E){ctx.beginPath();ctx.moveTo(x-5*s,y-5);ctx.lineTo(x+4*s,y);ctx.lineTo(x-5*s,y+5);ctx.stroke();}
  return;
 }
 if(face==='dizzy'){
  ctx.strokeStyle=INK;ctx.lineWidth=2;
  for(const [x,y,s] of E){ctx.beginPath();for(let a=0;a<12;a+=.3){const r=a*.6*s;ctx.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);}ctx.stroke();}
  return;
 }
 if(blink||face==='squint'){
  ctx.strokeStyle=INK;ctx.lineWidth=2.6;
  for(const [x,y,s] of E){ctx.beginPath();ctx.arc(x,y-1,5*s,Math.PI*.15,Math.PI*.85);ctx.stroke();}
  return;
 }
 const focus=face==='focus'||face==='shout';
 for(const [x,y,s] of E){
  const rx=6.2*s,ry=focus?7.4:9;
  ctx.fillStyle=COL.eye;ctx.beginPath();ctx.ellipse(x,y,rx,ry,0,0,Math.PI*2);ctx.fill();
  const g=ctx.createLinearGradient(0,y-ry,0,y+ry);g.addColorStop(0,COL.eye);g.addColorStop(1,'#a0583c');
  ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y+1.5,rx*.72,ry*.68,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(x-rx*.35,y-ry*.42,rx*.42,ry*.3,0,0,Math.PI*2);ctx.fill();
  ctx.beginPath();ctx.arc(x+rx*.35,y+ry*.45,rx*.2,0,Math.PI*2);ctx.fill();
  // upper lash
  ctx.strokeStyle=INK;ctx.lineWidth=2.4;ctx.beginPath();ctx.ellipse(x,y,rx+.6,ry+.4,0,Math.PI*1.08,Math.PI*1.92);ctx.stroke();
  if(focus){ctx.lineWidth=2.2;ctx.beginPath();ctx.moveTo(x-6*s,y-14);ctx.lineTo(x+5*s,y-11.5);ctx.stroke();}
 }
}
function mouth(ctx,face){
 ctx.strokeStyle=INK;ctx.lineWidth=2;ctx.lineCap='round';
 const x=15,y=-79;
 if(face==='shout'){ctx.beginPath();ctx.ellipse(x,y+1,3.6,4.2,0,0,Math.PI*2);ctx.fillStyle='#b4453c';ctx.fill();ctx.stroke();return;}
 if(face==='hurt'||face==='dizzy'){ctx.beginPath();ctx.moveTo(x-4,y+2);ctx.quadraticCurveTo(x-2,y-1,x,y+2);ctx.quadraticCurveTo(x+2,y-1,x+4,y+2);ctx.stroke();return;}
 if(face==='focus'){ctx.beginPath();ctx.moveTo(x-3,y+1);ctx.lineTo(x+3,y);ctx.stroke();return;}
 // :3-ish soft smile
 ctx.beginPath();ctx.moveTo(x-4,y-1);ctx.quadraticCurveTo(x-2,y+3,x,y);ctx.quadraticCurveTo(x+2,y+3,x+4,y-1);ctx.stroke();
}

function backHair(ctx,swing){
 const s=swing;
 blobPath(ctx,[[-6,-138],[24,-134],[40,-114],[42,-90],[44,-68],[34,-62],[14,-66],[-10,-66],[-32+s*.6,-60],[-44+s,-64],[-42+s*.4,-92],[-38,-122]]);
 fillInk(ctx,grad(ctx,-138,-60,COL.hair,COL.hairSh),2.8);
}
function frontHair(ctx,swing){
 // crown cap and a straight-cut fringe with soft scallops, a lock framing the far cheek
 blobPath(ctx,[[-36,-112],[-30,-130],[-8,-140],[18,-138],[38,-124],[44,-104],[40,-100],[34,-107],[26,-104],[18,-108],[10,-104],[2,-107],[-8,-104],[-18,-108],[-28,-104]]);
 fillInk(ctx,grad(ctx,-140,-100,COL.hairHi,COL.hair),2.8);
 // far-side lock in front of the face edge
 blobPath(ctx,[[34,-108],[42,-100],[43,-82],[41+swing*.3,-70],[36,-76],[35,-96]]);
 fillInk(ctx,COL.hair,2.4);
 // shine
 ctx.strokeStyle='rgba(255,230,210,.55)';ctx.lineWidth=3;ctx.lineCap='round';
 ctx.beginPath();ctx.arc(2,-100,30,Math.PI*1.18,Math.PI*1.42);ctx.stroke();
 // ahoge
 ctx.strokeStyle=INK;ctx.lineWidth=4.4;ctx.beginPath();ctx.moveTo(-2,-139);ctx.quadraticCurveTo(-4+swing,-152,8+swing*1.5,-151);ctx.stroke();
 ctx.strokeStyle=COL.hair;ctx.lineWidth=2;ctx.stroke();
}
function head(ctx,pose){
 const sw=pose.hairSwing||0;
 backHair(ctx,sw);
 // face: round, a little wider at the cheeks
 blobPath(ctx,[[-30,-104],[-22,-124],[4,-132],[30,-124],[40,-102],[36,-80],[18,-68],[-6,-68],[-24,-78]]);
 fillInk(ctx,grad(ctx,-132,-68,COL.skin,COL.skinSh),2.8);
 ctx.fillStyle=COL.blush;
 for(const [x,w] of [[-6,7],[30,5.5]]){ctx.beginPath();ctx.ellipse(x,-81,w,3.6,0,0,Math.PI*2);ctx.fill();}
 eyes(ctx,pose.face,pose.blink);mouth(ctx,pose.face);
 frontHair(ctx,sw);
}

// ---------------------------------------------------------------- body
function torso(ctx){
 // jacket: a soft bell from the neck to the hips, the striped shirt showing at the front
 blobPath(ctx,[[-12,-66],[10,-67],[18,-56],[22,-34],[16,-28],[-14,-28],[-20,-34],[-17,-56]]);
 fillInk(ctx,grad(ctx,-67,-28,COL.jacket,COL.jacketSh),2.7);
 ctx.save();blobPath(ctx,[[6,-64],[13,-62],[17,-44],[15,-31],[8,-31],[7,-50]]);ctx.fillStyle=COL.shirt;ctx.fill();ctx.clip();
 ctx.fillStyle=COL.stripe;for(let y=-60;y<-30;y+=5.5)ctx.fillRect(4,y,16,2.2);
 ctx.restore();
 blobPath(ctx,[[6,-64],[13,-62],[17,-44],[15,-31],[8,-31],[7,-50]]);ctx.strokeStyle=INK;ctx.lineWidth=2;ctx.stroke();
 ctx.fillStyle='#6a4630';for(const y of [-54,-44,-35]){ctx.beginPath();ctx.arc(5,y,1.8,0,Math.PI*2);ctx.fill();}
 // pocket
 ctx.strokeStyle=COL.jacketSh;ctx.lineWidth=1.6;ctx.beginPath();ctx.moveTo(-12,-38);ctx.quadraticCurveTo(-5,-35,1,-38);ctx.stroke();
}

// ---------------------------------------------------------------- the whole hero
// Draws the hero standing on (x,y) facing face (+1 right / -1 left), at scale k.
export function drawChibi(ctx,pose,{x,y,face=1,k=1,alpha=1,flash=false}={}){
 const p=pose;
 ctx.save();
 ctx.globalAlpha*=alpha;
 ctx.translate(x,y);ctx.scale(face*k,k);
 ctx.translate(p.x,p.y);
 // turn about the belly for rolls, about the feet for falls
 const pivot=p.rot>200||(p.rot>0&&p.rot<200)?-48:0;
 ctx.translate(0,pivot);ctx.rotate(rad(p.rot));ctx.translate(0,-pivot);
 ctx.scale(1/Math.sqrt(p.squash),p.squash);
 if(flash)ctx.filter='brightness(1.7) saturate(.5)';
 const hip={x:0,y:-32},lean=rad(p.lean);
 const shoulderN={x:-2,y:-58},shoulderF={x:4,y:-60};
 const rot=(pt)=>{const dx=pt.x-hip.x,dy=pt.y-hip.y;return {x:hip.x+dx*Math.cos(lean)-dy*Math.sin(lean),y:hip.y+dx*Math.sin(lean)+dy*Math.cos(lean)};};
 const sN=rot(shoulderN),sF=rot(shoulderF);
 const umbDir=p.armN[0]+p.armN[1]+p.umb-p.lean;
 const umbBehind=!p.open&&(umbDir<-20||umbDir>160);
 // far side
 const aF=limb(ctx,sF.x,sF.y,p.armF[0]-p.lean,p.armF[1],12,11,9,COL.jacketSh);hand(ctx,aF);
 const lF=limb(ctx,4,-30,p.legF[0],-p.legF[1],13,13,12,COL.pantsSh);shoe(ctx,lF,p.legF[0]-p.legF[1]);
 const aN0=armEnd(sN,p.armN[0]-p.lean,p.armN[1]);
 if(umbBehind)umbrella(ctx,aN0,umbDir,p.open);
 // body
 const lN=limb(ctx,-4,-30,p.legN[0],-p.legN[1],13,13,12.5,COL.pants,COL.pantsSh);shoe(ctx,lN,p.legN[0]-p.legN[1]);
 ctx.save();ctx.translate(hip.x,hip.y);ctx.rotate(lean);ctx.translate(-hip.x,-hip.y);
 torso(ctx);
 ctx.save();ctx.translate(4,-66);ctx.rotate(rad(p.head));ctx.translate(-4,66);head(ctx,p);ctx.restore();
 ctx.restore();
 // near arm and the umbrella in its hand
 const aN=limb(ctx,sN.x,sN.y,p.armN[0]-p.lean,p.armN[1],12,11,9.5,COL.jacket,COL.jacketSh);
 if(!umbBehind)umbrella(ctx,aN,umbDir,p.open);
 hand(ctx,aN);
 ctx.restore();
}
function armEnd(s,a1,a2){
 const d1=rad(a1),x1=s.x+Math.sin(d1)*12,y1=s.y+Math.cos(d1)*12,d2=rad(a1+a2);
 return {x:x1+Math.sin(d2)*11,y:y1+Math.cos(d2)*11};
}
