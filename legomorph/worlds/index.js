/* LegoMorph world index. Each entry is a regular link in index.html.
   Only the selected preview and near neighbours need to load in the reel. */
(() => {
'use strict';
const $=id=>document.getElementById(id),body=document.body,scroll=$('scroll');
const tabs=[...document.querySelectorAll('nav button')],shelf=$('shelf');
const reduced=matchMedia('(prefers-reduced-motion:reduce)');
const portrait=matchMedia('(max-width:730px) and (orientation:portrait), (max-aspect-ratio:4/5)');
const normal=s=>s.normalize('NFD').toLowerCase().replace(/[\u0300-\u036f’']/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const num=n=>String(n).padStart(2,'0');
const worlds=Array.from($('names').children,(item,i)=>{
 const {id,family,hint,terms}=item.dataset,a=item.querySelector('a'),title=item.querySelector('.title').textContent;
 a.classList.toggle('long',title.length>14);
 return {id,item,title,a,hint,family,number:num(i+1),image:'views/'+id+'.webp',keywords:normal([title,id,family,terms,hint].join(' '))};
});
const storeKey='legomorph-worlds:saved';
let pins=new Set();
try{const ids=JSON.parse(localStorage.getItem(storeKey));if(Array.isArray(ids)) pins=new Set(ids.filter(id=>worlds.some(w=>w.id===id)))}catch{}
let family='All',grid=false,current=null,visible=[],row=1,active=0,frame=0,muteScroll=false,drag=null,lockUntil=0,preload=0,updateURL=0,clearNote=0;
const route=()=>new URL(location.href);
function remember(immediate=false){
 const save=()=>{
  const url=route(),p=url.searchParams;
  for(const [k,v] of Object.entries({view:grid?'grid':'',group:family==='All'?'':family,q:$('query').value.trim()})){
   if(!v)p.delete(k);else p.set(k,v);
  }
  url.hash=current&&current!==worlds[0]?current.id:'';
  try{history.replaceState({y:grid?shelf.scrollTop:0},'',url.href)}catch{}
 };
 clearTimeout(updateURL);if(immediate)save();else updateURL=setTimeout(save,150);
}
function announce(msg){
 clearTimeout(clearNote);$('note').textContent=msg;$('note').hidden=false;
 clearNote=setTimeout(()=>$('note').hidden=true,1800)
}
function readyImage(w){
 const old=$('model');
 if(old.getAttribute('src')===w.image){$('picture').classList.remove('wait');return}
 const next=new Image();next.alt='';next.draggable=false;next.id='model';next.decoding='async';
 $('picture').classList.add('wait');
 next.onload=()=>{
  if(current!==w)return;
  next.className='arrive';$('model').replaceWith(next);$('picture').classList.remove('wait')
 };
 next.onerror=()=>{if(current===w){$('picture').classList.remove('wait');old.removeAttribute('src');announce('Preview unavailable. You can still enter.')}};
 next.src=w.image;
}
function pinsUI(){
 const saved=pins.has(current?.id);
 $('save').setAttribute('aria-pressed',saved);
 $('save').setAttribute('aria-label',saved?'Remove from saved worlds':'Save this world');
 $('save').title=saved?'Remove from saved worlds':'Save on this device';
 $('save').querySelector('span').textContent=saved?'Saved':'Save';
 for(let w of worlds)w.a.classList.toggle('kept',pins.has(w.id))
}
function focusIndex(i,realign=true){
 if(!visible.length)return;
 i=Math.max(0,Math.min(visible.length-1,i));
 const w=visible[i];active=i;
 if(current)current.a.removeAttribute('aria-current');
 current=w;w.a.setAttribute('aria-current','true');
 $('position').textContent=num(i+1)+' / '+num(visible.length);
 $('prev').disabled=i===0;$('next').disabled=i===visible.length-1;
 $('enter').href=$('picture').href=w.a.href;
 const enter=(w.id==='guide'?'Read ':'Enter ')+w.title;
 $('enterLabel').textContent=enter;$('picture').setAttribute('aria-label','Open '+w.title);
 $('description').textContent=w.hint;
 $('status').textContent=w.title+', '+(i+1)+' of '+visible.length+'. '+w.hint;
 pinsUI();
 if(!grid){
  readyImage(w);
  clearTimeout(preload);
  if(!navigator.connection?.saveData)preload=setTimeout(()=>{for(let j of [i+1,i-1])if(visible[j]){const img=new Image();img.src=visible[j].image}},270);
  if(realign&&row>1)scroll.scrollTop=row*active;
 }
 remember()
}
function align(){
 if(portrait.matches){
  if($('copy').parentElement!==$('cta')){
  $('cta').prepend($('save'));$('cta').append($('copy'))}
 }else{
  if($('copy').parentElement!==$('actions'))$('actions').append($('save'),$('copy'))
 }
 if(grid||!visible.length||!scroll.clientHeight)return;
 row=visible[0].item.getBoundingClientRect().height;
 if(!row)return;
 const gap=Math.floor(Math.min(row*.95,scroll.clientHeight*.13));
 scroll.style.setProperty('--offset',gap+'px');
 scroll.style.setProperty('--tail',Math.max(0,Math.ceil(scroll.clientHeight-row-gap)+1)+'px');
 scroll.scrollTop=active*row;
}
function makeTiles(){
 const tiles=$('tiles');
 tiles.replaceChildren(...visible.map(w=>{
  const link=document.createElement('a'),im=new Image(),label=document.createElement('strong'),family=document.createElement('span');
  link.className='tile'+(pins.has(w.id)?' kept':'');link.href=w.a.href;link.dataset.target=w.id;link.title=w.hint;
  im.loading='lazy';im.decoding='async';im.alt='';im.src=w.image;
  label.textContent=w.title;family.textContent=w.number+' · '+w.family;
  link.append(im,label,family);
  link.addEventListener('click',()=>{current=w;remember(true)});
  return link
 }));
}
function render(id,restore=0){
 const q=normal($('query').value),words=q.split(' ').filter(Boolean);
 visible=worlds.filter(w=>(family==='All'||(family==='Saved'?pins.has(w.id):w.family===family))&&words.every(t=>w.keywords.includes(t)));
 if(q){
  const rank=w=>normal(w.title)===q?0:normal(w.title).startsWith(q)?1:normal(w.title).includes(q)?2:3;
  visible.sort((a,b)=>rank(a)-rank(b));
 }
 for(const entry of visible)$('names').append(entry.item);
 const empty=!visible.length;
 muteScroll=true;cancelAnimationFrame(frame);
 for(const w of worlds){w.item.hidden=!visible.includes(w);w.a.removeAttribute('aria-current')}
 for(const el of tabs)el.setAttribute('aria-pressed',el.dataset.group===family);
 body.classList.toggle('grid',grid);
 $('grid').setAttribute('aria-pressed',grid);
 $('gridLabel').textContent=grid?'Browse':'Grid';
 $('grid').title=grid?'Return to the scrolling list':'See all previews together';
 $('browse').hidden=$('show').hidden=empty||grid;
 shelf.hidden=empty||!grid;$('actions').hidden=empty;
 $('empty').hidden=!empty;$('hint').hidden=empty;
 $('empty').querySelector('h2').textContent=family==='Saved'&&!pins.size?'No saved worlds yet':'No matching worlds';
 const groupTitle=q?'Search results':family==='All'?'All worlds':family;
 $('shelfTitle').textContent=$('kicker').textContent=groupTitle;
 $('total').textContent=visible.length;
 $('archive').hidden=family!=='All'||!!q;
 if(empty){
  current=null;$('status').textContent=$('empty').querySelector('h2').textContent;remember()
 }else{
  active=Math.max(0,visible.findIndex(w=>w.id===id));align();focusIndex(active,false);
  if(grid){makeTiles();shelf.scrollTop=restore;
    if(restore===-1){let a=$('tiles').children[active];shelf.scrollTop=Math.max(0,a.offsetTop-shelf.clientHeight*.3)}
  }
 }
 requestAnimationFrame(()=>{align();muteScroll=false})
}
function searching(on){
 body.classList.toggle('searching',on);$('finder').hidden=!on;$('find').hidden=on;
 if(!on)$('query').value=''
}
function home(){
 const url=route(),p=url.searchParams,g=p.get('group');
 family=tabs.some(b=>b.dataset.group===g)?g:'All';grid=p.get('view')==='grid';
 $('query').value=p.get('q')||'';searching(!!$('query').value);
 render(url.hash.slice(1),history.state?.y||0)
}
function jump(i){
 if(grid||!current)return;
 const moveFocus=scroll.contains(document.activeElement);
 focusIndex(i);if(moveFocus)current.a.focus({preventScroll:true})
}
function openSearch(){
 searching(true);if(family!=='All'){family='All';render(current?.id)}$('query').focus();$('query').select()
}
function exitSearch(){
 const id=current?.id;searching(false);render(id);$('find').focus({preventScroll:true})
}
$('find').onclick=openSearch;$('close').onclick=exitSearch;
$('query').oninput=()=>render();
$('finder').onsubmit=e=>{e.preventDefault();if(current){remember(true);current.a.click()}};
$('grid').onclick=()=>{grid=!grid;render(current?.id,grid?-1:0)};
$('reset').onclick=()=>{family='All';searching(false);render()};
$('prev').onclick=()=>jump(active-1);$('next').onclick=()=>jump(active+1);
$('save').onclick=()=>{
 if(!current)return;
 let id=current.id,held=pins.has(id);
 if(held)pins.delete(id);else pins.add(id);
 let msg=held?'Removed from saved':'Saved on this device';
 try{localStorage.setItem(storeKey,JSON.stringify([...pins]))}catch{msg=held?'Removed':'Saved for this visit'}
 if(family==='Saved')render(visible[active+1]?.id||visible[active-1]?.id);
 else pinsUI();
 announce(msg)
};
$('copy').onclick=async()=>{
 if(!current)return;
 const link=current.a.href;
 try{await navigator.clipboard.writeText(link);announce('World link copied')}
 catch{window.prompt('Copy this world link',link)}
};
for(const b of tabs)b.onclick=()=>{
 family=b.dataset.group;
 if(family==='All'&&$('query').value)searching(false);
 render()
};
for(const w of worlds){
 w.a.addEventListener('click',e=>{
  if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  if(grid){remember(true);return}
  if(w===current||e.detail===0||e.target.closest('svg')){current=w;remember(true);return}
  e.preventDefault();focusIndex(visible.indexOf(w))
 });
 w.a.addEventListener('focus',()=>{if(w.a.matches(':focus-visible')&&!grid&&visible.includes(w))focusIndex(visible.indexOf(w))});
}
scroll.addEventListener('scroll',()=>{
 if(muteScroll||grid||!visible.length||!row)return;
 cancelAnimationFrame(frame);
 frame=requestAnimationFrame(()=>{
  const i=Math.min(visible.length-1,Math.max(0,Math.round(scroll.scrollTop/row)));
  if(active!==i)focusIndex(i,false)
 })
},{passive:true});
shelf.addEventListener('scroll',()=>{if(grid)remember()},{passive:true});
document.addEventListener('wheel',e=>{
 if(grid||e.ctrlKey||!current||scroll.contains(e.target)||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
 if(e.deltaY){e.preventDefault();if(performance.now()>lockUntil){jump(active+Math.sign(e.deltaY));lockUntil=performance.now()+135}}
},{passive:false});
document.addEventListener('keydown',e=>{
 if(e.defaultPrevented||e.metaKey||e.ctrlKey||e.altKey||e.isComposing)return;
 const key=e.key;
 if(key==='Escape'){
   if(!$('finder').hidden){e.preventDefault();exitSearch()}else if(grid)$('grid').click();else if(family!=='All')$('reset').click();
   return
 }
 if(e.target.closest('input,textarea,select'))return;
 if(key==='/'){e.preventDefault();openSearch();return}
 if(grid||!current)return;
 const move={ArrowDown:active+1,ArrowUp:active-1,ArrowRight:active+1,ArrowLeft:active-1,Home:0,End:visible.length-1,PageDown:active+5,PageUp:active-5};
 if(Object.hasOwn(move,key)){e.preventDefault();jump(move[key])}
 if(key==='Enter'&&!e.target.closest('button,a')){e.preventDefault();current.a.click()}
});
let swiped=false;
$('stage').addEventListener('pointerdown',e=>{
 if(!e.isPrimary||e.button!==0)return;
 swiped=false;drag={x:e.clientX,y:e.clientY,id:e.pointerId}
});
window.addEventListener('pointermove',e=>{
 if(!drag||drag.id!==e.pointerId)return;
 if(Math.hypot(e.clientX-drag.x,e.clientY-drag.y)>14)swiped=true
});
window.addEventListener('pointercancel',()=>{drag=null;swiped=false});
$('picture').addEventListener('dragstart',e=>e.preventDefault());
window.addEventListener('pointerup',e=>{
 if(!drag||drag.id!==e.pointerId)return;
 let dx=drag.x-e.clientX,dy=drag.y-e.clientY;drag=null;
 let d=Math.abs(dx)>Math.abs(dy)?dx:dy;
 if(Math.abs(d)>31){swiped=true;jump(active+Math.sign(d))}
});
$('picture').addEventListener('click',e=>{if(swiped&&e.detail){e.preventDefault();swiped=false}else remember(true)});
$('enter').addEventListener('click',()=>remember(true));
window.addEventListener('resize',align);
window.addEventListener('hashchange',home);
window.addEventListener('pagehide',()=>remember(true));
window.addEventListener('pageshow',e=>{if(e.persisted)home()});
home();
if(window.ResizeObserver)new ResizeObserver(()=>align()).observe(scroll);


/* The same water as the Harbour. The texture stays still when motion is reduced. */
const sea=$('foam'),g=sea.getContext('2d');
let seed=4841,ripples=[],last=0,lastWake=0,w=1,h=1;
const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
const glints=Array.from({length:175},()=>[rand(),rand(),rand()*7,rand()*6+1.4]);
function fit(){
 const ratio=Math.min(devicePixelRatio||1,1.45);
 w=sea.clientWidth;h=sea.clientHeight;sea.width=Math.round(w*ratio);sea.height=Math.round(h*ratio);g.setTransform(ratio,0,0,ratio,0,0)
}
function addWake(e,amount){
 if(grid||reduced.matches||e.target.closest('button,input,a,footer,header'))return;
 ripples.push({t:performance.now(),x:e.clientX,y:e.clientY,amount});if(ripples.length>18)ripples.shift()
}
document.addEventListener('pointerdown',e=>addWake(e,1),{passive:true});
document.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&performance.now()-lastWake>110){lastWake=performance.now();addWake(e,.32)}},{passive:true});
function waves(t){
 if(reduced.matches){g.clearRect(0,0,w,h);return}
 requestAnimationFrame(waves);
 if(t-last<48||grid&&t-last<175)return;
 last=t;g.clearRect(0,0,w,h);
 g.lineCap='round';
 for(let [x,y,p,r] of glints){
  let q=Math.sin(t*.0018+p*28+x*9);
  if(q<.46)continue;
  const u=x*w+Math.cos(t*.00077+p)*5,v=y*h;
  g.strokeStyle='rgba(192,255,253,'+(.56*(q-.46))+')';g.lineWidth=r*.17+.38;
  g.beginPath();g.moveTo(u,v);g.quadraticCurveTo(u+r*.55,v-r*.34,u+r*q,v-r*.31);g.stroke()
 }
 ripples=ripples.filter(o=>t-o.t<1190);
 for(let o of ripples){
  const z=Math.max(0,(t-o.t)/1190);
  for(let k=0;k<2;k++){
   const x=z-k*.13;if(x<=0)continue;
   g.lineWidth=1.25-z*.6;g.strokeStyle='rgba(202,255,245,'+(1-z)*.73*o.amount+')';
   const r=(9+86*x**.7)*o.amount;
   g.beginPath();g.ellipse(o.x,o.y,r,r*.48,-.16,.2+k,Math.PI*2+k);g.stroke()
  }
 }
}
fit();window.addEventListener('resize',fit);requestAnimationFrame(waves);
reduced.addEventListener?.('change',()=>{if(!reduced.matches)requestAnimationFrame(waves)});
})();

