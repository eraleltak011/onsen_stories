// 暮らしのしぐさ: things the hero can sit down and do in the town and the bathhouse — soak in a
// tub, wash on a stool, drink milk with a hand on the hip, eat a station bento, sip tea. No money,
// no effects: each is a motion and a line.
//
// The motions are dot's frames (public/art/hero/life/<motion>/, see docs/hero-life-assets.md),
// played as a plan of steps. Where the outfit has no frames (tea in casual clothes, say) or a
// frame is still loading, the older stand-in is drawn: a pack sit/stand frame and small props
// painted here.
import {drawPack,preloadKeys} from './hero-pack.js';
import {lifeArt} from './life-art-manifest.js';
import {createSamples} from './sample-sound.js';
import {OUTFITS,outfitFrame} from './outfit-pack.js';

const TAU=Math.PI*2;
// kind: how it is drawn. hold: stays until you walk away or press the button again.
// outfit: the outfit it needs ('towel' only in the bath rooms); spot: map spot id (or water id).
// art: dot's motion, by outfit worn; plan: how it plays (see PLANS); sit: plate px from the spot's
// cell to the feet, set by eye so the hero lands on the bench, chair, scale or futon.
export const LIFE=Object.freeze([
 {id:'soak-large',room:'bath',water:'large',kind:'soak',outfit:'towel',hold:true,label:'湯に浸かる',stop:'湯から上がる',plan:'soak',
  lines:['肩まで沈むと、ふぅ、と声がもれた。','青い湯船に足をのばす。天井の湯気がゆっくり回っている。'],end:'ざぶり。湯から上がった。'},
 {id:'soak-cold',room:'bath',water:'small',kind:'soak',outfit:'towel',hold:true,cold:true,label:'水風呂に入る',stop:'水風呂から出る',plan:'cold',
  lines:['ひゃっ。冷たさが、ぎゅっと体をしめつける。','十まで数えたら出よう。いち、に……'],end:'水風呂から出た。肌がじんじんする。'},
 {id:'soak-outdoor',room:'outdoor',water:'large',kind:'soak',outfit:'towel',hold:true,label:'岩の湯に浸かる',stop:'湯から上がる',plan:'soak',
  lines:['外の風が顔だけ冷やしてくれる。ちょうどいい。','松の枝から、しずくがひとつ湯に落ちた。'],end:'岩の縁に手をついて、湯から上がった。'},
 {id:'wash',room:'bath',seat:true,kind:'wash',outfit:'towel',ms:5200,label:'体を洗う',plan:'wash',
  lines:['石けんを泡立てて、腕から肩へ。','髪を泡だらけにして、桶のお湯をざばっと。']},
 {id:'sauna-rear',sit:[0,-40],room:'sauna',spot:'rear-bench',kind:'sauna',outfit:'towel',hold:true,label:'段に座って汗をかく',stop:'サウナを出る',plan:'sauna',
  lines:['じわじわと汗がにじんでくる。砂時計の砂はまだ半分。','熱い空気を、ゆっくり吸って、吐く。'],end:'外の空気が、すうっと気持ちいい。'},
 {id:'sauna-side',sit:[84,-30],room:'sauna',spot:'side-bench',kind:'sauna',outfit:'towel',hold:true,label:'腰掛けで汗をかく',stop:'サウナを出る',plan:'sauna',
  lines:['ストーブの石が、ちりちりと鳴っている。'],end:'外の空気が、すうっと気持ちいい。'},
 {id:'milk-lounge',room:'lounge',spot:'milk',kind:'milk',ms:3400,label:'牛乳を飲む',plan:'once',art:{work:'milk-stand-work',casual:'milk-stand-casual'}, // at the fridge: dot's standing drink
  lines:['腰に手を当てて、ごく、ごく、ごく。ぷはっ。','冷たい牛乳が、湯上がりの体にしみわたる。']},
 {id:'milk-shop',room:'shop',spot:'milk',kind:'milk',ms:3400,label:'牛乳を飲む',plan:'once',art:{work:'milk-stand-work',casual:'milk-stand-casual'}, // at the fridge: dot's standing drink
  lines:['瓶のふたをぽんと開けて、ひと息に。ぷはっ。']},
 {id:'tea-lounge',sit:[-60,-24],room:'lounge',spot:'bench',kind:'sip',cup:'tea',hold:true,label:'座布団でお茶を飲む',stop:'立ち上がる',plan:'sip',art:{work:'tea-work',casual:'tea-casual'},
  lines:['湯のみを両手で包む。あったかい。','畳の匂いと、お茶の湯気。'],end:'湯のみを置いて、立ち上がった。'},
 {id:'fan-courtyard',sit:[36,-30],room:'courtyard',spot:'bench',kind:'fan',hold:true,label:'腰掛けで涼む',stop:'立ち上がる',plan:'fan',art:{work:'fan-uchiwa'},
  lines:['うちわでぱたぱた。風鈴が、ときどき鳴る。','湯上がりの頬に、庭の風が気持ちいい。'],end:'うちわを置いて、立ち上がった。'},
 {id:'bento-station',sit:[150,-18],room:'station',spot:'window-bench',kind:'eat',food:'bento',hold:true,label:'窓辺で駅弁を食べる',stop:'ごちそうさま',plan:'bento',art:{casual:'bento'},
  lines:['ふたを開けると、ごはんの湯気。いただきます。','卵焼きから食べるか、最後にとっておくか。'],end:'ごちそうさまでした。'},
 {id:'onigiri-river',sit:[0,-16],room:'river',spot:'bench',kind:'eat',food:'onigiri',hold:true,label:'ベンチでおにぎりを食べる',stop:'ごちそうさま',plan:'sip',art:{casual:'onigiri'},
  lines:['川の音を聞きながら、おにぎりをひと口。','中身は梅だった。すっぱい。'],end:'ごちそうさまでした。'},
 {id:'coffee-books',sit:[40,-56],room:'mall-books',spot:'window-seat',kind:'sip',cup:'coffee',hold:true,label:'窓辺でコーヒーを飲む',stop:'立ち上がる',plan:'sip',art:{casual:'coffee-casual',work:'coffee-work'},
  lines:['コーヒーの香り。窓の下を、駅前のバスがゆっくり曲がる。'],end:'カップを返して、立ち上がった。'},
 {id:'weigh',sit:[104,-10],room:'changing',spot:'scale',kind:'weigh',outfit:'towel',ms:2600,label:'体重計に乗る',plan:'once',art:{towel:'weigh'},
  lines:['針がゆれて、ぴたり。湯上がりは、ちょっと軽い気がする。','そっと乗る。……見なかったことにしよう。']},
 {id:'hairdryer',sit:[86,-12],room:'changing',spot:'vanity',kind:'dry',outfit:'towel',hold:true,label:'ドライヤーで髪を乾かす',stop:'ドライヤーを止める',plan:'loop',art:{towel:'hairdryer-right'},
  lines:['ぶおお。鏡の中で、髪がふわふわ踊る。','温かい風が首すじにあたって、気持ちいい。'],end:'髪がさらさらになった。'},
 {id:'zabuton',room:'home',spot:'zabuton',kind:'rest',hold:true,label:'座布団に座る',stop:'立ち上がる',plan:'loop',sit:[0,-16],
  lines:['日だまりの座布団に、ちょこんと座る。','畳の目を、指でなぞってみる。'],end:'よいしょ、と立ち上がった。'},
 {id:'pray-shrine',room:'town',spot:'shrine',kind:'pose',plan:'once',art:{casual:'pray'},claps:true,label:'お参りする',
  lines:['ぱん、ぱん。小さなお稲荷さんに手を合わせた。','今日も一日、いい湯でありますように。']},
 {id:'pray-jizo',room:'town',spot:'jizo',kind:'pose',plan:'once',art:{casual:'pray'},label:'手を合わせる',
  lines:['お地蔵さんの赤い前掛けに、そっと手を合わせる。']},
 {id:'look-board',room:'town',spot:'notice-board',kind:'pose',hold:true,plan:'loop',art:{casual:'look-up'},label:'掲示板を読む',stop:'読み終える',
  lines:['盆踊りのお知らせ。日付は、まだちょっと先。','迷い猫の貼り紙。茶トラで、しっぽが短い。'],end:'掲示板から目を離した。'},
 {id:'look-departures',room:'station',spot:'departures',kind:'pose',hold:true,plan:'loop',art:{casual:'look-up'},label:'発車案内を見上げる',stop:'見るのをやめる',
  lines:['次の上りは十五分後。','行き先の駅名を、口の中で読んでみる。'],end:''},
 {id:'peek-canal',room:'town',spot:'canal',kind:'pose',hold:true,plan:'peek',art:{casual:'crouch-peek'},label:'用水路をのぞく',stop:'立ち上がる',
  lines:['水の中で、小さな魚がきらっと光った。','流れが速い。笹舟を流したら、どこまで行くだろう。'],end:''},
 {id:'peek-fields',room:'town',spot:'fields',kind:'pose',hold:true,plan:'peek',art:{casual:'crouch-peek'},label:'田んぼをのぞく',stop:'立ち上がる',
  lines:['おたまじゃくしが、いっせいに逃げた。','稲の根もとを、アメンボがすいすい。'],end:''},
 {id:'peek-flowers',room:'town',spot:'flowerbed',kind:'pose',hold:true,plan:'peek',art:{casual:'crouch-peek'},label:'あじさいをのぞく',stop:'立ち上がる',
  lines:['葉っぱの裏に、かたつむりが一匹。'],end:''},
 {id:'gaze-home',room:'home',spot:'window',kind:'pose',hold:true,plan:'loop',art:{casual:'window-gaze'},label:'窓の外を眺める',stop:'窓から離れる',
  lines:['田んぼの上を、風が波みたいに渡っていく。','遠くで、バスがのんびり走っている。'],end:''},
 {id:'gaze-bus',room:'bus',spot:'window',kind:'pose',hold:true,plan:'loop',art:{casual:'window-gaze'},label:'窓の外を眺める',stop:'窓から離れる',
  lines:['田んぼと電柱が、ゆっくり後ろへ流れていく。'],end:''},
 {id:'stretch-river',room:'river',spot:'river-edge',kind:'pose',plan:'once',art:{casual:'stretch'},label:'うーんと伸びをする',
  lines:['川風を吸いこんで、うーんと伸び。']},
 {id:'stretch-atrium',room:'mall-style',spot:'atrium',kind:'pose',plan:'once',art:{casual:'stretch'},label:'うーんと伸びをする',
  lines:['吹き抜けを見上げて、うーんと伸び。']},
 {id:'ramune',room:'town',need:'ramune',kind:'pose',plan:'once',art:{casual:'ramune'},label:'ラムネを飲む',
  lines:['ビー玉をぽんと落として、ごくごく。しゅわっ。']},
 {id:'phone-park',room:'town',spot:'park-payphone',kind:'phone',hold:true,plan:'phone',art:{casual:'phone'},label:'電話をかける',stop:'受話器を置く',
  lines:['十円玉を入れて、家の番号を回す。……留守みたい。','「もしもし、こね土の湯です」なんて、言ってみたりして。'],end:'がちゃん。受話器を置いた。'},
 {id:'phone-office',room:'office',spot:'phone',kind:'phone',hold:true,plan:'phone',art:{casual:'phone'},label:'電話をかける',stop:'受話器を置く',
  lines:['朱色のダイヤルを、じーこ、じーこと回す。'],end:'がちゃん。受話器を置いた。'},
 {id:'post',room:'town',spot:'postbox',kind:'pose',plan:'once',art:{casual:'post-letter'},label:'手紙を出す',
  lines:['書いておいた絵はがきを、ことん、とポストへ。']},
 {id:'read-new',room:'mall-books',spot:'book',kind:'pose',hold:true,plan:'loop',art:{casual:'read-book'},label:'立ち読みする',stop:'本を閉じる',
  lines:['新刊の帯に、温泉町の写真。思わず読みふける。','あと一ページだけ……。'],end:'本をそっと台に戻した。'},
 {id:'read-shelves',room:'mall-books',spot:'shelves',kind:'pose',hold:true,plan:'loop',art:{casual:'read-book'},label:'本を開く',stop:'本を閉じる',
  lines:['壁の本棚から、古い旅の本を一冊。'],end:'本を棚に戻した。'},
 {id:'read-records',room:'reuse',spot:'records',kind:'pose',hold:true,plan:'loop',art:{casual:'read-book'},label:'レコードをめくる',stop:'箱に戻す',
  lines:['古いレコードを、一枚ずつめくっていく。','ジャケットの絵が、なんだかなつかしい。'],end:'レコードを箱に戻した。'},
 {id:'capsule',sit:[40,6],face:'left',room:'town',spot:'capsule-machine',kind:'pose',plan:'once',art:{casual:'capsule-toy'},label:'カプセルを回す',
  lines:['がちゃ、がちゃ、ぽん。中身は小さな桶のキーホルダー！','がちゃがちゃ。出てきたのは、黄色いアヒル。']},
 {id:'sandbox',room:'town',spot:'sandbox',kind:'pose',hold:true,plan:'loop',art:{casual:'sandbox'},label:'砂山を作る',stop:'手をはらう',
  lines:['しめった砂を、ぺたぺた固める。','トンネルを掘ろうとしたら、山がくずれた。'],end:'手の砂をはらって、立ち上がった。'},
 {id:'twirl',room:'mall-style',spot:'mirror',kind:'pose',plan:'once',art:{casual:'mirror-twirl'},label:'姿見の前でくるっと回る',
  lines:['くるっ。……うん、悪くない。']},
 {id:'diary',room:'home',spot:'desk',kind:'write',hold:true,plan:'loop',art:{casual:'desk-write'},label:'日記を書く',stop:'ノートを閉じる',
  lines:['今日のお湯のことを、日記に書く。','字が少しななめ。眠いのかも。'],end:'ノートを閉じて、鉛筆を置いた。'},
 {id:'futon',sit:[-46,6],room:'home',spot:'bed',kind:'futon',hold:true,label:'布団で横になる',stop:'起き上がる',plan:'futon',art:{casual:'futon-diagonal',work:'futon-diagonal'},plate:[237,544],scale:1.04,
  lines:['布団にもぐりこむ。お日さまの匂いがする。','天井の木目を数えているうちに、まぶたが重くなる。'],end:'うーんと伸びをして、起き上がった。'}
]);
const TOWEL_ART={soak:1,cold:1,wash:1,sauna:1};

