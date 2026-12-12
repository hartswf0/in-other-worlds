// Distances are island units, time is simulated seconds. X and Z form the ground plane.
const IslandWorld=(()=>{
  const place={porch:[-2,1.15],sill:[-2,-.1],inside:[-2,-1.65],dock:[2.7,5.4],bell:[1.9,1.1],fork:[1.1,2.8],orchard:[-5.2,2.5],hill:[4.3,-2.4],pen:[5.3,1.4],gate:[3.8,1.4],meadow:[4.2,3.4],window:[.25,-2],yard:[-.5,2.1]};
  const names={nell:'Nell',ivo:'Ivo',pip:'Pip',moss:'Moss',dot:'Dot',fern:'Fern'};
  const kinds={nell:'person',ivo:'person',pip:'dog',moss:'dog',dot:'sheep',fern:'sheep'};
  const starts={nell:place.porch,ivo:place.orchard,pip:place.yard,moss:place.bell,dot:[4.6,2.3],fern:[5.3,3.1]};
  const distance=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
  const copy=o=>JSON.parse(JSON.stringify(o));
  function initial(){
    return {actors:Object.fromEntries(Object.entries(starts).map(([k,v])=>[k,{p:[...v],heading:1.5,walking:false,kind:kinds[k],address:k+'-collar'}])),door:false,auto:false,shutter:false,pantrySeen:false,thresholds:0,cargo:'dock',carrier:null,address:null,trail:[],sign:'orchard',signal:null,ledger:{},order:[],race:null,receipts:[]}
  }
  const cards={
    evidence:['Leave a trace','Ivo walks from the porch to the jetty. Pip follows his footprints after he leaves.','Lay a trail',[]],
    reverse:['Reverse a relation','Ivo carries the parcel to the opposite end of the delivery route. Run again to reverse the exchange.','Reverse delivery',[]],
    index:['Give it an address','Nell calls one named dog. The chosen collar and the ledger point to the same animal.','Call by name',['Pip','Moss']],
    facet:['Look through a facet','Ivo opens the side shutter to inspect the pantry. Nell can fetch the flour once he sees it.','Inspect the pantry',[]],
    door:['Cross a threshold','Pip approaches the cottage. The latch decides whether he can cross the sill.','Try the door',['Leave latch as is','Open latch','Close latch']],
    branch:['Keep an alternative','Point the fork sign and send Nell down one path. The other destination remains available for the next trip.','Take the path',['Orchard','Beacon hill']],
    translate:['Carry something across','Nell gives a recall gesture. Ivo translates it into bell strokes so a dog at the jetty can answer.','Relay the call',['Pip','Moss']],
    return:['Revise the means','Nell changes the latch rule. Future dog arrivals will test the revised rule at the same sill.','Set and test latch',['Collar release','Hand latch']],
    compare:['Compare under a condition','Two dogs leave the same fork for the same gate at equal speed. Measure what the longer route costs.','Run both routes',[]],
    register:['Keep types distinct','Ivo sorts the flock by kind. Sheep enter the pen and the working dog stays outside. Collar colours can change independently.','Sort the flock',['Original colours','Swap colours']],
    sequence:['Order observations','Pip visits the sheep in order. Each follows only after Pip reaches it. The register keeps the arrival order.','Herd in order',['Dot then Fern','Fern then Dot']]
  };
  // Walk around the cottage footprint. Interior routes pass through its front door.
  const box=[-3.85,-.15,-3.95,-.30], corners=[[-4.05,-4.15],[.05,-4.15],[.05,-.1],[-4.05,-.1]];
  const indoors=p=>p[0]>box[0]&&p[0]<box[1]&&p[1]>box[2]&&p[1]<box[3];
  function blocked(a,b){
    let lo=0,hi=1;
    for(const [axis,min,max] of [[0,box[0],box[1]],[1,box[2],box[3]]]){
      const d=b[axis]-a[axis];if(Math.abs(d)<1e-8){if(a[axis]<=min||a[axis]>=max)return false;continue}
      const t=(min-a[axis])/d,u=(max-a[axis])/d;lo=Math.max(lo,Math.min(t,u));hi=Math.min(hi,Math.max(t,u));
    }
    return hi>lo;
  }
  function outside(a,b){
    if(!blocked(a,b))return [b];
    const nodes=[a,...corners,b],dist=nodes.map(()=>Infinity),prev=[],seen=new Set();dist[0]=0;
    while(seen.size<nodes.length){
      let best=-1;nodes.forEach((_,i)=>{if(!seen.has(i)&&(best<0||dist[i]<dist[best]))best=i});
      if(best===nodes.length-1)break;seen.add(best);
      nodes.forEach((v,i)=>{const n=dist[best]+distance(nodes[best],v);if(!blocked(nodes[best],v)&&n<dist[i]){dist[i]=n;prev[i]=best}});
    }
    const route=[];for(let i=nodes.length-1;i>0;i=prev[i])route.unshift(nodes[i]);return route;
  }
  function route(a,b){
    if(indoors(a)&&indoors(b))return [b];
    const targets=outside(indoors(a)?place.sill:a,indoors(b)?place.sill:b);
    return [...(indoors(a)?[place.sill]:[]),...targets,...(indoors(b)?[b]:[])];
  }
  function site(mark){
    const rule=IslandActs.get(mark);
    const stations={m49:IslandActs.xy(9),m50:IslandActs.xy(10),m51:IslandActs.xy(11),m53:place.porch,m54:IslandActs.xy(18),m55:IslandActs.xy(23),m56:IslandActs.xy(2),m75:place.orchard,m91:place.porch,'v023-17':place.porch,'v023-19':place.porch,'v023-37':place.gate};
        return stations[mark.id] || rule.site || IslandActs.xy(19);
  }
  function engine(state=initial()){
    let s=state,run=null,backup=null,status='Tap an islander to follow. Drag the island to orbit.';
    const move=(id,...points)=>({id,points});
    const phase=(text,moves=[],enter=null,leave=null)=>({text,moves,enter,leave});
    const meeting=()=>indoors(s.actors.nell.p)?place.porch:[s.actors.nell.p[0]+.55,s.actors.nell.p[1]+.55];
    const dogName=c=>c===1?'moss':'pip';
    function act(mark,graze=false,binding=null){
      if(run)return false;
      backup=copy(s);const g=s.garden||(s.garden=IslandActs.garden());
      const rule=IslandActs.get(mark), actor=binding?.actor||rule.actor, steps=[];let result='';
      if(graze){
        const test=IslandActs.harvest(g),paths=[move('dot',IslandActs.xy(IslandActs.entry),...test.route.map(IslandActs.xy))];
        if(g.shepherd)paths.push(move(g.shepherd,IslandActs.xy(IslandActs.entry)));
        steps.push(phase('Dot tests the walkable beds for forage.',paths,null,()=>{
          if(test.eat>=0){const eaten=g.remaining[test.eat];g.tiles[test.eat]='soil';g.remaining[test.eat]=0;g.revision++;result='Dot reached bed '+(test.eat+1)+' and ate '+eaten.toFixed(2)+' portions of forage.'}
          else result='Dot found no reachable forage and stopped at the allotment gate.';
        }));
      }else{
        const parcel=s.carrier?s.actors[s.carrier].p:g.parcelCell!=null?IslandActs.xy(g.parcelCell):place[s.cargo];
        const at=binding?.target?.place==='parcel'?parcel:binding?.site||site(mark);
        steps.push(phase(names[actor]+' approaches the work site.',[move(actor,at)],null,()=>{
          if(rule.commands){
            const results=[];let stopped=false;
            for(const cmd of binding?.commands||rule.commands){
              const step=phase(rule.title,[]);
              step.enter=()=>{
                if(stopped)return;
                const report=IslandScoreRunner.execute(cmd,actor,IslandActs.context(g,s),(id,points,onArrival)=>{step.moves.push(move(id,...points));if(onArrival)step.leave=onArrival});
                if(report===false){stopped=true;results.push(cmd[0]==='restore'?'No saved field named '+cmd[1]+'.':'Requires '+cmd[1]+' portion in stores.')}
                else results.push(report);
                g.revision++;status=results.at(-1);result=results.join(' · ');
              };
              steps.push(step);
            }
            return;
          }
          // A targeted workshop must not spend stock or report success when
          // its only output is a protected plot. Surveys may still read it.
          const cells=binding?.target?.cells;
          if(cells?.length===1&&cells[0]===g.reserved&&mark.id!=='m62'){
            result='That bed is reserved. Choose another plot.';
            return;
          }
          g.walk=null;
          result=rule.action(IslandActs.context(g,s,binding));
          if(binding){
            if(g.walk)g.walk=g.walk.map(binding.at);
            result=binding.wording(result);
          }
          g.revision++;
          if(g.walk?.length)g.lastWalk=g.walk.slice();
          if(g.walk?.length)steps.push(phase(names[actor]+' follows the working route.',[move(actor,...g.walk.map(IslandActs.xy))]));
        }));
      }
      run={steps,index:-1,op:graze?'graze':'mark',mark:mark.id,target:binding?.target,finish:()=>binding?binding.target.label+' · '+result:result,track:false,racing:false};
      advance();return true;
    }
    function start(op,choice=0,mark=''){
      if(run||!cards[op])return false;
      backup=copy(s);const steps=[];let result='';const add=(...args)=>steps.push(phase(...args));
      s.signal=null;
      if(op==='evidence'){
        add('Ivo and Pip meet at the porch.',[move('ivo',place.porch),move('pip',place.porch)],()=>s.trail=[]);
        add('Ivo presses a trail into the sand.',[move('ivo',place.fork,place.dock)],()=>{s.trail=[[...place.porch]];run.track=true},()=>{run.track=false;s.trail.push([...place.dock])});
        add('Pip follows the trail Ivo left.',[move('pip',place.dock)],()=>{steps[2].moves=[move('pip',...s.trail)]});
        result='Pip reached the jetty by following Ivo’s recorded footsteps.';
      } else if(op==='reverse'){
        const from=s.cargo==='dock'?'dock':'orchard',to=from==='dock'?'orchard':'dock';
        add('Ivo walks to the parcel.',[move('ivo',place[from])]);
        add('Ivo carries the parcel to the '+(to==='dock'?'jetty.':'orchard.'),[move('ivo',place.fork,place[to])],()=>{s.carrier='ivo';if(s.garden)s.garden.parcelCell=null},()=>{s.cargo=to;s.carrier=null});
        result='Ivo delivered the parcel to the '+(to==='dock'?'jetty':'orchard')+'. The next exchange starts there.';
      } else if(op==='index'){
        const dog=dogName(choice);add('Nell calls '+names[dog]+' by its collar address.',[],()=>{const address=dog+'-collar';s.address=Object.keys(s.actors).find(id=>s.actors[id].address===address);if(s.address)steps[0].moves=[move(s.address,meeting())]});
        result=names[dog]+' answered. The register still points to that collar.';
      } else if(op==='facet'){
        add('Ivo walks to the side shutter.',[move('ivo',place.window)]);
        add('Ivo opens the shutter and sees the flour sack.',[],()=>{s.shutter=true;s.pantrySeen=true});
        add('Nell receives the observation and retrieves the sack.',[],()=>{if(s.pantrySeen){s.door=true;steps[2].moves=[move('nell',place.porch,place.inside)]}},()=>s.flour='nell');
        add('Nell sets the flour on the porch.',[move('nell',place.porch)],null,()=>s.flour='porch');
        result='Ivo saw the flour through the shutter. Nell brought it to the porch.';
      } else if(op==='door'||op==='return'){
        if(op==='return')add('Nell fits the '+(choice===0?'collar release.':'hand latch.'),[move('nell',place.porch)],null,()=>{s.auto=choice===0;s.door=false});
        add('Pip approaches the sill.',[move('pip',place.porch)],()=>{if(op==='door'&&choice)s.door=choice===1});
        add('Pip tests the latch.',[],()=>{if(s.auto)s.door=true;
          if(s.door){steps.push(phase('Pip passes through the doorway.',[move('pip',place.sill,place.inside)],null,()=>s.thresholds++));result='Pip crossed into the cottage. Recorded entries: '+(s.thresholds+1)+'.'}
          else result='The hand latch held. Pip stayed outside; the entry count is '+s.thresholds+'.';
        });
      } else if(op==='branch'){
        const dest=choice===1?'hill':'orchard';add('Nell reaches the fork.',[move('nell',place.fork)]);
        add('The sign points toward '+(choice===1?'the beacon.':'the orchard.'),[move('nell',place[dest])],()=>s.sign=dest);
        result='Nell reached the '+(choice===1?'beacon':'orchard')+'. The other path remains open.';
      } else if(op==='translate'){
        const dog=dogName(choice);add('The dog waits at the jetty while Ivo takes the bell.',[move(dog,place.dock),move('ivo',place.bell)]);
        add('Nell raises her hand to recall '+names[dog]+'.',[],()=>s.signal={mode:'hand',dog});
        add('Ivo translates the gesture into bell strokes.',[],()=>{if(s.signal?.mode==='hand')s.signal={mode:'bell',strokes:s.signal.dog==='pip'?1:2,dog:s.signal.dog}});
        add('The addressed dog hears the bell and returns to Nell.',[],()=>{const heard=s.signal?.mode==='bell'?({1:'pip',2:'moss'})[s.signal.strokes]:null;if(heard)steps[3].moves=[move(heard,meeting())]},()=>s.signal=null);
        result='Hand signal → bell → '+names[dog]+' returned to Nell.';
      } else if(op==='compare'){
        add('Both dogs gather at the fork.',[move('pip',place.fork),move('moss',place.fork)]);
        add('Same start, finish and speed. Moss takes the long way.',[move('pip',place.gate),move('moss',place.hill,place.gate)],()=>{s.race={pip:null,moss:null};run.racing=true},()=>{run.racing=false;result='To the gate: Pip '+s.race.pip.toFixed(1)+' s direct, Moss '+s.race.moss.toFixed(1)+' s via the beacon.'});
      } else if(op==='register'){
        add('Ivo calls the animals to the open gate.',[move('ivo',place.gate),move('pip',place.meadow),move('dot',[3.6,1.6]),move('fern',[3.5,1.9])],()=>s.swapped=!!choice);
        add('Ivo admits both sheep and keeps Pip on watch.',[],()=>{s.ledger={};let n=0;steps[1].moves=['dot','fern','pip'].map(id=>{
          const type=s.actors[id].kind, admitted=type==='sheep';s.ledger[id]=type+(admitted?' · pen':' · outside');
          return move(id,admitted?[5.3,.8+(n++)*1.1]:[3.4,1.5]);
        })});
        result='Dot and Fern entered the sheep pen. Pip stayed outside. Collar colours did not change the type rule.';
      } else if(op==='sequence'){
        const order=choice===1?['fern','dot']:['dot','fern'];s.order=[];
        for(const [i,id] of order.entries()){
          add('Pip goes to '+names[id]+'.',[move('pip',s.actors[id].p.slice())]);
          add(names[id]+' follows Pip into the pen.',[move('pip',place.gate,[5,1+i*.6]),move(id,place.gate,[5.45,1+i*.6])],null,()=>s.order.push(id));
        }result='Arrival order: '+order.map(x=>names[x]).join(' → ')+'.';
      }
      run={steps,index:-1,op,choice,mark,finish:()=>result,racing:false,track:false};advance();return true;
    }
    function advance(){
      run.index++;
      if(run.index===run.steps.length){
        const g=s.garden;
        if(g&&['mark','graze'].includes(run.op)){
          const before=backup.garden||IslandActs.garden();g.inscriptions||=Array(40).fill(null);
          g.tiles.forEach((material,i)=>{
            if(material!==before.tiles[i]||g.remaining[i]!==before.remaining[i])
              g.inscriptions[i]=run.op==='mark'?run.mark:null;
          });g.revision++;
        }
        status=run.finish();s.receipts.push({op:run.op,mark:run.mark,result:status,...(run.target?{target:run.target}:{})});s.receipts=s.receipts.slice(-32);run=null;return}
      const p=run.steps[run.index];status=p.text;p.enter?.();run.elapsed=0;
      run.paths=p.moves.map(m=>{let at=s.actors[m.id].p;const pts=[];for(const target of m.points){pts.push(...route(at,target));at=target}return {id:m.id,pts}});
    }
    function tick(dt){
      if(!run)return;run.elapsed+=dt;
      for(const walk of run.paths){
        const a=s.actors[walk.id],speed=['pip','moss'].includes(walk.id)?2.8:1.85;
        let remaining=dt*speed;const pending=walk.pts.length>0;
        while(remaining>0&&walk.pts.length){const goal=walk.pts[0],dx=goal[0]-a.p[0],dz=goal[1]-a.p[1],d=Math.hypot(dx,dz);
          if(d>.0001)a.heading=Math.atan2(dx,dz);
          if(d<=remaining){a.p=[...goal];remaining-=d;walk.pts.shift()}else{a.p=[a.p[0]+dx/d*remaining,a.p[1]+dz/d*remaining];remaining=0}
        }
        a.walking=!!walk.pts.length;
        if(pending&&!a.walking&&run.racing)s.race[walk.id]=run.elapsed-remaining/speed;
      }
      if(run.track&&distance(s.trail.at(-1),s.actors.ivo.p)>.31)s.trail.push([...s.actors.ivo.p]);
      if(run.elapsed>=.62&&run.paths.every(p=>!p.pts.length)){run.steps[run.index].leave?.();advance()}
    }
    return {act,start,tick,get before(){return backup},get subject(){
      const m=run?.paths.find(p=>p.pts.length);return m?{id:m.id,point:m.pts.at(-1)}:null
    },get state(){return s},get busy(){return !!run},get status(){return status},get canUndo(){return !!backup},
      undo(){if(!backup)return;s=backup;backup=null;run=null;status='Restored the island to before the last action.'}};
  }
  return {engine,site,initial,cards,place,names};
})();
if(typeof module!=='undefined')module.exports=IslandWorld;
