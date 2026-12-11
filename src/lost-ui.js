// 短編「青い片手袋」 on screen: the notebook card and the buttons in the conversation.
// The story itself (who, where, in what order) is lost-and-found.js; main.js passes who is talking.
import {createLostStory,beats} from './lost-and-found.js';
import {reward} from './economy.js';

export function mountLostStory(doc,state,storage,ctx){
 const $=s=>doc.querySelector(s);
 const lost=createLostStory(storage);
 const tell=$('#lost-tell'),answer=$('#lost-answer'),line=$('#cast-line');
 function render(){
  const current=lost.beat,done=!current;
  $('#lost-count').textContent=done?'短編クリア':'忘れもの '+(lost.step+1)+' / '+beats.length;
  $('#lost-goal').textContent=done?'青い手袋は、ちゃんと持ち主のもとへ。':current.name;
  $('#lost-guide').hidden=done;
  $('#lost-hint').textContent=current?.hint??'';
  $('#lost-restart').hidden=!done;
  doc.body.dataset.lostStep=String(lost.step);
 }
 function sync(who){
  const beat=lost.beat;
  answer.hidden=true;
  tell.hidden=!(beat&&who?.id===beat.actor&&ctx.room()===beat.room);
  if(!tell.hidden)tell.textContent=beat.button;
 }
 function commit(choice){
  const where=ctx.context();if(!where)return;
  const result=lost.advance({...where,answer:choice});
  if(!result.line)return;
  line.textContent=result.line;
  if(!result.changed)return;
  if(result.done){const paid=reward(state,'lost-mitten');if(paid)line.textContent+=' '+paid.line;}
  render();sync(ctx.speaker());ctx.expression();
  $('#cast-close').focus({preventScroll:true});
  if(result.done)ctx.cheer();
  ctx.repaint();
 }
 tell.addEventListener('click',()=>{
  if(!ctx.context()||tell.hidden)return;
  if(lost.beat?.id==='return'){
   tell.hidden=true;answer.hidden=false;
   line.textContent='「青い手袋ですか。見せてもらえるかな。親指のところ、何色の糸で繕ってあった？」';
   answer.querySelector('button').focus({preventScroll:true});
  }else commit();
 });
 for(const b of answer.querySelectorAll('button'))b.addEventListener('click',()=>commit(b.dataset.mittenAnswer));
 $('#lost-restart').addEventListener('click',()=>{lost.reset();render();sync(ctx.speaker());});
 render();
 return {sync,render,story:lost};
}
