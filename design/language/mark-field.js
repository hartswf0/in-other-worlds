// Sample vector art into a signed planar field. One texel covers one source pixel.
const MarkField = (() => {
  const N=192, cache=new Map(), catalog=new Map(IOW_MARKS.map(m=>[m.id,m]));
  const context=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
  context.canvas.width=context.canvas.height=N;
  function paint(node) {
    const ctx=context, num=k=>Number(node.getAttribute(k)||0);
    ctx.save();
    const matrix=node.transform?.baseVal.consolidate()?.matrix;
    if(matrix)ctx.transform(matrix.a,matrix.b,matrix.c,matrix.d,matrix.e,matrix.f);
    let path=new Path2D();
    switch(node.localName) {
      case 'g': case 'svg': for(const child of node.children)paint(child);ctx.restore();return;
      case 'path':path=new Path2D(node.getAttribute('d'));break;
      case 'rect':path.rect(num('x'),num('y'),num('width'),num('height'));break;
      case 'circle':path.arc(num('cx'),num('cy'),num('r'),0,Math.PI*2);break;
      default:ctx.restore();return;
    }
    if(node.getAttribute('fill')!=='none')ctx.fill(path,node.getAttribute('fill-rule')==='evenodd'?'evenodd':'nonzero');
    if(node.hasAttribute('stroke')&&node.getAttribute('stroke')!=='none'){
      ctx.lineWidth=num('stroke-width')||1;
      const dash=node.getAttribute('stroke-dasharray');ctx.setLineDash(dash?dash.split(/[ ,]+/).map(Number):[]);
      ctx.stroke(path);
    }
    ctx.restore();
  }
  function distance(bits,inside) {
    const d=Float32Array.from(bits,value=>value===inside?0:N*2);
    for(const step of [1,-1]){
      for(let k=0;k<N*N;k++){
        const i=step===1?k:N*N-1-k,x=i%N,y=Math.floor(i/N),prevX=x-step,prevY=y-step;
        if(prevX>=0&&prevX<N)d[i]=Math.min(d[i],1+d[i-step]);
        if(prevY<0||prevY>=N)continue;
        const above=i-step*N;d[i]=Math.min(d[i],1+d[above]);
        if(prevX>=0&&prevX<N)d[i]=Math.min(d[i],1.4142+d[above-step]);
        if(x+step>=0&&x+step<N)d[i]=Math.min(d[i],1.4142+d[above+step]);
      }
    }
    return d;
  }
  const localFields=new WeakMap();
  const key=p=>[p.mark,p.operation,p.phase].join('/');
  function field(piece){
    const last=localFields.get(piece);
    if(last && last.mark===piece.mark && last.operation===piece.operation && last.phase===piece.phase)return last.bytes;
    const remember=bytes=>{localFields.set(piece,{mark:piece.mark,operation:piece.operation,phase:piece.phase,bytes});return bytes};
    const id=key(piece);if(cache.has(id))return remember(cache.get(id));
    const mark=catalog.get(piece.mark);
    const markup=piece.phase<0?IOW.markSvg(mark,true):IOW.markMotionSvg(mark,piece.operation,piece.phase);
    const root=new DOMParser().parseFromString(markup,'image/svg+xml').documentElement;
    context.clearRect(0,0,N,N);context.save();context.translate(2,2);context.scale((N-4)/192,(N-4)/192);paint(root);context.restore();
    const rgba=context.getImageData(0,0,N,N).data;
    const bits=Uint8Array.from({length:N*N},(_,i)=>rgba[4*i+3]>60?1:0);
    const a=distance(bits,1),b=distance(bits,0);
    const bytes=Uint8Array.from(bits,(v,i)=>Math.min(255,Math.max(0,Math.round(128+(v?0.5-b[i]:a[i]-0.5)))));
    if(cache.size>=64)cache.delete(cache.keys().next().value);
    cache.set(id,bytes);return remember(bytes);
  }
  function planar(bytes,x,y){
    const u=(x+1)*N/2-.5,v=(1-y)*N/2-.5;
    const cx=Math.max(0,Math.min(N-1,u)),cy=Math.max(0,Math.min(N-1,v));
    const i=Math.floor(cx),j=Math.floor(cy),fx=cx-i,fy=cy-j;
    const row=t=>bytes[t*N+i]*(1-fx)+bytes[t*N+Math.min(i+1,N-1)]*fx;
    return (row(j)*(1-fy)+row(Math.min(j+1,N-1))*fy-128+Math.hypot(u-cx,v-cy))*2/N;
  }
  let texture;const slots=[];
  function bind(gl,pieces){
    if(!texture){texture=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D_ARRAY,texture);gl.texStorage3D(gl.TEXTURE_2D_ARRAY,1,gl.R8,N,N,22);
      for(const param of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D_ARRAY,param,gl.LINEAR);
      for(const param of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D_ARRAY,param,gl.CLAMP_TO_EDGE);
    }
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D_ARRAY,texture);
    pieces.forEach((p,i)=>{if(p?.mark && slots[i]!==key(p)){
      gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,N,N,1,gl.RED,gl.UNSIGNED_BYTE,field(p));slots[i]=key(p);
    }});
  }
  return {catalog,field,planar,bind,key};
})();
