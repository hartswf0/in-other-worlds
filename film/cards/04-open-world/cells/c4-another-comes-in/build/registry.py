"""registry.py -- S140: write registry/components.json (every visitor as a component: author, licence, dependencies
by path+sha256, placement, remix revision) and B16's registry/cast_manifest.json (the slot and who is cast in it).
Mattes are copied from the work folder into layers/<id>/ so that the registry points only at files in this cell
(mattes) and at the read-only archive cache frames extracted under sources/ (git-ignored; re-extract with ffmpeg)."""
import os,json,hashlib,shutil,cv2,numpy as np
from common import *
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def rt(a,b):
    out=[];j=0
    while a+int(round(j*29.97/24))<=b: out.append(a+int(round(j*29.97/24))); j+=1
    return out
NV='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
PAGE='https://www.movingimagearchive.com/sources/'
C=[
 dict(id='children-1951',who='three schoolgirls walking toward the camera across a street',raw='children',clip='814e3e9c-8cee-567f-a8b8-63531e36fd1b',
      title='Duck and Cover (1951)',author='via movingimagearchive.com',license='Public domain (US government civil defense film, 1951); archive listing not independently verified',
      page=PAGE+'duck-and-cover?clip=814e3e9c-8cee-567f-a8b8-63531e36fd1b',src_fps=24,frames=list(range(49,89)),
      place=dict(s=0.6,ox=-180,oy=312),sound=None,revision=1),
 dict(id='youth-1949',who='a young man in a leather jacket comes in round a door edge, hat in hand, smiling',raw='youth',clip='a267fee7-4232-5d06-bef6-10f5d773c07f',
      title="Dating: Do's and Don'ts (1949)",author='via movingimagearchive.com',license=NV,
      page=PAGE+'dating-do-s-and-don-ts?clip=a267fee7-4232-5d06-bef6-10f5d773c07f',src_fps=29.97,frames=rt(38,92),
      place=dict(s=1.7,oy=144,anchor='jamb',jamb_x=120,pan='tracked'),sound='own sync sound',revision=1),
 dict(id='toddler-1938',who='a toddler in white with a palm on the wall, who turns and looks at us',raw='toddler',clip='cd47717f-5187-5c9f-a94b-4336c872ccf6',
      title='[Amateur films: Ivan Besse collection: Britton, South Dakota 1938-39] (Part I)',author='Ivan Besse, via movingimagearchive.com',license=NV,
      page=PAGE+'amateur-films-ivan-besse-collection-britton-south-dakota-1938-39-part-i-24dfd9e6?clip=cd47717f-5187-5c9f-a94b-4336c872ccf6',src_fps=29.97,frames=rt(52,124),
      place=dict(s=2.6,ox=-222,oy=336),sound=None,revision=1),
 # the deliberately bad component: the same 1949 frames with NO matte (a full rectangle). It must be rejected by import_rule.
 dict(id='BAD-unmatted-plate',who='the 1949 frame as a rectangle, background and all',raw='youth',clip='a267fee7-4232-5d06-bef6-10f5d773c07f',
      title="Dating: Do's and Don'ts (1949)",author='via movingimagearchive.com',license=NV,
      page=PAGE+'dating-do-s-and-don-ts?clip=a267fee7-4232-5d06-bef6-10f5d773c07f',src_fps=29.97,frames=rt(40,70),
      place=dict(s=1.7,ox=-336,oy=144),sound=None,revision=1,unmatted=True),
]
def main():
    os.makedirs(os.path.join(CELL,'registry'),exist_ok=True); out={}
    for c in C:
        d=os.path.join(CELL,'layers',c['id']); os.makedirs(d,exist_ok=True); deps=[]
        for f in c['frames']:
            src=raw(c['raw'],f); mp=os.path.join(d,'m%04d.png'%f)
            if c.get('unmatted'):
                im=cv2.imread(src); cv2.imwrite(mp,np.full(im.shape[:2],255,np.uint8))
            else: shutil.copyfile(os.path.join(SRC,'matte',c['raw'],'m%04d.png'%f),mp)
            deps.append(dict(src_frame=f,frame=os.path.relpath(src,CARD),frame_sha=sha(src),matte=os.path.relpath(mp,CARD),matte_sha=sha(mp)))
        cc={k:v for k,v in c.items() if k not in('raw',)}
        cc['type']='visitor component'; cc['dependencies']=dict(source_clip='lab/clips/%s.mp4'%c['clip'],frames=deps,
            matte_method='propagated GrabCut (cv2), build/matte.py + matte_cfg.json; no SAM model installed',
            sound=('lab/clips/%s.mp4 audio, source seconds %.3f-%.3f'%(c['clip'],c['frames'][0]/c['src_fps'],(c['frames'][-1]+1)/c['src_fps'])) if c['sound'] else 'none in the clip (silent); the street bed is heard')
        cc['remix']=dict(revision=c['revision'],derived_from=c['page'],changes='cut out frame by frame; scaled and placed; no grade, no retiming (real-time sampling of a 29.97 fps file at 24 fps where needed)',permission='reuse and recasting allowed by the declared licence; attribution carried in ledger.json')
        cc['raw']=c['raw']; out[c['id']]=cc
    json.dump(out,open(os.path.join(CELL,'registry','components.json'),'w'),indent=1)
    man=dict(slot=dict(what='the opening in the green wall, inside camera',screen_x=[64,512],threshold_y=955,plate='build/wallplate.py',occlusion_matte='layers/wall_alpha.png'),
             time_base='24 fps, film frames',cast=['children-1951','youth-1949','toddler-1938'],empty_hold_frames=dict(before=18,between=12,after=30))
    json.dump(man,open(os.path.join(CELL,'registry','cast_manifest.json'),'w'),indent=1)
if __name__=='__main__': main()
