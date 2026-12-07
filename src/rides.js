// Escalator and stair rides between floors, measured in Blender (blender/modern.py ride()).
// A ride is {kind:'escalator'|'stairs', path:[[x,y,depth],...] on the 1440x811 plate, clip?, clipFrom?}.
// path[0] is the centre of the spot's cell; the hero glides (escalator) or steps (stairs) along it.
// clip: stairs going down a well — once past point clipFrom the hero is only drawn above plate y=clip,
// so the floor edge swallows them step by step.
import {blenderRides} from './blender-art.js';

export const rideFor=(room,id)=>(id&&blenderRides?.[room]?.[id])||null;

function lengths(path){
 const acc=[0];
 for(let i=1;i<path.length;i++)acc.push(acc[i-1]+Math.hypot(path[i][0]-path[i-1][0],path[i][1]-path[i-1][1]));
 return acc;
}
export function rideDuration(ride){
 const total=lengths(ride.path).at(-1);
 return Math.round(Math.min(2200,Math.max(900,(ride.kind==='escalator'?520:420)+total*(ride.kind==='escalator'?4.2:6))));
}
// q in 0..1 from the spot (0) to the far end (1).
export function rideAt(ride,q){
 const path=ride.path,acc=lengths(path),total=acc.at(-1)||1,d=Math.max(0,Math.min(1,q))*total;
 let i=1;while(i<path.length-1&&acc[i]<d)i++;
 const span=acc[i]-acc[i-1]||1,f=Math.max(0,Math.min(1,(d-acc[i-1])/span)),a=path[i-1],b=path[i];
 return {x:a[0]+(b[0]-a[0])*f,y:a[1]+(b[1]-a[1])*f,depth:a[2]+(b[2]-a[2])*f,index:i-1+f};
}
// What main.js needs to paint the hero at q: absolute foot, depth, alpha, clip line and a pose.
export function rideHero(ride,q){
 const at=rideAt(ride,q),fade=ride.clip!=null?.2:.32;
 const alpha=Math.max(0,Math.min(1,(1-q)/fade));
 const clip=ride.clip!=null&&at.index>=(ride.clipFrom??0)-.6?ride.clip:null;
 const stepping=ride.kind!=='escalator'&&q>.02&&q<.98;
 const stride=stepping?Math.sin(at.index*Math.PI):0;
 return {abs:[at.x,at.y],depth:at.depth,alpha,clip,
  pose:{state:'threshold',row:!stepping?0:stride>=0?1:2,lift:stepping?.9*Math.abs(stride):0,lean:stepping?.02*stride:0}};
}
// Runs on its own clock (the game loop pauses while a room loads). Resolves at the end.
export function playRide(ride,{reverse=false,reduced=false,onFrame=()=>{}}={}){
 const dur=reduced?0:rideDuration(ride),start=performance.now();
 const ease=t=>t<.5?2*t*t:1-2*(1-t)*(1-t);
 return new Promise(done=>{
  const tick=()=>{
   const t=dur?Math.min(1,(performance.now()-start)/dur):1,q=ease(t);
   onFrame(reverse?1-q:q);
   if(t>=1)return done();
   requestAnimationFrame(tick);
  };
  tick();
 });
}
