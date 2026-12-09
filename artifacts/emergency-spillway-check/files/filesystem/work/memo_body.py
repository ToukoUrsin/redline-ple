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
CALC2 = 'Sundial design scripts /filesystem/work/final_design.py, committed_basin.py, envelope_round2.py (values in final_design_values.json)'

P('SUNDIAL ENGINEERING & SURVEY', bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space=0)
P('4720 South Rainbow Boulevard, Suite 210 · Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874', size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space=10)
P('MEMORANDUM', bold=True, size=14, space=8)

hdr = d.add_table(rows=0, cols=2)
for a, b in [('TO:', 'Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148'),
             ('FROM:', 'Max Braddock, Project Manager — Sundial Engineering & Survey'),
             ('CC:', 'Lee Chastain (Callaway Land Partners); Jonathan R. Kessler, PE, Engineer of Record / Principal-in-Charge; Priya Sarwal, EIT (grading & drainage lead); M. Reyes-Ojeda (drafter of record); M. Halvorsen, PLS (survey); Project file 2201-03'),
             ('DATE:', '10/31/2026'),
             ('RE:', 'Desert Sage Ranch Phase 3 (Job 2201-03; IP-26-100288 / FM-26-100290) — CC-PW Comment G-4, Emergency Spillway on Sheet C-9: adequacy as drawn, master-study amendment question, required content of revised C-9, and overflow destination')]:
    c = hdr.add_row().cells
    c[0].text = ''; r = c[0].paragraphs[0].add_run(a); r.bold = True
    c[1].text = b
    c[0].width = Inches(0.8); c[1].width = Inches(6.0)
hdr.autofit = False
hdr.columns[0].width = Inches(0.8); hdr.columns[1].width = Inches(6.0)
P('')

H('1. Bottom line', 1)
P('Dale Yeoman’s comment G-4 (' + CMT + ') asks for freeboard dimensioning, sizing calculations, a spillway section and downstream apron / erosion protection for the emergency spillway on Sheet C-9, “consistent with the RFCD Hydrologic Criteria and Drainage Design Manual.” I checked the spillway against these records: the improvement plans and QA/QC checklist (Design-Drafting); the master drainage study and the storm drain worksheets, which are the hydrology and HGL workbooks plus the preliminary detention calc (Reports-Studies); and the Phase 2 comment letters and the CCRFCD acceptance letter (Correspondence/Agency). Every value carries its source record. Values are carried at full computed precision, and only the dimensions to be drawn are set to construction values. An earlier internal draft of this memo proposed a 60 ft east-berm spillway with the berm raised to 2,860.20 ft and the overflow run to Windmill Lane inside Parcel “E”. That layout does not fit within the 2.04 ac Parcel “E” (Section 4.8), and it is withdrawn. My dispositions:')
T(['#', 'Question', 'Disposition'], [
    ['1', 'Does the spillway as drawn hold up?',
     'NO. The 20 ft weir at crest 2,858.50 ft passes at most ' + f(v['Qcap_tob']) + ' cfs before the water reaches the 2,859.20 ft top of berm (C = ' + f(v['Cmax']) + ', the theoretical upper bound). That is ' + f(v['Qcap_pct']) + ' % of the 88.4 cfs Phase 3 routed peak inflow (MDS App. C-2/D-1). With the outlet blocked, the water surface reaches ' + f(v['WS_blocked']) + ' ft and the berm overtops by ' + f(v['over_tob_blocked']) + ' ft. With the outlet releasing the full D-2 rate, the berm still overtops by ' + f(v['over_tob_D2']) + ' ft. Freeboard above the spillway flow is negative. The apron cannot reach grade as dimensioned, there is no chute protection, and the overflow has no defined path. The basin also fails as drawn: the 0.5 % floor and the 6 % ramp, which the C-9 storage table ignores, leave the basin ' + f(R['drawn_0p5_short']) + ' ac-ft and ' + f(R['drawn_short_with_ramp']) + ' ac-ft short of the 6.4 ac-ft allocation, respectively (Section 4.8).'],
    ['2', 'Can G-4 be answered with what is on the sheet today?',
     'NO. C-9 has no spillway design discharge, no hydraulic calculation, no spillway section, no freeboard above the spillway flow, no protection on the exterior face and no overflow route. Its two figures for crest above the 100-year WSEL disagree with each other (0.71 ft in the detail, 0.60 ft in the Basin Notes; the correct value is 0.59 ft). G-4 is answered only by the revised C-6/C-9 and the sealed calculation set out in Section 5, in the 11/30/2026 resubmittal. A narrative response on the current sheet is not to be sent.'],
    ['3', 'Do the revisions trigger an amendment to the accepted master study?',
     'NO. The revision keeps the Table 4-1 allocation (6.4 ac-ft), the 78 cfs shared-outfall cap, the tributary area (40.0 ac), the 42 % impervious cover, the methodology and storage-indication input (D-2 stage–storage–discharge met or exceeded at every stage), the phase boundary and the basin location (Parcel “E”). None of the triggers in MDS §4.4/§7.3 or the FCD letter is touched. The 09/25/2026 preliminary detention calc, which would have triggered an amendment on five counts, is withdrawn. Tracker Outstanding Item 8 (“RFCD confirmation”, due 11/13/2026) is not closed by this memo. The record contains no District confirmation, so the consistency transmittal to T. L. Anders, PE, goes out by 11/13/2026 (Section 7).'],
    ['4', 'What must the spillway detail and basin notes say on the revised C-9?',
     'The spillway moves to the south berm: crest 2,858.50 ft, 150 ft long, 6 ft wide, design discharge 88.4 cfs with the outlet blocked. At C = 2.6 the flow depth is ' + f(R['H']) + ' ft and the design water surface ' + f(R['WS']) + ' ft. Top of berm 2,859.90 ft all round, giving a dimensioned freeboard of ' + f(R['fb']) + ' ft. Continuous armour from the crest down the 3H:1V face to a toe apron and lined channel. Basin: inner top 288.8 ft × 195.0 ft, interior slopes 3H:1V, flat floor at 2,851.00 ft (the 0.5 % note is deleted), access ramp on the north face. The storage table is re-computed with the ramp deducted, and the outlet is conformed to D-2. The full note text is in Section 5.'],
    ['5', 'Where does the overflow end up once it leaves the berm?',
     'As drawn, it leaves the east berm toward Lots 51/52/57/58 with no channel or easement. It then runs to the Windmill Lane public gutter (C-9: “exits at Windmill Ln. gutter line”) toward the Windmill Ln./Desert Sage Pkwy. low point that comment G-6 already cites as over the spread criterion. It never reaches the shared outfall. Revised: from the south spillway, down the armoured chute to the toe apron, then in a lined channel across the Line B storm drain corridor to a defined connection at the Windmill Lane right-of-way. That needs a drainage easement over the channel, dedicated on FM-26-100290 Sheet 4 in this plan-check cycle. The 88.4 cfs is added to the G-6 Windmill Lane spread check. No overflow crosses a lot.'],
], widths=[0.3, 1.7, 4.8])
P('Before the drainage lead starts: the spillway, the basin grading on C-6/C-9 and the G-3/G-4/G-6 responses are on hold until the Section 8 items close. The first gate is the ground survey at the basin toe, due 11/13/2026. It decides whether the revised basin fits Parcel “E” (Section 5.4).', bold=True)
H('2. Records worked', 1)
for t in [
    IP + ' — Sheet C-1 general notes; C-6 basin plan callouts and notes; C-7 pad elevations; C-9 storage table, Sections A–A′/B–B′, spillway, outlet and access-ramp details, and Basin Notes.',
    QC + ' — Tab 3 items 24–29 and 32 (catch-basin details, outlet, weir, basin section, outlet swale, embankment section), the sign-off block, and Tab 4 base-file sources.',
    MDS + ' — §2.1, §2.3, §2.4, §3, §4.3–4.4 (Table 4-1), §5.1–5.3, §6, §7.3, Appendices B-3, C-2, D-1, D-2 and E.',
    HYD + ' and ' + HGL + ' (the storm drain worksheets), plus ' + PRE + ', which is the “revised detention check” Priya opened on 10/16/2026.',
    PH2 + ' — Phase 2 first-round G-3 (“freeboard … minimum of 1.0 ft above the design HGL and shall be dimensioned”) and second-round resolution; Phase 2 response matrix (DSR_Ph2_Comment_Response_Matrix.xlsx).',
    FCD + ' — acceptance of the allocations, the 78 cfs cap, and the amendment requirement.',
    'Supporting records: ' + FM + '; Phase 2 As-Builts (DSR_Ph2_AsBuilts.pdf); Pre-application meeting notes 06/22/2026; Weekly meeting notes; Resubmittal tracker 10/31/2026; TM-22-500041 Conditions of Approval 03/14/2022 (Condition 2); Engineer’s Estimate 10/10/2026 (DSR_Ph3_Engineers_Estimate.xlsx); County Unit Cost Schedule (CC_Unit_Cost_Schedule.pdf); Grading Permit Application 10/03/2026; Map Amendment and Vacation Procedures (County guidance).',
]:
    B(t)
