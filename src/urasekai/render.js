// 裏世界の路地: drawing. Placeholder clay shapes until dot's frames arrive; the hero uses
// the casual hero pack (stand / walk) with pose transforms for the swings and the dodge.
import {ALLEY,HERO,ENEMY_KINDS,SECTIONS,ZONES,CROSSING,swingBox,seeded,trainState,baseKind,zoneAt} from './combat.js';
import {drawPack,preloadPack} from '../hero-pack.js';
import {drawChibi,heroPose} from './chibi.js';
import {drawPixelHero,pixelHeroPose} from './pixel-hero.js';
import {drawCelHero,celHeroPose} from './cel-hero.js';
const HERO_STYLE=typeof location!=='undefined'?new URL(location.href).searchParams.get('hero'):null;
const CHIBI=HERO_STYLE==='chibi';
import {paintSky2d,paintStreet2d,foreStone2d,forePole2d,foreTorii2d,forePillar2d,prop2d,pickup2d} from './painted-bg.js';
import {HERO_2D,loadSprites,heroAnim,enemyAnim,enemyScale,enemyIsAnime,vfxAnim,playAt,stretchAt,phasedAt,drawFrame,HERO_K} from './sprites.js';

export const VIEW_W=ALLEY.view,VIEW_H=540;
// ?hero=2d also paints the alley to match dot's 2D pack (&bg=clay keeps the clay street)
const PAINTED=HERO_2D&&new URL(location.href).searchParams.get('bg')!=='clay';
const FLOOR_TOP=300,FLOOR_K=1.25;
export const groundY=z=>FLOOR_TOP+z*FLOOR_K;
const depthScale=z=>.88+z/ALLEY.depth*.16;

// dot's alley props (rendered by blender/urasekai_props.py) and pickups.
const PROP_ART={crate:'crate',bag:'trash-bags',bottles:'bottles'},PROP_K=.5,ENV_K=.5;
// size and foot of every rendered asset (blender/urasekai_props.py writes props.json)
let propMeta=null,envLoad=null;
const propFoot=id=>propMeta?.[id]?.foot;
function loadEnvironment(){
 envLoad??=fetch('./art/urasekai/props/props.json').then(r=>r.json()).then(async m=>{
  propMeta=m;
  const ids=['shadow-inari-torii','vermilion-lantern-garland','broken-violet-vending-machine','mossy-stone-lantern','faded-alley-noren'];
  await Promise.all(ids.map(id=>new Promise(res=>{const img=sprite(`./art/urasekai/props/${id}.webp`);if(img)return res();const i=art.get(`./art/urasekai/props/${id}.webp`);i.onload=i.onerror=res;})));
  layers=null;                                  // repaint the street with dot's pieces
 }).catch(()=>{});
 return envLoad;
}
const env=id=>propMeta&&sprite(`./art/urasekai/props/${id}.webp`);
function stamp(g,id,x,y,k=ENV_K,{filter='none',alpha=1}={}){
 const img=env(id),foot=propFoot(id);if(!img||!foot)return false;
 g.save();g.globalAlpha*=alpha;if(filter!=='none')g.filter=filter;
 g.translate(x,y);g.scale(k,k);g.drawImage(img,-foot[0],-foot[1]);g.restore();return true;
}
// lantern centres in the garland render, relative to its foot (px at render scale)
const GARLAND_LAMPS=[[-119,-430],[-59,-418],[0,-412],[58,-418],[119,-430]];
const VENDING=[1040,2290,4330],BACK_STONES=[ALLEY.length-950,ALLEY.length-160],DOORS=[];
// foreground pieces near the kerb, drawn over everything with parallax
const FORE_PARALLAX=1.3;
// Near-kerb pieces per zone, given at the street x where they should pass mid-screen.
const foreAt=wx=>ALLEY.view/2+FORE_PARALLAX*(wx-ALLEY.view/2);
const FORE=[[700,'stone'],[1480,'pole'],[1900,'stone'],[2500,'pole'],[3420,'pole'],
 ...[3900,4500,5100,5700].map(x=>[x,'pillar']),
 ...Array.from({length:11},(_,i)=>[6260+i*200+(i%3)*30,'torii']),
 [8700,'stone'],[9200,'stone']].map(([x,k])=>[foreAt(x),k]);
const PICKUP_FOOT=[96,211],PICKUP_K=.8;
const art=new Map();
function sprite(path){
 if(typeof Image==='undefined')return null;
 if(!art.has(path)){const img=new Image();img.src=path;art.set(path,img);}
 const img=art.get(path);return img.complete&&img.naturalWidth?img:null;
}
const propSprite=p=>sprite(`./art/urasekai/props/${PROP_ART[p.kind]}-${p.broken?'broken':'intact'}.webp`);
const pickupSprite=p=>p.kind==='charm'?null:sprite(`./art/urasekai/pickups/${p.kind}.webp`);
export function preloadUrasekai(){
 preloadPack('casual/');loadSprites();
 for(const k of Object.values(PROP_ART))for(const st of ['intact','broken'])sprite(`./art/urasekai/props/${k}-${st}.webp`);
 for(const k of ['milk','coin'])sprite(`./art/urasekai/pickups/${k}.webp`);
 loadEnvironment();
}

// ---------- background ----------
const LANTERN_ROWS=[];      // [x,y] of every lantern, for the flicker pass
const POLES=[];
function paintSky(w){
 const c=new OffscreenCanvasOr(w,VIEW_H),g=c.getContext('2d');
 const sky=g.createLinearGradient(0,0,0,FLOOR_TOP);
 sky.addColorStop(0,'#1d1940');sky.addColorStop(.45,'#4a2f62');sky.addColorStop(.8,'#a85a6c');sky.addColorStop(1,'#e8946c');
 g.fillStyle=sky;g.fillRect(0,0,w,VIEW_H);
 // the sun that does not set
 const sun=g.createRadialGradient(w*.55,210,10,w*.55,210,120);
 sun.addColorStop(0,'rgba(255,190,140,.95)');sun.addColorStop(.25,'rgba(240,110,90,.7)');sun.addColorStop(1,'rgba(240,110,90,0)');
 g.fillStyle=sun;g.fillRect(0,0,w,VIEW_H);
 g.fillStyle='#f6a582';g.beginPath();g.arc(w*.55,210,34,0,Math.PI*2);g.fill();
 // far roofs
 const r=seeded(11);g.fillStyle='#2c2245';
 for(let x=-20;x<w;){
  const bw=60+r()*110,bh=40+r()*70;g.beginPath();
  g.moveTo(x,FLOOR_TOP);g.lineTo(x,FLOOR_TOP-bh);g.lineTo(x+bw*.5,FLOOR_TOP-bh-18-r()*12);g.lineTo(x+bw,FLOOR_TOP-bh);g.lineTo(x+bw,FLOOR_TOP);g.fill();
  x+=bw-4;
 }
 return c;
}
function OffscreenCanvasOr(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;}

function paintTorii(g,cx,base,{inverted=true,s=1}={}){
 const pillar=inverted?'#1a1420':'#c43a2c',edge=inverted?'#c43a2c':'#2c2624';
 const tw=78*s,th=190*s;
 g.fillStyle=pillar;
 for(const d of [-1,1]){g.fillRect(cx+d*tw-8*s,base-th,16*s,th);g.fillStyle=edge;g.fillRect(cx+d*tw-10*s,base-14*s,20*s,14*s);g.fillStyle=pillar;}
 g.fillStyle=pillar;g.fillRect(cx-tw-26*s,base-th+34*s,2*tw+52*s,12*s);  // nuki
 g.fillStyle=edge;g.fillRect(cx-tw-36*s,base-th-6*s,2*tw+72*s,14*s);  // shimaki
 g.fillStyle=pillar;g.beginPath();g.moveTo(cx-tw-50*s,base-th-24*s);g.quadraticCurveTo(cx,base-th-8*s,cx+tw+50*s,base-th-24*s);
 g.lineTo(cx+tw+40*s,base-th-6*s);g.lineTo(cx-tw-40*s,base-th-6*s);g.closePath();g.fill();
 g.strokeStyle=edge;g.lineWidth=3*s;g.stroke();
 g.fillStyle=edge;g.fillRect(cx-16*s,base-th+6*s,32*s,30*s);
 g.fillStyle=pillar;g.font=`bold ${14*s}px serif`;g.textAlign='center';g.textBaseline='middle';
 g.save();g.translate(cx,base-th+21*s);if(inverted)g.scale(-1,1);g.fillText('稲荷',0,0);g.restore();
}

