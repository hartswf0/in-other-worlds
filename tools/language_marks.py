"""Trace isolated source marks to two actual paths. Coordinates are fractions of the intact web plate."""
from pathlib import Path
import json
import re
import numpy as np
from PIL import Image
from scipy import ndimage
from contourpy import contour_generator

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'field-atlas/media'
OUT = ROOT / 'design/language'
INK = 'var(--mark-ink,currentColor)'
SIGNAL = 'var(--mark-signal,#ba4632)'


def simplify(points, tolerance=.47):
    if len(points) <= 2:
        return points
    a, b = points[0], points[-1]
    v = b - a
    scale = np.sum(v*v)
    t = np.clip(((points-a) @ v) / scale, 0, 1) if scale else 0
    delta = points - (a + np.outer(t, v) if scale else a)
    dist = np.sum(delta*delta, axis=1)
    k = int(np.argmax(dist))
    if dist[k] <= tolerance*tolerance:
        return np.array([a,b])
    return np.vstack((simplify(points[:k+1],tolerance)[:-1], simplify(points[k:],tolerance)))


def outline(mask):
    if not mask.any():
        return ''
    parts=[]
    for line in contour_generator(z=np.pad(mask.astype(float),1)).lines(.5):
        if len(line)<5:
            continue
        p = np.rint((simplify(line)-1)*2).astype(int)
        if len(p)<4:
            continue
        parts.append('M'+' '.join(f'{x},{y}' for x,y in p[:-1])+'Z')
    return ''.join(parts)


