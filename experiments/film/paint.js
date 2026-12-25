const $=s=>document.getElementById(s),canvas=$('film'),c=canvas.getContext('2d');
const K='#142923',W='#faf6e9',R='#ce3b17',O='#ff6125',G='#00674f',Y='#ffbe2e',B='#237db1',P='#dfdfca';
const ease=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
function L(x,y,X,Z,k=K,w=3){c.beginPath();c.moveTo(x,y);c.lineTo(X,Z);c.strokeStyle=k;c.lineWidth=w;c.lineCap='round';c.stroke()}
function box(x,y,w,h,k,r=0){c.fillStyle=k;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function D(x,y,r,k,h=r){c.beginPath();c.ellipse(x,y,r,h,0,0,Math.PI*2);c.fillStyle=k;c.fill()}
function poly(p,k){c.fillStyle=k;c.beginPath();p.forEach(([x,y])=>c.lineTo(x,y));c.closePath();c.fill()}
function txt(s,x,y,z,k=K,align='left',w=660){
 c.textAlign=align;c.textBaseline='alphabetic';c.fillStyle=k;c.font='700 '+z+'px Inter, Arial, sans-serif';
 c.fillText(s,x,y,w)
}
function person(x,y,phase,walk,arm,dir=1,z=1){
 c.save();c.translate(x,y);c.scale(z*dir,z);
 const h=walk*Math.sin(phase),bob=3*walk*Math.abs(Math.sin(phase));
 D(0,1,27,'#15282022',4);
 for(let k of [-1,1]){
  let foot=k*7+k*13*h,heel=-4-8*walk*Math.max(0,k*Math.cos(phase)),knee=k*6+5*h*k+5*walk;
  L(k*5,-32-bob,knee,-19,K,8);L(knee,-19,foot,heel,K,8);L(foot-1,heel,foot+7,heel,K,8)
 }
 c.translate(0,-bob);
 L(-8,-50,-12+10*h,-33,K,8);
 poly([[-12,-59],[6,-60],[16,-29],[-18,-29]],O);
 box(-14,-57,23,23,O,9);box(-19,-34,35,7,O,3);box(-17,-53,5,16,R,2);
 D(-2,-70,16,K);D(4,-70,11,'#f5bd80',12);D(14,-69,3,'#f5bd80');D(9,-72,2,K);
 poly([[-18,-76],[-14,-88],[6,-89],[14,-76]],Y);box(-22,-79,42,6,Y,3);
 L(-9,-57,8,-57,R,5);
 const ax=9-12*h+27*arm,ay=-34-20*arm;
 L(4,-51,ax,ay,R,9);D(ax+2,ay,5,K);c.restore()
}
function door(x,y,o){
 c.save();c.translate(x,y);
 poly([[-50,0],[51,0],[78,11],[-23,11]],P);
 box(-51,-157,102,158,K,3);box(-46,-152,92,152,'#b2d8c2');
 c.save();c.beginPath();c.rect(-44,-150,88,148);c.clip();D(-17,-118,17,Y);
 poly([[-48,-72],[-22,-95],[20,-65],[48,-100],[48,0],[-48,0]],'#61ae86');
 poly([[-47,-46],[12,-86],[52,-67],[52,0],[-47,0]],G);
 poly([[0,-63],[-27,0],[32,0]],'#e3e5a6');c.restore();
 const dx=88*Math.cos(o*1.43),dy=88*Math.sin(o*1.43),f=44-dx,t=-151+dy*.28,b=-2-dy*.16;
 poly([[44,-151],[f,t],[f,b],[44,-2]],K);
 poly([[42,-149],[f+3,t+3],[f+3,b-3],[42,-4]],o>.3?'#9b6438':'#bd8251');
 if(o<.88)for(const [lo,hi] of [[.08,.42],[.55,.92]]){
  const u=f+dx*.13,v=44-dx*.13,F=(x,p)=>-151+149*p+(44-x)/dx*dy*(.28-.44*p);
  poly([[u,F(u,lo)],[v,F(v,lo)],[v,F(v,hi)],[u,F(u,hi)]],'#925331');
  poly([[u+1,F(u,lo)+3],[v-1,F(v,lo)+3],[v-1,F(v,hi)-1],[u+1,F(u,hi)-1]],'#ce9565');
 }
 D(f+dx*.16,-79,6,K);D(f+dx*.16,-80,4,Y);L(-53,1,53,1,K,4);c.restore()
}
const mix=(a,b,v)=>a+(b-a)*v,pi=Math.PI,sky='#ffe4a7',mint='#c0e4ce',sea='#93cfe3',earth='#805635',rose='#f3b0a0';
function group(x,y,s,fn){c.save();c.translate(x,y);c.scale(s,s);fn();c.restore()}
function clip(x,y,w,h,k,fn){
 c.save();c.beginPath();c.roundRect(x,y,w,h,15);c.clip();box(x,y,w,h,k);fn();c.restore()
}
function stroke(x,y,r,h,k,w=4){c.beginPath();c.ellipse(x,y,r,h,0,0,pi*2);c.strokeStyle=k;c.lineWidth=w;c.stroke()}
function caption(s,col=K){txt(s,360,648,30,col,'center',662)}
function tag(x,y,s,col=G,width=164){box(x-width/2,y-31,width,44,col,23);txt(s,x,y,23,W,'center',width-18)}
function large(x,y,s,size=32,color=K){txt(s,x,y,size,color,'center')}
function tree(x,y,z=1){
 group(x,y,z,()=>{box(-4,-66,8,66,K);poly([[-25,-18],[0,-97],[25,-18]],G);poly([[-22,-44],[0,-105],[22,-44]],G)})
}
function arrow(x,y,xx,yy,col=K){
 const a=Math.atan2(yy-y,xx-x);L(x,y,xx,yy,col,5);
 poly([[xx+4*Math.cos(a),yy+4*Math.sin(a)],[xx-17*Math.cos(a-.5),yy-17*Math.sin(a-.5)],[xx-17*Math.cos(a+.5),yy-17*Math.sin(a+.5)]],col)
}
function rainLines(x,y,w,h,t){
 for(let k=0;k<w/15;k++){
  const dx=x+7+(k*71)%(w-6),dy=y+((k*31+t*230)%h);
  L(dx,dy,dx-7,dy+14,B,3)
 }
}
function cloud(x,y,s=1,color='#647b85'){
 group(x,y,s,()=>{D(-28,0,16,color);D(-6,-10,24,color);D(19,-6,20,color);box(-40,0,85,15,color,8)})
}
function pool(x,y,r,t){
 for(let j=0;j<3;j++){
  const p=(t+j/3)%1;c.save();c.globalAlpha=1-p;stroke(x,y,r*p,14*p,W,4);c.restore()
 }
}
function booth(x,y,width=78,h=67,k=R){
 box(x-width/2,y-h,width,h,W,2);
 poly([[x-width*.62,y-h+4],[x,y-h-width*.47],[x+width*.62,y-h+4]],k);
 box(x-8,y-32,16,32,K);box(x-width*.38,y-h*.74,12,12,B);box(x+width*.24,y-h*.74,12,12,B);
}
function flag(x,y,t,color=R){
 L(x,y,x,y-62,K,4);poly([[x+2,y-63],[x+42,y-52+Math.sin(t*7)*4],[x+2,y-40]],color)
}
function eye(x,y,s=1){
 group(x,y,s,()=>{D(0,0,34,K,23);D(0,0,29,W,18);D(4,0,15,G);D(5,0,8,K);D(1,-5,3,W)})
}
function question(q){txt(q,26,69,48,K,'left',668)}
function switches(x,y,a){
 box(x-10,y-13,20,26,K,4);D(x,y,7,a>.4?Y:O);
 if(a>.3)for(const k of [-1,0,1])L(x+k*14,y-19,x+k*21,y-31,R,4)
}
function stageDoor({j,t,a,b,f,rows}){
 const e=ease(f/.38),at=b[j],last=b[j-1]||0,q=mix(last,at,e);
 const test=worlds[0].run(a.map((x,i)=>i===2?1-x:x),b);
 question('Which door remembers?');
 for(let r=0;r<2;r++){
  const y=313+r*231;
  txt((r?a[2]:!a[2])?'Press on beat 3':'Skip beat 3',29,y-175,26,r?K:R);
  L(26,y+2,693,y+2,K,2);
  for(let k=0;k<3;k++){
   const x=169+225*k,tr=(r?rows:test)[k],on=+(tr[j]==='Open'),past=+(tr[j-1]==='Open');
   if(j===5&&rows[k][j]!==test[k][j])box(x-60,y-164,120,175,Y,5);
   door(x,y,mix(past,on,ease((f-.27)/.34)));
   const pressNow=!!(j===2&&!r?!a[j]:a[j]),push=pressNow?ease((f-.14)/.18)*(1-ease((f-.5)/.21)):0;
   switches(x-63,y-54,push);
   person(x-136+35*q,y,4*pi*t,Math.sin(pi*q),push,at||last===at?1:-1);
   if(!at&&pressNow&&push>.15)txt('Remote',x-98,y-111,18,R,'center')
  }
 }
 for(let k=0;k<3;k++)large(165+226*k,592,['Timer','Latch','Sensor'][k],25);
 caption(j===5&&rows[1][5]!==test[1][5]?'The latch remembers the press.':j===5?'The latch ends the same way.':'Watch the middle door.',G)
}
function stageRain({j,t,a,b,f}){
 let s=models[1].init();
 for(let n=0;n<=j;n++)s=models[1].step(s,{rain:!!a[n],send:false});
 const pass=models[1].canCross(s);
 question('Can you cross yet?');
 for(let r=0;r<2;r++){
  const y=272+246*r,rains=!r&&s.raining,depth=r?0:s.flood,ok=r||pass;
  txt(r?'Dry road':rains?'Raining':s.rained?'Rain has stopped':'Clear skies',28,y-148,26,r?K:B);
  clip(26,y-136,668,181,rains?'#b8ced0':sky,()=>{
   if(!rains)D(393,y-95,25,Y);
   poly([[15,y-12],[122,y-61],[233,y-12],[448,y-57],[555,y-30],[700,y-74],[700,y+24],[15,y+24]],'#8abe8b');
   tree(81,y-11,.71);tree(124,y-10,.48);tree(628,y-12,.8);
   const bank=[[15,y-12],[183,y-12],[249,y+19],[480,y+19],[544,y-12],[710,y-12]];
   poly([...bank,[710,y+50],[15,y+50]],earth);
   bank.slice(1).forEach((p,i)=>L(...bank[i],...p,K,5));
   if(depth>0){
    const wy=y+19-depth*95;box(210,wy,301,y+20-wy,B,4);
    for(let k=0;k<5;k++){const x=223+57*k+Math.sin(8*t+k)*5;L(x,wy+5,x+30,wy+5,W,3)}
   }
   if(rains){rainLines(30,y-145,630,134,t);for(let x of [180,310,430])cloud(x,y-114)}
   const go=!!(b[j]&&ok),u=go?ease((f-.08)/.87):0,px=165+411*u;
   const py=y-12+31*Math.min(1,Math.max(0,(px-183)/66),Math.max(0,(544-px)/64));
   person(px,py,f*10*pi,go?Math.sin(u*pi):0,0,1,.84);
   if(b[j]&&!ok){box(208,y-69,9,57,K);box(184,y-76,75,14,W);for(const x of [184,210,236])box(x,y-76,12,14,R)}
   tag(594,y-95,!b[j]?'No test':ok?'Cross':'Wait',!b[j]?K:ok?G:R)
  })
 }
 caption(!b[j]?'No crossing attempt on this beat.':pass?'Both roads let you through.':s.raining?'Rain stops the top walker.':'The road remembers the rain.',G)
}
function stagePool({j,t,f,a,b,rows}){
 const ledge=a[j],stone=ledge&&b[j],jump=!ledge,fall=ease((f-.14)/.4),ret=ease((f-.60)/.34),landed=f>.48;
 question('Can a ripple bring you back?');
 clip(26,105,668,402,sky,()=>{
  D(590,178,49,Y);cloud(347+12*Math.sin(t),166,1,W);
  poly([[10,345],[83,243],[245,345],[515,199],[710,313],[710,420],[8,420]],'#a4c287');
  box(26,395,668,125,B);pool(465,452,164,t*.38);
  for(let i=0;i<5;i++)box(26+i*42,361-i*23,45,148+i*23,earth);
  box(219,265,113,250,earth);box(218,262,122,14,K);
  group(256,263,.78,()=>door(0,0,jump?1:0));
  tree(645,396,1.4);
  if(jump){
   const u=fall-ret,px=317+135*u;
   const y=263+145*u-(ret>0?135:53)*Math.sin(pi*u);
   person(px,y,t*8,.3,0,ret>0?-1:1,.82);
  }else{
   person(311,263,t*8,0,stone?1:0,1,.84);
   if(stone&&f<.6)D(342+110*fall,216+191*fall-69*Math.sin(fall*pi),12,K);
  }
  if(landed&&(jump||stone)){pool(452,410,140,(f-.49)*1.8);for(let i=-3;i<=3;i++)D(451+20*i*(f-.45)*2,406-55*Math.max(0,Math.sin((f-.48)*9))*(1-Math.abs(i)/5),4,W)}
 });
 tag(161,479,jump?'Walker jumps':stone?'Stone falls':'No stone',K,226);
 large(360,558,rows[1][j]==='Back'?'The swell carries you back.':stone?'Same ripples. You stay put.':'No splash. No return.',32);
 caption(jump?'The walker makes the splash.':'The walker is still on the ledge.',G)
}
function archShape(x,y,w,h,col,lw){
 c.beginPath();c.moveTo(x-w/2,y);c.lineTo(x-w/2,y-h+w*.28);
 c.bezierCurveTo(x-w/2,y-h-w*.09,x+w/2,y-h-w*.09,x+w/2,y-h+w*.28);
 c.lineTo(x+w/2,y);c.strokeStyle=col;c.lineWidth=lw;c.stroke()
}
function stageArches({j,a,b,f,rows,t}){
 question('Same arches. Same answer?');
 let s='()',mx=0,stack=[],pairs=[];
 for(let n=0;n<=j;n++){if(a[n])s='('+s+')';if(b[n])s+='()'}
 for(let n=0;n<s.length;n++){
  if(s[n]==='('){stack.push(n);mx=Math.max(mx,stack.length)}
  else pairs.push([stack.pop(),n,stack.length])
 }
 const step=Math.min(86,548/s.length),left=380-step*(s.length-1)/2;
 const pass=rows[1][j]==='Mark',u=ease(f/.48);
 txt('Build',35,131,27,R);
 txt(pairs.length+(pairs.length===1?' arch':' arches'),684,131,24,K,'right');
 for(const [l,r,d] of pairs){
  const rise=(mx-d)*Math.min(26,98/mx);
  archShape(left+(l+r)*step/2,337,step*(r-l),Math.max(rise+56,(r-l)*step*.31+24)*(0.84+.16*u),[K,G,O,B][d%4],Math.min(12,step*.36))
 }
 person(63,337,t*6,.2,1,1,.66);L(30,339,692,339,K,3);
 arrow(362,355,362,399);txt('Reduce',35,432,27,G);
 if(pass)archShape(360,570,136,141*ease((f+.1)/.52),G,14);
 else {c.save();c.globalAlpha=1-u;archShape(360,570,136,140,R,12);c.restore()}
 L(30,572,692,572,K,3);
 person(216+279*ease(f),570,pi*f*9,Math.sin(pi*f),0,1,.91);
 caption(pass?'One arch remains.':'The arches cancel.',G)
}
function camera(x,y,z=1){
 group(x,y,z,()=>{L(0,0,-34,74,K,6);L(0,0,34,74,K,6);L(0,0,0,74,K,5);
 box(-43,-45,72,51,K,7);poly([[18,-24],[58,-46],[58,3]],K);
 for(const xx of [-27,10]){D(xx,-61,19,K);D(xx,-61,6,W)}D(-23,-21,6,O)})
}
function stageHistory({j,a,b,f,t,rows}){
 question('Was anyone filming?');
 const kind=rows[2][j],yes=kind==='Match',no=kind==='Clash';
 for(let i=0;i<2;i++){
  const x=27+i*342;
  clip(x,117,322,362,i?sky:mint,()=>{
   txt(i?'The walker':'The eye',x+20,158,27);
   D(x+250,220,28,Y);
   box(x,407,324,75,earth);
   if(!i)eye(x+80,235,1.12);
   if(!i||yes)camera(x+81,346,.82);
   else if(no){L(x+44,294,x+122,374,R,11);L(x+122,294,x+44,374,R,11)}
   else {D(x+83,336,50,W);large(x+83,355,'?',61)}
   person(x+194+47*ease(f),407,pi*f*6,.72,0,1,1.17);
   large(x+161,452,!i||yes?'Camera on':no?'No camera':'Unsaid',26,W);
  })
 }
 tag(360,552,yes?'Same account':no?'Contradiction':'Both possible',yes?G:no?R:K,286);
 caption(yes?'The two accounts merge.':no?'One says yes. One says no.':'Silence leaves both histories open.',G)
}
function stageView({a,b,j,f,t,rows}){
 question('Did the doorway move?');
 const u=ease(f/.55),eyeRise=mix(b[j-1]||0,b[j],u);
 const amt=.16*(a.slice(0,j).reduce((s,v)=>s+v,0)+u*a[j]),lo=models[5].visible(amt,0),hi=models[5].visible(amt,eyeRise);
 for(let i=0;i<2;i++){
  const y=303+244*i,obs=i?eyeRise:0,limit=i?hi:lo;
  clip(25,y-192,670,217,i?'#ebe6d6':mint,()=>{
   box(70,y-44*obs,128,60,earth);
   person(124,y-44*obs,t*4,0,0,1,1.18);
   const ey=y-44*obs-86;
   poly([[146,ey],[427,y-147],[427,y-147*(1-limit)]],'#e8c74e');
   L(146,ey,427,y-147*(1-limit),K,2);
   group(462,y,.93,()=>door(0,0,1));
   box(405,y-149*(1-limit),118,159*(1-limit)+10,K);
   box(406,y-149*(1-limit),116,9,O);
   txt(i?'Your view':'Low view',45,y-152,24);
   large(603,y-66,Math.round(limit*100)+'%',36,limit>0?G:R);
  })
 }
 caption(rows[0][j]!==rows[1][j]?'One opening. Two different views.':!b[j]?'Raise the viewer to hide more.':'Both views agree at this opening.',G)
}
function stageCloud({a,b,j,f,t}){
 question('Who changes whom?');
 const m=models[6];
 for(const r of [0,1]){
  let cl=m.cloud0(),bl=m.blocks0(),pc=cl,pb=bl;
  for(let k=0;k<=j;k++){
   const cfg={c2b:r&&a[k],b2c:r&&b[k]};
   pc=cl;pb=bl;cl=m.stepCloud(pc,pb,cfg);bl=m.stepBlocks(pb,pc,cfg)
  }
  const y=108+r*249,u=ease(f/.48);
  clip(26,y,668,225,r?mint:'#ebe6d5',()=>{
   txt(r?'Connected':'Separate',46,y+37,27);
   const n=bl.reduce((s,v)=>s+v,0);
   txt(n+' lit',670,y+37,23,K,'right');
   for(let k=0;k<12;k++){
    const x=152+45*k,h=mix(pc[k],cl[k],u),on=mix(pb[k],bl[k],u);
    c.save();c.globalAlpha=.2+.8*h;cloud(x,y+91+Math.sin(t*5+k)*4,.22+.51*h,B);c.restore();
    const w=18+19*on;
    box(x-w/2,y+176-w/2,w,w,bl[k]?R:'#adb6ac',4);
    if(r&&a[j]&&pc[k]>.5)D(x,y+110+44*f,6,O);
    if(r&&b[j]&&pb[k])D(x,y+155-48*f,6,B)
   }
   person(80,y+197,t*3,.16,r?1:0,1,.84);
   L(45,y+198,676,y+198,K,3)
  })
 }
 caption(a[j]&&b[j]?'Cloud flips blocks. Blocks feed cloud.':a[j]?'The cloud can flip a block.':b[j]?'Lit blocks feed the cloud.':'Both links are off. Earlier changes can last.',G)
}
function house(x,y,drain,wet,t,cut){
 box(x-99,y,198,72,cut?earth:'#9db874');
 booth(x,y,150,111,O);
 if(cut){
  if(drain){L(x+45,y-4,x+45,y+38,K,22);L(x+45,y+38,x+98,y+38,K,22);
   L(x+45,y-4,x+45,y+38,sea,11);L(x+45,y+38,x+98,y+38,sea,11);
   for(let k=0;k<4;k++)box(x+27+k*10,y-6,5,10,K)
  }
 }
 if(wet&&!drain){
   box(x-108,y-36,216,45,B,5);pool(x,y-16,96,t);
 }else if(wet)for(let k=0;k<4;k++)D(x+52+k*11,y+38+2*Math.sin(7*t+k),3,B);
}
function stageHouse({a,b,j,f,t}){
 question('Did the next house learn?');
 for(const i of [0,1]){
  const x=27+340*i,w=323,cfg=models[7].trial({mode:i?'apparatus':'world',w2rain:!!a[j]});
  clip(x,109,w,404,a[j]?'#bbd1d7':sky,()=>{
   if(!a[j])D(x+240,227,32,Y);
   if(a[j]){rainLines(x,175,w,215,t);cloud(x+134,207,1.4)}
   txt(i?'Change the plan':'Patch one house',x+17,148,25);
   house(x+163,395,cfg.w2drain,cfg.w2rain,t,!!b[j]);
   person(x+39,395,t*5,0,b[j],1,.75);
   tag(x+162,489,b[j]?(cfg.w2drain?'Drain':'No drain'):(cfg.w2floods?'Flood':'Dry'),(b[j]?!cfg.w2drain:cfg.w2floods)?R:G,190);
  });
  if(b[j])L(x+63,401,x+261,401,K,2)
 }
 large(360,568,'Both first houses were repaired.',30);
 caption(b[j]?'Only one plan passes the drain on.':a[j]?'Rain tests the second house.':'Sunshine hides the missing drain.',G)
}
function ticket(x,y,col=Y){
 box(x-35,y-23,70,46,col,4);
 for(let k=-1;k<2;k++)L(x-20,y+10*k,x+20,y+10*k,K,3)
}
function stageForge({j,f,t,rows}){
 question('When does a deed count?');
 const act=rows[2][j],claim=act==='Denied'||act==='Paid',u=ease(f/.55);
 const names={Mould:'Shape a mould',Fill:'Fill it',Cast:'Release the cast',Idea:'Imagine a promise',Bind:'Sign it',Act:'Keep the promise',Paid:'Collect a token',Denied:'Ask for a token'};
 clip(26,108,668,297,sky,()=>{
  D(455,170,38,Y);
  box(26,349,668,56,earth);box(199,278,317,24,K,4);
  for(const x of [226,470])box(x,302,15,49,K);
  person(152,348,t*5,0,u,1,1.6);
  box(516,218,111,134,G,12);box(538,233,67,15,K,4);
  if(claim){
    if(act==='Paid'){D(571,235-78*Math.sin(pi*u)-31*u,22,Y);txt('1',571,245-78*Math.sin(pi*u)-31*u,24,K,'center')}
    else {L(542,271,599,324,W,9);L(599,271,542,324,W,9)}
  }
  if(['Mould','Fill','Cast'].includes(act)){
   box(290,215,126,62,earth,6);box(306,213,94,46,sky,4);
   if(act!=='Mould')box(306,216-(act==='Cast'?74*u:0),94,43,O,4)
  }else{
   ticket(342,247,W);
   if(act==='Idea')cloud(328,177+6*Math.sin(t*6),.82,W);
   if(act==='Bind') {box(323,145+41*u,34,44,R);box(301,182+41*u,79,16,K)}
   if(act==='Act') {L(295,201,333,230,G,14);L(333,230,400,143,G,14)}
  }
  tag(192,151,names[act],K,298)
 });
 for(let i=0;i<3;i++){
  const x=136+i*223,v=rows[i][j],z=rows[i].slice(0,j+1).filter(k=>k==='Paid').length;
  large(x,461,['On signing','Casts only','On action'][i],24);
  box(x-94,487,188,86,v==='Denied'?rose:mint,10);
  large(x,542,z+' paid',28);
  if(v==='Paid')D(x+78,490,17,Y)
 }
 const prev=rows[2].slice(0,j).filter(k=>k==='Paid').length;
 caption(!claim?'What will the machine pay for?':act==='Paid'?'A completed deed earns one token.':prev?'No unused deed remains.':'No completed deed to collect on.',G)
}
function stageForces({a,b,j,f,t}){
 question('What stays when you leave?');
 const m=models[9],states=[];
 Object.keys(m.FORCES).forEach((name,i)=>{
  let s=m.init(),last=s;
  for(let n=0;n<=j;n++){last=s;s=m.step(name,s,a[n]-b[n],{catch:true,persist:true,deviate:true})}
  states.push(s);
  const y=168+i*77,u=ease(f/.57),x=pos=>208+38*pos,xx=x(mix(last.a,s.a,u)),bx=x(mix(last.b,s.b,u));
  const visible=s.vis,recall=!visible&&s.knows;
  box(25,y-58,670,69,recall?sky:i%2?mint:'#ebe7d6',9);
  txt(['Attraction','Pursuit','Sight','Memory','Countdown','Loop'][i],40,y-16,23,K,'left',142);
  for(let n=0;n<=10;n++)D(x(n),y,2.3,K);
  if(name==='anticipation'){
   for(let n=0;n<4;n++)box(505+n*22,y-39,16,23,n<s.timer?R:W,3);
  }else if(visible||recall){
   c.save();if(recall){c.setLineDash([6,5]);stroke(bx,y-23,21,21,G,3);c.globalAlpha=.4}
   if(s.caught)D(xx,y-25,26,Y);
   D(bx,y-23,13,B);D(bx-4,y-26,4,W);c.restore()
  }
  person(xx,y,pi*5*f,Math.sin(pi*u)*Number(s.a!==last.a),0,s.a<last.a?-1:1,.6);
  if(i===2||i===3)txt(recall?'Recall':visible?'Seen':'Lost',682,y-16,20,recall?G:K,'right');
  if(s.caught)txt('Caught',680,y-16,19,R,'right')
 });
 caption(!states[3].vis&&states[3].knows?'Out of sight. Still in memory.':states[3].vis?'Both walkers see the blue ball.':'Move closer to the blue ball.',G)
}
function stageRiver({j,t,f,a,b,rows}){
 question('Is a bridge enough?');
 const m=models[10],stack=[];let s=m.init(),msg;
 for(let i=0;i<=j;i++){
  if(a[i]&&b[i]){const un=stack.pop();msg=un?'Undo a step':'Nothing to undo';if(un)s=un(s)}
  else if(a[i]||b[i]){
   const op=m.PROPOSALS[a[i]?4:3].op,err=m.check(s,op,{terrain:false});
   if(err)msg=a[i]?'Bridge already here':s.things['4,3']?'Already joined':'Missing bridge';
   else{const r=m.apply(s,op);stack.push(r.inverse);s=r.state;msg=a[i]?'Place a bridge':'Join the path'}
  }else msg='Wait'
 }
 const deck=s.things['4,3'],joined=m.reach(s),p=msg==='Place a bridge'?ease(f/.56):1;
 clip(26,103,668,374,sky,()=>{
  D(484,178,47,Y);
  poly([[20,316],[87,222],[241,306],[430,208],[550,317],[690,237],[700,401],[20,401]],'#95c382');
  box(27,354,668,132,B);for(let n=0;n<26;n++){
   const x=245+(n*67+t*66)%224,y=371+n*47%105;
   L(x,y,x+24,y,sea,3)
  }
  for(const x of [-1,486]){box(x,327,240,160,earth);box(x,311,240,18,G)}
  booth(607,311);tree(68,311,1.3);
  if(deck){
   for(let n=0;n<10;n++){
    const y=301-(1-p)*(130+n*12);
    box(230+26*n,y,24,20,earth);box(230+26*n,y,24,6,'#d59556')
   }
  }
  for(let n=0;n<(joined?19:5);n++)L(136+n*20,301,144+n*20,301,W,5);
  const u=joined?ease((f-.03)/.9):0;
  person(187+352*u,301,pi*10*f,Math.sin(pi*u),0,1,1.05);
  if(!joined)flag(516,302,t);
  tag(182,158,msg,K,265)
 });
 for(let r=0;r<2;r++){
  const x=190+339*r;
  large(x,527,r?'Connected path':'Bare deck',24);
  const can=rows[r][j]==='Pass';tag(x,579,can?'Cross':'Stop',can?G:R)
 }
 caption(joined?'The path reaches the far bank.':deck?'The deck is up. The path ends here.':'The water will not hold a path.',G)
}
function stageSpeech({a,b,j,t,f,rows}){
 question('Who opens the door?');
 let count=0,accepted=false;
 for(let n=0;n<=j;n++){
  accepted=!!(!a[n]&&b[n]&&count);
  if(accepted)count--;if(a[n]&&!b[n])count++
 }
 const act=a[j]?(b[j]?'Suppose':'Propose'):b[j]?'Approve':'Report',u=ease(f/.68);
 clip(26,105,668,240,sky,()=>{
  person(108,319,t*4,0,1,1,1.05);person(612,319,t*4,0,1,-1,1.05);
  box(36,126,373,55,W,21);txt('“The door is open.”',60,162,27);
  tag(555,163,act,G,178);arrow(176,269,510,269);
  for(let n=0;n<count;n++)ticket(330+n*13,266-n*9,W);
  if(act==='Propose')ticket(170+160*u,266-30*Math.sin(u*pi),Y);
  if(accepted)ticket(345+157*u,266-36*Math.sin(u*pi),Y);
  if(act==='Suppose')group(353,286,.62,()=>door(0,0,1));
  large(359,328,count+' pending',23);
 });
 for(let i=0;i<3;i++){
  const tr=rows[i],v=mix(+(tr[j-1]==='Open'),+(tr[j]==='Open'),u);
  const x=145+i*215;
  group(x,538,.98,()=>door(0,0,v));large(x,585,['Instant','Keeper','Report'][i],26)
 }
 caption(accepted?'The keeper accepts the request.':act==='Propose'?'A request can wait in a queue.':act==='Suppose'?'An imagined door opens.':'Watch the middle door.',G)
}
function stageTree({a,b,j,t,f,rows}){
 question('What survives a new version?');
 const m=models[12],q=a[j]+2*b[j],vs=[m.divide(),m.compose(),m.remove(3)];
 const coords=[[70,51],[125,39],[100,106],[161,114],[73,172],[154,200],[106,243],[42,277],[154,290]];
 const colors={blue:B,yellow:Y,pink:'#d15d75'};
 tag(360,133,['Same connections?','Same layers?','Same colour pairs?','Same number of things?'][q],K,430);
 for(let i=0;i<3;i++){
  const x=23+i*227,v=vs[i];
  box(x,184,218,337,'#ece6d3',16);
  if(i===0)L(x+14,369,x+204,369,R,3);
  if(i===2){c.save();c.setLineDash([8,7]);L(x+12,365,x+205,365,R,4);c.restore()}
  for(const [r,s] of v.links){
   const [x0,y0]=coords[r-1],[x1,y1]=coords[s-1];
   L(x+x0,192+y0,x+x1,192+y1,q===0?G:'#aaa78e',q===0?7:4)
  }
  if(i===1){
   c.save();c.globalAlpha=.46;
   for(const [dx,dy,color] of [[78,115,B],[139,115,'#d15d75'],[110,177,Y]])D(x+dx,192+dy,70,color);
   c.restore()
  }
  const overlap=[[47,99],[111,79],[172,100],[145,158],null,[110,216],[75,158],null,[110,128]];
  for(const thing of v.things){
   const [px,py]=(i===1?overlap:coords)[thing.id-1];
   const ax=x+px,ay=192+py,swatch=thing.colours.length?thing.colours:['ink'],r=i===1?15:21;
   D(ax,ay,r+2,K);
   swatch.forEach((k,h)=>{c.beginPath();c.moveTo(ax,ay);c.arc(ax,ay,r,Math.PI*2*h/swatch.length,Math.PI*2*(h+1)/swatch.length);c.fillStyle=colors[k]||W;c.fill()});
   if(q===3){D(ax,ay,11,K);large(ax,ay+7,String(thing.id),17,W)}
  }
  const scan=195+305*ease(f/.98);L(x+14,scan,x+203,scan,W,4);
  large(x+109,555,['Split','Overlap','Cut'][i],26);
  const good=rows[i][j]==='Match';tag(x+109,597,good?'Kept':'Lost',good?G:R,135)
 }
 caption(['Every version loses a link.','Only the split keeps both layers.','Two versions keep the colour pairs.','Count the dots. The split keeps nine.'][q],G)
}
const pictures=[stageDoor,stageRain,stagePool,stageArches,stageHistory,stageView,stageCloud,stageHouse,stageForge,stageForces,stageRiver,stageSpeech,stageTree];
