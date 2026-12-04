# Cell CALL — proof (card 01, 0:26–0:40, WHO CROSSES)

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played this in
real time with sound. All numbers below are in `proof.json`, written by `build/04_tests.py`.
Version: repair r1 (the first version is kept as `clip-r0.mp4`; what changed is listed at the end).
Rerun: `python3 build/01_matte.py && python3 build/02_runtime.py && python3 build/03_render.py && python3 build/04_tests.py`.

## B48 State Machines — characters that can refuse
**What was done that is this SCION.** Three machines in `build/02_runtime.py` (`CHARTS`): child {watch, approach, touch,
look_back, refuse}; each woman {walk, slow, stop, cross, turn}. Every transition has a named guard and a priority; guards
read only declared world data (lens_open, goal, side, distance_to_edge, held, touching). Action windows: the women's
reaction latencies (3 and 5 poses), the refusal hold (4 poses), the light woman's wait for the other (5 poses, from her
company weight), the dark woman's step back (5 poses). No random source is imported. The frames are drawn from `trace.json`.
**Test and result.**
- No unreachable state and no absorbing state in any chart: pass (structurally verified, graph search).
- Sweep of the real runtime over 96 input schedules x 320 ticks (two profiles, lens opened/closed/late, 2–3 whistles):
  every state of every machine is entered; from every final world a further input leads to a change of state (0 dead-end
  worlds): pass (measured).
- 15 transitions occur in the film; each is in `trace.json` with its guard and priority and the values the guard read
  (`proof.json: B48.transitions_in_film`) (structurally verified).
