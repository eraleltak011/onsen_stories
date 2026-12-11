// 裏世界の傘: the umbrellas the hero can carry through the torii. The first is the navy one
// borrowed from the rack in front of the bathhouse; the others are bought at the リユース店
// (井上さん) and change how the umbrella fights. Saved as flags: gear.umbrella.<id> = owned,
// gear.umbrella = the one in hand.
//   reach  x the swing's reach      spirit  x the gauge gained per hit
//   heavy  +1 damage on the swings that already hit for 2 or more (the third swing, the lunge, the counter)
export const UMBRELLAS=Object.freeze([
 {id:'navy',name:'紺の番傘',price:0,note:'銭湯前の傘立てから借りてきた傘。手になじむ。',mods:{}},
 {id:'vermilion',name:'朱の番傘',price:800,note:'骨が長くて、払いが少し遠くまで届く。',mods:{reach:1.18}},
 {id:'janome',name:'藍の蛇の目',price:1200,note:'開くと風をよく受ける。傘ゲージがたまりやすい。',mods:{spirit:1.6}},
 {id:'bamboo',name:'竹骨の太傘',price:2000,note:'重いけれど丈夫。三段目と突きが、もう一段強い。',mods:{heavy:1}}
].map(u=>Object.freeze(u)));
export const umbrellaById=id=>UMBRELLAS.find(u=>u.id===id)??null;
export const owns=(state,id)=>id==='navy'||state.flags.has('gear.umbrella.'+id);
export function equipped(state){
 const id=state.flags.get('gear.umbrella');
 return umbrellaById(id)&&owns(state,id)?umbrellaById(id):UMBRELLAS[0];
}
/** Buy (if needed) and take it in hand. */
export function chooseUmbrella(state,id){
 const u=umbrellaById(id);if(!u)return {ok:false,message:''};
 if(owns(state,id)){
  if(id==='navy')state.flags.clear('gear.umbrella');else state.flags.set('gear.umbrella',id);
  return {ok:true,message:u.name+'を持っていくことにした。'};
 }
 if(!state.wallet.canAfford(u.price))return {ok:false,message:'「'+u.name+'は'+u.price.toLocaleString('ja-JP')+'円。また今度ね」'};
 state.batch(()=>{if(!state.wallet.spend(u.price,'umbrella:'+id))return false;state.flags.set('gear.umbrella.'+id,true);state.flags.set('gear.umbrella',id);});
 return {ok:true,bought:true,message:'「大事に使ってね」'+u.name+'を買った。'};
}
/** What combat.js reads. */
export function gearMods(state){const u=equipped(state);return {...u.mods,id:u.id,name:u.name};}
