/* A small, dependency-free state machine and SVG renderer. Usable in a browser or Node. */
(function (root) {
  'use strict';
  const esc = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]));
  const ink='currentColor', signal='var(--signal,#bd472f)', blank='var(--ground,#f6f2e8)';
  const circle=(x,y,r,fill='none',stroke=ink,w=2,more='') => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+w+'" '+more+'/>';
  const path=(d,stroke=ink,w=2,fill='none',more='')=>'<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round" '+more+'/>';
  const rect=(x,y,w,h,fill='none',stroke=ink,sw=2)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>';
  const text=(x,y,s,anchor='start',size=11)=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" font-family="ui-monospace,monospace" font-size="'+size+'" fill="currentColor">'+esc(s)+'</text>';
  const dot=(x,y,r=5)=>circle(x,y,r,signal,ink,1.7);
  const dashed='stroke-dasharray="4 5"';
  function globe(x,y,r) {
    return circle(x,y,r)+path('M'+(x-r)+' '+y+'h'+2*r,ink,1)+path('M'+x+' '+(y-r)+'c'+(-r*.7)+' '+(r*.55)+' '+(-r*.7)+' '+(r*1.45)+' 0 '+2*r+'m0 '+(-2*r)+'c'+(r*.7)+' '+(r*.55)+' '+(r*.7)+' '+(r*1.45)+' 0 '+2*r,ink,1.3);
  }
  function hex(x,y,r,fill,open=false) {
    const pts=Array.from({length:6},(_,i)=>[x+r*Math.cos((60*i-90)*Math.PI/180),y+r*Math.sin((60*i-90)*Math.PI/180)]);
    return path('M'+pts.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L')+(open?'':'Z'),ink,2,fill,open?dashed:'');
  }
  const modes={
    evidence:'residue', reverse:'hinge', index:'address', facet:'admit', door:'cross', branch:'fork',
    translate:'carry', return:'repair', compare:'pair', register:'type', sequence:'cursor'
  };
  const variants={
    V024:'view',V037:'view',V052:'view',V096:'cross',V097:'closed',V100:'turn',V071:'closed',V088:'proposed',
    V015:'line',V032:'film',V058:'wedge',V047:'film-edge',V022:'cast',V069:'decision',V004:'road',V006:'house',
    V080:'triangle',V008:'strands',V065:'overlap',V085:'witness',V002:'long-return',V098:'code-return',V079:'code-return',
    V082:'sack',V059:'gravity',V099:'junction',V018:'family',V050:'specimen',V083:'provenance',V084:'provenance',
    V029:'globe',V044:'constellation',V093:'gallery',V061:'letter',V005:'letter',V001:'letter',V040:'runner',V090:'runner',V091:'vehicle',V013:'cloud',
    V060:'hillside',V089:'boat',V074:'invitation',V030:'crescent',V095:'pose',V063:'pose'
  };
  function initial(subject='item',address='A') {
    return {subject,address,side:0,crossings:0,members:6,view:0,orientation:0,revision:0,trace:0,cursor:0,selected:null,histories:[],matches:[],differences:[],observations:[],type:'source',log:[]};
  }
  function copy(s) {return JSON.parse(JSON.stringify(s));}
  function recipe(study) {return {source:study.id,subject:study.subject,operator:study.operator,variant:variants[study.id]||modes[study.operator]};}
  function run(r,step=3,prior) {
    const s=copy(prior||initial(r.subject,r.source)), v=r.variant||modes[r.operator], p=Number(step);
    if (!Object.hasOwn(modes,r.operator)||!Number.isInteger(p)||p<0||p>3) throw new Error('Unknown operation or step');
    const before=copy(s);
    if (p>0) {
      switch(r.operator) {
      case 'evidence': if(p>=2)s.trace+=1; break;
      case 'reverse': if(p===2)s.orientation=1-s.orientation; break;
      case 'index': s.selected=s.address; break;
      case 'facet': if(p>=2){if(v==='view')s.view=(s.view+1)%s.members;else s.members+=1;}break;
      case 'door':
        if(p>=2&&!['closed','turn','proposed'].includes(v)){s.crossings+=p===3?2:1;if(p===2)s.side=1-s.side;}break;
      case 'branch': s.histories=s.histories.concat([{origin:s.address,paths:['A','B'],chosen:p>=2?'B':null,condition:r.subject}]);break;
      case 'translate': if(p>=2)s.matches.push({entity:s.address,from:'source',to:'translation'});break;
      case 'return': if(p>=2)s.revision++;if(p>=1)s.observations.push({at:s.address,revision:before.revision,kind:'difference'});break;
      case 'compare': if(p>=3)s.differences.push({entity:s.address,criterion:r.subject,left:'A',right:'B'});break;
      case 'register': s.selected=s.address;if(p>=2)s.type=r.variant==='provenance'?'recorded':'registered';break;
      case 'sequence': s.cursor+=Math.min(2,p);s.observations.push({at:s.address,position:s.cursor,kind:'frame'});break;
      }
      s.log.push({operator:r.operator,source:r.source,object:s.address,step:p});
    }
    return s;
  }
  function stages(r,defaults){
    const special={
      closed:['Closed','Approach','Stopped','Withdraw'],turn:['Outside','At the jamb','Turn','Same side'],
      proposed:['Source still','Find gap','Inspect span','Crossing unverified'],view:['One subject','Locate a lens','Switch view','Count unchanged'],
      admit:['Existing field','Locate vacancy','Join one facet','Count members'],sack:['Shared baseline','Two histories','Sack crosses in B','Compare at one gate'],
      crescent:['Original rim','Axis located','Crescent reversed','Original rim'],
      'long-return':['Description','Construction check','Revise description','Different second run']
    };
    return special[r.variant]||defaults;
  }
  const summary={
    evidence:(s,p)=>p===0?'Input off · surface clear':p===1?'Input on · surface clear':p===2?'Input on · trace '+s.trace:'Input off · trace '+s.trace+' remains',
    reverse:(s,p)=>['Original orientation','Hinge located','Orientation reversed','Landmark restored'][p]+' · side '+s.orientation,
    index:(s,p)=>p?'Selected '+s.selected+['',' from row',' on world',' from point'][p]:'No selection',
    facet:(s,p,r)=>s.members+' members · '+(r.variant==='view'?'active lens '+(s.view+1):p>=2?'edge joined':p?'vacancy marked':'edge open'),
    door:(s,p,r)=>s.crossings+' crossings · '+(r.variant==='closed'?'door closed':r.variant==='turn'?'turned on same side':r.variant==='proposed'?'route pictured':s.side?'inside':'outside'),
    branch:(s,p)=>p===0?'One shared origin':p===1?'Two available paths':p===2?'Path B selected':'B recorded · A retained',
    translate:(s,p)=>p>=2?s.address+' linked across two media':p?'Feature marked at source':'Source identified',
    return:(s,p)=>p===0?'First run · revision '+s.revision:p===1?'Difference observed':p===2?'Instruction revised to r'+s.revision:'Second run uses r'+s.revision,
    compare:(s,p)=>['Two records','Criterion chosen','Landmarks aligned','Difference recorded'][p],
    register:(s,p)=>p?s.selected+' · '+s.type:'No active slot',
    sequence:(s,p)=>'Frame '+(s.cursor+1)+(p===3?' · order retained':'')
  };
  function actor(x,y,v){
    if(v==='wedge')return path('M'+(x-7)+' '+(y+6)+'l14 -6 -14 -6Z',ink,1.6,signal);
    if(v==='film')return rect(x-5,y-5,10,10,signal);
    return circle(x,y-5,4,signal)+path('M'+x+' '+y+'v10m0 -6 -5 4m5 0 5 4',ink,2.1);
  }
  function makeGlyph(kind,x,y,size=1){
    let shape;
    if(kind==='letter')shape=path('M-9 -14v28h20',ink,6);
    else if(kind==='vehicle')shape=path('M-18 7v-10l8 -8h12l7 8h9v10Z')+circle(-10,8,4,blank)+circle(10,8,4,blank);
    else if(kind==='runner')shape=actor(0,-3,'person');
    else if(kind==='cloud')shape=path('M-20 6Q-25 -4 -15 -8Q-9 -24 4 -11Q17 -15 20 -3Q31 12 14 12H-14Q-24 12 -20 6Z');
    else shape=rect(-14,-12,28,24)+path('M-9 6l7 -8 6 5 5 -7',ink,1.5);
    return '<g transform="translate('+x+' '+y+') scale('+size+')">'+shape+'</g>';
  }
  function diagram(r,p,prior) {
    const state=run(r,p,prior),v=r.variant||modes[r.operator],a=ink,s=signal,b=blank;
    const base=prior||initial(r.subject,r.source);
    let out='';
    switch(r.operator){
    case 'evidence': {
      const film=v==='film-edge',cast=v==='cast',road=v==='road';
      out=circle(116,64,50)+ (film?rect(76,55,78,18)+[0,1,2,3,4].map(i=>rect(80+i*14,59,6,8)).join(''):cast?path('M71 54h31q13 20 27 0h31',a,4):road?path('M67 77q37 -37 100 -18',a,4):path('M67 72l45 -27 50 22M78 67v23m75 -24v24',a,3));
      if(p===1||p===2)out+=cast?rect(106,29+(p===2?13:0),20,13,s):[0,1,2,3,4].map((i)=>path('M'+(84+i*14)+' '+(30+Math.abs(i-2)*3)+'l-3 9',s,2.5)).join('');
      if(p>=2)out+=path('M107 87q9 -6 18 -1q10 7 -9 7q-12 0 -9 -6Z',a,1.5,s)+(p===2?path('M117 62v11',s,2,'none',dashed):''); break;}
    case 'reverse':{
      const flip=p===2;out+=globe(68,66,32)+globe(165,66,32)+path('M111 26l10 9v61l-10 9Z',a,1.5,p===1?s:b);
      out+=(v==='crescent'?path('M'+(flip?153:56)+' 41q-11 25 0 52q-26 -26 0 -52Z',a,1,s):dot(flip?174:59,55,6));
      out+=circle(flip?59:174,55,6,'none',a,1.3,dashed);break;}
    case 'index': {
      out+=[0,1,2,3].map(i=>path('M18 '+(36+i*17)+'h'+(i===1?57:45),a,i===1&&p?4:1.5)).join('');
      out+=v==='constellation'?path('M139 80l17 -46 36 37 -43 23 7 -60',a,1.5):v==='gallery'?rect(136,34,62,57)+path('M137 55h60m-31 -20v54',a,1.5):globe(166,65,37);
      out+=circle(178,53,4,p>=2?s:b,a,1.5);
      if(p)out+=path('M79 53H174',s,p===3?3:2,'none',p===1?dashed:'')+dot(p===2?178:79,53,4);break;}
    case 'facet': {
      const pos=[[111,60],[111,30],[137,45],[137,75],[111,90],[85,75],[85,45]];
      pos.forEach(([x,y],i)=>{const target=i===2, eye=v==='view';out+=hex(x,y,17.3,eye?(i===(p>=2?2:0)?s:b):(target&&p>=2?s:b),!eye&&target&&p<2);if(eye){out+=circle(x,y,6.3,b,a,1);out+=dot(x+(i%3-1)*2.1,y+(i%2?1:-1)*1.5,i===(p>=2?2:0)?2.9:1.7);}});
      if(p===1)out+=path('M185 29l-31 12m7 -7 -7 7 10 1',s,2);break;}
    case 'door': {
      const closed=v==='closed', turn=v==='turn',proposed=v==='proposed';
      if(v==='film')out+=path('M16 33h197v58H16Z',a,2)+[21,47,75,149,175,202].map(x=>rect(x,37,5,5)+rect(x,81,5,5)).join('');
      if(v==='line')out+=path('M12 72h85m38 0h82',a,2);
      out+=path('M96 95V30h39v65',a,3)+path('M96 30l'+(closed?'39 0v65h-39':'13 -8v66l-13 7')+'Z',a,2,closed?s:b)+path('M21 97h188',a,1);
      const crossed=p===2&&!closed&&!turn&&!proposed;
      const x=closed||turn||proposed?[54,87,87,75][p]:[54,91,164,54][p];
      out+=actor(x,80,turn&&p>=2?'wedge':v);
      if(p>0)out+=path('M48 108h'+(crossed||(!closed&&!turn&&!proposed&&p===3)?112:37),s,2,'none',dashed);break;}
    case 'branch':{
      out+=path('M30 66h56l54 -32h65M86 66l54 32h65',a,2)+circle(32,66,5,b)+circle(199,34,6,b)+rect(193,92,12,12,b);
      if(p>=1)out+=dot(86,66);if(p>=2)out+=path('M87 66l53 32h56',s,4)+dot(198,98);
      if(v==='sack'){out+=path('M159 22v25m0 36v28',a,2,'none',dashed)+rect(144,26,10,10,b);out+=rect(p>=2?172:144,91,10,10,s);}
      if(p===3)out+=circle(199,34,10,'none',a,1,dashed);break;}
    case 'translate':{
      out+=rect(21,33,62,61)+rect(149,33,62,61)+makeGlyph(v,52,64,.91);
      out+=path('M94 63h43m-9 -6 9 6 -9 6',a,2);
      if(p>0)out+=dot(64,75,3.5);
      if(p>=2){out+=v==='letter'?path('M161 81V48l11 -8v33h23l-7 8Z',a,2,b):v==='runner'?makeGlyph(v,180,66,1.5):v==='cloud'?[0,1,2].map(i=>rect(164+i*12,66-i*6,12,12)).join(''):makeGlyph(v,179,64,.84);out+=dot(191,75,3.5);}
      if(p===3)out+=path('M64 82v19h127V82',s,1.7,'none',dashed);break;}
    case 'return':{
      out+=rect(19,42,44,38)+rect(96,42,43,38)+rect(179,42,39,38)+path('M64 61h30m-7 -5 7 5 -7 5m53 -5h37m-7 -5 7 5 -7 5',a,2);
      out+=text(41,66,'r'+(p>=2?state.revision:base.revision),'middle',13)+path(p===3?'M103 64l9 -8 8 8 12 -10':'M103 68l9 -9 8 9 12 -3',a,2);
      if(p>=1)out+=dot(198,60);
      if(v==='long-return'&&p>=1)out+=path('M195 38V22h-77v16m-5 -5 5 5 5 -5',a,1.8,'none',dashed);
      if(p>=2)out+=path('M198 82v22H41V84m-6 7 6 -7 6 7',s,2.8);
      if(p===3)out+=path('M102 71l9 -9 8 9 13 -3',a,1,'none',dashed);
      break;}
    case 'compare':{
      if(v==='triangle')out+=path('M53 92l62 -64 65 64Z',a,2)+[ [53,92],[115,28],[180,92] ].map(([x,y],i)=>circle(x,y,11,b)+text(x,y+4,'ABC'[i],'middle',12)).join('')+(p?path('M62 85l47 -49',s,4):'');
      else if(v==='strands'||v==='overlap')out+=v==='overlap'?circle(94,66,35)+circle(138,66,35,p>=2?'none':'none',p>=2?s:a):path('M18 41C95 41 150 92 213 92M18 92C92 92 147 41 213 41',a,3);
      else out+=rect(21,34,78,61)+rect(133,34,78,61)+path('M30 82l20 -29 13 13 24 -20m55 36 20 -29 14 5 23 -12',a,2.2);
      if(p>=1)out+=path('M15 66h200',s,1.5,'none',dashed);
      if(p>=3)out+=dot(v==='triangle'?80:177,v==='triangle'?64:58,4);break;}
    case 'register':{
      const cols=v==='specimen'?6:v==='family'?8:4,rows=v==='specimen'?5:v==='family'?6:3;
      const dx=162/cols,dy=74/rows,selected=cols+Math.floor(cols/2);
      for(let i=0;i<cols*rows;i++){
        const x=31+(i%cols)*dx,y=23+Math.floor(i/cols)*dy,sel=i===selected&&p>0;
        if(v==='specimen')out+=circle(x+dx*.4,y+dy*.35,dy*.3,sel?s:b,a,sel?2.5:1.1);
        else out+=rect(x,y,dx*.67,dy*.64,sel?s:b,a,sel?2.5:1);
        if(sel){out+=circle(x+dx*.34,y+dy*.3,2,a,a,1);if(p===2)out+=path('M'+(x+2)+' '+(y+dy*.56)+'l'+(dx*.43)+' '+(-dy*.43),a,1.5);}
      }
      if(p===3)out+=path('M134 68v29h45',s,1.7)+text(181,100,String(selected+1).padStart(2,'0'));break;}
    case 'sequence':{
      for(let i=0;i<3;i++){const x=18+i*68,sel=i===Math.min(p,2);out+=rect(x,36,60,54,'none',sel?s:a,sel?3:1.5);
        if(v==='boat')out+=path('M'+(x+5)+' 74q14 -8 25 0t25 0M'+(x+12+i*3)+' 64h22l-5 5h-13Zm10 -2v-15l10 15Z',a,1.5);
        else if(v==='pose')out+=actor(x+18+i*8,63,'person');
        else out+=path('M'+(x+2)+' 78q18 '+(-11+i*2)+' 31 -9t25 -4',a,1.7)+circle(x+16+i*8,52,5,sel?s:b);}
      break;}
    }
    return '<g data-operation="'+esc(r.operator)+'" data-step="'+p+'">'+out+'</g>';
  }
  function svg(r,p=0,prior,animate=false,colors={}) {
    const fg=colors.ink||'#1b211d', bg=colors.ground||'#f6f3e9',accent=colors.signal||'#b44831';
    const valid=c=>/^#[a-fA-F0-9]{6}$/.test(c);
    if(![fg,bg,accent].every(valid))throw new Error('Use six-digit hex colors');
    const drawing=animate?Array.from({length:4},(_,i)=>'<g opacity="'+(i===0?1:0)+'">'+markedDiagram(r,i,prior)+'<animate attributeName="opacity" values="'+Array.from({length:5},(_,j)=>j%4===i?'1':'0').join(';')+'" keyTimes="0;0.25;0.5;0.75;1" calcMode="discrete" dur="4s" repeatCount="indefinite"/></g>').join(''):markedDiagram(r,p,prior);
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 232 128" role="img" aria-label="'+esc(r.subject+' · '+r.operator)+'" color="'+fg+'" style="--ground:'+bg+';--signal:'+accent+'"><title>'+esc(r.subject)+'</title>'+drawing+'</svg>';
  }
  function markSvg(mark,neutral=false,palette={}){
    const native=root.IOW_DATA?.critics[mark.id]?.paint?.signal||'#b44831';
    const colors=neutral?['currentColor','currentColor']:['var(--mark-ink,'+(palette.ink||'currentColor')+')','var(--mark-signal,'+(palette.signal||native)+')'];
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -3 198 198"'+(neutral?' aria-hidden="true"':' role="img" aria-label="'+esc(mark.name)+'"')+'>'+mark.paths.map((d,i)=>d?'<path fill="'+colors[i]+'" fill-rule="evenodd" d="'+d+'"/>':'').join('')+'</svg>';
  }
  function motion(mark,op,p) {
    const c=ink, sig=signal;
    const art=markSvg(mark).replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
    const small=(cx,cy,z=1)=>'<g transform="translate('+cx+' '+cy+') scale('+z+') translate(-96 -96)">'+art+'</g>';
    const main=small(96,96,.82);
    switch(op){
    case 'reverse':return '<g transform="translate(96 96) scale('+[1,.16,-1,1][p]+' 1) translate(-96 -96)">'+main+'</g>'+path('M96 8v176',sig,1,'none',dashed);
    case 'door':return main+path('M26 151h140',c,1,'none',dashed)+actor([33,81,151,33][p],143,'person');
    case 'index':return main+path('M3 18h40l51 65',c,p?2:1,'none',p?'':dashed)+circle(p===1||p===3?36:94,p===1||p===3?18:83,4,p?sig:blank);
    case 'facet':return main+(p>=1?hex(149,42,16,p>=2?sig:'none',p===1):'');
    case 'branch':return small(53,96,.42)+path('M94 96l27 -35h32M94 96l27 34h32',c,2)+(p>=2?small(161,131,.21):'')+(p===3?small(161,61,.21):'');
    case 'translate':return small(46,99,.4)+path('M91 96h25m-5 -4 5 4 -5 4',c,2)+(p>=2?small(154,95,.39):'')+(p===3?path('M43 145h111',sig,2,'none',dashed):'');
    case 'return':return small(96,84,p===3?.59:.73)+path('M151 119q14 30 -41 37H51v-18m-6 6 6 -6 6 6',p>=2?sig:c,p>=2?3:1)+(p===3?rect(70,121,55,5,sig,c,1):'');
    case 'compare':return small(49,96,.45)+small(144,p>=2?96:81,.45)+(p?path('M5 113h181',sig,2,'none',dashed):'');
    case 'sequence':return [0,1,2].map((i)=>rect(7+i*61,68,56,60,'none',i===Math.min(p,2)?sig:c,i===Math.min(p,2)?3:1)+small(35+i*61,99,.24)).join('');
    case 'evidence':return main+(p===1||p===2?dot(97,p===1?34:94):'')+(p>=2?path('M62 166q33 8 69 0',sig,5):'');
    default:return main+(p?path('M10 45V14h30M152 14h30v31M182 150v31h-30M40 181H10v-31',p===2?sig:c,3):'');
    }
  }
  function markMotionSvg(mark,op,p=0,animate=false,palette={}) {
    const native=root.IOW_DATA?.critics[mark.id]?.paint?.signal||'#b44831';
    const fg=palette.ink||'#19201b',bg=palette.ground||'#f6f3e9',accent=palette.signal||native;
    const frame=i=>motion(mark,op,i);
    const art=animate?Array.from({length:4},(_,i)=>'<g opacity="'+(i===0?1:0)+'">'+frame(i)+'<animate attributeName="opacity" values="'+Array.from({length:5},(_,j)=>j%4===i?'1':'0').join(';')+'" keyTimes="0;0.25;0.5;0.75;1" calcMode="discrete" dur="4s" repeatCount="indefinite"/></g>').join(''):frame(p);
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192" role="img" aria-label="'+esc(mark.name+' · '+op)+'" color="'+fg+'" style="--ground:'+bg+';--signal:'+accent+';--mark-ink:'+fg+';--mark-signal:'+accent+'"><title>'+esc(mark.name)+'</title>'+art+'</svg>';
  }
  function markedDiagram(r,p,prior){
    let parts=diagram(r,p,prior);
    if(!r.glyph)return parts;
    const mark=(root.IOW_MARKS||[]).find(i=>i.id===r.glyph);
    if(!mark)return parts;
    const pts={evidence:[[70,27],[78,36],[115,81],[115,88]], reverse:[[61,54],[111,48],[173,54],[61,54]],index:[[32,44],[71,53],[178,53],[71,53]],facet:[[112,60],[143,38],[137,46],[137,46]],door:[[52,79],[89,79],[164,79],[52,79]],branch:[[34,66],[86,66],[157,98],[196,98]],translate:[[53,62],[59,65],[175,65],[179,65]],return:[[42,58],[196,58],[43,57],[116,57]],compare:[[51,63],[60,60],[173,62],[177,59]],register:[[56,36],[132,61],[132,61],[132,61]],sequence:[[49,66],[115,66],[177,66],[177,66]]};
    let [x,y]=pts[r.operator][p];
    if(r.operator==='door'&&['closed','turn','proposed'].includes(r.variant))x=[52,86,86,75][p];
    return parts+'<g aria-hidden="true" transform="translate('+x+' '+y+')"><circle r="11" fill="'+blank+'" stroke="'+ink+'"/><g transform="scale(.085) translate(-96 -96)">'+markSvg(mark).replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'')+'</g></g>';
  }
  function portable(svg,palette={}){
    const colors={ink:palette.ink||'#19201b',ground:palette.ground||'#f5f2ea',signal:palette.signal||'#b44831'};
    const token={'--mark-ink':colors.ink,'--mark-signal':colors.signal,'--ground':colors.ground,'--signal':colors.signal};
    return svg.replace(/var\((--[a-z-]+),([^)]*)\)/g,(_,k,fallback)=>token[k]||fallback).replaceAll('currentColor',colors.ink);
  }
  function compose(recipes,prior){return recipes.reduce((s,r)=>run(r,3,s),prior||initial(recipes[0]?.subject,recipes[0]?.source));}
  const api={initial,run,recipe,diagram,markedDiagram,svg,markSvg,motion,markMotionSvg,compose,summary,stages,modes,variants,portable,esc};
  root.IOW=api;if(typeof module!=='undefined')module.exports=api;
})(globalThis);
