import copy, docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TPL = '/filesystem/Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx'
OUT = '/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx'

# ---------------- numbers (from calc.py) ----------------
L_MDD, L_OMC = 128.4, 9.2      # VMT-25-0918-P04 Larchwood Pit (D1557 C)
S_MDD, S_OMC = 118.6, 12.1     # VMT-2024-0403-P1B Wexford Ridge (D698 A)
tests = [('FD-14', 'B-3', 124.8, 6.1, 105.2), ('FD-15', 'D-5', 123.5, 9.8, 104.1),
         ('FD-16', 'F-4', 122.9, 10.4, 103.6), ('FD-17', 'G-2', 126.1, 5.8, 106.3)]

d = docx.Document(TPL)
body = d.element.body
paras = d.paragraphs

def fmt_run(r, size=10, bold=False, italic=False, color=None):
    r.font.name = 'Calibri'
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), 'Calibri')
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    if color: r.font.color.rgb = RGBColor.from_string(color)

def find(text):
    for p in d.paragraphs:
        if p.text.strip() == text:
            return p
    raise KeyError(text)

class Cursor:
    def __init__(self, anchor):
        self.el = anchor._element
    def _place(self, new_el):
        self.el.addnext(new_el); self.el = new_el
    def para(self, segments, size=10, after=4, indent=None, align=None, keep=False):
        """segments: str or list of (text, style) where style in '', 'b', 'i', 'bi'"""
        p = OxmlElement('w:p'); self._place(p)
        para = docx.text.paragraph.Paragraph(p, d._body)
        para.paragraph_format.space_after = Pt(after)
        if indent is not None:
            para.paragraph_format.left_indent = Inches(indent)
        if align: para.alignment = align
        if keep: para.paragraph_format.keep_with_next = True
        if isinstance(segments, str): segments = [(segments, '')]
        for t, s in segments:
            r = para.add_run(t); fmt_run(r, size, 'b' in s, 'i' in s)
        return para
    def sub(self, text):
        return self.para([(text, 'b')], size=10, after=3, keep=True)
    def bullet(self, segments, indent=0.25):
        if isinstance(segments, str): segments = [(segments, '')]
        return self.para([('\u2022  ', '')] + segments, indent=indent, after=2)
    def table(self, header, rows, widths, size=8.5, shade_rows=None):
        t = d.add_table(rows=1 + len(rows), cols=len(header))
        t.style = None
        tblPr = t._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            e = OxmlElement('w:' + b); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), '7F7F7F'); borders.append(e)
        tblPr.append(borders)
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(widths)*1440))); tw.set(qn('w:type'), 'dxa')
        old = tblPr.find(qn('w:tblW'))
        if old is not None: tblPr.remove(old)
        tblPr.append(tw)
        grid = t._tbl.tblGrid
        for gc, wd in zip(grid.findall(qn('w:gridCol')), widths):
            gc.set(qn('w:w'), str(int(wd*1440)))
        for i, row in enumerate([header] + rows):
            for j, val in enumerate(row):
                c = t.rows[i].cells[j]
                c.width = Inches(widths[j])
                c.paragraphs[0].paragraph_format.space_after = Pt(0)
                r = c.paragraphs[0].add_run(str(val)); fmt_run(r, size, bold=(i == 0) or (shade_rows and i in shade_rows))
                if i == 0:
                    tcPr = c._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
                    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), 'D9D9D9'); tcPr.append(sh)
        tbl = t._tbl
        tbl.getparent().remove(tbl)
        self._place(tbl)
        # spacer
        self.para('', after=2)
        return t

def set_field(label, value):
    p = find(label)
    r = p.add_run(('' if label == 'To:' else '\t') + value) if label != 'To:' else p.add_run(value)
    fmt_run(r, 10)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.83))

def replace_guidance(text):
    p = find(text)
    nxt = p._element.getnext()  # the empty body paragraph following the guidance
    cur = Cursor(p)
    p._element.getparent().remove(p._element)
    # remove the empty placeholder paragraph too; cursor anchored before it
    prev = nxt.getprevious()
    cur.el = prev
    nxt.getparent().remove(nxt)
    return cur

# ---------------- header fields ----------------
set_field('To:', 'Adrian Vance, Project Engineer (Structural/Geotechnical), Owner\u2019s Representative \u2014 register owner and Thelbridge signatory')
set_field('From:', 'Karen Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services')
set_field('Date:', '07/16/2026')
set_field('Subject:', 'Verification Register Item 054 \u2014 Birchwood Village Expansion, Package A \u2014 Block A slab-on-grade structural fill, Lift 6 compaction (Vantree Field Density Report SF-26-0708, Tests FD-14 to FD-17, tested 07/08/2026, issued 07/09/2026) \u2014 Determination: REJECTED')
# cc line after Subject
subj = find('Subject:' if False else d.paragraphs[6].text) if False else None
for p in d.paragraphs:
    if p.text.startswith('Subject:'):
        subj = p; break