// A plan is a list of steps. step: m motion, f [first,last] frames (1-based, default all),
// n times through (Infinity: until stopped), rest ms holding the first frame after each pass,
// alt a motion played once after every `after` passes (a sigh in the tub, a wipe in the sauna).
const PLANS={
 soak:[{m:'bath-enter'},{m:'bath-soak',n:Infinity,alt:'bath-sigh',after:4}],
 cold:[{m:'bath-enter'},{m:'cold-bath-flinch'},{m:'bath-soak',n:Infinity}],
 wash:[{m:'wash-scrub',n:3},{m:'wash-lather',n:3},{m:'wash-rinse'}],
 sauna:[{m:'sauna-wipe',n:2},{m:'sauna-rest',n:Infinity,alt:'sauna-wipe',after:4}],
 once:[{m:'*'}],
 loop:[{m:'*',n:Infinity}],
 sip:[{m:'*',n:Infinity,rest:1900}],
 fan:[{m:'*',n:Infinity,rest:650}],
 bento:[{m:'*',f:[1,2]},{m:'*',f:[3,6],n:Infinity,rest:1300}],
 futon:[{m:'*',f:[1,2]},{m:'*',f:[3,4],n:Infinity}],
 peek:[{m:'*',f:[1,1]},{m:'*',f:[2,3],n:Infinity}],
 phone:[{m:'*',f:[1,1]},{m:'*',f:[2,3],n:Infinity}]
};
const EXIT=[{m:'bath-exit'}];
// sounds on entering a frame: motion:frame -> sound (first: only on the step's first pass)
const CUES={'bath-enter:1':'bath-enter','bath-exit:1':'bath-exit','wash-rinse:3':'bucket-pour',
 'milk-work:2':'milk-cap-pop','milk-casual:2':'milk-cap-pop','milk-work:8':'milk-bottle-set','milk-casual:8':'milk-bottle-set',
 'milk-stand-work:2':'milk-cap-pop','milk-stand-casual:2':'milk-cap-pop','milk-stand-work:8':'milk-bottle-set','milk-stand-casual:8':'milk-bottle-set',
 'bento:2':'bento-lid','bento:3':'bento-chopsticks','fan-uchiwa:1':'uchiwa-flap','sauna-wipe:1':'sauna-stove-hiss',
 'capsule-toy:1':'capsule-handle','capsule-toy:3':'capsule-pop','phone:1':'phone-lift','post-letter:3':'post-letter-drop',
 'pray:2':'pray-claps','ramune:2':'ramune-marble','read-book:2':'page-turn','sandbox:2':'sand-scoop'};
