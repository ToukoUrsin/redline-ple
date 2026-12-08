import json, math
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

R = json.load(open('/tmp/w/R.json'))
def f(x):
    # full precision; only binary floating-point noise below 1e-10 is suppressed
    v=round(float(x),10)
    t=('%.10f'%v).rstrip('0').rstrip('.')
    ip,_,dp=t.partition('.')
    ip=('{:,}'.format(int(ip)) if abs(int(ip))>=1000 else ip)
    return ip+('.'+dp if dp else '')

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)

def P(text='', bold=False, italic=False, size=None, align=None, after=4):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    return p
def H(text, lvl=1):
    h = doc.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h
def B(text, style='List Bullet'):
    p = doc.add_paragraph(style=style); p.paragraph_format.space_after = Pt(2)
    # support **bold** lead-in
    if text.startswith('**'):
        lead, rest = text[2:].split('**', 1)
        p.add_run(lead).bold = True; p.add_run(rest)
    else:
        p.add_run(text)
    return p
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor); tcPr.append(sh)
def T(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9); shade(c, 'D9E2F3')
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''; r = cells[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(9)
    if widths:
        t.autofit = False
        for i, w in enumerate(widths): t.columns[i].width = Inches(w)
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def KV(rows):
    t = doc.add_table(rows=0, cols=2); t.autofit = False
    for k, v in rows:
        c = t.add_row().cells
        c[0].text = ''; r = c[0].paragraphs[0].add_run(k); r.bold = True
        c[1].text = ''; c[1].paragraphs[0].add_run(v)
    for i, w in enumerate((1.0, 5.6)): t.columns[i].width = Inches(w)
    for row in t.rows:
        row.cells[0].width = Inches(1.0); row.cells[1].width = Inches(5.6)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------------- Letterhead / header ----------------
P('SUNDIAL ENGINEERING & SURVEY', bold=True, size=14, after=0)
P('4720 South Rainbow Boulevard, Suite 210, Las Vegas, NV 89103  ·  (702) 555-0142  ·  NV COA #C-3874', size=9, after=10)
P('MEMORANDUM', bold=True, size=16, after=8)
hdr = KV([
    ['To', 'Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148'],
    ['From', 'Max Braddock, Project Manager — Sundial Engineering & Survey'],
    ['cc', 'Jonathan R. Kessler, PE (Engineer of Record / Principal-in-Charge); Priya Sarwal, EIT (Grading & Drainage lead); M. Reyes-Ojeda (drafter of record, C-6/C-9); Project File 2201-03'],
    ['Date', '10/31/2026'],
    ['Project', 'Desert Sage Ranch Phase 3 — Job No. 2201-03 — IP-26-100288 / FM-26-100290 (TM-22-500041)'],
    ['Subject', 'Clark County Public Works comment G-4 (Dale Yeoman, PE, letter of 10/09/2026) — Phase 3 detention basin emergency spillway, Sheet C-9: does the spillway as drawn hold up, can G-4 be answered from the sheet, is a master drainage study amendment triggered, what the revised C-9 must say, and where the overflow goes'],
])

# ---------------- 1. Bottom line ----------------
H('1. Dispositions (bottom line)')
B('**The spillway as drawn does not hold up. ** The 20 ft broad-crested weir at crest 2,858.50 ft has only 0.70 ft of head available before the top of berm at 2,859.20 ft (Sheet C-9). At that head it passes ' + f(R['Qcap20_C2.6']) + ' cfs (C = 2.6). The Phase 3 100-year peak inflow to the basin is 88.4 cfs (Master Drainage Study App. C-2 / D-1). Passing 88.4 cfs over a 20 ft crest takes ' + f(R['H20_C2.6']) + ' ft of head. That puts the water surface at ' + f(R['crest']+R['H20_C2.6']) + ' ft, which overtops the berm by ' + f(R['crest']+R['H20_C2.6']-R['tob']) + ' ft. Freeboard is negative. Section 3 covers this.')
B('**G-4 cannot be answered with what is on Sheet C-9 today. ** No spillway sizing calculation exists anywhere in the project record. The freeboard figures on the sheet contradict each other: 0.71 ft, 0.60 ft and 0.59 ft. The apron is shorter than the slope it is meant to cover. The downstream swale named on the sheet is not drawn. A revised spillway design, a sealed sizing calculation and a revised C-9 and C-6 are required. A narrative response alone will not close G-4.')
B('**The G-4 spillway and berm revisions do not trigger an amendment to the accepted Master Drainage Study. This is Sundial\'s finding; CCRFCD has not yet concurred (Section 5). ** The revisions keep the 6.4 ac-ft allocation, the 2,857.91 ft 100-year water surface, the App. D-2 stage–storage–discharge rating below the spillway crest, the 2,858.50 ft crest, the basin location in Parcel "E" and the 78 cfs shared-outfall cap. None of these is changed, and none of the amendment triggers in MDS §4.4 / §7.3 or the CCRFCD acceptance letter of 02/28/2022 is touched. Two conditions apply. First, the corrected outlet must reproduce App. D-2 with the existing 30 in RCP. That cannot be shown from the files, because the outfall-stub invert is unverified. If the outlet cannot reproduce D-2 without upsizing the pipe or changing the rating, the storage-indication input changes, and a formal MDS amendment and CCRFCD re-acceptance are required before plan approval. Second, written CCRFCD confirmation (T. Anders, PE) is requested and tracker Item 8 stays open until the District replies. The preliminary detention worksheet of 09/25/2026 (8.1 ac-ft, 65 % impervious, 2.42 in) is NOT the basis of the revised C-9. Using it would be a departure that requires formal amendment and District re-acceptance before plan approval.')
B('**Overflow destination: ** As drawn, the spillway sits on the east berm and discharges east, toward Lots 51, 52, 57 and 58 (Final Map check print FM-26-100290, Sheet 4). The sheet note says the flow "spreads to downstream open swale in Common-Area Parcel \'E\' and exits at Windmill Ln. gutter line". That swale is not drawn or sectioned, has no easement, and ends in the Windmill Ln. gutter at the low point that comment G-6 already flags for excess spread. The disposition is to move the spillway to the south (Windmill Ln.) berm. Overflow is carried in a defined, armoured channel to Windmill Lane, inside Parcel "E" and a drainage easement granted on FM-26-100290 Sheet 4. The 88.4 cfs overflow is carried into the G-6 street-capacity check, so that no flow crosses a residential lot. Section 7 covers this.')
B('**Hold: ** The spillway detail and spillway callouts on C-9 and C-6 are on hold, along with the G-4 response, the S-15 tailwater sensitivity in the G-5 HGL workbook, the spillway/riprap lines of the Engineer\'s Estimate and the bond figure that depends on them. These stay on hold until the items in Section 9 are delivered and CCRFCD has replied in writing (tracker Item 8). QA/QC checklist items 26, 27, 28 and 29 are reopened.')
B('**Design discharge basis: ** the 88.4 cfs spillway design discharge is the Phase 3-only inflow [MDS App. C-2/D-1]. It stands only if no Phase 1–2 flow or overflow reaches the Parcel "E" basin. The MDS phasing exhibit (App. E) shows separate basins: Basin 1 at 4.2 ac-ft, Parcel "B" at 5.8 ac-ft and Parcel "E" at 6.4 ac-ft. Sheets C-1, C-6 and C-8, however, call Parcel "E" the "shared onsite detention basin serving the Desert Sage Ranch subdivision". The sealed calculation must confirm the tributary to Parcel "E" from the Phase 2 basin as-built, which is not in the project files (RD-2 refers to it as filed separately). It must also correct the sheet wording.')

# ---------------- 2. Records ----------------
H('2. Records worked')
T(['Ref.', 'Record (folder / file)', 'Used for'], [
    ['[IP]', 'Design-Drafting/Phase 3/DSR_Ph3_Improvement_Plans_C1-C9.pdf — first submittal 08/21/2026 (Sheets C-1, C-6, C-8, C-9)', 'Basin and spillway geometry, storage table, basin notes, outlet detail'],
    ['[QC]', 'Design-Drafting/Phase 3/DSR_Ph3_QAQC_Checklist.xlsx — checklist dated 08/18/2026 (Tabs 2–4)', 'Items 26–29 (outlet, weir, basin section, outlet swale); sign-off block'],
    ['[MDS]', 'Reports-Studies/DSR_Master_Drainage_Study.pdf — Rev. 1, Feb 2022 (§§4–7, Apps. B–E)', 'Table 4-1 allocation, §5 outfall cap, §7.3 amendments, App. C-2/D-1 inflow, App. D-2 rating'],
    ['[HYD]', 'Reports-Studies/DSR_Ph3_Hydrology_Worksheet.xlsx (07/2026)', 'Phase 3 combined inflow 88.4 cfs'],
    ['[HGL]', 'Reports-Studies/DSR_Ph3_StormDrain_HGL.xlsx (07/2026), Inputs and HGL Summary tabs', 'Tailwater 2,857.91 ft; 2,858.50 ft "highest water surface" sensitivity; S-15'],
    ['[PRE]', 'Reports-Studies/DSR_Ph3_Detention_Calc_prelim.xlsx (MRO, 09/25/2026, "PRELIMINARY — internal")', 'Checked against MDS; not used (Section 5)'],
    ['[G-4]', 'Correspondence/Agency/CC-PW_1stReview_Comments_10092026.pdf — Phase 3 first-round comments (G-3, G-4, G-5, G-6)', 'The comment being answered'],
    ['[PH2]', 'Correspondence/Agency/CC-PW_Ph2_Comments_1st_2nd.pdf — Phase 2 comments 09/28/2022 and 12/14/2022', 'Phase 2 G-2 (outlet reconciled to study) and G-3 (1.0 ft freeboard, dimensioned) precedents'],
    ['[FCD]', 'Correspondence/Agency/FCD_MDS_Acceptance_Letter.pdf — CCRFCD, T. Anders, PE, 02/28/2022', 'Amendment triggers; outfall cap'],
    ['[FM]', 'Design-Drafting/Survey/DSR_Ph3_FinalMap_FM-26-100290_checkprint.pdf, Sheets 3–4', 'Parcel "E" 2.04 ac; adjacent lots; easements granted'],
    ['[AB]', 'Design-Drafting/Phase 2 As-Builts/DSR_Ph2_AsBuilts.pdf (RD-1 to RD-5, 02/2025)', 'Check of the outfall-stub invert cited on C-6/C-9'],
    ['[EE]', 'Cost Estimates/DSR_Ph3_Engineers_Estimate.xlsx (10/10/2026) and CC_Unit_Cost_Schedule.pdf', 'Riprap / spillway pay items'],
    ['[TRK]', 'Correspondence/DSR_Ph3_Resubmittal_Tracker.xlsx (10/31/2026)', 'G-4 owner and dates; resubmittal 11/30/2026'],
    ['[COA]', 'Correspondence/Agency/TM-22-500041_Conditions_of_Approval_03142022.pdf, Public Works Condition 2', 'District re-review of any deviation before plan approval'],
], widths=[0.55, 3.6, 2.45])
P('Records the work needs that are absent from the project files. Results that depend on them cannot be evaluated from the files and are held (Section 9):')
B('**Geotechnical basis for the berm and spillway: ** the only geotechnical report is Reports-Studies/DSR_Geotechnical_Report.pdf (BGI-2021-1147, 10/22/2021). It covers infiltration (INF-5/INF-6 at the Phase 3 basin), earthwork, footings and pavements. It gives no recommendation for detention embankment fill, berm slope stability, seepage, spillway subgrade or riprap filter/bedding. The "geotechnical addendum" listed for the package in the 06/22/2026 pre-app notes is not in the files.')
B('**Phase 2 basin as-built: ** RD-2 states that the Phase 2 basin is "a separate record drawing … filed under the Phase 2 improvement acceptance package". It is not in the files, so the Phase 1–2 tributary to Parcel "E" cannot be confirmed from them.')
B('**Topography: ** the base topography was flown 03/2021 and "not resurveyed for Phase 3" [QC Tab 4 item 3]. The south toe grade at the relocated spillway, the overflow channel profile and the Windmill Ln. frontage grades must come from a current field survey.')
B('**Sundial drainage response memo: ** P. Sarwal\'s memo reconciling C-9 against the MDS is still "in preparation". It was due 10/23/2026, re-targeted to 10/30/2026, and not in the files (Meeting Notes/DSR_Ph3_Weekly_Meeting_Notes.docx). It must incorporate this memo\'s dispositions.')
B('**Outfall stub and receiving facility: ** the existing 30 in outfall-stub invert, size and downstream tailwater are not recorded anywhere in the files (Section 3.3).')
P('Not in the project files: the CCRFCD Hydrologic Criteria and Drainage Design Manual itself. The manual sections that set the emergency-spillway design discharge, freeboard and riprap/apron criteria cannot be quoted from the record. The sealed G-4 calculation must cite them by section (Section 9, item 1). The criteria applied in this memo come from the record itself. The design discharge is the Phase 3 100-year peak inflow, 88.4 cfs [MDS App. C-2]. Freeboard is a minimum of 1.0 ft, which is the "CCRFCD minimum freeboard requirement of 1.0 foot" stated in the C-9 Basin Notes [IP] and the 1.0 ft "dimensioned" freeboard required by Public Works in Phase 2 comment G-3 [PH2]. G-4 itself requires sizing, section and erosion protection "consistent with the RFCD Hydrologic Criteria and Drainage Design Manual" [G-4].', italic=True, size=9)

# ---------------- 3. Spillway as drawn ----------------
H('3. Does the spillway as drawn hold up?  — No')
H('3.1 Record values (as drawn)', 2)
T(['Item', 'Value', 'Source'], [
    ['Basin bottom', '2,851.00 ft (NAVD 88)', '[IP] C-6 callouts; C-9 storage table'],
    ['100-year water surface (WSEL)', '2,857.91 ft', '[IP] C-6, C-9; [MDS] App. D-2'],
    ['Emergency spillway crest', '2,858.50 ft', '[IP] C-6, C-9 spillway detail; [MDS] App. D-2'],
    ['Top of berm', '2,859.20 ft', '[IP] C-6, C-9; [MDS] App. D-2'],
    ['Weir length (along berm) / breadth (flow direction)', '20 ft / 6 ft', '[IP] C-9 spillway detail'],
    ['Weir location', 'East berm', '[IP] C-6 callouts; C-9 detail'],
    ['Exterior berm slope', '3H:1V', '[IP] C-6 callouts'],
    ['Apron', '15 ft × 20 ft grouted riprap, D50 = 12 in, "from weir toe to natural grade beyond the berm at elevation 2,853.00 ft"', '[IP] C-9 spillway detail'],
    ['Phase 3 100-yr peak inflow to basin', '88.4 cfs', '[MDS] App. C-2 and D-1; [HYD] Peak Flows B13'],
    ['Phase 3 100-yr routed peak outflow', '27.9 cfs at 2,857.91 ft; 41.5 cfs at 2,858.50 ft', '[MDS] App. D-1, D-2'],
    ['Outlet', '12 in × 18 in orifice, invert 2,851.00 ft, centre 2,851.50 ft; 30 in RCP at 0.25 %', '[IP] C-9 outlet detail'],
], widths=[2.2, 2.6, 1.8])

H('3.2 Capacity and freeboard check', 2)
P('Broad-crested weir: Q = C·L·H^1.5. The design discharge is the full Phase 3 100-year peak inflow, 88.4 cfs [MDS App. C-2]. The emergency spillway must pass it with the low-flow outlet assumed blocked and still keep ≥ 1.0 ft of freeboard to the top of berm. C = 2.6 ft^0.5/s is used for a 6 ft breadth at heads of 0.5–1.5 ft (broad-crested weir tables, Brater & King, Handbook of Hydraulics, Table 5-3, range about 2.6–2.7 ft^0.5/s; the lower value is the conservative choice), and C = 3.087 (ideal critical-depth weir, upper bound) as a bracketing check. All intermediate values are unrounded (python3 scripts /filesystem/work/calc2.py and build.py).')
T(['Check', 'Formula', 'Result', 'Criterion / finding'], [
    ['Head available, crest to top of berm', '2,859.20 − 2,858.50', f(R['tob_minus_crest']) + ' ft', '—'],
    ['Crest above 100-yr WSEL', '2,858.50 − 2,857.91', f(R['crest_minus_wsel']) + ' ft', 'C-9 detail says 0.71 ft; Basin Note says 0.60 ft. Both wrong.'],
    ['Top of berm above 100-yr WSEL', '2,859.20 − 2,857.91', f(R['tob_minus_wsel']) + ' ft', 'Basin Note "1.29 ft" is measured from the 100-yr WSEL, not from the spillway design water surface.'],
    ['Spillway capacity with water at top of berm (zero freeboard), C = 2.6', '2.6·20·0.70^1.5', f(R['Qcap20_C2.6']) + ' cfs', 'FAILS: less than 88.4 cfs'],
    ['Same, C = 3.087 (upper bound)', '3.087·20·0.70^1.5', f(R['Qcap20_C3.087']) + ' cfs', 'FAILS even at the theoretical maximum coefficient'],
    ['Head to pass 88.4 cfs, L = 20 ft, C = 2.6', '(88.4/(2.6·20))^(2/3)', f(R['H20_C2.6']) + ' ft', 'Water surface ' + f(R['crest'] + R['H20_C2.6']) + ' ft'],
    ['Freeboard at design flow, as drawn', '2,859.20 − ' + f(R['crest'] + R['H20_C2.6']), f(R['tob'] - R['crest'] - R['H20_C2.6']) + ' ft', 'FAILS: berm overtopped; ≥ 1.0 ft required'],
], widths=[2.0, 1.45, 1.35, 1.8])
P('Because the head available is only 0.70 ft, no spillway length can deliver 1.0 ft of freeboard with the berm left at 2,859.20 ft. Any flow over the crest leaves less than 0.70 ft to the top of berm. Lengthening the weir is necessary but not sufficient, and the top of berm has to come up (Section 6). Lowering the crest is rejected. A crest below 2,858.50 ft changes the App. D-2 rating row "Emergency spillway crest 2,858.50 / 41.5 cfs" and puts the spillway in play closer to the 100-year storm, and that is an amendment item (Section 5).')

H('3.3 Other defects in the detail as drawn', 2)
B('**Apron too short. ** The drop from crest 2,858.50 ft to natural grade at 2,853.00 ft [IP C-9] is ' + f(R['drop']) + ' ft. On the 3H:1V exterior face [IP C-6] that is ' + f(R['horiz']) + ' ft horizontal and ' + f(R['slopelen']) + ' ft along the slope. The 15 ft apron does not reach the toe, and there is no energy-dissipation length beyond the toe at all.')
B('**Armoring callouts conflict. ** C-6 calls for "rip-rap protection to grade below … per Clark County Standard Drawing SD-402". C-9 calls for grouted riprap with D50 = 12 in on the apron and "12 in × 18 in articulated concrete block over geotextile" on the crest. The block size repeats the orifice dimensions and appears to be a copy error. The Engineer\'s Estimate carries only Item 2.42 "Riprap, D50 = 12 inches, on filter fabric", 500 SY at $86.00/SY [EE]. It has no articulated-block item and no grouted-riprap item. The County schedule\'s only grouted item is 2.43, D50 = 18 in, $128.00/SY [EE schedule].')
B('**"Routing check under storm exceeding 100-year, 24-hour input" ** is cited on C-9, but no such routing exists in Reports-Studies, the MDS, [HYD] or [HGL]. No design overflow discharge value appears on the sheet.')
B('**The outlet as drawn does not reproduce the accepted rating, so the 100-year WSEL that the spillway crest is set against has not been demonstrated. ** MDS App. D-2 needs 27.9 cfs at 2,857.91 ft and lists "Orifice + weir" from 2,857.00 ft. The C-9 outlet detail shows a single 12 in × 18 in orifice (1.5 sf, centre 2,851.50 ft) and no weir. With Q = Cd·A·(2gh)^0.5 and Cd = 0.6, the orifice passes ' + f(R['orif'][3][2]) + ' cfs at 2,857.91 ft. Matching D-2 would need Cd = ' + f(R['orif'][3][3]) + ' at 2,857.91 ft and ' + f(R['orif'][4][3]) + ' at 2,858.50 ft, which is not physically credible for an orifice. The downstream 30 in RCP at 0.25 % has a Manning full-flow capacity (n = 0.013) of ' + f(R['Qfull30']) + ' cfs, below the 27.9 cfs routed peak outflow. The pipe therefore runs under pressure at the design release, and the outlet rating has to include that pipe control. The rating on C-9 does not. If the outlet under-releases, the basin rises above 2,857.91 ft and the spillway engages in the design storm. This is the same defect Public Works made the team correct on Phase 2 (comment G-2: "reconcile the orifice diameter and weir crest elevation … with the drainage study", resolved 12/14/2022) [PH2].')
B('**Outfall-stub invert is mis-sourced. ** C-6 and C-9 give the existing 30 in RCP outfall stub invert as 2,850.75 ft "per Phase 2 as-builts". The Phase 2 record drawings RD-1 to RD-5 [AB] show no 30 in outfall stub at the Phase 3 southwest corner. The value 2,850.75 ft is the as-built Roadway A centreline grade at Sta. 10+00 at the temporary construction stub (RD-3/RD-5). The stub invert and size must be field-verified and re-sourced before the outlet and the pipe slope are finalised.')
B('**The storm drain HGL tailwater sensitivity is built on a wrong premise. ** [HGL] Inputs B40 treats 2,858.50 ft (spillway crest) as "the highest water surface the basin can physically hold". With the spillway flowing at 88.4 cfs the pool rises above the crest. As drawn it rises above the berm; on the revised design it reaches ' + f(R['WS60_C2.6']) + ' ft (Section 6). The G-5 HGL sensitivity at S-14/S-15 must be rerun at that elevation.')
B('**The storm drain inflow at S-15 has no energy dissipation of its own. ** [HGL] Pipe Schedule A24 says the maximum velocity is 14.25 ft/s at R14 (60 in RCP, S-14 to S-15, 88.4 cfs, slope 1.608 %; Pipe Schedule row 18). That velocity is computed "on the actual flow area at normal depth". A24 also says "the outfall discharges to the grouted rip-rap apron detailed on Sheet C-9". The only C-9 apron is the emergency spillway apron on the east berm, and it is not at the Line B inflow. This memo deletes it (Section 6). The same workbook models the S-15 exit as submerged, with Kex = 1.00 (Junction Losses row 20, exit velocity 4.5 ft/s). At early stages of the storm, though, the basin is empty, and the 60 in pipe then discharges at up to the normal-depth velocity. The S-15 outfall invert is 2,852.50 ft [HGL Inputs B39], 1.5 ft above the 2,851.00 ft basin floor, so the jet falls onto unprotected floor. No inflow energy-dissipation or scour-protection detail exists on C-6 or C-9. Corrective action: correct A24, check the S-15 exit velocity with an empty basin, and add an inflow apron / dissipation detail at S-15 on C-6 and C-9 (Section 9 item 5).')

H('3.4 QA/QC checklist findings', 2)
B('Item 27 (Tab 3 row 45, Detail 4/C-9, "Weir crest details — emergency spillway … crest elevation matches basin section", initialled PS) checked elevation agreement only. Capacity, freeboard and apron were never checked, and the 0.71 ft / 0.60 ft / 0.59 ft conflict passed. Reopened.')
B('Item 28 (Tab 3 row 46, "side slopes and freeboard match basin plan") is reopened for the same freeboard conflict.')
B('Item 29 (Tab 3 row 47) records "Basin outlet swale section — Section B-B/C-9 — Section present". On C-9, Section B-B is the transverse section through the basin midpoint [IP]. No outlet or overflow swale section exists on the sheet. Reopened.')
B('Item 26 (Tab 3 row 44, "orifice diameter matches HGL worksheet inflow-outflow rating") is not supported. [HGL] contains no outlet rating, and the orifice does not match MDS App. D-2 (Section 3.3). Reopened.')
B('Independent check not evidenced. The C-9 title block and checklist Tab 2 row 16 list Checked-by "JRK". The 08/18/2026 coordination e-mail (Correspondence/DSR_Ph3_internal_design_coordination.eml) records only "C-8, C-9 … MRO checked 08/18", with no back-check by P. Sarwal; C-4 to C-7 got one ("my back-check clear"). The EOR date on the checklist Cover row 30 is blank. The revised C-9 must be checked by someone other than its drafter and dated by the EOR before sealing.')
B('The Transmittal and Clearance Log entry DSR-Ph3-2026-08-21-01 "CLEARED — Basin sized to approved master drainage allocation" means only "released to agency" (Legend). It is not a County clearance of the spillway and must not be cited as one.')

# ---------------- 4. G-4 ----------------
H('4. Can G-4 be answered with what is on the sheet today?  — No')
T(['G-4 element (Yeoman, 10/09/2026)', 'On C-9 today', 'Disposition'], [
    ['Freeboard dimensioning', 'Three conflicting crest-to-WSEL values (0.71 ft detail, 0.60 ft note, 0.59 ft arithmetic). Freeboard measured from the 100-yr WSEL, not from the spillway design water surface. Actual freeboard at design flow is ' + f(R['tob'] - R['crest'] - R['H20_C2.6']) + ' ft.', 'Not answerable. Redesign and dimension (Section 6).'],
    ['Sizing calculations', 'None in the record.', 'New sealed calculation required (Section 9 item 1).'],
    ['Spillway section', 'Plan-type callouts only; no section through the spillway.', 'New section required.'],
    ['Downstream apron / erosion protection', 'Apron 15 ft vs ' + f(R['slopelen']) + ' ft slope length; no toe apron; conflicting armour types; no D50 basis.', 'Redesign (Section 6).'],
], widths=[1.7, 2.9, 2.0])
P('The G-4 response is therefore "Spillway redesigned; see revised Sheets C-6 and C-9 (revision triangle 1) and the Emergency Spillway Sizing Calculation". It is not a note-only response. Owner per [TRK]: Sundial drainage lead (Priya Sarwal). Internal due date 11/22/2026; resubmittal 11/30/2026.')

# ---------------- 5. Amendment ----------------
H('5. Do the revisions trigger an amendment to the accepted Master Drainage Study?  — No, as Sundial\'s finding; CCRFCD confirmation outstanding')
P('Amendment triggers in the record. MDS §4.4 and §7.3 [MDS] and the CCRFCD acceptance letter of 02/28/2022 [FCD] require formal amendment and District re-review before plan approval for any change to: the Table 4-1 allocation (Phase 3 = 6.4 ac-ft); the §5 shared-outfall allowance (Q100 ≤ 78 cfs); tributary area; impervious assumption (Phase 3 = 42 %); hydrologic methodology; storage-indication input; phase boundary; detention basin location; or the outfall cap. TM-22-500041 Public Works Condition 2 [COA] likewise requires District re-review of any deviation from district-accepted parameters before improvement plan approval.')
T(['Parameter', 'Accepted value', 'Revised C-9 (as directed here)', 'Trigger?'], [
    ['Phase 3 allocation', '6.4 ac-ft [MDS Table 4-1; FCD]', '6.4 ac-ft required; ' + f(R['stor'][6][2]) + ' ac-ft provided (average-end-area from the C-9 contour areas)', 'No'],
    ['100-yr WSEL / routed outflow', '2,857.91 ft / 27.9 cfs [MDS D-2]', 'Must be unchanged. The outlet detail is to be corrected to reproduce D-2 with the existing 30 in RCP. Not yet demonstrated: the drawn orifice gives ' + f(R['orif'][3][2]) + ' cfs and the 30 in RCP full-flow capacity is ' + f(R['Qfull30']) + ' cfs, both below 27.9 cfs, and the stub invert is unverified', 'No, only if D-2 is reproduced with the existing pipe. If the pipe must be upsized or the rating changes: YES, formal amendment and CCRFCD re-acceptance before plan approval'],
    ['Spillway crest', '2,858.50 ft / 41.5 cfs [MDS D-2]', 'Unchanged at 2,858.50 ft', 'No'],
    ['Top of berm', '2,859.20 ft [MDS D-2, listed as geometry, no outflow]', 'Raised to 2,860.30 ft; a 2,860.30 ft row is added to the C-9 storage table (geometry only, no change to D-2 storage or outflow up to 2,858.50 ft)', 'No (Sundial finding; listed for CCRFCD confirmation). Not an allocation, outfall, tributary, impervious, methodology, storage-indication input, boundary or location item; storage below 2,857.91 ft and the routed result are unchanged.'],
    ['Basin location', 'Parcel "E" [MDS App. E]', 'Parcel "E"', 'No'],
    ['Shared outfall cap', 'Q100 ≤ 78 cfs [MDS §5.2; FCD]', 'Unchanged; the spillway is inactive up to the 100-yr WSEL', 'No'],
], widths=[1.3, 1.7, 2.2, 1.4])
P('The preliminary detention worksheet is not used. [PRE] (09/25/2026, "PRELIMINARY — internal working file") departs from the accepted study on every amendment trigger:')
B('Impervious cover 65 % vs 42 % accepted [MDS Table 4-1].')
B('100-yr 6-hr depth 2.42 in from the "current" atlas vs 2.38 in accepted [MDS §3.1].')
B('Sub-basins A–E (40.0 ac) vs 3A–3D [MDS App. B].')
B('Tributary: a 66.5 ac composite (40.0 ac onsite + 26.5 ac offsite) is routed to the Phase 3 basin. The MDS takes the ~38 ac offsite tributary in at the Phase 1 north boundary and accounts for it in App. C [MDS §2.3].')
B('Peak inflow 32.1 cfs vs 88.4 cfs [MDS App. C-2].')
B('Release 6.0 cfs vs 27.9 cfs [MDS D-1]; 100-yr 24-hr routing governing vs the MDS 6-hr peak basis [MDS App. A].')
B('Required storage 8.1 ac-ft vs 6.4 ac-ft.')
P('Carrying any of those values onto C-9 would be a departure that must be preceded by an accepted amendment [MDS §7.3; FCD]. That cannot be accepted ahead of the 11/30/2026 resubmittal. The prelim worksheet stays internal and is not transmitted.')
P('Who decides. Only CCRFCD can accept or require an amendment [FCD p.2, "Amendments"; MDS §7.3; COA Public Works Condition 2]. The finding above is Sundial\'s engineering position, and it is not a District concurrence. None of the following is RFCD concurrence:')
B('Dale Yeoman\'s remark at the 06/22/2026 pre-app meeting that no fresh hydrology submittal is needed "so long as the Phase 3 improvement plans match the volumes and outfall configuration" (Meeting Notes/DSR_Ph3_PreApp_Meeting_Notes.docx). He is the County plans examiner, not the District, and the remark was conditional.')
B('The "CLEARED" entries in the Transmittal and Clearance Log, which mean only "released to agency".')
P('Tracker Outstanding Item 8, "RFCD confirmation of no changes to accepted Phase 3 detention allocation" (owner M. Braddock, due 11/13/2026), has not been sent. Nothing in the files shows a request to the District. Item 8 therefore stays OPEN. A written confirmation request goes to Timothy L. Anders, PE, Senior Engineer, CCRFCD Development Review (tanders@ccrfcd.org, (702) 685-0000 ext. 214). It will list:')
B('the berm raise from 2,859.20 ft to 2,860.30 ft and the new storage-table row;')
B('the spillway relocation to the south berm and lengthening to 60 ft, crest unchanged at 2,858.50 ft;')
B('the overflow route to Windmill Ln.;')
B('the outlet correction to reproduce App. D-2, with the field-verified stub invert;')
B('the statement that Table 4-1, the D-2 storage/outflow up to 2,858.50 ft and the 78 cfs cap are unchanged.')
P('Item 8 closes only on the District\'s written reply. If the District says any item is an amendment, the plan revision stops and the amendment goes forward under MDS §7.3 before plan approval.')

exec(open('/tmp/w/part2.py').read())
