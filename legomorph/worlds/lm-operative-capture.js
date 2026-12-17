/* LM/6 operative capture — no framebuffer sampling, no iframe. */
(()=>{'use strict';
const F=window.LMForge={source:new URL(window.__LM_SOURCE||location.href),canvases:new Map(),threeFrames:new Map(),rawFrames:new Map(),issues:new Set(),revision:0,stats:{draws:0,pathVertices:0,webglDraws:0},nativeCanvases:new WeakSet()};
const ctxProto=window.CanvasRenderingContext2D?.prototype;
const origGet=HTMLCanvasElement.prototype.getContext, original=Object.create(null);
F.nativeCanvas=()=>{const c=document.createElement('canvas');F.nativeCanvases.add(c);return c};
const grad=new WeakMap(), pathObj=new WeakMap();
let seq=0;
function track(c){if(F.nativeCanvases.has(c.canvas))return null;let s=F.canvases.get(c.canvas);if(!s){s={id:'canvas'+(++seq),canvas:c.canvas,ops:[],path:[],w:c.canvas.width,h:c.canvas.height,serial:0};F.canvases.set(c.canvas,s)}if(s.w!==c.canvas.width||s.h!==c.canvas.height){s.w=c.canvas.width;s.h=c.canvas.height;s.ops=[];s.path=[]}return s}
function xy(c,x,y){const m=c.getTransform();return [m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]}
function style(c,fill){let v=fill?c.fillStyle:c.strokeStyle;return typeof v==='string'?v:grad.get(v)||'#929a96'}
function op(c,o){let s=track(c);if(!s)return; if(s.ops.length>12000)s.ops.splice(0,3000);s.ops.push(o);s.serial++;F.stats.draws++;F.revision++}
function segment(s,p,move=false){if(move||!s.path.length)s.path.push([]);s.path[s.path.length-1].push(p)}
function clonePath(s){return s.path.filter(p=>p.length).map(p=>p.map(v=>v.slice()))}
function wrap(n,fn){let orig=ctxProto?.[n];if(typeof orig!=='function')return;original[n]=orig;ctxProto[n]=function(...a){if(!F.nativeCanvases.has(this.canvas)){try{fn(this,a)}catch(e){F.issues.add(n+': '+e.message)}}return orig.apply(this,a)}}
if(ctxProto){
 for(const n of ['createLinearGradient','createRadialGradient','createConicGradient']){const o=ctxProto[n];if(o)ctxProto[n]=function(...a){let g=o.apply(this,a);grad.set(g,{gradient:n,args:a,stops:[]});return g}}
 const add=CanvasGradient.prototype.addColorStop;CanvasGradient.prototype.addColorStop=function(t,col){const g=grad.get(this);if(g)g.stops.push([t,col]);return add.call(this,t,col)};
 wrap('beginPath',c=>{track(c).path=[]});
 wrap('moveTo',(c,a)=>segment(track(c),xy(c,...a),true));wrap('lineTo',(c,a)=>segment(track(c),xy(c,...a)));
 wrap('closePath',c=>{const s=track(c),p=s.path.at(-1);if(p?.length)p.push(p[0].slice())});
 wrap('rect',(c,[x,y,w,h])=>{let s=track(c);[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]].forEach((p,i)=>segment(s,xy(c,...p),i===0))});
 function curve(c,a,cubic){let s=track(c),p=s.path.at(-1)?.at(-1)||xy(c,0,0),q=xy(c,a[0],a[1]),r=xy(c,a[2],a[3]),u=cubic?xy(c,a[4],a[5]):null;for(let j=1;j<=16;j++){let t=j/16,v=1-t;segment(s,cubic?[v*v*v*p[0]+3*v*v*t*q[0]+3*v*t*t*r[0]+t*t*t*u[0],v*v*v*p[1]+3*v*v*t*q[1]+3*v*t*t*r[1]+t*t*t*u[1]]:[v*v*p[0]+2*v*t*q[0]+t*t*r[0],v*v*p[1]+2*v*t*q[1]+t*t*r[1]])}}
 wrap('quadraticCurveTo',(c,a)=>curve(c,a,false));wrap('bezierCurveTo',(c,a)=>curve(c,a,true));
 function arc(c,x,y,rx,ry,rot,start,end,ccw){let s=track(c),d=end-start;if(!ccw&&d<0)d+=Math.PI*2;if(ccw&&d>0)d-=Math.PI*2;d=Math.max(-2*Math.PI,Math.min(2*Math.PI,d));let n=Math.max(5,Math.ceil(Math.abs(d)*7));for(let j=0;j<=n;j++){let t=start+d*j/n,px=Math.cos(t)*rx,py=Math.sin(t)*ry;segment(s,xy(c,x+px*Math.cos(rot)-py*Math.sin(rot),y+px*Math.sin(rot)+py*Math.cos(rot)),j===0&&!s.path.length)}}
 wrap('arc',(c,[x,y,r,a,b,k])=>arc(c,x,y,r,r,0,a,b,k));wrap('ellipse',(c,a)=>arc(c,...a));
 for(const n of ['fill','stroke'])wrap(n,(c,a)=>{if(a[0] instanceof Path2D){F.issues.add('Path2D object: external path not recorded');return}let s=track(c);let p=clonePath(s);F.stats.pathVertices+=p.reduce((n,p)=>n+p.length,0);op(c,{type:n,path:p,paint:style(c,n==='fill'),alpha:c.globalAlpha,width:c.lineWidth,dash:c.getLineDash()})});
 for(const n of ['fillRect','strokeRect','clearRect'])wrap(n,(c,[x,y,w,h])=>{let s=track(c),p=[xy(c,x,y),xy(c,x+w,y),xy(c,x+w,y+h),xy(c,x,y+h),xy(c,x,y)];let full=Math.min(...p.map(v=>v[0]))<=1&&Math.min(...p.map(v=>v[1]))<=1&&Math.max(...p.map(v=>v[0]))>=s.w-2&&Math.max(...p.map(v=>v[1]))>=s.h-2;if(full&&n!=='strokeRect')s.ops=[];if(n==='clearRect'){if(!full)op(c,{type:'clear',path:[p]});return}op(c,{type:n==='fillRect'?'rect':'stroke',path:[p],paint:style(c,n==='fillRect'),alpha:c.globalAlpha,width:c.lineWidth,full})});
 for(const n of ['fillText','strokeText'])wrap(n,(c,[str,x,y,w])=>{let p=xy(c,x,y);op(c,{type:'text',text:String(str),x:p[0],y:p[1],font:c.font,align:c.textAlign,paint:style(c,true),alpha:c.globalAlpha,w:Math.min(w||Infinity,c.measureText(String(str)).width),size:parseFloat(c.font.match(/[\d.]+px/)?.[0]||12)})});
 wrap('drawImage',(c,a)=>{const im=a[0];if(im instanceof HTMLCanvasElement||typeof OffscreenCanvas!=='undefined'&&im instanceof OffscreenCanvas){F.issues.add('drawImage(canvas) needs a command-subscene adapter');return}let x,y,w,h,src=null;if(a.length===3){[x,y]=a.slice(1);w=im.videoWidth||im.naturalWidth||im.width;h=im.videoHeight||im.naturalHeight||im.height}else if(a.length===5)[x,y,w,h]=a.slice(1);else if(a.length===9){src=a.slice(1,5);[x,y,w,h]=a.slice(5)}else return;op(c,{type:'image',image:im,src,path:[[xy(c,x,y),xy(c,x+w,y),xy(c,x+w,y+h),xy(c,x,y+h)]],alpha:c.globalAlpha})});
 for(const n of ['putImageData','createPattern','clip','arcTo','roundRect']){const o=ctxProto[n];if(o)ctxProto[n]=function(...a){if(!F.nativeCanvases.has(this.canvas))F.issues.add(n+' requires specialized adapter');return o.apply(this,a)}}
}
F.three=(scene,camera,meta={})=>{scene.updateMatrixWorld(true);camera.updateMatrixWorld(true);F.threeFrames.set(meta.key||'source-three',{scene,camera,meta,serial:++F.revision});return true};
F.virtualURL=F.source.href;
F.navigate=u=>{const v=new URL(u,F.source);if(v.origin===location.origin){location.href=new URL('forge.html?source='+encodeURIComponent(v.href),window.__LM_FORGE_BASE||location.href).href}else window.open(v.href,'_blank','noopener')};
F.loadSource=()=>{};
document.addEventListener('click',e=>{if(e.defaultPrevented||e.button!==0)return;const a=e.target.closest?.('a[href]');if(!a||a.hasAttribute('download'))return;const u=new URL(a.href);if(u.origin===F.source.origin&&u.pathname===F.source.pathname&&u.hash){e.preventDefault();document.querySelector(u.hash)?.scrollIntoView();return}if(u.protocol.startsWith('http')){e.preventDefault();F.navigate(u.href)}},false);
// Raw GL draw records: shadow bound buffers/attribute pointers before shaders run.
// No GPU pixels are consumed. Unknown vertex shaders are reported as pre-shader geometry.
for(const P of [window.WebGLRenderingContext?.prototype,window.WebGL2RenderingContext?.prototype])if(P){
 const state=new WeakMap();const get=g=>{let s=state.get(g);if(!s){s={bound:new Map(),buffers:new WeakMap(),attrs:new Map(),enabled:new Set(),program:null};state.set(g,s)}return s};
 function glwrap(n,f){const o=P[n];if(typeof o!=='function'||!Object.hasOwn(P,n))return;P[n]=function(...a){if(!F.nativeCanvases.has(this.canvas)){try{f(this,get(this),a)}catch(e){F.issues.add('GL '+n+': '+e.message)}}return o.apply(this,a)}}
 glwrap('bindBuffer',(g,s,[t,b])=>s.bound.set(t,b));
 glwrap('bufferData',(g,s,[t,v])=>{let b=s.bound.get(t);if(b&&ArrayBuffer.isView(v))s.buffers.set(b,{data:new Uint8Array(v.buffer.slice(v.byteOffset,v.byteOffset+v.byteLength))})});
 glwrap('bufferSubData',(g,s,[t,off,v])=>{let b=s.bound.get(t),r=b&&s.buffers.get(b);if(r&&ArrayBuffer.isView(v)&&off+v.byteLength<=r.data.length)r.data.set(new Uint8Array(v.buffer,v.byteOffset,v.byteLength),off)});
 glwrap('vertexAttribPointer',(g,s,[i,n,t,normalized,stride,off])=>s.attrs.set(i,{n,t,stride,off,b:s.bound.get(g.ARRAY_BUFFER)}));
 glwrap('enableVertexAttribArray',(g,s,[i])=>s.enabled.add(i));glwrap('disableVertexAttribArray',(g,s,[i])=>s.enabled.delete(i));glwrap('useProgram',(g,s,[p])=>s.program=p);
 glwrap('clear',(g,s,[mask])=>{if(mask&g.COLOR_BUFFER_BIT)F.rawFrames.set(g.canvas,{canvas:g.canvas,id:'gl'+(++seq),draws:[],serial:0})});
 function draw(g,s,a,index){if(F.threeFrames.size||!g.canvas.isConnected)return;let r=F.rawFrames.get(g.canvas);if(!r){r={canvas:g.canvas,id:'gl'+(++seq),draws:[],serial:0};F.rawFrames.set(g.canvas,r)}if(r.draws.length>40)return;let attr;for(const i of s.enabled){let x=s.attrs.get(i);if(x?.t===g.FLOAT&&x.n>=2){attr=x;break}}if(!attr)return;let b=s.buffers.get(attr.b);if(!b)return;let [mode,first,count]=a;if(index){count=a[1];first=0}const d=new DataView(b.data.buffer),stride=attr.stride||attr.n*4,positions=[],ib=index?s.buffers.get(s.bound.get(g.ELEMENT_ARRAY_BUFFER)):null,iv=ib?new DataView(ib.data.buffer):null,bytes=index&&a[2]===g.UNSIGNED_INT?4:index&&a[2]===g.UNSIGNED_BYTE?1:2;for(let j=0;j<Math.min(count,5000);j++){let idx=first+j;if(iv){let o=a[3]+j*bytes;if(o+bytes>iv.byteLength)break;idx=bytes===4?iv.getUint32(o,true):bytes===2?iv.getUint16(o,true):iv.getUint8(o)}let p=attr.off+idx*stride;if(p+attr.n*4>d.byteLength)break;positions.push([d.getFloat32(p,true),d.getFloat32(p+4,true),attr.n>=3?d.getFloat32(p+8,true):0])}if(positions.length){r.draws.push({mode,positions});r.serial++;F.stats.webglDraws++;F.issues.add('Raw GL: pre-shader attribute geometry; shader-specific transform required')}}
 glwrap('drawArrays',(g,s,a)=>draw(g,s,a,false));glwrap('drawElements',(g,s,a)=>draw(g,s,a,true));
}
})();
