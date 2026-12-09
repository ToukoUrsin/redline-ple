I re-opened the saved document and checked it against the checklist. All of the items are in it, the numbers match the calculation script, and the file opens and reads cleanly (8 pages, dated 10/10/2025). The NC-10 and NC-11 table rows now display properly after a column-width fix. The task didn't ask for anything to be done in the other systems, so I took no actions there.

**Saved file:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`. It's a Word technical note on our letterhead, ending with the reviewer and stamp block and our stamp boundary wording: "CFD thermal analysis only. Fire-resistance rating certified separately by others." Gordon Selby is the issuer (AZ PE #48213) and Marguerite Falk the reviewer (AZ PE #42798). The signature lines are blank for wet signing.

**Disposition:** attempt 3 is rejected and no fourth steady attempt is authorized. A written stop notice to Mulshi still has to be sent; none is on record.

**The plateau**
- **What the plume should show:** 0.87 Hz and a period of 1.15 s (0.8660 Hz and 1.1547 s from f = 1.5·D^(−1/2) with D = 3.00 m).
- **What the run showed:** a period of about 1.15 s, which is 0.87 Hz (0.8696 Hz).
- **How close:** they differ by 0.41 % in both period and frequency, so the plateau is the plume puffing.
- **Caveat:** the run's 1.15 s is the operator's pseudo-time estimate, not a period measured in physical time. It is a strong indication, not evidence of record.

**Steady solution:** none exists (Standard rev 4 §4). That settles it; no further ruling is needed.

**Rest of the delivered setup:** there are 11 non-conforming items, each with what it should be:
- the solver was forced into a steady loop;
- it used k-ε RANS instead of LES;
- the time-control block is wrong;
- the physics were reused from the Dry Wash Aerospace case without a rebuild;
- radiation is unbanded with 32 rays;
- the inlet turbulence fields, inlet direction and conjugate heat-transfer regions are wrong or missing;
- tolerances were loosened partway through the run;
- the control file on record doesn't match what was run;
- there is no transmittal or work order.

Our standard contradicts itself on solid material properties: one clause requires temperature-dependent values, but its appendix lists only constants. I've referred that to M. Falk.

**Run authorized (transient)**
- **Values:** adjustTimeStep yes, maxCo 0.9, maxDeltaT 0.01 s (the ceiling from our reference dictionary), initial deltaT 0.001 s, writeControl adjustableRunTime, startFrom latestTime, writePrecision 8.
- **Write interval:** 0.0461 s, which gives 25.05 samples per period. 0.0462 s would give only 24.99, below the required 25.
- **End time:** 31.10 s, which is 8.00 s of startup plus 23.10 s for 20 puffing periods.
- **Against Mulshi's block:** the note's table lists every entry that differs, with both values (for example end time 2000 against 31.10 s).

**Mesh:** the attempt ran on the revC production mesh of 11,214,862 cells.
- **Covered:** the fire-size-to-cell-size ratio, 7.52.
- **Not covered:**
  - the resolved-turbulence check on this mesh (the 0.84 is from the study grid only);
  - the solid, cavity and tie regions;
  - wall resolution (y+);
  - the 40 m domain top;
  - geometry revD, which is not adopted because there is no change order.

**What carries forward:** the revC mesh and the atmBoundaryLayerInletVelocity inlet with Uref 8.0 m/s, Zref 6.1 m, z0 0.03 m and d 0.0 m. No file records where z0 came from, so Mulshi needs to cite it. The flow direction and the k-ε inlet fields are rebuilt.

**Cost**
- **Wall clock:** 4 h 28 min per case and 26 h 49 min for the six-case matrix, using the study grid's rate (40.00 s simulated in 345 min).
- **Basis not met:** this fails four of the firm's projection conditions: there is no run of record, and the grid, solver setup and core count all differ.
- **Time step:** the study ran at a 2.2e-03 s step with no Courant margin (peak 0.90 against the 0.9 limit), so production will be slower.
- **What the figure is worth:** it is a lower bound only and shouldn't be used for scheduling, pricing or the client.

**Attempt 3 consumed** 6 h 41 min on 64 cores (424.3 CPU-hours) and reached 0.00 s of physical time. That is 1.49 times one authorized case, or 2 h 13 min more. Nothing from it is usable downstream.