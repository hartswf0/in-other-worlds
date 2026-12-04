"""S198 Discriminating Experiment, card 05. Contract written before any reader sees the strips; the reader trial itself is recorded as run or not run.
Builds the two silent, textless strips (same 12 scene frames from cell 2 and from the control in which run 2 repeats run 1) and a pixel discriminator."""
import os, json, hashlib, numpy as np
from PIL import Image
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = lambda r: os.path.join(CARD, r); os.makedirs(P('s198'), exist_ok=True)
IDX = [0, 24, 48, 72, 96, 120, 144, 168, 192, 216, 248, 287]
# r1: both strips are rendered here through ONE camera (wide), by the same engine and the same patched stage and kit as the film,
# so the only difference between X and Y is the push-off (0.45 against 1.00). This removes the framing confound declared in r0.
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import restage; restage.patch()
sys.path.insert(0, P('cells/let-go/build')); import engine as E
s_new = float(json.load(open(P('cells/let-go/sweep.json')))['chosen']); r1 = E.make_r1(); X = E.make_branch('r2', s_new); Y = E.make_branch('control-1.00', 1.0)
def strip(rev, name):
    sh = Image.new('RGB', (6 * 320, 2 * 320), 'white'); fr = []
    for i, j in enumerate(IDX):
        im, _ = E.render(rev, E.C0 + j, E.CAM_WIDE, E.G0 + j, history=[r1]); fr.append(im.astype(float))
        sh.paste(Image.fromarray(im).resize((320, 320), Image.LANCZOS), ((i % 6) * 320, (i // 6) * 320))
    sh.save(P(name), quality=85); return hashlib.sha256(open(P(name), 'rb').read()).hexdigest(), fr
(hx, fx), (hy, fy) = strip(X, 's198/strip_X.jpg'), strip(Y, 's198/strip_Y.jpg')
d = [dict(scene_frame=j, mean_abs_level_difference=round(float(np.abs(a - b).mean()), 3), pixels_differing_over_40=int((np.abs(a - b).max(2) > 40).sum())) for j, a, b in zip(IDX, fx, fy)]
json.dump(dict(scion='S198', written_before_trial=True,
  hypothesis='H1: a stranger given only silent frames can tell that in cell 2 the second dive starts as the first and ends otherwise.',
  rival='H0: the parting is only a logged number; from frames the second dive looks like a repeat of the first.',
  intervention='strip_X.jpg = 12 wide frames of the branch shown in cell 2 (push-off 0.45), rendered by the film\'s engine; strip_Y.jpg = the same 12 scene frames of the control in which the push-off scale is 1.00 (run 2 repeats run 1). Letters only; no reader is told which is which.',
  prediction='under H1 at least 3 of 4 blind readers say X and Y differ, name the place where they part (the mast head / just after the let-go) and say that one ends in the round shape and the other does not.',
  falsifier='fewer than 3 of 4 do so, or readers describe X as stacking, flicker or a drawing error rather than a body falling short.',
  control='strip_Y.jpg (push-off 1.00, same engine, same wide camera, same 12 clock frames)',
  declared_confound='r0 declared a framing confound (control wide-only against a film strip with closes). In r1 both strips are wide, so framing no longer differs; the strip X is therefore not the film as cut (the film holds the parting in a travelling close), and the body is small in these tiles.',
  strips=dict(X=dict(file='s198/strip_X.jpg', sha256=hx), Y=dict(file='s198/strip_Y.jpg', sha256=hy), scene_frames=IDX),
  reader_trial=dict(run=False, readers=0, verdict='inconclusive: not run',
     why='this editor has no tool for starting separate readers and built both strips, so is not blind; a reading by the editor would be the builder testing the builder.',
     related_evidence_not_this_trial='at checkpoint r0 two blind readers of the whole film (reported by the reviewer, not run by the editor) each placed the parting at about 16.2-16.6 s and said the first dive ended in the disc and the second did not. That is evidence for H1 from the film itself, without the control; it is not the X/Y trial.'),
  machine_discriminator=dict(evidence='measured', per_frame=d, note='frames 0 and 24 are equal or nearly so (same beginning); from frame 48 the strips differ; this shows the files differ, not that a person sees what the difference means'),
  editor_reading_not_blind=dict(evidence='perceptually judged from the two strips by the editor, who knows the answer',
     text='In X the dark body drops below the row of outlines after the mast-head close and ends low on the paper with a second trail; the disc keeps one crescent and there are no jets. In Y the body stays on the outlines, jets stand up at the disc and a second crescent appears. In X the falling body is small (about 30-40 px across in a 320 px tile) in the wide frames.')),
  open(P('s198/experiment.json'), 'w'), indent=1)
print([x['mean_abs_level_difference'] for x in d])
