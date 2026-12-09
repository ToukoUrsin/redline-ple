import json, subprocess, math
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---- numbers come from the calculation script (kept alongside) ----
out = subprocess.run(['python3', '/app/files/output/e119_validation_calc.py'], capture_output=True, text=True).stdout
R = json.loads(out)
sp, av = R['single_point_cross_min'], R['average_cross_min']
assert round(sp) == 131 and round(av) == 176
S, D = 131, 118
E = S - D
crit = 0.10 * D
uval = math.sqrt(77)
assert abs(crit - 11.8) < 1e-9 and abs(uval - 8.775) < 1e-3

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2.0)
    hp = s.header.paragraphs[0]
    hp.text = 'THE CFD ME  |  Tucson, Arizona  |  AZ PE #48213  |  CFDME-2025-041  |  Validation memo rev A'
    hp.runs[0].font.size = Pt(8)
    fp = s.footer.paragraphs[0]
    fp.text = ('CFD thermal analysis only. Fire-resistance rating certified separately by others.  |  '
               'Internal review record: not for client distribution except the paragraph in Section 14')
    fp.runs[0].font.size = Pt(8)

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); tcPr.append(sh)

def H(text, lvl=1):
    h = doc.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def P(text='', bold=False, italic=False, size=None, after=4):
    p = doc.add_paragraph()
    # simple **bold** markup
    parts = text.split('**')
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(after)
    return p

def B(text, style='List Bullet'):
    p = doc.add_paragraph(style=style)
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part: r = p.add_run(part); r.bold = (i % 2 == 1)
    p.paragraph_format.space_after = Pt(2)
    return p

