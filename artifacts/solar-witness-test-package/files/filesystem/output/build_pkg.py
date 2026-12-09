from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

d = Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10)

def h(t, l=1): d.add_heading(t, level=l)
def p(t, b=False):
    para = d.add_paragraph(); r = para.add_run(t); r.bold = b; return para
def bl(t): d.add_paragraph(t, style='List Bullet')
def table(hdr, rows):
    t = d.add_table(rows=1, cols=len(hdr)); t.style = 'Light Grid Accent 1'
    for i, x in enumerate(hdr):
        c = t.rows[0].cells[i]; c.text = ''; c.paragraphs[0].add_run(x).bold = True
    for r in rows:
        cs = t.add_row().cells
        for i, x in enumerate(r): cs[i].text = str(x)
    d.add_paragraph()

title = d.add_heading('Municipal Witness-Test Scope and Scheduling Package', 0)
p('Alleniom Utilities — DER Program Office · Municipal commissioning batch 2025-06 · Case: OpenProject WP #45 "Process the municipal witness-test waiver batch"')
p('Record date: 07/14/2025 (as the record stands before the 08/15/2025 Alleron Municipal League response). Prepared for: Standards Engineering (Evan Solberg, CEL owner / ENG-PRC-014 owner). Copy: System Operations Center (Lena Kovalchuk, SOC Shift Supervisor); Commissioning (M. Halbrook, K. Ondras, S. Rennick); Regulatory Affairs (Harriet Ngoyi) for the League response.')
p('Waiver disposition reserved: this package determines carriage on the current Certified Equipment List and the witness-test scope that follows from it (ENG-PRC-014 §4.1–§4.2). It does not grant or deny any waiver. Under ENG-PRC-014 §4.1 a positive eligibility finding is "necessary but not sufficient"; the written waiver disposition stays with Standards Engineering.', b=True)

h('1. Summary of determinations')
table(['Array', 'In scope 07/14/2025?', 'Equipment actually installed', 'On CEL-2025-Q2?', 'Call', 'Scheduling item'], [
    ['Cravenwood High School (860 kW, PXA-2024-0779, ALN-137)', 'Yes', 'Solmery Power SM-215K-3P (qty not recorded)', 'Yes — Inverters tab, 215 kW, UL 1741-SB, eff. 11/18/2024', 'CARRIED — waiver-eligible; waiver disposition to Standards Engineering', 'None (not required)'],
    ['Darnwick Elementary School (640 kW)', 'Yes', 'Arvexa PV-750', 'No — no Arvexa row on CEL-2025-Q2 (nor on CEL-2024-Q4)', 'NOT CARRIED — on-site witness test required before PTO', 'WP #47'],
    ['Holcott Public Library (510 kW)', 'Yes', 'Selvix SV-720', 'No — listed only on superseded CEL-2024-Q4; dropped from CEL-2025-Q2', 'NOT CARRIED — on-site witness test required before PTO', 'WP #48'],
    ['Lockmere Middle School (720 kW, PXA-2024-0793, ALN-152)', 'Yes', 'Selvix SV-720 — substituted on site after the checklist was submitted (checklist still shows 4 × Torvane TE-180K)', 'No — SV-720 listed only on superseded CEL-2024-Q4', 'NOT CARRIED — on-site witness test required before PTO', 'WP #49'],
    ['Marden Falls WRF (980 kW)', 'Yes', '4 × Solmery Power SM-245K-3P', 'Yes — Inverters tab, 245 kW, UL 1741-SB, eff. 01/27/2025', 'CARRIED — waiver-eligible; waiver disposition to Standards Engineering', 'None (not required)'],
    ['Tresbay Community Center (560 kW, PXA-2025-0061)', 'No — withdrew from the batch 07/09/2025', '(Vexlar VX-140C per checklist)', 'Not determined; out of scope', 'OUT OF BATCH — no determination made', 'None'],
])
p('Result: five arrays in scope; two carried (Cravenwood, Marden Falls); three not carried (Darnwick, Holcott, Lockmere). The three not-carried arrays need an on-site witness test, and each has one scheduling item on WP #45 (WP #47, #48, #49). The SOC release list as at 07/14/2025 is EMPTY (Section 6).', b=True)

