from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from math import sqrt

# ---- checks (computed, reproduced in the letter) ----
V = 800.0
i225, i125 = 162.4, 90.2            # Inverter_Skid_Schedule 'Inverter Circuits'
skid = 2 * i225 + i125              # 415.0 A
total = 4 * skid                    # 1660 A
req_main = 1.25 * total             # 2075 A
assert round(skid, 1) == 415.0 and round(req_main) == 2075
# cross-check from nameplate kW
assert abs(225e3 / (sqrt(3) * V) - i225) < 0.1 and abs(125e3 / (sqrt(3) * V) - i125) < 0.1

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2.0)

def p(text='', bold=False, italic=False, align=None, space=6):
    para = doc.add_paragraph()
    r = para.add_run(text); r.bold = bold; r.italic = italic
    para.paragraph_format.space_after = Pt(space)
    if align: para.alignment = align
    return para

def h(text):
    para = doc.add_paragraph(); r = para.add_run(text); r.bold = True; r.font.size = Pt(11.5)
    para.paragraph_format.space_before = Pt(8); para.paragraph_format.space_after = Pt(4)

def bullet(text):
    para = doc.add_paragraph(style='List Bullet'); para.add_run(text)
    para.paragraph_format.space_after = Pt(3)

def table(rows, widths=None, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            run = c.paragraphs[0].add_run(str(val)); run.font.size = Pt(9)
            if header and i == 0: run.bold = True
            if widths: c.width = Cm(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

p('ALLENIOM UTILITIES — DER PROGRAM OFFICE', bold=True, space=0)
p('Commissioning · 4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com', space=12)
p('07/14/2025', space=10)
p('Imogen Strathe, Project Manager\nHalbray Community Solar LP\n6120 Halbray Road\nKelloway Township, Alleron 07KT', space=10)
p('Re: Your letter of 07/09/2025 — pre-PTO backfeed of Halbray Field Solar Site 3 (PXA-2024-0002) from feeder ALN-159 on 07/29/2025 (ISA-Halbray-Field-Site-3)', bold=True, space=10)
p('Dear Ms. Strathe,')

h('1. Our answer')
p('We cannot confirm energization on 07/29/2025. On the record as it stands at 07/14/2025, we will not energize '
  'Site 3 from ALN-159 on that date, and no switching will be scheduled for it, because the work the backfeed '
  'would energize does not have the Kelloway Township final approval that its electrical permit requires, and '
  'your contractor\'s own construction schedules show four installations that do not conform to the adopted '
  'code (NFPA 70, 2023 edition). Both are on your side of the point of interconnection, and you (through your '
  'contractor, the permit holder) have to clear them. Nothing on the Alleniom side stands in the way.')
p('We will move forward when we have the items in Section 4. Once we have the Township\'s final approval '
  'with no corrections outstanding and your written confirmation that the inverters will be disabled, Commissioning will ask Distribution Operations to set the backfeed date '
  'under its own switching order. That date may be 07/29/2025 if the approval arrives in time, but we are not '
  'holding or confirming it now. Please note how little time there is: the final inspection is booked for '
  'Thursday 07/24/2025, and only two business days (Friday 07/25 and Monday 07/28) fall between it and '
  'Tuesday 07/29/2025.')

h('2. What stands in the way, and what it rests on')
p('2.1  No AHJ final approval for the permitted work.', bold=True, space=3)
p('Kelloway Township Electrical Permit EP-25-0418 (issued 05/12/2025 to Tamsworth Electrical Constructors Inc., '
  'Lic. #EC-11847) covers "four inverter skids, the ac collection system, a 2,500 kVA pad-mounted step-up '
  'transformer and its 13.2 kV interconnection", under NFPA 70 (NEC) 2023 as adopted by Township Ordinance '
  '2024-03. The permit states: "No permitted work shall be energized before final approval." The backfeed you '
  'ask for would energize T-1 and the 800 V ac collection system, which is exactly that permitted work. Your '
  'letter and our commissioning checklist CX-HB-03 Rev 0 (07/14/2025, item "AHJ final inspection") both show '
  'the final inspection only as booked for 07/24/2025. No certificate of final approval is on file. The ISA\'s '
  'pre-PTO backfeed term lets the Company energize your facilities. It does not, and cannot, override the '
  'Township\'s prohibition. We will not energize work that the authority having jurisdiction has not released.')

p('2.2  Code non-conformances shown in the Tamsworth construction schedules (Rev B, 06/20/2025, R. Vance).', bold=True, space=3)
p('We read these schedules as a licensed electrical engineer would and checked each item against its listing '
  'and against the uses NEC 2023 permits where it is installed. Each finding below is a non-conformance on the '
  'record as it stands. Each must be corrected (or shown by documentary evidence not to be what the schedule '
  'records) before final approval can properly be given, and so before any backfeed:')
table([
    ['#', 'Finding (record)', 'Requirement (NEC 2023)', 'Correction required'],
    ['A', 'AUX-1 panelboard and tracker controllers TC-1 to TC-8 are mounted outdoors at the array north edge '
          '"on 1-5/8 in. steel strut, green enamel finish" (Auxiliary Power and Controls Schedule, E-202 Rev B, '
          'sheet Mounting).',
     '300.6(A)(1): ferrous metal equipment, supports and support hardware protected from corrosion solely by '
     'enamel shall not be used outdoors or in wet locations.',
     'Replace the strut and hardware with supports suitable for the outdoor location (hot-dip galvanized, '
     'stainless steel or PVC-coated), and revise E-202.'],
    ['B', 'Tracker drive circuits: "3 x 12 AWG Cu Type TC, from each block\'s controller along the row piles to '
          'each row\'s drive" (Tracker Row Wiring Schedule, E-203 Rev B, sheet Wiring). No cable tray, raceway '
          'or messenger is shown, and the cable is not identified as TC-ER or sunlight resistant.',
     '336.12: Type TC shall not be installed outside a raceway or cable tray system except as 336.10 permits, '
     'nor exposed to direct sunlight unless identified as sunlight resistant. A run along tracker piles is '
     'not one of the 336.10 uses.',
     'Re-run the drive circuits in a wiring method permitted for the exposed outdoor run (e.g. in raceway, or a '
     'cable type whose listing permits the run, identified sunlight resistant), and revise E-203.'],
    ['C', 'Inverter ac output circuits (each NG-XT-225 and NG-XT-125 to its ACP breaker): "3 x 1/C ... 2 kV Type '
          'USE-2" in rigid steel conduit on the skid frame, above ground (Inverter Skid Schedule, E-301 Rev B, '
          'sheet Inverter Circuits). No other conductor type is recorded.',
     '338.12(B): Type USE shall not be used for above-ground installations (other than where it emerges from '
     'the ground into an outdoor enclosure). 690.31(C)(1) allows single-conductor USE-2 only in PV dc circuits '
     'within the array, not in inverter ac output circuits.',
     'Provide manufacturer marking evidence that the installed conductors are also listed and marked for '
     'premises wiring (e.g. RHW-2) and revise E-301, or replace them with a permitted conductor type (as used for '
     'feeders C-1 to C-4, Type RHW-2).'],
    ['D', f'CSB-1 main breaker is 2,000 A (Equipment Schedule, E-201 Rev B, row CSB-1). The four skids deliver '
          f'4 x ({i225} + {i225} + {i125}) A = 4 x {skid:.0f} A = {total:,.0f} A continuous. No 100 % rating is '
          f'recorded for the breaker or the assembly.',
     f'690.9(B) and 705.30(B): the overcurrent device shall be rated at not less than 125 % of the maximum '
     f'(continuous) current: 1.25 x {total:,.0f} A = {req_main:,.0f} A, which is more than 2,000 A. The exception '
     f'for an assembly with its overcurrent device listed for 100 % continuous operation is not shown.',
     'Provide the manufacturer\'s listing showing the main breaker and its assembly are rated for 100 % '
     'continuous operation, or replace the main with a correctly sized device of at least '
     f'{req_main:,.0f} A (next standard size), within the 2,500 A bus, and revise E-201.'],
], widths=[0.7, 5.6, 5.4, 5.0])
p('We checked the rest of the recorded ratings and found no other non-conformance. T-1 is 2,500 kVA, 5.75 %: '
  '1,804 A secondary and 31.4 kA available fault current at CSB-1, against 65 kA ratings on CSB-1, AUX-1, '
  'ACP-1 to ACP-4 and AD-1 to AD-4. PSW-1 has 150E fuses for a 109 A primary current (137 %). Feeders C-1 to '
  'C-4 are 2 x 350 kcmil Cu (620 A at 75 °C) on 600 A breakers against 1.25 x 415 A = 519 A, with a 1 AWG '
  'Cu equipment grounding conductor in each duct and 0.89 % to 1.49 % voltage drop. The inverter breakers are '
  '225 A for 1.25 x 162.4 A = 203 A and 125 A for 1.25 x 90.2 A = 113 A. The AUX-1 feeder is 10 AWG on a 30 A '
  'breaker. The grounding electrode conductor is 4/0 Cu and the ground ring 2 AWG Cu, measured at 3.1 ohm. '
  'Arc-flash labels were applied 07/02/2025. Items A to D are therefore the only construction corrections '
  'we are asking for.')

h('3. What is already in place (not standing in the way)')
bullet('Contract basis: ISA-Halbray-Field-Site-3, executed 11/18/2024. Its pre-PTO backfeed term allows the Company, on '
       'your written request, to energize your facilities from the feeder for construction and commissioning power '
       'before permission to operate. Your letter of 07/09/2025 is that written request.')
bullet('Utility facilities: the Alleniom RTU (end-to-end test accepted by SCADA/EMS Engineering, 07/02/2025), the POI '
       'recloser (settings and coordination study issued by Distribution Protection Engineering 06/16/2025; DPS-07 '
       '§6.2 site acceptance items 1 to 7 accepted in writing 07/07/2025) and revenue meter RM-0002 (set 07/08/2025). '
       'Those groups handle these items under their own reviews, and they are not an obstacle to the backfeed.')
bullet('Switching: Distribution Operations will perform the backfeed switching under its own switching order, as the ISA '
       'provides. It will schedule that switching only after the AHJ final approval is in hand.')

h('4. What has to be done before the backfeed, and by whom')
table([
    ['#', 'Action', 'By whom', 'When'],
    ['1', 'Correct non-conformances A to D (Section 2.2), or for C and D supply the listing/marking evidence '
          'described, and issue revised drawings E-201, E-202, E-203 and E-301.',
     'Tamsworth Electrical Constructors Inc. (permit holder; R. Vance, engineer of record for the schedules), '
     'arranged by Halbray Community Solar LP', 'Before the 07/24/2025 final inspection'],
    ['2', 'Pass the Kelloway Township final inspection under EP-25-0418 and get a written certificate of final '
          'approval with no corrections outstanding.',
     'Tamsworth (permit holder) with the Township Building Department (Graham Telford, Electrical Inspector)',
     '07/24/2025 as booked'],
    ['3', 'Send Commissioning a copy of the certificate of final approval, together with the revised drawings and '
          'evidence for items A to D.',
     'Halbray Community Solar LP (Imogen Strathe)', 'As soon as issued; the switching cannot be scheduled without it'],
    ['4', 'Confirm in writing that the inverters will be disabled (and how they will be locked out) for the whole '
          'backfeed and will not operate in parallel, per the ISA pre-PTO backfeed term, and name the on-site '
          'contact for the switching.',
     'Halbray Community Solar LP', 'With item 3'],
    ['5', 'On receipt of items 3 and 4, record the approval on CX-HB-03 and ask Distribution Operations to set the backfeed date '
          'under its switching order. We will then confirm the date to you in writing.',
     'Alleniom Commissioning (S. Rennick); Distribution Operations', 'On receipt of items 3 and 4'],
], widths=[0.7, 7.6, 5.2, 3.2])
p('If the Township issues corrections at the 07/24/2025 inspection, or the certificate does not reach us before '
  'Distribution Operations needs to issue its switching order, the backfeed will not take place on 07/29/2025. '
  'It will be scheduled once items 3 and 4 are complete.')

h('5. The backfeed is not permission to operate')
p('As your letter states and the ISA requires, the inverters must stay disabled throughout any backfeed and '
  'must not operate in parallel. Parallel operation begins only with the Company\'s written permission to '
  'operate (PTO). The following PTO steps remain open and are not affected by this letter:')
bullet('Witness-test determination under ENG-PRC-014 Rev 3 §4.1, made at the PTO request. NG-XT-225 (8) and NG-XT-125 '
       '(4) are in the body of CEL-2025-Q2 (Inverters tab, rows 32 and 31). That edition is due to be replaced by '
       'CEL-2025-Q3 (planned 07/31/2025). Under ENG-PRC-014 §3, the edition in force on the waiver date governs, so '
       'the listings will be checked again against the edition current at that date. Under ENG-PRC-014 §4.2, PTO '
       'is never issued conditionally against a future witness test.')
bullet('SOC confirmation of live telemetry under TCS-02 §5 at the PTO request.')

p('Please send the items in Section 4 to Commissioning at der.program@alleniom.com, quoting PXA-2024-0002. '
  'We will confirm a backfeed date in writing once the Township\'s final approval is in hand.', space=10)
p('Sincerely,', space=24)
p('S. Rennick\nCommissioning Coordinator, DER Program Office\nAlleniom Utilities', space=10)
p('cc: Distribution Operations (backfeed switching order); Tamsworth Electrical Constructors Inc. (permit holder, EP-25-0418)', italic=True, space=4)
p('Records relied on: Halbray letter 07/09/2025; Kelloway Township Electrical Permit EP-25-0418 (05/12/2025); '
  'ISA-Halbray-Field-Site-3 Executed Summary (11/18/2024); Commissioning Checklist CX-HB-03 Rev 0 (07/14/2025); '
  'Tamsworth Equipment Schedule E-201, Auxiliary Power and Controls Schedule E-202, Tracker Row Wiring Schedule '
  'E-203 and Inverter Skid Schedule E-301 (all Rev B, 06/20/2025); DPS-07 Rev 2; TCS-02 Rev 1; ENG-PRC-014 Rev 3; '
  'CEL-2025-Q2.', italic=True)

doc.save('/filesystem/Halbray_Backfeed_Reply.docx')
print('saved', skid, total, req_main)
