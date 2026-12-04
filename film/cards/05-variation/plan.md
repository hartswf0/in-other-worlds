# Plan — card 05, The Variation: "The same world, otherwise."

Director, 2026-12-04. Read `reading.md` first. `plan.json` is the frozen bar; this file explains it.
`stage.py` is the shared stage contract (disc, rings, colours, global frame numbers) and is frozen with the bar.

## Thesis

A man climbs a mast and dives into a small round tank. That is the world: one mast, one body, one disc that never moves.
The film does the dive again from the same beginning, and each time one thing is otherwise: how he lets go; whose body
does it; how many do it at once; which way time runs. Only one body is ever filled. Every other version is kept as an
open green edge with bare paper inside, and each dive that reaches the disc sends one empty ring out of it. One dive
misses and sends none. Four rings and the disc are what is left: the card.

## Own style (not the disc-and-cutout tableau of 01 and 02)

**One plate, one filled body.** The look is the sequence photographed on a single plate, rebuilt in cut paper: a cream
paper field; one photographic cut-out body in its own greys; behind it the earlier positions and earlier versions of the
same body as open dark-green contours, heaviest on the trailing side and thinning to nothing on the leading side, exactly
as the card draws its discs. The motion comes from the cast: turn states (39), a decoded pose path (38, 14), slot
recombination (S064), a phased chorus (6, S102), reversal by re-blocking (17, S231). Shot scale changes inside every
cell: wide (whole stage) and close (the stage scaled so the body is at least a third of the frame).

Sampled from the card (`ref/geometry.json`): paper (251,244,232), ring paper (250,241,222), green-black (23,32,22),
ochre (191,137,40). No black shape, no red: this card carries neither. No shadow, glow, grain or vignette. Hard cuts only.
Type only in the last 1.5 s, cut from the card crop.

## Footage the plan rests on (looked at: contact sheets of all 405 clips, dense strips of the chosen ones)

| use | clip | what is in it (frames at source fps) |
|---|---|---|
| the diver, the mast, the splash, the attendant | `55c605ed` Century of Progress Exposition: Wings of a Century, 1933, 320x240, 29.7 s, silent | climb on the ladder (150-265); at the mast head (270-300); swan dive, body turning from upright to flat to head-down, dark on bright sky (300-480); round tank, tall white splash (515-700); attendant standing with his back to us, large (500-890); three spectators in white hats |
| other bodies | `652e9a2d` Industry on Parade: Sylacauga Saga, 320x240, 6.6 s, has sound | three boys, three different dives from the same plank into the same pool: a long flat dive (0-54), a crouch-and-spring low dive (72-117), a high pike (141-180); swimmers; splashes |
| sound candidates (foraged) | `652e9a2d` pool track; `68ae3c9e` Legacy for Wings (rain on a pond, "sound"); `965fd226` Muscatatuck (rain on pond, music under it); `b8637147` Small Steps...Giant Strides (shore) | measure before use: spectrogram, speech-band energy; reject narration and music |

Known limit: both picture sources are 320x240 and the bodies are 40-60 px. Close shots enlarge them 6-8 times. They will be
soft. They must still be unmistakable as a diving body; if a close does not read in the silent strip test it is recut,
not sharpened. Faces are not available at readable size; hands and backs are (the attendant).

## The defining beat

About 0:17, cell 2. Hard cut to the first wide frame of the film, the same frames again. The run-1 dive is still on the
paper as a line of empty green outlines from the mast head down into the disc. He lets go with less push. The filled body
peels off its own outlines, a sliver at first, then wholly, drops inside their curve, passes the left edge of the disc and
goes off the bottom of the paper. No splash. No ring. The attendant is still facing the tank.

## Timed shot list (24 fps; global frames in brackets)

