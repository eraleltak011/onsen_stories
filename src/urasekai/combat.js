// 裏世界の路地: the action rules, with no DOM. A belt-scroll stage: x runs along the street,
// z is depth into it (0 = back wall, ALLEY.depth = near kerb), y is height off the ground.
// step(battle, dt, input) advances one frame; render.js only reads the state.

export const ALLEY=Object.freeze({length:9800,depth:170,view:960});

// The stage, end to end. render.js paints each zone its own way.
export const ZONES=Object.freeze([
 {id:'alley',from:0,to:2760,name:'影の溜まる路地'},
 {id:'crossing',from:2760,to:3560,name:'止まった踏切'},
 {id:'arcade',from:3560,to:6060,name:'灯の消えた商店街'},
 {id:'senbon',from:6060,to:8360,name:'千本鳥居'},
 {id:'precinct',from:8360,to:ALLEY.length,name:'裏のお稲荷さん'}
]);
export const zoneAt=x=>ZONES.find(z=>x>=z.from&&x<z.to)??ZONES.at(-1);

// A phantom train runs through the crossing. It hits everyone in its band, enemies included.
// The rails cross the street slanting toward the viewer (dot's ghost train runs along them):
// x is the track's centre at the back (z=0); it moves by `skew` per unit of depth, and the band
// the train sweeps widens from `half` by `spread` per unit of depth.
export const CROSSING=Object.freeze({x:3160,skew:-.545,half:76,spread:.42,period:7600,warn:1700,pass:1000,damage:2,enemyDamage:4});
export const trackX=z=>CROSSING.x+CROSSING.skew*z;
export const onTrack=(x,z)=>Math.abs(x-trackX(z))<CROSSING.half+CROSSING.spread*z;

const SWING=(ms,active,reach,depth,damage,knock,extra={})=>({ms,active,reach,depth,damage,knock,...extra});
export const HERO=Object.freeze({
 hp:6,speedX:250,speedZ:150,width:30,
 dodge:{ms:340,speed:520,invulnerable:300,cooldown:180},
 hurt:{ms:380,invulnerable:1000,knock:260},
 knocked:{ms:720,knock:340},           // thrown down by a heavy hit, then...
 getup:{ms:440,invulnerable:700},       // ...back up, briefly untouchable
 down:{ms:1100},                        // out of health
 // Three swings of the closed umbrella. `active` is the window [start,end) in ms when it hits.
 combo:[
  SWING(300,[90,170],78,30,1,140,{link:[150,420]}),
  SWING(320,[100,180],82,30,1,160,{link:[160,440]}),
  SWING(460,[160,260],104,36,2,420,{link:null,knockdown:true})
 ],
 // attack while running: a lunge that carries you forward
 dash:SWING(420,[60,240],76,32,2,380,{knockdown:true,speed:430,runMs:220}),
 // attack in the moment after a perfect dodge: the umbrella snaps open
 counter:SWING(460,[60,210],116,42,3,480,{knockdown:true}),
 // spend a full spirit gauge: the open umbrella spins, three hits all around
 spin:{ms:820,hits:[[100,220],[340,460],[580,720]],radius:140,depth:64,damage:1,knock:320,cost:100,invulnerable:true},
 perfect:{window:170,slowMs:700,slowScale:.3,counterMs:1000,spirit:25},
 spiritPerHit:7,
 chainMs:1800
});

export const ENEMY_KINDS=Object.freeze({
 kage:{label:'かげぼうし',hp:3,speed:105,width:30,height:92,reach:62,depth:26,windup:440,active:130,recover:560,damage:1,
  stunMs:360,weight:1,drop:.3},
 kage_s:{label:'すばしこかげ',base:'kage',hp:2,speed:180,width:26,height:74,reach:54,depth:24,windup:300,active:110,recover:420,damage:1,
  stunMs:320,weight:.7,drop:.25,scale:.8},
 ookage:{label:'おおかげ',base:'kage',hp:12,speed:72,width:54,height:140,reach:100,depth:36,windup:780,active:170,recover:720,damage:2,
  stunMs:300,weight:3,drop:1,scale:1.5,armor:true,heavy:true},
 chochin:{label:'ちょうちんおばけ',hp:2,speed:80,width:34,height:70,float:78,keep:280,windup:720,recover:900,damage:1,
  shot:{speed:250,life:2600,radius:14},stunMs:420,weight:.8,drop:.45},
 chochin3:{label:'みつびちょうちん',base:'chochin',hp:3,speed:70,width:38,height:76,float:84,keep:320,windup:900,recover:1100,damage:1,
  shot:{speed:220,life:2800,radius:14},spread:3,stunMs:420,weight:.9,drop:.6,scale:1.15},
 kitsune:{label:'化けぎつね',hp:30,speed:120,width:64,height:118,reach:96,depth:40,windup:620,active:160,recover:560,damage:2,
  dash:{windup:760,speed:560,ms:520,damage:2},ring:{windup:800,count:10,speed:200},rageAt:15,
  stunMs:240,weight:3,drop:0,boss:true,heavy:true,vanishMs:1100}
});
export const baseKind=kind=>ENEMY_KINDS[kind].base??kind;

