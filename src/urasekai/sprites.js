// dot's frames for 裏世界: reads each manifest.json and picks the frame for a state's timer.
// All frames are 192x240 with the foot at [96,211], facing right (mirrored for left).
export const ANCHOR=[96,211];
// The hero is drawn at the size the town's casual pack has (see hero-pack.js: size/220*199/172).
export const HERO_K=165/220*199/172;

// dot's 2D pack: every hero motion, the soft-anime enemies and fox-fire, and the one-shot effects
const HERO_ANIMS=['guard','walk','run','idle-umbrella-hug','attack1','attack2','attack3','dodge','hurt','down','getup'];
const ENEMIES=['kageboushi','chouchin','bakegitsune','kitsunebi'];
// all 192x240; the impact is anchored at its centre, the rest at the foot
const VFX=['sweep-horizontal','sweep-rise','umbrella-pop','shadow-impact','reaction/dodge-wisp','reaction/landing-dust','reaction/fox-restored-sparks'];
// the ghost train: front / body / tail cels drawn full-frame at 2x, the alarm and the barrier
const TRAIN=['front','body','tail','crossing-alarm','crossing-barrier'];
const sets={train:{},vfx:{},hero:{},kageboushi:null,chouchin:null,bakegitsune:null,kitsunebi:null};
let loading=null;

function image(src){const img=new Image();img.src=src;return img;}
function frames(list,base){
 return list.map(f=>({img:image(base+f.file),ms:f.duration_ms,active:!!f.active||f.phase==='active'}));
}
async function json(url){const r=await fetch(url);if(!r.ok)throw Error(url+' '+r.status);return r.json();}

export function loadSprites(){
 loading??=Promise.allSettled([
  ...HERO_ANIMS.map(async a=>{
   const base=`./art/hero-2d/${a}/`,m=await json(base+'manifest.json');
   const fr=frames(m.frames,base);
   for(const i of m.hit_frames_1_based??[])if(fr[i-1])fr[i-1].active=true;
   sets.hero[a]={frames:fr,loop:!!m.loop};
  }),
  ...ENEMIES.map(async id=>{
   const base=`./art/urasekai/enemies-anime/${id}/`,m=await json(base+'manifest.json'),anims={};
   for(const [name,a] of Object.entries(m.animations)){
    const fr=frames(a.frames,base);
    for(const i of m.attacks?.[name]?.active_frames??[])if(fr[i-1])fr[i-1].active=true;
    anims[name]={frames:fr,loop:!!a.loop};
   }
   sets[id]={anims,scale:m.recommended_draw_scale_relative_to_hero??1};
  }),
  ...TRAIN.map(async id=>{
   const base=`./art/urasekai/ghost-train/${id}/`,m=await json(base+'manifest.json');
   sets.train[id]={frames:m.frames.map(f=>({id:f.id,img:image(base+f.file),ms:f.duration_ms??0})),loop:!!m.loop,meta:m};
  }),
  ...VFX.map(async id=>{
   const base=`./art/urasekai/vfx-soft-anime/${id}/`,m=await json(base+'manifest.json');
   sets.vfx[id.split('/').pop()]={frames:frames(m.frames,base),loop:false,anchor:m.anchor_px??ANCHOR};
  })
 ]);
 return loading;
}

const ready=img=>img&&img.complete&&img.naturalWidth>0;
export const heroAnim=name=>sets.hero[name]??null;
export const enemyAnim=(id,name)=>sets[id]?.anims[name]??null;
export const enemyScale=id=>sets[id]?.scale??1;
export const trainArt=id=>sets.train[id]??null;
export const vfxAnim=id=>sets.vfx[id]??null;

// A looping or once-through animation at its own pace.
export function playAt(anim,ms,{speed=1}={}){
 if(!anim)return null;
 const total=anim.frames.reduce((s,f)=>s+f.ms,0);
 let t=ms*speed;t=anim.loop?t%total:Math.min(t,total-1);
 for(const f of anim.frames){if(t<f.ms)return f;t-=f.ms;}
 return anim.frames.at(-1);
}
// Stretch an animation over `total` ms.
export function stretchAt(anim,ms,total){
 if(!anim)return null;
 const own=anim.frames.reduce((s,f)=>s+f.ms,0);
 return playAt({...anim,loop:false},ms/total*own);
}
// Fit an attack's windup / active / recovery frames onto the battle's timing, so the
// frame marked active is on screen exactly while the hit box is live.
export function phasedAt(anim,ms,[a0,a1],total){
 if(!anim)return null;
 const fr=anim.frames,first=fr.findIndex(f=>f.active);
 if(first<0)return stretchAt(anim,ms,total);
 let last=first;while(last+1<fr.length&&fr[last+1].active)last++;
 const part=(list,t,span)=>list.length?stretchAt({frames:list,loop:false},t,span):null;
 if(ms<a0)return part(fr.slice(0,first),ms,a0)??fr[first];
 if(ms<a1)return part(fr.slice(first,last+1),ms-a0,a1-a0);
 return part(fr.slice(last+1),ms-a1,Math.max(1,total-a1))??fr[last];
}

// Draw a frame standing on (x,y), facing +1 right / -1 left, at scale k.
// sx / sy stretch about the foot, rot tilts (radians, toward facing).
export function drawFrame(ctx,frame,x,y,{face=1,k=HERO_K,alpha=1,filter='none',lift=0,sx=1,sy=1,rot=0,anchor=ANCHOR}={}){
 if(!frame||!ready(frame.img))return false;
 ctx.save();ctx.globalAlpha*=alpha;if(filter!=='none')ctx.filter=filter;
 ctx.translate(x,y-lift);if(rot)ctx.rotate(rot*face);ctx.scale(face*k*sx,k*sy);
 ctx.drawImage(frame.img,-anchor[0],-anchor[1]);
 ctx.restore();
 return true;
}
