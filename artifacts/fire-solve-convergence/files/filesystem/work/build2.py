# ---------------- 4 rest of setup vs standards -------------------------------------
H("4. Delivered setup against firm standards")
P("Sources: attempt-3 solver log (what actually ran); Case/system/controlDict (author S. Bhatia, Mulshi); Case/system_archive/OAS_case_setup_from_DWA.txt (A. Deshmukh, Mulshi, 10/09/2025); Case/logs/log.snappyHexMesh_20251009.txt (R. Ellsworth, job borrego/41287). "
  "Where the archive and the log disagree, the log is taken as what ran and the disagreement is itself a finding (NC-4).")
rows = [["Item", "Delivered (source)", "Standard / requirement", "Status", "What it shall be"],
 ["Solver mode", "fireFoam forced into a SIMPLE outer loop via pimpleControl (nOuterCorrectors 1); 'Time interpreted as iteration count' (log)", "Modeling Std §3.1, §3.6, §4: transient fireFoam LES; steady configurations forbidden", "NC-1", "Transient fireFoam (PIMPLE, true physical time), no steady pre-solve or bring-up stage"],
 ["Turbulence closure", "RAS kEpsilon (Cmu 0.09, C1 1.44, C2 1.92) as 'bring-up device' (log)", "Modeling Std §5: LES with Dynamic Smagorinsky or WALE; k-epsilon variants not permitted", "NC-1", "LES, WALE (preferred: walls carry the thermal load) or Dynamic Smagorinsky; choice recorded in the case setup memo"],
 ["Time control", "endTime 2000, deltaT 0.01, adjustTimeStep no, writeControl timeStep, writeInterval 100 (controlDict)", "Modeling Std §4 mandatory entries; reference dictionary", "NC-2", "Block in §5 of this note"],
 ["Residual-control overrides", "Ux 1e-5 → 1e-4 at iteration 500; p 1e-6 → 1e-5 at iteration 700 (residualControlOverride.dict) — unapproved, undeclared", "Modeling Std §1: deviations identified in transmittal and corrected before verification queue", "NC-3", "None — residual controls do not apply to the transient run; per-step solver tolerances from the reference library"],
 ["Case provenance", "Archive built from CFDME-2024-018 Dry Wash high-altitude aero case: rhoSimpleFoam, kOmegaSST, p_inf 26,500 Pa, T_inf 223 K, rho_inf 0.4 kg/m³, M 0.25, combustion none, radiation off, adiabatic walls, ddt steadyState, first-order upwind; header 'Based on a validated setup'", "Modeling Std §7: reuse prohibited without full physics rebuild; validated status does not transfer (DWA validation memo: non-reacting, 0.4 kg/m³, Mach 0.25)", "NC-4", "Physics rebuilt from the firm reference library; no Dry Wash dictionary carried; 'validated' claim struck"],
 ["Archive vs. log consistency", "Archive: rhoSimpleFoam, kOmegaSST, no combustion/radiation, patches ground/structure/vegetation/inlet/outlet/lateral/top. Log: fireFoam, kEpsilon, EDC, fvDOM, hePsiThermo, T 308.15 K. Mesh patches: inlet_west, outlet_east, lateral_north/south, atmosphere_top + conjugate patches", "Modeling Std §1, §7", "NC-4", "Mulshi to state in writing which dictionaries ran attempt 3; the case directory is not accepted as a record until reconciled"],
 ["Combustion", "EDC (Cgamma 2.1377, Cnum 0.4083, v2005); n-heptane surrogate, 44.63 MJ/kg (log)", "Modeling Std §3.3: EDC", "Conforms (model)", "EDC retained; imposed HRR to be shown equal to 30.1 MW (scoping memo §5.1) — the HRR actually imposed is not in the log"],
 ["Radiation", "fvDOM, 32 rays (16 up / 16 down), greyMeanCombustion, no banding (log)", "Modeling Std §3.4 + Appendix A: 4 angular directions (S4-equivalent), 2 wavelength bands split at 2.5 µm", "NC-5", "fvDOM with Appendix A quadrature and banding; absorption/emission consistent with product composition"],
 ["Gas thermo", "hePsiThermo, reactingMixture, sutherland, janaf (log)", "Modeling Std §3.5: JANAF/NASA from firm library", "Conforms", "Carry forward, pulled from the firm library"],
 ["Conjugate heat transfer (multi-region)", "Single-region fireFoam: the attempt-3 log reads no solid region, no solid thermophysical properties and no chtMultiRegion coupling; archive lines 120 and 126–127: walls T zeroGradient (adiabatic), 'No conjugate heat transfer regions are defined; there are no cavity, tie, or multi-region entries in constant/' (carried over from Dry Wash). The cellZones outerLeaf, cavity, innerLeaf, ties exist in the mesh but no region solver is attached", "Modeling Std §6: multi-region CHT mandatory — outer leaf, cavity (fluid, fvDOM, emissivities from firm library), inner leaf, each tie its own solid region; chtMultiRegion* coupling at every interface; temperature-dependent solid properties (§3.5)", "NC-8", "chtMultiRegion set-up: outerLeaf, cavity, innerLeaf solid/fluid regions and each tie as its own solid region; chtMultiRegion* coupled T and heat flux at every interface; perfect thermal contact at tie embedments (no firm contact-resistance value on file); cavity emissivities 0.90 (concrete) and 0.25 (galvanized steel) per Appendix A; temperature-dependent solid tables per §3.5"],
 ["Tie–concrete interface refinement (mesh)", "snappyHexMesh log: wall assembly and cavity at L6, dx = 0.0625 m; ties and tie–concrete interface at L7, dx = 0.03125 m — a factor of 0.0625 m / 0.03125 m = 2.00; all ties in one cellZone 'ties' (87,182 cells)", "Modeling Std §6: cells at least 4× finer than the bulk leaf mesh at every tie–concrete embedment; each tie a separate region", "NC-8 (mesh)", "Re-issue the revC mesh with tie–concrete interface cells ≤ 0.0625 m / 4 = 0.015625 m (L8) and the tie cellZone split into one zone per tie; checkMesh re-run — owner R. Ellsworth"],
 ["Wind inlet", "atmBoundaryLayerInletVelocity, Uref 8.0 m/s, Zref 6.1 m, z0 0.03 m, d 0.0 m, flowDir (cos(240) sin(240) 0); atmBoundaryLayerInlet k, epsilon (log)", "Modeling Std §3.2", "NC-6 (direction, companions, z0 source)", "See §7: compass direction corrected; k companion matched to the SGS closure; z0 documented from the site pull"],
 ["Regime / SGS record", "Fr computed (0.92 / 1.48 / 2.21 at 5 / 8 / 12 m/s) in scoping memo §4; classification and SGS choice not yet in the case setup record", "Modeling Std §2, §5", "Open (checklist items 2, 3)", "Record mixed-convection regime and SGS choice before launch"],
 ["Mesh quality (production mesh)", "checkMesh 'Mesh OK': max non-orthogonality 58.34° (limit 65°), max skewness 2.14 (limit 4), max aspect ratio 8.42", "Firm mesh criteria", "Conforms (quality only)", "Re-check after the NC-8 re-issue"],
 ["Geometry", "OAS-WUI-01_revC (SOW §2 geometry of record)", "SOW §2, §8", "Conforms", "revC; revD not used (see §10)"],
 ["Subcontract transmittal", "No Mulshi transmittal declaring the steady approach, Dry Wash reuse or overrides is on file", "Modeling Std §1", "NC-7", "Written transmittal identifying every deviation, before any further case enters verification"],
]
TBL(rows, widths=[2.4, 4.6, 3.8, 1.9, 4.3], fs=7.5)
P("Conflict inside Modeling Std rev 4 (flagged for the standards custodian): §3.5 requires temperature-dependent solid k, rho and cp ('constant-property short-cuts for solid regions in fire cases are not permitted'), while Appendix A lists printed concrete (k 1.4 W/(m·K), rho 2200 kg/m³, cp 900 J/(kg·K)) and galvanized steel ties (k 45 W/(m·K), rho 7850 kg/m³, cp 490 J/(kg·K)) and states they are 'held constant over the design range absent case-specific data'. "
  "The normative 'shall' of §3.5 governs; the Appendix A constants shall not be used as the solid-region model. The temperature-dependent firm concrete and steel tables are not in the files; Marguerite Falk (standards custodian) is to issue them. The conjugate solid-region set-up (NC-8 corrective action) cannot be completed until they are issued.", italic=True)

# ---------------- 5 authorized time control ------------------------------------------------
H("5. Authorized run — time-control block")
P("Basis: every entry is taken from the firm reference dictionary (fireFoam_transient_controlDict.txt), including maxDeltaT 0.01 s, the ceiling Modeling Std §4 leaves case-specific ('typically 0.01 s'). "
  "Only writeInterval and endTime are set from the standard's minimums for this plume, at the largest write interval and shortest end time the standard allows:")
B(f"writeInterval: §4 requires ≥ 25 samples per puffing period → writeInterval ≤ T/25 = {T:.2f} s / 25 (unrounded period; intermediate value {T/25:.5f} s). At four decimals, 0.0462 s gives {T/0.0462:.2f} samples per period (fails); "
  f"{wi:.4f} s gives {T/wi:.2f} samples per period (passes). Authorized: {wi:.4f} s. "
  f"(The reference dictionary's 0.1 s gives only {T/0.1:.2f} samples per period at f = {f:.2f} Hz and does not meet §4; the standard governs.)")
B(f"endTime: §4 requires ≥ 20 puffing periods after the initial transient has cleared. Initial transient cleared by t ≈ {t_start:.2f} s (three_grid_study_outputs.txt, coarse-grid summary — study grids, not the production mesh). "
  f"Minimum = {t_start:.2f} s + 20 × {T:.2f} s = {t_start:.2f} s + {20*T:.2f} s, computed with the unrounded period; the lowest two-decimal end time that satisfies it is {et:.2f} s. Check (period counts are dimensionless intermediate values, shown to three decimals so the pass/fail is visible): 31.09 s covers {(31.09-t_start)/T:.3f} periods (fails); {et:.2f} s covers {(et-t_start)/T:.3f} periods (passes). Authorized: {et:.2f} s. "
  "If production-mesh monitors show the start-up transient clearing later than 8.00 s, the 20-period window is counted from the observed clearance and endTime is extended accordingly (runTimeModifiable true); the run is not complete until 20 full periods are on the monitors.")
