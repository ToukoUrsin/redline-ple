import copy, docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = '/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v2.docx'
OUT = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'
d = docx.Document(SRC)
P = d.paragraphs

def fmt(run, bold=False, italic=False, size=10):
    run.font.name = 'Calibri'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    run.font.size = Pt(size); run.bold = bold; run.italic = italic

def set_after(par, val):
    pPr = par._p.get_or_add_pPr()
    sp = pPr.find(qn('w:spacing'))
    if sp is None:
        sp = OxmlElement('w:spacing'); pPr.append(sp)
    sp.set(qn('w:after'), str(val))

def new_par_after(anchor_el, text='', bold_lead=None, italic=False, size=10, indent=None):
    p = OxmlElement('w:p')
    anchor_el.addnext(p)
    par = docx.text.paragraph.Paragraph(p, d._body)
    if bold_lead:
        r = par.add_run(bold_lead); fmt(r, bold=True, size=size)
    if text:
        r = par.add_run(text); fmt(r, italic=italic, size=size)
    set_after(par, 100)
    if indent is not None:
        par.paragraph_format.left_indent = Inches(indent)
    return par

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcolor)
    tcPr.append(s)

def new_table_after(anchor_el, rows, widths=None, size=8.5):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = d.styles['Table Grid'] if 'Table Grid' in [s.name for s in d.styles] else t.style
    tbl = t._tbl
    # borders if no style
    tblPr = tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement(f'w:{e}'); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), '808080'); b.append(el)
    tblPr.append(b)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            r = c.paragraphs[0].add_run(str(val)); fmt(r, bold=(i == 0), size=size)
            if i == 0: shade(c, 'D9D9D9')
            if widths: c.width = Inches(widths[j])
    anchor_el.addnext(tbl)
    return t

class Cursor:
    def __init__(self, par):
        self.el = par._p
    def p(self, text='', lead=None, italic=False, size=10, indent=None):
        par = new_par_after(self.el, text, lead, italic, size, indent); self.el = par._p; return par
    def t(self, rows, widths=None, size=8.5):
        tb = new_table_after(self.el, rows, widths, size); self.el = tb._tbl
        sp = OxmlElement('w:p'); self.el.addnext(sp); self.el = sp
        return tb

def fill_header(par, value):
    r = par.add_run(value); fmt(r, size=10)

def find(txt):
    for p in d.paragraphs:
        if p.text.strip().startswith(txt): return p
    raise KeyError(txt)

fill_header(find('To:'), "Rachel Marlbeck, Thornbury State University, Office of Capital Programs (Owner)")
fill_header(find('From:'), "A. Vance (Adrian Vance), Project Engineer (Structural/Geotechnical), Thelbridge Project Management Services, Owner's Representative")
fill_header(find('Date:'), "07/20/2026")
fill_header(find('Subject:'), "Package A Verification Register Item 048: Kesterline Submittal 31-SH-B, Block B Plant-Room Shoring, Rev.1 (sealed 06/11/2026) as supplemented by Rev.2 (letter KE-L-2026-0713, sealed 07/13/2026). Verification against logged groundwater and subsurface conditions. Result: NOT VERIFIED")
r = find('Subject:').add_run(''); 
cc = new_par_after(find('Subject:')._p, "Issued on Distribution List 5.4 (Hold-Point Release; Project Directory and Distribution List), because this non-verification withholds the 08/10/2026 Block B excavation start: Gregory Nash, PE (Calloway Braddock, EOR); Steven Kendrow (Rowan Bay Constructors, PX; for transmittal to Kesterline Engineering, PC, B. A. Halvard, PE); Marcus Whitfield (Rowan Bay Constructors, Superintendent); Talia Brennard, PE (Vantree Materials Testing, records). Additional copies: Kelbrook Geotechnical, Inc. (Owner's geotechnical consultant); Rahul Nimkar and Elena Prokopiou (Thelbridge reviewers)", 'cc:\t', size=10)
cc.paragraph_format.tab_stops.add_tab_stop(Inches(0.833))

def replace_instruction(heading_text, instr_start):
    ip = find(instr_start)
    for r in ip.runs: r.text = ''
    return ip

# ---------------- 1. PURPOSE ----------------
ip = replace_instruction('1.', 'State the verification register item')
r = ip.add_run("This memorandum addresses Package A Verification Register Item 048 (Geotechnical / Design), raised 07/10/2026 by R. Nimkar, required by 07/20/2026. The item asks Thelbridge to verify the Block B plant-room temporary shoring design by Kesterline Engineering, PC (Submittal 31-SH-B) against the logged site groundwater and subsurface conditions before the excavation is released. The Contractor's baseline schedules that excavation to start on 08/10/2026 (Monthly Progress Report No. 14, p.2; S-101 Rev.4 plant-room note).")
fmt(r, size=10)
c = Cursor(ip)
c.p("Kesterline's letter KE-L-2026-0713 (07/13/2026) says its Rev.2 Engineering Supplement supersedes parts of the sealed Rev.1 (06/11/2026). It asks for verification of 31-SH-B 'on the basis of Rev.1 as supplemented by Rev.2' so excavation can proceed on the planned date. I have therefore treated the current revision as Rev.1 plus Rev.2, read together through Rev.2's Table 1 supersession matrix. This memo determines:")
c.p("(a) whether that design is consistent with the groundwater and subsurface conditions recorded by Kelbrook;", indent=0.25)
c.p("(b) which of its checks can be carried forward as they stand and which cannot;", indent=0.25)
c.p("(c) what the excavation would do to the permanent work already built at Block B;", indent=0.25)
c.p("(d) what must be produced before excavation starts, and by whom;", indent=0.25)
c.p("(e) the register response and status for Item 048, and what this means for the 08/10/2026 start.", indent=0.25)

