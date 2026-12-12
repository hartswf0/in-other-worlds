// The actors and architecture share the same ground coordinates as the simulation.
function islandScene(canvas){
  const T=THREE,options={antialias:true,powerPreference:'low-power'};
  const gl=canvas.getContext('webgl2',options)||canvas.getContext('webgl',options);
  const renderer=gl?new T.WebGLRenderer({canvas,context:gl,...options}):islandSoftwareRenderer(canvas);
  renderer.setPixelRatio(Math.min(devicePixelRatio,1.7));renderer.outputColorSpace=T.SRGBColorSpace;
  const scene=new T.Scene(),camera=new T.OrthographicCamera(-12,12,9,-9,.1,160);
  scene.background=new T.Color(0x91c9c5);scene.fog=new T.FogExp2(0x9bcac2,.008);
  scene.add(new T.HemisphereLight(0xfff6df,0xb3a58c,2.1));
  const sun=new T.DirectionalLight(0xffedc3,2.1);sun.position.set(-9,17,9);scene.add(sun);
  const materials=new Map(),geo={box:new T.BoxGeometry(),ball:new T.SphereGeometry(1,10,7),rock:new T.IcosahedronGeometry(1,0),rod:new T.CylinderGeometry(1,1,1,10),cone:new T.ConeGeometry(1,1,8)};
  const batch=new Map(),matrix=new T.Object3D();
  function mat(color){if(!materials.has(color))materials.set(color,new T.MeshStandardMaterial({color,roughness:.95,flatShading:true}));return materials.get(color)}
  function shape(type,c,x,y,z,w,h,d,parent=null,rx=0,ry=0,rz=0){
    const obj=parent?new T.Mesh(geo[type],mat(c)):matrix;
    obj.position.set(x,y,z);obj.scale.set(w,h,d);obj.rotation.set(rx,ry,rz);
    if(parent){parent.add(obj);return obj}
    obj.updateMatrix();const key=type+':'+c;if(!batch.has(key))batch.set(key,{type,c,items:[]});batch.get(key).items.push(obj.matrix.clone());
  }
  const box=(...a)=>shape('box',...a),orb=(...a)=>shape('ball',...a),rod=(...a)=>shape('rod',...a),rock=(...a)=>shape('rock',...a);
  const group=parent=>{const g=new T.Group();parent.add(g);return g};
  let seed=73;function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
  function beam(a,b,r,c){const A=new T.Vector3(...a),B=new T.Vector3(...b),v=B.clone().sub(A),mid=A.addScaledVector(v,.5);const o=new T.Mesh(geo.rod,mat(c));o.position.copy(mid);o.scale.set(r,v.length(),r);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.normalize());scene.add(o)}
  const shore=[];
  for(let i=0;i<72;i++){
    const a=i*Math.PI/36,rad=1+.038*Math.sin(3*a)+.052*Math.cos(5*a)+.014*rand();shore.push([8.35*Math.cos(a)*rad,6.2*Math.sin(a)*rad]);
  }
  function landLayer(top,bottom,scale,baseScale,topColor,sideColor){
    const pts=[];const colors=[];const tri=(a,b,c,color)=>{pts.push(...a,...b,...c);const col=new T.Color(color);for(let j=0;j<3;j++)colors.push(col.r,col.g,col.b)};
    shore.forEach(([x,z],i)=>{const [nx,nz]=shore[(i+1)%shore.length];const a=[x*scale,top,z*scale],b=[nx*scale,top,nz*scale],u=[x*baseScale,bottom,z*baseScale],v=[nx*baseScale,bottom,nz*baseScale];tri([0,top,0],b,a,topColor);tri(a,b,u,sideColor);tri(b,v,u,sideColor)});
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pts,3));g.setAttribute('color',new T.Float32BufferAttribute(colors,3));g.computeVertexNormals();scene.add(new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide})));
  }
  landLayer(-.18,-.68,1.05,1.10,0xdcc595,0xb9a479);landLayer(0,-.18,1,1.025,0x92a663,0x8e925b);
  const tide=new T.ShaderMaterial({
    uniforms:{time:{value:0}},
    vertexShader:`varying vec2 sea;void main(){vec4 p=modelMatrix*vec4(position,1.);sea=p.xz;gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`varying vec2 sea;uniform float time;
      void main(){
        float r=length(sea/vec2(8.35,6.2)),a=atan(sea.y/6.2,sea.x/8.35);
        float coast=r-(1.+.038*sin(3.*a)+.052*cos(5.*a));
        float w=sin(sea.x*2.8+sea.y*4.5-time*1.4+.7*sin(sea.y*1.9))+.5*sin(sea.x*5.1-sea.y*2.+time);
        vec3 c=mix(vec3(.055,.22,.26),vec3(.29,.64,.60),exp(-max(0.,coast)*1.6));
        float surf=1.-smoothstep(.014,.036,abs(coast-.135-.023*sin(a*28.-time)));
        float chart=pow(max(0.,cos(coast*40.)),18.)*exp(-max(0.,coast)*2.);
        c+=.045*w+vec3(.28,.30,.24)*(surf+chart*.32)+.085*smoothstep(.85,1.45,w);
        gl_FragColor=vec4(c,1.);
      }`
  });
  const ocean=new T.Mesh(new T.PlaneGeometry(240,240),tide);
  ocean.rotation.x=-Math.PI/2;ocean.position.y=-.73;scene.add(ocean);
  for(let i=0;i<48;i++){const [x,z]=shore[(rand()*72)|0];rock(0x8e9485,x*1.03,-.32,z*1.04,.18+rand()*.5,.15+rand()*.24,.15+rand()*.32,null,0,rand()*3)}
  function path(a,b,width=.57){
    const dx=b[0]-a[0],dz=b[1]-a[1];box(0xcab588,(a[0]+b[0])/2,.013,(a[1]+b[1])/2,width,.021,Math.hypot(dx,dz),null,0,Math.atan2(dx,dz));
    rod(0xcab588,b[0],.014,b[1],width*.5,.02,width*.5);
  }
  const P=IslandWorld.place;
  for(const [a,b] of [['porch','fork'],['fork','dock'],['fork','orchard'],['fork','hill'],['fork','gate'],['gate','pen'],['porch','sill']])path(P[a],P[b]);
  function tree(x,z,k,fruit=false){
    rod(0x664e38,x,.8*k,z,.13*k,1.6*k,.13*k);rock(0x496c48,x,1.9*k,z,1.05*k,1.14*k,.85*k);
    rock(0x66864a,x-.4*k,2.26*k,z+.08*k,.7*k,.68*k,.71*k);
    if(fruit)for(let i=0;i<7;i++){const a=i*.90;orb(0xc76840,x+Math.cos(a)*.75*k,(1.85+rand()*.35)*k,z+Math.sin(a)*.64*k,.09,.09,.09)}
  }
  for(const [x,z,k] of [[-6,1.3,1],[-5.8,3.3,.87],[-6.3,-1,.92],[-4.7,-3.7,1],[1,-4.6,.82],[2.5,-4.5,.72],[5.9,-1.4,.83]])tree(x,z,k,x< -5);
  for(let i=0;i<220;i++){const x=(rand()-.5)*16,z=(rand()-.5)*12;if((x/8)**2+(z/5.9)**2>.91||(x>-4.3&&x<.7&&z> -4.5&&z<1.3))continue;
    const c=rand()>.78?0xe7ce82:0x82995c;rock(c,x,.055,z,.055+rand()*.05,.08+rand()*.09,.045);}
  // Cottage shell, opening, furnished interior and a roof that lifts out of view.
  const roof=group(scene),front=group(scene);
  box(0x797965,-2,.10,-2,3.72,.2,3.45);box(0xb59267,-2,.22,-2,3.55,.12,3.25);
  box(0xe5d5a9,-2,1.09,-3.67,3.66,1.88,.15);box(0xe3cea2,-3.77,1.09,-2,.16,1.88,3.45);
  box(0xe6d4ac,-.23,.55,-2,.18,.83,3.45);box(0xe6d4ac,-.23,1.65,-3.16,.18,.97,1.03);box(0xe6d4ac,-.23,1.65,-.83,.18,.97,.97);
  for(const x of [-3.22,-.78])box(0xe6d4ac,x,1.1,-.34,1.16,1.9,.17,front);
  box(0x674a35,-2,1.93,-.28,3.63,.15,.2,front);
  for(const x of [-3.77,-2.58,-1.42,-.24])box(0x6a4f37,x,1.04,-.21,.10,1.92,.13,front);
  for(const x of [-3.2,-.8]){box(0x445e59,x,1.22,-.217,.55,.65,.07,front);box(0xcebf97,x,1.22,-.15,.05,.65,.05,front)}
  for(const side of [-1,1]){
    box(0x98513a,-2+side*.95,2.42,-2,2.33,.18,3.88,roof,0,0,-side*.47);
    for(let i=0;i<9;i++)box(0xa65d42,-2+side*.95,2.52,-3.8+i*.44,2.34,.06,.07,roof,0,0,-side*.47);
  }
  box(0xb8a487,-3.03,2.75,-2.87,.47,1.17,.55,roof);
  const door=group(scene);door.position.set(-2.53,.18,-.23);box(0x557566,.52,.79,0,1.02,1.57,.1,door);orb(0xe3bb69,.87,.75,.08,.06,.06,.06,door);
  const shutter=group(scene);shutter.position.set(-.11,.99,-2.71);box(0x668370,0,.39,.7,.11,.82,1.4,shutter);
  box(0x7f5638,-2.95,.75,-2.3,.75,.12,.98);for(const z of [-2.65,-1.95])box(0x68513d,-2.95,.48,z,.53,.55,.1);
  const flour=orb(0xf3e1b3,-2.95,1.04,-2.3,.22,.28,.21,scene);
  // Jetty, beacon, village bell, fork sign, and open-sided sheep pen.
  for(let i=0;i<11;i++)box(0x9d7d56,2.7,.05,4.8+i*.2,1.4,.12,.18);
  for(const x of [2.04,3.36])for(const z of [5,6.7])rod(0x6e5943,x,-.02,z,.08,.78,.08);
  rod(0x8a7459,4.3,.7,-2.4,.23,1.4,.23);orb(0xf5c56a,4.3,1.52,-2.4,.26,.29,.26);
  for(const x of [1.55,2.25])rod(0x7a6042,x,.65,1.1,.06,1.3,.06);
  box(0x6f563e,1.9,1.3,1.1,.91,.12,.15);const bell=group(scene);bell.position.set(1.9,1.22,1.1);shape('cone',0xc49a45,0,-.22,0,.2,.4,.2,bell);
  const sign=group(scene);sign.position.set(...[P.fork[0],0,P.fork[1]]);rod(0x725b43,0,.48,0,.055,.96,.055,sign);box(0xe8cf95,.16,.88,0,.65,.20,.08,sign);
  const fence=(a,b)=>{const n=Math.ceil(distance2(a,b)/.95);for(let i=0;i<=n;i++){const t=i/n;box(0xa38358,a[0]+t*(b[0]-a[0]),.38,a[1]+t*(b[1]-a[1]),.10,.76,.10)}
    for(const y of [.3,.57])beam([a[0],y,a[1]],[b[0],y,b[1]],.045,0xb99b6d)};
  function distance2(a,b){return Math.hypot(a[0]-b[0],a[1]-b[1])}
  fence([4.1,.1],[6.35,.1]);fence([6.35,.1],[6.35,2.7]);fence([6.35,2.7],[4.1,2.7]);
  const cargo=group(scene);box(0x96603c,0,.22,0,.55,.4,.44,cargo);for(const x of [-.16,.16])box(0xead19a,x,.23,0,.05,.43,.45,cargo);
  const figures={};
  function person(id,coat,skin){
    const root=group(scene),body=group(root),arms=[],legs=[];
    box(coat,0,.89,0,.41,.58,.27,body);orb(skin,0,1.37,0,.18,.22,.17,body);orb(0x4f433a,0,1.51,-.01,.2,.11,.18,body);
    orb(skin,0,1.36,.15,.055,.055,.06,body);if(id==='nell'){rod(0xaa7047,0,1.54,0,.27,.05,.25,body);rod(0xc3915d,0,1.61,0,.16,.13,.16,body)}
    for(const side of [-1,1]){let leg=group(body);leg.position.set(side*.115,.65,0);box(0x354946,0,-.28,0,.15,.56,.17,leg);box(0x5f4533,0,-.56,.04,.16,.13,.25,leg);legs.push(leg);
      let arm=group(body);arm.position.set(side*.26,1.12,0);box(coat,0,-.16,0,.12,.33,.16,arm);orb(skin,0,-.39,0,.07,.13,.07,arm);arms.push(arm)}
    return figures[id]={root,body,legs,arms};
  }
  function animal(id,sheep,coat){
    const root=group(scene),body=group(root),legs=[],head=group(body),dark=sheep?0x5d564a:0x422e25;
    orb(coat,0,.46,0,sheep?.31:.21,sheep?.29:.21,sheep?.49:.40,body);
    head.position.set(0,sheep?.59:.62,.32);
    orb(sheep?dark:coat,0,.04,.10,.15,.18,.20,head);orb(dark,0,-.015,.24,.10,.08,.13,head);
    for(const side of [-1,1]){
      orb(dark,side*.145,.11,.04,.07,sheep?.075:.14,.075,head);orb(0x1f2625,side*.107,.1,.23,.035,.035,.029,head);
      for(const z of [-.25,.25]){const leg=group(body);leg.position.set(side*.135,.4,z);box(dark,0,-.16,0,.075,.32,.09,leg);legs.push(leg)}
    }
    const tail=group(body);tail.position.set(0,.48,-.32);orb(coat,0,.08,-.16,.055,.075,sheep?.09:.22,tail,-.4);
    const collar=orb(id==='pip'?0xf4894c:0x5398b0,0,.57,.28,.18,.07,.16,body);
    return figures[id]={root,body,legs,tail,head,collar};
  }
  person('nell',0xbc5a40,0xbd8666);person('ivo',0x436e85,0x986e55);animal('pip',false,0xa9663b);animal('moss',false,0x4d5145);animal('dot',true,0xe3d9ba);animal('fern',true,0xcdbf9d);
  for(const fig of Object.values(figures))orb(0x788557,0,.025,0,.37,.012,.36,fig.root);
  for(const {type,c,items} of batch.values()){const mesh=new T.InstancedMesh(geo[type],mat(c),items.length);items.forEach((m,i)=>mesh.setMatrixAt(i,m));scene.add(mesh)}
  const marks=new Map(IOW_MARKS.map(m=>[m.id,m])),inks=new Map();
  function printedInk(id){
    if(inks.has(id))return inks.get(id);
    const sheet=document.createElement('canvas');sheet.width=sheet.height=96;
    const ctx=sheet.getContext('2d');ctx.scale(.5,.5);ctx.fillStyle='#f8efd3';
    for(const path of marks.get(id).paths)if(path)ctx.fill(new Path2D(path),'evenodd');
    const material=new T.MeshBasicMaterial({map:new T.CanvasTexture(sheet),transparent:true,opacity:.94,depthWrite:false});
    inks.set(id,material);return material;
  }
  const paper=new T.PlaneGeometry(.42,.42),blank=new T.MeshBasicMaterial();
  const beds=Array.from({length:40},(_,i)=>{
    const p=IslandActs.xy(i),root=group(scene);root.position.set(p[0],.035,p[1]);
    const earth=box(0xa38d61,0,0,0,.49,.045,.49,root);
    const material=box(0x76974d,0,.1,0,.32,.19,.3,root);
    const sprout=rock(0x6e9046,0,.27,0,.20,.24,.18,root);
    const print=new T.Mesh(paper,blank);print.rotation.x=-Math.PI/2;print.position.y=.8;print.visible=false;root.add(print);
    return {root,earth,material,sprout,print};
  });
  const stains={soil:0xa79065,core:0x776449,furrow:0x8e714e,water:0x64a8ac,channel:0x83a697,path:0xd2bd89,void:0x665c48};
  const solids={crop:[0x748e48,.24,.15,.24],orchard:[0x73543e,.1,.32,.1],fence:[0xa58459,.46,.43,.09],stake:[0xbc6750,.08,.55,.08],bridge:[0xbc9b72,.46,.12,.40],mould:[0x9c5f41,.40,.23,.30],cast:[0xcd9a6a,.31,.13,.26]};
  const untouched=IslandActs.garden();
  let lastGarden=null,lastRevision=-1;
  const prints=new T.InstancedMesh(geo.ball,mat(0x916d47),160);prints.count=0;scene.add(prints);
  const ring=new T.Mesh(new T.RingGeometry(.36,.43,32),new T.MeshBasicMaterial({color:0xffcb6f,side:T.DoubleSide}));ring.rotation.x=-Math.PI/2;scene.add(ring);
  const birds=Array.from({length:4},()=>{const g=group(scene);for(const side of [-1,1])box(0xf6ead1,side*.12,0,0,.28,.035,.08,g,0,0,side*.25);return g});
  let yaw=.42,pitch=.61,zoom=1,drag=null,pressed=null,follow=null,prevTrace='',w=0,h=0;
  const eye=new T.PerspectiveCamera(55,1,.07,180);
  let mode='orbit',activeCamera=camera,focusPoint=null,worker='ivo';
  function setMode(value){mode=value;follow=null;zoom=1;document.getElementById('overview').hidden=true}
  const target=new T.Vector3(0,.45,0),wish=target.clone(),ray=new T.Raycaster();
  Object.entries(figures).forEach(([id,f])=>{f.root.userData.islander=id});
  function overview(){setMode('orbit');follow=null;zoom=1;document.getElementById('overview').hidden=true}
  const desk=!!canvas.closest('.island-stage');
  // Project the same plot addresses the scores and receipts use.
  const axes=group(scene);
  axes.visible=false;
  function axisLabel(text,x,z){
    const label=document.createElement('canvas');label.width=label.height=96;
    const ctx=label.getContext('2d');
    ctx.fillStyle='#173f36';ctx.beginPath();ctx.arc(48,48,45,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#fff4d8';ctx.font='bold 63px monospace';ctx.textAlign='center';
    ctx.fillText(text,48,69);
    const sprite=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(label),depthTest:false,depthWrite:false}));
    sprite.position.set(x,.14,z);sprite.scale.setScalar(.32);sprite.renderOrder=7;
    axes.add(sprite);
  }
  if(desk){
    for(let k=0;k<8;k++)axisLabel('ABCDEFGH'[k],IslandActs.xy(k)[0],.73);
    for(let k=0;k<5;k++)axisLabel(String(k+1),-5.29,IslandActs.xy(k*8)[1]);
  }
  const actors=Object.values(figures).map(f=>f.root);
  const cottage=[roof,front,shutter,door];
  const plane=new T.Plane(new T.Vector3(0,1,0),-.06);
  const cursorMat=new T.MeshBasicMaterial({color:0xffee87,side:T.DoubleSide,depthTest:false,depthWrite:false,transparent:true});
  const cursor=new T.Mesh(new T.RingGeometry(.41,.47,36),cursorMat);
  cursor.rotation.x=-Math.PI/2;cursor.renderOrder=6;cursor.visible=false;scene.add(cursor);
  const preview=new T.InstancedMesh(new T.PlaneGeometry(.45,.45),new T.MeshBasicMaterial({
    color:0xffed89,side:T.DoubleSide,transparent:true,opacity:.56,depthWrite:false,depthTest:false
  }),40);
  preview.count=0;preview.renderOrder=5;preview.frustumCulled=false;scene.add(preview);
  let marked=null,onTap=null;
  function highlight(hit,cells=[]) {
    marked=hit;
    cursor.visible=!!hit;
    preview.count=cells.length;
    cells.forEach((k,i)=>{
      const [x,z]=IslandActs.xy(k);
      matrix.position.set(x,.081,z);matrix.rotation.set(-Math.PI/2,0,0);matrix.scale.setScalar(1);
      matrix.updateMatrix();preview.setMatrixAt(i,matrix.matrix);
    });
    if(cells.length)preview.instanceMatrix.needsUpdate=true;
    if(!hit)return;
    const p=hit.actor?figures[hit.actor].root.position:null;
    const [x,z]=p?[p.x,p.z]:hit.place==='parcel'?[cargo.position.x,cargo.position.z]:hit.place?P[hit.place==='cottage'?'sill':hit.place]:IslandActs.xy(hit.bed);
    cursor.scale.setScalar(hit.bed!=null?.61:hit.actor?1.08:1.48);
    cursor.position.set(x,.12,z);
  }
  function pick(x,y,preferBed=false){
    const r=canvas.getBoundingClientRect();
    if(!r.width||!r.height)return null;
    ray.setFromCamera(new T.Vector2(2*(x-r.left)/r.width-1,1-2*(y-r.top)/r.height),activeCamera);
    const point=ray.ray.intersectPlane(plane,new T.Vector3());
    let bed=null;
    if(point){
      const [ox,oz]=IslandActs.xy(0),col=Math.round((point.x-ox)/.52),row=Math.round((point.z-oz)/.52);
      if(col>=0&&col<8&&row>=0&&row<5)bed={bed:row*8+col};
    }
    if(bed&&(preferBed||mode==='beds'))return bed;
    if(!preferBed&&ray.intersectObject(cargo,true).length)return {place:'parcel'};
    let o=ray.intersectObjects(actors,true)[0]?.object;
    while(o&&!o.userData.islander)o=o.parent;
    if(o)return {actor:o.userData.islander};
    if(bed)return bed;
    // A little tolerance for tapping small residents on a phone.
    let closest=Infinity,actor;
    for(const [id,f] of Object.entries(figures)){
      const v=f.root.position.clone();v.y+=f.arms?.63:.31;v.project(activeCamera);
      const d=Math.hypot((v.x+1)*r.width/2+r.left-x,(1-v.y)*r.height/2+r.top-y);
      if(Math.abs(v.z)<1&&d<closest&&d<(r.width<700?14:9)){closest=d;actor=id}
    }
    if(actor)return {actor};
    if(ray.intersectObjects(cottage.filter(o=>o.visible),true).length)return {place:'cottage'};
    if(ray.intersectObject(bell,true).length)return {place:'bell'};
    if(ray.intersectObject(sign,true).length)return {place:'fork'};
    if(!point)return null;
    const {x:a,z:b}=point;
    if(a>-4&&a<.3&&b>-4&&b<.74)return {place:'cottage'};
    if(Math.abs(a-2.7)<.85&&b>4.55&&b<7)return {place:'dock'};
    if(a>4.05&&a<6.5&&b>0&&b<2.75)return {place:'pen'};
    if(a< -5&&a> -7.5&&b>-.1&&b<4.2)return {place:'orchard'};
    if(Math.abs(a-4.3)<.65&&b< -2.2&&b> -4.8)return {place:'hill'};
    const options=['bell','gate','hill','fork','yard','meadow','porch'];
    const nearest=options.sort((u,v)=>distance2([a,b],P[u])-distance2([a,b],P[v]))[0];
    if(distance2([a,b],P[nearest])<1.14)return {place:nearest==='porch'?'cottage':nearest};
    return null;
  }
  function track(id){
    document.querySelector('[data-mode=orbit]').click();follow=id;zoom=1.9;
    const button=document.getElementById('overview');button.textContent=IslandWorld.names[id]+' · Overview';button.hidden=false;
  }
  canvas.addEventListener(desk?'click':'pointerup',e=>{
    if(!pressed||Math.hypot(e.clientX-pressed[0],e.clientY-pressed[1])>7)return;
    const hit=pick(e.clientX,e.clientY);
    if(onTap)onTap(e,hit);
    else if(hit?.actor)track(hit.actor);
  });
  canvas.addEventListener('pointerdown',e=>{drag=[e.clientX,e.clientY];pressed=drag.slice();canvas.setPointerCapture(e.pointerId)});
  canvas.addEventListener('pointermove',e=>{if(!drag)return;yaw-=(e.clientX-drag[0])*.008;pitch=Math.min(1.18,Math.max(.29,pitch+(e.clientY-drag[1])*.006));drag=[e.clientX,e.clientY]});
  for(const ev of ['pointerup','pointercancel'])canvas.addEventListener(ev,()=>drag=null);
  function changeZoom(delta){zoom=Math.max(.75,Math.min(desk?3.4:2.1,zoom+delta))}
  canvas.addEventListener('wheel',e=>{e.preventDefault();changeZoom(-Math.sign(e.deltaY)*.12)},{passive:false});
  return {changeZoom,overview,setMode,pick,highlight,track,onTap(fn){onTap=fn},setFocus(p,id){focusPoint=p;worker=id},
    projectFocus(){if(!focusPoint)return null;const v=new T.Vector3(focusPoint[0],.25,focusPoint[1]).project(activeCamera);
      return v.z<1&&v.z>-1?[(v.x+1)*w/2,(1-v.y)*h/2]:null},
    draw(s,t,clip=null,reference=s){
    if(canvas.clientWidth!==w||canvas.clientHeight!==h){w=canvas.clientWidth;h=canvas.clientHeight;renderer.setSize(w,h,false)}
    const aspect=w/Math.max(1,h);
    const half=(mode==='beds'?Math.max(2.85,2.95/aspect):desk?
      Math.max(mode==='chart'?9.2:6.9,8.95/aspect):Math.max(5.6,9.15/aspect))/zoom;
    const shift=desk&&h>560?half*(w<760?.043:.105):0;
    camera.left=-half*aspect;camera.right=half*aspect;camera.top=half-shift;camera.bottom=-half-shift;camera.updateProjectionMatrix();
    if(follow){const [x,z]=reference.actors[follow].p;wish.set(x,.65,z)}else wish.set(0,.45,0);
    if(!clip||clip[0]===0)target.lerp(wish,.12);
    camera.position.set(28*Math.sin(yaw)*Math.cos(pitch),28*Math.sin(pitch),28*Math.cos(yaw)*Math.cos(pitch)).add(target);camera.lookAt(target);
    activeCamera=camera;
    if(mode==='beds'){
      camera.up.set(0,0,-1);camera.position.set(-2.98,27,6.5);camera.lookAt(-2.98,0,2.26);
    }else if(mode==='chart'){camera.up.set(0,0,-1);camera.position.set(0,28,.001);camera.lookAt(0,0,0)}
    else {camera.up.set(0,1,0);camera.lookAt(target)}
    if(mode==='field'&&focusPoint){
      const person=reference.actors[worker].p;
      const x=(person[0]+focusPoint[0])*.5,z=(person[1]+focusPoint[1])*.5;
      const distance=Math.max(3.4,Math.hypot(person[0]-focusPoint[0],person[1]-focusPoint[1])*.65+2.5)/zoom;
      eye.aspect=aspect;eye.updateProjectionMatrix();eye.position.set(x+Math.sin(yaw)*distance,1.5+pitch*distance*.45,z+Math.cos(yaw)*distance);
      eye.lookAt(x,.53,z);activeCamera=eye;
    }
    axes.visible=mode==='beds';
    const garden=s.garden||untouched;
    if(garden!==lastGarden||garden?.revision!==lastRevision){
      lastGarden=garden;lastRevision=garden?.revision;
      beds.forEach(({root,earth,material,sprout,print},i)=>{
        root.visible=!!garden;if(!garden)return;
        const ink=garden.inscriptions?.[i];print.userData.mark=ink;
        if(ink&&marks.has(ink))print.material=printedInk(ink);
        const v=garden.tiles[i],solid=solids[v];earth.material=mat(stains[v]||0xa58a60);material.visible=!!solid;
        if(solid){material.material=mat(solid[0]);material.scale.set(solid[1],solid[2],solid[3]);material.position.y=solid[2]/2}
        sprout.visible=v==='orchard'||v==='crop';sprout.position.y=v==='orchard'?.5:.2;
        const k=v==='orchard'?1.4:Math.max(.2,garden.remaining[i]);sprout.scale.set(.14*k,.16*k,.15*k);
      });
    }
    for(const {print} of beds)print.visible=mode==="chart"&&!!print.userData.mark;
    const indoors=Object.values(s.actors).some(a=>a.p[0]>-3.85&&a.p[0]<-.15&&a.p[1]<-.3&&a.p[1]>-3.95);
    roof.visible=front.visible=!(indoors||s.shutter);shutter.rotation.y=s.shutter?1.45:0;door.rotation.y=s.door?-1.55:0;
    for(const [i,[id,a]] of Object.entries(s.actors).entries()){
      const fig=figures[id],walk=a.walking?Math.sin(t*10+i):0;fig.root.position.set(a.p[0],.04,a.p[1]);fig.root.rotation.y=a.heading;
      fig.body.position.y=a.walking?Math.abs(walk)*.047:Math.sin(t*2+i)*.012;
      fig.legs.forEach((leg,j)=>leg.rotation.x=walk*(j===0||j===3?1:-1)*.52);
      if(fig.arms){fig.arms.forEach((arm,j)=>arm.rotation.x=-walk*(j?-1:1)*.45);fig.arms[1].rotation.z=s.signal?.mode==='hand'&&id==='nell'?-2.3:0}
      if(fig.tail){fig.tail.rotation.y=Math.sin(t*7+i)*.41;fig.head.rotation.x=a.walking?0:(id==='dot'||id==='fern'?(.35+.35*Math.sin(t*.9+i)):Math.sin(t*1.5+i)*.07)}
    }
    figures.pip.collar.material=mat(s.swapped?0x5398b0:0xf4894c);figures.moss.collar.material=mat(s.swapped?0xf4894c:0x5398b0);
    const onTrestle=garden?.parcelCell!=null&&!s.carrier;const cp=s.carrier?s.actors[s.carrier].p:onTrestle?IslandActs.xy(garden.parcelCell):P[s.cargo];cargo.position.set(cp[0]+(s.carrier?.31:0),s.carrier?.67:onTrestle&&garden.support?.25:.05,cp[1]);
    if(s.flour==='nell')flour.position.set(s.actors.nell.p[0]+.28,.89,s.actors.nell.p[1]);else if(s.flour==='porch')flour.position.set(-2.8,.34,.74);else flour.position.set(-2.95,1.04,-2.3);
    sign.rotation.y=s.sign==='orchard'?Math.PI:.65;bell.rotation.z=s.signal?.mode==='bell'?Math.sin(t*12)*.39:0;
    ring.visible=!!s.address;if(s.address){const p=s.actors[s.address].p;ring.position.set(p[0],.085,p[1])}
    const signature=s.trail.length+'/'+s.trail.at(-1);if(signature!==prevTrace){prevTrace=signature;prints.count=Math.min(160,s.trail.length);s.trail.slice(0,160).forEach(([x,z],i)=>{matrix.position.set(x+(.5-i%2)*.14,.048,z);matrix.scale.set(.07,.02,.13);matrix.rotation.set(0,.6,0);matrix.updateMatrix();prints.setMatrixAt(i,matrix.matrix)});prints.instanceMatrix.needsUpdate=true;prints.computeBoundingSphere()}
    tide.uniforms.time.value=t;birds.forEach((g,i)=>{const a=t*.17+i*.51;g.position.set(-4+Math.sin(a)*2.6,3.7+i*.25,-4+Math.cos(a)*2.5);g.rotation.y=a;g.rotation.z=Math.sin(t*3+i)*.19});
    if(marked?.actor||marked?.place==='parcel'){
      const p=marked.actor?figures[marked.actor].root.position:cargo.position;cursor.position.set(p.x,.12,p.z);
    }
    renderer.setScissorTest(!!clip);
    if(clip)renderer.setScissor(clip[0]*w,0,(clip[1]-clip[0])*w,h);
    renderer.render(scene,activeCamera);
    renderer.setScissorTest(false);
  }};
}
