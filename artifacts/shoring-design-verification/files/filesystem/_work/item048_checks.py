"""Item 048 - independent re-check of Kesterline 31-SH-B Rev.2 (KE-L-2026-0713).
Units: ft, pcf, psf, lb/ft, ft-lb/ft. Elevations NAVD88 ft."""
import math
gw = 62.4
q = 250.0                      # surcharge, Rev.1 4.1 (RFI 058)
g_fill, g_clay = 118.0, 120.0  # GIR Table 6-1
WT, TOC, TOA = 742.0, 738.0, 720.0   # GIR 7.1, 6.3, 6.4
TOP, SG, ANC = 750.0, 726.0, 745.5
Ka_f, Ka_c = 0.307, 0.390      # Rev.1 3.2 (phi' 32 / 26) - NOT in GIR
R = {}

# ---------- R2.3 layered effective stress + water -------------
def sv_eff(z):  # effective vertical stress incl. surcharge at elevation z (behind wall)
    s = q
    top = TOP
    layers = [(TOP, WT, g_fill), (WT, TOC, g_fill - gw), (TOC, SG - 100, g_clay - gw)]
    for a, b, g in layers:
        lo = max(b, z)
        if lo < a:
            s += (a - lo) * g
        if z >= b:
            break
    return s
def pa(z):
    return (Ka_f if z > TOC else Ka_c) * sv_eff(z)
N = 24000
dz = (TOP - SG) / N
Ps = Ms = 0.0
Pw = Mw = 0.0
for i in range(N):
    z = TOP - (i + 0.5) * dz
    p = pa(z)
    Ps += p * dz; Ms += p * dz * (ANC - z)
    if z < WT:
        w = (WT - z) * gw
        Pw += w * dz; Mw += w * dz * (ANC - z)
R['Psoil'] = Ps; R['Msoil'] = Ms; R['arm_soil'] = Ms / Ps
R['Pw'] = Pw; R['Mw'] = Mw
R['Ptot'] = Ps + Pw; R['Mtot'] = Ms + Mw
R['sv0_total_SG'] = q + 12 * g_fill + 12 * g_clay

# ---------- R2.2 base heave ------------------------------------
def heave_fs(sub, head, f=0.9):
    W = (sub - TOA) * g_clay
    u = (head - TOA) * gw
    return f * W / u, W, u
R['heave_final_726.5'] = heave_fs(726.0, 726.5)
R['heave_final_727.0_trigger'] = heave_fs(726.0, 727.0)
R['heave_final_738_unrelieved'] = heave_fs(726.0, 738.0)
R['heave_732_unrelieved'] = heave_fs(732.0, 738.0)
R['head_for_FS1.5_at_726'] = TOA + 0.9 * 6 * g_clay / 1.5 / gw
R['min_subgrade_FS1.5_unrelieved'] = TOA + 1.5 * (738 - TOA) * gw / (0.9 * g_clay)
R['unfactored_FS_726.5'] = 6 * g_clay / ((726.5 - TOA) * gw)

# ---------- R2.4 toe embedment (free earth, net undrained) -----
MD = 237293.0   # Rev.2 R2.3 (reproduced above)
sv0 = 3106.0
def toe(su, D_clay, D_total=None):
    pn = 4 * su - sv0
    D = D_clay
    Pp = max(pn, 0) * D
    arm = ANC - (SG - D / 2)
    MR = Pp * arm
    return dict(su=su, D=D, pn=pn, Pp=Pp, arm=arm, MR=MR, FS=MR / MD)
R['toe_rev2_as_submitted'] = toe(1400, 6.5)
for su in (900, 1000, 1100):
    R[f'toe_su{su}_D6.0clay'] = toe(su, 6.0)
    R[f'toe_su{su}_D6.5'] = toe(su, 6.5)
R['su_min_for_pn>0'] = sv0 / 4
# su needed for FS 1.5 with 6.0 ft of clay embedment
arm6 = ANC - (SG - 3.0)
R['su_req_FS1.5_D6clay'] = (1.5 * MD / (6.0 * arm6) + sv0) / 4

