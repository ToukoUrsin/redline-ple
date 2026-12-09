# Memo body - executed inside build_memo.py (has v, v2, v3, v4, f, P, PR, B, N, H, T)
IP = 'Improvement Plans C-1–C-9 (DSR_Ph3_Improvement_Plans_C1-C9.pdf, 08/21/2026)'
MDS = 'Master Drainage Study Rev. 1, Feb. 2022 (DSR_Master_Drainage_Study.pdf)'
FCD = 'CCRFCD acceptance letter 02/28/2022 (FCD_MDS_Acceptance_Letter.pdf)'
CMT = 'CC-PW 1st-review comments 10/09/2026 (CC-PW_1stReview_Comments_10092026.pdf)'
PH2 = 'CC-PW Phase 2 comments 09/28/2022 and 12/14/2022 (CC-PW_Ph2_Comments_1st_2nd.pdf)'
QC = 'QA/QC checklist 08/18/2026 (DSR_Ph3_QAQC_Checklist.xlsx)'
HGL = 'Storm Drain HGL workbook 07/2026 (DSR_Ph3_StormDrain_HGL.xlsx)'
HYD = 'Hydrology Worksheet 07/2026 (DSR_Ph3_Hydrology_Worksheet.xlsx)'
PRE = 'Preliminary detention calc 09/25/2026 (DSR_Ph3_Detention_Calc_prelim.xlsx)'
FM = 'Final map check print FM-26-100290, Sheet 4 (DSR_Ph3_FinalMap_FM-26-100290_checkprint.pdf)'
CALC = 'Sundial check script /filesystem/work/spillway_values.py (output in spillway_values_output.txt)'

P('SUNDIAL ENGINEERING & SURVEY', bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space=0)
P('4720 South Rainbow Boulevard, Suite 210 · Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874', size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space=10)
P('MEMORANDUM', bold=True, size=14, space=8)

hdr = d.add_table(rows=0, cols=2)
for a, b in [('TO:', 'Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148'),
             ('FROM:', 'Max Braddock, Project Manager — Sundial Engineering & Survey'),
             ('CC:', 'Lee Chastain (Callaway Land Partners); Jonathan R. Kessler, PE, Engineer of Record / Principal-in-Charge; Priya Sarwal, EIT (grading & drainage lead); M. Reyes-Ojeda (drafter of record); Project file 2201-03'),
             ('DATE:', '10/31/2026'),
             ('RE:', 'Desert Sage Ranch Phase 3 (Job 2201-03; IP-26-100288 / FM-26-100290) — CC-PW Comment G-4, Emergency Spillway on Sheet C-9: adequacy as drawn, master-study amendment question, required content of revised C-9, and overflow destination')]:
    c = hdr.add_row().cells
    c[0].text = ''; r = c[0].paragraphs[0].add_run(a); r.bold = True
    c[1].text = b
    c[0].width = Inches(0.8); c[1].width = Inches(6.0)
P('')

