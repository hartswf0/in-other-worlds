"""Writes chain.json (S215) and ledger.json (B53 / B54-style) for cell A."""
import sys, os, json, hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import build as B
st=B.st; CELL=B.CELL
def fullsha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
RIGHTS='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
shoes=dict(id='f97abd9f-8945-512b-adb5-dbf462ac3a40',title='Speech: Platform Posture and Appearance',year=1949,author='via movingimagearchive.com',license=RIGHTS,
  source_url='https://www.movingimagearchive.com/sources/speech-platform-posture-and-appearance-0c43e4ba?clip=f97abd9f-8945-512b-adb5-dbf462ac3a40',
  start=437.638,end=447.681,local_path=B.SHOES,sha256=fullsha(B.SHOES),what_it_shows="close-up of a man's two black shoes and trouser legs on a pale floor; weight shifts, heels and one foot lift",
  used_as='picture: frames 1..192 (clip 0.00-6.41 s; film 437.64-444.04 s) cut out as shoes (right-shoe cut-outs on both legs; the trailing leg runs 45 source frames ahead), output frames 72..263; frame 131 also gives the trouser print. sound: clip 0-6.41 s resampled by 24/29.97 under output 3-11 s, so it stays with the lead-leg frames')
log=dict(id='0f8a091e-f966-5adb-831a-d3ad8f0eea94',title='Health: Your Posture',year=1953,author='via movingimagearchive.com',license=RIGHTS,
  source_url='https://www.movingimagearchive.com/sources/health-your-posture?clip=0f8a091e-f966-5adb-831a-d3ad8f0eea94',
  start=round(347.28+B.LOG0/B.SRC_FPS,3),end=round(347.28+(B.log_index(71)+1)/B.SRC_FPS,3),clip_start=round(B.LOG0/B.SRC_FPS,3),clip_end=round((B.log_index(71)+1)/B.SRC_FPS,3),
  whole_clip_span_in_film=[347.28,401.334],local_path=B.LOG,sha256=fullsha(B.LOG),what_it_shows='three children walking along a fallen log with their arms out for balance, brush behind',
  used_as='unmodified print on the green disc, output frames 0..71, with its own sound; nearest-frame 29.97->24 selection, no scale, no crop, no grade',
  context='Educational film on posture; the archive record gives no place, date of shooting or names for the children, and none is supplied here.')
def sh16(p): return fullsha(p)[:16]
chain=dict(scion='S215 Chain of Reference',object='the feet (shoe cut-outs and one trouser print)',cloth=dict(frame=B.CL_FRAME,frame_sha=sh16(B.S+'shoes/%04d.png'%B.CL_FRAME),mask_sha=sh16(CELL+'layers/cloth_mask.png'),cut_sha=sh16(CELL+'layers/cloth_print.png'),link='frame 131 -> hand-set polygon mask with an arc cut for its top edge (NOT grabCut, no matte: a scissor cut) -> print = frame x mask -> placed by a rigid affine hung from the shoe ankle point',preserves='source pixels inside the polygon',adds='the polygon (a human decision about where trouser ends), the arc, the lean angle',discards='the trouser of all other frames: the cloth does not move as cloth; some floor shadow at the hem is inside the polygon'),source=dict(id=shoes['id'],path=B.SHOES,sha256=shoes['sha256']),
 links=[
  dict(step=1,name='clip',artifact='the cached mp4',hash='sha256 of file',preserves='the archive encoding as cached (320x240, 29.97 fps, 301 frames, sound)',adds='nothing',discards='everything in the 1949 film outside 437.638-447.681 s; the cache has already scaled and re-encoded the print (loss made upstream, size unknown)'),
  dict(step=2,name='frame',artifact='sources/bank/shoes/NNNN.png (ffmpeg decode, passthrough)',hash='frame_sha',preserves='every decoded pixel of one frame',adds='nothing',discards='time (one instant), sound'),
  dict(step=3,name='grabCut mask',artifact='layers/mask/NNNN[LR].png',hash='mask_sha',preserves='which pixels are shoe body',adds='a decision: seeds from grey<50, cv2.grabCut 3 iterations, hole fill, a split column between the two shoes, a trim 46 px (R) / 74 px (L) above the sole',discards='the floor, the cast shadows, the trousers and cuffs, the man above the ankle; grey values'),
  dict(step=4,name='matte',artifact='layers/matte/NNNN[LR].png',hash='matte_sha',preserves='the mask everywhere except its 1 px boundary band',adds='fractional alpha in that band from alpha=(B-I)/(B-F) with local floor and shoe means',discards='nothing further'),
  dict(step=5,name='cut-out',artifact='feet/[LR]/NNNN.png (RGBA crop)',hash='cut_sha',preserves='source pixels unaltered under the matte (verifier re-derives it exactly)',adds='nothing',discards='everything outside the matte bounding box; the position in the frame (kept in feet.json crop)'),
  dict(step=6,name='contact points',artifact='feet/feet.json (low, sole_a, sole_b, ankle, body_bbox)',hash='inside feet.json',preserves='where the shoe meets the floor in source px',adds='the idea that the lowest point is a contact (it is not when the foot is in the air) and a floor height fitted from planted frames',discards='the shoe as picture'),
  dict(step=7,name='placed puppet',artifact='placed.json (one affine per output frame per shoe)',hash='placed_sha',preserves='the cut-out pixels up to one Lanczos resample; the source frame order (1 source frame per output frame, 24/29.97 speed)',adds='a new place (the green disc), a path (walk, reach), a pitch angle that follows sole height, a scale (107 src px = 18 world px), and the bank edge the source never had',discards='the oblique floor; the left shoe as photographed (both legs use right-shoe cut-outs, the trailing leg 45 source frames ahead and 13.5 world px behind); true speed; 12 requested R frames were replaced by a neighbouring accepted frame'),
  dict(step=8,name='margin and settle',artifact='placed.json (squash, lean_deg, M_cloth) and build.py put_leg()',hash='placed_sha',preserves='the placed cut-out',adds='a paper-coloured margin 0.42 world px wide round each leg (dilated alpha, handmade); an 11 percent settle about the sole for 8 frames after a computed contact',discards='nothing'),
 ],
 consequential_category='Step 6 turns a silhouette into "contact", and step 7 adds "edge". Neither is in the footage.',
 per_frame='feet/feet.json holds frame_sha, mask_sha, matte_sha, cut_sha for each of 384 cut-outs; placed.json holds cut_sha and placed_sha for each of 384 placements',verifier='build/verify_chain.py')