TBL([["Entry", "Authorized value", "Source"],
 ["application", "fireFoam", "Reference dictionary; Std §4"],
 ["startFrom", "latestTime", "Reference dictionary"],
 ["startTime", "0 s", "Reference dictionary"],
 ["stopAt", "endTime", "Reference dictionary"],
 ["endTime", f"{et:.2f} s", "Std §4 minimum (20 periods after 8.00 s start-up)"],
 ["deltaT", "0.001 s (initial step; adapted thereafter)", "Reference dictionary"],
 ["adjustTimeStep", "yes", "Reference dictionary; Std §4"],
 ["maxCo", "0.9 (dimensionless)", "Reference dictionary; Std §4"],
 ["maxDeltaT", "0.01 s", "Reference dictionary (case-specific ceiling, Std §4)"],
 ["writeControl", "adjustableRunTime", "Reference dictionary; Std §4"],
 ["writeInterval", f"{wi:.4f} s ({T/wi:.2f} samples per period)", "Std §4 minimum 25 samples per period"],
 ["purgeWrite", "0 (keep all writes)", "Reference dictionary"],
 ["writeFormat", "ascii", "Reference dictionary"],
 ["writePrecision", "8 (significant digits)", "Reference dictionary"],
 ["writeCompression", "off", "Reference dictionary"],
 ["timeFormat", "general", "Reference dictionary"],
 ["runTimeModifiable", "true", "Reference dictionary"]], widths=[3.5, 6.5, 7.0], fs=8)
P("As it will be entered in system/controlDict:", bold=True)
cd = (f"application     fireFoam;\nstartFrom       latestTime;\nstartTime       0;\nstopAt          endTime;\nendTime         {et:.2f};\n"
      f"deltaT          0.001;\nwriteControl    adjustableRunTime;\nwriteInterval   {wi:.4f};\npurgeWrite      0;\nwriteFormat     ascii;\n"
      "writePrecision  8;\nwriteCompression off;\ntimeFormat      general;\nruntimeModifiable_PLACEHOLDER\nadjustTimeStep  yes;\nmaxCo           0.9;\nmaxDeltaT       0.01;")
