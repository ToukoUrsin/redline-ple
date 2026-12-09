import copy, datetime
import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.table import Table

TPL = '/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx'
OUT = '/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx'
d = docx.Document(TPL)
body = d.element.body
P = d.paragraphs

def find(txt):
    for p in d.paragraphs:
        if p.text.strip().startswith(txt):
            return p
    raise KeyError(txt)

def fmt_run(r, bold=False, italic=False, size=10, color=None):
    r.font.name = 'Calibri'
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), 'Calibri')
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = RGBColor.from_string(color)

class Cursor:
    def __init__(self, after_el):
        self.el = after_el
    def _add(self, new_el):
        self.el.addnext(new_el)
        self.el = new_el
    def para(self, segments, space_after=4, indent=None, first=None, keep=False, align=None):
        """segments: str or list of (text, style) where style in '', 'b', 'i', 'bi'"""
        p = OxmlElement('w:p')
        self._add(p)
        para = Paragraph(p, d._body)
        if isinstance(segments, str):
            segments = [(segments, '')]
        for txt, st in segments:
            r = para.add_run(txt)
            fmt_run(r, bold='b' in st, italic='i' in st)
        pf = para.paragraph_format
        pf.space_after = Pt(space_after)
        pf.space_before = Pt(0)
        if indent is not None:
            pf.left_indent = Inches(indent)
        if first is not None:
            pf.first_line_indent = Inches(first)
        if keep:
            pf.keep_with_next = True
        if align == 'j':
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        return para
    def sub(self, text):
        return self.para([(text, 'b')], space_after=3, keep=True)
    def bullet(self, segments, level=0):
        if isinstance(segments, str):
            segments = [(segments, '')]
        return self.para([('\u2022  ', '')] + segments, indent=0.25 + 0.25 * level, first=-0.17, space_after=2)
    def numbered(self, label, segments, indent=0.35):
        if isinstance(segments, str):
            segments = [(segments, '')]
        return self.para([(label + '  ', 'b')] + segments, indent=indent, first=-indent + 0.0 if False else -0.3, space_after=3)
    def table(self, header, rows, widths, size=8.5, bold_first_col=False):
        t = d.add_table(rows=1, cols=len(header))
        t.style = None
        tblPr = t._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            e = OxmlElement('w:' + b)
            e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '7F7F7F')
            borders.append(e)
        tblPr.append(borders)
        def fill(cell, text, bold=False, shade=None):
            cell.text = ''
            par = cell.paragraphs[0]
            lines = text.split('\n')
            for i, ln in enumerate(lines):
                if i:
                    par = cell.add_paragraph()
                r = par.add_run(ln)
                fmt_run(r, bold=bold, size=size)
                par.paragraph_format.space_after = Pt(0)
            if shade:
                tcPr = cell._tc.get_or_add_tcPr()
                sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), shade)
                tcPr.append(sh)
        for i, h in enumerate(header):
            fill(t.rows[0].cells[i], h, bold=True, shade='E7E6E6')
        # repeat header row
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                fill(cells[i], str(v), bold=(bold_first_col and i == 0))
        t.autofit = False
        grid = t._tbl.tblGrid
        for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(widths[i] * 1440)))
        tblW = tblPr.find(qn('w:tblW'))
        if tblW is None:
            tblW = OxmlElement('w:tblW'); tblPr.append(tblW)
        tblW.set(qn('w:type'), 'dxa'); tblW.set(qn('w:w'), str(int(sum(widths) * 1440)))
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
        el = t._tbl
        el.getparent().remove(el)
        self._add(el)
        # spacer
        self.para('', space_after=2)
        return t

def set_header_line(label, value):
    p = find(label)
    # remove existing value runs except label
    runs = p.runs
    for r in runs[1:]:
        r._element.getparent().remove(r._element)
    r = p.add_run('\t' + value)
    fmt_run(r, size=10)
    # tab stop consistent
    pPr = p._p.get_or_add_pPr()
    if pPr.find(qn('w:tabs')) is None:
        tabs = OxmlElement('w:tabs'); tab = OxmlElement('w:tab')
        tab.set(qn('w:val'), 'left'); tab.set(qn('w:pos'), '1200'); tabs.append(tab); pPr.insert(0, tabs)
    return p

MEMO_DATE = '07/20/2026'
set_header_line('To:', 'Adrian Vance, Project Engineer, Thelbridge Project Management Services')
set_header_line('From:', 'Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services')
datep = set_header_line('Date:', MEMO_DATE)
# Cc line after Date (template has no Cc line; added to header block, sections unchanged)
ccp = copy.deepcopy(datep._p)
datep._p.addnext(ccp)
ccpar = Paragraph(ccp, d._body)
ccpar.runs[0].text = 'Cc:'
ccpar.runs[1].text = '\tRachel Marlbeck, University Program Director, Thornbury State University'
subj = set_header_line('Subject:', 'Item 051 \u2014 Block C spread footings: long-term settlement of the CL clay \u2014 Verification memorandum (Package A, Birchwood Village Expansion Program)')
# hanging indent for subject
subj.paragraph_format.left_indent = Inches(0.833)
subj.paragraph_format.first_line_indent = Inches(-0.833)

