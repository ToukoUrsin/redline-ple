from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2.2)
sec.top_margin = sec.bottom_margin = Cm(2.0)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), color)
    tcPr.append(s)

def para(text='', bold=False, size=None, italic=False, align=None, space_after=4):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p

def rich(parts, style=None, space_after=4):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    p.paragraph_format.space_after = Pt(space_after)
    return p

def bullet(text, boldlead=None):
    p = doc.add_paragraph(style='List Bullet')
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def head(text, lvl=1):
    h = doc.add_heading(text, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h

def table(rows, widths=None, header=True, fs=9):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            p = c.paragraphs[0]; r = p.add_run(str(val)); r.font.size = Pt(fs)
            if header and i == 0:
                r.bold = True; shade(c, 'D9E2F3')
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------------- Letterhead ----------------
para('ALLENIOM UTILITIES — DER PROGRAM OFFICE', bold=True, size=13, space_after=0)
para('4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com', size=9, space_after=8)
para('MEMORANDUM', bold=True, size=16, space_after=6)

table([
    ['To', 'Lena Kovalchuk, SOC Shift Supervisor, System Operations Center (lena.kovalchuk@alleniom.com)'],
    ['From', 'DER Program Office — reviewing engineer (P.E.), for signature below'],
    ['cc', 'S. Rennick, Commissioning, DER Program Office; Marcus Deele, SCADA/EMS Engineering; Evan Solberg, Standards Engineering'],
    ['Date', '07/14/2025 (drafted on the record as it stands at 07/14/2025)'],
    ['Subject', 'Permission to Operate for Corwyn Office Complex PV (PXA-2023-0629), 700 kW ac, feeder ALN-072 — '
                'requested date 08/04/2025'],
    ['Reference', 'Corwyn Realty Partners PTO request of 07/10/2025 (Nadia Ferreira-Holt); ISA-Corwyn-Office-Complex '
                  '(executed 09/12/2024); Commissioning Checklist CX-CW-01 Rev 2 (07/14/2025)'],
], widths=[2.6, 14.0], header=False, fs=9.5)

# ---------------- 1 Answer ----------------
head('1. Answer', 1)
rich([('No. Permission to Operate cannot issue on 08/04/2025 on the record as it stands. Hold it. ', True),
      ('The telemetry condition of ISA §6.2 and §7.2 and TCS-02 §5 is not met, and the record shows it cannot be met as the site '
       'is built. The customer-furnished station service to the Company\'s RTU comes from the Facility\'s own PV switchboard. '
       'That switchboard is live only when the POI recloser is closed, and ISA §6.1 requires the recloser to stay open '
       'until Permission to Operate. So at the moment of issue the RTU is either on a UPS with an unproven runtime or '
       'dark. In neither case can the SOC Shift Supervisor confirm under TCS-02 §5(c) that every required point is valid '
       '"at the moment Permission to Operate is issued". The only SOC confirmation on file is dated 07/08/2025. It was given '
       'during the witness test with the recloser closed, and it came before the 07/10/2025 request.', False)])
rich([('The other ISA §6.2 conditions that this Office reviews are met: witness test, AHJ final approval, CEL check, '
       'certificate of conformance and revenue meter (Section 4). They do not stand in the way. ', False),
      ('No further ruling, waiver or escalation is needed on them.', True)])
rich([('Can the 08/04/2025 date be saved? ', True),
      ('From 07/15/2025 to 08/01/2025 there are 14 business days (21 calendar days from 07/14/2025 to 08/04/2025). '
       'The corrective work is a small scope: a 120 V branch-circuit re-feed, a permit revision and inspection, an '
       'acceptance and a re-confirmation. It is physically possible in that window only if Corwyn Realty Partners starts '
       'at once and the City of Wrenford can inspect in time. Nothing on the record shows the work has been designed, '
       'permitted, booked or started. Corwyn Realty Partners has not yet been told it is needed. The Office therefore does '
       'not support 08/04/2025. Do not issue on that date on the strength of CX-CW-01 Rev 2. The hold lifts only when '
       'every item in Section 3 is closed on the record and the Office reissues this determination in writing. The issue '
       'date will then be the date of your own TCS-02 §5 confirmation.', False)])

# ---------------- 2 Basis ----------------
head('2. Basis: the conditions for Permission to Operate', 1)
para('ISA-Corwyn-Office-Complex §6.2 (restated in the Executed Summary): "Parallel operation begins only with the Company\'s '
     'written permission to operate, issued once the Company\'s facilities are commissioned and accepted, telemetry is live '
     'at the System Operations Center, the witness test is complete, and the authority having jurisdiction has given final '
     'approval of the customer\'s facilities." Tariff §12.6 also requires the Company\'s written Permission to Operate before '
     'interconnection service begins. Under ISA §4.2 the order of precedence is Tariff, then Standards (DIS-01 Rev 4, DPS-07 Rev 2, '
     'TCS-02, CEL), then the ISA.')
table([
    ['ISA §6.2 condition', 'Governing requirement', 'Record at 07/14/2025', 'Status'],
    ['Company\'s facilities commissioned and accepted', 'TCS-02 §3.6; DPS-07 §6.2, §6.3',
     'CX-CW-01 Rev 2: RTU end-to-end test accepted (M. Deele) and POI recloser site acceptance items 1–7 accepted '
     '(N. Achterberg, P.E.), both 07/08/2025; RM-0629 set and tested by Alleniom Metering 07/08/2025',
     'Under separate review (RTU and recloser). Not assessed here. RM-0629: on file'],
    ['Telemetry live at the SOC', 'ISA §7.2; TCS-02 §5(a)–(c), §3.4; DIS-01 §6',
     'SOC confirmation dated 07/08/2025, given during witness-test parallel operation, before the 07/10/2025 request. RTU '
     'station service fed from SWBD-PV through TX-1 and PP-1 circuit 1, which is de-energized while the POI recloser is '
     'open (Section 3)',
     'NOT MET — stands in the way'],
    ['Witness test complete', 'ENG-PRC-014 Rev 3 §4.1–§4.3',
     'WT-0629-01, 07/08/2025: 40 trip-time points and the facility anti-islanding and enter-service tests all pass; signed '
     'M. Halbrook, P.E.', 'Met'],
    ['AHJ final approval of customer facilities', 'Permit WEP-25-0317 (NEC 2023, Ord. 24-118)',
     'City of Wrenford Certificate of Final Approval, 07/02/2025, "no corrections"', 'Met for the work as permitted. '
     'The Section 3 re-feed will change permitted work'],
], widths=[3.4, 3.4, 6.8, 3.0])

# ---------------- 3 Obstacles ----------------
head('3. What stands in the way', 1)

head('Item 1 — The RTU station service depends on the POI recloser being closed', 2)
rich([('What it is. ', True),
      ('The customer provides the station AC supply to the Company\'s RTU on the POI pole. It runs SWBD-PV (40 A two-pole '
       'breaker), then auxiliary transformer TX-1 (15 kVA, 480 V to 120/240 V), then panel PP-1 circuit 1 ("dedicated 20 A '
       'circuit to the utility RTU enclosure on the POI pole, through the 1.5 kVA online UPS in that enclosure"). The only source '
       'of SWBD-PV is T-1. T-1 is fed through PSW-1 and the 13.2 kV primary conductors from the Point of Interconnection, and '
       'the point of common coupling coincides with the POI (ISA §1.3, Exhibit A). The Facility serves no other load. With the '
       'POI recloser open, the RTU therefore has only its UPS. ISA §6.1 requires the recloser to be kept open at all times '
       'before Permission to Operate except for the witness test. It was closed only from 08:10 to 15:35 on 07/08/2025 under '
       'DO-2025-0677 (WT-0629-01). On the record\'s own 5.5 h runtime figure, the RTU UPS would have run out by about 21:05 on '
       '07/08/2025. Nothing on the record shows telemetry has been live since.', False)])
rich([('A related point. ', True),
      ('The per-inverter points that reach the RTU over the COM-RTU bus have the same dependency. These are gross generation '
       'and block status (TCS-02 §6.1). Inverter control power is "internal, from the inverter\'s own ac output terminals" '
       '(E-101). With the recloser open, those points cannot be valid either.', False)])
rich([('After Permission to Operate, the same arrangement means any opening of the POI recloser takes away the RTU\'s '
       'supply. That includes a protective trip and a Company opening under ISA §8.3 for an emergency, for work or on loss of '
       'telemetry. Telemetry is lost once the UPS runs out, which is the condition the SOC needs it for under ISA §8.4 and '
       'DPS-07 §6.5. TCS-02 §3.4 requires a UPS-backed supply "sufficient to maintain telemetry through short-duration station '
       'outages". It does not allow a design in which the RTU\'s normal supply is lost whenever the Facility is disconnected. '
       'An independent customer source is on site: DAS-1 is fed from office building panel LP-2, circuit 14 (E-401). That is '
       'the same arrangement as the Prairie Corridor RTU drawing SCADA-PC-RTU-DWG-01, where station service is taken from '
       'the customer\'s building panel LP-2.', False)])
rich([('What it rests on. ', True),
      ('ISA §5.2 (customer provides "the station service and communications entrance for the RTU"); ISA §6.1, §6.2, §7.2; '
       'TCS-02 §3.1 (customer provides station AC service per the site-specific RTU installation drawing), §3.4, §5(c); DIS-01 '
       'Rev 4 §6; Equipment Schedule E-101 Rev C (rows SWBD-PV, TX-1, PP-1, INV-C1 to INV-C5); Monitoring and Communications '
       'Schedule E-401 Rev C (DAS-1, COM-RTU); WT-0629-01 (parallel times).', False)])
rich([('What has to be done, and by whom.', True)])
bullet(' Re-feed PP-1 circuit 1, the RTU branch circuit, from a source that does not depend on the POI recloser, for '
       'example an office-building panel such as LP-2. Submit the revised design (E-101/E-401 revision) to SCADA/EMS '
       'Engineering. Owner: Corwyn Realty Partners, through its contractor Brantley Electric Company (K. Osei), at its own '
       'cost (ISA §5.2, §7.2).', 'Corwyn Realty Partners / Brantley Electric —')
bullet(' The branch circuit and its underground run are permitted work, inspected on 06/03/2025 (underground, including '
       'the auxiliary circuit to the POI pole) and 06/23/2025. Obtain a permit revision or new permit and the inspections '
       'from the City of Wrenford (Dolores Achebe, Chief Electrical Inspector). Under the permit, the revised work is not '
       'energized before approval.', 'Brantley Electric (permit holder WEP-25-0317) —')
bullet(' Confirm in writing that the revised supply meets the site-specific RTU installation drawing and TCS-02 §3.4. '
       'Also state how the inverter-sourced points are to be valid at the moment of issue, given that inverter control power '
       'comes from the inverter ac terminals.', 'SCADA/EMS Engineering (Marcus Deele) —')
bullet(' Give Corwyn Realty Partners written notice of the hold and of this work under ISA §13.1 and §13.3 (attention '
       'Nadia Ferreira-Holt, Director of Property Operations, 2400 Corwyn Parkway, Wrenford, Alleron 04WR). Corwyn asked on '
       '07/10/2025 to be told what stands in the way. No e-mail address for Corwyn is on the record, so use certified mail '
       'or hand delivery, or e-mail with confirmation of receipt once an address is obtained.',
       'DER Program Office, Commissioning (S. Rennick) —')
rich([('Before 08/04/2025? ', True),
      ('Possible only if it starts at once. The scope is a 20 A, 120 V circuit, but it needs design, trenching or a building '
       'route to the POI pole, an AHJ permit revision with underground and final inspections, and SCADA/EMS acceptance. All '
       'of this must fit in 14 business days (07/15–08/01/2025). The route length and the City\'s inspection lead time are not '
       'on the record. Nothing shows the work has started. Not supported for 08/04/2025.', False)])

head('Item 2 — The UPS ride-through is not demonstrated, and there is no site-specific RTU drawing on file', 2)
rich([('What it is. ', True),
      ('E-101 states "1.5 kVA online UPS ... (5.5 h at the RTU load)". The record names neither the UPS make and model nor '
       'the enclosure load, and no load or runtime calculation is on file. No Corwyn site-specific RTU installation drawing '
       '(TCS-02 §3.1) is in the record. The only one is SCADA-PC-RTU-DWG-01 for Prairie Corridor. Whether the Corwyn UPS meets '
       'the 4 h minimum of TCS-02 §3.4 therefore cannot be evaluated from the files. The 5.5 h figure is not accepted as shown.', False)])
rich([('Why the stated figure is not accepted. ', True),
      ('The only 1.5 kVA online UPS data on file is the Corvane OL-1500R sheet (OL1500R-DS Rev 4), and it is not shown to '
       'be the Corwyn unit. Its runtime table reaches 5.5 h only at about 25 W of output load, found by interpolating between '
       '30 W/5.07 h and 20 W/5.99 h. The YOT-8963 RTU alone is listed at 38 W typical on the Prairie Corridor drawing. The '
       'same drawing adds a 12 W modem and a 60 W thermostat heater. On that sheet, 50 W gives 3.88 h and 110 W gives about '
       '2.3 h, before the sheet\'s 20 % derate for end of life and below 10 °C. This check uses the Prairie Corridor figures '
       'only to show that the 5.5 h figure is not self-evidently supported. It is not a Corwyn result. The Corwyn figure must '
       'come from the parties named below.', False)])
rich([('What it rests on. ', True),
      ('TCS-02 §3.1, §3.4; ISA §5.2; E-101 Rev C row PP-1; Corvane OL1500R-DS Rev 4 runtime table and derate note; '
       'SCADA-PC-RTU-DWG-01 §3 (loads, for comparison only).', False)])
rich([('What has to be done, and by whom. ', True),
      ('Corwyn Realty Partners / Brantley Electric: identify the UPS installed (make, model, battery) and submit a load and '
       'runtime calculation for the actual enclosure loads, including derates, showing at least 4 h. SCADA/EMS Engineering '
       '(Marcus Deele): put the Corwyn site-specific RTU installation drawing on the interconnection file, or confirm it was '
       'issued, and accept the calculation against it.', False)])
rich([('Before 08/04/2025? ', True),
      ('Yes, it is a desk exercise of days, if the UPS data is supplied promptly. If the calculation falls short of 4 h, a '
       'larger UPS or more battery is needed, and the lead time for that is not on the record.', False)])

head('Item 3 — No current TCS-02 §5 confirmation of live telemetry', 2)
rich([('What it is. ', True),
      ('CX-CW-01 Rev 2 records "Telemetry live at the SOC, confirmed by the SOC Shift Supervisor (L. Kovalchuk), 07/08/2025". '
       'That confirmation was given while the recloser was closed for the witness test. It came two days before the PTO '
       'request of 07/10/2025 and does not speak to the moment of issue. TCS-02 §5 requires confirmation "by the SOC Shift '
       'Supervisor on shift at the time PTO is requested", recorded against the interconnection file, with all required '
       'points valid (not stale, not forced, not bad-quality) "at the moment Permission to Operate is issued". Other '
       'checklists put this step "at the PTO request" (CX-WB-01, CX-PC-01).', False)])
rich([('What it rests on. ', True), ('TCS-02 §5(a)–(c), §6.1, §6.3; ISA §7.2; OG-17 §5; SOC PTO-Hold Log standing note.', False)])
rich([('What has to be done, and by whom. ', True),
      ('SOC Shift Supervisor on shift (you): after Items 1 and 2 are closed, confirm live telemetry afresh at the moment of '
       'issue and record it against the file. Corwyn is not on the SOC PTO-Hold Log (DER-EQP-SOC-PTOH, 07/14/2025). The Office '
       'recommends entering it there under TCS-02 §5, with the reason "RTU station service dependent on POI recloser; '
       'telemetry not live".', False)])
rich([('Before 08/04/2025? ', True), ('Only after Items 1 and 2 are closed. The confirmation itself is a same-day step.', False)])

head('Item 4 — Summary of who settles what before Permission to Operate', 2)
table([
    ['#', 'Action', 'Owner', 'Basis', 'Can close before 08/04/2025?'],
    ['A', 'Re-feed RTU branch circuit (PP-1 cct 1) from a source independent of the POI recloser; revise E-101/E-401',
     'Corwyn Realty Partners via Brantley Electric', 'ISA §5.2, §7.2; TCS-02 §3.1, §3.4', 'Only if started at once; not supported on the record'],
    ['B', 'Permit revision and inspection of the re-feed under WEP-25-0317', 'Brantley Electric; City of Wrenford (D. Achebe)',
     'Permit WEP-25-0317; NEC 2023', 'Depends on the City\'s lead time; not on the record'],
    ['C', 'UPS make/model and load/runtime calculation, at least 4 h', 'Corwyn Realty Partners via Brantley Electric',
     'TCS-02 §3.4', 'Yes, if supplied promptly'],
    ['D', 'Corwyn site-specific RTU installation drawing on file; written acceptance of A and C, including how the inverter-sourced points are valid at issue',
     'SCADA/EMS Engineering (M. Deele)', 'TCS-02 §3.1, §3.4, §6.1', 'Yes, after A and C'],
    ['E', 'Written notice to Corwyn of the hold and of actions A–C', 'DER Program Office, Commissioning (S. Rennick)',
     'ISA §13.1, §13.3', 'Yes, immediately'],
    ['F', 'Office reissues this determination after A–D close', 'DER Program Office reviewing engineer (P.E.)', '—', 'After A–D'],
    ['G', 'Fresh TCS-02 §5 confirmation at the moment of issue, recorded on the file; then PTO', 'SOC Shift Supervisor on shift (L. Kovalchuk)',
     'TCS-02 §5; ISA §6.2', 'After F'],
], widths=[0.7, 5.6, 3.6, 3.2, 3.5])

# ---------------- 4 met ----------------
head('4. Conditions that are met and are not in the way', 1)
bullet(' WT-0629-01, held 07/08/2025 under ENG-PRC-014 §4.2 because the SWBD-PV breakers are protective devices not '
       'carried on CEL-2025-Q2 (§4.1). All 40 trip-time points (OV1/OV2/UV1/UV2/OF1/OF2/UF1/UF2 on each of five inverters) '
       'cleared inside their limits. The closest is UF1 at 299.7 s against 300 s. OV2 cleared in 0.13–0.14 s against 0.16 s. '
       'Anti-islanding at 608 kW export (118+124+121+126+119 kW) ceased in 0.39–0.46 s against 2.0 s. Enter service took '
       '301–304 s against a 300 s minimum. Ride-through settings were verified against the Category III table and the '
       'disconnects AD-C1 to AD-C5 were proven. Instruments were in calibration on the test date (Hioki due 02/12/2026; Fluke '
       'due 11/20/2025). The record is signed by M. Halbrook, P.E. This meets ENG-PRC-014 §4.3(a).', 'Witness test.')
bullet(' VX-140C on CEL-2025-Q2, Inverters tab, row 18 (UL 1741-SB, effective 09/16/2024). Certificate VX-CC-25-0522 '
       'covers the five serials tested (VX140C-25-03311/-03312/-03315/-03318/-03320), firmware family 4.2, IEEE 1547-2018 '
       'Category III. Settings are Category III defaults at power factor 1.00, as ISA Exhibit B.1 requires. Capacity is '
       '5 × 140 = 700 kW ac, which agrees with ISA §2.4, the permit, the queue report and WT-0629-01.', 'CEL and certificate.')
bullet(' Certificate of Final Approval WEP-25-0317, 07/02/2025, "no corrections". It came before the first parallel '
       'operation on 07/08/2025, as the permit requires.', 'AHJ.')
bullet(' Set and tested by Alleniom Metering, with registers verified, on 07/08/2025 (ISA §7.1).', 'Revenue meter RM-0629.')
bullet(' The customer-side design was checked against the schedules: string Voc 958.6 V at −24 °C, under the 1000 V '
       'inverter limit; MPPT 707.2 V at 25 °C, within 600–850 V; 225 A inverter breakers for 168 A × 1.25 = 210 A; 4/0 Cu '
       'at 75 °C terminal rating 230 A, above 225 A; switchboard branch breakers 5 × 225 + 40 = 1,165 A, within the 1,200 A '
       'bus; 35 kA rating against 15.7 kA available; TX-1 primary 40 A for 31.3 A. No non-conformance was found other than '
       'Items 1–2. The AHJ has approved the installation.', 'Customer facilities.')

# ---------------- 5 separate review ----------------
head('5. Matters under separate review and not addressed here', 1)
bullet(' The installation, configuration and commissioning tests of the Company\'s RTU and POI recloser at the site — '
       'SCADA/EMS Engineering and Distribution Protection Engineering. Items 1–3 above concern the customer-furnished '
       'station service and the SOC confirmation. They are not a finding on the RTU or recloser installation or tests.', None)
bullet(' The POI recloser settings and the protection coordination study behind them — Distribution Protection Engineering.', None)
bullet(' The site\'s queue position — Meera Vellanki, under the weekly queue reports.', None)
bullet(' The system impact study and its conditions — Ivo Grantham, DER Planning Group.', None)

# ---------------- 6 other ----------------
head('6. Other observations (not obstacles; no hold rests on them)', 1)
bullet(' If Permission to Operate issues, ISA §6.3 and DPS-07 §6.3 require the first parallel operation to be observed by '
       'the SOC with the POI recloser under active SCADA supervision. Reconnection after any Company opening is on SOC '
       'release only (ISA §8.4).', 'First parallel operation.')
bullet(' ENG-PRC-014 Rev 3 §4.2 cites "ride-through verifications specified in DIS-01 Rev 4 §6". DIS-01 §6 is Monitoring '
       'and Control and has no ride-through content. The Corwyn test verified ride-through against the certificate\'s '
       'Category III table, so the test is not affected. Referred to Standards Engineering (Evan Solberg) for correction.',
       'Citation error.')
bullet(' The Executed Summary says the ISA was executed "by the DER Program Office (Contracts)". ISA Art. 14 shows it was '
       'signed by Dana Whitcomb, VP Distribution Operations, on 09/12/2024, and by Corwyn on 09/10/2024. The executed '
       'agreement governs and the summary should be corrected by Contracts. This has no effect on Permission to Operate.',
       'ISA summary.')
bullet(' CEL-2025-Q3 is planned for 07/31/2025. The witness-test disposition does not depend on CEL eligibility for a '
       'waiver. Commissioning should still record the VX-140C row in CEL-2025-Q3 on publication (ISA §4.1, CEL "as in '
       'effect from time to time").', 'Next CEL edition.')
bullet(' The Construction Work-Order Payment Ledger (07/14/2025) has no row for PXA-2023-0629. The record does not show '
       'the ISA §10.1 invoice or its payment. Payment is not an ISA §6.2 condition. Finance (Sam Petrakis) should confirm '
       'the work-order status for the file.', 'Work-order payment.')
bullet(' No e-mail, calendar entry or OpenProject item for Corwyn existed before this review. This determination and the '
       'actions in Section 3 are recorded as work package #47 in the OpenProject DER Program Backlog Review project.', 'Records.')

# ---------------- 7 sources ----------------
head('7. Record relied on', 1)
table([
    ['Document', 'Used for'],
    ['Correspondence/2025-07-10_Corwyn_PTO_Request.pdf', 'Requested date 08/04/2025; requester'],
    ['Contracts/ISA-Corwyn-Office-Complex_Executed_Agreement.docx; ..._Executed_Summary.pdf', '§1.3, §4, §5.2, §6.1–6.3, §7, §8.3–8.4, §13; Exhibits A, B'],
    ['Commissioning/PXA-2023-0629_Corwyn_Commissioning_Checklist.pdf (CX-CW-01 Rev 2)', 'Status of each item at 07/14/2025'],
    ['Commissioning/PXA-2023-0629_Corwyn_Witness_Test_Record_WT-0629-01.pdf', 'Test results; recloser closed 08:10–15:35 on 07/08/2025'],
    ['Commissioning/PXA-2023-0629_Corwyn_Vexlar_Certificate_of_Conformance.pdf', 'Serials, firmware, Category III'],
    ['Equipment/PXA-2023-0629_Corwyn_Equipment_Schedule.xlsx (E-101 Rev C), sheet Equipment', 'SWBD-PV, TX-1, PP-1 circuit 1, UPS 5.5 h, inverter control power'],
    ['Equipment/PXA-2023-0629_Corwyn_Monitoring_and_Communications_Schedule.xlsx (E-401 Rev C)', 'DAS-1 on LP-2 cct 14; COM-RTU'],
    ['Equipment/..._Canopy_Cable_Schedule.xlsx (E-201); ..._String_and_Combiner_Schedule.xlsx (E-301)', 'Customer-side design check'],
    ['Equipment/Corvane_OL-1500R_UPS_Data_Sheet.pdf; Equipment/PC-RTU-01_Prairie_Corridor_RTU_Installation_Drawing.pdf', 'Comparison only (Item 2)'],
    ['Correspondence/2025-05-27 and 2025-07-02 Wrenford WEP-25-0317', 'Permit conditions; final approval; inspection dates'],
    ['Standards/TCS-02; DIS-01 Rev 4; DPS-07 Rev 2; Witness_Test_Waiver_Procedure (ENG-PRC-014 Rev 3); CEL-2025-Q2; Tariff §12', 'Governing requirements'],
    ['Equipment/SOC_PTO_Hold_Log.xlsx; Queue/2025-07-14_Active_Queue_Report.xlsx; Queue/Construction_WO_Payment_Ledger.xlsx', 'Hold log, queue status, ledger'],
], widths=[9.6, 7.0])

# ---------------- signature ----------------
head('8. Determination', 1)
rich([('Permission to Operate for PXA-2023-0629 is not to issue on 08/04/2025. Hold under ISA §6.2 and §7.2 and TCS-02 §5 until '
       'actions A–F in Section 3 are closed on the record and you have confirmed live telemetry at the moment of issue (G).', True)])
para('')
para('Prepared for signature by the DER Program Office reviewing engineer:', space_after=14)
para('______________________________________        Date: ______________', space_after=2)
para('Name:                                                        , P.E.', space_after=2)
para('Reviewing Engineer, DER Program Office, Alleniom Utilities', space_after=2)
para('License no.: ____________   (seal)', space_after=8)
para('Draft prepared from the record as it stands at 07/14/2025. Not valid until signed.', italic=True, size=8.5)

doc.save('/filesystem/Corwyn_PTO_Memo.docx')
print('saved')
