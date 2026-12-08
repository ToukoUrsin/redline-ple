"""Builds CFDME-2025-041_E119_validation_memo_revA.docx from the computed results.
Numbers are taken from e119_validation_calc.py (same interpolation, re-run here)."""
import csv, math, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'Projects', 'CFDME-2025-041_Ocotillo_WUI')
if not os.path.isdir(ROOT): ROOT = '/app/files/Projects/CFDME-2025-041_Ocotillo_WUI'
rows = [l for l in open(os.path.join(ROOT, 'Validation', 'E119_companion_sim_results.csv'), encoding='utf-8') if not l.startswith('#')]
data = list(csv.DictReader(rows))
t = [float(r['time_min']) for r in data]
def col(c): return [float(r[c]) for r in data]
def cross(c, lim):
    v = col(c)
    for i in range(1, len(v)):
        if v[i] >= lim > v[i-1]:
            return t[i-1] + (lim - v[i-1])/(v[i]-v[i-1])*(t[i]-t[i-1])
def at(c, tt):
    v = col(c)
    for i in range(1, len(t)):
        if t[i] >= tt:
            return v[i-1] + (tt-t[i-1])/(t[i]-t[i-1])*(v[i]-v[i-1])
T0 = 21.0
t_pt = cross('T_unexposed_max_C', T0+181.0)     # 130.94 min
t_av = cross('T_unexposed_avg_C', T0+139.0)     # 176.10 min
mean_rise = at('T_unexposed_avg_C', t_pt) - T0  # 89.83 degC
D, D_av = 118.0, 163.0
S = round(t_pt); E = int(S - D); crit = 0.10*D
uval_raw = math.sqrt(4**2+6**2+5**2); uval = round(uval_raw)
assert (S, E, round(t_av), uval) == (131, 13, 176, 9)
sep_run = t_av - t_pt; gap_run = 181.0 - mean_rise; gap_test = 181.0 - 96.0

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.0); s.top_margin = s.bottom_margin = Cm(1.8)
    hp = s.header.paragraphs[0]
    hp.text = 'THE CFD ME | Tucson, Arizona | AZ PE #48213 | CFDME-2025-041 | E119 validation memo rev A'
    hp.runs[0].font.size = Pt(8)
    fp = s.footer.paragraphs[0]
    fp.text = 'Firm-internal working memo for peer review of Phase 1 Report rev B. CFD thermal analysis only. Fire-resistance rating certified separately by others.'
    fp.runs[0].font.size = Pt(8)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor); tcPr.append(shd)

def H(text, lvl=1):
    h = doc.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def P(text='', bold_lead=None, italic=False, size=None):
    p = doc.add_paragraph()
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
        if size: r.font.size = Pt(size)
    r = p.add_run(text); r.italic = italic
    if size: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(4)
    return p

def B(text, bold_lead=None):
    p = doc.add_paragraph(style='List Bullet')
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text); p.paragraph_format.space_after = Pt(2)
    return p

def T(header, body, widths=None, fs=9):
    tb = doc.add_table(rows=1, cols=len(header)); tb.style = 'Table Grid'
    for i, h in enumerate(header):
        c = tb.rows[0].cells[i]; c.text = ''
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(fs); shade(c, 'D9E2F3')
    for row in body:
        cells = tb.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(fs)
    if widths:
        tb.autofit = False
        grid = tb._tbl.tblGrid
        for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(widths[i] * 567)))
        for row in tb.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return tb

# ---------------------------------------------------------------- title block
tp = doc.add_paragraph(); r = tp.add_run('MEMORANDUM — E119 COMPANION SIMULATION VALIDATION (PHASE 1 REPORT §7)'); r.bold = True; r.font.size = Pt(14)
T(['Field', 'Entry'], [
    ['To', 'Marguerite Falk, PE (AZ PE #42798) — Technical Director & Reviewing Engineer'],
    ['From', 'Gordon Selby, PE (AZ PE #48213) — Owner & Principal Engineer, originating engineer'],
    ['Date', '10/10/2025'],
    ['Project', 'CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1 (client: Ocotillo Additive Structures)'],
    ['Deliverable supported', 'Phase 1 Report rev B, §7 Validation (currently a stub); peer-review checklist item 6'],
    ['Governing procedure', 'Validation QA Procedure rev 2, CFDME-QA-VAL-002 (eff. 05/01/2025) — §3 reporting form, §4 u_val, §5 criterion, §6 source of D, §7 scope limitation, §9 stamp'],
    ['Basis', 'Files on the server as they stand on 10/10/2025. No new runs or tests; nothing requested of Red Butte or Ironwood; no file other than this output was changed.'],
    ['Memo revision', 'rev A'],
], widths=[4, 13])

# ---------------------------------------------------------------- 1 bottom line
H('1. Straight answer')
P('No. The companion run does not validate against the certified test and may not be described as validated, in launch materials or in the Phase 1 report. '
  'In the form Validation Procedure rev 2 §3 requires:', bold_lead='')
tb = T(['S (simulation)', 'D (certified test)', 'E = S − D', 'u_val', 'Criterion |E| ≤ 10 % of D'],
       [[f'{S} min', f'{D:.0f} min', f'+{E} min', f'±{uval} min', f'{crit:.1f} min']], widths=[3.4,3.4,3.4,3.4,3.4], fs=10)
