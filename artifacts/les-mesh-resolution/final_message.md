All three of the checking engineer's findings were real, and I've fixed them in the note. The conclusion hasn't changed: **Item 4 (the resolution basis) cannot close, so Phase 1 rev B cannot be signed on it.** I reopened the file to confirm the changes and checked the figures against the calculation script. Nothing new was run.

**Fixes made**
1. **Site basis for the plume length scale (D*).** Section 6 step 3 now says the Verification section should state D* ≈ 3.88 m on site conditions (about 92.6 kPa, 308–315 K), giving an index of about 31 at the fire-zone cell size. The sea-level 3.74 m appears only as the report's figure for comparison. Closing the item now also requires the site elevation or pressure to be confirmed from a project record.
2. **Releasing anyway.** The note now says that releasing rev B with Item 4 unresolved needs escalation to Marguerite under §5 of our verification standard and action by Gordon as Owner under §7. It also flags a checklist mismatch: Item 10 is listed as open in the legend but is missing from the sign-off list.
3. **Length.** I cut sections 4 and 5 and the averaging-window bullet, and tightened the layout. It went from three full pages and about 2,000 words to roughly 2½ pages and about 1,870 words. It is still longer than the two pages the checker suggested.

**What the note says**
- **Where the index lands.** The report gives a plume length scale of 3.76 m and a cell size of 0.5 m, so 7.52 ("7.5"). Recomputing the memo's own working gives 3.74 m. But 0.5 m is the background cell size outside the plume. Under §2 and §5.1 of the standard, the index must use the cell size in the buoyancy-dominated region, which on the fine grid is 0.125 m. That gives 29.9 on the fine grid, 15.0 on the coarse and 21.4 on the medium. On site conditions it is 31.0 at 0.125 m, 15.5 at 0.25 m and 7.76 at 0.5 m. **Our 5–10 band is not met; the index is above it.** The standard settles which cell size counts, so that needs no ruling.
- **What acceptance rests on.** Only the resolved-energy (Pope) criterion: 84 % against an 80 % minimum, a 4-point margin. It comes from the separate fluid-only study grid. Three things are missing:
  - the averaging window;
  - the name of the sub-grid turbulence model;
  - any result from the production mesh, whose only solve is a steady RANS run that cannot produce this figure.
- **Decision for Marguerite.** One question: does the standard's default that both criteria are met for life-safety work apply to this deliverable? If it does, the item stays open until new meshing and runs are done.
- **Resolved-energy figure.** It was not taken in the region the 7.5 index describes. Its probe sits in 0.125 m cells in the plume; the 7.5 describes 0.5 m cells outside it. It also comes from the study grid, not the production mesh.
- **Ambient values.** They do not represent the site. The report uses sea-level air at 20 °C; the site is 35–42 °C at about 750 m. That raises D* by about 3.6 %, to 3.88 m, which moves the index further above the band. The 750 m comes only from the windload memo; no project data file records the site elevation.
- **What would settle it:**
  1. Marguerite rules on whether the Pope criterion alone is enough.
  2. Renata Ellsworth records the averaging window, probe location and sub-grid model, and confirms that 30.1 MW was applied.
  3. Gordon Selby rewrites the Verification section on site values and moves the three-grid table to a labelled sensitivity appendix. He removes the "7.5 within band" and "pass on both criteria" claims.
  4. The site elevation or pressure is confirmed from a project record.

The note also flags these related problems:
- The production mesh log quotes the fine study grid, but that grid was meshed 20 minutes after the log closed.
- All the evidence is on the rev C geometry, and rev D has since arrived.
- One case-setup file has no combustion and uses an air density of 0.4 kg/m³.
- The LES setup memo is not on file.

Files are in /filesystem:
- CFDME-2025-041_resolution_note_revA.docx
- work/resolution_calc.py
- work/make_note.py