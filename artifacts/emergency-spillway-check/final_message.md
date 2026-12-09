I've rebuilt the memo to Callaway (to Garrett Nokes, cc Lee Chastain), dated 10/31/2026, for your signature. It's 13 pages and answers each question once. The spillway as drawn does not hold up, and G-4 can't be answered from today's sheet. The basin needs a redesign before the drainage lead takes it on, and the first step is a ground survey. One correction to an earlier draft: it proposed a 60 ft east-berm spillway with the berm at 2,860.20 ft. That layout needs 2.215010101 ac against the 2.04 ac Parcel "E", so the memo withdraws it. Every value in the memo names its source record and is carried at full precision.

1. **Does the spillway hold up? No.** The 20 ft weir passes at most 36.179961714 cfs before water reaches the 2,859.20 ft top of berm. That is 40.9275585 % of the 88.4 cfs Phase 3 inflow (master drainage study, App. C-2/D-1).
   - With the outlet blocked, water reaches 2,859.7698550431 ft and overtops the berm by 0.5698550431 ft. Even with the outlet releasing its full accepted rate (App. D-2), it still overtops by 0.132213072 ft.
   - The as-drawn orifice can't produce the D-2 release rates, and the 30 in pipe holds only 20.5085696379 cfs flowing full.
   - There is no protection down the outer berm face, the apron can't reach grade as dimensioned, and the overflow has no defined path.
   - The C-9 storage table ignores the 0.5 % floor slope and the access ramp. With them, the basin is short of its 6.4 ac-ft allocation by 0.4074042697 ac-ft (floor slope) and 0.1491835032 ac-ft (ramp).
   - The QA/QC checklist wrongly cleared items 24–29, and neither the drafter nor the engineer of record dated their sign-off.

2. **Can G-4 be answered from today's sheet? No.** C-9 has no design discharge, calculation, spillway section, freeboard above the spillway flow, face protection or overflow route. Its two figures for crest height above the 100-year water level disagree (0.71 ft and 0.60 ft); the correct value is 0.59 ft. G-4 can only be answered with the revised C-6/C-9 and a sealed calculation in the 11/30 resubmittal.

3. **Does the revision trigger a master study amendment? No.** The revision keeps every trigger in master study §4.4/§7.3 and the district's letter unchanged: the 6.4 ac-ft allocation, the 78 cfs cap, 40.0 ac at 42 % impervious, the D-2 rating and the basin location. The revised basin meets or exceeds D-2 storage at every stage. The 09/25 preliminary detention calc is withdrawn because it would have triggered an amendment.
   - Tracker Item 8 (flood control district confirmation) stays open, because nothing from the district confirms it. A consistency letter goes to T. L. Anders, PE by 11/13/2026.

4. **What the revised C-9 must say:**
   - **Spillway:** moves to the south berm. Crest stays at 2,858.50 ft, 150 ft long by 6 ft wide, sized for 88.4 cfs with the outlet blocked (coefficient 2.6).
   - **Flow and freeboard:** flow depth 0.3717563870 ft, design water surface 2,858.8717563870 ft, top of berm raised to 2,859.90 ft. That gives 1.0282436130 ft of dimensioned freeboard.
   - **Armour:** continuous from the crest down the 3:1 face to a toe apron. Flow at the toe can reach about 19.3954714018 ft/s (frictionless upper bound).
   - **Basin:** inner top 288.8 × 195.0 ft, 3:1 inside slopes, flat floor at 2,851.00 ft (delete the 0.5 % note). The ramp moves to the north face, 148.3333333333 ft long.
   - **Storage:** 6.4411788889 ac-ft at the 100-year water level, net of the ramp. The memo gives the full note text and storage table.

5. **Where the overflow goes:**
   - **As drawn:** off the east berm onto Lots 51/52/57/58 with no channel or easement, then into the Windmill Lane gutter. That gutter low point is already over the spread limit per comment G-6, and the flow never reaches the shared outfall.
   - **Revised:** down the armoured south face into a lined channel across the Line B storm drain corridor to Windmill Lane. This needs a drainage easement added to final map Sheet 4 in this plan-check cycle. The 88.4 cfs also gets added to the G-6 Windmill Lane check.

**Holds and open items:**
- **Survey first:** the revised basin fits Parcel "E" only if ground at the toe is at or above 2,852.4978095400 ft. The records disagree: C-9 shows 2,853.00 ft (fits, with 1,806.72 sf to spare), but the C-1 monument at 2,852.14 ft would not fit. Toe-grade survey is due 11/13/2026.
- **Missing from the files:** the RFCD design manual (spillway, freeboard and interior-slope criteria), the water level in the receiving outfall pipe, a verified outfall pipe invert, and Priya's drainage response memo (overdue since 10/30).
- **Cost estimate:** has no spillway or block-lining line. The $5,357,000 bond basis should not be posted until the estimate is re-issued.
- **Schedule:** the 12/18/2026 recording date isn't supportable. Second-round review normally takes up to 20 business days, which runs to 12/28/2026; only 14 weekdays separate 11/30 and 12/18.

The calculation scripts and values are in `/filesystem/work/`, including `final_design_values.json` and `toe_velocity_check.py`.

Files are in `/filesystem`:
- Memo_to_Callaway_Spillway_2026-10-31.docx