# ---------------- 2. DOCUMENTS ----------------
ip = replace_instruction('2.', 'List each document relied on')
r = ip.add_run("The following documents were reviewed. All are in /Birchwood/PackageA unless noted.")
fmt(r, size=10)
c = Cursor(ip)
docs = [
 ["Ref", "Document", "Date / Rev.", "Used for"],
 ["D1", "Kesterline Engineering Submittal Supplement, letter KE-L-2026-0713 (31-SH-B Rev.2), sealed B. A. Halvard, PE (/filesystem/Kesterline_31-SH-B_Rev2_Supplement_KE-L-2026-0713.pdf), pp.1-5", "07/13/2026, Rev.2", "Item under verification (R2.1-R2.7, Table 1 supersession matrix)"],
 ["D2", "Submittal 31-SH-B Rev.1, Support of Excavation Design Calculations, Block B Plant-Room (06_Submittals_RFI), pp.1-20", "Sealed 06/11/2026, Rev.1", "Item under verification (sections 'remaining in force')"],
 ["D3", "Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2 (01_Geotech), section 6.3, Table 5-1, Table 6-1, sections 7.1, 7.2, 8.2, 9.4, 9.6, 10", "02/14/2025, Rev.2", "Logged strata, Su, unit weights, design water levels, base-heave method"],
 ["D4", "Boring Logs and Groundwater Monitoring B-01 to B-09 (Appendix A), incl. B-04 (inside pit), B-06 (inside pit), B-08; piezometer record rounds 1-19", "Issued 06/30/2026; readings to 06/28/2026", "Logged groundwater: P-04/P-08 deep heads, shallow standpipes"],
 ["D5", "Kelbrook Field Observation Report KGI-FO-2026-0528, Excavation and Groundwater (Block A basement; Block B fill)", "05/28/2026", "Observed groundwater; deep heads unchanged at El. 737.7-738.3"],
 ["D6", "Geotech Index Test Data (Vantree); Consolidation Test Data ASTM D2435 (B-06 U3)", "2024-2025", "Clay index/consolidation data"],
 ["D7", "Design Basis Memorandum CB-DBM-001 Rev.2 (Calloway Braddock), section 6.2", "11/14/2025, Rev.2", "Base-heave criterion: 0.9D, minimum FS 1.5"],
 ["D8", "Sheet S-101 Foundation Plan Rev.4; S-201 Rev.4; S-102 Rev.2 (Calloway Braddock)", "05/29/2026 / 12/12/2025", "Mat extent, pile group, plant-room outline H-L/3-5"],
 ["D9", "Calc CB-STR-011 Basement Mat Design (sealed 12/05/2025); CB-GEO-004 Block B Pile Design (sealed 08/22/2025)", "Rev.0", "Permanent work affected"],
 ["D10", "Pile Installation Records, Block B RBC-BB-PIR-2025; Fill Placement Records, Block B", "11/06-11/21/2025; 10/06-11/02/2025", "As-built piles (48 no., tips El. 686-690)"],
 ["D11", "Submittal 31-DW-A Rev.1, Dewatering and Groundwater Control Plan (Rowan Bay)", "06/04/2025, Rev.1", "Scope Art. 1.2: Block A only"],
 ["D12", "Specification 31 20 00 Earth Moving Rev.3 (sections 1.1, 3.6)", "Rev.3", "Settlement tolerance 1.0 in total / 0.5 in per 30 ft"],
 ["D13", "Thelbridge Verification Register Package A (Item 048, also 005, 049); Submittal Register Package A (31-SH-B, 31-DW-A); RFI Log", "Updated 07/15/2026", "Item status, submittal status"],
 ["D14", "R. Marlbeck email 'Written Verification Required Before Permanent Work' (07_Correspondence)", "07/06/2026", "Owner hold-point"],
 ["D15", "Progress Meeting Minutes No. 26; Monthly Progress Report No. 14 (June 2026); Project Directory", "07/10/2026; June 2026", "Schedule (08/10/2026 start), parties"],
 ["D16", "Thelbridge check calculation item048_checks.py and output (/filesystem/_work/)", "07/20/2026", "Independent recomputation (Python)"],
]
c.t(docs, widths=[0.4, 3.4, 1.2, 1.75])

# ---------------- 3. BASIS ----------------
ip = replace_instruction('3.', 'Cite the governing requirements')
r = ip.add_run("Basis applied:")
fmt(r, bold=True, size=10)
c = Cursor(ip)
basis = [
 ("Revision verified. ", "Rev.1 (sealed 06/11/2026) read with Rev.2 (sealed 07/13/2026) through Rev.2 Table 1, as Kesterline requests. Any Rev.1 section that Table 1 keeps 'in force' is part of the design being verified. Rev.1 alone is not a usable basis: its dry-excavation assumption (Rev.1 section 3.4 and section 14.3(a)) has been withdrawn by Kesterline itself (D1 section 1)."),
 ("Logged conditions (governing inputs). ", "These come from Kelbrook, the Owner's geotechnical consultant (D3, D4, D5). Shallow water table El. 742.0 (GIR section 7.1); the latest round, 06/28/2026, reads El. 742.0-742.2. Confined head in the SW-GW aquifer El. 738.0 (GIR section 7.2); deep piezometers P-04 (inside the pit) and P-08 read El. 737.7-738.3 over 19 rounds, El. 738.0/738.1 on 06/28/2026. CL clay aquitard El. 738.0 to 720.0, total unit weight 120 pcf, normally consolidated (OCR 1.03; sigma'p - sigma'0 = 50 psf; GIR Table 5-1). Undrained shear strength Su = 900 to 1,100 psf from field vane and UU tests (GIR section 6.3). Fill/upper sand 118 pcf (GIR Table 6-1). Top of aquifer El. 720.0. Borings B-04 and B-06 lie inside the plant-room footprint."),
 ("Base heave. ", "DBM CB-DBM-001 Rev.2 section 6.2: resisting permanent load taken at 0.9D, minimum FS 1.5 for sliding and base heave. GIR section 8.2 method: FS = 0.9 x gamma_clay x (Es - 720.0) / [gamma_w x (h - 720.0)]."),
 ("Shoring checks. ", "Free-earth support anchored-wall method as adopted by Kesterline (USS Sheet Piling Design Manual; USACE EM 1110-2-2504), with the factors of safety Kesterline adopted: FS 1.5 on toe moment and bending (Rev.1 sections 8.2 and 11.2). Anchors per FHWA-IF-99-015 and PTI DC35.1 as cited in Rev.1 section 10. AISC 360-16 Ch. F allowable bending, 0.6Fy."),
 ("Aquitard integrity and data to the shoring designer. ", "GIR section 9.6: every element penetrating the clay at the plant room must be sealed at the aquitard. The shoring designer must be given the confined head El. 738.0, water table El. 742.0, and the strength parameters of each stratum. GIR section 9.4: base heave is the controlling constructability issue, to be dealt with in the Contractor's dewatering and shoring designs."),
 ("Permanent work. ", "Spec 31 20 00 Rev.3 section 3.6: settlement tolerance 1.0 in total and 0.5 in differential over 30 ft. CB-STR-011 (mat) and CB-GEO-004 (Block B piles, including downdrag)."),
 ("Owner hold-point. ", "Marlbeck email of 07/06/2026: no Package A work proceeds without Thelbridge's written verification. Register Item 048: the plant-room excavation cannot start until Item 048 is closed. Thelbridge does not close an item on conditions."),
 ("Method. ", "Each Rev.2 check was recomputed independently in Python (D16), using the logged inputs above in place of any value the record does not support. Where a value the check needs appears in no project document, this memo says so and does not assume one."),
]
for lead, txt in basis:
    c.p(txt, lead=lead)

