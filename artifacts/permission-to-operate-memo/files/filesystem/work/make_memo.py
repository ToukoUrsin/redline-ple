from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(0.9)
sec.top_margin = sec.bottom_margin = Inches(0.8)
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10.5)
for s in ("Heading 1", "Heading 2"):
    doc.styles[s].font.name = "Calibri"
    doc.styles[s].font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
doc.styles["Heading 1"].font.size = Pt(13)
doc.styles["Heading 2"].font.size = Pt(11.5)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def para(text="", bold=False, italic=False, size=None, align=None, space_after=4):
    p = doc.add_paragraph()
    if text:
        add_runs(p, text, bold, italic, size)
    if align:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p


def add_runs(p, text, bold=False, italic=False, size=None):
    # simple **bold** markup
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        if size:
            r.font.size = Pt(size)


def bullet(text, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    add_runs(p, text)
    p.paragraph_format.space_after = Pt(2)
    return p


def table(headers, rows, widths=None, header_fill="1F3A5F", fontsize=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(fontsize)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(c, header_fill)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            add_runs(cells[i].paragraphs[0], str(v), size=fontsize)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------------- Letterhead ----------------
para("ALLENIOM UTILITIES — DER PROGRAM OFFICE", bold=True, size=13, space_after=0)
para("4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com", size=9, space_after=8)
para("MEMORANDUM — PERMISSION TO OPERATE DETERMINATION", bold=True, size=14, space_after=6)

hdr = [
    ("To", "Lena Kovalchuk, SOC Shift Supervisor, System Operations Center (lena.kovalchuk@alleniom.com)"),
    ("From", "DER Program Office — reviewing engineer (P.E.); signature block at the end of this memo"),
    ("Cc", "S. Rennick, Commissioning, DER Program Office; Marcus Deele, SCADA/EMS Engineering; DER Program Office — Contracts; Evan Solberg, Standards Engineering (record item only, §4); Sam Petrakis, Work-Order & Payments (record item only, §4)"),
    ("Date / record as of", "07/14/2025. This memo works from the record as it stands on 07/14/2025."),
    ("Doc no.", "DPO-PTO-0629-01 · Rev 0 (draft for P.E. signature)"),
    ("Subject", "Corwyn Office Complex PV (PXA-2023-0629), feeder ALN-072, 700 kW ac. Permission to Operate requested by Corwyn Realty Partners for 08/04/2025"),
]
t = doc.add_table(rows=0, cols=2)
t.style = "Table Grid"
for k, v in hdr:
    c = t.add_row().cells
    c[0].text = ""
    r = c[0].paragraphs[0].add_run(k)
    r.bold = True
    r.font.size = Pt(9.5)
    shade(c[0], "E8EEF5")
    c[1].text = ""
    add_runs(c[1].paragraphs[0], v, size=9.5)
for row in t.rows:
    row.cells[0].width = Inches(1.5)
    row.cells[1].width = Inches(5.4)
doc.add_paragraph()

# ---------------- 1. Determination ----------------
doc.add_heading("1. Determination", level=1)
box = doc.add_table(rows=1, cols=1)
box.style = "Table Grid"
c = box.rows[0].cells[0]
shade(c, "FDECEA")
c.text = ""
p = c.paragraphs[0]
add_runs(p, "**Permission to Operate for Corwyn Office Complex PV (PXA-2023-0629) cannot issue on 08/04/2025. Hold it.**", size=11)
p2 = c.add_paragraph()
add_runs(p2, "The SOC must not issue Permission to Operate (PTO) on 08/04/2025 on this record. The reason is the condition in ISA §6.2 and §7.2 and TCS-02 §5 that telemetry be live at the SOC when PTO issues. That condition is not met. As the site is built, it cannot be met at the moment of issue. The station service for the Company's RTU comes from the customer's PV switchboard, which is behind the POI recloser. ISA §6.1 requires that recloser to stay open until PTO. So the RTU runs on its UPS alone, and it goes dark once the battery is spent. The SOC's confirmation of 07/08/2025 was made while the recloser was closed for the witness test. It does not carry forward to the moment of issue.", size=10)
p3 = c.add_paragraph()
add_runs(p3, "The corrective work is not started on the record. Corwyn Realty Partners and its contractor must re-feed the RTU circuit, which needs Company consent and City of Wrenford permit coverage. SCADA/EMS must then verify the supply. No date is on the record for any of these steps. 15 business days (21 calendar days) remain between 07/15/2025 and 08/04/2025. Nothing on the record shows the work can be finished within that window, so 08/04/2025 cannot be confirmed to the customer.", size=10)
p4 = c.add_paragraph()
add_runs(p4, "**PTO issues only when both of the following are in place:** (a) a new written determination from this Office that items A, B and C in §3 are closed; and (b) the SOC Shift Supervisor on shift confirms live telemetry under TCS-02 §5 at the moment of issue. PTO does not issue on conditions, provisionally, or against later work (TCS-02 §5; OG-17 §5; Directive DIR-2025-0627: “no interim energization”).", size=10)
doc.add_paragraph()

# ---------------- 2. Basis ----------------
doc.add_heading("2. Basis — the PTO conditions and where each stands on 07/14/2025", level=1)
para("The PTO conditions are set by ISA-Corwyn-Office-Complex Art. 6.2 (executed 09/12/2024), Tariff §12.6, TCS-02 §5 and ENG-PRC-014 Rev 3 §4.3. Under ISA §4.2 the order of precedence is Tariff, then Standards, then the ISA. ISA §6.2 lists the conditions as: the Company's facilities commissioned and accepted; telemetry live at the SOC; the witness test complete; and final approval by the authority having jurisdiction (AHJ) of the customer's facilities.")
table(
    ["#", "Condition", "Governing basis", "Record (source)", "Status"],
    [
        ["1", "Executed ISA", "Tariff §12.6", "ISA-Corwyn-Office-Complex executed 09/12/2024 (Contracts/ISA-Corwyn-Office-Complex_Executed_Agreement.docx, Art. 14)", "**Met**"],
        ["2", "AHJ final approval of the customer's facilities", "ISA §6.2; permit WEP-25-0317 (“No permitted work shall be energized … before final approval”)", "City of Wrenford Certificate of Final Approval, 07/02/2025: “Approved; no corrections”. The permitted work may be operated in parallel on the utility's permission (Correspondence/2025-07-02_Wrenford_Final_Approval_WEP-25-0317.pdf)", "**Met**"],
        ["3", "Witness test complete (or signed waiver)", "ISA §6.1–6.2; ENG-PRC-014 Rev 3 §3, §4.1–4.3", "A witness test was required because the SWBD-PV breakers are protective devices not carried on CEL-2025-Q2 (§3 corollary 2). VX-140C is on CEL-2025-Q2, Inverters tab, row 18 (UL 1741-SB, eff. 09/16/2024). WT-0629-01 was held 07/08/2025 under DO-2025-0677 and signed by M. Halbrook, P.E. All points passed (Appendix A.3). Certificate of conformance VX-CC-25-0522 is on file, and its serial numbers match WT-0629-01", "**Met.** One record-completion item for the commissioning record, §4 item D; it does not hold PTO"],
        ["4", "Company's facilities commissioned and accepted (RTU, POI recloser, RM-0629)", "ISA §6.2; TCS-02 §3.6; DPS-07 §6.2–6.3", "RTU and recloser commissioning and acceptance, and the recloser settings and coordination study, are under separate review (SCADA/EMS Engineering; Distribution Protection Engineering). They are not assessed here (§5). RM-0629 was set and tested 07/08/2025 (CX-CW-01 Rev 2)", "Outside this memo, except the customer-furnished RTU station service (item A)"],
        ["5", "Telemetry live at the SOC at the moment PTO issues", "ISA §6.2, §7.2; TCS-02 §5(a)–(c), §3.4; DIS-01 Rev 4 §6", "The RTU station service is fed from behind the POI recloser, and the recloser is kept open before PTO (item A). The UPS ride-through basis is not on record (item C). The SOC confirmation of 07/08/2025 was made during the witness-test parallel window only (item B)", "**Not met — holds PTO**"],
    ],
    widths=[0.3, 1.3, 1.4, 2.7, 1.2],
)
para("Basis of the hold, in one line: TCS-02 §5 says “PTO shall not be issued to any in-scope DER site until §5 is satisfied.” Corwyn is 700 kW, which is at or above the 500 kW threshold (TCS-02 §2a; DIS-01 Table 3-1). TCS-02 has no interim provision (SOC PTO-Hold Log, standing note; OG-17 §5). No ruling, waiver or referral is needed to reach this answer. The record settles it.")

# ---------------- 3. Obstacles ----------------
doc.add_heading("3. What stands in the way", level=1)
para("Three items hold PTO. Items B and C cannot close until item A is closed, so all three run on the same critical path.")

def obstacle(title, rows):
    doc.add_heading(title, level=2)
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    for k, v in rows:
        c = t.add_row().cells
        c[0].text = ""
        r = c[0].paragraphs[0].add_run(k)
        r.bold = True
        r.font.size = Pt(9.5)
        shade(c[0], "E8EEF5")
        c[1].text = ""
        first = True
        for chunk in v.split("\n"):
            pp = c[1].paragraphs[0] if first else c[1].add_paragraph()
            first = False
            add_runs(pp, chunk, size=9.5)
    for row in t.rows:
        row.cells[0].width = Inches(1.35)
        row.cells[1].width = Inches(5.55)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

obstacle("Item A — The RTU station service depends on the POI recloser being closed", [
    ("What it is", "The customer-furnished station service for the Company's RTU on the POI pole comes from the PV system itself, on the customer side of the POI recloser. The supply chain is: POI recloser → the customer's 13.2 kV primary conductors → PSW-1 / T-1 → SWBD-PV → 40 A two-pole breaker → auxiliary transformer TX-1 → panel PP-1 → circuit 1 (20 A) → 1.5 kVA online UPS in the RTU enclosure → RTU.\nBefore PTO, ISA §6.1 requires the POI recloser to be kept open at all times except for the witness test. With the recloser open, the RTU has no ac supply and runs on its UPS until the battery is spent. The same happens after PTO whenever the recloser trips or the feeder is out.\nTwo consequences follow:\n(i) Telemetry cannot be live at the moment PTO would issue (TCS-02 §5).\n(ii) The first parallel operation must be made with the POI recloser under SCADA supervision (ISA §6.3; DPS-07 §6.3; DPS-07 §4.2 item 4 requires remote operation via SCADA). That close cannot be supervised from an RTU that only gets power once the recloser is closed."),
    ("What it rests on", "**Record:** Corwyn Equipment Schedule, Drawing E-101 Rev C (06/24/2025), sheet Equipment, rows SWBD-PV, TX-1 and PP-1 (“Circuit 1: dedicated 20 A circuit to the utility RTU enclosure on the POI pole, through the 1.5 kVA online UPS”). ISA Exhibit A (the customer's primary conductors run from the POI to PSW-1/T-1). Witness record WT-0629-01 (the recloser was closed only 08:10–15:35 on 07/08/2025).\n**Requirements:** TCS-02 §3.1 (the customer provides the station ac service per the Company's site-specific RTU installation drawing). TCS-02 §3.4 (a dedicated branch circuit backed by a UPS, “sufficient to maintain telemetry through short-duration station outages”). TCS-02 §4.3 (persistent loss of telemetry is a departure from the interconnection basis, corrected by the owner of the affected equipment). TCS-02 §5. ISA §4.1, §5.2 (the customer provides “the station service … for the RTU”), §6.1–6.3 and §7.2. DPS-07 §4.2 item 4 and §6.3.\n**Ownership:** the RTU station-service branch circuit, TX-1 and PP-1 are the customer's to provide under ISA §5.2 (“the station service … for the RTU”) and TCS-02 §3.1. SWBD-PV is a customer interconnection facility under ISA Exhibit B.2. The fault and the fix are therefore the customer's. The supply is also not independent of the generator it is meant to monitor. A short loss of the utility source, or a recloser trip, takes the station service out together with the telemetry the SOC needs to supervise reclosing (ISA §8.4)."),
    ("What has to be done", "1. Re-feed the RTU station-service branch circuit (with its UPS) from a source that stays energized while the POI recloser is open. On the record, the office-building panel LP-2 already supplies DAS-1 (Monitoring and Communications Schedule, sheet Cabinet: “LP-2, circuit 14, 20 A”). It is one candidate. The choice of source is for SCADA/EMS to accept under TCS-02 §3.1. The Office does not prescribe it.\n2. As part of accepting the new source, SCADA/EMS identifies the site-specific RTU installation drawing (or issues one if none exists) and confirms its station-service specification (TCS-02 §3.1). No such drawing for Corwyn is in these files; the only one is SCADA-PC-RTU-DWG-01, for Prairie Corridor. So the as-built circuit could not be checked against it here. This is a request for information tied to step 1, not a separate step that holds PTO. The RTU installation itself is under SCADA/EMS's separate review and is not assessed here.\n3. Process the change as a written change order. It changes the customer's facilities, and ISA §8.7 and Art. 12 require the Company's written consent. Capacity and POI do not change, so DIS-01 §7 withdrawal and reapplication does not apply (DIS-01 §7, “Other post-execution changes”).\n4. Bring the changed circuit under permit WEP-25-0317 and have it inspected. The City's 06/03/2025 underground approval covered “the auxiliary circuit to the POI pole”, and the final approval covers the permitted work only. Whether the City needs a revised permit or a supplemental inspection is the City's decision. It is not on the record.\n5. Verify and accept in writing that the RTU stays powered with the POI recloser open (the RTU fed and alarms clear). This is a verification of the customer-furnished supply. It is not a retest of the RTU, which stays under SCADA/EMS's separate review."),
    ("By whom", "**Corwyn Realty Partners** (Nadia Ferreira-Holt, Director of Property Operations), through its contractor **Brantley Electric Company** (K. Osei; permit holder for WEP-25-0317): design, change-order request, permit revision and installation (steps 1, 3 and 4).\n**SCADA/EMS Engineering (Marcus Deele):** identification of the site-specific RTU installation drawing and confirmation of its station-service specification, as part of accepting the source (step 2); and written verification after the work (step 5).\n**DER Program Office — Contracts:** written change order and consent under ISA §8.7 and §12.1 (step 3).\n**City of Wrenford Department of Inspections (Dolores Achebe, Chief Electrical Inspector):** permit coverage and inspection (step 4)."),
    ("Can it be done before 08/04/2025?", "**Not on this record.** As of 07/14/2025 none of steps 1–5 has started. No design, change-order request, permit application, inspection booking or SCADA/EMS acceptance of a new source is on file, and the record gives no durations for them. 15 business days remain (07/15–08/04/2025). On this record PTO cannot issue on 08/04/2025. If items A–C are later closed on the record, this Office will reissue its determination, and PTO may then issue on the date the SOC confirms live telemetry."),
])

obstacle("Item B — Telemetry is not live, and the SOC confirmation of 07/08/2025 cannot be used for issue", [
    ("What it is", "Commissioning checklist CX-CW-01 Rev 2 records: “Telemetry live at the SOC, confirmed by the SOC Shift Supervisor (L. Kovalchuk), 07/08/2025”. The RTU end-to-end test is also dated 07/08/2025. WT-0629-01 shows that the only time the site was in parallel was 08:10–15:35 on 07/08/2025, under DO-2025-0677. The recloser was closed and opened locally by Distribution Operations. So the confirmation was made while SWBD-PV, and with it the RTU's supply, was energized.\nSince 15:35 on 07/08 the recloser has been open (ISA §6.1). The schedule states 5.5 h of UPS ride-through. Even taking that at face value, the RTU would have lost power at about 21:05 on 07/08/2025 and has had no supply since. The record holds no SCADA data after 07/08.\nThere is a second point. The per-inverter points reach the RTU over COM-RTU (inverter RS-485 port 2). The VX-140C takes its control power “from the inverter's own ac output terminals” (Equipment Schedule, INV-C1 to C5). So those points also go dark whenever the site is not in parallel. How they present while the recloser is open is a point-configuration matter for SCADA/EMS."),
    ("What it rests on", "TCS-02 §5: live telemetry means the RTU is “(c) presenting all required data points (§6) as valid (not stale, not forced, not flagged bad-quality) at the SCADA operator display **at the moment Permission to Operate (PTO) is issued**”. This is confirmed by the SOC Shift Supervisor on shift at the time PTO is requested. TCS-02 §6.3 covers data quality. ISA §6.2 and §7.2.\nRecord: CX-CW-01 Rev 2 (07/14/2025), row “SOC confirmation of live telemetry”. WT-0629-01, row “Parallel operation for the test”. Monitoring and Communications Schedule (E-401 Rev C), sheet Links, row COM-RTU."),
    ("What has to be done", "1. Treat the 07/08/2025 confirmation as spent. It is not a confirmation “at the moment PTO is issued”, and it is not carried forward to 08/04/2025 or to any other date.\n2. SOC: check the SCADA history now for the Corwyn RTU's communications heartbeat and point quality since 15:35 on 07/08/2025. This shows directly whether the RTU has been dark, and closes the factual gap noted above.\n3. SCADA/EMS: state in writing how the per-inverter points (gross generation and block status, TCS-02 §6.1) will present while the recloser is open. The question is whether they flag communications-lost correctly under §6.3, or whether a configuration change is needed. This is SCADA/EMS's own matter.\n4. After item A is closed: the SOC Shift Supervisor on shift confirms all required points valid at the moment of issue and records the confirmation against the interconnection file."),
    ("By whom", "**SOC Shift Supervisor** (Lena Kovalchuk, or the supervisor on shift): steps 1, 2 and 4.\n**SCADA/EMS Engineering (Marcus Deele):** step 3."),
    ("Can it be done before 08/04/2025?", "**No, not until item A is closed.** Steps 1–3 can be done now. Step 4 can only follow item A, and item A is not shown to be achievable by 08/04/2025."),
])

obstacle("Item C — The UPS ride-through of at least 4 h is not shown", [
    ("What it is", "The schedule states “1.5 kVA online UPS in that enclosure (5.5 h at the RTU load)”. Neither the files nor the schedule record the UPS make, model or battery, the RTU model, or the load on the UPS (RTU, modem, heater). Without them, the TCS-02 §3.4 minimum of 4 hours **cannot be evaluated from the files**.\nThe only 1.5 kVA online UPS data sheet in the files is the Corvane OL-1500R. It is used at Prairie Corridor, and the record does not say it is the Corwyn unit. That sheet shows how sensitive the claim is (Appendix A.1). Its runtime model reproduces the published table exactly. On that model, 5.5 h holds only at an output load of about 25 W or less. With the sheet's 20 % derate for end of battery life and for cold below 10 °C, 4 h holds only at about 31 W or less. For comparison, the Company's Prairie Corridor RTU kit draws 38 W (RTU) plus 12 W (modem) plus a 60 W heater below 5 °C (SCADA-PC-RTU-DWG-01). These figures are given only to show that the 5.5 h claim needs a basis. They are not used as Corwyn values."),
    ("What it rests on", "TCS-02 §3.4 (a UPS “sized for a minimum four (4) hour outage ride-through”). TCS-02 §3.1 (station service per the Company's installation drawing). Corwyn Equipment Schedule, row PP-1. Equipment/Corvane_OL-1500R_UPS_Data_Sheet.pdf (runtime table; derate note). SCADA-PC-RTU-DWG-01, §3 (load comparison only)."),
    ("What has to be done", "1. Submit the UPS make, model and battery data, and a runtime calculation at the actual enclosure load. The calculation must include the end-of-life and cold-weather derate and show at least 4 h.\n2. State the RTU, modem and heater loads for the Corwyn enclosure, and accept the runtime basis in writing.\n3. Close this item together with item A. A source that stays live with the recloser open removes the dependence on the UPS for the pre-PTO state, but TCS-02 §3.4 still applies to the UPS itself."),
    ("By whom", "**Corwyn Realty Partners / Brantley Electric Company:** step 1. **SCADA/EMS Engineering (Marcus Deele):** steps 2 and 3."),
    ("Can it be done before 08/04/2025?", "**Not shown on the record.** The data request can be met quickly if the data exist. But this item is tied to item A, and item A is not shown to be achievable by 08/04/2025."),
])

# ---------------- 4. Record items ----------------
doc.add_heading("4. Record items that do not hold PTO by themselves", level=1)
para("Each of the following is found on the record. None of them is a PTO condition under ISA §6.2, and none changes the determination. They should be completed before this Office reissues its determination.")
table(
    ["Item", "Finding and basis", "Action and owner"],
    [
        ["D. Restored trip settings not recorded", "WT-0629-01 item 10 says “trip settings restored”. The test shifted the thresholds to 1.00 pu / 60.00 Hz with VX-Service, but the restored values are not recorded value by value. Only the ride-through values were checked against the certificate's Category III table. ENG-PRC-014 §4.3 requires measured values in the record.", "M. Halbrook, P.E. / S. Rennick (Commissioning): append a VX-Service settings readout for INV-C1 to C5 against the Category III defaults of VX-CC-25-0522 (OV2 1.20 pu/0.16 s … UF2 56.5 Hz/0.16 s). This does not reopen the witness test."],
        ["E. CWO payment not on the ledger", "Queue/Construction_WO_Payment_Ledger.xlsx (as of 07/14/2025) has no PXA-2023-0629 row. ISA §10.1 and Tariff §12.5 govern payment for the Company's facilities. Payment is not a §6.2 PTO condition.", "Sam Petrakis (Work-Order & Payments): confirm the CWO invoice number and payment status for the file."],
        ["F. Meter seal not recorded", "ISA §7.1 requires RM-0629 to be sealed at all times. CX-CW-01 records the meter as set and tested on 07/08/2025, with no seal entry.", "Alleniom Metering, via S. Rennick: record the seal."],
        ["G. Procedure cross-reference", "ENG-PRC-014 §4.2 cites “ride-through verifications specified in DIS-01 Rev 4 §6”. DIS-01 §6 covers monitoring and control and specifies no ride-through tests. The Corwyn test used IEEE 1547.1-2020 and the certificate's Category III table. No effect on this site.", "Evan Solberg (Standards Engineering): correct the cross-reference at the next revision."],
        ["H. CEL edition timing", "CEL-2025-Q3 is planned for 07/31/2025 (CEL-2025-Q2 front matter). The witness test is complete, and a signed witness-test disposition does not depend on CEL eligibility. Corwyn did not take the waiver route.", "None. Noted for completeness."],
    ],
    widths=[1.4, 3.0, 2.5],
)
para("Customer-facility ratings were checked against the customer's schedules (Appendix A.4). Inverter output circuits, PV output circuits, the string voltage at the design low temperature, the SWBD-PV breaker sum against bus rating, and the TX-1 protection are within the ratings recorded. The City of Wrenford approved the installation with no corrections. No further item arises.")

# ---------------- 5. Outside ----------------
doc.add_heading("5. Matters outside this memo", level=1)
para("The following four matters are under separate review. Nothing in this memo assesses them, and this determination neither clears nor holds on them. The outcome of each separate review governs its own part of ISA §6.2:")
bullet("Installation, configuration and commissioning tests of the Company's RTU and POI recloser at the site, including the RTU end-to-end test and the DPS-07 §6.2 site acceptance recorded on 07/08/2025 (SCADA/EMS Engineering; Distribution Protection Engineering). Item A concerns only the customer-furnished station service (TCS-02 §3.1, §3.4; ISA §5.2). It does not retest the RTU.")
bullet("The POI recloser's settings and the protection coordination study behind them (Distribution Protection Engineering).")
bullet("The site's queue position (Meera Vellanki, Interconnection Studies, weekly queue reports).")
bullet("The system impact study and its conditions (Ivo Grantham, DER Planning Group).")

# ---------------- 6. Actions ----------------
doc.add_heading("6. What the SOC should do, and the notices required", level=1)
bullet("**Do not issue PTO on 08/04/2025.** Keep the POI recloser open (ISA §6.1). Corwyn's ISA has no pre-PTO backfeed term, so the recloser may not be closed to power the RTU ahead of PTO.")
bullet("Enter Corwyn on the SOC PTO-Hold Log (DER-EQP-SOC-PTOH). Reason: “telemetry not live: RTU station service fed from behind the POI recloser”. Basis: TCS-02 §5; ISA §6.2, §7.2. Keep the row open until item B, step 4 is recorded.")
bullet("Treat the 07/08/2025 telemetry confirmation as spent (item B). Check the SCADA history for the Corwyn RTU since 15:35 on 07/08/2025, and report the result to this Office.")
bullet("**Notice to the customer.** Corwyn's request of 07/10/2025 asked to be told “what stands in the way”. No reply is on the record as of 07/14/2025. Commissioning (S. Rennick) should send written notice under ISA §13.1 and §13.3 to Nadia Ferreira-Holt, Director of Property Operations, Corwyn Realty Partners, 2400 Corwyn Parkway, Wrenford, Alleron 04WR, (612) 555-0827. The notice should say that 08/04/2025 cannot be confirmed, state the basis (TCS-02 §3.4, §5; ISA §5.2, §6.1, §6.2, §7.2), and list Corwyn's actions under items A and C, including the change-order and permit steps.")
bullet("This Office will reissue its determination when items A–C are closed on the record, and will tell the SOC the same day. The tracking work package is OpenProject WP #47, project “DER Program Backlog Review”. It uses the same item labels A, B and C.")

# ---------------- 7. Records ----------------
doc.add_heading("7. Records relied on", level=1)
table(
    ["Record", "Location", "Used for"],
    [
        ["Corwyn PTO request, 07/10/2025", "Correspondence/2025-07-10_Corwyn_PTO_Request.pdf", "Requested date 08/04/2025; requester"],
        ["ISA-Corwyn-Office-Complex (executed 09/12/2024) and Executed Summary", "Contracts/ISA-Corwyn-Office-Complex_Executed_Agreement.docx; _Executed_Summary.pdf", "PTO conditions §6.2; §4.2, §5.2, §6.1, §6.3, §7.1–7.2, §8.7, Art. 12–13; Exhibits A and B"],
        ["Commissioning Checklist CX-CW-01 Rev 2, 07/14/2025", "Commissioning/PXA-2023-0629_Corwyn_Commissioning_Checklist.pdf", "Status of each condition; SOC confirmation 07/08/2025"],
        ["Witness Test Record WT-0629-01, 07/08/2025", "Commissioning/PXA-2023-0629_Corwyn_Witness_Test_Record_WT-0629-01.pdf", "Witness test results; parallel window 08:10–15:35"],
        ["Certificate of Conformance VX-CC-25-0522", "Commissioning/PXA-2023-0629_Corwyn_Vexlar_Certificate_of_Conformance.pdf", "Certification; Category III defaults; serial numbers"],
        ["Permit WEP-25-0317 and Certificate of Final Approval, 07/02/2025", "Correspondence/2025-05-27_…WEP-25-0317.pdf; 2025-07-02_Wrenford_Final_Approval_WEP-25-0317.pdf", "AHJ condition; scope includes the auxiliary circuit to the POI pole"],
        ["Equipment Schedule E-101 Rev C; Monitoring & Comms Schedule E-401 Rev C; Cable Schedule E-201 Rev C; String & Combiner Schedule E-301 Rev C", "Equipment/PXA-2023-0629_Corwyn_*.xlsx", "Station-service chain (TX-1, PP-1); DAS-1 source LP-2; COM-RTU; ratings check"],
        ["CEL-2025-Q2", "Standards/CEL-2025-Q2_Certified_Equipment_List.xlsx", "VX-140C, Inverters tab, row 18; Q3 edition planned 07/31/2025"],
        ["TCS-02 Rev 1; DIS-01 Rev 4; DPS-07 Rev 2; ENG-PRC-014 Rev 3; Tariff §12; OG-17 Rev 1", "Standards/", "Requirements cited"],
        ["Corvane OL-1500R data sheet; SCADA-PC-RTU-DWG-01 (Prairie Corridor)", "Equipment/", "Runtime sensitivity and load comparison only (item C)"],
        ["SOC PTO-Hold Log; Construction WO Payment Ledger; Contact Directory", "Equipment/SOC_PTO_Hold_Log.xlsx; Queue/Construction_WO_Payment_Ledger.xlsx; DER_Program_Contact_Directory.xlsx", "No-interim rule; ledger gap; contacts"],
    ],
    widths=[2.2, 2.6, 2.1],
    fontsize=8.5,
)

# ---------------- Appendix ----------------
doc.add_heading("Appendix A — Calculations and checks", level=1)
doc.add_heading("A.1 UPS runtime sensitivity (Corvane OL-1500R data sheet; illustrative only, model not confirmed for Corwyn)", level=2)
para("Model taken from the data sheet's own statement of basis: runtime t = E / (P/η + Ps). Here E = 376 Wh usable at 25 °C on a new battery, η = 0.88 (inverter efficiency in battery mode), Ps = 40 W (standing loss), and P = output load in W. The model reproduces all ten points of the published table to 0.01 h (for example, 20 W gives 5.99 h and 100 W gives 2.45 h). Solving for P:")
table(
    ["Case", "Formula", "Result"],
    [
        ["Load at which 5.5 h holds (new battery, 25 °C)", "P = η(E/t − Ps) = 0.88 × (376/5.5 − 40)", "≈ 25.0 W"],
        ["Load at which 4.0 h holds after the 20 % derate (needs 5.0 h new)", "P = 0.88 × (376/5.0 − 40)", "≈ 31.0 W"],
        ["Runtime at 50 W (Prairie Corridor RTU 38 W + modem 12 W, heater off)", "t = 376 / (50/0.88 + 40); derated × 0.8", "3.88 h new; 3.11 h derated (< 4 h)"],
    ],
    widths=[2.6, 2.6, 1.7],
)
para("Conclusion: the 5.5 h claim holds only at a very light load. The Corwyn UPS model and enclosure load are not on the record, so TCS-02 §3.4 compliance cannot be evaluated (item C).", italic=True)
doc.add_heading("A.2 Time budget", level=2)
para("From the record date to the requested date: 07/14/2025 (Monday) to 08/04/2025 (Monday) is 21 calendar days. Counting 07/15/2025 to 08/04/2025 inclusive, excluding Saturdays and Sundays, gives 15 business days. No federal holiday falls in this window (Tariff §12.4 list: 05/26, 06/19 and 07/04/2025). If the RTU lost power when the stated 5.5 h ride-through ran out, that was at 15:35 + 5.5 h = 21:05 on 07/08/2025.")
doc.add_heading("A.3 Witness test WT-0629-01 against limits (five inverters each)", level=2)
table(
    ["Function", "Measured clearing time, range INV-C1 to C5", "Limit (VX-CC-25-0522, Category III)", "Result"],
    [
        ["OV2", "0.13–0.14 s", "0.16 s", "Pass"],
        ["OV1", "12.8–12.9 s", "13.0 s", "Pass"],
        ["UV2", "1.96–1.98 s", "2.0 s", "Pass"],
        ["UV1", "20.7–20.9 s", "21.0 s", "Pass"],
        ["OF2", "0.14–0.15 s", "0.16 s", "Pass"],
        ["OF1", "299.4–299.6 s", "300 s", "Pass"],
        ["UF2", "0.14–0.15 s", "0.16 s", "Pass"],
        ["UF1", "299.5–299.7 s", "300 s", "Pass"],
        ["Anti-islanding at 608 kW (118+124+121+126+119 kW)", "0.39–0.46 s", "2.0 s (ISA §8.2; IEEE 1547)", "Pass"],
        ["Enter service delay", "301–304 s", "≥ 300 s", "Pass"],
    ],
    widths=[2.0, 2.0, 2.0, 0.9],
)
para("Instruments were in calibration on 07/08/2025: Hioki PQ3198 due 02/12/2026, and Fluke 1738 due 11/20/2025. Each inverter's DER-side disconnect (AD-C1 to C5) was opened and padlocked, and its visible break was confirmed (DIS-01 Table 5-1, Category 2).")
doc.add_heading("A.4 Customer-facility ratings check (from E-101, E-201, E-301; all values as recorded)", level=2)
table(
    ["Check", "Calculation", "Result"],
    [
        ["Inverter output circuit OCPD", "1.25 × 168 A = 210 A ≤ 225 A breaker; 4/0 Cu at 75 °C terminal 230 A ≥ 225 A", "OK"],
        ["PV output circuit", "9 strings × 14 A × 1.25 = 157.5 A; × 1.25 = 196.9 A ≤ 200 A fuse ≤ 236.6 A ampacity", "OK"],
        ["String voltage at design low (−24 °C)", "17 × 49.8 V × (1 + 0.0027 × 49) = 958.6 V ≤ 1,000 V (VX-140C; label 958.6 V)", "OK"],
        ["SWBD-PV breakers excluding main vs. bus", "5 × 225 A + 40 A = 1,165 A ≤ 1,200 A bus", "OK"],
        ["T-1 full-load currents", "750 kVA / (√3 × 480 V) = 902 A; / (√3 × 13.2 kV) = 32.8 A (matches schedule)", "OK"],
        ["TX-1 primary protection", "15 kVA / 480 V = 31.3 A; 1.25 × 31.3 = 39.1 A → next standard size 40 A", "OK"],
        ["Fault rating", "SWBD-PV 35 kA ≥ 15.7 kA available", "OK"],
    ],
    widths=[2.0, 3.9, 1.0],
)

# ---------------- Signature ----------------
doc.add_heading("Signature", level=1)
para("Prepared by the DER Program Office for the reviewing engineer's signature. The determination in §1 is the Office's answer to the SOC's question on PTO for 08/04/2025 and stands until this Office reissues it in writing.")
sig = doc.add_table(rows=5, cols=2)
sig.style = "Table Grid"
labels = ["Reviewing engineer (P.E.), DER Program Office — name", "P.E. license no. / state", "Signature and seal", "Date", "Distribution"]
vals = ["", "", "", "", "Lena Kovalchuk (SOC); S. Rennick (Commissioning); Marcus Deele (SCADA/EMS); DER Program Office — Contracts; interconnection file PXA-2023-0629"]
for i, (l, v) in enumerate(zip(labels, vals)):
    c = sig.rows[i].cells
    c[0].text = ""
    r = c[0].paragraphs[0].add_run(l)
    r.bold = True
    r.font.size = Pt(9.5)
    shade(c[0], "E8EEF5")
    c[1].text = v
    for pp in c[1].paragraphs:
        for rr in pp.runs:
            rr.font.size = Pt(9.5)
    sig.rows[i].height = Inches(0.4)
for row in sig.rows:
    row.cells[0].width = Inches(2.6)
    row.cells[1].width = Inches(4.3)

# footer
f = sec.footer.paragraphs[0]
f.text = "DPO-PTO-0629-01 Rev 0 · Corwyn Office Complex PV (PXA-2023-0629) · PTO determination · record as of 07/14/2025"
f.runs[0].font.size = Pt(8)

doc.save("/filesystem/Corwyn_PTO_Memo.docx")
print("saved")
