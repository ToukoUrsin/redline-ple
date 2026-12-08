I checked the four defects the reviewer reported against the source files. All four were real, and I've fixed them in the record. It still opens cleanly (8 pages), and a rerun of the calculation script gives the same numbers.

**Fixes made**
1. **Item 054 is now closed, as REJECTED, dated 07/16/2026.** The register's conventions say a materials item is settled by ACCEPTED or REJECTED, so the rejection itself closes it. The record now tells you to set the register entry to Closed / REJECTED / 07/16/2026. Closing the item does not release the fill: the pad stays on hold and the eight prerequisites below stand. When the Contractor resubmits, the new work goes under a new register item and a new acceptance record; Item 054 is not held open for it. The Owner status for 07/20 now reads "Closed – Rejected; fill not accepted".
2. **Adrian Vance is now on the signature line.** The register names him as signatory on all Thelbridge verifications, and Karen Tarbray is shown as preparer. I also addressed the record to the Owner, Rachel Marlbeck, with copies to Rowan Bay, the structural engineer of record (Calloway Braddock), Vantree and Vance as register owner. That follows Minutes 026 item 26.4.3.
3. **Page citations are corrected.** Daily report 143 is on page 3 and reports 144–145 on pages 4–5. The Kelbrook report reference is now pages 18–19.
4. **Art. 3.3 is now cited and checked in full:**
   - 3.3.A (12 in maximum loose lift) is met: the log shows 8 in loose on all six lifts.
   - 3.3.B (moisture-condition each lift before compaction) is not met at FD-14 and FD-17 (6.1% and 5.8%). The rework item now requires it.
   - 3.3.D (no placement during rain that wets the fill above the 3.4.B moisture limit) is added to the Lift 5 rain finding. Whether the rain on the exposed lift pushed it over that limit hasn't been checked.

**Determination: REJECTED, and Item 054 is closed.** No test and no lift is accepted. No capillary break, vapor retarder, reinforcement or slab may go on the pad.

**Acceptance basis and limits.** Section 31 20 00 Rev.3, Art. 3.4.B requires two things at every test location:
- dry density of at least 95% of the maximum from an ASTM D1557 Method C (modified Proctor) test on the material actually placed; and
- moisture within −1% to +2% of the optimum from that same test.

Art. 3.4.D says density alone is not enough. Art. 1.4.C and 3.7.C say the reference values must come from the material actually placed.

The only D1557 test on file is Vantree's P04: 128.4 pcf at 9.2% optimum. That would give a minimum of 121.98 pcf and a moisture window of 8.2–11.2%. **Nothing in the record shows P04 applies to this fill, so I did not adopt those limits.** P04 covers only Larchwood Pit material. Your placement log says this fill came from the stockpile north of Block C, approved under RFI 079 subject to a gradation retest. That approval letter (TPM-25-079), the retest, any D1557 test and any classification of the stockpile material are not in the file.

Vantree's report SF-26-0708 measured against the wrong reference: a 2024 standard Proctor (D698) run on a clay borrow from another source, and it checked density only. Its "PASS" results are therefore not an acceptance.

| Test | Grid | Compaction vs P04 | Moisture vs 9.2% optimum | Result vs P04 |
|---|---|---|---|---|
| FD-14 | B-3 | 97.2% | −3.1 points | Fails moisture |
| FD-15 | D-5 | 96.2% | +0.6 points | Passes |
| FD-16 | F-4 | 95.7% | +1.2 points | Passes |
| FD-17 | G-2 | 98.2% | −3.4 points | Fails moisture |

Against Vantree's D698 reference, all four fail moisture. The field moistures run from 5.8% to 10.4%, a 4.6-point spread, which is wider than the 3-point window. So at least one location fails whatever the correct reference turns out to be.

**Is the testing and record enough? No.** The gauge, its calibration and the test count on Lift 6 (4 tests against 3 required) comply. Against that:
- **Lifts 1–5:** the log claims Vantree reports FDR-BA-01 to 05, but none is in the file, and other site records suggest testing only started on 07/08.
- **Missing records:** there is no source submittal or Block A placement plan. The proof-roll acceptance memo and the 06/19 test-strip results are also not on file.
- **Lift depth:** the gauge went 6 in into a lift of about 7.2 in, so the full thickness wasn't measured.
- **Report content:** the report lacks information the spec requires, and its issue time isn't stated, so the 24-hour reporting limit can't be checked.
- **Lift 5:** it was rained on and left for 8 days with no retest recorded.
- **Operator:** there is no qualification record for the gauge operator.

**Before anything is built on this fill**, each with an owner in the record:
1. A D1557 Method C test, gradation, plasticity limits and soil classification on the material actually placed.
2. The approval letter TPM-25-079 and its retest, a source submittal and a Block A placement plan.
3. Rework and full-depth retest at FD-14, FD-17 and any other location that fails once item 1 sets the reference, including bringing the moisture into range before compaction.
4. SF-26-0708 reissued with the required information.
5. Reports FDR-BA-01 to 05, or else full-depth verification or removal of Lifts 1–5.
6. The proof-roll memo and the test-strip record.
7. A retest of Lift 5 after the rain.
8. The gauge operator's qualification record.

**Corrections the record also makes:**
- The response to RFI 065 says one test per 500 sf, but Rev.3 says 5,000 sf, and Rev.3 governs.
- The response to RFI 118 cites the wrong article.
- The Contractor's 07/14 notice that "all four tests exceed 95%" is wrong as an acceptance statement.
- RFI 125 is answered: the moisture limit applies separately at every test location.
- Item 054 doesn't hold the 07/22 Level-3 pour, but it does hold the Block A slab work.

I haven't changed the register spreadsheet itself; the record tells whoever keeps it what to enter.

Files are in /filesystem:
- Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx
- work/calc_item054.py (calculation check)
- work/build_record_part1.py to part4.py (rebuild the record)