cd = cd.replace("runtimeModifiable_PLACEHOLDER", "runTimeModifiable true;")
p = doc.add_paragraph(); r = p.add_run(cd); r.font.name = "Consolas"; r.font.size = Pt(8)
P("(OpenFOAM dictionary entries are in SI: times in s. Function objects (probes at the five delivered locations, plus the Pope k_res/k_sgs fields) are added from the firm reference library.)", italic=True)

H("5.1 Authorized block against the block Mulshi delivered", 2)
TBL([["Entry", "Delivered (Case/system/controlDict)", "Authorized", "Effect of the delivered value"],
 ["startFrom", "startTime", "latestTime", "Restart from last write not supported"],
 ["endTime", "2000 (iteration count; 20.00 s if read as time at deltaT 0.01 s)", f"{et:.2f} s", "Not a physical end time"],
 ["deltaT", "0.01 (fixed)", "0.001 s (initial)", "Fixed step, no Courant control"],
 ["adjustTimeStep", "no", "yes", "Violates Std §4"],
 ["writeControl", "timeStep", "adjustableRunTime", "Writes pegged to iteration count, non-uniform in time"],
 ["writeInterval", "100 (time steps; 1.0000 s at 0.01 s steps)", f"{wi:.4f} s", f"{T/1.0:.2f} samples per period vs ≥ 25 required"],
 ["writePrecision", "6", "8", "Below reference"],
 ["maxCo", "absent", "0.9", "No Courant limit"],
 ["maxDeltaT", "absent", "0.01 s", "No step ceiling"]], widths=[2.6, 5.2, 3.0, 6.2], fs=8)
P("Entries that agree: application fireFoam; startTime 0 s; stopAt endTime; purgeWrite 0; writeFormat ascii; writeCompression off; timeFormat general; runTimeModifiable true. "
  "Record conflict: the log ends 'Reached endTime = 800 (outer iterations)' while the controlDict on file reads endTime 2000, and the archive's 'inherited' block reads endTime 3000, deltaT 1, writeInterval 500, purgeWrite 3, binary. "
  "The controlDict on file is therefore not provably the one that ran attempt 3 (part of NC-4).")

# ---------------- 6 mesh ------------------------------------------------------------------
H("6. Mesh: what attempt 3 ran on, and what our verification covers")
P("Attempt 3 ran on the production conjugate mesh built by R. Ellsworth (job borrego/41287, completed 10/09/2025 10:26:53 MST) from OAS-WUI-01_revC: 11,214,862 cells, 33,782,116 faces, 12,168,244 points; max non-orthogonality 58.34°, max skewness 2.14 (dimensionless) — the log mesh statistics match the snappyHexMesh log exactly. "
  "Five cellZones: atmosphere 9,872,108; outerLeaf 582,214; cavity 212,486; innerLeaf 460,872; ties 87,182 cells. Domain (-60, -60, 0) m to (60, 60, 40) m. Refinement L0 4.0 m down to L3 0.5 m (plume core, 128,872 cells), L5 0.125 m (within 3.00 m of the plume source), L6 0.0625 m (assembly, cavity), L7 0.03125 m (ties and tie–concrete interface).")
