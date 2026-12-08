# ---------------- 6. Revised spillway design ----------------
H('6. Revised spillway design to carry onto C-9 (disposition)')
P('Fixed inputs, all unchanged from the record: crest 2,858.50 ft [MDS D-2; IP C-9]; design discharge 88.4 cfs [MDS C-2/D-1]; minimum freeboard 1.0 ft [IP C-9 Basin Notes; PH2 G-3]. Variables are the weir length and the top-of-berm elevation. With L = 60 ft:')
T(['Quantity', 'Formula', 'Value'], [
    ['Unit discharge q', '88.4 / 60', f(R['q60']) + ' cfs/ft'],
    ['Head on crest, C = 2.6', '(88.4/(2.6·60))^(2/3)', f(R['H60_C2.6']) + ' ft'],
    ['Spillway design water surface', '2,858.50 + H', f(R['WS60_C2.6']) + ' ft'],
    ['Minimum top of berm (≥ 1.0 ft freeboard)', 'WS + 1.0', f(R['TOBmin60_C2.6']) + ' ft'],
    ['Top of berm adopted', '—', '2,860.30 ft'],
    ['Freeboard provided', '2,860.30 − WS', f(R['FB60_C2.6_at2860.30']) + ' ft  (≥ 1.0 ft — OK)'],
    ['Sensitivity, C = 2.5: head / WS / freeboard', 'same', f(R['H60_C2.5']) + ' ft / ' + f(R['WS60_C2.5']) + ' ft / ' + f(R['FB60_C2.5_at2860.30']) + ' ft (OK)'],
    ['Critical depth on crest', '(q²/g)^(1/3), g = 32.2 ft/s²', f(R['yc']) + ' ft'],
    ['Critical velocity on crest', 'q / yc', f(R['Vc']) + ' ft/s'],
    ['Comparison: keep L = 20 ft', '2,858.50 + (88.4/(2.6·20))^(2/3) + 1.0', f(R['crest'] + R['H20_C2.6'] + 1.0) + ' ft top of berm needed. Rejected: the berm would rise ' + f(R['crest'] + R['H20_C2.6'] + 1.0 - 2859.20) + ' ft above 2,859.20 ft, against 1.1 ft for L = 60 ft.'],
], widths=[2.2, 2.2, 2.2])
P('Armouring. Exterior face 3H:1V [IP C-6]. Drop from crest 2,858.50 ft to the downstream toe at 2,853.00 ft (the only toe grade in the record, [IP C-9]) is ' + f(R['drop']) + ' ft. Horizontal run is ' + f(R['horiz']) + ' ft and slope length is ' + f(R['slopelen']) + ' ft. The riprap check uses Abt & Johnson (1991) for overtopping flow on embankment slopes: D50 (in) = 5.23·S^0.43·(1.35·q)^0.56, with S = 0.3333 ft/ft and a 1.35 flow-concentration factor. It gives D50 = ' + f(R['D50_60']) + ' in for L = 60 ft (and ' + f(R['D50_20']) + ' in for the 20 ft weir as drawn). The D50 = 12 in riprap on filter fabric already in the Engineer\'s Estimate (Item 2.42) [EE] is therefore adopted. Layer thickness is 24 in (2·D50) over non-woven geotextile and covers the full 60 ft width:')
B('Crest: 6 ft breadth.')
B('Chute: ' + f(R['slopelen']) + ' ft of slope length to the toe.')
B('Toe apron: 10 ft beyond the toe, with a 24 in deep riprap toe-down (cutoff) at its downstream edge.')
P('Total armoured length is ' + f(6 + R['slopelen'] + 10) + ' ft and the take-off is ' + f(60 * (6 + R['slopelen'] + 10) / 9) + ' SY for the spillway alone. The south toe grade at the relocated spillway is not in any record; C-9 gives 2,853.00 ft only for the east side. The chute length is to be re-taken from the revised C-6 contours. The grouted-riprap and articulated-block callouts are deleted. The sealed calculation must confirm the D50 and apron length against the governing sections of the CCRFCD Hydrologic Criteria and Drainage Design Manual, which is not in the project files (Section 2).')
P('Knock-on items, all within the berm:')
B('Outlet headwall top: 2,859.20 ft → 2,860.30 ft.')
B('S-15 rim: shown at 2,859.20 ft "top of berm" in [HGL] HGL Summary C20 → 2,860.30 ft.')
B('Access ramp: C-6 starts it "from Desert Sage Pkwy. terminus", while the C-9 Access Ramp detail places it "within the east berm … at gate location". The revised sheets must show one location only: the east berm, entered from the Desert Sage Pkwy. terminus through the 12 ft gate. That keeps it on the opposite side of the basin from the relocated south spillway, so overflow stays off the ramp and the gate opening. The ramp must also fit inside the raised east berm and Parcel "E".')
B('Access ramp at 6 %: length grows from (2,859.20 − 2,851.00)/0.06 = 136.6666666666667 ft (repeating) to (2,860.30 − 2,851.00)/0.06 = 155 ft.')
B('Basin top-of-berm footprint: C-6 must confirm that it remains wholly within Parcel "E" (2.04 ac [FM Sheet 4]; the present footprint is 293 ft × 195 ft = ' + f(R['footprint']) + ' sf = ' + f(R['footprint_ac']) + ' ac [IP C-6]).')