// sounds that loop while a motion plays
const LOOPS={'wash-lather':'soap-suds-loop','desk-write':'pencil-write-loop'};
// motions with no stand-in: offered only in the outfit dot drew them in
const STANDIN=new Set(['soak','wash','sauna','milk','sip','fan','eat','rest']);

const range=st=>st.f??[1,lifeArt[st.m].ms.length];
function passLen(st){const ms=lifeArt[st.m].ms,[a,b]=range(st);let c=st.rest??0;for(let i=a;i<=b;i++)c+=ms[i-1];return c;}
const altLen=st=>lifeArt[st.alt].ms.reduce((a,b)=>a+b,0);
function frameIn(st,u){const ms=lifeArt[st.m].ms,[a,b]=range(st);for(let i=a;i<=b;i++){if(u<ms[i-1])return [i,u];u-=ms[i-1];}return [a,u];}
// Which frame of the plan shows at t ms: {m, frame, i (step), pass, u (ms into the frame), done}
export function planFrame(plan,t){
 for(let i=0;i<plan.length;i++){
  const st=plan[i],len=passLen(st),n=st.n??1;
  if(st.alt){
   const unit=len*st.after+altLen(st),round=Math.floor(t/unit),u=t-round*unit;
   if(u>=len*st.after){const [frame,v]=frameIn({m:st.alt},u-len*st.after);return {m:st.alt,frame,i,pass:round,alt:true,u:v};}
   const pass=Math.floor(u/len),[frame,v]=frameIn(st,u-pass*len);return {m:st.m,frame,i,pass:round*st.after+pass,u:v};
  }
  if(t<len*n){const pass=Math.floor(t/len),[frame,v]=frameIn(st,t-pass*len);return {m:st.m,frame,i,pass,u:v};}
  if(i===plan.length-1)return {m:st.m,frame:range(st)[1],i,pass:n-1,u:0,done:true};
  t-=len*n;
 }
 return null;
}
export const planLength=plan=>plan.reduce((a,st)=>a+passLen(st)*(st.n??1),0);
const frameKey=(m,frame)=>`life/${lifeArt[m].src??m}/${lifeArt[m].dir}/${String(frame).padStart(2,'0')}`;
function planKeys(plan){
 const keys=[];
 for(const st of plan)for(const m of [st.m,st.alt].filter(Boolean))lifeArt[m].ms.forEach((_,j)=>keys.push(frameKey(m,j+1)));
 if(plan.some(st=>st.m==='wash-rinse'))lifeArt['wash-splash'].ms.forEach((_,j)=>keys.push(frameKey('wash-splash',j+1)));
 return keys;
}
// The plan for an action in what the hero is wearing, or null for the stand-in.
function planFor(a,worn,coat){
 const m=TOWEL_ART[a.plan]?(worn==='towel'?'*':null):a.art?.[worn];
 if(!m||(coat&&coat!=='ochre'&&worn==='casual'&&a.kind!=='futon'))return null; // dot drew the ochre coat
 return PLANS[a.plan].map(st=>st.m==='*'?{...st,m}:st);
}

