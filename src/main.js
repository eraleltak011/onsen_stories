import {NIGHT,tinted} from './night-tint.js';
import {bathCanCross,bathFloorTarget,bathLanding,bathThresholdDirection,isBathCollisionRoom} from './bath-collision.js';
import {mountThresholdScene,passagePose,thresholdStyle} from './threshold-scene.js';
import './threshold-scene.css';
import {mountStrollMusic} from './stroll-music.js';
import {mountRoadside} from './roadside-life.js';
import {objectPainters,preloadObjects} from './scene-objects.js';
import {mountInspectBubble} from './inspect-bubble.js';
import './inspect-bubble.css';
import './examine-marker.css';
import './narrative.css';
import {inspectableAt,objectAt,overheadAnchor,markerPosition,mountExamineMarker} from './examine-marker.js';
import {walkPortal,exitDirection} from './walk-portals.js';
import {rideFor,rideHero,playRide} from './rides.js';
import {blenderAmbient,blenderRooms} from './blender-art.js';
const BLENDER_LIFE=new Set(['entry','bath','outdoor','sauna']); // life-bath cases with Blender data
import {paintSteam} from './steam.js';
import {seatsFor,seatAt,paintSeat,preloadSeats,sitFoot,propsFor,paintPropSprite} from './seats.js';
import {packFrame,drawPack,preloadPack,preloadKeys} from './hero-pack.js';
import {wornIn,enterRoom,wardrobeAt,wardrobeLabel,toggleWardrobe} from './wardrobe.js';
import {hasSlidingDoor,slideDoor,paintDoors,doorMoving,clearDoors,preloadDoors} from './sliding-doors.js';
import {mountDialogueArt} from './dialogue-art.js';
import './dialogue-art.css';
import {createLostStory,beats as lostBeats} from './lost-and-found.js';
import './lost-and-found.css';
import {mountPhoneMode} from './phone-mode.js';
import {mountActionDock} from './action-dock.js';
import {createLife,lifeAt,startLife,stopLife,tickLife,lifeActive,lifeLabel,lifeFoot,paintLifeHero,paintLifeOverlay,setLifeSound,wading,wadeLife,wadeTo,lifeGift} from './life-actions.js';
import {mountPlaceBanner} from './place-banner.js';
import './action-dock.css';
import {stageFrame,stageToWorld} from './portrait-stage.js';
import './phone-mode.css';
import {busStopAnchor,busStopHit,changingTagAnchor,composeFurniture,createScaleSettings,entryBellAnchor,fixtureMask,hallwayCurtainHit,hallwayPostcardAnchor,loungeTeaAnchor,mallBookAnchor,mountScaleCheck,officePhoneAnchor,officePhoneHit,reuseRadioAnchor,scaleProfiles,townVendAnchor} from './furniture-scale.js';
import './furniture-scale.css';
import {gestures,paintGestureProp,residentGesture} from './resident-gestures.js';
import {createCrowd,nearTownfolk,tickCrowd,townfolk} from './townfolk.js';
import {drawFolkProp,drawTownfolk,folkView,loadFolkArt,mountParts} from './townfolk-art.js';
import {npcAnim,npcCell,TALK_MS} from './npc-anim.js';
import './townfolk.css';
import {createFieldnotes,frameAt,makeSnapshot} from './fieldnotes.js';
import {mountFieldnotes} from './fieldnotes-ui.js';
import './fieldnotes.css';
import {mountControlPresets} from './control-presets.js';
import './control-presets.css';
import {createErrands} from './errands.js';
import {mountErrandJournal} from './errand-ui.js';
import {passageThreshold,passageDestinations} from './bath-passage.js';
import {yuzuEnabled,YUZU_LIMITS,floatYuzu,winterLine,paintYuzuSeason} from './yuzu-season.js';
import './errands.css';
import {createLabCamera} from './lab-camera.js';
import {hitsNpc,npcGeometry,playerAtlasSize} from './character-scale.js';
import {walkCameraFor} from './walk-camera.js';
import {LAB_MODES,isSide,isTop,sceneFor,positionKey,paintTopVisitor} from './lab-modes.js';
import {createHomeLife,homeActionLabel,useHomeSpot} from './home-life.js';
import {withDecor,decorPainters,preloadDecor} from './home-decor.js';
import {outfitFrame,outfitKeys} from './outfit-pack.js';
import {createSamples} from './sample-sound.js';
import {createGameState} from './engine/game-state.js';
import {ITEMS} from './engine/items.js';
import {createSaveBridge} from './engine/save-bridge.js';
import {payBath,leaveBathhouse,payForLife,payVending,helpCounter,helpedToday,reward,checkout,nextDay} from './economy.js';
import {mountWallet,mountPocket} from './pocket.js';
import {folkLine,giftFor,giveGift} from './gifts.js';
import {countTalk,castChat} from './chatter.js';
import {tab as tabOf} from './economy.js';
import {equipped as umbrellaInHand} from './urasekai/gear.js';
import {mountToday} from './today.js';
import {requestOffer,fulfil} from './daily.js';
import {mountUmbrellaShop} from './umbrella-shop.js';
import './pocket.css';
import {createAfterglow,lifeEnded,glowLabel,milkLine,blessing as bathBlessing,spend as spendGlow,warm as glowWarm,calm as glowCalm,paintGlow} from './afterglow.js';
import {outfitFor,drawCasual} from './outfit.js';
import {prepareBusPanes,paintBusPanes} from './bus-windows.js';
import {AREA_GROUPS,mountAreaPicker} from './area-picker.js';
import {mountPeople} from './people.js';
import './people.css';
import {paintNeighborhoodAmbient} from './neighborhood-ambient.js';
import {createNeighborhoodEvents,eventNear,playNeighborhoodEvent,paintNeighborhoodEvents,neighborhoodEventMoving} from './neighborhood-events.js';
import './area-picker.css';
import {toriiNear,mountToriiGate} from './urasekai/entry.js';
import {createFacilityState,facilityAt,useFacility,facilityMoving,paintFacility,stationBoard,arrivingAt} from './facilities.js';
import {createRoadside,roadsideAt,roadmapAction,roadsideMoving,busStops,paintVendor,paintRamune,paintBusSign} from './roadside.js';
import {createMarketState,marketAction,applyMarketAction,marketBasket} from './market.js';
import {createVisitorMotion,drawVisitorPose} from './visitor-motion.js';
import {PROPS,createPropState,nearProp,propLabel,activateProp,propsAnimating,paintProps,chimeProp} from './props.js';
import {cast,withCast,beside,findApproach,castLine,castPose} from './cast.js';
import {paintBathLife} from './life-bath.js';
import {paintRoadLife} from './life-road.js';
import {paintCenterLife} from './life-center.js';
import {prepareLightPlate} from './light.js';
import {prepareGrove,paintGrove} from './grove.js';
import {prepareSurface,paintSurface} from './surface.js';
import {paintFlow} from './flow.js';
import {prepareAmbient,paintAmbient} from './ambient.js';
import {projector,deltas,walkable,canTraverse,route,nearWalkable} from './space.js';
import {STEP_MS,carryOver,pickHeldDirection} from './walk-input.js';
import {rooms} from './rooms.js';
import {createWalkControls,keyDirection} from './walk-controls.js';
import {bathTapTarget} from './tap-target.js';
import './game-layout.css'; // last: the game-first layout overrides the per-feature sheets
const $=s=>document.querySelector(s),canvas=$('#view'),g=canvas.getContext('2d');
// The single game save (flags, money, inventory). UI reads and changes it only
// through this object; see docs/engine-contract.md.
const gameState=createGameState({storage:(()=>{try{return window.localStorage;}catch{return null;}})()});
const homeLife=createHomeLife(gameState);
// With ?debug in the URL, the console and the debug menu can reach the engine.
// The wallet text follows the state at once, whoever changed it (shop, talk, debug menu).
gameState.subscribe(change=>{if(change.type==='wallet'||change.type==='load'||change.type==='reset')queueMicrotask(refreshHome);});
const debug=new URLSearchParams(location.search).has('debug');
if(debug){window.konetsuchi=Object.freeze({state:gameState,items:ITEMS});document.body.dataset.debug='true';}
const homeWallet=$('#home-wallet'),renderWallet=mountWallet(homeWallet,gameState);
const music=mountStrollMusic($('#bgm-toggle')),roadside=mountRoadside();
// Street sounds (canal, swings, the passing car) follow the BGM switch; this click is the gesture that may start audio.
const homeSounds=createSamples('./audio/hero/home-customization/'); // drawer, clothes, furniture, lamp
$('#bgm-toggle')?.addEventListener('click',e=>{const on=e.currentTarget.getAttribute('aria-pressed')==='true';roadside.setEnabled(on);setLifeSound(on);homeSounds.setEnabled(on);});
document.addEventListener('visibilitychange',()=>roadside.suspend(document.hidden));
const inspection=mountInspectBubble($('#stage')),inspectButton=$('#inspect-action');
const showExamineMarker=mountExamineMarker($('#stage'),()=>examine(true));
const status=$('#current'),note=$('#spot-note'),action=$('#interact'),live=$('#action-note');
const buttons=new Map(),reduce=matchMedia('(prefers-reduced-motion: reduce)');
const threshold=mountThresholdScene($('#stage'),{reduced:()=>reduce.matches});
let thresholdHero=null;
// The canvas is always the 1440x811 view; W/H are the current room's plate, larger on the long street.
const VIEW_W=1440,VIEW_H=811;let W=VIEW_W,H=VIEW_H;canvas.width=W;canvas.height=H;canvas.style.aspectRatio=W+'/'+H;
const camera=createLabCamera(VIEW_W,VIEW_H),testCard=$('#test-card');
const overviewButton=$('#overview-toggle');
let overview=false;
mountControlPresets($('#control-presets'),{body:document.body});
const same=(a,b)=>a?.[0]===b?.[0]&&a?.[1]===b?.[1], lerp=(a,b,q)=>a+(b-a)*q;
const heroMotion=createVisitorMotion(),propState=createPropState(),propButton=$('#prop-toggle'),wardrobeButton=$('#wardrobe');
const life=createLife(),lifeButton=$('#life-use');
// 湯上がり / ととのう (afterglow.js): watched from the frame loop as life actions start and end
const afterglow=createAfterglow(),glowChip=$('#glow-chip');let lifeSeen=null;
const renderToday=mountToday($('#today'),gameState,{glow:()=>glowLabel(afterglow,performance.now())});
if(import.meta.env.DEV)window.__life=life; // to place the bench seats by eye
// DEV: walk the rooms from the console and read where cells land on the plate (door and hit-box checks)
if(import.meta.env.DEV)window.__stage={go:slug=>switchRoom(slug,{fresh:true}),enter:(slug,arrive)=>switchRoom(slug,{arrive,fresh:true,walkThrough:true}),get face(){return face;},get cell(){return cell;},doorFace:id=>{const s=m.spots.find(x=>x.id===id);return s&&(isBathCollisionRoom(activeRoom)?bathThresholdDirection(activeRoom,id):null)||doorDirection(s);},exitDir:id=>exitDirection(m,m.spots.find(x=>x.id===id)),xy:c=>xy(c),get map(){return m;},get room(){return activeRoom;},get size(){return [W,H];}};
const funState=createFacilityState(),funButton=$('#facility-use'),journey=$('#bus-journey'),busButton=$('#bus-board');
const stationCard=$('#station-card'),busStrip=$('#bus-strip');let riding=false;
const initialBound=new URL(location.href).searchParams.get('bound');let busBound=initialBound==='town'?'town':'station',busRequested=false;
const arrivalLabel=()=>busBound==='town'?'湯屋前':'こね土中央駅';
const toriiButton=$('#torii-enter');
const roadState=createRoadside(),roadButton=$('#road-use'),timeTable=$('#bus-card'),busRows=$('#bus-rows');
const marketState=createMarketState(),basketPanel=$('#basket-panel'),basketText=$('#basket-text'),marketButton=$('#market-use'),doorButton=$('#door-use');
const gestureButtons=[...document.querySelectorAll('[data-gesture]')];
let propWasAnimating=false;
let m,P,room,visitor,casualVisitor,tealVisitor,topVisitor,cell,face='down',segment=null,queue=[],destination=null,spotTarget=null,walkTick=0,last=0,waterPulses=[];
const picker=mountAreaPicker($('#area-picker'),{activeRoom:'town',disabled:true,availableRooms:Object.keys(rooms).filter(r=>debug||!LAB_MODES[r]||new URLSearchParams(location.search).get('room')===r),onRoom(slug){if(goShortcut(slug)!==false)phone.closeShortcuts();}});
const roomButtons=picker.roomButtons;
const cache=new Map(),positions=new Map(),renderCache=new Map();
const timeButtons=[...document.querySelectorAll('.time-switch button')];
let tone=new URL(location.href).searchParams.get('time')==='night'?'night':'day';
const seasonalButton=$('#season-toggle'),seasonNote=$('#season-note'),yuzuAction=$('#float-yuzu');
let season=yuzuEnabled(location.search);
const yuzuCounts=Object.create(null);
let rawRoom=null,surfaceLayer=null,groveLayer=null,busPanes=[];
let actor=null,actorImage=null,talkTarget=null,greetingAt=-Infinity;
const chat=$('#cast-chat'),talkButton=$('#cast-talk');
const dialogueArt=mountDialogueArt({doc:document,chat,img:$('#cast-portrait'),toggle:$('#portrait-swap')});
const questButton=$('#cast-quest'),questCue=$('#cast-cue'),journalHost=$('#errand-book'),questProp=$('#errand-prop');
let legacyStorage=null;try{legacyStorage=localStorage;}catch{}
// errands, the lost mitten and the people notebook keep their progress in the one game save
const journalStorage=createSaveBridge(gameState,legacyStorage);
const pocket=mountPocket($('#pocket'),gameState,{onUse(r){reportInspection(r.line,'持ち物');heroMotion.trigger('cheer');}});
const errands=createErrands(journalStorage),updateJournal=mountErrandJournal(journalHost,errands,guideErrand);
const people=mountPeople($('#people'),{cast,roaming:townfolk,areas:AREA_GROUPS,go:goShortcut,storage:journalStorage,
 paintPortraits(entries){ensureParts().then(art=>{
  if(!art)return;
  for(const {canvas,look,id} of entries){
   const portrait=canvas.getContext('2d');if(!portrait)continue;
   drawTownfolk(portrait,art,look,{x:80,y:214,size:220,who:id});canvas.hidden=false;
  }
 });}
});
$('#people-open').addEventListener('click',()=>{
 const host=$('#people');host.open=true;
 const summary=host.querySelector('summary');
 summary.focus({preventScroll:true});summary.scrollIntoView({block:'start'});
});
const passage=$('#bath-passage'),passageLinks=$('#passage-links');
const events=createNeighborhoodEvents(),eventButton=$('#neighborhood-event');
const photoButton=$('#photo-capture'),photoBook=$('#fieldnotes'),photoSheet=document.createElement('canvas');
const furnitureStates=new Map();
let furniture=null;
let furniturePlates=null;
const updateScalePanel=mountScaleCheck($('#scale-check'),{
 walk(key){if(!scaleProfiles[activeRoom]||loading)return;const spot=m.spots.find(x=>x.id===scaleProfiles[activeRoom].steps[key]?.id);if(spot)choose(spot.at,spot);},
 toggle(key){
  if(!scaleProfiles[activeRoom]||loading||!furniturePlates?.[key])return;
  furniture[key]=!furniture[key];chooseLayers();needsPaint=true;
  updateScalePanel(activeRoom,furniturePlates,furniture);document.body.dataset.furniture=fixtureMask(furniture);
 }
});

