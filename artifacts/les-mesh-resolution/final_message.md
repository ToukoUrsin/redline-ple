I checked all four defects against the files. All four were real, and I fixed each one in the note and re-rendered it to confirm. The conclusion hasn't changed: Phase 1 rev B's resolution basis does not hold up, and checklist item 4 can't close yet.

**The four fixes:**
1. **Wrong attribution:** I searched the rev B report and it never says 7.5 is "within band". That wording, and "PASS on both criteria", come from the three-grid study output and the mesh log. "Adequately resolved" comes from the scoping memo. The note now credits each claim to its source. It says only that rev B's Appendix C gives 7.5 as the resolution figure on the wrong cell size.
2. **One ruling or two:** the bottom line said one, but the body listed two. It now says Marguerite has two rulings to make.
3. **Averaging window:** "20+ puffing cycles" is recorded for the coarse grid only. The fine grid, which carries the 84 %, records only "t = 40.00 s", with no start, end or cycle count. The note now says this precisely.
4. **Length:** I cut the note from 4 pages (about 2,020 words) to 2 pages (about 1,380 words). The Dry Wash setup and controlDict details are now a one-line pointer to checklist items 2, 3 and 5.

**What the note says**

- **Where the index lands:** The report rests on the fine grid of the fluid-only three-grid study. No production LES exists yet; the only production run is a steady RANS start-up run.
  - **Plume length scale (D*):** 3.74 m when recalculated from the recorded inputs. The 3.76 m on file is a small arithmetic slip.
  - **Cell size:** the 7.5 figure uses the 0.5 m background cell. The verification standard (QA-VS §5.1) asks for the cell size in the plume region, which is 0.125 m on the fine grid.
  - **Index:** about 30 on the fine grid, about 21.4 on the medium and about 15 on the coarse. All are above the 5–10 band, so **the band is not met**.
- **What acceptance rests on:** only the Pope resolved-energy fraction, 84 % against ≥ 80 %, a 4-point margin. It is one probe in the fluid-only study, with no recorded turbulence model and no fine-grid averaging window. Marguerite needs to rule on two points:
  1. Whether Pope alone is acceptable for a report backing the client's public "more fire-resistant than wood-frame" claim. The standard makes meeting both criteria the default for life-safety use. This point also covers whether a fluid-only value can stand for the production mesh.
  2. Whether to withdraw her 10/08/2025 sign-off on the 7.5 basis.
- **Resolved-energy figure:** it was not taken in the region the 7.5 index describes. The probe is about 2.8 m up the plume axis, inside the 0.125 m zone rather than the 0.5 m background. The zone's size isn't recorded, so this is inferred.
- **Ambient values:** they don't represent the site. D* used sea-level air at 20 °C; the site is 35–42 °C at about 750 m. Site air raises D* about 3.6 % to roughly 3.88 m. The index becomes about 7.76 on the 0.5 m cells and about 31 on the 0.125 m cells, so the band outcome doesn't change. No site barometric pressure is on file, so the 750 m figure is approximate.
- **Can it close:** no. Item 4 stays open and sign-off (item 10) stays held. What would settle it, with no new runs:
  1. Marguerite's written rulings on the two points above.
  2. The missing records from the existing study output: Pope probe position, fine-grid averaging window, turbulence model, and refinement-zone size. These would come from Renata Ellsworth and Gordon. If they can't be found, the 84 % can't be shown to meet the standard.
  3. Gordon rewrites the report's Verification section with the corrected values in the body. The three-grid table moves to an appendix as a sensitivity study, and the wrong claims listed above are corrected.

  This basis covers only the rev B study result on the current geometry. Each production run, and any remesh for the client's newer geometry, will need its own index and Pope statement.

Files are in /filesystem:
- CFDME-2025-041_resolution_note_revA.docx
- work/resolution_calc.py
- work/make_note.py