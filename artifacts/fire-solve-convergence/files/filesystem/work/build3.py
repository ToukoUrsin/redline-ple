# ---------------- 8 cost ------------------------------------------------------------
H("8. Solver wall clock — firm projection basis")
P("Method (projection basis, M. Falk e-mail 10/09/2025, points 1–5): solver wall clock taken as linear in simulated physical time for a fixed mesh, solver stack and core count; rate = simulated seconds reached ÷ wall clock consumed on a run of record on the production grid; per case first, then × the number of cases the SOW procures; solver wall clock only (no queue, staging, meshing, decomposition, post-processing or cloud-burst provisioning).")
P("Assumption (stated per point 5): solver wall clock is assumed linear in simulated time. The figures below are a projection under that assumption, not a measurement.", bold=True)
P("Only transient fireFoam timing on file: study fine grid (three_grid_study_outputs.txt), 5 h 45 min wall clock to t = 40.00 s, 'borrego + cloud burst', core count not stated.")
TBL([["Step", "Value"],
 ["Rate (intermediate)", f"5 h 45 min ÷ 40.00 s = 345 min ÷ 40.00 s = {rate:.3f} min of wall clock per simulated s"],
 ["Physical duration per case", f"{et:.2f} s (endTime, §5)"],
 ["Solver wall clock, one case", f"{et:.2f} s × {rate:.3f} min/s = {hm(case_min)}"],
 ["Cases procured (SOW §3.1)", "6 (240° and 270° × 5, 8, 12 m/s); no restart discount (point 3)"],
 ["Solver wall clock, full matrix", f"6 × {hm(case_min)} (unrounded per-case value carried) = {hm(mat_min)}"]], widths=[5.0, 12.0], fs=8.5)
P("Can the basis be met for the authorized run? No. It fails conditions 1 and 2 outright, and condition 4 cannot be confirmed from the files:", bold=True)
TBL([["Condition (projection basis)", "Met?", "Finding"],
 ["1. Fixed mesh, solver stack, core count", "No", "Fine study run core count not recorded ('borrego + cloud burst'); medium used 192 cores, coarse 96, attempt 3 used 64; no production core count is set. Solver stack differs: the study grid was fluid-only and the authorized run adds the conjugate solid regions and CHT coupling (NC-8)."],
 ["2. Rate from the grid the production case runs on", "No", "Rate is from the 11,196,000-cell fluid-only study grid, not the conjugate production mesh — which itself is to be re-issued with finer tie-interface cells under NC-8, so no rate of record on the production grid exists yet. Falk point 2: a rate from another grid 'is a correct answer to a different question'."],
 ["3. Per case × cases procured", "Yes", "6 cases per SOW §3.1; same mesh and duration per case."],
 ["4. Solver wall clock only", "Not confirmed", "R. Ellsworth reports the fine job waited 'most of a shift' for a burst allocation; whether the 5 h 45 min excludes that wait is not recorded."],
 ["5. Assumption written into the document", "Yes", "Stated above."]], widths=[4.6, 1.8, 10.6], fs=8)
P("Time step and Courant margin: the fine study run reached max Co 0.90 against the 0.9 limit — zero margin — with mean Co 0.47 and mean step 2.2e-3 s, about one-quarter of maxDeltaT 0.01 s. "
  "The step was therefore Courant-limited throughout and the 0.01 s ceiling never bound. A Courant-limited step scales with the smallest fluid cell at a given velocity: the study fluid cells went down to ≈ 0.125 m, while the production mesh resolves fluid cells of 0.0625 m in the cavity and 0.03125 m at the tie–cavity interface. "
  "The production step will be smaller (of order 2× to 4× on cell size alone, depending on local cavity velocities) and the step count over 31.10 s correspondingly larger, with the solid-region and CHT coupling cost added on top. "
  "The solid regions do not carry a Courant limit themselves, so the factor cannot be fixed from the files.")
P(f"What the figure is worth: {hm(case_min)} per case and {hm(mat_min)} for the matrix are not a projection on the firm basis. They are an unconfirmed lower bound on solver wall clock, given here only so the comparison in §9 can be made. "
  "They are not to be given to the client, used to price a change order, or used as a schedule. A firm projection needs (a) a rate of record from the authorized run on the production mesh at a fixed, recorded core count (the first ≥ 5 puffing periods after start-up are enough to set the rate), and (b) confirmation from R. Ellsworth of the core count and queue exclusion for the fine study run if that run is to be cited at all. "
  "Renata Ellsworth to produce the rate of record; Marguerite Falk to accept it.", bold=True)

