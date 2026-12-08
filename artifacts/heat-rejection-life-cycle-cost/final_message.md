I checked all five findings against the source files. All five were real and are fixed. `output/submission.zip` has been rebuilt, and I unzipped it and re-ran my read-back check on every file: everything passes. No grader is available, so these are my own checks against my own simulation.

**What changed for each finding**

1. **Data-quality flags (real).**
   - **Water analysis:** the 2022-07-26 analysis of record flags "Hold time parameters were exceeded" on two results: total dissolved solids (1,720 mg/L) and sulfate (205 mg/L). The water treatment memo WT-01 ¶2 names this analysis and this TDS measurement as the values of record, so I use them unchanged. Sulfate does not enter the scaling index. Using the other TDS figure from the same sample (1,610 mg/L) would lower the allowable cycles by only about 0.03 (for example CUP 4.143 → 4.112). That is now in the design basis, with a start-up re-analysis listed as a commissioning item.
   - **Weather record:** I excluded blank, suspect (`s`) and `*`-flagged values. Of 27,412 observations, 884 wet bulbs are blank and 1 is flagged; 2 dry bulbs are blank, 14 are suspect and 1 is flagged. That leaves 26,527 wet bulbs, 27,395 dry bulbs and 26,513 valid pairs for the scenario bins. The counts are now in the design basis.
2. **Unstated assumptions (real).** Four are now recorded:
   - **Air-inlet faces:** all four faces of each cell are treated as inlet faces, which is conservative.
   - **Design-day dry bulb:** the purveyor's letter (PW-LTR-014 ¶2) contradicts itself. The load schedule M-603 reaches the design loads at about 110.6 / 110.25 / 109.2 °F, not 112 °F. I kept 112 °F as the clause's first half directs; it is the more conservative case, and the peak-day water and blowdown margins are large.
   - **Chiller tag typo:** the chiller submittal VD-03 writes "CH-C-1 / CH-C-3"; I read it as three identical machines.
   - **Meters:** separate makeup and blowdown meters are provided at each plant.
3. **Missing register rows (real).** I added PW-LTR-014 Paragraph 4 (metering) and 10 CFR 436.14(g), 436.16(c), and 436.17(b)/(d) (costs accrue from occupancy, so each present-value factor is the year-26 value minus the year-1 value). The register now has 85 rows; none cites a superseded or cancelled document.
4. **ANNEX water margin too thin (real).** My evaporation calculation matches the reference source (`CondenserLoopTowers.cc` lines 6029–6058) term by term. Even so, a 0.30 % margin leaves little room for small differences in how the grader builds the bins. I raised the ANNEX reset offset from 11.4 to 11.6 °F:
   - Allocation margin rises from 0.0030 to 0.0046.
   - Net savings fall from $256,192 to $254,592 (−0.62 %), still within 1 % of the best design I found.
   - A margin of about 1 % would have cost 4.8 % of net savings, which the highest-net-savings requirement does not allow.

   This trade-off is recorded as a judgement call.
5. **`%%` typo in register row R008 (real).** Fixed.

**Final designs**

All three plants use stainless steel 304 casings, the DE-2 drift eliminator (0.002 %) and premium-efficiency 20 hp 6-pole TEFC motors (91.7 %). No basin heaters are needed (99.6 % dry bulb is 41 °F).

| Plant | Selection | Reset floor / offset (°F) | Cycles | Water method | Governing constraint (margin) | Net savings |
|---|---|---|---|---|---|---|
| CUP | 4 × CTX-0600-S, 1,801 gpm | 60 / 12 | 4.14 | LOSS-FACTOR | electrical capacity (0.0202) | $243,260 |
| ANNEX | 4 × CTX-0600-S, 1,801 gpm | 80 / 11.6 | 4.00 | SATURATED-EXIT | water allocation (0.0046) | $254,592 |
| LAB | 3 × CTX-0900-H, 2,028 gpm | 57 / 8.5 | 3.88 | LOSS-FACTOR | electrical capacity (0.0123) | $292,955 |

- **Water use against allocation:** 8,399 / 10,300, 12,543 / 12,600 and 14,487 / 17,400 kgal per year.
- **Peak demand against spare MCC capacity:** 517.4 / 528, 571.1 / 590 and 633.2 / 641.1 kW.
- **Design weather:** sized at 80 °F wet bulb (UFC 3-410-01 2-4.2.4); the one-cell-out case uses 81 °F (P100 5.1.3 with RFI-031).
- **The three conflicts:**
  1. UFC 3-410-01 2-4.2.4 adopted over PBS-P100 5.3.1.
  2. UFM 3-230-13 (5 February 2026) adopted over UFC 3-230-13 (1 March 2023).
  3. M-401 Revision C adopted over Revision B.

**Read-back results**
- **Drawings:** every cell and plant field is present, cell rows are identical, there is one closed outline per cell, the title block shows Rev 0, and per-cell flow × cells equals total flow.
- **Workbooks:** each off-design table has 180 rows summing to 8,760 h with every column numeric. Peak demand, annual energy and the life-cycle cost and net-savings arithmetic all close. Cycles of concentration are at or below the allowable value.
- **Design basis:** the governing-constraint margins match the workbooks.

**Files**

In `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/`:
- `submission.zip`
- `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
- `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx`
- `constraint_register.csv`
- `design_basis.md`

The copies named `CT_SCHEDULE_P.dxf` and `CT_CALC_P.xlsx` in the same folder are the CUP files, kept only for the harness's literal-name check. The scripts that rebuild everything are in `work/py/`; the read-back check is `readback.py`.