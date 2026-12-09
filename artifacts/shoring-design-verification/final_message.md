I checked all eight of the reviewer's defects against the record, and every one was real. I fixed all of them and regenerated the memo. On re-opening it, all the template sections are still there, no instruction text is left, and it now runs to 13 pages. **Item 048 is still not verified: it stays Open and the 08/10/2026 plant-room excavation stays on hold.**

**What I fixed:**
1. **Water pressure below the bottom of the pit and the toe in the aquifer (high).**
   - The geotechnical report §8.2(3) requires the sheeting to be designed for the difference in water pressure across it. Rev.2 carries water pressure only down to subgrade, so it leaves out about 998 psf over the 6.5 ft embedment: 6,490 lb/ft, or 147,638 ft-lb/ft of extra moment.
   - With that load added, the toe factor of safety is 0.96 even at Kesterline's own clay strength of 1,400 psf, and 0.50 at 1,100 psf.
   - Lowering the sheet tip to El. 719.5 puts it in the aquifer below the clay. That reverses the basis recorded when Item 006 was closed: a cutoff wall toed in the clay at El. 722.0, with no pumping. It is also why the dewatering plan 31-DW-A covers Block A only. There is also no detail for sealing the clay layer at the toe, which report §9.6 requires.
2. **Settlement under the mat (medium).** My earlier "cannot be evaluated" was wrong; the report's soil parameters settle it. The added load at mid-depth of the clay (358.8 psf) gives about 2.1–2.4 in ultimate settlement. My method gives 2.06 in for the report's 300 psf example, against its 2.1 in. That is more than the 1.0 in limit in Spec 31 20 00 §3.6. So the excavation as designed would cause settlement under the mat, and extra drag-down on the piles, beyond tolerance.
3. **Third clay strength (medium).** The EOR's pile calculation CB-GEO-004 uses 1,820 psf, citing the same report. I flagged this conflict with 900–1,100 psf (logged) and 1,400 psf (Kesterline). Kelbrook must now confirm which strength governs for each use, cross-referred to Item 049.
4. **Anchor testing (medium).** Rev.2 drops the Rev.1 creep testing and treats the proof test as proof of performance. It also relabels the 20 psi bond stress from a design value to an ultimate one. Its factor of safety of 1.93 is below the usual 2.0. Performance and creep tests to PTI DC35.1 / FHWA are now required as a hold point before production anchors.
5. **Distribution (medium).** The memo is now issued on Distribution List 5.4 (Hold-Point Release), adding M. Whitfield (Rowan Bay field) and T. Brennard (Vantree). Kelbrook and the Thelbridge reviewers remain as extra copies.
6. **Other conditions on the 08/10/2026 start (medium).** The start is also conditional on closing Item 049 and on the groundwater part of Item 056, so closing Item 048 alone would not release it. Under the 07/09/2026 meeting minutes, no mobilization (sheet piles, anchors or wells) may begin before written verification.
7. **Rev.1 sections still in force (low).** The §11.4 wale is sized for the dry-case 15,700 lb/ft. The §13.2 action level stops excavation at 1.20 in of deflection, below Rev.2's predicted 1.3 in. Both are now in the findings and in the table as checks that cannot be carried forward.
8. **Record discrepancies (low).**
   - The EOR is to correct S-101's reference to S-201/4, which is a waterstop detail, and issue the missing boundary detail.
   - Deep piezometer P-04 in boring B-04, inside the pit and sealed through the clay, must be protected or grouted closed full depth, and replaced outside the pit.
   - Rev.2 must be formally transmitted through Rowan Bay, with EOR review.
   - Register errors are noted for correction: specification section 31 41 00 vs 31 50 00, the Rev.0 dates, the Item 010 response date being earlier than the letter it cites, and the comments due under minutes action AI-26-06.

**Outcome:**
- **Checks that carry forward as they stand:** the logged water levels, the water and overburden parts of the lateral load, the seals on the wells and gauges through the clay, the tendon capacity (140 kips), and the PZ-35 section capacity (121 kip-ft/ft).
- **Checks that cannot:** all the others, including the clay-dependent toe check (factor of safety 0.31–0.81, or 0.96 with the omitted water pressure, against 1.5 required). The anchors bond in clay, not sand and gravel (0.60–0.74). Base heave relies on undesigned relief wells: 0.58 at the logged water pressure and 1.48 at Kesterline's stop trigger. The excavation pause must start at El. 735.6, not El. 732.0.
- **Effect on permanent work:** the anchors would pass through the mat's elevation band and the pile group. Pumping would cause about 2.1–2.4 in of settlement against a 1.0 in limit. The wall is not stable on the logged clay strength. Excavation would also cut P-04, opening a path through the clay into the aquifer at the pit base.
- **Needed before excavation (7 items):**
  1. Kelbrook: confirm the clay strength and other design parameters, and assess settlement and drag-down.
  2. Rowan Bay: a Block B dewatering submittal, including the P-04 work and reconciliation with Item 006.
  3. Kesterline: a complete sealed resubmission.
  4. Rowan Bay: a survey of the built piles and mat edge, with an anchor clearance check.
  5. Calloway Braddock (EOR, G. Nash): confirm the mat and piles can take the effects, check uplift on the plant-room slab, and correct the S-201/4 reference.
  6. Rowan Bay, with EOR review: formal transmittal of Rev.2 or its replacement.
  7. Thelbridge: log the submittals and verify again.
- **08/10/2026 start:** not released. Only 21 days remain, and dewatering would have to be running by 07/27/2026. Rowan Bay is to report the effect on the schedule.

**Register response for Item 048** (A. Vance, 07/20/2026):
- **Response:** "NOT VERIFIED…", covering the toe failure including the omitted water pressure and the Item 006 reversal, the anchors, base heave, the supersession errors, the 2.1–2.4 in settlement, P-04, and the hold on excavation and mobilization (also conditional on Items 049 and 056). 31-SH-B is returned Revise and Resubmit. The full text is in the memo.
- **Status:** Open (Not Verified; excavation hold). The verification date stays blank.

I still have not entered this in the register spreadsheet.

Files are in /filesystem:
- Thelbridge_Verification_Memo_Item048_BlockB.docx
- _work/build_memo.py (generates the memo; the previous version is kept as _work/build_memo_v1_backup.py)
- _work/item048_checks.py (the recalculation, now including the new checks)
- _work/item048_checks_output.txt (its results)