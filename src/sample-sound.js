// A small player for one folder of dot's Ogg samples (a manifest.json listing them).
// It follows the BGM switch like the street sounds: nothing loads or plays until it is on.
// Manifests name the attack point cueMs or attack_ms; a sound starts from there so the
// attack lands on the frame that cues it. Loop points: loopStartSample / loopEndSample.
export function createSamples(base){
 const s={ctx:null,on:false,buf:{},master:null};
 function load(){
  const C=globalThis.AudioContext??globalThis.webkitAudioContext;if(!C)return;
  s.ctx=new C();s.master=s.ctx.createGain();s.master.gain.value=.8;s.master.connect(s.ctx.destination);
  fetch(base+'manifest.json').then(r=>r.json()).then(j=>{
   const rate=j.sampleRate??j.sample_rate??44100;
   return Promise.all(j.sounds.map(async x=>{
    const data=await (await fetch(base+x.file)).arrayBuffer();
    s.buf[x.id]={b:await s.ctx.decodeAudioData(data),cue:(x.cueMs??x.attack_ms??0)/1000,
     loop:x.loop?[(x.loopStartSample??0)/rate,(x.loopEndSample??0)/rate]:null};
   }));
  }).catch(()=>{/* everything works without sound */});
 }
 return {
  setEnabled(on){s.on=Boolean(on);if(s.on){if(!s.ctx)load();s.ctx?.resume?.().catch(()=>{});}},
  get on(){return s.on;},
  // Returns the source (stop() it for a loop), or null when off or not loaded yet.
  play(id){
   const b=s.buf[id];if(!s.on||!s.ctx||!b)return null;
   const src=s.ctx.createBufferSource();src.buffer=b.b;
   if(b.loop){src.loop=true;src.loopStart=b.loop[0];if(b.loop[1]>b.loop[0])src.loopEnd=b.loop[1];src.start();}
   else src.start(0,b.cue);
   src.connect(s.master);return src;
  }
 };
}