P('The CCRFCD Hydrologic Criteria and Drainage Design Manual named in G-4 is not in the project files. Its emergency-spillway design-discharge and freeboard clauses therefore cannot be quoted here. The 1.0 ft minimum freeboard used below is the value recorded in the C-9 Basin Notes (“CCRFCD minimum freeboard requirement of 1.0 foot”) and in Dale’s Phase 2 comment G-3. The drainage lead must cite the manual sections by number in the G-4 calculation (Section 8, item 4).', italic=True)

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
    ['Parcel “E” area; what abuts it', '2.04 ac. North: Local Street Loop (50 ft R/W, the only street frontage). West: Lots 47–50, 53–56. East: Lots 51, 52, 57, 58. South: Lots 59–60 and the “LINE B STORM DRAIN CORRIDOR to basin inflow”; Windmill Lane lies south of the corridor, not against Parcel “E”', FM],
    ['Easements dedicated on the map', 'Only a 15 ft drainage easement on the Parcel “D” west line, plus dry-utility easements of record. No easement or parcel covers the Line B corridor', FM + ', Sheet 3 easement table'],
    ['Berm top widths drawn', 'North: 12 ft maintenance path (C-9 Section B–B′). East: 15 ft access ramp “constructed within the east berm” (C-9 Access Ramp detail). South and west: not recorded', IP],
    ['Access ramp location', 'C-6: “from Desert Sage Pkwy. terminus at 6% grade to basin bottom”. C-9: “within the east berm”, from a gate on the top of berm. The two disagree', IP],
    ['Basin floor', 'C-9 Section A–A′ / Basin Notes: bottom “sloped 0.5% toward outlet”. The C-9 storage table and MDS App. D-2 use a flat 2,851.00 ft floor', IP + '; ' + MDS],
    ['Existing ground at the basin', 'C-9 spillway detail: 2,853.00 ft. Grading permit application 10/03/2026: “Maximum Cut Depth 6.5 ft (detention basin invert)”, which implies about 2,857.50 ft. C-1 datum: S1/4 corner monument SEC-27-1 at 2,852.14 ft. MDS §2.1: about 2,850 ft at the SW outfall point', IP + '; DSR_Ph3_Grading_Permit_Application.pdf; ' + MDS],
    ['County unit costs for rock', 'Item 2.42 riprap D50 12 in on filter fabric $86.00/SY; item 2.43 grouted riprap D50 18 in $128.00/SY; no ACB item', 'CC_Unit_Cost_Schedule.pdf'],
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
P('Cross-checks: (a) Taking peak inflow coincident with peak stage is not unduly conservative here. The storage between the crest and the top of berm is only ' + f(v['vol_crest_tob_cf']) + ' cf; at the blocked-outlet excess of 88.4 − ' + f(v['Qcap_tob']) + ' cfs it fills in about ' + f(v['vol_crest_tob_cf'] / (88.4 - v['Qcap_tob']) / 60) + ' min, far shorter than the 100-year, 24-hour hydrograph. (b) The weir length that would just pass 88.4 cfs at zero freeboard is ' + f(v['L_zero_fb']) + ' ft (C = ' + f(v['Cmax']) + ') or ' + f(v3['L_C26_zero_fb']) + ' ft (C = 2.6), against 20 ft drawn. (c) With the berm held at 2,859.20 ft, the only way to get 1.0 ft of freeboard is to set the crest at the WSEL (H = 0.29 ft). That would need a ' + f(v['L_crest_at_wsel_1ft_fb']) + ' ft crest (0.9397873817 of the 195 ft east berm, which also carries the access ramp). It would also put the crest at the 100-year WSEL, so the spillway would flow in every 100-year event, contrary to the D-2 crest stage of 2,858.50 ft. A berm raise is therefore unavoidable.')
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
B('The “natural grade … 2,853.00 ft” rests on the 03/2021 aerial topography, which was not re-flown for Phase 3 (' + QC + ', Tab 4 item 3). It also conflicts with the other records. The grading permit application gives a 6.5 ft maximum cut at the basin invert of 2,851.00 ft, which implies ground at about 2,857.50 ft. The C-1 datum monument at the S1/4 corner of Section 27 is 2,852.14 ft, and MDS §2.1 puts the SW outfall point at about 2,850 ft. The existing ground at the basin is therefore not established by any record. It controls the chute drop, the berm height and the footprint (Section 5.4).')
B('The cost records do not support the drawn spillway. Engineer’s Estimate 10/10/2026 has no ACB line and no spillway line. Its only rock line, item 2.42, is ungrouted D50 12 in riprap. The County unit cost schedule prices grouted riprap only as item 2.43 at D50 18 in ($128.00/SY), so the C-9 “grouted, D50 = 12 in” rock has no County unit price.')
H('4.6 QA/QC checklist', 2)
P('The checklist cleared these items on 08/18/2026 (PS). Each clearance was wrong or did not test the item, and none of them may be carried into the resubmittal QA/QC:')
B('Item 27 (Detail 4/C-9, weir) checked only that the crest elevation matched the basin section. Capacity, freeboard and apron were not checked.')
B('Item 26 says the outlet “orifice diameter matches HGL worksheet inflow-outflow rating”. The orifice is rectangular, and the HGL workbook contains no outflow rating. The check had nothing to compare against.')
B('Item 29 clears a “Basin outlet swale section B-B/C-9”. Section B–B′ on C-9 is the transverse basin section; no outlet or overflow swale section exists anywhere in the set.')
B('Item 28 says freeboard “match[es] basin plan”. It matches only the still-water 1.29 ft figure. It also says side slopes match, but it missed the 0.5 % floor in Section A–A′, which the storage table ignores (Section 4.8).')
B('Items 24–25 clear “Detail 1/C-9” (Type A catch basin, CCUSD 411) and “Detail 2/C-9” (Type B, CCUSD 412) as “present and correctly keyed”. C-9 contains only Sections A–A′ and B–B′ and the spillway, outlet and access-ramp details. No catch-basin detail is on the sheet, so items 24–25 were cleared on details that do not exist.')
B('Sign-off block: the drafter of record (MRO) and the engineer of record (JRK) are dated “—”, so neither signed off. PS is the QA/QC checker and is also the drawn-by initial on C-1 to C-3. C-6 and C-9 were drawn by MRO. The resubmittal check of C-6/C-9 must be done by a reviewer who did not draft or design them, with the EOR sign-off dated.')
H('4.7 Storm drain worksheets', 2)
B('The HGL workbook labels its tailwater basis “100-year, 6-hour peak inflow” (Inputs B37) but uses 2,857.91 ft, which is the 100-year, 24-hour routed stage (MDS §4.2: the 24-hour storm governs storage; the 6-hour storm governs peaks and storm-drain sizing; MDS App. D). Pairing the 6-hour peak flow with the 24-hour peak stage is conservative, but the label is wrong and must read “100-year, 24-hour routed basin stage (MDS App. D-2)”.')
B('The Hydrology Worksheet (Notes A13) cites “Table 3-1 of the master drainage study” for the 42 % impervious cover. The MDS has no Table 3-1. The 42 % is in the §3.3 tributary breakdown and in Table 4-1. Correct the citation to “MDS §3.3 and Table 4-1”.')
B('The HGL workbook sensitivity note (Inputs B40) treats 2,858.50 ft as “the highest water surface the basin can physically hold”. That is incorrect: with the spillway flowing, the basin stage reaches ' + f(v['WS_blocked']) + ' ft as drawn. S-15’s rim is set at the top of berm (2,859.20 ft). Line B / S-15 tailwater must be re-run at the revised spillway design water surface (Section 5.3, S-15 note).')
B('The workbook also says the R14 outfall “discharges to the grouted rip-rap apron detailed on Sheet C-9” (Pipe Schedule A24). The only apron on C-9 is the spillway apron outside the east berm. No energy dissipation is detailed at the S-15 inflow. The workbook states both that the 60 in outlet “runs full and submerged” (Inputs B39) and that “no reach is surcharged” (HGL Summary A22). The drainage lead must reconcile this under G-5.')
B('The Hydrology Worksheet carries the accepted basis unchanged: sub-basins 3A–3D, 40.0 ac, area-weighted impervious cover ' + f(v['imp_weighted']) + ' % (the worksheet displays 42 %), and 88.4 cfs routed inflow. It is consistent with MDS App. B-3/C-2.')