# ---------------- 4. FINDINGS ----------------
ip = replace_instruction('4.', 'Number each finding')
r = ip.add_run("Findings are numbered F1 to F11. A summary of each check, and whether it can be carried forward, follows F11.")
fmt(r, size=10)
c = Cursor(ip)

F = []
F.append(("F1. What constitutes the 'current revision' is not coherent (D1 Table 1, p.1; D2 Table of Contents, p.2). ",
 "Rev.2 Table 1 cites Rev.1 section numbers whose titles do not match Rev.1:\n"
 "- 'Section 5 Excavation Base Stability' is actually Rev.1 section 5, Active Earth Pressure.\n"
 "- 'Section 6 Toe Embedment' is actually section 6, Passive Pressure.\n"
 "- 'Section 7 Tieback Design' is actually section 7, Global Stability / Force Summary.\n"
 "- 'Section 9 Bending' is actually section 9, Toe Embedment.\n"
 "- 'Section 10 Deflection' is actually section 10, Tieback Anchor Design.\n"
 "- 'Sections 12, 13 Construction Sequence and Drawings' are actually section 12, Wall Deflection, and section 13, Sequence and Monitoring.\n"
 "As a result, several dry-case Rev.1 checks are formally kept 'in force': section 8 sliding/overturning, built on T = 15,354 lb/ft and dry loads; section 12 deflection, including the statement that 'no adjacent structures fall within' 1.5H = 36 ft; and section 13. Rev.1 section 11.2 bending (71.2 kip-ft/ft, dry) is neither superseded nor kept. Rev.1 sections 3.1-3.3, kept in force, carry the blended Ka = 0.333 profile that R2.3 abandons. Rev.1 section 14.3(a), dry excavation via 31-DW-A, is not withdrawn by the matrix.\n"
 "No single sealed document states the full design to be built."))
F.append(("F2. Logged groundwater versus design basis (D2 section 3.4; D1 R2.1; D3 sections 7.1-7.2; D4 rounds 1-19; D11 Art. 1.2). ",
 "Rev.1 assumed a dry excavation from El. 750.0 to 726.0 achieved by 31-DW-A. 31-DW-A Rev.1 Article 1.2 limits that plan to the Block A basement, and register Item 005 (closed 06/17/2025) records this. 31-DW-A also does not lower the confined head (GIR section 9.6). The logged conditions are a phreatic surface at El. 742.0 (16 ft above subgrade) and a confined head of El. 738.0 (12 ft above subgrade, 18 ft above the aquifer top), unchanged by the Block A dewatering or the Block B fill (D5). So the Rev.1 design case does not exist on this site.\n"
 "Rev.2 correctly brings in full water pressure from El. 742.0 and the confined head of El. 738.0. It then depends entirely on four relief wells, RW-B1 to RW-B4, holding the confined head at or below El. 726.5, an 11.5 ft drawdown. The record contains no design for that system: no aquifer transmissivity or pumping test, no well yield or pumping rate, no predicted drawdown at the pit centre versus the corner wells, no radius of influence, no discharge route, no Ohio EPA NPDES permit (GIR section 9.6), and no standby power or redundancy. No dewatering submittal covers Block B; the Submittal Register still describes Block B as 'addressed by shoring cutoff (31-SH-B)', which Rev.2 now disclaims. The controlled head of El. 726.5 is therefore a design target, not a demonstrated condition."))
F.append(("F3. Base heave, R2.2 (D1 p.2; D7 section 6.2; D3 section 8.2). ",
 "The arithmetic is confirmed. Plug 726.0-720.0 = 6.0 ft x 120 pcf = 720 psf; 0.9W = 648 psf. At head El. 726.5: u = 6.5 x 62.4 = 405.6 psf, FS = 648/405.6 = 1.60, which meets the 1.5 minimum. The check is only as good as the controlled head (F2), and the logged head gives a very different result:\n"
 "(i) At the logged head, El. 738.0, unrelieved, final subgrade: u = 18.0 x 62.4 = 1,123.2 psf, FS = 648/1,123.2 = 0.58. The plug would blow out.\n"
 "(ii) For FS 1.5 at El. 726.0 the head must not exceed 720.0 + 648/(1.5 x 62.4) = El. 726.92. Rev.2's stop-work trigger of El. 727.0 (R2.7) allows FS = 648/436.8 = 1.48, below the DBM minimum.\n"
 "(iii) Rev.2's 72-hour hold applies only before excavating below El. 732.0. With an unrelieved head, FS reaches 1.5 when the subgrade is El. 720.0 + 1.5 x 18.0 x 62.4/(0.9 x 120) = El. 735.6. At El. 732.0, FS = 0.9 x 12 x 120/1,123.2 = 1.15. Excavating from El. 735.6 to 732.0 before depressurization is confirmed therefore breaches DBM section 6.2.\n"
 "R2.2 cannot be accepted until the depressurization design (F2) is produced, the hold elevation is raised to at least El. 735.6, and the trigger is lowered to El. 726.9 or below."))
F.append(("F4. Lateral driving load, R2.3 (D1 p.2-3, Table 2). ",
 "Reproduced by numerical integration (D16), using: 250 psf surcharge; 118 pcf fill to El. 738.0 (submerged below El. 742.0); 120 pcf clay; Ka 0.307 / 0.390; water from El. 742.0. Results: Psoil = 11,622 lb/ft (Rev.2: 11,622.8); Pw = 0.5 x 62.4 x 16^2 = 7,987.2 lb/ft; total 19,609 lb/ft (Rev.2: 19,610); moment about El. 745.5 = 237,275 ft-lb/ft (Rev.2: 237,293, a 0.008% difference); sigma_v0 at El. 726.0 = 250 + 12 x 118 + 12 x 120 = 3,106 psf. The water levels and unit weights match the logged record.\n"
 "Gap: the Ka values come from friction angles phi' = 32 deg (fill) and 26 deg (clay) in Rev.1 section 3.2. Rev.1 attributes them to 'Geotechnical Report Section 6 and Table 6.2'. GIR Rev.2 has no Table 6.2 and reports no phi' or c' for any stratum (its tables are 5-1 and 6-1). The Ka inputs are therefore not traceable to the record. The water and overburden parts of R2.3 stand; the soil-pressure part stands only once Kelbrook confirms the drained strength parameters (GIR section 9.6 requires them to be supplied)."))