H('1. Bottom line', 1)
P('Dale Yeoman’s comment G-4 (' + CMT + ') asks for freeboard dimensioning, sizing calculations, a spillway section and downstream apron / erosion protection for the emergency spillway on Sheet C-9, “consistent with the RFCD Hydrologic Criteria and Drainage Design Manual.” I checked the spillway against the improvement plans and QA/QC checklist (Design-Drafting), the master drainage study, hydrology, storm drain HGL and preliminary detention workbooks (Reports-Studies), and the Phase 2 comment letters and the CCRFCD acceptance letter (Correspondence/Agency). My dispositions:')
T(['#', 'Question', 'Disposition'], [
    ['1', 'Does the spillway as drawn hold up?',
     'NO. The 20 ft weir at crest 2,858.50 ft can pass at most ' + f(v['Qcap_tob']) + ' cfs before water reaches the top of berm at 2,859.20 ft. That is ' + f(v['Qcap_pct']) + ' % of the 88.4 cfs Phase 3 routed peak inflow. With the outlet blocked, the water surface reaches ' + f(v['WS_blocked']) + ' ft and overtops the berm by ' + f(v['over_tob_blocked']) + ' ft. Even with the outlet releasing the full study rating, the berm is still overtopped by ' + f(v['over_tob_D2']) + ' ft. The spillway (C-9) and the dependent sheet work (C-6 basin grading, the C-9 outlet detail, S-15 / Line B tailwater) are ON HOLD until redesigned as directed in Section 5.'],
    ['2', 'Can G-4 be answered with what is on the sheet today?',
     'NO. C-9 has no spillway design discharge, no hydraulic calculation, no spillway section, no freeboard above the spillway flow depth, no protection on the 3H:1V exterior face, and an apron that cannot reach grade as dimensioned. Its two clearance figures for crest above the 100-year water surface also disagree (0.71 ft vs 0.60 ft; the correct value is 0.59 ft). A written response alone would be rejected. G-4 needs a redesigned spillway, a revised C-9 and a sealed calculation.'],
    ['3', 'Do the revisions trigger an amendment to the accepted master study?',
     'NO. The revision I am directing does not change the Table 4-1 allocation (6.4 ac-ft), the Section 5 outfall cap (Q100 ≤ 78 cfs), the tributary breakdown, the phase boundaries or the basin location. It also conforms the outlet to the study’s own Appendix D-2 rating. Under MDS §4.4/§7.3, the FCD letter and Dale’s 06/22/2026 pre-application statement, it needs no amendment and no fresh RFCD submittal. The 09/25/2026 preliminary detention calc (65 % impervious, 8.1 ac-ft, 6.0 cfs phase release) WOULD trigger an amendment. It is withdrawn and must not be used in the C-9 revision or the G-3 response.'],
    ['4', 'What must the spillway detail and basin notes say on the revised C-9?',
     'Crest stays at 2,858.50 ft. Crest length increases to 60 ft. Top of berm is raised to 2,860.20 ft. The design spillway discharge is 88.4 cfs with the outlet blocked, giving a flow depth of ' + f(v3['H_new_C26']) + ' ft, a water surface of ' + f(v3['WS_new_C26']) + ' ft and a dimensioned freeboard of ' + f(v3['fb_new']) + ' ft. The detail must show continuous protection from the crest down the exterior face to a sized apron, the outlet must reproduce the D-2 rating, and the notes must be corrected. Full text is in Section 5.'],
    ['5', 'Where does the overflow end up once it leaves the berm?',
     'As drawn, it leaves the east berm onto ground at about 2,853.00 ft. That ground lies between Lots 51/52/57/58 (east of Parcel “E”), and no drawn channel, grading or easement carries the flow. C-9 states it “exits at Windmill Ln. gutter line”: in other words, into the public Windmill Lane street gutter, not into the shared outfall or the CCRFCD regional facility. G-6 already cites that gutter for exceeding the half-street spread criterion at the Windmill Ln./Desert Sage Pkwy. low point. The revised C-9/C-6 must carry the overflow in a defined, lined channel inside Parcel “E” to Windmill Lane, and the 88.4 cfs must be included in the G-6 street-capacity check (Section 6).'],
], widths=[0.3, 1.7, 4.8])

H('2. Records worked', 1)
for t in [
    IP + ' — Sheet C-1 general notes; C-6 basin plan callouts and notes; C-7 pad elevations; C-9 storage table, Sections A–A′/B–B′, spillway, outlet and access-ramp details, and Basin Notes.',
    QC + ' — Tab 3 items 26–29 and 32 (outlet, weir, basin section, outlet swale, embankment section) and Tab 4 base-file sources.',
    MDS + ' — §2.1, §2.3, §2.4, §3, §4.3–4.4 (Table 4-1), §5.1–5.3, §6, §7.3, Appendices B-3, C-2, D-1, D-2 and E.',
    HYD + ' and ' + HGL + ' (the storm drain worksheets), plus ' + PRE + ', which is the “revised detention check” Priya opened on 10/16/2026.',
    PH2 + ' — Phase 2 first-round G-3 (“freeboard … minimum of 1.0 ft above the design HGL and shall be dimensioned”) and second-round resolution; Phase 2 response matrix (DSR_Ph2_Comment_Response_Matrix.xlsx).',
    FCD + ' — acceptance of the allocations, the 78 cfs cap, and the amendment requirement.',
    'Supporting records: ' + FM + '; Phase 2 As-Builts (DSR_Ph2_AsBuilts.pdf); Pre-application meeting notes 06/22/2026; Weekly meeting notes; Resubmittal tracker 10/31/2026; TM-22-500041 Conditions of Approval 03/14/2022 (Condition 2); Engineer’s Estimate 10/10/2026.',
]:
    B(t)
P('The CCRFCD Hydrologic Criteria and Drainage Design Manual named in G-4 is not in the project files. Its emergency-spillway design-discharge and freeboard clauses therefore cannot be quoted here. The 1.0 ft minimum freeboard used below is the value recorded in the C-9 Basin Notes (“CCRFCD minimum freeboard requirement of 1.0 foot”) and in Dale’s Phase 2 comment G-3. The drainage lead must cite the manual sections by number in the G-4 calculation (Section 7, item 1).', italic=True)

