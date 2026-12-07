import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {blenderRides} from '../src/blender-art.js';
import {rideFor,rideAt,rideHero,rideDuration} from '../src/rides.js';
import {arrivingAt} from '../src/facilities.js';

const map=room=>JSON.parse(readFileSync(new URL('../public/maps/'+room+'.json',import.meta.url)));

test('every floor link in the mall has a measured ride at both ends',()=>{
 const links=[['mall-food','stairs-up','mall-style'],['mall-style','stairs-down','mall-food'],['mall-style','stairs-up','mall-books'],['mall-books','stairs-down','mall-style'],['station','mall-door','mall-food']];
 for(const [room,id,to] of links){
  const ride=rideFor(room,id);
  assert.ok(ride,room+':'+id+' has a ride');
  const spot=map(room).spots.find(s=>s.id===id);
  assert.ok(spot,room+':'+id+' is a spot');
  assert.equal(spot.room,to);
  assert.ok(ride.path.length>=3);
  for(const p of ride.path)assert.ok(p[0]>=0&&p[0]<=1440&&p[1]>=0&&p[1]<=811,room+':'+id+' stays on the plate');
  // the arrival on the other floor rides too (or is the mall's front entry from the station)
  const back=arrivingAt(to,room);
  if(to!=='mall-food'||room!=='station')assert.ok(rideFor(to,back),to+':'+back+' rides back');
 }
});

test('down rides sink behind the floor edge, up rides only fade',()=>{
 for(const [room,id] of [['mall-style','stairs-down'],['mall-books','stairs-down']]){
  const ride=rideFor(room,id);
  assert.equal(typeof ride.clip,'number');
  assert.equal(rideHero(ride,0).clip,null,'standing on the floor is never clipped');
  assert.equal(rideHero(ride,.97).clip,ride.clip);
 }
 const up=rideFor('mall-food','stairs-up');
 assert.equal(up.kind,'escalator');
 assert.equal(rideHero(up,.95).clip,null);
});

test('ride sampling starts on the spot, ends invisible and keeps a standing pose on escalators',()=>{
 const ride=rideFor('mall-food','stairs-up');
 assert.deepEqual([rideAt(ride,0).x,rideAt(ride,0).y],ride.path[0].slice(0,2));
 const end=rideAt(ride,1);assert.deepEqual([end.x,end.y],ride.path.at(-1).slice(0,2));
 assert.equal(rideHero(ride,0).alpha,1);
 assert.equal(rideHero(ride,1).alpha,0);
 assert.equal(rideHero(ride,.5).pose.row,0);
 const d=rideDuration(ride);assert.ok(d>=900&&d<=2200);
 assert.equal(rideFor('town','market-door'),null);
 assert.ok(Object.keys(blenderRides).length>=4);
});