function paintStreet(){
 const w=ALLEY.length+40,c=OffscreenCanvasOr(w,VIEW_H),g=c.getContext('2d'),r=seeded(29);
 LANTERN_ROWS.length=0;POLES.length=0;DOORS.length=0;
 // house fronts along the back of the alley
 const palette=[['#3a2a2a','#4a3530'],['#2f2a3a','#3d3548'],['#45362c','#54423a'],['#2d3236','#3a4045']];
 for(let x=0;x<w;){
  const bw=150+Math.floor(r()*120),top=70+r()*60,[a,b]=palette[Math.floor(r()*palette.length)];
  const grad=g.createLinearGradient(0,top,0,FLOOR_TOP);grad.addColorStop(0,a);grad.addColorStop(1,b);
  g.fillStyle=grad;g.fillRect(x,top,bw,FLOOR_TOP-top);
  // eaves
  g.fillStyle='#1c1622';g.beginPath();g.moveTo(x-8,top+4);g.lineTo(x+bw+8,top+4);g.lineTo(x+bw,top-12);g.lineTo(x,top-12);g.fill();
  g.fillStyle='#2a2030';g.fillRect(x-6,top+100,bw+12,8);
  // vertical boards
  g.strokeStyle='rgba(0,0,0,.18)';g.lineWidth=2;
  for(let bx=x+10;bx<x+bw;bx+=14){g.beginPath();g.moveTo(bx,top+108);g.lineTo(bx,FLOOR_TOP);g.stroke();}
  // a window or a shutter
  const kind=r();
  if(kind<.45){
   const wx=x+20+r()*(bw-110),glow=r()<.5;
   g.fillStyle=glow?'#c58a6a':'#1d1a26';g.fillRect(wx,top+30,70,52);
   g.strokeStyle='#1a1418';g.lineWidth=3;g.strokeRect(wx,top+30,70,52);
   g.beginPath();g.moveTo(wx+35,top+30);g.lineTo(wx+35,top+82);g.moveTo(wx,top+56);g.lineTo(wx+70,top+56);g.stroke();
   if(glow){g.fillStyle='rgba(40,20,40,.8)';g.beginPath();g.ellipse(wx+50,top+66,8,13,0,0,Math.PI*2);g.fill();}  // someone standing still
  }else if(kind<.75){
   const sx=x+16;g.fillStyle='#5c5a66';g.fillRect(sx,top+120,bw-32,FLOOR_TOP-top-120);
   g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2;
   for(let sy=top+124;sy<FLOOR_TOP;sy+=7){g.beginPath();g.moveTo(sx,sy);g.lineTo(sx+bw-32,sy);g.stroke();}
  }else{
   // a faded noren in a dark doorway
   const dx=x+bw/2-34;g.fillStyle='#120e16';g.fillRect(dx,top+118,68,FLOOR_TOP-top-118);
   DOORS.push([x+bw/2,top+118]);
   // dot's noren: its rail sits 419px (render scale) above its foot
   if(!stamp(g,'faded-alley-noren',x+bw/2,top+118+419*.3,.3)){
    g.fillStyle='#5a4a7a';for(let i=0;i<3;i++)g.fillRect(dx+3+i*22,top+118,20,44);
    g.fillStyle='rgba(230,220,240,.55)';g.font='bold 18px serif';g.textAlign='center';g.fillText('ゆ',dx+34,top+146);
   }
  }
  x+=bw+4+Math.floor(r()*10);
 }
 // utility poles with lanterns strung between them
 for(let px=380;px<w-200;px+=440){
  POLES.push(px);
  g.fillStyle='#24202a';g.fillRect(px-7,30,14,FLOOR_TOP-26);
  g.fillRect(px-34,58,68,6);
 }
 g.strokeStyle='rgba(20,16,24,.8)';g.lineWidth=1.5;
 for(let i=0;i+1<POLES.length;i++){
  const a=POLES[i],b=POLES[i+1];
  for(const [y0,sag] of [[60,26],[62,40]]){g.beginPath();g.moveTo(a,y0);g.quadraticCurveTo((a+b)/2,y0+sag*2,b,y0);g.stroke();}
  if(propMeta&&env('vermilion-lantern-garland')){
   // two of dot's garlands per span, hung from the eaves
   for(const t of [.3,.7]){
    const gx=a+(b-a)*t,gy=FLOOR_TOP+10;stamp(g,'vermilion-lantern-garland',gx,gy);
    for(const [lx,ly] of GARLAND_LAMPS)LANTERN_ROWS.push([gx+lx*ENV_K,gy+ly*ENV_K]);
   }
  }else for(let k=1;k<6;k++){const t=k/6,x=a+(b-a)*t,y=62+4*40*t*(1-t)+18;LANTERN_ROWS.push([x,y]);paintLantern(g,x,y,1);}
 }
 // the floor: old asphalt with a gutter along the houses
 const floor=g.createLinearGradient(0,FLOOR_TOP,0,VIEW_H);
 floor.addColorStop(0,'#3a3346');floor.addColorStop(1,'#1d1a26');
 g.fillStyle=floor;g.fillRect(0,FLOOR_TOP,w,VIEW_H-FLOOR_TOP);
 g.fillStyle='#4a4356';g.fillRect(0,FLOOR_TOP,w,7);
 g.fillStyle='#16131c';g.fillRect(0,FLOOR_TOP+7,w,3);
 for(let x=0;x<w;x+=46){g.fillStyle='#2a2532';g.fillRect(x+4,FLOOR_TOP+1,38,5);}
 g.strokeStyle='rgba(0,0,0,.22)';g.lineWidth=1.5;
 for(let i=0;i<80;i++){const x=r()*w,y=FLOOR_TOP+20+r()*200;g.beginPath();g.moveTo(x,y);g.lineTo(x+10+r()*30,y+(r()-.5)*10);g.lineTo(x+20+r()*40,y+(r()-.5)*14);g.stroke();}
 // puddles that hold the lantern light
 for(let i=0;i<14;i++){const x=r()*w,y=FLOOR_TOP+40+r()*170;const pg=g.createRadialGradient(x,y,2,x,y,50);pg.addColorStop(0,'rgba(240,140,110,.28)');pg.addColorStop(1,'rgba(240,140,110,0)');g.fillStyle=pg;g.beginPath();g.ellipse(x,y,56,12,0,0,Math.PI*2);g.fill();}
 // a railway crossing whose lights stopped on red
 const rx=CROSSING.x;
 g.fillStyle='#57505e';
 for(const off of [-40,40]){g.beginPath();g.moveTo(rx+off-10,FLOOR_TOP+8);g.lineTo(rx+off+10,FLOOR_TOP+8);g.lineTo(rx+off*1.6+60,VIEW_H);g.lineTo(rx+off*1.6+40,VIEW_H);g.fill();}
 for(let y=FLOOR_TOP+18;y<VIEW_H;y+=22){const t=(y-FLOOR_TOP)/(VIEW_H-FLOOR_TOP);g.fillStyle='#3a2c26';g.fillRect(rx-60+t*20,y,120+t*60,6);}
 for(const sx of [rx-120,rx+130]){
  g.fillStyle='#d8d0d8';g.fillRect(sx-3,140,6,FLOOR_TOP-136);
  g.fillStyle='#111';g.beginPath();g.arc(sx-14,156,9,0,Math.PI*2);g.arc(sx+14,156,9,0,Math.PI*2);g.fill();
  g.fillStyle='#ff4a3a';g.beginPath();g.arc(sx-14,156,6,0,Math.PI*2);g.fill();
  g.save();g.translate(sx,132);g.rotate(Math.PI/4);g.fillStyle='#eee';g.fillRect(-22,-4,44,8);g.fillStyle='#222';for(let k=-18;k<22;k+=10)g.fillRect(k,-4,5,8);g.restore();
  g.save();g.translate(sx,132);g.rotate(-Math.PI/4);g.fillStyle='#eee';g.fillRect(-22,-4,44,8);g.fillStyle='#222';for(let k=-18;k<22;k+=10)g.fillRect(k,-4,5,8);g.restore();
 }
 // the inverted torii you came through, and the back-world shrine at the end
 if(!stamp(g,'shadow-inari-torii',130,FLOOR_TOP+6,.55))paintTorii(g,130,FLOOR_TOP+4,{inverted:true});
 for(const vx of VENDING)stamp(g,'broken-violet-vending-machine',vx,FLOOR_TOP+8,.42);
 const sx=ALLEY.length-150;
 g.fillStyle='#3d4a3a';g.fillRect(sx-46,FLOOR_TOP-80,92,80);
 g.fillStyle='#1a1618';g.beginPath();g.moveTo(sx-66,FLOOR_TOP-76);g.lineTo(sx,FLOOR_TOP-120);g.lineTo(sx+66,FLOOR_TOP-76);g.fill();
 g.fillStyle='#120f14';g.fillRect(sx-22,FLOOR_TOP-60,44,60);
 if(!stamp(g,'shadow-inari-torii',sx,FLOOR_TOP+6,.5))paintTorii(g,sx,FLOOR_TOP+4,{inverted:true,s:.9});
 for(const bx of BACK_STONES)stamp(g,'mossy-stone-lantern',bx,FLOOR_TOP+8,.42);
 return c;
}

function paintLantern(g,x,y,glow){
 g.strokeStyle='#1a1418';g.lineWidth=1;g.beginPath();g.moveTo(x,y-14);g.lineTo(x,y-8);g.stroke();
 const lg=g.createRadialGradient(x,y+4,2,x,y+4,12);
 lg.addColorStop(0,`rgba(255,${190+40*glow|0},120,1)`);lg.addColorStop(1,'#c4402e');
 g.fillStyle=lg;g.beginPath();g.ellipse(x,y+4,9,12,0,0,Math.PI*2);g.fill();
 g.fillStyle='#231a1c';g.fillRect(x-6,y-9,12,3);g.fillRect(x-6,y+14,12,3);
}

let layers=null;
export function backgroundLayers(){
 if(!layers)layers=PAINTED?{sky:paintSky2d(1400,VIEW_H,FLOOR_TOP),street:paintStreet2d({w:ALLEY.length+40,H:VIEW_H,FT:FLOOR_TOP,
  out:{lanterns:LANTERN_ROWS,poles:POLES,doors:DOORS},vending:VENDING,stones:BACK_STONES,zones:ZONES,crossingX:CROSSING.x})}
  :{sky:paintSky(1400),street:paintStreet()};
 return layers;
}

// ---------- characters ----------
function shadow(ctx,x,z,r,alpha=.42){
 ctx.fillStyle=`rgba(8,4,16,${alpha})`;ctx.beginPath();ctx.ellipse(x,groundY(z)+2,r,r*.28,0,0,Math.PI*2);ctx.fill();
}

// Umbrella angle (0 = forward, + = down) for the hero facing right.
function umbrellaPose(h){
 if(h.state==='attack'){
  const s=HERO.combo[h.combo],[a0,a1]=s.active,t=h.timer;
  const p=t<a0?t/a0:t<a1?1:1;
  const swingT=t<a0?0:Math.min(1,(t-a0)/(a1-a0));
  if(h.combo===0)return {angle:t<a0?-2.2-.3*p:-2.2+2.7*swingT,reach:0};
  if(h.combo===1)return {angle:t<a0?.7+.2*p:.7-2.1*swingT,reach:0};
  return {angle:0,reach:t<a0?-14*p:Math.min(1,swingT*2)*26,open:true};
 }
 if(h.state==='dodge')return {angle:2.4,reach:0};
 if(h.state==='hurt'||h.state==='down')return {angle:2.8,reach:0};
 return {angle:1.0+Math.sin(h.walk/120)*.08,reach:0};
}

function paintUmbrella(ctx,{angle,reach,open}){
 ctx.save();ctx.translate(reach,0);ctx.rotate(angle);
 if(open){
  // an opened bangasa thrust forward: canopy faces the enemy
  ctx.fillStyle='#22305a';ctx.beginPath();ctx.ellipse(54,0,14,46,0,0,Math.PI*2);ctx.fill();
  ctx.strokeStyle='#e8dcc0';ctx.lineWidth=1.5;for(let k=-3;k<=3;k++){ctx.beginPath();ctx.moveTo(44,0);ctx.lineTo(60,k*13);ctx.stroke();}
  ctx.fillStyle='#c9b48a';ctx.fillRect(-6,-3,64,6);
 }else{
  ctx.fillStyle='#6b4a2c';ctx.fillRect(-10,-3,20,6);                  // grip
  ctx.fillStyle='#22305a';ctx.beginPath();ctx.moveTo(8,-6);ctx.lineTo(70,-2);ctx.lineTo(74,0);ctx.lineTo(70,2);ctx.lineTo(8,6);ctx.closePath();ctx.fill();
  ctx.strokeStyle='#384a80';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(12,-2);ctx.lineTo(66,0);ctx.stroke();
  ctx.fillStyle='#c9b48a';ctx.fillRect(72,-1.5,8,3);                  // tip
 }
 ctx.restore();
}