// ---------- sound (follows the BGM switch, like the street sounds) ----------
const sounds=createSamples('./audio/hero/life/'),townSounds=createSamples('./audio/hero/life-town/');
export function setLifeSound(on){sounds.setEnabled(on);townSounds.setEnabled(on);if(!on)stopSuds();}
const play=id=>sounds.play(id)??townSounds.play(id);
let suds=null,sudsFor=null; // the looping sound now playing, and its motion
function stopSuds(){try{suds?.stop();}catch{}suds=null;sudsFor=null;}

export const createLife=()=>({act:null});
const near=(a,b,r=1)=>a&&b&&Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])<=r;

// What the hero could do here: the action and whether the outfit allows it.
export function lifeAt(room,map,cell,{worn,seated,coat,holding={}}={}){
 if(!map||!cell)return null;
 for(const a of LIFE){
  if(a.room!==room)continue;
  let place=null;
  if(a.water)place=map.water?.find(w=>w.id===a.water&&near(w.near,cell));
  else if(a.need)place=holding[a.need]?{anywhere:true}:null;
  else if(a.seat)place=seated?{seat:seated}:null;
  else place=map.spots?.find(s=>s.id===a.spot&&near(s.at,cell));
  if(!place)continue;
  const plan=planFor(a,worn,coat);if(plan)preloadKeys(planKeys(plan));else if(!STANDIN.has(a.kind))continue;
  // a timed action lasts as long as its frames (plus a beat on the last one)
  return {...a,place,plan,ms:plan&&!a.hold?planLength(plan)+(a.kind==='weigh'?1400:a.kind==='milk'?500:200):a.ms,ready:!a.outfit||a.outfit===worn};
 }
 return null;
}
// Milk handed over by 先輩 in the lounge: the fridge's standing drink, turned to face her
// (face: toward her). Not a spot of its own, so lifeAt never offers it; null in the towel.
const GIFT={id:'milk-senpai',kind:'milk',plan:'once',art:{work:'milk-stand-work',casual:'milk-stand-casual'},
 lines:['受け取った牛乳を、腰に手を当てて一気に。ぷはっ。','先輩の冷やしてくれた牛乳。ごく、ごく、ごく。']};