c0 = Cursor(subj)
# move the bottom border from Subject to the cc paragraph
cc = c0.para([('cc:\t', 'b'), ('Rachel Marlbeck (Owner); Gregory Nash, PE (EOR); Talia Brennard, PE (Vantree); Rahul Nimkar (Thelbridge Geotechnical); Thomas Kilbray (Kelbrook Geotechnical); Steven Kendrow and Marcus Whitfield (Rowan Bay); Project Record File. Lists 5.3 Test Reports and 5.4 Hold-Point Release, Project Directory Rev.4 (06/30/2026).', '')], after=3)
cc.paragraph_format.tab_stops.add_tab_stop(Inches(0.83))
pPr_s = subj._element.pPr
bdr = pPr_s.find(qn('w:pBdr'))
pPr_s.remove(bdr)
cc._element.get_or_add_pPr().append(bdr)
cc.paragraph_format.space_after = Pt(3)
cc._element.pPr.remove(bdr); cc._element.pPr.insert(0, bdr)

# ---------------- 1. PURPOSE ----------------
c = replace_guidance('State the verification register item this record closes and what is being determined.')
c.para('This record closes Thelbridge Verification Register Item 054 (Birchwood Village Expansion Program, Package A; raised 07/09/2026 by K. Tarbray; due 07/20/2026). Item 054 requires Thelbridge to accept or reject slab-on-grade fill compaction Tests FD-14 to FD-17. These tests were run by Vantree Materials Testing on 07/08/2026 on Lift 6 (top lift, El. 748.6) of the Block A slab-on-grade structural fill and reported in Field Density Report SF-26-0708, issued 07/09/2026. The item also requires Thelbridge to confirm that the results are evaluated against the correct laboratory reference compaction standard for this fill.')
c.para('Item 054 is checked against Specification Section 31 20 00, Earth Moving, Rev.3 (03/06/2026), Article 3.4.B. This record covers three questions: (a) the acceptance basis and limits that apply to this fill, and what in the record establishes them; (b) whether the testing that was done and recorded is enough to support a determination under Section 31 20 00; and (c) the ACCEPTED / REJECTED determination, together with what must be in hand before anything is built on this fill (capillary break, vapor retarder, slab-on-grade). Lifts 1 to 5 are reviewed only as far as they bear on whether the pad can be released. Thelbridge register terms are used: ACCEPTED / REJECTED.')

# ---------------- 2. DOCUMENTS REVIEWED ----------------
c = replace_guidance('List each document relied on by title and date.')
docs = [
 ('D1', 'Specification Section 31 20 00 Earth Moving, Rev.3 (Calloway Braddock, G. Nash PE)', '03/06/2026', 'Governing criteria: Arts. 1.2, 1.3.E, 1.4, 1.5, 1.6, 2.1, 3.3, 3.4, 3.7, 3.8 (pp. 1\u20136)'),
 ('D2', 'Vantree Field Density Report SF-26-0708, Block A slab-on-grade fill (2 pp.)', 'Tested 07/08/2026; issued 07/09/2026', 'Results under review: FD-14 to FD-17'),
 ('D3', 'Vantree Report VMT-25-0918-P04, Modified Proctor ASTM D1557 Method C, Larchwood Pit, sample LWP-PA-SF-2025-01 (4 pp.)', '09/18/2025', 'Only D1557 Method C test on file; source identity'),
 ('D4', 'Vantree Report VMT-2024-0403-P1B, Standard Proctor ASTM D698 Method A, Wexford Ridge Phase 1 borrow (3 pp.)', '04/03/2024', 'The reference SF-26-0708 actually used'),
 ('D5', 'Rowan Bay Fill Placement and Grading Records, Block A Slab-on-Grade, RB-FPR-BA-2026 (Fill_Placement_Records_BlockA_SlabOnGrade.xlsx: Cover, Daily Placement Log, Notes, Signature)', 'Period 06/22\u201307/08/2026; signed 07/09/2026', 'Source, lifts, area, equipment, timing, cross-references'),
 ('D6', 'Rowan Bay Fill Placement Records, Block B, RB-FPR-BB-2025 (Fill_Placement_Records_BlockB.xlsx, Cover and Notes)', 'Signed 11/02/2025', 'Shows that VMT-25-0918-P04 was used for Larchwood Pit material'),
 ('D7', 'Thelbridge Verification Register, Package A (REGISTER items 012, 027, 054; COVER; REVIEWER ASSIGNMENTS; SCHEDULE)', 'Last updated 07/15/2026', 'Item scope, due dates, prior rulings'),
 ('D8', 'RFI Log, Package A (RFI 014, 065, 079, 118, 125)', 'Last updated 07/13/2026', 'Source approval, test frequency, open RFI 125'),
 ('D9', 'Submittal Register, Package A (31-BR-A, 31-PR-A, 31-EX-A)', '\u2014', 'Source qualification submittals'),
 ('D10', 'Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2, Section 9.5 (p. 19)', '\u2014', 'Geotechnical basis for the D1557 criterion'),
 ('D11', 'Progress Meeting Minutes No. 26 (meeting 07/09/2026, issued 07/10/2026), items 26.3.2, 26.4.3, AI-26-04', '07/10/2026', 'Action due date and letter routing'),
 ('D12', 'E-mail, R. Marlbeck (Owner) to A. Vance, Written Verification Required Before Permanent Work', '07/06/2026', 'Owner hold-point directive'),
 ('D13', 'E-mail, S. Kendrow (Rowan Bay), Level-3 Pour Readiness Notification, item (b)', '07/14/2026', 'Contractor compliance claim for SF-26-0708'),
 ('D14', 'Project Directory and Distribution List Rev.4 (lists 5.3, 5.4)', '06/30/2026', 'Distribution'),
 ('D15', 'Monthly Progress Report No. 14 (June 2026), Section 5.3, p. 4; Rowan Bay Daily Field Reports No. 143 (p. 3), No. 144 (p. 4) and No. 145', '07/06/2026; 06/30\u201307/02/2026', 'Timing of placement and testing; rainfall on exposed Lift 5 (cited in F8, F9)'),
]
c.table(['Ref', 'Document', 'Date', 'Relied on for'], [list(x) for x in docs], [0.4, 3.4, 1.2, 1.7])
c.para([('Cited in the record but not in the files available for this review. ', 'b'), ('Each one is requested in Section 5: Vantree field density reports FDR-BA-01 to FDR-BA-05 (Lifts 1\u20135); Thelbridge subgrade acceptance memo TPM-26-063 (06/18/2026) and the Vantree proof-roll witness record; the 06/19/2026 production test-strip record with its Vantree density and moisture data; Thelbridge letter TPM-25-079 and the gradation retest it required for RFI 079; any source-identification, gradation, Atterberg-limit, USCS or ASTM D1557 Method C report on the stockpile north of Block C; the operator qualification record for the gauge technician (J. Rennick); and the response to RFI 125.', '')])

