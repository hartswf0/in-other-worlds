#!/usr/bin/env python3
"""Room inserts for the editor (one RGBA still per built room, cut by the screen matte), decoded-clip check, ledger.json."""
import json, os, subprocess, numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.normpath(os.path.join(HERE,"..")); SRC=os.path.normpath(os.path.join(CELL,"..","..","sources","house")); L=os.path.join(CELL,"layers")
scene=json.load(open(os.path.join(CELL,"scene.json"))); score=json.load(open(os.path.join(CELL,"score.json"))); clips=json.load(open(os.path.join(CELL,"..","..","sources","clips.json")))
meta={c["id"][:8]:c for c in clips}
N={n["id"]:n for n in scene["nodes"]}; matte=np.asarray(Image.open(os.path.join(L,"screen_matte.png")))>0
ys,xs=np.nonzero(matte); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; rw,rh=x1-x0,y1-y0
for c in score["catalogue"]:
    r=Image.open(os.path.join(SRC,"rooms",c["clip"],f"{c['span'][0]+13:04d}.jpg")).convert("RGB"); s=max(rw/r.width,rh/r.height)
    r=r.resize((int(np.ceil(r.width*s)),int(np.ceil(r.height*s))),Image.LANCZOS); ox=(r.width-rw)//2; oy=(r.height-rh)//2
    a=(matte[y0:y1,x0:x1]*255).astype(np.uint8)
    Image.fromarray(np.dstack([np.asarray(r.crop((ox,oy,ox+rw,oy+rh))),a]),"RGBA").save(os.path.join(L,f"room_{c['clip']}.png"))
# decoded clip check (lossy, so approximate): outside the matte, same hand drawing, different rooms
tmp=os.path.join(SRC,"frames-dec"); os.makedirs(tmp,exist_ok=True)
subprocess.check_call(["ffmpeg","-v","error","-y","-i",os.path.join(CELL,"clip.mp4"),os.path.join(tmp,"%04d.png")])
sp=N["peg_set"]["pos"]; M=np.zeros((960,960),bool); M[sp[1]:sp[1]+matte.shape[0],sp[0]:sp[0]+matte.shape[1]]=matte[:960-sp[1],:960-sp[0]]
import cv2
Md=cv2.dilate(M.astype(np.uint8),np.ones((33,33),np.uint8))>0          # stay 16 px clear of the edge: codec blocks straddle it
by={}
for x in scene["xsheet"]:
    if x["shot"]=="close": by.setdefault(x["hand"],[]).append(x)
worst=0; n=0
for d,l in by.items():
    segs={}
    for x in l: segs.setdefault(x["segment"],x)
    fr=[np.asarray(Image.open(os.path.join(tmp,f"{x['f']+1:04d}.png")).convert("RGB")).astype(int) for x in segs.values()]
    for a in fr[1:]:
        worst=max(worst,float(np.abs(a-fr[0])[~Md].mean())); n+=1
nd=len(os.listdir(tmp))
pr=json.load(open(os.path.join(CELL,"proof_results.json")))
pr["decoded_clip"]=dict(frames=nd,pairs_compared=n,worst_mean_abs_diff_outside_inset_0_255=round(worst,3),note="H.264 is lossy; the exact invariant is measured on the rendered PNG frames")
probe=subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate:format=duration,size","-of","json",os.path.join(CELL,"clip.mp4")])
pr["ffprobe"]=json.loads(probe); json.dump(pr,open(os.path.join(CELL,"proof_results.json"),"w"),indent=1)
print(pr["decoded_clip"])
# ---------------- ledger ----------------
LIC="Rights as listed by movingimagearchive.com (largely public domain); not independently verified"
shown=[s["clip"] for s in scene["world"]["states"] if s["clip"]]
what={"46874a7c":"a boy opens a door in a hallway","45ace48f":"a dining table laid for dinner, nobody there","d2156bef":"a woman cooks at a stove in a kitchen","6a336c56":"a girl stands smiling in a doorway of a lamp-lit room",
      "575666be":"a man in a cap at a telephone in a booth","a267fee7":"a young man comes in through a door carrying a case","1f03935f":"guests sit together in a living room by a lamp","491529e4":"curtains part at a window beside a lamp; a dark figure comes through"}
