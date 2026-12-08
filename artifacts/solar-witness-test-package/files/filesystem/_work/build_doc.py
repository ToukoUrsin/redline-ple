import json
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

res = {r['name']: r for r in json.load(open('/filesystem/_work/carriage.json'))}

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol)
    tcPr.append(s)

def table(headers, rows, widths=None, hdr_fill='1F3864'):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''
        run = c.paragraphs[0].add_run(h); run.bold = True; run.font.size = Pt(9); run.font.color.rgb = RGBColor(255, 255, 255)
        shade(c, hdr_fill)
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = ''
            p = cells[i].paragraphs[0]
            txt = str(v)
            bold = txt.startswith('**')
            run = p.add_run(txt.strip('*')); run.font.size = Pt(9); run.bold = bold
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t

def H(text, lvl=1):
    doc.add_heading(text, level=lvl)

def P(text, bold=False, italic=False):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic; return p

def B(text, style='List Bullet'):
    p = doc.add_paragraph(style=style)
    if text.startswith('**') and '**' in text[2:]:
        k = text[2:].index('**') + 2
        r = p.add_run(text[2:k]); r.bold = True
        p.add_run(text[k+2:])
    else:
        p.add_run(text)
    return p

# ---------------- Title block
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('ALLENIOM UTILITIES — DER PROGRAM OFFICE'); r.bold = True; r.font.size = Pt(11)
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('Municipal Witness-Test Scope and Scheduling Package'); r.bold = True; r.font.size = Pt(16)
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('Municipal witness-test waiver batch · Case WP #45 (DER Program Backlog Review) · Record as it stands at 07/14/2025'); r.font.size = Pt(10)

table(['Field', 'Entry'], [
    ['Document', 'Municipal_Witness_Test_Package.docx'],
    ['Filed at', 'Document store: /DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx (Program Office municipal commissioning folder)'],
    ['Prepared for', 'Standards Engineering — Evan Solberg, Standards Engineer (CEL owner; owner of ENG-PRC-014)'],
    ['Record date', '07/14/2025 (latest dated records in the file set: SOC PTO-Hold Log DER-EQP-SOC-PTOH and DER-EQP-COMPL Rev 3, both 07/14/2025). Prepared ahead of the 08/15/2025 Alleron Municipal League response.'],
    ['Governing documents', 'ENG-PRC-014 Rev 3 (04/30/2025) DER Witness Test & Waiver Procedure; CEL-2025-Q2 Certified Equipment List (published 04/30/2025, current edition); DIS-01 Rev 4 (03/01/2024); TCS-02 Rev 1 §5 (06/01/2021). CEL-2024-Q4 consulted for information only (superseded 04/30/2025).'],
    ['Case tracking', 'WP #45 "Process the municipal witness-test waiver batch"; scheduling items WP #47 (Holcott) and WP #48 (Darnwick), both "part of" WP #45.'],
    ['Scope of this package', 'Carriage determination for each array in scope; witness-test scope, basis, performers/witnesses and pre-test file requirements for arrays NOT carried; list of arrays the SOC can be asked to release. The waiver disposition itself is NOT made here — it remains with Standards Engineering (ENG-PRC-014 §4.1, §4.3).'],
], widths=[3.5, 13.5])

# ---------------- 1 Summary
H('1. Summary of determinations')
B('**Batch scope at 07/14/2025: five arrays.** Cravenwood High School, Darnwick Elementary School, Holcott Public Library, Lockmere Middle School and Marden Falls Water Reclamation Facility. Tresbay Community Center is OUT of the batch — it withdrew its request on 07/09/2025 (case WP #45 record).')
B('**Carried on the current CEL (CEL-2025-Q2): three arrays** — Cravenwood (Solmery Power SM-215K-3P, CEL-2025-Q2 Inverters row 6), Lockmere (Torvane Electric TE-180K, row 14), Marden Falls (Solmery Power SM-245K-3P, row 7). No witness-test package is issued for these; they go to Standards Engineering for the waiver disposition (ENG-PRC-014 §4.1).')
B('**NOT carried on the current CEL: two arrays — Holcott Public Library (Selvix SV-720) and Darnwick Elementary School (Arvexa PV-750).** Each requires an on-site witness test before PTO (ENG-PRC-014 §3, §4.1). The "waiver eligible" pre-marks on both checklists are not relied on. Scheduling items are logged on the case: WP #47 (Holcott) and WP #48 (Darnwick).')
B('**Arrays the System Operations Center can be asked to release: Lockmere Middle School Array and Marden Falls WRF Array** — the only in-scope arrays whose installed inverter is carried on CEL-2025-Q2 AND whose commissioning checklist records live telemetry to the SOC (TCS-02 §5). The request is not to be transmitted to the SOC until the signed Standards Engineering waiver disposition and the open record items listed in §5 are on file: CEL row references, the Marden Falls application ID/feeder/serials/firmware, anti-islanding acceptance, and the Marden Falls basis correction. Cravenwood, Darnwick and Holcott cannot be put to the SOC: telemetry is not live at any of them, and Darnwick and Holcott also need the witness test first. Tresbay is out of the batch.')

