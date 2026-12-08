I checked all seven reported defects against the source files. All seven were real, and I've fixed each one. The memo has been regenerated, and I reopened it (and converted it to PDF to check the layout) to confirm the changes. The disposition is unchanged: **Item 051 is NOT VERIFIED and stays Open.**

**The seven fixes:**
1. **Drawing revision that doesn't exist, and missing load source.** The S-101 revision history shows Rev.0 08/22/2025, Rev.1 10/03/2025, Rev.2 12/12/2025, Rev.3 03/06/2026 and Rev.4 05/29/2026. There is no Rev.2 dated 09/12/2025; when the calculation was issued (09/30/2025), only Rev.0 existed. The memo had wrongly called this a superseded revision. A new Finding 4.4A now records it as a document-control discrepancy. It also records that the column loads (265–432 kip) come from "structural model Rev.A (09/22/2025)", which is not in the record, so none of the footing loads can be traced. Items A1 and A3 now require the load source and the drawing revision used.
2. **Calculation seal not evidenced.** Only the .xlsx of CB-GEO-007 is on file, and its cover refers to a signed cover in the issued PDF. The documents list now says the seal and the checker's signature (M. Halbrook) are not evidenced. New item A10 asks Gregory Nash for the sealed PDF.
3. **Owner's Basis of Design memo (06/12/2025).** It is not in the record, and its wording (0.5 in between adjacent footings plus 1/500) differs from Article 3.6.A (0.5 in over 30 ft). I removed the claim that "the values happen to be the same". The memo now treats it as unverified and not used. New item A11 asks for the memo itself, or written confirmation that Spec 31 20 00 Rev.3 Article 3.6 supersedes it (Nash, or Rachel Marlbeck if it is an Owner document).
4. **Which footing governs.** The calculation takes F-C6 (432 kip) as governing. The monitoring record calls C-7 the "heaviest tributary load", and MP-7 is the worst point (0.61 in against 0.58 in at MP-6). This conflict is now in Finding 4.4, and A1 requires the engineer of record to confirm the governing footing against current loads and the MP-7 data.
5. **Wrong references to the geotechnical report.** The calculation cites §5.4 for the 4,000 psf bearing, but the report has no §5.4. It cites §4.3 for clay thickness and drainage, but the clay is described in §6.3. It cites §5.2 for unit weights, but §5.2 gives only σ'0 (the unit weights are in §6.3 and the Vantree index data). These are now in Finding 4.1, and A1 requires them to be corrected.
6. **σ'0 contradiction.** I deleted the unsupported "750 ft grade profile" statement. The memo now says my estimate for the Block C profile is 1,685–1,810 psf, against the reported 1,850 psf, and that the source of the reported value is to be confirmed under A7.
7. **Script label.** `item051_checks.py` now prints both the total ratio (6.3 / 6.0) and the consolidation-only ratio (5.4 / 5.1).

**Key results (unchanged, and consistent across the memo and scripts):**

| Quantity | Value |
|---|---|
| Clay consolidation, using the calculation's own inputs | 5.42 in (5.12 in if recompression is counted first) |
| Total settlement, adding the calculation's 0.90 in short-term figure | 6.32 in, about 6 times the 1.0 in limit |
| Clay stress increase at which the 1.0 in limit is used up | about 140 psf |
| Difference between neighbouring footings, from my stress check | about 1.6 in, against 0.5 in over 30 ft |
| Bearing pressure if the 7'-6" footing on S-201 is what was built | 7,680 psf, against 4,000 psf allowable |
| Measured settlement at MP-7 | 0.61 in on 06/26/2026, rate rising |
| Time to reach 1.0 in at the current rate | about 78 days, around 09/12/2026 |

**Disposition:**
- No additional load may go on the Block C footings until Gregory Nash, the Structural Engineer of Record, issues a written disposition (Article 3.6.B).
- The record doesn't show whether any part of the 07/22/2026 Level-3 placement sits on Block C columns. Any part that does stays on hold.
- The required written notice to Gregory Nash and the "approaching the limit" report were never made. The memo asks Adrian Vance to send the notice.

**Needed to close the item:** the list now runs A1–A12. A1–A3, A6, A9, A10 and A11 fall to Gregory Nash (Calloway Braddock), with Rachel Marlbeck confirming A11 if the Basis of Design memo is an Owner document. A4 and A5 (as-built footing records and continued monitoring) fall to Rowan Bay. A7 is Kelbrook's (Roscombe) and A8 is Vantree's (Brennard). A12 is the Thelbridge re-verification by Nimkar and Vance.

The memo keeps all five sections and the signature block of the form, from Rahul Nimkar to Adrian Vance, with a copy line added for Rachel Marlbeck, dated 07/20/2026. No email or register update was requested, so I didn't send or change anything.

Files are in /filesystem:
- Thelbridge_Verification_Memo_Item051_BlockC.docx
- work/item051_checks.py
- work/boussinesq_check.py
- work/item051_crosschecks.py
- work/build_memo.py