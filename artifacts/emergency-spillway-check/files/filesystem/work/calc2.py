import math, json
g=32.2; R={}
R['WSEL']=2857.91; R['crest']=2858.50; R['tob']=2859.20; R['grade']=2853.00; R['Q']=88.4
R['crest_minus_wsel']=R['crest']-R['WSEL']; R['tob_minus_crest']=R['tob']-R['crest']; R['tob_minus_wsel']=R['tob']-R['WSEL']
for C in (2.6,3.087):
    R[f'Qcap20_C{C}']=C*20*(R['tob']-R['crest'])**1.5
    R[f'H20_C{C}']=(R['Q']/(C*20))**(2/3)
for C in (2.5,2.6):
    H=(R['Q']/(C*60))**(2/3); R[f'H60_C{C}']=H; R[f'WS60_C{C}']=R['crest']+H; R[f'TOBmin60_C{C}']=R['crest']+H+1.0
    R[f'FB60_C{C}_at2860.30']=2860.30-(R['crest']+H)
R['q60']=R['Q']/60; R['yc']=(R['q60']**2/g)**(1/3); R['Vc']=R['q60']/R['yc']
R['drop']=R['crest']-R['grade']; R['horiz']=3*R['drop']; R['slopelen']=math.hypot(R['horiz'],R['drop'])
R['drop_new']=2860.30-R['grade']; R['horiz_new']=3*R['drop_new']; R['slopelen_new']=math.hypot(R['horiz_new'],R['drop_new'])
S=1/3
R['D50_20']=5.23*S**0.43*(1.35*R['Q']/20)**0.56; R['D50_60']=5.23*S**0.43*(1.35*R['q60'])**0.56
# storage check
els=[2851,2852,2853,2854,2855,2856,2857,2857.91,2858.5,2859.2]
A=[29450,32380,35420,38600,41910,45340,48900,52250,54480,57180]
cum=0;tab=[]
for i in range(1,len(els)):
    inc=(A[i-1]+A[i])/2*(els[i]-els[i-1])/43560; cum+=inc; tab.append((els[i],inc,cum))
R['stor']=tab
# orifice check
Ao=1.5
R['orif']=[(e,qd,0.6*Ao*math.sqrt(2*g*(e-2851.5)),qd/(Ao*math.sqrt(2*g*(e-2851.5)))) for e,qd in ((2853,4.9),(2855,12.6),(2857,23.1),(2857.91,27.9),(2858.5,41.5))]
# 30in RCP 0.25%
D=2.5;Ap=math.pi*D*D/4;Rh=D/4
R['Qfull30']=1.486/0.013*Ap*Rh**(2/3)*0.0025**0.5
R['footprint']=293*195; R['footprint_ac']=293*195/43560
R['parcelE']=2.04
json.dump(R,open('/tmp/w/R.json','w'),indent=1); print(json.dumps(R,indent=1))