H('4.8 Basin-geometry and basis conflicts on C-6/C-9 and in the study records', 2)
B('C-9 Section A–A′ and the Basin Notes show the floor “sloped 0.5% toward outlet”, but the C-9 storage table and MDS App. D-2 use a flat floor at 2,851.00 ft. A 0.5 % floor rising from 2,851.00 ft at the outlet over the 227.4 ft floor length reaches 2,852.137 ft at the far toe. Holding the C-6 top-of-berm outline, it leaves ' + f(R['drawn_0p5_V_wsel']) + ' ac-ft at 2,857.91 ft, which is ' + f(R['drawn_0p5_short']) + ' ac-ft (' + f(R['wedge_0p5_cf']) + ' cf) short of the 6.4 ac-ft allocation (grid integration; hand check from the floor wedge = ' + f(R['drawn_0p5_wedge_hand']) + ' ac-ft). As drawn, the basin either does not match its own storage table or does not provide its allocation.', 'Floor slope vs storage table. ')
B('C-6 puts the access ramp “from Desert Sage Pkwy. terminus”. C-9 puts it “within the east berm”, starting from a gate on the top of berm. The final map gives Parcel “E” street frontage only on the north (Local Street Loop), and no Desert Sage Pkwy. frontage is shown on Sheet 4. A 15 ft ramp at 6 % from 2,859.20 ft to 2,851.00 ft is ' + f(R['drawn_ramp_len']) + ' ft long. Neither sheet deducts the storage the ramp displaces. With the ramp built on the east interior face of the drawn basin, it displaces ' + f(R['drawn_ramp_displaced']) + ' ac-ft below 2,857.91 ft, leaving ' + f(R['drawn_V_wsel_ramp']) + ' ac-ft, which is ' + f(R['drawn_short_with_ramp']) + ' ac-ft short of 6.4 ac-ft even with a flat floor.', 'Access ramp. ')
B('The berm top widths are 12 ft on the north and 15 ft (ramp) on the east, with 6 ft at the spillway crest and nothing recorded south or west. With these widths and 3H:1V exterior slopes to 2,853.00 ft, the drawn basin covers ' + f(R['drawn_fp_NE_only'][3]) + ' ac with no south or west top width, or ' + f(R['toe_2853.0'][3]) + ' ac with a 6 ft minimum top width on the south and west. Parcel “E” is 2.04 ac, which leaves ' + f(R['toe_2853.0'][4]) + ' ac (' + f(R['toe_2853.0'][5]) + ' sf) for everything else. An earlier draft of this memo proposed a 60 ft east spillway (berm at 2,860.20 ft, 4H:1V interior moved outward). That layout would have covered ' + f(R['round1_fp_2853'][2]) + ' ac, ' + f(R['round1_fp_2853'][3]) + ' ac more than the parcel. That option is withdrawn.', 'Footprint as drawn. ')
B('MDS §4.3 says the allocation is “on the basis of tributary runoff volume and position in the shared outfall, not by pro-rata acreage”, while the ' + FCD + ' says the allocations are “in proportion to phase acreage and assumed impervious cover”. The numbers settle it: the District confirmed the Table 4-1 values as tabulated (Phase 3: 40.0 ac, 42 %, 6.4 ac-ft). Phase 3 gets 6.4/40.0 = 0.16 ac-ft/ac, against 4.2/45.0 = 0.09333333333 ac-ft/ac for Phase 1 and 5.8/55.0 = 0.1054545455 ac-ft/ac for Phase 2, so the allocation is not pro-rata acreage. The fixed number governs, and nothing in this memo relies on either description of the method.', 'Allocation wording. ')
B('MDS §3.1 lists the 100-year, 6-hour storm for peaks and storm-drain sizing and the 100-year, 24-hour storm for storage. §4.2 states that the 24-hour storm governs storage. The two storms govern different things, so there is no conflict. The spillway design discharge is the 88.4 cfs routed 100-year, 6-hour peak inflow (MDS App. C-2), applied with the outlet blocked. The record gives no 24-hour peak inflow to compare against.', 'Design storms. ')
H('5. Required content of the revised Sheet C-9 (and C-6)', 1)
P('This is the redesign I am directing to the drainage lead and the single disposition for G-4. Every accepted master-study parameter is kept. The spillway is sized for the 88.4 cfs Phase 3 routed peak inflow (MDS App. C-2/D-1) with the outlet fully blocked, using the design coefficient C = 2.6 rather than the upper bound, so that the freeboard does not depend on a favourable coefficient. Computations: ' + CALC2 + '.')
H('5.1 Why the spillway moves to the south berm', 2)
B('The east berm cannot hold a spillway. The C-9 Access Ramp detail puts the 15 ft maintenance ramp “within the east berm”, and the east berm abuts Lots 51, 52, 57 and 58 (' + FM + '). Overflow off the east face lands on private lots with no easement.')
B('The south berm faces the Line B storm drain corridor and, beyond it, Windmill Lane (' + FM + '). It is the only side where overflow can reach a public right-of-way without crossing a lot. The site also falls to the south-west (MDS §2.1).')
B('The south berm inner top length is 288.8 ft, so the 150 ft crest occupies ' + f(R['crest_share_of_inner_top_L']) + ' of it (150 / 288.8). This length keeps the berm raise to 0.70 ft, so the basin envelope can fit Parcel “E” (Section 5.4).')
H('5.2 Spillway design values', 2)
T(['Parameter', 'Revised value', 'Basis / check (source)'], [
    ['Spillway location', 'South berm, centred on the basin long axis', 'Section 5.1; ' + FM],
    ['Crest elevation', '2,858.50 ft (unchanged)', 'C-9; MDS App. D-2 crest stage. Clearance above the 100-yr WSEL 2,857.91 ft = ' + f(v['crest_minus_wsel']) + ' ft'],
    ['Crest length × width', '150 ft × 6 ft', 'Weir sizing below; 6 ft crest width as drawn on C-9'],
    ['Design discharge', '88.4 cfs, outlet blocked', 'MDS App. C-2/D-1 routed Phase 3 peak inflow'],
    ['Weir equation / coefficient', 'Q = C·L·H^1.5, C = 2.6 ft^0.5/s', 'Broad-crested weir; C = 2.6 is the design value. Upper bound C = ' + f(v['Cmax']) + ' (' + CALC + ')'],
    ['Flow depth over crest H', f(R['H']) + ' ft', 'H = (88.4 / (2.6 × 150))^(2/3). At the upper-bound C, H = ' + f(R['H_Cmax']) + ' ft'],
    ['Spillway design water surface', f(R['WS']) + ' ft', '2,858.50 + H'],
    ['Minimum top of berm', f(R['TOB_min']) + ' ft', 'Design WS + 1.0 ft (C-9 Basin Notes “CCRFCD minimum freeboard 1.0 ft”; Ph 2 G-3)'],
    ['Top of berm (whole perimeter)', '2,859.90 ft (raise of ' + f(R['raise_']) + ' ft over 2,859.20 ft)', 'Set at the next 0.10 ft above the minimum'],
    ['Freeboard above spillway design WS', f(R['fb']) + ' ft, dimensioned on the detail', '≥ 1.0 ft. Still holds for any C ≥ ' + f(R['C_min']) + ' ft^0.5/s'],
    ['Freeboard above the 100-yr WSEL (still water)', f(R['fb_still']) + ' ft', '2,859.90 − 2,857.91'],
    ['Unit discharge on crest', f(R['q']) + ' cfs/ft', '88.4 / 150'],
    ['Critical depth / velocity on crest', f(R['yc']) + ' ft / ' + f(R['Vc']) + ' ft/s', 'yc = (q²/g)^(1/3), g = 32.2 ft/s² (' + HGL + ')'],
    ['Toe velocity, frictionless upper bound', f(R['toe_C2p6'][2]) + ' ft/s (depth ' + f(R['toe_C2p6'][1]) + ' ft)', 'Specific-energy balance y + q²/(2g·y²) = ' + f(R['toe_C2p6'][0]) + ' ft (design WS ' + f(R['WS']) + ' ft to ground 2,853.00 ft, no losses; supercritical root; toe_velocity_check.py). Cross-check √(2g·(5.5 + 1.5·yc)) = ' + f(R['V_toe_upper_2853']) + ' ft/s'],
    ['Lowest pad above spillway design WS', f(R['pad_clear']) + ' ft', '2,862.0 ft (C-7) − ' + f(R['WS'])],
], widths=[2.0, 2.2, 2.6])
P('The toe velocity ignores friction and is an upper bound for 2,853.00 ft ground; for lower surveyed ground it increases. The armour must be sized from computed chute and toe velocities in the sealed calculation. The CCRFCD Manual sizing clauses are not in the project files, so no D50 or ACB class can be confirmed from the record, and none is given here.', italic=True, size=9)
H('5.3 Text the revised C-9 must carry', 2)
P('Spillway detail (replaces Detail 4/C-9):', bold=True)
for t in [
    'Title “Emergency Spillway — South Berm”. Plan, cross-section and profile showing: crest 2,858.50 ft × 150 ft × 6 ft; design discharge 88.4 cfs (100-yr routed inflow, MDS App. C-2, outlet assumed blocked); flow depth ' + f(R['H']) + ' ft; design water surface ' + f(R['WS']) + ' ft; top of berm 2,859.90 ft; freeboard ' + f(R['fb']) + ' ft, dimensioned.',
    'Continuous armour from the upstream edge of the crest, down the full 3H:1V exterior face to the surveyed toe grade, then a toe apron with cutoff and transition to the lined overflow channel (Section 6). Each element (ACB class or rock D50, thickness, grout or filter, cutoff depth) is called out with its size from the sealed G-4 calculation and the CCRFCD Manual / SD-402 clause cited. One rock or ACB specification is used throughout C-6, C-9 and the Engineer’s Estimate.',
    'Delete “0.71′ above 100-year water surface” and “design overflow discharge … spreads to downstream open swale”. State: “Crest 0.59 ft above the 100-year WSEL 2,857.91 ft.”',
    'Toe elevation shown as surveyed ground (Section 5.4). The “natural grade 2,853.00” callout is not carried forward.',
]:
    B(t)
