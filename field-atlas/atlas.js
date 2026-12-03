'use strict';
(function(){
  'use strict';
  const byId=id=>document.getElementById(id);
  const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const pad=n=>String(n).padStart(2,'0');
  const cachedAssets=new Map();
  function asset(path){
    const data=(window.atlasMedia||{})[path];if(!data)return path;
    if(!cachedAssets.has(path)){
      const start=data.indexOf(','),mime=data.slice(5,data.indexOf(';')),binary=atob(data.slice(start+1));
      const bytes=Uint8Array.from(binary,c=>c.charCodeAt(0));
      cachedAssets.set(path,URL.createObjectURL(new Blob([bytes],{type:mime})));
    }
    return cachedAssets.get(path);
  }
  const site=path=>(window.atlasLinks||{})[path]||(window.atlasSite||'../')+path;
  const recordId=n=>'V'+String(n).padStart(3,'0');
  const slides=[
    {label:'The threshold',title:'A door opens.',body:['A line on a poster parts around a doorway. What happens when someone tries to walk through it?','In Other Worlds turns descriptions into rules, follows the consequences of acting on them, and uses what happens to revise the instruments that make the next world.'],turn:'Start with a sentence that leaves physical evidence.',refs:[15,61],view:'cover'},
    {label:'The consequence',title:'The roof leaks.',body:['“In other words, it rains. In other worlds, the roof leaks.” A second poster picks up the scene after the rain stops. The ground stays wet. Footprints persist. Someone can cross the road.','Those details give a builder three things to implement and a player three things to look for.'],turn:'A footprint gives the first family of marks its job.',refs:[25,4,6],links:[['Run the rain experiment','experiments/rain.html']],view:'rain'},
    {label:'The vocabulary',title:'Give the mark a verb.',body:['In Volume 02, The Impression names the depression left by a deed. Unearned Affordance names a pictured step that cannot bear weight. Each gloss gives the workshop a question it can put to a world.','Six sheets contain eight marks each, numbered 49–96. The ten-mark concept sheet and the forty-symbol toolbox each have their own sequence.'],turn:'Once a mark has a job, color can help us find it again.',refs:[18,22,19,1,23],view:'marks'},
    {label:'The operation palette',title:'Six colors for six kinds of work.',body:['Use the existing family colors on filters, annotations and run records. Pair each swatch with a name and a verb so the system also works in one ink.','A rendering that loses a crossing belongs under Carry Across even when every pixel of the rendering is orange.'],turn:'The picture itself can still wear the colors its subject needs.',refs:[18],view:'palette'},
    {label:'The visual identity',title:'One operation can wear many colors.',body:['Two green and ochre squares set an encounter beside an entrance. Elsewhere the workshop appears in spectral cyan, magenta and acid lime. A black doorway works with paper and a single ink.','Give an edition its own ink, texture and type. Keep the family tag, record number and action label consistent across editions.'],turn:'The doorway can travel from the cover into a film.',refs:[58,34,26],view:'identity'},
    {label:'The invitation',title:'Would you help her?',body:['The Kinoautomat card poses a question about someone locked out. Three separate photographs show a closed door and a figure at the threshold. The cards promise agency. The photographs leave the order of events open.','Cut the three states into two plausible sequences. To decide what really opens the door, give a player a rule to test.'],turn:'The very same opening can come from three different rules.',refs:[71,75,97,96,100],view:'choice'},
    {label:'The executable world',title:'Give the door a rule.',body:['Experiment 001 makes the timer, the latch and the presence sensor produce the same six-frame opening. Leave after entering and only the presence door closes again.','A video can show when the door opens. An intervention makes the mechanism observable. Save the input and the six states together.'],turn:'Now there is a history against which to read a second image.',refs:[54,97],links:[['Play the three doors','experiments/operative-equivalence.html']],view:'traces'},
    {label:'The moving evidence',title:'What survives the render?',body:['In one pair, an orange cylinder becomes a car. Track its turn against the corner. In another, an ink landscape acquires a span across a gap. The span looks crossable. The clip supplies no collision result.','The proposed comparison has three sources: A, the imagined clip; B, the executable run; C, the rendered interpretation. Compare A/B for implementation, B/C for what survived and C/A for how the image changed the intention.'],turn:'Send a specific discrepancy back to the place that can fix it.',refs:[91,88,80,82],view:'motion'},
    {label:'The handwritten return',title:'The difference becomes a prompt.',body:['On the pink sheet, a model watches the imagined video and the gameplay. The difference returns to the coding step. A second route sends the greybox through a video model to make the next clip.','The orange sheet assigns places to text, video, code and lineage. Together they suggest a record for each revision: input, observed difference, changed rule and parent run.'],turn:'A repair can change this room. A test can travel to the next one.',refs:[98,79,81],view:'return'},
    {label:'The workshop',title:'Change the next door.',body:['One return revises the world. If the visitor walks through a wall beside this door, repair the boundary and replay the run.','Another return revises the apparatus. Turn that discrepancy into a crossing test, run it on a second doorway and keep it if it exposes a new failure. In the SCION diagram, an encounter can propose a new instrument.'],turn:'Keep each record with the kind of evidence it supplies.',refs:[2,3,45,16],links:[['Read SCION 000','theory/SCION_000.html'],['Explore the 274 instruments','guide/index.html']],view:'workshop'},
    {label:'The collection',title:'Nine ways into the archive.',body:['A mark sheet names operations. A diagram relates them. A moving comparison lets someone inspect a change over time. Material class answers what the visitor is holding. The six families answer what they might do with it.','Each source has one stable V number. Select a class to open its labeled images, transcriptions and proposed uses.'],turn:'Choose one rule, one comparison and one instrument to carry forward.',refs:[],view:'classes'},
    {label:'The next build',title:'Build the next threshold.',body:['Start with the existing three-door toy. Give the timer, latch and presence runs separate addresses. Carry one trace into two visual treatments. Ask a reader to recover which action opened the door.','If that reader can distinguish the actions across two different rooms, the project has a candidate instrument for the next workshop. The neural rendering comparison is a proposed extension.'],turn:'What can the next doorway teach the instrument that made it?',refs:[19,16,98],links:[['Open the experiment','experiments/operative-equivalence.html'],['Read the original plate atlas','atlas/index.html']],view:'brief'}
  ];
  let catalogue, records, classes, families, slideIndex=0, currentId=null, priorHash='#sequence', scope=[], restoreFocus=null, lastPage='';
  function picture(n,caption,variant='',excerpt=false){
    const r=records[recordId(n)]; const url=excerpt?'media/excerpt-'+String(n).padStart(3,'0')+'.webp':r.image;
    return `<figure class="plate ${variant}"><a href="#${r.id}" aria-label="${esc(r.id+' · '+r.title)}"><span class="surface"><img src="${esc(asset(url))}" alt="${esc(r.reading)}" decoding="async"></span></a><figcaption class="imgcap"><b>${r.id}</b> · ${esc(caption)}</figcaption></figure>`;
  }
  function sprite(r){
    const index=Number(r.id.slice(1))-1, cell=index%20;
    return `background-image:url('${asset('media/contact-'+(1+Math.floor(index/20))+'.webp')}');background-position:${(cell%5)*25}% ${Math.floor(cell/5)*100/3}%`;
  }
  function spriteImage(r,style){
    const n=Number(r.id.slice(1))-1,cell=n%20;
    return '<span class="sprite '+style+'" aria-hidden="true"><img alt="" src="'+asset('media/contact-'+(1+Math.floor(n/20))+'.webp')+'" style="left:-'+cell%5*100+'%;top:-'+Math.floor(cell/5)*100+'%"></span>';
  }
  function palette(){
    return '<div class="palette">'+catalogue.families.map(f=>`<a href="#${f.sheet}" style="--swatch:${f.color}"><i></i><strong>${esc(f.name)}</strong><small>${esc(f.verb)}</small><code>${f.color.toUpperCase()}</code></a>`).join('')+'</div>';
  }
  function traces(){
    return `<div class="formal"><p class="type">Experiment 001 / six observed ticks</p><table class="traces"><thead><tr><th>Input</th><th>Timer</th><th>Latch</th><th>Presence</th></tr></thead><tbody><tr><th>Baseline</th><td>001111</td><td>001111</td><td>001111</td></tr><tr><th>No intervention</th><td>001111</td><td>000000</td><td>000000</td></tr><tr><th>Leave after entry</th><td>001111</td><td>001111</td><td>001000</td></tr></tbody></table><p class="legend">0 = closed　 1 = open　 ·　 left to right, ticks 0–5</p></div>`;
  }
  function returnMap(){
    return `<svg class="returnmap" viewBox="0 0 640 160" role="img" aria-label="Imagined clip A zero informs code. Play produces B zero. A comparison returns a specific difference to code. Rendering the run produces A one."><defs><marker id="arrowMap" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path fill="#d8edbc" d="M0 0L10 5L0 10Z"/></marker></defs><g fill="none" stroke="#d8edbc" stroke-width="2.2" marker-end="url(#arrowMap)"><path d="M139 52H178"/><path d="M286 52H326"/><path d="M441 52H490"/><path d="M385 74V128H232V77"/></g><g fill="none" stroke="#a0b19f"><rect x="12" y="27" width="127" height="49"/><rect x="181" y="27" width="105" height="49"/><rect x="329" y="27" width="112" height="49"/><rect x="493" y="27" width="133" height="49"/></g><g fill="#f4f3e9" text-anchor="middle" font-family="Arial,sans-serif" font-size="17"><text x="75" y="58">Imagine A₀</text><text x="233" y="58">Code</text><text x="385" y="58">Play B₀</text><text x="560" y="58">Render A₁</text></g><text x="310" y="116" fill="#d8edbc" font-size="15" text-anchor="middle" font-family="Arial,sans-serif">compare A₀ / B₀</text><text x="310" y="150" fill="#f4f3e9" font-size="13" text-anchor="middle" font-family="monospace">difference → code revision</text></svg>`;
  }
  function classList(){
    return '<div class="classlist">'+catalogue.classes.map(c=>{const r=catalogue.records.find(x=>x.material===c.id);return `<a href="#index/${c.id}">${spriteImage(r,"mini")}<strong>${esc(c.name)}</strong><small>${pad(c.count)}</small></a>`;}).join('')+'</div>';
  }
  function brief(items){
    return '<div class="brief">'+items.map(([heading,text],i)=>`<article><i>${pad(i+1)}</i><div><h3>${esc(heading)}</h3><p>${esc(text)}</p></div></article>`).join('')+'</div>';
  }
  function visual(view){
    switch(view){
      case 'cover':return picture(15,'A line opens around a door. Detail from the Steiner poster.','single band',true);
      case 'rain':return `<div class="stacked">${picture(25,'A leaking roof interrupts the sentence.','short',true)}${picture(4,'The wet road becomes a playable route.','wide',true)}</div>`;
      case 'marks':return picture(18,'Volume 02 · Six families. Eight marks per family.','single');
      case 'palette':return palette();
      case 'identity':return `<div class="stacked">${picture(58,'Two colors; overlap and passage.','wide',true)}<div class="paired">${picture(34,'The spectral brand guide.')}${picture(26,'The one-ink doorway.')}</div></div>`;
      case 'choice':return `<div class="stacked">${picture(71,'A decision addressed to the viewer.','wide',true)}<div class="triple">${picture(97,'Closed.')}${picture(96,'Crossing.')}${picture(100,'Turning.')}</div></div>`;
      case 'traces':return `<div class="stacked">${picture(54,'One description branches into depiction and rule.','line',true)}${traces()}</div>`;
      case 'motion':return `<div class="stacked">${picture(91,'Follow the cylinder and the car. Open the record to play.','wide')}${picture(88,'Look for the span between the slopes.','wide')}</div>`;
      case 'return':return `<div class="stacked">${picture(98,'Detail of the handwritten pink sheet, rotated for reading.','line',true)}<div>${returnMap()}<p class="captionline">Reading of V098 · the lower arrow returns a discrepancy to code.</p></div></div>`;
      case 'workshop':return '<div class="stacked">'+picture(45,'A proposed instrument returns to Manifest.','short',true)+brief([['World revision','Observed: the player crossed the wall beside the door. Change this room’s boundary, then repeat the same action.'],['Apparatus revision','Generalize the crossing check. Try it on a second door with different geometry. Record any failure it finds.'],['SCION proposal','V045 ends at S274 · Constitute. The resulting instrument returns to Manifest for another encounter.']])+'</div>';
      case 'classes':return classList();
      case 'brief':return '<div class="stacked">'+picture(15,'Return to the threshold with a test.','short',true)+brief([['Choose a mark','V019 · Carry Across. Mark 78 asks whether the pictured step can bear weight.'],['Keep a history','Experiment 001. Save the input, the door rule and its six-state trace.'],['Reuse the test','V016 · World / Worlding. Mark 94 asks which instrument this encounter has made possible.']])+'</div>';
    }
  }
  function makeSlide(s,i){
    const refs=s.refs.map(n=>`<a href="#${recordId(n)}">${recordId(n)}</a>`).join('');
    const links=(s.links||[]).map(([title,path])=>`<a href="${site(path)}">${esc(title)} ↗</a>`).join('');
    return `<article class="slide slide-${s.view}" aria-label="Slide ${i+1} of ${slides.length}"><div class="s-top"><span class="slide-kicker">In Other Worlds &nbsp;/&nbsp; ${esc(s.label)}</span><span class="folio"><b>${pad(i+1)}</b> / ${pad(slides.length)}</span></div><div class="slide-grid"><div class="slide-copy"><${i?'h2':'h1'}>${esc(s.title)}</${i?'h2':'h1'}>${s.body.map((p,j)=>`<p class="${j?'':'lede'}">${esc(p)}</p>`).join('')}<div class="links">${links}${refs}</div></div><div class="visual">${visual(s.view)}</div></div><div class="s-bottom"><p>${esc(s.turn)}</p><span class="folio">Visual field atlas</span></div></article>`;
  }
  function tile(r,print=false){
    const f=families[r.family];
    return `<a class="tile" href="#${r.id}">${print?spriteImage(r,"thumb"):'<span class="thumb" style="'+sprite(r)+'" aria-hidden="true"></span>'}<span class="record-id" style="--chip:${f.color}"><i></i>${r.id} · ${esc(f.name)}${r.motion?' · motion':''}</span><h3>${esc(r.title)}</h3></a>`;
  }
  function filterList(){
    const query=byId('query').value.trim().toLocaleLowerCase();
    return catalogue.records.filter(r=>(!byId('kind').value||r.material===byId('kind').value)&&(!byId('family').value||r.family===Number(byId('family').value))&&(!query||[r.id,r.title,r.transcription,r.reading,r.use,r.original,families[r.family].name].join(' ').toLocaleLowerCase().includes(query)));
  }
  function gallery(){
    const match=filterList();scope=[];
    let result='';
    for(const c of catalogue.classes){
      const items=match.filter(r=>r.material===c.id);if(!items.length)continue;
      scope.push(...items.map(r=>r.id));
      result+=`<section class="group"><div class="grouphead"><h2>${esc(c.name)}<span>${items.length}</span></h2><p>${esc(c.definition)} ${esc(c.use)}</p></div><div class="tiles">${items.map(r=>tile(r)).join('')}</div></section>`;
    }
    byId('results').innerHTML=result||'<p class="noresult">No matching images. Clear a filter or search another phrase.</p>';
    byId('resultCount').textContent=match.length+' of '+catalogue.records.length+' images';
  }
  function showSlide(i){
    slideIndex=i;byId('stage').innerHTML=makeSlide(slides[i],i);byId('slideSelect').value=String(i);byId('prev').disabled=i===0;
    byId('next').textContent=i===slides.length-1?'Image index →':'Next →';
  }
  function showSection(index){
    byId('index').hidden=!index;byId('sequence').hidden=index;
    byId('deckTab').toggleAttribute('aria-current',!index);byId('indexTab').toggleAttribute('aria-current',index);
    byId(index?'indexTab':'deckTab').setAttribute('aria-current','page');
  }
  function removeDialog(){
    const dialog=byId('recordDialog');if(dialog.open)dialog.close();byId('recordBody').innerHTML='';currentId=null;
  }
  function listForRecord(){return priorHash.startsWith('#index')&&scope.length?scope:catalogue.records.map(r=>r.id);}
  function showDetail(id){
    const first=!currentId;currentId=id;const r=records[id],f=families[r.family],c=classes[r.material],dialog=byId('recordDialog');
    if(first)restoreFocus=document.activeElement;
    const list=listForRecord(),pos=list.indexOf(id);
    byId('previousRecord').disabled=pos<=0;byId('nextRecord').disabled=pos===-1||pos===list.length-1;
    byId('detailCounter').textContent=id+' / '+c.name;
    const related=(r.related||[]).map(v=>`<a href="#${v}">${v}</a>`).join('');const plate=r.plate?`<a href="${site('atlas/index.html#p'+pad(r.plate))}">Earlier plate P${pad(r.plate)} ↗</a>`:'';
    const familyNote=r.id===f.sheet?'<h3>Use this family</h3><p>'+esc(f.question)+' '+esc(f.application)+'</p><p class="meta">'+f.color.toUpperCase()+' · <a href="'+site(f.path)+'">'+esc(f.experiment)+' ↗</a></p>':'';
    const brief=r.brief;
    const project=brief?'<h3>In the existing project</h3><p>'+esc(r.plateRelation)+'</p><p class="source-links">'+plate+'<a href="'+site('presentation/index.html#'+brief.slide)+'">'+esc(brief.title)+' ↗</a><a href="'+site('library/scion.html#'+brief.id)+'">'+esc(brief.id+' · '+brief.instrument)+' ↗</a>'+(brief.experiment?'<a href="'+site(brief.experiment)+'">Run the built experiment ↗</a>':'')+'</p>':'';
    const external=r.repository?'<a href="'+esc(r.repository)+'">Open the source repository ↗</a>':'';
    const originalLink=window.atlasOriginals&&window.atlasOriginals[id]?`<a href="${esc(window.atlasOriginals[id])}" download>Download original</a>`:'';
    byId('recordBody').innerHTML=`<div class="detailgrid"><figure class="detailmedia"><img id="detailImage" src="${asset(r.image)}" alt="${esc(r.reading)}"><figcaption>${r.motion?'<button id="playMotion" aria-pressed="false">Play comparison</button>':''}<a id="openImage" href="${asset(r.image)}" target="_blank" rel="noopener">Open reading copy ↗</a>${originalLink}</figcaption></figure><div class="detailtext"><p class="eyebrow">${r.id} &nbsp;/&nbsp; ${esc(c.name)}</p><h2 id="detailTitle">${esc(r.title)}</h2><p class="meta" style="--chip:${f.color}"><i class="family-dot"></i>${esc(f.name)} · ${esc(f.verb)}</p><h3>Visual reading</h3><p>${esc(r.reading)}</p><h3>Use in the workshop</h3><p>${esc(r.use)}</p>${familyNote}<h3>Transcription</h3><p class="transcript">${esc(r.transcription)}</p>${project}<p class="source-links">${related}${external}</p><details><summary>Original file and fingerprint</summary><pre>${esc(r.original)}\n${r.width} × ${r.height} · ${r.bytes.toLocaleString()} bytes${r.motion?' · '+r.frames+' frames':''}\nSHA-256 ${r.sha256}</pre></details></div></div>`;
    const studyLink=document.createElement('a');
    studyLink.href=site('design/language/plates/'+id+'.html');
    studyLink.textContent='Open the working diagram and wordless reading →';
    byId('recordBody').querySelector('figcaption').append(studyLink);
    if(r.motion)byId('playMotion').onclick=()=>{const b=byId('playMotion'),play=b.getAttribute('aria-pressed')!=='true';byId('detailImage').src=asset(play?r.motion:r.image);b.setAttribute('aria-pressed',String(play));b.textContent=play?'Stop comparison':'Play comparison';};
    if(!dialog.open)dialog.showModal();dialog.scrollTop=0;
  }
  function route(){
    const h=location.hash||'#sequence',m=h.match(/^#(V\d{3})$/);
    if(m&&records[m[1]]){if(!lastPage){showSection(false);showSlide(slideIndex);priorHash='#sequence';}showDetail(m[1]);return;}
    const wasOpen=Boolean(currentId);removeDialog();
    const parts=h.split('/'),index=parts[0]==='#index';
    showSection(index);
    if(index){
      if(parts[1]&&classes[parts[1]]&&(!wasOpen||lastPage!==h)){byId('kind').value=parts[1];byId('query').value='';byId('family').value='';}
      else if(lastPage!==h&&!wasOpen){byId('kind').value='';byId('family').value='';byId('query').value='';}
      gallery();
    }else{
      const n=parts[0]==='#slide'?Number(parts[1]):1;
      showSlide(Number.isInteger(n)&&n>=1&&n<=slides.length?n-1:0);
    }
    const same=lastPage===h;priorHash=h;lastPage=h;
    if(wasOpen&&same&&restoreFocus?.isConnected){restoreFocus.focus({preventScroll:true});}
    if(!wasOpen&&!same)window.scrollTo(0,0);
  }
  function jumpSlide(i){location.hash=i>=slides.length?'index':'slide/'+(Math.max(0,i)+1);}
  function goRecord(dir){const list=listForRecord(),i=list.indexOf(currentId);if(i>=0&&list[i+dir])location.hash=list[i+dir];}
  function closeDetail(){location.hash=priorHash.replace(/^#/,'');}
  function buildPrint(){
    const root=byId('printEdition');if(root.children.length)return;
    let pages=slides.map(makeSlide).join('');
    for(const c of catalogue.classes){
      const items=catalogue.records.filter(r=>r.material===c.id);
      for(let i=0;i<items.length;i+=8){
        pages+=`<section class="contactpage"><div class="s-top"><span class="slide-kicker">In Other Worlds / Visual field atlas</span><span class="folio">Image index · ${pad(1+i/8)} / ${pad(Math.ceil(items.length/8))}</span></div><header><p class="eyebrow">Image index / ${c.count} source files</p><h2>${esc(c.name)}</h2><p>${esc(c.definition)} ${esc(c.use)}</p></header><div class="contactgrid">${items.slice(i,i+8).map(r=>tile(r,true)).join('')}</div></section>`;
      }
    }
    root.innerHTML=pages;
    for(const card of root.querySelectorAll('.contactgrid .tile')){card.id='card-'+card.hash.slice(1);card.removeAttribute('href');}
    for(const a of root.querySelectorAll('a[href]')){
      if(/^#V\d{3}$/.test(a.hash))a.href='#card-'+a.hash.slice(1);
      else if(a.hash.startsWith('#index/')){const c=catalogue.records.find(r=>r.material===a.hash.split('/')[1]);if(c)a.href='#card-'+c.id;}
      else if(a.getAttribute('href').startsWith('../'))a.href='https://hartswf0.github.io/in-other-worlds/'+a.getAttribute('href').slice(3);
    }
  }
  async function init(){
    try{
      const embedded=byId('atlasData');
      if(embedded)catalogue=JSON.parse(embedded.textContent);
      else {const response=await fetch('catalogue.json');if(!response.ok)throw Error('Catalogue unavailable');catalogue=await response.json();}
      records=Object.fromEntries(catalogue.records.map(r=>[r.id,r]));classes=Object.fromEntries(catalogue.classes.map(r=>[r.id,r]));families=Object.fromEntries(catalogue.families.map(r=>[r.id,r]));
      if(window.atlasSite)document.querySelector('[data-site]').href=site('index.html');
      byId('methodText').textContent=catalogue.method;
      if(window.atlasTokens)byId('tokenLink').href=URL.createObjectURL(new Blob([window.atlasTokens],{type:'text/css'}));
      if(embedded){const data=URL.createObjectURL(new Blob([JSON.stringify(catalogue,null,2)],{type:'application/json'}));byId('jsonLink').href=data;}
      byId('kind').innerHTML='<option value="">All materials</option>'+catalogue.classes.map(c=>`<option value="${c.id}">${esc(c.name)} (${c.count})</option>`).join('');
      byId('family').innerHTML='<option value="">All families</option>'+catalogue.families.map(f=>`<option value="${f.id}">${esc(f.name)}</option>`).join('');
      byId('slideSelect').innerHTML=slides.map((s,i)=>`<option value="${i}">${pad(i+1)} · ${esc(s.label)}</option>`).join('');
      byId('prev').onclick=()=>jumpSlide(slideIndex-1);byId('next').onclick=()=>jumpSlide(slideIndex+1);byId('slideSelect').onchange=e=>jumpSlide(Number(e.target.value));
      byId('filters').addEventListener('input',gallery);byId('filters').addEventListener('submit',e=>e.preventDefault());byId('filters').addEventListener('reset',()=>setTimeout(gallery,0));
      byId('closeDetail').onclick=closeDetail;byId('previousRecord').onclick=()=>goRecord(-1);byId('nextRecord').onclick=()=>goRecord(1);
      byId('recordDialog').addEventListener('cancel',e=>{e.preventDefault();closeDetail();});
      document.addEventListener('keydown',e=>{if(e.altKey||e.metaKey||e.ctrlKey||e.target.matches('input,select,textarea'))return;if(!['ArrowLeft','ArrowRight'].includes(e.key))return;const dir=e.key==='ArrowRight'?1:-1;if(currentId){e.preventDefault();goRecord(dir);}else if(!byId('sequence').hidden){e.preventDefault();jumpSlide(slideIndex+dir);}});
      let touch=null;byId('stage').addEventListener('touchstart',e=>{touch=[e.changedTouches[0].clientX,e.changedTouches[0].clientY];},{passive:true});byId('stage').addEventListener('touchend',e=>{if(!touch)return;const dx=e.changedTouches[0].clientX-touch[0],dy=e.changedTouches[0].clientY-touch[1];if(Math.abs(dx)>65&&Math.abs(dx)>2*Math.abs(dy))jumpSlide(slideIndex+(dx<0?1:-1));touch=null;},{passive:true});
      window.addEventListener('hashchange',route);window.addEventListener('beforeprint',buildPrint);if(new URLSearchParams(location.search).has('print'))buildPrint();
      byId('notice').textContent='';route();document.documentElement.dataset.ready='true';
    }catch(error){byId('notice').textContent='The catalogue could not be opened. Open the self-contained atlas file, or serve this directory through a web server.';console.error(error);}
  }
  init();
})();

