import copy, math
import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TPL = "/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx"
OUT = "/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx"

# ---------------------------------------------------------------- numbers (from item051_checks.py)
Cc, Cr, e0, H, s0, sp, dq = 0.28, 0.045, 0.92, 216.0, 1850.0, 1900.0, 900.0
f = Cc*H/(1+e0)
Sc_nc = f*math.log10((s0+dq)/s0)
Sc_split = Cr*H/(1+e0)*math.log10(sp/s0) + f*math.log10((s0+dq)/sp)
Si = 0.90
q_1in = s0*(10**(1.0/f)-1)
q_rem = s0*(10**((1.0-Si)/f)-1)
def Sc(q): return f*math.log10((s0+q)/s0)
assert abs(Sc_nc-5.42) < 0.01 and abs(Sc_split-5.12) < 0.01

doc = docx.Document(TPL)
body = doc.element.body
FONT = "Calibri"

def set_run(r, size=10, bold=False, italic=False, color=None):
    r.font.name = FONT
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), FONT)
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    if color: r.font.color.rgb = RGBColor.from_string(color)

def new_par_after(anchor, text="", size=10, bold=False, italic=False, space_after=4, indent=None, align=None, keep=False):
    p = OxmlElement('w:p')
    anchor.addnext(p)
    para = docx.text.paragraph.Paragraph(p, anchor.getparent())
    para.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        para.paragraph_format.left_indent = Inches(indent)
    if align == 'j':
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if keep:
        para.paragraph_format.keep_with_next = True
    add_rich(para, text, size, bold, italic)
    return para

def add_rich(para, text, size=10, bold=False, italic=False):
    # **bold** segments supported
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg: continue
        r = para.add_run(seg)
        set_run(r, size, bold or (i % 2 == 1), italic)

def shade(cell, hexcolor):
    tcPr = cell._element.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcolor)
    tcPr.append(s)

def set_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + e); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), '7F7F7F')
        b.append(el)
    tblPr.append(b)

def table_after(anchor, rows, widths, header=True, size=8.5):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    set_borders(t)
    t.autofit = False
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Inches(widths[j])
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            add_rich(c.paragraphs[0], str(val), size, bold=(header and i == 0))
            if header and i == 0: shade(c, 'D9D9D9')
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths[j]*1440)))
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    tw = tblPr.find(qn('w:tblW'))
    if tw is None:
        tw = OxmlElement('w:tblW'); tblPr.append(tw)
    tw.set(qn('w:w'), str(int(sum(widths)*1440))); tw.set(qn('w:type'), 'dxa')
    if header:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    anchor.addnext(t._tbl)
    # spacer paragraph after table
    p = OxmlElement('w:p'); t._tbl.addnext(p)
    sp_ = docx.text.paragraph.Paragraph(p, body); sp_.paragraph_format.space_after = Pt(2)
    return p

class Writer:
    def __init__(self, anchor): self.a = anchor
    def p(self, text, **kw):
        kw.setdefault('align', 'j')
        para = new_par_after(self.a, text, **kw); self.a = para._p; return para
    def h(self, text):
        para = new_par_after(self.a, text, size=10, bold=True, space_after=3, keep=True); para.paragraph_format.space_before = Pt(6); self.a = para._p; return para
    def b(self, text, level=0):
        para = new_par_after(self.a, "", indent=0.25+0.25*level, align='j', space_after=2)
        para.paragraph_format.first_line_indent = Inches(-0.17)
        add_rich(para, ("•  " if level == 0 else "–  ") + text, 10)
        self.a = para._p; return para
    def t(self, rows, widths, header=True, size=8.5):
        self.a = table_after(self.a, rows, widths, header, size)

paras = doc.paragraphs
def find(txt):
    for p in doc.paragraphs:
        if p.text.strip().startswith(txt): return p
    raise KeyError(txt)

# ---------------------------------------------------------------- header block
def fill_header(label, value):
    p = find(label)
    for r in list(p.runs)[1:]:
        r._element.getparent().remove(r._element)
    pPr = p._p.get_or_add_pPr()
    if pPr.find(qn('w:tabs')) is None:
        tabs = OxmlElement('w:tabs'); tab = OxmlElement('w:tab'); tab.set(qn('w:val'), 'left'); tab.set(qn('w:pos'), '1200'); tabs.append(tab); pPr.append(tabs)
    r = p.add_run("\t" + value); set_run(r, 10)
    return p

fill_header("To:", "Adrian Vance, Project Engineer — Thelbridge Project Management Services")
pf = fill_header("From:", "Rahul Nimkar, Geotechnical Reviewer — Thelbridge Project Management Services")
# Cc line inserted after From (same formatting as header lines)
cc = copy.deepcopy(pf._p); pf._p.addnext(cc)
ccp = docx.text.paragraph.Paragraph(cc, pf._p.getparent())
ccp.runs[0].text = "Cc:"; ccp.runs[1].text = "\tRachel Marlbeck, University Program Director — Thornbury State University"
fill_header("Date:", "07/20/2026")
fill_header("Subject:", "Verification Register Item 051 — Block C Spread Footings: Long-Term Consolidation Settlement of the CL Clay (Calculation CB-GEO-007) — Disposition: NOT VERIFIED")

# remove guidance (grey italic) paragraphs and the empty body placeholders under each section
for p in list(doc.paragraphs):
    if any(r.font.italic for r in p.runs) and p.text.strip():
        p._p.getparent().remove(p._p)