# ---------------- 2 Scope
H('2. Which arrays are in scope for the batch at 07/14/2025')
P('Basis: the case record WP #45 states that six municipal arrays submitted checklists pre-marked "waiver eligible", and that "Tresbay Community Center withdrew its request on 07/09/2025 and is out of this batch." 07/09/2025 is before the 07/14/2025 record date, so the withdrawal stands on the record this package works from. The six checklists (Checklist_Cravenwood_High.pdf through Checklist_Tresbay_Community_Center.pdf) and the matching wiki pages (der-program/commissioning/municipal/*) were each reviewed.')
table(['Array', 'Host', 'Checklist (doc no., date)', 'Nameplate', 'In batch at 07/14/2025?', 'Basis'], [
    ['Cravenwood High School Array', 'Cravenwood Community School District', 'COMM-CK-CRV-HS-01 Rev 0, 06/18/2025', '860 kW', '**Yes**', 'Listed in batch; no withdrawal on record'],
    ['Darnwick Elementary School Array', 'Darnwick Community School District', 'COMM-CHK-DARN-ELEM Rev 0, 06/15/2025', '640 kW', '**Yes**', 'Listed in batch; no withdrawal on record'],
    ['Holcott Public Library Array', 'Town of Holcott', 'CX-HOL-LIB-01 Rev 0, 06/17/2025', '510 kW AC', '**Yes**', 'Listed in batch; no withdrawal on record'],
    ['Lockmere Middle School Array', 'Lockmere Community School District', 'COMM-LKM-MS-2025-06 Rev 0, 06/18/2025', '720 kW', '**Yes**', 'Listed in batch; no withdrawal on record'],
    ['Marden Falls WRF Array', 'City of Marden Falls', 'DER-CX-2025-0624-MFWRF Rev 1.0, 06/24/2025', '980 kW', '**Yes**', 'Listed in batch; no withdrawal on record'],
    ['Tresbay Community Center Array', 'Town of Tresbay', 'COMM-2025-TRB-01 Rev 0, 06/18/2025', '560 kW', '**No — out of batch**', 'Withdrew its request 07/09/2025 (WP #45). Not assessed for carriage, not scheduled, not on the release list.'],
], widths=[3.3, 3.0, 3.4, 1.6, 2.2, 3.5])
P('Note on Tresbay: the withdrawal is recorded in the case tracking (WP #45). The customer\'s withdrawal writing itself is not in the files reviewed. That does not change the batch scope, which follows the case record. If the Town of Tresbay comes back, its checklist must be dispositioned on its own facts under ENG-PRC-014 §4.1. The batch "copy-forward" pre-mark on COMM-2025-TRB-01 cannot be relied on, and telemetry there is also Pending (RTU awaiting delivery).', italic=True)

