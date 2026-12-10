// The town's Inari torii as the door to 裏世界の路地. The action game loads only when used.
const SHRINE=[4,2];
export const toriiNear=(map,cell)=>!!map&&map.id==='town'&&!!cell&&Math.max(Math.abs(cell[0]-SHRINE[0]),Math.abs(cell[1]-SHRINE[1]))<=1;

export function mountToriiGate(button,{stage,state,clean=()=>{},onReturn=()=>{}}){
 let open=false;
 button.addEventListener('click',async()=>{
  if(open)return;open=true;clean();
  try{
   const {mountUrasekai}=await import('./game.js');
   const handle=mountUrasekai(stage,{onExit({cleared,yen}){
    open=false;
    if(yen>0)state?.wallet.earn(yen,'urasekai');
    if(cleared)state?.flags.set('story.urasekai.cleared',true);
    onReturn({cleared,yen});
   }});
   if(import.meta.env?.DEV)window.__urasekai=handle;
  }catch(e){open=false;console.error(e);}
 });
 // ?urasekai opens the alley straight away (for testing the prototype)
 if(new URL(location.href).searchParams.has('urasekai'))setTimeout(()=>button.click(),0);
}
