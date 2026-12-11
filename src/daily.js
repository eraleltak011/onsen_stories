// 今日のおねがい: each day one townsperson would like something from the supermarket.
// Buy it, hand it over, and they pay a little more than it cost (and remember you kindly).
// The pick follows the day number, so it is the same all day and changes after a night's sleep.
import {itemById} from './engine/items.js';
import {day} from './economy.js';

export const REQUESTS=Object.freeze([
 {who:'tama',name:'タマさん',where:'県道の歩道',item:'bread',reward:180,ask:'明日の朝のパン、買い忘れちゃって。丸パンをひとつ、お願いできる？',thanks:'これこれ。助かったわ、お駄賃ね。'},
 {who:'gen',name:'ゲンさん',where:'裏通り',item:'milk',reward:200,ask:'町内会の集まりに、牛乳を一本持っていきたくてね。',thanks:'冷えてるね。ありがとう、少ないけど取っておいて。'},
 {who:'natsu',name:'ナツさん',where:'スーパー',item:'produce',reward:240,ask:'カレーの野菜がひとつ足りないの。青果棚の、お願いできる？',thanks:'これで今夜はカレー！ お礼させて。'},
 {who:'sei',name:'セイさん',where:'県道の湯屋寄り',item:'milk',reward:200,ask:'湯上がりの牛乳を切らしちゃって。一本、頼めるかな。',thanks:'これだよ、これ。ありがとう、はいお代とお礼。'},
 {who:'mugi',name:'ムギさん',where:'裏通りの花壇',item:'produce',reward:240,ask:'花壇のお手伝いさんに、野菜をおすそわけしたくて。',thanks:'喜ぶと思う。ありがとう、これお礼。'},
 {who:'driver',name:'高瀬さん',where:'県道のバス停あたり',item:'bread',reward:180,ask:'休憩が短くてね。丸パンをひとつ、買ってきてもらえる？',thanks:'助かった、これで最終便まで走れる。お駄賃ね。'},
 {who:'yori',name:'ヨリさん',where:'スーパー',item:'milk',reward:200,ask:'パンに合わせる牛乳、レジが混んでて買いに行けなくて。',thanks:'ありがとう！ 売り場を離れられなくてさ。お礼ね。'}
]);
export function todaysRequest(state){
 const d=day(state),r=REQUESTS[(d-1)%REQUESTS.length];
 return {...r,day:d,done:state.flags.get('day.request-done')===d,itemName:itemById(r.item).name};
}
/** The hand-over in the townsperson's chat, if it is them today and you carry the thing. */
export function requestOffer(state,who){
 const r=todaysRequest(state);
 if(r.who!==who||r.done)return null;
 return {request:r,ready:state.inventory.has(r.item),label:r.itemName+'を渡す（今日のおねがい）'};
}
export function fulfil(state,who){
 const offer=requestOffer(state,who);
 if(!offer?.ready)return null;
 const r=offer.request;
 state.batch(()=>{
  if(!state.inventory.remove(r.item))return false;
  state.wallet.earn(r.reward,'request:'+r.who);
  state.flags.set('day.request-done',r.day);
 });
 return {line:r.thanks+'（'+r.reward+'円）',reward:r.reward};
}
