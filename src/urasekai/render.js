// 裏世界の路地: drawing. Everything is dot's soft-anime 2D art: the hero pack (public/art/hero-2d),
// the enemies and effects (public/art/urasekai), over the painted street from painted-bg.js.
import {ALLEY,HERO,ENEMY_KINDS,SECTIONS,ZONES,CROSSING,swingBox,seeded,trainState,baseKind,zoneAt} from './combat.js';
import {paintSky2d,paintStreet2d,foreStone2d,forePole2d,foreTorii2d,forePillar2d,prop2d,pickup2d} from './painted-bg.js';
import {loadSprites,heroAnim,enemyAnim,enemyScale,vfxAnim,trainArt,playAt,stretchAt,phasedAt,drawFrame,HERO_K} from './sprites.js';

export const VIEW_W=ALLEY.view,VIEW_H=540;
const FLOOR_TOP=300,FLOOR_K=1.25;
export const groundY=z=>FLOOR_TOP+z*FLOOR_K;
const depthScale=z=>.88+z/ALLEY.depth*.16;

const VENDING=[1040,2290,4330],BACK_STONES=[ALLEY.length-950,ALLEY.length-160],DOORS=[];
// foreground pieces near the kerb, drawn over everything with parallax
const FORE_PARALLAX=1.3;
// Near-kerb pieces per zone, given at the street x where they should pass mid-screen.
const foreAt=wx=>ALLEY.view/2+FORE_PARALLAX*(wx-ALLEY.view/2);
const FORE=[[700,'stone'],[1480,'pole'],[1900,'stone'],[2500,'pole'],[3420,'pole'],
 ...[3900,4500,5100,5700].map(x=>[x,'pillar']),
 ...Array.from({length:11},(_,i)=>[6260+i*200+(i%3)*30,'torii']),
 [8700,'stone'],[9200,'stone']].map(([x,k])=>[foreAt(x),k]);
export function preloadUrasekai(){loadSprites();}

// ---------- background ----------
const LANTERN_ROWS=[];      // [x,y] of every lantern, for the flicker pass
const POLES=[];
let layers=null;
export function backgroundLayers(){
 if(!layers)layers={sky:paintSky2d(1400,VIEW_H,FLOOR_TOP),street:paintStreet2d({w:ALLEY.length+40,H:VIEW_H,FT:FLOOR_TOP,
  out:{lanterns:LANTERN_ROWS,poles:POLES,doors:DOORS},vending:VENDING,stones:BACK_STONES,zones:ZONES,crossingX:CROSSING.x})};
 return layers;
}

// ---------- characters ----------
function shadow(ctx,x,z,r,alpha=.42){
 ctx.fillStyle=`rgba(8,4,16,${alpha})`;ctx.beginPath();ctx.ellipse(x,groundY(z)+2,r,r*.28,0,0,Math.PI*2);ctx.fill();
}

