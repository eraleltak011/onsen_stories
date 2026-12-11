import {tinted} from './night-tint.js';
// Across the road on the town street: a kei car that now and then drives the prefectural road and
// turns south at the corner, the canal's water, and the park swings creaking. The car is drawn
// from Blender sprites (blender/street.py --car-sprites); sound follows the BGM switch.
// Paths are in grid cells (col,row, cell centres at +.5), so they follow the map, not the plate.
export const CAR_SPEED=6;                       // cells per second
export const CAR_SOUND={pass:3.2,length:6.4};   // kei-car-pass: closest at 3.2s of 6.4s
export const CAR_PATHS=Object.freeze({
 // eastbound keeps left (far lane), turns right into the south arm's far-side lane
 east:[[-4,8.6],[36.6,8.6],[38.8,10.2],[39.9,12.6],[39.9,25]],
 // northbound up the arm's near lane, turns left into the near (south) lane, westbound
 west:[[37.4,25],[37.4,13.6],[36.2,12.3],[34.4,11.9],[-4,11.9]]
});
// Where cars give way to anyone on foot: the main crosswalk and the crossing over the south arm.
export const CROSSINGS=Object.freeze([[29.5,6.5,34.5,15.5],[35.5,15.5,42,17.5]]);
const len=(a,b)=>Math.hypot(b[0]-a[0],b[1]-a[1]);
export function pathLength(path){let n=0;for(let i=1;i<path.length;i++)n+=len(path[i-1],path[i]);return n;}
export function pointAt(path,d){
 for(let i=1;i<path.length;i++){
  const a=path[i-1],b=path[i],l=len(a,b);
  if(d<=l||i===path.length-1){const q=l?Math.min(1,Math.max(0,d/l)):0;return {at:[a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q],dir:[(b[0]-a[0])/(l||1),(b[1]-a[1])/(l||1)]};}
  d-=l;
 }
 return {at:path.at(-1),dir:[0,1]};
}
export function carView([dx,dy]){
 if(Math.abs(dx)>=Math.abs(dy))return {view:'side',flip:dx<0};
 return {view:dy>0?'front':'back',flip:false};
}
const inside=([x,y],[x0,y0,x1,y1])=>x>=x0&&x<=x1&&y>=y0&&y<=y1;
// The car holds short of a crossing that someone is on, unless it is already on it.
export function mustWait(path,d,people){
 const here=pointAt(path,d).at,ahead=pointAt(path,d+1.8).at;
 return CROSSINGS.some(z=>!inside(here,z)&&inside(ahead,z)&&people.some(p=>inside([p[0]+.5,p[1]+.5],z)));
}
// When to start the pass sound so its loudest moment meets the listener (path distance -> seconds).
export function soundTiming(path,listener){
 let best=0,bestD=Infinity;const total=pathLength(path);
 for(let d=0;d<=total;d+=.25){const p=pointAt(path,d).at,e=len(p,listener);if(e<bestD){bestD=e;best=d;}}
 return {start:best/CAR_SPEED-CAR_SOUND.pass,distance:bestD};
}
const near=(d,full,range)=>Math.max(0,Math.min(1,1-(d-full)/range));
const rectDistance=([x,y],[x0,y0,x1,y1])=>Math.hypot(Math.max(x0-x,0,x-x1),Math.max(y0-y,0,y-y1));
export const CANAL=[0,18,25,20],SWINGS=[44,20,47,20];
export const waterGain=cell=>.22*near(rectDistance(cell,CANAL),1,8);
export const swingGain=cell=>.17*near(rectDistance(cell,SWINGS),1,9);

