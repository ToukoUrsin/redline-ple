import math, openpyxl
# --- current estimate, evaluate all line items
wb=openpyxl.load_workbook('/filesystem/Cost Estimates/DSR_Ph3_Engineers_Estimate.xlsx')
ws=wb['Estimate']
def ext(r):
    q=ws[f'C{r}'].value; p=ws[f'E{r}'].value
    if isinstance(p,str): return None
    return q*p
sec={}
rng={1:range(7,16),2:range(20,33),3:range(37,47),4:list(range(52,60))+list(range(64,73))+[77],5:range(84,97),6:list(range(103,115))+list(range(119,134))+[138],7:range(145,153),8:range(157,169)}
for s,rr in rng.items():
    tot=0
    for r in rr:
        if r==15: tot+=round(0.015*sum(ext(x) for x in range(7,14)),2)
        else: tot+=ext(r)
    sec[s]=tot
for s in sec: print(s, round(sec[s],2))
cons=sum(sec.values()); print('construction',cons)
allow=500000
print('grand', cons+allow, math.ceil((cons+allow)/1000)*1000)
# --- pipe reaches
L=[213.58,183.07,213.58,259.35,259.35,183.07,244.09,205.95,213.58,133.49,194.51,198.33,147.70,240]
print('36',sum(L[0:4]),math.ceil(sum(L[0:4])-1e-9),'48',sum(L[4:7]),math.ceil(sum(L[4:7])),'60',sum(L[7:]),math.ceil(sum(L[7:])))
st=[0,213.58,396.65,610.23,869.58,1128.93,1312.00,1556.09,1762.04,1975.62,2109.11,2303.62,2501.95,2649.65]
print([round(st[i+1]-st[i],2) for i in range(13)])
# --- manholes
mh={'S-1':(2879.10,2872.10),'S-2':(2878.60,2870.83),'S-4':(2877.42,2868.47),'S-6':(2876.10,2865.39),'S-7':(2875.60,2864.31),'S-8':(2874.94,2862.86),'S-10':(2873.85,2860.36),'S-11':(2873.60,2859.57),'S-12':(2873.10,2858.42),'S-14':(2872.10,2856.36)}
extra=0
for k,(r,i) in mh.items():
    d=round(r-i,2); e=round(max(0,d-10),2); extra+=e; print(k,d,e)
print('extra VF',round(extra,2), round(extra,2)*685)
ci={'S-2':(2878.60,2870.83),'S-3':(2878.05,2869.74),'S-4':(2877.42,2868.47),'S-5':(2876.78,2866.93),'S-6':(2876.10,2865.39),'S-8':(2874.94,2862.86),'S-9':(2874.40,2861.63),'S-12':(2873.10,2858.42),'S-13':(2872.55,2857.24)}
for k,(r,i) in ci.items(): print('CI',k,round(r-i,2))
# --- basin volume AEA
el=[2851,2852,2853,2854,2855,2856,2857,2857.91,2858.5,2859.2]
A=[29450,32380,35420,38600,41910,45340,48900,52250,54480,57180]
cum=0
for j in range(1,len(el)):
    v=(A[j-1]+A[j])/2*(el[j]-el[j-1]); cum+=v
    print(el[j], round(v/43560,3), round(cum/43560,3), round(cum/27,1))
print('6.4 acft CY', 6.4*43560/27)
# ramp
h=2859.20-2851.00; Lr=h/0.06; print('ramp L',Lr,'SY',Lr*15/9)
print('path SY',293*12/9)
print('30in LF',(2851.00-2850.75)/0.0025)
