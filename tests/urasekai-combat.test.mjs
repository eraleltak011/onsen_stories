import test from 'node:test';
import assert from 'node:assert/strict';
import {createBattle,step,makeEnemy,SECTIONS,HERO,ENEMY_KINDS,rightLimit,retry,ALLEY,ZONES,CROSSING,trainState,rankOf,trackX,onTrack} from '../src/urasekai/combat.js';

const run=(b,ms,input={})=>{for(let t=0;t<ms;t+=16)step(b,.016,input);return b;};
const tap=(b,key)=>step(b,.016,{[key]:true});

test('walking to the first trigger starts a wave and shuts the alley at its gate',()=>{
 const b=createBattle();
 run(b,3000,{mx:1});
 assert.equal(b.section,0);
 assert.ok(b.locked);
 assert.equal(b.enemies.length,SECTIONS[0].waves[0].length);
 assert.ok(b.hero.x<=rightLimit(b));
});

test('three presses chain into the three-swing combo, the last one hitting for two',()=>{
 const b=createBattle();
 const e=makeEnemy('kitsune',b.hero.x+60,b.hero.z,()=>0);e.state='walk';e.cool=99999;b.enemies.push(e);
 const swings=[];
 for(let i=0;i<60;i++){
  const ev=step(b,.016,{attack:i%6===0}).events;
  for(const x of ev)if(x.type==='swing')swings.push(x.combo);
 }
 assert.deepEqual(swings.slice(0,3),[0,1,2]);
 assert.equal(e.hp,ENEMY_KINDS.kitsune.hp-4);
});

test('a shadow on the same row is hit once per swing, and goes away when out of health',()=>{
 const b=createBattle();
 const e=makeEnemy('kage',b.hero.x+50,b.hero.z,()=>0);e.state='walk';e.cool=99999;b.enemies.push(e);
 tap(b,'attack');run(b,300);
 assert.equal(e.hp,2);
 tap(b,'attack');run(b,300);tap(b,'attack');run(b,400);
 tap(b,'attack');run(b,900);
 assert.ok(!b.enemies.includes(e));
});

test('a swing on another depth row misses',()=>{
 const b=createBattle();
 const e=makeEnemy('kage',b.hero.x+50,b.hero.z+80,()=>0);e.state='walk';e.cool=99999;b.enemies.push(e);
 tap(b,'attack');run(b,300);
 assert.equal(e.hp,3);
});

test('a dodge passes through a strike untouched',()=>{
 const b=createBattle();
 const e=makeEnemy('kage',b.hero.x+40,b.hero.z,()=>0);e.state='strike';e.timer=0;e.face=-1;b.enemies.push(e);
 tap(b,'dodge');
 assert.equal(b.hero.state,'dodge');
 run(b,100);
 assert.equal(b.hero.hp,HERO.hp);
});

test('a strike hurts, and losing all health ends in a retry at the section start',()=>{
 const b=createBattle();
 b.hero.hp=1;
 const e=makeEnemy('kage',b.hero.x+40,b.hero.z,()=>0);e.state='strike';e.timer=0;e.face=-1;b.enemies.push(e);
 run(b,200);
 assert.equal(b.hero.state,'down');
 run(b,HERO.down.ms+200);
 assert.equal(b.phase,'lost');
 const again=retry(b);
 assert.equal(again.hero.hp,HERO.hp);
 assert.equal(again.phase,'play');
});

test('clearing the last section wins',()=>{
 const b=createBattle({heroX:ALLEY.length-300});
 b.section=SECTIONS.length-2;
 run(b,100,{mx:1});
 assert.equal(b.section,SECTIONS.length-1);
 for(const e of b.enemies)e.hp=0,e.state='vanish',e.timer=0;
 run(b,1200);
 assert.equal(b.phase,'won');
});

test('breaking a crate drops what it holds',()=>{
 const b=createBattle({heroX:600});
 b.hero.z=12;b.hero.face=1;
 const crate=b.props[0];
 tap(b,'attack');run(b,320);tap(b,'attack');run(b,500);
 assert.ok(crate.broken);
 assert.equal(b.pickups[0].kind,crate.drop);
});

const still=e=>{e.state='walk';e.cool=99999;return e;};

test('the stage is five zones end to end, and every section sits inside it in order',()=>{
 assert.equal(ZONES[0].from,0);assert.equal(ZONES.at(-1).to,ALLEY.length);
 for(let i=1;i<ZONES.length;i++)assert.equal(ZONES[i].from,ZONES[i-1].to);
 let last=0;
 for(const s of SECTIONS){
  assert.ok(s.trigger>last&&s.gate>s.trigger&&s.gate<=ALLEY.length,s.id);
  assert.ok(s.gate-s.trigger>=ALLEY.view*.45,s.id+' leaves room to fight');
  last=s.gate;
 }
});

test('the next wave comes when at most one of the last is left, and the section opens after the last wave',()=>{
 const b=createBattle({heroX:300});
 run(b,800,{mx:1});
 assert.equal(b.section,0);
 const first=[...b.enemies];
 first[0].hp=0;first[0].state='vanish';first[0].timer=0;
 run(b,50);
 assert.equal(b.wave,1);
 assert.equal(b.enemies.filter(e=>!first.includes(e)).length,SECTIONS[0].waves[1].length);
 for(const e of b.enemies)if(e.state!=='vanish')e.hp=0,e.state='vanish',e.timer=0;
 run(b,700);
 assert.ok(!b.locked);
 assert.ok(b.cleared.has('entry'));
});

