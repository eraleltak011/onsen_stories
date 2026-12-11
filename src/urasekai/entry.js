// The town's Inari torii as the door to 裏世界の路地. The action game loads only when used.
import {gearMods} from './gear.js';
const SHRINE=[4,2];
export const toriiNear=(map,cell)=>!!map&&map.id==='town'&&!!cell&&Math.max(Math.abs(cell[0]-SHRINE[0]),Math.abs(cell[1]-SHRINE[1]))<=1;

const RANKS=['C','B','A','S'];
/** Keeps the best of every cleared run: rank, time, and how many times through. */
export function recordRun(state,{cleared,rank,time}={}){
 if(!state||!cleared)return null;
 const best=state.flags.get('urasekai.best-rank'),bestTime=state.flags.get('urasekai.best-time');
 const better=RANKS.includes(rank)&&RANKS.indexOf(rank)>RANKS.indexOf(best??'');
 const faster=Number.isFinite(time)&&time>0&&!(bestTime<=time);
 state.batch(()=>{
  state.flags.set('urasekai.clears',(state.flags.get('urasekai.clears',0)|0)+1);
  if(better)state.flags.set('urasekai.best-rank',rank);
  if(faster)state.flags.set('urasekai.best-time',Math.round(time));
 });
 return {better,faster};
}
export function mountToriiGate(button,{stage,state,clean=()=>{},onReturn=()=>{},blessing=()=>null,night=()=>false}){
 let open=false;
 button.addEventListener('click',async()=>{
  if(open)return;open=true;clean();
  try{
   const {mountUrasekai}=await import('./game.js');
   const handle=mountUrasekai(stage,{night:night(),blessing:blessing(),gear:state?gearMods(state):null,onExit(result){
    const {cleared,yen}=result;open=false;
    const record=recordRun(state,result);
    if(yen>0)state?.wallet.earn(yen,'urasekai');
    if(cleared)state?.flags.set('story.urasekai.cleared',true);
    if(cleared&&result.night)state?.flags.set('story.urasekai.night-cleared',true);
    onReturn({...result,record});
   }});
   if(import.meta.env?.DEV)window.__urasekai=handle;
  }catch(e){open=false;console.error(e);}
 });
 // ?urasekai opens the alley straight away (for testing the prototype)
 if(new URL(location.href).searchParams.has('urasekai'))setTimeout(()=>button.click(),0);
}
