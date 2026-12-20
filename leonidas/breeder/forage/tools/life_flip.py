"""Game of Life one-cell-flip sensitivity on a 64x64 torus (granular.md)."""
import numpy as np
def step(a):
    n = sum(np.roll(np.roll(a, i, 0), j, 1) for i in (-1,0,1) for j in (-1,0,1) if (i,j)!=(0,0))
    return ((n==3) | (a & (n==2)))
rng = np.random.default_rng(0)
G, T, S = 64, 500, 200
diffs, pop_ratio, healed = [], [], 0
for s in range(S):
    a = rng.random((G,G)) < 0.35
    b = a.copy(); b[rng.integers(G), rng.integers(G)] ^= True
    for t in range(T):
        a, b = step(a), step(b)
    d = (a ^ b).mean()
    diffs.append(d); healed += d == 0
    pa, pb = a.sum(), b.sum()
    pop_ratio.append(abs(int(pa)-int(pb))/max(pa,1))
diffs = np.array(diffs); pr=np.array(pop_ratio)
print(f"soups={S} grid={G}x{G} gens={T} density=0.35")
print(f"identical after flip (healed): {healed}/{S}")
print(f"differing-cell fraction: median {np.median(diffs):.4f}, p90 {np.quantile(diffs,.9):.4f}, max {diffs.max():.4f}")
print(f"final population relative difference: median {np.median(pr):.3f}, p90 {np.quantile(pr,.9):.3f}")