json.dump(chain,open(CELL+'chain.json','w'),indent=1)
ledger=dict(cell='bank',card='06 The Bridge',interval_s=[0,11],scions=['B53','S073','S215'],segmentation='cv2.grabCut seeded by threshold, closed-form 1 px edge matte. SAM 2 (B30) is not installed and was not used.',
 foraged=[log,shoes],
 handmade=[dict(what='paper, green disc with its flat',how='stage.base(lines=False) from ref/geometry.json'),
  dict(what='walk, reach and pitch of the shoe puppets',how='build/build.py choreo() and reach(); 192 frames animated one by one; revision r1 (clip-r0.mp4 is the failed first version)'),
  dict(what='contact layer and bank edge collider',how='build/build.py support(), sole_contact(); ADDED asset, not recovered from footage'),
  dict(what='paper margin round each leg print',how='build/build.py put_leg(): union alpha of shoe and trouser print dilated by 0.42 world px, filled with the plate paper colour; lifts the black shoe off the green'),
  dict(what='settle on contact (the contact cue)',how='build/build.py squash(): computed from the contact flag; absent when the reach finds nothing'),
  dict(what='trouser print cut',how='hand-set polygon with an arc top on source frame 131 (same frame and side edges as cell D cloth); layers/cloth_print.png'),
  dict(what='12 footfall sounds',how='build/build.py audio(): 90 ms noise burst + 90 Hz decaying sine, numpy')],
 derivation=[dict(n=1,op='ffmpeg decode',inp='clips',out='sources/bank/{log,shoes}/*.png'),dict(n=2,op='build/cut_feet.py',inp='shoes/*.png',out='mask, matte, cut, chain_raw.json'),
  dict(n=3,op='build/build.py',inp='cut-outs, log frames, stage.py',out='feet/, placed.json, reach_traces.json, frames-proof/, clip.mp4 = scene.mp4 (libx264 crf 15, aac 128k)'),
  dict(n=4,op='build/make_ledger.py, build/proof.py, build/verify_chain.py',inp='all of the above',out='ledger.json, chain.json, proof.json, chain_verify.json, sheet.jpg')],
 shots=[dict(frames=[0,71],shot='MID zoom 3.29 on the green disc',elements=['log print (FORAGED, unmodified)','disc (HANDMADE)']),
  dict(frames=[72,125],shot='zoom 4.0',elements=['shoe cut-outs and trouser print (FORAGED)','paper margin (HANDMADE)','disc']),dict(frames=[126,B.WIDE0-1],shot='CLOSE zoom 6.0 at the cut edge',elements=['leg prints','disc','bare paper']),
  dict(frames=[B.WIDE0,263],shot='WIDE (stage.WIDE), no span',elements=['shoe cut-outs','both discs','bare paper'])],
 evidence='measured: see proof.json')
json.dump(ledger,open(CELL+'ledger.json','w'),indent=1)
