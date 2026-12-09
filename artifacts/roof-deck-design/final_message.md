I checked all six reported defects against the project files, and all six were real. I fixed them in the design note and the register and rebuilt `submission.zip`. The deck design itself did not change, but deck laying at the end-lap joists is now on hold until the structural engineer of record (SEOR), Sandalwood Marlow, resolves a bearing shortfall (point 1).

**What was wrong and what I changed**
1. **Deck bearing at end laps (the one that matters most).** The joist schedule gives 2.5 in of top chord for the deck. Its note N2 says two lapping sheets share that width, so each sheet gets about 1.25 in. Five documents require at least 1.5 in: the design criteria cl. 10.6, joist schedule note N1, drawing S-501, and the deck catalogue cl. 4.1 and 7.4.
   - The design note now records this as a non-conformance and as the notice to the SEOR that note N1 requires (J. R. Marlow, PE), issued as an RFI with the deck submittal.
   - Deck laying at end-lap joists is on hold until the SEOR issues a bearing detail giving each sheet at least 1.5 in.
   - The note now says the catalogue's end-reaction table is only valid at 1.5 in of bearing or more. The 0.1875 in joist leg does meet the catalogue's 0.125 in minimum support thickness.
2. **MEP-PH-1 enclosure.** The drawings and the model's own description show it as louvred with an open top, but the model flags it as a solid obstruction. I kept it as a solid 12 ft obstruction because the model governs (design criteria cl. 5.5.1 and the A-201 Rev C notes). That is the basis of the 104.3 psf drift that governs the design. The note reports the discrepancy to the SEOR. If the SEOR changes the model to a porous enclosure, the drifts and zones Z01/Z02 must be re-derived.
3. **Thermal effects.** The note now states that thermal effects are excluded by agreement with the authority having jurisdiction (design criteria cl. 1.5 and 8.2, Owner's basis of design §9).
4. **Document-control gaps.** These are now listed as open items:
   - The lateral analysis report is dated 03 July 2026 but cites design criteria clauses 7.2 and 9.3, which first appear in Rev 2 of 31 July. I followed Rev 2 throughout; the SEOR should confirm or reissue the report.
   - A-202 Rev B (parapet details) and Appendix B of the lateral report are not in the project file; both are requested.
   - The project file has no record that receipt of transmittal T-118 was acknowledged.
   - T-118 and the S-501 drawing give it different titles; the revision (Rev 2) matches, so I used it.
5. **Missing register rows.** I added rows for the leeward drift rule (cl. 5.4.4), the four wind directions taken as a maximum not a sum (cl. 5.4.5), drift excluded from seismic weight (cl. 7.2.1) and the snow importance factor applied once (cl. 2.2). I also added the joist schedule notes N1, N2 and N3, catalogue cl. 4.1, 7.2 and 7.4, the 20 ga properties, and the thermal exclusion. The register now has 94 rows, none with more than 8 numbers and none citing a superseded document.
6. **Rejected sources.** The note now names them: the DC-1 Building B items in the equipment schedule are excluded, the 2019 ASCE 7-16 seismic run (0.407) is superseded by the ASCE 7-22 run (0.44), and the Canyon Ferry station data is a supporting record only.

I re-opened the rebuilt zip. Each new item appears in the files, and my independent check still finds no overlaps, no gaps, no deck over openings and no gravity or uplift failures.

**Final deliverable:** `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`, containing `deck_design.xlsx`, `roof_deck_plan.dxf`, `constraint_register.xlsx` and `design_basis.md`.

**The design (unchanged)**

| Zone | Deck | Where |
|---|---|---|
| Z01 | 18 ga, 36/9, 4 sidelap screws | East and west end strips and the corner at grid 1-A |
| Z02 | 18 ga, 36/7, 3 sidelap screws | Interior, including all the drift bands |
| Z03 | 22 ga, 36/9, 4 sidelap screws | Low-drift edge strips |

That is 3 zones, 14 rectangles, 2 gages and 2 attachment patterns, all within the criteria limits.

**Key results**
- **Design basis:** flat roof snow 43.66 psf, roof live load 20 psf, seismic weight 26.73 psf, roof diaphragm force 195.4 kip, roof wind forces 118 kip along x and 152 kip along y. The diaphragm classification is semi-rigid, computed for every lateral case.
- **Drift peaks:** 104.3 psf at the enclosure, 89.5 psf at the north screen wall, 34.0 psf at the north parapet and 98.2 psf at RTU-1.
- **Diaphragm checks:** largest in-plane deflection is 1.39 in against 1.60 in, and largest chord force is 30.6 kip against 38 kip.
- **Tightest check:** the collector force with the overstrength factor is **55.9 kip against the 58.0 kip limit**. Any change to the zone layout must be re-run through the in-plane model before release.
- **Quantities and cost:** 33,156 sf of 18 ga, 9,036 sf of 22 ga, 18,276 support fasteners and 7,966 sidelap screws, for an installed cost of **USD 226,683**.

**Open items in the note**
- The end-lap bearing hold (point 1) and the enclosure modelling question (point 2), both waiting on the SEOR.
- The erection-stage deflection limit (0.75 in) cannot be checked, because no project file records the erection load. The erector must state it and the SEOR must confirm the check before release.