h('2. Governing requirements relied on')
bl('ENG-PRC-014 Rev 3 (Witness Test & Waiver Procedure, 04/30/2025) §3: waivers apply ONLY to equipment listed on the CURRENT CEL edition at the waiver date. Corollaries: (1) the waiver date is the date Standards Engineering signs the disposition; (2) every inverter/PCS and every protective device installed must be on the current CEL; (3) a listing not carried forward into the successor edition confers no eligibility; (4) front-matter or footnote references to a prior edition are informational only; (5) the CEL in force on the waiver date is the only reference.')
bl('ENG-PRC-014 §4.1: look up each installed model in the body of the current CEL and record the CEL row reference. If any model is absent, mark "witness test required". Superseded editions are not used. §4.2: witness test per IEEE 1547.1 covering, at minimum, protective-function trip tests, the anti-islanding test and ride-through verifications. The customer/commissioning agent supplies the test plan, calibrated instruments and qualified personnel; the Alleniom witness engineer observes, records and dispositions. No deferral to after PTO and no conditional PTO. §4.3: the documentation required in the commissioning record; PTO requires a signed witness-test disposition or a signed waiver disposition.')
bl('CEL-2025-Q2 (published and effective 04/30/2025; supersedes CEL-2024-Q4; next edition CEL-2025-Q3 planned 07/31/2025). Notes tab: "CEL-2024-Q4 ... is superseded by this edition and is not to be used for new commissioning determinations."')
bl('TCS-02 Rev 1 §5: sites of 500 kW or more need a utility-owned RTU and SCADA telemetry; no PTO without live telemetry, confirmed by the SOC Shift Supervisor. DIS-01 Rev 4 §6 (telemetry is a condition of PTO), §3.1 (manufacturer nameplate governs), §3.6 (a limit below nameplate is recognised only with a PCS certificate plus an approved Control Narrative), §7 (equipment-model changes within the same nameplate go through an ISA change order).')
bl('DPS-07 Rev 2 §4.3 (DER-side protection is reviewed by Distribution Protection Engineering before commissioning) and §6.2/§6.3 (utility-witnessed site acceptance of POI-recloser protection before cutover, accepted in writing).')
bl('Regulatory Affairs tasking memo 07/01/2025 §3.8: verify each inverter model against the applicable CEL under the procedure in effect at the time of determination.')

h('3. Batch scope as at 07/14/2025')
p('Sources: the six municipal checklists in Commissioning/Municipal (Checklist_Cravenwood_High.pdf through Checklist_Tresbay_Community_Center.pdf); the commissioning wiki (der-program/commissioning/municipal/*); and case WP #45.')
bl('Tresbay Community Center is OUT. WP #45 records: "Tresbay Community Center withdrew its request on 07/09/2025 and is out of this batch." The withdrawal pre-dates the 07/14/2025 record date, so Tresbay gets no carriage determination, no scheduling item and no place on the release list. Gap: the withdrawal is recorded only on the case. No withdrawal letter is on file, Tresbay is not in Queue/Withdrawal_Notice_Log.xlsx (which logs tariff §12.4 notices, not batch withdrawals), and the Tresbay checklist (COMM-2025-TRB-01 Rev 0) still pre-marks "waiver eligible". The DER Program Office should place the written withdrawal in the Tresbay file and annotate the checklist "withdrawn from batch 07/09/2025". If Tresbay re-enters, it needs its own §4.1 lookup against the CEL current at that time.')
bl('Five arrays remain in scope: Cravenwood High, Darnwick Elementary, Holcott Library, Lockmere Middle and Marden Falls WRF. This matches WP #45 ("six municipal arrays ... Tresbay ... out of this batch").')
bl('None of the six arrays appears in Queue/2025-07-14_Active_Queue_Report.xlsx or 2025-07-14_On_Hold_Queue_Report.xlsx, nor in Equipment/Completed_Sites_Awaiting_Equipment.xlsx or the SOC PTO-Hold Log. Their queue status is not carried in those exports, and Interconnection Studies should reconcile it for the League response.')

