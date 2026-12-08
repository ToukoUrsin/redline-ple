import math
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------- computations (kept in code, echoed into the note) ----------
D = 3.0
f = 1.5 * D ** -0.5            # Hz, Modeling Std rev4 s4
T = 1 / f                      # s
T_obs = 1.15                   # s, attempt-3 log operator note / closing narrative
f_obs = 1 / T_obs
dT_pct = (T_obs - T) / T * 100
df_pct = (f_obs - f) / f * 100
wi = math.floor(T / 25 * 1e4) / 1e4          # largest 4-dp write interval with >=25 samples
assert T / wi >= 25 and T / (wi + 1e-4) < 25
t_start = 8.0                                  # s, initial transient (three-grid study)
et = math.ceil((t_start + 20 * T) * 100) / 100 # shortest 2-dp end time
assert (et - t_start) / T >= 20 and (et - 0.01 - t_start) / T < 20
rate = (5 * 60 + 45) / 40.0                    # min wall clock per simulated s (study fine grid)
case_min = et * rate
mat_min = 6 * case_min
a3_min = 6 * 60 + 41
ratio = a3_min / case_min
Q = 30100.0
Dstar = (Q / (1.204 * 1.005 * 293.15 * math.sqrt(9.81))) ** 0.4

def hm(m):
    m = round(m)
    return f"{m // 60} h {m % 60:02d} min"

# ---------------- document helpers -------------------------------------------
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.0); s.top_margin = Cm(2.2); s.bottom_margin = Cm(2.0)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcol); tcPr.append(sh)

def H(text, lvl=1):
    h = doc.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def P(text, bold=False, italic=False, size=None, align=None):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(4)
    return p

def B(text, style="List Bullet"):
    p = doc.add_paragraph(style=style); p.add_run(text); p.paragraph_format.space_after = Pt(2); return p

