"""Cell look-in renderer. Renders from the span index (S117), on glass planes (B5), keeping a shot record (S122).
usage: python3 render.py            -> all frames into frames-render/, logs/*.json
       import render; render.Renderer(index).frame(f) -> (bgr, info) for tests
"""
import os, sys, json, hashlib, math
import numpy as np, cv2
from config import *

PAPER_BGR = np.array(PAPER[::-1], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


class Refused(Exception):
    pass


class Renderer:
    def __init__(self, index=None, verify_hash=True):
        self.ix = index if index is not None else json.load(open(SPAN_INDEX))
        self.verify = verify_hash
        self._docs = {}
        self._tex = {}
        self.cam = camera_path()
        self.refusals = []
        self._track = None
        self._lens = None

    # ---------- S117: span resolution ----------
    def doc_frames(self, key):
        if key not in self._docs:
            d = self.ix['documents'][key]
            if self.verify:
                h = hashlib.sha256(open(d['path'], 'rb').read()).hexdigest()
                if h != d['sha256']:
                    raise Refused('source hash mismatch for ' + key)
            cap = cv2.VideoCapture(d['path'])
            fr = []
            while True:
                ok, im = cap.read()
                if not ok:
                    break
                fr.append(im)
            self._docs[key] = fr
        return self._docs[key]

    def resolve(self, span_id, offset=0):
        """Return the source frame addressed by span + offset, or raise Refused. Never reads a copied file."""
        s = self.ix['spans'].get(span_id)
        if s is None:
            raise Refused('no such span ' + span_id)
        if s['permission']['status'] != 'granted':
            raise Refused('permission %s for %s' % (s['permission']['status'], span_id))
        fr = self.doc_frames(s['doc'])
        i = s['in_frame'] + offset
        if not (s['in_frame'] <= i < s['out_frame']) or i >= len(fr):
            raise Refused('address %d outside span %s' % (i, span_id))
        return fr[i], i

    def try_resolve(self, span_id, offset, f):
        try:
            return self.resolve(span_id, offset)
        except Refused as e:
            self.refusals.append(dict(film_frame=f, span=span_id, reason=str(e)))
            return None, None

    # ---------- measurements made on the sources (cached in logs/) ----------
    def track(self):
        """Mirror position per source frame of doc 983d6d92: ECC translation on the rim annulus against ref frame."""
        if self._track is None:
            p = os.path.join(LOGS, 'mirror_track.json')
            if os.path.exists(p):
                self._track = {int(k): v for k, v in json.load(open(p)).items()}
            else:
                fr = self.doc_frames('983d6d92')
                ref = cv2.cvtColor(fr[MIRROR['ref_frame']], cv2.COLOR_BGR2GRAY).astype(np.float32)
                h, w = ref.shape
                Y, X = np.mgrid[0:h, 0:w]
                d = np.hypot(X - MIRROR['cx'], Y - MIRROR['cy'])
                ang = np.degrees(np.arctan2(Y - MIRROR['cy'], X - MIRROR['cx']))
                m = ((d > 106) & (d < 134) & ((ang > 60) | (ang < -30))).astype(np.uint8) * 255   # avoid the fingers at the right
                tr = {}
                warp = np.eye(2, 3, dtype=np.float32)
                for i in range(0, 285):
                    g = cv2.cvtColor(fr[i], cv2.COLOR_BGR2GRAY).astype(np.float32)
                    try:
                        cc, warp = cv2.findTransformECC(ref, g, warp.copy(), cv2.MOTION_TRANSLATION,
                                                        (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5), m, 5)
                    except cv2.error:
                        cc = -1
                    tr[i] = [float(warp[0, 2]), float(warp[1, 2]), float(cc)]
                json.dump(tr, open(p, 'w'))
                self._track = tr
        return self._track

    def lens(self):
        """Ellipse of the white cap on the last frame of S_box (measured), source px."""
        if self._lens is None:
            s = self.ix['spans']['S_box']
            fr = self.doc_frames(s['doc'])[s['crop']['lens_from_frame']]
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            m = cv2.morphologyEx((g > 190).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
            n, lab, st, cen = cv2.connectedComponentsWithStats(m)
            best = max(range(1, n), key=lambda i: st[i, 4] if 60 < cen[i][0] < 150 and 70 < cen[i][1] < 160 else 0)
            ys, xs = np.nonzero(lab == best)
            # centre = centroid; radii from second moments (a filled ellipse has std = r/2 on each axis)
            self._lens = dict(cx=float(xs.mean()), cy=float(ys.mean()), rx=float(2 * xs.std()), ry=float(2 * ys.std()),
                              area=int(st[best, 4]), threshold=190, frame=s['crop']['lens_from_frame'])
        return self._lens

    # ---------- cut-outs built from spans in memory ----------
    def ring_texture(self, name):
        """Annulus assembled from one measured sector of the photographed ring, mirror-repeated round its centre."""
        key = 'ring_' + name
        if key not in self._tex:
            sid = 'S_ring_' + name
            src, _ = self.resolve(sid, 0)
            c = self.ix['spans'][sid]['crop']
            R = int(math.ceil(c['r_out'])) + 2
            Y, X = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32)
            r = np.hypot(X, Y)
            th = np.degrees(np.arctan2(Y, X))
            w = c['a1'] - c['a0']
            ph = np.mod(th - c['a0'], 2 * w)
            ph = np.where(ph > w, 2 * w - ph, ph)
            ts = np.radians(c['a0'] + ph)
            mx = (c['cx'] + r * np.cos(ts)).astype(np.float32)
            my = (c['cy'] + r * np.sin(ts)).astype(np.float32)
            self._tex[key] = (cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), R, c)
        return self._tex[key]

    # ---------- drawing ----------
    @staticmethod
    def disc_alpha(c, r):
        return np.clip(r + 0.5 - np.hypot(xx - c[0], yy - c[1]), 0, 1)

    @staticmethod
    def warp(src, sx, sy, src_c, dst_c):
        M = np.array([[sx, 0, dst_c[0] - sx * src_c[0]], [0, sy, dst_c[1] - sy * src_c[1]]], np.float32)
        return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC if sx > 1 else cv2.INTER_AREA,
                              borderMode=cv2.BORDER_REPLICATE).astype(np.float32)

    def frame(self, f):
        shot, k = shot_of(f)
        canvas = np.empty((H, W, 3), np.float32)
        canvas[:] = PAPER_BGR
        owner = np.zeros((H, W), np.uint8)          # 0 paper; index into names
        info = dict(frame=f, shot=shot, planes={}, cover={}, names=['paper'])

        def paint(name, tex, alpha):
            canvas[:] = canvas * (1 - alpha[..., None]) + tex * alpha[..., None]
            info['names'].append(name)
            owner[alpha >= 0.5] = len(info['names']) - 1
            info['cover'][name] = alpha >= 0.5

        if shot == 'A':
            src, i = self.try_resolve('S_port', int(round(k * SRC_FPS / FPS)), f)
            if src is not None:
                c = self.ix['spans']['S_port']['crop']
                im = cv2.resize(src[c['y0']:c['y1'], c['x0']:c['x1']], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
                paint('AP_frame', im, np.ones((H, W), np.float32))
                info['planes']['AP_frame'] = dict(span='S_port', src_frame=i, mag=W / float(c['x1'] - c['x0']))
            info['owner'] = owner
            return np.clip(canvas, 0, 255).astype(np.uint8), info

        if shot == 'D':
            for nm, col, r, cy_ in (('black', BLACK, RAD[0], CYS[0]), ('hollow', PAPER, RAD[1], CYS[1]),
                                    ('ochre', OCHRE, RAD[2], CYS[2]), ('middle', PAPER, RAD[3], CYS[3])):
                tex = np.empty((H, W, 3), np.float32); tex[:] = np.array(col[::-1], np.float32)
                paint(nm, tex, self.disc_alpha((CX, cy_), r))
            info['owner'] = owner
            return np.clip(canvas, 0, 255).astype(np.uint8), info

        cy, cz = self.cam[f]
        info['cam'] = dict(cy=cy, cz=cz)
        prM = project(PL['M'], cy, cz)
        hole = None
        if prM:
            sM, cM = prM
            hole = self.disc_alpha(cM, sM * PL['M']['W_in'])
        # --- aperture content (farthest) ---
        if shot == 'B':
            pr = project(PL['F'], cy, cz)
            s, c = pr
            off = int(round(k * SRC_FPS / FPS))
            src, i = self.try_resolve('S_face', off, f)
            a = self.disc_alpha(c, s * PL['F']['W_out']) * hole
            info['aperture'] = a >= 0.5; info['aperture_any'] = a > 0; info['aperture_full'] = a >= 1
            if src is not None:
                cr = self.ix['spans']['S_face']['crop']
                t = self.track()[i]
                m = s * PL['F']['W_out'] / cr['r']
                tex = self.warp(src, m, m, (cr['cx'] + t[0], cr['cy'] + t[1]), c)
                paint('F', tex, a)
                info['planes']['F'] = dict(span='S_face', src_frame=i, s=s, c=c, r_out=s * PL['F']['W_out'], mag=m, z=PL['F']['z'])
        else:
            pr = project(PL['FC'], cy, cz)
            s, c = pr
            off = int(round(k * SRC_FPS / FPS))
            src, i = self.try_resolve('S_box', off, f)
            a = self.disc_alpha(c, s * PL['FC']['W_out'])
            if hole is not None:
                a = a * hole
            info['aperture'] = a >= 0.5
            if src is not None:
                L = self.lens()
                rel = s * PL['FC']['W_out'] / R_FC          # 1.0 at the end of the move
                sx, sy = rel * RAD[3] / L['rx'], rel * RAD[3] / L['ry']
                tex = self.warp(src, sx, sy, (L['cx'], L['cy']), c)
                paint('FC', tex, a)
                info['planes']['FC'] = dict(span='S_box', src_frame=i, s=s, c=c, r_out=s * PL['FC']['W_out'], mag=(sx + sy) / 2, sx=sx, sy=sy, z=PL['FC']['z'])
        # --- the mirror's rim, glued round the hole in the paper sheet ---
        if prM:
            src, i = self.try_resolve('S_rim', 0, f)
            if src is not None:
                cr = self.ix['spans']['S_rim']['crop']
                m = sM * PL['M']['W_in'] / cr['r_in']
                a = self.disc_alpha(cM, sM * PL['M']['W_out']) * (1 - hole)
                if a.max() > 0:
                    paint('M', self.warp(src, m, m, (cr['cx'], cr['cy']), cM), a)
                info['planes']['M'] = dict(span='S_rim', src_frame=i, s=sM, c=cM, r_in=sM * PL['M']['W_in'], r_out=sM * PL['M']['W_out'], mag=m, z=PL['M']['z'])
        # --- port rings, far to near ---
        if shot == 'B':
            for nm in ('R3', 'R2', 'R1'):
                pr = project(PL[nm], cy, cz)
                if not pr:
                    continue
                s, c = pr
                ro, ri = s * PL[nm]['W_out'], s * PL[nm]['W_in']
                dmax = max(math.hypot(x - c[0], y - c[1]) for x in (0, W) for y in (0, H))
                if ri > dmax + 2:
                    continue                                   # the ring has passed the frame edge
                try:
                    tex, R, cr = self.ring_texture(nm)
                except Refused as e:
                    self.refusals.append(dict(film_frame=f, span='S_ring_' + nm, reason=str(e)))
                    continue
                m = ro / cr['r_out']
                a = self.disc_alpha(c, ro) * (1 - self.disc_alpha(c, ri))
                paint(nm, self.warp(tex, m, m, (R, R), c), a)
                info['planes'][nm] = dict(span='S_ring_' + nm, src_frame=cr and self.ix['spans']['S_ring_' + nm]['in_frame'],
                                          s=s, c=c, r_in=ri, r_out=ro, mag=m, z=PL[nm]['z'])
        info['owner'] = owner
        return np.clip(canvas, 0, 255).astype(np.uint8), info


def main():
    os.makedirs(FRAMES, exist_ok=True); os.makedirs(LOGS, exist_ok=True)
    R = Renderer()
    plog = []
    for f in range(NFRAMES):
        im, info = R.frame(f)
        cv2.imwrite(os.path.join(FRAMES, '%04d.png' % f), im)
        row = dict(frame=f, shot=info['shot'], cam=info.get('cam'), planes={})
        for n, p in info['planes'].items():
            row['planes'][n] = {k: (v if not isinstance(v, tuple) else list(v)) for k, v in p.items()}
        vis = {n: p['mag'] for n, p in info['planes'].items()}
        if vis:
            row['sharp_plane'] = min(vis, key=lambda n: abs(math.log(vis[n])))   # plane nearest paper scale (1 source px : 1 screen px)
        plog.append(row)
    json.dump(plog, open(os.path.join(LOGS, 'plane_log.json'), 'w'))
    json.dump(dict(lens=R.lens(), refusals=R.refusals), open(os.path.join(LOGS, 'measure.json'), 'w'), indent=1)
    print('rendered', NFRAMES, 'refusals', len(R.refusals), 'lens', R.lens())


if __name__ == '__main__':
    main()
