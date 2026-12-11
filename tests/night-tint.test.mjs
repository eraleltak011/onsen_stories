import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {NIGHT,tinted,tintedArt} from '../src/night-tint.js';

test('night tint leaves images alone outside a browser or without a filter',()=>{
 const img={naturalWidth:4,complete:true},art={a:img};
 assert.equal(tinted(img),img);assert.equal(tinted(img,''),img);
 assert.equal(tintedArt(art),art);assert.equal(NIGHT,'brightness(.84) saturate(.88)');
});
test('sprites are darkened through the baked copy, not a per-draw canvas filter',()=>{
 const offenders=readdirSync('src').filter(f=>f.endsWith('.js')&&f!=='night-tint.js')
  .filter(f=>/\.filter\s*=\s*['"`]brightness/.test(readFileSync('src/'+f,'utf8')));
 assert.deepEqual(offenders,[]);
});
