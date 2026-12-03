/* Standalone regression checks for the visual language. Run with Node from any directory. */
const assert=require('node:assert/strict');
const path=require('node:path'),fs=require('node:fs');
const root=path.resolve(__dirname,'../design/language');
const E=require(path.join(root,'engine.js'));
require(path.join(root,'data.js'));require(path.join(root,'marks.js'));
const {studies,order,ops,critics}=globalThis.IOW_DATA;
const marks=globalThis.IOW_MARKS,rec=k=>E.recipe(studies[k]),run=(k,n,s)=>E.run(rec(k),n,s);
assert.equal(new Set(order).size,100);
assert.equal(Object.keys(studies).length,100);
assert.equal(marks.length,413);
for(const s of Object.values(studies)){
  assert(s.refs.every(id=>studies[id]));
  assert(fs.existsSync(path.join(root,'plates',s.id+'.html')));
  assert(fs.existsSync(path.join(root,'vectors',s.id+'-reading.svg')));
  assert(fs.existsSync(path.join(root,'relations',s.operator+'.html')));
  assert(ops[s.operator]);assert(s.grade>=0&&s.grade<=3);
  for(let p=0;p<4;p++){
    assert(E.svg(rec(s.id),p).includes('<svg'));
    assert(E.summary[s.operator](run(s.id,p),p,rec(s.id)));
  }
}
for(const m of marks){
  assert(critics[m.id]);assert(m.paths.some(Boolean));
  assert(critics[critics[m.id].nearest]);assert(ops[critics[m.id].operator]);
  assert(!E.markSvg(m).includes('<image'));
  assert(!E.markSvg(m,true).includes('<title>'));
  assert(E.markMotionSvg(m,critics[m.id].operator,0,true).includes('<animate'));
}
assert.equal(run('V025',3).trace,1);assert.equal(run('V025',1).trace,0);
assert.equal(run('V031',2).orientation,1);assert.equal(run('V031',3).orientation,0);
assert.equal(run('V029',1).selected,run('V029',2).selected);
assert.equal(run('V024',2).members,6);assert.equal(run('V024',2).view,1);
assert.equal(run('V027',2).members,7);assert.equal(run('V027',2).view,0);
assert.equal(run('V097',2).crossings,0);assert.equal(run('V100',2).crossings,0);
assert.equal(run('V096',2).crossings,1);assert.equal(run('V096',3).crossings,2);
assert.equal(run('V088',3).crossings,0);assert.equal(run('V082',3).histories[0].paths.length,2);
const init=E.initial('rain','REF01'),before=JSON.stringify(init);
const result=E.compose(['V025','V029','V045'].map(rec),init);
assert.equal(JSON.stringify(init),before);assert.equal(result.address,'REF01');assert.equal(result.selected,'REF01');assert.equal(result.trace,1);assert.equal(result.revision,1);
assert.equal(result.log.length,3);assert(E.markedDiagram({...rec('V025'),glyph:'e027'},2).length>E.diagram(rec('V025'),2).length);
console.log('100 studies, 413 marks, 11 operations and the three worked sentences verified.');
