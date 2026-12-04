"""Write ledger.json, stations.json and the reusable layers (S183 Derivation Ledger, B54 Provenance Graph, S215 Chain of Reference for this cell)."""
import os, sys, json, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path as P, cut, render
stage = P.stage; CELL = P.CELL; LAB = '/home/user/hartswf0/cineosis-lab/lab/clips/'
NOTV = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
sh = {s['id']: s for s in P.SHOTS}
sb = json.load(open(os.path.join(CELL, 'sound_build.json')))
foraged = [
 dict(id='3f308fbb-c04f-53e9-974c-c55ad23a1adc', title='A Place to Live', year=1948, author='via movingimagearchive.com', license=NOTV,
      source_url='https://www.movingimagearchive.com/sources/place-to-live-a-7f791137?clip=3f308fbb-c04f-53e9-974c-c55ad23a1adc', start=258.325, end=265.265,
      clip_span_used_s=[round(render.EYES_SRC0 / 29.97, 2), round(render.eyes_src(47) / 29.97, 2)], local_path=LAB + '3f308fbb-c04f-53e9-974c-c55ad23a1adc.mp4',
      what_it_shows='a boy\'s face, full frame: lids lowered, then the eyes lift', used_as='shot A_eyes: a rectangular print on bare paper, picture only (the clip\'s audio is music and is not used)',
      derivation=['ffmpeg decode of every frame to PNG (320 x 240, 29.97 fps)', 'film frame i shows source frame round(50 + i * 29.97 / 24): 48 distinct source frames, none repeated, none blended',
                  'Lanczos scale 2.7 to 864 x 648, pasted centred on paper (250, 242, 231); not cut out, not tinted, not filtered']),
 dict(id='6389c954-c738-5c4a-b0a6-32f01aec4232', title='Duck and Cover', year=1951, author='via movingimagearchive.com',
      license='Public domain (US Federal Civil Defense Administration film), as listed by movingimagearchive.com; not independently verified',
      source_url='https://www.movingimagearchive.com/sources/duck-and-cover?clip=6389c954-c738-5c4a-b0a6-32f01aec4232', start=270.583, end=297.292,
      clip_span_used_s=[[round(113 / 24, 2), round(138 / 24, 2)], [round(200 / 24, 2), round(236 / 24, 2)]], local_path=LAB + '6389c954-c738-5c4a-b0a6-32f01aec4232.mp4',
      what_it_shows='a girl in a headscarf looks up and her gaze travels away to the left (source frames 113 to 137); a man beside her looks up, then throws his arm up and points up and to the right (200 to 235)',
      used_as='shots G_girl and M_man: cut-outs on bare paper, as filmed, one source frame per film frame (the clip is 24 fps); the clip has no usable audio and none is used',
      derivation=['ffmpeg decode to PNG (1440 x 1080)', 'girl: crop x 40, y 0, 1080 square; cv2.grabCut at half size seeded from a hand-set polygon on frame 113, then from the previous frame\'s matte, with hand-set sure-background boxes; matte upsized, feathered 2 px',
                  'man with the girl beside him: crop x 400, y 190, 560 square; a hand-set skyline of 28 points at seven key frames (190 to 235), interpolated per frame; cv2.grabCut decides a band about it; feathered 1.2 px',
                  'no SAM model is installed (B30 not run); B31 is a feathered GrabCut matte, not a matting solve',
                  'RGB of every opaque pixel is the source pixel; Lanczos scale to 960 (girl 0.89, man 1.71), alpha-composited on paper; no tint, grain or filter']),
 dict(id='233bd201-4769-5637-9c20-462a82689d3c', title='Under Western Stars', year=None, author='via movingimagearchive.com', license=NOTV,
      source_url='https://www.movingimagearchive.com/sources/under-western-stars?clip=233bd201-4769-5637-9c20-462a82689d3c', start=1972.38, end=2025.38,
      clip_span_used_s=sb['room_source_window_s'], local_path=LAB + '233bd201-4769-5637-9c20-462a82689d3c.mp4', what_it_shows='sound only: the director\'s reserve room ambience',
      used_as='room sound under the whole cell; a different window from the one cell reach used (1.5 to 15.5 s)',
      derivation=['ffmpeg decode to mono 48 kHz', 'the 13 s window from 16.5 s on with the least energy above 500 Hz', 'cut above 350 Hz (FFT, raised cosine 300 to 400 Hz), set to -30 dBFS rms'])]
