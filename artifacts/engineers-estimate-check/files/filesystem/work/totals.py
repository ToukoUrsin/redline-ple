import math
orig2=1276934.0; cons=4856565.75; allow=500000
d=[]
d.append(('2.35 remove',-14*6400))
d.append(('2.36 add',10*8750))
vf=round(0.71+1.29+2.08+3.49+4.03+4.68+5.74,2)
d.append(('2.38',round(vf*685)))
cy=6.4*43560/27
d.append(('2.44',round(cy*9.75)-97500))
d.append(('2.03',100*138))
ramp=(2859.20-2851.00)/0.06*15/9
d.append(('ramp',round(ramp*9.25)))
path=293*12/9
d.append(('path',round(path*9.25)))
for x in d: print(x)
delta=sum(v for _,v in d)
new2=orig2+delta
print('vf',vf,'cy',cy,round(cy*9.75,2),'ramp',ramp,'path',path)
print('delta',delta,'new2',new2)
nc=cons+delta; print('new cons',nc,'total',nc+allow,'bond',math.ceil((nc+allow)/1000)*1000, 'old',math.ceil((cons+allow)/1000)*1000)
