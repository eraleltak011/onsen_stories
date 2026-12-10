// 裏世界の路地, painted to sit with dot's 2D hero pack: warm brown ink lines, flat fills with one
// soft shade, a storybook dusk. Used with ?hero=2d (add &bg=clay to keep the clay street).
// Everything is drawn once into canvases; render.js scrolls them and adds the live glows.
import {seeded} from './combat.js';

const INK='#3d2833',INK_SOFT='rgba(61,40,51,.45)',INK_FAINT='rgba(61,40,51,.18)';
const canvas=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};
function line(g,w=2,c=INK){g.strokeStyle=c;g.lineWidth=w;g.lineJoin='round';g.lineCap='round';g.stroke();}
function box(g,x,y,w,h,fill,{r=0,lw=2,ink=INK}={}){g.beginPath();if(r)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h);g.fillStyle=fill;g.fill();if(lw)line(g,lw,ink);}
function grain(g,w,h,seed,n,a){
 const r=seeded(seed);
 for(let i=0;i<n;i++){g.fillStyle=r()<.5?`rgba(255,236,214,${a})`:`rgba(40,20,44,${a})`;g.fillRect(r()*w,r()*h,1+r()*1.6,1+r()*1.6);}
}
// Several circles as one outlined blob: stroke them all first, then fill over the inner lines.
function blob(g,circles,fill,lw=2.4,ink=INK_SOFT){
 g.strokeStyle=ink;g.lineWidth=lw*2;
 for(const [x,y,r] of circles){g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.stroke();}
 g.fillStyle=fill;
 for(const [x,y,r] of circles){g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill();}
}

// ---------------------------------------------------------------- sky (scrolls at 1/4)
export function paintSky2d(w,H,FT){
 const c=canvas(w,H),g=c.getContext('2d'),r=seeded(13);
 const sky=g.createLinearGradient(0,0,0,FT);
 sky.addColorStop(0,'#35305f');sky.addColorStop(.42,'#6c5288');sky.addColorStop(.78,'#d38d96');sky.addColorStop(1,'#f5c79c');
 g.fillStyle=sky;g.fillRect(0,0,w,H);
 // a few early stars
 for(let i=0;i<40;i++){const x=r()*w,y=r()*120;g.fillStyle=`rgba(255,240,220,${.3+r()*.5})`;g.beginPath();g.arc(x,y,.8+r()*1.1,0,Math.PI*2);g.fill();}
 // the sun that does not set: a soft halo and an outlined disc
 const sx=w*.55,sy=206;
 const halo=g.createRadialGradient(sx,sy,10,sx,sy,150);halo.addColorStop(0,'rgba(255,226,180,.7)');halo.addColorStop(1,'rgba(255,200,160,0)');
 g.fillStyle=halo;g.fillRect(0,0,w,H);
 g.beginPath();g.arc(sx,sy,32,0,Math.PI*2);g.fillStyle='#fff0cf';g.fill();line(g,2,'rgba(214,120,96,.7)');
 // clouds: lilac with a peach underside
 for(let i=0;i<11;i++){
  const cx=r()*w,cy=50+r()*120,s=.6+r()*.8,parts=[];
  for(let k=0;k<5;k++)parts.push([cx+(k-2)*22*s+(r()-.5)*8,cy-(k%2?10:4)*s-r()*8*s,(16+r()*12)*s]);
  parts.push([cx,cy+4*s,30*s]);
  blob(g,parts,'#9a77a6',1.4);
  g.save();g.beginPath();for(const [x,y,rr] of parts){g.moveTo(x+rr,y);g.arc(x,y,rr,0,Math.PI*2);}g.clip();
  g.fillStyle='rgba(246,176,156,.75)';g.beginPath();g.ellipse(cx,cy+26*s,90*s,22*s,0,0,Math.PI*2);g.fill();g.restore();
 }
 // far hills, then the roofs of the town on the other side
 g.beginPath();g.moveTo(0,FT);
 for(let x=0;x<=w;x+=20)g.lineTo(x,FT-70-Math.sin(x/170)*22-Math.sin(x/61)*8);
 g.lineTo(w,FT);g.closePath();g.fillStyle='#7a5d8e';g.fill();line(g,1.6,INK_SOFT);
 for(let x=-20;x<w;){
  const bw=70+r()*120,bh=30+r()*60,top=FT-bh;
  g.beginPath();g.moveTo(x,FT);g.lineTo(x,top);g.lineTo(x+bw,top);g.lineTo(x+bw,FT);g.closePath();g.fillStyle='#5c4878';g.fill();line(g,1.6,INK_SOFT);
  g.beginPath();g.moveTo(x-10,top+4);g.quadraticCurveTo(x+bw/2,top-8,x+bw+10,top+4);g.lineTo(x+bw-6,top-14);g.lineTo(x+6,top-14);g.closePath();
  g.fillStyle='#463a64';g.fill();line(g,1.6,INK_SOFT);
  if(r()<.5){g.fillStyle='rgba(255,210,150,.85)';g.fillRect(x+12+r()*(bw-34),top+12+r()*(bh-30),10,8);}
  x+=bw+2;
 }
 grain(g,w,H,3,9000,.05);
 return c;
}