def item(cid,span,used,shows):
    m=meta[cid]; fps=29.97
    return dict(id=m["id"],title=m["title"],year=m["year"],author="via movingimagearchive.com",license=LIC,source_url=m["page"],
        clip_start_in_film_s=m["start"],clip_end_in_film_s=m["end"],start=round(m["start"]+span[0]/fps,3),end=round(m["start"]+span[1]/fps,3),
        span_frames_in_cached_clip=span,local_path=m["media"]["clip"],what_it_shows=shows,used_as=used)
foraged=[item("5c34a4f6",[694,754],"establishing shot, frames 0-47, picture cropped x50-290 and its own sound","a woman seen from behind holds a keypad remote in both hands, facing a television set"),
         item("5c34a4f6",[530,531],"the television set cut-out (one frame, still), screen cut out as the matte","close view of the television set"),
         item("5c34a4f6",[744,779],"hand drawings on the hand peg (28 frames cut, 14 exposed)","her upper hand lies flat on the remote keys, then lifts and spreads"),
         item("5c34a4f6",[480,705],"sound only: low floor under the close shot (clip seconds 16.0-23.5)","the clip's own optical track")]
for c in score["catalogue"]:
    on=c["clip"] in shown
    foraged.append(item(c["clip"],c["span"],("inner room in the set, picture (24 frames) and its own sound, 1.0 s" if on else "NOT ON SCREEN: tour steps 1-2 fall before the shot; one still kept in layers/ for the editor"),what[c["clip"]]))
ledger=dict(cell="house",card="03 The Nested World",
  foraged=foraged,
  handmade=[dict(what="paper stage",how="flat colour (251,243,234) sampled from ref/card.png"),
            dict(what="screen matte",how="superellipse fitted by measurement on a gridded enlargement of source frame 530 (centre 188.5,97; semi-axes 60,48.5; exponent 3.4), binary"),
            dict(what="set outline",how="12-point polygon drawn by hand over frame 530, antialiased by 4x supersampling"),
            dict(what="hand outline",how="cv2.grabCut per frame inside a hand-drawn hull; union of the 28 masks, dilated 25 px, closed, smoothed: one scissor outline shared by all hand drawings"),
            dict(what="exposure sheet for the hand",how="authored: hold cycle on twos, 3 drawings down (the real lift reversed), 2 pressed, 3 up (the real lift), per press; scene.json xsheet"),
            dict(what="key click",how="numpy synthesis: 35 ms noise burst plus 2300 Hz and 310 Hz decaying sines, at each press frame"),
            dict(what="knight tour and exception branch",how="build/tour.py"),dict(what="four lists, seeded sampler, trace",how="build/score.py")],
  derivations=[
   "ffmpeg -i <clip 5c34a4f6>.mp4 sources/house/tv/%04d.png (784 frames, 320x240, 29.97 fps); ffmpeg -ac 1 -ar 48000 -> tv.wav",
   "for each room clip: ffmpeg -vf scale=320:240 -> sources/house/rooms/<id>/%04d.jpg; -ac 1 -ar 48000 -> rooms/<id>.wav",
   "build/score.py: seed 3057 -> 915 quatrain draws -> 8 BUILT quatrains assigned to the 8 outer cells -> tour choice draw -> score.json",
   "build/tour.py: exhaustive knight-path search on 3x3 -> 16 strict tours -> chosen by the score's draw -> tour.json (strict + exception branch + exception ledger)",
   "build/cutouts.py: frame 530 crop (70,10,314,240) x3.0 Lanczos -> polygon alpha, screen superellipse set to alpha 0 -> layers/set.png, layers/screen_matte.png",
   "build/cutouts.py: frames 744-778 crop (104,152,200,236) x6.8 Lanczos -> GrabCut masks -> shared outline -> layers/hand_<frame>.png",
   "build/scene.py: scene.json (nodes, pegs, matte-cutter, xsheet) -> render from scene.json: paper, room through matte, set, hand (over) -> 228 PNG frames; time-nearest sampling 29.97->24 fps (no frame blending)",
   "build/scene.py: sound: establishing track, low floor, each room's own track cut at the press, handmade click -> house_mix.wav -> ffmpeg libx264 crf 20 + aac 128k -> clip.mp4",
   "build/finish.py: room stills for the editor, decoded-clip check, this ledger"],
  tools="python3, PIL, numpy, cv2 (GrabCut; no SAM model installed), ffmpeg. No generated imagery, no text-to-speech.")
json.dump(ledger,open(os.path.join(CELL,"ledger.json"),"w"),indent=1)