// dot's action frames, timed to the battle states.
let idleSince=null,calm=true;
function heroFrame(h,t){
 if(h.state!=='idle'||!calm)idleSince=null;
 switch(h.state){
  case 'walk':return HERO_2D&&Math.abs(h.vx)<1?playAt(heroAnim('walk'),h.walk):playAt(heroAnim('run'),h.walk);
  case 'idle':{
   // 2D pack: after 3 s of standing still, hug the umbrella once, then every 7 s
   const hug=HERO_2D&&heroAnim('idle-umbrella-hug');
   if(hug&&calm){idleSince??=t;const i=t-idleSince-3000;if(i>=0&&i%7000<2480)return playAt(hug,i%7000);}
   return playAt(heroAnim('guard'),t);
  }
  case 'attack':{
   if(h.move==='dash')return phasedAt(heroAnim('attack1'),h.timer,HERO.dash.active,HERO.dash.ms);
   if(h.move==='counter')return phasedAt(heroAnim('attack3'),h.timer,HERO.counter.active,HERO.counter.ms);
   const s=HERO.combo[h.combo];return phasedAt(heroAnim('attack'+(h.combo+1)),h.timer,s.active,s.ms);
  }
  case 'spin':{const a=heroAnim('attack3');return a?.frames.find(f=>f.active)??playAt(a,h.timer);}
  case 'dodge':return stretchAt(heroAnim('dodge'),h.timer,HERO.dodge.ms);
  case 'hurt':return playAt(heroAnim('hurt'),h.timer);
  case 'knocked':case 'down':return playAt(heroAnim('down'),h.timer);
  case 'getup':return stretchAt(heroAnim('getup'),h.timer,HERO.getup.ms);
  default:return playAt(heroAnim('guard'),t);
 }
}
function enemyFrame(e,t){
 const k=ENEMY_KINDS[e.kind],bk=baseKind(e.kind);
 if(e.state==='down'||e.state==='getup')return playAt(enemyAnim(enemyArt[e.kind],'hurt'),e.timer);
 if(bk==='kage'){
  const id='kageboushi',hit=[k.windup,k.windup+k.active],total=k.windup+k.active+k.recover;
  switch(e.state){
   case 'enter':return stretchAt(enemyAnim(id,'vanish'),420-Math.min(419,e.timer),420);
   case 'windup':return phasedAt(enemyAnim(id,'attack'),e.timer,hit,total);
   case 'strike':return phasedAt(enemyAnim(id,'attack'),k.windup+e.timer,hit,total);
   case 'recover':return phasedAt(enemyAnim(id,'attack'),hit[1]+e.timer,hit,total);
   case 'stun':return playAt(enemyAnim(id,'hurt'),e.timer);
   case 'vanish':return stretchAt(enemyAnim(id,'vanish'),e.timer,520);
   default:return playAt(enemyAnim(id,'walk'),t+e.id*97);
  }
 }
 if(bk==='chochin'){
  const id='chouchin',hit=[k.windup,k.windup+100],total=k.windup+400;
  switch(e.state){
   case 'enter':return stretchAt(enemyAnim(id,'vanish'),420-Math.min(419,e.timer),420);
   case 'windup':return phasedAt(enemyAnim(id,'spit'),e.timer,hit,total);
   case 'recover':if(e.timer<400)return phasedAt(enemyAnim(id,'spit'),k.windup+e.timer,hit,total);break;
   case 'stun':return playAt(enemyAnim(id,'hurt'),e.timer);
   case 'vanish':return stretchAt(enemyAnim(id,'vanish'),e.timer,520);
  }
  return playAt(enemyAnim(id,'float'),t+e.id*131);
 }
 const id='bakegitsune',d=k.dash;
 const charge=[d.windup,d.windup+d.ms],chargeTotal=d.windup+d.ms+k.recover;
 const sweep=[k.windup,k.windup+k.active],sweepTotal=k.windup+k.active+k.recover;
 switch(e.state){
  case 'windup':return e.dashing?phasedAt(enemyAnim(id,'charge'),e.timer,charge,chargeTotal):phasedAt(enemyAnim(id,'tail-sweep'),e.timer,sweep,sweepTotal);
  case 'dash':return phasedAt(enemyAnim(id,'charge'),d.windup+e.timer,charge,chargeTotal);
  case 'strike':return phasedAt(enemyAnim(id,'tail-sweep'),k.windup+e.timer,sweep,sweepTotal);
  case 'recover':return e.lastMove==='dash'?phasedAt(enemyAnim(id,'charge'),charge[1]+e.timer,charge,chargeTotal):phasedAt(enemyAnim(id,'tail-sweep'),sweep[1]+e.timer,sweep,sweepTotal);
  case 'stun':return playAt(enemyAnim(id,'hurt'),e.timer);
  case 'vanish':return stretchAt(enemyAnim(id,'restore'),e.timer,k.vanishMs);
  default:return playAt(enemyAnim(id,'idle'),t);
 }
}
const ART={kage:'kageboushi',chochin:'chouchin',kitsune:'bakegitsune'};
const enemyArt=new Proxy({},{get:(_,kind)=>ART[baseKind(kind)]});
// stand-ins until dot draws them: the base enemy, resized and recoloured
const VARIANT={kage_s:'hue-rotate(160deg) saturate(1.6) brightness(1.15)',ookage:'brightness(.75) contrast(1.25) saturate(1.3)',chochin3:'hue-rotate(35deg) saturate(1.3) brightness(1.1)'};
// dot's soft-anime enemies: motion sequences where dot drew them (slide, reach, float, spit,
// charge, tail sweep, vanish, restore), key poses elsewhere, and a little hand-made bob,
// squash and lean on top so even the single poses breathe.
function enemyPose2d(e,t){
 const id=enemyArt[e.kind],k=ENEMY_KINDS[e.kind],bk=baseKind(e.kind),anim=n=>enemyAnim(id,n),pose=n=>anim(n)?.frames[0]??null;
 const ph=t/1000+e.id*.7,moving=Math.hypot(e.vx,e.vz)>8,o={sx:1,sy:1,rot:0,lift:0,alpha:1,dx:0};
 const ease=v=>Math.min(1,Math.max(0,v));
 if(e.state==='stun'){const sh=Math.sin(e.timer/22)*(1-ease(e.timer/k.stunMs));return {fr:pose('hurt'),...o,dx:sh*4,rot:-.06};}
 if(e.state==='down'){
  // thrown: a quick arc, then flat on the ground
  const p=ease(e.timer/260),air=Math.sin(Math.min(1,e.timer/260)*Math.PI)*28;
  return {fr:pose('hurt'),...o,rot:-1.35*p,lift:air,sy:1-.15*p};
 }
 if(e.state==='getup'){const p=ease(e.timer/360);return {fr:bk==='chochin'?playAt(anim('float'),t):pose('idle'),...o,rot:-1.35*(1-p)*(1-p),sy:.85+.15*p};}
 // appearing: the vanish cels backwards
 if(e.state==='enter'&&bk!=='kitsune'){const p=ease(e.timer/420);return {fr:stretchAt(anim('vanish'),420-Math.min(419,e.timer),420),...o,alpha:.4+.6*p,lift:bk==='chochin'?-14*(1-p):0};}
 if(e.state==='vanish'&&bk!=='kitsune')return {fr:stretchAt(anim('vanish'),e.timer,520),...o,alpha:1-ease((e.timer-380)/140),lift:bk==='chochin'?-ease(e.timer/520)*16:0};
 if(bk==='kage'){
  const hit=[k.windup,k.windup+k.active],total=k.windup+k.active+k.recover;
  switch(e.state){
   case 'windup':{const p=ease(e.timer/k.windup);return {fr:phasedAt(anim('attack'),e.timer,hit,total),...o,sy:1-.05*p,dx:Math.sin(e.timer/30)*p*1.5};}
   case 'strike':return {fr:phasedAt(anim('attack'),hit[0]+e.timer,hit,total),...o,sx:1.06};
   case 'recover':return {fr:phasedAt(anim('attack'),hit[1]+e.timer,hit,total),...o};
   default:return moving?{fr:playAt(anim('walk'),t+e.id*97),...o,lift:Math.abs(Math.sin(ph*7))*2}
    :{fr:pose('idle'),...o,sy:1+.03*Math.sin(ph*3),sx:1-.02*Math.sin(ph*3)};
  }
 }
 if(bk==='chochin'){
  const bob=Math.sin(ph*2.6)*4,hit=[k.windup,k.windup+70],total=k.windup+400;
  switch(e.state){
   case 'windup':{const p=ease(e.timer/k.windup);return {fr:phasedAt(anim('spit'),e.timer,hit,total),...o,lift:bob,sx:1+.06*p,sy:1+.06*p};}
   case 'recover':if(e.timer<400)return {fr:phasedAt(anim('spit'),k.windup+e.timer,hit,total),...o,lift:bob};break;
  }
  return moving?{fr:pose('glide'),...o,lift:bob,rot:.06}:{fr:playAt(anim('float'),t+e.id*131),...o,lift:bob};
 }
 const d=k.dash;
 const charge=[d.windup,d.windup+d.ms],chargeTotal=d.windup+d.ms+k.recover;
 const sweep=[k.windup,k.windup+k.active],sweepTotal=k.windup+k.active+k.recover;
 switch(e.state){
  case 'windup':{
   const p=ease(e.timer/(e.dashing?d.windup:e.ring?k.ring.windup:k.windup));
   if(e.dashing)return {fr:phasedAt(anim('charge'),e.timer,charge,chargeTotal),...o,dx:-p*8};
   if(e.ring)return {fr:pose('idle'),...o,sy:1-.06*p,lift:p*6+Math.sin(e.timer/40)*p*2};
   return {fr:phasedAt(anim('tail-sweep'),e.timer,sweep,sweepTotal),...o};
  }
  case 'dash':return {fr:phasedAt(anim('charge'),d.windup+e.timer,charge,chargeTotal),...o,lift:Math.abs(Math.sin(e.timer/40))*3};
  case 'strike':return {fr:phasedAt(anim('tail-sweep'),k.windup+e.timer,sweep,sweepTotal),...o};
  case 'recover':
   if(e.lastMove==='dash')return {fr:phasedAt(anim('charge'),charge[1]+e.timer,charge,chargeTotal),...o};
   if(e.lastMove==='strike')return {fr:phasedAt(anim('tail-sweep'),sweep[1]+e.timer,sweep,sweepTotal),...o};
   return {fr:pose('idle'),...o,sy:1+.03*Math.sin(e.timer/80)};
  case 'vanish':{
   // a flinch, then the shadow drains away from the chest out to a white fox, held to the end
   const p=ease(e.timer/k.vanishMs);
   return {fr:p<.18?pose('hurt'):stretchAt(anim('restore'),e.timer-k.vanishMs*.18,k.vanishMs*.62),...o,alpha:p<.85?1:1-(p-.85)/.15};
  }
  default:return moving?{fr:pose('idle'),...o,lift:Math.abs(Math.sin(ph*6))*4,rot:.03}
   :{fr:pose('idle'),...o,sy:1+.02*Math.sin(ph*2.4),sx:1-.012*Math.sin(ph*2.4)};
 }
}
function paintEnemySprite(ctx,e,x,y,s,t){
 const id=enemyArt[e.kind];
 const k=ENEMY_KINDS[e.kind];
 if(e.rage||k.armor){
  ctx.save();ctx.globalCompositeOperation='lighter';
  const r=k.height*s*.9,g=ctx.createRadialGradient(x,y-k.height*s*.5,8,x,y-k.height*s*.5,r);
  g.addColorStop(0,e.rage?`rgba(255,90,70,${.25+.1*Math.sin(t/80)})`:'rgba(140,90,220,.18)');g.addColorStop(1,'rgba(0,0,0,0)');
  ctx.fillStyle=g;ctx.fillRect(x-r,y-k.height*s*.5-r,r*2,r*2);ctx.restore();
 }
 if(enemyIsAnime(id)){
  const p=enemyPose2d(e,t),sc=k.scale??1;
  const filter=e.flash?'brightness(1.8)':VARIANT[e.kind]??'none';
  return drawFrame(ctx,p.fr,x+p.dx*e.face,y,{face:e.face,k:HERO_K*s*enemyScale(id)*sc,alpha:p.alpha,sx:p.sx,sy:p.sy,rot:p.rot,lift:p.lift,filter});
 }
 const fr=enemyFrame(e,t);
 const alpha=e.state==='vanish'&&e.kind!=='kitsune'?Math.max(0,1-e.timer/520*.5):1;
 return drawFrame(ctx,fr,x,y,{face:e.face,k:HERO_K*s*enemyScale(enemyArt[e.kind]),alpha,filter:e.flash?'brightness(1.8)':'none'});
}