F.append(("F5. Undrained strength used is not the logged strength (D2 section 3.2; D1 R2.4; D3 section 6.3). ",
 "Rev.1 section 3.2 adopts Su = 1,400 psf for the clay, citing 'Table 6.2' of the GIR, which does not exist. Rev.2 R2.4 carries this value forward. The GIR (section 6.3) logs Su = 900 to 1,100 psf from field vane and UU triaxial tests, including Shelby tubes from B-04 and B-06 inside the pit. The design value is 27% to 56% above the logged range. No document in the record supports 1,400 psf.\n"
 "Conflict in the record: the EOR's Block B pile calculation CB-GEO-004 (Capacity Calculation sheet) uses a third value, s_u,avg = 1,820 psf, 'mid-depth of CL layer, from KGI-2024-0417 Rev.2 consolidated-undrained series'. GIR section 6.3 logs 900-1,100 psf. So the same report is cited for 900-1,100 (GIR), 1,400 (Kesterline, non-existent Table 6.2) and 1,820 psf (CB-GEO-004). A consolidated-undrained value is not an in-situ undrained strength for a short-term excavation, and the logged GIR values govern this check. Kelbrook must still confirm in writing which strength governs for each use (shoring toe and anchors; pile side resistance), reconciling all three values. That bears on Item 049 (Block B pile downdrag), which relies on CB-GEO-004."))
F.append(("F6. Toe embedment, R2.4, fails on logged strength (D1 p.3). ",
 "Rev.2: pn = 4Su - sigma_v0 = 5,600 - 3,106 = 2,494 psf; Pp = 2,494 x 6.5 = 16,211 lb/ft at El. 722.75, arm 22.75 ft; MR = 368,800 ft-lb/ft; FS = 368,800/237,293 = 1.55. That arithmetic is correct for Su = 1,400. With the logged strengths and the same geometry:\n"
 "- Su = 1,100: pn = 1,294 psf, MR = 191,350, FS = 0.81.\n"
 "- Su = 1,000: pn = 894 psf, FS = 0.56.\n"
 "- Su = 900: pn = 494 psf, FS = 0.31.\n"
 "FS 1.5 needs Su of at least 1,378 psf, and even FS 1.0 needs 1,178 psf; both exceed the logged maximum of 1,100 psf. The wall is not in moment equilibrium at any logged strength, so the R2.4 embedment does not work. Note also that R2.4 counts the bottom 0.5 ft of embedment (El. 720.0-719.5, in SW-GW) as clay. Driving the tips into the aquifer requires the interlock seal across the aquitard described in R2.4 (GIR section 9.6); that seal detail is not on any drawing in the record.\n"
 "Toe in the aquifer and differential head below subgrade. Rev.2 lowers the tip from El. 722.0 (Rev.1, in clay) to El. 719.5, 0.5 ft into the SW-GW confined aquifer, and states that the wall is not credited as a cutoff. That reverses the basis recorded in register Item 006 (Closed-w-Comment 07/10/2025): 'Block B enclosed by cutoff wall toed at El. 722.0 (within clay aquitard) with no active drawdown planned'. That basis is also why 31-DW-A Rev.1 excludes Block B (Submittal Register: 'Block B addressed by shoring cutoff (31-SH-B)'). Rev.2 now relies on active drawdown and on a wall that penetrates the aquitard. Neither Kesterline nor the Contractor has reconciled this with Item 006 or with 31-DW-A. The tips in SW-GW also break the aquitard at every sheet. GIR section 9.6 requires any shoring element penetrating the clay to be sealed at the aquitard. R2.4 offers only interlock sealant 'over the aquitard'; there is no detail for the seal at the toe, no drawing, and no method of verifying it after driving.\n"
 "GIR section 8.2(3) requires temporary sheeting extending into the clay to be designed for the differential head across the sheet. R2.3 carries water pressure only down to subgrade (Pw = 0.5 x 62.4 x 16^2 = 7,987 lb/ft) and R2.4 places no water load on the embedded length. On the retained side the phreatic head (El. 742.0) continues below subgrade, while the pit side is drained to subgrade (El. 726.0). On a hydrostatic basis, ignoring head lost through the clay, the net pressure is (742.0 - 726.0) x 62.4 = 998.4 psf over the 6.5 ft embedment. That is 998.4 x 6.5 = 6,490 lb/ft acting at El. 722.75, with moment 6,490 x 22.75 = 147,638 ft-lb/ft about the anchor. With it, the driving moment is 237,293 + 147,638 = 384,931 ft-lb/ft. Toe FS = 368,800/384,931 = 0.96 even on Kesterline's own Su = 1,400 psf, and 191,350/384,931 = 0.50 at Su = 1,100 psf. This is an upper bound: a seepage analysis could reduce the net pressure. No such analysis is in the record, so R2.3 and R2.4 are incomplete as well as unconservative. Kesterline must design for the differential head (GIR section 8.2(3)), detail the toe/aquitard seal (GIR section 9.6), and reconcile the toe elevation with Item 006."))
F.append(("F7. Tieback anchors, R2.5 (D1 p.3; D2 section 10.1). ",
 "(i) Geometry. The anchor is set at El. 745.5, inclined 20 deg, with 25 ft free and 24 ft bonded (49 ft total). The free length ends at El. 745.5 - 25 sin 20 = El. 736.9 and the bond ends at El. 745.5 - 49 sin 20 = El. 728.7. The whole bond zone (El. 736.9-728.7) is in the CL clay aquitard, not in the 'deep sand and gravel stratum below El. 720.0' claimed in Rev.1 section 10.1. Reaching El. 720.0 at 20 deg takes (745.5 - 720.0)/sin 20 = 74.6 ft along the axis.\n"
 "(ii) Capacity. The 20 psi pressure-grouted dense sand-and-gravel bond value (FHWA-IF-99-015 Table 4) gives 108.6 kips but does not apply in clay. An upper-bound clay bond with alpha = 1.0, Q = pi x 0.5 x 24 x Su, gives 33.9 / 37.7 / 41.5 kips for Su = 900 / 1,000 / 1,100 psf. Against Rev.2's design load of 56.2 kips that is FS 0.60-0.74. No bond value for anchors in this clay is recorded in any project document.\n"
 "(iii) Reaction. Rev.2 finds Th = 19,610 - 16,211/1.5 = 8,803 lb/ft from horizontal equilibrium with a factored passive force. That is not consistent with the moment equilibrium the toe check uses: with Su = 1,400, moment equilibrium needs Pp = 237,293/22.75 = 10,430 lb/ft, so Th = 9,180 lb/ft and T = 58.6 kips per anchor. On logged strengths (F6) equilibrium is not reached, so the anchor load is undefined.\n"
 "(iv) Rev.1 section 13.1 step 5, kept in force, still requires lock-off at 75 kips; Rev.2 sets it at 42.2 kips.\n"
 "(v) Bond value and testing. Rev.1 section 10.4 calls 20 psi a design bond stress (FS 1.09 on 100 kips). Rev.2 R2.5 uses the same 20 psi as an ultimate value to get FS 1.93, without any new basis. FS 1.93 is in any case below the minimum of 2.0 normally applied to grout-to-ground bond for temporary anchors (FHWA-IF-99-015). Rev.1 section 10.5 required proof testing to PTI DC35.1 with a creep criterion of 0.04 in over the 6-60 minute log cycle. Rev.2 instead takes the 1.33 x design proof test as 'the demonstration of anchor performance' and specifies no performance tests and no extended creep tests. For anchors bonded in a normally consolidated clay (see (i)), creep is the governing concern. Performance and extended creep tests on sacrificial or first-production anchors, to PTI DC35.1 and FHWA-IF-99-015, must be specified as a hold point before production anchors are installed.\n"
 "Only the tendon check stands: (4) 0.6 in Grade 270 strands, 0.6 x 234 = 140 kips allowable, against a demand of 56.2-58.6 kips."))