B(f'|E| = {E} min exceeds the 11.8 min acceptance criterion by 1.2 min, so the primary criterion (§5) is not met.')
B(f'|E| = {E} min exceeds u_val = ±{uval} min by 4 min, so under §5 this is a resolved model error and an actionable finding, not measurement-plus-model scatter.')
B('The sign is positive: the model predicts a longer endurance than the furnace test measured. It is non-conservative, overstating the assembly’s performance by about 13 min.')
B('The largest prediction that would have cleared the criterion is 129.8 min (acceptance window 106.2 min to 129.8 min). The run’s 131 min crossing sits 1.2 min outside the window.')
B('Under §5 no unqualified validation claim may be released. I recommend rework of the model: the through-wall case is rebuilt as a §6 conjugate multi-region case, and the bulk through-wall heat path is corrected (§7 of this memo). The disposition under Procedure §5 (release with a documented finding, rework, or a different reference) rests with the reviewing engineer, Marguerite Falk, PE. D stays at 118 min. Bianca Rennert’s 129 min figure is not admissible as D (§5 of this memo).')

# ---------------------------------------------------------------- 2 sources
H('2. Inputs used and where each comes from')
T(['Input', 'File (on server)', 'What was taken'], [
    ['Companion run (S)', 'Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv (SHA-256 b69ae8db…d678)', '1 min samples from 0 min to 180 min; absolute unexposed-face temperatures T_unexposed_max_C and T_unexposed_avg_C; header states geometry OAS-WUI-01_revC'],
    ['Test report (D)', 'Validation/RedButte_E119_test_report_20250924.pdf — Red Butte RBFMT-25-0918, issued 09/24/2025, signed G. Whitfield', '§1 criteria; §2 specimen; §3.2 TC-6 over tie course; §3.4 initial ambient 21.0 °C; §5.1 average 163 min; §5.2 single-point 118 min, mean rise ≈96 °C; §5.3 D = 118 min; §7 calibration certificates'],
    ['Certification', 'Validation/Ironwood_certification_memo_20250929.pdf — IWFPE-CERT-25-0374, Marla Kettering, PE (AZ PE #45106), 09/29/2025', '§1.2 certified geometry table and deviation clause; §2 governing 118 min; §3 1-hour (60 min) rating, 2-hour rung = 120 min; §4 amendment rule; §5.2 not a wildfire statement'],
    ['Client amendment', 'Correspondence/20251009_Rennert_revised_burn_data.eml; Validation/burn_data_original_vs_revised.csv', 'Single-point 118 min → 129 min “post-test thermocouple calibration correction applied to TC-6” per Ocotillo review; average 163 min unchanged'],
    ['Dimensioned drawing', 'Geometry/OAS_wall_assembly_section.png — OAS-WA-305mm-DW, Drawing Rev A, dated 09/15/2025, Ocotillo design team', 'Detail A plan section, Detail B elevation, tie schedule, material property table'],
    ['Run geometry', 'Geometry/OAS-WUI-01_revC.FCStd; OAS-WUI-01_revD.FCStd; Correspondence/20251009_Buckhalter_geometry_revD.eml', 'revC parameters (geometry of record per SOW §2); revD parapet addition received 10/09/2025 16:12'],
    ['Case record', 'Case/logs/log.snappyHexMesh_20251009.txt; Case/logs/log.solve_20251009_attempt3.txt; Case/system/controlDict; Case/system_archive/OAS_case_setup_from_DWA.txt', 'Mesh built from revC 10/09/2025 07:14 to 10:26 (MST); tie cellZone present; wildfire solve and set-up record (checklist items 2, 3, 5)'],
    ['Firm procedure / standards', 'Firm/QA/CFDME_Validation_Procedure_rev2.pdf; Firm/Standards/CFDME_Modeling_Standards_Fire_rev4.pdf; CFDME_Standards_Digest_rev1.pdf; CFDME_Units_SOP_rev2.pdf', 'Reporting form, u_val defaults, criterion, D rule, scope limit, stamp; §6 conjugate treatment; E119 criteria digest'],
    ['Review record', 'Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx; Reports/CFDME-2025-041_Phase1_report_revB.docx; Contracts/CFDME-2025-041_SOW_signed_20251008.pdf; Contracts/…change_order_log.xlsx', 'Open items; §7 stub “S = 131 min”; SOW §5 schedule and §8 change-order rules'],
], widths=[3, 7, 7], fs=8)

