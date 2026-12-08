import re
t=open('/tmp/txt/Commissioning__PXA-2023-0629_Corwyn_Witness_Test_Record_WT-0629-01.pdf.txt').read()
res={}
for m in re.finditer(r'\d+\. (\w+ trip) \((\w+)\):.*?clearing ([\d.]+) s \(limit ([\d.]+) s\)',t):
    res.setdefault(m.group(2),[]).append((float(m.group(3)),float(m.group(4))))
for k,v in res.items():
    c=[a for a,b in v]; print(k,len(v),min(c),max(c),v[0][1],all(a<=b for a,b in v))
ai=[0.41,0.44,0.43,0.39,0.46]; es=[302,301,303,302,304]
print(min(ai),max(ai),min(es),max(es),sum([118,124,121,126,119]))
