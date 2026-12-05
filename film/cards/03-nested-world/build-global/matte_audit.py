#!/usr/bin/env python3
"""B29 / B31 / B30 audit of every cut-out layer delivered by the cells (cells/*/layers/*.png with an alpha channel, or image + *_matte.png).
For each matte: alpha statistics (binary or fractional), trimap (sure fg / unknown band / sure bg), a halo check on paper and on black, and the seed record found in the cell.
Halo measure: inside the matte (alpha > 0.5), at each depth d = 1..6 px from the edge, the share of pixels that are paper-coloured (within 14 levels of paper) or dark (luma < 45),
compared with the same share in the interior (depth > 8). Fringe width = deepest d at which the edge share exceeds the interior share by more than 0.25.
On paper a paper-coloured fringe is invisible but shows as a light halo on black; a dark fringe shows on paper. Decontamination test: mean colour of the unknown band
(0.05 < alpha < 0.95), un-premultiplied, against the mean of the sure foreground within 6 px of it. Writes proof/matte_audit.json. Everything is measured."""
import os, json, glob, hashlib
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PAPER = np.array([234, 243, 251], np.float32)   # BGR
def load(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if im is None: return None, None
    if im.ndim == 3 and im.shape[2] == 4: return im[..., :3].astype(np.float32), im[..., 3].astype(np.float32) / 255
    m = p[:-4] + '_matte.png'
    if os.path.exists(m) and im.ndim == 3:
        a = cv2.imread(m, cv2.IMREAD_UNCHANGED); a = a[..., 0] if a.ndim == 3 else a
        if a.shape == im.shape[:2]: return im[..., :3].astype(np.float32), a.astype(np.float32) / 255
    return None, None
SEEDS = {'house': ('cells/house/layers/cutouts.json', 'method'), 'put': ('cells/put/layers/hand_rig.json', 'method'), 'refuse': ('cells/refuse/layers/objects.json', None),
         'turn': ('cells/turn/layers/hand_track.json', None), 'look-in': ('cells/look-in/layers/layers.json', None)}
out = dict(method=__doc__, sam2='not installed, not run; every mask proposal is cv2.grabCut, thresholds or analytic circles, with the seeds each cell logged', layers=[], seeds={})
for cell, (f, key) in SEEDS.items():
    p = os.path.join(CARD, f)
    if os.path.exists(p):
        d = json.load(open(p)); txt = json.dumps(d)
        out['seeds'][cell] = dict(file=f, sha256=hashlib.sha256(open(p, 'rb').read()).hexdigest(), method=(d.get(key) if key and isinstance(d, dict) else None),
                                  mentions={k: (k.lower() in txt.lower()) for k in ('grabCut', 'polygon', 'rect', 'seed', 'hull', 'threshold', 'circle', 'trimap')})
    else: out['seeds'][cell] = dict(file=f, missing=True)
for p in sorted(glob.glob(os.path.join(CARD, 'cells', '*', 'layers', '*.png'))):
    if p.endswith('_matte.png') or 'screen_matte' in p or 'outline' in p or 'union_matte' in p: continue
    bgr, a = load(p)
    if bgr is None: continue
    cell = p.split('/cells/')[1].split('/')[0]; inside = a > 0.5
    if inside.sum() < 200: continue
    dist = cv2.distanceTransform(inside.astype(np.uint8), cv2.DIST_L2, 5); luma = bgr @ np.array([0.114, 0.587, 0.299], np.float32)
    paperish = np.abs(bgr - PAPER).max(2) < 14; dark = luma < 45; interior = dist > 8
    ip, idk = (float(paperish[interior].mean()), float(dark[interior].mean())) if interior.any() else (0.0, 0.0)
    prof = []; fw_p = fw_d = 0
    for d in range(1, 7):
        band = inside & (dist > d - 1) & (dist <= d)
        if not band.any(): continue
        sp, sd = float(paperish[band].mean()), float(dark[band].mean()); prof.append([d, round(sp, 3), round(sd, 3)])
        if sp - ip > 0.25: fw_p = d
        if sd - idk > 0.25: fw_d = d
    unk = (a > 0.05) & (a < 0.95); frac = float(unk.sum() / max(1, (a > 0.05).sum()))
    near = cv2.dilate(unk.astype(np.uint8), np.ones((13, 13), np.uint8)).astype(bool) & (a >= 0.95)
    decon = float(np.abs(bgr[unk].mean(0) - bgr[near].mean(0)).max()) if unk.any() and near.any() else None
    # composite tests: mean luma of the 2 px edge band over black vs interior (light halo on black), over paper (dark halo on paper)
    e2 = inside & (dist <= 2)
    out['layers'].append(dict(cell=cell, file=os.path.relpath(p, CARD), size=list(a.shape[::-1]), alpha_levels=int(len(np.unique((a * 255).astype(np.uint8)))),
        trimap_px=dict(sure_fg=int((a >= 0.95).sum()), unknown=int(unk.sum()), sure_bg=int((a <= 0.05).sum())), unknown_fraction_of_matte=round(frac, 4),
        edge_profile_depth_paperShare_darkShare=prof, interior_paper_share=round(ip, 3), interior_dark_share=round(idk, 3),
        paper_fringe_px=fw_p, dark_fringe_px=fw_d, halo_pass=bool(fw_p <= 2 and fw_d <= 2), edge2_luma=round(float(luma[e2].mean()), 1), interior_luma=round(float(luma[interior].mean()), 1) if interior.any() else None,
        unknown_band_vs_near_fg_max_channel_diff=None if decon is None else round(decon, 1)))
L = out['layers']; out['summary'] = dict(layers=len(L), halo_fail=[l['file'] for l in L if not l['halo_pass']], binary_alpha=[l['file'] for l in L if l['alpha_levels'] <= 2],
    by_cell={c: dict(n=sum(1 for l in L if l['cell'] == c), fail=sum(1 for l in L if l['cell'] == c and not l['halo_pass'])) for c in SEEDS},
    not_done='no closed-form or learned matting solver was run by any cell or by the editor: alpha is GrabCut hard masks with a 1 px blur or analytic circles; foreground colour is not re-estimated (no decontamination pass). B31 is therefore audited, not enacted.')
os.makedirs(os.path.join(CARD, 'proof'), exist_ok=True); json.dump(out, open(os.path.join(CARD, 'proof', 'matte_audit.json'), 'w'), indent=1)
print(json.dumps(out['summary'], indent=1)); print(json.dumps(out['seeds'], indent=1)[:1800])
for l in L:
    if not l['halo_pass'] or l['cell'] != 'turn': print(l['file'], l['paper_fringe_px'], l['dark_fringe_px'], l['edge_profile_depth_paperShare_darkShare'][:3], l['interior_dark_share'])
