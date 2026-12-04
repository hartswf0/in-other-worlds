"""Sound (foraged knock + room tone; handmade rumble), mp4, provenance graph (B54), rebuild test, sheet, ledger."""
import os, sys, json, hashlib, subprocess, math, wave
import numpy as np, cv2
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
CELL=os.path.dirname(HERE); CARD=os.path.dirname(os.path.dirname(CELL)); PUT=os.path.join(CARD,'cells','put'); SRC=os.path.join(CARD,'sources','refuse')
import draw
fsha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest(); jsha=lambda o: hashlib.sha256(json.dumps(o,sort_keys=True).encode()).hexdigest()
RIGHTS="Rights as listed by movingimagearchive.com (largely public domain); not independently verified"
CLIPS={c['id'][:8]:c for c in json.load(open(os.path.join(CARD,'sources','clips.json')))}
fm=json.load(open(os.path.join(CELL,'edit','framemap.json'))); edl=json.load(open(os.path.join(CELL,'edit','edl.json'))); idx=json.load(open(os.path.join(CELL,'edit','index.json')))
runs={k:json.load(open(os.path.join(CELL,'world','run%s.trace.json'%k))) for k in ('A','B','T1','T2','T3')}
N=len(fm); SR=48000; n=N*SR//24
# ---------- sound ----------
ac=CLIPS['764af7c9']; wavp=os.path.join(SRC,'764af7c9.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i',ac['media']['clip'],'-ac','1','-ar',str(SR),wavp],check=True)
w=wave.open(wavp); src=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
knock=src[int(1.07*SR):int(1.07*SR)+int(0.30*SR)].copy(); knock*=np.linspace(1,0,len(knock))**1.5; knock/=max(1e-6,np.abs(knock).max())
# room tone: the quietest 2 s window of the same optical track, tiled with 30 ms crossfades at window joins (no silence anywhere)
win=2*SR; rms=[(float(np.sqrt((src[i:i+win]**2).mean())),i) for i in range(0,len(src)-win,SR//4)]; r0,i0=min(rms); tone=src[i0:i0+win]
bed=np.zeros(n,np.float32); xf=int(0.03*SR); pos=0
while pos<n:
    seg=tone.copy(); seg[:xf]*=np.linspace(0,1,xf); seg[-xf:]*=np.linspace(1,0,xf); m=min(len(seg),n-pos); bed[pos:pos+m]+=seg[:m]; pos+=win-xf
bed*=0.05/max(1e-6,float(np.sqrt((bed**2).mean())))
mix=bed.copy(); cues=[]
def put(sig,frame,gain):
    s=int(frame*SR/24); m=min(len(sig),n-s)
    if m>0: mix[s:s+m]+=sig[:m]*gain
def slow(sig,f): x=np.arange(0,len(sig)-1,1.0/f); return np.interp(x,np.arange(len(sig)),sig).astype(np.float32)
rng=np.random.default_rng(3)
def rumble(nfr,speeds):
    m=nfr*SR//24; x=rng.standard_normal(m).astype(np.float32); k=np.ones(400,np.float32)/400; x=np.convolve(x,k,'same')*18
    env=np.interp(np.arange(m),np.arange(len(speeds))*SR/24,speeds); return x*env.astype(np.float32)
for shot in edl['shots']:
    tr=runs[shot['run']]; f0=idx['shotframes'][shot['shot']][0]; t0,t1=shot['ticks']; g=tr['guest']
    for e in tr['events']:
        if not (t0<=e['tick']<t1): continue
        fr=f0+e['tick']-t0
        if e['event']=='contact' and e['object']==g: put(knock,fr,0.9); cues.append([fr,'knock (foraged)',e['tick']])
        if e['event']=='knock' and e['object']==g: put(knock,fr,0.9); cues.append([fr,'knock: the lifted thing rammed back onto the rim (foraged)',e['tick']])
        if e['event']=='bear': put(slow(knock,0.5),fr,0.8); cues.append([fr,'dull contact (foraged knock at half speed)',e['tick']])
        if e['event']=='ground': put(slow(knock,0.4),fr,1.0); cues.append([fr,'ground thud (foraged knock at 0.4 speed)',e['tick']])
    # rocking: quieter knocks each time the released guest passes under its host's centre; rolling: handmade rumble by speed
    xs=[tr['ticks'][t]['objects'][g] for t in range(t0,t1)]; hx=tr['ticks'][t0]['objects'][tr['host']][0]
    for i in range(1,len(xs)):
        if xs[i][2]=='rocking' and (xs[i][0]-hx)*(xs[i-1][0]-hx)<0:
            v=abs(xs[i][0]-xs[i-1][0])*24; put(knock,f0+i,min(0.5,v/600)); cues.append([f0+i,'rattle (foraged knock, gain by speed %.0f px/s)'%v,t0+i])
    sp=[(math.hypot(xs[i][0]-xs[i-1][0],xs[i][1]-xs[i-1][1])*24/900 if xs[i][2] in('rolling','bearing') else 0.0) for i in range(1,len(xs))]
    if any(sp): put(rumble(len(sp),sp),f0+1,0.5); cues.append([f0+1,'roll/press rumble (HANDMADE: low-passed noise, gain = body speed)',t0+1])
mix=np.clip(mix,-0.98,0.98); outw=os.path.join(SRC,'refuse_mix.wav')
ww=wave.open(outw,'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((mix*32767).astype(np.int16).tobytes()); ww.close()
blk=SR//10; minrms=min(float(np.sqrt((mix[i:i+blk]**2).mean())) for i in range(0,n-blk,blk))
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',os.path.join(CELL,'frames-render','%04d.png'),'-i',outw,'-c:v','libx264','-pix_fmt','yuv420p','-crf','14','-preset','slow',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',os.path.join(CELL,'clip.mp4')],check=True)
# ---------- provenance graph ----------
OBJ=json.load(open(os.path.join(CELL,'layers','objects.json'))); rigj=json.load(open(os.path.join(PUT,'layers','hand_rig.json'))); hc=CLIPS['e617813e']
nodes=[]; edges=[]
def node(i,kind,sha,src_hash,rights,**kw): nodes.append({'id':i,'kind':kind,'sha256':sha,'source_hash':src_hash,'rights':rights,**kw})
for nme,o in OBJ.items():
    node('clip:'+o['clip'][:8],'archive_clip',o['clip_sha256'],o['clip_sha256'],o['rights'],title=o['title'],year=o['year'],page=o['page'],interval=[o['clip_start'],o['clip_end']],path=o['clip_file'])
    node('frame:'+nme,'frame',o['frame_sha256'],o['clip_sha256'],o['rights'],frame_index=o['frame_index'],op='ffmpeg -vsync 0 decode to png')
    node('matte:'+nme,'matte',o['matte_sha256'],o['frame_sha256'],o['rights'],path=o['matte'],crop=o['crop'],seed_sha256=o['seed_sha256'],op=o['op'],op_sig=jsha([o['op'],o['seeds']]))
    node('cutout:'+nme,'cutout',o['cutout_sha256'],o['matte_sha256'],o['rights'],path=o['cutout'],file_sha256=fsha(os.path.join(CELL,o['cutout'])),measured=o['measured'],stage_scale=o['stage_scale'],centre_in_cutout=o['centre_in_cutout'])
    edges+=[['clip:'+o['clip'][:8],'frame:'+nme],['frame:'+nme,'matte:'+nme],['matte:'+nme,'cutout:'+nme]]
hsha=fsha(hc['media']['clip'])
node('clip:e617813e','archive_clip',hsha,hsha,RIGHTS,title=hc['title'],year=hc['year'],page=hc['page'],interval=[hc['start'],hc['end']],path=hc['media']['clip'])
node('frame:hand','frame',rigj['source_sha256'],hsha,RIGHTS,frame_index=rigj['source_frame_png_index'],op='cell put: decode'); edges.append(['clip:e617813e','frame:hand'])
for p in ('forearm','palm','thumb','fingers'):
    fp=os.path.join(PUT,'layers','hand_%s.png'%p); node('cutout:hand_'+p,'cutout',fsha(fp),rigj['source_sha256'],RIGHTS,path=os.path.relpath(fp,CELL),file_sha256=fsha(fp),op=rigj['method'],op_sig=jsha(rigj['method'])); edges.append(['frame:hand','cutout:hand_'+p])
ih={f:fsha(os.path.join(HERE,f)) for f in ('nest.py','draw.py','things.py')}; ih.update({f:fsha(os.path.join(PUT,'build',f)) for f in ('law.py','rig.py','runtime.py')})
node('instrument:nest','handmade_code',jsha(ih),jsha(ih),'HANDMADE for this film',files=ih)
for nme in ('black','ochre'): node('disc:'+nme,'handmade_disc',jsha(nme),fsha(os.path.join(PUT,'world.json')),'HANDMADE (flat colour sampled from ref/card.png; radii from cells/put/world.json)')
for shot in edl['shots']:
    tr=runs[shot['run']]; tid='trace:'+shot['run']
    if not any(nn['id']==tid for nn in nodes):
        ts=fsha(os.path.join(CELL,'world','run%s.trace.json'%shot['run'])); node(tid,'execution_trace',ts,jsha(ih),'HANDMADE',path='world/run%s.trace.json'%shot['run'],call='nest(host=%s, guest=%s)'%(tr['host'],tr['guest']),outcome=tr['outcome'])
        edges.append(['instrument:nest',tid])
        if tr.get('forked_from'):
            ff=tr['forked_from']; nodes[-1].update(call='restore(runA snapshot after tick %d) + live command %s at tick %d'%(ff['snapshot_tick'],ff['changed_command'],ff['command_tick']),forked_from=ff); edges.append(['trace:A',tid])
        for x in (tr['host'],tr['guest']): edges.append([('cutout:' if x in OBJ else 'disc:')+x,tid])
        for p in ('forearm','palm','thumb','fingers'): edges.append(['cutout:hand_'+p,tid])
    frs=[r for r in fm if r['shot']==shot['shot']]
    node('shot:'+shot['shot'],'rendered_shot',jsha([r['sha256'] for r in frs]),[nn for nn in nodes if nn['id']==tid][0]['sha256'],'derivative of the nodes upstream; rights as the most restrictive upstream node',
         station=edl['stations'][shot['station']],ticks=shot['ticks'],clip_frames=[frs[0]['frame'],frs[-1]['frame']],frame_sha256=[r['sha256'] for r in frs])
    edges.append([tid,'shot:'+shot['shot']])
# sound: source clip, the pieces taken from it, the handmade rumble, the mix, and the mp4
ash=fsha(ac['media']['clip']); sh=lambda a: hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
node('clip:764af7c9','archive_clip',ash,ash,RIGHTS,title=ac['title'],year=ac.get('year'),page=ac['page'],interval=[ac['start'],ac['end']],path=ac['media']['clip'],used='sound only')
node('audio:decoded','audio',fsha(wavp),ash,RIGHTS,op='ffmpeg -ac 1 -ar 48000',path='sources/refuse/764af7c9.wav (git-ignored)')
node('audio:knock','audio_excerpt',sh(knock),fsha(wavp),RIGHTS,interval_s=[1.07,1.37],op='excerpt, fade-out power 1.5, peak-normalised; also resampled to 0.5 and 0.4 speed',op_sig=jsha(['knock',1.07,0.30,1.5]))
node('audio:tone','audio_excerpt',sh(tone),fsha(wavp),RIGHTS,interval_s=[i0/SR,i0/SR+2.0],op='quietest 2 s window, tiled with 30 ms crossfades, scaled to RMS 0.05',op_sig=jsha(['tone',i0,win,xf]))
node('audio:rumble','handmade_sound',jsha(['rumble',3,400,18]),jsha(ih),'HANDMADE for this film',op='numpy default_rng(3) gaussian noise, 400-tap mean, gain = body speed from the traces')
node('audio:mix','audio_mix',fsha(outw),jsha([fsha(wavp),jsha(cues)]),'derivative of clip:764af7c9 (rights as that node) and handmade rumble',cues=cues,cues_sha256=jsha(cues),path='sources/refuse/refuse_mix.wav (git-ignored; rebuilt by build/finish.py)')
node('film:clip.mp4','mp4',fsha(os.path.join(CELL,'clip.mp4')),jsha([nn['sha256'] for nn in nodes if nn['kind']=='rendered_shot']+[fsha(outw)]),'derivative of every node upstream; rights as the most restrictive upstream node',path='clip.mp4',op='ffmpeg libx264 crf 14 preset slow yuv420p bt709 + aac 128k')
edges+=[['clip:764af7c9','audio:decoded'],['audio:decoded','audio:knock'],['audio:decoded','audio:tone'],['instrument:nest','audio:rumble'],['audio:knock','audio:mix'],['audio:tone','audio:mix'],['audio:rumble','audio:mix'],['audio:mix','film:clip.mp4']]
edges+=[['trace:'+k,'audio:mix'] for k in runs]+[['shot:'+sh_['shot'],'film:clip.mp4'] for sh_ in edl['shots']]
# display records for the rebuilt trial: everything needed to redraw T3, as data
def recs(shotname):
    shot=[s for s in edl['shots'] if s['shot']==shotname][0]; tr=runs[shot['run']]; out=[]
    def th(nme):
        o=OBJ[nme]; return {'file':'cutout:'+nme,'k':o['stage_scale'],'c':o['centre_in_cutout']}
    for t in range(*shot['ticks']):
        st=tr['ticks'][t]; ops=[]
        for role in ('host','fingers','guest','forearm','palm','thumb'):
            if role in('host','guest'):
                x=tr[role]; p=st['objects'][x]; q=th(x); ops.append([q['file'],[[q['k'],0,p[0]-q['k']*q['c'][0]],[0,q['k'],p[1]-q['k']*q['c'][1]]]])
            else: ops.append(['cutout:hand_'+role,st['mats'][role]])
        out.append(ops)
    return {'shot':shotname,'station':edl['stations'][shot['station']],'frames':out}
G={'schema':'iow-card03-graph/1','nodes':nodes,'edges':edges,'rebuild_records':recs('T3')}
missing=[nn['id'] for nn in nodes if not nn.get('source_hash') or not nn.get('rights')]
ids={nn['id'] for nn in nodes}; G['audit']={'nodes':len(nodes),'edges':len(edges),'nodes_missing_source_hash_or_rights':missing,'dangling_edges':[e for e in edges if e[0] not in ids or e[1] not in ids]}
json.dump(G,open(os.path.join(CELL,'graph.json'),'w'))
# ---------- sheet ----------
tiles=[cv2.resize(cv2.imread(os.path.join(CELL,'frames-render','%04d.png'%i)),(192,192),interpolation=cv2.INTER_AREA) for i in range(0,N,6)]
while len(tiles)%8: tiles.append(np.full((192,192,3),255,np.uint8))
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack(tiles[i:i+8]) for i in range(0,len(tiles),8)]),[cv2.IMWRITE_JPEG_QUALITY,82])
pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','json',os.path.join(CELL,'clip.mp4')],capture_output=True,text=True).stdout
json.dump({'cues':cues,'bed':{'clip':ac['id'],'window_start_s':i0/SR,'window_rms':r0,'method':'quietest 2 s window, tiled, 30 ms crossfades'},'knock':{'clip':ac['id'],'at_s':1.07,'len_s':0.30},
           'min_100ms_rms':minrms,'ffprobe':json.loads(pr),'bytes':os.path.getsize(os.path.join(CELL,'clip.mp4'))},open(os.path.join(CELL,'sound.json'),'w'),indent=1)
print('audit',G['audit'],'min rms',minrms,'bytes',os.path.getsize(os.path.join(CELL,'clip.mp4')),len(cues),'cues')
