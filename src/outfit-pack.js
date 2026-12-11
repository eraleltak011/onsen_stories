// dot's extra outfits (public/art/hero/outfits/<dir>/): stand and sit front/right/back, and a
// two-frame walk to the right. Left is the right frame mirrored; walking toward or away from
// the camera bobs the standing frame (the walk pose's lift, lean and sway); gestures stand.
export const OUTFITS=Object.freeze({raincoat:'raincoat',pajamas:'pajamas'});
const view=face=>face==='up'?'back':face==='down'?'front':face;
export function outfitFrame(coat,pose,face,{seated=false}={}){
 const dir=OUTFITS[coat];if(!dir)return null;
 const v=view(face),side=v==='left'||v==='right',flip=v==='left',d=side?'right':v==='back'?'back':'front';
 if(seated)return {key:`outfits/${dir}/sit/${d}/01`,flip};
 if(side&&pose?.row&&(pose.state??'walk')==='walk')return {key:`outfits/${dir}/walk/right/0${pose.row}`,flip};
 return {key:`outfits/${dir}/stand/${d}/01`,flip};
}
export const outfitKeys=coat=>{
 const dir=OUTFITS[coat];if(!dir)return [];
 return [...['stand','sit'].flatMap(a=>['front','right','back'].map(d=>`outfits/${dir}/${a}/${d}/01`)),`outfits/${dir}/walk/right/01`,`outfits/${dir}/walk/right/02`];
};
