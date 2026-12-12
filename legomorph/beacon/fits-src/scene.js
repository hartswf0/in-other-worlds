let W=0,H=0,dpr=1,cam,anim=null,drag=null,lookAt=null,focusId=null;
let mode='orbit',night=false,selected=null,epoch=0,dirty=true,basic=false,split=0,targetSplit=0;
const world=$('world'),sea=$('sea'),under=$('under'),over=$('over');
const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.05,700);
const ray=new T.Raycaster(),mouse=new T.Vector2(),objects=new Map(),mats=new Map();
let ren,hemi,sun,fill,shadow,bulb,glow,ghost,headlight;
let state={parts:island(),rim:[],serial:1,title:'Beacon Island'},g=graph(state.parts);
let get=id=>g.get(id)?.a;
const paint=()=>{dirty=true};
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
 const sm=sun.shadow;sm.mapSize.set(2048,2048);Object.assign(sm.camera,{left:-26,right:26,top:26,bottom:-26,near:.2,far:108});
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
let preview=[],taken=new Set(),hotspots=[],litPart=null;
function rebuild(){
 g=graph(state.parts);
 const valid=new Set(state.parts.map(a=>a.id));
 for(const [id,m]of objects)if(!valid.has(id)||get(id).n!==m.userData.n){scene.remove(m);objects.delete(id)}
 for(const b of state.parts)if(!objects.has(b.id))objects.set(b.id,newMesh(b));
 if(selected&&!valid.has(selected))selected=null;
 updateLight();
 if(ren)ren.shadowMap.needsUpdate=true;
 dirty=true;epoch++;
}
function updateLight(){
 litPart=state.parts.filter(p=>p.c===46&&p.y>2&&def(p).h>=2).sort((a,b)=>b.y-a.y)[0];
}
function stagePieces(){
 const moved=new Map(preview.map(a=>[a.id,a])),rendered=[];
 for(let a of state.parts){
   const m=objects.get(a.id),held=taken.has(a.id);
   if(held&&!moved.has(a.id)||moved.has(a.id)&&moved.get(a.id).n!==a.n){m.visible=false;continue}
   let b=moved.get(a.id)||a;
   m.visible=true;
   const y=b.y*.4+(held?.35:0)+split*b.y*.235;
   m.position.set(b.x,y,b.z);m.rotation.y=-b.r*PI/2;
   m.material=matFor(b.c,held?1:b.id===selected?2:0);
   m.children[0].visible=cam.scale>10;
   m.updateMatrixWorld();
   if(basic)rendered.push({...b,y:y/.4});
 }
 for(let b of preview)if(!objects.has(b.id)||objects.get(b.id).userData.n!==b.n){
  let m=newMesh(b);scene.remove(m);ghost.add(m);
  m.position.set(b.x,b.y*.4+(proof?0:.35),b.z);m.rotation.y=-b.r*PI/2;m.updateMatrixWorld();m.material=matFor(b.c,1);
  if(basic)rendered.push({...b,y:b.y+(proof?0:.88)});
 }
 if(litPart){bulb.position.set(litPart.x,litPart.y*.4+.6+split*litPart.y*.235,litPart.z);bulb.intensity=night?19:.75}
 else bulb.intensity=0;
 return rendered
}
function setNight(v){
 night=v;document.body.classList.toggle('night',night);
 hemi.intensity=v?.53:1.48;sun.intensity=v?.58:2.18;fill.intensity=v?.55:.62;
 sun.color.set(v?0xabbfff:0xfff0cc);hemi.color.set(v?0x96bbff:0xfffcf6);
 drawSea();dirty=true;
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
function lampPoint(a){
 const face=Math.min(width(a),depth(a))*.455;
 return atScreen(a.x+Math.sin(cam.yaw)*face,a.y*(.4+split*.235)+def(a).h*.2,a.z+Math.cos(cam.yaw)*face);
}
function pick(x,y,exclude=null){
 const meshes=[];
 for(const [id,m] of objects)if(!exclude?.has(id)&&!taken.has(id)&&m.visible)meshes.push(m);
 const hit=cast(x,y).intersectObjects(meshes,false)[0];
 if(!exclude&&litPart&&split<.05&&hit){
  const cp=lampPoint(litPart);
  if(Math.hypot(cp.x-x,cp.y-y)<clamp(cam.scale*.42,10,16)){
   const rayHit=cast(cp.x,cp.y).intersectObject(objects.get(litPart.id),false)[0];
   if(rayHit&&hit.distance>=rayHit.distance-2.5)return {a:litPart,p:rayHit.point};
  }
 }
 return hit?{a:get(hit.object.userData.id),p:hit.point}:null
}
function targetCam(to,duration=475){
 if(!cam||!duration){cam=to;setCam();dirty=true;anim=null;return}
 const from={...cam};
 to.yaw=from.yaw+Math.atan2(Math.sin(to.yaw-from.yaw),Math.cos(to.yaw-from.yaw));
 anim={from,to,start:performance.now(),duration};dirty=true
}
function fit(duration=440,keep=false){
 const narrow=W<641,low=H<540,open=mode==='apart';
 const p=open?state.parts.map(b=>({...b,y:b.y*1.5875})):state.parts;
 const yaw=keep?cam.yaw:mode==='plan'?0:narrow?.55:.41;
 const pitch=keep?cam.pitch:mode==='plan'?PI/2-.0001:narrow?.61:.53;
 const ww=W*(portrait()?.94:low?.67:.708),hh=H*(portrait()?.394:low?.61:.73);
 const ft=fitFor(p,yaw,pitch,ww,hh);
 ft.scale=Math.min(ft.scale,95);if(!p.length)ft.scale=Math.min(W/22,H/20);
 const dh=(portrait()?0:low?8:H*.025)/ft.scale;
 ft.cy-=Math.cos(pitch)*dh;ft.cx+=Math.sin(yaw)*Math.sin(pitch)*dh;ft.cz+=Math.cos(yaw)*Math.sin(pitch)*dh;
 focusId=null;targetCam(ft,duration);
}
function focus(b){
 if(!b)return;
 const yy=b.y*(.4+.235*split)+def(b).h*.2,span=Math.max(width(b),depth(b),def(b).h*.4);
 const scale=Math.min(W/(span+2.8),(H-130)/(span+2.8),Math.max(54,Math.min(132,Math.min(W,H)*.14)));
 focusId=b.id;targetCam({...cam,cx:b.x,cy:yy,cz:b.z,scale})
}
function size(){
 W=window.innerWidth;H=window.innerHeight;
 dpr=Math.min(2,devicePixelRatio||1,Math.sqrt(2800000/(W*H)));
 for(const cv of [under,over]){
  cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);cv.getContext('2d').setTransform(dpr,0,0,dpr,0,0)
 }
 if(ren){ren.setPixelRatio(dpr);ren.setSize(W,H,false)}
 else{world.width=W;world.height=H}
 drawSea();fit(0);dirty=true;
}
let cacheSea={};
function drawSea(){
 const q=sea.getContext('2d'),s=Math.min(1.3,1150/W);
 let w=sea.width=Math.round(W*s),h=sea.height=Math.round(H*s);
 if(cacheSea.w!==w||cacheSea.h!==h)cacheSea={w,h};
 if(cacheSea[night]){q.putImageData(cacheSea[night],0,0);return}
 const img=cacheSea[night]=q.createImageData(w,h),a=img.data,si=Math.sin;
 const deep=night?[4,23,46]:[6,74,93],light=night?[10,74,100]:[46,179,180],ice=night?[68,155,167]:[164,238,210];
 let seed=23,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
 for(let j=0,i=0;j<h;j++)for(let k=0;k<w;k++,i+=4){
  let x=k/s/26,y=j/s/13;
  let r=Math.hypot((k/w-.47)*1.55,(j/h-.52)*1.55);
  let u=x+.46*si(2.1*y+x*.45)+.13*si(4.1*y-x*1.4);
  let v=y+.33*si(x*1.4+y*.7)+.15*si(2.8*x-y)+.11*si(6*y+2*x);
  let ripple=(si(u+v*2)+si(v*3-u*.6)+si(2.9*v+u*1.3)+si(.85*u+v*1.4))*.22;
  let f=clamp(1.01-r+.10*ripple+.032*si(3*x+2*y)+.05*si(y*.8-x*.6)+.025*(rand()-.5),0,1);
  let hi=Math.max(0,ripple-.34)*.33+.25*smooth(.52,.15,r);
  for(let c=0;c<3;c++)a[i+c]=lerp(lerp(deep[c],light[c],f),ice[c],hi);
  a[i+3]=255
 }
 q.putImageData(img,0,0);
}
function shade(now){
 const q=under.getContext('2d');q.clearRect(0,0,W,H);
 paintPaper(q);if(spreadAmt>.18)return;
 const center=atScreen(0,.05,0);
 let r=cam.scale*17.9;
 q.save();q.translate(center.x,center.y);q.scale(1,Math.sin(cam.pitch));
 if(state.parts.length>20){
  let grad=q.createRadialGradient(0,0,0,0,0,r);
  grad.addColorStop(.32,'#031c2e99');grad.addColorStop(.76,'#021e3244');grad.addColorStop(.93,'#62ffec0d');grad.addColorStop(1,'#55e4c000');
  q.fillStyle=grad;q.fillRect(-r,-r,r*2,r*2)
 }
 q.restore();
 let rand=101;const roll=()=>((rand=Math.imul(rand,1664525)+1013904223>>>0)/4294967296);
 for(let i=0;i<165;i++){
  const x=roll()*W,y=roll()*H,w=roll()**2*19+2,ph=roll()*14,t=now*.001+ph;
  q.beginPath();q.strokeStyle='rgba(224,255,239,'+(.045+.22*Math.pow(.5+.5*Math.sin(t),3))+')';q.lineWidth=.7+roll()*1.25;
  let xx=x+Math.sin(t)*3; q.moveTo(xx,y);q.bezierCurveTo(xx+w*.2,y-2,xx+w*.56,y+1,xx+w,y-1);q.stroke();
 }
 if(state.parts.length===0||drag?.moved&&drag.type==='pieces'){
  q.lineWidth=1;q.fillStyle='#edfff8a8';
  let c=onPlane(W*.5,H*.5);
  const n=Math.ceil(Math.min(28,W/cam.scale/2));
  for(let x=-n;x<=n;x++)for(let z=-n;z<=n;z++){
   const pt=atScreen(Math.round(c.x)+x+.5,0,Math.round(c.z)+z+.5);
   q.fillRect(pt.x-1,pt.y-1,2,2)
  }
 }
}
function draw(){
 setCam();trackSeats();ghost.clear();
 const p=stagePieces();
 if(ren)ren.render(scene,camera);else raster(world,p,cam,'world');
 dirty=false
}
let compass=null;
function discMetric(x,y){
 if(!compass)return null;
 let {x:a,y:b,R}=compass,X=x-a,Y=(y-b)/Math.max(.15,Math.sin(cam.pitch));
 return {r:Math.hypot(X,Y)/R,R,ang:Math.atan2(Y,X)};
}
function drawCompass(q){
 if(spread)return;const f=focusId?get(focusId):null;
 const c=f?atScreen(f.x,f.y*.4,f.z):atScreen(0,.06,0);
 let R=cam.scale*(f?Math.max(width(f),depth(f))*.7+1:17.25);
 const k=Math.sin(cam.pitch);
 compass={...c,R};knobs=[];
 if(R>Math.max(W,H)*1.3||R<26||!state.parts.length)return;
 q.save();q.translate(c.x,c.y);q.scale(1,k);
 q.strokeStyle='#d1fee980';q.lineWidth=1.35;q.beginPath();q.arc(0,0,R,0,PI*2);q.stroke();
 q.strokeStyle='#fffcda9c';q.lineWidth=1.25;q.beginPath();
 for(let j=0;j<120;j++){let t=j*PI/60-cam.yaw,x=Math.sin(t),y=Math.cos(t),k=j%5===0?10:4;q.moveTo(x*(R+2),y*(R+2));q.lineTo(x*(R+k),y*(R+k))}
 q.stroke();q.setLineDash([4,9]);q.lineWidth=1;q.strokeStyle='#d7fff369';
 q.beginPath();q.arc(0,0,R+5,0,PI*2);q.stroke();q.restore();
 for(let i=0;i<4;i++){
  const yaw=i*PI/2,t=yaw-cam.yaw,x=c.x+R*Math.sin(t),y=c.y+R*k*Math.cos(t);
  const on=Math.cos(t)>.985,grip=drag?.type==='wheel';
  knobs.push({x,y,yaw});
  q.beginPath();q.arc(x,y,on||grip?6:4.3,0,PI*2);q.fillStyle=on?'#ffcf39':'#135963';q.fill();
  q.strokeStyle='#fffbe6';q.lineWidth=1.4;q.stroke();
  if(grip||focusId){
   q.fillStyle='#fbf7e9';q.font='11px Mono';q.textAlign='center';
   q.fillText(['FRONT','RIGHT','BACK','LEFT'][i],x+Math.sin(t)*26,y+Math.cos(t)*16+4)
  }
 }
}
function extras(t,top){
 if(!top){shade(t);drawCompass(under.getContext('2d'))}
 const q=over.getContext('2d');q.clearRect(0,0,W,H);
 if(!spread&&litPart&&!proof&&!taken.has(litPart.id)&&split<.35){
  const a=litPart,r=cam.scale,pt=lampPoint(a);
  const angle=t*.00067,dx=Math.cos(angle),dy=Math.sin(angle)*Math.sin(cam.pitch),power=night?.56:.135;
  const end=atScreen(a.x+Math.cos(angle+cam.yaw)*23,0,a.z+Math.sin(angle+cam.yaw)*23);
  const dir=Math.atan2(end.y-pt.y,end.x-pt.x),dist=Math.hypot(end.y-pt.y,end.x-pt.x);
  if(night){
   let beam=q.createLinearGradient(pt.x,pt.y,end.x,end.y);beam.addColorStop(0,'#fff5b864');beam.addColorStop(.62,'#ffe69824');beam.addColorStop(1,'#fff8ac00');
   q.fillStyle=beam;q.beginPath();q.moveTo(pt.x,pt.y);q.arc(pt.x,pt.y,dist,dir-.089,dir+.089);q.closePath();q.fill();
  }
  let g=q.createRadialGradient(pt.x,pt.y,.01,pt.x,pt.y,(night?3.3:1.75)*r);
  g.addColorStop(0,'rgba(255,251,186,'+(night?1:.67)+')');g.addColorStop(.37,'rgba(255,200,70,'+power+')');g.addColorStop(1,'#ffae2000');
  q.fillStyle=g;q.fillRect(pt.x-4*r,pt.y-4*r,8*r,8*r)
 }
 litStuds(q);
 const focus=get(selected),list=drag?.hold&&!drag.moved?drag.hold:preview.length?preview:focus?[focus]:[];
 if(list.length){
  q.lineWidth=1.8;q.lineJoin='round';
  for(const b of list){
   if((proof||list.length>30)&&b!==list[0])break;
   const bx=bounds(b),y=b.y*(.4+split*.235)+.012;
   const ring=[[bx.l,bx.t],[bx.r,bx.t],[bx.r,bx.b],[bx.l,bx.b]].map(([x,z])=>atScreen(x,y,z));
   q.beginPath();for(const k of ring)q.lineTo(k.x,k.y);q.closePath();
   q.strokeStyle=proof||drag?.proposal||focus?'#ffdd48':drag?.hold?'#affff3':'#ff6b54';q.stroke();
   if(b===list[0]&&drag?.proposal){
    q.fillStyle='#c6ffe747';q.fill();
   }
   if(b===list[0]&&focus&&!drag){
    for(const [x,z] of ports(b,'up')){
     let p=atScreen(x,y+def(b).h*.4+.205,z);
     q.beginPath();q.arc(p.x,p.y,clamp(cam.scale*.13,1.7,4),0,PI*2);q.fillStyle='#fffec8';q.fill();q.lineWidth=1;q.strokeStyle='#1c4848';q.stroke()
    }
   }
  }
 }
 if(aimed&&t<aimed.until){
  const b=aimed.a,p=atScreen(b.x,topOf(b)*.4,b.z),u=clamp((aimed.until-t)/470,0,1);
  q.beginPath();q.arc(p.x,p.y,8+21*(1-u),0,2*PI);q.strokeStyle='rgba(255,250,190,'+u+')';q.lineWidth=2;q.stroke()
 }else aimed=null;
}
function frame(t){
 const dt=Math.min(.6,(t-latest)*.001);latest=t;
 if(anim){
  const s=clamp((t-anim.start)/anim.duration,0,1),m=s*s*(3-2*s);
  for(let k of Object.keys(cam))cam[k]=lerp(anim.from[k],anim.to[k],m);
  if(s>=1)anim=null;paint();
 }
 if(!drag&&!anim&&Math.abs(spin)>.0008){cam.yaw+=spin*(dt*60);spin*=Math.pow(.90,dt*60);paint()}
 if(split!==targetSplit){
  split=lerp(split,targetSplit,1-Math.pow(.003,dt));if(Math.abs(split-targetSplit)<.003)split=targetSplit;
  if(ren)ren.shadowMap.needsUpdate=true;paint()
 }
 const redraw=dirty;
 if(redraw)draw();
 if(redraw||spreadAmt!==+spread||t-shadeTime>(night||aimed?38:120)){extras(t);shadeTime=t}
 else if(litDirty)extras(t,true);
 litDirty=false;
 redrawField(t,redraw);requestAnimationFrame(frame)
}