- Refusal in the body, dark-dressed woman: she slows and stops on the guard `reached_own_stop_distance` (her stop_d is
  90 px, the light woman's 12 px; the guard read distance 89.9 px: she is NOT at the edge, she stops 90 px short of it).
  The two stand for five poses, 78 px apart. When the light woman goes, the dark woman steps back from the edge: five
  poses of her own walk frames in reverse order, 25 px back in all (`body_consequence` in `trace.json`; x 286 -> 261)
  (measured). On the second whistle her x and state are identical before and after (measured).
- Refusal in the body, child: on the second whistle four held poses, then the head turns to the camera with the hand
  still on the edge. Unchanged from r0.
- Whether these read as decisions: perceptually judged from frames, by the maker only. The step back is small (25 px on
  a 184 px figure) and her dress is dark on the black disc; she reads mainly by her pale scissor margin. Not certain.
**Failed / not done.** Five declared transitions never fired in the sweep (lens closing while someone is walking or
approaching): listed in `proof.json`, untested. No live player; circumstances change only through the input schedule
and the utility profile. Invariant named: lens holds no body pixel (measured). Artistic claim judged only from frames:
that the dark woman's stop reads as a decision rather than as the end of a move — unknown until an independent reader says.

## B25 Rive — typed inputs, nested clips, event trace
**What was done.** Inputs: trigger `whistle`, boolean `lens_open`, number `distance_to_edge` (per agent, measured from
the world every tick). Nested clips per state (child.watch / approach / reach / hold_touch / refuse_hold / turn_head /
look_hold; woman.stand / walk_cycle / walk_cycle@half / turn), one pose per tick, 12 ticks a second.
**Test and result.** A fresh process replaying the filmed schedule reproduces `trace.json` byte for byte (130,964
bytes, sha256 equal): pass (measured). The alternative schedule (lens shut at the first whistle, opened at tick 60,
whistles at 18, 72 and 140) gives a different trace, `trace_alt.json`: all three reject the first whistle because there is
no edge to come to, the child looks back first and approaches later; it ends with child = touch, the light woman walking
on, the dark woman standing, and a further input still changes state (no dead end): pass (measured).
**Not done.** Touch input, hit areas, mobile acceptance, operator page. The alternative schedule is traced, not filmed.
Clips now include `woman.step_back`.

## S153 Practice Based Drama — 'cross together'
**What was done.** Practice `cross_together`: roles proposer (light) and partner (dark); preconditions lens open, both
standing at the edge on the disc side; options cross_together / cross_alone / stay; utility = curiosity·novelty +
company·together + attachment·staying. `joint_action()` is the only place a joint action can be logged and it refuses
without every participant's consent.
**Test and result.**
- Profile 1 (filmed): dark prefers stay (0.9 over 0.7), declines; no joint action; conflict record kept; light, alone,
  chooses cross_alone (0.9 over 0.2) after waiting five poses; only light crosses: pass (measured).
- Profile 2 (only the dark woman's three weights changed): both consent, one joint action logged with both consents,
  both cross (`trace_profile2.json`): pass (measured).
- Across the 96-schedule sweep no joint action is logged without both consents; a forced call with one consent is
  refused and logged as refused: pass (measured).
**Filmed as a spare take (r1).** `otherwise-profile2.mp4`, 4.0 s (ticks 26-74 of `trace_profile2.json`): both women
arrive, both go into the lens, nobody steps back. 96 frames, 0 with a lens pixel off paper (measured). It is not inside
`clip.mp4`; whether the film uses it is the editor's decision. It starts mid-whistle (a hard cut into the sound).
**Not done.** Two agents, one practice; no 100x stress. The "proposal" has no gesture of its
own on screen: it is visible only as the light woman waiting beside the other before she goes.

## S097 Builder Language Game — one word, two interpreters
**What was done.** The word is 3.0 s of the Valley Town whistle (144,000 samples). Interpreter on the disc side: "come to
the edge" (needs an open lens and a hearer not yet at the edge). Interpreter on the ring side: "go on" (needs a standing
hearer). A hearer in the lens has no interpreter and hears nothing.
**Test and result.**
- Both soundings in `stems/whistle.wav` have the same sha256 as the word sent to both interpreters: pass (measured).
- First whistle: three accepted on the disc side, delta goal → edge. Second whistle: light woman, now on the ring side,
  accepted, delta goal → onward; child rejected ("already at the edge, hand on it") and dark woman rejected ("she has
  already come as near the edge as she will"), world hash identical before and after: pass (measured). Fork test, same agent and same word on each side: deltas differ: pass (measured).
- Scope of "unchanged": the hash covers all world data and machine states at the moment the interpreter handles the
  word. The child's look back is a later transition of the child's own machine on the guard `command_rejected`; it is
  the child's act, not an effect of the command.
**Not done.** One word, not a four-word game. No independent oracle.

## Stage (shared contract)
On the decoded `clip.mp4` (336 frames): in every frame every lens pixel (lens eroded 6 px to clear both 4 px lines) is
within 6 per channel of paper; 0 frames fail. Before encoding 0 body pixels are drawn in the lens; 199,582 matte pixels
fell in the lens over the cell and were withheld. The light woman is in the lens, undrawn, for ticks 40-75 (3.0 s; it
was 3.75 s in r0 because she now walks 8 px a pose). Ring interior: at most 3.4 % dark pixels, no mid-grey block over
6x6. 8 footsteps fall in the lens; 0 are synthesised. 960x960, 24 fps, H.264 + AAC, 14.0 s, 0.46 MB (all measured).

## Matte continuity (added in r1)
Child layer area between consecutive source frames drops by at most 4.7 %; between consecutive poses used in the film
by at most 6.9 %; pixels actually drawn on the stage by at most 6.3 % (limit 25 %): pass (measured). In r0 the same
measure fell by about 78 % at source frame 23. Women: worst drop 13.9 % (dark) and 15.8 % (light), reported, not gated.

## What r1 changed, against the critic's list
1. Child mattes: head and body are both kept by rule (r0 kept only what touched the head). Fixed (measured, and from frames).
2. Door scraps: the lit door is masked by hand-placed boxes at matte time. From frames: the blocks above the hand and
   beside the torso are gone in most poses. NOT fully clean: a thin sliver of door strip shows between head and raised
   hand for a few reach poses (about source frames 33-40), and a small pale nick sits at the back of the shoulder during
   the look back.
3. Women are 184 px tall (were 115), enter from the disc's left rim (the dark woman starts partly on the paper) and walk
   about 100 px; the child is lower and slightly smaller (x1.15). The dark woman's refusal has the step back.
4. The knocker is out of the clip by default (`--man` restores him).
5. Guard renamed; '58 px short' is gone: the distance is now 90 px and is what the guard reads.
6. Profile 2 filmed as a spare take.
Still weak: the women come from a 240-line source and are enlarged about 1.4-1.9x, so they are soft; pale slivers of
pavement remain at their feet and the contour's feet are boxy; the 'turn' of the light woman on the second whistle is a
4-pose hold then walking away smaller (they are filmed from behind in the source; no turn of the body exists in it).

## Backbone
B29 GrabCut: used for every matte, heavily seeded. B30 SAM 2: not installed, not used. B31 alpha matting: only a 1.2 px
softening of the matte edge; no matting solver was run. B54 / S183 / S215: `ledger.json` (sources with hashes, derivation
steps); S273: the stage tests above; S198 and S274 are the editor's and were not run here.
