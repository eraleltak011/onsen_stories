import test from 'node:test';
import assert from 'node:assert/strict';
import {createGameState} from '../src/engine/game-state.js';
import {BATH_FEE,TAB_LIMIT,HELP_WAGE,payBath,leaveBathhouse,payForLife,payVending,helpCounter,helpedToday,reward,checkout,nextDay,day,tab,LIFE_PRICES,RAMUNE_PRICE} from '../src/economy.js';
import {GIFTS,giftFor,giveGift,folkLine,friendOf} from '../src/gifts.js';
import {useItem,USES} from '../src/pocket.js';
import {createSaveBridge} from '../src/engine/save-bridge.js';
import {createErrands,ERRANDS} from '../src/errands.js';
import {createLostStory} from '../src/lost-and-found.js';
import {LIFE} from '../src/life-actions.js';
import {townfolk} from '../src/townfolk.js';

const memory=(init={})=>{const m=new Map(Object.entries(init));return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),map:m};};
const fresh=(yen=0)=>{const s=createGameState({storage:memory()});if(yen)s.wallet.earn(yen);return s;};

test('the bath fee is taken once per visit, and again after going out to the street',()=>{
 const s=fresh(500);
 assert.equal(payBath(s).paid,BATH_FEE);assert.equal(s.wallet.yen,500-BATH_FEE);
 assert.equal(payBath(s),null,'walking back into the changing room is free');
 leaveBathhouse(s);
 assert.equal(payBath(s).paid,BATH_FEE);assert.equal(s.wallet.yen,500-2*BATH_FEE);
});
test('short of money, the keeper keeps a tab, collected with the next fee and capped',()=>{
 const s=fresh(50);
 const r=payBath(s);assert.equal(r.paid,0);assert.equal(tab(s),BATH_FEE);assert.equal(s.wallet.yen,50);
 for(let i=0;i<10;i++){leaveBathhouse(s);payBath(s);}
 assert.equal(tab(s),TAB_LIMIT);
 s.wallet.earn(TAB_LIMIT+BATH_FEE);leaveBathhouse(s);
 const paid=payBath(s);assert.equal(paid.paid,TAB_LIMIT+BATH_FEE);assert.equal(tab(s),0);assert.match(paid.message,/ツケ/);
});
test('paid life actions use a carried bottle first, then money, else refuse without starting',()=>{
 for(const id of Object.keys(LIFE_PRICES))assert.ok(LIFE.some(a=>a.id===id),id+' is a real life action');
 const s=fresh();
 assert.equal(payForLife(s,'milk-lounge').ok,false);
 assert.equal(payForLife(s,'soak-large').ok,true,'free actions stay free');
 s.inventory.add('milk');
 const used=payForLife(s,'milk-lounge');assert.equal(used.used,'milk');assert.equal(s.inventory.count('milk'),0);
 s.wallet.earn(400);
 assert.equal(payForLife(s,'bento-station').spent,400);assert.equal(s.wallet.yen,0);
});
test('the vending machine charges for a ramune',()=>{
 const s=fresh(RAMUNE_PRICE);
 assert.equal(payVending(s).ok,true);assert.equal(s.wallet.yen,0);
 assert.equal(payVending(s).ok,false);
});
test('helping at the counter pays once a day; the next day opens it again',()=>{
 const s=fresh();
 assert.equal(day(s),1);
 assert.equal(helpCounter(s).earned,HELP_WAGE);assert.ok(helpedToday(s));
 assert.equal(helpCounter(s).ok,false);assert.equal(s.wallet.yen,HELP_WAGE);
 assert.equal(nextDay(s),2);assert.equal(helpedToday(s),false);
 assert.equal(helpCounter(s).ok,true);assert.equal(s.wallet.yen,2*HELP_WAGE);
});
test('rewards are paid once',()=>{
 const s=fresh();
 assert.equal(reward(s,'errand.towels').yen,300);assert.equal(reward(s,'errand.towels'),null);
 assert.equal(reward(s,'nope'),null);assert.equal(s.wallet.yen,300);
 for(const e of ERRANDS)assert.ok(reward(s,'errand.'+e.id)||e.id==='towels',e.id+' has a reward');
});
test('checkout pays for everything at once or nothing',()=>{
 const s=fresh(200);
 const short=checkout(s,['produce','bread']);assert.equal(short.ok,false);assert.equal(s.wallet.yen,200);assert.equal(s.inventory.count('bread'),0);
 const ok=checkout(s,['bread']);assert.equal(ok.ok,true);assert.equal(s.wallet.yen,80);assert.equal(s.inventory.count('bread'),1);
});
test('a favourite gift makes a friend and changes the greeting; other things are not offered',()=>{
 for(const id of Object.keys(GIFTS))assert.ok(Object.values(townfolk).flat().some(c=>c.id===id),id+' is a townsperson');
 const s=fresh(),bio=Object.values(townfolk).flat().find(c=>c.id==='gen');
 assert.equal(giftFor(s,'gen'),null);
 s.inventory.add('milk');assert.equal(giftFor(s,'gen'),null,'gen wants bread');
 s.inventory.add('bread');assert.match(giftFor(s,'gen').label,/丸パン/);
 assert.equal(folkLine(s,bio,'day'),bio.line);
 assert.ok(giveGift(s,'gen'));assert.ok(friendOf(s,'gen'));assert.equal(s.inventory.count('bread'),0);
 assert.equal(folkLine(s,bio,'day'),GIFTS.gen.friend);assert.equal(folkLine(s,bio,'night'),GIFTS.gen.friendNight);
 s.inventory.add('bread');assert.equal(giftFor(s,'gen'),null,'once is enough');
});
test('using bread or milk from the bag consumes one; produce is kept for giving',()=>{
 const s=fresh();s.inventory.add('bread',2);s.inventory.add('produce');
 assert.ok(useItem(s,'bread'));assert.equal(s.inventory.count('bread'),1);
 assert.equal(useItem(s,'produce'),null);assert.equal(USES.produce,undefined);
});
test('the save bridge adopts old progress once and keeps it in the one save',()=>{
 const legacy=memory({'konetsuchi-errands-v1':'{"towels":2}','konetsuchi.lost-mitten.v1':'1','konetsuchi-people-met-v1':'["keeper","tama"]','konetsuchi-fieldnotes-v1':'{}'});
 const store=memory(),s=createGameState({storage:store}),bridge=createSaveBridge(s,legacy);
 assert.equal(createErrands(bridge).list().find(q=>q.id==='towels').progress,2);
 assert.equal(createLostStory(bridge).step,1);
 assert.deepEqual(JSON.parse(bridge.getItem('konetsuchi-people-met-v1')).sort(),['keeper','tama']);
 assert.equal(s.flags.get('met.keeper'),true);
 assert.equal(bridge.getItem('konetsuchi-fieldnotes-v1'),'{}','photos pass through');
 // progress now lands in the game save
 const lost=createLostStory(bridge);lost.advance({room:'market',actor:'grocer'});
 assert.equal(s.flags.get('story.lost-mitten.step'),2);
 assert.equal(JSON.parse(store.getItem('konetsuchi.save.v1')).flags['story.lost-mitten.step'],2);
 // a reset stays a reset: the old key is not adopted again
 assert.equal(legacy.getItem('konetsuchi.lost-mitten.v1'),null,'the old key is gone');
 s.reset();
 assert.equal(createLostStory(bridge).step,0);
});
import {REQUESTS,todaysRequest,requestOffer,fulfil} from '../src/daily.js';
import {itemById} from '../src/engine/items.js';
test('今日のおねがい: one townsperson a day, worth a little more than it costs, once',()=>{
 const people=Object.values(townfolk).flat().map(c=>c.id);
 for(const r of REQUESTS){assert.ok(people.includes(r.who),r.who);assert.ok(r.reward>itemById(r.item).price,r.who+' pays back more than the price');}
 const s=fresh(),r=todaysRequest(s);
 assert.equal(r.who,REQUESTS[0].who);
 assert.equal(requestOffer(s,'nobody'),null);
 assert.equal(requestOffer(s,r.who).ready,false);assert.equal(fulfil(s,r.who),null);
 s.inventory.add(r.item);
 assert.equal(fulfil(s,r.who).reward,r.reward);assert.equal(s.wallet.yen,r.reward);
 assert.equal(requestOffer(s,r.who),null);assert.ok(todaysRequest(s).done);
 nextDay(s);assert.equal(todaysRequest(s).who,REQUESTS[1].who);assert.equal(todaysRequest(s).done,false);
});
import {MORE,countTalk,chatLine,talks} from '../src/chatter.js';
test('townsfolk say something new on later chats, and friends alternate',()=>{
 const folk=Object.values(townfolk).flat();
 for(const id of Object.keys(MORE))assert.ok(folk.some(c=>c.id===id),id);
 const s=fresh(),bio=folk.find(c=>c.id==='tama');
 assert.equal(countTalk(s,'tama'),0);assert.equal(countTalk(s,'tama'),1);assert.equal(talks(s,'tama'),2);
 assert.equal(chatLine(bio,'day',0),bio.line);
 assert.equal(chatLine(bio,'day',1),MORE.tama.day[0]);assert.equal(chatLine(bio,'day',2),MORE.tama.day[1]);assert.equal(chatLine(bio,'day',3),bio.line);
 assert.equal(chatLine(bio,'night',1),MORE.tama.night[0]);
 s.inventory.add('milk');giveGift(s,'tama');
 assert.equal(folkLine(s,bio,'day',0),GIFTS.tama.friend);assert.equal(folkLine(s,bio,'day',1),MORE.tama.day[0]);
});
import {todayRows} from '../src/today.js';
test('the day card follows the day: help, request, bath, 裏世界, and a tab when there is one',()=>{
 const s=fresh();
 assert.deepEqual(todayRows(s).map(r=>r.id),['help','request','bath','urasekai']);
 assert.ok(todayRows(s).every(r=>!r.done));
 helpCounter(s);assert.equal(todayRows(s).find(r=>r.id==='help').done,true);
 assert.match(todayRows(s,{glow:'ととのった'}).find(r=>r.id==='bath').text,/ととのった/);
 payBath(s);assert.equal(todayRows(s).at(-1).id,'tab');
});
import {CAST_MORE,castChat,noticeLine} from '../src/chatter.js';
import {cast} from '../src/cast.js';
test('named people rotate their talk and notice the hero every other chat',()=>{
 const ids=Object.values(cast).map(c=>c.id);
 for(const id of Object.keys(CAST_MORE))assert.ok(ids.includes(id),id);
 assert.equal(castChat('keeper','usual',0,{}),'usual');
 assert.equal(castChat('keeper','usual',1,{}),CAST_MORE.keeper[0]);
 assert.match(castChat('keeper','usual',1,{tab:200}),/ツケが200円/);
 assert.equal(castChat('keeper','usual',2,{tab:200}),CAST_MORE.keeper[1]);
 assert.match(castChat('keeper','usual',0,{tab:200}),/ツケ/,'first chat: the notice stands in for the usual line');
 assert.equal(noticeLine('thrift',{umbrella:'navy',yen:100}),'');
 assert.match(noticeLine('senpai',{warm:true,calm:true}),/ととのった/);
});
