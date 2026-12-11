import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {exitDirection} from '../src/walk-portals.js';

const map=room=>JSON.parse(readFileSync(new URL('../public/maps/'+room+'.json',import.meta.url)));
const dir=(room,id)=>{const m=map(room);return exitDirection(m,m.spots.find(s=>s.id===id));};

test('doors lead out the way they face on the grid',()=>{
 assert.equal(dir('river','river-entry'),'down');      // front row: walk back out toward the camera
 assert.equal(dir('station','bus-door'),'down');
 assert.equal(dir('hallway','front'),'down');
 assert.equal(dir('mall-books','stairs-down'),'up');   // a stairwell set into the floor leads up/away
 assert.equal(dir('town','market-door'),'up');
});

test('every door in every map has an exit direction',()=>{
 for(const f of ['river','station','hallway','town','mall-food','mall-style','mall-books','entry','changing','courtyard','lounge','shop','office','market','reuse','pachinko','home','outdoor','sauna']){
  const m=map(f);
  for(const s of m.spots.filter(s=>s.room))assert.ok(['up','down','left','right'].includes(exitDirection(m,s)),f+':'+s.id);
 }
});
test('a spot can say which way it leads when the grid cannot',async()=>{
 const {exitDirection:exit}=await import('../src/walk-portals.js');
 const map={cols:66,rows:23};
 assert.equal(exit(map,{at:[63,11]}),'up');
 assert.equal(exit(map,{at:[63,11],out:'down'}),'down');
 const town=JSON.parse((await import('node:fs')).readFileSync('public/maps/town.json','utf8'));
 for(const id of ['home-lane','from-home'])assert.equal(exit(town,town.spots.find(s=>s.id===id)),'down',id);
});
