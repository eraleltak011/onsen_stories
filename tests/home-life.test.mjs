import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {arrivingAt} from '../src/facilities.js';
import {bathFloorTarget} from '../src/bath-collision.js';
import {outfitFor} from '../src/outfit.js';
import {projector,route,walkable} from '../src/space.js';
import {walkPortal} from '../src/walk-portals.js';
import {HOME_KEY,POCKET_MONEY,createHomeLife,homeActionLabel,useHomeSpot} from '../src/home-life.js';
import {SAVE_KEY} from '../src/engine/game-state.js';
import {withDecor,DECOR_STEPS} from '../src/home-decor.js';
const raw=id=>JSON.parse(readFileSync(new URL('../public/maps/'+id+'.json',import.meta.url)));
const home=raw('home'),lanes=raw('town'); // the back street is part of the town street
const spot=id=>home.spots.find(s=>s.id===id);
const storage=()=>{const saved=new Map();return {getItem:key=>saved.get(key),setItem:(key,v)=>saved.set(key,v)};};

test('home is connected both ways and returns clear of the automatic doorway',()=>{
 const rooms={home,town:lanes};
 const door=lanes.spots.find(s=>s.id==='home-lane');
 const back=lanes.spots.find(s=>s.id===arrivingAt('town','home'));
 assert.deepEqual(walkPortal('town',door,rooms),{to:'home',arrive:'genkan'});
 assert.deepEqual(walkPortal('home',spot('exit'),rooms),{to:'town',arrive:'from-home'});
 assert.notEqual(back.room,'home');
 assert.ok(route(lanes,lanes.spawn,door.at).length);
 assert.ok(route(lanes,back.at,door.at).length);
 assert.ok(route(home,spot('genkan').at,spot('exit').at).length);
});
test('every home action is in reach; wardrobe, futon, cabinet and desk are solid',()=>{
 for(const s of home.spots){assert.ok(walkable(home,...s.at),s.id);assert.ok(route(home,home.spawn,s.at),s.id);}
 for(const [x,y] of [[3,0],[1,8],[13,0],[15,7]]){
  assert.equal(walkable(home,x,y),false);
  assert.equal(bathFloorTarget(home,(x+.5)/home.cols,(y+.5)/home.rows),null);
 }
 assert.equal(bathFloorTarget(home,.5,-.03),null);
 const [x,y]=projector(home.projection).screen(7.5/16,10.5/11);
 assert.ok(x>=spot('exit').hit[0]&&x<=spot('exit').hit[2]&&y>=.77);
});
test('the wardrobe goes round four outfits and keeps them without overriding bath clothing',()=>{
 const db=storage(),life=createHomeLife(db),wardrobe=spot('wardrobe');
 assert.equal(life.coat,'ochre');
 assert.equal(homeActionLabel('home',wardrobe,life),'着替える');
 assert.equal(useHomeSpot('market',wardrobe,life,'day'),null);
 assert.match(useHomeSpot('home',wardrobe,life,'day').message,/青緑の上着/);
 assert.equal(createHomeLife(db).coat,'teal');
 assert.equal(outfitFor('home'),'casual');
 assert.equal(outfitFor('bath'),'bathwear');
 assert.match(useHomeSpot('home',wardrobe,life,'day').message,/レインコート/);
 assert.equal(createHomeLife(db).coat,'raincoat');
 assert.match(useHomeSpot('home',wardrobe,life,'day').message,/パジャマ/);
 assert.match(useHomeSpot('home',wardrobe,life,'day').message,/山吹/);
 assert.equal(createHomeLife(db).coat,'ochre');
});
test('the cabinet sets out the decor in steps; the andon lights only when it is out',()=>{
 const db=storage(),life=createHomeLife(db),cabinet=spot('cabinet');
 const andon={id:'andon',at:[2,3]};
 assert.equal(homeActionLabel('home',cabinet,life),'模様替えする');
 assert.equal(life.decor,0);
 assert.match(useHomeSpot('home',cabinet,life,'day').message,/行灯/);
 assert.equal(homeActionLabel('home',andon,life),'行灯をつける');
 useHomeSpot('home',andon,life,'night');
 assert.equal(createHomeLife(db).lit,true);
 for(let i=0;i<3;i++)useHomeSpot('home',cabinet,life,'day');
 assert.equal(life.decor,4);
 assert.match(useHomeSpot('home',cabinet,life,'day').message,/しまった/);
 assert.equal(life.decor,0);assert.equal(life.lit,false);
});
test('decor blocks its cells, adds its spots and leaves every home spot in reach',()=>{
 for(let step=0;step<DECOR_STEPS.length;step++){
  const map=withDecor(home,step);
  for(const s of map.spots){assert.ok(walkable(map,...s.at),step+':'+s.id);assert.ok(route(map,map.spawn,s.at),step+':'+s.id);}
 }
 const full=withDecor(home,4);
 assert.equal(walkable(full,1,3),false);assert.equal(walkable(full,9,1),false);assert.equal(walkable(full,6,5),true);
 assert.deepEqual(withDecor(full,0).spots.map(s=>s.id),home.spots.map(s=>s.id));
});
test('pocket money cannot be collected twice and sleeping advances the time',()=>{
 const db=storage(),life=createHomeLife(db);
 assert.equal(life.yen,0);
 assert.match(useHomeSpot('home',spot('desk'),life,'day').message,new RegExp(POCKET_MONEY.toLocaleString('ja-JP')+'円'));
 const reloaded=createHomeLife(db);
 assert.equal(reloaded.yen,POCKET_MONEY);
 assert.equal(homeActionLabel('home',spot('desk'),reloaded),'机を調べる');
 assert.match(useHomeSpot('home',spot('desk'),reloaded,'day').message,/地図/);
 assert.equal(reloaded.yen,POCKET_MONEY);
 assert.equal(useHomeSpot('home',spot('bed'),life,'day').tone,'night');
 assert.equal(useHomeSpot('home',spot('bed'),life,'night').tone,'day');
 // A corrupt save (and a corrupt old home save) starts from an empty wallet.
 db.setItem(HOME_KEY,'{bad');db.setItem(SAVE_KEY,'{bad');
 assert.equal(createHomeLife(db).yen,0);
});
