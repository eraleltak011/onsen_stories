// 裏世界の路地: the action rules, with no DOM. A belt-scroll alley: x runs along the alley,
// z is depth into the street (0 = back wall, ALLEY.depth = near kerb), y is height off the ground.
// step(battle, dt, input) advances one frame; render.js only reads the state.

export const ALLEY=Object.freeze({length:3600,depth:170,view:960});

export const HERO=Object.freeze({
 hp:6,speedX:250,speedZ:150,width:30,
 dodge:{ms:340,speed:520,invulnerable:300,cooldown:180},
 hurt:{ms:380,invulnerable:1000,knock:260},
 down:{ms:1100},
 // Three swings of the closed umbrella. `active` is the window [start,end) in ms when it hits.
 combo:[
  {ms:300,active:[90,170],reach:78,depth:30,damage:1,knock:140,link:[150,420]},
  {ms:320,active:[100,180],reach:82,depth:30,damage:1,knock:160,link:[160,440]},
  {ms:460,active:[160,260],reach:104,depth:36,damage:2,knock:420,link:null}
 ]
});

export const ENEMY_KINDS=Object.freeze({
 kage:{label:'かげぼうし',hp:3,speed:105,width:30,height:92,reach:62,depth:26,windup:440,active:130,recover:560,damage:1,
  stunMs:360,weight:1,drop:.35},
 chochin:{label:'ちょうちんおばけ',hp:2,speed:80,width:34,height:70,float:78,keep:280,windup:720,recover:900,damage:1,
  shot:{speed:250,life:2600,radius:14},stunMs:420,weight:.8,drop:.5},
 kitsune:{label:'化けぎつね',hp:24,speed:120,width:64,height:118,reach:96,depth:40,windup:620,active:160,recover:560,damage:2,
  dash:{windup:760,speed:560,ms:520,damage:2},stunMs:240,weight:3,drop:0,boss:true,vanishMs:1100}
});

// Sections of the alley. Reaching `trigger` spawns the wave and shuts the alley at `gate`
// until every enemy in it is gone. Positions are absolute alley x.
export const SECTIONS=Object.freeze([
 {id:'entry',trigger:420,gate:1180,title:'影の溜まる路地',enemies:[['kage',1020,40],['kage',1100,130]]},
 {id:'lanterns',trigger:1300,gate:2060,title:'提灯の下',enemies:[['kage',1980,30],['chochin',2000,110],['kage',1360,150]]},
 {id:'crossing',trigger:2160,gate:2900,title:'止まった踏切',enemies:[['chochin',2840,20],['kage',2860,90],['kage',2200,30],['chochin',2880,150]]},
 {id:'shrine',trigger:3000,gate:ALLEY.length,title:'裏のお稲荷さん',enemies:[['kitsune',3420,90]]}
]);

// Breakable crates and bags. drop: 'milk' heals, 'coin' is ten yen.
export const PROPS=Object.freeze([
 {kind:'crate',x:640,z:12,drop:'coin'},{kind:'bag',x:860,z:150,drop:'milk'},
 {kind:'crate',x:1560,z:10,drop:'coin'},{kind:'bottles',x:1720,z:156,drop:'coin'},
 {kind:'crate',x:2400,z:14,drop:'milk'},{kind:'bag',x:2600,z:150,drop:'coin'}
]);

export function seeded(seed=1){
 let s=seed>>>0||1;
 return ()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296;};
}

const clamp=(v,a,b)=>v<a?a:v>b?b:v;
let nextId=1;

export function makeEnemy(kind,x,z,rng=Math.random){
 const k=ENEMY_KINDS[kind];if(!k)throw Error('unknown enemy '+kind);
 return {id:nextId++,kind,x,z,y:kind==='chochin'?k.float:0,vx:0,vz:0,face:-1,hp:k.hp,maxHp:k.hp,
  state:'enter',timer:0,cool:400+rng()*300,flash:0,hit:new Set()};
}

