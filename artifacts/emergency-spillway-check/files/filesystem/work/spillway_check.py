import math
g=32.2
# storage table avg end area
el=[2851,2852,2853,2854,2855,2856,2857,2857.91,2858.5,2859.2]
A=[29450,32380,35420,38600,41910,45340,48900,52250,54480,57180]
cum=0
for i in range(1,len(el)):
    inc=(A[i]+A[i-1])/2*(el[i]-el[i-1])/43560
    cum+=inc
    print(el[i],round(inc,4),round(cum,4))
wsel=2857.91; crest=2858.50; tob=2859.20; grade=2853.00
print("crest-wsel",crest-wsel,"tob-crest",tob-crest,"tob-wsel",tob-wsel)
L=20
Cmax=math.sqrt(g)*(2/3)**1.5
print("Cmax",Cmax)
for C in (2.6,Cmax):
    H=tob-crest
    Q=C*L*H**1.5
    print("C",C,"Q at TOB",Q)
    for Qd in (88.4,88.4-41.5):
        Hreq=(Qd/(C*L))**(2/3)
        print("  Qd",Qd,"Hreq",Hreq,"WS",crest+Hreq,"over TOB",crest+Hreq-tob)
    # length needed to pass 88.4 at 0.70 ft head (zero freeboard)
    print("  L needed for 88.4 at H=0.70",88.4/(C*0.7**1.5))
# apron
drop=crest-grade; print("drop",drop,"3H:1V horiz",3*drop,"plus weir width",3*drop+6)
# orifice
Ao=1.0*1.5
for h_el,qd in ((2853.0,4.9),(2855.0,12.6),(2857.0,23.1),(2857.91,27.9),(2858.5,41.5)):
    h=h_el-2851.5
    print("orifice",h_el,h,0.6*Ao*math.sqrt(2*g*h),"D-2",qd)
print("basin top footprint sf",293*195,"ac",293*195/43560,"parcel E ac 2.04 diff",2.04-293*195/43560)
print("existing grade implied by 6.5 ft cut",2851+6.5)
print("prelim 8.1 vs 8.02 struct; vs 6.4 alloc diff",8.1-6.4)
print("S-15 crown",2852.5+5.0)
print("V^2/2g at 14.25",14.25**2/64.4)

# Required berm top for spillway passing 88.4 cfs (outlet blocked) with 1.0 ft freeboard, crest 2858.50
print("--- required TOB vs crest length")
for L in (20,30,40,50,60):
    for C in (2.6,Cmax):
        H=(88.4/(C*L))**(2/3)
        print(L,round(C,4),"H",round(H,4),"WS",round(2858.5+H,4),"TOB req",round(2858.5+H+1.0,4),"raise",round(2858.5+H+1.0-2859.2,4))
# 30in RCP full-flow at 0.25%
A=math.pi*1.25**2; R=2.5/4
print("30in RCP 0.25% full flow",1.486/0.013*A*R**(2/3)*0.0025**0.5)
print("orifice Cd=1.0 at WSEL",1.0*1.5*math.sqrt(2*g*6.41))
print("slope length 3H:1V for 5.5 ft drop",5.5*math.sqrt(10))

print("--- cases at crest")
Qo_drawn=0.6*1.5*math.sqrt(2*g*7.0)
for name,Q in (("blocked",88.4),("outlet as drawn",88.4-Qo_drawn),("outlet per D-2",88.4-41.5)):
    for C in (2.6,Cmax):
        H=(Q/(C*20))**(2/3); print(name,repr(Q),round(C,4),"H",repr(H),"WS",repr(2858.5+H),"vs TOB",repr(2858.5+H-2859.2))
vol=(8.0215-7.1243)*43560
print("vol crest->TOB cf",vol, "fill time at excess 88.4-36.18 (s,min)",vol/(88.4-36.17996171404317),vol/(88.4-36.17996171404317)/60)
print("weir cap % of 88.4", 30.454424965840346/88.4*100, 36.17996171404317/88.4*100)
print("pipe full area 60in V at 88.4", 88.4/(math.pi*2.5**2))

print("--- orifice rating shape (Cd-independent)")
for el,qd in ((2855.0,12.6),(2857.91,27.9)):
    print(el,"single-orifice ratio",math.sqrt((el-2851.5)/1.5),"D-2 ratio",qd/4.9)
print("exit loss 4.5fps",4.5**2/64.4,"14.25fps",14.25**2/64.4,"full-pipe V 60in",88.4/(math.pi*2.5**2))
print("exterior footprint to 2853",(293+2*3*6.2)*(195+2*3*6.2),(293+2*3*6.2)*(195+2*3*6.2)/43560, 2.04-(293+2*3*6.2)*(195+2*3*6.2)/43560)
print("apron SY",15*20/9,"slope length",5.5*math.sqrt(10),"pads-grade",2862.0-2853.0)
print("30in RCP full flow 0.25%",1.486/0.013*math.pi*1.25**2*(0.625)**(2/3)*0.0025**0.5)

print("--- prelim calc checks")
s=[(8,.72,4.72),(9.2,.71,4.35),(8.6,.7,4.53),(7.4,.72,4.19),(6.8,.71,4.72)]
q=[round(a*c*i,1) for a,c,i in s];print("subbasin Q",q,"sum",sum(q),"area",sum(a for a,_,_ in s))
print("8.1 minus structural 8.0215",8.1-8.0215,"8.1 minus 6.4",8.1-6.4)
print("Cd needed 2853",4.9/(1.5*math.sqrt(2*g*1.5)),"Cd needed 2857.91",27.9/(1.5*math.sqrt(2*g*6.41)))
print("min TOB for 1.0ft fb, D-2 case C=3.0888", 2858.5+(46.9/(Cmax*20))**(2/3)+1.0)
print("min TOB blocked C=3.0888", 2858.5+(88.4/(Cmax*20))**(2/3)+1.0)
print("east exterior slope horiz", 3*(2859.2-2853.0))
