// A piece retains its own instance record through every change of scale.
const pointer=new Map();
let handledGesture=false;
document.addEventListener('click',e=>{
 if(handledGesture&&e.detail>0){handledGesture=false;e.preventDefault();e.stopImmediatePropagation()}
},true);
let pinch=null,spin=0,holdTimer,lastTap=0,lastKey='',lastWater=0,knobs=[],shadeTime=0,latest=0,aimed=null;
function newPart(n){return {id:'m'+state.serial,n,c:familyDefault(n),r:0,x:0,y:0,z:0}}
function showDrag(d,x,y,band){
 held.style.transform='';
 if(aloft){aloft=false;held.hidden=true;held.style.cssText=''}
 const mini=d.thumb,iconic=smooth(.78,.96,band.rho),open=1-iconic;
 const w=lerp(56,174,open),h=lerp(48,86,open);
 held.className=iconic>.76?'seed':iconic>.17?'narrow':'';
 held.style.width=w+'px';held.style.height=h+'px';held.style.left=clamp(x-w*.5,4,W-w-4)+'px';
 held.style.top=clamp(y-h*.5,3,H-h-3)+'px';
 if(held.hidden){held.innerHTML='<img src="'+mini+'" alt=""><div class="meta">'+(d.group.length>1?d.group.length+' parts':esc(shortName(d.base)))+'<span>'+d.base.n+'.dat<br>'+def(d.base).up.length+' top studs</span></div>';held.hidden=false}
 held.querySelector('.meta').style.display=iconic>.76?'none':'';
 held.querySelector('.meta').style.opacity=open;
}
function showTag(x,y,text){
 tag.hidden=false;tag.textContent=text;
 tag.style.left=clamp(x,tag.offsetWidth/2+8,W-tag.offsetWidth/2-8)+'px';
 tag.style.top=clamp(y-46,44,H-15)+'px'
}
// The hand lights the places. A seat is a full pose that the rule accepts,
// anchored on an open stud. Seats are found once for each pickup and each turn.
let litDirty=false,aloft=false,lastTwist=0;
const hand={shadow:0,seatings:0,ms:0},sightRay=new T.Raycaster(),sightFrom=new V(),sightDir=new V();
const holding=()=>drag&&drag.type==='pieces'&&drag.started&&!drag.blocked;
const studKey=(x,y,z)=>((x*2+1024)*2048+z*2+1024)*1024+y;
function openStuds(others){
 const level=new Map(),out=new Map();
 for(const c of others){if(!level.has(c.y))level.set(c.y,[]);level.get(c.y).push(c)}
 for(const a of others){
  const y=topOf(a),above=level.get(y);
  for(const [x,z] of ports(a,'up')){
   if(above&&above.some(c=>Math.abs(x-c.x)*2<width(c)&&Math.abs(z-c.z)*2<depth(c)))continue;
   out.set(studKey(x,y,z),{x,y,z})
  }
 }
 return out
}
function sightBoxes(parts){
 return parts.map(a=>{
  const bb=geometry(a.n).boundingBox,[x0,z0]=turn(bb.min.x,bb.min.z,a.r),[x1,z1]=turn(bb.max.x,bb.max.z,a.r),y=a.y*.4;
  return [a.x+Math.min(x0,x1),a.x+Math.max(x0,x1),y+bb.min.y,y+bb.max.y,a.z+Math.min(z0,z1),a.z+Math.max(z0,z1),a.id]
 })
}
// True if nothing of the model stands between this point and the eye.
function inSight(d,x,y,z){
 const u=d.eye,p=[x,y,z];
 next:for(const b of d.boxes){
  let t0=0,t1=Infinity;
  for(let i=0;i<3;i++){
   const lo=b[i*2],hi=b[i*2+1];
   if(Math.abs(u[i])<1e-9){if(p[i]<lo||p[i]>hi)continue next;continue}
   const ta=(lo-p[i])/u[i],tb=(hi-p[i])/u[i];
   t0=Math.max(t0,Math.min(ta,tb));t1=Math.min(t1,Math.max(ta,tb));
   if(t1-t0<1e-4)continue next
  }
  sightFrom.set(x+u[0]*300,y+u[1]*300,z+u[2]*300);sightRay.set(sightFrom,sightDir);sightRay.far=299.98;
  if(sightRay.intersectObject(objects.get(b[6]),false).length)return false
 }
 return true
}
// A seat is offered only where the piece would show: two of five points of its top, or its highest part.
function shows(d,res){
 const k=res[0],w=width(k)*.3,e=depth(k)*.3,y=topOf(k)*.4+.22;
 let n=0;
 if(res.length>1){const h=res.reduce((a,b)=>topOf(b)>topOf(a)?b:a);if(inSight(d,h.x,topOf(h)*.4+.22,h.z))n++}
 for(const [u,v] of [[0,0],[-1,-1],[1,1],[1,-1],[-1,1]])if(inSight(d,k.x+u*w,y,k.z+v*e)&&++n>1)return true;
 return false
}
function reseat(d,again){
 const t0=performance.now(),rig=d.rig=d.turn?transformed(d.group,d.group[0],0,0,0,d.turn):d.group,all=d.others;
 const seats=d.seats=[],lit=new Set(),seen=new Set(),low=-Math.min(...rig.map(k=>k.y));
 const edge=(k,y)=>{const q=bounds(k);return [q.l,q.r,q.t,q.b,y]},mine=rig.map(k=>edge(k,k.y)),theirs=all.map(a=>edge(a,topOf(a)));
 let l=Infinity,r=-Infinity,t=Infinity,b=-Infinity;
 for(const q of mine){l=Math.min(l,q[0]);r=Math.max(r,q[1]);t=Math.min(t,q[2]);b=Math.max(b,q[3])}
 // The sockets of the thing that no part of the thing itself fills, lowest first.
 const free=[];
 for(const k of rig)for(const [x,z] of ports(k,'dn')){
  if(!rig.some(m=>m!==k&&topOf(m)===k.y&&Math.abs(x-m.x)*2<width(m)&&Math.abs(z-m.z)*2<depth(m)))free.push([x,z,k.y])
 }
 free.sort((p,q)=>p[2]-q[2]);
 // The rule core decides. It is asked only where a free socket would meet an open stud.
 const fitAt=(dx,dz)=>{
  const near=[];let lift=low;
  for(let i=0;i<theirs.length;i++){
   const q=theirs[i];if(q[0]>=r+dx||q[1]<=l+dx||q[2]>=b+dz||q[3]<=t+dz)continue;
   near.push(all[i]);
   for(const k of mine)if(q[0]<k[1]+dx&&q[1]>k[0]+dx&&q[2]<k[3]+dz&&q[3]>k[2]+dz&&q[4]-k[4]>lift)lift=q[4]-k[4]
  }
  return free.some(p=>d.studs.has(studKey(p[0]+dx,p[2]+lift,p[1]+dz)))?fitHere(rig,near,dx,dz):null
 };
 const take=(fit,dx,dz,key)=>{
  const studs=[];
  for(const p of free){
   const s=d.studs.get(studKey(p[0]+dx,p[2]+fit.lift,p[1]+dz));
   if(s&&(s.seen??=inSight(d,s.x,s.y*.4+.22,s.z)))studs.push(s)
  }
  // A seat is offered only where a stud that it joins can be seen and the piece would show.
  if(!studs.length||!shows(d,fit.res))return;
  for(const s of studs)lit.add(s);
  seats.push({...fit,key:key+'/'+d.turn,studs})
 };
 let tries=0;
 outer:for(const [px,pz] of free)for(const s of d.studs.values()){
  const dx=s.x-px,dz=s.z-pz,key=dx+'/'+dz;
  if(seen.has(key))continue;seen.add(key);
  if(++tries>60000)break outer;
  const fit=fitAt(dx,dz);if(fit&&fit.count)take(fit,dx,dz,key)
 }
 // A piece that was parked from the island keeps its old seat, even under a bridge.
 if(d.home&&!d.turn&&!seats.some(s=>s.key==='0/0/0'&&s.res[0].y===rig[0].y)&&!test(all.concat(rig)).length){
  const count=rig.reduce((s,v)=>s+all.reduce((n,k)=>n+Math.max(0,joint(k,v)),0),0);
  if(count)take({res:rig,lift:0,count},0,0,'home')
 }
 d.dots=[...lit];d.camKey='';d.proposal=null;d.key=undefined;hand.seatings++;
 if(!seats.length&&!again){
  const first=d.turn;
  for(let k=1;k<4&&!d.seats.length;k++){d.turn=(first+k)&3;reseat(d,true)}
  if(!d.seats.length){d.turn=first;reseat(d,true)}
 }
 if(!again){d.thumb=unitImage({parts:d.rig});aloft=false;held.hidden=true;hand.ms=performance.now()-t0}
}
function projectHand(d){
 const key=[cam.cx,cam.cy,cam.cz,cam.scale,cam.yaw,cam.pitch,W,H].join();
 if(d.camKey===key)return;d.camKey=key;
 for(const s of d.seats){const k=s.res[0],p=atScreen(k.x,(k.y+def(k).h*.5)*.4,k.z);s.x=p.x;s.y=p.y;s.tagY=null}
 for(const s of d.dots){const p=atScreen(s.x,s.y*.4+.2,s.z);s.px=p.x;s.py=p.y}
}
// The seat nearest to the aim point, within reach.
function seatNear(d,at){
 projectHand(d);
 let best=null,min=Math.max(44,cam.scale*2.4);
 for(const s of d.seats){const q=Math.hypot(s.x-at.x,s.y-at.y);if(q<min){min=q;best=s}}
 return best
}
// Open water takes a piece only where the aim point has nothing of the model under it.
function afloat(d,at){
 const k=d.rig[0],p=onPlane(at.x,at.y,def(k).h*.2),snap=(v,size)=>Math.round(v-size/2)+size/2;
 const x=snap(p.x,width(k)),z=snap(p.z,depth(k));
 let best=null,least=Infinity;
 for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){
  const far=Math.hypot(x+i-p.x,z+j-p.z);if(far>=least)continue;
  const fit=fitHere(d.rig,d.others,x+i-k.x,z+j-k.z);if(!fit||fit.count)continue;
  if(!shows(d,fit.res))continue;
  best=fit;least=far
 }
 if(!best)return null;
 const a=best.res[0],q=atScreen(a.x,(a.y+def(a).h*.5)*.4,a.z);
 return {...best,water:true,key:'w/'+a.x+'/'+a.z+'/'+d.turn,x:q.x,y:q.y}
}
function showAloft(d,at){
 if(!aloft){held.style.cssText='';held.className='imageOnly';held.innerHTML='<img src="'+d.thumb+'" alt="">';aloft=true}
 held.hidden=false;held.style.left=(at.x-34)+'px';held.style.top=(at.y-34)+'px'
}
// A quarter turn of the thing in the hand. The seats are found again.
function twist(d){
 d.turn=(d.turn+1)&3;reseat(d);sound('turn');trackPart(d,d.lastX,d.lastY)
}
// Every lit stud is a place where the thing in the hand fits.
// They are sharp near the hand and faint far from it.
function litStuds(q){
 const d=drag;if(!holding()||!d.dots.length||!d.at)return;
 projectHand(d);
 const rs=clamp(cam.scale*.16,1.5,3.4),glow=clamp(cam.scale*.17,1.5,2.4),reach=Math.min(W,H)*.5,n=6,rank=[];
 for(let i=0;i<n;i++)rank.push([]);
 for(const s of d.dots)rank[Math.round((clamp(1.2-Math.hypot(s.px-d.at.x,s.py-d.at.y)/reach,.34,1)-.34)/.66*(n-1))].push(s);
 q.save();
 for(let i=0;i<n;i++){
  if(!rank[i].length)continue;
  const near=.34+.66*i/(n-1),core=rs*(.7+.3*near);q.globalAlpha=near;
  q.beginPath();for(const s of rank[i]){q.moveTo(s.px+rs+glow,s.py);q.arc(s.px,s.py,rs+glow,0,PI*2)}
  q.fillStyle='rgba(255,164,22,.58)';q.fill();
  q.beginPath();for(const s of rank[i]){q.moveTo(s.px+core,s.py);q.arc(s.px,s.py,core,0,PI*2)}
  q.fillStyle='#fffbe2';q.fill()
 }
 q.restore()
}
function pickup(d){
 const a=d.base;
 d.home=listUnit(a.id)?.home;
 d.group=d.from==='world'?carried(g,a.id,grabAll):d.group;
 d.ids=new Set(d.group.map(a=>a.id));d.others=state.parts.filter(b=>!d.ids.has(b.id));
 d.thumb=unitImage({parts:d.group});
 if(d.from==='world')taken=new Set(d.ids);
 if(d.el)d.el.classList.add('active');
 if(d.from==='world'&&d.group.length>1&&d.others.length&&test(d.others).length)d.blocked=true;
 d.started=true;dismiss();sound('lift');
 d.turn=0;d.seats=[];d.dots=[];
 if(!d.blocked){
  d.studs=openStuds(d.others);d.boxes=sightBoxes(d.others);
  d.eye=[Math.sin(cam.yaw)*Math.cos(cam.pitch),Math.sin(cam.pitch),Math.cos(cam.yaw)*Math.cos(cam.pitch)];
  sightDir.set(-d.eye[0],-d.eye[1],-d.eye[2]);
  reseat(d)
 }
}

