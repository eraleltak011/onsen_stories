// 町のお金の出入り: what costs money in town and the bathhouse, and where it comes from.
// Everything goes through the game state (wallet, inventory, flags); nothing here touches the DOM.
//
// Out: the bath fee at the 番台 (taken when you walk into the changing room, once per visit),
//      milk at the fridges, a ramune from the vending machine, the station bento, a coffee...
// In:  pocket money at home, helping at the 番台 once a day, a small thank-you for each errand
//      and the lost mitten, and the coins picked up in 裏世界.
// Prices are game prices (仮), chosen so a day of helping covers a bath and a bottle of milk.
import {itemById} from './engine/items.js';

export const BATH_FEE=200;
export const TAB_LIMIT=1000;      // the keeper writes at most this much in the book
export const HELP_WAGE=150;
// 暮らしのしぐさ that cost something; ids from life-actions.js. item: an inventory item that can be used instead.
export const LIFE_PRICES=Object.freeze({
 'milk-lounge':{yen:150,item:'milk',what:'びんの牛乳'},
 'milk-shop':{yen:150,item:'milk',what:'びんの牛乳'},
 'bento-station':{yen:400,what:'駅弁'},
 'onigiri-river':{yen:120,what:'おにぎり'},
 'coffee-books':{yen:250,what:'コーヒー'},
 'phone-park':{yen:10,what:'電話'}
});
export const RAMUNE_PRICE=itemById('ramune')?.price??130;
// One-off thank-yous; the flag reward.<key> keeps each from being paid twice.
export const REWARDS=Object.freeze({
 'errand.towels':{yen:300,line:'お駄賃に300円もらった。'},
 'errand.umbrella':{yen:300,line:'お礼に300円もらった。'},
 'errand.book':{yen:300,line:'お駄賃に300円もらった。'},
 'lost-mitten':{yen:200,line:'青木さんから、お礼にと200円を渡された。'},
 'urasekai.first-clear':{yen:500,line:'お稲荷さんの賽銭箱の横に、500円玉がひとつ置いてあった。'},
 'urasekai.night-clear':{yen:800,line:'夜の賽銭箱の横に、古い銀貨が一枚。両替したら800円になった。'}
});

const yen=n=>n.toLocaleString('ja-JP')+'円';
export const day=state=>{const v=state.flags.get('day.count',1);return Number.isInteger(v)&&v>0?v:1;};
export const tab=state=>{const v=state.flags.get('bath.tab',0);return Number.isInteger(v)&&v>0?v:0;};

/** The next morning: a new day, the 番台 needs help again. */
export function nextDay(state){
 const d=day(state)+1;
 state.batch(()=>{state.flags.set('day.count',d);state.flags.clear('day.helped');});
 return d;
}

/** Walking into the changing room: pay the fee (and any old tab), or the keeper writes it down. */
export function payBath(state){
 if(state.flags.has('visit.bath-paid'))return null;
 const owed=tab(state),total=BATH_FEE+owed;
 if(state.wallet.canAfford(total)){
  state.batch(()=>{state.wallet.spend(total,'bath');state.flags.clear('bath.tab');state.flags.set('visit.bath-paid',true);});
  return {paid:total,message:'番台で入浴料'+yen(BATH_FEE)+'を払った。'+(owed?'この前のツケ'+yen(owed)+'も、いっしょに。':'')};
 }
 // short of money: the fee goes in the book (the keeper stops adding past TAB_LIMIT)
 const next=Math.min(TAB_LIMIT,owed+BATH_FEE);
 state.batch(()=>{state.flags.set('bath.tab',next);state.flags.set('visit.bath-paid',true);});
 return {paid:0,tab:next,message:'「財布が軽いなら、ツケにしとくよ」番台のおじいさんが帳面に書きつけた。（ツケ '+yen(next)+'）'};
}
/** Out to the street: the next time in, the fee is due again. */
export function leaveBathhouse(state){state.flags.clear('visit.bath-paid');}

/** Before a life action starts: pay for it, use one you carry, or say why not. */
export function payForLife(state,id){
 const price=LIFE_PRICES[id];
 if(!price)return {ok:true};
 if(price.item&&state.inventory.has(price.item)){
  state.inventory.remove(price.item);
  return {ok:true,used:price.item,message:'持ってきた'+price.what+'を開けた。'};
 }
 if(!state.wallet.spend(price.yen,'life:'+id))return {ok:false,message:price.what+'は'+yen(price.yen)+'。財布の中が足りない……。'};
 return {ok:true,spent:price.yen};
}
export const lifePrice=id=>LIFE_PRICES[id]??null;

/** The roadside vending machine. */
export function payVending(state){
 if(state.wallet.spend(RAMUNE_PRICE,'vending:ramune'))return {ok:true};
 return {ok:false,message:'ラムネは'+yen(RAMUNE_PRICE)+'。小銭を数えたけれど、足りなかった。'};
}

/** Helping at the 番台 (folding towels): once a day. */
export const helpedToday=state=>state.flags.get('day.helped')===day(state);
export function helpCounter(state){
 if(helpedToday(state))return {ok:false,message:'「今日はもう十分だ。湯に浸かってきな」'};
 state.batch(()=>{state.flags.set('day.helped',day(state));state.wallet.earn(HELP_WAGE,'help:counter');});
 return {ok:true,earned:HELP_WAGE,message:'脱衣所のタオルを、端をそろえてたたんだ。「助かったよ」と'+yen(HELP_WAGE)+'。'};
}

/** A thank-you that is paid once. */
export function reward(state,key){
 const r=REWARDS[key],flag='reward.'+key;
 if(!r||state.flags.has(flag))return null;
 state.batch(()=>{state.flags.set(flag,true);state.wallet.earn(r.yen,'reward:'+key);});
 return {yen:r.yen,line:r.line};
}

/** The supermarket checkout: every picked item, paid at once, into the bag (inventory). */
export function checkout(state,ids){
 const items=ids.map(itemById).filter(Boolean);
 if(!items.length)return {ok:false,message:''};
 const total=items.reduce((n,item)=>n+item.price,0);
 const full=items.find(item=>state.inventory.room(item.id)<1);
 if(full)return {ok:false,message:full.name+'は、もう持ちきれない。'};
 if(!state.wallet.canAfford(total))return {ok:false,message:'お会計は'+yen(total)+'。「あら、ちょっと足りないみたい」'};
 state.batch(()=>{
  if(!state.wallet.spend(total,'market'))return false;
  for(const item of items)if(!state.inventory.add(item.id))return false;
 });
 return {ok:true,spent:total,message:yen(total)+'を払って、紙袋に包んでもらった。'};
}
export const basketTotal=ids=>ids.reduce((n,id)=>n+(itemById(id)?.price??0),0);
