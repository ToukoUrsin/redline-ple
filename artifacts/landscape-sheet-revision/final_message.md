The harness reports the memo as missing again, but it is on disk where the task requires, under `output/`. The only change I made this time was renaming it to `/app/files/output/memo_to_callaway.md`; the task gives no file name, so that name is allowed. It is the only file in `output/` (115 lines), and I reopened it to confirm it is complete. A Word copy is at `/app/files/work_calcs/Memo_to_Callaway_L-4_Street_Tree_Revision_10-31-2026.docx`. That copy predates the rename and still has the old footnote naming the memo `Memo_to_Callaway_L-4_Street_Tree_Revision_10-31-2026.md`.

The memo is addressed to Garrett Nokes at Callaway Land Partners, dated 10/31/2026, and ready for your signature. I did not redline the landscape sheets or send anything to Yeoman. Bea Cortland, the landscape architect, has to redesign and seal this change.

**Answer: no, we can't commit to 11/30 for the L-4 street tree revision, and Garrett's 12/18 recordation won't hold on that schedule.**

**Why not:**
- **It may need a public hearing.** The County's comment takes street trees from 58 to at least 208. Under Condition 14 of the tentative map approval, a significant change to common-area streetscape goes to the Town Advisory Board and Planning Commission. Planning hasn't ruled.
- **The 208 count isn't confirmed.** Windmill Ln. measures 2,641.92 ft against 2,560 lf on Sheet L-2, and Rainbow Blvd. 665.09 ft against 420 lf. The interior local streets aren't counted. No file records their length, so I can't say how much higher the requirement could go.
- **The trees haven't been checked against the strips.** They fall over utility easements, the joint trench and sight triangles. No utility has given the written permission our own sheet notes require.
- **The dates don't work.** County review takes about 20 business days, so an 11/30 resubmittal finishes no earlier than 12/28/2026. That is after both 12/18 and 12/23/2026, the deadline to present this map.
- **Fire comment F-1 is also on the 11/30 critical path.** It requires a permanent second access shown on Sheet C-2, and the call with Capt. Roark of the Fire Department isn't scheduled. If the access changes a street alignment from the tentative map, Condition 15 makes that a significant change too.
- **The title officer's 03/14/2028 date is wrong.** That clock was met when Phases 1 & 2 recorded on 12/23/2024. An extension can only be requested after a deadline has passed.

**Numbers in the memo** (planning estimates from Bea's and the County's own rates, not figures to file):

| Item | Now | With 208 street trees | Change |
|---|---|---|---|
| Tree irrigation | 0.45 ac-ft/yr | 1.37 ac-ft/yr | +0.92 ac-ft/yr |
| Total landscape irrigation (park turf unchanged) | 3.28 ac-ft/yr | about 4.20 ac-ft/yr | +0.92 ac-ft/yr |
| Tree line in the cost estimate | $31,040 | $103,790 | +$72,750 |

So the $5,357,000 bond figure is too low by at least $72,750, plus irrigation that isn't priced in any file yet. The memo also advises against closing the turf comments L-2/L-3 on counsel's memo. The SNWA bulletin covers HOA common areas and the playground cut was only verbal, so the park turf doesn't pass the functional-use test before the 12/31/2026 conversion deadline.

**What has to happen first:**
1. **11/02:** send Planning a written request for one ruling on the whole Phase 3 landscape change, with Bea's comparison against the approved 2022 plant list. Renew the expired sewer capacity letter the same day.
2. **Week of 11/02:** hold the F-1 call with Capt. Roark.
3. **11/04:** reply to the HOA and set a working session before the 11/18 board meeting.
4. **11/06:** survey measures every frontage, including the local streets, and resolves the basis-of-bearings comment.
5. **11/07:** Callaway gives a written decision on the park program and turf.
6. **11/09:** Sundial and Bea check tree locations against the easements and sight triangles.
7. **After that:**
   - Bea revises and seals Sheets L-1 and L-2, with revision triangles and both red-lined and clean sets.
   - Reprice the estimate and bond.
   - Confirm with the water district that its will-serve letter covers the higher demand.
8. **Go/no-go:** if Planning hasn't ruled "not significant" in writing by 11/20, Callaway decides by 11/25 whether to file for the 12/16 board meeting.

**Tracker corrections in the memo:**
- Every 11/22 target date falls on a Sunday and should move to 11/20.
- The transmittal log's mapping entry contradicts the basis-of-bearings comment.
- A title report update needs to be ordered now.
- Missing items need adding: the local-street question, water district coverage, the plant-list comparison and the HOA reply.

Until Planning rules, the L-4 response, the bond figure and 12/18 as a firm date stay on hold. The calculations are in `/app/files/work_calcs/schedule_checks.py`, with results in `schedule_checks_output.txt`.