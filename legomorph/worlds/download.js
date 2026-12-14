/* A portable copy of this catalogue, built only when requested.
   Reuse the published assets, without storing another 100 MB ZIP in the repository. */
(() => {
'use strict';
const online='https://hartswf0.github.io/in-other-worlds/legomorph/worlds/';
const butter='https://hartswf0.github.io/tractor-dce-gyo/film-readymades/production/Film-Butter-Readymades.html';
const encoder=new TextEncoder(), decoder=new TextDecoder();
const bytes=s=>encoder.encode(s);
const instructions='LegoMorph  /  92 destinations\n\nExtract this whole folder and open index.html in a modern browser. Keep Worlds beside it.\n\n'
 +'Scroll or use the arrow keys to preview. Enter opens a world. Press / to search by title, activity, series, date or version. In the grid, the small play button opens a preview. The image opens the world.\n\n'
 +'In use shows a short silent demonstration. Choose 360° or drag across a clip to look around. Tap the picture to pause or resume. The Field Guide is a scrolling document.\n\n'
 +'The publication order follows GitHub history, grouped by release. Scenes in one release share a date. Film Butter’s location sets are included locally. Some worlds require WebGL. Optional catalogues, external references and sending or sharing links require an internet connection. Some browsers limit saves or clipboard access for local files.\n\n'
 +online+'\n';
const files=[
 "../L1-taxonomy.html",
 "../L2-granular.html",
 "../L3-clutch.html",
 "../L4-pile.html",
 "../L5-m88.html",
 "../L6-jigs.html",
 "../L7-seek-turntable.html",
 "../L8-acoustic.html",
 "../beacon/300/desk.html",
 "../beacon/300/fovea.html",
 "../beacon/300/index.html",
 "../beacon/300/odyssey.js",
 "../beacon/300/routes.html",
 "../beacon/300/slipway.html",
 "../beacon/300/visitors.js",
 "../beacon/Beacon-Island.ldr",
 "../beacon/index.html",
 "../index.html",
 "../island.html",
 "../ldraw-real.html",
 "../workbench-classic.html",
 "../beacon/classic.html",
 "../field-island.html",
 "../odyssey-desk.html",
 "../typewriter/index.html",
 "../typewriter/minis-1.js",
 "../typewriter/minis-2.js",
 "../typewriter/minis-3.js",
 "../typewriter/minis-4.js",
 "../typewriter/models.js",
 "../typewriter/parts.js",
 "../typewriter/postcards.js",
 "../typewriter/three.js",
 "../typewriter/typewriter.js",
 "../typewriter/worlds.js",
 "kit/minis-1.js",
 "kit/minis-2.js",
 "kit/minis-3.js",
 "kit/minis-4.js",
 "kit/models.js",
 "kit/parts.js",
 "kit/postcards.js",
 "kit/three.js",
 "InstrumentSerif-Italic.woff",
 "InstrumentSerif-Regular.woff",
 "OFL.txt",
 "apple-touch-icon.png",
 "breakwater.html",
 "brick.svg",
 "favicon.ico",
 "favicon.png",
 "field-guide.html",
 "harbour.html",
 "index.css",
 "index.js",
 "reels/acoustic.mp4",
 "reels/archipelago.mp4",
 "reels/bag-of-winds.mp4",
 "reels/beacon.mp4",
 "reels/breakwater.mp4",
 "reels/calypso-raft.mp4",
 "reels/circes-house.mp4",
 "reels/classic.mp4",
 "reels/clutch.mp4",
 "reels/crossing.mp4",
 "reels/cyclops-cave.mp4",
 "reels/desk.mp4",
 "reels/film-0.mp4",
 "reels/film-1.mp4",
 "reels/film-10.mp4",
 "reels/film-11.mp4",
 "reels/film-12.mp4",
 "reels/film-13.mp4",
 "reels/film-14.mp4",
 "reels/film-2.mp4",
 "reels/film-3.mp4",
 "reels/film-4.mp4",
 "reels/film-5.mp4",
 "reels/film-6.mp4",
 "reels/film-7.mp4",
 "reels/film-8.mp4",
 "reels/film-9.mp4",
 "reels/film-butter.mp4",
 "reels/great-hall.mp4",
 "reels/grocer-location.mp4",
 "reels/guide.mp4",
 "reels/harbour.mp4",
 "reels/isle-beacon-homestead.mp4",
 "reels/isle-bow-and-hall.mp4",
 "reels/isle-build-pad.mp4",
 "reels/isle-calypso-raft.mp4",
 "reels/isle-circes-house.mp4",
 "reels/isle-cyclops-cave.mp4",
 "reels/isle-recognition-argos.mp4",
 "reels/isle-scaean-gate.mp4",
 "reels/isle-shield-choros.mp4",
 "reels/isle-the-bed.mp4",
 "reels/landing.mp4",
 "reels/landscape-grove.mp4",
 "reels/landscape-ithaca-road.mp4",
 "reels/ldraw.mp4",
 "reels/old-aeaea.mp4",
 "reels/old-archipelago.mp4",
 "reels/old-boat.mp4",
 "reels/old-homestead.mp4",
 "reels/old-ithaca.mp4",
 "reels/old-voidokilia.mp4",
 "reels/pad.mp4",
 "reels/palace-of-odysseus.mp4",
 "reels/penelopes-loom.mp4",
 "reels/pile.mp4",
 "reels/port-beacon-island.mp4",
 "reels/port-build-pad.mp4",
 "reels/port-cottage-cove.mp4",
 "reels/port-islands.mp4",
 "reels/port-north-buoy.mp4",
 "reels/port-twin-pines.mp4",
 "reels/port-west-light.mp4",
 "reels/port-yard.mp4",
 "reels/post.mp4",
 "reels/press.mp4",
 "reels/rings.mp4",
 "reels/routes.mp4",
 "reels/sand.mp4",
 "reels/scaean-gate.mp4",
 "reels/scylla-charybdis.mp4",
 "reels/sirens.mp4",
 "reels/slip-clear.mp4",
 "reels/slip-cross.mp4",
 "reels/slip-dock.mp4",
 "reels/slip-farm.mp4",
 "reels/slip-flight.mp4",
 "reels/slip-yard.mp4",
 "reels/studio.mp4",
 "reels/table-build.mp4",
 "reels/table-linkage.mp4",
 "reels/table-marbles.mp4",
 "reels/table-sand.mp4",
 "reels/table-score.mp4",
 "reels/table-seek.mp4",
 "reels/table.mp4",
 "reels/taxonomizer.mp4",
 "reels/taxonomy.mp4",
 "reels/town.mp4",
 "reels/typewriter.mp4",
 "reels/up-back.mp4",
 "reels/wheel.mp4",
 "stills/acoustic.webp",
 "stills/archipelago.webp",
 "stills/bag-of-winds.webp",
 "stills/beacon.webp",
 "stills/breakwater.webp",
 "stills/calypso-raft.webp",
 "stills/circes-house.webp",
 "stills/classic.webp",
 "stills/clutch.webp",
 "stills/crossing.webp",
 "stills/cyclops-cave.webp",
 "stills/desk.webp",
 "stills/film-0.webp",
 "stills/film-1.webp",
 "stills/film-10.webp",
 "stills/film-11.webp",
 "stills/film-12.webp",
 "stills/film-13.webp",
 "stills/film-14.webp",
 "stills/film-2.webp",
 "stills/film-3.webp",
 "stills/film-4.webp",
 "stills/film-5.webp",
 "stills/film-6.webp",
 "stills/film-7.webp",
 "stills/film-8.webp",
 "stills/film-9.webp",
 "stills/film-butter.webp",
 "stills/great-hall.webp",
 "stills/grocer-location.webp",
 "stills/guide.webp",
 "stills/harbour.webp",
 "stills/isle-beacon-homestead.webp",
 "stills/isle-bow-and-hall.webp",
 "stills/isle-build-pad.webp",
 "stills/isle-calypso-raft.webp",
 "stills/isle-circes-house.webp",
 "stills/isle-cyclops-cave.webp",
 "stills/isle-recognition-argos.webp",
 "stills/isle-scaean-gate.webp",
 "stills/isle-shield-choros.webp",
 "stills/isle-the-bed.webp",
 "stills/landing.webp",
 "stills/landscape-grove.webp",
 "stills/landscape-ithaca-road.webp",
 "stills/ldraw.webp",
 "stills/old-aeaea.webp",
 "stills/old-archipelago.webp",
 "stills/old-boat.webp",
 "stills/old-homestead.webp",
 "stills/old-ithaca.webp",
 "stills/old-voidokilia.webp",
 "stills/pad.webp",
 "stills/palace-of-odysseus.webp",
 "stills/penelopes-loom.webp",
 "stills/pile.webp",
 "stills/port-beacon-island.webp",
 "stills/port-build-pad.webp",
 "stills/port-cottage-cove.webp",
 "stills/port-islands.webp",
 "stills/port-north-buoy.webp",
 "stills/port-twin-pines.webp",
 "stills/port-west-light.webp",
 "stills/port-yard.webp",
 "stills/post.webp",
 "stills/press.webp",
 "stills/rings.webp",
 "stills/routes.webp",
 "stills/sand.webp",
 "stills/scaean-gate.webp",
 "stills/scylla-charybdis.webp",
 "stills/sirens.webp",
 "stills/slip-clear.webp",
 "stills/slip-cross.webp",
 "stills/slip-dock.webp",
 "stills/slip-farm.webp",
 "stills/slip-flight.webp",
 "stills/slip-yard.webp",
 "stills/studio.webp",
 "stills/table-build.webp",
 "stills/table-linkage.webp",
 "stills/table-marbles.webp",
 "stills/table-sand.webp",
 "stills/table-score.webp",
 "stills/table-seek.webp",
 "stills/table.webp",
 "stills/taxonomizer.webp",
 "stills/taxonomy.webp",
 "stills/town.webp",
 "stills/typewriter.webp",
 "stills/up-back.webp",
 "stills/wheel.webp",
 "tide.webp",
 "typewriter.html",
 "up-back.html",
 "views/acoustic.webp",
 "views/archipelago.webp",
 "views/bag-of-winds.webp",
 "views/beacon.webp",
 "views/breakwater.webp",
 "views/calypso-raft.webp",
 "views/circes-house.webp",
 "views/classic.webp",
 "views/clutch.webp",
 "views/crossing.webp",
 "views/cyclops-cave.webp",
 "views/desk.webp",
 "views/great-hall.webp",
 "views/guide.webp",
 "views/harbour.webp",
 "views/landing.webp",
 "views/landscape-grove.webp",
 "views/landscape-ithaca-road.webp",
 "views/ldraw.webp",
 "views/pad.webp",
 "views/palace-of-odysseus.webp",
 "views/penelopes-loom.webp",
 "views/pile.webp",
 "views/post.webp",
 "views/press.webp",
 "views/rings.webp",
 "views/routes.webp",
 "views/sand.webp",
 "views/scaean-gate.webp",
 "views/scylla-charybdis.webp",
 "views/sirens.webp",
 "views/slipway.webp",
 "views/studio.webp",
 "views/table.webp",
 "views/taxonomy.webp",
 "views/town.webp",
 "views/tug.webp",
 "views/typewriter.webp",
 "views/up-back.webp",
 "views/wheel.webp",
 "working-table.html"
];
function localPage(html){
 function path(url){
  if(url===butter)return 'film.html';
  if(url.startsWith('https:'))return url;
  return url.replace(/\/(?=[?#]|$)/,'/index.html')
 }
 const page=html.replace('<head>','<head>\n<base href="Worlds/worlds/">')
 .replace(/<link rel="preload"[^>]*>\n/g,'')
 .replace(/<script defer src="download\.js[^<]*<\/script>/,'')
 .replace(/<button id="download".*?<\/button>/,'')
 .replace('href="./"','href="../../index.html"')
 .replace('World index</span>','Local edition</span>')
 .replace(/data-alt="([^"]+)"/g,(_,url)=>'data-alt="'+path(url)+'"')
 .replace(/<li data-id=[^>]+><a href="([^"]+)"/g,(m,url)=>{
   const direct=new URL(url.replace(/&amp;/g,'&'),online).href.replace(/&/g,'&amp;');
   return m.slice(0,m.indexOf('<a href='))+'<a href="'+path(url)+'" data-online="'+direct+'"'
 })
 .replace(/<a download href="[^"]*\.zip".*\n/g,'')
 .replace(/<a href="\.\.\/beacon\/LegoMorph-Beacon.mp4".*\n/,'<a href="'+online+'?view=grid">Online archive and sources ↗</a>\n')
 .replace(/href="\.\.\/beacon\/\?v/g,'href="../beacon/index.html?v')
 .replace(/href="\.\.\/beacon\/300\/\?v/g,'href="../beacon/300/index.html?v');
 if((page.match(/ data-online=/g)||[]).length!==92)throw Error('The catalogue has changed.');
 return page
}
// The film archive combines the same sixteen sets in one document.
function patch(src){
 const marker='await switchTo(versions.find(v=>v.film).id);}else{await filmGeometry(filmAsset());filmSetCamera(filmOf()?.view);filmPaint();}filmFit();';
 const branch="const destination=new URLSearchParams(location.search).get('set');const entry=versions.find(v=>v.film&&v.film.sourceId===destination)||versions.find(v=>v.film);if(entry&&active!==entry.id)await switchTo(entry.id);else{await filmGeometry(filmAsset());filmSetCamera(filmOf()?.view);filmPaint();}filmFit();";
 if(!src.includes(marker))throw Error('Unexpected Film Butter layout');
 return src.replace(marker,'}'+branch);
}

async function filmFile(raw){
 const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',raw)),v=>v.toString(16).padStart(2,'0')).join('');
 if(hash!=='ee010f930612c4c6e209b4129a02a59e432c0b7ef3d68b6ec36cc01e8a5f77cf')throw Error('The Film Butter edition changed. Reload the index.');
 const output=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
 return bytes(patch(output).replace('<head>','<head><link rel="icon" href="favicon.png">'))
}
const table=Uint32Array.from({length:256},(_,i)=>{
 for(let j=0;j<8;j++)i=(i&1)?0xedb88320^(i>>>1):i>>>1;
 return i>>>0
});
function crc32(data){
 let sum=0xffffffff;
 for(let i=0;i<data.length;i++)sum=(sum>>>8)^table[(sum^data[i])&255];
 return (sum^0xffffffff)>>>0
}
function header(size,fields){
 const buf=new Uint8Array(size),view=new DataView(buf.buffer);
 for(const [pos,bits,val] of fields)view['setUint'+bits](pos,val,true);
 return buf
}
async function packageWorlds(get,progress,signal){
 let offset=0,local=[],directory=[],count=0;
 const date=(46<<9)|(12<<5)|14;
 async function add(path,raw){
  signal?.throwIfAborted();
  let payload=raw,method=0;
  if(!/\.(webp|mp4|woff|png)$/.test(path)&&raw.length>512){
   try{
    const stream=new Blob([raw]).stream().pipeThrough(new CompressionStream('deflate-raw'));
    payload=new Uint8Array(await new Response(stream).arrayBuffer());method=8
   }catch{/* ZIP also supports uncompressed entries in older browsers. */}
  }
  const name=bytes('LegoMorph-Worlds/'+path),len=name.length;
  const fields=[[4,16,20],[6,16,2048],[8,16,method],[12,16,date],[14,32,crc32(raw)],[18,32,payload.length],[22,32,raw.length],[26,16,len]];
  const h=header(30,[[0,32,0x04034b50],...fields]);
  const c=header(46,[[0,32,0x02014b50],[4,16,20],...fields.map(([pos,bits,value])=>[pos+2,bits,value]),[42,32,offset]]);
  local.push(h,name,payload);directory.push(c,name);offset+=30+len+payload.length;count++;
  progress(Math.floor(100*count/(files.length+4)))
 }
 await add('index.html',bytes(localPage(decoder.decode(await get('index.html')))));
 await add('Read me.txt',bytes(instructions));
 await add('Worlds/workbench.html',bytes('<!doctype html><meta charset="utf-8"><title>LegoMorph</title><meta http-equiv="refresh" content="0;url=../index.html"><a href="../index.html">Open the index</a>'));
 await add('Worlds/worlds/film.html',await filmFile(await get(butter+'.gz')));
 let i=0;
 const next=async()=>{
  while(i<files.length){
   const name=files[i++];
   const target=name.startsWith('../')?name.slice(3):'worlds/'+name;
   await add('Worlds/'+target,await get(name))
  }
 };
 await Promise.all([next(),next(),next(),next()]);
 const length=directory.reduce((n,a)=>n+a.length,0);
 const end=header(22,[[0,32,0x06054b50],[8,16,count],[10,16,count],[12,32,length],[16,32,offset]]);
 return new Blob([...local,...directory,end],{type:'application/zip'})
}
if(typeof module==='object'&&module.exports){module.exports=packageWorlds;return}
const button=document.getElementById('download');
if(!button)return;
let active=null,clear;
const note=document.getElementById('note');
function say(s){clearTimeout(clear);note.textContent=s;note.hidden=false;clear=setTimeout(()=>note.hidden=true,3600)}
button.onclick=async()=>{
 if(active){active.abort();return}
 active=new AbortController();
 const controller=active,signal=active.signal,oldTitle=button.title;
 button.classList.add('busy');button.title='Cancel download';
 button.setAttribute('aria-label','Cancel download');
 const get=async path=>{
  const response=await fetch(new URL(path,document.baseURI),{signal});
  if(!response.ok)throw Error('Could not load '+path.split('/').pop());
  return new Uint8Array(await response.arrayBuffer())
 };
 try{
  say('Preparing the ZIP. Tap the percentage to cancel.');
  const file=await packageWorlds(get,n=>{button.querySelector('span').textContent=n+'%'},signal);
  signal.throwIfAborted();
  const url=URL.createObjectURL(file),link=document.createElement('a');
  link.href=url;link.download='LegoMorph-Worlds.zip';document.body.append(link);link.click();link.remove();
  setTimeout(()=>URL.revokeObjectURL(url),120000);
  say('ZIP ready. Unzip and open index.html.')
 }catch(e){
  say(signal.aborted?'Download canceled':'Download interrupted. '+e.message);
  controller.abort()
 }finally{
  active=null;button.classList.remove('busy');button.setAttribute('aria-label',oldTitle);button.title=oldTitle;button.querySelector('span').textContent=''
 }
};
})();
