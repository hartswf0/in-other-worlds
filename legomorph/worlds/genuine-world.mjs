// Operative Island. Every rendered object in the model is recursive official LDraw DAT geometry.
// Actual Beacon source geometry function below, extracted verbatim from tide/src/ldraw.js.
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';
const bytes=Uint8Array.from(atob(window.LDRAW_PACK),c=>c.charCodeAt(0));
const pack=JSON.parse(await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
const ld=pack.parts, CAT=pack.catalog;
// LDraw type 1 references and BFC winding. Geometry always comes from the DAT files.
const T=THREE,V=T.Vector3,M=T.Matrix4,PI=Math.PI,clamp=(q,l,h)=>Math.max(l,Math.min(h,q)),lerp=(x,y,u)=>x+(y-x)*u;
const smooth=(l,h,v)=>{let u=clamp((v-l)/(h-l),0,1);return u*u*(3-2*u)};
const $=id=>document.getElementById(id), copy=a=>JSON.parse(JSON.stringify(a));
const defs=new Map(), geometries=new Map(),icons=new Map();
function readDAT(path){
 if(defs.has(path))return defs.get(path);
 const rows=[];let invert=false,cw=false;
 if(!ld[path])throw Error('Unresolved part '+path);
 for(let line of ld[path].split(/\r?\n/)){
  let words=line.trim().split(/\s+/),kind=+words[0];
  if(!kind){
   if(words[1]==='BFC'){
    if(words[2]==='INVERTNEXT')invert=true;
    if(words.includes('CCW'))cw=false;else if(words.includes('CW'))cw=true;
   }
  }else if(kind===1){
   let ref=words.slice(14).join(' ').toLowerCase().replaceAll('\\','/');
   let [x,y,z,a,b,c,d,e,f,g,h,i]=words.slice(2,14).map(Number);
   const mat=new M().set(a,b,c,x,d,e,f,y,g,h,i,z,0,0,0,1);
   rows.push({kind,path:ld['parts/'+ref]?'parts/'+ref:'p/'+ref,mat,invert});invert=false;
  }else if(kind===2||kind===3||kind===4){
   let v=[];for(let i=2;i<kind*3+2;i+=3)v.push(new V(+words[i],+words[i+1],+words[i+2]));
   rows.push({kind,v,cw});
  }
 }
 defs.set(path,rows);return rows;
}
function geometry(n){
 n=String(n);if(geometries.has(n))return geometries.get(n);
 const def=CAT[n], [cx,h,cz]=def.offset;
 const points=[],normals=[],lines=[],smoothGroups=new Map(),shades=[];
 const cross1=new V(),cross2=new V(),temp=new V();
 const add=(a,b,c)=>{
  temp.crossVectors(cross1.subVectors(b,a),cross2.subVectors(c,a));
  if(temp.lengthSq()<1e-17)return;
  temp.normalize();
  for(let v of [a,b,c]){
   const key=Math.round(v.x*2000)+'/'+Math.round(v.y*2000)+'/'+Math.round(v.z*2000);
   const group=smoothGroups.get(key)||[];
   group.push(points.length);smoothGroups.set(key,group);
   points.push(v.x,v.y,v.z);normals.push(temp.x,temp.y,temp.z);
   let occlusion=lerp(.76,1,smooth(0,Math.min(.28,.4*def.h),v.y));
   if(v.y>def.h*.4-.015&&temp.y>.92)occlusion*=.96;
   if(v.y>def.h*.4+.12)occlusion=1;
   shades.push(occlusion,occlusion,occlusion);
  }
 };
 function walk(path,mat,flip){
  const rev=(mat.determinant()<0)!==flip;
  for(let r of readDAT(path)){
   if(r.kind===1){walk(r.path,new M().multiplyMatrices(mat,r.mat),flip!==r.invert);continue}
   const [a,b,c,d]=r.v.map(p=>p.clone().applyMatrix4(mat));
   if(r.kind===2){lines.push(a.x,a.y,a.z,b.x,b.y,b.z);continue}
   if(r.cw!==rev){add(a,c,b);if(d)add(a,d,c)}
   else{add(a,b,c);if(d)add(a,c,d)}
  }
 }
 walk('parts/'+n+'.dat',new M().set(.05,0,0,-cx*.05,0,-.05,0,h*.05,0,0,.05,-cz*.05,0,0,0,1),false);
 // Average only near-tangent normals. Stud lips and square edges stay crisp.
 const old=normals.slice();
 for(const group of smoothGroups.values())for(const i of group){
  let x=0,y=0,z=0;
  for(const j of group)if(old[i]*old[j]+old[i+1]*old[j+1]+old[i+2]*old[j+2]>.797){
    x+=old[j];y+=old[j+1];z+=old[j+2]
  }
  let s=1/(Math.hypot(x,y,z)||1);
  normals[i]=x*s;normals[i+1]=y*s;normals[i+2]=z*s;
 }
 const g=new T.BufferGeometry();
 for(const [k,v]of [['position',points],['normal',normals],['color',shades]])g.setAttribute(k,new T.Float32BufferAttribute(v,3));
 g.computeBoundingBox();g.computeBoundingSphere();
 g.wire=new T.BufferGeometry();g.wire.setAttribute('position',new T.Float32BufferAttribute(lines,3));
 geometries.set(n,g);return g;
}

// Official LDConfig colour values, from the existing tractor-dce-gyo library.
const PAL={"0":"#1B2A34","1":"#1E5AA8","2":"#00852B","3":"#069D9F","4":"#B40000","5":"#D3359D","6":"#543324","7":"#8A928D","8":"#545955","9":"#97CBD9","10":"#58AB41","11":"#00AAA4","12":"#F06D61","13":"#F6A9BB","14":"#FAC80A","15":"#F4F4F4","17":"#ADD9A8","18":"#FFD67F","19":"#D7BA8C","20":"#AFBED6","22":"#671F81","23":"#0E3E9A","25":"#D67923","26":"#901F76","27":"#A5CA18","28":"#897D62","29":"#FF9ECD","30":"#A06EB9","31":"#CDA4DE","68":"#FDC383","69":"#8A12A8","70":"#5F3109","71":"#969696","72":"#646464","73":"#7396C8","74":"#7FC475","77":"#FECCCF","78":"#FFC995","84":"#AA7D55","85":"#441A91","86":"#7B5D41","89":"#1C58A7","92":"#BB805A","100":"#F9B7A5","110":"#26469A","112":"#4861AC","115":"#B7D425","118":"#9CD6CC","120":"#DEEA92","121":"#F89A39","123":"#EE5434","125":"#F9A777","128":"#AD6140","151":"#C8C8C8","180":"#DD982E","191":"#FCAC00","212":"#9DC3F7","213":"#476FB6","216":"#872B17","218":"#8E5597","219":"#564E9D","220":"#9195CA","225":"#FAA964","226":"#FFEC6C","232":"#77C9D8","272":"#19325A","288":"#00451A","295":"#FF94C2","308":"#352100","313":"#ABD9FF","320":"#720012","321":"#469BC3","322":"#68C3E2","323":"#D3F2EA","326":"#E2F99A","330":"#77774E","335":"#88605E","351":"#F785B1","353":"#FF6D77","366":"#D86D2C","368":"#EDFF21","370":"#755945","371":"#CCA373","373":"#75657D","378":"#708E7C","379":"#70819A","402":"#CA4C0B","422":"#915C3C","423":"#543F33","424":"#DD9E47","450":"#D27744","462":"#F58624","484":"#91501C","503":"#BCB4A5","507":"#FA9C1C","508":"#C65127","509":"#CF8A47","510":"#78FC78","10015":"#FFF230","10017":"#FF9494","10022":"#D05098","33":"#0020A0","34":"#237841","35":"#56E646","36":"#C91A09","37":"#DF6695","38":"#FF800D","39":"#C1DFF0","40":"#635F52","41":"#559AB7","42":"#C0FF00","43":"#AEE9EF","44":"#96709F","45":"#FC97AC","46":"#F5CD2F","47":"#FCFCFC","52":"#A5A5CB","54":"#DAB000","57":"#F08F1C","32":"#000000","158":"#F18EBB","227":"#B5D96C","231":"#FCB76D","234":"#FBE890","284":"#C281A5","285":"#7DC291","293":"#6BABE4","10375":"#212121","11015":"#F4F4F4","11019":"#D7BA8C","60":"#645A4C","61":"#6C96BF","62":"#3CB371","63":"#AA4D8E","64":"#1B2A34","334":"#DFC176","383":"#CECECE","83":"#0A1327","134":"#764D3B","135":"#A0A0A0","137":"#5B7590","142":"#DEAC66","147":"#83724F","148":"#484D48","150":"#989B99","176":"#945148","178":"#AB673A","179":"#898788","183":"#F6F2DF","184":"#D60026","185":"#0059A3","186":"#008E3C","187":"#57392C","189":"#AC8247","200":"#708224","296":"#ADADAD","297":"#AA7F2E","315":"#8C8C8C","316":"#3E3C39","342":"#3E3C39","346":"#803D07","80":"#767676","81":"#C2C06F","82":"#DBAC34","87":"#3E3C39","300":"#C27F53","10045":"#97CBD9","10046":"#AD659A","10049":"#FECCCF","332":"#D06D4F","333":"#DBEA7A","79":"#EEEEEE","21":"#E0FFB0","294":"#BDC6AD","329":"#F5F3D7","114":"#DF6695","117":"#EEEEEE","129":"#640061","302":"#AEE9EF","339":"#C0FF00","341":"#F08F1C","360":"#FCFCFC","362":"#AEE9EF","363":"#635F52","364":"#DF6695","365":"#671F81","367":"#237841","10351":"#56E646","10366":"#0020A0","75":"#000000","76":"#635F61","132":"#000000","133":"#000000","30000":"#FCFCFC","30001":"#F4F4F4","30002":"#8A928D","30003":"#34434D","30004":"#D27744","30005":"#D7BA8C","30006":"#FED557","30007":"#7C9051","30008":"#467083","30009":"#907450","30010":"#B40000","30011":"#ABD9FF","30012":"#D86D2C","30013":"#C65127","30014":"#78FC78","30015":"#FFF230","30016":"#F785B1","30032":"#AFB5C7","30033":"#F45C40","30034":"#27867E","30035":"#FFE371","30037":"#BD7D85","30038":"#61AFFF","30039":"#F7AD63","30040":"#595D60","30054":"#330000","30080":"#F4F4F4","30081":"#34434D","30082":"#595D60","30083":"#9C9C9C","30084":"#006400","30085":"#7DB538","30086":"#0057A6","30087":"#68AECE","30088":"#4B0082","30089":"#8B0000","30090":"#FED557","30091":"#F7AD63","31000":"#6B5A5A","31001":"#0057A6","31002":"#D9D5CC","65":"#FAC80A","256":"#1B2A34","273":"#1E5AA8","324":"#B40000","350":"#D67923","375":"#8A928D","406":"#19325A","449":"#671F81","490":"#A5CA18","496":"#969696","504":"#898788","511":"#F4F4F4","10002":"#00852B","10003":"#069D9F","10005":"#D3359D","10008":"#545955","10010":"#58AB41","10019":"#D7BA8C","10026":"#901F76","10028":"#897D62","10029":"#FF9ECD","10030":"#A06EB9","10031":"#CDA4DE","10070":"#5F3109","10072":"#646464","10073":"#7396C8","10078":"#FFC995","10084":"#AA7D55","10085":"#441A91","10092":"#BB805A","10135":"#A0A0A0","10137":"#5B7590","10147":"#83724F","10148":"#484D48","10150":"#989B99","10151":"#C8C8C8","10189":"#AC8247","10191":"#FCAC00","10200":"#708224","10212":"#9DC3F7","10226":"#FFEC6C","10288":"#00451A","10297":"#AA7F2E","10308":"#352100","10320":"#720012","10321":"#469BC3","10322":"#68C3E2","10323":"#D3F2EA","10326":"#E2F99A","10330":"#77774E","10378":"#708E7C","10484":"#91501C","66":"#F5CD2F","67":"#FCFCFC","10035":"#56E646","10036":"#C91A09","10043":"#AEE9EF","10057":"#F08F1C","10079":"#EEEEEE","20000":"#1B2A34","20001":"#1E5AA8","20002":"#00852B","20004":"#B40000","20006":"#543324","20007":"#8A928D","20010":"#58AB41","20014":"#FAC80A","20015":"#F4F4F4","20019":"#D7BA8C","20022":"#671F81","20028":"#897D62","20070":"#5F3109","20071":"#969696","20072":"#646464","20086":"#7B5D41","20288":"#00451A","20320":"#720012","20335":"#88605E","20500":"#F8F3E4","16":"#FFFF80","24":"#7F7F7F","493":"#656761","494":"#D0D0D0","495":"#AE7A59","10047":"#FFFFFF"};
const actualMPD=await (await fetch('operative-island.mpd')).text();
const files=new Map(), nodes=[];let current=null,role=null,id=null,rootName=null;
for(const line of actualMPD.split(/\r?\n/)){
 const f=line.match(/^0 FILE (.+)$/i);if(f){current={name:f[1],lines:[]};files.set(f[1].toLowerCase(),current);rootName??=f[1].toLowerCase();role=id=null;continue;}
 if(/^0 NOFILE/i.test(line)){current=null;continue;}
 if(!current)continue;
 const r=line.match(/^0 !LM ROLE (.+)$/);if(r){role=r[1];current.lines.push(line);continue}
 const n=line.match(/^0 !(?:LM|LEGOMORPH) ID (.+)$/);if(n){id=n[1];current.lines.push(line);continue}
 const t=line.trim().split(/\s+/);
 if(t[0]==='1'){
  const v={color:t[1],pos:t.slice(2,5).map(Number),rot:t.slice(5,14).map(Number),file:t.slice(14).join(' '),id,role,owner:current.name};
  current.lines.push(v);nodes.push(v);role=id=null;
 }else current.lines.push(line);
}
function serialize(){return [...files.values()].map(f=>'0 FILE '+f.name+'\n'+f.lines.map(v=>typeof v==='string'?v:['1',v.color,...v.pos.map(x=>Math.round(x*1000)/1000),...v.rot,v.file].join(' ')).join('\n')).join('\n')+'\n0 NOFILE\n'}
const entries=[],entities=new Map();function collect(name,chain=[],outerRole=null,outerColor='16'){
 const f=files.get(name.toLowerCase());if(!f)throw new Error('Unresolved MPD '+name);
 for(const n of f.lines){if(typeof n==='string')continue;let path=[...chain,n],r=n.role||outerRole,c=n.color==='16'?outerColor:n.color;
  if(n.id)entities.set(n.id,n);
  if(files.has(n.file.toLowerCase()))collect(n.file,path,r,c);
  else{if(!ld['parts/'+n.file.toLowerCase()])throw new Error('Unresolved DAT '+n.file);
   entries.push({node:n,chain:path,part:n.file.toLowerCase().replace(/\.dat$/,''),role:r,color:c,id:n.id});
  }
 }
}
collect(rootName);
const colorCode=(c)=>/^0x2[0-9a-f]{6}$/i.test(c)?'#'+c.slice(3):PAL[c]||'#8e9a9e';
const paletteAlpha={46:.72,41:.65,47:.65,36:.72};const scene=new T.Scene();scene.background=new T.Color(0x0b3d45);
const canvas=$('world'),renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.5));renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.shadowMap.autoUpdate=false;
scene.add(new T.HemisphereLight(0xfff7e3,0x74a1a8,1.40));
const sunlight=new T.DirectionalLight(0xffe9c7,2.18);sunlight.position.set(-42,76,36);sunlight.castShadow=true;Object.assign(sunlight.shadow.camera,{left:-56,right:56,top:56,bottom:-56,near:2,far:160});sunlight.shadow.mapSize.set(1024,1024);sunlight.shadow.bias=-.00012;sunlight.shadow.normalBias=.025;scene.add(sunlight);const fill=new T.DirectionalLight(0xcfecf0,.5);fill.position.set(38,26,-24);scene.add(fill);
const lamp=new T.PointLight(0xffab33,1.8,12,2);scene.add(lamp);
// Transform the original Beacon geometry back to its official DAT origin, then apply its actual LDraw type-1 matrix.
// All points from original recursion; no BoxGeometry, CylinderGeometry, PlaneGeometry, sprites or texture overlays.
const rawGeom=new Map();
function getGeometry(n){if(rawGeom.has(n))return rawGeom.get(n);const [cx,h,cz]=CAT[n].offset;
 const g=geometry(n).clone();g.translate(cx*.05,-h*.05,cz*.05);g.computeBoundingBox();rawGeom.set(n,g);return g;}
