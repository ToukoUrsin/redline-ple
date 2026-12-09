"""Held-toe configurations: drawn exterior toe fixed (no footprint growth), TOB raised to T, top widths unchanged,
exterior 3H:1V, interior s_in, floor flat at 2,851.00 ft or 0.5 % rising east from 2,851.00 ft at the outlet.
Storage vs MDS App. D-2 at every stage. Grid 0.1 ft."""
import numpy as np, sys
bot = 2851.00; tob0 = 2859.20
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
def run(T, s_in, slope, dx=0.1):
    sh = 3*(T - tob0)                       # inner top line moves inward by 3*raise (exterior face held at toe)
    L = 293.0 - 2*sh; W = 195.0 - 2*sh
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y])
    z = np.maximum(T - d/s_in, bot + slope*np.clip(X - s_in*(T-bot), 0, None))
    return L, W, {h: float(np.sum(np.clip(h-z, 0, None))*dx*dx/43560) for h in list(D2)+[T]}
for T in (2859.80, 2859.90):
    for s_in in (4.0, 3.5, 3.0):
        for slope in (0.0, 0.005):
            L, W, V = run(T, s_in, slope)
            ok = all(V[h] >= D2[h] for h in D2)
            print(T, s_in, slope, 'inner', L, W, {k: round(v, 4) for k, v in V.items()}, 'meets_D2_all_stages' if ok else 'SHORT')