function paintHero(ctx,b,cam,t){
 const h=b.hero,x=h.x-cam,y=groundY(h.z),s=depthScale(h.z),f=h.face;
 calm=!b.enemies.some(e=>e.state!=='vanish');
 shadow(ctx,x,h.z,26*s);
 const blink=h.inv>0&&h.state!=='dodge'&&h.state!=='down'&&Math.floor(t/70)%2===0;
 if(HERO_STYLE==='cel'){drawCelHero(ctx,celHeroPose(h,t,HERO.combo),{x,y,face:f,k:s,alpha:blink?.45:1,flash:h.flash>0});return;}
 if(HERO_STYLE==='pixel'){drawPixelHero(ctx,pixelHeroPose(h,t,HERO.combo),{x,y,face:f,alpha:blink?.45:1,flash:h.flash>0});return;}
 if(CHIBI){drawChibi(ctx,heroPose(h,t,HERO.combo),{x,y,face:f,k:s,alpha:blink?.45:1,flash:h.flash>0});return;}
 const fr=heroFrame(h,t);
 if(fr&&fr.img.complete){
  const spinFace=h.state==='spin'?(Math.floor(h.timer/110)%2?-f:f):f;
  // a ghost trail on the lunge and the dodge
  if((h.state==='attack'&&h.move==='dash')||h.state==='dodge')
   for(const k of [2,1])drawFrame(ctx,fr,x-h.vx*.035*k,y,{face:f,k:HERO_K*s,alpha:.18*k/2,filter:'brightness(1.4) saturate(.6)'});
  if(h.counter>0||h.state==='spin'){
   ctx.save();ctx.globalCompositeOperation='lighter';
   const g=ctx.createRadialGradient(x,y-70*s,10,x,y-70*s,110*s);g.addColorStop(0,`rgba(200,170,255,${h.state==='spin'?.45:.3+.1*Math.sin(t/60)})`);g.addColorStop(1,'rgba(160,120,255,0)');
   ctx.fillStyle=g;ctx.fillRect(x-120*s,y-190*s,240*s,220*s);ctx.restore();
  }
  drawFrame(ctx,fr,x,y,{face:spinFace,k:HERO_K*s,alpha:blink?.45:1,filter:h.flash>0?'brightness(1.9) saturate(.4)':'none'});
  paintSlash(ctx,h,x,y,s,t);
  return;
 }
 if(blink)ctx.globalAlpha=.45;
 const view=f>0?'right':'left';
 let key=`casual/stand/${view}`,pose={sway:0,lift:0,lean:0,breathe:0};
 if(h.state==='walk'){key=`casual/walk/${view}/0${Math.floor(h.walk/150)%2+1}`;pose.lift=Math.abs(Math.sin(h.walk/150*Math.PI))*3;}
 else if(h.state==='attack'){
  const s=HERO.combo[h.combo],k=h.timer<s.active[0]?-h.timer/s.active[0]:Math.max(0,1-(h.timer-s.active[0])/(s.ms-s.active[0]));
  key=`casual/walk/${view}/0${h.combo===1?1:2}`;pose.lean=f*(h.timer<s.active[0]?-.08*-k:.16*k);pose.sway=f*(h.timer>=s.active[0]?8*k:-4);
 }
 else if(h.state==='dodge'){key=`casual/walk/${view}/02`;const p=h.timer/HERO.dodge.ms;pose.lean=f*.5;pose.lift=Math.sin(p*Math.PI)*16;
  ctx.globalAlpha=.55;drawPack(ctx,key,{x:x-h.vx*.05,y,size:165*s,pose});ctx.globalAlpha=1;}
 else if(h.state==='hurt'){pose.lean=-f*.22;pose.sway=-f*6;}
 else if(h.state==='down'){pose.lean=-f*Math.min(1.45,h.timer/180*1.45);pose.lift=-6;}
 else pose.breathe=Math.sin(t/420)*2;
 if(h.flash>0)ctx.filter='brightness(1.9) saturate(.4)';
 // umbrella behind the body when held at rest, in front when swinging
 const up=umbrellaPose(h);
 const hand=[x+f*10*s,y-62*s-(pose.lift||0)];
 const drawU=()=>{ctx.save();ctx.translate(...hand);ctx.scale(f*s*1.25,s*1.25);paintUmbrella(ctx,up);ctx.restore();};
 if(!drawPack(ctx,key,{x,y,size:165*s,pose})){ctx.fillStyle='#c9902c';ctx.fillRect(x-18,y-140,36,140);}
 drawU();
 ctx.filter='none';ctx.globalAlpha=1;
 // swing trail during the live frames
 const box=swingBox(h);
 if(box){
  ctx.save();ctx.globalCompositeOperation='lighter';ctx.strokeStyle='rgba(180,200,255,.55)';ctx.lineWidth=10*s;ctx.lineCap='round';
  ctx.beginPath();
  if(h.combo===2){ctx.moveTo(x+f*30,y-62*s);ctx.lineTo(x+f*(30+box.swing.reach),y-62*s);}
  else ctx.arc(hand[0],hand[1],62*s,f>0?(h.combo?-1.2:-1.4):Math.PI+(h.combo?1.2:1.4),f>0?(h.combo?.6:.5):Math.PI-(h.combo?.6:.5),f<0);
  ctx.stroke();ctx.restore();
 }
}

// the umbrella's arc while a swing is live
function paintSlash(ctx,h,x,y,s,t){
 const box=swingBox(h);if(!box)return;
 if(h.state!=='spin'&&vfxAnim('sweep-horizontal')&&h.move!=='counter')return;
 const f=h.face;
 ctx.save();ctx.globalCompositeOperation='lighter';ctx.lineCap='round';
 if(h.state==='spin'){
  const a=h.timer/70;
  for(const [w,c] of [[18,'rgba(170,140,255,.25)'],[6,'rgba(240,230,255,.8)']]){
   ctx.strokeStyle=c;ctx.lineWidth=w*s;ctx.beginPath();ctx.ellipse(x,y-50*s,HERO.spin.radius*.9,34*s,0,a,a+4.2);ctx.stroke();
  }
 }else{
  const reach=box.swing.reach,cx=x+f*14*s,cy=y-66*s,big=box.swing.damage>1;
  const arcs={0:[-1.5,.4],1:[.9,-1.3]},[a0,a1]=h.move==='combo'&&h.combo<2?arcs[h.combo]:[-.25,.25];
  for(const [w,c] of [[big?20:14,'rgba(170,190,255,.3)'],[big?7:5,'rgba(250,248,255,.9)']]){
   ctx.strokeStyle=c;ctx.lineWidth=w*s;ctx.beginPath();
   if(h.move==='combo'&&h.combo<2)ctx.arc(cx,cy,reach*.75,f>0?a0:Math.PI-a0,f>0?a1:Math.PI-a1,f>0?(a1<a0):(a1>a0));
   else{ctx.moveTo(cx,cy);ctx.lineTo(cx+f*reach,cy);}
   ctx.stroke();
  }
  if(h.move==='counter'){ctx.fillStyle='rgba(220,200,255,.35)';ctx.beginPath();ctx.ellipse(cx+f*reach*.7,cy,30*s,60*s,0,0,Math.PI*2);ctx.fill();}
 }
 ctx.restore();
}

