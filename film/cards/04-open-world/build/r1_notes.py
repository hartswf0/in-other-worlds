"""r1_notes.py -- adds the editor's repair-round record to proofs.json (run after proofs.py)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = os.path.join(ROOT, 'proofs.json'); P = json.load(open(p)); E = json.load(open(os.path.join(ROOT, 'build', 'edl.json')))
g = E['gate']['per_frame']; first = next((x['cell_frame'] for x in g if x['cut_px'] > 0), None)
halt = [x for x in g if 100 <= x['cell_frame'] < 130]
P['r1_repairs'] = {
 'evidence': 'structurally verified from build/edl.json and build/film.py; pictures judged from frames only; nothing watched or heard',
 'sides': 'plan collage shots P2 and X1 (map_frame): the knocker cut-out stands outside the right flank, the row cut-out inside the ring; each is one continuous camera move ending on the framing the next shot cuts to. Inside wide shots of cell 2 have green to the frame edge; outside shots keep paper round the flat. Mixed projection (upright figures on a plan) is declared.',
 'arms_and_cut': {'rule': E['gate']['rule'], 'gain_px_per_vote': E['gate']['gain_px_per_vote'], 'gain_is': 'authored (set so the cut completes)', 'first_cell_frame_with_cut': first,
   'cut_px_during_arms_down_shot_H3': sorted(set(x['cut_px'] for x in halt)), 'halt_holds': len(set(x['cut_px'] for x in halt)) == 1,
   'declared': 'H3 uses arms-down frames that precede the arms-up frames in the source; the fall of the arms is made by the cut order, not performed. The cell\'s own top-down slits were painted out and redrawn from y=640 upward. The cell\'s SHUT control and its measured counts are unchanged.'},
 'first_slide': 'cell 3 is used from the grip only (source f98 on: cell frames 36-50 and 65-93); the cell record gives edge within 6 px of the hand on 37 of 37 grip frames. The cell\'s plan insert is replaced by X2.',
 'outside_opening': 'shot O: the knocker\'s own frames (u171-205), the panel in front of him removed by a width = 280 px * travel(f)/travel(134) of stream push1, f100-134. He is not seen walking in: NOT BUILT (no footage of him walking was found that could be cut; a slid cut-out was refused).',
 'cell4': 'girls cut at cell frame 41 before the street block enters the matte; youth from cell frame 73 (hole frames dropped); toddler 126-153 in a 1.5x closer framing with the paper above his head restored (the post); threshold seam rows painted over. Residue that remains: dark slab at the youth\'s left, soft blob of the girls.',
 'walker': 'the overhead walker (r0 G4) is cut; no visitor is seen approaching in the plan view: NOT BUILT.',
 'sound': 'everything above 13.5 kHz removed (the constant tones near 15.7 and 16.5 kHz); 0.5 s fade under a 3 s end card. Content of every bed is unverified: nobody listened.',
 'not_done': ['fresh readers (S198, S273 reading tests): the editor has no means to call one; experiments.json holds the questions and falsifiers, outcome inconclusive', 'hand-traced clean-up of the knocker, boy and youth mattes', 'knocker walk-in', 'visitor approaching in plan', 'rights at source (archive site unreachable)']}
json.dump(P, open(p, 'w'), indent=1)
