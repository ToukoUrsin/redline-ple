# SUPERSEDED IN PART: v3/v4/v5 (60 ft east-berm spillway, TOB 2,860.20 ft) were the round-1 option, withdrawn in memo rev. See final_design.py.
"""Desert Sage Ranch Ph 3 - emergency spillway check (G-4). All inputs are record values; see SRC tags.
No intermediate rounding. Run: python3 spillway_values.py"""
import math, json
g = 32.2                                   # ft/s2, HGL worksheet Junction Losses A26
# Sheet C-9 (DSR_Ph3_Improvement_Plans_C1-C9.pdf)
bottom, wsel, crest, tob = 2851.00, 2857.91, 2858.50, 2859.20   # ft
L_weir, B_weir = 20.0, 6.0                 # ft
grade_beyond = 2853.00                     # ft, spillway detail
ext_slope = 3.0                            # H:1V, C-6
el = [2851, 2852, 2853, 2854, 2855, 2856, 2857, 2857.91, 2858.5, 2859.2]
A = [29450, 32380, 35420, 38600, 41910, 45340, 48900, 52250, 54480, 57180]  # sf, C-9 storage table
Qin = 88.4                                  # cfs, MDS App C-2 / D-1; Hydrology WS Peak Flows B13; HGL R14
Q_D2_crest = 41.5                           # cfs, MDS App D-2 at 2858.50
v = {}
cum = 0.0; stor = {}
for i in range(1, len(el)):
    cum += (A[i] + A[i-1]) / 2 * (el[i] - el[i-1]) / 43560
    stor[el[i]] = cum
v['stor_wsel_acft'] = stor[2857.91]; v['stor_crest_acft'] = stor[2858.5]; v['stor_tob_acft'] = stor[2859.2]
v['crest_minus_wsel'] = crest - wsel; v['tob_minus_crest'] = tob - crest; v['tob_minus_wsel'] = tob - wsel
Cmax = math.sqrt(g) * (2/3)**1.5           # theoretical upper bound broad-crested weir coefficient (ft^0.5/s)
v['Cmax'] = Cmax
H_avail = tob - crest
v['Qcap_tob'] = Cmax * L_weir * H_avail**1.5
v['Qcap_pct'] = v['Qcap_tob'] / Qin * 100
def H(Q, L=L_weir): return (Q / (Cmax * L))**(2/3)
v['H_blocked'] = H(Qin); v['WS_blocked'] = crest + v['H_blocked']; v['over_tob_blocked'] = v['WS_blocked'] - tob
v['Q_net_D2'] = Qin - Q_D2_crest
v['H_D2'] = H(v['Q_net_D2']); v['WS_D2'] = crest + v['H_D2']; v['over_tob_D2'] = v['WS_D2'] - tob
v['L_zero_fb'] = Qin / (Cmax * H_avail**1.5)
v['L_crest_at_wsel_1ft_fb'] = Qin / (Cmax * (tob - 1.0 - wsel)**1.5)
v['TOB_req'] = {L: crest + H(Qin, L) + 1.0 for L in (20, 30, 40, 50, 60)}
v['yc'] = ((Qin / L_weir)**2 / g)**(1/3); v['Vc'] = (Qin / L_weir) / v['yc']
drop = crest - grade_beyond; v['drop'] = drop
v['run_h'] = ext_slope * drop; v['run_slope'] = drop * math.sqrt(1 + ext_slope**2)
v['run_plus_crest'] = v['run_h'] + B_weir
# outlet: 12in x 18in orifice, centre 2851.50 (C-9 outlet detail)
c = 2851.50; Ao = 1.0 * 1.5
v['ratio_orifice'] = math.sqrt((2857.91 - c) / (2853.00 - c)); v['ratio_D2'] = 27.9 / 4.9
v['Cd_req_2853'] = 4.9 / (Ao * math.sqrt(2 * g * (2853.00 - c)))
v['Cd_req_wsel'] = 27.9 / (Ao * math.sqrt(2 * g * (2857.91 - c)))
Ap = math.pi * 1.25**2
v['Q30_full'] = 1.486 / 0.013 * Ap * (2.5/4)**(2/3) * 0.0025**0.5   # n=0.013 HGL Inputs B28, S=0.25% C-9
# footprint, current geometry
top = 293 * 195; ext = (293 + 2*ext_slope*(tob-grade_beyond)) * (195 + 2*ext_slope*(tob-grade_beyond))
v['top_ac'] = top / 43560; v['ext_ac'] = ext / 43560; v['parcelE_resid_ac'] = 2.04 - ext / 43560
v['vol_crest_tob_cf'] = (stor[2859.2] - stor[2858.5]) * 43560
v['imp_weighted'] = (9.6*42 + 12.4*44 + 10.8*41 + 7.2*40) / 40
v['prelim_subQ_sum'] = sum(round(a*cc*i, 1) for a, cc, i in [(8,.72,4.72),(9.2,.71,4.35),(8.6,.7,4.53),(7.4,.72,4.19),(6.8,.71,4.72)])
v['V_full_60'] = Qin / (math.pi * 2.5**2)
v['S15_fb_spill'] = 2859.20 - v['WS_D2']
if __name__ == '__main__':
    for k, val in v.items(): print(k, '=', repr(val))