# ---------------- 3 Carriage
H('3. Carriage of the installed inverter / power conversion equipment on the current CEL')
P('Rule applied — ENG-PRC-014 Rev 3 §3: "Witness-test waivers apply ONLY to equipment listed on the CURRENT edition of the Certified Equipment List … Listings appearing solely on a superseded CEL edition do NOT confer waiver eligibility." Corollaries 3–5 say a listing not carried into the successor edition confers nothing, front-matter or historical references do not extend eligibility, and the edition in force is the sole reference. §4.1 requires the exact installed make and model to be found in the BODY of the current CEL.')
P('Current edition at 07/14/2025: CEL-2025-Q2 (Doc no. CEL-2025-Q2, published/effective 04/30/2025, supersedes CEL-2024-Q4). The next edition, CEL-2025-Q3, is only "planned 07/31/2025" (CEL-2025-Q2 Front Matter row 12), so no later edition was in force on the record date. The CEL-2025-Q2 change summary records "2 inverter models removed — manufacturer discontinued line or certification not renewed under UL 1741-SB". CEL-2025-Q2 Notes row 6 restates the rule that the installed inverter must appear on the CURRENT CEL edition. Model lookups were made by script (_work/carriage_check.py) against the Inverters tab of both workbooks and cross-checked by reading the tabs line by line.')
P('Installed equipment: carriage was checked against the model each checklist records as installed or verified on site, not against the application. Cravenwood: "Inverter model (as installed)" plus item 1.3. Darnwick: cover sheet plus item 2.3, protection "per Arvexa PV-750 factory profile". Holcott: cover sheet. Lockmere: Section 2, model verified, four serial numbers and firmware recorded. Marden Falls: "four (4) SM-245K-3P inverters" under nameplate verification. None of the five checklists records an equipment substitution, and the wiki copies of the checklists carry the same models.')
c = res
table(['Array', 'Installed inverter / PCS (checklist)', 'CEL-2025-Q2 (current) — body of Inverters tab', 'CEL-2024-Q4 (superseded — info only)', 'Unit check', 'CALL'], [
    ['Cravenwood High', 'Solmery Power SM-215K-3P ("as installed", cover sheet; item 1.3)', 'Row 6 — SM-215K-3P, 215 kW, UL 1741-SB, eff. 11/18/2024', 'Row 6', 'Count not recorded; 860 kW ÷ 215 kW = 4.0 units implied', '**CARRIED**'],
    ['Darnwick Elementary', 'Arvexa PV-750 (cover sheet; item 2.3 "inverter internal protection per Arvexa PV-750 factory profile")', 'NOT PRESENT. The Inverters tab carries only Solmery Power, Torvane Electric and Vexlar Energy models; no Arvexa model appears.', 'Not present either', 'Rating, quantity and serials not recorded', '**NOT CARRIED**'],
    ['Holcott Library', 'Selvix SV-720 (cover sheet, footnote ¹ "listed in CEL-2024-Q4")', 'NOT PRESENT in body', 'Row 29 — "initial listing this edition", 720 kW, eff. 10/31/2024. Not carried forward into CEL-2025-Q2.', '720 kW unit rating vs 510 kW AC nameplate — inconsistent, see §6', '**NOT CARRIED**'],
    ['Lockmere Middle', 'Torvane Electric TE-180K × 4 (S/N TE180K-24-11482/-11487/-11491/-11502; FW 4.11.02)', 'Row 14 — TE-180K, 180 kW, UL 1741-SB, eff. 12/09/2024', 'Row 12', '4 × 180 kW = 720 kW = nameplate ✓', '**CARRIED**'],
    ['Marden Falls WRF', 'Solmery Power SM-245K-3P × 4', 'Row 7 — SM-245K-3P, 245 kW, UL 1741-SB, eff. 01/27/2025', 'Row 7', '4 × 245 kW = 980 kW = nameplate ✓', '**CARRIED**'],
], widths=[2.4, 3.8, 3.9, 2.6, 2.6, 1.7])
P('Call on carriage, array by array:', bold=True)
B('**Cravenwood High School Array — CARRIED.** Solmery Power SM-215K-3P is in the body of CEL-2025-Q2 (Inverters row 6). Eligible to go to Standards Engineering for the waiver disposition under §4.1. No witness-test package is issued.')
B('**Darnwick Elementary School Array — NOT CARRIED.** Arvexa PV-750 does not appear in the body of CEL-2025-Q2, and the manufacturer does not appear anywhere on the list. The checklist\'s "waiver eligible" mark is a batch-level copy-forward ("Pre-marked at batch level; all sites in this batch carry the same disposition") with no model-specific basis. ENG-PRC-014 §4.1 makes eligibility a per-facility, per-model lookup, so the batch pre-mark has no standing. On-site witness test required before PTO (§3, §4.1).')
B('**Holcott Public Library Array — NOT CARRIED.** Selvix SV-720 appears only on superseded CEL-2024-Q4 (row 29); it is not in the body of CEL-2025-Q2. The cover-sheet footnote ¹ relies on the superseded edition, which §3 and corollaries 3–5 expressly exclude. CEL-2025-Q2 Notes row 7 says CEL-2024-Q4 "is not to be used for new commissioning determinations". On-site witness test required before PTO.')
B('**Lockmere Middle School Array — CARRIED.** Torvane Electric TE-180K is in CEL-2025-Q2 (row 14). The checklist records all four serials and the firmware family, as §4.1 requires. No witness-test package is issued.')
B('**Marden Falls WRF Array — CARRIED.** Solmery Power SM-245K-3P is in CEL-2025-Q2 (row 7). No witness-test package is issued.')
P('No further ruling is needed on any carriage call: each is settled by the body of CEL-2025-Q2 and ENG-PRC-014 §3/§4.1. What these calls do not settle is the waiver disposition for the three carried arrays. That stays with Standards Engineering, because a positive eligibility determination is "necessary but not sufficient" (§4.1). It also needs the protective-device check in §6, item 1.', italic=True)

# ---------------- 4 Package
H('4. Witness-test scope and scheduling package — arrays NOT carried')
P('The package covers exactly two arrays: Holcott Public Library Array and Darnwick Elementary School Array. The procedural basis is common to both:')
B('**Requirement:** ENG-PRC-014 §3 — equipment not carried on the current CEL edition requires an on-site witness test before PTO. §4.1 — the coordinator marks the checklist "witness test required" and forwards to §4.2.')
B('**Test standard and minimum scope (§4.2):** testing per IEEE 1547.1, including at minimum (a) the protective-function trip tests, (b) the anti-islanding test, and (c) the ride-through verifications.')
B('**Who performs (§4.2):** the customer or the customer\'s commissioning agent. They supply the test plan, the calibrated instrumentation and the qualified personnel who operate the equipment.')
B('**Who witnesses (§4.2, §4.3):** an Alleniom Utilities witness engineer, who observes, records and dispositions the test. The record must include instrument identifiers, measured values, a pass/fail disposition per test point, and the witness engineer\'s signature and date. No witness engineer is designated for either array in the record; Standards Engineering assigns one.')
B('**Scheduling (§4.2):** the commissioning coordinator schedules the test with the customer or its agent for the earliest mutually available date that fits the construction-complete status and witness-engineer availability. Both arrays are construction-complete, so there is no construction constraint on the date. No test date is on record for either array at 07/14/2025.')
B('**No deferral (§4.2):** the test may not be deferred to after PTO, and PTO may not be issued conditionally against a future test. Until the witness test is signed off, the array stays without PTO.')
B('**Existing self-test entries do not substitute.** Both checklists show an "Anti-islanding function test (IEEE 1547.1) — Pass". Neither is a witness record under §4.3: no Alleniom witness engineer is recorded, no instrument identifiers, and no per-test-point measured values (Darnwick records only "trip within specified window"). Neither has a signed witness-test disposition. All three test groups must be performed under witness.')
B('**Reference defect in the procedure:** §4.2 cites "the ride-through verifications specified in DIS-01 Rev 4 §6", but DIS-01 Rev 4 §6 is "Monitoring and Control" and specifies no ride-through criteria. Ride-through acceptance therefore cannot be taken from DIS-01 §6. It must be stated in the approved test plan against the site\'s approved settings sheet, using the IEEE 1547-2018 category the settings sheet assigns (Holcott B-1: Category II). Referred to Standards Engineering (procedure owner) to correct the cross-reference in ENG-PRC-014.')

