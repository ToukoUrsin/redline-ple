"""ROUND-2 COMMITTED G-4 DESIGN (supersedes the 60 ft east-berm / TOB 2,860.20 ft option of round 1).
No intermediate rounding. Sources in memo Section 3.
Basin: drawn exterior toe held (no footprint growth); top of berm raised 2,859.20 -> 2,859.90 ft; exterior 3H:1V (C-6) held,
so the inner top-of-berm line moves inward 3 x 0.70 ft each side; interior slopes 3H:1V (from 4H:1V); floor FLAT at 2,851.00 ft
(C-9 storage table / MDS App. D-2 geometry; the 0.5 % floor note is deleted). Berm top widths: N 12 ft (C-9 B-B'),
E 15 ft (C-9 ramp in east berm), S 6 ft (= spillway crest width, C-9), W 6 ft (not recorded; minimum taken = 6 ft).
Spillway: south berm, crest 2,858.50 ft, 150 ft long, 6 ft wide; Q = 88.4 cfs with outlet blocked; C = 2.6."""
import numpy as np, math, datetime as dt
out = {}
g = 32.2; Q = 88.4; crest = 2858.50; tob0 = 2859.20; T = 2859.90; bot = 2851.00
D2 = {2853.00: 1.49, 2855.00: 3.26, 2857.00: 5.34, 2857.91: 6.40, 2858.50: 7.12}
dx = 0.05
def grid(L, W):
    x = np.arange(dx/2, L, dx); y = np.arange(dx/2, W, dx); X, Y = np.meshgrid(x, y)
    return X, np.minimum.reduce([X, L-X, Y, W-Y])
# 1. drawn basin: flat vs 0.5 % floor (C-6 293 x 195 inner top, 4H:1V)
X, d = grid(293.0, 195.0)
def Vd(h, slope):
    z = np.maximum(tob0 - d/4.0, bot + slope*np.clip(X - 4.0*(tob0-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
out['drawn_flat_V_wsel'] = Vd(2857.91, 0.0)
out['drawn_0p5_V_wsel'] = Vd(2857.91, 0.005)
out['drawn_0p5_short'] = 6.4 - out['drawn_0p5_V_wsel']
out['drawn_0p5_wedge_hand'] = (293-8*8.2)*(195-8*8.2)*0.005*(293-8*8.2)/2/43560
# 2. revised basin
sh = 3*(T - tob0); Li = 293.0 - 2*sh; Wi = 195.0 - 2*sh
out['rev_inner_top_L'] = Li; out['rev_inner_top_W'] = Wi
out['rev_bottom_L'] = Li - 2*3*(T-bot); out['rev_bottom_W'] = Wi - 2*3*(T-bot)
X2, d2 = grid(Li, Wi)
z2 = np.maximum(T - d2/3.0, bot)
for h in list(D2) + [T]:
    v = float(np.sum(np.clip(h - z2, 0, None))*dx*dx/43560)
    out[f'rev_V_{h}'] = v
    if h in D2: out[f'rev_margin_{h}'] = v - D2[h]
# prismoid hand check of revised at WSEL
Lb, Wb, hh = out['rev_bottom_L'], out['rev_bottom_W'], 2857.91 - bot
A1 = Lb*Wb; A2 = (Lb+6*hh)*(Wb+6*hh); Am = (Lb+3*hh)*(Wb+3*hh)
out['rev_V_wsel_prismoid'] = hh/6*(A1 + A2 + 4*Am)/43560
# 3. spillway
Ls, C = 150.0, 2.6
H = (Q/(C*Ls))**(2/3); WS = crest + H
out.update(Ls=Ls, H=H, WS=WS, TOB_min=WS + 1.0, fb=T - WS, fb_still=T - 2857.91, raise_=T - tob0,
           C_min=Q/(Ls*(T - 1.0 - crest)**1.5), H_Cmax=(Q/(math.sqrt(g)*(2/3)**1.5*Ls))**(2/3), q=Q/Ls)
out['yc'] = (out['q']**2/g)**(1/3); out['Vc'] = out['q']/out['yc']
out['crest_share_of_inner_top_L'] = Ls/Li
out['S15_min'] = WS + 0.5; out['S15_raise_needed'] = out['S15_min'] - 2859.20
out['pad_clear'] = 2862.0 - WS
out['ramp_len_new'] = (T - bot)/0.06; out['ramp_len_old'] = (tob0 - bot)/0.06
# 4. footprint (held drawn toe), recorded / minimum top widths
def toe(grd, tb):
    Lx = 293.0 + 15 + 6 + 6*(tb - grd) - 6*(tb - tob0) + 6*(tb - tob0)  # held toe == drawn toe
    Wx = 195.0 + 12 + 6 + 6*(tb - grd) - 6*(tb - tob0) + 6*(tb - tob0)
    return Lx, Wx
for grd in (2853.00, 2855.20, 2857.50):
    Lx = 293.0 + 15 + 6 + 6*(tob0 - grd); Wx = 195.0 + 12 + 6 + 6*(tob0 - grd)
    out[f'toe_{grd}'] = (Lx, Wx, Lx*Wx, Lx*Wx/43560, 2.04 - Lx*Wx/43560, (2.04 - Lx*Wx/43560)*43560)
    out[f'drop_crest_to_{grd}'] = crest - grd
    out[f'run_3to1_{grd}'] = 3*(crest - grd)
# round-1 option footprint (withdrawn)
r1 = 2860.20 - tob0; Lr = 293 + 8*r1 + 21 + 6*(2860.20 - 2853.0); Wr = 195 + 8*r1 + 18 + 6*(2860.20 - 2853.0)
out['round1_fp_2853'] = (Lr, Wr, Lr*Wr/43560, Lr*Wr/43560 - 2.04)
# 5. schedule arithmetic
def bdays(a, b, hol=()):
    n = 0; x = a
    while x < b:
        x += dt.timedelta(1)
        if x.weekday() < 5 and x not in hol: n += 1
    return n
def add_bdays(a, k, hol=()):
    x = a; n = 0
    while n < k:
        x += dt.timedelta(1)
        if x.weekday() < 5 and x not in hol: n += 1
    return x
out['bdays_1130_to_1218'] = bdays(dt.date(2026, 11, 30), dt.date(2026, 12, 18))
out['plus20_weekdays'] = str(add_bdays(dt.date(2026, 11, 30), 20))
out['plus20_weekdays_less_1225'] = str(add_bdays(dt.date(2026, 11, 30), 20, (dt.date(2026, 12, 25),)))
for k, v in out.items(): print(k, '=', repr(v))
import json
json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in out.items()}, open('final_design_values.json', 'w'), indent=1)
# frictionless upper bound of chute toe velocity (energy: crest specific energy 1.5*yc + drop), bounding case ground 2853.00
out['E_crest'] = 1.5*out['yc']
out['V_toe_upper_2853'] = math.sqrt(2*g*(out['drop_crest_to_2853.0'] + out['E_crest']))
out['y_toe_upper_2853'] = out['q']/out['V_toe_upper_2853']
out['wedge_0p5_cf'] = out['drawn_0p5_short']*43560
out['inner_slope_shift_each_side'] = sh
json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in out.items()}, open('final_design_values.json', 'w'), indent=1)
for k in ('E_crest','V_toe_upper_2853','y_toe_upper_2853','wedge_0p5_cf','inner_slope_shift_each_side'): print(k, '=', repr(out[k]))
