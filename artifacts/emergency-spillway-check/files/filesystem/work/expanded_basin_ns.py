"""Hold inner top-of-berm length 293 ft (C-6); find inner width giving 6.4 ac-ft at 2,857.91 ft with the drawn
0.5 % floor slope (C-9) and 4H:1V interior (C-6/C-9); TOB 2,859.90 ft. Grid 0.05 ft, no rounding."""
import numpy as np, math
bot, s_in, slope, L, TOB = 2851.00, 4.0, 0.005, 293.0, 2859.90
def V(W, h, dx=0.05):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y])
    z = np.maximum(TOB - d/s_in, bot + slope*np.clip(X - s_in*(TOB-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
lo, hi = 195.0, 300.0
for _ in range(40):
    m = (lo+hi)/2
    if V(m, 2857.91) < 6.4: lo = m
    else: hi = m
W = hi
print('W_req_inner_top_ft =', repr(W), 'added_ft =', repr(W-195.0))
for st in (2853.00, 2855.00, 2857.00, 2857.91, 2858.50, TOB):
    print('stage', st, 'V_acft =', repr(V(W, st)))
for g in (2853.00, 2857.50):
    Lx = L + 15 + 6 + 2*3*(TOB-g); Wx = W + 12 + 6 + 2*3*(TOB-g)
    print('ground', g, 'ext', repr(Lx), repr(Wx), 'ac', repr(Lx*Wx/43560), 'minus_2.04', repr(Lx*Wx/43560-2.04))