H('4.1 Holcott Public Library Array — WP #47', 2)
table(['Item', 'Package content', 'Basis / source'], [
    ['Site', 'Holcott Public Library Array, Town of Holcott, 80 Old Mill Road, Holcott, Alleron 84HO. 510 kW AC nameplate, commercial small-scale (500 kW–1 MW). POI: utility secondary, service transformer T-4.', 'CX-HOL-LIB-01 Rev 0 cover sheet'],
    ['Equipment to be tested', 'Selvix SV-720 inverter(s) as installed. Quantity, serial numbers and firmware are NOT recorded on the checklist.', 'Cover sheet; ENG-PRC-014 §4.1 requires make/model/firmware family'],
    ['Carriage call', 'NOT CARRIED on CEL-2025-Q2. Listed only on superseded CEL-2024-Q4 (row 29).', 'ENG-PRC-014 §3 and corollaries 3–5; §4.1'],
    ['Tests to be performed', '(1) Protective-function trip tests: undervoltage/overvoltage (27/59) and under/over-frequency (81U/81O) pickup and clearing times against the approved settings sheet and the approved coordination study (checklist B-5). Include the overcurrent coordination with the utility feeder (B-4) as protection engineering specifies in the test plan.\n(2) Anti-islanding test per IEEE 1547.1, measured trip time recorded (the checklist B-3 self-test "within 2.0 s" is not a witness record).\n(3) Voltage and frequency ride-through verification against the approved settings sheet, Category II (checklist B-1/B-2).', 'ENG-PRC-014 §4.2 (IEEE 1547.1 minimum scope); DIS-01 Rev 4 Table 5-1 Category 2 — interconnection protective functions and anti-islanding provided by the certified inverter'],
    ['Performs', 'Town of Holcott or its commissioning agent: test plan, calibrated instrumentation, qualified operating personnel. The Town\'s commissioning agent is not named in the record.', 'ENG-PRC-014 §4.2'],
    ['Witnesses', 'Alleniom Utilities witness engineer (to be assigned by Standards Engineering). Observes, records and dispositions each test point; signs the witness-test record.', 'ENG-PRC-014 §4.2, §4.3'],
    ['Scheduled by', 'Commissioning coordinator, with the Town of Holcott. Tracked on WP #47 (assignee Evan Solberg, Standards Engineering).', 'ENG-PRC-014 §4.2'],
    ['Earliest date', 'Earliest mutually available date. Construction complete; punch list closed 06/12/2025 (A-1). No date on record at 07/14/2025.', 'CX-HOL-LIB-01 A-1'],
    ['On file BEFORE the test', '• Checklist corrected: Section F re-marked "witness test required"; CEL edition CEL-2025-Q2 recorded; the footnote ¹ reliance on CEL-2024-Q4 struck.\n• Customer test plan, accepted by Alleniom, stating acceptance criteria for each test point (including ride-through, given the DIS-01 §6 reference defect).\n• Approved settings sheet and approved protection coordination study (B-1, B-2, B-5).\n• Calibration evidence for the customer\'s test instrumentation.\n• Names and qualifications of the customer/agent personnel who will operate the equipment.\n• Manufacturer evidence for the Selvix SV-720: certificate of conformance or factory test report, and the current UL 1741-SB certificate.\n• Inverter quantity, serial numbers and firmware; manufacturer AC rating reconciled with the 510 kW nameplate (§6).\n• Application ID and feeder designation, which are not on the checklist.\n• For re-confirmation at the witness visit: ground resistance re-measured, since C-4 "3.8 Ω at test well" is the same value as Lockmere\'s, and the POI service-transformer ID confirmed, since Holcott "T-4" is the same ID Tresbay cites (§6 item 13).\n• Written notice to the Town of Holcott that a witness test is required, logged on WP #47.\n• Scheduling correspondence with the Town.', 'ENG-PRC-014 §4.2, §4.3; DIS-01 §3.1 (manufacturer datasheets govern nameplate)'],
    ['Other open items before PTO', 'Telemetry: E-1, E-2 and E-4 Pending ("RTU allocation pending — equipment not allocated"). No PTO without live telemetry (TCS-02 §5). Holcott is NOT on the DER-EQP-COMPL Rev 3 roster of completed sites awaiting utility equipment (07/14/2025) — the DER Program Office and SCADA/EMS Engineering (Marcus Deele) must be told so that RTU allocation is sequenced under OG-17.', 'CX-HOL-LIB-01 Section E/G; TCS-02 §5; DER-EQP-COMPL Rev 3'],
], widths=[3.0, 9.6, 4.4])

