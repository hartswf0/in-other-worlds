/* GRAFT: native UI remains native; identity and ancestry do not change.
 * Geometry is a reversible CSS translation. The handles are physical grips, not event proxies.
 */
(()=>{
 const script=document.currentScript, src=script?.dataset.source, back=script?.dataset.return;
 const key='lm-graft-v1:'+src, saved=(()=>{try{return JSON.parse(sessionStorage.getItem(key)||'{}')}catch{return {}}})();
 const sty=document.createElement('style');sty.textContent=`
 .lm-graft-layer{position:fixed;inset:0;z-index:2147483000;pointer-events:none;font:12px system-ui;isolation:isolate}
 .lm-graft-grip{position:absolute;width:23px;height:23px;box-sizing:border-box;border:1px solid #ffe9a4;border-radius:5px;background:radial-gradient(circle at 44% 37%,#ffecad 0 22%,#c89432 25% 40%,#e2b95c 44% 66%,#9e6e26 70%);box-shadow:0 3px 0 #805622,0 5px 8px #0005;cursor:grab;pointer-events:auto;touch-action:none;opacity:.8;padding:0}
 .lm-graft-grip[hidden]{display:none!important}.lm-graft-grip:active{cursor:grabbing;opacity:1}.lm-graft-plate{position:absolute;bottom:8px;right:8px;display:flex;gap:5px;align-items:center;padding:5px;border:1px solid #a39269;background:#163b3c;color:#fff5db;border-radius:5px;box-shadow:0 4px 0 #0b2529;pointer-events:auto}
 .lm-graft-plate a,.lm-graft-plate button{background:#f1d58a;color:#142f30;text-decoration:none;border:0;border-radius:3px;font:600 11px system-ui;padding:8px;cursor:pointer}
 .lm-graft-plate span{font:11px system-ui;max-width:140px;line-height:1.2}
 @media(max-width:480px){.lm-graft-grip{width:20px;height:20px}.lm-graft-plate span{max-width:90px}}
 `;document.head.append(sty);
 const layer=document.createElement('div');layer.className='lm-graft-layer';
 const plate=document.createElement('div');plate.className='lm-graft-plate';plate.innerHTML='<span>Use the site. Drag a gold stud to move its control.</span><button type="button">Reseat</button><a>Stones</a>';plate.querySelector('a').href=back;
 layer.append(plate);document.body.append(layer);
 const records=new Map(), query='a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button]';
 const persist=()=>{try{sessionStorage.setItem(key,JSON.stringify(saved))}catch{}};
 function put(r){r.el.style.translate=r.x+'px '+r.y+'px';saved[r.id]=[r.x,r.y];}
 function scan(){
   for(const [el,r] of records){if(!el.isConnected){r.grip.remove();records.delete(el)}}
   const els=[...document.querySelectorAll(query)].filter(e=>!layer.contains(e));
   for(const [i,el] of els.entries()){
     if(records.has(el))continue;
     const id=el.id?'id:'+el.id:el.tagName+':'+i+':'+(el.getAttribute('href')||el.getAttribute('name')||el.textContent.trim().slice(0,35));
     const grip=document.createElement('button');grip.type='button';grip.className='lm-graft-grip';grip.title='Move this control; double tap to reseat';grip.setAttribute('aria-label','Move '+(el.getAttribute('aria-label')||el.textContent.trim().slice(0,36)||el.id||el.tagName));
     const old=saved[id]||[0,0],r={id,el,grip,x:old[0],y:old[1],original:el.style.translate};records.set(el,r);layer.append(grip);if(old[0]||old[1])put(r);
     grip.addEventListener('pointerdown',e=>{
       e.preventDefault();e.stopPropagation();grip.setPointerCapture(e.pointerId);
       r.drag={x:e.clientX,y:e.clientY,ox:r.x,oy:r.y};grip.style.zIndex='2';
     });
     grip.addEventListener('pointermove',e=>{if(!r.drag)return;r.x=Math.round((r.drag.ox+e.clientX-r.drag.x)/4)*4;r.y=Math.round((r.drag.oy+e.clientY-r.drag.y)/4)*4;put(r);});
     function end(){if(r.drag){r.drag=null;grip.style.zIndex='';persist()}}
     grip.addEventListener('pointerup',end);grip.addEventListener('pointercancel',end);
     grip.addEventListener('dblclick',()=>{r.x=r.y=0;el.style.translate=r.original;delete saved[id];persist()});
     grip.addEventListener('keydown',e=>{if(!e.key.startsWith('Arrow'))return;e.preventDefault();r.x+=e.key==='ArrowLeft'?-8:e.key==='ArrowRight'?8:0;r.y+=e.key==='ArrowUp'?-8:e.key==='ArrowDown'?8:0;put(r);persist()});
   }
 }
 plate.querySelector('button').onclick=()=>{for(const r of records.values()){r.x=r.y=0;r.el.style.translate=r.original;delete saved[r.id]}persist()};
 let dirty=true;new MutationObserver(()=>dirty=true).observe(document.body,{childList:true,subtree:true});
 function frame(){
   if(dirty){dirty=false;scan()}
   for(const r of records.values()){
     let b=r.el.getBoundingClientRect(), visible=b.width>0&&b.height>0&&b.bottom>0&&b.top<innerHeight&&b.right>0&&b.left<innerWidth;
     if(visible){const c=getComputedStyle(r.el);visible=c.visibility!=='hidden'&&c.display!=='none'}
     r.grip.hidden=!visible;
     if(visible){r.grip.style.left=Math.max(1,Math.min(innerWidth-24,b.left-8))+'px';r.grip.style.top=Math.max(1,b.top-19)+'px'}
   }
   requestAnimationFrame(frame);
 }
 scan();requestAnimationFrame(frame);
 window.LMGraft={records,source:src,reseat:()=>plate.querySelector('button').click()};
})();
