// dot's frames for 裏世界: reads each manifest.json and picks the frame for a state's timer.
// All frames are 192x240 with the foot at [96,211], facing right (mirrored for left).
export const ANCHOR=[96,211];
// The casual pack is drawn at this scale next to the town (see hero-pack.js: size/220*199/172).
export const HERO_K=165/220*199/172;

const Q=typeof location!=='undefined'?new URL(location.href).searchParams:new URLSearchParams();
// ?hero=2d: dot's 2D pack, every hero motion (guard / walk / run / idle-umbrella-hug / attack1-3 / dodge / hurt / down / getup)
const TWO_D=['guard','walk','run','idle-umbrella-hug','attack1','attack2','attack3','dodge','hurt','down','getup'];
export const HERO_2D=Q.get('hero')==='2d';
const HERO_ANIMS=['guard','run','attack1','attack2','attack3','dodge','hurt','down','getup',...(HERO_2D?['walk','idle-umbrella-hug']:[])];
const ENEMIES=['kageboushi','chouchin','bakegitsune','kitsunebi'];
// dot's one-shot effects (all 192x240; the impact is anchored at its centre, the rest at the foot)
const VFX=['sweep-horizontal','sweep-rise','umbrella-pop','shadow-impact','reaction/dodge-wisp','reaction/landing-dust','reaction/fox-restored-sparks'];
const sets={vfx:{},hero:{},kageboushi:null,chouchin:null,bakegitsune:null,kitsunebi:null};
let loading=null;

function image(src){const img=new Image();img.src=src;return img;}
function frames(list,base){
 return list.map(f=>({img:image(base+f.file),ms:f.duration_ms,active:!!f.active||f.phase==='active'}));
}
async function json(url){const r=await fetch(url);if(!r.ok)throw Error(url+' '+r.status);return r.json();}

export function loadSprites(){
 loading??=Promise.allSettled([
  ...HERO_ANIMS.map(async a=>{
   // ?hero=claude uses blender/hero_action.py's frames; ?rig dot's rig preview (guard / run only)
   const q=Q;
   const base=HERO_2D&&TWO_D.includes(a)?`./art/hero-2d/${a}/`
    :q.get('hero')==='claude'?`./art/hero-claude/${a}/`
    :q.has('rig')&&['guard','run'].includes(a)?`./art/hero-rig-preview/${a}/`:`./art/hero/casual/${a}/`;
   const m=await json(base+'manifest.json');
   const fr=frames(m.frames,base);
   for(const i of m.hit_frames_1_based??[])if(fr[i-1])fr[i-1].active=true;
   sets.hero[a]={frames:fr,loop:!!m.loop};
  }),
  ...ENEMIES.map(async id=>{
   // ?hero=2d: dot's soft-anime enemies (key poses plus motion sequences) and fox-fire
   const anime=HERO_2D;
   const base=anime?`./art/urasekai/enemies-anime/${id}/`:`./art/urasekai/enemies/${id}/`,m=await json(base+'manifest.json'),anims={};
   for(const [name,a] of Object.entries(m.animations)){
    const fr=frames(a.frames,base);
    const hits=m.attacks?.[name]?.active_frames??(m.attack?.pose===name?m.attack.active_frames:[]);
    for(const i of hits??[])if(fr[i-1])fr[i-1].active=true;
    if(m.projectile?.pose===name&&fr[m.projectile.spawn_frame-1])fr[m.projectile.spawn_frame-1].active=true;
    anims[name]={frames:fr,loop:!!a.loop};
   }
   sets[id]={anims,scale:m.suggested_draw_scale_relative_to_hero??m.recommended_draw_scale_relative_to_hero??1,meta:m,anime};
  }),
  ...(HERO_2D?VFX.map(async id=>{
   const base=`./art/urasekai/vfx-soft-anime/${id}/`,m=await json(base+'manifest.json');
   sets.vfx[id.split('/').pop()]={frames:frames(m.frames,base),loop:false,anchor:m.anchor_px??ANCHOR,meta:m};
  }):[])
 ]);
 return loading;
}

const ready=img=>img&&img.complete&&img.naturalWidth>0;
export const heroAnim=name=>sets.hero[name]??null;
export const enemyAnim=(id,name)=>sets[id]?.anims[name]??null;
export const enemyScale=id=>sets[id]?.scale??1;
export const vfxAnim=id=>sets.vfx[id]??null;
export const enemyIsAnime=id=>!!sets[id]?.anime;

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
