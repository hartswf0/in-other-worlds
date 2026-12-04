"""ending.py: the ending of card 06 (49-58 s, 216 frames), built by the montage editor.
Shot G (48 frames, close on the ochre end): the hand, which let go in cell haul, is drawn off right frame by frame; the feet start to walk.
Shot H (72 frames, mid, both banks' inner halves): the feet walk right across the ochre disc and out of frame.
Shot K (96 frames, WIDE = the card's framing): stage.base() with the card's lines and the card's own type, held 4 s.
The walker and hand are drawn with cell haul's render module (same shoes, same trouser print, same ARAP hand); the span is the
last state of cell haul's simulation (tension 1), not redrawn. Type: the card's own type pixels cut from ref/card.png (the plate crop).
Cuts only. Writes sources/film/ending/%04d.png and build/ending_log.json."""
import os, sys, json, math, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
sys.path.insert(0, CARD); sys.path.insert(0, os.path.join(CARD, 'cells', 'haul', 'build'))
import stage as st
import render as R                      # cell haul's renderer (imports its run.json)
from PIL import Image
OUT = os.path.join(CARD, 'sources', 'film', 'ending'); os.makedirs(OUT, exist_ok=True)
R.CELL = os.path.join(CARD, 'sources', 'film', 'haulcell'); os.makedirs(R.CELL, exist_ok=True)   # so cloth_print() does not rewrite the cell's layer
LAST = R.RUN['frames'][-1]; TOPL, BOTL = LAST['top'], LAST['bot']; N1, N2, N3 = 48, 72, 96; NA = N1 + N2
SHOTS = dict(G=dict(cx=212.0, cy=138.0, zoom=4.2), H=dict(cx=235.0, cy=143.0, zoom=2.4))
GY = st.B_TOP[1]; SL = st.SHOE_LEN; VLOW = 0.62
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def walk():
    """the same swing as cell haul's walker (sim.Run.swing), on the ochre bank: alternate feet, 19 px strides, 11-frame swings."""
    foot = dict(R=dict(toe=LAST['R']['toe'], lift=0.0, pitch=0.0, dy=0.0), L=dict(toe=LAST['L']['toe'], lift=0.0, pitch=0.0, dy=0.0))
    def swing(k, x1, dur):
        f = foot[k]; x0 = f['toe']
        for i in range(dur):
            u = (i + 1) / dur; f['toe'] = x0 + (x1 - x0) * ease(u); f['lift'] = 0.6 + 3.4 * math.sin(math.pi * u * 0.80); f['pitch'] = -10 * math.sin(math.pi * u); yield None
        while f['lift'] > 0:
            f['lift'] = max(0.0, f['lift'] - VLOW)
            if f['lift'] > 0: yield None
        f['pitch'] = 0.0; yield ('contact', k, round(f['toe'], 2))
    def script():
        for i in range(10): yield None
        k = 'L'; x = dict(R=foot['R']['toe'], L=foot['L']['toe'])
        while True:
            o = 'R' if k == 'L' else 'L'; x[k] = x[o] + 19.0
            yield from swing(k, x[k], 11); k = o
    g = script(); frames = []; contacts = []
    for n in range(NA):
        ev = next(g)
        if ev: contacts.append(dict(n=n, foot=ev[1], toe=ev[2], on='bank'))
        def ground(xx): return GY if xx >= st.B_TOP[0] else float(np.interp(xx, [p[0] for p in TOPL], [p[1] for p in TOPL]))
        pose = {}
        for k in 'RL':
            f = foot[k]; toe = f['toe']; ty = ground(toe); hy = ground(toe - SL); hy = min(hy, GY + 5.5) if toe - SL < st.B_TOP[0] else hy
            pose[k] = dict(toe=round(toe, 3), toe_y=round(ty - f['lift'], 3), heel_y=round(hy - f['lift'], 3), pitch=round(f['pitch'], 2))
        # the hand: already released in cell haul (rel 25 at its last frame); here it is drawn off right, accelerating, one position per frame
        u = min(1.0, max(0.0, (n - 4) / 38.0)); hoff = [58.0 * u * u, -6.0 * u] if n < N1 else [400.0, 0.0]
        frames.append(dict(n=n, shot='G' if n < N1 else 'H', top=TOPL, bot=BOTL, R=pose['R'], L=pose['L'], hphase='release', rel=LAST['rel'] + 1 + min(n, N1), g=0.0, h=1.0,
                           hoff=hoff, srcR0=-250, tension=1.0, pull=LAST['pull']))
    return frames, contacts
def type_layer():
    """the card's own type: alpha from the darkness of ref/card.png outside the mark, Lanczos-scaled to the WIDE framing (S0 = 960/363)."""
    c = np.asarray(Image.open(os.path.join(CARD, 'ref', 'card.png')).convert('RGB')).astype(np.float32)
    lum = c.mean(2); pl = float(np.mean(st.PAPER)); il = float(np.mean(st.INK)); a = np.clip((pl - 8 - lum) / (pl - 8 - il), 0, 1)
    a[62:232, :] = 0                                         # rows of the mark itself: drawn by stage.base(), not copied
    h, w = a.shape; A = cv2.resize(a, (st.W, int(round(h * st.S0))), interpolation=cv2.INTER_LANCZOS4); A = np.clip(A, 0, 1)
    full = np.zeros((st.H, st.W), np.float32); y0 = int(round(st.cam((0, 0))[1])); y0 = max(0, y0); hh = min(A.shape[0], st.H - y0); full[y0:y0 + hh] = A[:hh]
    return full
if __name__ == '__main__':
    frames, contacts = walk(); R.FR = frames; R.N = len(frames); R.SHOTS = SHOTS
    orig = R.hand_state
    def hand_state(n):
        i, g, lean, tgt = orig(n); return i, g, lean, tgt + np.array(frames[n]['hoff'])
    R.hand_state = hand_state
    cl = R.cloth_print(); raw, sm, ank, knee, hip = R.cloth_targets(); infos = []
    for n in range(NA):
        im, info = R.render(n, cl, sm); info['hoff'] = frames[n]['hoff']; infos.append(info); cv2.imwrite(os.path.join(OUT, '%04d.png' % n), im)
    A = type_layer(); base = np.asarray(st.base())[:, :, ::-1].astype(np.float32); ink = np.array(st.INK[::-1], np.float32)
    card = np.clip(base * (1 - A[:, :, None]) + ink * A[:, :, None] + 0.5, 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(CARD, 'sources', 'film', 'card_type.png'), card)
    for n in range(NA, NA + N3): cv2.imwrite(os.path.join(OUT, '%04d.png' % n), card)
    json.dump(dict(shots=SHOTS, n_frames=NA + N3, cuts_at=[N1, NA], contacts=contacts, frames=infos, type='alpha cut from ref/card.png rows 0-61 and 232-361, Lanczos x%.4f, ink colour stage.INK' % st.S0,
                   span='cell haul run.json last frame (tension 1) for G and H; stage.TOP/BOT for the card'), open(os.path.join(HERE, 'ending_log.json'), 'w'))
    print('ending', NA + N3, 'contacts', contacts)
