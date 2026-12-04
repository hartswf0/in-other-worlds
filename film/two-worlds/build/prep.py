"""Cut the film's assets out of the twenty reference crops.

usage: python3 prep.py <dir holding r01.png .. r20.png> <film dir>

Every number here was measured on the crops (bounding boxes of the colour
masks, then checked by drawing the circles back over the crop).  Writes
assets/*.jpg|png, refs/*.webp and assets/assets.json.
"""
import json, sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

src, out = sys.argv[1], sys.argv[2]
F = 960
R = lambda n: Image.open('%s/r%02d.png' % (src, n)).convert('RGB')

# card: ref, top row of the square crop, row bands (card px), shapes (card px)
CARDS = {
 'c01': dict(ref=12, top=0,   head=(36, 65),   art=(140, 548),  title=(581, 658),   tag=(711, 765),   no='01', name='THE THRESHOLD',     line='Things could be otherwise.'),
 'c02': dict(ref=13, top=0,   head=(31, 60),   art=(154, 541),  title=(575, 653),   tag=(705, 746),   no='02', name='THE ENCOUNTER',     line='Two worlds make a third.'),
 'c03': dict(ref=14, top=9,   head=(43, 73),   art=(139, 577),  title=(588, 664),   tag=(713, 754),   no='03', name='THE NESTED WORLD',  line='A world within a world.'),
 'c05': dict(ref=16, top=0,   head=(12, 42),   art=(149, 523),  title=(558, 635),   tag=(687, 734),   no='05', name='THE VARIATION',     line='The same world, otherwise.'),
 'c06': dict(ref=12, top=855, head=(903, 932), art=(1066, 1335), title=(1419, 1497), tag=(1548, 1589), no='06', name='THE BRIDGE',        line='Between what is and what could be.'),
 'c07': dict(ref=13, top=867, head=(892, 923), art=(985, 1408), title=(1414, 1489), tag=(1536, 1660), no='07', name='THE PALIMPSEST',    line='Every world carries traces of another.'),
 'c08': dict(ref=14, top=867, head=(906, 937), art=(1000, 1407), title=(1426, 1504), tag=(1552, 1607), no='08', name='THE ELSEWHERE',     line='A place for the possible.'),
 'c10': dict(ref=16, top=831, head=(875, 907), art=(972, 1368), title=(1396, 1474), tag=(1523, 1577), no='10', name='THE CONSTELLATION', line='Many worlds, in relation.'),
}
meta = {'frame': F, 'cards': {}, 'worlds': []}
for k, c in CARDS.items():
    im = R(c['ref']); W = im.width
    a = np.asarray(im); paper = [int(v) for v in np.median(a.reshape(-1, 3), 0)]
    sq = Image.new('RGB', (W, W), tuple(paper)); crop = im.crop((0, c['top'], W, min(im.height, c['top'] + W)))
    sq.paste(crop, (0, 0)); sq.resize((F, F), Image.LANCZOS).save('%s/assets/%s.jpg' % (out, k), quality=93)
    s = F / W
    band = lambda b, pad: [round((b[0] - c['top'] - pad) * s), round((b[1] - c['top'] + pad) * s)]
    meta['cards'][k] = dict(ref=c['ref'], s=s, top=c['top'], paper=paper, head=band(c['head'], 8), art=band(c['art'], 3),
                            title=band(c['title'], 3), tag=band(c['tag'], 8), no=c['no'], name=c['name'], line=c['line'])

# the opening drawing (reference 11, upper study) as a square
im = R(11); sq = im.crop((0, 0, 741, 741)); sq.resize((F, F), Image.LANCZOS).save(out + '/assets/seed.jpg', quality=93)
meta['seed'] = dict(ref=11, s=F / 741, x=373, y=290, rx=52, ry=62, paper=[247, 238, 223])

def feather(im, px):
    w, h = im.size; m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rectangle((px, px, w - px, h - px), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(px / 2)); im = im.convert('RGBA'); im.putalpha(m); return im

# the hexagon and its quotation (reference 18), stray crop edge at the left removed
im = R(18).crop((112, 0, 1079, 1221)); s = 0.74
bd = np.asarray(im); hp = [int(v) for v in np.median(np.concatenate([bd[:60, :].reshape(-1, 3), bd[400:700, :40].reshape(-1, 3), bd[400:700, -40:].reshape(-1, 3)]), 0)]
# bring the crop's greyer paper to the film's paper so no ground shift or paste edge shows (a per-channel gain; the photographs warm very slightly)
im = Image.fromarray(np.clip(bd.astype(float) * (np.array([250, 242, 231]) / np.array(hp)), 0, 255).astype('uint8'))
hx = feather(im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS), 60); hx.save(out + '/assets/hex.png')
meta['hex'] = dict(ref=18, s=s, w=hx.width, h=hx.height, cx=(506 - 112) * s, cy=351 * s, R=337 * s, fx=(737 - 112) * s, fy=346 * s,
                   split=round(740 * s), paper=hp)

# the title with the torn red O: reference 17 cuts the S off, so the whole title is taken from the
# plate it was cropped from (field-atlas/media/V023.webp), enlarged twice
im = Image.open(out + '/../../field-atlas/media/V023.webp').convert('RGB').crop((30, 0, 460, 132)); s = 2.0
tt = feather(im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS), 14); tt.save(out + '/assets/title.png')
meta['title'] = dict(ref=17, plate='V023', s=s, w=tt.width, h=tt.height, x0=(F - tt.width) / 2, ox=(157 - 30) * s, oy=86.5 * s, r=31 * s, paper=[249, 242, 231])

# the third world: the earth of reference 4
R(4).crop((590, 40, 1024, 520)).save(out + '/assets/earth.jpg', quality=92)
meta['earth'] = dict(ref=4)

# worlds cut as discs with a soft rim: (name, ref, x, y, r)
WORLDS = [('land', 8, 520, 270, 100), ('giant', 7, 630, 290, 88), ('topography', 6, 300, 300, 150), ('spiral', 2, 536, 362, 120),
          ('atmosphere', 8, 95, 285, 78), ('ocean', 8, 298, 290, 68), ('interior', 8, 742, 290, 64), ('ice', 8, 935, 285, 84),
          ('swirl', 3, 730, 395, 100), ('arches', 2, 850, 390, 120)]
for name, n, x, y, r in WORLDS:
    im = R(n).crop((x - r, y - r, x + r, y + r)).resize((360, 360), Image.LANCZOS)
    m = Image.new('L', (720, 720), 0); ImageDraw.Draw(m).ellipse((8, 8, 712, 712), fill=255)
    m = m.resize((360, 360), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2)); im = im.convert('RGBA'); im.putalpha(m)
    im.save('%s/assets/w_%s.png' % (out, name)); meta['worlds'].append(dict(name=name, ref=n, x=x, y=y, r=r))

for n in range(1, 21):
    im = R(n); im.thumbnail((720, 1100)); im.save('%s/refs/r%02d.webp' % (out, n), quality=80)
json.dump(meta, open(out + '/assets/assets.json', 'w'), indent=1)
open(out + '/assets/assets.js', 'w').write('var IOW_FILM_ASSETS=' + json.dumps(meta) + ';if(typeof module!=="undefined")module.exports=IOW_FILM_ASSETS;\n')
print('cards', len(meta['cards']), 'worlds', len(meta['worlds']))