// dot's action frames, timed to the battle states.
let idleSince=null,calm=true;
function heroFrame(h,t){
 if(h.state!=='idle'||!calm)idleSince=null;
 switch(h.state){
  case 'walk':return Math.abs(h.vx)<1?playAt(heroAnim('walk'),h.walk):playAt(heroAnim('run'),h.walk);
  case 'idle':{
   // after 3 s of standing still, hug the umbrella once, then every 7 s
   const hug=heroAnim('idle-umbrella-hug');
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
 const p=enemyPose2d(e,t),sc=k.scale??1;
 const filter=e.flash?'brightness(1.8)':VARIANT[e.kind]??'none';
 return drawFrame(ctx,p.fr,x+p.dx*e.face,y,{face:e.face,k:HERO_K*s*enemyScale(id)*sc,alpha:p.alpha,sx:p.sx,sy:p.sy,rot:p.rot,lift:p.lift,filter});
}

// While an enemy's frames load (the old drawn kage/chochin/kitsune painters are gone),
// a dim silhouette of the right size stands in so the loop never stops.
function paintEnemyStandIn(ctx,e,x,y,s){
 const k=ENEMY_KINDS[e.kind],h=k.height*(k.scale??1)*s,w=k.width*(k.scale??1)*s,lift=(k.float??0)*s;
 ctx.save();ctx.globalAlpha=e.state==='vanish'?.3:.75;ctx.fillStyle='#1b1230';
 ctx.beginPath();ctx.ellipse(x,y-lift-h*.5,w*.6,h*.5,0,0,Math.PI*2);ctx.fill();ctx.restore();
}
function paintHero(ctx,b,cam,t){
 const h=b.hero,x=h.x-cam,y=groundY(h.z),s=depthScale(h.z),f=h.face;
 calm=!b.enemies.some(e=>e.state!=='vanish');
 shadow(ctx,x,h.z,26*s);
 const blink=h.inv>0&&h.state!=='dodge'&&h.state!=='down'&&Math.floor(t/70)%2===0;
 const fr=heroFrame(h,t);
 if(!fr)return;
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

function paintProp(ctx,p,x,y,s){
 ctx.save();ctx.translate(x+(p.flash?Math.sin(p.flash)*3:0),y);ctx.scale(s,s);if(p.flash)ctx.filter='brightness(1.6)';prop2d(ctx,p.kind,p.broken);ctx.restore();
}

function paintPickup(ctx,p,x,y,t){
 const bob=Math.sin(t/200+x)*3-6;
 ctx.save();ctx.translate(x,y+bob);ctx.scale(1.2,1.2);pickup2d(ctx,p.kind);ctx.restore();
}

// dot's fox-fire loop: it leaves the lantern's mouth (the spit cel has none drawn) and sinks to
// the height the battle tests it at; the fox's ring flares out from its body
function paintShot(ctx,sh,x,y,t){
 const fire=enemyAnim('kitsunebi','loop');if(!fire)return;
 const age=sh.maxLife-sh.life,s=depthScale(sh.z),dir=Math.sign(sh.vx)||1;
 const src=sh.src&&baseKind(sh.src)==='chochin'?ENEMY_KINDS[sh.src]:null;
 const mouth=src?131*HERO_K*s*enemyScale('chouchin')*(src.scale??1):sh.y*s;
 const p=Math.min(1,age/220),fy=y-(mouth+(sh.y*s-mouth)*p*p);
 const kf=HERO_K*s*1.15*(sh.r/14)*(age<90?.5+age/180:1);
 ctx.save();ctx.globalCompositeOperation='lighter';
 const g=ctx.createRadialGradient(x,fy,1,x,fy,sh.r*2.6);g.addColorStop(0,'rgba(200,170,255,.45)');g.addColorStop(1,'rgba(150,110,240,0)');
 ctx.fillStyle=g;ctx.fillRect(x-sh.r*2.6,fy-sh.r*2.6,sh.r*5.2,sh.r*5.2);ctx.restore();
 drawFrame(ctx,playAt(fire,t+sh.x),x,fy+134*kf,{face:dir,k:kf});
}

// The crossing, all dot's art: the alarms flash and the barriers drop for the warning, then the
// ghost train comes out of the back along the slanted rails and leaves off the bottom of the screen.
const TRACK={dx:-.436,w0:128,dw:.736,frameX:570};   // painted-bg.js draws the rails the same way
const trackAt=(cx,y)=>({c:cx+TRACK.dx*(y-FLOOR_TOP),w:TRACK.w0+TRACK.dw*(y-FLOOR_TOP)});
function frameAtMs(list,ms){for(const a of list)for(const f of a.frames){if(ms<f.ms)return f;ms-=f.ms;}return null;}
// behind everything: the alarms and barriers on the far kerb
function paintCrossingProps(ctx,b,cam,t){
 const cx=CROSSING.x-cam;if(cx<-400||cx>VIEW_W+400)return;
 const st=trainState(b),live=st.phase!=='idle';
 const alarm=trainArt('crossing-alarm'),bar=trainArt('crossing-barrier');
 if(bar){
  const m=bar.meta,fr=bar.frames.find(f=>f.id===(live?'down':'up'));
  for(const [x,face] of [[cx-200,1],[cx+215,-1]])drawFrame(ctx,fr,x,FLOOR_TOP+6,{face,k:.32,anchor:m.anchor_px});
 }
 if(alarm){
  const m=alarm.meta,since=st.phase==='warn'?st.p*CROSSING.warn:st.phase==='pass'?CROSSING.warn+st.p*CROSSING.pass:0;
  const id=live?m.warning.frames[Math.floor(since/(m.warning.cycle_ms/m.warning.frames.length))%m.warning.frames.length]:'off';
  const fr=alarm.frames.find(f=>f.id===id);
  for(const x of [cx-122,cx+132]){
   drawFrame(ctx,fr,x,FLOOR_TOP+4,{k:.5,anchor:m.anchor_px});
   if(live){
    // a red bloom round the lit lamp
    const lx=x+(id==='left'?-16:16),g=ctx.createRadialGradient(lx,FLOOR_TOP-130,2,lx,FLOOR_TOP-130,46);
    g.addColorStop(0,'rgba(255,120,80,.5)');g.addColorStop(1,'rgba(255,80,60,0)');
    ctx.save();ctx.globalCompositeOperation='lighter';ctx.fillStyle=g;ctx.fillRect(lx-46,FLOOR_TOP-176,92,92);ctx.restore();
   }
  }
 }
}
// over the fight: the band about to be hit, then the train
function paintTrain(ctx,b,cam,t){
 const cx=CROSSING.x-cam;if(cx<-600||cx>VIEW_W+600)return;
 const st=trainState(b);if(st.phase==='idle')return;
 if(st.phase==='warn'||st.p<.85){
  const on=Math.floor((st.phase==='warn'?st.p*CROSSING.warn:0)/425)%2,a=st.phase==='warn'?.1+.08*on:.18;
  const top=trackAt(cx,FLOOR_TOP+8),bot=trackAt(cx,VIEW_H);
  ctx.save();ctx.fillStyle=`rgba(255,80,70,${a})`;ctx.beginPath();
  ctx.moveTo(top.c-top.w/2,FLOOR_TOP+8);ctx.lineTo(top.c+top.w/2,FLOOR_TOP+8);ctx.lineTo(bot.c+bot.w/2,VIEW_H);ctx.lineTo(bot.c-bot.w/2,VIEW_H);ctx.closePath();ctx.fill();ctx.restore();
 }
 if(st.phase!=='pass')return;
 const parts=['front','body','tail'].map(trainArt);if(parts.some(p=>!p))return;
 const fr=frameAtMs(parts,st.p*CROSSING.pass);
 if(fr?.img.complete&&fr.img.naturalWidth)ctx.drawImage(fr.img,cx-TRACK.frameX,0,VIEW_W,VIEW_H);
}

function paintSpark(ctx,f,x,y){
 const p=f.t/f.life,r=10+p*26;
 ctx.save();ctx.globalCompositeOperation='lighter';ctx.strokeStyle=`rgba(255,240,200,${1-p})`;ctx.lineWidth=3*(1-p)+1;
 for(let i=0;i<8;i++){const a=i/8*Math.PI*2+.3;ctx.beginPath();ctx.moveTo(x+Math.cos(a)*r*.4,y+Math.sin(a)*r*.4);ctx.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r);ctx.stroke();}
 ctx.restore();
}

// ---------- dot's one-shot effects ----------
// Read from the battle's events and state each frame; purely visual, never touches combat.
const vfx=[];
const seen={swing:null,n:0,landed:new WeakSet(),restored:new WeakSet()};
const SWING_FX={combo:['sweep-horizontal','sweep-rise','umbrella-pop'],dash:'sweep-horizontal',counter:'umbrella-pop'};
function addVfx(id,t,o){const a=vfxAnim(id);if(a)vfx.push({id,a,start:t,...o});}
function updateVfx(b,t){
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
 if(b.night){ctx.fillStyle='rgba(12,8,40,.32)';ctx.fillRect(0,0,VIEW_W,VIEW_H);} // 夜の裏世界: the dusk has gone deep
 paintCrossingProps(ctx,b,cam,t);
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
   else paintEnemyStandIn(ctx,e,x,y,s); // the frame is still loading: a dim shape, never a crash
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
 for(const f of b.fx)if(!(vfxAnim('shadow-impact')&&f.big!==undefined))paintSpark(ctx,f,f.x-cam,groundY(f.z)-f.y);
 for(const v of vfx)if(v.layer>=2)paintVfx(ctx,v,cam,t);
 paintTrain(ctx,b,cam,t);
 paintAtmosphere(ctx,cam,t);
 paintForeground(ctx,cam,[b.hero,...b.enemies].map(a=>a.x-cam));
 // dusk vignette
 const v=ctx.createRadialGradient(VIEW_W/2,VIEW_H*.55,VIEW_H*.3,VIEW_W/2,VIEW_H*.55,VIEW_H*.95);
 v.addColorStop(0,'rgba(20,10,40,0)');v.addColorStop(1,`rgba(20,10,40,.35)`);ctx.fillStyle=v;ctx.fillRect(-20,-20,VIEW_W+40,VIEW_H+40);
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
 const hearts=h.maxHp??HERO.hp;
 ctx.fillStyle='rgba(16,10,28,.55)';ctx.beginPath();ctx.roundRect(14,12,228+Math.max(0,hearts-HERO.hp)*24,full?84:62,12);ctx.fill();
 if(h.gear?.name){ctx.fillStyle='rgba(244,230,200,.8)';ctx.font=`bold 11px ${F}`;ctx.textAlign='left';ctx.fillText('傘：'+h.gear.name,22,(full?84:62)+24);}
 for(let i=0;i<hearts;i++)heart(ctx,36+i*24,31,i<h.hp);
 ctx.fillStyle='#f4e6c8';ctx.font=`bold 15px ${F}`;ctx.textAlign='left';
 ctx.fillText(`${b.yen}円`,36+hearts*24,31);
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
  if(kind==='stone')foreStone2d(ctx,x,VIEW_H);else if(kind==='torii')foreTorii2d(ctx,x,VIEW_H);else if(kind==='pillar')forePillar2d(ctx,x,VIEW_H);else forePole2d(ctx,x,VIEW_H);
  ctx.restore();
 }
}