function paintKage(ctx,e,x,y,s,t){
 const k=ENEMY_KINDS.kage;
 let sy=1,sx=1,alpha=1;
 if(e.state==='enter'){sy=Math.min(1,e.timer/420);}
 if(e.state==='vanish'){alpha=1-e.timer/520;sy=1+e.timer/600;sx=1-e.timer/700;}
 const bob=e.state==='walk'?Math.sin(t/140+e.id)*3:0;
 const shake=e.state==='windup'?Math.sin(t/25)*2:0;
 ctx.save();ctx.globalAlpha=Math.max(0,alpha);ctx.translate(x+shake,y);ctx.scale(e.face*s*sx,s*sy);
 const hgt=k.height;
 const body=ctx.createRadialGradient(-6,-hgt*.65,6,0,-hgt*.45,hgt*.7);
 body.addColorStop(0,e.flash?'#d8d0ff':'#4a3d70');body.addColorStop(.6,e.flash?'#9a88d0':'#211a38');body.addColorStop(1,'#120e20');
 ctx.fillStyle=body;
 ctx.beginPath();ctx.moveTo(-26,0);ctx.bezierCurveTo(-34,-hgt*.5,-22,-hgt-bob,0,-hgt-bob);ctx.bezierCurveTo(22,-hgt-bob,34,-hgt*.5,26,0);
 for(let i=0;i<5;i++)ctx.quadraticCurveTo(26-i*13-6,-10+Math.sin(t/120+i)*4,26-(i+1)*10.4,0);
 ctx.fill();
 // arm reaching out on the windup and the strike
 if(e.state==='windup'||e.state==='strike'){
  const reach=e.state==='strike'?k.reach:12+e.timer/k.windup*10;
  ctx.strokeStyle='#1a1430';ctx.lineWidth=11;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(10,-hgt*.5);ctx.quadraticCurveTo(reach*.5,-hgt*.7,reach,-hgt*.45);ctx.stroke();
  ctx.fillStyle='#1a1430';ctx.beginPath();ctx.arc(reach,-hgt*.45,10,0,Math.PI*2);ctx.fill();
 }
 // eyes
 const eye=e.state==='windup'?'#ff7a6a':'#f2f0ff';
 ctx.fillStyle=eye;ctx.shadowColor=eye;ctx.shadowBlur=10;
 ctx.beginPath();ctx.ellipse(4,-hgt*.68-bob,4.5,6.5,0,0,Math.PI*2);ctx.ellipse(16,-hgt*.68-bob,4,6,0,0,Math.PI*2);ctx.fill();
 ctx.restore();
}

function paintChochin(ctx,e,x,y,s,t){
 const k=ENEMY_KINDS.chochin;
 const hover=k.float+Math.sin(t/300+e.id)*6;
 let alpha=1,sc=1;
 if(e.state==='enter')sc=Math.min(1,e.timer/420);
 if(e.state==='vanish'){alpha=1-e.timer/520;sc=1+e.timer/900;}
 ctx.save();ctx.globalAlpha=Math.max(0,alpha);ctx.translate(x,y-hover*s);ctx.scale(e.face*s*sc,s*sc);
 const glow=ctx.createRadialGradient(0,-35,4,0,-35,70);glow.addColorStop(0,'rgba(255,170,90,.45)');glow.addColorStop(1,'rgba(255,120,60,0)');
 ctx.fillStyle=glow;ctx.fillRect(-70,-105,140,140);
 const paper=ctx.createRadialGradient(-6,-40,4,0,-35,36);
 paper.addColorStop(0,e.flash?'#ffffff':'#fff0c8');paper.addColorStop(1,e.flash?'#ffd8c0':'#d89a5a');
 ctx.fillStyle=paper;ctx.beginPath();ctx.ellipse(0,-35,27,34,0,0,Math.PI*2);ctx.fill();
 ctx.strokeStyle='rgba(120,60,30,.5)';ctx.lineWidth=1.5;
 for(let i=-3;i<=3;i++){ctx.beginPath();ctx.ellipse(0,-35+i*9,27*Math.sqrt(1-(i*9/34)**2),2,0,0,Math.PI*2);ctx.stroke();}
 ctx.fillStyle='#2a1c1c';ctx.fillRect(-15,-72,30,6);ctx.fillRect(-15,-4,30,6);
 // a torn flap
 ctx.fillStyle='#3a2020';ctx.beginPath();ctx.moveTo(-24,-22);ctx.lineTo(-12,-28);ctx.lineTo(-16,-12);ctx.fill();
 // one eye, the tongue on the windup
 ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(6,-44,10,12,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#1a1010';ctx.beginPath();ctx.arc(9,-43,5,0,Math.PI*2);ctx.fill();
 const open=e.state==='windup'?Math.min(1,e.timer/400):0;
 ctx.fillStyle='#2a0e10';ctx.beginPath();ctx.ellipse(6,-20,12,3+open*8,0,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#e0506a';ctx.beginPath();ctx.ellipse(10,-16+open*10,5,6+open*10,.3,0,Math.PI*2);ctx.fill();
 ctx.restore();
}

function paintKitsune(ctx,e,x,y,s,t){
 const k=ENEMY_KINDS.kitsune;
 let alpha=1,white=0;
 if(e.state==='vanish'){white=Math.min(1,e.timer/400);alpha=1-Math.max(0,(e.timer-300)/220);}
 const crouch=e.state==='windup'?Math.min(1,e.timer/400)*10:0,shake=e.state==='windup'?Math.sin(t/20)*2:0;
 const stretch=e.state==='dash'?1.25:1;
 ctx.save();ctx.globalAlpha=Math.max(0,alpha);ctx.translate(x+shake,y);ctx.scale(e.face*s*stretch,s/Math.sqrt(stretch));
 const fur=white?`rgb(${30+225*white},${26+225*white},${40+215*white})`:(e.flash?'#8c7ab8':'#1e1828');
 const tailSw=Math.sin(t/260)*.25;
 // tail
 ctx.fillStyle=fur;ctx.save();ctx.translate(-40,-60+crouch);ctx.rotate(-.9+tailSw);
 ctx.beginPath();ctx.ellipse(0,-34,18,40,0,0,Math.PI*2);ctx.fill();ctx.fillStyle=white?'#fff':'#c43a2c';ctx.beginPath();ctx.ellipse(0,-68,10,12,0,0,Math.PI*2);ctx.fill();ctx.restore();
 // legs and body
 ctx.fillStyle=fur;
 for(const lx of [-26,-12,14,28])ctx.fillRect(lx-5,-34+crouch*.5,10,34-crouch*.5);
 ctx.beginPath();ctx.ellipse(0,-56+crouch,46,26,0,0,Math.PI*2);ctx.fill();
 // head
 ctx.beginPath();ctx.ellipse(40,-92+crouch,22,20,0,0,Math.PI*2);ctx.fill();
 ctx.beginPath();ctx.moveTo(52,-94+crouch);ctx.lineTo(80,-84+crouch);ctx.lineTo(54,-78+crouch);ctx.fill();
 for(const ex of [30,48]){ctx.beginPath();ctx.moveTo(ex-8,-104+crouch);ctx.lineTo(ex,-128+crouch);ctx.lineTo(ex+8,-104+crouch);ctx.fill();}
 // markings and eyes
 ctx.strokeStyle=white?'#c43a2c':'#c43a2c';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(34,-100+crouch);ctx.lineTo(44,-94+crouch);ctx.stroke();
 const eye=white?'#2a1a1a':'#ffd060';ctx.fillStyle=eye;if(!white){ctx.shadowColor=eye;ctx.shadowBlur=12;}
 ctx.beginPath();ctx.ellipse(50,-96+crouch,4,2.5,-.3,0,Math.PI*2);ctx.fill();ctx.shadowBlur=0;
 // red bib
 ctx.fillStyle='#c43a2c';ctx.beginPath();ctx.moveTo(26,-80+crouch);ctx.lineTo(48,-74+crouch);ctx.lineTo(34,-58+crouch);ctx.fill();
 // swipe arc
 if(e.state==='strike'){ctx.strokeStyle='rgba(255,210,120,.7)';ctx.lineWidth=8;ctx.beginPath();ctx.arc(30,-60,k.reach,-1,.6);ctx.stroke();}
 ctx.restore();
}

function paintProp(ctx,p,x,y,s){
 if(PAINTED){ctx.save();ctx.translate(x+(p.flash?Math.sin(p.flash)*3:0),y);ctx.scale(s,s);if(p.flash)ctx.filter='brightness(1.6)';prop2d(ctx,p.kind,p.broken);ctx.restore();return;}
 const img=propSprite(p);
 if(img){
  ctx.save();ctx.translate(x+(p.flash?Math.sin(p.flash)*3:0),y);ctx.scale(s*PROP_K,s*PROP_K);
  if(p.flash)ctx.filter='brightness(1.8)';
  const foot=propFoot(`${PROP_ART[p.kind]}-${p.broken?'broken':'intact'}`)??[img.width/2,img.height*.75];
  ctx.drawImage(img,-foot[0],-foot[1]);ctx.restore();return;
 }
 ctx.save();ctx.translate(x+(p.flash?Math.sin(p.flash)*3:0),y);ctx.scale(s,s);
 if(p.broken){
  ctx.fillStyle=p.kind==='bag'?'#1c1a22':'#6a4a30';
  ctx.fillRect(-26,-6,22,6);ctx.save();ctx.rotate(.4);ctx.fillRect(2,-10,24,6);ctx.restore();ctx.fillRect(-6,-4,18,4);
 }else if(p.kind==='crate'){
  ctx.fillStyle='#7a5636';ctx.fillRect(-26,-46,52,46);ctx.strokeStyle='#4a3020';ctx.lineWidth=3;ctx.strokeRect(-26,-46,52,46);
  ctx.beginPath();ctx.moveTo(-26,-46);ctx.lineTo(26,0);ctx.moveTo(26,-46);ctx.lineTo(-26,0);ctx.stroke();
 }else if(p.kind==='bag'){
  const g=ctx.createRadialGradient(-8,-30,4,0,-22,32);g.addColorStop(0,'#4a4656');g.addColorStop(1,'#14121a');
  ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,-22,26,23,0,0,Math.PI*2);ctx.fill();ctx.fillRect(-5,-52,10,10);
 }else{
  for(const [bx,c] of [[-14,'#3a6a4a'],[0,'#6a3a2a'],[14,'#3a6a4a']]){ctx.fillStyle=c;ctx.fillRect(bx-5,-40,10,40);ctx.fillRect(bx-2,-50,4,12);}
 }
 ctx.restore();
}

function paintPickup(ctx,p,x,y,t){
 const bob=Math.sin(t/200+x)*3-6;
 if(PAINTED){ctx.save();ctx.translate(x,y+bob);ctx.scale(1.2,1.2);pickup2d(ctx,p.kind);ctx.restore();return;}
 const img=pickupSprite(p);
 if(img){ctx.save();ctx.translate(x,y+bob);ctx.scale(PICKUP_K,PICKUP_K);ctx.drawImage(img,-PICKUP_FOOT[0],-PICKUP_FOOT[1]);ctx.restore();return;}
 ctx.save();ctx.translate(x,y+bob);
 if(p.kind==='milk'){
  ctx.fillStyle='#f4f2ea';ctx.beginPath();ctx.roundRect(-8,-30,16,30,4);ctx.fill();
  ctx.fillStyle='#3a6ac4';ctx.fillRect(-7,-34,14,6);ctx.fillStyle='#3a6ac4';ctx.font='bold 9px sans-serif';ctx.textAlign='center';ctx.fillText('牛',0,-10);
 }else{
  const g=ctx.createRadialGradient(-2,-12,1,0,-10,9);g.addColorStop(0,'#f0b070');g.addColorStop(1,'#a0582a');
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,-10,9,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#6a3a1a';ctx.lineWidth=1;ctx.beginPath();ctx.arc(0,-10,5,0,Math.PI*2);ctx.stroke();
 }
 ctx.restore();
}

function paintShot(ctx,sh,x,y,t){
 if(PAINTED){
  // dot's fox-fire loop: it leaves the lantern's mouth (the spit cel has none drawn) and sinks to
  // the height the battle tests it at; the fox's ring flares out from its body
  const age=sh.maxLife-sh.life,fire=enemyAnim('kitsunebi','loop');
  const s=depthScale(sh.z),dir=Math.sign(sh.vx)||1;
  if(fire){
   const src=sh.src&&baseKind(sh.src)==='chochin'?ENEMY_KINDS[sh.src]:null;
   const mouth=src?131*HERO_K*s*enemyScale('chouchin')*(src.scale??1):sh.y*s;
   const p=Math.min(1,age/220),fy=y-(mouth+(sh.y*s-mouth)*p*p);
   const kf=HERO_K*s*1.15*(sh.r/14)*(age<90?.5+age/180:1);
   ctx.save();ctx.globalCompositeOperation='lighter';
   const g=ctx.createRadialGradient(x,fy,1,x,fy,sh.r*2.6);g.addColorStop(0,'rgba(200,170,255,.45)');g.addColorStop(1,'rgba(150,110,240,0)');
   ctx.fillStyle=g;ctx.fillRect(x-sh.r*2.6,fy-sh.r*2.6,sh.r*5.2,sh.r*5.2);ctx.restore();
   drawFrame(ctx,playAt(fire,t+sh.x),x,fy+134*kf,{face:dir,k:kf});
   return;
  }
  const fy=y-sh.y,fl=1+Math.sin(t/50)*.1;if(age<160)return;
  ctx.save();ctx.globalCompositeOperation='lighter';
  const g=ctx.createRadialGradient(x,fy,1,x,fy,sh.r*2.4*fl);g.addColorStop(0,'rgba(220,200,255,.7)');g.addColorStop(1,'rgba(150,110,240,0)');
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,fy,sh.r*2.4*fl,0,Math.PI*2);ctx.fill();ctx.restore();
  ctx.save();ctx.translate(x,fy);ctx.scale(dir,1);
  ctx.beginPath();ctx.moveTo(10,0);ctx.bezierCurveTo(10,9,-6,11,-10,3);ctx.quadraticCurveTo(-22,-2+Math.sin(t/60)*4,-30,-8);ctx.quadraticCurveTo(-16,-6,-12,-10);ctx.bezierCurveTo(-6,-14,10,-10,10,0);ctx.closePath();
  ctx.fillStyle='#b9a2f2';ctx.fill();ctx.strokeStyle='#5a4290';ctx.lineWidth=1.8;ctx.stroke();
  ctx.fillStyle='#f2ecff';ctx.beginPath();ctx.ellipse(2,-1,5,4,0,0,Math.PI*2);ctx.fill();
  ctx.restore();return;
 }
 if(drawFrame(ctx,playAt(enemyAnim('kitsunebi','loop'),t),x,y,{face:Math.sign(sh.vx)||1,k:HERO_K}))return;
 const fy=y-sh.y,fl=1+Math.sin(t/40)*.15;
 ctx.save();ctx.globalCompositeOperation='lighter';
 const g=ctx.createRadialGradient(x,fy,1,x,fy,sh.r*2.2*fl);
 g.addColorStop(0,'rgba(230,250,255,1)');g.addColorStop(.35,'rgba(120,200,255,.8)');g.addColorStop(1,'rgba(60,90,255,0)');
 ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,fy,sh.r*2.2*fl,0,Math.PI*2);ctx.fill();
 ctx.restore();
}