let fieldDrag=null,inkDrag=null,flyFinger=false,hintTarget=null;
const posOf=(x,y)=>[clamp(x/W,.012,.988),clamp(y/H,.012,.988)];
function nearLoose(x,y,skip){
 let found=null,best=Infinity;
 for(const d of objects2.values()){
   if(d.kind!=='unit'||d.u.id===skip||!Number.isFinite(d.px))continue;
   const dst=Math.hypot(x-d.px,y-d.py);
   if(dst<best&&dst<(d.free?Math.min(60,d.ow*d.sc*.38):portrait()?23:28)){best=dst;found=d}
 }
 return found
}
function mateLoose(lower,upper){
 const bottom=Math.min(...upper.map(a=>a.y)),u=upper.filter(a=>a.y===bottom);
 const options=new Set();let best=null;
 outer:for(const b of u)for(const a of [...lower].sort((x,y)=>topOf(y)-topOf(x))){
   for(const [x,z] of ports(a,'up'))for(const [dx,dz]of ports(b,'dn')){
     const vx=x-dx,vz=z-dz,key=vx+'/'+vz;
     if(options.has(key))continue;options.add(key);if(options.size>128)break outer;
     const fit=fitHere(upper,lower,vx,vz);if(!fit||!fit.count)continue;
     const out=lower.concat(fit.res),lo=Math.min(...out.map(v=>v.y));
     const score=fit.count*50-Math.hypot(fit.res[0].x-a.x,fit.res[0].z-a.z);
     if((!best||score>best.score)&&!test(out.map(t=>({...t,y:t.y-lo}))).length)best={out,count:fit.count,score};
   }
 }
 return best
}
function nearSeat(x,y,target){
 let closest=null,dist=portrait()?28:26;
 if(!trade)return;
 for(const o of trade.items){
  if(o.el.hidden&&o.root.id!==target)continue;
  const b=o.root,p=atScreen(b.x,topOf(b)*.4+.17,b.z),d=Math.hypot(x-p.x,y-p.y);
  if(d<dist||o.root.id===target&&d<42){dist=d;closest=o;if(o.root.id===target)break}
 }
 return closest
}
function trackPart(d,x,y){
 if(!d.started)pickup(d);
 const pr=profile(x,y),moved=Math.hypot(x-d.x,y-d.y),src=d.from==='world'&&!d.fromCard;
 if(d.blocked){taken.clear();showTag(x,y,'This stack still needs support');paint();return}
 // The aim point is the piece, not the finger. On touch the piece rides above the finger.
 // A seat within reach comes before a loose thing under the finger.
 const at=d.at={x,y:y-(d.touch?46:0)};
 let seat=seatNear(d,at);
 const other=seat&&pr.rho<.855?null:nearLoose(x,y,d.base.id);
 if(other)seat=null;
 if(d.over!==other){
  d.over?.node.classList.remove('mate','miss');d.over=other;
  d.mate=other&&mateLoose(other.u.parts,d.group);
  if(other)other.node.classList.add(d.mate?'mate':'miss')
 }
 let hit=false,under;
 if(!other&&pr.rho>=.46&&pr.rho<.855)hit=!!seat||!!(under=pick(at.x,at.y,d.ids))||d.touch&&!!pick(x,y,d.ids);
 // Crossing the rim lifts a built piece. On the inward trip it can rest
 // as a label or a paper until it touches a support or enters the centre.
 if(src&&pr.rho>.832&&moved>18&&pr.rho>d.origin-.02)d.leftIsland=true;
 if(pr.rho<.46||hit&&pr.rho<.74)d.leftIsland=false;
 const outward=other||(src?d.leftIsland:pr.rho>.844||pr.rho>=.46&&!hit);
 d.band=pr;d.toRim=outward;d.toCard=!!outward&&pr.rho<.872;
 let place=null;
 if(outward){
  held.style.opacity=1;
  showDrag(d,x,y,pr);
  showTag(x,y-16,other?(d.mate?'Join · '+d.mate.count+' studs':'No compatible studs'):pr.rho>.88?'Keep on the rim':pr.rho>.75?'Leave a label':'Leave a specimen');
 }else{
  place=seat;
  if(!place){if(under===undefined)under=pick(at.x,at.y,d.ids);if(!under)place=afloat(d,at)}
  if(place){
   held.hidden=true;aloft=false;
   if(place.tagY==null){const k=place.res[0];place.tagY=Math.min(place.y,atScreen(k.x,Math.max(...place.res.map(topOf))*.4+.55,k.z).y+30)}
   showTag(place.x,place.tagY,place.count?place.count+' studs · Release to join':'Release on water');
   if(d.heard&&place.key!==d.heard)sound('tick');d.heard=place.key
  }else{
   showAloft(d,at);showTag(at.x,at.y-4,d.seats.length?'Bring it to a lit stud':'No clear seat')
  }
 }
 // The scene and its shadows are drawn again only when the seat changes.
 const key=place?place.key:'';
 if(key!==d.key){
  d.key=key;d.proposal=place;preview=place?place.res:[];
  if(ren)ren.shadowMap.needsUpdate=true;hand.shadow++;paint()
 }
 litDirty=true
}
function putOnRim(parts,side,priority=true){
 const u={id:parts[0].id,parts,side};
 if(priority)state.rim.unshift(u);else state.rim.push(u);addedId=u.id;return u
}
function drop(d){
 if(!d.started||d.blocked)return;
 const before=copy(state),id=d.base.id;
 if(d.over&&!d.mate){sound('deny');say('No matching studs. Returned.');return}
 if(d.from==='rim')state.rim=state.rim.filter(u=>u.id!==id);
 if(d.from==='catalog')state.serial++;
 if(d.toRim){
   if(d.from==='world')state.parts=d.others;
   if(d.mate){
    const u=d.over.u;u.parts=d.mate.out;u.home=false;addedId=u.id;
    commit(before);sound('snap');say(u.parts.length+' pieces now travel together');return
   }
   let u=putOnRim(d.turn?d.rig:d.group,d.band.side);u.home=!d.turn&&(d.from==='world'||!!d.home);
   u.pos=posOf(d.lastX,d.lastY);
   if(d.band.rho>.87){
    delete u.pos;u.park=rimPoint(d.lastX,d.lastY,'@'+u.id)
   }
   commit(before);sound('turn');
   if(d.toCard&&d.band.rho<.755)say('Loose on the desk · Pull inward to build');
   if(focusId&&d.ids.has(focusId))fit()
 }else if(d.proposal){
   const next=d.from==='world'?replaceGroup(state.parts,d.proposal.res):state.parts.concat(d.proposal.res);
   if(test(next).length){state=before;renderStock();sound('deny');say('That move would break a joint');return}
   state.parts=next;commit(before);sound('snap');blink(d.proposal.res[0]);
   if(d.proposal.count)say(d.proposal.count+' studs connected')
 }else{state=before;renderStock();say('No clear seat. Put back.');sound('deny')}
}
function separateUnit(){
 const u=selUnit();if(!u||u.parts.length<2)return;
 const top=graph(u.parts),last=u.parts.filter(a=>!top.get(a.id).up.length&&a.id!==u.id).sort((a,b)=>topOf(b)-topOf(a))[0];
 if(!last)return;
 const old=copy(state);u.parts=without(u.parts,[last]);putOnRim([last],u.side).home=!!u.home;
 closeSpec();commit(old);sound('turn')
}