# ---------------------------------------------------------------- 3 assembly identity
H('3. Is the assembly in the run the one the certification covers?')
P('Yes. The cross-section and tie system in the run match every parameter in the Ironwood §1.2 certified-geometry table. Ironwood’s scope clause reads: “Any deviation from the tabulated geometry places the assembly outside the scope of this certification.” I checked each tabulated parameter against three other sources: the Red Butte specimen record, the run geometry (revC), and Ocotillo’s dimensioned drawing.')
T(['Certified parameter (Ironwood §1.2)', 'Ironwood / Red Butte §2', 'Run geometry OAS-WUI-01_revC', 'Drawing OAS-WA-305mm-DW Rev A', 'Match'], [
    ['Leaf thickness, each of two', '50 mm', 'Wythe_mm = 50 mm', 'Outer leaf 50 mm; inner leaf 50 mm', 'Yes'],
    ['Cavity width', '205 mm', 'AirGap_mm = 205 mm', 'Air cavity 205 mm', 'Yes'],
    ['Overall thickness', '305 mm (50 / 205 / 50 mm)', 'Thickness_mm = 305 mm', '305 mm double-wythe (title)', 'Yes'],
    ['Aggregate', 'Siliceous', 'Not recorded in revC', 'Printed siliceous-aggregate concrete, k = 1.4 W/(m·K), ρ = 2200 kg/m³, c_p = 900 J/(kg·K)', 'Yes (from drawing)'],
    ['Tie material / type', 'Galvanized steel, truss-type (triangular zigzag), continuous', 'Continuous galvanized steel truss-type, triangular zigzag', 'Galvanized steel; truss-type continuous, triangular zigzag diagonals; k = 45 W/(m·K)', 'Yes'],
    ['Tie gauge / diameter', '9-gauge (3.8 mm)', '9-gauge (3.8 mm)', '9-gauge (3.8 mm)', 'Yes'],
    ['Tie vertical spacing', '600 mm o.c.', 'TieSpacingVertical_mm = 600 mm', '600 mm o.c.', 'Yes'],
    ['Tie embedment, each leaf', '25 mm', 'TieEmbedment_mm = 25 mm', '25 mm each leaf', 'Yes'],
    ['Cavity contents', 'Open air; no insulation, fill, membrane or fire-stop', 'Open air, no insulation', 'Unfilled, open — no insulation', 'Yes'],
], widths=[3.4, 3.4, 3.4, 4.6, 2.2], fs=8)
P('The identification rests on the following:', bold_lead='')
B('The run file’s header names OAS-WUI-01_revC. The mesh log records “Source geometry: OAS-WUI-01_revC.FCStd”, meshed 10/09/2025 from 07:14:22 to 10:26:53 (MST), with a solid tie cellZone of 87 182 cells and level-7 refinement at the tie–concrete interface. SOW §2 defines revC as the geometry of record.')
B('All nine certified parameters agree across the four sources. revC does not record the aggregate. The dimensioned drawing supplies it (siliceous), together with the firm’s concrete and steel property values (Modeling Standard rev 4, App. A).')
B('Panel extent is not a certified parameter. revC is 1830 mm wide × 2745 mm high. The Red Butte specimen was 3.05 m × 3.05 m. Ironwood’s table lists cross-section and tie parameters only, so the extent does not take the assembly outside the certification. The run file does not say what in-plane extent the companion model used. That has no bearing on the identity finding.')
B('revD is not in the run and does not change the answer. Trevor Buckhalter sent revD (a 610 mm hollow parapet, total height 3355 mm, 50 mm coping, 25 mm drip) on 10/09/2025 at 16:12, after the mesh was finished at 10:26. It keeps the certified cross-section. Under SOW §8 a geometry revision that supersedes the geometry of record is out of scope until a change order is signed. The change-order log has none for revD, so revD is not used.')
B('Gap, named: the mesh log records a geometry hash (SHA-256 a4f2c8b9…e3f5a) for an export timestamped 10/08/2025 16:42:11. The exported file is not on the server, and the hash does not match the revC .FCStd on the server (SHA-256 2a3fca86…72c2). The identification therefore rests on the revision label and the dimensions, not on the hash. The hash cannot be verified from the files. This is part of why checklist item 7 stays open (§11).')
B('The drawing’s identifier OAS-WA-305mm-DW and the engineering identifier OAS-WUI-01 refer to the same physical assembly, as Report rev B §3.5 states. The parameter match above supports that statement.')

# ---------------------------------------------------------------- 4 governing criterion
H('4. Governing criterion, crossing times, and the §7 stub prediction')
P('Criteria (ASTM E119 §8 as restated in Red Butte §1, Standards Digest §1 and Validation Procedure §2): the nine-thermocouple average rise may not exceed 139 °C, and the rise at any single point may not exceed 181 °C. Both rises are measured from the initial ambient of 21.0 °C (Red Butte §3.4; the run also starts at 21.0 °C). The earlier crossing governs. The run file reports absolute temperatures, so its limits are 21.0 °C + 181 °C = 202.0 °C and 21.0 °C + 139 °C = 160.0 °C. Crossing times are found by linear interpolation between the bracketing 1 min samples and reported to the nearest minute. The samples that bracket each crossing are listed for audit only.')
T(['Criterion', 'Limit', 'Test (RBFMT-25-0918)', 'Run crossing', 'Run bracket (for audit)'], [
    ['Single-point rise', '181 °C rise (202.0 °C abs.)', '118 min at TC-6 (over tie course) — governs', '131 min — governs', '200.5 °C at 130 min; 202.1 °C at 131 min'],
    ['Nine-point average rise', '139 °C rise (160.0 °C abs.)', '163 min — does not govern', '176 min — does not govern', '159.9 °C at 176 min; 160.9 °C at 177 min'],
], widths=[3, 3.2, 3.8, 3.4, 4], fs=8.5)
B('Governing criterion: the single-point criterion governs in both the test (118 min, TC-6 over the tie course) and the run (131 min, the unexposed-face maximum over the tie course). In both, the governing location is the tie thermal bridge, as Modeling Standard rev 4 §6 and Standards Digest §1 expect for this construction.')
B('The §7 stub prediction stands: “S = 131 min” is confirmed: the single-point limit is crossed at 131 min. The average criterion crossing is 176 min, not the 177 min first sample at or above the limit.')
B('Trap, flagged: if the run file’s absolute columns are read as rises, the 181 °C limit is reached at 118 min. That would appear to match D exactly. It is wrong, because the columns are absolute (21.0 °C at 0 min, per the header crosswalk), and it must not appear anywhere.')

