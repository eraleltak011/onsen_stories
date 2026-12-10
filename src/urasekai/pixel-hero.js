// A 16-bit style pixel hero for 裏世界: the pose is drawn small (64x64), snapped to a fixed
// palette with a hard alpha edge, given a 1px dark outline, then blown up with nearest-neighbour.
// Poses reuse chibi.js (joint angles); time is stepped so it moves like hand-made frames.
import {heroPose} from './chibi.js';

const SW=96,SH=72,OX=48,OY=66,PIX=3;    // low-res canvas, foot point, pixel size on screen
export const PIXEL_STEP_MS=66;          // ~15 fps
const PAL={
 ink:'#24161a',skin:'#f2c094',skinSh:'#c9845e',hair:'#583222',hairHi:'#8a5234',
 jacket:'#dc9c2c',jacketSh:'#9c6118',shirt:'#eee2c8',stripe:'#8a5848',
 pants:'#5a6832',pantsSh:'#3a4420',shoe:'#ece4d0',shoeSh:'#a89a80',
 navy:'#283a74',navyHi:'#4c68b0',wood:'#7a4826',white:'#ffffff',mouth:'#9a3030'
};
const PALETTE=Object.values(PAL).map(h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)]);
const INK=PALETTE[0];
const rad=d=>d*Math.PI/180;

function canvas(w,h){
 if(typeof OffscreenCanvas!=='undefined')return new OffscreenCanvas(w,h);
 const c=document.createElement('canvas');c.width=w;c.height=h;return c;
}

// ---------------------------------------------------------------- the figure (low-res units)
function seg(g,x,y,a1,a2,l1,l2,w,col,sh){
 const d1=rad(a1),x1=x+Math.sin(d1)*l1,y1=y+Math.cos(d1)*l1,d2=rad(a1+a2),x2=x1+Math.sin(d2)*l2,y2=y1+Math.cos(d2)*l2;
 g.lineCap='round';g.lineJoin='round';g.strokeStyle=col;g.lineWidth=w;
 g.beginPath();g.moveTo(x,y);g.lineTo(x1,y1);g.lineTo(x2,y2);g.stroke();
 if(sh){g.strokeStyle=sh;g.lineWidth=Math.max(1,w*.4);g.beginPath();g.moveTo(x-w*.3,y);g.lineTo(x1-w*.3,y1);g.lineTo(x2-w*.3,y2);g.stroke();}
 return {x:x2,y:y2};
}
function umbrella(g,p,dir,open){
 g.save();g.translate(p.x,p.y);g.rotate(-rad(dir));
 if(open){
  g.fillStyle=PAL.wood;g.fillRect(-.6,-3,1.6,9);
  g.fillStyle=PAL.navy;g.beginPath();g.moveTo(0,6);g.lineTo(-12,14);g.lineTo(12,14);g.closePath();g.fill();
  g.fillStyle=PAL.navyHi;g.beginPath();g.moveTo(0,6);g.lineTo(-5,14);g.lineTo(3,14);g.closePath();g.fill();
 }else{
  g.fillStyle=PAL.wood;g.fillRect(-.8,-3,1.8,4);
  g.fillStyle=PAL.navy;g.beginPath();g.moveTo(-1.8,1);g.lineTo(1.8,1);g.lineTo(.6,17);g.lineTo(-.6,17);g.closePath();g.fill();
  g.fillStyle=PAL.navyHi;g.fillRect(-1,3,1,9);
  g.fillStyle=PAL.shoe;g.fillRect(-.5,17,1.2,2);
 }
 g.restore();
}
function figure(g,p){
 // chibi.js poses are in its 150px units; this figure is ~52px tall, so positions scale by .35
 const K=.35;
 // a fall keeps the body on the canvas: lie down ahead of the knockback, not behind it
 g.translate(OX+(p.rot<0?p.x*K+Math.min(0,p.rot)*-.22:p.x*K),OY+p.y*K);
 const pivot=p.rot>0?-16:0;
 g.translate(0,pivot);g.rotate(rad(p.rot));g.translate(0,-pivot);
 const lean=rad(p.lean),hip={x:0,y:-12};
 const at=(x,y)=>({x:hip.x+x*Math.cos(lean)-y*Math.sin(lean),y:hip.y+x*Math.sin(lean)+y*Math.cos(lean)});
 const sN=at(-1,-14),sF=at(2,-15);
 const umbDir=p.armN[0]+p.armN[1]+p.umb-p.lean;
 const behind=!p.open&&(umbDir<-20||umbDir>160);
 // far arm, far leg
 const hF=seg(g,sF.x,sF.y,p.armF[0]-p.lean,p.armF[1],5,4,3,PAL.jacketSh);g.fillStyle=PAL.skinSh;g.fillRect(hF.x-1.5,hF.y-1.5,3,3);
 const fF=seg(g,1.5,-11,p.legF[0],-p.legF[1],6,6,4,PAL.pantsSh);
 g.fillStyle=PAL.shoeSh;g.fillRect(fF.x-2,fF.y-1.5,6,3);
 const d1=rad(p.armN[0]-p.lean),hand0={x:sN.x+Math.sin(d1)*5+Math.sin(rad(p.armN[0]+p.armN[1]-p.lean))*4,y:sN.y+Math.cos(d1)*5+Math.cos(rad(p.armN[0]+p.armN[1]-p.lean))*4};
 if(behind)umbrella(g,hand0,umbDir,p.open);
 // near leg
 const fN=seg(g,-1.5,-11,p.legN[0],-p.legN[1],6,6,4.4,PAL.pants,PAL.pantsSh);
 g.fillStyle=PAL.shoe;g.fillRect(fN.x-2,fN.y-1.5,6,3);g.fillStyle=PAL.shoeSh;g.fillRect(fN.x-2,fN.y+.5,6,1);
 // body, leaning about the hip
 g.save();g.translate(hip.x,hip.y);g.rotate(lean);g.translate(-hip.x,-hip.y);
 g.fillStyle=PAL.jacket;g.beginPath();g.moveTo(-5,-25);g.lineTo(4,-25);g.lineTo(7,-11);g.lineTo(-7,-11);g.closePath();g.fill();
 g.fillStyle=PAL.jacketSh;g.fillRect(-7,-13,14,2);g.fillRect(-6,-24,2,11);
 g.fillStyle=PAL.shirt;g.fillRect(3,-24,2.5,11);
 g.fillStyle=PAL.stripe;for(let y=-23;y<-13;y+=2.6)g.fillRect(3,y,2.5,1);
 // head (turns with the head angle)
 g.save();g.translate(1,-25);g.rotate(rad(p.head));g.translate(-1,25);
 g.fillStyle=PAL.hair;g.beginPath();g.ellipse(-1,-34,9,9,0,0,Math.PI*2);g.fill();
 g.fillRect(-10,-34,8,9);                                  // the bob at the back
 g.fillStyle=PAL.skin;g.beginPath();g.ellipse(3,-32,6,6.5,0,0,Math.PI*2);g.fill();
 g.fillStyle=PAL.skinSh;g.fillRect(-1,-30,2,4);            // jaw shadow / ear
 g.fillStyle=PAL.hair;g.fillRect(-3,-41,12,4);g.fillRect(-4,-38,4,10);   // fringe and side lock
 g.fillStyle=PAL.hairHi;g.fillRect(-4,-42,6,1.4);
 // face: a dot eye, a dash of mouth
 const face=p.face;
 g.fillStyle=PAL.ink;
 if(face==='hurt'||face==='dizzy'){g.fillRect(5,-34,2,1);g.fillRect(6,-33,1,1);}
 else if(p.blink||face==='squint')g.fillRect(5,-33,2,1);
 else g.fillRect(6,-34,1.4,2.4);
 if(face==='shout'){g.fillStyle=PAL.mouth;g.fillRect(6.4,-29.6,1.6,1.6);}
 g.restore();
 g.restore();
 // near arm with the umbrella
 const hN=seg(g,sN.x,sN.y,p.armN[0]-p.lean,p.armN[1],5,4,3.4,PAL.jacket,PAL.jacketSh);
 if(!behind)umbrella(g,hN,umbDir,p.open);
 g.fillStyle=PAL.skin;g.fillRect(hN.x-1.5,hN.y-1.5,3,3);
}

