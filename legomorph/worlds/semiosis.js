'use strict';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
// GRAFT: the operation and binding remain on the same real DOM objects.
let pageSelection=Array(8).fill(true);
for(let i=0;i<8;i++){let label=document.createElement('label');label.className='paper';label.innerHTML='<span>'+(i+1)+'</span><input class="page-checkbox" aria-label="Page '+(i+1)+'" type="checkbox" checked>';label.querySelector('input').onchange=e=>{pageSelection[i]=e.target.checked;updateCheckboxes()};$('#pages').append(label)}
function updatePageSelection(selected){pageSelection=Array(pageSelection.length).fill(selected);updateCheckboxes()}
function updateCheckboxes(){document.querySelectorAll('.page-checkbox').forEach((checkbox,index)=>{checkbox.checked=pageSelection[index]});$('#page-count').textContent=pageSelection.filter(Boolean).length+' / '+pageSelection.length+' pages'}
const acts=[['All',()=>updatePageSelection(true)],['None',()=>updatePageSelection(false)],['Odd',()=>{pageSelection=pageSelection.map((_,index)=>index%2===0);updateCheckboxes()}],['Even',()=>{pageSelection=pageSelection.map((_,index)=>index%2===1);updateCheckboxes()}]];
for(const [name,act] of acts){
 let p=document.createElement('div');p.className='native-piece';let b=document.createElement('button');b.className='action';b.type='button';b.textContent=name;b.addEventListener('click',act);
 let g=document.createElement('button');g.className='grip';g.type='button';g.setAttribute('aria-label','Move '+name);g.title='Drag the actual control';p.append(b,g);$('#native-buttons').append(p);
 // Transform preserves ancestry, node identity, keyboard semantics, listeners.
 let pos={x:0,y:0},drag=null;
 g.onpointerdown=e=>{e.preventDefault();g.setPointerCapture(e.pointerId);drag={x:e.clientX,y:e.clientY,...pos,ox:pos.x,oy:pos.y};drag.x=e.clientX;drag.y=e.clientY};
 g.onpointermove=e=>{if(!drag)return;pos={x:drag.ox+e.clientX-drag.x,y:drag.oy+e.clientY-drag.y};p.style.translate=pos.x+'px '+pos.y+'px'};
 g.onpointerup=g.onpointercancel=()=>{drag=null};g.ondblclick=()=>{pos={x:0,y:0};p.style.translate='none'};
 g.onkeydown=e=>{if(!e.key.startsWith('Arrow'))return;e.preventDefault();pos.x+=e.key==='ArrowLeft'?-8:e.key==='ArrowRight'?8:0;pos.y+=e.key==='ArrowUp'?-8:e.key==='ArrowDown'?8:0;p.style.translate=pos.x+'px '+pos.y+'px'};
}
updateCheckboxes();
// An ancestry experiment motivated by MOTO's actual workspace-level delegated click.
// Same element, same direct listener, different DOM parent. This is actual reparenting.
const berths=$$('.berth');let nativeCount=0, routedA=0,routedC=0,heldContext=false,contextDrag=null;
const carrier=document.createElement('div');carrier.className='native-piece';const atom=document.createElement('button');atom.type='button';atom.className='action';atom.dataset.action='pulse';atom.textContent='Pulse';
const stud=document.createElement('button');stud.type='button';stud.className='grip';stud.setAttribute('aria-label','Move Pulse into another parent');carrier.append(atom,stud);berths[0].append(carrier);
atom.addEventListener('click',()=>{$('#native-clicks').textContent=(++nativeCount)+' native presses'});
berths[0].addEventListener('click',e=>{if(e.target.closest('[data-action="pulse"]'))$('#parent-a').textContent=(++routedA)+' routed'});
berths[2].addEventListener('click',e=>{if(e.target.closest('[data-action="pulse"]'))$('#parent-c').textContent=(++routedC)+' routed'});
function reparent(i){berths[i].append(carrier);heldContext=false;berths.forEach(b=>b.classList.remove('on'));carrier.style.translate='none'}
function selectContext(){heldContext=!heldContext;berths.forEach(b=>b.classList.toggle('on',heldContext))}
berths.forEach((b,i)=>{b.addEventListener('click',e=>{if(heldContext&&!e.target.closest('.native-piece'))reparent(i)});b.addEventListener('keydown',e=>{if(heldContext&&(e.key==='Enter'||e.key===' ')){e.preventDefault();reparent(i)}})});
stud.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();stud.setPointerCapture(e.pointerId);contextDrag={x:e.clientX,y:e.clientY,moved:false}});
stud.addEventListener('pointermove',e=>{if(!contextDrag)return;const dx=e.clientX-contextDrag.x,dy=e.clientY-contextDrag.y;if(Math.hypot(dx,dy)>6)contextDrag.moved=true;if(contextDrag.moved)carrier.style.translate=dx+'px '+dy+'px'});
stud.addEventListener('pointerup',e=>{if(!contextDrag)return;const moved=contextDrag.moved;carrier.style.translate='none';if(moved){carrier.style.pointerEvents='none';let b=document.elementFromPoint(e.clientX,e.clientY)?.closest('.berth');carrier.style.pointerEvents='';if(b)reparent(Number(b.dataset.berth));stud.dataset.skip='1';setTimeout(()=>delete stud.dataset.skip,250)}contextDrag=null});
stud.addEventListener('pointercancel',()=>{carrier.style.translate='none';contextDrag=null});
stud.addEventListener('click',e=>{e.stopPropagation();if(!stud.dataset.skip)selectContext()});

