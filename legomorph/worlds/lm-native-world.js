// LM/5 world adapter. Native source documents are the material; trays house identity,
 // not an image of the original control. A foreign piece remains in its owning realm.
const Live5={grip:false,loadingSaved:false,loadedSaved:false,savedKey:'lm5-live-pocket-v1',frameLimit:7,portalAt:0,editFile:null};
const lm5URL=(f)=>{const u=lm3LocalURL(lm3FrameURL(f));if(!u)return '';u.hash='';return u.href};
const lm5Current=()=>lm5URL(Spatial.frame);
const lm5Owner=(p)=>p.node.element?.ownerDocument;
const lm5Project=(f,x,y)=>{let m=f._lm5Matrix||[1,0,0,1,0,0];return {x:m[0]*x+m[2]*y+m[4],y:m[1]*x+m[3]*y+m[5]}};
function lm5Transform(f,x,z,w,d,y,fw=Spatial.vw,fh=Spatial.vh){
 const a=C.project(x-w/2,y,z-d/2),b=C.project(x+w/2,y,z-d/2),c=C.project(x-w/2,y,z+d/2);
 const m=[(b.x-a.x)/fw,(b.y-a.y)/fw,(c.x-a.x)/fh,(c.y-a.y)/fh,a.x,a.y];f._lm5Matrix=m;f.style.transform='matrix('+m.join(',')+')';return m
}
function lm5ShowFrame(f,z=4){
 f.classList.add('lm-page-active');f.style.zIndex=String(z);f.style.width=(f._lm5W||Spatial.vw)+'px';f.style.height=(f._lm5H||Spatial.vh)+'px';f.style.opacity='1';f.style.pointerEvents='auto';f.removeAttribute('aria-hidden')
}
function lm5HideFrame(f){f.classList.remove('lm-page-active');f.removeAttribute('id');f.setAttribute('aria-hidden','true');f.style.opacity='0';f.style.pointerEvents='none';f.style.clipPath='none';f.style.transform='none';f._lm5Sig='';}
function lm5PurgeFrames(){let extra=Spatial.frames.filter(f=>f!==Spatial.frame&&!lm3FrameHasPieces(f));while(extra.length>Live5.frameLimit){const f=extra.shift();f.remove();Spatial.frames=Spatial.frames.filter(v=>v!==f)}}
lm3Park=function(f){if(!f)return;lm5HideFrame(f);lm5PurgeFrames()};
function lm5MakeFrame(url,activate){
 let f=document.createElement('iframe');f.className='lm-page-frame';f.title='Live document '+url;f.setAttribute('sandbox','allow-scripts allow-forms allow-same-origin allow-presentation allow-downloads allow-popups allow-pointer-lock allow-modals');f.setAttribute('allow','autoplay; fullscreen; encrypted-media; picture-in-picture');f.setAttribute('allowfullscreen','');f._lm5W=Spatial.vw;f._lm5H=Spatial.vh;f.style.width=f._lm5W+'px';f.style.height=f._lm5H+'px';Spatial.frames.push(f);stage.append(f);if(!activate)lm5HideFrame(f);
 f.addEventListener('load',()=>{try{if(!f.contentDocument?.body||!/^https?:/.test(f.contentWindow.location.protocol))return}catch{return}
  lm3Bind(f);if(f===Spatial.frame&&LM.active){LM.loading=false;LM.source.url=lm3FrameURL(f)||url;Spatial.measuredDoc=null;lm3Build(true);lm5RestorePocket();draw=true}
 });
 f.src=url;return f
}
lm3SourceFrame=function(url,existing=null){
 let old=Spatial.frame;let found=existing||Spatial.frames.find(f=>lm5URL(f)===lm5URLFrom(url));if(!found||!found.isConnected)found=lm5MakeFrame(url,true);
 if(old&&old!==found)lm3Park(old);Spatial.frame=found;found.id='lm-source';found._lm5W=Spatial.vw;found._lm5H=Spatial.vh;lm5ShowFrame(found,2);found.style.clipPath='none';Spatial.lastURL=url;Spatial.lastClip='';Spatial.measuredDoc=null;
 // An active source remains live. Park only the nodes actually on the tray or on
 // another document, never the rest of the source page.
 for(let p of Spatial.pins)if(p.sourceFrame===found&&p.node.element?.isConnected){LMNative.park(p.node.element);p._portalSig=''}
 try{if(found.contentWindow.location.protocol!=='about:'){lm3Bind(found);LM.loading=false;lm5RestorePocket()}}catch{}
 lm5PurgeFrames();return found
};
function lm5URLFrom(raw){try{let u=new URL(raw,location.href);u.hash='';return u.href}catch{return ''}}
function lm5Token(el,frame,id){
 const n=lm3Node(el),o=lmDims(n,10),r=el.getBoundingClientRect(),k=LMNative.key(el);let nativeW=r.width,nativeH=r.height;
 let w=Math.max(1.35,r.width*Spatial.scale),d=Math.max(1.0,r.height*Spatial.scale),fit=Math.min(1,10.5/w,7.6/d);w*=fit;d*=fit;
 const p={...o,node:n,id:id||'lm5:'+n.id,pinned:true,sourceFrame:frame,sourceURL:lm5URL(frame),address:k,kind:n.kind,color:n.material,w,d,nativeW,nativeH,h:.45,zone:'rack',y:.48,x:0,z:0};
 // Parked active-source tokens are semantic studs, not rasterized copies.
 p.visualNode={id:n.id,kind:'gate',text:n.text||n.tag.toUpperCase(),tag:'token',style:{color:lmInk(p.color)},material:p.color};p.geo=lmGeo(w,d,p.h,p.color,p.kind);lmPrint(p);Spatial.pins.push(p);return p
}
lm3Cut=function(el,frame){if(!LM.active||!LMNative.safe(el)||Spatial.pins.length>=Spatial.limit)return null;
 let p=Spatial.pins.find(q=>q.sourceFrame===frame&&q.node.element===el);if(!p)p=lm5Token(el,frame);
 LMNative.park(el);p._portalSig='';p.zone='rack';p.targetURL='';p.dragging=false;lm3Build(true);sound('snap');lm3SaveSoon();return p
};
function lm5Rel(p){return {x:p.x-Spatial.box.x,z:p.z-Spatial.box.z}}
function lm5PinSize(p,page=false){const w=Math.max(1.35,p.nativeW*Spatial.scale),d=Math.max(1,p.nativeH*Spatial.scale),fit=page?Math.min(1,Spatial.ux*.9/w,Spatial.uy*.9/d):Math.min(1,10.5/w,7.6/d);p.w=w*fit;p.d=d*fit;p.geo=lmGeo(p.w,p.d,p.h,p.color,p.kind)}
lm3LayoutPins=function(){
 const rackX=Spatial.box.x+Spatial.ux/2+Spatial.rackWidth/2+2.4;let at=Spatial.box.z-Spatial.uy/2+9.95;
 for(const p of Spatial.pins){if(p.zone==='page'&&p.targetURL===lm5Current()){p._displayZone='page';lm5PinSize(p,true);p.x=Spatial.box.x+p.rx;p.z=Spatial.box.z+p.rz;p.y=Spatial.plane+.025}else{p._displayZone='rack';lm5PinSize(p);p.x=rackX;p.z=at+p.d/2;p.y=.45;at+=p.d+.7}p.baseX=p.x;p.baseZ=p.z;p._portalSig='';LM.parts.push(p)}return Math.max(Spatial.uy,at-(Spatial.box.z-Spatial.uy/2)+1)
};
function lm5RemoveToken(p){p.disposed=true;p.native?.remove();p.mat?.dispose();p.tex?.dispose();Spatial.pins=Spatial.pins.filter(q=>q!==p)}
function lm5Drop(p){
 if(!LM.active||!Spatial.box||!p?.node.element?.isConnected)return;
 p.dragging=false;p._portalSig='';let rel=lm5Rel(p),inside=Math.abs(rel.x)<Spatial.ux/2&&Math.abs(rel.z)<Spatial.uy/2;
 if(inside&&p.sourceFrame===Spatial.frame){
  const el=p.node.element,doc=el.ownerDocument;LMNative.restore(el);const r=el.getBoundingClientRect(),cx=rel.x/Spatial.scale+Spatial.vw/2,cy=rel.z/Spatial.scale+Spatial.vh/2;
  // Same-parent flow sockets produce a genuine DOM reorder. Otherwise the
  // LDraw placement is an independent CSS translate on the same DOM node.
  let target=doc.elementFromPoint(cx,cy);while(target&&target.parentElement!==el.parentElement)target=target.parentElement;
  const style=doc.defaultView.getComputedStyle(el.parentElement),flow=['flex','inline-flex','grid','inline-grid'].includes(style.display)||/^(UL|OL|TBODY)$/.test(el.parentElement.tagName);
  let snap=false;if(flow&&target&&target!==el&&LMNative.safe(target)){const tr=target.getBoundingClientRect(),horizontal=style.flexDirection?.startsWith('row')||style.display.includes('grid');snap=LMNative.reorder(el,target,horizontal?cx<tr.left+tr.width/2:cy<tr.top+tr.height/2)}
  if(!snap)LMNative.place(el,{x:cx-r.width/2,y:cy-r.height/2});
  lm5RemoveToken(p);Spatial.measuredDoc=null;lm3Build(true);lm3SaveSoon();say(snap?'Native HTML reordered · state retained':'Live element placed · native behavior retained',1800);sound('snap');return
 }
 if(inside){p.zone='page';p.targetURL=lm5Current();p.rx=rel.x;p.rz=rel.z;lm5PinSize(p,true);p.y=Spatial.plane+.025}
 else {p.zone='rack';p.targetURL='';lm5PinSize(p);p.y=.45}
 lm3Build(true);lm3SaveSoon();sound('snap')
}
lmMove=function(d,pos){let p=d.lm;if(!p.pinned)return;if(!p.dragging){p.dragging=true;LMNative.park(p.node.element);p._portalSig=''}const q=C.plane(pos.x,pos.y,d.y+p.h);p.x=q.x+d.offset.x;p.z=q.z+d.offset.z;p.y=Math.max(d.y,Spatial.plane)+.65;lmUpdateRow(p)};
lmDrop=function(d){lm5Drop(d.lm)};
function lm5PinAt(el,frame){return Spatial.pins.find(p=>p.sourceFrame===frame&&(p.node.element===el||p.node.element?.contains(el)))}
lm3Bind=function(frame){
 let doc;try{doc=frame.contentDocument;if(!doc?.body||Spatial.bound.has(doc))return}catch{return}Spatial.bound.add(doc);LMNative.mount(doc);LMNative.replay(doc);
 const held=e=>{const h=Spatial.hold;return h&&h.id===e.pointerId&&h.frame===frame?h:null};
 const lift=(h,e)=>{
  if(Spatial.hold!==h||!LM.active||h.cut)return false;
  clearTimeout(h.timer);h.pin=h.pinned||lm3Cut(h.el,frame);if(!h.pin)return false;h.cut=true;Live5.grip=false;h.pin.dragging=true;
  try{h.capture.setPointerCapture(h.id)}catch{}LMNative.park(h.el);h.pin._portalSig='';
  doc.documentElement.style.cursor='grabbing';Spatial.suppressClick=performance.now()+900;sound('tick');draw=true;return true
 };
 doc.addEventListener('pointerdown',e=>{
  if(!LM.active||e.button!==0||e.isPrimary===false||e.ctrlKey||e.metaKey)return;
  let pinned=lm5PinAt(e.target,frame);if(frame!==Spatial.frame&&!pinned)return;
  let el=pinned?.node.element||lm3Candidate(e.target,doc);if(e.shiftKey&&!pinned)el=e.target.closest?.('article,figure,section,details,li,[role=group],.card')||el;if(!LMNative.safe(el))return;
  if(!pinned&&!Live5.grip&&!e.altKey&&el.matches('input,textarea,select,[contenteditable=true],canvas,iframe,video'))return;
  const h={frame,el,pinned,id:e.pointerId,x:e.clientX,y:e.clientY,cut:false,dragged:false,at:performance.now(),lastX:e.clientX,lastY:e.clientY,capture:e.target,instantDrag:!!pinned&&(pinned.kind==='gate'||el.matches('button,a,[role=button]')||Live5.grip||e.altKey)};Spatial.hold=h;
  // A pocket's live button still taps normally, but a direct drag of that
  // physical piece should begin as soon as it passes the drag threshold.
  if(h.instantDrag)try{h.capture.setPointerCapture(h.id)}catch{}
  h.timer=setTimeout(()=>lift(h,e),e.altKey||Live5.grip?0:520)
 },true);
 doc.addEventListener('pointermove',e=>{const h=held(e);if(!h)return;h.lastX=e.clientX;h.lastY=e.clientY;const dis=Math.hypot(e.clientX-h.x,e.clientY-h.y);
  if(!h.cut&&dis>8&&h.instantDrag)lift(h,e);
  if(!h.cut&&dis>12){clearTimeout(h.timer);Spatial.hold=null;return}
  if(h.cut&&dis>7){h.dragged=true;e.preventDefault();let g=lm5Project(frame,e.clientX,e.clientY),q=C.plane(g.x,g.y,Spatial.plane);h.pin.x=q.x;h.pin.z=q.z;h.pin.y=Spatial.plane+.65;lmUpdateRow(h.pin)}
 },true);
 const end=e=>{const h=held(e);if(!h)return;clearTimeout(h.timer);Spatial.hold=null;doc.documentElement.style.cursor='';if(!h.cut)return;
  e.preventDefault();e.stopImmediatePropagation();Spatial.suppressClick=performance.now()+700;h.pin.dragging=false;
  if(h.dragged&&e.type!=='pointercancel')lm5Drop(h.pin);else{h.pin.zone='rack';h.pin.targetURL='';lm3Build(true);lm3SaveSoon();say('Live piece stored. Pull it back onto any page.',2200)}
 };
 doc.addEventListener('pointerup',end,true);doc.addEventListener('pointercancel',end,true);
 doc.addEventListener('contextmenu',e=>{if(Spatial.hold?.frame===frame||performance.now()<(Spatial.suppressClick||0))e.preventDefault()},true);
 doc.addEventListener('click',e=>{if(performance.now()<(Spatial.suppressClick||0)){e.preventDefault();e.stopImmediatePropagation()}},true);
 doc.addEventListener('click',e=>{
  if(!LM.active||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;const a=e.target.closest?.('a[href]');if(!a||a.hasAttribute('download'))return;
  const u=lm3LocalURL(a.href,doc.baseURI),current=lm3LocalURL(lm3FrameURL(frame));if(!u)return;
  if(current&&u.origin===current.origin&&u.pathname===current.pathname&&u.search===current.search&&u.hash)return;
  if(u.origin!==location.origin){if(!a.target){e.preventDefault();window.open(u.href,'_blank','noopener')}return}
  if(u.pathname!==location.pathname&&(!a.target||['_self','_blank','_parent','_top'].includes(a.target))){e.preventDefault();lm3Navigate(u.href)}
 },false)
};
function lm5PortalFrames(){
 const b=Spatial.box,active=Spatial.frame;if(!b||!active)return;const pageW=Spatial.ux,pageD=Spatial.uy;
 // Active browsing surface is the original viewport, not a screenshot.
 lm5ShowFrame(active,2);lm5Transform(active,b.x,b.z,pageW,pageD,Spatial.plane,Spatial.vw,Spatial.vh);active.style.clipPath='none';
 const visible=Spatial.pins.filter(p=>!p.disposed&&!p.dragging&&p.sourceFrame!==active&&p.node.element?.isConnected);
 const left=b.x-pageW/2,right=b.x+pageW/2+Spatial.rackWidth+3,top=b.z-pageD/2;
 const bottom=Math.max(b.z+pageD/2,...visible.map(p=>p.z+p.d/2+.3)),cw=right-left,cd=bottom-top;
 for(const f of Spatial.frames){if(f===active)continue;
  // A captured pointer's coordinates are in this realm. Do not change the
  // realm's affine transform or clipping until the captured drag ends.
  if(Spatial.hold?.frame===f&&Spatial.hold.cut)continue;
  let pins=visible.filter(p=>p.sourceFrame===f);if(!pins.length){if(f.classList.contains('lm-page-active'))lm5HideFrame(f);continue}
  const fw=f._lm5W||Spatial.vw,fh=f._lm5H||Spatial.vh;lm5ShowFrame(f,4);lm5Transform(f,(left+right)/2,(top+bottom)/2,cw,cd,Spatial.plane+.05,fw,fh);
  let boxes=[];for(const p of pins){let a={x:(p.x-p.w/2-left)/cw*fw,y:(p.z-p.d/2-top)/cd*fh,w:p.w/cw*fw,h:p.d/cd*fh},sig=Object.values(a).map(v=>v.toFixed(2)).join('/');
    if(p._portalSig!==sig){if(LMNative.portal(p.node.element,a))p._portalSig=sig}
    // Clip the owning document to the physical piece. Native hover, focus and
    // pointer input go to the original element and original event path.
    if(p._portalSig===sig)boxes.push([a.x,a.y,a.x+a.w,a.y+a.h])
  }
  if(boxes.length){const path=boxes.map(q=>'M'+q[0].toFixed(2)+' '+q[1].toFixed(2)+'H'+q[2].toFixed(2)+'V'+q[3].toFixed(2)+'H'+q[0].toFixed(2)+'Z').join(' '),clip='path("'+path+'")';if(f.style.clipPath!==clip)f.style.clipPath=clip}else lm5HideFrame(f)
 }
}
lmVisualTick=function(t){if(!LM.active||!Spatial.box)return;if(drag?.kind!=='lm'&&!Spatial.hold)for(let p of Spatial.pins)if(p.dragging){p.dragging=false;lm3Build(true)}lm5PortalFrames();lm2Tick(t)};
const lm5PriorActivate=lmActivate;
lmActivate=function(b,p){if(!b||!LM.active)return;
 if(b.node?.kind==='gate'){
  if(b.node.id==='grip'){Live5.grip=!Live5.grip;say(Live5.grip?'Grip ready · hold a canvas, game or field':'Grip released · normal input',2200);sound('tick');return}
  if(b.node.id==='undo'){try{if(LMNative.undo(Spatial.frame.contentDocument)){Spatial.measuredDoc=null;lm3Build(true);say('Last native placement undone',1700)}else say('No native placement to undo',1600)}catch{}return}
  if(b.node.id==='ldraw'){try{LMNative.exportFile(Spatial.frame.contentDocument);say('LDraw exported · native node addresses',1800)}catch{}return}
  if(b.node.id==='loadld'){Live5.editFile.click();return}
  return lm5PriorActivate(b,p)
 }
 if(b.pinned){
   // Pulling a parked token back to its own document uses the real live node.
   // A tap is a spatial pickup, NOT a synthetic click on a hidden control.
   if(b._displayZone==='rack'){b.x=Spatial.box.x;b.z=Spatial.box.z;lm5Drop(b)}return
 }
};
lm3Save=function(){try{let a=Spatial.pins.filter(p=>!p.disposed&&LMNative.safe(p.node.element)).map(p=>({address:p.address,sourceURL:p.sourceURL,zone:p.zone,targetURL:p.targetURL,rx:p.rx,rz:p.rz}));localStorage.setItem(Live5.savedKey,JSON.stringify(a))}catch{}};
function lm5RestorePocket(){if(Live5.loadedSaved||!LM.active||!Spatial.frame)return;Live5.loadedSaved=true;let saved;try{saved=JSON.parse(localStorage.getItem(Live5.savedKey)||'[]')}catch{return}if(!Array.isArray(saved))return;
 for(const r of saved.slice(0,Spatial.limit)){const u=lm3LocalURL(r.sourceURL);if(!u||u.origin!==location.origin||u.pathname===location.pathname)continue;
  let f=Spatial.frames.find(v=>lm5URL(v)===lm5URLFrom(u.href))||lm5MakeFrame(u.href,false);
  function revive(){try{const d=f.contentDocument,el=d.querySelector(r.address.selector);if(!LMNative.safe(el)||el.tagName.toLowerCase()!==r.address.tag||Spatial.pins.some(p=>p.node.element===el))return;const p=lm5Token(el,f);Object.assign(p,{zone:r.zone==='page'?'page':'rack',targetURL:r.targetURL,rx:+r.rx||0,rz:+r.rz||0});LMNative.park(el);if(LM.active)lm3Build(true)}catch{}}
  try{if(f.contentWindow.location.protocol==='about:')f.addEventListener('load',revive,{once:true});else revive()}catch{}
 }
}
window.addEventListener('pagehide',()=>lm3Save());
Live5.editFile=document.createElement('input');Live5.editFile.type='file';Live5.editFile.accept='.ldr,.mpd,.txt';Live5.editFile.hidden=true;document.body.append(Live5.editFile);
Live5.editFile.addEventListener('change',async()=>{try{const file=Live5.editFile.files[0];if(!file||file.size>3000000||!Spatial.frame)return;const r=LMNative.applyLDraw(Spatial.frame.contentDocument,await file.text());Spatial.measuredDoc=null;lm3Build(true);say(r.moved+' native elements moved by LDraw',2500)}catch{say('Could not apply LDraw to this document',2000)}finally{Live5.editFile.value=''}});
const lm5OriginalReturn=lm3Return;
lm3Return=lmReturn=function(){for(const f of Spatial.frames)lm5HideFrame(f);return lm5OriginalReturn()};
const lm5open=lm3Open;
lmOpen=function(a,stop){lm5open(a,stop);if(LM.active)say('Hold to lift · drag to rearrange · tap to operate',3800)};