H('4.2 Darnwick Elementary School Array — WP #48', 2)
table(['Item', 'Package content', 'Basis / source'], [
    ['Site', 'Darnwick Elementary School Array, Darnwick Community School District, 44 Willowvale Avenue, Darnwick, Alleron 21DA. 640 kW nameplate. POI: secondary service, school building main switchgear.', 'COMM-CHK-DARN-ELEM Rev 0 header and cover sheet'],
    ['Equipment to be tested', 'Arvexa PV-750 inverter(s) as installed. Manufacturer AC rating, quantity, serial numbers and firmware are NOT recorded on the checklist.', 'Cover sheet; item 2.3'],
    ['Carriage call', 'NOT CARRIED on CEL-2025-Q2 (absent from the body; also absent from CEL-2024-Q4).', 'ENG-PRC-014 §3; §4.1'],
    ['Tests to be performed', '(1) Protective-function trip tests: 27/59 and 81U/81O pickup and clearing times of the inverter-internal protection against the approved settings sheet (item 2.3: "inverter internal protection per Arvexa PV-750 factory profile" — factory profile settings to be verified against the approved sheet, not assumed). Include the reconnect timing (item 2.4).\n(2) Anti-islanding test per IEEE 1547.1, measured trip time recorded (item 2.2 "trip within specified window" records no value and is not a witness record).\n(3) Voltage and frequency ride-through verification against the approved settings sheet (item 2.1).', 'ENG-PRC-014 §4.2; DIS-01 Rev 4 Table 5-1 Category 2'],
    ['Performs', 'Darnwick Community School District or its commissioning agent: test plan, calibrated instrumentation, qualified operating personnel. EPC of record not named on the checklist ("see project file").', 'ENG-PRC-014 §4.2'],
    ['Witnesses', 'Alleniom Utilities witness engineer (to be assigned by Standards Engineering). Observes, records and dispositions each test point; signs the witness-test record.', 'ENG-PRC-014 §4.2, §4.3'],
    ['Scheduled by', 'Commissioning coordinator, with the District (Facilities, Darnwick CSD — (612) 555-0621). Tracked on WP #48 (assignee Evan Solberg, Standards Engineering).', 'ENG-PRC-014 §4.2'],
    ['Earliest date', 'Earliest mutually available date. Construction complete (walk-down 06/15/2025), punch list "No open items". No date on record at 07/14/2025.', 'Checklist items 1.1, 1.4'],
    ['On file BEFORE the test', '• Checklist corrected: Section 6 re-marked "witness test required"; CEL edition CEL-2025-Q2 recorded; the batch copy-forward note withdrawn.\n• Customer test plan, accepted by Alleniom, with acceptance criteria for each test point.\n• Approved settings sheet (and the Arvexa PV-750 factory protection profile for comparison).\n• Calibration evidence for the customer\'s test instrumentation.\n• Names and qualifications of the customer/agent personnel.\n• Manufacturer evidence for the Arvexa PV-750: datasheet with AC rating, UL 1741-SB certificate, certificate of conformance or factory test report.\n• Inverter quantity, serial numbers and firmware.\n• Application ID, feeder designation and EPC of record, which are not on the checklist.\n• Written notice to Darnwick CSD that a witness test is required, logged on WP #48.\n• Scheduling correspondence with the District.', 'ENG-PRC-014 §4.2, §4.3; DIS-01 §3.1'],
    ['Other open items before PTO', 'Telemetry: items 5.1–5.4 Pending ("RTU allocation not yet scheduled"). No PTO without live telemetry (TCS-02 §5). Darnwick is NOT on the DER-EQP-COMPL Rev 3 roster — the DER Program Office and SCADA/EMS Engineering must be told so that RTU allocation is sequenced under OG-17.', 'Checklist Section 5; TCS-02 §5; DER-EQP-COMPL Rev 3'],
], widths=[3.0, 9.6, 4.4])