# ---------------- 9 attempt 3 consumption -----------------------------------------------
H("9. What attempt 3 consumed")
TBL([["Item", "Value (SLURM job 41304 exit summary, attempt-3 log)"],
 ["Solver wall clock", "6 h 41 min (SLURM exit summary; 800 outer iterations)"],
 ["Cores / nodes", "64 cores on 4 nodes (mulshi-node-14 to -17, borrego)"],
 ["User CPU", "424.3 CPU-h"],
 ["Node-hours (accounting formula wall_clock_h × cores/16)", f"{a3_min/60*64/16:.1f} node-h"],
 ["Peak memory", "3.14 GiB per rank"],
 ["Against one authorized case", f"6 h 41 min vs {hm(case_min)} = {ratio:.2f}× ({ratio*100:.1f} %), i.e. {hm(a3_min - case_min)} more than one case at the lower-bound figure"]], widths=[6.0, 11.0], fs=8.5)
P("Independent check: the HPC accounting export on file (cluster_job_accounting_2025Q3.csv) ends 09/30/2025 and does not contain jobs 41287 or 41304; the consumption cannot be cross-checked against scheduler accounting from the files. "
  "Budget context (budget tracker, 10/09/2025): Mulshi contract hours 40 h of 140 h used ($2,480 of $8,680); HPC/cloud burst $2,100 of $6,200. The Mulshi hours spent on attempts 1–3 are a non-conforming deliverable under Modeling Std §1 (deviations to be corrected before verification); whether they are payable is a commercial question for Gordon Selby against the Mulshi work order, not settled in the files.")
P("Usable downstream: no results, no fields, no initial condition. The steady k-epsilon field shall not be used as an initial condition, a restart, an averaged field, or in any report. "
  "Usable only as diagnostics: (1) independent confirmation that the case carries the ≈ 1.15 s puffing mode at f ≈ 0.87 Hz, and (2) confirmation that the 11,214,862-cell production mesh decomposes (scotch, 64 subdomains, 3.2 % imbalance) and runs single-region steady RANS (k-epsilon) with EDC and fvDOM at 3.14 GiB per rank on 64 ranks. It does not show that the conjugate multi-region LES stack runs on this mesh: no solid region was solved, no chtMultiRegion coupling was exercised and no LES closure was used; and the mesh is to be re-issued under NC-8. "
  "Neither is verification evidence.", bold=True)

# ---------------- 10 related findings --------------------------------------------------
H("10. Related findings on the record")
B("Geometry revD (T. Buckhalter, 10/09/2025 16:12): adds a 610 mm hollow parapet (total height 3355 mm), 50 mm coping, 25 mm drip, received after the revC mesh was completed (10:26:53). SOW §8 requires an executed change order before any work on a superseding geometry; none is logged (change order log: CO-001, CO-002 only). "
  "The authorized run is on revC, the geometry of record. revD is not to be meshed or run until a change order is signed by both parties. Gordon Selby to reply in writing to T. Buckhalter and B. Rennert. Peer-review checklist item 7 stays open.")
B("Second wind direction (T. Buckhalter, 10/09/2025 09:47): 270° at 5, 8 and 12 m/s is already procured (SOW §3.1 cases 3.1-D to 3.1-F); no change order applies. No reply is on file — Gordon Selby to answer in writing. CO-002 ($6,750, mesh refinement at 240°/8 m/s and 270°/8 m/s) is logged against SOW §3.1 scope and is flagged for review as possible in-scope work billed as a change order.")
B("Not addressed by this note and not to be inferred from it: validation (certified D = 118 min single-point, Red Butte RBFMT-25-0918 / Ironwood IWFPE-CERT-25-0374; the client-revised 129 min is not admissible under Validation Procedure rev 2 §6), and the structural wind-load case (SOW §3.2, separate load case per Units SOP §5; its interim 12.4 'Pa' values are flagged under checklist item 9).")