export function createBattle({seed=7,heroX=160}={}){
 return {
  t:0,rng:seeded(seed),phase:'play',section:-1,locked:false,yen:0,hitstop:0,shake:0,
  hero:{x:heroX,z:95,y:0,vx:0,vz:0,face:1,hp:HERO.hp,state:'idle',timer:0,combo:0,queued:false,inv:0,cool:0,walk:0,flash:0,hit:new Set()},
  enemies:[],shots:[],pickups:[],fx:[],events:[],
  props:PROPS.map((p,i)=>({id:'prop'+i,...p,hp:2,broken:false,flash:0})),
  cleared:new Set(),camera:0
 };
}

function emit(b,type,data={}){b.events.push({type,t:b.t,...data});}

// The right edge the hero can walk to right now.
export function rightLimit(b){
 if(b.locked)return SECTIONS[b.section].gate-HERO.width;
 const next=SECTIONS[b.section+1];
 return next?next.gate-HERO.width:ALLEY.length-HERO.width;
}
// The camera only moves forward, as in a street brawler: what is behind you is behind you.
export function cameraFor(b){
 const want=b.hero.x-ALLEY.view*.4;
 const max=b.locked?SECTIONS[b.section].gate-ALLEY.view:ALLEY.length-ALLEY.view;
 return clamp(Math.max(b.camera,want),0,Math.max(b.camera,max));
}

// Hit box of the current swing, or null when the swing is not live this frame.
export function swingBox(h){
 if(h.state!=='attack')return null;
 const s=HERO.combo[h.combo];
 if(h.timer<s.active[0]||h.timer>=s.active[1])return null;
 const x0=h.face>0?h.x:h.x-s.reach,x1=h.face>0?h.x+s.reach:h.x;
 return {x0,x1,z:h.z,depth:s.depth,swing:s};
}

function hitsBox(box,x,z,width){
 return x+width/2>=box.x0&&x-width/2<=box.x1&&Math.abs(z-box.z)<=box.depth;
}

function hurtHero(b,damage,fromX){
 const h=b.hero;
 if(h.inv>0||h.state==='down'||b.phase!=='play')return false;
 h.hp=Math.max(0,h.hp-damage);h.flash=200;b.shake=Math.max(b.shake,8);b.hitstop=70;
 h.face=fromX>h.x?1:-1;h.vx=-h.face*HERO.hurt.knock;h.vz=0;
 emit(b,'hero-hurt',{hp:h.hp});
 if(h.hp<=0){h.state='down';h.timer=0;h.inv=99999;emit(b,'hero-down');}
 else{h.state='hurt';h.timer=0;h.inv=HERO.hurt.invulnerable;}
 return true;
}

function startSection(b,i){
 const s=SECTIONS[i];b.section=i;b.locked=true;
 for(const [kind,x,z] of s.enemies){const e=makeEnemy(kind,x,z,b.rng);e.face=x>b.hero.x?-1:1;b.enemies.push(e);}
 emit(b,'section',{id:s.id,title:s.title});
}