// ---------------------------------------------------------------- pixel pass
function nearest(r,g,b){
 let best=0,bd=1e9;
 for(let i=0;i<PALETTE.length;i++){const p=PALETTE[i],d=(p[0]-r)**2+(p[1]-g)**2+(p[2]-b)**2;if(d<bd){bd=d;best=i;}}
 return PALETTE[best];
}
function pixelate(c,white){
 const g=c.getContext('2d'),img=g.getImageData(0,0,SW,SH),d=img.data,solid=new Uint8Array(SW*SH);
 for(let i=0;i<SW*SH;i++){
  const o=i*4;
  if(d[o+3]<110){d[o+3]=0;continue;}
  const p=white?[255,255,255]:nearest(d[o],d[o+1],d[o+2]);
  d[o]=p[0];d[o+1]=p[1];d[o+2]=p[2];d[o+3]=255;solid[i]=1;
 }
 // 1px outline around the silhouette
 for(let y=0;y<SH;y++)for(let x=0;x<SW;x++){
  const i=y*SW+x;if(solid[i])continue;
  if((x>0&&solid[i-1])||(x<SW-1&&solid[i+1])||(y>0&&solid[i-SW])||(y<SH-1&&solid[i+SW])){
   const o=i*4;d[o]=INK[0];d[o+1]=INK[1];d[o+2]=INK[2];d[o+3]=255;
  }
 }
 g.putImageData(img,0,0);
 return c;
}

const cache=new Map();
function sprite(p,white){
 const key=JSON.stringify(p,(k,v)=>typeof v==='number'?Math.round(v):v)+(white?'w':'');
 let c=cache.get(key);
 if(!c){
  c=canvas(SW,SH);const g=c.getContext('2d');
  g.save();figure(g,p);g.restore();
  pixelate(c,white);
  cache.set(key,c);
  if(cache.size>400)cache.delete(cache.keys().next().value);
 }
 return c;
}

// Battle hero at time t; timers are stepped so motion reads as frames.
export function pixelHeroPose(h,t,combo){
 const step=v=>Math.floor(v/PIXEL_STEP_MS)*PIXEL_STEP_MS;
 return heroPose({...h,timer:step(h.timer),walk:step(h.walk)},step(t),combo);
}
export function drawPixelHero(ctx,pose,{x,y,face=1,alpha=1,flash=false}={}){
 const c=sprite(pose,flash);
 ctx.save();ctx.imageSmoothingEnabled=false;ctx.globalAlpha*=alpha;
 ctx.translate(Math.round(x),Math.round(y));ctx.scale(face*PIX,PIX);
 ctx.drawImage(c,-OX,-OY);
 ctx.restore();
}