// ---------------------------------------------------------------- pieces
function chochin(g,x,y,s=1,col='#d9543f'){
 g.beginPath();g.moveTo(x,y-14*s);g.lineTo(x,y-9*s);line(g,1.2);
 g.beginPath();g.ellipse(x,y+3*s,9*s,12*s,0,0,Math.PI*2);g.fillStyle=col;g.fill();
 g.save();g.clip();
 g.fillStyle='rgba(255,214,160,.55)';g.beginPath();g.ellipse(x-2*s,y+1*s,4*s,9*s,0,0,Math.PI*2);g.fill();
 g.strokeStyle='rgba(120,30,30,.45)';g.lineWidth=1;for(let k=-2;k<=2;k++){g.beginPath();g.moveTo(x-10*s,y+3*s+k*4.4*s);g.quadraticCurveTo(x,y+5*s+k*4.4*s,x+10*s,y+3*s+k*4.4*s);g.stroke();}
 g.restore();
 g.beginPath();g.ellipse(x,y+3*s,9*s,12*s,0,0,Math.PI*2);line(g,1.6);
 box(g,x-5.5*s,y-10*s,11*s,3.5*s,'#3a2a2e',{lw:1.2});box(g,x-5.5*s,y+14*s,11*s,3.5*s,'#3a2a2e',{lw:1.2});
}
function torii(g,cx,base,s=1){
 const red='#c8553f',redSh='#9a3d33',top='#33262f',tw=76*s,th=186*s;
 for(const d of [-1,1]){
  const x=cx+d*tw;
  g.beginPath();g.moveTo(x-8*s,base);g.lineTo(x-7*s,base-th);g.lineTo(x+7*s,base-th);g.lineTo(x+8*s,base);g.closePath();g.fillStyle=red;g.fill();
  g.save();g.clip();g.fillStyle=redSh;g.fillRect(x+1*s,base-th,9*s,th);g.restore();
  g.beginPath();g.moveTo(x-8*s,base);g.lineTo(x-7*s,base-th);g.lineTo(x+7*s,base-th);g.lineTo(x+8*s,base);g.closePath();line(g,2);
  box(g,x-11*s,base-16*s,22*s,16*s,top,{lw:2});
 }
 box(g,cx-tw-24*s,base-th+34*s,2*tw+48*s,12*s,red,{lw:2});
 box(g,cx-tw-30*s,base-th-4*s,2*tw+60*s,12*s,red,{lw:2});
 g.beginPath();g.moveTo(cx-tw-52*s,base-th-26*s);g.quadraticCurveTo(cx,base-th-6*s,cx+tw+52*s,base-th-26*s);
 g.lineTo(cx+tw+42*s,base-th-6*s);g.quadraticCurveTo(cx,base-th+8*s,cx-tw-42*s,base-th-6*s);g.closePath();g.fillStyle=top;g.fill();line(g,2);
 box(g,cx-15*s,base-th+6*s,30*s,30*s,'#3a2a32',{lw:2,r:2});
 g.fillStyle='#f0d9a8';g.font=`bold ${12*s}px serif`;g.textAlign='center';g.textBaseline='middle';
 g.fillText('稲',cx,base-th+14*s);g.fillText('荷',cx,base-th+28*s);
}
function stoneLantern(g,x,base,s=1,lit=true){
 const st='#9a92a8',sh='#776f88';
 box(g,x-20*s,base-14*s,40*s,14*s,sh,{lw:2,r:2});
 box(g,x-7*s,base-62*s,14*s,48*s,st,{lw:2});
 box(g,x-18*s,base-72*s,36*s,10*s,st,{lw:2,r:2});
 box(g,x-14*s,base-98*s,28*s,26*s,st,{lw:2});
 box(g,x-8*s,base-92*s,16*s,14*s,lit?'#ffcf8a':'#3a3040',{lw:1.6});
 g.beginPath();g.moveTo(x-30*s,base-96*s);g.quadraticCurveTo(x,base-104*s,x+30*s,base-96*s);g.lineTo(x+4*s,base-118*s);g.lineTo(x-4*s,base-118*s);g.closePath();
 g.fillStyle=st;g.fill();line(g,2);
 g.beginPath();g.arc(x,base-121*s,5*s,0,Math.PI*2);g.fillStyle=st;g.fill();line(g,1.8);
 // a little moss
 g.fillStyle='#7d9a6a';for(const [mx,my] of [[-14,-98],[10,-73],[-16,-12]]){g.beginPath();g.ellipse(x+mx*s,base+my*s,6*s,3*s,0,0,Math.PI*2);g.fill();}
}
function vending(g,x,base){
 const w=72,h=150,l=x-w/2,t=base-h;
 box(g,l,t,w,h,'#e3dcea',{r:6,lw:2.2});
 g.save();g.beginPath();g.roundRect(l,t,w,h,6);g.clip();g.fillStyle='#c4b9d0';g.fillRect(l+w-14,t,14,h);g.restore();
 box(g,l+8,t+10,w-22,62,'#9c6ad6',{r:3,lw:1.8});
 for(let row=0;row<3;row++)for(let k=0;k<4;k++){
  const bx=l+14+k*12,by=t+16+row*20;box(g,bx,by,7,14,['#f4e7b0','#ff9a8a','#a8e0d0','#ffd0f0'][(row+k)%4],{r:2,lw:1});
 }
 g.beginPath();g.moveTo(l+12,t+18);g.lineTo(l+30,t+40);g.lineTo(l+24,t+56);line(g,1.4,'rgba(255,255,255,.8)');   // the crack
 box(g,l+w-26,t+84,8,16,'#6a6278',{lw:1.4,r:2});
 box(g,l+8,t+112,w-22,22,'#2e2838',{r:3,lw:1.8});
 g.fillStyle='#f0e4ff';g.font='bold 9px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('つめた〜い',l+w/2-6,t+80);
}
function plant(g,x,base,r){
 box(g,x-12,base-20,24,20,'#c0704f',{r:3,lw:1.8});
 g.fillStyle='rgba(0,0,0,.15)';g.fillRect(x-12,base-20,24,4);
 const leaves=[];for(let i=0;i<5;i++)leaves.push([x+(r()-.5)*26,base-28-r()*22,7+r()*6]);
 blob(g,leaves,'#6f8f62',1.4,INK);
 g.fillStyle='#8fb07a';for(const [lx,ly,lr] of leaves){g.beginPath();g.arc(lx-lr*.3,ly-lr*.3,lr*.35,0,Math.PI*2);g.fill();}
}