const crowds=new Map(),folkTalk=$('#folk-talk'),folkChat=$('#folk-chat'),partsHost=$('#townfolk-parts');
let crowd=null,folkArt=null,folkChatId=null,loadedParts=null;
const castGesture=$('#cast-gesture'),folkGesture=$('#folk-gesture');
let manualGesture=null,wasManualGesture=false;
let milkGift=null;
function playGesture(id){
 if(!gestures[id]||loading||riding)return;
 manualGesture={id,start:performance.now()/1000};
 // 先輩 holds out the milk; once it has left her hands the hero drinks it (her frame 5, ~1s in)
 if(id==='senpai')milkGift=performance.now()+990;
 note.textContent='しぐさ：'+gestures[id].label;live.textContent=note.textContent;needsPaint=true;
}
function motionFor(id,ms,{walking=false,onlyManual=false,rest=-Infinity}={}){
 const running=ambientMotion&&!reduce.matches, t=ambientClock/1000;
 if(manualGesture?.id===id){
  const explicit=residentGesture(id,ms/1000,{invoked:manualGesture.start,active:running,walking,onlyManual:true});
  if(explicit)return explicit;
 }
 return residentGesture(id,t,{invoked:rest,active:running,onlyManual,walking});
}
function gestureLabel(button,id){
 const spec=gestures[id];button.hidden=!spec;
 if(spec)button.textContent=spec.label;
}
castGesture.addEventListener('click',()=>{if(!chat.hidden&&actor)playGesture(actor.id);});
folkGesture.addEventListener('click',()=>{if(!folkChat.hidden&&folkChatId)playGesture(folkChatId);});

function ensureParts(){
 if(!loadedParts){
  loadedParts=loadFolkArt(image).then(art=>{folkArt=art;needsPaint=true;return art;}).catch(()=>null);
  mountParts(partsHost,loadedParts);
 }
 return loadedParts;
}
partsHost.addEventListener('toggle',()=>{if(partsHost.open)ensureParts();});
function revealStageDialogue(){
 if(document.body.dataset.phoneMode==='on')$('#stage').scrollIntoView({block:'nearest',inline:'nearest'});
}
function closeFolk(){
 if(folkChatId){folkChatId=null;folkChat.hidden=true;}
}
function currentFolk(){return !loading&&!riding&&!segment&&!queue.length&&folkArt?nearTownfolk(crowd,cell):null;}
function refreshFolk(){
 const person=currentFolk();
 const label=person?person.bio.name+'と話す':'';
 folkTalk.hidden=!person||!folkChat.hidden||!chat.hidden;
 if(folkTalk.textContent!==label)folkTalk.textContent=label;
}
folkTalk.addEventListener('click',()=>{const p=currentFolk();if(p)openFolk(p);});
function openFolk(p){
 closeChat();inspection.close();folkChatId=p.bio.id;people.meet(p.bio.id);
 $('#folk-name').textContent=p.bio.name;
 const ask=requestOffer(gameState,p.bio.id);
 const chats=countTalk(gameState,p.bio.id);
 $('#folk-line').textContent=ask&&!ask.ready?'「'+ask.request.ask+'」':folkLine(gameState,p.bio,tone,chats);
 syncFolkGift(p.bio.id);
 folkChat.hidden=false;revealStageDialogue();gestureLabel(folkGesture,p.bio.id);playGesture(p.bio.id);refreshFolk();
 const dx=p.cell[0]-cell[0],dy=p.cell[1]-cell[1];
 const f=isSide(activeRoom)?(dx<0?'left':'right'):Math.abs(dx)>=Math.abs(dy)?(dx>0?'right':'left'):(dy>0?'down':'up');
 if((dx||dy)&&f!==face){face=f;needsPaint=true;}
}
// DEV: open a townsperson's chat from the console, wherever they are (to check the chat buttons)
if(import.meta.env.DEV)window.__stage.folk=id=>{const p=crowd?.people.find(x=>x.bio.id===id);if(p)openFolk(p);return !!p;};
// Clicking a townsperson: walk up beside them, then say hello.
let folkTarget=null;
function folkUnder(px,py){
 if(!crowd||!folkArt)return null;
 const size=inGameAtlasSize(.5);
 let best=null,dist=Infinity;
 for(const guest of crowd.people){
  const [gx,gy]=folkFoot(guest);
  if(Math.abs(px-gx)>size*.2||py>gy+size*.06||py<gy-size*.9)continue;
  const d=Math.abs(px-gx)+Math.abs(py-(gy-size*.4))*.5;
  if(d<dist){best=guest;dist=d;}
 }
 return best;
}
function approachFolk(guest){
 if(nearTownfolk(crowd,cell)===guest&&!segment&&!queue.length){openFolk(guest);return true;}
 const from=pathFrom();let best=null;
 for(const [dx,dy] of Object.values(deltas)){
  const stand=guest.walk?.to??guest.cell; // they stop where this step ends and wait for you
  const at=[stand[0]+dx,stand[1]+dy];
  if(same(at,stand))continue;
  if(!walkable(m,...at))continue;
  const path=route(m,from,at);
  if(path&&(!best||path.length<best.length))best={at,length:path.length};
 }
 if(!best)return false;
 choose(best.at);folkTarget=guest.bio.id;
 if(!segment&&!queue.length)greetFolkTarget(); // already there
 return true;
}
function greetFolkTarget(){
 const id=folkTarget;folkTarget=null;
 if(!id||!crowd)return;
 const guest=crowd.people.find(p=>p.bio.id===id);
 if(guest&&!guest.walk&&Math.abs(guest.cell[0]-cell[0])+Math.abs(guest.cell[1]-cell[1])===1)openFolk(guest);
}
$('#folk-close').addEventListener('click',()=>{closeFolk();refreshFolk();if(!folkTalk.hidden)folkTalk.focus({preventScroll:true});});

const photos=createFieldnotes(journalStorage);
const updatePhotos=mountFieldnotes(photoBook,photos,motif=>{
 if(loading||riding)return;
 if(activeRoom!==motif.room){goShortcut(motif.room);return;}
 const spot=m?.spots.find(s=>s.id===motif.spot);
 if(spot)choose(spot.at,spot);
});
updatePhotos();
function photoContext(){
 return {room:activeRoom,cell,map:m,tone,ready:!loading&&!riding&&!segment&&!queue.length};
}
function refreshPhoto(){
 const f=frameAt(photoContext());
 photoButton.hidden=!f;photoButton.disabled=!f?.available;
 if(!f)return;
 const label=!f.available?(f.motif.tone==='day'?'昼に撮れる場所':'夜に撮れる場所'):photos.get(f.motif.id)?'景色を撮り直す':'景色を撮る';
 if(photoButton.textContent!==label)photoButton.textContent=label;
}
photoButton.addEventListener('click',()=>{
 const context=photoContext();
 if(!frameAt(context)?.available)return;
 let image;
 try{render(performance.now());image=makeSnapshot(canvas,photoSheet);}catch{}
 const result=photos.capture(context,image);
 if(!result){note.textContent=live.textContent='写真を撮れませんでした。もう一度お試しください。';return;}
 updatePhotos();refreshPhoto();
 const text=(result.replaced?'撮り直しました。':'写真帖に「'+result.motif.title+'」を追加。'+(result.done?' 4枚そろいました！':''))+
  (result.saved?'':' この写真はページを開いている間だけ残ります。');
 note.textContent=live.textContent=text;
});

let passageRoom=null;
function guideErrand(next){
 if(loading||riding)return;
 if(activeRoom!==next.room){goShortcut(next.room);return;}
 if(next.actor&&actor?.id===next.actor){talkTo();return;}
 const spot=m?.spots.find(s=>s.id===next.spot);
 if(spot)choose(spot.at,spot);
}
function atPassage(){
 return activeRoom!=='entry'&&!loading&&!riding&&!segment&&!queue.length&&cell&&m?.spots.some(s=>s.id===passageThreshold(activeRoom)&&same(s.at,cell));
}
function refreshPassage(){
 const at=atPassage();
 passage.hidden=!at;
 if(!at||passageRoom===activeRoom)return;
 passageRoom=activeRoom;
 passageLinks.replaceChildren(...passageDestinations(activeRoom).map(([room,label])=>{
  const b=document.createElement('button');b.type='button';b.textContent=label+'へ';
  b.addEventListener('click',()=>{
   if(atPassage())switchRoom(room,{arrive:arrivingAt(room,activeRoom),fresh:true,walkThrough:true});
  });
  return b;
 }));
}
function applyErrand(context,inChat=false){
 const result=errands.advance(context);if(!result)return;
 const paid=result.stamp?reward(gameState,'errand.'+result.id):null;
 const text=result.line+(result.stamp?` 「${result.stamp}」を手帳に押しました。`:'')+(paid?' '+paid.line:'');
 updateJournal();needsPaint=true;
 if(inChat){
  questCue.textContent=text;questCue.hidden=false;
  if(document.activeElement===questButton)$('#cast-close').focus({preventScroll:true});
  questButton.hidden=true;
 }else{
  live.textContent=text;note.textContent=text;
  if(document.activeElement===questProp)journalHost.querySelector('summary').focus({preventScroll:true});
 }
 refreshErrandProp();
}
function errandPropAt(){
 if(riding||loading||segment||queue.length||!m||activeRoom!=='bus')return null;
 if(!m.spots.some(s=>s.id==='window'&&same(s.at,cell)))return null;
 return errands.nextAt({room:activeRoom,spot:'window'});
}
function refreshErrandProp(){
 const q=errandPropAt();questProp.hidden=!q;
 if(q&&questProp.textContent!==q.next.button)questProp.textContent=q.next.button;
}
questProp.addEventListener('click',()=>{if(errandPropAt())applyErrand({room:activeRoom,spot:'window'});});
questButton.addEventListener('click',()=>{
 if(!chat.hidden&&!loading&&!riding&&!segment&&actor&&beside(actor,cell)&&document.body.dataset.speaker===actor.id){
  applyErrand({room:activeRoom,actor:actor.id},true);
 }
});
const lost=createLostStory(journalStorage);
const lostTell=$('#lost-tell'),lostAnswer=$('#lost-answer');
function renderLost(){
 const current=lost.beat,done=!current;
 $('#lost-count').textContent=done?'短編クリア':'忘れもの '+(lost.step+1)+' / '+lostBeats.length;
 $('#lost-goal').textContent=done?'青い手袋は、ちゃんと持ち主のもとへ。':current.name;
 $('#lost-guide').hidden=done;
 $('#lost-hint').textContent=current?.hint??'';
 $('#lost-restart').hidden=!done;
 document.body.dataset.lostStep=String(lost.step);
}
function syncLostConversation(who){
 const beat=lost.beat;
 lostAnswer.hidden=true;
 lostTell.hidden=!(beat&&who?.id===beat.actor&&activeRoom===beat.room);
 if(!lostTell.hidden)lostTell.textContent=beat.button;
}
function lostContext(){
 if(chat.hidden||loading||riding||segment||!actor||!beside(actor,cell)||document.body.dataset.speaker!==actor.id)return null;
 return {room:activeRoom,actor:actor.id};
}
function commitLost(answer){
 const ctx=lostContext();if(!ctx)return;
 const result=lost.advance({...ctx,answer});
 if(!result.line)return;
 $('#cast-line').textContent=result.line;
 if(result.changed){
  if(result.done){const paid=reward(gameState,'lost-mitten');if(paid)$('#cast-line').textContent+=' '+paid.line;}
  renderLost();syncLostConversation(actor);dialogueArt.expression();
  $('#cast-close').focus({preventScroll:true});
  if(result.done)heroMotion.trigger('cheer');
  needsPaint=true;
 }
}
lostTell.addEventListener('click',()=>{
 if(!lostContext()||lostTell.hidden)return;
 if(lost.beat?.id==='return'){
  lostTell.hidden=true;lostAnswer.hidden=false;
  $('#cast-line').textContent='「青い手袋ですか。見せてもらえるかな。親指のところ、何色の糸で繕ってあった？」';
  lostAnswer.querySelector('button').focus({preventScroll:true});
 }else commitLost();
});
for(const b of lostAnswer.querySelectorAll('button'))b.addEventListener('click',()=>commitLost(b.dataset.mittenAnswer));
$('#lost-restart').addEventListener('click',()=>{lost.reset();renderLost();syncLostConversation(chat.hidden?null:actor);});
renderLost();
function closeChat(){
 if(!chat.hidden){chat.hidden=true;delete document.body.dataset.speaker;$('#umbrella-shop').hidden=true;}
}
function speak(who){
 if(!who||!actor||who.id!==actor.id)return;
 closeFolk();inspection.close();
 {const dx=who.at[0]-cell[0],dy=who.at[1]-cell[1];
  const f=isSide(activeRoom)?(dx<0?'left':'right'):Math.abs(dx)>=Math.abs(dy)?(dx>0?'right':'left'):(dy>0?'down':'up');
  if((dx||dy)&&f!==face){face=f;needsPaint=true;}}
 people.meet(who.id);
 castChats=countTalk(gameState,who.id);
 $('#cast-name').textContent=who.name;$('#cast-line').textContent=currentCastLine(who);dialogueArt.speak(who.id,actorImage.currentSrc||actorImage.src);
 greetingAt=ambientClock/1000;needsPaint=true;
 questCue.hidden=true;
 const q=errands.nextAt({room:activeRoom,actor:who.id});
 questButton.hidden=!q;if(q)questButton.textContent=q.next.button;
 syncCounterJob(who);
 chat.hidden=false;document.body.dataset.speaker=who.id;syncLostConversation(who);revealStageDialogue();gestureLabel(castGesture,who.id);playGesture(who.id);
}
function talkTo(){
 if(loading||!actor||!actorImage)return;
 if(!segment&&beside(actor,cell)&&cell[0]!==actor.at[0]){speak(actor);return;}
 const target=findApproach(m,pathFrom(),actor);
 if(target)choose(target,null,actor);
}
talkButton.addEventListener('click',talkTo);
// 番台のお手伝い: once a day the keeper pays a little for folding towels
const jobButton=$('#cast-job'),umbrellaButton=$('#cast-umbrella');
const umbrellaShop=mountUmbrellaShop($('#umbrella-shop'),gameState,{onResult(r){if(r.message)$('#cast-line').textContent=r.message;if(r.bought)heroMotion.trigger('cheer');}});
umbrellaButton.addEventListener('click',()=>{if(chat.hidden||actor?.id!=='thrift')return;umbrellaShop.open();umbrellaButton.hidden=true;$('#cast-line').textContent='「裏のお稲荷さんの方へ行くなら、丈夫な傘がいいよ。どれも手入れしてある」';});
function syncCounterJob(who){
 umbrellaButton.hidden=!(who?.id==='thrift'&&activeRoom==='reuse');umbrellaShop.close();
 jobButton.hidden=!(who?.id==='keeper'&&activeRoom==='entry');
 if(!jobButton.hidden){jobButton.textContent=helpedToday(gameState)?'お手伝いは済んだ':'タオルたたみを手伝う';jobButton.disabled=helpedToday(gameState);}
}
jobButton.addEventListener('click',()=>{
 if(chat.hidden||!actor||actor.id!=='keeper'||!beside(actor,cell))return;
 const r=helpCounter(gameState);$('#cast-line').textContent=r.message;
 if(r.ok){heroMotion.trigger('cheer');dialogueArt.expression();}
 syncCounterJob(actor);$('#cast-close').focus({preventScroll:true});needsPaint=true;
});
// おすそわけ: hand a townsperson their favourite from the bag
const folkGift=$('#folk-gift');
const folkRequest=$('#folk-request');
function syncFolkGift(id){
 const offer=giftFor(gameState,id);folkGift.hidden=!offer;
 if(offer)folkGift.textContent=offer.label;
 const ask=requestOffer(gameState,id);folkRequest.hidden=!ask?.ready;
 if(ask?.ready)folkRequest.textContent=ask.label;
}
folkRequest.addEventListener('click',()=>{
 if(folkChat.hidden||!folkChatId)return;
 const r=fulfil(gameState,folkChatId);if(!r)return;
 $('#folk-line').textContent=r.line;playGesture(folkChatId);heroMotion.trigger('cheer');syncFolkGift(folkChatId);
 $('#folk-close').focus({preventScroll:true});
});
folkGift.addEventListener('click',()=>{
 if(folkChat.hidden||!folkChatId)return;
 const r=giveGift(gameState,folkChatId);if(!r)return;
 $('#folk-line').textContent=r.line;playGesture(folkChatId);syncFolkGift(folkChatId);
 $('#folk-close').focus({preventScroll:true});
});
$('#cast-close').addEventListener('click',()=>closeChat());