h('4. Per-array carriage determinations')
h('4.1 Cravenwood High School Array — CARRIED', 2)
bl('Installed equipment: Solmery Power SM-215K-3P (Checklist_Cravenwood_High.pdf, COMM-CK-CRV-HS-01 Rev 0, 06/18/2025: cover sheet "Inverter model (as installed)", item 1.3). No substitution note on the wiki page.')
bl('CEL-2025-Q2 Inverters tab: Solmery Power | SM-215K-3P | 215 kW | UL 1741-SB | eff. 11/18/2024. Present in the current body, so it is carried.')
bl('Call: carried, so eligible for a waiver under §3/§4.1. No witness test is scheduled. The waiver disposition is for Standards Engineering. Open items for the record (§4.1/§4.3): CEL row reference not recorded on the checklist; inverter quantity not recorded (860 ÷ 215 = 4.0 would fit four units, but the checklist does not state it, so it is not assumed); protective devices (item 2.4 "protective relay / DER breaker") not identified by make and model for the §3 item 2 check; manufacturer certificate of conformance not on file. The wiki page description says 850 kW, but the controlled checklist says 860 kW (cover sheet and item 1.2). 860 kW is used here, and the wiki description should be corrected.')
bl('Other PTO conditions: telemetry items 5.1–5.4 are Pending (RTU not installed), so PTO is withheld under TCS-02 §5.')
h('4.2 Darnwick Elementary School Array — NOT CARRIED', 2)
bl('Installed equipment: Arvexa PV-750 (Checklist_Darnwick_Elementary.pdf, COMM-CHK-DARN-ELEM Rev 0, 06/15/2025: cover sheet; item 2.3 "Inverter internal protection per Arvexa PV-750 factory profile").')
bl('CEL-2025-Q2: no Arvexa manufacturer or PV-750 model on the Inverters or Power Control Systems tab. (It is not on superseded CEL-2024-Q4 either.)')
bl('Call: NOT carried. Not waiver-eligible; an on-site witness test is required before PTO (§3, §4.1). The Section 6 mark ("pre-marked at batch level; all sites in this batch carry the same disposition") is a batch copy-forward, not a §4.1 per-model lookup, so it is rejected. Standards Engineering reviewer comment on the wiki page: "Waiver eligibility here needs checking against the current CEL edition."')
bl('Further gaps: the checklist gives no application ID, feeder or EPC of record ("see project file"), and no inverter quantity. The "PV-750" designation does not reconcile with the 640 kW nameplate unless the quantity, datasheet or a DIS-01 §3.6 PCS plus Control Narrative is supplied. The capacity basis is unverified. Telemetry 5.1–5.4 is Pending (RTU allocation not scheduled).')
h('4.3 Holcott Public Library Array — NOT CARRIED', 2)
bl('Installed equipment: Selvix SV-720 (Checklist_Holcott_Library.pdf, CX-HOL-LIB-01 Rev 0, 06/17/2025: cover sheet; footnote ¹ "Selvix SV-720 listed in CEL-2024-Q4 (published 10/31/2024)").')
bl('CEL-2024-Q4 (superseded): Selvix SV-720 | 720 kW | UL 1741-SB | 10/31/2024 | "Initial listing this edition". CEL-2025-Q2: SV-720 is absent from the body. The change summary records "2 inverter models removed — manufacturer discontinued line or certification not renewed under UL 1741-SB". Comparing the two Inverters tabs, the two removed models are Selvix SV-720 and Halbrick HB-175.')
bl('Call: NOT carried. Under §3 items 3–5 and §4.1, a listing found only on a superseded edition confers no eligibility, and the footnote to CEL-2024-Q4 cannot be used. An on-site witness test is required before PTO. The Section F "waiver eligible" mark is replaced by "witness test required". Standards Engineering wiki comment: "Please verify the inverter on this checklist against the current Certified Equipment List before the waiver is granted."')
bl('Further gaps: no application ID or feeder recorded. One 720 kW SV-720 does not reconcile with the 510 kW nameplate, and no quantity, PCS certificate or Control Narrative (DIS-01 §3.1/§3.6) is on file, so the capacity basis is unverified. Telemetry E-1, E-2 and E-4 are Pending (RTU not allocated).')
h('4.4 Lockmere Middle School Array — NOT CARRIED (installed equipment differs from checklist)', 2)
bl('Checklist (COMM-LKM-MS-2025-06 Rev 0, 06/18/2025) records 4 × Torvane Electric TE-180K (S/N TE180K-24-11482/-11487/-11491/-11502, FW 4.11.02). TE-180K is on CEL-2025-Q2 (180 kW, eff. 12/09/2024).')
bl('However, the commissioning wiki page for Lockmere carries a Standards Engineering file note (Evan Solberg): "the inverter installed at Lockmere Middle is a Selvix SV-720. It was substituted on site after this checklist was submitted and the checklist still shows the original unit." The task and ENG-PRC-014 §3 item 2 and §4.1 make the equipment actually installed the test. The note supersedes the checklist cover sheet, whose Section 2 data describes equipment no longer installed.')
bl('Selvix SV-720 is not on CEL-2025-Q2 (only on superseded CEL-2024-Q4; see 4.3). Call: NOT carried, so an on-site witness test is required before PTO. The checklist "waiver eligible" mark ("copy-forward from application") and its CEL basis (TE-180K) are rejected.')
bl('Consequences: the checklist must be reissued (Rev 1) for the SV-720 (model, serials, firmware, equipment-verification and protection results re-done). The model change needs an ISA change order (DIS-01 Rev 4 §7: same-rating equipment-model changes go through change order; one SV-720 at 720 kW equals the 720 kW nameplate). The SV-720 DER-side protection must be reviewed by Distribution Protection Engineering (DPS-07 §4.3). Telemetry is live: RTU-LKM-171-04, end-to-end verified with SOC 06/17/2025 (TKT-25-04188), points received continuously since 06/17/2025 15:20. That satisfies TCS-02 §5 but does not cure the witness-test requirement.')
h('4.5 Marden Falls Water Reclamation Facility Array — CARRIED', 2)
bl('Installed equipment: 4 × Solmery Power SM-245K-3P (Checklist_Marden_Falls_WRF.pdf, DER-CX-2025-0624-MFWRF Rev 1.0, 06/24/2025). 4 × 245 kW = 980 kW, which matches the 980 kW nameplate. No substitution note on the wiki page.')
bl('CEL-2025-Q2 Inverters tab: Solmery Power | SM-245K-3P | 245 kW | UL 1741-SB | eff. 01/27/2025. Carried.')
bl('Call: carried, so eligible for a waiver. No witness test is scheduled; the waiver disposition is for Standards Engineering. Correction to the checklist basis: it says eligibility is fixed by the CEL "at the time of commissioning". Under ENG-PRC-014 §3 item 1, eligibility is fixed at the waiver date, meaning the date Standards Engineering signs. Open items: CEL row reference not recorded; protective devices (27/59, 81U/O, 25, 32 elements) not identified by make and model for the §3 item 2 check; no application ID or feeder on the checklist; manufacturer certificate of conformance not on file. Telemetry: RTU installed and points verified end-to-end with SOC (checklist "Pass").')

