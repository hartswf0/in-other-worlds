"""Write proof.md from records/proofs.json (numbers are not typed by hand)."""
import json,os
from common import *
P=json.load(open(os.path.join(CELL,'records','proofs.json'))); S=json.load(open(os.path.join(CELL,'streams','push1.json')))
M=json.load(open(os.path.join(CELL,'records','per_frame.json')))['measured']
h=P['B11_hand_edge']; s9=P['S099']; s2=P['S203']; t=P['B11_trim']; c=P['B11_tracking_check']
grip_bad=[(m['src_frame'],None if m['hand_to_edge_px'] is None else round(m['hand_to_edge_px'])) for m in M if m['src_frame']>=88 and (m['hand_to_edge_px'] is None or m['hand_to_edge_px']>6)]
out=f"""# Cell c3-slide: proof

Maker's record, 4 December 2026. Nobody here can play the clip in real time with sound; everything below is measured from files or judged from still frames, and labelled. Critic and blind reader are run separately and have not reported.

Clip: `clip.mp4`, 960x960, 24 fps, H.264 + AAC, 132 frames (5.5 s). Rebuild: `python3 build/track.py && python3 build/matte.py && python3 build/render.py && python3 build/prove.py && python3 build/finish.py && python3 build/mkproof.py`.

## B11 Video Puppetry Tabletop

What was done that is this SCION. Its primitives are kept as separate things: source video (Let Yourself Go, 1940), a paper cut-out (the green panel), per-piece masks (boy, hands and forearms, panel, standing wall), a tracked transform (`streams/push1.json`), hand occlusion (hands composited last), a background stage (paper), and a recorded performance that can be edited. The "puppeteer" is the boy in the footage and the "puppet" is the real wall he moves; the paper panel is driven by the wall's measured motion. The tracker never looks at the boy: it works in rows 6-44 of the frame, above his head.

| test | result | evidence |
|---|---|---|
| Tracking, two independent methods (grain registration A, bright trailing edge B) on frames {c['frames_with_B'][0]}-{c['frames_with_B'][1]} | median disagreement {c['A_minus_B_px']['median_abs']:.2f} source px, worst {c['A_minus_B_px']['max_abs']:.1f} px (at the frames where the edge is just entering the picture); reading at rest (f0-48) wanders up to {c['rest_noise_px_f0_48']['max_abs']:.1f} px | measured |
| Panel edge within 6 px of his hands, whole slide (f56-112) | **NOT MET as written**: {h['slide_frames_56_112']['within_6px']} of {h['slide_frames_56_112']['n']} frames. In f56-87 his hands are not on the trailing edge at all: he pulls the leading edge, then the panel passes behind him with a palm on its face (see amendments, item 2) | measured |
| Same, frames where he grips the trailing edge (f88-125) | {h['grip_frames_88_125']['within_6px']} of {h['grip_frames_88_125']['n']} frames within 6 screen px. Frames outside: {grip_bad} (frame, px; None = the hand matte is empty on that frame). On those frames the hand matte is short of the fingers, the panel is where the real edge is | measured |
| Same, authored-curve control | {h['control_ease_grip_frames']['frames_over_6px']} slide frames over 6 px | measured |
| Identity survives overlap | on {P['B11_identity']['hands_over_panel_frames']} frames the hand matte overlaps the panel; the fraction of those pixels that are his and not green is {P['B11_identity']['min_fraction_of_hand_pixels_not_green']:.2f} at worst. This is true by layer order; it shows the order is never swapped, nothing more | measured |
| No part of the original room remains | **NOT MET.** Outside the boy's matte every pixel is a hand-made layer. Inside the traced line some room survives: a sliver of wall beside the trunk and between the legs on several frames, a patch of floor round the shoes in f52-70, blocky matte edges in the close shot | perceptually judged from frames |
| Trim without re-tracking | `streams/push1_trim20.json` is `push1.json` with 20 frame records deleted (f106-125). `render.py` made `records/trim20.mp4` from it: {t['frames_before']} frames became {t['frames_after']}; the kept frames are byte-identical PNGs ({t['kept_frames_identical']}); track.py was not run | structurally verified |
| Preview latency, capture hardware | not enacted: there is no tabletop, camera or live puppeteer | unknown |

## S203 Reconfigurable Activity Palace

What was done. `build/palace.py` holds typed records: modules (flat, panel_R, panel_L, track, stop), connections, the activity request (knock AND show of hands), seven written constraints, and a function that names the configuration of any state. `render.py` submits every frame's panel position to the model before drawing it and stops if the model refuses. `records/palace.json` has the full enumeration.

| test | result | evidence |
|---|---|---|
| Every rendered frame is in the permitted set | {s2['frames_checked']} frames over four renders; configurations seen: {', '.join(s2['configs_seen'])}; all permitted: {s2['all_permitted']} | structurally verified |
| Forbidden: panel slid before being cut free | {s2['forbidden_tests']['slide_before_cut_free']} | structurally verified |
| Forbidden: cut free without knock and vote | {s2['forbidden_tests']['cut_without_knock_and_vote']} | structurally verified |
| Forbidden: past the stop / off the track / left flank before right | {s2['forbidden_tests']['past_stop']}; {s2['forbidden_tests']['off_track']}; {s2['forbidden_tests']['left_before_right']} | structurally verified |
| Enumeration | {s2['enumerated']} combinations of request, cut state, panel positions and flat position; {s2['permitted']} permitted, named: {', '.join(s2['permitted_names'])} | structurally verified |

Not done: the knock and the vote are taken as given (cells 1 and 2 had not written `build/timeline.json`). The stop is not an independent fact about the paper wall: it is set to the largest travel the real wall reached, so "cannot pass its stop" is true of this render by construction. The model and the renderer were written by one maker, which is the correlated blind spot the instruction warns of. No archival drawing of the Fun Palace was read.

## S099 Open Work Instrument

What was done. `build/openwork.py` and `records/openwork.json` keep three typed lists apart: author's invariants (wall, green, panel width, track, ring geometry, the one scale constant K = 3.4, the mirror, the cut points), the participant's contribution (the travel of the real wall the boy moves, per frame, including when it starts, when it meets the stop and its rebound), and model invention (empty: no smoothing, no in-betweens). The street sound's level is the travel divided by the stop. One control realisation replaces his travel with an authored smoothstep over the same frames.

| test | result | evidence |
|---|---|---|
| Opening width per frame = travel x one constant | width counted in paper-coloured pixels on rows 100-140 of each wide frame against stream travel: r = {s9['opening_width_vs_travel']['pearson_r']:.5f}; fitted constant {s9['opening_width_vs_travel']['fitted_constant_px_per_src_px']:.3f} against K = 3.4; worst residual {s9['opening_width_vs_travel']['max_abs_residual_px']:.1f} px | measured |
| Control differs measurably | RMS difference in opening width {s9['control_vs_measured']['rms_width_difference_px']:.1f} px, largest {s9['control_vs_measured']['max_width_difference_px']:.0f} px at f{s9['control_vs_measured']['frame_of_max']}; the measured run has the rebound at the stop ({s9['control_vs_measured']['measured_has_rebound']}), the control has none ({s9['control_vs_measured']['control_has_rebound']}) | measured |
| Opening empty | non-paper pixels in the opening, away from the boy: {s9['opening_nonpaper_frac_max']:.4f} at worst | measured |
| Opening a third of the frame | final width {s9['final_opening_width_px']:.0f} px = {100*s9['final_opening_fraction_of_frame_width']:.1f}% of frame width, full wall height (wide shot); wider in the close shot | measured |
| Fresh critic says which run looks pushed by the boy | NOT DONE by the maker. The pair is ready and unlabelled: `records/silent_A.mp4`, `records/silent_B.mp4`, key in `records/ab_key.json` | unknown |

Not done: no edition of The Open Work was compared.

## Perceptual bar

Judged from the contact sheet and frames only: a boy in a striped jersey, about 590 px tall, stands against a green wall; a slot of bare paper opens at the left from top to bottom and grows; in the close shot his fist is on the green edge with paper beside it; in the last shot both hands are on the edge and the opening is 39% of the width. Whether a stranger says "a boy slides a piece of the green wall aside" is for the blind reader: unknown.

## What failed or is weak

- The matte. 320x240 source enlarged 3.4 and 5.6 times; grey arms and socks against a grey wall. Edges are soft and in places blocky; room slivers remain; on a few frames the fingers are cut short.
- The first 1.4 s (f56-87): his hand is not at the opening. The opening starts at the far (left) end of the panel while he pulls the near end. This is what the real wall did, but the cause reads less directly than in f88-125.
- The panel slides in front of green wall, so it is seen mostly by its edge, its moving fibre and a thin shadow.
- Length 5.5 s, not 11 s. The plan cut replays the stream instead of continuing it.
- Sound: sync track at 0.8 speed (pitch lowered with it). What the track contains (wall rumble, music, a voice) was not listened to: unknown. The street clip is 3.2 s, repeated with cross-fades.
- The rest position of the panel edge is off-frame in the source and is an extrapolation.
- Rights are the archive's own listing, not checked.
"""
open(os.path.join(CELL,'proof.md'),'w').write(out); print('ok')
