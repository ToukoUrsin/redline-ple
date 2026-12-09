import zipfile, re, shutil
src='/filesystem/ALN-108_PreApplication_Response.docx'; tmp='/tmp/slim.docx'
drop={'docProps/thumbnail.jpeg','word/stylesWithEffects.xml','customXml/item1.xml','customXml/itemProps1.xml','customXml/_rels/item1.xml.rels'}
zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)
for it in zin.infolist():
    if it.filename in drop: continue
    data=zin.read(it.filename)
    if it.filename=='[Content_Types].xml':
        s=data.decode(); s=re.sub(r'<Override PartName="/word/stylesWithEffects.xml"[^>]*/>','',s); s=re.sub(r'<Override PartName="/customXml/itemProps1.xml"[^>]*/>','',s); s=s.replace('<Default Extension="jpeg" ContentType="image/jpeg"/>',''); data=s.encode()
    if it.filename=='_rels/.rels':
        s=data.decode(); s=re.sub(r'<Relationship Id="rId2"[^>]*thumbnail[^>]*/>','',s); data=s.encode()
    if it.filename=='word/_rels/document.xml.rels':
        s=data.decode(); s=re.sub(r'<Relationship [^>]*stylesWithEffects[^>]*/>','',s); s=re.sub(r'<Relationship [^>]*customXml"[^>]*/>','',s); data=s.encode()
    if it.filename=='word/styles.xml':
        # drop latent style list (large, optional)
        s=data.decode(); s=re.sub(r'<w:latentStyles.*?</w:latentStyles>','',s,flags=re.S); data=s.encode()
    zout.writestr(it.filename,data)
zout.close(); shutil.move(tmp,src)
