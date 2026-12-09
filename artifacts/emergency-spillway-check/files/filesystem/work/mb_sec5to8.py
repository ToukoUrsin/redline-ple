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
