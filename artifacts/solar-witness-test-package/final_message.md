I checked all six of the reviewer's points against the files, and all six were real. I've fixed each one in the package, refiled it (the stored copy matches the local file byte for byte), and logged the changes on the case. None of the fixes changes a carriage call, the two arrays needing a witness test, or the release list.

**What was wrong and what I changed:**
1. **Marden Falls records and anti-islanding limit:** Marden Falls has no application ID, feeder, inverter serials or firmware on file. No input document gives an anti-islanding pass limit: Lockmere tripped at 2.0 s and Marden Falls has no measured time. The request to the System Operations Center for Lockmere and Marden Falls is now held until these and the items below are on file. Standards Engineering is to set the limit before signing any waiver.
2. **Marden Falls basis statement:** its checklist says eligibility is judged against the list "at the time of commissioning". The procedure (ENG-PRC-014 §3, corollaries 1 and 5) ties it to the date Standards Engineering signs. The checklist is to be corrected before signing.
3. **Tresbay and the queue reports:**
   - The written withdrawal isn't in the files, and the withdrawal log has no Tresbay entry.
   - We still need the Town's letter and confirmation of whether it withdrew the waiver request or the whole application (PXA-2025-0061).
   - Tresbay's, Cravenwood's (PXA-2024-0779) and Lockmere's (PXA-2024-0793) applications appear in neither 07/14/2025 queue report; queue administration is to reconcile them.
4. **League milestones and customer notices:** I added a milestone table for each array. No dates are on record and no permission-to-operate estimates are given. Neither the Town of Holcott nor Darnwick CSD has been told a witness test is required; sending those notices is now an action, to be logged on items #47 and #48.
5. **Possibly copied entries:** Holcott's 3.8 Ω ground resistance is identical to Lockmere's, and its "T-4" transformer has the same ID as Tresbay's. Both are to be re-checked at the Holcott witness visit.
6. **List row references:** no checklist records its Certified Equipment List row, which the procedure requires. Rows 6 (Cravenwood), 14 (Lockmere) and 7 (Marden Falls) are to be entered before signing.

**Final results (record at 07/14/2025):**
- **Arrays in scope:** Cravenwood High, Darnwick Elementary, Holcott Library, Lockmere Middle and Marden Falls WRF. Tresbay is out: the case record shows it withdrew on 07/09/2025.
- **Carriage on the current Certified Equipment List (CEL-2025-Q2), checked against the inverter actually installed:**

| Array | Installed inverter | Call | Basis |
|---|---|---|---|
| Cravenwood | Solmery Power SM-215K-3P | Carried | Row 6 |
| Lockmere | Torvane Electric TE-180K ×4 | Carried | Row 14; 4 × 180 kW = 720 kW, matches nameplate |
| Marden Falls | Solmery Power SM-245K-3P ×4 | Carried | Row 7; 4 × 245 kW = 980 kW, matches nameplate |
| Holcott | Selvix SV-720 | **Not carried** | Only on the superseded CEL-2024-Q4 (row 29), which gives no waiver eligibility |
| Darnwick | Arvexa PV-750 | **Not carried** | On neither edition |

- **Witness-test package (Holcott and Darnwick only):**
  - **Tests** (procedure §4.2, IEEE 1547.1): protective trip tests, an anti-islanding test with the measured trip time recorded, and ride-through checks.
  - **Who:** the customer or its commissioning agent performs the tests; an Alleniom witness engineer, assigned by Standards Engineering, observes and signs them off.
  - **On file before testing:** the corrected checklist, an accepted test plan, the approved settings sheet, calibration evidence, qualified personnel, manufacturer UL 1741-SB evidence, inverter quantity/serials/firmware, the application ID and feeder, and the customer notice. Holcott also needs the ground resistance and transformer re-checks.
  - Neither array can get permission to operate until its test is signed off.
- **Arrays the System Operations Center can be asked to release:** Lockmere Middle School Array and Marden Falls WRF Array. Both are carried and both have live telemetry, as the telemetry standard (TCS-02 §5) requires. The request goes only once the signed waiver disposition and the open items above are on file. The waiver disposition is Standards Engineering's to make; I haven't made it.
  - Cravenwood can't be released yet because its telemetry isn't live.
  - Holcott and Darnwick need the witness test and telemetry first.
  - Tresbay is out of the batch.

**Case tracking:**
- Scheduling items #47 (Holcott) and #48 (Darnwick) sit under case #45, assigned to Evan Solberg (Standards Engineering), and now carry the notice actions.
- I recorded the batch determination on #45, plus a comment describing this revision.
- The package names the same two arrays as the scheduling items, so #45 stays closed.
- I tried to move #47 and #48 to "To be scheduled", but the tracking system wouldn't allow it, so they stay open as "New" until the tests are held.

Files are in the document store:
- /DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx