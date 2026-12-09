import zipfile, re, shutil
from lxml import etree
src='/filesystem/ALN-108_PreApplication_Response.docx'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'; ns={'w':W}
z=zipfile.ZipFile(src); files={n:z.read(n) for n in z.namelist()}; z.close()
doc=etree.fromstring(files['word/document.xml']); sty=etree.fromstring(files['word/styles.xml'])
used=set(e.get('{%s}val'%W) for e in doc.iter() if etree.QName(e).localname in ('pStyle','rStyle','tblStyle'))
byid={s.get('{%s}styleId'%W):s for s in sty.findall('w:style',ns)}
# closure over basedOn/link/next
stack=list(used)|set() if False else list(used)
for s in byid.values():
    if s.get('{%s}default'%W)=='1': stack.append(s.get('{%s}styleId'%W))
keep=set()
while stack:
    i=stack.pop()
    if i in keep or i not in byid: continue
    keep.add(i)
    for tag in ('basedOn','link','next'):
        e=byid[i].find('w:'+tag,ns)
        if e is not None: stack.append(e.get('{%s}val'%W))
for i,s in byid.items():
    if i not in keep: sty.remove(s)
files['word/styles.xml']=etree.tostring(sty,xml_declaration=True,encoding='UTF-8',standalone=True)
out=zipfile.ZipFile('/tmp/p.docx','w',zipfile.ZIP_DEFLATED,compresslevel=9)
order=['[Content_Types].xml']+[n for n in files if n!='[Content_Types].xml']
for n in order: out.writestr(n,files[n])
out.close(); shutil.move('/tmp/p.docx',src)
print(sorted(keep))
