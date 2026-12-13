async function yard(){
'use strict';
window.mailStage(74,'Fitting the keycaps…');
const T=THREE,K=await loadKit(T),G=optics(K),{items,all,stamp}=makeCatalog(K);
const {CAT,models,figureGeo,geometry,copy,width,depth,topOf,turn,joint,crossPlan,ports,sound,note,clamp,lerp}=K;
const orderedNums=Object.keys(CAT),nextModel=window.LandingRanks,PI=Math.PI,Q=PI/2,wrap=t=>Math.atan2(Math.sin(t),Math.cos(t)),snap=(x,w)=>Math.round(x-w/2)+w/2;
const $=id=>document.getElementById(id),now=()=>performance.now(),abs=Math.abs,round=Math.round,cos=Math.cos,sin=Math.sin,dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const cat=a=>a?.name?models[a.name].cat:'brick',person=a=>cat(a)==='person',vehicle=a=>['land','sea','air'].includes(cat(a)),loose=a=>cat(a)==='component',label=a=>items[a?.name||a?.n]?.label||'Stud';
const measure=a=>a.name?SIZES[a.name]:[width(a),CAT[a.n].h*.4,depth(a)];
const top=a=>a.name?(a.y||0)+measure(a)[1]/.4:topOf(a);
const rot=(x,z,a)=>[x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)];
function size(b){let [w,h,d]=measure(b);return b.name?[abs(cos(b.a))*w+abs(sin(b.a))*d,h,abs(sin(b.a))*w+abs(cos(b.a))*d]:[w,h,d]}
function bounds(list){
 let l=Infinity,r=-l,t=l,b=r,y=l,h=r;
 for(let a of list){let [w,dy,d]=size(a);l=Math.min(l,a.x-w/2);r=Math.max(r,a.x+w/2);t=Math.min(t,a.z-d/2);b=Math.max(b,a.z+d/2);y=Math.min(y,a.y);h=Math.max(h,a.y+dy/.4)}
 return {l,r,t,b,x:(l+r)/2,z:(t+b)/2,y,h,w:r-l,d:b-t}
}
const pieces=ls=>ls.filter(a=>!a.name),limit=(x,z,mode=S.mode)=>mode==='type'?Math.max(abs(x)-150,abs(z)-170,Math.min(17.7-abs(x),14.3-abs(z))):mode==='up'?coast(x,z):mode==='pad'?Math.max(abs(x)-22,abs(z)-18):Math.max(abs(x)-34,abs(z)-22,abs(x)+abs(z)-50);
const baseCol=(x,z,pad)=>pad?151:abs(z-4)<7?72:abs(z-4)<8?71:limit(x,z,'yard')>-3?19:z<-6||z>13?326:151;
let S,sel=[],old=[],next=[],activeSite=null,drag=null,ride=null,walk=null,flying=[],puffs=[],trail=[],shiver=0,cacheDirty=true,draw=true,tool='pick',aim=null,glow=null,motor=null;
let pins=[],custom=[],showMix=false,wide=false,section='Mix',facet=[],query='',starMode=false,multiple=false,stretch=false,paused=false;
let active=[],cursor=0,dropPlan=null,keys={},pedals=new Set(),padMove=null,uid=0,lastToast=0,zoom=1,focus=null,preferLow=matchMedia('(prefers-reduced-motion: reduce)').matches;
let dock='home',dockBefore='',inspect=false,drawer='All',gridDay=true,planView=false,stampId=0;
const scenes={},slot='legomorph-typewriter-01';
let serial=()=>++uid,by=id=>S.objs.find(a=>a.id===id),selected=()=>sel.map(by).filter(Boolean),others=ls=>{let ids=new Set(ls.map(a=>a.id));return S.objs.filter(a=>!ids.has(a.id))};
const pack=a=>!a?[]:a.g?S.objs.filter(b=>a.g===b.g):[a];
function first(mode){
 const out={mode,objs:[],history:[],chosen:0};
 function add(key,x,z,q=0,tint){
    let list=turnSet(items[key].parts,q),g=list.length>1?serial():0;
    for(let b of list){let a={...b,x:b.x+x,z:b.z+z,g,kit:key,id:serial()};if(tint!==undefined)a.name?a.tint=tint:a.c=tint;out.objs.push(a)}
    return out.objs.at(-1).id;
 }
 if(mode==='type'){
   add('Jo',-21,6);add('Alba',21,1);add('bloom',-21,-1);add('3001',22,7,1,4);add('3020',23,9.5,0,14);
 }else if(mode==='up'){scenery(out,add)}else if(mode==='yard'){
   out.chosen=add('Farm tractor',-16,4,3,4);
   add('Floatplane',27,-38,0);
   add('wall',4,4,1);
   add('beacon',-23,-13);add('cottage',-8,-13);
   for(let [x,z] of [[-29,-10],[-16,-16],[0,-14],[5,-16],[26,12],[28,8],[-26,14]])add('3471',x,z,0,288);
   for(let x of [-12,-7,-2])add('bloom',x,-7);
   add('gate',12,-13);add('Town car',21,-10,0,14);
   add('Jo',-7,16);add('Noa',-3,16);
   add('marker',3,13);add('marker',3,-5);add('marker',11,13);
   add('3633',-20,15.5);add('3633',-16,15.5);
   add('Digger',18,14,1);
   add('bloom',-18,17);add('bloom',-23,17);
 }
 return out
}
function turnSet(ls,q=1){
 let b=bounds(ls);return ls.map(a=>{
  let [x,z]=turn(a.x-b.x,a.z-b.z,q);
  return {...a,x,z,...(a.name?{a:wrap(a.a-q*Q)}:{r:(a.r+q)&3})}
 })
}
function persist(){
 try{scenes[S.mode]=S;let safe=scenes;
 if(ride||flying.length){
  let clean=copy(S);
  if(ride?.load)clean.objs.push(...ride.load.list);
  for(let a of clean.objs)if(a.alt)a.alt=0;
  for(let f of flying){let o={...f.b,y:0};if(o.n){o.x=snap(o.x,width(o));o.z=snap(o.z,depth(o))}if(limit(o.x,o.z)<0)clean.objs.push(o)}
  safe={...scenes,[S.mode]:clean}
 }
 localStorage.setItem(slot,JSON.stringify({mode:S.mode,uid,scenes:safe,pins,custom}))}catch{}
}
function init(){
 let d;try{d=JSON.parse(localStorage.getItem(slot))}catch{}
 if(d?.scenes&&d.scenes[d.mode]?.objs){
  Object.assign(scenes,d.scenes);uid=d.uid;S=scenes.type||first('type');pins=d.pins||[];custom=d.custom||[];for(let m of custom){items[m.key]=m;all.push(m)}
 }else S=first('type');
 sel=pack(by(S.chosen)).map(a=>a.id);
}
function snapshot(){
 let s=copy(S);s.chosen=sel[0]||0;return s
}
function record(){latest="world";old.push(snapshot());if(old.length>50)old.shift();next.length=0}
function history(fwd=false){
 if(ride)stopRide(false);walk=null;
 let f=fwd?next:old,b=fwd?old:next;if(!f.length)return;
 b.push(snapshot());S=f.pop();sel=by(S.chosen)?pack(by(S.chosen)).map(a=>a.id):[];
 gliders.clear();sparks=[];flying=[];trail=[];puffs=[];drag=dropPlan=activeSite=aim=null;tool='pick';multiple=false;dock=sel.length?'edit':'home';extras=false;changed();
 if(typeof C!=='undefined'&&C){
   if(sel.length&&!onScreen(by(sel[0])))showSelection();
   else if(!sel.length&&isUp()&&(abs(cam.cx)>76||abs(cam.cz)>54))home();
 }
 say(fwd?'Redone':'Undone');sound('turn')
}
function changed(menu=true){
 stampId++;draw=cacheDirty=true;S.chosen=sel[0]||0;persist();actions();if(menu)tray()
}
function choose(ls,append=false){
 if(append){
   let off=ls.every(a=>sel.includes(a.id));sel=[...new Set(off?sel.filter(k=>!ls.some(a=>a.id===k)):sel.concat(ls.map(a=>a.id)))];
 }else sel=ls.map(a=>a.id);
 tool='pick';activeSite=aim=null;extras=false;dock=sel.length||multiple?'edit':'home';draw=true;actions();if(section==='Fits')tray()
}
function carried(ls){
 let result=ls.slice(),ids=new Set(result.map(a=>a.id));
 if(!ls.some(a=>a.n))return result;
 const blocks=pieces(S.objs);
 for(let i=0;i<result.length;i++){
   const a=result[i];if(!a.n)continue;
   for(let b of blocks)if(!ids.has(b.id)&&joint(a,b)>0){
     let spare=blocks.some(c=>!ids.has(c.id)&&joint(c,b)>0);
     if(!spare)for(let x of pack(b))if(!ids.has(x.id)){result.push(x);ids.add(x.id)}
   }
 }
 return result
}
function submerged(a){return cat(a)==='sea'||cat(a)==='air'||a?.name==='Fish'}
function blocker(a,b){
 const [w,,d]=size(a),[bw,,bd]=size(b);
 return abs(a.x-b.x)<(w+bw)/2-.08&&abs(a.z-b.z)<(d+bd)/2-.08
}
function plan(ls,target,rest=S.objs,stack=true,forced=false){
 let bb=bounds(ls),root=ls[0],sx=ls.find(o=>o.n);
 let dx=sx?snap(target.x-bb.x+sx.x,width(sx))-sx.x:round((target.x-bb.x)*2)/2,
 dz=sx?snap(target.z-bb.z+sx.z,depth(sx))-sx.z:round((target.z-bb.z)*2)/2;
 let group=ls.map(a=>({...a,x:a.x+dx,z:a.z+dz,y:a.y-bb.y}));
 let lift=0,contacts=0,bad=false,blocked=[];
 for(let a of group){
  if(atPress()){
    let [w,,d]=size(a);
    if(abs(a.x)-w/2<17.7&&abs(a.z)-d/2<14.3||abs(a.x)+w/2>150.01||abs(a.z)+d/2>170.01)return null
  }
  if(a.name){
    if(!submerged(a)&&limit(a.x,a.z)>.01||abs(a.x)>(atPress()?150:isUp()?240:58)||abs(a.z)>(atPress()?170:isUp()?185:45))return null;
    if(!atPress()&&cat(a)==='sea'&&limit(a.x,a.z)<0)return null;
  }else if(atPress()?false:isUp()? !archipelago.some(isl=>border(isl.x+abs(a.x-isl.x)+width(a)/2,isl.z+abs(a.z-isl.z)+depth(a)/2,isl)<=.01):limit(abs(a.x)+width(a)/2,abs(a.z)+depth(a)/2)>.01)return null;
  for(let b of rest){
    if(a.n&&b.n&&!crossPlan(a,b))continue;
    if(!a.n||!b.n){if(!blocker(a,b))continue;
      if(!a.n&&(loose(a)||person(a))&&b.n&&stack){lift=Math.max(lift,top(b)-a.y);continue}
      if(b.alt>measure(a)[1]+1)continue;
      if(!forced)return null;continue
    }
    if(!stack)return null;
    lift=Math.max(lift,top(b)-a.y);
    blocked.push([a,b])
  }
 }
 if(lift>75)return null;
 const bottom=group.filter(a=>a.y===0);
 for(let a of group)a.y+=lift;
 if(lift&&sx){
   let ok=false;
   for(const [a,b] of blocked){
    if(a.y!==topOf(b))continue;
    const k=joint(b,a);if(k<0)return null;
    if(k>0){contacts+=k;ok=true}
   }
   if(!ok)return null;
   if(group.length>1&&bottom.some(a=>a.n&&!blocked.some(([p,b])=>a===p&&joint(b,p)>0)))return null
 }
 if(!lift)for(let b of bottom)if(b.n)contacts+=ports(b,'dn').length;
 return {list:group,contacts,lift,bb:bounds(group)}
}
function near(ls,t,rest=S.objs,radius=3,stack=true){
 let p=plan(ls,t,rest,stack);if(p)return p;
 let step=radius>10?1.5:1;
 for(let r=1;r<=radius;r+=step){
  for(let j=0;j<Math.max(8,Math.ceil(5*r));j++){
   let a=j*PI*2/Math.max(8,Math.ceil(5*r)),f=plan(ls,{x:t.x+cos(a)*r,z:t.z+sin(a)*r},rest,stack);
   if(f)return f
  }
 }
 return null
}
function place(plan,key,original=null){
 if(!plan){say('No room here. Try open space.');sound('deny');return false}
 record();let list=plan.list,group=list.length>1?serial():0;
 if(original){
   const keep=others(original);S.objs=keep.concat(list);
 }else{
   list=list.map(a=>({...a,id:serial(),g:group,kit:key||a.kit||a.name||a.n}));
   S.objs.push(...list)
 }
 for(let obj of list)if(person(obj)){delete obj.step;delete obj.task;brains.delete(obj)}
 dock='edit';let a=list[0]; S.history.push(key||a.n||a.name);S.history=S.history.slice(-60);
 choose(list);glow={...plan.bb,t:now()};sound('snap');changed();return true
}
function addEntry(it){
 if(ride)stopRide();walk=null;
 const fromFit=section==='Fits'&&activeSite;let target=activeSite||(atPress()?{x:23,z:-6}:{x:cam.cx,z:cam.cz}),p=fromFit?it.fit:null;
 if(!p&&it.parts[0].name==='Floatplane'&&!activeSite)target=isUp()?{x:77,z:-63}:{x:21,z:-27};
 if(!p&&cat(it.parts[0])==='sea')target={x:0,z:isUp()?65:S.mode==='pad'?23:28};
 p=p||near(it.parts,target,S.objs,activeSite?8:45,!!activeSite);
 if(place(p,it.key)){
   if(!onScreen(p.bb))showSelection();
   say(it.label+' placed. Drag to move.');if(fromFit){if(sel.length===1&&by(sel[0]).n)siteOnTop(sel[0],true);else{section='Kits';tray()}}
 }
}
function duplicate(){
 const ls=carried(selected());if(!ls.length)return;
 let b=bounds(ls),p;
 for(const [x,z] of [[b.w,0],[-b.w,0],[0,b.d],[0,-b.d]]){
   p=plan(ls,{x:b.x+x,z:b.z+z},S.objs,false);if(p)break
 }
 p=p||near(ls,b,S.objs,65,false);if(place(p,ls[0].kit)){say('Copy selected. Drag it anywhere.');if(!onScreen(p.bb))showSelection()}
}
function rotate(){
 if(drag?.list?.length){drag.list=turnSet(drag.list);drag.shift={x:0,z:0};preview(drag,drag.p);return}
 let ls=carried(selected());if(!ls.length)return;
 const bb=bounds(ls),base=turnSet(ls),p=near(base,bb,others(ls),6,bb.y>0)||near(base,bb,others(ls),26,false);
 if(place(p,null,ls)){sound('turn');say('Turned 90°')}
}
function settle(){
 let ls=pieces(S.objs).sort((a,b)=>a.y-b.y);
 for(let a of ls){let h=0;for(let b of ls)if(a!==b&&topOf(b)<=a.y&&crossPlan(a,b))h=Math.max(h,topOf(b));
 if(a.y>h)a.y=h}
 for(let a of S.objs)if(a.name&&a.y>0)a.y=ls.reduce((h,b)=>blocker(a,b)&&top(b)<=a.y?Math.max(h,top(b)):h,0)
}
function erase(){
 if(!sel.length)return;activeSite=null;record();let removed=selected();S.objs=others(removed);for(let a of removed)if(a.rider)dismount(a,false);sel=[];settle();changed();sound('turn')
}
function groupToggle(){
 let ls=selected();if(!ls.length)return;
 let split=ls[0].g&&ls.every(b=>b.g===ls[0].g);record();let id=split?0:serial();
 for(let a of ls){a.g=id;if(split)a.kit=a.name||a.n}
 if(split){sel=[ls[0].id];say('Separated. Drag any brick.')}else say('Joined. Move or copy the whole build.');
 multiple=false;changed()
}
function saveKit(){
 const ls=selected();if(!ls.length)return;
 const id='custom'+serial(),parts=turnSet(ls,0).map(({id,g,kit,...r})=>r),label='My build '+(custom.length+1);
 let m={key:id,label,parts,cat:'Kits',sub:'My builds',tag:'saved',icon:ls[0].name||ls[0].n};
 custom.push(m);items[id]=m;all.push(m);pins.push(id);section='Pinned';showMix=false;starMode=false;query='';$('search').value='';facet=[];if(!wide){dock='pile';sel=[]}changed();say('Saved to Pinned.')
}
function paintIt(){
 let ls=selected();if(!ls.length)return;
 const palette=[4,25,14,2,321,1,272,15,19,70,0,71,288,22,26];
 let at=ls.find(a=>a.name)||ls[0],from=at.name?(at.tint??models[at.name].tint):at.c;
 let to=palette[(palette.indexOf(from)+1)%palette.length];
 record();
 for(let a of ls){if(a.name)a.tint=to;else if(a.c===from)a.c=to}
 changed(false);sound('tick')
}

// The airfield, paddock, lane and orchard are one continuous play surface.
const archipelago=[
 {x:0,z:0,u:76,v:54,cut:14},
 {x:135,z:46,u:24,v:20,cut:12},
 {x:-135,z:-48,u:19,v:17,cut:10},
 {x:-59,z:106,u:16,v:13,cut:9},
 {x:56,z:-113,u:15,v:11,cut:7}
];
const isUp=()=>S.mode==='up';
function border(x,z,is){
 const u=abs(x-is.x),v=abs(z-is.z);
 return Math.max(u-is.u,v-is.v,u+v-is.u-is.v+is.cut)
}
function coast(x,z){
 let m=1000;for(const isl of archipelago)m=Math.min(m,border(x,z,isl));return m
}
function scenery(out,add){
 out.bests={};out.mown=0;out.badges=[];
 const tree=(x,z,n='fir')=>add(n,x,z);
 const cone=(x,z)=>add('marker',x,z);
 // A clear takeoff lane points east. Grass breaks up at both ends.
 add('Floatplane',-27,-38,3);add('lookout',29,-12);add('flightflag',48,-15);
 for(let i of [-60,-40,-20,0,20,40,60])for(let z of [-49,-27])add('stripe',i,z);
 add('Helicopter',60,-7,0,14);
 // Buildings along the back road, with working doors between them.
 add('cottage',-48,-9);add('silo',-30,-11);add('barn',-13,-8);add('Town car',-13,-5,0,14);
 add('Hauler',10,-11,0,1);
 add('side',-36,-2.5);add('side',-60,-5);
 for(let i of [-52,-47,-42])add('bloom',i,-3);
 for(let [x,z] of [[-59,-13],[-40,-15],[-33,-5],[-35,-16],[-65,-11],[-23,-13],[2,-14],[36,-11],[40,-16],[67,-18],[69,-13],[-71,-26],[67,-34],[55,-51],[32,-51],[-49,-51],[-52,-50]])tree(x,z);
 tree(-55,-10,'sunset');tree(5,-6,'sunset');tree(42,-10,'fig');tree(20,-7,'fig');
 add('post',-26,-1);add('post',0,-2);add('post',23,-2);add('post',48,-1);
 add('Noa',-43,0);add('Alba',37,-5);add('Cow',-60,-1,3);
 add('Jo',-27,23);add('Sam',-23,23);
 // A breakable lane on the way to the chequered gantry.
 add('Farm tractor',-39,10,3,4);add('wall',-3,10,1);add('stop',49,10,1);
 for(let i of [-11,5,21,37]){cone(i,1);cone(i,19)}
 for(let x of [10,14,18])add('fire',x,11);
 add('box',26,9);add('box',29,12);
 // Autumn paddock, orchard and leaf run.
 add('Mower',-49,34,3,2);
 for(let [x,z]of [[-64,30],[-61,37],[-54,42],[-46,43],[-36,42],[-28,42],[-17,44],[-10,43],[-59,23],[-47,23],[-39,24],[-34,24]])tree(x,z,x%3?'fig':'sunset');
 for(let i=0;i<35;i++)add('leaf',-41.5+i+((i*7)%3),31.5+((i*23)%6),i%4,[191,25,4,14,70][i%5]);
 add('side',-18,27.5);add('side',-10,27.5);add('side',-2,27.5);
 add('hay',-2,34);add('hay',-2,37);add('hay',2,36);
 // Freight yard and the pier.
 add('Digger',15,32,3);add('bin',25,32);add('box',28,39);
 add('Trailer',40,31,3);add('beacon',61,25);add('pier',52,42);add('Rowboat',57,53,1);add('Ada',54,32);
 for(let [x,z] of [[63,18],[68,22],[59,34],[46,40],[34,42],[6,41]])tree(x,z);
 // Islands visited by plane and boat.
 // The original 305-piece Beacon is directly editable at the western anchorage.
 const groups={};const kitAt=i=>i<122?'shore':i<147?'beacon':i<211?'cottage':i<272?null:i<294?'pier':'launch';
 K.island().forEach((b,i)=>{
   let kit=kitAt(i);
   out.objs.push({...b,kit:kit||b.n,id:serial(),x:b.x-135,z:b.z-48,g:kit&&kit!=='shore'?(groups[kit]??=serial()):0})
 });
 add('Lin',-129,-40);out.objs.at(-1).y=5;
 add('Bo',35,27);add('Mo',-20,17);out.objs.at(-1).job='Keeper';
 add('cottage',135,45);add('Cow',142,51);add('bloom',132,50);
 add('gate',-59,106);add('signal',56,-113);
 for(let i of archipelago.slice(1)){if(i.x===-135)continue;
    tree(i.x-10,i.z-4);tree(i.x+7,i.z-7);tree(i.x+5,i.z-6,'sunset');tree(i.x-8,i.z-8,'fig');
 }
}
function yardCheck(x,z,mode='up'){
 if(mode!=='up')return false;
 return abs(z-10)<8||abs(z+38)<9&&abs(x)<66||abs(abs(x)-60)<6&&z>-38&&z<32||abs(z-32)<5&&x>5&&x<62
}
function placeName(a){
 if(!isUp())return S.mode==='pad'?'Build pad':'Breakwater';
 const {x,z}=a;
 if(x>95&&z<0)return 'East channel';if(z<-72)return 'North buoy';if(z>75)return 'Twin pines';
 if(x>95)return 'Cottage cove';if(x< -95)return 'Beacon Island';
 if(z<-19)return 'Airfield';if(z>19)return x<3?'Orchard':'Ferry dock';
 if(z>1)return 'Farm lane';return x<5?'Up Back':'Control tower'
}

function nextRank(history){
 const m=nextModel,h=history.slice(-16),b=h.at(-1)||'_',a=h.at(-2)||'_';
 const big=m.bi[b]||{},tri=m.tri[a+' '+b]||{},sum=d=>Object.values(d).reduce((x,y)=>x+y,0);
 const u=sum(m.prior)+.1*orderedNums.length,v=sum(big)+8,w=sum(tri)+12;
 let local={},pair={};
 for(let i=1;i<history.length;i++){
  const n=history[i];
  if(history[i-1]===b){
   local[n]=(local[n]||0)+1;
   if(i>1&&history[i-2]===a)pair[n]=(pair[n]||0)+1
  }
 }
 const val=orderedNums.map(n=>{
  const p=((m.prior[n]||0)+.1)/u,bi=((big[n]||0)+8*p)/v,t=((tri[n]||0)+12*bi)/w;
  const z=[Math.log(p),Math.log(bi),Math.log(t),...[1,2,3,4].map(j=>Number(h.at(-j)===n)),
   h.slice(-5).filter(x=>x===n).length,h.filter(x=>x===n).length,+(b===n&&a===b),+(b===n&&a===b&&b===h.at(-3)),
   Math.log1p(local[n]||0),Math.log1p(pair[n]||0),+(a===n&&h.at(-3)===b&&h.at(-4)===a)];
  return {n,score:z.reduce((s,x,j)=>s+x*m.weights[j],0)}
 });
 return val.sort((x,y)=>y.score-x.score)
}

function board(a,v,fresh=false){
 if(!person(a)||!vehicle(v)||v.rider){sound('deny');say('That seat is taken.');return}
 record();walk=null;if(!fresh)S.objs=others([a]);
 const {name,tint,face,hat,pants,coat}=a;
 v.rider={name,tint,face,hat,pants,coat,job:a.job,box:a.box,loadTo:a.loadTo,rounds:a.rounds,paused:a.paused};sel=[v.id];tool='pick';dock='edit';extras=false;sound('snap');changed();say(a.name+' aboard. Ready to move.')
}
function dismount(a,isEdit=true){
 if(!a?.rider)return;
 let rider={...a.rider,x:0,z:0,a:PI,r:0,y:0,g:0,id:serial(),kit:a.rider.name};
 const f=near([rider],{x:a.x,z:a.z},S.objs,70,false);
 if(!f){say('No landing spot nearby.');return false}
 if(isEdit)record();delete a.rider;
 S.objs.push(...f.list);
 if(isEdit){sel=[rider.id];changed();say(rider.name+' is on foot.')}
 return true
}
function passenger(b,ghost){
 let a=b.rider,pose={
 'Town car':[1.81,.6],'Farm tractor':[5.1,4.42],'Tractor & trailer':[5.1,-4.3],'Floatplane':[1.25,-5.9],
 'Rowboat':[1,0],'Scooter':[2.25,1],'Moon buggy':[4.9,-.2],'Helicopter':[1.87,-2.7],
 'Digger':[3.52,1.7],'Mower':[2.9,.9],'Hauler':[3.8,-2.3],'Runabout':[1.58,.48],'Moon truck':[2.1,.35]
 }[b.name]||[measure(b)[1]*.7,0];
 let [x,z]=rot(0,pose[1],b.a);
 return {x:b.x+x,z:b.z+z,y:b.y+((b.alt||0)+pose[0])/.4,r:-b.a/Q,c:15,geo:figureGeo(a,true),ref:b,rider:true,ghost}
}

// Impulse response. Collision volumes are expressed in studs; part heights are in plates.
const mass=a=>({'Farm tractor':9,'Tractor & trailer':12,'Digger':7,'Floatplane':6,'Hauler':6,'Helicopter':4,'Scooter':1.2,'Mower':2.8,'Trailer':4,'Rowboat':2.3})[a.name]||3.5;
const damage=a=>a?.wear||0;
const hulls=new Map();
function hull(a){
 if(hulls.has(a.name))return hulls.get(a.name);
 const [w,h,d]=measure(a);
 let pieces;
 // x, y, z, half-width, half-height, half-length
 if(a.name==='Floatplane')pieces=[[0,2.9,-4,2.25,2.85,10.8],[0,4.6,8,1.6,2.2,6],[0,8,12,.65,2.6,2.7],[0,5.9,11,9.8,.6,2.3],
 ...[-1,1].flatMap(x=>[[7.5*x,2.4,-4,1.9,2.32,7.6],[7.5*x,4.2,-10,3.05,3.1,.54],[6*x,4.9,-4,4.1,.65,3.5],[15*x,4.8,-4,5.02,.5,2.7]])];
 else if(a.name==='Helicopter')pieces=[[0,2,-3,2.1,1.96,5.2],[0,2.4,5,.85,1.2,5.05],[0,5,-2,7.8,.55,.74],[0,5,-2,.73,.55,7.9],[0,5,-2,5.6,.45,5.6]];
 else pieces=[[0,h*.39,0,w*.455,h*.39,d*.47],[0,h*.82,d*.05,w*.34,h*.175,d*.27]];
 hulls.set(a.name,pieces);return pieces
}
function volumes(a,roll=0,pitch=0){
 const c=cos(a.a),s=sin(a.a),u=cos(roll),v=sin(roll),e=cos(pitch),f=sin(pitch),alt=a.y*.4+(a.alt||0);
 return hull(a).map(([x,y,z,w,h,d])=>{
   let ox=x*u-y*v,dy=x*v+y*u,oz=z*e+dy*f;
   return {x:a.x+c*ox+s*oz,z:a.z-s*ox+c*oz,y:alt+dy*e-z*f,w,d,h:h+abs(v)*w+abs(f)*d,c,s}
 })
}
function overlaps(A,B){
 if(abs(A.y-B.y)>A.h+B.h-.02)return false;
 const x=B.x-A.x,z=B.z-A.z,c=abs(A.c*B.c+A.s*B.s),s=abs(A.c*B.s-A.s*B.c);
 return abs(A.c*x-A.s*z)<A.w+c*B.w+s*B.d&&abs(A.s*x+A.c*z)<A.d+s*B.w+c*B.d&&
        abs(B.c*x-B.s*z)<B.w+c*A.w+s*A.d&&abs(B.s*x+B.c*z)<B.d+s*A.w+c*A.d
}
function strikeZone(a,b,boxes){
 let targets;
 if(vehicle(b)||b.name==='Trailer')targets=volumes(b);
 else{const [w,h,d]=size(b);targets=[{x:b.x,z:b.z,y:b.y*.4+h/2,w:w/2,d:d/2,h:h/2,c:1,s:0}]}
 for(let m of boxes)for(let n of targets)if(overlaps(m,n)){
   return {x:clamp(m.x,n.x-n.w,n.x+n.w),z:clamp(m.z,n.z-n.d,n.z+n.d),y:clamp(m.y,n.y-n.h,n.y+n.h)}
 }
}
let gliders=new Map(),sparks=[],noticeAt=0;
function bits(a,at,num){
 if(!vehicle(a)&&a.name!=='Trailer')return;
 let arr=K.recipe({...a,lost:null}),geom=figureGeo({...a,lost:null}),o=geom.anchor,entries=[];
 for(let p of arr){
   if(a.lost?.includes(p.sourceIndex))continue;
   let key=p.n.replace(/\.dat$/,''),it=items[key]||items['@'+key];if(!it)continue;
   let v=new T.Vector3().setFromMatrixPosition(p.m),[x,z]=rot(v.x/20-o.x,v.z/20-o.z,a.a);x+=a.x;z+=a.z;
   let h=-v.y/20-o.y+(a.alt||0)+a.y*.4;
   entries.push({k:p.sourceIndex,it,x,z,h,c:p.c,d:(x-at.x)**2+(z-at.z)**2+(h-at.y)**2})
 }
 entries.sort((a,b)=>a.d-b.d);a.lost??=[];
 for(let b of entries.slice(0,Math.min(num,entries.length-1))){
   let o=copy(b.it.parts[0]);a.lost.push(b.k);
   Object.assign(o,{x:b.x,z:b.z,y:Math.max(.5,b.h/.4),g:0,kit:b.it.key,id:serial(),shed:a.id});
   if(o.n)o.c=b.c;else o.tint=b.c;
   const th=Math.atan2(b.z-a.z,b.x-a.x)+(Math.random()-.5)*2.25,force=4+Math.random()*11;
   flying.push({b:o,vx:cos(th)*force,vz:sin(th)*force,vy:3+Math.random()*10,rot:10*Math.random()-5,t:0,rate:12*Math.random()-6,hit:0,base:o.r*Q})
 }
}
function hurt(a,at,amount){
 if(amount<2||damage(a)>=100)return;
 let prev=damage(a);a.wear=clamp(prev+round(amount),0,100);a.waitFix=9;
 const n=models[a.name].parts.length,scale=Math.min(.38,n>100?.26:.37);
 let count=Math.max(1,round((a.wear-prev)*n*scale*.01));bits(a,at,Math.min(count,18));
 for(let j=0;j<8;j++)sparks.push({x:at.x,z:at.z,y:at.y,vx:Math.random()*14-7,vz:Math.random()*14-7,vy:4+Math.random()*11,t:0});
 stampId++;draw=true;
}
function fixVehicle(a,manual=false){
 if(!damage(a))return;
 if(manual){if(ride)stopRide(false);record()}
 delete a.lost;delete a.wear;delete a.waitFix;
 S.objs=S.objs.filter(b=>b.shed!==a.id);flying=flying.filter(f=>f.b.shed!==a.id);
 gliders.delete(a.id);stampId++;draw=true;sound('snap');
 if(manual){changed();say(a.name+' repaired.')}else{if(sel.includes(a.id))actions();persist()}
}
function rollOut(a,dt){
 for(let [id,r] of gliders){
   const o=by(id);if(!o||o===a||o!==r.body||Math.hypot(r.vx,r.vz)<.12){gliders.delete(id);continue}
   let x=o.x+r.vx*dt,z=o.z+r.vz*dt;
   const sea=surf(o)==='water';
   if((sea?limit(x,z)<.1:limit(x,z)>-1)&&surf(o)!=='air'){r.vx*=-.2;r.vz*=-.2;continue}
   const loss=Math.exp(-dt*(sea?1.35:2.45));
   o.a=wrap(o.a+r.spin*dt);o.x=x;o.z=z;r.vx*=loss;r.vz*=loss;r.spin*=loss;draw=true
 }
 for(let p of sparks){p.x+=p.vx*dt;p.z+=p.vz*dt;p.y+=p.vy*dt;p.vy-=30*dt;p.t+=dt}
 if(sparks.length)sparks=sparks.filter(p=>p.t<.59&&p.y>0)
}
function vehicleHit(a,b,at,speed){
 const r=ride;if(r.hitLock>0)return;
 let dx=b.x-a.x,dz=b.z-a.z,n=Math.hypot(dx,dz)||1;dx/=n;dz/=n;
 let prev=gliders.get(b.id),v=(r.vx-(prev?.vx||0))*dx+(r.vz-(prev?.vz||0))*dz;
 let vertical=r.air?Math.max(0,-r.vy||0):0;
 let closure=Math.max(v,.42*speed)+vertical*.68;
 const ma=mass(a),mb=mass(b),impulse=1.31*Math.max(1,closure)/(1/ma+1/mb);
 const leverage=clamp(((at.x-b.x)*dz-(at.z-b.z)*dx)/Math.max(1,measure(b)[0]),-1.5,1.5);
 gliders.set(b.id,{body:b,vx:(prev?.vx||0)+dx*impulse/mb,vz:(prev?.vz||0)+dz*impulse/mb,spin:leverage*impulse/mb*.26});
 r.vx-=dx*impulse/ma;r.vz-=dz*impulse/ma;r.sp=clamp(-r.vx*sin(a.a)-r.vz*cos(a.a),-speed*.38,speed*.68);
 r.hitLock=.43;r.yawKick=leverage*.85+(leverage>=0?.38:-.38);r.bob=.12;
 if(closure>3){
   hurt(a,at,(closure-2)**1.42*mb/(ma+mb)*1.18);hurt(b,at,(closure-2)**1.42*ma/(ma+mb)*1.22);
   zap(at.x,at.z,closure/16);
   if(animT>noticeAt){say('Impact · '+a.name+' '+damage(a)+'% damaged',1600);noticeAt=animT+820}
 }else note(51,.08,.12,'wood')
 if(r.air&&closure>3)fall(a,r);
}
function fall(a,r){
 r.guide=false;r.stall=true;r.landing=false;r.vy=Math.max(3.5,abs(r.vy||0)*.42);
 r.vx*=.64;r.vz*=.64;r.yawKick=r.yawKick||1.15;
 r.spinFall=(r.steer<0?-1:1)*.69;
}
function airStrike(a,r){
 if(r.hitLock>0||r.stall)return false;
 const boxes=volumes(a,r.roll,r.bob);
 if(atPress()){
   for(const box of boxes)for(let [x,z,w,h,d] of [[0,7.5,17,5.5,6.5],[0,-6.5,17,10,7.5],[ps.slide,-12,10,19,1.2]]){
      if(!overlaps(box,{x,z,y:h/2,w,h:h/2,d,c:1,s:0}))continue;
      const speed=Math.hypot(r.vx,r.vz,r.vy);
      if(speed<2.5)continue;
      const pt={x:clamp(box.x,x-w,x+w),z:clamp(box.z,z-d,z+d),y:clamp(box.y,0,h)};
      hurt(a,pt,clamp((speed-1)*1.4,5,48));zap(pt.x,pt.z,1.4);r.hitLock=.66;
      r.vx*=-.24;r.vz*=-.24;r.vy=6;r.h=Math.max(r.h,h+6);r.sp*=.3;
      if(damage(a)>66)fall(a,r);
      say('Clipped the typewriter · '+damage(a)+'% damage',1600);return true
   }
 }
 for(const b of S.objs){
   if(b===a||abs(b.x-a.x)>39||abs(b.z-a.z)>39||top(b)*.4+1<a.alt-7||b.kit==='leaf'||b.shed===a.id)continue;
   if(person(b)||b.name==='Cow'||b.name==='Fish')continue;
   let hit=strikeZone(a,b,boxes);if(!hit)continue;
   let speed=Math.hypot(r.vx,r.vz,r.vy||0);
   if(vehicle(b)||b.name==='Trailer'){vehicleHit(a,b,hit,speed);return true}
   if(speed<3.4)continue;
   const strength=loose(b)?.3:pack(b).length>8?1:.64;
   hurt(a,hit,Math.max(6,speed**1.35*.53*strength));
   impact(a,b,-sin(a.a),-cos(a.a),speed);fall(a,r);r.hitLock=.38;
   say('Clipped '+(items[b.kit]?.label||'a brick')+' · '+damage(a)+'% damage',1700);return true
 }
 return false
}
function disabled(a,r){
 if(damage(a)<100)return false;
 if(r.air){if(!r.stall)fall(a,r);return false}
 stopRide(false);say('Stopped. Tap Fix or call a mechanic.',2000);return true
}
function contactDust(t){
 for(let p of sparks){
   let x=projectScene(p.x,p.y,p.z);if(x.behind)continue;
   ellipse(x,3,2,null,p.t<.22?'#fffbd5':'#ffb83b')
 }
 for(let b of S.objs){
   if(!b.wear)continue;
   const h=measure(b)[1]*.56+(b.alt||0);
   let [dx,dz]=rot(0,-measure(b)[2]*.25,b.a);
   let e=projectScene(b.x+dx,h,b.z+dz);
   if(e.behind||e.x<-20||e.x>W+20||e.y<0||e.y>V+50)continue;
   for(let i=0;i<Math.min(7,Math.ceil(b.wear/13));i++){
     let u=(t*.00062+i*.185+b.id*.1)%1,rad=(inChase()?8:clamp(C.scale*.47,2.4,11))*(.6+u*1.8);
     ellipse({x:e.x+u*(Math.sin(i*7.5)*9+10),y:e.y-u*rad*3.9},rad,rad,null,'rgba(31,38,41,'+((1-u)*.41)+')')
   }
 }
}

// Autonomous workers choose a reachable goal on their current island.
// A player's hand, a seat or a direct walking order always takes priority.
const jobs=['Mechanic','Gardener','Porter','Marshal','Keeper','Explorer'];
const homeJobs={Jo:0,Sam:1,Noa:2,Ada:2,Alba:3,Lin:4,Bo:5};
const brains=new WeakMap();
let townTime=0,folkTime=0,folkPaint=0,alive=true,saveAfter=0,townFx=[];
function job(a){return a.job||jobs[homeJobs[a.name]??(a.id%jobs.length)]}
function brain(a){
 let k=brains.get(a);
 if(!k){k={goal:null,status:'Looking around',walk:0,wait:0,rest:0,seq:0,age:0,route:[],i:0,repair:null};brains.set(a,k)}
 return k
}
function watchWorker(a){
 if(!person(a))return;
 if(!alive)alive=true;
 launch(a);if(!ride)return;ride.watch=true;actions();
 say('Drag to take over. Tap Done to return.',2500)
}
function takeControl(){
 if(!ride?.watch)return;
 ride.watch=false;delete hero().task;delete hero().step;actions();
 say('Drag to walk. Move near a vehicle to ride.',1700)
}
function busy(a){if(leaping.has(a.id))return true;if(ride?.watch&&a.id===ride.id)return !!a.paused;return a.id===ride?.id||a.g||walk?.id===a.id||drag?.a?.id===a.id||a.paused||sel.includes(a.id)&&dock==='edit'}
function evade(b,a){
 const k=brain(b);if(k.flee||busy(b))return;
 k.flee={x:a.x,z:a.z};k.wait=0;k.rest=0;k.route=[];k.repair=null;k.goal=null
}
function focusJob(a,j){
 record();brains.delete(a);delete a.step;delete a.task;
 a.job=j;a.paused=false;
 changed(false);closeThings();say(a.name+' · '+j,1600)
}
function status(a){
 return a.paused?'Off duty':walk?.id===a.id?'Walking':brain(a).status
}
const islandOf=a=>isUp()?archipelago.findIndex(b=>border(a.x,a.z,b)<1):0;
const west=a=>isUp()&&abs(a.x+135)<19&&abs(a.z+48)<18;
function lowPlate(b){return b.n&&west(b)&&top(b)<=5.01}
function deckHeight(a){
 if(!west(a))return 0;
 let high=0;
 for(const b of S.objs)if(lowPlate(b)&&abs(a.x-b.x)<width(b)/2+.03&&abs(a.z-b.z)<depth(b)/2+.03)high=Math.max(high,top(b));
 return high
}
function navTo(a,k,p,status,mode='check',ref=null){
 const target={x:round(p.x),z:round(p.z)};
 if(limit(target.x,target.z)>-.6)return false;
 let path=route(a,target);
 if(!path||path.length<1)return false;
 k.goal=target;k.kind=mode;k.ref=ref;k.status=status;k.i=path.length>1?1:0;k.route=path;k.age=0;k.wait=k.rest=0;k.rev=stampId;
 return true
}
function portOf(a){
 if(atPress())return [{x:-21,z:7},{x:20,z:6}];
 if(!isUp())return [{x:-20,z:13},{x:12,z:13}];
 return [{x:25,z:28},{x:51,z:35}]
}
function partOf(q){return q.kit==='leaf'||q.kit==='bloom'||q.shed||q.kit==='box'||q.kit==='post'||q.kit==='stripe'}
function nearestJobs(a,check){
 return S.objs.filter(b=>b!==a&&check(b)&&dist(a,b)<100&&islandOf(b)===islandOf(a)).sort((l,r)=>dist(a,l)-dist(a,r))
}
function beside(a,k,b,status,kind){
 const [w,h,d]=size(b),offx=Math.ceil(w/2)+2,offz=Math.ceil(d/2)+2;
 let sites=[[0,offz],[offx,0],[-offx,0],[0,-offz]].map(([x,z])=>({x:x+b.x,z:z+b.z})).sort((l,r)=>dist(a,l)-dist(a,r));
 for(let t of sites){
    if(limit(t.x,t.z)>-.75||S.objs.some(o=>o!==a&&!person(o)&&!lowPlate(o)&&o.kit!=='leaf'&&Math.abs(o.x-t.x)<size(o)[0]/2+.86&&Math.abs(o.z-t.z)<size(o)[2]/2+.86))continue;
    if(navTo(a,k,t,status,kind,b))return true
 }
 return false
}
function decide(a,k){
 const j=job(a),i=islandOf(a),yard=i===0&&isUp();
 if(k.flee){
  const d=k.flee;k.flee=null;
  let yaw=Math.atan2(a.z-d.z,a.x-d.x);
  for(let r of [1.25,-1.25,0,2.1])if(navTo(a,k,{x:a.x+7*cos(yaw+r),z:a.z+7*sin(yaw+r)},'Stepping clear','evade'))return
 }
 if(j==='Mechanic'){
   let ls=nearestJobs(a,b=>damage(b)>0&&b.id!==ride?.id&&!b.alt&&!b.g&&b.waitFix<6&&!gliders.has(b.id));
   if(ls.length&&beside(a,k,ls[0],'Going to fix the '+ls[0].name,'fix'))return
 }
 if(atPress()&&j==='Gardener'){
    for(let f of nearestJobs(a,b=>b.kit==='bloom'))if(beside(a,k,f,'Tending the flowers','garden'))return
 }
 if(atPress()&&j!=='Porter'){
   let dir=a.x<0?-1:1;
   const cycle=[[21,9,'Sorting the mail','check'],[21,-5,'Checking the ribbon','signal'],[23,-1,'Reading the post','lamp'],[21,4,'Waiting for a letter','signal']];
   for(let n=0;n<4;n++){
     let [x,z,title,action]=cycle[(k.seq+n+(dir>0?1:0))%4];
     if(navTo(a,k,{x:dir*x,z},title,action))return
   }
 }
 if(j==='Porter'&&i===0&&S.mode!=='pad'){
   let s=portOf(a),n=Number(a.loadTo??(a.name==='Ada'?0:1)),p=s[n];
   if(!a.box){
     let from=s[1-n];
     let box=nearestJobs(a,b=>b.kit==='box'&&(!isUp()||b.z>20)&&!b.y&&b.g&&dist(b,from)<24)[0];
     if(box&&beside(a,k,box,'Collecting a crate','pickUp'))return;
     if(navTo(a,k,from,'Collecting mail','mail'))return
   }else if(navTo(a,k,p,n?'Taking freight to the pier':'Returning to the depot','deliver'))return
 }
 if(j==='Gardener'){
   let flowers=nearestJobs(a,b=>(b.kit==='bloom'&&b.n==='3020'||b.kit==='fig'&&b.n==='3470'||b.kit==='sunset'&&b.n==='3470'));
   let plant=flowers[(k.seq+a.id)%Math.min(6,flowers.length)];
   if(plant&&beside(a,k,plant,'Tending the garden','garden'))return
 }
 if(j==='Keeper'&&i!==2){
   let ls=nearestJobs(a,b=>b.c===46&&b.n==='3941'||b.kit==='post'&&b.y===0);
   const b=ls[k.seq%ls.length];if(b&&beside(a,k,b,'Checking a lamp','lamp'))return
 }
 if(yard){
   const route=j==='Marshal'?[[33,-21],[54,-21],[15,-21],[35,-4]]:j==='Mechanic'?[[-22,19],[-20,-1],[-6,-1],[7,20]]:j==='Gardener'?[[-50,26],[-36,35],[-6,29]]:j==='Explorer'?[[38,25],[4,1],[31,-22],[-32,19]]:[[-4,-19],[0,23],[20,2]];
   const q=route[k.seq%route.length];
   if(navTo(a,k,{x:q[0],z:q[1]},j==='Marshal'?'Walking the flight line':j==='Mechanic'?'Checking the yard':'Walking a round',j==='Marshal'?'signal':'check'))return
 }
 const isle=isUp()?archipelago[i]:{x:0,z:0,u:S.mode==='pad'?19:31,v:17};
 if(isle){
   for(let l=0;l<3;l++){
     let p=i===2?{x:isle.x+[5,3,6,1][k.seq%4],z:isle.z+[7,5,10,4][k.seq%4]}:{x:isle.x+(Math.random()-.5)*isle.u*1.42,z:isle.z+(Math.random()-.5)*isle.v*1.25};
     if(navTo(a,k,p,'Exploring',i===2&&j==='Keeper'?'lamp':'check'))return
   }
 }
 k.status='Looking around';k.wait=1.7;k.seq++
}
function workAt(a,k){
 k.rest=0;k.seq++;const b=k.ref;
 if(b&&!S.objs.includes(b)){k.wait=.1;return}
 let count=true;
 switch(k.kind){
  case 'fix':
   if(b?.wear&&b.id!==ride?.id&&!sel.includes(b.id)&&dist(a,b)<Math.max(...measure(b))*.6+5&&b.waitFix<=0){
     fixVehicle(b);townFx.push({x:a.x,z:a.z,y:5,kind:'spark',t:0});k.status='Back in service'
   }else count=false;
   break;
  case 'pickUp':case 'mail':
   if(!a.box){if(b&&b.g&&b.kit==='box'&&dist(a,b)<8&&!sel.includes(b.id)){
        const list=pack(b);a.box=turnSet(list,0);S.objs=others(list);stampId++
     }else a.box=[stamp(3022,19,0,0,0),stamp(3022,84,0,0,1)];
     k.status='Freight collected'}
   break;
  case 'deliver':{
    if(!a.box)break;
    let pos={x:a.x+2,z:a.z+3};
    if(a.box.length>2){
      let home=near(a.box,pos,S.objs,6,false);
      if(home){const g=serial();for(let b of home.list)S.objs.push({...b,id:serial(),g,kit:'box'});stampId++}
      else{count=false;break}
    }
    delete a.box;a.loadTo=1-Number(a.loadTo??(a.name==='Ada'?0:1));k.status='Delivery made';
    townFx.push({x:a.x,z:a.z,y:5,kind:'spark',t:0});break
  }
  case 'post':k.status='Mail delivered';townFx.push({x:a.x,z:a.z,y:5,kind:'spark',t:0});break;
  case 'garden':
    if(b&&b.g)for(let v of pack(b))if(v.n==='24866')v.c=[4,14,25,15][(k.seq+v.id)%4];stampId++;
    k.status='Garden watered';break;
  case 'lamp':townFx.push({x:b?.x??a.x,z:b?.z??a.z,y:b?top(b)*.4:5,kind:'lamp',t:0});break;
  case 'evade':count=false;break
 }
 if(count){a.rounds=(a.rounds||0)+1;saveAfter=townTime+2}
 k.goal=k.ref=null;k.route=[];k.wait=.65+(a.id%7)*.1;delete a.step;delete a.task;draw=true
}
function arrive(a,k){
 delete a.step;k.route=[];k.rest=k.kind==='fix'?4.75:k.kind==='evade'?.35:1.8+(a.id%7)*.24;
 k.status=({post:'Reading the post',fix:'Repairing '+(k.ref?.name||''),garden:'Watering the garden',pickUp:'Lifting a crate',deliver:'Unloading',mail:'Collecting mail',signal:'Signalling arrivals',lamp:'Lighting the way',check:'Looking around',evade:'All clear'})[k.kind];
 if(k.ref)a.a=Math.atan2(a.x-k.ref.x,a.z-k.ref.z);
 else if(k.kind==='signal')a.a=0;
 else if(k.kind==='check')a.a=wrap(a.a+1.14)
}
function tend(a,k,dt){
 if(busy(a))return;
 if(a.y>5)return;
 if(k.route.length&&k.rev!==stampId&&k.kind!=='evade'&&!k.rest){
   if(k.ref&&!S.objs.includes(k.ref)){k.route=[];k.goal=k.ref=null;k.wait=.12}
   else if(k.goal){const p=route(a,k.goal);k.rev=stampId;if(p){k.route=p;k.i=1}else{k.route=[];k.seq++;k.wait=.55}}
 }
 if(k.wait>0){k.wait-=dt;return}
 if(k.rest>0){
   k.rest-=dt;let beat=Math.floor(k.rest*3)%2;
   a.task=k.kind==='garden'||k.kind==='fix'||k.kind==='pickUp'||k.kind==='deliver'?(beat?'reach':'lower'):k.kind==='signal'||k.kind==='post'||k.kind==='lamp'?(beat?'raise':'reach'):a.box?'carry':k.kind==='check'&&beat?'raise':null;
   if(k.kind==='garden'&&k.ref&&k.rest>0)townFx.push({x:k.ref.x,z:k.ref.z,y:1.7,kind:'water',t:0});
   if(k.rest<=0)workAt(a,k);
   return
 }
 if(!k.route.length)decide(a,k);
 let dest=k.route[k.i];if(!dest)return;
 const dist0=dist(a,dest),spd=k.kind==='evade'?12:a.box?3.5:4.25+.24*(a.id%6),d=Math.min(spd*dt,dist0);
 if(dist0>.001){
   const dx=(dest.x-a.x)/dist0,dz=(dest.z-a.z)/dist0;
   a.a=Math.atan2(-dx,-dz);a.x+=dx*d;a.z+=dz*d;a.y=deckHeight(a);
   k.walk+=d;a.step=round(sin(k.walk*2.12)*2)*.5;a.task=a.box?'carry':null
 }
 if(dist0<=d+.001){k.i++;if(k.i>=k.route.length)arrive(a,k)}
}
function community(dt){
 townTime+=dt;
 if(ride||gliders.size||sparks.length)rollOut(hero(),dt);
 if(townFx.length){for(let k of townFx)k.t+=dt;townFx=townFx.filter(k=>k.t<.85)}
 if(!alive||drag||pinch||wide||multiple||flying.length>5||mapOpen())return;
 folkTime+=dt;if(folkTime<(gl?.047:.085))return;
 const step=Math.min(.17,folkTime);folkTime=0;
 let changedF=false;
 for(let a of S.objs){
   if(a.waitFix>0)a.waitFix=Math.max(0,a.waitFix-step);
   if(!person(a)||busy(a))continue;
   if(ride&&vehicle(hero())&&!hero().alt&&abs(ride.sp)>3&&dist(a,hero())<measure(hero())[2]*.5+8)evade(a,hero());
   tend(a,brain(a),step);changedF=true
 }
 if(ride?.watch&&hero())dirtyRideCamera(hero());
 if(changedF)draw=true;
 if(saveAfter&&saveAfter<townTime&&!ride&&!flying.length){persist();saveAfter=0}
}
function jobOverlay(t){
 contactDust(t);
 for(let f of townFx){
   const p=projectScene(f.x,f.y+f.t*3,f.z);if(p.behind)continue;
   if(f.kind==='water'){ellipse({x:p.x+Math.sin(f.t*18)*5,y:p.y+f.t*17},2,3,null,'#7ce4ff');continue}
   pen.globalAlpha=clamp(1-f.t,0,1);ellipse(p,7+f.t*14,7+f.t*14,'#fff2a6','#ffe29255',2);pen.globalAlpha=1
 }
}

// Velocities in studs / second, y in plates. Fixed 120 Hz contact steps.
let driveSave=false,decay=0,lastNote=0,lastMark=0,animT=0,driveView=null;
const surf=a=>a.name==='Rowboat'?'water':cat(a)==='air'?'air':'ground';
function startRide(a){launch(a)}
function stopRide(info=true){
 if(!ride)return;
 let a=hero(),watched=ride.watch;
 if(a){
   if(ride.load)offload(a,true);
   if(ride.air)settlePlane(a);
   if(person(a)&&!watched)brains.delete(a);
   a.alt=0;delete a.pitch;delete a.roll;if(!watched)delete a.step
 }
 ride=null;pedals.clear();padMove=null;if(typeof touches!=='undefined')touches.clear();keys={};if(motor){motor.volume.gain.setTargetAtTime(.0001,motor.a.currentTime,.06)}
 if(driveView){Object.assign(cam,driveView);driveView=null;syncCam()}
 dock=watched?'home':'edit';if(watched)sel=[];extras=false;
 changed();
 if(a&&!watched&&typeof onScreen==='function'&&(!onScreen(a)||isUp()&&(abs(a.x)>79||abs(a.z)>57)))showSelection();
 if(info&&!watched)say(person(a)?'On foot.':'Parked.',1150)
}
function zap(x,z,strength=1){
 shiver=preferLow?0:Math.min(5,strength*2.4);
 for(let i=0;i<12;i++)puffs.push({x,y:.6,z,vx:(Math.random()-.5)*10,vz:(Math.random()-.5)*10,life:.3+Math.random()*.42,r:.25+Math.random()*.6});
 note(41,.2,.39,'kick');note(46,.18,.25,'wood');note(62,.12,.27,'snare',.025);note(74,.15,.25,'wood',.07)
}
function toss(ls,center,dx,dz,v){
 const set=new Set(ls.map(a=>a.id));S.objs=S.objs.filter(a=>!set.has(a.id));sel=sel.filter(id=>!set.has(id));
 for(let a of ls){
   const ang=Math.atan2(a.z-center.z+(Math.random()-.5)*4,a.x-center.x+(Math.random()-.5)*4);
   const s=3+Math.random()*7;
   let b={...a,g:0,kit:a.n||a.name};let vel=.24+Math.random()*.48;
   flying.push({b,vx:dx*vel*v+s*cos(ang),vy:4+Math.random()*7+v*.15,vz:dz*vel*v+s*sin(ang),rot:Math.random()*12-6,t:0,rate:Math.random()*18-9,base:b.r*Q,hit:0});
 }
 cacheDirty=draw=true;zap(center.x,center.z,v/15)
}
function shatter(){
 let ls=selected();if(!ls.length||ls.some(person))return;activeSite=null;
 record();const b=bounds(ls);
 let result=[];
 for(const a of ls){
   if(a.rider)dismount(a,false);
   if(a.name&&!loose(a)){
     let shape=figureGeo(a);
     const lib=K.recipe(a);
     for(let i=0;i<lib.length;i++){
       const {n,c,m}=lib[i],num=n.slice(0,-4),it=items[num]||items['@'+num];
       if(!it)continue;
       let bt=copy(it.parts[0]),v=new T.Vector3().setFromMatrixPosition(m);
       let [x,z]=rot(v.x/20-shape.anchor.x,v.z/20-shape.anchor.z,a.a);
       if(bt.n)bt.c=c;else bt.tint=c;
       result.push({...bt,id:serial(),x:a.x+x,z:a.z+z,y:a.y+Math.max(0,(-v.y/20-shape.anchor.y)/.4)})
     }
   }else result.push(a)
 }
 S.objs=others(ls);sel=[];toss(result,b,0,0,15);settle();changed();say(result.length+' loose pieces. Pick them up or undo.')
}
function debrisStep(dt){
 if(!flying.length)return;
 const done=[];
 for(const f of flying){
  const a=f.b;f.t+=dt;f.vy-=28*dt;a.x+=f.vx*dt;a.z+=f.vz*dt;a.y+=f.vy*dt/.4;
  const water=limit(a.x,a.z)>0;
  if(a.y<=0&&f.vy<0){
    a.y=0;
    if(water){if(!f.hit)tideFx.rings(a.x,a.z,1.2);f.t=4}
    else{
     f.vy*=-.35;f.vx*=.56;f.vz*=.56;f.hit++;if(f.hit===1&&Math.random()<.42)note(55+Math.random()*19,.09,.08,'wood')
    }
  }
  if(f.hit>2||f.t>=2.9)done.push(f)
 }
 if(done.length){
   let set=new Set(done);flying=flying.filter(f=>!set.has(f));
   for(let f of done){
     let a=f.b;a.y=0;
     if(a.n)a.r=(round((f.base+f.rot*f.t)/Q)+40)&3;
     else a.a=round((a.a+f.rot*f.t)/Q)*Q;
     let p=limit(a.x,a.z)<=0?near([a],a,S.objs,3,false):null;
     if(!p&&a.n&&limit(a.x,a.z)<=0)p=near([a],a,S.objs,1,true);
     if(p)S.objs.push(...p.list)
   }
   stampId++;if(!flying.length)persist();cacheDirty=true
 }
 draw=true
}
function impact(a,b,dx,dz,speed){
 let hit=pack(b),power=clamp(speed,8,36);
 hit=carried(hit);
 toss(hit,bounds(hit),dx,dz,power);
 settle();ride.sp*=.79;ride.vx*=.79;ride.vz*=.79;ride.bob=.07;
 if(hit.length>6)say(hit.length+' pieces loose'+(damage(a)?' · '+damage(a)+'% damage':''),1150)
}
function motorStep(v){
 if(!K.soundSwitch()||!ride)return;
 if(!motor){try{
    let a=new (window.AudioContext||window.webkitAudioContext)(),osc=a.createOscillator(),volume=a.createGain(),low=a.createBiquadFilter();
    osc.type='sawtooth';low.type='lowpass';low.frequency.value=280;
    volume.gain.value=.0001;osc.connect(low);low.connect(volume);volume.connect(a.destination);osc.start();
    motor={a,osc,volume}
 }catch{return}}
 const {a,osc,volume}=motor;osc.frequency.setTargetAtTime(44+v*2.5+1.8*Math.sin(animT*.022),a.currentTime,.06);
 volume.gain.setTargetAtTime(v>.1?.025+.0008*v:.0001,a.currentTime,.07)
}
const input=(...k)=>k.some(v=>keys[v]||pedals.has(v))?1:0;
function driving(dt){
 let r=ride,a=by(r.id);if(!a){stopRide();return}
 r.hitLock=Math.max(0,(r.hitLock||0)-dt);
 if(r.yawKick){a.a=wrap(a.a+r.yawKick*dt);r.yawKick*=Math.exp(-dt*2.6)}
 if(disabled(a,r))return;
 if(r.air)return airborne(dt);
 if(r.watch){
   if(!input('w','a','s','d','arrowup','arrowleft','arrowdown','arrowright')&&(!padMove||Math.hypot(padMove.turn,padMove.drive)<.12))return;
   takeControl()
 }
 if(person(a))return onFoot(dt);
 let go=input('w','arrowup')-input('s','arrowdown'),steer=input('a','arrowleft')-input('d','arrowright');
 if(padMove){go=padMove.drive;steer=padMove.turn}
 if(r.run>0){if(!go)go=1;r.run-=dt}
 let braking=input(' '),v=abs(r.sp),air=surf(a)==='air',boat=surf(a)==='water',farm=a.name.startsWith('Tractor')||a.name==='Farm tractor',tracked=a.name==='Digger';
 if(go||steer)beginRun()
 let [w,h,d]=measure(a),max=air?35:boat?17:tracked?17:farm?22:a.name==='Scooter'?19:30;
 max*=1-.0054*damage(a);
 let oldspeed=r.sp;
 let surface=S.mode==='pad'||(isUp()?yardCheck(a.x,a.z):abs(a.z-4)<7)?1:.78;
 const grip=air||boat?4:11*surface;
 let target=go*max*(go<0?.57:1)*(air||boat?1:surface);
 r.sp=lerp(r.sp,braking?0:target,1-Math.exp(-(braking?10:go*oldspeed<0?5.3:go?2.1:1.8)*dt));
 if(abs(r.sp)<.025)r.sp=0;
 r.steer=lerp(r.steer,steer*1.1/(1+v*.019),1-Math.exp(-dt*8));
 let wheel=clamp(d*.36,2.8,8.3),yaw=(tracked||a.name==='Mower')?steer*1.85:air||boat?r.steer*1.56:r.sp*Math.tan(r.steer)/wheel;
 a.a=wrap(a.a+yaw*dt);r.roll=lerp(r.roll,-yaw*(air?.15:.029),1-Math.exp(-dt*7));
 r.bob=lerp(r.bob,clamp((r.sp-oldspeed)/dt*.0016,-.07,.07),1-Math.exp(-dt*8));
 let dx=-sin(a.a),dz=-cos(a.a);
 let altitude=air?clamp((r.sp-6)*.7,0,16):0;
 a.alt=lerp(a.alt||0,altitude,1-Math.exp(-dt*2.7));if(a.alt<.005)a.alt=0;
 r.vx=lerp(r.vx,dx*r.sp,1-Math.exp(-grip*dt));
 r.vz=lerp(r.vz,dz*r.sp,1-Math.exp(-grip*dt));
 let nx=a.x+dt*r.vx,nz=a.z+dt*r.vz;
 let reach=d*.451,rad=Math.min(w*.38,5.25);
 let out=boat&&!atPress()?limit(nx,nz)<.1:air?false:limit(nx,nz)>-Math.min(3,rad*.76);
 if(boat||air){
   let edgeX=atPress()?150:isUp()?235:58,edgeZ=atPress()?170:isUp()?175:46;
   if(abs(nx)>edgeX||abs(nz)>edgeZ){out=true;
    if(air){a.a=wrap(Math.atan2(a.x,a.z));r.vx=r.vz=0;out=false;nx=clamp(nx,-edgeX,edgeX);nz=clamp(nz,-edgeZ,edgeZ)}
   }
 }
 if(!out&&v>.12){
  let ahead=r.sp<0?-1:1;
  const fx=dx*ahead,fz=dz*ahead;
  for(let b of S.objs){
   if(abs(b.x-nx)>reach+29||abs(b.z-nz)>reach+29)continue;
   if(b.kit==='leaf'){
      if(a.name==='Mower'&&Math.hypot(b.x-nx,b.z-nz)<5.3){
       S.objs.splice(S.objs.indexOf(b),1);S.mown=(S.mown||0)+1;stampId++;note(64+S.mown%6,.073,.08,'wood');
       if(S.mown===35)say('The orchard is clear!');
       puffs.push({x:b.x,z:b.z,vx:dx*2,vz:dz*2,y:.3,life:.47,r:.73,leaf:true});
      }
      continue
   }
   if(b===a||top(b)*.4<(a.alt||0)-.04||b.y*.4>h+(a.alt||0)||b.alt>h)continue;
   const bx=b.x-nx,bz=b.z-nz,[bw,,bd]=size(b);
   const side=abs(bx*dz-bz*dx),front=bx*fx+bz*fz;
   const length=(bw*abs(fx)+bd*abs(fz))*.5,across=(bw*abs(fz)+bd*abs(fx))*.5;
   if(front<0||side>rad+across-.13||front>reach+length)continue;
   if(person(b)){if(side<rad+1){evade(b,a);out=true;break}continue}
   if(vehicle(b)||b.name==='Trailer'){
     const at=strikeZone(a,b,volumes(a,r.roll,r.bob));
     if(!at)continue;
     if(r.hitLock<=0)vehicleHit(a,b,at,v);
     nx=a.x;nz=a.z;break
   }
   if(cat(b)==='prop'){out=true;break}
   if(b.shed===a.id)continue;
   if(v>=(tracked?1.8:farm?3.5:6)){
     let n=pack(b).length;
     if(n>=3&&r.hitLock<=0&&v>6){
       let amt=(v-5)*(n>18?1.6:n>7?1.05:.44)*(tracked?.52:farm?.74:1);
       hurt(a,{x:nx+fx*reach,y:1,z:nz+fz*reach},amt);r.hitLock=.4
     }
     impact(a,b,fx,fz,v);break
   }else{out=true;break}
  }
 }
 if(out){
    if(v>12&&!r.hitLock&&limit(nx,nz)>-4){
       hurt(a,{x:nx+dx*reach,y:1,z:nz+dz*reach},(v-8)*.64);r.hitLock=.5
    }
    if(v>2){note(47,.17,.13,'kick');shiver=1.5}
    r.sp*=v>1?-.17:0;r.vx=r.vz=0;
 }else {a.x=nx;a.z=nz}
 r.dist+=r.sp*dt;r.spin+=dt*(abs(r.sp)*1.9+5);
 if((v>1||air)&&animT-lastMark>72){
   lastMark=animT;
   if(boat)tideFx.rings(nx,nz,.65);
   else if(!air){for(let i of [-1,1])trail.push({x:nx-reach*dx+i*rad*.76*dz,z:nz-reach*dz-i*rad*.76*dx,life:1.3})}
 }
 if(air||v>.02||steer||r.bob>.003||go)draw=true;
 if(Math.abs(v)>0||air||r.steer>.01)dirtyRideCamera(a);
}
function beginWalk(a,t){
 if(!a||!person(a))return;
 let dest=near([a],t,others([a]),4,west(a));
 if(!dest){say('Tap an open patch of land.');return}
 let d=dest.list[0];let path=route(a,d);
 if(!path){say('Path blocked. Drag the figure to carry it.');return}
 record();brains.delete(a);delete a.task;walk={id:a.id,path,step:0,d:0};tool='pick';actions();sound('tick')
}
function route(a,d){
 const pad=S.mode==='pad',W=900,idx=(x,z)=>x+440+(z+220)*W;
 const blocked=new Set();
 for(let b of others([a])){
  if(b.kit==='leaf'||lowPlate(b)||person(b)||b===d.ignore)continue;let [w,,h]=size(b);if((b.alt||0)>6)continue;
  for(let j=Math.ceil(b.z-h/2-.78);j<=b.z+h/2+.78;j++)
   for(let i=Math.ceil(b.x-w/2-.78);i<=b.x+w/2+.78;i++)if(limit(i,j)<=0)blocked.add(idx(i,j))
 }
 let start={x:round(a.x),z:round(a.z)},q=[start],seen=new Set([idx(start.x,start.z)]);
 for(let k=0;k<q.length;k++){
  const p=q[k];
  if(dist(p,d)<1.25){
    let walk=[d],u=p;while(u){walk.push({x:u.x,z:u.z});u=u.parent}return walk.reverse()
  }
  for(let [dx,dz]of [[1,0],[0,1],[0,-1],[-1,0],[1,1],[1,-1],[-1,1],[-1,-1]]){
   let x=p.x+dx,z=p.z+dz,j=idx(x,z);
   if(limit(x,z)>-.8||seen.has(j)||blocked.has(j))continue;
   seen.add(j);q.push({x,z,parent:p})
  }
 }
}
function walking(dt){
 let a=by(walk.id),p=walk.path[walk.step];if(!a||!p){walk=null;return}
 let dx=p.x-a.x,dz=p.z-a.z,d=Math.hypot(dx,dz);
 a.a=Math.atan2(-dx,-dz);a.y=deckHeight(a);
 if(d<dt*9+.001){a.x=p.x;a.z=p.z;walk.step++;
 if(walk.step>=walk.path.length){walk=null;delete a.step;changed(false);note(72,.11,.18);return}}
 else{a.x+=dx*dt*9/d;a.z+=dz*dt*9/d}
 walk.d+=dt;
 a.step=round(sin(walk.d*15)*2)*.5;draw=true
}

// A loop of flying gates takes in the airstrip and the outer islands.
const gates=[[46,-38,21],[120,-38,21],[135,46,25],[49,95,21],[-59,106,22],[-135,38,23],[-135,-48,27],[-48,-107,21],[56,-113,20],[3,-38,22]];
const gateAt=i=>{let [x,z,h]=gates[(i+gates.length)%gates.length];return {x,z,h}};
const canLoad=a=>['Digger','Farm tractor','Hauler'].includes(a.name);
const hero=()=>ride&&by(ride.id);
function beginRun(){
 if(!driveSave){record();driveSave=true}
}
function quickFlight(){
 let a=S.objs.find(a=>a.name==='Floatplane'&&!a.g)||S.objs.find(a=>cat(a)==='air'&&!a.g);
 if(!a){say('Drag a plane out of Vehicles.');return}
 startRide(a)
}
function launch(a){
 if(!a||!vehicle(a)&&!person(a))return;
 if(ride?.id===a.id)return;
 if(damage(a)>=100){choose([a]);say('Tap Fix before setting out.');return}
 if(person(a)){delete a.step;delete a.task}
 gliders.delete(a.id);
 if(ride)stopRide(false);
 if(wide)fold(false);
 if(typeof mapOpen==='function'&&mapOpen())home();
 const air=cat(a)==='air';
 walk=null;aim=activeSite=null;sel=[a.id];tool='pick';multiple=false;extras=false;dock='edit';
 driveView={...cam};driveSave=false;bigMap=false;followAngle=!person(a);
 ride={bearing:a.a,id:a.id,sp:0,vx:0,vz:0,steer:0,roll:0,bob:0,dist:0,spin:0,run:0,landing:false,h:a.name==='Helicopter'?14:21,vy:0,hitLock:0,gate:0,laps:0,guide:false,air,load:null,trace:[],sweep:0,age:0,zoom:1};
 if(air){
   let right=0,best=Infinity;
   gates.forEach(([x,z],i)=>{const ahead=(a.x-x)*sin(a.a)+(a.z-z)*cos(a.a),cost=Math.hypot(a.x-x,a.z-z)+(ahead<10?280:0);if(cost<best){best=cost;right=i}});
   ride.gate=right;beginRun()
 }
 cacheDirty=draw=true;actions();if($('pilotMap').classList)$('pilotMap').classList.remove?.('max');
 if(typeof C!=='undefined'&&C)rideCamera(a,true);
 say(air?(a.name==='Helicopter'?'Drag to fly. Slide a second finger or use E / Q for height.':isUp()?'Drag to turn or climb. Tap Guide for a tour.':'Drag to turn or climb.'):person(a)?'Drag to walk.':'Drag up to drive. Pull back to reverse.',3500)
}
function landPlane(){
 if(!ride?.air||ride.stall)return;
 ride.landing=!ride.landing;ride.guide=false;actions();
 say(ride.landing?'Coming down. Tap Fly to lift off again.':'Climbing.')
}
function settlePlane(a){
 if(ride.stall&&!atPress()){a.alt=0;let clear=near([a],a,others([a]),8,false);if(clear){a.x=clear.bb.x;a.z=clear.bb.z}return}
 let p={x:a.x,z:a.z},home=near([a],p,others([a]),60,false);
 if(!home&&atPress())home=near([a],{x:36,z:0},others([a]),95,false);
 if(!home&&isUp())home=near([a],{x:0,z:-80},others([a]),80,false);
 if(home){a.x=home.bb.x;a.z=home.bb.z}
 a.alt=0;tideFx.rings(a.x,a.z,3);
}
function airborne(dt){
 const r=ride,a=hero(),heli=a.name==='Helicopter';r.age+=dt;
 let steer=input('a','arrowleft')-input('d','arrowright'),lift=input('w','arrowup')-input('s','arrowdown');
 if(padMove){steer=padMove.turn;lift=padMove.drive}
 const goal=gateAt(r.gate),bank=wrap(Math.atan2(a.x-goal.x,a.z-goal.z)-a.a);
 if(r.guide&&(abs(steer)>.12||abs(lift)>.12||abs(r.trim?.dy||0)>.12||input('e','q'))){r.guide=false;actions()}
 let drive=0;
 if(r.guide){steer=clamp(2.2*bank,-1,1);r.h=goal.h+4}
 else if(heli){
    drive=lift;
    r.h=clamp(r.h+dt*14*((r.trim?.dy||0)+input(' ','e')-input('shift','q')),1,50)
 }else r.h=clamp(r.h+dt*clamp(lift+(r.trim?.dy||0)+input('e')-input('q'),-1,1)*16,.1,50);
 const fenceX=atPress()?149:isUp()?235:97,fenceZ=atPress()?169:isUp()?176:72;
 if(!r.landing&&((abs(a.x)>fenceX-24&&a.x*sin(a.a)<0)||(abs(a.z)>fenceZ-24&&a.z*cos(a.a)<0))){
    steer=wrap(Math.atan2(a.x,a.z)-a.a)>0?1:-1
 }
 const power=1-damage(a)*.0041;
 if(!r.stall){
    const target=r.landing?0:heli&&!r.guide?drive*28:input(' ')?51:r.guide&&abs(bank)>.67?21:32;
    r.sp=lerp(r.sp,target*power,1-Math.exp(-dt*(r.landing?2.15:heli?2.1:1.64)));
    r.steer=lerp(r.steer,steer,1-Math.exp(-dt*5.4));
    const dyaw=r.steer*(heli?1.88:1.3);
    a.a=wrap(a.a+dt*dyaw);
    const grip=1-Math.exp(-dt*(heli?4.2:10.5));
    r.vx=lerp(r.vx,-sin(a.a)*r.sp,grip);r.vz=lerp(r.vz,-cos(a.a)*r.sp,grip);
    const canLift=heli?1:clamp((r.sp-5)/14,0,1);
    let h=r.landing?0:r.h*canLift;
    let targetV=clamp((h-(a.alt||0))*2.4,-(r.landing?10:20),heli?12:18);
    r.vy=lerp(r.vy||0,targetV,1-Math.exp(-dt*8.9));
    r.roll=lerp(r.roll,r.steer*(heli?.33:.43),1-Math.exp(-dt*6));
    r.bob=lerp(r.bob,heli?-r.sp*.005:clamp(r.vy*.013,-.19,.26),1-Math.exp(-dt*4.5))
 }else{
    r.vy-=29*dt;r.vx*=Math.exp(-dt*.48);r.vz*=Math.exp(-dt*.48);
    r.sp=Math.hypot(r.vx,r.vz);
    r.roll=lerp(r.roll,r.spinFall,1-Math.exp(-dt*3));
    r.bob=lerp(r.bob,-.36,1-Math.exp(-dt*2.8))
 }
 a.x=clamp(a.x+dt*r.vx,-fenceX,fenceX);a.z=clamp(a.z+dt*r.vz,-fenceZ,fenceZ);
 a.alt=(a.alt||0)+dt*r.vy;
 if(a.alt<=0){
    a.alt=0;
    if(r.stall||r.vy< -10){
       const energy=Math.hypot(r.vy,r.sp*.65);
       if(!r.touch){zap(a.x,a.z,energy/13);tideFx.rings(a.x,a.z,4);hurt(a,{x:a.x,z:a.z,y:0},clamp(energy*1.18,6,45))}
       r.touch=(r.touch||0)+1;
       if(r.touch>=2||abs(r.vy)<3){
         stopRide(false);say('Hard landing · '+damage(a)+'% damage. Tap Fix.',2700);return
       }
       r.vy*=-.32;r.vx*=.4;r.vz*=.4;r.spinFall=0;
    }else r.vy=Math.max(0,r.vy)
 }
 r.spin+=dt*((heli?26:abs(r.sp)*1.8+9)*(r.stall?.4:1));r.dist+=dt*r.sp;
 if(!r.stall&&airStrike(a,r)){draw=true;return}
 if(!r.landing&&!r.stall&&dist(a,goal)<14&&abs(a.alt-goal.h)<15&&isUp()){
   r.gate=(r.gate+1)%gates.length;r.sweep++;
   if(r.sweep%gates.length===0)r.laps++;
   S.bests??={};S.bests.rings=Math.max(S.bests.rings||0,r.sweep);
   note(74,.23,.33,'wood');note(81,.26,.34,'wood',.09);
   if(r.sweep%gates.length===0)say('Circuit complete · '+r.laps+(r.laps===1?' lap':' laps'),1500);
   r.flash=animT
 }
 if(animT-lastMark>65){
   lastMark=animT;
   if(!heli)r.trace.push({x:a.x,z:a.z,h:a.alt+4,t:animT,a:a.a});
   if(r.trace.length>17)r.trace.shift();
   if(heli&&a.alt<9&&limit(a.x,a.z)>0)tideFx.rings(a.x,a.z,2.5)
 }
 if(r.landing&&!r.stall&&a.alt<.23&&abs(r.sp)<2.1){
   r.landed=true;stopRide(false);say('Landed.',950);return
 }
 dirtyRideCamera(a);draw=true
}

function nearestRide(a){
 let pick,low=Infinity;
 for(let b of S.objs)if(vehicle(b)&&!b.rider&&!b.g){
  const distance=dist(a,b)-Math.max(...measure(b))*.35;
  if(distance<low){pick=b;low=distance}
 }
 return low<=12?pick:null
}
function handleLoad(){
 if(!ride)return;
 const a=hero();
 if(person(a)){
   let v=nearestRide(a);
   if(v){stopRide(false);board(a,v);startRide(v);say('Aboard '+v.name+'.')}else say('Move closer to an empty vehicle.');return
 }
 if(!canLoad(a))return;
 if(ride.load){offload(a);return}
 const steps=measure(a)[2]*.5;
 const p={x:a.x-sin(a.a)*steps,z:a.z-cos(a.a)*steps};
 const b=S.objs.filter(b=>b.n&&b.kit!=='leaf'&&dist(b,p)<12&&pack(b).length<=20).sort((a,b)=>dist(a,p)-dist(b,p))[0];
 if(!b){say('Pull up to a crate, a bale or a stack of bricks.');return}
 beginRun();const list=carried(pack(b)),bb=bounds(list);
 ride.load={list,bb};S.objs=others(list);settle();stampId++;draw=true;actions();sound('snap');say('Loaded '+list.length+' pieces. Tap Drop to unload.')
}
function held(a){
 const r=ride;if(!r?.load)return [];
 const {list,bb}=r.load,len=measure(a)[2]*.44;
 const x=a.x-sin(a.a)*len,z=a.z-cos(a.a)*len;
 return list.map(b=>({...b,x:x+b.x-bb.x,z:z+b.z-bb.z,y:b.y-bb.y+10}))
}
function offload(a,leaving=false){
 if(!ride?.load)return;
 const {list,bb}=ride.load,r=measure(a)[2]*.5+Math.max(bb.w,bb.d)*.5+1.5;
 const p=near(list,{x:a.x-r*sin(a.a),z:a.z-r*cos(a.a)},S.objs,leaving?80:14,false);
 if(!p&&!leaving){say('Find an open spot to unload.');return}
 S.objs.push(...(p?.list||list));ride.load=null;stampId++;draw=true;
 if(!leaving){actions();sound('snap');say('Unloaded. The pieces are yours to build with.')}
}
function onFoot(dt){
 const a=hero(),r=ride;
 let f=input('w','arrowup')-input('s','arrowdown'),s=input('d','arrowright')-input('a','arrowleft');
 if(padMove){s=-padMove.turn;f=padMove.drive}
 const v=Math.max(1,Math.hypot(f,s)),vel=input(' ')?17:10.5;
 const dx=(s*cos(cam.yaw)-f*sin(cam.yaw))/v,dz=(-f*cos(cam.yaw)-s*sin(cam.yaw))/v;
 if(f||s){
   beginRun();a.a=Math.atan2(-dx,-dz);a.y=deckHeight(a);
   const allowed=(x,z)=>limit(x,z)<-.6&&!S.objs.some(b=>b!==a&&!lowPlate(b)&&b.kit!=='leaf'&&abs(x-b.x)<24&&abs(z-b.z)<24&&b.y<12&&abs(x-b.x)<size(b)[0]*.5+.61&&abs(z-b.z)<size(b)[2]*.5+.61);
   const nx=a.x+dx*vel*dt,nz=a.z+dz*vel*dt;
   if(allowed(nx,a.z))a.x=nx;if(allowed(a.x,nz))a.z=nz;
   r.dist+=vel*dt;a.step=round(2*sin(r.dist*1.1))*.5;r.vx=dx*vel;r.vz=dz*vel;draw=true;dirtyRideCamera(a)
 }else if(a.step){delete a.step;draw=true}
 r.sp=vel*Math.hypot(f,s)/v
}

function bigGround(){
 const xyz=[],rgb=[],ns=[],studs=[],hues=new Map();
 const cube=new T.BoxGeometry().toNonIndexed();
 function block(x,y,z,w,h,d,c,v=1){
   let co=hues.get(c);if(!co){co=new T.Color(c);hues.set(c,co)}
   const p=cube.attributes.position.array,n=cube.attributes.normal.array;
   for(let i=0;i<p.length;i+=3){
     if(n[i+1]<-.7)continue;
     const f=v*(n[i+1]>.65?1:n[i]>.65?.78:.86);
     xyz.push(x+p[i]*w,y+p[i+1]*h,z+p[i+2]*d);
     ns.push(n[i],n[i+1],n[i+2]);rgb.push(co.r*f,co.g*f,co.b*f)
   }
 }
 const tarmac='#546371',sand='#edc477',dirt='#c6965b',concrete='#a5aaa5',chalk='#fff5de',gold='#ffbb36';
 let remote=0,outerStud=0;for(let [k,isl] of archipelago.entries()){
  const {x:cx,z:cz,u,v,cut}=isl;
  if(k===2)continue;
  if(k===1){remote=xyz.length;outerStud=studs.length}
  for(let j=-v;j<v;j+=2){
    const z=j+cz+1,l=u-Math.max(0,Math.max(abs(j),abs(j+2))-(v-cut));
    block(cx,-1.74,z,2*l,.8,1.996,'#946745');block(cx,-1.04,z,2*l,.64,1.996,sand);
    let start=cx-l,last='';
    for(let i=cx-l;i<=cx+l;i++){
      const x=i+.5,dist=border(x,z,isl);
      let color;
      if(!k&&abs(z+38)<10&&abs(x)<66)color=tarmac;
      else if(!k&&yardCheck(x,z))color=abs(z-10)<8?'#67727b':dirt;
      else if(dist>-(k?5:3))color=sand;
      else if(!k&&(x>6&&x<52&&z>=20&&z<40||x< -6&&x> -20&&z>=-6&&z<2||x>24&&x<70&&z<-3&&z>-20))color=concrete;
      else if(!k&&z>22&&x<2)color=(Math.floor(i/6)%2?'#aabe4e':'#9dbc48');
      else if(!k&&(abs(z-10)<10||abs(z+38)<12))color='#d7cc9e';
      else color=(i<-48&&z<0||z>17?'#84ae43':'#93bb4b');
      if(last&&(last!==color||i-start>=8||i===cx+l)){
       block((i+start)/2,-.36,z,i-start-.027,.72,1.972,last,1-.016*((start+j+898)%3));start=i
      }
      last=color;
      if(i<cx+l&&color!==tarmac&&color!=='#67727b'&&color!==dirt&&color!==concrete)
       for(let dz of [-.5,.5])studs.push([x,z+dz,hues.get(color)||new T.Color(color)])
    }
  }
 }
 const outerEnd=xyz.length;function stripe(x,z,w,d,c=chalk){block(x,.012,z,w,.035,d,c)}
 for(let x=-71;x<72;x+=8)stripe(x,10,4,.27);
 for(let z of [2.46,17.54]){
   stripe(0,z,147,.17);
   for(let x=-67;x<=67;x+=4)stripe(x,z+(z>10?-.44:.44),2,.22,gold)
 }
 for(let x of [-66,65])for(let i=0;i<7;i++)stripe(x,4+2*i,3.5,1.15);
 for(let x=-48;x<=48;x+=8)stripe(x,-38,4,.42);
 for(let s of [-1,1]){
  stripe(0,-38+s*9,130,.25);stripe(0,-38+s*9.55,130,.17,gold);
  for(let j=-3;j<4;j++)stripe(59*s,-38+j*2.35,7,1.18);
  for(let j=0;j<5;j++)for(let side of [-1,1])stripe((46-j)*s,-38+side*(j+1),1.13,1.03,gold)
 }
 // Paved helicopter pad and loading lines.
 for(let x of [56.75,63.25])stripe(x,-8,1.65,10);
 stripe(60,-8,6,1.75);
 for(let j=0;j<40;j++){
  let a=PI*2*j/40;stripe(60+cos(a)*8.6,-8+sin(a)*8.6,1.16,1.16,gold)
 }
 for(let i=0;i<5;i++)stripe(15+i*7,23, .21,5);stripe(29,25.5,28,.21);
 const g=new T.BufferGeometry();
 for(const [k,r]of [['position',xyz],['color',rgb],['normal',ns]])g.setAttribute(k,new T.Float32BufferAttribute(r,3));
 g.computeBoundingSphere();
 // A separate draw for studs keeps the flying view light.
 let peg=new T.CylinderGeometry(.277,.308,.17,8,1,false).toNonIndexed(),pl=new T.BufferGeometry();
 const N=peg.attributes.position.count*3,ps=new Float32Array(N*studs.length),cs=new Float32Array(ps.length),no=new Float32Array(ps.length);
 for(let j=0;j<studs.length;j++){
   const [x,z,c]=studs[j],t=j*N,p=peg.attributes.position.array,n=peg.attributes.normal.array;
   no.set(n,t);
   for(let k=0;k<N;k+=3){
    let v=n[k+1]>.8?1.054:.77;
    ps[t+k]=x+p[k];ps[t+k+1]=p[k+1]+.075;ps[t+k+2]=z+p[k+2];
    cs[t+k]=c.r*v;cs[t+k+1]=c.g*v;cs[t+k+2]=c.b*v
   }
 }
 pl.setAttribute('position',new T.BufferAttribute(ps,3));pl.setAttribute('normal',new T.BufferAttribute(no,3));pl.setAttribute('color',new T.BufferAttribute(cs,3));pl.computeBoundingSphere();
 g.studs=pl;
 function select(src,start,end,invert=false){
   let sub=new T.BufferGeometry();
   for(const key of ['position','normal','color']){
    let z=src.attributes[key].array,arr;
    if(invert){arr=new Float32Array(z.length-end+start);arr.set(z.subarray(0,start));arr.set(z.subarray(end),start)}else arr=z.subarray(start,end);
    sub.setAttribute(key,new T.BufferAttribute(arr,3))
   }
   sub.computeBoundingSphere();return sub
 }
 g.outside=select(g,remote,outerEnd);g.core=select(g,remote,outerEnd,true);g.core.studs=select(pl,0,outerStud*N);
 return g
}

// Orthographic fallback. Store 3D fragments with their depths, in a
// coordinate system fixed to the toy. Translating the camera doesn't require
// rasterizing every triangle of every parked vehicle on every frame.
let pixels=0,fragments=new Map(),fragmentKey='',travelGround=null,rideFrame=null,groundPositions=[],pausedFrame='';
function prepareSprite(r,cam0){
 const g=r.geo||geometry(r.n);
 if(!g.boundingSphere)g.computeBoundingSphere();
 const [w,y,d]=r.compact|| (r.ref?measure(r.ref):[3,3,3]),rad=Math.ceil((Math.hypot(w,d)*.64+2.5)*cam0.scale)+2;
 const height=Math.ceil(y*cam0.scale);
 const render=G.buffer(rad*2,height+rad*2,!gridDay),k=G.camera(rad,rad+height,cam0.scale,cam.yaw,cam.pitch);
 G.paint(render,[{...r,x:0,y:0,z:0}],k);
 if(r.legend)G.paint(render,[{...r,geo:r.legend,x:0,y:.053/.4,z:0}],k);
 return {data:new Uint32Array(render.data.buffer),depth:render.depth,w:render.w,h:render.h,x:rad,y:rad+height}
}
function stampSprite(fb,cam0,r,key,pick=0){
 const p=cam0.project(r.x,r.y*.4,r.z);
 const d=(cam0.s*r.x+cam0.c*r.z)*cam0.cp+cam0.sp*r.y*.4;
 const {w,h,depth,data32}=fb;
 if(p.x< -270||p.x>w+270||p.y< -240||p.y>h+350)return;
 let spr=fragments.get(key);
 if(spr&&pixels>4700000){fragments.delete(key);fragments.set(key,spr)}
 if(!spr){
   spr=prepareSprite(r,cam0);fragments.set(key,spr);
   pixels+=spr.w*spr.h;
   while(pixels>6700000&&fragments.size>2){let id0=fragments.keys().next().value,v0=fragments.get(id0);pixels-=v0.w*v0.h;fragments.delete(id0)}
 }
 const x=round(p.x)-spr.x,y=round(p.y)-spr.y;
 const x0=Math.max(0,-x),x1=Math.min(spr.w,w-x),y0=Math.max(0,-y),y1=Math.min(spr.h,h-y);
 for(let j=y0;j<y1;j++){
    let dst=(y+j)*w+x+x0,src=j*spr.w+x0;
    for(let k=x0;k<x1;k++,dst++,src++){
      const v=spr.depth[src];if(v<=-190)continue;
      if(v+d>=depth[dst]){depth[dst]=v+d;data32[dst]=spr.data[src];if(pick)fb.who[dst]=pick}
    }
 }
}
function travel(rows){
 let q=Math.min(1.3,Math.sqrt(545000/(W*V)),13/cam.s);
 let w=round(W*q),h=round(V*q);
 if(w!==world.width||h!==world.height){world.width=w;world.height=h}
 let k=G.camera(C.x*q,C.y*q,C.scale*q,cam.yaw,cam.pitch);
 if(!rideFrame||rideFrame.w!==w||rideFrame.h!==h){
   rideFrame=G.buffer(w,h,!gridDay);rideFrame.data32=new Uint32Array(rideFrame.data.buffer);
 }
 const key=[cam.s*q,cam.yaw,cam.pitch,boardMode].join('/');
 if(fragmentKey!==key){
   fragments.clear();pixels=0;fragmentKey=key;travelGround=null
 }
 let dst=rideFrame;dst.data32.fill(0);dst.depth.fill(-200);
 // Keep the slab images separate from the editable scenery.
 const gw=isUp()?184:101,gh=isUp()?170:96;
 if(!travelGround){
   let sw=Math.ceil(gw*k.scale),sh=Math.ceil(gh*k.scale);
   const u=G.buffer(sw,sh,!gridDay);G.paint(u,[rows[0]],G.camera(sw/2,sh/2,k.scale,cam.yaw,cam.pitch));
   travelGround={x:sw/2,y:sh/2,w:sw,h:sh,data:new Uint32Array(u.data.buffer),depth:u.depth}
 }
 let x=round(k.x-travelGround.x),y=round(k.y-travelGround.y),right=Math.min(w,x+travelGround.w),left=Math.max(0,x);
 if(right>left)for(let j=Math.max(0,y);j<Math.min(h,y+travelGround.h);j++){
   let start=(j-y)*travelGround.w+left-x;
   dst.data32.set(travelGround.data.subarray(start,start+right-left),j*w+left);
   dst.depth.set(travelGround.depth.subarray(start,start+right-left),j*w+left)
 }
 if(isUp()&&(x>0||y>0||right<w||travelGround.h+y<h)&&landGeo.outside)G.paint(dst,[{...rows[0],geo:landGeo.outside}],k);
 const heroId=ride.id;
 for(let a of rows){
    if(a.land)continue;
    let turn=round(a.r*48)/48;
    const id=(a.geo?.key||a.n)+'_'+turn+'_'+a.c+'_'+(a.dim||1);
    if(a.ref.id===heroId&&ride.air&&a.geo&&!a.rider){
      const parts=splitMoving(a.geo,a.ref.name);
      if(parts.length>1){
        stampSprite(dst,k,{...a,r:turn,geo:parts[0].geo},id+'_body');
        for(let m of parts.slice(1)){
          const [dx,dz]=rot(m.x,m.z,-turn*Q);
          if(m.axis==='y'){
            const angle=round((turn-ride.spin/Q)*18)/18;
            stampSprite(dst,k,{...a,x:a.x+dx,z:a.z+dz,r:angle,y:a.y+m.y/.4,geo:m.geo,compact:[14,2,14]},a.geo.key+'_rot_'+(round(angle*18)%72))
          }else if(m.axis==='z'){
            const rotZ=round(ride.spin*5)%31,id2=id+'_fan_'+rotZ;
            if(!fragments.has(id2)){
              const g=m.geo.clone();g.rotateZ(rotZ/5);g.computeBoundingSphere();
              stampSprite(dst,k,{...a,x:a.x+dx,z:a.z+dz,y:a.y+m.y/.4,r:turn,geo:g,compact:[5,4,5]},id2);g.dispose()
            }else stampSprite(dst,k,{...a,x:a.x+dx,z:a.z+dz,y:a.y+m.y/.4,r:turn,geo:m.geo,compact:[5,4,5]},id2)
          }else stampSprite(dst,k,{...a,x:a.x+dx,z:a.z+dz,y:a.y+m.y/.4,r:turn,geo:m.geo},id+'_'+m.x+'_'+m.z)
        }
        continue
      }
    }
    if(a.ref.id===heroId||a.rx!==undefined)stampSprite(dst,k,{...a,r:turn},id);
    else stampSprite(dst,k,a,id)
 }
 world.getContext('2d').putImageData(dst.pic,0,0);lastCPU=0;pausedFrame='';
}
function clearTravel(){
 if(travelGround){fragments.clear();pixels=0;travelGround=null;fragmentKey='';rideFrame=null;landKey=''}
}

const stage=$('stage'),world=$('scene'),hud=$('hud'),pen=hud.getContext('2d'),tideFx=tide(K,$('water'),$('mist'));
let skyRig=null;let startScale=0;let W=1,V=1,ratio=1,C,cam={cx:0,cy:1,cz:0,yaw:.34,pitch:.62,s:1},gl=null,scene,eye,ray=new T.Raycaster(),pool=[],buf,landGeo,boardMode,level=1,coarseUntil=0,terrain=[],day=true;
const sizesCache={},materials=new Map(),spinParts=new WeakMap(),hues=new Map();
function makeGround(pad){
 const xyz=[],rgb=[],ns=[],tmp=new T.Vector3();
 const cube=new T.BoxGeometry().toNonIndexed(),peg=new T.CylinderGeometry(.294,.30,.165,10,1,false).toNonIndexed();
 function block(x,y,z,w,h,d,c,form=cube,shade=1){
   const co=hues.get(c)||new T.Color(c);hues.set(c,co);
   const p=form.attributes.position.array,n=form.attributes.normal.array;
   for(let i=0;i<p.length;i+=3){
    let a=n[i+1]>.65?shade:n[i+1]>.02?shade*.95:shade*.83;
    xyz.push(x+p[i]*w,y+p[i+1]*h,z+p[i+2]*d);ns.push(n[i],n[i+1],n[i+2]);rgb.push(co.r*a,co.g*a,co.b*a)
   }
 }
 const X=pad?22:34,Z=pad?18:22;
 for(let j=-Z;j<Z;j+=2){
  let L=pad?X:Math.min(X,50-Math.max(abs(j),abs(j+2)));
  let z=j+1,asphalt=!pad&&z>=-3&&z<=11;
  block(0,-1.33,z,2*L,.58,1.992,pad?'#457f72':'#af804a');
  for(let l=-L;l<L;l+=8){
    let w=Math.min(8,L-l);
    block(l+w*.5,-.77,z,w-.021,.54,1.991,pad?'#90baa0':'#efc47b');
  }
  let last=null,start=-L;
  for(let i=-L;i<=L;i++){
    let x=i+.5;
    let c=i===L?null:pad?'#86b6a0':asphalt?'#566270':limit(x,z,'yard')>-2.1?'#efc783':z===13||z===-5?'#b8bcac':(i<-28||i>27||j<-18||j>=18?'#9fb644':'#90ae49');
    if(last&&(last!==c||i-start>=8||i===L)){
      block((start+i)/2,-.25,z,(i-start)-.018,.5,1.978,last);start=i
    }
    last=c;
    if(i<L&&!asphalt)for(let zz of [j+.5,j+1.5])block(x,.081,zz,1,1,1,c,peg,1.02)
  }
 }
 if(!pad){
   for(let i=-32;i<32;i+=6)block(i+1.43,.012,4,3.33,.045,.27,'#f7eed6');
   for(let z of [-3.53,11.53]){
     block(0,.009,z,66,.05,.17,'#fff3cd');
     for(let i=-32;i<33;i+=4)block(i,.016,z+(z>4?.28:-.28),1.8,.045,.22,'#f0ad29')
   }
   for(let i=0;i<6;i++)for(let x of [-30,30])block(x,.018,i*2-1,2.5,.048,.9,'#efecda');
 }
 const g=new T.BufferGeometry();
 for(let [n,v] of [['position',xyz],['color',rgb],['normal',ns]])g.setAttribute(n,new T.Float32BufferAttribute(v,3));
 g.computeBoundingSphere();return g
}
function setup(){
 try{
  const context=world.getContext('webgl2',{antialias:true,alpha:true,depth:true,premultipliedAlpha:true});
  if(!context)throw Error('Use canvas');
  gl=new T.WebGLRenderer({canvas:world,context,alpha:true,antialias:true});
  gl.setClearColor(0,0);gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;
  scene=new T.Scene();eye=new T.OrthographicCamera(-1,1,1,-1,.1,600);
  const hemi=new T.HemisphereLight(0xfffaff,0xb1e3ff,1.58),sun=new T.DirectionalLight(0xffefd3,2.14),bounce=new T.DirectionalLight(0xaae8ff,.67);
  sun.position.set(-44,74,30);sun.castShadow=true;
  sun.position.multiplyScalar(2.7);Object.assign(sun.shadow.camera,{left:-104,right:104,top:104,bottom:-104,near:1,far:490});sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.00032;sun.shadow.normalBias=.042;sun.shadow.radius=2;
  bounce.position.set(58,28,-62);scene.add(hemi,sun,bounce,sun.target);skyRig={hemi,sun,bounce};
  $('stage').dataset.renderer='3D'
 }catch(e){
   if(world.getContext('2d')===null){console.error(e);throw Error('No rendering context')}
   gl=null;$('stage').dataset.renderer='Canvas'
 }
}
function syncCam(){
 let m=G.camera(0,0,cam.s,cam.yaw,cam.pitch),p=m.project(cam.cx,cam.cy,cam.cz);
 C=G.camera(W*.5-p.x,V*.5-p.y,cam.s,cam.yaw,cam.pitch);
 draw=cacheDirty=true
}
function frameRows(rows,margin=.91,includeLand=false){
 let l=1e8,r=-l,t=l,b=r,base=G.camera(0,0,1,cam.yaw,cam.pitch);
 function pt(x,h,z){let p=base.project(x,h,z);l=Math.min(l,p.x);r=Math.max(r,p.x);t=Math.min(t,p.y);b=Math.max(b,p.y)}
 if(includeLand){
  let u=isUp()?76:S.mode==='pad'?22:34,v=isUp()?54:S.mode==='pad'?18:22;
  for(let x of [-1,1])for(let z of [-1,1]){
    let cut=isUp()?14:S.mode==='pad'?0:6;
    pt(x*u,0,z*(v-cut));pt(x*u,-1.6,z*(v-cut));pt(x*(u-cut),-1.6,z*v);pt(x*(u-cut),0,z*v)
  }
 }
 for(let a of rows){
  if(includeLand&&isUp()&&(abs(a.x)>90||abs(a.z)>70))continue;
  if(a.name==='Floatplane'){
   // A wing and a tail only occupy a fraction of the model's bounding box.
   for(let [x,z,h]of [[20,-5,5],[-20,-5,5],[0,-15,0],[10,14,7],[-10,14,7],[0,14,11]]){
    let [xx,zz]=rot(x,z,a.a);pt(a.x+xx,h+(a.alt||0),a.z+zz)
   }
  }else{
   let [w,h,d]=size(a);for(let x of [-w*.5,w*.5])for(let z of [-d*.5,d*.5]){
    pt(a.x+x,a.y*.4,a.z+z);pt(a.x+x,h+a.y*.4+(a.alt||0),a.z+z)
   }
  }
 }
 let pos=base.plane((l+r)*.5,(t+b)*.5,0);
 cam.cx=pos.x;cam.cy=0;cam.cz=pos.z;
 cam.s=Math.min(75,margin*W/(r-l+1),margin*V/(b-t+1));syncCam()
}
function home(){
 if(ride)stopRide(false);
 islandView=-1;focus=null;planView=false;if(atPress()){ps.view="desk";pressHome();return}const portrait=W/V<1.17;
 cam.yaw=isUp()?(portrait?-1.347:.27):S.mode==='pad'?(portrait?-.09:.34):(portrait?-1.155:.335);cam.pitch=isUp()?(portrait?.88:.64):S.mode==='pad'?.79:(portrait?.88:.585);
 frameRows(S.objs,Math.min(W<550?.946:W<900?.807:.849,1-Math.min(158,V*.19)/V),true);startScale=cam.s;
}
function onScreen(f){let q=C.project(f.x,f.y*.4,f.z);return q.x>18&&q.x<W-18&&q.y>25&&q.y<V-12}
function showSelection(){if(!sel.length)return home();focus=sel[0];frameRows(selected(),.57);cam.s=Math.min(cam.s,Math.min(W,V)/8);syncCam()}
function closer(f,x=W*.5,y=V*.5){
 if(mapOpen())islandView=-1;
 let origin=C.plane(x,y),s=cam.s;
 cam.s=clamp(s*f,Math.min(W,V)/(isUp()?405:140),115);let k=1-s/cam.s;
 cam.cx+=(origin.x-cam.cx)*k;cam.cz+=(origin.z-cam.cz)*k;coarseUntil=now()+130;syncCam()
}
function resize(fit=true,keepPose=false){
 const w=Math.round(stage.clientWidth),h=Math.round(stage.clientHeight);if(w<2||h<2)return;
 let k=Math.min(w/W,h/V);W=w;V=h;ratio=Math.min(devicePixelRatio||1,2,Math.sqrt(3600000/(W*V)));
 hud.width=round(W*ratio);hud.height=round(V*ratio);$('mist').width=hud.width;$('mist').height=round($('ocean').clientHeight*ratio)
 pen.setTransform(ratio,0,0,ratio,0,0);if(!atPress())tideFx.resize(W,$('ocean').clientHeight,!gridDay);
 if(gl){gl.setPixelRatio(ratio);gl.setSize(W,V,false)}
 if(ride){rideCamera(hero(),true)}
 else if(fit){if(atPress())pressHome();else if(focus&&sel.length)showSelection();else if(isUp()&&islandView>=0)seeIslands(islandView);else if(keepPose&&C){frameRows(S.objs,W<550?.97:.938,true);startScale=cam.s}else home()}else syncCam()
}
function dirtyRideCamera(a){rideCamera(a)}
function paintMat(a,ghost){
 let col=a.geo?null:K.rgb(a.c),id=(col||'direct')+(ghost?'_ghost':'')+(a.land?'floor':'');
 if(!materials.has(id)){
   const m=new T.MeshPhongMaterial({vertexColors:true,color:ghost?0x5fffea:col||0xffffff,side:a.geo?T.DoubleSide:T.FrontSide,
    shininess:a.land?14:47,specular:a.land?0x191c1e:0x383f48,transparent:!!ghost,opacity:ghost?.74:1,depthWrite:!ghost});
   if(ghost){m.vertexColors=false;m.emissive.setHex(0x085557)}
   materials.set(id,m)
 }
 return materials.get(id)
}
function splitMoving(g,name){
 if(spinParts.has(g))return spinParts.get(g);
 const buckets=new Map(),moving=Object.create(null),main=[];
 for(let i=0;i<g.chunks.length;i++){
  let p=g.chunks[i],file=p.n.split('.')[0],a=models[name].parts[p.sourceIndex??i];if(!a)continue;
  const wheel=['3641','6015','56898','30391','56904','55981','6014','2346','4624'].includes(file);
  const fan=file==='30332'&&name==='Floatplane';
  const blade=name==='Helicopter'&&(p.sourceIndex??i)>=62;
  if(!wheel&&!blade&&!fan){main.push(p);continue}
  let x=a[2]/20-g.anchor.x,y=-a[3]/20-g.anchor.y,z=a[4]/20-g.anchor.z;
  let axis=wheel?'x':fan?'z':'y';if(blade){x=0;z=-2.4-g.anchor.z}
  let tag=blade?'rotor':[axis,x,y,z].join('_');
  (moving[tag]??={x,y,z,axis,bins:[]}).bins.push(p)
 }
 function from(blocks,x=0,y=0,z=0){
   let n=blocks.reduce((s,b)=>s+b.count,0),m=new T.BufferGeometry();
   for(let k of ['position','color','normal']){
     let arr=new Float32Array(n*3),i=0;
     for(let p of blocks){arr.set(g.attributes[k].array.subarray(3*p.start,3*(p.start+p.count)),i);i+=3*p.count}
     m.setAttribute(k,new T.BufferAttribute(arr,3))
   }
   if(x||y||z)m.translate(-x,-y,-z);return m
 }
 let ret=Object.keys(moving).length?[{geo:from(main)},...Object.values(moving).map(b=>({...b,geo:from(b.bins,b.x,b.y,b.z)}))]:[{geo:g}];
 if(ret[0].geo!==g)g.addEventListener('dispose',()=>{for(const part of ret)part.geo.dispose();spinParts.delete(g)});
 spinParts.set(g,ret);return ret
}
function rowsFor(list,ghost=false){
 const rows=[];
 for(let b of list){
   rows.push({x:b.x,z:b.z,y:b.y+(b.alt||0)/.4,n:b.n,r:b.name?-b.a/Q:b.r,c:b.c??15,geo:b.noteIx!=null?waxSeal():b.name?figureGeo(b.rider?{...b,topless:true}:b):null,ref:b,ghost});
   if(b.rider)rows.push(passenger(b,ghost));
   if(person(b)&&b.box){
     let [x,z]=rot(0,-1.68,b.a);
     for(let v of b.box)rows.push({n:v.n,y:b.y+6.7+v.y*.54,x:b.x+x,z:b.z+z,c:v.c,r:-b.a/Q,dim:.73,ref:b,ghost,parcel:true})
   }
 }
 return rows
}
let liveMeshes=[];
function renderGL(rows){
 let n=0;liveMeshes.length=0;
 const u=W/2/cam.s,v=V/2/cam.s;
 Object.assign(eye,{left:-u,right:u,top:v,bottom:-v});eye.updateProjectionMatrix();
 eye.position.set(cam.cx+210*C.cp*C.s,cam.cy+210*C.sp,cam.cz+210*C.cp*C.c);
 eye.lookAt(cam.cx,cam.cy,cam.cz);eye.updateMatrixWorld(true);
 if(skyRig){
    const {hemi,sun,bounce}=skyRig;
    hemi.intensity=gridDay?1.58:.49;sun.intensity=gridDay?2.14:.66;bounce.intensity=gridDay?.67:.58;
    sun.color.setHex(gridDay?0xffefd3:0x819aed);
    const x=round(cam.cx/28)*28,z=round(cam.cz/28)*28;
    sun.target.position.set(x,0,z);sun.position.set(x-118.8,199.8,z+81)
 }
 for(let a of rows){
  let g=a.geo||geometry(a.n),m=g.art?enamelMat(g):paintMat(a,a.ghost),r=ride&&!a.rider&&a.ref?.id===ride.id&&vehicle(a.ref)?ride:null;
  let sections=r?splitMoving(g,a.ref.name):[{geo:g}];
  for(let part of sections){
   let obj=pool[n++];
   if(!obj){obj=new T.Mesh(part.geo,m);scene.add(obj);pool.push(obj)}
   obj.geometry=part.geo;obj.material=m;obj.scale.setScalar(a.dim||1);obj.visible=true;obj.userData.ref=a.ref;
   obj.castShadow=!g.art&&!a.land&&!a.ghost;obj.receiveShadow=true;
   obj.position.set(a.x,a.y*.4,a.z);obj.rotation.set(r?r.bob:(a.rx||0),-a.r*Q,r?r.roll:(a.rz||0),'YXZ');
   if(part.axis){
     obj.translateX(part.x);obj.translateY(part.y);obj.translateZ(part.z);
     if(part.axis==='x'){
       if(part.z<0)obj.rotateY(r.steer*.55);obj.rotateX(-r.dist/Math.max(.65,part.y))
     }else if(part.axis==='y')obj.rotateY(r.spin);else obj.rotateZ(r.spin)
   }
   if(a.ref&&!a.ghost&&!ride)liveMeshes.push(obj)
  }
 }
 for(let j=n;j<pool.length;j++)pool[j].visible=false;
 gl.render(scene,filmCamera(eye));
}
let stillKey='',stillFrame=null,stillRows=[];
let landCache=null,landKey='',cacheRows=[],lastCPU=0;
function renderCPU(rows){
 if(ride&&!atPress())return travel(rows);
 clearTravel();
 let quick=!!(ride||drag?.active||flying.length||coarseUntil>now());
 const q=quick?Math.min(1,Math.sqrt(550000/(W*V))):Math.min(atPress()?Math.max(1.2,ratio):1.8,Math.sqrt((atPress()?1500000:1840000)/(W*V)));
 let w=round(W*q),h=round(V*q),K0=G.camera(C.x*q,C.y*q,C.scale*q,cam.yaw,cam.pitch);
 if(world.width!==w||world.height!==h){world.width=w;world.height=h;buf=null}
 let key=[quick,w,h,cam.s,cam.cx,cam.cy,cam.cz,cam.pitch,cam.yaw,S.mode,rows[0].geo.id,rows[1]?.land,gridDay].join('_');
 const pauseKey=key+' '+stampId+' '+(aim?.bb?.x??'')+' '+(aim?.list[0]?.n??'')+' '+(aim?.list.length??'');
 
 pausedFrame=quick||aim?'':pauseKey;
 if(!buf||key!==landKey){
   stillFrame=null;landCache=G.buffer(w,h,!gridDay);G.paint(landCache,rows.slice(0,rows[1]?.land?2:1),K0);landKey=key;buf=G.buffer(w,h,!gridDay)
 }
 const moving=true;
 const fixed=[],running=[];
 let origin=landCache;
 let count=rows[1]?.land?2:1;for(let row of rows.slice(count)){
    if(row.active||person(row.ref)||gliders.has(row.ref.id)||!moving||row.ghost||row.ref.id===ride?.id||row.ref.id===walk?.id||row.rx!==undefined){running.push(row);continue}
    fixed.push(row)
 }
 if(moving){
   const sig=fixed.map(a=>[a.ref.id,a.x,a.z,a.y,a.r,a.c,a.geo?.key].join(':')).join(' ');
   if(!stillFrame||sig!==stillKey){
     stillFrame=G.buffer(w,h,!gridDay);
     if(!atPress()){stillFrame.data.set(landCache.data);stillFrame.depth.set(landCache.depth);stillFrame.who.set(landCache.who)}
     G.paint(stillFrame,fixed,K0,count);if(!quick){G.lightMap(fixed,cam.cx,cam.cz);G.finish(stillFrame,K0,null,true,false)}
     stillKey=sig;stillRows=[...rows.slice(0,count),...fixed]
   }
   origin=stillFrame
 }
 // The machine has its own depth layer. Walking people do not invalidate
 // a printed page or any stationary mechanical parts.
 let frozen=0;
 if(atPress()&&!quick&&ps.view!=='parts'){
   while(frozen<running.length&&running[frozen].ref?.press)frozen++;
   const inked=running.slice(0,frozen);
   const version=ps.artKey+'~'+inked.map(r=>[r.geo.id,r.x,r.y,r.z,r.r].join(':')).join(' ');
   if(landCache.under!==origin||landCache.stamp!==version){
      landCache.data.set(origin.data);landCache.depth.set(origin.depth);landCache.who.set(origin.who);
      landCache.data32??=new Uint32Array(landCache.data.buffer);
      let idx=count+fixed.length;
      const rootKey=[gridDay,cam.yaw,cam.pitch,K0.scale].join('/')+'_';
      for(let j=0;j<inked.length;j++){
        const row=inked[j],k=row.ref.unit;
        if(k&&k.l<3&&!row.geo.art&&K0.scale<46&&inked[j+1]?.geo.art){
          const mark=inked[j+1];
          stampSprite(landCache,K0,{...row,legend:mark.geo,compact:[2.45,.03,2.45]},rootKey+row.geo.key+'_'+mark.geo.key,idx+j+1);
          j++
        }else G.paint(landCache,[row],K0,idx+j)
      }
      landCache.under=origin;landCache.stamp=version
   }
   origin=landCache
 }
 buf.data.set(origin.data);buf.depth.set(origin.depth);buf.who.set(origin.who);
 if(!quick&&running.length){
   buf.data32??=new Uint32Array(buf.data.buffer);
   const rootKey=[gridDay,cam.yaw,cam.pitch,K0.scale].join('/')+'_';
   let i=count+fixed.length+frozen;
   for(let row of running.slice(frozen)){
     i++;
     if(person(row.ref)&&row.geo&&!row.ghost&&K0.scale<38){
       const turn=round(row.r*30)/30;
       stampSprite(buf,K0,{...row,r:turn},rootKey+row.geo.key+'_'+turn,i)
     }else G.paint(buf,[row],K0,i-1)
   }
 }else G.paint(buf,running,K0,count+fixed.length);
 buf.rows=moving?stillRows.concat(running):rows;
 world.getContext('2d').putImageData(buf.pic,0,0);lastCPU=quick?now():0;
}
function hit(p){
 if(gl){
   ray.setFromCamera(new T.Vector2(2*p.x/W-1,1-2*p.y/V),eye);
   const taken=ray.intersectObjects(liveMeshes,false)[0];return taken?.object.userData.ref
 }
 if(buf){let x=Math.floor(p.x*buf.w/W),y=Math.floor(p.y*buf.h/V);return buf.rows[buf.who[y*buf.w+x]-1]?.ref}
}
let shownIsles=null;
function frame(){
 if(atKeys()){portraitFrame(now());return}
 if(!landGeo||S.mode!==boardMode){
   if(landGeo){landGeo.core?.studs?.dispose();landGeo.core?.dispose();landGeo.outside?.dispose();landGeo.studs?.dispose();landGeo.dispose()}landGeo=atPress()?forge().done():isUp()?bigGround():makeGround(S.mode==='pad');boardMode=S.mode;
 }
 let src=atPress()&&['read','parts','keys'].includes(ps.view)?[]:drag?.active&&drag.rest&&drag.kind!=='pan'?drag.rest:S.objs;
 if(atPress())src=onTheKeys(src);
 const zoomedOut=isUp()&&!ride&&islandView<0&&!focus&&cam.s>=startScale*.86&&Math.abs(cam.cx)<27&&Math.abs(cam.cz)<27;
 const terrain=zoomedOut?landGeo.core:landGeo;
 shownIsles=!isUp()?null:zoomedOut?[archipelago[0]]:archipelago;
 const rows=[{land:true,geo:terrain,x:0,y:0,z:0,r:0,c:15},...rowsFor(zoomedOut?src.filter(a=>submerged(a)||abs(a.x)<104&&abs(a.z)<83):src)];
 if(atPress()){rows.splice(1,0,...pressRows());drawTimber()}
 if((!drag||drag.hold&&!drag.active)&&!ride&&aim)rows.push(...rowsFor(aim.list,true));
 if(ride?.load)rows.push(...rowsFor(held(hero())));
 if(terrain.studs&&(gl||(!ride&&!drag&&!walk&&coarseUntil<now())))rows.splice(1,0,{x:0,z:0,y:0,r:0,c:15,land:true,geo:terrain.studs});
 if(drag?.plan?.list)rows.push(...rowsFor(drag.plan.list,true));
 for(let f of flying){
   const a=rowsFor([f.b])[0];a.rx=f.rate*f.t;a.r+=f.rot*f.t/Q;a.rz=f.rate*f.t*.63;rows.push(a)
 }
 if(gl)renderGL(rows);else renderCPU(rows);
 draw=cacheDirty=false
}
const point=(a,h=0)=>C.project(a.x,h,a.z);
function ellipse(p,w,h,stroke,fill,l=1.5){
 pen.beginPath();pen.ellipse(p.x,p.y,w,h,0,0,2*PI);
 if(fill){pen.fillStyle=fill;pen.fill()}
 if(stroke){pen.lineWidth=l;pen.strokeStyle=stroke;pen.stroke()}
}
function line(pts,color,l=1.4){
 pen.strokeStyle=color;pen.lineWidth=l;pen.beginPath();pts.forEach((p,i)=>i?pen.lineTo(p.x,p.y):pen.moveTo(p.x,p.y));pen.stroke()
}
function reticle(list,color){
 let b=bounds(list),a=list[0],h=b.y*.4+(a.alt||0)+.08;
 let w=b.w*.5+.51,d=b.d*.5+.51,angle=0;
 if(list.length===1&&a.name){let s=measure(a);w=s[0]*.5+.57;d=s[2]*.5+.57;angle=a.a}
 let pt=(x,z)=>{let [X,Z]=rot(x,z,angle);return C.project(b.x+X,h,b.z+Z)};
 pen.save();pen.shadowBlur=4;pen.shadowColor='#00232994';pen.lineCap='round';
 for(let x of [-1,1])for(let y of [-1,1])
   line([pt(x*Math.max(0,w-1.5),y*d),pt(x*w,y*d),pt(x*w,y*Math.max(0,d-1.5))],color,2.1);
 if(vehicle(a)&&!ride){
   let aa=Math.min(w*.54,1.12);line([pt(-aa,-d),pt(0,-d-aa*.78),pt(aa,-d)],color,2.3);
 }
 pen.restore()
}
function overlay(t){
 pen.clearRect(0,0,W,V);
 if(!ride&&dock==='edit'&&!drag?.active&&sel.length&&selected().length)reticle(selected(),'#ffed92');
 if(drag?.board)reticle([drag.board],'#89ffe8');
 if(aim&&(!drag||drag.hold&&!drag.active)&&!ride)reticle(aim.list,'#80fff5');
 if(drag?.plan)reticle(drag.plan.list,'#80fff5');
 if(drag?.active&&drag.list?.length&&!drag.plan&&!drag.board&&!drag.punch&&!(atPress()&&railSide(drag.p))&&drag.kind!=='pan'&&drag.p.y<V){
   ellipse(drag.p,15,15,'#ffdfb0','#bd3b1ab0',2);line([{x:drag.p.x-6,y:drag.p.y},{x:drag.p.x+6,y:drag.p.y}],'white',2)
 }
 if(activeSite&&!drag?.active){
  let p=point(activeSite,activeSite.y*.4+.22);
  ellipse(p,9,9,'#ffea73','#e6801c9c',2);
  ellipse(p,14+sin(t*.004)*1.6,14+sin(t*.004)*1.6,'#fffacbc0',null,1)
 }
 if(glow&&t-glow.t<480){
  let u=(t-glow.t)/480;pen.globalAlpha=clamp(1-u,0,1);
  let p=point(glow,glow.y*.4);ellipse(p,Math.max(0,18+45*u),Math.max(0,(18+45*u)*C.sp),'#c3fff7',null,2);pen.globalAlpha=1
 }
 if(ride&&padMove){
   let p=padMove.o;ellipse(p,45,45,'#ffffffab','#12333c69',1.3);
   ellipse({x:p.x-31*padMove.turn,y:p.y-31*padMove.drive},16,16,'#ffffff','#ffd757ce',1.2)
 }
 if(ride?.trim){
   let {o,dy}=ride.trim;line([{x:o.x,y:o.y-46},{x:o.x,y:o.y+46}],'#ffffffc9',2);
   ellipse({x:o.x,y:o.y-42*dy},12,12,'#fff','#92f4e5cf',1.2)
 }
 for(let p of trail){pen.globalAlpha=clamp(p.life*.23,0,1);ellipse(projectScene(p.x,.2,p.z),C.scale*.41,C.scale*.16,null,'#292b2e')}
 for(let p of puffs){pen.globalAlpha=clamp(p.life*.82,0,1);ellipse(projectScene(p.x,p.y,p.z),C.scale*p.r,C.scale*p.r,null,p.leaf?'#efa31b':'#fffadf')}
 pen.globalAlpha=1
}

let perspective=null,flightSea=null,skyColor=null,dawn=null,threeFog=null,beamLight=null;
const inChase=()=>!!(gl&&ride&&!atPress()&&followAngle&&!person(hero()));
function horizon(){
 perspective=new T.PerspectiveCamera(54,W/V,.25,660);
 threeFog=new T.FogExp2(0x95dcf2,.0052);
 skyColor=new T.Color(0x97daf0);
 const gg=new T.PlaneGeometry(1520,1520);gg.rotateX(-PI/2);
 flightSea=new T.Mesh(gg,new T.ShaderMaterial({
   uniforms:{clock:{value:0}},depthWrite:true,vertexShader:`
   varying vec3 v;
   void main(){v=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(v,1.);}`,
   fragmentShader:`
   varying vec3 v;uniform float clock;
   void main(){
     vec2 p=v.xz;float t=clock;
     float q=sin(p.y*.53+sin(p.x*.41+.8*t)+.91*t)*.5+sin(p.y*.93+sin(p.x*.6+3.)-t)*.21+.32*sin(p.y*2.3+p.x*.54+sin(p.y+p.x*.48)+t);
     vec3 c=mix(vec3(.007,.135,.21),vec3(.023,.53,.55),.52+.4*q);
     c+=vec3(.58,.72,.63)*smoothstep(.86,1.,q);
     c=mix(c,vec3(.304,.71,.88),smoothstep(70.,380.,length(cameraPosition-v)));
     gl_FragColor=vec4(c,1.);
     #include <colorspace_fragment>
   }`
 }));
 flightSea.position.y=-1.05;flightSea.visible=false;scene.add(flightSea)
}
function filmCamera(ortho){
 if(flightSea)flightSea.visible=false;scene.fog=null;scene.background=null;
 if(!inChase())return ortho;
 if(!perspective)horizon();
 const a=hero(),h=measure(a),plane=ride.air,portrait=W<V,up=(a.alt||0);
 const gap=plane?Math.max(42,34*V/W+14):Math.max(h[2],h[0],h[1]*1.3)*.93+15;
 const height=plane?gap*.43:h[1]*.72+gap*.32;
 const ahead=plane?16:8;
 const dx=sin(cam.yaw),dz=cos(cam.yaw);
 perspective.fov=plane?55:53;perspective.aspect=W/V;perspective.updateProjectionMatrix();
 perspective.position.set(a.x+dx*gap,up+height,a.z+dz*gap);
 perspective.lookAt(a.x-dx*ahead,up+(plane?8:h[1]*.38),a.z-dz*ahead);
 perspective.rotateZ(ride.roll*.19);perspective.updateMatrixWorld(true);
 flightSea.visible=true;flightSea.material.uniforms.clock.value=animT*.001;
 skyColor.set(gridDay?0x94d6f3:0x305381);threeFog.color.copy(skyColor);
 scene.background=skyColor;scene.fog=threeFog;return perspective
}
function rideCamera(a,snap=false){
 if(!ride||!a)return;
 const m=measure(a),d=Math.max(m[0],m[2]),air=ride.air;
 const goal=air?Math.min(W/86,V/79):person(a)?Math.min(W/36,V/31):Math.min(W/(d*1.58+24),V/(d+22));
 const yaw=followAngle&&!person(a)?(gl?a.a:ride.bearing):air?0:driveView.yaw;
 const pitch=air?.61:person(a)?.73:followAngle?.58:.7;
 const alpha=snap?1:ride.watch?.53:1-Math.exp(-9/120);if(!gl){cam.yaw=yaw;cam.pitch=pitch;cam.s=goal*ride.zoom}
 if(gl){cam.yaw+=wrap(yaw-cam.yaw)*alpha;cam.pitch=lerp(cam.pitch,pitch,alpha);}
 cam.s=lerp(cam.s,goal*ride.zoom,alpha);
 cam.cy=lerp(cam.cy,m[1]*.34+(a.alt||0)*.61,alpha);
 const lead=air?.54:followAngle?.34:.23;
 cam.cx=lerp(cam.cx,a.x+ride.vx*lead,alpha);
 cam.cz=lerp(cam.cz,a.z+ride.vz*lead,alpha);
 syncCam()
}
function projectScene(x,h,z){
 if(inChase()&&perspective){
  let v=new T.Vector3(x,h,z).project(perspective);
  return {x:(v.x+1)*W/2,y:(1-v.y)*V/2,behind:v.z>1||v.z< -1}
 }
 return C.project(x,h,z)
}
function ringCue(t,a){
 const g=gateAt(ride.gate),next=gateAt(ride.gate+1),b=gateAt(ride.gate-1);
 let theta=Math.atan2(next.z-b.z,next.x-b.x);
 if(!inChase()&&abs(sin(theta+cam.yaw))<.48)theta=-cam.yaw+(sin(theta+cam.yaw)<0?-.53:.53);
 const d=dist(a,g),p=projectScene(g.x,g.h,g.z);
 pen.save();
 const targetAngle=wrap(Math.atan2(a.x-g.x,a.z-g.z)-cam.yaw);
 if(!p.behind&&p.x>25&&p.x<W-25&&p.y>18&&p.y<V-18&&d>12){
   let ring=[],r=11.25;
   for(let n=0;n<=48;n++){
     let j=n*PI/24,v=projectScene(g.x-sin(theta)*r*cos(j),g.h+r*sin(j),g.z+cos(theta)*r*cos(j));ring.push(v)
   }
   if(!ring.some(p=>p.behind)){
     pen.lineJoin='round';pen.shadowColor='#ffb11a';pen.shadowBlur=12;
     line(ring,'#f9a52b',6.6);line(ring,'#fff6af',3.5);
     pen.shadowBlur=0;for(let i=0;i<48;i+=6)ellipse(ring[i],3.2,3.2,null,'#fffef4');
     let head=ring[12];pen.font='700 13px Body,sans-serif';pen.textAlign='center';pen.shadowColor='#053342';pen.shadowBlur=4;pen.fillStyle='white';pen.fillText(Math.round(d)+' studs',head.x,head.y-14)
   }
 }else{
   let dx=-sin(targetAngle),dy=-cos(targetAngle);
   let len=Math.min((W*.5-29)/(abs(dx)+.0001),(V*.5-30)/(abs(dy)+.0001));
   const x=clamp(W*.5+len*dx,27,W-27),y=clamp(V*.5+len*dy,25,V-25);
   ellipse({x,y},17,17,'#fff1a7','#063f4cdb',1);
   pen.translate(x,y);pen.rotate(-targetAngle);line([{x:-6,y:3},{x:0,y:-5},{x:6,y:3}],'#ffe168',3)
 }
 pen.restore()
}
function drawMap(a){
 const cv=$('map'),p=cv.getContext('2d');
 p.clearRect(0,0,420,315);p.fillStyle='#013740ce';p.strokeStyle='#d1ffff9c';p.lineWidth=3;
 p.beginPath();p.roundRect(4,4,411,305,28);p.fill();p.stroke();p.save();p.translate(210,157);p.scale(.81,.81);
 for(let isl of archipelago){
  const {x,z,u,v,cut}=isl;p.fillStyle='#79ba77';p.strokeStyle='#ffdc8b';p.lineWidth=5;
  p.beginPath();for(let [dx,dz] of [[u-cut,-v],[u,cut-v],[u,v-cut],[u-cut,v],[cut-u,v],[-u,v-cut],[-u,cut-v],[cut-u,-v]])p.lineTo(x+dx,z+dz);p.closePath();p.fill();p.stroke()
 }
 p.fillStyle='#407281';p.fillRect(-69,-45,138,15);p.fillRect(-75,4,150,12);
 if(ride.air){
  p.beginPath();for(let [x,z] of gates)p.lineTo(x,z);p.closePath();
  p.setLineDash([6,7]);p.strokeStyle='#fffae9ae';p.lineWidth=3;p.stroke();p.setLineDash([]);
  gates.forEach(([x,z],i)=>{p.beginPath();p.arc(x,z,ride.gate===i?13:5,0,2*PI);p.fillStyle=ride.gate===i?'#ffb000':'#fffce9';p.fill();if(ride.gate===i){p.lineWidth=4;p.strokeStyle='#fff8d0';p.stroke()}})
 }else{
  for(let obj of S.objs)if(vehicle(obj)||person(obj)){p.fillStyle=person(obj)?'#ffdf55':'#f8fcff';p.fillRect(obj.x-4,obj.z-4,8,8)}
 }
 p.translate(a.x,a.z);p.rotate(-a.a);p.beginPath();p.moveTo(0,-18);p.lineTo(13,13);p.lineTo(0,8);p.lineTo(-13,13);p.closePath();p.fillStyle='#ff633d';p.fill();p.strokeStyle='#fff';p.lineWidth=3;p.stroke();p.restore()
}
function extraOverlay(t){
 islandLabels();
 if(!gridDay&&!inChase()){
    for(let a of S.objs)if(a.c===46){
     let p=point(a,a.y*.4+1),r=clamp(C.scale*3,8,54);
     let glow=pen.createRadialGradient(p.x,p.y,0,p.x,p.y,r);glow.addColorStop(0,'#fff7ae');glow.addColorStop(.2,'#ffcd4381');glow.addColorStop(1,'#ff992000');ellipse(p,r,r,null,glow)
    }
 }
 if(!ride)return;
 const a=hero();if(!a)return;
 if(isUp())drawMap(a);
 if(ride.air){
   if(!inChase()){
     const shadow=point(a);ellipse(shadow,C.scale*9,C.scale*4,null,'#00242444');
   }
   for(let side of [-1,1]){
    const ls=ride.trace.map(b=>projectScene(b.x+side*cos(b.a)*measure(a)[0]*.475,b.h,b.z-side*sin(b.a)*measure(a)[0]*.475)).filter(p=>!p.behind);
    for(let j=1;j<ls.length;j++)line([ls[j-1],ls[j]],'rgba(230,253,255,'+(.42*j/ls.length)+')',1.7)
   }
   if(isUp()&&!ride.landing)ringCue(t,a)
 }
}

// The same physical yard, seen in relation to the four outer islands.
let islandView=-1;
const islandNames=['Up Back','Cottage Cove','Beacon Island','Twin Pines','North Buoy'];
const mapOpen=()=>isUp()&&islandView===0&&!ride;
function seeIslands(i=0){
 if(!isUp())return;
 focus=null;planView=false;islandView=i;
 if(i){
   const s=archipelago[i];
   cam.yaw=i===2?.31:.29;cam.pitch=i===2?.455:.68;
   cam.cx=s.x;cam.cz=s.z;cam.cy=3;
   cam.s=Math.min(W/(s.u*2+.72*s.v+11),V/(s.v*1.6+.6*s.u+17));
   if(i===2){cam.cy=5;cam.s=Math.min(W/(W<580?36:45),V/33)}
 }else{
   const portrait=W/V<1.05;
   cam.yaw=portrait?-PI/2+.075:.045;cam.pitch=.87;
   cam.cx=0;cam.cz=0;cam.cy=0;
   cam.s=Math.max(.2,Math.min((W-28)/(portrait?286:345),(V-58)/(portrait?270:219)));
 }
 syncCam()
}
function mapLabel(b){const p=point(b);return {x:clamp(p.x,50,W-50),y:Math.min(V-15,p.y+cam.s*(abs(sin(cam.yaw))*b.u+abs(cos(cam.yaw))*b.v)*C.sp+16)}}
function islandTaps(p){
 let best=Infinity,j=-1;
 archipelago.forEach((b,i)=>{
   let q=point(b),h=mapLabel(b),d=Math.min(cursorDist(p,q)-Math.max(22,cam.s*b.u),Math.max(abs(h.x-p.x)-45,abs(h.y-p.y)-15));
   if(d<best){j=i;best=d}
 });
 if(j<1||best>8){home();return}
 seeIslands(j);say(islandNames[j]+' · Drag a toy here.',2100)
}
function islandLabels(){
 if(!mapOpen()||drag?.active)return;
 pen.save();pen.font='bold '+(W<600?12:15)+'px Body,sans-serif';pen.fillStyle='#fff9e8';pen.textAlign='center';pen.shadowColor='#002933';pen.shadowBlur=4;pen.shadowOffsetY=1;
 for(let [i,b] of archipelago.entries()){
   const h=mapLabel(b);
   pen.fillText(islandNames[i],h.x,h.y)
 }
 pen.restore()
}

// The desk uses the same stud, plate height and right-handed axes as the harbour.
const atPress=()=>S?.mode==='type';
const vintage={body:'#85ae97',edge:'#a2c6ac',rim:'#709987',dark:'#415e53',coal:'#1f2223',steel:'#888e8a',white:'#f6edd5',red:'#bc352b',black:'#121619',chrome:'#c8cac1',gold:'#cea463'};
const pressThemes=[
 ['#89b29a','#a8cab0','#729886','#4c7162'],['#548d98','#83bdc3','#3b7586','#284e58'],
 ['#c65742','#df7960','#ac392c','#783122'],['#e6cf9c','#f8e6b9','#ccad79','#877551'],
 ['#353843','#555966','#2e323c','#191c27']];
const inkPad=['#242328','#bf342c'];
const PITCH=2.594;
const rowsABC=[
 ['123',...'QWERTYUIOP','↵'],
 ['LOCK',...'ASDFGHJKL','⌫'],
 ['SHIFT',...'ZXCVBNM',',','.','?','SHIFT'],[' ']
];
const rowsNums=[
 ['ABC',...'1234567890','↵'],
 ['LOCK',...'!@#$%&*()','⌫'],
 ['SHIFT','-','+','=','/','"',"'",";",':','_','!','SHIFT'],[' ']
];
const keyGrid=rowsABC.flatMap((row,l)=>row.map((key,j)=>({
 key,l,j,x:(j-(row.length-1)/2)*PITCH,h:[5.54,4.41,3.28,2.45][l],z:[3.56,6.33,9.1,11.72][l],
 rad:key.length===1?1.112:1.19,tag:'k'+l+'_'+j
})));
const printGeo={};
const V3=(x,y,z)=>new T.Vector3(x,y,z);
function forge(){
 const ps=[],cs=[],tmp=V3(),rgb=new T.Color();
 function mesh(g,col,x=0,y=0,z=0,quat=null){
   let p=g.attributes.position,ii=g.index?.array;rgb.set(col);
   for(let j=0,n=ii?ii.length:p.count;j<n;j++){
      tmp.fromBufferAttribute(p,ii?ii[j]:j);
      if(quat)tmp.applyQuaternion(quat);
      ps.push(tmp.x+x,tmp.y+y,tmp.z+z);cs.push(rgb.r,rgb.g,rgb.b)
   }
   g.dispose();
 }
 function face(a,b,c,d,col){
    rgb.set(col);for(let v of [a,b,d,b,c,d]){ps.push(...v);cs.push(rgb.r,rgb.g,rgb.b)}
 }
 function block(x,y,z,w,h,d,col,e=.047,rot=null){
   // Three spans per bevel give the tiles a soft mould line and a flat centre.
   let n=e?3:1,g=new T.BoxGeometry(w,h,d,n,n,n);
   if(e){
     e=Math.min(e,.495*Math.min(w,h,d));
     let p=g.attributes.position,v=V3(),core=V3(w/2-e,h/2-e,d/2-e);
     const f=(k,span)=>abs(k)<span*.42?Math.sign(k)*(span*.5-e):k;
     for(let i=0;i<p.count;i++){
       tmp.set(f(p.getX(i),w),f(p.getY(i),h),f(p.getZ(i),d));
       v.set(clamp(tmp.x,-core.x,core.x),clamp(tmp.y,-core.y,core.y),clamp(tmp.z,-core.z,core.z));
       tmp.sub(v).normalize().multiplyScalar(e).add(v);p.setXYZ(i,tmp.x,tmp.y,tmp.z)
     }
   }
   let q=rot?new T.Quaternion().setFromEuler(new T.Euler(...rot,'YXZ')):null;
   mesh(g,col,x,y,z,q)
 }
 function drum(x,y,z,r,h,col,axis='y',n=32,lo=r){
    let g=new T.CylinderGeometry(r,lo,h,n);
    if(axis==='x')g.rotateZ(-Q);else if(axis==='z')g.rotateX(Q);
    mesh(g,col,x,y,z)
 }
 function rod(a,b,r,col,n=10){
    const u=V3(...a),v=V3(...b),dir=v.clone().sub(u),c=u.add(v).multiplyScalar(.5);
    mesh(new T.CylinderGeometry(r,r,dir.length(),n),col,c.x,c.y,c.z,new T.Quaternion().setFromUnitVectors(V3(0,1,0),dir.normalize()))
 }
 function arc(x,y,z,r,w,depth,t0,t1,col,axis='z',n=24){
    const v=(t,dr,dz)=>axis==='z'?[x+cos(t)*(r+dr),y+sin(t)*(r+dr),z+dz]:[x+cos(t)*(r+dr),y+dz,z+sin(t)*(r+dr)];
    const edge=t=>[v(t,-w/2,-depth/2),v(t,w/2,-depth/2),v(t,w/2,depth/2),v(t,-w/2,depth/2)];
    let a=edge(t0);face(...a,col);
    for(let i=1;i<=n;i++){
      let b=edge(t0+(t1-t0)*i/n);
      for(let j=0;j<4;j++)face(a[j],a[(j+1)%4],b[(j+1)%4],b[j],col);
      a=b
    }
    face(...a,col)
 }
 const peg=(x,y,z,col,r=.306)=>drum(x,y+.087,z,r,.174,col,'y',14,r+.012);
 function done(){
   const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(ps,3));g.setAttribute('color',new T.Float32BufferAttribute(cs,3));g.computeVertexNormals();g.computeBoundingSphere();
   g.key='desk_'+g.id;return g
 }
 return {mesh,face,block,drum,rod,arc,peg,done}
}
function enamelCanvas(w,h,fn){
 const img=G.canvas(w,h),p=img.getContext('2d',{willReadFrequently:true});
 if(fn)fn(p,w,h);
 const art={img,p,tex:null,pixels:null,refresh(){
   if(!gl)art.pixels=p.getImageData(0,0,w,h).data;
   if(art.tex)art.tex.needsUpdate=true;
 }};
 art.refresh();return art
}
function decal(w,h,tilt,art,yaw=0){
 // local +z is the face. Tilt from vertical towards the viewer.
 const g=new T.PlaneGeometry(w,h);
 g.rotateX(-tilt);if(yaw)g.rotateY(yaw);
 const geo=g.toNonIndexed();g.dispose();geo.computeBoundingSphere();geo.key='label_'+geo.id;geo.art=art;
 return geo
}
function enamelMat(geo){
 const a=geo.art;if(a.mat)return a.mat;
 a.tex=new T.CanvasTexture(a.img);a.tex.colorSpace=T.SRGBColorSpace;a.tex.anisotropy=4;
 a.mat=new T.MeshBasicMaterial({map:a.tex,alphaTest:.47,side:T.FrontSide,toneMapped:false});
 return a.mat
}
const kitCache=new Map();
function machine(toolColor){
 if(kitCache.has(toolColor))return kitCache.get(toolColor);
 const [mint,light,shade,trim]=pressThemes[toolColor],{coal,steel,white,red,black,chrome,gold}=vintage;
 const map={};
 function group(k,fn){const b=forge();fn(b);map[k]=b.done()}
 group('frame',({block:B,drum:D,rod:R,arc:A,peg:P})=>{
   for(let s of [-1,1])for(let z of [-11.35,11.45]){
      D(s*15.05,.31,z,1.31,.58,black);D(s*15.05,.69,z,1.04,.23,steel)
   }
   B(0,.76,0,33.97,.78,26.75,trim,.36);
   B(0,1.07,.06,32.9,.49,25.8,coal,.22);
   // Split front tiles and quarter-round return corners.
   for(let i=-4;i<=4;i++)B(i*3.5,1.4,13.07,3.485,1.89,1.78,mint,.068);
   for(let s of [-1,1]){
     A(15.72*s,1.4,12.18,.9,1.77,1.86,s===1?0:Q,s===1?Q:PI,mint,'y',14);
     for(let j=0;j<6;j++){
       B(16.55*s,1.4,10.03-4.24*j,1.52,1.88,4.22,mint,.078);
       if(j>=3)B(16.55*s,4.55,10.03-4.24*j,1.5,4.47,4.22,shade,.055)
     }
     for(let i=0;i<3;i++){
       B(s*16.54,2.61+i*.61,9.65-i*3.09,1.54,1.52+1.15*i,3.13,mint,.065);
     }
     B(s*16.54,4.89,5.79,1.58,.76,12.88,light,.13,[.362,0,0]);
     B(s*15.62,2.03,6.74,.39,1.49,11.68,black,.09);
     B(s*15.51,4.17,-.49,.95,5.16,2.64,coal,.12)
   }
   B(0,2.06,12.06,31.6,.31,.64,coal,.095);
   B(0,3.82,-5.64,31.19,5.05,11.41,black,.09);
   B(0,4.33,-12.25,31.9,4.24,1.81,shade,.09);
   B(0,2,5.64,30.92,.38,11.69,'#363738',.05,[.144,0,0]);
   for(let j=-14;j<=14;j++){
      B(j,2.42,5.65,.88,.18,11.4,j%2?'#3b3d40':'#272a2c',.03,[.159,0,0])
   }
   for(let x=-14;x<=14;x+=2){
     B(x,4.95,.79,1.09,2.84,.53,coal,.016);
     D(x,5.39,1.13,.29,.32,steel,'z',12);D(x,5.39,1.31,.15,.1,black,'z',10)
   }
   for(let i=0;i<3;i++){
     let z=[3.56,6.33,9.1][i],y=[3.18,2.75,2.17][i];
     D(0,y,z-.18,.24,30.66,steel,'x',14);
     D(0,y-.27,z+.57,.18,30.66,black,'x',12)
   }
   for(let k of keyGrid){
     if(k.l===3)continue;
     B(k.x,k.h-1.68,k.z,.78,.49,1.57,'#151a1d',.06);
     R([k.x,k.h-1.27,k.z+.04],[k.x*.83,3.99,.8],.139,'#656765',8);
     D(k.x,k.h-.99,k.z,.47,1.42,'#2f3233','y',12);
     D(k.x,k.h-1.08,k.z,.62,.29,black,'y',14)
   }
   B(0,1.4,14.002,4.02,1.34,.18,trim,.09);
   B(0,1.4,14.097,3.78,1.15,.054,white,.023);
   B(0,1.4,14.139,3.65,1.022,.05,'#283733',.023);
   B(0,7.02,-6.06,34.28,.87,14.38,shade,.16);
   // Dark recessed well, under the curved hood.
   D(0,7.44,-5.33,6.24,.11,'#262a2c','y',52);
   for(let s of [-1,1]){
     D(11.52*s,7.49,-5.98,4.11,.67,mint,'y',48);
     D(11.52*s,7.86,-5.98,3.33,.29,trim,'y',40);
     D(11.52*s,8.4,-5.98,.51,1.58,steel,'y',16);
     for(let k=0;k<6;k++)B(s*(8.6+k*1.56),7.49,-10.93,1.545,.44,4.44,mint,.044);
     for(let i=0;i<5;i++){
        B(s*16.54,7.1,-11.65+2.79*i,1.53,1.12,2.766,mint,.054);
        if(i<2)for(let j=0;j<2;j++)P(s*16.54,7.67,-11.99+2.79*i+j,mint)
     }
     // Metal carriage rails.
     D(s*12.66,8.32,-11.86,.3,8.25,chrome,'x',20);
     B(s*14.52,8.24,-11.56,2.75,1.43,2.59,coal,.26);
     D(s*14.52,8.89,-11.58,.51,.28,steel)
   }
   for(let i=0;i<12;i++){
     B(-15.62+i*2.84,7.28,.31,2.826,1.02,1.85,mint,.059);
     B(-15.62+i*2.84,6.75,1.024,2.819,.29,.47,shade,.03);
   }
   for(let j=-1;j<=1;j++)for(let s of [-.51,.51]){
     D(j*9.48+s,7.21,1.273,.31,.15,mint,'z',20)
   }
   for(let s of [-1,1])for(let j=0;j<3;j++){
      B(s*(9.69+j*2.2),7.445,-1.06,2.18,.64,1.7,mint,.064)
   }
   // Keyboard escapement and fasteners.
   for(let s of [-1,1])for(let j=0;j<3;j++){
     D(s*16.58,3.41+j*1.03,10.58-3.1*j,.17,.057,trim,'y',12)
   }
 });
 group('hood',({block:B,drum:D,peg:P,arc:A})=>{
   // A segmented fairing arches around the type basket.
   for(let i=-5;i<=5;i++){
      let x=i*1.94,z=-.39-.016*x*x,turn=.032*x;
      B(x,8.15,z,2.022,1.57,1.78,mint,.26,[0,turn,0]);
      B(x,8.91,z-.055,2.027,.31,1.47,light,.145,[0,turn,0]);
      B(x,7.57,z+.18,2.03,.28,1.48,shade,.084,[0,turn,0])
   }
   for(let s of [-1,1]){
     B(10.8*s,8.11,-2.12,1.45,1.43,1.83,mint,.56,[0,s*.38,0]);
     D(10.83*s,8.88,-2.13,.317,.16,mint,'y',18)
   }
   B(0,8.18,.47,2.18,.88,.18,mint,.074);
   for(let s of [-1,1])D(s*.49,8.24,.598,.312,.157,mint,'z',22)
 });
 group('basket',({block:B,drum:D,rod:R,arc:A})=>{
   for(let i=-16;i<=16;i++){
     const t=i*.0875,u=sin(t),v=cos(t),a=[7.63*u,7.82,-7.96+6.43*v],b=[1.66*u,8.33,-7.99+1.65*v];
     R(a,b,.135,i%3?'#b9bbb7':'#858986');
     B(a[0],8,a[2],.39,.48,.77,i%3?'#a3a4a1':'#717372',.043,[0,t,0]);
     D(a[0],8.25,a[2],.098,.064,coal,'y',9);
     if(i%2===0)D(b[0],b[1],b[2],.155,.46,'#ded7c6','y',12)
   }
   const x0=0,h0=11.65,z0=-7.77;
   A(x0,h0,z0,2.46,1.96,.8,PI,2*PI,steel,'z',44);
   for(let k=0;k<4;k++)A(x0,h0,z0+.48,3.05,.85,.34,PI+k*PI*.25+.006,PI+(k+1)*PI*.25-.006,white,'z',14);
   for(let k=0;k<3;k++)A(x0,h0,z0+.48,1.32,.67,.38,PI+k*PI/3+.015,PI+(k+1)*PI/3-.015,white,'z',11);
   for(let j=-2;j<=2;j++){
     const t=1.5*PI+j*.525;
     D(cos(t)*2.16,h0+sin(t)*2.16,z0+.5,.269,.166,'#6f7373','z',20);
     D(cos(t)*2.16,h0+sin(t)*2.16,z0+.586,.127,.02,coal,'z',16)
   }
   for(let s of [-1,1]){
     B(1.25*s,11.49,-7.75,.68,1.73,.62,chrome,.1,[0,0,-.21*s]);
     B(1.45*s,12.33,-7.75,.55,.48,.66,white,.08)
   }
   B(0,10.31,-7.12,2.3,.56,.32,white,.067)
 });
 group('spool',({block:B,drum:D,arc:A,peg:P})=>{
   D(0,.16,0,3.35,.31,'#101417','y',48);
   D(0,.99,0,3.17,1.58,'#232528','y',48);
   for(let j=0;j<8;j++)D(0,.42+j*.171,0,3.184,.054,'#121419','y',44);
   D(0,1.93,0,3.37,.43,'#111619','y',56,3.38);
   D(0,2.19,0,3.26,.17,'#292d2e','y',56,3.37);
   D(0,2.28,0,2.95,.055,'#171b1e','y',56);
   for(let j=0;j<7;j++){
     let t=j*2*PI/7;
     A(0,2.31,0,2.08,.93,.056,t+.11,t+.725,'#0b0c0e','y',9);
     B(1.81*sin(t),2.315,1.81*cos(t),.24,.143,2.39,'#2b3030',.046,[0,t,0])
   }
   D(0,2.36,0,.89,.29,coal);D(0,2.61,0,.66,.37,'#353939');D(0,2.83,0,.447,.247,black);
   B(0,2.96,0,.66,.069,.124,'#5f6059',.02);
   P(.92,2.36,0,gold,.169)
 });
 group('ribbon',({block:B,drum:D,rod:R})=>{
   for(let s of [-1,1]){
     let start=[s*11.5,9.72,-7.99],end=[s*2.21,11.76,-8.96];
     for(let q=0;q<2;q++){
       B(6.88*s,10.77+(q===0?.29:-.29),-8.48,9.68,.599,.142,q===0?'#17161a':'#b82723',.015,[0,-.105*s,-s*.209]);
       B(s*1.12,11.76+(q===0?.29:-.29),-8.98,2.25,.588,.15,q===0?'#17161a':'#ac1e1b',.01)
     }
     R([s*8.78,7.88,-7.93],[s*8.78,11.17,-7.93],.152,chrome);
     D(s*8.78,11.2,-7.93,.301,.18,coal)
   }
 });
 group('platen',({drum:D,block:B,peg:P})=>{
   D(0,9.41,-11.75,1.57,27.55,coal,'x',40);
   D(0,9.41,-11.75,.42,35,chrome,'x');
   B(0,7.94,-12.73,27.8,.73,1.74,black,.16);
   for(let s of [-1,1]){
     D(12.91*s,9.41,-11.75,1.71,.57,'#3d4243','x',32);
     D(13.55*s,9.41,-11.75,1.58,.6,chrome,'x',32);
     B(14.55*s,9.53,-11.75,1.97,3.57,3.67,mint,.64);
     D(15.56*s,9.41,-11.75,.84,.43,shade,'x',26);
     D(17.15*s,9.41,-11.75,1.2,1.33,black,'x',32);
     for(let i=0;i<5;i++)D((16.58+i*.274)*s,9.41,-11.75,1.25,.141,'#393c3d','x',36);
     D(17.86*s,9.41,-11.75,.54,.14,steel,'x',28)
   }
 });
 group('lever',({block:B,rod:R,drum:D})=>{
   D(-15.35,10.96,-11.6,.6,.74,steel);
   B(-17.12,11.38,-11.67,4.1,.38,.78,chrome,.075);
   B(-19,11.24,-7.89,.494,.56,8.17,chrome,.106);
   B(-19,11,-3.88,.56,1.6,2.38,'#d1d2c8',.173);
   B(-19,10.97,-2.68,.53,1.46,.162,steel,.069);
   D(-18.97,11.59,-11.62,.214,.13,coal,'y',18)
 });
 group('selector',({block:B})=>{
   B(15.05,7.885,-1.39,1.01,.173,2.33,'#2b302e',.04);
   for(let [i,c] of [red,white,black].entries())B(15.9,7.882,-2.13+i*.74,.74,.18,.723,c,.023)
 });
 group('toggle',({block:B})=>B(15.04,8.08,-1.46,.949,.48,.622,chrome,.118));
 for(let type of ['alpha','special','return','accent','space']){
    const r=type==='alpha'?1.112:1.19;
    group(type,({block:B,drum:D})=>{
     if(type==='space'){
       B(0,-.374,0,17.43,.717,1.67,black,.32);
       for(let i of [-1,1])D(8.161*i,-.374,0,.82,.663,black);
       B(0,-.09,0,16.89,.23,1.53,'#25282a',.11);
       return
     }
     D(0,-.772,0,.598,.8,black,'y',14,.513);
     D(0,-.453,0,.809,.328,'#393b3b','y',16,.69);
     D(0,-.29,0,r,.24,'#151819','y',34,r-.18);
     D(0,-.136,0,r,.17,white,'y',34);
     D(0,-.041,0,r-.05,.077,'#eee4cd','y',40,r);
     D(0,.009,0,r-.109,.056,type==='return'?red:type==='accent'?gold:'#202024','y',40)
    })
 }
 group('slug',({block:B,rod:R})=>{
   R([0,0,0],[0,0,-5.4],.16,steel,10);
   B(0,.19,-5.41,.71,.66,.8,chrome,.067);B(0,.21,-5.835,.543,.5,.11,black,.021)
 });
 group('cursor',({block:B})=>{B(0,0,0,.09,.78,.14,red,.024);B(0,.365,0,.5,.109,.14,red,.023)});
 group('guide',({block:B})=>{
   B(0,12.195,-10.03,20.98,.406,.44,'#cdc7b9',.086);
   for(let i=-19;i<=19;i++)B(i*.5,12.27,-9.78,.032,i%5?.151:.31,.05,'#413e34',0)
 });
 kitCache.set(toolColor,map);return map
}

// A sheet is a sequence of Unicode characters. The ribbon colour belongs to the
// strike. Soft-wrapped lines are a view, so text exports never gain extra returns.
const pressSlot=slot+'-sheets', COL=34,LX=1140,marginX=94,stepX=28,linePx=60;
function virgin(){return {text:[],pos:0,headed:true}}
let manuscript={pages:[virgin()],index:0,ink:0,body:0,spells:true};
try{
 const saved=JSON.parse(localStorage.getItem(pressSlot));
 if(saved?.pages?.[saved.index]?.text)manuscript=saved
}catch{}
const sheet=()=>manuscript.pages[manuscript.index],plain=()=>sheet().text.map(a=>a[0]).join('');
let notesPast=[],notesNext=[],latest='type',freshPage=0;
const ps={
 view:'desk',lock:false,shift:false,num:false,feed:0,slide:0,target:0,carTime:0,
 hits:new Map(),stroke:0,typed:0,spin:0,retract:0,cache:new Map(),artKey:'',paper:null,
 dirty:true,version:1,point:null,remote:null,scroll:0,feedTime:0,hot:null,burst:0,
 lift:0,detach:new Map(),mode:0,last:0,tools:false,hand:false,order:null,archived:false
};
function storeSheets(){
 try{localStorage.setItem(pressSlot,JSON.stringify(manuscript));return true}
 catch{if(!ps.warned){say('Storage full. Save a copy from Pages.');ps.warned=1}return false}
}
function layout(page=sheet()){
 let rows=[[]],starts=[0],sel=0,cl=0,c=0,i=0;
 for(let unit of page.text){
   if(unit[0]==='\n'){rows.push([]);starts.push(i+1);c=0}
   else {
     rows[rows.length-1].push(unit);
     if(++c===COL){rows.push([]);starts.push(i+1);c=0}
   }
   i++;
   if(i<=page.pos){sel=rows.length-1;cl=c}
 }
 return {rows,starts,sel,cl}
}
function rememberSheet(){
 latest='type';notesPast.push({num:manuscript.index,page:copy(sheet())});notesNext=[];
 let count=0;
 for(let i=notesPast.length-1;i>=0;i--){
   count+=notesPast[i].page.text.length;
   if(count>90000||notesPast.length-i>90){notesPast.splice(0,i+1);break}
 }
}
function refreshPrint(scroll=true){
 focusScroll=-1;
 const p=layout();ps.version++;ps.dirty=true;draw=true;
 if(scroll){
    if(p.sel<ps.scroll)ps.scroll=p.sel;
    if(p.sel>=ps.scroll+21)ps.scroll=p.sel-20
 }
 ps.target=-p.cl*.147;
 if(!ps.carTime)ps.slide=ps.target;
 if($('transcript'))$('transcript').value=plain();
 storeSheets()
}
function revertPrint(redone=false){
 const src=redone?notesNext:notesPast,dest=redone?notesPast:notesNext;
 const i=src.pop();if(!i){say(redone?'No later changes.':'No earlier changes.');return}
 dest.push({num:i.num,page:copy(manuscript.pages[i.num])});manuscript.index=i.num;manuscript.pages[i.num]=i.page;
 refreshPrint();drawEdges();sound('turn')
}
function getPage(delta,fresh=false){
 if(fresh){manuscript.pages.push(virgin());manuscript.index=manuscript.pages.length-1;ps.retract=now();freshPage=now();clack('new')}
 else{manuscript.index=clamp(manuscript.index+delta,0,manuscript.pages.length-1);clack('roll')}
 ps.scroll=0;ps.carTime=now();refreshPrint();latest='type';drawEdges()
}
function movePrint(op){
 const d=sheet(),{rows,starts,sel,cl}=layout();
 let to=d.pos;
 if(op==='ArrowLeft')to--;if(op==='ArrowRight')to++;
 if(op==='ArrowUp'||op==='ArrowDown'){
   let dest=clamp(sel+(op==='ArrowUp'?-1:1),0,rows.length-1);
   to=starts[dest]+Math.min(cl,rows[dest].length)
 }
 if(op==='Home')to=starts[sel];if(op==='End')to=starts[sel]+rows[sel].length;
 d.pos=clamp(to,0,d.text.length);ps.carTime=now();refreshPrint()
}
function paperPoint(p,scrollDy=0){
 if(ps.view!=='read'||!ps.paper)return;
 const q=C.plane(p.x,p.y,.06);
 const {rows,starts}=layout();
 let i=clamp(ps.scroll+round((q.z/19.8*LX+ps.paper.h/2-ps.paper.line0+13)/linePx),0,rows.length-1);
 let j=clamp(round((q.x/19.8*LX+LX/2-marginX)/stepX),0,rows[i].length);
 sheet().pos=starts[i]+j;refreshPrint();clack('tick')
}
function changeInk(){
 manuscript.ink=1-manuscript.ink;
 clack('toggle');storeSheets();draw=true;drawEdges();
 say(manuscript.ink?'Red ribbon':'Black ribbon',1050)
}
function typeName(k){
 let v=(ps.num?rowsNums:rowsABC)[k.l][k.j];
 if(ps.num&&ps.shift&&k.l===2&&k.j===1)v='_';
 if(v.length===1&&ps.shift){
    const pair={',':';','.':':','?':'/','1':'!','2':'@','3':'#','4':'$','5':'%','6':'^','7':'&','8':'*','9':'(','0':')'};
    if(pair[v])v=pair[v]
 }
 return v
}
function showKey(v){
 const tags={'Enter':'↵','Backspace':'⌫','Shift':'SHIFT','CapsLock':'LOCK'};
 return keyGrid.find(k=>typeName(k)===(tags[v]||v.toUpperCase()))||keyGrid.find(k=>k.key===v.toUpperCase())
}
function markPressed(k,held=false){
 if(k&&!held)hopToKey(k);
 if(k)ps.hits.set(k.tag,{t:now(),held});draw=true
}
function pressKey(k){
 const value=typeName(k);markPressed(k);
 if(value==='LOCK'){ps.lock=!ps.lock;clack('toggle');return}
 if(value==='SHIFT'){ps.shift=!ps.shift;clack('toggle');return}
 if(value==='123'||value==='ABC'){ps.num=!ps.num;ps.shift=false;clack('toggle');return}
 writeStrike(value==='↵'?'\n':value==='⌫'?'Backspace':ps.shift!==ps.lock?value:value.toLowerCase(),false);
 ps.shift=false;
}
function writeStrike(word,keysOn=true,paste=false){
 if(!word||screening)return;
 if(ps.view==='parts'){say('Fit the parts first, or tap Assemble.',1600);return}
 if(!paste&&keysOn)markPressed(showKey(word==='\n'?'Enter':word));
 if(!paste&&word==='Tab')word='    ';
 const p=sheet(),oldPos=p.pos;
 if(!paste&&((word==='Backspace'&&!p.pos)||(word==='Delete'&&p.pos===p.text.length))){clack('tick');return}
 const before=layout(),line=before.rows[before.sel].map(k=>k[0]).join('');
 rememberSheet();
 if(!paste&&word==='Backspace')p.text.splice(--p.pos,1);
 else if(!paste&&word==='Delete')p.text.splice(p.pos,1);
 else{
    const chars=Array.from(word.replace(/\r\n?/g,'\n').replace(/\t/g,'    ')).map(c=>[c,manuscript.ink]);
    p.text=p.text.slice(0,p.pos).concat(chars,p.text.slice(p.pos));p.pos+=chars.length
 }
 const {rows,sel,cl}=layout();
 ps.carTime=now();ps.spin+=.147*(oldPos>p.pos?-1:1);
 const ret=sel!==before.sel||word==='\n';
 if(ret){ps.retract=ps.carTime;clack('return');ps.feedTime=ps.carTime}
 else if(word!==' '&&word!=='Backspace'&&word!=='Delete'){
   ps.stroke=ps.carTime;ps.typed=word.codePointAt(0)%11-5;clack('key');
   if(cl===COL-4)clack('bell')
 }else clack('tick');
 if(!paste&&word==='\n'&&manuscript.spells&&!['keys','read'].includes(ps.view)&&oldPos===p.text.length-1)conjure(line);
 refreshPrint();if((notesPast.length===1||notesNext.length===0&&$('menu').querySelector('[data-do=redoLetter]')||!$('menu').querySelector('[data-do=undoLetter]'))&&dock==='home')drawEdges()
}
let typeAudio;
function clack(kind){
 if(!K.soundSwitch())return;
 try{
   const a=typeAudio??=new (window.AudioContext||window.webkitAudioContext)();
   if(a.state==='suspended')a.resume().catch(()=>{});
   const t=a.currentTime;
   function tone(freq,when,time,vol,type='sine',end=freq){
     let o=a.createOscillator(),gain=a.createGain();
     o.type=type;o.frequency.setValueAtTime(freq,t+when);o.frequency.exponentialRampToValueAtTime(end,t+when+time);
     gain.gain.setValueAtTime(.0001,t+when);gain.gain.exponentialRampToValueAtTime(vol,t+when+.002);gain.gain.exponentialRampToValueAtTime(.0001,t+when+time);
     o.connect(gain);gain.connect(a.destination);if(cinemaBus)gain.connect(cinemaBus);o.start(t+when);o.stop(t+when+time+.01)
   }
   function scratch(when,time,vol,fq){
     let b=a.createBuffer(1,Math.ceil(a.sampleRate*time),a.sampleRate),d=b.getChannelData(0);
     for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*vol*(1-i/d.length)**2;
     let src=a.createBufferSource(),filter=a.createBiquadFilter();src.buffer=b;filter.type='bandpass';filter.frequency.value=fq;filter.Q.value=1.23;src.connect(filter);filter.connect(a.destination);if(cinemaBus)filter.connect(cinemaBus);src.start(t+when)
   }
   switch(kind){
    case 'return':case 'new':case 'roll':
      scratch(.01,.292,.21,kind==='new'?2810:820);
      for(let n=0;n<9;n++)tone(730+20*n,.018*n,.025,.026,'square',550);
      tone(270,.158,.122,.084,'triangle',90);if(kind==='return')tone(1610,.012,.47,.047);break;
    case 'bell':tone(1663,0,.85,.071);tone(3353,.002,.35,.018);break;
    default:{
      const v=kind==='key'?1:.64;scratch(0,.031,.52*v,2471);tone(250+Math.random()*57,0,.073,.085*v,'triangle',95);
      scratch(.048,.033,.37*v,1125);tone(1080,.044,.051,.024*v,'sine',836)
    }
   }
 }catch{}
}
function brightPaper(p,w,h){
 p.fillStyle='#f9f2df';p.fillRect(0,0,w,h);
 let f=p.createLinearGradient(0,0,w,0);f.addColorStop(0,'#d3c6a233');f.addColorStop(.09,'#fffef744');f.addColorStop(.56,'#fffdfa6b');f.addColorStop(1,'#d8d0b633');p.fillStyle=f;p.fillRect(0,0,w,h);
 let seed=37;for(let i=0;i<w*h/300;i++){
   seed=(Math.imul(seed,1664525)+1013904223)>>>0;
   p.fillStyle=i%2?'#77583112':'#ad864309';p.fillRect((seed&65535)/65536*w,(seed>>>16)/65536*h,1+(i%4),1)
 }
}
function letterhead(p,y){
 p.save();p.translate(0,y);
 p.fillStyle='#9f3f31';p.textAlign='left';p.font='bold 56px Georgia,serif';p.fillText('Beacon Island',marginX,111);
 p.font='bold 21px Mono,monospace';p.fillStyle='#4a5247';p.fillText('P O S T   &   T E L E G R A P H',marginX,157);
 p.fillStyle='#be6352';p.fillRect(marginX,199,LX-2*marginX,3);
 p.fillStyle='#b19a72';p.fillRect(marginX,207,LX-2*marginX,1.5);
 p.save();p.translate(LX-marginX-70,110);p.rotate(-.084);
 p.strokeStyle='#b94639';p.fillStyle='#b94639';p.lineWidth=4;
 p.beginPath();p.arc(0,0,68,0,2*PI);p.stroke();
 p.lineWidth=2;p.beginPath();p.arc(0,0,60,0,2*PI);p.stroke();
 for(let k of [-1,1]){
   p.beginPath();p.moveTo(k*15,-23);p.lineTo(k*44,-34);p.lineTo(k*44,-18);p.closePath();p.fill()
 }
 p.fillRect(-12,-29,24,10);p.fillRect(-16,-17,32,4);
 p.beginPath();p.moveTo(0,-47);p.lineTo(16,-32);p.lineTo(-16,-32);p.fill();
 for(let i=0;i<3;i++)p.fillRect(-10-i*2,-10+i*16,20+4*i,10);
 p.fillRect(-25,37,50,4);
 for(let j=-1;j<=1;j++){p.beginPath();for(let x=-181;x<-49;x++)p.lineTo(x,j*15+5*cos(x*.077));p.stroke()}
 p.restore();p.restore()
}
const PPH=1612;
function paintSheet(p,h,read,output=false){
 const d=sheet(),info=layout(),n=info.sel,rises=Math.max(0,n-1);
 brightPaper(p,LX,h);
 p.save();const dy=read?ps.scroll*linePx:rises*linePx;
 if(d.headed)letterhead(p,-dy);
 const baseline=d.headed?292:read?132:292;
 p.font='bold 45px Mono,monospace';p.textAlign='center';p.textBaseline='alphabetic';
 for(let j=0;j<info.rows.length;j++){
    if(read&&!output&&(j<ps.scroll||j>=ps.scroll+21))continue;
    let y=baseline+j*linePx-dy;
    if(y<-30||y>h+42)continue;
    for(let [i,[v,c]] of info.rows[j].entries()){
       const u=(i*31+j*17)%13;
       p.fillStyle=inkPad[c];p.globalAlpha=.89+u*.008;
       p.fillText(v,marginX+(i+.5)*stepX,y+.14*(u-6),stepX*1.3)
    }
 }
 p.restore();
 if(!output){
    let cy=baseline+n*linePx-dy;
    if(cy>20&&cy<h&&(!read||n>=ps.scroll&&n<ps.scroll+21)){p.fillStyle='#bd4935';p.fillRect(marginX+info.cl*stepX,cy-39,4.6,49)}
    if(!read){
      const g=p.createLinearGradient(0,h-169,0,h);g.addColorStop(0,'#43352a00');g.addColorStop(.58,'#69544036');g.addColorStop(1,'#20170e88');p.fillStyle=g;p.fillRect(0,h-170,LX,170)
    }
 }
 if(read){
   p.fillStyle='#f9f2df';p.fillRect(0,h-99,LX,99);p.fillStyle='#856f59';p.font='20px Mono,monospace';p.textAlign='right';
   p.fillRect(marginX,h-86,LX-2*marginX,1.5);
   p.fillText('Nº '+String(manuscript.index+1).padStart(3,'0'),LX-marginX,h-45);
   if(!output&&info.rows.length>21){p.textAlign='left';p.fillText('LINES '+(ps.scroll+1)+' – '+Math.min(ps.scroll+21,info.rows.length)+' / '+info.rows.length,marginX,h-45)}
 }
 return baseline
}
function currentPrint(read){
 const id=read+'_'+ps.version+'_'+ps.scroll;
 if(ps.paper&&ps.artKey===id)return ps.paper;
 const target=read?PPH:575;
 let p=ps.paper;
 if(!p||p.h!==target){
    if(p){p.art.tex?.dispose();p.art.mat?.dispose();p.geo.dispose()}
    const art=enamelCanvas(LX,target);
    const geo=decal(19.8,target*19.8/LX,read?Q:.339,art);
    p=ps.paper={h:target,art,geo}
 }
 ps.artKey=id;p.line0=paintSheet(p.art.p,target,read);p.art.refresh();return p
}
function giveFile(blob,suffix){
 let link=document.createElement('a');link.href=URL.createObjectURL(blob);link.download='Beacon-Letter-'+String(manuscript.index+1).padStart(2,'0')+'.'+suffix;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(link.href),15000)
}
function exportPaper(asText=false){
 if(asText){giveFile(new Blob([plain()],{type:'text/plain;charset=utf-8'}),'txt');return}
 const info=layout(),h=Math.max(PPH,460+linePx*info.rows.length);
 if(h>30000){say('This letter is too tall for an image. Save as text.');return}
 let can=G.canvas(LX,h),start=ps.scroll;ps.scroll=0;paintSheet(can.getContext('2d'),h,true,true);ps.scroll=start;
 can.toBlob(b=>{if(b)giveFile(b,'png');else say('Save as text for a very long letter.')},'image/png')
}
async function copyLetter(){
 try{await navigator.clipboard.writeText(plain());say('Letter copied.')}
 catch{let e=$('transcript');e.value=plain();e.focus();e.select();const ok=document.execCommand('copy');e.blur();say(ok?'Letter copied.':'Choose Text to save a copy.')}
}


// Coordinates below are expressed in studs. A detached unit carries every
// visible piece belonging to it, including its legends and the moving carriage.
const stations={
 platen:{title:'Carriage',pivot:[0,10,-12],out:[0,3,-16]},
 lever:{title:'Return lever',pivot:[-19,11,-7],out:[-11,0,-8]},
 leftReel:{title:'Left spool',pivot:[-11.52,9,-6],out:[-12,0,-3]},
 rightReel:{title:'Right spool',pivot:[11.52,9,-6],out:[13,0,-1]},
 ribbon:{title:'Ribbon',pivot:[0,11,-8],out:[2,2,-11]},
 basket:{title:'Type basket',pivot:[0,9,-6],out:[26,0,-11]},
 hood:{title:'Hood',pivot:[0,8,0],out:[-24,-1,11]},
 keyboard:{title:'Keyboard',pivot:[0,4,7],out:[0,0,17]}
};
const stationFor=s=>s.unit?'keyboard':({paper:'platen',guide:'platen',toggle:'selector'}[s.press]||s.press);
function inkLegend(v){
 if(printGeo[v])return printGeo[v];
 const plaque=v==='SYSTEM';
 const img=enamelCanvas(plaque?512:140,140,(p,w,h)=>{
    p.fillStyle='#fff7dd';p.textAlign='center';p.textBaseline='middle';
    if(plaque){p.fillStyle='#24332e';p.fillRect(0,0,w,h);p.fillStyle='#fff5dd';p.font='bold 107px monospace';p.fillText('SYSTEM',256,75);return}
    if(v==='↵'||v==='⌫'){
      p.lineWidth=7;p.lineCap='round';p.lineJoin='round';p.strokeStyle=p.fillStyle;
      p.beginPath();
      if(v==='↵'){p.moveTo(103,40);p.lineTo(103,78);p.lineTo(35,78);p.lineTo(59,55);p.moveTo(35,78);p.lineTo(59,101)}
      else{p.moveTo(22,70);p.lineTo(49,40);p.lineTo(110,40);p.lineTo(110,100);p.lineTo(49,100);p.closePath();p.moveTo(65,58);p.lineTo(89,82);p.moveTo(89,58);p.lineTo(65,82)}
      p.stroke();return
    }
    if(v==='SHIFT'||v==='LOCK'){
       p.font='bold 29px Arial,sans-serif';p.fillText('SHIFT',70,54);p.fillText(v==='LOCK'?'LOCK':'KEY',70,87)
    }else{
       p.font=v.length>1?'bold 42px Arial,sans-serif':'bold 84px Arial,sans-serif';
       p.fillText(v,70,75,112)
    }
 });
 return printGeo[v]=decal(plaque?3.52:2.02,plaque?.957:2.02,plaque?0:Q,img)
}
function pressRows(){
 const rows=[],t=now(),separate=ps.view==='parts';
 if(!separate&&ps.view!=='read'&&(C.x+29*C.scale<0||C.y+22*C.scale<0||C.x-29*C.scale>W||C.y-44*C.scale>V))return rows;
 function add(part,geo,x=0,y=0,z=0,angle=0,active=false,key=null,legend=false){
    let ref={id:'tw_'+part+(legend?'_letter':''),press:part,unit:key};
    const tag=stationFor(ref),offset=separate?ps.detach.get(tag):null;
    if(offset){x+=offset[0];y+=offset[1];z+=offset[2]}
    rows.push({ref,geo,x,y:y/.4,z,c:15,r:-angle/Q,active:active||!!offset})
 }
 if(ps.view==='read'){add('paper',currentPrint(true).geo,0,.06,0,0,true);return rows}
 const body=machine(manuscript.body);
 add('frame',body.frame);add('system',inkLegend('SYSTEM'),0,1.4,14.185);
 add('hood',body.hood);add('basket',body.basket);
 const slide=separate?0:ps.slide;
 const kick=ps.retract?Math.sin(PI*clamp((t-ps.retract)/290,0,1)):0;
 const lift=ps.stroke?Math.sin(PI*clamp((t-ps.stroke)/160,0,1)):0;
 add('platen',body.platen,slide,0,0,0,true);
 add('guide',body.guide,slide,0,0,0,true);
 add('lever',body.lever,slide+.5*kick,-.9*kick,kick*1.1,0,true);
 if(!separate){
   const feed=freshPage?clamp(1-(t-freshPage)/340,0,1):0;
   add('paper',currentPrint(false).geo,slide,14.4-.19*kick-3.1*feed,-11.91+.88*feed,0,true);
   add('cursor',body.cursor,slide+(-8.22+layout().cl*.486),12.49,-9.68,0,true)
 }
 add('leftReel',body.spool,-11.52,8,-5.98,ps.spin,true);
 add('rightReel',body.spool,11.52,8,-5.98,-ps.spin,true);
 add('ribbon',body.ribbon,0,.59*manuscript.ink+lift*.19,0,0,true);
 add('selector',body.selector);add('toggle',body.toggle,0,0,manuscript.ink?-.74:.74,0,true);
 if(lift>0&&!separate){
   const k=round(lift*16);let g=ps.cache.get(k);
   if(!g){g=body.slug.clone().rotateX(.17+.86*k/16);ps.cache.set(k,g)}
   add('basket',g,ps.typed*.42*(1-lift),8.34,-5.63,.28*ps.typed*(1-lift),true)
 }
 for(let k of keyGrid){
   const v=typeName(k),a=ps.hits.get(k.tag),lit=(v==='LOCK'&&ps.lock||v==='SHIFT'&&ps.shift);
   let u=a?clamp((t-a.t)/185,0,1):1,dip=a?.held?.46:.45*(1-u*u)*(1-u*u),height=k.h-dip;
   const g=k.l===3?body.space:lit?body.accent:v==='↵'?body.return:k.rad>1.13?body.special:body.alpha;
   add(k.tag,g,k.x,height,k.z,0,true,k);
   if(k.l!==3)add(k.tag,inkLegend(v),k.x,height+.053,k.z,0,true,k,true)
 }
 return rows
}
function pressTick(t,dt){
 flyCrew(t);
 if(atKeys()){
   advanceFilm(t);
   const active=crewHands.some(k=>k&&t-k.t<600)||focusDrag||portraitSpots.some(r=>t-r.hello<830)||t%9300>=8610;
   if(t-portraitAt>(active?16:screening&&!screening.finished?40:148))draw=true
 }
 if(!ps.initialized){ps.initialized=true;ps.slide=ps.target}
 let active=false;
 for(const [id,a] of ps.hits){
   if(!a.held&&t-a.t>190||t-a.t>2400)ps.hits.delete(id);
   active=true
 }
 if(abs(ps.slide-ps.target)>.002){
    ps.slide=lerp(ps.slide,ps.target,preferLow?1:1-Math.exp(-(t-ps.retract<360?18:40)*dt));active=true
 }
 if(ps.stroke||ps.retract||freshPage){
   if(t-ps.stroke>173)ps.stroke=0;
   if(t-ps.retract>306)ps.retract=0;
   if(t-freshPage>356)freshPage=0;
   active=true
 }
 if(active)draw=true
}
function pressHome(){
 const phone=W<630,low=V<485;
 const view=ps.view;
 let scale=Math.min((W-(phone?6:144))/(phone?50:51.2),(V-(phone?123:84))/34.3);
 if(!phone)scale=Math.min(scale,(V-(low?76:120))/34.3);
 Object.assign(cam,{cx:0,cy:8.17-(phone?0:.81),cz:0,yaw:phone?.105:.224,pitch:phone?.735:.652,s:scale});
 if(view==='read'){
    Object.assign(cam,{yaw:0,pitch:1.569,cy:.06,s:Math.min((W-(phone?18:185))/19.8,(V-(phone?218:64))/28)})
 }else if(view==='parts'){
    Object.assign(cam,{yaw:.065,pitch:.907,cy:6.93,cz:-2,s:Math.min((W-(phone?10:146))/73,(V-(phone?157:122))/60)})
 }else if(view==='keys'){
    Object.assign(cam,{yaw:0,pitch:1.127,cy:4.5,cz:5.56,s:Math.min((W-(phone?7:156))/34.7,(V-(phone?140:104))/21.6)})
 }else if(view==='play'){
    Object.assign(cam,{yaw:.112,pitch:.89,cy:4,s:Math.min((W-(phone?13:108))/(phone?68:87),(V-83)/60)})
 }
 if(view==='desk'&&phone&&V>W*1.43){cam.pitch=.84;cam.cy=7.95}
 if(low&&V<360)cam.s=Math.max(cam.s,Math.min(W/66,V/49));
 cam.s=Math.max(.9,cam.s);
 startScale=cam.s;syncCam()
}
// The drawing surfaces share the same screen centre, including when the spread
// opens. Wood is generated only on a change of size, lamp or world.
let walnut='',woodPattern,woodShade,woodPose='';
function drawTimber(){
 const floor=$('water'),fog=$('mist'),H=$('ocean').clientHeight;
 let key=[W,H,gridDay,ratio].join('|');
 if(walnut!==key){
    floor.width=round(W*Math.min(1.4,ratio));floor.height=round(H*Math.min(1.4,ratio));
    const w=1100,h=820;
    const pen=floor.getContext('2d'),img=pen.createImageData(w,h),data=img.data;
    let seed=20431;const random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
    const a=Float32Array.from({length:16384},()=>random()-.5);
    const grain=(x)=>{let y=Math.floor(x);return lerp(a[y&16383],a[(y+1)&16383],x-y)};
    const d=.86;
    for(let j=0,k=0;j<h;j++){
     let v=j/d;
     for(let i=0;i<w;i++,k+=4){
       let u=i/d,y=v,grainX=u;
       let m=y+.67*grain(.018*grainX+y*.003)+5.3*grain(.003*grainX+.009*y)+4*sin(.009*y+.007*grainX);
       let ripple=sin(.417*m+1.9*grain(m*.07)+.33*grainX*.003);
       let fiber=grain(m*1.8+grainX*.002),n=grain(m*.122)+.43*grain(m*.032)+.31*grain(m*.6-grainX*.004);
       let tone=.125*n+.044*ripple+.085*fiber+.058*(random()-.5)+.031*grain(m*3.75);
       let dx=i/w-.44,dy=j/h-.39;
       let light=1.045+.05*sin((i/w+j/h*.28)*19)+tone;
       data[k]=149*light*(gridDay?1:.42);data[k+1]=(94*light+1.2*ripple)*(gridDay?1:.55);data[k+2]=(59*light+1.38*ripple)*(gridDay?1:.79);data[k+3]=255
     }
    }
    // The grain is locked to the surface, so a wheel moving one stud always
    // crosses a stud of wood, including when the camera follows the driver.
    const tile=G.canvas(w*2,h*2),f=tile.getContext('2d');
    f.putImageData(img,0,0);
    f.save();f.translate(w*2,0);f.scale(-1,1);f.drawImage(tile,0,0,w,h,0,0,w,h);f.restore();
    f.save();f.translate(0,h*2);f.scale(1,-1);f.drawImage(tile,0,0,2*w,h,0,0,2*w,h);f.restore();
    woodPattern=pen.createPattern(tile,'repeat');
    const g=pen.createRadialGradient(W*.45,H*.5,H*.02,W*.47,H*.45,Math.hypot(W,H)*.62);
    g.addColorStop(0,'#ffdbac23');g.addColorStop(.4,'#ba66200a');g.addColorStop(.77,'#2e140544');g.addColorStop(1,'#1e0d0399');
    woodShade=g;walnut=key;woodPose='';
 }
 const pose=[C.x,C.y,C.yaw,C.pitch,C.scale].join(':');
 if(pose!==woodPose){
    const pen=floor.getContext('2d'),v=cam.yaw-.488,c=cos(v),s=sin(v),m=C.scale/23.8;
    pen.setTransform(floor.width/W,0,0,floor.height/H,0,0);pen.save();
    pen.transform(c*m,s*C.sp*m,-s*m,c*C.sp*m,C.x,C.y);pen.translate(-560,-493);
    pen.fillStyle=woodPattern;
    const span=(Math.hypot(C.x,C.y)+W+H)/(C.sp*m)+1850;
    pen.fillRect(-span,-span,span*2,span*2);pen.restore();
    pen.fillStyle=woodShade;pen.fillRect(0,0,W,H);woodPose=pose;
 }
 const ctx=fog.getContext('2d');ctx.setTransform(ratio,0,0,ratio,0,0);ctx.clearRect(0,0,W,H);
 const s=C.scale;
 ctx.save();
 ctx.transform(s*C.c,s*C.s*C.sp,-s*C.s,s*C.c*C.sp,C.x,C.y);
 function shade(x,z,w,h,blur,opacity,r=1){
    ctx.shadowBlur=Math.min(95,blur*s*ratio);ctx.shadowColor='rgba(17,6,3,'+opacity+')';ctx.shadowOffsetX=0;ctx.shadowOffsetY=s*ratio*.23;
    ctx.fillStyle='rgba(20,7,0,'+opacity+')';ctx.beginPath();ctx.roundRect(x-w/2,z-h/2,w,h,r);ctx.fill()
 }
 if(ps.view==='read'){shade(.23,-.19,19.8,27.9,.9,.54,.11);shade(.02,0,19.8,27.92,.19,.62,.11)}
 else{
    shade(2.97,-1.99,35.2,28.22,3.68,.27,1.72);shade(.35,-.09,34.28,27.29,1.5,.7,1.18);
    shade(0,0,34.52,27.24,.39,.52,1.18);
    if(ps.view==='desk'||ps.view==='play')for(let a of S.objs){
       if(a.y>0||a.alt)continue;let pt=C.project(a.x,0,a.z);if(pt.x < -s*12||pt.x>W+s*12||pt.y < -s*12||pt.y>V+s*12)continue;
       let [w,h,d]=size(a);
       if(person(a)){w=2.67;d=2.06}
       ctx.globalAlpha=.75;shade(a.x+.19*h,a.z-.12*h,w,d+.2*h,.44,.53,.6)
    }
 }
 ctx.restore()
}

function showPress(view){
 postOpen=false;pocketTab='';focusScroll=-1;focusDrag=null;leaping.clear();crewHands=[null,null];portraitSpots=[];keyRects=[];clearTimeout(holdTag);$('manualLink').hidden=true;
 lastToast=0;$('toast').style.opacity=0;
 if(ride)stopRide(false);
 if(wide)fold(false);
 if(view==='parts'){
   ps.detach=new Map(Object.entries(stations).map(([id,v])=>[id,[...v.out]]));
   clack('new')
 }else ps.detach.clear();
 ps.view=view;focus=null;ps.shift=ps.num=false;planView=false;
 if(view==='read')refreshPrint();
 if(view!=='read')$('typeInput').blur();
 closeThings();pressHome();drawEdges()
}
function leavePress(){
 postOpen=false;pocketTab='';focusDrag=null;leaping.clear();document.body.classList.remove('writing');$('manualLink').hidden=true;
 ps.view='desk';ps.detach.clear();walnut='';ps.hits.clear();ps.shift=ps.num=false;
 ps.hot=null;ps.dockHint='';$('typeInput').blur();lastToast=0;$('toast').style.opacity=0
}
function scrollPage(dy){
 ps.scroll=clamp(ps.scroll+dy,0,Math.max(0,layout().rows.length-21));draw=true
}
function paintCase(){
 manuscript.body=(manuscript.body+1)%pressThemes.length;storeSheets();draw=true;clack('toggle');
 say(['Mint','Lagoon','Poppy','Buttercream','Graphite'][manuscript.body],980)
}
function keyboardFocus(){
 const field=$('typeInput');
 if(document.activeElement===field){field.blur();return}
 field.value=' ';field.focus({preventScroll:true});field.setSelectionRange(1,1);
 if(!matchMedia('(pointer:coarse)').matches)say('Type with your keyboard. Return starts a new line.',2050)
}
function showWriter(){
 if(ps.view==='parts'){showPress('desk');return}
 showPress(ps.view==='keys'?'desk':'keys')
}
function conjure(line){
 const word=line.trim().toLowerCase().replace(/^make +/,'');
 if(!word||word.length>32)return;
 const words={tree:'3471',pine:'3471',car:'Town car',tractor:'Farm tractor',plane:'Floatplane',house:'cottage',brick:'3001',boat:'Rowboat',lighthouse:'beacon',flower:'bloom',flowers:'bloom',person:'Jo',dog:'Dog',cow:'Cow',cat:'Cat',box:'box',helicopter:'Helicopter',chopper:'Helicopter',garden:'bloom',roof:'roof',barn:'barn',fence:'3633',airplane:'Floatplane',truck:'Hauler',bike:'Scooter'};
 const it=items[words[word]]||all.find(it=>it.label.toLowerCase()===word||String(it.key).toLowerCase()===word);
 if(!it)return;
 const ls=copy(it.parts);
 if(word==='tree'||word==='pine')ls[0].c=288;
 const side=ps.burst%2?-1:1;
 if(ls.length===1&&vehicle(ls[0]))ls[0].a=-side*Q;
 const b=bounds(ls);
 let plan0=null;
 for(let q of [[side*(19+b.w/2),-5],[-side*(19+b.w/2),1],[1,16+b.d/2],[-1,-16-b.d/2],[34,-9]]){
   plan0=near(ls,{x:q[0],z:q[1]},S.objs,11,false);
   if(plan0)break
 }
 if(!plan0){say('No room for the '+it.label+'. Clear a space on the desk.');return}
 record();ps.burst++;
 const g=plan0.list.length>1?serial():0;
 let made=plan0.list.map(p=>({...p,g,kit:it.key,id:serial()}));
 S.objs.push(...made);
 S.history.push(it.key);S.history=S.history.slice(-60);
 const target=plan0.bb;
 glow={...target,t:now()};
 let pt=C.project(target.x,(target.y+target.h)*.2,target.z);
 if(ps.view==='keys'||pt.x<(W<620?27:76)||pt.y<60||pt.x>W-(W<620?27:76)||pt.y>V-68||b.w>5||b.d>6){
   ps.view='play';pressHome();
   cam.s=Math.min(cam.s,Math.min((W-(W<630?12:105))/(2*abs(target.x)+target.w+12),(V-63)/(2*abs(target.z)+target.d+14)));syncCam()
 }
 changed(false);drawEdges();sound('snap');say((word==='tree'?'Tree':it.label)+' · Drag to move',1950)
}
function machineDown(e,p,a){
 if(wide&&!a?.press)return false;
 if(!a?.press&&ps.view!=='read'&&ps.view!=='parts'&&ps.view!=='keys')return false;
 let surface=a?.press?a:{press:'blank'};
 const module=stationFor(surface);
 let kind=e.button===1||e.button===2?'pan':'orbit';
 let off=ps.detach.get(module);
 if(ps.view==='parts'&&stations[module]&&kind==='orbit')kind='unit';
 if(ps.view==='read')kind='scroll';
 drag={surface,id:e.pointerId,kind,cam:{...cam},p,p0:p,scroll:ps.scroll,module,off:off?[...off]:[0,0,0],detached:!!off,time:now(),touch:e.pointerType==='touch'};
 if(surface.unit&&ps.view!=='parts')markPressed(surface.unit,true);
 stage.style.cursor=kind==='unit'?'grabbing':'pointer';
 return true
}
function deskMove(d,p,dx,dy){
 if(!d.surface)return false;
 if(d.kind==='scroll'){
   const n=round(-dy/(linePx*cam.s*19.8/LX));ps.scroll=clamp(d.scroll+n,0,Math.max(0,layout().rows.length-21));draw=true;return true
 }
 if(d.kind!=='unit')return false;
 const {module,off}=d,v=stations[module],pt=C.plane(p.x,p.y),from=C.plane(d.p0.x,d.p0.y);
 const at=[off[0]+pt.x-from.x,off[1],off[2]+pt.z-from.z];
 const [x,y,z]=v.pivot,to=C.project(x,y,z),fromPt=C.project(x+at[0],y+at[1],z+at[2]);
 d.good=cursorDist(to,fromPt)<clamp(5*cam.s,26,61);
 ps.detach.set(module,at);draw=true;return true
}
function fitModule(module){
 ps.detach.delete(module);clack('toggle');sound('snap');drawEdges();draw=true;
 if(!ps.detach.size){showPress('desk');clack('bell');say('Ribbon threaded. Ready to type.',1800)}
 else say(stations[module].title+' fitted',1050)
}
function machineUp(d,e){
 if(d.surface.unit)ps.hits.delete(d.surface.unit.tag);
 if(e.type==='pointercancel'){
   if(d.kind==='unit'){if(d.detached)ps.detach.set(d.module,d.off);else ps.detach.delete(d.module)}
   return true
 }
 if(d.kind==='unit'){
    if(d.active){
      if(d.good)fitModule(d.module);
      else{const pt=stations[d.module].pivot,z=ps.detach.get(d.module),m=C.project(pt[0]+z[0],pt[1]+z[1],pt[2]+z[2]);
       if(m.x<28||m.x>W-28||m.y<28||m.y>V-28)ps.detach.set(d.module,[...stations[d.module].out]);
       drawEdges()}
    }else if(d.detached)fitModule(d.module);
    else{ps.detach.set(d.module,[...stations[d.module].out]);clack('tick');drawEdges()}
    draw=true;return true
 }
 if(d.active)return true;
 if(quiet){quiet=false;drawEdges();if(!d.surface.unit)return true}
 if(wide||dock!=='home'){if(wide)fold(false);closeThings();return true}
 if(ps.view==='parts')return true;
 if(ps.view==='read'){
   if(d.surface.press==='paper')paperPoint(d.p0);
   else showPress('desk');
   return true
 }
 const a=d.surface;
 if(a.unit){pressKey(a.unit);return true}
 switch(a.press){
   case 'paper':case 'guide':case 'cursor':case 'platen': showPress('read');break;
   case 'leftReel':case 'rightReel':case 'toggle':case 'ribbon':case 'selector':changeInk();break;
   case 'lever':writeStrike('\n');break;
   case 'basket':showPress('parts');break;
   case 'hood':case 'system':paintCase();break;
   case 'frame':case 'blank':if(ps.view==='keys')showPress('desk');else say('Drag to turn. Tap the paper to read.',1800);break
 }
 return true
}
function typeKeyboard(e){
 if(screening){if(e.key==='Escape')exitFilm();if(!e.ctrlKey&&!e.metaKey&&!['Tab','Enter'].includes(e.key))e.preventDefault();return true}
 if(postOpen&&e.key==='Escape'){postalAction('closePost');return true}
 if(e.isComposing||e.key==='Process'||e.key==='Unidentified')return true;
 let k=e.key,low=k.toLowerCase(),short=e.ctrlKey||e.metaKey;
 if(low==='escape'){
   if(e.target===$('typeInput')){e.target.blur();return true}
   if(quiet||dock!=='home'||extras)return false;
   if(ps.view!=='desk'){showPress('desk');return true}
   return false
 }
 if(dock!=='home')return false;
 if(e.altKey&&!e.getModifierState('AltGraph'))return true;
 if(short){
   if(low==='v')return true;
   if(['c','s','z','y','enter'].includes(low)){
     e.preventDefault();
     if(low==='c')copyLetter();else if(low==='s')exportPaper(e.shiftKey);
     else if(low==='enter'){getPage(0,true);showPress('desk')}
     else if(latest==='world'&&ps.view!=='read'&&(old.length||next.length))history(low==='y'||e.shiftKey);
     else revertPrint(low==='y'||e.shiftKey)
   }
   return true
 }
 if(k==='Tab')return true;
 if(k==='Enter'&&e.target.tagName==='BUTTON'&&e.target.matches(':focus-visible')&&ps.tabbed)return false;
 if(k==='Shift'||k==='CapsLock'){markPressed(showKey(k));return true}
 if(ps.view==='parts')return true;
 if(k.startsWith('Arrow')||k==='End'||k==='Home'){
   e.preventDefault();movePrint(k);return true
 }
 if(k==='PageUp'||k==='PageDown'){e.preventDefault();if(ps.view==='read')scrollPage(k==='PageUp'?-15:15);return true}
 if(k==='Backspace'||k==='Delete'||k==='Enter'||Array.from(k).length===1){
    e.preventDefault();K.unlock();
    if(k.length===1&&(ps.shift!==ps.lock)&&k>='a'&&k<='z')k=k.toUpperCase();
    writeStrike(k==='Enter'?'\n':k);if(k!=='Backspace')ps.shift=false;
    ps.tabbed=false;return true
 }
 return true
}
function setupWriter(){
 let field=$('typeInput'),composing=false;
 function reset(){field.value=' ';field.setSelectionRange(1,1)}
 function insert(s){if(s==='\n')writeStrike(s);else if(s)writeStrike(s,true,Array.from(s).length>1);reset()}
 window.addEventListener('keydown',e=>{if(e.key==='Tab')ps.tabbed=true},true);
 window.addEventListener('pointerdown',()=>{ps.tabbed=false},true);
 window.addEventListener('paste',e=>{
   if(!screening&&atPress()&&!ride&&!wide&&dock==='home'&&e.target.tagName!=='INPUT'&&e.clipboardData){
     e.preventDefault();writeStrike(e.clipboardData.getData('text/plain'),true,true);reset()
   }
 });
 field.addEventListener('compositionstart',()=>{composing=true});
 field.addEventListener('compositionend',e=>{composing=false;insert(e.data)});
 field.addEventListener('beforeinput',e=>{
    if(e.isComposing||composing||!e.cancelable)return;
    if(e.inputType.startsWith('delete')){e.preventDefault();writeStrike(e.inputType.includes('Forward')?'Delete':'Backspace');reset()}
    else if(e.inputType==='insertLineBreak'||e.inputType==='insertParagraph'){e.preventDefault();insert('\n')}
    else if(e.inputType==='insertText'&&e.data){e.preventDefault();insert(e.data)}
 });
 field.addEventListener('input',e=>{
    if(composing||e.isComposing)return;
    if(e.inputType?.startsWith('delete')){writeStrike('Backspace');reset()}
    else insert(e.data||field.value.replace(/^ /,''))
 });
 function fitViewport(){
    const v=window.visualViewport;
    if(!v)return;
    if(atPress()&&document.activeElement===field&&v.height<innerHeight-75){
       document.body.style.height=v.height+'px';document.body.style.bottom='auto';
       document.body.style.top=v.offsetTop+'px';document.body.classList.add('typing')
    }else{document.body.style.height=document.body.style.bottom=document.body.style.top='';document.body.classList.remove('typing')}
 }
 field.addEventListener('focus',fitViewport);field.addEventListener('blur',()=>setTimeout(fitViewport,50));
 window.visualViewport?.addEventListener('resize',fitViewport);
}
function pressHint(a,p){
 if(dock!=='home'||quiet)return;
 const tag=stationFor(a);
 const label=ps.view==='parts'?stations[tag]?.title:({system:'Change case colour',hood:'Change case colour',leftReel:'Switch ink',rightReel:'Switch ink',selector:'Switch ink',ribbon:'Switch ink',basket:'Take apart',lever:'Return',paper:ps.view==='read'?'':'Read your letter',platen:'Read your letter'})[tag];
 if(!label)return;
 holdTag=setTimeout(()=>{
  if(hovered!==a||drag||ride||!atPress())return;
  const b=$('bubble');b.innerHTML='<b>'+escapeHTML(label)+'</b>';
  b.style.cssText=pointCSS(clamp(p.x,86,W-86),p.y<72?p.y+89:p.y-17);b.hidden=false
 },490)
}

// Local post. A letter placed on Beacon Island is a real 2 × 4 tile with a
// page reference. Its address remains intact through move, turn, copy and save.
let mailGeo,arrival=null;
function waxSeal(){
 if(mailGeo)return mailGeo;
 const {block:B,drum:D,rod:R,done}=forge(),w=width(items['87079'].parts[0]);
 B(0,.18,0,3.986,.36,1.982,'#e3ce98',.055);
 B(0,.359,0,3.98,.082,1.98,'#fff6db',.036);
 for(let s of [-1,1]){
   const corner=1.89*s;
   R([corner,.426,-.916],[0,.424,.25],.036,'#765443');
   R([corner,.42,.912],[s*.59,.42,-.052],.022,'#a98163');
   for(let i=-2;i<=2;i++)B(s*1.91,.417,i*.39,.104,.026,.25,i%2?'#245a72':'#bf3325',.009,[0,.49,0])
 }
 D(0,.452,.15,.345,.092,'#b22c24');D(0,.521,.15,.266,.048,'#d43623');
 B(0,.551,.15,.11,.042,.32,'#fbc661',.021);
 mailGeo=done();if(w===2)mailGeo.rotateY(Q);
 return mailGeo
}
function postLetter(){
 if(!plain().trim()){say('Write a line first.');return}
 const ix=manuscript.index;
 openBeacon();
 const tile={...items['87079'].parts[0],c:15,kit:'87079',noteIx:ix};
 tile.r=width(tile)===2?1:0;
 const dests=[[-133,-40],[-135,-41],[-129,-37],[-137,-40],[-140,-42],[-144,-41]];
 const spot=dests.map(([x,z])=>plan([tile],{x,z})).find(p=>p&&p.lift>0&&p.lift<9)||near([tile],{x:-132,z:-41},S.objs,12);
 if(!spot){changeScene('type');showPress('read');say('The landing is full. Clear a space on Beacon Island.');return}
 record();const item={...spot.list[0],id:serial()};S.objs.push(item);
 changed();arrival={id:item.id,t:now()};clack('bell');
 const worker=S.objs.find(a=>a.name==='Lin'&&west(a)&&!busy(a));
 if(worker&&alive){
   let k=brain(worker);
   for(const [dx,dz] of [[3,0],[-3,0],[0,-2],[0,2]])if(navTo(worker,k,{x:item.x+dx,z:item.z+dz},'Collecting the post','post',item))break
 }
 say('Letter '+(ix+1)+' landed on Beacon Island. Tap the envelope to read.',4400)
}
function returnToPage(a){
 if(!manuscript.pages[a.noteIx]){say('Letter unavailable in this browser.');return}
 arrival=null;changeScene('type');manuscript.index=a.noteIx;ps.scroll=0;latest='type';
 showPress('read');scrollPage(-ps.scroll);clack('roll')
}
function mailOverlay(t){
 if(!isUp()||!arrival||ride||drag||dock!=='home'||islandView!==2)return;
 const a=by(arrival.id);if(!a){arrival=null;return}
 const progress=(t-arrival.t)/1000;
 if(progress>6){arrival=null;return}
 const pos=C.project(a.x,topOf(a)*.4+.19,a.z);
 pen.save();pen.globalAlpha=clamp(6-progress,0,1);
 const rr=cam.s*(2.65+.35*cos(progress*5));
 ellipse(pos,rr,rr*C.sp,'#ffe06a',null,2.2);
 const h=pos.y-rr*C.sp-23+3.2*cos(progress*4);
 pen.fillStyle='#fff6d1';pen.textAlign='center';pen.shadowColor='#191408';pen.shadowBlur=4;
 pen.font='bold 15px Body,Arial,sans-serif';pen.fillText('Letter '+(a.noteIx+1),pos.x,h);
 pen.restore()
}
function capAt(p,a){
 if(ps.view==='parts'||ps.view==='read'||a&&!a.press||cam.pitch<.36||abs(wrap(cam.yaw))>1.43||a?.press==='hood')return a;
 let best=1,hit=a;
 for(let k of keyGrid){
    const q=C.project(k.x,k.h,k.z),c=C.c,s=C.s;
    const dx=(p.x-q.x)/C.scale,dy=(p.y-q.y)/(C.scale*C.sp);
    const x=c*dx+s*dy,z=-s*dx+c*dy;
    const d=k.l===3?Math.max(abs(x)/8.72,abs(z)/1.04):Math.hypot(x/1.31,z/(C.scale<16?1.77:1.43));
    if(d<best){best=d;hit={id:'tw_'+k.tag,press:k.tag,unit:k}}
 }
 return hit
}


// A hop is a temporary pose over a figure's real desk position. Save, undo and
// collisions see only the desk position, even in the middle of a key stroke.
const leaping=new Map();
let chosenHand=null,crewHands=[null,null],pocketTab='',postOpen=false;
const atKeys=()=>atPress()&&ps.view==='keys';
function crewPose(b,h,t){
 const age=t-h.t,going=age<h.flight,over=age>h.flight+134;
 const p=clamp(going?age/h.flight:over?(age-h.flight-134)/336:1,0,1),v=p*p*(3-2*p);
 const from=over?h.to:h.from,to=over?b:h.to;
 const rise=sin(p*PI)*(over?6:h.arc);
 return {...b,_punch:true,x:lerp(from.x,to.x,v),z:lerp(from.z,to.z,v),y:lerp(from.y,to.y,v)+(rise-(!going&&!over?.38*sin((age-h.flight)/134*PI):0))/.4,
   a:(going?p:over?1-p:1)*(.22*-Math.sign(h.to.x))+(over?p*b.a:going?(1-p)*h.from.a:0),step:going?.92:over?-.88:0,task:going?'raise':over?'reach':'lower',wave:false,box:null}
}
function onTheKeys(src){
 if(!leaping.size||!src.length)return src;
 const t=now();return src.map(a=>leaping.has(a.id)?crewPose(a,leaping.get(a.id),t):a)
}
function hopToKey(k){
 if(!atPress()||ps.view==='parts'||ps.view==='read')return;
 const t=now();
 if(atKeys()){hopPortrait(k,t);return}
 let available=S.objs.filter(b=>person(b)&&!b.g&&!b.paused&&!b.box&&b.id!==walk?.id&&b.id!==ride?.id);
 const actor=chosenHand||available.reduce((best,b)=>!best||Math.abs(k.x-b.x)<Math.abs(k.x-best.x)?b:best,null);
 if(!actor||preferLow)return;
 let h=leaping.get(actor.id),from=h?crewPose(actor,h,t):{...actor};
 const to={x:k.x,y:k.h/.4,z:k.z};
 leaping.set(actor.id,{k,t,from,to,flight:h?131:210,arc:h?Math.min(4.8,1+dist(from,to)*.18):5.7});
 draw=true
}
function flyCrew(t){
 for(const [id,h] of leaping){
   if(!by(id)||t-h.t>h.flight+470||!['desk','play'].includes(ps.view))leaping.delete(id);
   else if(t-h.t>=h.flight&&!h.landed){
     ps.hits.set(h.k.tag,{t,held:false});h.landed=true
   }
   draw=true
 }
}
function closestKey(p){
 if(!atPress()||!['desk','play'].includes(ps.view)||wide)return;
 let best=capAt(p,null)?.unit,low=clamp(cam.s*1.45,10,32);
 if(!best)for(let k of keyGrid){
   const d=cursorDist(C.project(k.x,k.h,k.z),p);
   if(d<low){best=k;low=d}
 }
 return best
}
function doPunch(d){
 let a=d.list[0];
 if(d.kind!=='model'){
    let plan=near(d.list,{x:d.punch.x<0?-21:21,z:7},S.objs,28,false);
    if(!place(plan,d.item?.key||a.name))return;
    unpark(d.rim);a=by(sel[0])
 }else a=by(a.id)||a;
 closeThings();chosenHand=a;
 try{pressKey(d.punch)}finally{chosenHand=null}
 draw=true;drawEdges()
}
function railSide(p){return p.x<Math.min(49,W*.091)?'left':p.x>W-Math.min(49,W*.091)?'right':''}
function sideLanding(d,p){
 const side=railSide(p);
 if(!side||!atPress()||wide||ride||!d.list?.length||!['model','stock','copy'].includes(d.kind))return false;
 if(!d.rim&&d.looseTile&&railSide(d.p0)===side&&abs(p.y-d.p0.y)<51){pocketTab='';drawEdges();return true}
 pocketTab='';park(d,{x:side==='left'?28:W-28,y:clamp(p.y,95,V-92)});
 return true
}
function dragPost(d){
 if(!d?.active||!d.list?.length||wide||ride)return;
 pen.save();
 if(d.punch){
   let k=d.punch,q=C.project(k.x,k.h,k.z),r=clamp(cam.s*1.31,11,57);
   ellipse(q,r,r*C.sp,'#fff4a2','#edc35459',2);
   const s=typeName(k);
   let u=q.y-60;
   ellipse({x:q.x,y:u},25,25,'#ffedb8','#143135',2);pen.fillStyle='#fffbe9';pen.font='bold '+(s.length>2?12:22)+'px Mono,monospace';pen.textAlign='center';pen.fillText(s===' '?'SPACE':s,q.x,u+6)
 }
 for(let f of ['left','right']){
   let active=f===railSide(d.p),x=f==='left'?0:W,sign=x?-1:1;
   let sh=pen.createLinearGradient(x,0,x+sign*58,0);sh.addColorStop(0,active?'#ffc75cf5':'#ffe4b37d');sh.addColorStop(1,'#ffefbe00');pen.fillStyle=sh;pen.fillRect(x,0,sign*58,V);
   let y=clamp(d.p.y,80,V-65),cx=x+sign*30;
   if(active){ellipse({x:cx,y},24,24,'#fbf1c9','#1e4241',2);pen.strokeStyle='#ffeacc';pen.lineWidth=2;pen.strokeRect(cx-10,y-3,20,10);pen.fillStyle='#ffdd8e';pen.fillRect(cx-7,y-9,14,5)}
   else line([{x:cx+sign*5,y:y-7},{x:cx-sign*3,y},{x:cx+sign*5,y:y+7}],'#f6da99',2.3)
 }
 pen.restore()
}
// The first miniature in each side pocket is always available to pull.
// Tapping it opens more pieces and keeps the writing surface clear.
function sideToys(){
 if(!atPress()||!['desk','play'].includes(ps.view)||quiet||wide||ride||dock!=='home')return '';
 const small=W<640,low=V<510;
 const rows=[['Jo','Alba','Noa','Cow','Dog'],['3001','bloom','3471','Town car','Floatplane']];
 let s='';
 for(let n=0;n<2;n++){
   const tag=n?'right':'left',x=n?W-(low?22:31):low?22:31,open=pocketTab===tag;
   const keys=rows[n].filter(k=>items[k]);
   const N=open?Math.min(keys.length,Math.max(2,Math.floor((V-144)/55))):1;
   const gap=clamp((V-160)/N,47,69);
   for(let i=0;i<N;i++){
     let key=keys[i],y=small&&V>650&&!open?V*.252:V*.5+(i-(N-1)/2)*gap;
     let title=i===0?(open?'Close':n?'Pieces':'People'):'';
     s+='<button data-piece="'+key+'" data-pocket="'+tag+'" class="float sample sidepull '+(n?'rhs':'')+'" aria-label="'+(i===0?(n?'Pieces':'People')+' · ':'')+'Pull '+escapeHTML(items[key].label)+'" style="'+pointCSS(x,y)+'">'+pic(key)+(i?'':'<em>'+(n?'‹':'›')+'</em>')+cap(title)+'</button>'
   }
 }
 return s
}
function parkedDesk(){
 const a=S.rim||[],parked=[];let s='';
 for(let n of [0,1]){
    let b=a.filter(v=>(v.x>=.5?1:0)===n),open=pocketTab===(n?'right':'left');
    const step=V<510?41:52,rows=Math.max(1,Math.floor((V-161)/step));
    for(const [j,u] of b.entries()){
       let x=n?W-28:28,y=clamp(u.y*V,90,V-90),base=W<640&&V>650?V*.252:V*.5;
       let spots=Array.from({length:rows},(_,i)=>V/2+(i-(rows-1)/2)*step).filter(h=>abs(h-base)>step*1.1).sort((a,b)=>abs(a-y)-abs(b-y));
       let col=0;
       if(open)col=1;
       while(!spots.some(h=>!parked.some(r=>abs(r.x-x)<step*.9&&abs(r.y-h)<step*.9))||col===1&&open&&abs(x-(n?W-28:28))<25){
         col++;x=(n?W-28:28)+(n?-1:1)*(col-(open?1:0))*step;spots=Array.from({length:rows},(_,i)=>V/2+(i-(rows-1)/2)*step);
       }
       y=spots.find(h=>!parked.some(r=>abs(r.x-x)<step*.9&&abs(r.y-h)<step*.9));parked.push({x,y});
       s+='<button data-park="'+u.id+'" class="float sample stored" aria-label="Pull back '+escapeHTML(u.label)+'" style="'+pointCSS(x,y)+'"><img draggable="false" alt="" src="'+tileImage(rimItem(u))+'"></button>'
    }
 }
 return s
}



// The large keyboard, the letter in a shared link and the exported film all
// use these same letter positions and the desk machine's actual key map.
let keyRects=[],portraitSpots=[],liveSheet=null,focusDrag=null,focusScroll=-1,portraitAt=0,fieldPulse=0;
function hopPortrait(key,t,side=tapHand){
 let i=side??(key.l===3?+(crewHands[0]?.t>t-260):+(key.x>=0));
 const old=crewHands[i],r=portraitSpots[i];
 crewHands[i]={key,t,from:r?{x:r.x,y:r.y}:null,filmFrom:screening?.movieSpots?.[i],jump:screening?(old&&t-old.t<350?83:118):old&&t-old.t<350?101:167};
 draw=true
}
function findFocusKey(p){return keyRects.find(b=>abs(b.x-p.x)<=b.w*.5&&abs(b.y-p.y)<=b.h*.51)}
function focusPress(e,p){
 if(screening&&!screening.full)return;
 const hand=screening?-1:portraitSpots.findIndex(b=>abs(b.x-p.x)<b.h*.33&&p.y>b.y-.82*b.h&&p.y<b.y+b.h*.09);
 if(hand!==-1&&!focusDrag){focusDrag={id:e.pointerId,hand,p,orig:p};draw=true;return}
 if(rollerGrip&&!screening&&!focusDrag&&abs(rollerGrip.y-p.y)<rollerGrip.range&&abs(p.x-W/2)<rollerGrip.w*.393){
   focusDrag={id:e.pointerId,roller:true,orig:p,p,base:rollerGrip.base,sy:rollerGrip.sy};stage.style.cursor='ns-resize';return
 }
 const k=screening?null:findFocusKey(p);
 if(k){
   pressKey(k.key);draw=true;return
 }
 const a=liveSheet;
 if(a&&p.y<a.bottom&&p.y>=a.y&&abs(p.x-W/2)<a.w/2){
   focusDrag={id:e.pointerId,p,orig:p,sheet:true,origStart:a.start};return
 }
}
function focusMove(e){
 const d=focusDrag;
 if(!d||d.id!==e.pointerId)return;
 d.p=pos(e);draw=true;
 if(d.roller){
    keyHeight=clamp((d.sy+(d.orig.y-d.p.y)/4.97)/d.base,.62,1.26);
    return
 }
 if(d.sheet){
   const a=liveSheet;focusScroll=clamp(d.origStart+round((d.orig.y-d.p.y)/a.lh),0,Math.max(0,a.info.rows.length-a.count))
 }
}
function focusDrop(e){
 const d=focusDrag;
 if(!d||d.id!==e.pointerId)return;
 focusDrag=null;draw=true;
 if(d.roller){
    stage.style.cursor='pointer';
    if(e.type==='pointercancel')keyHeight=d.sy/d.base;
    else if(cursorDist(d.p,d.orig)<6){
       keyHeight=1;say('Drag the ruler up for larger keys or down for more paper.',3100)
    }
    try{localStorage.setItem(pressSlot+'-height',keyHeight)}catch{}
    clack('roll');return
 }
 if(e.type==='pointercancel'||screening||!atKeys())return;
 const p=pos(e),moved=cursorDist(d.orig,p);
 if(d.sheet){
   const a=liveSheet;
   if(moved<9){
     let j=clamp(a.start+round((p.y-a.first+a.lh*.17)/a.lh),0,a.info.rows.length-1);
     sheet().pos=a.info.starts[j]+clamp(round((p.x-a.x)/a.col),0,a.info.rows[j].length);
     ps.carTime=now();refreshPrint();clack('tick')
   }else if(abs(p.x-d.orig.x)>W*.24&&railSide(p)){postOpen=true;drawEdges()}
 }else{
   const k=findFocusKey(p);
   if(k){tapHand=d.hand;try{pressKey(k.key)}finally{tapHand=null}}
   else if(moved<9){portraitSpots[d.hand].hello=now();clack('bell');say((d.hand?'Alba':'Jo')+' · Drag me to a key',1650)}
 }
}
let tapHand=null,rollerGrip=null,keyHeight=1;
try{keyHeight=clamp(+localStorage.getItem(pressSlot+'-height')||1,.62,1.26)}catch{}
function portraitFrame(t){
 const c=$('writerStage'),cw=round(W*ratio),ch=round(V*ratio);
 if(c.width!==cw||c.height!==ch||!woodPose){
    c.width=cw;c.height=ch;drawTimber()
 }
 let p=c.getContext('2d');
 p.setTransform(cw/W,0,0,ch/V,0,0);p.clearRect(0,0,W,V);
 postPicture(p,W,V,screening?.encoding?screening.clock:t,false);
 portraitAt=t;draw=false;lastCPU=0
}
function postPicture(p,w,h,t,movie){
 const half=w/2,phone=!movie&&w<660,short=h<505,slim=phone&&w<520,side=!phone&&!movie,air=screening;
 const page=air?air.visible:sheet(),info=layout(page);
 const ncols=slim?10:12;
 const topSpace=movie?h*.052:phone?(short?55:78):short?10:22;
 const tail=movie?h*.059:phone?(short?55:87):short?12:30;
 const mw=Math.min(w-(movie?60:phone?Math.max(4,w*.025):short?125:163),h*(short?1.68:1.57),1340);
 const x0=half-mw/2;
 const sx=mw*(slim?.965:.934)/ncols;
 const normal=Math.min((h-topSpace-tail)*.134,sx*(slim?1.42:phone?1.25:1.04),99);
 const sy=movie||air?normal:clamp(normal*keyHeight,Math.min(41,normal),(Math.min((h-topSpace-tail)*.151,sx*(slim?1.75:1.37),115)));
 const kBottom=h-tail,lip=sy*.51,top=kBottom-sy*4.46-lip,firstY=top+sy*1.10;
 const palette=pressThemes[air?air.color:manuscript.body],tint=air?air.ink:manuscript.ink;
 const [body,lit,mid,deep]=palette;
 function gradient(y,hh,...c){
   let g=p.createLinearGradient(0,y,0,y+hh);c.forEach((color,i)=>g.addColorStop(i/(c.length-1),color));return g
 }
 function plate(x,y,width,height,r,color){
   p.beginPath();p.roundRect(x,y,width,height,Math.max(0,r));p.fillStyle=color;p.fill()
 }
 function oval(x,y,rx,ry,color){
   p.beginPath();p.ellipse(x,y,rx,ry,0,0,2*PI);p.fillStyle=color;p.fill()
 }
 function print(str,x,y,font,col,align='center'){
   p.fillStyle=col;p.font=font;p.textAlign=align;p.fillText(str,x,y)
 }
 function shade(alpha=0,off=0,r=0){
   p.shadowColor='rgba(25,8,0,'+alpha+')';p.shadowOffsetY=off;p.shadowBlur=r
 }
 p.save();
 const pw=Math.min(w*(phone?.934:.83),mw*(phone?.98:movie?.837:.762),movie?813:856);
 const roller=(air?.full?kBottom:top)-sy*.08,ph=roller-topSpace,px=half-pw/2;
 if(!movie)rollerGrip={y:top+.151*sy,w:mw,range:Math.max(16,sy*.29),base:normal,sy};
 const textW=Math.min(pw*(slim?.913:.852),Math.max(9,ph*.081)*COL),cw=textW/COL,lh=Math.min(cw*2.16,ph*.181);
 let head=page.headed&&ph>=pw*.284&&ph>161;
 const tight=head&&ph<pw*.77;
 const headH=head?(tight?ph*.237:pw*.193):Math.max(10,lh*.5);
 let count=Math.max(1,Math.floor((ph-headH-sy*.37)/lh));
 let start=(!air||air.full)&&focusScroll>=0?clamp(focusScroll,0,Math.max(0,info.rows.length-count)):Math.max(0,info.sel-count+1);
 const mx=half-textW/2,first=topSpace+headH+lh*.85;
 if(!movie)liveSheet={y:topSpace,bottom:roller,w:pw,first,start,count,lh,col:cw,x:mx,info};
 if(movie){
   p.drawImage($('water'),0,0,w,h);
   const sh=p.createRadialGradient(half,h*.39,h*.1,half,h*.45,h*.8);sh.addColorStop(0,'#67341805');sh.addColorStop(1,'#29160db6');p.fillStyle=sh;p.fillRect(0,0,w,h)
 }
 const rr=sy*.275;
 shade(.49,9,21);plate(x0+mw*.01,roller-rr,mw*.98,rr*2,rr,'#232329');shade();
 plate(x0+.065*mw,roller-rr,mw*.87,rr*2,rr*.8,gradient(roller-rr,rr*2,'#1e2321','#545452','#1f2120','#10100e'));
 shade(.43,6,16);plate(px,topSpace,pw,ph+rr,3,'#fff8e6');shade();
 p.save();p.beginPath();p.rect(px,topSpace,pw,ph+rr);p.clip();
 const wash=p.createLinearGradient(px,0,px+pw,0);
 wash.addColorStop(0,'#ebdfc5');wash.addColorStop(.06,'#fbf4e3');wash.addColorStop(.63,'#fffaf0');wash.addColorStop(1,'#ede4ce');
 p.fillStyle=wash;p.fillRect(px,topSpace,pw,ph+rr);
 p.fillStyle='#8669390c';for(let i=1;i<286;i++)p.fillRect(px+(i*83.31%199)/199*pw,topSpace+(i*41.72%79)/79*ph,i%4+1,1);
 if(tight){
    const scale=headH/223;
    p.save();
    p.beginPath();p.rect(mx-4,topSpace,scale*535,headH*.876);p.clip();
    p.translate(mx-94*scale,topSpace);p.scale(scale,scale);letterhead(p,0);p.restore();
    p.save();
    p.beginPath();p.rect(mx+textW-scale*350,topSpace,scale*354,headH*.876);p.clip();
    p.translate(mx+textW-(LX-94)*scale,topSpace);p.scale(scale,scale);letterhead(p,0);p.restore();
    p.fillStyle='#ae533d';p.fillRect(mx,topSpace+headH*.94,textW,1.5)
 }else if(head){
    p.save();p.translate(px,topSpace);p.scale(pw/LX,pw/LX);letterhead(p,0);p.restore()
 }
 const fSize=Math.min(lh*.9,cw*1.585);
 p.font='500 '+fSize+'px Mono,monospace';p.textAlign='left';
 if(!page.text.length&&!air){
   p.fillStyle='#856f5973';p.fillText('Dear friend,',mx+2,first)
 }
 for(let i=0;i<count;i++){
   const row=info.rows[start+i];if(!row)break;
   for(let j=0;j<row.length;j++){
      p.fillStyle=inkPad[row[j][1]];
      p.fillText(row[j][0],mx+j*cw,first+i*lh,cw*1.6)
   }
 }
 if(info.sel>=start&&info.sel<start+count&&(!air||!air.done)&&(movie||air||t-ps.carTime<550||Math.floor(t/520)%2===0)){
   const x=mx+info.cl*cw,y=first+(info.sel-start)*lh;
   p.fillStyle='#c44833';p.fillRect(x-1,y-fSize*.86,Math.max(1.5,cw*.12),fSize*1.1)
 }
 if(start>0||start+count<info.rows.length){
   const edge=px+pw-6;
   plate(edge,first-lh*.74,2,count*lh,1,'#37291324');
   plate(edge,first-lh*.74+start/info.rows.length*count*lh,2,Math.max(3,count/ info.rows.length*count*lh),1,'#a35746')
 }
 p.fillStyle=gradient(roller-rr*1.6,rr*2.6,'#71442300','#4227181e','#21180685');p.fillRect(px,roller-rr*1.6,pw,rr*2.6);
 p.restore();
 if(air?.full){p.restore();return}
 for(let i of [-1,1]){
   const kx=half+i*mw*.463;
   plate(kx-.034*mw,roller-rr*1.38,.068*mw,rr*2.9,rr*.4,gradient(roller-rr*1.38,rr*2.9,'#181b1e','#535353','#222322','#090f13'));
   p.fillStyle='#1b1e20aa';for(let j=-5;j<=5;j++)p.fillRect(kx-mw*.033,roller+rr*.216*j,.066*mw,1);
 }
 shade(.54,10,22);plate(x0,top,mw,kBottom-top,sy*.34,deep);shade();
 plate(x0,top,mw,kBottom-top-sy*.095,sy*.32,gradient(top,kBottom-top,lit,mid,body,body,lit));
 let inset=mw*(slim?.011:.026);
 plate(x0+inset,top+sy*.55,mw-2*inset,sy*3.988,sy*.2,gradient(top+sy*.55,4*sy,'#192b27','#507165',deep,'#e3e8d4'));
 plate(x0+inset+1,top+sy*.60,mw-2*inset-2,sy*3.89,sy*.19,gradient(top,4*sy,'#101416','#433f35','#1c1d20','#32302d'));
 const strip=sy*.23;
 plate(half-mw*.376,top+.07*sy,mw*.752,strip,strip*.17,gradient(top+.06*sy,strip,'#8d8e80','#f5f3de','#bbb9a9'));
 for(let i=-34;i<=34;i++){p.fillStyle='#3a423d';p.fillRect(half+i*.0108*mw,top+.091*sy,Math.max(.62,sy*.014),sy*(i%5?.078:.14))}
 const zx=half+(info.cl-17)*mw*.0216;
 p.beginPath();p.moveTo(zx,top+sy*.35);p.lineTo(zx-sy*.084,top+.068*sy);p.lineTo(zx+sy*.084,top+.068*sy);p.fillStyle='#b13428';p.fill();
 for(let side of [-1,1])for(let i=0;i<3;i++){
   let x=half+side*(mw*.404+i*mw*.029),y=top+sy*.27,rad=Math.min(sy*.12,mw*.011);
   oval(x,y+sy*.032,rad,rad*.9,deep);oval(x,y,rad,rad*.86,gradient(y-rad,rad*1.7,lit,body));oval(x,y-rad*.51,rad*.52,rad*.144,'#ffffff55')
 }
 if(!movie&&!air){
   const selected=!!focusDrag?.roller;
   const x=half,y=top+.18*sy,b=Math.min(13,Math.max(sy*.145,8));
   plate(x-b*1.92,y-b,b*3.84,b*2,b*.44,selected?'#ffc04e':'#364d47');
   p.save();p.translate(x,y);p.scale(b/9,b/9);p.strokeStyle=selected?'#21312e':'#fbf4dd';p.lineWidth=1.7;p.lineCap='round';p.lineJoin='round';
   p.stroke(new Path2D('M-5-2 0-6 5-2M-5 2 0 6 5 2 M-11-3V3 M11-3V3'));p.restore()
 }
 const boxes=[],spots=[];
 let displayKey=k=>air?(air.num?rowsNums:rowsABC)[k.l][k.j]:typeName(k);
 const grid=keyGrid.map(k=>({key:k,v:displayKey(k)}));
 const row=n=>grid.filter(u=>u.key.l===n);
 const bands=slim?[row(0).slice(1,-1),row(1).slice(1),row(2).slice(1,-1),[row(0)[0],row(2)[0],row(3)[0],row(1)[0],row(0).at(-1)]]:[row(0),row(1),row(2),row(3)];
 for(let i=0;i<bands.length;i++){
   let r=bands[i],xs=r.map(k=>i===3?(slim?(k.key.l===3?4.05:1.485):6.7):1);
   let tx=half-sx*xs.reduce((a,b)=>a+b,0)/2;
   for(let [j,u] of r.entries()){
      const step=xs[j]*sx;
      boxes.push({x:tx+step*.5,y:firstY+sy*i,w:step,h:sy,...u});tx+=step
   }
 }
 if(!movie)keyRects=boxes;
 const hot=focusDrag&&!focusDrag.sheet&&!focusDrag.roller&&!movie?findFocusKey(focusDrag.p)?.key:null;
 for(let b of boxes){
   let {x,y,w:kw,h:kh,v,key}=b;
   const hq=crewHands.find(k=>k?.key===key),step=hq?t-hq.t-hq.jump:9999;
   const down=hot===key||step>=0&&step<110||!air&&ps.hits.has(key.tag)&&t-ps.hits.get(key.tag).t<87;
   const lock=!air&&(v==='SHIFT'&&ps.shift||v==='LOCK'&&ps.lock);
   const red=v==='↵',space=key.l===3;
   let ww=kw*(space?.98:.91),hh=Math.min(sy*.828,ww*1.51),dep=sy*.109,rad=space?hh*.27:Math.min(ww*.5,hh*.5);
   if(space)hh*=.76;
   if(!slim&&iAmMetal(key)){
     const pin=sy*.098;
     plate(x-pin,y-sy*.54,2*pin,sy*.93,pin*.2,gradient(y-sy*.54,sy*1.1,'#65665c','#191d1e','#69645a','#171b1a'));
   }
   let xx=x-ww/2,yy=y-hh/2;
   plate(xx+sy*.034,yy+dep*1.52,ww,hh,rad,'#080b0dc7');
   plate(xx,yy+dep*.98,ww,hh,rad,'#13171b');
   if(down)yy+=dep*.87;
   plate(xx,yy+dep*.48,ww,hh,rad,red?'#6d2414':'#5c5b55');
   plate(xx,yy,ww,hh,rad,gradient(yy,hh,'#fffdf0','#c2bdaa','#e9dec2','#fcf9ee'));
   let rim=Math.max(1.35,Math.min(ww,hh)*.057),idark=red?'#cc3c2e':'#1b1e20';
   let fill=down||lock?gradient(yy,hh,'#ffedac','#f6b34b'):red?gradient(yy,hh,'#ee7358','#c43326','#952419'):gradient(yy,hh,'#48494a','#2b2c2b',idark,'#292b2a');
   plate(xx+rim,yy+rim,ww-2*rim,hh-2*rim,Math.max(1,rad-rim),fill);
   if(space){
      plate(xx+ww*.13,yy+rim*2,ww*.74,Math.max(1,hh*.043),1,'#ffffff1d');
      print('S P A C E',x,yy+hh*.60,'bold '+Math.min(16,hh*.3)+'px Mono,monospace',down?'#262621':'#e5dec9')
   }else{
     let text=v==='SHIFT'?'⇧':v==='LOCK'?'⇪':v;
     let size=Math.min(kw*(text.length>1?.292:.54),hh*(text.length>1?.39:.624),45);
     if(text==='⇪'||text==='⇧'||text==='⌫'||text==='↵'){
        p.save();p.translate(x,yy+hh*.5);let ss=Math.min(kw,hh)*.033;p.scale(ss,ss);
        p.lineCap='round';p.lineJoin='round';p.strokeStyle=down||lock?'#252220':'#fff8e2';p.lineWidth=1.85;
        p.stroke(new Path2D(text==='⌫'?'M-10 0 -4-7H10V7H-4Z M0-3 6 3M0 3 6-3':text==='↵'?'M8-6V2H-8M-3-3-8 2-3 7':text==='⇧'?'M0-9 -9 0H-4V8H4V0H9Z':'M0-10 -9-1H-4V4H4V-1H9Z M-4 8H4'));p.restore()
     }else{
     p.textBaseline='middle';print(text,x,yy+hh*.538,(text.length===1?'500 ':'bold ')+size+'px '+(/[⇧⇪↵⌫]/.test(text)?'Arial,sans-serif':'Mono,monospace'),down||lock?'#252220':'#fff8e2');p.textBaseline='alphabetic'}
   }
 }
 function iAmMetal(k){return k.l!==3}
 let titleH=sy*.225;
 plate(half-titleH*2.32,kBottom-sy*.373,titleH*4.64,titleH,titleH*.12,'#34483f');
 print('S Y S T E M',half,kBottom-sy*.205,'bold '+(titleH*.627)+'px Mono,monospace','#f6eedb');
 const crowd=$('actors');
 for(let i of [0,1]){
   const k=crewHands[i],b=boxes.find(a=>a.key===k?.key);
   const sign=i?1:-1,H=Math.min(sy*(phone?1.95:2.44),mw*(slim?.203:.169),ph*.63);
   const homeX=half+sign*mw*.441,homeY=top+sy*.15;
   let x=homeX,y=homeY,pose=0,rot=0,z=1;
   const hello=movie?-3200:portraitSpots[i]?.hello||-3200;
   if((movie||!preferLow)&&(t-hello<790||air&&air.done||!air&&t%9300>8650&&i===Math.floor(t/9300)%2)){pose=3;rot=.06*sin(t/76)}
   if(b&&k&&t-k.t<k.jump+372&&(!preferLow||movie)){
     let tt=t-k.t,out=tt<k.jump,back=tt>k.jump+89;
     const u=clamp(out?tt/k.jump:back?(tt-k.jump-89)/283:1,0,1),amt=u*u*(3-2*u);
     const end=b.y+sy*.12,from=movie?k.filmFrom:k.from;
     x=lerp(back?b.x:from?.x??homeX,back?homeX:b.x,amt);
     y=lerp(back?end:from?.y??homeY,back?homeY:end,amt)-sin(u*PI)*sy*(out?.77:1.07);
     rot=sign*(out?1:-1)*.25*sin(u*PI);pose=out?1:back?3:2;
     z=.93+sin(u*PI)*.12;
     if(!back&&!out){
       y+=sy*.075;
       for(let n=0;n<5;n++){
          let a=PI*(n/4),r=sy*(.36+.39*(tt-k.jump)/90);
          oval(x+cos(a)*r,y-sin(a)*r,sy*.038,sy*.038,'#ffda73')
       }
     }
   }
   if(!movie&&focusDrag?.hand===i){x=focusDrag.p.x;y=focusDrag.p.y-9;pose=1;rot=.14*sign;z=1.09}
   let ah=H*z;
   oval(x,y+1,ah*.21,ah*.054,'#10171651');
   p.save();p.translate(x,y);p.rotate(rot);
   if(crowd.complete&&crowd.naturalWidth)p.drawImage(crowd,160*pose,205*i,160,205,-ah*.39,-ah*.882,ah*.78,ah);
   p.restore();spots.push({x,y,h:ah,hello})
 }
 if(!movie)portraitSpots=spots;else if(air)air.movieSpots=spots;
 if(movie){
   print('L E G O M O R P H    ·    B E A C O N   P O S T',half,h-h*.019,'bold 15px Mono,monospace','#fff5d2')
 }
 p.restore()
}



// Offline export. AVC samples and mono audio are scheduled on the same clock.
// No frames depend on how quickly the browser can draw to the screen.
function movieFile(width,height,rate,vs,avcc,as,spec,isOpus){
 const raw=(...a)=>Uint8Array.of(...a), ascii=s=>Uint8Array.from(s,x=>x.charCodeAt(0));
 const word=n=>raw(n>>8,n),wide=n=>raw(n>>>24,n>>>16,n>>>8,n);
 const zeros=n=>new Uint8Array(n);
 function join(...parts){
   const a=new Uint8Array(parts.reduce((sum,p)=>sum+p.length,0));let offset=0;
   for(const b of parts){a.set(b,offset);offset+=b.length}return a
 }
 const box=(tag,...args)=>join(wide(8+args.reduce((s,a)=>s+a.length,0)),ascii(tag),...args);
 const full=(tag,flags,...args)=>box(tag,wide(flags),...args);
 const brand=box('ftyp',ascii('isom'),wide(512),ascii('isomiso2avc1mp41'));
 const ident=join(wide(65536),zeros(12),wide(65536),zeros(12),wide(1073741824));
 const duration=Math.ceil(vs.length*1000/rate);
 const mh=full('mvhd',0,zeros(8),wide(1000),wide(duration),wide(65536),word(256),zeros(10),ident,zeros(24),wide(as.length?3:2));
 function track(withSound,start,data){
    let step=withSound?(isOpus?960:1024):1,scale=withSound?48000:rate;
    const tk=full('tkhd',7,zeros(8),wide(withSound?2:1),wide(0),wide(Math.ceil(1000*step*data.length/scale)),zeros(12),word(withSound?256:0),word(0),ident,wide(withSound?0:width*65536),wide(withSound?0:height*65536));
    const md=full('mdhd',0,zeros(8),wide(scale),wide(step*data.length),word(0x55c4),word(0));
    const hd=full('hdlr',0,wide(0),ascii(withSound?'soun':'vide'),zeros(12),ascii(withSound?'SoundHandler\0':'VideoHandler\0'));
    const di=box('dinf',full('dref',0,wide(1),full('url ',1)));
    const main=withSound?full('smhd',0,wide(0)):full('vmhd',1,zeros(8));
    let desc;
    if(!withSound){
       desc=box('avc1',zeros(6),word(1),zeros(16),word(width),word(height),wide(72<<16),wide(72<<16),wide(0),word(1),zeros(32),word(24),word(65535),box('avcC',avcc))
    }else{
       let extra;
       if(isOpus)extra=box('dOps',raw(0,1),word(312),wide(48000),word(0),raw(0));
       else{
          const descriptor=(id,p)=>join(raw(id,p.length),p);
          const dec=descriptor(4,join(raw(64,21,0,6,0),wide(128000),wide(96000),descriptor(5,spec||raw(0x11,0x88))));
          extra=full('esds',0,descriptor(3,join(word(2),raw(0),dec,raw(6,1,2))))
       }
       desc=box(isOpus?'Opus':'mp4a',zeros(6),word(1),zeros(8),word(1),word(16),wide(0),wide(48000*65536),extra)
    }
    const count=data.length,points=[];
    const lengths=new Uint8Array(count*4),size=new DataView(lengths.buffer);
    data.forEach((sample,i)=>{size.setUint32(i*4,sample.buf.length);if(sample.key)points.push(wide(i+1))});
    const st=box('stbl',full('stsd',0,wide(1),desc),full('stts',0,wide(1),wide(count),wide(step)),
      ...withSound?[]:[full('stss',0,wide(points.length),...points)],
      full('stsc',0,wide(1),wide(1),wide(count),wide(1)),full('stsz',0,wide(0),wide(count),lengths),full('stco',0,wide(1),wide(start)));
    return box('trak',tk,box('mdia',md,hd,box('minf',main,di,st)))
 }
 const sz=arr=>arr.reduce((sum,v)=>sum+v.buf.length,0),sv=sz(vs);
 const begin=brand.length+8;
 const moov=box('moov',mh,track(false,begin,vs),...as.length?[track(true,begin+sv,as)]:[]);
 return new Blob([brand,wide(sv+sz(as)+8),ascii('mdat'),...vs.map(v=>v.buf),...as.map(v=>v.buf),moov],{type:'video/mp4'})
}
function soundtrack(a,frames,fps){
 const samples=new Float32Array(Math.ceil(frames*48000/fps));
 let seed=1993;
 function ding(t,hz){
   const n=round(t*48);
   for(let j=0;j<34000&&j+n<samples.length;j++){
      let v=j/48000;
      samples[j+n]+=(.092*sin(2*PI*v*hz)+.05*sin(2*PI*v*hz*2.02))*Math.exp(-6.4*v)
   }
 }
 function strike(t,level){
   let n=round(t*48),prev=0;
   for(let j=0;j<3750&&j+n<samples.length;j++){
     let v=j/48000;seed=Math.imul(1664525,seed)+1013904223|0;let hiss=seed/2147483648,val=(hiss-prev)*.26;prev=hiss;
     samples[j+n]+=level*(val*Math.exp(-166*v)+.13*Math.sin(2*PI*286*v)*Math.exp(-53*v)+.049*sin(2*PI*1000*v)*Math.exp(-93*v));
     if(j<760&&j+n+1810<samples.length)samples[j+n+1810]+=.33*level*val*Math.exp(-170*v)
   }
 }
 let last=-1e5;
 a.schedule.forEach((time,i)=>{
    if(time-last<34)return;
    last=time;
    const c=a.page.text[i][0];strike(time,c===' '? .56:1);
    if(c==='\n'){ding(time,1580);for(let k=1;k<=6;k++)strike(time+18*k,.32)}
 });
 ding(a.schedule.at(-1)+464,1663);return samples
}
async function encodePost(a){
 const fps=24,ww=900,hh=1120,frames=Math.ceil(a.duration*fps/1000);
 const cfg={codec:'avc1.420020',width:ww,height:hh,framerate:fps,bitrate:3600000,latencyMode:'realtime',avc:{format:'avc'}};
 if(!window.VideoEncoder||!(await VideoEncoder.isConfigSupported(cfg)).supported)throw Error('AVC unavailable');
 let vc,ac,err,avcc,spec,opus=false,vs=[],as=[];
 let check=()=>{if(a.cancel||screening!==a)throw Error('Stopped');if(err)throw err};
 let collect=(list)=>(chunk,meta)=>{
   if(meta?.decoderConfig?.description){
      let bytes=new Uint8Array(meta.decoderConfig.description);
      if(list===vs)avcc=bytes;else spec=bytes
   }
   const buf=new Uint8Array(chunk.byteLength);chunk.copyTo(buf);
   list.push({key:chunk.type==='key',buf,t:chunk.timestamp})
 };
 let fail=e=>{err=e};
 const breather=()=>new Promise(r=>setTimeout(r,1));
 try{
    check();
    if(K.soundSwitch()){
      let config={codec:'mp4a.40.2',numberOfChannels:1,sampleRate:48000,bitrate:96000};
      if(!window.AudioEncoder)throw Error('No offline audio');
      if(!(await AudioEncoder.isConfigSupported(config)).supported){opus=true;config.codec='opus'}
      ac=new AudioEncoder({output:collect(as),error:fail});ac.configure(config);
      const sound=soundtrack(a,frames,fps),chunk=opus?960:1024;
      for(let start=0;start<sound.length;start+=chunk){
         check();let buf=new Float32Array(chunk);buf.set(sound.subarray(start,start+chunk));
         const ad=new AudioData({format:'f32',sampleRate:48000,numberOfFrames:chunk,numberOfChannels:1,timestamp:round(start*1e6/48000),data:buf});
         ac.encode(ad);ad.close();if(ac.encodeQueueSize>32)await breather()
      }
      await ac.flush();check();if(!as.length)throw Error('Empty audio')
    }
    vc=new VideoEncoder({output:collect(vs),error:fail});vc.configure(cfg);
    const canvas=document.createElement('canvas');canvas.width=ww;canvas.height=hh;
    const ctx=canvas.getContext('2d',{alpha:false,willReadFrequently:true});
    const step=1000/fps;
    for(let i=0;i<frames;i++){
       check();
       const stamp=round(1000000*i/fps),time=a.start+i*step;
       animateLetter(a,time,false);
       postPicture(ctx,ww,hh,time,true);
       const f=new VideoFrame(canvas,{timestamp:stamp,duration:round(1e6*(i+1)/fps)-stamp});
       vc.encode(f,{keyFrame:i%48===0});f.close();
       let el=$('projected');if(el)el.style.width=(100*(i+1)/frames)+'%';
       a.clock=time;draw=true;
       if(i%3===0||vc.encodeQueueSize>5)await breather();
       while(vc.encodeQueueSize>10){await breather();check()}
    }
    await vc.flush();check();
    if(!avcc||vs.length!==frames||vs.some((v,i)=>i&&v.t<vs[i-1].t))throw Error('Frame mismatch');
    return movieFile(ww,hh,fps,vs,avcc,as,spec,opus)
 }finally{
    if(vc&&vc.state!=='closed')vc.close();
    if(ac&&ac.state!=='closed')ac.close()
 }
}



// An addressed letter lives only in the URL fragment. It is replayed in a
// private, read-only page object. Never route incoming text through writeStrike.
const postAddress='https://hartswf0.github.io/in-other-worlds/legomorph/typewriter/';
let screening=null,cinemaBus=null,reel=null,projectionHome='keys';
function addressOf(page){
 let flips=[],val=0;
 page.text.forEach(([c,k],i)=>{if(k!==val){flips.push(i);val=k}});
 let raw=new TextEncoder().encode(JSON.stringify([page.text.map(a=>a[0]).join(''),flips,+page.headed,manuscript.body]));
 if(raw.length>11000)return null;
 const token=btoa(String.fromCharCode(...raw)).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
 return postAddress+'#letter='+token
}
function readAddress(){
 if(!location.hash.startsWith('#letter='))return;
 try{
   let v=location.hash.slice(8);
   if(!v||v.length>15200||!/^[a-zA-Z0-9_-]+$/.test(v))throw Error();
   const bytes=Uint8Array.from(atob(v.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
   const [txt,flips,head,col]=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(bytes));
   if(typeof txt!=='string'||!txt.trim()||!Array.isArray(flips)||!flips.every(Number.isSafeInteger))throw Error();
   const flip=new Set(flips);let ink=0;
   let text=Array.from(txt,(c,i)=>[c,flip.has(i)?(ink=1-ink):ink]);
   startProjection({text,headed:!!head,color:Number.isInteger(col)&&pressThemes[col]?col:0},true,false)
 }catch{say('This letter link is incomplete. Ask for a new link.',5500)}
}
async function sendPage(native){
 const url=addressOf(sheet());
 if(!url){say('This letter is long. Send a video, PNG or text file.',5000);return}
 if(native&&navigator.share){
   try{await navigator.share({title:'A letter from Beacon Island',url});return}
   catch(e){if(e.name==='AbortError')return}
 }
 try{await navigator.clipboard.writeText(url);say('Letter link copied. Paste it into a message.',3500)}
 catch{
   const f=$('linkField');f.value=url;$('manualLink').hidden=false;f.focus();f.select()
 }
}
function clearLink(){
 if(location.hash.startsWith('#letter='))try{window.history.replaceState(null,'',location.href.split('#')[0])}catch{}
}
function exitFilm(reply=false,preserveHash=false){
 const a=screening;if(!a)return;
 if(a.movie){
    a.cancel=true;finishRecorder(a);
 }
 if(a.incoming&&!preserveHash)clearLink();
 screening=null;crewHands=[null,null];portraitSpots=[];postOpen=false;
 if(reply){if(sheet().text.length)getPage(0,true);showPress('keys')}
 else showPress(a.incoming?'desk':projectionHome)
}
function startProjection(page,incoming=false,movie=false){
 lastToast=0;$('toast').style.opacity=0;if(!screening)projectionHome=ps.view;
 else if(screening.movie)return;
 if(!page.text.length)return;
 const a={page,incoming,movie,color:page.color??manuscript.body,ink:0,num:false,visible:{text:[],pos:0,headed:page.headed},start:now(),pos:0,done:false,finished:false};
 screening=a;
 crewHands=[null,null];portraitSpots=[];focusDrag=null;ps.hits.clear();postOpen=false;
 if(ps.view!=='keys')showPress('keys');else drawEdges();
 const factor=clamp(17000/page.text.length,28,164);
 let next=incoming?920:530;
 a.schedule=page.text.map(([ch])=>{
    let at=next;next+=factor+(/[.!?]/.test(ch)?Math.min(165,factor):ch==='\n'?Math.min(300,2*factor):ch===' '?factor*.25:0);
    return at
 });
 a.duration=next+1780;
 a.start=now();draw=true;
 if(movie){
    a.encoding=true;a.clock=a.start;
    encodePost(a).then(data=>{
      if(!a.cancel&&screening===a){
        a.finished=true;a.done=true;a.encoding=false;
        completeMovie(a,data,'mp4')
      }
    }).catch(()=>{
      if(a.cancel||screening!==a)return;
      a.encoding=false;a.pos=0;a.start=now();a.done=false;a.visible.text=[];a.visible.pos=0;crewHands=[null,null];
      try{beginRecorder(a)}
      catch(err){
        a.cancel=true;finishRecorder(a);screening=null;showPress(projectionHome);postOpen=true;drawEdges();
        say('Video recording is unavailable here. Use Copy link for the animated letter.',5400)
      }
    })
 }
}
function completeMovie(a,data,suffix){
 reel={data,suffix};a.movie=false;a.ready=true;drawEdges();giveFile(reel.data,reel.suffix);
 say('Video ready · '+reel.suffix.toUpperCase(),2000)
}
function projectedKey(c,a){
 a.num=false;
 const v=c==='\n'?'↵':c.toUpperCase();
 let k=keyGrid.find(k=>k.key===v);
 if(!k){
    k=keyGrid.find(k=>rowsNums[k.l][k.j]===v);a.num=!!k
 }
 return k
}
function animateLetter(a,t,withAudio=true){
 const elapsed=t-a.start;
 let k=null,ch='',last=0;
 while(a.pos<a.schedule.length&&elapsed>=a.schedule[a.pos]){
    const item=a.page.text[a.pos];a.visible.text.push(item);a.visible.pos=++a.pos;
    [ch,a.ink]=item;last++
 }
 if(last){
    k=projectedKey(ch,a);if(k)hopPortrait(k,t);
    if(withAudio&&(!a.incoming||a.unlocked))clack(ch==='\n'?'return':ch===' '?'tick':'key');
    draw=true
 }
 if(!a.done&&a.pos===a.schedule.length&&elapsed>a.schedule[a.pos-1]+463){
   a.done=true;a.num=false;if(withAudio&&(!a.incoming||a.unlocked))clack('bell');draw=true
 }
}
function advanceFilm(t){
 const a=screening;if(!a||a.finished||a.encoding)return;
 const elapsed=t-a.start;
 animateLetter(a,t);
 let progress=$('projected');
 if(progress)progress.style.width=(100*clamp(elapsed/a.duration,0,1))+'%';
 if(a.movie&&a.ctx&&t-(a.frame||0)>=32){
   postPicture(a.ctx,900,1120,t,true);a.frame=t
 }
 if(elapsed>=a.duration){
   a.finished=true;
   if(a.movie)finishRecorder(a);
   drawEdges();draw=true
 }
}
function beginRecorder(a){
 if(!window.MediaRecorder||!HTMLCanvasElement.prototype.captureStream)throw Error();
 const c=document.createElement('canvas');c.width=900;c.height=1120;
 a.ctx=c.getContext('2d',{alpha:false,willReadFrequently:true});
 if(!woodPose)drawTimber();postPicture(a.ctx,900,1120,now(),true);
 const stream=a.stream=c.captureStream(25);
 if(K.soundSwitch())try{
   const audio=typeAudio??=new (window.AudioContext||window.webkitAudioContext)();
   audio.resume().catch(()=>{});cinemaBus=audio.createMediaStreamDestination();
   for(const track of cinemaBus.stream.getAudioTracks())stream.addTrack(track)
 }catch{cinemaBus=null}
 let recorder;
 for(let mimeType of ['video/mp4;codecs=avc1.42E01F,mp4a.40.2','video/mp4','video/webm;codecs=vp8,opus','video/webm','']){
   if(mimeType&&!MediaRecorder.isTypeSupported(mimeType))continue;
   try{
     recorder=new MediaRecorder(stream,{...(mimeType?{mimeType}:{}),videoBitsPerSecond:4380000});
     break
   }catch{}
 }
 if(!recorder)throw Error();
 a.recorder=recorder;
 let bins=[];
 recorder.ondataavailable=e=>{if(e.data?.size)bins.push(e.data)};
 recorder.onerror=()=>{if(screening===a){exitFilm();say('Video capture stopped. Send a letter link instead.',4000)}};
 recorder.onstop=()=>{
    for(let track of stream.getTracks())track.stop();
    if(a.cancel||screening!==a)return;
    if(!bins.length){exitFilm();say('No video was captured. Use the letter link.');return}
    let mp4=(recorder.mimeType||bins[0].type).includes('mp4');
    completeMovie(a,new Blob(bins,{type:mp4?'video/mp4':'video/webm'}),mp4?'mp4':'webm')
 };
 recorder.start(600)
}
function finishRecorder(a){
 cinemaBus=null;
 if(a.recorder?.state==='recording')a.recorder.stop();
 else if(!a.recorder)for(let track of a.stream?.getTracks()||[])track.stop()
}
async function deliverVideo(){
 if(!reel)return;
 const file=new File([reel.data],'Beacon-Post.'+reel.suffix,{type:reel.data.type});
 if(navigator.canShare?.({files:[file]})){
    try{await navigator.share({files:[file],title:'A letter from Beacon Island'});return}
    catch(e){if(e.name==='AbortError')return}
 }
 giveFile(reel.data,reel.suffix)
}
function postalAction(k){
 switch(k){
   case 'send':if(!plain().trim()){if(!atKeys())showPress('keys');say('Write a message, then tap Send.',2400);return true}
      $('typeInput').blur();postOpen=!postOpen;drawEdges();if(postOpen&&atKeys())say('Anyone with the link can read your letter.',2500);return true;
   case 'closePost':postOpen=false;$('manualLink').hidden=true;drawEdges();return true;
   case 'listenPost':if(screening){screening.unlocked=true;K.soundSwitch(true);clack('bell');drawEdges()}return true;
   case 'mailLink':{
      let url=addressOf(sheet());if(!url||url.length>1850){say('This email link is long. Use Copy link or Video.',3900);return true}
      window.location.href='mailto:?subject='+encodeURIComponent('A letter from Beacon Island')+'&body='+encodeURIComponent('Jo and Alba have a letter for you.\n\n'+url);
      return true
   }
   case 'copyLink':case 'sendLink':sendPage(k==='sendLink');return true;
   case 'video':case 'replay':startProjection({...copy(sheet()),color:manuscript.body},false,k==='video');return true;
   case 'again':{const a=screening;if(!a)return true;startProjection(a.page,a.incoming);screening.unlocked=true;return true}
   case 'stopReel':exitFilm();return true;
   case 'reply':exitFilm(true);return true;
   case 'deliver':deliverVideo();return true;
   case 'saveFilm':if(reel)giveFile(reel.data,reel.suffix);return true;
   case 'skipFilm':if(screening&&!screening.movie){screening.start=now()-screening.duration;advanceFilm(now())}return true;
   case 'phoneInput':keyboardFocus();return true;
   case 'writeHere':showPress('keys');return true;
   default:return false
 }
}


const icons={density:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
 undo:'M9 5 3 11l6 6M3 11h11a6 6 0 1 1 0 12',redo:'M15 5l6 6-6 6m6-6H10a6 6 0 1 0 0 12',less:'M5 12h14',more:'M5 12h14M12 5v14',
 fit:'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5m4-3h8m-4-4v8',
 audio:'M3 9h4l5-5v16l-5-5H3ZM16 8a6 6 0 0 1 0 8M19 5a10 10 0 0 1 0 14',
 silent:'M3 9h4l5-5v16l-5-5H3ZM16 9l6 6m-6 0 6-6',
 reset:'M3 4v6h6m-6 0a9 9 0 1 1 1 7',
 rotate:'M20 4v6h-6m6 0a8.7 8.7 0 1 0-.8 7M10 10h4v4h-4z',
 copy:'M9 9h11v11H9zM5 15H3V3h12v2m-3 9h5m-2.5-2.5v5',
 pick:'M9 7h7a6 6 0 0 1 0 10H9a6 6 0 0 1 0-10Zm-5 5h5',
 paint:'M4 4h13v6H4zm13 3h4v6h-9v3m-1 0h2v5h-2Z',
 move:'M3 12h18M12 3v18M9 6l3-3 3 3m-6 12 3 3 3-3M6 9l-3 3 3 3m12-6 3 3-3 3',
 multi:'M3 3h8v8H3zm10 10h8v8h-8ZM7 15v6M4 18h6m5-11 2 2 4-5',
 group:'M3 7l9-5 9 5v10l-9 5-9-5ZM3 7l9 5 9-5m-9 5v10',
 split:'M3 4h7v7H3zM14 4h7v7h-7zM3 15h7v6H3zM14 15h7v6h-7z',
 smash:'M3 6l6 2 3-6 2 6 7-2-3 6 4 4-7 1-3 5-3-5-7-1 4-4zM12 9l-2 4h4l-2 3',
 remove:'M4 6h16m-12 0V3h8v3m-10 0 1 15h10l1-15m-8 4v7m4-7v7',
 drive:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM3 11h18m-9 1v9m-8-9 5 3m11-3-5 3',
 walk:'M14 5a2 2 0 1 1 .01 0M13 7l-2 7 4 2 2 5m-6-7-2 4-4 3m8-13-5 2-2 4m7-6 3 4h4',
 close:'M5 5l14 14M5 19 19 5',next:'m9 5 7 7-7 7',prev:'m15 5-7 7 7 7',
 expand:'M4 16l8-8 8 8m-16-6 8-8 8 8',fold:'m4 8 8 8 8-8M4 14l8 8 8-8',
 find:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
 mix:'M3 6h3c5 0 6 12 12 12h3m-3-3 3 3-3 3m-15-3h3c2 0 3-1 4-3m4-6c1-2 2-3 4-3h3l-3-3m3 3-3 3',
 pin:'m12 2 3 6.5 7 .9-5 5 1.2 7L12 18l-6.2 3.4 1.2-7-5-5 7-.9z',
 export:'M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5',import:'M12 15V3M7 8l5-5 5 5M4 16v5h16v-5',
 up:'M12 21V3M4 11l8-8 8 8',down:'M12 3v18m-8-8 8 8 8-8',left:'M21 12H3m8-8-8 8 8 8',right:'M3 12h18m-8-8 8 8-8 8',
 brake:'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M10 9v6m4-6v6',
 fits:'M3 16h18v5H3zM6 16v-3h3v3m6 0v-3h3v3M12 2v7m-3-3 3 3 3-3'
};
const icon=k=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+icons[k]+'"/></svg>';
const escapeHTML=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;').replaceAll('>','&gt;');
const act=(a,t,cls='',i=a,tip=t)=>'<button type="button" data-do="'+a+'" class="'+cls+'" title="'+escapeHTML(tip)+'">'+icon(i)+t+'</button>';
const bar='<i class="sep"></i>';
function say(s,ms=3400){
 $('toast').textContent=s;$('toast').style.opacity=1;lastToast=now()+ms
}
let mixes=['Minifigs','Vehicles','House'],lastSource='',lastSection='',favorites=['Farm tractor','Jo','wall','Floatplane','barn','lookout','cottage','Mower','bin','3001','Town car','3471','Noa','marker','Digger','beacon','60592','Helicopter','Scooter','3034','Cow','bloom','roof','Runabout','3633','Hauler','launch','post','stair','Trainer','gate','Trailer'];
const sections=['All','Minifigs','Vehicles','House','Kits','Parts','Spare parts','Animals','Pinned','Fits','Garden','Bricks','Plates','Tiles','Slopes','Round','Technic'];
const isCat=(a,k)=>k==='House'?['House parts','Slopes','Structures'].includes(a.sub):a.cat===k||a.sub===k;
function modelDims(ls){
 const b=bounds(ls);
 return ls.length===1&&person(ls[0])?(Math.round((b.h-b.y)*4)/10)+' studs tall':dims(b)
}
function dims(b){return [b.w,b.d].map(v=>Math.round(v*10)/10).join(' × ')+' studs'}
function findFit(item,site){
 const src=item.parts;
 if(!src?.length||src[0].name)return null;
 let best=null,score=Infinity;
 for(let k=0;k<(src.length===1&&width(src[0])!==depth(src[0])?2:1);k++){
   const set=turnSet(src,k),base=bounds(set);
   const ends=set.filter(a=>a.y===base.y).flatMap(a=>ports(a,'dn'));
   ends.sort((a,b)=>Math.hypot(a[0],a[1])-Math.hypot(b[0],b[1]));
   for(let [x,z]of ends.slice(0,12)){
     let f=plan(set,{x:site.x-x,z:site.z-z},S.objs,true);
     if(!f||f.lift!==site.y)continue;
     if(!f.list.some(b=>b.y===site.y&&ports(b,'dn').some(([u,v])=>u===site.x&&v===site.z)))continue;
     let q=Math.hypot(x,z)-Math.min(5,f.contacts)*.17;if(q<score){best=f;score=q}
     if(f)break
   }
 }
 return best
}
function candidates(){
 let site=activeSite;if(!site)return [];
 const hist=S.history.filter(id=>CAT[id]),base=by(site.parent),support=nextModel.support[base?.n]||{};
 let order=nextRank(hist);
 for(let p of order)p.score+=.18*Math.log1p(support[p.n]||0);
 order.sort((a,b)=>b.score-a.score);
 let list=[],kits=[],placed=pieces(S.objs).slice(-2);
 for(let {n}of order){
   let it=items[n],fit=findFit(it,site);
   if(fit)list.push({...it,fit})
 }
 for(let it of all)if(it.cat==='Kits'&&it.parts.every(a=>a.n)){
   let fit=findFit(it,site);if(fit)kits.push({...it,fit})
 }
 if(base?.n){
  const front=list.find(t=>t.key===base.n);
  if(front)list=[front,...list.filter(a=>a!==front)]
 }
 // Continue a repeated spacing only when the next footprint still lands cleanly.
 if(placed.length===2){
  let [a,b]=placed;
  if(a.n===b.n&&a.r===b.r&&b.id===site.parent&&a.y===b.y&&dist(a,b)<10&&dist(a,b)>.1){
    const it=items[b.n],fit=plan([b],{x:2*b.x-a.x,z:2*b.z-a.z});
    if(fit&&fit.lift===a.y)list.unshift({...it,label:'Continue row',fit})
  }
 }
 return list.slice(0,2).concat(kits.slice(0,3),list.slice(2),kits.slice(3))
}
function askSite(p,preserve=false){
 if(!p)return;
 activeSite=p;extras=false;dock=wide?(preserve?'edit':'home'):'pile';if(!preserve)sel=[];section='Fits';query='';facet=[];showMix=false;starMode=false;multiple=false;$('search').value='';
 actions();tray();if(!active.length){activeSite=null;section='Parts';tray();actions();say('Choose another stud.')}else say(preserve?'Selected. Tap a suggestion to build on top.':'Tap a piece to fit it here.');draw=true
}
function siteOnTop(id,preserve=false){
 let a=by(id);if(a?.n){let u=ports(a,'up').sort((p,q)=>Math.hypot(a.x-p[0],a.z-p[1])-Math.hypot(a.x-q[0],a.z-q[1]))[0];
 if(u){askSite({x:u[0],z:u[1],y:topOf(a),parent:a.id},preserve);return}}
 activeSite=null;section='Parts';tray();say('Flat top. Choose a new spot.')
}
function showFits(){
 if(selected()[0]?.n){siteOnTop(sel[0]);return}
 let t=S.objs.filter(b=>b.n&&CAT[b.n].up.length).at(-1);
 if(t&&S.mode==='pad'){siteOnTop(t.id);return}
 let x=snap(cam.cx,1),z=snap(cam.cz,1),targ=near([stamp(3005,4)],{x,z},S.objs,42,false);
 if(targ)askSite({x:targ.bb.x,z:targ.bb.z,y:0});else say('Tap any exposed stud.')
}
function filterTo(v){
 if(v==='Fits'){if(!activeSite)showFits();else{section='Fits';tray()}return}
 if(showMix&&v!=='All'&&v!=='Pinned'){
   mixes=mixes.includes(v)?mixes.filter(k=>k!==v):[...mixes,v];section='Mix'
 }else{showMix=false;section=v}
 query='';$('search').value='';facet=[];starMode=false;
 tray();$('stock').scrollTo(0,0)
}
function chip(k,s,n,on,act='cat'){
 return '<button data-'+act+'="'+escapeHTML(k)+'" class="'+(on?'on':'')+'" aria-pressed="'+on+'">'+escapeHTML(s)+(n==null?'':'<small>'+n+'</small>')+'</button>'
}
function tray(){
 aim=null;draw=true;if(ride||!wide&&dock!=='pile')return;
 if(section==='Fits'&&!activeSite){section='All';facet=[]}
 let isMix=section==='Mix';
 const menu=sections.map(k=>chip(k,k,k==='All'?all.length:k==='Pinned'?pins.length:k==='Fits'?null:all.filter(b=>isCat(b,k)).length,section===k||isMix&&mixes.includes(k)));
 if(wide)for(let i=0;i<menu.length;i++)menu[i]=menu[i].replace('>', '>'+pic(categories[sections[i]]));
 let sx=$('branches').scrollLeft;
 $('branches').innerHTML=menu.join('');$('branches').scrollLeft=sx;
 if(lastSection!==section){let activeEl=$('branches').querySelector('.on');if(activeEl&&(activeEl.offsetLeft+activeEl.offsetWidth-sx>$('branches').clientWidth||activeEl.offsetLeft<sx))activeEl.scrollIntoView({block:'nearest',inline:'nearest'});lastSection=section}
 let subset=section==='Fits'?candidates():section==='Pinned'?pins.map(k=>items[k]).filter(Boolean):isMix?all.filter(a=>mixes.some(k=>isCat(a,k))):section==='All'?[...favorites.map(k=>items[k]).filter(Boolean),...all.filter(a=>!favorites.includes(a.key))]:all.filter(a=>isCat(a,section));
 const subs=[...new Set(subset.map(a=>a.sub))];
 $('sub').innerHTML=chip('all','All',subset.length,!facet.length,'facet')+subs.map(s=>chip(s,s,subset.filter(t=>t.sub===s).length,facet.includes(s),'facet')).join('');
 const str=query.toLowerCase().split(/\s+/).filter(Boolean);
 active=subset.filter(a=>(!facet.length||facet.includes(a.sub))&&str.every(s=>(a.label+' '+a.key+' '+a.cat+' '+a.sub+' '+a.tag).toLowerCase().replaceAll('×','x').replaceAll(' ','').includes(s)));
 
 if(!wide&&section==='Vehicles'){let order=['Floatplane','Farm tractor','Digger','Mower','Town car','Rowboat','Helicopter'];active.sort((a,b)=>(order.includes(a.key)?order.indexOf(a.key):25)-(order.includes(b.key)?order.indexOf(b.key):25))}
 if(!wide&&['Bricks','Parts'].includes(section)){let order=['3001','3020','3003','60594','3471','3038','3307'];active.sort((a,b)=>(order.includes(a.key)?order.indexOf(a.key):25)-(order.includes(b.key)?order.indexOf(b.key):25))}
 railCaption();
 $('count').textContent=active.length+' shown';
 for(let [k,on,t] of [['mix',showMix,'Mix'],['pin',starMode,'Pin']]){
   $(k).innerHTML=icon(k)+'<span>'+t+'</span>';$(k).classList.toggle('on',on);$(k).setAttribute('aria-pressed',String(on))
 }
 $('find').classList.toggle('on',!!query);
 let source=active.map(a=>a.key).join('~')+'*'+pins.join('+')+starMode+section+wide+(active[0]?.label||'');
 if(lastSource===source){if(section==='Fits')$('stock').scrollTo(0,0);return}
 let stock=$('stock'),prevX=stock.scrollLeft,prevY=stock.scrollTop;lastSource=source;
 stock.innerHTML=active.map((a,i)=>{
   const name=escapeHTML(a.label),tip=escapeHTML(a.label+(a.cat==='Parts'?' · '+a.key:'')+' · '+modelDims(a.parts));
   return '<button class="tile" data-ix="'+i+'" style="--tilt:'+([0,-3,1.7,-2.1,2.1,0,3,-3][i%8])+'deg" title="'+tip+'" aria-label="'+name+'"><img draggable="false" alt="" loading="lazy" data-pic="'+i+'"><span>'+name+'</span>'+(pins.includes(a.key)?'<em>★</em>':starMode?'<em class="more">＋</em>':'')+'</button>'
 }).join('')||'<div id="empty">'+(section==='Pinned'?'Use Pin to collect pieces here.':section==='Fits'?'Tap a stud on the pad or select a brick and choose Fits.':showMix?'Tap the categories you want to combine.':'No matches. Try a different category or part number.')+'</div>';
 for(let img of stock.querySelectorAll('img')){let a=active[+img.dataset.pic];img.src=tileImage(a)}
 if(starMode){stock.scrollLeft=prevX;stock.scrollTop=prevY}else stock.scrollTo(0,0)
}
const kitPics=new Map();
function tileImage(it){
 if(!it.icon)return 'data:image/webp;base64,'+ICONS[it.key];
 if(kitPics.has(it.key))return kitPics.get(it.key);
 const size=210, b=bounds(it.parts), y=.57,p=.56,cam2=G.camera(0,0,1,y,p);
 const ext=b.w*Math.cos(y)+b.d*Math.sin(y),range=(b.d*Math.cos(y)+b.w*Math.sin(y))*Math.sin(p)+(b.h-b.y)*.4*Math.cos(p);
 const sc=(size-10)/Math.max(ext,range,.1),m=cam2.project(b.x,(b.y+b.h)*.2,b.z);
 const v=G.camera(size/2-m.x*sc,size/2-m.y*sc,sc,y,p),frame=G.buffer(size,size),cv=G.canvas(size,size);
 G.paint(frame,rowsFor(it.parts),v);G.finish(frame,v,null,false);
 cv.getContext('2d').putImageData(frame.pic,0,0);
 const url=cv.toDataURL('image/webp',.88);kitPics.set(it.key,url);return url
}
function pinIt(it){
 let i=pins.indexOf(it.key);
 if(i!==-1)pins.splice(i,1);else pins.push(it.key);
 tray();persist();say(pins.length+' pinned. Choose Pinned to use your set.',2100);sound('tick')
}
function download(){
 const nodes=[...new Set(active.map(i=>i.sub))].map(sub=>({name:sub,path:['LegoMorph',sub],parts:active.filter(i=>i.sub===sub).map(a=>({filename:a.key.replace(/^@/,'')+'.dat',key:a.key,description:a.label}))}));
 const file={exportType:'taxonomy-batch',rootName:'LegoMorph',selectionCount:nodes.length,nodes,custom:custom.filter(c=>active.some(i=>i.key===c.key))};
 const a=document.createElement('a');a.download='LegoMorph-spread.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(file,null,2)],{type:'application/json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
 say(active.length+' design references saved.')
}
$('files').onchange=async function(){
 try{
  let data=JSON.parse(await this.files[0].text()),sources=Array.isArray(data)?data:(data.nodes||[]).flatMap(n=>n.parts||[]);
  let match=[],no=0,keys=new Map(all.map(a=>[a.key.toLowerCase().replace(/^@/,''),a.key]));
  if(Array.isArray(data.custom)){
    let budget=1500;
    for(let m of data.custom.slice(0,60)){
      if(!/^custom[0-9]+$/.test(m?.key)||!Array.isArray(m.parts)||!m.parts.length||m.parts.length>budget)continue;
      budget-=m.parts.length;
      let parts=[];
      for(const p of m.parts){
        if(!p||![p.x,p.y,p.z,p.r].every(x=>Number.isFinite(x)&&Math.abs(x)<300)||!Number.isInteger(p.r)||p.r<0||p.r>3)break;
        let v={x:p.x,y:p.y,z:p.z,r:p.r};
        if(typeof p.n==='string'&&Object.hasOwn(CAT,p.n)&&Number.isInteger(p.c))Object.assign(v,{n:p.n,c:p.c});
        else if(typeof p.name==='string'&&Object.hasOwn(models,p.name)&&Number.isFinite(p.a)){
          Object.assign(v,{name:p.name,a:p.a});
          if(Number.isInteger(p.tint))v.tint=p.tint;
          const dress=(x,y)=>{if(!person(x))return;for(const k of ['hat','face','coat','pants'])if(typeof y[k]==='string'&&Object.hasOwn(models,y[k])&&models[y[k]].cat==='person')x[k]=y[k]};
          dress(v,p);
          if(p.rider&&Object.hasOwn(models,p.rider.name)&&person(p.rider))v.rider={name:p.rider.name,tint:Number.isInteger(p.rider.tint)?p.rider.tint:undefined};
          if(v.rider)dress(v.rider,p.rider);
        }else break;
        parts.push(v)
      }
      if(parts.length!==m.parts.length)continue;
      const same=custom.find(c=>JSON.stringify(c.parts.map(p=>[p.n,p.name,p.x,p.y,p.z,p.r,p.a,p.c,p.tint,p.hat,p.face,p.coat,p.pants,p.rider?.name,p.rider?.hat,p.rider?.face,p.rider?.coat,p.rider?.pants]))===JSON.stringify(parts.map(p=>[p.n,p.name,p.x,p.y,p.z,p.r,p.a,p.c,p.tint,p.hat,p.face,p.coat,p.pants,p.rider?.name,p.rider?.hat,p.rider?.face,p.rider?.coat,p.rider?.pants])));
      if(same){keys.set(m.key,same.key);continue}
      const id='custom'+serial(),it={key:id,label:'My build '+(custom.length+1),parts,cat:'Kits',sub:'My builds',tag:'saved',icon:parts[0].name||parts[0].n};
      custom.push(it);items[id]=it;all.push(it);keys.set(m.key,id)
    }
  }
  for(let a of sources){
    let t=String(a.key||a.filename||a.name||a).replace(/.*[\\/]/,'').replace(/\.dat$/i,'').toLowerCase().replace(/^@/,'');
    let k=keys.get(t);if(k)match.push(k);else no++
  }
  if(!match.length){say('No matching models in the offline kit.');return}
  pins=[...new Set(pins.concat(match))];persist();filterTo('Pinned');say(new Set(match).size+' designs pinned · '+no+' unavailable',5200)
 }catch{say('Choose a Taxonomizer JSON export.')}
 finally{this.value=''}
};

// Restore the Landing's two workspaces. The toy piles and short rail live in
// Play. All catalogue / taxonomy controls are available in Desk.
Object.assign(icons,{
 hat:'M3 15v-2a9 9 0 0 1 18 0v2l2 3H1zM12 4v-1M8 14v-2c0-4 2-7 4-8M3 15h18',
 pants:'M5 3h14l2 18h-7l-2-11-2 11H3zM5 7h14',
 face:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M8.5 10v1m7-1v1M8 14q4 5 8 0',
 done:'m4 12 5 5L20 6',
 desk:'M2 5h20v14H2zM2 14h20m-16-4 3-2 3 2 4-3 3 3',
 play:'M6 3l14 9-14 9Z',
 air:'M10 10l1-7 1-1 1 1 1 7 8 5v2l-8-2-1 5 3 2h-8l3-2-1-5-8 2v-2Z',
 compass:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M16 8l-2 6-6 2 2-6Z',
 moon:'M12 2a10 10 0 1 0 10 11A8 8 0 0 1 12 2Z',
 sun:'M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2',
 dress:'M7 3l-5 4 3 5 2-1v10h10V11l2 1 3-5-5-4a5 5 0 0 1-10 0',
 wave:'M8 14l-2-6c-1-2 1-3 2-1l2 4-1-8c0-2 2-2 2 0l1 6 1-6c0-2 3-1 2 1l-1 6 3-5c1-1 3 0 2 2l-2 6c4-4 5-2 4 0-5 5-4 9-9 9-3 0-5-2-7-6l-2-3c-1-2 1-3 2-2z',
 grab:'M5 3h14v12h-4M2 13h10v8H2Zm12-5-4 4m0-4v4h4',
 map:'M2 5l7-3 6 3 7-3v17l-7 3-6-3-7 3ZM9 2v17M15 5v17',
 extras:'M5 12h.1M12 12h.1M19 12h.1'
});
let extras=false,marked='',avatarStep=0,bigMap=false,followAngle=false,deskSaved='All';
const pic=k=>'<img draggable="false" alt="" src="'+tileImage(items[k]||items['3001'])+'">';
const toolIcon=(op,title,i)=>'<button data-do="'+op+'" title="'+title+'" aria-label="'+title+'">'+icon(i)+'</button>';
const categories={All:'wall',Minifigs:'Jo',Vehicles:'Town car',House:'cottage',Kits:'beacon',Parts:'3001','Spare parts':'@3641',Animals:'Cow',Pinned:'bloom',Fits:'3004'};
const worldLabels={type:'Typewriter',up:'Up Back',yard:'Breakwater',pad:'Build pad'};
Object.assign(categories,{Garden:'3471',Bricks:'3001',Plates:'3020',Tiles:'3070b',Slopes:'3038',Round:'3941',Technic:'@3641'});
function railCaption(){
 if(wide||dock!=='pile')return;
 let name=({Minifigs:'People',Parts:'Bricks',Fits:'Next fit'})[section]||section;
 $('rail').innerHTML=toolIcon('back','Back to piles','prev')+'<strong>'+escapeHTML(name)+'</strong><small>'+active.length+'</small>'+
 (section==='Parts'||section==='Kits'?act(section==='Parts'?'kits':'basic',section==='Parts'?'Kits':'Bricks','','group'):'')+
 (section==='Fits'&&sel.length?act('edit','Edit','','pick'):'')+
 act('showAll','All','switch','density')+toolIcon('back','Close tray','close')
}
let closetCam;
function finishDress(){
 if(closetCam&&extras==='closet'){Object.assign(cam,closetCam.cam);focus=closetCam.focus;syncCam()}
 closetCam=null;extras=false
}
function closeThings(){
 if(extras==='closet')finishDress();
 if(ride){stopRide();return}
 extras=multiple=false;tool='pick';aim=activeSite=null;sel=[];draw=true;dock='home';
 if(wide){actions();if(section==='Fits')filterTo('All')}else actions()
}
function openPile(key){
 if(mapOpen())home();
 if(wide)fold(false);
 dock='pile';sel=[];multiple=starMode=extras=false;tool='pick';aim=activeSite=null;draw=true;
 filterTo(key);actions();say('Drag to place, or tap once.',1900)
}
function fold(value){
 if(ride)stopRide(false);
 if(mapOpen())home();
 const opening=value&&!wide;
 if(!value&&wide&&section!=='Fits')deskSaved=section;
 if(opening&&dock!=='pile'&&section!=='Fits'){section=deskSaved;query='';facet=[];$('search').value=''}
 wide=value;$('bench').classList.toggle('expand',wide);$('filters').hidden=!wide;
 if(wide&&dock==='edit'){dock='home';sel=[];extras=false}if(!wide){starMode=showMix=false;dock='home';sel=[];aim=activeSite=null;tool='pick';multiple=false}
 else if(dock!=='edit')dock='home';
 $('expand').innerHTML=icon('fold')+'Fold';$('expand').setAttribute('aria-expanded',String(wide));
 actions();if(wide)tray();draw=true;
 if(C)resize(true,true)
}
function menuOp(k){
 if(atPress()&&deskOp(k))return true;
 if(extraMenu(k))return true;
 switch(k){
  case 'worlds':if(ride)stopRide(false);if(wide)fold(false);if(dock==='worlds')closeThings();else{closeThings();dock='worlds';actions()}break;
  case 'back':closeThings();break;
  case 'isles':if(!isUp())changeScene('up');closeThings();seeIslands();drawEdges();say('Tap an island to build there.',3200);break;
  case 'people':openPile('Minifigs');break;
  case 'cars':openPile('Vehicles');break;
  case 'bricks':openPile('Parts');break;
  case 'kits':filterTo('Kits');break;
  case 'basic':filterTo('Parts');break;
  case 'showAll':fold(true);break;
  case 'desk':case 'expand':fold(!wide);if(wide)say('Mix categories or pull a piece into the scene.',2400);break;
  case 'edit':activeSite=aim=null;dock='edit';actions();draw=true;break;
  case 'extras':extras=!extras;actions();break;
  case 'wave':{let a=by(sel[0]);if(person(a)){record();a.wave=!a.wave;delete a.task;changed(false);sound('turn')}break}
  case 'dress':{
   const a=by(sel[0]);if(!person(a))break;
   closetCam={cam:{...cam},focus};extras='closet';walk=null;cam.pitch=.24;cam.yaw=wrap(a.a+PI+.36);showSelection();
   actions();say('Tap each part to change it.',2000);break
  }
  case 'done':finishDress();actions();break;
  case 'hat':case 'face':case 'coat':case 'pants':{
   const a=by(sel[0]);if(!person(a))break;
   const list=Object.keys(models).filter(n=>models[n].cat==='person');
   const [start,end]=({hat:[9],face:[8,9],coat:[3,8],pants:[0,3]})[k];
   const signature=n=>models[n].parts.slice(start,end).map(t=>t[0]+'-'+t[1]).join('/');
   const old=a[k]||a.name,code=signature(old);
   const next=list.slice(list.indexOf(old)+1).concat(list).find(n=>signature(n)!==code);
   if(next){record();a[k]=next;if(k==='coat')delete a.tint;changed(false);sound('tick')}
   break
  }
  case 'night':gridDay=!gridDay;document.body.classList.toggle('dusk',!gridDay);if(!atPress())tideFx.resize(W,$('ocean').clientHeight,!gridDay);actions();draw=true;break;
  case 'plan':planView=!planView;if(planView){cam.yaw=0;cam.pitch=1.548;frameRows(isUp()?[]:S.objs,.91,true)}else home();actions();break;
  case 'takeoff':quickFlight();break;
  case 'roam':startRide(by(sel[0]));break;
  case 'map':bigMap=!bigMap;$('pilotMap').classList.toggle('max',bigMap);break;
  case 'auto':if(ride?.air&&!ride.stall){ride.guide=!ride.guide;ride.landing=false;actions();say(ride.guide?'Following the rings. Steer at any time.':'Manual control.')}break;
  case 'load':handleLoad();break;
  case 'glide':landPlane();break;
  case 'follow':if(ride){ride.bearing=hero().a;followAngle=!followAngle;rideCamera(hero(),true);actions();draw=true}break;
  default:return false
 }
 return true
}

// Beacon-style loose tools. Nothing here reserves a strip of the scene.
Object.assign(icons,{
  fix:'M15 3a5 5 0 0 0-6 6L3 15a4 4 0 1 0 6 6l6-7a6 6 0 0 0 6-7l-4 4-4-4 3-4Z',
  tools:'M3 6h4m6 0h8M3 12h10m6 0h2M3 18h2m6 0h10M10 3a3 3 0 1 1 0 6 3 3 0 1 1 0-6M16 9a3 3 0 1 1 0 6 3 3 0 1 1 0-6M8 15a3 3 0 1 1 0 6 3 3 0 1 1 0-6',
  garden:'M12 21V11m0 6Q2 17 3 8q9 0 9 9Zm0-4Q12 3 21 3q0 10-9 10Z',
  work:'M3 6h18v14H3zM8 6V3h8v3M3 11l8 2m2 0 8-2m-10 0h2v4h-2z',
  dock:'M2 13h20l-4 6H6zM6 13V8h10v5m-9 7 3 1 2-1 3 1 3-1M10 8V3h3v5',
  flag:'M5 22V3q4-3 8 0t8 0v10q-4 3-8 0t-8 0',
  light:'M5 21h14M7 21l2-11h6l2 11M6 10h12M8 10V6h8v4M7 6l5-4 5 4M2 6h2m16 0h2',
  stop:'M4 4h16v16H4z', ring:'M3 12a9 9 0 1 1 18 0 9 9 0 1 1-18 0M8 12l3 3 5-6',
  park:'M3 4h18M5 4v16h14V4M9 10h6',quiet:'M5 4H3v3m0 10v3h3m12 0h3v-3m0-10V4h-3M9 12h6',
  spread:'M6 5a2 2 0 1 1-4 0 2 2 0 1 1 4 0M13 3l3 4-5 1zM20 8l2 6-5 1-2-5zM9 13l3 6-7 2-2-6zM19 17a2 2 0 1 1-.01 0'
});
let nameSpots=[],trayScale=1;
let corners={},quiet=false,edgeMove=null,hovered=null,screenRing=null,pointClock=0,checkPin=0,litNames=false;
try{corners=JSON.parse(localStorage.getItem(slot+'-tools')||'{}')||{}}catch{}
const sampleIds=['3001','Jo','Mower','cottage','3020','Floatplane','3471','lookout','Digger','3003','bloom','Town car'];
const paperGroups=[
 ['People','Minifigs','Jo'],['Vehicles','Vehicles','Town car'],['House','House','cottage'],['Kits','Kits','barn'],['Garden','Garden','3471'],['Animals','Animals','Cow'],
 ['Bricks','Bricks','3001'],['Plates','Plates','3020'],['Slopes','Slopes','3038'],['Round','Round','3941'],['Tiles','Tiles','3070b'],['Spares','Spare parts','@3641']
];
const pointCSS=(x,y)=>'left:'+round(x)+'px;top:'+round(y)+'px;';
const disk=k=>'<i class="disk">'+icon(k)+'</i>';
const cap=t=>t?'<span class="cap">'+escapeHTML(t)+'</span>':'';
const summary=a=>person(a)?job(a)+' · '+status(a):damage(a)?damage(a)+'% damage':vehicle(a)&&a.rider?a.rider.name+' aboard':'';
function styleTool(key,x,y,sz=35){
 let pos=corners[key];if(pos){x=pos[0]*W;y=pos[1]*V}
 return pointCSS(clamp(x,sz,W-sz),clamp(y,25,V-38))
}
function freeToken(key,x,y,name,art,cls='',label=name,sz=33){
 return '<button class="float '+cls+'" aria-label="'+escapeHTML(label)+'" data-do="'+key+'" data-float="'+key+'" style="'+styleTool(key,x,y,sz)+'">'+art+cap(name)+'</button>'
}
const badge=(k,n,x,y,i,cls='')=>freeToken(k,x,y,n,disk(i||k),cls);
const card=(key,count,tilt)=>'<i class="stack" style="--angle:'+tilt+'deg">'+pic(key)+(count?'<b>'+count+'</b>':'')+'</i>';
function drawEdges(){
 document.body.classList.toggle('writing',atKeys());
 document.body.classList.toggle('typewriter',atPress());document.body.classList.toggle('reading',atPress()&&ps.view==='read');
 if(atPress()&&!ride&&!wide&&!quiet&&dock==='home')return drawDeskEdges();
 const mini=W<630,low=V<520,sw=Math.min(W,V),gap=clamp(W*.041,34,70);
 let c='',name=isUp()&&islandView>0?islandNames[islandView]:worldLabels[S.mode],center=W*.5;
 let port=V-Math.max(45,Math.min(62,V*.062));
 if(ride){driveEdges();return}
 if(!quiet&&!wide){
   const w=mini?(name.length>10?80:65):name.length>10?118:100;
   c+=freeToken('worlds',w,mini?32:39,'',(atPress()?writerPic():pic('beacon'))+'<em><small>LEGOMORPH · 03</small>'+name+'</em>','brand','Worlds',w-9);
   if(old.length&&dock!=='worlds')c+=badge('undo','Undo',W-gap,32,'undo','trace');
   if(next.length&&dock!=='worlds')c+=badge('redo','Redo',W-gap-58,32,'redo','trace');
   if(quiet===false&&dock!=='worlds'){
     if((dock!=='edit'||W>630)&&!(dock==='pile'&&W<830))c+=badge('tools','Tools',W-gap,port,'tools','tiny'+(dock==='tools'?' lit':''));
     if(!(dock==='pile'&&W<830))c+=badge('fit','Fit',gap,port,'fit','tiny');
   }
 }
 if(!atPress()&&!quiet&&!wide&&!['worlds','tools'].includes(dock)){
   // Side cards split around the short ends of the island on a phone.
   let n=mini?4:low?3:Math.min(6,Math.floor((V-129)/70));
   if(n<3)n=3;
   const dy=(V-(low?125:177))/(n+1);
   let groups=mini?[0,1,2,3,6,7,4,11]:low?[0,1,2,6,7,4]:[...Array(n).keys(),...Array(n).keys()].map((v,i)=>v+(i>=n?6:0));
   for(let i=0;i<n*2;i++){
     const [label,key,k]=paperGroups[groups[i]],t=i%n;
     let x=i<n?gap:W-gap,y=(low?52:77)+dy*(t+1);
     if(mini&&V>570){
       const space=(V-150)*.5;
       y=t<2?98+t*clamp(space*.3,58,87):V-(t===2?208:139);
     }
     if(dock==='pile'&&y>V-166&&W<830||dock==='edit'&&(mini||low))continue;
     let qty=all.filter(a=>isCat(a,key)).length;
     c+=freeToken('pile-'+groups[i],x,y,label,card(k,qty,[6,-5,3,-6,4,-3][i%6]),'bundle'+(dock==='pile'&&section===key?' lit':''))
   }
   if(dock==='home'){
     let star=W<630?V-57:port;
     c+=badge('desk','Spread',center,star,'spread','tiny');
     if(!mini&&!low){
        c+=freeToken('takeoff',clamp(.24*W,name.length>10?264:205,310),51,'Fly',pic('Floatplane'),'sample','Fly');
        if(!S.objs.some(a=>a.name==='Floatplane'))c=c.slice(0,c.lastIndexOf('<button'));
        if(S.objs.some(person))c+=badge('crew',litNames?'Names off':'Crew',W-clamp(.20*W,165,258),46,'work','tiny'+(litNames?' lit':''))
     }
   }
 }
 if(wide){
   c=badge('expand','Fold',gap,36,'fold','tiny');
   if(old.length)c+=badge('undo','Undo',W-gap,36,'undo','trace')
 }
 if(!wide&&dock==='worlds'){
   const list=[['type','Typewriter'],['up','Up Back'],['beacon','Beacon Island'],['isles','Islands'],['yard','Breakwater'],['pad','Build pad']];
   for(let i=0;i<list.length;i++){
     let [key,label]=list[i],dx=(i-2.5)*Math.min(W*.159,215),py=V-clamp(V*.101,59,91);
     c+=freeToken(key,center+dx,py,label,'<img draggable="false" alt="" src="data:image/webp;base64,'+CARDS[key]+'">','world'+(key===S.mode&&islandView===-1||key==='beacon'&&islandView===2?' lit':''),label);
   }
   c+=badge('back','Close',W-gap,52,'close','tiny')
 }
 if(dock==='tools'){
   const ls=[['night',gridDay?'Night':'Day',gridDay?'moon':'sun'],['plan',planView?'Orbit':'Plan','compass'],['audio',K.soundSwitch()?'Sound':'Muted',K.soundSwitch()?'audio':'silent'],['crew',litNames?'No names':'Crew','work'],['alive',alive?'Pause life':'Wake up',alive?'brake':'play'],['tidy','Tidy','spread'],['reset','Reset','reset'],['quiet','Hide','quiet']];
   if(atPress()){
     ls[2]=['spells',manuscript.spells?'Words on':'Words off','magic'];
     ls[1]=['playDesk','Yard','fit'];ls[6]=['coatCase','Paint','paint']
   }
   for(let i=0;i<ls.length;i++){let [key,t,v]=ls[i],right=i>3; c+=badge(key,t,right?W-gap:gap,69+((i%4)+.5)*(V-163)/4,v,'tiny')}
   c+=badge('desk','Spread',center,port,'spread','tiny');if(atPress())c+=badge('reset','Reset yard',center+90,port,'reset','tiny')
 }
 if(quiet)c+=freeToken('quiet',W-30,V-40,'',disk('quiet'),'trace','Show tools');
 $('menu').innerHTML=c;
 looseTools()
}
function looseTools(){
 if(atPress()&&!quiet&&!wide&&!ride&&dock==='home'){
   $('loose').innerHTML=postOpen||!['desk','play'].includes(ps.view)?'':sideToys()+parkedDesk();return
 }
 let s='';
 if(!atPress()&&!wide&&!quiet&&dock==='home'){
   const n=W<630?2:W<960?3:W<1450?4:5,half=Math.min(.5*W-66,660);
   for(let j=0;j<n*2;j++){
     const small=W<630,key=small?['Jo','Floatplane','3001','3471'][j]:sampleIds[j],t=(j%n+.66)/(n+.42);
     let x=W*.5+(j<n?-1:1)*(21+t*(half-19)),y=V-(small?55:clamp(V*.064,39,63))+(j%3-1)*4;
     const it=items[key];
     s+='<button data-piece="'+key+'" class="float sample" aria-label="Drag '+escapeHTML(it.label)+'" style="'+pointCSS(x,y)+'--tilt:'+((j*13)%19-10)+'deg">'+pic(key)+'</button>'
   }
 }
 if(!atPress()&&!quiet&&!wide&&!['worlds','tools'].includes(dock)){
   for(let u of S.rim||[]){
    let it=rimItem(u);
    s+='<button data-park="'+u.id+'" class="float sample" aria-label="'+escapeHTML(u.label)+' off the island" style="'+pointCSS(clamp(u.x*W,30,W-30),clamp(u.y*V,34,V-36))+'"><img draggable="false" alt="" src="'+tileImage(it)+'">'+(u.parts.length>1?'<b>'+u.parts.length+'</b>':'')+'</button>'
   }
 }
 $('loose').innerHTML=s
}
function driveEdges(){
 const a=hero();if(!a)return;
 const tiny=W<650,y=V-(tiny?65:78),l=tiny?39:60,r=W-l,f=person(a);
 let c=badge('stop',f?'Done':ride.air?'Exit':'Park',r,y,'stop','drivePin');
 if(f)c+=ride.watch?badge('takecontrol','Walk',l,y,'walk','drivePin'):badge('load','Ride',l,y,'drive','drivePin');
 if(ride.air){
  if(isUp())c+=badge('auto',ride.guide?'Manual':'Guide',l,y,'compass','drivePin'+(ride.guide?' lit':''));
  c+=badge('glide',ride.landing?'Fly':'Land',r,y-84,ride.landing?'air':'down','drivePin');
 }
 if(canLoad(a))c+=badge('load',ride.load?'Drop':'Load',l,y,'grab','drivePin');
 if(!f)c+=freeToken('follow',l,47,'','<svg viewBox="0 0 44 44" style="transform:rotate(-90deg);stroke-width:2.5"><circle cx="22" cy="22" r="19" stroke="#ffffff85"/><circle id="condition" cx="22" cy="22" r="19" stroke="#a1ffcb" stroke-dasharray="120 120"/></svg><strong id="speed"></strong>','instrument','Change camera');
 $('menu').innerHTML=c;$('loose').innerHTML='';readouts()
}
function readouts(){
 if(!ride)return;
 const a=hero(),b=$('speed'),s=round(abs(ride.sp));
 if(b){
   b.textContent=ride.air?'↑'+round(a.alt||0):s;
   $('condition').setAttribute('stroke-dasharray',1.2*(100-damage(a))+' 120');
   $('condition').setAttribute('stroke',a.wear>55?'#f26d43':a.wear>15?'#ffd35e':'#c4ffd7')
 }
 if(!person(a))motorStep(s)
}
function actions(){
 const first=by(sel[0]),edit=!!first&&dock==='edit'&&!ride;
 if(!first&&dock==='edit'&&!multiple)dock='home';
 const sampling=!wide&&dock==='pile'&&!ride;
 for(let [k,on] of Object.entries({driving:!!ride,expanded:wide,sampling,editing:edit}))document.body.classList.toggle(k,on);
 $('pilotMap').hidden=!ride||!isUp()||!ride.air;
 $('bench').hidden=!(wide||sampling)||!!ride;
 // The miniature shelf always gets its own water. Keep the scene's camera
 // intact and invert this display transform for every pointer gesture.
 const reserve=sampling?Math.min(.33*V,$('bench').offsetHeight+19):0;
 trayScale=sampling?Math.max(.67,1-reserve/V):1;
 for(const el of [stage,$('mist')])el.style.transform=trayScale===1?'':'scale('+trayScale+')';
 $('actions').hidden=!edit;screenRing=null;
 $('bubble').hidden=true;hovered=null;
 if(edit){
   if(['move','board','walk'].includes(tool)){
    $('actions').innerHTML='<button aria-label="Cancel" class="float orb" style="'+pointCSS(W*.5,V-51)+'" data-do="'+tool+'">'+disk('close')+cap('Cancel')+'</button>';
   }else makeRing()
 }
 if(sampling)railCaption();
 drawEdges();
 if(edit&&C)followRing()
}
function makeRing(){
 const list=selected(),a=list[0],one=list.length===1,group=a.g&&list.every(b=>b.g===a.g),primary=one&&vehicle(a),human=one&&person(a);
 let title=one&&a.noteIx!=null?'Letter '+(a.noteIx+1):one?label(a):group&&items[a.kit]?.cat==='Kits'?items[a.kit].label:list.length+' pieces';
 let buttons=[];
 const add=(key,t,sym=key,cls='')=>buttons.push([key,t,sym,cls]);
 if(extras==='jobs'){
    const symbols=['fix','garden','grab','flag','light','compass'];
    jobs.forEach((j,i)=>add('job-'+i,j,symbols[i],job(a)===j?'lit':''));
    add('pause',a.paused?'Resume':'Rest',a.paused?'play':'brake');add('extras','Back','prev')
 }else if(extras==='closet'){
    add('hat','Hat');add('face','Face');add('coat','Shirt','dress');add('pants','Legs');add('paint','Paint');add('done','Done','done','main')
 }else if(extras){
    add('extras','Back','prev','main');add('paint','Paint');
    if(human){add('watch','Follow','find');add('dress','Dress');add('wave',a.wave?'Lower':'Wave','wave')}
    if(a.rider)add('exit','Out','walk');
    add('multi','Select','multi');add('keep','Keep','pin');
    if(!list.some(person))add('smash','Break','smash','warn');
    add('remove','Delete','remove','warn')
 }else if(multiple){
   add('multi','Done','done','main');if(!one)add('join',group?'Split':'Group',group?'split':'group');add('copy','Copy');add('keep','Keep','pin');add('rotate','Turn','rotate')
 }else{
    if(primary)add(damage(a)>=100?'fix':'drive',damage(a)>=100?'Fix':cat(a)==='air'?'Fly':cat(a)==='sea'?'Row':'Drive',damage(a)>=100?'fix':cat(a)==='air'?'air':'drive','main');
    else if(human)add('roam','Walk','walk','main');
    else if(one&&a.noteIx!=null)add('openPost','Read','letter','main');else if(a.n)add('suggest','Fits','fits','main');
    add('rotate','Turn','rotate');add('copy','Copy');add('extras','More','extras');
    add('move',tool==='move'?'Cancel':'Move','move',tool==='move'?'lit':'');
    if(human){add('jobs','Job','work');add('board',tool==='board'?'Cancel':'Ride','drive',tool==='board'?'lit':'')}
    else if(!one)add('join',group?'Split':'Group',group?'split':'group');
    else if(a.rider)add('exit','Out','walk');
    else if(!primary)add('paint','Paint');
    if(damage(a)&&damage(a)<100)add('fix','Fix','fix','lit')
 }
 if(buttons.length<8)add('back','Close','close');
 const sub=one?summary(a):'';
 const head='<button class="caption" data-do="focus" aria-label="'+escapeHTML(title)+'" title="Zoom to '+escapeHTML(title)+'">'+pic(items[a.kit]?.cat==='Kits'&&group?a.kit:a.name||a.n)+'<span>'+escapeHTML(title)+(sub?'<small>'+escapeHTML(sub)+'</small>':'')+'</span>'+icon('find')+'</button>';
 $('actions').innerHTML=head+buttons.map(([k,t,symbol,cls])=>'<button class="float orb '+cls+'" aria-label="'+t+'" data-do="'+k+'">'+disk(symbol)+cap(t)+'</button>').join('');
 screenRing={a,list,n:buttons.length}
}
function followRing(){
 if(!screenRing||ride||!C)return;
 const {a,n,list}=screenRing,b=bounds(list),p=C.project(b.x,(b.h+b.y)*.2,b.z);
 if(screenRing.p&&Math.hypot(p.x-screenRing.p.x,p.y-screenRing.p.y)<.4&&screenRing.scale===cam.s&&screenRing.w===W&&screenRing.h===V)return;
 let r=clamp((Math.max(b.w,b.d,(b.h-b.y)*.4)*cam.s)*.51+35,n>=7?100:86,Math.min(161,W*.36,V*.305));
 if(V<490)r=Math.min(r,n>=7?88:78);
 let x=clamp(p.x,r+35,W-r-35),y=clamp(p.y,r+88,V-r-53);
 if(V<330)y=V*.52;
 const nodes=$('actions').children;
 if(!nodes.length)return;
 const h=Math.min(y-r-53,Math.max(22,y-r-56));
 nodes[0].style.cssText=pointCSS(clamp(x,114,W-114),Math.max(20,h));
 for(let j=0;j<n;j++){
   let t=j/n*2*PI-PI*.5;
   nodes[1+j].style.cssText=pointCSS(x+cos(t)*r,y+sin(t)*r)
 }
 Object.assign(screenRing,{x,y,p,r,scale:cam.s,w:W,h:V});
 for(let el of $('menu').children){
    const dx=el.offsetLeft-x,dy=el.offsetTop-y;
    const clear=Math.hypot(dx,dy)>r+49&&!(Math.abs(dx)<el.offsetWidth/2+100&&Math.abs(el.offsetTop-Math.max(20,h))<48);
    el.style.visibility=clear?'':'hidden'
 }
}
function drawControls(t){
 if(!ride&&screenRing&&!drag?.active){
   followRing();const {x,y,p,r}=screenRing;
   pen.save();pen.globalAlpha=.71;
   ellipse({x,y},r,r,'#fffde2aa',null,1.1);
   if(Math.hypot(p.x-x,p.y-y)>r*.87){pen.setLineDash([3,6]);line([p,{x,y}],'#fff3bb');pen.setLineDash([])}
   for(let i=0;i<48;i++){
     const k=PI*i/24;line([r-3,r+(i%4===0?5:1)].map(m=>({x:x+cos(k)*m,y:y+sin(k)*m})),'#fffada9c',.9)
   }
   pen.restore()
 }
 if(ride&&ride.air&&isUp()&&!ride.landing){
   let text=ride.sweep+(ride.sweep===1?' ring':' rings');
   pen.save();pen.fillStyle='#fff8d8';pen.textAlign='center';pen.font='bold 12px Body';pen.shadowColor='#142f35';pen.shadowBlur=3;pen.fillText(text,W-$('pilotMap').offsetWidth/2-15,$('pilotMap').offsetHeight+32);pen.restore()
 }
 nameSpots=[];
 if(ride?.watch){
   const worker=hero(),p=point(worker,worker.y*.4+measure(worker)[1]+1),y=clamp(p.y-27,76,V-156),x=clamp(p.x,95,W-95);
   pen.save();pen.textAlign='center';pen.shadowColor='#022837';pen.shadowBlur=4;
   pen.font='italic bold 20px Georgia,serif';pen.fillStyle='#fffbee';pen.fillText(worker.name+' · '+job(worker),x,y-7);
   pen.font='bold 13px Body,sans-serif';pen.fillText(status(worker),x,y+12,W-30);pen.restore()
 }
 if(litNames&&(!atPress()||!['read','parts','keys'].includes(ps.view))&&!ride&&!drag&&!wide&&!quiet&&!mapOpen()&&dock==='home'){
   pen.save();pen.textAlign='center';pen.font='bold 12px Body';pen.fillStyle='#fff8de';pen.shadowColor='#062634';pen.shadowBlur=5;
   const placed=[];
   for(let b of S.objs)if(person(b)&&!sel.includes(b.id)){
      let p=point(b,measure(b)[1]+b.y*.4+.7);
      let x=clamp(p.x,61,W-61),y=p.y-10;
      if(Math.abs(p.x-x)>60||y<12||y>V-15)continue;
      for(let k of placed)if(abs(k.x-x)<112&&abs(k.y-y)<25)y=k.y-27;
      if(y<11)continue;
      const name=b.name+' · '+job(b),half=pen.measureText(name).width*.5+6;
      nameSpots.push({x,y:y-4,half,id:b.id});placed.push({x,y});
      pen.fillStyle='#003746cf';pen.beginPath();pen.roundRect(x-half,y-15,2*half,20,8);pen.fill();
      pen.fillStyle='#fff8de';pen.fillText(name,x,y);
   }pen.restore()
 }
 mailOverlay(t);if(!atPress()||!['read','parts','keys'].includes(ps.view))jobOverlay(t);if(atPress()&&!ride)pressOverlay(t)
}
function rememberCorners(){
 try{localStorage.setItem(slot+'-tools',JSON.stringify(corners))}catch{}
}
let suppress=0;
$('menu').addEventListener('pointerdown',e=>{
 const b=e.target.closest('[data-float]');if(!b||e.button||ride||wide)return;
 b.setPointerCapture(e.pointerId);
 edgeMove={b,id:e.pointerId,k:b.dataset.float,p:pos(e),x:b.offsetLeft,y:b.offsetTop}
});
$('menu').addEventListener('pointermove',e=>{
 const a=edgeMove;if(!a||e.pointerId!==a.id)return;
 const p=pos(e);if(!a.active&&cursorDist(p,a.p)<7)return;
 a.active=true;a.b.classList.add('grab');
 const w=Math.max(a.b.offsetWidth*.5,31),x=clamp(a.x+(p.x-a.p.x)*trayScale,w,W-w),y=clamp(a.y+(p.y-a.p.y)*trayScale,31,V-40);
 a.b.style.left=x+'px';a.b.style.top=y+'px';corners[a.k]=[x/W,y/V]
});
function releaseEdge(e){
 if(edgeMove?.id!==e.pointerId)return;
 if(edgeMove.active){edgeMove.b.classList.remove('grab');rememberCorners();suppress=now()+125;sound('tick')}
 edgeMove=null
}
$('menu').addEventListener('pointerup',releaseEdge);
$('menu').addEventListener('pointercancel',releaseEdge);
const rimItem=u=>({key:'parked'+u.id,icon:true,label:u.label,parts:u.parts});
function park(d,p){
 if(d.rim){record();d.rim.x=p.x/W;d.rim.y=p.y/V}
 else{
   const list=d.list;if(!list?.length)return;
   const title=d.item?.label||(list.length===1?label(list[0]):items[list[0].kit]?.label||'Assembly');
   record();const parts=turnSet(list,0);(S.rim??=[]).push({id:serial(),label:title,parts,x:p.x/W,y:p.y/V});
   if(d.kind==='model'){S.objs=others(list);settle()}
 }
 sel=[];dock='home';activeSite=null;aim=null;changed();sound('tick');say(atPress()?'Parked. Drag it back anytime.':'Parked on the water. Drag it back anytime.',1700)
}
function unpark(u){
 if(!u)return;
 if(atPress())say('Back on the desk.',900);
 S.rim=S.rim.filter(b=>b!==u);persist();looseTools()
}
$('loose').addEventListener('pointerdown',e=>{
 const el=e.target.closest('.sample');if(!el||drag||ride||e.button)return;
 K.unlock();const rim=(S.rim||[]).find(u=>u.id===+el.dataset.park),item=rim?rimItem(rim):items[el.dataset.piece];if(!item)return;
 const p=pos(e);el.setPointerCapture(e.pointerId);
 drag={id:e.pointerId,kind:'stock',item,p0:p,p,rest:S.objs,list:copy(item.parts),touch:e.pointerType==='touch',time:now(),tile:el,looseTile:true,rim};
 $('bubble').hidden=true
});
$('loose').addEventListener('click',e=>{
 if(!e.detail&&e.target.closest('[data-pocket]')){pocketHit(e.target.closest('button'));return}
 if(!e.detail&&e.target.closest('[data-piece]'))addEntry(items[e.target.closest('button').dataset.piece])
});
function palm(){
 let d=drag,enabled=d?.active&&d.list?.length&&!d.scrub&&!['orbit','pan'].includes(d.kind);
 if(!enabled){$('palm').hidden=true;$('actions').classList.remove('muted');$('menu').classList.remove('muted');return}
 $('actions').classList.add('muted');$('menu').classList.add('muted');$('bubble').hidden=true;
 if(d.plan||d.board||d.punch||atPress()&&railSide(d.p)){$('palm').hidden=true;return}
 if(d!==palm.last){
   palm.last=d;$('palm').innerHTML=d.item?'<img alt="" src="'+tileImage(d.item)+'">':pic(d.a.kit&&items[d.a.kit]?d.a.kit:d.a.n||d.a.name)
 }
 $('palm').hidden=false;$('palm').style.cssText=pointCSS((d.p.x-W/2)*trayScale+W/2,d.p.y*trayScale)
}
function inspectAt(p){
 if(!C||ride||drag||!hovered||!by(hovered.id)){hovered=null;return}
 const a=hovered,b=$('bubble'),name=a.noteIx!=null?'Letter '+(a.noteIx+1):label(a),info=a.noteIx!=null?'Tap to read · Hold to edit':summary(a);
 b.innerHTML=pic(a.name||a.n)+'<div><b>'+escapeHTML(name)+'</b><small>'+escapeHTML(info||modelDims([a]))+'</small></div>';
 b.style.cssText=pointCSS(clamp((p.x-W/2)*trayScale+W/2,103,W-103),p.y*trayScale<93?p.y*trayScale+105:p.y*trayScale-16);
 b.hidden=false
}
let holdTag=0;
stage.addEventListener('pointermove',e=>{
 if(atKeys()){const p=pos(e);stage.style.cursor=focusDrag?.roller||rollerGrip&&!screening&&abs(rollerGrip.y-p.y)<rollerGrip.range&&abs(p.x-W/2)<rollerGrip.w*.393?'ns-resize':'pointer';return}if(drag||ride||e.pointerType==='touch'||dock==='edit'||mapOpen()||!C||e.target.closest('#pilotMap'))return;
 const t=now();if(t<checkPin)return;checkPin=t+72;
 const p=pos(e),a=hit(p);
 if(a===hovered)return;clearTimeout(holdTag);hovered=a;$('bubble').hidden=true;
 stage.style.cursor=a?'pointer':'grab';
 if(a?.press&&atPress())pressHint(a,p);
 if(a&&!a.press&&(a.name||a.kit!=='shore'))holdTag=setTimeout(()=>{if(hovered===a)inspectAt(p)},310)
});
for(const k of ['pointerleave','pointerdown'])stage.addEventListener(k,()=>{hovered=null;clearTimeout(holdTag);$('bubble').hidden=true});
function openBeacon(){
 if(!isUp())changeScene('up');closeThings();seeIslands(2);drawEdges()
}
function extraMenu(k){
 if(k==='openPost'){returnToPage(by(sel[0]));return true}
 if(k.startsWith('job-')){let a=by(sel[0]);if(person(a))focusJob(a,jobs[+k.slice(4)]);return true}
 if(k.startsWith('pile-')){
   const name=paperGroups[+k.slice(5)][1];
   if(dock==='pile'&&section===name)closeThings();else openPile(name);return true
 }
 switch(k){
   case 'tools':if(dock==='tools')closeThings();else{closeThings();dock='tools';actions()}break;
   case 'crew':litNames=!litNames;closeThings();draw=true;if(litNames)say('Tap a name to follow someone.',2300);break;
   case 'watch':watchWorker(by(sel[0]));break;
   case 'takecontrol':takeControl();break;
   case 'alive':alive=!alive;closeThings();say(alive?'The crew is working.':'The crew is resting.');break;
   case 'tidy':corners={};rememberCorners();closeThings();break;
   case 'quiet':quiet=!quiet;closeThings();break;
   case 'beacon':openBeacon();break;
   case 'jobs':extras='jobs';actions();break;
   case 'pause':{let a=by(sel[0]);if(person(a)){record();a.paused=!a.paused;delete a.step;delete a.task;changed();closeThings()}break}
   case 'fix':{let a=by(sel[0]);if(a)fixVehicle(a,true);break}
   default:return false
 }
 return true
}
function jobWatch(){
 if(!screenRing||ride||!person(screenRing.a))return;
 let el=$('actions').querySelector('.caption small');
 if(el&&el.textContent!==summary(screenRing.a))el.textContent=summary(screenRing.a)
}


Object.assign(icons,{
 sheet:'M5 2h10l4 4v16H5zM14 2v6h5M8 11h8m-8 4h8m-8 4h4',
 keys:'M2 5h20v14H2zM5 9h.1m3.4 0h.1m3.4 0h.1m3.4 0h.1m3.4 0h.1M6.5 12h.1m3.5 0h.1m3.5 0h.1m3.5 0h.1M8 15h8',
 ribbon:'M10 8a4 4 0 1 1-8 0 4 4 0 0 1 8 0M22 8a4 4 0 1 1-8 0 4 4 0 0 1 8 0M2 8l4 10h12l4-10M6 8h.1M18 8h.1M5 15h14',
 unit:'M12 2 2 7l10 5 10-5zM2 12l10 5 10-5M2 17l10 5 10-5',
 magic:'M9 4 7 10 1 12l6 2 2 6 2-6 6-2-6-2zM19 2v6m-3-3h6m-3 11v6m-3-3h6',
 create:'M5 2h10l4 4v16H5zM14 2v5h5M8 14h8m-4-4v8',
 downsheet:'M12 2v13M7 10l5 5 5-5M3 16v5h18v-5',
 letter:'M2 5h20v14H2zM2 5l10 8 10-8M2 19l7-8m13 8-7-8',
 png:'M3 4h18v16H3zM3 17l5-5 4 4 3-3 6 6M17 9a2 2 0 1 0-4 0 2 2 0 1 0 4 0',
 drawn:'M2 20h20M6 17l-2-5V6h16v6l-2 5zM7 9h.1m4 0h.1m4 0h.1M8 13h8M8 6V2h8v4'
});
const writerPic=()=>'<img alt="" draggable="false" src="data:image/webp;base64,'+CARDS.type+'">';

Object.assign(icons,{
 film:'M3 5h13v14H3zM16 10l6-4v12l-6-4M7 5v14m5 0V5',
 linkPost:'M8 14l8-8m-3 12-2 2a5 5 0 0 1-7-7l4-4m8 6 4-4a5 5 0 0 0-7-7l-2 2',
 sharePost:'M12 15V3m-5 5 5-5 5 5M6 11H3v10h18V11h-3',
 planePost:'M2 9 22 2l-7 20-4-9ZM11 13 22 2',
 cancelPost:'m5 5 14 14M5 19 19 5',
 deskPost:'M2 11h20v9H2zM6 11V4h12v7M9 8h6M5 14h.5m3 0h.5m3 0h.5m3 0h.5m3 0h.5M8 17h8',
 mobileKeys:'M6 2h12v20H6ZM10 18h4',
 skipPost:'M4 4l12 8L4 20zM19 4v16',
 rewindPost:'M5 3v6h6M5 9a8 8 0 1 1 0 7',
 postCase:'M3 5h18v14H3zM6 8h4v3H6zM13 9h5M6 15h12',
 bookPost:'M4 3h16v18H4zM7 8h10M7 12h10M7 16h6'
});
function drawDeskEdges(){
 const read=ps.view==='read',parts=ps.view==='parts',keys=ps.view==='keys',small=W<660,short=V<510,thin=W<565&&V<590;
 const l=short?30:clamp(W*.039,32,65),r=W-l,t=short?27:small?32:42,mid=W*.5,base=V-(short?39:small?51:53);
 let c='',hint='',sideMsg=false;
 document.body.classList.toggle('reading',read);
 document.body.classList.toggle('writing',keys);
 const title=read?'Letter '+(manuscript.index+1)+' / '+manuscript.pages.length:parts?'Assembly':'Typewriter';
 const button=(k,n,x,y,s,extra='')=>{c+=badge(k,n,x,y,s,'tiny deskbutton '+extra)};
 const red=!!manuscript.ink;
 const undo=()=>{if(notesPast.length)button('undoLetter','Undo',r,t,'undo','trace');if(notesNext.length)button('redoLetter','Redo',r-56,t,'redo','trace')};
 const ink=()=>['ink',red?'Red':'Black','ribbon',red?'ruby':'carbon'];
 const soundButton=()=>['audio',K.soundSwitch()?'Sound':'Muted',K.soundSwitch()?'audio':'silent','trace'];
 const send=['send','Send','letter','posthot'];
 const edges=(left,right)=>{
   for(const [n,items] of [left,right].entries()){
     let gap=(V-t-(V-base))/(items.length-1||1);
     for(const [i,[key,name,art,cls]] of items.entries()){
        if(!key)continue;
        let x=n?r:l,y=items.length===1?base:t+i*gap;
        if(small){x=W*(i+.5)/items.length;y=n?base:t}
        button(key,name,x,y,art,cls)
     }
   }
 };
 if(screening){
    const a=screening;
    let stop=['stopReel',a.movie?'Cancel':a.incoming?'Desk':'Done',a.movie?'cancelPost':a.incoming?'deskPost':'done','main'];
    if(a.finished){
       const again=['again','Again','rewindPost'];
       if(a.ready)edges([stop,again],[['saveFilm','Save','downsheet'],...(navigator.canShare?[['deliver','Share','sharePost','posthot']]:[])]);
       else if(a.movie)edges([stop],[]);
       else edges([stop,again],[a.incoming?['reply','Reply','letter','posthot']:['video','Video','film','posthot'],['readReplay',a.full?'Keys':'Read',a.full?'keys':'bookPost']])
    }else{
       edges([stop,...(a.incoming&&!a.unlocked?[['listenPost','Sound','audio']]:[])],a.movie?[]:[['skipFilm','Skip','skipPost','trace']])
    }
    if(!a.finished)c+='<div class="reelProgress"><span>'+(a.movie?'Recording':'Beacon Post')+'</span><i><b id="projected"></b></i></div>';
 }else if(postOpen){
    let share=navigator.share?['sendLink','Share','sharePost','posthot']:['mailLink','Email','planePost','posthot'];
    edges([['closePost','Back','cancelPost','trace'],['replay','Replay','play'],['video','Video','film'],['savePng','PNG','png']],
          [share,['copyLink','Copy link','linkPost','main'],['saveText','Text','downsheet'],['postLetter','To Beacon','letter']]);
    if(!keys&&!short){hint='Anyone with the link can read your letter.';sideMsg=true}
 }else if(keys){
    edges([['toDesk','Desk','deskPost'],['readLetter','Paper','sheet'],['newPage','New','create'],soundButton()],
          [ink(),notesPast.length?['undoLetter','Undo','undo','trace']:['heading',sheet().headed?'Plain':'Heading','letter','trace'],notesNext.length?['redoLetter','Redo','redo','trace']:['phoneInput',small?'Phone':'Type','mobileKeys','trace'],send]);
 }else{
   if(!wide)c+=freeToken(read||parts?'toDesk':'worlds',small||short?75:105,t,'',writerPic()+'<em><small>LEGOMORPH · 03</small>'+title+'</em>','brand writebrand',read||parts?'Back to typewriter':'Worlds',small?71:97);
   if(read){
      const opts=[
        ['newPage','New','create'],ink(),['typeKeys','Write','keys','main'],['heading',sheet().headed?'Plain':'Letterhead','letter'],
        ['copyLetter','Copy','copy'],['savePng','PNG','png'],['saveText','Text','downsheet'],send,['toDesk','Desk','done']
      ];
      undo();
      for(let i=0;i<opts.length;i++){
         const [k,n,s,e]=opts[i];
         let x=i<4?l:r,y=62+(V-143)*(i<4?(i+.5)/4:(i-3.5)/5);
         if(small){x=W*(i<4?(i+.5)/4:(i-3.5)/5);y=i<4?(short?77:91):base}
         button(k,n,x,y,s,e)
      }
      if(manuscript.index>0)button('earlier','Previous',small?mid-44:l,small?V-118:base,'left','trace');
      if(manuscript.index<manuscript.pages.length-1)button('later','Next',small?mid+44:r,small?V-118:base,'right','trace')
   }else if(parts){
      button('assemble','Assemble',r,t,'done','main');
      button('disperse','Separate',l,base,'unit');
      button('coatCase','Paint',r,base,'paint');
      hint=(8-ps.detach.size)+' of 8 fitted · Tap or drag a part home'
   }else{
      const b=(a,x,y)=>button(a[0],a[1],x,y,a[2],a[3]);
      const gap=short?49:small?59:74;
      let shift=0;
      if(latest==='world'&&(old.length||next.length)){
        if(old.length){button('undo','Undo',r,t,'undo','trace');shift++}
        if(next.length){button('redo','Redo',r-gap*shift,t,'redo','trace');shift++}
      }else{undo();shift=notesNext.length?2:notesPast.length?1:0}
      if(W>385||shift<2)b(soundButton(),r-shift*gap,t);
      if(pocketTab){
         const which=pocketTab==='left';
         button('closePockets','Close',which?l:r,base,'cancelPost','trace');
         button(which?'pile-0':'desk',which?'All people':'Spread',which?r:l,base,'spread','main');
         hint=which?'Pull a person onto a key':'Pull a piece onto the wood'
      }else{
         if(small){
           const belt=short?V-92:V-(thin?110:128);
           b(['parts','Parts','unit'],l,belt);b(['desk','Spread','spread'],r,belt);
           b(['tools','Tools','tools','trace'],l,base);b(['fit','Fit','fit','trace'],r,base);
           b(['typeKeys','Write','keys','focal'],mid,base-3);
           b(['readLetter','Paper','sheet'],W*.285,base);b(send,W*.715,base);
           if(!thin)hint=ps.view==='play'?'Drag toys to the edges to park':'Drop Jo or Alba on a key';
         }else{
           b(['parts','Parts','unit'],l,base);b(['desk','Spread','spread'],r,base);
           b(['tools','Tools','tools','trace'],l+gap,base);
           b(['fit','Fit','fit','trace'],r-gap,base);
           b(['typeKeys','Write','keys','focal'],mid,base-(short?1:5));
           b(['readLetter','Paper','sheet'],mid-gap*1.31,base);b(send,mid+gap*1.31,base);
           if(!short)hint=ps.view==='play'?'Pull a toy to either edge to park it':manuscript.spells&&ps.burst?'Type “'+['tree','car','flower','tractor','lighthouse','Jo','plane'][ps.burst%7]+'” and press Return':'Drag Jo or Alba onto a key';
         }
      }
   }
 }
 if(hint)c+='<span class="typehint '+(sideMsg?'switch':(!parts&&!pocketTab?'invitation':''))+'">'+escapeHTML(hint)+'</span>';
 $('menu').innerHTML=c;
 if(read||parts||keys||postOpen)$('loose').innerHTML='';else looseTools()
}


function deskOp(k){
 if(k==='closePockets'){pocketTab='';drawEdges();return true}
 if(k==='readReplay'&&screening){screening.full=!screening.full;focusScroll=screening.full?0:-1;draw=true;drawEdges();return true}
 if(postalAction(k))return true;
 if(screening)return true;
 if(!k.startsWith('pile-')&&k!=='desk')pocketTab='';
 if(ride)return false;
 if((k.startsWith('pile-')||['desk','showAll','tools','worlds'].includes(k))&&['parts','read','keys'].includes(ps.view))showPress('desk');
 if((k.startsWith('pile-')||['desk','showAll'].includes(k))&&ps.view!=='play'&&dock!=='pile'){ps.view='play';pressHome()}
 switch(k){
 case 'toDesk':showPress('desk');break;
 case 'parts':case 'disperse':showPress('parts');break;
 case 'assemble':clack('new');showPress('desk');break;
 case 'readLetter':showPress('read');break;
 case 'earlier':case 'later':getPage(k==='earlier'?-1:1);break;
 case 'newPage':getPage(0,true);break;
 case 'heading':rememberSheet();sheet().headed=!sheet().headed;refreshPrint();drawEdges();break;
 case 'ink':changeInk();break;
 case 'typeKeys':showWriter();break;
 case 'savePng':exportPaper(false);break;
 case 'saveText':exportPaper(true);break;
 case 'postLetter':postLetter();break;
 case 'copyLetter':copyLetter();break;
 case 'spells':manuscript.spells=!manuscript.spells;storeSheets();closeThings();say(manuscript.spells?'Type a toy name and press Return.':'Toy words off.');break;
 case 'coatCase':paintCase();break;
 case 'undoLetter':case 'redoLetter':revertPrint(k==='redoLetter');break;
 case 'playDesk':showPress('play');break;
 default:return false
 }
 return true
}
function pressOverlay(t){
 dragPost(drag);
 if(ps.view==='keys'&&dock==='home'&&!quiet&&!wide){
   const {rows,sel,cl}=layout(),line=rows[sel];let size=clamp(W/49,11,24);
   const y=V-41;
   pen.save();pen.font='bold '+size+'px Mono,monospace';pen.textAlign='center';pen.shadowColor='#160f0a';pen.shadowBlur=6;
   const w=Math.min(size*.642,(W-150)/34);
   for(let [i,[char,col]] of line.entries()){pen.fillStyle=col?'#ffb8a1':'#fff6df';pen.fillText(char,W*.5+(i+.5-line.length/2)*w,y,w*1.35)}
   pen.fillStyle='#ffda6a';pen.fillRect(W*.5+(cl-line.length/2)*w,y-size,2,size+2);pen.restore()
 }
 if(ps.view!=='parts')return;
 pen.save();pen.setLineDash([3,6]);
 for(let [k,off] of ps.detach){
   const {pivot:[x,y,z]}=stations[k],p=C.project(x,y,z),q=C.project(x+off[0],y+off[1],z+off[2]);
   const hot=drag?.module===k;
   if(!hot&&drag?.active)continue;
   if(hot||!drag?.active){line([q,p],hot?'#a9fff7':'#fff0c080',hot?2:1.05)}
   pen.setLineDash([]);ellipse(p,hot?13:6,(hot?13:6)*C.sp,hot?'#b3fff4':'#80faea',hot?'#0b766e88':'#14656277',1.6);pen.setLineDash([3,6]);
   if(hot){
     pen.font='bold 14px Body,Arial,sans-serif';pen.textAlign='center';pen.fillStyle='#fffaed';pen.shadowColor='#192713';pen.shadowBlur=4;
     pen.fillText(drag.good?'Release to fit':stations[k].title,q.x,q.y-41)
   }
 }
 pen.restore()
}

let touches=new Map(),pinch=null,timer=0;
const pos=e=>{let r=stage.getBoundingClientRect();return {x:(e.clientX-r.left)/trayScale,y:(e.clientY-r.top)/trayScale}};
const cursorDist=(p,q)=>Math.hypot(p.x-q.x,p.y-q.y);
function pointSite(p,a){
 if(a&&a.n){
  const h=topOf(a),q=C.plane(p.x,p.y,h*.4);let ds=1e6,pos;
  for(let [x,z] of ports(a,'up')){
    let d=Math.hypot(q.x-x,q.z-z);if(d<ds){pos={x,z,y:h,parent:a.id};ds=d}
  }
  if(pos)return pos
 }
 let b=C.plane(p.x,p.y);if(limit(b.x,b.z)>0)return null;
 return {x:Math.floor(b.x)+.5,z:Math.floor(b.z)+.5,y:0}
}
function showPreview(e){
 if(drag||ride||section!=='Fits'||starMode||e.pointerType==='touch')return;
 const tile=e.target.closest('[data-ix]'),preview=tile?active[+tile.dataset.ix]?.fit:null;
 if(aim!==preview){aim=preview;draw=true}
}
$('stock').addEventListener('pointerover',showPreview);
$('stock').addEventListener('focusin',showPreview);
for(let k of ['pointerleave','focusout'])$('stock').addEventListener(k,()=>{if(aim){aim=null;draw=true}});
function startThumb(e,ix){
 if(e.button!==0||ride||drag)return;K.unlock();
 aim=null;let item=active[+ix],p=pos(e);
 drag={id:e.pointerId,kind:'stock',item,p0:p,p,screen:e.currentTarget,scrollX:$('stock').scrollLeft,scrollY:$('stock').scrollTop,rest:S.objs,list:copy(item.parts),touch:e.pointerType==='touch',time:now(),tile:e.target.closest('.tile')};
 e.currentTarget.setPointerCapture(e.pointerId);
 const prev=drag;
 timer=setTimeout(()=>{if(drag===prev&&!drag.active&&!drag.scrub){drag.hold=true;drag.tile.classList.add('lit');sound('tick');aim=item.fit||null;draw=true;say(item.label+' · '+modelDims(item.parts),1500)}},310);
}
$('stock').addEventListener('pointerdown',e=>{let b=e.target.closest('[data-ix]');if(b)startThumb(e,b.dataset.ix)});
$('stock').addEventListener('click',e=>{if(e.detail===0){let b=e.target.closest('[data-ix]');if(b)(starMode?pinIt:addEntry)(active[+b.dataset.ix])}});
$('stock').addEventListener('wheel',e=>{
 if(!wide&&abs(e.deltaY)>abs(e.deltaX)){e.preventDefault();$('stock').scrollLeft+=e.deltaY}
},{passive:false});
stage.oncontextmenu=e=>e.preventDefault();
stage.addEventListener('pointerdown',e=>{
 if(e.button===1)e.preventDefault();K.unlock();
 if(e.target.closest('#pilotMap'))return;let p=pos(e);stage.setPointerCapture(e.pointerId);
 if(atPress()&&postOpen){postalAction('closePost');return}
 if(atKeys()){focusPress(e,p);return}
 touches.set(e.pointerId,p);
 if(ride){
  if(!padMove)padMove={id:e.pointerId,o:p,drive:0,turn:0};
  else if(ride.air&&!ride.trim)ride.trim={id:e.pointerId,o:p,dy:0};
  return
 }
 if(touches.size===2){
  if(atPress()){ps.hits.clear();if(drag?.kind==='unit'&&drag.detached)ps.detach.set(drag.module,drag.off)}
  drag?.tile?.classList.remove('lit');drag=null;let [a,b]=touches.values();pinch={d:cursorDist(a,b),x:(a.x+b.x)/2,y:(a.y+b.y)/2};draw=true;return
 }

 if(drag)return;
 if(litNames&&dock==='home'&&!wide&&!quiet&&!mapOpen()){
  const n=nameSpots.find(v=>abs(v.x-p.x)<v.half+3&&abs(v.y-p.y)<13);
  if(n&&by(n.id)){touches.delete(e.pointerId);watchWorker(by(n.id));return}
 }
 let a=mapOpen()?null:hit(p);if(a?._punch)a=null;
 if(atPress()&&machineDown(e,p,capAt(p,a)))return;
 if(isUp()&&!a&&islandView===2&&tool==='pick'){
    for(let b of S.objs)if(b.noteIx!=null&&cursorDist(C.project(b.x,topOf(b)*.4,b.z),p)<Math.max(16,cam.s*1.38)){a=b;break}
 }
 if(!mapOpen()&&!a&&tool==='pick'&&!multiple&&cam.s<13){
   let best=e.pointerType==='touch'?16:9;
   for(const m of S.objs){
     if(!person(m)&&!vehicle(m))continue;
     const q=C.project(m.x,m.y*.4+measure(m)[1]*.49,m.z),d=cursorDist(p,q);
     if(d<best){a=m;best=d}
   }
 }
 const group=a?(sel.includes(a.id)?selected():pack(a)):[];
 let kind=e.altKey&&a?'copy':e.button===2||e.button===1||keys[' ']?'pan':a?'model':'orbit';
 const list=a?carried(group):[],b=list.length?bounds(list):null;
 const pivot=b?C.plane(p.x,p.y,b.y*.4):null;
 drag={id:e.pointerId,kind,p0:p,p,a,time:now(),touch:e.pointerType==='touch',more:multiple||e.shiftKey,cam:{...cam},list,rest:kind==='copy'?S.objs:others(list),shift:b?{x:b.x-pivot.x,z:b.z-pivot.z}:{x:0,z:0},level:b?b.y:0,group};
 stage.style.cursor='grabbing'
});
function preview(d,p){
 if(!d.list.length)return;
 d.punch=null;
 if(atPress()&&!wide){
   d.board=null;
   if(railSide(p)){d.plan=null;draw=true;return}
   if(d.list.length===1&&person(d.list[0])){
      d.punch=closestKey(p);
      if(d.punch){d.plan=null;draw=true;return}
   }
 }
 d.board=null;
 if(d.list.length===1&&person(d.list[0])&&p.y<V){
    let target=hit(p);
    if(vehicle(target)&&!target.rider){
      d.board=target;d.plan=null;draw=true;say('Release to board '+target.name,1100);return
    }
 }
 if(p.y>V+2||p.y<0||p.x<0||p.x>W){d.plan=null;draw=true;return}
 const q=C.plane(p.x,p.y,0),l=d.list,touch=d.touch?Math.min(40,V*.077):0;
 let best=null,min=1e6;
 let heights=[0,d.level||0,d.plan?.lift||0];
 for(let a of d.rest){
  if(!a.n)continue;let b=C.plane(p.x,p.y-touch,top(a)*.4);
  if(Math.hypot(b.x-a.x,b.z-a.z)<Math.max(width(a),depth(a))+4)heights.push(top(a))
 }
 for(let h of new Set(heights)){
   let t=C.plane(p.x,p.y-touch,h*.4);t.x+=d.shift?.x||0;t.z+=d.shift?.z||0;
   let f=near(l,t,d.rest,d.touch?3:2,true);if(!f)continue;
   let sc=C.project(f.bb.x-(d.shift?.x||0),f.lift*.4,f.bb.z-(d.shift?.z||0));
   let cost=cursorDist(sc,{x:p.x,y:p.y-touch})-.34*Math.min(12,f.contacts);
   if(cost<min){min=cost;best=f}
 }
 d.plan=best;draw=true
}
window.addEventListener('pointermove',e=>{
 if(atKeys()){focusMove(e);return}
 let p=pos(e);
 if(touches.has(e.pointerId))touches.set(e.pointerId,p);
 if(pinch&&touches.size>1){
  if(ride){padMove=null;return}
  let [a,b]=touches.values(),d=cursorDist(a,b),x=(a.x+b.x)/2,y=(a.y+b.y)/2;
  if(pinch.d>3&&!ride)closer(d/pinch.d,x,y);
  let u=C.plane(x,y),v=C.plane(pinch.x,pinch.y);cam.cx+=v.x-u.x;cam.cz+=v.z-u.z;pinch={d,x,y};syncCam();return
 }
 if(ride&&ride.trim?.id===e.pointerId){ride.trim.dy=clamp((ride.trim.o.y-p.y)/45,-1,1);return}
 if(ride&&padMove?.id===e.pointerId){
  padMove.turn=clamp((padMove.o.x-p.x)/42,-1,1);padMove.drive=clamp((padMove.o.y-p.y)/42,-1,1);return
 }
 if(!drag||drag.id!==e.pointerId)return;
 let d=drag;d.p=p;const dx=p.x-d.p0.x,dy=p.y-d.p0.y;
 if(!d.active&&!d.scrub){
  if(cursorDist(p,d.p0)<(d.touch?8:4))return;
  if(d.kind==='stock'&&!d.looseTile&&!d.hold&&(wide?d.touch&&p.y>V+40:abs(dx)>1.4*abs(dy)))d.scrub=true;
  else{d.active=true;if(d.kind==='model'||d.kind==='stock'||d.kind==='copy'){walk=null;sound('lift')}}
 }
 if(atPress()&&deskMove(d,p,dx,dy))return;
 if(d.scrub&&d.kind==='stock'&&p.y<V-3){
   d.scrub=false;d.active=true;walk=null;clearTimeout(timer);sound('lift');
   $('stock').scrollLeft=d.scrollX;$('stock').scrollTop=d.scrollY
 }
 if(d.scrub){
  let stock=$('stock');if(wide)stock.scrollTop=d.scrollY-dy;else stock.scrollLeft=d.scrollX-dx;return
 }
 if(d.kind==='orbit'){
   if(mapOpen())islandView=-1;
   cam.yaw=d.cam.yaw-dx*.0062;cam.pitch=clamp(d.cam.pitch+dy*.006,.21,1.53);syncCam();coarseUntil=now()+130
 }else if(d.kind==='pan'){
   let l=C.plane(0,0),r=C.plane(dx,dy);cam.cx=d.cam.cx+l.x-r.x;cam.cz=d.cam.cz+l.z-r.z;syncCam();coarseUntil=now()+130
 }else preview(d,p)
});
function pocketHit(b){
 const side=b.dataset.pocket;
 if(pocketTab===side&&!['Jo','3001'].includes(b.dataset.piece)){pocketTab='';addEntry(items[b.dataset.piece]);return}
 pocketTab=pocketTab===side?'':side;sound('tick');drawEdges()
}
function tap(d){
 if(d.tile?.dataset.pocket)return pocketHit(d.tile);
 if(atPress()&&postOpen){postalAction('closePost');return}
 if(atPress()&&pocketTab){pocketTab='';drawEdges()}
 let p=d.p0,a=d.a;
 if(d.kind==='stock'){
    if(d.rim){
      let target={x:cam.cx,z:cam.cz},p0=near(d.list,target,S.objs,42,false);
      if(place(p0,d.list[0].kit))unpark(d.rim);return
    }
    return starMode?pinIt(d.item):addEntry(d.item)
 }
 if(a?.noteIx!=null&&dock==='home'&&!d.more&&now()-d.time<450)return returnToPage(a);
 if(mapOpen()){if(dock==='worlds')closeThings();islandTaps(p);drawEdges();return}
 if(tool==='board'&&person(by(sel[0]))){
   if(vehicle(a))board(by(sel[0]),a);else say('Tap an empty vehicle to board.');return
 }
 if(tool==='move'&&sel.length){
   let m=carried(selected()),p0=near(m,C.plane(p.x,p.y,a?.n?top(a)*.4:0),others(m),4);
   return place(p0,null,m)
 }
 if((tool==='walk'||(person(by(sel[0]))&&!a&&!multiple))&&sel.length){
  let q=C.plane(p.x,p.y);if(limit(q.x,q.z)<0)return beginWalk(by(sel[0]),q)
 }
 if(a){
  if(!d.more&&sel.includes(a.id)&&dock==='edit'){closeThings();return}
  const ls=pack(a);choose(ls,d.more);if(person(a)&&!multiple){delete a.step;draw=true}
  return
 }
 if(multiple){multiple=false;actions();return}
 if(!wide&&['worlds','tools'].includes(dock)){closeThings();return}let s=pointSite(p);if(s)return askSite(s);closeThings();if(section==='Fits')section='All'
}
function release(e){
 if(focusDrag?.id===e.pointerId){focusDrop(e);return}
 touches.delete(e.pointerId);if(pinch){if(touches.size<2)pinch=null;return}
 if(padMove?.id===e.pointerId)padMove=null;
 if(ride?.trim?.id===e.pointerId)ride.trim=null;
 if(!drag||drag.id!==e.pointerId)return;
 clearTimeout(timer);aim=null;let d=drag;d.tile?.classList.remove('lit');drag=null;palm();stage.style.cursor='grab';draw=true;
 if(d.surface&&machineUp(d,e))return;
 if(d.scrub||e.type==='pointercancel')return;
 if(!d.active)return tap(d);
 if(d.kind==='orbit'||d.kind==='pan')return;
 if(sideLanding(d,pos(e)))return;
 if(d.punch){pocketTab='';doPunch(d);return}
 if(d.tile?.dataset.pocket)pocketTab='';
 if(d.board&&pos(e).y<=V){board(d.list[0],d.board,d.kind!=='model');unpark(d.rim);return}
 if(d.plan&&pos(e).y<=V){
   if(place(d.plan,d.rim?d.list[0].kit:d.item?.key||d.a?.kit,d.kind==='model'?d.list:null)){
     unpark(d.rim);const b=by(sel[0]);if(person(b)){brains.delete(b);delete b.step;delete b.task}
   }
 }else{
   const p=pos(e),q=C.plane(p.x,p.y);
   if(!atPress()&&p.x>0&&p.x<W&&p.y>0&&p.y<V&&limit(q.x,q.z)>1&&!wide&&d.list.length&&d.list.length<275)return park(d,p);
   say(atPress()?'Drop on the wood beside the keys.':'Back in place. Drop on a free patch.');sound('deny')
 }
}
window.addEventListener('pointerup',release);
window.addEventListener('pointercancel',release);
stage.addEventListener('wheel',e=>{e.preventDefault();if(atKeys()){
    if(liveSheet&&(!screening||screening.full)){
      focusScroll=clamp(liveSheet.start+Math.sign(e.deltaY)*2,0,Math.max(0,liveSheet.info.rows.length-liveSheet.count));draw=true
    }return
 }if(atPress()&&ps.view==='read'){scrollPage(Math.sign(e.deltaY)*2);return}if(!ride&&!drag){let p=pos(e);closer(Math.exp(-clamp(e.deltaY,-130,130)*.0023),p.x,p.y)}},{passive:false});
stage.addEventListener('dblclick',e=>{if(!atKeys()&&!ride&&sel.length&&hit(pos(e)))showSelection()});
function changeScene(mode,reset=false){
 lastToast=0;$('toast').style.opacity=0;arrival=null;latest='type';if(atPress()){leavePress();tideFx.invalidate()}
 if(ride)stopRide(false);
 if(reset){record();S=first(S.mode)}else{
   persist();old=[];next=[];S=scenes[mode]||first(mode)
 }
 gliders.clear();sparks=[];townFx=[];quiet=false;islandView=-1;focus=null;walk=null;drag=null;activeSite=null;multiple=showMix=starMode=false;tool='pick';flying=[];puffs=[];trail=[];
 sel=[];dock='home';extras=false;planView=false;
 query='';$('search').value='';section=S.mode==='pad'?'Parts':'All';facet=[];changed();resize(true);home();drawEdges();
 if(S.mode==='pad'&&!S.objs.length)askSite({x:-.5,z:.5,y:0});
 if(!atPress())say(S.mode==='pad'?'Tap a stud to see what fits.':'Pick a driver, or press ↑ to take the tractor.')
}
function run(k){
 K.unlock();
 if(ride&&!['stop','audio','undo','redo','fit','less','more','focus','reset','pad','yard','up','worlds','map','auto','follow','glide','load','desk','takecontrol'].includes(k))return;
 if(menuOp(k))return;
 switch(k){
 case 'reset':changeScene(S.mode,true);break;
 case 'type':case 'up':case 'yard':case 'pad':if(S.mode!==k)changeScene(k);else{closeThings();home();drawEdges()}break;
 case 'undo':history();break;case 'redo':history(true);break;
 case 'fit':if(!ride){home();closeThings();drawEdges()}break;case 'focus':showSelection();break;
 case 'more':closer(1.3);break;case 'less':closer(1/1.3);break;
 case 'audio':{const on=K.soundSwitch(!K.soundSwitch());if(!on&&motor)motor.volume.gain.value=.0001;actions();say(on?'Sound on':'Sound off');break}
 case 'rotate':rotate();break;case 'copy':duplicate();break;
 case 'paint':paintIt();break;case 'remove':erase();break;
 case 'smash':shatter();break;case 'join':if(sel.length>1)groupToggle();break;case 'keep':saveKit();break;
 case 'multi':extras=false;multiple=!multiple;tool='pick';actions();say(multiple?'Tap more objects. Then group or keep.':'Selection ready.');break;
 case 'exit':dismount(by(sel[0]));break;
 case 'board':tool=tool==='board'?'pick':'board';actions();say(tool==='board'?'Tap a vehicle to climb in.':'Cancelled');break;
 case 'walk':case 'move':tool=tool===k?'pick':k;actions();say(tool==='pick'?'Cancelled':'Tap a destination.');break;
 case 'drive':startRide(by(sel[0]));break;
 case 'stop':stopRide();break;
 case 'expand':fold(!wide);if(wide)say('Drag a piece up. Mix combines categories.',2700);break;
 case 'mix':showMix=!showMix;if(showMix){mixes=section==='Mix'?mixes:sections.includes(section)&&!['All','Pinned','Fits'].includes(section)?[section]:['Minifigs','Vehicles','House'];section='Mix';query='';$('search').value='';facet=[];starMode=false;say('Tap categories to add or subtract them.')}tray();break;
 case 'density':{let val=$('bench').classList.toggle('dense');$('density').classList.toggle('on',val);say(val?'Dense spread. Tap again for names.':'Loose spread.');break}
 case 'pin':starMode=!starMode;tray();say(starMode?'Tap designs to pin them. Tap Pin again to finish.':'See your set in Pinned.');break;
 case 'find':if(!wide)fold(true);$('search').focus();$('search').select();break;
 case 'import':$('files').click();break;case 'export':download();break;
 case 'suggest':showFits();break;
 case 'browse':{let el=$('branches');el.scrollTo({left:el.scrollLeft+el.clientWidth+3>=el.scrollWidth?0:el.scrollLeft+el.clientWidth*.84,behavior:'smooth'});break}
 case 'prev':case 'next':{let stock=$('stock'),dir=k==='next'?1:-1;
 stock.scrollBy({left:wide?0:dir*stock.clientWidth*.8,top:wide?dir*stock.clientHeight*.82:0,behavior:'smooth'});break}
 }
}
$('search').addEventListener('input',e=>{query=e.target.value.trim();if(query&&section==='Fits')section='All';tray()});
for(let b of document.querySelectorAll('button[data-do]'))if(!b.children.length&&!b.textContent.trim()&&icons[b.dataset.do])b.innerHTML=icon(b.dataset.do);
$('pin').title='Pick or unpin designs';
document.addEventListener('click',e=>{
 let b=e.target.closest('button');if(!b)return;
 const k=b.dataset;
 if(e.detail&&now()<suppress)return;if(k.do)run(k.do);
 if(k.cat)filterTo(k.cat);
 if(k.facet){facet=k.facet==='all'?[]:facet.includes(k.facet)?facet.filter(f=>f!==k.facet):facet.concat(k.facet);tray()}
});
window.addEventListener('keydown',e=>{
 if(e.target.tagName==='INPUT'){if(e.key==='Escape')e.target.blur();return}
 if(atPress()&&!ride&&!wide&&typeKeyboard(e))return;
 let k=e.key.toLowerCase();
 if(ride?.air&&['shift','e','q'].includes(k)&&!e.metaKey&&!e.ctrlKey){e.preventDefault();keys[k]=1;return}
 if(e.metaKey||e.ctrlKey){
   if(['z','y','d','c'].includes(k)){e.preventDefault();run(k==='z'&&!e.shiftKey?'undo':k==='c'||k==='d'?'copy':'redo')}return
 }
 if(k==='escape'){
  if(ride)return stopRide();
  if(quiet)quiet=false;
  if(extras==='closet'){finishDress();actions();return}
  drag?.tile?.classList.remove('lit');drag=null;walk=null;multiple=false;tool='pick';if(wide)fold(false);else closeThings();draw=true;return
 }
 if(['arrowleft','arrowright','arrowdown','arrowup','a','d','w','s',' '].includes(k)){
   e.preventDefault();K.unlock();keys[k]=1;
   if(!ride&&k!==' '){
    const a=sel.length===1?by(sel[0]):!sel.length?S.objs.find(a=>a.name==='Farm tractor'):null;
    if(a&&(vehicle(a)||person(a))&&!a.g)startRide(a);
   }

   return
 }
 if(e.repeat)return;
 if(k==='h'){run('quiet');return}
 if(k==='j'&&!ride){run('crew');return}
 let op=({q:'load',e:'load',l:'glide',v:'follow',b:'bricks',z:'undo',y:'redo',r:'rotate',c:'copy',m:'move',g:ride?'auto':'join',x:'smash',p:'paint',backspace:'remove',delete:'remove',f:sel.length&&dock==='edit'?'focus':'takeoff',home:'fit','+':'more','=':'more','-':'less',tab:'desk','/':'find'})[k];
 if(k==='tab')return;
 if(op){e.preventDefault();run(op)}
});
window.addEventListener('keyup',e=>{delete keys[e.key.toLowerCase()]});
window.addEventListener('blur',()=>{pedals.clear();keys={};padMove=null;if(ride)ride.trim=null;touches.clear();pinch=drag=null;palm();draw=true;persist()});
window.addEventListener('pagehide',persist);
let tm=0,prev=0,waterAt=0,acc=0,refreshSpeed=0;
function tick(t){
 animT=t;let dt=prev?clamp((t-prev)*.001,.001,gl?.11:.19):.001;prev=t;
 if(ride){
   acc+=dt;while(ride&&acc>=1/120){driving(1/120);acc-=1/120}
   if(ride&&t>refreshSpeed){readouts();refreshSpeed=t+86}
 }
 if(atPress())pressTick(t,dt);
 if(!atPress()||!['read','keys','parts'].includes(ps.view))community(dt);if(walk)walking(dt);palm();
 if(flying.length)debrisStep(dt);
 for(let p of puffs){p.life-=dt;p.x+=p.vx*dt;p.z+=p.vz*dt;p.y+=dt*7}
 for(let p of trail)p.life-=dt;
 if(trail.length)trail=trail.filter(p=>p.life>0);
 if(puffs.length)puffs=puffs.filter(p=>p.life>0);
 if(shiver>.05){shiver*=Math.exp(-12*dt);world.style.transform='translateY('+sin(t*.23)*shiver+'px)'}else if(shiver){shiver=0;world.style.transform=''}
 if(t>lastToast&&lastToast){$('toast').style.opacity=0;lastToast=0}
 if(draw||!gl&&lastCPU&&t-lastCPU>165)frame();
 if(!atPress()&&!inChase()&&(t-waterAt>(preferLow?220:42)||ride||drag)){
   const plane=S.objs.find(a=>a.name==='Rowboat'||!isUp()&&a.name==='Floatplane'&&!a.alt);
   tideFx.draw(t,{...C,project:(x,y,z)=>{let q=C.project(x,y,z);q.y+=stage.offsetTop;return q}}, {boat:plane||{x:1000,z:1000},isles:shownIsles},ratio);waterAt=t
 }
 if(!atKeys()&&(t-tm>30||drag||ride)){overlay(t);extraOverlay(t);drawControls(t);jobWatch();tm=t}
 requestAnimationFrame(tick)
}
document.addEventListener('visibilitychange',()=>{prev=0;acc=0});
window.mailStage(91,'Waking Jo and Alba…');
await new Promise(resolve=>setTimeout(resolve,8));
init();setup();refreshPrint();setupWriter();section=S.mode==='pad'?'Parts':'All';fold(false);resize(true);actions();
if(S.mode==='pad'&&!S.objs.length)askSite({x:-.5,z:.5,y:0});
new ResizeObserver(()=>{if(Math.abs(stage.clientWidth-W)>1||Math.abs(stage.clientHeight-V)>1){resize();actions()}}).observe(stage);
readAddress();frame();window.mailReady();if(screening?.incoming)screening.start=now();window.addEventListener('hashchange',()=>{if(screening)exitFilm(false,true);if(!atPress())changeScene('type');readAddress()});
if(!atPress())say(S.mode==='pad'?'Tap a stud to see what fits.':isUp()?'Tap a toy to play. Drag anything to move it.':'Drag to move. Tap a stud to build.',5200);
requestAnimationFrame(tick)
}

yard().catch(e=>{console.error(e);const el=document.getElementById('load');if(el)el.textContent='Could not open the desk. '+e.message;});