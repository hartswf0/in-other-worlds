"""One small simulation: a body under a constant force law per region (world coordinates = registered stage px).
disc  : G = (0, g)                    the disc's law points down
lens  : (0, 0)                        nothing is decided there: no law, the body coasts, is not drawn, not heard
ring  : R(theta) G                    the ring's own vector = the disc law turned by the angle the ring was turned
paper : G                             the field keeps the photograph's law
Integrator: velocity Verlet, dt = 1/240 s; exact inside a region (constant acceleration)."""
import math
DISC = (407.6, 404.1, 228.9); RING = (621.3, 397.1, 216.7); G = 300.0; DT = 1 / 240.0
P0 = (255.0, 250.0); PHI = math.radians(-33.0)          # launch point high in the disc, launch direction
def region(x, y):
    ind = (x - DISC[0]) ** 2 + (y - DISC[1]) ** 2 < DISC[2] ** 2
    inr = (x - RING[0]) ** 2 + (y - RING[1]) ** 2 < RING[2] ** 2
    return 'L' if (ind and inr) else 'D' if ind else 'R' if inr else 'P'
def ring_law(theta_deg, g=G):
    t = math.radians(theta_deg); return (g * math.sin(t), g * math.cos(t))      # (0,g) turned by theta, counter-clockwise on screen
def law(reg, theta_deg):
    return (0.0, 0.0) if reg == 'L' else ring_law(theta_deg) if reg == 'R' else (0.0, G)
def launch(speed, p0=P0, phi=PHI): return (p0[0], p0[1], speed * math.cos(phi), speed * math.sin(phi))
def run(theta_deg, state, tmax=12.0, margin=130.0):
    """-> list of (t, x, y, vx, vy, region) every DT, exit edge or None."""
    x, y, vx, vy = state; t = 0.0; out = []; edge = None
    while t < tmax:
        reg = region(x, y); out.append((t, x, y, vx, vy, reg))
        if x < -margin: edge = 'left'; break
        if x > 960 + margin: edge = 'right'; break
        if y < -margin: edge = 'top'; break
        if y > 960 + margin: edge = 'bottom'; break
        ax, ay = law(reg, theta_deg)
        x += vx * DT + 0.5 * ax * DT * DT; y += vy * DT + 0.5 * ay * DT * DT; vx += ax * DT; vy += ay * DT; t += DT
    return out, edge
def seq(tr):
    s = []
    for r in tr:
        if not s or s[-1] != r[5]: s.append(r[5])
    return ''.join(s)
