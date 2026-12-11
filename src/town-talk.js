// The extra buttons in a conversation that touch the town's money and bag:
//   番台のおじいさん  タオルたたみを手伝う（一日一回）        economy.helpCounter
//   リユース店の井上さん 傘を見せてもらう → 傘の棚            umbrella-shop.js
//   住人              今日のおねがい / おすそわけ             daily.js / gifts.js
// main.js passes what it owns (who is talking, where, and how to react); this file owns the buttons.
import {helpCounter,helpedToday} from './economy.js';
import {giftFor,giveGift} from './gifts.js';
import {requestOffer,fulfil} from './daily.js';
import {mountUmbrellaShop} from './umbrella-shop.js';

export function mountTownTalk(doc,state,ctx){
 const $=s=>doc.querySelector(s);
 const castLine=$('#cast-line'),folkLine=$('#folk-line');
 const job=$('#cast-job'),umbrella=$('#cast-umbrella'),gift=$('#folk-gift'),request=$('#folk-request');
 const shop=mountUmbrellaShop($('#umbrella-shop'),state,{onResult(r){if(r.message)castLine.textContent=r.message;if(r.bought)ctx.cheer();}});
 umbrella.addEventListener('click',()=>{
  if(ctx.speaker()?.id!=='thrift')return;
  shop.open();umbrella.hidden=true;castLine.textContent='「裏のお稲荷さんの方へ行くなら、丈夫な傘がいいよ。どれも手入れしてある」';
 });
 function syncCast(who){
  umbrella.hidden=!(who?.id==='thrift'&&ctx.room()==='reuse');shop.close();
  job.hidden=!(who?.id==='keeper'&&ctx.room()==='entry');
  if(!job.hidden){const done=helpedToday(state);job.textContent=done?'お手伝いは済んだ':'タオルたたみを手伝う';job.disabled=done;}
 }
 job.addEventListener('click',()=>{
  const who=ctx.speaker();if(who?.id!=='keeper'||!ctx.besideSpeaker())return;
  const r=helpCounter(state);castLine.textContent=r.message;
  if(r.ok){ctx.cheer();ctx.expression();}
  syncCast(who);$('#cast-close').focus({preventScroll:true});ctx.repaint();
 });
 function syncFolk(id){
  const offer=giftFor(state,id);gift.hidden=!offer;
  if(offer)gift.textContent=offer.label;
  const ask=requestOffer(state,id);request.hidden=!ask?.ready;
  if(ask?.ready)request.textContent=ask.label;
 }
 function folkAnswer(r,id){
  folkLine.textContent=r.line;ctx.folkGesture(id);syncFolk(id);
  $('#folk-close').focus({preventScroll:true});
 }
 request.addEventListener('click',()=>{
  const id=ctx.folk();if(!id)return;
  const r=fulfil(state,id);if(!r)return;
  ctx.cheer();folkAnswer(r,id);
 });
 gift.addEventListener('click',()=>{
  const id=ctx.folk();if(!id)return;
  const r=giveGift(state,id);if(r)folkAnswer(r,id);
 });
 return {syncCast,syncFolk,closeShop:()=>shop.close()};
}
