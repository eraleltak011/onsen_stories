// A short title card when you arrive somewhere: the place, its area and the time of day.
export function mountPlaceBanner(stage,{hold=2200}={}){
 const doc=stage.ownerDocument;
 const box=doc.createElement('div');box.className='place-banner';box.hidden=true;box.setAttribute('aria-hidden','true');
 const area=doc.createElement('small'),title=doc.createElement('strong');
 box.append(area,title);stage.append(box);
 let timer=0;
 return function show(name,{group='',tone='day'}={}){
  clearTimeout(timer);
  area.textContent=[group,tone==='night'?'夜':'昼'].filter(Boolean).join(' ・ ');
  title.textContent=name;
  box.hidden=false;box.classList.remove('is-in');void box.offsetWidth;box.classList.add('is-in');
  timer=setTimeout(()=>{box.hidden=true;box.classList.remove('is-in');},hold);
 };
}