export function mountRoadside({base='./',random=Math.random}={}){
 const sprites={};let meta=null;
 fetch(base+'art/sprites/town-car.json').then(r=>r.json()).then(j=>{
  meta=j;for(const k of Object.keys(j)){const i=new Image();i.src=base+'art/sprites/town-car-'+k+'.webp';sprites[k]=i;}
 }).catch(()=>{});
 let ctx=null,enabled=false,master=null,buffers={},loading=null,water=null,waterGainNode=null;
 let car=null,nextCar=14+random()*8,clock=0,nextCreak=null,lastSwing=0;
 function load(){
  if(loading)return loading;
  const get=async name=>{
   for(const ext of ['ogg','wav']){
    try{const r=await fetch(base+'audio/roadside/'+name+'.'+ext);if(!r.ok)continue;return await ctx.decodeAudioData(await r.arrayBuffer());}catch{/* try the next format */}
   }
   return null;
  };
  loading=Promise.all(['water-channel-loop','swing-creak-01','swing-creak-02','swing-creak-03','kei-car-pass'].map(async n=>{buffers[n]=await get(n);}));
  return loading;
 }
 function ensureAudio(){
  if(ctx)return;
  const C=globalThis.AudioContext??globalThis.webkitAudioContext;if(!C)return;
  ctx=new C();master=ctx.createGain();master.gain.value=1;master.connect(ctx.destination);
  load().then(startWater);
 }
 function startWater(){
  if(!ctx||water||!buffers['water-channel-loop'])return;
  water=ctx.createBufferSource();water.buffer=buffers['water-channel-loop'];water.loop=true;
  waterGainNode=ctx.createGain();waterGainNode.gain.value=0;
  water.connect(waterGainNode);waterGainNode.connect(master);water.start();
 }
 function play(name,gain,{pan=0,offset=0}={}){
  const b=buffers[name];if(!ctx||!enabled||!b||offset>=b.duration)return null;
  const s=ctx.createBufferSource(),g=ctx.createGain(),p=ctx.createStereoPanner?.();
  s.buffer=b;g.gain.value=gain;s.connect(g);
  if(p){p.pan.value=pan;g.connect(p);p.connect(master);}else g.connect(master);
  s.start(ctx.currentTime,Math.max(0,offset));
  return {source:s,gain:g,pan:p};
 }
 return {
  // Call from the BGM button's click (a user gesture), with whether music is now on.
  setEnabled(on){
   enabled=Boolean(on);
   if(enabled){ensureAudio();ctx?.resume?.().catch(()=>{});}
   if(master&&ctx)master.gain.setTargetAtTime(enabled?1:0,ctx.currentTime,.15);
  },
  suspend(hidden){if(ctx)hidden?ctx.suspend().catch(()=>{}):enabled&&ctx.resume().catch(()=>{});},
  // dt in ms. hero: [col,row]; people: cells of everyone on foot; view: {x,w} visible world span;
  // toPx([col,row]) -> plate px. swing: {t, phase} of the swings' sway in seconds.
  update(dt,{room,hero,people,toPx,view,moving=true,swing}){
   const town=room==='town';
   clock+=dt/1000;
   if(ctx&&waterGainNode)waterGainNode.gain.setTargetAtTime(town&&enabled?waterGain(hero):0,ctx.currentTime,.4);
   if(town&&enabled&&swing&&ctx){
    // one creak per swing reversal (the sway's turning points), some passes left silent
    const turn=Math.floor((swing.t*1.28+swing.phase-Math.PI/2)/Math.PI);
    if(turn!==lastSwing){lastSwing=turn;const g=swingGain(hero);if(g>.005&&random()<.7)play('swing-creak-0'+(1+Math.floor(random()*3)),g,{pan:Math.max(-.8,Math.min(.8,(toPx([45.5,20])[0]-(view.x+view.w/2))/(view.w/2)))});}
   }
   if(!town||!moving){if(car?.sound)car.sound.gain.gain.setTargetAtTime(0,ctx.currentTime,.2);car=null;return false;}
   if(!car){
    nextCar-=dt/1000;
    if(nextCar>0)return false;
    nextCar=45+random()*45;
    const path=random()<.5?CAR_PATHS.east:CAR_PATHS.west,timing=soundTiming(path,hero);
    car={path,d:0,total:pathLength(path),sound:null,soundAt:timing.start,gain:.2*near(timing.distance,2,22),waited:false};
   }
   const t=car.d/CAR_SPEED;
   if(!car.sound&&!car.waited&&enabled&&t>=car.soundAt&&car.gain>.01)car.sound=play('kei-car-pass',car.gain,{offset:t-car.soundAt});
   if(mustWait(car.path,car.d,people)){
    if(car.sound&&ctx){car.sound.gain.gain.setTargetAtTime(0,ctx.currentTime,.25);car.sound=null;}
    car.waited=true;   // the baked pass no longer lines up with this car
   }else car.d+=CAR_SPEED*dt/1000;
   if(car.sound?.pan){const px=toPx(pointAt(car.path,car.d).at)[0];car.sound.pan.pan.setTargetAtTime(Math.max(-.85,Math.min(.85,(px-(view.x+view.w/2))/(view.w/2))),ctx.currentTime,.05);}
   if(car.d>=car.total)car=null;
   return true;
  },
  // [footY, draw] for depth sorting with the people, or null
  painter(g,{toPx,night}){
   if(!car||!meta)return null;
   const {at,dir}=pointAt(car.path,car.d),{view,flip}=carView(dir),s=meta[view],img=sprites[view];
   if(!s||!img?.complete||!img.naturalWidth)return null;
   const [x,y]=toPx(at);
   return [y,()=>{
    g.save();
    g.fillStyle='rgba(40,30,30,.22)';g.beginPath();g.ellipse(x,y-4,s.w*.42,9,0,0,Math.PI*2);g.fill();
    g.translate(x,y);if(flip)g.scale(-1,1);
    g.drawImage(night?tinted(img,'brightness(.62) saturate(.8)'):img,-s.anchor[0],-s.anchor[1],s.w,s.h);
    if(night){                                   // headlights on the road ahead
     const hx=view==='side'?s.w*.5:0,hy=view==='side'?-s.h*.28:-s.h*.32;
     if(view!=='back'){g.globalCompositeOperation='screen';const a=g.createRadialGradient(hx,hy,0,hx,hy,70);a.addColorStop(0,'rgba(255,236,190,.55)');a.addColorStop(1,'rgba(255,236,190,0)');g.fillStyle=a;g.fillRect(hx-70,hy-70,140,140);}
    }
    g.restore();
   }];
  },
  get car(){return car&&{at:pointAt(car.path,car.d).at,d:car.d};}
 };
}
