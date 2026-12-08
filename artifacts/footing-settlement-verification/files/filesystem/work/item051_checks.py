import math
# Inputs (GIR Table 5-1; VMT-2025-0109-CON Summary; CB-GEO-007 Sheet 2/5)
Cc,Cr,e0,H_ft,s0,sp,dq = 0.28,0.045,0.92,18.0,1850.0,1900.0,900.0
H=H_ft*12
print("Cc*H/(1+e0) =",Cc*H/(1+e0))
Sc=lambda q,s0=s0,e0=e0: Cc*H/(1+e0)*math.log10((s0+q)/s0)
print("1) NC single-layer Sc(900) = %.2f in"%Sc(dq))
# split Cr to sp then Cc
def split(q,s0=s0,sp=sp,e0=e0):
    sf=s0+q
    if sf<=sp: return Cr*H/(1+e0)*math.log10(sf/s0)
    return Cr*H/(1+e0)*math.log10(sp/s0)+Cc*H/(1+e0)*math.log10(sf/sp)
print("2) Cr->sp then Cc Sc(900) = %.2f in"%split(dq))
# sublayer (6 x 3 ft) with uniform dq (bound check)
gw=62.4
for q in [100,300,600,1000,1200]: print("   Table 8-1 check q=%d: %.2f in"%(q,Sc(q)))
print("3) all-Cr lower bound (900): %.2f in"%(Cr*H/(1+e0)*math.log10((s0+dq)/s0)))
# sigma'0 checks at El 729 for Block C (ground 750)
sv=(750-738)*118+(738-729)*120
u_h=(742-729)*gw
print("sv=%.0f u_hydro=%.0f s0_hydro=%.0f"%(sv,u_h,sv-u_h))
head_mid=(742+738)/2; u_g=(head_mid-729)*gw
print("u_downward-gradient(head 740 at mid)=%.0f  s0=%.0f"%(u_g,sv-u_g))
s0h=sv-u_h
print("4) Sc with s0=%.0f (split, sp=1900): %.2f in ; NC: %.2f"%(s0h,split(dq,s0=s0h),Sc(dq,s0=s0h)))
# B-06 sample location (ground 738.1, sample mid El 729.5 nominal) indicative
sv6=(738.1-729.5)*120; u6=(738-729.5)*gw
print("B-06 location sv=%.0f u(head738)=%.0f s0=%.0f"%(sv6,u6,sv6-u6))
# e0 / w consistency
for w,Gs in [(0.334,2.72),(0.329,2.71),(0.27,2.72)]:
    print("w=%.3f Gs=%.2f -> e(S=1)=%.3f"%(w,Gs,w*Gs))
print("e0 from gd: B06 %.3f  B08 %.3f"%(2.72*62.4/88.8-1,2.71*62.4/89.1-1))
print("5) Sc with e0=0.73: %.2f in"%Sc(dq,e0=0.73))
# sensitivity
print("dSc/dq at 900 = %.5f in/psf -> 0.5in diff ~ %.0f psf"%(Cc*H/(1+e0)/(math.log(10)*(s0+dq)), 0.5/(Cc*H/(1+e0)/(math.log(10)*(s0+dq)))))
# allowable q for 1.0 in total consolidation only and remaining after immediate 0.90
for lim in [1.0,0.10]:
    q=s0*(10**(lim/(Cc*H/(1+e0)))-1); print("q giving Sc=%.2f in: %.0f psf"%(lim,q))
Si=0.90
print("total Si+Sc = %.2f / %.2f in; total ratio to 1.0 = %.1f / %.1f; consolidation-only ratio = %.1f / %.1f"%(Si+Sc(dq),Si+split(dq),(Si+Sc(dq))/1.0,(Si+split(dq))/1.0,Sc(dq),split(dq)))
# time rate
cv_cm2s=[4.0e-4,4.4e-4,4.5e-4,5.0e-4]
for c in cv_cm2s:
    cv=c*86400/929.0304
    t90=0.848*81/cv; t50=0.197*81/cv
    print("cv=%.1e cm2/s = %.4f ft2/d: t50=%.0f d (%.2f yr) t90=%.0f d (%.2f yr)"%(c,cv,t50,t50/365.25,t90,t90/365.25))
cv=0.042
def U(Tv):
    return math.sqrt(4*Tv/math.pi) if Tv<0.2827 else 1-8/math.pi**2*math.exp(-math.pi**2*Tv/4)
for d in [98,196,365,730,1640]:
    Tv=cv*d/81; print("t=%d d Tv=%.3f U=%.2f"%(d,Tv,U(Tv)))
# monitoring
import datetime as dt
dates=["12/12/2025","12/26/2025","01/09/2026","01/23/2026","02/06/2026","02/20/2026","03/06/2026","03/20/2026","04/03/2026","04/17/2026","05/01/2026","05/15/2026","05/29/2026","06/12/2026","06/26/2026"]
last=[-0.42,-0.51,-0.38,-0.55,-0.47,-0.58,-0.61,-0.54,-0.44,-0.36,-0.49,-0.31]
mp7=[0,-0.03,-0.06,-0.09,-0.13,-0.16,-0.20,-0.24,-0.28,-0.32,-0.37,-0.42,-0.48,-0.54,-0.61]
inc=[round(mp7[i+1]-mp7[i],2) for i in range(14)]; print("MP-7 increments",inc)
d0=dt.datetime.strptime(dates[0],"%m/%d/%Y"); dl=dt.datetime.strptime(dates[-1],"%m/%d/%Y")
print("days monitored",(dl-d0).days)
print("first 3 incr sum",sum(inc[:3]),"last 3",sum(inc[-3:]))
rate=0.07/14; print("latest rate in/day %.4f; days to 1.0 in: %.0f -> %s"%(rate,(1.0-0.61)/rate,(dl+dt.timedelta(days=(1.0-0.61)/rate)).strftime("%m/%d/%Y")))
print("days to 0.75 in alert: %.0f"%((0.75-0.61)/rate))
# adjacency A-D x 1-3
grid={}
for i,v in enumerate(last):
    r=i//4; c=i%4; grid[(r,c)]=(i+1,v)
pairs=[]
for (r,c),(n,v) in grid.items():
    for dr,dc,sp_ in [(0,1,"24 ft"),(1,0,"26 ft")]:
        k=(r+dr,c+dc)
        if k in grid: pairs.append((abs(v-grid[k][1]),n,grid[k][0],sp_))
pairs.sort(reverse=True)
for p in pairs[:6]: print("MP-%d/MP-%d diff %.2f in (%s)"%(p[1],p[2],p[0],p[3]))
print("max-min",max(last)-min(last))
# S-201 typical footing bearing check vs loads
for B in [7.5,10.5]: print("B=%.1f ft: 432 kip -> %.0f psf"%(B,432000/B**2))
print("MP-6 vs MP-7",last[5],last[6])
