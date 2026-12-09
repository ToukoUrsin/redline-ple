I checked the seven defects against the source documents. All were real, and I've fixed them and rebuilt `submission.zip`. The bearing fix makes every allowable pressure more conservative, so a few footings grew. The campus total rose from $472,727 to **$483,695**. I re-ran my own checks on the unpacked archive (no grader is available), and all six files agree with each other and with the calculations.

**What was wrong and what I changed**
1. **Kettleridge proposal has expired.** It is dated 2026-08-14 and says "valid 90 days", so it lapsed on 2026-11-12. Its prices are still used as issued, as Basis of Design Rev 3 §5 directs. The design basis (§11 item 1) and the register now say that Kettleridge must revalidate or extend the proposal before the subcontract is let. Until then the pier prices and the campus total are budget figures only.
2. **Freezing-index column order.** The 1981–2010 file has no header, and the NOAA documentation describes only the 1951–1980 set. I now state that the columns are read in the documented 1.1-to-100-year order, which makes 556 °F-days the 100-year value. Confirmation of the column definitions is an open item. Either way the 42-in depth is the conservative result, and every pad bears at 42 in or deeper.
3. **Shear-wall footing orientation and overlap with F5.** The drawing shows only a point at station 77.0, with no wall direction. I now state the assumption: the long side runs across column line A.
   - The F5 and W1 footings physically overlap on every pad. They are sized individually under RFI-017 and must be detailed as a combined footing in the construction documents.
   - An RFI is raised to confirm the wall direction, and W1/F5 detailing is on hold until it is answered.
   - The eccentricity (at most 9.2 in) is within one-sixth of both footing dimensions, so the middle-third check holds whichever way the wall runs.
4. **Missing settlement references.** UFC 3-220-10 and EM 1110-1-1904, which the criteria point to (Appendix B-3.7 and B-3.9), are not in the data room. The design basis and a new register row (REQ-009) now say so, and that the RFI-019 method governs as a result.
5. **Construction hold points.** A new design-basis §10 covers:
   - no excavation below the shown depths, with any over-excavation reported to the Contracting Officer;
   - inspection of every subgrade by the Professional Geotechnical Engineer before concrete;
   - the CR-P5 air-entrainment and certification submittals, with a new register row (REQ-085);
   - the cement types required on the sulfate-exposed pads;
   - one pier modulus test per improved pad.
6. **Values closed by assumption.** Three items are now open requests rather than settled:
   - The minimum uplift factor of safety is named as missing from the data room. I use 1.5 as an interim value; every design is at 3.03 or more.
   - Owner confirmation is requested that the CR-P5 warehouse has no super-flat floor. If it does, CR-P5 needs a factor of safety of 3 or more and must be redesigned.
   - Confirmation of the 0.6D + W sliding load case is requested.
7. **Bearing margin on the CR-P5 shear-wall footing.** I added the plain general equation as a fourth method and dropped the depth factors from all four. Every footing was re-sized under the stricter allowable. The CR-P5 shear-wall footing is now 75 × 333 in, with 5.273 ksf applied against 5.296 ksf allowable.

**Final result**
- **Improved pads:** CR-P1, CR-P2, CR-P4 and CR-P6 sit on aggregate piers. CR-P3 and CR-P5 are plain spread footings.
- **Programme:** two rigs (CR-P1 + CR-P2, CR-P4 + CR-P6) at $80,000 for mobilisation. Campus total $483,695.
- **Governing constraint:** bearing governs on every pad.
- **Limits:** settlement is at most 0.945 in against the 1.0-in limit. The worst angular distortion is 0.81 of the 1/500 limit. All footings bear at 42–48 in, within the 42-in frost minimum.
- **Shear-wall footings:** sliding factor of safety is 2.56 or more on base friction alone, and uplift factor of safety is 3.03 or more.
- **Concrete:**

| Pads | Strength | Max w/cm |
|---|---|---|
| CR-P1, CR-P3, CR-P4 | 4000 psi | 0.50 |
| CR-P2, CR-P6 | 4500 psi | 0.45 |
| CR-P5 | 5000 psi | 0.40 |

- **Register:** 95 rows. Documents that are superseded, cancelled, from another site or for another class of structure are each marked as set aside.

Files are in `/filesystem/dc_structural__foundation_strategy__blind/output/`, with the calculation scripts in `/filesystem/dc_structural__foundation_strategy__blind/work/`:
- submission.zip
- foundation_geometry.json
- ground_improvement_plan.json
- foundation_schedule.xlsx
- foundation_feasibility_matrix.md
- constraint_register.xlsx
- design_basis.md