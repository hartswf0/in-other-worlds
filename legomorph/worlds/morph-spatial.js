// LegoMorph LM/3 - assembled/loose matter. Native layout is authoritative.
// A live source is the flush face of a physical page; cutting a piece removes
// just its footprint from that face, while its originating DOM stays alive.
const Spatial={frame:null,frames:[],pins:[],serial:0,history:[],hold:null,bed:[],box:null,base:null,ux:32,uy:20,vw:720,vh:900,scale:1/22.5,plane:.86,at:0,lastClip:'',lastURL:'',bound:new WeakSet(),rackWidth:12,limit:30};
const lm3SavedKey='legomorph-spatial-materials-3';
function lm3FrameURL(f=Spatial.frame){try{return f?.contentWindow.location.href||f?.src||''}catch{return f?.src||''}}
function lm3LocalURL(raw,base=location.href){try{let u=new URL(raw,base);return /^(https?:)$/.test(u.protocol)?u:null}catch{return null}}
function lm3FrameHasPieces(f){return Spatial.pins.some(p=>p.sourceFrame===f)}
function lm3Park(f){
 if(!f)return;f.classList.remove('lm-page-active');f.setAttribute('aria-hidden','true');f.removeAttribute('id');f.style.transform='none';f.style.clipPath='none';
 if(!lm3FrameHasPieces(f)){f.remove();Spatial.frames=Spatial.frames.filter(a=>a!==f)}
}
function lm3Viewport(){
 // Preserve the actual responsive layout for this operator's viewport.
 const vw=Math.max(320,Math.round(W)),vh=Math.max(360,Math.round(V));
 Spatial.vw=vw;Spatial.vh=vh;Spatial.ux=32;Spatial.scale=32/vw;Spatial.uy=vh*Spatial.scale;
}
function lm3SourceFrame(url,existing=null){
 const prior=Spatial.frame;if(prior&&prior!==existing)lm3Park(prior);
 const f=existing||document.createElement('iframe');Spatial.frame=f;f.id='lm-source';f.className='lm-page-frame lm-page-active';f.title='Live spatial document';f.removeAttribute('aria-hidden');
 f.setAttribute('sandbox','allow-scripts allow-forms allow-same-origin allow-presentation allow-downloads allow-popups allow-pointer-lock allow-modals');
 f.setAttribute('allow','autoplay; fullscreen; encrypted-media; picture-in-picture');f.setAttribute('allowfullscreen','');
 f.style.width=Spatial.vw+'px';f.style.height=Spatial.vh+'px';f.style.opacity='1';
 if(!existing){Spatial.frames.push(f);stage.append(f);f.addEventListener('load',()=>{if(Spatial.frame!==f||!LM.active)return;LM.loading=false;Spatial.measuredDoc=null;LM.source.url=lm3FrameURL(f)||url;lm3Bind(f);lm3Build(true);draw=true});f.src=url}
 else {lm3Bind(f);lm3Build(true)}
 Spatial.lastClip='';Spatial.lastURL=url;
 return f
}
function lm3Row(p){return {x:p.x,z:p.z,y:p.y/.4,r:0,c:15,geo:p.geo,ref:{id:p.id,lm:p,n:'3003',x:p.x,z:p.z,y:p.y/.4,r:0},morph:p}}
function lm3RefillRows(){LM.rows=LM.parts.map(lm3Row);stampId++;draw=cacheDirty=true}
function lm3FreeBed(){
 for(let b of LM.parts){if(b.pinned)continue;b.disposed=true;b.native?.remove();b.mat?.dispose();b.tex?.dispose()}
 LM.parts=[];LM.rows=[];Spatial.bed=[];
}
function lm3Plate(id,x,z,w,d,h,y,color,kind='foundation'){
 let p={id:'lm3:'+id,kind:'foundation',color,w,d,h,x,z,y,geo:lmGeo(w,d,h,color,kind)};LM.parts.push(p);return p
}
function lm3Gate(id,label,x,z,w,d,color){
 const node=lmGate(id,label,color),o=lmDims(node,w),p={...o,d,h:.62,id:'lm3:'+id,node,kind:'gate',color,x,z,y:.47};p.geo=lmGeo(w,d,p.h,color,'gate');lmPrint(p);LM.parts.push(p);return p
}
function lm3LayoutPins(){
 let x=Spatial.box.x+Spatial.ux/2+Spatial.rackWidth/2+2.4,at=Spatial.box.z-Spatial.uy/2+8.1;
 for(let p of Spatial.pins){
  if(p.zone==='page'){
   p.x=Spatial.box.x+p.rx;p.z=Spatial.box.z+p.rz;p.y=Spatial.plane+.02;
  }else{
   p.zone='rack';p.x=x;p.z=at+p.d/2;p.y=.45;at+=p.d+.7
  }
  p.baseX=p.x;p.baseZ=p.z;LM.parts.push(p)
 }
 return Math.max(Spatial.uy,at-(Spatial.box.z-Spatial.uy/2)+1)
}
function lm3Study(){
 let doc;try{doc=Spatial.frame?.contentDocument;if(!doc?.body)return null}catch{return null}
 if(Spatial.measuredDoc===doc&&Spatial.measuredIR)return Spatial.measuredIR;try{Spatial.measuredDoc=doc;let ir=LegoMorphLanguage.compile(doc);ir.interactions={links:doc.querySelectorAll('a[href]').length,disclosures:doc.querySelectorAll('details').length,menus:doc.querySelectorAll('[role=menu],[aria-expanded],dialog').length,fields:doc.querySelectorAll('input,textarea,select').length,canvases:doc.querySelectorAll('canvas').length,video:doc.querySelectorAll('video').length,embedded:doc.querySelectorAll('iframe').length,animations:doc.getAnimations?.().length||0};return Spatial.measuredIR=ir}catch{return null}
}
function lm3MakeBed(ir){
 if(!ir)return;
 const f=Spatial.frame;let sx=0,sy=0;try{sx=f.contentWindow.scrollX;sy=f.contentWindow.scrollY}catch{}
 let count=0;
 for(const n of ir.parts){
   if(count>=110)break;let r=n.rect,x=Math.max(0,r.x-sx),z=Math.max(0,r.y-sy),right=Math.min(Spatial.vw,r.x-sx+r.w),bottom=Math.min(Spatial.vh,r.y-sy+r.h);
   if(right-x<3||bottom-z<3)continue;
   let w=(right-x)*Spatial.scale,d=(bottom-z)*Spatial.scale;if(w<.2||d<.2)continue;
   // Exact measured rectangles are brick footprints. No invented row gaps.
   let b=lm3Plate('piece-'+count++,Spatial.box.x-Spatial.ux/2+(x+(right-x)/2)*Spatial.scale,Spatial.box.z-Spatial.uy/2+(z+(bottom-z)/2)*Spatial.scale,w,d,.33,.42,n.material||'#d4cec3','underside');
   b.element=n.element;b.sourceNode=n;Spatial.bed.push(b)
 }
}
function lm3Build(keepCamera=false){
 if(!LM.active)return;lm3FreeBed();
 const u=Spatial.ux,d=Spatial.uy,anchor=LM.source.anchor||{x:0,z:0};
 if(!Spatial.box){let dx=anchor.x,dz=anchor.z,len=Math.hypot(dx,dz);if(len<30){dx=0;dz=1;len=1}
  Spatial.box={x:Math.round(anchor.x+dx/len*(110+d*.65)),z:Math.round(anchor.z+dz/len*(110+d*.65))};
  for(let i=0;i<10&&archipelago.some(a=>Math.abs(Spatial.box.x-a.x)<a.u+u/2+20&&Math.abs(Spatial.box.z-a.z)<a.v+d/2+9);i++){Spatial.box.x+=Math.round(dx/len*35);Spatial.box.z+=Math.round(dz/len*35)}
 }
 const {x,z}=Spatial.box,ir=lm3Study();LM.ir=ir;LM.origin={x,z};let color=ir?.rootPaint?.material||'#d3cbb9';
 lm3Plate('hull',x,z,u+3,d+3,.72,-.83,'#c69f6e','underside');
 lm3Plate('bed',x,z,u+1.6,d+1.6,.52,-.05,color,'foundation');
 // The true browser face lies flush on the solid material. A cut exposes the
 // molded bed, without adding any artificial spacing between source elements.
 lm3MakeBed(ir);
 const rackX=x+u/2+Spatial.rackWidth/2+2.4,top=z-d/2;
 const rackDepth=Math.max(d,Spatial.pins.filter(p=>p.zone!=='page').reduce((a,p)=>a+p.d+.7,9));
 lm3Plate('dock',rackX,top+rackDepth/2,Spatial.rackWidth+1.2,rackDepth+.9,.5,-.05,'#607f69','foundation');
 lm3Gate('return','Elsewhere',rackX,top+1.35,Spatial.rackWidth,2.6,'#26665a');
 lm3Gate('back','Back',rackX-3.1,top+3.8,5.7,2.15,'#294852');
 lm3Gate('nextpage','Next',rackX+3.1,top+3.8,5.7,2.15,'#294852');
 lm3Gate('forge','LDraw',rackX,top+6.15,Spatial.rackWidth,2.15,'#ae782f');
 lm3LayoutPins();lm3RefillRows();Spatial.lastClip='';
 if(!keepCamera){cam.cx=x+(W<V?2:6);cam.cz=z;cam.cy=.25;cam.yaw=.015;cam.pitch=1.26;cam.s=Math.min(W/(W<V?38:50),V/(d+4));islandView=-1;focus=null;syncCam()}
}
function lm3Open(a,stop){
 if(!a||!stop)return;let url=lm3LocalURL(stop.url);if(!url)return;
 const adapter=LDrawMorph.route(url.href);if(adapter){lm3Save();location.assign(adapter);return}
 if(url.origin!==location.origin||url.pathname===location.pathname){window.open(url.href,'_blank','noopener');return}
 const prior=LM.active&&LM.returnCam?LM.returnCam:{...cam};closeThings();LM.active=true;LM.returnCam=prior;LM.token++;
 const stops=pStops(a);LM.source={title:pTitle(a),url:url.href,anchor:{x:a.x,z:a.z},id:a.id,repo:a.repo,route:a.route,stops,stopIndex:Math.max(0,stops.findIndex(s=>s.url===stop.url))};
 LM.loading=true;Spatial.history=[];Spatial.box=null;Spatial.hold=null;lm3Viewport();
 lm3SourceFrame(url.href);lm3Build(false);
 say('Hold any piece to lift it. Drag docked pieces into a page.',3600)
}
function lm3Navigate(url,{record=true}={}){
 const u=lm3LocalURL(url,lm3FrameURL());if(!u)return;
 const adapter=LDrawMorph.route(u.href);if(adapter){lm3Save();location.assign(adapter);return}
 if(u.origin!==location.origin||u.pathname===location.pathname){window.open(u.href,'_blank','noopener');return}
 const old=Spatial.frame,oldURL=lm3FrameURL(old);
 if(record)Spatial.history.push({url:oldURL,frame:lm3FrameHasPieces(old)?old:null});
 LM.source.url=u.href;LM.loading=true;lm3SourceFrame(u.href);Spatial.lastClip='';draw=true;
}
function lm3Back(){
 const h=Spatial.history.pop();if(h){if(h.frame?.isConnected){lm3SourceFrame(h.url,h.frame);LM.source.url=h.url}else lm3Navigate(h.url,{record:false});return}
 try{Spatial.frame.contentWindow.history.back()}catch{}
}
function lm3Return(){
 if(!LM.active)return;LM.active=false;LM.token++;Spatial.hold=null;lm3Park(Spatial.frame);Spatial.frame=null;Spatial.box=null;
 for(const p of Spatial.pins){p.native?.remove();p.native=null}
 lm3FreeBed();lm3Save();if(LM.returnCam)Object.assign(cam,LM.returnCam);islandView=-1;focus=null;syncCam();actions();draw=true
}
function lm3Candidate(target,doc){
 if(!target||target===doc.body||target===doc.documentElement)return null;
 const interactive=target.closest?.('a[href],button,input,textarea,select,summary,[role="button"],[role="tab"],[role="menuitem"],[contenteditable="true"],[onclick]');
 let el=interactive||target.closest?.('img,video,canvas,svg,iframe,audio')||target.closest?.('h1,h2,h3,h4,h5,h6,p,li,blockquote,pre,figure,dt,dd,td,th,label')||target;
 if(!el||el===doc.body||el===doc.documentElement)return null;
 const r=el.getBoundingClientRect();if(r.width<6||r.height<5)return null;
 // Do not retain credentials or editable form data.
 if(el.matches?.('input[type=password],input[autocomplete*=password],input[autocomplete*=cc-]'))return null;
 return el
}
function lm3Node(el){
 const doc=el.ownerDocument,s=doc.defaultView.getComputedStyle(el),r=el.getBoundingClientRect(),tag=el.tagName.toLowerCase(),type=el.type||'';
 let kind=el.matches('a[href]')?'link':el.matches('button,summary,[role=button],[role=menuitem],[onclick]')?'button':el.matches('input,textarea,select,[contenteditable=true]')?'field':['img','video','canvas','iframe','audio'].includes(tag)?'media':tag==='svg'?'graphic':/^h[1-6]$/.test(tag)?'heading':'text';
 const node={id:'cut-'+(++Spatial.serial),tag,type,kind,text:(el.getAttribute('aria-label')||el.innerText||el.alt||el.title||'').trim().slice(0,1200),rect:{x:r.x,y:r.y,w:r.width,h:r.height},material:LMSurface.cssColor(el),style:{color:s.color,font:s.fontFamily,fontSize:s.fontSize,weight:s.fontWeight,fontStyle:s.fontStyle,objectFit:s.objectFit,objectPosition:s.objectPosition,background:s.backgroundColor,animationName:s.animationName},href:el.href||undefined,source:el.currentSrc||el.src||undefined};
 Object.defineProperty(node,'element',{value:el,enumerable:false,writable:true});return node
}
function lm3Cut(el,frame){
 if(!LM.active||frame!==Spatial.frame||Spatial.pins.length>=Spatial.limit||Spatial.pins.some(p=>p.sourceFrame===frame&&p.node.element===el))return null;
 const n=lm3Node(el),o=lmDims(n,10);
 let w=Math.max(2.8,n.rect.w*Spatial.scale),d=Math.max(1.8,n.rect.h*Spatial.scale),fit=Math.min(1,10.6/w,10/d);w*=fit;d*=fit;
 const p={...o,node:n,id:'lm3:'+n.id,pinned:true,sourceFrame:frame,sourceURL:lm3FrameURL(frame),kind:n.kind,color:n.material,w,d,h:.56,zone:'rack',y:.45,x:0,z:0};
 p.geo=lmGeo(w,d,p.h,p.color,p.kind);lmPrint(p);Spatial.pins.push(p);lm3Build(true);sound('snap');lm3SaveSoon();return p
}
function lm3Bind(frame){
 let doc;try{doc=frame.contentDocument;if(!doc?.body||Spatial.bound.has(doc))return}catch{return}
 Spatial.bound.add(doc);LDrawMorph.morphDOM(doc);
 // Preserve trusted native clicks, hover, focus, pointer movement, scroll, key
 // events, animation timelines and browser layout rather than simulating them.
 // Only a deliberate hold becomes a spatial lift.
 doc.addEventListener('pointerdown',e=>{
   if(frame!==Spatial.frame||!LM.active||e.button!==0||e.isPrimary===false||e.ctrlKey||e.metaKey)return;
   let el=lm3Candidate(e.target,doc);if(e.shiftKey)el=e.target.closest?.('article,figure,section,details,li,[role=group],.card')||el;if(!el||!e.altKey&&el.matches('input,textarea,select,[contenteditable=true],canvas,iframe'))return;
   let hold={frame,el,id:e.pointerId,x:e.clientX,y:e.clientY,cut:false};Spatial.hold=hold;
   hold.timer=setTimeout(()=>{if(Spatial.hold!==hold||Spatial.frame!==frame)return;hold.pin=lm3Cut(el,frame);hold.cut=!!hold.pin;if(hold.cut){try{e.target.setPointerCapture(e.pointerId)}catch{}doc.documentElement.style.cursor='grabbing';Spatial.suppressClick=performance.now()+1100}},e.altKey?15:520);
 },true);
 doc.addEventListener('pointermove',e=>{const h=Spatial.hold;if(!h||h.id!==e.pointerId||h.frame!==frame)return;let dx=e.clientX-h.x,dy=e.clientY-h.y;
   if(!h.cut&&Math.hypot(dx,dy)>11){clearTimeout(h.timer);Spatial.hold=null}
   else if(h.cut){e.preventDefault();if(e.clientX<0||e.clientX>Spatial.vw||e.clientY<0||e.clientY>Spatial.vh){h.pin.zone='page';h.pin.rx=(e.clientX-Spatial.vw/2)*Spatial.scale;h.pin.rz=(e.clientY-Spatial.vh/2)*Spatial.scale;h.pin.x=Spatial.box.x+h.pin.rx;h.pin.z=Spatial.box.z+h.pin.rz;h.pin.y=Spatial.plane+.7;lmUpdateRow(h.pin)}}},true);
 const end=e=>{const h=Spatial.hold;if(!h||h.frame!==frame||h.id!==e.pointerId)return;clearTimeout(h.timer);Spatial.hold=null;if(h.cut){e.preventDefault();e.stopImmediatePropagation();doc.documentElement.style.cursor='';Spatial.suppressClick=performance.now()+700;if(h.pin.zone==='page'){h.pin.y=Spatial.plane+.02;lmUpdateRow(h.pin)}lm3SaveSoon()}};
 doc.addEventListener('pointerup',end,true);doc.addEventListener('pointercancel',end,true);
 doc.addEventListener('contextmenu',e=>{if(Spatial.hold?.cut||performance.now()<(Spatial.suppressClick||0))e.preventDefault()},true);
 doc.addEventListener('click',e=>{if(performance.now()<(Spatial.suppressClick||0)&&frame===Spatial.frame){e.preventDefault();e.stopImmediatePropagation()}},true);
 // Let normal native handlers run first. New same-origin documents stay
 // inside this physical dock; an origin with extracted pieces is retained.
 doc.addEventListener('click',e=>{
  if(frame!==Spatial.frame||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  const a=e.target.closest?.('a[href]');if(!a||a.hasAttribute('download'))return;
  const u=lm3LocalURL(a.href,doc.baseURI);if(!u)return;
  let current=lm3LocalURL(lm3FrameURL(frame));if(current&&u.origin===current.origin&&u.pathname===current.pathname&&u.search===current.search&&u.hash)return;
  if(u.origin!==location.origin&&!a.target){e.preventDefault();window.open(u.href,'_blank','noopener');return}
  if(u.origin===location.origin&&u.pathname!==location.pathname&&(!a.target||['_self','_blank','_top','_parent'].includes(a.target))){e.preventDefault();lm3Navigate(u.href)}
 },false);

}
function lm3Clip(){
 if(!LM.active||!Spatial.frame||!Spatial.box)return;
 const f=Spatial.frame,w=Spatial.vw,h=Spatial.vh,holes=[];
 for(const p of Spatial.pins){
  if(p.sourceFrame===f&&p.node.element?.isConnected){try{const r=p.node.element.getBoundingClientRect();holes.push([r.left,r.top,r.right,r.bottom])}catch{}}
  if(p.zone==='page'){let x=(p.x-Spatial.box.x)/Spatial.scale+w/2,z=(p.z-Spatial.box.z)/Spatial.scale+h/2;holes.push([x-p.w/(2*Spatial.scale),z-p.d/(2*Spatial.scale),x+p.w/(2*Spatial.scale),z+p.d/(2*Spatial.scale)])}
 }
 // Avoid the even-odd rule restoring overlapping cutouts; merge overlaps.
 let clipped=holes.map(([x,y,r,b])=>[Math.max(0,x),Math.max(0,y),Math.min(w,r),Math.min(h,b)]).filter(q=>q[2]-q[0]>1&&q[3]-q[1]>1);
 for(let i=0;i<clipped.length;i++)for(let j=i+1;j<clipped.length;){let a=clipped[i],b=clipped[j];if(a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1]){clipped[i]=a=[Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.max(a[2],b[2]),Math.max(a[3],b[3])];clipped.splice(j,1)}else j++}
 const s=clipped.length?'path(evenodd, "M0 0H'+w+'V'+h+'H0Z '+clipped.map(q=>'M'+q[0].toFixed(1)+' '+q[1].toFixed(1)+'H'+q[2].toFixed(1)+'V'+q[3].toFixed(1)+'H'+q[0].toFixed(1)+'Z').join(' ')+'")':'none';
 if(s!==Spatial.lastClip){f.style.clipPath=s;Spatial.lastClip=s}
}
const lm2Tick=lmVisualTick;
lmVisualTick=function(t){
 if(!LM.active||!Spatial.box)return;
 const f=Spatial.frame,b=Spatial.box;if(f){
  const y=Spatial.plane,ww=Spatial.ux/2,dd=Spatial.uy/2,a=C.project(b.x-ww,y,b.z-dd),q=C.project(b.x+ww,y,b.z-dd),r=C.project(b.x-ww,y,b.z+dd);
  f.style.transform='matrix('+[(q.x-a.x)/Spatial.vw,(q.y-a.y)/Spatial.vw,(r.x-a.x)/Spatial.vh,(r.y-a.y)/Spatial.vh,a.x,a.y].join(',')+')';
  lm3Clip();
 }
 lm2Tick(t);
 if(t-(Spatial.animateAt||0)>140){
  Spatial.animateAt=t;let a=Spatial.pins.filter(p=>!p.disposed&&!p.repainting&&p.node.kind!=='media'&&p.node.element?.isConnected&&p.node.element.getAnimations?.({subtree:true}).some(v=>v.playState==='running'));
  if(a.length){const p=a[(Spatial.animateCursor=(Spatial.animateCursor||0)+1)%a.length];p.repainting=true;LMSurface.submit(async()=>{try{let q=await LMSurface.bake(p.node,p.print,()=>!p.disposed&&LM.active);if(q.kind==='texture'){p.tex.needsUpdate=true;draw=true}}finally{p.repainting=false}})}
 }
};
lmOpen=lm3Open;lmReturn=lm3Return;
lmCompile=function(){if(LM.active)lm3Build(true)};
lmBuild=function(){if(LM.active)lm3Build(true)};
lmDisposeParts=function(){lm3FreeBed()};
const lm2Activate=lmActivate;
lmActivate=function(b,p){
 if(!b||!LM.active)return;
 if(b.node.kind==='gate'){
  if(b.node.id==='return')return lm3Return();
  if(b.node.id==='back')return lm3Back();
  if(b.node.id==='forge'){try{const doc=Spatial.frame.contentDocument,assembly=LDrawMorph.fromDocument(doc).slice(0,120);let content=JSON.stringify(assembly);if(content.length>2800000){for(const r of assembly)if(r.paint?.media?.startsWith('data:'))r.paint.media='';content=JSON.stringify(assembly)}sessionStorage.setItem('lm4-document-assembly',content);lm3Save();location.assign(new URL('lm-language.html?document=1',location.href).href)}catch{say('This document cannot be compiled in this browser.')}return}
  if(b.node.id==='nextpage'){let a=by(LM.source.id),s=LM.source.stops[(LM.source.stopIndex+1)%LM.source.stops.length];if(a&&s){LM.source.stopIndex=(LM.source.stopIndex+1)%LM.source.stops.length;lm3Navigate(s.url)}return}
 }
 if(!b.pinned)return;
 if(b.node.kind==='link'&&b.node.href){lm3Navigate(b.node.href);return}
 // Retained DOM controls use their original event wiring.
 if(b.node.element?.isConnected){lm2Activate(b,p);if(b.node.kind!=='media')setTimeout(()=>lm3Refresh(b),200)}
 else if(b.sourceURL)lm3Navigate(b.sourceURL)
};
function lm3Refresh(p){
 if(!p.node.element?.isConnected||p.disposed)return;
 if(p.node.kind==='media'&&p.node.tag==='video')return;
 LMSurface.submit(async()=>{let r=await LMSurface.bake(p.node,p.print,()=>!p.disposed);if(r.kind==='texture'){p.tex.needsUpdate=true;draw=true;lm3SaveSoon()}})
}
lmMove=function(d,p){let b=d.lm;if(!b.pinned)return;let q=C.plane(p.x,p.y,d.y+b.h);b.x=q.x+d.offset.x;b.z=q.z+d.offset.z;b.y=Math.max(d.y,Spatial.plane)+.65;lmUpdateRow(b)};
lmDrop=function(d){
 const b=d.lm;if(!b.pinned)return;
 let rel={x:b.x-Spatial.box.x,z:b.z-Spatial.box.z};
 if(Math.abs(rel.x)<Spatial.ux/2&&Math.abs(rel.z)<Spatial.uy/2){
  // Return a piece to its original socket to reassemble the native page.
  if(b.sourceFrame===Spatial.frame&&b.node.element?.isConnected){
   const r=b.node.element.getBoundingClientRect(),ex=(r.x+r.width/2-Spatial.vw/2)*Spatial.scale,ez=(r.y+r.height/2-Spatial.vh/2)*Spatial.scale;
   if(Math.abs(rel.x-ex)<Math.max(.75,b.w*.3)&&Math.abs(rel.z-ez)<Math.max(.6,b.d*.3)){b.disposed=true;b.native?.remove();b.mat?.dispose();b.tex?.dispose();Spatial.pins=Spatial.pins.filter(p=>p!==b);lm3Build(true);lm3SaveSoon();sound('snap');return}
  }
  b.zone='page';b.rx=rel.x;b.rz=rel.z;b.y=Spatial.plane+.02;
 }else {b.zone='rack';b.y=.45}
 lm3Build(true);lm3SaveSoon();sound('snap')
};
function lm3Save(){
 try{let data=[];for(const p of Spatial.pins){if(p.node.kind==='field'||p.node.type==='password'||p.node.element?.querySelector?.('input,textarea,[contenteditable=true]'))continue;let image='';try{image=p.print.toDataURL('image/webp',.68);if(image.length>350000)image=''}catch{}
  let {value,checked,...n}=p.node;data.push({node:n,w:p.w,d:p.d,color:p.color,sourceURL:p.sourceURL,zone:p.zone,rx:p.rx,rz:p.rz,image})}
  while(JSON.stringify(data).length>4200000){let q=data.find(x=>x.image);if(q)q.image='';else data.pop()}localStorage.setItem(lm3SavedKey,JSON.stringify(data))
 }catch{}
}
let lm3SaveTimer=0;function lm3SaveSoon(){clearTimeout(lm3SaveTimer);lm3SaveTimer=setTimeout(lm3Save,550)}
function lm3Restore(){
 try{let data=JSON.parse(localStorage.getItem(lm3SavedKey)||'[]');if(!Array.isArray(data))return;
  for(const r of data.slice(0,Spatial.limit)){if(!r.node||!r.sourceURL||!Number.isFinite(r.w)||!Number.isFinite(r.d))continue;
   const n={...r.node,id:'restored-'+(++Spatial.serial)},o=lmDims(n,r.w),p={...o,node:n,id:'lm3:'+n.id,pinned:true,sourceFrame:null,sourceURL:r.sourceURL,w:r.w,d:r.d,h:.56,kind:n.kind,color:r.color,zone:r.zone==='page'?'page':'rack',rx:+r.rx||0,rz:+r.rz||0};
   p.geo=lmGeo(p.w,p.d,p.h,p.color,p.kind);lmPrint(p);if(r.image){let im=new Image();im.onload=()=>{if(p.disposed)return;let c=p.print.getContext('2d');c.clearRect(0,0,p.print.width,p.print.height);c.drawImage(im,0,0,p.print.width,p.print.height);p.tex.needsUpdate=true;draw=true};im.src=r.image}Spatial.pins.push(p)
  }
 }catch{}
}
lm3Restore();window.addEventListener('pagehide',lm3Save);

let lm3ResizeTimer;window.addEventListener('resize',()=>{clearTimeout(lm3ResizeTimer);lm3ResizeTimer=setTimeout(()=>{if(!LM.active||!Spatial.frame)return;try{if(Spatial.frame.contentDocument.activeElement?.matches('input,textarea,[contenteditable=true]'))return}catch{}const oldW=Spatial.vw,oldH=Spatial.vh;lm3Viewport();if(Math.abs(oldW-Spatial.vw)<2&&Math.abs(oldH-Spatial.vh)<2)return;Spatial.frame.style.width=Spatial.vw+'px';Spatial.frame.style.height=Spatial.vh+'px';Spatial.measuredDoc=null;lm3Build(false)},220)});