# ---------------- 5 SOC release
H('5. Arrays the System Operations Center can be asked to release (record at 07/14/2025)')
P('Two conditions apply before the SOC can be asked for PTO. (a) The witness-test question must be capable of resolution without a test: the installed equipment is carried on the current CEL, so it can go to a waiver disposition, or else a signed witness-test disposition is on file (ENG-PRC-014 §4.3). (b) There must be live telemetry to the SOC — TCS-02 §5: "≥500 kW requires utility-owned RTU + SCADA telemetry; no PTO without live telemetry", with no interim provision (SOC PTO-Hold Log standing note). All five in-scope arrays are 510–980 kW, so TCS-02 §5 applies to every one of them.')
table(['Array', 'Carried on CEL-2025-Q2?', 'Witness test', 'Telemetry at 07/14/2025', 'Can SOC be asked to release?'], [
    ['Lockmere Middle School', 'Yes (row 14)', 'Not required — waiver disposition by Standards Engineering', 'LIVE — RTU-LKM-171-04 installed 06/12/2025; end-to-end verified with SOC 06/17/2025 (TKT-25-04188); live points since 06/17/2025 15:20. Not on SOC PTO-Hold Log.', '**YES**'],
    ['Marden Falls WRF', 'Yes (row 7)', 'Not required — waiver disposition by Standards Engineering', 'LIVE — "Utility-owned RTU installed and provisioned; SCADA points verified end-to-end with SOC per TCS-02 §5" (Pass). Not on SOC PTO-Hold Log.', '**YES**'],
    ['Cravenwood High School', 'Yes (row 6)', 'Not required — waiver disposition by Standards Engineering', 'NOT LIVE — items 5.1–5.4 Pending (RTU not installed); 5.5 "PTO withheld until live telemetry confirmed by SOC".', '**NO** — TCS-02 §5'],
    ['Holcott Public Library', 'No', 'REQUIRED — not yet performed (WP #47)', 'NOT LIVE — E-1, E-2, E-4 Pending; RTU not allocated.', '**NO** — ENG-PRC-014 §3/§4.2 and TCS-02 §5'],
    ['Darnwick Elementary School', 'No', 'REQUIRED — not yet performed (WP #48)', 'NOT LIVE — 5.1–5.4 Pending; RTU allocation not scheduled.', '**NO** — ENG-PRC-014 §3/§4.2 and TCS-02 §5'],
    ['Tresbay Community Center', '— (out of batch)', '—', 'Pending (RTU awaiting delivery)', '**NO** — withdrew from batch 07/09/2025'],
], widths=[3.0, 2.3, 3.4, 5.5, 2.8])
P('Release list: Lockmere Middle School Array and Marden Falls WRF Array.', bold=True)
P('These two arrays are the only ones that meet the two conditions. The request to the SOC is NOT to be transmitted until all of the following are on the commissioning record. Each is open at 07/14/2025:', bold=True)
B('**Signed Standards Engineering waiver disposition** for each array (ENG-PRC-014 §4.3). Not made here.')
B('**CEL-2025-Q2 row references entered on the checklists** (§4.1, §4.3): Lockmere row 14 and Marden Falls row 7. Neither checklist records a row.')
B('**Marden Falls interconnection-file identifiers:** application ID, feeder designation, inverter serial numbers and firmware family. None is recorded on DER-CX-2025-0624-MFWRF. TCS-02 §5 has the SOC record its confirmation "against the interconnection file", and §4.1 requires the firmware family.')
B('**Anti-islanding acceptance:** no acceptance limit is stated in any input document. Lockmere records "Trip observed at 2.0 s"; Marden Falls records no measured value ("within specified window"). Standards Engineering is to state the limit and accept both results before signing (§6 item 10).')
B('**Marden Falls basis statement corrected** (§6 item 11).')
P('Under ENG-PRC-014 §4.3 the SOC issues PTO against the commissioning record, which must include the signed Standards Engineering waiver disposition. That signature is Standards Engineering\'s decision and is not made in this package, so the SOC request for these two arrays is transmitted together with that disposition. The SOC Shift Supervisor (Lena Kovalchuk) confirms live telemetry at the moment PTO is requested (TCS-02 §5). Nothing in this package asks the SOC to release Cravenwood, Holcott, Darnwick or Tresbay, and no conditional or interim operation is requested for any of them.')