# remove guidance paragraphs + empty placeholder paragraphs following headings
guid = ['State the verification register item', 'List each document relied on', 'Cite the governing requirements',
        'Number each finding', 'State the determination, the disposition']
heads = {}
for h in ['1.  PURPOSE', '2.  DOCUMENTS REVIEWED', '3.  BASIS OF REVIEW', '4.  FINDINGS', '5.  CONCLUSION AND RECOMMENDATION']:
    heads[h] = find(h)
for g in guid:
    gp = find(g)
    nxt = gp._p.getnext()
    gp._p.getparent().remove(gp._p)
    # remove the empty placeholder paragraph after guidance
    if nxt is not None and nxt.tag == qn('w:p') and Paragraph(nxt, d._body).text.strip() == '':
        nxt.getparent().remove(nxt)

# ---------------- 1. PURPOSE ----------------
c = Cursor(heads['1.  PURPOSE']._p)
c.para([('This memorandum addresses ', ''), ('Item 051', 'b'),
        (' of the Thelbridge Review Comment and Verification Register \u2014 Package A (REGISTER tab, row 051; Category Geotechnical / Design; '
         'reviewer R. Nimkar; required by 07/20/2026, two days before the 07/22/2026 Level-3 concrete placement hold-point). The register scope is: '
         '\u201cVerify Block C spread-footing foundations for long-term settlement over the compressible CL clay (Cc 0.28, e0 0.92, \u03c3\u2032p 1,900 psf; 18 ft layer) '
         'with stress increase \u0394\u03c3 900 psf at mid-layer against settlement tolerance 1 in total / 0.5 in differential. Verify that the settlement analysis '
         'is complete and reconciled against the project tolerances; correlate with monitoring reading of 0.61 in cumulative on 06/26/2026.\u201d', '')], align='j')
c.para('Three questions are determined: (a) whether the Engineer of Record\u2019s settlement analysis (Calculation CB-GEO-007) is complete and computes the long-term '
       'consolidation settlement of the clay as the geotechnical report requires; (b) whether predicted total and differential settlement of the Block C spread '
       'footings conform to the project tolerances; and (c) whether the Block C monitoring record (latest reading 06/26/2026) is consistent with the design '
       'prediction. The consequence of the result for load application on Block C, including the 07/22/2026 Level-3 placement, is stated in Section 5.', align='j')
c.para([('Result in brief: ', 'b'), ('Item 051 is NOT VERIFIED. The consolidation settlement was never computed (CB-GEO-007 Sheet 4 is blank), and when it is computed from the '
        'recorded parameters the predicted long-term settlement of the governing footing is about 6.3 in against the 1.0 in tolerance. This is a non-conformance; '
        'Block C is on hold for any additional load, and Item 051 does not support releasing the Level-3 placement.', '')], align='j')

