import math
D=3.0
f=1.5*D**-0.5; T=1/f
print("f",f,"T",T)
Tobs=1.15; fobs=1/Tobs
print("fobs",fobs,"dT%",(Tobs-T)/T*100,"df%",(fobs-f)/f*100)
# write interval
for w in (0.0461,0.0462): print(w, T/w)
lim=T/25; print("T/25",lim, math.floor(lim*1e4)/1e4)
# end time
t0=8.0; need=t0+20*T; print("need",need)
for e in (31.09,31.10): print(e,(e-t0)/T)
# D*
Q=30100; rho=1.204; cp=1.005; Tinf=293.15; g=9.81
arg=Q/(rho*cp*Tinf*math.sqrt(g)); Ds=arg**0.4
print("arg",arg,"D*",Ds, "D*/0.5",Ds/0.5,"/0.25",Ds/0.25,"/0.125",Ds/0.125, "3.76/0.125",3.76/0.125)
# wall clock
rate=345/40.0
print("rate min/s",rate)
for e in (31.09,31.10):
    c=e*rate; print(e,c,divmod(round(c),60), 6*c, divmod(round(6*c),60))
a3=6*60+41
c1=31.10*rate
print("a3",a3,a3/c1,a3-c1,divmod(round(a3-c1),60))
print("node-h",(a3/60)*64/16,"core-h",(a3/60)*64)
print("steps study fine 31.10/2.2e-3",31.10/2.2e-3, "40/2.2e-3",40/2.2e-3, "s/step",345*60/(40/2.2e-3))
# ABL
k=0.41;z0=0.03;Uref=8;Zref=6.1
us=k*Uref/math.log((Zref+z0)/z0)
for z in (2,4,8,12): print(z, us/k*math.log((z+z0)/z0))
print("cos240rad",math.cos(240),math.sin(240))
th=math.radians(240); print("compass 240 flow toward 060: (E,N)",-math.sin(th),-math.cos(th))
th=math.radians(270); print("270:",-math.sin(th),-math.cos(th))
print("ref writeInterval 0.1 samples",T/0.1, "ref endTime 60 periods",(60-8)/T)
print("delivered writeInterval 100 steps*0.01=1.0 samples",T/1.0)
print("575->", 24060.4-18646.5, (18646.5-11125.4)/13)
print("cells diff%",(11214862-11196000)/11196000*100)
print("per it", 24060/800)
