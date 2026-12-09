"""Round-2 committed basin envelope vs Parcel E (FM-26-100290 Sh 4: 2.04 ac). No rounding.
Interior (storage) geometry from final_design.py: inner top-of-berm 288.8 x 190.8 ft at TOB 2,859.90 ft, interior 3H:1V,
flat floor 2,851.00 ft (meets MDS D-2 at every stage).
Berm top widths: N = 15 ft ramp notch + 12 ft maintenance path (C-9 B-B') = 27 ft; S = 6 ft (spillway crest width, C-9);
E = 6 ft, W = 6 ft (not recorded; 6 ft minimum taken = crest width). Exterior 3H:1V (C-6) to existing ground g.
Drawn-ramp displacement in the drawn basin is also computed (ramp 15 ft at 6 % on the interior face)."""
import numpy as np, json
T = 2859.90; Li, Wi = 288.8, 190.8
N_, S_, E_, W_ = 27.0, 6.0, 6.0, 6.0
out = {}
def env(g):
    L = Li + E_ + W_ + 6*(T-g); W = Wi + N_ + S_ + 6*(T-g); return [L, W, L*W, L*W/43560, L*W/43560 - 2.04]
for g in (2853.00, 2855.20, 2857.50):
    out[f'env_{g}'] = env(g)
lo, hi = 2850.0, T
for _ in range(80):
    m = (lo+hi)/2
    if env(m)[3] > 2.04: lo = m
    else: hi = m
out['breakeven_ground'] = hi
# drawn ramp displacement in drawn basin (C-6 293x195, TOB 2,859.20, 4H:1V, flat floor), ramp along east face from NE corner south
T0, bot, s = 2859.20, 2851.00, 4.0; L, W = 293.0, 195.0; dx = 0.1
x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
d = np.minimum.reduce([X, L-X, Y, W-Y]); z0 = np.maximum(T0 - d/s, bot)
Lr = (T0-bot)/0.06
zr = np.where(Y <= Lr, T0 - 0.06*Y, -1e9)           # ramp descends south from NE corner
de = L - X; d1 = s*(T0 - zr)
ramp = np.where(de <= d1 + 15.0, zr, zr - (de - d1 - 15.0)/s)
z1 = np.maximum(z0, ramp)
V = lambda z, h: float(np.sum(np.clip(h-z, 0, None))*dx*dx/43560)
out['drawn_ramp_len'] = Lr
out['drawn_V_wsel_noramp'] = V(z0, 2857.91); out['drawn_V_wsel_ramp'] = V(z1, 2857.91)
out['drawn_ramp_displaced'] = out['drawn_V_wsel_noramp'] - out['drawn_V_wsel_ramp']
out['drawn_short_with_ramp'] = 6.4 - out['drawn_V_wsel_ramp']
for k, v in out.items(): print(k, '=', repr(v))
R = json.load(open('final_design_values.json')); R.update(out); json.dump(R, open('final_design_values.json', 'w'), indent=1)