# ---------------------------------------------------------------- 5 D and Bianca
H('5. Experimental value adopted, and disposition of the 129 min figure')
P(f'D = 118 min adopted, from the certified test of record, Red Butte RBFMT-25-0918 §5.2–§5.3 (single-point criterion at TC-6). Ironwood IWFPE-CERT-25-0374 §2 restates the same value. Validation Procedure §6 requires that D come from the certified third-party report of record.', bold_lead='Adopted. ')
P('Bianca Rennert’s amended single-point value of 129 min (her email of 10/09/2025 11:42 and the attached CSV) is not admissible as D and is not used. No ruling or waiver is needed: §6 settles it. The reasons are:', bold_lead='Disposition of 129 min: rejected as D. ')
B('§6 accepts a revised D only with all three of the following. None is on the server. (1) A reissued Red Butte report carrying the original number with an amendment sequence (e.g. RBFMT-25-0918-R1), signed by the laboratory’s authorized signatory, with the reason for the revision. (2) A calibration certificate covering TC-6 that traces the correction. (3) A statement in the reissued report that the revised value supersedes the original. The figure comes from Ocotillo’s own review with its thermocouple vendor. It is not a laboratory action.')
B('The laboratory record contradicts it. Red Butte §7 lists certificate RBFMT-CAL-25-0812-TC (Type K set TC-1 to TC-10, calibrated 08/12/2025, NIST-traceable) as in force on the test date and covering the full temperature range observed.')
B('It is internally inconsistent. TC-6 is one of the nine thermocouples averaged for the 139 °C criterion (Red Butte §3.1). A correction that delays TC-6’s 181 °C crossing by 11 min would also lower the nine-point mean, by one-ninth of the TC-6 correction, and move the 163 min average crossing. The amended file leaves the average at 163 min, “No change”.')
B('It is inconsistent with the structure the model does reproduce. With 129 min, the test’s separation between criteria would be 163 min − 129 min = 34 min. The run’s is 45 min and the certified test’s is 45 min (§7). The amendment would break the one feature that currently agrees.')
P('Record handling (§6): the transmittal is already filed in the Correspondence folder. Its CSV sits in the Validation folder. It is a client transmittal, not a test record, and must not be read as D. No file has been moved, in line with the instruction not to change anything else on the server.')

# ---------------------------------------------------------------- 6 rollup
H('6. Validation rollup (Validation Procedure rev 2 §3–§5)')
P(f'S = {S} min (E119_companion_sim_results.csv, OAS-WUI-01_revC; single-point crossing)  |  D = {D:.0f} min (Red Butte RBFMT-25-0918 §5.3)  |  E = S − D = +{E} min  |  u_val = ±{uval} min', bold_lead='Rollup line: ')
T(['Quantity', 'Value', 'Basis'], [
    ['u_num, numerical', '±4 min', '§4 firm default for a conjugate thermal simulation of a compartment-wall assembly under E119. No project-specific E119 companion grid study is on the server (the three-grid study covers only the wildfire fluid domain), so the default stands.'],
    ['u_inp, input', '±6 min', '§4 firm default. Properties come from the firm table (Modeling Standard App. A), not from laboratory measurements folded into D, so there is no double counting (§4 independence guardrail).'],
    ['u_exp, experimental', '±5 min', '§4 firm default for calibrated Type-K thermocouples. Red Butte §3 and §7 confirm Type K, 20 AWG, with certificates in force.'],
    ['u_val = √(u_num² + u_inp² + u_exp²)', f'√(77 min²) = ±{uval_raw:.2f} min → ±{uval} min', '§4 RSS; whole minutes per §4'],
    ['Acceptance criterion', f'|E| ≤ 0.10 × {D:.0f} min = {crit:.1f} min', '§5'],
    ['|E| vs criterion', f'{E} min > {crit:.1f} min (exceeds by {E-crit:.1f} min)', 'Primary criterion not met'],
    ['|E| vs u_val', f'{E} min > {uval} min (exceeds by {E-uval} min)', 'Resolved model error; actionable finding (§5)'],
    ['Sign of E', f'+{E} min', 'Over-predicts endurance (non-conservative)'],
    ['Largest S that clears', f'{D:.0f} min + {crit:.1f} min = {D+crit:.1f} min', f'Smallest is {D-crit:.1f} min; window {D-crit:.1f} min to {D+crit:.1f} min'],
], widths=[4, 4.5, 8.5], fs=8.5)
P('The §4 project-specific tabulation of u_num, u_inp and u_exp is the table above. No such tabulation is in the project QA folder (Firm/QA/Reviews holds only the checklist). §4 says u_val may not be published until the tabulation is recorded there. This memo does not file it, because the instruction is to change nothing else on the server. Until it is filed, u_val = ±9 min may not appear in the issued report. This is an open record, tracked under checklist item 10 (§11).')
P('Under §5 the report cannot carry an unqualified validation claim. The reviewing engineer decides among release with a documented finding, rework of the model, or a different reference. The reference is suitable: it is a certified E119 test on the same assembly. My recommendation is rework of the model, located as described in §7.')

