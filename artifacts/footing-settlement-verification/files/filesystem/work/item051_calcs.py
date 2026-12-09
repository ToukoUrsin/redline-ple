import math
# Inputs (sources noted)
Cc=0.28; Cr=0.045; e0=0.92; H_ft=18.0; H_in=H_ft*12  # VMT-2025-0109-CON Summary; KGI Table 5-1
s0=1850.0; sp=1900.0; dsig=900.0                       # KGI Table 5-1; CB-GEO-007 Sheet 2 F12
gw=62.4
print("== A. Primary consolidation, KGI Rev.2 Sec 8.1 equation (NC, Cc) ==")
k=Cc*H_in/(1+e0)
Sc_A=k*math.log10((s0+dsig)/s0)
print(f"Cc*H/(1+e0) = {k:.3f} in ; log10({s0+dsig:.0f}/{s0:.0f}) = {math.log10((s0+dsig)/s0):.4f} ; Sc = {Sc_A:.2f} in")
print("== B. Split Cr to sigma'p then Cc ==")
kr=Cr*H_in/(1+e0)
Sc_B1=kr*math.log10(sp/s0); Sc_B2=k*math.log10((s0+dsig)/sp)
print(f"Cr part {Sc_B1:.3f} in + Cc part {Sc_B2:.3f} in = {Sc_B1+Sc_B2:.2f} in")
# Table 8-1 cross-check
for q in [100,300,600,1000,1200]:
    print(f"  Table 8-1 check q={q}: Sc={k*math.log10((s0+q)/s0):.2f} in")
# sublayered (6 x 3 ft) with constant dsig and sigma'0 varying with depth (hydrostatic from El 742)
print("== C. Effective stress at mid-clay El.729 from unit weights ==")
tot=(750-738)*118+(738-729)*120
u_hyd=(742-729)*gw
# pore pressure with confined head El.738 at base of clay, El.742 at top: linear head
h_mid=742+(738-742)*(738-729)/(738-720)
u_seep=(h_mid-729)*gw
print(f"total stress {tot:.0f} psf; u(hydrostatic WT 742)={u_hyd:.1f} -> s'0={tot-u_hyd:.0f} psf; u(linear head 742->738, head at mid {h_mid})={u_seep:.1f} -> s'0={tot-u_seep:.0f} psf")
for s0x in [tot-u_hyd, tot-u_seep]:
    if s0x<sp:
        S=kr*math.log10(sp/s0x)+k*math.log10((s0x+dsig)/sp)
    else:
        S=k*math.log10((s0x+dsig)/s0x)
    print(f"  s'0={s0x:.0f}: OCR={sp/s0x:.2f} Sc={S:.2f} in")
print("== D. Total predicted = immediate (CB-GEO-007 Sheet 3) + consolidation ==")
Si=0.90
print(f"F-C6: {Si}+{Sc_A:.2f} = {Si+Sc_A:.2f} in vs 1.0 in ; ratio Sc/tol={Sc_A/1.0:.1f}")
# Required dsig to hold Sc to 1.0 in less immediate
for allow in [1.0, 1.0-Si]:
    q=s0*(10**(allow/k)-1)
    print(f"  dsig giving Sc={allow:.2f} in: {q:.0f} psf")
print("== E. Time rate ==")
cv=0.042  # ft2/day, VMT B-06 U3 (B-08: 0.040)
Hdr=9.0
for cvx in [0.040,0.042]:
    t90=0.848*Hdr**2/cvx; t50=0.197*Hdr**2/cvx
    print(f" cv={cvx}: t50={t50:.0f} d ({t50/365.25:.1f} yr), t90={t90:.0f} d ({t90/365.25:.1f} yr)")
