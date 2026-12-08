#!/usr/bin/env python3
"""Prune unused styles and customXml from a python-docx output to minimize size (content unchanged)."""
import zipfile, re, sys, shutil
from lxml import etree
src = sys.argv[1]
tmp = src + '.tmp'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ns = {'w': W}
with zipfile.ZipFile(src) as zin:
    names = zin.namelist()
    data = {n: zin.read(n) for n in names}
doc = data['word/document.xml'].decode()
used = set(re.findall(r'w:(?:pStyle|rStyle|tblStyle) w:val="([^"]+)"', doc))
st = etree.fromstring(data['word/styles.xml'])
styles = {s.get(f'{{{W}}}styleId'): s for s in st.findall('w:style', ns)}
# defaults
for s in styles.values():
    if s.get(f'{{{W}}}default') == '1':
        used.add(s.get(f'{{{W}}}styleId'))
# closure over basedOn / link / next
changed = True
while changed:
    changed = False
    for sid in list(used):
        s = styles.get(sid)
        if s is None:
            continue
        for tag in ('basedOn', 'link'):
            e = s.find(f'w:{tag}', ns)
            if e is not None and e.get(f'{{{W}}}val') not in used:
                used.add(e.get(f'{{{W}}}val')); changed = True
for sid, s in styles.items():
    if sid not in used:
        st.remove(s)
    else:
        nx = s.find('w:next', ns)
        if nx is not None and nx.get(f'{{{W}}}val') not in used:
            s.remove(nx)
data['word/styles.xml'] = etree.tostring(st, xml_declaration=True, encoding='UTF-8', standalone=True)
print('kept styles:', sorted(used))
# drop customXml
drop = [n for n in names if n.startswith('customXml/')]
for n in drop:
    del data[n]
data['word/_rels/document.xml.rels'] = re.sub(rb'<Relationship [^>]*Target="\.\./customXml/[^"]*"[^>]*/>', b'', data['word/_rels/document.xml.rels'])
data['[Content_Types].xml'] = re.sub(rb'<Override PartName="/customXml/[^"]*"[^>]*/>', b'', data['[Content_Types].xml'])
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zout:
    for n in names:
        if n in data:
            zout.writestr(n, data[n])
shutil.move(tmp, src)