test('attacking out of a run lunges forward and knocks the enemy down',()=>{
 const b=createBattle({heroX:200});
 run(b,300,{mx:1});
 const e=still(makeEnemy('kage',b.hero.x+90,b.hero.z,()=>0));b.enemies.push(e);
 const x0=b.hero.x;
 step(b,.016,{mx:1,attack:true});
 assert.equal(b.hero.move,'dash');
 run(b,300);
 assert.ok(b.hero.x>x0+40);
 assert.equal(e.hp,1);
 assert.equal(e.state,'down');
});

test('a knocked-down enemy bowls over the one behind it',()=>{
 const b=createBattle({heroX:200});
 const a=still(makeEnemy('kage',b.hero.x+60,b.hero.z,()=>0)),c=still(makeEnemy('kage',b.hero.x+130,b.hero.z,()=>0));
 b.enemies.push(a,c);
 b.hero.combo=2;b.hero.state='attack';b.hero.move='combo';b.hero.timer=HERO.combo[2].active[0];b.hero.hit=new Set();
 run(b,400);
 assert.equal(a.state==='down'||a.state==='vanish',true);
 assert.ok(c.hp<ENEMY_KINDS.kage.hp,'the one behind was hit');
});

test('a dodge just before a strike slows the world and readies a counter',()=>{
 const b=createBattle();
 const e=makeEnemy('kage',b.hero.x+40,b.hero.z,()=>0);e.state='strike';e.timer=0;e.face=-1;e.cool=99999;b.enemies.push(e);
 tap(b,'dodge');run(b,40);
 assert.ok(b.slow>0);
 assert.ok(b.hero.counter>0);
 assert.equal(b.stats.perfect,1);
 assert.equal(b.hero.hp,HERO.hp);
 tap(b,'attack');
 assert.equal(b.hero.move,'counter');
});

test('a full spirit gauge spins the umbrella and hits everyone around, three times',()=>{
 const b=createBattle({heroX:400});
 b.hero.spirit=100;
 const l=still(makeEnemy('ookage',b.hero.x-90,b.hero.z,()=>0)),r=still(makeEnemy('ookage',b.hero.x+90,b.hero.z,()=>0));
 b.enemies.push(l,r);
 tap(b,'special');
 assert.equal(b.hero.state,'spin');
 assert.equal(b.hero.spirit,0);
 run(b,HERO.spin.ms);
 assert.equal(l.hp,ENEMY_KINDS.ookage.hp-3);
 assert.equal(r.hp,ENEMY_KINDS.ookage.hp-3);
});

test('a heavy hit throws the hero down, and they get up untouchable',()=>{
 const b=createBattle();
 const e=makeEnemy('ookage',b.hero.x+60,b.hero.z,()=>0);e.state='strike';e.timer=0;e.face=-1;e.cool=99999;b.enemies.push(e);
 run(b,50);
 assert.equal(b.hero.state,'knocked');
 run(b,HERO.knocked.ms+150);   // plus the hit-stop
 assert.equal(b.hero.state,'getup');
 run(b,HERO.getup.ms+20);
 assert.equal(b.hero.state,'idle');
 assert.equal(b.hero.hp,HERO.hp-2);
});

test('the phantom train hits enemies on the crossing too',()=>{
 const b=createBattle({heroX:CROSSING.x-300});
 b.section=3;b.locked=true;
 const e=still(makeEnemy('kage',trackX(90),90,()=>0));e.hp=9;b.enemies.push(e);
 let passed=false;
 for(let t=0;t<CROSSING.period+200&&!passed;t+=16){e.x=trackX(90);step(b,.016,{});passed=trainState(b).phase==='pass'&&e.hp<9;}
 assert.ok(passed);
 assert.equal(e.hp,9-CROSSING.enemyDamage);
});
test('the track slants toward the viewer: what is on it depends on depth',()=>{
 assert.ok(onTrack(CROSSING.x,0)&&!onTrack(CROSSING.x+CROSSING.half+5,0));
 assert.ok(trackX(170)<CROSSING.x-80,'the near end of the rails is further left');
 assert.ok(onTrack(trackX(170),170)&&!onTrack(CROSSING.x+90,170));
});

test('the fox calls for help at half health',()=>{
 const b=createBattle({heroX:ALLEY.length-600});
 b.section=SECTIONS.length-1;b.locked=true;b.camera=ALLEY.length-ALLEY.view;
 const f=still(makeEnemy('kitsune',b.hero.x+300,b.hero.z,()=>0));b.enemies.push(f);
 f.hp=ENEMY_KINDS.kitsune.rageAt;
 run(b,20);
 assert.ok(f.rage);
 assert.equal(b.enemies.length,3);
});

test('chains count hits and the rank reads the run',()=>{
 const b=createBattle();
 const e=still(makeEnemy('kitsune',b.hero.x+60,b.hero.z,()=>0));b.enemies.push(e);
 for(let i=0;i<60;i++)step(b,.016,{attack:i%6===0});
 assert.equal(b.chain.n,3);
 assert.equal(rankOf({time:200000,hurt:0,maxChain:25,perfect:6}),'S');
 assert.equal(rankOf({time:900000,hurt:30,maxChain:2,perfect:0}),'C');
});