# ---------------- 2. DOCUMENTS REVIEWED ----------------
c = Cursor(heads['2.  DOCUMENTS REVIEWED']._p)
c.para('The record held in /Birchwood/PackageA was reviewed. The documents relied on are listed below. Page or sheet references in Section 4 refer to these documents.', align='j')
docs = [
 ('D1', 'Thelbridge Review Comment and Verification Register \u2014 Package A (Thelbridge_Verification_Register_PkgA.xlsx); tabs REGISTER (row 051), REVIEWER ASSIGNMENTS, REFERENCE VALUES, SCHEDULE', 'REFERENCE VALUES last updated 07/15/2026'),
 ('D2', 'Kelbrook Geotechnical, Geotechnical Investigation Report KGI-2024-0417 Rev.2 (A. Roscombe, PE); \u00a71 Executive Summary, \u00a75.2 Table 5-1, \u00a76.3, \u00a77.1, \u00a78.1 Table 8-1, \u00a79.1', '02/14/2025 (supersedes Rev.1 of 12/12/2024)'),
 ('D3', 'Vantree Materials Testing, Laboratory Consolidation Test Report ASTM D2435, VMT-2025-0109-CON Rev.0 (T. Brennard, PE); sheets Cover, B-06 U3, B-08 U2, Summary \u2014 Design Params', '01/09/2025'),
 ('D4', 'Vantree, Geotechnical Laboratory Index Test Data, VMT-2024-0917-PkgA-INDEX (Geotech_Index_Test_Data.xlsx); sheets INDEX TESTS, SUMMARY', '01/09/2025'),
 ('D5', 'Kelbrook, Boring Logs and Groundwater Monitoring B-01 to B-09 (KGI-2024-0417); B-06 log p.9, B-09 log (Block C centre) p.11', 'Borings drilled 10/28/2024\u201311/22/2024'),
 ('D6', 'Calloway Braddock, Calculation CB-GEO-007 Rev.0 \u201cBlock C Spread Footing Settlement\u201d (G. Nash, PE; checked M. Halbrook, PE); Sheets 1 (Cover) to 5', '09/30/2025'),
 ('D7', 'Specification Section 31 20 00 Earth Moving Rev.3, Article 3.6 Settlement Tolerance (page 5 of 6)', '03/06/2026'),
 ('D8', 'Calloway Braddock, Design Basis Memorandum CB-DBM-001 Rev.2; \u00a77.3 (p.7) and \u00a79 (p.9)', '11/14/2025'),
 ('D9', 'Sheet S-101 Foundation Plan Rev.4 \u2014 \u201cBlock C \u2014 Spread Footings\u201d notes', '05/29/2026'),
 ('D10', 'Sheet S-201 Foundation Sections and Details Rev.4 \u2014 Detail 3/S-201 Typical Spread Footing \u2014 Block C', '05/29/2026'),
 ('D11', 'Sheet S-310 Podium Framing Plan Rev.4 \u2014 General Note 1', '05/29/2026'),
 ('D12', 'Submittal 03-SD-L3 Rev.1, Level-3 slab cage placing drawings (EOR reviewed 06/18/2026); Sheets 6/11\u20139/11', '06/12/2026'),
 ('D13', 'Rowan Bay Constructors, Settlement Monitoring Records \u2014 Block C Spread Footings (SM-BLKC-2026-Rev14); sheets Cover, Monitoring Points, Readings, Trend Chart, Notes', 'Rounds 12/12/2025 to 06/26/2026'),
 ('D14', 'Kelbrook, Field Observation Report KGI-FO-2026-0528 \u2014 Excavation and Groundwater, \u00a73.1', '05/28/2026'),
 ('D15', 'Thelbridge, Monthly Progress Report No. 14 \u2014 June 2026, \u00a75.5 and \u00a76', 'June 2026'),
 ('D16', 'Thelbridge, Progress Meeting Minutes No. 26, items 26.2.1, 26.4.1, 26.7.1', 'Meeting 07/09/2026, issued 07/10/2026'),
 ('D17', 'Thelbridge, Pre-pour Reinforcement and Cover Inspection, Form TPM-PP-2026-07, Item 6 (Block C spread footings)', '07/13/2026'),
 ('D18', 'E-mail R. Marlbeck to A. Vance, \u201cWritten Verification Required Before Permanent Work \u2014 Level-3 Pour and Related Items\u201d', '07/06/2026'),
 ('D19', 'E-mail S. Kendrow to A. Vance, \u201cLevel-3 Pour Readiness Notification \u2014 Placement 0530 on 07/22/2026\u201d', '07/14/2026'),
 ('D20', 'Project Directory and Distribution List Rev.4 (roles and contacts)', '06/30/2026'),
]
c.table(['Ref.', 'Document (title, number, revision, parts used)', 'Date'], docs, [0.45, 4.6, 1.65])
c.para([('Reviewer\u2019s working: ', 'b'), ('the calculations in Section 4 were run in Python and are kept with this review as work/item051_calcs.py and its output '
        'work/item051_calcs_output.txt. Each key result was cross-checked a second way (Kelbrook Table 8-1, a Cr/Cc split computation and a re-run of the '
        'CB-GEO-007 Schmertmann arithmetic).', '')], align='j')
c.para([('Not in the record: ', 'b'), ('the following are cited by the documents above or are needed for this item, but none of the files contains them: (i) the '
        '\u201cOwner\u2019s Basis of Design memo (Rev.1, 06/12/2025)\u201d cited as the criteria source in CB-GEO-007 Sheet 1; (ii) the \u201cproject settlement monitoring '
        'plan\u201d cited on S-101 Rev.4; (iii) any as-built record of Block C footing dimensions and bearing elevations; (iv) any Block C settlement reading after '
        '06/26/2026; (v) the CB-24-118 structural model Rev.A load output; (vi) the \u201cVantree CU-triaxial\u201d data cited for the clay modulus in CB-GEO-007 Sheet 3; '
        '(vii) any written notice to, or written disposition from, the Engineer of Record under Spec 31 20 00 Article 3.6.B.', '')], align='j')

# ---------------- 3. BASIS OF REVIEW ----------------
c = Cursor(heads['3.  BASIS OF REVIEW']._p)
c.sub('3.1 Governing requirements')
c.bullet([('Spec 31 20 00 Rev.3, Art. 3.6.A (D7): ', 'b'), ('total settlement 1.0 in maximum; differential settlement 0.5 in maximum over 30 ft. These are the acceptance limits '
          'applied. DBM CB-DBM-001 Rev.2 \u00a77.3 (D8) adopts the same Article as the tolerance source for Block C and states that the clay settlement \u201cis checked in CB-GEO-007\u201d.', '')])
c.bullet([('Spec 31 20 00 Art. 3.6.B: ', 'b'), ('where predicted or monitored settlements exceed the tolerances, the Structural Engineer of Record shall be notified in '
          'writing and no additional load shall be applied until a written disposition is issued.', '')])
c.bullet([('Spec 31 20 00 Art. 3.6.C: ', 'b'), ('monitoring readings to be transmitted to the Owner\u2019s Representative Engineer at the frequency indicated; cumulative settlement '
          'approaching either tolerance to be reported immediately.', '')])
c.bullet([('KGI-2024-0417 Rev.2 \u00a79.1 and Executive Summary Recommendation 1 (D2, pp.6, 15\u201316): ', 'b'), ('the Structural Engineer of Record must explicitly compute '
          'consolidation settlement of the clay under the stress increase at mid-depth of the clay for each governing footing, using Table 5-1 parameters, and reconcile '
          'it against the total and differential tolerances. If tolerance is exceeded, footing sizes may be adjusted, footings combined into a mat, or a deep foundation '
          'considered. \u00a78.1 (p.13\u201314) gives the method: for any stress increase above about 50 psf, virgin compression (Cc) governs.', '')])