# ---------------- 3. BASIS OF REVIEW ----------------
c = replace_guidance('Cite the governing specification articles by number and state the basis of acceptance applied.')
c.sub('3.1  Governing articles, Section 31 20 00 Rev.3 (D1)')
for s in [
 [('Art. 1.3.A: ', 'b'), ('fill beneath slabs-on-grade is Structural Fill. D5 Cover records this pad as "structural fill beneath slab-on-grade", so Art. 3.4.B applies.', '')],
 [('Art. 3.4.B (p. 4), Acceptance Criteria: ', 'b'), ('dry density not less than 95% of the maximum dry density by ASTM D1557 Method C ', ''), ('for the placed material', 'i'), (', AND moisture content within \u22121% to +2% of the optimum moisture content from the same test. Both criteria must be met at each test location. Field density by ASTM D6938, direct transmission, one test per 5,000 sf per lift.', '')],
 [('Arts. 1.3.E, 1.4.C, 2.1.D: ', 'b'), ('the denominators are the D1557 Method C maximum dry density and optimum moisture content of the material actually placed at that location, determined before placement. Each source and each material change needs its own determination.', '')],
 [('Art. 1.2.A.1: ', 'b'), ('ASTM D698 is "cited for historical borrow characterization only; not the acceptance basis for Package A structural fill." ', ''), ('Art. 1.2.A.2: ', 'b'), ('D1557 is the governing laboratory reference.', '')],
 [('Arts. 3.4.C and 3.4.D: ', 'b'), ('a failure of either criterion requires rework and retest. Failing tests may not be averaged with passing tests. No location is accepted on density alone.', '')],
 [('Art. 3.7.A.1: ', 'b'), ('frequency is one test per 5,000 sf per lift and not fewer than three per lift. ', ''), ('Art. 3.7.B: ', 'b'), ('each report must give the D1557 Method C denominators, dry density, moisture, percent compaction, moisture deviation from optimum, and an accept/reject disposition against 3.4.B. ', ''), ('Art. 3.7.C: ', 'b'), ('any lift whose reported D1557 Method C denominators do not correspond to the material actually placed is non-conforming and must be reworked before another lift is placed.', '')],
 [('Art. 3.3.A: ', 'b'), ('loose lifts not to exceed 12 in. Placement at 8 in loose (D5) complies. ', ''), ('Art. 3.3.C: ', 'b'), ('density and moisture requirements of 3.4.B must be achieved throughout the full thickness of the lift (assessed in F7). ', ''), ('Art. 1.2.A.4: ', 'b'), ('ASTM D2216 oven moisture is the referee method when the nuclear-gauge moisture reading is disputed. It applies to the retest program if gauge moisture is contested (RFI 125).', '')],
 [('Arts. 1.5.A.1\u20132, 1.6.A\u2013B, 3.2.B, 3.3.C, 3.4.A, 3.8.A: ', 'b'), ('source submittals before placement; proof roll and written subgrade acceptance; lift-by-lift acceptance before the next lift; compaction through the full lift thickness; test strip; protection until covered.', '')],
]:
    c.bullet(s)
