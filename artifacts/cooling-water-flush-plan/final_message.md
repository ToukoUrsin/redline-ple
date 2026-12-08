I checked all seven reported defects against the documents. Five were real and are fixed; for the other two I kept the plan and wrote the reasoning into the MOP. The rebuilt package is at `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`, and my own validation passes on it; there is no verifier here, so that is the only check run.

The total is still **USD 47,950.49**, because no stage, flow, route or volume changed. The schedule, water, discharge and power checks still pass, and there are no placeholders and no citations of superseded documents.

**Fixed:**
- **Rinse metals on C4–C8 (defect 3, real).** No document gives copper or zinc levels through the rinse; VD-06 Note 3 covers only the spent cleaner, which is already hauled. So whether the rinse meets the 1.0 mg/L sewer limit cannot be judged from the files. If I apply the spec's rinse decay to the metals (my assumption, not stated anywhere), the first one or two displacements come out over the limit.
  - The MOP now requires every C4–C8 rinse displacement to be held and sampled for Cu/Zn before release, and hauled if over 1.0 mg/L.
  - The rinse rows stay on sewer in the plan, so the possible extra cost is not in the total.
  - If the estimate is right, the extra cost is 48,705 gal hauled, USD 7,724.69 more (total USD 55,675.18). The sewer total would fall to 447,578 gal and the discharge margin would rise to 0.1048.
  - RFI-1 asks the chemical supplier, Cascadia, for the actual metal levels.
- **Safety data sheets (defect 4, real).** Every sheet in VD-07 has only sections 1, 2, 3, 4, 8 and 14, while 29 CFR 1910.1200(g)(2) requires all 16.
  - This is now logged as a defect, and RFI-2 to Cascadia requests complete sheets.
  - No product is to be handled until complete sheets are on site (first chemical use is hour 312), and checklist item 10 stays unsigned until then.
  - The safety section and the register now cite (g)(1), (g)(2) and (g)(8).
- **Sewer authority notice (defect 5, real).** The discharge procedure now includes notifying D. Marchetti, the sewer authority's pretreatment coordinator, before the first release. The register now has rows for the SW-03 general conditions, the discharge point and coordinator, the commissioning checklist items 1–11 and the full-SDS requirement (80 → 84 rows).
- **Open items (defect 6, real).** A new MOP section 10 lists each open request with its owner, deadline and the assumption used meanwhile:
  - RFI-1: rinse metal levels (Cascadia).
  - RFI-2: complete safety data sheets (Cascadia).
  - RFI-3: contractor to confirm that RFI-031's 540,000 gal figure is superseded by Rev B's 500,000 gal.
  - The missing hydrostatic test charts (commissioning authority).
  - The notice to the sewer authority.
- **C5 head margin (defect 7, real).** The MOP called C5 on an FS-600 a rejected option, yet the plan runs C5's turnover top-up on FS-600-A. The text now states that this run has a 0.0336 margin (130.17 ft needed against 134.70 ft available) and is accepted because the margin is positive and the duty is within the pump curve. I also added a table of each circuit's worst pumped stage.

**Plan kept, reasoning now in the MOP:**
- **Bypass spools during passivation (defect 1).** The spec's water accounting (cl.3.9) sets the passivation draw to zero and says the charge goes into the water left in the pipe after the rinse. Only the turnover step fills the circuit to its full system volume. So the heat exchangers, distribution units, cold plates and coil cannot hold water during the 14-day hold without drawing water the spec does not allow for. The pipework gets the full 14-day passivation, and the components are first filled at turnover with water already at 82 ppm silica, above the 40–50 ppm passivation range. This is MOP section 5, item 13; the protection column, narrative steps 6–8 and the chemistry notes now say so explicitly.
- **Passivation dose (defect 2).** The spec (cl.3.5) requires dosing on the full system volume, which gives 42 ppm silica and 12 ppm tolyltriazole across that volume. The reviewer is right that the water actually sampled will read higher, 56–62 ppm silica (16–18 ppm tolyltriazole), because only the pipe volume is circulating. No single dose could stay in range under both readings: even 40 ppm across the full volume gives 59 ppm in C7's pipe volume. The acceptance gate is a lower limit (at least 40 ppm), which every circuit meets either way. The expected readings are recorded for the turnover log and on each passivation chemistry row (MOP section 5, item 14).

**Key results, unchanged:**
- **Treatment:** polysilicate-azole on all circuits, with tolyltriazole on the copper circuits C4–C7, a 336 h hold, then turnover by keeping the passivation water and topping up.
- **Rinse:** 6–8 displacements per circuit, cascaded along C1 > C5 > C3 > C4 > C8 > C2 > C6 > C7.
- **Discharge:** spent cleaner from C4–C8 is hauled; everything else goes to manhole MH-14.
- **Pressure tests:** C3, C5, C6 and C7 are retested because their charts are missing.
- **Programme:** the last activity finishes at hour 865, against a turnover date of hour 1128.
- **Governing constraint:** the 500,000 gal sewer cap governs every circuit, with margin 0.0074 (496,284 gal planned to sewer).