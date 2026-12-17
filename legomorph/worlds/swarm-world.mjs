// The Field Station is a navigable archipelago, not a claim that the originals have been translated.
// Each island is a door to an independent executable experiment or to an original source.
const canvas=document.getElementById('world'),labels=document.getElementById('placards');
const places=[
 {id:'pragmatics',name:'Pragmatics',x:-64,z:-49,color:0x6f9479,href:'swarm-pragmatics.html'},
 {id:'genetics',name:'Genetics',x:0,z:-49,color:0x8f9b50,href:'swarm-genetics.html'},
 {id:'grammar',name:'Grammar',x:64,z:-49,color:0x6b8eaa,href:'swarm-grammar.html'},
 {id:'game',name:'Railway',x:-64,z:0,color:0x8b8d5c,href:'https://hartswf0.github.io/the-fork/RAILWAY%20GAME/railway-full-integration.html',source:true},
 {id:'film',name:'WYGWYL',x:0,z:0,color:0xb09570,href:'https://hartswf0.github.io/cineosis-lab/lab/wygwyl.html',source:true},
 {id:'field',name:'Unsettled Field',x:64,z:0,color:0x8aab75,href:'https://hartswf0.github.io/unsettled-atlas/field-of-unsettled-coordinates-mobile-time-map.html',source:true},
 {id:'archaeology',name:'Archaeology',x:-64,z:49,color:0xb79b6c,href:'swarm-archaeology.html'},
 {id:'ecology',name:'Ecology',x:0,z:49,color:0x588a71,href:'swarm-ecology.html'},
 {id:'stud',name:'Executable stud',x:64,z:49,color:0x968caa,href:'swarm-stud.html'}
];
const narrow=innerWidth/innerHeight<.8;
if(narrow){const positions={pragmatics:[-28,-92],genetics:[28,-92],grammar:[-28,-46],archaeology:[28,-46],game:[-28,0],film:[28,0],field:[-28,46],ecology:[28,46],stud:[0,92]};for(const p of places)[p.x,p.z]=positions[p.id];}
try{
const THREE=await import('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js');
const R=new THREE.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'});
R.setPixelRatio(Math.min(devicePixelRatio||1,1.6));R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.97;
const scene=new THREE.Scene();scene.background=new THREE.Color(0x6d9ba1);scene.fog=new THREE.FogExp2(0x86aaab,.0019);
const hemi=new THREE.HemisphereLight(0xf9f4d5,0x557663,1.6);scene.add(hemi);const sun=new THREE.DirectionalLight(0xffe7c5,2.65);sun.position.set(-80,140,54);scene.add(sun);
const fill=new THREE.DirectionalLight(0x91c9cf,.65);fill.position.set(80,30,-90);scene.add(fill);
const world=new THREE.Group();scene.add(world);let seed=615;function rand(){seed=(seed*16807)%2147483647;return(seed-1)/2147483646}
const waterMat=new THREE.ShaderMaterial({
 uniforms:{t:{value:0},light:{value:new THREE.Color(0x439799)},deep:{value:new THREE.Color(0x0c4b58)}},
 vertexShader:'varying vec3 p; void main(){p=(modelMatrix*vec4(position,1.0)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.0);}',
 fragmentShader:'varying vec3 p; uniform float t; uniform vec3 light; uniform vec3 deep; void main(){float v=sin(p.x*.13+p.z*.08+t*.27)+.46*sin(p.x*.46-p.z*.31+t*.51)+.24*sin(p.x*.91+p.z*.63-t*.3); float v2=sin(p.z*.23+p.x*.045+t*.18); float f=smoothstep(-1.4,1.55,v)*.31+smoothstep(.85,1.66,v)*.14+.06*v2; gl_FragColor=vec4(mix(deep,light,clamp(.22+f,0.,1.)),1.); }'
});const water=new THREE.Mesh(new THREE.PlaneGeometry(1800,1800),waterMat);water.rotation.x=-Math.PI/2;water.position.y=-1.4;scene.add(water);
const cube=new THREE.BoxGeometry(1,1,1),cyl=new THREE.CylinderGeometry(.36,.39,.22,10),ball=new THREE.SphereGeometry(.5,12,8),rows=[],studs=[],moving=[],videoStudy={frames:0,mode:"waiting"};
const mtx=new THREE.Matrix4(),quat=new THREE.Quaternion(),vpos=new THREE.Vector3(),scale=new THREE.Vector3(),col=new THREE.Color();
function brick(x,y,z,w,h,d,c,top=true){rows.push({x,y:y+h/2,z,w,h,d,c});if(top){const nx=Math.max(1,Math.round(w/2)),nz=Math.max(1,Math.round(d/2));for(let ix=0;ix<nx;ix++)for(let iz=0;iz<nz;iz++)studs.push({x:x+(ix-(nx-1)/2)*w/nx,y:y+h+.12,z:z+(iz-(nz-1)/2)*d/nz,c});}}
function dynamic(x,y,z,w,h,d,c){const g=new THREE.Group(),mat=new THREE.MeshStandardMaterial({color:c,roughness:.42});const box=new THREE.Mesh(cube,mat);box.scale.set(w,h,d);box.position.y=h/2;g.add(box);for(let i=-(w/2)+1;i<w/2;i+=2){const s=new THREE.Mesh(cyl,mat);s.position.set(i,h+.12,0);g.add(s)}g.position.set(x,y,z);world.add(g);return g}
function tone(c,delta){col.setHex(c);col.offsetHSL(0,0,delta);return col.getHex()}
function plate(p){
 const W=22,H=17;
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){
  let dx=(i-(W-1)/2)*2,dz=(j-(H-1)/2)*2;let edge=Math.abs(dx)>19&&Math.abs(dz)>12;if(edge&&rand()>.33)continue;
  let c=(i<1||i>W-2||j<1||j>H-2)?0xb5a071:tone(p.color,(rand()-.5)*.10);
  brick(p.x+dx,-.93,p.z+dz,1.98,1.04,1.98,0xb29b6b,false);
  brick(p.x+dx,.11,p.z+dz,1.97,.55,1.97,c,true);
 }
 // Recessed physical access apron, visible as a concrete surface.
 brick(p.x,.65,p.z+12,20,.65,4, p.source?0x526b6a:0xdbcfaa,false);
}
const local=(p,x,y,z,w,h,d,c,t=true)=>brick(p.x+x,y,p.z+z,w,h,d,c,t);
function bridge(x1,z1,x2,z2){
 let l=Math.hypot(x2-x1,z2-z1);let dx=(x2-x1)/l,dz=(z2-z1)/l;for(let i=0;i<=l;i+=2){let x=x1+dx*i,z=z1+dz*i;brick(x,-.65,z,2.05,.9,2.05,0xb19f7d,false);brick(x,.22,z,2.02,.42,2.02,0x556466,false);if(i%6===0)brick(x,.64,z,.70,.08,.70,0xe9c768,false);}}
