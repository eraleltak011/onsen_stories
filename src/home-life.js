import {createGameState,LEGACY_HOME_KEY} from './engine/game-state.js';
import {DECOR_STEPS,decorStep} from './home-decor.js';
// The old home save key. It is only read once, to fold it into the game save.
export const HOME_KEY=LEGACY_HOME_KEY;
// テスト中は多め（ユーザー指示 2026-12-11）。本番は500円前後に戻す。
export const POCKET_MONEY=5000;
export const OUTERWEAR=Object.freeze({ochre:'山吹色の上着',teal:'青緑の上着',raincoat:'青緑のレインコート',pajamas:'藤色のパジャマ'});
const COATS=Object.keys(OUTERWEAR);
// Home actions on top of the shared game state (flags home.coat, home.pocket-money,
// home.decor (the 模様替え step) and home.andon (lit), and the wallet). Accepts the game state, or a Storage for
// tests and older callers.
export function createHomeLife(source){
 const state=source?.wallet&&source?.flags?source:createGameState({storage:source});
 const coat=()=>{const v=state.flags.get('home.coat');return COATS.includes(v)?v:'ochre';};
 const decor=()=>{const v=state.flags.get('home.decor',0);return Number.isInteger(v)&&v>0&&v<DECOR_STEPS.length?v:0;};
 const claimed=()=>state.flags.has('home.pocket-money');
 return {
  get coat(){return coat();},get yen(){return state.wallet.yen;},get claimed(){return claimed();},
  get decor(){return decor();},get lit(){return decor()>0&&state.flags.has('home.andon');},
  changeCoat(){
   const next=COATS[(COATS.indexOf(coat())+1)%COATS.length];
   if(next!=='ochre')state.flags.set('home.coat',next);else state.flags.clear('home.coat');
   return OUTERWEAR[next];
  },
  rearrange(){
   const next=(decor()+1)%DECOR_STEPS.length;
   state.batch(()=>{if(next)state.flags.set('home.decor',next);else{state.flags.clear('home.decor');state.flags.clear('home.andon');}});
   return decorStep(next).say;
  },
  switchLamp(){
   if(!decor())return '';
   if(state.flags.has('home.andon')){state.flags.clear('home.andon');return '行灯の灯りを消した。';}
   state.flags.set('home.andon',true);return '行灯に灯りをともした。和紙が、ぽうっと明るくなる。';
  },
  takePocketMoney(){
   if(claimed())return 0;
   state.batch(()=>{state.flags.set('home.pocket-money');state.wallet.earn(POCKET_MONEY,'home.pocket-money');});
   return POCKET_MONEY;
  }
 };
}
const effects=Object.freeze({wardrobe:'着替える',desk:'机の引き出しを開ける',bed:'ひと休みする',cabinet:'模様替えする',andon:'行灯をつける'});
export function homeActionLabel(mapId,spot,life){
 if(mapId!=='home'||!spot||!Object.hasOwn(effects,spot.id))return null;
 if(spot.id==='andon')return life.lit?'行灯を消す':'行灯をつける';
 return spot.id==='desk'&&life.claimed?'机を調べる':effects[spot.id];
}
export function useHomeSpot(mapId,spot,life,tone){
 if(!homeActionLabel(mapId,spot,life))return null;
 if(spot.id==='wardrobe')return {message:life.changeCoat()+'に着替えた。',sound:'fabric-change'};
 if(spot.id==='cabinet')return {message:life.rearrange(),decor:true,sound:'furniture-settle'};
 if(spot.id==='andon')return {message:life.switchLamp(),sound:'lamp-click'};
 if(spot.id==='desk')return {sound:'drawer-slide',message:life.takePocketMoney()?'机の引き出しに残していた'+POCKET_MONEY.toLocaleString('ja-JP')+'円を、財布に入れた。':'引き出しには、町を描きかけた地図と短い鉛筆。'};
 if(tone==='night')return {tone:'day',message:'朝。窓から畳に、細い光が差しこんできた。'};
 return {tone:'night',message:'少し横になるつもりが、起きたら窓の外はもう夜だった。'};
}
