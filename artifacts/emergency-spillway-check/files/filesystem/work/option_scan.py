import numpy as np, math
exec(open('revised_geometry_check.py').read().split("out = {}")[0])
C=2.6;Q=88.4
for L in (150.0,180.0,200.0,220.0):
    H=(Q/(C*L))**(2/3); WS=2858.5+H
    for tob_new in (2859.80,2859.85,2859.90):
        if tob_new-WS<1.0: continue
        r=tob_new-tob0
        for s in (3.0,):
            V=storage(2857.91,tob_new,s,0.005,3*r)
            print(L,round(H,4),tob_new,'fb',round(tob_new-WS,4),'s',s,'V_wsel_heldtoe',float(V))
