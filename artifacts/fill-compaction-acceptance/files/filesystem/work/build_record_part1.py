# Build Item 054 Materials Acceptance Record from Thelbridge template
import copy, docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TPL = '/filesystem/Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx'
OUT = '/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx'
doc = docx.Document(TPL)
P = doc.paragraphs

def fmt_run(r, bold=False, italic=False, size=10, color=None):
    r.font.name = 'Calibri'
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), 'Calibri')
    r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = RGBColor.from_string(color)

class Cursor:
    """Inserts content sequentially after an anchor element."""
    def __init__(self, anchor_el):
        self.el = anchor_el
    def _place(self, new_el):
        self.el.addnext(new_el); self.el = new_el
    def para(self, text='', bold=False, italic=False, size=10, indent=None, after=80, runs=None, keep=False):
        p = doc.add_paragraph()
        self._place(p._p)
        if runs is None:
            runs = [(text, bold)]
        for t, b in runs:
            fmt_run(p.add_run(t), bold=b, italic=italic, size=size)
        pf = p.paragraph_format
        pf.space_after = Pt(after / 20 * 1.0) if after else Pt(0)
        pf.space_before = Pt(0)
        if indent is not None:
            pf.left_indent = Pt(indent)
        if keep: pf.keep_with_next = True
        return p
    def sub(self, text):
        return self.para(text, bold=True, size=10, after=60, keep=True)
    def bullet(self, text, lead=None, indent=14):
        runs = [('\u2022  ', False)]
        if lead: runs.append((lead, True))
        runs.append((text, False))
        p = self.para(runs=runs, indent=indent, after=60)
        p.paragraph_format.first_line_indent = Pt(-9)
        return p
    def table(self, header, rows, widths=None, size=8.5):
        t = doc.add_table(rows=1, cols=len(header))
        t.style = None
        tbl = t._tbl
        # borders
        tblPr = tbl.tblPr
        b = OxmlElement('w:tblBorders')
        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '7F7F7F')
            b.append(x)
        tblPr.append(b)
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; c.text = ''
            fmt_run(c.paragraphs[0].add_run(h), bold=True, size=size)
            sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), 'D9D9D9')
            c._tc.get_or_add_tcPr().append(sh)
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                bold = False
                if isinstance(v, tuple): v, bold = v
                cells[i].text = ''
                fmt_run(cells[i].paragraphs[0].add_run(str(v)), bold=bold, size=size)
        if widths:
            from docx.shared import Inches
            t.autofit = False
            lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
            grid = tbl.tblGrid
            for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
                gc.set(qn('w:w'), str(int(widths[i] * 1440)))
            for row in t.rows:
                for i, w in enumerate(widths):
                    row.cells[i].width = Inches(w)
        # repeat header row
        trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
        self._place(tbl)
        self.para('', after=40)
        return t

def find(text):
    for p in doc.paragraphs:
        if p.text.strip() == text:
            return p
    raise KeyError(text)

def set_field(label, value):
    p = find(label) if label != 'To:' else [q for q in doc.paragraphs if q.text.startswith('To:')][0]
    # remove existing non-label runs
    for r in p.runs[1:]:
        r._element.getparent().remove(r._element)
    fmt_run(p.add_run('\t' + value if label == 'To:' else '  ' + value), size=10)

def section_cursor(heading, instruction):
    """Remove instruction paragraph and the empty placeholder; return a cursor after heading."""
    h = find(heading)
    ins = find(instruction)
    nxt = ins._p.getnext()
    ins._p.getparent().remove(ins._p)
    if nxt is not None and nxt.tag == qn('w:p') and ''.join(nxt.itertext()).strip() == '':
        nxt.getparent().remove(nxt)
    return Cursor(h._p)
