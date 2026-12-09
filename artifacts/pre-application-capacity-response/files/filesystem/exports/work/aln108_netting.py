import openpyxl, datetime as dt
wb=openpyxl.load_workbook('Queue/2025-07-14_Active_Queue_Report.xlsx')
ws=wb['Active Queue']
pub=dt.datetime(2024,5,15); memo=dt.datetime(2024,10,15)
def mw(s):
    v,u=s.split(); v=float(v); return v/1000 if u=='kW' else v
rows=[r for r in ws.iter_rows(min_row=2,values_only=True) if r[4]=='ALN-108']
ids=[r[0] for r in ws.iter_rows(min_row=2,values_only=True)]
print('dup ids:',len(ids)-len(set(ids)), 'rows', len(ids))
post=0
for r in rows:
    tag='POST-PUB' if r[5]>pub else 'pre-pub'
    tag2=' (after 10/15/2024 memo)' if r[5]>memo else ''
    print(r[0],r[1],r[3],mw(r[3]),r[5].date(),r[6],tag+tag2)
    if r[5]>pub: post+=mw(r[3])
print('post-pub total MW',round(post,3),'net',round(3.0-post,3),'shortfall vs 3MW',round(3.0-(3.0-post),3))
