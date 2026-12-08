import numpy as np, datetime as dt
# Corvane OL-1500R runtime model check: t = E/(P/eta + Ps)
E,eta,Ps=376,0.88,40
tab={20:5.99,30:5.07,40:4.40,50:3.88,60:3.48,80:2.87,100:2.45,150:1.79,200:1.41,300:0.99}
for P,t in tab.items(): print(P,t,round(E/(P/eta+Ps),2))
f=lambda t:(E/t-Ps)*eta
print("load for 5.5 h new:",round(f(5.5),1))
print("load for 4 h new:",round(f(4.0),1))
print("load for 4 h after 20% derate (5.0 h new):",round(f(4/0.8),1))
for P in (50,110): t=E/(P/eta+Ps); print(P,"W ->",round(t,2),"h new,",round(0.8*t,2),"h derated")
# dark time
print(dt.datetime(2025,7,8,15,35)+dt.timedelta(hours=5.5))
# business days 07/15..08/04
d=dt.date(2025,7,15);n=0
while d<=dt.date(2025,8,4):
    n+= d.weekday()<5; d+=dt.timedelta(1)
print("bd",n,"cal",(dt.date(2025,8,4)-dt.date(2025,7,14)).days)
# witness test ranges
print(sum([118,124,121,126,119]))
# string voc
print(17*49.8*(1+0.0027*49), 17*41.6, 9*14*1.25, 5*225+40)