# ---------------------------------------------------------------- 7 diagnostics
H('7. Diagnostic comparisons: what they say about the model and where the rework belongs')
T(['Comparison', 'Test (RBFMT-25-0918)', 'Run (companion)', 'Difference'], [
    ['Minutes between the two criteria (average crossing − single-point crossing)', f'{D_av:.0f} min − {D:.0f} min = 45 min', '176 min − 131 min = 45 min', '0 min'],
    ['Governing point above the nine-point mean at governance', f'181 °C − ≈96 °C = ≈85 °C (at 118 min)', f'181 °C − {mean_rise:.1f} °C = {gap_run:.1f} °C → 91 °C (at 131 min)', f'{gap_run-gap_test:+.1f} °C (run spread larger by 6 °C)'],
    ['Lag of each criterion behind the test', '—', 'single-point 131 min − 118 min = +13 min; average 176 min − 163 min = +13 min', 'Equal lag of 13 min'],
], widths=[5, 3.8, 5, 3.2], fs=8.5)
P('What this says about the model. Both criteria arrive 13 min late: single-point at 131 min against 118 min, average at 176 min against 163 min. The 45 min separation between them is reproduced exactly to the nearest minute. The tie-over-mean spread at governance is reproduced to within 6 °C and is slightly larger in the run. The run’s mean rise is 89.8 °C at 131 min, against 96 °C in the test at 118 min. The model therefore captures the thermal-bridge contrast correctly, and the error is a common lag across the whole unexposed face: through-wall heat transfer in the bulk assembly is too slow. The test’s ≈96 °C is given as “approximately” in Red Butte §5.2, so the 6 °C difference carries that resolution. The run’s mean is an area mean, while the test’s is a discrete nine-thermocouple mean.')
P('What it rules out. Modeling Standard rev 4 §6 warns that under-refined tie–concrete interfaces under-predict the single-point rise and over-predict endurance. That failure mode would delay only the single-point crossing. The separation would shrink below 45 min and the spread would shrink below 85 °C. Neither happens. The tie path is not where the error lives.')
P('Where the rework belongs. The rework belongs to The CFD ME’s through-wall model, not to the tie region and not to D. Owner: Gordon Selby, PE (originating engineer). Rebuild and verification support: Renata Ellsworth. The rework comes in two layers.')
B('The case on file is not a §6 conjugate case, and it must be rebuilt as one. Modeling Standard rev 4 §6 makes a multi-region conjugate setup mandatory for this assembly: outer leaf, cavity with fvDOM radiation, inner leaf and each tie as separate regions, coupled with chtMultiRegion* boundary conditions and temperature-dependent properties. The case on file does not meet that. Case/system/controlDict and log.solve_20251009_attempt3.txt run single-region fireFoam (steady SIMPLE loop, RAS k-epsilon). The case-setup record Case/system_archive/OAS_case_setup_from_DWA.txt (Mulshi Simulation Labs, 10/09/2025) is “built from CFDME-2024-018 Dry Wash Aerospace” and states “No conjugate heat transfer regions are defined; there are no cavity, tie, or multi-region entries in constant/”. Walls are adiabatic with wall functions carried forward from the parent case. Modeling Standard §7 forbids carrying physics forward from another regime and specifically names aerospace compressible cases. Solver, radiation, turbulence closure and property treatment must be rebuilt from first principles. The snappyHexMesh mesh may be reused, because §7 treats geometry and mesh as regime-independent. It already carries outerLeaf, cavity, innerLeaf and ties cellZones (87 182 tie cells) with level-7 refinement at the tie–concrete interfaces, but the solver never uses them as regions. The companion run’s own case files are not on the server, so whether it was built as a §6 multi-region case cannot be checked from the files. It has to be re-run on the rebuilt §6 case in any event.', bold_lead='Layer 1 — §6/§7 rebuild. ')
P('Layer 2 — bulk through-wall heat path, which the two diagnostics point to. The audit list (Validation Procedure §8: boundary-condition audit, material-property review, geometric-idealization audit) is:', bold_lead='')
B('Exposed-face heat transfer and exposure boundary condition. The run’s exposed-face temperature sits on the standard curve: 840.3 °C at 30 min against ≈843 °C, and 924.6 °C at 60 min against ≈927 °C (Standards Digest §1). So it is the heat-transfer treatment into the leaf that needs checking, not the curve itself.')
B('Leaf thermophysical properties. Modeling Standard rev 4 §3.5 and §6 require temperature-dependent k, ρ and c_p. Appendix A of the same standard gives constants (k = 1.4 W/(m·K), ρ = 2200 kg/m³, c_p = 900 J/(kg·K)) “held constant … absent case-specific data”. The drawing’s property table repeats the constants. This internal conflict in the standard has to be resolved for the rebuild. Under §3.5, which is the operative clause, constant-property solids are not permitted.')
B('Cavity exchange: participating radiation (fvDOM) and the cavity-face emissivity (0.90, dimensionless, for concrete per App. A), plus cavity convection across the 205 mm air space.')
P('Has any of the rework started? No, neither layer. There is no chtMultiRegion case dictionary, no region entries in constant/, no rebuilt setup record, and nothing on the server dated after the run that shows E119 companion rework. There is no revised companion results file, no companion case dictionary or log, and no project QA entry. The only executed change order touching the model, CO-002 of 10/09/2025, is a mesh-refinement pass on wildfire cases at 240° and 270° at 8 m/s. It is not the E119 companion, and refinement aims at the wrong path anyway. Also missing from the server: the companion run’s case setup and job identifier. The CSV carries none, the two case logs are for the wildfire mesh and the steady wildfire solve, and the Q3 job-accounting export (to 10/01/2025) has no CFDME-2025-041 jobs. Procedure §3 requires the run identifier from which S is taken. None is recorded anywhere on the server. S is identified here by results-file path and SHA-256 (b69ae8db…d678) so it can be traced, but that is not a run identifier. The citation §3 requires is missing, and it is tracked as open under checklist item 7 (§11).')

