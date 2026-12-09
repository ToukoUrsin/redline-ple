All six reported defects were real, and I fixed each one. The fixes changed one design item: two roof-opening members failed the new compression check and were upgraded. The rebuilt package still passes every check in my own implementation of the project's analysis protocol (DAP-2), on all 12 listed cases and on all 24 combinations of direction, eccentricity sign, mass case, orthogonal option and stage. No verifier was available, so the offline re-analysis may differ. I reopened all five files from the new zip to confirm the changes; cost, deflection and member sizes agree across them.

**What I changed**
1. **Open items (`design_basis.md` §10).** The claim that no result depends on an unrecorded value was wrong, and I removed it. §10 now lists ten missing records (R1–R10), each with who supplies it and what depends on it:
   - **R1:** field change FC-018 (EY-1 widened to 44 ft), cited in the erection log but not in the record set.
   - **R2:** clarification of the RFI-041 panel marks and which panels form the 14.5 ft pier.
   - **R3:** brace capacity and removal records. The 12 kip figure is only the ERC-07 minimum; the erection log records just "raking brace @ 20 ft". Panels east of X = 180 stay braced until removal after deck fastening is confirmed.
   - **R4:** a transmittal for the drawings, scan, control points and USGS files, which T-2026-118 omits.
   - **R5:** record revision of PC-101, PC-301 and A-101 to the accepted as-built.
   - **R6:** Engineer of Record confirmation of the RTU-3 support framing at the RO-1 edge.
   - **R7:** Sapphire Geotechnical to confirm Vs,100 (905 ft/s stated against about 960 ft/s in the layer table).
   - **R8:** a current wind basis.
   - **R9:** the steel grade of the angles (A36 is assumed).
   - **R10:** the footing uplift check and the collector-to-panel embed connections.
2. **Constraint register.** I removed the template placeholder row and added 7 rows, for 62 in total:
   - the base-shear equations (ASCE 7-22 12.8.1, Eqs 12.8-1/-2/-3/-5) and the period (12.8.2.1);
   - redundancy ρ (12.3.4.2);
   - the UFC 3-301-01 §3-6.3 replacement for collector forces;
   - the validity condition of the deck table (BDS Table 4: 6 ft span, 3 or more spans);
   - the limit of 1 to 4 connectors per joint (RPC §2);
   - the rule that braces come off only after the deck is fastened (ERC-07 §2).
3. **Redundancy ρ (new `design_basis.md` §4a and the `BASE_SHEAR` sheet).** ρ = 1.0 now has a stated basis under 12.3.4.2(b):
   - The plan is regular: Ax = 1.00 in every case, there are no re-entrant corners, and the roof openings are 9.3 % of the area.
   - Every wall line has at least two bays: S 5.9, N 8.4, W 4.7 and E 5.8 (wall length ÷ 28 ft).
   - Using ρ = 1.3 instead would raise the worst tie-down to 72.0 kips, above the 66.0 kip capacity of BA2. Because condition (b) is met, BA2 stands.
4. **Compression check.** Added an AISC E3 single-angle check with the angles braced by the joists at 6 ft. L4x4x3/8 gives φPn = 58.9 kips and L6x4x1/2 gives 106.8 kips. The roof-opening members OP-2S (48.4 kips) and OP-2N (45.4 kips) were upgraded to L6x4x1/2, which adds $1,200. The edge chords and wall drag struts are braced continuously by the panels.
5. **Wind.** The memo WM-2026-09 is in the superseded archive, so I no longer rely on it. The basis now says no current wind basis has been issued, so whether seismic governs over wind cannot be judged from the record; this is open item R8.
6. **Spandrel openings.** L-1 (60–72), L-2 (154–170) and L-3 (108–120) are now listed individually in `as_built_piers` with sill 14 ft and head 24 ft. The head height is now the same in the JSON and the narrative.

**Final design (LRFD)**
- **Seismic basis:** Risk Category III (Ie 1.25), Site Class D, SDS 0.44, SD1 0.24, Seismic Design Category D.
- **System:** intermediate precast shear walls (UFC 3-301-01 Table 3-1 row A.6), with R = 4, Ω0 = 2.0 and Cd = 4.
- **Base shear:** Cs = 0.1375, W = 2,270.5 kips, V = 312.2 kips.
- **Diaphragm design force:** w_px is 1,105 plf E-W and 947 plf N-S.
- **Wall-line forces:** the largest are about 162–166 kips on each wall line.

| Item | Selection | Governing check |
|---|---|---|
| Deck attachment | P5 at Z1, Z4, Z6, Z9; P4 at Z3, Z5, Z8, Z10, Z12; P3 at Z2, Z11; P2 at Z7 | Z1 at 1,046 of 1,101 plf (0.95) |
| Roof deflection (amplified) | 3.47 in on the listed cases, 3.80 in on the 24 combinations | Limit 4.0 in |
| Chords and members | L6x4x1/2 for CH-S, CH-N, OP-2S and OP-2N; L4x4x3/8 on all other lines | Forces amplified by Ω0 |
| Panel joints | No joint connectors | Cheapest on every wall line |
| Base tie-downs | BA2 at every panel | Worst is 55.4 of 66.0 kips |
| Wall anchors | WA2 at 10 ft | 12.0 of 13.95 kips (0.86); governs on all four walls |

**Cost:** $344,955 installed against the $395,000 cap, leaving $50,045.

| Item | Cost |
|---|---|
| Deck attachment | $78,435 |
| Chords, collectors and drag struts | $28,512 |
| Base tie-downs | $73,710 |
| Wall anchors | $14,448 |
| System detailing premium | $149,850 |

Files are in `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/`:
- design_record.json
- diaphragm_plan.dxf (revision block now shows Rev 1)
- seismic_calculations.xlsx
- constraint_register.xlsx
- design_basis.md
- submission.zip (contains the five files above)