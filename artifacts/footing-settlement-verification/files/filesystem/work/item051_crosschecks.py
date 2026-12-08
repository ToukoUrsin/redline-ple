import math
# Schmertmann arithmetic re-check, CB-GEO-007 Sheet 3 F-C6
rows=[(2,0.28,130),(3.25,0.58,130),(2.75,0.52,150),(4,0.39,150),(4,0.24,150),(5,0.05,150)]
S=sum(iz*dz/es for dz,iz,es in rows); print("Sum Iz dz/Es=%.5f ft/tsf; Si=%.3f in"%(S,0.86*1.0*1.865*S*12))
# C1 check: sigma'0 at base El 740.5
s=(750-742)*118+(742-740.5)*(118-62.4); print("sigma'0 at El.740.5 = %.0f psf; C1=%.3f"%(s,1-0.5*s/3730))
# P/A vs q_net
P=[272,352,344,265,423,432,412,400,346,338,268,264]; B=[8.5,9.5,9.5,8.5,10.5,10.5,10.5,10.5,9.5,9.5,8.5,8.5]
q=[3590,3720,3635,3495,3650,3730,3555,3450,3660,3570,3540,3480]
for i,(p,b,qq) in enumerate(zip(P,B,q)): print("F-C%d P=%d B=%.1f P/A=%.0f qnet(calc)=%d"%(i+1,p,b,p*1000/b/b,qq))
print("S-201 7.5ft footing allowable load at 4000 psf: %.0f kip"%(4000*7.5**2/1000))
# Cc, Cr from raw e-log data
for lab,e in [("B-06",(0.813,0.729,0.645,0.672,0.699)),("B-08",(0.812,0.728,0.644,0.671,0.698))]:
    print(lab,"Cc=%.3f/%.3f Cr=%.4f"%((e[0]-e[1])/math.log10(2),(e[1]-e[2])/math.log10(2),(e[4]-e[3])/math.log10(4)))
print("cv B-06=%.2e cm2/s"%(0.848*1.27**2/(44.7*60)), "B-08=%.2e"%(0.848*1.27**2/(46.5*60)))
print("91 kPa = %.0f psf"%(91*20.885))
# e0 vs gamma checks
for w,g,Gs in [(0.334,118.3,2.72),(0.27,120,2.72)]:
    e_sat=w*Gs; gs=(Gs+e_sat)*62.4/(1+e_sat); print("w=%.3f: e(sat)=%.3f gamma_sat=%.1f (reported %.1f)"%(w,e_sat,gs,g))
print("e from gamma_t=120 saturated Gs 2.72: e=%.3f"%((2.72*62.4-120)/(120-62.4)))