handmade = [
 dict(what='paper, green wall, round opening', how='stage.wall (frozen stage.py), shutter 1.0, at two stations with D = 1000'),
 dict(what='the ochre dot', how='stage.wall draws one flat disc on the plane d = -120 at the state given by build/path.py (two oscillators 0.4 and 0.6 Hz, phases 0 and pi, envelope exp(-(t/6)^3), on a hand-set cubic carrier); pixels of Lanczos ringing just outside the disc are reset to paper in build/render.py'),
 dict(what='two sine tones, 220 and 330 Hz', how='build/sound.py: the same two oscillators run 550 times faster, with loudness driven by the oscillators at picture rate'),
 dict(what='address book of the opening and three traversals', how='build/babel.py (not on screen)'),
 dict(what='identity record and generic text world', how='build/verify.py and build/world.py (not on screen)')]
shots = [dict(id=s['id'], cell_frames=[s['f0'], s['f1'] - 1], film_s=[round(27 + s['f0'] / 24, 3), round(27 + s['f1'] / 24, 3)], kind=s['kind'],
              camera=s.get('cam'), source_frames=([render.eyes_src(0), render.eyes_src(47)] if s['id'] == 'A_eyes' else [s['src0'], s['src0'] + s['f1'] - s['f0'] - 1] if 'src0' in s else None)) for s in P.SHOTS]
chain = [dict(on_screen='boy\'s eyes (A_eyes)', from_='foraged 3f308fbb', via='render.frame branch A_eyes'),
         dict(on_screen='girl (G_girl)', from_='foraged 6389c954 frames 113-137', via='cut.py girl -> layers/girl_mattes.npz -> render.frame'),
         dict(on_screen='man and girl (M_man)', from_='foraged 6389c954 frames 200-235', via='cut.py man -> layers/man_mattes.npz -> render.frame'),
         dict(on_screen='wall, opening, dot (O1, O2)', from_='handmade', via='path.state -> stage.wall'),
         dict(heard='room', from_='foraged 233bd201', via='sound.py'), dict(heard='tones', from_='handmade', via='path.py constants -> sound.py')]
json.dump(dict(cell='drift', film_s=[27.0, 40.0], scions=['B6 Whitney Harmonic Motion', 'S119 Combinatorial Library Navigator', 'S252 Unresolved Interactive Fiction Site'],
               backbone='B29 GrabCut run; B30 SAM 2 NOT run (no model installed); B31 feathered matte only; B54/S183/S215 are this file',
               foraged=foraged, handmade=handmade, shots=shots, chain_of_reference=chain,
               build_order=['build/cut.py', 'build/render.py', 'build/sound.py', 'build/babel.py', 'build/world.py', 'build/verify.py', 'build/ledger.py'],
               not_generated='no generated imagery, no text-to-speech, no tint, grain, blur (other than the matte feather) or look filter'), open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
json.dump(dict(O1_opening=sh['O1_opening']['cam'], O2_opening=sh['O2_opening']['cam'], note='both at D = 1000 (D_MIN); fixed, no glide: the dot is the only thing that moves in these shots. The cut-ins have no station: bare paper, no wall.'),
          open(os.path.join(CELL, 'stations.json'), 'w'), indent=1)
L = os.path.join(CELL, 'layers')
for name, ks in (('girl', (113, 125, 137)), ('man', (200, 222, 233))):
    for k in ks: Image.fromarray(cut.rgba(name, k), 'RGBA').resize((480, 480), Image.LANCZOS).save(os.path.join(L, f'{name}_{k:04d}_rgba_480.png'))
d = Image.new('RGBA', (96, 96), (0, 0, 0, 0)); from PIL import ImageDraw
big = Image.new('RGBA', (384, 384), (0, 0, 0, 0)); ImageDraw.Draw(big).ellipse([8, 8, 376, 376], fill=stage.OCHRE + (255,)); big.resize((96, 96), Image.LANCZOS).save(os.path.join(L, 'dot.png'))
json.dump(dict(frames=[dict(f=f, **{k: P.state(f)[k] for k in ('t', 'apparent', 'world', 'r_world')}) for f in range(P.ONSET, P.NF)]), open(os.path.join(L, 'dot_track.json'), 'w'))
print('ledger written')
