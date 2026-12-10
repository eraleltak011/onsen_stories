import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {walkable} from '../src/space.js';
import {CAR_PATHS,CAR_SOUND,CAR_SPEED,CROSSINGS,carView,mustWait,pathLength,pointAt,soundTiming,swingGain,waterGain} from '../src/roadside-life.js';
const town=JSON.parse(readFileSync(new URL('../public/maps/town.json',import.meta.url)));
const inside=([x,y],[x0,y0,x1,y1])=>x>=x0&&x<=x1&&y>=y0&&y<=y1;
test('the car keeps to the road: never on a walkable cell outside the crossings',()=>{
 for(const path of Object.values(CAR_PATHS))for(let d=0;d<=pathLength(path);d+=.2){
  const [x,y]=pointAt(path,d).at,c=[Math.floor(x+.5),Math.floor(y+.5)];
  if(c[0]<0||c[0]>=town.cols||c[1]<0||c[1]>=town.rows)continue;
  if(walkable(town,...c))assert.ok(CROSSINGS.some(z=>inside([c[0]+.5,c[1]+.5],z)),'on foot cell '+c);
 }
});
test('the car gives way to someone on a crossing, and only then',()=>{
 const path=CAR_PATHS.east;let d=0;
 while(!mustWait(path,d,[[31,10]])&&d<pathLength(path))d+=.1;
 const [x]=pointAt(path,d).at;
 assert.ok(x<29.5&&x>26,'holds short of the main crosswalk at '+x);
 assert.equal(mustWait(path,d,[[20,4]]),false);
 assert.equal(mustWait(path,d,[]),false);
});
test('the pass sound peaks where the car is closest to the hero',()=>{
 const {start,distance}=soundTiming(CAR_PATHS.east,[20,5]);
 const peak=pointAt(CAR_PATHS.east,(start+CAR_SOUND.pass)*CAR_SPEED).at;
 assert.ok(Math.abs(peak[0]-20)<.5,'closest at x '+peak[0]);assert.ok(distance<5);
});
test('sprites face the way the car drives; gains fade with distance',()=>{
 assert.deepEqual(carView([1,0]),{view:'side',flip:false});
 assert.deepEqual(carView([-1,0]),{view:'side',flip:true});
 assert.equal(carView([0,1]).view,'front');assert.equal(carView([0,-1]).view,'back');
 assert.ok(waterGain([10,17])>.2&&waterGain([40,4])===0);
 assert.ok(swingGain([45,19])>.15&&swingGain([10,4])===0);
 const meta=JSON.parse(readFileSync(new URL('../public/art/sprites/town-car.json',import.meta.url)));
 for(const view of ['side','front','back']){assert.ok(meta[view].w>0);assert.ok(existsSync(new URL('../public/art/sprites/town-car-'+view+'.webp',import.meta.url)));}
 for(const n of ['water-channel-loop','swing-creak-01','swing-creak-02','swing-creak-03','kei-car-pass'])for(const ext of ['ogg','wav'])
  assert.ok(existsSync(new URL('../public/audio/roadside/'+n+'.'+ext,import.meta.url)),n+'.'+ext);
});
