/* Source reductions. A paper mark is traced; a still is described by its spatial landmarks. */
(function(root){
  const E=root.IOW,colors={ink:'#17211b',signal:'#bd472f',paper:'#f5f2e9'};
  const {ink,signal,paper}=colors, esc=E.esc;
  const path=(d,c=ink,w=2,fill='none',dash='')=>'<path fill="'+fill+'" stroke="'+c+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round" '+(dash?'stroke-dasharray="4 4"':'')+' d="'+d+'"/>';
  const box=(x,y,w,h,fill='none')=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'" stroke="'+ink+'" stroke-width="1.7"/>';
  const circ=(x,y,r,fill='none')=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" stroke="'+ink+'" stroke-width="1.5" fill="'+fill+'"/>';
  const txt=(x,y,t,z=11,c=ink)=>'<text x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+z+'" font-family="monospace">'+esc(t)+'</text>';
  const arrow=(x,y,u,v,dashed=false)=>{
    const a=Math.atan2(v-y,u-x),p=(l,b)=>[(u-l*Math.cos(a+b)).toFixed(1),(v-l*Math.sin(a+b)).toFixed(1)].join(' ');
    return path('M'+x+' '+y+'L'+u+' '+v,ink,1.7,'none',dashed)+path('M'+p(7,.55)+'L'+u+' '+v+'L'+p(7,-.55),ink,1.7);
  };
  const cyc=(names,shortcut=false)=>{
    const n=names.length, coords=names.map((s,i)=>[146+86*Math.cos(i*2*Math.PI/n-Math.PI/2),49+30*Math.sin(i*2*Math.PI/n-Math.PI/2)]);
    return coords.map(([x,y],i)=>{const [a,b]=coords[(i+1)%n];return arrow(x+(a-x)*.27,y+(b-y)*.27,a+(x-a)*.26,b+(y-b)*.26);}).join('')+(shortcut?arrow(...coords[n-1],...coords[1],true):'')+coords.map(([x,y],i)=>circ(x,y,6,i===n-1?signal:paper)+txt(x+8,y+2,names[i],8)).join('');
  };
  const room=(x=80,y=10)=>path('M'+x+' '+(y+68)+'v-60h69v60m-69 -60 17 -7v60l-17 7',ink,2.5);
  const body=(x,y,turn=false)=>circ(x,y-17,4,signal)+path('M'+x+' '+(y-12)+'v12l-6 13m6 -13 8 11m-8 -19 '+(turn?'10 -5':'-7 7'),ink,2.5);
  const peaks=(x,y,w,h)=>path('M'+x+' '+(y+h)+'l'+w*.3+' '+(-h*.8)+' '+w*.2+' '+h*.4+' '+w*.2+' '+(-h*.6)+' '+w*.3+' '+h,ink,1.9);
  const sail=(x,y)=>path('M'+x+' '+y+'h29l-9 6h-13Zm13 -2v-22l12 20Z',ink,1.6);
  const car=(x,y)=>path('M'+x+' '+y+'v-8h7l5 -7h15l6 7h6v8Z',ink,1.6)+circ(x+8,y+1,3,signal)+circ(x+31,y+1,3,signal);
  const film=(x,y,w,h)=>box(x,y,w,h)+Array.from({length:7},(_,i)=>box(x+3+i*(w-7)/7,y+3,3,4,ink)+box(x+3+i*(w-7)/7,y+h-7,3,4,ink)).join('');
  const grid=(x,y,cols,rows,dx=14,dy=11,sel=-1)=>Array.from({length:cols*rows},(_,i)=>box(x+(i%cols)*dx,y+Math.floor(i/cols)*dy,dx-3,dy-3,i===sel?signal:'none')).join('');
  const tag=(x,y,t)=>box(x,y,70,16)+txt(x+4,y+11,t,8);
  const pair=(a,b)=>box(29,14,97,66)+box(158,14,97,66)+a+b+path('M142 20v54',signal,1,'none',true);
  const layers=(x,y,labels)=>labels.map((s,i)=>tag(x,y+i*22,s)).join('');
  const column=(words)=>words.map((w,i)=>tag(21+93*i,37,w)).join('')+arrow(92,45,110,45)+arrow(185,45,203,45);
  const notes=(type)=>type==='compare'?tag(22,16,'INTENT')+tag(193,16,'HISTORY')+tag(107,68,'COMPARE')+arrow(61,34,117,63)+arrow(220,34,163,63):column(type);
  const variants={
    V002:()=>cyc(['describe','construct','manifest','discover','reinvent'],true)+path('M69 54Q20 4 118 11',signal,2,'none',true),
    V003:()=>cyc(['word','process','world','experience','return','apparatus']),
    V004:()=>peaks(34,32,213,40)+path('M30 80L233 12',signal,2.3)+body(167,60)+[0,1,2,3].map(i=>path('M'+(58+i*14)+' 21l-7 14',ink,1.7)).join(''),
    V005:()=>txt(30,65,'L',58,signal)+arrow(76,51,124,30)+arrow(75,51,125,71)+film(140,12,65,28)+peaks(137,55,78,25)+body(231,53),
    V006:()=>path('M22 74q48 -45 91 -19')+arrow(92,53,165,53)+room(184,17)+path('M43 18l-8 17m28 -17 -8 17m27 -17 -8 17',signal,2),
    V007:()=>[0,1,2,3].map((i)=>box(26+i*59,22,55,49)).join('')+path('M21 14v66h32',signal,4)+room(38,24).replaceAll('60','35')+film(152,27,35,30)+grid(212,32,2,2),
    V008:()=>path('M21 21C111 15 150 84 260 73M21 73C103 80 154 15 260 21',ink,2.8)+path('M25 47q42 -49 90 0t91 0t54 0',signal,2),
    V010:()=>[0,1,2,3,4].map(i=>path('M30 '+(24+12*i)+'h'+(70+i*8),ink,1.4)).join('')+path('M96 46l10 -8 9 8 15 -5m62 38V36m0 14 -22 -13m22 4 19 -15',signal,2.5)+peaks(147,39,98,37),
    V013:()=>path('M23 51q-4 -12 10 -14q7 -22 24 -9q20 -9 24 11q15 9 -4 16Z')+[0,1,2].map(i=>arrow(87,45+i*5,165,27+i*18)).join('')+grid(178,24,4,4,16,13,9),
    V014:()=>Array.from({length:11},(_,i)=>path('M'+(33+i*22)+' 13q'+((i-5)*-2)+' 35 0 65',ink,1)).join('')+[0,1,2,3,4].map(i=>path('M30 '+(18+i*15)+'q100 '+(15-i*3)+' 225 0',i===4?signal:ink,i===4?3:1)).join(''),
    V015:()=>path('M20 49h92q15 -1 19 -17h23v37h-23q-4 -18 -19 -20m42 0h105',ink,2.6)+body(141,51),
    V025:()=>path('M18 26h72m-72 44h72m103 -44h56m-56 44h56',ink,3)+circ(140,47,38)+path('M107 55l29 -19 35 14m-16 2v12',ink,3)+path('M119 23l-4 8m14 -11 -5 9m34 34q5 8 -2 9q-7 0 2 -9Z',signal,2),
    V028:()=>box(29,10,225,73,ink)+box(128,27,16,36,signal)+path('M113 71q24 -6 47 0q-22 6 -47 0Z',paper,1),
    V029:()=>[0,1,2,3].map(i=>path('M28 '+(25+i*15)+'h84',ink,i===1?2.5:1)).join('')+circ(192,49,36)+path('M192 13q-35 35 0 72q35 -36 0 -72m-35 35h70',ink,1)+path('M105 40h96',signal,2)+circ(201,40,4,signal),
    V031:()=>circ(79,48,34,ink)+circ(208,48,34)+path('M136 11l12 12v52l-12 10Z',ink,2,signal)+circ(71,35,5,paper)+circ(216,35,5,ink),
    V035:()=>cyc(['imagine','build','interpret','act','observe','describe'],true)+arrow(192,65,265,83,true),
    V037:()=>film(21,25,54,43)+arrow(77,47,107,47)+path('M137 69V26m0 17 -17 -10m17 7 20 -15')+grid(163,22,2,3,12,12)+[0,1,2,3,4].map((i)=>circ(228+12*Math.cos(i*1.25),47+10*Math.sin(i*1.25),10,i===0?signal:'none')).join(''),
    V039:()=>circ(134,48,40)+film(105,24,34,19)+grid(108,52,3,2,9,8)+tag(156,33,'version')+tag(156,54,'code'),
    V040:()=>film(21,17,77,58)+body(59,53)+arrow(102,47,145,47)+box(151,18,53,57)+body(177,52)+layers(213,18,['frame','run','render']),
    V044:()=>[0,1,2,3,4,5].map((i)=>{const x=137+78*Math.cos(i*Math.PI/3),y=46+28*Math.sin(i*Math.PI/3);return circ(x,y,4,i%2?signal:paper)+path('M'+x+' '+y+'l13 -8 12 7',ink,1);}).join('')+circ(137,46,9),
    V045:()=>notes('compare')+path('M141 85Q260 94 261 48V32',signal,2.2,'none',true),
    V046:()=>box(44,12,197,69,ink)+path('M117 48q24 -17 48 0q-24 20 -48 0Z',paper,2)+txt(95,54,'SECONDS',15,paper),
    V047:()=>film(43,17,203,60)+path('M51 65q96 -30 181 -37',signal,8),
    V048:()=>path('M33 78h47V61h27V44h31V30h30',ink,3)+circ(201,26,12,signal)+path('M89 83l51 -43 69 43',ink,1.2),
    V049:()=>[35,28,19,10,3].map((r,i)=>circ(143,48,r,i===4?signal:'none')).join(''),
    V054:()=>tag(13,36,'describe')+tag(108,13,'video')+tag(108,61,'code')+tag(201,36,'world')+arrow(83,41,106,23)+arrow(83,49,106,67)+arrow(179,22,207,37)+arrow(179,69,207,54),
    V061:()=>txt(24,54,'WORDS',23)+txt(126,55,'L',34,signal)+txt(166,54,'WORLDS',23),
    V062:()=>['appearance','rule','evidence'].map((x,i)=>txt(26,25+i*25,x)+path('M112 '+(21+i*25)+'h130',i===1?signal:ink,2)+circ(153,21+i*25,3)).join(''),
    V063:()=>path('M25 67h230',ink,2,'none',true)+[0,1,2,3].map(i=>body(55+i*52,53-i%2*9,i%2)).join(''),
    V064:()=>cyc(['describe','imagine','construct','enact','observe'],true)+arrow(90,67,197,35,true),
    V065:()=>circ(106,48,39)+circ(169,48,39)+txt(132,54,'?',18,signal),
    V075:()=>film(49,13,190,68)+txt(96,53,'KINOAUTOMAT',15,signal),
    V076:()=>['studio','production','distribution','partner'].map((t,i)=>txt(19+i*66,27,t,8)+grid(19+i*66,39,2,2,15,14,i%2)).join(''),
    V077:()=>[0,1,2,3].map(i=>{const x=31+(i%2)*132,y=13+Math.floor(i/2)*42;return box(x,y,42,26)+box(x+48,y,42,26)+circ(x+14,y+16,4)+circ(x+63+i*2,y+16,4,signal);}).join(''),
    V078:()=>pair(txt(43,41,'TEXT',14)+peaks(38,51,73,23),txt(166,41,'RUN',14)+peaks(167,51,75,23)),
    V079:()=>column(['intent','greybox','render'])+path('M166 56v24H53V55',signal,2.2)+path('M257 56v31H140',ink,1,'none',true),
    V080:()=>path('M56 73l83 -57 87 57Z',ink,2)+txt(38,86,'A')+txt(138,12,'B')+txt(230,85,'C')+circ(99,43,5,signal),
    V081:()=>column(['hypothesis','run','compare'])+path('M54 59v20h183',signal,1.7,'none',true),
    V082:()=>pair(path('M90 24v50')+box(61,52,14,16,signal),path('M216 24v50')+box(226,52,14,16,signal)),
    V083:()=>layers(45,14,['vision','neurocast','recast'])+film(156,22,77,52),
    V084:()=>layers(45,14,['greycast','playcast','montage'])+grid(155,27,3,3,23,16,4),
    V085:()=>box(41,8,204,78)+box(54,15,176,65)+path('M141 20v49',ink,2)+box(96,48,14,17,signal)+box(178,48,14,17,signal),
    V086:()=>column(['imagine','build','compare']),
    V087:()=>pair(room(45,14),room(178,14)+path('M165 73l61 -54',signal,1)),
    V088:()=>pair(peaks(32,31,91,43),peaks(162,31,93,43)+path('M176 53h58',signal,4)),
    V089:()=>pair(sail(60,56)+path('M34 67q18 -11 36 0t44 0'),sail(193,52)+path('M163 66q21 -9 44 0t43 0',signal,1.7)),
    V090:()=>pair(box(66,32,14,33,signal)+path('M34 73l52 -30'),body(204,50)+path('M163 73l52 -30')),
    V091:()=>pair(box(65,40,21,18,signal)+path('M35 69h83'),car(186,58)+path('M166 69h82')),
    V092:()=>pair(grid(40,37,3,2,21,17,0)+path('M34 33h86'),peaks(165,35,85,34)+path('M164 33h87',signal,1)),
    V093:()=>grid(60,16,3,2,52,31,0)+txt(65,34,'$',10)+txt(117,34,'$',10),
    V094:()=>[0,1,2].map(i=>{const y=15+i*24;return box(65,y,62,19)+box(151,y,62,19)+arrow(128,y+9,149,y+9);}).join(''),
    V095:()=>path('M134 12l-4 70m12 -70 5 70',ink,3)+body(103,54,true)+path('M92 38l-19 -3',signal,2),
    V096:()=>room(115,15)+body(143,53)+path('M78 79h98',signal,1.5,'none',true),
    V097:()=>room(115,15)+box(117,23,64,60)+circ(168,54,2,signal),
    V098:()=>box(16,13,119,68)+box(148,13,121,68)+path('M28 27h69l21 20 -42 17H40v-19',signal,2,'none',true)+path('M161 26h72m-72 12h94m-94 12h67m-67 12h90',ink,1.4),
    V099:()=>path('M28 80l80 -28 52 -29m-52 29 121 20',ink,4)+car(67,64),
    V100:()=>room(115,15)+body(107,53,true)+path('M98 37q-10 -6 -17 0',signal,1.6)
  };
  const cards=['is|up to you','because everything|that happens…','but|choose wisely','movie will show|the consequences','and when|you decide','would you|help her?','a|choice','where you can decide|the outcome','Imagine|a movie'];
  const selected={V001:[0,2,8],V012:[0,3,5],V018:[0,8,16,24,32,40],V023:[0,8,16,24,32],V024:[0,1,4],V026:[0,2,6],V033:[1,12,20,24],V034:[0,4,11,16],V038:[0,3,4,7],V041:[0,10,20,30,40,50],V042:[1,2,6,7],V050:[0,7,14,21,28],V051:[0,3,6],V052:[0,2,5],V053:[0,4,13],V055:[0,4,8,13],V056:[0,2,3,5],V057:[0,2,5,8],V058:[0,1],V059:[0,3,5,7]};
  function svg(study,marks){
    const id=study.id,n=Number(id.slice(1));let content;
    if(n>=66&&n<=74){const [a,b]=cards[n-66].split('|');content=box(8,17,134,60)+box(142,17,134,60,ink)+txt(15,51,a,a.length>14?9:13)+txt(150,51,b,b.length>12?10:13,paper);}
    else if(variants[id])content=variants[id]();
    else{
      const own=id==='V018'?marks.filter(m=>m.id[0]==='m'):marks.filter(m=>m.source===id);
      const subset=(selected[id]||[0,2,4,7]).filter(i=>i<own.length).map(i=>own[i]);
      if(!subset.length)throw Error('Missing source geometry '+id);
      const size=Math.min(77,247/subset.length);
      content=subset.map((m,i)=>'<g transform="translate('+(142-(subset.length*size)/2+i*size)+' '+(46-size/2)+') scale('+size/192+')">'+m.paths.map((d,j)=>d?'<path d="'+d+'" fill="'+(j?signal:ink)+'" fill-rule="evenodd"/>':'').join('')+'</g>').join('');
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 284 96" role="img" aria-label="'+esc(study.cue)+'"><title>'+esc(id+' · '+study.title)+'</title><desc>'+esc(study.cue)+'</desc>'+content+'</svg>';
  }
  root.IOW_REDUCTIONS={svg};
})(globalThis);