for(const p of places)plate(p);
if(narrow){for(let i=0;i<places.length;i++)for(let j=i+1;j<places.length;j++){let a=places[i],b=places[j],dx=b.x-a.x,dz=b.z-a.z;if(Math.abs(dz)<1&&Math.abs(dx)===56){bridge(a.x+Math.sign(dx)*22,a.z,b.x-Math.sign(dx)*22,b.z)}else if(Math.abs(dx)<1&&Math.abs(dz)===46){bridge(a.x,a.z+Math.sign(dz)*17,b.x,b.z-Math.sign(dz)*17)}}bridge(-28,63,0,75);bridge(28,63,0,75)}else{for(let c=0;c<3;c++){let p=places[c],q=places[c+3],r=places[c+6];bridge(p.x,p.z+17,q.x,q.z-17);bridge(q.x,q.z+17,r.x,r.z-17)}bridge(-42,0,-22,0);bridge(22,0,42,0);}
// Distinct experimental terrain. These are animated signs for entry to the real labs, not an imitation of those labs.
for(const p of places){
 if(p.id==='pragmatics'){for(let i=0;i<3;i++){let x=-12+i*12;local(p,x,.67,-3,10,.72,12,[0x173e44,0x869187,0x3d786f][i]);local(p,x,1.4,-3,7,.2,8,0xc7b486,false)}let part=dynamic(p.x-12,2,p.z-3,5,1.25,4,0xefb955);moving.push(t=>{let k=Math.floor(t/3)%3,f=(t%3)/3;part.position.x=p.x-12+12*k+12*Math.min(1,Math.max(0,(f-.62)*2.65));if(k===2)part.position.x=p.x+12-24*Math.min(1,Math.max(0,(f-.62)*2.65));part.position.y=1.65+Math.sin(Math.PI*Math.min(1,Math.max(0,(f-.6)*2.5)))*2.5})}
 if(p.id==='genetics'){for(let z=-9;z<=5;z+=2){local(p,-10,.68,z,8,.55,2,0x4f7464);local(p,10,.68,z,8,.55,2,0x7e6097);local(p,0,.68,z,8,.55,2,0xb57b4c)}for(let i=0;i<7;i++){let atom=dynamic(p.x-12+i*4,1.4,p.z-3,2,1.3,4,i%2?0xe8c367:0x78aeb0);moving.push(t=>{atom.position.z=p.z-9+((t*2.3+i*2)%15);atom.position.y=1.3+Math.sin(t*2+i)*.22})}}
 if(p.id==='grammar'){for(let j=0;j<3;j++)for(let i=0;i<4;i++){local(p,-12+i*8,.68,-9+j*7,6,.9,5,[0x7ba8b5,0xe4b763,0x986fa3][j]);local(p,-12+i*8,1.58,-9+j*7,2,.28,2,0xf3e5c8)}for(let i=0;i<4;i++)local(p,-12+i*8,.67,-1,3,.3,17,0x456268,false)}
 if(p.id==='game'){
  // The original grid is 45m × 45m, 9×9, main radius 15m. Scale actual coordinates to this island.
  const step=3.1, radius=15/5*step;
  for(let r=0;r<9;r++)for(let c=0;c<9;c++)local(p,(c-4)*step,.68,(r-4)*step-1,step-.20,.32,step-.20,(r+c)%2?0x527764:0x6b866b,false);
  for(let i=0;i<48;i++){let a=i/48*6.283;for(let dr of [-.7,.7])local(p,Math.cos(a)*(radius+dr),1.01,-1+Math.sin(a)*(radius+dr),1.35,.26,1.35,0xc2b9a7,false);}
  let tr=dynamic(p.x+radius,1.3,p.z-1,4.8,1.8,2.5,0xb04846),wagon=dynamic(p.x+radius,1.3,p.z-1,4,1.1,2.5,0xdec388);
  moving.push(t=>{let a=t*.30,b=a-.49;tr.position.set(p.x+radius*Math.cos(a),1.3,p.z-1+radius*Math.sin(a));tr.rotation.y=-a-Math.PI/2;wagon.position.set(p.x+radius*Math.cos(b),1.3,p.z-1+radius*Math.sin(b));wagon.rotation.y=-b-Math.PI/2;});
 }
 if(p.id==='film'){
  // P002 in the actual WYGWYL Suite shot manifest; each pixel is an individual solid LDraw-like brick.
  const cols=24,lines=12,n=cols*lines,mat=new THREE.MeshStandardMaterial({roughness:.51}),viewBrick=new THREE.InstancedMesh(cube,mat,n),viewStud=new THREE.InstancedMesh(cyl,mat,n);
  local(p,0,.66,-3,39,.48,21,0x243d3d,false);
  for(let i=0;i<n;i++){
   let x=p.x+(i%cols-(cols-1)/2)*1.5,z=p.z-3+(Math.floor(i/cols)-(lines-1)/2)*1.5;
   mtx.compose(vpos.set(x,1.44,z),quat,scale.set(1.47,.60,1.47));viewBrick.setMatrixAt(i,mtx);
   mtx.compose(vpos.set(x,1.85,z),quat,scale.set(1.30,.83,1.30));viewStud.setMatrixAt(i,mtx);
   col.setHex(0x435b5b);viewBrick.setColorAt(i,col);viewStud.setColorAt(i,col);
  }
  world.add(viewBrick,viewStud);
  const cv=document.createElement('canvas');cv.width=cols;cv.height=lines;const cx=cv.getContext('2d',{willReadFrequently:true});const vid=document.createElement('video');
  vid.crossOrigin='anonymous';vid.muted=true;vid.playsInline=true;vid.loop=true;vid.preload='auto';
  vid.src='https://hartswf0.github.io/cineosis-lab/lab/clips/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.mp4';
  vid.addEventListener('loadedmetadata',()=>{vid.currentTime=1.8;vid.play().catch(()=>{})},{once:true});
  const image=new Image();image.crossOrigin='anonymous';image.src='https://hartswf0.github.io/cineosis-lab/lab/thumbs/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.jpg';
  let last=-1,still=false;
  moving.push(t=>{if(t-last<.16)return;last=t;let src=vid.readyState>=2?vid:!still&&image.complete&&image.naturalWidth?image:null;if(!src)return;
   try{cx.drawImage(src,0,0,cols,lines);const pix=cx.getImageData(0,0,cols,lines).data;for(let i=0;i<n;i++){col.setRGB(pix[i*4]/255,pix[i*4+1]/255,pix[i*4+2]/255,THREE.SRGBColorSpace);viewBrick.setColorAt(i,col);viewStud.setColorAt(i,col)}viewBrick.instanceColor.needsUpdate=true;viewStud.instanceColor.needsUpdate=true;if(src===vid){videoStudy.mode='decoded source clip';videoStudy.frames++;}else{still=true;videoStudy.mode='source thumbnail';}}
   catch(e){videoStudy.mode='unavailable';}
  });
 }
 if(p.id==='field'){
  // Coordinates and routes copied from original createWorld / thresholds (lines 416–424, 752–766).
  const points=[[-38,-34],[-30,-24],[-18,-6],[-6,5],[6,2],[15,12],[26,5],[28,-22],[-38,-34]],branches=[[[-30,-24],[-25,-16]],[[-6,5],[0,0]],[[6,2],[22,-5]],[[15,12],[14,23]],[[-6,5],[-14,26]]],sf=.45;
  for(const [i,arr] of [points,...branches].entries())for(let j=0;j<arr.length-1;j++){let [a,b]=[arr[j],arr[j+1]],d=Math.hypot((b[0]-a[0])*sf,(b[1]-a[1])*sf);for(let k=0;k<=d;k+=.85){let f=k/d;local(p,(a[0]+(b[0]-a[0])*f)*sf,.67,(a[1]+(b[1]-a[1])*f)*sf-1,1.45,.30,1.45,i===0?0xd5be91:0xc2b08b,false);}}
  const colors=[0xe6b84d,0xb8a4d6,0x9fbe72,0x8cc7a2,0xd47745,0xe2866d,0x8cc7a2];
  for(let i=1;i<8;i++)local(p,points[i][0]*sf,1.06,points[i][1]*sf-1,2.4,1.6,2.4,colors[i-1],true);
  for(const [x,z] of [[-12,-7],[10,-7],[29,-15],[5,16],[-24,14],[-4,27]]){local(p,x*sf,.67,z*sf-1,.8,1.8,.8,0x345657,false);local(p,x*sf,2.47,z*sf-1,1.6,.45,1.6,0x7fc5be,false)}
  let pilgrim=dynamic(p.x,1.1,p.z,1.45,1.9,1.45,0xf5d486);moving.push(t=>{let i=Math.floor(t*.35)%8,f=t*.35%1,a=points[i],b=points[i+1];pilgrim.position.set(p.x+(a[0]+(b[0]-a[0])*f)*sf,1.1,p.z+(a[1]+(b[1]-a[1])*f)*sf-1)});
 }
 if(p.id==='archaeology'){for(let r=0;r<4;r++)for(let c=0;c<8;c++){let h=.5+(r+c)%3*.7;local(p,-14+c*4,.67,-10+r*6,3.9,h,4.5,[0xbba478,0xd4b982,0x8e8a6c,0x6a8270][(r+c)%4])}for(let z=-9;z<10;z+=2)local(p,16,.67,z,3,.75,2,0x384e4b)}
 if(p.id==='ecology'){for(let i=0;i<9;i++){let x=-12+(i%3)*12,z=-10+Math.floor(i/3)*8;local(p,x,.67,z,8,.55,6,[0x315d61,0x668e65,0xbd9c5d][i%3]);for(let j=0;j<3;j++)local(p,x-2+j*2,1.22,z,1.8,.5+(i+j)%3*.5,1.8,0xe0cf9d)}let atom=dynamic(p.x-12,1.25,p.z-10,2,2,2,0xf3c468);moving.push(t=>{atom.position.x=p.x+12*Math.cos(t*.54);atom.position.z=p.z-2+8*Math.sin(t*.54)})}
 if(p.id==='stud'){for(let j=0;j<3;j++)for(let i=0;i<4;i++){let x=-12+i*8,z=-9+j*7;local(p,x,.67,z,5,1,5,0x556c70);local(p,x,1.67,z,2.6,.55,2.6,[0xe1b960,0x7ec3b4,0xac91cb][j]);if(i<3)local(p,x+4,.67,z,3,.4,1.2,0x204e52,false);if(j<2)local(p,x,.67,z+3.5,1.2,.4,2,0x204e52,false)}let pulse=dynamic(p.x-12,2.1,p.z-9,1.5,.9,1.5,0xfce4a0);moving.push(t=>{pulse.position.x=p.x-12+(t*5%24);pulse.position.z=p.z-9+7*(Math.floor(t*5/24)%3)})}
}
function instance(geom,array,stud=false){
 const mat=new THREE.MeshStandardMaterial({roughness:stud?.43:.66,metalness:0});const mesh=new THREE.InstancedMesh(geom,mat,array.length);mesh.castShadow=false;mesh.receiveShadow=false;let i=0;
 for(const a of array){vpos.set(a.x,a.y,a.z);scale.set(stud?1.8:a.w,stud?1:a.h,stud?1.8:a.d);mtx.compose(vpos,quat,scale);mesh.setMatrixAt(i,mtx);mesh.setColorAt(i,col.setHex(a.c));i++}mesh.instanceMatrix.needsUpdate=true;mesh.instanceColor.needsUpdate=true;world.add(mesh);return mesh
}
instance(cube,rows);instance(cyl,studs,true);
// Anchored native links, not a screen-fixed navigation menu; each remains directly usable.
for(const p of places){const a=document.createElement('a');a.className='place'+(p.source?' source':'');a.textContent=p.name;a.href=p.href;a.dataset.place=p.id;a.setAttribute('aria-label',p.source?'Open original '+p.name:'Enter '+p.name+' swarm');labels.append(a);p.link=a;}
let aspect=1,view=164,target=new THREE.Vector3(0,0,0),camera=new THREE.OrthographicCamera(-150,150,150,-150,1,1200),yaw=.11,tilt=.90;
const offset=new THREE.Vector3(),project=new THREE.Vector3();
const initial=()=>{aspect=innerWidth/innerHeight;view=narrow?Math.max(202,124/Math.max(.3,aspect)):Math.max(145,218/Math.max(.3,aspect));target.set(0,0,0);yaw=.11;tilt=.90;updateCamera()};
function updateCamera(){
 aspect=innerWidth/innerHeight;R.setSize(innerWidth,innerHeight,false);
 camera.left=-view*aspect/2;camera.right=view*aspect/2;camera.top=view/2;camera.bottom=-view/2;
 offset.set(Math.sin(yaw)*Math.cos(tilt)*300,Math.sin(tilt)*300,Math.cos(yaw)*Math.cos(tilt)*300);camera.position.copy(target).add(offset);camera.lookAt(target);camera.updateProjectionMatrix();camera.updateMatrixWorld();
}
function projectLabels(){for(const p of places){project.set(p.x,2,p.z+12);project.project(camera);let x=(project.x+1)*innerWidth/2,y=(1-project.y)*innerHeight/2;p.link.style.left=x+'px';p.link.style.top=y+'px';p.link.style.visibility=(x<-100||x>innerWidth+100||y<-30||y>innerHeight+30)?'hidden':'visible'}}
const drag=new Map(),ground=new THREE.Plane(new THREE.Vector3(0,1,0),0),ray=new THREE.Raycaster();
function groundAt(x,y){ray.setFromCamera(new THREE.Vector2(x/innerWidth*2-1,1-y/innerHeight*2),camera);return ray.ray.intersectPlane(ground,new THREE.Vector3())}
function zoom(f,x=innerWidth/2,y=innerHeight/2){let old=groundAt(x,y);view=THREE.MathUtils.clamp(view*f,35,900);updateCamera();let next=groundAt(x,y);if(old&&next)target.add(old.sub(next));updateCamera()}
let down=null;canvas.addEventListener('pointerdown',e=>{canvas.setPointerCapture(e.pointerId);drag.set(e.pointerId,{x:e.clientX,y:e.clientY});if(drag.size===1)down={x:e.clientX,y:e.clientY,changed:false};else if(down)down.changed=true;});
canvas.addEventListener('pointermove',e=>{let p=drag.get(e.pointerId);if(!p)return;let ox=p.x,oy=p.y;let others=[...drag.entries()].filter(([id])=>id!==e.pointerId);if(others.length){const q=others[0][1],old=Math.hypot(ox-q.x,oy-q.y),nu=Math.hypot(e.clientX-q.x,e.clientY-q.y);if(old>5&&nu>5)zoom(old/nu,(e.clientX+q.x)/2,(e.clientY+q.y)/2);down&&(down.changed=true)}else{let a=groundAt(ox,oy),b=groundAt(e.clientX,e.clientY);if(a&&b){target.add(a.sub(b));updateCamera()};if(down&&Math.hypot(e.clientX-down.x,e.clientY-down.y)>6)down.changed=true;}p.x=e.clientX;p.y=e.clientY;});
function end(e){drag.delete(e.pointerId);if(drag.size===0&&down){if(!down.changed&&e.type==='pointerup'){const g=groundAt(e.clientX,e.clientY),p=g&&places.find(a=>Math.abs(a.x-g.x)<21&&Math.abs(a.z-g.z)<16);if(p)location.href=p.href}down=null}}
canvas.addEventListener('pointerup',end);canvas.addEventListener('pointercancel',end);canvas.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(e.deltaY*.001),e.clientX,e.clientY)},{passive:false});
canvas.addEventListener('keydown',e=>{let key=e.key;if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','+','-','=','Home'].includes(key))return;e.preventDefault();if(key==='Home')initial();else if(key==='+'||key==='=')zoom(.85);else if(key==='-')zoom(1.18);else{target.x+=(key==='ArrowLeft'?-1:key==='ArrowRight'?1:0)*view*.09;target.z+=(key==='ArrowUp'?-1:key==='ArrowDown'?1:0)*view*.09;updateCamera()}});
document.getElementById('home').onclick=initial;window.addEventListener('resize',updateCamera);initial();
const start=performance.now();function frame(now){let t=Math.max(0,(now-start)*.001);waterMat.uniforms.t.value=t;for(const f of moving)f(t);projectLabels();R.render(scene,camera);requestAnimationFrame(frame)}requestAnimationFrame(frame);
window.SEMIOSIS_SWARM={places,rows:rows.length,studs:studs.length,renderer:R,camera,zoom,videoStudy};
}catch(e){console.error('Field Station',e);document.getElementById('fallback').hidden=false;document.getElementById('hint').textContent='Open an independent swarm';}
