import {tinted} from './night-tint.js';
// 模様替え: dot's home decor sprites (public/art/home-decor/) set out in the home in steps from
// the cabinet: the paper andon by the futon, the rubber plant beside the window, then a cushion
// (sage, then persimmon) in the sunny middle of the tatami; the next step puts it all away.
// Solid pieces block their cell; each piece adds a spot beside it (the andon's switch, the
// cushion to sit on, the plant to look at).
const ITEMS=Object.freeze({
 andon:{cell:[1,3],blocks:true,spot:{id:'andon',label:'和紙の行灯',at:[2,3],note:'和紙ごしの、やわらかい灯り。'}},
 plant:{cell:[9,1],blocks:true,spot:{id:'plant',label:'ゴムの木',at:[8,1],note:'つやつやの大きな葉。ときどき濡れた布で拭いてやる。'}},
 zabuton:{cell:[6,5],blocks:false,spot:{id:'zabuton',label:'座布団',at:[6,5],note:'日だまりの座布団。'}}
});
export const DECOR_STEPS=Object.freeze([
 {items:[],say:'行灯もゴムの木も座布団も、棚と押し入れにしまった。'},
 {items:[['andon']],say:'棚から行灯を出して、布団の枕もとに置いた。'},
 {items:[['andon'],['plant']],say:'窓の横に、ゴムの木の鉢を運んだ。'},
 {items:[['andon'],['plant'],['zabuton','sage']],say:'日だまりに、よもぎ色の座布団を敷いた。'},
 {items:[['andon'],['plant'],['zabuton','persimmon']],say:'座布団を、柿色のほうに替えた。'}
]);
export const decorStep=n=>DECOR_STEPS[((n%DECOR_STEPS.length)+DECOR_STEPS.length)%DECOR_STEPS.length];
const has=(step,id)=>decorStep(step).items.find(([i])=>i===id);

// The home map with the pieces of this step: their blocks and their spots.
export function withDecor(map,step){
 const out={...map,blocked:map.blocked.filter(b=>!String(b.id).startsWith('decor-')),spots:map.spots.filter(s=>!s.decor)};
 for(const [id] of decorStep(step).items){
  const it=ITEMS[id];
  if(it.blocks)out.blocked.push({id:'decor-'+id,rect:[...it.cell,1,1]});
  out.spots.push({...it.spot,decor:true});
 }
 return out;
}

const images=new Map();
function image(name){
 if(!images.has(name)&&typeof Image!=='undefined'){const i=new Image();i.src=`./art/home-decor/${name}.webp`;images.set(name,i);}
 return images.get(name);
}
export function preloadDecor(){for(const n of ['andon-off','andon-on','rubber-plant','zabuton-sage','zabuton-persimmon'])image(n);}
// Files are 192x240 at 2x with the foot at [96,184]; K sets their size on the home plate,
// matched by eye to the hero and the futon.
const K=.62;
function sprite(g,name,x,y,{night}){
 const img=image(name);if(!img?.complete||!img.naturalWidth)return;
 g.save();
 g.drawImage(night?tinted(img,'brightness(.8) saturate(.9)'):img,x-96*K,y-184*K,192*K,240*K);g.restore();
}
// Depth-sorted painters [footY, draw] for the pieces out now. xy: cell -> plate px.
export function decorPainters(g,step,{xy,lit,night}){
 const out=[];
 const at=id=>xy(ITEMS[id].cell);
 const z=has(step,'zabuton');
 if(z){const [x,y]=at('zabuton');out.push([y-30,()=>sprite(g,'zabuton-'+z[1],x,y,{night})]);} // under whoever sits on it
 if(has(step,'plant')){const [x,y]=at('plant');out.push([y,()=>sprite(g,'rubber-plant',x,y,{night})]);}
 if(has(step,'andon')){
  const [x,y]=at('andon');
  out.push([y-40,()=>{if(lit)glow(g,x,y,night);}]); // the light on the tatami goes under everything
  out.push([y,()=>sprite(g,lit?'andon-on':'andon-off',x,y,{night:night&&!lit})]);
 }
 return out;
}
function glow(g,x,y,night){
 const r=night?150:90,c=g.createRadialGradient(x,y-10,4,x,y-10,r);
 c.addColorStop(0,`rgba(255,214,140,${night?.42:.2})`);c.addColorStop(1,'rgba(255,214,140,0)');
 g.save();g.globalCompositeOperation='lighter';g.fillStyle=c;g.beginPath();g.ellipse(x,y-10,r,r*.55,0,0,Math.PI*2);g.fill();g.restore();
}
