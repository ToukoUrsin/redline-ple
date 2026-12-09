"""Second-round checks: (1) storage effect of the 0.5% bottom slope (C-9 Sect. A-A', Basin Notes);
(2) footprint of current and revised basin vs Parcel E 2.04 ac (FM-26-100290 Sh 4);
(3) revised spillway on south berm. Grid integration, no rounding."""
import numpy as np, math
Ltop, Wtop, tob = 293.0, 195.0, 2859.20        # C-6 / C-9 inside top-of-berm dims
bot, s_in = 2851.00, 4.0
Lb = Ltop - 2*s_in*(tob-bot); Wb = Wtop - 2*s_in*(tob-bot)   # bottom 227.4 x 129.4 (C-9 B-B' 129 ft)
dx = 0.1
x = np.arange(-(Ltop-Lb)/2+dx/2, Lb+(Ltop-Lb)/2, dx); y = np.arange(-(Wtop-Wb)/2+dx/2, Wb+(Wtop-Wb)/2, dx)
X, Y = np.meshgrid(x, y)
dxo = np.maximum(np.maximum(-X, X-Lb), 0); dyo = np.maximum(np.maximum(-Y, Y-Wb), 0)
d_out = np.maximum(dxo, dyo)                         # horizontal distance outside bottom rectangle (slope faces)
def vol(h, slope):
    zb = bot + slope*np.clip(X, 0, Lb)               # bottom plane rising east from outlet (west end) at 'slope'
    z = np.where(d_out > 0, bot + slope*np.clip(X,0,Lb) + d_out/s_in, zb) if slope else bot + d_out/s_in
    return np.sum(np.clip(h - z, 0, None))*dx*dx/43560
r = {}
r['bottom_L'] = Lb; r['bottom_W'] = Wb
r['V_flat_wsel'] = vol(2857.91, 0.0); r['V_slope_wsel'] = vol(2857.91, 0.005)
r['loss_acft'] = r['V_flat_wsel'] - r['V_slope_wsel']
r['shortfall_vs_6p4'] = 6.4 - r['V_slope_wsel']
r['east_end_bottom'] = bot + 0.005*Lb
# footprints: inside top dims grow 2*s_in*raise; berm top widths N 12 ft (C-9 B-B'), E 15 ft (ramp in east berm, C-9),
# S and W top width not recorded -> 0 (lower bound); exterior 3H:1V to ground.
def fp(tob_new, ground, topw_N=12.0, topw_E=15.0, topw_S=0.0, topw_W=0.0):
    rr = tob_new - tob
    L = Ltop + 2*s_in*rr + topw_E + topw_W + 2*3*(tob_new-ground)
    W = Wtop + 2*s_in*rr + topw_N + topw_S + 2*3*(tob_new-ground)
    return L, W, L*W, L*W/43560
for g in (2853.00, 2857.50):
    r[f'fp_current_ground{g}'] = fp(2859.20, g)
    r[f'fp_rev_ground{g}'] = fp(2860.00, g, topw_S=6.0)
# revised spillway: south berm, crest 2858.50, L=100 ft, C=2.6, Q=88.4 cfs outlet blocked
C, L, Q = 2.6, 100.0, 88.4
H = (Q/(C*L))**(2/3); r['H'] = H; r['WS'] = 2858.50 + H; r['TOB_min'] = r['WS'] + 1.0
r['fb_at_2860'] = 2860.00 - r['WS']; r['raise'] = 2860.00 - tob
r['H_Cmax'] = (Q/(math.sqrt(32.2)*(2/3)**1.5*L))**(2/3)
r['q_unit'] = Q/L; r['yc'] = ((Q/L)**2/32.2)**(1/3); r['Vc'] = (Q/L)/r['yc']
r['C_min_1ft'] = Q/(L*(2860.00-1.0-2858.50)**1.5)
r['S15_min'] = r['WS'] + 0.5; r['ramp_extra'] = (2860.00-tob)/0.06
r['pad_clear'] = 2862.0 - r['WS']
r['drop_2853'] = 2858.50-2853.00
for k, v in r.items(): print(k, '=', repr(v))
# Variant holding the C-6 top-of-berm outline fixed (faces anchored at top); sloped bottom only raises the floor
zf = tob - (np.maximum(np.maximum(-(X-(-(Ltop-Lb)/2)), 0)*0, 0))  # placeholder
dist_in = np.minimum.reduce([X+(Ltop-Lb)/2, (Lb+(Ltop-Lb)/2)-X, Y+(Wtop-Wb)/2, (Wb+(Wtop-Wb)/2)-Y])  # distance inside top outline
z_face = tob - dist_in/s_in
z_bot = bot + 0.005*np.clip(X, 0, Lb)
z_held = np.maximum(z_face, z_bot)
z_flat = np.maximum(z_face, bot)
Vh = np.sum(np.clip(2857.91 - z_held, 0, None))*dx*dx/43560
Vf = np.sum(np.clip(2857.91 - z_flat, 0, None))*dx*dx/43560
print('V_flat_heldtop =', repr(Vf)); print('V_slope_heldtop =', repr(Vh)); print('loss_heldtop =', repr(Vf-Vh)); print('shortfall_heldtop_vs_6p4 =', repr(6.4-Vh))
print('hand_check_bottom_area_x_mean_rise_acft =', repr(Lb*Wb*0.005*Lb/2/43560))
# footprint with 6 ft top width on S and W, current geometry, ground 2853
L=Ltop+15+6+2*3*(tob-2853.0); W=Wtop+12+6+2*3*(tob-2853.0); print('fp_current_alltop_2853 =', repr((L,W,L*W/43560)))
# Option: top-of-berm outline held, interior 3H:1V, bottom 0.5% rising east from 2851.00 at outlet
for s in (3.0,):
    Lb3 = Ltop - 2*s*(tob-bot)
    z_face3 = tob - dist_in/s
    z_b3 = bot + 0.005*np.clip(X + (Ltop-Lb)/2 - (Ltop-Lb3)/2, 0, Lb3)
    V3 = np.sum(np.clip(2857.91 - np.maximum(z_face3, z_b3), 0, None))*dx*dx/43560
    print('V_slope_3to1_heldtop =', repr(V3), 'surplus_vs_6p4 =', repr(V3-6.4))
# long-crest option on south berm, crest at WSEL 2857.91, TOB held 2859.20
for L in (217.7117757937849, 240.0):
    H = (88.4/(2.6*L))**(2/3); print('L', L, 'H =', repr(H), 'WS =', repr(2857.91+H), 'fb =', repr(2859.20-2857.91-H))
