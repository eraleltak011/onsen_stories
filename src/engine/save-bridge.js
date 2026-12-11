// The older features (errands, the lost mitten, the people notebook) were written against a
// Storage of their own. This bridge hands them a Storage-shaped object whose keys live in the
// one game save instead, so a debug reset or load covers them too. The first time a key is read
// and the save has nothing for it, the old localStorage value is adopted.
//
//   konetsuchi-errands-v1      -> flag story.errands          (JSON, e.g. {"towels":3})
//   konetsuchi.lost-mitten.v1  -> flag story.lost-mitten.step (0..3)
//   konetsuchi-people-met-v1   -> flags met.<actor id> = true
//
// Photos (konetsuchi-fieldnotes-v1) stay in localStorage: they are images, not flags.
export const BRIDGED=Object.freeze({
 'konetsuchi-errands-v1':{flag:'story.errands',kind:'json'},
 'konetsuchi.lost-mitten.v1':{flag:'story.lost-mitten.step',kind:'step'},
 'konetsuchi-people-met-v1':{prefix:'met.',kind:'set'}
});
const ID=/^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const adoptedFlag=key=>'save.adopted.'+key.replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');

export function createSaveBridge(state,legacy=null){
 function read(key){
  const spec=BRIDGED[key];
  if(spec.kind==='set'){
   const ids=Object.entries(state.flags.all()).filter(([name,v])=>name.startsWith(spec.prefix)&&v===true).map(([name])=>name.slice(spec.prefix.length));
   return ids.length?JSON.stringify(ids):null;
  }
  const v=state.flags.get(spec.flag);
  if(v===undefined)return null;
  return typeof v==='string'?v:String(v);
 }
 function write(key,value){
  const spec=BRIDGED[key];
  if(spec.kind==='set'){
   let ids=[];try{ids=JSON.parse(value);}catch{}
   if(!Array.isArray(ids))return;
   state.batch(()=>{for(const id of ids)if(typeof id==='string'&&ID.test(id)&&id.length<60)state.flags.set(spec.prefix+id,true);});
   return;
  }
  if(spec.kind==='step'){const n=Number(value);if(Number.isInteger(n)&&n>=0&&n<=99)state.flags.set(spec.flag,n);return;}
  if(typeof value==='string'&&value.length<=200)state.flags.set(spec.flag,value);
 }
 // Old saves are read once per key, then removed: from there the game save alone is the truth,
 // so a debug reset stays a reset.
 function adopt(key){
  const mark=adoptedFlag(key);
  if(state.flags.has(mark))return;
  let old=null;try{old=legacy?.getItem(key)??null;}catch{}
  state.batch(()=>{if(old!=null&&read(key)==null)write(key,old);state.flags.set(mark,true);});
  if(old!=null)try{legacy?.removeItem?.(key);}catch{}
 }
 const other=key=>{try{return legacy?.getItem(key)??null;}catch{return null;}};
 return {
  getItem(key){
   if(!Object.hasOwn(BRIDGED,key))return other(key);
   adopt(key);return read(key);
  },
  setItem(key,value){
   if(!Object.hasOwn(BRIDGED,key)){legacy?.setItem(key,value);return;}
   adopt(key);write(key,String(value));
  },
  removeItem(key){
   if(!Object.hasOwn(BRIDGED,key)){legacy?.removeItem?.(key);return;}
   const spec=BRIDGED[key];
   if(spec.kind==='set')state.batch(()=>{for(const name of Object.keys(state.flags.all()))if(name.startsWith(spec.prefix))state.flags.clear(name);});
   else state.flags.clear(spec.flag);
  }
 };
}
