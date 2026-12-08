I've rebuilt `submission.zip` with fixes for all eight of the checker's findings; each was confirmed as a real defect. The design and installed cost are unchanged, and my own re-check script reads the rebuilt package back and finds 0 mismatches against a fresh re-analysis. Release for construction still waits on the AHJ's review of the analysis model, which has not been submitted yet.

**Package:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`, containing exactly:
- `lateral_schedule.xlsx` (nine sheets, from the template)
- `diaphragm_plan.dxf`
- `constraint_register.xlsx` (110 rows on sheet Register; every value was found in the source text it cites)
- `calculations.pdf` (11 letter-portrait pages)
- `design_basis.md`

All scripts are kept in `/filesystem/work`.

**Key results**
- **Wind inputs:** V = 115 mph, Kd = 0.85, Kzt = 1.19 (topographic study TS-2026-02), Ke = 0.867 from survey benchmark BM-2 at 3,941.02 ft. Velocity pressure at roof height q_h = 28.74 psf. Pressure coefficients come from the wind tunnel data file.
- **Analysis:** the finite-element method the criteria requires. Before using it I checked it against the criteria's published verification example and matched it exactly (240/273 elements/nodes, 185.2 plf, 2.57 k, 0.1669 in).
- **Mesh convergence:** the reaction of wall line W in scenario W01 is 46.49 / 46.60 / 46.67 kips at the three mesh levels, a 0.16 % change.
- **Acceptance limits:**
  - Maximum roof deflection 0.5325 in.
  - Highest deck utilisation 0.904 of zone capacity.
  - Highest base connection utilisation 0.937 (panel E201).
  - All chord, collector and connection checks pass.
- **Installed cost: $217,903.22**

| Item | Cost |
|---|---|
| Deck | $144,088.00 |
| Chords and collectors | $20,035.22 |
| 198 deck-to-panel embeds | $36,630 |
| 7 tie-downs | $17,150 |

**What I changed in response to the findings**
1. **Report-station tie-break:** at the reporting mesh, every one of the 216 report stations sits exactly midway between two elements. I report the first element in mesh order. In 13 cases the other element would give a value differing by more than max(25 plf, 7.5 %). All 13 are now listed with both values in the design basis and the calculations. Every one of those values is below 0.30 of its zone's deck capacity.
2. **Leg rule:** I state that every opening splits its panel into full-height legs, including the windows with raised sills (E06, N107, N108, N109).
3. **Three conflicts added:**
   - The joist schedule says joists are at 5 ft but gives the deck span as 6 ft; I used the catalogue stiffness for a 6 ft span.
   - The wind study text says to interpolate parapet coefficients on the cosine of the angle, but its data file does otherwise; I used the data file, as the criteria direct.
   - The framing plan's note 8 omits that the mechanical well also reduces zones Z22, Z23, Z32 and Z33; I used the net areas.
4. **Open obligations and notices:**
   - The AHJ letter (NDDC-AHJ-014 §3) requires the analysis model to be submitted to the Lewis and Clark County Building Division for review. This is **not yet met**, and the design is not released until the model is accepted.
   - RFI-02 asks the precast supplier and the Engineer of Record to reissue the panel schedule and elevations (PC-S01/PC-S02). They don't show the field-cut opening S14-O1 or the 36 ft screen wall over N108–N111.
5. **Station direction:** stations run west to east on lines S, N1 and N2 and south to north on E, W and E2, matching the federated model. This is flagged in RFI-01 along with the tie-break.
6. **Interpretations listed:** I removed the "no value was assumed" sentence and replaced it with a list of the interpretations I made. These are the tie-break, the leg rule, station direction, the BM-2 benchmark, roof stiffness in zone Z22, the torsion sign and the embed and tie-down rules. For the Z22 stiffness I ran a check: using the standard joist stiffness everywhere would shift results by at most 0.9 plf, 0.12 kips and 0.001 in.
7. **Erection note:** OSHA 29 CFR 1926.704(a) requires the panels to stay braced until the deck embeds, base connections and tie-downs are complete. This is now in the calculations and the design basis.
8. **Documents:** several documents I used are not listed on transmittal T-204, and I've asked the Engineer of Record to confirm their issue status; this doesn't block the wind package. Two referenced documents are missing from the folder:
   - The deck manual's section 7 (construction-stage capacity). That capacity can't be evaluated from the files and must come from the deck manufacturer.
   - The seismic criteria (EOR-NDDC-A2-S02). Wind governs this building, so this package doesn't need it.

**Five RFIs are open with the Engineer of Record** (RFI-02 also goes to the precast supplier):
- RFI-01: station tie-break and direction
- RFI-02: reissue of the panel schedule and elevations
- RFI-03: joist spacing versus deck span
- RFI-04: framing plan note 8
- RFI-05: the leg rule

**Documents not used:** the superseded criteria Rev 0, the 2024 elevations and the Hall B study of a different building were not used anywhere in the design or the register.