H('3. Record values used', 1)
P('All values are taken as recorded. Computed values are carried at full precision with no intermediate rounding (' + CALC + ').')
T(['Item', 'Value', 'Source record'], [
    ['Basin bottom', '2,851.00 ft (NAVD 88)', IP + ', C-6 callouts; C-9 storage table'],
    ['100-year water surface (WSEL)', '2,857.91 ft', 'C-6, C-9; MDS App. D-2'],
    ['Emergency spillway crest', '2,858.50 ft', 'C-6; C-9 spillway detail; MDS App. D-2'],
    ['Top of berm', '2,859.20 ft', 'C-6; C-9 Sections A–A′ and Basin Notes'],
    ['Weir length / width (flow direction)', '20 ft / 6 ft', 'C-9 spillway detail'],
    ['Weir surface', '12 in × 18 in articulated concrete block over geotextile', 'C-9 spillway detail'],
    ['Downstream apron', '15 ft × 20 ft grouted rip-rap, D50 = 12 in, “weir toe to natural grade … at elevation 2,853.00 ft”', 'C-9 spillway detail'],
    ['Rip-rap standard', 'Clark County Standard Drawing SD-402 (drawing itself not in project files)', 'C-6 Notes'],
    ['Exterior berm slope', '3H:1V', 'C-6 callouts'],
    ['Phase 3 routed peak inflow to basin', '88.4 cfs', 'MDS App. C-2 and D-1; ' + HYD + ' Peak Flows B13; ' + HGL + ' Pipe Schedule R14'],
    ['Accepted outlet rating (stage–outflow)', '2,853.00 ft 4.9 cfs; 2,855.00 ft 12.6 cfs; 2,857.00 ft 23.1 cfs (“orifice + weir”); 2,857.91 ft 27.9 cfs; 2,858.50 ft 41.5 cfs', 'MDS App. D-2'],
    ['Outlet as detailed', 'Single 12 in high × 18 in wide orifice, invert 2,851.00 ft, centre 2,851.50 ft; 30 in RCP at 0.25 %', 'C-9 outlet detail and Section A–A′'],
    ['Existing outfall stub invert', '2,850.75 ft “per Phase 2 as-builts”', 'C-6 callouts'],
    ['Phase 3 allocation', '6.4 ac-ft (bottom to WSEL)', 'MDS Table 4-1; ' + FCD],
    ['Shared outfall cap', 'Q100 ≤ 78 cfs, full 140 ac', 'MDS §5.2; ' + FCD],
    ['Minimum freeboard', '1.0 ft, dimensioned, above the design water surface', 'C-9 Basin Notes; ' + PH2 + ' (Ph 2 G-3)'],
    ['Lowest Phase 3 pad (SE quadrant)', '2,862.0 ft', 'C-7 grading callouts'],
    ['Parcel “E” area; abutting lots', '2.04 ac; Lots 47–50, 53–56 (west), 51, 52, 57, 58 (east), Line B corridor and Windmill Lane (south)', FM],
    ['S-15 rim (Line B basin inflow)', '2,859.20 ft; tailwater 2,857.91 ft; sensitivity case 2,858.50 ft', HGL + ', Inputs B36–B40 and HGL Summary row 20'],
    ['g; Manning n', '32.2 ft/s²; 0.013', HGL + ', Junction Losses A26; Inputs B28'],
], widths=[1.8, 2.4, 2.6])