def section_anchor(title):
    p = find(title)
    nxt = p._p.getnext()
    # remove empty placeholder paragraph after heading
    if nxt is not None and nxt.tag == qn('w:p') and ''.join(nxt.itertext()).strip() == '':
        nxt.getparent().remove(nxt)
    return p._p

# ================================================================ 1. PURPOSE
w = Writer(section_anchor("1.  PURPOSE"))
w.p("This memorandum is the verification for **Register Item 051** (Thelbridge Review Comment and Verification Register — Package A, REGISTER sheet row 53; Geotechnical / Design; assigned to R. Nimkar 07/10/2026; due 07/20/2026, two days ahead of the 07/22/2026 Level-3 concrete placement hold-point). The register asks for verification that the Block C spread footings (columns C-1 to C-12) meet the project settlement tolerances of 1.0 in total and 0.5 in differential, **including long-term consolidation of the compressible CL clay** beneath them (Cc 0.28, e0 0.92, σ'p 1,900 psf, 18 ft layer, Δσ 900 psf at mid-layer). It also asks whether the settlement analysis is complete and checked against the tolerances, and how it compares with the 06/26/2026 monitoring reading of 0.61 in.")
w.p("What has to be decided: (a) whether Calculation CB-GEO-007 is complete and conforms to the basis set by the geotechnical report and the contract; (b) whether the predicted long-term total and differential settlement of the Block C footings is within Specification 31 20 00 Article 3.6.A; (c) what the monitoring record shows; and (d) the register disposition, the work affected, and what must be produced, and by whom, before the item can be closed.")
w.p("**Determination in brief: NOT VERIFIED.** CB-GEO-007 does not compute consolidation of the clay (Sheet 4: \"Not computed\"). It accepts the footings on immediate settlement alone, which goes against Kelbrook GIR Rev.2 §8.1 and §9.1. Using the calculation's own inputs, consolidation alone is %.1f in, and total settlement is about %.1f in, against the 1.0 in limit. The monitored settlement (0.61 in at MP-7, rate still increasing) is consistent with that result. Under Specification 31 20 00 Article 3.6.B, no additional load may be applied to the Block C footings until the Structural Engineer of Record issues a written disposition." % (Sc_nc, Sc_nc+Si))

# ================================================================ 2. DOCUMENTS REVIEWED
w = Writer(section_anchor("2.  DOCUMENTS REVIEWED"))
w.p("Every document in the Package A record that bears on Item 051 was reviewed. The register lists seven sources; the others were added because they hold the governing criteria, the footing geometry, or the construction and notification history. Page and sheet references cited in Section 4 are to the documents below.")
docs = [["#", "Document (author)", "Rev. / date", "Used for"],
 ["D1", "Geotechnical Investigation Report KGI-2024-0417 (Kelbrook Geotechnical, A. Roscombe, PE)", "Rev.2, 02/14/2025 (supersedes Rev.1)", "Stratigraphy; Table 5-1 parameters (p.11); §8.1 and Table 8-1 (pp.14–15); §9.1 Block C requirements (pp.16–17); time-rate (p.15)"],
 ["D2", "Calculation CB-GEO-007, Block C Spread Footing Settlement (Calloway Braddock; prepared by G. Nash, PE; checker named on cover as M. Halbrook, PE)", "Rev.0 (issued), 09/30/2025", "Subject calculation, Sheets 1–5. Only the .xlsx workbook is on file. The issued PDF with the signed and sealed cover (Cover B17) is not in the record, so neither the seal nor the checker's signature is evidenced"],
 ["D3", "Laboratory Consolidation Test Report VMT-2025-0109-CON, ASTM D2435 (Vantree, T. Brennard, PE)", "Rev.0, 01/09/2025", "Cc, Cr, e0, σ'p, cv; sample data B-06 U3, B-08 U2"],
 ["D4", "Geotechnical Laboratory Index Test Data VMT-2024-0917-PkgA-INDEX (Vantree)", "01/09/2025", "Index properties and unit weights (INDEX TESTS rows 21–63; SUMMARY)"],
 ["D5", "Boring Logs and Groundwater Monitoring Record B-01 to B-09 (Kelbrook)", "KGI-2024-0417 App. A", "B-09 (Block C) p.12; B-06 p.9; B-08 p.11"],
 ["D6", "Specification Section 31 20 00 Earth Moving (Calloway Braddock)", "Rev.3, 03/06/2026 (supersedes Rev.2)", "Article 3.6 Settlement Tolerance (p.5 of 6)"],
 ["D7", "Design Basis Memorandum CB-DBM-001 (Calloway Braddock)", "Rev.2, 11/14/2025", "§7.3 Block C (p.8); geotechnical parameters (p.9); §10 referenced documents (p.10)"],
 ["D8", "Settlement Monitoring Records — Block C, SM-BLKC-2026-Rev14 (Rowan Bay Survey Crew 3, D. Halloran, PLS)", "Rounds 1–15, 12/12/2025–06/26/2026", "Cumulative settlement MP-1 to MP-12; increments; loading log"],
 ["D9", "Drawing S-101 Foundation Plan; Drawing S-201 Foundation Sections and Details (Detail 3/S-201)", "Rev.4, 05/29/2026 (both)", "Block C foundation notes; typical spread footing geometry and bearing"],
 ["D10", "Drawing S-310 Podium Level Framing Plan; Submittal 03-SD-L3 Rebar Shop Drawings", "Rev.4, 05/29/2026; Rev.1, 06/12/2026", "Extent of Level-3 placement (grids)"],
 ["D11", "Pre-Pour Reinforcement and Cover Inspection, Form TPM-PP-2026-07", "07/13/2026", "Item 6 — Block C footings cast 12/03/2025 to Detail 3/S-201 (pp.1–2)"],
 ["D12", "Verification Register — Package A (REGISTER, REFERENCE VALUES, SCHEDULE)", "Last updated 07/15/2026", "Item 051 scope; Item 041; hold-point dependencies"],
 ["D13", "Monthly Progress Report No. 014, June 2026 (Thelbridge)", "June 2026", "§5.5 Settlement Monitoring (p.4)"],
 ["D14", "Progress Meeting Minutes No. 26 (meeting 07/09/2026)", "Issued 07/10/2026", "Item 26.7.1 monitoring; hold-point items"],
 ["D15", "Email R. Marlbeck to A. Vance, Written verification required before permanent work", "07/06/2026", "Owner hold-point directive"],
 ["D16", "Email S. Kendrow to A. Vance, Level-3 pour readiness notification", "07/14/2026", "Scope of 07/22/2026 placement request"],
 ["D17", "Project Directory and Distribution List", "Rev.4, 06/30/2026", "Responsible parties"]]
