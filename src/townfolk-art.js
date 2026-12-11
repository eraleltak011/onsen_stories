import {appearance,parts} from './townfolk.js';
const source='./art/townfolk/';
export async function loadFolkArt(loadImage){
 const names=Object.entries(parts).filter(([kind])=>kind!=='gender').flatMap(([kind,variants])=>Object.keys(variants).flatMap(id=>kind==='hair'?['hair-'+id,'back-'+id]:[kind+'-'+id]));
 for(const wear of Object.keys(parts.wear))for(const skin of Object.keys(parts.skin))if(skin!=='peach')names.push('wear-'+wear+'-'+skin);
 for(const kind of ['skin','face','hair','wear'])for(const id of Object.keys(parts[kind]))names.push('side-'+kind+'-'+id);
 for(const wear of Object.keys(parts.wear))for(const layer of ['sleeve','far','near'])names.push('side-'+layer+'-'+wear);
 for(const skin of Object.keys(parts.skin))for(const layer of ['ear','hand'])names.push('side-'+layer+'-'+skin);
 const art=Object.fromEntries(await Promise.all(names.map(async id=>[id,await loadImage(source+id+'.webp')])));
 // dot's hand props (gesture-props/): the prop and, per skin, the fingers that close over it
 await Promise.all(Object.values(FOLK_PROPS).flatMap(prop=>[prop,...Object.keys(parts.skin).map(skin=>prop+'-fingers-'+skin)].map(async id=>{
  try{art['gp-'+id]=await loadImage(`${source}gesture-props/${id}.webp`);}catch{/* the drawn prop stays */}
 })));
 // dot's walking bodies (walk/): optional, the old stepped parts stay if one fails to load
 await Promise.all(Object.keys(parts.wear).flatMap(wear=>WALK_VIEWS.map(async view=>{
  try{art[`walk-${wear}-${view}`]=await loadImage(`${source}walk/${wear}-${view}.webp`);}catch{/* keep the parts */}
 })));
 // dot's clay townsfolk (townfolk-clay/): whole drawn people that replace the parts for the seven residents
 try{
  const manifest=await (await fetch('./art/townfolk-clay/manifest.json')).json();
  art.clay={};
  await Promise.all(Object.entries(manifest.people).map(async([id,person])=>{
   try{
    const sheet=async key=>person[key]?{image:await loadImage('./art/townfolk-clay/'+person[key].image),actions:person[key].actions}:null;
    art.clay[id]={idle:{image:await loadImage('./art/townfolk-clay/'+person.image),frames:person.frames},walk:await sheet('walk'),gesture:await sheet('gesture'),breath:await sheet('breath').catch(()=>null)};
   }catch{/* this one keeps the parts */}
  }));
 }catch{/* no clay pack: everyone keeps the parts */}
 return art;
}
// Walk sheets: four steps across (145/120/145/120 ms of a 530 ms stride), one row per skin;
// cells 160x220 on the same foot [80,214] as the parts. The head rides the step's offset.
const WALK_VIEWS=['front','right','back'],SKIN_ROWS=['peach','honey','warm','rose'];
const STEP_MS=[145,120,145,120],STRIDE=530,HEAD_Y={front:[0,-1.3,0,-1.3],right:[0,-1.35,0,-1.35],back:[0,-1.3,0,-1.3]};
// Remodel the assembled silhouette, not each WebP: stock portraits, walking
// bodies and the parts workbench all use the same floor / crown anchors.
const FLOOR=[80,214], CROWN=[80,14];
const shapeFor=view=>view==='profile'?PROFILE_SHAPE:FRONT_SHAPE;
const FRONT_SHAPE={body:[1.08,.89],head:[1.17,1.22],oldBody:[1.08,.93]};
const PROFILE_SHAPE={body:[1.07,.89],head:[1.17,1.23],oldBody:[1.04,.94]};
function scaleAbout(g,[x,y],[sx,sy]){
 g.translate(x,y);g.scale(sx,sy);g.translate(-x,-y);
}

