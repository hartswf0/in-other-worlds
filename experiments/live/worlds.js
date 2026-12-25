// A take has six simultaneous pairs of binary inputs. All predictors start fresh.
// Strings are observable readings. The planner compares exactly what the grid encodes.
const range=n=>Array.from({length:n},(_,i)=>i);
const ticks=range(6);
const worlds=[];
function registerWorld(slug,title,short,question,axes,initial,labels,how,readout,lesson,simulate) {
 const model=models[worlds.length];
 worlds.push({slug,title,short,question,axes,initial,labels,how,readout,lesson,
   run:(a,b)=>simulate(model,a,b)});
}
registerWorld('operative-equivalence','Same film. Different worlds.','Doors',
 'Can one performance reveal what opens the door?',
 ['Press','Near'],'001000001111',['Timer','Latch','Presence'],
 'Press the switch or stand near the door. The timer opens at tick 2. The latch remembers a press. Presence checks only this instant.',
 'A green doorway is open. A solid door is closed. All three rules come from the original experiment.',
 'A click can outlive the visitor. Separate the moment of contact from its aftermath.',
 (m,press,near)=>m.rules.map(r=>m.trace(r,{press,near}).map(v=>v?'Open':'Shut')));

registerWorld('rain','The rain has stopped','Rain',
 'When can a walker start crossing?',
 ['Rain','Try'],'111000000001',['Sky','Flood','Ground'],
 'Set the weather, then send a fresh walker on each Try. Water accumulates across ticks. Walkers are independent so an earlier crossing cannot block a later attempt.',
 'Flood is the source rule. It requires clear weather and a flood level at most 0.30. Sky checks only rain. Ground waits for wetness at most 0.15. A dash means no attempt.',
 'The sky, road and ground can disagree. Try again after the weather changes.',
 (m,a,b)=>{
   let s=m.init();const rows=[[],[],[]];
   for(const i of ticks){
    s=m.step(s,{rain:!!a[i],send:!!b[i]});
    const pass=[!s.raining,!s.refused,!s.raining&&s.wet<=.15];
    pass.forEach((v,j)=>rows[j].push(b[i]?(v?'Pass':'Wait'):'—'));
    s.walker=null;
   }
   return rows;
 });

registerWorld('crossed-out-branch','The crossed-out branch','Pool',
 'Can a stone bring the walker back?',
 ['Ledge','Stone'],'000000000000',['Any ripple','In water','Any entry'],
 'Each tick takes a fresh route. Keep Ledge off for the stairs. A stone can be dropped only on the ledge.',
 'In water follows the original return event. The other two rules predict a return from any ripple or any entry.',
 'A stone can reproduce the ripple without returning the walker. Match an effect and change its cause.',
 (m,a,b)=>{
   const rows=[[],[],[]];
   for(const i of ticks){
    const e=m.run({enter:true,fork:a[i]?'ledge':'stairs',stone:!!b[i]});
    ['ripples','return','enter'].forEach((id,j)=>rows[j].push(e.some(v=>v.id===id)?'Back':'Away'));
   }
   return rows;
 });

registerWorld('crossing-rule','The crossing rule','Arches',
 'Does an arch count the same inside and alongside another?',
 ['Wrap','Add'],'000000000000',['Parity','Rewrite','Any arch'],
 'Start with one arch. Wrap encloses the entire expression. Add appends an empty arch. When both are on, wrap first. The expression carries forward.',
 'Rewrite applies the published cancellation and condensation rules. Parity keeps an odd count. Any arch checks for a nonempty input.',
 'Equal counts can give different answers. Test a change in arrangement while keeping the parts.',
 (m,a,b)=>{
   let s='()';const rows=[[],[],[]];
   for(const i of ticks){
    if(a[i])s='('+s+')';if(b[i])s+='()';
    [s.length%4!==0,m.reduce(s).result==='()',s.length>0].forEach((v,j)=>rows[j].push(v?'Mark':'Blank'));
   }return rows;
 });

registerWorld('forking-histories','Six histories','Histories',
 'Is silence about a camera the same as denying it?',
 ['Omit','Deny'],'000000000000',['Assume no','Copy eye','Leave open'],
 'Compare the eye and walker branches each tick. Initially both affirm a camera. Omit clears the walker’s claim. Deny sets it to false and overrides Omit.',
 'Each row calls the published comparison with a different treatment of missing data. Leave open keeps the unknown value. A match merges, an open pair can coexist and a clash cannot.',
 'A missing value can keep a possibility alive. Try removing a premise before replacing it.',
 (m,a,b)=>{
   const [eye,walker]=[m.START[1],m.START[5]];
   return [0,1,null].map(v=>ticks.map(i=>{
    const t=walker.slice();t[3]=b[i]?0:a[i]?v:1;
    return ({merged:'Match',incompatible:'Clash',compatible:'Open'})[m.relate(eye,t).kind];
   }));
 });