w.t(docs, [0.45, 2.55, 1.35, 2.4])
w.p("Reviewer working: the checks in Section 4 were run in Python and kept with this memo: work/item051_checks.py (consolidation, effective stress, time-rate, monitoring), work/boussinesq_check.py (Newmark/Boussinesq stress check) and work/item051_crosschecks.py (re-running CB-GEO-007 Sheet 3 and the laboratory data). Each key result was also checked a second way (closed form against layered or bracketing values, and against GIR Table 8-1).", size=9)

# ================================================================ 3. BASIS OF REVIEW
w = Writer(section_anchor("3.  BASIS OF REVIEW"))
w.b("**Settlement tolerance (governing): Specification 31 20 00 Rev.3, Article 3.6.A** (p.5 of 6): total settlement 1.0 in maximum; differential settlement 0.5 in maximum over 30 ft. Article 3.6.B: where **predicted or monitored** settlements exceed these limits, the Structural Engineer of Record (SEOR) shall be notified in writing and **no additional load shall be applied until a written disposition is issued**. Article 3.6.C: readings are to be transmitted to the Owner's Representative Engineer, and cumulative settlement approaching either limit is to be reported immediately. DBM Rev.2 §7.3 (p.8) adopts these limits for Block C and says the check is made under service-level combinations in CB-GEO-007.")
w.b("**Required analysis: Kelbrook GIR Rev.2.** Executive Summary rec. 1 (p.6), §8.1 (pp.14–15) and §9.1 (pp.16–17) require the SEOR to compute consolidation of the CL clay explicitly under the stress increase at mid-depth of the clay for each governing footing. The analysis must use Table 5-1 (p.11) and Sc = Cc·H/(1+e0)·log10[(σ'0+q)/σ'0], and the result must be reconciled against the total and differential tolerances. Because σ'p − σ'0 ≈ 50 psf, virgin (Cc) compression governs for any q above about 50 psf (§5.2, p.11; VMT-2025-0109-CON, Design Statement of Applicability). DBM Rev.2 (p.9) makes the GIR the controlling document for all soil parameters.")
w.b("**Parameters adopted for checking** (GIR Table 5-1; VMT-2025-0109-CON Summary; CB-GEO-007 Sheets 2 and 5): Cc = 0.28; Cr = 0.045; e0 = 0.92; σ'0 = 1,850 psf at El. 729.0; σ'p = 1,900 psf; H = 18 ft (El. 738.0–720.0), drained top and bottom (Hdr = 9 ft); cv = 4–5 × 10⁻⁴ cm²/s; γ clay 120 pcf, sand 118 pcf; design water table El. 742.0. Δσ = 900 psf is taken from CB-GEO-007 Sheet 2 for the base check only; Finding 4.3 shows that value is not demonstrated.")
w.b("**Superseded, unverified or non-governing bases not used:** (i) the \"Owner's Basis of Design memo (Rev.1, 06/12/2025)\" cited as the criteria source on CB-GEO-007 Cover B26. That memo is not in the Package A record, so it cannot be checked. Its criteria as transcribed (0.5 in between adjacent footings, with a 1/500 angular distortion) are not stated in the same terms as Art. 3.6.A (0.5 in over 30 ft). It is not used. The governing criteria are Spec 31 20 00 Rev.3 Art. 3.6 and DBM Rev.2 §7.3, and its status is to be confirmed under A11. (ii) The drawing basis cited on CB-GEO-007 Sheet 2, \"S-101 Rev.2 (09/12/2025)\": no such issue exists (Finding 4.4A). (iii) The 1/500 angular distortion criterion on Cover B25, which is not a contract limit and is less stringent than 0.5 in over 30 ft (1/720).")
w.b("**Register conventions** (COVER, row 28): disposition terms are VERIFIED / VERIFIED WITH COMMENT / NOT VERIFIED. Owner directive of 07/06/2026 (D15): no permanent work on Package A proceeds without a Thelbridge written verification, and the Owner would rather delay than release non-conforming work.")
w.b("Scope note: this is a review of the record. It is not a redesign of the Block C foundations. The reviewer's calculations below test the record. They do not replace the SEOR's sealed analysis, which is required to close the item (Section 5).")

# ================================================================ 4. FINDINGS
w = Writer(section_anchor("4.  FINDINGS"))

