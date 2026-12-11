// The hero's seated and bath-towel sprites (Konetsuchi-Hero-Bath-Pack).
// Frames are single images: 192x240 with the foot anchor at [96,211] (2x: 384x480, [192,422]).
// The original atlas is 160x220 with a 199px tall body; the pack's body is 172px, so pack
// frames are scaled up to stand exactly as tall as the original hero at the same `size`.
import {heroPack} from './hero-pack-manifest.js';

const FW=192,FH=240,AX=96,AY=211,ATLAS_H=220,MATCH=199/172;
const images=new Map();
export const hasPack=key=>key in heroPack;
function image(key){
 if(!images.has(key)){const img=new Image();img.src=`./art/hero/${key}.webp`;images.set(key,img);}
 return images.get(key);
}
export function preloadPack(prefix){for(const k of Object.keys(heroPack))if(k.startsWith(prefix))image(k);}
export function preloadKeys(keys){if(typeof Image!=="undefined")for(const k of keys)image(k);}
const view=face=>face==='up'?'back':face==='down'?'front':face;

// Pack frame for an outfit, pose and facing. Returns null when the pack has no such frame.
// Plain walking and standing in profile (not a gesture) come from the pack for every outfit:
// the clay atlas's two side steps are the same pose, so arms and legs never swung.
// `side:false` keeps the atlas (the teal coat has no pack frames).
const PLAIN=new Set(['walk','idle','rest','settle']);
// The walk cycle goes stand, step 1, stand, step 2. In profile the step frames swing both
// arms out while the stand frame drops them, so the hands flickered in and out like extra
// hands: while walking in profile the stand frame is replaced by the step just shown.
let lastStep=1;
export function sideStep(pose){
 if(pose?.state!=='walk')return 0;
 if(pose.row)lastStep=pose.row;
 return lastStep;
}
export function packKey(outfit,pose,face,{seated=false,side=true}={}){
 const v=view(face);
 if(seated){const k=`${outfit}/sit/${v}`;return hasPack(k)?k:null;}
 if(outfit!=='towel'){                        // work/casual keep the atlas for front, back and gestures
  if(!side||(v!=='left'&&v!=='right')||!PLAIN.has(pose?.state??'rest'))return null;
  const row=sideStep(pose),k=row?`${outfit}/walk/${v}/0${row}`:`${outfit}/stand/${v}`;
  return hasPack(k)?k:null;
 }
 if(pose?.state==='bow')return 'towel/action/bow';
 if(pose?.state==='stretch')return 'towel/action/adjust-head-towel';
 const row=v==='left'||v==='right'?sideStep(pose):pose?.row??0;
 const k=row?`towel/walk/${v}/0${row}`:`towel/stand/${v}`;
 return hasPack(k)?k:`towel/stand/${v}`;
}
// Draws a pack frame standing on (x,y). Returns false while the image is still loading.
// box: [w,h,anchorX,anchorY] for frames that are not the usual 192x240 (the futon);
// flip mirrors a frame drawn facing right into one facing left.
export function drawPack(ctx,key,{x,y,size,night=false,pose=null,box=null,flip=false}){
 const img=image(key);
 if(!img.complete||!img.naturalWidth)return false;
 const k=size/ATLAS_H*MATCH;   // 2x files are drawn into the same 192x240 box
 ctx.save();ctx.translate(x,y);ctx.scale(flip?-k:k,k);
 if(night)ctx.filter='brightness(.84) saturate(.88)';
 if(pose&&!key.includes('/sit/')){
  ctx.translate(pose.sway||0,-(pose.lift||0));ctx.rotate(pose.lean||0);
  ctx.scale(1,1+(pose.breathe||0)/180);
 }
 const [fw,fh,ax,ay]=box??[FW,FH,AX,AY];
 ctx.drawImage(img,-ax,-ay,fw,fh);
 ctx.restore();
 return true;
}
