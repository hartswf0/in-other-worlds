/* LegoMorph Language / LM1. A readable DOM-to-material intermediate representation.
   Runs in the origin of the page being compiled. It never copies scripts or credentials. */
(function(global){
 'use strict';
 const PALETTE=['#f4f4e8','#f2d9a4','#eab844','#e68630','#c94237','#843c4e','#c0a7d8','#665c9d','#2e609b','#3b91c2','#158c8b','#26665a','#8cbb58','#597b41','#a2a7a7','#525f69','#24343e','#18222b'];
 const clean=s=>String(s??'').replace(/\s+/g,' ').trim();
 const rgb=s=>{let a=String(s).match(/[\d.]+/g);return a&&a.length>=3?[+a[0],+a[1],+a[2],a.length>3?+a[3]:1]:null};
 const fromHex=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
 function material(color,fallback){
   return window.LMSurface?.rgb(color)||fallback;
 }
 function key(el){let a=[];while(el&&el.nodeType===1&&el.tagName!=='BODY'){let n=1,t=el;while(t.previousElementSibling){n++;t=t.previousElementSibling}a.push(el.tagName.toLowerCase()+':'+n);el=el.parentElement}return a.reverse().join('/')}
 function compile(doc){
   const win=doc.defaultView,root=doc.body;if(!root)return {version:'LM/2',title:doc.title,parts:[],containers:[]};
   const nodes=[],containers=[],rootW=Math.max(1,doc.documentElement.clientWidth),seen=new Set();
   function read(el){
     const r=el.getBoundingClientRect(),s=win.getComputedStyle(el),style={display:s.display,position:s.position,color:s.color,background:s.backgroundColor,border:s.borderColor,borderWidth:s.borderWidth,radius:s.borderRadius,font:s.fontFamily,fontSize:s.fontSize,weight:s.fontWeight,lineHeight:s.lineHeight,padding:s.padding,margin:s.margin,gap:s.gap,grid:s.gridTemplateColumns,flex:s.flexDirection,textAlign:s.textAlign,opacity:s.opacity,transform:s.transform,backgroundImage:s.backgroundImage,boxShadow:s.boxShadow,fontStyle:s.fontStyle,letterSpacing:s.letterSpacing,textDecoration:s.textDecoration,objectFit:s.objectFit,objectPosition:s.objectPosition,filter:s.filter,animationName:s.animationName,borderStyle:s.borderStyle};
     return {rect:{x:r.left+win.scrollX,y:r.top+win.scrollY,w:r.width,h:r.height},style,visible:s.display!=='none'&&s.visibility!=='hidden'&&s.opacity!=='0'&&r.width>1&&r.height>1};
   }
   function name(el){
     let lbl=el.getAttribute('aria-label')||el.getAttribute('title')||el.getAttribute('placeholder')||el.labels?.[0]?.innerText;
     if(el.getAttribute('aria-labelledby'))lbl=el.getAttribute('aria-labelledby').split(/\s+/).map(k=>doc.getElementById(k)?.innerText||'').join(' ');
     return clean(lbl||el.innerText||el.value||el.alt||el.textContent||el.tagName);
   }
   function emit(el,kind,info,txt,idSuffix='',extra={}){
     const tag=el.tagName.toLowerCase(),type=(el.getAttribute('type')||'').toLowerCase(),id=key(el)+idSuffix;
     let label=clean(txt);
     // A long article is a series of finite plates, never a single enormous mesh.
     if(kind==='text'&&label.length>340){
       let chunks=[],buf='';for(const word of label.split(' ')){if(word.length>340){if(buf){chunks.push(buf);buf=''}for(let i=0;i<word.length;i+=340)chunks.push(word.slice(i,i+340));continue}if(buf&&buf.length+word.length+1>340){chunks.push(buf);buf=word}else buf+=(buf?' ':'')+word}if(buf)chunks.push(buf);
       chunks.forEach((chunk,i)=>emit(el,kind,{...info,rect:{...info.rect,y:info.rect.y+i*Math.max(1,info.rect.h/chunks.length),h:Math.max(1,info.rect.h/chunks.length)}},chunk,idSuffix+':plate'+i,extra));return
     }
     if(!label&&!['media','graphic','field','toggle','dial'].includes(kind))return;
     // Passwords never enter the IR; form values are a transient presentation only.
     const value=kind==='field'?(type==='password'?'':String(el.value||'')):undefined;
     const part={id,tag,role:el.getAttribute('role')||kind,kind,text:label,type,rect:info.rect,style:info.style,
       parent:key(el.parentElement),href:el.tagName==='A'?el.getAttribute('href'):undefined,value,checked:kind==='toggle'?!!el.checked:undefined,disabled:!!el.disabled,...extra};
     const fallback={heading:'#24343e',text:'#f4f4e8',button:'#2e609b',link:'#158c8b',field:'#f2d9a4',toggle:'#eab844',dial:'#e68630',media:'#24343e',notice:'#c94237'}[kind]||'#f4f4e8';
     let color=material(info.style.background,window.LMSurface?.cssColor(el)||fallback);
     part.material=color;
     // DOM references are intentionally nonenumerable, so the blueprint is portable.
     Object.defineProperty(part,'element',{value:el,enumerable:false});
     nodes.push(part);
   }
   function walk(el){
     if(seen.has(el)||!el?.tagName)return;seen.add(el);
     let tag=el.tagName.toLowerCase(),role=el.getAttribute('role')||'',type=(el.getAttribute('type')||'').toLowerCase();
     if(['script','style','meta','link','template','noscript','head','source','track','option','path','g','defs','rect','circle','polygon','line','polyline','ellipse','use'].includes(tag)||el.hidden||type==='hidden')return;
     const info=read(el);if(!info.visible){if(tag==='input'&&type==='file'&&el.parentElement){let p=read(el.parentElement);if(p.visible)emit(el,'button',p,clean(el.parentElement.innerText)||'Choose file')}else if(info.style.display==='contents')for(let c of el.children)walk(c);return}
     const isControl=['button','input','textarea','select','summary','label'].includes(tag)||['button','checkbox','radio','switch','slider','tab','menuitem','textbox','combobox'].includes(role);
     const isLink=tag==='a'&&el.hasAttribute('href');
     if(tag==='svg'){emit(el,'graphic',info,clean(el.getAttribute('aria-label')||el.querySelector('title')?.textContent||''));return}
     if(isLink){emit(el,'link',info,name(el));return}
     if(isControl||el.isContentEditable||el.hasAttribute('onclick')){
       let kind=tag==='input'&&['checkbox','radio'].includes(type)||['checkbox','radio','switch'].includes(role)?'toggle':type==='range'||role==='slider'?'dial':tag==='textarea'||tag==='select'||el.isContentEditable||tag==='input'&&!['button','submit','reset','image','file'].includes(type)?'field':'button';
       let title=kind==='field'?(clean(el.getAttribute('aria-label')||el.getAttribute('placeholder')||el.labels?.[0]?.innerText||el.getAttribute('name')||el.getAttribute('title'))|| (tag==='select'?'Select':type==='password'?'Password':tag==='textarea'?'Text area':'Input')):name(el);
       if(tag==='label'&&el.control){title=clean(el.innerText)||name(el.control);if(el.control.type==='file')kind='button'}
       if(tag==='input'&&type==='file')title=title==='INPUT'?'Choose file':title;
       emit(el,kind,info,title,'',{options:tag==='select'?[...el.options].map(o=>({label:clean(o.text),value:o.value})):undefined});return
     }
     if(['img','video','canvas','iframe','audio','object','embed'].includes(tag)){
       emit(el,'media',info,clean(el.alt||el.getAttribute('aria-label')||el.title||''),'',{source:el.currentSrc||el.getAttribute('src')||undefined});return
     }
     if(/^h[1-6]$/.test(tag)||role==='heading'){emit(el,'heading',info,el.innerText||el.textContent);return}
     // A text block with inline markup is a single plate; nested controls are retained separately.
     if(['p','li','blockquote','pre','code','dt','dd','figcaption','caption','td','th','legend'].includes(tag)&&!el.querySelector('a[href],button,input,select,textarea,img,canvas,video,iframe,svg')){
       emit(el,'text',info,el.innerText||el.textContent);return
     }
     if(['main','article','section','nav','header','footer','form','fieldset','aside','table','div','ul','ol','figure'].includes(tag)){
       const a=rgb(info.style.background),decorated=a&&a[3]>.12||parseFloat(info.style.borderWidth)>0||info.style.backgroundImage!=='none'||info.style.boxShadow!=='none';
       if(decorated||['section','form','article','fieldset','nav','main'].includes(tag)){
         const container={id:key(el),tag,rect:info.rect,style:info.style,material:material(info.style.background,window.LMSurface?.cssColor(el)||'#a2a7a7'),backgroundOnly:true};
         Object.defineProperty(container,'element',{value:el,enumerable:false});containers.push(container);
       }
       if(decorated&&!el.children.length&&!clean(el.textContent)){emit(el,'graphic',info,'');return}

     }
     if(!el.children.length&&!clean(el.textContent)&&(info.style.backgroundImage!=='none'||info.style.boxShadow!=='none'||(rgb(info.style.background)?.[3]||0)>.12||['::before','::after'].some(p=>!['none','normal'].includes(win.getComputedStyle(el,p).content)))){emit(el,'graphic',info,'');return}
     for(const child of el.childNodes){
       if(child.nodeType===3){const txt=clean(child.textContent);if(txt){let range=doc.createRange();range.selectNodeContents(child);let r=range.getBoundingClientRect();if(r.width>0&&r.height>0)emit(el,'text',{...info,rect:{x:r.left+win.scrollX,y:r.top+win.scrollY,w:r.width,h:r.height}},txt,':text'+[...el.childNodes].indexOf(child))}}
       else if(child.nodeType===1)walk(child)
     }
   }
   walk(root);
   let rootPaint={id:'root',tag:'body',rect:read(root).rect,style:read(root).style,material:window.LMSurface?.cssColor(root)||'#ffffff',backgroundOnly:true};Object.defineProperty(rootPaint,'element',{value:root,enumerable:false});
   return {version:'LM/2',title:doc.title||doc.location?.pathname||'Document',url:doc.location?.href,viewport:rootW,parts:nodes,containers,rootPaint};
 }
 global.LegoMorphLanguage={compile,material,palette:PALETTE};
})(window);
