// おすそわけ: handing a townsperson something from the bag. Each one has a favourite; giving it
// once makes them a friend (flag friend.<id>), and from then on they greet you differently.
// Anything else is politely refused, so nothing is lost by trying.
import {itemById} from './engine/items.js';
import {chatLine} from './chatter.js';

export const GIFTS=Object.freeze({
 tama:{likes:'milk',thanks:'あら、牛乳。今日の分、買い忘れてたの。ありがとうね。',
  friend:'また会えたね。あなたの顔を見ると、お風呂に行きたくなるのよ。',friendNight:'湯上がり？ 頬っぺたが赤いよ。冷えないうちに帰りなね。'},
 sei:{likes:'milk',thanks:'ラムネの気分だったけど……うん、湯上がりはやっぱり牛乳だな。ごちそうさま。',
  friend:'今日も湯に行く？ 水風呂は十数えてからがいいよ。',friendNight:'さっきの牛乳、ほんとにうまかった。今度はおごるよ。'},
 mugi:{likes:'produce',thanks:'わあ、つやつや。この緑、あじさいの葉っぱと同じ色だね。',
  friend:'花壇の土、少しふかふかにしたんだ。見ていってよ。',friendNight:'夜の花壇もいいでしょ。葉っぱの影がきれいなの。'},
 gen:{likes:'bread',thanks:'お、丸パン。会合の前に腹ごしらえだな。ありがとさん。',
  friend:'町内会の掲示板、そろそろ盆踊りの貼り紙を替えなきゃな。',friendNight:'夜回りの前に、湯屋の灯りを見ると落ち着くんだ。'},
 driver:{likes:'bread',thanks:'助かる、休憩のおやつにちょうどいい。次に乗るとき、手を振るよ。',
  friend:'今日の県道は空いてるよ。窓から田んぼがよく見える日だ。',friendNight:'最終便まで、あとひと回り。湯屋の前で待ってるね。'},
 yori:{likes:'produce',thanks:'野菜？ パン屋に野菜を持ってくる人、初めて。サンドイッチにしちゃおうかな。',
  friend:'今日のおすすめは丸パン。……って、いつも言ってるか。',friendNight:'売れ残りを並べ直してるところ。明日の朝もよろしくね。'},
 natsu:{likes:'produce',thanks:'ちょうど足りなかったんだ！ 今夜のカレー、具が一つ増えた。',
  friend:'カレーは二日目がおいしいって、ほんとかな。',friendNight:'今夜はカレー。台所から、いい匂いがしてる頃。'}
});
export const friendOf=(state,id)=>state.flags.has('friend.'+id);
/** The line a townsperson greets you with, warmer once you are friends. */
// n: how many times you have chatted before (chatter.js); friends alternate their warm line with the rest
export function folkLine(state,bio,tone,n=0){
 const g=GIFTS[bio.id];
 if(g&&friendOf(state,bio.id)&&n%2===0)return tone==='night'?g.friendNight:g.friend;
 return chatLine(bio,tone,n);
}
/** What you could hand this person now: their favourite if you carry it, else null. */
export function giftFor(state,id){
 const g=GIFTS[id];
 if(!g||friendOf(state,id)||!state.inventory.has(g.likes))return null;
 return {item:itemById(g.likes),label:itemById(g.likes).name+'をおすそわけする'};
}
export function giveGift(state,id){
 const offer=giftFor(state,id);
 if(!offer)return null;
 state.batch(()=>{if(!state.inventory.remove(offer.item.id))return false;state.flags.set('friend.'+id,true);});
 return {line:GIFTS[id].thanks,item:offer.item};
}
