"""Schedule and count checks for memo DSR Ph3 L-4 street tree revision (10/31/2026)."""
import math, datetime as dt
D=lambda s: dt.datetime.strptime(s,'%m/%d/%Y').date()
def add_bd(start,n,hol=()):
    d=start;k=0
    while k<n:
        d+=dt.timedelta(days=1)
        if d.weekday()<5 and d not in hol: k+=1
    return d
def back_bd(end,n,hol=()):
    d=end;k=0
    while k<n:
        d-=dt.timedelta(days=1)
        if d.weekday()<5 and d not in hol: k+=1
    return d
# 1. Tree counts per L-2 frontage summary, rounded up per frontage (CP-PW-GM-2025-04 sec.2)
fr={'Windmill Ln':(2560,34),'Interior collector (both sides)':(1180,16),'Rainbow Blvd':(420,8)}
tr=0;ts=0
for k,(lf,s) in fr.items():
    r=math.ceil(lf/20);tr+=r;ts+=s
    print(f'{k}: {lf} lf -> {r} req, {s} shown, short {r-s}, avg spacing shown {lf/s:.1f} ft')
print('TOTAL',sum(v[0] for v in fr.values()),'lf',tr,'req',ts,'shown',tr-ts,'short')
# 2. Boundary geometry from C-2/C-3 control points
import math as m
P={'CP-101':(24180562.14,785412.06),'CP-110':(24179897.05,785412.06),'CP-120':(24179947.46,786732.06),'CP-119':(24179997.87,788052.06)}
d=lambda a,b:m.hypot(P[a][0]-P[b][0],P[a][1]-P[b][1])
w=d('CP-110','CP-120')+d('CP-120','CP-119'); r=d('CP-101','CP-110')
print(f'Windmill south boundary CP-110->CP-120->CP-119: {w:.2f} ft (L-2 says 2,560; diff {w-2560:.2f}) -> {math.ceil(w/20)} trees')
print(f'Rainbow west boundary CP-101->CP-110: {r:.2f} ft (L-2 says 420; diff {r-420:.2f}) -> {math.ceil(r/20)} trees')
# 3. Irrigation: per-tree rate 2,000 gal/yr (Ocotillo worksheet Tab 1 row 3)
print('existing tree line', 74*2000, 'gal ->', round(74*2000/325851,2),'ac-ft; each added tree +2000 gal = ',round(2000/325851,4),'ac-ft')
print('existing total', round(18400*5.5/43560,2)+round(22200/43560,2)+round(74*2000/325851,2))
# 4. Estimate line 7.09
print('EE 7.09 now', 64*485)
# 5. Map clock
rec=D('12/23/2024'); dl=dt.date(rec.year+2,rec.month,rec.day); print('NRS 278.360 successive map deadline',dl,(dl-D('10/31/2026')).days,'days from 10/31; 12/18 margin',(dl-D('12/18/2026')).days)
# 6. Second-round review 20 business days (CC-PW letter, Resubmittal Instructions), weekdays only (no holidays assumed)
for s in ['11/16/2026','11/20/2026','11/25/2026','11/30/2026']:
    print('resubmit',s,'-> 20 weekdays ends',add_bd(D(s),20))
print('latest resubmittal for 20 weekdays to end 12/18:',back_bd(D('12/18/2026'),20))
print('latest resubmittal for 20 weekdays to end 12/23:',back_bd(D('12/23/2026'),20))
# 7. TAB
print('TAB 12/16 filing 11/25 days from 10/31:',(D('11/25/2026')-D('10/31/2026')).days)
print('Sewer conf expired 09/30/2026, days lapsed at 10/31:',(D('10/31/2026')-D('09/30/2026')).days)
print('Title effective 07/01/2026 age at 11/30:',(D('11/30/2026')-D('07/01/2026')).days,'days')
for s in ['10/31/2026','11/25/2026','11/30/2026','12/16/2026','12/18/2026','12/23/2026','12/28/2026']: print(s,D(s).strftime('%A'))
# 8. Irrigation: tree component only, Ocotillo rate 2,000 gal/tree/yr (Irrigation worksheet Tab 4); 1 ac-ft = 325,851 gal
GPA=325851
cur=(58+6+10)*2000; new=(208+6+10)*2000
print('tree gal now',cur,round(cur/GPA,3),'ac-ft; at 208 street trees',new,round(new/GPA,3),'ac-ft; increase',round((new-cur)/GPA,3))
turf=round(18400*5.5/43560,2); drip=round(22200/43560,2)
print('worksheet total now',round(turf+drip+round(cur/GPA,2),2),'; with 208 street trees, turf/drip unchanged',round(turf+drip+round(new/GPA,2),2))
# 9. Estimate line 7.09 increase at 208 street trees
print('EE 7.09 now',64*485,'at 214 trees',214*485,'increase',150*485)
# 10. Tracker/title checks
print('11/22/2026 is',D('11/22/2026').strftime('%A'))
print('Title report effective 07/01/2026; six months later = 01/01/2027; age at 11/30/2026:',(D('11/30/2026')-D('07/01/2026')).days,'days')
