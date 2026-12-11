// 今日のこと: the card at the top of the notebook that says what the day holds — the 番台,
// today's request, the bath and 裏世界 — so the town's loops can be found without a manual.
import {day,helpedToday,tab} from './economy.js';
import {todaysRequest} from './daily.js';
import {equipped} from './urasekai/gear.js';

/** The rows of the card, plain data (tested). glow: the afterglow chip text, '' if none. */
export function todayRows(state,{glow=''}={}){
 const r=todaysRequest(state),rows=[];
 rows.push({id:'help',done:helpedToday(state),text:helpedToday(state)?'番台のお手伝い、済み。':'番台のおじいさんに声をかけて、タオルたたみを手伝う（150円）'});
 rows.push({id:'request',done:r.done,text:r.done?r.name+'に'+r.itemName+'を届けた。':r.name+'（'+r.where+'）に'+r.itemName+'を届ける（お礼'+r.reward+'円）'});
 rows.push({id:'bath',done:!!glow,text:glow?'いまは「'+glow+'」。冷めないうちに、お稲荷さんの鳥居へ。':'湯にゆっくり浸かる。サウナ→水風呂→ひと休みで「ととのう」'});
 const u=equipped(state),best=state.flags.get('urasekai.best-rank');
 rows.push({id:'urasekai',done:state.flags.has('story.urasekai.cleared'),text:'裏世界の路地へ（'+u.name+(best?'・ベスト'+best:'')+'）'});
 if(state.flags.has('story.urasekai.cleared'))rows.push({id:'urasekai-night',done:state.flags.has('story.urasekai.night-cleared'),text:'夜に鳥居をくぐると、路地の影が濃くなる。お金は倍。'});
 if(tab(state))rows.push({id:'tab',done:false,text:'番台のツケ '+tab(state)+'円。次の入浴のときに払う。'});
 return rows;
}
export function mountToday(host,state,{glow=()=>''}={}){
 const doc=host.ownerDocument;
 const head=doc.createElement('h2'),list=doc.createElement('ul');
 head.className='today__title';list.className='today__list';host.replaceChildren(head,list);
 function render(){
  head.textContent=day(state)+'日目の手帳';
  list.replaceChildren(...todayRows(state,{glow:glow()}).map(row=>{
   const li=doc.createElement('li');li.className='today__row';li.dataset.row=row.id;li.dataset.done=String(row.done);
   li.textContent=row.text;return li;
  }));
 }
 state.subscribe(()=>queueMicrotask(render));
 render();
 return render;
}
