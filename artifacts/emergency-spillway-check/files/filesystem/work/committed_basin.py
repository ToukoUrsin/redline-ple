"""ROUND-2 COMMITTED BASIN (memo Sections 5-6). No rounding.
Interior: top of berm (TOB) 2,859.90 ft; inner top-of-berm length 288.8 ft (E-W); inner width W solved and rounded UP to whole ft;
interior 3H:1V; flat floor 2,851.00 ft (C-9 storage table / MDS App. D-2 geometry).
Maintenance ramp 15 ft wide at 6 % (C-9 Access Ramp detail) on the NORTH interior face, descending west from the gate at the
NE corner (Parcel E's only street frontage on FM-26-100290 Sh 4 is the Local Street Loop on the north); ramp fill side slope 3H:1V.
Criterion: storage >= MDS App. D-2 at every tabulated stage WITH the ramp in place.
Envelope: berm top widths N 12 ft (C-9 B-B' maintenance path), S 6 ft (spillway crest width, C-9), E 6 ft and W 6 ft
(not recorded on C-6/C-9; 6 ft minimum taken = crest width); exterior 3H:1V (C-6) to existing ground g. Parcel E = 2.04 ac."""
import numpy as np, json
T, bot, s = 2859.90, 2851.00, 3.0
L = 288.8
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
Lr = (T - bot)/0.06
def surface(W, dx):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, L-X, Y, W-Y]); z0 = np.maximum(T - d/s, bot)
    run = L - X                                    # distance west of the NE corner
    zr = np.where(run <= Lr, T - 0.06*run, -1e9)   # ramp crown elevation
    dn = Y                                         # distance south of north inner top-of-berm line
    d1 = s*(T - zr)
    ramp = np.where(dn <= d1 + 15.0, zr, zr - (dn - d1 - 15.0)/s)
    return z0, np.maximum(z0, ramp)
def storage(W, dx, ramp=True):
    z0, z1 = surface(W, dx); z = z1 if ramp else z0
    return {h: float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560) for h in list(D2) + [T]}
lo, hi = 185.0, 240.0
for _ in range(16):
    m = (lo+hi)/2
    V = storage(m, 0.2)
    if all(V[h] >= D2[h] for h in D2): hi = m
    else: lo = m
W = float(np.ceil(hi))
V = storage(W, 0.05); V0 = storage(W, 0.05, ramp=False)
out = {'inner_top_W_solved': hi, 'inner_top_W_design': W, 'inner_top_L': L, 'ramp_len': Lr}
for h in V: out[f'V_{h}'] = V[h]; out[f'Vnoramp_{h}'] = V0[h]
for h in D2: out[f'margin_{h}'] = V[h] - D2[h]
out['ramp_displaced_wsel'] = V0[2857.91] - V[2857.91]
def env(g):
    Lx = L + 6 + 6 + 6*(T - g); Wx = W + 12 + 6 + 6*(T - g)
    return [Lx, Wx, Lx*Wx, Lx*Wx/43560, 2.04 - Lx*Wx/43560, (2.04 - Lx*Wx/43560)*43560]
for g in (2853.00, 2855.20, 2857.50): out[f'env_{g}'] = env(g)
lo2, hi2 = 2850.0, T
for _ in range(80):
    m = (lo2+hi2)/2
    if env(m)[3] > 2.04: lo2 = m
    else: hi2 = m
out['breakeven_ground'] = hi2
out['bottom_L'] = L - 2*s*(T - bot); out['bottom_W'] = W - 2*s*(T - bot)
# prismoid hand check (no ramp) at WSEL
Lb, Wb, hh = out['bottom_L'], out['bottom_W'], 2857.91 - bot
out['prismoid_noramp_wsel'] = hh/6*(Lb*Wb + (Lb+2*s*hh)*(Wb+2*s*hh) + 4*(Lb+s*hh)*(Wb+s*hh))/43560
for k, v in out.items(): print(k, '=', repr(v))
R = json.load(open('final_design_values.json'))
R = {k: v for k, v in R.items() if not k.startswith('cb_')}
R.update({'cb_' + k: v for k, v in out.items()}); json.dump(R, open('final_design_values.json', 'w'), indent=1)
# envelope at the County vertical-control monument elevation (S1/4 cor. Sec. 27, C-1 datum note) as low-ground case
out2 = {'env_2852.14': env(2852.14)}
print('env_2852.14 =', repr(out2['env_2852.14']))
R = json.load(open('final_design_values.json')); R['cb_env_2852.14'] = out2['env_2852.14']; json.dump(R, open('final_design_values.json', 'w'), indent=1)
