const orderedNums=Object.keys(CAT).sort();
function nextRank(history){
 const m=nextModel,h=history.slice(-16),b=h.at(-1)||'_',a=h.at(-2)||'_';
 const big=m.bi[b]||{},tri=m.tri[a+' '+b]||{},sum=d=>Object.values(d).reduce((x,y)=>x+y,0);
 const u=sum(m.prior)+.1*orderedNums.length,v=sum(big)+8,w=sum(tri)+12;
 let local={},pair={};
 for(let i=1;i<history.length;i++){
  const n=history[i];
  if(history[i-1]===b){
   local[n]=(local[n]||0)+1;
   if(i>1&&history[i-2]===a)pair[n]=(pair[n]||0)+1
  }
 }
 const val=orderedNums.map(n=>{
  const p=((m.prior[n]||0)+.1)/u,bi=((big[n]||0)+8*p)/v,t=((tri[n]||0)+12*bi)/w;
  const z=[Math.log(p),Math.log(bi),Math.log(t),...[1,2,3,4].map(j=>Number(h.at(-j)===n)),
   h.slice(-5).filter(x=>x===n).length,h.filter(x=>x===n).length,+(b===n&&a===b),+(b===n&&a===b&&b===h.at(-3)),
   Math.log1p(local[n]||0),Math.log1p(pair[n]||0),+(a===n&&h.at(-3)===b&&h.at(-4)===a)];
  return {n,score:z.reduce((s,x,j)=>s+x*m.weights[j],0)}
 });
 return val.sort((x,y)=>y.score-x.score)
}
