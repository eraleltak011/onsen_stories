// リユース店の傘の棚: 井上さん shows the umbrellas for 裏世界; buy one or take one you own.
import {UMBRELLAS,owns,equipped,chooseUmbrella} from './urasekai/gear.js';

export function mountUmbrellaShop(host,state,{onResult=()=>{}}={}){
 const doc=host.ownerDocument;
 const make=(tag,cls,txt)=>{const el=doc.createElement(tag);if(cls)el.className=cls;if(txt!=null)el.textContent=txt;return el;};
 function render(){
  const inHand=equipped(state).id;
  host.replaceChildren(make('b','umbrella-shop__title','傘の棚（裏世界に持っていく傘）'),...UMBRELLAS.map(u=>{
   const row=make('div','umbrella-shop__row');row.dataset.umbrella=u.id;
   const have=owns(state,u.id),using=inHand===u.id;
   const text=make('div','umbrella-shop__text');
   text.append(make('strong',null,u.name),make('span','umbrella-shop__note',u.note));
   const b=make('button','umbrella-shop__buy',using?'持っている傘':have?'これにする':u.price.toLocaleString('ja-JP')+'円で買う');
   b.type='button';b.disabled=using||(!have&&!state.wallet.canAfford(u.price));
   b.addEventListener('click',()=>{const r=chooseUmbrella(state,u.id);render();onResult(r);});
   row.append(text,b);return row;
  }));
 }
 state.subscribe(change=>{if(!host.hidden&&(change.type==='wallet'||change.type==='flag'))queueMicrotask(render);});
 return {open(){host.hidden=false;render();},close(){host.hidden=true;},get open_(){return !host.hidden;}};
}
