All three defects the checking engineer reported were real, and I have fixed them in the package. One figure in the first fix was slightly off: the corrected building total is 10,002 W (0.2605 W/sf), not 10,023 W, because the model has seven private offices, not eight. After the rebuild, every interior space meets its light-level and uniformity limits and the whole building stays under the 0.285 W/sf limit. These are checks I built myself; no verifier was available.

**Deliverable:** `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`, containing:
- `specs/26 05 73.docx` POWER SYSTEM STUDIES
- `specs/26 20 00.docx` INTERIOR DISTRIBUTION SYSTEM
- `specs/26 24 13.docx` SWITCHBOARDS
- `specs/26 32 15.docx` ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES
- `specs/26 36 23.docx` AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH
- `specs/26 51 00.docx` INTERIOR LIGHTING
- `design_basis.xlsx` with sheets Sections (6 rows), Feeders (17), ShortCircuit (11), Photometric (36), StepLoad (3), Register (73) and Findings (23)

I reopened everything after the rebuild:
- **Sections:** each `.docx` is a valid package, starts with the section number, title and date line, and has all three parts. Each ends with `-- End of Section --` and has no brackets or blanks left.
- **Workbook:** every sheet has the required headers in row 1 and one record per row.

**What I changed for the review:**
1. **Photometric grid (high severity).** Converting model extents from millimetres gave 13.999999 ft, so the grid lost one row or column of points in every space. I now round the extents before counting points and recomputed all 36 spaces.
   - With the old cut to 9 L2, the private offices give 26.38 fc and uniformity 3.40, which fails. They go back to the model's 10 L2: 29.03 fc, uniformity 1.83.
   - Communications Room 116 goes to 6 L5 (30.41 fc, uniformity 1.90); the old 5 L5 gives 26.77 fc and fails.
   - The building is 380 luminaires and 10,002 W over 38,400 sf, which is 0.2605 W/sf against the 0.285 limit.
   - Updated: the Photometric sheet, Register rows R-058 and R-071, Findings F-08 and F-09, and the quantity and load paragraph in 26 51 00. I added finding F-22 to record the error.
2. **HM1 motor contribution (low severity).** The mechanical equipment schedule M-601 gives no motor currents for the HM1 motors, so this contribution can't be calculated from the files.
   - I kept the one-line diagram's 182 A (0.73 kA) as a conservative upper bound and say so on the ShortCircuit sheet; new finding F-23 asks the mechanical designer to issue the M-601 values.
   - The specified ratings don't depend on it: MSB stays at 18 kA for any HM1 motor current from 0 to 640 A (15.41 to 17.97 kA), and HM1 stays at 14 kA.
3. **Aluminum and IMC text in 26 20 00 (low severity).** I removed the paragraphs on aluminum conduit and aluminum conductor splices, which were left over from the guide specification.
   - Also removed: the guide's text on IMC, nonmetallic liquid-tight conduit, surface nonmetallic raceway and conduit above 600 V, since none of these is permitted.
   - I deleted the references that are no longer cited (ANSI C80.5, UL 6A, UL 1242, UL 1660, UL 5A), cited UL 360 for the permitted flexible metal conduit, and renumbered the paragraphs.

**Key results:**
- **Short circuit:** these use the current utility data (Rev 2, 1000 kVA transformer, 5.75 % impedance).
  - MSB has 16.14 kA available, so it is specified at 18 kA.
  - H1A and ATS-E are 18 kA; HM1, H2A, HE1 and ATS-L are 14 kA; the 208 V panels are 10 kA.
  - Series ratings are not allowed.
- **Feeders:** all 17 are copper and within limits: voltage drop under 3 %, or under 2 % on emergency feeders, and conduit fill at most 40 %.
  - The service is 3 sets of 600 kcmil in 4 in PVC: 1.57 % drop, 33.3 % fill.
  - LE1 needs 1½ in conduit instead of the model's 1¼ in (finding F-04).
- **Generator step loading:** every step is within the 15 % dip and 3 s recovery limits, and the running load is 115.2 kW against the 150 kW rating.

| Step | Loads | Starting load | Voltage dip | Recovery |
|---|---|---|---|---|
| 1 | Life-safety loads through ATS-L | 40 kVA | 2.50 % | 0.8 s |
| 2 | First group through ATS-E | 159.8 kVA | 9.07 % | 1.33 s |
| 3 | Second group through ATS-E | 167 kVA | 9.14 % | 1.33 s |

**Main decisions in the sections:**
- **26 32 15 (generator):** 96 h of fuel in a sub-base tank, because the Owner's Project Requirements govern over the installation standard's 72 h. NFPA 110 Type 10, Class 96, Level 1; 72 dBA at 23 ft; aluminum outdoor enclosure; 4 h load-bank test at 150 kW; 5-year warranty.
- **26 36 23 (transfer switches):** ATS-E is 260 A and ATS-L is 100 A, both 4-pole and open transition. ATS-L has a bypass-isolation switch, and ATS-E transfers 30 s after ATS-L.
- **26 51 00 (interior lighting):**
  - Light and drivers: 3500 K, CRI 80, 277 V, 0-10 V dimming down to 10 %.
  - Minimum efficacy: 120 lm/W for troffers and linear fixtures, 90 lm/W for downlights.
  - Controls: stand-alone room controls with no network.
  - Emergency lighting: from panel LE1 through ATS-L, with 90-minute battery units only in Room 118 and at the generator.
  - 10-year LED warranty, no samples, 4 h of controls training.
- **All sections:** cross-references are limited to the sections the scope of work allows, with their exact titles.

**Open items:**
- The HM1 motor currents are missing from M-601, as above.
- The guide's "as indicated" wording that points to the drawings is kept in 26 20 00, 26 24 13, 26 32 15 and 26 36 23, as is normal in project specifications.