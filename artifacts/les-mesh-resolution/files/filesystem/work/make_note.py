from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(9.5)
st.paragraph_format.space_after = Pt(2)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)

def h(text):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(2)

def para(text, bold_lead=None, style=None):
    p = doc.add_paragraph(style=style)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

def bullet(text, bold_lead=None):
    return para(text, bold_lead, style='List Bullet')

_n=[0]
def num(text, bold_lead=None, restart=False):
    if restart: _n[0]=0
    _n[0]+=1
    p = para(text, (f"{_n[0]}. ")+(bold_lead or ''))
    p.paragraph_format.left_indent = Cm(0.63); p.paragraph_format.first_line_indent = Cm(-0.5)
    return p

def table(rows, widths, header=True, size=9):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    t.autofit = False
    tblPr = t._tbl.tblPr; lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))): gc.set(qn('w:w'), str(int(widths[j].twips)))
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            run = c.paragraphs[0].add_run(str(val)); run.font.size = Pt(size)
            if header and i == 0:
                run.bold = True; shade(c, 'D9E2F3')
            c.width = widths[j]
    for j, w in enumerate(widths):
        for r in t.rows: r.cells[j].width = w
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return t

# ---------- Title block
p = doc.add_paragraph(); r = p.add_run('THE CFD ME  |  Tucson, Arizona  |  CFDME-2025-041  |  Resolution note rev A'); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(0x59,0x59,0x59)
p = doc.add_paragraph(); r = p.add_run('Ocotillo WUI Phase 1 rev B — Peer-review checklist item 4 (resolution basis)'); r.bold = True; r.font.size = Pt(13)
table([
    ['To / copy', 'Marguerite Falk, PE (AZ PE #42798), Reviewing Engineer / Gordon Selby, PE (AZ PE #48213), originating engineer'],
    ['Basis', 'Files already on the file server only; nothing re-run. Recomputed figures are arithmetic on recorded inputs (/filesystem/work/resolution_calc.py). Governing: QA Verification Standard rev 3 (QA-VS) §2, §3, §5, §6.'],
    ['Date', '12/07/2026'],
], [Cm(2.4), Cm(14.6)], header=False, size=8.5)

h('Bottom line')
bullet(' D*/dx = 7.5 uses the 0.5 m background cell. QA-VS §5.1 requires the cell size across the buoyancy-dominated region, which is 0.125 m on the fine grid. On that basis D*/dx ≈ 30, so the 5–10 band is NOT met.', 'Index: ')
bullet(' Acceptance rests on the Pope resolved-TKE fraction alone: 84 % against ≥ 80 %, a 4-point margin. That value comes from a single probe in the fluid-only study, and its averaging window is not recorded for the fine grid.', 'Acceptance: ')
bullet(' The resolved-energy figure was taken inside the 0.125 m refinement zone, not in the 0.5 m region the 7.5 figure describes. The ambient values are sea-level 20 °C, not the site. Site air raises D* about 3.6 %, which does not change the band outcome.', 'Region and ambient: ')
bullet(' No. Item 4 stays OPEN. Closing it needs your written rulings on the two points in §2 (Pope-alone acceptance for this end use; withdrawal of the 10/08/2025 concurrence in the 7.5 basis), the missing study records, and a corrected Verification section. No new run is needed for the rev B result.', 'Can item 4 close? ')

h('1. Where the index lands for the result the report rests on')
para('Rev B rests on the fine grid of the fluid-only three-grid LES study (Case/verification/three_grid_study_outputs.txt): T_peak 1461 K, U_z,peak 12.4 m/s, puffing period 1.15 s (report §5.4, §6.1). No production LES exists yet. The only production solve on file is a steady RAS k-epsilon bring-up (log.solve_20251009_attempt3.txt), and no D*/dx or Pope statement can be made for it.')
table([
    ['Quantity', 'Value', 'Source / working'],
    ['Q_dot', '30.1 MW', 'Scoping memo §5.1: 10,040 kW/m × 3.0 m'],
    ['D* (recorded → recomputed)', '3.76 m → 3.74 m', '(30,100/(1.204·1.005·293.15·√9.81))^0.4 = 27.09^0.4 = 3.742 m. The recorded figure is an arithmetic slip; the effect is minor'],
    ['dx used for 7.5', '0.5 m (background)', 'Report §6.3, App. C'],
    ['dx in fire/plume region', '0.125 m', 'Study header: "two additional refinement levels above background", so 0.5/4. Check: fine min cell volume 0.001936 m³ = (0.1246 m)³'],
    ['D*/dx background / fire region', '7.48 / ≈ 29.9', 'Fire-region value is above the 5–10 band, so QA-VS §5.1 is not met'],
    ['Medium / coarse fire region', '≈ 21.4 / ≈ 15.0', 'Zone dx 0.175 / 0.25 m. Zone volume ≈ 2,450 m³ on all three grids, consistent with background/4'],
], [Cm(4.2), Cm(3.2), Cm(9.6)], size=8.5)
para('A value above 10 is "wasteful" rather than under-resolved, but §5.1 sets a band, so the result is still a non-conformance. Where the wrong claim sits in the record:')
bullet(' "WITHIN required band 5-10" and "PASS on both criteria".', 'Three-grid study output: ')
bullet(' "D*/dx = 7.52 lies inside the [5, 10] band", plus the claim that the basis "carries over" to the production mesh.', 'snappyHexMesh log: ')
bullet(' "confirms the plume is adequately resolved".', 'Scoping memo §5.1: ')
bullet(' App. C presents 7.5 as the resolution figure without the correct dx basis, and wrongly states that the production mesh uses "the same dx = 0.5 m background". The snappy log shows a 4.0 m background, with plume cells of 0.125–0.25 m (D*/dx ≈ 15–30).', 'Rev B: ')
para('All of these statements should be withdrawn or corrected.')

