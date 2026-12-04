"""Layers for the editor (RGBA, alpha), contact sheet, and the outline field of three frames as transparent layers."""
from draw import *
p = load_params(); corpus = load_corpus(); byid = {a['id']: a for a in corpus['assets']}; tr = json.load(open(os.path.join(CELL, 'trace.json')))['frames']; L = os.path.join(CELL, 'layers')
for f in (80, 106, 122, 150, 180):          # the outline field alone, wide, as RGBA (green edge opaque, paper shapes opaque, rest clear)
    img = kit.canvas(); m = np.zeros((960, 960), np.float32); cov = np.zeros((960, 960, 1), np.float32)
    for inst in tr[f]['instances']:
        draw_instance(img, inst, corpus, byid, (1.0, 0.0, 0.0))
        a, k, rot = placement(inst, corpus, byid); al, x0, y0, _ = warp_alpha(asset_alpha(a), a['pivot'], inst['world'], k, rot, (1.0, 0.0, 0.0)); blit(cov, (1.0,), np.clip(al, 0, 1), x0, y0)
    cv2.imwrite(os.path.join(L, 'field_wide_f%03d.png' % f), np.dstack([np.clip(img, 0, 255)[..., ::-1], cov * 255]).astype(np.uint8))
for aid in ('c1-T-55c605ed-300', 'c1-T-55c605ed-370', 'c1-T-55c605ed-440', 'c2-pose-370', 'c3-A-034', 'c3-C-163'):   # single open outlines at 2x wide scale
    if aid not in byid: continue
    a = byid[aid]; img = np.full((420, 420, 3), stage.PAPER, np.float32); inst = dict(asset=aid, c=a['phase'], rot=0.0, world=[105, 105], vel=[1, 0.4], width=1.0)
    draw_instance(img, inst, corpus, byid, (2.0, 0.0, 0.0)); d = np.abs(img - np.array(stage.PAPER)).sum(2); al = np.clip(d / 60.0, 0, 1) * 255
    cv2.imwrite(os.path.join(L, 'outline_%s.png' % aid), np.dstack([np.full((420, 420, 3), stage.GREEN[::-1], np.float32), al]).astype(np.uint8))
fs = list(range(0, 288, 12)); tiles = [cv2.resize(cv2.imread(os.path.join(SRC, 'frames-out', '%04d.png' % f)), (320, 320), interpolation=cv2.INTER_AREA) for f in fs]
cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, 24, 6)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