F.append(("F8. Consequential checks: R2.6, R2.7, and Rev.1 sections 8, 12, 13 (D1 p.4; D2 pp.12-20). ",
 "R2.6 bending is reproduced: with T = 8,803 lb/ft, zero shear at El. 733.1 and Mmax = 62.5 kip-ft/ft (Rev.2: El. 733.1, 62.4; at T = 9,180 lb/ft, 67.2 kip-ft/ft at El. 732.8); FS = 121.25/62.4 = 1.94. With T = 9,180 lb/ft, FS = 1.80. The PZ-35 section capacity of 0.6 x 50 x 48.5/12 = 121 kip-ft/ft stands. The demand does not stand, because it rests on an anchor reaction and a toe support that F6 and F7 show are not achieved.\n"
 "The R2.7 deflection of 1.3 in rests on the same support assumptions, and its piezometer trigger is unconservative (F3).\n"
 "The following Rev.1 sections, kept in force, are inconsistent with the Rev.2 loads or the site: section 8 overturning (FS 2.06 on dry loads and T = 15,354 lb/ft); section 12.3 ('no adjacent structures' within 36 ft); section 13.1 step 2 (31-DW-A dewatering running 14 days before excavation, though that plan excludes Block B); section 13.2 ('piezometers per Submittal 31-DW-A'); section 14.3(a) (dry excavation); section 11.4, the wale (doubled MC 12x50), which is sized for T = 15,700 lb/ft from the dry Rev.1 load case, not for a reaction derived from the Rev.2 loads (Rev.2 does not re-check the wale). The wale cannot be carried forward until it is re-checked against the corrected anchor reaction and the anchor spacing; and section 13.2, whose stop-excavation action level of 1.20 in of wall deflection is below the R2.7 predicted deflection of 1.3 in. On Rev.2's own prediction, excavation would reach the stop level before reaching subgrade. Both sections must be revised and reconciled in the resubmission."))
F.append(("F9. Effect of the excavation on permanent work already built at Block B (D8 S-101 Rev.4 notes; D9; D10; D3 Table 5-1). ",
 "S-101 Rev.4 places the plant room within grids H-L / 3-5. The 3.0 ft basement mat (underside El. 731.5, top El. 734.5) runs continuously across grids B-L / 1-5 and was poured 01/12/2026. The 48 Block B pipe piles (16 in OD, tips El. 686-690, 180 kips service, driven 11/06-11/21/2025) are plotted at about 15.6 ft x 17.8 ft spacing in grids 3-5. Their southern row lies on grid H, about 1 ft (scaled) from the plant-room boundary, which is where the sheet line and anchors would go. Neither Rev.1 nor Rev.2 mentions the mat or the piles. Both model a greenfield retained profile from El. 750.0 with a 250 psf surcharge. The effects are:\n"
 "(a) Anchors under the mat and through the pile group. Anchors drilled outward at 20 deg from El. 745.5 travel about 46 ft horizontally (49 cos 20). They pass El. 734.5 at 30.2 ft and El. 731.5 at 38.5 ft from the wall, i.e. through the elevation band of the mat, and at 6 ft centres they cross a pile grid at about 16-18 ft spacing. No clash check or clearance survey exists.\n"
 "(b) Lateral movement and loss of ground beside piles and mat. The wall is not in equilibrium on logged strength (F6). Wall and ground movement behind it would act directly on the grid-H piles and the mat edge. Rev.1 section 12.3's statement that no structure lies within 1.5H = 36 ft is contradicted by S-101.\n"
 "(c) Consolidation of the clay under the mat and piles from depressurization. Lowering the confined head 11.5 ft (El. 738.0 to 726.5) raises the effective stress at the base of the clay by 11.5 x 62.4 = 717.6 psf, and by about 359 psf at mid-depth in steady state. The clay is normally consolidated with only 50 psf of margin (sigma'p 1,900 vs sigma'0 1,850 psf, GIR Table 5-1). The drawdown therefore causes new virgin compression of the clay beneath the in-place mat, and new negative skin friction (downdrag) on the Block B piles, in addition to the fill-induced downdrag already open under register Item 049. The extent of the drawdown cone beyond Block B, including toward Block C's spread footings on the same clay, is unknown. Settlement estimate from the record (GIR Table 5-1: Cc 0.28, Cr 0.045, e0 0.92, H 18 ft, sigma'0 1,850 psf, sigma'p 1,900 psf). Mid-clay increase dq = 358.8 psf, so sigma'f = 2,208.8 psf.\n"
 "- With Cc throughout: Sc = 0.28 x 18/1.92 x log10(2,208.8/1,850) x 12 = 2.43 in.\n"
 "- With Cr to sigma'p and Cc beyond: 216/1.92 x [0.045 log10(1,900/1,850) + 0.28 log10(2,208.8/1,900)] = 2.12 in.\n"
 "The method is checked against GIR Table 8-1: 300 psf gives 2.06 in by this method; the table gives 2.1 in. The ultimate settlement of the clay under a sustained drawdown is therefore about 2.1-2.4 in. That is more than twice the 1.0 in total settlement limit of Spec 31 20 00 section 3.6. The record settles this: the excavation as designed (depressurization to El. 726.5) would drive settlement under the in-place mat, and added downdrag on the Block B piles, beyond the specified tolerance. How much of the ultimate value develops during the pumping period depends on its duration and on the radius of influence of the wells. Those depend on aquifer parameters and a pumping programme that are not in the record, and nobody has submitted a calculation showing a smaller figure. The differential (0.5 in per 30 ft) and the extent toward Block C cannot be evaluated from the files.\n"
 "(d) Base failure. If depressurization is lost (FS 0.58 at the logged head, F3), the plug heaves and the aquifer is opened next to the pile group and beneath the mat edge.\n"
 "(e) After pumping stops. When pumping ends after the plant-room slab is poured (R2.1), the head recovers to El. 738.0. The permanent plant-room slab at El. 726.0 then carries (738.0 - 726.0) x 62.4 = 748.8 psf of uplift. That is the EOR's permanent-design matter; no plant-room structural design is in the record.\n"
 "(f) Pit versus mat. The record does not show how the pit relates to the in-place mat: no leave-out or opening appears on S-101, S-102 or CB-STR-011. S-101 says the excavation is 'performed ... following completion of the mat above'. The shoring geometry therefore cannot be reconciled with the as-built condition from the files. S-101 Rev.4 also refers to 'S-201/4' for the typical plant-room boundary section and cutoff wall interface, but detail 4/S-201 Rev.4 is the wall-to-mat construction joint/waterstop detail. No plant-room boundary or cutoff interface detail exists in the record. The EOR is to correct the reference and issue the detail.\n"
 "(g) Instrumentation inside the pit. Deep piezometer P-04 in boring B-04 lies inside the plant-room footprint. It is screened El. 705-715 with its seal at El. 716-736 through the aquitard, and it is one of the two deep piezometers that log the confined head. Excavation to El. 726.0 would cut its riser and seal, opening a path through the aquitard into the aquifer at the pit base. Neither Rev.1 nor Rev.2 addresses it. It must either be protected and kept in service or decommissioned by full-depth tremie grouting to GIR section 9.6 before excavation reaches El. 736. A replacement deep piezometer outside the pit is needed for head monitoring."))
