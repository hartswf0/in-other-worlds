"""Build the visual-language studies from authored criticism, source cuts and rated field records."""
import collections
import html
import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'design/language'
EDIT=ROOT/'research/visual/language'
e=html.escape
WORLDS=['paper','night','screen','proxy','bench']
LEVELS={'surface':'edition, texture or palette','mark':'an identifiable silhouette','relation':'a relationship between elements','operation':'a testable change of state','instrument':'a procedure that can revise a rule'}
GRADES=['Surface only','Several readings','Relation visible','Action legible']
ALIASES={'V001':'x001','V012':'x012','V057':'x057'}


def lines(path):
    return [row.split('|') for row in path.read_text().splitlines() if row.strip() and not row.startswith('#')]


def vid(n):
    return 'V%03d'%int(n)


def jwrite(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n')


def load():
    cat=json.loads((ROOT/'field-atlas/catalogue.json').read_text())
    scans={r['id']:r for r in cat['records']}
    rated={r['id']:r for r in json.loads((ROOT/'research/visual/field-palettes.json').read_text())['records']}
    ops=json.loads((EDIT/'operators.json').read_text())
    studies={}
    for n,op,subject,level,grade,cue,other,test,refs in lines(EDIT/'studies.txt'):
        k=vid(n);r=scans[k];a=rated[k]
        studies[k]=dict(id=k,title=r['title'],operator=op,subject=subject,level=level,grade=int(grade),cue=cue,alternative=other,test=test,refs=[vid(s) for s in refs.split()],world=a['world'],job=a['becomes'],family=r['family'],material=r['material'],total=a['total'],ratings=[a[s] for s in ['clarity','operative','reuse']],reason=a['reason'])
        assert op in ops and level in LEVELS
    order=[vid(s) for _,items in lines(EDIT/'order.txt') for s in items.split()]
    assert set(order)==set(studies)==set(scans) and len(order)==100
    for world,xs in lines(EDIT/'order.txt'):
        assert all(studies[vid(n)]['world']==world for n in xs.split())
    return cat,scans,rated,ops,studies,order


CORE='evidence evidence evidence door return evidence translate evidence branch branch branch branch branch branch reverse branch sequence sequence sequence sequence sequence door return reverse translate translate translate translate translate branch translate translate branch branch register compare branch register sequence branch register facet return return compare return facet facet'.split()
NAMED={
 'V001':'translate translate sequence compare branch sequence return reverse facet register',
 'V023':'door branch sequence door translate return translate return facet compare branch register translate return translate evidence door sequence register return facet evidence sequence translate facet reverse reverse evidence register index return register compare branch sequence translate facet register return branch',
 'V057':'door compare facet facet compare translate evidence door return index',
 'V059':'door compare return door facet branch reverse reverse translate compare',
 'V012':'compare evidence sequence branch sequence index',
 'V026':'door register sequence facet branch translate return',
 'V042':'register facet sequence facet translate door branch door facet register',
 'V038':'register sequence branch translate sequence return register evidence',
 'V058':'compare door','V033':'register evidence sequence sequence sequence register register register branch facet translate compare branch return translate return facet door branch register index door return compare translate compare translate return register facet sequence branch facet door branch translate',
 'V034':'facet index return facet evidence index facet door sequence branch register sequence register reverse translate compare sequence sequence evidence return compare register register translate branch facet translate index'
}
SHAPEWORDS={'door':'door|arch|jamb|tunnel|portal|room|gate|window','circle':'disc|circle|ring|orbit|globe|crescent|sphere|oval|iris|pupil','facet':'facet|hex|cell|lens|honeycomb|lobe','path':'path|fork|route|road|crossing|branch|arrow|lines|strands','grid':'grid|tile|square|matrix|checker|panel','frame':'frame|film|strip|screen','wave':'wave|ridge|flow|contour|swirl|crest','point':'dot|point|bead|star','letter':'title|word|initial|letter|type','layer':'stack|layer|tier|stair|steps|overlap'}


def small_mask(paths):
    layers=[]
    for d in paths:
        mask=np.zeros((28,28),bool)
        for poly in re.findall(r'M([^MZ]+)Z',d):
            pts=[tuple(round(int(t)*26/192)+1 for t in pair.split(',')) for pair in poly.split()]
            if len(pts)>2:
                im=Image.new('1',(28,28));ImageDraw.Draw(im).polygon(pts,fill=1)
                mask ^= np.asarray(im,dtype=bool)
        layers.append(mask)
    return (layers[0]|layers[1]).ravel()


def critiques(marks,studies):
    cold={k:(guess,int(n)) for k,guess,n in lines(EDIT/'critic.txt')}
    assert set(cold)=={m['id'] for m in marks}
    masks=np.stack([small_mask(m['paths']) for m in marks]).astype(np.int32)
    overlaps=masks@masks.T
    areas=masks.sum(1)
    iou=overlaps/np.maximum(1,areas[:,None]+areas[None,:]-overlaps)
    np.fill_diagonal(iou,-1)
    definitions={row[0]:row[1:] for row in lines(ROOT/'research/visual/mark-definitions.txt')}
    scans={}
    def source_paint(mark):
        source=mark['source']
        if source not in scans:
            scans[source]=Image.open(ROOT/'field-atlas/media'/(source+'.webp')).convert('RGB')
        original=scans[source];w,h=original.size
        crop=original.crop(tuple(round(a*b) for a,b in zip(mark['box'],(w,h,w,h)))) if mark['box'] else original.copy()
        crop.thumbnail((180,180));a=np.asarray(crop,dtype=float).reshape(-1,3)
        ground=np.median(np.asarray(original.resize((55,55)),dtype=float).reshape(-1,3),axis=0)
        dist=np.max(np.abs(a-ground),axis=1);colors=a[dist>64]
        def hx(rgb):return '#%02x%02x%02x'%tuple(np.rint(rgb).clip(0,255).astype(int))
        if not len(colors):colors=a
        chroma=colors.max(1)-colors.min(1)
        grey=colors[chroma<=44];sat=colors[chroma>44]
        # The farthest neutral quartile keeps halftone/background noise out of the ink.
        if len(grey):
            d=np.max(np.abs(grey-ground),axis=1);grey=grey[d>=np.percentile(d,72)]
        return dict(ground=hx(ground),ink=hx(np.median(grey,axis=0)) if len(grey) else ('#171b18' if ground.mean()>130 else '#f3f1e9'),signal=hx(np.median(sat,axis=0)) if len(sat) else None)
    results={}
    for i,m in enumerate(marks):
        k=m['id'];source=m['source'];guess,grade=cold[k]
        op=studies[source]['operator'];legacy=None
        if k.startswith('m'):
            op=CORE[int(k[1:])-49];legacy=k
        elif k.startswith('e'):
            legacy=k
        else:
            ix=int(k.rsplit('-',1)[1])-1; arr=NAMED.get(source,'').split()
            if ix<len(arr):
                op=arr[ix]
            elif m['role'] in ('Edition detail','Reference','Variation'):
                op='register'
            if source in ALIASES and ix<({'V001':10,'V012':6,'V057':10}[source]):
                legacy=ALIASES[source]+'-%02d'%(ix+1)
        j=int(np.argmax(iou[i])); shapes=[s for s,pattern in SHAPEWORDS.items() if re.search(pattern,guess,re.I)]
        results[k]=dict(reading=guess,grade=grade,operator=op,shapes=shapes or ['figure'],nearest=marks[j]['id'],overlap=round(float(iou[i,j])*100),legacy=legacy,paint=source_paint(m),definition=definitions.get(k[1:]) if k.startswith("m") else None)
    return results


def shortworld(name):
    return '<option value="%s">%s</option>'%(name,name.title())


def plate_link(k,studies,prefix=''):
    return '<a href="%splates/%s.html"><b>%s</b> %s</a>'%(prefix,k,k,e(studies[k]['title']))


def nav(base,active):
    pages=[('index.html','Field manual'),('marks.html','Cut marks'),('blind.html','Read blind'),('compose.html','Assemble')]
    return '<nav class="mast" aria-label="Visual language"><a class="brand" href="'+base+'../../index.html">IN OTHER WORLDS</a><span class="navlinks">'+''.join('<a '+('aria-current="page" ' if name==active else '')+'href="'+base+href+'">'+name+'</a>' for href,name in pages)+'<a href="'+base+'../../continuum/index.html">Continuum</a></span></nav>'


def page(title,body,base='',active='',marks=False,world='paper'):
    scripts=['data.js','engine.js']+(['marks.js'] if marks else [])+['ui.js']
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f5f2ea"><title>'+e(title)+' · In Other Worlds</title><link rel="icon" href="'+base+'../../favicon.svg"><link rel="stylesheet" href="'+base+'../worlds.css"><link rel="stylesheet" href="'+base+'manual.css"></head><body data-world="'+world+'" data-base="'+base+'"><a class="skip" href="#main">Skip to content</a>'+nav(base,active)+'<main id="main">'+body+'</main><footer><a href="'+base+'../../index.html">In Other Worlds</a><a href="'+base+'../../continuum/index.html">Unbroken continuum</a><a href="'+base+'design.html">Design document</a><a href="'+base+'../../language/shapes.html">Earlier shape index</a></footer>'+''.join('<script defer src="'+base+f+'"></script>' for f in scripts)+'</body></html>\n'


def widget(k,studies,base,compact=False):
    st=studies[k]
    return '<div class="machine'+(' compact' if compact else '')+'" data-study="'+k+'" data-world="'+st['world']+'"><div class="workfield"><img class="fallback" alt="'+e(st['subject'])+' diagram" src="'+base+'vectors/'+k+'.svg"><svg hidden class="live" viewBox="0 0 232 128" aria-hidden="true"></svg></div><div class="mechanism"><div class="stephead"><span class="stepindex">1 / 4</span><strong class="stage">Initial state</strong></div><p class="readout" aria-live="polite"></p><div class="controls"><button type="button" data-cmd="back" aria-label="Previous state">←</button><button type="button" data-cmd="next" aria-label="Next state">→</button><button type="button" data-cmd="play">Play</button>'+('' if compact else '<label>World <select class="theme" aria-label="Diagram world">'+''.join(shortworld(w) for w in WORLDS)+'</select></label>')+'</div></div>'+('' if compact else '<p class="application"></p><div class="downloads"><a href="'+base+'vectors/'+k+'.svg" download>Vector SVG</a><button data-cmd="animation">Animated SVG</button><button data-cmd="still">Current state SVG</button></div>')+'</div>'


def continuum_block(k,studies,ops,nxt):
    st=studies[k];op=ops[st['operator']]
    return '<div class="working-rule"><p class="label">'+e(st['level'])+' · '+e(op['name'])+'</p>'+widget(k,studies,'../design/language/',True)+'<p><strong>Without the caption</strong> '+e(st['cue'])+' '+e(st['alternative'])+'</p><p class="crossread"><a href="../design/language/plates/'+k+'.html">Open '+k+' study →</a> · '+''.join('<a href="#'+q+'">'+q+'</a> ' for q in st['refs'])+'</p>'+('<p class="handoff">Continue to <a href="#'+nxt+'">'+e(studies[nxt]['subject'])+'</a></p>' if nxt else '')+'</div>'


def write_pages():
    cat,scans,rated,ops,st,order=load()
    marks=json.loads((OUT/'marks.js').read_text().split('=',1)[1].strip()[:-1]);reviews=critiques(marks,st)
    family={f['id']:f for f in cat['families']};classes={c['id']:c['name'] for c in cat['classes']}
    data=dict(ops=ops,studies=st,order=order,critics=reviews,grades=GRADES,worlds=WORLDS)
    (OUT/'data.js').write_text('globalThis.IOW_DATA='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    for sub in ('plates','relations','vectors'): (OUT/sub).mkdir(parents=True,exist_ok=True)
    counts=collections.Counter(m['source'] for m in marks)
    def visible(k):
        return '<img loading="lazy" class="cover" src="../../field-atlas/'+scans[k]['image']+'" alt="'+e(scans[k]['title'])+'">'
    def reference_links(ids,prefix):
        return '<div class="ref-list">'+''.join(plate_link(i,st,prefix) for i in ids)+'</div>'
    for k in order:
        r=st[k];scan=scans[k];op=ops[r['operator']];f=family[r['family']]
        rel=r['refs'];pos=order.index(k);prev=order[pos-1] if pos else None;nxt=order[pos+1] if pos<99 else None
        local=[m for m in marks if m['source']==k or (k=='V018' and m['id'].startswith('m'))]
        cuts=''
        if local:
            cuts='<section><div class="sectionhead"><h2>'+('The six sheets in this overview' if k=='V018' else 'Marks on this plate')+'</h2><span>'+str(len(local))+' shapes</span></div><div class="cut-preview">'+''.join('<a href="../marks.html#'+m['id']+'"><span class="smallmark" data-mark="'+m['id']+'"></span><span>'+e(m['name'])+'</span></a>' for m in local)+'</div></section>'
        motion=('<button class="source-motion" data-still="../../../field-atlas/'+scan['image']+'" data-motion="../../../field-atlas/'+scan['motion']+'">Play original '+str(scan['frames'])+'-frame pair</button>' if 'motion' in scan else '')
        palette=''.join('<span style="--sw:'+s['hex']+'"><i></i><b>'+s['role']+'</b> '+s['hex']+'</span>' for s in rated[k]['palette'])
        side='<div class="sectionhead"><h2>Read the sign</h2><span>'+GRADES[r['grade']]+' · '+str(r['grade'])+'/3</span></div><dl class="pairs"><dt>Visible cue</dt><dd>'+e(r['cue'])+'</dd><dt>Another reading</dt><dd>'+e(r['alternative'])+'</dd><dt>Test it</dt><dd>'+e(r['test'])+'</dd></dl>'
        tags=k+' / '+classes[r['material']]+' / '+r['world'].title()+' world'
        lab='<div class="labpair"><figure><a href="../../../field-atlas/'+scan['image']+'"><img class="plate-img" src="../../../field-atlas/'+scan['image']+'" alt="'+e(scan['reading'])+'"></a><figcaption>Source plate · '+str(scan['width'])+' × '+str(scan['height'])+'</figcaption>'+motion+'</figure><div>'+widget(k,st,'../')+'<a class="under" href="../relations/'+r['operator']+'.html">'+e(op['name'])+' across worlds →</a></div></div>'
        reducer='<div class="reduction"><a href="../vectors/'+k+'-reading.svg" download><img src="../vectors/'+k+'-reading.svg" alt="'+e(r['cue'])+'"></a><p><b>Source reduction</b> · <a href="../vectors/'+k+'-reading.svg" download>Download SVG</a></p></div>'
        lab=lab.replace('</figure>',reducer+'</figure>')
        meta='<section>'+side+'</section><section><h2>Where it belongs</h2><dl class="pairs"><dt>Level</dt><dd>'+r['level'].title()+' · '+LEVELS[r['level']]+'</dd><dt>Operative family</dt><dd>'+e(f['name'])+' · '+e(f['verb'])+'</dd><dt>Source-plate rating</dt><dd>'+str(r['total'])+'/9 · clarity '+str(r['ratings'][0])+' · operation '+str(r['ratings'][1])+' · reuse '+str(r['ratings'][2])+'. '+e(r['reason'])+'</dd><dt>Downstream use</dt><dd>'+e(scan['use'])+' <a href="../../../'+f['path']+'">'+e(f['experiment'])+'</a></dd></dl><div class="swatchrow">'+palette+'</div></section>'
        source='<section><h2>Source reading</h2><p>'+e(scan['reading'])+'</p><details><summary>Read the transcription</summary><p class="transcription">'+e('\n'.join(line.rstrip() for line in scan['transcription'].splitlines()))+'</p><p class="label">'+e(scan['original'])+'</p></details></section>'
        code='<section><h2>Use this study in code</h2><pre class="sample"><code>const study = IOW_DATA.studies.'+k+';\nconst recipe = IOW.recipe(study);\nconst result = IOW.run(recipe, 3);</code></pre><div class="actions"><a href="../compose.html?source='+k+'">Assemble from '+k+' →</a><a href="../../../continuum/index.html#'+k+'">Return to the scroll</a></div></section>'
        if k in ('V033','V034','V038','V039','V040'):
            code=code.replace('</section>', '<p><a href="../../../disassembly/'+k.lower()+'.html">Inspect the numbered sheet components and reassemble their layers →</a></p></section>')
        if k in ('V025','V022','V045'):
            code=code.replace('</section>', '<p><a href="../../../film/index.html">Play the six-mark roof film and compare its eight endings →</a></p></section>')
        neighbors='<div class="page-turn">'+('' if not prev else '<a href="'+prev+'.html">← '+e(st[prev]['title'])+'</a>')+('' if not nxt else '<a href="'+nxt+'.html">'+e(st[nxt]['title'])+' →</a>')+'</div>'
        body='<header class="studyhead"><p class="kicker">'+e(tags)+'</p><h1>'+e(r['title'])+'</h1><p class="intro">'+e(r['test'])+'</p></header>'+lab+meta+cuts+'<section><h2>Read alongside</h2>'+reference_links(rel,'../')+'</section>'+source+code+neighbors
        (OUT/'plates'/(k+'.html')).write_text(page(r['title'],body,'../',marks=bool(local)))
    for name,op in ops.items():
        ids=[vid(v) for v in op['examples']];active=[i for i in ids if st[i]['operator']==name][:2]
        boxes=''.join('<article><div class="sectionhead"><h3><a href="../plates/'+i+'.html">'+e(st[i]['title'])+'</a></h3><span>'+i+'</span></div>'+widget(i,st,'../')+'<p>'+e(st[i]['test'])+'</p></article>' for i in active)
        table='<table><thead><tr><th>World</th><th>What the relation does there</th></tr></thead><tbody>'+''.join('<tr><th>'+w.title()+'</th><td>'+e(v)+'</td></tr>' for w,v in zip(WORLDS,op['worlds']))+'</tbody></table>'
        body='<header class="studyhead"><p class="kicker">Relation study / '+op['noun']+'</p><h1>'+e(op['title'])+'</h1><p class="intro">'+e(op['rule'])+'</p></header><div class="pairgrid">'+boxes+'</div><section class="essay"><h2>How the plates make the distinction</h2><p>'+e(op['essay'])+'</p><p>'+e(op['failure'])+'</p></section><section><h2>One diagram in five worlds</h2>'+table+'</section><section><h2>Contract</h2><dl class="pairs"><dt>Requires</dt><dd>'+e(op['needs'])+'</dd><dt>Produces</dt><dd>'+e(op['writes'])+'</dd></dl><a class="action" href="../compose.html?source='+ids[0]+'">Use this operation →</a></section><section><h2>Across the collection</h2>'+reference_links([i for i in order if st[i]['operator']==name or i in ids],'../')+'</section>'
        (OUT/'relations'/(name+'.html')).write_text(page(op['title'],body,'../'))
    mapcards=''.join('<a class="opcard" href="relations/'+key+'.html"><img loading="lazy" src="vectors/'+vid(op['examples'][0])+'.svg" alt=""><span class="kicker">'+op['noun']+'</span><b>'+e(op['name'])+'</b></a>' for key,op in ops.items())
    firsts=['V025','V031','V029']
    opening='<div class="opening"><header><p class="kicker">A workshop of potential media</p><h1>The visual<br><em>language</em></h1><p class="intro">A world begins when a mark gives someone a move to make. What happens next gives that mark its meaning.</p><a class="action" href="../../continuum/index.html#V025">Enter the 100-image continuum →</a></header><div class="openinggroup">'+''.join('<a href="plates/'+k+'.html"><img src="vectors/'+k+'.svg" alt=""><span><b>'+k+'</b> '+e(st[k]['subject'])+'</span></a>' for k in firsts)+'</div></div>'
    walks=[('One circle, three jobs','Rain is visible through a hole. A world flips across a hinge. A point acquires an address.',firsts),('An eye or an unfinished world?','A shared seam can admit another member. A shared pupil gives another view of the same event.',['V027','V036','V024','V037']),('How many doors really open?','A depicted opening, a closed panel, a turned head and an actual crossing produce different histories.',['V032','V097','V100','V096'])]
    clusters=''.join('<article class="walk"><div><h3>'+t+'</h3><p>'+body+'</p></div><div class="walkplates">'+''.join('<a href="plates/'+k+'.html">'+visible(k)+'<span>'+k+'</span></a>' for k in ids)+'</div></article>' for t,body,ids in walks)
    body=opening+'<section><div class="sectionhead"><h2>Three close readings</h2><span>Start with a difference</span></div>'+clusters+'</section><section><h2>Eleven reusable operations</h2><div class="opgrid">'+mapcards+'</div></section><section><h2>From image to instrument</h2><div class="toolgrid"><a href="marks.html"><strong>413 cut marks</strong><span>Inspect each silhouette, its nearest look-alike and its proposed movement.</span></a><a href="blind.html"><strong>Read without labels</strong><span>Try a shuffled mark at icon size and record what it communicates.</span></a><a href="compose.html"><strong>Assemble a sentence</strong><span>Carry one subject and its history through successive operations.</span></a><a href="design.html"><strong>Design document</strong><span>Levels, evidence, color, motion and the contracts between operations.</span></a></div></section><section><div class="sectionhead"><h2>One hundred source studies</h2><span>In continuum order</span></div>'+reference_links(order,'')+'</section>'
    (OUT/'index.html').write_text(page('The visual language',body,active='Field manual'))
    pheader=lambda a,b,c:'<header class="studyhead"><p class="kicker">'+a+'</p><h1>'+b+'</h1><p class="intro">'+c+'</p></header>'
    body=pheader('Source traces / 413 marks','The cut marks','Inspect the silhouette, its source, what survived at icon size and how it moves when given an operation.')+'<div id="mark-inspector"></div><section><h2>Find a mark</h2><div class="filters"><label>Name, shape or source <input id="mark-search" type="search" placeholder="e.g. V023, circle, doorway"></label><label>Use <select id="role"><option value="">All roles</option>'+''.join('<option>'+v+'</option>' for v in sorted({m['role'] for m in marks}))+'</select></label><label>Reads at icon size <select id="grade"><option value="">All scores</option>'+''.join('<option value="'+str(i)+'">'+str(i)+' · '+t+'</option>' for i,t in enumerate(GRADES))+'</select></label></div><p id="mark-count" class="kicker" aria-live="polite"></p><div id="mark-grid" class="markgrid"></div></section>'
    (OUT/'marks.html').write_text(page('Cut marks',body,active='Cut marks',marks=True))
    body=pheader('Uncaptioned silhouettes','Read blind','Look at one neutral mark. Describe what you see and what action you would expect before you reveal its name.')+'<div id="blind-app"></div><section><h2>What this checks</h2><p>Source captions and family colors are hidden. Integrated letters remain part of the silhouette. The optional shape description gives a nonvisual route into the same comparison. Your ratings stay in this browser until you export them.</p><a class="under" href="design.html">Read the scoring method →</a></section>'
    (OUT/'blind.html').write_text(page('Read blind',body,active='Read blind',marks=True))
    body=pheader('A subject, a move, a consequence','Assemble a sentence','Start with a trace, a facet or a threshold. Bind a cut mark to your subject and carry its state into the next operation.')+'<div id="composer"></div>'
    (OUT/'compose.html').write_text(page('Assemble a sentence',body,active='Assemble',marks=True))
    doc=(EDIT/'design.md').read_text();parts=[]
    for sec in doc.split('\n## ')[1:]:
        title,body=sec.split('\n',1);bits=[]
        for para in body.strip().split('\n\n'):
            if para.startswith('|'):
                rows=[x.strip('|').split('|') for x in para.splitlines()];bits.append('<table>'+''.join('<tr>'+''.join(('<th>' if i==0 else '<td>')+e(s.strip())+('</th>' if i==0 else '</td>') for s in rr)+'</tr>' for i,rr in enumerate(rows) if i!=1)+'</table>')
            else:bits.append('<p>'+e(para)+'</p>')
        parts.append('<section class="essay"><h2>'+e(title)+'</h2>'+''.join(bits)+'</section>')
    dhead=pheader('Design document','How the language works','The same shape can reveal an event, give an address or invite a move. Build the relation that makes the difference observable.')
    (OUT/'design.html').write_text(page('Design document',dhead+''.join(parts)+'<section><h2>Operation contracts</h2><div class="opgrid">'+mapcards+'</div><a class="action" href="../../research/visual/language/design.md" download>Download the design document</a></section>'))
    # Standalone vectors are generated by exactly the same renderer used by the interactive pages.
    subprocess.run(['node',str(ROOT/'tools/language_vectors.cjs')],cwd=ROOT,check=True)
    return len(st),len(marks)

if __name__=='__main__':print(write_pages())