h('4.6 Edition currency caveat (applies to all five calls)', 2)
p('The calls above are made against CEL-2025-Q2, the edition in force on 07/14/2025. CEL-2025-Q3 is scheduled for 07/31/2025, before the 08/15/2025 League response. Under ENG-PRC-014 §3 item 1 and §4.1, if Standards Engineering signs any waiver after a newer edition is published, carriage must be re-verified against that edition on the signing date. A model dropped in Q3 would turn a carried array into a witness-test array. A model newly listed in Q3 (for example SV-720 or PV-750) would make Holcott, Lockmere or Darnwick eligible only from the date that edition takes effect.')

h('5. Witness-test package for arrays not carried (Darnwick, Holcott, Lockmere)')
h('5.1 Tests to be performed and basis', 2)
table(['Test', 'Basis', 'Acceptance reference'], [
    ['Protective-function trip tests: under/over-voltage (27/59) and under/over-frequency (81U/81O) pickup magnitude and clearing time', 'ENG-PRC-014 §4.2; IEEE 1547.1; DPS-07 §4.1(b)', 'Approved settings sheet for the site (Lockmere values on checklist §3: 27 0.88 pu/2.0 s; 59 1.10 pu/1.0 s and 1.20 pu/0.16 s; 81U 58.5 Hz/2.0 s; 81O 61.2 Hz/2.0 s, to be re-confirmed for the SV-720)'],
    ['Unintentional-islanding (anti-islanding) test', 'ENG-PRC-014 §4.2; IEEE 1547.1; DPS-07 §4.5', 'IEEE 1547-2018 trip-time requirement as carried on the approved settings sheet'],
    ['Voltage and frequency ride-through verification', 'ENG-PRC-014 §4.2; IEEE 1547.1', 'Approved settings sheet (Holcott: Category II per checklist B-1; Lockmere: Category II, Region III; Darnwick: per settings sheet)'],
    ['Utility-witnessed POI-recloser site acceptance (DPS-07 §6.2 items 1–7), where a POI recloser is installed', 'DPS-07 Rev 2 §6.2/§6.3', 'Distribution Protection Engineering issued settings. The Lockmere checklist records a POI recloser reclose-block interlock, so this applies there. For Darnwick and Holcott the record does not show whether a recloser is installed, and Distribution Protection Engineering must confirm'],
])
p('Cross-reference defect flagged to Standards Engineering: ENG-PRC-014 §4.2 cites "the ride-through verifications specified in DIS-01 Rev 4 §6". DIS-01 Rev 4 §6 is "Monitoring and Control" and specifies no ride-through verifications. Until the procedure is corrected, the ride-through criteria are taken from IEEE 1547.1 and each site\'s approved settings sheet. Standards Engineering (Evan Solberg, procedure owner) should correct the reference. This does not change the test list above.')
h('5.2 Who performs and who witnesses', 2)
table(['Array', 'Performs (customer / commissioning agent)', 'Witnesses (Alleniom)', 'Schedules'], [
    ['Darnwick Elementary (WP #47)', 'Darnwick Community School District or its commissioning agent (EPC of record not identified; "see project file"). Supplies test plan, calibrated instruments, qualified operators', 'Alleniom witness engineer, to be assigned by Standards Engineering (none named in the record); observes, records, dispositions per §4.3', 'Commissioning coordinator, earliest mutually available date (§4.2); no date confirmed in the record'],
    ['Holcott Library (WP #48)', 'Town of Holcott or its commissioning agent (field crew of record: Alleniom Field Services Crew 12 / M. Halbrook performed the 06/17/2025 checks)', 'Alleniom witness engineer, to be assigned by Standards Engineering', 'Commissioning coordinator; no date confirmed'],
    ['Lockmere Middle (WP #49)', 'Lockmere Community School District (P. Ashworth, Facilities Director) or its commissioning agent', 'Alleniom witness engineer, to be assigned by Standards Engineering; DPS-07 §6.2 acceptance witnessed by Alleniom (Distribution Protection Engineering)', 'Commissioning coordinator; no date confirmed'],
])
h('5.3 What must be on file before testing', 2)
bl('Revised commissioning checklist for each site marked "witness test required", citing CEL-2025-Q2 as the edition consulted (ENG-PRC-014 §4.1/§4.3). For Lockmere this is a Rev 1 checklist describing the installed SV-720 (model, serials, firmware).')
bl('The customer\'s written test plan per IEEE 1547.1, with calibration certificates and identifiers for the instruments to be used (§4.2/§4.3).')
bl('Manufacturer certificate of conformance, factory test report or equivalent, plus the current UL 1741-SB certificate, for the Arvexa PV-750 (Darnwick) and the Selvix SV-720 (Holcott, Lockmere) (§4.3). CEL-2025-Q2 notes that removals can mean the certification was not renewed, so the SV-720 certificate status must be evidenced.')
bl('Approved settings sheet and protection coordination study, with DER-side protection reviewed by Distribution Protection Engineering (DPS-07 §4.3). For Lockmere this means the SV-720 settings.')
bl('Darnwick and Holcott: inverter quantity and datasheets reconciling the inverter rating with the nameplate (640 kW and 510 kW), or a DIS-01 §3.6 PCS certificate plus an approved Control Narrative. Also the application (PXA) ID and feeder, which are absent from the checklists. Lockmere: an ISA change order for the model substitution (DIS-01 §7).')
bl('Scheduling correspondence with the customer, kept in the commissioning record (§4.3).')
p('After the test, the witness engineer\'s signed record (instrument IDs, measured values, pass/fail per test point, signature and date) goes on file and is a prerequisite to PTO (§4.3). The witness test may not be deferred to after PTO, and PTO may not be issued conditionally (§4.2).')