F.append(("F10. Status of the submittal and notices (D13; D14; D1 cc list). ",
 "The Submittal Register shows 31-SH-B Rev.0 twice returned Revise and Resubmit (R&R), and Rev.1 'Under review' (E. Prokopiou) as of 07/13/2026. Rev.2 (KE-L-2026-0713) has not been logged. 31-SH-B has never been released for construction. Kesterline's letter was copied to the Contractor and the EOR but not to Kelbrook, whose parameters the design depends on. Kelbrook is copied on this memorandum. The Owner's written-verification hold-point (D14) applies to the excavation this item releases, and it has not been met. Rev.2 arrived as a direct Kesterline letter. It has no Contractor transmittal under Section 01 33 00, and there is no record of EOR review. It must be formally transmitted by Rowan Bay with EOR review before it, or its replacement, can be logged and reviewed.\n"
 "Record discrepancies (noted for correction; none changes the disposition):\n"
 "- The Submittal Register logs 31-SH-B under Section 31 41 00. Spec 31 20 00 section 1.2 and the submittal itself cite Section 31 50 00 (Excavation Support and Protection).\n"
 "- The two Rev.0 entries are dated 06/23/2025 and 07/29/2025, but their remarks read 'Reviewed 05/28/2026' and 'Sealed calculations issued 06/02/2026'.\n"
 "- Verification register Item 010 has a response date of 08/15/2025 but cites a Thelbridge review letter of 08/22/2025, which is later.\n"
 "- Minutes 026 (07/09/2026), action AI-26-06, called for Thelbridge comments on Rev.1 by 07/17/2026. No issue of those comments appears in the record; this memorandum constitutes them.\n"
 "The register custodian (A. Vance) is to correct the register entries."))
F.append(("F11. Items that conform. ",
 "The relief wells and VW piezometers are specified with annular bentonite-cement seals from El. 721.0 to 738.0 across the aquitard, which conforms to GIR section 9.6. Rev.2 correctly withdraws the dry-excavation basis and adopts the logged water levels of El. 742.0 and 738.0."))
for lead, txt in F:
    parts = txt.split('\n')
    c.p(parts[0], lead=lead)
    for extra in parts[1:]:
        c.p(extra, indent=0.25)

c.p("Summary of checks: Rev.1 as supplemented by Rev.2", lead=None).runs[0].bold = True
rows = [["Check (current governing section)", "Rev.2 / Rev.1 value", "Thelbridge result on logged conditions", "Carry forward?"],
 ["Water levels: phreatic El. 742.0, confined El. 738.0 (R2.1/R2.3)", "742.0 / 738.0", "Match GIR sections 7.1-7.2 and P-04/P-08 to 06/28/2026", "YES, as stands"],
 ["Lateral load R2.3: water Pw and sigma_v0", "7,987 lb/ft; 3,106 psf", "Reproduced exactly", "YES, as stands"],
 ["Lateral load R2.3: soil Psoil (Ka 0.307/0.390)", "11,623 lb/ft; total 19,610; M 237,293", "Arithmetic reproduced (0.01%); phi' not in GIR ('Table 6.2' does not exist)", "NO: inputs untraced (Kelbrook to confirm)"],
 ["Base heave R2.2 at controlled head El. 726.5", "FS 1.60", "Arithmetic correct; head not demonstrated; logged head gives FS 0.58; trigger El. 727.0 gives FS 1.48; hold at El. 732.0 gives FS 1.15", "NO"],
 ["Relief-well depressurization R2.1", "4 wells, head at or below 726.5", "No well/aquifer design, pumping test, discharge permit or redundancy in record", "NO"],
 ["Aquitard seals: wells/piezometers (R2.1)", "Grout El. 721-738", "Conforms to GIR section 9.6", "YES, as stands"],
 ["Toe embedment R2.4", "Su 1,400; FS 1.55", "Su 900-1,100 (GIR section 6.3): FS 0.31-0.81; needs Su of 1,378 or more", "NO"],
 ["Anchor bond R2.5", "108.6 kips, FS 1.93", "Bond El. 736.9-728.7 is in clay; 33.9-41.5 kips; FS 0.60-0.74", "NO"],
 ["Anchor load R2.5 (Th)", "8,803 lb/ft; 56.2 kips", "Not moment-consistent (9,180 lb/ft at Su 1,400); undefined on logged Su", "NO"],
 ["Anchor tendon (Rev.1 section 10.3)", "140 kips allowable", "Exceeds any demand computed (56-59 kips)", "YES, as stands"],
 ["PZ-35 section capacity (Rev.1 section 11.2)", "M_allow 121 kip-ft/ft", "Confirmed: 0.6 x 50 x 48.5/12", "YES, as stands"],
 ["Bending demand R2.6", "62.4 kip-ft/ft, FS 1.94", "Reproduced for T = 8,803, but the support conditions are not achieved", "NO"],
 ["Differential head below subgrade (GIR section 8.2(3)); toe seal in SW-GW (GIR section 9.6; Item 006)", "Not included (Pw to subgrade only)", "About 6,490 lb/ft omitted; toe FS 0.96 at Su 1,400; tip in aquifer reverses Item 006 cutoff basis", "NO"],
 ["Deflection and trigger R2.7", "1.3 in; trigger El. 727.0", "Depends on F6/F7; trigger below FS 1.5", "NO"],
 ["Anchor testing (Rev.1 section 10.5 vs R2.5)", "Proof test only", "Performance and creep tests dropped; 20 psi re-labelled ultimate; FS 1.93 < 2.0", "NO"],
 ["Rev.1 section 11.4 wale (kept in force)", "Sized for 15,700 lb/ft", "Dry-case load; not re-checked for Rev.2 reaction", "NO"],
 ["Rev.1 section 13.2 action levels (kept in force)", "Stop at 1.20 in", "Below R2.7 predicted 1.3 in", "NO"],
 ["Rev.1 section 8 sliding/overturning (kept in force)", "FS 2.06 (dry)", "Dry loads, T = 15,354; inconsistent with Rev.2", "NO"],
 ["Rev.1 section 12.3 adjacent structures (kept in force)", "None within 36 ft", "Mat and grid-H piles at the boundary (S-101 Rev.4)", "NO"],
 ["Rev.1 section 13 sequence and monitoring (kept in force)", "31-DW-A pumping; lock-off 75 kips", "31-DW-A excludes Block B; conflicts with Rev.2", "NO"],
 ["Effects on mat and piles (drawdown, anchors, movement)", "Not addressed", "Drawdown settlement 2.1-2.4 in ultimate > 1.0 in limit; anchor clash and movement not evaluable from the files", "NO"],
]
c.t(rows, widths=[1.9, 1.3, 2.6, 1.0], size=8)

