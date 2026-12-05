#!/usr/bin/env python3
"""ledger.py (card 10, repair r1). B54 Provenance Graph + S183 Derivation Ledger + credits.json.
Graph: SRC (archive clip, hashed) -> CUT (one node per cut-out file actually exposed in the film: source frame, bbox, hand point, mask rule,
hash) -> SHOT (frames, camera keys, layer files, per-frame 2D transforms in build/frames.json) -> FILM; BAND (simulation log) and SOUND
(each foraged span) beside them. Every layer exposed in build/frames.json must resolve to a CUT node with a SRC parent, or the script fails.
usage: ledger.py   (after film.py)"""
import json, os, hashlib, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
SRCS = {
 'haul': dict(id='SRC-34d15d69', clip='34d15d69-16f4-51f9-8166-c99985c123cf', title='ANTARTICA, 1939 - 1941', year=1939, start=3948.14, end=3957.55,
              url='https://www.movingimagearchive.com/sources/antartica-1939-1941?clip=34d15d69-16f4-51f9-8166-c99985c123cf',
              license='Public domain (US government film). archive.org item gov.archives.arc.37262 (creator National Archives and Records Administration) carries the Public Domain mark; checked 2026-12-05 against archive.org metadata (structurally verified from metadata; not a legal opinion)',
              cut='cells/held-ring/build/cut_haul.py (cv2.grabCut, binary matte)'),
 'mark': dict(id='SRC-6022db06', clip='6022db06-27a3-55ab-a513-03d450c8e5d7', title='Surviving Forced Landings', year=2008, start=2377.21, end=2381.61,
              url='https://www.movingimagearchive.com/sources/surviving-forced-landings-f7b25485?clip=6022db06-27a3-55ab-a513-03d450c8e5d7',
              license='Public domain (US federal work, Federal Aviation Administration). archive.org item gov.faa.sun.2008.08040901 carries the Public Domain mark; checked 2026-12-05 against archive.org metadata (structurally verified from metadata; not a legal opinion)',
              cut='cells/drawn-trail/build (cv2 threshold + grabCut, binary matte), copied to cells/held-ring/layers/mark'),
 'child': dict(id='SRC-cd47717f', clip='cd47717f-5187-5c9f-a94b-4336c872ccf6', title='[Amateur films: Ivan Besse collection: Britton, South Dakota 1938-39] (Part I)', year=1938, start=90.324, end=95.462,
               url='https://www.movingimagearchive.com/sources/amateur-films-ivan-besse-collection-britton-south-dakota-1938-39-part-i-24dfd9e6?clip=cd47717f-5187-5c9f-a94b-4336c872ccf6',
               license='Public domain: archive.org item sIvanBes1938_2 (Prelinger home movies, creator Ivan Besse) carries the Public Domain mark, as re-checked by the rights reviewer on 2026-12-05 (archive.org metadata; not a legal opinion)',
               cut='cells/held-ring/build/cut.py (cv2.grabCut, binary matte)'),
 'halt': dict(id='SRC-814e3e9c', clip='814e3e9c-8cee-567f-a8b8-63531e36fd1b', title='Duck and Cover', year=1951, start=126.542, end=133.667,
              url='https://www.movingimagearchive.com/sources/duck-and-cover?clip=814e3e9c-8cee-567f-a8b8-63531e36fd1b',
              license='Public domain as generally held (US Federal Civil Defense Administration film; NARA record 38174). No licence statement at source: archive.org item 171-66 (FedFlix, creator National Archives, which dates it 1955) lists no licence URL; catalog.archives.gov and Wikimedia Commons could not be reached from this session. Not independently verified; not a legal opinion',
              cut='cells/held-ring/build/cut.py with the seeding rule of cells/four-sheets/build/cut.py (cv2.grabCut, binary matte)')}
SOUND_ONLY = dict(id='SRC-46874a7c', clip='46874a7c-ade8-50d9-bc08-229951262a4b', title='Let Yourself Go', year=1940, start=435.235, end=446.113,
                  url='https://www.movingimagearchive.com/sources/let-yourself-go-d27b607b?clip=46874a7c-ade8-50d9-bc08-229951262a4b',
                  license='Public domain: archive.org item LetYours1940 (Prelinger) carries the Public Domain mark, as re-checked by the rights reviewer on 2026-12-05 (archive.org metadata; not a legal opinion)')