export function lifeGift(worn,coat,face){
 const plan=planFor(GIFT,worn,coat);if(!plan)return null;
 preloadKeys(planKeys(plan));
 return {...GIFT,place:{anywhere:true},plan,face,ms:planLength(plan)+500,ready:true};
}
export function startLife(state,a,ms){
 if(!a)return '';
 if(!a.ready)return a.outfit==='towel'?'脱衣所でタオルに着替えてから。':'';
 const n=(state.count?.[a.id]??-1)+1;state.count={...state.count,[a.id]:n};
 state.act={...a,start:ms};
 return a.lines[n%a.lines.length];
}
// Ends a held action (or one that ran its time). Returns the closing line, if any.
// With ms (the button, not walking off), a soak first climbs out of the water.
export function stopLife(state,ms){
 const a=state.act;
 if(a&&ms!=null&&a.kind==='soak'&&a.plan&&a.exit==null){state.act={...a,exit:ms,hold:false};return a.end??'';}
 state.act=null;stopSuds();state.cue=null;
 if(a?.kind==='phone')play('phone-set');
 return a?.exit!=null?'':a?.end??'';
}
function current(a,ms){
 if(!a?.plan)return null;
 return a.exit!=null?planFrame(EXIT,ms-a.exit):planFrame(a.plan,ms-a.start);
}
export function tickLife(state,ms){
 const a=state.act;if(!a)return false;
 const f=current(a,ms);
 if(f){
  const key=`${a.exit!=null?'x':''}${f.i}:${f.pass}:${f.alt?'a':''}${f.frame}`;
  if(key!==state.cue&&!f.done){
   state.cue=key;const c=CUES[f.m+':'+f.frame];
   if(c&&!(f.m==='sauna-wipe'&&f.pass>0)&&!(f.m==='pray'&&!a.claps))play(c);
  }
  const loop=LOOPS[f.m];
  if(loop!==sudsFor){stopSuds();if(loop){suds=play(loop);sudsFor=suds?loop:null;}}
 }
 if(a.exit!=null?ms-a.exit>=planLength(EXIT)+120:!a.hold&&ms-a.start>=a.ms){state.act=null;stopSuds();state.cue=null;return a;} // the action that ended
 return false;
}
export const lifeActive=state=>!!state.act;
export const lifeLabel=(state,a)=>state.act&&state.act.id===a?.id&&state.act.hold?state.act.stop:a?.label??'';
// Where the hero stands while doing it: in the water for a soak, on the bench for a seated
// motion with frames (sit: plate px from the spot's cell to where the feet hang), else in place.
export function lifeFoot(state,W,H,xy){
 const a=state.act;if(!a)return null;
 if(a.kind==='soak'){if(a.pos)return a.pos;const w=a.place;return [w.center[0]*W,w.center[1]*H+8];}
 if(a.plan&&a.plate)return a.plate;
 if((a.plan||a.kind==='rest')&&a.sit&&a.place?.at&&xy){const [x,y]=xy(a.place.at);return [x+a.sit[0],y+a.sit[1]];}
 return null;
}