# ---------------- 5. CONCLUSION ----------------
ip = replace_instruction('5.', 'State the determination')
r = ip.add_run("Determination: NOT VERIFIED. ")
fmt(r, bold=True, size=10)
r = ip.add_run("The Block B plant-room shoring design (Submittal 31-SH-B, Rev.1 as supplemented by Rev.2, KE-L-2026-0713) does not conform to the logged groundwater and subsurface conditions. It uses an undrained strength of Su = 1,400 psf where Kelbrook logged 900-1,100 psf. On logged strength the toe is not in equilibrium (FS 0.31-0.81 against 1.5 required). The anchors bond in the clay aquitard, not the sand and gravel (FS 0.60-0.74). Base-heave stability depends on a depressurization system that has not been designed or demonstrated; its trigger (El. 727.0) and hold elevation (El. 732.0) fall below the DBM section 6.2 minimum of FS 1.5. The design does not take account of the in-place Block B mat or the pile group. These are non-conformances with the record, not matters of presentation.")
fmt(r, size=10)
c = Cursor(ip)
c.p("Item 048 is not closed. Status: Open, Not Verified. Submittal 31-SH-B (Rev.1 + Rev.2) is returned Revise and Resubmit. The release list for the Block B plant-room excavation is empty: nothing in this design is released, conditionally or provisionally. Until a resubmission is verified, no plant-room excavation, sheet-pile driving, anchor drilling or other work under 31-SH-B may proceed. Relief or test wells may be installed only under an accepted Block B depressurization submittal (item 2 below).", lead="Disposition. ")
c.p("The checks listed as 'YES, as stands' in the summary table can be carried forward unchanged into the resubmission: the logged water levels, the water-pressure and overburden components of R2.3, the aquitard seals on wells and piezometers, the tendon capacity, and the PZ-35 section capacity. Every other check must be redone. These are: R2.1, R2.2 as an acceptance, the R2.3 soil component, R2.4, R2.5 (bond and load), R2.6 demand, R2.7, the differential head and toe seal omitted from R2.3/R2.4, and Rev.1 sections 3.1-3.3, 8, 10.5 (anchor testing), 11.4 (wale), 12 and 13, which Rev.2 keeps in force or alters without replacement.", lead="Checks carried forward. ")
c.p("As designed, the excavation would:\n"
    "- drill anchors through the elevation band of the 01/12/2026 mat and through the Block B pile group;\n"
    "- impose wall and ground movement on the grid-H piles and mat edge, from a wall that is not in equilibrium on logged strength;\n"
    "- through an 11.5 ft confined-head drawdown (+717.6 psf at the clay base, against a 50 psf preconsolidation margin), cause new consolidation settlement under the mat and new downdrag on the piles, beyond what CB-STR-011 and CB-GEO-004 cover (Item 049 is already open on fill downdrag);\n"
    "- if depressurization is lost, risk base blow-out (FS 0.58) next to the piles.\n"
    "- cut deep piezometer P-04 (B-04, sealed through the aquitard) inside the pit, opening the aquitard unless it is decommissioned first.\n"
    "The drawdown settlement is evaluated from the GIR parameters (F9(c)): about 2.1-2.4 in ultimate, against the 1.0 in limit of Spec 31 20 00 section 3.6. The excavation as designed would therefore cause settlement under the mat, and added downdrag on the piles, beyond tolerance. The anchor clash, the effects of wall movement, and how much of the settlement develops during pumping are not quantified in any document. They cannot be evaluated from the files and need items 1, 4 and 5 below.", lead="Effect on permanent work. ")