// ---------------------------------------------------------------- the street (scrolls 1:1)
// out: lanterns [x,y] for the flicker pass, poles x, doors [x,y].
export function paintStreet2d({w,H,FT,out,vending:vend,stones,shrineX,crossingX}){
 const c=canvas(w,H),g=c.getContext('2d'),r=seeded(31);
 out.lanterns.length=0;out.poles.length=0;out.doors.length=0;
 const walls=['#a48f9e','#9a8aa6','#ae9490','#a0939e'],woods=['#6d4f52','#5e4b5e','#735852','#62525c'];
 const signs=['湯','酒','たばこ','駄菓子','氷','質'];
 for(let x=0;x<w;){
  const bw=170+Math.floor(r()*120),top=66+r()*50,wall=walls[Math.floor(r()*4)],wood=woods[Math.floor(r()*4)];
  const mid=top+100;
  // gap into the dark between houses
  box(g,x-6,top,6,FT-top,'#2d2438',{lw:0});
  // upper plaster wall, soft shade low and on the right
  box(g,x,top,bw,mid-top,wall,{lw:2});
  g.save();g.beginPath();g.rect(x,top,bw,mid-top);g.clip();
  const sg=g.createLinearGradient(0,top,0,mid);sg.addColorStop(0,'rgba(60,40,80,0)');sg.addColorStop(1,'rgba(60,40,80,.22)');g.fillStyle=sg;g.fillRect(x,top,bw,mid-top);
  g.fillStyle='rgba(60,40,80,.12)';g.fillRect(x+bw-18,top,18,mid-top);g.restore();
  // an upstairs window: lit shoji or a closed amado
  const wx=x+18+r()*(bw-110),lit=r()<.55;
  if(lit){
   const glow=g.createRadialGradient(wx+36,top+56,4,wx+36,top+56,70);glow.addColorStop(0,'rgba(255,210,150,.35)');glow.addColorStop(1,'rgba(255,210,150,0)');g.fillStyle=glow;g.fillRect(wx-40,top,150,mid-top);
   box(g,wx,top+30,72,50,'#f7d79f',{lw:2});
   g.beginPath();for(let k=1;k<4;k++){g.moveTo(wx+k*18,top+30);g.lineTo(wx+k*18,top+80);}g.moveTo(wx,top+55);g.lineTo(wx+72,top+55);line(g,1.4,'#8a5e48');
   if(r()<.35){g.fillStyle='rgba(70,40,60,.55)';g.beginPath();g.ellipse(wx+50,top+62,7,11,0,0,Math.PI*2);g.arc(wx+50,top+47,5,0,Math.PI*2);g.fill();}   // someone standing still
  }else{
   box(g,wx,top+30,72,50,'#6e6280',{lw:2});
   g.beginPath();for(let k=1;k<7;k++){g.moveTo(wx,top+30+k*7);g.lineTo(wx+72,top+30+k*7);}line(g,1,INK_FAINT);
  }
  // roof: a band of dark tiles with a lifted eave
  g.beginPath();g.moveTo(x-14,top+6);g.quadraticCurveTo(x+bw/2,top+12,x+bw+14,top+6);g.lineTo(x+bw+4,top-22);g.lineTo(x-4,top-22);g.closePath();
  g.fillStyle='#4b4569';g.fill();
  g.save();g.clip();g.strokeStyle='rgba(30,24,50,.45)';g.lineWidth=1.4;for(let tx=x-10;tx<x+bw+14;tx+=11){g.beginPath();g.moveTo(tx,top-22);g.lineTo(tx-2,top+12);g.stroke();}
  g.fillStyle='rgba(150,140,190,.5)';g.fillRect(x-14,top-22,bw+28,5);g.restore();
  g.beginPath();g.moveTo(x-14,top+6);g.quadraticCurveTo(x+bw/2,top+12,x+bw+14,top+6);g.lineTo(x+bw+4,top-22);g.lineTo(x-4,top-22);g.closePath();line(g,2);
  // beam between the floors
  box(g,x-4,mid,bw+8,10,'#4e3a42',{lw:2});
  // ground floor in wood
  box(g,x,mid+10,bw,FT-mid-10,wood,{lw:2});
  g.beginPath();for(let bx=x+12;bx<x+bw;bx+=13){g.moveTo(bx,mid+12);g.lineTo(bx,FT);}line(g,1,INK_FAINT);
  const kind=r();
  if(kind<.36){
   // lit lattice window (koshi)
   const lx=x+16+r()*(bw-120),lw=96;
   const glow=g.createRadialGradient(lx+lw/2,FT-60,6,lx+lw/2,FT-50,110);glow.addColorStop(0,'rgba(255,200,130,.4)');glow.addColorStop(1,'rgba(255,200,130,0)');g.fillStyle=glow;g.fillRect(lx-60,mid,lw+120,FT-mid);
   box(g,lx,mid+30,lw,FT-mid-50,'#f4c98c',{lw:2});
   g.beginPath();for(let k=lx+5;k<lx+lw;k+=6){g.moveTo(k,mid+30);g.lineTo(k,FT-20);}line(g,2,'#6a4436');
   box(g,lx-4,FT-22,lw+8,8,'#4e3a42',{lw:1.8});
  }else if(kind<.62){
   // a shutter, half down, with a faded sticker
   const sx=x+14,sw=bw-28;box(g,sx,mid+22,sw,FT-mid-22,'#9a93ac',{lw:2});
   g.beginPath();for(let y=mid+28;y<FT;y+=7){g.moveTo(sx,y);g.lineTo(sx+sw,y);}line(g,1,INK_SOFT);
   box(g,sx+sw*.6,mid+50,26,18,'#e8d6a8',{lw:1.4,r:2});
  }else{
   // a dark doorway with an indigo noren
   const dx=x+bw/2-36;box(g,dx,mid+20,72,FT-mid-20,'#241c2c',{lw:2});
   out.doors.push([x+bw/2,mid+20]);
   const [cloth,mark]=[['#45507f','ゆ'],['#7a4a6a','め'],['#5d7058','茶'],['#8a4a3e','そば'],['#45507f','']][Math.floor(r()*5)];
   for(let k=0;k<3;k++){
    const nx=dx+3+k*22.5;
    g.beginPath();g.moveTo(nx,mid+22);g.lineTo(nx+21,mid+22);g.lineTo(nx+21,mid+72);g.quadraticCurveTo(nx+10,mid+76,nx,mid+72);g.closePath();
    g.fillStyle=cloth;g.fill();line(g,1.6);
   }
   if(mark){
    g.beginPath();g.arc(dx+36,mid+46,12,0,Math.PI*2);g.fillStyle='#f3ead8';g.fill();
    g.fillStyle=cloth;g.font=`bold ${mark.length>1?11:15}px serif`;g.textAlign='center';g.textBaseline='middle';g.fillText(mark,dx+36,mid+47);
   }else{g.beginPath();g.moveTo(dx+6,mid+62);g.quadraticCurveTo(dx+36,mid+52,dx+66,mid+62);line(g,2,'rgba(243,234,216,.7)');}
   box(g,dx-6,mid+18,84,5,'#5a3f3a',{lw:1.4});
  }
  // some fronts carry a hanging signboard
  if(r()<.4){
   const sx=x+bw-34,txt=signs[Math.floor(r()*signs.length)];
   box(g,sx,mid-70,24,txt.length*17+14,'#8d6448',{lw:1.8,r:2});
   g.fillStyle='#f6e6c4';g.font='bold 14px serif';g.textAlign='center';g.textBaseline='middle';
   [...txt].forEach((ch,i)=>g.fillText(ch,sx+12,mid-56+i*17));
  }
  if(r()<.45)plant(g,x+14+r()*(bw-30),FT+2,r);
  x+=bw+6+Math.floor(r()*8);
 }
 // utility poles; wires sag between them with red lanterns strung on
 for(let px=380;px<w-200;px+=440){
  out.poles.push(px);
  box(g,px-7,24,14,FT-20,'#6a5254',{lw:2});
  g.fillStyle='rgba(0,0,0,.18)';g.fillRect(px+1,26,5,FT-24);
  box(g,px-36,54,72,7,'#5a4446',{lw:1.8});
  if(r()<.5)box(g,px+8,90,18,26,'#9a9aa8',{lw:1.6,r:3});
  box(g,px-9,170,18,40,'#f2e2b8',{lw:1.4});
  g.fillStyle='#4a3a40';g.font='bold 9px sans-serif';g.textAlign='center';g.save();g.translate(px,190);g.rotate(Math.PI/2);g.fillText('うらまち',0,3);g.restore();
 }
 for(let i=0;i+1<out.poles.length;i++){
  const a=out.poles[i],b=out.poles[i+1];
  g.beginPath();g.moveTo(a,57);g.quadraticCurveTo((a+b)/2,57+54,b,57);line(g,1.4,'rgba(61,40,51,.8)');
  g.beginPath();g.moveTo(a,60);g.quadraticCurveTo((a+b)/2,60+90,b,60);line(g,1.4,'rgba(61,40,51,.8)');
  for(let k=1;k<8;k++){const t=k/8,x=a+(b-a)*t,y=60+90*2*t*(1-t)+12;out.lanterns.push([x,y]);chochin(g,x,y,1,k%3===1?'#e8c46a':'#d9543f');}
 }
 // the street: worn stone paving, a kerb along the houses, puddles
 const floor=g.createLinearGradient(0,FT,0,H);floor.addColorStop(0,'#827495');floor.addColorStop(1,'#544866');
 g.fillStyle=floor;g.fillRect(0,FT,w,H-FT);
 box(g,-4,FT,w+8,9,'#a497b4',{lw:2});
 g.beginPath();for(let x=0;x<w;x+=52){g.moveTo(x,FT);g.lineTo(x,FT+9);}line(g,1.2,INK_SOFT);
 g.fillStyle='#3a3048';g.fillRect(0,FT+9,w,3);
 let y=FT+14;
 for(let row=0;y<H;row++){
  const hgt=14+row*3.2,slab=70+row*14;
  g.beginPath();g.moveTo(0,y);g.lineTo(w,y);line(g,1.2,INK_FAINT);
  g.beginPath();for(let x=(row%2)*slab/2;x<w;x+=slab){g.moveTo(x,y);g.lineTo(x-row*.6,y+hgt);}line(g,1.2,INK_FAINT);
  y+=hgt;
 }
 for(let i=0;i<18;i++){
  const px=r()*w,py=FT+40+r()*170,rw=30+r()*40;
  g.beginPath();g.ellipse(px,py,rw,rw*.2,0,0,Math.PI*2);g.fillStyle='rgba(190,176,222,.35)';g.fill();line(g,1,'rgba(61,40,51,.2)');
  g.fillStyle='rgba(255,170,120,.35)';g.beginPath();g.ellipse(px-rw*.3,py,rw*.3,rw*.06,0,0,Math.PI*2);g.fill();
 }
 // a few fallen petals and leaves
 for(let i=0;i<120;i++){const px=r()*w,py=FT+16+r()*(H-FT-20);g.fillStyle=r()<.5?'rgba(236,150,150,.55)':'rgba(220,170,90,.5)';g.beginPath();g.ellipse(px,py,3,1.6,r()*3,0,Math.PI*2);g.fill();}
 // a railway crossing whose lights stopped on red
 const rx=crossingX;
 for(const off of [-38,38]){g.beginPath();g.moveTo(rx+off,FT+10);g.lineTo(rx+off*1.7+50,H);line(g,5,'#5a4e62');g.beginPath();g.moveTo(rx+off,FT+10);g.lineTo(rx+off*1.7+50,H);line(g,2,'#b8b0c4');}
 for(let yy=FT+18,i=0;yy<H;yy+=22,i++){const t=(yy-FT)/(H-FT);box(g,rx-62+t*22,yy,124+t*60,6,'#6a5048',{lw:1.2});}
 for(const sx of [rx-122,rx+132]){
  box(g,sx-4,128,8,FT-124,'#f3efe6',{lw:1.8});
  g.save();g.beginPath();g.rect(sx-4,128,8,FT-124);g.clip();g.fillStyle='#2e2a30';for(let yy=150;yy<FT;yy+=24)g.fillRect(sx-4,yy,8,12);g.restore();
  box(g,sx-26,148,52,16,'#2e2a30',{lw:1.8,r:8});
  for(const d of [-13,13]){g.beginPath();g.arc(sx+d,156,6,0,Math.PI*2);g.fillStyle='#ff5a44';g.fill();line(g,1.4);}
  for(const rot of [Math.PI/4,-Math.PI/4]){g.save();g.translate(sx,124);g.rotate(rot);box(g,-24,-4,48,8,'#f2c84a',{lw:1.6});g.fillStyle='#2e2a30';for(let k=-20;k<24;k+=10)g.fillRect(k,-4,5,8);g.beginPath();g.rect(-24,-4,48,8);line(g,1.6);g.restore();}
 }
 // the torii you came through, the shrine at the end, its stone lanterns and the vending machines
 torii(g,130,FT+6,1);
 for(const vx of vend)vending(g,vx,FT+6);
 const sx=shrineX;
 box(g,sx-48,FT-84,96,84,'#8a6a5a',{lw:2});
 box(g,sx-22,FT-62,44,62,'#2a2030',{lw:2});
 g.beginPath();g.moveTo(sx-70,FT-78);g.quadraticCurveTo(sx,FT-70,sx+70,FT-78);g.lineTo(sx,FT-128);g.closePath();g.fillStyle='#4b4569';g.fill();line(g,2);
 box(g,sx-10,FT-104,20,14,'#e8d6a8',{lw:1.4});
 for(const d of [-1,1]){chochin(g,sx+d*36,FT-60,.8,'#f2e8d4');out.lanterns.push([sx+d*36,FT-60]);}
 torii(g,sx,FT+6,.9);
 for(const bx of stones)stoneLantern(g,bx,FT+8,1);
 grain(g,w,H,7,60000,.045);
 return c;
}