H('4. Checks of the spillway as drawn', 1)
H('4.1 Storage table and allocation (G-3 tie-in)', 2)
P('Average-end-area storage computed from the C-9 contour areas: ' + f(v['stor_wsel_acft']) + ' ac-ft at 2,857.91 ft (≥ 6.4 ac-ft allocated; margin ' + f(v2['margin_acft']) + ' ac-ft = ' + f(v2['margin_cf']) + ' cf), ' + f(v['stor_crest_acft']) + ' ac-ft at the crest and ' + f(v['stor_tob_acft']) + ' ac-ft at the top of berm. These reproduce the C-9 table (6.40 / 7.12 / 8.02 ac-ft) and MDS App. D-2. The allocation is provided. The storage volume is not the problem.')
H('4.2 Vertical clearances', 2)
B('Crest − WSEL = 2,858.50 − 2,857.91 = ' + f(v['crest_minus_wsel']) + ' ft. The C-9 spillway detail says “0.71′” and the C-9 Basin Notes say “0.60′”. Both are wrong, and they disagree with each other.')
B('Top of berm − crest = 2,859.20 − 2,858.50 = ' + f(v['tob_minus_crest']) + ' ft. This is the total head available over the weir before the berm overtops.')
B('The 1.29 ft “freeboard” in the C-9 Basin Notes is measured from the still-water WSEL. Because the spillway is the design overflow, freeboard must be measured above the spillway design-flow water surface (Ph 2 G-3: “1.0 ft above the design HGL … dimensioned”). On that basis, freeboard as drawn is negative (4.3).')
H('4.3 Weir capacity (broad-crested weir, Q = C·L·H^1.5)', 2)
P('I used the theoretical upper-bound coefficient C = √g·(2/3)^1.5 = ' + f(v['Cmax']) + ' ft^0.5/s (critical depth on the crest, zero losses) so that no allowance favours the drawn design. The common design value C = 2.6 is also shown.')
T(['Case', 'Q over weir (cfs)', 'Head H (ft)', 'Water surface (ft)', 'vs. top of berm 2,859.20 ft'], [
    ['Capacity at top of berm, C = ' + f(v['Cmax']), f(v['Qcap_tob']), f(v['tob_minus_crest']), '2,859.20', '0 ft freeboard; ' + f(v['Qcap_pct']) + ' % of 88.4 cfs'],
    ['Capacity at top of berm, C = 2.6', f(v3['Qcap_exist_C26']), f(v['tob_minus_crest']), '2,859.20', '0 ft freeboard'],
    ['Outlet blocked, 88.4 cfs, C = ' + f(v['Cmax']), '88.4', f(v['H_blocked']), f(v['WS_blocked']), 'OVERTOPS by ' + f(v['over_tob_blocked']) + ' ft'],
    ['Outlet blocked, 88.4 cfs, C = 2.6', '88.4', f(v3['H_exist_C26']), f(v3['WS_exist_C26']), 'OVERTOPS by ' + f(v3['WS_exist_C26'] - 2859.20) + ' ft'],
    ['Outlet at MDS D-2 rating (41.5 cfs), net ' + f(v['Q_net_D2']) + ' cfs, C = ' + f(v['Cmax']), f(v['Q_net_D2']), f(v['H_D2']), f(v['WS_D2']), 'OVERTOPS by ' + f(v['over_tob_D2']) + ' ft'],
    ['Outlet as detailed, Cd = 1.0 upper bound (' + f(v2['Qorif_Cd1_crest']) + ' cfs), net ' + f(v2['Q_net_orif']) + ' cfs', f(v2['Q_net_orif']), f(v2['H_orif']), f(v2['WS_orif']), 'OVERTOPS by ' + f(v2['over_tob_orif']) + ' ft'],
], widths=[2.3, 0.9, 1.1, 1.1, 1.4])
P('Cross-checks: (a) Taking peak inflow coincident with peak stage is not unduly conservative here. The storage between the crest and the top of berm is only ' + f(v['vol_crest_tob_cf']) + ' cf; at the blocked-outlet excess of 88.4 − ' + f(v['Qcap_tob']) + ' cfs it fills in about ' + f(v['vol_crest_tob_cf'] / (88.4 - v['Qcap_tob']) / 60) + ' min, far shorter than the 100-year, 24-hour hydrograph. (b) The weir length that would just pass 88.4 cfs at zero freeboard is ' + f(v['L_zero_fb']) + ' ft (C = ' + f(v['Cmax']) + ') or ' + f(v3['L_C26_zero_fb']) + ' ft (C = 2.6), against 20 ft drawn. (c) With the berm held at 2,859.20 ft, the only way to get 1.0 ft of freeboard is to set the crest at the WSEL (H = 0.29 ft). That would need a ' + f(v['L_crest_at_wsel_1ft_fb']) + ' ft crest, longer than the 195 ft east berm. A berm raise is therefore unavoidable.')
P('Finding: the spillway does not hold up. It cannot pass the Phase 3 100-year inflow, or even the excess over the accepted outlet rating, without overtopping the berm. The berm is compacted fill (C-9). The overtopped face is the unprotected 3H:1V exterior slope above Lots 51/52/57/58.', bold=True)
H('4.4 Outlet works feeding the spillway check', 2)
B('The C-9 single 12 in × 18 in orifice cannot produce the accepted D-2 rating. Between 2,853.00 ft and 2,857.91 ft an orifice’s discharge scales with √h, by a factor of ' + f(v['ratio_orifice']) + '; D-2 increases by a factor of ' + f(v['ratio_D2']) + '. To match D-2 the orifice coefficient would have to be ' + f(v['Cd_req_2853']) + ' at 2,853.00 ft and ' + f(v['Cd_req_wsel']) + ' at 2,857.91 ft. Neither is physically consistent with a sharp-edged orifice (≈ 0.6). D-2 itself calls the 2,857.00 ft stage “orifice + weir”, and C-9 shows no weir. At Cd = 0.6 the drawn orifice releases ' + f(v3['Qorif_Cd06_wsel']) + ' cfs at the WSEL vs 27.9 cfs in D-2, and ' + f(v3['Qorif_Cd06_crest']) + ' cfs at the crest vs 41.5 cfs in D-2.', 'Non-conformance with the accepted study. ')
B('Releasing less than D-2 means the 100-year routing in MDS App. D no longer applies to the basin as drawn. The 100-year water surface would rise above 2,857.91 ft and could reach the crest, so the spillway would operate in the design storm and discharge outside the shared outfall. The fix is to conform the outlet to D-2 (Section 5), not to amend the study.', 'Consequence. ')
B('The 30 in RCP at 0.25 % has a Manning full-flow capacity of ' + f(v['Q30_full']) + ' cfs (n = 0.013), below the 27.9 cfs D-2 release at the WSEL. It can only carry D-2 under pressure flow. That depends on the hydraulic grade line in the receiving shared conveyance at the stub, and no file records it. The adequacy of the 30 in outfall therefore cannot be evaluated from the files.', 'Outfall pipe. ')
B('C-6 cites the 2,850.75 ft stub invert “per Phase 2 as-builts”. The Phase 2 As-Builts (RD-2) record the Phase 2 trunk SD-1 to SD-12 only and contain no 30 in stub at the SW corner. The only 2,850.75 ft in that record is the as-built road grade of Roadway A at Sta. 10+00 on the temporary construction stub (RD-3/RD-5). The outfall stub invert is unverified.', 'Stub invert. ')
H('4.5 Apron and erosion protection', 2)
B('The drop from crest 2,858.50 ft to grade 2,853.00 ft is ' + f(v['drop']) + ' ft. On the 3H:1V exterior face that is ' + f(v['run_h']) + ' ft horizontal (' + f(v['run_slope']) + ' ft along the slope), or ' + f(v['run_plus_crest']) + ' ft including the 6 ft crest. The detail protects only the 6 ft crest (ACB) and a 15 ft apron. It does not show the chute down the face, and a 15 ft apron cannot both start at the weir toe and end at grade on a 16.5 ft run.')
B('There is no velocity or rock-sizing calculation. Flow passes the crest at critical depth ' + f(v['yc']) + ' ft and ' + f(v['Vc']) + ' ft/s (88.4 cfs on 20 ft) and accelerates down a 5.5 ft fall. D50 = 12 in grouted is asserted, not derived.')
B('The rock specification conflicts across records: “grouted rip-rap” on C-9, “rip-rap per SD-402” on C-6, and Engineer’s Estimate item 2.42 “Riprap, D50 = 12 inches, on filter fabric”, 500 SY (ungrouted). The 15 ft × 20 ft apron is ' + f(v4['apron_SY']) + ' SY.')
B('The “natural grade … 2,853.00 ft” rests on the 03/2021 aerial topography, which was not re-flown for Phase 3 (' + QC + ', Tab 4 item 3).')
H('4.6 QA/QC checklist', 2)
P('The checklist cleared these items on 08/18/2026 (PS). Each clearance was wrong or did not test the item, and none of them may be carried into the resubmittal QA/QC:')
B('Item 27 (Detail 4/C-9, weir) checked only that the crest elevation matched the basin section. Capacity, freeboard and apron were not checked.')
B('Item 26 says the outlet “orifice diameter matches HGL worksheet inflow-outflow rating”. The orifice is rectangular, and the HGL workbook contains no outflow rating. The check had nothing to compare against.')
B('Item 29 clears a “Basin outlet swale section B-B/C-9”. Section B–B′ on C-9 is the transverse basin section; no outlet or overflow swale section exists anywhere in the set.')
B('Item 28 says freeboard “match[es] basin plan”. It matches only the still-water 1.29 ft figure.')
H('4.7 Storm drain worksheets', 2)
B('The HGL workbook sensitivity note (Inputs B40) treats 2,858.50 ft as “the highest water surface the basin can physically hold”. That is incorrect: with the spillway flowing, the basin stage reaches ' + f(v['WS_blocked']) + ' ft as drawn. S-15’s rim is set at the top of berm (2,859.20 ft). Line B / S-15 tailwater must be re-run at the revised spillway design water surface (Section 5, S-15 / Line B note).')
B('The workbook also says the R14 outfall “discharges to the grouted rip-rap apron detailed on Sheet C-9” (Pipe Schedule A24). The only apron on C-9 is the spillway apron outside the east berm. No energy dissipation is detailed at the S-15 inflow. The workbook states both that the 60 in outlet “runs full and submerged” (Inputs B39) and that “no reach is surcharged” (HGL Summary A22). The drainage lead must reconcile this under G-5.')
B('The Hydrology Worksheet carries the accepted basis unchanged: sub-basins 3A–3D, 40.0 ac, area-weighted impervious cover ' + f(v['imp_weighted']) + ' % (the worksheet displays 42 %), and 88.4 cfs routed inflow. It is consistent with MDS App. B-3/C-2.')