P('Basin Notes (C-9), with matching C-6 callouts:', bold=True)
for t in [
    '“Top of berm 2,859.90 ft.” This replaces 2,859.20 ft everywhere it appears: C-6 callouts, Sections A–A′ and B–B′, the storage table, the outlet headwall top and the ramp.',
    '“Inside top of berm 288.8 ft × 195.0 ft; interior side slopes 3H:1V; exterior slopes 3H:1V; basin floor flat at 2,851.00 ft; bottom 235.4 ft × 141.6 ft.” Delete “sloped 0.5% toward outlet” from Section A–A′ and the notes. The 4H:1V interior slope is changed to 3H:1V. The interior-slope criterion is in the CCRFCD Manual, which is not in the project files, so the EOR must confirm the 3H:1V interior slope against it in the sealed calculation.',
    '“Freeboard: ' + f(R['fb']) + ' ft from spillway design water surface ' + f(R['WS']) + ' ft (88.4 cfs, outlet blocked) to top of berm 2,859.90 ft; ' + f(R['fb_still']) + ' ft from the 100-year WSEL 2,857.91 ft. Minimum required 1.0 ft.” This replaces the 1.29 ft still-water statement.',
    '“Emergency spillway: south berm, crest 2,858.50 ft, 150 ft long; 0.59 ft above the 100-year WSEL; 1.40 ft below top of berm.”',
    'Access ramp: 15 ft wide at 6 % with a 6 in aggregate base, on the north interior face, descending west from a 12 ft gate at the north-east corner on the Local Street Loop frontage. Length ' + f(R['ramp_len_new']) + ' ft (8.9 ft fall / 0.06). This replaces both the C-6 “from Desert Sage Pkwy. terminus” callout and the C-9 “within the east berm” callout. The north top of berm remains the 12 ft maintenance path (Section B–B′).',
    'G-3 basin summary block: “6.4 ac-ft allocated (MDS Table 4-1, Rev. 1 Feb. 2022, accepted by CCRFCD 02/28/2022); ' + f(R['cb_V_2857.91']) + ' ac-ft provided at 2,857.91 ft, net of the access ramp.”',
    'Outlet detail conformed to the MDS D-2 multi-stage rating, with a stage–discharge table on C-9 reproducing 4.9 / 12.6 / 23.1 / 27.9 / 41.5 cfs at 2,853.00 / 2,855.00 / 2,857.00 / 2,857.91 / 2,858.50 ft, including the weir stage D-2 calls for. Headwall top 2,859.90 ft.',
    'S-15 (Line B inflow at the north face): rim 2,859.90 ft with the berm, which is not lower than the ' + f(R['S15_min']) + ' ft required (design WS + 0.5 ft, the HGL workbook criterion). Re-run the HGL workbook with tailwater ' + f(R['WS']) + ' ft and show the S-15 inflow energy dissipation on C-9.',
    'Retain the HOA ownership and maintenance note, and list the spillway armour and the overflow channel as maintained appurtenances.',
]:
    B(t)
