import math
# Newmark rectangle-corner influence factor
def I(m,n):
    a=m*m+n*n+1; b=m*m*n*n
    t1=2*m*n*math.sqrt(a)/(a+b)*(a+1)/a
    x=2*m*n*math.sqrt(a)/(a-b)
    t2=math.atan(x)
    if a-b<0: t2+=math.pi
    return (t1+t2)/(4*math.pi)
def rect(q,x1,x2,y1,y2,z):  # stress at origin from rect [x1,x2]x[y1,y2]
    def corner(x,y):
        s=(1 if x>0 else -1)*(1 if y>0 else -1)
        x,y=abs(x),abs(y)
        if x==0 or y==0: return 0
        return s*I(x/z,y/z)
    return q*(corner(x2,y2)-corner(x1,y2)-corner(x2,y1)+corner(x1,y1))
# CB-GEO-007 layout: 4 cols x 3 rows (A-D x 1-3), 24 ft x 26 ft
qn=[3590,3720,3635,3495,3650,3730,3555,3450,3660,3570,3540,3480]
B=[8.5,9.5,9.5,8.5,10.5,10.5,10.5,10.5,9.5,9.5,8.5,8.5]
cols=[(c*24.0,r*26.0) for r in range(3) for c in range(4)]
def ds(px,py,z):
    s=0
    for (cx,cy),q,b in zip(cols,qn,B):
        s+=rect(q,cx-b/2-px,cx+b/2-px,cy-b/2-py,cy+b/2-py,z)
    return s
for z,lab in [(11.5,"CB-GEO-007 base El.740.5 -> mid-clay El.729.0"),(17.0,"S-201 base El.746.0 -> mid-clay El.729.0")]:
    print(lab)
    print("  under F-C6 centre (24,26): %.0f psf"%ds(24,26,z))
    print("  under F-C7 centre (48,26): %.0f psf"%ds(48,26,z))
    print("  grid centre between C6,C7,C2,C3 (36,13): %.0f psf"%ds(36,13,z))
    print("  under F-C1 corner (0,0): %.0f psf"%ds(0,0,z))

print("\nPer-footing centre stress at mid-clay (CB-GEO-007 geometry, base El.740.5, z=11.5 ft) and NC consolidation")
def Sc(q,s0=1850): return 0.28*216/1.92*math.log10((s0+q)/s0)
res={}
for i,((cx,cy),b) in enumerate(zip(cols,B)):
    d=ds(cx,cy,11.5); res[i+1]=(d,Sc(d)); print("F-C%d: dsig=%.0f psf Sc=%.2f in"%(i+1,d,Sc(d)))
adj=[]
for i in range(12):
    r,c=i//4,i%4
    for dr,dc,s in [(0,1,24),(1,0,26)]:
        rr,cc=r+dr,c+dc
        if rr<3 and cc<4:
            j=rr*4+cc
            adj.append((abs(res[i+1][1]-res[j+1][1]),i+1,j+1,s))
adj.sort(reverse=True)
for a in adj[:4]: print("F-C%d/F-C%d (%d ft): diff %.2f in"%(a[1],a[2],a[3],a[0]))
