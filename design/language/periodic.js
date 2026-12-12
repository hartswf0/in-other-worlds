const families=['Fiction / Fact','Alternity','Verse / Version','Carry Across','In Play / Situation','World / Worlding'];
const colors=['#b8392b','#2550cc','#7a54a6','#17705c','#a35216','#333a78'];
const {ops,studies,critics}=IOW_DATA;
const byId=new Map(IOW_MARKS.map(mark=>[mark.id,mark]));
const query=document.querySelector('#query'), family=document.querySelector('#family'), action=document.querySelector('#action');
const dialog=document.querySelector('dialog'), inside=dialog.querySelector('.inside');
const esc=IOW.esc;
const link=(url,title)=>'<a href="'+esc(url)+'">'+esc(title)+'</a>';
const publication=(title,author,url,reason)=>'<li>'+link(url,title)+' · '+esc(author)+'<br>'+esc(reason)+'</li>';
const records=new Map();
for(const mark of IOW_MARKS){
  const op=critics[mark.id].operator, plate=studies[mark.source];
  const edges=MARK_CONNECTIONS[mark.id] || {documented:[],suggested:[]};
  const reading=actionReadings[op], motifs=motifReadings.filter(row=>row[0].test(mark.name));
  const instruments=[...new Set([...edges.documented,...edges.suggested,reading[4]])];
  const terms=[IslandActs.get(mark).title,mark.id,mark.name,mark.role,mark.gloss||'',mark.source,plate.title,ops[op].name,
    reading[0],reading[1],...motifs.flatMap(row=>row.slice(1,3)),...instruments.flatMap(id=>[id,SCION_REFERENCES[id].title])].join(' ').toLowerCase();
  records.set(mark.id,{op,plate,edges,reading,motifs,terms});
}
families.forEach((name,i)=>family.add(new Option(name,String(i+1))));
Object.entries(ops).forEach(([key,op])=>action.add(new Option(op.name,key)));
function draw(){
  const text=query.value.trim().toLowerCase();
  const cols=families.map((name,i)=>i).filter(i=>!family.value || family.value===String(i+1));
  document.querySelector('thead').innerHTML='<tr><th scope="col">Proposed action</th>'+cols.map(i=>'<th scope="col" style="--color:'+colors[i]+'">'+esc(families[i])+'</th>').join('')+'</tr>';
  const groups=new Map();let total=0;
  for(const mark of IOW_MARKS){
    const {op,plate,terms}=records.get(mark.id);
    if(!cols.includes(plate.family-1)||(action.value && action.value!==op)||!terms.includes(text))continue;
    if(!groups.has(op))groups.set(op,new Map());
    const row=groups.get(op);
    if(!row.has(plate.family))row.set(plate.family,[]);
    row.get(plate.family).push(mark);total++;
  }
  const tile=m=>'<a class="tile" id="cell-'+m.id+'" href="#'+m.id+'" title="'+esc(m.name)+'" aria-label="'+esc(m.name+' · '+m.id)+'">'+IOW.markSvg(m,false)+'<small>'+esc(m.id)+'</small></a>';
  document.querySelector('tbody').innerHTML=Object.keys(ops).filter(k=>groups.has(k)).map(k=>'<tr><th scope="row">'+esc(ops[k].name)+'</th>'+cols.map(i=>{
    const list=groups.get(k).get(i+1);
    return list?'<td><span class="mobile-family" style="--color:'+colors[i]+'">'+esc(families[i])+'</span><div class="tiles">'+list.map(tile).join('')+'</div></td>':'<td></td>';
  }).join('')+'</tr>').join('');
  document.querySelector('#count').textContent=total+' of '+byId.size+' marks'+(total?'':' · Try another term or clear a filter.');
}
function instrument(id){
  const r=SCION_REFERENCES[id], root='../../research/scion/';
  const sources=(r.sources||[]).filter(url=>/^https?:\/\//.test(url));
  return '<li>'+link('catalog.html#'+id,id+' · '+r.title)+'<br>'+esc(r.goal)+'<br>'+[
    link(root+r.xml,'Prompt XML'),link(root+r.dossier,'Research dossier'),
    ...sources.map(url=>link(url,new URL(url).hostname.replace(/^www\./,'')))
  ].join(' · ')+'</li>';
}
function inspect(){
  const mark=byId.get(location.hash.slice(1));
  if(!mark){if(dialog.open)dialog.close();return}
  const {op,plate,edges,reading,motifs}=records.get(mark.id);
  document.querySelector('#address').textContent=mark.id+' · '+mark.source+' · '+mark.role;
  let body='<div class="specimen">'+IOW.markSvg(mark,false)+'</div><h2 id="name">'+esc(mark.name)+'</h2><p>'+esc(families[plate.family-1])+' / '+esc(ops[op].name)+'</p>';
  if(mark.gloss)body+='<p><i>'+esc(mark.gloss)+'</i></p>';
  body+='<p>'+link('plates/'+mark.source+'.html',mark.source+' · '+plate.title)+' · '+link('marks.html#'+mark.id,'Inspect movement')+' · '+link('../../desk/?island='+mark.id,IslandActs.get(mark).title+' → Field Desk')+' · '+link('fovea.html?mark='+mark.id,'Sculpt in Fovea')+'</p>';
  body+='<h3>Documented instrument connections</h3>';
  if(edges.documented.length){
    if(edges.deed)body+='<p>'+esc(edges.deed)+' '+link('../../experiments/eight-deeds.html','Play Eight Deeds')+'</p>';
    if(edges.toy && (!edges.deed || edges.toy!=='eight-deeds'))body+='<p>'+link('../../experiments/'+edges.toy+'.html','Run the linked experiment')+'</p>';
    body+='<ul>'+edges.documented.map(instrument).join('')+'</ul>';
  }else body+='<p>The catalog records no direct instrument link for this mark.</p>';
  body+='<h3>Suggested reading for this action</h3><ul>'+publication(...reading.slice(0,4))+'</ul>';
  if(motifs.length)body+='<h3>Reading for the named motif</h3><ul>'+motifs.map(row=>publication(...row.slice(1))).join('')+'</ul>';
  if(!edges.documented.includes(reading[4]))body+='<h3>Instrument to explore</h3><p>Selected for the proposed action “'+esc(ops[op].name)+'”.</p><ul>'+instrument(reading[4])+'</ul>';
  if(edges.suggested.length)body+='<h3>Archive matches by shared words</h3><ul>'+edges.suggested.map(instrument).join('')+'</ul>';
  inside.innerHTML=body;
  if(!dialog.open)dialog.showModal();dialog.scrollTop=0;
}
function closeRecord(){
  if(history.state?.markDialog)history.back();
  else{const url=new URL(location.href);url.hash='';history.replaceState(null,'',url);inspect()}
}
document.querySelector('tbody').addEventListener('click',event=>{
  const tile=event.target.closest('a.tile');
  if(!tile||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
  event.preventDefault();tile.focus();history.pushState({markDialog:true},'',tile.hash);inspect();
});
dialog.querySelector('button').onclick=closeRecord;
dialog.addEventListener('cancel',event=>{event.preventDefault();closeRecord()});
dialog.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)closeRecord()}});
query.oninput=draw;family.onchange=draw;action.onchange=draw;
window.addEventListener('hashchange',inspect);
draw();inspect();