w.h("Finding 4.1 — CB-GEO-007 omits the long-term consolidation analysis that the GIR requires (non-conformance)")
w.p("CB-GEO-007 Rev.0, Sheet 4 \"Consolidation\" leaves every entry blank (σ'0, Δσ, σ'p, H, Cc, e0, Result all \"—\") and states: \"Not computed. Serviceability taken from the immediate settlement result on Sheet 3.\" Sheet 5 lists the consolidation parameters \"for the record\" only. The Sheet 3 conclusion (\"Block C spread footing serviceability — SATISFACTORY\", max total 0.9 in, differential 0.2 in) rests entirely on a Schmertmann immediate (elastic) settlement computed with short-term C2 = 1.00 (t = 0.1 yr). This conflicts with GIR Rev.2 §8.1 and §9.1 (pp.14–17), which require consolidation of the normally consolidated clay to be computed explicitly and reconciled against the tolerances. It also conflicts with DBM §7.3, which assigns the clay settlement check to CB-GEO-007. **The settlement analysis is not complete. The Sheet 3 \"SATISFACTORY\" conclusion cannot be accepted as a serviceability verification.**")
w.p("Re-check of Sheet 3 itself: Σ(Iz·Δz/Es) = 0.04681 ft/tsf; Si = C1·C2·Δq·Σ = 0.86 × 1.00 × 1.865 tsf × 0.04681 × 12 = 0.90 in (F-C6), matching the sheet. C1 = 1 − 0.5 × (1,027/3,730) = 0.862 also matches. The arithmetic is correct, but the inputs are not traceable. Es = 130 tsf (sand) is cited to \"Kelbrook GIR §5.2\" and Es = 150 tsf (clay) to a \"Vantree CU-triaxial\". GIR §5.2 is the consolidation-testing section and gives no modulus, and the only triaxial testing in the record is UU testing for Su (GIR §6.3, p.13). The moduli used are recorded in no input document. CB-GEO-007 has other citation errors as well. Sheet 2 row 36 cites \"Kelbrook GIR Rev.2, §5.4\" for the 4,000 psf allowable bearing, but the GIR has no §5.4; the value appears in DBM Rev.2 p.9 and on Detail 3/S-201. Sheet 5 rows 13–14 cite \"GIR §4.3\" for the clay thickness and drainage, but §4 covers field exploration and the clay stratum is described in §6.3 (p.12). Sheet 5 also cites §5.2 for σ'0 and unit weight, but §5.2 carries σ'0 only, and unit weights are in §6.3 and D4. The revised calculation (A1) must correct all of these citations. Applying Schmertmann's own creep factor for a 50-year service life (C2 = 1 + 0.2·log10(50/0.1) = 1.54) gives Si ≈ 1.39 in at F-C6, which already exceeds 1.0 in before any consolidation is counted.")

w.h("Finding 4.2 — On CB-GEO-007's own inputs, consolidation settlement exceeds the 1.0 in total tolerance by a factor of about five")
w.p("One-dimensional consolidation per GIR §8.1 with the CB-GEO-007 Sheet 2 and 5 inputs (H = 18 ft = 216 in; Cc·H/(1+e0) = 0.28 × 216 / 1.92 = 31.50 in):")
calc = [["Case", "Expression", "Result"],
 ["(a) Virgin compression, GIR §8.1 form", "31.50 × log10[(1,850 + 900)/1,850] = 31.50 × 0.1721", "Sc = %.2f in" % Sc_nc],
 ["(b) Recompression to σ'p, then virgin", "0.045×216/1.92 × log10(1,900/1,850) + 31.50 × log10(2,750/1,900)", "Sc = %.2f in" % Sc_split],
 ["(c) Total with CB-GEO-007 immediate Si = 0.90 in", "0.90 + 5.42  (or 0.90 + 5.12)", "S = %.2f in (%.2f in)" % (Sc_nc+Si, Sc_split+Si)],
 ["Spec 31 20 00 Art. 3.6.A limit", "Total settlement", "1.0 in"],
 ["Ratio to limit", "6.32 / 1.0  (6.02 / 1.0)", "≈ 6.3 (6.0); consolidation alone 5.4 (5.1)"],
 ["Cross-check: GIR Table 8-1 (p.15)", "Table gives 5.9 in at q = 1,000 psf; reviewer's formula gives 5.91 in at 1,000 psf, and 0.72/2.06/3.84/6.84 in at 100/300/600/1,200 psf, matching the table", "Formula and inputs confirmed"],
 ["Lower bound (all recompression, Cr only)", "0.045×216/1.92 × log10(2,750/1,850) — rejected by GIR §5.2 because σ'p ≈ σ'0", "0.87 in (not applicable)"]]
w.t(calc, [2.0, 3.3, 1.4])
w.p("Stress increase that the tolerance can absorb: Sc = 1.0 in is reached at q = 1,850 × (10^(1/31.5) − 1) = %d psf at mid-clay. With the 0.90 in immediate settlement already claimed by CB-GEO-007, the remaining 0.10 in corresponds to q ≈ %d psf. Footings carrying 265–432 kip service loads cannot keep the mid-clay stress increase that low. **Predicted settlement exceeds Spec 31 20 00 Art. 3.6.A. This alone triggers the Art. 3.6.B notification and the no-additional-load requirement.**" % (round(q_1in, -1), round(q_rem)))
w.p("Time-rate (GIR p.15; D3 cv): cv = 4.4 × 10⁻⁴ cm²/s = 0.041 ft²/day, Hdr = 9 ft. Then t50 = 0.197·Hdr²/cv ≈ 390 days (≈ 1.1 yr) and t90 = 0.848·Hdr²/cv ≈ 1,680 days (≈ 4.6 yr) after each load increment (4.0–5.1 yr across the cv = 4–5 × 10⁻⁴ cm²/s range). The predicted consolidation therefore develops over the service life, mostly after completion. This is the \"long-term\" settlement that Item 051 covers. Secondary compression is not addressed anywhere in the record.")