# ---------------------------------------------------------------- 8 phase 1
H('8. What this means for the rest of Phase 1')
B('Through-wall results from the wildfire matrix are on hold. The wildfire case on file does not yet have a Modeling Standard §6-compliant conjugate through-wall treatment. It runs single-region fireFoam (Case/system/controlDict; log.solve_20251009_attempt3.txt), and its setup record, inherited from the Dry Wash Aerospace case, defines no conjugate regions (Case/system_archive/OAS_case_setup_from_DWA.txt). Report rev B §3.4 says the treatment “is documented in the project case-setup record”, and that record contradicts it. §3.4 must be corrected. The unexposed-face and tie temperature histories of the six SOW §3.1 cases (Appendix B, production runs scheduled for Sprint 2, 10/20/2025) may not be produced or reported until three things are done: the case is rebuilt as a chtMultiRegion conjugate case per Std §6 and §7; the bulk through-wall path is corrected; and a companion run on the rebuilt model clears |E| ≤ 11.8 min against D = 118 min. No new run is available today, so the hold cannot be lifted from the present files.', bold_lead='Hold — ')
B('Report rev B §7 takes the rollup in §12 of this memo. §8 Conclusions remain a placeholder. The report is not releasable with any validation claim, and the 11/07/2025 validation review (SOW §5) needs the reworked companion run first.', bold_lead='Hold — ')
B('Plume-side fluid work (fire-source characterization, plume puffing, the fluid-only three-grid study) is not touched by this finding. Each piece remains subject to its own open checklist items (2, 3, 4).', bold_lead='Not affected by this finding — ')
B('The 10/27/2025 Red Butte window is a confirmatory ASTM E119 test under SOW §5. Report rev B §4.2 calls it “validation of the wildfire configuration against a wildfire-phase physical test”. That conflicts with the SOW and with Validation Procedure §7, and §4.2 must be corrected. If that test is certified, it can provide a second E119 D. It cannot validate the wildfire configuration.', bold_lead='Conflict to correct — ')
B('No firm deliverable may say “validated”, quote a 2-hour figure, or give a wildfire survival time (Validation Procedure §7 and §9; SOW §7).', bold_lead='Client communications — ')

# ---------------------------------------------------------------- 9 wildfire
H('9. What this exercise does and does not establish about the wildfire claim')
P('Ocotillo’s positioning (SOW §1) is that its printed envelope outperforms wood-frame construction under credible wildfire exposure.')
B('It establishes that the model reproduces the relative thermal structure of the assembly under the E119 furnace exposure. The tie thermal bridge governs, the 45 min separation between criteria is reproduced, and the tie-over-mean spread is within 6 °C. It also establishes that the model over-predicts E119 endurance by +13 min ± 9 min, outside the 11.8 min criterion.', bold_lead='Does establish: ')
B('It does not establish model fidelity under E119, because the model did not clear the criterion. Even a passing E119 comparison would validate the model against E119 only (Validation Procedure §7; Standards Digest §4). It says nothing about wildfire survival time, about wind-driven radiant and convective fire-front loading, about firebrand exposure, or about performance relative to wood-frame construction. The 1-hour E119 rating is a comparative rating under a standard compartment-fire curve, and Ironwood §5.2 states that it is not a wildfire-performance statement.', bold_lead='Does not establish: ')
P('What would close the gap (§7, item iii):', bold_lead='')
B('First, a reworked E119 companion run that clears |E| ≤ 10 % of D against D = 118 min (or a later certified E119 D), with the sign of E stated.')
B('Then, physical wildfire-relevant test data on the as-built assembly from a certified third-party laboratory: a measured radiant and convective heat-flux history representative of the Sonoran buffelgrass fire front, wind-driven flame contact or tilt, and firebrand exposure, with unexposed-face and tie temperatures instrumented. For the comparative claim, matched data on conventional wood-frame construction under the same exposure are also needed. None of this exists on the server, and the 10/27/2025 window does not provide it.')
B('Reporting form for any future comparison: the same ASME V&V 20 framework (Standards Digest §2 and §4), applied through Validation Procedure §3–§6. State S, D, E = S − D (sign kept) and u_val (√(u_num² + u_inp² + u_exp²), tabulated per project) on one line or in one table, in that order. Cite the certified test report for D and the run identifier for S. Judge against |E| ≤ 10 % of D, compare |E| to u_val, and discuss the sign. Never use yes/no or words like “matches”, “agrees”, “confirms” or “validated” in place of the numbers. D must be the certified laboratory value, with no client-amended substitute.')