function localRaw(n){const a=n.rot,p=n.pos;return new T.Matrix4().set(a[0],a[1],a[2],p[0],a[3],a[4],a[5],p[1],a[6],a[7],a[8],p[2],0,0,0,1)}
function rawWorld(e){const m=new T.Matrix4();for(const n of e.chain)m.multiply(localRaw(n));return m}
function converted(m){let v=m.elements;return new T.Matrix4().set(v[0],-v[4],v[8],v[12]/20,-v[1],v[5],-v[9],-v[13]/20,v[2],-v[6],v[10],v[14]/20,0,0,0,1)}
function currentColor(e){for(let i=e.chain.length-1;i>=0;i--)if(e.chain[i].color!=='16')return e.chain[i].color;return '71'}
let shadowDirty=true;
const pools=new Map(), col=new T.Color(), dummy=new T.Vector3();
for(const e of entries){let a=paletteAlpha[e.color]||1;let k=e.part+'|'+a;if(!pools.has(k))pools.set(k,{array:[],a,part:e.part});let p=pools.get(k);e.index=p.array.length;e.pool=p;p.array.push(e);}
for(const p of pools.values()){
 const mat=new T.MeshPhongMaterial({color:0xffffff,specular:0x323839,shininess:36,vertexColors:true,transparent:p.a<1,opacity:p.a});
 const mesh=new T.InstancedMesh(getGeometry(p.part),mat,p.array.length);mesh.castShadow=p.a===1;mesh.receiveShadow=true;mesh.frustumCulled=false;mesh.userData.pool=p;
 p.mesh=mesh;scene.add(mesh);
 for(const e of p.array){mesh.setMatrixAt(e.index,converted(rawWorld(e)));mesh.setColorAt(e.index,col.set(colorCode(currentColor(e))));}
 mesh.instanceMatrix.needsUpdate=true;mesh.instanceColor.needsUpdate=true;mesh.computeBoundingSphere?.();
}
function updateTransforms(arr){const changed=new Set();for(const e of arr){e.pool.mesh.setMatrixAt(e.index,converted(rawWorld(e)));changed.add(e.pool)}for(const p of changed){p.mesh.instanceMatrix.needsUpdate=true;p.mesh.boundingSphere=null}shadowDirty=true}
function updateColors(arr){const changed=new Set();for(const e of arr){e.pool.mesh.setColorAt(e.index,col.set(colorCode(currentColor(e))));changed.add(e.pool)}for(const p of changed)p.mesh.instanceColor.needsUpdate=true}
const keyNode=entities.get('key'),trainNode=entities.get('train'),keyParts=entries.filter(e=>e.chain.includes(keyNode)),trainParts=entries.filter(e=>e.chain.includes(trainNode));const pixels=entries.filter(e=>e.role==='film-pixel').sort((a,b)=>+a.id.slice(6)-+b.id.slice(6));const branch=entries.filter(e=>e.role==='field-branch');
const lampPart=entries.find(x=>x.id==='lamp');if(lampPart){let m=converted(rawWorld(lampPart));lamp.position.setFromMatrixPosition(m);lamp.position.y+=.8}
const seats={};for(const e of entries){if(e.role?.startsWith('socket-')&&e.part==='3022'){let m=rawWorld(e).elements;seats[e.role.slice(7)]={e,position:[m[12],m[13],m[14]]}}}
const controls=entries.filter(e=>['film-play','film-stop','film-seek'].includes(e.role));for(const c of controls){c.home=c.node.pos.slice();c.homeWorld=rawWorld(c).elements.slice(12,15);c.seekDirection=c.node.pos[0]>0?1:-1;c.controlSeat=null;}
const state={controlMoves:0,seat:'rail',trainRunning:true,trainDirection:1,videoPlaying:false,videoFrames:0,fieldContested:false,normalization:64,keyMoves:0,railStops:0,refusal:0,filmTime:0};
// Genuine contact semantics extracted from Beacon's catalog; female anti-stud positions intersect male studs.
function contacts(s){let a=CAT[s.e.part].up,b=CAT['3941'].dn;return b.filter(p=>a.some(q=>p[0]===q[0]&&p[1]===q[1])).length}
function seatAt(name){let s=seats[name];if(!s||!contacts(s)||controls.some(c=>c.controlSeat===name)){state.refusal++;return false}
 // Type-1 subassembly origin is its bottom face; align it with the real plate's upper stud plane.
 keyNode.pos=s.position.slice();state.seat=name;state.keyMoves++;updateTransforms(keyParts);return true}
