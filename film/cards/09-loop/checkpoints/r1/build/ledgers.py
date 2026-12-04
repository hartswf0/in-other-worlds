#!/usr/bin/env python3
"""Card 09, editor r1: brings the cell ledgers into line with what film.mp4 r1 contains (used_as texts, hashes, not_enacted lists).
Run before build/docs.py. Idempotent."""
import os, json, hashlib
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def J(p): return json.load(open(CARD + '/' + p))
def W(p, d): json.dump(d, open(CARD + '/' + p, 'w'), indent=1)
sha = lambda p: hashlib.sha256(open(CARD + '/' + p, 'rb').read()).hexdigest()
COMMON = ['no listening: every statement about sound is a measurement on samples or a construction', 'no viewing at speed: every statement about picture is from frames',
          'B30 SAM 2: no model installed; cv2.grabCut + alpha matte used instead']
# round
L = J('cells/round/ledger.json')
for f in L['foraged']:
    if f['id'].startswith('c3c494ef'): f['used_as'] = 'picture only: the hand-and-pencil cut-out (116 mattes), split into four rig attachments. Its sound track is NOT used (the archive index lists narration; not listened to).'
L['not_enacted'] = COMMON + list(L.get('not_run', [])) + ['Spine engine, skinning, atlas (B23): a JSON skeleton with a Python runtime instead', 'r1 of this cell was not seen by an independent critic before assembly']
W('cells/round/ledger.json', L)
# stuck
L = J('cells/stuck/ledger.json'); used = J('cells/stuck/layers/hammer/used.json')
for f in L['foraged']:
    if f['id'].startswith('b3ef2f32'):
        f['used_as'] = ['hammer hand cut-out, clip source frames %d-%d, %d distinct mattes on screen (layers/hammer; unused cuts moved to superseded/); every matte is mirrored left-right and tipped 15 degrees so the hand comes in from outside the ring; scale 1.9 in the medium shot, 3.0 in the close shot. The hand enters already raised (no descent at entry). Soft blow = real stroke, source frames 281-283, shown on twos; hard blow = the next real stroke, source frames 291-298, shown forward on ones.' % (min(used), max(used), len(used)),
                        'sound: NOT USED.']
    if f['id'].startswith('e3bb83b5'):
        f['used_as'] = ['sound bed for the whole cell: clip 5.0-6.5 s played forward and backward alternately, raised to about -29 dBFS. Chosen because it measures as noise-like (no voiced frames found by the cell check); not listened to.', 'after the escape: clip 4.6 s onward, upper band only (above 900 Hz), level following the nib speed']
L['not_done'] = [x for x in L['not_done'] if 'run backwards' not in x]
L['r2_editor'] = ['rerun on the present state/line.json (IndexError at line 53 fixed by clamping the index): the ring under the needle is cell 1 ink as it now stands',
                  'shots: wide two laps (311-404), medium, hand enters and raises (405-451), ONE locked close framing for both blows (452-569), whole sheet (570-599)',
                  'exactly two blows: the entry no longer descends; soft blow at film 474 (arm hops and settles, kink tick returns at film 503), hard blow at film 550',
                  'after the hard blow the camera stays where it was, so the needle is seen to travel; its run-out is replayed from runout_frozen.json (the 50 samples cells 3 and 4 were built on)',
                  'the needle lays no new ink on the ring (r1 added up to 19 px that later cells never drew); the S015 ink output remains a logged number only',
                  'theta_c stays 17.75 (frozen). Re-derived on this ring: 17.37. The exit heading is 11.5 degrees off the first pass, under theta_c: the exit is decided by the blow angle (45.97) and by the wall, not by that angle. Stated in state/capture.json and build/film_measures.json.',
                  'proof.md and sheet.jpg were NOT regenerated for r2; register.json, instrument.json, b47.json, checks and state files were (the render writes them)']
L['not_enacted'] = COMMON + ['B47: no phonemes or visemes; audio events and gesture accents only', 'S128: no wall-clock alignment; one record revolution, weakly measured (autocorrelation 0.20)', 'S015: no live performer',
                             'fresh-viewer silent reading of the two blows: not run for r2', 'proof.md not rewritten for r2']
W('cells/stuck/ledger.json', L)
# cross
L = J('cells/cross/ledger.json')
for f in L['foraged']:
    if f['id'].startswith('f1c85218'):
        f['used_as'] = 'picture only. Skate cut-out (clip frames 345-387, 43 mattes, with its trouser cuff as a separate layer): the first foot throughout, and, mirrored, the second foot (r2: one pair). The second 1922 boot and the hem (clip frames 250-331) are no longer on screen; only the crossed angle of the two blades in clip frame 290 (29.2 degrees, read off a gridded frame) and its sense are still taken from that footage as the change-of-foot angle.'
    if f['id'].startswith('e3bb83b5'):
        f['used_as'] = 'sound only: continuous bed, laid forward, backward, forward under the whole cell at about -29 dBFS RMS before the mix; the same stretch cell 2 uses. Measures as noise-like (voicing strength median 0.20, max 0.45); not listened to.'
L['files'] = {k: sha('cells/cross/' + k) for k in L['files']}
L['r2_editor'] = ['picture only; sim.py, params.json and line_cross.json are unchanged (sha256 of line_cross.json, handover_cross.json and the final mask verified equal before and after)',
                  'both returns to the junction are shown in one sheet-fixed framing (film 704-749 and 858-911, scale 0.8 about sheet point (1560, 1080)): the camera does not follow the boot',
                  'change of foot: the second foot is the same boot mirrored, comes down beside the line over 10 frames; the first lifts away over 17 frames; both are in frame together',
                  'hem no longer drawn; boot2 and hem layers moved to superseded/ (git-ignored)',
                  'clip.mp4 re-encoded at crf 27 to hold the folder size down',
                  'NOT regenerated for r2: proof.md, proof_numbers.json, sheet.jpg, pair_sheet.jpg, control_links_off.mp4 (they describe the r1 picture; the simulation numbers in them still hold)']
L['not_enacted'] = COMMON + ['every act is puppetry of standing 1922 boots: push, swing, descent, glide, lift are computed', 'S020 mapping B not run in this cell; plain-median pitch ratio 2.071 fails the 3 percent bar',
                             'stranger test of captured / crossed: not run for r2', 'no foraged blade sound']
W('cells/cross/ledger.json', L)
# mend
L = J('cells/mend/ledger.json')
L['r2_editor'] = ['NOT re-rendered in editor r1. Its ink inputs are unchanged: state/line.json, the 50 run-out samples of cells/stuck/line_stuck.json (identical to runout_frozen.json), cells/cross/line_cross.json and the cross final mask have the same content. cells/cross/clip.mp4 and the on-ring samples of line_stuck.json did change, so build/proof.py upstream check will stop until the cell is rerun.',
                  '16 rod mattes that never pass the on-screen filter moved to superseded/ (git-ignored)']
L['not_enacted'] = COMMON + ['S206: probe only; the finding is negative (externally maintained)', 'S162: no trained rule; two of seven damage cases fail', 'S111: no physical homeostat; simulated recovery about 24 times faster than the real thread',
                             'S015: this cell does not call the lamp mapping (lamp held at 1.0)', 'silent textless run to an outside reader: not run by the cell']
W('cells/mend/ledger.json', L)
print('cell ledgers updated')
