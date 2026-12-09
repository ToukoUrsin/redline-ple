"""Revised basin geometry check (memo rev. 11/2026 round 2).
Held: exterior toe line and berm top widths of the drawn basin (no footprint growth).
Changed: top of berm raised to TOB_new; berm top shifted inward 3*r (exterior 3H:1V held);
interior slope 3H:1V; bottom 2851.00 ft at outlet (west end) rising 0.5 % east (C-9 Basin Notes).
Storage computed on a 0.1 ft grid, no rounding."""
import numpy as np
Ltop, Wtop, tob0, bot = 293.0, 195.0, 2859.20, 2851.00
dx = 0.05
x = np.arange(dx/2, Ltop, dx); y = np.arange(dx/2, Wtop, dx)
X, Y = np.meshgrid(x, y)
d_edge = np.minimum.reduce([X, Ltop-X, Y, Wtop-Y])   # distance inside the drawn inner top-of-berm line
def storage(h, tob_new, s_in, slope, shift):
    # shift = inward movement of inner top-of-berm line
    z_face = tob_new - (d_edge - shift)/s_in
    z_face = np.where(d_edge < shift, tob_new, z_face)
    xb0 = shift + s_in*(tob_new-bot)                   # approx west bottom edge (outlet end)
    z_bot = bot + slope*np.clip(X - xb0, 0, None)
    z = np.maximum(z_face, z_bot)
    return np.sum(np.clip(h - z, 0, None))*dx*dx/43560
out = {}
out['drawn_flat_4to1'] = storage(2857.91, tob0, 4.0, 0.0, 0.0)
out['drawn_0p5pct_4to1'] = storage(2857.91, tob0, 4.0, 0.005, 0.0)
for tob_new in (2860.00, 2860.20):
    r = tob_new - tob0
    out[f'rev_TOB{tob_new}_3to1_0p5pct_wsel'] = storage(2857.91, tob_new, 3.0, 0.005, 3*r)
    out[f'rev_TOB{tob_new}_3to1_0p5pct_crest'] = storage(2858.50, tob_new, 3.0, 0.005, 3*r)
    out[f'rev_TOB{tob_new}_3to1_0p5pct_top'] = storage(tob_new, tob_new, 3.0, 0.005, 3*r)
    out[f'rev_TOB{tob_new}_shift_ft'] = 3*r
# prismoidal hand check of drawn flat basin
Lb, Wb, h = 293-8*8.2, 195-8*8.2, 6.91
L2, W2 = Lb+8*h, Wb+8*h; Lm, Wm = Lb+4*h, Wb+4*h
out['prismoid_flat_4to1_wsel'] = h/6*(Lb*Wb + L2*W2 + 4*Lm*Wm)/43560
for k, v in out.items(): print(k, '=', repr(float(v)))
print('--- held inner top outline 293x195 at raised TOB')
def storage_held(h, tob_new, s_in, slope):
    z_face = tob_new - d_edge/s_in
    xb0 = s_in*(tob_new-bot)
    z = np.maximum(z_face, bot + slope*np.clip(X - xb0, 0, None))
    return np.sum(np.clip(h - z, 0, None))*dx*dx/43560
for tob_new in (2859.20, 2860.00):
    for s_in in (4.0, 3.0):
        for st in (2853.00, 2855.00, 2857.00, 2857.91, 2858.50, tob_new):
            print('TOB', tob_new, 's_in', s_in, 'stage', st, 'V =', repr(float(storage_held(st, tob_new, s_in, 0.005))))
