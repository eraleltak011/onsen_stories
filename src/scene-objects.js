// Objects baked into a Blender plate (on the town street: the curve mirror, parked bikes and cars,
// the swings...), listed in the map's `objects` by blender/street.py. Each one has a white mask
// rendered in Blender. The game cuts the object out of the lit plate (day or night) with its mask
// and draws that cutout again, depth-sorted with the people, so whoever stands behind an object is
// hidden by it. Its footprint is already in the map's collision.
// The ids are where things to do with an object hang: objectNear finds the one beside a cell.
const masks=new Map(),cutouts=new WeakMap();
function mask(name,base){
 if(!masks.has(name)){const img=new Image();img.src=`${base}art/sprites/${name}.webp`;masks.set(name,img);}
 return masks.get(name);
}
export const objectsOf=map=>map?.objects??[];
export function preloadObjects(map,base='./'){for(const o of objectsOf(map))mask(o.mask,base);}
// The object as it looks on this plate: plate pixels inside its mask, built once per plate.
function cutout(plate,o,base){
 let per=cutouts.get(plate);
 if(!per){per=new Map();cutouts.set(plate,per);}
 if(per.has(o.id))return per.get(o.id);
 const m=mask(o.mask,base);
 if(!m.complete||!m.naturalWidth)return null;
 const [x,y,w,h]=o.rect,x0=Math.max(0,x),y0=Math.max(0,y),x1=Math.min(plate.width,x+w),y1=Math.min(plate.height,y+h);
 if(x1<=x0||y1<=y0){per.set(o.id,false);return false;}
 const c=document.createElement('canvas');c.width=w;c.height=h;
 const k=c.getContext('2d');
 k.drawImage(m,0,0,w,h);
 k.globalCompositeOperation='source-in';
 k.drawImage(plate,x0,y0,x1-x0,y1-y0,x0-x,y0-y,x1-x0,y1-y0);
 per.set(o.id,c);
 return c;
}
// [footY, draw] pairs to sort with the people. plate is the lit room canvas, drawn 1:1 in plate px.
export function objectPainters(g,map,plate,{base='./'}={}){
 if(!plate)return [];
 const out=[];
 for(const o of objectsOf(map)){
  const c=cutout(plate,o,base);
  if(c)out.push([o.foot[1],()=>g.drawImage(c,o.rect[0],o.rect[1])]);
 }
 return out;
}
const inCells=([x,y],[c,r,w,h])=>x>=c&&x<c+w&&y>=r&&y<r+h;
// The object whose footprint is beside (or under) a cell, nearest first; for actions on objects.
export function objectNear(map,cell,reach=1){
 let best=null,bestD=Infinity;
 for(const o of objectsOf(map)){
  const [c,r,w,h]=o.cells;
  const dx=Math.max(c-cell[0],0,cell[0]-(c+w-1)),dy=Math.max(r-cell[1],0,cell[1]-(r+h-1)),d=Math.max(dx,dy);
  if(d<=reach&&d<bestD){best=o;bestD=d;}
 }
 return best;
}
export const objectAt=(map,cell)=>objectsOf(map).find(o=>inCells(cell,o.cells))??null;