registerWorld('open-the-line','Open the line','Viewpoint',
 'Can the doorway disappear while the opening stays fixed?',
 ['Widen','High eye'],'000000000000',['Low eye','Viewer','Any gap'],
 'Start closed. Each Widen adds 0.16 to the opening, capped at 1. High eye raises the observer for that tick.',
 'Viewer reads the original visible fraction from the chosen height. Low eye ignores height. Any gap predicts a fully visible door as soon as a gap exists. Values are rounded to whole percentages.',
 'Changing who can see a door may change the answer even if the door holds still.',
 (m,a,b)=>{
  let aperture=0;const rows=[[],[],[]];
  for(const i of ticks){
   aperture=Math.min(1,aperture+.16*a[i]);
   [m.visible(aperture,0),m.visible(aperture,b[i]),Number(aperture>0)].forEach((v,j)=>rows[j].push(Math.round(100*v)+'%'));
  }return rows;
 });

registerWorld('cloud-and-blocks','Cloud and blocks','Coupling',
 'Does each medium change the other?',
 ['To blocks','To cloud'],'000000000000',['Separate','To blocks','To cloud','Both ways'],
 'Each switch admits a signal in one direction for one tick. Both media keep evolving. The four configurations enable neither link, one link or both.',
 'Each tile reports lit blocks above total cloud density rounded to tenths. Both update rules come from the source. Each reads the other’s previous state.',
 'One dependency can hide another. Open and close the two directions independently.',
 (m,a,b)=>[0,1,2,3].map(mask=>{
  let c=m.cloud0(),d=m.blocks0();
  return ticks.map(i=>{
   const cfg={c2b:(mask&1)&&a[i],b2c:(mask&2)&&b[i]};
   [c,d]=[m.stepCloud(c,d,cfg),m.stepBlocks(d,c,cfg)];
   return d.reduce((s,x)=>s+x,0)+' / '+c.reduce((s,x)=>s+x,0).toFixed(1);
  });
 }));

registerWorld('two-arrows','Two arrows','Inheritance',
 'Was one world patched or did the workshop change?',
 ['Rain','See drain'],'000000000000',['Workshop','Local fix','Always dry'],
 'Build a fresh second world each tick. Rain sets its weather. See drain switches the reading from flooding to inherited drainage.',
 'Workshop and Local fix run the original trial. Always dry is a rival world with no drain that never floods. A dry day can conceal missing drainage.',
 'To test an inherited repair, inspect a newly built world and expose it to the original stress.',
 (m,a,b)=>['apparatus','world','rival'].map(mode=>ticks.map(i=>{
  const o=m.trial({mode:mode==='rival'?'world':mode,w2rain:!!a[i]});
  return b[i]?(o.w2drain?'Drain':'None'):(mode!=='rival'&&o.w2floods?'Flood':'Dry');
 })));

registerWorld('eight-deeds','Eight deeds','Foundry',
 'Which acts earn a consequence?',
 ['Words','Claim'],'000000000000',['Declared','Cast only','Completed'],
 'A tick advances the next valid physical deed, or the next spoken deed with Words on. Claim asks for a consequence instead of advancing. Physical steps make a mould, fill it, then release. Speech supposes, declares, then acts.',
 'Completed runs the source ledger. Declared credits speech one step early. Cast only ignores enacted speech. Each claim consumes one credit when available. The two routes can be interleaved.',
 'An enabling act and a completed act differ. Ask for the result on both sides of that boundary.',
 (m,a,b)=>{
   let s=m.init(),early=0,physical=0;const rows=[[],[],[]];
   for(const i of ticks){
    if(!b[i]){
     const act=a[i]?(s.declared?'worddeed':s.fictions?'performative':'fiction'):(!s.mold?'mold':!s.filled?'impression':'castoff');
     s=m.perform(s,act).state;
     const label={mold:'Mould',impression:'Fill',castoff:'Cast',fiction:'Idea',performative:'Bind',worddeed:'Act'}[act];
     rows.forEach(r=>r.push(label));
    }else{
     const r=m.perform(s,'consequence');
     const credits=[s.casts+s.declared+s.deeds>early,s.casts>physical,r.ok];
     if(credits[0])early++;if(credits[1])physical++;s=r.state;
     credits.forEach((v,j)=>rows[j].push(v?'Paid':'Denied'));
    }
   }return rows;
 });