// The crossing: lights and bell before, then a phantom train rushes out of the screen.
function paintTrain(ctx,b,cam,t){
 const cx=CROSSING.x-cam;if(cx<-400||cx>VIEW_W+400)return;
 const st=trainState(b);
 if(st.phase==='warn'||st.phase==='pass'){
  const on=Math.floor(t/260)%2;
  ctx.save();ctx.globalCompositeOperation='lighter';
  for(const [sx,side] of [[cx-122,0],[cx+132,1]])for(const d of [-13,13]){
   if((d<0)===(on===side))continue;
   const g=ctx.createRadialGradient(sx+d,156,2,sx+d,156,40);g.addColorStop(0,'rgba(255,90,70,.9)');g.addColorStop(1,'rgba(255,60,40,0)');
   ctx.fillStyle=g;ctx.fillRect(sx+d-40,116,80,80);
  }
  // the band on the ground that is about to be hit
  const a=st.phase==='warn'?.12+.1*on:.25;
  ctx.fillStyle=`rgba(255,80,70,${a})`;ctx.beginPath();
  ctx.moveTo(cx-CROSSING.half,FLOOR_TOP+8);ctx.lineTo(cx+CROSSING.half,FLOOR_TOP+8);ctx.lineTo(cx+CROSSING.half+60,VIEW_H);ctx.lineTo(cx-CROSSING.half+40,VIEW_H);ctx.closePath();ctx.fill();
  ctx.restore();
 }
 if(st.phase!=='pass')return;
 const p=st.p,fade=Math.min(1,p*6,(1-p)*5);
 ctx.save();ctx.globalAlpha=fade*.92;
 // the body streams toward the viewer along the rails; windows smear past
 const top=FLOOR_TOP-150,bot=VIEW_H+40;
 const L=y=>cx-80-(y-top)/(bot-top)*30,R=y=>cx+80+(y-top)/(bot-top)*90;
 const g=ctx.createLinearGradient(0,top,0,bot);g.addColorStop(0,'rgba(120,100,190,.75)');g.addColorStop(1,'rgba(220,210,255,.9)');
 ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(L(top),top);ctx.lineTo(R(top),top);ctx.lineTo(R(bot),bot);ctx.lineTo(L(bot),bot);ctx.closePath();ctx.fill();
 ctx.strokeStyle='#3d2833';ctx.lineWidth=2.4;ctx.stroke();
 ctx.save();ctx.clip();
 for(let i=0;i<14;i++){
  const y=top+((i*46+t*1.6)%(bot-top+46))-30,w=(R(y)-L(y));
  ctx.fillStyle='rgba(255,240,200,.85)';ctx.fillRect(L(y)+w*.12,y,w*.3,10+(y-top)*.04);ctx.fillRect(L(y)+w*.58,y,w*.3,10+(y-top)*.04);
 }
 ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=2;
 for(let i=0;i<10;i++){const x=cx-70+i*16,y=(t*2+i*97)%(bot-top)+top;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+(x-cx)*.15,y+60);ctx.stroke();}
 ctx.restore();
 // its face, low and bright, on the way out
 const fy=FLOOR_TOP+20+p*(VIEW_H-FLOOR_TOP+60),fw=(R(fy)-L(fy));
 ctx.globalCompositeOperation='lighter';
 for(const d of [.25,.75]){const lx=L(fy)+fw*d,g2=ctx.createRadialGradient(lx,fy,2,lx,fy,60);g2.addColorStop(0,'rgba(255,250,220,.95)');g2.addColorStop(1,'rgba(255,240,200,0)');ctx.fillStyle=g2;ctx.fillRect(lx-60,fy-60,120,120);}
 ctx.restore();
}

function paintSpark(ctx,f,x,y){
 const p=f.t/f.life,r=10+p*26;
 ctx.save();ctx.globalCompositeOperation='lighter';ctx.strokeStyle=`rgba(255,240,200,${1-p})`;ctx.lineWidth=3*(1-p)+1;
 for(let i=0;i<8;i++){const a=i/8*Math.PI*2+.3;ctx.beginPath();ctx.moveTo(x+Math.cos(a)*r*.4,y+Math.sin(a)*r*.4);ctx.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);ctx.stroke();}
 ctx.restore();
}

// ---------- dot's one-shot effects (?hero=2d) ----------
// Read from the battle's events and state each frame; purely visual, never touches combat.
const vfx=[];
const seen={swing:null,n:0,landed:new WeakSet(),restored:new WeakSet()};
const SWING_FX={combo:['sweep-horizontal','sweep-rise','umbrella-pop'],dash:'sweep-horizontal',counter:'umbrella-pop'};
function addVfx(id,t,o){const a=vfxAnim(id);if(a)vfx.push({id,a,start:t,...o});}
function updateVfx(b,t){
 if(!PAINTED)return;
 const h=b.hero;
 // umbrella trails: once per swing, when its hit box goes live; the spin gets one per turn
 for(const ev of b.events)if(ev.type==='swing'||ev.type==='spin')seen.n++;
 const box=swingBox(h);
 const key=box?`${seen.n}:${box.wave}`:null;
 if(box&&key!==seen.swing){
  seen.swing=key;
  if(h.state==='spin')addVfx('sweep-horizontal',t,{follow:h,face:box.wave%2?-h.face:h.face,layer:1,k:1.15});
  else addVfx(h.move==='combo'?SWING_FX.combo[h.combo]:SWING_FX[h.move]??'sweep-horizontal',t,{follow:h,face:h.face,layer:1,k:h.move==='counter'?1.15:1});
 }
 for(const ev of b.events){
  if(ev.type==='enemy-hit'){
   const e=b.enemies.find(o=>o.id===ev.id);if(!e)continue;
   const k=ENEMY_KINDS[e.kind],dir=Math.sign(h.x-e.x)||1;
   addVfx('shadow-impact',t,{x:e.x+dir*k.width*.3,z:e.z,y:(e.y||0)+(k.float??0)*.6+k.height*(k.scale??1)*.55,face:1,layer:2,k:k.boss?1.6:1.25});
  }
  else if(ev.type==='dodge')addVfx('dodge-wisp',t,{x:h.x,z:h.z,face:Math.sign(h.vx)||h.face,layer:-1});
 }
 // dust where a body hits the ground
 const land=(a,on,scale)=>{if(!on){seen.landed.delete(a);return;}if(seen.landed.has(a))return;seen.landed.add(a);addVfx('landing-dust',t,{x:a.x,z:a.z,face:1,layer:1,k:scale});};
 land(h,(h.state==='knocked'||h.state==='down')&&h.timer>=200,1);
 for(const e of b.enemies){
  const k=ENEMY_KINDS[e.kind];
  if(baseKind(e.kind)!=='chochin')land(e,e.state==='down'&&e.timer>=250,(k.scale??1)*(k.boss?1.4:1));
  // the fox turns white: sparks as the colour comes back
  if(k.boss&&e.state==='vanish'&&e.timer>=k.vanishMs*.36&&!seen.restored.has(e)){
   seen.restored.add(e);addVfx('fox-restored-sparks',t,{follow:e,face:e.face,layer:1,k:enemyScale('bakegitsune')*(k.scale??1)});
  }
 }
 for(let i=vfx.length-1;i>=0;i--){const v=vfx[i],total=v.a.frames.reduce((s,f)=>s+f.ms,0);if(t-v.start>=total||t<v.start)vfx.splice(i,1);}
}
function paintVfx(ctx,v,cam,t){
 const a=v.follow??v,x=a.x-cam,s=depthScale(a.z),fr=playAt(v.a,t-v.start);
 drawFrame(ctx,fr,x,groundY(a.z)-(v.y??0)*s,{face:v.face,k:HERO_K*s*(v.k??1),anchor:v.a.anchor});
}

