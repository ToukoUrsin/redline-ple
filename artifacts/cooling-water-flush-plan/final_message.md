I checked all five findings against the files. Four were real and are fixed; the fifth was partly right. The rebuilt package is at `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`. The fixes moved the total from $52,404.25 to **$55,035.92**.

After rebuilding I reopened the zip:
- No placeholder text appears in any graded column.
- The cost lines add to the total.
- Water drawn balances: 613,665 gal = 479,332 to sewer + 49,824 hauled + 84,509 left in the circuits.
- Each stage's duration in the flush plan matches the schedule.
- Only FS-600-A and FS-1200-A are used, and everything finishes at hour 721, before the turnover limit of 1,128.

All checks are my own; there was no verifier.

**How I handled each finding:**
1. **Copper and zinc in rinse water (real).**
   - Each circuit's drained rinse water is now one batch, sampled before release, as the effluent accounting rules count it. I used the dilution model to work out the average metal content of each batch.
   - C8's zinc averages 1.22 mg/L, over the 1.0 mg/L limit, so its whole rinse is now hauled.
   - Copper on C4, C5 and C7 averages 0.82 mg/L (0.93 worst case) and C6 averages 0.39, so these stay on sewer after the sample.
   - Early batches are never released on their own; that is now the stated method, not a fallback.
   - Whether the sewer authority accepts this is open item OI-2, addressed to D. Marchetti, the authority's pretreatment coordinator.
2. **Conflict within the current UFC (real).**
   - Table 5-11 gives 10–12 days of film formation and 10–20 ppm silica maintenance. Tables 5-14 and 5-15 give 14–21 days, and paragraph 6-2.2.5 gives 80–100 ppm.
   - I keep 14 days and 85 ppm, because the spec says the passivation tables and the programme paragraph govern and the more restrictive requirement applies. The tolyltriazole maintenance level (1–2 ppm in Table 5-11 against a 10 ppm minimum) is resolved the same way.
   - All of this is now in the MOP conflicts section and the register.
3. **Superseded drawing M-PID-103 Rev A (real).** It is now listed as rejected, because M-601 Note 5 says Rev C replaces it. The MOP also records as defects that it carries the same issue date as Rev C and puts line 4033 in C4 instead of C5.
4. **No open-items section (real).** There are now three open items, each with the assumption used and what changes if the answer differs:
   - **OI-1:** the four missing pressure charts, requested from the commissioning authority (R. Aldana).
   - **OI-2:** sewer acceptance of the copper-bearing rinse batches.
   - **OI-3:** confirmation that the base-building softener can supply the turnover fills.
5. **Spent cleaner left standing (partly real).**
   - Drain and rinse now start the moment cleaning ends, with a 0 h gap on every circuit.
   - C1 is the exception: its six rinses need about 198,000 gal, and the site can draw at most 92,000 gal a day. Its rinses 1–2 follow the clean straight away and the rest run on later days.
   - By then C1 holds rinse water at about 1,189 µS/cm, not spent cleaner, in a carbon-steel-only circuit. The MOP records this reasoning.

**Plan as it now stands:**

| Cost line | Amount |
|---|---|
| Skid rental (16 unit-days) | $9,400.00 |
| Crews (26 shifts) | $21,320.00 |
| Water | $4,606.76 |
| Sewer | $4,505.72 |
| Haul | $8,370.44 |
| Chemicals | $6,833.00 |
| **Total** | **$55,035.92** |

This is the cheapest plan my search found, not a proven minimum.

- **Sewer and haul:** 479,332 gal goes to sewer against the 500,000 gal cap, and 49,824 gal is hauled.
- **Reused rinse water:** C5→C3→C4→C8→C2→C6→C7, one displacement each.
- **Governing constraint:** with C8's rinse now hauled, the sewer cap no longer binds (margin 0.0413). The rinse endpoint governs every circuit, measured in conductivity:

| Circuits | Margin |
|---|---|
| C4, C5, C7 | 0.0107 |
| C1, C2, C3 | 0.0198 |
| C6 | 0.0289 |
| C8 | 0.0359 |

The next tightest is the pump head on C5, at 0.0336.

These are unchanged:
- **Skids and flows:** FS-1200-A on C1–C3 (C1 needs 1,182 gpm) and FS-600-A on C4–C8. FS-600-B is never used.
- **Pressure tests:** C3, C5, C6 and C7 are retested at 127.5 psig, because their charts are not on file.
- **Treatment:** polysilicate on all circuits, with tolyltriazole on C4–C7. Passivation is 45 ppm silica held 14 days, then the charge is kept and topped up to 85 ppm with softened water.
- **Spent cleaner:** spent cleaner from C4–C8 is hauled.
- **Rinses:** 6 rinses on C1–C3 and C8, and 8 on C4–C7.

The zip holds `flush_plan.csv`, `chemistry_plan.csv`, `acceptance_matrix.csv`, `schedule.csv`, `resources.json`, `constraint_register.csv` (86 rows) and `MOP.md`.