H('5. Required content of the revised Sheet C-9 (and C-6)', 1)
P('This is the redesign I am directing to the drainage lead. It is the single disposition for G-4. It keeps every accepted master-study parameter. It is sized for the 88.4 cfs Phase 3 routed peak inflow with the outlet fully blocked, using the lower design coefficient C = 2.6 so that the result does not depend on the upper-bound coefficient.')
T(['Parameter', 'Revised value', 'Basis / check'], [
    ['Spillway crest', '2,858.50 ft (unchanged)', 'Keeps the D-2 crest stage and the ' + f(v['crest_minus_wsel']) + ' ft clearance above the 100-yr WSEL; storage and routing unchanged'],
    ['Crest length (along berm)', '60 ft', 'Fits on the 195 ft east berm (C-9 Section B–B′)'],
    ['Spillway design discharge', '88.4 cfs, outlet blocked', 'MDS App. C-2/D-1 routed Phase 3 peak inflow'],
    ['Flow depth over crest', f(v3['H_new_C26']) + ' ft (C = 2.6); ' + f(v3['H_new_Cmax']) + ' ft at C = ' + f(v['Cmax']), 'H = (Q/(C·L))^(2/3)'],
    ['Spillway design water surface', f(v3['WS_new_C26']) + ' ft', 'Crest + H'],
    ['Top of berm (entire basin perimeter)', '2,860.20 ft (raise of 1.00 ft)', 'Minimum required ' + f(v3['TOB_min_new']) + ' ft = design WS + 1.0 ft'],
    ['Freeboard above spillway design WS', f(v3['fb_new']) + ' ft (dimension on detail)', '≥ 1.0 ft (C-9 Basin Notes; Ph 2 G-3). Holds for any C ≥ ' + f(v4['C_min_for_1ft_fb_L60_TOB2860p20'])],
    ['Freeboard above 100-yr WSEL (still water)', f(v3['fb_new_vs_wsel']) + ' ft', '2,860.20 − 2,857.91'],
    ['Unit discharge on crest', f(v3['q_unit']) + ' cfs/ft', '88.4 / 60'],
    ['Lowest Phase 3 pad above spillway WS', f(v4['pad_min_minus_WSnew']) + ' ft', '2,862.0 ft (C-7) − ' + f(v3['WS_new_C26']) + ' ft'],
], widths=[2.0, 2.2, 2.6])
P('Spillway detail (C-9) must show:', bold=True)
for t in [
    'A full spillway cross-section and profile: crest 2,858.50 ft × 60 ft × 6 ft; the spillway design WS ' + f(v3['WS_new_C26']) + ' ft; top of berm 2,860.20 ft; a dimensioned freeboard of ' + f(v3['fb_new']) + ' ft; and the design discharge 88.4 cfs with “outlet blocked” stated.',
    'Continuous erosion protection from the upstream edge of the crest, down the full 3H:1V exterior face (' + f(v['run_h']) + ' ft horizontal for the ' + f(v['drop']) + ' ft drop to 2,853.00 ft), and onto a terminal apron. Each element (ACB class, rock D50, thickness, grout or filter, toe cutoff) must be sized in the G-4 calculation from computed chute and toe velocities to the RFCD Manual and SD-402, with those clauses cited. One rock specification is to be used consistently on C-6, C-9 and Engineer’s Estimate item 2.42.',
    'Delete “0.71′ above 100-year water surface”. State: crest 0.59 ft above the 100-year WSEL 2,857.91 ft.',
    'Replace the “design overflow discharge” callout with the defined overflow route in Section 6 (channel section, grade, lining, Parcel “E” limits, outfall point).',
    'Field-verify the 2,853.00 ft grade at the spillway toe by ground survey. The 03/2021 aerial is not to be relied on for the toe elevation.',
]:
    N(t)
