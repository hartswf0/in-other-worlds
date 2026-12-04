"""S099 Open Work Instrument: typed records that keep three things apart."""
INVARIANTS=[  # author-defined; nobody in the footage can change them
 {'id':'INV-wall','what':'one green paper flat, wall.py seed 4, colour (26,66,56) sampled from the plate'},
 {'id':'INV-panel','what':'the panel is 280 wall px wide (wall.py PANEL), cut from the same sheet'},
 {'id':'INV-track','what':'the panel moves in x only, between rest and stop'},
 {'id':'INV-ring','what':'plan view ring from ref/geometry.json: outer 178x172, inner 143x165, equator band 23/178 high'},
 {'id':'INV-scale','what':'ONE constant K: screen px per source px, the same constant that places the boy; the panel has no gain of its own'},
 {'id':'INV-mirror','what':'the source is shown left-right mirrored (inside camera); see amendments'},
 {'id':'INV-edit','what':'the cut points between wide, close and plan'}]
OPEN_PARAMETERS=[
 {'id':'OP-travel','what':'position of the panel on every frame','filled_by':'participant'},
 {'id':'OP-when','what':'the frame on which it starts, the frame it meets the stop, the rebound','filled_by':'participant'},
 {'id':'OP-street','what':'level of the street sound','filled_by':'participant (proportional to OP-travel)'}]
PARTICIPANT={'who':'the boy in Let Yourself Go (1940), clip 46874a7c','contribution':'streams/push1.json: travel of the real wall he moves, measured per frame','evidence':'measured'}
MODEL_INVENTION=[]   # none: no curve, no smoothing, no in-betweens are added to his travel
def ease(i0,i1,i,total):
    """THE CONTROL: an authored smoothstep from rest to stop over the same frames. Not used in the film."""
    if i<=i0: return 0.0
    if i>=i1: return total
    u=(i-i0)/float(i1-i0); return total*(u*u*(3-2*u))