function blink(a){aimed={a,until:performance.now()+470}}
function clearGesture(){
 clearTimeout(holdTimer);drag?.over?.node.classList.remove('mate','miss');
 if(fieldDrag){fieldDrag.hold=false;fieldDrag=null}
 gripArc=null;inkDrag=null;flyFinger=false;deskDirty=true;if(drag?.el)drag.el.classList.remove('active');
 proof=null;taken.clear();preview=[];aloft=false;litDirty=true;held.hidden=tag.hidden=true;held.className='';held.replaceChildren();held.style.cssText='';
 drag=null;world.style.cursor='grab';paint();if(ren)ren.shadowMap.needsUpdate=true
}
function cancelAll(){
 if(fieldDrag&&drag?.token){fold(fieldDrag,true)}
 if(drag?.type==="link")endTrade();clearGesture();pointer.clear();pinch=null}
function distTouch(){
 let [a,b]=[...pointer.values()];
 return {x:(a.x+b.x)*.5,y:(a.y+b.y)*.5,d:Math.max(1,Math.hypot(a.x-b.x,a.y-b.y))}
}
function pan(x0,y0,x1,y1){
 const a=onPlane(x0,y0,cam.cy),b=onPlane(x1,y1,cam.cy);
 cam.cx+=a.x-b.x;cam.cz+=a.z-b.z;setCam();paint()
}
function zoom(k,x=W/2,y=H/2){
 anim=null;
 const a=onPlane(x,y,cam.cy);
 cam.scale=clamp(cam.scale*k,Math.min(4,W/80),180);setCam();
 const b=onPlane(x,y,cam.cy);cam.cx+=a.x-b.x;cam.cz+=a.z-b.z;setCam();paint()
}