P('Basin Notes (C-9), C-6 callouts and the rest of C-9 must be revised to:', bold=True)
for t in [
    'Top of berm 2,860.20 ft everywhere it appears (C-6 callouts, Section A–A′, B–B′, storage table row, outlet headwall “wall top”, access ramp). The ramp from the top of berm at 6 % lengthens by ' + f(v4['ramp_extra_len_ft']) + ' ft.',
    'A freeboard note replacing the 1.29 ft statement: “Freeboard: ' + f(v3['fb_new']) + ' ft from spillway design water surface ' + f(v3['WS_new_C26']) + ' ft (88.4 cfs, outlet blocked) to top of berm 2,860.20 ft; 2.29 ft from 100-year WSEL 2,857.91 ft.”',
    'A crest note: “Emergency spillway crest 2,858.50 ft, 0.59 ft above the 100-year WSEL and 1.70 ft below top of berm.”',
    'The G-3 basin summary block: 6.4 ac-ft allocated (MDS Table 4-1, Rev. 1 Feb. 2022, accepted by CCRFCD 02/28/2022); ' + f(v['stor_wsel_acft']) + ' ac-ft provided at 2,857.91 ft; storage to the new top of berm extended to the 2,860.20 ft contour.',
    'Outlet detail conformed to the MDS D-2 multi-stage rating, with a stage–discharge table on C-9 that reproduces 4.9 / 12.6 / 23.1 / 27.9 / 41.5 cfs at 2,853.00 / 2,855.00 / 2,857.00 / 2,857.91 / 2,858.50 ft. This adds the weir stage D-2 calls for. The headwall top is raised to 2,860.20 ft.',
    'The 30 in outfall: a pressure-flow check at the D-2 release using the receiving-conveyance HGL at the stub, and a surveyed (potholed) stub invert replacing the unsupported “per Phase 2 as-builts” citation.',
    'S-15 / Line B: the top of S-15 is set no lower than ' + f(v3['S15_rim_min']) + ' ft (design WS + 0.5 ft per the HGL workbook criterion), and the HGL workbook is re-run with tailwater ' + f(v3['WS_new_C26']) + ' ft. At the current 2,859.20 ft rim the clearance would be ' + f(v3['S15_fb_at_2859p20']) + ' ft. Show the S-15 inflow energy dissipation on C-9.',
    'Retain the HOA ownership/maintenance note, and add the spillway lining and overflow channel to the maintained appurtenances.',
]:
    N(t)
