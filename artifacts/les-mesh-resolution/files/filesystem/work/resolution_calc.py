import math
g=9.81
Q=30.1e6  # W, report §3.3 / scoping memo §5.1
def Dstar(Q,rho,cp,T): return (Q/(rho*cp*T*math.sqrt(g)))**0.4
D0=Dstar(Q,1.204,1005,293.15)
print("D* report basis",D0, "with Q=30.132MW",Dstar(30.132e6,1.204,1005,293.15))
print("dimensionless group",Q/1e3/(1.204*1.005*293.15*math.sqrt(g)))
# cell sizes from checkMesh volumes (three_grid_study_outputs.txt)
for name,bg,vmin,vmax,nz in [("coarse",1.0,0.01541,1.0102,156800),("medium",0.7,0.00528,0.3439,458080),("fine",0.5,0.001936,0.1256,1256640)]:
    dz=vmin**(1/3); print(name,"bg",bg,"cbrt(vmax)",vmax**(1/3),"cbrt(vmin)",dz,"bg/4",bg/4,"zone vol",nz*(bg/4)**3,
      "D*/dx_bg",D0/bg,"D*/dx_zone",D0/(bg/4))
# probe height and zone geometry check
print("probe z",0.75*D0, "radius if zone only 2.8m tall", math.sqrt(2454/(math.pi*0.75*D0)))
# site: ISA pressure at 750 m
p=101325*(1-2.25577e-5*750)**5.25588; R=287.05
print("p750",p)
for TC in (35,42):
    T=TC+273.15; rho=p/(R*T); D=Dstar(Q,rho,1005,T)
    print(TC,"rho",rho,"D*",D,"ratio",D/D0,"D*/0.5",D/0.5,"D*/0.125",D/0.125,"D*/0.25",D/0.25)
# inconsistent swap: T only
T=315.15; print("T-only swap D*",Dstar(Q,1.204,1005,T))
print("sea-level check p/R/T at 293.15",101325/(R*293.15))
# pressure at which D*/0.5 hits 10 ; D*/0.125 hits 10
print("p for D*=5:",101325*(D0/5)**2.5, " D* needed at 0.125 m:",1.25)
print("puffing cycles 8-40 s:",32/1.15, "Pope margin", 84-80)