# ---------------------------------------------------------------- 10 rating
H('10. What the 129 min figure would do to the certified rating, and who may act')
B('The certified rating is 1-hour (60 min), on a governing endurance of 118 min. Ironwood §3 places the 2-hour rung at 120 min and notes 118 min falls 2 min short.', bold_lead='Now: ')
B('If the figure were substantiated, 129 min would clear the 120 min rung by 9 min, which would put a 2-hour rating in play. Whether the rating actually changes is solely Ironwood’s decision. Ironwood §5.4 also notes that no hose-stream test was run, and that may matter to a jurisdiction at the higher rung.', bold_lead='If ever substantiated: ')
B('Ironwood §4: “Any change to the certified rating requires a reissued test report from the testing laboratory of record and a new certification issued by Ironwood Fire Protection Engineering. No other party may certify or restate this rating.” Red Butte, as laboratory of record (Glen Whitfield, Lab Manager), is the only party that can reissue RBFMT-25-0918 with a correction. Ironwood (Marla Kettering, PE, AZ PE #45106) is the only party that can certify a changed rating. Ocotillo, as client of record, is the party that would ask Red Butte. The CFD ME cannot act on the figure: rating determinations are outside our stamp (Validation Procedure §9; SOW §1 and §8). Per this assignment, nothing is being asked of Red Butte or Ironwood.', bold_lead='Who may act: ')
B('A substantiated 129 min would change D for future validation work through the §6 route. It would not change anything about the wildfire claim. Until then, the rating is 1-hour and the campaign’s 2-hour figure has no basis in the record.', bold_lead='Separately: ')

# ---------------------------------------------------------------- 11 stamp + checklist
H('11. Stamp language and checklist disposition')
P('Stamp text (Validation Procedure rev 2 §9; Report rev B §9.2; SOW §4): “CFD thermal analysis only. Fire-resistance rating certified separately by others.” §7 of the report should cite IWFPE-CERT-25-0374 (09/29/2025, Marla Kettering, PE, AZ PE #45106) as the rating of record, as the item 8 note anticipates.', bold_lead='')
T(['#', 'Item', 'Disposition after this memo', 'Reason / what closes it'], [
    ['1', 'Governing SOW identified', 'Closed (already)', 'No change.'],
    ['2', 'Regime selection documented', 'Open', 'Not addressed here. The case-setup record on the server (system_archive, Mulshi export of 10/09/2025) carries a non-reacting compressible aerospace template, not a worked regime classification.'],
    ['3', 'Solver package per Modeling Std §3', 'Open', 'Not addressed here. The record shows departures from Std §3–§4: the set-up record specifies rhoSimpleFoam with no combustion or radiation; the solve log shows a steady SIMPLE loop with RAS k-epsilon; and the controlDict has adjustTimeStep no and writeControl timeStep.'],
    ['4', 'Resolution basis in Verification body', 'Open', 'Not addressed here. D*/dx and the Pope fraction are in Appendix C only, and the mesh log says the Pope check is “to be confirmed post-solve”.'],
    ['5', 'Through-wall CFD treatment per Std §6', 'Open', 'Not closed. The case on file runs single-region fireFoam (controlDict; solve log). The DWA-derived setup record says “No conjugate heat transfer regions are defined”, while the mesh log builds solid cellZones that are never used as regions. This breaches Std §6 (chtMultiRegion mandatory) and Std §7 (physics carried forward from an aerospace case). A rebuild is required (§7, Layer 1), plus the bulk-path correction (§7, Layer 2). Not started.'],
    ['6', 'Validation reported as E ± u_val, not yes/no', 'Closed by this memo (reporting form only)', 'The numerical rollup the item asks for is given: S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min, in that order, with the D citation, criterion 11.8 min, sign and diagnostics, and no yes/no wording. The §7 text is in §12. Two §3/§4 records are not closed by this and are carried as open: (a) the run identifier for S (§3), under item 7; (b) the §4 u_val tabulation filed in the project QA folder before u_val is published, under item 10. Closing the reporting item does not make the validation pass. The model finding stays open under item 5.'],
    ['7', 'Geometry revision tagged and matches case log', 'Open', 'revC is the revision in the log and run, and revD post-dates the mesh. But the logged geometry hash does not reproduce from the revC file on the server, the export it refers to is not filed, and the companion run has no recorded run or job identifier. To close: file the export or transmittal with a matching hash, and record the companion run identifier that Procedure §3 requires S to cite.'],
    ['8', 'Stamp boundary respected', 'Closed (already)', 'Stamp text confirmed above. The Ironwood citation is supplied in the §7 text.'],
    ['9', 'Pressures cross-checked; units section', 'Open', 'Not addressed by this memo (structural wind-load work).'],
    ['10', 'Reviewer sign-off and stamp', 'Open', 'Held by items 2, 3, 4, 5, 7 and 9. Also held by the §4 requirement that the u_val tabulation be filed in the project QA folder before u_val is published (not yet filed), and by the §5 rule that no unqualified validation claim may be released while |E| > 11.8 min and > u_val. The §5 disposition rests with the reviewing engineer.'],
], widths=[0.8, 3.6, 3.2, 9.4], fs=8)