P('Footprint check (survey to confirm on C-6). Using the C-6 top-of-berm dimensions of 293 ft × 195 ft, a 1.0 ft raise with 4H:1V interior and 3H:1V exterior slopes to 2,853.00 ft grade gives an exterior footprint of ' + f(v5['ext_footprint_raised_sf']) + ' sf = ' + f(v5['ext_footprint_raised_ac']) + ' ac (rectangular approximation), against Parcel “E” at 2.04 ac (' + FM + '). That leaves ' + f(v5['parcelE_residual_ac']) + ' ac for the overflow channel and perimeter. The fit is tight. Survey must close the revised toe-of-slope and channel within the Parcel “E” lines on C-6 before C-9 is released. The parcel lines are not to be moved to make it fit, because any change to the map geometry is a separate final-map issue.')

H('6. Where the overflow goes', 1)
B('As drawn: the spillway is on the east berm (C-6). Final map Sheet 4 puts Lots 51, 52, 57 and 58 directly east of Parcel “E”, Lots 59–60 and the Line B corridor to the south, and Windmill Lane along the south boundary. C-9 says the flow “spreads to downstream open swale in Common-Area Parcel ‘E’ and exits at Windmill Ln. gutter line”. No such swale is graded or sectioned on C-6 or C-9. QA/QC item 29 refers to a section that does not exist. The final map grants no drainage easement over the adjoining lots (only the Parcel “D” 15 ft easement). As drawn, the overflow runs uncontrolled from the east toe toward Lots 51/52/57/58 and then south into the public Windmill Lane gutter.')
B('It does not go to the shared outfall. The MDS fixes the site’s discharge to the CCRFCD regional facility at the single shared outfall at the SW corner (§2.4, §5.1, App. E). The spillway path bypasses that outfall and puts flow into a County street.')
B('The receiving gutter is already deficient. CC-PW comment G-6 states that the gutter spread at the Windmill Ln./Desert Sage Pkwy. low point “appears to exceed the half-street width criterion”. The site falls to the southwest (MDS §2.1), so gutter flow entering Windmill Lane east of the basin heads toward that low point. The files contain no Windmill Lane gutter profile or downstream street-drainage record, so the path past the low point cannot be traced from the files.')
P('Disposition: the revised C-6/C-9 must carry the 88.4 cfs overflow in a dimensioned, lined trapezoidal channel. The channel runs from the spillway apron south within Parcel “E”, with no flow onto any lot, to a defined connection at the Windmill Lane right-of-way. The drainage lead must add 88.4 cfs to the Windmill Lane flow in the G-6 inlet/spread calculation, and the County must accept that connection through the G-4/G-6 responses. If the G-6 check shows Windmill Lane cannot take the flow within the spread criterion, the G-6 inlet revision must provide the capacity. The spillway overflow route is not to be released without it.', bold=True)