# ---------------- 7. Overflow destination ----------------
H('7. Where the overflow goes once it leaves the berm')
P('As drawn, the overflow goes east and has no outlet. C-9 puts the spillway on the east berm. Final Map Sheet 4 [FM] places Lots 51, 52, 57 and 58 immediately east of Parcel "E". C-7 sets the Lot 39–60 pads at 2,868.0 ft down to 2,862.0 ft, "stepping down to the west and south toward the detention basin" [IP C-7]. The lowest pad, 2,862.0 ft, is 3.5 ft above the spillway crest and 2.8 ft above the top of berm. Overflow leaving the east berm therefore runs toward rising ground onto private lots. The "natural grade 2,853.00 ft" called on C-9 east of the berm is 9 ft below the lowest of those pads. Overflow would collect between the berm and the lot line with no graded outlet. The "downstream open swale in Common-Area Parcel \'E\'" is not drawn, sectioned or graded on any sheet. QA/QC item 29 records it as present, but it is not there [QC]. No drainage easement for it is granted on the final map; the only drainage easement is 15 ft on the Parcel "D" west line [FM Sheet 3].', after=4)
P('Revised route (disposition):')
B('Move the spillway to the south berm, the side facing Windmill Lane. C-6 describes the basin as lying "at the south side of the parcel, adjacent to Windmill Lane" [IP C-6], and Phase 3 grades fall west and south [IP C-7].')
B('Carry the overflow in a defined trapezoidal channel, riprap-lined to Section 6, from the toe apron to the Windmill Lane right-of-way line. The channel runs inside Parcel "E".')
B('FM Sheet 4 shows the Line B storm drain corridor and Lots 59–60 between Parcel "E" and Windmill Lane. Where the channel crosses that corridor, grant a drainage easement on FM Sheet 4 and add it to the easement table.')
B('Do not place the channel over the Line B 60 in RCP / S-15 without a cover check. [HGL] Inputs B36 puts S-15 at the "north face" of the basin, while FM Sheet 4 puts the Line B corridor on the south side. That conflict must be resolved on C-6.')
P('Beyond the right-of-way, the overflow enters the Windmill Lane gutter. That is the low point at Windmill Ln. and Desert Sage Pkwy. where comment G-6 already finds the gutter spread exceeds the half-street-width criterion, and it is the single permanent access connection at Desert Sage Pkwy. Sta. 22+80 [FA-1]. The 88.4 cfs emergency overflow must be carried into the G-6 spread and inlet calculation at that low point. The files do not record the Windmill Lane gutter grades, street section or downstream flow path. The capacity of Windmill Lane to take the overflow, and where it goes after that, cannot be evaluated from the files. Those data are to come from the County Windmill Ln. record drawings and a topographic survey of the frontage. The G-4 and G-6 responses must be submitted together so that Development Review accepts the street as the emergency overflow route on the record. The emergency overflow is not routed to the shared outfall pipe. The 78 cfs cap [MDS §5.2] applies to the routed 100-year discharge, which the spillway does not carry.')

