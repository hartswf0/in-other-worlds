// Resolve a screen hit into a binding for the existing simulation.
// Never edit a cached plate score. A row moves as one pattern, including its walks.
const IslandTargets = (() => {
  const {names, place} = IslandWorld;
  const {isBed,bed,label} = IslandScoreRunner;
  const pairs = [['nell','ivo'],['pip','moss'],['dot','fern']];
  const types = ['keeper','dog','sheep'];
  const fixtures = {parcel:'Parcel',cottage:'Cottage',dock:'Jetty',bell:'Bell',fork:'Fork',orchard:'Orchard',
    hill:'Beacon',pen:'Pen',gate:'Gate',meadow:'Meadow',yard:'Yard'};
  const sites = {cottage:['latch','auto','shutter','porch','inside','window','sill'],parcel:['carry','parcel','unload'],dock:['dock'],pen:['pen','gate']};
  const fixed = {m52:'parcel','v023-18':'parcel',m53:'cottage',m91:'cottage','v023-17':'cottage','v023-19':'cottage','v023-37':'gate'};
  const dogs = {m93:'moss','v023-04':'pip','v023-37':'moss'};
  // Workshop closures use numeric plot indices. The first cell is the handle.
  // Dynamic searches, stocks, archives and field-wide transforms keep their domain.
  const line=(start,n,step=1)=>Array.from({length:n},(_,i)=>start+i*step);
  const row=y=>line(y*8,8), column=x=>line(x,5,8);
  const local = {
    m49:[9],m50:[10],m51:[11],m52:[17],m54:[18],m55:[23,22,21],
    m56:[...column(2),...column(3)],m57:[9,10,11,17,19,25,26,27],
    m58:[23,22,21,20,19,13,14,15],m60:column(4),m62:[19],m63:column(0),m64:[1],
    m65:[...row(1),...row(2)],m66:[9,10,11,12,17,20,25,26,27,28,18],
    m68:[...row(2),...row(3)],m70:[10,11,12,18,19,20,26,27,28],m71:row(3),
    m73:[10,11,12,13,18,19,20,21,26,27,28,29],m74:[19,20,21,22],m75:[30],
    m76:[22,6,14,30,38,23,21],m77:[13,14,15],m78:[22,23],m79:[19,17,18,20,21],
    m80:[...row(1),...row(2)],m82:column(6),m83:[...row(2),8,31],
    m84:[13,14,15,21,29,30,31],m85:row(0),m87:[19,20,21,3,11,27,35,5,13,29,37],
    m88:[31],m90:[6,7],m92:[2,10,11,19,27,28,36,3,12,20,29,37],m93:[19,20],m94:[9],m96:row(4),
    'v023-01':[19,3,11,27,35,20,18],'v023-03':[9,14,25,30],'v023-04':[10,11,12,17,21,26,27,28,19],
    'v023-06':[19],'v023-07':[9,10,11,12,17,20],'v023-08':[12],'v023-09':[17,21],
    'v023-11':[20,12,28,11,27],'v023-12':[0],'v023-13':line(16,7),
    'v023-18':[15,14],'v023-20':[8,9],'v023-21':[19,10,11,12,18,20,26,27,28],
    'v023-23':row(2),'v023-28':row(2),'v023-29':row(0),'v023-39':[8]
  };
  const cache = new Map();
  function describe(mark) {
    if(cache.has(mark.id))return cache.get(mark.id);
    const rule=IslandActs.get(mark), tokens=rule.commands?.flat()||[];
    const cells=rule.commands?[...new Set(tokens.filter(isBed).map(bed))]:local[mark.id]||[];
    const roles=[rule.actor,dogs[mark.id],...tokens].filter(key=>Object.hasOwn(names,key));
    const places=Object.keys(fixtures).filter(key=>fixed[mark.id]===key||
      (sites[key]||[key]).some(word=>key==='orchard'
        ?rule.commands?.some(cmd=>cmd.slice(1).includes(word)):tokens.includes(word)));
    const field=!cells.length&&!places.length&&!roles.some(id=>!pairs[0].includes(id));
    const info={rule,cells,roles,places,field};
    cache.set(mark.id,info);
    return info;
  }
  function matches(mark,hit) {
    const {roles,places,cells,field}=describe(mark);
    if(hit.actor)return pairs.some(pair=>pair.includes(hit.actor)&&roles.some(id=>pair.includes(id)));
    if(hit.place)return places.includes(hit.place);
    return hit.bed!=null&&(cells.length>0||field);
  }
  function labelOf(hit) {
    return hit.actor?names[hit.actor]:hit.place?fixtures[hit.place]:label(hit.bed);
  }
  function hint(marks) {
    const info=marks.map(describe), choices=new Set();
    for(const {cells,field,places,roles} of info){
      if(cells.length||field)choices.add(field?'the allotment':'a bed');
      for(const p of places)choices.add('the '+fixtures[p].toLowerCase());
      for(const j of [1,2])if(roles.some(id=>pairs[j].includes(id)))choices.add('a '+types[j]);
    }
    if(!choices.size)choices.add('a keeper');
    return 'Target '+[...choices].slice(0,3).join(' or ')+'.';
  }
  function plan(marks,hit) {
    if(!hit||!marks.some(m=>matches(m,hit)))return null;
    const union=marks.flatMap(m=>describe(m).cells);
    let offset=0;
    if(hit.bed!=null&&union.length){
      const dx=i=>i%8,dy=i=>Math.floor(i/8);
      const fit=(coord,size)=>Math.min(size-1-Math.max(...union.map(coord)),
        Math.max(-Math.min(...union.map(coord)),coord(hit.bed)-coord(union[0])));
      offset=fit(dx,8)+8*fit(dy,5);
    }
    const cells=[...new Set(union.map(i=>i+offset))];
    const labelText=hit.bed!=null?(cells.length?label(cells[0])+(cells.length>1?' · '+cells.length+' beds':''):'Whole field'):labelOf(hit);
    const pair=pairs.find(pair=>pair.includes(hit.actor));
    const bindings=marks.map(mark=>{
      const {rule,cells:source,roles}=describe(mark);
      const first=pair&&roles.find(id=>pair.includes(id));
      const swap=first&&first!==hit.actor;
      const rename=id=>swap&&pair.includes(id)?pair.find(key=>key!==id):id;
      const at=i=>i+(source.length?offset:0);
      const commands=rule.commands?.map(cmd=>cmd.map(word=>isBed(word)?label(at(bed(word))):rename(word)));
      const worksite=source.length&&hit.bed!=null?IslandActs.xy(at(source[0])):
        hit.place==='parcel'?null:
        hit.place&&matches(mark,hit)?place[hit.place==='cottage'?'porch':hit.place]:IslandWorld.site(mark);
      const wording=text=>text.replace(/\b(Nell|Ivo|Pip|Moss|Dot|Fern)\b/g,name=>names[rename(name.toLowerCase())]);
      return {actor:rename(rule.actor),commands,site:worksite,at,rename,wording,
        target:{label:hit.bed!=null&&source.length?label(at(source[0])):labelText,...hit,cells:source.map(at)}};
    });
    return {bindings,cells,label:labelText};
  }
  return {matches,labelOf,hint,plan};
})();
