import json, os, subprocess, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); tmp = sys.argv[1]; os.makedirs(tmp, exist_ok=True)
st = json.load(open(D + '/stills.json'))
subprocess.check_call(['node', D + '/render.js', 'stills', tmp] + [str(t) for _, t in st])
for k, t in st:
    im = Image.open('%s/t%s.jpg' % (tmp, ('%.2f' % t).rjust(6, '0'))); im.resize((480, 480), Image.LANCZOS).save('%s/../stills/%s.jpg' % (D, k), quality=84)
    if k == 'c02': im.save(D + '/../stills/poster.jpg', quality=86)
print(len(st), 'stills')