from datetime import date
t=(date(2026,6,26)-date(2025,12,12)).days
T=cv*t/Hdr**2; U=math.sqrt(4*T/math.pi)
print(f" elapsed {t} d since baseline; Tv={T:.3f}; U(instant load)={U:.2f}")
print("== F. Monitoring (Settlement_Monitoring_BlockC.xlsx, Readings row 06/26/2026) ==")
from datetime import date, timedelta
r={'MP-1':-0.42,'MP-2':-0.51,'MP-3':-0.38,'MP-4':-0.55,'MP-5':-0.47,'MP-6':-0.58,'MP-7':-0.61,'MP-8':-0.54,'MP-9':-0.44,'MP-10':-0.36,'MP-11':-0.49,'MP-12':-0.31}
# layout: grids A-D (cols, 26 ft per CB-GEO-007 F-C6/F-C7) x 1-3 (rows, 24 ft)
pos={}
for i,mp in enumerate(r):
    row=i//4; col=i%4; pos[mp]=(col*26.0,row*24.0)
pairs=[]
names=list(r)
for a in range(12):
    for b in range(a+1,12):
        dx=pos[names[a]][0]-pos[names[b]][0]; dy=pos[names[a]][1]-pos[names[b]][1]
        L=math.hypot(dx,dy)
        if L<=30.0+1e-6:
            pairs.append((abs(r[names[a]]-r[names[b]]),names[a],names[b],L))
pairs.sort(reverse=True)
for p in pairs[:5]: print(f"  {p[1]}-{p[2]} L={p[3]:.0f} ft diff={p[0]:.2f} in  ang=1/{p[3]*12/p[0]:.0f}")
print(f"  max total {min(r.values())} in = {abs(min(r.values()))/1.0*100:.0f}% of 1.0 in")
inc=[0.03,0.03,0.03,0.04,0.03,0.04,0.04,0.04,0.04,0.05,0.05,0.06,0.06,0.07]
print("  MP-7 increments first3 avg",sum(inc[:3])/3," last3 avg",sum(inc[-3:])/3, "sum",sum(inc))
rate=0.07/14
d=(1.0-0.61)/rate
print(f"  at latest rate {rate:.4f} in/day, days to 1.0 in = {d:.0f} -> {date(2026,6,26)+timedelta(days=round(d))}")
print("== G. q_net check (CB-GEO-007 Sheet 2) ==")
fs=[('F-C1',210,62,8.5,3590),('F-C2',268,84,9.5,3720),('F-C3',262,82,9.5,3635),('F-C4',205,60,8.5,3495),('F-C5',315,108,10.5,3650),('F-C6',322,110,10.5,3730),('F-C7',308,104,10.5,3555),('F-C8',300,100,10.5,3450),('F-C9',264,82,9.5,3660),('F-C10',258,80,9.5,3570),('F-C11',208,60,8.5,3540),('F-C12',206,58,8.5,3480)]
for m,D,L,B,q in fs:
    P=(D+L)*1000; qa=P/B**2
    print(f"  {m}: P={D+L} k, B={B} ft, P/B2={qa:.0f} psf vs tab {q} ({(qa-q)/q*100:+.1f}%)")
print("== H. Schmertmann reproduction F-C6 ==")
Iz=[0.28,0.58,0.52,0.39,0.24,0.05]; dz=[2,3.25,2.75,4,4,5]; Es=[130,130,150,150,150,150]
S=sum(i*z/e for i,z,e in zip(Iz,dz,Es))
print(f"  sum={S:.4f}; Si={0.86*1*1.865*S*12:.2f} in; with q=3918 psf: C1={1-0.5*1027/3918:.3f} Si={(1-0.5*1027/3918)*3918/2000*S*12:.2f} in")
print("== I. 2:1 check of dsig at mid-clay, single footing F-C6 ==")
for zb,lab in [(740.5,'CB-GEO-007 El.740.5'),(746.0,'S-201 Rev.4 El.746.0')]:
    z=zb-729.0
    print(f"  {lab}: z={z} ft; 432k/(10.5+z)^2 = {432000/(10.5+z)**2:.0f} psf")
print("== J. e0 sensitivity w=27% ==")
e=0.27*2.72/0.984; print(f"  e0={e:.2f}; Sc={Cc*H_in/(1+e)*math.log10(2750/1850):.2f} in")
print("== K. Sensitivity summary ==")
def sc(s0x,q,split=False):
    if split and s0x<sp:
        return kr*math.log10(sp/s0x)+k*math.log10((s0x+q)/sp)
    return k*math.log10((s0x+q)/s0x)
