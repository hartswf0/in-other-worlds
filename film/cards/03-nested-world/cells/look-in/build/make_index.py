"""S117: write the span index (documents = archive files by hash; spans; transclusion edges; permissions)."""
import json, hashlib, os
from config import *
clips = {c['id'][:8]: c for c in json.load(open(os.path.join(FILM, 'sources', 'clips.json')))}
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
docs = {}
for k in ('ce9c888a', '983d6d92', '7102b861'):
    c = clips[k]
    docs[k] = dict(clip_id=c['id'], title=c['title'], year=c['year'], path=c['media']['clip'],
                   sha256=sha(c['media']['clip']), source_url=c['page'], clip_start_s=c['start'], clip_end_s=c['end'],
                   fps=SRC_FPS, author='via movingimagearchive.com', license=LIC)
perm = lambda: dict(status='granted', basis=LIC, granted_by='archive listing (not independently verified)')
spans = {
 'S_port': dict(doc='ce9c888a', in_frame=252, out_frame=276, crop=dict(kind='rect', x0=33, y0=0, x1=273, y1=240), permission=perm()),
 'S_ring_R1': dict(doc='ce9c888a', in_frame=270, out_frame=271, crop=dict(kind='annulus_sector', cx=153.0, cy=129.0, r_in=168.5, r_out=186.0, a0=-44.0, a1=-26.0), permission=perm()),
 'S_ring_R2': dict(doc='ce9c888a', in_frame=270, out_frame=271, crop=dict(kind='annulus_sector', cx=153.0, cy=129.0, r_in=156.5, r_out=166.5, a0=10.0, a1=40.0), permission=perm()),
 'S_ring_R3': dict(doc='ce9c888a', in_frame=270, out_frame=271, crop=dict(kind='annulus_sector', cx=153.0, cy=129.0, r_in=122.5, r_out=153.5, a0=-45.0, a1=45.0), permission=perm()),
 'S_rim': dict(doc='983d6d92', in_frame=60, out_frame=61, crop=dict(kind='annulus', cx=252.0, cy=305.0, r_in=114.0, r_out=126.0), permission=perm()),
 'S_face': dict(doc='983d6d92', in_frame=40, out_frame=191, crop=dict(kind='disc_tracked', ref_frame=60, cx=252.0, cy=305.0, r=114.0), permission=perm()),
 'S_box': dict(doc='7102b861', in_frame=212, out_frame=328, crop=dict(kind='disc', lens_from_frame=327, r_screen=372.0), permission=perm()),
}
edges = [  # transclusion edges: host aperture <- span, with the film frames over which the inclusion holds
 dict(id='E1', host='AP_frame', span='S_port', film_frames=[0, 18]),
 dict(id='E2', host='PLANE_R1', span='S_ring_R1', film_frames=[18, 138]),
 dict(id='E3', host='PLANE_R2', span='S_ring_R2', film_frames=[18, 138]),
 dict(id='E4', host='PLANE_R3', span='S_ring_R3', film_frames=[18, 138]),
 dict(id='E5', host='PLANE_M_rim', span='S_rim', film_frames=[18, 230]),
 dict(id='E6', host='AP_mirror_glass', span='S_face', film_frames=[18, 138]),
 dict(id='E7', host='AP_mirror_glass', span='S_box', film_frames=[138, 230]),
]
json.dump(dict(version=1, note='Spans are addresses into archive files identified by sha256. The renderer reads pixels from the archive file at build time; no span is stored as a copied picture file.',
               documents=docs, spans=spans, edges=edges), open(SPAN_INDEX, 'w'), indent=1)
print('wrote', SPAN_INDEX)
