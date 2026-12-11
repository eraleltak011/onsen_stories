import {test} from 'node:test';
import assert from 'node:assert/strict';
import {drawFolkProp,drawTownfolk} from '../src/townfolk-art.js';
import {townfolk} from '../src/townfolk.js';

// Record the parts and the canvas matrix at draw time without loading images.
function recorder(){
 let [a,b,c,d,e,f]=[1,0,0,1,0,0];
 const stack=[],calls=[];
 return {
  calls,globalAlpha:1,
  save(){stack.push([a,b,c,d,e,f,this.globalAlpha]);},
  restore(){[a,b,c,d,e,f,this.globalAlpha]=stack.pop();},
  translate(x,y){e+=a*x+c*y;f+=b*x+d*y;},
  scale(x,y){a*=x;b*=x;c*=y;d*=y;},
  rotate(t){const co=Math.cos(t),si=Math.sin(t);[a,b,c,d]=[a*co+c*si,b*co+d*si,c*co-a*si,d*co-b*si];},
  drawImage(id,...args){calls.push({id,args,a,b,c,d,e,f});},
 };
}
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-8,`${a} ≠ ${b}`);
const at=(m,x,y)=>[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f];

test('mob head and body use the same proportions in idle, walking sheets and walking fallback',()=>{
 const recipes=[...townfolk.town,...townfolk.market];
 for(const {look} of recipes)for(const [face,view] of [['down','front'],['up','back'],['right','right'],['left','right']]){
  const profile=view==='right', mirror=face==='left'?-1:1;
  const name=profile?'side-skin-'+look.skin:'skin-'+look.skin;
  const walkKey=`walk-${look.wear}-${view}`;
  const matrices=[];
  for(const mode of ['idle','atlas','fallback']){
   const g=recorder();
   const art=new Proxy({}, {get:(_,id)=>id===walkKey&&mode==='fallback'?null:id});
   drawTownfolk(g,art,look,{x:45,y:96,size:220,face,moving:mode!=='idle',gait:0});
   const head=g.calls.find(c=>c.id===name);
   const body=g.calls.find(c=>c.id===(mode==='atlas'?walkKey:profile?'side-wear-'+look.wear:`wear-${look.wear}-${look.skin}`));
   assert.ok(head&&body);
   const [floorX,floorY]=at(body,80,214);
   near(floorX,45);near(floorY,96);
   const [crownX,crownY]=at(head,80,14);
   near(crownX,45);near(crownY,96-200);
   assert.ok(head.a*mirror>body.a*mirror&&head.d>1&&body.d<1);
   matrices.push([head.a,head.d,body.a,body.d]);
  }
  assert.deepEqual(matrices,[matrices[0],matrices[0],matrices[0]]);
 }
});

test('held prop and matching fingers keep one aligned grip when mirrored',()=>{
 const look=townfolk.town[0].look;
 const prop='gp-shopping-bag', fingers=prop+'-fingers-'+look.skin;
 const grip=[];
 for(const face of ['right','left']){
  const g=recorder();
  const pose={spec:{prop:'bag',x:26,y:-60},alpha:1,dx:6,dy:-4,turn:.17};
  assert.equal(drawFolkProp(g,{[prop]:prop,[fingers]:fingers},look,pose,{x:100,y:200,size:110,face}),true);
  assert.deepEqual(g.calls.map(c=>c.id),[prop,fingers]);
  const [layer,over]=g.calls;
  assert.deepEqual(layer.args,[-32,-35]);assert.deepEqual(over.args,layer.args);
  assert.deepEqual(at(layer,0,0),at(over,0,0));
  near(Math.hypot(layer.a,layer.b),.5);
  grip.push(at(layer,0,0));
 }
 near(grip[0][0]+grip[1][0],200);near(grip[0][1],grip[1][1]);
});
