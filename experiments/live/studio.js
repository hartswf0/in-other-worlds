'use strict';
const $=s=>document.getElementById(s),num=i=>String(i+1).padStart(2,'0');
const count=(n,w)=>n+' '+w+(n===1?'':'s');
const key='iow:live:v1';
let book=[],local=true,worker=null,index,world,pattern,plan,applied=null,compared=null,course=null;
const ready=new Set(),loading=new Map();
try{
 const stored=JSON.parse(localStorage.getItem(key)||'[]');
 if(Array.isArray(stored))for(const x of stored.slice(-13))if(Agent.verify(x))book=Agent.learn(book,x.world,x.mask);
}catch{local=false}
function save(){
 try{localStorage.setItem(key,JSON.stringify(book))}catch{local=false}
 $('book').textContent='Memory · '+book.length;
}
function catalogLoaded(i,result){
 Agent.install(i,result);ready.add(i);
 const t=loading.get(i);loading.delete(i);if(t)t.resolve();
}
function fallback(i){setTimeout(()=>catalogLoaded(i,Agent.catalog(i)),20)}
try{
 worker=new Worker('live/search.js');
 worker.onmessage=e=>catalogLoaded(e.data.id,e.data.result);
 worker.onerror=()=>{worker.terminate();worker=null;for(const i of loading.keys())fallback(i)};
}catch{}
function prepare(i){
 if(ready.has(i))return Promise.resolve();
 if(loading.has(i))return loading.get(i).promise;
 let resolve;const promise=new Promise(r=>resolve=r);
 loading.set(i,{promise,resolve});if(worker)worker.postMessage(i);else fallback(i);return promise;
}
const arrow='<path d="M9 14H36M28 6L36 14L28 22"/>';
const door=v=>'<path d="M12 26V2H34V26Z" fill="#282e27"/>'+(v==='Open'?'<path fill="#fff" stroke="none" d="M15 25V4H31V25Z"/><path fill="currentColor" d="M13 3L23 8V23L13 26Z"/><circle cx="20" cy="15" r="1" fill="white" stroke="none"/>':'<path fill="#d0bd9b" stroke="none" d="M15 25V5H31V25Z"/><circle cx="28" cy="15" r="1"/>');
function icon(i,v){
 const pos=['Open','Pass','Back','Mark','Match','Drain','Paid','Recall','Dry'].includes(v)||v.endsWith('%')&&parseInt(v)>0;
 let shape='',big=false;
 const dot=(x,y,r=2)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="currentColor"/>';
 if(i===0||i===11){shape=door(v);big=true}
 if(i===1)shape=v==='—'?'<path d="M17 14H29"/>':v==='Pass'?arrow+'<path d="M7 23H39"/>':'<path d="M6 20Q10 15 15 20T24 20T33 20T42 20M8 11H38M14 7V16M32 7V16"/>';
 if(i===2)shape='<ellipse cx="23" cy="22" rx="16" ry="3"/>'+(pos?'<path d="M36 18C42 2 9 2 11 13L6 9M11 13L17 9"/>'+dot(35,17):dot(23,17));
 if(i===3)shape='<path d="M5 23H41"/>'+(pos?'<path d="M12 23V13C12 -1 34 -1 34 13V23"/>':'');
 if(i===4)shape=v==='Clash'?'<path d="M13 5L33 24M33 5L13 24"/>':pos?'<path d="M5 5L23 14L5 23M23 14H41"/>':'<path d="M5 8H41M5 20H41"/>';
 if(i===5){const h=.22*parseInt(v);shape='<rect x="13" y="3" width="20" height="22" stroke-dasharray="2 3"/><rect x="13" y="'+(25-h)+'" width="20" height="'+h+'" fill="currentColor"/>'}
 if(i===6){const [n,c]=v.split(' / ').map(Number);shape=range(12).map(j=>'<rect x="'+(5+j*3)+'" y="19" width="2.5" height="5" stroke="none" fill="currentColor" opacity="'+(j<n?1:.14)+'"/>').join('')+'<rect x="5" y="5" width="'+Math.min(36,c*3)+'" height="9" stroke="none" fill="currentColor"/>'}
 if(i===7)shape=v==='Drain'?'<path d="M10 8H36M10 14H36M10 20H36M13 5V23M33 5V23"/>':'<path d="M10 22V11L23 3L36 11V22ZM19 22V15H26V22"/>'+(v==='Flood'?'<path stroke="#1262aa" stroke-width="4" d="M4 17Q8 12 13 17T22 17T31 17T40 17"/>':'');
 if(i===8)shape=v==='Denied'?'<path d="M14 5L32 23M14 23L32 5"/>':v==='Paid'?'<path d="M8 14L19 23L37 5"/>':'<path d="M7 10V23H39V10M15 4H31V16H15Z"/>';
 if(i===9)shape=v[0]==='B'?'<path d="M4 20H42"/>'+dot(4+3.8*Number(v.slice(1)),14,3):v==='Hidden'?'<path stroke-dasharray="3 4" d="M4 20H42"/>':v==='Recall'?'<circle cx="30.6" cy="14" r="6" stroke-dasharray="2 2"/>':v==='Caught'?'<rect x="16" y="6" width="14" height="15"/>'+dot(23,14):'<circle cx="23" cy="14" r="10"/><path d="M23 6V14L29 18"/>';
 if(i===10)shape='<path d="M3 13H12V23M43 13H34V23M15 22Q19 18 23 22T31 22"/>'+(pos?'<path d="M10 13Q23 0 36 13M12 13H34"/>':'');
 if(i===12)shape=dot(23,5)+dot(9,22)+dot(37,22)+(pos?'<path d="M23 5L9 22M23 5L37 22"/>':'<path stroke-dasharray="2 4" d="M23 5L9 22M23 5L37 22"/>');
 return '<div class="cell '+(pos?'pos ':['Flood','Caught','Denied','Clash'].includes(v)?'alert ':'')+(big?'big':'')+'" title="'+v+'" aria-label="'+v+'"><svg aria-hidden="true" viewBox="0 0 46 28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+shape+'</svg>'+(big?'':'<span class="'+(v.length>5?'long':'')+'">'+v+'</span>')+'</div>';
}
function mini(take,i,from,src){
 return Agent.split(take).map((r,j)=>'<div class="mini"><b>'+worlds[i].axes[j]+'</b>'+Array.from(r,(v,k)=>{
  const bit=1<<(11-j*6-k);
  return '<i class="'+(+v?'active ':'')+(((take^src)&bit)?'new':((from^src)&bit)?'borrow':'')+'"></i>'
 }).join('')+'</div>').join('')
}
function receipt(i,m){
 const tr=Agent.trace(i,m),w=worlds[i];
 return '<table><thead><tr><th>Rule</th>'+ticks.map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+tr.map((r,j)=>'<tr><th>'+w.labels[j]+'</th>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
}
function transferText(d){
 const l=d.warm.lesson;
 if(!l)return d.cold.edits?'The fresh design needs '+count(d.cold.edits,'edit')+'. No saved take reduced that cost.':'The current switches already separate the rules.';
 const from=worlds[l.world],to=worlds[d.world],w=d.warm;
 const rows=w.op.includes('first')||w.op==='First row'?[0]:w.op.includes('second')||w.op==='Second row'?[1]:[0,1];
 const changed=rows.filter(r=>Agent.split(d.from)[r]!==Agent.split(w.mask)[r]);
 return from.short+' → '+to.short+'. '+changed.map(r=>from.axes[r]+' becomes '+to.axes[r]+' ('+Agent.split(l.mask)[r]+').').join(' ')+' '+(w.op.startsWith('Overlay')?'Add the active ticks to the local inputs. ':'')+(w.edits?'The borrowed pattern still needs '+count(w.edits,'edit')+'.':'The borrowed pattern works as it stands.');
}
function showCompare(){
 if(!plan)return;
 const d=plan,w=d.warm,l=w.lesson;
 $('tag').textContent=l?'TRANSFER FROM '+num(l.world)+' / '+worlds[l.world].short:'AGENT / 4,096 TESTS';
 $('headline').textContent=l?count(d.saved,'edit')+' saved.':w.edits?count(w.edits,'edit')+' will do.':'The rules separate.';
 $('diagnosis').textContent=l?transferText(d):w.edits?count(w.ties,'solution')+' at minimum distance. '+w.successful.toLocaleString('en-US')+' of the 4,096 possible performances separate every rule.'+(book.length?' No stored pattern reduces the edits.':''):'Each candidate leaves a different six-tick trace. Carry the two input rows to another world.';
 function card(a,title,action){
  return '<button class="take '+(pattern===a.take?'used':'')+'" data-select="'+action+'"><div class="line"><span>'+title+'</span><span>'+count(a.edits,'edit')+'</span></div>'+mini(a.take,index,d.from,a.mask)+'<small>'+Agent.split(a.take).join(' / ')+' · '+(pattern===a.take?'on stage':'try it')+'</small></button>';
 }
 $('compare').innerHTML=card(d.cold,'From scratch','cold')+(l?card(w,'With memory','warm'):'')+
  (l?'<div class="line">'+(w.edits?'<button class="link" data-select="raw">Try before repairs</button>':'')+'<button class="link" data-select="source">See source test</button></div>':'')+
  '<div class="legend">Orange edges mark new edits.'+(l?' Green marks reused inputs.':'')+'</div>';
}
function paint(){
 const tr=Agent.trace(index,pattern),p=Agent.partition(tr),good=p.length===tr.length;
 const flash=applied&&applied.take===pattern?applied:null;
 $('origin').textContent=compared?'CHAIN RUN / WORLD '+num(index):flash?.lesson?'CARRIED FROM '+worlds[flash.lesson.world].short.toUpperCase():pattern===Agent.base(index)?'OPENING TAKE':flash?'AGENT TAKE':'YOUR TAKE';
 $('switches').innerHTML=Agent.split(pattern).map((bits,j)=>'<div class="grid"><strong>'+world.axes[j]+'</strong>'+Array.from(bits,(v,t)=>{
  const k=6*j+t,b=1<<(11-k);
  const cls=flash&&((flash.mask^pattern)&b)?'change':flash&&((flash.mask^plan.from)&b)?'borrow':'';
  return '<button class="bit '+cls+'" data-bit="'+k+'" aria-pressed="'+!!Number(v)+'" aria-label="'+world.axes[j]+', tick '+t+'">'+v+'</button>'
 }).join('')+'</div>').join('');
 $('outputs').innerHTML=tr.map((r,j)=>'<div class="grid"><strong>'+world.labels[j]+'</strong>'+r.map(v=>icon(index,v)).join('')+'</div>').join('');
 $('score').className=good?'good':'';
 $('score').textContent=p.length+' / '+tr.length+' distinct traces';
 $('solve').disabled=!plan;
 $('solve').textContent=!plan?'Searching…':good?'Another test':'Design test';
 $('carry').className='carry'+(good?' ready':'');
 $('carry').disabled=!good;
 $('carry').textContent=index===12?'Save & review':'Carry to '+worlds[index+1].short+' →';
 const tie=p.find(x=>x.length>1);
 $('note').textContent=good?(flash?.lesson?count(plan.saved,'edit')+' saved by reusing '+worlds[flash.lesson.world].short+'. ':'')+world.lesson:tie.map(j=>world.labels[j]).join(' + ')+' still agree. Change a switch or ask the agent.';
 $('table').innerHTML=receipt(index,pattern);
 $('insight').textContent=good?critical(index,pattern):'The agent searches for a single take that makes every row different. Each newly flipped switch costs one edit.';
 if(plan)showCompare()
}
function critical(i,take){
 const w=worlds[i],flips=Agent.sensitivity(i,take);
 if(!flips.length)return 'No single switch is essential here. Every one-switch variation still separates the rules.';
 const {j,pair}=flips[0];
 const bit=Agent.bits(take)[j],name=w.axes[Math.floor(j/6)];
 return count(flips.length,'essential switch')+'. Flip '+name+' at tick '+j%6+' from '+bit+' to '+(1-bit)+' and '+pair.map(x=>w.labels[x]).join(' and ')+' agree again.';
}
let request=0,altCursor=0;
async function analyze(from,auto=false){
 const token=++request,here=index;altCursor=0;
 plan=null;applied=null;pattern=from;
 $('tag').textContent='LIVE SEARCH';$('headline').textContent='Testing 4,096 inputs…';
 $('diagnosis').textContent='Counting distinguishable traces.';$('compare').innerHTML='';
 paint();
 await prepare(here);
 if(token!==request)return;
 plan=Agent.design(here,from,book);
 if(auto){applied=plan.warm;pattern=applied.take}
 paint();
}
function load(i,auto=false,demo=null){
 index=i;world=worlds[i];compared=demo;
 $('world').value=i;if($('original'))$('original').href=world.slug+'.html';else $('film').href='play.html#'+String(i+1).padStart(2,'0');$('file').href=world.slug+'.html';
 $('title').textContent=world.title;$('question').textContent=world.question;
 $('hint').textContent=world.how;$('reading').textContent=world.readout;
 $('models').textContent='Six ticks numbered 0–5. A 1 activates the input for that tick. Green marks a positive reading. The table below contains every observation.';
 $('rules').open=false;
 history.replaceState(null,'','#'+num(i));
 if(demo){request++;plan=demo;applied=plan.warm;pattern=applied.take;paint()}else analyze(Agent.base(i),auto);
 window.scrollTo(0,0);
}
$('world').innerHTML=worlds.map((w,i)=>'<option value="'+i+'">'+num(i)+' · '+w.title+'</option>').join('');
$('ticks').innerHTML='<div>TICK</div>'+ticks.map(x=>'<span>'+x+'</span>').join('');
$('world').onchange=e=>load(+e.target.value);
$('switches').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 const j=+b.dataset.bit;compared=null;analyze(pattern^(1<<(11-j)));
 $('switches').querySelectorAll('button')[j].focus({preventScroll:true});
};
$('reset').onclick=()=>{compared=null;analyze(Agent.base(index))};
$('solve').onclick=()=>{
 if(!plan)return;
 if(Agent.verify({world:index,mask:pattern})){
  const alternatives=Agent.alternative(index,pattern);
  const start=pattern;pattern=alternatives[(altCursor++)%alternatives.length];compared=null;
  plan=Agent.design(index,start,[]);applied={take:pattern,mask:start,lesson:null};
  paint();
  $('origin').textContent='ALTERNATIVE / '+count(Agent.different(start,pattern),'EDIT');
  $('tag').textContent='NEAREST DIFFERENT TAKE';
  $('headline').textContent=count(alternatives.length,'alternative')+'.';
  $('diagnosis').textContent='This is a different separating test at minimum distance from the previous one. Select Another test to explore a neighbour.';
  $('compare').innerHTML='<button class="take" data-select="cold">Restore the previous test'+mini(start,index,start,start)+'</button>';
 }
 else{applied=plan.warm;pattern=applied.take;paint()}
};
$('compare').onclick=e=>{
 const b=e.target.closest('[data-select]');if(!b||!plan)return;
 const k=b.dataset.select;
 if(k==='source'){const l=plan.warm.lesson;return sourceView(l)}
 if(k==='raw'){applied={...plan.warm,take:plan.warm.mask}}else applied=plan[k];
 pattern=applied.take;paint();window.scrollTo(0,0)
};
$('carry').onclick=()=>{
 book=Agent.learn(book,index,pattern);save();
 if(index===12)openBook();else load(index+1,true);
};
function panel(title,html){
 $('sheetTitle').textContent=title;$('content').innerHTML=html;
 if(!$('sheet').open)$('sheet').showModal();
 $('sheet').scrollTop=0;
}
$('close').onclick=()=>$('sheet').close();
function sourceView(l){
 panel(num(l.world)+' · '+worlds[l.world].title,
  '<p>'+worlds[l.world].question+'</p>'+mini(l.mask,l.world,l.mask,l.mask)+
  '<p class="number">'+Agent.split(l.mask).join(' / ')+'</p>'+receipt(l.world,l.mask)+
  '<p>'+worlds[l.world].lesson+'</p><p>'+critical(l.world,l.mask)+'</p><p>'+worlds[l.world].readout+'</p>')
}
function openBook(){
 panel('Agent memory','<p>'+book.length+' of 13 worlds have taught the agent a test. '+(local?'Saved in this browser.':'Stored for this session only.')+'</p>'+
  (book.length?book.map(l=>'<button class="take" data-show="'+l.world+'"><div class="line"><span>'+num(l.world)+' · '+worlds[l.world].title+'</span><span>↗</span></div>'+mini(l.mask,l.world,l.mask,l.mask)+'<small>'+Agent.split(l.mask).join(' / ')+'</small></button>').join(''):'<p>Separate all the rows and carry the test forward. You can also run the whole workshop and keep its lessons.</p>')+
  '<div class="tabs"><button data-action="course">Run the chain</button>'+(book.length?'<button data-action="download">Export LEGOS</button><button class="warn" data-action="forget">Clear memory</button>':'')+'</div>');
}
$('book').onclick=openBook;
function method(){
 panel('How the agent learns',
 '<p><b>Change a performance.</b> Two rows of six switches define 4,096 possible performances. Each starts at the same local state. Some ticks make independent comparisons. Others accumulate history. The notes under each world explain the difference.</p>'+
 '<p><b>Separate the rules.</b> The agent runs every take through the predictions, compares whole traces and chooses the fewest switch flips that will distinguish as many rules as possible. Equal scores favour fewer active switches, then changes later in the rows.</p>'+
 '<p><b>Save an example.</b> A test that separates all rows can enter memory. The agent keeps one verified take per world. On a new world it can replace a row, copy both rows or overlay the active switches. It searches for the smallest repair from those starting points. Ties prefer a fresh test, then the most recently taught world.</p>'+
 '<p><b>Compare like with like.</b> Cost counts new individual edits. Copying a stored pattern costs zero edits but still needs a replay. The experiment measures reuse within these 13 constructed models. It does not establish general intelligence or time saved on a computer.</p>'+
 '<p>The published model code supplies each original rule. Competing interpretations and the two-switch controls were added for this lab. The agent is a local, deterministic search with example memory. Only inputs transfer. A learned rule is never forced onto a new world.</p>'+
 '<p><a href="live/worlds.js">Input mappings and rivals</a> · <a href="live/agent.js">Planner</a> · <a href="live/models.js">Source models</a></p>')
}
$('method').onclick=method;
function ledger(){
 const total=k=>course.steps.reduce((s,d)=>s+d[k].edits,0);
 const gained=course.steps.filter(d=>d.saved>0).length;
 panel('The 13-world run',
  '<p class="large">'+total('cold')+' → '+total('warm')+' edits</p><p>Starting with an empty memory, reuse reduced the edits in '+gained+' worlds. Each run still compares all 4,096 inputs. A copied pattern costs zero new edits.</p><p>Tap any row to replay its design and compare the inputs. This run is separate from your memory until you keep it.</p>'+
  '<div class="ledger head"><span>World</span><span>From</span><span>Solo</span><span>Reuse</span></div>'+
  course.steps.map((d,i)=>'<button class="ledger" data-replay="'+i+'"><span>'+num(i)+' '+worlds[i].short+'</span><span>'+(d.warm.lesson?worlds[d.warm.lesson.world].short:'—')+'</span><span>'+d.cold.edits+'</span><span>'+d.warm.edits+'</span></button>').join('')+
  '<div class="tabs"><button class="primary" data-action="keep">Keep new lessons</button><button data-action="exportcourse">Export LEGOS</button></div><p class="small">Keeping lessons fills empty slots. Your existing tests stay intact.</p>')
}
let running=false;
async function runCourse(){
 if(course)return ledger();
 if(running)return;
 running=true;
 try{
  panel('Running 13 worlds','<p id="progress" aria-live="polite">Starting with an empty memory…</p>');
  for(const i of range(13)){
   if(!$('sheet').open||!$('progress'))return;
   $('progress').textContent=num(i)+' / 13 · '+worlds[i].title;
   await prepare(i);
   await new Promise(r=>setTimeout(r,28))
  }
  course=Agent.course();if($('sheet').open&&$('progress'))ledger();
 }finally{running=false}
}
$('tour').onclick=runCourse;
function download(list,steps){
 const scenes=list.map((l,i)=>{
  const w=worlds[l.world],d=steps?.[i],id='world_'+num(l.world);
  return {id,title:w.title,question:w.question,source:w.slug+'.html',axes:w.axes,inputs:Agent.split(l.mask),
   evidence:Agent.trace(l.world,l.mask).map((trace,j)=>({rule:w.labels[j],trace})),
   essentialSwitches:Agent.sensitivity(l.world,l.mask).map(x=>({input:w.axes[Math.floor(x.j/6)],tick:x.j%6,tied_if_flipped:x.pair.map(j=>w.labels[j])})),
   roles:{chance:'No random draw. Fixed inputs and rules.',memory:w.lesson,consequence:w.readout},
   comparison:d?{fresh:Agent.split(d.cold.take),borrowed:Agent.split(d.warm.mask),final:Agent.split(d.warm.take),operation:d.warm.op,edits_without:d.cold.edits,edits_with:d.warm.edits}:null,
   relations:d?.warm.lesson?['[inherits_test_from] <'+id+'> -> <world_'+num(d.warm.lesson.world)+'>']:[]};
 });
 const payload={title:'In Other Worlds',mode:steps?'independent chain':'saved examples',cost:'Fresh switch flips. Copying rows is free.',scenes};
 const a=document.createElement('a');a.download='in-other-worlds-legos.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
$('content').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 if(b.dataset.replay!=null){const i=+b.dataset.replay;$('sheet').close();load(i,false,course.steps[i]);return}
 if(b.dataset.show!=null)return sourceView(book.find(l=>l.world===+b.dataset.show));
 switch(b.dataset.action){
  case 'course':runCourse();break;
  case 'forget':panel('Clear this memory?','<p>Remove all your saved tests from this browser?</p><div class="tabs"><button data-action="cancel">Keep them</button><button data-action="clear" class="warn">Clear saved tests</button></div>');break;
  case 'cancel':openBook();break;
  case 'clear':book=[];save();$('sheet').close();load(index);break;
  case 'keep':book=[...course.book.filter(l=>!book.some(a=>a.world===l.world)),...book];save();load(index);openBook();break;
  case 'download':download(book);break;
  case 'exportcourse':download(course.book,course.steps);break;
 }
};
function locationIndex(){const i=Number(location.hash.slice(1))-1;return Number.isInteger(i)&&worlds[i]?i:0}
window.addEventListener('hashchange',()=>load(locationIndex()));
save();load(locationIndex());