function updateHero(b,dt,input){
 const h=b.hero,ms=dt*1000;
 h.timer+=ms;h.inv=Math.max(0,h.inv-ms);h.cool=Math.max(0,h.cool-ms);h.flash=Math.max(0,h.flash-ms);
 const mx=clamp(input.mx||0,-1,1),mz=clamp(input.mz||0,-1,1);
 if(h.state==='down'){
  h.vx*=Math.pow(.02,dt);
  if(h.timer>=HERO.down.ms&&b.phase==='play'){b.phase='lost';emit(b,'lost');}
 }else if(h.state==='hurt'){
  h.vx*=Math.pow(.01,dt);
  if(h.timer>=HERO.hurt.ms){h.state='idle';h.timer=0;}
 }else if(h.state==='dodge'){
  if(h.timer>=HERO.dodge.ms){h.state='idle';h.timer=0;h.vx=0;h.vz=0;h.cool=HERO.dodge.cooldown;}
 }else if(h.state==='attack'){
  const s=HERO.combo[h.combo];
  h.vx=0;h.vz=0;
  if(input.attack&&s.link&&h.timer>=s.link[0]-120)h.queued=true;
  if(input.dodge&&h.timer>=s.active[1]){h.state='idle';h.timer=0;}
  else if(h.queued&&s.link&&h.timer>=s.link[0]&&h.timer<s.link[1]){h.combo++;h.timer=0;h.queued=false;h.hit=new Set();emit(b,'swing',{combo:h.combo});}
  else if(h.timer>=s.ms){h.state='idle';h.timer=0;h.combo=0;h.queued=false;}
 }
 if(h.state==='idle'||h.state==='walk'){
  if(input.dodge&&h.cool<=0){
   const dx=mx||(mz?0:h.face),len=Math.hypot(dx,mz)||1;
   if(dx)h.face=dx>0?1:-1;
   h.state='dodge';h.timer=0;h.vx=dx/len*HERO.dodge.speed;h.vz=mz/len*HERO.dodge.speed*.6;h.inv=Math.max(h.inv,HERO.dodge.invulnerable);
   emit(b,'dodge');
  }else if(input.attack){
   h.state='attack';h.timer=0;h.combo=0;h.queued=false;h.hit=new Set();h.vx=0;h.vz=0;
   if(mx)h.face=mx>0?1:-1;
   emit(b,'swing',{combo:0});
  }else{
   h.vx=mx*HERO.speedX;h.vz=mz*HERO.speedZ;
   if(mx)h.face=mx>0?1:-1;
   const moving=mx||mz;h.state=moving?'walk':'idle';
   if(moving)h.walk+=ms;
  }
 }
 h.x=clamp(h.x+h.vx*dt,Math.max(HERO.width,b.camera+HERO.width),rightLimit(b));
 h.z=clamp(h.z+h.vz*dt,0,ALLEY.depth);
}

function heroSwing(b){
 const box=swingBox(b.hero);if(!box)return;
 const h=b.hero;
 for(const e of b.enemies){
  if(e.state==='vanish'||e.state==='enter'||h.hit.has(e.id))continue;
  const k=ENEMY_KINDS[e.kind];
  if(!hitsBox(box,e.x,e.z,k.width))continue;
  h.hit.add(e.id);
  e.hp-=box.swing.damage;e.flash=140;
  b.hitstop=Math.max(b.hitstop,box.swing.damage>1?110:65);b.shake=Math.max(b.shake,box.swing.damage>1?7:3);
  b.fx.push({kind:'spark',x:e.x-h.face*k.width*.3,z:e.z,y:(e.y||0)+k.height*.55,t:0,life:220});
  emit(b,'enemy-hit',{id:e.id,kind:e.kind,hp:e.hp});
  // Bosses only flinch on the big third swing; small ones always flinch.
  // Late in a windup they push through the hit: dodge, don't trade.
  const armored=e.state==='windup'&&e.timer>=(e.dashing?k.dash.windup:k.windup)*.5;
  if(!armored&&(!k.boss||box.swing.damage>1)){e.state='stun';e.timer=0;e.vx=h.face*box.swing.knock/k.weight;}
  if(e.hp<=0){e.state='vanish';e.timer=0;e.vx=h.face*box.swing.knock*.6/k.weight;emit(b,'enemy-down',{id:e.id,kind:e.kind});
   if(b.rng()<k.drop)b.pickups.push({kind:b.rng()<.4?'milk':'coin',x:e.x,z:e.z,t:0});}
 }
 for(const p of b.props){
  if(p.broken||h.hit.has(p.id))continue;
  if(!hitsBox(box,p.x,p.z,40))continue;
  h.hit.add(p.id);p.hp--;p.flash=120;b.hitstop=Math.max(b.hitstop,40);
  if(p.hp<=0){p.broken=true;b.pickups.push({kind:p.drop,x:p.x,z:clamp(p.z+(p.z<80?24:-24),0,ALLEY.depth),t:0});emit(b,'prop-break',{id:p.id});}
 }
}

// Few enemies attack at once: the closest `slots` may close in, the rest hang back.
function attackers(b,slots=2){
 const live=b.enemies.filter(e=>e.state!=='vanish');
 live.sort((a,c)=>Math.abs(a.x-b.hero.x)-Math.abs(c.x-b.hero.x));
 return new Set(live.slice(0,slots).map(e=>e.id));
}