c.p("Required before the excavation can start, and who produces it:", lead=None).runs[0].bold = True
req = [["#", "Required deliverable", "Produced by"],
 ["1", "Written confirmation of the design parameters for the plant-room shoring: Su design value (logged 900-1,100 psf); phi'/c' for fill and clay (absent from GIR); anchor bond values for the CL clay and SW-GW; and an assessment of drawdown-induced consolidation settlement and downdrag for the in-place mat, the Block B piles and nearby Block C footings, using aquifer parameters from item 2 (Thelbridge estimate from GIR Table 5-1: 2.1-2.4 in ultimate). Also confirmation in writing of which undrained strength governs, reconciling GIR 900-1,100 psf, Kesterline 1,400 psf and CB-GEO-004 1,820 psf (cross-reference Item 049).", "Kelbrook Geotechnical (Owner's consultant), via Thelbridge / Owner"],
 ["2", "A Block B confined-aquifer depressurization plan submitted under Section 31 23 19, the section under which 31-DW-A is logged (new 31-DW submittal; 31-DW-A Rev.1 excludes Block B). It must include: pumping test and aquifer parameters, relief-well design (yield, rate, drawdown at the pit centre), radius of influence, standby power and redundancy, VW-B1 to B3 monitoring, discharge route and Ohio EPA NPDES permit; protection or full-depth grouted decommissioning of deep piezometer P-04 (B-04) inside the pit, with a replacement deep piezometer outside it; and reconciliation of the Block B strategy with Item 006 and the 31-DW-A Block A-only coverage.", "Rowan Bay Constructors (Contractor) and its dewatering designer"],
 ["3", "A complete, self-contained, sealed resubmission of 31-SH-B, replacing the Rev.1 + Rev.2 supersession matrix. It must cover: toe embedment on logged Su; anchor geometry and bond in the stratum actually reached, with a moment-consistent reaction; bending; deflection; base heave with hold at El. 735.6 or higher and trigger at El. 726.9 or lower (or as recomputed); sliding/overturning on wet loads; a revised sequence and monitoring plan with no reliance on 31-DW-A; consistent lock-off and proof loads, with performance and extended creep testing to PTI DC35.1 / FHWA-IF-99-015 as a hold point before production anchors; the differential head across the sheet below subgrade (GIR section 8.2(3)); the toe/aquitard seal detail (GIR section 9.6) and reconciliation of the El. 719.5 tip with Item 006; a re-checked wale (Rev.1 section 11.4) and action levels consistent with the predicted deflection (Rev.1 section 13.2); shoring drawings showing the anchor layout against the as-built pile locations and mat; and an assessment of wall/ground movement on the mat and grid-H piles.", "Kesterline Engineering, PC (B. A. Halvard, PE), through Rowan Bay"],
 ["4", "As-built survey of Block B pile positions and the mat edge or leave-out at grids H-L / 3-5, and a clearance check for the anchor corridors.", "Rowan Bay Constructors"],
 ["5", "Written EOR confirmation that the mat (CB-STR-011) and piles (CB-GEO-004, with Item 049) tolerate the predicted drawdown settlement, downdrag and excavation-induced movement within Spec 31 20 00 section 3.6. Also confirmation of the geometric relationship between the pit and the mat, and the permanent uplift design of the plant-room slab for head El. 738.0 (748.8 psf at El. 726.0). Also correction of the S-101 Rev.4 'S-201/4' reference and issue of the plant-room boundary/cutoff interface detail.", "Calloway Braddock (G. Nash, PE, EOR)"],
 ["6", "Formal transmittal of Rev.2 (or its replacement) under Section 01 33 00, with EOR review comments.", "Rowan Bay Constructors; Calloway Braddock (EOR review)"],
 ["7", "Logging of Rev.2 and the resubmission in the Submittal Register; re-verification of Item 048 against items 1-6; correction of the register discrepancies noted in F10; written verification memo.", "Thelbridge (R. Nimkar, E. Prokopiou; A. Vance)"]]
c.t(req, widths=[0.3, 4.75, 1.7], size=8.5)
c.p("The 08/10/2026 start is not released and cannot proceed on the current design. It can be kept only if items 1-7 are produced, reviewed and verified before that date, which is 21 calendar days after this memo (07/20 to 08/10/2026). The record does not show that this is achievable. None of items 1, 2, 4 or 5 exists, and the Contractor's own sequence calls for depressurization to be running before excavation (Rev.1 section 13.1 step 2 requires 14 days, i.e. from 07/27/2026 for an 08/10/2026 start). Rev.2 adds a 72-hour confirmation hold. Thelbridge does not set a revised date: Rowan Bay is to report the schedule effect to the Owner once items 2 and 3 are scheduled. The start is also separately conditioned (Verification Register SCHEDULE, row 4) on closure of Item 049 (Block B pile downdrag) and on the groundwater component of Item 056 (R. Nimkar). Closing Item 048 alone would not release it. Under Minutes 026 item 26.5.2, no mobilization for the excavation, including delivery or driving of sheet piles, anchor drilling, or well installation under 31-SH-B, may begin before Thelbridge's written verification. That verification is not given. The Level-3 pour on 07/22/2026 is not affected by this item.", lead="Effect on the 08/10/2026 excavation start. ")
c.p("This memo is issued on Distribution List 5.4 (Hold-Point Release): Owner (R. Marlbeck); EOR (G. Nash); Rowan Bay PX (S. Kendrow) and field (M. Whitfield); Vantree records (T. Brennard). Rowan Bay (S. Kendrow) is to return 31-SH-B R&R to Kesterline. EOR (G. Nash) and Kelbrook, for items 1 and 5. The Owner's written-verification hold-point remains in force for this excavation. No further ruling or waiver is needed to hold the work: the record settles that the design does not verify.", lead="Notifications. ")
c.p("Register response to record (Item 048):", lead=None).runs[0].bold = True
reg = [["Field", "Entry"],
 ["Response / Disposition", "NOT VERIFIED. 31-SH-B Rev.1 + Rev.2 (KE-L-2026-0713) checked against logged conditions (GIR KGI-2024-0417 Rev.2; P-04/P-08 El. 737.7-738.3 to 06/28/2026). Toe R2.4 uses Su 1,400 psf vs logged 900-1,100 psf: FS 0.31-0.81 (1.5 req'd); omits differential head below subgrade (about 6.5 kips/ft; FS 0.96 even at Su 1,400); tip El. 719.5 in aquifer reverses Item 006 cutoff basis. Anchor bond (El. 736.9-728.7) is in CL clay, not SW-GW: FS 0.60-0.74. Base heave relies on undesigned relief wells (logged head FS 0.58); trigger El. 727.0 gives FS 1.48; hold must be at El. 735.6 or higher, not 732.0 (DBM section 6.2). Supersession matrix does not match Rev.1; dry Rev.1 sections 8/12/13 remain. Design ignores in-place mat (01/12/2026) and Block B piles; drawdown settlement about 2.1-2.4 in ultimate > 1.0 in (Spec 31 20 00 section 3.6); anchor clash not assessed; P-04 inside pit unaddressed. 31-SH-B returned R&R. Release list empty; 08/10/2026 plant-room excavation and mobilization on hold (start also conditioned on Items 049 and 056-groundwater). Required: Kelbrook parameters and drawdown assessment; Contractor Block B depressurization submittal; Kesterline complete sealed resubmission (incl. differential head below subgrade per GIR 8.2(3), toe seal/Item 006 reconciliation, anchor performance/creep tests, wale, action levels); Contractor pile/mat clearance survey; EOR confirmation for mat and piles (with Item 049). See Thelbridge memo of 07/20/2026."],
 ["Response by", "A. Vance (Thelbridge)"],
 ["Response date", "07/20/2026"],
 ["Status", "Open (Not Verified; excavation hold)"],
 ["Verification date", "(blank; not verified)"]]
c.t(reg, widths=[1.5, 5.25], size=8.5)

# ---------------- signature ----------------
for p in d.paragraphs:
    if p.text == 'Name':
        p.runs[0].text = 'A. Vance (Adrian Vance)'
    elif p.text == 'Title':
        p.runs[0].text = 'Project Engineer (Structural/Geotechnical)'
    elif p.text == 'Date':
        p.runs[0].text = 'Date: 07/20/2026'
d.save(OUT)
print('saved')
