"""Write reusable cut-outs (RGBA) for the editor, and ledger.json. The film itself is rendered from spans, not from these files."""
import json, os, hashlib
import numpy as np, cv2
from config import *
import render
R = render.Renderer(); ix = R.ix; os.makedirs(LAYERS, exist_ok=True); man = {}
def save(name, bgr, alpha, note):
    p = os.path.join(LAYERS, name + '.png')
    cv2.imwrite(p, np.dstack([bgr, (alpha * 255).astype(np.uint8)]))
    cv2.imwrite(os.path.join(LAYERS, name + '_matte.png'), (alpha * 255).astype(np.uint8))
    man[name] = dict(file='layers/%s.png' % name, matte='layers/%s_matte.png' % name, note=note, sha256=hashlib.sha256(open(p, 'rb').read()).hexdigest())
for n in ('R1', 'R2', 'R3'):
    tex, Rr, c = R.ring_texture(n)
    Y, X = np.mgrid[-Rr:Rr + 1, -Rr:Rr + 1]; d = np.hypot(X, Y)
    a = np.clip(c['r_out'] + .5 - d, 0, 1) * np.clip(d - c['r_in'] + .5, 0, 1)
    save('ring_' + n, tex, a, 'span S_ring_%s; annulus r %.1f..%.1f source px; sector %g..%g deg mirror-repeated; centre of image = ring centre' % (n, c['r_in'], c['r_out'], c['a0'], c['a1']))
src, _ = R.resolve('S_rim', 0); c = ix['spans']['S_rim']['crop']; q = 130
crop = src[int(c['cy']) - q:int(c['cy']) + q + 1, int(c['cx']) - q:int(c['cx']) + q + 1]
Y, X = np.mgrid[-q:q + 1, -q:q + 1]; d = np.hypot(X, Y)
save('mirror_rim', crop, np.clip(c['r_out'] + .5 - d, 0, 1) * np.clip(d - c['r_in'] + .5, 0, 1), 'span S_rim; annulus r 114..126; the glass is left empty (alpha 0)')
save('mirror_face_ref', crop, np.clip(114 + .5 - d, 0, 1), 'span S_face at its reference frame 60, disc r 114; a still for placement only, the film uses the moving span')
s = ix['spans']['S_box']; fr = R.doc_frames('7102b861'); L = R.lens()
for nm, i in (('box_lens_dark', 212), ('box_lens_capped', 327)):
    im = fr[i]; h, w = im.shape[:2]; Y, X = np.mgrid[0:h, 0:w]
    rr = R_FC / (RAD[3] / L['rx']); a = np.clip(rr + .5 - np.hypot(X - L['cx'], (Y - L['cy']) * L['rx'] / L['ry']), 0, 1)
    save(nm, im, a, 'span S_box source frame %d, disc as used in shot C (source px)' % i)
json.dump(man, open(os.path.join(LAYERS, 'layers.json'), 'w'), indent=1)

d = ix['documents']; pr = json.load(open(os.path.join(LOGS, 'proof_results.json')))
def item(k, span_ids, shows, used):
    x = d[k]; ins = [ix['spans'][s]['in_frame'] for s in span_ids]; outs = [ix['spans'][s]['out_frame'] for s in span_ids]
    return dict(id=x['clip_id'], title=x['title'], year=x['year'], author=x['author'], license=x['license'], source_url=x['source_url'],
                start=x['clip_start_s'], end=x['clip_end_s'], used_seconds_in_clip=[round(min(ins) / SRC_FPS, 3), round(max(outs) / SRC_FPS, 3)],
                local_path=x['path'], sha256=x['sha256'], spans=span_ids, what_it_shows=shows, used_as=used, audio='its own track is used (see logs/sound.json)')
ledger = dict(
 cell='look-in', card='03 The Nested World', evidence_note='nobody viewed this in real time with sound; picture claims are from frames, sound claims from measurements',
 foraged=[
  item('ce9c888a', ['S_port', 'S_ring_R1', 'S_ring_R2', 'S_ring_R3'], 'a round port with concentric bevelled rings; a truck wheel rolls past behind it', 'shot A full frame (square crop); shot B: three ring cut-outs on glass planes; truck stem of the sound'),
  item('983d6d92', ['S_rim', 'S_face'], "a girl's face, grimacing, reflected in a round hand mirror held up by someone seen from behind", 'shot B: the mirror rim (cut-out) and the moving face in its glass; room-tone stem (low-level stretches only)'),
  item('7102b861', ['S_box'], 'a wooden box camera with a dark lens; a hand brings a white cap from the right and puts it on; the lens is a white disc', 'shot C: picture in the disc behind the mirror glass; camera-room stem in sync'),
 ],
 handmade=[
  dict(what='paper ground, analytic disc and annulus mattes (1 px edge)', how='numpy distance fields in build/render.py'),
  dict(what='virtual multiplane camera', how='pinhole projection s = f/(z - cz), planes and path in build/config.py; principal point = centre of the card middle'),
  dict(what='ring annuli completed by collage', how='the source frame crops the rings top and bottom; one measured sector of each ring is mirror-repeated round the measured centre (8, 12 and 20 folds). Pixels are all foraged; the arrangement is handmade. Declared.'),
  dict(what='rest figure, 10 frames after the cut', how='four flat discs from ref/geometry.json in plate colours'),
  dict(what='mix', how='three foraged stems, gains driven by the plane log (build/sound.py); no synthesis'),
 ],
 derivation=[
  dict(step=1, op='address', detail='archive mp4 identified by sha256 in build/span_index.json; frames decoded with cv2 at build time', loss='H.264 source at 320x240 or 640x480'),
  dict(step=2, op='span', detail='in/out frame, crop and permission per span; edges bind spans to host apertures', loss='none'),
  dict(step=3, op='measure', detail='port centre and ring radii (radial profile), mirror translation per frame (ECC on rim annulus, logs/mirror_track.json), cap centroid and radii (logs/measure.json)', loss='tracking residual about 1 source px'),
  dict(step=4, op='matte', detail='analytic discs and annuli; no GrabCut was needed for round apertures; no SAM model is installed', loss='the mirror is slightly elliptical, cut as a circle'),
  dict(step=5, op='plane + projection', detail='each cut-out scaled by f/(z - cz), drawn far to near', loss='cubic upscaling up to about 3.6x: archive softness shows'),
  dict(step=6, op='cut', detail='hard cuts at film frames 18, 138, 230', loss='none'),
  dict(step=7, op='encode', detail='libx264 crf 14 yuv420p, aac 160k', loss='4:2:0 ringing at disc edges (see proof.md, reserved zone)'),
 ],
 layers=man, shot_record='shot_record.json', span_index='build/span_index.json', proof_results='logs/proof_results.json')
json.dump(ledger, open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
print('layers', list(man))