WAVS = dict(haul='sources/held-ring/haul.wav', mark='sources/four-sheets/mark.wav', halt='sources/four-sheets/halt.wav', child='sources/four-sheets/door.wav')
WAVSRC = dict(haul='SRC-34d15d69', mark='SRC-6022db06', halt='SRC-814e3e9c', child='SRC-46874a7c')
USED_AS = dict(
 haul='Picture: holder W1, the largest. 32 cut-out drawings (source frames 176-194, 205-207, 211-221) of a climber hauling himself up a slope by one gloved hand; here his fist is on the handmade band. Exposed frame by frame: comes to his own piece of line (0-2.5 s), takes hold of the one line (12.7-14 s), heaves (24-26 s), is carried and tilted when the child lets go (31-33 s), lets go and sinks back (45.8-47.5 s). He climbs rock in the source; hauling a line is this film\'s fiction. Sound: clip track 0-2.5, 2.5-3.5, 3.6-5.8, 5.9-6.8, 6.9-8.4 s of the cut, each at his act, none reused.',
 mark='Picture: holder W2. Forearm and marker fist, source frames 6-50 cut by cell drawn-trail. On his own piece (4.75-6.75 s); carries the free end of the line round and joins it (15.5-19 s); lets go and retakes (42.7-44.5 s). He does not draw: the line exists before he takes it. Sound: clip track 0-2.0, 2.0-3.1, 3.2-3.6, 3.65-3.95, 3.95-4.4 s, none reused.',
 child='Picture only (the clip has no usable sound): holder W3, the smallest. Toddler with a raised palm, source frames 2-60. Palm on his piece (6.75-8.75 s); palm on the line; turns away and his palm comes off (30.3-31.5 s; reversed source order 60..25), comes back and puts it up again (34.3-35.3 s); pulls (48.4-49 s).',
 halt='Picture: holder W4. Policeman raising his arm, source frames 4-46 (on twos), flipped. Raises his palm to his piece (2.5-4.75 s); holds; leans in on the line (39.3-41 s). Sound: clip track 0-2.25, 2.3-2.95, 3.0-3.6, 3.7-5.2 s, none reused.')