registerWorld('six-forces','Six forces','Forces',
 'Can the same walk expose six different rules?',
 ['Right','Left'],'000000000000',['Attraction','Pursuit','Sight','Knowledge','Countdown','Loop'],
 'A starts at 2, B at 7. Each tick moves A one place. Both on or both off means wait. Catch, persistent knowledge and deviation are enabled.',
 'The source runs all six forces. Read B’s position, whether A is caught, hidden B, a remembered B or the countdown. A memory is visible here only when it outlives sight.',
 'Walk close, then retreat. The same location can carry different knowledge on the second visit.',
 (m,a,b)=>Object.keys(m.FORCES).map(k=>{
   let s=m.init();
   return ticks.map(i=>{
    s=m.step(k,s,a[i]-b[i],{catch:true,persist:true,deviate:true});
    if(k==='anticipation')return 'T−'+s.timer;
    if(s.caught)return 'Caught';
    if(!s.vis)return s.knows?'Recall':'Hidden';
    return 'B'+s.b;
   });
 }));

registerWorld('land-decides','The land decides','River',
 'Does building a bridge make the far bank reachable?',
 ['Bridge','Path'],'000000000000',['Bridge','Joined','Dry only'],
 'Start with the path at the bank. Place a bridge, then lay path over it. Turn both on to undo the last accepted deed. Neither means wait.',
 'Joined tests the source reach rule. Bridge allows bare decks. Dry only requires a vanished river. The river stays in place. Rejected moves leave the map unchanged.',
 'An object can exist before it works. Compare placing the bridge with joining the path.',
 (m,a,b)=>{
  let s=m.init();const stack=[],rows=[[],[],[]];
  for(const i of ticks){
   if(a[i]&&b[i]){if(stack.length)s=stack.pop()(s)}
   else if(a[i]||b[i]){
    const op=m.PROPOSALS[a[i]?4:3].op;
    if(!m.check(s,op,{terrain:false})){const r=m.apply(s,op);s=r.state;stack.push(r.inverse)}
   }
   [!!s.things['4,3'],m.reach(s),!s.water.length].forEach((v,j)=>rows[j].push(v?'Pass':'Stop'));
  }return rows;
 });

registerWorld('speech-acts','Four ways to say it','Speech',
 'Who can turn a sentence into an open door?',
 ['Propose','Accept'],'000000000000',['Instant','Keeper','Report'],
 'Use the same sentence, “The door is open.” Neither switch reports it. Propose queues it. Accept grants the oldest request. Both switches suppose it in a separate branch.',
 'Read the live door only. Keeper uses the original pending queue and approval. Instant treats proposals as authorized commands. Report treats proposals as descriptions. Suppositions never alter the live door.',
 'A sentence can wait in a queue. Its effect depends on who can move it into the world.',
 (m,a,b)=>['command','propose','report'].map(verb=>{
  const c={world:m.init(),hyp:null,pending:[],auth:true};
  return ticks.map(i=>{
   if(b[i]&&!a[i]){if(c.pending.length)m.answer(c,0,true)}
   else m.perform(c,a[i]?(b[i]?'suppose':verb):'report',m.SENTENCES[0]);
   return c.world.door==='open'?'Open':'Shut';
  });
 }));

registerWorld('three-versions','Three versions','Versions',
 'Which version of the tree can answer each question?',
 ['Layers','Colour'],'000000000000',['Division','Overlap','Cut band 3'],
 'On each tick choose a question. Neither checks all contacts. Layers checks above and below. Colour checks shared colours. Both checks the number of things.',
 'The three source versions are compared with the original tree. A match means that the answer to this particular question survived the translation.',
 'A version can preserve every object yet drop a connection. Ask what the next person must recover.',
 (m,a,b)=>{
  const qs=Object.keys(m.QUESTIONS);
  return [m.divide(),m.compose(),m.remove(3)].map(v=>ticks.map(i=>{
   const q=a[i]+2*b[i];
   return (q===3?v.things.length===m.SOURCE.things.length:m.adequate(qs[q],v))?'Match':'Lost';
  }));
 });
