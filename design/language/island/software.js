// Software path for browsers without WebGL. Rasterize the actual scene, including
// instanced meshes, through the active Three camera. Picking stays in scene.js.
function islandSoftwareRenderer(canvas){
  const T=THREE,ctx=canvas.getContext('2d',{alpha:false});
  const layer=document.createElement('canvas'),surface=layer.getContext('2d');
  let width,height,pixels,depth,ratio,clip=false,left,right,previous=-Infinity;
  const vp=new T.Matrix4(),mvp=new T.Matrix4(),model=new T.Matrix4(),instance=new T.Matrix4();
  const vertex=new T.Vector3(),light=new T.Vector3(-9,17,9).normalize();
  const normal=new T.Matrix3(),color=new T.Color();
  let screen=new Float32Array(2048);
  const overlay=[],labels=[];
  const waves=document.createElement('canvas');waves.width=512;waves.height=400;
  const sea=waves.getContext('2d');
  for(let i=0;i<480;i++){
    const x=20+Math.sin(i*871.9)**2*472,y=(i*37.39)%400;
    sea.fillStyle=i%5?'#d6fff70c':'#00172211';
    sea.beginPath();sea.ellipse(x,y,3+13*Math.sin(i*79)**2,1.5,.05,0,Math.PI*2);sea.fill();
  }
  const texture=ctx.createPattern(waves,'repeat');
  function setSize(w,h){
    ratio=Math.min(devicePixelRatio||1,1.6,Math.sqrt(1450000/Math.max(1,w*h)));
    width=canvas.width=layer.width=Math.max(1,Math.round(w*ratio));
    height=canvas.height=layer.height=Math.max(1,Math.round(h*ratio));
    pixels=surface.createImageData(width,height);
    depth=new Float32Array(width*height);
    previous=-Infinity;
  }
  function triangle(i,j,k,hex,brightness,opacity,over){
    const ax=screen[i],ay=screen[i+1],az=screen[i+2];
    const bx=screen[j],by=screen[j+1],bz=screen[j+2];
    const cx=screen[k],cy=screen[k+1],cz=screen[k+2];
    if(az< -1||bz< -1||cz< -1||az>1||bz>1||cz>1)return;
    const ux=bx-ax,uy=by-ay,vx=cx-ax,vy=cy-ay,area=ux*vy-uy*vx;
    if(over?Math.abs(area)<.001:area>=-.001)return;
    const x0=Math.max(left,Math.ceil(Math.min(ax,bx,cx))),x1=Math.min(right-1,Math.floor(Math.max(ax,bx,cx)));
    const y0=Math.max(0,Math.ceil(Math.min(ay,by,cy))),y1=Math.min(height-1,Math.floor(Math.max(ay,by,cy)));
    if(x0>x1||y0>y1)return;
    const r=(hex>>16)*brightness,g=((hex>>8)&255)*brightness,b=(hex&255)*brightness;
    const a=vy/area,c=-uy/area,dz=bz-az,ez=cz-az,data=pixels.data;
    for(let y=y0;y<=y1;y++){
      let u=((x0-ax)*vy-(y-ay)*vx)/area,v=((y-ay)*ux-(x0-ax)*uy)/area;
      for(let x=x0,n=y*width+x;x<=x1;x++,n++,u+=a,v+=c){
        if(u<-.00001||v<-.00001||u+v>1.00001)continue;
        const z=az+u*dz+v*ez;
        if(!over&&z>depth[n])continue;
        const p=n*4;
        if(!over)depth[n]=z;
        data[p]=r*opacity+data[p]*(1-opacity);
        data[p+1]=g*opacity+data[p+1]*(1-opacity);
        data[p+2]=b*opacity+data[p+2]*(1-opacity);
        data[p+3]=255;
      }
    }
  }
  function mesh(obj,over=false){
    const geo=obj.geometry,mat=obj.material,pos=geo.attributes.position.array;
    const rgb=geo.attributes.color?.array,indices=geo.index?.array,base=mat.color?.getHex();
    if(screen.length<pos.length)screen=new Float32Array(pos.length);
    const count=obj.isInstancedMesh?obj.count:1;
    for(let t=0;t<count;t++){
      if(obj.isInstancedMesh){obj.getMatrixAt(t,instance);model.multiplyMatrices(obj.matrixWorld,instance)}
      else model.copy(obj.matrixWorld);
      mvp.multiplyMatrices(vp,model);
      normal.getNormalMatrix(model);
      for(let i=0;i<pos.length;i+=3){
        vertex.fromArray(pos,i).applyMatrix4(mvp);
        screen[i]=(1+vertex.x)*width/2;screen[i+1]=(1-vertex.y)*height/2;screen[i+2]=vertex.z;
      }
      const end=indices?indices.length:pos.length/3;
      for(let p=0;p<end;p+=3){
        const i=indices?3*indices[p]:3*p,j=indices?3*indices[p+1]:i+3,k=indices?3*indices[p+2]:i+6;
        const a=pos[j]-pos[i],b=pos[j+1]-pos[i+1],c=pos[j+2]-pos[i+2];
        const d=pos[k]-pos[i],e=pos[k+1]-pos[i+1],f=pos[k+2]-pos[i+2];
        const nx=b*f-c*e,ny=c*d-a*f,nz=a*e-b*d;
        vertex.set(nx,ny,nz).applyMatrix3(normal);
        const brightness=over?1:.73+.40*Math.max(0,vertex.dot(light)/(vertex.length()||1));
        const hex=rgb?color.fromArray(rgb,i).getHex():base;
        triangle(i,j,k,hex,brightness,mat.opacity,over);
      }
    }
  }
  function drawLabel(obj,camera){
    const center=vertex.setFromMatrixPosition(obj.matrixWorld).project(camera);
    if(Math.abs(center.z)>1)return;
    const size=(obj.isSprite?obj.scale.x:.38)*height*camera.projectionMatrix.elements[5]/2;
    ctx.drawImage(obj.material.map.image,(center.x+1)*width/2-size/2,(1-center.y)*height/2-size/2,size,size);
  }
  function render(scene,camera){
    // Picking can happen between frames, even when a repaint is skipped.
    camera.updateMatrixWorld();
    const now=performance.now();
    if(!clip&&now-previous<32)return;
    previous=now;
    if(!clip){left=0;right=width}
    scene.updateMatrixWorld();
    vp.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
    depth.fill(2);pixels.data.fill(0);overlay.length=labels.length=0;
    scene.traverseVisible(obj=>{
      if(!obj.isMesh&&!obj.isSprite)return;
      if(obj.material.isShaderMaterial)return;
      if(obj.material.map){labels.push(obj);return}
      if(!obj.material.depthTest){overlay.push(obj);return}
      mesh(obj);
    });
    for(const obj of overlay)mesh(obj,true);
    surface.putImageData(pixels,0,0);
    ctx.save();ctx.beginPath();ctx.rect(left,0,right-left,height);ctx.clip();
    const sea=ctx.createRadialGradient(width*.48,height*.45,0,width*.48,height*.45,Math.max(width,height)*.61);
    sea.addColorStop(0,'#6db5a2');sea.addColorStop(.61,'#286c71');sea.addColorStop(1,'#0b383e');
    ctx.fillStyle=sea;ctx.fillRect(0,0,width,height);
    ctx.save();ctx.translate(now*.009%512,Math.sin(now*.00085)*4);
    ctx.fillStyle=texture;ctx.fillRect(-512,-5,width+512,height+10);ctx.restore();
    ctx.drawImage(layer,0,0);
    for(const obj of labels)drawLabel(obj,camera);
    ctx.restore();
  }
  return {setSize,render,setPixelRatio(){},setScissorTest(on){clip=on},
    setScissor(x,y,w){left=Math.round(x*ratio);right=Math.round((x+w)*ratio)}};
}