def TBL(rows, widths=None, header=True, fs=8.5):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = ""
            r = c.paragraphs[0].add_run(str(v)); r.font.size = Pt(fs)
            if header and i == 0:
                r.bold = True; shade(c, "D9E2F3")
            if widths: c.width = Cm(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------------- letterhead ----------------------------------------------------
sec = doc.sections[0]
hp = sec.header.paragraphs[0]
hr = hp.add_run("THE CFD ME   |   Tucson, Arizona   |   AZ PE #48213   |   CFDME-2025-041 rev A"); hr.bold = True; hr.font.size = Pt(9)
hp2 = sec.header.add_paragraph(); r = hp2.add_run("The CFD Mechanical Engineer, LLC  ·  4820 E River Rd, Suite 220, Tucson, AZ 85718  ·  +1 (520) 555-0142"); r.font.size = Pt(8)
fp = sec.footer.paragraphs[0]
fr = fp.add_run("File: CFDME-2025-041_transient_solve_disposition_revA.docx   |   rev A   |   10/10/2025   |   Firm-internal technical note. DRAFT – FOR SIGNATURE. "
                "CFD thermal analysis only. Fire-resistance rating certified separately by others."); fr.font.size = Pt(7.5)

P("DRAFT – FOR SIGNATURE (not valid until signed by G. Selby, PE and M. Falk, PE)", bold=True, size=10)
P("TECHNICAL NOTE — DISPOSITION OF STEADY-SOLVE ATTEMPT 3 AND AUTHORIZATION OF TRANSIENT LES RUN", bold=True, size=13)
TBL([
    ["Project", "CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1 (Ocotillo desert-fire case)"],
    ["Client", "Ocotillo Additive Structures (no client distribution of this note)"],
    ["Subject", "Disposition of Mulshi Simulation Labs steady-solve attempt 3 (SLURM job 41304, borrego, 10/09/2025); authorization of the transient fireFoam LES run; solver wall-clock projection"],
    ["To", "Sartaj Bhatia and Ananya Deshmukh, Mulshi Simulation Labs; Renata Ellsworth, CFD Engineer; project file"],
    ["Prepared / authorized by", "Gordon Selby, PE — Owner & Principal Engineer, AZ PE #48213"],
    ["Reviewer", "Marguerite Falk, PE — Technical Director & Reviewing Engineer, AZ PE #42798"],
    ["Date", "10/10/2025"],
    ["Revision / status", "rev A (first issue) — DRAFT – FOR SIGNATURE until signed by Gordon Selby, PE and Marguerite Falk, PE"],
    ["Governing documents", "CFD Modeling Standards — Fire & Buoyant Flows rev 4 (eff. 08/15/2025) ['Modeling Std']; QA Verification Standard — Mesh & Resolution rev 3 (eff. 07/01/2025) ['QA Std']; Units and Conversions SOP rev 2; firm reference dictionary Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt ['reference dictionary']; M. Falk runtime projection basis e-mail 10/09/2025 18:05 ['projection basis']; SOW CFDME-2025-041-SOW-01 signed 10/08/2025"],
], widths=[4.2, 12.8], header=False)

# ---------------- 1 disposition summary -----------------------------------------
H("1. Disposition (summary)")
P("DISPOSITION: ATTEMPT 3 REJECTED — NON-CONFORMING. A FOURTH STEADY ATTEMPT IS NOT AUTHORIZED. "
  "No further steady, SIMPLE, RANS or pseudo-time 'bring-up' solve of this case shall be run under the CFDME project number.", bold=True)
B(f"The residual plateau in attempt 3 is the physical puffing mode of the plume, not a numerical limit cycle. Expected (Modeling Std §4, D = 3.00 m): f = {f:.2f} Hz, period = {T:.2f} s. "
  f"Observed (attempt-3 log, probe 0 at x = 1.50 m, z = 8.00 m): period ≈ {T_obs:.2f} s, i.e. f ≈ {f_obs:.2f} Hz. "
  f"Agreement: observed period {abs(dT_pct):.2f} % shorter / observed frequency {df_pct:.2f} % higher than the correlation (0.00 % at the two-decimal reporting precision).")
B("A steady solution does not exist for this problem. Modeling Std §4: 'no time-invariant flow field exists that any residual-tolerance schedule can converge to.' "
  "All three Mulshi recommendations for a fourth attempt (lower U under-relaxation 0.3 → 0.2; tighten p tolerance to 1e-8; loosen Ux to 1e-3 and p to 1e-4 and use the cycle-averaged field) are rejected.")
B(f"Authorized instead: one transient fireFoam LES run, as a multi-region conjugate heat transfer case (Modeling Std §6), on the revC production mesh re-issued with the §6 tie refinement and one solid region per tie (NC-8) with the time-control block in §5 "
  f"(adjustTimeStep yes, maxCo 0.9, maxDeltaT 0.01 s, writeControl adjustableRunTime, writeInterval {wi:.4f} s, endTime {et:.2f} s), with the physics rebuilt from the firm reference library per §4 corrective actions. "
  "The authorization is for SOW case 3.1-B (240°, 8.0 m/s at Zref 6.096 m = 20 ft), the case the delivered inlet represents; the other five cases follow on the same dictionaries with only the inlet changed, after the first run's checks in §6 close.")
B(f"Solver wall clock, computed on the arithmetic of the projection basis: {hm(case_min)} per case and {hm(mat_min)} for the 6-case matrix. "
  "The projection basis is NOT met (rate not from the production grid, core count not fixed, queue exclusion unconfirmed), so this figure is not a firm projection; it is an unconfirmed lower bound for internal planning comparison only and shall not be quoted to the client, priced, or scheduled against (§8).")
B(f"Attempt 3 consumed 6 h 41 min solver wall clock on 64 cores (424.3 CPU-h) — {ratio:.2f}× the computed wall clock of one authorized case ({hm(a3_min - case_min)} more). "
  "Nothing of it is usable as a result or initial condition; only diagnostic information carries (§9).")

# ---------------- 2 plateau ----------------------------------------------------------
H("2. What the residual plateau is")
P("Record (Case/logs/log.solve_20251009_attempt3.txt): residuals decayed smoothly to about outer iteration 400; from there the Ux initial residual oscillated in the band 3e-4 to 8e-4 (dimensionless) and the p initial residual in 2e-5 to 3e-5. "
  "The operator note after iteration 600 and the closing narrative report probe 0 (plume centreline, x = 1.50 m, y = 0.00 m, z = 8.00 m) oscillating in T and Uz with the same period, about 1.15 s, with amplitudes ≈ 40 K peak-to-peak (T) and ≈ 2.4 m/s peak-to-peak (Uz). "
  "Mulshi read this as 'an under-relaxation / coupling artifact' and 'convergence stalling'. That reading is wrong.")
TBL([
    ["Quantity", "Expected (Cetegen–Ahmed, Modeling Std §4)", "Attempt 3 (log)", "Difference"],
    ["Source diameter D", "3.00 m (scoping memo §5; firm worked example)", "3.00 m segment", "—"],
    ["Puffing frequency", f"f = 1.5·D^(-1/2) = 1.5 × 3.00^(-1/2) = {f:.2f} Hz", f"≈ {f_obs:.2f} Hz (= 1/1.15 s)", f"+{df_pct:.2f} % (observed higher)"],
    ["Puffing period", f"1/f = {T:.2f} s", f"≈ {T_obs:.2f} s", f"{dT_pct:.2f} % (observed shorter)"],
    ["Study grids (cross-check)", "—", "coarse 1.14 s; medium 1.15 s; fine 1.15 s (three_grid_study_outputs.txt)", "fine: −0.41 %"],
], widths=[3.2, 5.6, 5.0, 3.2])
P("Percentages are computed from unrounded values (expected period 1/f before rounding to 1.15 s); all reported frequencies and periods are to two decimals.", italic=True, size=8)
P(f"Conclusion: the plateau frequency matches the plume's deterministic puffing frequency to within {abs(dT_pct):.2f} % in period (0.00 % at two decimals) and is reproduced by all three transient study grids. "
  "Under Modeling Std §4 the oscillation 'is a physical property of the plume, not a numerical artefact' and is 'the signature of physically-resolved plume dynamics'. The steady outer loop is trying to remove a real flow mode; it cannot.")
P("Reliability caveat on the observed value (flagged, not used to change the conclusion): the log quotes the period as '~1150 outer iterations, equivalent to 1.15 s of the internal pseudo-time'. "
  "With deltaT 0.01 s in the controlDict on file, 1150 iterations would be 11.50 s, and with 'time interpreted as iteration count' it is not physical time at all. The estimate also came from 'the last 200 residual samples' while the plateau lasted only ~400 iterations (iterations 400–800), a window shorter than the 1150-iteration period claimed. "
  "The 1.15 s figure therefore rests on the probe-function time stamp, not on the iteration count; the confirmation of the 1.15 s mode that this note relies on is the independent transient study (1.14 s / 1.15 s / 1.15 s). A steady run's 'period' has no physical time base and is not reportable.")

# ---------------- 3 steady solution -------------------------------------------------------
H("3. Does a steady solution exist?")
P("No. Modeling Std §4: 'Because the plume oscillates at a finite, deterministic, physical frequency, no time-invariant flow field exists that any residual-tolerance schedule can converge to.' "
  "The regime is mixed convection (Fr = u/√(g·D) = 0.92, 1.47, 2.21 at 5, 8, 12 m/s with D = 3.00 m, recomputed; the scoping memo §4 rounds the 8 m/s value to 1.48; Modeling Std §2 firm-level call for the Sonoran envelope), which must be solved as a wind-forced, buoyancy-reacting transient problem with the full fireFoam package (§2–§3). "
  "Modeling Std §3.6 forbids any steady RANS buoyant configuration in scope of the standard. Consequences:")
B("Fourth steady attempt: not authorized. Recommendation 1 (U under-relaxation 0.3 → 0.2) — rejected: relaxation changes the path, not the absence of a fixed point. "
  "Recommendation 2 (p absolute tolerance 1e-8, more GAMG sweeps) — rejected: the oscillation is in the probe fields at the puffing period, not pressure-solver noise. "
  "Recommendation 3 (loosen Ux to 1e-3, p to 1e-4, accept the cycle-averaged field as initial condition) — rejected: a tolerance schedule cannot make a non-existent steady state exist, and the field is a k-epsilon RANS field (see §4) that may not seed an LES.")
B("The two in-run tolerance relaxations (Ux 1e-5 → 1e-4 at iteration 500; p 1e-6 → 1e-5 at iteration 700, via residualControlOverride.dict) were made without written approval and still did not achieve convergence; they are recorded as non-conformance NC-3.")

exec(open("/filesystem/work/build2.py").read())