c.bullet([('Owner\u2019s directive of 07/06/2026 (D18): ', 'b'), ('no permanent work proceeds without Thelbridge written verification; the Owner would rather delay the pour than release non-conforming work.', '')])
c.sub('3.2 Method')
c.para([('Primary consolidation, one-dimensional, normally consolidated clay (KGI \u00a78.1): ', ''),
        ('Sc = Cc \u00b7 H / (1 + e0) \u00b7 log10[(\u03c3\u20320 + \u0394\u03c3) / \u03c3\u20320]', 'b'),
        ('. A recompression-then-virgin split (Cr from \u03c3\u20320 to \u03c3\u2032p, Cc beyond) was run as a check. Total settlement = immediate (CB-GEO-007 Sheet 3) + primary consolidation. '
         'Time rate: t = Tv \u00b7 Hdr\u00b2 / cv with double drainage (Hdr = 9 ft), T50 = 0.197, T90 = 0.848. Secondary compression is not included because no C\u03b1 is recorded in D2\u2013D4; '
         'leaving it out can only make the predicted settlement smaller.', '')], align='j')
c.sub('3.3 Bases not applied')
c.bullet('The \u201cOwner\u2019s Basis of Design memo (Rev.1, 06/12/2025)\u201d and AISC Design Guide 3 / Bjerrum limits cited in CB-GEO-007 Sheet 1 B26 were not used. The memo is not in the record, and the contract tolerance is set by Spec 31 20 00 Art. 3.6.A through DBM \u00a77.3. The numbers are the same (1.0 in / 0.5 in), but the Specification adds \u201cover 30 ft\u201d.')
c.bullet('The 1/500 angular-distortion criterion in CB-GEO-007 is not in the contract documents reviewed and was not applied as an acceptance limit.')
c.bullet('The REFERENCE VALUES tab of the register (D1) records descriptive facts only and, by its own note, states no acceptance criteria. It was used only to trace inputs.')
c.bullet('Elastic (immediate) settlement alone was not accepted as the serviceability check. KGI \u00a79.1 requires the consolidation settlement of the clay to be computed and reconciled.')

# ---------------- 4. FINDINGS ----------------
c = Cursor(heads['4.  FINDINGS']._p)

c.sub('Finding 1 \u2014 The consolidation settlement of the clay was not computed; the analysis is incomplete (D6 Sheets 3\u20135; D2 \u00a79.1)')
c.para('CB-GEO-007 Rev.0 Sheet 4 \u201cConsolidation\u201d lists \u03c3\u20320, \u0394\u03c3, \u03c3\u2032p, H, Cc, e0 and Result all as \u201c\u2014\u201d, with the note \u201cNot computed. Serviceability taken from the '
       'immediate settlement result on Sheet 3.\u201d Sheet 5 A21 says the clay parameters are listed only \u201cfor the record\u201d. The Sheet 3 conclusion (A70) rates serviceability '
       '\u201cSATISFACTORY\u201d using Schmertmann immediate settlement only: maximum 0.90 in at F-C6 and 0.20 in differential. This does not meet KGI \u00a79.1 or Executive Summary Recommendation 1, '
       'which require the consolidation of the clay to be computed explicitly and reconciled against the tolerances. It also does not deliver what DBM \u00a77.3 says CB-GEO-007 checks. '
       'The settlement analysis is therefore incomplete and has not been reconciled against the project tolerances. Even on its own terms, the 0.90 in immediate settlement uses 90% of the 1.0 in total tolerance, '
       'which leaves 0.10 in for consolidation. With the recorded parameters, 0.10 in corresponds to a stress increase at mid-clay of only about 14 psf, against the 900 psf recorded.', align='j')