// ---------- frame ----------
export function paintBattle(ctx,b,t,ui={}){
 const {sky,street}=backgroundLayers();
 const shake=b.shake?[(Math.random()-.5)*b.shake,(Math.random()-.5)*b.shake]:[0,0];
 const cam=Math.round(b.camera);
 ctx.save();ctx.translate(...shake);
 ctx.drawImage(sky,-(cam*.25)%(sky.width-VIEW_W),0);
 ctx.drawImage(street,cam,0,VIEW_W,VIEW_H,0,0,VIEW_W,VIEW_H);
 // lanterns breathe
 ctx.save();ctx.globalCompositeOperation='lighter';
 for(const [lx,ly] of LANTERN_ROWS){
  const x=lx-cam;if(x<-40||x>VIEW_W+40)continue;
  const a=.22+.08*Math.sin(t/300+lx*.07);
  const g=ctx.createRadialGradient(x,ly+4,2,x,ly+4,34);g.addColorStop(0,`rgba(255,150,90,${a})`);g.addColorStop(1,'rgba(255,120,60,0)');
  ctx.fillStyle=g;ctx.fillRect(x-34,ly-30,68,68);
 }
 ctx.restore();
 // the broken vending machines hum violet
 ctx.save();ctx.globalCompositeOperation='lighter';
 for(const vx of VENDING){
  const x=vx-cam;if(x<-120||x>VIEW_W+120)continue;
  const flick=Math.sin(t/90+vx)>.93?.05:.2+.06*Math.sin(t/500+vx);
  const g=ctx.createRadialGradient(x,FLOOR_TOP-60,4,x,FLOOR_TOP-40,120);g.addColorStop(0,`rgba(200,110,255,${flick})`);g.addColorStop(1,'rgba(160,80,255,0)');
  ctx.fillStyle=g;ctx.fillRect(x-120,FLOOR_TOP-170,240,260);
 }
 ctx.restore();
 // a wall of mist at the gate while the section is shut
 if(b.locked){
  const gx=SECTIONS[b.section].gate-cam;
  if(gx<VIEW_W+30){
   const g=ctx.createLinearGradient(gx-60,0,gx+10,0);g.addColorStop(0,'rgba(120,80,180,0)');g.addColorStop(1,`rgba(140,90,200,${.45+.1*Math.sin(t/200)})`);
   ctx.fillStyle=g;ctx.fillRect(gx-60,FLOOR_TOP-40,80,VIEW_H-FLOOR_TOP+40);
  }
 }
 // everything on the ground, back to front
 const items=[];
 for(const p of b.props)items.push([p.z,()=>{shadow(ctx,p.x-cam,p.z,24,.3);paintProp(ctx,p,p.x-cam,groundY(p.z),depthScale(p.z));}]);
 for(const p of b.pickups)items.push([p.z,()=>{shadow(ctx,p.x-cam,p.z,10,.3);paintPickup(ctx,p,p.x-cam,groundY(p.z),t);}]);
 updateVfx(b,t);
 for(const v of vfx)if(v.layer<2)items.push([(v.follow??v).z+v.layer*.02,()=>paintVfx(ctx,v,cam,t)]);
 for(const e of b.enemies){
  const x=e.x-cam,y=groundY(e.z),s=depthScale(e.z),k=ENEMY_KINDS[e.kind];
  items.push([e.z,()=>{
   const bk=baseKind(e.kind);
   shadow(ctx,x,e.z,k.width*.9*s,bk==='chochin'?.25:.42);
   if(paintEnemySprite(ctx,e,x,y,s,t)){}
   else if(bk==='kage')paintKage(ctx,e,x,y,s,t);else if(bk==='chochin')paintChochin(ctx,e,x,y,s,t);else paintKitsune(ctx,e,x,y,s,t);
   if(!k.boss&&e.maxHp>=3&&e.hp<e.maxHp&&e.state!=='vanish'){
    const w=Math.min(90,e.maxHp*8),top=y-((k.float??0)+k.height*(k.scale??1))*s-14;
    ctx.fillStyle='rgba(16,10,28,.7)';ctx.fillRect(x-w/2-2,top-2,w+4,7);ctx.fillStyle='#e8533e';ctx.fillRect(x-w/2,top,w*e.hp/e.maxHp,3);
   }
  }]);
 }
 items.push([b.hero.z+.01,()=>paintHero(ctx,b,cam,t)]);
 for(const sh of b.shots)items.push([sh.z,()=>{shadow(ctx,sh.x-cam,sh.z,10,.2);paintShot(ctx,sh,sh.x-cam,groundY(sh.z),t);}]);
 items.sort((a,c)=>a[0]-c[0]);
 for(const [,draw] of items)draw();
 // dot's impact replaces the line sparks on enemy hits; parried shots keep theirs
 for(const f of b.fx)if(!(PAINTED&&vfxAnim('shadow-impact')&&f.big!==undefined))paintSpark(ctx,f,f.x-cam,groundY(f.z)-f.y);
 for(const v of vfx)if(v.layer>=2)paintVfx(ctx,v,cam,t);
 paintTrain(ctx,b,cam,t);
 paintAtmosphere(ctx,cam,t);
 paintForeground(ctx,cam,[b.hero,...b.enemies].map(a=>a.x-cam));
 // dusk vignette
 const v=ctx.createRadialGradient(VIEW_W/2,VIEW_H*.55,VIEW_H*.3,VIEW_W/2,VIEW_H*.55,VIEW_H*.95);
 v.addColorStop(0,'rgba(20,10,40,0)');v.addColorStop(1,`rgba(20,10,40,${PAINTED?.35:.55})`);ctx.fillStyle=v;ctx.fillRect(-20,-20,VIEW_W+40,VIEW_H+40);
 // after a perfect dodge: the world goes cold and still
 if(b.slow>0){
  const a=Math.min(1,b.slow/200)*.32;
  ctx.fillStyle=`rgba(80,90,200,${a})`;ctx.fillRect(-20,-20,VIEW_W+40,VIEW_H+40);
 }
 ctx.restore();
 paintHud(ctx,b,t,ui);
}

function heart(ctx,x,y,full){
 ctx.save();ctx.translate(x,y);
 ctx.fillStyle=full?'#e8533e':'rgba(255,255,255,.14)';ctx.strokeStyle='rgba(20,10,20,.7)';ctx.lineWidth=2;
 ctx.beginPath();ctx.moveTo(0,6);ctx.bezierCurveTo(-14,-4,-8,-14,0,-6);ctx.bezierCurveTo(8,-14,14,-4,0,6);ctx.fill();ctx.stroke();
 if(full){ctx.fillStyle='rgba(255,255,255,.5)';ctx.beginPath();ctx.ellipse(-4,-6,2.5,1.6,-.6,0,Math.PI*2);ctx.fill();}
 ctx.restore();
}