function walkCell(phase){
 let t=((phase/(Math.PI*2))%1+1)%1*STRIDE;
 for(let i=0;i<4;i++){if(t<STEP_MS[i])return i;t-=STEP_MS[i];}
 return 3;
}
function drawWalking(g,art,look,view,phase){
 const sheet=art[`walk-${look.wear}-${view==='profile'?'right':view}`];
 if(!sheet)return false;
 const col=walkCell(phase),row=Math.max(0,SKIN_ROWS.indexOf(look.skin)),head=HEAD_Y[view==='profile'?'right':view][col];
 const layer=id=>{const img=art[id];if(img)g.drawImage(img,0,head);};
 const shape=shapeFor(view);
 g.save();scaleAbout(g,FLOOR,shape.body);
 g.drawImage(sheet,col*160,row*220,160,220,0,0,160,220);
 g.restore();g.save();scaleAbout(g,CROWN,shape.head);
 if(view==='profile')for(const id of ['side-skin-'+look.skin,'side-hair-'+look.hair,'side-ear-'+look.skin,'side-face-'+look.face])layer(id);
 else{layer('hair-'+look.hair);layer('skin-'+look.skin);layer(view==='back'?'back-'+look.hair:'face-'+look.face);}
 g.restore();
 return true;
}
// A clay resident's cell for this moment: gesture (front/right only, played once over p), walk, breath, idle.
export function clayCell(clay,{view,moving=false,gait=0,ms=0,gesture=null}){
 const dir=view==='profile'?'right':view;
 const timed=(frames,t)=>{for(const f of frames){if(t<f.duration_ms)return f;t-=f.duration_ms;}return frames.at(-1);};
 const frames=a=>a?.frames;
 if(moving&&clay.walk?.actions[dir]){
  const f=clay.walk.actions[dir].frames[walkCell(gait)];
  return {image:clay.walk.image,rect:f.rect_px};
 }
 const g=frames(clay.gesture?.actions[dir]);
 if(!moving&&gesture&&g&&gesture.p>=0&&gesture.p<1){
  const total=g.reduce((n,f)=>n+f.duration_ms,0);
  return {image:clay.gesture.image,rect:timed(g,gesture.p*total).rect_px};
 }
 const b=frames(clay.breath?.actions[dir]);
 if(!moving&&b){
  const total=b.reduce((n,f)=>n+f.duration_ms,0);
  return {image:clay.breath.image,rect:timed(b,((ms%total)+total)%total).rect_px};
 }
 return {image:clay.idle.image,rect:clay.idle.frames[dir].rect};
}
export function drawFolkParts(g,art,recipe,{back=false,moving=false,phase=0}={}){
 const look=appearance(recipe);
 const headBob=moving?Math.sin(phase*2)**2*2:0;
 const body=art['wear-'+look.wear+'-'+look.skin]??art['wear-'+look.wear];
 g.save();scaleAbout(g,FLOOR,FRONT_SHAPE.body);
 if(body){
  if(moving){
   g.drawImage(body,0,0,160,185,0,-headBob,160,185);
   for(const [x,sign] of [[0,1],[80,-1]]){
    const lift=Math.max(0,Math.sin(phase*sign))*3.8;
    g.drawImage(body,x,181,80,39,x+Math.sin(phase)*sign*1.3,181-lift,80,39);
   }
  }else g.drawImage(body,0,0);
 }
 g.restore();g.save();scaleAbout(g,CROWN,FRONT_SHAPE.head);
 const layer=id=>{const img=art[id];if(img)g.drawImage(img,0,-headBob);};
 layer('hair-'+look.hair);
 layer('skin-'+look.skin);
 if(back)layer('back-'+look.hair);else layer('face-'+look.face);
 g.restore();
}
export const folkView=face=>face==='right'||face==='left'?'profile':face==='up'?'back':'front';
export function drawProfileParts(g,art,recipe,{moving=false,phase=0}={}){
 const look=appearance(recipe),bob=moving?Math.sin(phase)**2*1.7:0,swing=moving?Math.sin(phase):0;
 const layer=(id,x=0,y=0)=>{const im=art['side-'+id];if(im)g.drawImage(im,x,y);};
 g.save();scaleAbout(g,FLOOR,PROFILE_SHAPE.body);
 for(const [name,sign] of [['far',-1],['near',1]]){
  g.save();g.translate(81,153);
  g.rotate(sign*swing*.185);g.translate(-81,-153);
  layer(name+'-'+look.wear,0,-Math.max(0,swing*sign)*4.4);
  g.restore();
 }
 layer('wear-'+look.wear,0,-bob);
 g.save();g.translate(75,103-bob);g.rotate(-swing*.21);g.translate(-75,-103);
 layer('sleeve-'+look.wear);layer('hand-'+look.skin);g.restore();
 g.restore();g.save();scaleAbout(g,CROWN,PROFILE_SHAPE.head);
 layer('skin-'+look.skin,0,-bob);
 layer('hair-'+look.hair,0,-bob);
 layer('ear-'+look.skin,0,-bob);
 layer('face-'+look.face,0,-bob);g.restore();
}
// resident-gestures prop ids -> dot's sprites (64x80, held at [32,35], 1px = 1 sprite px)
export const FOLK_PROPS={bag:'shopping-bag',ramune:'ramune',clipboard:'circular-board',memo:'shopping-memo'};
// Draws a gesture's prop from dot's sprites where the drawn one used to sit; false if there is none.
export function drawFolkProp(g,art,look,pose,{x,y,size,face='down',night=false,who}){
 if(art?.clay?.[who])return true; // the clay sheets carry their own props and hands
 const id=FOLK_PROPS[pose?.spec?.prop],prop=id&&art?.['gp-'+id];
 if(!prop||pose.alpha<=.015)return !!prop;
 const fingers=art['gp-'+id+'-fingers-'+appearance(look).skin];
 g.save();g.translate(x,y);g.scale(size/220*(face==='left'?-1:1),size/220);
 if(night)g.filter='brightness(.83) saturate(.9)';
 // Authored prop grip offsets are in the old drawn body space. Reposition
 // only the grip to follow the shorter body; keep the prop and fingers intact.
 const {body,oldBody}=shapeFor(folkView(face));
 g.translate((pose.spec.x+pose.dx)*body[0]/oldBody[0],(pose.spec.y+pose.dy)*body[1]/oldBody[1]);
 g.rotate(pose.turn);g.globalAlpha*=pose.alpha;
 g.drawImage(prop,-32,-35);if(fingers)g.drawImage(fingers,-32,-35);
 g.restore();
 return true;
}
export function drawTownfolk(g,art,look,{x,y,size,face='down',night=false,moving=false,gait=0,lean=0,compress=0,who,ms=0,gesture=null}){
 const scale=size/220,view=folkView(face),clay=art?.clay?.[who];
 if(clay){
  // drawn at the cell's own proportions: no lean/squash or part reshaping on top
  const {image,rect}=clayCell(clay,{view,moving,gait,ms,gesture});
  g.save();g.translate(x,y);g.scale(scale*(face==='left'?-1:1),scale);
  if(night)g.filter='brightness(.83) saturate(.9)';
  g.drawImage(image,rect[0],rect[1],rect[2],rect[3],-80,-214,rect[2],rect[3]);
  g.restore();return;
 }
 g.save();
 g.translate(x,y);g.scale(scale*(face==='left'?-1:1),scale*(1+compress));
 const walking=moving&&art[`walk-${appearance(look).wear}-${view==='profile'?'right':view}`];
 g.rotate(moving&&!walking?Math.sin(gait)*.015:moving?0:lean); // the sheets carry their own sway
 if(night)g.filter='brightness(.83) saturate(.9)';
 g.translate(-80,-214);
 if(walking)drawWalking(g,art,appearance(look),view,gait);
 else if(view==='profile')drawProfileParts(g,art,look,{moving,phase:gait});
 else drawFolkParts(g,art,look,{back:view==='back',moving,phase:gait});
 g.restore();
}
export function mountParts(host,artPromise){
 const panel=host.querySelector('[data-parts-panel]'), canvas=host.querySelector('canvas'), g=canvas.getContext('2d'), selectors={};
 const names={gender:'性別（設定）',skin:'肌の色',face:'顔',hair:'髪',wear:'服'};
 for(const key of Object.keys(names)){
  const label=document.createElement('label');label.textContent=names[key];
  const select=document.createElement('select');
  for(const [value,copy] of Object.entries(parts[key])){
   const o=document.createElement('option');o.value=value;o.textContent=copy;select.append(o);
  }
  if(key==='gender')select.value='unspecified';
  label.append(select);panel.append(label);selectors[key]=select;
 }
 const dirLabel=document.createElement('label');dirLabel.textContent='向き';
 const direction=document.createElement('select');
 for(const [value,label] of [['down','正面'],['right','右向き'],['left','左向き'],['up','後ろ']]){
  const item=document.createElement('option');item.value=value;item.textContent=label;direction.append(item);
 }
 dirLabel.append(direction);panel.append(dirLabel);
 artPromise.then(art=>{
  if(!art){host.querySelector('[data-parts-status]').textContent='住人パーツを読み込めませんでした。';return;}
  const paint=()=>{
   g.clearRect(0,0,160,220);
   drawTownfolk(g,art,Object.fromEntries(Object.entries(selectors).map(([key,input])=>[key,input.value])),{x:80,y:214,size:220,face:direction.value});
  };
  panel.addEventListener('change',paint);paint();
 }).catch(()=>{});
}
