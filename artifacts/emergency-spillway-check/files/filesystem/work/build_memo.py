import math, sys
sys.path.insert(0, '/filesystem/work')
src = open('/filesystem/work/spillway_values.py').read().replace("if __name__ == '__main__':", "if False:")
ns = {}; exec(src, ns)
v, v2, v3, v4, v5 = ns['v'], ns['v2'], ns['v3'], ns['v4'], ns['v5']
import json
R = json.load(open('/filesystem/work/final_design_values.json'))

def f(x):
    """Full precision; only strips binary floating-point noise beyond 10 decimals."""
    s = ('%.10f' % x).rstrip('0').rstrip('.')
    if abs(x) >= 1000:
        i, _, dec = s.partition('.'); s = '{:,}'.format(int(i)) + ('.' + dec if dec else '')
    return s

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)

def P(text='', bold=False, italic=False, size=None, align=None, space=4):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space)
    return p

def PR(parts, style=None):
    p = d.add_paragraph(style=style) if style else d.add_paragraph()
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    p.paragraph_format.space_after = Pt(4)
    return p

def B(text, boldlead=None):
    p = d.add_paragraph(style='List Bullet')
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def N(text, boldlead=None):
    p = d.add_paragraph(style='List Number')
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def H(text, lvl=1):
    h = d.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)

def T(headers, rows, widths=None):
    t = d.add_table(rows=1, cols=len(headers)); t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9)
        shade(c, 'D9E2F3')
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(str(val)); r.font.size = Pt(9)
    if widths:
        t.autofit = False
        for i, w in enumerate(widths):
            t.columns[i].width = Inches(w)
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

exec(open('/filesystem/work/memo_body.py').read())

d.save('/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx')
print('saved')
