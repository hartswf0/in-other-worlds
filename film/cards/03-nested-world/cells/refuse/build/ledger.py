"""Write ledger.json from layers/objects.json, graph.json, sound.json, edit/edl.json."""
import os, json
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
R="Rights as listed by movingimagearchive.com (largely public domain); not independently verified"
C={c['id'][:8]:c for c in json.load(open(os.path.join(CARD,'sources','clips.json')))}
O=json.load(open(os.path.join(CELL,'layers','objects.json'))); S=json.load(open(os.path.join(CELL,'sound.json'))); E=json.load(open(os.path.join(CELL,'edit','edl.json')))
def item(k,shows,used,extra=None):
    c=C[k]; d={'id':c['id'],'title':c['title'],'year':c.get('year'),'author':'via movingimagearchive.com','license':R,'source_url':c['page'],'start':c['start'],'end':c['end'],
               'local_path':c['media']['clip'],'what_it_shows':shows,'used_as':used}; d.update(extra or {}); return d
shows={'cup':'a woman sets a teacup on a potter\'s wheel dish','mirror':'a girl\'s frowning face in a round hand mirror','record':'a record turning on a player, seen obliquely from close, spindle and highlight (frame 560)','ring':'a round port of concentric rings with a truck behind it'}
used={'cup':'trial 3 host (still cut-out; mouth radius 50 px)','mirror':'trial 1 guest (fits the ring) and trial 3 guest (refused by the cup)','record':'trial 2 guest (refused by the ring: radius 250.3 against opening 223.7)','ring':'trials 1 and 2 host (opening left as paper)'}
foraged=[item(o['clip'][:8],shows[n],used[n],{'frame_index':o['frame_index'],'crop':o['crop'],'cutout':o['cutout'],'matte':o['matte'],'r_stage_px':o['r_stage'],'hollow_r_stage_px':o['hollow_r_stage']}) for n,o in O.items()]
foraged.append(item('e617813e','a hand pinches a cylinder (frame 598)','the hinged hand in every shot; cut-outs and joint graph made by cell put (cells/put/layers/hand_*.png, hand_rig.json), reused unmodified, not copied'))
foraged.append(item('764af7c9','(sound only) optical track with a sharp knock at 1.07 s','sound: knock at each strike (full speed), dull contact and ground thud (same knock at 0.5 and 0.4 speed), room tone = its quietest 2 s window tiled',{'audio_detail':S['bed'],'note':'chosen from cell put\'s audio scan (sources/put/audio_scan.json) by measurement; nobody here can listen, so what the tone window contains is unknown beyond its RMS'}))
handmade=[
 {'what':'black disc and ochre disc with their paper hollows','how':'flat anti-aliased circles drawn by build/draw.py; colours and radii read from cells/put/world.json (sampled from ref/card.png by the director)'},
 {'what':'the instrument nest(host, guest)','how':'build/nest.py: packages cell put\'s law.py, runtime.py, rig.py and hand layers; adds rim_step (the law\'s second sentence: a refused body bears on the rim), the hand-as-spring with a grip limit, a command queue, and snapshot/restore of the event-world'},
 {'what':'hand performance','how':'parametric poses on twos inside nest.py (hover, reach, grab, carry on a Bezier arc, hesitate, try to let go; when refused: press, lift and ram twice, the last time off-centre (table PRESS)); wrist flexion under load solved, not keyed'},
 {'what':'all disc and object motion','how':'computed at 24 ticks/s x 16 substeps by law.step_node (inside a hollow) or nest.rim_step (on a rim / the ground); frames on ones'},
 {'what':'roll/press rumble','how':'HANDMADE synthesis: seeded gaussian noise, 400-tap moving average, gain = body speed from the trace (build/finish.py)'},
 {'what':'camera stations and hard cuts','how':'edit/edl.json: scale about a declared stage point, rendered at full resolution; no dissolves'}]
steps=['archive clip (sha256 in graph.json) -> ffmpeg decode -> frame png (sources/refuse/fr_<clip>/)','frame -> declared seed mask -> cv2.grabCut (5 iters, RNG seed 7) -> open -> largest component -> matte (layers/*_matte.png); SAM not installed, not used',
 'matte -> radius by cv2.minEnclosingCircle, hollow by distance transform of the matte hole (ring) or declared mouth ellipse (cup) -> layers/objects.json','frame x matte -> RGBA cut-out (layers/*.png), 0.6 px edge',
 'cut-outs + discs + hand -> nest(host, guest) -> execution trace (world/run*.trace.json): commands, events, rejections, per-tick state and hashes','trace + edit/edl.json (ticks, station) -> display list -> build/draw.py -> frames-render/*.png (git-ignored)',
 'frames + sources/refuse/refuse_mix.wav -> ffmpeg libx264 crf 14 + aac -> clip.mp4','graph.json holds every node (hash, source hash, rights) incl. the sound clip, its excerpts, the mix and clip.mp4, and the placement records from which build/rebuild.py redraws shot T3','run B = stored run A trace -> restore snapshot after tick 7 -> changed live command at tick 8 (build.py fork) -> world/runB.trace.json']
json.dump({'cell':'refuse','scene_s':[21,33],'frames':288,'previous_version':'clip-r0.mp4 (failed review; kept)','foraged':foraged,'handmade':handmade,'derivation':steps,'shots':E['shots'],'stations':E['stations'],'sound_cues':S['cues'],
  'not_used':'no generated imagery, no text-to-speech, no dissolve, no blur/grain/shadow; no type on screen','segmentation':'cv2.grabCut only (Bolas 30 SAM 2 not installed, not run)'},open(os.path.join(CELL,'ledger.json'),'w'),indent=1)