# ---------------- 8. What revised C-9 must say ----------------
H('8. What the revised C-9 must say')
H('8.1 Detail — Emergency Spillway (replace in full; revision triangle 1)', 2)
for t in [
    'EMERGENCY SPILLWAY — BROAD-CRESTED WEIR ON SOUTH BERM (Windmill Ln. side). Location and overflow channel per Sheet C-6.',
    'Crest elevation 2,858.50 ft (unchanged; Master Drainage Study Rev. 1, Feb 2022, App. D-2). Crest is 0.59 ft above the 100-year water surface of 2,857.91 ft.',
    'Crest length 60.00 ft along berm; crest breadth 6.00 ft in direction of flow; level crest; side slopes of the notch 3H:1V into the berm.',
    'Design discharge 88.4 cfs = Phase 3 100-year peak inflow (MDS App. C-2/D-1), outlet assumed fully blocked.',
    'Design head 0.68 ft, giving a spillway design water surface of 2,859.18 ft (C = 2.6). Shown as a dashed line on the section.',
    'Top of berm 2,860.30 ft. Freeboard above the spillway design water surface is 1.12 ft, against a 1.0 ft minimum. Dimension the freeboard on the section.',
    'Armouring: riprap D50 = 12 in, 24 in thick, on non-woven geotextile. It covers the full 60 ft width over the crest, the 3H:1V chute to the toe, and a 10 ft toe apron with a 24 in toe-down. Delete "grouted rip-rap", "articulated concrete block 12″ × 18″" and "15′ × 20′".',
    'Downstream: riprap-lined overflow channel to the Windmill Ln. right-of-way within Parcel "E" / drainage easement per FM-26-100290 Sheet 4; see Sheet C-6 for alignment, profile and section C-C.',
    'Reference: Emergency Spillway Sizing Calculation, Sundial Engineering & Survey, sealed (G-4).',
    'Add Section C–C′ through the spillway centreline. It shows basin floor, 100-yr WSEL, crest, design WS, top of berm, freeboard dimension, chute, toe apron and toe-down, and the downstream channel.',
]:
    B(t)
P('C-9 dimensions are shown to 0.01 ft per C-1 ("spot elevations to two decimal places"). The unrounded design values are those in Section 6 of this memo.', italic=True, size=9)
H('8.2 Basin Notes (replace notes 4 and 5; add notes)', 2)
for t in [
    'Basin Note 1 (amend): Required Phase 3 allocation 6.4 ac-ft (Master Drainage Study — Desert Sage Ranch, Rev. 1, February 2022, Table 4-1, accepted by CCRFCD 02/28/2022). Volume provided between basin bottom 2,851.00 ft and 100-year WSEL 2,857.91 ft: 6.40 ac-ft. This satisfies G-3.',
    'Basin Note 4, freeboard (replace): "100-year water surface 2,857.91 ft. Emergency spillway crest 2,858.50 ft. Spillway design water surface 2,859.18 ft at 88.4 cfs. Top of berm 2,860.30 ft. Freeboard above the spillway design water surface 1.12 ft (1.0 ft minimum)." The 1.29 ft figure and the 0.60 ft figure are deleted.',
    'Basin Note 5, spillway crest (replace): "Emergency spillway crest 2,858.50 ft, 0.59 ft above the 100-year water surface; spillway does not operate in the 100-year design storm."',
    'Basin Note "Outlet control orifice sized to attenuate…" (replace): "The outlet control structure is rated to the Master Drainage Study App. D-2 stage–discharge: 4.9 cfs at 2,853.00 ft, 12.6 cfs at 2,855.00 ft, 23.1 cfs at 2,857.00 ft, 27.9 cfs at 2,857.91 ft." The outlet detail is to be corrected to the orifice-plus-weir configuration that reproduces it, with the 30 in RCP control included.',
    'New note: "Basin top of berm, outlet headwall top and S-15 rim are 2,860.30 ft."',
    'New note: "Existing outfall-stub invert and size are field-verified (date/survey reference)." The "2,850.75 ft per Phase 2 as-builts" source is deleted; the Phase 2 record drawings contain no such stub.',
    'Basin Note on HOA maintenance (last note; amend): add the spillway, overflow channel and riprap to the HOA operations and maintenance manual items: inspection after each event over the 100-year WSEL, and replacement of displaced riprap.',
    'Storage table: re-label 2,858.50 ft as "spillway crest" and add the 2,860.30 ft top-of-berm row. Delete the labels "freeboard reserve" and "structural volume" (the volumes above 2,857.91 ft are not counted toward the 6.4 ac-ft allocation).',
]:
    B(t)