# ---------------- 11 NC register -----------------------------------------------------
H("11. Non-conformance register and corrective actions")
TBL([["NC", "Non-conformance", "Corrective action", "Owner"],
 ["NC-1", "Steady SIMPLE solve with RAS k-epsilon (Modeling Std §3.6, §4, §5)", "Transient fireFoam LES, WALE or Dynamic Smagorinsky, no steady pre-solve", "Mulshi (S. Bhatia); verify R. Ellsworth"],
 ["NC-2", "Time control (Std §4)", "§5 block of this note, verbatim", "Mulshi"],
 ["NC-3", "Unapproved residual-tolerance overrides", "Withdraw residualControlOverride.dict; declare in transmittal", "Mulshi"],
 ["NC-4", "Dry Wash case reused without physics rebuild; archive, controlDict and log disagree; false 'validated' claim (Std §7)", "Rebuild physics from firm reference library; written statement of which dictionaries ran attempt 3; strike 'validated'", "Mulshi (A. Deshmukh)"],
 ["NC-5", "fvDOM 32 rays, no banding vs Appendix A", "4 directions (S4-equivalent), 2 bands split at 2.5 µm", "Mulshi"],
 ["NC-6", "Inlet direction in radians; RANS k/epsilon companions; z0 source undocumented", "Compass 240°/270° direction vectors; k companion for LES; documented z0", "Mulshi; z0 source R. Ellsworth"],
 ["NC-7", "No subcontract transmittal of deviations (Std §1)", "Written transmittal before any case re-enters verification", "Mulshi"],
 ["NC-8", "No multi-region CHT set-up: single-region solve, adiabatic walls (T zeroGradient) carried over from Dry Wash, no solid regions, no chtMultiRegion coupling; mesh tie–concrete refinement only 2.00× (≥ 4× required) and all ties in one zone (Std §6)", "chtMultiRegion set-up with outerLeaf, cavity, innerLeaf and each tie as its own region; chtMultiRegion* coupling at every interface; cavity emissivities 0.90 concrete / 0.25 galvanized steel (Appendix A); temperature-dependent solid tables (§3.5); mesh re-issued with tie–concrete interface cells ≤ 0.015625 m (≥ 4× finer than 0.0625 m) and one cellZone per tie", "Mulshi (case set-up); R. Ellsworth (mesh); M. Falk (solid tables)"]], widths=[1.2, 5.6, 6.6, 3.6], fs=8)
P("Hold points before the authorized run is launched: NC-1 to NC-8 corrected, including the re-issued mesh with its checkMesh; regime and SGS choice recorded (checklist items 2, 3); temperature-dependent solid tables issued (M. Falk); inlet patch and mesh north orientation confirmed (R. Ellsworth). "
  "Nothing is released from attempt 3; the release list is empty. Notices owed: this note to Mulshi (S. Bhatia, A. Deshmukh) and R. Ellsworth; written replies to T. Buckhalter / B. Rennert on revD and on 270°. None of these notices is on file as sent as of 10/10/2025.")

# ---------------- 12 reviewer & stamp --------------------------------------------------
H("12. Reviewer and stamp block")
TBL([["Prepared and authorized by", "Reviewed by"],
 ["Gordon Selby, PE\nOwner & Principal Engineer, The CFD ME\nArizona PE #48213\n\nSignature: ______________________________\nDate: ______________ (note date 10/10/2025)",
  "Marguerite Falk, PE\nTechnical Director & Reviewing Engineer, The CFD ME\nArizona PE #42798\n\nSignature: ______________________________\nDate: ______________ (review open)"]], widths=[8.5, 8.5], fs=9)
P("DRAFT – FOR SIGNATURE. This note is not issued and the seal is not applied until both engineers above sign. A conformed or typed signature shall not be applied by the drafter.", bold=True, size=9)
P("[ SEAL — Gordon Selby, PE — AZ #48213 — not applied ]", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
P("CFD thermal analysis only. Fire-resistance rating certified separately by others.", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
P("Stamp boundary: fire-resistance rating certification of the Ocotillo wall assembly is outside the scope of this note and outside the stamp boundary of The CFD ME; the certified rating is issued separately by others (Ironwood Fire Protection Engineering, IWFPE-CERT-25-0374). The stamp applies only to the disposition, authorization and projection-basis findings in Sections 1 to 11, once signed and sealed.", bold=False, size=9)
P("This disposition concerns CFD case set-up and solver control only. It makes no validation statement, no fire-resistance rating statement and no wildfire-performance claim. "
  "The Cetegen–Ahmed frequency, Froude numbers and wall-clock arithmetic are computed with the script retained in the project work folder; every value is in SI as required by Units SOP rev 2.", italic=True, size=8)

doc.save("/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx")
print("saved", wi, et, case_min, mat_min, ratio, Dstar)
