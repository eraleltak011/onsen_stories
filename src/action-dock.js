// A dock over the stage that mirrors the room's contextual buttons (talk, go in,
// examine...). It never holds game rules: each chip just clicks the real button,
// the same way the phone's A button does. The first chip is what E / Space does.
import {PHONE_PRIMARY_ACTIONS} from './phone-mode.js';

export const DOCK_LIMIT=4;

// Pick up to `limit` visible actions in priority order. `find(selector)` returns
// the usable nodes for one selector (a selector can match several, e.g. passage links).
export function dockActions(find,{limit=DOCK_LIMIT}={}){
 const out=[],seen=new Set();
 for(const [id,selector] of PHONE_PRIMARY_ACTIONS){
  for(const node of find(selector,id)){
   if(seen.has(node))continue;
   seen.add(node);out.push({id,node});
   if(out.length>=limit)return out;
  }
 }
 return out;
}

export function mountActionDock(stage,{available=()=>true,usable}={}){
 const doc=stage.ownerDocument;
 const dock=doc.createElement('div');
 dock.id='action-dock';dock.className='action-dock';dock.hidden=true;
 dock.setAttribute('role','group');dock.setAttribute('aria-label','この場所でできること');
 stage.append(dock);
 const isUsable=usable??(node=>!node.disabled&&!node.closest('[hidden]'));
 let key='',current=[];
 function find(selector,id){
  if(!available(id))return [];
  return [...doc.querySelectorAll(selector)].filter(isUsable);
 }
 function render(list){
  const next=list.map(({id,node})=>id+':'+node.textContent.trim()).join('|');
  if(next===key)return;
  key=next;current=list;
  const focused=dock.contains(doc.activeElement)?[...dock.children].indexOf(doc.activeElement):-1;
  dock.replaceChildren(...list.map(({id,node},i)=>{
   const b=doc.createElement('button');
   b.type='button';b.className='action-dock__chip';b.dataset.action=id;
   if(i===0){
    const k=doc.createElement('kbd');k.textContent='E';k.setAttribute('aria-hidden','true');
    b.append(k);b.classList.add('is-primary');
   }
   const label=doc.createElement('span');label.textContent=node.textContent.trim();b.append(label);
   b.addEventListener('click',()=>{node.click();update();});
   return b;
  }));
  dock.hidden=!list.length;
  if(focused>=0)(dock.children[Math.min(focused,dock.children.length-1)]??null)?.focus({preventScroll:true});
 }
 function update(){render(dockActions(find));}
 function primary(){update();return current[0]?.node??null;}
 return {update,primary,element:dock};
}