P('Companion changes are needed on C-6. The spillway callout and location must be revised, the top of berm changed to 2,860.30 ft, and the overflow channel shown with plan, profile and section. Grading must show the Lots 51/52/57/58 side, where no overflow is now discharged. The rip-rap note must reference C-9 rather than SD-402 alone.')

# ---------------- 9. Hold, actions, notices ----------------
H('9. Hold, actions, owners and notices')
P('On hold until items 1–12 are delivered, checked and sealed, and until the CCRFCD reply (item 9) is received: the C-9 spillway detail, sections and basin notes; the C-6 basin callouts; the G-4 response line in the comment matrix; the [HGL] S-15 tailwater sensitivity (G-5); Engineer\'s Estimate Items 2.42, 2.45 and 2.46 (perimeter fencing length) and the bond amount carried from them; the S-15 inflow (R14) velocity statement in [HGL] Pipe Schedule A24. The release list for these items is empty today. Nothing else in the 11/30/2026 resubmittal depends on the spillway, and nothing else is held.')
T(['#', 'Deliverable', 'Owner', 'Due'], [
    ['1', 'Emergency Spillway Sizing Calculation, sealed by the EOR. It covers the weir, freeboard, riprap/apron and overflow channel, and cites the governing sections of the CCRFCD Hydrologic Criteria and Drainage Design Manual, which is not in the project files.', 'P. Sarwal (prepare); J. R. Kessler, PE (seal)', '11/22/2026 [TRK] (the 10/09/2026 internal e-mail target of 11/13/2026 for clean sheets is superseded by the 10/31/2026 tracker)'],
    ['2', 'Revised C-9 (Sections 8.1–8.2) and C-6 (spillway relocation, berm 2,860.30 ft, overflow channel), with revision triangle 1.', 'P. Sarwal / M. Reyes-Ojeda', '11/22/2026'],
    ['3', 'Outlet detail corrected so it reproduces MDS App. D-2 (orifice plus weir, with 30 in RCP control and the field-verified stub invert). This is a precondition of the no-amendment finding. If D-2 cannot be reproduced with the existing 30 in RCP, a formal MDS amendment and CCRFCD re-acceptance are required before plan approval.', 'P. Sarwal', '11/22/2026'],
    ['4', 'Field verification of the existing 30 in outfall-stub invert and size at the SW corner.', 'Sundial survey', '11/13/2026'],
    ['5', 'HGL rerun at S-14/S-15 with tailwater ' + f(R['WS60_C2.6']) + ' ft and S-15 rim 2,860.30 ft (G-5). Correct Pipe Schedule A24. Check the S-15 exit velocity with an empty basin (normal-depth 14.25 ft/s at R14), and add an inflow energy-dissipation / riprap apron detail at S-15 on C-6 and C-9.', 'P. Sarwal', '11/22/2026'],
    ['6', 'G-6 spread/inlet calculation at the Windmill Ln./Desert Sage Pkwy. low point including the 88.4 cfs overflow; obtain Windmill Ln. record drawings and frontage topography.', 'P. Sarwal', '11/22/2026'],
    ['7', 'FM-26-100290 Sheet 4: drainage easement for the overflow channel outside Parcel "E"; QA/QC items 26–29 re-checked; EOR and drafter sign-off dated on the checklist Cover.', 'Survey lead; J. R. Kessler, PE', '11/22/2026'],
    ['8', 'Engineer\'s Estimate re-take-off of riprap (Item 2.42) and outlet (Item 2.45); bond figure updated.', 'Sundial estimating', '11/25/2026'],
    ['9', 'Written confirmation request to T. L. Anders, PE (CCRFCD) listing the berm raise, spillway relocation, storage-table row and outlet correction (Section 5). Tracker Item 8 stays open until the District replies in writing.', 'M. Braddock', 'Send by 11/13/2026 [TRK Item 8]'],
    ['10', 'Geotechnical recommendation for the raised berm and spillway fill (compaction, slope stability, seepage, riprap bedding/filter), as an addendum to BGI-2021-1147.', 'Geotechnical consultant via M. Braddock', '11/20/2026'],
    ['11', 'Confirm from the Phase 2 basin as-built and MDS App. E whether any Phase 1–2 flow or overflow reaches Parcel "E". If it does, the spillway design discharge must be recomputed. Correct the "shared onsite detention basin" wording on C-1, C-6 and C-8.', 'P. Sarwal', '11/16/2026'],
    ['12', 'Current field topography of the Parcel "E" south berm, the overflow channel and the Windmill Ln. frontage, replacing the 03/2021 flight (QC Tab 4 item 3). Complete the drainage response memo (overdue from 10/30/2026), carrying this memo\'s dispositions.', 'Survey (M. Halvorsen, PLS); P. Sarwal', '11/13/2026 (survey); 11/22/2026 (memo)'],
], widths=[0.3, 3.9, 1.5, 0.9])
P('Notices and obligations:')
B('**Clark County Public Works (D. Yeoman, PE): ** respond to G-4 through the annotated comment matrix. The response must include a red-line, clean revised sheets with a revision triangle and the sealed calculation, as the 10/09/2026 letter requires. No response has been given yet; the next submittal is 11/30/2026 [TRK].')
B('**CCRFCD (T. L. Anders, PE): ** no notice has been given to date. A written confirmation request (item 9) is required before the 11/30/2026 resubmittal. Sundial\'s no-amendment finding is not final until the District replies in writing. If the outlet cannot reproduce D-2 with the existing 30 in RCP (item 3), a formal MDS amendment is required before plan approval [MDS §7.3; FCD; COA PW Condition 2].')
B('**Callaway Land Partners: ** this memo is the owner notice. The berm raise, the 60 ft spillway and the overflow channel add earthwork and riprap, and the bond estimate changes with them (item 8).')
B('**Desert Sage Ranch Community Association: ** the O&M manual must cover the spillway and channel. This goes through Callaway as declarant.')
B('**Internal: ** the preliminary detention worksheet [PRE] is not transmitted and not cited. Any wish to use its parameters is a separate MDS amendment under §7.3, outside this resubmittal.')

# ---------------- Signature ----------------
P('')
P('Prepared for signature:', after=18)
P('______________________________________', after=0)
P('Max Braddock, Project Manager', bold=True, after=0)
P('Sundial Engineering & Survey · Job No. 2201-03', after=0)
P('Date: 10/31/2026', after=10)
P('Engineering content to be sealed by the Engineer of Record (Jonathan R. Kessler, PE, Nevada PE No. 14203) with the G-4 sizing calculation. This memo is a design-direction memo and is not a sealed calculation.', italic=True, size=9)

doc.save('/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx')
print('saved')