P('Revised storage table (average-end-area from the contour areas of the revised geometry, ramp volume deducted; ' + CALC2 + '):', bold=True)
T(['Stage (ft)', 'Storage, revised with ramp (ac-ft)', 'Without ramp (ac-ft)', 'MDS App. D-2 (ac-ft)', 'Margin over D-2 (ac-ft)'], [
    [s, f(R['cb_V_' + k]), f(R['cb_Vnoramp_' + k]), d2, f(R['cb_margin_' + k])] for s, k, d2 in [
        ('2,853.00', '2853.0', '1.49'), ('2,855.00', '2855.0', '3.26'), ('2,857.00', '2857.0', '5.34'),
        ('2,857.91', '2857.91', '6.40'), ('2,858.50', '2858.5', '7.12')]
] + [['2,859.90 (TOB)', f(R['cb_V_2859.9']), f(R['cb_Vnoramp_2859.9']), '—', '—']], widths=[1.0, 1.6, 1.3, 1.2, 1.5])
P('Cross-check: the prismoidal formula gives ' + f(R['cb_prismoid_noramp_wsel']) + ' ac-ft without the ramp at 2,857.91 ft, against ' + f(R['cb_Vnoramp_2857.91']) + ' ac-ft by average end area. The ramp displaces ' + f(R['cb_ramp_displaced_wsel']) + ' ac-ft below the WSEL. The revised basin has at least the D-2 storage at every stage. With storage no lower and a release conformed to D-2, the accepted routing still governs, and the 100-year WSEL stays at or below 2,857.91 ft. The inner top width that exactly meets 6.4 ac-ft with the ramp is ' + f(R['cb_inner_top_W_solved']) + ' ft. It is drawn as 195.0 ft.')
H('5.4 Fit within Parcel “E” — the first gate', 2)
P('Envelope of the revised basin to the exterior toe: top widths N 12 ft (maintenance path), S 6 ft (spillway crest), E 6 ft, W 6 ft, with exterior slopes 3H:1V. The south toe apron and the channel lie outside the parcel, in the easement of Section 6.')
T(['Existing ground at the toe (ft)', 'Envelope (ft)', 'Area', 'Parcel “E” 2.04 ac less envelope', 'Source of ground value'], [
    ['2,857.50', f(R['cb_env_2857.5'][0]) + ' × ' + f(R['cb_env_2857.5'][1]), f(R['cb_env_2857.5'][3]) + ' ac', f(R['cb_env_2857.5'][4]) + ' ac (' + f(R['cb_env_2857.5'][5]) + ' sf)', 'Implied by grading permit 6.5 ft max cut'],
    ['2,855.20', f(R['cb_env_2855.2'][0]) + ' × ' + f(R['cb_env_2855.2'][1]), f(R['cb_env_2855.2'][3]) + ' ac', f(R['cb_env_2855.2'][4]) + ' ac (' + f(R['cb_env_2855.2'][5]) + ' sf)', 'Intermediate case'],
    ['2,853.00', f(R['cb_env_2853.0'][0]) + ' × ' + f(R['cb_env_2853.0'][1]), f(R['cb_env_2853.0'][3]) + ' ac', f(R['cb_env_2853.0'][4]) + ' ac (' + f(R['cb_env_2853.0'][5]) + ' sf)', 'C-9 spillway detail'],
    ['2,852.14', f(R['cb_env_2852.14'][0]) + ' × ' + f(R['cb_env_2852.14'][1]), f(R['cb_env_2852.14'][3]) + ' ac', f(R['cb_env_2852.14'][4]) + ' ac (' + f(R['cb_env_2852.14'][5]) + ' sf), DOES NOT FIT', 'C-1 S1/4 monument'],
], widths=[1.2, 1.3, 1.1, 1.9, 1.3])
P('The envelope fits the 2.04 ac parcel for any toe ground at or above ' + f(R['cb_breakeven_ground']) + ' ft. The C-9 grade (2,853.00 ft) fits with ' + f(R['cb_env_2853.0'][5]) + ' sf to spare, and the grading-permit grade fits easily. The basin is not released for drafting until survey (M. Halvorsen, PLS) supplies ground shots around the Parcel “E” perimeter by 11/13/2026. If any toe ground lies below ' + f(R['cb_breakeven_ground']) + ' ft, the EOR re-runs the envelope on the surveyed grade before the parcel lines are touched. The parcel boundary on FM-26-100290 does not move.', bold=True)

