// dot's named-NPC motions (public/art/npc-animations/<id>/): a breathing idle, a talking
// loop and a nod, cut from one atlas into the same 160x220 box as art/balanced/npc-<id>.webp,
// so they draw over the still image's geometry. The still stays as the fallback.
const base='./art/npc-animations/';
const cache=new Map();
export function npcAnim(id){
 if(cache.has(id))return cache.get(id);
 const entry={ready:false,actions:null,img:null};cache.set(id,entry);
 if(typeof Image==='undefined')return entry;
 fetch(`${base}${id}/manifest.json`).then(r=>r.ok?r.json():null).then(j=>{
  if(!j)return;
  const img=new Image();
  img.onload=()=>{entry.img=img;entry.actions=j.actions;entry.ready=true;};
  img.src=`${base}${id}/${j.image}`;
 }).catch(()=>{});
 return entry;
}
const total=frames=>frames.reduce((a,f)=>a+f.duration_ms,0);
const pick=(frames,t,loop)=>{let u=loop?t%total(frames):Math.min(t,total(frames)-1);for(const f of frames){if(u<f.duration_ms)return f.rect_px;u-=f.duration_ms;}return frames.at(-1).rect_px;};
export const hasGesture=id=>!!cache.get(id)?.actions?.gesture;
// Which cell shows: their prop gesture while one plays (gesture: ms into it), a nod right after
// a greeting, then a few seconds of talking while the chat is open, else the breathing idle.
// ms: a running clock; since: ms since the greeting.
export const TALK_MS=2600;
export function npcCell(actions,ms,{since=Infinity,talking=false,gesture=null}={}){
 if(!actions)return null;
 const move=actions.gesture?.frames;
 if(move&&gesture!=null&&gesture>=0&&gesture<total(move))return {rect:pick(move,gesture,false),state:'gesture'};
 const nod=actions.nod?.frames,talk=actions.talk?.frames,idle=actions.idle?.frames;
 const nodMs=nod?total(nod):0;
 if(nod&&since>=0&&since<nodMs)return {rect:pick(nod,since,false),state:'nod'};
 if(talk&&talking&&since>=nodMs&&since<nodMs+TALK_MS)return {rect:pick(talk,since-nodMs,true),state:'talk'};
 return idle?{rect:pick(idle,ms,true),state:'idle'}:null;
}
