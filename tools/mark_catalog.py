from pathlib import Path
import re,json,html,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]
base='../../'
def js(name):return json.loads((R/f'design/language/{name}.js').read_text().split('=',1)[1].strip().rstrip(';'))
d=js('data');marks=js('marks');reg=json.loads((R/'research/scion/scion-register.json').read_text());by={r['site_id']:r for r in reg}
E=lambda x:html.escape(str(x),quote=True)
def a(url,name):return f'<a href="{E(url)}">{E(name)}</a>'
def p(label,value):return f'<p><b>{E(label)}</b> {E(value)}</p>'
table=(R/'language/table.html').read_text()
near={k:re.findall(r'library/scion.html#(S\d+)',s) for k,s in re.findall(r'<article class="def" id="d-([^"]+)"(.*?)</article>',table,re.S)}
examples=[
('m53','speech-acts','098','Say the same sentence as a report, proposal, command or supposition. Check which speech act can change the room and whose permission it needs.'),
('m55','eight-deeds','268','Perform eight deeds in different orders. The toy records valid actions, explains refusals, and tests all 64 ordered pairs.'),
('m58','crossed-out-branch','270','Change one deed. Compare the original history with the new one and see which consequences survive, appear or become stale.'),
('m61','forking-histories','091','Edit the commitments of six histories. The toy merges identical branches and flags pairs that contradict each other.'),
('m67','three-versions','231','Divide nine objects by layer, group them by color, or delete a band. See which questions each resulting version can still answer.'),
('m70','open-the-line','219','Open a line into a room and move the viewpoint. Measure the first opening at which a doorway becomes visible.'),
('m74','cloud-and-blocks','229','Couple continuous cloud values to on/off blocks. Remove either medium and compare the surviving trace to test whether the coupling mattered.'),
('m76','rain','234','Restart rain after the film ends. Compare five versions of the sentence and see which can update their state after an intervention.'),
('m81','crossing-rule','197','Build an expression from arches. Follow each rewrite until the expression reduces to one arch or none.'),
('m94','two-arrows','198','Lock a prediction before opening three cases. Test whether a change affected one world or the apparatus that builds the next world.')]
toys={k:(slug,'S'+n,note) for k,slug,n,note in examples}
deeds={'m49':'Make a cavity in clay. A second mould is refused.','m50':'Press material into an existing empty mould.','m51':'Put a previously unrecorded cast on the record.','m52':'Introduce a supposition.','m53':'Declare an existing supposition binding.','m54':'Release a cast from a filled mould, leaving the mould empty.','m55':'Spend a binding declaration to change the world by speaking.','m56':'Record a consequence after a cast or a word-deed has changed the world.'}
def instrument(n):return f'<a href="#{n}">{n} · {E(by[n]["title"])}</a>'
# The pixel index uses numbered V023 anchors and named V033 anchors.
pixels={}
for anchor,filename in re.findall(r'<figure id="([^"]+)"><div class="im[^"]*"><img src="([^"]+)"', (R/'disassembly/symbols.html').read_text()):
 match=re.search(r'(v(?:023|033)-[0-9]{2})-',filename)
 if match:
  pixels[match[1]]=(anchor,filename)
 else:
  candidates=[m['id'] for m in marks if m['source']=='V033' and 'v033-'+m['name'].lower().replace(' ','-')=={'v033-executable':'v033-executable-world'}.get(anchor,anchor)]
  assert len(candidates)==1,anchor
  pixels[candidates[0]]=(anchor,filename)
assert len(pixels)==72 and pixels.keys() <= {m['id'] for m in marks}
cards=[]
for m in marks:
 k=m['id'];c=d['critics'][k];op=d['ops'][c['operator']];definition=c['definition'];parts=[p('Silhouette reading',c['reading']),p('Visual action',op['name']+' · '+op['rule'])]
 if m.get('gloss'):parts+=[p('Printed gloss',m['gloss'])]
 if definition:parts+=[p('Do',definition[0]),p('Done when',definition[1])]
 if k in deeds:parts+=[p('Playable in Eight Deeds',deeds[k]),instrument('S268')+' · '+a(base+'experiments/eight-deeds.html','Play Eight Deeds')]
 if k in toys:
  slug,n,note=toys[k];parts+=[p('Linked toy',note),instrument(n)+' · '+a(base+'experiments/'+slug+'.html','Open toy')]
 if k in near:parts+=['<p><b>Suggested by shared words</b> '+ ' / '.join(instrument(n) for n in near[k])+'</p>']
 else:parts+=[p('SCION link','The published definition table has no entry for this mark.')]
 parts+=[p('Plate and role',m['source']+' · '+m['role']),a('marks.html#'+k,'Source mark and movement')]
 if k in pixels:
  anchor,filename=pixels[k]
  parts+=['<p>'+a(base+'disassembly/symbols.html#'+anchor,'Inspect original pixel cut')+'</p>']
 kind='linked' if k in toys else 'defined' if definition else 'visual'
 status='Toy link' if k in toys else 'Playable deed' if k in deeds else 'Definition' if definition else 'Visual action only'
 cards.append(f'<details class="mark {kind} {("pixel" if k in pixels else "")}" id="{k}" data-index="{E(" ".join([k,m["name"],m["role"],m["source"],op["name"],*near.get(k,[]),toys.get(k,("", "", ""))[1],"S268" if k in deeds else ""]))}"><summary><span class="glyph" data-glyph="{k}"></span><small>{k} · {m["source"]}</small><strong>{E(m["name"])}</strong><small>{status}</small></summary><div>{"".join(parts)}</div></details>')
