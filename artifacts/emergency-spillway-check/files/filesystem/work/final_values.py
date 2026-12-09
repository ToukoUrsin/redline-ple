"""Round-2 committed values for the memo (supersedes the 60 ft east-berm option in spillway_values.py v3/v4/v5).
No intermediate rounding. Sources in memo Section 3."""
import math, numpy as np
w = {}
g = 32.2; Q = 88.4; crest = 2858.50; tob0 = 2859.20; bot = 2851.00
# (a) floor slope effect: C-9 Sect. A-A'/Basin Notes 0.5 % vs flat storage table; faces anchored on C-6 293x195 top outline
Lt, Wt, dx = 293.0, 195.0, 0.05
x = np.arange(dx/2, Lt, dx); y = np.arange(dx/2, Wt, dx); X, Y = np.meshgrid(x, y)
d = np.minimum.reduce([X, Lt-X, Y, Wt-Y])
def V(h, slope):
    z = np.maximum(tob0 - d/4.0, bot + slope*np.clip(X - 4.0*(tob0-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
w['V_wsel_flat_grid'] = V(2857.91, 0.0)
w['V_wsel_0p5pct'] = V(2857.91, 0.005)
w['short_0p5pct'] = 6.4 - w['V_wsel_0p5pct']
w['hand_wedge'] = (293-8*8.2)*(195-8*8.2)*0.005*(293-8*8.2)/2/43560
w['east_floor_el'] = bot + 0.005*(293-8*8.2)
# (b) drawn footprint with recorded top widths N 12 ft (C-9 B-B'), E 15 ft (C-9 ramp in east berm), S/W 6 ft (minimum = crest width)
def fp(Li, Wi, T, grd, tw=(12.0, 15.0, 6.0, 6.0)):
    N_, E_, S_, W_ = tw
    Lx = Li + E_ + W_ + 6*(T-grd); Wx = Wi + N_ + S_ + 6*(T-grd); return Lx, Wx, Lx*Wx, Lx*Wx/43560
w['fp_drawn_2853'] = fp(293.0, 195.0, tob0, 2853.00)
w['fp_drawn_2853_NE_only'] = fp(293.0, 195.0, tob0, 2853.00, (12.0, 15.0, 0.0, 0.0))
w['berm_fill_drawn_2853'] = tob0 - 2853.00
w['ground_min_from_4ft_fill'] = tob0 - 4.0
w['grade_from_6p5_cut'] = bot + 6.5
# (c) committed spillway: south berm, crest 2858.50, 150 ft, C 2.6, outlet blocked; TOB 2859.90
Ls, C, T = 150.0, 2.6, 2859.90
H = (Q/(C*Ls))**(2/3); WS = crest + H
w.update(Ls=Ls, H=H, WS=WS, TOB=T, TOB_min=WS+1.0, fb=T-WS, fb_still=T-2857.91, raise_=T-tob0,
         C_min=Q/(Ls*(T-1.0-crest)**1.5), H_Cmax=(Q/(math.sqrt(g)*(2/3)**1.5*Ls))**(2/3), q=Q/Ls)
w['yc'] = (w['q']**2/g)**(1/3); w['Vc'] = w['q']/w['yc']
w['S15_min'] = WS + 0.5; w['S15_short'] = w['S15_min'] - 2859.20
w['pad_clear'] = 2862.0 - WS; w['ramp_extra'] = (T - tob0)/0.06
r = T - tob0; Li = 293.0 + 8*r; Wi = 195.0 + 8*r
w['Li'] = Li; w['Wi'] = Wi
w['V_TOB_new'] = 8.021455463727968 + (57180.0 + Li*Wi)/2*r/43560
w['crest_share'] = Ls/Li
for grd in (2853.00, 2855.20, 2857.50):
    w[f'fp_rev_{grd}'] = fp(Li, Wi, T, grd)
w['spare_2855p2_ac'] = 2.04 - w['fp_rev_2855.2'][3]; w['spare_2855p2_sf'] = w['spare_2855p2_ac']*43560
w['over_2853_ac'] = w['fp_rev_2853.0'][3] - 2.04
lo, hi = 2850.0, T
for _ in range(80):
    m = (lo+hi)/2
    if fp(Li, Wi, T, m)[3] > 2.04: lo = m
    else: hi = m
w['breakeven_ground'] = hi
w['drop_2853'] = crest - 2853.00; w['drop_2855p2'] = crest - 2855.20
# east-berm 60 ft option of round 1 (withdrawn) - footprint with recorded top widths
r1 = 2860.20 - tob0
w['fp_round1_2853'] = fp(293.0+8*r1, 195.0+8*r1, 2860.20, 2853.00)
if __name__ == '__main__':
    for k, v in w.items(): print(k, '=', repr(v))