function actionAvailable(id){
 if(id==='game')return !!m&&!loading&&!riding&&!segment&&!queue.length;
 if(id==='cast')return chat.hidden&&!!actor&&beside(actor,cell);
 return true;
}
const phone=mountPhoneMode({doc:document,win:window,onChange(){needsPaint=true;},available:actionAvailable});
// Desktop: the room's buttons float over the stage, and E / Space presses the first one.
const placeBanner=mountPlaceBanner($('#stage'));
const dock=mountActionDock($('#stage'),{available:id=>chat.hidden&&folkChat.hidden&&!inspection.isOpen()&&timeTable.hidden&&stationCard.hidden&&actionAvailable('game')&&actionAvailable(id)});
// Anything open over the stage that Esc (or E with nothing else to do) should close.
function closeOverlay(){
 if(!timeTable.hidden||!stationCard.hidden){closeBus();return true;}
 if(!chat.hidden){closeChat();return true;}
 if(!folkChat.hidden){closeFolk();refreshFolk();return true;}
 if(inspection.close())return true;
 const map=$('#map-shortcuts');if(map.open){map.open=false;return true;}
 return false;
}
// E / Space / Enter: inside a talk, its story or errand button; otherwise the dock's first action.
function primaryAction(){
 if(!chat.hidden){
  if(!lostAnswer.hidden)return false; // a question is waiting for a choice
  const inner=[lostTell,questButton].find(b=>!b.hidden&&!b.disabled);
  if(inner)inner.click();else closeChat();
  return true;
 }
 if(!folkChat.hidden||inspection.isOpen()){closeOverlay();return true;}
 const target=dock.primary();
 if(target){target.click();return true;}
 return false;
}

function chooseLayers(){
 const scene=sceneFor(activeRoom),key=scene+':'+tone+(scaleProfiles[activeRoom]?':'+fixtureMask(furniture):'');
 if(!renderCache.has(key)){
  const art=scaleProfiles[activeRoom]?composeFurniture(rawRoom,furniturePlates,furniture,document.createElement('canvas')):rawRoom;
  const plate=prepareLightPlate(art,scene,tone,W,H);
  renderCache.set(key,{
   plate,
   ambient:['bath-top','bath-side'].includes(scene)?null:prepareAmbient(plate,scene,W,H),
   surface:prepareSurface(plate,m,W,H),
   panes:activeRoom==='bus'?prepareBusPanes(plate,m,W,H):[],
   grove:activeRoom==='outdoor'&&!blenderRooms.has('outdoor')?prepareGrove(plate,W,H,rawRoom):null
  });
 }
 const layers=renderCache.get(key);
 room=layers.plate;ambientLayer=layers.ambient;surfaceLayer=layers.surface;groveLayer=layers.grove;busPanes=layers.panes;
}
function setTone(input){
 const match=input==='night'?'night':'day';
 const changed=tone!==match;tone=match;music.setTone(tone);
 for(const b of timeButtons)b.setAttribute('aria-pressed',String(b.dataset.time===tone));
 document.body.dataset.time=tone;
 const guest=crowd?.people.find(p=>p.bio.id===folkChatId);if(guest)$('#folk-line').textContent=tone==='night'?guest.bio.nightLine:guest.bio.line;
 if(changed&&rawRoom&&!loading){
  chooseLayers();needsPaint=true;
  if(actor&&!chat.hidden)$('#cast-line').textContent=currentCastLine(actor);
 }
 const url=new URL(location.href);
 if(tone==='night')url.searchParams.set('time','night');else url.searchParams.delete('time');
 history.replaceState(null,'',url);
}
let castChats=0; // chats with the current speaker before this one
function currentCastLine(who){
 const now=performance.now();
 return winterLine(season,who.id)||castChat(who.id,castLine(who,tone==='night'),castChats,{tab:tabOf(gameState),warm:glowWarm(afterglow,now),calm:glowCalm(afterglow,now),
  cleared:gameState.flags.has('story.urasekai.cleared'),umbrella:umbrellaInHand(gameState).id,yen:gameState.wallet.yen});
}
function updateSeason(){
 seasonalButton.setAttribute('aria-pressed',String(season));
 seasonNote.hidden=!season;
 document.body.dataset.season=season?'yuzu':'regular';
 document.body.dataset.yuzuAdded=String(Object.values(yuzuCounts).reduce((n,v)=>n+v,0));
 const url=new URL(location.href);
 if(season)url.searchParams.set('season','yuzu');else url.searchParams.delete('season');
 history.replaceState(null,'',url);
 if(actor&&!chat.hidden)$('#cast-line').textContent=currentCastLine(actor);
 needsPaint=true;
}
seasonalButton.addEventListener('click',()=>{season=!season;updateSeason();refreshYuzuAction();});
function refreshYuzuAction(){
 const visible=season&&activeRoom==='bath'&&!loading;
 yuzuAction.hidden=!visible;
 if(!visible)return;
 const pool=waterAt();
 const full=pool&&(yuzuCounts[pool.id]??0)>=YUZU_LIMITS[pool.id];
 yuzuAction.disabled=!pool||Boolean(full);
 const label=full?'この湯船には柚子がいっぱい':'柚子をもうひとつ浮かべる';
 if(yuzuAction.textContent!==label)yuzuAction.textContent=label;
}
yuzuAction.addEventListener('click',()=>{
 if(!season||activeRoom!=='bath')return;
 const pool=waterAt();
 if(!pool||!floatYuzu(yuzuCounts,pool.id))return;
 touchWater();
 reportInspection('ころん。柚子のまわりに、あたたかい湯の輪が広がる。','柚子湯');
 updateSeason();refreshYuzuAction();
});
const ambientButton=$('#ambient-toggle');
const preferenceKey='clay-bath-ambient-v1';
const tapButton=$('#tap-toggle');
let tapOn=true;
function nearTap(){
 if(sceneFor(activeRoom)!=='bath'||loading||segment||!cell)return false;
 const wash=m.spots.find(x=>x.id==='wash');
 return wash&&Math.abs(wash.at[0]-cell[0])+Math.abs(wash.at[1]-cell[1])<=1;
}
tapButton.addEventListener('click',()=>{
 if(!nearTap())return;
 tapOn=!tapOn;needsPaint=true;
 tapButton.setAttribute('aria-pressed',String(tapOn));tapButton.textContent=tapOn?'蛇口をしめる':'蛇口をあける';
 document.body.dataset.tap=tapOn?'on':'off';
 reportInspection(tapOn?'洗い場の蛇口から水が流れます。':'洗い場の蛇口の水を止めました。','洗い場');
});
document.body.dataset.tap='on';

let motionPreference;
try {motionPreference=localStorage.getItem(preferenceKey);} catch {}
let ambientMotion=motionPreference===null||motionPreference===undefined?!reduce.matches:motionPreference==='on';
let ambientClock=0,ambientEver=ambientMotion,ambientLayer=null,lastDraw=0,needsPaint=true;
phone.apply();
function setAmbient(on,remember=false){
 ambientMotion=on;ambientEver||=on;needsPaint=true;
 ambientButton.setAttribute('aria-pressed',String(on));ambientButton.textContent='背景の動き：'+(on?'オン':'停止');
 document.body.dataset.ambient=on?'playing':'paused';
 if(remember){motionPreference=on?'on':'off';try{localStorage.setItem(preferenceKey,motionPreference);}catch{}}
}
setAmbient(ambientMotion);
ambientButton.addEventListener('click',()=>setAmbient(!ambientMotion,true));
reduce.addEventListener?.('change',e=>{if(motionPreference==null)setAmbient(!e.matches);});

