import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {LIFE,planFrame,planLength,lifeAt,startLife,stopLife,tickLife} from '../src/life-actions.js';
import {lifeArt} from '../src/life-art-manifest.js';

test('every motion in the manifest has its frames on disk',()=>{
 for(const [m,a] of Object.entries(lifeArt))a.ms.forEach((_,i)=>{
  const f=`public/art/hero/life/${m}/${a.dir}/${String(i+1).padStart(2,'0')}.webp`;
  assert.ok(existsSync(f),f);
 });
});
test('the manifest table matches dot\'s manifests',()=>{
 for(const [m,a] of Object.entries(lifeArt)){
  const j=JSON.parse(readFileSync(`public/art/hero/life/${m}/manifest.json`,'utf8'));
  assert.deepEqual(a.ms,j.frames.map(f=>f.duration_ms),m);
 }
});
test('a soak steps in, then loops, with a sigh every few passes',()=>{
 const plan=[{m:'bath-enter'},{m:'bath-soak',n:Infinity,alt:'bath-sigh',after:4}];
 assert.equal(planFrame(plan,0).m,'bath-enter');
 assert.equal(planFrame(plan,600).m,'bath-soak');
 const enter=520,soak=1560;
 assert.equal(planFrame(plan,enter+soak*4+10).m,'bath-sigh');
 assert.equal(planFrame(plan,enter+soak*4+970+10).m,'bath-soak');
});
test('a timed plan ends on its last frame',()=>{
 const plan=[{m:'weigh'}];
 assert.equal(planLength(plan),1140);
 const f=planFrame(plan,5000);assert.equal(f.frame,3);assert.ok(f.done);
});
test('rests hold the first frame between passes',()=>{
 const plan=[{m:'tea-work',n:Infinity,rest:1900}];
 assert.equal(planFrame(plan,1020+500).frame,1);
});
const map={spots:[{id:'milk',at:[3,3]},{id:'bench',at:[5,5]}],water:[]};
test('the frames follow the outfit, and fall back to the stand-in without them',()=>{
 const work=lifeAt('lounge',map,[3,3],{worn:'work'}),casual=lifeAt('lounge',map,[3,3],{worn:'casual'});
 assert.equal(work.plan[0].m,'milk-work');assert.equal(casual.plan[0].m,'milk-casual');
 assert.equal(work.ms,planLength(work.plan)+500);
 assert.equal(lifeAt('lounge',map,[5,5],{worn:'casual'}).plan,null); // tea frames are work clothes only
 assert.equal(lifeAt('lounge',map,[3,3],{worn:'casual',coat:'teal'}).plan,null);
});
test('getting out of the tub plays the climb-out before it ends',()=>{
 const tub={spots:[],water:[{id:'large',near:[2,2],center:[.5,.5]}]};
 const s={};const a=lifeAt('bath',tub,[2,2],{worn:'towel'});
 startLife(s,a,0);assert.ok(s.act);
 assert.match(stopLife(s,5000),/湯から上がった/);
 assert.ok(s.act&&s.act.exit===5000);
 assert.equal(tickLife(s,5100),false);
 assert.equal(tickLife(s,5000+450+130),true);assert.equal(s.act,null);
});
test('every action names a plan',()=>{for(const a of LIFE)assert.ok(a.plan,a.id);});
