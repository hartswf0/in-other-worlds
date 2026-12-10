(function () {
  'use strict';
  const D=globalThis.IOW_DATA,E=globalThis.IOW;
  if(!D||!E)return;
  const st=D.studies, ops=D.ops, grades=D.grades, marks=globalThis.IOW_MARKS||[],base=document.body.dataset.base||'';
  const byId=new Map(marks.map(m=>[m.id,m])), h=E.esc;
  const $=(sel,el=document)=>el.querySelector(sel), $$=(sel,el=document)=>Array.from(el.querySelectorAll(sel));
  const choices=D.worlds.map(w=>'<option value="'+w+'">'+w[0].toUpperCase()+w.slice(1)+'</option>').join('');
  const stamp=(name,html,mime)=>{
    const url=URL.createObjectURL(new Blob([html],{type:mime})),a=document.createElement('a');
    a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  };
  const dump=(name,obj)=>stamp(name,JSON.stringify(obj,null,2),'application/json');
  function themeColors(el){const s=getComputedStyle(el);return {ink:s.getPropertyValue('--ink').trim()||'#151a17',ground:s.getPropertyValue('--ground').trim()||'#f5f2ea',signal:s.getPropertyValue('--signal').trim()||'#2540ba'};}
  function machine(el){
    const rec=st[el.dataset.study];if(!rec)return;
    const r=E.recipe(rec),op=ops[r.operator],live=$('.live',el),select=$('.theme',el);
    let p=0,timer=null;
    function stop(){clearInterval(timer);timer=null;$('[data-cmd="play"]',el).textContent='Play';}
    function update(){
      const state=E.run(r,p);
      live.innerHTML=E.diagram(r,p);live.removeAttribute('hidden');$('.fallback',el).hidden=true;
      $('.stepindex',el).textContent=(p+1)+' / 4';$('.stage',el).textContent=E.stages(r,op.stages)[p];
      $('.readout',el).textContent=E.summary[r.operator](state,p,r);
      $('[data-cmd="back"]',el).disabled=p===0;$('[data-cmd="next"]',el).disabled=p===3;
      if(select){select.value=el.dataset.world;$('.application',el).textContent=op.worlds[D.worlds.indexOf(select.value)];}
    }
    el.addEventListener('click',ev=>{
      const cmd=ev.target.closest('[data-cmd]')?.dataset.cmd;
      if(!cmd)return;
      if(cmd==='animation'||cmd==='still'){stamp(r.source+'-'+(cmd==='still'?'state-'+p:'motion')+'.svg',E.portable(E.svg(r,p,null,cmd==='animation',themeColors(el)),themeColors(el)),'image/svg+xml');return;}
      if(cmd==='play'){
        if(timer){stop();return;}
        if(p===3)p=0;update();$('[data-cmd="play"]',el).textContent='Pause';
        timer=setInterval(()=>{p++;update();if(p===3)stop();},800);
      }else{stop();p=Math.max(0,Math.min(3,p+(cmd==='next'?1:-1)));update();}
    });
    if(select)select.addEventListener('change',()=>{el.dataset.world=select.value;update();});
    if(r.operator==='index'&&!el.classList.contains('compact')){
      const controls=$('.controls',el);
      ['Select row','Select point'].forEach((label,i)=>{const b=document.createElement('button');b.textContent=label;b.type='button';b.addEventListener('click',()=>{stop();p=i===0?1:2;update();});controls.append(b);});
    }
    document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});update();
  }
  $$('.machine[data-study]').forEach(machine);
  $$('[data-mark]').forEach(el=>{const m=byId.get(el.dataset.mark);if(m)el.innerHTML=E.markSvg(m);});
  $$('.source-motion').forEach(b=>b.onclick=()=>{const img=$('img',b.closest('figure')),active=b.dataset.active==='1';img.src=active?b.dataset.still:b.dataset.motion;b.dataset.active=active?'0':'1';b.textContent=active?'Play original motion pair':'Pause original motion pair';});
  function mlink(m){return '<a href="#'+m.id+'">'+h(m.name)+'</a>';}
  const roleUse=(m,c)=>m.role==='Reference'?'Reference specimen. Keep the source and address visible.':m.role==='Edition detail'?'Edition or identity detail. Use for a cover, chapter or surface.':c.grade===3?'Candidate for a standalone control. Give it an accessible action name.':c.grade===2?'Use beside a short action label. The relation survives at icon size.':c.grade===1?'Use with its caption or as part of a larger diagram.':'Use at display size as an edition or example.';
  function marksPage(){
    const grid=$('#mark-grid');if(!grid)return;
    const look=$('#mark-search'),role=$('#role'),grade=$('#grade'),inspector=$('#mark-inspector');
    let current=null,p=0,timer=null;
    function markPalette(){
      const selected=$('#mark-colors',inspector).value,source=D.critics[current.id].paint;
      if(selected==='source')return {ink:source.ink,ground:source.ground,signal:source.signal||source.ink};
      if(selected==='mono')return {ink:'#171b18',ground:'#f5f2ea',signal:'#171b18'};
      if(selected==='paper')return {ink:'#171b18',ground:'#f5f2ea',signal:source.signal||'#b44831'};
      const face=$('.markface',inspector);face.dataset.world=selected;return themeColors(face);
    }
    function draw(){
      const m=current,c=D.critics[m.id],op=ops[c.operator],pal=markPalette(),face=$('.markface',inspector);
      face.style.backgroundColor=pal.ground;face.style.color=pal.ink;
      $('.msvg',inspector).innerHTML=$('#m-toggle',inspector).checked?E.markMotionSvg(m,c.operator,p,false,pal):E.markSvg(m,false,pal);
      $('.m-state',inspector).textContent=$('#m-toggle',inspector).checked?op.stages[p]+' · '+(p+1)+'/4':'Isolated source trace';
      $('.color-readout',inspector).textContent='Ground '+pal.ground+' · ink '+pal.ink+' · signal '+pal.signal;
    }
    function stop(){clearInterval(timer);timer=null;const b=$('[data-mark-action="play"]',inspector);if(b)b.textContent='Play movement';}
    function choose(id,focus){
      stop();current=byId.get(id)||byId.get('e027')||marks[0];p=0;
      const m=current,c=D.critics[m.id],other=byId.get(c.nearest),s=st[m.source];
      inspector.innerHTML='<div class="inspect"><div class="markface"><div class="msvg"></div><p class="m-state kicker"></p><label>Color treatment <select id="mark-colors"><option value="paper">Print proof</option><option value="source">Sampled source</option><option value="mono">Monochrome</option><option value="night">Night world</option><option value="screen">Screen world</option><option value="proxy">Proxy world</option><option value="bench">Bench world</option></select></label><p class="color-readout"></p><label class="check"><input id="m-toggle" type="checkbox"> Show proposed movement</label><div class="controls"><button data-mark-action="step">Step movement</button><button data-mark-action="play">Play movement</button></div></div><div class="mark-reading"><p class="kicker">'+h(m.source)+' / '+h(m.role)+'</p><h2 tabindex="-1">'+h(m.name)+'</h2><p class="firstread">“'+h(c.reading)+'”</p><p class="kicker">Masked editorial reading</p><dl class="pairs"><dt>Recoverability</dt><dd>'+c.grade+'/3 · '+grades[c.grade]+'. '+roleUse(m,c)+'</dd>'+(m.gloss?'<dt>Printed gloss</dt><dd>'+h(m.gloss)+'</dd>':'')+'<dt>Proposed action</dt><dd><a href="relations/'+c.operator+'.html">'+h(ops[c.operator].name)+'</a>. '+h(ops[c.operator].rule)+'</dd><dt>Closest silhouette</dt><dd>'+mlink(other)+' · '+c.overlap+'% shared filled area at 28 px.</dd><dt>Source</dt><dd><a href="plates/'+m.source+'.html">'+h(s.title)+'</a>'+(!m.box?' · isolated source mask':' · crop in normalized plate coordinates <code>'+m.box.join(', ')+'</code>')+'</dd></dl><div class="actions"><button data-mark-action="svg">Download SVG</button><button data-mark-action="animated">Animated SVG</button><a href="compose.html?glyph='+m.id+'&amp;source='+m.source+'">Assemble with this mark →</a></div>'+(c.legacy?'<a class="under" href="../../language/marks.html#'+c.legacy+'">Earlier mark-bench measurements →</a>':'')+'</div></div>';
      const entry=document.createElement('a');
      entry.href='periodic.html#'+m.id;
      entry.textContent='Research and instruments for this mark →';
      $('.actions',inspector).append(entry);
      if(c.definition){
        const more=document.createElement('p');more.innerHTML='<b>Done when</b> '+h(c.definition[1])+' <a href="../../language/table.html#d-'+m.id+'">Definition and related SCION instruments →</a>';$('.mark-reading',inspector).append(more);
      }
      $('#mark-colors',inspector).onchange=draw;
      $('#m-toggle',inspector).onchange=()=>{stop();draw();};draw();
      if(focus){inspector.scrollIntoView({block:'start'});$('h2',inspector).focus({preventScroll:true});}
    }
    inspector.onclick=ev=>{
      const a=ev.target.closest('[data-mark-action]')?.dataset.markAction;if(!a)return;
      const c=D.critics[current.id];
      if(a==='svg'||a==='animated'){stamp(current.id+(a==='svg'?'':'-motion')+'.svg',E.portable(a==='svg'?E.markSvg(current,false,markPalette()):E.markMotionSvg(current,c.operator,0,true,markPalette()),markPalette()),'image/svg+xml');return;}
      if(a==='play'&&timer){stop();return;}
      $('#m-toggle',inspector).checked=true;
      if(a==='step'){stop();p=(p+1)%4;draw();}
      if(a==='play'){stop();p=0;draw();$('[data-mark-action="play"]',inspector).textContent='Pause';timer=setInterval(()=>{p++;draw();if(p===3)stop();},750);}
    };
    function filter(){
      const term=look.value.trim().toLowerCase();
      const found=marks.filter(m=>{const c=D.critics[m.id];return (!role.value||role.value===m.role)&&(!grade.value||Number(grade.value)===c.grade)&&(!term||[m.id,m.source,m.name,m.gloss,c.reading,...c.shapes].join(' ').toLowerCase().includes(term));});
      $('#mark-count').textContent=found.length+' of '+marks.length+' marks';
      grid.innerHTML=found.map(m=>'<a href="#'+m.id+'" class="tile"><span>'+E.markSvg(m)+'</span><small>'+m.source+' · '+D.critics[m.id].grade+'/3</small><b>'+h(m.name)+'</b></a>').join('')||'<p>No marks match these filters.</p>';
    }
    [look,role,grade].forEach(el=>el.addEventListener(el===look?'input':'change',filter));
    addEventListener('hashchange',()=>choose(decodeURIComponent(location.hash.slice(1)),true));filter();choose(decodeURIComponent(location.hash.slice(1)),false);
  }
  marksPage();
  function shuffle(arr){for(let i=arr.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[arr[i],arr[j]]=[arr[j],arr[i]];}return arr;}
  function blindPage(){
    const app=$('#blind-app');if(!app)return;
    const bag=shuffle(marks.slice()),key='iow-local-readings-v1';
    let stored=[];try{stored=JSON.parse(localStorage.getItem(key)||'[]');if(!Array.isArray(stored))stored=[];}catch{}
    let idx=0,open=false;
    function refresh(focus=false){
      const m=bag[idx],c=D.critics[m.id];
      app.innerHTML='<div class="blind-grid"><div class="blindface"><span class="kicker">Unlabelled specimen '+(idx+1)+' / '+bag.length+'</span><div class="mystery">'+E.markSvg(m,true)+'</div><div class="blind-small">'+E.markSvg(m,true)+'<small>24 px</small></div></div><div class="answer"><label for="guess">What do you see? What would it do?</label><textarea id="guess" rows="3" placeholder="Your first reading"></textarea><details><summary>Describe the visible geometry</summary><p>'+h(c.reading)+'</p></details><div class="actions"><button id="reveal" class="dark">Reveal the intended reading</button><button id="pass">Pass</button></div><div id="reveal-panel" aria-live="polite"></div></div></div><div class="session"><span>'+stored.length+' saved readings</span> <button id="export-reads">Export my readings</button></div>';
      open=false;
      $('#reveal').onclick=()=>{
        if(open)return;open=true;$('#guess').readOnly=true;$('#reveal').disabled=true;$('#pass').hidden=true;
        $('#reveal-panel').innerHTML='<p class="kicker">'+m.source+' · '+h(m.role)+'</p><h2>'+h(m.name)+'</h2><p>'+h(m.gloss||ops[c.operator].rule)+'</p><p>Editorial reading: “'+h(c.reading)+'.”</p><fieldset><legend>How closely did your reading fit?</legend><div class="controls">'+['Matched','Partly matched','Different','Unsure'].map(t=>'<button data-verdict="'+t+'">'+t+'</button>').join('')+'</div></fieldset>';
      };
      function next(){idx=(idx+1)%bag.length;refresh(true);}
      $('#pass').onclick=next;
      app.querySelector('#export-reads').onclick=()=>dump('my-visual-readings.json',{method:'local self-rated readings',results:stored});
      $('#reveal-panel').onclick=ev=>{
        const v=ev.target.closest('[data-verdict]')?.dataset.verdict;if(!v)return;
        stored.push({mark:m.id,source:m.source,intended:m.name,guess:$('#guess').value.trim(),verdict:v});
        try{localStorage.setItem(key,JSON.stringify(stored));}catch{}next();
      };
      if(focus)$('#guess').focus({preventScroll:true});
    }
    refresh();
  }
  blindPage();
  function composer(){
    const app=$('#composer');if(!app)return;
    const params=new URLSearchParams(location.search);
    const first=st[params.get('source')], initialGlyph=byId.has(params.get('glyph'))?params.get('glyph'):'';
    const presets={rain:{subject:'wet roof',sources:['V025','V029','V045']},facet:{subject:'one world',sources:['V024','V027','V029']},door:{subject:'visitor at the jamb',sources:['V097','V100','V096']}};
    let program={version:1,subject:first?first.subject:'wet roof',world:first?.world||'paper',glyph:initialGlyph,sources:first?[first.id]:presets.rain.sources.slice()},cursor=0,step=0;
    const menu=D.order.map(id=>'<option value="'+id+'">'+id+' · '+h(st[id].subject)+' · '+h(ops[st[id].operator].name)+'</option>').join('');
    const glyphs='<option value="">Neutral point</option>'+marks.map(m=>'<option value="'+m.id+'">'+m.source+' · '+h(m.name)+'</option>').join('');
    app.innerHTML='<div class="presets"><span class="kicker">Worked sentences</span><button data-preset="rain">Rain → index → repair</button><button data-preset="facet">Eye → open cell</button><button data-preset="door">Closed → turn → cross</button></div><div class="compose-layout"><div class="compose-edit"><label>Subject <input id="subject" maxlength="80"></label><label>Subject mark <select id="glyph">'+glyphs+'</select></label><label>World <select id="compose-world">'+choices+'</select></label><hr><label>Operation from a plate <select id="source-option">'+menu+'</select></label><button id="append">Add operation</button><div id="sentence"></div><div class="controls"><button id="earlier">Move earlier</button><button id="later">Move later</button><button id="remove">Remove selected</button></div></div><div id="running" class="compose-result"><p class="kicker" id="runtime-title"></p><div class="workfield"><svg id="composition-svg" viewBox="0 0 232 128" aria-hidden="true"></svg></div><p id="compose-state" aria-live="polite"></p><div class="controls"><button id="prev-step">Previous state</button><button id="next-step">Next state</button><button id="run">Run sentence</button></div><h3>What the sentence retained</h3><dl id="ledger" class="pairs"></dl><details><summary>State and recipe</summary><pre id="raw-state"></pre></details><p id="compose-source"></p></div></div><div class="actions"><button id="export-program">Export recipe JSON</button><button id="export-frame">Export current SVG</button><label class="filebutton">Import recipe <input id="import-program" type="file" accept=".json,application/json"></label></div><p class="feedback" id="feedback" role="status"></p>';
    const field=name=>$('#'+name,app);
    function cooked(){return program.sources.map(id=>({...E.recipe(st[id]),glyph:program.glyph}));}
    function states(){
      const recipes=cooked();let prior=E.initial(program.subject,program.sources[0]),r=recipes[cursor];
      for(const rec of recipes.slice(0,cursor))prior=E.run(rec,3,prior);
      return {prior,r,result:E.run(r,step,prior)};
    }
    function update(){
      field('subject').value=program.subject;field('glyph').value=program.glyph;field('compose-world').value=program.world;
      const {prior,r,result}=states(),el=field('running');el.dataset.world=program.world;
      field('sentence').innerHTML=program.sources.map((key,i)=>'<button data-stage="'+i+'" aria-pressed="'+(i===cursor)+'"><b>'+String(i+1).padStart(2,'0')+'</b> '+h(ops[st[key].operator].name)+' <small>'+key+'</small></button>').join('');
      field('runtime-title').textContent=String(cursor+1).padStart(2,'0')+' / '+program.sources.length+' · '+ops[r.operator].name;
      field('composition-svg').innerHTML=E.markedDiagram(r,step,prior);
      field('compose-state').textContent=E.stages(r,ops[r.operator].stages)[step]+' · '+E.summary[r.operator](result,step,r);
      const items=[['Subject',program.subject+' · '+result.address],['Traces',result.trace],['Facets',result.members+' members · lens '+(result.view+1)],['Crossings',result.crossings],['Selected address',result.selected||'—'],['Revision','r'+result.revision],['History',result.log.length+' operations · '+result.histories.length+' forks']];
      field('ledger').innerHTML=items.map(([k,v])=>'<dt>'+k+'</dt><dd>'+h(v)+'</dd>').join('');
      field('raw-state').textContent=JSON.stringify({recipe:r,state:result},null,2);
      field('compose-source').innerHTML='<a href="plates/'+r.source+'.html">Source study · '+h(st[r.source].title)+'</a>';
      field('prev-step').disabled=cursor===0&&step===0;field('next-step').disabled=cursor===program.sources.length-1&&step===3;
      field('earlier').disabled=cursor===0;field('later').disabled=cursor===program.sources.length-1;field('remove').disabled=program.sources.length===1;
    }
    app.addEventListener('click',ev=>{
      const b=ev.target.closest('button');if(!b)return;
      if(b.dataset.preset){const p=presets[b.dataset.preset];program={...program,subject:p.subject,sources:p.sources.slice()};cursor=0;step=0;}
      else if(b.dataset.stage!==undefined){cursor=Number(b.dataset.stage);step=0;}
      else switch(b.id){
        case 'append':if(program.sources.length>=24){field('feedback').textContent='This sentence has 24 operations.';return;}program.sources.push(field('source-option').value);cursor=program.sources.length-1;step=0;break;
        case 'earlier':case 'later':{const j=cursor+(b.id==='earlier'?-1:1);[program.sources[j],program.sources[cursor]]=[program.sources[cursor],program.sources[j]];cursor=j;step=0;break;}
        case 'remove':program.sources.splice(cursor,1);cursor=Math.min(cursor,program.sources.length-1);step=0;break;
        case 'next-step':if(step===3){cursor++;step=0;}else step++;break;
        case 'prev-step':if(step===0){cursor--;step=3;}else step--;break;
        case 'run':cursor=program.sources.length-1;step=3;break;
        case 'export-program':dump('in-other-worlds-recipe.json',program);return;
        case 'export-frame':{const x=states();stamp('assembled-state.svg',E.portable(E.svg(x.r,step,x.prior,false,themeColors(field('running'))),themeColors(field('running'))),'image/svg+xml');return;}
        default:return;
      }update();
    });
    field('subject').onchange=()=>{program.subject=field('subject').value.trim()||'Subject';update();};
    field('glyph').onchange=()=>{program.glyph=field('glyph').value;update();};
    field('compose-world').onchange=()=>{program.world=field('compose-world').value;update();};
    field('import-program').onchange=async()=>{
      const input=field('import-program'),file=input.files[0];if(!file)return;
      try{
        const p=JSON.parse(await file.text());
        if(p.version!==1||typeof p.subject!=='string'||!p.subject.trim()||p.subject.length>80||!D.worlds.includes(p.world)||!(p.glyph===''||byId.has(p.glyph))||!Array.isArray(p.sources)||p.sources.length<1||p.sources.length>24||!p.sources.every(id=>Object.hasOwn(st,id)))throw new Error();
        program={version:1,subject:p.subject,world:p.world,glyph:p.glyph,sources:p.sources.slice()};cursor=0;step=0;update();field('feedback').textContent='Recipe loaded.';
      }catch{field('feedback').textContent='This file is not a supported visual-language recipe.';}
      input.value='';
    };
    update();
  }
  composer();
})();
