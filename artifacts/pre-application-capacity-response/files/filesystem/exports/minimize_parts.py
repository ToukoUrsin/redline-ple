#!/usr/bin/env python3
"""Remove optional OOXML parts (theme, webSettings, fontTable, app.xml) to minimise upload size; body content unchanged."""
import zipfile, re, sys, shutil
src=sys.argv[1]; tmp=src+'.tmp'
drop={'word/theme/theme1.xml','word/webSettings.xml','word/fontTable.xml','docProps/app.xml'}
with zipfile.ZipFile(src) as zin:
    names=zin.namelist(); data={n:zin.read(n) for n in names if n not in drop}
data['[Content_Types].xml']=re.sub(rb'<Override PartName="/(word/theme/theme1|word/webSettings|word/fontTable|docProps/app)\.xml"[^>]*/>',b'',data['[Content_Types].xml'])
data['word/_rels/document.xml.rels']=re.sub(rb'<Relationship [^>]*Target="(theme/theme1|webSettings|fontTable)\.xml"[^>]*/>',b'',data['word/_rels/document.xml.rels'])
data['_rels/.rels']=re.sub(rb'<Relationship [^>]*Target="docProps/app\.xml"[^>]*/>',b'',data['_rels/.rels'])
# strip theme font refs from styles so no dangling theme lookups
s=data['word/styles.xml'].decode()
s=re.sub(r' w:(asciiTheme|hAnsiTheme|eastAsiaTheme|cstheme)="[^"]*"','',s)
s=re.sub(r' w:themeColor="[^"]*"| w:themeShade="[^"]*"| w:themeTint="[^"]*"','',s)
data['word/styles.xml']=s.encode()
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for n in names:
        if n in data: z.writestr(n,data[n])
shutil.move(tmp,src)
