// 暮らしのしぐさ: things the hero can sit down and do in the town and the bathhouse — soak in a
// tub, wash on a stool, drink milk with a hand on the hip, eat a station bento, sip tea. No money,
// no effects: each is a motion and a line.
//
// Until dot draws them, every motion is a stand-in made of the existing pack frames (sit / stand)
// and small props painted here (the bottle, the bento, the cup, bubbles, water, steam). When dot's
// frames arrive they go in public/art/hero/life/<motion>/ with a manifest, and LIFE_ART lists them.
import {drawPack} from './hero-pack.js';

const TAU=Math.PI*2;
// kind: how it is drawn. hold: stays until you walk away or press the button again.
// outfit: the outfit it needs ('towel' only in the bath rooms); spot: map spot id (or water id).
export const LIFE=Object.freeze([
 {id:'soak-large',room:'bath',water:'large',kind:'soak',outfit:'towel',hold:true,label:'湯に浸かる',stop:'湯から上がる',
  lines:['肩まで沈むと、ふぅ、と声がもれた。','青い湯船に足をのばす。天井の湯気がゆっくり回っている。'],end:'ざぶり。湯から上がった。'},
 {id:'soak-cold',room:'bath',water:'small',kind:'soak',outfit:'towel',hold:true,cold:true,label:'水風呂に入る',stop:'水風呂から出る',
  lines:['ひゃっ。冷たさが、ぎゅっと体をしめつける。','十まで数えたら出よう。いち、に……'],end:'水風呂から出た。肌がじんじんする。'},
 {id:'soak-outdoor',room:'outdoor',water:'large',kind:'soak',outfit:'towel',hold:true,label:'岩の湯に浸かる',stop:'湯から上がる',
  lines:['外の風が顔だけ冷やしてくれる。ちょうどいい。','松の枝から、しずくがひとつ湯に落ちた。'],end:'岩の縁に手をついて、湯から上がった。'},
 {id:'wash',room:'bath',seat:true,kind:'wash',outfit:'towel',ms:5200,label:'体を洗う',
  lines:['石けんを泡立てて、腕から肩へ。','髪を泡だらけにして、桶のお湯をざばっと。']},
 {id:'sauna-rear',room:'sauna',spot:'rear-bench',kind:'sauna',outfit:'towel',hold:true,label:'段に座って汗をかく',stop:'サウナを出る',
  lines:['じわじわと汗がにじんでくる。砂時計の砂はまだ半分。','熱い空気を、ゆっくり吸って、吐く。'],end:'外の空気が、すうっと気持ちいい。'},
 {id:'sauna-side',room:'sauna',spot:'side-bench',kind:'sauna',outfit:'towel',hold:true,label:'腰掛けで汗をかく',stop:'サウナを出る',
  lines:['ストーブの石が、ちりちりと鳴っている。'],end:'外の空気が、すうっと気持ちいい。'},
 {id:'milk-lounge',room:'lounge',spot:'milk',kind:'milk',ms:3400,label:'牛乳を飲む',
  lines:['腰に手を当てて、ごく、ごく、ごく。ぷはっ。','冷たい牛乳が、湯上がりの体にしみわたる。']},
 {id:'milk-shop',room:'shop',spot:'milk',kind:'milk',ms:3400,label:'牛乳を飲む',
  lines:['瓶のふたをぽんと開けて、ひと息に。ぷはっ。']},
 {id:'tea-lounge',room:'lounge',spot:'bench',kind:'sip',cup:'tea',hold:true,label:'座布団でお茶を飲む',stop:'立ち上がる',
  lines:['湯のみを両手で包む。あったかい。','畳の匂いと、お茶の湯気。'],end:'湯のみを置いて、立ち上がった。'},
 {id:'fan-courtyard',room:'courtyard',spot:'bench',kind:'fan',hold:true,label:'腰掛けで涼む',stop:'立ち上がる',
  lines:['うちわでぱたぱた。風鈴が、ときどき鳴る。','湯上がりの頬に、庭の風が気持ちいい。'],end:'うちわを置いて、立ち上がった。'},
 {id:'bento-station',room:'station',spot:'window-bench',kind:'eat',food:'bento',hold:true,label:'窓辺で駅弁を食べる',stop:'ごちそうさま',
  lines:['ふたを開けると、ごはんの湯気。いただきます。','卵焼きから食べるか、最後にとっておくか。'],end:'ごちそうさまでした。'},
 {id:'onigiri-river',room:'river',spot:'bench',kind:'eat',food:'onigiri',hold:true,label:'ベンチでおにぎりを食べる',stop:'ごちそうさま',
  lines:['川の音を聞きながら、おにぎりをひと口。','中身は梅だった。すっぱい。'],end:'ごちそうさまでした。'},
 {id:'coffee-books',room:'mall-books',spot:'window-seat',kind:'sip',cup:'coffee',hold:true,label:'窓辺でコーヒーを飲む',stop:'立ち上がる',
  lines:['コーヒーの香り。窓の下を、駅前のバスがゆっくり曲がる。'],end:'カップを返して、立ち上がった。'}
]);
// motions dot has drawn so far (public/art/hero/life/<id>/manifest.json); empty until they arrive
export const LIFE_ART=new Set([]);

