import test from 'node:test';
import assert from 'node:assert/strict';
import {createBattle,step,makeEnemy,SECTIONS,HERO,ENEMY_KINDS,rightLimit,retry,ALLEY} from '../src/urasekai/combat.js';

const run=(b,ms,input={})=>{for(let t=0;t<ms;t+=16)step(b,.016,input);return b;};
const tap=(b,key)=>step(b,.016,{[key]:true});

test('walking to the first trigger starts a wave and shuts the alley at its gate',()=>{
 const b=createBattle();
 run(b,3000,{mx:1});
 assert.equal(b.section,0);
 assert.ok(b.locked);
 assert.equal(b.enemies.length,SECTIONS[0].enemies.length);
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
