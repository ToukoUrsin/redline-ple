import math
g=9.81; cp=1005.0; R=287.05
def Dstar(Q,rho,T): return (Q/(rho*cp*T*math.sqrt(g)))**0.4
Q=30.1e6
D0=Dstar(Q,1.204,293.15)
print("inner term",Q/1e3/(1.204*1.005*293.15*math.sqrt(g)))
print("D* report inputs",D0, " with Q=I*L", Dstar(18600*0.6*0.9*3.0*1e3,1.204,293.15), 18600*0.6*0.9)
# grids: bg dx, zone dx = bg/4 ; min vol check ; zone volume
for name,bg,minv,zc in [("coarse",1.0,0.01541,156800),("medium",0.7,0.00528,458080),("fine",0.5,0.001936,1256640)]:
    z=bg/4
    print(name,"bg",bg,"zone",z,"cbrt(minvol)",round(minv**(1/3),4),"zoneVol",round(zc*z**3,0),
          "D*/dx bg",round(D0/bg,2),"zone",round(D0/z,1))
# site
p_isa=101325*(1-2.25577e-5*750)**5.25588
print("p750",p_isa)
for T in (308.15,315.15):
    rho=p_isa/(R*T); print("T",T,"rho site",round(rho,3),"D*",round(Dstar(Q,rho,T),3))
    print("  inconsistent rho1.204",round(Dstar(Q,1.204,T),3))
Ds=Dstar(Q,p_isa/(R*308.15),308.15)
print("site D*",Ds,"change %",100*(Ds/D0-1),"idx 0.5",Ds/0.5,"0.25",Ds/0.25,"0.125",Ds/0.125)
# humidity
psat=lambda Tc:0.61094*math.exp(17.625*Tc/(Tc+243.04))
pv=0.25*psat(42)*1e3; print("pv",pv,"Rmix shift %",100*0.378*pv/p_isa,"D* shift %",0.4*100*0.378*pv/p_isa)
# DWA
print("DWA D*",Dstar(Q,0.4,223))
# band dx range
print("dx for band",D0/10,D0/5, "site", Ds/10, Ds/5)
print("probe height 0.75D*",0.75*D0)
# zone geometry bound: height>2.8 m unless r>
V=1256640*0.125**3
print("r for h=0.75D*",math.sqrt(V/(math.pi*0.75*D0)))
# pressure sweep robustness
for p in (85000,92600,101325):
    print(p, round(Dstar(Q,p/(R*300),300)/0.125,1))
print("window cycles (40-8)/1.15",(40-8)/1.15)
