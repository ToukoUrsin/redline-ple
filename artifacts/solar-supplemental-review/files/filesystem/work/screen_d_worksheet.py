"""SRP-3 Rev 3 §4 Screen D worksheet — Feeder ALN-214, Bramwick Commons Solar."""
import openpyxl, datetime as dt, statistics
ws=openpyxl.load_workbook('Studies/ALN-214_AMI_Interval_Load_Export.xlsx').active
rows=[(r[0],r[1]) for r in ws.iter_rows(min_row=5,values_only=True)]
d=dict(rows)
start,end=dt.datetime(2024,7,1),dt.datetime(2025,7,1)
n_exp=int((end-start)/dt.timedelta(minutes=15))
print('intervals in export',len(rows),'expected',n_exp,'missing',n_exp-len(set(d)))
win=lambda t: dt.time(10)<=t.time()<dt.time(16)
day=[(a,b) for a,b in rows if win(a)]
print('daytime intervals evaluated',len(day))
s=sorted(day,key=lambda x:x[1])
print('daytime min',s[0],'next',s[1:4])
print('abs min all hours',min(rows,key=lambda x:x[1]))
# DST sensitivity: if export is standard time, local DST window = 09:00-15:00 std between 2025-03-09 and 2024-11-03
def dstwin(a):
    indst = (dt.datetime(2024,7,1)<=a<dt.datetime(2024,11,3,2)) or (dt.datetime(2025,3,9,2)<=a)
    t=(a+dt.timedelta(hours=1)).time() if indst else a.time()
    return dt.time(10)<=t<dt.time(16)
dd=[(a,b) for a,b in rows if dstwin(a)]
print('DST-shifted window min',min(dd,key=lambda x:x[1]),len(dd))
# anomaly context
for c in [dt.datetime(2025,2,12,11,30),dt.datetime(2025,3,23,3,45)]:
    print(c,[d[c+dt.timedelta(minutes=15*k)] for k in (-2,-1,0,1,2)])
req=1800
print('margin kW',s[0][1]-req,'ratio',req/s[0][1])