c.sub('Finding 2 \u2014 Predicted long-term settlement exceeds the 1.0 in total tolerance by a wide margin (reviewer\u2019s computation)')
c.para('Inputs, as recorded and traced:', keep=True)
inp = [
 ('Compression index Cc', '0.28', 'D3 Summary (B-06 U3 0.280; B-08 U2 0.281); D2 Table 5-1 p.11'),
 ('Recompression index Cr', '0.045', 'D3 Summary; D2 Table 5-1'),
 ('Initial void ratio e0', '0.92', 'D3 Summary; D2 Table 5-1'),
 ('Clay thickness H', '18 ft = 216 in (El. 738.0 to 720.0)', 'D2 \u00a76.3 p.11; D5 B-09 log p.11'),
 ("In-situ effective stress \u03c3\u20320 at mid-clay El. 729", '1,850 psf', 'D2 Table 5-1; D6 Sheet 2 F11'),
 ("Preconsolidation pressure \u03c3\u2032p", '1,900 psf (OCR 1.03)', 'D3 Summary; D2 Table 5-1'),
 ('Stress increase at mid-clay \u0394\u03c3', '900 psf (see Finding 3 on its basis)', 'D6 Sheet 2 F12/F40; D1 register row 051'),
 ('Immediate settlement Si, F-C6', '0.90 in', 'D6 Sheet 3 G43/G50 (arithmetic re-run: 0.86 \u00d7 1.0 \u00d7 1.865 tsf \u00d7 0.0468 ft/tsf \u00d7 12 = 0.90 in)'),
 ('cv (virgin range)', '0.042 ft\u00b2/day (4.5\u00d710\u207b\u2074 cm\u00b2/s); B-08 U2 0.040 ft\u00b2/day', 'D3 B-06 U3 / Summary'),
]
c.table(['Parameter', 'Value', 'Source'], inp, [2.0, 2.0, 2.7])
c.para('Calculation (KGI \u00a78.1):', keep=True)
c.bullet('Cc \u00b7 H / (1 + e0) = 0.28 \u00d7 216 in / 1.92 = 31.50 in')
c.bullet('log10[(1,850 + 900) / 1,850] = log10(1.4865) = 0.1722')
c.bullet([('Sc = 31.50 \u00d7 0.1722 = ', ''), ('5.42 in', 'b'), (' primary consolidation', '')])
c.bullet('Check 1, Cr to \u03c3\u2032p and then Cc: 0.045 \u00d7 216/1.92 \u00d7 log10(1,900/1,850) + 31.50 \u00d7 log10(2,750/1,900) = 0.06 + 5.06 = 5.12 in.')
c.bullet('Check 2, Kelbrook Table 8-1 (D2 p.14, same parameters): 600 psf \u2192 3.8 in, 1,000 psf \u2192 5.9 in. The reviewer\u2019s formula reproduces every Table 8-1 row (0.72, 2.06, 3.84, 5.91, 6.84 in), so 900 psf \u2192 5.4 in is consistent with it.')
c.bullet([('Predicted total, governing footing F-C6 = Si + Sc = 0.90 + 5.42 = ', ''), ('6.3 in', 'b'),
          (', against 1.0 in allowed (Spec 31 20 00 Art. 3.6.A). That is 5.3 in over the limit, or 6.3 times the tolerance. Consolidation alone (5.4 in) is 5.4 times the total tolerance.', '')])
c.para('Sensitivity. The input questions raised in Findings 3 to 6 were each tested. None of them brings the prediction anywhere near the tolerance:', keep=True)
sens = [
 ('Base case as recorded (\u03c3\u20320 1,850; \u0394\u03c3 900)', '5.42', '6.32'),
 ('Cr to \u03c3\u2032p then Cc', '5.12', '6.02'),
 ('\u03c3\u20320 from the B-09 profile (grade El. 749.9, sand 118 pcf, clay 120 pcf, water El. 742) = 1,673 psf; Cr/Cc split', '4.43', '5.33'),
 ('\u0394\u03c3 scaled for the q_net discrepancy of Finding 5 (\u00d73,918/3,730 = 946 psf)', '5.65', '6.55'),
 ('e0 = 0.75 if w = 27% from D4 applies (Finding 6)', '5.96', '6.86'),
 ('\u0394\u03c3 under F-C6 centre by Boussinesq, all 12 footings, CB-GEO-007 geometry (1,247 psf)', '7.05', '7.95'),
 ('\u0394\u03c3 = 571 psf (F-C6 load on 10.5 ft footing at S-201 underside El. 746.0, 2:1, single footing)', '3.68', '4.58'),
]
c.table(['Case', 'Sc (in)', 'Si + Sc (in)'], sens, [4.7, 0.9, 1.1])
c.para('Conclusion of Finding 2: on every reasonable reading of the record, the predicted long-term settlement of the Block C spread footings is roughly 4.5 to 8 in, against 1.0 in allowed. '
       'Predicted settlement exceeds the Art. 3.6.A tolerance, which is a non-conformance, and Art. 3.6.B is triggered. This result does not depend on settling the open input questions below. '
       'Those questions matter for the EOR\u2019s redesign, not for this disposition. Time rate (cv 0.040\u20130.042 ft\u00b2/day, Hdr 9 ft): t50 \u2248 380\u2013400 days (about 1.0\u20131.1 yr) and '
       't90 \u2248 1,635\u20131,717 days (about 4.5\u20134.7 yr). Consistent with KGI \u00a78.1, most of this settlement will happen after Package A is complete.', align='j')

c.sub('Finding 3 \u2014 Differential settlement under consolidation has not been evaluated and cannot be evaluated from the files; the 900 psf stress basis is not demonstrated (D6 Sheet 2 rows 39\u201341, Sheet 3 rows 55\u201367)')
c.para('The 0.20 in differential in CB-GEO-007 is for immediate settlement only. Under Spec Art. 3.6.A the differential limit is 0.5 in over 30 ft. CB-GEO-007 records a single \u0394\u03c3 \u2248 900 psf at an '
       '\u201cinterior mid-block point\u201d (\u201cBoussinesq superposition, four adjacent footings at grid centre, 2:1 method verification\u201d), and the working is not shown. No stress increase is recorded for each footing. '
       'Footing sizes (8.5 to 10.5 ft) and service loads (264 to 432 kips) differ, so the mid-clay stress, and therefore the consolidation, differs from footing to footing. Corner and interior footings 24 to 26 ft apart '
       'will not settle equally. The reviewer re-ran Boussinesq (rectangular loaded areas, CB-GEO-007 loads, sizes, grid 26 ft \u00d7 24 ft and underside El. 740.5) at El. 729.0. It gives about 300 psf at the centre of the four interior '
       'footings and 820 to 1,250 psf beneath the footing centres, so the 900 psf value cannot be reproduced and is not shown to govern. The same screening gives adjacent-footing differences in consolidation of '
       'about 1.5 in over 24 ft (for example F-C1/F-C5 and F-C7/F-C11). This is a screening result only, run on a geometry that Finding 4 shows is unconfirmed, and it is not adopted as a design value. '
       'What it shows is that conformance with the 0.5 in differential limit cannot be demonstrated. Differential settlement under long-term consolidation is not recorded in any file and cannot be evaluated from the record.', align='j')

