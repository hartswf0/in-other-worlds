const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'../design/language');
const engine=require(path.join(root,'engine.js'));
require(path.join(root,'data.js'));
require(path.join(root,'marks.js'));
require(path.join(root,'reductions.js'));
for(const s of Object.values(globalThis.IOW_DATA.studies)){
  fs.writeFileSync(path.join(root,'vectors',s.id+'-reading.svg'),globalThis.IOW_REDUCTIONS.svg(s,globalThis.IOW_MARKS));
  const recipe=engine.recipe(s);
  fs.writeFileSync(path.join(root,'vectors',s.id+'.svg'),engine.svg(recipe,2));
}
