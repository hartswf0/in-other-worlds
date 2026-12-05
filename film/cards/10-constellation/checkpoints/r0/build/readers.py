#!/usr/bin/env python3
"""readers.py (S198 Discriminating Experiment Engine, preparation only). Cuts silent, textless frame runs of the three causes (heave, let go,
return) and of the whole film from sources/editor/frames-film, for readers who have seen nothing else. No reader is run by this script and
none was run by the editor: there is no tool here to start a fresh reader. Output: frames-reader/*.jpg (git-ignored) and experiments.json."""
import cv2, numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); FR = f'{CARD}/sources/editor/frames-film'; OUT = f'{CARD}/frames-reader'; os.makedirs(OUT, exist_ok=True)
LOG = json.load(open(f'{HERE}/film_log.json')); sh = {s['id']: s['film_frames'] for s in LOG['shots']}
def strip(name, frames, cols=6, size=320):
    ims = [cv2.resize(cv2.imread(f'{FR}/{f:05d}.png'), (size, size), interpolation=cv2.INTER_AREA) for f in frames]; rows = -(-len(ims) // cols)
    sheet = np.full((rows * size, cols * size, 3), 128, np.uint8)
    for i, im in enumerate(ims): sheet[(i // cols) * size:(i // cols + 1) * size, (i % cols) * size:(i % cols + 1) * size] = im
    cv2.imwrite(f'{OUT}/{name}.jpg', sheet, [cv2.IMWRITE_JPEG_QUALITY, 85]); return dict(file=f'frames-reader/{name}.jpg', film_frames=[int(frames[0]), int(frames[-1])], n=len(frames), order='left to right, top to bottom')
runs = dict(heave=strip('cause_heave', list(range(sh['C-C'][0], sh['C-D'][1], 3))), let_go=strip('cause_let_go', list(range(sh['C-E'][0], sh['C-F'][1], 3))),
            ret=strip('cause_return', list(range(sh['C-G'][0], sh['C-H'][1], 3))), film=strip('film_every_12th', list(range(0, sh['K-card'][0], 12)), cols=10, size=192))
plan = json.load(open(f'{CARD}/plan.json'))
json.dump(dict(scion='S198 Discriminating Experiment Engine', status='PREPARED, NOT RUN. No fresh reader saw any frame: the editor has no means of starting one. Nothing below is a result.',
    hypotheses=dict(H1='readers say the separate groups hold one line and that one letting go moves the others (bar B1)', H0='readers describe a ring graphic with pictures beside it, changing shape on its own',
                    H6='asked who is in charge, readers name nobody or disagree (bar B6)', H6_rival='readers name the large coloured man at upper right'),
    discriminating_predictions=dict(cause_heave='under H1 a reader says the man pulls the line and the ring is drawn toward him; under H0 the reader reports the ring changing with no agent',
        cause_let_go='under H1: the child takes its hand off and the ring goes out of shape; under H0: the line moves away and the child is incidental',
        cause_return='under H1: the child puts its hand back and the ring becomes round'),
    pass_rule='B1 and B6 each need two of three fresh readers, unprompted, shown the film frames silent with no text; each cause run needs two of three',
    prepared_runs=runs, questions=plan['reader_questions'],
    editor_expectation_not_a_result='cause_let_go is the likeliest to read; cause_heave is doubtful (the climber grips rock in the footage and the ring changes little, 5 percent); B6 is at risk because the hauler is largest, coloured and acts first; the change of the first world from a row of men to a climber and back may be read as five groups'),
    open(f'{CARD}/experiments.json', 'w'), indent=1)
print(runs)