// ---------- wading: moving about inside the tub while soaking ----------
const DIRS={up:[0,-1],down:[0,1],left:[-1,0],right:[1,0]};
const WADE_SPEED=70; // plate px per second, a slow walk through water
function inside(poly,x,y){
 let c=false;
 for(let i=0,j=poly.length-1;i<poly.length;j=i++){
  const [xi,yi]=poly[i],[xj,yj]=poly[j];
  if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c;
 }
 return c;
}
// The water's edge pulled in toward its middle, so the hero stays clear of the rim.
export function inWater(w,x,y,W,H){
 const [cx,cy]=w.center,u=x/W,v=(y-8)/H,k=1/.8;
 return inside(w.edge,cx+(u-cx)*k,cy+(v-cy)*k);
}
export const wading=state=>state.act?.kind==='soak'&&state.act.exit==null&&!!state.act.plan;
// One frame of wading. input: the walk controls' {tap} / {held}; a tap nudges, a click sets a target.
// Returns 'out' after pushing for a moment against the rim on the side the hero got in by
// (exit: that spot in plate px); the other rims just hold them in.
export function wadeLife(state,input,dt,W,H,ms,exit=null){
 const a=state.act;if(!wading(state))return null;
 dt=Math.min(dt,50); // a stalled frame must not throw the hero over the rim
 const w=a.place;a.pos??=[w.center[0]*W,w.center[1]*H+8];
 let dx=0,dy=0;
 if(input?.held){a.target=null;for(const d of input.held){dx+=DIRS[d][0];dy+=DIRS[d][1];}}
 else if(input?.tap)a.target=[a.pos[0]+DIRS[input.tap][0]*24,a.pos[1]+DIRS[input.tap][1]*14];
 if(!dx&&!dy&&a.target){const tx=a.target[0]-a.pos[0],ty=a.target[1]-a.pos[1],d=Math.hypot(tx,ty);if(d<2)a.target=null;else{dx=tx/d;dy=ty/d/.6;}}
 if(!dx&&!dy){a.pushed=0;return null;}
 const len=Math.hypot(dx,dy),step=WADE_SPEED*dt/1000;
 // the far side of the tub is drawn shorter: move less up and down than across
 const nx=a.pos[0]+dx/len*step,ny=a.pos[1]+dy/len*step*.6;
 a.face=Math.abs(dx)>=Math.abs(dy)?(dx>0?'right':'left'):(dy>0?'down':'up');a.movedAt=ms;
 if(inWater(w,nx,ny,W,H)){a.pos=[nx,ny];a.pushed=0;return 'moved';}
 if(dx&&inWater(w,nx,a.pos[1],W,H)){a.pos=[nx,a.pos[1]];return 'moved';}
 if(dy&&inWater(w,a.pos[0],ny,W,H)){a.pos=[a.pos[0],ny];return 'moved';}
 a.target=null;
 const toward=!exit||dx*(exit[0]-a.pos[0])+dy*(exit[1]-a.pos[1])>0;
 a.pushed=toward?(a.pushed??0)+dt:0;
 return a.pushed>380&&input?.held?'out':null;
}
export function wadeTo(state,x,y,W,H){
 if(!wading(state)||!inWater(state.act.place,x,y,W,H))return false;
 state.act.target=[x,y];return true;
}