# Outlet as detailed on C-9, absolute upper bound (Cd = 1.0) at crest stage
v2 = {}
v2['Qorif_Cd1_crest'] = 1.0 * Ao * math.sqrt(2 * g * (crest - c))
v2['Q_net_orif'] = Qin - v2['Qorif_Cd1_crest']
v2['H_orif'] = H(v2['Q_net_orif']); v2['WS_orif'] = crest + v2['H_orif']; v2['over_tob_orif'] = v2['WS_orif'] - tob
v2['margin_acft'] = stor[2857.91] - 6.4; v2['margin_cf'] = v2['margin_acft'] * 43560
v2['stor_wsel_to_crest'] = stor[2858.5] - stor[2857.91]
v2['L_D2_zero_fb'] = v['Q_net_D2'] / (Cmax * H_avail**1.5)
v2['TOB_req_D2_L20'] = crest + v['H_D2'] + 1.0
v2['prelim_vs_struct'] = 8.1 - stor[2859.2]
v2['HGL_tw_rise_blocked'] = v['WS_blocked'] - 2857.91
if __name__ == '__main__':
    for k, val in v2.items(): print(k, '=', repr(val))
# Directed revision: crest 2858.50 unchanged, crest length 60 ft, design Q 88.4 cfs outlet blocked, C = 2.6 (lower bound)
v3 = {}
C_des = 2.6; L_new = 60.0; TOB_new = 2860.20
v3['H_new_C26'] = (Qin / (C_des * L_new))**(2/3)
v3['WS_new_C26'] = crest + v3['H_new_C26']
v3['TOB_min_new'] = v3['WS_new_C26'] + 1.0
v3['fb_new'] = TOB_new - v3['WS_new_C26']
v3['fb_new_vs_wsel'] = TOB_new - wsel
v3['raise'] = TOB_new - tob
v3['q_unit'] = Qin / L_new
v3['H_new_Cmax'] = (Qin / (Cmax * L_new))**(2/3)
v3['S15_rim_min'] = v3['WS_new_C26'] + 0.5
v3['S15_fb_at_2859p20'] = 2859.20 - v3['WS_new_C26']
v3['H_exist_C26'] = (Qin / (C_des * 20))**(2/3); v3['WS_exist_C26'] = crest + v3['H_exist_C26']
v3['Qcap_exist_C26'] = C_des * 20 * H_avail**1.5
v3['L_C26_zero_fb'] = Qin / (C_des * H_avail**1.5)
v3['Qorif_Cd06_wsel'] = 0.6 * Ao * math.sqrt(2*g*(wsel - c))
v3['Qorif_Cd06_crest'] = 0.6 * Ao * math.sqrt(2*g*(crest - c))
v3['Qorif_Cd06_2853'] = 0.6 * Ao * math.sqrt(2*g*(2853.0 - c))
if __name__ == '__main__':
    for k, val in v3.items(): print(k, '=', repr(val))
v4 = {}
v4['C_min_for_1ft_fb_L60_TOB2860p20'] = Qin / (L_new * (TOB_new - 1.0 - crest)**1.5)
v4['ramp_extra_len_ft'] = (TOB_new - tob) / 0.06
v4['pad_min_minus_WSnew'] = 2862.0 - v3['WS_new_C26']
v4['pad_min_minus_WS_blocked_exist'] = 2862.0 - v['WS_blocked']
v4['drop_new_crest_to_grade'] = crest - grade_beyond
v4['apron_area_sf'] = 15*20; v4['apron_SY'] = 15*20/9
v4['Cd06_crest_shortfall_vs_D2'] = Q_D2_crest - v3['Qorif_Cd06_crest']
if __name__ == '__main__':
    for k, val in v4.items(): print(k, '=', repr(val))
v5 = {}
_r = TOB_new - tob; _e = ext_slope * (TOB_new - grade_beyond)
v5['ext_footprint_raised_sf'] = (293 + 2*4*_r + 2*_e) * (195 + 2*4*_r + 2*_e)
v5['ext_footprint_raised_ac'] = v5['ext_footprint_raised_sf'] / 43560
v5['parcelE_residual_ac'] = 2.04 - v5['ext_footprint_raised_ac']
if __name__ == '__main__':
    for k, val in v5.items(): print(k, '=', repr(val))
