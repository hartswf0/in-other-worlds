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
function morphPart(parts,id,n,g=graph(parts)){
 const a=g.get(id)?.a;if(!a||!CAT[n])return null;
 const f=def(a),d=CAT[n];
 const k=(width(a)===d.w&&depth(a)===d.d)?a.r%2?0:a.r:(width(a)===d.d&&depth(a)===d.w)?a.r%2?a.r:1:null;
 if(k==null)return null;
 const above=new Set(carried(g,id,true).map(x=>x.id)),dy=d.h-f.h;
 const out=parts.map(b=>b.id===id?{...a,n,r:k}:above.has(b.id)?{...b,y:b.y+dy}:b);
 return test(out).length?null:out;
}
function ldrawLine(b){
 const [cx,oy,cz]=def(b).offset,[x,z]=turn(cx,cz,b.r);
 return ['1',b.c,20*b.x-x,-8*b.y-oy,b.z*20-z,['1 0 0 0 1 0 0 0 1','0 0 -1 0 1 0 1 0 0','-1 0 0 0 1 0 0 0 -1','0 0 1 0 1 0 -1 0 0'][b.r],b.n+'.dat'].join(' ');
}
function parsePose(s,id){
 const a=s.trim().split(/\s+/),n=a[14]?.replace(/\.dat$/i,'').toLowerCase();
 if(a[0]!=='1'||!CAT[n]||!pal[a[1]]&&!/^0x2[\da-f]{6}$/i.test(a[1]))return null;
 const mat=a.slice(5,14).map(Number).join(' '),r=['1 0 0 0 1 0 0 0 1','0 0 -1 0 1 0 1 0 0','-1 0 0 0 1 0 0 0 -1','0 0 1 0 1 0 -1 0 0'].indexOf(mat);
 if(r===-1)return null;
 const [cx,oy,cz]=CAT[n].offset,[x,z]=turn(cx,cz,r);
 return {id,n,r,c:pal[a[1]]?Number(a[1]):a[1],x:(+a[2]+x)/20,y:(-a[3]-oy)/8,z:(+a[4]+z)/20};
}
;
;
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
// Orthographic z buffer used for miniature instances and for machines without WebGL.
function raster(cv,parts,cam,mode='mini'){
 const w=cv.width,h=cv.height,ctx=cv.getContext('2d'),pic=ctx.createImageData(w,h);
 const data=pic.data,dep=new Float32Array(w*h);dep.fill(-1e6);
 const ca=Math.cos(cam.yaw),sa=Math.sin(cam.yaw),cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch);
 const ox=cam.cx||0,oy=cam.cy||0,oz=cam.cz||0;
 const scale=cam.scale;
 const scenery=mode==='world'&&stageActive()&&!spread;
 const sig=scenery?[w,h,cam.cx,cam.cy,cam.cz,cam.yaw,cam.pitch,cam.scale].join():null;
 if(scenery&&staticPixels?.sig===sig){data.set(staticPixels.pixels);dep.set(staticPixels.z)}
 else if(scenery){for(const a of stageParts)drawRecord(a);staticPixels={sig,pixels:data.slice(),z:dep.slice()}}
 for(const a of parts)drawRecord(a);
 function drawRecord(a){
  const g=a.geo||geometry(a.n),pt=g.attributes.position.array,no=g.attributes.normal.array;
  const cos=Math.cos(a.r*PI/2),sin=Math.sin(a.r*PI/2);
  const base=rgb(a.c),cr=parseInt(base.slice(1,3),16),cg=parseInt(base.slice(3,5),16),cb=parseInt(base.slice(5),16);
  const dim=a.dim||1,co=g.attributes.color.array;let tri=new Float64Array(9);
  for(let i=0;i<pt.length;i+=9){
   for(let k=0;k<9;k+=3){
    const x=(pt[i+k]*cos-pt[i+k+2]*sin)*dim+a.x-ox,y=pt[i+k+1]*dim+a.y*.4-oy,z=(pt[i+k]*sin+pt[i+k+2]*cos)*dim+a.z-oz;
    const depth=x*sa+z*ca;
    tri[k]=w/2+scale*(x*ca-z*sa);
    tri[k+1]=h/2-scale*(y*cp-depth*sp);
    tri[k+2]=y*sp+depth*cp;
   }
   let ax=tri[0],ay=tri[1],az=tri[2],bx=tri[3],by=tri[4],bz=tri[5],cx=tri[6],cy=tri[7],cz=tri[8];
   const det=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay);
   if(a.geo?Math.abs(det)<1e-6:det>=-1e-6)continue;
   const l=Math.max(0,Math.floor(Math.min(ax,bx,cx))),r=Math.min(w-1,Math.ceil(Math.max(ax,bx,cx)));
   const t=Math.max(0,Math.floor(Math.min(ay,by,cy))),b=Math.min(h-1,Math.ceil(Math.max(ay,by,cy)));
   const X=no[i]*cos-no[i+2]*sin,Y=no[i+1],Z=no[i]*sin+no[i+2]*cos;
   const side=det>0?-1:1;
   const q=Math.max(.47,.673+.43*Math.max(0,(Y*.82-X*.48+Z*.34)*side)+Y*.06*side);
   const rr=a.geo?co[i]*255:cr,gg=a.geo?co[i+1]*255:cg,bb=a.geo?co[i+2]*255:cb;
   let shine=Math.max(0,12*Y);
   for(let y=t;y<=b;y++)for(let x=l;x<=r;x++){
    const u=((x+.5-ax)*(cy-ay)-(y+.5-ay)*(cx-ax))/det;
    const v=((bx-ax)*(y+.5-ay)-(by-ay)*(x+.5-ax))/det;
    if(u<0||v<0||u+v>1)continue;
    let j=y*w+x,deep=az+(bz-az)*u+(cz-az)*v;
    if(deep<dep[j])continue;dep[j]=deep;
    let f=j*4;data[f]=q*rr+shine;data[f+1]=q*gg+shine;data[f+2]=q*bb+shine;data[f+3]=255;
   }
  }
 }
 ctx.putImageData(pic,0,0);
}
function fitFor(p,yaw,pitch,w,h,precise=false){
 let x0=1e5,x1=-1e5,y0=1e5,y1=-1e5,d0=1e5,d1=-1e5;
 let u=Math.cos(yaw),v=Math.sin(yaw),s=Math.sin(pitch),c=Math.cos(pitch);
 function include(x,y,z){
  const X=u*x-v*z,D=v*x+u*z,Y=y*c-D*s,Q=D*c+y*s;
  x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y);d0=Math.min(d0,Q);d1=Math.max(d1,Q);
 }
 for(let a of p){
  const f=geometry(a.n),bb=f.boundingBox;
  if(precise&&p.length<35){
   const k=f.attributes.position.array;
   for(let i=0;i<k.length;i+=3){const [x,z]=turn(k[i],k[i+2],a.r);include(a.x+x,a.y*.4+k[i+1],a.z+z)}
  }else{
   for(let j=0;j<8;j++){
    let [x,z]=turn(j&1?bb.min.x:bb.max.x,j&2?bb.min.z:bb.max.z,a.r);
    include(a.x+x,a.y*.4+(j&4?bb.min.y:bb.max.y),a.z+z)
   }
  }
 }
 if(!p.length){x0=-8;x1=8;y0=-5;y1=5;d0=d1=0}
 const X=(x0+x1)/2,Y=(y0+y1)/2,D=(d0+d1)/2,k=D*c-Y*s;
 return {yaw,pitch,cx:X*u+v*k,cy:Y*c+D*s,cz:-v*X+u*k,scale:Math.min(w/Math.max(.2,x1-x0),h/Math.max(.2,y1-y0))};
}
;
;
// Resolve the donor models with colour inheritance and back-face certification.
// Each garment is still an individual type-1 file. Flatten only for drawing.
const {models,files:donorFiles}=await new Response(new Blob([Uint8Array.from(atob(window.LandingData),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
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
  let [n,c,...matrix]=parts[i];
  if(a.topless&&a.name==='Town car'&&(matrix[1]===-96||n==='4214.dat'||n==='3823.dat'&&matrix[2]>0))continue;
  if(!isPerson(a)&&a.tint!=null&&c===model.tint)c=a.tint;
  let m=type1(matrix);
  if(isPerson(a)){
   function swing(x,y,z,theta){m.premultiply(new M().makeTranslation(-x,-y,-z)).premultiply(new M().makeRotationX(theta)).premultiply(new M().makeTranslation(x,y,z))}
   if(a.step&&(i===1||i===2))swing(0,-28,0,(i===1?1:-1)*a.step*.43);
   if(seated&&(i===1||i===2))swing(0,-28,0,-PI/2);
   if(i>=4&&i<=7&&(seated||a.wave&&i<=5))swing(0,-63,0,seated?-.93:-2.3);
  }
  output.push({n,c,m})
 }
 return output
}
const paintCache=new Map();
function plastic(c){
 if(!paintCache.has(c))paintCache.set(c,new T.Color(modelColour(c)));
 return paintCache.get(c)
}
function figureGeo(a,seated=false){
 const key=[a.name,a.face,a.coat,a.hat,a.pants,a.step,a.tint,a.wave,seated,a.topless].join(':');
 if(prints.has(key))return prints.get(key);
 let rows=recipe(a,seated),npts=rows.reduce((z,p)=>z+partShape(p.n).xyz.length,0);
 let pos=new Float32Array(npts),cols=new Float32Array(npts);
 let index=0,v=new V();
 for(const {n,c,m} of rows){
  const {xyz,col}=partShape(n),rev=m.determinant()>0;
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
 geom.translate(-center.x,-center.y,-center.z);geom.computeVertexNormals();geom.computeBoundingSphere();
 geom.anchor=center;geom.span=geom.boundingBox.getSize(new V());geom.key=key;
 prints.set(key,geom);
 // Keep very large variations from accumulating in the GPU cache.
 if(prints.size>54){const oldest=prints.keys().next().value;prints.get(oldest).dispose();prints.delete(oldest)}
 return geom
}
;
const nextModel=window.LandingRanks,atlasImages=window.WorldImages;
const orderedNums=Object.keys(CAT).sort();
function nextRank(history){
 const m=nextModel,h=history.slice(-16),b=h.at(-1)||'_',a=h.at(-2)||'_';
 const big=m.bi[b]||{},tri=m.tri[a+' '+b]||{},sum=d=>Object.values(d).reduce((x,y)=>x+y,0);
 const u=sum(m.prior)+.1*orderedNums.length,v=sum(big)+8,w=sum(tri)+12;
 let local={},pair={};
 for(let i=1;i<history.length;i++){
  const n=history[i];
  if(history[i-1]===b){
   local[n]=(local[n]||0)+1;
   if(i>1&&history[i-2]===a)pair[n]=(pair[n]||0)+1
  }
 }
 const val=orderedNums.map(n=>{
  const p=((m.prior[n]||0)+.1)/u,bi=((big[n]||0)+8*p)/v,t=((tri[n]||0)+12*bi)/w;
  const z=[Math.log(p),Math.log(bi),Math.log(t),...[1,2,3,4].map(j=>Number(h.at(-j)===n)),
   h.slice(-5).filter(x=>x===n).length,h.filter(x=>x===n).length,+(b===n&&a===b),+(b===n&&a===b&&b===h.at(-3)),
   Math.log1p(local[n]||0),Math.log1p(pair[n]||0),+(a===n&&h.at(-3)===b&&h.at(-4)===a)];
  return {n,score:z.reduce((s,x,j)=>s+x*m.weights[j],0)}
 });
 return val.sort((x,y)=>y.score-x.score)
}
;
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
;
function lightRig(){
 const opts={alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'};
 const gl=world.getContext('webgl2',opts)||world.getContext('webgl',opts);
 if(gl){
  ren=new T.WebGLRenderer({...opts,canvas:world,context:gl});
  ren.setClearColor(0,0);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;
  ren.shadowMap.autoUpdate=false;ren.shadowMap.needsUpdate=true;
 }else basic=true;
 hemi=new T.HemisphereLight(0xfffcf6,0x8ab7c2,1.48);
 sun=new T.DirectionalLight(0xfff0cc,2.18);sun.position.set(-22,44,19);
 sun.castShadow=true;
 const sm=sun.shadow;sm.mapSize.set(1536,1536);Object.assign(sm.camera,{left:-26,right:26,top:26,bottom:-26,near:.2,far:108});
 sm.camera.updateProjectionMatrix();sm.bias=-.00016;sm.normalBias=.016;sm.radius=2;
 fill=new T.DirectionalLight(0xcde9ff,.62);fill.position.set(8,11,-13);
 scene.add(hemi,sun,fill);
 shadow=new T.Mesh(new T.PlaneGeometry(200,200),new T.ShadowMaterial({color:0x032436,opacity:.33}));
 shadow.rotation.x=-PI/2;shadow.position.y=-.005;shadow.receiveShadow=true;scene.add(shadow);
 bulb=new T.PointLight(0xffb935,0,8,1.9);scene.add(bulb);
 ghost=new T.Group();scene.add(ghost);
}
const wireMat=new T.LineBasicMaterial({color:0x16151e,opacity:.148,transparent:true,depthWrite:false});
function matFor(code,highlight=0){
 let key=code+':'+highlight;
 if(!mats.has(key)){
  let col=rgb(code),lit=code===46||code===36;
  let m=new T.MeshPhongMaterial({color:col,specular:0x353231,shininess:35,vertexColors:true,
   emissive:highlight===1?0x29baff:highlight===2?0xff7a00:highlight===3?0xff3613:lit?0xff6b00:0x000000,
   emissiveIntensity:highlight?.42:lit?.41:0,side:T.FrontSide,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1});
  mats.set(key,m)
 }return mats.get(key)
}
function newMesh(a){
 const m=new T.Mesh(geometry(a.n),matFor(a.c));
 m.castShadow=m.receiveShadow=true;
 const line=new T.LineSegments(m.geometry.wire,wireMat);m.add(line);
 m.userData={id:a.id,n:a.n};scene.add(m);return m;
}
function setCam(){
 const {cx,cy,cz,scale,yaw,pitch}=cam;
 const D=255,dp=D*Math.cos(pitch);
 camera.position.set(cx+Math.sin(yaw)*dp,cy+D*Math.sin(pitch),cz+Math.cos(yaw)*dp);
 camera.lookAt(cx,cy,cz);
 camera.left=-W/(2*scale);camera.right=-camera.left;camera.top=H/(2*scale);camera.bottom=-camera.top;
 camera.updateProjectionMatrix();camera.updateMatrixWorld(true)
}
function atScreen(x,y,z){
 const p=new V(x,y,z).project(camera);return {x:(p.x+1)*W/2,y:(1-p.y)*H/2}
}
function cast(x,y){mouse.set(x/W*2-1,1-y/H*2);ray.setFromCamera(mouse,camera);return ray}
function onPlane(x,y,h=0){
 const r=cast(x,y).ray;return r.at((h-r.origin.y)/r.direction.y,new V())
}
;
let cacheSea={};
function drawSea(){
 const q=sea.getContext('2d'),s=Math.min(1.3,1150/W);
 let w=sea.width=Math.round(W*s),h=sea.height=Math.round(H*s);
 if(cacheSea.w!==w||cacheSea.h!==h)cacheSea={w,h};
 if(cacheSea[night]){q.putImageData(cacheSea[night],0,0);return}
 const img=cacheSea[night]=q.createImageData(w,h),a=img.data,si=Math.sin;
 const deep=night?[4,23,46]:[6,87,103],light=night?[10,74,100]:[21,155,158],ice=night?[68,155,167]:[164,238,210];
 let seed=23,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
 for(let j=0,i=0;j<h;j++)for(let k=0;k<w;k++,i+=4){
  let x=k/s/26,y=j/s/13;
  let r=Math.hypot((k/w-.47)*1.55,(j/h-.52)*1.55);
  let u=x+.46*si(2.1*y+x*.45)+.13*si(4.1*y-x*1.4);
  let v=y+.33*si(x*1.4+y*.7)+.15*si(2.8*x-y)+.11*si(6*y+2*x);
  let ripple=(si(u+v*2)+si(v*3-u*.6)+si(2.9*v+u*1.3)+si(.85*u+v*1.4))*.22;
  let f=clamp(1.01-r+.05*ripple+.032*si(3*x+2*y)+.05*si(y*.8-x*.6)+.025*(rand()-.5),0,1);
  let hi=Math.max(0,ripple-.34)*.13+.08*smooth(.52,.15,r);
  for(let c=0;c<3;c++)a[i+c]=lerp(lerp(deep[c],light[c],f),ice[c],hi);
  a[i+3]=255
 }
 q.putImageData(img,0,0);
}
;
// The Crossing. The plate is the query. Two banks of loose parts follow it.
const world=$('world'),sea=$('sea'),field=$('field'),ctx=field.getContext('2d'),hint=$('whisper');
const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.05,700),mouse=new T.Vector2(),ray=new T.Raycaster(),objects=new Map(),mats=new Map();
let W=0,H=0,dpr=1,cam,ren,hemi,sun,fill,shadow,bulb,glow,ghost,headlight,basic=false,night=false;
const smallMotion=matchMedia('(prefers-reduced-motion:reduce)').matches;
lightRig();
const actorMat=new T.MeshPhongMaterial({vertexColors:true,side:T.DoubleSide,shininess:32,specular:0x404040});
const holo=new T.MeshPhongMaterial({color:0x6cf8ec,emissive:0x15908d,opacity:.54,transparent:true,depthWrite:false,side:T.FrontSide});
const edge=new T.LineBasicMaterial({color:0xbafffb,transparent:true,opacity:.95});
const modelsOnPlate=new T.Group();scene.add(modelsOnPlate);
// In a large place the ghost has its own thin layer. A move of the hand then
// draws the ghost alone and the set is not drawn again.
const aura=document.createElement('canvas'),auraScene=new T.Scene();let ren2=null;
aura.style.pointerEvents='none';world.after(aura);
auraScene.add(new T.HemisphereLight(0xfffcf6,0x8ab7c2,1.5));
function drawGhost(){
 if(!stageId||!ren){if(ren2){ren2.clear();}return}
 if(!ren2){ren2=new T.WebGLRenderer({canvas:aura,alpha:true,antialias:true});ren2.setClearColor(0,0);ren2.setPixelRatio(dpr);ren2.setSize(W,H,false)}
 ren2.render(auraScene,camera)
}
let index=0;
function coast(){
 const out=[];
 function p(n,c,x,z,y=0,r=0){
  let q={n:String(n),r,c,id:'b'+(++index),y}; q.x=x+width(q)/2;q.z=z+depth(q)/2;out.push(q);return q
 }
 for(let x of [-12,2]){
   for(let z of [-6,0])p(3033,19,x,z);
   p(3033,326,x,-6,1);p(3033,19,x,0,1);
 }
 // The two pier heads line up six studs apart.
 for(const x of [-4,2]){p(3003,28,x,1,2);p(3022,19,x,1,5)}
 for(let x of [-12,-4,2,10]){p('3062b',70,x,5,2);p(6141,28,x,5,5)}
 for(let x of [-11,-9,-7,-5])p('3068b',28,x,3,2);
 // A red tiled cottage with shuttered windows.
 for(let y of [2,5,8]){
   p(2456,18,-10,-5,y);
   for(let x of [-10,-5])p(3005,19,x,-3,y);
   p(3004,3,-8,-2,y);
   if(y!==5)for(let x of [-10,-6])p(3004,18,x,-2,y);
 }
 for(let x of [-10,-6]){
   p(3004,41,x,-2,5);
 }
 for(let x of [-10,-7]){
   p(3038,4,x,-5,11);p(3038,4,x,-3,11,2);
 }
 p(3795,4,-10,-4,14);p(3004,71,-10,-4,15);
 // The daymark is a true chain of detachable parts.
 p(6222,72,4,-5,2);p('3943b',15,4,-5,5);
 for(let i=0;i<3;i++)p(3941,i%2?15:4,5,-4,11+3*i);
 p('4032a',0,5,-4,20);p(3941,46,5,-4,21);p('4032a',0,5,-4,24);p('3942c',4,5,-4,25);
 p('3062b',0,5.5,-3.5,31);
 p(3471,288,9,-6,2);p(2435,2,10,-3,2);p(2435,288,-12,-5,2);p(2435,2,-4,-6,2);
 p(3633,15,5,-1,2);
 for(let [x,z,c] of [[-12,-1,14],[-11,0,4],[-10,-1,15],[-9,-1,14],[-6,0,4],[-5,-1,15],[-3,-2,4],[2,-2,14],[3,-1,15],[9,-2,4],[9,-1,14],[11,-1,15]]){
   p(6141,2,x,z,2);p(24866,c,x,z,3)
 }
 return out
}
// Places. A checked set stands still as scenery. Its open studs take pieces
// like any others. The set is drawn as instances and is never in the graph.
const places={crossing:'The crossing','calypso-raft':'Calypso’s Raft',sirens:'The Sirens','circes-house':'Circe’s House','penelopes-loom':'Penelope’s Loom','bag-of-winds':'Bag of Winds','landscape-grove':'Olive Grove','landscape-ithaca-road':'Ithaca Road','scylla-charybdis':'Scylla & Charybdis','cyclops-cave':'Cyclops Cave','great-hall':'Great Hall','scaean-gate':'Scaean Gate','palace-of-odysseus':'Palace of Odysseus'};
const postcards={},shelf={},libraryShapes=new Map(),boundsStage=new T.Box3(),stageStuds=new Map(),stageCells=new Map();
let place='crossing',stageId='',stageParts=[],stageGroups=[],stageRoots=[],odysseySets=null,pan={x:0,y:0},rootKeys=new Set();
for(const k in places){const im=postcards[k]=new Image();im.onload=()=>layout();im.src=atlasImages[k==='crossing'?'landing':k]}
function stageActive(){return !!stageId}
function allFixed(p){return stageId?[...stageStuds.values()].concat(p):p}
function stageNear(l,r,t,b){
 const out=new Set();
 for(let i=Math.floor(l/4);i<=Math.floor(r/4);i++)for(let j=Math.floor(t/4);j<=Math.floor(b/4);j++){const c=stageCells.get(i+'/'+j);if(c)for(const a of c)out.add(a)}
 return out
}
function stageAccept(b){
 if(!stageId)return 0;
 let count=0;const {l,r,t,b:end}=bounds(b),y=b.y*.4,h=topOf(b)*.4;
 for(const a of stageNear(l,r,t,end)){
  if(a.hiX<l+.01||a.loX>r-.01||a.hiZ<t+.01||a.loZ>end-.01)continue;
  if(a.hiY>y+.015&&a.loY<h-.015)return -1;
  if(!a.pose||Math.abs(a.hiY-y)>.015)continue;
  let j=joint(a.pose,b);if(j<0)return -1;count+=j
 }
 return count
}
// True when the scenery fills any of this box. Heights are in plates.
function stageFills(x,z,w,d,y0,y1){
 if(!stageId)return false;
 for(const a of stageNear(x-w/2,x+w/2,z-d/2,z+d/2))if(a.hiX>x-w/2+.02&&a.loX<x+w/2-.02&&a.hiZ>z-d/2+.02&&a.loZ<z+d/2-.02&&a.hiY>y0*.4+.015&&a.loY<y1*.4-.015)return true;
 return false
}
function stageFloor(u,v,y){
 if(!stageId)return false;
 for(const a of stageNear(u,u,v,v))if(Math.abs(a.hiY-y*.4)<.015&&a.loX<=u&&a.hiX>=u&&a.loZ<=v&&a.hiZ>=v)return true;
 return false
}
function sceneryShape(row){
 const [name,code,x,y,z,...m]=row,key=[name,code,...m].join('_');
 if(libraryShapes.has(key))return libraryShapes.get(key);
 const id='stage_'+libraryShapes.size;
 models[id]={parts:[[name,code,0,0,0,...m]],cat:'set'};
 const g=figureGeo({name:id});
 delete models[id];prints.delete(g.key);
 libraryShapes.set(key,g);return g
}
function clearStage(){
 for(const g of stageGroups){scene.remove(g);g.dispose()}
 stageGroups=[];stageParts=[];stageRoots=[];stageStuds.clear();stageCells.clear();boundsStage.makeEmpty()
}
function buildStage(id){
 const raw=odysseySets[id],dy=['great-hall','palace-of-odysseus','scaean-gate'].includes(id)?0:.5,bins=new Map();
 for(const [i,row] of raw.entries()){
  const [name,code,x,y,z,...m]=row,n=name.slice(0,-4);
  let pose=parsePose('1 '+code+' '+x+' '+(y-8*dy)+' '+z+' '+m.join(' ')+' '+name,'w'+i);
  if(pose&&![pose.y,pose.x*2,pose.z*2].every(a=>Math.abs(a-Math.round(a))<.00001))pose=null;
  let a,geo;
  if(pose){
   pose.y=Math.round(pose.y);pose.x=Math.round(pose.x*2)/2;pose.z=Math.round(pose.z*2)/2;
   stageStuds.set(pose.id,pose);geo=geometry(n);
   a={...pose,pose,loX:pose.x-width(pose)*.5,hiX:pose.x+width(pose)*.5,loZ:pose.z-depth(pose)*.5,hiZ:pose.z+depth(pose)*.5,loY:pose.y*.4,hiY:topOf(pose)*.4}
  }else{
   geo=sceneryShape(row);
   const xx=geo.anchor.x+x/20,yy=geo.anchor.y-y/20+dy*.4,zz=geo.anchor.z+z/20,{min,max}=geo.boundingBox;
   a={geo,x:xx,y:yy/.4,z:zz,c:15,r:0,loX:xx+min.x,hiX:xx+max.x,loZ:zz+min.z,hiZ:zz+max.z,loY:yy+min.y,hiY:yy+max.y}
  }
  // A tile over a coplanar plate keeps its colour with a draw bias under 0.1 LDU.
  if(a.pose&&def(a.pose).fam==='Tile')a.y+=.006;
  stageParts.push(a);
  boundsStage.expandByPoint(new V(a.loX,a.loY,a.loZ));boundsStage.expandByPoint(new V(a.hiX,a.hiY,a.hiZ));
  for(let u=Math.floor(a.loX/4);u<=Math.floor(a.hiX/4);u++)for(let v=Math.floor(a.loZ/4);v<=Math.floor(a.hiZ/4);v++){
   const k=u+'/'+v;if(!stageCells.has(k))stageCells.set(k,[]);stageCells.get(k).push(a)
  }
  if(!bins.has(geo))bins.set(geo,[]);
  bins.get(geo).push(a)
 }
 // An open stud has nothing in the two plates over it.
 for(const a of stageParts){
  if(!a.pose)continue;
  const y=topOf(a.pose);
  for(const [x,z] of ports(a.pose,'up'))if(!stageFills(x,z,.5,.5,y,y+2))stageRoots.push({x,y,z,id:a.pose.id})
 }
 if(ren){
  const material=new T.MeshPhongMaterial({vertexColors:true,side:T.DoubleSide,specular:0x29282a,shininess:26});
  for(const [geo,parts] of bins){
   const group=new T.InstancedMesh(geo,material,parts.length);group.frustumCulled=false;
   group.castShadow=group.receiveShadow=true;
   for(const [j,a] of parts.entries()){
    group.setMatrixAt(j,new M().makeRotationY(-a.r*PI/2).setPosition(a.x,a.y*.4,a.z));group.setColorAt(j,new T.Color(a.geo?0xffffff:rgb(a.c)))
   }
   stageGroups.push(group);scene.add(group)
  }
 }
}
function daylight(){
 const c=stageId?boundsStage.getCenter(new V()):new V(),e=stageId?boundsStage.getSize(new V()):new V(40,0,30);
 const r=Math.max(26,.62*Math.hypot(e.x,e.z)+4),k=r/26,sm=sun.shadow;
 sun.position.set(c.x-22*k,44*k,c.z+19*k);sun.target.position.set(c.x,0,c.z);sun.target.updateMatrixWorld();
 Object.assign(sm.camera,{left:-r,right:r,top:r,bottom:-r,near:.2,far:108*k});sm.camera.updateProjectionMatrix();
 shadow.position.set(c.x,-.005,c.z)
}
async function sail(id){
 if(id===place||held)return;
 say('Sailing to '+places[id]+'…');
 try{
  if(id!=='crossing'&&!odysseySets){
   await new Promise((ok,fail)=>{const el=document.createElement('script');el.src='odyssey.js';el.onload=ok;el.onerror=fail;document.head.append(el)});
   const data=await unpack(window.OdysseyPack);
   Object.assign(donorFiles,data.files);odysseySets=data.sets
  }
 }catch(e){say('The sea is too rough. Try again.');return}
 shelf[place]={pieces,folk,rides,buildLog,history};
 clearStage();place=id;stageId=id==='crossing'?'':id;
 ghost.clear();(stageId?auraScene:scene).add(ghost);drawGhost();
 if(stageId)buildStage(id);
 const kept=shelf[id]||{pieces:[],folk:[],rides:[],buildLog:[],history:[]};
 ({pieces,folk,rides,buildLog,history}=kept);
 markers=[];crewFor=null;zoom=1;pan={x:0,y:0};yaw=stageId?.54:-.26;pitch=stageId?(W<H?.74:.56):.56;
 daylight();rebuild();view();
 if(stageId&&!folk.length){
  // The first visitor steps ashore near the middle, on the lowest ground.
  const c=boundsStage.getCenter(new V()),who=shelf.crossing?.folk[0]?.name||'Jo';
  const seat=seatsFor({kind:'person',a:{name:who}}).filter(q=>q.stand).sort((a,b)=>a.stand.y*2+Math.hypot(a.stand.x-c.x,a.stand.z-c.z)-b.stand.y*2-Math.hypot(b.stand.x-c.x,b.stand.z-c.z))[0];
  if(seat){folk.push({id:'f'+(++index),name:who,...seat.stand,r:1.96,car:null});rebuild()}
 }
 chooseFamily(3);render();say(places[id]+(stageId?' · Drag any piece onto its studs':''));sound('roll')
}
let pieces=coast(),folk=[{id:'f1',name:'Jo',x:-6,y:2,z:1.55,r:1.96,car:null}],rides=[{id:'v1',name:'Town car',x:7.5,y:2,z:2.55,r:1}],absent=[],crewFor=null,yaw=-.26,pitch=.56,zoom=1,history=[],buildLog=[],roots=[],offers=[],pos=0,kin=0,markers=[],preview=null,held=null,fold=null;
let readout='',mode='fit',pulse=0;
const presets=[['Roof','3039',4],['Garden','2435',2],['Round','3941',25],['Brick','3001',4],['Plate','3020',321],['House','3307',15],['Technic','3700',71],['Tile','3068b',14],['Crew','Jo',15],['Garage','Town car',15],['Places','sirens',15]];
const family=name=>presets.find(v=>v[0]===name),colour=n=>family(CAT[n].fam)?.[2]??4;
const mod=(i,l)=>(i%l+l)%l;
const get=id=>pieces.find(b=>b.id===id)||stageStuds.get(id),delta=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
const keys=Object.keys(CAT).sort((a,b)=>CAT[a].w*CAT[a].d-CAT[b].w*CAT[b].d||CAT[a].h-CAT[b].h);
const every=()=>offers[mod(Math.round(pos),offers.length)];
const say=(s)=>{if(s!==readout){hint.textContent=readout=s}};
const centerOf=b=>atScreen(b.x,(b.y+def(b).h*.5)*.4,b.z);
const targetPt=s=>atScreen(s.x,s.y*.4+.18,s.z);
const sorted=(a,b)=>a.score-b.score;
const present=()=>[...objects.values()].filter(m=>m.visible);
const hitPart=(x,y)=>{const h=cast(x,y).intersectObjects(present(),false)[0];return h&&get(h.object.userData.id)};
const bench=r=>[[0,.35],[-.35,0],[0,-.35],[.35,0]][r&3];
let actorStore;function actors(){
 const tag=JSON.stringify([folk,rides]);
 if(actorStore?.tag===tag)return actorStore.list;
 const list=[];
 for(const v of rides){
  const rider=folk.some(f=>f.car===v.id);
  list.push({id:v.id,name:v.name,x:v.x,y:v.y,z:v.z,r:v.r,geo:figureGeo({name:v.name,topless:rider}),dim:.74,c:15,kind:'car'})
 }
 for(const f of folk){
  const v=f.car&&rides.find(q=>q.id===f.car);
  const [ox,oz]=v?bench(v.r):[];
  list.push(v?{id:f.id,name:f.name,x:v.x+ox,y:v.y+2.28,z:v.z+oz,r:v.r,geo:figureGeo({name:f.name},true),dim:.64,c:15,kind:'person',aboard:v.id}
   :{id:f.id,name:f.name,x:f.x,y:f.y,z:f.z,r:f.r,geo:figureGeo({name:f.name}),dim:.91,c:15,kind:'person'})
 }
 actorStore={tag,list};return list
}
function rebuild(){
 for(let m of objects.values())scene.remove(m);
 objects.clear();modelsOnPlate.clear();
 for(let b of pieces){
  let m=newMesh(b);objects.set(b.id,m);
  m.rotation.y=-b.r*PI/2;m.position.set(b.x,b.y*.4,b.z);m.updateMatrixWorld()
 }
 for(let a of actors()){
  const m=new T.Mesh(a.geo,actorMat);m.userData={kind:a.kind,id:a.id};
  m.position.set(a.x,a.y*.4,a.z);m.rotation.y=-a.r*PI/2;m.scale.setScalar(a.dim);m.castShadow=m.receiveShadow=true;
  modelsOnPlate.add(m);m.updateMatrixWorld()
 }
 if(ren)ren.shadowMap.needsUpdate=true;
 if(cam){
   let corners=pieces.map(b=>centerOf(b));
   if(!stageId&&zoom===1&&!pan.x&&!pan.y&&corners.some(a=>a.y<H*.18||a.y>H*.68||a.x<0||a.x>W))view()
 }
 refreshPorts()
}
function actorHit(x,y){
 let h=cast(x,y).intersectObjects([...present(),...modelsOnPlate.children.filter(m=>m.visible)],false)[0];return h?.object.userData.kind?h.object.userData:null
}
const footprint=a=>a.kind==='car'?a.r&1?[a.geo.span.z*a.dim,a.geo.span.x*a.dim]:[a.geo.span.x*a.dim,a.geo.span.z*a.dim]:[2,1.6];
function occupiedByActor(b){
 for(let a of actors()){
   if(a.aboard||absent.includes(a.id)||a.y>=topOf(b)||a.y+a.geo.span.y*a.dim/.4<=b.y)continue;
   let [w,h]=footprint(a);
   if(Math.abs(b.x-a.x)*2<w+width(b)-.04&&Math.abs(b.z-a.z)*2<h+depth(b)-.04)return true
 }
 return false
}
function refreshPorts(rest=pieces){
 roots=[];
 if(stageId)for(const s of stageRoots){
  if(rest.some(a=>a.y>=s.y&&Math.abs(a.x-s.x)*2<width(a)&&Math.abs(a.z-s.z)*2<depth(a)))continue;
  if(!occupiedByActor({x:s.x,z:s.z,y:s.y,n:'3024',r:0}))roots.push(s)
 }
 for(const b of rest)for(let [x,z] of ports(b,'up')){
  const y=topOf(b);
  if(rest.some(a=>a.y>=y&&Math.abs(a.x-x)*2<width(a)&&Math.abs(a.z-z)*2<depth(a)))continue;
  if(!occupiedByActor({x,z,y,n:'3024',r:0}))roots.push({x,y,z,id:b.id})
 }
 rootKeys=new Set(roots.map(s=>s.x+'/'+s.y+'/'+s.z))
}
function closest(pt,source,radius=Infinity){
 let min=radius,pick;
 for(let s of roots){
   let d=delta(pt,targetPt(s))+(source&&s.id!==source.id?Math.min(cam.scale*1.55,23):0);
   if(d<min){pick=s;min=d}
 }
 return pick
}
function viable(b,rest=pieces){
 if(b.y<0||topOf(b)>250||occupiedByActor(b))return 0;
 let count=stageAccept(b);if(count<0)return 0;
 for(let a of rest){
  if(!crossPlan(a,b))continue;
  if(topOf(a)>b.y&&a.y<topOf(b))return 0;
  if(topOf(a)===b.y){let n=joint(a,b);if(n<0)return 0;count+=n}
  if(a.y>=topOf(b))return 0
 }
 return count
}
// Each suggestion is a pose. Only show an item if its bottom ports contain
// both marked studs and its occupied volume can reach that pose from above.
function fit(n,ends,c=colour(n)){
 if(!ends.length)return;
 let best,quality=Infinity,[a,b]=ends;
 if(b&&a.y!==b.y)return;
 const aimX=b?(a.x+b.x)/2:a.x,aimZ=b?(a.z+b.z)/2:a.z;
 const orientations=['Roof','House'].includes(CAT[n].fam)?4:CAT[n].d===CAT[n].w?1:2;
 for(let r=0;r<orientations;r++){
  let d={n,c,r,x:0,z:0,y:a.y,id:'trial'},dn=ports(d,'dn');
  if(b&&(Math.abs(a.x-b.x)>=width(d)||Math.abs(a.z-b.z)>=depth(d)))continue;
  for(let [x,z] of dn){
   if(b&&!dn.some(([u,v])=>u-x===b.x-a.x&&v-z===b.z-a.z))continue;
   let q={...d,x:a.x-x,z:a.z-z},j=viable(q);if(!j)continue;
   let cost=Math.hypot(q.x-aimX,q.z-aimZ)*.14-j/dn.length-.005*j+.006*r;
   if(cost<quality){quality=cost;best={n,c,b:q,j}}
  }
 }
 return best
}
const match=(b,s)=>b.y===s.y&&ports(b,'dn').some(([x,z])=>x===s.x&&z===s.z);
function query(ends,silent=false){
 if(!ends.length||ends.some(a=>!a))return false;
 const data=nextRank(buildLog.length?buildLog:[get(ends[0].id).n]);
 const prior=new Map(data.map((a,i)=>[a.n,i])),duo=ends.length>1;
 let list=[];
 for(const n of keys){
  const a=fit(n,ends);if(!a)continue;
  const b=a.b,spanning=duo?Math.abs(ends[0].x-ends[1].x)+1:1,deep=duo?Math.abs(ends[0].z-ends[1].z)+1:1;
  a.score=duo?12*(width(b)-spanning+depth(b)-deep)+(['3307','3659','6182','4490'].includes(n)?-6:0)+prior.get(n)*.035:
    prior.get(n)*.20+Math.max(0,width(b)*depth(b)-a.j)*.55-Math.log1p(nextModel.support[get(ends[0].id).n]?.[n]||0)*.4;
  list.push(a)
 }
 if(!list.length)return false;
 // Place the next two strongest choices on either side of the focus.
 list.sort(sorted);markers=ends;mode='fit';pos=0;
 offers=[list[0],...list.filter((_,i)=>i%2===1),...list.filter((_,i)=>i>0&&i%2===0).reverse()];
 choose(silent);return true
}
function chooseFamily(i){
 const [name,n,c]=presets[mod(i,presets.length)];kin=mod(i,presets.length);
 if(name==='Crew'){crew(null);return}
 if(name==='Garage'){garage();return}
 if(name==='Places'){crewFor=null;mode='crew';offers=Object.keys(places).map(k=>({place:k}));pos=Object.keys(places).indexOf(place);markers=[];choose(true);say('Swipe the places · Tap one to sail there');return}
 crewFor=null;
 let set=keys.filter(k=>CAT[k].fam===name),ends=markers;
 let a=set.map(k=>fit(k,ends,c)).filter(Boolean);
 // Browsing a family also works when the present gap does not accept it.
 if(!a.length&&ends.length===2){ends=ends.slice(0,1);a=set.map(k=>fit(k,ends,c)).filter(Boolean)}
 if(!a.length){ends=[];a=set.map(n=>({n,c}))}
 markers=ends;mode='kin';offers=a;pos=Math.max(0,a.findIndex(q=>q.n===n));
 choose()
}
function lightBridge(){
 if(stageId)return false;
 let a=roots.find(s=>s.x===-2.5&&s.z===1.5&&s.y===6),b=roots.find(s=>s.x===2.5&&s.z===1.5&&s.y===6);
 return a&&b&&query([a,b],true)
}
function updateGhost(list){
 ghost.clear();
 for(let b of list||[]){
   const m=new T.Mesh(geometry(b.n),holo);m.position.set(b.x,b.y*.4+.05,b.z);m.rotation.y=-b.r*PI/2;
   m.add(new T.LineSegments(m.geometry.wire,edge));ghost.add(m);
 }
 ghost.updateMatrixWorld(true);preview=list;
 if(stageId)drawGhost();else render()
}
function choose(silent=false){
 const a=every();
 if(!a)return;
 updateGhost(a.b?[a.b]:[]);
 if(!silent){
  if(a.place)say(places[a.place]+(a.place===place?' · You are here':' · Tap to sail there'));
  else if(a.name)say(a.name+(isVehicle(a)?' · Drag it onto the island':crewFor?' · Tap to swap · Drag to add':' · Drag onto the island'));
  else say(CAT[a.n].name.split(' with')[0].split(' without')[0].split(' Type')[0]+(a.b?' · Tap to place':' · Drag to a stud'))
 }
 layout()
}
function save(){
 history.push({pieces:pieces.slice(),folk:copy(folk),rides:copy(rides),buildLog:buildLog.slice()});if(history.length>60)history.shift()
}
function fresh(){
 if(stageId){markers=[];if(mode!=='crew')chooseFamily(kin>7?3:kin);else choose(true);return}
 if(!lightBridge())query([roots.find(s=>s.y===2)||roots[0]],true)
}
function undo(){
 if(held||!history.length)return;
 let v=history.pop();pieces=v.pieces;folk=v.folk;rides=v.rides;buildLog=v.buildLog;
 fold=null;crewFor=null;rebuild();fresh();say('Undone');sound('turn')
}
function commit(a){
 if(a.place){sail(a.place);return}
 if(a.name){
   if(isVehicle(a)){say('Drag it onto the island');return}
   const f=folk.find(q=>q.id===crewFor);
   if(f){save();f.name=a.name;rebuild();render();say(a.name+' · Drag to move');sound('snap');return}
   // No one to swap. Stand the newcomer on the nearest free pair of studs.
   const seat=seatsFor({kind:'person',a}).filter(q=>q.stand).sort((p,q)=>Math.hypot(p.stand.x,p.stand.z-2)-Math.hypot(q.stand.x,q.stand.z-2))[0];
   if(!seat){say('No room to stand');sound('deny');return}
   save();folk.push({id:'f'+(++index),name:a.name,...seat.stand,r:1.96,car:null});rebuild();render();say(a.name+' · Drag to move');sound('snap');return
 }
 if(!a.b||!viable(a.b)){say('Drag this piece to a lit stud');return}
 const b={...a.b,id:'b'+(++index)},both=markers.length===2&&markers.every(s=>match(b,s));
 save();pieces.push(b);buildLog.push(b.n);rebuild();sound('snap');pulse=performance.now();
 let next=roots.find(s=>s.id===b.id);
 if(both){
   const other=markers.map(m=>roots.find(s=>s.x===m.x&&s.y===m.y&&s.z===m.z+1));
   if(other.every(Boolean)&&query(other,true))next=null
 }
 if(next)query([next],true);
 else if(!both||markers.some(s=>!roots.some(r=>s.id===r.id&&s.x===r.x&&s.z===r.z)))query([closest(centerOf(b))],true);
 say(history.length===1?'Drag any piece · The lit studs are where it fits':history.length===2?'Two-finger tap to undo':'Drag a built piece to move it')
}
function ask(pt,b){
 const s=closest(pt,b,Math.max(29,cam.scale*1.9));
 if(!s){if(b){markers=[];chooseFamily(presets.findIndex(a=>a[0]===def(b).fam))}return}
 if(markers.length===1&&markers[0].y===s.y&&delta(targetPt(s),targetPt(markers[0]))>3&&query([markers[0],s])){
  say('These fit both studs · Tap the largest');return
 }
 if(query([s]))say('Touch a second stud, or take a piece')
}
function crew(id){
 crewFor=id;mode='crew';offers=characters.map(name=>({name}));
 pos=Math.max(0,characters.indexOf(folk.find(f=>f.id===id)?.name));markers=[];choose(true);
 say(id?'Swipe the crew · Tap to swap · Drag to add':'Swipe the crew · Drag one onto the island')
}
function garage(){
 crewFor=null;mode='crew';offers=autos.map(name=>({name}));pos=0;markers=[];choose(true);say('Swipe the garage · Drag one onto the island')
}
function stepOut(f){
 const v=rides.find(q=>q.id===f.car);
 const seat=seatsFor({kind:'person',id:f.id,a:f}).filter(q=>q.stand).sort((p,q)=>Math.hypot(p.stand.x-v.x,p.stand.z-v.z-1.6)-Math.hypot(q.stand.x-v.x,q.stand.z-v.z-1.6))[0];
 if(!seat){say('No room to step out');sound('deny');return}
 save();Object.assign(f,seat.stand,{car:null,r:1.96});rebuild();render();say(f.name+' is on the quay');sound('snap')
}
// Seats. Whatever the hand holds, these are all the places where it fits.
const turnsOf=n=>['Roof','House'].includes(CAT[n].fam)?4:CAT[n].d===CAT[n].w?1:2;
const over=(a,x,z,w,d)=>Math.abs(a.x-x)*2<width(a)+w-.04&&Math.abs(a.z-z)*2<depth(a)+d-.04;
const clearAbove=(x,z,w,d,y,tall=14)=>!pieces.some(a=>topOf(a)>y&&over(a,x,z,w,d))&&!stageFills(x,z,w,d,y,y+tall);
function apart(x,z,w,d,y,skip){
 for(const a of actors()){
  if(a.aboard||skip.includes(a.id)||Math.abs(a.y-y)>13)continue;
  const [aw,ad]=footprint(a);
  if(Math.abs(a.x-x)*2<aw+w-.04&&Math.abs(a.z-z)*2<ad+d-.04)return false
 }
 return true
}
// The seats that one open stud gives to the thing in the hand. True if the stud is lit.
function expand(h,s,out){
 const seen=h.seen,put=(key,make)=>{
  if(!seen.has(key)){const seat=make();seen.set(key,seat);if(seat){const q=atScreen(...seat.p);seat.x=q.x;seat.y=q.y;out.push(seat)}}
  return !!seen.get(key)
 };
 let lit=false;
 if(h.kind==='piece'){
  const d=h.trial??={n:h.a.n,c:h.a.c??colour(h.a.n),r:h.r,x:0,z:0,y:0,id:'trial'},mid=def(d).h*.2;
  for(const [x,z] of h.under??=ports(d,'dn')){
   const q={...d,x:s.x-x,z:s.z-z,y:s.y};
   if(put(q.x+'/'+q.y+'/'+q.z,()=>viable(q)?{list:[q],p:[q.x,q.y*.4+mid,q.z]}:null))lit=true
  }
 }else if(h.kind==='group'){
  const base=h.rig??=transformed(h.picked,h.source,0,0,0,h.r),a=h.pivot??=base.find(b=>b.id===h.source.id),mid=def(a).h*.2;
  for(const [px,pz] of h.under??=ports(a,'dn')){
   const dx=s.x-px,dy=s.y-a.y,dz=s.z-pz;
   if(put(dx+'/'+dy+'/'+dz,()=>{
    const g=base.map(b=>({...b,x:b.x+dx,y:b.y+dy,z:b.z+dz}));
    if(g.some(occupiedByActor))return null;
    if(!g.every(b=>viable(b,[...h.rest,...g.filter(q=>q.y<b.y)]))||test(h.rest.concat(g)).length)return null;
    return {list:g,home:!dx&&!dy&&!dz&&!h.r,p:[a.x+dx,(a.y+dy)*.4+mid,a.z+dz]}
   }))lit=true
  }
 }else if(h.kind==='person'){
  if(!rootKeys.has((s.x+1)+'/'+s.y+'/'+s.z))return false;
  const x=s.x+.5,z=s.z;
  lit=put(x+'/'+s.y+'/'+z,()=>clearAbove(x,z,2,1,s.y,10)&&apart(x,z,2,1.6,s.y,[h.id])?{stand:{x,y:s.y,z:z+.05},p:[x,s.y*.4+1.7,z],foot:[x,s.y*.4+.18,z]}:null)
 }else if(h.kind==='car'){
  const geo=h.geo??=figureGeo({name:h.a.name}),w=(h.r&1?geo.span.z:geo.span.x)*.74,d=(h.r&1?geo.span.x:geo.span.z)*.74,x=s.x,z=s.z,y=s.y;
  h.skip??=h.id?[h.id,...folk.filter(f=>f.car===h.id).map(f=>f.id)]:[];h.tops??=new Map();
  lit=put(x+'/'+y+'/'+z,()=>{
   // The wheels need a floor at this height under the whole body.
   for(let u=x-w/2+.7;u<=x+w/2-.69;u+=Math.max(.5,(w-1.4)/3))for(let v=z-d/2+.6;v<=z+d/2-.59;v+=Math.max(.5,(d-1.2)/2)){
    const key=y+'/'+Math.round(u*2)+'/'+Math.round(v*2);
    if(!h.tops.has(key))h.tops.set(key,pieces.some(a=>topOf(a)===y&&Math.abs(a.x-u)*2<=width(a)&&Math.abs(a.z-v)*2<=depth(a))||stageFloor(u,v,y));
    if(!h.tops.get(key))return null
   }
   return clearAbove(x,z,w,d,y,8)&&apart(x,z,w,d,y,h.skip)?{park:{x,y,z:z+.05},p:[x,y*.4+1,z],foot:[x,y*.4+.18,z]}:null
  })
 }
 return lit
}
function seatsFor(h){
 const out=[];h.seen=new Map();
 for(const s of roots)expand(h,s,out);
 return out
}
const lamp=(h,s,seat)=>{const q=h.kind==='piece'||h.kind==='group'?targetPt(s):atScreen(...seat.foot);h.dots.push(q)};
function reseat(h){
 for(const k of ['trial','under','rig','pivot','tops','geo','skip'])delete h[k];
 h.seen=new Map();h.seats=[];h.dots=[];h.seat=null;h.print=null;h.far=null;
 if(roots.length>700){
  // A large place opens its seats near the hand as the hand moves.
  h.far=roots.map(s=>{const q=targetPt(s);return {s,x:q.x,y:q.y}})
 }else{
  for(const s of roots){const n=h.seats.length;if(expand(h,s,h.seats))lamp(h,s,h.seats[n]||h.seen.get(s.x+.5+'/'+s.y+'/'+s.z)||h.seen.get(s.x+'/'+s.y+'/'+s.z))}
  if(h.kind==='piece'&&!h.seats.length&&!h.again){
   h.again=true;
   for(let k=1,n=turnsOf(h.a.n),r=h.r;k<n&&!h.seats.length;k++){h.r=(r+k)%n;reseat(h)}
   h.again=false
  }
 }
 if(h.kind==='person')for(const v of rides)if(v.name==='Town car'&&!folk.some(f=>f.car===v.id&&f.id!==h.id)){
  const [ox,oz]=bench(v.r),seat={ride:v.id,p:[v.x,v.y*.4+1.7,v.z],foot:[v.x+ox,v.y*.4+1.9,v.z+oz]},q=atScreen(...seat.p);
  seat.x=q.x;seat.y=q.y;h.seats.push(seat);h.dots.push(atScreen(...seat.foot))
 }
}
function nearby(h,at,reach){
 if(!h.far)return;
 let room=260;
 h.far=h.far.filter(f=>{
  if(room<1||Math.hypot(f.x-at.x,f.y-at.y)>reach)return true;
  room--;const n=h.seats.length;
  if(expand(h,f.s,h.seats))h.dots.push(h.kind==='piece'||h.kind==='group'?{x:f.x,y:f.y}:atScreen(...(h.seats[n]||h.seen.get(f.s.x+.5+'/'+f.s.y+'/'+f.s.z)||h.seen.get(f.s.x+'/'+f.s.y+'/'+f.s.z)).foot));
  return false
 })
}
function showSeat(h){
 const s=h.seat;ghost.clear();
 const add=(geo,x,y,z,r,dim=1)=>{
  const m=new T.Mesh(geo,holo);m.position.set(x,y,z);m.rotation.y=-r*PI/2;m.scale.setScalar(dim);
  if(geo.wire)m.add(new T.LineSegments(geo.wire,edge));ghost.add(m)
 };
 if(s?.list)for(const b of s.list)add(geometry(b.n),b.x,b.y*.4+.05,b.z,b.r);
 else if(s?.stand)add(figureGeo({name:h.a.name}),s.stand.x,s.stand.y*.4+.03,s.stand.z,1.96+(h.r||0),.91);
 else if(s?.ride){const v=rides.find(q=>q.id===s.ride),[ox,oz]=bench(v.r);add(figureGeo({name:h.a.name},true),v.x+ox,(v.y+2.28)*.4,v.z+oz,v.r,.64)}
 else if(s?.park)add(figureGeo({name:h.a.name}),s.park.x,s.park.y*.4+.03,s.park.z,h.r,.74);
 ghost.updateMatrixWorld(true);preview=s?[s]:[];if(stageId)drawGhost();else render()
}
// The thing in the hand, drawn as it stands in the scene.
function inHand(h){
 if(h.print)return h.print;
 const cv=document.createElement('canvas');let size;
 if(h.kind==='group'){
  const list=transformed(h.picked,h.source,0,0,0,h.r),ft=fitFor(list,yaw,pitch,280,280);
  ft.scale=Math.min(ft.scale,cam.scale*2);cv.width=cv.height=286;raster(cv,list,ft);size=286*cam.scale/ft.scale
 }else if(h.kind==='piece'){
  const b={n:h.a.n,c:h.a.c??colour(h.a.n),x:0,y:0,z:0,r:h.r},ft=fitFor([b],yaw,pitch,273,263,true);
  cv.width=cv.height=286;raster(cv,[b],ft);size=clamp(286*cam.scale*1.25/ft.scale,radius()*.5,radius()*.95)
 }else return h.print={cv:tiny(h.a),size:radius()*(h.kind==='car'?.9:.72)};
 return h.print={cv,size}
}
function twist(h){
 if(h.kind==='piece'){const n=turnsOf(h.a.n);if(n<2)return;h.r=(h.r+1)%n}
 else h.r=((h.r||0)+1)&3;
 if(h.kind==='group'&&h.split)h.split=null;
 reseat(h);sound('turn');dragTo(h.pt)
}
const cache=new Map();
function tiny(a){
 if(a.place)return postcards[a.place];
 const id=a.name||a.n+'/'+a.c;if(cache.has(id))return cache.get(id);
 let cv=document.createElement('canvas');cv.width=cv.height=286;
 if(a.name){
  const geo=figureGeo({name:a.name},true);
  raster(cv,[{x:0,y:0,z:0,c:15,r:0,geo}],{yaw:3.6,pitch:.25,cy:geo.span.y*.47,cz:-.39,scale:222/Math.max(geo.span.x,geo.span.z,geo.span.y)});
 }else{
  let b={...a,x:0,z:0,y:0,r:CAT[a.n].fam==='Roof'?2:0};
  let transform=fitFor([b],-.46,.53,273,263,true);raster(cv,[b],transform)
 }
 cache.set(id,cv);return cv
}
function render(){
 if(!cam)return;
 for(let b of pieces){
  const m=objects.get(b.id);
  const sample=held?.split?.find(x=>x.id===b.id);
  m.visible=!sample||!held.moving;
  m.position.y=(sample&&!held.moving?sample.y:b.y)*.4;
  m.material=matFor(b.c,sample&&held.source.id===b.id?2:0);
  m.updateMatrixWorld();
 }
 for(const m of modelsOnPlate.children)m.visible=!(held?.moving&&absent.includes(m.userData.id));
 if(ren){if(!(stageId&&held?.moving)&&(held||!preview?.length))ren.shadowMap.needsUpdate=true;ren.render(scene,camera);drawGhost()}
 else {
  let list=pieces.filter(b=>objects.get(b.id).visible).map(b=>{
    let u=held?.split?.find(v=>v.id===b.id);return u?{...u,c:b.id===held.source.id?14:b.c}:b
  });
  raster(world,list.concat(actors(),(preview||[]).map(b=>({...b,c:11}))),{...cam,scale:cam.scale*dpr})
 }
}
function view(){
 let ft;
 if(stageId){
  const c=boundsStage.getCenter(new V()),e=boundsStage.getSize(new V());
  const cs=Math.abs(Math.cos(yaw)),sn=Math.abs(Math.sin(yaw)),tall=e.y*Math.cos(pitch)+(e.z*cs+e.x*sn)*Math.sin(pitch);
  ft={yaw,pitch,cx:c.x,cy:c.y,cz:c.z,scale:Math.min(W*.95/(e.x*cs+e.z*sn),H*.6/tall)}
 }else ft=fitFor(pieces,yaw,pitch,Math.min(W*.948,H*1.47),H*(W>H?.55:.445));
 ft.scale*=zoom;
 ft.cy-=(H*.048)/ft.scale/Math.cos(pitch);
 // Two fingers slide the place under the hand.
 const sp=Math.sin(pitch);
 ft.cx+=pan.x*Math.cos(yaw)-pan.y*Math.sin(yaw)*sp;ft.cy+=pan.y*Math.cos(pitch);ft.cz+=-pan.x*Math.sin(yaw)-pan.y*Math.cos(yaw)*sp;
 cam=ft;setCam();render()
}
const reachOut=()=>stageId?12:2.6;
function size(){
 W=innerWidth;H=innerHeight;dpr=Math.min(2,devicePixelRatio||1,Math.sqrt(2500000/(W*H)));
 field.width=Math.round(W*dpr);field.height=Math.round(H*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);
 if(ren){ren.setPixelRatio(dpr);ren.setSize(W,H,false)}
 if(ren2){ren2.setPixelRatio(dpr);ren2.setSize(W,H,false)}
 else{world.width=field.width;world.height=field.height}
 drawSea();view();layout()
}
function dot(x,y,r,c){
 ctx.beginPath();ctx.arc(x,y,r,0,2*PI);ctx.fillStyle=c;ctx.fill()
}
function trail(a,b,f=.5,alpha=.48){
 ctx.beginPath();ctx.moveTo(a.x,a.y);let step=(b.y-a.y)*f;
 ctx.bezierCurveTo(a.x,a.y+step,b.x,b.y-step,b.x,b.y);
 ctx.strokeStyle='rgba(239,255,249,'+alpha+')';ctx.lineWidth=1.3;ctx.setLineDash([2.6,5]);ctx.stroke();ctx.setLineDash([])
}
function print(a,x,y,d,angle=0,alpha=1){
 ctx.save();ctx.globalAlpha=alpha;ctx.translate(x,y);ctx.rotate(angle);
 ctx.shadowColor='rgba(0,26,31,.5)';ctx.shadowOffsetY=d*.08*dpr;ctx.shadowOffsetX=d*.035*dpr;ctx.shadowBlur=d*.079*dpr;
 if(a.place)ctx.drawImage(tiny(a),-d*.62,-d*.465,d*1.24,d*.93);else ctx.drawImage(tiny(a),-d/2,-d/2,d,d);ctx.restore()
}
function radius(){return Math.min(W*.29,H*.18,164)}
let hits=[],frame=0,topShift=0;
function layout(){
 if(!cam||frame)return;
 frame=requestAnimationFrame(paint)
}
function paint(t){
 frame=0;ctx.clearRect(0,0,W,H);hits=[];
 const d=radius(),wide=W>H*1.18,lo=H*(wide?.835:.816);
 // Three loose clumps describe the larger families. Turn this current separately.
 const shelf=Math.min(.289*W,.33*H,236),ts=Math.min(.14*W,H*.114,106);
 const companions=[['3040b','3037'],['24866','3471'],['6141','3942c'],['3005','3004'],['3022','3710'],['60592','3633'],['6541'],['3070b','3069b'],['Ada','Noa'],['Scooter','Helicopter'],['scaean-gate','calypso-raft']];
 const show=wide?2:1;
 for(let j=-show-1;j<=show+1;j++){
  let f=j+topShift;if(Math.abs(f)>show+.69)continue;
  let k=mod(kin+j,presets.length),[fam,n,c]=presets[k];
  let x=W/2+shelf*f,y=H*(wide?.104:.127)+Math.sin(f*2-.6)*H*.024;
  let r=ts*(1.06-.17*Math.abs(f)),a=CAT[n]?{n,c}:models[n]?{name:n}:{place:n},arr=companions[k];
  if(!held?.kind){
   for(let i=0;i<arr.length;i++){
    let ax=x+(i?.49:-.61)*r,ay=y-(i?.52:-.25)*r,as=r*(i?.43:.38);
    print(CAT[arr[i]]?{n:arr[i],c:arr[i]==='24866'?14:c}:models[arr[i]]?{name:arr[i]}:{place:arr[i]},ax,ay,as,0,.86)
   }
   print(a,x,y,r,.12*Math.sin(f*3.6+2));
   hits.push({x,y,r:Math.max(28,r*.8),track:'kin',i:k,a})
  }
 }
 const unit=Math.min(W*.242,H*.259,187);
 const count=Math.min(offers.length,wide?7:5),start=-Math.floor(count/2),ix=Math.round(pos);
 let items=[];
 for(let j=start;j<start+count;j++){
   let i=mod(ix+j,offers.length),a=offers[i],f=ix+j-pos,v=Math.abs(f);
   let x=W*.5+Math.sign(f)*unit*(v<=1?v*1.11:1.11+(v-1)*.59);
   let y=lo-Math.pow(v,1.22)*Math.min(H*.051,50);
   let r=d*(.375+.66*Math.exp(-v*v*1.05));
   items.push({x,y,r:Math.max(24,r*.54),size:r,track:'choices',i,a,f})
 }
 let center=items.find(a=>a.i===mod(ix,offers.length));
 if(!held?.kind&&markers.length){
  for(let [i,a] of markers.entries()){
   let p=targetPt(a),s=clamp(cam.scale*.38,4,8);
   if(markers.length===2&&center?.a.b&&center.size>.7*d){
    const sign=i?1:-1;
    trail({x:p.x,y:p.y+s+2},{x:center.x+sign*.363*center.size,y:center.y-.23*center.size},.53,.59)
   }
   ctx.save();ctx.shadowColor='#ffb51b';ctx.shadowBlur=10;dot(p.x,p.y,s+1.8,'#fff5ba');dot(p.x,p.y,s,'#ffad10');dot(p.x,p.y,s*.44,'#fffbe2');ctx.restore()
  }
 }
 if(held?.kind){
   const h=held,p=h.pt,rs=clamp(cam.scale*.15,.8,3.3),glow=Math.min(1.8,cam.scale*.16);
   // Every lit stud is a place where the thing in the hand fits.
   // They are sharp near the hand and faint far from it.
   const eye=h.at||p,reach=Math.min(W,H)*.5;
   for(const q of h.dots){
    const near=clamp(1.2-Math.hypot(q.x-eye.x,q.y-eye.y)/reach,.34,1);
    ctx.globalAlpha=near;dot(q.x,q.y,rs+glow,'rgba(255,186,40,.34)');dot(q.x,q.y,rs*(.7+.3*near),'#fff5cc')
   }
   ctx.globalAlpha=1;
   if(h.split&&!h.moving){
    let m=h.split.find(b=>b.id===h.source.id),n=centerOf(m);
    let point=centerOf(h.source);
    trail({x:point.x,y:point.y+4},n,.52,.9);
    dot(point.x,point.y,3.8,'#ffc528');
   }else if(h.moving&&!h.seat){
    const {cv,size}=inHand(h);
    ctx.save();ctx.globalAlpha=.93;ctx.shadowColor='rgba(0,26,31,.5)';ctx.shadowOffsetY=size*.07*dpr;ctx.shadowBlur=size*.07*dpr;
    ctx.drawImage(cv,h.at.x-size/2,h.at.y-size/2,size,size);ctx.restore()
   }else if(h.moving){
    if(h.phone)trail(p,h.seat,.4,.77);
    dot(h.seat.x,h.seat.y,4,'#fff0aa')
   }
 }else{
   for(const item of items.sort((a,b)=>a.size-b.size)){
    let {a,x,y,size,f}=item;
    if(Math.abs(f)<.51){
     const v=smallMotion?0:Math.sin(t*.0028);
     ctx.save();ctx.translate(x,y+size*.24);ctx.scale(1,.26);
     let halo=ctx.createRadialGradient(0,0,.14*size,0,0,.65*size);
     halo.addColorStop(0,'#00485655');halo.addColorStop(.76,'#7eefe82b');halo.addColorStop(.81,'#c2fff775');halo.addColorStop(.9,'#65ffe229');halo.addColorStop(1,'#7dedde00');
     dot(0,0,size*.68,halo);ctx.restore();y+=v*1.5;
    }
    print(a,x,y,size,clamp(-f*.115,-.32,.32));
    hits.push(item)
   }
 }
 if(!smallMotion&&t-pulse<1600)layout()
}
function pickLoose(pt){
 return hits.map(h=>({...h,score:delta(h,pt)})).filter(h=>h.score<=h.r).sort(sorted)[0]
}
function wheel(step,track){
 if(track==='kin'){kin=mod(kin+step,presets.length);layout();say('Touch a family to spread its pieces')}
 else if(offers.length){pos=mod(pos+step,offers.length);choose()}
 sound('tick')
}
// A press selects precisely what depends on the touched brick. If another
// support would keep a piece attached to the plate, it stays on the plate.
const fingers=new Map();
let pinch,waitForLift,swallowed=false;
function position(e){return {x:e.clientX,y:e.clientY}}
function haloLift(h){
 if(!h||!h.source||h.source.y<2||h.actor||h.type||h!==held)return;
 h.type='group';h.kind='group';h.r=0;h.picked=carried(graph(pieces),h.source.id);
 h.a=h.source;h.rest=without(pieces,h.picked);
 refreshPorts(h.rest);
 // Split vertically on the actual bearing surfaces while the finger
 // is still. A moving stack always returns to a rigid pose.
 fold=h.picked;
 let layers=[...new Set(fold.map(b=>b.y))].sort((a,b)=>a-b);
 let free=Math.min(...fold.map(b=>centerOf(b).y-.5*cam.scale*def(b).h*.4))-H*.085;
 let step=clamp(free/layers.length,0,Math.min(H*.038,34))/(cam.scale*Math.cos(pitch));
 h.split=fold.map(b=>({...b,y:b.y+step*(layers.indexOf(b.y)+1)/.4}));
 updateGhost([]);reseat(h);
 say(fold.length===1?'Move it to a lit stud':'Lifted together · '+fold.length+' pieces');
 sound('lift');layout()
}
function take(h,kind,more){
 Object.assign(h,{type:'carry',kind,r:0},more);
 if(kind==='person'||kind==='car'){absent=h.id?[h.id,...folk.filter(f=>f.car===h.id).map(f=>f.id)]:[];refreshPorts()}
 updateGhost([]);reseat(h);sound('lift')
}
function dragTo(pt){
 const h=held;h.pt=pt;
 const at=h.at={x:pt.x,y:pt.y-(h.phone?46:0)};
 let best=null,min=Math.max(44,cam.scale*2.4);
 nearby(h,at,min+Math.max(30,cam.scale*3));
 for(const s of h.seats){const d=Math.hypot(s.x-at.x,s.y-at.y);if(d<min){min=d;best=s}}
 if(best!==h.seat){h.seat=best;showSeat(h);if(best)sound('tick')}
 h.aim=!!best;h.hasMoved=true;
 // The loose things lie in the water above and below. A thing let go there joins them.
 h.wet=!best&&(pt.y>H*.74||at.y<H*.2)&&!hitPart(at.x,at.y)&&(h.kind==='group'||h.kind==='person'&&!!h.id);
 say(best?(best.ride?'Release to ride':h.seats.length>1&&(h.kind!=='piece'||turnsOf(h.a.n)>1)&&history.length<4?'Release to snap · A second finger turns it':'Release to snap'):
  !h.seats.length?'It fits nowhere just now':h.wet?'Release to put it in the water':h.kind==='piece'||!h.id&&h.kind!=='group'?'Bring it to a lit stud':'Bring it to a lit stud · The water takes it away');
 layout()
}
function clearGesture(){
 clearTimeout(waitForLift);if(ren)ren.shadowMap.needsUpdate=true;held=null;fold=null;absent=[];ghost.clear();preview=null;drawGhost();refreshPorts();topShift=0;
}
function settle(h,cancel=false){
 const s=h.seat;
 clearGesture();
 if(!cancel&&h.moving&&s){
   if(h.kind==='piece'){commit({...h.a,c:h.a.c??colour(h.a.n),b:s.list[0]});return}
   if(h.kind==='group'){
     if(s.home){choose(true);say('Back in place');return}
     save();pieces=h.rest.concat(s.list);rebuild();sound('snap');
     const a=roots.find(q=>q.id===s.list.at(-1).id)||closest(centerOf(s.list[0]));
     if(!lightBridge())query([a],true);
     say(s.list.length===1?'Moved · Two-finger tap to undo':s.list.length+' pieces moved together');return
   }
   save();
   if(h.kind==='person'){
     let f=folk.find(q=>q.id===h.id);
     if(!f)folk.push(f={id:'f'+(++index),name:h.a.name,r:1.96});
     if(s.ride)f.car=s.ride;else Object.assign(f,s.stand,{car:null,r:1.96+(h.r||0)});
     rebuild();fresh();say(s.ride?'Tap the car to let '+f.name+' out':f.name+' · Tap to change who it is');sound('snap');return
   }
   let v=rides.find(q=>q.id===h.id);
   if(!v)rides.push(v={id:'v'+(++index),name:h.a.name,r:1});
   Object.assign(v,s.park,{r:h.r});rebuild();fresh();say(v.name+' · Drag someone to it');sound('snap');return
 }
 if(!cancel&&h.moving&&h.wet){
   save();
   if(h.kind==='group')pieces=h.rest;else folk=folk.filter(f=>f.id!==h.id);
   rebuild();fresh();sound('roll');
   say((h.kind==='group'?h.picked.length>1?h.picked.length+' pieces are':'It is':h.a.name+' is')+' in the water · Two-finger tap to undo');return
 }
 pos=mod(Math.round(pos),offers.length);choose(true);
 say(cancel||h.moving?'Back in place':'Drag a built piece to move it')
}
function activated(h){
 const {pt,loose,actor,source}=h;
 if(loose){
   if(loose.track==='kin'){chooseFamily(loose.i);sound('turn');return}
   if(loose.i===mod(Math.round(pos),offers.length)){commit(every());return}
   pos=loose.i;choose();sound('tick');return
 }
 if(actor){
   const f=actor.kind==='person'?folk.find(q=>q.id===actor.id):folk.find(q=>q.car===actor.id);
   if(f?.car)stepOut(f);
   else if(f){crew(f.id);sound('turn')}
   else say('Drag someone to the car · Drag the car to move it');
   return
 }
 if(ghost.children.length&&cast(pt.x,pt.y).intersectObjects(ghost.children,false).length){
  commit(every());return
 }
 if(source){ask(pt,source);sound('tick');return}
 // The empty surface dismisses a query. Tap it again to see the gap.
 if(stageId&&closest(pt,null,Math.max(29,cam.scale*1.9))){ask(pt,null);sound('tick');return}
 if(!stageId&&(Math.abs(zoom-1)>.02||pan.x||pan.y)){zoom=1;pan={x:0,y:0};view()}
 if(!markers.length&&lightBridge()){say('Tap the arch to join the islands');return}
 markers=[];chooseFamily(kin>7?3:kin);say('Swipe the families above · Drag any piece')
}
field.addEventListener('pointerdown',e=>{
 if(e.button!==0)return;
 e.preventDefault();unlock();field.setPointerCapture(e.pointerId);
 const pt=position(e);
 if(fingers.size&&held?.kind){twist(held);return}
 fingers.set(e.pointerId,pt);
 if(fingers.size>1){
   if(held)settle(held,true);
   const [a,b]=[...fingers.values()];pinch={t:e.timeStamp,start:delta(a,b),z:zoom,moved:false,mid:{x:(a.x+b.x)/2,y:(a.y+b.y)/2},pan:{...pan}};swallowed=true;return
 }
 const loose=pickLoose(pt),actor=!loose&&actorHit(pt.x,pt.y),source=!loose&&!actor&&hitPart(pt.x,pt.y);
 const h=held={pt,base:pt,loose,actor,source,phone:e.pointerType==='touch',start:pos,kin,yaw,pitch,a:loose?.a};
 if(source&&!actor&&source.y>=2)waitForLift=setTimeout(()=>haloLift(h),255)
});
field.addEventListener('pointermove',e=>{
 const pt=position(e);
 if(!fingers.has(e.pointerId)){
   if(e.pointerType==='mouse')field.style.cursor=pickLoose(pt)||hitPart(pt.x,pt.y)?'pointer':'grab';
   return
 }
 fingers.set(e.pointerId,pt);
 if(swallowed){
  if(fingers.size===2&&pinch){
   const [a,b]=[...fingers.values()],d=delta(a,b);
   const mx=(a.x+b.x)/2-pinch.mid.x,my=(a.y+b.y)/2-pinch.mid.y;
   if(Math.abs(d-pinch.start)>8||Math.hypot(mx,my)>8)pinch.moved=true;
   if(pinch.moved){
    zoom=clamp(pinch.z*d/Math.max(1,pinch.start),.68,reachOut());
    pan.x=pinch.pan.x-mx/cam.scale;pan.y=pinch.pan.y+my/cam.scale;view();layout()
   }
  }
  return
 }
 const h=held;if(!h)return;
 h.pt=pt;let dx=pt.x-h.base.x,dy=pt.y-h.base.y;
 if(!h.type&&Math.hypot(dx,dy)<7)return;
 clearTimeout(waitForLift);
 if(!h.type){
  if(h.loose){
   let inwards=h.loose.track==='choices'?-dy:dy;
   if(inwards>Math.abs(dx)*.81){
    const a=h.loose.a;
    if(a.place)h.type='swipe';
    else if(a.name)take(h,isVehicle(a)?'car':'person',{a,r:isVehicle(a)?1:0});
    else take(h,'piece',{a,r:a.b?.r??(CAT[a.n].fam==='Roof'?2:0)})
   }else h.type='swipe'
  }else if(h.actor){
   const a=actors().find(q=>q.id===h.actor.id);
   take(h,a.kind,{id:a.id,a:{name:a.name},r:a.kind==='car'?a.r:0})
  }else if(h.source&&h.source.y>=2)haloLift(h);
  else h.type='orbit'
 }
 field.style.cursor='grabbing';
 if(h.type==='swipe'){
  if(h.loose.track==='kin'){
    const f=dx/Math.min(W*.289,H*.33,236),k=Math.round(f);
    topShift=f-k;kin=mod(h.kin-k,presets.length);
    say('Touch a family to spread its pieces');layout()
  }else{
    let old=Math.round(pos);
    pos=h.start-dx/clamp(W*.14,33,76);
    if(old!==Math.round(pos)){choose();sound('tick')}
    layout()
  }
 }else if(h.type==='orbit'){
   yaw=h.yaw-dx*.009;pitch=clamp(h.pitch+dy*.006,.19,1.29);view();layout()
 }else if(Math.hypot(dx,dy)>6){
   if(!h.moving){h.moving=true;if(stageId)render()}
   dragTo(pt)
 }
});
function end(e,cancel=false){
 if(!fingers.delete(e.pointerId))return;
 clearTimeout(waitForLift);field.style.cursor='grab';
 if(swallowed){
  if(!fingers.size){
    if(pinch&&!cancel&&!pinch.moved&&e.timeStamp-pinch.t<400){pinch=null;swallowed=false;undo();return}
    pinch=null;swallowed=false
  }
  return
 }
 let h=held;if(!h)return;
 if(cancel||h.picked||h.type==='carry'){settle(h,cancel);return}
 held=null;
 if(h.type==='swipe'){
   let top=h.loose.track==='kin';
   pos=mod(Math.round(pos),offers.length);topShift=0;
   if(top)layout();else choose()
 }else if(!h.type)activated(h)
}
field.addEventListener('pointerup',e=>end(e));
field.addEventListener('pointercancel',e=>end(e,true));
field.addEventListener('lostpointercapture',e=>end(e,true));
field.addEventListener('contextmenu',e=>e.preventDefault());
let lastWheel=0;
field.addEventListener('wheel',e=>{
 e.preventDefault();
 if(held?.kind){if(performance.now()-lastWheel>160)twist(held);lastWheel=performance.now();return}
 let a=pickLoose(position(e));
 if(a||e.clientY>H*.72||e.clientY<H*.18){
  if(performance.now()-lastWheel>85)wheel(Math.sign(e.deltaY||e.deltaX),a?.track||(e.clientY<H*.18?'kin':'choices'));lastWheel=performance.now();
 }else{
  // The wheel zooms on the point under the pointer.
  const z0=zoom,s0=cam.scale;zoom=clamp(zoom*Math.exp(-e.deltaY*.0011),.68,reachOut());
  const k=1/s0-1/(s0*zoom/z0);pan.x+=(e.clientX-W/2)*k;pan.y-=(e.clientY-H/2)*k;view();layout()
 }
},{passive:false});
window.addEventListener('keydown',e=>{
 let k=e.key.toLowerCase();
 if(held){if(held.kind&&k==='r')twist(held);return}
 if(k==='z'||k==='backspace')undo();
 else if(k==='arrowleft'||k==='arrowright')wheel(k==='arrowleft'?-1:1,'choices');
 else if(k==='arrowup'||k==='arrowdown')chooseFamily(kin+(k==='arrowup'?-1:1));
 else if(k==='enter'||k===' ')commit(every());
 else if(k==='escape'){zoom=1;pan={x:0,y:0};if(!stageId){yaw=-.26;pitch=.56}view();layout();if(!lightBridge())chooseFamily(kin>7?3:kin)}
 else return;
 e.preventDefault()
})
;
rebuild();size();lightBridge();say('Tap the arch to join the islands');
$('loading').remove();
window.addEventListener('resize',size);
if(new URLSearchParams(location.search).has('check'))window.crossing={state:()=>({markers,place,offers:offers.map(a=>a.n||a.name||a.place),view:mode,focus:every(),hits,total:pieces.length,length:history.length,problems:test(pieces),roots:roots.map(a=>({...a,pt:targetPt(a)})),parts:pieces.map(b=>({...b,pt:centerOf(b)})),folk:copy(folk),rides:copy(rides),actors:actors().map(a=>({id:a.id,kind:a.kind,name:a.name,aboard:a.aboard,x:a.x,y:a.y,z:a.z,pt:atScreen(a.x,a.y*.4+a.geo.span.y*a.dim/2,a.z)})),caption:readout,scale:cam.scale}),
 hand:()=>held?.kind?{kind:held.kind,r:held.r,moving:!!held.moving,wet:!!held.wet,dots:held.dots.length,seats:held.seats.map(s=>({x:s.x,y:s.y,ride:s.ride,home:s.home,at:s.list?s.list.map(b=>[b.n,b.x,b.y,b.z,b.r]):s.stand||s.park})),seat:held.seat?held.seats.indexOf(held.seat):-1}:null,
 seatsFor,query,chooseFamily,undo,fit,commit,keys,sail,stage:()=>({parts:stageParts.length,roots:stageRoots.length,open:roots.length,groups:stageGroups.length,shapes:libraryShapes.size})};