let activeRoom=null,loading=false,requestId=0;
const requested=slug=>Object.hasOwn(rooms,slug)?slug:'town';
function getRoom(slug){
 if(!cache.has(slug)){
  const r=rooms[slug];
  const who=cast[sceneFor(slug)];
  cache.set(slug,Promise.all([fetch(r.map).then(res=>{if(!res.ok)throw Error('map '+res.status);return res.json()}),image(r.art),who?image(who.art).catch(()=>null):Promise.resolve(null),scaleProfiles[slug]?Promise.all(Object.entries(scaleProfiles[slug].steps).filter(([,d])=>d.art&&!blenderRooms.has(slug)).map(async ([key,d])=>[key,await image(d.art).catch(()=>null)])).then(Object.fromEntries):null]).catch(e=>{cache.delete(slug);throw e;}));
 }
 return cache.get(slug);
}
function image(src){return new Promise((resolve,reject)=>{const i=new Image();i.onload=()=>resolve(i);i.onerror=reject;i.src=src;});}
function xy([x,y]){const p=P.screen((x+.5)/m.cols,(y+.5)/m.rows);return [p[0]*W,p[1]*H];}
function seated(){return !segment&&!thresholdHero?seatAt(activeRoom,cell):null;}
function playerFoot(){
 const lf=lifeFoot(life,W,H,xy);if(lf)return lf;
 const seat=seated();if(seat)return sitFoot(seat);
 const [x,y]=xy(cell);
 if(!segment)return [x,y];
 const [tx,ty]=xy(segment.to),q=Math.min(1,segment.t/STEP_MS);
 return [lerp(x,tx,q),lerp(y,ty,q)];
}
// A Blender plate is drawn 1:1, so a bigger plate (the long town street) is a bigger world.
const plateSize=map=>map?.plate?[map.plate[0],map.plate[1]]:[VIEW_W,VIEW_H];
function resetView(slug){
 // A plate wider than the view cannot be shown whole: the overview keeps following the hero.
 const wide=W>VIEW_W||H>VIEW_H,lab=LAB_MODES[slug],profile=lab?{mode:lab.camera}:walkCameraFor(slug,overview&&!wide);
 camera.reset(profile.mode,...playerFoot(),{...profile,worldWidth:W,worldHeight:H});
 document.body.dataset.camera=profile.mode;
 overviewButton.hidden=Boolean(lab);
 overviewButton.setAttribute('aria-pressed',String(!lab&&overview));
}
overviewButton.addEventListener('click',()=>{
 if(loading||!cell||LAB_MODES[activeRoom])return;
 overview=!overview;resetView(activeRoom);needsPaint=true;
});
function pathFrom(){return segment?.to??cell;}
function waterAt(){
 if(segment||loading||!m)return null;
 return m.water.find(w=>Math.abs(w.near[0]-cell[0])+Math.abs(w.near[1]-cell[1])<=1);
}
function describe(spot){
 if(!spot)return;
 status.textContent=spot.label;note.textContent=spot.note;
 document.body.dataset.spot=spot.id;
 for(const [key,b] of buttons)if(key===spot.id)b.setAttribute('aria-current','location');else b.removeAttribute('aria-current');
}
// Which way to look at a spot: toward its object (hit box base or fixture), else out of the map edge it sits on.
function faceToward(spot){
 if(!spot||!m||!cell)return null;
 const [hx,hy]=xy(cell);let tx,ty;
 if(spot.hit){tx=(spot.hit[0]+spot.hit[2])/2*W;ty=Math.max(spot.hit[1],spot.hit[3])*H;}
 else if(spot.fixture){[tx,ty]=spot.fixture;}
 else{
  const [c,r]=spot.at;
  if(r>=m.rows-1)return 'down';if(r<=0)return 'up';if(c<=0)return 'left';if(c>=m.cols-1)return 'right';
  return null;
 }
 const dx=tx-hx,dy=ty-hy;
 if(isSide(activeRoom))return dx<0?'left':'right';
 if(Math.hypot(dx,dy)<6)return null;
 return Math.abs(dx)>Math.abs(dy)*1.4?(dx>0?'right':'left'):(dy<0?'up':'down');
}
// Which way a door is from the cell in front of it: an edge door leads off that edge; a door in
// the middle of the floor is set into the back wall (a shop front) or the front (a mat at the
// entrance), so only whether its opening is above or below the feet counts.
function doorDirection(spot){
 if(!spot||!m)return null;
 const [c,r]=spot.at;
 if(isSide(activeRoom))return faceToward(spot);
 if(spot.out)return spot.out;
 if(r>=m.rows-1||r<=0||c<=0||c>=m.cols-1||!spot.hit)return exitDirection(m,spot);
 return (spot.hit[1]+spot.hit[3])/2*H<xy(cell)[1]?'up':'down';
}
let examineOnArrive=null; // a spot picked by clicking its object: looked at once the hero gets there
function finished(){
 const reached=m.spots.find(s=>same(s.at,cell));
 const look=examineOnArrive&&spotTarget?.id===examineOnArrive&&same(spotTarget.at,cell);examineOnArrive=null;
 if(spotTarget&&same(spotTarget.at,cell)){describe(spotTarget);const f=faceToward(spotTarget);if(f&&f!==face){face=f;needsPaint=true;}}
 else if(reached)describe(reached);
 if(talkTarget&&beside(talkTarget,cell))speak(talkTarget);
 talkTarget=null;spotTarget=null;destination=null;document.body.dataset.moving='false';document.body.dataset.cell=cell.join(',');
 if(folkTarget)greetFolkTarget();
 if(!reached){status.textContent=rooms[activeRoom].label;note.textContent=m.description??rooms[activeRoom].note;delete document.body.dataset.spot;for(const b of buttons.values())b.removeAttribute('aria-current');}
 if(look)examine();
}
function choose(to,spot=null,speaker=null,{look=false}={}){
 if(riding||loading||!m)return;
 const path=route(m,pathFrom(),to);
 if(path===null)return;
 examineOnArrive=look&&spot?spot.id:null;
 closeBus();closeChat();inspection.close();clearHeld();queue=path;destination=to;spotTarget=spot;talkTarget=speaker;folkTarget=null;
 if(!path.length&&!segment){finished();return;}
 document.body.dataset.moving='true';document.body.dataset.destination=to.join(',');
}
function start(next){
 closeFolk();
 if(life.act){const t=stopLife(life);if(t){note.textContent=t;live.textContent=t;}}
 if(!canTraverse(m,cell,next))return;
 inspection.close();
 const [x,y]=cell,[nx,ny]=next;
 face=Object.keys(deltas).find(k=>{const [dx,dy]=deltas[k];return nx===x+dx&&ny===y+dy;})??face;
 segment={from:cell,to:next,t:0};document.body.dataset.moving='true';
}
function step(dir){
 if(riding||loading||!m||(isSide(activeRoom)&&dir!=='left'&&dir!=='right'))return;
 face=dir;needsPaint=true;talkTarget=null;closeChat();closeBus();
 const [dx,dy]=deltas[dir],[x,y]=cell;
 queue=[];spotTarget=null;destination=null;
 const next=[x+dx,y+dy];
 if(canTraverse(m,cell,next))start(next);
 else if(isBathCollisionRoom(activeRoom))automaticCrossing(dir);
 else leaveHere(dir);
}
// Standing on a door you arrived through, pressing out of the room (or picking that door again)
// takes you through it; before, you had to step off the door and back on.
function leaveHere(dir){
 if(riding||loading||segment||!m||!cell)return false;
 const spot=m.spots.find(s=>s.room&&same(s.at,cell));
 if(!spot||dir!==exitDirection(m,spot))return false;
 face=dir;needsPaint=true;
 if(activeRoom==='station'&&spot.room==='town'){ride('town');return true;}
 return automaticCrossing(dir,true);
}
const motionNames={dab:'タオルで頬を拭いた。',cheer:'思わず両手をあげた。',skip:'ぽん、と小さく跳ねた。',wave:'小さく手を振った。',bow:'ぺこりとおじぎした。',stretch:'うーんと背伸びをした。'};
function gesture(id){
 if(!m||loading||riding||(id==='dab'&&outfitFor(activeRoom)==='casual')||!heroMotion.trigger(id))return;
 needsPaint=true;live.textContent=motionNames[id];
}
const doorTitles={home:'自宅へ帰る','mall-food':'駅前モールに入る','mall-style':'2階へ上がる','mall-books':'3階へ上がる',entry:'銭湯に入る',market:'スーパーに入る',town:'県道へ戻る',changing:'のれんをくぐる',pachinko:'パチンコ店に入る',reuse:'リユース店に入る',office:'古いビルに入る'};
function doorLabel(spot){
 if(activeRoom==='bus')return arrivalLabel()+'で降りる';
 if(activeRoom==='hallway')return rooms[spot.room].label+'へ進む';
 if(spot.room==='hallway')return '縁側廊下へ出る';
 if(spot.room==='river')return '川辺の小公園へ進む';
 if(spot.id==='stairs-down')return (spot.room==='mall-food'?'1':'2')+'階へ下りる';
 if(activeRoom==='mall-food'&&spot.room==='station')return '駅のコンコースへ戻る';
 return activeRoom==='station'&&spot.room==='town'?'帰りのバスに乗る':spot.room==='town'&&['pachinko','reuse','office','home','river'].includes(activeRoom)?'裏通りへ出る':doorTitles[spot.room]??rooms[spot.room].label+'へ';
}
function doorAt(){return !riding&&!loading&&!segment&&cell&&m?.spots.find(s=>same(s.at,cell)&&((activeRoom==='bus'&&s.id==='alight')||(s.room&&Object.hasOwn(rooms,s.room))));}
function goDoor(){
 const spot=doorAt();if(!spot)return;
 if(activeRoom==='bus'&&spot.id==='alight'){leaveBus();return;}
 if(activeRoom==='station'&&spot.room==='town'){ride('town');return;}
 face=(isSide(activeRoom)?faceToward(spot):doorDirection(spot))??face;
 switchRoom(spot.room,{arrive:arrivingAt(spot.room,activeRoom),fresh:true,walkThrough:true});
}
function automaticCrossing(direction=face,force=false){
 if(talkTarget||queue.length||riding||loading)return false;
 const spot=m.spots.find(s=>same(s.at,cell)&&walkPortal(activeRoom,s,rooms));
 const portal=spot&&walkPortal(activeRoom,spot,rooms);
 const intended=force||!!spotTarget&&spotTarget.id===spot?.id&&same(spotTarget.at,cell);
 if(!portal||!bathCanCross(activeRoom,spot.id,direction,intended))return false;
 // go through the door facing it, not the way the last step happened to go
 if(!isSide(activeRoom)){const f=doorDirection(spot);if(f)face=f;}
 switchRoom(portal.to,{arrive:portal.arrive,fresh:true,walkThrough:true});
 return true;
}
function warmNearbyDoor(){
 const options=m.spots.filter(s=>Math.abs(s.at[0]-cell[0])+Math.abs(s.at[1]-cell[1])<=2);
 const next=options.map(s=>walkPortal(activeRoom,s,rooms)?.to).find(to=>to&&!cache.has(to));
 if(next)getRoom(next).catch(()=>{});
}
function nearbyInspection(){
 if(loading||riding||segment||queue.length||!cell||!m||!chat.hidden||!folkChat.hidden)return null;
 return inspectableAt(m,cell,passageThreshold(activeRoom));
}
function reportInspection(text,title){
 closeChat();closeFolk();
 note.textContent=text;live.textContent=text;
 inspection.show(text,{title:title||undefined});
}
function examine(fromMarker=false){
 const spot=nearbyInspection();
 if(!spot)return;
 const result=useHomeSpot(activeRoom,spot,homeLife,tone);
 if(result?.tone==='day'&&tone==='night'){const d=nextDay(gameState);result.message+=`（${d}日目）`;}
 if(result?.tone)setTone(result.tone);
 if(result){refreshHome();needsPaint=true;}
 if(result?.sound)homeSounds.play(result.sound);
 if(result?.decor){m=withDecor(m,homeLife.decor);mountSpots();}
 if(fromMarker===true)(document.body.dataset.phoneMode==='on'?$('#phone-use'):inspectButton).focus({preventScroll:true});
 reportInspection(result?.message??spot.note,spot.label);
 if(fromMarker===true)$('#inspect-bubble button').focus({preventScroll:true});
 showExamineMarker(null);
}
inspectButton.addEventListener('click',examine);
function marketAt(){return !loading&&!segment&&m?marketAction(m,cell,marketState):null;}
function useMarket(){
 const a=marketAt();
 if(a?.kind==='wrap'&&!a.disabled){
  const bill=checkout(gameState,[...marketState.picked]);
  if(!bill.ok){if(bill.message)reportInspection(bill.message,'お会計');return;}
  applyMarketAction(marketState,a);
  reportInspection(bill.message+' 持ち物に入れた。','お会計');needsPaint=true;heroMotion.trigger('cheer');refreshExtras();return;
 }
 const result=applyMarketAction(marketState,a);
 if(!result.changed)return;
 reportInspection(result.message,'買いものかご');needsPaint=true;
 if(marketState.wrapped)heroMotion.trigger('cheer');
 refreshExtras();
}
function roadAt(){return !riding&&!loading&&!segment&&roadsideAt(m,cell);}
function closeBus(){timeTable.hidden=true;roadState.timetable=false;stationCard.hidden=true;}
function selectRide(to){busBound=to;busRequested=false;}
function goShortcut(slug){
 if(riding||loading)return false;
 if(slug==='bus'&&activeRoom!=='bus')selectRide(['station','mall-food','mall-style','mall-books'].includes(activeRoom)?'town':'station');
 switchRoom(slug);
}
async function ride(to){
 if(riding||loading||!((activeRoom==='town'&&to==='station'&&roadAt()?.id==='bus-stop')||(activeRoom==='station'&&to==='town'&&doorAt()?.room==='town')))return;
 selectRide(to);closeBus();closeChat();clearHeld();queue=[];destination=null;spotTarget=null;talkTarget=null;riding=true;
 picker.setDisabled(true);document.body.dataset.bus='boarding';
 $('#journey-text').textContent=arrivalLabel()+'行きのバスに乗った。';journey.hidden=false;
 try{
  await Promise.all([new Promise(resolve=>setTimeout(resolve,reduce.matches?0:420)),getRoom('bus')]);
  await switchRoom('bus',{fresh:true});
  if(activeRoom==='bus'){document.body.dataset.bus='aboard';live.textContent=arrivalLabel()+'行き。車内を歩いて、降り口へ。';}
  else delete document.body.dataset.bus;
 }catch{delete document.body.dataset.bus;live.textContent='バスの車内を読み込めませんでした。';}
 finally{riding=false;journey.hidden=true;picker.setDisabled(false);refreshExtras();}
}
async function leaveBus(){
 if(riding||loading||activeRoom!=='bus'||doorAt()?.id!=='alight')return;
 const to=busBound, label=arrivalLabel();
 document.body.dataset.bus='alighting';
 await switchRoom(to,{fresh:true,arrive:arrivingAt(to,'bus'),walkThrough:true});
 if(activeRoom===to){document.body.dataset.bus='arrived';live.textContent=label+'に着いた。';}
}
// 暮らしのしぐさ (life-actions.js): soak, wash, drink, eat... one button, held ones toggle off
const wornNow=()=>wornIn(activeRoom,outfitFor(activeRoom)==='casual'&&casualVisitor?'casual':'work');
function lifeHere(){
 if(loading||riding||!m)return null;
 if(life.act)return life.act;
 return segment?null:lifeAt(activeRoom,m,cell,{worn:wornNow(),seated:seated(),coat:homeLife.coat,holding:{ramune:roadState.cider&&activeRoom==='town'}});
}
function useLife(){
 const a=lifeHere();if(!a)return;
 const stopping=life.act&&life.act.id===a.id&&(life.act.hold||life.act.exit!=null);
 let bill=null;
 if(!stopping&&!life.act){bill=payForLife(gameState,a.id);if(!bill.ok){reportInspection(bill.message,a.label);return;}}
 const text=stopping?stopLife(life,life.act.exit!=null?null:performance.now()):startLife(life,a,performance.now());
 const extra=!stopping&&a.kind==='milk'?milkLine(afterglow,performance.now()):'';
 if(text)reportInspection((bill?.message?bill.message+' ':'')+text+(extra?' '+extra:''),a.label);
 if(life.act)document.body.dataset.life=life.act.id;else delete document.body.dataset.life;
 needsPaint=true;
}
lifeButton.addEventListener('click',useLife);
function funAt(){return !riding&&!loading&&!segment&&facilityAt(m,cell);}
function useFun(){
 const p=funAt();let text=useFacility(funState,p,performance.now());if(!text)return;
 if(activeRoom==='bus'&&p.place.id==='stop-button'){if(!busRequested)chimeProp({id:'bell'});busRequested=true;document.body.dataset.bus='requested';text='ピンポン。次は、'+arrivalLabel()+'。降り口へどうぞ。';}
 if(p.id!=='station')reportInspection(text,p.label);else {note.textContent=text;live.textContent=text;}
 needsPaint=true;document.body.dataset.facility=p.id;
 if(p.id==='station'){
  $('#station-rows').replaceChildren(...stationBoard.map(row=>{
   const tr=document.createElement('tr');
   row.forEach((label,i)=>{const el=document.createElement(i===0?'th':'td');if(i===0)el.scope='row';el.textContent=label;tr.append(el);});return tr;
  }));
  stationCard.hidden=false;$('#station-close').focus({preventScroll:true});
 }
}
function useRoad(){
 const p=roadAt(),now=performance.now();
 if(p?.id==='vending'&&now-roadState.vendAt>=900){const bill=payVending(gameState);if(!bill.ok){reportInspection(bill.message,p.label);return;}}
 const text=roadmapAction(roadState,p,now);
 if(!text)return;
 live.textContent=text;note.textContent=text;needsPaint=true;
 if(p.id==='bus-stop'){
  busRows.replaceChildren(...busStops.map(([route,...times])=>{
   const tr=document.createElement('tr'),th=document.createElement('th'),td=document.createElement('td');
   th.scope='row';th.textContent=route;td.textContent=times.join('　');tr.append(th,td);return tr;
  }));
  timeTable.hidden=false;$('#bus-close').focus({preventScroll:true});
 }else{reportInspection(text,p?.label??'自動販売機');heroMotion.trigger('cheer');document.body.dataset.road='vending';}
}
function watchAfterglow(){
 const now=performance.now();
 if(life.act&&lifeSeen?.start!==life.act.start)lifeSeen={a:life.act,start:life.act.start,wall:now};
 else if(!life.act&&lifeSeen){
  const seen=lifeSeen;lifeSeen=null;
  const glow=lifeEnded(afterglow,seen.a,now-seen.wall,now);
  if(glow)reportInspection(glow.line,glow.kind==='calm'?'ととのう':glow.kind==='warm'?'湯上がり':'サウナの順番');
 }
 const label=glowLabel(afterglow,now);
 if(glowChip.textContent!==label){glowChip.textContent=label;renderToday();}
 glowChip.hidden=!label;
 if(label)glowChip.dataset.glow=glowCalm(afterglow,now)?'calm':glowWarm(afterglow,now)?'warm':'step';
 if(glowWarm(afterglow,now)&&!reduce.matches)needsPaint=true;
}
function refreshHome(){
 renderWallet();
 document.body.dataset.coat=outfitFor(activeRoom)==='casual'?homeLife.coat:'bathwear';
}
function refreshExtras(){
 refreshFolk();
 const found=nearbyInspection();inspectButton.hidden=!found;
 if(found){const label=homeActionLabel(activeRoom,found,homeLife)??'しらべる';if(inspectButton.textContent!==label)inspectButton.textContent=label;}

 refreshPhoto();
 refreshErrandProp();
 refreshPassage();
 refreshYuzuAction();
 const e=neighborhoodEventAt();
 eventButton.hidden=!e;
 if(e&&eventButton.textContent!==e.label)eventButton.textContent=e.label;
 busStrip.hidden=activeRoom!=='bus';if(!busStrip.hidden){const t=arrivalLabel()+' 行き'+(busRequested?' ／ 降車ボタン 点灯':'');if(busStrip.textContent!==t)busStrip.textContent=t;}
 const visible=activeRoom==='market',p=marketAt(),d=doorAt(),k=marketBasket(marketState),road=roadAt(),fun=funAt();
 funButton.hidden=!fun;if(fun&&funButton.textContent!==fun.label)funButton.textContent=fun.label;
 const la=lifeHere();lifeButton.hidden=!la;if(la){const t=lifeLabel(life,la);if(lifeButton.textContent!==t)lifeButton.textContent=t;}
 roadButton.hidden=!road;if(road&&roadButton.textContent!==road.label)roadButton.textContent=road.label;
 toriiButton.hidden=!(activeRoom==='town'&&toriiNear(m,cell));
 basketPanel.hidden=!(visible||(k.wrapped&&['town','entry'].includes(activeRoom)));marketButton.hidden=!p;marketButton.disabled=!p||p.disabled;
 if(basketText.textContent!==k.label)basketText.textContent=k.label;
 if(p&&marketButton.textContent!==p.label)marketButton.textContent=p.label;
 if(basketPanel.dataset.count!==String(k.count))basketPanel.dataset.count=String(k.count);
 basketPanel.dataset.wrapped=String(k.wrapped);
 doorButton.hidden=!d;
 if(d&&doorButton.textContent!==doorLabel(d))doorButton.textContent=doorLabel(d);
}
function neighborhoodEventAt(){return loading||riding||segment||queue.length||!m?null:eventNear(activeRoom,cell,m);}
eventButton.addEventListener('click',()=>{
 const e=neighborhoodEventAt();if(!e)return;
 const text=playNeighborhoodEvent(events,e,performance.now());
 if(!text)return;
 reportInspection(text,e.label);needsPaint=true;
 document.body.dataset.neighborhoodEvent=e.id??activeRoom;
});
function propAt(){return !loading&&!segment&&nearProp(activeRoom,cell,m);}
function useProp(){
 const p=propAt();if(!p)return;
 const text=activateProp(propState,p,performance.now());
 if(!text)return;
 chimeProp(p);
 reportInspection(text,propLabel(propState,p));
 document.body.dataset.prop=p.id;needsPaint=true;
}
function wardrobeHere(){return !loading&&!segment&&wardrobeAt(activeRoom,cell,m);}
function useWardrobe(){
 if(!wardrobeHere())return;
 const text=toggleWardrobe();
 reportInspection(text,'着替え');heroMotion.reset();needsPaint=true;
}
function refreshProps(){
 const w=!!wardrobeHere();wardrobeButton.hidden=!w;
 if(w&&wardrobeButton.textContent!==wardrobeLabel())wardrobeButton.textContent=wardrobeLabel();
 const p=propAt(),candidate=PROPS[activeRoom];
 propButton.hidden=!candidate;propButton.disabled=!p;
 const name=propLabel(propState,p??candidate);
 if(propButton.textContent!==name)propButton.textContent=name;
 for(const b of gestureButtons){
  const id=b.dataset.gesture;
  b.hidden=id==='dab'?(outfitFor(activeRoom)==='casual'||isTop(activeRoom)):isTop(activeRoom)&&id!=='skip';
  b.disabled=reduce.matches||((!!segment||queue.length>0)&&id!=='skip');
 }
}

