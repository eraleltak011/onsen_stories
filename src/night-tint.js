// Night darkening, baked once per image instead of a canvas `filter` on every draw.
// A filtered drawImage costs a full filter pass each time (measured ~400x a plain draw),
// so each sprite / atlas gets one darkened copy and every later frame draws that copy.
export const NIGHT='brightness(.84) saturate(.88)';
const browser=typeof document!=='undefined'&&typeof HTMLImageElement!=='undefined';
const isImage=v=>browser&&(v instanceof HTMLImageElement||v instanceof HTMLCanvasElement);
const ready=img=>isImage(img)&&(img instanceof HTMLCanvasElement||(img.complete&&img.naturalWidth>0));
const baked=new Map(); // filter -> WeakMap(image -> canvas)

// The darkened copy of img (same size, so source rects still match); img itself while it
// loads, outside a browser, or with no filter. Without canvas filters the copy is undarkened.
export function tinted(img,filter=NIGHT){
 if(!filter||!ready(img))return img;
 let cache=baked.get(filter);if(!cache)baked.set(filter,cache=new WeakMap());
 let copy=cache.get(img);
 if(!copy){
  copy=document.createElement('canvas');
  copy.width=img.naturalWidth||img.width;copy.height=img.naturalHeight||img.height;
  const g=copy.getContext('2d');g.filter=filter;g.drawImage(img,0,0);
  cache.set(img,copy);
 }
 return copy;
}
// The same for a bag of images ({id: image}): a darkened view, one per bag and filter.
const views=new Map();
export function tintedArt(art,filter=NIGHT){
 if(!filter||!art||!browser)return art;
 let cache=views.get(filter);if(!cache)views.set(filter,cache=new WeakMap());
 let view=cache.get(art);
 if(!view)cache.set(art,view=new Proxy(art,{get:(t,k)=>{const v=t[k];return isImage(v)?tinted(v,filter):v;}}));
 return view;
}