w.h("Finding 4.3 — The 900 psf mid-clay stress increase is not demonstrated, and differential settlement has not been computed")
w.p("CB-GEO-007 Sheet 2 (rows 39–41) records Δσ ≈ 900 psf at an \"interior mid-block point\" at grid centre, citing \"Boussinesq superposition, four adjacent footings at grid centre, 2:1 method verification\". No working is shown. The reviewer's Newmark rectangular-load superposition of all twelve footings (CB-GEO-007 sizes and net pressures, 24 ft × 26 ft grid, base El. 740.5, mid-clay El. 729.0, z = 11.5 ft) gives about 310 psf at the grid centre between F-C2, F-C3, F-C6 and F-C7, and about 1,190 psf beneath the centre of F-C6. A 2:1 spread under F-C6 alone gives 3,730 × 10.5² / 22.0² ≈ 850 psf. The 900 psf figure therefore cannot be tied to any stated location. GIR §8.1 and §9.1 also require the stress increase beneath each governing footing, not at a point between footings.")
w.p("**The exceedance does not depend on this uncertainty.** Across the bracketing range, Sc = 2.1 in at 310 psf and 6.8 in at 1,190 psf. With the footings at the S-201 bearing level instead (El. 746.0, z = 17 ft, same sizes and pressures), the same check gives about 445 psf at grid centre and 770 psf under F-C6, so Sc ≈ 2.9–4.8 in. Every case exceeds 1.0 in.")
w.p("Differential settlement: CB-GEO-007 checks differential only on immediate settlement (0.08–0.20 in, Sheet 3 rows 55–61). It computes no consolidation differential, although Δσ varies strongly between corner, edge and interior footings. The reviewer's footing-by-footing check (same superposition, centre of each footing) gives consolidation settlements of about 4.8 in (F-C12) to 6.8 in (F-C6). Differences between adjacent footings reach about 1.6 in over 26 ft (F-C1/F-C5, F-C7/F-C11), against the 0.5 in over 30 ft limit. This reviewer check shows that differential settlement is a live non-compliance. It is not a substitute for the SEOR's sealed footing-by-footing analysis, and the disposition does not rest on its exact values.")

w.h("Finding 4.4 — Footing geometry, bearing level and loads conflict between CB-GEO-007, S-201 Rev.4 and the field records")
geo = [["Item", "CB-GEO-007 Rev.0 (09/30/2025)", "S-101 / S-201 Rev.4 (05/29/2026)", "Field records"],
 ["Footing size", "8.5, 9.5, 10.5 ft square (Sheet 2)", "Detail 3/S-201: 7'-6\" × 7'-6\" (interior column), 2'-0\" thick", "Monitoring Points sheet: 8.5–10.5 ft, 30/36 in thick; D11 Item 6: cast 12/03/2025 \"per Detail 3/S-201\""],
 ["Underside of footing", "El. 740.5 (below design water table El. 742.0; 2.5 ft above clay)", "El. 746.0 (top El. 748.0); DBM p.9: bearing at El. 748 ± 2 ft", "Not recorded"],
 ["Bearing / grid", "Upper sand (Sheet 2), but cover says \"on Stratum 2 clay bearing\"; grid per \"S-101 Rev.2 (09/12/2025)\" (no such issue — see 4.4A), 24 × 26 ft", "S-101: \"upper sand / topsoil-stripped clay\"; column grid B–L / 6–8", "MP-1 to MP-12 at grids A–D / 1–3"],
 ["Bearing pressure", "q_net 3,450–3,730 psf; F-C6 service load 432 kip", "4,000 psf net allowable", "—"]]
w.t(geo, [1.1, 1.85, 1.85, 1.9])
w.p("If Detail 3/S-201 (7.5 ft × 7.5 ft) were the as-built footing at F-C6, the 432 kip service load would give 432,000 / 56.25 = 7,680 psf, which is 1.9 times the 4,000 psf allowable. At 4,000 psf a 7.5 ft footing carries only 225 kip. If the CB-GEO-007 sizes govern, Detail 3/S-201 Rev.4 misstates the footings and their bearing level. **The as-built footing dimensions, bearing elevations and the governing column loads cannot be determined from the record.** Every settlement and bearing result depends on these inputs, so they must be reconciled before any revised analysis can be accepted.")

