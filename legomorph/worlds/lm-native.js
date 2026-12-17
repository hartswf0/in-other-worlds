/* LM/5: HTML <-> LDraw. A part owns a reference to a real DOM Element.
   No screenshots, cloned controls, synthetic clicks or reconstructed game logic. */
(function(global){
'use strict';
const P=20/28, ledgerKey='lm5-native-placements-v1', contexts=new WeakMap(), sourceNodes=new WeakMap(), original=new WeakMap();
const PROPS=['translate','scale','rotate','transform-origin','position','left','top','right','bottom','width','height','max-width','max-height','min-width','min-height','margin','box-sizing','z-index','visibility','pointer-events','outline','outline-offset','box-shadow','border','background-color','color','padding','overflow','display','inset','--lm-dx','--lm-dz','--lm-color','--lm-scale-x','--lm-scale-z','--lm-angle'];
const MAX=200, pos=(n)=>Math.max(-1e5,Math.min(1e5,Number(n)||0));
function url(d){try{const u=new URL(d.location.href);u.hash='';return u.href}catch{return ''}}
function esc(s){return global.CSS?.escape?global.CSS.escape(s):String(s).replace(/[^\w-]/g,c=>'\\'+c)}
function selector(e){if(e.id){const id='#'+esc(e.id);try{if(e.ownerDocument.querySelectorAll(id).length===1)return id}catch{}}
 let a=[];while(e?.parentElement&&e.tagName!=='BODY'){let k=1,prev=e;while(prev=prev.previousElementSibling)if(prev.tagName===e.tagName)k++;a.unshift(e.tagName.toLowerCase()+':nth-of-type('+k+')');e=e.parentElement}return 'body > '+a.join(' > ')}
function key(e){if(!sourceNodes.has(e))sourceNodes.set(e,{source:url(e.ownerDocument),selector:selector(e),tag:e.tagName.toLowerCase()});return sourceNodes.get(e)}
function safe(e){return !!e?.isConnected&&!e.matches?.('html,body,script,style,link,meta,template,input[type=password],input[autocomplete*=password],input[autocomplete*=cc-]')&&!e.querySelector?.('input[type=password],input[autocomplete*=password],input[autocomplete*=cc-]')}
function capture(e){let s=original.get(e);if(s)return s;const vals={};for(const p of PROPS)vals[p]=[e.style.getPropertyValue(p),e.style.getPropertyPriority(p)];s={vals,pop:e.getAttribute('popover'),parent:e.parentElement,next:e.nextSibling,rect:e.getBoundingClientRect(),tag:key(e),mode:'normal'};original.set(e,s);return s}
function prop(e,k,v){e.style.setProperty(k,String(v),'important')}
function resetProps(e,{keep=true}={}){let s=original.get(e);if(!s)return;if(s.pop==null&&e.hasAttribute('data-lm5-top')){try{e.hidePopover()}catch{}e.removeAttribute('popover');e.removeAttribute('data-lm5-top')}
 for(const [k,[v,p]] of Object.entries(s.vals)){if(v)e.style.setProperty(k,v,p);else e.style.removeProperty(k)}
 if(s.pop!=null)e.setAttribute('popover',s.pop);e.removeAttribute('data-lm5-parked');e.removeAttribute('data-lm5-moving');e.removeAttribute('data-lm5-placed');s.mode='normal';if(!keep)original.delete(e)
}
function mount(d){if(!d?.body)return null;if(contexts.has(d))return contexts.get(d);let c={doc:d,source:url(d),edits:new Map(),undo:[],replaying:false,ready:false};contexts.set(d,c);return c}
function allLedger(){try{let v=JSON.parse(localStorage.getItem(ledgerKey)||'{}');return v&&typeof v==='object'?v:{}}catch{return {}}}
function save(c){if(!c||c.replaying)return;try{const db=allLedger();db[c.source]=[...c.edits.values()].slice(-MAX);const keys=Object.keys(db);if(keys.length>90)delete db[keys[0]];localStorage.setItem(ledgerKey,JSON.stringify(db))}catch{}}
function locate(d,r){if(!r?.selector||r.source!==url(d))return null;try{const e=d.querySelector(r.selector);return e&&e.tagName.toLowerCase()===r.tag&&safe(e)?e:null}catch{return null}}
function remember(e,edit,fromHistory=false){const c=mount(e.ownerDocument),k=key(e);if(!c)return;
 const prior=c.edits.get(k.selector);if(!fromHistory)c.undo.push({e,old:prior||null,parent:e.parentElement,next:e.nextSibling});c.edits.set(k.selector,{...k,...edit});save(c)}
function currentTranslate(el){const x=el.ownerDocument.defaultView.getComputedStyle(el).translate||'none';if(x==='none')return [0,0];const a=x.split(/\s+/);return [parseFloat(a[0])||0,parseFloat(a[1])||0]}
function cssPlace(e,dx,dy){prop(e,'--lm-dx',pos(dx)*P);prop(e,'--lm-dz',pos(dy)*P);prop(e,'translate','calc(var(--lm-dx) * 1.4px) calc(var(--lm-dz) * 1.4px)');e.setAttribute('data-lm-part',e.getAttribute('part')||(e.matches('button,a[href],input,select,summary,[role=button]')?'3024.dat':'3070b.dat'))}
function applyMaterial(e,m){if(!m)return;if(m.color){prop(e,'--lm-color',m.color);prop(e,m.paint==='text'?'color':'background-color','var(--lm-color)')}if(m.sx!=null&&m.sz!=null){prop(e,'--lm-scale-x',Math.max(.05,Math.min(40,m.sx)));prop(e,'--lm-scale-z',Math.max(.05,Math.min(40,m.sz)));prop(e,'scale','var(--lm-scale-x) var(--lm-scale-z)')}if(m.angle!=null){prop(e,'--lm-angle',m.angle+'deg');prop(e,'rotate','var(--lm-angle)')}}
function place(e,box,{persist=true,undo=true}={}){
 if(!safe(e))return false;const s=capture(e);resetProps(e);let win=e.ownerDocument.defaultView;if(win.getComputedStyle(e).display==='inline')prop(e,'display','inline-block');let r=e.getBoundingClientRect();let [tx,ty]=currentTranslate(e);let x=pos(box.x),y=pos(box.y);
 // Independent CSS translate preserves author transform/rotation and DOM ancestry.
 cssPlace(e,tx+x-r.left,ty+y-r.top);prop(e,'z-index','2147482000');if(win.getComputedStyle(e).position==='static')prop(e,'position','relative');
 e.setAttribute('data-lm5-placed','');s.mode='placed';
 if(persist)remember(e,{kind:'place',dx:x-r.left+tx,dy:y-r.top+ty},!undo);return true
}
function placeOffset(e,dx,dy,persist=false){if(!safe(e))return false;capture(e);resetProps(e);if(e.ownerDocument.defaultView.getComputedStyle(e).display==='inline')prop(e,'display','inline-block');cssPlace(e,dx,dy);prop(e,'z-index','2147482000');if(e.ownerDocument.defaultView.getComputedStyle(e).position==='static')prop(e,'position','relative');e.setAttribute('data-lm5-placed','');if(persist)remember(e,{kind:'place',dx:pos(dx),dy:pos(dy)});return true}
function reorder(e,target,before=true,persist=true){
 if(!safe(e)||!safe(target)||e===target||e.contains(target)||target.parentElement!==e.parentElement)return false;
 // State-preserving DOM move where supported (canvas, playback, focus, iframe).
 const parent=e.parentElement,ref=before?target:target.nextSibling;if(ref===e)return true;
 const recordKey=key(e),targetKey=key(target);capture(e);const c=mount(e.ownerDocument),prev=c.edits.get(recordKey.selector)||null;
 if(persist)c.undo.push({e,old:prev,parent,next:e.nextSibling});
 resetProps(e);if(typeof parent.moveBefore==='function')try{parent.moveBefore(e,ref)}catch{parent.insertBefore(e,ref)}else parent.insertBefore(e,ref);
 if(persist){c.edits.set(recordKey.selector,{...recordKey,kind:'reorder',target:targetKey,before});save(c)}return true
}
function park(e){if(!safe(e))return false;capture(e);resetProps(e);prop(e,'visibility','hidden');prop(e,'pointer-events','none');e.setAttribute('data-lm5-parked','');original.get(e).mode='parked';return true}
function portal(e,box){
 if(!safe(e)||!(e instanceof e.ownerDocument.defaultView.HTMLElement))return false;
 const s=capture(e);
 // Top-layer rendering (Popover API) keeps the exact Element in its parent
 // and original JS realm while escaping ancestor clipping. No adoption.
 resetProps(e);const win=e.ownerDocument.defaultView,cs=win.getComputedStyle(e),r=e.getBoundingClientRect();let w=Math.max(1,r.width),h=Math.max(1,r.height);
 const colors={background:cs.backgroundColor,color:cs.color,border:cs.border,padding:cs.padding,overflow:cs.overflow,display:cs.display,shadow:cs.boxShadow};
 if(s.pop==null&&typeof e.showPopover==='function'){e.setAttribute('popover','manual');e.setAttribute('data-lm5-top','');try{e.showPopover()}catch{e.removeAttribute('popover');e.removeAttribute('data-lm5-top')}}
 prop(e,'position','fixed');prop(e,'inset','auto');prop(e,'left',pos(box.x)+'px');prop(e,'top',pos(box.y)+'px');prop(e,'right','auto');prop(e,'bottom','auto');prop(e,'width',w+'px');prop(e,'height',h+'px');prop(e,'max-width','none');prop(e,'max-height','none');prop(e,'min-width','0');prop(e,'min-height','0');prop(e,'margin','0');prop(e,'box-sizing','border-box');prop(e,'background-color',colors.background);prop(e,'color',colors.color);prop(e,'border',colors.border);prop(e,'padding',colors.padding);prop(e,'overflow',colors.overflow);prop(e,'box-shadow',colors.shadow);prop(e,'display',colors.display==='none'?'block':colors.display==='inline'?'inline-block':colors.display);prop(e,'visibility','visible');prop(e,'pointer-events','auto');prop(e,'z-index','2147482000');prop(e,'transform-origin','0 0');prop(e,'translate','0px 0px');prop(e,'scale',Math.max(.025,box.w/w)+' '+Math.max(.025,box.h/h));e.setAttribute('data-lm5-placed','');s.mode='portal';
 // Account for transformed containing blocks if top-layer is unavailable.
 let qr=e.getBoundingClientRect();if(Math.abs(qr.left-box.x)>2||Math.abs(qr.top-box.y)>2)prop(e,'translate',(box.x-qr.left)+'px '+(box.y-qr.top)+'px');return true
}
function restore(e){resetProps(e);return true}
function undo(d){const c=mount(d),op=c?.undo.pop();if(!op||!op.e?.isConnected)return false;const e=op.e,k=key(e);resetProps(e);if(op.parent?.isConnected&&op.parent===e.parentElement){let ref=op.next?.parentNode===op.parent?op.next:null;if(ref!==e&&e.nextSibling!==ref){if(op.parent.moveBefore)try{op.parent.moveBefore(e,ref)}catch{op.parent.insertBefore(e,ref)}else op.parent.insertBefore(e,ref)}}if(op.old){c.edits.set(k.selector,op.old);if(op.old.kind==='place'){placeOffset(e,op.old.dx,op.old.dy,false);applyMaterial(e,op.old.material)}}else c.edits.delete(k.selector);save(c);return true}
function replay(d){const c=mount(d);if(!c||c.ready)return;c.ready=true;const records=allLedger()[c.source];if(!Array.isArray(records))return;c.replaying=true;
 // Resolve all original addresses BEFORE changing document order.
 const resolved=records.map(r=>({r,e:locate(d,r),target:r.target?locate(d,r.target):null}));
 for(const {r,e,target} of resolved)if(e){sourceNodes.set(e,{source:r.source,selector:r.selector,tag:r.tag});if(r.kind==='place'){placeOffset(e,r.dx,r.dy);applyMaterial(e,r.material)}else if(r.kind==='reorder'&&target)reorder(e,target,r.before,false);c.edits.set(r.selector,r)}
 c.replaying=false
}
function hex(v){const a=String(v).match(/\d+(?:\.\d+)?/g);if(!a||a.length<3)return 'D4D6D8';return a.slice(0,3).map(n=>Math.max(0,Math.min(255,+n|0)).toString(16).padStart(2,'0')).join('').toUpperCase()}
const selectorList='ldraw-brick,a[href],button,input:not([type=password]),textarea,select,summary,[role=button],[role=tab],[role=menuitem],[onclick],h1,h2,h3,h4,h5,h6,p,li,img,video,canvas,svg,iframe,audio,figure,article,section,details,table,form';
function compile(d,{visibleOnly=false}={}){const parts=[],seen=new Set();for(const e of d.querySelectorAll(selectorList)){if(!safe(e)||seen.has(e))continue;seen.add(e);const r=e.getBoundingClientRect(),s=d.defaultView.getComputedStyle(e);if(r.width<3||r.height<3||s.visibility==='hidden'||s.display==='none'||s.opacity==='0')continue;if(visibleOnly&&(r.right<0||r.bottom<0||r.left>d.defaultView.innerWidth||r.top>d.defaultView.innerHeight))continue;
  const k=key(e),kind=e.matches('a[href],button,input,select,textarea,summary,[role=button]')?'control':e.matches('canvas,video,svg,img,iframe')?'media':'surface',part=e.getAttribute('data-lm-part')||e.getAttribute('part')||(kind==='control'?'3024.dat':'3070b.dat'),bg=s.backgroundColor==='rgba(0, 0, 0, 0)'?s.color:s.backgroundColor;
  const rec={...k,kind,part,color:hex(bg),x:(r.x+r.width/2+d.defaultView.scrollX)*P,y:0,z:(r.y+r.height/2+d.defaultView.scrollY)*P,w:r.width*P,h:r.height*P,css:{display:s.display,position:s.position,background:s.backgroundColor,color:s.color,font:s.fontFamily,fontSize:s.fontSize,margin:s.margin,padding:s.padding,grid:s.gridTemplateColumns,flex:s.flexDirection,animation:s.animationName},href:e.matches('a[href]')?e.href:undefined};Object.defineProperty(rec,'element',{value:e,enumerable:false});parts.push(rec);if(parts.length>=MAX)break}
 return {version:'LM/5',source:url(d),units:'20 LDU = 28 CSS px',parts}
}
function toLDraw(d){const a=compile(d);return '0 LM/5 native document assembly\n0 !LM_SOURCE '+a.source+'\n'+a.parts.map(r=>'0 !LM_NODE '+JSON.stringify({source:r.source,selector:r.selector,tag:r.tag,kind:r.kind,w:r.w,h:r.h,color:r.color})+'\n1 0x2'+r.color+' '+[r.x,r.y,r.z,r.w/20,0,0,0,1,0,0,0,r.h/20].map(v=>Number(v.toFixed(5))).join(' ')+' '+r.part).join('\n')}
function parseLDraw(text){const out=[];let meta;for(const line of String(text).split(/\r?\n/)){if(line.startsWith('0 !LM_NODE ')){try{meta=JSON.parse(line.slice(11))}catch{meta=null};continue}let a=line.trim().split(/\s+/);if(a[0]!=='1'||!meta||a.length<15)continue;let n=a.slice(2,14).map(Number);if(n.every(Number.isFinite))out.push({...meta,originalColor:meta.color,color:a[1],x:n[0],y:n[1],z:n[2],matrix:n.slice(3),part:a.slice(14).join(' ')});meta=null;if(out.length>=MAX)break}return out}
function applyLDraw(d,text){
 let list=parseLDraw(text),moved=0,painted=0;const c=mount(d);
 // Resolve original addresses first, so LDraw edits never silently refer to a
 // different node after a rearrangement.
 const refs=list.map(r=>({r,e:locate(d,r)}));
 for(const {r,e} of refs){if(!e)continue;const b=e.getBoundingClientRect(),m=r.matrix,s=d.defaultView.getComputedStyle(e),x=r.x/P-b.width/2-d.defaultView.scrollX,y=r.z/P-b.height/2-d.defaultView.scrollY;
  let move=Math.abs(x-b.x)>.8||Math.abs(y-b.y)>.8;let material={},color=/^0x2[\da-f]{6}$/i.test(r.color)?'#'+r.color.slice(3):null;
  if(color&&r.color.slice(3).toUpperCase()!==r.originalColor?.toUpperCase()&&r.originalColor){material.color=color;material.paint=s.backgroundColor==='rgba(0, 0, 0, 0)'?'text':'surface'}
  const sx=Math.hypot(m[0],m[6])/(Math.max(.01,r.w)/20),sz=Math.hypot(m[2],m[8])/(Math.max(.01,r.h)/20),angle=Math.atan2(m[6],m[0])*180/Math.PI;
  if(Number.isFinite(sx)&&Number.isFinite(sz)&&(Math.abs(sx-1)>.015||Math.abs(sz-1)>.015)){material.sx=sx;material.sz=sz}
  if(Math.abs(angle)>.5)material.angle=angle;
  if(move||Object.keys(material).length){if(place(e,{x,y})){moved++;if(Object.keys(material).length){applyMaterial(e,material);const edit=c.edits.get(key(e).selector);if(edit)edit.material=material;save(c);painted++}}}
 }return {records:list.length,moved,painted}
}
function exportFile(d){let blob=new Blob([toLDraw(d)],{type:'text/plain'}),a=global.document.createElement('a');a.href=URL.createObjectURL(blob);a.download='live-assembly.ldr';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
// Optional declarative language for new pages: type-1 LDraw records are an
// HTML layout vocabulary. Content is an ordinary child tree with native events.
function register(doc=global.document){const win=doc.defaultView;if(!win?.customElements)return;
 if(!win.customElements.get('ldraw-assembly'))win.customElements.define('ldraw-assembly',class extends win.HTMLElement{connectedCallback(){if(!this.style.position)this.style.position='relative';if(!this.style.display)this.style.display='block';this.style.minHeight=this.getAttribute('height')||'320px';this.style.setProperty('--ldu','1.4px')}});
 if(!win.customElements.get('ldraw-brick'))win.customElements.define('ldraw-brick',class extends win.HTMLElement{
  static get observedAttributes(){return ['x','z','width-ldu','depth-ldu','color','part','angle']}
  connectedCallback(){this.paint()}attributeChangedCallback(){this.paint()}
  paint(){let n=(k,d)=>Number(this.getAttribute(k)??d)||0;this.style.position='absolute';this.style.boxSizing='border-box';this.style.display='block';this.style.left='calc('+n('x',0)+' * var(--ldu,1.4px))';this.style.top='calc('+n('z',0)+' * var(--ldu,1.4px))';this.style.width='calc('+Math.max(1,n('width-ldu',20))+' * var(--ldu,1.4px))';this.style.minHeight='calc('+Math.max(1,n('depth-ldu',20))+' * var(--ldu,1.4px))';this.style.backgroundColor=this.getAttribute('color')||'transparent';this.style.rotate=n('angle',0)+'deg';this.setAttribute('data-lm-part',this.getAttribute('part')||'3070b.dat')}
 })
}
global.LMNative={mount,key,safe,place,placeOffset,reorder,portal,park,restore,undo,replay,compile,toLDraw,parseLDraw,applyLDraw,exportFile,register,contexts,version:'5.0'};
})(window);
