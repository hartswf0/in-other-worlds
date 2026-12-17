/* LM/4: adaptive part compiler. LDraw primitive geometry, live source-state adapters.
   Coordinates: scene studios use right-handed Y up; LDraw uses Y down, 20 LDU per stud. */
(function(g){
'use strict';
const data=g.LM_LDRAW_DATA||{}, partIDs=['3024','3005','3023b','3004','3062b','6141','3070b'];
const libs=new WeakMap(), C={0:'#1b1c21',1:'#0055bf',2:'#237841',4:'#c91a09',7:'#a0a5a9',14:'#f2cd37',15:'#ffffff',71:'#a0a5a9',72:'#6c6e68',191:'#f8bb3d'};
function id(s){return String(s||'3024').toLowerCase().replace(/\.dat$/,'').replace(/^parts\//,'')}
function dat(n){n=n.replace(/\\/g,'/').toLowerCase();return data[n]||data['parts/'+n]||data['p/'+n]}
function color(s){return /^0x2[\da-f]{6}$/i.test(s)?'#'+s.slice(3):C[s]||(/^#[\da-f]{6}$/i.test(s)?s:'#d4d9da')}
const direct=c=>'0x2'+color(c).slice(1).toUpperCase();
function geometry(T,part){
 let lib=libs.get(T);if(!lib){lib=new Map();libs.set(T,lib)}part=id(part);if(lib.has(part))return lib.get(part);
 const coords=[], v=new T.Vector3();
 function read(n,M,inv,depth=0){
  if(depth>32)throw Error('LDraw recursion');const src=dat(n);if(!src)throw Error('Unknown LDraw part: '+n);
  let cw=false,flipNext=false;
  for(const row of src.split(/\r?\n/)){
   const t=row.trim().split(/\s+/),ty=+t[0];
   if(ty===0){if(t[1]==='BFC'){if(t.includes('INVERTNEXT'))flipNext=true;if(t.includes('CW'))cw=true;if(t.includes('CCW'))cw=false}continue}
   const a=t.slice(2).map(Number);
   if(ty===1){const m=new T.Matrix4().set(a[3],a[4],a[5],a[0],a[6],a[7],a[8],a[1],a[9],a[10],a[11],a[2],0,0,0,1);read(t.slice(14).join(' '),M.clone().multiply(m),!!(inv^flipNext^(m.determinant()<0)),depth+1);flipNext=false}
   if(ty===3||ty===4){
    // Y reversal changes handedness.
    const reverse=!!(cw^inv^true), pts=[];
    for(let j=0;j<(ty===3?3:4);j++){v.set(a[j*3],a[j*3+1],a[j*3+2]).applyMatrix4(M);pts.push([v.x/20,-v.y/20,v.z/20])}
    const tri=(x,y,z)=>coords.push(...pts[x],...pts[reverse?z:y],...pts[reverse?y:z]);tri(0,1,2);if(ty===4)tri(0,2,3)
   }
  }
 }
 read(part+'.dat',new T.Matrix4(),false);
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(coords,3));geo.computeVertexNormals();geo.computeBoundingBox();const center=geo.boundingBox.getCenter(new T.Vector3());geo.translate(-center.x,-center.y,-center.z);geo.computeBoundingBox();geo.computeBoundingSphere();geo.userData={part,center:center.toArray(),ldraw:true};lib.set(part,geo);return geo
}
const matrixIdentity=[1,0,0,0,1,0,0,0,1];
function record(o={}){return {part:id(o.part),color:color(o.color||'15'),x:+o.x||0,y:+o.y||0,z:+o.z||0,matrix:o.matrix?.length===9?o.matrix.map(Number):matrixIdentity.slice(),source:o.source||'',text:o.text||'',paint:o.paint&&typeof o.paint==='object'?o.paint:null}}
function parseLDraw(src){let res=[],meta={};for(let line of src.split(/\r?\n/)){let a=line.trim().split(/\s+/);if(line.startsWith('0 !LM ')){try{meta=JSON.parse(line.slice(6))}catch{}continue}if(a[0]!=='1'||a.length<15)continue;let n=a.slice(2,14).map(Number);if(n.some(x=>!Number.isFinite(x)))continue;let p=id(a.slice(14).join(' '));if(!dat(p+'.dat'))throw Error('Part '+p+' is not in this kit');res.push(record({...meta,part:p,color:a[1],x:n[0],y:n[1],z:n[2],matrix:n.slice(3)}));meta={}}return res}
function toLDraw(p){return '0 LegoMorph adaptive assembly\n0 !LDRAW_ORG Unofficial_Model\n'+p.map(q=>{let a=record(q);return (a.source||a.text||a.paint?'0 !LM '+JSON.stringify({source:a.source,text:a.text,paint:a.paint})+'\n':'')+'1 '+direct(a.color)+' '+[a.x,a.y,a.z,...a.matrix].map(n=>Number(n.toFixed(5))).join(' ')+' '+a.part+'.dat'}).join('\n')}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function toHTML(p){return p.map(q=>{let a=record(q);return '<lm-part part="'+a.part+'.dat" color="'+a.color+'" x="'+a.x+'" y="'+a.y+'" z="'+a.z+'" matrix="'+a.matrix.join(' ')+'" source="'+esc(a.source)+'" paint="'+esc(JSON.stringify(a.paint))+'">'+esc(a.text)+'</lm-part>'}).join('\n')}
function fromHTML(s){let d=new DOMParser().parseFromString(s,'text/html');return [...d.querySelectorAll('lm-part')].map(e=>record({part:e.getAttribute('part'),color:e.getAttribute('color'),x:e.getAttribute('x'),y:e.getAttribute('y'),z:e.getAttribute('z'),matrix:e.getAttribute('matrix')?.trim().split(/\s+/),source:e.getAttribute('source'),text:e.textContent,paint:JSON.parse(e.getAttribute('paint')||'null')}))}
function toCSS(p){return p.map((q,i)=>{let a=record(q);return '.lm-part-'+i+' { --lm-part: '+a.part+'.dat; --lm-color: '+a.color+'; --lm-x: '+a.x+'; --lm-y: '+a.y+'; --lm-z: '+a.z+'; --lm-matrix: '+a.matrix.join(' ')+'; --lm-source: '+encodeURIComponent(a.source)+'; --lm-text: '+encodeURIComponent(a.text)+'; --lm-paint: '+encodeURIComponent(JSON.stringify(a.paint))+'; }'}).join('\n')}
function fromCSS(s){let res=[];for(let m of s.matchAll(/\{([^{}]*)\}/g)){let q={};for(let item of m[1].split(';')){let [k,...v]=item.split(':');if(k&&v.length)q[k.trim()]=v.join(':').trim()}if(q['--lm-part'])res.push(record({part:q['--lm-part'],color:q['--lm-color'],x:q['--lm-x'],y:q['--lm-y'],z:q['--lm-z'],matrix:q['--lm-matrix']?.split(/\s+/),source:decodeURIComponent(q['--lm-source']||''),text:decodeURIComponent(q['--lm-text']||''),paint:JSON.parse(decodeURIComponent(q['--lm-paint']||'null'))}))}return res}
function fromDocument(d,selector='button,a[href],h1,h2,h3,p,img,video,canvas,svg,input,summary,[role=button]'){
 const out=[],px=20/28;for(const e of d.querySelectorAll(selector)){
  const r=e.getBoundingClientRect();if(r.width<1||r.height<1||r.bottom<0||r.top>d.defaultView.innerHeight||r.right<0||r.left>d.defaultView.innerWidth||e.matches('input,textarea,[contenteditable=true]'))continue;
  const st=d.defaultView.getComputedStyle(e);if(st.visibility==='hidden'||st.display==='none'||+st.opacity===0)continue;let bg=st.backgroundColor;if(bg==='rgba(0, 0, 0, 0)'||bg==='transparent'){let parent=e.parentElement;while(parent&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=d.defaultView.getComputedStyle(parent).backgroundColor;parent=parent.parentElement}}if(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')bg='rgb(240,240,240)';const rgb=bg.match(/[\d.]+/g);
  const c=rgb&&rgb.length>=3?'#'+rgb.slice(0,3).map(x=>Math.round(Math.min(255,+x)).toString(16).padStart(2,'0')).join(''):'#cccccc';
  const kind=e.matches('a[href]')?'link':e.matches('img,video,canvas,svg')?e.tagName.toLowerCase():'text';const part='3070b';let media=e.currentSrc||e.src||'';if(kind==='canvas')try{media=e.toDataURL('image/webp',.55);if(media.length>70000)media=''}catch{}if(kind==='svg')try{let svg=new XMLSerializer().serializeToString(e);if(svg.length<30000)media='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg)}catch{}
  const w=r.width/28/(part==='3023b'?2:1),h=r.height/28;
  out.push(record({part,color:c,x:(r.left+r.width/2+d.defaultView.scrollX)*px,y:kind==='canvas'?10:kind==='link'?-10:-4,z:(r.top+r.height/2+d.defaultView.scrollY)*px,matrix:[w,0,0,0,1,0,0,0,h],source:e.href||e.currentSrc||e.src||d.URL,text:(e.innerText||e.alt||e.getAttribute('aria-label')||'').trim().slice(0,600),paint:{kind,media,width:r.width,height:r.height,background:bg,foreground:st.color,gradient:st.backgroundClip==='text'?st.backgroundImage:'',font:st.fontFamily,fontSize:parseFloat(st.fontSize),fontWeight:st.fontWeight,align:st.textAlign,objectFit:st.objectFit}}))
 }return out
}
// CSS typography and accessible media become a print on each individual solid tile.
function printFace(T,e,a){
 const p=a.paint;if(!p||typeof document==='undefined'||!document.createElement)return;
 const cv=document.createElement('canvas'),rw=Math.max(1,+p.width||100),rh=Math.max(1,+p.height||30),res=Math.min(2,1024/Math.max(rw,rh));cv.width=Math.max(1,Math.round(rw*res));cv.height=Math.max(1,Math.round(rh*res));
 const ctx=cv.getContext('2d');if(!ctx)return;ctx.scale(res,res);ctx.fillStyle=p.background||a.color;ctx.fillRect(0,0,rw,rh);
 const size=Math.max(5,+p.fontSize||14);ctx.font=(p.fontWeight||'400')+' '+size+'px '+(p.font||'sans-serif');ctx.fillStyle=p.foreground&&p.foreground!=='rgba(0, 0, 0, 0)'?p.foreground:'#58588e';if(p.gradient){let colors=p.gradient.match(/rgba?\([^)]+\)|#[0-9a-f]{6}/gi);if(colors?.length){let grad=ctx.createLinearGradient(0,0,rw,rh);colors.forEach((v,i)=>grad.addColorStop(i/Math.max(1,colors.length-1),v));ctx.fillStyle=grad}}ctx.textBaseline='middle';ctx.textAlign=p.align==='center'?'center':p.align==='right'||p.align==='end'?'right':'left';let x=ctx.textAlign==='center'?rw/2:ctx.textAlign==='right'?rw-2:2,lines=[],line='';for(const t of a.text.split(/\s+/)){const n=line?line+' '+t:t;if(line&&ctx.measureText(n).width>rw-4){lines.push(line);line=t}else line=n}if(line)lines.push(line);let y=Math.max(size*.62,(rh-lines.length*size*1.25)/2+size*.625);for(const ln of lines){ctx.fillText(ln,x,y,rw-4);y+=size*1.25;if(y>rh+size/2)break}
 let tex=new T.CanvasTexture(cv);if('colorSpace' in tex&&T.SRGBColorSpace)tex.colorSpace=T.SRGBColorSpace;
 const box=e.geometry.boundingBox,sz=box.getSize(new T.Vector3()),f=new T.Mesh(new T.PlaneGeometry(sz.x*.98,sz.z*.98),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide}));f.rotation.x=-Math.PI/2;f.position.y=box.max.y+.003;e.add(f);
 if(p.media&&/^https?:|^data:image\//.test(p.media)){
  if(p.kind==='video'&&/^https?:/.test(p.media)){let video=document.createElement('video');video.crossOrigin='anonymous';video.src=p.media;video.muted=true;video.loop=true;video.playsInline=true;video.play().catch(()=>{});const t=new T.VideoTexture(video);if(T.SRGBColorSpace)t.colorSpace=T.SRGBColorSpace;f.material.map=t;f.userData.video=video;tex.dispose()}
  else{let img=new Image();img.crossOrigin='anonymous';img.onload=()=>{try{const iw=img.naturalWidth,ih=img.naturalHeight,r=p.objectFit==='contain'?Math.min(rw/iw,rh/ih):Math.max(rw/iw,rh/ih);ctx.drawImage(img,(rw-iw*r)/2,(rh-ih*r)/2,iw*r,ih*r);tex.needsUpdate=true}catch{}};img.src=p.media}
 }
}
function toScene(T,records,root=new T.Group()){
 for(const r of records){const a=record(r),e=new T.Mesh(geometry(T,a.part),new T.MeshPhongMaterial({color:a.color,shininess:40,side:T.DoubleSide})),m=a.matrix;
 // LDraw Y-down basis conversion; parts are centered for adaptive transforms.
 const mat=new T.Matrix4().set(m[0],-m[1],m[2],a.x/20,-m[3],m[4],-m[5],-a.y/20,m[6],-m[7],m[8],a.z/20,0,0,0,1);
 const c=e.geometry.userData.center;mat.multiply(new T.Matrix4().makeTranslation(...c));e.matrixAutoUpdate=false;e.matrix.copy(mat);e.userData.record=a;printFace(T,e,a);root.add(e)}return root
}
function light(T,scene){const amb=new T.HemisphereLight(0xfff6ed,0x5d6a9c,1.55),key=new T.DirectionalLight(0xffe9ca,2.25),rim=new T.DirectionalLight(0x91cfff,1.25);key.position.set(-3,6,5);rim.position.set(5,1,-3);scene.add(amb,key,rim)}
function batch(T,part,n){const m=new T.InstancedMesh(geometry(T,part),new T.MeshPhongMaterial({color:0xffffff,shininess:55,specular:0x434343,side:T.DoubleSide}),Math.max(1,n));m.count=n;m.frustumCulled=false;m.instanceMatrix.setUsage(T.DynamicDrawUsage);m.userData.part=part;return m}
function pulse(p){p=((p%1)+1)%1;let q=(p-.28)/.72;return p<.28?Math.sin(p/.28*Math.PI/2):1-q*q*(3-2*q)}
// Each instance is physical DAT mesh with source position, phase, material and provenance.
function wave(T,scene,source,points,cols,rows){
 const amb=new T.HemisphereLight(0xfffdfb,0x8793bd,.78),key=new T.DirectionalLight(0xffffff,.95),rim=new T.DirectionalLight(0x9b9cff,.4);key.position.set(-15,20,12);rim.position.set(12,8,-10);scene.add(amb,key,rim);source.visible=false;points.visible=false;
 let step=innerWidth<650?3:2,indices=[];for(let z=0;z<rows;z++)for(let x=0;x<cols;x+=step)indices.push(z*cols+x);
 let b=batch(T,'3024',indices.length);scene.add(b);const temp=new T.Object3D(),v=new T.Vector3(),up=new T.Vector3(0,1,0),c=new T.Color(),d=new T.Color();let h=0;
 return {tick(){const a=source.geometry.attributes.position; b.rotation.copy(source.rotation);for(let j=0;j<indices.length;j++){let i=indices[j],l=Math.max(0,i-1),r=Math.min(a.count-1,i+1),f=Math.max(0,i-cols),k=Math.min(a.count-1,i+cols);temp.position.fromBufferAttribute(a,i);v.set(-(a.getY(r)-a.getY(l))/.6,1,-(a.getY(k)-a.getY(f))/1.5).normalize();temp.quaternion.setFromUnitVectors(up,v);temp.scale.set(step*.3*.92,.56,.69);temp.updateMatrix();b.setMatrixAt(j,temp.matrix);if(h%6===0){c.copy(source.material.color).lerp(points.material.color,((i%cols)%7)/12);d.copy(c).multiplyScalar(.88+((i*13)%11)/55);b.setColorAt(j,d)}}b.instanceMatrix.needsUpdate=true;if(b.instanceColor&&h%6===0)b.instanceColor.needsUpdate=true;h++},mesh:b,source,indices}
}
function rig(T,src,holder,id,tentacles=[]){
 const entries=[],root=new T.Group(),tmp=new T.Object3D(),P=new T.Vector3(),N=new T.Vector3(),up=new T.Vector3(0,1,0),inv=new T.Matrix4(),col=new T.Color(),c2=new T.Color();holder.add(root);
 const max=innerWidth<650?900:1350;
 const all=[];src.traverse(o=>{if(o.geometry?.attributes.position&&(o.isPoints||o.isMesh||o.isLine))all.push(o)});
 for(const o of all){const geo=o.geometry,p=geo.attributes.position,u=o.material?.uniforms||{},isLine=o.isLine,dynamic=tentacles.includes(o);
 // A sampled crown retains source shape and directional studs. Moving chains use every source segment.
 const unit=isLine?.055:o.isPoints?(id==='golden'?.087:.105):.105;
 const seen=new Set(),ix=[];let stride=isLine?1:Math.max(1,Math.ceil(p.count/(o.isPoints?max*4:550)));
 for(let i=0;i<p.count;i+=stride){if(!isLine&&!dynamic){let key=[p.getX(i),p.getY(i),p.getZ(i)].map(x=>Math.round(x/unit)).join(',');if(seen.has(key))continue;seen.add(key)}ix.push(i)}
 if(!isLine&&ix.length>max){let s=ix.length/max;ix.splice(0,ix.length,...Array.from({length:max},(_,i)=>ix[Math.floor(i*s)]))}
 const b=batch(T,isLine?'3062b':o.isPoints?'3024':'3070b',ix.length);root.add(b);o.visible=false;
 b.matrixAutoUpdate=false;entries.push({o,ix,b,unit,u,isLine});
 const aT=geo.attributes.aT,aS=geo.attributes.aS,aC=geo.attributes.aC,aL=geo.attributes.aL,vert=geo.attributes.color;
 for(let j=0;j<ix.length;j++){let i=ix[j],t=aT?.getX(i)||0,s=aS?.getX(i)||0;
  if(aC)col.setRGB(aC.getX(i),aC.getY(i),aC.getZ(i));
  else if(vert)col.setRGB(vert.getX(i),vert.getY(i),vert.getZ(i));
  else if(u.uA?.value?.isColor&&u.uB?.value?.isColor)col.copy(u.uA.value).lerp(u.uB.value,Math.pow(t,3));
  else if(id==='celluloid'&&aL)col.set(['#e69836','#f5b848','#ffe6a4'][Math.round(aL.getX(i))%3]);
  else if(o.material?.color)col.copy(o.material.color);
  else if(u.uC?.value?.isColor)col.copy(u.uC.value);
  else col.set(id==='veil'?'#92c6d6':id==='reel'?'#72c4cd':'#dfad61');
  col.multiplyScalar(.8+s*.22);b.setColorAt(j,col)
 }if(b.instanceColor)b.instanceColor.needsUpdate=true;
 }
 let frame=0;
 function tick(s){
  holder.updateMatrixWorld(true);inv.copy(holder.matrixWorld).invert();
  for(const {o,ix,b,unit,u,isLine} of entries){
   b.matrix.multiplyMatrices(inv,o.matrixWorld);
   const a=o.geometry.attributes,p=a.position,tt=a.aT,seed=a.aS,ly=a.aL,uv=a.aUv||a.uv;
   // A moving film becomes a collection of individually tinted plastic tiles.
   const tex=u.uImg?.value||u.map?.value||o.material?.map,img=tex?.image;let sampled=null;
   if(frame%8===0&&img&&uv&&img.width>4&&img.height>4&&tex.isTexture){
    try{const cv=document.createElement('canvas');cv.width=64;cv.height=48;const ctx=cv.getContext('2d',{willReadFrequently:true});ctx.drawImage(img,0,0,64,48);sampled=ctx.getImageData(0,0,64,48).data}catch{}
   }
   for(let j=0;j<ix.length;j++){
    const i=ix[j];P.fromBufferAttribute(p,i);let t=tt?.getX(i)??Math.min(1,Math.max(0,1-P.y/.85)),ss=seed?.getX(i)||0,phase=u.uPulse?.value;
    if(o.isPoints&&typeof phase==='number'){
      let k=pulse(phase-t*.18-(ly?.getX(i)||0)*.06)*Math.pow(Math.max(0,t),id==='celluloid'?1.3:1.4);
      P.x*=1-.3*k;P.z*=1-.3*k;P.y+=(id==='celluloid'?.16:.18)*k*(1-t)+.06*k;
      if(id==='golden'){P.y+=.02*Math.sin(Math.atan2(P.z,P.x)*8+s.t*2)*t;P.x+=.012*Math.sin(s.t*2+ss*40);P.y+=.012*Math.cos(s.t*1.7+ss*30);P.z+=.012*Math.sin(s.t*1.3+ss*20)}
    }else if(o.isPoints&&typeof u.uP?.value==='number'){P.x*=1+.06*u.uP.value*(1-P.y);P.z*=1+.06*u.uP.value*(1-P.y);P.y*=1-.08*u.uP.value}
    tmp.position.copy(P);
    if(isLine&&p.count>1){const next=i+1<p.count?i+1:i-1;N.fromBufferAttribute(p,next).sub(P);let len=N.length();tmp.position.addScaledVector(N,.45);if(next<i)N.negate();tmp.quaternion.setFromUnitVectors(up,N.normalize());tmp.scale.set(unit*.75,Math.max(.035,len)/1.4,unit*.75)}
    else{N.copy(P);N.y=Math.max(.08,N.y+.11);if(a.normal&&!o.isPoints)N.fromBufferAttribute(a.normal,i);if(N.lengthSq()<1e-8)N.set(0,1,0);N.normalize();tmp.quaternion.setFromUnitVectors(up,N);tmp.scale.setScalar(unit*(o.isPoints?.84+.22*ss:1))}
    tmp.updateMatrix();b.setMatrixAt(j,tmp.matrix);
    if(sampled){let x=Math.max(0,Math.min(63,Math.floor(uv.getX(i)*63))),y=Math.max(0,Math.min(47,Math.floor((1-uv.getY(i))*47))),k=(y*64+x)*4;col.setRGB(sampled[k]/255,sampled[k+1]/255,sampled[k+2]/255);b.setColorAt(j,col)}
   }b.instanceMatrix.needsUpdate=true;if(sampled&&b.instanceColor)b.instanceColor.needsUpdate=true;
  }frame++
 }
 function dispose(){holder.remove(root);for(const {b} of entries){b.material.dispose();b.dispose?.()}root.clear()}
 return {tick,dispose,entries,root}
}
// Browser adapter preserves the DOM, style cascade, native hit targets and measured spacing.
// Each eligible element receives a part identity and a molded face; no canvas or screenshot overlay.
const DOMCSS=`
[data-lm-act]{--lm-bevel:rgba(255,255,255,.21);--lm-dark:rgba(0,0,0,.25);box-shadow:inset 0 1px 0 var(--lm-bevel),inset 0 -2px 0 var(--lm-dark),0 2px 0 var(--lm-dark)!important;outline:1px solid rgba(127,127,127,.20);outline-offset:-1px}
[data-lm-act]:active{box-shadow:inset 0 2px 3px rgba(0,0,0,.35)!important}
[data-lm-surface]{box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -2px 0 rgba(0,0,0,.18),0 2px 0 rgba(0,0,0,.1)!important}
[data-lm-stud]{background-image:radial-gradient(circle at 5px 5px,rgba(255,255,255,.22) 0 2px,rgba(0,0,0,.24) 2.5px,transparent 3.5px)!important;background-size:10px 10px!important;background-repeat:repeat-x!important;background-position:left top!important}
`;
const documents=new WeakSet();
function morphDOM(d){if(!d?.body||documents.has(d))return;documents.add(d);const style=d.createElement('style');style.textContent=DOMCSS;d.head.append(style);
 const apply=()=>{for(const e of d.querySelectorAll('button,a[href],input,select,summary,[role=button],[role=tab],.arw,h1,h2,h3,p,img,video,svg,canvas')){if(e.hasAttribute('data-lm-part'))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const s=d.defaultView.getComputedStyle(e),active=e.matches('button,a[href],input,select,summary,[role=button],[role=tab],.arw');let p=active?'3024':e.matches('img,video,svg,canvas')?'3070b':'3023b';e.setAttribute('data-lm-part',p+'.dat');e.style.setProperty('--lm-source-color',s.color);if(active){e.setAttribute('data-lm-act','');if(r.height>=27&&r.width>=25&&s.backgroundImage==='none'&&!/text/.test(s.backgroundClip)&&s.color!=='rgba(0, 0, 0, 0)')e.setAttribute('data-lm-stud','')}else if(!e.matches('canvas,svg')&&s.backgroundColor!=='rgba(0, 0, 0, 0)'&&s.backgroundColor!=='transparent')e.setAttribute('data-lm-surface','')}};
 apply();let scheduled=false;new d.defaultView.MutationObserver(()=>{if(scheduled)return;scheduled=true;d.defaultView.requestAnimationFrame(()=>{scheduled=false;apply()})}).observe(d.body,{childList:true,subtree:true});
}
// A shared in-scene rack, not a menu. Hold a molded part to collect its part/color;
// pull a rack part onto the scene to make an independent reusable physical instance.
function inventory(T,scene,camera,getBatches,doc=document){
 const key='lm4-part-rack',rack=new T.Group(),loose=new T.Group(),ray=new T.Raycaster(),ndc=new T.Vector2(),plane=new T.Plane(),temp=new T.Matrix4(),pos=new T.Vector3(),quat=new T.Quaternion(),scale=new T.Vector3(),normal=new T.Vector3(),c=new T.Color();scene.add(camera,loose);camera.add(rack);
 const read=()=>{try{return JSON.parse(localStorage.getItem(key)||'[]').filter(a=>partIDs.includes(a.part)).slice(0,8)}catch{return []}};
 let saved=read(),hold=null,rendered=[];
 const rail=new T.Mesh(geometry(T,'3023b'),new T.MeshPhongMaterial({color:0x426a61,shininess:36,side:T.DoubleSide}));rail.scale.set(.08,.065,.17);rail.rotation.set(Math.PI/2,0,Math.PI/2);rail.position.set(0,-.06,-.075);rack.add(rail);
 function build(){for(let m of rendered){rack.remove(m);m.material.dispose()}rendered=[];
   saved.forEach((a,i)=>{const m=new T.Mesh(geometry(T,a.part),new T.MeshPhongMaterial({color:a.color,shininess:50,side:T.DoubleSide}));m.userData.inventory=i;m.scale.setScalar(.09);m.rotation.set(-.24,.48,0);m.position.y=-i*.12;rack.add(m);rendered.push(m)})}
 build();function layout(){let h=Math.tan(camera.fov*Math.PI/360)*3; rack.position.set(h*camera.aspect-.09,h*.56,-3);rack.updateMatrixWorld(true)}
 function pointer(e){ndc.set(e.clientX/innerWidth*2-1,-e.clientY/innerHeight*2+1);ray.setFromCamera(ndc,camera)}
 function pick(e){layout();pointer(e);const r=ray.intersectObjects(rendered,false)[0];if(r)return {saved:saved[r.object.userData.inventory],fromRack:true};
  const candidates=getBatches().filter(Boolean);let hit=null;
  for(const b of candidates){b.updateWorldMatrix(true,false);b.computeBoundingSphere?.()}try{hit=ray.intersectObjects(candidates,false)[0]}catch{}
  if(!hit||hit.instanceId==null){let best=28*28;const v=new T.Vector3(),mat=new T.Matrix4();for(const b of candidates){for(let i=0;i<b.count;i++){b.getMatrixAt(i,mat);v.setFromMatrixPosition(mat).applyMatrix4(b.matrixWorld).project(camera);if(v.z< -1||v.z>1)continue;const dx=(v.x-ndc.x)*innerWidth/2,dy=(v.y-ndc.y)*innerHeight/2,d=dx*dx+dy*dy;if(d<best){best=d;hit={object:b,instanceId:i}}}}}
  if(!hit||hit.instanceId==null)return null;
  const o=hit.object;o.getMatrixAt(hit.instanceId,temp);temp.decompose(pos,quat,scale);if(o.instanceColor){if(o.getColorAt)o.getColorAt(hit.instanceId,c);else c.fromArray(o.instanceColor.array,hit.instanceId*3)}else c.set(0xdddddd);
  return {saved:record({part:o.userData.part,color:'#'+c.getHexString(),source:location.pathname}),source:true}
 }
 function deposit(a){saved.push(a);if(saved.length>8)saved.shift();try{localStorage.setItem(key,JSON.stringify(saved))}catch{}build()}
 function release(e){if(!hold||e.pointerId!==hold.id)return;let h=hold;hold=null;clearTimeout(h.timer);if(h.source&&!h.held&&h.moved<12&&performance.now()-h.started>=580){deposit(h.saved);h.held=true}if(h.fromRack&&h.moved>12){pointer(e);normal.set(0,0,-1).applyQuaternion(camera.quaternion);pos.copy(camera.position).addScaledVector(normal,4);plane.setFromNormalAndCoplanarPoint(normal,pos);if(ray.ray.intersectPlane(plane,pos)){const a=h.saved,m=new T.Mesh(geometry(T,a.part),new T.MeshPhongMaterial({color:a.color,shininess:45,side:T.DoubleSide}));m.position.copy(pos);m.scale.setScalar(.27);m.rotation.y=.4;loose.add(m)}e.preventDefault();e.stopImmediatePropagation()}else if(h.held){e.preventDefault()}}
 doc.addEventListener('pointerdown',e=>{if(e.button!==0||e.target.closest?.('a,button,input,select,textarea,.arw,[role=button]'))return;const found=pick(e);if(!found)return;let h=hold={...found,id:e.pointerId,x:e.clientX,y:e.clientY,moved:0,held:false,started:performance.now()};if(found.source){h.timer=setTimeout(()=>{if(hold===h&&h.moved<12){deposit(h.saved);h.held=true}},620);if(e.altKey){clearTimeout(h.timer);deposit(h.saved);h.held=true}}if(found.fromRack){e.preventDefault();e.stopImmediatePropagation()}},true);
 doc.addEventListener('pointermove',e=>{if(hold&&hold.id===e.pointerId){hold.moved=Math.max(hold.moved,Math.hypot(e.clientX-hold.x,e.clientY-hold.y));if(hold.moved>12&&!hold.held)clearTimeout(hold.timer);if(hold.fromRack){e.preventDefault();e.stopImmediatePropagation()}}},true);
 doc.addEventListener('pointerup',release,true);doc.addEventListener('pointercancel',()=>{if(hold)clearTimeout(hold.timer);hold=null},true);
 addEventListener('storage',e=>{if(e.key===key){saved=read();build()}});return {tick:layout,export:()=>toLDraw(saved),rack,loose}
}

const world='/in-other-worlds/legomorph/worlds/';
function route(raw){let u;try{u=new URL(raw,location.href)}catch{return null}if(u.origin!==location.origin)return null;if(/^\/wave\/(?:index\.html)?$/.test(u.pathname))return world+'lm-wave.html'+u.search+u.hash;if(/^\/contaminant-jelly\/(?:index\.html)?$/.test(u.pathname))return world+'lm-jelly.html?rig=golden';if(u.pathname==='/contaminant-jelly/current/drift/characters.html')return world+'lm-jelly.html'+(u.search||'?rig=golden')+u.hash;return null}
g.LDrawMorph={geometry,partIDs,record,parseLDraw,toLDraw,toHTML,fromHTML,toCSS,fromCSS,fromDocument,toScene,light,batch,wave,rig,inventory,morphDOM,route,version:'4.0'};
})(window);