w.p("Governing footing: CB-GEO-007 Sheet 3 takes F-C6 (432 kip, q_net 3,730 psf) as governing. The monitoring record (D8 Monitoring Points, MP-7, and Notes) describes C-7 as the footing with the \"heaviest tributary load\", while CB-GEO-007 assigns F-C7 412 kip. MP-7 is the worst monitored point (0.61 in, against 0.58 in at MP-6). The record conflicts on which footing carries the heaviest load. The SEOR must confirm the governing footing against current column loads and the MP-7 data (A1).")
w.h("Finding 4.4A — CB-GEO-007 cites a drawing revision that does not exist and a load source that is not in the record (document-control discrepancy)")
w.p("CB-GEO-007 Sheet 2 row 37 takes the footing layout from \"S-101 ... Rev.2 (09/12/2025)\". The revision block on S-101 Rev.4 lists Rev.0 08/22/2025 (issued for permit), Rev.1 10/03/2025, Rev.2 12/12/2025 (basement mat design sealed), Rev.3 03/06/2026 and Rev.4 05/29/2026. No Rev.2 dated 09/12/2025 exists, and on the calculation date (09/30/2025) the only issued revision was Rev.0. The drawing basis of CB-GEO-007 therefore cannot be identified. Cover row 20 takes all column service loads (265–432 kip) from \"CB-24-118 structural model Rev.A (issued 09/22/2025)\". That model, and any load take-down from it, is not in the Package A record, so none of the footing loads in CB-GEO-007 can be traced or checked. The revised calculation must identify the drawing revision it uses and provide the column-load source (A1, A3).")
w.h("Finding 4.5 — Monitoring confirms settlement is ongoing and accelerating. Measured settlement is already 61% of the total tolerance, and the reporting obligations have not been met")
mon = [["Quantity (SM-BLKC-2026-Rev14)", "Value"],
 ["Monitoring period / rounds", "12/12/2025 to 06/26/2026 = 196 days; 15 rounds at 14-day intervals; benchmark BM-SITE-A1 stable (±0.003 ft)"],
 ["Maximum cumulative settlement", "−0.61 in at MP-7 (FTG-C7, grid C/2) = 61% of the 1.0 in limit; range −0.31 in (MP-12) to −0.61 in"],
 ["MP-7 14-day increments (in)", "0.03, 0.03, 0.03, 0.04, 0.03, 0.04, 0.04, 0.04, 0.04, 0.05, 0.05, 0.06, 0.06, 0.07. First three rounds total 0.09 in; last three total 0.19 in"],
 ["Latest rate", "0.07 in / 14 days = 0.005 in/day, increasing (Trend Chart: \"rate not decreasing\"; Notes: \"rate not yet stabilized\")"],
 ["Arithmetic to 1.0 in at the latest rate, with no further acceleration", "(1.00 − 0.61) / 0.005 = 78 days, i.e. about 09/12/2026 counted from 06/26/2026"],
 ["Max differential, adjacent points", "0.23 in over 26 ft (MP-3/MP-7 and MP-8/MP-12); 0.22 in (MP-6/MP-10). Was 0.09 in at round 8 (03/20/2026); within 0.5 in/30 ft so far but growing in step with total settlement"],
 ["Loading during period (Notes)", "Level-1 columns and Level-2 slab (01–02/2026); Level-2 CMU, Level-3 framing, roof steel (03–05/2026); podium slab-on-grade (06/2026). The fraction of the final service load applied at each round is not recorded"]]
w.t(mon, [2.2, 4.5])
w.p("Interpretation: the footings were baselined after casting (12/12/2025), so settlement under footing and pedestal self-weight before that date is not captured. The loads are only partly applied. For loads applied over the past six months, the GIR time-rate gives less than about 35–40% consolidation (U ≈ 0.36 at 196 days even for instantaneous loading). A measured 0.61 in at this stage, with the rate rising, is consistent with Finding 4.2's prediction of several inches. **The monitoring does not show compliance and cannot be used in place of the missing analysis. It corroborates the predicted exceedance.**")
w.p("Gaps in the monitoring record: (i) no reading after 06/26/2026 is on file, although the 14-day cycle made a round due about 07/10/2026; (ii) S-101 Rev.4 refers to a \"project settlement monitoring plan\", which is not in the record, so reading frequency, alert and action levels, and the specified transmittal route cannot be checked; (iii) the construction load applied at each round is not recorded.")
w.p("**Obligations and whether they were met:**")
w.b("Spec 31 20 00 Art. 3.6.C (readings transmitted to the Owner's Representative Engineer): **met.** Readings reached the Owner's Representative file (D8 Notes; Register Item 041 closed-w-comment 06/29/2026, deferring evaluation to Item 051).")
w.b("Art. 3.6.C (cumulative settlement approaching either tolerance to be reported immediately): **not met.** The 0.61 in reading with an increasing rate was transmitted as a routine reading. No report identifying an approach to the tolerance is on file. MPR 014 §5.5 (p.4) and Minutes 26 item 26.7.1 record it with \"no change to monitoring cadence\".")
w.b("Art. 3.6.B (predicted or monitored exceedance: written notice to the SEOR, and no additional load until a written disposition): **not met.** The predicted exceedance follows from CB-GEO-007's own inputs (Finding 4.2). No written notice to the SEOR and no SEOR disposition appear in the correspondence, the register or the minutes. The D8 transmittal lists Whitfield and Kendrow and the Owner's Rep file, not the SEOR. Loading of Block C continued through 06/2026.")
w.b("GIR §9.1 (computed settlement reconciled against tolerance; if exceeded, footings resized, combined into a mat, or a deep foundation alternative considered): **not met.** The footings were cast 12/03/2025 (D11) on the basis of a calculation that omitted the governing check.")