function updateEnemy(b,e,dt,free){
 const k=ENEMY_KINDS[e.kind],h=b.hero,ms=dt*1000;
 e.timer+=ms;e.flash=Math.max(0,e.flash-ms);e.cool=Math.max(0,e.cool-ms);
 const dx=h.x-e.x,dz=h.z-e.z,heroDown=h.state==='down';
 switch(e.state){
  case 'enter':e.vx=0;e.vz=0;if(e.timer>=420){e.state='walk';e.timer=0;}break;
  case 'stun':e.vx*=Math.pow(.004,dt);e.vz=0;if(e.timer>=k.stunMs){e.state='walk';e.timer=0;e.cool=Math.max(e.cool,300);}break;
  case 'vanish':e.vx*=Math.pow(.01,dt);break;
  case 'windup':
   e.vx=0;e.vz=0;
   if(e.timer>=(e.dashing?k.dash.windup:k.windup)){
    if(e.kind==='chochin'){
     const dir=Math.sign(dx)||e.face,len=Math.hypot(dx,dz)||1;
     b.shots.push({x:e.x+dir*20,z:e.z,y:k.float*.6,vx:dx/len*k.shot.speed,vz:dz/len*k.shot.speed*.6,life:k.shot.life,r:k.shot.radius});
     emit(b,'shot');e.state='recover';e.timer=0;
    }else if(e.dashing){e.state='dash';e.timer=0;e.vx=e.face*k.dash.speed;e.hit=new Set();emit(b,'dash');}
    else{e.state='strike';e.timer=0;e.hit=new Set();e.lastMove='strike';}
   }
   break;
  case 'strike':
   if(!e.hit.has('hero')&&Math.abs(dz)<=k.depth&&dx*e.face>=-10&&Math.abs(dx)<=k.reach+HERO.width/2){
    e.hit.add('hero');hurtHero(b,k.damage,e.x);
   }
   if(e.timer>=k.active){e.state='recover';e.timer=0;}
   break;
  case 'dash':
   if(!e.hit.has('hero')&&Math.abs(dz)<=k.depth&&Math.abs(dx)<=k.width*.6){e.hit.add('hero');hurtHero(b,k.dash.damage,e.x);}
   if(e.timer>=k.dash.ms){e.state='recover';e.timer=0;e.vx=0;e.dashing=false;e.lastMove='dash';}
   break;
  case 'recover':e.vx*=Math.pow(.001,dt);if(e.timer>=k.recover){e.state='walk';e.timer=0;e.cool=(ENEMY_KINDS[e.kind].boss?200:300)+b.rng()*450;}break;
  default:{// walk
   if(heroDown){e.vx=0;e.vz=0;break;}
   e.face=dx>=0?1:-1;
   if(e.kind==='chochin'){
    // Hover at a distance on the hero's row, then spit a fox fire.
    const want=h.x-e.face*k.keep,gx=want-e.x;
    e.vx=Math.abs(gx)>20?Math.sign(gx)*k.speed:0;e.vz=Math.abs(dz)>8?Math.sign(dz)*k.speed*.7:0;
    if(free&&e.cool<=0&&Math.abs(dz)<40&&Math.abs(dx)<k.keep+120){e.state='windup';e.timer=0;e.vx=0;e.vz=0;}
    break;
   }
   const reach=k.reach*.8;
   if(!free){// wait at a distance, drifting on the row
    const gx=h.x-e.face*(reach+150)-e.x;
    e.vx=Math.abs(gx)>16?Math.sign(gx)*k.speed*.55:0;e.vz=Math.abs(dz)>12?Math.sign(dz)*k.speed*.35:0;break;
   }
   if(k.dash&&e.cool<=0&&Math.abs(dz)<30&&Math.abs(dx)>220&&Math.abs(dx)<620){e.state='windup';e.dashing=true;e.timer=0;break;}
   if(Math.abs(dz)>k.depth*.6)e.vz=Math.sign(dz)*k.speed*.8;else e.vz=0;
   if(Math.abs(dx)>reach)e.vx=Math.sign(dx)*k.speed;else e.vx=0;
   if(Math.abs(dx)<=reach+6&&Math.abs(dz)<=k.depth*.8&&e.cool<=0){e.state='windup';e.dashing=false;e.timer=0;e.vx=0;e.vz=0;}
  }
 }
 e.x=clamp(e.x+e.vx*dt,b.camera-60,ALLEY.length+40);
 e.z=clamp(e.z+e.vz*dt,0,ALLEY.depth);
}

