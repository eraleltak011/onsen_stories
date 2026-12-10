import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {walkable} from '../src/space.js';
import {objectAt,objectNear,objectsOf} from '../src/scene-objects.js';
const town=JSON.parse(readFileSync(new URL('../public/maps/town.json',import.meta.url)));
const OPEN=new Set(['canal-rail','park-hedge','home-sign']);   // hand-made blocks, or the way home
test('every town object has a mask, a plate rect, its feet inside that rect and a name',()=>{
 assert.ok(objectsOf(town).length>=15);
 const ids=new Set();
 for(const o of objectsOf(town)){
  assert.ok(!ids.has(o.id),'unique '+o.id);ids.add(o.id);
  assert.ok(o.label,'label '+o.id);
  assert.ok(existsSync(new URL(`../public/art/sprites/${o.mask}.webp`,import.meta.url)),'mask '+o.mask);
  const [x,y,w,h]=o.rect;
  assert.ok(o.foot[1]>=y&&o.foot[1]<=y+h+12,'feet in rect '+o.id);
 }
});
test('objects cannot be walked through: their footprint cells are blocked',()=>{
 for(const o of objectsOf(town)){
  if(OPEN.has(o.id))continue;
  const [c,r,w,h]=o.cells;
  for(let x=c;x<c+w;x++)for(let y=r;y<r+h;y++)assert.equal(walkable(town,x,y),false,o.id+' at '+x+','+y);
 }
});
test('the bridge and the park gate stay open; spots are still reachable on foot',()=>{
 assert.ok(walkable(town,6,18)||walkable(town,7,18),'bridge');
 assert.ok(walkable(town,50,18)||walkable(town,51,18),'park gate');
 for(const sp of town.spots.filter(s=>!s.room))assert.ok(walkable(town,...sp.at),'spot '+sp.id+' '+sp.at);
});
test('objectNear finds the object beside a cell, objectAt the one under it',()=>{
 const mirror=objectsOf(town).find(o=>o.id==='curve-mirror'),[c,r]=mirror.cells;
 assert.equal(objectNear(town,[c,r+1])?.id,'curve-mirror');
 assert.equal(objectAt(town,[c,r])?.id,'curve-mirror');
 assert.equal(objectNear(town,[c,r+3]),null);
});