w.h("Finding 4.6 — Parameter applicability and laboratory data inconsistencies (affect the magnitude, not the outcome)")
w.b("No undisturbed sample or consolidation test comes from Block C. B-09 (Block C centre, D5 p.12) was sampled by split spoon only (CL from El. 738.0 to 720.0; N = 8–12; w = 25–27%). Both D2435 specimens come from Block B (B-06 U3 inside the plant-room footprint; B-08 U2 at the mat perimeter). GIR §6.3 (p.12) states the clay is continuous across all nine borings and applies Table 5-1 site-wide. As the controlling document for soil parameters (DBM p.9), the GIR basis is accepted for Block C. However, the source of σ'0 = 1,850 psf is not shown: it does not match the B-06/B-08 sample locations (ground El. 738.1/738.6 at drilling), and it does not match the reviewer's own estimate for the Block C profile (existing ground about El. 750.0, GIR §1, p.6). The reviewer's estimate at Block C mid-clay is σv = 12 × 118 + 9 × 120 = 2,496 psf, giving σ'0 = 1,685 psf with hydrostatic pore pressure from El. 742.0, or about 1,810 psf with the head interpolated between El. 742.0 and the confined head El. 738.0. The reviewer's estimate is therefore 1,685–1,810 psf, against the reported 1,850 psf. The source of the reported value is to be confirmed (A7). A lower σ'0 increases Sc (e.g. 5.86 in at 1,685 psf, virgin form).")
w.b("For the same physical samples, D3 reports w = 33.4% (B-06 U3) and 32.9% (B-08 U2), which are consistent with e0 ≈ 0.91–0.92 (e = w·Gs/S = 0.334 × 2.72 / 0.984 = 0.92). D4 (INDEX TESTS rows 47 and 56) reports w = 27% and γt = 120 pcf for both, which would imply e ≈ 0.73–0.86. With e0 = 0.73, Sc = 6.0 in. Sample elevations also disagree. The B-06 log (D5 p.9) gives U-3 a depth of 10.0–12.5 ft (El. 728.1–725.6) but a \"nominal El. 729.5\", and D3 and D4 repeat El. 729.5. For B-08 U2, D5, D3 and D4 give nominal El. 728.7. CB-GEO-007 Sheet 5 transcribes these as El. 727.5 and El. 731.0. GIR §5.1 (p.11) reports LL 34–39 and PI 15–19, while D3 and D4 report LL 40–41 and PI 20–21.")
w.b("The laboratory results themselves check out: Cc from the virgin branch = (0.813 − 0.729)/log10 2 = 0.279 (both specimens); Cr from rebound = 0.045; cv (Taylor) = 0.848 × 1.27² / (44.7 × 60) = 5.1 × 10⁻⁴ cm²/s; 91 kPa = 1,900 psf. Every variant in this finding gives the same answer, consolidation settlement well above 1.0 in, so none of these inconsistencies changes the disposition. They must be resolved because the revised analysis has to rest on reconciled inputs.")

w.h("Finding 4.7 — Relationship to the 07/22/2026 Level-3 hold-point")
w.p("The register records the 07/22/2026 placement as \"Level-3 concrete placement, Block A/B\" (COVER row 23). It conditions that placement on Items 052, 053 and 057 and, as supporting items, 050 and 055; it does not condition it on Item 051 (SCHEDULE row 5). The D8 loading log records Level-3 framing over Block C as erected in 03–05/2026. However, the Level-3 placing plans in Submittal 03-SD-L3 Rev.1 (Sheets 6–9) span grids B–L / 1–8, and S-101 Rev.4 labels the Block C column grid \"B–L / 6–8\". The Kendrow notification of 07/14/2026 (D16) does not state the extent of the placement. **The record therefore does not show whether any part of the 07/22/2026 placement is carried by Block C columns.** Under Art. 3.6.B, any part that is carried by Block C columns would be additional load on footings with a predicted exceedance, and it may not be placed until the SEOR's written disposition is issued.")