function updateShots(b,dt){
 const h=b.hero;
 for(const s of b.shots){
  s.x+=s.vx*dt;s.z=clamp(s.z+s.vz*dt,0,ALLEY.depth);s.life-=dt*1000;
  if(Math.abs(s.x-h.x)<s.r+HERO.width/2&&Math.abs(s.z-h.z)<s.r+10&&h.inv<=0&&h.state!=='down'){
   if(hurtHero(b,1,s.x-Math.sign(s.vx)))s.life=0;
  }
  // A swing bats a fox fire out of the air.
  const box=swingBox(h);
  if(box&&hitsBox(box,s.x,s.z,s.r*2)){s.life=0;b.fx.push({kind:'spark',x:s.x,z:s.z,y:s.y,t:0,life:200});emit(b,'shot-parried');}
 }
 b.shots=b.shots.filter(s=>s.life>0);
}

function updatePickups(b,dt){
 const h=b.hero;
 for(const p of b.pickups){
  p.t+=dt*1000;
  if(p.t>300&&Math.abs(p.x-h.x)<34&&Math.abs(p.z-h.z)<26&&h.state!=='down'){
   p.taken=true;
   if(p.kind==='milk'){h.hp=Math.min(HERO.hp,h.hp+2);emit(b,'heal',{hp:h.hp});}
   else{b.yen+=10;emit(b,'coin',{yen:b.yen});}
  }
 }
 b.pickups=b.pickups.filter(p=>!p.taken);
}

// input: {mx,mz in -1..1, attack, dodge (true on the frame the button went down)}
export function step(b,dt,input={}){
 b.events.length=0;
 if(b.hitstop>0){b.hitstop=Math.max(0,b.hitstop-dt*1000);b.shake*=.9;return b;}
 b.t+=dt*1000;
 b.shake=b.shake>.2?b.shake*Math.pow(.004,dt):0;
 updateHero(b,dt,input);
 const next=SECTIONS[b.section+1];
 if(!b.locked&&next&&b.hero.x>=next.trigger)startSection(b,b.section+1);
 heroSwing(b);
 const free=attackers(b,b.section>=2?3:2);
 for(const e of b.enemies)updateEnemy(b,e,dt,free.has(e.id));
 b.enemies=b.enemies.filter(e=>!(e.state==='vanish'&&e.timer>=(ENEMY_KINDS[e.kind].vanishMs??520)));
 updateShots(b,dt);updatePickups(b,dt);
 for(const p of b.props)p.flash=Math.max(0,p.flash-dt*1000);
 for(const f of b.fx)f.t+=dt*1000;
 b.fx=b.fx.filter(f=>f.t<f.life);
 if(b.locked&&!b.enemies.length){
  b.locked=false;b.cleared.add(SECTIONS[b.section].id);emit(b,'section-clear',{id:SECTIONS[b.section].id});
  if(b.section===SECTIONS.length-1&&b.phase==='play'){b.phase='won';emit(b,'won');}
 }
 b.camera=cameraFor(b);
 return b;
}

// Back at the start of the section the hero fell in, at full health, with what they had.
export function retry(b){
 const s=b.section,keep=b.yen,cleared=b.cleared;
 const back=s>0?SECTIONS[s-1].gate-ALLEY.view*.5:160;
 const fresh=createBattle({seed:Math.floor(b.rng()*1e9),heroX:back});
 fresh.yen=keep;fresh.cleared=cleared;fresh.section=s-1;
 fresh.props=b.props;
 fresh.camera=cameraFor(fresh);
 return fresh;
}