def main():
    FR = json.load(open(f'{HERE}/frames.json')); LOG = json.load(open(f'{HERE}/film_log.json'))
    cut = json.load(open(f'{CARD}/cells/held-ring/layers/cutouts.json')); rec = {w: {d['frame']: d for d in cut[w]} for w in cut}
    nodes = []; used = {}
    for f in FR:
        for l in f['layers']: used.setdefault(l['w'], set()).add(l['drawing'])
    for w, s in SRCS.items():
        p = CLIPS + s['clip'] + '.mp4'
        nodes.append(dict(id=s['id'], type='source clip', title=s['title'], year=s['year'], source_url=s['url'], clip_start=s['start'], clip_end=s['end'], local_path=p, sha256_16=sha(p) if os.path.exists(p) else None, license=s['license'], parents=[]))
    p = CLIPS + SOUND_ONLY['clip'] + '.mp4'
    nodes.append(dict(id=SOUND_ONLY['id'], type='source clip (sound only)', title=SOUND_ONLY['title'], year=SOUND_ONLY['year'], source_url=SOUND_ONLY['url'], local_path=p, sha256_16=sha(p) if os.path.exists(p) else None, license=SOUND_ONLY['license'], parents=[]))
    for w, ds in used.items():
        for d in sorted(ds):
            r = rec[w][d]; fp = f'cells/held-ring/layers/{w}/{d:04d}.png'
            nodes.append(dict(id=f'CUT-{w}-{d:04d}', type='cut-out', file=fp, sha256_16=sha(os.path.join(CARD, fp)), source_frame=d, bbox_in_source=r['bbox'], hand_point=r.get('hand'),
                              operation=SRCS[w]['cut'], mask='alpha channel of the file; binary; no SAM model; no alpha-matting solve', parents=[SRCS[w]['id']]))
    nodes.append(dict(id='BAND', type='handmade simulation log', file='build/band_log.npz', sha256_16=sha(f'{HERE}/band_log.npz'), operation='build/band.py on build/stage_c.py (cell held-ring stage.py, copied)',
                      stage_sha256=LOG['sim']['stage_sha256'], schedule=LOG['sim']['schedule'], parents=[]))
    for wd in set(e['world'] for e in LOG['sound']['foraged']):
        nodes.append(dict(id=f'WAV-{wd}', type='decoded clip audio', file=WAVS[wd], sha256_16=sha(os.path.join(CARD, WAVS[wd])), operation='ffmpeg decode of the source clip, mono 48 kHz (by the cell that made it)', parents=[WAVSRC[wd]]))
    nodes.append(dict(id='SOUND', type='sound track', operation='build/film.py sound(): foraged spans at each act + handmade band pitches, strikes, paper tone; K: four arc pitches', spans=LOG['sound']['foraged'],
                      parents=sorted({f'WAV-{e["world"]}' for e in LOG['sound']['foraged']}) + ['BAND']))
    nodes.append(dict(id='SRC-plate', type='plate crop', file='ref/card.png', sha256_16=sha(f'{CARD}/ref/card.png'), note='plate V057 supplied to the project; maker and method not recorded', parents=[]))
    for sh in LOG['shots']:
        a, b = sh['film_frames']; par = sorted({f"CUT-{l['w']}-{l['drawing']:04d}" for f in FR[a:b] for l in f['layers']})
        if sh['id'] != 'K-card' and a >= 264: par.append('BAND')
        if sh['id'] == 'K-card': par = ['SRC-plate']
        nodes.append(dict(id='SHOT-' + sh['id'], type='shot', film_frames=[a, b], scale=sh['scale'], camera_keys=sh['keys'], per_frame='build/frames.json[%d:%d] (layer file, drawing, hand position, rotation, camera, frame hash)' % (a, b),
                          frames_sha16=hashlib.sha256(''.join(f.get('sha16', '') for f in FR[a:b]).encode()).hexdigest()[:16], parents=par))
    nodes.append(dict(id='FILM', type='film', file='film.mp4', sha256_16=sha(f'{CARD}/film.mp4'), parents=[n['id'] for n in nodes if n['type'] == 'shot'] + ['SOUND']))
    ids = {n['id'] for n in nodes}; broken = [(n['id'], p) for n in nodes for p in n['parents'] if p not in ids]
    usedp = {p for n in nodes for p in n['parents']}; orphan = [n['id'] for n in nodes if n['id'] not in usedp and n['id'] != 'FILM']
    assert not broken, broken
    json.dump(dict(scion='B54 Provenance Graph / S183 Derivation Ledger (film level, repair r1)', evidence='hashes structurally verified at build; rights as stated per source, not a clearance',
                   segmentation='B29 GrabCut (cv2.grabCut) for every cut-out; B30 SAM 2 not installed, not used; B31 alpha matting not run: every matte is binary',
                   broken_parent_links=broken, nodes_nothing_depends_on=orphan, counts=dict(nodes=len(nodes), cutouts=sum(1 for n in nodes if n['type'] == 'cut-out')),
                   rebuild='python3 build/rebuild_shot.py <shot id>: re-renders from build/frames.json + band_log.npz + the cut-out files and compares frame hashes', nodes=nodes), open(f'{CARD}/ledger.json', 'w'), indent=1)
    credits = []
    for w, s in SRCS.items():
        credits.append(dict(title=f"{s['title']} ({s['year']})", author='via movingimagearchive.com', license=s['license'], source_url=s['url'], start=s['start'], end=s['end'], used_as=USED_AS[w]))
    credits.append(dict(title=f"{SOUND_ONLY['title']} ({SOUND_ONLY['year']})", author='via movingimagearchive.com', license=SOUND_ONLY['license'], source_url=SOUND_ONLY['url'], start=SOUND_ONLY['start'], end=SOUND_ONLY['end'],
                        used_as="Sound only, for the child's world (his own clip is silent): decoded track 0-2.0, 2.0-2.6, 2.7-4.1, 4.2-5.7, 5.8-7.3 s at his acts, none reused. Whether any stretch carries speech is unknown (not listened to)."))
    credits.append(dict(title='In Other Worlds sign plate V057, card 10 (crop ref/card.png)', author='supplied to the project; maker and method not recorded', license='project material', source_url='field-atlas/media/V057.webp', start=None, end=None,
                        used_as='the three lines of type in the last shot, lifted as ink coverage and laid at the same positions; ring and disc geometry and colours measured from it'))
    json.dump(credits, open(f'{CARD}/credits.json', 'w'), indent=1)
    print('nodes', len(nodes), 'broken', broken, 'orphans', orphan)

if __name__ == '__main__': main()