s09=7.9*118+4*(118-62.4)+9*(120-62.4)
print(f" B-09 s'0 = {s09:.0f} psf")
cases=[("Base: NC, s'0 1850, dsig 900",1850,900,False),
("Cr to s'p then Cc",1850,900,True),
("s'0 from B-09 profile, Cr/Cc",s09,900,True),
("dsig scaled +5.1% for corrected q (946 psf)",1850,900*3918/3730,False),
("dsig 571 psf (10.5-ft footing at S-201 El.746.0, 2:1, single)",1850,571,False),
]
for n,a,b,c in cases: print(f"  {n}: Sc={sc(a,b,c):.2f} in; total with Si 0.90 = {sc(a,b,c)+0.9:.2f}")
print("== L. Boussinesq (rectangular corner formula) at mid-clay El.729, footings at El.740.5 per CB-GEO-007 ==")
def Icorner(m,n):
    a=m*m+n*n+1; 
    t1=2*m*n*math.sqrt(a)/(a+m*m*n*n)*(a+1)/a
    x=2*m*n*math.sqrt(a)/(a-m*m*n*n)
    t2=math.atan(x)
    if a-m*m*n*n<0: t2+=math.pi
    return (t1+t2)/(4*math.pi)
def rect(q,x0,y0,B,L,px,py,z):
    # rectangle centred x0,y0 dims B (x) L (y); stress at (px,py,z)
    xs=[x0-B/2-px,x0+B/2-px]; ys=[y0-L/2-py,y0+L/2-py]
    s=0
    for i,xx in enumerate(xs):
        for j,yy in enumerate(ys):
            sg=(1 if i==1 else -1)*(1 if j==1 else -1)
            sx=1 if xx>=0 else -1; sy=1 if yy>=0 else -1
            s+=sg*sx*sy*q*Icorner(abs(xx)/z,abs(yy)/z) if xx!=0 and yy!=0 else 0
    return s
P={'F-C1':(272,8.5),'F-C2':(352,9.5),'F-C3':(344,9.5),'F-C4':(265,8.5),'F-C5':(423,10.5),'F-C6':(432,10.5),'F-C7':(412,10.5),'F-C8':(400,10.5),'F-C9':(346,9.5),'F-C10':(338,9.5),'F-C11':(268,8.5),'F-C12':(264,8.5)}
coords={}
for i,mk in enumerate(P):
    coords[mk]=((i%4)*26.0,(i//4)*24.0)
z=740.5-729.0
def total(px,py):
    return sum(rect(P[m][0]*1000/P[m][1]**2,coords[m][0],coords[m][1],P[m][1],P[m][1],px,py,z) for m in P)
for m in P:
    own=rect(P[m][0]*1000/P[m][1]**2,coords[m][0],coords[m][1],P[m][1],P[m][1],*coords[m],z)
    tot=total(*coords[m])
    print(f"  {m}: own {own:.0f} psf, with all 12 {tot:.0f} psf -> Sc={k*math.log10((1850+tot)/1850):.2f} in")
print(f"  grid centre between C6,C7,C10,C11: {total(39,36):.0f} psf")
print("== M. Adjacent differential of reviewer's Boussinesq Sc (indicative) ==")
Sc={m:k*math.log10((1850+total(*coords[m]))/1850) for m in P}
names=list(P); out=[]
for a in range(12):
    for b in range(a+1,12):
        (x1,y1),(x2,y2)=coords[names[a]],coords[names[b]]
        L=math.hypot(x1-x2,y1-y2)
        if L<=30: out.append((abs(Sc[names[a]]-Sc[names[b]]),names[a],names[b],L))
out.sort(reverse=True)
for o in out[:4]: print(f"  {o[1]}-{o[2]} {o[3]:.0f} ft: {o[0]:.2f} in")
print("  bearing S-201 7.5x7.5 under F-C6 432 k:", 432000/7.5**2, "psf; F-C1 272k:",272000/7.5**2)
