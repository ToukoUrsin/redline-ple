I checked all five defects against the source files and all five were real. I've fixed them and rebuilt the note at `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx` (now 10 pages). I re-opened the rebuilt file and confirmed each fix is in it. It is now marked **DRAFT – FOR SIGNATURE** because neither engineer has signed it.

**What I fixed:**
1. **Missing non-conformance on the wall model (now NC-8).** Attempt 3 ran as a single region with no solid regions and no coupling between regions. The archive shows insulated walls carried over from the high-altitude aerodynamics case (CFDME-2024-018) and states that no cavity, tie or multi-region entries exist. The mesh log also showed something the reviewer didn't raise: cells at the tie–concrete interface are only 2.00 times finer than the wall (0.0625 m to 0.03125 m), against at least 4 times required, and all ties sit in one zone. The fix:
   - set up a coupled multi-region model with each tie as its own region;
   - use cavity emissivities of 0.90 for concrete and 0.25 for galvanized steel (Appendix A);
   - use temperature-dependent solid properties;
   - re-issue the mesh with interface cells of 0.015625 m or smaller and one zone per tie.

   The authorized run now waits on NC-1 to NC-8.
2. **Diagnostic value of attempt 3.** It now says only that the mesh splits across 64 processors (3.2 % imbalance) and runs a single-region steady k-epsilon model at 3.14 GiB per processor. It states plainly that this says nothing about the coupled large-eddy simulation the authorized run needs.
3. **Signatures.** I removed the typed "/s/" signatures and put in blank signature and date lines. Falk's line shows her review as open, the seal is marked "not applied", and the page footers carry the DRAFT label.
4. **Reference height.** The authorized wind reference height is 6.096 m (20 ft) everywhere.
5. **Precision.** Frequencies and periods are now at two decimals, simulated times at two decimals, and every wall-clock figure in hours and minutes. The few extra digits that remain are labelled as intermediate values.

**Key results (unchanged):**
- **Residual plateau:** it is the plume's natural puffing. The run showed about 1.15 s, or about 0.87 Hz, against an expected 0.87 Hz and 1.15 s for a 3.00 m fire. That is 0.41 % apart, or 0.00 % at two decimals.
- **Steady solution:** none exists. Attempt 3 is rejected and a fourth steady attempt is not authorized.
- **Authorized time settings:**
  - Write interval 0.0461 s (25.05 samples per period); 0.0462 s would give only 24.99.
  - End time 31.10 s (20.005 periods after the 8.00 s start-up); 31.09 s would fall just short.
  - All other entries come from our reference file, including the 0.01 s time-step ceiling the standard leaves case-specific.
- **Differences from Mulshi's block:**

| Entry | Mulshi | Authorized |
|---|---|---|
| `startFrom` | `startTime` | `latestTime` |
| `endTime` | 2000 | 31.10 s |
| `deltaT` | 0.01 (fixed) | 0.001 s (initial) |
| `adjustTimeStep` | no | yes |
| `writeControl` | `timeStep` | `adjustableRunTime` |
| `writeInterval` | 100 | 0.0461 s |
| `writePrecision` | 6 | 8 |
| `maxCo` | absent | 0.9 |
| `maxDeltaT` | absent | 0.01 s |

- **Mesh:** attempt 3 ran on the revC production mesh (11,214,862 cells).
  - Covered: mesh quality passes our checks.
  - Covered only on a study grid with no solid regions: plume resolution and the 84 % resolved-turbulence check.
  - Not covered: the walls, cavity, ties and near-wall resolution. The tie-interface refinement now fails under NC-8.
- **What carries forward:** the revC geometry, the mesh as the starting point for the re-issue, and the probe locations. The solver and the combustion and radiation models carry forward, taken again from our library. The inlet keeps its type, with 8.0 m/s at 6.096 m, z0 0.03 m (its source isn't documented in the files), zero displacement height and the corrected direction (0.8660, 0.5000, 0).
- **Cost on the projection basis:** 4 h 28 min per case and 26 h 49 min for the 6-case matrix.
  - The basis is not met. The rate comes from the study grid, and there is no rate measured on the production mesh yet. The core count was not fixed, and it isn't recorded whether queue time was excluded.
  - Every study step was held at the 0.9 Courant limit, and the production mesh has smaller cells, so the real run will take longer.
  - So the figure is only an unconfirmed lower bound and should not be quoted, priced or scheduled against.
- **Attempt 3:** 6 h 41 min on 64 cores, which is 1.49 times one authorized case (2 h 13 min more). No result from it is usable downstream; it only gives the two diagnostics above.

The note still flags three items from our own records:
- **Plume diameter:** I get 3.74 m from the scoping memo's own inputs; the memo states 3.76 m.
- **Solid properties:** our standard's §3.5 conflicts with Appendix A. The temperature-dependent concrete and steel tables aren't in the files and need to come from Marguerite Falk.
- **Geometry revD:** it has no signed change order, so the run stays on revC.

None of the notices the note calls for has been sent: the note to Mulshi and Renata Ellsworth, and replies to Trevor Buckhalter on revD and the 270° wind direction.

Files are in `/filesystem`:
- CFDME-2025-041_transient_solve_disposition_revA.docx
- work/build.py
- work/build2.py
- work/build3.py
- work/calc.py