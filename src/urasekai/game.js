// 裏世界の路地: the overlay you step into from the town's Inari torii.
// Owns its own canvas, keys and loop; the town is paused underneath and resumes on exit.
import {createBattle,step,retry,ALLEY,CROSSING,trainState} from './combat.js';
import {paintBattle,preloadUrasekai,VIEW_W,VIEW_H} from './render.js';
import './urasekai.css';

const KEY_MAP={
 left:['ArrowLeft','KeyA'],right:['ArrowRight','KeyD'],up:['ArrowUp','KeyW'],down:['ArrowDown','KeyS'],
 attack:['KeyJ','KeyZ'],dodge:['KeyK','KeyX','ShiftLeft','ShiftRight'],special:['KeyL','KeyC']
};

// dot's recorded sounds (public/audio/urasekai/soft-anime); the synth lines stand in until they decode
const SAMPLES={sweep:'soft-anime/umbrella-sweep',return:'soft-anime/umbrella-return',open:'soft-anime/umbrella-open',
 shadow:'soft-anime/shadow-hit',lantern:'soft-anime/lantern-hit',wind:'soft-anime/ambient/night-lane-wind',
 flutter:'soft-anime/ambient/paper-tag-flutter',shopBell:'soft-anime/ambient/distant-shop-bell',
 alarm:'ghost-train/crossing-alarm',pass:'ghost-train/train-pass',horn:'ghost-train/distant-horn'};
function sfx(){
 let ac=null,master=null,ambience=null;
 const buffers={};
 const ctx=()=>{
  if(!ac){
   try{ac=new (window.AudioContext||window.webkitAudioContext)();}catch{return null;}
   master=ac.createGain();master.gain.value=1;master.connect(ac.destination);
   for(const [k,f] of Object.entries(SAMPLES))
    fetch(`./audio/urasekai/${f}.ogg`).then(r=>r.ok?r.arrayBuffer():Promise.reject()).then(d=>ac.decodeAudioData(d)).then(buf=>{buffers[k]=buf;if(k==='wind')startWind();}).catch(()=>{});
  }
  return ac;
 };
 function sample(name,{gain=.6,rate=1,delay=0}={}){
  const a=ctx(),buf=buffers[name];if(!a||!buf)return false;
  const src=a.createBufferSource(),g=a.createGain();src.buffer=buf;src.playbackRate.value=rate*(1+(Math.random()-.5)*.06);
  g.gain.value=gain;src.connect(g).connect(master);src.start(a.currentTime+delay);return true;
 }
 // the night wind under everything, with a paper tag fluttering now and then
 function startWind(){
  if(ambience||!buffers.wind)return;
  const src=ac.createBufferSource(),g=ac.createGain();src.buffer=buffers.wind;src.loop=true;
  g.gain.setValueAtTime(0,ac.currentTime);g.gain.linearRampToValueAtTime(.55,ac.currentTime+2);
  src.connect(g).connect(master);src.start();ambience={src,g,next:ac.currentTime+4};
 }
 function ambient(){
  const a=ctx();if(!a)return;startWind();
  if(ambience&&a.currentTime>=ambience.next){ambience.next=a.currentTime+6+Math.random()*9;sample('flutter',{gain:.35+Math.random()*.2});}
 }
 function tone(freq,ms,{type='square',gain=.08,slide=0}={}){
  const a=ctx();if(!a)return;
  const o=a.createOscillator(),g=a.createGain(),t=a.currentTime;
  o.type=type;o.frequency.setValueAtTime(freq,t);if(slide)o.frequency.exponentialRampToValueAtTime(Math.max(30,freq*slide),t+ms/1000);
  g.gain.setValueAtTime(gain,t);g.gain.exponentialRampToValueAtTime(.0001,t+ms/1000);
  o.connect(g).connect(master);o.start(t);o.stop(t+ms/1000+.02);
 }
 function noise(ms,{gain=.12,hp=900}={}){
  const a=ctx();if(!a)return;
  const n=Math.floor(a.sampleRate*ms/1000),buf=a.createBuffer(1,n,a.sampleRate),d=buf.getChannelData(0);
  for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n);
  const src=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();
  f.type='highpass';f.frequency.value=hp;g.gain.value=gain;src.buffer=buf;src.connect(f).connect(g).connect(master);src.start();
 }
 return {
  swing:(combo=0,move='combo')=>{
   const n=move==='counter'?'open':move==='dash'?'sweep':['sweep','return','open'][combo]??'sweep';
   if(!sample(n,{gain:.7}))noise(90,{gain:.07,hp:1800});
  },
  hit:(kind='kage')=>{
   // a soft cloth thud for the shadows, paper and frame for the lanterns, and a low body under both
   const n=kind.startsWith('chochin')?'lantern':'shadow';
   if(sample(n,{gain:.8,rate:kind==='ookage'||kind==='kitsune'?.85:kind==='kage_s'?1.12:1}))tone(120,90,{type:'triangle',gain:.09,slide:.5});
   else{tone(140,120,{type:'triangle',gain:.2,slide:.5});noise(60,{gain:.1,hp:500});}
  },
  shopBell:()=>sample('shopBell',{gain:.45}),
  ambient,
  hurt:()=>tone(320,260,{type:'sawtooth',gain:.07,slide:.4}),
  coin:()=>{tone(1320,70,{gain:.05});setTimeout(()=>tone(1760,110,{gain:.05}),70);},
  heal:()=>{tone(660,90,{type:'sine',gain:.08});setTimeout(()=>tone(990,160,{type:'sine',gain:.08}),90);},
  break:()=>noise(160,{gain:.14,hp:300}),
  shot:()=>tone(520,200,{type:'sine',gain:.05,slide:1.8}),
  clear:()=>[523,659,784].forEach((f,i)=>setTimeout(()=>tone(f,180,{type:'triangle',gain:.07}),i*110)),
  big:()=>{tone(90,220,{type:'triangle',gain:.28,slide:.5});noise(120,{gain:.16,hp:300});},
  perfect:()=>{tone(1568,300,{type:'sine',gain:.07});tone(2093,420,{type:'sine',gain:.05});noise(260,{gain:.05,hp:3000});},
  spin:()=>{noise(700,{gain:.09,hp:1200});tone(300,700,{type:'sine',gain:.05,slide:3});},
  // the crossing: dot's alarm is exactly the 1.7 s warning; the horn far off, then the roar
  alarm:(near=1)=>{if(sample('alarm',{gain:.75*near})){sample('horn',{gain:.5*near,delay:.25});return;}
   for(let i=0;i<4;i++)setTimeout(()=>{tone(1250,160,{type:'square',gain:.04*near});tone(1580,160,{type:'square',gain:.025*near});},i*425);},
  train:(near=1)=>{if(!sample('pass',{gain:.95*near})){noise(1000,{gain:.22*near,hp:120});tone(70,1000,{type:'sawtooth',gain:.07*near,slide:.6});}},
  bowl:()=>tone(110,160,{type:'triangle',gain:.22,slide:.6}),
  rage:()=>{tone(80,700,{type:'sawtooth',gain:.1,slide:1.6});noise(500,{gain:.08,hp:200});},
  wave:()=>tone(196,140,{type:'triangle',gain:.12}),
  close:()=>{try{ac?.close();}catch{}}
 };
}

