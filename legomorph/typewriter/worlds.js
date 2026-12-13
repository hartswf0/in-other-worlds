/* LDraw utilities adapted from Fovea and Beacon Island by Watson Hartsoe.
   Original model and part credits in the embedded source credits. */
async function loadKit(THREE, input){
async function unpack(s){return new Response(new Blob([Uint8Array.from(atob(s),k=>k.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).json()}
const [CAT,ld]=input?input.slice(0,2):await Promise.all(window.DATA.map(unpack));
const stageActive=()=>false,stageAccept=()=>0,allFixed=p=>p;
// One point in plan is a stud pitch. Every height is in plates.
const pal={
  0:['Black','#20242c'],1:['Blue','#125ec1'],2:['Green','#128346'],3:['Teal','#009b9a'],4:['Red','#db2819'],5:['Pink','#df5885'],6:['Brown','#79543a'],7:['Stone','#b4bcc4'],8:['Grey','#68737a'],9:['Sky','#80bfef'],10:['Leaf','#49b747'],11:['Aqua','#65d7d6'],12:['Coral','#ff594c'],14:['Yellow','#ffce14'],15:['White','#fffdf4'],17:['Mint','#a1d991'],18:['Butter','#fff2a8'],19:['Tan','#e6cca0'],22:['Purple','#813fb3'],25:['Orange','#ff8211'],26:['Magenta','#cb2377'],27:['Lime','#a5cf22'],28:['Dark tan','#a88f70'],29:['Rose','#fda9d6'],36:['Signal red','#ff340c'],41:['Clear blue','#219bcc'],46:['Clear yellow','#ffb919'],47:['Glass','#b7e9ea'],70:['Timber','#7c4229'],71:['Light stone','#adb3b7'],72:['Slate','#59616b'],73:['Medium blue','#408cd0'],78:['Peach','#f2b889'],84:['Nougat','#bd7b4a'],85:['Violet','#534491'],86:['Dark flesh','#90563d'],89:['Light royal blue','#7ba9da'],92:['Nougat','#c28d5e'],110:['Blue violet','#5155cf'],115:['Yellow green','#c7df7b'],125:['Light orange','#ffb162'],151:['Sand green','#77a998'],191:['Amber','#ffa300'],212:['Light blue','#9edcf7'],216:['Rust','#943925'],226:['Light yellow','#ffed8d'],272:['Navy','#153759'],288:['Pine','#095339'],308:['Dark brown','#492b1b'],313:['Pastel blue','#5a9bb5'],320:['Dark red','#8e1e15'],321:['Azure','#169bd5'],322:['Lagoon','#4db5d0'],323:['Light aqua','#b0e7e3'],326:['Olive','#97a553'],330:['Chartreuse','#cbdc6f'],335:['Sand red','#ce8e83'],353:['Bright coral','#ff655a'],378:['Sand green','#8ab69d'],484:['Dark orange','#b6501c'],503:['Very light grey','#e2e5e5']
};
const rgb=c=>pal[c]?.[1]||(/^0x2[\da-f]{6}$/i.test(c)?'#'+c.slice(3):'#adbac7');
const turn=(x,z,k)=>[[x,z],[-z,x],[-x,-z],[z,-x]][k&3];
const def=a=>CAT[a.n],width=a=>a.r%2?def(a).d:def(a).w,depth=a=>a.r%2?def(a).w:def(a).d,topOf=a=>a.y+def(a).h;
const samePt=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const localPorts={};
function ports(b,k){
 const key=b.n+'/'+b.r+k;
 const rel=localPorts[key]??=def(b)[k].map(([x,z])=>turn(x,z,b.r));
 return rel.map(([x,z])=>[b.x+x,b.z+z]);
}
function bounds(b){
 return {l:b.x-width(b)/2,r:b.x+width(b)/2,t:b.z-depth(b)/2,b:b.z+depth(b)/2};
}
const crossPlan=(a,b)=>Math.abs(a.x-b.x)*2<width(a)+width(b)&&Math.abs(a.z-b.z)*2<depth(a)+depth(b);
const isRoundCut=b=>['87081','6222','11213','3943b','3943a'].includes(b.n);
function joint(a,b){
 if(topOf(a)!==b.y||!crossPlan(a,b))return 0;
 const upper=ports(b,'dn');
 let n=0;
 for(const p of ports(a,'up')){
  let dx=Math.abs(p[0]-b.x),dz=Math.abs(p[1]-b.z);
  if(dx>=width(b)/2+.295||dz>=depth(b)/2+.295)continue;
  if(upper.some(q=>samePt(q,p))){n++;continue}
  if(isRoundCut(b)&&Math.hypot(dx,dz)>width(b)/2)continue;
  if(b.n==='11213'&&Math.max(dx,dz)<1)continue;
  if(['3659','6182','3307','4490'].includes(b.n)&&Math.max(dx,dz)<Math.max(width(b),depth(b))/2-1)continue;
  if(['3960','43898','4740'].includes(b.n)&&Math.max(dx,dz)>=1)continue;
  return -1;
 }
 return n;
}
function graph(p){
 const g=new Map(p.map(a=>[a.id,{a,up:[],down:[],contacts:0}]));
 for(const a of p)for(const b of p){
  if(b.y!==topOf(a)||!crossPlan(a,b))continue;
  const n=joint(a,b);if(n>0){
   g.get(a.id).up.push(b.id);g.get(b.id).down.push(a.id);
   g.get(a.id).contacts+=n;g.get(b.id).contacts+=n;
  }
 }
 return g;
}
function test(p){
 const seen=new Set(),out=[];
 for(const b of p){
  if(!b||!CAT[b.n]||!b.id||seen.has(b.id)||![b.x*2,b.y,b.z*2,b.r].every(Number.isInteger)||b.y<0||b.r>3||b.r<0){out.push(['record',b?.id]);continue}
  seen.add(b.id);
  const contact=stageAccept(b);
  if(contact<0)out.push(['scenery',b.id]);
  let ok=!b.y||contact>0;
  for(const a of p){
   if(a===b||a.y>topOf(b)||topOf(a)<b.y||!crossPlan(a,b))continue;
   if(a.y<topOf(b)&&topOf(a)>b.y){out.push(['overlap',b.id,a.id]);continue}
   if(topOf(a)===b.y){const n=joint(a,b);if(n<0)out.push(['seat',b.id,a.id]);if(n>0)ok=true}
  }
  if(!ok)out.push(['support',b.id]);
 }
 return out;
}
function carried(g,id,all=false){
 const take=new Set([id]);
 for(let last=0;last!==take.size;){
  last=take.size;
  for(const k of take)for(const v of g.get(k).up){
   if(all||g.get(v).down.every(n=>take.has(n)))take.add(v);
  }
 }
 return [...take].map(k=>g.get(k).a);
}
const transformed=(parts,pivot,dx,dy,dz,r=0)=>parts.map(b=>{
 let [x,z]=turn(b.x-pivot.x,b.z-pivot.z,r);
 return {...b,x:pivot.x+x+dx,y:b.y+dy,z:pivot.z+z+dz,r:(b.r+r)&3}
});
function without(p,gr){const ids=new Set(gr.map(b=>b.id));return p.filter(b=>!ids.has(b.id))}
function replaceGroup(p,gr){const m=new Map(gr.map(a=>[a.id,a]));return p.map(b=>m.get(b.id)||b)}
function fitHere(parts,others,dx,dz){
 others=allFixed(others);
 const res=parts.map(b=>({...b,x:b.x+dx,z:b.z+dz}));let lift=-Math.min(...res.map(b=>b.y));
 for(const b of res){
  if(Math.abs(b.x)>80||Math.abs(b.z)>80)return null;
  for(const a of others)if(crossPlan(a,b))lift=Math.max(lift,topOf(a)-b.y);
 }
 let count=0;
 for(const b of res){
  b.y+=lift;
  if(stageAccept(b)<0||topOf(b)>250)return null;
  let ok=!b.y||res.some(a=>a!==b&&joint(a,b)>0);
  for(const a of others)if(topOf(a)===b.y&&crossPlan(a,b)){
   let n=joint(a,b);if(n<0)return null;if(n){count+=n;ok=true}
  }
  if(!ok)return null;
 }
 return {res,count,lift};
}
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
// Resolve the donor models with colour inheritance and back-face certification.
// Each garment is still an individual type-1 file. Flatten only for drawing.
const {models,files:donorFiles}=input?input[2]:await unpack(window.LandingData);
models['Tractor & trailer']={...models['Farm tractor'],tint:1};
models['Trailer']={...models['Farm tractor'],tint:1,parts:models['Farm tractor'].parts.slice(136),cat:'prop'};
models['Farm tractor']={...models['Farm tractor'],tint:1,parts:models['Farm tractor'].parts.slice(0,136)};
const readers=new Map(),libParts=new Map(),prints=new Map(),portraits=new Map();
const isPerson=a=>models[a.name].cat==='person',isVehicle=a=>['land','air','sea'].includes(models[a.name].cat);
const characters=Object.keys(models).filter(k=>isPerson({name:k}));
const autos=Object.keys(models).filter(k=>isVehicle({name:k}));
const modelColour=k=>({16:'#e7edf1',33:'#5da8f9',34:'#229e4c',39:'#8abecd',40:'#508597',42:'#50ca4a',43:'#89deef',256:'#171820',383:'#abbec8',80:'#9aa5aa',47:'#afe9ee',494:'#ddd3be',69:'#b378bc',320:'#921815'}[k]||rgb(k));
function donorRows(file){
 if(readers.has(file))return readers.get(file);
 if(!donorFiles[file])throw Error('Missing LDraw part '+file);
 let inv=false,cw=false,rows=[];
 for(const raw of donorFiles[file].split('\n')){
  const d=raw.split(/\s+/),k=+d[0],c=d[1].startsWith('0x')?d[1]:+d[1];
  if(!k){
   if(d[1]==='BFC'){
    if(d[2]==='INVERTNEXT')inv=true;
    if(d.includes('CCW'))cw=false;else if(d.includes('CW'))cw=true
   }
  }else if(k===1){
   let f=d.slice(14).join(' ').replaceAll('\\','/').toLowerCase().replace(/^(parts|p)\//,'');
   rows.push({f,c,m:type1(d.slice(2,14).map(Number)),inv});inv=false
  }else if(k===3||k===4){
   let v=[];for(let j=2;j<2+3*k;j+=3)v.push(new V(+d[j],+d[j+1],+d[j+2]));rows.push({c,v,cw})
  }
 }
 readers.set(file,rows);return rows
}
function type1([x,y,z,a,b,c,d,e,f,g,h,i]){
 return new M().set(a,b,c,x,d,e,f,y,g,h,i,z,0,0,0,1)
}
function partShape(file){
 if(libParts.has(file))return libParts.get(file);
 let xyz=[],col=[];
 const tri=(a,b,c,t)=>{xyz.push(a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z);col.push(t)};
 function walk(f,m,ink,flip){
  const reverse=(m.determinant()<0)!==flip;
  for(const row of donorRows(f)){
   const t=row.c===16?ink:row.c;
   if(row.f){walk(row.f,new M().multiplyMatrices(m,row.m),t,flip!==row.inv);continue}
   const [a,b,c,d]=row.v.map(v=>v.clone().applyMatrix4(m));
   if(row.cw!==reverse){tri(a,c,b,t);if(d)tri(a,d,c,t)}
   else{tri(a,b,c,t);if(d)tri(a,c,d,t)}
  }
 }
 walk(file,new M(),16,false);
 let shape={xyz:new Float32Array(xyz),col};libParts.set(file,shape);return shape
}
function recipe(a,seated=false){
 const model=models[a.name],parts=model.parts.map(t=>t.slice());
 if(isPerson(a)){
  if(a.hat){parts.splice(9,parts.length-9,...models[a.hat].parts.slice(9).map(t=>t.slice()))}
  if(a.face)parts[8]=models[a.face].parts[8].slice();
  if(a.coat)parts.splice(3,5,...models[a.coat].parts.slice(3,8).map(t=>t.slice()));
  if(a.pants)parts.splice(0,3,...models[a.pants].parts.slice(0,3).map(t=>t.slice()));
 }
 let output=[];
 for(let i=0;i<parts.length;i++){
  let [n,c,...matrix]=parts[i];if(a.lost?.includes(i))continue;
  if(a.topless&&(a.name==='Farm tractor'||a.name==='Tractor & trailer')&&i>=117&&i<=125)continue;
  if(a.topless&&a.name==='Floatplane'&&i===60)continue;
  if(a.topless&&a.name==='Town car'&&(matrix[1]===-96||n==='4214.dat'||n==='3823.dat'&&matrix[2]>0))continue;
  if(a.tint!=null&&(isPerson(a)?(i===3||i===4||i===6):c===model.tint))c=a.tint;
  let m=type1(matrix);
  if(isPerson(a)){
   function swing(x,y,z,theta){m.premultiply(new M().makeTranslation(-x,-y,-z)).premultiply(new M().makeRotationX(theta)).premultiply(new M().makeTranslation(x,y,z))}
   if(a.step&&(i===1||i===2))swing(0,-28,0,(i===1?1:-1)*a.step*.43);
   if(seated&&(i===1||i===2))swing(0,-28,0,-PI/2);
   if(a.step&&i>=4&&i<=7&&!a.task&&!seated&&!a.wave)swing(0,-63,0,(i<=5?1:-1)*a.step*.38);
   if(a.task&&i>=4&&i<=7&&!seated){
      let pose=a.task==='carry'?-1.16:a.task==='raise'?-2.19:a.task==='reach'?-1.35:a.task==='lower'?-.49:-.08;
      swing(0,-63,0,i>5&&a.task!=='carry'?pose*.25:pose)
   }
   if(i>=4&&i<=7&&(seated||a.wave&&i<=5))swing(0,-63,0,seated?-.93:-2.3);
  }
  // Turn the peak back so the captain's face stays visible from above.
  if(isPerson(a)&&n==='4485.dat')m.multiply(new M().makeRotationY(Math.PI));
  output.push({n,c,m,sourceIndex:i})
 }
 return output
}
const paintCache=new Map();
function plastic(c){
 if(!paintCache.has(c))paintCache.set(c,new T.Color(modelColour(c)));
 return paintCache.get(c)
}
function figureGeo(a,seated=false){
 const key=[a.name,a.face,a.coat,a.hat,a.pants,a.step,a.tint,a.wave,seated,a.topless,a.lost?.join(','),a.task].join(':');
 if(prints.has(key))return prints.get(key);
 let rows=recipe(a,seated),npts=rows.reduce((z,p)=>z+partShape(p.n).xyz.length,0);
 let pos=new Float32Array(npts),cols=new Float32Array(npts);
 let index=0,v=new V(),chunks=[];
 for(const {n,c,m,sourceIndex} of rows){
  const {xyz,col}=partShape(n),rev=m.determinant()>0; chunks.push({n,c,sourceIndex,start:index/3,count:xyz.length/3});
  for(let i=0;i<xyz.length;i+=9){
   const code=col[i/9]===16?c:col[i/9],color=plastic(code);
   for(let j=0;j<9;j+=3){
    v.fromArray(xyz,i+(rev&&j?9-j:j)).applyMatrix4(m);
    pos[index]=v.x/20;pos[index+1]=-v.y/20;pos[index+2]=v.z/20;
    color.toArray(cols,index);index+=3
   }
  }
 }
 const geom=new T.BufferGeometry();
 geom.setAttribute('position',new T.BufferAttribute(pos,3));geom.setAttribute('color',new T.BufferAttribute(cols,3));
 geom.computeBoundingBox();const center=geom.boundingBox.getCenter(new V());
 if(isPerson(a)){center.x=0;center.z=0}
 center.y=geom.boundingBox.min.y;
 if(a.topless||a.lost?.length)center.copy(figureGeo({...a,topless:false,lost:null}).anchor);
 geom.translate(-center.x,-center.y,-center.z);geom.computeVertexNormals();geom.computeBoundingSphere();
 geom.chunks=chunks;geom.anchor=center;geom.span=geom.boundingBox.getSize(new V());geom.key=key;
 prints.set(key,geom);
 // Keep very large variations from accumulating in the GPU cache.
 if(prints.size>107){const oldest=prints.keys().next().value;prints.get(oldest).dispose();prints.delete(oldest)}
 return geom
}
let volume=.64,audioCtx,bus,echo,master,allow=true,lastClick=0;
function unlock(){
 if(!allow)return;
 try{
  if(!audioCtx){
   const a=audioCtx=new (window.AudioContext||window.webkitAudioContext)();
   master=a.createGain();master.gain.value=volume;
   bus=a.createDynamicsCompressor();bus.threshold.value=-15;bus.ratio.value=5;
   echo=a.createDelay();echo.delayTime.value=.168;
   let wet=a.createGain();wet.gain.value=.108;echo.connect(wet);wet.connect(bus);wet.connect(echo);
   bus.connect(master);master.connect(a.destination);
  }
  if(audioCtx.state==='suspended')audioCtx.resume().catch(()=>{});
 }catch(e){}
}
function note(midi,seconds=.15,volume=.3,voice='bell',delay=0){
 const a=audioCtx;if(!a||!allow||a.state==='closed'||![midi,seconds,volume].every(Number.isFinite))return;
 const t=a.currentTime+Math.max(0,delay),pitch=440*Math.pow(2,(midi-69)/12);
 const wave=(type,f,v,decay,drop=1,attack=.004)=>{
  const osc=a.createOscillator(),g=a.createGain();osc.type=type;osc.frequency.setValueAtTime(f,t);
  if(drop!==1)osc.frequency.exponentialRampToValueAtTime(f*drop,t+Math.min(.11,decay*.72));
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(Math.max(.0002,v*volume*.59),t+attack);
  g.gain.exponentialRampToValueAtTime(.00005,t+decay);osc.connect(g);g.connect(bus);
  if(voice==='glass'||voice==='bell'||voice==='pluck')g.connect(echo);
  osc.start(t);osc.stop(t+decay+.02);
 };
 if(voice==='kick'){wave('sine',172,1,.28,.32);return}
 if(voice==='hat'||voice==='snare'){for(let n of [3101,4279,5650,6250,7424])wave('triangle',n,.13,.066,.78);if(voice==='snare')wave('triangle',256,.6,.14,.67);return}
 if(voice==='wood'){wave('sine',pitch,1,.105,.94,.001);wave('triangle',pitch*2.76,.33,.061,.89,.001);return}
 if(voice==='bass'){wave('sine',pitch,.97,seconds*1.4);wave('triangle',pitch*2,.32,seconds);return}
 const d=clamp(seconds,.04,2)*(voice==='glass'?2.6:1.85);
 wave('sine',pitch,.88,d);wave('sine',pitch*2.002,.25,d*.62);
 wave(voice==='pluck'?'triangle':'sine',pitch*(voice==='bell'?3.02:voice==='glass'?4.12:1.001),voice==='pluck'?.38:.16,d*.39);
}
function sound(key){
 if(!allow||!audioCtx)return;
 if(key==='tick'&&(performance.now()-lastClick)<38)return;lastClick=performance.now();
 if(key==='deny'){note(43,.11,.25,'wood');note(39,.1,.24,'wood',.05);return}
 if(key==='snap'){note(76,.09,.3,'wood');note(93,.09,.19,'wood',.026);return}
 if(key==='roll'){[62,72,68,80,70,78,94].forEach((n,i)=>note(n,.08,.14,'wood',.019*i));return}
 note(key==='lift'?72:key==='turn'?84:79,.12,key==='tick'?.125:.2,'wood')
};
// The island is a flat list of editable LDraw instances. No scenic proxy.
function island(){
 const p=[];let i=1;
 function at(n,c,x,z,y=0,r=0,id){
  const a={n:String(n),id:id||'i'+i++,x,z,c,r,y};
  if(!def(a))throw Error('missing '+n);
  p.push(a);return a
 }
 function edge(n,c,l,z,y=0,r=0,id){
  const a=at(n,c,l,z,y,r,id);a.x+=width(a)/2;a.z+=depth(a)/2;return a;
 }
 const lengths={10:3832,8:3034,6:3795,4:3020,3:3021,2:3022,1:'3023b'};
 function shore(y,rows,col){
  rows.forEach(([z,x,x1],j)=>{
   let k=0;
   while(x<x1){
    let n=[6,4,8,4,3,6][(j+y+k*3)%6];
    if(x1-x<=n+2)n=[8,6,4,3,2,1].find(a=>a<=x1-x);
    const c=col[(k*3+j*2+y)%col.length];
    edge(lengths[n],c,x,z,y,n===1?1:0);x+=n;k++
   }
  })
 }
 shore(0,[[-8,-9,10],[-6,-12,12],[-4,-14,14],[-2,-15,15],[0,-15,15],[2,-14,14],[4,-12,13],[6,-9,11],[8,-4,8]],[19,19,28,19,19]);
 shore(1,[[-8,-7,9],[-6,-11,12],[-4,-14,13],[-2,-14,15],[0,-15,14],[2,-13,13],[4,-11,11],[6,-8,10],[8,-2,6]],[19,19,19,19,19]);
 shore(2,[[-6,-10,11],[-4,-12,12],[-2,-13,14],[0,-13,13],[2,-12,12],[4,-10,7]],[326,326,10,326,326,326,10]);
 // Granite point and navigation light
 edge(3958,72,-10,-3,3,0,'rock');
 edge(3031,71,-9,-2,4,0,'step');
 at(87081,0,-7,0,5,0,'foot');
 for(let j=0;j<6;j++)at(87081,[15,15,4,4,15,15][j],-7,0,8+j*3,0,'shaft'+j);
 at(11213,272,-7,0,26,0,'walk');
 at(3031,0,-7,0,27,0,'lampbase');
 at(3941,46,-7,0,28,0,'lamp');
 at('4032a',46,-7,0,31,0,'glass');
 for(let a of [-1,1])for(let b of [-1,1]){
  at('3062b',0,-7+a*1.5,b*1.5,28);
  at(6141,0,-7+a*1.5,b*1.5,31);
 }
 at(3031,0,-7,0,32,0,'lid');
 at('3943b',4,-7,0,33,0,'cap');
 at(18674,4,-7,0,39);
 at(4589,0,-7,0,40,0,'tip');
 // Keeper's cottage. The front windows have a separate dark backing.
 edge(3036,70,1,-4,3);edge(3795,70,9,-4,3,1);
 edge(3009,19,1,-4,4,1);edge(3009,19,10,-4,4,1);
 edge(3009,18,2,-4,4);edge(3004,18,8,-4,4);
 edge(3004,18,2,1,4);edge(3005,18,4,1,4);
 edge(3005,18,7,1,4);edge(3004,18,8,1,4);
 edge(3004,3,5,1,4);edge(3004,3,5,1,7);edge(3004,3,5,1,10);
 for(let a of [2,8]){
  edge(60592,15,a,1,7);
  for(let y of [4,7,10])edge(3004,272,a,0,y);
  edge(3069+'b',15,a,2,3);
 }
 for(let j of [7,10]){
  edge(3009,18,1,-4,j,1);edge(3009,18,10,-4,j,1);
  edge(3007,18,2,-4,j);
  edge(3005,18,4,1,j);edge(3005,18,7,1,j);
 }
 for(let x of [0,4,8]){
  edge(3032,320,x,-4,13,1);
  edge(3037,4,x,-4,14);edge(3037,4,x,0,14,2);
  edge(3001,4,x,-2,14);
  edge(3037,4,x,-3,17);edge(3037,4,x,-1,17,2);
 }
 for(let x of [0,1,2,3,4,5,6,7,10,11])edge('3044b',320,x,-2,20);
 for(let y of [20,23])edge(3003,71,8,-2,y);
 edge('3068b',72,8,-2,26);
 // Tree line and garden
 for(let [x,z,n,c,y] of [[-11,-3,3471,288,3],[-3,-4,3470,2,3],[-11,2,2435,2,3],[-2,1,2435,288,3],[13,-3,3471,288,2],[13,1,2435,2,3]]){
  if(x===13&&z===-3){edge(3022,326,12,-4,2);y=3}if(x===13&&z===1)edge("3023b",326,13,0,2,1);
  at(n,c,x,z,y)
 }
 for(let i of [0,1])edge(3633,15,-8+4*i,4,3);
 for(let [x,z,c] of [[-9,4,14],[-10,5,15],[-4,3,25],[-3,3,14],[-2,5,15],[1,3,4],[2,3,14],[3,3,15],[8,3,14],[9,3,4],[10,3,15]]){
  edge(6141,2,x,z,3);edge(24866,c,x,z,4);
 }
 for(let x of [5,6])for(let z of [2,4])edge('3069b',28,x,z,3,1);
 // Beach, rocks and pier.
 for(let [x,z,n,c,r,y]of [[-13,2,'3040b',71,0,2],[-12,4,3039,72,1,2],[-15,0,3039,8,1,2],[-8,6,3039,72,2,2],[-6,6,'3040b',71,2,2],[-4,6,54200,71,3,2],[-9,6,54200,8,0,1],[11,4,3039,72,3,1],[9,5,54200,71,1,2],[10,5,54200,8,3,2],[13,2,54200,71,2,1],[12,4,54200,71,2,4],[14,-1,54200,71,3,2]])edge(n,c,x,z,y,r);
 for(let z=6;z<14;z++){
  if(z<10){edge(3710,70,4,z,2);edge(3710,70,4,z,3)}
  if(z===10||z===13){edge(3022,70,5,z===10?10:12,3);edge(3004,70,5,z,0);edge("3069b",84,5,z,4);}else edge(2431,z%3?84:70,4,z,4);
 }
 for(let x of [4,7]){
  edge(3710,70,x,10,3,1);
  for(let z of [10,13]){edge('3062b',70,x,z,0);edge("3062b",70,x,z,4);edge(6141,19,x,z,7)}
 }
 // The skiff is its own connected assembly on the water.
 edge(3034,272,-7,10,0,0,'keel');
 edge(3795,4,-6,10,1);edge('3023b',4,-7,10,1,1);
 edge('3069b',15,-5,10,2,1);edge(3003,15,-4,10,2);
 edge(3003,41,-4,10,5);edge(3022,15,-4,10,8);
 edge(87580,15,-4,10,9);at('3957a',0,-3,11,10);
 edge('3069b',19,-2,10,2,1);edge('3069b',19,-1,10,2,1);
 return p;
}
;

const soundSwitch=v=>{if(v!==undefined){allow=v;if(v)unlock()}return allow};
return {models,recipe,partShape,CAT,rgb,pal,def,width,depth,topOf,ports,joint,crossPlan,turn,graph,test,carried,without,transformed,fitHere,geometry,island,figureGeo,copy,smooth,clamp,lerp,note,unlock,sound,soundSwitch};
}
if(typeof module!=='undefined')module.exports=loadKit;
;
function makeCatalog(K) {
 const {models,CAT,island,width,depth,topOf,geometry,figureGeo}=K;
 const items={},src=island(),pieces=Object.keys(CAT);
 const groups={Brick:'Bricks',Plate:'Plates',Tile:'Tiles',House:'House parts',Roof:'Slopes',Round:'Round',Garden:'Garden',Technic:'Technic'};
 const paint={Brick:4,Plate:14,Tile:1,House:321,Roof:25,Round:15,Garden:2,Technic:72};
 function stamp(n,c,x=0,z=0,y=0,r=0){return {n:String(n),c,x,z,y,r}}
 function add(key,label,cat,sub,parts,tag=''){
   const item=items[key]={key,label,cat,sub,parts,tag};
   return item
 }
 function built(key,label,parts,sub='Structures'){
   const x=(Math.min(...parts.map(a=>a.x-width(a)/2))+Math.max(...parts.map(a=>a.x+width(a)/2)))/2;
   const z=(Math.min(...parts.map(a=>a.z-depth(a)/2))+Math.max(...parts.map(a=>a.z+depth(a)/2)))/2;
   const y=Math.min(...parts.map(a=>a.y));
   return add(key,label,'Kits',sub,parts.map(a=>stamp(a.n,a.c,a.x-x,a.z-z,a.y-y,a.r)),[...new Set(parts.map(a=>a.n))].join(' '))
 }
 built('cottage','Keeper’s house',src.slice(147,211));
 built('roof','Roof & chimney',src.slice(180,211));
 built('beacon','Lighthouse',src.slice(122,147));
 built('launch','Harbour tug',src.slice(294),'Harbour');
 built('pier','Jetty',[...src.slice(272,294),...[6.5,7.5,8.5,9.5].flatMap((z,i)=>[stamp(3009,70,6,z),stamp(3710,70,6,z,3),stamp(2431,i%2?84:70,6,z,4)])],'Harbour');
 const B=stamp;
 function wall(n=3,m=5){let p=[];for(let j=0;j<m;j++)for(let i=0;i<n;i++)p.push(B(3001,[4,15,25,15,4,14][j%6],4*i,0,j*3));return p}
 built('wall','Crash wall',wall(),'Track');
 built('stack','Brick stack',wall(1,4),'Track');
 built('barrier','Low barrier',[B(3001,25),B(3001,15,0,0,3),B(3069+'b',25,-1,.5,6),B(3069+'b',25,1,.5,6)],'Track');
 built('marker','Traffic cone',[B(3022,0),B(3941,25,0,0,1),B('4032a',15,0,0,4),B(3941,25,0,0,5)],'Track');
 built('gate','Archway',[...[-2.5,2.5].flatMap(x=>[0,3,6,9,12].map(y=>B('3005',y>10?15:19,x,0,y))),B(3307,19,0,0,15)],'Structures');
 built('hedge','Pine grove',[B(3032,326),B(3471,288,-2,0,1),B(3470,2,2,1,1),B(2435,2,0,-2,1)],'Garden');
 built('bloom','Flower patch',[B(3020,326),...[-1.5,-.5,.5,1.5].flatMap((x,i)=>[B(6141,2,x,i%2-.5,1),B(24866,[4,15,14,25][i],x,i%2-.5,2)])],'Garden');
 built('post','Lamp post',[B(6141,0),B('3062b',0,0,0,1),B('3062b',0,0,0,4),B('3062b',46,0,0,7),B(6141,0,0,0,10)],'Harbour');
 built('window','Window bay',[B(3009,19),B(60594,15,0,0,3),...[-2.5,2.5].flatMap(x=>[3,6,9].map(y=>B(3005,19,x,0,y))),B(3009,19,0,0,12)]);
 built('stair','Grandstand',[B(3032,71),B(3795,71,0,-1,1),B(3795,71,0,-1,2),B(3795,71,0,-1,3)],'Track');
 // Movable fixtures from the back yard. Courses use the same stud contacts
 // as individual parts so that taking a wall apart exposes its real studs.
 const kit=(id,title,pieces,section='Yard')=>built(id,title,pieces,section);
 function shed(){
  let out=[];
  for(let k=0;k<7;k++){
   const c=k===0||k===6?15:4;
   for(let x of [-6,0,6])out.push(B(2456,c,x,-5,k*3));
   for(let s of [-1,1]){
    out.push(B(3007,c,8*s,0,k*3,1));
    out.push(B(3001,c,7*s,5,k*3));
    out.push(B(3004,15,4*s,5.5,k*3));
   }
  }
  for(let x of [-6,0,6])out.push(B(2456,4,x,-5,21));
  out.push(B(3007,15,0,5,21));for(let s of [-1,1])out.push(B(3001,15,s*6,5,21),B(3004,15,s*8.5,5,21,1));
  for(let s of [-1,1])out.push(B(3007,4,8*s,0,21,1));
  for(let j=0;j<4;j++){
    for(let x of [-6,0,6])out.push(B(3033,j%2?72:0,x,0,24+j,1));
    if(!j)break;
  }
  for(let i=0;i<5;i++)for(let x of [-7.5,-4.5,-1.5,1.5,4.5,7.5])for(let side of [-1,1])
   out.push(B(3038,side===1?72:0,x,side*(5-i),25+i*3,side===1?2:0));
  return out
 }
 kit('barn','Red barn',shed(),'Structures');
 kit('silo','Grain silo',[...Array.from({length:9},(_,i)=>B(6222,i===0?72:i===7||i===6?4:15,0,0,3*i)),B('3943b',72,0,0,27),B('3942c',71,0,0,33),B(6141,4,0,0,39)],'Structures');
 kit('hay','Hay bales',[B(3001,191),B(3001,14,0,0,3),B(3020,191,0,0,6),B('3069b',14,0,-.5,7),B('3069b',14,0,.5,7)]);
 kit('bin','Cargo pallet',[B(3032,70),...[-2,0,2].flatMap(x=>[-1,1].map(z=>B(3003,x===0?4:25,x,z,1))),...[-1,1].map(z=>B(3795,19,0,z,4))]);
 kit('box','Freight crate',[B(3022,70),B(3003,84,0,0,1),B(3003,19,0,0,4),B(3022,70,0,0,7)]);
 kit('flightflag','Wind sock',[B('4032a',71),B('43888',15,.5,.5,1),B('43888',15,.5,.5,19),B(3010,4,2,.5,37),B(3622,15,3.5,.5,40),B(3004,4,5,.5,43)],'Airfield');
 kit('stripe','Runway light',[B(3022,0),B(3941,14,0,0,1),B(18674,46,0,0,4)],'Airfield');
 kit('signal','Signal buoy',[B(6222,4),B('3943b',15,0,0,3),B(3941,4,0,0,9),B('3062b',46,.5,.5,12),B(6141,4,.5,.5,15)],'Harbour');
 kit('lookout','Control tower',[
 ...Array.from({length:10},(_,i)=>B(6222,(i===1||i===7)?1:15,0,0,i*3)),
 B(3958,72,0,0,30),...[-2.5,2.5].map(z=>B(3009,1,0,z,31)),
 ...[-2.5,2.5].map(x=>B(3010,1,x,0,31,1)),
 ...[-2.5,2.5].map(z=>B(60594,47,0,z,34)),
 ...[-2.5,2.5].map(x=>B(60594,47,x,0,34,1)),
 ...[-2.5,2.5].flatMap(x=>[-2.5,2.5].flatMap(z=>[34,37,40].map(h=>B(3005,15,x,z,h)))),
 B(41539,1,0,0,43),B('4032a',15,0,0,44),B('3957a',0,.5,.5,45)
  ],'Airfield');
 kit('side','Paddock fence',[B(3460,70),B(3633,15,-2,0,1),B(3633,15,2,0,1)]);
 kit('stop','Track finish',[...[-9.5,9.5].flatMap(x=>[0,18].map(y=>B('43888',15,x,0,y))),
 B(6111,0,-5,0,36),B(6111,15,5,0,36),...Array.from({length:10},(_,i)=>B(3004,i%2?15:0,-9+i*2,0,39)),
 ...Array.from({length:10},(_,i)=>B(3004,i%2?0:15,-9+i*2,0,42))],'Track');
 kit('fir','Tall fir',[B(3941,70),B(3941,70,0,0,3),B(3471,288,0,0,6)],'Garden');
 kit('sunset','Maple',[B(3941,70),B(3941,70,0,0,3),B(3470,25,0,0,6)],'Garden');
 kit('fig','Fig tree',[B(3941,70),B(3941,70,0,0,3),B(3470,2,0,0,6)],'Garden');
 kit('fire','Fire barrel',[B('4032a',0),B(3941,4,0,0,1),B('4032a',0,0,0,4),B(3941,4,0,0,5),B(18674,0,0,0,8)]);
 kit('leaf','Fallen leaves',[B(32607,191)],'Garden');
 const orig=Object.entries(models), spares={};
 for(const [name,model] of orig){
   const cat=model.cat==='person'?'Minifigs':model.cat==='prop'&&name!=='Trailer'?'Animals':'Vehicles';
   let sub=({person:'Crew',land:'Ground',air:'Air',sea:'Water',prop:name==='Trailer'?'Ground':'Animals'})[model.cat];
   if(cat==='Minifigs')sub=Object.keys(items).filter(n=>items[n].cat==='Minifigs').length<24?'Islanders':'Studio';
   add(name,name,cat,sub,[{name,x:0,z:0,y:0,r:0,a:-Math.PI}],model.ref+' '+model.src+' '+(name==='Floatplane'?'seaplane aircraft':''));
   for(let [n,c] of model.parts){
     const id=n.replace(/\.dat$/i,'');
     if(CAT[id])continue;
     if(!spares[id])spares[id]={n,c,src:new Set(),sub:cat==='Minifigs'?'Wardrobe':cat==='Animals'?'Animals':'Vehicle parts'};
     spares[id].src.add(name);
   }
 }
 for(let id of pieces){
   let d=CAT[id];
   let label=d.name.replace(' without Sill','').split(/ with | and | without /)[0];
   let c=({'3471':288,'33291':14,'24866':4,'60592':15,'3633':15,'3004':1,'3005':25,'3062b':70,'3037':4,'3957a':0,'6141':14,'4589':25,'2435':288})[id]??paint[d.fam];
   add(id,label,'Parts',groups[d.fam],[stamp(id,c)],d.name+' '+d.tax.join(' '));
 }
 const wheel=['3641','6015','30391','56898','55981','56904','6014','2346','4624','4600','3464','59895'];
 for(let [id,{n,c,src,sub}] of Object.entries(spares)){
   let key='@'+id;
   if(wheel.includes(id))sub='Wheels';
   let label=(/^3626/.test(id)?'Head':/^973/.test(id)?'Torso':sub==='Wheels'?'Wheel':sub==='Wardrobe'?'Kit':sub==='Animals'?'Animal':'Part')+' '+id;
   models[key]={parts:[[n,c,0,0,0,1,0,0,0,1,0,0,0,1]],cat:'component',tint:c};
   add(key,label,'Spare parts',sub,[{x:0,y:0,z:0,r:0,a:0,name:key}], [...src].join(' ')+' '+id);
 }
 let all=Object.values(items);
 return {items,all,stamp};
}
if(typeof module!=='undefined')module.exports=makeCatalog;

;
/* Orthographic triangle renderer. The z buffer, picking and light map share
   the source DAT coordinates. It also runs on devices without WebGL. */
function optics(K){
 const {clamp,geometry,rgb}=K,PI=Math.PI;
 const canvas=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
 const ink={0:'#171922',1:'#1164ce',2:'#008443',3:'#008285',4:'#ed2417',10:'#62ae28',14:'#ffc512',15:'#fffef9',18:'#ffe6a5',19:'#f3cd93',28:'#b6946b',41:'#55bdd4',46:'#ffcf32',70:'#974522',71:'#a9b0b5',72:'#606573',84:'#ce8144',272:'#153562',288:'#07633d',320:'#bf1911',326:'#90b939'};
 function camera(x,y,scale,yaw,pitch){
   const s=Math.sin(yaw),c=Math.cos(yaw),sp=Math.sin(pitch),cp=Math.cos(pitch);
   const project=(u,h,v)=>({x:x+(u*c-v*s)*scale,y:y+((u*s+v*c)*sp-h*cp)*scale});
   const plane=(a,b,h=0)=>{const u=(a-x)/scale,v=((b-y)/scale+h*cp)/sp;return {x:u*c+v*s,z:-u*s+v*c}};
   return {x,y,scale,yaw,pitch,s,c,sp,cp,project,plane}
 }
 const shadowSize=1820,ss=shadowSize/200,sh=new Float32Array(shadowSize*shadowSize),vx=-.59,vz=.38;
 const tri=new Float64Array(9);let sx=0,sz=0;
 function lightMap(rows,x=0,z=0){
   sx=x;sz=z;
   sh.fill(-50);
   for(const a of rows){
     if(Math.abs(a.x-sx)>131||Math.abs(a.z-sz)>131)continue;
     const geo=a.geo||geometry(a.n),p=geo.attributes.position.array,m=a.dim||1;
     const sin=Math.sin(a.r*PI/2)*m,cos=Math.cos(a.r*PI/2)*m;
     for(let i=0;i<p.length;i+=9){
       for(let j=0;j<9;j+=3){
          const x=p[i+j],h=p[i+j+1]*m+a.y*.4,z=p[i+j+2];
          tri[j]=(x*cos-z*sin+a.x-h*vx+100-sx)*ss;
          tri[j+1]=(z*cos+x*sin+a.z-h*vz+100-sz)*ss;
          tri[j+2]=h
       }
       const x0=tri[0],y0=tri[1],x1=tri[3],y1=tri[4],x2=tri[6],y2=tri[7];
       const ex=x1-x0,ey=y1-y0,fx=x2-x0,fy=y2-y0,d=ex*fy-ey*fx;
       if(d>-.0001&&!a.geo||Math.abs(d)<.0001)continue;
       const l=Math.max(0,Math.ceil(Math.min(x0,x1,x2))),r=Math.min(shadowSize-1,Math.floor(Math.max(x0,x1,x2))),t=Math.max(0,Math.ceil(Math.min(y0,y1,y2))),b=Math.min(shadowSize-1,Math.floor(Math.max(y0,y1,y2)));
       const ux=fy/d,uy=-fx/d,vx0=-ey/d,vy=ex/d;
       for(let y=t;y<=b;y++){
          let u=(l-x0)*ux+(y-y0)*uy,v=(l-x0)*vx0+(y-y0)*vy;
          for(let x=l;x<=r;x++,u+=ux,v+=vx0){
             if(u<0||v<0||u+v>1)continue;
             let h=tri[2]+(tri[5]-tri[2])*u+(tri[8]-tri[2])*v,k=y*shadowSize+x;
             if(h>sh[k])sh[k]=h
          }
       }
     }
   }
 }
 const colors=new Map;
 function pigment(c){
   if(!colors.has(c)){const n=parseInt((ink[c]||rgb(c)).slice(1),16);colors.set(c,[n>>16,(n>>8)&255,n&255])}
   return colors.get(c)
 }
 const toByte=x=>x<.0031308?x*3294.6:269*Math.pow(x,1/2.4)-14;
 function paint(frame,rows,C,off=0){
   const {data,depth,who,w,h,night}=frame,{s,c,cp,sp,x:ox,y:oy,scale}=C;
   const hx=vx*.817+s*cp,hy=.817+sp,hz=vz*.817+c*cp,hh=1/Math.hypot(hx,hy,hz);
   let id=off;
   for(const a of rows){
    id++;
    const g=a.geo||geometry(a.n),pt=g.attributes.position.array,no=g.attributes.normal.array,co=g.attributes.color?.array,art=g.art,uv=art&&g.attributes.uv.array,wi=art?.img.width,ht=art?.img.height,pix=art?.pixels;
    const cos=Math.cos(a.r*PI/2),sin=Math.sin(a.r*PI/2),dim=a.dim||1;
    const x0=ox+scale*(c*a.x-s*a.z),z0=s*a.x+c*a.z,y0=oy+scale*(sp*z0-cp*a.y*.4),d0=cp*z0+sp*a.y*.4;
    if(!a.land&&a.ref){
     const e=(g.boundingSphere?.radius||28)*scale*2.3;
     if(x0< -e||x0>w+e||y0< -e||y0>h+e)continue
    }
    const ux=(cos*c-sin*s)*dim,vx1=(cos*s+sin*c)*dim,uy=sp*vx1,vy=sp*ux;
    const [cr,cg,cb]=pigment(a.c),bulb=a.c===46;
    for(let i=0;i<pt.length;i+=9){
      for(let k=0;k<9;k+=3){
        const x=pt[i+k],z=pt[i+k+2],y=pt[i+k+1]*dim;
        tri[k]=x0+scale*(ux*x-vx1*z);
        tri[k+1]=y0+scale*(uy*x+vy*z-cp*y);
        tri[k+2]=d0+cp*(vx1*x+ux*z)+sp*y
      }
      const ax=tri[0],ay=tri[1],az=tri[2],bx=tri[3],by=tri[4],bz=tri[5],cx=tri[6],cy=tri[7],cz=tri[8];
      const ex=bx-ax,ey=by-ay,fx=cx-ax,fy=cy-ay,d=ex*fy-ey*fx;
      if(d>=-.00001&&!a.geo||Math.abs(d)<.00001)continue;
      let l=Math.max(0,Math.ceil(Math.min(ax,bx,cx))),r=Math.min(w-1,Math.floor(Math.max(ax,bx,cx)));
      let t=Math.max(0,Math.ceil(Math.min(ay,by,cy))),b=Math.min(h-1,Math.floor(Math.max(ay,by,cy)));
      if(l>r||t>b)continue;
      if(l===r&&t===b&&((l-ax)*fy-(t-ay)*fx)*d<0)continue;
      const side=d>0?-1:1;
      const X=(no[i]*cos-no[i+2]*sin)*side,Y=no[i+1]*side,Z=(no[i]*sin+no[i+2]*cos)*side;
      const f=Math.max(0,(Y+X*vx+Z*vz)*.817);
      const back=Math.max(0,.5*X+.55*Y-.65*Z);
      const diff=(.616+.45*f+.118*Y+.18*back);
      const spec=Math.pow(Math.max(0,(X*hx+Y*hy+Z*hz)*hh),32)*69;
      const gleam=Math.max(0,1-((s*X+c*Z)*cp+Y*sp));
      let shine=Math.min(46,spec+5*back+gleam**4*31+Math.max(0,Y)*6);
      let base=a.geo?1:.45+.55*co[i];
      let red=bulb?255:(a.geo?art?255:toByte(co[i]):cr)*diff*base+shine;
      let green=bulb?209:(a.geo?art?255:toByte(co[i+1]):cg)*diff*base+shine;
      let blue=bulb?67:(a.geo?art?255:toByte(co[i+2]):cb)*diff*base+shine+Math.max(0,1-f)*5;
      if(a.ghost){red=red*.35+63;green=green*.33+162;blue=blue*.35+155}
      if(night&&!bulb){red=red*.45+1;green=green*.61+3;blue=blue*.86+7}
      const au=fy/d,bu=-fx/d,av=-ey/d,bv=ex/d;
      for(let y=t;y<=b;y++){
        let u=(l-ax)*au+(y-ay)*bu,v=(l-ax)*av+(y-ay)*bv;
        for(let x=l;x<=r;x++,u+=au,v+=av){
           if(u<-.00001||v<-.00001||u+v>1.00001)continue;
           const k=y*w+x,h0=az+(bz-az)*u+(cz-az)*v;
           if(h0<depth[k])continue;
           if(art){
             let jt=i/3*2,xx=uv[jt]*(1-u-v)+uv[jt+2]*u+uv[jt+4]*v,yy=1-(uv[jt+1]*(1-u-v)+uv[jt+3]*u+uv[jt+5]*v);
             const ix=4*(clamp(Math.floor(yy*ht),0,ht-1)*wi+clamp(Math.floor(xx*wi),0,wi-1));
             if(pix[ix+3]<99)continue;
             red=pix[ix];green=pix[ix+1];blue=pix[ix+2]
           }
           depth[k]=h0;who[k]=id;
           const j=k*4;data[j]=red;data[j+1]=green;data[j+2]=blue;data[j+3]=255;
        }
      }
    }
   }
 }
 function finish(frame,C,light,shadow=true,fast=false){
   const {data,depth,who,w,h,night}=frame,{s,c,cp,sp,x:ox,y:oy,scale}=C;
   const inv=1/scale,eps=inv*1.8;
   for(let y=1;y<h-1;y++)for(let x=1,k=y*w+x;x<w-1;x++,k++){
     const d=depth[k];if(d<-190)continue;
     const u=(x-ox)*inv,v=(y-oy)*inv,b=v*sp+d*cp,a=d*sp-v*cp;
     const X=u*c+b*s,Z=-u*s+b*c;
     let hit=0;
     if(shadow){
       const tx=Math.round((X-vx*a+100-sx)*ss),tz=Math.round((Z-vz*a+100-sz)*ss);
       const j=tz*shadowSize+tx,dh=a+.092;
       if(sh[j]>dh)hit+=.32;
       if(sh[j+1]>dh)hit+=.17;
       if(sh[j-1]>dh)hit+=.17;
       if(sh[j+shadowSize]>dh)hit+=.17;
       if(sh[j-shadowSize]>dh)hit+=.17;
     }
     let ao=0,rim=0;
     if(!fast){
       if(depth[k-1]>d+eps)ao++;
       if(depth[k+1]>d+eps)ao++;
       if(depth[k+w]>d+eps)ao++;
       if(depth[k-w]>d+eps)ao++;
       if(depth[k-1]<d-eps||depth[k-w]<d-eps)rim=16;
       if(who[k+w]!==who[k]||who[k+1]!==who[k])ao+=1.35
     }
     let lamp=0;
     if(light){
       const d2=(X-light.x)**2+(Z-light.z)**2+(a-light.y)**2;
       if(d2<50)lamp=(night?1:.52)*Math.max(0,7/(5+d2)-.13)
     }
     const q=1-ao*.078,j=k*4;
     data[j]=data[j]*q*(1-hit*.32)+rim+lamp*112;
     data[j+1]=data[j+1]*q*(1-hit*.29)+rim+lamp*64;
     data[j+2]=data[j+2]*q*(1-hit*.22)+rim+lamp*9;
   }
 }
 function buffer(w,h,night=false){
   const pic=new ImageData(w,h);
   return {pic,data:pic.data,depth:new Float32Array(w*h).fill(-200),who:new Uint16Array(w*h),w,h,night}
 }
 const partCache=new Map();
 function mini(a,yaw=.41,pitch=.56){
    const id=[a.n,a.c,a.geo?.key,a.r,yaw,pitch].join('/');
    if(partCache.has(id))return partCache.get(id);
    const g=a.geo||geometry(a.n),pos=g.attributes.position.array;
    const c=camera(0,0,1,yaw+a.r*PI/2,pitch);
    let l=1e5,t=l,r=-l,b=r;
    for(let i=0;i<pos.length;i+=3){
       let {x,y}=c.project(pos[i],pos[i+1],pos[i+2]);
       l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)
    }
    let s=370/Math.max(r-l,b-t);
    let w=Math.ceil((r-l)*s+8),h=Math.ceil((b-t)*s+8),cv=canvas(w,h),f=buffer(w,h);
    const cam=camera(4-l*s,4-t*s,s,yaw,pitch);
    paint(f,[{...a,x:0,y:0,z:0,dim:1}],cam);finish(f,cam,null,false);
    cv.getContext('2d').putImageData(f.pic,0,0);
    let pic={cv,ratio:w/h,span:Math.max(r-l,b-t)};
    if(partCache.size>56)partCache.delete(partCache.keys().next().value);
    partCache.set(id,pic);return pic
 }
 function reflection(rows,C,W,H,night){
   const dpr=Math.min(.55,730/W);
   let w=Math.ceil(W*dpr),h=Math.ceil(H*dpr);
   const a=buffer(w,h,night);
   paint(a,rows,camera(C.x*dpr,(H-C.y)*dpr,C.scale*dpr,C.yaw,-C.pitch));
   const cv=canvas(w,h);
   cv.getContext('2d').putImageData(a.pic,0,0);
   return cv;
 }
 return {canvas,camera,lightMap,buffer,paint,finish,mini,reflection}
}

;
/* A light field in the water, with small moving glints over the slower swell. */
function tide(K,sea,foam){
 const {lerp,clamp,smooth}=K,pi=Math.PI*2;
 let reflected=null,ripples=[],glints=[],W,H,night,ctx=foam.getContext('2d'),base;
 let seed=58685;
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
 const noise=Float32Array.from({length:65536},()=>rand()*2-1);
 function n(x,y){
   let a=Math.floor(x),b=Math.floor(y),i=a&255,j=(a+1)&255,k=(b&255)*256,l=((b+1)&255)*256;
   let f=x-a,g=y-b;f=f*f*(3-2*f);g=g*g*(3-2*g);
   return lerp(lerp(noise[k+i],noise[k+j],f),lerp(noise[l+i],noise[l+j],f),g)
 }
 function resize(w,h,dark){
   if(W===w&&H===h&&night===dark)return;
   W=w;H=h;night=dark;seed=548;glints=[];
   const step=Math.min(1.4,1410/W,1410/H);
   let q=sea.getContext('2d'),sw=sea.width=Math.round(W*step),sh=sea.height=Math.round(H*step);
   let img=q.createImageData(sw,sh),p=img.data;
   const deep=night?[3,15,37]:[1,58,75],lit=night?[5,64,90]:[11,160,161],surf=night?[63,147,169]:[125,226,209];
   let scale=Math.max(500,Math.min(1150,(W+H)*.5))*step;
   for(let j=0,i=0;j<sh;j++)for(let k=0;k<sw;k++,i+=4){
     let a=k/sw,b=j/sh;
     let x=k/scale*12,y=j/scale*30;
     let u=x+n(x*.7,y*.4)*.45+.11*n(x*2,y*1.6);
     let v=y+.43*n(x*1.5,y*.8)+n(x*.41,y*.42)*.85+.12*n(x*4,y*1.8)+x*.48;
     let wave=.52*n(u*.7,v*1.32)+.31*n(u*1.3,v*2.46)+.15*n(u*4,v*5.1)+.05*n(u*8,v*9);
     let d=Math.hypot((a-.495)*1.29,(b-.47)*1.6);
     let tone=1-smooth(.06,.91,d)*.98+.1*n(x*.31,y*.28)+.1*wave+.02*(rand()-.5);
     let glitter=Math.max(0,wave-.07)**2*(.42+.85*smooth(.55,0,d))+.017*n(u*4,v*8);
     for(let m=0;m<3;m++)p[i+m]=lerp(lerp(deep[m],lit[m],tone),surf[m],glitter);
     p[i+3]=255;
     if(wave>.45&&rand()>.991)glints.push({x:k/step,y:j/step,i:rand()*6,r:rand()*4+.6})
   }
   q.putImageData(img,0,0);
 }
 function rings(x,y,k=1){ripples.push({x,y,k,t:performance.now()})}
 function pool(p,w,h,opacity,color='#021c2e'){
   ctx.save();ctx.translate(p.x,p.y);ctx.scale(w,h);
   let grad=ctx.createRadialGradient(0,0,.12,0,0,1);
   grad.addColorStop(0,color);grad.addColorStop(.58,color+'c7');grad.addColorStop(1,color+'00');
   ctx.fillStyle=grad;ctx.globalAlpha=opacity;ctx.fillRect(-1,-1,2,2);ctx.restore()
 }
 function draw(t,C,S,dpr){
   ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);
   ctx.fillStyle=night?'#91dfec':'#f6fff9';
   for(let a of glints){
     const u=Math.max(0,Math.sin(t*.0013+a.i+a.x*.013)*Math.cos(a.y*.013+t*.0007+a.i))**4;
     if(u<.05)continue;
     ctx.globalAlpha=u*.55;
     ctx.beginPath();ctx.ellipse(a.x+u,a.y,a.r*(.35+u),.35+u*.56,-.15,0,pi);ctx.fill()
   }
   ctx.globalAlpha=1;
   const q=C.scale;
   for(let b of S.isles||[]){
      const p=C.project(b.x,-.6,b.z);
      const x=q*Math.hypot(b.u*C.c,b.v*C.s),y=q*Math.hypot(b.u*C.s,b.v*C.c)*C.sp;
      if(p.x+x*1.55<0||p.x-x*1.55>W||p.y+y*1.55<0||p.y-y*1.55>H)continue;
      pool(p,x*1.51,y*1.51,.74,'#2dd8c8');
      pool({x:p.x+x*.02,y:p.y+y*.12},x*1.22,y*1.21,.69);
      if(b.x===-135){
        for(let i=0;i<3;i++){
          let r=(i/3+t*.00018)%1;
          ctx.lineWidth=1.1;ctx.strokeStyle='rgba(225,255,248,'+(.38*(1-r))+')';
          ctx.beginPath();ctx.ellipse(p.x,p.y,(15.1+r*2.8)*q,(14+r*2.8)*q*C.sp,0,.18+i*1.92,.88+i*1.92);ctx.stroke()
        }
      }
   }
   if(!S.isles)for(let side of [-1,1]){
     const a=C.project(11.7*side,0,0);
     pool(a,13*q,10*q*C.sp,.43,'#14dec9');
     let b=C.project(11.7*side+.35,-.36,-.5);
     pool(b,10.5*q,10.4*q*C.sp,.83);
     let p=C.project(11.7*side,0,0);
     for(let i=0;i<3;i++){
       let r=(i/3+t*.000156)%1;
       ctx.lineWidth=1.2;ctx.strokeStyle='rgba(193,255,245,'+(.32*(1-r))+')';
       ctx.beginPath();ctx.ellipse(p.x,p.y,(8.1+r*2)*q,(8.08+r*2)*q*C.sp,0,.86+i*1.68,.86+i*1.68+.7);ctx.stroke()
     }
   }
   if(reflected){
     ctx.save();
     const slide=reflected.height,wt=reflected.width;
     ctx.globalAlpha=night?.11:.145;ctx.translate(0,H);ctx.scale(1,-1);
     for(let j=0;j<slide;j+=2){
       const wv=Math.sin(j*.45+.0013*t)*3.8+Math.sin(j*2.17+t*.0011)*3+Math.cos(j*.22+t*.0021)*1.7;
       ctx.drawImage(reflected,0,j,wt,2,wv,j*H/slide,W,2*H/slide+.45)
     }
     ctx.restore()
   }
   const b=S.boat;
   let r=C.project(b.x,0,b.z);
   pool(r,q*6,q*4.2*C.sp,.71);
   for(let i=0;i<3;i++){
      let f=(i/3+t*.00035)%1;
      ctx.strokeStyle='rgba(199,255,248,'+(.44*(1-f))+')';ctx.lineWidth=1.35;
      for(let sign of [-1,1]){
        let u=sign===-1?Math.PI:0;
        ctx.beginPath();for(let a=-1;a<=1;a+=.08){
           let s=C.project(b.x+Math.cos(a+u)*(5.05+f*1.7),0,b.z+Math.sin(a+u)*(2.23+f*.92));
           if(a===-1)ctx.moveTo(s.x,s.y);else ctx.lineTo(s.x,s.y)
        }ctx.stroke();
      }
   }
   ripples=ripples.filter(a=>t-a.t<1150);
   for(let a of ripples){let f=(t-a.t)/1150;if(f<0)continue;
     let p=C.project(a.x,0,a.y);
     ctx.strokeStyle='rgba(255,255,238,'+(1-f)*.7+')';ctx.lineWidth=1.5;
     ctx.beginPath();ctx.ellipse(p.x,p.y,q*(.1+f*4)*a.k,q*C.sp*(.1+f*4)*a.k,0,0,pi);ctx.stroke()
   }
 }
 return {resize,draw,rings,invalidate:()=>{W=0},reflect:img=>{reflected=img}}
}

;window.mailStage(70,"Winding the ribbon…");
