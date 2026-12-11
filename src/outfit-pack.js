// dot's extra outfits (public/art/hero/outfits/<dir>/): stand and sit front/right/back, and a
// two-frame walk front, right and back. Left is the right frame mirrored; gestures stand.
export const OUTFITS=Object.freeze({raincoat:'raincoat',pajamas:'pajamas'});
import {sideStep} from './hero-pack.js';
const view=face=>face==='up'?'back':face==='down'?'front':face;
export function outfitFrame(coat,pose,face,{seated=false}={}){
 const dir=OUTFITS[coat];if(!dir)return null;
 const v=view(face),side=v==='left'||v==='right',flip=v==='left',d=side?'right':v==='back'?'back':'front';
 if(seated)return {key:`outfits/${dir}/sit/${d}/01`,flip};
 if(side){const step=sideStep(pose);if(step)return {key:`outfits/${dir}/walk/right/0${step}`,flip};} // four-step profile walk
 else if(pose?.state==='walk'&&pose.row)return {key:`outfits/${dir}/walk/${d}/0${pose.row}`,flip};
 return {key:`outfits/${dir}/stand/${d}/01`,flip};
}
export const outfitKeys=coat=>{
 const dir=OUTFITS[coat];if(!dir)return [];
 return [...['stand','sit'].flatMap(a=>['front','right','back'].map(d=>`outfits/${dir}/${a}/${d}/01`)),...['front','back'].flatMap(d=>[`outfits/${dir}/walk/${d}/01`,`outfits/${dir}/walk/${d}/02`]),...[1,2,3,4].map(i=>`outfits/${dir}/walk/right/0${i}`)];
};