def trace(ink,signal):
    yy,xx=np.nonzero(ink|signal)
    if len(xx)<4:
        raise ValueError('Empty cut')
    b=(int(xx.min()),int(yy.min()),int(xx.max())+1,int(yy.max())+1)
    d=max(b[2]-b[0],b[3]-b[1]); sz=96
    paths=[]
    for a in (ink,signal):
        cut=Image.fromarray((a*255).astype('uint8')).crop(b)
        can=Image.new('L',(d+8,d+8))
        can.paste(cut,((d+8-cut.width)//2,(d+8-cut.height)//2))
        paths.append(outline(np.asarray(can.resize((sz,sz),Image.Resampling.LANCZOS))>=112))
    return paths


def build():
    cat=json.loads((ROOT/'field-atlas/catalogue.json').read_text())
    src={r['id']:r for r in cat['records']}
    records=[]
    images={}
    def add(key,vid,name,role,paths,box=None,gloss=''):
        records.append(dict(id=key,source=vid,name=name,role=role,paths=paths,box=box,gloss=gloss))
    glossary={m['number']:m['gloss'] for f in cat['families'] for m in f['marks']}
    for m in json.loads((ROOT/'design/marks.json').read_text())['marks']:
        if not (m['id'].startswith('m') or m['id'].startswith('e')):
            continue
        a=[]
        for layer in ('ink','acc'):
            path=ROOT/'design/marks'/(m['id']+'-'+layer+'.png')
            if path.exists():
                a.append(np.asarray(Image.open(path).getchannel('A'))>=112)
            else:
                a.append(None)
        shape=next(i.shape for i in a if i is not None)
        p=trace(*(x if x is not None else np.zeros(shape,bool) for x in a))
        add(m['id'],m['source'],m['name'],'Vocabulary' if m['number'] else 'Emblem',p,gloss=glossary.get(m['number'],''))
    def cut(n,box,name,role='Vocabulary',dark=False,gloss='',ign=None):
        vid=f'V{n:03}'; im=images.setdefault(n,Image.open(SRC/(vid+'.webp')).convert('RGB')) if n not in images else images[n]
        w,h=im.size; vals=[max(0,round(v*p)) for v,p in zip(box,(w,h,w,h))]
        ar=np.asarray(im.crop(tuple(vals)),dtype=float)
        lum=ar@np.array([.213,.715,.072]); ch=ar.max(2)-ar.min(2)
        if dark:
            fg=(lum>91)|((ch>65)&(ar.max(2)>105))
            acc=fg&(ch>43); ink=fg&~acc
        else:
            bg=np.percentile(ar.reshape(-1,3),87,axis=0)
            fg=((bg-ar).max(2)>59)&((lum<np.dot(bg,[.213,.715,.072])-34)|(ch>65))
            acc=fg&(ch>48)&(ar.max(2)>62);ink=fg&~acc
        if ign:
            yy,xx=np.indices(fg.shape); keep=ign(xx/fg.shape[1],yy/fg.shape[0]);ink &=keep;acc &=keep
        for a in (ink,acc):
            lab,count=ndimage.label(a);sizes=np.bincount(lab.ravel());a &= sizes[lab]>=max(2,int(a.size*.00014))
        key=f'{vid.lower()}-{1+sum(r["source"]==vid for r in records):02d}'
        add(key,vid,name,role,trace(ink,acc),[round(x,4) for x in box],gloss)
    def grid(n,cols,x0,x1,rows,names,role='Vocabulary',dark=False,pad=.025,glosses=None):
        dx=(x1-x0)/cols
        for i,name in enumerate(names):
            ri,ci=divmod(i,cols);y0,y1=rows[ri]
            cut(n,(x0+(ci+pad)*dx,y0,x0+(ci+1-pad)*dx,y1),name,role,dark,glosses[i] if glosses else '')
    def words(n):
        return [(m.group(1).strip(),m.group(2).strip()) for m in re.finditer(r'^\d+\. (.*?) / (.*?)$',src[f'V{n:03}']['transcription'],re.M)]
    def split(s): return s.split('|')
    a=words(1)
    if not a:
        a=list(zip(split('One Letter|Film Kept Off|Two Lists|Not Quite|Subjunctive|Stanza|Make the Means|Negative Mirror|Worlds Make Worlds|Potential Workshops'),split('A word becomes a world.|Translation becomes action.|A world that exists for a while.|A metaphor you can run.|As if another world could be.|A figure becomes a place.|An apparatus that changes itself.|Encounter without possession.|A world that makes another world.|A workshop of potential media.')))
    grid(1,5,.012,.991,[(.147,.401),(.550,.790)],[i[0] for i in a],glosses=[i[1] for i in a])
    forces=split('Attraction / Repulsion|Concealment / Revelation|Anticipation / Interruption|Pursuit / Escape|Repetition / Deviation|Knowledge / Ignorance')
    grid(12,6,.014,.985,[(.15,.322)],forces)
    grid(12,10,.025,.986,[(.400,.476),(.507,.578),(.616,.685)],[f'Line variation {i:02}' for i in range(1,31)],'Variation')
    grid(12,4,.016,.793,[(.729,.973)],split('Linked field|Four lobes|Orbital paths|Interference pair'),'Variation')
    a=words(23)
    grid(23,8,.005,.998,[(.143,.235),(.295,.375),(.449,.526),(.59,.657),(.733,.801)],[i[0] for i in a],glosses=[i[1] for i in a])
    cut(26,(.275,.24,.719,.554),'Landscape doorway','Emblem')
    grid(26,6,.032,.693,[(.871,.907)],split('Describe|Watch|Build|Play|Translate|Iterate'))
    for box,name in [((.27,.064,.712,.218),'Wire room'),((.247,.242,.744,.373),'Compound lenses'),((.24,.433,.746,.595),'Tree and roots'),((.27,.628,.72,.757),'Three overlapping discs'),((.27,.792,.73,.922),'Divided globe')]:
        cut(24,box,name,'Edition detail')
    patterns=[('Media',.348,.408,'Text|Image|Video|Film|Audio|Archive|Database'),('Operation',.491,.545,'Describe|Imagine|Build|Render|Compare|Branch|Regenerate|Transform|Loop'),('World',.627,.684,'World|Portal|Path|Grid|Map|Player|Executable World|Simulation'),('Relation',.765,.825,'Translate|Overlap|Remix|Recurse|Layer|Network|Signal|Variant')]
    for role,y0,y1,s in patterns:
        a=split(s);grid(33,len(a),.022,.976,[(y0,y1)],a,role,True,pad=.083)
    grid(33,4,.207,.873,[(.035,.23)],split('Multimedia as world|Generative world|Branching realities|Archive and simulation'),'Edition detail',True)
    grid(34,3,.009,.225,[(.510,.597),(.63,.716)],split('Cluster|Globe|Vortex|Compound trace|Film eye|Radiant point'),'Emblem',True)
    grid(34,5,.236,.737,[(.505,.595),(.63,.715)],split('Compound facets|Portals|Film strips|Branching paths|World layers|Waveforms|Grids|Orbital circles|Global flows|Spectral contours'),'Edition detail',True)
    grid(34,12,.013,.516,[(.788,.825)],split('Play|Pause|Rec|Loop|Mix|Layers|Archive|Code|Game|World|Remix|Explore'),'Vocabulary',True,pad=.055)
    cut(36,(.327,.401,.67,.587),'Open seventh facet','Emblem')
    for x,y,s in [(.212,.138,'Text'),(.504,.069,'Play'),(.798,.139,'Controller'),(.937,.5,'Code'),(.797,.867,'Film'),(.504,.929,'Infinity'),(.211,.866,'Layers'),(.068,.5,'Camera')]:
        cut(38,(x-.039,y-.052,x+.039,y+.052),s,'Vocabulary',True)
    cut(43,(.283,.235,.652,.388),'Orbital paths','Edition detail',True)
    for row,ys in enumerate([[(.013,.10),(.182,.255)],[(.354,.483),(.513,.638)],[(.681,.785),(.832,.927)]]):
        for side,(x0,x1) in enumerate([(.009,.492),(.51,.994)]):
            label=['Compound optic','Specimen','Blue letterform','Violet construction','Film identity','Red threshold'][row*2+side]
            grid(41,5,x0,x1,ys,[f'{label} {i:02}' for i in range(1,11)],'Edition detail')
    grid(42,5,.016,.994,[(.032,.37),(.535,.824)],split('Perspective lettering|Compound sphere|Film frames|Room cluster|Film sail|Nested profiles|Branching circuit|Climbed portal|Room in a cube|City of letters'),'Edition detail')
    grid(50,6,.022,.924,[(.026,.174),(.223,.374),(.419,.57),(.621,.77),(.814,.96)],[f'Specimen {i:02}' for i in range(1,31)],'Reference')
    grid(51,2,.017,.976,[(.081,.234),(.302,.456),(.524,.675),(.747,.90)],split('Micrograph wordmark|Planetary plate|Geophysical emblem|Interference topography|Thermal flow|Bifurcated world|Fluid field|Interface systems'),'Edition detail',True,pad=.07)
    grid(52,2,.012,.986,[(.083,.215),(.316,.452),(.528,.678),(.752,.902)],split('Triple globe|Flow globe|Sectioned planet|Interference globe|Planetary line|Atmospheric landscape|Orbit sequence|Planetary interface'),'Edition detail',True,pad=.065)
    grid(53,2,.025,.975,[(.118,.268),(.33,.474),(.748,.926)],split('Wave masthead|Printed title|Intersecting seas|Stream title|Portrait and waves|Compound lenses'),'Edition detail',pad=.05)
    grid(53,4,.049,.475,[(.537,.585),(.602,.657)],[f'Current study {i:02}' for i in range(1,9)],'Edition detail')
    grid(53,3,.514,.973,[(.523,.661)],split('Square badge|Poster crop|Rounded badge'),'Edition detail')
    grid(55,3,.113,.998,[(.399,.466),(.504,.566),(.609,.675),(.712,.77),(.817,.869),(.909,.968)],[f'Visible board position {i:02}' for i in range(1,19)],'Reference',pad=.07)
    grid(56,5,.014,.99,[(.156,.391),(.547,.79)],split('Reduction and orbit|Cut silhouette|Window and point|Infinity|Nested contours|Door and route|Planet in rings|Meeting masses|Star and point|Curve and horizon'),'Edition detail')
    grid(57,5,.012,.989,[(.095,.337),(.584,.813)],split('The Threshold|The Encounter|The Nested World|The Open World|The Variation|The Bridge|The Palimpsest|The Elsewhere|The Loop|The Constellation'))
    cut(58,(.145,.139,.461,.706),'Overlap','Relation');cut(58,(.646,.112,.89,.702),'Wedge at the doorway','Relation')
    grid(59,5,.01,.989,[(.089,.351),(.583,.838)],split('The Threshold|The Encounter|The Loop|The Inhabitant|Worlds Within|The Branch|The Shift|Alternate Gravity|The Transformation|The Common Ground'))
    cut(60,(.079,.135,.902,.686),'Hillside triptych','Emblem')
    assert len({r['id'] for r in records})==len(records)
    (OUT/'marks.js').write_text('globalThis.IOW_MARKS='+json.dumps(records,ensure_ascii=False,separators=(',',':'))+';\n')
    return records

if __name__=='__main__':
    marks=build()
    print('Traced',len(marks),'marks from',len({m['source'] for m in marks}),'plates.')
