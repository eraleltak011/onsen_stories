// 湯上がり and ととのう: what a soak or a round of sauna, cold water and a rest leaves behind.
// Plain data, no DOM: main.js reports each life action as it ends (id, kind, how long), and
// reads the state back for the chip on the stage, the steam over the hero, the milk line and
// the blessing carried into 裏世界.
//
//   ぽかぽか   soak in a hot tub for SOAK_MS or longer -> lasts WARM_MS
//   ととのった sauna (SAUNA_MS) -> cold water (COLD_MS) within STEP_GAP -> sit and rest
//              (REST_MS) within STEP_GAP -> lasts CALM_MS
// In 裏世界, ぽかぽか gives one more heart; ととのった gives one more heart and a full gauge.
export const SOAK_MS=6000,SAUNA_MS=6000,COLD_MS=2500,REST_MS=5000,STEP_GAP=120000;
export const WARM_MS=4*60000,CALM_MS=5*60000;
const REST_KINDS=new Set(['fan','sip','rest']);

export function createAfterglow(){return {warmUntil:0,calmUntil:0,chain:null};}

/** Tell it an action ended: a = the life action (id, kind, cold), held = ms it lasted, now = clock ms. */
export function lifeEnded(g,a,held,now){
 if(!a)return null;
 if(a.kind==='soak'&&!a.cold&&held>=SOAK_MS){g.warmUntil=now+WARM_MS;return {kind:'warm',line:'体の芯まで、ぽかぽかになった。'};}
 if(a.kind==='sauna'){
  if(held>=SAUNA_MS){g.chain={step:'hot',at:now};return {kind:'hot',line:'汗びっしょり。次は水風呂へ。'};}
  return null;
 }
 if(a.kind==='soak'&&a.cold){
  if(g.chain?.step==='hot'&&now-g.chain.at<=STEP_GAP&&held>=COLD_MS){g.chain={step:'cold',at:now};return {kind:'cold',line:'きゅっと引きしまった。どこかに座って、ひと休み。'};}
  return null;
 }
 if(REST_KINDS.has(a.kind)&&g.chain?.step==='cold'&&now-g.chain.at<=STEP_GAP&&held>=REST_MS){
  g.chain=null;g.calmUntil=now+CALM_MS;g.warmUntil=Math.max(g.warmUntil,now+CALM_MS);
  return {kind:'calm',line:'頭の中が、すうっと静かになった。……ととのった。'};
 }
 return null;
}
export const warm=(g,now)=>now<g.warmUntil;
export const calm=(g,now)=>now<g.calmUntil;
/** The chip text, or '' when nothing is going on. */
export function glowLabel(g,now){
 if(calm(g,now))return 'ととのった';
 if(warm(g,now))return '湯上がり・ぽかぽか';
 if(g.chain&&now-g.chain.at<=STEP_GAP)return g.chain.step==='hot'?'サウナ上がり → 水風呂へ':'水風呂上がり → ひと休み';
 return '';
}
/** An extra line for milk drunk while still warm. */
export function milkLine(g,now){return warm(g,now)?'湯上がりの牛乳は、やっぱり格別。':'';}
/** What 裏世界 gets: extra hearts and a starting spirit gauge. */
export function blessing(g,now){
 if(calm(g,now))return {hp:1,spirit:100,label:'ととのった体で、鳥居をくぐる。（体力+1・傘ゲージ満タン）'};
 if(warm(g,now))return {hp:1,spirit:0,label:'湯上がりのぽかぽかが残っている。（体力+1）'};
 return null;
}
/** Going through the torii uses it up. */
export function spend(g){g.warmUntil=0;g.calmUntil=0;g.chain=null;}

// Stand-in until dot's 湯上がり overlay arrives: three soft wisps rising off the head, and a
// faint warm halo when ととのった. x, y = the feet on the plate, size = the hero's atlas size.
export function paintGlow(g,x,y,size,ms,{calm:isCalm=false,reduced=false}={}){
 const top=y-size*.74,t=reduced?0:ms/1000;
 g.save();
 if(isCalm){
  const r=size*.34,halo=g.createRadialGradient(x,top+size*.12,2,x,top+size*.12,r);
  halo.addColorStop(0,'rgba(255,236,200,.22)');halo.addColorStop(1,'rgba(255,236,200,0)');
  g.fillStyle=halo;g.fillRect(x-r,top+size*.12-r,r*2,r*2);
 }
 g.lineCap='round';
 for(let i=0;i<3;i++){
  const q=((t*.45+i/3)%1),rise=q*size*.22,alpha=Math.sin(q*Math.PI)*.55;
  const bx=x+(i-1)*size*.07,by=top-rise;
  const wisp=()=>{g.beginPath();g.moveTo(bx,by);g.bezierCurveTo(bx+size*.03,by-size*.03,bx-size*.03,by-size*.06,bx+size*.01,by-size*.09);g.stroke();};
  g.lineWidth=Math.max(4,size*.034);g.strokeStyle=`rgba(150,95,70,${(alpha*.28).toFixed(3)})`;wisp(); // a soft edge so it reads on pale tiles
  g.lineWidth=Math.max(2,size*.018);g.strokeStyle=`rgba(255,252,246,${Math.min(1,alpha*1.5).toFixed(3)})`;wisp();
 }
 g.restore();
}