H('6. Where the overflow goes', 1)
B('The spillway is on the east berm (C-6). Lots 51, 52, 57 and 58 adjoin Parcel “E” on the east (' + FM + '). C-9 says the flow “spreads to downstream open swale in Common-Area Parcel ‘E’ and exits at Windmill Ln. gutter line”. No swale is graded or sectioned on C-6 or C-9, and QA/QC item 29 clears a section that does not exist. The map grants no drainage easement except the 15 ft easement on the Parcel “D” west line. As drawn, the overflow runs uncontrolled from the east toe onto Lots 51/52/57/58 and then south to the public Windmill Lane gutter.', 'As drawn: onto lots, then the street. ')
B('The MDS sends all site discharge to the CCRFCD regional facility through the single shared outfall at the SW corner (§2.4, §5.1, App. E). The spillway path bypasses it. This is acceptable only as an emergency (exceedance) path, which is what a spillway is, and only if the path is defined and conveyed.', 'Not to the shared outfall. ')
B('Comment G-6 already states that the gutter spread at the Windmill Ln./Desert Sage Pkwy. low point “appears to exceed the half-street width criterion”. The files contain no Windmill Lane gutter profile or downstream street-drainage record, so the path beyond the low point cannot be traced from the files.', 'Receiving street already deficient. ')
P('Disposition: the overflow leaves the 150 ft south crest, runs down the armoured 3H:1V chute to the toe apron, and enters a dimensioned, lined channel. The channel crosses the Line B storm drain corridor between Parcel “E” and Windmill Lane and connects to the Windmill Lane right-of-way at a defined point (curb opening or sidewalk chase, sized in the G-4 calculation). No overflow crosses a lot. Because the corridor is not a drainage parcel or easement on the map, a drainage easement over the channel and apron, with the HOA maintaining, is added to FM-26-100290 Sheet 4 and its easement table in this plan-check cycle (Map Amendment and Vacation Procedures guidance: the map is unrecorded, so this is a plan-check revision, not a certificate of amendment). The drainage lead adds the 88.4 cfs to the Windmill Lane flow in the G-6 inlet and spread calculation, and the G-6 inlet revision must carry it within the criterion. The overflow route is held until that check passes.', bold=True)

