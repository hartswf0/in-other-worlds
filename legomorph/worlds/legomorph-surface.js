/* LM/2: optical material compiler. The source DOM remains live. Pixel-readable
   content is baked into physical face textures; protected media is mounted on
   the same projected plane, without circumventing browser origin restrictions. */
(function(g){
'use strict';
const NS='http://www.w3.org/1999/xhtml', SVG='http://www.w3.org/2000/svg';
const assetCache=new Map(),queue=[];let running=0;
const styleNames=('display position box-sizing width height min-width min-height max-width max-height top right bottom left overflow overflow-x overflow-y visibility opacity color background-color background-image background-size background-position background-repeat background-origin background-clip background-blend-mode border-top border-right border-bottom border-left border-radius border-image box-shadow outline outline-offset padding margin font-family font-size font-weight font-style font-stretch font-variant line-height letter-spacing word-spacing text-align text-transform text-decoration text-indent text-shadow white-space word-break overflow-wrap vertical-align list-style-type list-style-position flex flex-direction flex-wrap flex-grow flex-shrink flex-basis align-items align-self align-content justify-content justify-items justify-self gap row-gap column-gap grid-template-columns grid-template-rows grid-column grid-row grid-auto-flow object-fit object-position transform transform-origin filter clip-path mask-image mix-blend-mode fill fill-opacity stroke stroke-width stroke-linecap stroke-linejoin stroke-dasharray stroke-opacity vector-effect').split(' ');
const ignored=new Set(['script','style','link','meta','noscript','template','source','track','option','object','embed']);
const urlRE=/url\(\s*(?:"([^"]*)"|'([^']*)'|([^)]*?))\s*\)/g;
function safeURL(raw,base){try{const u=new URL(raw,base);return /^(https?:|data:|blob:)$/.test(u.protocol)?u.href:''}catch{return ''}}
function dataURL(url){
 if(!url)return Promise.resolve('');
 if(url.startsWith('data:'))return Promise.resolve(url);
 if(!assetCache.has(url)){
  if(assetCache.size>180)assetCache.delete(assetCache.keys().next().value);
  assetCache.set(url,(async()=>{try{const r=await fetch(url,{mode:'cors',credentials:'same-origin',signal:AbortSignal.timeout(8000)});if(!r.ok)return '';const b=await r.blob();if(b.size>12e6)return '';return await new Promise(resolve=>{const f=new FileReader();f.onload=()=>resolve(f.result);f.onerror=()=>resolve('');f.readAsDataURL(b)})}catch{return ''}})());
 }return assetCache.get(url)
}
async function urls(s,base,status,embed){
 const matches=[...s.matchAll(urlRE)];if(!matches.length)return s;
 let text='',index=0;
 for(const m of matches){const raw=m[1]??m[2]??m[3],u=safeURL(raw,base);let result=raw.startsWith('#')?raw:embed?await dataURL(u):u;if(!result&&u)status.blocked=true;text+=s.slice(index,m.index)+'url("'+(result||'')+'")';index=m.index+m[0].length}
 return text+s.slice(index)
}
function snapshot(el){try{let c=document.createElement('canvas');c.width=el.videoWidth||el.width;c.height=el.videoHeight||el.height;if(!c.width||!c.height)return '';c.getContext('2d').drawImage(el,0,0);return c.toDataURL('image/png')}catch{return ''}}
function rgb(c){let a=String(c).match(/[\d.]+/g);if(!a||a.length<3||a.length>3&&Number(a[3])<.12)return null;return '#'+a.slice(0,3).map(v=>Math.round(Math.min(255,Math.max(0,+v))).toString(16).padStart(2,'0')).join('')}
function cssColor(el){for(let n=el;n;n=n.parentElement){let s=n.ownerDocument.defaultView.getComputedStyle(n);let c=rgb(s.backgroundColor);if(c)return c}return '#ffffff'}
async function styles(s,dst,base,st,embed){
 const tasks=[];for(let key of styleNames){const v=s.getPropertyValue(key);if(!v)continue;if(v.includes('url('))tasks.push(urls(v,base,st,embed).then(q=>dst.style.setProperty(key,q)));else dst.style.setProperty(key,v)}
 await Promise.all(tasks)
}
async function clone(el,root,node,status,embed,depth=0){
 if(depth>25||status.count++>500)return null;
 const tag=el.localName;if(ignored.has(tag)||tag==='iframe'||tag==='audio')return null;
 const doc=el.ownerDocument,win=doc.defaultView,s=win.getComputedStyle(el);
 if(s.display==='none'||s.visibility==='hidden'||s.opacity==='0')return null;
 let dst;
 if(tag==='video'||tag==='canvas'){const data=snapshot(el);if(!data){status.blocked=true;return null}dst=document.createElementNS(NS,'img');dst.setAttribute('src',data)}
 else if(tag==='img'){dst=document.createElementNS(NS,'img');let u=safeURL(el.currentSrc||el.src,doc.baseURI);let source=embed?await dataURL(u):u;if(!source&&u)status.blocked=true;dst.setAttribute('src',source||'');dst.setAttribute('alt',el.alt||'')}
 else if(el.namespaceURI===SVG){dst=document.createElementNS(SVG,tag);for(const a of el.attributes){if(/^on/i.test(a.name)||a.name==='style'||a.name==='class')continue;if(a.localName==='href'){if(a.value.startsWith('#'))dst.setAttributeNS(a.namespaceURI,a.name,a.value);continue}if(a.value.includes('url(')&&!a.value.includes('url(#'))continue;dst.setAttributeNS(a.namespaceURI,a.name,a.value)}}
 else {dst=document.createElementNS(NS,['input','textarea','select','button','label','form','details','summary','a','picture'].includes(tag)?'div':tag.includes('-')?'div':tag)}
 await styles(s,dst,doc.baseURI,status,embed);
 if(root){const r=node.rect;Object.assign(dst.style,{position:'relative',inset:'auto',margin:'0',transform:'none',boxSizing:'border-box',width:Math.max(1,r.w)+'px',height:Math.max(1,r.h)+'px',maxWidth:'none',maxHeight:'none',minWidth:'0',minHeight:'0',overflow:'hidden'});}
 if(node.backgroundOnly&&root)return dst;
 if(tag==='input'||tag==='textarea'||tag==='select'){
  if(tag==='select')dst.textContent=el.selectedOptions?.[0]?.textContent||'';
  else if(['checkbox','radio'].includes(el.type)){dst.textContent=el.checked?'✓':'';dst.style.textAlign='center'}
  else if(el.type==='range'){dst.textContent='━●━━━━'}
  else dst.textContent=el.type==='password'?'':(['button','submit','reset'].includes(el.type)?el.value:(el.value||el.placeholder||''));
  return dst
 }
 if(root&&/:(plate|text)\d+$/.test(node.id)){dst.textContent=node.text;if(/:text\d+$/.test(node.id)){dst.style.padding='0';dst.style.border='0';dst.style.background='none';dst.style.boxShadow='none';dst.style.display='block'}return dst}
 if(tag==='img'||tag==='video'||tag==='canvas')return dst;
 async function pseudo(which){
  if(el.namespaceURI===SVG)return;let p=win.getComputedStyle(el,which),c=p.content;if(!c||c==='none'||c==='normal'||p.display==='none')return;
  let span=document.createElementNS(NS,'span');await styles(p,span,doc.baseURI,status,embed);
  if(/^["']/.test(c)){try{span.textContent=JSON.parse(c)}catch{span.textContent=c.slice(1,-1)}}else if(c.startsWith('url(')){let img=document.createElementNS(NS,'img'),m=[...c.matchAll(urlRE)][0];if(m){let u=safeURL(m[1]??m[2]??m[3],doc.baseURI);img.src=embed?await dataURL(u):u;if(!img.src)status.blocked=true;span.append(img)}}dst.append(span)
 }
 await pseudo('::before');
 for(let child of el.childNodes){if(child.nodeType===3)dst.append(document.createTextNode(child.nodeValue));else if(child.nodeType===1){let sub=await clone(child,false,node,status,embed,depth+1);if(sub)dst.append(sub)}}
 await pseudo('::after');return dst
}
function readyImage(src){return new Promise((resolve,reject)=>{let im=new Image();im.onload=()=>resolve(im);im.onerror=reject;im.src=src})}
function fit(c,src,sw,sh,mode='contain',pos='50% 50%'){
 const w=c.canvas.width,h=c.canvas.height;if(sw<=0||sh<=0)return false;
 let dw=w,dh=h;if(mode!=='fill'){let scale=mode==='cover'?Math.max(w/sw,h/sh):mode==='none'?Math.min(w/sw,h/sh,1):Math.min(w/sw,h/sh);if(mode==='scale-down')scale=Math.min(scale,1);dw=sw*scale;dh=sh*scale}
 const ps=pos.split(/\s+/).map(v=>v.endsWith('%')?parseFloat(v)/100:v==='left'||v==='top'?0:v==='right'||v==='bottom'?1:.5);
 c.clearRect(0,0,w,h);c.drawImage(src,(w-dw)*(ps[0]??.5),(h-dh)*(ps[1]??.5),dw,dh);return true
}
const scratch=document.createElement('canvas');
function media(node,cn){
 const el=node.element;if(!el||!['IMG','VIDEO','CANVAS'].includes(el.tagName))return 'other';
 const sw=el.naturalWidth||el.videoWidth||(el.tagName==='CANVAS'?el.width:0),sh=el.naturalHeight||el.videoHeight||(el.tagName==='CANVAS'?el.height:0);
 if(!sw||!sh||el.tagName==='VIDEO'&&el.readyState<2)return 'pending';
 try{if(scratch.width!==cn.width||scratch.height!==cn.height){scratch.width=cn.width;scratch.height=cn.height}
 const c=scratch.getContext('2d',{willReadFrequently:true});fit(c,el,sw,sh,node.style?.objectFit||'contain',node.style?.objectPosition);c.getImageData(0,0,1,1);const out=cn.getContext('2d');out.clearRect(0,0,cn.width,cn.height);out.drawImage(scratch,0,0);return 'texture'}
 catch{scratch.width=1;return 'protected'}
}
function submit(job){queue.push(job);pump()}
function pump(){while(running<4&&queue.length){let job=queue.shift();running++;Promise.resolve().then(job).catch(()=>{}).finally(()=>{running--;pump()})}}
async function bake(node,cn,guard){
 const el=node.element;if(!el||!guard())return {kind:'none'};
 if(node.tag==='iframe'||node.tag==='embed'||node.tag==='object'||node.tag==='audio')return {kind:'native'};
 if(node.kind==='media'&&['img','video','canvas'].includes(node.tag)){
   const a=media(node,cn);return {kind:a==='protected'?'native':a==='pending'?'pending':'texture',live:node.tag!=='img'}
 }
 let st={blocked:false,count:0},dom=await clone(el,true,node,st,true);
 if(!guard()||!dom)return {kind:'none'};
 if(st.blocked)return {kind:'native'};
 let w=Math.max(1,node.rect.w),h=Math.max(1,node.rect.h);if(h>3200||w>3200)return {kind:'native'};
 try{
  const wrapper=document.createElementNS(NS,'div');wrapper.style.cssText='width:'+w+'px;height:'+h+'px;overflow:hidden;';wrapper.append(dom);
  const f=new XMLSerializer().serializeToString(wrapper),svg='<svg xmlns="'+SVG+'" width="'+w+'" height="'+h+'"><foreignObject width="100%" height="100%">'+f+'</foreignObject></svg>';
  const im=await readyImage('data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg));
  if(!guard())return {kind:'none'};const temp=document.createElement('canvas');temp.width=cn.width;temp.height=cn.height;const c=temp.getContext('2d');fit(c,im,w,h,'contain');c.getImageData(0,0,1,1);
  const out=cn.getContext('2d');out.clearRect(0,0,cn.width,cn.height);out.drawImage(temp,0,0);
  return {kind:'texture'};
 }catch{return {kind:'native'}}
}
async function nativeFace(node){
 let el=node.element;if(!el)return null;
 if(node.tag==='img'){let e=document.createElement('img');e.src=el.currentSrc||el.src;e.style.objectFit=node.style.objectFit||'contain';e.style.objectPosition=node.style.objectPosition||'center';return e}
 if(node.tag==='video'){let e=document.createElement('video');e.src=el.currentSrc||el.src||'';if(!e.src)return null;e.muted=true;e.playsInline=true;e.loop=el.loop;e.poster=el.poster||'';e.style.objectFit=node.style.objectFit||'contain';e.style.objectPosition=node.style.objectPosition||'center';return e}
 if(node.tag==='iframe'||node.tag==='embed'||node.tag==='object'){let u=safeURL(el.src||el.data,el.ownerDocument.baseURI);if(!u||!/^https?:/.test(u))return null;let e=document.createElement('iframe');e.src=u;e.title=el.title||'Embedded media';e.setAttribute('sandbox','allow-scripts allow-same-origin allow-presentation allow-forms');e.allow='autoplay; fullscreen; encrypted-media; picture-in-picture';e.referrerPolicy='strict-origin-when-cross-origin';return e}
 if(node.tag==='canvas'||node.tag==='audio')return null;
 const root=await clone(el,true,node,{blocked:false,count:0},false);if(!root)return null;return root
}
g.LMSurface={rgb,cssColor,submit,bake,media,nativeFace};
})(window);