c.sub('Finding 4 \u2014 The Block C footing geometry used in the analysis conflicts with the issued drawings, and no as-built record exists in the files (D6, D9, D10, D8, D13, D17)')
geo = [
 ('Footing size (interior)', '10.5 ft \u00d7 10.5 ft (F-C5 to F-C8); 8.5\u20139.5 ft elsewhere', '7\u20326\u2033 \u00d7 7\u20326\u2033 \u00d7 2\u20320\u2033 (Detail 3/S-201)', '10.5 \u00d7 10.5 ft \u00d7 36 in (MP-5 to MP-8); 8.5\u20139.5 ft \u00d7 30 in'),
 ('Underside of footing', 'El. 740.5 (Sheet 2 F6)', 'El. 746.0 (Detail 3/S-201); DBM \u00a79: \u201cEl. 748 \u00b1 2 ft\u201d', 'Not recorded'),
 ('Column grid', 'From S-101 Rev.2 (09/12/2025), grid 24 \u00d7 26 ft', 'S-101 Rev.4: Block C grid B\u2013L / 6\u20138', 'Grid A\u2013D / 1\u20133 (MP-1 to MP-12)'),
]
c.table(['Item', 'CB-GEO-007 Rev.0 (09/30/2025)', 'S-201 / S-101 Rev.4 (05/29/2026)', 'Monitoring record D13'], geo, [1.3, 1.85, 1.85, 1.7])
c.para('Detail 3/S-201 (7\u20326\u2033 square) cannot be the footing that carries the F-C6 load in CB-GEO-007. 432 kips / (7.5 ft)\u00b2 = 7,680 psf, which is above the 4,000 psf allowable net bearing pressure '
       'shown on S-201 and in DBM \u00a79. The bearing elevations differ by 5.5 ft (El. 740.5 against El. 746.0). That changes the depth from footing to mid-clay from 11.5 ft to 17.0 ft and changes \u0394\u03c3 (see the sensitivity in Finding 2). '
       'CB-GEO-007 Rev.0 is older than S-101 and S-201 Rev.4 and has not been revised. The pre-pour inspection retro-entry (D17 Item 6) records the footings as cast 12/2025 to Detail 3/S-201 but records no dimensions. '
       'The as-built footing dimensions, bearing elevations and grid identification are not recorded in any file. The geometry on which the settlement analysis must rest is therefore not established.', align='j')

c.sub('Finding 5 \u2014 Further errors and untraceable inputs in CB-GEO-007 (D6)')
c.bullet('Sheet 2 column G (q_net) is about 4.7% to 5.2% below P/B\u00b2 for all twelve footings, and no deduction is stated. For F-C6: (322 + 110) kips / 10.5\u00b2 ft\u00b2 = 3,918 psf against 3,730 psf tabulated. With 3,918 psf the Schmertmann result for F-C6 becomes 0.96 in, not 0.90 in.')
c.bullet('Sources cited do not support the values. The bearing pressure is cited to \u201cKelbrook GIR \u00a75.4\u201d, but D2 has no \u00a75.4 (4,000 psf appears in DBM \u00a79 and on S-201). The sand modulus is cited to \u201cGIR \u00a75.2\u201d, which is the consolidation-testing section. The clay modulus is cited to a \u201cVantree CU-triaxial\u201d that is not in the record (D2 \u00a76.3 reports field vane and UU tests only). Drainage is cited to \u201cGIR \u00a74.3\u201d, which covers groundwater instrumentation. The Schmertmann moduli (130/150/300 tsf) therefore cannot be traced.')
c.bullet('Transcription errors on Sheet 5: B-06 U3 is shown at El. 727.5 and B-08 U2 at El. 731.0, but D3 records El. 729.5 and El. 728.7. Cover B12 says \u201cStratum 2 clay bearing\u201d, while Sheet 2 F16 says footings bear on the Stratum 1 sand.')
c.bullet('The criteria source (Cover B26) is a document not in the record, and the 1/500 angular-distortion check has no contract basis (see Section 3.3).')

c.sub('Finding 6 \u2014 Laboratory water-content inconsistency for the tested samples (D3, D4)')
c.para('D3 reports natural water content of 33.4% (B-06 U3) and 32.9% (B-08 U2). D4 INDEX TESTS reports 27% for the same two samples, and note 3 of D4 confirms they are the same physical samples. The D3 values agree with e0 = 0.92 '
       '(e = w\u00b7Gs/S = 0.334 \u00d7 2.72 / 0.984 = 0.92). The D4 value would give e0 of about 0.75, which raises Sc to about 6.0 in. The disposition does not turn on this point, but Vantree must reconcile it in writing before the EOR\u2019s revised analysis relies on e0.', align='j')

