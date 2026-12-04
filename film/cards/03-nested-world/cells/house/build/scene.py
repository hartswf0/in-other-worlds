#!/usr/bin/env python3
"""B20 node network for the house cell: builds ../scene.json (pegs, drawings, matte node, exposure sheet, palette),
then renders FROM scene.json, runs the invariants, writes sound, clip.mp4, sheet.jpg, proof_results.json."""
import json, os, sys, subprocess, hashlib, wave
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.normpath(os.path.join(HERE,"..")); SRC=os.path.normpath(os.path.join(CELL,"..","..","sources","house"))
L=os.path.join(CELL,"layers"); OUT=os.path.join(SRC,"frames-out"); os.makedirs(OUT,exist_ok=True)
FPS=24; SFPS=29.97; W=H=960
PAPER=(251,243,234)
EST_N=48; SEG=24; LAST=36
def make_scene():
    tour=json.load(open(os.path.join(CELL,"tour.json"))); score=json.load(open(os.path.join(CELL,"score.json")))
    cat={c["clip"]:c for c in score["catalogue"]}
    steps=tour["strict"]["steps"]
    order=[dict(step=s["step"],cell=s["cell"],clip=score["cell_to_clip"][str(s["cell_id"])]) for s in steps]
    shown=order[2:]                                  # tour steps 3..8 are on screen; steps 1,2 happened before the close shot opens
    # world state machine: each press asks the tour for the next address
    state=[]; 
    for k,o in enumerate(shown): state.append(dict(segment=k,after_press=k,tour_step=o["step"],cell=o["cell"],clip=o["clip"],span=cat[o["clip"]]["span"],frames=SEG))
    state.append(dict(segment=len(shown),after_press=len(shown),tour_step=9,cell=None,clip=None,span=None,frames=LAST,
                      why="ninth step: no legal knight move to an unvisited cell (tour.json strict.ninth_press_legal_moves is empty)"))
    n_close=sum(s["frames"] for s in state)
    presses=[]; t=0
    for s in state[:-1]: t+=s["frames"]; presses.append(t)
    # hand exposure sheet, on twos. Drawings are source frame numbers of clip 5c34a4f6 (0-based).
    HOLD=[760,763,766,769,772,775,778,775,772,769,766,763]         # lifted hand, alive (real micro-movement)
    DOWN=[756,753,750]                                             # the lift (749..756) run backwards = coming down
    PRESS=[747,745]                                                # fingers flat on the keys
    UP=[749,752,756]                                               # the real lift, forwards
    hand=[]
    for f in range(n_close):
        d=HOLD[(f//2)%len(HOLD)]
        for b in presses:
            r=f-b
            if -6<=r<0: d=DOWN[(r+6)//2]
            elif 0<=r<4: d=PRESS[r//2]
            elif 4<=r<10: d=UP[(r-4)//2]
        hand.append(d)
    xs=[]
    for f in range(EST_N):
        xs.append(dict(f=f,shot="establish",src=694+int(round(f*SFPS/FPS))))
    f0=0
    for s in state:
        for j in range(s["frames"]):
            f=f0+j
            xs.append(dict(f=EST_N+f,shot="close",hand=hand[f],room=s["clip"],room_src=(s["span"][0]+int(round(j*SFPS/FPS))) if s["clip"] else None,segment=s["segment"]))
        f0+=s["frames"]
    cut=json.load(open(os.path.join(L,"cutouts.json")))
    sb=cut["set"]["screen_bbox"]; SETPOS=[228,10]
    scene=dict(
      scion="B20 Toon Boom Harmony - node network", format=dict(w=W,h=H,fps=FPS,frames=len(xs)),
      palette=dict(paper=list(PAPER),black=[30,30,26],ochre=[160,114,40],note="only paper is used by this cell; black and ochre enter with the discs in cell 2. Footage keeps its own colour."),
      nodes=[
        dict(id="paper",type="colour-card",colour=list(PAPER)),
        dict(id="peg_set",type="peg",pos=SETPOS,parent=None),
        dict(id="set",type="drawing",peg="peg_set",file="layers/set.png",source="5c34a4f6 frame 530, x3.0",note="alpha is 0 inside the screen"),
        dict(id="peg_screen",type="peg",pos=[sb[0],sb[1]],parent="peg_set"),
        dict(id="room_read",type="read",peg="peg_screen",size=[sb[2]-sb[0],sb[3]-sb[1]],fit="cover",column="room"),
        dict(id="screen_inset",type="matte-cutter",input="room_read",matte="layers/screen_matte.png",matte_peg="peg_set",
             screen_quad=[[SETPOS[0]+sb[0],SETPOS[1]+sb[1]],[SETPOS[0]+sb[2],SETPOS[1]+sb[1]],[SETPOS[0]+sb[2],SETPOS[1]+sb[3]],[SETPOS[0]+sb[0],SETPOS[1]+sb[3]]],
             empty="when the room column is null the node outputs nothing and paper shows"),
        dict(id="peg_hand",type="peg",pos=[0,392],parent=None),
        dict(id="hand",type="drawing-substitution",peg="peg_hand",files="layers/hand_{d}.png",column="hand",drawings=sorted(set(hand)),exposure="twos"),
        dict(id="establish",type="read",file="sources/house/tv/{src+1:04d}.png",crop=[50,0,290,240],fit="fill 960x960",column="src"),
        dict(id="comp_close",type="composite",order=["paper","screen_inset","set","hand"],op="over"),
        dict(id="comp",type="switch",by="shot",inputs=dict(establish="establish",close="comp_close"),transition="hard cut")],
      dependencies=[["paper","comp_close"],["peg_set","set"],["peg_set","peg_screen"],["peg_screen","room_read"],["room_read","screen_inset"],["screen_inset","comp_close"],["set","comp_close"],["peg_hand","hand"],["hand","comp_close"],["establish","comp"],["comp_close","comp"]],
      world=dict(rule="each press advances the knight tour by one step; the set shows the room assigned to the cell reached; no cell reached -> nothing",
                 tour_order=order,states=state,press_frames=[EST_N+p for p in presses],not_shown="tour steps 1 and 2 (rooms cut and kept in layers/ but before the shot opens)"),
      hand_columns=dict(HOLD=HOLD,DOWN=DOWN,PRESS=PRESS,UP=UP,note="DOWN is the real lift reversed: the source holds one lift, no descent"),
      xsheet=xs)
    json.dump(scene,open(os.path.join(CELL,"scene.json"),"w"),separators=(",",":"))
    return scene
def render(scene):
    N={n["id"]:n for n in scene["nodes"]}
    # node dependency check (no broken dependencies)
    for a,b in scene["dependencies"]: assert a in N and b in N,(a,b)
    setim=Image.open(os.path.join(CELL,N["set"]["file"])); matte=np.asarray(Image.open(os.path.join(CELL,N["screen_inset"]["matte"])))>0
    sp=N["peg_set"]["pos"]; hp=N["peg_hand"]["pos"]
    M=np.zeros((H,W),bool); M[sp[1]:sp[1]+matte.shape[0],sp[0]:sp[0]+matte.shape[1]]=matte[:H-sp[1],:W-sp[0]]
    q=N["screen_inset"]["screen_quad"]; x0,y0=q[0]; x1,y1=q[2]
    quad=np.zeros((H,W),bool); quad[y0:y1,x0:x1]=True
    hands={d:Image.open(os.path.join(L,f"hand_{d}.png")) for d in N["hand"]["drawings"]}
    outer_cache={}
    def outer(d):
        if d not in outer_cache:
            im=Image.new("RGB",(W,H),tuple(N["paper"]["colour"])); im.paste(setim,tuple(sp),setim); im.paste(hands[d],tuple(hp),hands[d])
            outer_cache[d]=np.asarray(im).copy()
        return outer_cache[d]
    rw,rh=N["room_read"]["size"]
    res=dict(leak_pixels_outside_matte=0,matte_pixels_outside_screen_quad=int((M&~quad).sum()),frames_checked=0,paper_frames_nonpaper_in_matte=0,hand_alpha_over_matte=0)
    ha=np.zeros((H,W),bool)
    for d,h in hands.items():
        a=np.zeros((H,W),bool); aa=np.asarray(h)[...,3]>0; a[hp[1]:hp[1]+aa.shape[0],hp[0]:hp[0]+aa.shape[1]]=aa[:H-hp[1],:W-hp[0]]; ha|=a
    res["hand_alpha_over_matte"]=int((ha&M).sum())
    hand_alpha_px=int(ha.sum()); res["hand_cutout_fraction_of_frame"]=round(hand_alpha_px/(W*H),3)
    ys,xs_=np.nonzero(ha); res["hand_cutout_bbox_w_h"]=[int(xs_.max()-xs_.min()+1),int(ys.max()-ys.min()+1)]
    res["screen_inset_w_h"]=[x1-x0,y1-y0]
    groups={}; room_hashes={}
    for x in scene["xsheet"]:
        f=x["f"]
        if x["shot"]=="establish":
            c=N["establish"]["crop"]; im=Image.open(os.path.join(SRC,"tv",f"{x['src']+1:04d}.png")).convert("RGB").crop(tuple(c)).resize((W,H),Image.LANCZOS)
            im.save(os.path.join(OUT,f"{f:04d}.png")); continue
        o=outer(x["hand"]); fr=o.copy()
        if x["room"]:
            r=Image.open(os.path.join(SRC,"rooms",x["room"],f"{x['room_src']+1:04d}.jpg")).convert("RGB")
            s=max(rw/r.width,rh/r.height); r=r.resize((int(np.ceil(r.width*s)),int(np.ceil(r.height*s))),Image.LANCZOS)
            ox=(r.width-rw)//2; oy=(r.height-rh)//2; r=np.asarray(r.crop((ox,oy,ox+rw,oy+rh)))
            full=np.zeros((H,W,3),np.uint8); full[y0:y1,x0:x1]=r
            fr[M]=full[M]                       # the matte-cutter: room pixels only where the matte is set
            room_hashes.setdefault(x["room"],[]).append(hashlib.md5(r.tobytes()).hexdigest())
        else:
            res["paper_frames_nonpaper_in_matte"]+=int((fr[M]!=np.array(N["paper"]["colour"],np.uint8)).any(1).sum())
        # invariant 1: nothing of the room outside the matte
        res["leak_pixels_outside_matte"]+=int((fr[~M]!=o[~M]).any(1).sum()); res["frames_checked"]+=1
        groups.setdefault(x["hand"],[]).append((x["segment"],hashlib.md5(fr[~M].tobytes()).hexdigest()))
        Image.fromarray(fr).save(os.path.join(OUT,f"{f:04d}.png"))
    # invariant 2: outer room identical across presses within a held pose
    g=[]
    for d,l in sorted(groups.items()):
        g.append(dict(hand_drawing=d,frames=len(l),segments=sorted(set(s for s,_ in l)),distinct_outer_images=len(set(h for _,h in l))))
    res["outer_room_by_pose"]=g
    res["outer_identical_across_presses"]=all(x["distinct_outer_images"]==1 for x in g)
    res["poses_spanning_more_than_one_room"]=sum(1 for x in g if len(x["segments"])>1)
    res["rooms_distinct_frames"]={k:[len(v),len(set(v))] for k,v in room_hashes.items()}
    return res,M
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; assert w.getframerate()==48000; return a
def norm(a,db):
    r=np.sqrt((a**2).mean())+1e-9; return a*(10**(db/20)/r)
def edge(a,n=96):
    a=a.copy(); n=min(n,len(a)//2); a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n); return a
def sound(scene):
    SR=48000; n=scene["format"]["frames"]; total=int(n/FPS*SR); mix=np.zeros(total,np.float32)
    tv=rd(os.path.join(SRC,"tv.wav")); ne=int(EST_N/FPS*SR); s0=int(694/SFPS*SR)
    est=norm(tv[s0:s0+ne],-20); mix[:ne]+=edge(est,48)
    log=[dict(what="establishing shot: clip 5c34a4f6 own track",src_s=[round(s0/SR,3),round((s0+ne)/SR,3)],out_s=[0,EST_N/FPS],gain="rms -20 dBFS")]
    # floor under the close shot: the same clip's track, very low, so there is never digital silence
    b0=int(16.0*SR); bed=norm(tv[b0:b0+total-ne],-44); mix[ne:]+=edge(bed,48)
    log.append(dict(what="room floor: clip 5c34a4f6 own track, low",src_s=[16.0,round(16.0+(total-ne)/SR,3)],out_s=[EST_N/FPS,n/FPS],gain="rms -44 dBFS"))
    t=ne
    for s in scene["world"]["states"]:
        ln=int(s["frames"]/FPS*SR)
        if s["clip"]:
            a=rd(os.path.join(SRC,"rooms",s["clip"]+".wav")); a0=int(s["span"][0]/SFPS*SR); seg=a[a0:a0+ln]
            if len(seg)<ln: seg=np.pad(seg,(0,ln-len(seg)))
            seg=edge(norm(seg,-25),72); mix[t:t+ln]+=seg
            log.append(dict(what=f"inner room {s['clip']} own track, cut hard at the press",src_s=[round(a0/SR,3),round((a0+ln)/SR,3)],out_s=[round(t/SR,3),round((t+ln)/SR,3)],gain="rms -25 dBFS, 1.5 ms edge"))
        t+=ln
    # handmade key click at each press (synthesised: no click could be isolated from the clip by measurement alone)
    rng=np.random.default_rng(3057)
    for pf in scene["world"]["press_frames"]:
        k=int(pf/FPS*SR); m=int(0.035*SR); tt=np.arange(m)/SR
        c=(rng.standard_normal(m)*np.exp(-tt/0.004)*0.5+np.sin(2*np.pi*2300*tt)*np.exp(-tt/0.009)*0.35+np.sin(2*np.pi*310*tt)*np.exp(-tt/0.012)*0.4)*0.28
        mix[k:k+m]+=c.astype(np.float32)
    log.append(dict(what="HANDMADE key click, synthesised (noise burst + 2300 Hz and 310 Hz decays, 35 ms)",out_frames=scene["world"]["press_frames"]))
    mix=np.clip(mix,-0.98,0.98)
    p=os.path.join(SRC,"house_mix.wav"); w=wave.open(p,"w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
    # measured: per-half-second level, to show there is no digital silence
    lv=[round(float(20*np.log10(np.sqrt((mix[i:i+SR//2]**2).mean())+1e-9)),1) for i in range(0,total-SR//4,SR//2)]
    return p,log,lv
if __name__=="__main__":
    scene=make_scene(); scene=json.load(open(os.path.join(CELL,"scene.json")))     # render from the saved file
    res,M=render(scene); wav,alog,lv=sound(scene)
    clip=os.path.join(CELL,"clip.mp4")
    subprocess.check_call(["ffmpeg","-v","error","-y","-framerate","24","-i",os.path.join(OUT,"%04d.png"),"-i",wav,"-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","slow","-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",clip])
    res["audio_levels_dbfs_per_half_second"]=lv; res["min_audio_level_dbfs"]=min(lv); res["audio_log"]=alog
    res["clip_bytes"]=os.path.getsize(clip); res["frames"]=scene["format"]["frames"]; res["seconds"]=scene["format"]["frames"]/FPS
    json.dump(res,open(os.path.join(CELL,"proof_results.json"),"w"),indent=1)
    # contact sheet: every 6th frame
    fr=list(range(0,scene["format"]["frames"],6)); cols=8; rows=(len(fr)+cols-1)//cols; sh=Image.new("RGB",(cols*240,rows*240),PAPER)
    for k,f in enumerate(fr): sh.paste(Image.open(os.path.join(OUT,f"{f:04d}.png")).resize((240,240),Image.LANCZOS),((k%cols)*240,(k//cols)*240))
    sh.save(os.path.join(CELL,"sheet.jpg"),quality=82)
    print(json.dumps({k:v for k,v in res.items() if k not in("audio_log","outer_room_by_pose")},indent=1))
