"""S099 Open Work Instrument: typed records that keep three things apart."""
INVARIANTS=[  # author-defined; nobody in the footage can change them
 {'id':'INV-wall','what':'one green paper flat, wall.py seed 4, colour (26,66,56) sampled from the plate'},
 {'id':'INV-panel','what':'the panel is as wide as its track is long (126.6 source px, the real stop at f139), cut from the same sheet, fibre offset 37 wall px, 1.5 px cut each side, contact shadow on the standing wall only'},
 {'id':'INV-track','what':'the panel moves in x only, between rest and stop'},
 {'id':'INV-ring','what':'plan view ring from ref/geometry.json: outer 178x172, inner 143x165, equator band 23/178 high'},
 {'id':'INV-scale','what':'ONE constant K: screen px per source px, the same constant that places the boy; the panel has no gain of its own'},
 {'id':'INV-mirror','what':'the source is shown left-right mirrored (inside camera); see amendments'},
 {'id':'INV-edit','what':'the cut points: med f70-87, wide f80-112, plan f100-113, med2 f106-134 (cuts overlap in time by 4 to 13 source frames)'}]
OPEN_PARAMETERS=[
 {'id':'OP-travel','what':'position of the panel on every frame','filled_by':'participant'},
 {'id':'OP-when','what':'the frame on which it starts, the frame it meets the stop, the rebound','filled_by':'participant'},
 {'id':'OP-street','what':'level of the street sound','filled_by':'participant (proportional to OP-travel)'}]
PARTICIPANT={'who':'the boy in Let Yourself Go (1940), clip 46874a7c','contribution':'streams/push1.json: travel of the real wall he moves, measured per frame','evidence':'measured'}
def model_invention(S,shown):
    """r1: what in the panel's position is NOT the boy's measured travel. r0 said 'none', which was false."""
    how={f['src_frame']:f.get('how') for f in S['frames']}
    return [
     {'id':'MI-interp','what':'linear interpolation between the neighbouring measured edge positions on frames where no edge ridge was found (telecine-blended fields)','frames_in_stream':S.get('interpolated_frames',[]),'frames_shown_in_film':sorted({f for f in shown if how.get(f)=='interp'})},
     {'id':'MI-prescale','what':'before the edge enters the source frame (f56-73) travel is grain-registration displacement times an authored constant g=%.3f chosen so that it meets the first directly measured edge; the scale of that part is uncertain (unknown, perhaps 30%% low)'%S.get('g',0),'frames_shown_in_film':sorted({f for f in shown if how.get(f)=='A_rescaled'})},
     {'id':'MI-rest','what':'the rest position of the edge (%.1f source px) is off-frame in the source and is extrapolated'%S['rest_edge_src_px']},
     {'id':'MI-none-else','what':'no smoothing, easing or in-betweening is applied to the measured frames'}]
MODEL_INVENTION=None   # see model_invention()
def ease(i0,i1,i,total):
    """THE CONTROL: an authored smoothstep from rest to stop over the same frames. Not used in the film."""
    if i<=i0: return 0.0
    if i>=i1: return total
    u=(i-i0)/float(i1-i0); return total*(u*u*(3-2*u))