export const createLife=()=>({act:null});
const near=(a,b,r=1)=>a&&b&&Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])<=r;

// What the hero could do here: the action and whether the outfit allows it.
export function lifeAt(room,map,cell,{worn,seated}={}){
 if(!map||!cell)return null;
 for(const a of LIFE){
  if(a.room!==room)continue;
  let place=null;
  if(a.water)place=map.water?.find(w=>w.id===a.water&&near(w.near,cell));
  else if(a.seat)place=seated?{seat:seated}:null;
  else place=map.spots?.find(s=>s.id===a.spot&&near(s.at,cell));
  if(!place)continue;
  return {...a,place,ready:!a.outfit||a.outfit===worn};
 }
 return null;
}
export function startLife(state,a,ms){
 if(!a)return '';
 if(!a.ready)return a.outfit==='towel'?'脱衣所でタオルに着替えてから。':'';
 const n=(state.count?.[a.id]??-1)+1;state.count={...state.count,[a.id]:n};
 state.act={...a,start:ms};
 return a.lines[n%a.lines.length];
}
// Ends a held action (or one that ran its time). Returns the closing line, if any.
export function stopLife(state){
 const a=state.act;state.act=null;
 return a?.end??'';
}
export function tickLife(state,ms){
 const a=state.act;
 if(a&&!a.hold&&ms-a.start>=a.ms){state.act=null;return true;}
 return false;
}
export const lifeActive=state=>!!state.act;
export const lifeLabel=(state,a)=>state.act&&state.act.id===a?.id&&state.act.hold?state.act.stop:a?.label??'';
// Where the hero stands while doing it: in the water for a soak, else where they are.
export function lifeFoot(state,W,H){
 const a=state.act;if(!a||a.kind!=='soak')return null;
 const w=a.place;return [w.center[0]*W,w.center[1]*H+8];
}

// ---------- drawing (stand-ins) ----------
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
function sitKey(worn,face='front'){return `${worn==='towel'?'towel':worn==='casual'?'casual':'work'}/sit/${face}`;}

