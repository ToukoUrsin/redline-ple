import math
V=800.0
# inverter & skid currents
i225,i125=162.4,90.2
skid=2*i225+i125
print("skid output A",skid, "check 575kW/(sqrt3*800)=",575e3/(math.sqrt(3)*V))
tot=4*skid; print("4 skids A",tot," x1.25 =",1.25*tot," vs CSB-1 main 2000 A")
print("feeder 1.25x",1.25*skid," vs 600 A; inverter ckt 1.25x",1.25*i225,1.25*i125)
print("bus sum excl main",4*600+30," vs 2500 A bus")
print("120% rule: 1.25*src+main",1.25*tot+2000," vs 1.2*2500",1.2*2500)
print("T-1 FLA pri",2500e3/(math.sqrt(3)*13200)," sec",2500e3/(math.sqrt(3)*V))
print("Isc inf bus kA",2500e3/(math.sqrt(3)*V)/0.0575/1000)
print("tracker load kW",8*12*0.25," A at 800V 3ph",8*12*0.25e3/(math.sqrt(3)*V))
print("PSW-1 fuse/FLA",150/(2500e3/(math.sqrt(3)*13200)))
# VD check C-1..C-4 using NEC Ch9 T9 350 kcmil Cu Zeff@0.85pf ~0.038 ohm/kft (PVC)
for n,L,vd in [("C-1",165,.89),("C-2",205,1.11),("C-3",240,1.30),("C-4",275,1.49)]:
    z=0.038*L*3.2808/1000/2
    print(n,"VD% approx",round(math.sqrt(3)*skid*z/V*100,2),"schedule",vd)