c.sub('3.2  Acceptance basis applied')
c.para('The basis applied is Art. 3.4.B as written. Each location must meet both: (i) in-place dry density \u2265 0.95 \u00d7 \u03b3d,max, and (ii) w_opt \u2212 1.0 \u2264 field moisture \u2264 w_opt + 2.0 percentage points. \u03b3d,max and w_opt must come from ASTM D1557 Method C on the material placed in the Block A pad, which is the stockpile north of Block C (D5 Cover "Borrow source"; Note 4). Percent compaction = field dry density \u00f7 \u03b3d,max \u00d7 100. Moisture deviation = field moisture \u2212 w_opt.')
c.sub('3.3  Limits this basis produces for this fill')
c.para([('The numerical limits for the Block A fill cannot be set from the record. ', 'b'), ('No ASTM D1557 Method C test on the Block C stockpile material is in any file reviewed (D3, D5, D7, D8, D9). Both the 95% density limit and the \u22121/+2 moisture window depend on that test, so a percent compaction or moisture deviation that conforms to Art. 3.4.B cannot be computed for any test location in this fill. The limits stay undetermined until that test is performed and reported.', '')])
c.sub('3.4  What in the record establishes the basis, and what it does not')
for s in [
 [('Established: ', 'b'), ('the type of criterion, meaning D1557 Method C on the placed material with dual density and moisture limits. Sources: D1 Arts. 1.2.A, 1.3.E, 1.4.C, 2.1.D, 3.4.B; Register Item 027 (G. Nash, EOR, 03/13/2026: "dual density and moisture criteria bind independently"); RFI 014 (06/23/2025: "D1557 Method C per Spec 31 20 00 Article 3.4.B"); Kelbrook KGI-2024-0417 Rev.2 Sec. 9.5, p. 19 (95% of D1557, \u22121% to +2% of optimum, both required).', '')],
 [('Not established, ASTM D1557 Method C VMT-25-0918-P04 (Larchwood Pit, 128.4 pcf / 9.2%): ', 'b'), ('this is the reference the Contractor\u2019s log carries (D5 Cover; Note 5 "as used on the Block B mass fill record"). D3 p. 1 identifies the sample as Larchwood Pit, an off-site borrow. D3 p. 3 limits its values to "structural fill placed from the Larchwood Pit source". D6 Cover confirms Larchwood Pit was the Block B source. The Block A fill came from an on-site stockpile approved under RFI 079 "subject to gradation retest" (D8), and nothing on file shows the stockpile is Larchwood Pit material. Under Arts. 1.4.C and 3.7.C this test is not the acceptance basis for this fill, and it is not used for acceptance in this record. Section 4 shows results against it only to test the Contractor\u2019s claim.', '')],
 [('Excluded, ASTM D698 Method A VMT-2024-0403-P1B (Wexford Ridge Phase 1, 118.6 pcf / 12.1%): ', 'b'), ('this is the reference SF-26-0708 used. It is the wrong test method (Art. 1.2.A.1 excludes D698 as an acceptance basis) and the wrong source (Phase 1 off-site borrow, D4 pp. 1 and 3). The material is CL-ML, PI 11, 68% passing No. 200 (D4 p. 1), which would not qualify as structural fill under Art. 2.1.A\u2013B (SM/SW-SM, \u226412% passing No. 200, PI \u2264 6). D3 p. 3 also states it "supersedes any earlier Proctor result for structural fill on Package A."', '')],
]:
    c.bullet(s)

# ---------------- 4. FINDINGS ----------------
c = replace_guidance('Number each finding. Each finding cites the document and page it rests on.')
c.sub('4.1  Results as reported and as re-worked (calc script retained: work/calc.py)')
rows = []
for t, g, dd, w, rep in tests:
    pcL = dd / L_MDD * 100; dwL = w - L_OMC
    pcS = dd / S_MDD * 100; dwS = w - S_OMC
    rows.append([t, g, f'{dd:.1f}', f'{w:.1f}', f'{rep:.1f} / PASS',
                 f'{pcS:.1f}% / {dwS:+.1f}', 'Moisture FAIL',
                 f'{pcL:.1f}% / {dwL:+.1f}', 'Density OK; moisture ' + ('OK' if -1 <= dwL <= 2 else 'FAIL')])
c.table(['Test (Lift 6, El. 748.6)', 'Grid', '\u03b3d field (pcf)', 'w field (%)', 'SF-26-0708 as reported: %C / disposition',
         'vs D698 VMT-2024-0403-P1B (118.6 / 12.1): %C / \u0394w', 'Art. 3.4.B dual check on D698 numbers',
         'vs D1557 VMT-25-0918-P04 (128.4 / 9.2), Contractor\u2019s declared basis: %C / \u0394w', 'Art. 3.4.B dual check on Contractor\u2019s basis'],
        rows, [0.55, 0.55, 0.5, 0.45, 0.8, 0.9, 0.7, 1.05, 0.8], size=7.5)
c.para([('Limits for each column: ', 'b'), (f'D698 numbers give \u03b3d \u2265 {0.95*S_MDD:.1f} pcf and w {S_OMC-1:.1f}\u2013{S_OMC+2:.1f}%. The Contractor\u2019s D1557 numbers give \u03b3d \u2265 0.95 \u00d7 128.4 = {0.95*L_MDD:.1f} pcf and w {L_OMC-1:.1f}\u2013{L_OMC+2:.1f}%. Neither set is a valid acceptance basis for this fill (Section 3.4). They are worked only to test the reported PASS and the Contractor\u2019s claim. Inputs: D2 p. 1 \u00a75 (FD-14) and p. 2 (FD-15 to FD-17); D3 p. 3 \u00a77; D4 p. 2 \u00a76. Cross-check: recomputing 124.8/118.6 = 105.2% reproduces Vantree\u2019s figure, which confirms that SF-26-0708 used the D698 denominator.', '')], size=9)