H('7. Master-study amendment', 1)
P('Governing rule: MDS §4.4 and §7.3 and the ' + FCD + ' require a formal amendment and District re-review before construction-plan approval for any change to the Table 4-1 allocations, the 78 cfs outfall cap, tributary area, impervious assumption, hydrologic methodology, storage-indication input, phase boundary, detention basin location or the cap itself. TM-22-500041 Condition 2 likewise requires district re-review of “any proposed deviation from district-accepted parameters”. At the 06/22/2026 pre-application meeting, Dale confirmed that plans matching the accepted volumes and outfall configuration need no fresh RFCD hydrology submittal (Pre-App notes §3.2).')
B('The Section 5 revision changes none of those parameters. The allocation stays 6.4 ac-ft below 2,857.91 ft, the outlet is brought to the accepted D-2 rating, the cap and the outfall location are unchanged, and the basin stays in Parcel “E”. Raising the berm and lengthening the spillway affect only the above-crest exceedance condition. Disposition: no amendment and no RFCD submittal. Tracker Outstanding Item 8 (“RFCD confirmation”) closes on the G-3 reconciliation table. A District call is not required.', 'Spillway/G-4 revisions: ')
B('That workbook departs from the accepted basis on every amendment trigger: current-manual rainfall of 2.42 in vs 2.38 in; 65 % impervious vs 42 %; a 66.5 ac composite including 26.5 ac of offsite area that MDS §2.3 routes through Phase 1; a phase-specific 6.0 cfs release that MDS §5.3 and the FCD letter prohibit; and 8.1 ac-ft required vs 6.4 ac-ft allocated. Its 8.1 ac-ft also exceeds the basin’s entire structural volume of ' + f(v['stor_tob_acft']) + ' ac-ft. Its sub-basin peaks sum to ' + f(v['prelim_subQ_sum']) + ' cfs on 40.0 ac, inconsistent with its own 32.1 cfs composite peak. The workbook is unreviewed (“PRELIMINARY — internal working file”). Adopting it would be an amendment requiring District acceptance before plan approval. Disposition: it is withdrawn, it is not cited in the G-3 or G-4 responses, and the C-9 revision is built on the accepted MDS only.', '09/25/2026 preliminary detention calc: ')

H('8. Hold, notices and close-out list', 1)
T(['#', 'Action', 'Owner', 'Due'], [
    ['1', 'Sealed G-4 calculation: weir rating at 60 ft, design WS and freeboard, chute/apron velocities and rock/ACB sizing, overflow-channel hydraulics; cite the RFCD Manual and SD-402 clauses (not in project files)', 'Sundial drainage lead; sealed by J. R. Kessler, PE', '11/22/2026'],
    ['2', 'Revise C-9 spillway detail, Basin Notes, sections, storage table and outlet detail; revise C-6 berm, ramp, spillway and overflow channel per Sections 5–6', 'Drainage lead / M. Reyes-Ojeda', '11/22/2026'],
    ['3', 'Outlet re-design to reproduce MDS D-2 rating; 30 in RCP pressure-flow check (needs receiving-conveyance HGL, which is absent from the files)', 'Drainage lead', '11/22/2026'],
    ['4', 'Pothole/survey the SW-corner 30 in stub invert; field-verify 2,853.00 ft grade at spillway toe; close revised footprint within Parcel “E”', 'Sundial survey (M. Halvorsen, PLS)', '11/13/2026'],
    ['5', 'Re-run HGL workbook with tailwater ' + f(v3['WS_new_C26']) + ' ft; set S-15 top ≥ ' + f(v3['S15_rim_min']) + ' ft; reconcile surcharge statements (G-5)', 'Drainage lead', '11/22/2026'],
    ['6', 'Add 88.4 cfs spillway flow to G-6 Windmill Lane spread / inlet check', 'Drainage lead', '11/22/2026'],
    ['7', 'Correct QA/QC Tab 3 items 26–29; independent re-check of C-6/C-9 before transmittal', 'P. Sarwal (QC) with EOR', '11/27/2026'],
    ['8', 'Re-quantify grading-permit volumes and Engineer’s Estimate items 1.09, 2.42 and 2.45 for the berm raise, lining and outlet. The bond basis of $5,357,000 (tracker B-01) is not to be posted until Sundial re-issues the estimate', 'M. Braddock / J. R. Kessler, PE', 'Before bond posting'],
], widths=[0.3, 3.9, 1.6, 1.0])
P('Holds: Sheet C-9 spillway and outlet details, the C-6 basin grading, the S-15 / Line B tailwater, and the G-3/G-4/G-6 responses are on hold until items 1–7 close. Nothing in this memo releases them on conditions. Notices: none are owed to CCRFCD, because no accepted parameter changes. Clark County Public Works (Dale Yeoman, PE) is informed through the G-4 response and the revised, clouded C-6/C-9 in the 11/30/2026 resubmittal. The work fits the existing 11/22/2026 internal and 11/30/2026 resubmittal dates in the tracker and adds no agency process. The 12/18/2026 recordation target is not affected by this item, provided items 1–7 close on those dates.')

P('')
P('Prepared for signature:', space=18)
P('______________________________', space=0)
P('Max Braddock, Project Manager', space=0)
P('Sundial Engineering & Survey', space=0)
P('Engineering content to be sealed in the G-4 calculation by Jonathan R. Kessler, PE (NV PE No. 14203), Engineer of Record.', italic=True, size=9)