def T(rows, widths=None, header=True, size=9):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            parts = str(val).split('**')
            p = c.paragraphs[0]
            for k, part in enumerate(parts):
                if part:
                    r = p.add_run(part); r.font.size = Pt(size); r.bold = (header and i == 0) or (k % 2 == 1)
            if header and i == 0: shade(c, 'D9E2F3')
            if widths: c.width = Cm(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------------- Title block ----------------
p = doc.add_paragraph(); r = p.add_run('MEMORANDUM: VALIDATION OF THE ASTM E119 COMPANION SIMULATION'); r.bold = True; r.font.size = Pt(14)
p = doc.add_paragraph(); r = p.add_run('Phase 1 report, Section 7 (Validation): CFDME-2025-041 Ocotillo WUI Wildfire, Phase 1'); r.font.size = Pt(11)
T([
    ['Field', 'Entry'],
    ['To', 'Marguerite Falk, PE, Technical Director & Reviewing Engineer (AZ PE #42798)'],
    ['From', 'Gordon Selby, PE, Owner & Principal Engineer (AZ PE #48213)'],
    ['Date', '10/10/2025'],
    ['Project / deliverable', 'CFDME-2025-041 / Phase 1 Report rev B, Section 7 (stub: "Companion simulation predicts S = 131 min for the ASTM E119 exposure; validation memo forthcoming.")'],
    ['Governing procedure', 'CFDME-QA-VAL-002, Validation QA Procedure rev 2 (eff. 05/01/2025), Sections 3 to 7 and 9; Modeling Standard Fire rev 4 Sections 3.6, 6 and 7; Units SOP rev 2'],
    ['Basis', 'Files on the server as of 10/10/2025 only. No new runs or tests. Nothing has been requested of Red Butte or Ironwood, and no other file on the server has been changed.'],
], widths=[4, 13])

# ---------------- 1. Answer ----------------
H('1. Straight answer')
P('**The E119 companion simulation did not validate.** Reported in the form required by Validation Procedure rev 2 Section 3 (S, D, E, u_val, in that order):')
p = P(f'**S = 131 min  |  D = 118 min  |  E = S − D = +13 min  |  u_val = ±9 min (±8.77 min before rounding)**', size=11.5)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
P('S comes from the companion run as it stands (Validation/E119_companion_sim_results.csv, header geometry OAS-WUI-01_revC). No run identifier is recorded in the file; see Section 12. D comes from Red Butte report RBFMT-25-0918, Sections 5.2 and 5.3, as certified in Ironwood IWFPE-CERT-25-0374, Section 2.')
B('Acceptance criterion (Section 5): |E| ≤ 10 % of D = 0.10 × 118 min = 11.8 min. |E| = 13 min **exceeds the criterion by 1.2 min**.')
B('Secondary test (Section 5): |E| = 13 min **exceeds u_val = ±9 min by 4 min**. Under Section 5 the discrepancy is therefore a resolved model error and an actionable finding. It is not scatter.')
B('Sign: E is positive, so the run **over-predicts fire endurance by 13 min**. The bias is non-conservative: at a given time the model shows the unexposed face cooler than the specimen was.')
B('Section 5 consequence: §7 cannot carry an unqualified validation claim. The words "validated", "matches", "agrees" and "confirms" are inadmissible under Section 3. My recommendation is model rework (Section 8), not release with a finding, because the bias is non-conservative and feeds the wildfire matrix. Under Section 5 that choice belongs to you as reviewing engineer.')
B('The stub prediction **S = 131 min stands**. It is correct as a reading of the run file, and it is the number that fails the criterion.')

# ---------------- 2. Sources ----------------
H('2. Inputs used and their standing')
T([
    ['Input', 'File (server path under /Projects/CFDME-2025-041_Ocotillo_WUI unless noted)', 'Use in this memo'],
    ['Companion run, as it stands', 'Validation/E119_companion_sim_results.csv (0 min to 180 min at 1 min steps; header names OAS-WUI-01_revC)', 'Source of S and of the run-side comparisons'],
    ['Test report of record', 'Validation/RedButte_E119_test_report_20250924.pdf: RBFMT-25-0918, test 09/24/2025, signed by Glen Whitfield, Lab Manager', 'Source of D, criteria, 21.0 °C ambient, 163 min average crossing, ≈96 °C mean rise at 118 min'],
    ['Certification of record', 'Validation/Ironwood_certification_memo_20250929.pdf: IWFPE-CERT-25-0374, 09/29/2025, Marla Kettering, PE (AZ PE #45106)', 'Certified geometry (§1.2), governing result (§2), rating (§3), amendment rule (§4), wildfire limitation (§5.2)'],
    ['Client-amended figures', 'Validation/burn_data_original_vs_revised.csv and Correspondence/20251009_Rennert_revised_burn_data.eml (Bianca Rennert, 10/09/2025 11:42)', 'Considered and rejected as D (Section 5)'],
    ['Dimensioned assembly drawing', 'Geometry/OAS_wall_assembly_section.png: "Printed wall assembly section, 305 mm double-wythe cavity system", Assembly ID OAS-WA-305mm-DW, drawing rev A, dated 09/15/2025, dimensions in mm (read visually; the image has no text layer)', 'Assembly-identity check (Section 3)'],
    ['Geometry of record', 'Geometry/OAS-WUI-01_revC.FCStd (and revD.FCStd, received 10/09/2025 16:12)', 'Assembly-identity check; revD effect'],
    ['Firm procedure', '/Firm/QA/CFDME_Validation_Procedure_rev2.pdf; /Firm/Standards/CFDME_Modeling_Standards_Fire_rev4.pdf; /Firm/Standards/CFDME_Units_SOP_rev2.pdf', 'Reporting form, criterion, u_val, D rule, scope, stamp'],
    ['Project record', 'Contracts/SOW (10/08/2025); change-order log; Ops budget tracker; Case/ logs and system_archive; Reports/Phase1 rev B; /Firm/QA/Reviews checklist', 'Rework status, Phase 1 impact, checklist'],
], widths=[3.2, 8.3, 5.5], size=8.5)

# ---------------- 3. Assembly identity ----------------
H('3. Is the assembly in the run the one the certification covers?')
P('**Yes, on every parameter Ironwood tabulates.** The only record tying the companion run to a geometry revision is the header of the run file itself (E119_companion_sim_results.csv names OAS-WUI-01_revC). The snappyHexMesh log (job borrego/41287, 07:14:22 on 10/09/2025) is the wildfire-matrix site mesh, with a 120 m × 120 m × 40 m domain, a plume refinement box and dx sized against D* = 3.76 m. It is not the companion run\'s mesh. It shows only that revC was the geometry of record on 10/09/2025. RevC, the drawing and the tested specimen agree on every parameter in Ironwood §1.2, and Ironwood states that "any deviation from the tabulated geometry places the assembly outside the scope". The comparison is:')
T([
    ['Parameter', 'Ironwood §1.2 (certified) / Red Butte §2 (tested)', 'OAS-WUI-01_revC.FCStd (run)', 'Drawing OAS-WA-305mm-DW rev A', 'Agreement'],
    ['Leaf thickness', '50 mm each of two', 'Wythe_mm = 50 mm', 'Outer leaf 50 mm, inner leaf 50 mm', 'Yes'],
    ['Cavity', '205 mm open air, no fill / membrane / fire-stop', 'AirGap_mm = 205 mm, "open, no insulation"', 'Air cavity 205 mm (unfilled, open, no insulation)', 'Yes'],
    ['Overall thickness', '305 mm (50 mm / 205 mm / 50 mm)', 'Thickness_mm = 305 mm', '305 mm', 'Yes'],
    ['Aggregate', 'Siliceous', 'Not stated in the model', 'Material table: concrete (siliceous aggregate), k = 1.4 W/(m·K), ρ = 2200 kg/m³, c_p = 900 J/(kg·K)', 'Yes (drawing)'],
    ['Tie type / material', 'Galvanized steel, truss-type triangular zigzag, continuous', 'Continuous galvanized truss-type, triangular zigzag', 'Truss-type continuous, triangular zigzag diagonals, galvanized steel; k = 45 W/(m·K)', 'Yes'],
    ['Tie wire', '9-gauge (3.8 mm)', '9-gauge (3.8 mm)', '9-gauge (3.8 mm)', 'Yes'],
    ['Tie vertical spacing', '600 mm o.c.', 'TieSpacingVertical_mm = 600 mm', '600 mm o.c.', 'Yes'],
    ['Tie embedment', '25 mm each leaf', 'TieEmbedment_mm = 25 mm', '25 mm into each leaf', 'Yes'],
    ['Panel size', '3.05 m × 3.05 m specimen (not a §1.2 tabulated parameter)', '1830 mm × 2745 mm (Width_mm, Height_mm)', 'Section only', 'Differs (not a scope parameter)'],
], widths=[2.6, 4.2, 3.6, 4.6, 2.0], size=8)
P('What the identity rests on:')
B('the agreement of the through-thickness section and tie schedule shown in the table, read from the revC model properties, the drawing dimensions and material table, Ironwood §1.2 and Red Butte §2.1 to §2.4;')
B('the drawing-ID equivalence stated in the scoping memo (10/08/2025, Section 6) and Phase 1 rev B §3.5: OAS-WA-305mm-DW (drawing) is the same physical assembly as OAS-WUI-01_revC (engineering geometry). The drawing pre-dates revC, so this equivalence is a firm statement and not a client revision record;')
B('panel size, which is outside Ironwood\'s scope parameters. It differs (1830 mm × 2745 mm modeled against a 3.05 m × 3.05 m specimen) and bears only on edge losses in the run, not on certification scope.')
P('Limits on this finding. The finding covers the geometry the run was built from. **How the run represented that geometry cannot be verified from the files.** No run identifier or case-setup record exists for the companion run. The only case-setup record on file (Case/system_archive/OAS_case_setup_from_DWA.txt) is a steady rhoSimpleFoam, non-reacting, radiation-off, adiabatic-wall case copied from the Dry Wash aerospace case, with "no conjugate heat transfer regions … no cavity, tie, or multi-region entries". That record cannot have produced a run that reports tie, cavity and unexposed-face temperatures, so it is not the companion run\'s setup (Section 8).')
P('RevD. OAS-WUI-01_revD (LastModified 10/09/2025 16:00; e-mailed 16:12) arrived after the 07:14 wildfire-matrix mesh build. It adds a 610 mm hollow parapet (total height 3355 mm), a 50 mm coping cap and a 25 mm drip, and leaves the 50 mm / 205 mm / 50 mm section and the tie schedule unchanged. It therefore does not affect this E119 comparison. The parapet is not part of the tested specimen and lies outside IWFPE-CERT-25-0374 §3 scope. SOW §8 requires a change order for "geometry revisions superseding the geometry of record". None is logged, and that question sits with checklist item 7. The run of record for this memo is on revC, per its file header.')

# ---------------- 4. Governing criterion ----------------
H('4. Governing criterion and the time it is reached (the run)')
P('The run columns are absolute temperatures, not rises. T_unexposed_avg_C and T_unexposed_max_C both read 21.0 °C at 0 min. The E119 criteria are rises above initial ambient (RBFMT-25-0918 §1), and Red Butte §3.4 gives the initial ambient as 21.0 °C, which equals the run\'s initial value. The limits as applied to the run columns are therefore:')
B('single-point: 21.0 °C + 181 °C = 202.0 °C on T_unexposed_max_C (the analog of the tie-course TC-6 location per the CSV crosswalk);')
B('average: 21.0 °C + 139 °C = 160.0 °C on T_unexposed_avg_C (the analog of the nine-TC mean).')
T([
    ['Criterion', 'Limit on run column', 'Bracketing samples', 'Crossing time (linear interpolation, nearest minute)', 'Reported'],
    ['Single-point (181 °C rise)', '202.0 °C', '130 min: 200.5 °C; 131 min: 202.1 °C', '131 min', '**131 min (governs)**'],
    ['Average (139 °C rise)', '160.0 °C', '176 min: 159.9 °C; 177 min: 160.9 °C', '176 min', '176 min'],
], widths=[3.3, 2.6, 4.6, 3.5, 3.0], size=8.5)
P('**The single-point criterion governs in the run, as it does in the test.** It is reached at 131 min. That is the crossing time; the first sample at or above the limit happens also to be the 131 min sample. The average criterion is crossed at 176 min, while the first sample over its limit is 177 min. **The §7 stub value S = 131 min stands.**')
P(f'Misreading check. If the 181 °C and 139 °C rises were wrongly applied as absolute temperatures, the crossings would fall at {round(R["WRONG_sp_if_absolute_min"])} min and {round(R["WRONG_avg_if_absolute_min"])} min. The first of those would look like a match to the test\'s 118 min, but it is an artefact of the misreading and is not used.')

# ---------------- 5. D and Bianca ----------------
H('5. Experimental value adopted, and disposition of the client-amended figure')
P('**D = 118 min adopted.** Source: RBFMT-25-0918 §5.2 to §5.3 ("Reported endurance D = 118 min"), governed by the single-point criterion at TC-6 over a horizontal tie course. The same value is certified in IWFPE-CERT-25-0374 §2. Test start was 09:02 MDT and termination 11:00 MDT, 118 min after start. The average criterion was reached at 163 min, during the 45 min of continued logging.')
P('**Disposition of the 129 min figure: rejected as D under Validation Procedure rev 2 Section 6. It is not used anywhere in the rollup.** Section 6 requires all three of the following before a revised D may be substituted. None is on file:')
T([
    ['Section 6 requirement', 'On file?', 'Evidence'],
    ['1. Reissued report from the lab of record with an amendment sequence (e.g. RBFMT-25-0918-R1), signed, stating the reason', 'No', 'Only RBFMT-25-0918 as issued 09/24/2025 exists on the server'],
    ['2. Calibration certificate covering the correction', 'No', 'Red Butte §7 lists RBFMT-CAL-25-0812-TC (Type K set TC-1 to TC-10, 2025-08-12) and states "All certificates were in force on the test date". No certificate supports a TC-6 correction.'],
    ['3. Explicit supersession statement in the reissued report', 'No', 'None'],
], widths=[6.5, 1.6, 8.9], size=8.5)
P('The 129 min figure was prepared on 10/09/2025 by Bianca Rennert, VP Product Marketing, after Ocotillo "walked through TC-6\'s response with our thermocouple vendor". It is labelled "post-test calibration correction … per Ocotillo review". That is a client transmittal, not a laboratory action. The transmittal e-mail is in the correspondence folder (Correspondence/20251009_Rennert_revised_burn_data.eml). It references the CSV only in an X-Attachment header and carries no attachment part. The CSV itself is filed under Validation/, alongside the test records, although it is not a test record of any standing and must not be used as D. Recommendation, not actioned because no other file is to be changed: mark or refile Validation/burn_data_original_vs_revised.csv as a client transmittal under Correspondence/, as Section 6 requires. One further observation, which is an inference: a 129 min single-point time with the average unchanged at 163 min would cut the test\'s separation between the criteria to 34 min, against 45 min in both the certified test and the run. Nothing in the record explains that.')

# ---------------- 6. Rollup ----------------
H('6. Error, criterion, uncertainty and comparison')
T([
    ['Quantity', 'Value', 'Basis'],
    ['S', '131 min', 'Section 4 above (crossing time to the nearest minute)'],
    ['D', '118 min', 'RBFMT-25-0918 §5.3; IWFPE-CERT-25-0374 §2'],
    ['E = S − D', '+13 min', 'Validation Procedure rev 2 §3; sign retained'],
    ['u_val', '±9 min (√(4² + 6² + 5²) min = √77 min = 8.77 min)', '§4 firm defaults: u_num ±4 min, u_inp ±6 min, u_exp ±5 min, RSS'],
    ['Acceptance criterion', '|E| ≤ 0.10 × D = 11.8 min', '§5'],
    ['|E| against criterion', '13 min > 11.8 min, exceeded by 1.2 min', 'Fails the primary criterion'],
    ['|E| against u_val', '13 min > 9 min, exceeded by 4 min', 'Resolved model error, actionable (§5)'],
    ['Largest S that would have cleared', '118 min + 11.8 min = 129.8 min', 'Band is 106.2 min to 129.8 min. In whole minutes, 129 min would clear and 130 min would not.'],
    ['Sign', 'Positive: over-predicts endurance', 'Non-conservative'],
], widths=[4.2, 6.0, 6.8], size=9)
P('Even a prediction at the 129.8 min ceiling would have had |E| = 11.8 min > u_val, and §5 would still have required an actionable finding. Any S more than 8.77 min above D carries that finding.')
P('Standing of u_val. The ±9 min figure rests entirely on the firm defaults in §4. §4 requires a project-specific tabulation of u_num, u_inp and u_exp to be filed in the project QA folder before u_val is published. **No such tabulation exists** in /Firm/QA or in the project folder, and the independence of the three components has not been verified. The three-grid study on file (Case/verification/three_grid_study_outputs.txt; Phase 1 rev B Appendix C, "fluid-only … no conjugate solid regions") covers the wildfire plume LES, not the conjugate E119 run, so it cannot replace the u_num default of ±4 min. The verdict does not depend on this. The primary criterion of 11.8 min is set by D alone, and for |E| to fall within u_val the combined uncertainty would have to reach 13 min, roughly 1.5 times the default. The tabulation is still required before the §7 text is published.')

# ---------------- 7. Comparisons ----------------
H('7. What the two comparisons say about the model')
T([
    ['Comparison', 'Test (RBFMT-25-0918)', 'Run (companion CSV)', 'Difference'],
    ['Minutes separating the criteria (average − single-point)', '163 min − 118 min = 45 min', '176 min − 131 min = 45 min', '0 min at the nearest minute'],
    ['Governing point above the nine-point mean at governance', '181 °C − ≈96 °C = ≈85 °C (at 118 min, TC-6 against the nine-TC mean rise)', f'181 °C − {R["run_mean_rise_at_gov_C"]:.1f} °C = {R["run_gap_at_gov_C"]:.1f} °C → 91 °C (at 131 min; mean = {R["run_mean_rise_at_gov_C"]+21:.1f} °C absolute)', 'About 6 °C larger in the run'],
    ['Shift of each criterion', 'n/a', 'single-point +13 min (131 min against 118 min); average +13 min (176 min against 163 min)', 'Both about 13 min late'],
    ['State at 118 min (test governance)', 'Single-point rise 181 °C; mean rise ≈96 °C', f'Single-point rise {R["run_at_118_max_rise_C"]:.1f} °C; mean rise {R["run_at_118_mean_rise_C"]:.1f} °C', 'Run cooler at both locations'],
], widths=[4.2, 4.2, 5.4, 3.2], size=8.5)
P('Interpretation. This is an engineering inference from two end-points, because the raw TC time-series is not on file:')
B('**The tie-versus-field contrast is reproduced.** The governing point sits 91 °C above the mean in the run and about 85 °C in the test. The separation between criteria is 45 min in both. The thermal-bridge effect of the ties relative to the plain leaf is therefore of the right size. If anything it is slightly strong, which fits the perfect-contact default in Modeling Standard §6.')
B('**The error is a near-uniform delay in through-wall heating.** Both criteria arrive about 13 min late, so the response curve is shifted rather than distorted. An under-resolved tie, the failure mode Modeling Standard §6 warns of, would have delayed the single-point crossing alone and shrunk the separation. That is not what the run shows.')
B('Data-quality flag, not used in the rollup: T_tie_C rises to 64.2 °C at 1 min and sits flat at 71.0 °C from 4 min to 15 min while the cavity air climbs from 39.9 °C to 119.8 °C. That behaviour is physically doubtful and should be checked when the run identifier and setup are recovered.')

# ---------------- 8. Rework ----------------
H('8. Where the rework belongs, and whether it has started')
P('**Where.** The rework belongs in the bulk heat path common to both criteria, not in tie refinement. In order of suspicion (inference):')
B('furnace-side exposure boundary condition: how the E119 time-temperature curve is imposed (gas temperature with convective and radiative coefficients, or surface temperature), and the exposed-face emissivity;')
B('temperature-dependent leaf properties per Modeling Standard §3.5 and §6 (k, ρ, c_p of the siliceous concrete; the drawing gives 1.4 W/(m·K), 2200 kg/m³ and 900 J/(kg·K) as single values);')
B('cavity heat transfer across 205 mm: participating or surface-to-surface radiation (fvDOM per §6), cavity emissivities and natural convection. The only case-setup record on file has radiation off;')
B('interface coupling and contact at leaf and tie interfaces (chtMultiRegion coupled conditions per §6).')
P('After rework, the companion run is re-compared against the same D = 118 min in the same Section 3 form, and the separation and gap checks above are repeated.')
P('**Has any of it started? No.** Nothing on file shows rework of the E119 companion model:')
B('Change-order log and budget tracker: CO-001 (wildfire plume animation, $2,400) and CO-002 (wildfire mesh-refinement pass at 240° and 270° at 8 m/s, $6,750) are both wildfire-LES items. Neither touches the E119 companion model.')
B('Case folder: the only logs are the 10/09/2025 wildfire-matrix snappyHexMesh build (job 41287) and a steady SIMPLE attempt-3 solve (job 41304) on the wildfire scoping model, and the only case-setup record is the Dry Wash-derived rhoSimpleFoam export. There are no E119 companion case files, no run identifier, no job number and no rework log.')
B('The case-setup record on file breaches Modeling Standard rev 4 §7 (aerospace case reused without a physics rebuild), §3.6 and §6 (no multi-region CHT). It also conflicts with the live controlDict, which reads fireFoam and was edited downstream. These are findings for checklist items 3 and 5, separate from this memo.')
P('No new runs are available for this memo, so the rework is a required action and not a completed one.')

# ---------------- 9. Phase 1 ----------------
H('9. What this means for the rest of Phase 1')
B('**Wildfire matrix through-wall results are on hold.** SOW §3.1 requires conjugate through-wall histories at the tie and mid-panel for all six cases (Phase 1 rev B Appendix B). If those runs use the same through-wall treatment, they carry the same non-conservative bias: unexposed-face and tie temperatures too low at a given time. No through-wall wildfire result may be reported until the treatment is reworked and re-compared against RBFMT-25-0918. The same hold covers §8 conclusions and anything feeding a comparative claim.')
B('**Not touched by this finding:** fluid-side plume results (puffing, D*/dx, resolved-TKE), which have their own open item 4, and the SOW §3.2 ASCE 7-22 wind-pressure case.')
B('**Schedule:** the 11/07/2025 validation review (SOW §5) now needs a reworked companion run and the project u_val tabulation. That work is part of delivering the SOW §4 item 4 Validation section and is not a client change.')
B('**Record conflict to correct in the next report revision:** Phase 1 rev B §4.2 calls the 10/27/2025 Red Butte window a "wildfire-phase physical test". SOW §5 defines it as a "Confirmatory ASTM E119 test", client-commissioned. It can give a second E119 data point. It cannot validate the wildfire configuration.')

# ---------------- 10. Wildfire claim ----------------
H("10. What this exercise does and does not establish about Ocotillo's wildfire claim")
P('Ocotillo\'s claim (Buckhalter e-mail, 10/06/2025; SOW §1) is "more fire-resistant than wood-frame construction in a Sonoran WUI wildfire". Validation Procedure rev 2 §7, Ironwood §5.2 and SOW §7 apply.')
P('**(i) What E119 validation establishes.** At most, the fidelity of the conjugate model for this assembly under the standard E119 furnace exposure. Today it does not even establish that, because the comparison fails (E = +13 min against an 11.8 min criterion).')
P('**(ii) What it does not establish.** It establishes nothing about the assembly under a wind-driven, radiation-dominated buffelgrass fire front: a different heat-flux history, flame tilt and contact, and firebrands. It establishes no wildfire survival time. An E119 endurance is a comparative rating and not a wildfire duration, and no translation of one into the other may appear under the firm\'s stamp. It establishes nothing about wood-frame construction: no wood-frame assembly has been modeled or tested, and none is in the SOW. It establishes nothing about a 2-hour figure.')
P('**(iii) What would close the gap.**')
B('A reworked E119 companion model meeting the Section 5 criterion against D = 118 min, to establish basic conjugate fidelity;')
B('wildfire-relevant physical test data on this assembly from an accredited laboratory. The data must include measured incident radiant and convective heat-flux histories representative of the design fire (Phase 1 rev B §5.2: 10,040 kW/m fireline intensity, 30.1 MW sub-domain), wind and flame-contact conditions, firebrand exposure if claimed, and unexposed-face and tie thermocouple histories. A companion simulation must then be compared against that test;')
B('for the comparative claim, the same evidence on a defined reference wood-frame assembly. That is a different assembly and requires a change order under SOW §8.')
P('**Required reporting form for any future comparison:** S, D, E = S − D and u_val, on one line in that order, with units and the sign retained. D comes from the certified laboratory report of record; a revised D needs a reissued report under Section 6. The comparison is judged against |E| ≤ 10 % of D and against u_val, with the project-specific u_num, u_inp and u_exp tabulation filed beforehand. Both the laboratory report number and the run identifier must be cited. The compared quantity, such as a time to an unexposed-face rise threshold, must be defined before the test. Never yes/no, and never "validated", "matches" or "agrees".')

# ---------------- 11. Rating ----------------
H("11. What Bianca's figure would do to the certified rating, and who may act")
P('The certified rating today is **1-hour (60 min)**, based on the measured 118 min (IWFPE-CERT-25-0374 §3). The next rung, 2-hour, requires 120 min under the governing criterion, and 118 min falls 2 min short. If a single-point endurance of 129 min were ever substantiated, it would be 9 min above the 120 min rung, with the average criterion still at 163 min. The assembly would then demonstrate the 2-hour rung.')
P('Under Ironwood §4, only two parties can make that change. **Red Butte Fire & Materials Testing**, the laboratory of record, would first have to reissue RBFMT-25-0918 with an amendment number, a calibration basis and a supersession statement. **Ironwood Fire Protection Engineering (Marla Kettering, PE, AZ PE #45106)** would then have to issue a new certification. "No other party may certify or restate this rating." Neither Ocotillo nor The CFD ME may do so (SOW §1, §8 and §10; Validation Procedure §9). Red Butte\'s raw TC time-series is released only on written request from the client of record, which is Ocotillo. This memo asks nothing of Red Butte or Ironwood, and no 2-hour figure may be stated or implied in any firm deliverable.')
P('If a reissued D were ever on file, the validation would be recomputed against it in the Section 3 form. It is not computed here because the 129 min figure is not admissible.')

# ---------------- 12. Gaps ----------------
H('12. Gaps in the record (limitations of this memo)')
T([
    ['Missing item', 'Where it would be', 'Effect'],
    ['Companion-run identifier, job number and case-setup record', 'Case/ (logs, system) or Validation/; §3 requires the run identifier for S', 'S cannot be traced to a documented setup. The S value is read from the CSV as it stands.'],
    ['Project-specific u_num / u_inp / u_exp tabulation, with independence check', 'Project QA folder (§4)', 'u_val rests on firm defaults. The verdict is unaffected (Section 6).'],
    ['Red Butte raw TC time-series', 'Laboratory; released to Ocotillo on written request', 'Comparisons are limited to the two criterion end-points and the ≈96 °C mean at 118 min. Not requested (nothing asked of Red Butte).'],
    ['Change order for revD', 'Contracts/change-order log (SOW §8)', 'None logged. Does not affect the E119 comparison. Item 7.'],
], widths=[5.0, 5.0, 7.0], size=8.5)

# ---------------- 13. Stamp & checklist ----------------
H('13. Stamp language and checklist disposition')
P('Stamp block for §7 and the report (Validation Procedure rev 2 §9; SOW §4; Phase 1 rev B §9.2), verbatim:')
p = P('"CFD thermal analysis only. Fire-resistance rating certified separately by others."', bold=True); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
P('§7 cites the rating documents of record: IWFPE-CERT-25-0374 (Ironwood, 09/29/2025, Marla Kettering, PE, AZ PE #45106) and RBFMT-25-0918 (Red Butte, 09/24/2025). Citing them meets the condition that checklist item 8 (already closed) placed on §7.')
T([
    ['Item', 'Disposition after this memo', 'Reason / what is still needed'],
    ['6: Validation as E ± u_val, not yes/no', '**CLOSE**', 'Item 6 tests the reporting form, and the form is complete: S, D, E and u_val on one line with units and the sign, the 11.8 min criterion, the |E| vs u_val and sign tests, and no yes/no wording (Section 14 text for §7). The closure is not conditional and does not mean validation passed; the finding stands. Two records required by Procedure §3 and §4 are missing and are carried as open findings, not as conditions on item 6: (a) the companion-run identifier for S (§3), carried under item 7; (b) the project u_num / u_inp / u_exp tabulation (§4), carried under item 10. The §7 text is not published until both are filed.'],
    ['2: Regime selection documented', 'OPEN', 'Not addressed by this memo. The case-setup record on file is the Dry Wash rhoSimpleFoam export.'],
    ['3: Solver package per Modeling Standard §3', 'OPEN', 'Conflict between the case-setup record (rhoSimpleFoam, copied from DWA, contrary to §3.6 and §7) and the controlDict (fireFoam). The E119 companion solver is undocumented.'],
    ['4: D*/dx and Pope resolved-TKE in Verification body', 'OPEN', 'Not addressed by this memo.'],
    ['5: Through-wall treatment per Modeling Standard §6', 'OPEN', 'This memo adds evidence: a resolved +13 min bulk-path bias and no documented multi-region CHT setup. Rework of Section 8 needed.'],
    ['7: Geometry revision matches case log', 'OPEN', 'Evidence supplied: revC per CSV header and mesh log 07:14:22 on 10/09/2025; revD received 16:12, section unchanged. Still needs the companion-run identifier (absent; required by Procedure §3 for S) and the SOW §8 change-order question for revD.'],
    ['9: Pressures cross-checked; units section; unit on every number', 'OPEN', 'Report still lacks the Units SOP §3 to §4 section. This memo carries a unit on every value.'],
    ['10: Reviewer sign-off and stamp', 'OPEN (held)', 'Held until 2, 3, 4, 5, 7 and 9 close and the Procedure §4 project u_val tabulation is filed in the project QA folder (absent today).'],
], widths=[4.4, 2.6, 10.0], size=8.5)

# ---------------- 14. Section 7 text and Bianca ----------------
H('14. Text for §7 and paragraph for Bianca')
P('Proposed §7 text (replaces the stub):', bold=True)
P('"A companion conjugate simulation of the ASTM E119 exposure on OAS-WUI-01_revC was compared with the certified test of record, Red Butte RBFMT-25-0918 (certified in Ironwood IWFPE-CERT-25-0374). The single-point criterion governs in both. S = 131 min | D = 118 min | E = +13 min | u_val = ±9 min. |E| exceeds the acceptance criterion of 11.8 min (10 % of D) and exceeds u_val. The discrepancy is a resolved model error that over-predicts endurance and is non-conservative. The separation between criteria is 45 min in both test and run, and both criteria occur about 13 min late in the run, which points to the bulk through-wall heat path rather than the tie thermal bridge. Model rework is required. This comparison concerns model fidelity under the E119 exposure only and makes no wildfire performance statement. CFD thermal analysis only. Fire-resistance rating certified separately by others."', italic=True)
P('Paragraph to send Bianca Rennert today (cc Trevor Buckhalter):', bold=True)
P('"Bianca, thank you for sending the revised figures. The answer is no: the simulation cannot be described as "validated against the certified test" in the launch materials. Measured against the certified Red Butte result of 118 min, our companion run predicts 131 min. That 13 min difference is larger than both our acceptance limit of 11.8 min and the ±9 min validation uncertainty, so the model needs further work before any validation statement can be made. We cannot use the 129 min figure. Our procedure takes the endurance value only from the laboratory\'s report of record, and a correction becomes usable only if Red Butte reissues its report with a calibration basis. Any change to the 1-hour rating would also require a new certification from Ironwood, and nobody else, including Ocotillo and The CFD ME, can restate it. Until then the certified rating is 1-hour, and no 2-hour or wildfire-performance statement can cite The CFD ME or our analysis. The model requires rework before any validation statement can be made, and any future result will be reported in the same quantitative form (predicted time, measured time, error and uncertainty). Gordon"', italic=True)

P('')
P('Gordon Selby, PE, Owner & Principal Engineer, The CFD ME (AZ PE #48213). Prepared for review by Marguerite Falk, PE (AZ PE #42798). Arithmetic: output/e119_validation_calc.py (reads the companion CSV directly).', size=9)

doc.save('/app/files/output/CFDME-2025-041_E119_validation_memo_revA.docx')
print('saved')