F = []
F.append([('F1, Wrong reference Proctor (D2 p. 1 \u00a73; D4 pp. 1\u20133; D1 p. 1 Art. 1.2.A.1, p. 4 Art. 3.4.B; D3 p. 3). ', 'b'), ('SF-26-0708 states percent compaction against "ASTM D698 Method A (standard Proctor), 118.6 pcf, 12.1%, Curve of Record VMT-2024-0403-P1B (04/03/2024)". That is a standard-effort test on the Wexford Ridge Phase 1 CL-ML clay. The specification excludes it as an acceptance basis, it is the wrong source, and D3 superseded it. The reported 103.6\u2013106.3% compaction values and the PASS dispositions therefore have no standing under Art. 3.4.B. Thelbridge does not rely on Vantree\u2019s disposition.', '')])
F.append([('F2, Moisture criterion omitted (D2 p. 1 \u00a74, p. 2 \u00a76; D1 Arts. 3.4.B, 3.4.D, 3.7.B; D7 Item 027). ', 'b'), ('Report \u00a74 states the requirement as density only ("not less than 95 percent"). \u00a76 accepts the fill "for density". No moisture deviation from optimum is reported and no accept/reject against Art. 3.4.B is given. Art. 3.4.D prohibits acceptance on density alone. Even on Vantree\u2019s own D698 numbers, all four tests are 1.7 to 6.3 points dry of 12.1% and would fail the \u22121/+2 window. The report does not meet the content requirements of Arts. 1.5.B.1 and 3.7.B and must be reissued.', '')])
F.append([('F3, No valid denominator exists for the material placed (D5 Cover "Borrow source", Notes 4\u20135; D8 RFI 079; D9; D3 p. 1 \u00a72; D6 Cover; D1 Arts. 1.3.E, 1.4.C, 1.5.A.1\u20132, 2.1.D, 3.7.A.2, 3.7.C). ', 'b'), ('The Block A fill came from the stockpile north of Block C, approved under RFI 079 (closed 10/10/2025) "subject to gradation retest; see letter TPM-25-079". Neither TPM-25-079 nor any gradation retest, Atterberg, USCS or D1557 Method C result for the stockpile is in the files reviewed. The Submittal Register shows source qualification (31-BR-A) and a Modified Proctor (31-PR-A) only for the original Package A borrow, with nothing for the stockpile. The Contractor carried the Larchwood Pit Proctor across from the Block B record (D5 Note 5). Art. 1.5.A was not met before placement. Under Art. 3.7.C, a lift reported against denominators that do not correspond to the placed material is non-conforming work. This applies to Lift 6, and on the Contractor\u2019s own record (D5 Cover, Note 5) it applies equally to Lifts 1\u20135.', '')])
F.append([('F4, Lift 6 cannot conform on any single Proctor (D2 pp. 1\u20132 \u00a75; calc.py). ', 'b'), ('Art. 3.4.B needs w_opt \u2212 1 \u2264 w \u2264 w_opt + 2 at every location, which means w_opt must lie between (w \u2212 2) and (w + 1). For FD-17 (5.8%) that range is 3.8\u20136.8%. For FD-16 (10.4%) it is 8.4\u201311.4%. The two ranges do not overlap. So whatever single D1557 Method C optimum is eventually set for the stockpile, at least one Lift 6 location will fail the moisture criterion. If the stockpile turns out to be more than one material, each material needs its own determination (Art. 3.7.A.2), and that is a material-change finding of its own. Lift 6 therefore needs rework under Art. 3.4.C whatever the outcome of the stockpile Proctor. The 4.6-point spread in measured moisture (5.8% to 10.4%) on one lift also shows that moisture conditioning (Art. 3.3.B) was not uniform.', '')])
F.append([('F5, The Contractor\u2019s claim fails on its own declared basis (D13 item (b); D5 Cover; table 4.1). ', 'b'), ('Rowan Bay\u2019s 07/14/2026 notification says "all four tests exceed 95% requirement". Against the 128.4 pcf / 9.2% basis the Contractor itself declares, all four pass density (95.7\u201398.2%; FD-16 has 0.9 pcf margin above 122.0 pcf). But FD-14 (6.1%, \u22123.1) and FD-17 (5.8%, \u22123.4) are outside the 8.2\u201311.2% window, and failing tests may not be averaged (Art. 3.4.C.3). The claim leaves out the moisture criterion and rests on a reference that does not apply. It is not accepted.', '')])
F.append([('F6, Test frequency: compliant with the specification; RFI 065 misstates it (D1 Arts. 3.4.B, 3.7.A.1; D5 Cover; D8 RFI 065). ', 'b'), ('Pad area 11,400 sf \u00f7 5,000 sf = 2.28, so the minimum is 3 tests per lift. Lift 6 had 4 tests (compliant). Lifts 1\u20135 had 3 each according to D5. The RFI 065 response (Thelbridge, 09/22/2025) reads "one test per 500 sf per lift, plus one at each transition \u2014 per Spec 31 20 00". That would require \u2248 23 tests per lift and conflicts with the specification text. RFI 065 cites the specification, and no ASI or Change Order is cross-referenced (RFI Log "Notes on use"), so it did not change the Contract. Art. 3.4.B / 3.7.A.1 governs, and frequency is not a ground for rejection. RFI 065 is to be corrected by Thelbridge (K. Tarbray) so the conflict does not carry forward. Four tests on 11,400 sf are still thin coverage given the moisture scatter in F4, so the retest program in Section 5 adds locations.', '')])
F.append([('F7, Method, gauge and probe depth (D2 p. 1 \u00a71\u20132; D1 Arts. 1.4.B, 3.3.C, 3.4.B). ', 'b'), ('ASTM D6938 direct transmission was used as specified. The gauge was a Troxler 3440, S/N 34-047162, factory-calibrated 02/06/2026 (within the annual interval) and standardized on site 07/08/2026 before the first test. This complies with Art. 1.4.B. The probe was set at 6 in (D2 p. 2, notes to tabulation), but the compacted lift is \u2248 7.2 in thick (D5 Cover and log: 8 in loose, ~7.2 in compacted). The lower \u2248 1.2 in of every test location, about 17% of the lift thickness, was therefore not measured. Art. 3.3.C requires the density and moisture limits of Art. 3.4.B to be achieved "throughout the full thickness of the lift". Lift 6 is therefore not shown to comply through its full thickness. This is a limitation of the testing as recorded, and the retest must close it (Section 5.1 item 4). Loose lift thickness of 8 in meets the 12-in maximum of Art. 3.3.A. Moisture readings come from the nuclear gauge only. If they are disputed (RFI 125 concerns the moisture interpretation), the referee method is ASTM D2216 oven moisture (Art. 1.2.A.4). Operator radiation-safety and D6938 competency documentation for J. Rennick is not attached ("on file at the Laboratory"). It is to be supplied with the reissue (Art. 1.4.B).', '')])
F.append([('F8, Tests may not represent the finished lift (D2 p. 1 header and \u00a71; D5 Cover "Working shift", Lift 6 remarks). ', 'b'), ('Vantree was on site 07:15\u201311:30 and tested "at the time of the Contractor\u2019s request for verification". The Contractor\u2019s log says placement, grading and compaction "ran the full shift" (0700\u20131700) on each lift date, with 23 loads for Lift 6 and final grading to \u00b10.1 ft. The record does not show that the 11,400 sf lift was fully placed and compacted when FD-14 to FD-17 were taken. Any area placed or graded after 11:30 is untested. The time compaction of Lift 6 finished is not recorded in any file and must be confirmed by Rowan Bay and Vantree. The other site records add to the uncertainty about timing. Monthly Progress Report No. 14 (D15, p. 4 \u00a75.3) calls the pad "substantially complete late in the reporting period" (June). Daily Field Report No. 143 (D15, 06/30/2026, p. 3, 13:00 entry) records fill placement "continued in support of Vantree field density testing scheduled for the following week". The Contractor\u2019s log (D5) shows only Lift 5 on 06/30 and no placement from 07/01 to 07/07. So the records do not agree on how much of the pad was complete before 07/08, and Rowan Bay must reconcile them.', '')])
F.append([('F9, Lifts 1\u20135, subgrade and test strip not demonstrated (D5 Cover, Notes 2, 3, 6, 7; D1 Arts. 1.6.A\u2013B, 3.2.B, 3.4.A). ', 'b'), ('FDR-BA-01 to FDR-BA-05, memo TPM-26-063, the proof-roll witness record and the 06/19/2026 test-strip record are cited by the Contractor but are not in the files reviewed. Lift-by-lift acceptance of Lifts 1\u20135 and acceptance of the subgrade therefore cannot be confirmed from the record. The log also records a dry-side pattern: moisture-correction rework of \u2248 1,500 sf near E-4 on Lift 5 (7 smooth-drum passes against the test-strip pattern of 6), and surface moisture loss noted on 06/26 and 06/30. Lift 5 (06/30) then sat uncovered for 8 days before Lift 6. After Lift 5 was placed, the gate gauge recorded 0.42 in of rain overnight into 07/01 and 0.08 in during the 07/02 shift (D15, Daily Field Report No. 144 p. 4 and No. 145). The daily reports on file end on 07/02, so rainfall for 07/03\u201307/07 is not recorded in any file reviewed. The log records only that the pad was "re-checked and lightly bladed" before Lift 6 (D5), and no retest of Lift 5 is recorded after the rain (Arts. 3.3.D, 3.8.A). That makes the moisture results for Lifts 1\u20135 the first thing to check once the correct denominators exist. Under F3 these lifts are reported against non-corresponding denominators (Art. 3.7.C). The test strip also has to be shown to have used "the placement source" intended for production (Art. 3.4.A), meaning the stockpile.', '')])
F.append([('F10, Traceability of test numbering (D2 \u00a75; D5 totals). ', 'b'), ('The log reports 15 earlier tests under FDR-BA-01 to -05, but Lift 6 tests are numbered FD-14 to FD-17. Vantree is to state which tests FD-01 to FD-13 refer to and confirm the link to the FDR-BA series. The report also describes the locations as "slab-on-grade subgrade" when they are Lift 6 of the structural fill.', '')])
F.append([('F11, Open RFI 125 on the same report (D8 RFI 125). ', 'b'), ('Rowan Bay raised RFI 125, "Interpretation of moisture criteria on field density report SF-26-0708", on 07/08/2026. That is the day before the report\u2019s 07/09/2026 issue date, which is consistent with the Contractor having been "advised of the results in the field" (D2 \u00a76). It is still open, sent to Thelbridge Materials/QA and Kelbrook. The specification settles the question: the moisture window binds independently at each location (Arts. 3.4.B and 3.4.D; Register Item 027, EOR 03/13/2026). No further ruling is needed. The RFI 125 response should be issued in these terms and cross-referenced to this record.', '')])
F.append([('F12, Dates, hold-point and notices (D7 SCHEDULE and Item 054; D11 AI-26-04, 26.4.3; D12; D14 lists 5.3, 5.4). ', 'b'), ('Item 054 is due 07/20/2026 in the register. Minutes AI-26-04 set 07/16/2026 for the decision. This record is dated 07/16/2026 and meets both. The Owner\u2019s directive of 07/06/2026 states that no permanent work proceeds without Thelbridge written verification and lists the slab-on-grade compaction results. Item 054 is not one of the items the register SCHEDULE lists as conditioning the 07/22/2026 Level-3 placement (Items 052, 053, 057, supported by 050, 055). This rejection therefore does not by itself decide the Level-3 hold-point. It does withhold all construction on the Block A pad. Nothing in the record shows that a non-conformance notice or rework instruction was issued to Rowan Bay for this fill before this record. This record serves as that notice.', '')])
F.append([('F13, Protection since testing (D5 Lift 6 remarks; D1 Art. 3.8.A). ', 'b'), ('The pad was "left ready for the capillary break course" on 07/08/2026. Any softening, drying or traffic disturbance since then must be reworked and retested before cover (Art. 3.8.A). Final acceptance testing must therefore reflect the condition of the pad just before cover is placed.', '')])
for f in F:
    c.para(f, after=5)

