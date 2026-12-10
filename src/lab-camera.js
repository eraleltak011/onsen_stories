// The playable floor of the oblique bath fits inside this crop throughout the walk.
export const CENTER_CAMERA=Object.freeze({zoom:2.25,anchorX:.5,anchorY:.625,heroHeight:214});
export const centerHeroSize=zoom=>CENTER_CAMERA.heroHeight/zoom;
export function createLabCamera(width,height){
 if(!Number.isFinite(width)||!Number.isFinite(height)||width<=0||height<=0)throw new RangeError('Invalid lab camera dimensions');
 // width/height are the view; a room may be wider than the view (a long street), set per reset.
 let mode='fixed',zoom=1,x=0,y=0,gx=0,gy=0,bounded=false,ww=width,wh=height;
 const limit=(n,max)=>Math.min(max,Math.max(0,n)),crop=()=>[width/zoom,height/zoom],snapshot=()=>({zoom,x,y});
 function centerOn(px,py){
  const [w,h]=crop();
  if(Number.isFinite(px)){
   const target=px-w*CENTER_CAMERA.anchorX;
   x=gx=bounded?limit(target,ww-w):target;
  }
  if(Number.isFinite(py)){
   const target=py-h*CENTER_CAMERA.anchorY;
   y=gy=bounded?limit(target,wh-h):target;
  }
  return snapshot();
 }
 function reset(next='fixed',px=width/2,py=height/2,options={}){
  ww=Number.isFinite(options.worldWidth)&&options.worldWidth>0?options.worldWidth:width;
  wh=Number.isFinite(options.worldHeight)&&options.worldHeight>0?options.worldHeight:height;
  mode=['follow','side','center'].includes(next)?next:'fixed';
  zoom=mode==='center'?(Number.isFinite(options.zoom)?Math.min(4,Math.max(1,options.zoom)):CENTER_CAMERA.zoom):mode==='side'?1.48:mode==='follow'?1.32:1;
  bounded=Boolean(options.bounded);
  if(mode==='center')return centerOn(Number.isFinite(px)?px:ww/2,Number.isFinite(py)?py:wh/2);
  const [w,h]=crop();
  x=gx=mode!=='fixed'?limit((Number.isFinite(px)?px:ww/2)-w*(mode==='side'?.37:.5),ww-w):0;
  y=gy=mode!=='fixed'?limit((Number.isFinite(py)?py:wh/2)-h*(mode==='side'?.795:.5),wh-h):0;
  return snapshot();
 }
 function update(px,py,dt=0,{reduced=false,face='right'}={}){
  if(mode==='fixed')return snapshot();
  if(mode==='center')return centerOn(px,py);
  const [w,h]=crop(),dx=w*.065,dy=h*.07;
  if(mode==='side'&&Number.isFinite(px))gx=limit(px-w*(face==='left'?.64:.36),ww-w);
  if(mode==='follow'&&Number.isFinite(px)){
   if(px<gx+w/2-dx)gx=limit(px-w/2+dx,ww-w);
   if(px>gx+w/2+dx)gx=limit(px-w/2-dx,ww-w);
  }
  if(mode==='follow'&&Number.isFinite(py)){
   if(py<gy+h/2-dy)gy=limit(py-h/2+dy,wh-h);
   if(py>gy+h/2+dy)gy=limit(py-h/2-dy,wh-h);
  }
  const alpha=reduced?1:1-Math.exp(-limit(Number.isFinite(dt)?dt:0,60)/102);
  x+=(gx-x)*alpha;y+=(gy-y)*alpha;
  if(Math.abs(gx-x)<.22)x=gx;if(Math.abs(gy-y)<.22)y=gy;
  return snapshot();
 }
 return {reset,update,get current(){return snapshot();},get moving(){return x!==gx||y!==gy;},
  get world(){return [ww,wh];},
  screenToWorld(px,py){return [x+px/zoom,y+py/zoom];}};
}
