import math
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# ---- numbers (all from files; see resolution_calc.py) ----
g = 9.81
Q = 30.1e6
def Dstar(Q, rho, cp, T): return (Q / (rho * cp * T * math.sqrt(g))) ** 0.4
D_rep = Dstar(Q, 1.204, 1005, 293.15)          # 3.742 m
p750 = 101325 * (1 - 2.25577e-5 * 750) ** 5.25588
D_site = Dstar(Q, p750 / (287.05 * 308.15), 1005, 308.15)  # 3.879 m
assert abs(D_rep - 3.742) < 0.001 and abs(D_site - 3.879) < 0.001

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(1.9); s.top_margin = s.bottom_margin = Cm(1.6)

def P(text='', bold=False, size=None, italic=False, space=4):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(space)
    return p

def PR(parts, space=4, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    p.paragraph_format.space_after = Pt(space)
    return p

def H(text):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)

def B(text, bold_lead=None):
    p = doc.add_paragraph(style='List Bullet')
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def table(rows, widths, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Light Grid Accent 1'
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = ''
            r = c.paragraphs[0].add_run(v); r.font.size = Pt(8.5); r.bold = (i == 0 and header)
            c.width = Cm(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return t

P('THE CFD ME  |  Tucson, Arizona  |  CFDME-2025-041  |  Resolution note rev A', size=8.5, italic=True)
P('Technical Note — LES Resolution Basis, Peer-Review Checklist Item 4', bold=True, size=15, space=2)
P('Ocotillo WUI Wildfire, Phase 1 — Phase 1 Report rev B', size=11, space=6)
table([
    ['To', 'Marguerite Falk, PE (AZ #42798) — Reviewing Engineer'],
    ['Cc', 'Gordon Selby, PE (AZ #48213) — Originating Engineer / Owner;  Renata Ellsworth — study author'],
    ['Subject', 'Checklist Item 4 "Resolution basis: D*/dx and Pope resolved-TKE" — disposition from records on file'],
    ['Basis', 'Records already on the file server only. No new simulation or analysis was run; the only arithmetic is re-evaluation of the standard D* formula with the inputs on file (script: /filesystem/work/resolution_calc.py).'],
    ['Governing', 'QA Verification Standard rev 3 (QA-VS) §2, §3, §5, §6, §7; Modeling Standard rev 4 §4, §5, §8'],
], [3.0, 13.6], header=False)

H('1.  Bottom line')
P('Item 4 cannot close, and Phase 1 rev B cannot be signed on it. Under QA-VS §2 and §5.1, the plume resolution index has '
  'to be taken with the cell size in the buoyancy-dominated (fire) region. The fine grid has 0.125 m cells in the fire '
  'region, not 0.5 m, so D*/dx is about 30. That is outside the 5–10 band, so the band is not met. The 7.5 figure in '
  'the report uses the 0.5 m background cells, which are outside the plume. That leaves the Pope resolved-TKE '
  'criterion (84 % against ≥ 80 %) as the only basis for resolution acceptance, and that figure lacks the averaging '
  'window that §6 requires. One question here needs your decision: whether Pope alone is enough for this deliverable '
  'when, under §5, meeting both criteria is the default. Section 6 lists what would close the item. If Pope alone is '
  'accepted, closing it is document work with no new runs. If both criteria are required, it needs new runs.')

H('2.  Where the plume resolution index lands (result the report rests on)')
P('The report rests on the fine grid of the fluid-only three-grid study. Report §5.4 gives its fine-grid peaks '
  '(T_peak 1461 K, U_z,peak 12.4 m/s), and report §6.3 names it as the reporting grid. No production LES is on file '
  '(see §4).', space=3)
table([
    ['Quantity', 'Value', 'Source on file'],
    ['Fire HRR, Q̇', '30.1 MW (= 10,040 kW/m × 3.0 m)', 'Scoping memo §5.1; study fine-grid summary; report §3.3'],
    ['D* as reported', '3.76 m', 'Report App. C; study resolution block; scoping memo §5.1'],
    ['D* recomputed, same inputs', f'{D_rep:.2f} m  [(27.09)^0.4]', 'Memo arithmetic gives (27.08)^0.4 = 3.74 m, not 3.76 m; immaterial'],
    ['Ambient basis of D*', 'ρ∞ 1.204 kg/m³, cp 1005 J/(kg·K), T∞ 293.15 K', 'Sea-level 20 °C standard atmosphere (memo §5.1)'],
    ['dx used in report', '0.5 m (background)', 'Report App. C; study header "dx_bg = 0.5 m"'],
    ['D*/dx as reported', '3.76 / 0.5 = 7.52 → "7.5, within 5–10"', 'Report App. C; study "PASS on both criteria"'],
    ['dx in fire region (fine grid)', '0.125 m (0.5 m with two refinement levels)', 'Study header and report §6.2: "two additional refinement levels"; checkMesh min cell volume 0.001936 m³ = (0.125 m)³'],
    ['D*/dx at fire-region dx', f'{D_rep:.2f} / 0.125 = {D_rep/0.125:.1f}', 'Above the band (QA-VS §5.1: above 10 counts as outside the band)'],
    ['Coarse / medium, fire region', f'0.25 m → {D_rep/0.25:.1f};  0.175 m → {D_rep/0.175:.1f}', 'All three grids are above the band'],
], [4.2, 5.4, 7.0])
PR([('Band verdict: not met. ', True),
    ('QA-VS §2 and §5.1 define dx as "the representative cell edge length across the buoyancy-dominated region". '
     'The fire-refinement zone in the study is about 2,450 m³ on every grid (cells in zone × (dx_bg/4)³), and the plume '
     'sits inside it. The 0.5 m cells are the background mesh outside that zone. The standard settles which dx applies, '
     'so no separate ruling is needed on that. The "PASS on both criteria" line in '
     'three_grid_study_outputs.txt and the 7.5 figure in report App. C are incorrect and must not be carried forward. '
     'The production mesh does not rescue the index. Its log puts the plume box at level 4 (0.25 m) and the zone within '
     '3.0 m of the source at level 5 (0.125 m), which gives D*/dx of about 15 and 30. The log also labels the 0.5 m level '
     '"plume core", which contradicts its own refinement settings.', False)])

H('3.  What resolution acceptance rests on, and the decision for you')
PR([('Basis. ', True),
    ('With the index out of band, acceptance can rest only on QA-VS §5.2, the Pope criterion: 0.84 (84 %) on the '
     'plume axis in the fine study grid, against a ≥ 80 % minimum, a margin of 4 percentage points. That figure comes '
     'from the fluid-only study grid (11,196,000 cells, domain top 60 m, no wall assembly). It does not come from the '
     'production mesh (11,214,862 cells, domain top 40 m, conjugate wall). QA-VS §5 accepts either criterion on its own, '
     'so Pope alone is a permissible basis. It is not yet a complete one, because three things are not on file:', False)])
B(' QA-VS §5.2 and §6 require the averaging window to be reported with the Pope figure. The fine-grid summary gives only '
  '"sample time t = 40.00 s"; the window is not stated.', 'Averaging window not recorded.')
B(' QA-VS §3(a) requires the SGS closure to be stated (Modeling Std §5: dynamic Smagorinsky or WALE). Neither the study '
  'nor the report names it.', 'SGS closure not recorded.')
B(' The production mesh has only one solve on file, a steady k-ε SIMPLE run (log.solve_20251009_attempt3; '
  'controlDict has adjustTimeStep no and writeControl timeStep, contrary to Modeling Std §4). A RANS solve has no '
  'k_sgs, so no resolved-TKE fraction exists for the production mesh. The snappy log itself says the Pope check is '
  '"to be confirmed post-solve". Report §5.3 says puffing appears in "every solved case", but no production LES log '
  'supports that.', 'No production-mesh evidence.')
PR([('Decision needed from you (one item). ', True),
    ('QA-VS §5 makes meeting both criteria "the default expectation for deliverables prepared for '
     'authorities-having-jurisdiction or life-safety end use". This report supports a public claim about residential '
     'fire performance in the WUI (SOW §1). Please rule in writing whether this deliverable falls under that default. '
     'If it does, Pope alone cannot carry acceptance, the index has to be brought into band, and that needs new meshing '
     'and runs, which are outside this exercise. The item would then stay open. If it does not, Pope alone can carry '
     'acceptance once the gaps in §6 are filled. Your 10/08/2025 concurrence with the scoping memo does not decide '
     'this. That memo\'s "7.5 … adequately resolved" was a pre-mesh sizing statement, and the memo itself defers '
     'acceptance to "the firm QA standard". Nothing else in this note needs a ruling from you.', False)])

H('4.  Was the resolved-energy figure taken inside the region the index describes?')
P('No. The Pope probe is on the plume axis at 0.75·D* ≈ 2.8 m above the source top, inside the fire-refinement zone '
  'where cells are 0.125 m. The 7.5 index describes the 0.5 m background cells outside the plume, so the two figures '
  'describe different cell populations. The 84 % is also from the fluid-only study grid, not the production mesh.')

H('5.  Do the ambient values behind D* represent the site, and what would the site do?')
PR([('No. ', True),
    ('D* uses sea-level 20 °C air (ρ∞ 1.204 kg/m³, T∞ 293.15 K). The site is 35–42 °C, RH 10–25 % (met file header; '
     'SOW §3.1) at about 750 m (windload basis memo §2.1a, the only elevation on file); the production solve uses '
     '308.15 K ambient. Because ρ∞·T∞ = p/R, only pressure moves D*. At about 92.6 kPa, D* = '
     f'{D_site:.2f} m (+{100*(D_site/D_rep-1):.1f} %) for 35–42 °C; humidity is negligible. The index becomes '
     f'{D_site/0.125:.1f} at 0.125 m ({D_site/0.25:.1f} at 0.25 m; {D_site/0.5:.2f} at 0.5 m): site conditions push it '
     'further above the band. The site elevation/pressure is not recorded in any project data file and must be '
     'confirmed from a project record.', False)])

H('6.  Can Item 4 close? What would settle it (no new runs)')
P('Not on the present record. Report §6 shows a three-grid table as verification and puts Q̇, D*, dx, D*/dx and the '
  'Pope fraction in Appendix C. QA-VS §6 classes that as a non-compliant Verification section, and §3 says such a '
  'report "shall not carry a Reviewing Engineer signature". Phase 1 rev B stays held on Item 4. These steps would '
  'settle it:', space=2)
B(' Your written ruling on the §3 question: whether Pope alone is adequate for this end use.', '1. Reviewing Engineer (M. Falk).')
B(' From the existing study output, state in writing the Pope averaging window, the probe coordinates and the SGS '
  'closure, and confirm Q̇ = 30.1 MW as the integrated HRR actually applied in the study runs.', '2. Study author (R. Ellsworth).')
B(' Rewrite report §6 Verification so the body states: LES with the named SGS closure; Q̇ 30.1 MW; D* ≈ '
  f'{D_site:.2f} m on site ambient values (≈ 92.6 kPa, 308–315 K), with the sea-level 3.74 m shown only as the '
  f'as-reported comparison; dx 0.125 m in the fire region; D*/dx ≈ {D_site/0.125:.0f}, outside 5–10 on the high side; Pope 84 % at the stated probe and window; and the §3(d) '
  'sentence: "Acceptance rests on QA-VS §5.2 alone, met by 4 percentage points; §5.1 is not met." Move the three-grid '
  'table to an appendix labelled "sensitivity study". Its non-monotonic T_peak (1420/1487/1461 K) is the expected LES '
  'behaviour under QA-VS §4, and no GCI may be computed from it. Delete the "7.5, within band" and "PASS on both '
  'criteria" statements. State that the evidence is from the fluid-only study grid and does not cover the production '
  'mesh. Remove the "every solved case" claim from §5.3.', '3. Originating Engineer (G. Selby).')
B(' Item 4 can close only after you rule that Pope alone is adequate and steps 2–3 are in the report, with the site elevation/pressure used for D* confirmed from a project record. If you rule that '
  'both criteria are required, the item stays open until a re-meshed and re-run LES is on file. That work is outside '
  'this note.', '4. Closure condition.')
PR([('Related records, flagged and not decided here. ', True),
    ('(a) The production mesh log, completed 10:26 on 10/09/2025, quotes the fine study grid (11.20 M cells, "confirming" '
     'dx = 0.5 m). The fine study grid was checkMeshed at 10:47 the same day, and its 5 h 45 m solve ended in the '
     'afternoon. The study run provenance should be confirmed from the scheduler records. '
     'cluster_job_accounting_2025Q3.csv ends at 10/01/2025, so it cannot confirm them. '
     '(b) All resolution evidence is on OAS-WUI-01_revC. RevD arrived at 16:12 on 10/09/2025. D* does not depend on '
     'geometry, but any production-mesh evidence depends on Item 7. '
     '(c) OAS_case_setup_from_DWA.txt has no combustion and uses ρ∞ = 0.4 kg/m³. It cannot support any D* basis, '
     'and it belongs under Items 2 and 3. '
     '(d) The LES setup memo with the D*/dx and Pope basis (SOW §4 item 2, Sprint 2 due 10/20/2025) is not on file. '
     '(e) Releasing rev B with Item 4 unresolved requires QA-VS §5 escalation to M. Falk as Reviewing Engineer before '
     'release and QA-VS §7 action by G. Selby as Owner; this note is the notice to both. '
     '(f) The checklist legend lists Items 2–7, 9 and 10 as open, but the sign-off block lists only 2–7 and 9 for '
     'closure; Item 10 (held pending the others) should be added to the sign-off list.', False)])

P('Prepared from records on /filesystem as listed. Revision A. No simulation was run for this note.', italic=True, size=8.5)
doc.save('/filesystem/CFDME-2025-041_resolution_note_revA.docx')
print('saved')