seatAt('rail');state.keyMoves=0;
const clipURL='https://hartswf0.github.io/cineosis-lab/lab/clips/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.mp4';
const video=document.createElement('video');video.src=clipURL;video.crossOrigin='anonymous';video.muted=true;video.playsInline=true;video.preload='auto';
const sample=document.createElement('canvas');sample.width=24;sample.height=14;const ctx=sample.getContext('2d',{willReadFrequently:true});
video.addEventListener('loadedmetadata',()=>{video.currentTime=1.8;video.play().then(()=>state.videoPlaying=true).catch(()=>state.videoPlaying=false)},{once:true});
video.addEventListener('play',()=>state.videoPlaying=true);video.addEventListener('pause',()=>state.videoPlaying=false);video.addEventListener('error',()=>{state.mediaError=video.error?.code||true});
function playFilm(){if(video.paused)video.play().catch(()=>state.mediaError=true);else video.pause()}
function setFilm(t){if(video.readyState>0){video.currentTime=Math.min(12.231,Math.max(1.8,t));state.filmTime=video.currentTime}}
function frameFilm(){if(video.readyState<2||!ctx)return;try{ctx.drawImage(video,0,0,24,14);const p=ctx.getImageData(0,0,24,14).data;let del=[];
 for(let i=0;i<pixels.length;i++){let c='0x2'+[p[i*4],p[i*4+1],p[i*4+2]].map(x=>x.toString(16).padStart(2,'0')).join('').toUpperCase();if(c!==pixels[i].node.color){pixels[i].node.color=c;del.push(pixels[i]);}}
 if(del.length)updateColors(del);state.videoFrames++;state.filmTime=video.currentTime;
 }catch(e){state.mediaError='frame-access'}}