# ---------- R2.5 anchors ---------------------------------------
Ptot = 19610.0
Pp_allow = 16211 / 1.5
R['Th_rev2'] = Ptot - Pp_allow
Pp_eq = MD / 22.75                       # passive needed for moment equilibrium about anchor
R['Pp_required_equilibrium'] = Pp_eq
R['Th_equilibrium'] = Ptot - Pp_eq
R['T_design_rev2'] = (Ptot - Pp_allow) * 6 / math.cos(math.radians(20))
R['T_design_equilibrium'] = (Ptot - Pp_eq) * 6 / math.cos(math.radians(20))
R['Qbond_20psi'] = math.pi * 6.0 * 24 * 12 * 20
inc = math.radians(20)
R['El_end_free'] = ANC - 25 * math.sin(inc)
R['El_end_bond'] = ANC - 49 * math.sin(inc)
R['horiz_end_free'] = 25 * math.cos(inc)
R['horiz_end_bond'] = 49 * math.cos(inc)
# horizontal distance at which anchor crosses mat top 734.5 / underside 731.5
R['x_at_734.5'] = (ANC - 734.5) / math.tan(inc)
R['x_at_731.5'] = (ANC - 731.5) / math.tan(inc)
for su in (900, 1000, 1100):
    R[f'Qbond_clay_su{su}'] = math.pi * 0.5 * 24 * su   # alpha = 1.0 upper bound
R['tendon_allow'] = 0.6 * 4 * 58.6

# ---------- R2.6 bending, Rev.2 reaction -----------------------
def bending(T):
    # loads p(z) total (soil + water) from 750 down; anchor at 745.5
    n = 24000; dz = 24.0 / n
    V = 0.0; M = 0.0; best = None
    zs = []
    for i in range(n):
        z = TOP - (i + 0.5) * dz
        p = pa(z) + (max(WT - z, 0) * gw)
        V += p * dz
        if z < ANC and best is None:
            pass
        zs.append((z, V))
    # find zero shear below anchor: cumulative load = T
    for z, V in zs:
        if z < ANC and V >= T:
            z0 = z; break
    # moment at z0 = T*(ANC-z0) - integral p*(zz - z0) dz from z0 to top
    M = T * (ANC - z0)
    n2 = 20000; d2 = (TOP - z0) / n2
    for i in range(n2):
        zz = TOP - (i + 0.5) * d2
        p = pa(zz) + (max(WT - zz, 0) * gw)
        M -= p * d2 * (zz - z0)
    return z0, M
R['bend_T8803'] = bending(8803)
R['bend_T9180'] = bending(R['Th_equilibrium'])

# ---------- drawdown effect on clay (Kesterline's 11.5 ft) -----
dd = 738.0 - 726.5
R['drawdown'] = dd
R['dsig_base_clay'] = dd * gw
R['dsig_mid_clay_steady'] = dd * gw / 2
Cc, e0, H, s0 = 0.28, 0.92, 18.0, 1850.0
R['Sc_mid_dsig'] = Cc * H * 12 / (1 + e0) * math.log10((s0 + R['dsig_mid_clay_steady']) / s0)
R['Sc_check_q300'] = Cc * H * 12 / (1 + e0) * math.log10((s0 + 300) / s0)

for k, v in R.items():
    print(k, '=', v)

# ---------- extra: strength needed ------------------------------
for D, arm in ((6.5, 22.75), (6.0, 22.5)):
    for fs in (1.0, 1.5):
        su = (fs * MD / (D * arm) + sv0) / 4
        print(f'su_required_FS{fs}_D{D} =', round(su, 1))
print('L_axis_to_El720 =', (ANC - 720) / math.sin(inc))
print('FS_bend_T9180 =', 121.25 / (R["bend_T9180"][1] / 1000))
print('FS_bend_T8803 =', 121.25 / (R["bend_T8803"][1] / 1000))
print('Mallow =', 30 * 48.5 / 12)
print('dsig_base_clay_vs_margin =', R['dsig_base_clay'], 1900 - 1850)

# ---- Addendum (checker review): differential head below subgrade, settlement ----
import math
gw=62.4
dp=(742.0-726.0)*gw            # net water pressure at subgrade, retained side vs pit at subgrade
Pdiff=dp*6.5                   # constant over embedment El.726.0-719.5
Mdiff=Pdiff*(745.5-722.75)
print("ADD: net water pressure at subgrade = %.1f psf; P below subgrade = %.0f lb/ft; M about 745.5 = %.0f ft-lb/ft"%(dp,Pdiff,Mdiff))
MD=237293+Mdiff
for su,MR in [(1400,368800),(1100,191350)]:
    print("ADD: toe FS with differential head, Su=%d: %.0f/%.0f = %.2f"%(su,MR,MD,MR/MD))
dq=11.5*gw/2
s1=0.28*18/1.92*math.log10((1850+dq)/1850)*12
s2=18*12/1.92*(0.045*math.log10(1900/1850)+0.28*math.log10((1850+dq)/1900))
s300=0.28*18/1.92*math.log10(2150/1850)*12
print("ADD: mid-clay increase %.1f psf; Sc (Cc throughout) = %.2f in; Sc (Cr to 1900 then Cc) = %.2f in; check 300 psf = %.2f in (GIR Table 8-1: 2.1)"%(dq,s1,s2,s300))
