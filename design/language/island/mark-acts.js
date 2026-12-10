// A working allotment at the orchard. A cell is soil, a crop, a barrier or a
// crossing. An animal's reachable food is computed from the actual field.
const IslandActs=(()=>{
  const W=8,H=5,N=W*H,entry=23,centre=19;
  const xy=i=>[-4.8+(i%W)*.52,1.22+Math.floor(i/W)*.52];
  const all=Array.from({length:N},(_,i)=>i),row=y=>all.filter(i=>Math.floor(i/W)===y);
  function garden(){return {tiles:all.map(i=>i===12||i===27?'crop':'soil'),remaining:Array(N).fill(1),stock:0,mould:false,casts:0,reserved:-1,rule:'crop',revision:0}}
  function reach(g){
    const queue=[entry],prev=new Map([[entry,-1]]);
    for(let i=0;i<queue.length;i++){const k=queue[i];for(const j of [k-W,k+W,k-1,k+1]){
      if(j<0||j>=N||Math.abs(j%W-k%W)>1||prev.has(j)||['water','fence','void','stake'].includes(g.tiles[j]))continue;
      prev.set(j,k);queue.push(j);
    }}return prev;
  }
  function harvest(g){
    const prev=reach(g),food=[...prev.keys()].find(i=>g.tiles[i]==='crop');
    if(food===undefined)return {route:[entry],eat:-1};
    const route=[];for(let i=food;i!==-1;i=prev.get(i))route.unshift(i);return {route,eat:food};
  }
  const authored=new Map();
  function define(n,title,actor,action){authored.set('m'+n,{title,actor,action})}
  function context(g,s){
    const set=(ids,v)=>{for(const i of ids)if(i>=0&&i<N&&(i!==g.reserved||v==='void')){g.tiles[i]=v;g.remaining[i]=1}};
    const replace=(a,b)=>set(all.filter(i=>g.tiles[i]===a),b);
    const line=(a,b)=>all.filter(i=>i>=a&&i<=b);
    return {g,s,set,replace,line};
  }
  define(49,'Form a reusable clay mould','ivo',({g,set})=>{g.mould=true;set([9],'mould');return 'The mould stays at the workbench. The Impression can now cast a tile.'});
  define(50,'Press a tile into the mould','ivo',({g,set})=>{if(!g.mould)return 'No mould at the bench. Use The Mold first.';g.casts++;set([10],'cast');return 'A separate fired tile remains beside the reusable mould.'});
  define(51,'Inspect the remains of the firing','nell',({g,set})=>{if(!g.casts)return 'Nell found no cast to attest. Nothing entered the register.';g.attested=g.casts;set([11],'stake');return 'Nell recorded '+g.attested+' fired tile(s) from the surviving casts.'});
  define(52,'Support the parcel on a temporary trestle','ivo',({g,set})=>{g.support=!g.support;set([17],g.support?'bridge':'soil');g.parcelCell=17;return g.support?'The parcel rests on a trestle. Repeat to pull it away.':'The support came away. The parcel dropped to the ground.'});
  define(53,'Declare the cottage open','nell',({s,g,set})=>{s.door=true;g.rightOfWay=true;set([entry],'bridge');return 'Nell declared a right of way and opened the cottage latch. Pip can enter on his next visit.'});
  define(54,'Reuse a discarded tile as a crossing','ivo',({g,set})=>{if(!g.casts)return 'There is no fired tile to reuse. Make an impression first.';g.casts--;set([10],g.casts?'cast':'soil');set([18],'bridge');return 'One fired tile has become a crossing in the allotment.'});
  define(55,'Walk the written instruction','ivo',({g,set})=>{set([23,22,21],'path');g.walk=[23,22,21];return 'Ivo walked the three positions specified by the written route.'});
  define(56,'Pull the irrigation stop','nell',({set})=>{set([2,10,18,26,34],'water');set([3,11,19,27,35],'crop');return 'One opened sluice flooded a channel and watered the adjoining crop row.'});
  define(57,'Fence off an imagined pond','nell',({g,set})=>{g.imaginary=true;set([9,10,11,17,19,25,26,27],'fence');return 'The ground is dry. The real fence still diverts the sheep.'});
  define(58,'Mark the road that could have been taken','ivo',({g,set})=>{set([23,22,21,20,19],'path');set([13,14,15],'stake');g.walk=[23,22,21,20,19];return 'Ivo took the lower road; survey stakes preserve the alternative.'});
  define(59,'Propagate the exceptional seed','nell',({g,set})=>{set(all.filter(i=>i%3===1),'crop');g.seedStride=3;return 'Every third planting position now carries the exceptional seed.'});
  define(60,'Swing the joint in the dividing fence','ivo',({g,set})=>{g.joint=!g.joint;set([4,12,20,28,36],'fence');set([g.joint?20:28],'bridge');return 'The whole divider now has one passable joint at plot '+(g.joint?21:29)+'.'});
  define(61,'Divide an uneven harvest','nell',({g,set})=>{const l=all.filter(i=>i%W<4&&g.tiles[i]==='crop'),r=all.filter(i=>i%W>=4&&g.tiles[i]==='crop');g.stock+=l.length;set(l,'soil');return 'The west half yielded '+l.length+' portions; '+r.length+' crops remain in the east.'});
  define(62,'Reserve a vacant planting bed','nell',({g,set})=>{g.reserved=centre;set([centre],'void');return 'The central bed is reserved and ordinary planting skips it.'});
  define(63,'Reverse the field drain','ivo',({g,set})=>{g.gravity=g.gravity===-1?1:-1;set([8,16,24],'channel');set([g.gravity<0?0:32],'water');return 'The drain emptied into the '+(g.gravity<0?'upper':'lower')+' basin.'});
  define(64,'Change the rule for the next sowing','nell',({g,set})=>{g.rule=g.rule==='crop'?'orchard':'crop';set([1],g.rule);return 'Future seed placements now produce '+g.rule+'.'});
  define(65,'Plough out and return in the next bed','ivo',({g,set})=>{g.walk=[...row(1),...row(2).reverse()];set(g.walk,'furrow');return 'Two adjacent beds were ploughed in opposite directions.'});
  define(66,'Build a four-line sheepfold','ivo',({g,set})=>{set([9,10,11,12,17,20,25,26,27,28],'fence');set([20],'path');set([18],'crop');return 'Four lines enclose a fold with an entrance and food inside.'});
  define(67,'Turn the planting plan a half-turn','nell',({g})=>{g.tiles.reverse();return 'The entire existing planting plan has turned 180 degrees.'});
  define(68,'Unfold a planted line into a bed','nell',({set})=>{set([...row(2),...row(3)],'crop');return 'A line of planting has opened into two full rows of forage.'});
  define(69,'Walk every row in alternating directions','ivo',({g,set})=>{g.walk=[0,7,15,8,16,23,31,24,32,39];set(g.walk,'path');return 'Ivo traversed five rows, reversing direction at each end.'});
  define(70,'Open a gap large enough to inhabit','ivo',({g,set})=>{set([10,11,12,18,20,26,27,28],'stake');set([20,19],'path');g.walk=[20,19];return 'Ivo stood inside the opening between the stakes.'});
  define(71,'Sow the same bed under its current rule','nell',({g,set})=>{set(row(3).filter((_,i)=>i%(g.seedStride||1)===0),g.rule);return 'The repeated sowing produced a row of '+g.rule+'. Change the rule and repeat.'});
  define(72,'Pivot the divider between two fields','ivo',({g,set})=>{set(row(2),'soil');set([3,11,19,27,35],'fence');g.walk=[11,19,27];return 'A horizontal division became a vertical one.'});
  define(73,'Replant within the existing boundary','nell',({g,set})=>{const ids=all.filter(i=>i%8>1&&i%8<6&&i>8&&i<32);set(ids,g.rule);return 'The interior was replanted, leaving the outer plots intact.'});
  define(74,'Build one crossing from stone and timber','ivo',({set})=>{set([19,21],'cast');set([20,22],'bridge');return 'Stone slabs and timber spans now form one continuous crossing.'});
  define(75,'Carry an orchard cutting into the allotment','nell',({set})=>{set([30],'orchard');return 'An orchard cutting is established in the east bed.'});
  define(76,'Make the pictured crossing passable','ivo',({g,set})=>{set([6,14,22,30,38],'water');set([22],'bridge');g.walk=[23,22,21];return 'Ivo crossed the new plank over the water channel.'});
  define(77,'Plant what the transfer leaves over','nell',({g,set})=>{set([13],'orchard');set([14,15],'crop');g.stock++;return 'The transplanted tree yielded two forage beds and one spare portion.'});
  define(78,'Test the painted crossing','ivo',({g,set})=>{set([22],'water');set([23],'stake');g.walk=[23];return 'Ivo stopped at the bank. The painted crossing cannot carry weight.'});
  define(79,'Trace the missing part of the crossing','ivo',({set})=>{set([17,18,20,21],'bridge');set([19],'void');return 'The missing central span breaks the crossing.'});
  define(80,'Keep two crops side by side','nell',({set})=>{set(row(1),'orchard');set(row(2),'crop');return 'Trees and sheep forage coexist in adjacent rows.'});
  define(81,'Move the playable edge','ivo',({g,set})=>{const c=g.edge??4;set(all.filter(i=>i%8===c),'soil');g.edge=(c+1)%7;set(all.filter(i=>i%8===g.edge),'fence');return 'Ivo shifted the field boundary by one plot.'});
  define(82,'Remove the only playable crossing','ivo',({set})=>{set([6,14,22,30,38],'water');return 'A continuous channel cuts the entrance off from the west beds.'});
  define(83,'Lay out two sides of a court','nell',({g,set})=>{set(row(2),'path');g.walk=[16,23];set([8,31],'stake');return 'A centre line and opposing posts now locate the two sides.'});
  define(84,'Set and lift a temporary enclosure','ivo',({g,set})=>{g.temporary=!g.temporary;set([13,14,15,21,29,30,31],g.temporary?'fence':'soil');return g.temporary?'The temporary boundary is in force.':'The temporary boundary has been lifted.'});
  define(85,'Weight the sowing die','nell',({g,set})=>{g.odds=g.odds===.75?.25:.75;const planted=row(0).filter(()=>Math.random()<g.odds);set(planted,'crop');return 'Sowing probability is '+g.odds*100+'%. This throw planted '+planted.length+' beds.'});
  define(86,'Shift the line when Ivo reaches it','ivo',({g,set})=>{const k=g.line??20;set([k],'path');g.line=k===22?19:k+1;set([g.line],'stake');g.walk=[k];return 'At the boundary Ivo moved its marker to the next plot.'});
  define(87,'Open a passage between two fences','ivo',({set})=>{set([3,11,27,35,5,13,29,37],'fence');set([19,20,21],'path');return 'The two fenced fields share an open interval in their middle row.'});
  define(88,'Let the visitor set the planting rule','ivo',({g,set})=>{g.rule='orchard';set([31],'orchard');return 'Ivo introduced orchard planting. The next repeated sowing uses his rule.'});
  define(89,'Reorder the stock already on the land','nell',({g})=>{g.tiles.unshift(g.tiles.pop());return 'Every plot moved one position; the inventory totals are conserved.'});
  define(90,'Give an empty plot an address','ivo',({g,set})=>{g.reserved=6;set([6],'void');g.walk=[7];return 'Ivo visited the marked address. The plot beside him is empty.'});
  define(91,'Speak the word that releases the latch','nell',({s})=>{s.door=!s.door;return 'The word switched the physical cottage door '+(s.door?'open.':'closed.')});
  define(92,'Fit the river and field edges together','ivo',({set})=>{set([2,10,11,19,27,28,36],'water');set([3,12,20,29,37],'crop');return 'The planted bank follows every turn of the channel.'});
  define(93,'Let two keepers answer at one boundary','nell',({s,set})=>{s.address='moss';set([19],'stake');set([20],'crop');return 'Nell marked the boundary; Ivo’s adjoining bed stays productive. Moss holds the named address.'});
  define(94,'Cast a tool for stamping furrows','ivo',({g,set})=>{g.mould=true;g.rule='furrow';set([9],'mould');return 'The new furrow stamp changes what the next sowing can produce.'});
  define(95,'Give the two fields different rules','nell',({g,set})=>{set(all.filter(i=>i%8<4),'orchard');set(all.filter(i=>i%8>=4),g.rule==='orchard'?'crop':g.rule);return 'The west grows trees; the east keeps a different planting rule.'});
  define(96,'Leave a bed for the next maker','ivo',({g,set})=>{set(row(4),'furrow');g.reserved=39;set([39],'void');return 'The last bed is unfinished and reserved for a future addition.'});
  // Named workshop signs on V023. These are authored uses of the printed glosses.
  function workshop(n,title,actor,action,note){
    authored.set('v023-'+String(n).padStart(2,'0'),{title,actor,action,note:note||title+'.'});
  }
  workshop(1,'Cut an opening in the western fence','ivo',({g,set})=>{set([3,11,19,27,35],'fence');set([19],'path');g.walk=[20,19,18];return 'Ivo cut the west divider and walked through its opening.'});
  workshop(2,'Survey the unused fork','nell',({s,g,set})=>{const k=s.sign==='orchard'?14:9;set([k],'stake');g.walk=[k];return 'Nell surveyed the alternative to the current signpost route.'});
  workshop(3,'Lay out a temporary pasture game','nell',({g,set})=>{set([9,14,25,30],'stake');g.walk=[9,14,30,25,9];return 'Nell walked the limits of the four-post playing field.'});
  workshop(4,'Admit the flock to the inner ring','ivo',({g,set})=>{set([10,11,12,17,21,26,27,28],'fence');set([21],'bridge');set([19],'crop');g.shepherd='pip';return 'The ring has one public entrance and a private forage bed.'});
  workshop(5,'Translate orchard stock into portions','nell',({g,set})=>{const trees=all.filter(i=>g.tiles[i]==='orchard');if(!trees.length)return 'No orchard stock is available for conversion.';set(trees,'crop');g.stock+=trees.length;return trees.length+' orchard plots became forage and yielded portions for the store.'});
  workshop(6,'Execute the current planting rule','ivo',({g,set})=>{set([19],g.rule);return 'Ivo applied the recorded rule to the central bed: '+g.rule+'.'});
  workshop(7,'Plant a living roof on the fold','nell',({set})=>{set([9,10,11,12],'orchard');set([17,20],'stake');return 'The imagined roof became a row of shade trees over the fold.'});
  workshop(8,'Return saved seed to its first bed','nell',({g,set})=>{if(g.stock<1)return 'One stored portion is needed to close the seed loop.';g.stock--;set([12],'crop');return 'One stored portion was resown at the original food bed.'});
  workshop(9,'Inspect the bed from opposite banks','ivo',({g})=>{g.walk=[17,21];g.survey=[g.tiles[17],g.tiles[21]];return 'Two bank readings: '+g.survey.join(' / ')+'.'});
  workshop(10,'Cross two irrigation flows','ivo',({set})=>{set([2,10,18,26,34,16,17,19,20,21,22,23],'channel');set([18],'water');return 'Two shallow cuts meet at one flooded junction.'});
  workshop(11,'Plant a fork with two viable ends','nell',({set})=>{set([20,12,28],'path');set([11,27],'crop');return 'The sheep can seek either crop after the fork.'});
  workshop(12,'Save the current planting plan','nell',({g,set})=>{g.archived=g.tiles.slice();set([0],'stake');return 'Nell filed a copy of all forty plots. Errata can restore a changed bed.'});
  workshop(13,'Join two interrupted timber spans','ivo',({set})=>{set([16,17,18,20,21,22],'bridge');set([19],'cast');return 'A stone joint reconnects two timber spans.'});
  workshop(14,'Replay the previous working route','ivo',({g})=>{if(!g.lastWalk?.length)return 'No route has been recorded yet.';g.walk=g.lastWalk.slice();return 'Ivo replayed the recorded route through the current field.'});
  workshop(15,'Let irrigation reclaim one tilled bed','nell',({g,set})=>{const k=all.find(i=>g.tiles[i]==='furrow');if(k===undefined)return 'No furrow is available to dissolve.';set([k],'water');return 'The first tilled furrow filled with water.'});
  workshop(16,'Frame the eastern quarter for inspection','nell',({g})=>{g.walk=[14,15,31,30];const count=all.filter(i=>i%8>5&&g.tiles[i]==='crop').length;g.framed=count;return 'Nell counted '+count+' crops inside the fixed eastern frame.'});
  workshop(17,'Unlatch the cottage door','ivo',({s})=>{s.door=true;return 'Ivo unlatched the cottage door. Pip can cross it.'});
  workshop(18,'Raise the parcel onto a loading stand','ivo',({g,set})=>{set([14,15],'bridge');g.parcelCell=15;g.support=true;return 'Two timber steps raise the parcel above the allotment floor.'});
  workshop(19,'Give collar holders entry to the cottage','nell',({s})=>{s.auto=true;s.door=false;return 'The cottage is closed; the next dog arrival can release its latch.'});
  workshop(20,'Equip the bench with a mould and seed stamp','ivo',({g,set})=>{g.mould=true;g.seedStride=2;g.rule='crop';set([8,9],'mould');return 'The bench can cast tiles and plant alternate beds.'});
  workshop(21,'Enclose a self-contained growing bed','nell',({set})=>{set([10,11,12,18,20,26,27,28],'fence');set([19],'orchard');return 'A tree grows inside a closed eight-sided boundary.'});
  workshop(22,'Flood the lowest planting row','nell',({g,set})=>{set(row(g.gravity===-1?0:4),'water');return 'Rain pooled at the low end selected by the drain rule.'});
  workshop(23,'Bury the old surface beneath fresh soil','ivo',({g,set})=>{g.buried=g.tiles.slice();set(row(2),'soil');return 'A fresh surface covers the middle row; its earlier layer is retained.'});
  workshop(24,'Carry a seed down the watercourse','nell',({g,set})=>{const water=all.filter(i=>g.tiles[i]==='water');if(!water.length)return 'There is no current until a bed contains water.';const k=water.at(-1);set([Math.min(39,k+1)],'crop');return 'A seed settled downstream of the last flooded plot.'});
  workshop(25,'Inspect every approach to the sheep gate','nell',({g})=>{g.walk=[15,22,31];const p=harvest(g);g.observations=p.route;return p.eat<0?'The three approaches expose no accessible forage.':'Nell resolved a reachable crop at bed '+(p.eat+1)+' from three viewpoints.'});
  workshop(26,'Mirror the west crop layout in the east','ivo',({g})=>{for(let y=0;y<5;y++)for(let x=0;x<4;x++)g.tiles[y*8+7-x]=g.tiles[y*8+x];return 'The eastern beds now reflect the western arrangement.'});
  workshop(27,'Plant the negative of the west field','nell',({g})=>{for(let y=0;y<5;y++)for(let x=0;x<4;x++)g.tiles[y*8+7-x]=g.tiles[y*8+x]==='crop'?'soil':'crop';return 'Only the reflected gaps became crops.'});
  workshop(28,'Expose the previous soil layer','ivo',({g})=>{if(!g.buried)return 'No earlier layer has been buried. Use Strata first.';for(const i of row(2))g.tiles[i]=g.buried[i];return 'The previous middle row is exposed again.'});
  workshop(29,'Print a row of tiles from the mould','ivo',({g,set})=>{if(!g.mould)return 'The print run needs a mould.';set(row(0),'cast');g.casts+=8;return 'Eight cast tiles entered stock from one mould.'});
  workshop(30,'Flag the margin beside reachable food','nell',({g,set})=>{const k=harvest(g).eat;if(k<0)return 'No accessible food was available to annotate.';const edge=Math.floor(k/8)*8;set([edge],'stake');g.walk=[edge];return 'A margin stake indexes the row containing accessible forage.'});
  workshop(31,'Restore the first discrepancy in the archive','ivo',({g})=>{if(!g.archived)return 'Archive a planting plan before correcting a discrepancy.';const k=all.find(i=>g.tiles[i]!==g.archived[i]);if(k===undefined)return 'The field agrees with the stored plan.';g.tiles[k]=g.archived[k];return 'Ivo restored bed '+(k+1)+' to its archived material.'});
  workshop(32,'Catalogue the foods available today','nell',({g})=>{g.foodIndex=all.filter(i=>g.tiles[i]==='crop');return 'The food index records beds '+(g.foodIndex.map(i=>i+1).join(', ')||'none')+'.'});
  workshop(33,'Test a grazing route before releasing Dot','nell',({g})=>{const trial=harvest(g);g.predicted=trial.eat;return trial.eat<0?'The trial predicts no meal.':'Nell predicts bed '+(trial.eat+1)+'. Release Dot to check.'});
  workshop(34,'Move the two goals to opposing corners','ivo',({g,set})=>{set([0,39],'stake');g.walk=[0,39];return 'The full diagonal now separates the two goalposts.'});
  workshop(35,'Edit the route around remaining crops','nell',({g})=>{g.walk=all.filter(i=>g.tiles[i]==='crop').slice(0,6);return 'The remaining crop positions selected '+g.walk.length+' stops for the walk.'});
  workshop(36,'Turn the last walking trace into a path','ivo',({g,set})=>{if(!g.lastWalk?.length)return 'Walk a route before making it permanent.';set(g.lastWalk,'path');return 'The previously recorded movement now survives as a cleared path.'});
  workshop(37,'Send the sheepdog to gather at the food gate','nell',({g,s})=>{s.address='moss';g.shepherd='moss';return 'Moss is assigned to accompany the next grazing test.'});
  workshop(38,'Protect the registered crop from replanting','nell',({g})=>{const k=g.foodIndex?.[0];if(k===undefined)return 'Register a crop using Database first.';g.reserved=k;return 'The institution reserved registered bed '+(k+1)+' from ordinary writes.'});
  workshop(39,'Refit the planting stamp for trees','ivo',({g,set})=>{set([8],'mould');g.rule='orchard';g.seedStride=2;return 'The stamp now places trees on alternating plots.'});
  workshop(40,'Try the other food source','nell',({g})=>{const foods=all.filter(i=>g.tiles[i]==='crop');const k=foods.find(i=>i!==harvest(g).eat);if(k===undefined)return 'No second crop exists.';g.walk=[k];return 'Nell visited the crop that Dot’s first-choice route would miss.'});

  // For unglossed editions the left/right and vertical mass of the actual cut
  // determine placement, planting density, gate position and walking order.
  const studies=[
    [/threshold|door|portal|arch|passage|cut|house of rules/i,'Set an entrance','ivo','gate'],
    [/ladder|climb|bridge|splice|across/i,'Lay a crossing','ivo','bridge'],
    [/optic|lens|view|camera|eye|watch|revelation|facet/i,'Survey a bed and mark the best forage','nell','survey'],
    [/loop|refrain|repeat|orbit|circle|vortex|recurs/i,'Work a returning circuit','ivo','loop'],
    [/water|weather|current|wave|sea|fluid|thermal|flow|stream/i,'Route irrigation through a bed','ivo','water'],
    [/film|video|sequence|playback|rec$|stanza/i,'Visit plots as an ordered shot list','nell','sequence'],
    [/line variation|path|route|board position|controller|play|pursuit/i,'Set a traversable course','ivo','path'],
    [/archive|database|specimen|register|inventory|annotat|wordmark|letter|text|title|masthead/i,'Sample and register a harvest','nell','sample'],
    [/branch|otherwise|altern|subjunct|variation|variant|fork|divid/i,'Choose between two sowing sites','nell','branch'],
    [/layer|overlap|strata|palimpsest|nested|cluster|room/i,'Plant a second layer beside an existing bed','nell','layer'],
    [/build|construction|code|make|tool|system|institution|rule/i,'Fit a planting tool to the next sowing','ivo','tool'],
    [/shelter|world|terrarium|globe|planet|sphere|habitat/i,'Enclose a grazing habitat','ivo','enclose'],
    [/mirror|reflect|negative|repulsion|wedge|shift|revers/i,'Exchange the contents of two beds','nell','exchange'],
    [/swarm|network|constellation|signal|encounter|inhabitant/i,'Call the flock to a feeding station','nell','feed']
  ];
  const base={evidence:'sample',reverse:'exchange',index:'survey',facet:'survey',door:'gate',branch:'branch',translate:'bridge',return:'tool',compare:'sample',register:'sample',sequence:'sequence'};
  const verbs={sample:'Measure the standing crop',exchange:'Exchange two plots',survey:'Survey a food source',gate:'Set a field gate',branch:'Choose a planting site',bridge:'Build a crossing',tool:'Set the tool for the next planting',sequence:'Walk a survey transect'};
  const cache=new Map(),canvas=document.createElement('canvas');canvas.width=canvas.height=96;
  const ctx=canvas.getContext('2d',{willReadFrequently:true});
  function profile(m){
    ctx.clearRect(0,0,96,96);ctx.save();ctx.scale(.5,.5);
    for(const path of m.paths)if(path)ctx.fill(new Path2D(path),'evenodd');ctx.restore();
    const bytes=ctx.getImageData(0,0,96,96).data;let mass=0,xsum=0,ysum=0;
    const bands=Array(8).fill(0);
    for(let i=0;i<9216;i++){const a=bytes[i*4+3]/255,x=i%96,y=Math.floor(i/96);mass+=a;xsum+=a*x;ysum+=a*y;bands[Math.floor(x/12)]+=a}
    const x=xsum/Math.max(1,mass)/95,y=ysum/Math.max(1,mass)/95,cover=mass/9216;
    return {x,y,cover,bands:bands.map(n=>n/1152)};
  }
  function makeStudy(m){
    const v=profile(m),spec=studies.find(r=>r[0].test(m.name)),kind=spec?.[3]||base[IOW_DATA.critics[m.id].operator];
    const title=spec?.[1]||verbs[kind],actor=spec?.[2]||'ivo';
    const cx=Math.min(7,Math.floor(v.x*8)),cy=Math.min(4,Math.floor(v.y*5)),k=cy*8+cx;
    const order=v.bands.map((n,i)=>[n,i]).sort((a,b)=>b[0]-a[0]).map(([n,i])=>Math.min(4,Math.floor(n*5))*8+i);
    const width=1+Math.floor(5*v.cover),density=Math.round(100*v.cover);
    const note='Island study from the traced cut: '+density+'% ink, balance '+Math.round(v.x*100)+'% across / '+Math.round(v.y*100)+'% down. The balance locates bed '+(k+1)+'; ink in eight vertical bands ranks the working sites.';
    function action({g,s,set}){
      const primary=order[0],secondary=order[1],target=order.slice(0,width+1);
      g.workSite=k;g.rate=v.cover;
      switch(kind){
        case 'gate':set(all.filter(i=>i%8===cx),'fence');set([k],'bridge');g.walk=[k];return 'A single opening through column '+(cx+1)+' admits animals at bed '+(k+1)+'.';
        case 'bridge':set(all.filter(i=>Math.floor(i/8)===cy),'water');set([k,primary],'bridge');g.walk=[k];return 'Ivo bridged the new channel at bed '+(k+1)+'.';
        case 'water':set(target,'water');set(target.map(i=>(i+8)%N),'crop');return target.length+' basins received water; the adjoining beds grew forage.';
        case 'survey':{const found=target.filter(i=>g.tiles[i]==='crop');g.observations=found;g.walk=target;g.perch=k;return 'Nell inspected '+target.length+' sites and located '+found.length+' forage beds.'}
        case 'loop':g.walk=[k,...target,k];set(target,'furrow');return 'Ivo returned to his starting bed after cultivating '+target.length+' sites.';
        case 'sequence':g.walk=[...order];set([order.at(-1)],'stake');return 'Nell walked the eight ranked beds. The last observation is staked.';
        case 'path':g.walk=[entry,...target,k];set(g.walk,'path');return 'Ivo cleared a course from the gate through '+target.length+' selected beds.';
        case 'sample':{g.walk=[k,primary];let amount=0;for(const i of target){if(g.tiles[i]==='crop'){const take=g.remaining[i]*v.cover;g.remaining[i]-=take;amount+=take}else if(g.tiles[i]==='soil'){g.tiles[i]='core';g.remaining[i]=1-v.cover}}g.stock+=amount;g.sample={cell:k,portion:v.cover,yield:amount};return 'The harvest sample took '+density+'% portions from '+target.length+' candidate beds. Yield: '+amount.toFixed(2)+'.'}
        case 'branch':{const dest=g.tiles[primary]==='soil'?primary:secondary;set([dest],g.rule);g.walk=[dest];return 'Nell planted bed '+(dest+1)+' after checking the first candidate.'}
        case 'layer':set([k],'orchard');set(target.filter(i=>i!==k),'crop');return 'A tree at bed '+(k+1)+' and an understorey of forage occupy adjacent plots.';
        case 'tool':g.rule=v.x>.5?'orchard':'furrow';g.seedStride=width;set([k],'mould');return 'The tool uses '+g.rule+' at an interval of '+width+' on the next sowing.';
        case 'enclose':set(all.filter(i=>Math.abs(i%8-cx)+Math.abs(Math.floor(i/8)-cy)===2),'fence');set([k],'crop');return 'The fence redirects grazing around a new food bed.';
        case 'exchange':{const other=k===primary?secondary:primary;[g.tiles[k],g.tiles[other]]=[g.tiles[other],g.tiles[k]];g.walk=[k,other];return 'Nell exchanged the material at beds '+(k+1)+' and '+(other+1)+'.'}
        case 'feed':set(target,'crop');s.address=v.x>.5?'moss':'pip';g.shepherd=s.address;return 'Fresh forage and a named sheepdog are ready for the grazing test.';
      }
    }
    return {title,actor,action,note,profile:v};
  }
  function get(m){if(authored.has(m.id))return authored.get(m.id);if(!cache.has(m.id))cache.set(m.id,makeStudy(m));return cache.get(m.id)}
  return {get,garden,context,harvest,xy,entry};
})();