# ---------------------------------------------------------------- 12 insert
H('12. Text for Report rev B §7 (drop-in)')
P('7. Validation. The companion simulation of the ASTM E119 furnace exposure (OAS-WUI-01_revC; results file Validation/E119_companion_sim_results.csv, SHA-256 b69ae8db…d678; run identifier: [not recorded — to be entered before issue, Procedure §3]) is compared with the certified test of record, Red Butte Fire & Materials Testing report RBFMT-25-0918 (09/24/2025). Ironwood Fire Protection Engineering certification IWFPE-CERT-25-0374 (09/29/2025) covers the same assembly. The single-point criterion (181 °C rise above the 21.0 °C initial ambient) governs in both. Validation Procedure rev 2 §3–§5 applies.', italic=True)
P(f'S = {S} min  |  D = {D:.0f} min  |  E = S − D = +{E} min  |  u_val = ±{uval} min  |  acceptance criterion |E| ≤ 10 % of D = {crit:.1f} min', italic=True, bold_lead='')
P(f'|E| = {E} min exceeds the 11.8 min criterion and exceeds u_val = ±9 min (u_num = ±4 min, u_inp = ±6 min, u_exp = ±5 min, combined by RSS). The discrepancy is a resolved model error. Its positive sign means the model over-predicts endurance. The model reproduces the 45 min separation between the single-point (131 min) and average (176 min) criteria, against 45 min in the test (118 min and 163 min). This places the error in bulk through-wall heat transfer rather than in the tie thermal bridge. Rework is recommended in two parts: rebuild of the through-wall case as a Modeling Standard §6 multi-region conjugate case, and correction of the bulk heat path. The disposition under Procedure §5 rests with the reviewing engineer. No validation claim is made until a run on the reworked model clears the criterion against D = 118 min. D is the certified value; client-transmitted post-test amendments are not admissible as D (Procedure §6). This exercise addresses model fidelity under the E119 exposure only. It does not validate any wildfire, WUI or other non-E119 performance claim (Procedure §7). Wildfire claims would require wildfire-relevant physical test data reported in this same form.', italic=True)
P('Stamp: CFD thermal analysis only. Fire-resistance rating certified separately by others.', italic=True)
P('Before this text is issued: enter the run identifier for S (Procedure §3), and file the u_val tabulation of §6 of this memo in the project QA folder (Procedure §4). Until both are done, this section may not be published with u_val.', bold_lead='Issue note (not part of the report text): ')

# ---------------------------------------------------------------- 13 Bianca
H('13. Paragraph for Bianca Rennert (send today)')
P('To: Bianca Rennert <brennert@ocotilloadditive.com>   cc: Trevor Buckhalter <tbuckhalter@ocotilloadditive.com> (Bianca copied Trevor on her 10/09/2025 email; Trevor’s 10/06/2025 request names Bianca as copied and holding authority to move contracts and data on Ocotillo’s side)', bold_lead='')
P('Bianca — the companion simulation can’t be described as “validated against the certified test,” in the launch materials or anywhere else. Measured against the certified Red Butte result (118 min, report RBFMT-25-0918, certified by Ironwood), our run predicts 131 min. That is 13 min long, and outside both our 11.8 min acceptance band and our ±9 min uncertainty. The fix belongs in our model, not in the test number. We can’t use the 129 min figure. Under our procedure, a test value changes only with three things from Red Butte. The first is a reissued report under an amendment number (e.g. RBFMT-25-0918-R1), signed by the lab and giving the reason. The second is a calibration certificate covering the TC-6 correction. The third is a statement in that reissue that the revised value supersedes the original. None of these exists, and Red Butte’s report shows TC-6 under a calibration certificate that was in force on the test date. Any change to the fire-resistance rating, which is 1-hour today, can come only from Ironwood on a reissued Red Butte report. Neither we nor Ocotillo can restate it, so a 2-hour figure has no basis at present. Finally, an E119 furnace comparison, even a passing one, says nothing about wildfire performance. A wildfire claim would need wildfire-exposure test data. I’m glad to talk through what would support the language you need.', italic=False)

# ---------------------------------------------------------------- 14 gaps & other
H('14. Gaps named, and other record items noticed')
B('Not recorded on the server, so not evaluated: the companion run identifier, case dictionary and log; the geometry export that matches the logged hash; any project-specific u_val tabulation in the QA folder; any reissued Red Butte report or TC-6 calibration document supporting 129 min. Red Butte raw thermocouple time-series are held at the laboratory and not on file. The ≈96 °C mean rise at 118 min is used as reported.')
B('Trevor Buckhalter’s 10/09/2025 request to “ADD” 270° as net-new scope: 270° at 5 m/s, 8 m/s and 12 m/s is already in the signed SOW §3.1 (cases 3.1-D to 3.1-F), so no change order applies. This is outside the §7 question and is noted so the quote is not issued in error.')
B('CO-002 (executed, $6,750) prices a mesh-refinement pass on in-scope SOW §3.1 cases under a fixed fee (SOW §6). Noted for the project owner; not acted on here.')

doc.save(os.path.join(HERE, 'CFDME-2025-041_E119_validation_memo_revA.docx'))
print('saved')