h('2. What acceptance rests on, and what needs your decision')
para('With §5.1 not met, acceptance rests on QA-VS §5.2 alone: Pope = 0.84 ≥ 0.80. The evidence for that figure has gaps:')
bullet('It is a single axis probe.')
bullet('It comes from the fluid-only study, which has no conjugate wall or ties and a 60 m domain top (production: 40 m).')
bullet('No SGS closure is stated anywhere, although QA-VS §3(a) requires it.')
bullet('The averaging window is described only for the coarse grid ("initial transient cleared by t ~ 8 s; 20+ puffing cycles sampled"). The fine-grid block that carries the 84 % records only "t = 40.00 s", with no start, end or cycle count. The window that QA-VS §5.2 and §6 require is therefore undocumented for this value.')
para('QA-VS §5 accepts either criterion alone. However, it makes meeting both "the default expectation" for AHJ or life-safety end use, and rev B backs the client\'s public claim "more fire-resistant than wood-frame construction in a Sonoran WUI wildfire" (Buckhalter e-mail, 10/06/2025). The record cannot settle two points, which need your written ruling:', '')
num(' Is acceptance on Pope alone permitted for this end use, and can a fluid-only-study value stand for the conjugate production mesh?', 'End use: ', restart=True)
num(' Your 10/08/2025 scoping-memo concurrence in the 7.5 basis is superseded by §1 and should be withdrawn on the record.', 'Prior concurrence: ')
para('The index value itself is not a decision. Under QA-VS §2 and §5.1 it is ≈ 30, out of band.')

h('3. Was the resolved-energy figure taken inside the region the index describes?')
para('No. The probe is on the plume axis at 0.75·D* (about 2.8 m) above the source top, inside the fire refinement cylinder with 0.125 m cells. The 7.5 index describes the 0.5 m background region. The cylinder\'s radius and height are not recorded in any file, so the probe\'s position inside it is inferred rather than documented. The Pope value pairs with the ≈ 30 index, not with 7.5.')

h('4. Do the ambient values behind D* represent the site?')
para('No. D* uses ρ∞ = 1.204 kg/m³ and T∞ = 293.15 K, which is sea-level air at 20 °C. The site design ambient is 35–42 °C and RH 10–25 % (scoping memo §2; SOW §3.1; met CSV footer). The site sits at about 750 m (windload memo §2.1a), and the solve itself runs at 308.15 K.')
para('Because ρ∞T∞ = p∞/R, temperature cancels and only site pressure matters. At ≈ 92.6 kPa, D* ≈ 3.88 m (+3.6 %), giving D*/dx ≈ 7.76 at 0.5 m, ≈ 15.5 at 0.25 m and ≈ 31.0 at 0.125 m. Humidity adds less than 0.4 %. Pairing a higher T with ρ held at 1.204 kg/m³ is inconsistent and would give 3.64–3.67 m. The band outcome is unchanged in every case.')
para('Gap: no site barometric pressure is recorded, so the restated D* must name its pressure basis. The archived Dry Wash setup values (ρ = 0.4 kg/m³) must not enter any production case; this falls under checklist items 2, 3 and 5.')

h('5. Can the item close, and what would settle it')
para('No. Item 4 stays OPEN, and item 10 stays held with it. Rev B §6 does not meet QA-VS §3 or §6: the three-grid table is presented as verification evidence, the required values sit only in Appendix C, and no criterion-and-margin sentence is given. Under §3, rev B cannot carry a Reviewing Engineer signature. Item 4 would be settled by the following, with no new runs:')
num(' Your written rulings on the two points in §2.', 'Decision (M. Falk): ', restart=True)
num(' From the existing fine-grid study output: the Pope probe coordinates, the averaging window (start, end, number of cycles), the SGS closure, and the refinement-zone radius and height. If these are not on record, the 84 % cannot be shown to meet §5.2, and acceptance has no basis.', 'Records (R. Ellsworth / G. Selby): ')
num(' Rewrite §6 with these values in the body: Q = 30.1 MW; D* = 3.74 m (or ≈ 3.88 m at the stated site pressure); dx = 0.125 m; D*/dx ≈ 30, out of band; Pope 84 % with probe and window; the SGS closure; and "Acceptance rests on QA-VS §5.2, met by 4 percentage points." Move the three-grid table to an appendix labelled as a sensitivity study, with no GCI. Correct App. C and the study and log claims listed in §1.', 'Report (G. Selby): ')
num(' This basis covers only the rev B study result on OAS-WUI-01_revC. Each production LES case, and any revD remesh (checklist item 7), will need its own D*/dx and Pope statement.', 'Scope limit: ')

p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
r = p.add_run('Files relied on (project paths under /Projects/CFDME-2025-041_Ocotillo_WUI/): peer_review_checklist.docx item 4; Phase1_report_revB.docx §5–§6, App. C; scoping_memo_20251008.docx §2, §5.1; Case/verification/three_grid_study_outputs.txt; Case/logs/log.snappyHexMesh_20251009.txt and log.solve_20251009_attempt3.txt; Data/site_met_avra_valley_2015-2024.csv; windload_basis_memo.pdf §2.1a; 20251006 Buckhalter e-mail; Firm/QA/CFDME_QA_Verification_Standard_rev3.pdf.')
r.font.size = Pt(7.5); r.italic = True

doc.save('/filesystem/CFDME-2025-041_resolution_note_revA.docx')
print('ok')