export function mountUrasekai(stage,{onExit=()=>{},blessing=null,gear=null,night=false}={}){
 const doc=stage.ownerDocument,win=doc.defaultView;
 preloadUrasekai();
 const KEYS=Object.fromEntries(Object.entries(KEY_MAP).map(([k,v])=>[k,[...v]]));
 const root=doc.createElement('div');root.className='urasekai';root.setAttribute('role','application');
 root.setAttribute('aria-label','裏世界の路地。矢印キーかWASDで移動、JかZで傘を振る、KかXでよける、LかCで傘まわし。Escで町へ戻る。');
 const canvas=doc.createElement('canvas');canvas.className='urasekai__view';
 const live=doc.createElement('p');live.className='sr';live.setAttribute('role','status');
 const pad=doc.createElement('div');pad.className='urasekai__pad';
 pad.innerHTML=`<div class="urasekai__dpad">${['up','left','right','down'].map(d=>`<button type="button" data-u-dir="${d}" aria-label="${{up:'奥へ',left:'左へ',right:'右へ',down:'手前へ'}[d]}">${{up:'▲',left:'◀',right:'▶',down:'▼'}[d]}</button>`).join('')}</div>
 <div class="urasekai__buttons"><button type="button" data-u-act="special">まわす</button><button type="button" data-u-act="dodge">よける</button><button type="button" data-u-act="attack">はらう</button></div>`;
 const help=doc.createElement('p');help.className='urasekai__help';
 help.innerHTML='<kbd>←→↑↓</kbd> 移動 ／ <kbd>J</kbd> はらう（3回で連続技・走りながらで突き） ／ <kbd>K</kbd> よける（ぎりぎりで見切り） ／ <kbd>L</kbd> 傘まわし ／ <kbd>Esc</kbd> 町へ戻る';
 root.append(canvas,pad,help,live);stage.append(root);
 doc.body.dataset.urasekai='on';

 const dpr=Math.min(2,win.devicePixelRatio||1);
 canvas.width=VIEW_W*dpr;canvas.height=VIEW_H*dpr;
 const ctx=canvas.getContext('2d');ctx.scale(dpr,dpr);
 const sound=sfx();
 let battle=createBattle({seed:Date.now()%100000,blessing,gear,night});
 let banner={text:[night?'夜の路地は、影が濃い。':'',blessing?.label??(night?'':'鳥居をくぐると、夕暮れが止まっていた。')].filter(Boolean).join(' '),left:2600,total:2600};
 const held=new Set(),pressed=new Set();
 let last=0,raf=0,closed=false;

 // what the town hears on the way back: cleared, coins, and the rank and time of a cleared run
 const summary=()=>({night:battle.night,cleared:battle.phase==='won',yen:battle.yen,rank:battle.phase==='won'?battle.rank:null,time:battle.phase==='won'?battle.stats.time:null});
 const dirOf=code=>Object.entries(KEYS).find(([,codes])=>codes.includes(code))?.[0];
 function close(result){
  if(closed)return;closed=true;
  cancelAnimationFrame(raf);win.removeEventListener('keydown',down,true);win.removeEventListener('keyup',up,true);win.removeEventListener('blur',blur);
  root.remove();delete doc.body.dataset.urasekai;sound.close();
  onExit(result);
 }
 function down(e){
  e.stopPropagation();
  if(e.key==='Escape'){e.preventDefault();close(summary());return;}
  if(battle.phase==='won'&&(e.code==='KeyE'||e.key==='Enter'||e.key===' ')){e.preventDefault();close(summary());return;}
  if(battle.phase==='lost'&&e.code==='KeyR'){e.preventDefault();battle=retry(battle);banner={text:'もう一度、路地の奥へ。',left:1600,total:1600};return;}
  const k=dirOf(e.code);if(!k)return;
  e.preventDefault();
  if(!e.repeat&&!held.has(e.code))pressed.add(k);
  held.add(e.code);
 }
 function up(e){held.delete(e.code);}
 function blur(){held.clear();}
 win.addEventListener('keydown',down,true);win.addEventListener('keyup',up,true);win.addEventListener('blur',blur);

 // touch pad: held directions are stored as pseudo key codes
 for(const btn of pad.querySelectorAll('[data-u-dir]')){
  const code='Pad'+btn.dataset.uDir;KEYS[btn.dataset.uDir].push(code);
  btn.addEventListener('pointerdown',e=>{e.preventDefault();btn.setPointerCapture(e.pointerId);held.add(code);});
  for(const ev of ['pointerup','pointercancel','lostpointercapture'])btn.addEventListener(ev,()=>held.delete(code));
 }
 for(const btn of pad.querySelectorAll('[data-u-act]'))btn.addEventListener('pointerdown',e=>{
  e.preventDefault();
  if(battle.phase==='won'){close(summary());return;}
  if(battle.phase==='lost'){battle=retry(battle);return;}
  pressed.add(btn.dataset.uAct);
 });

 const isHeld=k=>KEYS[k].some(c=>held.has(c));
 // the crossing sounds fade with distance from it
 const nearCrossing=()=>Math.max(0,1-Math.abs(battle.hero.x-CROSSING.x)/1400);
 function frame(ms){
  if(closed)return;
  const dt=last?Math.min(.05,(ms-last)/1000):0;last=ms;
  const input={mx:(isHeld('right')?1:0)-(isHeld('left')?1:0),mz:(isHeld('down')?1:0)-(isHeld('up')?1:0),
   attack:pressed.has('attack'),dodge:pressed.has('dodge'),special:pressed.has('special')};
  pressed.clear();
  step(battle,dt,input);
  if(input.mx||input.mz||input.attack||input.dodge||input.special||sound.started)sound.started=true,sound.ambient();
  for(const ev of battle.events){
   if(ev.type==='swing')sound.swing(ev.combo,ev.move);
   else if(ev.type==='enemy-hit'){if(ev.source==='train'){}else if(ev.source==='bowl'){sound.bowl();sound.hit(ev.kind);}else sound.hit(ev.kind);}
   else if(ev.type==='counter-hit')sound.big();
   else if(ev.type==='perfect')sound.perfect();
   else if(ev.type==='spin')sound.spin();
   else if(ev.type==='train-warn')sound.alarm(nearCrossing());
   else if(ev.type==='train')sound.train(nearCrossing());
   else if(ev.type==='wave')sound.wave();
   else if(ev.type==='boss-rage'){sound.rage();banner={text:'化けぎつねが、本気になった。',left:1600,total:1600};}
   else if(ev.type==='charm')sound.heal();
   else if(ev.type==='hero-hurt')sound.hurt();
   else if(ev.type==='coin')sound.coin();
   else if(ev.type==='heal')sound.heal();
   else if(ev.type==='prop-break')sound.break();
   else if(ev.type==='shot')sound.shot();
   else if(ev.type==='section'){sound.shopBell();banner={text:ev.title,left:1800,total:1800};live.textContent=ev.title;}
   else if(ev.type==='section-clear')sound.clear();
   else if(ev.type==='won')live.textContent='白いきつねが元に戻った。Eで町へ戻る。';
   else if(ev.type==='lost')live.textContent='倒れてしまった。Rでもう一度、Escで町へ戻る。';
  }
  if(banner){banner.left-=dt*1000;if(banner.left<=0)banner=null;}
  ctx.clearRect(0,0,VIEW_W,VIEW_H);
  paintBattle(ctx,battle,ms,{banner});
  doc.body.dataset.urasekaiState=`${battle.phase}:${battle.section}:${Math.round(battle.hero.x)}:${battle.hero.hp}:${battle.enemies.length}:${battle.wave}`;
  raf=win.requestAnimationFrame(frame);
 }
 raf=win.requestAnimationFrame(frame);
 canvas.tabIndex=0;canvas.focus({preventScroll:true});
 return {close:()=>close(summary()),get battle(){return battle;},length:ALLEY.length};
}
