"""Round-2 G-4 disposition geometry (memo Sections 4-6). No rounding. Run: python3 round2_design.py
Inputs: C-6 inner top-of-berm 293 x 195 ft, TOB 2,859.20 ft, interior 4H:1V, exterior 3H:1V; C-9 bottom 2,851.00 ft,
0.5 % floor slope note, berm top widths: north 12 ft (C-9 B-B'), east 15 ft ramp (C-9 Access Ramp detail);
spillway crest 2,858.50 ft (C-9, MDS D-2); Q = 88.4 cfs (MDS App. C-2/D-1); Parcel E 2.04 ac (FM-26-100290 Sh 4).
South and west berm top widths are not recorded on C-6/C-9."""
import numpy as np, math
g = 32.2; Q = 88.4; crest = 2858.50; tob0 = 2859.20; bot = 2851.00
Lt, Wt = 293.0, 195.0
R = {}
# 1. floor-slope storage effect (faces anchored at C-6 top-of-berm outline)
dx = 0.05
x = np.arange(dx/2, Lt, dx); y = np.arange(dx/2, Wt, dx); X, Y = np.meshgrid(x, y)
d = np.minimum.reduce([X, Lt-X, Y, Wt-Y])
def V(h, slope):
    z = np.maximum(tob0 - d/4.0, bot + slope*np.clip(X - 4.0*(tob0-bot), 0, None))
    return float(np.sum(np.clip(h - z, 0, None))*dx*dx/43560)
R['V_wsel_flat'] = V(2857.91, 0.0); R['V_wsel_0p5pct'] = V(2857.91, 0.005)
R['shortfall_0p5pct'] = 6.4 - R['V_wsel_0p5pct']
R['V_crest_0p5pct'] = V(2858.50, 0.005); R['V_2853_0p5pct'] = V(2853.00, 0.005)
R['east_floor_el_0p5pct'] = bot + 0.005*(Lt - 2*4.0*(tob0-bot))
# 2. spillway on south berm
Ls, C = 150.0, 2.6
H = (Q/(C*Ls))**(2/3); WS = crest + H; TOB = 2859.90
R.update(H=H, WS=WS, TOB_min=WS+1.0, fb=TOB-WS, fb_wsel=TOB-2857.91, raise_=TOB-tob0,
         C_min_1ft=Q/(Ls*(TOB-1.0-crest)**1.5),
         H_Cmax=(Q/(math.sqrt(g)*(2/3)**1.5*Ls))**(2/3), q=Q/Ls)
R['yc'] = (R['q']**2/g)**(1/3); R['Vc'] = R['q']/R['yc']
R['S15_min'] = WS + 0.5; R['S15_clear_at_2859p20'] = 2859.20 - WS
R['pad_clear'] = 2862.0 - WS; R['ramp_extra'] = (TOB - tob0)/0.06
R['crest_frac_south_berm'] = Ls / Lt
# 3. footprint: inner top line moves out 4*raise each side (inner 4H:1V continued); exterior 3H:1V to ground
r = TOB - tob0
for grd in (2853.00, 2857.50):
    for tw in ((12.0, 15.0, 6.0, 0.0), (12.0, 15.0, 6.0, 6.0)):
        N_, E_, S_, W_ = tw
        Lx = Lt + 8*r + E_ + W_ + 6*(TOB - grd); Wx = Wt + 8*r + N_ + S_ + 6*(TOB - grd)
        R[f'fp_g{grd}_tw{tw}'] = (Lx, Wx, Lx*Wx, Lx*Wx/43560, Lx*Wx/43560 - 2.04)
    Lx0 = Lt + 15 + 6*(tob0-grd); Wx0 = Wt + 12 + 6*(tob0-grd)
    R[f'fp_drawn_g{grd}_N12E15'] = (Lx0, Wx0, Lx0*Wx0/43560, Lx0*Wx0/43560 - 2.04)
R['implied_exist_grade_from_6p5ft_cut'] = bot + 6.5
for k, v in R.items(): print(k, '=', repr(v))