// Draws the hero doing it. Returns false when the normal drawing should be used (wash: the
// stool already sits the hero; the overlay adds the bubbles).
export function paintLifeHero(g,state,ms,{x,y,size,night,worn,face}){
 const a=state.act;if(!a)return false;
 const t=ms-a.start,k=size/220;
 switch(a.kind){
  case 'soak':return paintSoak(g,a,t,{x,y,size,night,k});
  case 'sauna':case 'sip':case 'fan':case 'eat':{
   const smile=a.kind==='fan'||(a.kind==='eat'&&Math.floor(t/2600)%3===2);
   drawPack(g,sitKey(worn,smile?'front-smile':'front'),{x,y:y+6*k,size,night});
   if(a.kind==='sauna')paintSweat(g,t,{x,y,k});
   if(a.kind==='sip')paintCup(g,a,t,{x,y,k});
   if(a.kind==='fan')paintFan(g,t,{x,y,k});
   if(a.kind==='eat')paintFood(g,a,t,{x,y,k});
   return true;
  }
  case 'milk':return paintMilk(g,a,t,{x,y,size,night,worn,face,k});
 }
 return false;
}
export function paintLifeOverlay(g,state,ms,{x,y,size}){
 const a=state.act;if(!a||a.kind!=='wash')return;
 const t=ms-a.start,k=size/220,p=t/a.ms;
 // a cloud of soap on the head and shoulders, then the bucket of hot water
 g.save();
 const n=p<.72?Math.min(14,Math.floor(t/120)+3):Math.max(0,Math.floor((1-(p-.72)/.18)*14));
 for(let i=0;i<n;i++){
  const ang=i*2.39,r=(18+(i%4)*7)*k,bx=x+Math.cos(ang)*r*1.1+Math.sin(t/300+i)*2*k,by=y-112*k+Math.sin(ang)*r*.8-(i%3)*10*k;
  g.fillStyle='rgba(255,255,255,.88)';g.strokeStyle='rgba(150,190,220,.7)';g.lineWidth=1.2;
  g.beginPath();g.arc(bx,by,(5+(i%3)*2.5)*k,0,TAU);g.fill();g.stroke();
 }
 if(p>.7&&p<.92){
  const q=(p-.7)/.22;
  g.fillStyle='rgba(185,225,245,.55)';
  for(let i=0;i<16;i++){const dx=(i-8)*5*k,dy=q*110*k+(i%3)*8*k;g.beginPath();g.ellipse(x+dx,y-150*k+dy,2.2*k,6*k,0,0,TAU);g.fill();}
  // the bucket overhead
  g.fillStyle='#c8955a';g.strokeStyle='#7a5230';g.lineWidth=1.5;
  g.save();g.translate(x,y-160*k);g.rotate(Math.PI*.8*ease(q*2));g.beginPath();g.rect(-16*k,-12*k,32*k,22*k);g.fill();g.stroke();g.restore();
 }
 g.restore();
}

