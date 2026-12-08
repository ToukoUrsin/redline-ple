# Item 054 - recompute SF-26-0708 results against Spec 31 20 00 Rev.3 Art. 3.4.B
import math, json
tests=[("FD-14","Grid B-3",124.8,6.1,105.2),("FD-15","Grid D-5",123.5,9.8,104.1),
       ("FD-16","Grid F-4",122.9,10.4,103.6),("FD-17","Grid G-2",126.1,5.8,106.3)]
refs={"D698_P1B":(118.6,12.1),"D1557_P04":(128.4,9.2)}
out={}
for k,(mdd,wopt) in refs.items():
    dmin=0.95*mdd; wlo=wopt-1; whi=wopt+2
    print(f"{k}: MDD {mdd} wopt {wopt} -> min dry density {dmin:.2f} pcf; moisture window {wlo:.1f}-{whi:.1f}%")
    for tid,loc,dd,w,rep in tests:
        pc=dd/mdd*100; dw=w-wopt
        dens_ok=dd>=dmin; mois_ok=(wlo-1e-9)<=w<=(whi+1e-9)
        print(f"  {tid} {loc}: {dd} pcf -> {pc:.1f}% (reported {rep}); w {w}% dev {dw:+.1f} pts; density {'OK' if dens_ok else 'FAIL'}, moisture {'OK' if mois_ok else 'FAIL'} -> {'meets 3.4.B' if dens_ok and mois_ok else 'does not meet 3.4.B'}")
# frequency
area=11400; print("tests required per lift:",max(3,math.ceil(area/5000)), "(area/5000 =",area/5000,")")
print("RFI 065 rate 1/500 sf ->",math.ceil(area/500),"tests/lift")
print("compacted lift:",3.6*12/6,"in; probe 6 in; untested bottom",3.6*12/6-6,"in")
print("compacted volume CY:",area*3.6/27)