H('7. Master-study amendment', 1)
P('Governing rule: MDS §4.4 and §7.3 and the ' + FCD + ' require formal amendment and District re-review before construction-plan approval for any change to: the Table 4-1 allocations; the 78 cfs outfall cap; tributary area; impervious cover; hydrologic methodology; storage-indication input; phase boundary; or detention basin location. TM-22-500041 Condition 2 requires District re-review of “any proposed deviation from district-accepted parameters”. At the 06/22/2026 pre-application meeting, Dale Yeoman said that plans matching the accepted volumes and outfall configuration need no fresh RFCD hydrology submittal (Pre-App notes §3.2).')
T(['Trigger (MDS §4.4/§7.3; FCD letter)', 'Accepted value', 'Revised design', 'Changed?'], [
    ['Detention allocation', '6.4 ac-ft (Table 4-1)', '6.4 ac-ft; ' + f(R['cb_V_2857.91']) + ' ac-ft provided at 2,857.91 ft', 'No'],
    ['Outfall cap', 'Q100 ≤ 78 cfs at shared outfall (§5.2)', 'Unchanged; outlet conformed to D-2', 'No'],
    ['Tributary area / impervious', '40.0 ac / 42 % (Table 4-1)', '40.0 ac / 42 % (Hydrology Worksheet)', 'No'],
    ['Methodology / storage-indication input', 'App. D-2 stage–storage–discharge', 'Storage ≥ D-2 at every stage (Section 5.3); release = D-2', 'No'],
    ['Phase boundary / basin location', 'Phase 3; Parcel “E”', 'Phase 3; Parcel “E” (berm inside the parcel, Section 5.4)', 'No'],
    ['Spillway, berm height, side slopes, ramp', 'Not study parameters', 'Changed', 'Not a trigger'],
], widths=[2.0, 1.7, 2.2, 0.9])
B('No amendment. The revisions change none of the triggers. The spillway, berm raise, interior slopes and ramp affect only the above-crest exceedance condition and the basin shape, and the storage–discharge relationship the study relies on is preserved.', 'Disposition: ')
B('The ' + PRE + ' departs from the accepted basis on every trigger: rainfall 2.42 in vs 2.38 in; 65 % impervious vs 42 %; a 66.5 ac composite including 26.5 ac offsite that MDS §2.3 routes through Phase 1; a 6.0 cfs phase-specific release that MDS §5.3 and the FCD letter prohibit; and 8.1 ac-ft required vs 6.4 ac-ft allocated. Its sub-basin peaks sum to ' + f(v['prelim_subQ_sum']) + ' cfs, against its own 32.1 cfs composite. It is withdrawn and is not to be used for C-9 or cited in any response.', 'Preliminary calc withdrawn. ')
B('Tracker Outstanding Item 8 (“RFCD confirmation of no changes to accepted Phase 3 detention allocation”, owner Braddock, target 11/13/2026) stays open. Dale’s pre-application statement covers the County’s position, but no record from the District confirms it, and the basin geometry is changing. By 11/13/2026, Sundial (Braddock, with J. R. Kessler, PE) transmits to Timothy L. Anders, PE (tanders@ccrfcd.org, (702) 685-0000 x214) a consistency letter: the trigger table above, the revised storage table and the D-2-conformed outlet rating, stating that no amendment is proposed. Item 8 closes only on the District’s written reply. This is a notice of consistency, not an amendment submittal.', 'RFCD notice. ')

