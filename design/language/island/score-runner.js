// Scores use the same allotment, residents and working inventory as the earlier marks.
const IslandScoreRunner=(()=>{
  const materials=new Set('soil core furrow water channel path crop orchard fence stake bridge mould cast'.split(' '));
  const isBed=v=>/^[A-H][1-5]$/.test(v);
  const bed=v=>(Number(v[1])-1)*8+v.charCodeAt(0)-65;
  const label=i=>String.fromCharCode(65+i%8)+(1+Math.floor(i/8));
  const point=v=>isBed(v)?IslandActs.xy(bed(v)):IslandWorld.place[v];
  const cache=new Map();
  function get(mark){
    if(cache.has(mark.id))return cache.get(mark.id);
    const source=IslandScores.get(mark.id);
    if(!source)throw Error('Missing island score '+mark.id);
    const commands=source.program.split(';').map(line=>line.trim().split(/\s+/));
    const lead=commands.find(([op])=>op==='lead');
    const actor=lead&&['nell','ivo'].includes(lead[1])?lead[1]:commands.some(([op])=>['survey','inspect','compare','predict','foodindex'].includes(op))?'nell':'ivo';
    const site=commands.flat().find(isBed)||lead?.[2]||'orchard';
    const rule={...source,actor,site:point(site),commands,note:'Plate reading: '+IOW_DATA.critics[mark.id].reading+'.'};
    cache.set(mark.id,rule);return rule;
  }
  function execute(command,actor,{g,s,set},motion){
    const [op,...args]=command,[a,b,c]=args,ids=args.filter(isBed).map(bed),[i,j]=ids;
    const list=ids.map(label).join(', ');
    const travel=(who,stops)=>{
      const allowed=[];
      for(const stop of stops){
        if(stop==='inside'&&!s.door){
          if(s.auto&&['pip','moss'].includes(who))s.door=true;
          else break;
        }
        if(stop==='inside')s.thresholds++;
        allowed.push(stop);
      }
      if(allowed.length)motion(who,allowed.map(point));
      return IslandWorld.names[who]+' → '+(allowed.join(' → ')||'closed latch');
    };
    if(materials.has(op)){
      const writable=ids.filter(k=>k!==g.reserved);
      set(writable,op);
      if(op==='mould'&&writable.length)g.mould=true;
      if(op==='cast')g.casts+=writable.length;
      return op+' at '+(writable.map(label).join(', ')||'no writable beds');
    }
    switch(op){
      case 'lead':return travel(a,args.slice(1));
      case 'walk':g.lastWalk=ids;return travel(actor,args);
      case 'replay':return g.lastWalk?.length?travel(a,g.lastWalk.map(label)):'Record a bed walk first.';
      case 'latch':s.door=a==='open';return 'Cottage latch '+a;
      case 'auto':s.auto=a==='on';return 'Collar release '+a;
      case 'shutter':s.shutter=a==='open';if(s.shutter)s.pantrySeen=true;return 'Side shutter '+a;
      case 'carry':{
        const at=g.parcelCell==null?IslandWorld.place[s.cargo]:IslandActs.xy(g.parcelCell);
        motion(a,[at],()=>{s.carrier=a;g.parcelCell=null});return IslandWorld.names[a]+' takes the parcel';
      }
      case 'unload':{
        if(!g.lastChoice)return 'Select a destination first';
        if(isBed(g.lastChoice))g.parcelCell=bed(g.lastChoice);else {g.parcelCell=null;s.cargo=g.lastChoice}
        s.carrier=null;g.support=false;return 'Parcel delivered to '+g.lastChoice;
      }
      case 'pavechoice':{const k=bed(g.lastChoice);set([k],'path');return g.tiles[k]+' at '+g.lastChoice}
      case 'parcel':g.parcelCell=i;g.support=['bridge','cast'].includes(g.tiles[i]);s.carrier=null;return 'Parcel placed at '+a;
      case 'address':s.address=a;g.shepherd=a;return IslandWorld.names[a]+' registered as sheepdog';
      case 'rule':g.rule=a;return 'Next planting uses '+a;
      case 'stride':g.seedStride=Number(a);return 'Planting interval '+a;
      case 'reserve':g.reserved=i;set([i],'void');return a+' protected from planting';
      case 'deposit':g.stock+=Number(a);return a+' portion added to stores';
      case 'spend':if(g.stock<Number(a))return false;g.stock-=Number(a);return a+' portion withdrawn';
      case 'choose':{const wet=['water','channel'].includes(g.tiles[i]);g.lastChoice=wet?c:b;return a+' is '+(wet?'wet':'dry')+'. '+travel(s.carrier||actor,[g.lastChoice])}
      case 'survey':case 'inspect':case 'compare':{
        const readings=ids.map(k=>({bed:label(k),material:g.tiles[k],food:g.tiles[k]==='crop'?g.remaining[k]:0}));
        g.lastSurvey=readings;g.observations=ids;
        return readings.map(r=>r.bed+' '+r.material+(r.food?' ('+r.food.toFixed(2)+' forage)':'')).join(', ');
      }
      case 'collect':{
        let amount=0;for(const k of ids){if(g.tiles[k]!=='crop'||k===g.reserved)continue;amount+=g.remaining[k];set([k],'soil')}
        g.stock+=amount;return amount.toFixed(2)+' portions harvested from '+list;
      }
      case 'swap':case 'copy':case 'shift':{
        if(j===g.reserved||(op!=='copy'&&i===g.reserved))return 'Protected plot held at '+label(g.reserved);
        const first=g.tiles[i],left=g.remaining[i];
        if(op==='swap'){g.tiles[i]=g.tiles[j];g.remaining[i]=g.remaining[j]}
        if(op==='shift')set([i],'soil');
        g.tiles[j]=first;g.remaining[j]=left;return op+' '+a+' → '+b+' ('+first+')';
      }
      case 'save':g.archives||={};g.archives[a]={tiles:g.tiles.slice(),remaining:g.remaining.slice(),reserved:g.reserved};return 'Saved field '+a;
      case 'restore':{const saved=g.archives?.[a];if(!saved)return false;g.tiles=saved.tiles.slice();g.remaining=saved.remaining.slice();g.reserved=saved.reserved;return 'Restored field '+a}
      case 'foodindex':g.foodIndex=g.tiles.flatMap((t,k)=>t==='crop'?[k]:[]);return 'Forage register: '+(g.foodIndex.map(label).join(', ')||'empty');
      case 'visitfood':case 'predict':case 'graze':{
        const test=IslandActs.harvest(g);
        if(op==='predict'){g.prediction=test.route.slice();return test.eat<0?'No reachable forage':'Predicted grazing route '+test.route.map(label).join(' → ')}
        if(test.eat<0||(op==='visitfood'&&!g.foodIndex?.includes(test.eat)))return 'No reachable registered food';
        const route=travel(a,test.route.map(label));
        if(op==='graze'){const amount=g.remaining[test.eat];g.tiles[test.eat]='soil';g.remaining[test.eat]=0;return route+'; ate '+amount.toFixed(2)+' portions'}
        return route;
      }
      default:throw Error('Unknown island instruction '+op);
    }
  }
  return {get,execute,isBed,bed,label};
})();
