// A mark on the desk and a step on the island share the same catalogue ID.
// Older desks used x... for a subset of the plate cuts.
const deskMarks = new Map();
for (const mark of IOW_MARKS) {
  deskMarks.set(mark.id, mark);
  const legacy = IOW_DATA.critics[mark.id].legacy;
  if (legacy) deskMarks.set(legacy, mark);
}
function markSeries(item) {
  const parts = item.kind === 'mol' && item.form === 'row' ? item.parts : [item];
  if (!parts.length || !parts.every(p => p.kind === 'mark' && deskMarks.has(p.ref))) return [];
  return parts.map(p => deskMarks.get(p.ref).id);
}

function islandDesk({ glyph, takeNote, showMark, findMarks, releaseSurface }) {
  const sheet = document.createElement('div');
  sheet.className = 'island-sheet';
  sheet.hidden=true;
  sheet.innerHTML = `
    <div class="island-head">
      <a class="solo" title="Full island and field notes" aria-label="Full island and field notes">↗</a>
      <button data-mode="chart">Chart</button>
      <button data-mode="orbit" aria-pressed="true">Orbit</button>
      <button data-mode="field">Ground</button>
      <button data-mode="beds">Beds</button>
      <div class="magnify">
        <button aria-label="Zoom out">−</button><button aria-label="Zoom in">+</button>
      </div>
    </div>
    <div class="island-stage">
      <canvas aria-label="Island. Drag to orbit. Tap a place or resident for actions."></canvas>
      <button id="overview" hidden>Overview</button>
      <div class="split" hidden><span>Before</span><span>After</span>
        <input type="range" aria-label="Move comparison seam" min="2" max="98" value="50">
      </div>
      <div class="landing" hidden></div>
    </div>
    <div class="console">
      <div class="target-menu" hidden>
        <div class="target-head"><b class="target-name"></b><button class="follow">Follow</button>
          <button class="close-target" aria-label="Close target">×</button></div>
        <input class="filter" type="search" placeholder="Filter actions" aria-label="Filter actions for target">
        <div class="target-list"></div>
      </div>
    <div class="score">
      <button class="selected" title="Drag onto the island or tap to read"></button>
      <button class="play"><span></span><b></b></button>
      <button class="aim" aria-pressed="false">Aim</button><button class="browse">Find</button>
    </div>
    <div class="outcome" role="status"></div>
    <div class="actions">
      <button class="pace" title="Change speed">1×</button>
      <button class="graze">Graze</button>
      <button class="compare" aria-pressed="false">Compare</button>
      <button class="rewind">Undo</button>
      <button class="take">Lift note</button>
    </div></div>`;
  const $ = selector => sheet.querySelector(selector);
  const storageKey = 'iow-island-1';
  function valid(state) {
    return state && Array.isArray(state.receipts) &&
      Object.keys(IslandWorld.names).every(id => Array.isArray(state.actors?.[id]?.p)) &&
      (!state.garden || (state.garden.tiles?.length === 40 && state.garden.remaining?.length === 40));
  }
  function readState() {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey));
      if (valid(saved)) return saved;
    } catch {}
    return IslandWorld.initial();
  }
  let world = IslandWorld.engine(readState());
  let before = null, series = ['m55'], current = 0, notes = [];
  let tried = false, view, visible = false, comparing = false, frameID = 0, time = 0, speed = 1, last = 0;
  const canvas = $('canvas');
  const status = $('.outcome');
  const selected = () => deskMarks.get(series[current]);
  const picker=$('.target-menu'), landing=$('.landing');
  let armed=false, hand=null, bindings=[], contextHit=null;
  const selectedMarks=()=>series.map(id=>deskMarks.get(id));
  const instruction=()=>'Tap a place or resident to see its marks. Drag the glyph to act.';
  function closeMenu(){
    contextHit=null;
    picker.hidden=true;
    view?.highlight(null);
  }
  function disarm(){
    armed=false;
    sheet.classList.remove('aiming');
    $('.aim').setAttribute('aria-pressed','false');
    clearAim();
  }
  function clearAim(){
    view?.highlight(contextHit);
    landing.hidden=true;
  }
  function resolve(p,ids){
    if(!visible||!view||world.busy||!ids.length)return null;
    const marks=ids.map(id=>deskMarks.get(id));
    let hit=view.pick(p.x,p.y);
    let plan=IslandTargets.plan(marks,hit);
    if(!plan&&(hit?.actor||hit?.place==='parcel')){
      hit=view.pick(p.x,p.y,true);
      plan=IslandTargets.plan(marks,hit);
    }
    return {plan,hit,marks};
  }
  function aim(p,ids){
    const result=resolve(p,ids);
    if(!result)return clearAim();
    const {hit,marks,plan}=result;
    landing.hidden=false;
    landing.style.left=Math.min(innerWidth-126,Math.max(126,p.x))+'px';
    landing.style.top=(p.y<94?p.y+54:p.y-48)+'px';
    landing.textContent=plan?'▶ '+plan.label:IslandTargets.hint(marks);
    landing.classList.toggle('invalid',!plan);
    view.highlight(plan?hit:null,plan?.cells);
  }
  function drop(p,ids){
    const result=resolve(p,ids);
    clearAim();
    if(!result)return false;
    if(!result.plan){
      if(!armed)select(ids);
      status.textContent=IslandTargets.hint(result.marks)+' Tap a target to browse its marks.';
      return false;
    }
    return run(ids,false,result.plan);
  }
  function inspect(hit){
    closeMenu();
    if(!hit||world.busy||comparing)return;
    const bank=IOW_MARKS.filter(m=>IslandTargets.matches(m,hit));
    if(!bank.length){
      status.textContent='No score uses this site yet. Try a bed or a resident.';
      return;
    }
    const priority=['m75','m56','m57','m55','m49','m91','v023-17','v023-19','e011','v023-37','v034-17'];
    function rank(m){
      if(m===selected())return -10;
      if(hit.actor&&['nell','ivo'].includes(hit.actor)&&IslandActs.get(m).actor!==hit.actor)return 200;
      const i=priority.indexOf(m.id);
      return i<0?100:i;
    }
    bank.sort((a,b)=>rank(a)-rank(b));
    const name=IslandTargets.labelOf(hit),g=world.state.garden||IslandActs.garden();
    const detail=hit.bed!=null?g.tiles[hit.bed]+(hit.bed===g.reserved?' · reserved':''):
      hit.actor?world.state.actors[hit.actor].kind:hit.place==='cottage'?(world.state.door?'open':'latched'):'';
    picker.classList.toggle('west',sheet.dataset.side==='west');
    contextHit=hit;
    view.highlight(hit);
    picker.hidden=false;
    $('.target-name').textContent=[name,detail,bank.length+' marks'].filter(Boolean).join(' · ');
    $('.follow').hidden=!hit.actor;
    $('.follow').onclick=()=>{view.track(hit.actor);closeMenu()};
    const list=$('.target-list');
    function fill(){
      const query=$('.filter').value.trim().toLowerCase();
      const matches=bank.filter(m=>[m.id,m.name,IslandActs.get(m).title].join(' ').toLowerCase().includes(query));
      list.replaceChildren();
      for(const mark of matches){
        const plan=IslandTargets.plan([mark],hit);
        const entry=document.createElement('button');
        entry.innerHTML=glyph({kind:'mark',ref:mark.id})+'<span><small></small><strong></strong></span>▶';
        entry.querySelector('small').textContent=mark.id+' · '+mark.name;
        entry.querySelector('strong').textContent=plan.bindings[0].wording(IslandActs.get(mark).title);
        entry.onpointerenter=()=>view.highlight(hit,plan.cells);
        entry.onpointerleave=()=>view.highlight(contextHit);
        entry.onclick=()=>run([mark.id],false,plan);
        list.append(entry);
      }
      if(!matches.length)list.textContent='No matching action for '+name+'.';
      list.scrollTop=0;
    }
    $('.filter').value='';$('.filter').oninput=fill;fill();
  }
  $('.close-target').onclick=closeMenu;
  $('.aim').onclick=()=>{
    if(armed){disarm();status.textContent=instruction();return}
    releaseSurface();
    closeMenu();comparing=false;armed=true;refresh();
    sheet.classList.add('aiming');
    $('.aim').setAttribute('aria-pressed','true');
    status.textContent=IslandTargets.hint(selectedMarks())+' Tap to apply.';
  };
  canvas.addEventListener('pointermove',e=>{
    if(armed)aim({x:e.clientX,y:e.clientY},series);
  });
  canvas.addEventListener('pointerleave',()=>{if(armed)clearAim()});
  const token=$('.selected');
  token.onpointerdown=e=>{
    if(e.button||world.busy)return;
    token.setPointerCapture(e.pointerId);
    hand={x:e.clientX,y:e.clientY,id:e.pointerId,moved:false};
  };
  token.onpointermove=e=>{
    if(!hand||hand.id!==e.pointerId)return;
    if(!hand.moved&&Math.hypot(e.clientX-hand.x,e.clientY-hand.y)<6)return;
    if(!hand.moved){releaseSurface();closeMenu();hand.moved=true;comparing=false;refresh()}
    aim({x:e.clientX,y:e.clientY},series);
  };
  token.onpointerup=e=>{
    if(!hand||hand.id!==e.pointerId)return;
    if(hand.moved)drop({x:e.clientX,y:e.clientY},series);
    else showMark(selected().id);
    hand=null;
  };
  token.onclick=e=>{if(e.detail===0)showMark(selected().id)};
  token.onpointercancel=()=>{hand=null;clearAim()};
  window.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&visible){closeMenu();if(armed){disarm();status.textContent=instruction()}}
  });
  function rememberSelection() {
    if (location.protocol === 'file:') return;
    const url = new URL(location.href);
    if (url.searchParams.get('island') === series.join(',')) return;
    url.searchParams.set('island', series.join(','));
    history.replaceState(null, '', url);
  }
  const snapshot = () => JSON.parse(JSON.stringify(world.busy ? before : world.state));
  function persist() {
    try { localStorage.setItem(storageKey, JSON.stringify(world.state)); }
    catch { status.textContent += ' Browser storage is full. Export the desk to save this run.'; }
  }
  function refresh() {
    const mark = selected(), rule = IslandActs.get(mark);
    $('.solo').href = '../design/language/island.html?solo=1&mark=' + mark.id;
    const many = series.length > 1;
    const position = many ? (current + 1) + '/' + series.length + ' · ' : '';
    $('.selected').innerHTML = glyph({ kind: 'mark', ref: mark.id });
    $('.selected').setAttribute('aria-label', mark.name + ' · drag onto the island or tap to read');
    $('.play span').textContent = position + mark.id + ' · ' + mark.name;
    $('.play b').textContent = world.busy ? rule.title : many ? '▶ Run ' + series.length + ' marks in order' : '▶ ' + rule.title;
    if(bindings[current]&&!many){
      $('.play b').textContent=(world.busy?'':'▶ ')+bindings[current].wording(rule.title);
    }
    $('.aim').disabled = $('.play').disabled = $('.graze').disabled = world.busy || !view;
    for (const button of document.querySelectorAll('.enact,.run-row')) button.disabled = world.busy;
    $('.compare').disabled = !before || world.busy;
    $('.rewind').disabled = !before;
    $('.take').disabled = !notes.length || world.busy;
    $('.split').hidden = !comparing;
    $('.compare').setAttribute('aria-pressed', String(comparing));
  }
  function select(ids) {
    if (world.busy || !ids.length || !ids.every(id => deskMarks.has(id))) return false;
    disarm();closeMenu();bindings=[];
    series = ids.map(id => deskMarks.get(id).id);
    current = 0;
    rememberSelection();
    status.textContent = series.length > 1 ? series.join(' → ') : instruction();
    refresh();
    return true;
  }
  function draw(now) {
    frameID = 0;
    const dt = Math.min(.12, (now - last) / 1000) * speed;
    last = now;
    time += dt;
    if (world.busy) {
      for (let left = dt; left > 0 && world.busy; left -= .025) world.tick(Math.min(.025, left));
      if (!world.busy) {
        const receipt = world.state.receipts.at(-1);
        notes.push({ ...receipt, title: receipt.op === 'graze' ? 'Grazing test' : bindings[current]?.wording(IslandActs.get(selected()).title) || IslandActs.get(selected()).title });
        if (receipt.op === 'mark' && current + 1 < series.length) {
          current++;
          world.act(selected(),false,bindings[current]);
        } else persist();
        refresh();
      }
      if (status.textContent !== world.status) status.textContent = world.status;
    }
    if (view && visible) {
      const actor = world.subject, mark = selected();
      const binding=bindings[current];
      view.setFocus(actor?.point || binding?.site || IslandWorld.site(mark), actor?.id || binding?.actor || IslandActs.get(mark).actor);
      if (comparing && before) {
        const split = Number($('.split input').value) / 100;
        view.draw(before, time, [0, split], world.state);
        view.draw(world.state, time, [split, 1]);
      } else view.draw(world.state, time);
    }
    if ((visible && view) || world.busy) frameID = requestAnimationFrame(draw);
  }
  function show(on) {
    if(visible===on)return;
    visible=on;
    sheet.hidden=!on;
    if(!on){disarm();closeMenu();return}
    if (!tried) {
      tried = true;
      try {
        view = islandScene(canvas);
        view.onTap((e,hit)=>{
          if(armed)drop({x:e.clientX,y:e.clientY},series);
          else if(!releaseSurface()){
            sheet.dataset.side=e.clientX>innerWidth/2?'west':'east';
            inspect(hit);
          }
        });
      }
      catch (error) { console.error(error);status.textContent = 'Unable to draw the island. Reload the desk to try again.'; }
      refresh();
    }
    if (!frameID && view) {
      last = performance.now();
      frameID = requestAnimationFrame(draw);
    }
  }
  function run(ids, graze = false, plan=null) {
    if (world.busy) return false;
    if (!view) show(true);
    if (!view || !select(ids)) return false;
    comparing = false;
    before = snapshot();
    notes = [];
    bindings=plan?.bindings||[];
    world.act(selected(), graze, bindings[0]);
    status.textContent = world.status;
    refresh();
    return true;
  }
  function restore(state) {
    if (!valid(state)) return;
    disarm();closeMenu();bindings=[];
    world = IslandWorld.engine(state);
    before = null;
    notes = [];
    comparing = false;
    refresh();
    persist();
  }
  // A return from the full island may restore a cached desk in the same tab.
  window.addEventListener('pageshow', event => {
    if (!event.persisted || world.busy) return;
    const latest = readState();
    if (JSON.stringify(latest) !== JSON.stringify(world.state)) {
      restore(latest);
      status.textContent = latest.receipts.at(-1)?.result || 'Island restored.';
    }
  });
  $('.play').onclick = () => run(series,false,bindings.length?{bindings}:null);
  $('.graze').onclick = () => run([selected().id], true);
  $('.browse').onclick = ()=>{disarm();closeMenu();findMarks()};
  $('.take').onclick = () => takeNote(notes);
  $('.rewind').onclick = () => {
    if (!before) return;
    restore(before);
    current = 0;
    status.textContent = 'Island restored to the start of this run.';
    refresh();
  };
  $('.pace').onclick = e => {
    speed = speed === 4 ? 1 : speed * 2;
    e.target.textContent = speed + '×';
  };
  $('.compare').onclick = () => { closeMenu();disarm();comparing = !comparing; refresh(); };
  $('.split input').oninput = e => {
    $('.split').style.setProperty('--seam', e.target.value + '%');
  };
  for (const button of sheet.querySelectorAll('[data-mode]')) {
    button.onclick = () => {
      closeMenu();view?.setMode(button.dataset.mode);
      for (const b of sheet.querySelectorAll('[data-mode]')) b.setAttribute('aria-pressed', String(b === button));
    };
  }
  $('#overview').onclick = () => $('[data-mode=orbit]').click();
  $('.magnify').firstElementChild.onclick = () => view?.changeZoom(-.2);
  $('.magnify').lastElementChild.onclick = () => view?.changeZoom(.2);
  refresh();
  status.textContent = instruction();
  return { sheet, select, show, run, aim, clearAim, drop, snapshot, restore, get busy() { return world.busy; } };
}