// ---------------------------------------------------------------- foreground silhouettes
const FORE_INK='#2a2034';
export function foreStone2d(ctx,x,H){
 ctx.save();ctx.filter='blur(1.5px)';ctx.fillStyle=FORE_INK;
 const b=H+20,s=1.9;
 ctx.beginPath();ctx.roundRect(x-26*s,b-22*s,52*s,22*s,4);ctx.rect(x-9*s,b-82*s,18*s,62*s);ctx.roundRect(x-24*s,b-96*s,48*s,14*s,4);ctx.rect(x-19*s,b-130*s,38*s,36*s);
 ctx.moveTo(x-40*s,b-128*s);ctx.quadraticCurveTo(x,b-140*s,x+40*s,b-128*s);ctx.lineTo(x+5*s,b-158*s);ctx.lineTo(x-5*s,b-158*s);ctx.closePath();ctx.fill();
 ctx.filter='none';ctx.fillStyle='rgba(255,196,130,.75)';ctx.fillRect(x-10*s,b-122*s,20*s,18*s);
 ctx.restore();
}
export function forePole2d(ctx,x,H){
 ctx.save();ctx.fillStyle=FORE_INK;ctx.filter='blur(1px)';
 ctx.fillRect(x-15,-10,30,H+20);ctx.fillRect(x-64,40,128,11);
 ctx.strokeStyle=FORE_INK;ctx.lineWidth=3;
 ctx.beginPath();ctx.moveTo(x-60,46);ctx.quadraticCurveTo(x-260,110,x-520,40);ctx.moveTo(x+60,46);ctx.quadraticCurveTo(x+260,110,x+520,40);ctx.stroke();
 ctx.restore();
}

