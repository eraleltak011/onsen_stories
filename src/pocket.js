// 財布と持ち物: the wallet chip on the stage (with a +/- flash when money moves) and the
// 持ち物 page in the notebook (what is in the bag, the day, the tab at the 番台).
// Reads and changes the game only through the game state.
import {day,tab,helpedToday} from './economy.js';
import {todaysRequest} from './daily.js';

// Using something from the bag. Produce wants a kitchen, so it is kept for giving.
export const USES=Object.freeze({
 bread:{label:'食べる',line:'丸パンをちぎって、ひと口。ほんのり甘い。'},
 milk:{label:'飲む',line:'ふたをぽんと開けて、ごく、ごく。ぷはっ。'},
 ramune:{label:'飲む',line:'ビー玉をぽんと落として、しゅわっ。'}
});
export function useItem(state,id){
 const use=USES[id];
 if(!use||!state.inventory.remove(id))return null;
 return {line:use.line,item:id};
}
const yen=n=>n.toLocaleString('ja-JP')+'円';

export function mountWallet(chip,state){
 const doc=chip.ownerDocument;
 function render(){
  const owed=tab(state);
  const text='財布　'+yen(state.wallet.yen)+(owed?'　／ツケ '+yen(owed):'');
  if(chip.textContent!==text){chip.textContent=text;}
 }
 function flash(delta){
  const el=doc.createElement('span');el.className='wallet-delta';el.dataset.sign=delta>0?'plus':'minus';
  el.textContent=(delta>0?'+':'−')+yen(Math.abs(delta));el.setAttribute('aria-hidden','true');
  chip.after(el);setTimeout(()=>el.remove(),1700);
 }
 state.subscribe(change=>{
  if(change.type==='wallet'||change.type==='load'||change.type==='reset'||(change.type==='flag'&&change.name==='bath.tab'))queueMicrotask(render);
  if(change.type==='wallet'&&change.reason!=='debug')flash(change.delta);
 });
 chip.hidden=false;render();
 return render;
}

export function mountPocket(host,state,{onUse=()=>{}}={}){
 const doc=host.ownerDocument;
 const make=(tag,cls,txt)=>{const el=doc.createElement(tag);if(cls)el.className=cls;if(txt!=null)el.textContent=txt;return el;};
 const summary=make('summary','pocket-summary');
 const title=make('b','pocket-caption','財布と持ち物'),brief=make('span','pocket-brief');
 summary.append(title,brief);
 const body=make('div','pocket-body');
 const facts=make('dl','pocket-facts'),list=make('ul','pocket-list'),empty=make('p','pocket-empty','紙袋は空っぽ。県道のミニスーパーで買いものができる。');
 const tips=make('p','pocket-tips','入浴料は脱衣所に入るときに番台で。番台のおじいさんに声をかけると、一日一回お手伝いができる。');
 body.append(facts,list,empty,tips);host.replaceChildren(summary,body);
 function urasekaiFacts(){
  const rank=state.flags.get('urasekai.best-rank'),time=state.flags.get('urasekai.best-time');
  if(!rank&&!time)return [];
  const clock=Number.isFinite(time)?Math.floor(time/60000)+'分'+String(Math.floor(time/1000)%60).padStart(2,'0')+'秒':'';
  return fact('裏世界の記録',[rank?'ランク'+rank:'',clock,'（'+state.flags.get('urasekai.clears',0)+'回）'].filter(Boolean).join(' '));
 }
 function requestFacts(){
  const r=todaysRequest(state);
  return fact('今日のおねがい',r.done?r.name+'に届けた。':r.name+'（'+r.where+'）が'+r.itemName+'をほしがっている。お礼 '+yen(r.reward));
 }
 function fact(term,value){const dt=make('dt',null,term),dd=make('dd',null,value);return [dt,dd];}
 function render(){
  const items=state.inventory.list().filter(x=>x.item);
  brief.textContent=yen(state.wallet.yen)+'・'+day(state)+'日目';
  facts.replaceChildren(...fact('所持金',yen(state.wallet.yen)),...fact('今日',day(state)+'日目'+(helpedToday(state)?'（お手伝い済み）':'')),
   ...requestFacts(),...(tab(state)?fact('番台のツケ',yen(tab(state))):[]),...urasekaiFacts());
  empty.hidden=items.length>0;
  list.replaceChildren(...items.map(({id,count,item})=>{
   const li=make('li','pocket-item');li.dataset.item=id;
   const head=make('div','pocket-item__head');head.append(make('b',null,item.name),make('span','pocket-count','×'+count));
   li.append(head,make('p','pocket-note',item.note));
   if(USES[id]){const b=make('button','pocket-use',USES[id].label);b.type='button';b.addEventListener('click',()=>{const r=useItem(state,id);if(r)onUse(r);});li.append(b);}
   return li;
  }));
 }
 state.subscribe(change=>{if(['wallet','inventory','load','reset'].includes(change.type)||(change.type==='flag'&&/^(day\.|bath\.tab|urasekai\.)/.test(change.name)))queueMicrotask(render);});
 render();
 return render;
}
