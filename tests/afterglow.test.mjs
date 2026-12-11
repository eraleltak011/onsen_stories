import test from 'node:test';
import assert from 'node:assert/strict';
import {createAfterglow,lifeEnded,glowLabel,milkLine,blessing,spend,warm,calm,SOAK_MS,SAUNA_MS,COLD_MS,REST_MS,STEP_GAP,WARM_MS} from '../src/afterglow.js';
import {LIFE} from '../src/life-actions.js';
import {createBattle,retry,HERO} from '../src/urasekai/combat.js';
import {recordRun} from '../src/urasekai/entry.js';
import {createGameState} from '../src/engine/game-state.js';
const act=id=>LIFE.find(a=>a.id===id);

test('a long hot soak leaves you warm for a while; a short one does not',()=>{
 const g=createAfterglow();
 assert.equal(lifeEnded(g,act('soak-large'),SOAK_MS-1,0),null);
 assert.equal(lifeEnded(g,act('soak-outdoor'),SOAK_MS,1000).kind,'warm');
 assert.ok(warm(g,1000+WARM_MS-1));assert.equal(warm(g,1000+WARM_MS),false);
 assert.match(milkLine(g,2000),/湯上がり/);assert.equal(glowLabel(g,2000),'湯上がり・ぽかぽか');
 assert.equal(lifeEnded(createAfterglow(),act('soak-cold'),60000,0),null,'cold water alone is not warmth');
});
test('sauna, then cold water, then a rest: ととのった, in order and in time',()=>{
 const g=createAfterglow();
 assert.equal(lifeEnded(g,act('sauna-rear'),SAUNA_MS,0).kind,'hot');
 assert.match(glowLabel(g,10),/水風呂/);
 assert.equal(lifeEnded(g,act('soak-cold'),COLD_MS,5000).kind,'cold');
 assert.equal(lifeEnded(g,act('fan-courtyard'),REST_MS,9000).kind,'calm');
 assert.ok(calm(g,9001));assert.equal(glowLabel(g,9001),'ととのった');
 assert.deepEqual(blessing(g,9001).hp,1);assert.equal(blessing(g,9001).spirit,100);
 spend(g);assert.equal(blessing(g,9002),null);
 // too slow between steps, or out of order
 const late=createAfterglow();lifeEnded(late,act('sauna-side'),SAUNA_MS,0);
 assert.equal(lifeEnded(late,act('soak-cold'),COLD_MS,STEP_GAP+1),null);
 const skip=createAfterglow();assert.equal(lifeEnded(skip,act('tea-lounge'),REST_MS,0),null);
});
test('裏世界 takes the blessing: an extra heart that milk can refill, kept on retry',()=>{
 const plain=createBattle({seed:1});assert.equal(plain.hero.hp,HERO.hp);assert.equal(plain.hero.spirit,0);
 const b=createBattle({seed:1,blessing:{hp:1,spirit:100}});
 assert.equal(b.hero.hp,HERO.hp+1);assert.equal(b.hero.maxHp,HERO.hp+1);assert.equal(b.hero.spirit,100);
 b.section=1;assert.equal(retry(b).hero.maxHp,HERO.hp+1);
 assert.equal(createBattle({blessing:{hp:9}}).hero.maxHp,HERO.hp+2,'capped');
});
test('cleared runs keep the best rank and time',()=>{
 const s=createGameState({storage:null});
 assert.equal(recordRun(s,{cleared:false,rank:'S',time:1}),null);
 assert.deepEqual(recordRun(s,{cleared:true,rank:'B',time:400000}),{better:true,faster:true});
 assert.deepEqual(recordRun(s,{cleared:true,rank:'C',time:300000}),{better:false,faster:true});
 assert.deepEqual(recordRun(s,{cleared:true,rank:'S',time:500000}),{better:true,faster:false});
 assert.equal(s.flags.get('urasekai.best-rank'),'S');assert.equal(s.flags.get('urasekai.best-time'),300000);assert.equal(s.flags.get('urasekai.clears'),3);
});
import {UMBRELLAS,equipped,chooseUmbrella,gearMods,owns} from '../src/urasekai/gear.js';
import {swingBox} from '../src/urasekai/combat.js';
test('umbrellas: bought once, chosen freely, and they change the swing',()=>{
 const s=createGameState({storage:null});
 assert.equal(equipped(s).id,'navy');
 assert.equal(chooseUmbrella(s,'vermilion').ok,false,'no money');
 s.wallet.earn(5000);
 assert.ok(chooseUmbrella(s,'vermilion').bought);assert.equal(s.wallet.yen,5000-800);assert.equal(equipped(s).id,'vermilion');
 assert.ok(chooseUmbrella(s,'navy').ok);assert.equal(equipped(s).id,'navy');
 assert.equal(chooseUmbrella(s,'vermilion').bought,undefined,'owned: no second charge');assert.equal(s.wallet.yen,4200);
 assert.ok(owns(s,'vermilion'));assert.equal(UMBRELLAS[0].price,0);
 const plain=createBattle({seed:1}),long=createBattle({seed:1,gear:gearMods(s)});
 for(const b of [plain,long]){b.hero.state='attack';b.hero.move='combo';b.hero.combo=0;b.hero.timer=120;}
 const w=b=>{const x=swingBox(b.hero);return x.x1-x.x0;};
 assert.ok(w(long)>w(plain)*1.1);
 assert.equal(retry(Object.assign(long,{section:1})).hero.gear.reach,gearMods(s).reach);
});
import {NIGHT,step,SECTIONS,ENEMY_KINDS} from '../src/urasekai/combat.js';
test('night alley: swapped and extra enemies, double coins, kept on retry',()=>{
 const day=createBattle({seed:3}),night=createBattle({seed:3,night:true});
 for(const b of [day,night]){b.hero.x=SECTIONS[0].trigger+10;step(b,.016,{});}
 assert.ok(night.enemies.length===day.enemies.length+1,'one more walker');
 assert.ok(night.enemies.every(e=>!NIGHT.swap[e.kind]),'no plain kage at night');
 night.section=1;assert.equal(retry(night).night,true);
 assert.ok(ENEMY_KINDS.kitsune.boss);
});
