// All searches are finite. Cost is the number of newly edited switches.
// A saved, verified row can be replayed wholesale at zero editing cost.
const Agent=(()=>{
 const bits=m=>m.toString(2).padStart(12,'0');
 const masks=range(4096),pop=masks.map(m=>bits(m).split('1').length-1);
 const split=m=>[bits(m).slice(0,6),bits(m).slice(6)];
 const packs=masks.map(m=>split(m).map(s=>Array.from(s,Number)));
 const base=i=>parseInt(worlds[i].initial,2);
 const trace=(i,m)=>worlds[i].run(...packs[m]);
 const signature=r=>r.join('|');
 const partition=rows=>{
   const p=new Map();
   rows.forEach((r,i)=>{const s=signature(r);if(!p.has(s))p.set(s,[]);p.get(s).push(i)});
   return [...p.values()];
 };
 const different=(a,b)=>pop[a^b];
 const cache=new Map();
 function catalog(i){
  if(cache.has(i))return cache.get(i);
  let best=0,good=[];
  for(const m of masks){
   const k=new Set(trace(i,m).map(signature)).size;
   if(k>best){best=k;good=[]}
   if(k===best)good.push(m);
  }
  const item={best,good};cache.set(i,item);return item;
 }
 // A new world can consume a previous performance, a single row, or its union with the local score.
 function sources(i,from,memory){
  const seen=new Set(),list=[];
  function add(mask,lesson,op){
   if(!seen.has(mask)){list.push({mask,lesson,op});seen.add(mask)}
  }
  add(from,null,'Start here');
  for(const l of memory.slice().reverse()){
   if(l.world===i)continue;
   add(l.mask,l,'Both rows');
   add((from&63)|(l.mask&4032),l,'First row');
   add((from&4032)|(l.mask&63),l,'Second row');
   add(from|l.mask,l,'Overlay both');
   add(from|(l.mask&4032),l,'Overlay first');
   add(from|(l.mask&63),l,'Overlay second');
  }
  return list;
 }
 function plan(i,from=base(i),memory=[]){
  const {best,good}=catalog(i);
  let winner=null;
  for(const src of sources(i,from,memory)){
   const start=src.mask;
   // Keep the earlier source when costs tie. A transfer has to beat starting unaided.
   if(winner&&winner.edits===0)break;
   let min=13,count=0,chosen=-1,score=Infinity;
   for(const m of good){
    const d=different(m,start);
    if(d>min)continue;
    if(d<min){count=0;score=Infinity;min=d}
    count++;
    // Fewer active switches, then preserve earlier ticks within each track.
    const tie=pop[m]*128+((m^start)>>6)+((m^start)&63);
    if(tie<score){score=tie;chosen=m}
   }
   if(!winner||min<winner.edits)winner={...src,take:chosen,edits:min,ties:count,distinct:best,successful:good.length};
  }
  return winner;
 }
 function verify(x){
  return x&&Number.isInteger(x.world)&&x.world>=0&&x.world<worlds.length&&Number.isInteger(x.mask)&&x.mask>=0&&x.mask<4096&&partition(trace(x.world,x.mask)).length===worlds[x.world].labels.length;
 }
 function learn(memory,world,mask){
  const x={world,mask};
  if(!verify(x))throw Error('Unresolved mechanisms cannot be taught.');
  return [...memory.filter(l=>l.world!==world),x];
 }
 function design(world,from,memory){
  const cold=plan(world,from),warm=plan(world,from,memory);
  return {world,from,cold,warm,saved:cold.edits-warm.edits};
 }
 // Flip one switch and look for a pair that becomes indistinguishable.
 function sensitivity(world,mask){
  const critical=[];
  for(let j=0;j<12;j++){
   const alt=mask^(1<<(11-j));
   const tied=partition(trace(world,alt)).find(g=>g.length>1);
   if(tied)critical.push({j,pair:tied.slice(0,2)});
  }
  return critical;
 }
 function alternative(i,m){
  const {good}=catalog(i);
  let best=13,matches=[];
  for(const test of good){
   if(test===m)continue;
   const d=different(m,test);
   if(d<best){matches=[];best=d}
   if(d===best)matches.push(test);
  }
  return matches;
 }
 function course(){
  let book=[];const steps=[];
  for(let i=0;i<worlds.length;i++){
    const d=design(i,base(i),book);
    steps.push(d);book=learn(book,i,d.warm.take);
  }
  return {book,steps};
 }
 return {sensitivity,alternative,catalog,install:(i,c)=>cache.set(i,c),bits,base,split,trace,partition,different,plan,design,learn,verify,course};
})();
