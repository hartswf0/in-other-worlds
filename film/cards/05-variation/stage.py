"""Shared stage contract for card 05 (written by the director with plan.json; frozen with it).
Every cell imports this so that the disc and the rings are identical in every scene.
Handmade elements only: paper field, ochre disc, green-edged paper rings. Coordinates: 960x960 world, wide shot.
A close shot is a uniform scale + translation of the whole stage (log it in trace.json); never move the disc in the world."""
import math
from PIL import Image, ImageDraw

W = H = 960; FPS = 24; K = 960 / 360.0
PAPER = (251, 244, 232); RING_PAPER = (250, 241, 222); GREEN = (23, 32, 22); OCHRE = (191, 137, 40); INK = (20, 20, 18)
DISC_C = (263.1 * K, 153.6 * K); DISC_R = 42.0 * K            # (701.6, 409.6), r 112.0  -- never changes
# final ring geometry measured from ref/card.png (oldest ring first = leftmost, largest)
RING_FINAL = [((125.0 * K, 157.0 * K), 74.5 * K), ((164.8 * K, 157.0 * K), 73.0 * K),
              ((202.8 * K, 155.7 * K), 63.6 * K), ((240.6 * K, 154.5 * K), 54.2 * K)]
# global frame at which each completed entry sends its ring (cells 1, 3, 4, 5; cell 2 sends none)
RING_EMIT = [240, 840, 1128, 1380]
SPREAD = (1416, 1476)      # ending: rings travel from parked to final
TYPE_ON = 1500; END = 1536
EDGE_MAX = 6.0             # px, heaviest on the left
EDGE_SPAN = 105.0          # degrees either side of due-left over which the edge thins to nothing

def _ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def ring_state(f):
    """-> list of (cx, cy, r) for rings that exist at global frame f, oldest first. Stepped on twos."""
    f2 = f - (f % 2); out = []
    for i, e in enumerate(RING_EMIT):
        if f2 < e: continue
        younger = sum(1 for e2 in RING_EMIT[i + 1:] if f2 >= e2)
        grow = _ease((f2 - e) / 18.0)
        px = DISC_C[0] - 14.0 * (1 + younger) * grow; py = DISC_C[1]; pr = DISC_R + (10.0 + 5.0 * younger) * grow
        s = _ease((f2 - SPREAD[0]) / float(SPREAD[1] - SPREAD[0]))
        (fx, fy), fr = RING_FINAL[i]
        out.append((px + (fx - px) * s, py + (fy - py) * s, pr + (fr - pr) * s))
    return out

def draw_rings_and_disc(img, f, cam=(1.0, 0.0, 0.0), ss=3):
    """Composite rings (oldest first) then the disc over img (RGB, 960x960). Call AFTER all bodies are drawn:
    ring interiors and the disc are opaque and stay empty. cam = (scale, tx, ty): screen = world*scale + t."""
    s, tx, ty = cam; big = img.resize((W * ss, H * ss), Image.LANCZOS) if ss > 1 else img.copy(); d = ImageDraw.Draw(big)
    def P(x, y): return ((x * s + tx) * ss, (y * s + ty) * ss)
    for (cx, cy, r) in ring_state(f):
        X, Y = P(cx, cy); R = r * s * ss
        d.ellipse([X - R, Y - R, X + R, Y + R], fill=RING_PAPER)
        outer, inner = [], []
        for k in range(0, 211):
            a = -EDGE_SPAN + k * (2 * EDGE_SPAN / 210.0); w = EDGE_MAX * s * ss * math.cos(math.radians(a) * 90.0 / EDGE_SPAN) ** 0.8
            th = math.radians(180.0 + a)
            outer.append((X + R * math.cos(th), Y + R * math.sin(th))); inner.append((X + (R - w) * math.cos(th), Y + (R - w) * math.sin(th)))
        d.polygon(outer + inner[::-1], fill=GREEN)
    X, Y = P(*DISC_C); R = DISC_R * s * ss
    d.ellipse([X - R, Y - R, X + R, Y + R], fill=OCHRE)
    return big.resize((W, H), Image.LANCZOS) if ss > 1 else big

if __name__ == "__main__":
    im = draw_rings_and_disc(Image.new("RGB", (W, H), PAPER), 1490); im.save("sources/stage_end_test.png")
    ref = Image.open("ref/card.png").convert("RGB").resize((W, H), Image.LANCZOS)
    Image.blend(im, ref, 0.5).save("sources/stage_vs_card.png")
    side = Image.new("RGB", (W * 2, H), PAPER); side.paste(im, (0, 0)); side.paste(ref, (W, 0)); side.resize((1200, 600)).save("sources/stage_side.png")
    print(ring_state(300), ring_state(1300))
