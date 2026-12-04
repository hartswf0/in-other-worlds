"""S155: export the causal history (act, tick, consequence) from the runtime log and set it beside what the
decoded frames of clip.mp4 show (ochre disc fitted by colour in each frame). Writes ../logs/causal_history.json
and ../sheet.jpg (contact sheet) and ../logs/silent_run.jpg (textless frame run of the cause)."""
import json, os, math, cv2, numpy as np
import stage as S, render as R
CELL=S.CELL
T=json.load(open(os.path.join(CELL,'logs','ticks.json'))); ticks=T['ticks']; ev=json.load(open(os.path.join(CELL,'logs','events.json')))
cap=cv2.VideoCapture(os.path.join(CELL,'clip.mp4')); frames=[]
while True:
    ok,f=cap.read()
    if not ok: break
    frames.append(f)
def fit(f,close):
    g=f[...,::-1].astype(np.int16); m=(np.abs(g-np.array(S.OCHRE,np.int16)).max(2)<30).astype(np.uint8)
    if m.sum()<3000: return None
    (x,y),r=cv2.minEnclosingCircle(cv2.findNonZero(m)); V=R.view_matrix(close); k=V[0,0]
    if x-r<2 or y-r<2 or x+r>S.W-3 or y+r>S.H-3: return None
    return ((x-V[0,2])/k,(y-V[1,2])/k)
seen={}
for r in ticks:
    p=fit(frames[R.N_SRC+r['tick']],r['station']=='CLOSE')
    if p: seen[r['tick']]=p
rel=T['release_tick']; contact=[e for e in ev if e['event']=='contact' and e['object']=='ochre'][0]; rest=[e for e in ev if e['event']=='rest'][0]
err=[math.hypot(seen[t][0]-ticks[t]['ochre'][0],seen[t][1]-ticks[t]['ochre'][1]) for t in seen]
xs=[ticks[t]['ochre'][0]-S.CX for t in range(contact['tick'],len(ticks))]
rev=[contact['tick']+i for i in range(1,len(xs)-1) if (xs[i]-xs[i-1])*(xs[i+1]-xs[i])<0 and abs(xs[i])>1.0]
fall=[seen[t][1] for t in range(rel-1,contact['tick']+1) if t in seen]
back=max(math.hypot(ticks[t]['ochre'][0]-ticks[54]['ochre'][0],ticks[t]['ochre'][1]-ticks[54]['ochre'][1]) for t in range(56,72))
hist=[
 {'act':'hand grabs the ochre disc (off screen)','tick':0,'consequence':'ochre: idle -> held, owner hand','frames':'not visible (disc off screen until tick %d)'%min(seen)},
 {'act':'hand lowers the disc toward the hollow','tick':[4,48],'consequence':'held disc follows the grip; the middle swings and knocks its wall %d times'%sum(1 for e in ev if e['event']=='contact' and e['object']=='middle' and e['tick']<=50),'frames':'disc centre fitted in decoded frames follows the logged centre (max error %.2f px over %d frames)'%(max(err),len(err))},
 {'act':'hand hesitates: draws the disc back out over the black, returns','tick':[56,70],'consequence':'disc displaced %.1f px from the hold point and back; still held'%back,'frames':'fitted centre at tick 62 is %.1f px from tick 54'%(math.hypot(seen[62][0]-seen[54][0],seen[62][1]-seen[54][1]))},
 {'act':'hand opens (let go)','tick':rel,'consequence':'release accepted by the hollow (radius 135.2 < 189.6, inside); ochre: held -> falling, owner hollow','frames':'fitted centre y per tick from %d: %s'%(rel-1,' '.join('%.0f'%v for v in fall))},
 {'act':'(none: the law)','tick':contact['tick'],'consequence':'contact with the hollow wall at impact speed %.0f px/s, %.1f px left of the rest point; falling -> rocking'%(contact['speed'],S.CX-contact['pos'][0]),'frames':'fitted centre at contact tick: (%.1f, %.1f)'%seen[contact['tick']]},
 {'act':'(none: the law)','tick':rev,'consequence':'rocking: %d reversals of direction above 1 px'%len(rev),'frames':'fitted x offsets at reversals: '+' '.join('%.1f'%(seen[t][0]-S.CX) for t in rev if t in seen)},
 {'act':'hand withdraws upward, open','tick':[96,126],'consequence':'none on the disc (not the holder; the runtime would reject a move)','frames':'hand pixels in frame fall to 0 by tick %d'%next(r['tick'] for r in ticks if r['tick']>96 and r['hand_px']==0)},
 {'act':'(none: the law)','tick':rest['tick'],'consequence':'rest: rocking -> resting, %.2f px from the rest point; saved as world.json'%rest['err'],'frames':'last decoded frame: fitted centre (%.2f, %.2f), card rest (%.1f, %.1f)'%(seen[len(ticks)-1][0],seen[len(ticks)-1][1],S.CX,S.T[1]-S.RO)},
]
table=[
 {'narrative_effect':'a hand lowers a disc into a ring','event_truth':'true: held object moved only by its holder, ticks 4-48','agree':True},
 {'narrative_effect':'it lets go and the disc drops','event_truth':'true: release at tick %d, free fall %d ticks, %.0f px'%(rel,contact['tick']-rel,contact['pos'][1]-ticks[rel-1]['ochre'][1]),'agree':True},
 {'narrative_effect':'it strikes the bottom','event_truth':'not exactly: it strikes the wall %.0f px left of the bottom point and slides down it; the bottom is reached later, at speed'%(S.CX-contact['pos'][0]),'agree':False},
 {'narrative_effect':'it rocks and rests at the bottom','event_truth':'true: %d reversals, rest event at tick %d, error %.2f px'%(len(rev),rest['tick'],rest['err']),'agree':True},
 {'narrative_effect':'the knocks heard while the disc is lowered are the disc touching something','event_truth':'no: they are the hanging middle striking the ochre disc\'s inner wall (contact events on object middle); the ochre disc touches nothing until tick %d'%contact['tick'],'agree':False},
 {'narrative_effect':'the hand decides where the disc ends up','event_truth':'no: the hand only decides where it is let go; the end point is the law\'s. A first build let go 1.9 px too far out and the hollow refused the release (logged in proof.md)','agree':False},
]
json.dump({'causal_history':hist,'event_truth_vs_narrative_effect':table,'frame_fit_max_error_px':round(max(err),3),'frames_fitted':len(err)},open(os.path.join(CELL,'logs','causal_history.json'),'w'),indent=1)
def sheet(idx,cols,w,path,label=False):
    tiles=[]
    for i in idx:
        t=cv2.resize(frames[i],(w,w),interpolation=cv2.INTER_AREA); tiles.append(t)
    while len(tiles)%cols: tiles.append(np.full((w,w,3),255,np.uint8))
    rows=[np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]; cv2.imwrite(path,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88])
sheet(list(range(0,276,6))+[275],8,240,os.path.join(CELL,'sheet.jpg'))
sheet([R.N_SRC+t for t in (20,34,46,54,62,72,80,82,84,86,88,90,92,96,102,110,122,140,158,170)],5,384,os.path.join(CELL,'logs','silent_run.jpg'))
print(json.dumps(hist,indent=1)); print(len(rev),'reversals')
