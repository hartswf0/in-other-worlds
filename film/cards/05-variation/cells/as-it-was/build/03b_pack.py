"""Keep only the cut-outs the trace/kit use; store them as 2-channel (grey+alpha) PNG to keep the committed folder small. Run after 03_kit.py."""
from common import *
from PIL import Image
import glob
tr = json.load(open(os.path.join(CELL, 'trace.json')))['entries']; kit = json.load(open(os.path.join(CELL, 'kit.json')))
keep = set(t['sprite'] for t in tr) | set(t['ladder_sprite'] for t in tr if 'ladder_sprite' in t) | set(a['sprite'] for a in kit['attendant']['frames']) | {kit['mast']['top'], kit['mast']['shaft']}
n = d = 0
for p in glob.glob(os.path.join(LAY, '**', '*.png'), recursive=True):
    rel = os.path.relpath(p, CELL)
    if rel not in keep: os.remove(p); d += 1; continue
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if im.ndim == 3 and im.shape[2] == 4: Image.fromarray(np.dstack([im[..., 0], im[..., 3]]), 'LA').save(p, optimize=True); n += 1
print('packed', n, 'removed', d)