c.sub('Finding 7 \u2014 The monitoring record is consistent with ongoing consolidation and contradicts the premise of CB-GEO-007 (D13)')
c.bullet('Latest reading, 06/26/2026 (Round 15): the largest cumulative settlement is 0.61 in at MP-7 (FTG-C7, interior, heaviest tributary load), with a range of 0.31 in (MP-12) to 0.61 in. That is 61% of the 1.0 in total tolerance, reached 196 days after the 12/12/2025 baseline.')
c.bullet('Rate: MP-7 increments per 14-day round rose from 0.03 in (Rounds 1\u20133) to 0.06, 0.06 and 0.07 in (last three rounds). The record itself notes \u201crate not decreasing\u201d and \u201chas not entered a decelerating phase\u201d. Part of the increase follows the superstructure loading logged in the D13 Notes, so the record cannot separate immediate from time-dependent settlement. Still, a settlement rate that keeps rising with no sign of leveling off, at 0.61 in against a 0.82 in immediate prediction for F-C7 (D6 Sheet 3 G44), is consistent with the primary consolidation that CB-GEO-007 omitted. It gives no support to CB-GEO-007’s premise that total settlement equals immediate settlement.')
c.bullet('Arithmetic only, not a prediction: if the latest rate of 0.07 in / 14 days = 0.005 in/day held unchanged, the remaining 0.39 in would be used up in about 78 days, around 09/12/2026. The time-rate result in Finding 2 (t90 about 4.5 yr) indicates that settlement will continue well beyond that.')
c.bullet('Measured differential: the largest adjacent difference is 0.23 in over 24 ft (MP-3/MP-7 and MP-8/MP-12), 46% of the 0.5 in over 30 ft limit. The measured differential conforms at 06/26/2026 but is growing.')
c.bullet('Gaps: no reading after 06/26/2026 is in the record. At the nominal 14-day interval a round was due about 07/10/2026. The monitoring plan cited on S-101 Rev.4 (reading frequency, alert and action levels) is not in the record. The load history in the D13 Notes (\u201cLevel-3 framing, roof steel over Block C\u201d in 03\u201305/2026) has not been reconciled with the Level-3 concrete placement scheduled for 07/22/2026, so the load stage behind each reading is not established.')

c.sub('Finding 8 \u2014 Contractual notices and obligations: not met (D7, D13, D15, D16, D19)')
c.bullet('Art. 3.6.B (predicted settlement exceeds tolerance \u2192 written notice to the EOR, and no additional load until a written disposition): NOT MET. The record holds no notice and no disposition. Minutes 26.7.1 record \u201cno change to monitoring cadence\u201d. MPR No. 14 \u00a75.5 reports the 0.61 in reading as \u201cbeing tracked\u201d and does not mention the exceedance.')
c.bullet('Art. 3.6.C (readings to the Owner\u2019s Representative at the frequency indicated; immediate report when approaching tolerance): the frequency is not recorded in any file. D13 shows readings transmitted within Rowan Bay with a \u201ccopy to Owner\u2019s Rep file\u201d. No immediate report is on record, although the rate is accelerating at 61% of the total tolerance and the predicted settlement exceeds it.')
c.bullet('The Contractor\u2019s pour-readiness notification of 07/14/2026 (D19) does not address Block C settlement.')

c.sub('Finding 9 \u2014 Effect on the 07/22/2026 Level-3 placement (D9, D11, D12, D1 SCHEDULE)')
c.para('S-310 Rev.4 Note 1 places the podium over Blocks A, B and C. The Level-3 slab cage in Submittal 03-SD-L3 Rev.1 runs continuously across Grids B\u2013L and lines 1\u20138, and S-101 Rev.4 places the Block C column grid at B\u2013L / 6\u20138. '
       'The Level-3 placement will therefore add load to the Block C footings. Art. 3.6.B prohibits that additional load until the EOR issues a written disposition. The register SCHEDULE tab lists the hold-point as conditioned on Items 052, 053 and 057 \u201cat minimum\u201d. '
       'That list does not override Art. 3.6.B, and the Owner\u2019s directive (D18) says no permanent work proceeds without written verification.', align='j')

# ---------------- 5. CONCLUSION ----------------
c = Cursor(heads['5.  CONCLUSION AND RECOMMENDATION']._p)
c.sub('5.1 Determination')
c.para([('Item 051 is NOT VERIFIED.', 'b'), (' The Block C settlement analysis (CB-GEO-007 Rev.0) is incomplete, because the consolidation of the clay was not computed, and it is not reconciled with the project tolerances. '
        'Computed from the recorded parameters, the predicted long-term settlement of the governing footing is about 6.3 in total (5.4 in consolidation + 0.9 in immediate), against 1.0 in allowed by Spec 31 20 00 Art. 3.6.A. '
        'This is a non-conformance. Differential settlement under consolidation cannot be evaluated from the files. The monitoring record (0.61 in at 06/26/2026, rate not decreasing) supports the prediction and contradicts CB-GEO-007\u2019s premise. '
        'The record settles this outcome. No further ruling is needed to find the item non-conforming.', '')], align='j')