| time | cell | seen | heard | material |
|---|---|---|---|---|
| 0:00-0:13 [0-312] | 1 as-it-was | Close: the man on the ladder, climbing, a third of the frame. Wide: mast at left, ochre disc at right, he stands at the mast head, leaves, turns in the air through upright, flat, head-down; every sixth pose stays behind as an open green outline. Close on the disc: he goes in behind its edge, a white splash stands up from it, the attendant beside it. Ring 1 slips out from behind the disc [240]. | Pool ambience bed (foraged, if it measures clean); rung ticks; a wind tone that rises with fall speed; splash | diver, mast, splash, attendant FORAGED (55c605ed), cut by threshold + cv2.grabCut; outlines, disc, ring, wind tone, ticks HANDMADE |
| 0:13-0:25 [312-600] | 2 let-go | Hard cut to frame 0's wide framing; 24 or more frames equal to run 1. Close at the mast head: the body still on the mast as the first old outline is already off it. Wide: the new arc inside the old one; he misses the disc and leaves by the bottom edge. Close on the disc: nothing; the attendant waits. | The same bed, the same ticks; the wind tone falls past where the splash was and stops at the paper edge; bed continues | same sources; arc recomputed (HANDMADE ballistics), poses FORAGED and chosen by dynamic programming |
| 0:25-0:37 [600-888] | 3 other-bodies | A plank low on the mast. Three boys queue; one balks (springs and comes back). Then one dive made of parts: one boy's run-up, another's flight, the third's entry, joined where their poses meet. Close on the flight. He goes into the same disc. Ring 2 [840]. | Foraged pool sound from the boys' clip at their own splashes if clean; plank knocks | boys FORAGED (652e9a2d); plank, disc, rings HANDMADE |
| 0:37-0:49 [888-1176] | 4 chorus | The dive repeated as a field of open outlines, twelve to twenty, phased; one body filled. Two groups run at 3:2: they close, cross, and meet again. Along the row the outlines tilt and scatter by a seeded field, and after the one that carries the short arc the later ones follow it. Close on the crossing. At the reunion all outlines fall into one body and it enters the disc. Ring 3 [1128]. | One sine partial per outline, 3:2, beating at the crossing and in tune at the reunion; bed | outlines HANDMADE from FORAGED mattes; the one filled body FORAGED; tones HANDMADE |
| 0:49-0:59 [1176-1416] | 5 world-otherwise | The act untouched, the world remade. Ordering: the splash folds shut, he rises feet first out of the disc and flies back up through his own outlines to the mast head. He stands. Then forward once more, the last dive, close on the entry. Ring 4 [1380]. Mast and outlines leave by hard cut. | Splash and wind reversed (real reversal of the same handmade/foraged sound), then forward | all from the cell-1 kit, re-blocked; no new assets |
| 0:59-1:04 [1416-1536] | ending (editor) | Wide. Only the disc and four parked rings. The rings travel out to the card's measured places, on twos [1416-1476]. Hold. Hard cut: the card's own type comes on [1500]. | Bed thinning to the pond alone; last low tone; no silence before the final frame | rings, disc HANDMADE; type FORAGED from the card crop |

## The swarm of swarms

Five cells, five different operations. Each delivers `cells/<name>/scene.mp4` plus trace, proof, ledger, notes.

1. **as-it-was** — Bolas 39 Multiview Turn Lab, S003 Performance Remanifestation, S096 Exercises in Media.
   One authoritative execution and its turn atlas. Everything later is checked against this trace.
2. **let-go** — S270 Counterfactual Deed Switch, S218 Clinamen Experiment Engine, Bolas 38 Dynamic Pose Selection.
   Branch from an identical prefix at one deed; a bounded deviation; consequences recomputed; flight decoded from at most
   ten real poses.
3. **other-bodies** — S064 Sonnet Possibility Engine, S065 Reasoned Recombination Lab, Bolas 14 Pose2Pose.
   The dive as four slots filled from three boys; exact count; reasoned choice against matched random draws; the
   high-diver's action transferred onto the boys' pose bank.
4. **chorus** — Bolas 6 Whitney Harmonic Motion, S102 Order Disorder Grammar, S129 Database Cinema Runtime.
   Repetition, phase and a seeded disorder field over a corpus of poses, with a replayable selection trace.
5. **world-otherwise** — Bolas 17 South Park Repeatable Grammar, S231 World Version Foundry, S233 Variant Constellation
   Workshop. The same act under named world operations, made only by re-blocking the kit.

Montage editor — Bolas 27 Remotion (the film as a typed manifest rendered deterministically) with the backbone
(29, 31, 54; S183, S215, S273, S274, S198; 30 SAM 2 is not installed and is replaced by GrabCut/cv2, said so in the ledger).

## Tests before assembly

- Each cause as a silent, textless strip (12 frames across the act): does a stranger say "he let go differently", "he
  missed", "that dive is made of different boys", "he is going back up"?
- The stage contract: disc pixels identical in every wide frame; ring interiors and disc contain no photographic pixel.
- No loop under 24 distinct frames; at least two shot scales per cell; no interval of digital silence.