function gripPart(a,src){
 const u=listUnit(a.id);
 return {type:'pieces',fromCard:true,el:src,from:u?'rim':src.dataset.new?'catalog':'world',base:a,group:u?.parts||[a],isPile:src.classList.contains('chip')}
}
function typeAt(t,x,y){
 const closest=s=>t.closest(s),j=closest('[data-joint]'),origin=closest('[data-grip]'),anchor=closest('[data-grab]'),mount=closest('[data-mat]'),dial=closest('[data-dial]');
 if(closest('[data-probe]'))return {type:'probe',it:objects2.get(closest('[data-probe]').dataset.probe)};
 if(j)return {type:'joint',action:j.dataset.joint,base:current()};
 if(closest('[data-color]'))return {type:'ink',color:+closest('[data-color]').dataset.color};
 if(dial){const b=dial.getBoundingClientRect();return {type:'dial',key:dial.dataset.dial,el:dial,ox:b.x+b.width*.5,oy:b.y+b.height*.5}}
 if(closest('[data-steps]'))return {type:'time',bounds:closest('[data-steps]').getBoundingClientRect()};
 if(origin){
  const p=origin.dataset,uid=p.unit||p.origin;
  const a=p.new?{...newPart(p.new),c:p.ink?+p.ink:familyDefault(p.new)}:listUnit(uid)?.parts[0]||get(uid);
  if(!a)return;
  if(p.story)return {type:'joint',base:a,action:'trade',target:p.story,story:true};
  return gripPart(a,origin)
 }
 if(anchor||mount&&!closest('button')){
  const it=objects2.get(anchor?.dataset.grab||mount?.dataset.mat);
  return {type:'paper',it,token:!!anchor,ox:x-it.x,oy:y-it.y}
 }
 if(t!==world)return;
 if(spread)return {type:'scatter'};
 if(trade)return {type:'orbit'};
 const h=pick(x,y);
 if(h)return {type:'pieces',base:h.a,from:'world',hit:h.p};
 const k=knobs.find(q=>Math.hypot(q.x-x,q.y-y)<17);
 if(k)return {type:'wheel',knob:k};
 const m=discMetric(x,y);
 if(m&&Math.abs(m.r-1)*m.R<11)return {type:'wheel',ang:m.ang};
 return {type:'orbit'}
}
function dragPaper(d,x,y){
 const it=d.it;
 if(!fieldDrag){
  if(it.kind==='mark'){
   if(spread)foldSpread(true);
   it.subject=it.id==='S186'?selected:null;dismiss()
  }
  fieldDrag=it;it.hold=true;it.pinned=false;it.park=null;it.free=true;it.folded=false;it.rot=0;it.dirty=true;it.auto=false;updateOne(it);raise(it)
 }
 const off=clamp(1-2*Math.max(0,metric(x,y).rho-.47),0,1);
 [it.nx,it.ny]=posOf(x-d.ox*off,y-d.oy*off);
 if(it.kind==='mark'&&it.plan&&d.token){
  const enter=metric(x,y).rho<(d.atWork ? .485 : .46);
  if(enter&&!d.atWork){
   previewMark(it);showTag(W*.5,H*.33,'Release to keep · Pull back to cancel')
  }else if(!enter&&d.atWork){
   proof=null;preview=[];taken.clear();tag.hidden=true;if(ren)ren.shadowMap.needsUpdate=true;paint()
  }
  d.atWork=enter;
 }
 deskDirty=true;
}
function rimPoint(x,y,skip){
 const small=portrait()||mini(),mx=small?24:40,my=small?30:45;
 const m=metric(x,y),vertical=m.edge==='left'||m.edge==='right';
 let others=[];
 for(const q of objects2.values()){
  if(q===skip||q.id===skip)continue;
  if(!isFinite(q.px))continue;
  const dx=q.free?q.ow*q.sc*.5:q.id==='guide'?small?80:106:q.id==='tally'&&!portrait()?86:small?20:27;
  const dy=q.free?q.oh*q.sc*.5:small?24:32;
  others.push([q.px,q.py,dx+mx*.8,dy+my*.68]);
 }
 let best=[clamp(x,mx,W-mx),clamp(y,my,H-my)],least=Infinity;
 for(let i=0;i<Math.max(W,H);i+=8)for(let j of [1,-1]){
   const a=clamp(x+(vertical?0:i*j),mx,W-mx),b=clamp(y+(vertical?i*j:0),my,H-my);
   let c=0;
   for(let [u,v,w,h]of others)if(Math.abs(u-a)<w&&Math.abs(v-b)<h)c+=500*(1-Math.abs(u-a)/w)*(1-Math.abs(v-b)/h)+100;
   if(c+i<least){least=c+i;best=[a,b]}if(c===0)break;
   if(i>=least)break
 }
 return [best[0]/W,best[1]/H]
}
function landPaper(d){
 const it=d.it,m=metric(it.nx*W,it.ny*H);
 if(d.atWork&&proof===it.plan){
   drag=null;it.hold=false;applyMark(it);if(it.free)fold(it,true);return
 }
 if(m.rho>.859){
  const park=rimPoint(it.nx*W,it.ny*H,it);
  fold(it,true);it.park=park;it.rot=0;if(it.u)it.u.park=park;
 }else{
  it.pinned=m.rho<.672;
  if(it.u){it.u.pos=[it.nx,it.ny];it.u.pinned=it.pinned;delete it.u.park}
  if(it.id==='all'&&m.rho<.46){fold(it,true);toggleSpread()}
  if(it.id==='find')activeSheet='find'
 }
 deskDirty=true;storeState();sound('turn')
}
function inkTarget(x,y,c){
 const u=nearLoose(x,y);
 const a=u?.u.parts[0]||(!spread&&pick(x,y)?.a);if(!a)return false;
 if(c!==undefined){
  const old=copy(state);a.c=c;commit(old);if(current())showSpec();blink(a);sound('snap');
 }
 return true
}
function arcRoll(d,x,y){
 if(!gripView)return;
 const p=gripView,angle=Math.atan2(y-p.y,x-p.x);
 if(!gripArc)gripArc={sum:0,old:Math.atan2(d.y-p.y,d.x-p.x)};
 let gr=gripArc;
 gr.sum+=Math.atan2(Math.sin(angle-gr.old),Math.cos(angle-gr.old));gr.old=angle;gr.cx=x;gr.cy=y;
 d.turns=Math.round(gr.sum/(PI/2));if(gr.turns!==d.turns){gr.turns=d.turns;sound('tick')}
 showTag(x,y,(d.turns*90)+'° · '+Math.round(Math.hypot(x-p.x,y-p.y))+' px reach');deskDirty=true
}
function applyDial(d,x,y){
 const angle=Math.atan2(x-d.ox,d.oy-y),value=clamp(.5+angle/(272*PI/180),0,1);
 const k=d.key;
 d.el.style.setProperty('--angle',(k==='camera'?angle*180/PI:lerp(-136,136,value))+'deg');
 if(k==='camera'){cam.yaw=-angle;anim=null;spin=0;paint()}
 if(k==='layers'){if(mode!=='apart'){switchView('apart',0)}targetSplit=value*1.5;paint()}
 if(k==='tune'){volume=value;allow=value>.016;if(master)master.gain.value=value;note(54+Math.round(value*26),.08,.12,'wood')}
 if(k==='day'){if(night!==(value>.5))setNight(value>.5);sun.position.set(Math.cos(PI*value)*-38,10+45*Math.sin(value*PI),Math.sin(value*PI)*30);if(ren)ren.shadowMap.needsUpdate=true;paint()}
 showTag(x,y,k==='camera'?Math.round(angle*180/PI)+'°':k==='day'?(night?'Moon':'Sun'):Math.round(value*100)+'%')
}
function rewind(d,x){
 const n=historyA.length+historyB.length;
 const j=Math.round(clamp((x-d.bounds.left)/d.bounds.width,0,1)*n);
 if(j===historyA.length)return;
 dismiss();while(historyA.length>j){historyB.push(copy(state));state=historyA.pop()}
 while(historyA.length<j){historyA.push(copy(state));state=historyB.pop()}
 rebuild();renderStock();hud();storeState();sound('tick')
}
function startLink(d){
 const a=d.base;if(!a)return;
 if(spread)foldSpread(true,true);
 if(current()?.id!==a.id){dismiss();if(get(a.id))selected=a.id;else openUnit=a.id}
 beginTrade();
 if(!trade){d.type='blocked';return}
 d.type='link';hintTarget=d.target||null;
 d.thumb=unitImage({parts:listUnit(a.id)?.parts||carried(g,a.id,trade.whole)});
}
function trackLink(d,x,y){
 d.to=nearSeat(x,y,d.target);
 if(d.lastSeat!==d.to){
  d.lastSeat?.el.classList.remove('near');d.to?.el.classList.add('near');
  d.lastSeat=d.to;sound('tick')
 }
 held.hidden=false;held.className='imageOnly';held.style.cssText='left:'+(x-34)+'px;top:'+(y-86)+'px';
 if(!held.firstElementChild||!held.firstElementChild.matches('img'))held.innerHTML='<img src="'+d.thumb+'" alt="">';
 if(d.to)showTag(x,y-42,d.to.contacts+' studs · Park '+d.to.receive.length);
 else tag.hidden=true;
 deskDirty=true
}
function jointTap(d){
 if(d.story){startLink(d);return}
 actions(d.action)
}
function tapAction(d){
 const id=d.base?.id,t=performance.now(),key=d.type==='pieces'?id:d.type;
 const twice=key===lastKey&&t-lastTap<425;lastKey=key;lastTap=t;
 if(d.type==='probe'){drag=null;applyMark(d.it);return}
 if(d.type==='joint')return jointTap(d);
 if(d.type==='paper'){
  if(d.token)takeDesk(d.it.id);else fold(d.it);
  return
 }
 if(d.type==='ink'){
  if(current())changePart('color',d.color);else say('Drag this colour onto a brick.');return
 }
 if(d.type==='dial')return applyDial(d,d.x,d.y);
 if(d.type==='time')return rewind(d,d.x);
 if(d.type==='pieces'){
  if(d.from==='catalog'){if(d.isPile)foldSpread(true,true);offer(d.base.n,d.base.c);return}
  if(d.from==='world'&&twice){dismiss();if(mode==='apart'){mode='orbit';split=targetSplit=0}focus(d.base);hud();sound('turn');lastTap=0;return}
  if(d.fromCard&&id===openUnit&&d.el.classList.contains('specimen')){placeCurrent();return}
  if(d.fromCard&&id===selected){actions('focus');return}
  choose(id,d.from==='rim');sound('tick')
 }else if(d.knob){targetCam({...cam,yaw:d.knob.yaw});sound('turn')}
 else if(d.type==='scatter')foldSpread();
 else if(twice){foldAll();fit();hud()}else dismiss()
}
document.addEventListener('pointerdown',e=>{
 handledGesture=false;
 const t=e.target,x=e.clientX,y=e.clientY;
 // A second finger turns the thing in the hand.
 if(holding()&&drag.moved&&e.pointerId!==drag.pid){e.preventDefault();twist(drag);return}
 if(t.closest('input,a')||t.closest('button')&&!t.closest('[data-grab],[data-color],[data-joint],[data-grip],[data-probe]'))return;
 const hit=(e.button!==0||e.shiftKey)&&t===world?{type:'pan'}:typeAt(t,x,y);
 if(!hit){let it=t.closest('[data-thing]');if(it)raise(objects2.get(it.dataset.thing));return}
 try{world.setPointerCapture(e.pointerId)}catch{}
 e.preventDefault();unlock();anim=null;spin=0;
 lens.x=x;lens.y=y;lens.seen=true;deskDirty=true;
 pointer.set(e.pointerId,{x,y});
 if(pointer.size>1){clearGesture();pinch=distTouch();return}
 drag={...hit,x,y,lastX:x,lastY:y,pid:e.pointerId,origin:profile(x,y).rho,moved:false,touch:e.pointerType==='touch'};
 if(hit.type==='probe')previewMark(hit.it);
 if(hit.type==='wheel')drag.ang=discMetric(x,y).ang;
 if(hit.type==='paper')raise(hit.it);
 if(hit.type==='pieces'&&hit.from==='world'&&!hit.fromCard){
  if(selected!==hit.base.id)grabAll=false;
  holdTimer=setTimeout(()=>{
   if(!drag||drag.moved||drag.pid!==e.pointerId||mode==='apart')return;
   drag.dwell=true;
   const list=carried(g,hit.base.id,grabAll);drag.hold=list;
   showTag(x,y,list.length+' to lift · Drag to move');paint();sound('tick')
  },245)
 }
 if(hit.isPile&&drag.touch)holdTimer=setTimeout(()=>{if(drag&&!drag.moved){drag.skim=true;flyFinger=true}},250);
});
document.addEventListener('pointermove',e=>{
 const x=e.clientX,y=e.clientY;
 lens={x,y,seen:true};deskDirty=true;
 if(!pointer.has(e.pointerId))return;
 pointer.set(e.pointerId,{x,y});
 if(pointer.size>1){
  let t=distTouch();if(pinch&&!spread){zoom(t.d/pinch.d,t.x,t.y);pan(pinch.x,pinch.y,t.x,t.y)}pinch=t;return
 }
 const d=drag;if(!d||d.pid!==e.pointerId)return;
 if(!d.moved&&Math.hypot(x-d.x,y-d.y)<5)return;
 if(!d.moved){
  clearTimeout(holdTimer);d.moved=true;
  if(d.skim)d.type='skim';
  if(d.isPile&&!d.skim)foldSpread(true,true);
  if(d.el?.closest('#results,.rimGrid')&&d.touch&&Math.abs(y-d.y)>1.5*Math.abs(x-d.x)){d.type='scroll';d.scroll=d.el.closest('#results,.rimGrid')}
  if(mode==='apart'&&d.type==='pieces'){
   if(d.from==='world'&&!d.fromCard)d.type='orbit';else{switchView('orbit',0);draw()}
  }
  if(d.type==='joint'){
   if(d.action==='trade')startLink(d);
   else if(d.action==='turn')d.type='rotate';
   else if(d.action==='park'&&d.base)Object.assign(d,gripPart(d.base,collar));
   else d.type='zoom'
  }
  if(d.type==='ink'){
   inkDrag={x:d.x,y:d.y};held.hidden=false;held.className='imageOnly';held.innerHTML=swatch(d.color);
  }
  if(['orbit','pan','wheel'].includes(d.type)){world.style.cursor='grabbing';if(!trade)closeSpec()}
 }
 const dx=x-d.lastX,dy=y-d.lastY;
 if(d.type==='scroll')d.scroll.scrollTop-=dy;
 if(d.type==='probe'){
  d.keep=metric(x,y).rho<.46||!!pick(x,y);
  showTag(x,y,d.keep?'Release to keep':'Release to cancel')
 }
 if(d.type==='paper')dragPaper(d,x,y);
 if(d.type==='ink'){
  inkDrag.cx=x;inkDrag.cy=y;held.style.cssText='left:'+(x-34)+'px;top:'+(y-56)+'px';
  if(inkTarget(x,y))showTag(x,y-12,'Paint · '+pal[d.color][0]);else tag.hidden=true
 }
 if(d.type==='rotate')arcRoll(d,x,y);
 if(d.type==='zoom')zoom(Math.exp(-dy*.014),gripView?.x,gripView?.y);
 if(d.type==='link')trackLink(d,x,y);
 if(d.type==='time')rewind(d,x);
 if(d.type==='dial')applyDial(d,x,y);
 if(d.type==='pieces')trackPart(d,x,y);
 if(d.type==='wheel'){
  const next=discMetric(x,y);if(next){let da=Math.atan2(Math.sin(next.ang-d.ang),Math.cos(next.ang-d.ang));cam.yaw+=da;spin=clamp(da*.4,-.08,.08);d.ang=next.ang;paint()}
 }else if(d.type==='pan'||d.type==='orbit'&&mode==='plan')pan(d.lastX,d.lastY,x,y);
 else if(d.type==='orbit'){cam.yaw-=dx*.009;cam.pitch=clamp(cam.pitch+dy*.007,.12,PI/2-.0001);paint()}
 d.lastX=x;d.lastY=y;
});
document.addEventListener('pointerup',e=>{
 if(!pointer.delete(e.pointerId))return;handledGesture=true;
 if(pinch){if(pointer.size<2)pinch=null;storeState();return}
 const d=drag;if(!d||d.pid!==e.pointerId)return;
 if(d.touch)lens={x:-990,y:-990,seen:false};
 if(!d.moved)tapAction(d);
 else if(d.type==='pieces'){
  // What the ghost shows at release is what is set. The lift of the finger does not aim again.
  if(d.toRim&&Math.hypot(e.clientX-d.lastX,e.clientY-d.lastY)>1){d.lastX=e.clientX;d.lastY=e.clientY}
  drop(d)
 }else if(d.type==='probe'){
  drag=null;if(d.keep)applyMark(d.it);else say('Trial returned')
 }else if(d.type==='paper')landPaper(d);
 else if(d.type==='ink'){if(!inkTarget(e.clientX,e.clientY,d.color))say('Drop the colour on a piece')}
 else if(d.type==='rotate'&&d.turns)changePart('turn',d.turns);
 else if(d.type==='dial'){hud();storeState()}
 else if(d.type==='link'&&d.to&&trade){
  const args={id:trade.id,target:d.to.root.id,whole:trade.whole,revision:trade.revision};drag=null;
  completeTrade(args,d.story)
 }else if(d.type==='link'){endTrade();say('Returned to its seat')}
 else if(['orbit','pan','zoom','wheel'].includes(d.type))storeState();
 clearGesture();
});
document.addEventListener('pointercancel',cancelAll);
window.addEventListener('blur',cancelAll);
world.addEventListener('contextmenu',e=>e.preventDefault());
world.addEventListener('wheel',e=>{e.preventDefault();if(!drag&&!spread)zoom(Math.exp(-clamp(e.deltaY,-150,150)*.0018),e.clientX,e.clientY)},{passive:false});
// The wheel and the R key turn the thing in the hand, like a second finger.
document.addEventListener('wheel',e=>{
 if(!holding()||!drag.moved)return;e.preventDefault();
 if(e.timeStamp-lastTwist>220){lastTwist=e.timeStamp;twist(drag)}
},{passive:false,capture:true});
document.addEventListener('keydown',e=>{
 if(holding()&&drag.moved&&!e.repeat&&e.key.toLowerCase()==='r'&&!e.metaKey&&!e.ctrlKey&&!e.altKey){e.preventDefault();twist(drag)}
});
if(/[?&]check(=|&|$)/.test(location.search)){
 const pose=a=>({id:a.id,n:a.n,x:a.x,y:a.y,z:a.z,r:a.r});
 window.LegoMorphHand=all=>{
  const d=drag,out={shadow:hand.shadow,seatings:hand.seatings,ms:hand.ms,holding:!!holding()};
  if(!holding())return out;
  projectHand(d);
  const brief=s=>s&&{key:s.key,x:s.x,y:s.y,count:s.count,water:!!s.water,res:s.res.map(pose),studs:(s.studs||[]).map(q=>[q.x,q.y,q.z])};
  return {...out,turn:d.turn,at:d.at,toRim:!!d.toRim,aloft,reach:Math.max(44,cam.scale*2.4),parts:d.group.length,from:d.from,
   seat:brief(d.proposal),seats:all?d.seats.map(brief):d.seats.length,dots:all?d.dots.map(q=>[q.px,q.py,q.x,q.y,q.z]):d.dots.length}
 }
}