// ---------- drawing (stand-ins) ----------
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
function sitKey(worn,face='front',coat){
 if(worn==='casual'&&OUTFITS[coat])return outfitFrame(coat,null,'down',{seated:true}).key;
 return `${worn==='towel'?'towel':worn==='casual'?'casual':'work'}/sit/${face}`;
}

// Draws the hero doing it. Returns false when the normal drawing should be used (wash: the
// stool already sits the hero; the overlay adds the bubbles).
export function paintLifeHero(g,state,ms,{x,y,size,night,worn,face,coat}){
 const a=state.act;state.drewArt=false;if(!a)return false;
 const t=ms-a.start,k=size/220;
 if(a.plan&&paintArt(g,a,current(a,ms),{x,y,size,night,face,k})){state.drewArt=true;return true;}
 switch(a.kind){
  case 'soak':return paintSoak(g,a,t,{x,y,size,night,k});
  case 'rest':{drawPack(g,sitKey(worn,'front',coat),{x,y:y+6*k,size,night});return true;}
  case 'sauna':case 'sip':case 'fan':case 'eat':{
   const smile=a.kind==='fan'||(a.kind==='eat'&&Math.floor(t/2600)%3===2);
   drawPack(g,sitKey(worn,smile?'front-smile':'front',coat),{x,y:y+6*k,size,night});
   if(a.kind==='sauna')paintSweat(g,t,{x,y,k});
   if(a.kind==='sip')paintCup(g,a,t,{x,y,k});
   if(a.kind==='fan')paintFan(g,t,{x,y,k});
   if(a.kind==='eat')paintFood(g,a,t,{x,y,k});
   return true;
  }
  case 'milk':return paintMilk(g,a,t,{x,y,size,night,worn,face,k,coat});
 }
 return false;
}
export function paintLifeOverlay(g,state,ms,{x,y,size}){
 const a=state.act;if(!a||a.kind!=='wash'||state.drewArt)return;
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

// dot's frames. Seated motions sit on the bench a little lower than the feet; tub motions are
// cut at the water line and stand with that line on the surface.
const PK=199/172/220; // pack scale per unit of size (hero-pack.js)
function paintArt(g,a,f,{x,y,size,night,face,k}){
 if(!f)return false;
 const art=lifeArt[f.m],flip=art.dir==='right'&&(a.face??face)==='left'; // face: the fixture's side, when the spot has no outline
 // a motion matched to the plate (the futon) is drawn at its own scale, not the hero's
 const opt={size:a.scale?a.scale/PK:size,night,flip,box:art.box??null};
 const seat=['sauna','sip','fan','eat','write'].includes(a.kind);
 if(art.water){
  const line=y-10*k,now=performance.now();
  if(a.exit==null&&a.movedAt!=null&&now-a.movedAt<160){
   // wading: the towel walk, cut at the surface around the chest
   const d=a.face??'down',side=d==='left'||d==='right',n=Math.floor((now-a.start)/130);
   const key=side?`towel/walk/right/0${n%4+1}`:`towel/walk/${d==='up'?'back':'front'}/0${n%2+1}`;
   g.save();g.beginPath();g.rect(x-200*k,line-400*k,400*k,400*k);g.clip();
   const ok=drawPack(g,key,{size,night,flip:d==='left',x,y:line+(211-WADE_CHEST)*size*PK});
   g.restore();
   if(ok){paintSurface(g,a,now-a.start,{x,line,k,wake:true});return true;}
  }
  if(!drawPack(g,frameKey(f.m,f.frame),{...opt,flip:art.dir==='right'&&face==='left',x,y:line+(211-art.water)*size*PK+Math.sin((performance.now())/900)*1.2*k}))return false;
  paintSurface(g,a,a.exit!=null?1e9:performance.now()-a.start,{x,line,k});
  return true;
 }
 if(!drawPack(g,frameKey(f.m,f.frame),{...opt,x,y:seat?y+6*k:y}))return false;
 if(f.m==='wash-rinse'&&f.frame>=3){ // the splash layer, on top from the third rinse frame
  const ms=lifeArt['wash-splash'].ms;let u=f.u+(f.frame===4?lifeArt['wash-rinse'].ms[2]:0);
  for(let i=0;i<ms.length;i++){if(u<ms[i]){drawPack(g,frameKey('wash-splash',i+1),{...opt,x,y});break;}u-=ms[i];}
 }
 return true;
}
// the surface round the shoulders: a soft band, rings and (in hot water) steam
const WADE_CHEST=117; // the walk frame's chest line, px from the top, set by eye to the tub's surface
function paintSurface(g,a,t,{x,line,k,wake=false}){
 g.save();
 const tint=a.cold?'170,215,235':'255,244,214';
 g.fillStyle=`rgba(${a.cold?'120,180,210':'120,190,200'},.3)`;g.beginPath();g.ellipse(x,line+2*k,40*k,7*k,0,0,TAU);g.fill();
 for(let i=0;i<(wake?3:2);i++){const q=((t/(wake?700:1600))+i/(wake?3:2))%1;g.strokeStyle=`rgba(${tint},${(1-q)*.7})`;g.lineWidth=1.4;g.beginPath();g.ellipse(x,line+2*k,(26+q*40)*k,(5+q*7)*k,0,0,TAU);g.stroke();}
 if(!a.cold)for(let i=0;i<3;i++){
  const q=((t/2400)+i/3)%1,sx=x+(i-1)*18*k+Math.sin(q*6+i)*6*k,sy=line-30*k-q*70*k;
  const glow=g.createRadialGradient(sx,sy,1,sx,sy,18*k);glow.addColorStop(0,`rgba(250,245,230,${Math.sin(q*Math.PI)*.35})`);glow.addColorStop(1,'rgba(250,245,230,0)');
  g.fillStyle=glow;g.fillRect(sx-18*k,sy-18*k,36*k,36*k);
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
function paintMilk(g,a,t,{x,y,size,night,worn,face,k,coat}){
 const side=face==='left'?'left':'right',dir=side==='left'?-1:1,p=t/a.ms;
 const tip=p<.12?ease(p/.12):p<.78?1:1-ease((p-.78)/.12);
 const of=worn==='casual'&&OUTFITS[coat]?outfitFrame(coat,null,side):null;
 const key=of?.key??`${worn==='casual'?'casual':'work'}/stand/${side}`;
 drawPack(g,key,{x,y,size,night,flip:of?.flip,pose:{lean:-dir*.14*tip,sway:-dir*3*tip,lift:0,breathe:0}});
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
