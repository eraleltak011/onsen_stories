import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {npcCell,TALK_MS} from '../src/npc-anim.js';
import {parts} from '../src/townfolk.js';

const index=JSON.parse(readFileSync('public/art/npc-animations/manifest.json','utf8'));
test('every named NPC has an atlas and its still to fall back on',()=>{
 for(const id of Object.keys(index.characters)){
  const j=JSON.parse(readFileSync(`public/art/npc-animations/${id}/manifest.json`,'utf8'));
  assert.ok(existsSync(`public/art/npc-animations/${id}/${j.image}`),id);
  for(const a of ['idle','talk','nod'])assert.ok(j.actions[a]?.frames.length,id+':'+a);
 }
});
test('a greeting nods once, talks while the chat is open, then breathes',()=>{
 const {actions}=JSON.parse(readFileSync('public/art/npc-animations/keeper/manifest.json','utf8'));
 assert.equal(npcCell(actions,0,{since:10,talking:true}).state,'nod');
 assert.equal(npcCell(actions,0,{since:600,talking:true}).state,'talk');
 assert.equal(npcCell(actions,0,{since:600,talking:false}).state,'idle');
 assert.equal(npcCell(actions,0,{since:405+TALK_MS+10,talking:true}).state,'idle');
 assert.notDeepEqual(npcCell(actions,0).rect,npcCell(actions,700).rect);
});
test('every townsfolk outfit has walking sheets front, right and back',()=>{
 for(const wear of Object.keys(parts.wear))for(const v of ['front','right','back'])assert.ok(existsSync(`public/art/townfolk/walk/${wear}-${v}.webp`),wear+v);
});