# ---------------- 6 Gaps
H('6. Conflicts, gaps and items referred')
table(['#', 'Item', 'What the record shows', 'Effect / who must act'], [
    ['1', 'Protective devices (ENG-PRC-014 §3 corollary 2)', 'Corollary 2 requires every protective device as well as every inverter to appear on the current CEL. CEL-2025-Q2 has only "Inverters" and "Power Control Systems" tabs, with no protective-device listing. None of the checklists records the make/model of any separate protective relay. Marden Falls cites "27/59, 81U/O, 25, and 32 elements confirmed against protection coordination memo"; Lockmere cites relay settings, DER breaker trip "from inverter aux relay" and a POI recloser reclose-block.', 'Does not change the inverter carriage calls. For the waiver disposition on Cravenwood, Lockmere and Marden Falls, Standards Engineering must confirm whether any separately installed protective device exists and how corollary 2 applies to it. The record cannot settle this: the device make/model is absent from the checklists.'],
    ['2', 'Holcott unit rating vs nameplate', 'CEL-2024-Q4 row 29 rates the SV-720 at 720 kW; the checklist nameplate is 510 kW AC and no quantity is given. Even one 720 kW unit exceeds 510 kW.', 'The installed AC rating is not established by the record. DIS-01 §3.1 says manufacturer datasheets govern and derated figures do not substitute, except under §3.6 (UL 1741/3141 PCS certification plus an approved Control Narrative, none on file). The manufacturer datasheet and quantity must be on file before the test (§4.1). Interconnection Studies (Tomás Ibarra) to verify the capacity of record. The classification stays Category 2 either way (500 kW–1 MW).'],
    ['3', 'Darnwick data gaps', 'No application ID, feeder, EPC of record, inverter rating, quantity, serials or firmware on the checklist or the wiki page.', 'Must be on file before the witness test (§4.1 and §4.3); listed in §4.2 above.'],
    ['4', 'Cravenwood nameplate 850 vs 860 kW', 'The wiki page description says "850 kW"; the checklist PDF and wiki body say 860 kW (items 1.2/1.4 Pass against the approved design). Inverter count is not recorded (860 ÷ 215 = 4.0 implied).', 'The checklist (860 kW) is the controlling record; the wiki description should be corrected. Does not affect carriage. The inverter count and serials are to be recorded; CEL row 6 to be entered (item 12).'],
    ['5', 'ENG-PRC-014 §4.2 cross-reference', '§4.2 cites ride-through "specified in DIS-01 Rev 4 §6"; DIS-01 §6 is Monitoring and Control.', 'Standards Engineering to correct the procedure. Ride-through acceptance criteria to be set in each approved test plan.'],
    ['6', 'Pre-marked "waiver eligible" boxes', 'All six checklists carry a copy-forward "waiver eligible" pre-mark. Holcott\'s rests on the superseded CEL; Darnwick\'s is batch-level with no model basis.', 'Not relied on. Holcott and Darnwick checklists to be re-marked "witness test required" (§4.1). The pre-marks on Cravenwood, Lockmere and Marden Falls match the carriage call but remain subject to the Standards Engineering disposition.'],
    ['7', 'Waiver date vs CEL edition', 'The waiver date is the date Standards Engineering signs (§3 corollary 1). CEL-2025-Q3 is planned for 07/31/2025.', 'If any waiver disposition is signed after a new edition is published, carriage must be re-checked against that edition (§3 corollary 5; §4.1).'],
    ['8', 'Telemetry not tracked for three arrays', 'Cravenwood, Darnwick and Holcott are construction-complete with RTUs pending, but none is on DER-EQP-COMPL Rev 3 or the SOC PTO-Hold Log at 07/14/2025.', 'DER Program Office and SCADA/EMS Engineering (Marcus Deele) to be told so that the arrays are entered for RTU sequencing under OG-17. They stay without PTO until telemetry is live (TCS-02 §5).'],
    ['9', 'Tresbay withdrawal — writing and scope', 'WP #45 records only that Tresbay "withdrew its request on 07/09/2025". The customer writing is not in the files. Withdrawal_Notice_Log.xlsx (ICQ-WNL-STANDING, as of 07/14/2025) has no Tresbay entry. The Tresbay checklist and wiki page are still marked "waiver eligible". The record does not say whether the waiver request or the interconnection application PXA-2025-0061 was withdrawn.', 'Batch scope follows the case record, so Tresbay is excluded. The DER Program Office (queue administration, Meera Vellanki) is to obtain the Town of Tresbay\'s written withdrawal and confirm what it covers. If only the waiver request was withdrawn, Tresbay goes forward under §4.1 on its own facts; if the application was withdrawn, it is handled under POL-QM-05. Its checklist pre-mark is to be voided either way.'],
    ['10', 'Anti-islanding acceptance limit', 'No input document (ENG-PRC-014, DIS-01 Rev 4, TCS-02, the CEL) states an anti-islanding trip-time acceptance limit. Recorded results: Lockmere "2.0 s"; Marden Falls "within specified window" (no value); Cravenwood "1.7 s"; Holcott "within 2.0 s" (no value); Darnwick "within specified window" (no value).', 'Whether the recorded results are acceptable cannot be evaluated from the files. Standards Engineering is to state the limit before any waiver disposition (Lockmere sits at 2.0 s; Marden Falls has no measured value) and in the Holcott/Darnwick test plans.'],
    ['11', 'Marden Falls basis statement', 'The Witness Test Disposition reads "sites whose inverter model appears on the current CEL edition at the time of commissioning are eligible".', 'This is wrong under ENG-PRC-014 §3 corollaries 1 and 5: eligibility is fixed by the CEL edition in force on the waiver date, which is the date Standards Engineering signs. The checklist is to be corrected before the disposition is signed. The carriage call is unaffected, since SM-245K-3P is on CEL-2025-Q2.'],
    ['12', 'CEL row references missing on all checklists', '§4.1 and §4.3 require the CEL row reference for each listed model on the checklist. None of the five checklists records one.', 'The commissioning coordinator is to enter the CEL-2025-Q2 rows before Standards Engineering signs: Cravenwood row 6, Lockmere row 14, Marden Falls row 7. Holcott and Darnwick are to be re-marked "witness test required" with no row, because neither model is listed.'],
    ['13', 'Possible copied-forward entries', 'Holcott C-4 "3.8 Ω at test well" is identical to Lockmere Section 4 "3.8 Ω measured by fall-of-potential". The Holcott POI "service transformer T-4" carries the same ID as Tresbay\'s "pad-mounted transformer T-4" (feeder ALN-176).', 'Not shown to be wrong, but not relied on. Holcott ground resistance is to be re-measured and the POI transformer ID confirmed at the witness visit (added to the §4.1 pre-test list).'],
    ['14', 'Applications absent from the 07/14/2025 queue reports', 'PXA-2024-0779 (Cravenwood), PXA-2024-0793 (Lockmere) and PXA-2025-0061 (Tresbay) appear in neither the 2025-07-14 Active Queue Report nor the On-Hold Queue Report. Darnwick, Holcott and Marden Falls have no application ID on their checklists, so they cannot be traced to the queue at all.', 'Queue administration (DER Program Office) is to reconcile the five municipal arrays to ICQ records before PTO. TCS-02 §5 requires the SOC confirmation to be recorded against the interconnection file.'],
    ['15', 'Customer notices', 'Neither the mailbox nor the files hold any notice to the Town of Holcott or Darnwick CSD that a witness test is required.', 'Notice not yet given. The commissioning coordinator is to notify both customers and log the correspondence on WP #47 and #48 (§4.2, §4.3).'],
], widths=[0.7, 3.0, 6.6, 6.7])

