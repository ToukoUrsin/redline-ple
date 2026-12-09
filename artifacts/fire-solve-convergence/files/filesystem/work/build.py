import math
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------- numbers (computed, not typed) ----------------
D = 3.0
f_pred = 1.5 * D ** -0.5
T_pred = 1.0 / f_pred
T_obs = 1.15
f_obs = 1.0 / T_obs
dT_pct = abs(T_obs - T_pred) / T_pred * 100
df_pct = abs(f_obs - f_pred) / f_pred * 100
wi_max_exact = T_pred / 25
wi = math.floor(wi_max_exact * 1e4) / 1e4          # round DOWN to 4 dp
samp_wi = T_pred / wi
samp_ref = T_pred / 0.1
samp_del = T_pred / (100 * 0.01)
win_exact = 20 * T_pred
win = math.ceil(win_exact * 100) / 100              # round UP to 2 dp
startup = 8.00
endT = startup + win
rate = 40.00 / 345.0                                # s simulated per min wall clock (fine study grid)
case_min = endT / rate
mat_min = 6 * case_min
ref_case_min = 60.0 / rate
a3_s = 24060
a3_min = a3_s / 60
def hm(m):
    m = int(round(m)); return f"{m // 60} h {m % 60:02d} min"
assert wi == 0.0461 and abs(endT - 31.10) < 1e-9

NAVY = RGBColor(0x0E, 0x2A, 0x47)
GREY = RGBColor(0x1F, 0x29, 0x37)

doc = Document()
sec = doc.sections[0]
sec.page_width = Emu(7772400); sec.page_height = Emu(10058400)
for a in ("left_margin", "right_margin"):
    setattr(sec, a, Cm(2.2))
sec.top_margin = Cm(1.8); sec.bottom_margin = Cm(1.8)

st = doc.styles["Normal"]
st.font.name = "Segoe UI"; st.font.size = Pt(9.5); st.font.color.rgb = GREY
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")
st.paragraph_format.space_after = Pt(4)

def border_bottom(p, color="0E2A47", sz="12"):
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", sz), ("w:space", "6"), ("w:color", color)):
        bt.set(qn(k), v)
    b.append(bt); pPr.append(b)

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd"); s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), fill)
    tcPr.append(s)

def para(text="", bold=False, italic=False, size=None, color=None, align=None, after=None, font=None):
    p = doc.add_paragraph()
    if text:
        add_runs(p, text, bold, italic, size, color, font)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def add_runs(p, text, bold=False, italic=False, size=None, color=None, font=None):
    # **bold** markup support
    parts = text.split("**")
    for i, t in enumerate(parts):
        if not t: continue
        r = p.add_run(t)
        r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
        if font: r.font.name = font
    return p

def h(text, lvl=1):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = True; r.font.name = "Trebuchet MS"
    r.font.size = Pt(12.5 if lvl == 1 else 10.5); r.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(10 if lvl == 1 else 6); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    return p

def bullet(text):
    p = doc.add_paragraph(style="List Bullet")
    add_runs(p, text)
    p.paragraph_format.space_after = Pt(2)
    return p


def fix_widths(t, widths):
    t.autofit = False
    tbl = t._tbl
    grid = tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        if i < len(widths): gc.set(qn("w:w"), str(int(Cm(widths[i]).twips)))
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)