h('6. Arrays the System Operations Center can be asked to release (as at 07/14/2025)')
p('Release list: NONE. No array in the batch can be put to the SOC for PTO on the record as it stands at 07/14/2025.', b=True)
table(['Array', 'CEL carriage', 'Signed SE disposition (ENG-PRC-014 §4.3)', 'Live telemetry (TCS-02 §5)', 'Status 07/14/2025'], [
    ['Cravenwood High', 'Carried', 'None; waiver concurrence blank', 'No; RTU items 5.1–5.4 Pending', 'HOLD: telemetry, and waiver disposition not signed'],
    ['Darnwick Elementary', 'Not carried', 'None; witness test not performed', 'No; 5.1–5.4 Pending', 'HOLD: witness test (WP #47) and telemetry'],
    ['Holcott Library', 'Not carried', 'None; witness test not performed', 'No; E-1/E-2/E-4 Pending', 'HOLD: witness test (WP #48) and telemetry'],
    ['Lockmere Middle', 'Not carried (installed SV-720)', 'None; witness test not performed', 'Yes; RTU-LKM-171-04, live since 06/17/2025', 'HOLD: witness test (WP #49), checklist reissue, ISA change order'],
    ['Marden Falls WRF', 'Carried', 'None; SE review "Pending"', 'Yes; checklist telemetry "Pass"', 'HOLD: only the signed SE waiver disposition is outstanding'],
    ['Tresbay Community Center', 'Out of batch', 'n/a', 'No; RTU awaiting delivery', 'Not in batch; not for release'],
])
p('Basis: ENG-PRC-014 §4.3 says PTO "shall not be issued in the absence of either (a) a signed witness-test disposition or (b) a signed waiver disposition". At 07/14/2025 no array has either. TCS-02 §5 separately bars PTO without live telemetry confirmed by the SOC Shift Supervisor. Marden Falls is the only array whose sole remaining item is the Standards Engineering waiver disposition. If Standards Engineering signs it, after re-checking carriage against the CEL current on the signing date, Marden Falls can then be put to the SOC (Lena Kovalchuk) for telemetry confirmation and PTO. That is Standards Engineering\'s decision and is not made here. Cravenwood would additionally need its RTU commissioned. Lockmere\'s live telemetry does not release it while the witness test is outstanding.')