// ---------------------------------------------------------------- breakables and pickups
export function prop2d(ctx,kind,broken){
 if(broken){
  // a few planks / scraps on the ground
  const col=kind==='crate'?'#c08f5c':kind==='bag'?'#9fb0cc':'#c45a46';
  for(const [x,y,w,rot] of [[-24,-6,26,.15],[2,-10,24,-.4],[-6,-3,18,.05]]){ctx.save();ctx.translate(x+w/2,y);ctx.rotate(rot);box(ctx,-w/2,-3,w,6,col,{lw:1.6,r:2});ctx.restore();}
  return;
 }
 if(kind==='crate'){
  box(ctx,-27,-48,54,48,'#c08f5c',{lw:2.2,r:2});
  ctx.fillStyle='rgba(90,50,30,.25)';ctx.fillRect(14,-48,13,48);
  ctx.beginPath();for(const y of [-32,-16]){ctx.moveTo(-27,y);ctx.lineTo(27,y);}line(ctx,1.4,'#7a5034');
  ctx.beginPath();ctx.moveTo(-27,-48);ctx.lineTo(27,0);line(ctx,3,'#8a5c3a');
  ctx.beginPath();ctx.rect(-27,-48,54,48);line(ctx,2.2);
  ctx.fillStyle='#5a3a2a';ctx.font='bold 10px serif';ctx.textAlign='center';ctx.fillText('みかん',-6,-36);
 }else if(kind==='bag'){
  for(const [bx,s] of [[-14,.9],[12,1]]){
   ctx.beginPath();ctx.moveTo(bx-4*s,-46*s);ctx.lineTo(bx+4*s,-46*s);ctx.lineTo(bx+3*s,-38*s);ctx.bezierCurveTo(bx+26*s,-34*s,bx+24*s,0,bx,0);ctx.bezierCurveTo(bx-24*s,0,bx-26*s,-34*s,bx-3*s,-38*s);ctx.closePath();
   ctx.fillStyle='#a9b8d2';ctx.fill();
   ctx.save();ctx.clip();ctx.fillStyle='rgba(60,60,110,.22)';ctx.fillRect(bx+6*s,-50,30,60);ctx.restore();
   line(ctx,2);
   ctx.beginPath();ctx.moveTo(bx-14*s,-10*s);ctx.quadraticCurveTo(bx-16*s,-24*s,bx-8*s,-32*s);line(ctx,2,'rgba(255,255,255,.55)');
   ctx.beginPath();ctx.moveTo(bx-6*s,-46*s);ctx.lineTo(bx-10*s,-54*s);ctx.moveTo(bx+6*s,-46*s);ctx.lineTo(bx+10*s,-54*s);line(ctx,2.4,'#a9b8d2');
   ctx.beginPath();ctx.moveTo(bx-6*s,-46*s);ctx.lineTo(bx-10*s,-54*s);ctx.moveTo(bx+6*s,-46*s);ctx.lineTo(bx+10*s,-54*s);line(ctx,1,INK);
  }
 }else{
  box(ctx,-28,-26,56,26,'#c45a46',{lw:2,r:2});
  ctx.beginPath();for(const x of [-14,0,14]){ctx.moveTo(x,-26);ctx.lineTo(x,0);}line(ctx,1.2,'rgba(61,40,51,.4)');
  for(const [bx,c] of [[-20,'#6a9a6a'],[-6,'#8a5a3a'],[8,'#6a9a6a'],[20,'#8a5a3a']]){
   ctx.beginPath();ctx.moveTo(bx-4,-26);ctx.lineTo(bx-4,-40);ctx.quadraticCurveTo(bx-4,-46,bx-1.5,-48);ctx.lineTo(bx-1.5,-56);ctx.lineTo(bx+1.5,-56);ctx.lineTo(bx+1.5,-48);ctx.quadraticCurveTo(bx+4,-46,bx+4,-40);ctx.lineTo(bx+4,-26);
   ctx.fillStyle=c;ctx.fill();line(ctx,1.6);
  }
  box(ctx,-28,-26,56,26,'rgba(196,90,70,.0)',{lw:2,r:2});
 }
}
export function pickup2d(ctx,kind){
 if(kind==='milk'){
  ctx.beginPath();ctx.moveTo(-8,0);ctx.lineTo(-8,-20);ctx.quadraticCurveTo(-8,-26,-5,-28);ctx.lineTo(-5,-34);ctx.lineTo(5,-34);ctx.lineTo(5,-28);ctx.quadraticCurveTo(8,-26,8,-20);ctx.lineTo(8,0);ctx.closePath();
  ctx.fillStyle='#fbf7ee';ctx.fill();line(ctx,1.8);
  box(ctx,-6,-38,12,5,'#e8d6a8',{lw:1.4,r:1});
  box(ctx,-7,-18,14,10,'#6a8acc',{lw:1.2});
  ctx.fillStyle='#fff';ctx.font='bold 7px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('牛乳',0,-13);
 }else{
  ctx.beginPath();ctx.arc(0,-10,9,0,Math.PI*2);ctx.fillStyle='#e8b54a';ctx.fill();line(ctx,1.8);
  ctx.beginPath();ctx.arc(0,-10,3,0,Math.PI*2);ctx.fillStyle='#5a4050';ctx.fill();line(ctx,1.2);
  ctx.fillStyle='rgba(255,255,255,.6)';ctx.beginPath();ctx.ellipse(-4,-14,2,3.5,.5,0,Math.PI*2);ctx.fill();
 }
}