function touchWater(){
 const w=waterAt();if(!w)return;
 waterPulses.push({id:w.id,at:performance.now()});heroMotion.trigger('cheer');
 document.body.dataset.touched=w.id;
 reportInspection('湯面に、輪がひとつ、ふたつ。','湯面');
}
function clean(){clearHeld();}
// A key or pad press that lands mid-step is kept and walked once the tile ends.
const controls=createWalkControls({moving:()=>Boolean(segment)});
function clearHeld(){controls.clear();}
function press(id,dir){if(controls.press(id,dir)&&!wading(life))step(dir);} // in the tub the frame loop wades instead
let lastHeld=null;
function walkHeld(dirs){
 const pick=pickHeldDirection(m,cell,dirs,d=>!isSide(activeRoom)||d==='left'||d==='right',{last:lastHeld});
 if(!pick)return false;
 if(pick.slide&&isBathCollisionRoom(activeRoom)){
  const want=dirs.at(-1);face=want;
  if(automaticCrossing(want))return true;
 }
 step(pick.dir);lastHeld=pick.dir;
 if(pick.face&&segment)face=pick.face; // a diagonal keeps looking the way of the newest key
 return true;
}
function mountSpots(){
 buttons.clear();$('#spots').replaceChildren();
 for(const spot of m.spots){
  const b=document.createElement('button');b.type='button';b.dataset.spot=spot.id;b.textContent=spot.label;
  b.addEventListener('click',()=>{if(isBathCollisionRoom(activeRoom)&&same(spot.at,cell)&&automaticCrossing(face,true))return;if(!isBathCollisionRoom(activeRoom)&&spot.room&&same(spot.at,cell)&&leaveHere(exitDirection(m,spot)))return;choose(spot.at,spot);});$('#spots').append(b);buttons.set(spot.id,b);
 }
}
// Press and hold on the floor: after a beat, the hero keeps walking toward the pointer.
const STEER_DELAY=230;
let steer=null;
function pointerCell(clientX,clientY){
 if(!P||!m)return null;
 const box=canvas.getBoundingClientRect();
 const pointer=stageToWorld(currentStage(),(clientX-box.left)*canvas.width/box.width,(clientY-box.top)*canvas.height/box.height);
 if(!pointer)return null;
 const [u,v]=P.floor(pointer[0]/W,(isSide(activeRoom)?xy(cell)[1]:pointer[1])/H);
 if(!Number.isFinite(u)||!Number.isFinite(v))return null;
 const cu=Math.min(.999,Math.max(0,u)),cv=Math.min(.999,Math.max(0,v));
 return nearWalkable(m,pathFrom(),cu*m.cols,cv*m.rows);
}
function steerWalk(){
 if(!steer||riding||loading||!m||steer.room!==activeRoom)return false;
 if(!steer.on){
  if(performance.now()-steer.since<STEER_DELAY)return false;
  steer.on=true;closeChat();closeFolk();inspection.close();closeBus();
 }
 const to=pointerCell(steer.x,steer.y);
 if(!to||same(to,cell))return false;
 const path=route(m,cell,to);
 if(!path?.length)return false;
 queue=[];destination=to;spotTarget=null;talkTarget=null;
 start(path[0]);document.body.dataset.moving='true';
 return Boolean(segment);
}
function bind(){
 const mapPicker=$('#map-shortcuts');
 document.addEventListener('pointerdown',e=>{if(mapPicker.open&&!mapPicker.contains(e.target)&&document.body.dataset.phoneMode!=='on')mapPicker.open=false;});

 for(const b of timeButtons)b.addEventListener('click',()=>setTone(b.dataset.time));
 action.addEventListener('click',touchWater);
 propButton.addEventListener('click',useProp);wardrobeButton.addEventListener('click',useWardrobe);
 doorButton.addEventListener('click',goDoor);marketButton.addEventListener('click',useMarket);roadButton.addEventListener('click',useRoad);
 mountToriiGate(toriiButton,{stage:$('#stage'),state:gameState,clean,blessing(){const b=bathBlessing(afterglow,performance.now());if(b)spendGlow(afterglow);return b;},night:()=>tone==='night',onReturn({cleared,rank,record,night}={}){const paid=cleared?reward(gameState,night?'urasekai.night-clear':'urasekai.first-clear'):null;const best=record?.better?`ランク${rank}、自己ベスト！ `:'';if(paid||best)reportInspection(best+(paid?.line??''),'お稲荷さん');needsPaint=true;canvas.focus?.({preventScroll:true});}});
 $('#bus-close').addEventListener('click',()=>{closeBus();if(!roadButton.hidden)roadButton.focus({preventScroll:true});});
 busButton.addEventListener('click',()=>ride('station'));funButton.addEventListener('click',useFun);
 $('#station-close').addEventListener('click',()=>{closeBus();if(!funButton.hidden)funButton.focus({preventScroll:true});});
 for(const b of gestureButtons)b.addEventListener('click',()=>gesture(b.dataset.gesture));
 window.addEventListener('keydown',e=>{
  if(document.body.dataset.urasekai||riding||loading||!m||e.altKey||e.ctrlKey||e.metaKey||e.target instanceof HTMLButtonElement&&e.key===' ')return;
  const k=e.key,dir=keyDirection(k);
  if(k==='Escape'){closeOverlay();return;}
  const typing=e.target instanceof HTMLElement&&(e.target.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName));
  if(typing)return;
  const onControl=e.target instanceof HTMLButtonElement||e.target instanceof HTMLAnchorElement||e.target instanceof HTMLElement&&e.target.tagName==='SUMMARY';
  if((k.toLowerCase()==='e'||(!onControl&&(k===' '||k==='Enter')))&&!e.repeat){if(primaryAction())e.preventDefault();return;}
  if(k.toLowerCase()==='m'&&!e.repeat){const map=$('#map-shortcuts');map.open=!map.open;if(map.open)map.querySelector('[aria-selected=true]')?.focus({preventScroll:true});return;}
  if(/^[1-5]$/.test(k)&&!e.repeat){const b=document.querySelector('#hero-actions [data-gesture="'+['wave','bow','stretch','dab','skip'][k-1]+'"]');if(b&&!b.hidden&&!b.disabled)b.click();return;}
  if(!dir||(isSide(activeRoom)&&dir!=='left'&&dir!=='right'))return;e.preventDefault();
  press(e.code,dir);
 });
 window.addEventListener('keyup',e=>controls.release(e.code));
 window.addEventListener('blur',clean);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)clean();});
 for(const b of document.querySelectorAll('[data-dir]')){
  const dir=b.dataset.dir;
  b.addEventListener('pointerdown',e=>{if(e.button>0||loading||!m)return;e.preventDefault();b.setPointerCapture(e.pointerId);press('p'+e.pointerId,dir);});
  for(const ev of ['pointerup','pointercancel','lostpointercapture'])b.addEventListener(ev,e=>controls.release('p'+e.pointerId));
  b.addEventListener('click',e=>{if(e.detail===0&&!segment)step(dir);});
 }
 let down=null;
 canvas.addEventListener('pointerdown',e=>{
  down=[e.clientX,e.clientY,activeRoom,e.pointerId];
  if(e.button>0)return;
  steer={id:e.pointerId,x:e.clientX,y:e.clientY,since:performance.now(),on:false,room:activeRoom,touch:e.pointerType==='touch'};
  if(!steer.touch)try{canvas.setPointerCapture(e.pointerId);}catch{}
 });
 canvas.addEventListener('pointermove',e=>{
  if(steer?.id===e.pointerId){steer.x=e.clientX;steer.y=e.clientY;}
  if(e.pointerType!=='mouse'||!P)return;
  hover=[e.clientX,e.clientY];needsPaint=true; // kept in screen space: the camera may move under a still mouse
 });
 canvas.addEventListener('pointerleave',()=>{hover=null;needsPaint=true;});
 canvas.addEventListener('pointercancel',()=>{down=null;steer=null;});
 canvas.addEventListener('lostpointercapture',e=>{if(steer?.id===e.pointerId&&!steer.touch)steer=null;});
 canvas.addEventListener('pointerup',e=>{
  const steered=steer?.id===e.pointerId&&steer.on;if(steer?.id===e.pointerId)steer=null;
  if(steered){down=null;return;}
  if(riding||loading||!P){down=null;return;}
  if(!down||down[2]!==activeRoom||down[3]!==e.pointerId||Math.hypot(e.clientX-down[0],e.clientY-down[1])>(e.pointerType==='touch'?18:11)){down=null;return;}down=null;
  const box=canvas.getBoundingClientRect();
  const pointer=stageToWorld(currentStage(),(e.clientX-box.left)*canvas.width/box.width,(e.clientY-box.top)*canvas.height/box.height);
  if(!pointer)return;
  const [px,py]=pointer;
  if(actor&&actorImage){
   const [ax,ay]=xy(actor.at);
   if(hitsNpc(px-ax,py-ay,actorGeometry(actor))){talkTo();return;}
  }
  {const guest=folkUnder(px,py);if(guest&&approachFolk(guest))return;}
  if(wadeTo(life,px,py,W,H))return; // a tap in the water while soaking wades there
  // a click on a wall or furniture rather than open floor: go and look at the thing clicked
  if(!isSide(activeRoom)){
   const [fu,fv]=P.floor(px/W,py/H),off=!(fu>=0&&fu<1&&fv>=0&&fv<1);
   if((off||!walkable(m,Math.floor(fu*m.cols),Math.floor(fv*m.rows)))&&!m.spots.some(s=>s.hit&&px/W>=s.hit[0]&&py/H>=s.hit[1]&&px/W<=s.hit[2]&&py/H<=s.hit[3])){
    const thing=objectAt(m,px,py,{xy,threshold:passageThreshold(activeRoom)});
    if(thing){choose(thing.at,thing,null,{look:true});return;}
   }
  }
  if(isBathCollisionRoom(activeRoom)){
   const tap=bathTapTarget({map:m,room:activeRoom,rooms,floor:P.floor,cell,x:px/W,y:py/H});
   if(tap?.cross)automaticCrossing(face,true);
   else if(tap)choose(tap.to,tap.spot);
   return;
  }
  const adjusted=activeRoom==='hallway'&&!!(furniture?.thresholds&&furniturePlates?.thresholds);
  const gate=m.spots.find(s=>{const hit=activeRoom==='office'?officePhoneHit(s,!!(furniture?.phoneDesk&&furniturePlates?.phoneDesk)):activeRoom==='bus'?busStopHit(s,!!(furniture?.stopControl&&furniturePlates?.stopControl)):hallwayCurtainHit(s,adjusted);return hit&&px/W>=hit[0]&&py/H>=hit[1]&&px/W<=hit[2]&&py/H<=hit[3];});
  if(gate){if(doorAt()===gate)goDoor();else if(funAt()?.place===gate&&same(gate.at,cell))useFun();else if(activeRoom==='home'&&nearbyInspection()===gate)examine();else choose(gate.at,gate);return;}
  const [u,v]=P.floor(px/W,(isSide(activeRoom)?xy(cell)[1]:py)/H);
  if(u<-.025||u>1.025||v<-.03||v>1.04)return;
  const to=activeRoom==='home'?bathFloorTarget(m,u,v):nearWalkable(m,pathFrom(),u*m.cols,v*m.rows);
  if(to)choose(to,m.spots.find(s=>same(s.at,to))??null);
 });
}
function paintHomeLane(){
 const spot=m.spots.find(s=>s.id==='home-lane');
 if(!spot)return;
 const [x,y]=xy(spot.at),dark=tone==='night';
 g.save();g.translate(x,y);
 g.fillStyle='#231c2055';ellipse(0,3,37,8);g.fill();
 g.fillStyle=dark?'#444c38':'#666847';g.fillRect(-22,-28,5,31);g.fillRect(17,-28,5,31);
 g.fillStyle=dark?'#3e5145':'#63775a';g.strokeStyle=dark?'#9baca0':'#d8cfab';g.lineWidth=1.8;
 g.beginPath();g.roundRect(-42,-51,84,28,5);g.fill();g.stroke();
 g.fillStyle='#fff1d7';g.font='bold 15px sans-serif';g.textAlign='center';g.fillText('住宅 ↓',0,-32);
 g.restore();
}
function ellipse(x,y,rx,ry){
 g.beginPath();g.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),0,0,Math.PI*2);
}
function polygon(points){
 g.beginPath();for(let i=0;i<points.length;i++)g[i?'lineTo':'moveTo'](points[i][0]*W,points[i][1]*H);g.closePath();
}
function waterFX(ms){
 waterPulses=waterPulses.filter(a=>ms-a.at<1350);
 const t=ambientClock/1000;
 for(const w of m.water){
  g.save();polygon(w.edge);g.clip();
  const main=w.id==='large'||activeRoom==='outdoor',cx=w.center[0]*W,cy=w.center[1]*H;
  const xs=w.edge.map(p=>p[0]),ys=w.edge.map(p=>p[1]);
  const bath=sceneFor(activeRoom)==='bath'&&!blenderRooms.has(activeRoom); // painted-plate constants
  const span=bath?(main?330:137):Math.max(100,(Math.max(...xs)-Math.min(...xs))*W*.68);
  const depth=bath?(main?124:35):Math.max(35,(Math.max(...ys)-Math.min(...ys))*H*.72);
  for(let i=0;i<(main?32:14);i++){
   const x=cx-span*.44+(i*73)%span+Math.sin(t*1.36+i)*7,y=cy-depth*.39+(i*31)%depth;
   const alpha=.075+.145*(1+Math.sin(t*2.17+i*.86))/2;
   g.strokeStyle='rgba(255,242,201,'+alpha+')';g.lineWidth=1.25+(i%3)*.35;
   g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+9,y-3,x+13+(i%7),y-.1);g.stroke();
  }
  for(let j=0;j<3;j++){
   const age=(t*.42+j/3)%1;
   g.strokeStyle='rgba(255,244,211,'+((1-age)*.23)+')';g.lineWidth=1.5;
   ellipse(cx,cy,8+age*(main?59:36),3+age*(main?21:13));g.stroke();
  }
  for(const item of waterPulses.filter(x=>x.id===w.id)){
   const q=reduce.matches?.45:(ms-item.at)/1350;
   g.strokeStyle='rgba(255,247,219,'+((1-q)*.83)+')';g.lineWidth=2.8-q*1.7;
   ellipse(cx+34,cy+5,8+(main?85:63)*q,4+21*q);g.stroke();
   g.strokeStyle='rgba(247,243,212,'+((1-q)*.54)+')';g.lineWidth=1.25;
   ellipse(cx+34,cy+5,3+(main?69:49)*q,3+16*q);g.stroke();
  }
  g.restore();
  if(ambientEver)for(let i=0;i<4;i++){
   const q=(t*.19+i*.25)%1,x=cx+(i-1.2)*29+Math.sin(q*5+i)*13,y=cy-15-q*58;
   const glow=g.createRadialGradient(x,y,1,x,y,13+q*19);
   glow.addColorStop(0,'rgba(249,240,214,'+(Math.sin(Math.PI*q)*.084)+')');glow.addColorStop(1,'rgba(249,240,214,0)');
   g.fillStyle=glow;ellipse(x,y,21+q*13,12+q*8);g.fill();
  }
 }
}
function person(px,py,depth,ms){
 const ride=thresholdHero?.abs?thresholdHero:null;
 if(!ride){paintPerson(px,py,depth,ms);paintHeroGlow(px,py,depth,ms);return;}
 if(ride.alpha<=0)return;
 g.save();
 if(ride.clip!=null){g.beginPath();g.rect(-1e5,-1e5,3e5,ride.clip+1e5);g.clip();}
 g.globalAlpha*=ride.alpha;
 try{paintPerson(px,py,depth,ms);}finally{g.restore();}
}
let loadedCoat=null;
function paintHeroGlow(px,py,depth,ms){
 const now=performance.now();
 if(!glowWarm(afterglow,now)||isTop(activeRoom))return;
 paintGlow(g,px,py,inGameAtlasSize(depth),ms,{calm:glowCalm(afterglow,now),reduced:reduce.matches});
}
function paintPerson(px,py,depth,ms){
 if(isTop(activeRoom)&&topVisitor){paintTopVisitor(g,topVisitor,heroMotion.pose(),{x:px,y:py,face,night:tone==='night'});return;}
 const centered=document.body.dataset.camera==='center';
 const size=inGameAtlasSize(depth);
 if(centered)depth=.5;
 if(!seated()&&life.act?.kind!=='soak'){ // no floor shadow while sitting on a stool or in the water
 const shadow=g.createRadialGradient(px,py+1,1,px,py+2,30+depth*9);
  shadow.addColorStop(0,'rgba(62,39,31,.5)');shadow.addColorStop(1,'rgba(65,44,36,0)');
  g.fillStyle=shadow;ellipse(px,py+2,31+depth*9,9+depth*3);g.fill();
 }
 const pose=thresholdHero?.pose??heroMotion.pose();
 if(document.body.dataset.gesture!==pose.state)document.body.dataset.gesture=pose.state;
 const seat=seated();
 if((document.body.dataset.seated??'')!==(seat?.id??''))seat?document.body.dataset.seated=seat.id:delete document.body.dataset.seated;
 const opts={x:px,y:py,size,face:seat?.face??face,night:tone==='night'};
 const worn=wornIn(activeRoom,outfitFor(activeRoom)==='casual'&&casualVisitor?'casual':'work');
 if(document.body.dataset.worn!==worn)document.body.dataset.worn=worn;
 if(paintLifeHero(g,life,ms,{...opts,size,worn,coat:homeLife.coat}))return;
 // dot's raincoat and pajamas have their own frames; the coats use the pack and the atlas
 const dressed=worn==='casual'?outfitFrame(homeLife.coat,pose,opts.face,{seated:!!seat}):null;
 if(dressed&&loadedCoat!==homeLife.coat){loadedCoat=homeLife.coat;preloadKeys(outfitKeys(loadedCoat));}
 const pf=dressed?null:packFrame(worn,pose,opts.face,{seated:!!seat,side:!(worn==='casual'&&homeLife.coat==='teal')});
 if(!(dressed&&drawPack(g,dressed.key,{...opts,pose,flip:dressed.flip}))&&!(pf&&drawPack(g,pf.key,{...opts,pose,flip:pf.flip}))){ // pack frames (sitting, towel) fall back to the atlas while loading
  if(worn!=='casual')drawVisitorPose(g,visitor,pose,opts);else drawCasual(g,(homeLife.coat==='teal'&&tealVisitor)||casualVisitor,pose,opts);
 }
 paintLifeOverlay(g,life,ms,{x:px,y:py,size});
 if(marketState.wrapped&&['market','town','entry'].includes(activeRoom))paintBag(px,py,size);
 else if(roadState.cider&&activeRoom==='town')paintRamune(g,px,py,size,face);
}
function paintBag(x,y,size){
 const m=size/150, side=face==='left'?-1:1;
 g.save();g.translate(x+side*size*.28,y-size*.22);g.scale(m,m);
 g.strokeStyle='#9b6541';g.lineWidth=2;g.beginPath();g.moveTo(-4,0);g.quadraticCurveTo(-5,-12,2,-9);g.quadraticCurveTo(6,-7,5,0);g.stroke();
 const c=g.createLinearGradient(-8,0,8,14);c.addColorStop(0,'#f4d2a0');c.addColorStop(1,'#af7347');
 g.fillStyle=c;g.strokeStyle='#825538';g.beginPath();g.moveTo(-8,-1);g.lineTo(8,0);g.lineTo(7,15);g.lineTo(-6,16);g.closePath();g.fill();g.stroke();g.restore();
}
function paintErrandFind(){
 if(activeRoom!=='bus'||!errands.nextAt({room:'bus',spot:'window'}))return;
 const windowSpot=m.spots.find(s=>s.id==='window');
 if(!windowSpot)return;
 const [x,y]=xy(windowSpot.at),scale=1/camera.current.zoom;
 g.save();g.translate(x-20*scale,y-9*scale);g.scale(scale,scale);g.rotate(-.24);
 g.fillStyle='#2e43568a';ellipse(0,7,32,6);g.fill();
 g.strokeStyle='#c69c72';g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(13,1);g.lineTo(25,1);g.quadraticCurveTo(37,1,33,-8);g.quadraticCurveTo(30,-12,27,-8);g.stroke();
 g.fillStyle='#587f9c';g.strokeStyle='#253d54';g.lineWidth=1.7;g.beginPath();g.moveTo(-32,3);g.quadraticCurveTo(-4,-12,17,-5);g.lineTo(18,4);g.quadraticCurveTo(-2,7,-32,3);g.fill();g.stroke();
 g.strokeStyle='#bad9e3';g.beginPath();g.moveTo(-13,2);g.lineTo(4,-2);g.stroke();g.restore();
}
function foreground(y){
 if(sceneFor(activeRoom)!=='bath'||blenderRooms.has(activeRoom)){ // Blender rooms ship their own occluders
  for(const poly of (m.occluders??[])){
   if(y<poly.below*H)continue;
   g.save();polygon(poly.edge);g.clip();g.drawImage(room,0,0,W,H);g.restore();
  }
  return;
 }
 if(y<H*.675)return;
 // The actual photographed posts and low sill occlude the atlas, not an opaque artificial bar.
 for(const edge of [
  [[.047,.785],[.356,.785],[.357,.712],[.371,.687],[.39,.687],[.393,.861],[.044,.861]],
  [[.601,.861],[.604,.684],[.628,.684],[.639,.708],[.638,.782],[.948,.778],[.946,.864]],
  [[.386,.715],[.607,.714],[.604,.742],[.388,.742]]
 ]){
   g.save();polygon(edge);g.clip();g.drawImage(room,0,0,W,H);g.restore();
 }
}
function inGameAtlasSize(depth){
 return playerAtlasSize({centered:document.body.dataset.camera==='center',zoom:camera.current.zoom,side:isSide(activeRoom),lab:!!LAB_MODES[activeRoom],depth});
}
function actorGeometry(who){
 return npcGeometry(who.id,inGameAtlasSize(who.at[1]/Math.max(1,m.rows-1)));
}
function drawNpc(who,sprite,ms){
 const [x,y]=xy(who.at),shape=actorGeometry(who);
 const near=beside(who,cell),t=ambientClock/1000;
 const pose=castPose(who,t,{active:ambientMotion&&!reduce.matches,close:near,greeting:who.id==='keeper'?-Infinity:greetingAt});
 const action=motionFor(who.id,ms);
 // dot's idle / talk / nod cells carry their own breath and nod, so the drawn squash is dropped
 const anim=npcAnim(who.id),since=(t-greetingAt)*1000;
 // dot's gesture cells (prop in hand) play once at the gesture's start, in place of the drawn prop
 const gestureMs=action&&anim.actions?.gesture?action.p*action.spec.duration*1000:null;
 const cellNow=anim.ready?npcCell(anim.actions,ambientClock,{since,talking:!chat.hidden&&document.body.dataset.speaker===who.id,gesture:gestureMs}):null;
 const drawnProp=!(anim.ready&&anim.actions?.gesture);
 const lean=(cellNow?0:pose.lean)+(drawnProp?action?.lean??0:0), breathe=(cellNow?1:pose.breathe)+(drawnProp?action?.compress??0:0);
 if(cellNow&&(cellNow.state!=='idle'||since<TALK_MS+1000))needsPaint=true;
 const r=(shape.right-shape.left)*.47;
 const sh=g.createRadialGradient(x,y,1,x,y,r);
 sh.addColorStop(0,'#4d302685');sh.addColorStop(1,'#4d302600');
 g.fillStyle=sh;ellipse(x,y+2,r,r*.33);g.fill();
 g.save();g.translate(x,y);g.rotate(lean);g.scale(1,breathe);
 const dark=tone==='night';
 if(cellNow){const [sx,sy,sw,sh]=cellNow.rect;g.drawImage(dark?tinted(anim.img):anim.img,sx,sy,sw,sh,shape.drawX,shape.drawY,shape.width,shape.height);}
 else g.drawImage(dark?tinted(sprite):sprite,shape.drawX,shape.drawY,shape.width,shape.height);
 if(drawnProp){if(dark)g.filter=NIGHT;paintGestureProp(g,action,{scale:shape.visible/200});}g.restore();
 if(near||talkTarget===who){
  g.save();g.fillStyle='#fff3da';g.strokeStyle='#65422c';g.lineWidth=1.7;
  const bubbleY=y-shape.visible*breathe-13;
  ellipse(x,bubbleY,14,8);g.fill();g.stroke();
  for(const i of [-1,0,1]){g.fillStyle='#754b34';ellipse(x+i*5,bubbleY,1.16,1.16);g.fill();}
  g.restore();
 }
}
function folkFoot(guest){
 const [x,y]=xy(guest.cell);
 if(!guest.walk)return [x,y];
 const [tx,ty]=xy(guest.walk.to),q=Math.min(1,guest.walk.time/guest.walk.duration);
 return [lerp(x,tx,q),lerp(y,ty,q)];
}
function paintFolk(guest,x,y,ms){
 const size=inGameAtlasSize(.5);
 const radius=size*.21;
 const sh=g.createRadialGradient(x,y+1,0,x,y+1,radius);
 sh.addColorStop(0,'#46302366');sh.addColorStop(1,'#46302300');
 g.fillStyle=sh;ellipse(x,y+1,radius,radius*.36);g.fill();
 const gesture=motionFor(guest.bio.id,ms,{walking:!!guest.walk,onlyManual:true,rest:guest.gestureAt});
 drawTownfolk(g,folkArt,guest.bio.look,{x,y,size,face:guest.facing,night:tone==='night',moving:!!guest.walk,gait:guest.gait,lean:gesture?.lean??0,compress:gesture?.compress??0,who:guest.bio.id,ms,gesture});
 if(drawFolkProp(g,folkArt,guest.bio.look,gesture,{x,y,size,face:guest.facing,night:tone==='night',who:guest.bio.id}))return;
 g.save();g.translate(x,y);if(tone==='night')g.filter=NIGHT; // drawn shapes, only in the rare no-sprite fallback
 paintGestureProp(g,gesture,{scale:size/220,flip:guest.facing==='left'?-1:1});g.restore();
}
// Mouse over a person: their name floats above them, so the town has faces you can learn.
let hover=null,hoverName='';
function hoveredPerson(){
 if(!hover||!m||loading)return null;
 const box=canvas.getBoundingClientRect();
 const world=stageToWorld(currentStage(),(hover[0]-box.left)*canvas.width/box.width,(hover[1]-box.top)*canvas.height/box.height);
 if(!world)return null;
 const [px,py]=world;
 if(actor&&actorImage){
  const [ax,ay]=xy(actor.at),shape=actorGeometry(actor);
  if(hitsNpc(px-ax,py-ay,shape))return {name:actor.name,x:ax,y:ay-shape.visible-26};
 }
 const guest=folkUnder(px,py);
 if(guest){const [gx,gy]=folkFoot(guest),size=inGameAtlasSize(.5);return {name:guest.bio.name,x:gx,y:gy-size*.86};}
 return null;
}
function paintHoverName(){
 const who=hoveredPerson();
 const name=who?.name??'';
 if(name!==hoverName){hoverName=name;canvas.style.cursor=name?'pointer':'';}
 if(!who)return;
 const z=1/camera.current.zoom;
 g.save();g.translate(who.x,who.y);g.scale(z,z);
 g.font='700 15px system-ui,sans-serif';g.textAlign='center';g.textBaseline='middle';
 const w=g.measureText(who.name).width+20;
 g.fillStyle='rgba(42,28,26,.84)';g.strokeStyle='#f0c49c';g.lineWidth=1.2;
 g.beginPath();g.roundRect(-w/2,-14,w,28,14);g.fill();g.stroke();
 g.fillStyle='#fff4e5';g.fillText(who.name,0,1);g.restore();
}
// The town swings' sway (a hanging rock from the Blender export), so creaks land on its turning points.
let swingRock=null;
function swingSway(t){
 if(activeRoom!=='town')return null;
 if(!swingRock||swingRock.room!==m){
  const [sx,sy]=xy([45.5,20]),u=sx/W,v=sy/H;
  const rocks=(blenderAmbient.town?.rocks??[]).filter(r=>r[6]&&u>=r[0]&&u<=r[0]+r[2]&&v>=r[1]-.05&&v<=r[1]+r[3]+.05);
  swingRock={room:m,phase:rocks[0]?.[5]??0};
 }
 return {t,phase:swingRock.phase};
}
function currentStage(){
 return stageFrame(camera.current,{worldWidth:W,worldHeight:H,viewWidth:VIEW_W,viewHeight:VIEW_H,portrait:document.body.dataset.phoneMode==='on',
  centered:document.body.dataset.camera==='center'&&!LAB_MODES[activeRoom],foot:playerFoot()});
}
function updateInspectMarker(){
 const spot=inspection.isOpen()?null:nearbyInspection();
 if(!spot||doorAt()){showExamineMarker(null);return;}
 const c=currentStage(),depth=cell[1]/Math.max(1,m.rows-1);
 const anchor=overheadAnchor(playerFoot(),{size:inGameAtlasSize(depth),zoom:c.zoom,lift:heroMotion.pose().lift,top:isTop(activeRoom)&&!!topVisitor});
 showExamineMarker(spot,homeActionLabel(activeRoom,spot,homeLife)??'しらべる',markerPosition(c,anchor));
}
function render(ms){
 const c=currentStage();
 if(canvas.width!==c.width||canvas.height!==c.height){
  canvas.width=c.width;canvas.height=c.height;canvas.style.aspectRatio=c.width+'/'+c.height;
 }
 g.save();
 if(c.top||c.left){
  g.fillStyle=tone==='night'?'#211e28':'#362923';g.fillRect(0,0,c.width,c.height);
  g.beginPath();g.rect(c.left,c.top,c.viewW,c.viewH);g.clip();
 }
 g.translate(c.left,c.top);g.scale(c.zoom,c.zoom);g.translate(-c.x,-c.y);
 g.drawImage(room,0,0,W,H);
 paintDoors(g,activeRoom);
 const t=ambientClock/1000;
 const bellAnchor=activeRoom==='entry'?entryBellAnchor({adjusted:!!(furniture?.counter&&furniturePlates?.counter)}):null;
 if(activeRoom==='bus'&&ambientMotion&&!reduce.matches&&!busRequested)paintBusPanes(g,busPanes,t);
 if(ambientEver){
  paintSurface(g,surfaceLayer,t);
  if(groveLayer)paintGrove(g,groveLayer,t);
  if(ambientLayer)paintAmbient(g,ambientLayer,W,H,t,tone==='night',activeRoom==='bus'&&busRequested);
 }
 if(ambientMotion&&!reduce.matches){
  const options={night:tone==='night',bellAnchor},scene=sceneFor(activeRoom);
  // These painters glow at coordinates measured on the old painted plates. Blender rooms
  // only keep the ones that read their positions from the Blender export.
  const blender=blenderRooms.has(activeRoom);
  if(!blender||BLENDER_LIFE.has(scene))paintBathLife(g,scene,W,H,t,options);
  if(!blender){
   paintRoadLife(g,scene,W,H,t,options);
   paintCenterLife(g,scene,W,H,t,options);
   paintNeighborhoodAmbient(g,scene,W,H,t,options.night);
  }
 }
 paintProps(g,propState,activeRoom,W,H,ms,{night:tone==='night',reduced:reduce.matches,plate:room,bellAnchor,tagAnchor:activeRoom==='changing'?changingTagAnchor(!!(furniture?.basketRack&&furniturePlates?.basketRack)):null,teaAnchor:activeRoom==='lounge'?loungeTeaAnchor(!!(furniture?.teaStand&&furniturePlates?.teaStand)):null});
 if(activeRoom==='town'){if(!blenderRooms.has('town'))paintBusSign(g,tone==='night');paintVendor(g,roadState,townVendAnchor(furniture?.vendor,m.spots.find(s=>s.id==='vending')?.fixture),ms,{reduced:reduce.matches});}
 paintFacility(g,funState,m,ms,reduce.matches,blenderRooms.has(activeRoom)?null:activeRoom==='reuse'?reuseRadioAnchor(furniture?.radio):activeRoom==='office'?officePhoneAnchor(furniture?.phoneDesk):activeRoom==='mall-books'?mallBookAnchor(furniture?.bookTable):activeRoom==='bus'?busStopAnchor(furniture?.stopControl):null);
 waterFX(ms);
 paintFlow(g,sceneFor(activeRoom),m,W,H,ambientClock/1000,tapOn);
 if(season)paintYuzuSeason(g,activeRoom,m,W,H,{t,night:tone==='night',motion:ambientMotion&&!reduce.matches,counts:yuzuCounts});
 paintNeighborhoodEvents(g,events,m,ms,{night:tone==='night',reduced:reduce.matches||!ambientMotion,
  postcardAnchor:hallwayPostcardAnchor(activeRoom==='hallway'&&!!(furniture?.postcards&&furniturePlates?.postcards))});
 if(activeRoom==='lanes'&&!blenderRooms.has('lanes'))paintHomeLane();
 paintErrandFind();
 const [baseX,baseY]=playerFoot();
 const x=thresholdHero?.abs?thresholdHero.abs[0]:baseX+(thresholdHero?.x??0),y=thresholdHero?.abs?thresholdHero.abs[1]:baseY+(thresholdHero?.y??0);
 let z=thresholdHero?.abs?thresholdHero.depth:cell[1]/Math.max(1,m.rows-1);
 if(segment&&!thresholdHero?.abs){
  const q=Math.min(1,segment.t/STEP_MS);
  z=lerp(z,segment.to[1]/Math.max(1,m.rows-1),q);
 }
 if(destination&&segment){
  const [tx,ty]=xy(destination);
  g.strokeStyle='rgba(251,231,179,.8)';g.lineWidth=1.8;ellipse(tx,ty,12,5);g.stroke();
 }
 const painters=[];
 if(actor&&actorImage)painters.push([xy(actor.at)[1],()=>drawNpc(actor,actorImage,ms)]);
 const seatNow=seated();
 for(const s of seatsFor(activeRoom))painters.push([s.foot[1]-.5,()=>paintSeat(g,activeRoom,s)]);
 for(const s of propsFor(activeRoom))painters.push([s.foot[1]-.5,()=>paintPropSprite(g,activeRoom,s)]);
 for(const o of objectPainters(g,m,room))painters.push(o); // street objects people can stand behind
 if(activeRoom==='home')painters.push(...decorPainters(g,homeLife.decor,{xy,lit:homeLife.lit,night:tone==='night'}));
 painters.push([seatNow?Math.max(y,seatNow.foot[1]):y,()=>person(x,y,z,ms)]);
 if(crowd&&folkArt)for(const guest of crowd.people){
  const [gx,gy]=folkFoot(guest);painters.push([gy,()=>paintFolk(guest,gx,gy,ms)]);
 }
 const car=activeRoom==='town'?roadside.painter(g,{toPx:xy,night:tone==='night'}):null;if(car)painters.push(car);
 painters.sort((a,b)=>a[0]-b[0]);for(const [,draw] of painters)draw();
 foreground(painters.at(-1)[0]);
 paintHoverName();
 if(blenderRooms.has(activeRoom))paintSteam(g,activeRoom,m,W,H,ambientClock/1000,{night:tone==='night',still:!ambientMotion||reduce.matches});
 g.restore();
}
function frame(ms){
 if(!m||loading){last=ms;requestAnimationFrame(frame);return;}
 const dt=last?Math.min(54,ms-last):0;last=ms;
 if(ambientMotion)ambientClock+=dt;
 const didMove=Boolean(segment);let over=0;
 if(segment){
  segment.t+=dt;walkTick+=dt;
  if(segment.t>=STEP_MS){
   over=carryOver(segment.t);
   cell=segment.to;segment=null;document.body.dataset.cell=cell.join(',');
   if(automaticCrossing()){requestAnimationFrame(frame);return;}
   warmNearbyDoor();
   if(!queue.length&&!controls.active)finished();
  }
 }
 if(!segment&&wading(life)){ // in the tub the keys wade instead of stepping off the grid
  if(wadeLife(life,controls.next(),dt,W,H,ms,xy(cell))==='out')useLife();
  needsPaint=true;
 }
 else if(!segment){
  const input=controls.next();if(!input?.held)lastHeld=null;
  if(input?.tap)step(input.tap);
  else if(input?.held&&walkHeld(input.held)){/* a held key or pad keeps walking */}
  else if(steer&&steerWalk()){/* a held pointer keeps walking toward itself */}
  else if(queue.length)start(queue.shift());
  else if(document.body.dataset.moving==='true')finished();
  if(segment&&over)segment.t=over;
 }
 const crowdMoving=folkArt&&tickCrowd(crowd,dt,{tone,avoid:[cell,segment?.to],paused:reduce.matches||!ambientMotion,chatId:folkChatId??folkTarget,now:ambientClock/1000});
 if(crowd){const trace=crowd.people.map(p=>p.bio.id+':'+p.cell.join(',')+(p.walk?'*':'')).join('|');if(document.body.dataset.townfolk!==trace)document.body.dataset.townfolk=trace;const profiles=crowd.people.map(p=>p.bio.id+':'+folkView(p.facing)).join('|');if(document.body.dataset.folkViews!==profiles)document.body.dataset.folkViews=profiles;}
 if(milkGift&&performance.now()>=milkGift){
  milkGift=null;
  const gift=!segment&&!life.act&&actor?.id==='senpai'&&beside(actor,cell)?lifeGift(wornNow(),homeLife.coat,face):null;
  if(gift){const text=startLife(life,gift,ms);document.body.dataset.life=gift.id;if(text&&chat.hidden){const extra=milkLine(afterglow,performance.now());reportInspection(text+(extra?' '+extra:''),'牛乳を飲む');}needsPaint=true;}
 }
 const ended=tickLife(life,ms);
 watchAfterglow();
 if(ended){needsPaint=true;delete document.body.dataset.life;if(ended.id==='ramune'){roadState.cider=false;refreshExtras();}}
 heroMotion.update(dt,{moving:Boolean(segment),reduced:reduce.matches,active:ambientMotion&&outfitFor(activeRoom)==='bathwear'});
 refreshProps();refreshExtras();action.disabled=!waterAt();tapButton.hidden=!nearTap();
 if(actor&&actorImage)talkButton.disabled=loading;
 phone.update();dock.update();
 const cameraWasMoving=camera.moving;
 const cam=camera.update(...playerFoot(),dt,{reduced:reduce.matches,face});
 const carMoving=roadside.update(dt,{room:activeRoom,hero:cell,toPx:xy,view:{x:cam.x,w:VIEW_W/cam.zoom},moving:ambientMotion&&!reduce.matches,
  people:[cell,segment?.to,...(crowd?.people??[]).flatMap(p=>[p.cell,p.walk?.to])].filter(Boolean),swing:swingSway(ambientClock/1000)});
 const carTrace=roadside.car?roadside.car.at.map(v=>v.toFixed(1)).join(','):'';if((document.body.dataset.roadsideCar??'')!==carTrace)document.body.dataset.roadsideCar=carTrace;
 if(document.body.dataset.face!==face)document.body.dataset.face=face;
 const cameraKey=[cam.x.toFixed(2),cam.y.toFixed(2),cam.zoom].join(',');if(document.body.dataset.cameraView!==cameraKey)document.body.dataset.cameraView=cameraKey;
 updateInspectMarker();
 const isManual=!!manualGesture&&ms/1000-manualGesture.start<gestures[manualGesture.id].duration;
 if(manualGesture&&!isManual)manualGesture=null;
 const poseStatus=isManual?manualGesture.id:'';
 if(document.body.dataset.gestureReplay!==poseStatus)document.body.dataset.gestureReplay=poseStatus;
 const manualChanged=isManual||wasManualGesture;
 wasManualGesture=isManual;
 const propMoving=manualChanged||facilityMoving(funState,activeRoom,ms)||propsAnimating(propState,activeRoom,ms)||(ambientMotion&&!reduce.matches&&neighborhoodEventMoving(events,activeRoom,ms))||(activeRoom==='town'&&roadsideMoving(roadState,ms));
 if(needsPaint||doorMoving()||didMove||crowdMoving||carMoving||segment||camera.moving||cameraWasMoving||waterPulses.length||heroMotion.animating||lifeActive(life)||propMoving||propWasAnimating||(ambientMotion&&ms-lastDraw>=32)){
   render(ms);lastDraw=ms;needsPaint=false;
 }
 propWasAnimating=propMoving;requestAnimationFrame(frame);
}
const OPPOSITE={up:'down',down:'up',left:'right',right:'left'};
function landingDirection(arrive=null){
 const [x,y]=cell,cx=(m.cols-1)*.5,cy=(m.rows-1)*.5;
 // step away from the door you came through, when that way is open; in the bath rooms you
 // land a tile inside it, so the door is found by the id you arrived through
 // (only a real door or a spot that says which way it leads: an arrival mat in a shop is neither)
 const door=m.spots.find(s=>same(s.at,cell)&&(s.room||s.hit))??m.spots.find(s=>s.id===arrive&&(s.room||s.hit||s.out||bathThresholdDirection(activeRoom,s.id)));
 const out=door&&(bathThresholdDirection(activeRoom,door.id)??doorDirection(door));
 const back=out&&OPPOSITE[out];
 if(back&&!same(door.at,cell))return back; // already a step inside: walk on in, away from it
 if(back&&canTraverse(m,cell,[x+deltas[back][0],y+deltas[back][1]]))return back;
 return Object.entries(deltas)
  .filter(([,d])=>canTraverse(m,cell,[x+d[0],y+d[1]]))
  .sort(([,a],[,b])=>((b[0]-a[0])*(cx-x)/m.cols+(b[1]-a[1])*(cy-y)/m.rows))[0]?.[0]??'down';
}
function paintThreshold(phase,progress,dir){
 const [x,y]=cell,[dx,dy]=deltas[dir]??[0,1];
 const [px,py]=xy(cell),[tx,ty]=xy([x+dx,y+dy]);
 const span=Math.max(1,Math.hypot(tx-px,ty-py)),distance=Math.min(31,span*.58);
 const state=passagePose(phase,progress);
 thresholdHero={x:(tx-px)/span*distance*state.travel,y:(ty-py)/span*distance*state.travel,pose:state.pose};
 render(performance.now());
}
async function switchRoom(input,{arrive=null,fresh=false,walkThrough=false}={}){
 const slug=requested(input),wanted=rooms[slug];
 if(slug===activeRoom&&!loading)return;
 const ticket=++requestId;
 if(activeRoom&&!loading)positions.set(positionKey(activeRoom),[...cell]);
 loading=true;showExamineMarker(null);closeBus();closeChat();closeFolk();inspection.close();manualGesture=null;clearHeld();queue=[];segment=null;destination=null;spotTarget=null;talkTarget=null;
 const loader=$('#loading'),phoneOn=document.body.dataset.phoneMode==='on';
 const move=Boolean(activeRoom&&room&&!riding);
 const physical=move&&walkThrough&&!reduce.matches;
 const door=move&&walkThrough&&m?.spots.find(s=>same(s.at,cell)&&hasSlidingDoor(activeRoom,s.id));
 const rideSpot=physical&&m?.spots.find(s=>same(s.at,cell)&&rideFor(activeRoom,s.id));
 const rideOut=rideSpot?rideFor(activeRoom,rideSpot.id):null;
 if(rideOut){
  face='up';needsPaint=true;
  await playRide(rideOut,{onFrame:q=>{thresholdHero=rideHero(rideOut,q);render(performance.now());}});
  if(ticket!==requestId)return;
 }
 if(door){face=faceToward(door)??'up';await slideDoor(activeRoom,door.id,{scene:sceneFor(activeRoom),tone,reduced:reduce.matches,onFrame:()=>render(performance.now())});if(ticket!==requestId)return;}
 const transition=move?threshold.transition(thresholdStyle(activeRoom,slug,walkThrough)):null;
 loader.hidden=Boolean(activeRoom);loader.textContent=wanted.label+'を準備中…';
 if(physical&&phoneOn&&window.scrollY>0)window.scrollTo({top:0,behavior:'instant'});
 document.body.dataset.ready='loading';
 try{
  const [assets]=await Promise.all([getRoom(slug),transition?.out(physical&&!rideOut?q=>paintThreshold('out',q,face):null)]);
  const [map,art,sprite,fixturesLoaded]=assets;
  if(ticket!==requestId)return;
  const nextProjector=projector(map.projection);
  actor=sprite?cast[sceneFor(slug)]??null:null;actorImage=sprite;greetingAt=-Infinity;
  m=withCast(map,actor);if(slug==='home'){m=withDecor(m,homeLife.decor);preloadDecor();}P=nextProjector;[W,H]=plateSize(map);rawRoom=art;activeRoom=slug;clearDoors();preloadDoors(slug);preloadSeats(slug);preloadObjects(map);enterRoom(slug);preloadPack('');
  furniturePlates=fixturesLoaded;furniture=null;
  if(scaleProfiles[slug]){
   if(!furnitureStates.has(slug))furnitureStates.set(slug,createScaleSettings(slug));
   furniture=furnitureStates.get(slug);document.body.dataset.furniture=fixtureMask(furniture);
  }else delete document.body.dataset.furniture;
  updateScalePanel(slug,furniturePlates,furniture);
  crowd=null;delete document.body.dataset.townfolk;delete document.body.dataset.folkViews;
  if(townfolk[slug]){
   if(!crowds.has(slug)){
    const scale=walkCameraFor(slug).zoom;
    const measured=([cx,cy])=>{
     const [u,v]=nextProjector.screen((cx+.5)/map.cols,(cy+.5)/map.rows);
     return [u*W*scale,v*H*scale];
    };
    crowds.set(slug,createCrowd(m,slug,{point:measured}));
   }
   crowd=crowds.get(slug);ensureParts();
  }
  talkButton.hidden=!actor;talkButton.disabled=false;
  if(actor){talkButton.textContent=actor.name+'と話す';document.body.dataset.npc=actor.id;}else delete document.body.dataset.npc;
  chooseLayers();
  const arrival=bathLanding(m,slug,arrive)??m.spots.find(s=>s.id===arrive)?.at;
  const pos=positions.get(positionKey(slug));cell=arrival&&walkable(m,...arrival)?arrival:!fresh&&pos&&walkable(m,...pos)?pos:m.spawn;
  const lab=LAB_MODES[slug];overview=false;resetView(slug);
  document.body.dataset.lab=String(Boolean(lab));document.body.dataset.side=String(isSide(slug));testCard.hidden=!lab;
  if(lab){$('#test-mode').textContent=lab.code+' · '+lab.label;$('#test-note').textContent=lab.hint;}
  face=isSide(slug)?'right':'down';waterPulses=[];walkTick=0;heroMotion.reset();life.act=null;delete document.body.dataset.life;propWasAnimating=false;delete document.body.dataset.prop;delete document.body.dataset.facility;
  mountSpots();
  const landmark=m.spots.find(s=>same(s.at,cell));
  if(landmark)describe(landmark);else finished();
  action.hidden=!m.water.length;tapButton.hidden=!nearTap();$('#map-download').href=wanted.map;
  picker.setActive(slug);
  if(!LAB_MODES[slug])placeBanner(wanted.label,{group:AREA_GROUPS.find(a=>a.rooms.some(([id])=>id===slug))?.label??'',tone});
  people.setRoom(slug);
  delete document.body.dataset.neighborhoodEvent;
  if(slug==='bus'&&!riding)document.body.dataset.bus=busRequested?'requested':'aboard';
  if(slug!=='bus'&&document.body.dataset.bus!=='alighting')delete document.body.dataset.bus;
  document.body.dataset.room=slug;document.body.dataset.outfit=outfitFor(slug);
  if(slug==='town')leaveBathhouse(gameState);
  if(slug==='changing'){const fee=payBath(gameState);if(fee){note.textContent=live.textContent=fee.message;inspection.show(fee.message,{title:'番台'});}}
  refreshHome();
  document.body.dataset.cell=cell.join(',');
  document.body.dataset.moving='false';delete document.body.dataset.destination;delete document.body.dataset.touched;
  const u=new URL(location.href);if(slug==='town')u.searchParams.delete('room');else u.searchParams.set('room',slug);
  if(slug==='bus')u.searchParams.set('bound',busBound);else u.searchParams.delete('bound');
  if(phoneOn&&u.hash==='#area-picker')u.hash='';
  history.replaceState(null,'',u);
  loader.hidden=true;
  if(phoneOn&&window.scrollY>0)window.scrollTo({top:0,behavior:'instant'});
  if(move&&arrive&&hasSlidingDoor(slug,arrive))slideDoor(slug,arrive,{from:1,to:0,dur:420,scene:sceneFor(slug),tone,reduced:reduce.matches,onFrame:()=>{if(activeRoom===slug)render(performance.now());}});
  const rideIn=physical&&arrive?rideFor(slug,arrive):null;
  if(rideIn){face='down';thresholdHero=rideHero(rideIn,1);render(performance.now());}
  else if(physical){face=landingDirection(arrive);paintThreshold('in',0,face);}
  else {thresholdHero=null;render(performance.now());}
  await transition?.in(physical&&!rideIn?q=>paintThreshold('in',q,face):null);
  if(ticket!==requestId)return;
  if(rideIn){
   await playRide(rideIn,{reverse:true,onFrame:q=>{if(activeRoom===slug){thresholdHero=rideHero(rideIn,q);render(performance.now());}}});
   if(ticket!==requestId)return;
  }
  thresholdHero=null;loading=false;document.body.dataset.ready='true';
  refreshProps();refreshExtras();render(performance.now());warmNearbyDoor();
 }catch(e){
  if(ticket!==requestId)return;
  thresholdHero=null;loading=false;document.body.dataset.ready=activeRoom?'true':'error';
  loader.hidden=false;loader.textContent=wanted.label+'を読み込めませんでした。別の部屋を選ぶか、もう一度お試しください。';
  console.error(e);
 }finally{transition?.cancel();}
}
(async()=>{
 try{
  [visitor,casualVisitor,tealVisitor,topVisitor]=await Promise.all([image('./art/visitor.webp'),image('./art/visitor-casual.webp').catch(()=>null),image('./art/visitor-casual-teal.webp').catch(()=>null),image('./art/hero-top.webp').catch(()=>null)]);
  bind();$('#test-reset').addEventListener('click',()=>{
   if(!LAB_MODES[activeRoom]||loading)return;clearHeld();queue=[];segment=null;destination=null;spotTarget=null;talkTarget=null;waterPulses=[];closeChat();
   cell=m.spawn;face=isSide(activeRoom)?'right':'down';heroMotion.reset();resetView(activeRoom);finished();needsPaint=true;
  });for(const b of roomButtons)b.disabled=false;
  ambientButton.disabled=false;
  for(const b of timeButtons)b.disabled=false;
  setTone(tone);updateSeason();
  await switchRoom(new URL(location.href).searchParams.get('room'));
  requestAnimationFrame(frame);
 }catch(e){$('#loading').textContent='湯客を読み込めません。ページを再読み込みしてください。';document.body.dataset.ready='error';console.error(e);}
})();
