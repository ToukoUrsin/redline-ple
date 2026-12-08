import math, datetime as dt, subprocess, openpyxl, shutil, os
# 1. Street tree requirement - CC_Shade_Canopy_Guidance s.2: medium canopy 1 per 20 lf, round up per frontage, sum
fr = {"Windmill Ln.":(2560,34),"Interior collector (both sides)":(1180,16),"Rainbow Blvd. entry":(420,8)}
tot_req=tot_shown=tot_lf=0
for k,(lf,shown) in fr.items():
    req=math.ceil(lf/20); tot_req+=req; tot_shown+=shown; tot_lf+=lf
    print(f"{k}: {lf} lf -> req {req}, shown {shown}, short {req-shown}, lf/tree shown {lf/shown:.1f}")
print("TOTAL", tot_lf, tot_req, tot_shown, tot_req-tot_shown, f"ratio {tot_req/tot_shown:.2f}", f"lf/tree {tot_lf/tot_shown:.1f}")
# Rainbow west boundary length from C-2 control points CP-101 / CP-110
print("Rainbow west boundary CP-101->CP-110:", round(24180562.14-24179897.05,2), "req at 1/20:", math.ceil((24180562.14-24179897.05)/20))
# Windmill south boundary CP-110 -> CP-120 -> CP-119
p110=(24179897.05,785412.06); p120=(24179947.46,786732.06); p119=(24179997.87,788052.06)
d=lambda a,b: math.hypot(a[0]-b[0],a[1]-b[1])
print("Windmill south boundary:", round(d(p110,p120)+d(p120,p119),2))
# 2. Irrigation arithmetic (worksheet rates, 08/15/2026)
GAL_AF=325851
for n in (74, 208+6+10):
    print(n,"trees ->", n*2000, "gal/yr", round(n*2000/GAL_AF,3), "ac-ft/yr")
print("delta street trees +150 ->", 150*2000, "gal/yr", round(150*2000/GAL_AF,3),"ac-ft")
turf=round(18400*5.5/43560,2); drip=round(22200/43560,2); trees=round(74*2000/GAL_AF,2)
print("as-submitted total", turf, drip, trees, round(turf+drip+trees,2))
# 3. Estimate tree line
print("tree line 7.09 now", 64*485, "with +150:", (64+150)*485, "delta", 150*485)
# 4. Dates
hol={dt.date(2026,11,26),dt.date(2026,11,27),dt.date(2026,12,25),dt.date(2027,1,1)}
d0=dt.date(2026,11,30); n=0; d=d0
while n<20:
    d+=dt.timedelta(1)
    if d.weekday()<5 and d not in hol: n+=1
print("20 business days after 11/30/2026 (excl 11/26,11/27,12/25,1/1):", d, d.strftime("%A"))
# without Thanksgiving-type holidays irrelevant (after 11/30); excluding only 12/25:
rec=dt.date(2024,12,23); nrs=dt.date(2026,12,23)
print("NRS 278.360 successive map: 2 yrs after", rec, "->", nrs, nrs.strftime("%A"), "; margin from 12/18:", (nrs-dt.date(2026,12,18)).days, "days")
for s in ["2026-10-28","2026-10-31","2026-11-04","2026-11-13","2026-11-20","2026-11-22","2026-11-25","2026-11-30","2026-12-06","2026-12-16","2026-12-18","2026-12-23","2026-12-31"]:
    x=dt.date.fromisoformat(s); print(s, x.strftime("%a"))
print("TAB 11/18 app deadline 10/28 passed by", (dt.date(2026,10,31)-dt.date(2026,10,28)).days, "days at memo date")
print("CCWRD expired 09/30/2026; days expired at 10/31:", (dt.date(2026,10,31)-dt.date(2026,9,30)).days)