// Each section: reaching `trigger` shuts the street at `gate` and sends its waves one after the
// other (the next comes when at most one of the last is left). Spawn x: a number appears there;
// 'R' / 'L' walk in from just off the right / left of the screen.
export const SECTIONS=Object.freeze([
 {id:'entry',trigger:420,gate:1300,title:'影の溜まる路地',waves:[
  [['kage',1100,40],['kage',1180,130]],
  [['kage','R',90]]]},
 {id:'lanterns',trigger:1460,gate:2220,title:'提灯の下',waves:[
  [['kage',2000,30],['chochin',2100,120],['kage','L',150]],
  [['kage_s','R',60],['kage_s','R',130]]]},
 {id:'alley-end',trigger:2300,gate:2760,title:'行き止まりの先',waves:[
  [['kage','R',40],['kage','R',140],['chochin','R',90]],
  [['kage_s','L',90],['kage','R',30],['kage_s','R',150]]]},
 {id:'crossing',trigger:2860,gate:3540,title:'止まった踏切',train:true,waves:[
  [['kage',3330,40],['kage',3400,140],['chochin',3460,90]],
  [['kage','R',30],['kage','R',150],['kage_s','L',90]],
  [['chochin','R',40],['kage','R',100]]]},
 {id:'arcade',trigger:3700,gate:4480,title:'灯の消えた商店街',waves:[
  [['kage_s',4200,40],['kage_s',4300,140],['chochin3',4400,90]],
  [['kage','L',60],['kage','R',120],['kage_s','R',30]],
  [['chochin','R',30],['chochin','R',150],['kage','L',90]]]},
 {id:'arcade-big',trigger:4600,gate:5360,title:'閉じたシャッターの奥',waves:[
  [['ookage',5150,90]],
  [['kage','R',30],['kage','L',150]]]},
 {id:'arcade-end',trigger:5460,gate:6040,title:'アーケードの出口',waves:[
  [['kage_s','R',40],['kage_s','R',100],['kage_s','L',150]],
  [['chochin3','R',60],['kage','R',140],['kage','L',30]]]},
 {id:'senbon',trigger:6200,gate:6940,title:'千本鳥居',waves:[
  [['chochin',6700,30],['chochin',6800,150],['chochin3',6880,90]],
  [['kage','L',90],['kage_s','R',40],['kage_s','R',140]]]},
 {id:'senbon-deep',trigger:7040,gate:7780,title:'鳥居の数をかぞえない',waves:[
  [['kage',7500,40],['kage',7560,140],['ookage',7700,90]],
  [['chochin3','R',30],['chochin','L',150]],
  [['kage_s','R',90],['kage_s','L',90]]]},
 {id:'senbon-end',trigger:7880,gate:8340,title:'最後の鳥居',waves:[
  [['ookage','R',50],['ookage','L',130]],
  [['chochin','R',90]]]},
 {id:'shrine',trigger:8500,gate:ALLEY.length,title:'裏のお稲荷さん',boss:true,waves:[
  [['kitsune',9300,90]]]}
]);

// Breakable crates and bags. drop: 'milk' heals, 'coin' is ten yen, 'charm' fills half the spirit gauge.
export const PROPS=Object.freeze([
 {kind:'crate',x:640,z:12,drop:'coin'},{kind:'bag',x:860,z:150,drop:'milk'},
 {kind:'crate',x:1560,z:10,drop:'coin'},{kind:'bottles',x:1720,z:156,drop:'charm'},
 {kind:'crate',x:2400,z:14,drop:'milk'},{kind:'bag',x:2600,z:150,drop:'coin'},
 {kind:'bottles',x:2980,z:20,drop:'coin'},
 {kind:'crate',x:3800,z:150,drop:'milk'},{kind:'bag',x:4060,z:16,drop:'coin'},{kind:'crate',x:4700,z:14,drop:'charm'},
 {kind:'bottles',x:5560,z:150,drop:'milk'},{kind:'crate',x:5900,z:20,drop:'coin'},
 {kind:'bag',x:6400,z:12,drop:'coin'},{kind:'crate',x:7200,z:150,drop:'milk'},{kind:'bottles',x:7960,z:16,drop:'charm'},
 {kind:'crate',x:8420,z:30,drop:'milk'},{kind:'crate',x:8460,z:140,drop:'milk'}
]);

export function seeded(seed=1){
 let s=seed>>>0||1;
 return ()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296;};
}

const clamp=(v,a,b)=>v<a?a:v>b?b:v;
let nextId=1;

export function makeEnemy(kind,x,z,rng=Math.random){
 const k=ENEMY_KINDS[kind];if(!k)throw Error('unknown enemy '+kind);
 return {id:nextId++,kind,x,z,y:k.float??0,vx:0,vz:0,face:-1,hp:k.hp,maxHp:k.hp,
  state:'enter',timer:0,cool:400+rng()*300,flash:0,hit:new Set()};
}