TBL([["Verification element", "Covered?", "Evidence / gap"],
 ["Mesh quality of the production mesh", "Yes", "checkMesh 'Mesh OK' on the 11,214,862-cell mesh (snappy log)"],
 ["Plume resolution index D*/dx (QA Std §5.1)", "Partly", f"Shown on a different, fluid-only 11,196,000-cell study grid (domain top 60 m, no solid regions). Recomputed from the scoping memo inputs (Q = 30.1 MW): D* = {Dstar:.2f} m, not the 3.76 m stated in the memo (arithmetic slip; 27.09^0.4 = 3.74); D*/dx = {Dstar/0.5:.2f} at dx = 0.50 m — inside 5–10. But the study fire zone carries 2 levels above background (0.125 m) and the production mesh has 0.125 m within 3.00 m of the source: at dx = 0.125 m, D*/dx = {Dstar/0.125:.1f}, outside the band. Which dx is 'representative across the buoyancy-dominated region' is not settled in the files — R. Ellsworth to state it, M. Falk to accept it"],
 ["Pope resolved-TKE ≥ 80 % (QA Std §5.2)", "No (production)", "0.84 on the study fine grid only; the snappy log itself says 'to be confirmed post-solve on the same fine grid'. Owed from the authorized run (≥ 10 puffing cycles averaging window, probe inside the plume)"],
 ["Conjugate wall, cavity, ties; 40 m domain top", "No", "Never carried in the study; no resolution evidence for these regions"],
 ["Modeling Std §6 tie–concrete refinement (≥ 4× finer than bulk leaf) and one region per tie", "No — fails", "Recorded factor 2.00 (0.0625 m to 0.03125 m) and a single 'ties' cellZone; NC-8 (mesh) — re-issue required before the authorized run"],
 ["Wall y+ / wall-shear check (Modeling Std §5)", "No", "Not on file; owed after the initial transient of the authorized run"],
 ["Three-grid table / GCI", "Not admissible", "QA Std §4, §6: no GCI for LES; the three-grid table may appear only as an appendix sensitivity study. Phase 1 report rev B §6 presents it in the Verification body — checklist item 4 stays open"]],
 widths=[4.2, 2.2, 10.6], fs=7.5)

# ---------------- 7 carry forward ------------------------------------------------------------
H("7. What in the delivered case carries forward")
B("Carries: geometry OAS-WUI-01_revC and the production mesh as the base for the NC-8 re-issue (firm-built; Modeling Std §7 permits geometry and mesh re-use; tie-interface refinement and per-tie zones to be added); the five probe locations (1.50, 0.00, 8.00) m, (1.50, 0.00, 4.00) m, (1.50, 0.00, 12.00) m, (10.00, 0.00, 2.00) m, (10.00, 0.00, 8.00) m; the model selections fireFoam / EDC / fvDOM / JANAF, re-pulled from the firm library (not copied from the Mulshi case) with the NC-5 radiation correction; the inlet boundary-condition type.")
B("Does not carry: any field, initial condition or restart file from attempts 1–3; the k-epsilon closure; the residual controls and override dictionary; the fvSchemes, controlDict and every Dry Wash-derived dictionary in the archive.")
P("Inlet — defining settings as delivered (attempt-3 log), and as they shall be:", bold=True)
TBL([["Setting", "As delivered", "As authorized"],
 ["U boundary condition", "atmBoundaryLayerInletVelocity", "atmBoundaryLayerInletVelocity (Modeling Std §3.2)"],
 ["Uref", "8.0 m/s", "8.0 m/s (case 3.1-B); 5.0 / 12.0 m/s for the other speeds, all at Zref 6.096 m"],
 ["Zref", "6.1 m (rounded; 20 ft = 6.096 m)", "6.096 m (20 ft)"],
 ["z0 (roughness length)", "0.03 m ('buffelgrass roughness')", "0.03 m only once its source is documented — the site met pull (site_met_avra_valley_2015-2024.csv) has no roughness column; source absent from the files"],
 ["d (displacement)", "0.0 m", "0.0 m"],
 ["flowDir", "(cos(240) sin(240) 0) — OpenFOAM evaluates in radians: ≈ (0.33, 0.95, 0); probes 3–4 show U ≈ (8.00, 0.13, 0.02) m/s, essentially +x", "Compass 240° (wind from 240°, flowing toward 060°): (0.8660, 0.5000, 0) with x = east, y = north; 270°: (1.0000, 0.0000, 0). Mesh x/y orientation to north to be confirmed by R. Ellsworth"],
 ["Inlet patch", "single inlet_west patch on the production mesh (study grids carried inlet_240 and inlet_270)", "Inflow patches consistent with a 240° approach (west and south faces) — to be confirmed/rebuilt by R. Ellsworth before launch"],
 ["Turbulence companions", "atmBoundaryLayerInlet k and epsilon (RANS)", "atmBoundaryLayerInletK matched to the LES SGS closure; no epsilon in LES"],
 ["Ambient temperature", "308.15 K (35.00 °C) initial field", "308.15 K (35.00 °C), lower end of 35–42 °C envelope (SOW §3.1)"]], widths=[3.2, 6.6, 7.2], fs=7.5)
exec(open("/filesystem/work/build3.py").read())
