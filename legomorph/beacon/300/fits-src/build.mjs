// Makes ../fits.html. The head, three.js and the part data come unchanged from
// ../fovea.html (The crossing). The program is app.js in this directory.
import fs from 'fs';
const dir=new URL('.',import.meta.url).pathname,src=fs.readFileSync(dir+'../fovea.html','utf8').split('\n');
let head=src.slice(0,58).join('\n');
const swap=(a,b)=>{if(!head.includes(a))throw Error('The crossing changed: '+a);head=head.replace(a,b)};
swap('<title>LEGO Morph · The crossing</title>','<title>LEGO Morph · Where it fits</title>');
swap('content="Point at the gap. Pull a piece from the water. A spatial Taxonomizer for the LegoMorph desk."','content="Pick up anything. Every lit stud is a place where it fits. A study on The crossing for the LegoMorph desk."');
swap(/aria-label="[^"]*"/.exec(head)[0],'aria-label="Where it fits. Drag a loose piece, a built piece, a person or the car. Lit studs are the places where it fits. Release near one to set it. A second finger, the R key or the wheel turns it. Release over water to put it away. Tap with two fingers or press Z to undo."');
const tail="\n})().catch(e=>{console.error(e);document.getElementById('loading').textContent='Could not start. Reload to retry.'})</script></body></html>\n";
fs.writeFileSync(dir+'../fits.html',head+'\n'+fs.readFileSync(dir+'app.js','utf8')+tail);
console.log('fits.html',fs.statSync(dir+'../fits.html').size,'bytes');