// blessing: what the bath left (afterglow.js) — {hp: extra hearts, spirit: starting gauge}
// gear: the umbrella's mods (gear.js) — {reach, spirit, heavy}
// 夜の裏世界: through the torii at night the shadows run deeper — quicker and brighter enemies,
// one more walker in every wave, a sturdier fox, and coins worth twice as much.
export const NIGHT=Object.freeze({swap:{kage:'kage_s',chochin:'chochin3'},extra:['kage_s','R',90],bossHp:1.3,coin:20});
export function createBattle({seed=7,heroX=160,blessing=null,gear=null,night=false}={}){
 const maxHp=HERO.hp+Math.max(0,Math.min(2,blessing?.hp|0));
 return {
  blessing,gear,night:!!night,
  t:0,rng:seeded(seed),phase:'play',section:-1,wave:0,locked:false,yen:0,hitstop:0,shake:0,slow:0,
  hero:{x:heroX,z:95,y:0,vx:0,vz:0,face:1,hp:maxHp,maxHp,state:'idle',timer:0,move:'combo',combo:0,queued:false,
   gear:gear??{},inv:0,cool:0,walk:0,run:0,flash:0,spirit:Math.max(0,Math.min(100,blessing?.spirit|0)),counter:0,hit:new Set()},
  enemies:[],shots:[],pickups:[],fx:[],events:[],
  props:PROPS.map((p,i)=>({id:'prop'+i,...p,hp:2,broken:false,flash:0})),
  chain:{n:0,timer:0},
  stats:{time:0,hurt:0,kills:0,maxChain:0,perfect:0},
  train:{t:0,pass:-1},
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

// The move the hero is swinging, if any.
export function heroMove(h){
 if(h.state==='spin')return HERO.spin;
 if(h.state!=='attack')return null;
 return h.move==='dash'?HERO.dash:h.move==='counter'?HERO.counter:HERO.combo[h.combo];
}
// Hit box of the current swing, or null when the swing is not live this frame.
// `wave` numbers the live window, so a spin can hit the same enemy once per turn.
export function swingBox(h){
 if(h.state==='spin'){
  const s=HERO.spin,i=s.hits.findIndex(([a,c])=>h.timer>=a&&h.timer<c);
  if(i<0)return null;
  return {x0:h.x-s.radius,x1:h.x+s.radius,z:h.z,depth:s.depth,wave:i,
   swing:{damage:s.damage,knock:s.knock,knockdown:i===s.hits.length-1,spin:true}};
 }
 const s=heroMove(h);if(!s)return null;
 if(h.timer<s.active[0]||h.timer>=s.active[1])return null;
 const reach=s.reach*(h.gear?.reach??1);
 const x0=h.face>0?h.x:h.x-reach,x1=h.face>0?h.x+reach:h.x;
 return {x0,x1,z:h.z,depth:s.depth,wave:0,swing:s};
}

function hitsBox(box,x,z,width){
 return x+width/2>=box.x0&&x-width/2<=box.x1&&Math.abs(z-box.z)<=box.depth;
}

// The phantom train: 'idle' | 'warn' | 'pass', with progress p in 0..1 through the phase.
export function trainState(b){
 const c=CROSSING,t=b.train.t%c.period,idle=c.period-c.warn-c.pass;
 if(t<idle)return {phase:'idle',p:t/idle,n:Math.floor(b.train.t/c.period)};
 if(t<idle+c.warn)return {phase:'warn',p:(t-idle)/c.warn,n:Math.floor(b.train.t/c.period)};
 return {phase:'pass',p:(t-idle-c.warn)/c.pass,n:Math.floor(b.train.t/c.period)};
}

function hurtHero(b,damage,fromX,{heavy=false}={}){
 const h=b.hero;
 if(b.phase!=='play'||h.state==='down')return false;
 // A dodge started just before the hit: everything slows, and the umbrella is ready to answer.
 if(h.state==='dodge'&&h.timer<HERO.perfect.window&&!h.perfectUsed){
  h.perfectUsed=true;b.slow=HERO.perfect.slowMs;h.counter=HERO.perfect.counterMs;
  h.spirit=Math.min(100,h.spirit+HERO.perfect.spirit);b.stats.perfect++;
  emit(b,'perfect');return false;
 }
 if(h.inv>0||h.state==='getup'||h.state==='spin')return false;
 h.hp=Math.max(0,h.hp-damage);h.flash=200;b.shake=Math.max(b.shake,heavy?12:8);b.hitstop=heavy?110:70;
 h.face=fromX>h.x?1:-1;h.vz=0;h.counter=0;
 b.chain.n=0;b.chain.timer=0;b.stats.hurt+=damage;
 emit(b,'hero-hurt',{hp:h.hp,heavy});
 if(h.hp<=0){h.state='down';h.timer=0;h.inv=99999;h.vx=-h.face*HERO.knocked.knock;emit(b,'hero-down');}
 else if(heavy){h.state='knocked';h.timer=0;h.vx=-h.face*HERO.knocked.knock;h.inv=HERO.knocked.ms+HERO.getup.ms;}
 else{h.state='hurt';h.timer=0;h.vx=-h.face*HERO.hurt.knock;h.inv=HERO.hurt.invulnerable;}
 return true;
}

function spawn(b,[kind,where,z]){
 if(b.night)kind=NIGHT.swap[kind]??kind;
 const v=ALLEY.view;
 const gate=b.locked?SECTIONS[b.section].gate:ALLEY.length;
 const x=where==='R'?Math.min(b.camera+v+60,gate+60):where==='L'?b.camera-60:where;
 const e=makeEnemy(kind,x,z,b.rng);
 if(b.night&&ENEMY_KINDS[kind].boss){e.hp=Math.round(e.hp*NIGHT.bossHp);e.maxHp=e.hp;}
 e.face=x>b.hero.x?-1:1;
 if(where==='R'||where==='L'){e.state='walk';e.timer=0;e.cool=500+b.rng()*400;}
 b.enemies.push(e);
}
function startSection(b,i){
 const s=SECTIONS[i];b.section=i;b.wave=0;b.locked=true;
 for(const spec of s.waves[0])spawn(b,spec);
 if(b.night&&!s.boss)spawn(b,NIGHT.extra);
 emit(b,'section',{id:s.id,title:s.title,boss:!!s.boss});
}
function nextWave(b){
 const s=SECTIONS[b.section];
 if(b.wave+1>=s.waves.length)return false;
 b.wave++;for(const spec of s.waves[b.wave])spawn(b,spec);
 if(b.night&&!s.boss)spawn(b,NIGHT.extra);
 emit(b,'wave',{wave:b.wave});return true;
}

function startSwing(b,h,move,combo=0){
 h.state='attack';h.move=move;h.combo=combo;h.timer=0;h.queued=false;h.hit=new Set();
 if(move!=='dash'){h.vx=0;h.vz=0;}
 emit(b,'swing',{combo,move});
}

function updateHero(b,dt,input){
 const h=b.hero,ms=dt*1000;
 h.timer+=ms;h.inv=Math.max(0,h.inv-ms);h.cool=Math.max(0,h.cool-ms);h.flash=Math.max(0,h.flash-ms);h.counter=Math.max(0,h.counter-ms);
 const mx=clamp(input.mx||0,-1,1),mz=clamp(input.mz||0,-1,1);
 if(h.state==='down'){
  h.vx*=Math.pow(.02,dt);
  if(h.timer>=HERO.down.ms&&b.phase==='play'){b.phase='lost';emit(b,'lost');}
 }else if(h.state==='knocked'){
  h.vx*=Math.pow(.02,dt);
  if(h.timer>=HERO.knocked.ms){h.state='getup';h.timer=0;h.vx=0;h.inv=Math.max(h.inv,HERO.getup.invulnerable);}
 }else if(h.state==='getup'){
  if(h.timer>=HERO.getup.ms){h.state='idle';h.timer=0;}
 }else if(h.state==='hurt'){
  h.vx*=Math.pow(.01,dt);
  if(h.timer>=HERO.hurt.ms){h.state='idle';h.timer=0;}
 }else if(h.state==='dodge'){
  if(input.attack&&h.counter>0){startSwing(b,h,'counter');}
  else if(h.timer>=HERO.dodge.ms){h.state='idle';h.timer=0;h.vx=0;h.vz=0;h.cool=HERO.dodge.cooldown;}
 }else if(h.state==='spin'){
  h.vx=mx*HERO.speedX*.35;h.vz=mz*HERO.speedZ*.35;
  if(h.timer>=HERO.spin.ms){h.state='idle';h.timer=0;}
 }else if(h.state==='attack'){
  const s=heroMove(h);
  if(h.move==='dash')h.vx=h.face*s.speed*Math.max(0,1-h.timer/s.ms*1.4);else{h.vx=0;h.vz=0;}
  if(h.move==='combo'&&input.attack&&s.link&&h.timer>=s.link[0]-120)h.queued=true;
  if(input.attack&&h.counter>0&&h.move!=='counter'&&h.timer>=s.active[0]){startSwing(b,h,'counter');}
  else if(input.special&&h.spirit>=HERO.spin.cost&&h.timer>=s.active[0]){startSpin(b,h);}
  else if(input.dodge&&h.timer>=s.active[1]){h.state='idle';h.timer=0;}
  else if(h.move==='combo'&&h.queued&&s.link&&h.timer>=s.link[0]&&h.timer<s.link[1]){h.combo++;h.timer=0;h.queued=false;h.hit=new Set();emit(b,'swing',{combo:h.combo,move:'combo'});}
  else if(h.timer>=s.ms){h.state='idle';h.timer=0;h.combo=0;h.queued=false;h.move='combo';}
 }
 if(h.state==='idle'||h.state==='walk'){
  if(input.special&&h.spirit>=HERO.spin.cost){startSpin(b,h);}
  else if(input.dodge&&h.cool<=0){
   const dx=mx||(mz?0:h.face),len=Math.hypot(dx,mz)||1;
   if(dx)h.face=dx>0?1:-1;
   h.state='dodge';h.timer=0;h.perfectUsed=false;h.vx=dx/len*HERO.dodge.speed;h.vz=mz/len*HERO.dodge.speed*.6;h.inv=Math.max(h.inv,HERO.dodge.invulnerable);
   emit(b,'dodge');
  }else if(input.attack){
   if(mx)h.face=mx>0?1:-1;
   if(h.counter>0)startSwing(b,h,'counter');
   else if(h.run>=HERO.dash.runMs&&mx)startSwing(b,h,'dash');
   else startSwing(b,h,'combo');
  }else{
   h.vx=mx*HERO.speedX;h.vz=mz*HERO.speedZ;
   if(mx)h.face=mx>0?1:-1;
   const moving=mx||mz;h.state=moving?'walk':'idle';
   if(moving)h.walk+=ms;
   h.run=mx?h.run+ms:0;
  }
 }
 if(h.state!=='walk')h.run=0;
 h.x=clamp(h.x+h.vx*dt,Math.max(HERO.width,b.camera+HERO.width),rightLimit(b));
 h.z=clamp(h.z+h.vz*dt,0,ALLEY.depth);
}
function startSpin(b,h){
 h.spirit-=HERO.spin.cost;h.state='spin';h.timer=0;h.hit=new Set();h.counter=0;
 b.shake=Math.max(b.shake,5);emit(b,'spin');
}

function knockDown(b,e,vx){
 const k=ENEMY_KINDS[e.kind];
 if(k.boss){e.state='stun';e.timer=0;e.vx=vx*.4;return;}
 e.state='down';e.timer=0;e.vx=vx;e.bowled=new Set([e.id]);emit(b,'enemy-knockdown',{id:e.id});
}
function damageEnemy(b,e,damage,{knock=0,dir=1,knockdown=false,heavy=false,source='hero'}={}){
 const k=ENEMY_KINDS[e.kind];
 e.hp-=damage;e.flash=140;
 b.fx.push({kind:'spark',x:e.x-dir*k.width*.3,z:e.z,y:(e.y||0)+k.height*.55,t:0,life:220,big:damage>1});
 emit(b,'enemy-hit',{id:e.id,kind:e.kind,hp:e.hp,source});
 if(e.hp<=0){
  e.state='vanish';e.timer=0;e.vx=dir*knock*.6/k.weight;b.stats.kills++;
  emit(b,'enemy-down',{id:e.id,kind:e.kind,boss:!!k.boss});
  if(b.rng()<k.drop)b.pickups.push({kind:b.rng()<.4?'milk':b.rng()<.15?'charm':'coin',x:e.x,z:e.z,t:0});
  return;
 }
 // Late in a windup they push through a light hit: dodge, don't trade. Armoured ones only
 // give way to a knockdown blow.
 const armoredWindup=e.state==='windup'&&e.timer>=(e.dashing?k.dash.windup:e.ring?k.ring.windup:k.windup)*.5;
 if(knockdown&&!(k.boss&&!heavy)){knockDown(b,e,dir*knock/k.weight);return;}
 if(armoredWindup||k.armor||(k.boss&&damage<2))return;
 e.state='stun';e.timer=0;e.vx=dir*knock/k.weight;
}

function heroSwing(b){
 const box=swingBox(b.hero);if(!box)return;
 const h=b.hero,key=id=>id+':'+box.wave;
 let landed=false;
 for(const e of b.enemies){
  if(e.state==='vanish'||e.state==='enter'||e.state==='down'||h.hit.has(key(e.id)))continue;
  const k=ENEMY_KINDS[e.kind];
  if(!hitsBox(box,e.x,e.z,k.width))continue;
  h.hit.add(key(e.id));landed=true;
  const dir=box.swing.spin?(e.x>=h.x?1:-1):h.face,dmg=box.swing.damage+(h.gear?.heavy&&box.swing.damage>=2?h.gear.heavy:0);
  b.hitstop=Math.max(b.hitstop,dmg>2?140:dmg>1?110:65);b.shake=Math.max(b.shake,dmg>2?10:dmg>1?7:3);
  damageEnemy(b,e,dmg,{knock:box.swing.knock,dir,knockdown:!!box.swing.knockdown,heavy:dmg>1});
  b.chain.n++;b.chain.timer=HERO.chainMs;b.stats.maxChain=Math.max(b.stats.maxChain,b.chain.n);
  h.spirit=Math.min(100,h.spirit+HERO.spiritPerHit*(h.gear?.spirit??1));
 }
 if(landed&&h.move==='counter')emit(b,'counter-hit');
 for(const p of b.props){
  if(p.broken||h.hit.has(key(p.id)))continue;
  if(!hitsBox(box,p.x,p.z,40))continue;
  h.hit.add(key(p.id));p.hp-=box.swing.damage>1?2:1;p.flash=120;b.hitstop=Math.max(b.hitstop,40);
  if(p.hp<=0){p.broken=true;b.pickups.push({kind:p.drop,x:p.x,z:clamp(p.z+(p.z<80?24:-24),0,ALLEY.depth),t:0});emit(b,'prop-break',{id:p.id});}
 }
}

// Few enemies attack at once: the closest `slots` may close in, the rest hang back.
function attackers(b,slots=2){
 const live=b.enemies.filter(e=>e.state!=='vanish');
 live.sort((a,c)=>Math.abs(a.x-b.hero.x)-Math.abs(c.x-b.hero.x));
 return new Set(live.slice(0,slots).map(e=>e.id));
}

function fire(b,e,k,vx,vz){
 b.shots.push({src:e.kind,x:e.x+Math.sign(vx||e.face)*20,z:e.z,y:(k.float??40)*.6,vx,vz,life:k.shot?.life??2600,r:k.shot?.radius??14,maxLife:k.shot?.life??2600});
}

function updateEnemy(b,e,dt,free){
 const k=ENEMY_KINDS[e.kind],base=baseKind(e.kind),h=b.hero,ms=dt*1000;
 const rage=e.rage?1.25:1;
 e.timer+=ms;e.flash=Math.max(0,e.flash-ms);e.cool=Math.max(0,e.cool-ms*rage);
 const dx=h.x-e.x,dz=h.z-e.z,heroDown=h.state==='down';
 switch(e.state){
  case 'enter':e.vx=0;e.vz=0;if(e.timer>=420){e.state='walk';e.timer=0;}break;
  case 'stun':e.vx*=Math.pow(.004,dt);e.vz=0;if(e.timer>=k.stunMs){e.state='walk';e.timer=0;e.cool=Math.max(e.cool,300);}break;
  case 'down':
   // thrown along the ground: anyone in the way goes down too
   if(Math.abs(e.vx)>140&&e.timer<320){
    for(const o of b.enemies){
     if(e.bowled.has(o.id)||o.state==='vanish'||o.state==='down'||o.state==='enter')continue;
     const ok=ENEMY_KINDS[o.kind];
     if(Math.abs(o.x-e.x)<(k.width+ok.width)/2&&Math.abs(o.z-e.z)<30){
      e.bowled.add(o.id);b.hitstop=Math.max(b.hitstop,60);
      damageEnemy(b,o,1,{knock:Math.abs(e.vx)*.8,dir:Math.sign(e.vx),knockdown:true,source:'bowl'});
      if(o.state==='down')o.bowled=new Set([...e.bowled]);
      b.chain.n++;b.chain.timer=HERO.chainMs;b.stats.maxChain=Math.max(b.stats.maxChain,b.chain.n);
      emit(b,'bowl',{id:o.id});
     }
    }
   }
   e.vx*=Math.pow(.02,dt);e.vz=0;
   if(e.timer>=700){e.state='getup';e.timer=0;e.vx=0;}
   break;
  case 'getup':if(e.timer>=360){e.state='walk';e.timer=0;e.cool=Math.max(e.cool,250);}break;
  case 'vanish':e.vx*=Math.pow(.01,dt);break;
  case 'windup':{
   e.vx=0;e.vz=0;
   const need=e.dashing?k.dash.windup:e.ring?k.ring.windup:k.windup;
   if(e.timer>=need/rage){
    if(base==='chochin'){
     const len=Math.hypot(dx,dz)||1,spread=k.spread??1;
     for(let i=0;i<spread;i++){
      const a=(i-(spread-1)/2)*.32,ux=dx/len,uz=dz/len;
      fire(b,e,k,(ux*Math.cos(a)-uz*Math.sin(a))*k.shot.speed,(uz*Math.cos(a)+ux*Math.sin(a))*k.shot.speed*.6);
     }
     emit(b,'shot');e.state='recover';e.timer=0;
    }else if(e.ring){
     for(let i=0;i<k.ring.count;i++){const a=i/k.ring.count*Math.PI*2;fire(b,e,{float:60,shot:{life:2400,radius:13}},Math.cos(a)*k.ring.speed,Math.sin(a)*k.ring.speed*.5);}
     emit(b,'shot');emit(b,'ring');e.state='recover';e.timer=0;e.ring=false;e.lastMove='ring';
    }else if(e.dashing){e.state='dash';e.timer=0;e.vx=e.face*k.dash.speed*rage;e.hit=new Set();emit(b,'dash');}
    else{e.state='strike';e.timer=0;e.hit=new Set();e.lastMove='strike';emit(b,'enemy-strike',{kind:e.kind});}
   }
   break;
  }
  case 'strike':
   if(!e.hit.has('hero')&&Math.abs(dz)<=k.depth&&dx*e.face>=-10&&Math.abs(dx)<=k.reach+HERO.width/2){
    e.hit.add('hero');hurtHero(b,k.damage,e.x,{heavy:!!k.heavy});
   }
   if(e.timer>=k.active){e.state='recover';e.timer=0;}
   break;
  case 'dash':
   if(!e.hit.has('hero')&&Math.abs(dz)<=k.depth&&Math.abs(dx)<=k.width*.6){e.hit.add('hero');hurtHero(b,k.dash.damage,e.x,{heavy:true});}
   if(e.timer>=k.dash.ms){e.state='recover';e.timer=0;e.vx=0;e.dashing=false;e.lastMove='dash';}
   break;
  case 'recover':e.vx*=Math.pow(.001,dt);if(e.timer>=k.recover/rage){e.state='walk';e.timer=0;e.cool=(k.boss?200:300)+b.rng()*450;}break;
  default:{// walk
   if(heroDown){e.vx=0;e.vz=0;break;}
   e.face=dx>=0?1:-1;
   const sp=k.speed*rage;
   if(base==='chochin'){
    // Hover at a distance on the hero's row, then spit fox fire.
    // never hover where the umbrella cannot reach: stay inside the shut section
    const want=clamp(h.x-e.face*k.keep,b.camera+50,rightLimit(b)+10),gx=want-e.x;
    e.vx=Math.abs(gx)>20?Math.sign(gx)*sp:0;e.vz=Math.abs(dz)>8?Math.sign(dz)*sp*.7:0;
    if(free&&e.cool<=0&&Math.abs(dz)<40&&Math.abs(dx)<k.keep+120){e.state='windup';e.timer=0;e.vx=0;e.vz=0;}
    break;
   }
   const reach=k.reach*.8;
   if(!free){// wait at a distance, drifting on the row
    const gx=h.x-e.face*(reach+150)-e.x;
    e.vx=Math.abs(gx)>16?Math.sign(gx)*sp*.55:0;e.vz=Math.abs(dz)>12?Math.sign(dz)*sp*.35:0;break;
   }
   if(e.rage&&k.ring&&e.cool<=0&&b.rng()<.012){e.state='windup';e.ring=true;e.dashing=false;e.timer=0;e.vx=0;e.vz=0;break;}
   if(k.dash&&e.cool<=0&&Math.abs(dz)<30&&Math.abs(dx)>220&&Math.abs(dx)<620){e.state='windup';e.dashing=true;e.timer=0;break;}
   if(Math.abs(dz)>k.depth*.6)e.vz=Math.sign(dz)*sp*.8;else e.vz=0;
   if(Math.abs(dx)>reach)e.vx=Math.sign(dx)*sp;else e.vx=0;
   if(Math.abs(dx)<=reach+6&&Math.abs(dz)<=k.depth*.8&&e.cool<=0){e.state='windup';e.dashing=false;e.ring=false;e.timer=0;e.vx=0;e.vz=0;}
  }
 }
 // the fox gets angry at half health and calls for help
 if(k.rageAt&&!e.rage&&e.hp>0&&e.hp<=k.rageAt){
  e.rage=true;b.shake=Math.max(b.shake,10);emit(b,'boss-rage');
  for(const spec of [['kage','L',40],['kage','R',140]])spawn(b,spec);
 }
 const far=b.locked?SECTIONS[b.section].gate+70:ALLEY.length+80;
 e.x=clamp(e.x+e.vx*dt,b.camera-80,Math.max(far,Math.min(e.x,ALLEY.length+80)));
 if(b.locked&&e.state!=='vanish'&&e.x>far-10&&e.vx>=0&&e.state==='walk')e.vx=-Math.abs(e.vx);
 e.z=clamp(e.z+e.vz*dt,0,ALLEY.depth);
}

function updateShots(b,dt){
 const h=b.hero;
 for(const s of b.shots){
  s.x+=s.vx*dt;s.z=clamp(s.z+s.vz*dt,0,ALLEY.depth);s.life-=dt*1000;
  if(Math.abs(s.x-h.x)<s.r+HERO.width/2&&Math.abs(s.z-h.z)<s.r+10&&h.state!=='down'){
   if(hurtHero(b,1,s.x-Math.sign(s.vx)))s.life=0;
  }
  // A swing bats a fox fire out of the air.
  const box=swingBox(h);
  if(box&&hitsBox(box,s.x,s.z,s.r*2)){s.life=0;b.fx.push({kind:'spark',x:s.x,z:s.z,y:s.y,t:0,life:200});emit(b,'shot-parried');h.spirit=Math.min(100,h.spirit+3);}
 }
 b.shots=b.shots.filter(s=>s.life>0);
}

function updateTrain(b,dt){
 const s=SECTIONS[b.section],near=Math.abs(b.hero.x-CROSSING.x)<ALLEY.view;
 if(!(s?.train&&b.locked)&&!near){return;}
 b.train.t+=dt*1000;
 const st=trainState(b);
 if(st.phase==='warn'&&b.train.warned!==st.n){b.train.warned=st.n;emit(b,'train-warn');}
 if(st.phase!=='pass')return;
 if(b.train.pass!==st.n){b.train.pass=st.n;b.train.hit=new Set();b.shake=Math.max(b.shake,6);emit(b,'train');}
 const h=b.hero;
 if(onTrack(h.x,h.z)&&!b.train.hit.has('hero')){
  b.train.hit.add('hero');
  if(h.state!=='dodge'&&h.inv<=0)hurtHero(b,CROSSING.damage,h.x>=trackX(h.z)?h.x-1:h.x+1,{heavy:true});   // thrown off the track
 }
 for(const e of b.enemies){
  if(!onTrack(e.x,e.z)||b.train.hit.has(e.id)||e.state==='vanish'||e.state==='enter')continue;
  b.train.hit.add(e.id);
  damageEnemy(b,e,CROSSING.enemyDamage,{knock:520,dir:e.x>=trackX(e.z)?1:-1,knockdown:true,heavy:true,source:'train'});
  emit(b,'train-hit',{id:e.id});
 }
}

function updatePickups(b,dt){
 const h=b.hero;
 for(const p of b.pickups){
  p.t+=dt*1000;
  if(p.t>300&&Math.abs(p.x-h.x)<34&&Math.abs(p.z-h.z)<26&&h.state!=='down'){
   p.taken=true;
   if(p.kind==='milk'){h.hp=Math.min(h.maxHp??HERO.hp,h.hp+2);emit(b,'heal',{hp:h.hp});}
   else if(p.kind==='charm'){h.spirit=Math.min(100,h.spirit+50);emit(b,'charm',{spirit:h.spirit});}
   else{b.yen+=b.night?NIGHT.coin:10;emit(b,'coin',{yen:b.yen});}
  }
 }
 b.pickups=b.pickups.filter(p=>!p.taken);
}

// A rank for the run: time, damage taken, longest chain, perfect dodges.
export function rankOf(st){
 let score=0;
 score+=st.time<300000?3:st.time<420000?2:st.time<600000?1:0;
 score+=st.hurt<=2?3:st.hurt<=6?2:st.hurt<=12?1:0;
 score+=st.maxChain>=20?2:st.maxChain>=10?1:0;
 score+=st.perfect>=5?1:0;
 return score>=8?'S':score>=6?'A':score>=4?'B':'C';
}

// input: {mx,mz in -1..1, attack, dodge, special (true on the frame the button went down)}
export function step(b,dt,input={}){
 b.events.length=0;
 if(b.hitstop>0){b.hitstop=Math.max(0,b.hitstop-dt*1000);b.shake*=.9;return b;}
 b.t+=dt*1000;if(b.phase==='play')b.stats.time+=dt*1000;
 b.shake=b.shake>.2?b.shake*Math.pow(.004,dt):0;
 // after a perfect dodge the world slows; the hero does not
 const wdt=b.slow>0?dt*HERO.perfect.slowScale:dt;
 b.slow=Math.max(0,b.slow-dt*1000);
 updateHero(b,dt,input);
 const next=SECTIONS[b.section+1];
 if(!b.locked&&next&&b.hero.x>=next.trigger)startSection(b,b.section+1);
 heroSwing(b);
 const free=attackers(b,Math.min(4,2+Math.floor(Math.max(0,b.section)/3)));
 for(const e of b.enemies)updateEnemy(b,e,wdt,free.has(e.id));
 b.enemies=b.enemies.filter(e=>!(e.state==='vanish'&&e.timer>=(ENEMY_KINDS[e.kind].vanishMs??520)));
 updateShots(b,wdt);updateTrain(b,dt);updatePickups(b,dt);
 for(const p of b.props)p.flash=Math.max(0,p.flash-dt*1000);
 for(const f of b.fx)f.t+=dt*1000;
 b.fx=b.fx.filter(f=>f.t<f.life);
 if(b.chain.timer>0){b.chain.timer-=dt*1000;if(b.chain.timer<=0)b.chain.n=0;}
 if(b.locked){
  const live=b.enemies.filter(e=>e.state!=='vanish').length;
  const s=SECTIONS[b.section];
  if(b.wave+1<s.waves.length&&live<=1)nextWave(b);
  else if(!b.enemies.length&&b.wave+1>=s.waves.length){
   b.locked=false;b.cleared.add(s.id);emit(b,'section-clear',{id:s.id});
   if(b.section===SECTIONS.length-1&&b.phase==='play'){b.phase='won';b.rank=rankOf(b.stats);emit(b,'won',{rank:b.rank});}
  }
 }
 b.camera=cameraFor(b);
 return b;
}

// Back at the start of the section the hero fell in, at full health, with what they had.
export function retry(b){
 const s=b.section,keep=b.yen,cleared=b.cleared;
 const back=s>0?SECTIONS[s-1].gate-ALLEY.view*.5:160;
 const fresh=createBattle({seed:Math.floor(b.rng()*1e9),heroX:back,blessing:b.blessing,gear:b.gear,night:b.night});
 fresh.yen=keep;fresh.cleared=cleared;fresh.section=s-1;
 fresh.props=b.props;fresh.stats={...b.stats};
 fresh.hero.spirit=Math.max(b.hero.spirit,50);
 fresh.camera=cameraFor(fresh);
 return fresh;
}