// CROSS-BREED: exact source relations, parameterized as tile -> Boolean.
const W=22,H=14, cells=[], CREEK=[[4,0],[8,4],[10,7],[15,11],[18,14]];
// Unsettled Atlas: world-tensegrity.html, segDist and polyDist (copied operation).
function segDist(px,py,a,b){
 const vx=b[0]-a[0],vy=b[1]-a[1],wx=px-a[0],wy=py-a[1];
 const L=vx*vx+vy*vy;let t=L?(wx*vx+wy*vy)/L:0;t=Math.max(0,Math.min(1,t));
 const dx=px-(a[0]+t*vx),dy=py-(a[1]+t*vy);return Math.hypot(dx,dy);
}
function polyDist(px,py,poly){let m=1e9;for(let i=0;i<poly.length-1;i++)m=Math.min(m,segDist(px,py,poly[i],poly[i+1]));return m}
// Atlas inside() adapted to the physical plate's coordinate space.
function inside(cx,cy){const apex={x:10.5,y:0},baseY=13,half=10.5;if(cy<apex.y||cy>baseY)return false;return Math.abs(cx-apex.x)<=(cy-apex.y)/(baseY-apex.y)*half}
const OPS={
 odd:{name:'Odd pages',origin:'Bifurcator',fn:(c)=>c.i%2===0,part:'3022.dat',color:14},
 even:{name:'Even pages',origin:'Bifurcator',fn:(c)=>c.i%2===1,part:'3022.dat',color:14},
 near:{name:'Creek proximity',origin:'Unsettled Atlas',fn:c=>c.d<Number($('#reach').value),part:'3022.dat',color:2},
 inside:{name:'Within boundary',origin:'Unsettled Atlas',fn:c=>inside(c.x,c.y),part:'3022.dat',color:2}
};
let slots=['near',null],picked=null,drag=null,speed=0,position=0,lastTrain=null;
for(let y=0;y<H;y++)for(let x=0;x<W;x++){let el=document.createElement('div');el.className='cell';let c={i:y*W+x,x,y,d:polyDist(x,y,CREEK),el,on:false};el.classList.toggle('water',c.d<.65);el.classList.toggle('sleeper',y===10&&x%2===0);cells.push(c);$('#terrain').append(el)}
function renderField(){let n=0;for(const c of cells){c.on=slots.every(v=>!v||OPS[v].fn(c));c.el.classList.toggle('on',c.on);n+=c.on}$('#field-count').textContent=n+' / '+cells.length+' live bricks';$('#radius').value=$('#reach').value}
function renderRack(){for(const b of $$('.op[data-op]')){b.classList.toggle('picked',b.dataset.op===picked);b.classList.toggle('inuse',slots.includes(b.dataset.op))}$$('.socket').forEach((b,i)=>{let op=OPS[slots[i]];b.classList.toggle('filled',!!op);b.classList.toggle('highlight',!!picked);b.querySelector('strong').textContent=op?op.name:'All';b.title=op?'Tap to remove, or drop another verb here':'Drop a verb here';b.setAttribute('aria-label','Socket '+(i+1)+': '+(op?.name||'all'))});renderField()}
function choose(id){picked=picked===id?null:id;$('#yard-msg').textContent=picked?'Seat '+OPS[picked].name+' in socket A or B.':'Tap a verb, then a socket, or drag it.';renderRack()}
function seat(i,id){slots[i]=id;picked=null;$('#yard-msg').textContent=id?OPS[id].name+' now executes on every field cell.':'Socket '+(i+1)+' released.';renderRack()}
for(const [id,op] of Object.entries(OPS)){
 let b=document.createElement('button');b.className='op';b.dataset.op=id;b.type='button';b.innerHTML='<strong>'+op.name+'</strong><small>'+op.origin+'</small>';$('#rack').append(b);
 b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);drag={id,x:e.clientX,y:e.clientY,ghost:null};};
 b.onpointermove=e=>{if(!drag||drag.id!==id)return;if(Math.hypot(e.clientX-drag.x,e.clientY-drag.y)>7&&!drag.ghost){const g=b.cloneNode(true);g.className='op ghost';g.removeAttribute('data-op');document.body.append(g);drag.ghost=g}if(drag.ghost){drag.ghost.style.left=e.clientX+'px';drag.ghost.style.top=e.clientY+'px'}};
 b.onpointerup=e=>{if(!drag)return;if(drag.ghost){const s=document.elementFromPoint(e.clientX,e.clientY)?.closest('.socket');drag.ghost.remove();if(s)seat(Number(s.dataset.slot),id);else choose(id);b.dataset.skip='1';setTimeout(()=>delete b.dataset.skip,250)}drag=null};
 b.onpointercancel=()=>{drag?.ghost?.remove();drag=null};
 b.onclick=()=>{if(!b.dataset.skip)choose(id)};
}
$$('.socket').forEach((b,i)=>b.onclick=()=>seat(i,picked||null));$('#reach').oninput=renderField;$('#speed').oninput=()=>$('#speed-value').value=Number($('#speed').value).toFixed(1);renderRack();
// MOTO all-time.html fmt() and SYnarchiv train-physics-v2.html updateTrain acceleration
function fmt(sec){if(!Number.isFinite(sec)||sec<0)return '--';const m=Math.floor(sec/60),s=Math.floor(sec%60);return `${m}:${String(s).padStart(2,'0')}`}
let start=performance.now(),last=start;
function animate(now){const dt=Math.min(.05,(now-last)/1000);last=now;
 const target=Number($('#speed').value)*.1;
 const acceleration=(target-speed)*.1;speed+=acceleration*dt;position+=speed*dt*18;
 position=((position%W)+W)%W;const c=cells[10*W+Math.floor(position)];
 if(lastTrain!==c){lastTrain?.el.classList.remove('train');c.el.classList.add('train');lastTrain=c}
 $('#clock').textContent=fmt((now-start)/1000);requestAnimationFrame(animate)
}
requestAnimationFrame(animate);
$('#export').onclick=()=>{
 let lines=['0 FILE cross-breed.ldr','0 LegoMorph / Crossing','0 !LDRAW_ORG Unofficial_Model','0 !LM_SEMIOSIS '+JSON.stringify({slots,reach:Number($('#reach').value),source:['bifurcator/index.html','unsettled-atlas/world-tensegrity.html','synarchiv/train-physics-v2.html','moto/all-time.html']})];
 for(const c of cells)lines.push('1 '+(c.on?14:c.d<.65?1:2)+' '+(c.x*20)+' 0 '+(c.y*20)+' 1 0 0 0 1 0 0 0 1 3024.dat');
 if(lastTrain)lines.push('1 4 '+lastTrain.x*20+' -24 '+lastTrain.y*20+' 1 0 0 0 1 0 0 0 1 3005.dat');
 let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\n')+'\n'],{type:'text/plain'}));a.download='Cross-breed.ldr';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
// EXCAVATE: six source files, not six inferred repo descriptions. Lexical sightings.
const corpus=window.SEMIOSIS_SPECIMENS||[],eventNames={};let activeEvent=null;
const focusFunctions={'bifurcator':['loadPdfFile','renderPagePreviews','processPdf','updatePageSelection','updateCheckboxes'],'synarchiv':['createTrack','createWheel','updateTrain','setupUI','animate'],'tractor-dce-gyo':['place','regroup','clampElevation','stickFromOffset','bindFlightInput','simulate'],'unsettled-atlas':['segDist','polyDist','inside','route','derive','reassemble','corr'],'moto':['fmt','stars','sortedBuild','rememberPlacement','signalSnap','clearHeld'],'role-deck':['getActiveForces','pushToChain','drawVectorField','setLockedDirection','mapOptionsToDirections','renderDpadAndChips']};
for(const r of corpus)for(const e of r.events)eventNames[e.name]=(eventNames[e.name]||0)+1;
for(const [e,n] of Object.entries(eventNames).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0])).filter(x=>x[1]>1)){
 let b=document.createElement('button');b.className='event-key';b.dataset.event=e;b.textContent=e+' · '+n;b.onclick=()=>selectEvent(e);$('#event-key').append(b);
}
function linkAt(r,n){return r.source.split('#')[0]+'#L'+n}
for(const r of corpus){
 let floor=document.createElement('article');floor.className='floor';floor.dataset.repo=r.name;
 let head=document.createElement('div');head.className='floor-head';let a=document.createElement('a');a.textContent=r.name;a.href=r.url;let stats=document.createElement('small');stats.textContent=r.functions.length+' declarations';head.append(a,stats);floor.append(head);
 let bricks=document.createElement('div');bricks.className='brick-cloud';
 for(const fn of (focusFunctions[r.name]||[]).map(n=>r.functions.find(f=>f.name===n)).filter(Boolean)){
  let a=document.createElement('a');a.className='code-brick';a.textContent=fn.name+'()';a.href=linkAt(r,fn.line);a.target='_blank';a.rel='noopener';a.title='Source line '+fn.line+' · '+fn.name+'('+fn.args+')';bricks.append(a);
 }floor.append(bricks);
 let events=document.createElement('div');events.className='event-rail';for(const ev of r.events){let b=document.createElement('button');b.className='source-event';b.dataset.event=ev.name;b.textContent=ev.name+' ×'+ev.count;b.title='First lexical sighting at line '+ev.line;b.onclick=()=>selectEvent(ev.name);events.append(b)}floor.append(events);$('#floors').append(floor);
}
function selectEvent(e){activeEvent=activeEvent===e?null:e;for(const floor of $$('.floor')){let r=corpus.find(r=>r.name===floor.dataset.repo);let matches=activeEvent&&r.events.some(e=>e.name===activeEvent);floor.classList.toggle('activity',!!matches);floor.classList.toggle('quiet',!!activeEvent&&!matches)}for(const b of $$('[data-event]'))b.classList.toggle('on',b.dataset.event===activeEvent);$('#census').textContent=activeEvent?corpus.filter(r=>r.events.some(e=>e.name===activeEvent)).length+' of '+corpus.length+' inspected files contain literal '+activeEvent+' listeners.':'359 repositories in the Elsewhere index; six source specimens excavated here.'}
window.SEMIOSIS={get slots(){return slots.slice()},get selection(){return pageSelection.slice()},get cells(){return cells},corpus};
