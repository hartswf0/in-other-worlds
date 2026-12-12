(()=>{
  const $=id=>document.getElementById(id), byId=new Map(IOW_MARKS.map(m=>[m.id,m]));
  const options=new URLSearchParams(location.search);
  let selected=byId.get(options.get('mark'))||byId.get('m55'),rate=1,view,last=performance.now(),lastStatus='',wasBusy=false,simTime=0,sound;
  const key='iow-island-1';let snapshot;
  try{const v=JSON.parse(localStorage.getItem(key));if(v?.actors&&Array.isArray(v.receipts)&&Object.keys(IslandWorld.names).every(k=>Array.isArray(v.actors[k]?.p)))snapshot=v}catch{}
  const world=IslandWorld.engine(snapshot);
  const save=()=>{try{localStorage.setItem(key,JSON.stringify(world.state))}catch{}};
  function ring(strokes){
    if(!sound)return;
    for(const delay of (strokes===2?[0,.22]:[0])){const osc=sound.createOscillator(),gain=sound.createGain(),t=sound.currentTime+delay;osc.type='sine';osc.frequency.value=730;gain.gain.setValueAtTime(.042,t);gain.gain.exponentialRampToValueAtTime(.0001,t+.45);osc.connect(gain).connect(sound.destination);osc.start(t);osc.stop(t+.46)}
  }
  let compare=false;
  function controls(){
    const rule=IslandActs.get(selected),def=IOW_DATA.critics[selected.id].definition;
    $('description').textContent=def?def[0]:rule.note;
    $('apply').textContent=rule.title;$('stamp').innerHTML=IOW.markSvg(selected,true);$('stamp').title=rule.title;
    $('basis').textContent=def?'From the written definition':rule.commands?'Authored island interpretation':'From the printed gloss';
    $('mark-button').textContent=selected.name+' ▾';$('mark-link').href='periodic.html#'+selected.id;
    $('back-to-desk').href='../../desk/?island='+selected.id;
  }
  function setMark(m){selected=m;controls()}
  setMark(selected);
  function list(){
    const q=$('find').value.toLowerCase().trim(),found=IOW_MARKS.filter(m=>[m.id,m.name,m.source,IslandActs.get(m).title,IslandWorld.cards[IOW_DATA.critics[m.id].operator][0]].join(' ').toLowerCase().includes(q));
    document.querySelector('.grid').innerHTML=found.map(m=>'<button data-id="'+m.id+'">'+IOW.markSvg(m,true)+IOW.esc(m.name)+'<small>'+IOW.esc(IslandActs.get(m).title)+'</small></button>').join('')||'No matching marks.';
  }
  $('mark-button').onclick=()=>{list();$('picker').showModal()};$('find').oninput=list;
  document.querySelector('.grid').onclick=e=>{const id=e.target.closest('button')?.dataset.id;if(!id)return;setMark(byId.get(id));$('picker').close();const url=new URL(location.href);url.searchParams.set('mark',id);history.replaceState(null,'',url)};
  document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
  $('graze').onclick=()=>{world.act(selected,true);sync()};
  $('apply').onclick=()=>{
    if(!view)return;
    try{const Audio=window.AudioContext||window.webkitAudioContext;if(Audio&&!sound)sound=new Audio();sound?.resume().catch(()=>{})}catch{}
    world.act(selected);sync();
  };
  $('stamp').onclick=()=>$('apply').click();
  document.querySelectorAll('[data-mode]').forEach(btn=>btn.onclick=()=>{
    view?.setMode(btn.dataset.mode);
    document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
  });
  $('compare').onclick=()=>{compare=!compare;sync()};
  $('seam').oninput=()=>$('section').style.setProperty('--split',$('seam').value+'%');
  const grip=$('grip');
  function slide(e){const r=$('section').getBoundingClientRect();$('seam').value=100*(e.clientX-r.left)/r.width;$('seam').oninput()}
  grip.onpointerdown=e=>{grip.setPointerCapture(e.pointerId);slide(e)};
  grip.onpointermove=e=>{if(grip.hasPointerCapture(e.pointerId))slide(e)};
  $('undo').onclick=()=>{world.undo();save();sync()};
  $('speed').onclick=()=>{rate=rate===1?2:rate===2?4:1;$('speed').textContent=rate+'×'};
  $('overview').onclick=()=>document.querySelector('[data-mode=orbit]').click();
  $('in').onclick=()=>view?.changeZoom(.2);$('out').onclick=()=>view?.changeZoom(-.2);
  for(const [k,c] of Object.entries(IslandWorld.cards))$('demo').add(new Option(c[0],k));
  function demoChoices(){const choices=IslandWorld.cards[$('demo').value][3];$('condition').replaceChildren(...choices.map((c,i)=>new Option(c,i)));$('condition').hidden=!choices.length}
  $('demo').onchange=demoChoices;demoChoices();
  $('run-demo').onclick=()=>{if(world.busy)return;world.start($('demo').value,Number($('condition').value)||0,'');$('notes').close();sync()};
  $('history-btn').onclick=()=>{
    const s=world.state;
    $('state').textContent='Cottage '+(s.door?'open':'closed')+' · '+(s.auto?'collar release':'hand latch')+' · '+s.thresholds+' recorded entries. Parcel: '+(s.carrier||(s.garden?.parcelCell!=null?'allotment bed '+(s.garden.parcelCell+1):s.cargo))+'.';
    $('log').replaceChildren(...s.receipts.slice().reverse().map(r=>{const li=document.createElement('li');li.textContent=(byId.get(r.mark)?.name||IslandWorld.cards[r.op]?.[0]||r.op)+' · '+r.result;return li}));
    if(!s.receipts.length)$('log').textContent='Completed actions will appear here.';$('notes').showModal();
  };
  try{view=islandScene($('view'))}catch(e){$('problem').hidden=false;$('problem').textContent='The island needs WebGL. Enable graphics acceleration and reload.';console.error(e)}
  function sync(){
    if(world.busy||!world.before)compare=false;
    $('section').hidden=!compare;$('compare').disabled=world.busy||!world.before;
    $('compare').setAttribute('aria-pressed',String(compare));
    $('stamp').disabled=world.busy||!view;
    if(world.status!==lastStatus){lastStatus=world.status;$('status').textContent=lastStatus}
    $('apply').disabled=world.busy||!view;$('undo').disabled=!world.canUndo;
    for(const id of ['mark-button','graze'])$(id).disabled=world.busy;
    if(wasBusy&&!world.busy)save();wasBusy=world.busy;
  }
  let lastBell=false;
  function frame(now){
    const dt=Math.min(.08,(now-last)/1000)*rate;last=now;simTime+=dt;
    for(let left=dt;left>.000001;left-=.025)world.tick(Math.min(left,.025));
    const bell=world.state.signal?.mode==='bell'&&world.busy;if(bell&&!lastBell)ring(world.state.signal.strokes);lastBell=bell;
    if(view){
      const moving=world.subject,rule=IslandActs.get(selected);
      view.setFocus(moving?.point||IslandWorld.site(selected),moving?.id||rule.actor);
      if(compare&&world.before){
        const split=Number($('seam').value)/100;
        view.draw(world.before,simTime,[0,split],world.state);view.draw(world.state,simTime,[split,1]);
      }else view.draw(world.state,simTime);
      const at=view.projectFocus(),stamp=$('stamp');
      stamp.hidden=compare||!at||at[0]<24||at[1]<50||at[0]>$('view').clientWidth-24||at[1]>$('view').clientHeight;
      if(!stamp.hidden){stamp.style.left=at[0]+'px';stamp.style.top=at[1]+'px'}
    }sync();requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