# ================================================================ 5. CONCLUSION
w = Writer(section_anchor("5.  CONCLUSION AND RECOMMENDATION"))
w.p("**Determination: Item 051 is NOT VERIFIED. Register status remains Open.** The Block C settlement analysis is incomplete: CB-GEO-007 Sheet 4 contains no consolidation calculation, contrary to GIR Rev.2 §8.1 and §9.1. On the calculation's own inputs, predicted long-term settlement (consolidation %.1f in plus immediate 0.9 in, about %.1f in total) exceeds the Spec 31 20 00 Rev.3 Art. 3.6.A limit of 1.0 in by a factor of about six. Differential settlement under consolidation has not been computed and, on the reviewer's check, exceeds 0.5 in over 30 ft. Monitoring (0.61 in at MP-7 and accelerating) corroborates the exceedance. This is a non-conformance with the contract settlement tolerance and with the geotechnical design basis. The record settles it, and no further ruling is needed to reach this disposition. Item 051 is not accepted or verified on any condition." % (Sc_nc, Sc_nc+Si))
w.p("**Work on hold**")
w.b("**All additional load on the Block C spread footings (C-1 to C-12)** stays on hold under Spec 31 20 00 Art. 3.6.B until the SEOR issues a written disposition and it has been verified under Item 051. This covers further superstructure, partitions, finishes, equipment and any concrete placement carried by Block C columns.")
w.b("**07/22/2026 Level-3 placement:** Item 051 gives no verification that supports releasing this hold-point. The Level-3 hold-point is not to be released for any part of the placement carried by Block C columns. Before Adrian Vance releases the hold-point on the items it is conditioned on (052, 053, 057; supporting 050, 055), the SEOR must state in writing whether any part of the 07/22/2026 placement bears on Block C columns (Finding 4.7). Any such part stays on hold.")
w.b("Block C settlement monitoring is to continue without interruption. Monitoring is not load and is not held.")
w.p("**Notices required (Thelbridge action — Adrian Vance):**")
w.b("Issue written notice to Gregory Nash, PE (SEOR, Calloway Braddock) under Spec 31 20 00 Art. 3.6.B that predicted, and potentially monitored, settlement of the Block C footings exceeds Art. 3.6.A. Request a written disposition and attach this memo. Copy Steven Kendrow (Rowan Bay), with an instruction that no additional load is to be applied to Block C, and Rachel Marlbeck (Owner). This notice has not been given to date (Finding 4.5).")
w.b("Record this NOT VERIFIED disposition in the Item 051 row of the register and in the 07/20/2026 status to Rachel Marlbeck required by her 07/06/2026 email. Report the 0.61 in reading formally as \"approaching tolerance\" under Art. 3.6.C.")
w.p("**Required to close Item 051, and who must produce it:**")
acts = [["#", "Deliverable required before closure", "Responsible party"],
 ["A1", "Revised, sealed CB-GEO-007 (Rev.1) that computes one-dimensional consolidation of the CL clay for every Block C footing per GIR §8.1/§9.1 and Table 5-1. It must include: Δσ at mid-clay beneath each footing (working shown, all footings superposed); σ'0 for the Block C profile; virgin compression above σ'p; total settlement (immediate with traceable moduli + consolidation, and secondary compression or a reasoned statement that it is negligible); differential between adjacent footings against 0.5 in over 30 ft; time-rate; checked against Spec 31 20 00 Rev.3 Art. 3.6.A and based on current drawings (S-101/S-201 Rev.4 or as-built), with the drawing revision identified. It must also: provide the column service-load source (structural model Rev.A or current load take-down) as part of the submission; confirm the governing footing (F-C6 vs C-7 \"heaviest tributary load\") against current loads and the MP-7 data; trace the moduli to a recorded source; and correct the GIR citations (§5.2, §5.4, §4.3).", "Calloway Braddock — Gregory Nash, PE (SEOR)"],
 ["A2", "Written disposition under Spec 31 20 00 Art. 3.6.B for the exceedance. It must state the remedial measure for the constructed footings (e.g. the GIR §9.1 options: enlarging or combining footings, a mat, underpinning or deep foundations, or load reduction), the conditions under which any additional load may be applied to Block C, and the effect of settlement already incurred on the supported structure and podium.", "Calloway Braddock — Gregory Nash, PE (SEOR)"],
 ["A3", "Reconciliation of the Block C footing geometry. Either confirm or reissue Detail 3/S-201 (size, thickness, underside elevation, bearing stratum, column grid) to match the constructed footings, with a bearing check against 4,000 psf for the governing column loads taken from the documented load source (A1).", "Calloway Braddock — Gregory Nash, PE (SEOR)"],
 ["A4", "As-built record of footings C-1 to C-12 (plan dimensions, thickness, bottom-of-footing elevations, bearing material at subgrade), from the 12/2025 placement records and survey.", "Rowan Bay Constructors — Steven Kendrow / Marcus Whitfield"],
 ["A5", "All monitoring rounds after 06/26/2026 (the round due about 07/10/2026 onward), continuing at no less than the current 14-day interval. Each round goes to the Owner's Representative and the SEOR, and records the construction load stage at the time of the reading.", "Rowan Bay Constructors — Survey Crew 3 (D. Halloran, PLS); M. Whitfield"],
 ["A6", "The \"project settlement monitoring plan\" referenced on S-101 Rev.4 (frequency, alert and action levels, transmittal route), or confirmation that none was issued, in which case one must be issued.", "Calloway Braddock — Gregory Nash, PE (SEOR)"],
 ["A7", "Written confirmation that GIR Table 5-1 applies to Block C, given that no undisturbed sample was taken in B-09, and the σ'0 profile to use at Block C mid-clay. Also reconcile GIR §5.1 Atterberg ranges with the Vantree data.", "Kelbrook Geotechnical — Alden Roscombe, PE"],
 ["A8", "Reconciliation of the B-06 U3 / B-08 U2 data between VMT-2025-0109-CON and VMT-2024-0917-PkgA-INDEX (water content 33.4/32.9% vs 27%, γt, sample elevations) and confirmation of e0.", "Vantree Materials Testing — Talia Brennard, PE"],
 ["A9", "Written statement of whether any part of the 07/22/2026 Level-3 placement is carried by Block C columns (Finding 4.7).", "Calloway Braddock — Gregory Nash, PE (SEOR), with Rowan Bay placement extent"],
 ["A10", "The issued Rev.0 of CB-GEO-007 in PDF, including the signed and sealed cover and the checker's (M. Halbrook, PE) signature. Only the .xlsx is on file.", "Calloway Braddock — Gregory Nash, PE (SEOR)"],
 ["A11", "The Owner's Basis of Design memo (Rev.1, 06/12/2025) cited on CB-GEO-007 Cover B26, or written confirmation that Spec 31 20 00 Rev.3 Art. 3.6 / DBM Rev.2 §7.3 supersede it as the settlement criteria.", "Calloway Braddock — Gregory Nash, PE (SEOR); Owner (R. Marlbeck) to confirm if it is an Owner document"],
 ["A12", "Thelbridge verification of items A1–A11, issued as a revision of this memorandum. Item 051 is closed only on that basis.", "Thelbridge — Rahul Nimkar (review); Adrian Vance (signatory)"]]
w.t(acts, [0.45, 4.3, 2.0])
w.p("Item 051 cannot be closed by the 07/20/2026 due date. It is carried Open as NOT VERIFIED, with the Block C load hold in force.")

# ---------------------------------------------------------------- signature block
def set_text(p, txt):
    p.runs[0].text = txt
    for r in p.runs[1:]: r.text = ""
set_text(find("Name"), "Rahul Nimkar")
set_text(find("Title"), "Geotechnical Reviewer")
for p in doc.paragraphs:
    if p.text.strip() == "Date":
        set_text(p, "07/20/2026")

doc.core_properties.author = "Rahul Nimkar"
doc.core_properties.last_modified_by = "Rahul Nimkar"
doc.core_properties.title = "Verification Memorandum — Item 051 — Block C Spread Footing Settlement"
doc.save(OUT)
print("saved", OUT)
