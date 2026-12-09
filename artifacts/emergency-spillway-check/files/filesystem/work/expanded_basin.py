"""Round-2 redesign geometry: 4H:1V interior (as drawn), bottom 2,851.00 ft at outlet (west) rising 0.5 % east,
inner top-of-berm width held at 195 ft (C-6), top-of-berm 2,859.90 ft; find inner top length giving 6.4 ac-ft at 2,857.91 ft.
Grid integration (0.05 ft), no rounding."""
import numpy as np
bot, s_in, slope, W, TOB = 2851.00, 4.0, 0.005, 195.0, 2859.90
def V(Ltop, h, dx=0.05):
    x = np.arange(dx/2, Ltop, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, Ltop-X, Y, W-Y])
    z = np.maximum(TOB - d/s_in, bot + slope*np.clip(X - s_in*(TOB-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
lo, hi = 293.0, 400.0
for _ in range(40):
    m = (lo+hi)/2
    if V(m, 2857.91) < 6.4: lo = m
    else: hi = m
L_req = hi
print('L_req_inner_top_ft =', repr(L_req), 'V_wsel =', repr(V(L_req, 2857.91)))
for st in (2853.00, 2855.00, 2857.00, 2857.91, 2858.50, TOB):
    print('stage', st, 'V_acft =', repr(V(L_req, st)))
print('east_bottom_el =', repr(bot + slope*(L_req - 2*s_in*(TOB-bot))))
# footprint, exterior 3H:1V, top widths: N 12 ft (C-9 B-B'), E 15 ft ramp (C-9), S 6 ft spillway crest (C-9 weir width), W 6 ft (headwall/maintenance; not recorded -> taken = spillway width)
for g in (2853.00, 2857.50):
    Lx = L_req + 15 + 6 + 2*3*(TOB-g); Wx = W + 12 + 6 + 2*3*(TOB-g)
    print('ground', g, 'ext_L', repr(Lx), 'ext_W', repr(Wx), 'ext_ac', repr(Lx*Wx/43560), 'vs_2.04_ac', repr(Lx*Wx/43560-2.04))
# spillway: south berm, crest 2858.50, L 150 ft, C 2.6, 88.4 cfs outlet blocked
import math
Q, C, Ls = 88.4, 2.6, 150.0
H = (Q/(C*Ls))**(2/3); WS = 2858.50 + H
print('H =', repr(H), 'WS =', repr(WS), 'TOB_min =', repr(WS+1.0), 'fb =', repr(TOB-WS), 'C_min_for_1ft =', repr(Q/(Ls*(TOB-1.0-2858.50)**1.5)))
print('H_Cmax =', repr((Q/(math.sqrt(32.2)*(2/3)**1.5*Ls))**(2/3)))
print('q =', repr(Q/Ls), 'yc =', repr(((Q/Ls)**2/32.2)**(1/3)), 'Vc =', repr((Q/Ls)/(((Q/Ls)**2/32.2)**(1/3))))
print('S15_min =', repr(WS+0.5), 'pad_clear =', repr(2862.0-WS), 'raise =', repr(TOB-2859.20), 'ramp_extra_ft =', repr((TOB-2859.20)/0.06))
print('drop_to_2853 =', repr(2858.50-2853.00), 'run_3to1 =', repr(3*(2858.50-2853.00)))