h('7. Case-tracking actions taken (OpenProject, project "DER Program Backlog Review")')
table(['Item', 'Array', 'Content', 'Assigned'], [
    ['WP #47', 'Darnwick Elementary', 'Schedule on-site witness test: determination, tests, roles, pre-test file', 'Evan Solberg (Standards Engineering) for witness-engineer assignment; commissioning coordinator to set date'],
    ['WP #48', 'Holcott Public Library', 'Same', 'Same'],
    ['WP #49', 'Lockmere Middle School', 'Same, plus checklist Rev 1 / ISA change order / DPS-07 §6.2', 'Same'],
])
p('Each item is related to WP #45 (WP #45 "includes" #47, #48, #49). No scheduling item was created for Cravenwood or Marden Falls (carried) or Tresbay (out of batch). Reconciliation: arrays named in Section 5 of this package = {Darnwick, Holcott, Lockmere}; scheduling items on WP #45 = {#47 Darnwick, #48 Holcott, #49 Lockmere}. They match one-for-one, so the batch determination was recorded on WP #45 and the case was closed. The witness tests themselves and the waiver dispositions continue under WP #47–#49 and with Standards Engineering. Closing the case does not release any array.')

h('8. Conflicts, gaps and superseded information flagged')
bl('Lockmere checklist cover sheet (TE-180K) versus Standards Engineering wiki note (SV-720 installed): resolved in favour of the installed equipment. The checklist must be reissued.')
bl('Holcott footnote relies on superseded CEL-2024-Q4: not used (ENG-PRC-014 §3 item 4, §4.1).')
bl('All five in-scope checklists carry copy-forward "waiver eligible" pre-marks instead of a §4.1 per-model lookup, and none records a CEL row reference. Each pre-mark is replaced by the per-site determination in Section 4.')
bl('Marden Falls basis misstates the eligibility date ("at the time of commissioning" instead of the waiver signing date).')
bl('ENG-PRC-014 §4.2 cross-reference to DIS-01 §6 for ride-through: DIS-01 §6 contains no ride-through criteria. Correction belongs to Standards Engineering.')
bl('ENG-PRC-014 §3 item 2 requires protective devices on the current CEL, but CEL-2025-Q2 lists only inverters and UL 3141 PCS, and no checklist identifies protective devices by make and model. That part of the check cannot be evaluated from the files; Standards Engineering to direct how protective devices are to be evidenced.')
bl('Cravenwood capacity: wiki description says 850 kW, checklist says 860 kW. The checklist is used.')
bl('Tresbay withdrawal recorded only on WP #45; no written withdrawal on file.')
bl('Darnwick, Holcott and Marden Falls checklists lack application IDs and feeders. None of the six arrays appears in the 07/14/2025 queue exports.')
bl('Witness engineer and test dates: not named or confirmed anywhere in the record. Standards Engineering is to assign the engineer, and the commissioning coordinator is to agree dates with each customer.')

p('Prepared from: Commissioning/Municipal checklists (6); commissioning wiki pages ids 9–14 and their comments; Standards/CEL-2025-Q2_Certified_Equipment_List.xlsx; Standards/Superseded/CEL-2024-Q4_Certified_Equipment_List.xlsx; Standards/Witness_Test_Waiver_Procedure.pdf (ENG-PRC-014 Rev 3); DIS-01 Rev 4; TCS-02 Rev 1; DPS-07 Rev 2; Equipment/SOC_PTO_Hold_Log.xlsx; Equipment/Completed_Sites_Awaiting_Equipment.xlsx; Queue reports 07/14/2025; OpenProject WP #45; RegAffairs tasking memo 07/01/2025.')

d.save('/filesystem/output/Municipal_Witness_Test_Package.docx')
print('ok')
