import math
tests=[('FD-14','B-3',124.8,6.1,105.2),('FD-15','D-5',123.5,9.8,104.1),('FD-16','F-4',122.9,10.4,103.6),('FD-17','G-2',126.1,5.8,106.3)]
for name,(mdd,wopt) in {'D1557C VMT-25-0918-P04 (Larchwood Pit)':(128.4,9.2),'D698A VMT-2024-0403-P1B (Wexford Ridge)':(118.6,12.1)}.items():
  print(name,'min dd',round(0.95*mdd,2),'w window',round(wopt-1,1),round(wopt+2,1))
  for t,g,dd,w,rep in tests:
    pc=dd/mdd*100; dw=w-wopt
    print(f'  {t} {g} dd={dd} w={w} PC={pc:.1f}% (rep {rep}) dW={dw:+.1f} dens={"OK" if pc>=95 else "FAIL"} moist={"OK" if -1<=dw<=2 else "FAIL"} margin_dd={dd-0.95*mdd:+.1f}pcf')
print('freq: 11400/5000=',11400/5000,'->',max(3,math.ceil(11400/5000)))
print('RFI065 500sf ->',math.ceil(11400/500))
print('lift compacted 7.2 in vs probe 6 in, untested',7.2-6.0)
print('Single-OMC feasibility: w in [wopt-1, wopt+2] -> wopt in [w-2, w+1]')
lo=-1e9;hi=1e9
for t,g,dd,w,rep in tests:
  print(f'  {t}: wopt {w-2:.1f} to {w+1:.1f}'); lo=max(lo,w-2); hi=min(hi,w+1)
print('intersection',lo,hi,'EMPTY' if lo>hi else 'nonempty')
