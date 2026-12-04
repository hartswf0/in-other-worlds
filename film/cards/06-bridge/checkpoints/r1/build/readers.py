"""readers.py (S273 recognition half, S274): makes the silent, textless frame runs for fresh readers from frames-film/ and frames-control/.
run A: the film up to the cut to the card, every 12th frame. run B: the control (first try holds). strip_haul: the haul shot alone, every 4th
frame (rendered frames are kept every 3rd, so every 3rd is used). strip_steps: the two steps on the same take frames, slack above taut.
No labels, no numbers, no type on any sheet. The editor does not answer the questions."""
import os, json, glob, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); RD = os.path.join(CARD, 'readers')
LOG = json.load(open(os.path.join(HERE, 'film_log.json'))); CL = json.load(open(os.path.join(HERE, 'control_log.json'))); SEG = {s['segment']: s for s in LOG['segments']}
def sheets(d, frames, name, cols=6, rows=6, s=300):
    ims = [cv2.resize(cv2.imread(os.path.join(CARD, d, '%04d.jpg' % f)), (s, s), interpolation=cv2.INTER_AREA) for f in frames]; out = []
    for i in range(0, len(ims), cols * rows):
        part = ims[i:i + cols * rows]; part += [np.full((s, s, 3), 255, np.uint8)] * (-len(part) % cols)
        g = np.vstack([np.hstack([cv2.copyMakeBorder(x, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for x in part[j:j + cols]]) for j in range(0, len(part), cols)])
        p = os.path.join(RD, '%s_%d.jpg' % (name, i // (cols * rows) + 1)) if len(ims) > cols * rows else os.path.join(RD, name + '.jpg'); cv2.imwrite(p, g, [cv2.IMWRITE_JPEG_QUALITY, 82]); out.append(os.path.relpath(p, CARD))
    return out
for f in glob.glob(os.path.join(RD, 'run_*.jpg')) + glob.glob(os.path.join(RD, 'strip_*.jpg')): os.remove(f)
card0 = SEG['card']['first_frame']; ccard = [s for s in CL['segments'] if s['segment'] == 'card'][0]['first_frame']
res = dict(run_A=sheets('frames-film', list(range(0, card0, 12)), 'run_A'), run_B=sheets('frames-control', list(range(0, ccard, 12)), 'run_B'),
           strip_haul=sheets('frames-film', list(range(SEG['M']['first_frame'], SEG['M']['first_frame'] + SEG['M']['n_frames'], 3)), 'strip_haul', cols=7, rows=5),
           strip_steps=sheets('frames-film', [SEG['step']['first_frame'] + t for t in range(63, 190, 18)] + [SEG['S2']['first_frame'] + t - 62 for t in range(63, 190, 18)], 'strip_steps', cols=8, rows=2))
json.dump(res, open(os.path.join(RD, 'sheets.json'), 'w'), indent=1); print(res)
