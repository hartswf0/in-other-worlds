const {chromium}=require('playwright'),fs=require('fs'),assert=require('node:assert/strict');
const fixtures={
'wave-explorer.html':'https://hartswf0.github.io/wave/wave-explorer.html',
'wave-index.html':'https://hartswf0.github.io/wave/',
'jelly-characters.html':'https://hartswf0.github.io/contaminant-jelly/current/drift/characters.html?rig=golden',
'jelly-rigs.js':'https://hartswf0.github.io/contaminant-jelly/current/drift/rigs.js',
'three-native.mjs':'https://hartswf0.github.io/contaminant-jelly/paeleo/scion/videotext/vendor/three.module.min.js'};
const fixtureData=new Map();
async function fixtureLoad(){for(const [f,u] of Object.entries(fixtures)){if(fs.existsSync(f)){fixtureData.set(f,fs.readFileSync(f));continue}const r=await fetch(u);if(!r.ok)throw Error('Fixture unavailable: '+u);fixtureData.set(f,Buffer.from(await r.arrayBuffer()))}}
const prefix='https://hartswf0.github.io/in-other-worlds/legomorph/worlds/';
(async()=>{await fixtureLoad();const b=await chromium.launch({...(process.env.CHROME_BIN?{executablePath:process.env.CHROME_BIN}:{}),headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:process.env.PORTRAIT?{width:390,height:844}:{width:1280,height:800}});p.on('pageerror',e=>console.error('PAGE ERROR',e.message));p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text().slice(0,200))});
await p.route('**/*',async r=>{let u=new URL(r.request().url()),f=u.pathname.split('/').pop(),file;
if(u.pathname.includes('/in-other-worlds/legomorph/worlds/')){file=f}
else if(u.pathname.endsWith('/wave/wave-explorer.html'))file='wave-explorer.html';
else if(u.pathname==='/wave/')file='wave-index.html';
else if(u.pathname.endsWith('/characters.html'))file='jelly-characters.html';
else if(u.pathname.endsWith('/rigs.js'))file='jelly-rigs.js';
else if(u.pathname.endsWith('/three.module.min.js'))file='three-native.mjs';
else if(u.pathname.endsWith('/ownjelly.js'))return r.fulfill({contentType:'application/javascript',body:'export function ownLoad(){return null} export function makeOwnJelly(){throw Error("Not tested")}'});
else if(u.pathname.includes('/postprocessing/'))return r.fulfill({contentType:'application/javascript',body:'export class '+f.replace('.js','')+' {constructor(){} addPass(){} setSize(){} render(){}}'});
else if(u.hostname==='unpkg.com')return r.fulfill({contentType:'application/javascript',body:'window.lucide={createIcons(){}};'});
if(file&&(fs.existsSync(file)||fixtureData.has(file)))return r.fulfill({contentType:file.endsWith('.html')?'text/html':file.endsWith('.js')||file.endsWith('.mjs')?'application/javascript':'text/plain',body:fixtureData.get(file)||fs.readFileSync(file)});
return r.fulfill({status:404,body:'not available in fixture'})});
for(const [name,src] of [['wave','https://hartswf0.github.io/wave/wave-explorer.html'],['jelly','https://hartswf0.github.io/contaminant-jelly/current/drift/characters.html?rig=golden']]){
await p.goto(prefix+'forge.html?source='+encodeURIComponent(src));await p.waitForFunction(()=>window.LMForge?.result?.parts>100,{timeout:25000});await p.waitForTimeout(1000);
let res=await p.evaluate(()=>({result:LMForge.result,iframes:document.querySelectorAll('iframe').length,stage:!!document.querySelector('#lm-stage'),bricks:LMForge.engine.parts().length,examples:LMForge.engine.parts().filter(x=>x.kind==='three'||x.kind==='canvas'&&!x.base).slice(0,3).map(x=>({id:x.id,part:x.part,indices:x.indices,cmd:x.commandIndex}))}));
console.log(name,JSON.stringify(res));assert.equal(res.iframes,0);assert(res.result[name==='wave'?'canvas':'geometry']>100);
let change=await p.evaluate(()=>{let l=LMForge.engine.parts().find(p=>p.kind==='three'||p.kind==='canvas'&&!p.base);return {id:l.id,x:l.x,z:l.z}});await p.evaluate(({id})=>LMForge.engine.move(id,1,2),change);await p.waitForTimeout(300);assert(await p.evaluate(({id})=>LMForge.result.offsets>=1,{id:change.id}));await p.screenshot({path:'/tmp/forge-'+name+(process.env.PORTRAIT?'-mobile':'')+'.png'});
if(name==='jelly'){assert((await p.evaluate(()=>LMForge.result.writtenVertices))>0);let control=await p.evaluate(()=>LMForge.engine.screen('dom:jelly:0'));console.log('physical control',control);await p.mouse.click(control.x,control.y);await p.waitForTimeout(250);assert.equal(await p.locator('#nm').textContent(),'The Glass Moon');console.log('real control selected glass');let a=await p.evaluate(()=>({p:__rigs.B.ph,id:LMForge.engine.parts().find(x=>x.kind==='three').id,pos:LMForge.engine.parts().find(x=>x.kind==='three').y}));await p.evaluate(()=>__rigs.stroke());await p.waitForTimeout(350);let z=await p.evaluate(id=>({p:__rigs.B.ph,y:LMForge.engine.parts().find(x=>x.id===id)?.y}),a.id);console.log('pulse',a,z);assert(a.pos!==z.y)}
if(name==='wave'){let r=await p.evaluate(()=>LMForge.engine.screen('dom:#amplitudeSlider'));assert(r);await p.mouse.click(r.x+(process.env.PORTRAIT?4:18),r.y);await p.waitForTimeout(300);console.log('physical wave slider',await p.evaluate(()=>document.getElementById('amplitudeValue').textContent));assert.notEqual(await p.locator('#amplitudeValue').textContent(),'40');}
}
await p.goto(prefix+'forge.html?source='+encodeURIComponent(prefix+'forge-atlas.html'));await p.waitForFunction(()=>window.LMForge?.result?.parts>350);console.log('atlas',await p.evaluate(()=>({repo:ELSEWHERE_PORTFOLIO.repos.length,parts:LMForge.result.parts,iframes:document.querySelectorAll('iframe').length})));await p.screenshot({path:'/tmp/forge-atlas.png'});await b.close()})().catch(e=>{console.error(e);process.exit(1)});
