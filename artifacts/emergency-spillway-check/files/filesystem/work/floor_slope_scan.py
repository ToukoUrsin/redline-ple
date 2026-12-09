"""Held drawn toe, TOB 2,859.90 ft, interior 3H:1V: largest floor slope (2,851.00 ft at outlet, rising east) that still
meets MDS App. D-2 storage at every stage. Grid 0.1 ft."""
import numpy as np
bot, T, s_in = 2851.00, 2859.90, 3.0
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
L = 293.0 - 6*(T-2859.20); W = 195.0 - 6*(T-2859.20)
dx = 0.1
x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
d = np.minimum.reduce([X, L-X, Y, W-Y])
def Vs(slope):
    z = np.maximum(T - d/s_in, bot + slope*np.clip(X - s_in*(T-bot), 0, None))
    return {h: float(np.sum(np.clip(h-z, 0, None))*dx*dx/43560) for h in D2}
for s in (0.0, 0.0005, 0.001, 0.0015, 0.002):
    V = Vs(s); print(s, {h: round(V[h]-D2[h], 5) for h in D2}, 'OK' if all(V[h] >= D2[h] for h in D2) else 'SHORT')