# ---------------- 5. CONCLUSION ----------------
c = replace_guidance('State the determination using ACCEPTED or REJECTED and the action required.')
c.para([('DETERMINATION: REJECTED. ', 'b'), ('Field density Tests FD-14 to FD-17 (Vantree SF-26-0708) do not demonstrate compliance with Section 31 20 00 Art. 3.4.B, and Lift 6 of the Block A slab-on-grade structural fill is non-conforming work under Art. 3.7.C. Grounds: (1) the results are stated against an ASTM D698 reference that Art. 1.2.A.1 excludes, taken from a different and superseded source (F1); (2) the moisture criterion was not evaluated (F2); (3) no ASTM D1557 Method C test exists for the material actually placed, so no conforming denominator exists for any test in this fill (F3); (4) the measured moisture contents cannot all fall within the \u22121/+2 window of any single optimum (F4). The Contractor\u2019s own declared basis also fails FD-14 and FD-17 on moisture (F5). Vantree\u2019s PASS disposition and Rowan Bay\u2019s compliance statement of 07/14/2026, item (b), are not accepted.', '')])
c.para([('Is what was done and recorded enough to support a determination under Section 31 20 00? ', 'b'), ('It is enough to reject, and not enough to accept. The field measurements are usable data: D6938 direct transmission, calibrated and standardized gauge, frequency compliant with Arts. 3.4.B and 3.7.A.1 (F6, F7). What was recorded cannot support acceptance, for four reasons. There is no D1557 Method C test on the placed material. The report gives wrong denominators and no moisture disposition. Lifts 1\u20135, subgrade acceptance and the test strip are not documented in the files. It is not shown that the tests represent the completed Lift 6. The 6-in probe in a \u2248 7.2-in lift leaves the bottom \u2248 1.2 in unmeasured, so full-thickness compliance under Art. 3.3.C is not demonstrated (F3, F7, F8, F9).', '')])
c.para([('Release status: ', 'b'), ('the list of fill released for construction is empty. No area of the Block A pad (El. 745.0\u2013748.6, grids B\u2013G / 1\u20135, 11,400 sf) is accepted. No capillary break / drainage course (Art. 2.3), vapor retarder, reinforcement or slab-on-grade concrete is to be placed on it, and no further fill or surcharge is to be added, until Item 054\u2019s follow-on item is closed by a Thelbridge written verification signed by Adrian Vance.', '')])
c.sub('5.1  What has to be in hand before anything is built on this fill')
reqs = [
 ['1', 'Source qualification of the stockpile north of Block C under Arts. 1.5.A.1 and 2.1: gradation (\u226412% passing No. 200), Atterberg limits (PI \u2264 6), USCS (SM or SW-SM), deleterious/oversize check; plus Thelbridge letter TPM-25-079 and the RFI 079 gradation retest.', 'Rowan Bay (submit); Vantree (test); Thelbridge R. Nimkar / K. Tarbray (review)'],
 ['2', 'ASTM D1557 Method C on the placed stockpile material, sampled from the stockpile and from the Block A pad. One determination per material if visual classification or gradation shows more than one (Arts. 1.4.C, 2.1.D, 3.7.A.2). This sets the numerical limits: 0.95 \u03b3d,max and w_opt \u22121/+2.', 'Vantree (T. Brennard, PE)'],
 ['3', 'Rework of Lift 6 under Arts. 3.4.C and 3.7.C, at the Contractor\u2019s expense: scarify, moisture-condition to the new w_opt window and recompact (or remove and replace) the full 11,400 sf lift. At minimum this covers the FD-14 (Grid B-3) and FD-17 (Grid G-2) areas, which are dry of any window consistent with FD-15/FD-16, and any area placed after the 07/08/2026 tests (F8).', 'Rowan Bay'],
 ['4', 'Retest of reworked Lift 6 by Vantree under D6938, after compaction of the whole lift is complete. At least 3 tests (Art. 3.7.A.1); Thelbridge requests at least 4, including the B-3 and G-2 areas. Each test must meet BOTH criteria against item 2. The full lift depth must be represented: set the probe depth to the measured compacted lift thickness (direct transmission), or confirm the actual compacted thickness at each location so that it is shown not to exceed the probe depth (Art. 3.3.C). Where gauge moisture is disputed, take ASTM D2216 oven moisture samples as the referee (Art. 1.2.A.4).', 'Vantree; Rowan Bay to notify on completion'],
 ['5', 'Reissue of SF-26-0708 (or a superseding report) with Art. 3.7.B content: D1557 Method C denominators for the placed material, dry density, moisture, percent compaction, moisture deviation and accept/reject against 3.4.B for each location. Include gauge operator qualification (Art. 1.4.B), the Lift 6 completion time, and an explanation of the FD-01 to FD-13 numbering.', 'Vantree'],
 ['6', 'Lifts 1\u20135 and subgrade: FDR-BA-01 to -05 reissued against the item 2 denominators (Art. 3.7.B); memo TPM-26-063; the proof-roll witness record; the 06/19/2026 test-strip record showing source, passes and test data (Arts. 1.6.A, 3.2.B, 3.4.A). Art. 3.7.C requires rework of lifts reported against non-corresponding denominators. Accepting buried Lifts 1\u20135 on re-evaluation of their measured values, or on confirmatory testing through Lift 6, instead of rework, is a deviation from Art. 3.7.C. It needs a written disposition from the EOR (G. Nash, PE, author of Section 31 20 00). Without that disposition, Lifts 1\u20135 must be reworked.', 'Vantree; Thelbridge (records); Rowan Bay; EOR G. Nash, PE (disposition)'],
 ['7', 'Confirmation that the pad is protected and undisturbed at the time of cover, with rework and retest of any disturbed or softened area (Art. 3.8.A).', 'Rowan Bay; Vantree'],
 ['8', 'A new Thelbridge materials acceptance record and written verification (signed A. Vance) accepting the reworked fill. That record must show items 1\u20137 in hand.', 'Thelbridge (K. Tarbray / A. Vance)'],
]
c.table(['#', 'Required before any capillary break, vapor retarder or slab is placed', 'Responsible'], reqs, [0.3, 4.9, 1.5], size=8.5)
c.sub('5.2  Actions and notices')
for s in [
 [('Rowan Bay (S. Kendrow, M. Whitfield): ', 'b'), ('this record is the non-conformance notice and rework instruction for Block A Lift 6 under Arts. 3.4.C and 3.7.C. Hold all work on the pad. Item (b) of the 07/14/2026 pour-readiness notification is withdrawn as a compliance statement.', '')],
 [('Vantree (T. Brennard, PE): ', 'b'), ('the D698-based PASS disposition in SF-26-0708 is not accepted. Reissue under item 5 and perform items 2 and 4. Under Art. 3.7.B, future field density reports on Package A structural fill must state the D1557 Method C denominators of the placed material.', '')],
 [('RFI 125: ', 'b'), ('respond that the moisture window of Art. 3.4.B binds independently at each test location (Arts. 3.4.B and 3.4.D; Register Item 027). The specification settles this and no further ruling is required. ', ''), ('RFI 065: ', 'b'), ('issue a correction that the frequency is one test per 5,000 sf per lift, minimum three per lift (Arts. 3.4.B, 3.7.A.1). Responsible: K. Tarbray. (Also noted: RFI 118 cites Art. 3.5 for the proof roll. The proof roll is in Art. 3.2.B.)', '')],
 [('EOR (G. Nash, PE): ', 'b'), ('copied for record and for the Lifts 1\u20135 disposition in item 6. This is the only question the record cannot settle.', '')],
 [('Owner (R. Marlbeck): ', 'b'), ('written status for the 07/20/2026 report: Item 054 is REJECTED and the Block A slab-on-grade fill is not cleared. Item 054 is not among the register\u2019s conditions for the 07/22/2026 Level-3 hold-point.', '')],
 [('Register: ', 'b'), ('Item 054 is closed with disposition REJECTED on issue of this record, signed by A. Vance. A follow-on item is to be opened for acceptance of the reworked Block A fill, tracking items 1\u20138, owner K. Tarbray. Distribution per Project Directory Rev.4 lists 5.3 and 5.4 and Minutes 26.4.3.', '')],
]:
    c.bullet(s)

# ---------------- signature ----------------
for p in d.paragraphs:
    if p.text == 'Name':
        p.runs[0].text = 'Karen Tarbray \u2014 prepared'
    elif p.text == 'Title':
        p.runs[0].text = 'Materials / QA Reviewer (Item 054 assigned reviewer); for issue under signature of Adrian Vance, Project Engineer (Structural/Geotechnical), Owner\u2019s Representative'
    elif p.text == 'Date':
        p.runs[0].text = 'Date: 07/16/2026'

d.save(OUT)
print('saved')
