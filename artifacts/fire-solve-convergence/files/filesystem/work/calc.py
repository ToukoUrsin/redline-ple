import math
D=3.0; f=1.5*D**-0.5; T=1/f
print('f',f,'T',T)
Tobs=1.15; fobs=1/Tobs
print('fobs',fobs,'dT%',(Tobs-T)/T*100,'df%',(fobs-f)/f*100)
wi=T/25; print('wi max',wi, 'samples at .0461',T/0.0461,'at .0462',T/0.0462,'at 0.1',T/0.1, 'delivered 1.0 s', T/1.0)
samp=20*T; print('20 periods',samp,'end min',8+samp)
end=31.10
rate=40.0/345  # s per min
for e in (end,31.09,60):
  m=e/rate; print(e,'per case min',m,divmod(round(m),60),'matrix',divmod(round(6*m),60), 6*m)
a3=24060/3600; print('a3 h',a3,'core-h',a3*64,'node-h',a3*64/16)
m=end/rate; print('ratio',24060/60/m, 'diff min',24060/60-m)
print('share of matrix',24060/60/(6*m))
# log profile at 2m
print(8*math.log((2+0.03)/0.03)/math.log((6.1+0.03)/0.03))
print('steps on study dt',end/2.2e-3)
print('Zref',20*0.3048)
print('met 240 toward', (math.sin(math.radians(60)),math.cos(math.radians(60))), 'flowDir', math.cos(math.radians(240)),math.sin(math.radians(240)))
print('a3 iter time', 24060/800, (18646.5-10547.2)/(775-425), 24060-18646.5)