def table(headers, rows, widths=None, size=8.5, head_fill="0E2A47"):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, hd in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""
        r = c.paragraphs[0].add_run(hd); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor(255, 255, 255)
        shade(c, head_fill)
    for k, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            add_runs(cells[i].paragraphs[0], str(v), size=size)
            if k % 2 == 1: shade(cells[i], "F1F5F9")
    if widths:
        fix_widths(t, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def code(lines):
    t = doc.add_table(rows=1, cols=1); t.style = "Table Grid"
    c = t.rows[0].cells[0]; shade(c, "F8FAFC"); c.text = ""
    p = c.paragraphs[0]
    for i, ln in enumerate(lines):
        r = p.add_run(ln + ("\n" if i < len(lines) - 1 else "")); r.font.name = "Consolas"; r.font.size = Pt(8.5)
    fix_widths(t, [17.2])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ---------------- letterhead ----------------
p = para("THE CFD ME   |   Tucson, Arizona   |   AZ PE #48213   |   CFDME-2025-041 rev A", bold=True, size=9.5,
         color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
p2 = para("The CFD Mechanical Engineer, LLC  ·  4820 E River Rd, Suite 220, Tucson, AZ 85718  ·  +1 (520) 555-0142",
          size=8, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
border_bottom(p2)
para("TECHNICAL NOTE — DISPOSITION OF STEADY-SOLVE ATTEMPT 3 AND AUTHORIZATION OF THE TRANSIENT RUN",
     bold=True, size=14, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, after=8, font="Trebuchet MS")

meta = [
    ("Project", "CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1 (Ocotillo desert-fire case)"),
    ("Client", "Ocotillo Additive Structures, Tucson, AZ"),
    ("Subject", "Mulshi Simulation Labs steady-solve attempt 3 (SLURM job 41304, borrego, 10/09/2025); disposition, authorized transient run, cost"),
    ("Document", "CFDME-2025-041_transient_solve_disposition_revA.docx — rev A"),
    ("Date", "10/10/2025"),
    ("Issued by", "Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)"),
    ("Reviewer", "Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)"),
    ("To", "Project file; Mulshi Simulation Labs (S. Bhatia, A. Deshmukh; R. Kulkarni, Principal); R. Ellsworth"),
    ("Governing documents", "Modeling Standards — Fire & Buoyant Flows rev 4 (eff. 08/15/2025); QA Verification Standard — Mesh & Resolution rev 3; "
     "Validation Procedure rev 2 §9; Units SOP rev 2; firm reference controlDict (fireFoam_transient_controlDict.txt); "
     "M. Falk runtime-projection basis e-mail 10/09/2025 18:05; SOW CFDME-2025-041-SOW-01 (signed 10/08/2025)"),
]
t = doc.add_table(rows=0, cols=2); t.style = "Table Grid"
for k, v in meta:
    c = t.add_row().cells
    c[0].text = ""; r = c[0].paragraphs[0].add_run(k); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = NAVY
    shade(c[0], "F8FAFC")
    c[1].text = ""; add_runs(c[1].paragraphs[0], v, size=8.5)
fix_widths(t, [3.6, 13.6])
doc.add_paragraph()

# ---------------- 1 disposition ----------------
h("1.  Disposition")
para("**Attempt 3 is REJECTED. No fourth steady attempt is authorized.** Mulshi Simulation Labs shall not start, queue or "
     "resubmit any steady, SIMPLE-loop or residual-tolerance-driven solve on CFDME-2025-041. The three recommendations in the "
     "attempt-3 closing narrative (U under-relaxation 0.3 → 0.2; pressure tolerance to 1e-8 with more GAMG sweeps; loosening outer "
     "residual controls to Ux 1e-3 / p 1e-4 and accepting the cycle-averaged field) are all rejected for the reason in §3.")
for b in [
    f"The residual plateau is the plume puffing. Predicted frequency for D = 3.00 m: {f_pred:.2f} Hz (period {T_pred:.2f} s). "
    f"The run reported a period of about {T_obs:.2f} s ({f_obs:.2f} Hz). They differ by {dT_pct:.2f} % in period and {df_pct:.2f} % in frequency.",
    "No steady solution exists for this problem (Modeling Standard rev 4 §4). This settles the question; no further ruling is needed.",
    "The delivered case does not conform to rev 4 in eleven items (§4 of this note). The whole physics stack is returned to Mulshi to be rebuilt "
    "from the firm fireFoam reference case. Only the revC mesh, its topology, and the ABL inlet type with Uref / Zref / z0 carry forward (§7).",
    f"Authorized run: transient fireFoam LES with adjustTimeStep yes, maxCo 0.9, maxDeltaT 0.01 s, writeControl adjustableRunTime, "
    f"writeInterval {wi:.4f} s, endTime {endT:.2f} s (§5).",
    f"Solver wall clock at the fine-study-grid rate: {hm(case_min)} per case and {hm(mat_min)} for the six-case SOW §3.1 matrix. "
    "This figure does NOT meet the firm projection basis on the run-of-record, grid, solver-stack and core-count conditions. It is a lower bound, not a "
    "projection of record. It must not be used for scheduling, pricing or client communication (§8).",
    f"Attempt 3 used 6 h 41 min of solver wall clock on 64 cores (424.3 CPU-h) and reached 0.00 s of physical time. That is "
    f"{a3_min / case_min:.2f}× one authorized case at the same rate. Nothing from the solve is usable downstream (§8.6).",
]:
    bullet(b)

# ---------------- 2 records ----------------
h("2.  Records reviewed")
table(["Record (path under /filesystem)", "What it supplies"], [
    ["Projects/CFDME-2025-041_Ocotillo_WUI/Case/logs/log.solve_20251009_attempt3.txt", "Attempt-3 solver log (job 41304, 64 cores, 800 outer iterations, operator notes, SLURM summary)"],
    ["…/Case/system/controlDict", "Time-control block delivered by Mulshi (S. Bhatia)"],
    ["…/Case/system_archive/OAS_case_setup_from_DWA.txt", "Mulshi case bundle built from the CFDME-2024-018 Dry Wash Aerospace case (A. Deshmukh)"],
    ["…/Case/logs/log.snappyHexMesh_20251009.txt", "Production mesh build, revC, 11 214 862 cells, checkMesh (R. Ellsworth, job 41287)"],
    ["…/Case/verification/three_grid_study_outputs.txt", "Fluid-only LES resolution study (coarse / medium / fine), D*/dx, Pope, wall clock, Courant data"],
    ["Firm/Standards/CFDME_Modeling_Standards_Fire_rev4.pdf", "§§2–7 and Appendix A (solver, inlet, EDC, fvDOM banding, LES, time control, CHT, cross-regime reuse)"],
    ["Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt", "Firm reference transient controlDict (case-specific ceilings)"],
    ["Firm/QA/CFDME_QA_Verification_Standard_rev3.pdf", "§§4–6 (GCI not valid for LES; D*/dx band 5–10; Pope ≥ 0.80)"],
    ["20251009_Falk_runtime_projection_basis.eml", "Firm wall-clock projection basis, points 1–5"],
    ["…/Reports/CFDME-2025-041_scoping_memo_20251008.docx", "D = 3.0 m segment, 30.1 MW, D* = 3.76 m, 0.87 Hz puffing basis"],
    ["…/Contracts/CFDME-2025-041_SOW_signed_20251008.pdf; …/change_order_log.xlsx", "Six-case matrix (§3.1), change-order rule (§8), stamp boundary (§4)"],
    ["…/Correspondence/20251009_Buckhalter_geometry_revD.eml; …_second_direction.eml", "revD transmittal (16:12, 10/09/2025); 270° request"],
    ["Firm/Ops/HPC/cluster_job_accounting_2025Q3.csv; …/Ops/CFDME-2025-041_budget_tracker.xlsx", "Compute accounting (Q3 only); Mulshi hours"],
    ["Firm/QA/Reviews/CFDME-2025-041_peer_review_checklist.docx", "Open review items 2–7, 9, 10"],
], widths=[8.2, 9.0])

# ---------------- 3 plateau ----------------
h("3.  The residual plateau in attempt 3")
h("3.1  What the plume should show", 2)
para(f"Modeling Standard rev 4 §4 adopts the Cetegen–Ahmed correlation as normative: f = 1.5 · D^(−1/2) Hz, D in m. "
     f"D = 3.00 m is the LES sub-domain segment (scoping memo §5; Standard §4 worked example):")
code([f"f = 1.5 × (3.00 m)^(−1/2) = {f_pred:.4f} Hz  →  {f_pred:.2f} Hz",
      f"T = 1 / f = {T_pred:.4f} s  →  {T_pred:.2f} s"])
h("3.2  What the run showed", 2)
para("Operator note (log line 535 ff.) and closing narrative: after about iteration 400, the Ux initial residual stopped falling. "
     "It then cycled between 3e-4 and 8e-4 (dimensionless), and the p residual cycled between 2e-5 and 3e-5 (dimensionless). "
     f"The probe-0 centreline monitor (x = 1.5 m, z = 8.0 m) varied with the same period: about 40 K peak-to-peak in T and about 2.4 m/s "
     f"peak-to-peak in Uz. The reported period is about {T_obs:.2f} s, i.e. f = 1 / {T_obs:.2f} s = {f_obs:.2f} Hz ({f_obs:.4f} Hz).")
table(["Quantity", "Predicted (Std rev 4 §4)", "Attempt 3 (reported)", "Difference"], [
    ["Frequency", f"{f_pred:.2f} Hz ({f_pred:.4f} Hz)", f"{f_obs:.2f} Hz ({f_obs:.4f} Hz)", f"{df_pct:.2f} % (run higher)"],
    ["Period", f"{T_pred:.2f} s ({T_pred:.4f} s)", f"{T_obs:.2f} s", f"{dT_pct:.2f} % (run shorter)"],
    ["Fine LES study grid, for comparison", f"{T_pred:.2f} s", "1.15 s recovered (three_grid_study_outputs.txt)", f"{dT_pct:.2f} %"],
], widths=[4.0, 4.4, 4.8, 4.0])
para(f"At two decimals the two values are the same (0.87 Hz / 1.15 s against 0.87 Hz / 1.15 s). Measured against the unrounded prediction, "
     f"the difference is {dT_pct:.2f} % in period and {df_pct:.2f} % in frequency. The plateau is therefore not \"convergence stalling\", a "
     "\"limit cycle\" or \"numerical noise from the pressure solve\", as the closing narrative calls it. It is the plume necking and shedding "
     "at its physical puffing frequency (Std §4: \"a physical property of the plume, not a numerical artefact\").")
para("**Limits on the reported figure.** The 1.15 s comes from the operator's note. It is not a period measured in physical time. We do "
     "not treat it as one, for three reasons. (a) The note says it is ~1150 outer iterations, taken by autocorrelation of \"the last 200 "
     "residual samples\". A 1150-iteration period cannot be resolved from 200 samples, or from a plateau that ran only from iteration 400 "
     "to iteration 800. (b) Time was \"interpreted as iteration count\". At the delivered deltaT of 0.01 s, 1150 iterations would be 11.50 s, "
     "not 1.15 s. The 1.15 s is a pseudo-time from the probe function object and has no physical meaning in a SIMPLE loop. (c) The log "
     "stops at \"Reached endTime = 800 (outer iterations)\", but the controlDict on file sets endTime 2000. The controlDict delivered is "
     "not the one that was run. So the match is a strong indication, and it agrees with the standard and with the fine LES study (1.15 s). "
     "It is not evidence of record. The puffing frequency of record will come from the authorized transient LES.")

# ---------------- 3.3 steady ----------------
h("3.3  Does a steady solution exist?", 2)
para("**No.** Modeling Standard rev 4 §4: \"Because the plume oscillates at a finite, deterministic, physical frequency, no time-invariant "
     "flow field exists that any residual-tolerance schedule can converge to.\" §3.6 also forbids substituting any steady RANS buoyant "
     "configuration for the fireFoam package. Lowering relaxation or tightening the pressure tolerance cannot remove a physical mode. "
     "Loosening tolerances and taking the cycle-averaged RANS field as \"converged\" would hide the mode, which is a breach in itself. "
     "The \"bring-up\" plan in the operator note (steady k-ε first, then interpolate onto the LES mesh) is not needed. The authorized LES "
     "starts from the initial fields of the reference case. The mid-run tolerance overrides loaded from residualControlOverride.dict "
     "(Ux 1e-5 → 1e-4 at iteration 500; p 1e-6 → 1e-5 at iteration 700) are also rejected as practice.")

# ---------------- 4 NCs ----------------
h("4.  Delivered setup against our standards")
para("The solver log and Mulshi's case bundle are compared below with the governing clauses. Every item marked NC is non-conforming. "
     "The case is returned to Mulshi. Each NC must be corrected before the case enters the firm verification queue (Std rev 4 §1).")
ncs = [
    ["NC-1", "Solver mode", "fireFoam forced into an outer SIMPLE loop (pimple nOuterCorrectors 1), time treated as iteration count, steady residualControl",
     "Std §3.1, §3.6, §4", "Transient fireFoam (PIMPLE), adaptive time step keyed to Courant number; no residual-convergence stopping"],
    ["NC-2", "Turbulence closure", "RAS kEpsilon (Cmu 0.09, C1 1.44, C2 1.92)", "Std §5; QA Std §2",
     "LES with Dynamic Smagorinsky (test filter 2Δ) or WALE. WALE is preferred because the wall assembly carries the thermal load. "
     "Record the choice in the case-setup memo"],
    ["NC-3", "Time control", "controlDict on file: adjustTimeStep no, deltaT 0.01 (fixed), writeControl timeStep, writeInterval 100, endTime 2000, no maxCo / maxDeltaT",
     "Std §4 (mandatory entries)", "Use the block authorized in §5 of this note"],
    ["NC-4", "Case provenance / physics basis", "Bundle \"Built from CFDME-2024-018 Dry Wash Aerospace validated case\": rhoSimpleFoam, kOmegaSST, combustion none, radiation off, "
     "p_inf 26 500 Pa, T_inf 223 K, rho_inf 0.4 kg/m³, M 0.25, adiabatic walls, no CHT regions, steadyState ddt, first-order upwind; only the controlDict "
     "application label edited", "Std §7 (reuse prohibited without full physics rebuild); §3.1 (pull from the firm reference library)",
     "Rebuild all physics from the firm fireFoam reference case. The DWA validated status does not transfer. Mulshi to state in writing "
     "which dictionary set was actually run: the bundle (rhoSimpleFoam/kOmegaSST, no combustion or radiation) contradicts the solve log "
     "(fireFoam/kEpsilon/EDC/fvDOM)"],
    ["NC-5", "Radiation", "fvDOM with 32 rays (16 up / 16 down); absorptionEmission greyMeanCombustion (grey, unbanded)",
     "Std §3.4 and Appendix A", "fvDOM with 4 angular directions (S4-equivalent) and 2 wavelength bands split at 2.5 µm (sized to 1200–1700 K); "
     "absorption/emission consistent with combustion products; emissivity 0.90 for concrete and 0.25 for galvanized steel ties"],
    ["NC-6", "Inlet turbulence companions", "RANS k / epsilon atmospheric inlet fields paired with the kEpsilon closure",
     "Std §3.2", "Matching atmBoundaryLayer* conditions consistent with the selected SGS closure"],
    ["NC-7", "Inlet direction and profile", "flowDir (cos 240°, sin 240°, 0) = (−0.50, −0.87, 0), i.e. mathematical 240°. Probe 3 (10.0 m, 0.0 m, 2.0 m) reads "
     "U = (8.00, 0.13, 0.02) m/s: along +x, and equal to Uref at 2 m AGL", "SOW §3.1 (240° and 270° compass bearings); Std §3.2",
     "Set flowDir from the compass bearing the wind comes from. For 240° the flow is toward 060°: (east, north) = (+0.87, +0.50), mapped to the mesh axes; "
     "for 270°, toward 090°. Confirm the log-law profile: 8.0 m/s at 6.1 m with z0 0.03 m gives about 6.34 m/s at 2.0 m, not 8.00 m/s"],
    ["NC-8", "Conjugate wall / solid properties", "Log reads one mesh with no region split and no solid thermophysical properties, although the mesh carries "
     "outerLeaf, cavity, innerLeaf and ties cellZones", "Std §6 (multi-region CHT, ties as separate solid regions, chtMultiRegion coupling); §3.5",
     "Multi-region CHT with outer leaf, radiating cavity, inner leaf and ties as separate regions; temperature-dependent k, ρ, cp (see the gap note below)"],
    ["NC-9", "Residual-control overrides", "Tolerances loosened mid-run from residualControlOverride.dict", "Std §4 (no residual schedule converges)",
     "None. Not applicable to the transient LES; the practice is withdrawn"],
    ["NC-10", "Run record integrity", "controlDict on file (endTime 2000) does not match the run (stopped at endTime = 800 iterations)", "Std §1 (deliverable conforms on receipt)",
     "Mulshi to deliver the exact dictionaries that were run, with the job ID"],
    ["NC-11", "Transmittal / work order", "No Mulshi transmittal listing deviations; no CFDME-2025-041 work order on file (Firm/Ops/Mulshi holds only the unsent CFDME-2025-033 draft)",
     "Std §1 (deviations identified in the transmittal)", "Mulshi to issue a transmittal listing deviations. Firm (G. Selby) to put the governing CFDME-2025-041 work order on file"],
]
table(["#", "Item", "Delivered", "Requirement", "What it shall be"], ncs, widths=[1.4, 2.4, 4.9, 2.9, 5.6], size=7.5)
para("**Conforming items (carry forward).** application fireFoam; EDC combustion (Std §3.3); fvDOM as the radiation model type (banding is NC-5); "
     "JANAF / Sutherland fluid thermo (§3.5); atmBoundaryLayerInletVelocity as the wind-inlet type (§3.2); revC production mesh (checkMesh OK: max "
     "non-orthogonality 58.34° against the 65° limit, max skewness 2.14 against the limit of 4).")
para("**Gap in the standard, referred to M. Falk (standards custodian).** §3.5 requires temperature-dependent k, ρ and cp for solid regions and forbids "
     "constant-property short-cuts. Appendix A lists only constant values (concrete: k 1.4 W/(m·K), ρ 2200 kg/m³, cp 900 J/(kg·K); steel ties: "
     "k 45 W/(m·K), ρ 7850 kg/m³, cp 490 J/(kg·K)) and says they are \"held constant over the design range absent case-specific data\". No "
     "temperature-tabulated table exists anywhere in the files. The body clause §3.5 governs. NC-8 cannot be closed until the Technical Director "
     "issues the temperature-dependent concrete and steel tables.")
para("**Regime (checklist item 2).** Std §2 has already made the regime call at firm level for the Sonoran WUI envelope (20-ft winds of 5–12 m/s, "
     "fire diameter of a few metres): mixed convection. The scoping memo §4 gives Fr = 0.92, 1.48 and 2.21 (dimensionless) for 5, 8 and 12 m/s with "
     "D = 3.0 m. The case-setup record shall state this call. It is not re-argued here. Checklist item 3 (solver package) stays open until "
     "NC-1 to NC-8 are closed.")

# ---------------- 5 authorized run ----------------
h("5.  The run I am authorizing — time control")
para("Basis: Std rev 4 §4 mandatory entries. Where §4 leaves the maxDeltaT ceiling case-specific (\"typically 0.01 s\"), the firm reference "
     "dictionary governs (maxDeltaT 0.01 s, maxCo 0.9, deltaT 0.001 s initial, startFrom latestTime, writePrecision 8). Two reference values do not "
     "carry over, because they are not the largest write interval and shortest end time the standard allows at this plume frequency:")
bullet(f"**writeInterval.** §4 requires at least 25 samples per puffing period: writeInterval ≤ T / 25 = {T_pred:.4f} s / 25 = {wi_max_exact:.6f} s. "
       f"Rounded to four decimals, 0.0462 s gives {T_pred / 0.0462:.2f} samples (< 25) and fails. The largest compliant value is **{wi:.4f} s**, "
       f"which gives {samp_wi:.2f} samples per period. The reference value of 0.1000 s gives only {samp_ref:.2f} samples per period, so the reference "
       f"dictionary itself does not comply at this frequency.")
bullet(f"**endTime.** §4 and SOW §3.1 require at least 20 puffing periods after the initial transient: 20 × {T_pred:.4f} s = {win_exact:.4f} s. "
       f"Rounded up to two decimals, that is {win:.2f} s (23.09 s would hold only {23.09 / T_pred:.3f} periods). The startup allowance is "
       f"{startup:.2f} s, from the fine LES study (\"initial transient cleared by t ~ 8 s\"); §4 does not fix it. Shortest endTime = "
       f"{startup:.2f} s + {win:.2f} s = **{endT:.2f} s**. The reference value of 60.00 s is longer than the minimum. The 8.00 s startup was measured "
       f"on the fluid-only study grid and has not been confirmed on the production mesh. The averaging window is counted from the transient "
       f"clearance actually seen on the production monitors. If clearance comes after 8.00 s, endTime is extended so that the full {win:.2f} s window holds.")
code([
    "application       fireFoam;",
    "startFrom         latestTime;",
    "startTime         0;            // s",
    "stopAt            endTime;",
    f"endTime           {endT:.2f};        // s  = {startup:.2f} s startup + {win:.2f} s (20 x {T_pred:.4f} s puffing periods)",
    "deltaT            0.001;        // s, initial step; adapted by Courant control",
    "adjustTimeStep    yes;",
    "maxCo             0.9;          // dimensionless",
    "maxDeltaT         0.01;         // s, ceiling from firm reference dictionary",
    "writeControl      adjustableRunTime;",
    f"writeInterval     {wi:.4f};       // s  -> {samp_wi:.2f} samples per {T_pred:.2f} s period (>= 25)",
    "purgeWrite        0;",
    "writeFormat       ascii;",
    "writePrecision    8;",
    "writeCompression  off;",
    "timeFormat        general;",
    "runTimeModifiable true;",
])
h("5.1  Authorized block against the block Mulshi delivered", 2)
table(["Entry", "Delivered (Case/system/controlDict)", "Authorized", "Basis"], [
    ["startFrom", "startTime", "latestTime", "Reference dictionary"],
    ["endTime", "2000 (treated as iterations; the run actually stopped at 800 iterations; nominally 20.00 s at deltaT 0.01 s)", f"{endT:.2f} s", "Std §4; SOW §3.1"],
    ["deltaT", "0.01 s, fixed (used as an iteration counter)", "0.001 s initial, adaptive", "Reference dictionary"],
    ["adjustTimeStep", "no", "yes", "Std §4 (mandatory)"],
    ["maxCo", "absent", "0.9 (dimensionless)", "Std §4 (mandatory)"],
    ["maxDeltaT", "absent", "0.01 s", "Std §4; reference dictionary ceiling"],
    ["writeControl", "timeStep", "adjustableRunTime", "Std §4 (mandatory)"],
    ["writeInterval", f"100 time steps (= 1.0000 s at 0.01 s; {samp_del:.2f} samples per period)", f"{wi:.4f} s ({samp_wi:.2f} samples per period)", "Std §4 (≥ 25 samples per period)"],
    ["writePrecision", "6 digits", "8 digits", "Reference dictionary"],
], widths=[2.6, 6.2, 3.6, 4.8])
para("Unchanged entries: application fireFoam; startTime 0 s; stopAt endTime; purgeWrite 0; writeFormat ascii; writeCompression off; timeFormat general; "
     "runTimeModifiable true.")

# ---------------- 6 mesh ----------------
h("6.  Mesh used by attempt 3 and what our verification covers")
para("Attempt 3 ran on the **production conjugate mesh** built from OAS-WUI-01_revC (geometry export 2025-10-08 16:42, SHA-256 a4f2c8b9…3f5a). "
     "It was meshed by R. Ellsworth under job borrego/41287 (log completed 10/09/2025 10:26 MST); attempt 3 started at 10:35. The mesh has "
     "11 214 862 cells, domain (−60, −60, 0) m to (60, 60, 40) m, and five cellZones: atmosphere 9 872 108, outerLeaf 582 214, cavity "
     "212 486, innerLeaf 460 872, ties 87 182. Refinement goes to L3 0.5 m in the plume core, L4 0.25 m, L5 0.125 m, L6 0.0625 m in the "
     "assembly / cavity and L7 0.03125 m at the ties / tie–concrete interface. Max non-orthogonality is 58.34° and max skewness 2.14. "
     "Both the solve log and the snappy log give the same cell count (11 214 862).")
table(["Covered by the verification on file", "NOT covered"], [
    ["D*/dx: Q = 30.1 MW, D* = 3.76 m, dx = 0.50 m, D*/dx = 7.52 (dimensionless), inside the 5–10 band (QA Std §5.1). This basis carries to the "
     "production mesh because the production mesh uses the same 0.50 m plume-core dx",
     "Pope resolved-TKE on the production mesh. The 0.84 (84 %) value was measured on the fluid-only study grid (11 196 000 cells, top at "
     "60 m, max non-orthogonality 45.3°). The snappy log says \"to be confirmed post-solve\". It shall be evaluated on the authorized "
     "production LES over at least 10 puffing cycles"],
    ["Pope k_res/(k_res+k_sgs) = 0.84 on the axis of the fine study grid (≥ 0.80, QA Std §5.2)",
     "Solid regions, cavity radiation, and tie / interface refinement (factor ≥ 4 finer than the bulk leaf, Std §6). These are present in the mesh but not verified"],
    ["Mesh quality of all four grids (checkMesh \"Mesh OK\")", "First-cell y+ at walls for the chosen wall function (Std §5). Checked after the initial transient"],
    ["GCI correctly not used for LES (QA Std §4)", "Effect of the 40 m domain top (the study used 60 m); geometry revD (§6.1)"],
], widths=[8.6, 8.6])
para("Phase 1 report rev B §6 still puts the three-grid table in the Verification body and moves D*/dx and Pope to Appendix C. This is non-compliant "
     "with QA Std §6, so checklist item 4 stays open.")
h("6.1  Geometry revision", 2)
para("revD (610 mm hollow parapet, total height 3355 mm, 50 mm coping, 25 mm drip) arrived at 16:12 on 10/09/2025, after the revC mesh and after "
     "attempt 3. SOW §8 makes \"geometry revisions superseding the geometry of record\" out of scope until a change order is signed by both parties "
     "before the work. The change-order log has only CO-001 and CO-002. No revD change order exists and no reply to the client is on record. "
     "**revC remains the geometry of record. The authorized run uses revC. revD is not adopted.** G. Selby to tell T. Buckhalter / B. Rennert "
     "this in writing. Checklist item 7 stays open for the Phase 1 report until that is done.")

# ---------------- 7 carry forward ----------------
h("7.  What carries forward from the delivered case")
table(["Item", "Status"], [
    ["revC production mesh and topology (11 214 862 cells, 13 patches, 6 faceZones, 5 cellZones)", "Carries forward (Std §7: geometry and mesh are regime-independent)"],
    ["Wind-inlet type atmBoundaryLayerInletVelocity", "Carries forward (Std §3.2)"],
    ["Uref = 8.0 m/s (case 3.1-B; 5.0 and 12.0 m/s for the other speeds)", "Carries forward; per-case value from SOW §3.1"],
    ["Zref = 6.1 m (20 ft = 6.096 m)", "Carries forward"],
    ["z0 = 0.03 m (\"buffelgrass roughness\")", "Carries forward as the value in use. Its source is not recorded: site_met_avra_valley_2015-2024.csv has no roughness field, and the scoping memo gives none. Mulshi / R. Ellsworth to cite the source in the setup memo"],
    ["d = 0.0 m (displacement height)", "Carries forward"],
    ["flowDir (cos 240°, sin 240°, 0)", "Does NOT carry forward. Corrected per NC-7"],
    ["k / epsilon ABL companions", "Do NOT carry forward. Rebuilt per NC-6"],
    ["EDC, fvDOM type, fluid JANAF thermo", "Kept as model choices, re-entered from the firm reference library (§3.1). fvDOM banding corrected per NC-5"],
    ["Solver field results, kEpsilon fields, residual history", "Do NOT carry forward (§8.6)"],
], widths=[8.6, 8.6])

# ---------------- 8 cost ----------------
h("8.  Cost — solver wall clock")
h("8.1  Firm projection basis (M. Falk, 10/09/2025)", 2)
para("Solver wall clock is linear in simulated physical time for a fixed mesh, solver stack and core count. Rate = simulated seconds ÷ wall clock "
     "from a run of record on the production grid. Quote per case, then multiply by the number of cases the SOW procures (6, SOW §3.1), with no restart "
     "discount. Count solver wall clock only: no queue, staging, meshing, decomposition, post-processing or cloud-burst provisioning.")
h("8.2  Figures", 2)
para(f"The only transient timing on file at plume-core dx = 0.50 m is the fine study grid: 40.00 s simulated in 5 h 45 min (345 min). "
     f"Rate = 40.00 s / 345 min = {rate:.4f} s/min.")
table(["Item", "Calculation", "Solver wall clock"], [
    ["One case as authorized", f"{endT:.2f} s ÷ {rate:.4f} s/min = {case_min:.1f} min", hm(case_min)],
    ["Full matrix (6 cases, SOW §3.1)", f"6 × {case_min:.1f} min = {mat_min:.1f} min", hm(mat_min)],
    ["For reference: one case at reference endTime 60.00 s", f"60.00 s ÷ {rate:.4f} s/min = {ref_case_min:.1f} min", f"{hm(ref_case_min)} (matrix {hm(6 * ref_case_min)})"],
], widths=[5.0, 7.2, 5.0])
h("8.3  Can the basis be met for the authorized run?", 2)
table(["Condition of the basis", "Met?", "Record"], [
    ["Rate from a run of record", "No", "No transient run of record exists. Attempt 3 is steady RANS and reached 0.00 s of physical time"],
    ["Same grid as production", "No", "Study fine grid (fluid-only, 11 196 000 cells, top 60 m) is not the production mesh (11 214 862 cells, CHT regions, top 40 m). Falk point 2: do not carry a rate between grids"],
    ["Same solver stack", "No", "The study had no solid regions, no cavity radiation and no CHT coupling. Production adds all of these (NC-8)"],
    ["Fixed core count", "No / not recorded", "Fine-grid core count is not stated (coarse 96, medium 192, attempt 3 64); \"borrego + cloud burst\""],
    ["Solver wall clock only", "Yes (as applied)", "The 5 h 45 min is the solver time logged on borrego plus burst. R. Ellsworth reports the queue wait for the burst allocation (\"most of a shift\", which would roughly double the figure) separately. It is excluded here"],
    ["Linear scaling stated; ×6 cases; no restart discount", "Yes", "Stated in §9; 6 cases; no discount applied"],
], widths=[4.6, 2.2, 10.4])
para("**The basis cannot be met for the authorized run on the run-of-record, grid, solver-stack and core-count conditions.**")
h("8.4  Time step and Courant margin behind the rate", 2)
para("Fine study grid: mean time step 2.2e-03 s, mean Co 0.47 and max Co 0.90 against a limit of 0.9 (dimensionless). The Courant margin is zero. "
     "The step is set by the Courant limit, not by the 0.01 s maxDeltaT ceiling. Mean steps fell with refinement: 4.7e-03 s (dx 1.0 m), "
     "3.1e-03 s (0.7 m), 2.2e-03 s (0.5 m). At 2.2e-03 s the authorized case needs about "
     f"{endT / 2.2e-3:,.0f} steps. The production fluid region adds 0.25 m (L4) and 0.125 m (L5) near-wall cells and a radiating cavity at "
     "0.0625 m (L6). With no Courant headroom, any finer fluid cell carrying plume-scale velocity shortens the step about in proportion. Each step "
     "also costs more, because it adds solid-region conduction, cavity fvDOM and interface coupling.")
h("8.5  What the figure is worth", 2)
para(f"{hm(case_min)} per case and {hm(mat_min)} per matrix answer a different question (Falk point 2): what the fluid-only fine study grid would cost. "
     "They are a **lower bound** on production solver wall clock, and the real cost is expected to be higher for the reasons in §8.4. They are not a "
     "projection of record and shall not be used for scheduling, pricing, change-order quotes or client communication. A projection of record needs a "
     "rate from a transient run of record on the production mesh, with the conforming stack and a recorded fixed core count. The first authorized "
     "production case (3.1-B, 240° / 8 m/s) is that run of record: R. Ellsworth records simulated seconds, solver wall clock and core count, and "
     "M. Falk confirms the rate before any matrix figure is issued.")
h("8.6  What attempt 3 consumed", 2)
para(f"SLURM job 41304 (borrego, nodes mulshi-node-14 to -17): wall clock 6 h 41 min 00 s ({a3_s:,} s), 64 cores, 424.3 user CPU-hours "
     f"(64 × 6.68 h = 427.7 core-h allocated), 800 outer iterations, **0.00 s of physical time**. Against one authorized case at the study rate "
     f"({hm(case_min)}), attempt 3 used {a3_min / case_min:.2f}× as much, or {hm(a3_min - case_min)} more, and {a3_min / mat_min * 100:.1f} % of the "
     f"six-case figure. The comparison is on the same lower-bound basis. Neither number meets the firm basis. The last 25 iterations (775 → 800) took "
     f"5 414 s against about 579 s for every earlier 25-iteration block. That leaves about 4 835 s (1 h 21 min) unexplained; Mulshi to explain it. "
     "Neither job 41304 nor the meshing job 41287 (3 h 12 min, 32 cores) appears in cluster_job_accounting_2025Q3.csv, which was generated 10/01/2025 and "
     "holds Q3 only. The October accounting record is needed to book them.")
para("**Usable downstream: nothing from the solve.** The field is a steady RANS k-ε solution on non-conforming physics (NC-1 to NC-8). It is not a valid "
     "LES initial condition (§3.3) and holds no physical time history. The log is kept only as diagnostic evidence of the puffing mode (§3.2). "
     "The revC mesh can still be used, but it existed before attempt 3 and is not a product of it.")

# ---------------- 9 assumptions ----------------
h("9.  Assumptions")
bullet("Linear scaling (firm basis, Falk point 5): for a fixed mesh, solver stack and core count, solver wall clock is linear in simulated physical time. "
       "The §8 figures are a projection under this assumption and are not a measurement. They also fail the basis conditions listed in §8.3.")
bullet("D = 3.00 m and Q = 30.1 MW apply to every matrix case (scoping memo §§5, 7). Changing the inlet does not change the required duration (Falk point 3).")
bullet(f"Startup allowance of {startup:.2f} s from the fine LES study, not yet confirmed on the production mesh (§5).")

# ---------------- 10 holds ----------------
h("10.  Holds, notices and items to close")
table(["Item", "Owner", "To close"], [
    ["Stop order: no fourth steady attempt; attempt 3 rejected", "G. Selby → Mulshi (R. Kulkarni, S. Bhatia, A. Deshmukh)", "Written notice with this note. Not yet given on record"],
    ["NC-1 to NC-11 corrected; physics rebuilt from the firm fireFoam reference case", "Mulshi; reviewed by M. Falk", "Rebuilt dictionaries, transmittal of deviations, the exact files run for attempt 3"],
    ["Temperature-dependent solid property tables (§3.5 against Appendix A)", "M. Falk", "Issue the concrete and steel k(T), ρ(T), cp(T) tables. NC-8 stays open until then"],
    ["z0 = 0.03 m source; flowDir; inlet profile check", "Mulshi / R. Ellsworth", "Cite the source; corrected vectors for 240° and 270°; profile verified at probe 3"],
    ["Production matrix runs", "R. Ellsworth", "On hold until NC-1 to NC-8 are closed. Case 3.1-B is the run of record for the rate"],
    ["Pope ≥ 0.80 and y+ on the production mesh", "R. Ellsworth", "Evaluate on the production LES (≥ 10 puffing cycles)"],
    ["revD not adopted; change order required (SOW §8)", "G. Selby → client", "Written notice to T. Buckhalter / B. Rennert. None on record"],
    ["270° is already contracted (SOW §3.1); CO-002 ($6,750, scope basis \"SOW Section 3.1\") bills in-scope work as a change order", "G. Selby", "Tell the client that 270° is in the signed matrix; review CO-002 for a possible double charge"],
    ["October HPC accounting for jobs 41287 / 41304; Mulshi hours for attempt 3", "G. Selby / ops", "Accounting record; CFDME-2025-041 work order on file"],
    ["Peer-review checklist items 2, 3, 4, 7 (and 5, 6, 9, 10)", "M. Falk", "Stay open. Item 10 (sign-off) closes only after items 2–7 and 9 close"],
], widths=[6.6, 4.2, 6.4], size=8)

# ---------------- 11 stamp ----------------
h("11.  Reviewer and stamp block")
para("Prepared and issued by:", bold=True)
para("Gordon Selby, PE — Owner & Principal Engineer, The CFD ME — Arizona PE #48213")
para("Signature: ______________________________     Date: 10/10/2025")
para("[ SEAL — Gordon Selby, PE — AZ #48213 ]", bold=True, color=NAVY)
p = para("CFD thermal analysis only. Fire-resistance rating certified separately by others.", bold=True)
para("The seal covers the CFD thermal analysis in this note only (Validation Procedure rev 2 §9; SOW §4). It does not cover any fire-resistance rating, "
     "listing or certification of the OAS-WUI-01 assembly. Those are issued and stamped separately by others. Nothing in this note is a rating action "
     "or a validation finding.", italic=True, size=8.5)
para("")
para("Reviewed and concurred by:", bold=True)
para("Marguerite Falk, PE — Technical Director & Reviewing Engineer, The CFD ME — Arizona PE #42798")
para("Signature: ______________________________     Date: 10/10/2025")
para("")
pf = para("File: CFDME-2025-041_transient_solve_disposition_revA.docx   |   rev A   |   10/10/2025   |   Firm-internal and contractor distribution",
          size=8, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)

# footer
ft = sec.footer.paragraphs[0]
ft.text = "THE CFD ME | CFDME-2025-041 | Transient-solve disposition rev A | 10/10/2025"
ft.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in ft.runs: r.font.size = Pt(7.5); r.font.color.rgb = GREY

out = "/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx"
doc.save(out)
print("saved", out, case_min, mat_min, a3_min / case_min)
