from pathlib import Path
from urllib.request import urlretrieve
for name,url in [('source-wave.html','https://hartswf0.github.io/wave/index.html'),('source-jelly-characters.html','https://hartswf0.github.io/contaminant-jelly/current/drift/characters.html')]:
 if not Path(name).exists():urlretrieve(url,name)
root='/in-other-worlds/legomorph/worlds/'
scripts=f'<script src="{root}lm-ldraw-data.js?v=4"></script><script src="{root}legomorph-ldraw.js?v=4.3"></script>'
return_link=f'<a href="{root}elsewhere-morph.html" class="lm-world-link" title="Return to Elsewhere">Elsewhere ↗</a>'
css='''<style>.lm-world-link{position:absolute;top:7px;right:9px;z-index:40;font:11px/1.3 system-ui;text-decoration:none;color:inherit;opacity:.65;pointer-events:auto}.lm-world-link:hover{opacity:1}html[data-lm-embedded] .lm-world-link{display:none}</style>'''
post='''<script>if(window.parent!==window)document.documentElement.setAttribute('data-lm-embedded','');LDrawMorph.morphDOM(document);document.addEventListener('click',e=>{const a=e.target.closest?.('a[href]');if(!a||e.defaultPrevented||e.ctrlKey||e.metaKey)return;const u=a.getAttribute('href');if(u&&u.startsWith('#')){e.preventDefault();document.getElementById(decodeURIComponent(u.slice(1)))?.scrollIntoView({behavior:'smooth'});history.replaceState(null,'',location.pathname+location.search+u);return}const r=LDrawMorph.route(a.href);if(r){e.preventDefault();location.href=r}});</script>'''
s=Path('source-wave.html').read_text()
s=s.replace('<head>',f'<head><base href="https://hartswf0.github.io/wave/">{scripts}{css}',1)
s=s.replace('scene.add(pointsMesh);','''scene.add(pointsMesh);
    const lmWave = LDrawMorph.wave(THREE,scene,waveMesh,pointsMesh,wavePoints,waveLines);
    const lmInventory = LDrawMorph.inventory(THREE,scene,camera,()=>[lmWave.mesh]);
    window.__lm4 = {adapter:lmWave,inventory:lmInventory};''',1)
s=s.replace('renderer.render(scene, camera);','lmWave.tick(); lmInventory.tick(); renderer.render(scene, camera);',1)
s=s.replace('</body>',return_link+post+'</body>')
Path('lm-wave.html').write_text(s)
s=Path('source-jelly-characters.html').read_text()
origin='https://hartswf0.github.io/contaminant-jelly/current/drift/'
s=s.replace('<head>',f'<head><base href="{origin}">{scripts}{css}',1)
s=s.replace('"../../paeleo/scion/videotext/vendor/','"https://hartswf0.github.io/contaminant-jelly/paeleo/scion/videotext/vendor/').replace("from './rigs.js'","from '"+origin+"rigs.js'")
s=s.replace("scene.fog = new THREE.FogExp2('#03070d', .05);","scene.fog = new THREE.FogExp2('#03070d', .05); LDrawMorph.light(THREE,scene);")
s=s.replace("scene.add(new THREE.Points(g, new THREE.PointsMaterial({color: 0x7f97a8, size: .018, transparent: true, opacity: .5})));", "const snow=LDrawMorph.batch(THREE,'3024',n),m=new THREE.Matrix4();for(let i=0;i<n;i++){m.makeScale(.018,.018,.018);m.setPosition(P[i*3],P[i*3+1],P[i*3+2]);snow.setMatrixAt(i,m);snow.setColorAt(i,new THREE.Color(0x7f97a8));}snow.instanceMatrix.needsUpdate=true;snow.instanceColor.needsUpdate=true;scene.add(snow);")
s=s.replace('let cur = null, holder', 'let cur = null, morphed = null, holder')
s=s.replace('if (cur) { holder.remove(cur.group); cur.dispose(); }','if (cur) { morphed?.dispose(); holder.remove(cur.group); cur.dispose(); }')
s=s.replace('holder.add(cur.group); if (fOK)', 'holder.add(cur.group); morphed=LDrawMorph.rig(THREE,cur.group,holder,r.id,cur.tentacles); if (fOK)')
s=s.replace("history.replaceState(null, '', `?rig=", "history.replaceState(null, '', location.pathname+`?rig=")
s=s.replace('show(k);\nlet t', 'show(k);\nconst lmInventory=LDrawMorph.inventory(THREE,scene,cam,()=>morphed?.entries.map(e=>e.b)||[]);\nlet t')
s=s.replace('comp.render(); })(performance.now());', 'morphed.tick({t,dt,ph:B.ph%1}); lmInventory.tick(); comp.render(); })(performance.now());')
s=s.replace('window.__rigs = {show, RIGS, B, stroke};','window.__rigs = {show, RIGS, B, stroke}; window.__lm4={get adapter(){return morphed},inventory:lmInventory};')
s=s.replace('</script></body>', '</script>'+return_link+post+'</body>')
# Link at foot as source links already occupy top right.
s=s.replace('.lm-world-link{position:absolute;top:7px;right:9px;', '.lm-world-link{position:absolute;top:42px;right:9px;')
Path('lm-jelly.html').write_text(s)
