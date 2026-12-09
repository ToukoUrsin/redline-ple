"""Width of basin (inner top-of-berm, length held 293 ft, TOB 2,859.90 ft, interior 4H:1V, floor 2,851.00 ft at outlet
rising 0.5 % east per C-9 Basin Notes) needed so storage at EVERY MDS App. D-2 stage is >= the accepted value. No rounding."""
import numpy as np
bot, s_in, slope, L, TOB = 2851.00, 4.0, 0.005, 293.0, 2859.90
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
def V(W, h, dx=0.2):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y])
    z = np.maximum(TOB - d/s_in, bot + slope*np.clip(X - s_in*(TOB-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
def ok(W): return all(V(W, h) >= v for h, v in D2.items())
lo, hi = 195.0, 400.0
for _ in range(22):
    m = (lo+hi)/2
    if ok(m): hi = m
    else: lo = m
W = hi
print('W_req =', repr(W), 'added =', repr(W-195.0))
for h, v in D2.items(): print('stage', h, 'V =', repr(V(W, h)), 'D2 =', v)
print('V_TOB =', repr(V(W, TOB)))
for g in (2853.00, 2857.50):
    Lx = L + 15 + 6 + 6*(TOB-g); Wx = W + 12 + 6 + 6*(TOB-g)
    print('ground', g, 'ext', repr(Lx), repr(Wx), 'ac', repr(Lx*Wx/43560), 'minus_2.04', repr(Lx*Wx/43560-2.04))
