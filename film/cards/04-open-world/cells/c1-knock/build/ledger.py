"""ledger.py -- writes ../ledger.json (S183/B54 backbone for this cell): every foraged and handmade item and every derivation step, with file hashes."""
import json, os, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'../..'))
def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest() if os.path.exists(p) else None
B=json.load(open(f'{HERE}/blows.json')); U=B['unique_src_frames']
RIGHTS="Rights as listed by movingimagearchive.com (largely public domain); not independently verified (the archive site did not answer from the build session on 2026-12-04)"
L={'cell':'c1-knock','card':'04 The Open World','written':'2026-12-04',
 'foraged':[
  {'id':'9199c819-2497-569f-80c0-9e096b58e8af','title':'Door to Heaven, The','year':1941,'author':'via movingimagearchive.com','license':RIGHTS,
   'source_url':'https://www.movingimagearchive.com/sources/door-to-heaven-the?clip=9199c819-2497-569f-80c0-9e096b58e8af',
   'start':round(359.292+U[0]/29.97,3),'end':round(359.292+(U[243]+1)/29.97,3),'note_r1':'picture used for cell frames 0-243 only; blow timing read up to u 251','clip_in_film_s':[359.292,380.647],
   'local_path':'/home/user/hartswf0/cineosis-lab/lab/clips/9199c819-2497-569f-80c0-9e096b58e8af.mp4','sha256':sha('/home/user/hartswf0/cineosis-lab/lab/clips/9199c819-2497-569f-80c0-9e096b58e8af.mp4'),
   'what_it_shows':'a man in hat and dark coat, back to camera, slaps a white door with his palm, drops his arm and listens, pounds with his fist, slaps again, drops his head, pounds again; silent; 640x480; 24 fps film in a 29.97 fps file',
   'used_as':'the man outside: picture only, cut out frame by frame; the door, the painted wall, the sign over the door and his cast shadow are discarded'},
  {'id':'07a81b62-169a-5b38-9d37-28979c87bbc3','title':'Space Ship Takeoff, a Technical Fantasy','year':1937,'author':'via movingimagearchive.com','license':RIGHTS,
   'source_url':'https://www.movingimagearchive.com/sources/space-ship-takeoff-a-technical-fantasy?clip=07a81b62-169a-5b38-9d37-28979c87bbc3',
   'start':745.111+3.0,'end':745.111+14.0,'local_path':'/home/user/hartswf0/cineosis-lab/lab/clips/07a81b62-169a-5b38-9d37-28979c87bbc3.mp4','sha256':sha('/home/user/hartswf0/cineosis-lab/lab/clips/07a81b62-169a-5b38-9d37-28979c87bbc3.mp4'),
   'what_it_shows':'(sound only used) the sound of a hall with an audience','used_as':'sound bed, clip seconds 3-14, low-passed at 380 Hz (4th order) as heard through the wall; picture not used in this cell'}],
 'handmade':[
  {'what':'green paper wall, paper ground, cut edge and contact shadow','how':'build/wall.py: seeded noise fibre (seed 4) on the plate colours (26,66,56) and (251,243,234); no photograph'},
  {'what':'the wall flex','how':'build/wall.py flex(): cv2.remap of the wall layer; top edge at the contact column moves by the spring deflection; dent shading; driven by build/machine.py'},
  {'what':'plan ring (closed)','how':'build/render.py ring_layer(): two ellipses from ref/geometry.json at 3.4x, 3x supersampled; closed because nothing has been cut yet; right flank displaced by 0.9 x the same deflection'},
  {'what':'knock sounds','how':'build/render.py sound(): three damped sines plus a short filtered-noise burst per measured contact, amplitude from measured hand speed; seeded noise (7); no samples, no speech'},
  {'what':'paper flutter sound','how':'band-limited seeded noise shaped by the frame-to-frame change of the deflection'},
  {'what':'state machine, permission tables, event trace','how':'build/machine.py, build/permissions.json, build/permissions_counterfactual.json, build/trace.json'}],
 'derivation':[
  {'step':1,'op':'decode','in':'clip 9199c819 mp4','out':'sources/c1-knock/src/f0000-f0640.png','tool':'ffmpeg','keeps':'every frame','discards':'nothing'},
  {'step':2,'op':'clean plate','in':'src f0000-f0013 (before he enters)','out':'sources/c1-knock/plate.npy','tool':'numpy median','keeps':'door and wall without the man'},
  {'step':3,'op':'matte, frame by frame','in':'src f0054-f0385 + plate','out':'sources/c1-knock/matte/a%04d.png','tool':'build/matte.py: plate difference seeds, cv2.grabCut (2 iterations, mask init), hole fill, 1 px erode, feather; r1: head and neck filled column by column between hat and collar, coat against the dark wall taken from the median-filtered plate difference, anything past the door groove kept only beside the dark sleeve; temporal vote of 3 frames on the coat-against-dark-wall side only',
   'keeps':'man: hat, coat, hand, neck','discards':'door, wall, stars, sign, cast shadow (refused by strength, place and missing edges)','note':'B30 SAM 2 not installed; GrabCut and cv2 only'},
  {'step':4,'op':'drop repeated frames','in':'src f0055-f0385','out':'build/blows.json unique_src_frames (265 frames)','tool':'build/measure.py unique_frames()','keeps':'the 24 fps film frames','discards':'every fifth, repeated, frame of the 29.97 fps file; no retiming'},
  {'step':5,'op':'measure blows','in':'unique frames + mattes','out':'build/blows.json','tool':'build/measure.py: Farneback optical flow on matted arm/hand ROI; speed peak then contact; r1: four contacts at u 100, 105, 110, 115 marked by eye from a full-rate strip (flagged hand_marked, nominal speed 6.0); blows after u 251 are not used (source dissolves)','adds':'contact frame, hand speed, hand position per blow'},
  {'step':6,'op':'state machine run','in':'blows + permissions.json','out':'build/trace.json','tool':'build/machine.py','adds':'state per frame, deflection per frame, refusals with rule ids'},
  {'step':7,'op':'render live and control','in':'unique frames, mattes, trace','out':'sources/c1-knock/frames-live, frames-control','tool':'build/render.py: man scaled 2x (wide) or 5x (close) with cv2 cubic, no grading; composited over wall.py layers'},
  {'step':8,'op':'sound','in':'clip 07a81b62 audio + blows','out':'sources/c1-knock/aud/c1.wav','tool':'build/render.py sound()'},
  {'step':8.5,'op':'level','in':'c1.wav','out':'c1.wav','tool':'peak scaled to -3.1 dBFS; encoded max_volume -2.8 dB (ffmpeg volumedetect)'},
  {'step':9,'op':'encode','in':'frames + wav','out':'clip.mp4, control.mp4','tool':'ffmpeg libx264 crf 21 + aac 128k'},
  {'step':10,'op':'prove','in':'frames-live, frames-control, trace','out':'build/proof_results.json','tool':'build/prove.py'}],
 'outputs':{p:sha(f'{CELL}/{p}') for p in ['clip.mp4','clip-r0.mp4','control.mp4','sheet.jpg','build/blows.json','build/trace.json','build/timeline.json','build/wall.py','build/machine.py','build/permissions.json','build/permissions_counterfactual.json','build/proof_results.json','layers/knocker_alpha.mp4','layers/knocker_rgb.mp4']},
 'shared_handoffs_written':['build/timeline.json (card level, copy of cells/c1-knock/build/timeline.json)','build/wall.py (card level, copy)']}
json.dump(L,open(f'{CELL}/ledger.json','w'),indent=1); print('ledger ok')
