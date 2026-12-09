"""Storage displaced by a 15 ft, 6 % maintenance ramp (C-9 Access Ramp detail) built on the interior face, in the
round-2 held-toe basin (inner top 288.8 x 190.8 ft, TOB 2,859.90 ft, interior 3H:1V, flat floor 2,851.00 ft).
Ramp along the north face from the NE corner running west, fill side slope 3H:1V. Grid 0.1 ft."""
import numpy as np
T, bot, s = 2859.90, 2851.00, 3.0
L, W = 288.8, 190.8
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
dx = 0.1
x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
d = np.minimum.reduce([X, L-X, Y, W-Y])
z0 = np.maximum(T - d/s, bot)
# ramp: starts at top of berm at x = L (east end, north side), descends west at 6 %
Lr = (T - bot)/0.06
zr = T - 0.06*np.clip(L - X, 0, None)            # ramp crown elevation by station
zr = np.where(L - X <= Lr, zr, -1e9)
dn = Y                                           # distance from north inner top-of-berm line
d1 = s*(T - zr)                                  # where the face meets ramp crown
ramp = np.where(dn <= d1 + 15.0, zr, zr - (dn - d1 - 15.0)/s)
z1 = np.maximum(z0, ramp)
def V(z, h): return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
for h, v in D2.items():
    a, b = V(z0, h), V(z1, h)
    print('stage', h, 'no_ramp', repr(a), 'with_ramp', repr(b), 'displaced', repr(a-b), 'margin_vs_D2', repr(b - v))
print('ramp_length_ft =', repr(Lr))
