const vm=require('node:vm'), fs=require('node:fs'),assert=require('node:assert');
// Run with node desk/test-targets.cjs from the site root.
global.window=global;
for(const file of ['data','marks','island/mark-scores','island/score-runner','island/mark-acts','island/world','../../desk/targets']){
 vm.runInThisContext(fs.readFileSync("design/language/"+file+".js","utf8"),{filename:file});
}
function play(mark,hit,engine=IslandWorld.engine(),plan=null){
 const binding=plan||(hit?IslandTargets.plan([mark],hit)?.bindings[0]:null);
 if(hit)assert(binding);
 engine.act(mark,false,binding);
 for(let i=0;i<5000&&engine.busy;i++)engine.tick(.12);
 assert(!engine.busy,mark.id);
 const s=engine.state;
 assert(s.garden.tiles.length===40&&s.garden.remaining.length===40);
 assert(Object.values(s.actors).every(a=>a.p.length===2&&a.p.every(Number.isFinite)));
 assert(s.garden.inscriptions.length===40);
 for(const i of [...(s.garden.walk||[]),s.garden.parcelCell,s.garden.reserved].filter(x=>x!=null))assert(i>=-1&&i<40,mark.id+' '+i);
 return s;
}
const lookup=id=>IOW_MARKS.find(mark=>mark.id===id);
const byRole={};let tests=0,hasTarget=0;
for(const mark of IOW_MARKS){
 try{
 play(mark);let eligible=false;
 for(const hit of [...Object.keys(IslandWorld.names).map(actor=>({actor})),...['parcel','cottage','dock','hill','pen','fork','bell','orchard','yard','meadow','gate'].map(place=>({place})),...Array.from({length:40},(_,i)=>i).map(bed=>({bed}))]){
   if(!IslandTargets.matches(mark,hit))continue;
   eligible=true;
   const label=hit.actor||hit.place||'bed';
   byRole[label]=(byRole[label]||0)+1;
   play(mark,hit);
   tests++;
 }
 hasTarget+=Number(eligible);
 }catch(e){console.log('Failed',mark.id,e);process.exit(1)}
}
assert.equal(hasTarget,413);
console.log({hasTarget,tests,byRole});
const row=['m49','m50','m51','m54'].map(lookup);
for(const bed of [0,3,4,10,16,26,39]){
 const engine=IslandWorld.engine(), plan=IslandTargets.plan(row,{bed});
 row.forEach((m,i)=>play(m,{bed},engine,plan.bindings[i]));
 const start=plan.cells[0],g=engine.state.garden;
 assert.equal(g.tiles[start],'mould');assert.equal(g.tiles[start+1],'soil');assert.equal(g.tiles[start+2],'stake');assert.equal(g.tiles[start+9],'bridge');
 assert(g.attested===1&&g.casts===0);
}
let s=play(lookup('v034-17'),{actor:'dot'});assert.deepEqual(s.actors.dot.p,IslandActs.xy(12));
s=play(lookup('e011'),{actor:'moss'});assert.deepEqual(s.actors.moss.p,IslandActs.xy(23));assert.deepEqual(s.actors.pip.p,IslandWorld.place.yard);
s=play(lookup('m91'),{place:'cottage'});assert(s.door);
s=play(lookup('m55'),{bed:13});assert.deepEqual(s.garden.walk,[13,12,11]);assert.deepEqual(s.actors.ivo.p,IslandActs.xy(11));
s=play(lookup('m75'),{bed:17});assert.equal(s.garden.tiles[17],'orchard');
console.log('Rows, sheep role, dog role, door, walk, plantation passed');
assert.equal(IslandTargets.plan([lookup('m91')],{actor:'pip'}),null);
assert.equal(IslandTargets.plan([lookup('m75')],{place:'cottage'}),null);
const keeper=IslandWorld.engine();
play(lookup('m62'),{bed:16},keeper);
play(lookup('m75'),{bed:16},keeper);
assert.equal(keeper.state.garden.tiles[16],'void');
assert.match(keeper.state.receipts.at(-1).result,/reserved/);
keeper.undo();
assert.equal(keeper.state.receipts.length,1);
console.log('Incompatible targets, reservation and undo passed.');