function question(){state.fieldContested=!state.fieldContested;state.normalization=Math.min(100,Math.max(0,state.normalization+(state.fieldContested?-18:9)));for(const e of branch)e.node.color=state.fieldContested?'14':'28';updateColors(branch)}
function rail(){state.trainRunning=!state.trainRunning;if(!state.trainRunning)state.railStops++}
function keyUse(){if(state.seat==='rail')rail();else if(state.seat==='film')playFilm();else if(state.seat==='field')question();else state.refusal++}
function exportModel(){let a=document.createElement('a');let u=URL.createObjectURL(new Blob([serialize()],{type:'text/plain'}));a.href=u;a.download='Operative-Island-Live.mpd';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}
// Physical navigation. The only visible controls are actual LDraw objects.
const camera=new T.OrthographicCamera(-1,1,1,-1,.1,500),target=new T.Vector3(0,1.5,7);let zoom=1,yaw=-.19,pitch=.87,baseScale=11;
function setCamera(){let w=innerWidth,h=innerHeight,scale=baseScale*zoom;renderer.setSize(w,h,false);camera.left=-w/(2*scale);camera.right=w/(2*scale);camera.top=h/(2*scale);camera.bottom=-h/(2*scale);camera.position.copy(target).add(new T.Vector3(Math.sin(yaw)*Math.cos(pitch)*110,Math.sin(pitch)*110,Math.cos(yaw)*Math.cos(pitch)*110));camera.lookAt(target);camera.updateProjectionMatrix();camera.updateMatrixWorld()}
function overview(){target.set(-1,2,7);yaw=-.19;pitch=.87;zoom=innerWidth<500?1.12:1;let w=innerWidth,h=innerHeight;baseScale=Math.min(w/74,h/47);setCamera()}
const caster=new T.Raycaster(), ndc=new T.Vector2();
function ray(x,y){ndc.set(x/innerWidth*2-1,1-y/innerHeight*2);caster.setFromCamera(ndc,camera);return caster.ray}
function ground(x,y,level=0){let r=ray(x,y);return r.at((level-r.origin.y)/r.direction.y,new T.Vector3())}
function pick(x,y){ray(x,y);let hits=caster.intersectObjects([...pools.values()].map(p=>p.mesh),false);for(const hit of hits){let pool=hit.object.userData.pool,e=pool?.array[hit.instanceId];if(e)return e}return null}
function atPoint(x,y,f){let a=ground(x,y),old=zoom;zoom=clamp(zoom*f,.7,7);setCamera();let b=ground(x,y);if(a&&b)target.add(a.sub(b));setCamera()}
function activate(e){if(!e)return;
 const r=e.role||'';
 if(r==='key')keyUse();
 else if(r.startsWith('socket-'))seatAt(r.slice(7));
 else if(r==='train'||r==='rail')rail();
 else if(r==='film-pixel'||r==='film-play')playFilm();
 else if(r==='film-stop')video.pause();
 else if(r==='film-seek')setFilm(video.currentTime+(e.seekDirection*2));
 else if(r==='field-branch'||r==='field-cell'||r==='field-threshold'||r==='field-sensor')question();
 else if(r==='export')exportModel();
 else if(['lamp','glass','tip','cap'].includes(e.id))lamp.intensity=lamp.intensity?0:2.4;
}
// A relocated play/stop/seek part keeps the same dispatch identity and Type-1 record.
function setControlWorld(c,world){let parent=new T.Matrix4();for(const n of c.chain.slice(0,-1))parent.multiply(localRaw(n));c.node.pos=new T.Vector3(...world).applyMatrix4(parent.invert()).toArray();updateTransforms([c]);}
function restoreControl(c){c.node.pos=hold.oldControl.slice();updateTransforms([c])}
function seatControl(c,x,y){let g=ground(x,y,.8),near=null,best=Infinity;for(const [name,s] of Object.entries(seats)){if(name===state.seat||controls.some(v=>v!==c&&v.controlSeat===name))continue;
 const d=Math.hypot(g.x-s.position[0]/20,g.z-s.position[2]/20);if(d<best){near=name;best=d;}}
 const homeDist=Math.hypot(g.x-c.homeWorld[0]/20,g.z-c.homeWorld[2]/20);
 if(homeDist<2&&homeDist<best){c.node.pos=c.home.slice();c.controlSeat=null;state.controlMoves++;updateTransforms([c]);}
 else if(near&&best<2.9&&CAT[c.part].dn.length===4){let pos=seats[near].position.slice();pos[1]-=8;setControlWorld(c,pos);c.controlSeat=near;state.controlMoves++;}
 else{restoreControl(c);state.refusal++;}
}
let pointers=new Map(),hold=null,lastTap=0;
function maybeSeat(x,y){
 let g=ground(x,y,.8),near=null,d=Infinity;for(const [n,s] of Object.entries(seats)){let q=Math.hypot(g.x-s.position[0]/20,g.z-s.position[2]/20);if(q<d){near=n;d=q}}if(near&&d<3.4)seatAt(near);else{state.refusal++;keyNode.pos=hold.old.slice();updateTransforms(keyParts)}
}
canvas.addEventListener('pointerdown',e=>{
 canvas.setPointerCapture(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
 if(pointers.size===1){let p=pick(e.clientX,e.clientY);hold={x:e.clientX,y:e.clientY,lastX:e.clientX,lastY:e.clientY,p,drag:false,old:keyNode.pos.slice(),oldControl:p?.node.pos.slice(),mode:p?.role==='key'?'key':controls.includes(p)?'control':p?.role==='film-pixel'?'scrub':'pan'};}
 else if(hold){if(hold.mode==='key'&&hold.drag){keyNode.pos=hold.old.slice();updateTransforms(keyParts)}if(hold.mode==='control'&&hold.drag)restoreControl(hold.p);hold.mode='pan';hold.drag=true}
});
canvas.addEventListener('pointermove',e=>{
 let a=pointers.get(e.pointerId);if(!a||!hold)return;
 const other=[...pointers.entries()].find(([id])=>id!==e.pointerId)?.[1];
 if(other){let old=Math.hypot(a.x-other.x,a.y-other.y),next=Math.hypot(e.clientX-other.x,e.clientY-other.y);if(old>5&&next>5)atPoint((e.clientX+other.x)/2,(e.clientY+other.y)/2,next/old);a.x=e.clientX;a.y=e.clientY;return}
 if(Math.hypot(e.clientX-hold.x,e.clientY-hold.y)>6)hold.drag=true;
 if(hold.drag){
  if(hold.mode==='key'){
   let g=ground(e.clientX,e.clientY,2.5);keyNode.pos=[Math.round(g.x*20),-56,Math.round(g.z*20)];updateTransforms(keyParts);
  }else if(hold.mode==='control'){let g=ground(e.clientX,e.clientY,2.5);setControlWorld(hold.p,[Math.round(g.x*20),-56,Math.round(g.z*20)]);
  }else if(hold.mode==='scrub'){setFilm(video.currentTime+(e.clientX-hold.lastX)/80)}
  else {
   let g1=ground(hold.lastX,hold.lastY),g2=ground(e.clientX,e.clientY);if(g1&&g2)target.add(g1.sub(g2));setCamera();
  }
 }
 a.x=hold.lastX=e.clientX;a.y=hold.lastY=e.clientY;
});
function release(e){pointers.delete(e.pointerId);if(pointers.size||!hold)return;
 if(hold.drag&&hold.mode==='key'){if(e.type==='pointerup')maybeSeat(e.clientX,e.clientY);else{keyNode.pos=hold.old.slice();updateTransforms(keyParts)}}
 else if(hold.drag&&hold.mode==='control'){if(e.type==='pointerup')seatControl(hold.p,e.clientX,e.clientY);else restoreControl(hold.p)}
 else if(!hold.drag&&e.type==='pointerup'){if(hold.p)activate(hold.p);else if(performance.now()-lastTap<420)overview();lastTap=performance.now();}
 hold=null;
}
canvas.addEventListener('pointerup',release);canvas.addEventListener('pointercancel',release);canvas.addEventListener('wheel',e=>{e.preventDefault();atPoint(e.clientX,e.clientY,Math.exp(-e.deltaY*.0015))},{passive:false});
canvas.addEventListener('keydown',e=>{if(e.key==='Home')overview();else if(e.key==='+'||e.key==='=')atPoint(innerWidth/2,innerHeight/2,1.2);else if(e.key==='-')atPoint(innerWidth/2,innerHeight/2,.85);else if(e.key===' ')keyUse();else if(e.key==='s')exportModel();else if(e.key.startsWith('Arrow')){target.x+=e.key==='ArrowLeft'?-2:e.key==='ArrowRight'?2:0;target.z+=e.key==='ArrowUp'?-2:e.key==='ArrowDown'?2:0;setCamera()}else return;e.preventDefault()});
window.addEventListener('resize',overview);overview();let t0=performance.now(),last=t0,lastFilm=-1000,lastShadow=-1000,lastRender=-1000;
function animate(now){
 let dt=Math.min(.1,Math.max(0,(now-last)/1000));last=now;
 if(state.trainRunning){trainNode.pos[2]+=state.trainDirection*47*dt;if(trainNode.pos[2]>200||trainNode.pos[2]<-235){trainNode.pos[2]=clamp(trainNode.pos[2],-235,200);state.trainDirection*=-1}updateTransforms(trainParts)}
 if(now-lastFilm>145&&video.readyState>=2){lastFilm=now;if(video.currentTime>12.231)setFilm(1.8);frameFilm()}
 if(shadowDirty&&now-lastShadow>240){renderer.shadowMap.needsUpdate=true;lastShadow=now;shadowDirty=false;}
 if(now-lastRender>29){lastRender=now;renderer.render(scene,camera)}requestAnimationFrame(animate);
}
renderer.shadowMap.needsUpdate=true;requestAnimationFrame(animate);
window.LDrawWorld={state,source:pack.hashes,libraryCount:Object.keys(ld).length,parts:entries,files,serialize,seatAt,contacts,video,renderer,camera,scene,keyUse,question,rail,exportModel,project(role){const e=entries.find(x=>x.role===role);if(!e)return null;const vec=new T.Vector3().setFromMatrixPosition(converted(rawWorld(e))).project(camera);return {x:(vec.x+1)*innerWidth/2,y:(1-vec.y)*innerHeight/2}},modelType:'LDraw Type 1 MPD',geometryStats:()=>[...pools.values()].map(p=>({file:p.part+'.dat',instances:p.array.length,vertices:p.mesh.geometry.attributes.position.count}))};