function paintHud(ctx,b,t,ui){
 const h=b.hero,F='"Hiragino Maru Gothic ProN",sans-serif',M='"Hiragino Mincho ProN",serif',full=h.spirit>=HERO.spin.cost;
 ctx.save();
 ctx.textBaseline='middle';
 // health, yen, spirit
 ctx.fillStyle='rgba(16,10,28,.55)';ctx.beginPath();ctx.roundRect(14,12,228,full?84:62,12);ctx.fill();
 for(let i=0;i<HERO.hp;i++)heart(ctx,36+i*24,31,i<h.hp);
 ctx.fillStyle='#f4e6c8';ctx.font=`bold 15px ${F}`;ctx.textAlign='left';
 ctx.fillText(`${b.yen}円`,36+HERO.hp*24,31);
 const gw=170;
 ctx.fillStyle='#c9b8ff';ctx.font=`bold 12px ${F}`;ctx.fillText('霊',26,57);
 ctx.fillStyle='#2e2440';ctx.beginPath();ctx.roundRect(44,52,gw,10,5);ctx.fill();
 const sg=ctx.createLinearGradient(44,0,44+gw,0);sg.addColorStop(0,'#8a6ad8');sg.addColorStop(1,full?'#f2e8ff':'#c4a8ff');
 ctx.fillStyle=sg;ctx.beginPath();ctx.roundRect(44,52,Math.max(4,gw*h.spirit/100),10,5);ctx.fill();
 if(full){
  ctx.save();ctx.globalCompositeOperation='lighter';ctx.fillStyle=`rgba(200,170,255,${.25+.2*Math.sin(t/120)})`;ctx.beginPath();ctx.roundRect(40,48,gw+8,18,8);ctx.fill();ctx.restore();
  ctx.fillStyle='#f2e8ff';ctx.font=`bold 12px ${F}`;ctx.fillText('L：傘まわし',44,79);
 }
 // where you are on the stage
 const mx=VIEW_W/2-170,mw=340,my=24;
 ctx.fillStyle='rgba(16,10,28,.5)';ctx.beginPath();ctx.roundRect(mx-12,my-14,mw+24,34,10);ctx.fill();
 for(const z of ZONES){
  const x0=mx+z.from/ALLEY.length*mw,x1=mx+z.to/ALLEY.length*mw,here=h.x>=z.from&&h.x<z.to;
  ctx.fillStyle=here?'#e8b46a':'rgba(244,230,200,.28)';ctx.fillRect(x0+1,my-2,x1-x0-2,4);
  if(here){ctx.fillStyle='#f4e6c8';ctx.font=`bold 11px ${F}`;ctx.textAlign='center';ctx.fillText(z.name,(x0+x1)/2,my+12);}
 }
 const hx=mx+h.x/ALLEY.length*mw;
 ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(hx,my,4.5,0,Math.PI*2);ctx.fill();
 ctx.fillStyle='#e8533e';ctx.beginPath();ctx.moveTo(mx+mw-4,my-8);ctx.lineTo(mx+mw+4,my-8);ctx.lineTo(mx+mw,my-1);ctx.closePath();ctx.fill();
 // boss
 const boss=b.enemies.find(e=>ENEMY_KINDS[e.kind].boss&&e.state!=='vanish');
 if(boss){
  const w=420,x=VIEW_W/2-w/2,y=VIEW_H-78;
  ctx.fillStyle='rgba(16,10,28,.7)';ctx.beginPath();ctx.roundRect(x-10,y-24,w+20,40,10);ctx.fill();
  ctx.fillStyle='#f4e6c8';ctx.font=`bold 13px ${F}`;ctx.textAlign='left';ctx.fillText(ENEMY_KINDS[boss.kind].label+(boss.rage?'（怒）':''),x,y-10);
  ctx.fillStyle='#3a2a44';ctx.fillRect(x,y+2,w,8);ctx.fillStyle=boss.rage?'#ff7a4a':'#e8533e';ctx.fillRect(x,y+2,w*Math.max(0,boss.hp)/boss.maxHp,8);
 }
 // chain
 if(b.chain.n>=2){
  const a=Math.min(1,b.chain.timer/400),pop=1+Math.max(0,1-(HERO.chainMs-b.chain.timer)/120)*.35;
  ctx.save();ctx.globalAlpha=a;ctx.translate(VIEW_W-70,VIEW_H*.36);ctx.scale(pop,pop);ctx.textAlign='right';
  ctx.font=`bold 44px ${F}`;ctx.lineWidth=6;ctx.strokeStyle='rgba(30,16,40,.85)';ctx.strokeText(b.chain.n,0,0);
  ctx.fillStyle=b.chain.n>=20?'#ffd36a':b.chain.n>=10?'#ffb08a':'#f4e6c8';ctx.fillText(b.chain.n,0,0);
  ctx.font=`bold 16px ${F}`;ctx.lineWidth=4;ctx.strokeText('連撃',0,30);ctx.fillText('連撃',0,30);
  ctx.restore();
 }
 // perfect dodge
 if(b.slow>0||h.counter>0){
  const a=Math.min(1,(b.slow+h.counter)/300);
  ctx.save();ctx.globalAlpha=a;ctx.textAlign='center';
  if(b.slow>0){ctx.font=`bold 40px ${M}`;ctx.lineWidth=6;ctx.strokeStyle='rgba(20,16,60,.8)';ctx.strokeText('見切り',VIEW_W/2,VIEW_H*.3);ctx.fillStyle='#e8e0ff';ctx.fillText('見切り',VIEW_W/2,VIEW_H*.3);}
  if(h.counter>0&&h.state!=='attack'){ctx.font=`bold 16px ${F}`;ctx.fillStyle='#f2e8ff';ctx.fillText('J で返し',VIEW_W/2,VIEW_H*.3+36);}
  ctx.restore();
 }
 if(!b.locked&&b.phase==='play'&&b.section<SECTIONS.length-1&&b.section>=0&&Math.floor(t/400)%2){
  ctx.fillStyle='rgba(255,230,180,.9)';ctx.font=`bold 28px ${F}`;ctx.textAlign='right';ctx.fillText('すすめ ▶',VIEW_W-28,VIEW_H*.42);
 }
 if(ui.banner){
  const a=Math.min(1,ui.banner.left/400,(ui.banner.total-ui.banner.left)/300);
  ctx.globalAlpha=Math.max(0,a);
  ctx.fillStyle='rgba(16,10,28,.6)';ctx.fillRect(0,VIEW_H*.2-30,VIEW_W,60);
  ctx.fillStyle='#f4e6c8';ctx.font=`bold 26px ${M}`;ctx.textAlign='center';ctx.fillText(ui.banner.text,VIEW_W/2,VIEW_H*.2);
  ctx.globalAlpha=1;
 }
 if(b.phase==='lost'){
  ctx.fillStyle='rgba(10,6,20,.62)';ctx.fillRect(0,0,VIEW_W,VIEW_H);
  ctx.fillStyle='#f4e6c8';ctx.textAlign='center';
  ctx.font=`bold 30px ${M}`;ctx.fillText('目の前が、すうっと暗くなった……',VIEW_W/2,VIEW_H*.42);
  ctx.font=`16px ${F}`;ctx.fillText(`R で「${SECTIONS[Math.max(0,b.section)].title}」からもう一度 ／ Esc で町へ戻る`,VIEW_W/2,VIEW_H*.42+46);
 }
 if(b.phase==='won')paintResult(ctx,b,t,F,M);
 ctx.restore();
}
function paintResult(ctx,b,t,F,M){
 const st=b.stats,mmss=ms=>`${Math.floor(ms/60000)}:${String(Math.floor(ms/1000)%60).padStart(2,'0')}`;
 ctx.fillStyle='rgba(10,6,20,.7)';ctx.fillRect(0,0,VIEW_W,VIEW_H);
 ctx.textAlign='center';ctx.fillStyle='#f4e6c8';
 ctx.font=`bold 26px ${M}`;ctx.fillText('白いきつねが、こちらを見て小さくうなずいた。',VIEW_W/2,VIEW_H*.2);
 const rows=[['かかった時間',mmss(st.time)],['いちばん長い連撃',`${st.maxChain} 連`],['見切り',`${st.perfect} 回`],['受けた傷',`${st.hurt}`],['払った影',`${st.kills}`],['拾った小銭',`${b.yen}円`]];
 ctx.font=`16px ${F}`;
 rows.forEach(([k,v],i)=>{const y=VIEW_H*.34+i*30;ctx.textAlign='right';ctx.fillStyle='rgba(244,230,200,.75)';ctx.fillText(k,VIEW_W/2-20,y);ctx.textAlign='left';ctx.fillStyle='#f4e6c8';ctx.fillText(v,VIEW_W/2+20,y);});
 const rank=b.rank??'C',col={S:'#ffd36a',A:'#ffb08a',B:'#c9b8ff',C:'#b8c0d0'}[rank];
 ctx.save();ctx.translate(VIEW_W*.78,VIEW_H*.5);const sc=1+.04*Math.sin(t/300);ctx.scale(sc,sc);
 ctx.font=`bold 120px ${M}`;ctx.textAlign='center';ctx.lineWidth=8;ctx.strokeStyle='rgba(30,16,40,.9)';ctx.strokeText(rank,0,0);ctx.fillStyle=col;ctx.fillText(rank,0,0);
 ctx.font=`bold 14px ${F}`;ctx.fillStyle='#f4e6c8';ctx.fillText('評価',0,-78);
 ctx.restore();
 ctx.textAlign='center';ctx.font=`16px ${F}`;ctx.fillStyle='#f4e6c8';ctx.fillText('E で鳥居をくぐって町へ戻る',VIEW_W/2,VIEW_H*.8);
}

// ---------- atmosphere and foreground ----------
// Motes drift up through the alley at their own depth (parallax), glowing violet or lantern-orange.
const MOTES=(()=>{const r=seeded(57);return Array.from({length:70},()=>({x:r()*ALLEY.length*1.3,y:r()*VIEW_H,d:.5+r()*.9,sp:6+r()*14,ph:r()*6.28,warm:r()<.35,size:1+r()*2.2}));})();
function paintAtmosphere(ctx,cam,t){
 const sec=t/1000;
 // low fog along the gutter, two bands sliding apart
 for(const [speed,alpha,y0] of [[14,.16,FLOOR_TOP-6],[-9,.12,FLOOR_TOP+40]]){
  const off=((sec*speed-cam*.9)%480+480)%480;
  for(let x=-480+off;x<VIEW_W+480;x+=480){
   const g=ctx.createRadialGradient(x,y0+18,10,x,y0+18,260);g.addColorStop(0,`rgba(170,140,220,${alpha})`);g.addColorStop(1,'rgba(170,140,220,0)');
   ctx.fillStyle=g;ctx.save();ctx.translate(0,y0+18);ctx.scale(1,.22);ctx.translate(0,-(y0+18));ctx.fillRect(x-260,y0-240,520,520);ctx.restore();
  }
 }
 ctx.save();ctx.globalCompositeOperation='lighter';
 for(const m of MOTES){
  const span=VIEW_W+80;
  const x=((m.x-cam*m.d+Math.sin(sec*.6+m.ph)*14)%span+span)%span-40;
  const y=((m.y-sec*m.sp)%VIEW_H+VIEW_H)%VIEW_H;
  const a=(.35+.35*Math.sin(sec*2+m.ph))*m.d;
  ctx.fillStyle=m.warm?`rgba(255,170,110,${a})`:`rgba(190,150,255,${a})`;
  ctx.beginPath();ctx.arc(x,y,m.size*m.d,0,Math.PI*2);ctx.fill();
 }
 ctx.restore();
}
// Near-kerb silhouettes that pass in front of the fight, faster than the street.
// Anything standing behind a piece makes it see-through, so the fight is never hidden.
const foreFade=new Map();
function paintForeground(ctx,cam,actors=[]){
 for(const [fx,kind] of FORE){
  const x=fx-cam*FORE_PARALLAX;if(x<-200||x>VIEW_W+200)continue;
  const hidden=actors.some(a=>Math.abs(a-x)<(kind==='stone'?110:kind==='torii'?70:40));
  const fade=foreFade.get(fx)??1,want=hidden?.3:1,now=fade+(want-fade)*.18;foreFade.set(fx,now);
  ctx.save();ctx.globalAlpha=now;
  if(PAINTED){if(kind==='stone')foreStone2d(ctx,x,VIEW_H);else if(kind==='torii')foreTorii2d(ctx,x,VIEW_H);else if(kind==='pillar')forePillar2d(ctx,x,VIEW_H);else forePole2d(ctx,x,VIEW_H);}
  else if(kind==='stone'){
   if(!stamp(ctx,'mossy-stone-lantern',x,VIEW_H+120,1.5,{filter:'brightness(.22) saturate(.5) blur(2px)',alpha:.96})){
    ctx.fillStyle='#0c0914';ctx.fillRect(x-30,VIEW_H-150,60,150);
   }
  }else{
   ctx.fillStyle='#0b0812';ctx.fillRect(x-14,-10,28,VIEW_H+20);
   ctx.fillRect(x-60,40,120,10);
   ctx.strokeStyle='rgba(11,8,18,.9)';ctx.lineWidth=3;
   ctx.beginPath();ctx.moveTo(x-60,46);ctx.quadraticCurveTo(x-260,110,x-520,40);ctx.moveTo(x+60,46);ctx.quadraticCurveTo(x+260,110,x+520,40);ctx.stroke();
  }
  ctx.restore();
 }
}
