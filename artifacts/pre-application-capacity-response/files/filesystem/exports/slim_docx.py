#!/usr/bin/env python3
"""Strip python-docx template padding (stylesWithEffects, thumbnail, unused latent styles) to make the file smaller for upload."""
import zipfile, re, sys, shutil
src = sys.argv[1]
tmp = src + '.tmp'
drop = {'word/stylesWithEffects.xml', 'docProps/thumbnail.jpeg'}
with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zout:
    for item in zin.infolist():
        if item.filename in drop:
            continue
        data = zin.read(item.filename)
        if item.filename == '[Content_Types].xml':
            s = data.decode()
            s = re.sub(r'<Override PartName="/word/stylesWithEffects.xml"[^>]*/>', '', s)
            s = re.sub(r'<Override PartName="/docProps/thumbnail.jpeg"[^>]*/>', '', s)
            data = s.encode()
        elif item.filename == 'word/_rels/document.xml.rels':
            s = data.decode()
            s = re.sub(r'<Relationship [^>]*Target="stylesWithEffects.xml"[^>]*/>', '', s)
            data = s.encode()
        elif item.filename == '_rels/.rels':
            s = data.decode()
            s = re.sub(r'<Relationship [^>]*Target="docProps/thumbnail.jpeg"[^>]*/>', '', s)
            data = s.encode()
        elif item.filename == 'word/styles.xml':
            s = data.decode()
            s = re.sub(r'<w:latentStyles.*?</w:latentStyles>', '', s, flags=re.S)
            data = s.encode()
        zout.writestr(item.filename, data)
shutil.move(tmp, src)
