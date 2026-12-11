import test from 'node:test';
import assert from 'node:assert/strict';
import {existsSync} from 'node:fs';
import {outfitFrame,outfitKeys,OUTFITS} from '../src/outfit-pack.js';

test('every outfit frame is on disk',()=>{
 for(const c of Object.keys(OUTFITS))for(const k of outfitKeys(c))assert.ok(existsSync(`public/art/hero/${k}.webp`),k);
});
test('every facing walks on two frames, left is mirrored, gestures stand',()=>{
 assert.deepEqual(outfitFrame('raincoat',{state:'walk',row:2,step:3},'left'),{key:'outfits/raincoat/walk/right/03',flip:true});
 assert.deepEqual(outfitFrame('raincoat',{state:'walk',row:0,step:4},'right'),{key:'outfits/raincoat/walk/right/04',flip:false});
 assert.deepEqual(outfitFrame('pajamas',{state:'walk',row:1},'down'),{key:'outfits/pajamas/walk/front/01',flip:false});
 assert.deepEqual(outfitFrame('raincoat',{state:'walk',row:2},'up'),{key:'outfits/raincoat/walk/back/02',flip:false});
 assert.deepEqual(outfitFrame('pajamas',{state:'cheer',row:1},'right'),{key:'outfits/pajamas/stand/right/01',flip:false});
 assert.equal(outfitFrame('raincoat',null,'up',{seated:true}).key,'outfits/raincoat/sit/back/01');
 assert.equal(outfitFrame('ochre',null,'down'),null);
});
test('profile walks step through four frames on the 384 ms cycle, mirrored for left',async()=>{
 const {packFrame}=await import('../src/hero-pack.js');
 const {createVisitorMotion}=await import('../src/visitor-motion.js');
 const m=createVisitorMotion(),seen=[];
 for(let t=0;t<384*2;t+=12){m.update(12,{moving:true});const f=packFrame('casual',m.pose(),'left');if(m.pose().state==='walk'){assert.equal(f.flip,true);if(seen.at(-1)!==f.key)seen.push(f.key);}}
 const order=seen.map(k=>Number(k.slice(-1)));
 for(let i=1;i<order.length;i++)assert.equal(order[i],order[i-1]%4+1,order.join(','));
 for(const o of ['work','casual','towel'])for(let i=1;i<=4;i++)assert.ok(existsSync(`public/art/hero/${o}/walk/right/0${i}.webp`));
});