c.sub('5.2 Disposition')
c.bullet([('Register Item 051: ', 'b'), ('status to read \u201cOpen \u2014 NOT VERIFIED \u2014 Non-conformance (Spec 31 20 00 Art. 3.6.A/B); Block C load hold\u201d. The item is not closed and not accepted on conditions.', '')])
c.bullet([('Hold: ', 'b'), ('no additional load may be applied to the Block C spread footings until the EOR has issued the Art. 3.6.B written disposition and Thelbridge has verified it. The hold covers the Level-3 concrete placement wherever it bears on Block C '
          '(the cage is continuous over Grids B\u2013L / 1\u20138) and any further superimposed load on Block C.', '')])
c.bullet([('Level-3 hold-point (07/22/2026): ', 'b'), ('Item 051 gives no basis for release. The release list from this item is empty. Unless the EOR\u2019s written disposition and Thelbridge verification are both issued before the placement, '
          'the Level-3 placement over Block C may not proceed.', '')])
c.bullet([('Monitoring: ', 'b'), ('continues without interruption. It is not a substitute for the analysis and does not justify adding load.', '')])
c.sub('5.3 Notices required')
c.bullet('Art. 3.6.B written notice to the EOR (Gregory Nash, PE, Calloway Braddock) is required and has not been given by anyone. Adrian Vance should issue it on the basis of this memorandum, copied to Kelbrook (Alden Roscombe, PE) and to Rowan Bay (Steven Kendrow, Marcus Whitfield) so that the load restriction is acted on.')
c.bullet('Owner: Rachel Marlbeck is informed by copy of this memorandum, as her 07/06/2026 directive requires for the 07/20/2026 status.')
c.sub('5.4 What must be produced before Item 051 can be closed')
req = [
 ('R1', 'CB-GEO-007 Rev.1, sealed. It must contain: the stress increase at mid-clay (or by sublayer) for each footing, on confirmed geometry; primary consolidation using KGI Table 5-1 parameters; total = immediate + consolidation; differential settlement between adjacent footings over 30 ft; time rate; '
        'reconciliation against Spec 31 20 00 Art. 3.6.A; and correction of the Finding 5 errors (q_net, source citations, sample elevations, criteria source).', 'Gregory Nash, PE \u2014 EOR, Calloway Braddock'),
 ('R2', 'Written disposition under Art. 3.6.B for the predicted exceedance. It must state the remedial foundation measure for Block C (KGI \u00a79.1 options: resize footings, combine into a mat, or a deep foundation), the effect of the settlement already measured and still to come on the superstructure and podium, and '
        'whether and when load (including the Level-3 placement over Block C) may be applied.', 'Gregory Nash, PE \u2014 EOR; geotechnical concurrence by Kelbrook (Alden Roscombe, PE)'),
 ('R3', 'As-built record of the Block C footings: plan dimensions, thickness, bearing elevation and grid identification for C-1 to C-12, reconciled with S-101/S-201 Rev.4 (Detail 3/S-201 revised or confirmed).', 'Rowan Bay Constructors (Marcus Whitfield, Superintendent) to supply the survey; EOR to reconcile the drawings'),
 ('R4', 'Block C settlement monitoring plan (reading frequency, alert and action levels, reporting to the Owner\u2019s Representative per Art. 3.6.C). All readings after 06/26/2026 with a load-stage log, reconciled with the D13 Notes.', 'EOR to issue the plan; Rowan Bay (Dennis Halloran, PLS, survey; Marcus Whitfield) to take and transmit readings'),
 ('R5', 'Geotechnical review letter on R1 and R2: parameter use, \u03c3\u20320 profile under Block C, time rate and secondary compression.', 'Kelbrook Geotechnical (Alden Roscombe, PE)'),
 ('R6', 'Written reconciliation of the natural water content of B-06 U3 / B-08 U2 (33.4/32.9% in VMT-2025-0109-CON against 27% in the index data) and confirmation of e0.', 'Vantree Materials Testing (Talia Brennard, PE)'),
 ('R7', 'Art. 3.6.B notice to the EOR; register update; re-verification of R1 to R6 by Thelbridge before any closure.', 'Adrian Vance (notice, register); Rahul Nimkar (re-verification)'),
]
c.table(['No.', 'Required item', 'Required from'], req, [0.45, 4.35, 1.9])

# ---------------- signature ----------------
for p in d.paragraphs:
    if p.text == 'Name':
        p.runs[0].text = 'Rahul Nimkar'
    elif p.text == 'Title':
        p.runs[0].text = 'Geotechnical Reviewer'
    elif p.text == 'Date':
        p.runs[0].text = MEMO_DATE

cp = d.core_properties
cp.title = 'Verification Memorandum \u2014 Item 051 \u2014 Block C Spread Footing Settlement'
cp.author = 'Rahul Nimkar'
cp.last_modified_by = 'Rahul Nimkar'
cp.subject = 'Package A Verification Register Item 051'
cp.modified = datetime.datetime(2026, 7, 20, 12, 0, 0)

# footer page label
sec = d.sections[0]
fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
fp.text = ''
r = fp.add_run('Thelbridge Verification Memorandum \u2014 Item 051 \u2014 Block C Settlement \u2014 ' + MEMO_DATE)
fmt_run(r, size=8, color='7F7F7F')
d.save(OUT)
print('saved', OUT)
