All three defects were real, and I've fixed them in the record. I regenerated and reopened it (now 8 pages): the new text is in, and the other figures still match the calculation script. The determination is unchanged: **REJECTED**. The finished record is `/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx`.

**Fixes from the review**
1. **Full lift depth.** I removed the "normal practice and not a non-conformance" wording from finding F7. Vantree's probe went 6 in into a compacted lift about 7.2 in thick, so the bottom 1.2 in or so was never measured. Article 3.3.C requires the limits to be met throughout the full thickness of the lift. F7 now says Lift 6 is not shown to comply through its full thickness. The same point is now in the Section 5 limits on what the testing can support. The retest item (5.1 item 4) now requires the probe depth to match the measured compacted thickness, or the thickness to be confirmed at each location.
2. **Missing articles.** Section 3.1 now lists Article 3.3.A: loose lifts may not exceed 12 in, and the 8-in lifts comply. It also lists Article 1.2.A.4: oven-dried moisture (ASTM D2216) is the deciding method if the gauge moisture is disputed. The retest item requires that method in that case, which bears on the open RFI 125.
3. **Progress and daily reports.** These are now cited in the findings:
   - **F8 (timing):** Monthly Progress Report 14 (page 4, section 5.3) says the pad was "substantially complete late in" June. Daily Field Report 143 (06/30, 13:00 entry) has fill placement "continued in support of Vantree field density testing scheduled for the following week". The placement log shows only Lift 5 on 06/30 and nothing from 07/01 to 07/07. The records don't agree on how much of the pad was finished, and Rowan Bay must reconcile them.
   - **F9 (rain):** Lift 5 sat uncovered for 8 days. The site gauge recorded 0.42 in of rain overnight into 07/01 and 0.08 in on 07/02. The log shows no retest of Lift 5 before Lift 6 (Articles 3.3.D and 3.8.A). The daily reports on file end on 07/02, so rainfall for 07/03 to 07/07 is not recorded anywhere.

**Acceptance basis and limits**
- **Basis:** Section 31 20 00 Rev.3, Article 3.4.B. At every test location the fill needs at least 95% of the maximum dry density and moisture within −1% to +2% of optimum. Both values must come from an ASTM D1557 Method C test on the material actually placed, and both apply through the full lift thickness (Articles 1.3.E, 1.4.C, 2.1.D and 3.3.C).
- **Density alone can't accept a location** (Article 3.4.D). The EOR confirmed on register Item 027 that the two criteria apply independently.
- **Limits:** the actual numbers can't be set yet. The fill came from the stockpile north of Block C, approved under RFI 079 subject to a gradation retest, and there is no D1557 test on that material in any file.
- **References that don't qualify:**
  - Vantree used the 2024 standard Proctor (D698, 118.6 pcf / 12.1%) on a different source, Wexford Ridge silty clay. The spec says D698 can't be the acceptance basis, and the 2025 modified Proctor supersedes it.
  - The Contractor's log carries the Larchwood Pit modified Proctor (128.4 pcf / 9.2%), copied from the Block B fill record. It is a different source, so it can't be used either (Article 3.7.C).

**Results**
- **Vantree's reference:** compaction was 103.6–106.3%, but all four tests are 1.7 to 6.3 points dry of optimum. The report never checked moisture.
- **The Contractor's own basis (minimum 122.0 pcf, moisture 8.2–11.2%):**

| Test | Compaction | Moisture vs optimum | Result |
|---|---|---|---|
| FD-14 | 97.2% | −3.1 | fails moisture |
| FD-15 | 96.2% | +0.6 | passes both |
| FD-16 | 95.7% | +1.2 | passes both |
| FD-17 | 98.2% | −3.4 | fails moisture |

- **Any future Proctor:** FD-16 (10.4%) and FD-17 (5.8%) can't both fall inside one moisture window, so Lift 6 needs rework whatever the stockpile test shows.
- Rowan Bay's 07/14 statement that "all four tests exceed 95%" is not accepted because it leaves out the moisture criterion.

**Is the testing enough?** It is enough to reject but not to accept.
- **What was right:**
  - The test method is the one specified.
  - The gauge was in calibration and checked on site that morning.
  - Four tests on 11,400 sf meets the minimum of three per lift. RFI 065's "one test per 500 sf" contradicts the spec and needs correcting.
- **What's missing or doubtful:**
  - There is no Proctor test on the placed material.
  - The report lacks content Article 3.7.B requires: correct reference values, moisture deviation, and a pass/fail against both criteria.
  - The bottom of the lift wasn't measured.
  - Vantree left at 11:30 while the records conflict on when placement was finished, so the tests may not reflect the finished lift.
  - These are cited but not in the files: the Lift 1–5 density reports, the subgrade acceptance memo, the proof-roll and test-strip records, the RFI 079 letter and retest, and the technician's qualification record.
  - RFI 125 on this same report is still open. The record answers it: moisture is judged at each location on its own.

**Needed before anything is built on the fill.** No area of the pad is released until all of these are in hand:
1. Qualification of the stockpile material: gradation, Atterberg limits and soil classification, plus the RFI 079 letter.
2. A D1557 Method C test on the stockpile material.
3. Rework of Lift 6 at Rowan Bay's expense, at least at grids B-3 and G-2 and any area placed after the tests.
4. Retests that pass both criteria over the full lift depth, with oven-dried moisture as the deciding method if gauge moisture is disputed.
5. A reissued Vantree report.
6. Lifts 1–5 re-evaluated against the new values, with the missing records. The spec requires those lifts to be reworked unless the EOR (Gregory Nash) gives a written disposition to accept them as they are. That is the only question the record can't settle.
7. Confirmation the pad is protected and undisturbed when it is covered.
8. A new Thelbridge acceptance record and a written verification signed by Adrian Vance.

The record also serves as the non-conformance notice and rework instruction to Rowan Bay. It is copied to the Owner, EOR, Vantree, Kelbrook and Rowan Bay. Item 054 isn't a condition of the 07/22 Level-3 pour, so this rejection doesn't by itself hold that pour.

The task didn't ask for any action in the project systems, so I haven't changed the register or sent anything. The calculation script is at `/filesystem/work/calc.py` and the script that builds the record is at `/filesystem/work/build.py`.