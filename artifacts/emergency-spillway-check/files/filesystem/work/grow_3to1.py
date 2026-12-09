"""Basin meeting BOTH the C-9 0.5 % floor-slope note and MDS App. D-2 storage at every stage.
Interior 3H:1V, floor 2,851.00 ft at outlet (west) rising 0.5 % east, TOB 2,859.90 ft, inner top length 293 ft (C-6) held;
solve inner top width. Grid 0.2 ft for bisection, verified at 0.05 ft."""
import numpy as np
bot, s_in, slope, L, T = 2851.00, 3.0, 0.005, 293.0, 2859.90
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
def V(W, h, dx):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y])
    z = np.maximum(T - d/s_in, bot + slope*np.clip(X - s_in*(T-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
lo, hi = 180.0, 260.0
for _ in range(20):
    m = (lo+hi)/2
    if all(V(m, h, 0.2) >= v for h, v in D2.items()): hi = m
    else: lo = m
W = hi
print('W_inner_top =', repr(W))
for h, v in D2.items(): print('stage', h, 'V =', repr(V(W, h, 0.05)), 'D2 =', v)
print('V_TOB =', repr(V(W, T, 0.05)))
for g in (2853.00, 2855.20, 2857.50):
    Lx = L + 15 + 6 + 6*(T-g); Wx = W + 12 + 6 + 6*(T-g)
    print('ground', g, 'toe', repr(Lx), repr(Wx), 'ac', repr(Lx*Wx/43560), 'minus_2.04_ac', repr(Lx*Wx/43560-2.04), 'sf', repr((Lx*Wx/43560-2.04)*43560))