H('8. Hold, notices and close-out list', 1)
T(['#', 'Action', 'Owner', 'Due'], [
    ['1', 'Ground survey of Parcel “E” perimeter and south toe; pothole the SW-corner 30 in stub invert; close the revised envelope within Parcel “E” (Section 5.4)', 'Sundial survey, M. Halvorsen, PLS', '11/13/2026'],
    ['2', 'RFCD consistency transmittal to T. L. Anders, PE (tracker Item 8)', 'M. Braddock / J. R. Kessler, PE', '11/13/2026'],
    ['3', 'Drainage response memo, overdue since 10/30/2026 (weekly notes), to be issued on the basis of this memo', 'P. Sarwal, EIT', '11/06/2026'],
    ['4', 'Sealed G-4 calculation: weir rating, freeboard, chute and toe velocities, armour sizing, channel hydraulics, 3H:1V interior slope check; cite the CCRFCD Manual and SD-402 clauses (Manual not in files)', 'Drainage lead; sealed by J. R. Kessler, PE', '11/22/2026'],
    ['5', 'Revise C-6/C-9 per Section 5: spillway, berm 2,859.90 ft, slopes, flat floor, ramp, storage table, outlet, notes; overflow channel per Section 6', 'Drainage lead / M. Reyes-Ojeda', '11/22/2026'],
    ['6', 'Outlet redesign to reproduce D-2; 30 in RCP pressure-flow check (receiving-conveyance HGL absent from the files, to be obtained)', 'Drainage lead', '11/22/2026'],
    ['7', 'Drainage easement for the overflow channel over the Line B corridor on FM-26-100290 Sheet 4 and its easement table', 'M. Halvorsen, PLS', '11/22/2026'],
    ['8', 'HGL re-run with tailwater ' + f(R['WS']) + ' ft; S-15 rim 2,859.90 ft; reconcile the “runs full and submerged” / “no reach surcharged” statements and the 6-hour tailwater label (G-5)', 'Drainage lead', '11/22/2026'],
    ['9', 'G-6: add 88.4 cfs to the Windmill Lane spread and inlet check', 'Drainage lead', '11/22/2026'],
    ['10', 'Engineer’s Estimate: add a spillway/armour line and the County 2.43 grouted riprap item or an approved ACB item; re-quantify 1.09 embankment, 2.42, 2.44 excavation, 2.45 outlet, 2.47 ramp; grading permit volumes. The $5,357,000 bond basis is not posted until the estimate is re-issued', 'M. Braddock / J. R. Kessler, PE', '11/22/2026'],
    ['11', 'Re-do QA/QC Tab 3 items 24–29 and 32; independent check of C-6/C-9 by a reviewer who did not draft them; dated EOR and drafter sign-off', 'Independent reviewer + J. R. Kessler, PE', '11/27/2026'],
], widths=[0.3, 3.9, 1.6, 1.0])
P('Holds: the C-9 spillway, outlet and basin details, the C-6 basin grading, the S-15 / Line B tailwater, the overflow route, and the G-3/G-4/G-5/G-6 responses are on hold until items 1–11 close. Nothing here is released on conditions. Notices: CCRFCD gets the item 2 transmittal. Clark County Public Works (Dale Yeoman, PE) is informed through the G-4 response and the clouded C-6/C-9 and Sheet 4 in the 11/30/2026 resubmittal.')
P('Schedule: the map easement and the redesigned basin go into the 11/30/2026 resubmittal and are reviewed in the second round. CC-PW states that second-round review “is generally completed within twenty (20) business days” (' + CMT + '). There are 14 weekdays from 11/30/2026 to the 12/18/2026 recordation target in the tracker, and 20 business days after 11/30/2026 runs to 12/28/2026 (12/29/2026 if 12/25 is excluded). The 12/18/2026 recordation target is therefore not supportable. Callaway should plan on recordation after second-round approval in late December 2026 at the earliest.', bold=True)
P('')
P('Prepared for signature:', space=18)
P('______________________________', space=0)
P('Max Braddock, Project Manager', space=0)
P('Sundial Engineering & Survey', space=0)
P('Engineering content to be sealed in the G-4 calculation by Jonathan R. Kessler, PE (NV PE No. 14203), Engineer of Record.', italic=True, size=9)
