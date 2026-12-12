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

function islandDesk({ glyph, takeNote, showMark, findMarks, park }) {
  const sheet = document.createElement('div');
  sheet.className = 'full card island-sheet';
  sheet.innerHTML = `
    <div class="island-head">
      <h3>Island</h3><a class="solo" title="Full island and field notes" aria-label="Full island and field notes">↗</a>
      <button data-mode="chart">Chart</button>
      <button data-mode="orbit" aria-pressed="true">Orbit</button>
      <button data-mode="field">Ground</button>
      <button class="park" title="Return island to rim" aria-label="Return island to rim">↘</button>
    </div>
    <div class="island-stage">
      <canvas aria-label="Island. Drag to orbit. Tap an islander to follow."></canvas>
      <button id="overview" hidden>Overview</button>
      <div class="split" hidden><span>Before</span><span>After</span>
        <input type="range" aria-label="Move comparison seam" min="2" max="98" value="50">
      </div>
      <div class="magnify">
        <button aria-label="Zoom out">−</button><button aria-label="Zoom in">+</button>
      </div>
      <div class="landing">Drop to run</div>
    </div>
    <div class="score">
      <button class="selected" title="Lift this mark onto the desk"></button>
      <button class="play"><span></span><b></b></button>
      <button class="browse">Find</button>
    </div>
    <div class="outcome" role="status"></div>
    <div class="actions">
      <button class="pace" title="Change speed">1×</button>
      <button class="graze">Graze</button>
      <button class="compare" aria-pressed="false">Compare</button>
      <button class="rewind">Undo</button>
      <button class="take">Lift note</button>
    </div>`;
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
    $('.selected').setAttribute('aria-label', 'Lift ' + mark.name + ' onto the desk');
    $('.play span').textContent = position + mark.id + ' · ' + mark.name;
    $('.play b').textContent = world.busy ? rule.title : many ? '▶ Run ' + series.length + ' marks in order' : '▶ ' + rule.title;
    $('.play').disabled = $('.graze').disabled = world.busy || !view;
    for (const button of document.querySelectorAll('.enact,.run-row')) button.disabled = world.busy;
    $('.compare').disabled = !before || world.busy;
    $('.rewind').disabled = !before;
    $('.take').disabled = !notes.length || world.busy;
    $('.split').hidden = !comparing;
    $('.compare').setAttribute('aria-pressed', String(comparing));
  }
  function select(ids) {
    if (world.busy || !ids.length || !ids.every(id => deskMarks.has(id))) return false;
    series = ids.map(id => deskMarks.get(id).id);
    current = 0;
    rememberSelection();
    status.textContent = series.length > 1 ? series.join(' → ') : 'Drop a mark or a row here to run it.';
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
        notes.push({ ...receipt, title: receipt.op === 'graze' ? 'Grazing test' : IslandActs.get(selected()).title });
        if (receipt.op === 'mark' && current + 1 < series.length) {
          current++;
          world.act(selected());
        } else persist();
        refresh();
      }
      if (status.textContent !== world.status) status.textContent = world.status;
    }
    if (view && visible) {
      const actor = world.subject, mark = selected();
      view.setFocus(actor?.point || IslandWorld.site(mark), actor?.id || IslandActs.get(mark).actor);
      if (comparing && before) {
        const split = Number($('.split input').value) / 100;
        view.draw(before, time, [0, split], world.state);
        view.draw(world.state, time, [split, 1]);
      } else view.draw(world.state, time);
    }
    if ((visible && view) || world.busy) frameID = requestAnimationFrame(draw);
  }
  function show(on) {
    visible = on;
    if (!on) return;
    if (!tried) {
      tried = true;
      try { view = islandScene(canvas); }
      catch { status.textContent = 'The island needs WebGL. Enable graphics acceleration and reload.'; }
      refresh();
    }
    if (!frameID && view) {
      last = performance.now();
      frameID = requestAnimationFrame(draw);
    }
  }
  function run(ids, graze = false) {
    if (world.busy) return false;
    if (!view) show(true);
    if (!view || !select(ids)) return false;
    comparing = false;
    before = snapshot();
    notes = [];
    world.act(selected(), graze);
    status.textContent = world.status;
    refresh();
    return true;
  }
  function restore(state) {
    if (!valid(state)) return;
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
  $('.play').onclick = () => run(series);
  $('.graze').onclick = () => run([selected().id], true);
  $('.selected').onclick = () => showMark(selected().id);
  $('.browse').onclick = findMarks;
  $('.park').onclick = park;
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
  $('.compare').onclick = () => { comparing = !comparing; refresh(); };
  $('.split input').oninput = e => {
    $('.split').style.setProperty('--seam', e.target.value + '%');
  };
  for (const button of sheet.querySelectorAll('[data-mode]')) {
    button.onclick = () => {
      view?.setMode(button.dataset.mode);
      for (const b of sheet.querySelectorAll('[data-mode]')) b.setAttribute('aria-pressed', String(b === button));
    };
  }
  $('#overview').onclick = () => $('[data-mode=orbit]').click();
  $('.magnify').firstElementChild.onclick = () => view?.changeZoom(-.2);
  $('.magnify').lastElementChild.onclick = () => view?.changeZoom(.2);
  refresh();
  status.textContent = 'Drop a mark or a row here to run it.';
  return { sheet, select, show, run, snapshot, restore, get busy() { return world.busy; } };
}