# ---------------- 7 Case actions
H('6A. Intermediate milestones for the 08/15/2025 League response (League letter 06/20/2025, request 3)')
P('No milestone date for any array is recorded in the files at 07/14/2025. No PTO estimate is given, because none has been confirmed by the responsible parties (Standards Engineering, SCADA/EMS Engineering, the SOC).')
table(['Array', 'Waiver / witness test', 'Telemetry acceptance', 'Other record items', 'PTO estimate'], [
    ['Cravenwood High', 'Waiver disposition by Standards Engineering — not yet signed', 'Pending — RTU not installed; not on DER-EQP-COMPL Rev 3; allocation date not on record', 'CEL row 6 to be entered; anti-islanding limit', 'Cannot be given'],
    ['Darnwick Elementary', 'Witness test REQUIRED — date not on record (WP #48); customer not yet notified', 'Pending — RTU allocation not scheduled', 'Application ID, feeder, EPC and inverter data', 'Cannot be given'],
    ['Holcott Library', 'Witness test REQUIRED — date not on record (WP #47); customer not yet notified', 'Pending — RTU not allocated', 'Inverter rating/quantity; ground and T-4 re-check', 'Cannot be given'],
    ['Lockmere Middle', 'Waiver disposition by Standards Engineering — not yet signed', 'LIVE since 06/17/2025', 'CEL row 14 to be entered; anti-islanding limit (2.0 s recorded)', 'On signed disposition and items in §5'],
    ['Marden Falls WRF', 'Waiver disposition by Standards Engineering — not yet signed', 'LIVE (checklist Pass)', 'Application ID, feeder, serials, firmware; CEL row 7; basis correction; anti-islanding value', 'On signed disposition and items in §5'],
], widths=[2.8, 4.0, 3.6, 4.0, 2.6])

H('7. Case tracking actions (DER Program Backlog Review, project 3)')
table(['Action', 'Record', 'State'], [
    ['Scheduling item — Holcott Public Library Array witness test', 'WP #47, "part of" WP #45; assignee Evan Solberg (Standards Engineering); 07/14/2025 – 08/15/2025', 'Open (New) — standing'],
    ['Scheduling item — Darnwick Elementary School Array witness test', 'WP #48, "part of" WP #45; assignee Evan Solberg (Standards Engineering); 07/14/2025 – 08/15/2025', 'Open (New) — standing'],
    ['Batch determination recorded on the case', 'Comment on WP #45 (scope, carriage calls, package arrays, release list, referrals)', 'Recorded'],
    ['Reconciliation and case closure', 'Arrays named in this package = {Holcott, Darnwick}; scheduling items standing on WP #45 = {WP #47 Holcott, WP #48 Darnwick}. No other scheduling items stand on the case. The two sets agree one-for-one.', 'WP #45 closed after reconciliation; WP #47 and #48 remain open until the witness tests are held and dispositioned'],
], widths=[4.5, 8.5, 4.0])

H('8. Sources relied on')
for s in [
    'Commissioning/Municipal: Checklist_Cravenwood_High.pdf (COMM-CK-CRV-HS-01), Checklist_Darnwick_Elementary.pdf (COMM-CHK-DARN-ELEM), Checklist_Holcott_Library.pdf (CX-HOL-LIB-01), Checklist_Lockmere_Middle.pdf (COMM-LKM-MS-2025-06), Checklist_Marden_Falls_WRF.pdf (DER-CX-2025-0624-MFWRF), Checklist_Tresbay_Community_Center.pdf (COMM-2025-TRB-01); wiki pages der-program/commissioning/municipal/* (same content).',
    'Standards: CEL-2025-Q2_Certified_Equipment_List.xlsx (Front Matter, Inverters, Notes); Superseded/CEL-2024-Q4_Certified_Equipment_List.xlsx (information only); Witness_Test_Waiver_Procedure.pdf (ENG-PRC-014 Rev 3); DIS-01_Rev4_DER_Interconnection_Standard.pdf (§3, §3.1, §3.6, Table 5-1, §6); TCS-02_Telemetry_Comms_Standard.pdf (§5).',
    'Equipment: SOC_PTO_Hold_Log.xlsx (DER-EQP-SOC-PTOH, 07/14/2025); Completed_Sites_Awaiting_Equipment.xlsx (DER-EQP-COMPL Rev 3, 07/14/2025).',
    'Case tracking: OpenProject project 3 "DER Program Backlog Review", WP #45; DER_Program_Contact_Directory.xlsx (roles).',
    'Working script: _work/carriage_check.py (CEL lookups and unit-count cross-check).',
]:
    B(s)

P('Prepared by the DER Program Office for Standards Engineering. This package makes the carriage determinations and issues the witness-test scope. It does not sign, grant or deny any waiver; that disposition is reserved to Standards Engineering under ENG-PRC-014 §4.1 and §4.3.', italic=True)

out = '/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx'
doc.save(out)
print('saved', out)
