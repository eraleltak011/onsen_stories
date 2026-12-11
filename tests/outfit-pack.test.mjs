import test from 'node:test';
import assert from 'node:assert/strict';
import {existsSync} from 'node:fs';
import {outfitFrame,outfitKeys,OUTFITS} from '../src/outfit-pack.js';

test('every outfit frame is on disk',()=>{
 for(const c of Object.keys(OUTFITS))for(const k of outfitKeys(c))assert.ok(existsSync(`public/art/hero/${k}.webp`),k);
});
test('profiles walk on two frames, left is mirrored, front and back stand and bob',()=>{
 assert.deepEqual(outfitFrame('raincoat',{state:'walk',row:2},'left'),{key:'outfits/raincoat/walk/right/02',flip:true});
 assert.deepEqual(outfitFrame('pajamas',{state:'walk',row:1},'down'),{key:'outfits/pajamas/stand/front/01',flip:false});
 assert.deepEqual(outfitFrame('pajamas',{state:'cheer',row:1},'right'),{key:'outfits/pajamas/stand/right/01',flip:false});
 assert.equal(outfitFrame('raincoat',null,'up',{seated:true}).key,'outfits/raincoat/sit/back/01');
 assert.equal(outfitFrame('ochre',null,'down'),null);
});
