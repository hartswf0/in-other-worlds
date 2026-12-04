#!/usr/bin/env python3
"""ledger.py - writes ledger.json (B54 / S183 backbone rows for this cell): foraged items, handmade items, derivation steps, hashes."""
import json, os, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); L='/home/user/hartswf0/cineosis-lab/lab/clips/'
def h(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16] if os.path.exists(p) else None
LIC='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
def F(i,title,year,slug,cid,span,start,end,shows,used):
    return {'id':i,'kind':'FORAGED','title':f'{title} ({year})','year':year,'author':'via movingimagearchive.com','license':LIC,
            'source_url':f'https://www.movingimagearchive.com/sources/{slug}?clip={cid}','clip_interval_in_source_film_s':span,'start':start,'end':end,
            'start_end_note':'seconds inside the cached clip','local_path':L+cid+'.mp4','sha256_16':h(L+cid+'.mp4'),'what_it_shows':shows,'used_as':used}
foraged=[
 F('F1','THE PHOTOGRAPHER',1948,'the-photographer','b51dad21-c55a-5eed-9e41-ddd50c11eba3',[614.247,638.905],5.08,7.17,
   'a man in dark clothes on a dune ridge sets down a view camera on a tripod and bends to it; dark against sky',
   'the man. Frames 0-47: 24 grabCut cut-outs (source frames m073 down to m050, i.e. the bend played backwards: declared). From frame 48: hinged pieces cut from m050 (body, head, camera, two front tripod legs) and from m073 (arm); the third tripod leg seen between his legs is cut away and not used. Picture only; printed in its own greys.'),
 F('F2','Health: Your Posture',1953,'health-your-posture','0f8a091e-f966-5adb-831a-d3ad8f0eea94',[347.28,401.334],20.42,23.42,
   'a boy in white pushes a reel lawn mower across a dark lawn; static camera',
   'the boy (cut-outs b067-b070, each split at the neck into head and body, mirrored: declared) and the mower (cut-out b058, hinged at his hands, turned 42 degrees). Narration track not used.'),
 F('F3','Broadway Limited',1941,'broadway-limited-954f92ec','51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e',[561.343,567.932],0.15,6.44,
   'film music, low register','sound: bed of the ochre world (loop continued in phase from cell 2), and one factor of the third sound'),
 F('F4','Mirror of America',1963,'mirror-of-america-5376a739','497f7a8c-b3f6-50c3-bae0-ee81a2cf6824',[1532.73,1539.11],0.15,6.24,
   'film music','sound: bed of the green world (loop continued in phase from cell 2), and the other factor of the third sound'),
 F('F5','Men, Steel and Earthquakes',1960,'men-steel-and-earthquakes-2e6103c5','3e715a85-7f0d-5329-8ec7-7779de3b270a',[1067.13,1079.51],0.0,12.38,
   'work noise on a building site: blows','sound: the two strongest blows (0.3 s each), the same two cell 2 uses; the first is every sound the man makes (easing off, setting the camera down, footfall, rap), the second every sound the boy makes (strain, footfall, bump)'),
 {'id':'F6','kind':'FORAGED','title':'In Other Worlds sign plate V057, card 02','author':'project plate','license':'project material','source_url':'field-atlas/media/V057.webp','local_path':'../../ref/card.png',
  'what_it_shows':'the card','used_as':'colours (paper, ochre, green) and disc geometry via ref/geometry.json; no type is used in this cell'},
 {'id':'F7','kind':'FORAGED','title':'sign plate V059, counterpart card 02','author':'project plate','license':'project material','source_url':'field-atlas/media/V059.webp','local_path':'../../ref/card-b.png',
  'what_it_shows':'the counterpart card with a black overlap','used_as':'the BLACK fill (32,29,23) of frames 0-59 only'}]
handmade=[
 {'id':'H1','kind':'HANDMADE','what':'two flat discs, paper field, overlap fill in three states','how':'build/scene.py compose(): antialiased coverage partition, plate colours'},
 {'id':'H2','kind':'HANDMADE','what':'hinged cut-out rig: polygon cuts, pivots, stepped pose keys, contact positions found from the cut-outs','how':'build/scene.py PIECES, K, ACTS, resolve(); layers/pieces.json'},
 {'id':'H3','kind':'HANDMADE','what':'the third sound','how':'build/sound.py: sample-wise product of the two foraged beds (and of the two foraged blows), divided by fixed constants, times the lens area measured from each rendered frame'},
 {'id':'H4','kind':'HANDMADE','what':'control renders','how':'picture_nolens.mp4 (overlap never opened), third_control_*.wav (either bed muted; lens shut): kept under sources/ as negative cases'}]
steps=[
 'archive clip -> 12 fps source frames (cell 2 build/extract.sh) -> grabCut mattes with key-ramp boundary alpha (cell 2 build/cut.py, layers ../who-is-in-front/layers, read in place, not copied)',
 'mattes -> pieces: hand-placed polygons and a neck row (build/scene.py cut -> layers/*.png, pieces.json with source frame, crop origin, polygons, pivots)',
 'acts and pose keys -> trace.json (build/scene.py trace)',
 'trace -> frames: pieces placed by affine chains (translate x base x rotate about pivot), Lanczos for grey and bilinear for alpha at the stage scale, clipped to own disc minus the lens and its 4-neighbours; lens area measured from each finished frame and written back into trace.json (build/scene.py render)',
 'trace + beds + blows -> stems, mix and controls (build/sound.py) -> clip.mp4 (H.264 crf 12, AAC 160k)',
 'frames, stems, trace -> proof.json, sheet.jpg (build/verify.py)']
out={'cell':'the-third-opens','film_time':'0:25-0:38','evidence_note':'paths and hashes measured; rights as listed, not cleared','foraged':foraged,'handmade':handmade,'derivation_steps':steps,
 'declared_alterations':['the man\'s bend is played backwards to make him straighten','the boy and mower are mirrored','the mower is one frame\'s cut-out turned about his hands','the camera is cut from his shoulder and lowered 30 source px onto the tripod head in two poses (frames 50, 52); at frame 48 the pieces occupy the exact position of the last matte, with no scale change',
   'r1: the 4.5% enlargement of the hinged man used in r0 is removed; without the camera he measures under the 320 px bar (see proof.json figure_height_px)','the tripod is swung level about its head and used as a pole: a use the source does not show','the arm piece is a straight cut with no elbow joint; it hangs behind the torso until used','colour is not involved: both sources are black and white'],
 'rejected':['inhabitants\' own sound tracks as beds (measured: one near the noise floor, one narration)','mower tipped up to 60 degrees after the pull back (its body left the disc: seen on test frames)','boy poses b066 and b071-b076 (not cut and not in layers/ in r1; b071-b072 tore at the shoulder on test frames). Used: b067-b070 only',
   'r0 clip (kept as clip-r0.mp4): the trials did not read at 240 px; a loose third tripod leg floated beside his hip; scale pop at frame 48',
   'a varying lens gain (partial re-closing): not built, because the plan fixes the overlap as paper from frame 96 to the end',
   'man stepping back 52 px (his back was cut by his own disc: seen on test frames)'],
 'outputs':{n:h(os.path.join(CELL,n)) for n in ('clip.mp4','clip-r0.mp4','trace.json','proof.json','sheet.jpg','layers/pieces.json')}}
json.dump(out,open(os.path.join(CELL,'ledger.json'),'w'),indent=1); print('ledger',len(foraged),len(handmade))
