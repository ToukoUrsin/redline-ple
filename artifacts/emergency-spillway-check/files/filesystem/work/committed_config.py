"""Committed G-4 configuration (memo round 2). No rounding. Inputs and sources in memo Section 3.
Basin: flat floor 2,851.00 ft (C-9 storage table / MDS App. D-2 geometry), interior 4H:1V continued to the raised
top of berm, so storage below 2,859.20 ft is exactly the C-9 table (= D-2 at every stage). TOB 2,859.90 ft.
Spillway: south berm, crest 2,858.50 ft, 150 ft long, 6 ft wide, Q = 88.4 cfs outlet blocked, C = 2.6.
Berm top widths: N 12 ft (C-9 B-B'), E 15 ft (C-9 ramp), S 6 ft (spillway crest width), W 6 ft (not recorded; minimum taken = crest width).
Exterior 3H:1V (C-6) to existing ground g (conflicting records -> evaluated as a function of g)."""
import math
Q, C, Ls, crest, TOB, tob0 = 88.4, 2.6, 150.0, 2858.50, 2859.90, 2859.20
g = 32.2
out = {}
H = (Q/(C*Ls))**(2/3); WS = crest + H
out.update(H=H, WS=WS, TOB_min=WS+1.0, fb=TOB-WS, fb_still=TOB-2857.91, raise_=TOB-tob0,
           C_min_for_1ft=Q/(Ls*(TOB-1.0-crest)**1.5), H_Cmax=(Q/(math.sqrt(g)*(2/3)**1.5*Ls))**(2/3),
           q=Q/Ls)
out['yc'] = (out['q']**2/g)**(1/3); out['Vc'] = out['q']/out['yc']
out['S15_min'] = WS + 0.5; out['S15_short_at_2859p20'] = out['S15_min'] - 2859.20
out['pad_clear'] = 2862.0 - WS; out['ramp_extra'] = (TOB - tob0)/0.06
out['crest_share_of_south_berm'] = Ls/(293.0 + 8*(TOB-tob0))
r = TOB - tob0
Li = 293.0 + 8*r; Wi = 195.0 + 8*r
out['inner_top_L'] = Li; out['inner_top_W'] = Wi
# storage above 2859.20 (prismoidal on the 4H:1V faces) - added freeboard volume
A1 = 57180.0; A2 = Li*Wi
out['V_TOB_new_acft'] = 8.021455463727968 + (A1 + A2)/2*r/43560
def fp(grd):
    Lx = Li + 15 + 6 + 6*(TOB-grd); Wx = Wi + 12 + 6 + 6*(TOB-grd)
    return Lx, Wx, Lx*Wx/43560
for grd in (2853.00, 2854.00, 2855.20, 2856.00, 2857.50):
    out[f'fp_ground_{grd}'] = fp(grd) + (fp(grd)[2]-2.04,)
lo, hi = 2850.0, 2859.9
for _ in range(80):
    m = (lo+hi)/2
    if fp(m)[2] > 2.04: lo = m
    else: hi = m
out['breakeven_ground_el'] = hi
out['berm_height_drawn_over_2853'] = tob0 - 2853.00
out['grade_implied_by_max_fill_4ft'] = tob0 - 4.0
out['grade_implied_by_max_cut_6p5ft'] = 2851.00 + 6.5
out['drop_crest_to_2853'] = crest - 2853.00
for k, v in out.items(): print(k, '=', repr(v))
