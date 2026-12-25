// Every film frame is reconstructed from the same six inputs used by the lab.
(()=>{
const variations=[
 ['Stay by the doors','000000001111'],['Wait until dry','111000000001'],
 ['Throw one stone','111111000100'],['Side by side','000000101010'],
 ['Deny it','000000001111'],['Lower the eye','111000000000'],
 ['Cut the return link','111111000000'],['Keep it sunny','000000001111'],
 ['Cast a token','000000000100'],['Walk closer','111110000000'],
 ['Bridge alone','100000000000'],['Never accept','100000000000'],
 ['Check contacts','000000000000']
];
const handoffs=[
 '',
 'Try crossing on the beats you stood near.',
 'A crossing attempt now cues a stone.',
 'The stone switch now adds an arch.',
 'Each wrap now leaves a detail out.',
 'Each omission now widens the opening.',
 'A raised eye now sends a signal up.',
 'A signal up now checks for a drain.',
 'Swap a drain check for a kept promise.',
 'Words move right. Claims move left.',
 'Right builds the bridge. Left lays path.',
 'The bridge becomes a request for entry.',
 'Each request now checks the layers.'
];
const number=i=>String(i+1).padStart(2,'0'), name=i=>worlds[i].short;
const count=n=>n+' edit'+(n===1?'':'s');
const bit=j=>1<<(11-j), shortPause=matchMedia('(prefers-reduced-motion: reduce)').matches;
const key='iow:film:v1';
let i,m,d,w,data,frame=-1,book=[],transfer=null,historyStep=null,verified;
let t=0,playing=!shortPause,auto=!shortPause,last=0,done=false,fix=null;
const buttons=[];
worlds.forEach((v,j)=>$('pick').add(new Option(number(j)+' · '+v.short,j)));
function setAuto(v){
 auto=v;$('auto').textContent='Auto '+(auto?'on':'off');$('auto').setAttribute('aria-pressed',auto)
}
function run(v){
 playing=v;last=performance.now();
 $('pause').textContent=v?'Ⅱ':'▶︎';$('pause').setAttribute('aria-label',v?'Pause':'Play')
}
function save(){
 try{sessionStorage.setItem(key,JSON.stringify(book))}catch{}
}
try{const old=JSON.parse(sessionStorage.getItem(key));if(Array.isArray(old))book=old.filter(Agent.verify).slice(-13)}catch{}
try{
 const worker=new Worker('live/search.js');
 worker.onmessage=e=>{Agent.install(e.data.id,e.data.result);if(e.data.id===12)worker.terminate()};
 for(let j=0;j<13;j++)worker.postMessage(j);
}catch{} // plan() also works synchronously.
function setup(){
 $('pick').value=i;document.title=name(i)+' · In Other Worlds';
 history.replaceState(null,'','#'+number(i));
 const tape=$('tape');tape.replaceChildren();buttons.length=0;
 w.axes.forEach((axis,r)=>{
  const label=document.createElement('span');label.textContent=axis;tape.append(label);
  for(let j=0;j<6;j++){
   const k=j+6*r,el=document.createElement('button');
   el.dataset.bit=k;el.setAttribute('aria-label',axis+', beat '+(j+1));el.append(document.createElement('i'));
   el.onclick=()=>{setAuto(false);change(m^bit(k),j);run(true)};
   tape.append(el);buttons.push(el)
  }
 })
}
function change(mask,start=0){
 m=mask;t=start;frame=-1;done=false;
 const [a,b]=Agent.split(m).map(s=>Array.from(s,Number));
 const rows=Agent.trace(i,m);data={a,b,rows};
 verified=Agent.partition(rows).length===rows.length;
 fix=verified?null:Agent.plan(i,m);
 const src=d.warm.lesson;
 const status=transfer?'Watch the timing move':!verified?'Rules still tied · '+count(fix.edits)+' to fix':
   m===d.cold.take&&src?'Without memory · '+count(d.cold.edits):m!==d.warm.take?'Your test separates all '+rows.length:
   src?name(src.world)+' → '+name(i)+' · '+count(d.saved)+' saved':i?'New test · '+count(d.warm.edits):'Tap a beat to change the test';
 $('lesson').textContent=status;
 $('try').textContent=transfer?'Replay handoff':m===d.warm.take?variations[i][0]:'Agent’s test';
 $('next').textContent=transfer?'Play '+name(i)+' →':!verified?'Fix '+fix.edits+' & play':i===12?'Finish →':'Carry → '+name(i+1);
 $('film').setAttribute('aria-label',w.question+' '+w.how);
 buttons.forEach((el,k)=>{
  const v=bit(k);
  el.className=(src&&(d.warm.mask&v)&&(src.mask&v)?'borrowed ':'')+((d.warm.mask^m)&v?'fixed':'');
  el.disabled=!!transfer;el.setAttribute('aria-pressed',!!(m&v))
 });
 draw()
}
function enter(id,carry=false,play=true){
 i=id;w=worlds[i];d=Agent.design(i,Agent.base(i),book);
 historyStep=d.warm.lesson?d:null;transfer=carry?d:null;
 setup();change(d.warm.take);run(play)
}
// A direct link runs any missing earlier tests in order. Never overwrite a visitor's example.
function jump(id,play=true){
 for(let j=0;j<id;j++)if(!book.some(l=>l.world===j)){
  const step=Agent.design(j,Agent.base(j),book);
  book=Agent.learn(book,j,step.warm.take)
 }
 save();enter(id,id>0,play)
}
function startScene(){transfer=null;change(m);run(true)}
function advance(){
 if(transfer){startScene();return}
 if(!verified){change(fix.take);run(true);return}
 book=Agent.learn(book,i,m);save();
 if(i===12){t=6;draw();openSheet(true);return}
 enter(i+1,true)
}
function handoff(x){
 const {warm,cold}=transfer,src=warm.lesson,u=ease((x-.15)/.47),v=ease((x-.64)/.2);
 const origin=src?src.world:i,seed=src?src.mask:d.from;
 question(src?name(origin)+' → '+name(i):'A new test for '+name(i));
 const op={'Both rows':'Keep both rows','First row':'Keep the top row','Second row':'Keep the bottom row',
  'Overlay both':'Add the old beats','Overlay first':'Add the top beats','Overlay second':'Add the bottom beats','Start here':'Start with local beats'};
 const direct=src&&origin===i-1&&(warm.op==='Both rows'||(i===1&&warm.op==='Overlay both'))&&
  (i!==8||((warm.take^warm.mask)===(bit(4)|bit(10))&&(warm.mask&bit(10))&&!(warm.mask&bit(4))));
 txt(direct?handoffs[i]:op[warm.op],28,117,29,G);
 for(let r=0;r<2;r++){
  const y=177+66*r,z=439+66*r;
  txt(worlds[origin].axes[r],28,y+10,28,K,'left',161);
  txt(w.axes[r],28,z+10,28,K,'left',161);
  for(let j=0;j<6;j++){
   const k=bit(j+6*r),cx=240+81*j,was=!!(seed&k),base=!!(d.from&k);
   const active=!!(warm.mask&k),flipped=!!((warm.mask^warm.take)&k);
   box(cx-34,y-26,68,52,was?G:P,10);
   if(was)D(cx,y,10,W);
   box(cx-34,z-26,68,52,(u<.98?base:active)?K:P,10);
   if(was&&active&&!warm.op.toLowerCase().includes(r?'first':'second')){
    group(cx,mix(y,z,u),1,()=>{box(-34,-26,68,52,G,10);D(0,0,10,W)})
   }
   if(flipped&&v>0)group(cx,z,v,()=>{box(-34,-26,68,52,R,10);if(!active)D(0,0,10,W);else L(-10,0,10,0,W,5)})
  }
 }
 L(23,389,697,389,K,3);const px=mix(50,645,ease(x));
 person(px,387,14*pi*x,1,1,1,1.05);box(px+26,311,44,32,Y,5);
 for(let j=0;j<3;j++)D(px+35+12*j,327,3,K);
 large(360,593,count(cold.edits)+' alone   →   '+count(warm.edits)+' now',33);
 caption(warm.edits?'Orange shows what changed.':'The old timing works here too.',G)
}
function draw(){
 const clock=Math.min(5.999,t),j=Math.floor(clock);
 box(0,0,720,676,W);
 if(transfer)handoff(clock/6);
 else pictures[i]({...data,j,t:clock,f:clock-j});
 if(frame!==j){
  frame=j;
  buttons.forEach((el,k)=>el.classList.toggle('beat',!transfer&&k%6===j));
  $('time').setAttribute('aria-valuetext',transfer?'Handoff':'Beat '+(j+1)+' of 6')
 }
 $('time').value=Math.min(600,Math.round(t*100))
}
function loop(now){
 if(playing&&!document.hidden){
  t+=Math.max(0,Math.min(100,now-last))/(transfer?610:1340);
  draw();
  if(t>=(transfer?6.2:7)){
   if(transfer)startScene();
   else if(auto&&verified)advance();
   else{done=true;run(false)}
  }
 }
 last=now;requestAnimationFrame(loop)
}
function replay(){t=0;done=false;draw();run(true)}
function toggle(){if(done)replay();else run(!playing)}
$('time').oninput=e=>{run(false);t=Number(e.target.value)/100;done=false;draw()};
$('auto').onclick=()=>{setAuto(!auto);if(auto&&!playing){if(done)replay();else run(true)}};
$('try').onclick=()=>{
 if(transfer){replay();return}
 setAuto(false);change(m===d.warm.take?parseInt(variations[i][1],2):d.warm.take);run(true)
};
$('next').onclick=advance;$('pause').onclick=canvas.onclick=toggle;$('restart').onclick=replay;
$('pick').onchange=e=>jump(+e.target.value);
function target(){const n=Number(location.hash.slice(1));return Number.isInteger(n)&&n>=1&&n<=13?n-1:0}
window.addEventListener('hashchange',()=>jump(target()));
function mini(id,mask,compare=mask){
 return Agent.split(mask).map((s,r)=>'<div class="mini"><span>'+worlds[id].axes[r]+'</span>'+
 Array.from(s,(x,j)=>'<i title="Beat '+(j+1)+' · '+(x==='1'?'on':'off')+'" class="'+(x==='1'?'on ':'')+((mask^compare)&bit(6*r+j)?' fix':'')+'"></i>').join('')+'</div>').join('')
}
let resume=false;
function close(){resume=false;$('sheet').close()}
$('sheet').onclose=()=>{if(resume)run(true)};
$('close').onclick=()=>$('sheet').close();
function openSheet(end=false){
 resume=playing&&!end;run(false);if(end)done=true;
 const {warm,cold}=d,l=warm.lesson,rows=data.rows;
 $('heading').textContent=end?book.length+' tests remembered':number(i)+' · '+name(i);
 const groups=Agent.partition(rows).filter(g=>g.length>1).map(g=>g.map(k=>w.labels[k]).join(' = '));
 const log=book.map(o=>'<details><summary>'+number(o.world)+' · '+name(o.world)+'</summary>'+mini(o.world,o.mask)+'<p>'+worlds[o.world].lesson+'</p></details>').join('');
 const view='<strong>'+w.question+'</strong><p>'+w.how.replace('tick 2','beat 3')+'</p>'+
 (l?'<strong>From '+name(l.world)+'</strong>'+mini(l.world,l.mask)+'<p>'+warm.op+' · '+count(cold.edits)+' from scratch → '+count(warm.edits)+' after copying.</p>':'')+
 '<strong>Agent’s test in '+name(i)+'</strong>'+mini(i,warm.take,warm.mask)+
 '<small>Orange outlines mark edits to the starting pattern.</small>'+
 '<div class="flex"><button id="cold">Play without memory</button><button id="warm" class="primary">'+(l?'Replay handoff':'Play agent’s test')+'</button></div>'+
 '<strong>'+(!verified?'Tied · '+groups.join(', '):'All '+rows.length+' rules give different histories')+'</strong>'+
 '<table><thead><tr><th>Beat</th>'+ticks.map(k=>'<th>'+(k+1)+'</th>').join('')+'</tr></thead><tbody>'+
 rows.map((r,j)=>'<tr><th>'+w.labels[j]+'</th>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table>'+
 '<p>'+w.readout+'</p>'+(fix?'<strong>Repair · '+count(fix.edits)+'</strong>'+mini(i,fix.take,m):'<p>'+w.lesson+'</p>');
 $('detail').innerHTML=(end?'<p>Open a world to see the timing you carried through it.</p>':view)+
 (end?log:'<details><summary>Saved tests · '+book.length+' / 13</summary>'+log+'</details>')+
 '<details><summary>How the agent learns</summary><p>The agent searches 4,096 patterns for different predictions from every rule. It keeps one successful test per world in this tab. Reusing a row costs zero. Each switch it must change costs one. A tie goes to starting fresh. The agent borrows timing, then checks the new rules. Jumping ahead runs missing earlier tests in order.</p></details>'+
 '<div class="flex"><button id="clear">Clear memory & restart</button>'+(end?'<button class="primary" id="again">Play with memory</button>':'')+'</div>'+
 '<div class="links"><a href="live.html#'+number(i)+'">Experiment lab ↗</a><a href="'+w.slug+'.html">Original world ↗</a></div>';
 $('clear').onclick=()=>{close();book=[];save();setAuto(!shortPause);enter(0)};
 if(end)$('again').onclick=()=>{close();setAuto(true);enter(0,true)};
 else{
  $('cold').onclick=()=>{close();setAuto(false);transfer=null;change(cold.take);run(true)};
  $('warm').onclick=()=>{close();setAuto(false);transfer=historyStep;change(warm.take);run(true)}
 }
 $('sheet').showModal();$('sheet').scrollTop=0
}
$('lesson').onclick=$('agent').onclick=()=>openSheet();
setAuto(auto);jump(target(),playing);requestAnimationFrame(loop)
})();
