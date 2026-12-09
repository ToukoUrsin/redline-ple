"""Check: keep interior 4H:1V (C-6/C-9), flat floor, ramp on east face, TOB 2,859.90 ft; solve inner top width with
inner top length held 293 ft; envelope with top widths N12/S6/E6/W6 and exterior 3H:1V."""
import numpy as np
T, bot, s = 2859.90, 2851.00, 4.0
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
L = 293.0; Lr = (T-bot)/0.06
def storage(W, dx):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y]); z0 = np.maximum(T - d/s, bot)
    zr = np.where(Y <= Lr, T - 0.06*Y, -1e9); de = L - X; d1 = s*(T - zr)
    ramp = np.where(de <= d1 + 15.0, zr, zr - (de - d1 - 15.0)/s)
    z = np.maximum(z0, ramp)
    return {h: float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560) for h in D2}
lo, hi = 195.0, 260.0
for _ in range(14):
    m = (lo+hi)/2; V = storage(m, 0.25)
    if all(V[h] >= D2[h] for h in D2): hi = m
    else: lo = m
W = hi
for g in (2853.0, 2855.2, 2857.5):
    Lx = L + 12 + 6*(T-g); Wx = W + 18 + 6*(T-g); print(g, W, Lx*Wx/43560 - 2.04)