function paintSoak(g,a,t,{x,y,size,night,k}){
 // the seated frame sunk to the chest, cut at the water line
 const sink=ease(t/600),line=y-96*k;
 g.save();g.beginPath();g.rect(x-200*k,line-400*k,400*k,400*k);g.clip();
 const relaxed=Math.floor(t/3200)%3===1;
 drawPack(g,`towel/sit/${relaxed?'front-smile':'front'}`,{x,y:y+(1-sink)*-40*k-22*k+Math.sin(t/900)*1.5*k,size,night});
 g.restore();
 // the surface round the shoulders: a soft band and rings
 g.save();
 const tint=a.cold?'170,215,235':'255,244,214';
 g.fillStyle=`rgba(${a.cold?'120,180,210':'120,190,200'},.35)`;g.beginPath();g.ellipse(x,line+2*k,44*k,8*k,0,0,TAU);g.fill();
 for(let i=0;i<2;i++){const q=((t/1600)+i/2)%1;g.strokeStyle=`rgba(${tint},${(1-q)*.7})`;g.lineWidth=1.4;g.beginPath();g.ellipse(x,line+2*k,(26+q*40)*k,(5+q*7)*k,0,0,TAU);g.stroke();}
 if(!a.cold)for(let i=0;i<3;i++){
  const q=((t/2400)+i/3)%1,sx=x+(i-1)*18*k+Math.sin(q*6+i)*6*k,sy=line-20*k-q*70*k;
  const glow=g.createRadialGradient(sx,sy,1,sx,sy,18*k);glow.addColorStop(0,`rgba(250,245,230,${Math.sin(q*Math.PI)*.35})`);glow.addColorStop(1,'rgba(250,245,230,0)');
  g.fillStyle=glow;g.fillRect(sx-18*k,sy-18*k,36*k,36*k);
 }else if(t<1400){ // a shiver
  g.strokeStyle='rgba(120,170,220,.8)';g.lineWidth=1.6;
  for(const d of [-1,1]){g.beginPath();for(let i=0;i<3;i++){const yy=line-60*k-i*10*k;g.moveTo(x+d*34*k,yy);g.lineTo(x+d*40*k,yy-4*k);g.lineTo(x+d*34*k,yy-8*k);}g.stroke();}
 }
 g.restore();
 return true;
}
function paintSweat(g,t,{x,y,k}){
 g.save();g.fillStyle='rgba(190,225,250,.85)';g.strokeStyle='rgba(90,140,190,.6)';g.lineWidth=1;
 for(let i=0;i<3;i++){
  const q=((t/1500)+i/3)%1,sx=x+(i-1)*20*k+(i===1?12*k:0),sy=y-118*k+q*34*k;
  g.globalAlpha=Math.sin(q*Math.PI);g.beginPath();g.moveTo(sx,sy-6*k);g.quadraticCurveTo(sx+4*k,sy,sx,sy+3*k);g.quadraticCurveTo(sx-4*k,sy,sx,sy-6*k);g.fill();g.stroke();
 }
 g.restore();
}
// the cup comes up to the mouth every few seconds
function paintCup(g,a,t,{x,y,k}){
 const c=(t%4200)/4200,up=c<.18?ease(c/.18):c<.5?1:c<.65?1-ease((c-.5)/.15):0;
 const cx=x+4*k,cy=y-48*k-up*40*k;
 g.save();
 if(a.cup==='tea'){g.fillStyle='#8aa79a';g.strokeStyle='#3e5248';}else{g.fillStyle='#f3eee6';g.strokeStyle='#6a5a4a';}
 g.lineWidth=1.5;g.beginPath();g.moveTo(cx-8*k,cy-9*k);g.lineTo(cx+8*k,cy-9*k);g.lineTo(cx+6*k,cy+5*k);g.lineTo(cx-6*k,cy+5*k);g.closePath();g.fill();g.stroke();
 if(a.cup==='coffee'){g.beginPath();g.arc(cx+10*k,cy-2*k,4*k,-1.2,1.2);g.stroke();}
 if(up<.5)for(let i=0;i<2;i++){const q=((t/1400)+i/2)%1;g.strokeStyle=`rgba(255,250,240,${Math.sin(q*Math.PI)*.7})`;g.beginPath();g.moveTo(cx+(i?3:-3)*k,cy-11*k-q*18*k);g.quadraticCurveTo(cx+(i?7:-7)*k,cy-15*k-q*18*k,cx+(i?3:-3)*k,cy-20*k-q*18*k);g.stroke();}
 g.restore();
}
function paintFan(g,t,{x,y,k}){
 const sw=Math.sin(t/160)*.5;
 g.save();g.translate(x+20*k,y-78*k);g.rotate(-.4+sw);
 g.strokeStyle='#6a4a2a';g.lineWidth=2.5*k;g.beginPath();g.moveTo(0,0);g.lineTo(0,22*k);g.stroke();
 g.fillStyle='#f2e6c8';g.strokeStyle='#8a6a4a';g.lineWidth=1.4;g.beginPath();g.ellipse(0,-12*k,15*k,14*k,0,0,TAU);g.fill();g.stroke();
 g.fillStyle='#4a6aa8';g.beginPath();g.arc(4*k,-14*k,5*k,0,TAU);g.fill();   // a goldfish-blue dot
 g.restore();
}
function paintFood(g,a,t,{x,y,k}){
 const c=(t%3000)/3000,up=c<.25?ease(c/.25):c<.45?1:c<.6?1-ease((c-.45)/.15):0;
 g.save();
 if(a.food==='bento'){
  // the box on the lap, chopsticks going up and down
  g.fillStyle='#b8442e';g.strokeStyle='#5a2418';g.lineWidth=1.5;g.beginPath();g.rect(x-18*k,y-46*k,36*k,14*k);g.fill();g.stroke();
  g.fillStyle='#fbf6ea';g.fillRect(x-15*k,y-46*k,16*k,6*k);g.fillStyle='#f2c94c';g.fillRect(x+3*k,y-46*k,8*k,5*k);g.fillStyle='#6aa84f';g.fillRect(x+11*k,y-46*k,5*k,5*k);
  g.strokeStyle='#7a5a3a';g.lineWidth=2*k;const hy=y-50*k-up*38*k;g.beginPath();g.moveTo(x+8*k,hy);g.lineTo(x+24*k,hy-14*k);g.moveTo(x+11*k,hy+2*k);g.lineTo(x+27*k,hy-11*k);g.stroke();
 }else{
  const ox=x+6*k,oy=y-50*k-up*40*k,bite=Math.floor(t/3000);
  g.fillStyle='#fbf8f0';g.strokeStyle='#7a6a5a';g.lineWidth=1.4;g.beginPath();g.moveTo(ox,oy-12*k);g.lineTo(ox+11*k,oy+7*k);g.lineTo(ox-11*k,oy+7*k);g.closePath();g.fill();g.stroke();
  g.fillStyle='#2e3a2e';g.fillRect(ox-6*k,oy+1*k,12*k,6*k);
  if(bite%3>0){g.fillStyle='rgba(0,0,0,0)';g.globalCompositeOperation='destination-out';g.beginPath();g.arc(ox+5*k,oy-8*k,4*k,0,TAU);g.fill();}
 }
 g.restore();
}
// standing, hand on the hip, the bottle tipped up, then ぷはっ
function paintMilk(g,a,t,{x,y,size,night,worn,face,k}){
 const side=face==='left'?'left':'right',dir=side==='left'?-1:1,p=t/a.ms;
 const tip=p<.12?ease(p/.12):p<.78?1:1-ease((p-.78)/.12);
 const key=`${worn==='casual'?'casual':'work'}/stand/${side}`;
 drawPack(g,key,{x,y,size,night,pose:{lean:-dir*.14*tip,sway:-dir*3*tip,lift:0,breathe:0}});
 // the bottle at the mouth
 const bx=x+dir*(16+4*tip)*k,by=y-112*k-tip*6*k;
 g.save();g.translate(bx,by);g.rotate(dir*(-.3-1.1*tip));
 g.fillStyle='rgba(250,250,246,.95)';g.strokeStyle='#8a9aa8';g.lineWidth=1.4;
 g.beginPath();g.moveTo(-5*k,-16*k);g.lineTo(5*k,-16*k);g.lineTo(6*k,-10*k);g.lineTo(7*k,12*k);g.lineTo(-7*k,12*k);g.lineTo(-6*k,-10*k);g.closePath();g.fill();g.stroke();
 g.fillStyle='#4a7ac4';g.fillRect(-6*k,-2*k,12*k,6*k);
 g.restore();
 if(p>.82&&p<.98){ // ぷはっ
  g.save();g.fillStyle='rgba(255,255,255,.9)';g.strokeStyle='#6a5a4a';g.lineWidth=1.2;g.font=`bold ${Math.round(15*k)}px sans-serif`;g.textAlign='center';
  g.strokeText('ぷはっ',x+dir*42*k,y-160*k);g.fillText('ぷはっ',x+dir*42*k,y-160*k);g.restore();
 }
 return true;
}