sc=[]
for r in reg:
 n=r['site_id'];xml=R/'research/scion'/r['xml'];root=ET.parse(xml).getroot();assert root.attrib['site']==n
 fields={f.get('name'):f.text for f in root.findall('.//field')}
 matched=[k for k,v in near.items() if n in v]
 parts=[p('Requested task',r['goal']),p('Proposed output',fields['The_Scion_Equivalent_Product']),p('State to track',r['atomic_state']),p('Acceptance test',r['proof']),p('Evidence in register',r['evidence_basis'])]
 for k,(slug,num,note) in toys.items():
  if n==num:parts +=[p('Working example',note),a(base+'experiments/'+slug+'.html','Open toy')+' · '+a('#'+k,k)]
 if n=='S268':parts+=['<p><b>Playable deeds</b> '+' · '.join(a('#'+k,k) for k in deeds)+'</p>']
 if matched:parts+=['<p><b>Suggested for</b> '+' · '.join(a('#'+k,k) for k in matched)+'</p>']
 parts+=['<p>'+a(base+'research/scion/'+r['xml'],'Read prompt XML')+' · '+a(base+'library/scion.html#'+n,'Instrument record')+'</p>']
 sc.append(f'<details class="instrument" id="{n}" data-index="{E(" ".join([n,r["title"],r["goal"],r["scion"]]))}"><summary><small>{n}</small><strong>{E(r["title"])}</strong></summary><div>{"".join(parts)}</div></details>')
assert len({m['id'] for m in marks}) == len(cards) == 413
assert set(near) == {m['id'] for m in marks if d['critics'][m['id']]['definition']}
assert len(near)==48 and len(set(by))==len(sc)==274
assert set(toys) <= set(near) and set(deeds) <= set(near)
css="""*{box-sizing:border-box}body{margin:0 auto;max-width:1280px;padding:24px clamp(14px,4vw,60px);background:#f7f5ee;color:#20231f;font:16px/1.45 system-ui}h1{font:clamp(36px,6vw,72px)/1 Georgia;margin:18px 0}header p{max-width:76ch}nav{display:flex;gap:8px;flex-wrap:wrap;margin:22px 0 8px}button,input{font:inherit;border:1px solid #777;background:#fffdf8;padding:8px 12px;border-radius:3px}button{cursor:pointer}button[aria-pressed=true]{background:#20392e;color:white}input{width:min(100%,490px)}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(145px,1fr));gap:8px;align-items:start}details{border-top:1px solid #a09d90;background:#fffdf7}details[open]{grid-column:1/-1;padding:10px;max-width:850px}summary{padding:10px;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}svg{display:block;width:96px;height:96px;margin:4px auto 13px}small{display:block;font:12px/1.5 monospace;color:#5e614f;text-transform:uppercase}strong{display:block;font-size:16px}details[open] svg{width:144px;height:144px;margin-left:0}details div{padding:0 10px 12px}details p{margin:8px 0}details b{color:#475a45}a{color:#155445}button:focus-visible,summary:focus-visible{outline:3px solid #d56c35}[hidden]{display:none!important}footer{margin:28px 0}"""
out=R/'design/language/catalog.html'
out.write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Marks and SCIONs · In Other Worlds</title><style>'''+css+'''</style><header><a href="../../index.html">← In Other Worlds</a><h1>Marks and SCIONs</h1><p>Select a silhouette to inspect its action. The 48 definitions give a task and a stopping condition. Ten entries link directly to toys. The instrument index gives the requested output and acceptance test for each of the 274 prompts.</p></header><nav aria-label="Collection">'''+''.join(f'<button data-mode="{k}">{v}</button>' for k,v in [('all','All 413 marks'),('defined','48 definitions'),('linked','10 linked toys'),('visual','365 visual actions only'),('pixel','72 pixel cuts'),('scion','274 SCIONs')])+'''</nav><input id="q" type="search" aria-label="Search collection" placeholder="Search by name, ID, plate or action"><p id="count" aria-live="polite"></p><main>'''+''.join(cards+sc)+'''</main><footer>Source snapshot · '''+a('https://github.com/hartswf0/in-other-worlds/tree/22b704523ee42db30ab1dcd347605b71701f8cea','In Other Worlds · 22b7045')+'''</footer><script src="data.js"></script><script src="marks.js"></script><script src="engine.js"></script><script>
for(const mark of IOW_MARKS){document.querySelector('[data-glyph="'+mark.id+'"]').innerHTML=IOW.markSvg(mark,false)}
const items=[...document.querySelectorAll('details')],buttons=[...document.querySelectorAll('nav button')],q=document.querySelector('#q');let mode='all';
function draw(){let count=0;for(const el of items){const has=x=>el.classList.contains(x);const keep=(mode==='scion'?has('instrument'):has('mark')&&(mode==='all'||has(mode)||(mode==='defined'&&has('linked'))))&&el.dataset.index.toLowerCase().includes(q.value.toLowerCase().trim());el.hidden=!keep;if(keep)count++}for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.mode===mode));document.querySelector('#count').textContent=count+(mode==='scion'?' instruments':' marks')}
buttons.forEach(b=>b.onclick=()=>{mode=b.dataset.mode;q.value='';items.forEach(i=>i.open=false);history.replaceState(null,'',location.pathname+location.search);draw()});q.oninput=draw;
function locate(){const el=document.getElementById(location.hash.slice(1));if(!el||!items.includes(el))return;mode=el.classList.contains('instrument')?'scion':'all';q.value='';draw();el.open=true;el.scrollIntoView()}
addEventListener('hashchange',locate);draw();locate();</script></html>''')
