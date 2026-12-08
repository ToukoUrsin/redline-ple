#!/usr/bin/env python3
"""Build ALN-108 pre-application response (Word). Figures are computed from the source workbooks."""
import openpyxl, datetime as dt
import numpy as np
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = '/filesystem'
# ---------------- source data ----------------
hcm = openpyxl.load_workbook(f'{BASE}/Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx')
fc = hcm['Feeder Capacity']
row108 = None
for i, r in enumerate(fc.iter_rows(values_only=True), 1):
    if r[0] == 'ALN-108' and isinstance(r[3], (int, float)):
        row108 = (i, r)
assert row108, 'ALN-108 not found'
published = float(row108[1][3])
pub_date = dt.date(2024, 5, 15)
asof = dt.date(2025, 7, 14)
req_date = dt.date(2025, 7, 2)

aq = openpyxl.load_workbook(f'{BASE}/Queue/2025-07-14_Active_Queue_Report.xlsx')['Active Queue']
def mw(s):
    v, u = s.split()
    return float(v) / 1000 if u == 'kW' else float(v)
aln = []
for i, r in enumerate(aq.iter_rows(values_only=True), 1):
    if r[4] == 'ALN-108':
        aln.append(dict(row=i, id=r[0], cust=r[1], site=r[2], cap=r[3], mw=mw(r[3]), qd=r[5].date(), st=r[6]))
post = [e for e in aln if e['qd'] > pub_date]
pre = [e for e in aln if e['qd'] <= pub_date]
post_sum = round(sum(e['mw'] for e in post), 3)
pre_sum = round(sum(e['mw'] for e in pre), 3)
adjusted = round(published - post_sum, 3)
excess = round(3.0 - adjusted, 3)
if_pre = round(adjusted - pre_sum, 3)
# cross-check by a second method (sequential subtraction)
chk = published
for e in sorted(post, key=lambda x: x['qd']):
    chk -= e['mw']
assert abs(chk - adjusted) < 1e-9
assert abs(adjusted - 0.8) < 1e-9, adjusted
map_age = (asof - pub_date).days
bd_req = int(np.busday_count('2025-07-03', '2025-07-15', holidays=['2025-07-04']))
bd_league = int(np.busday_count('2025-07-15', '2025-08-16', holidays=['2025-07-04']))
changes_between = [e for e in aln if req_date < e['qd'] <= asof]
print('published', published, 'post', post_sum, 'adjusted', adjusted, 'pre', pre_sum, 'if_pre', if_pre,
      'age', map_age, 'bd_req', bd_req, 'bd_league', bd_league, 'changes', changes_between)

# ---------------- document helpers ----------------
doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2.0)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def para(text='', bold=False, italic=False, size=None, align=None, space_after=4, color=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold; run.italic = italic
    if size: run.font.size = Pt(size)
    if color: run.font.color.rgb = RGBColor.from_string(color)
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if align == 'r': p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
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
        p.add_run(boldlead).bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def num(text, boldlead=None):
    p = doc.add_paragraph(style='List Number')
    if boldlead:
        p.add_run(boldlead).bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p

def table(headers, rows, widths=None, head_fill='1F3864', fs=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    for j, h in enumerate(headers):
        c = t.rows[0].cells[j]
        c.text = ''
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(fs); r.font.color.rgb = RGBColor(255, 255, 255)
        shade(c, head_fill)
    for row in rows:
        cells = t.add_row().cells
        for j, v in enumerate(row):
            cells[j].text = ''
            txt = str(v)
            # inline **bold** segments
            for k, seg in enumerate(txt.split('**')):
                if not seg:
                    continue
                r = cells[j].paragraphs[0].add_run(seg); r.font.size = Pt(fs); r.bold = (k % 2 == 1)
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def h(text, lvl=1):
    hd = doc.add_heading(text, level=lvl)
    return hd

f = lambda x: f'{x:.1f}' if abs(x * 10 - round(x * 10)) < 1e-9 else f'{x:.2f}'

# ---------------- title / control ----------------
para('Alleniom Utilities — DER Program Office', bold=True, size=14, align='c', space_after=0)
para('4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com', size=9, align='c', space_after=8)
para('Feeder ALN-108 Pre-Application Response — Northline Renewables LLC (Elderpine Solar I, 3 MW)', bold=True, size=13, align='c', space_after=2)
para('Response letter, determinations with basis, and case-tracking record', italic=True, size=10, align='c', space_after=8)

table(['Field', 'Value'], [
    ['Doc no. / Rev', 'DERPO-PA-ALN-108-2025-07 · Rev 1'],
    ['Date of issue', '07/14/2025 (records reviewed as they stand at 07/14/2025)'],
    ['Request answered', 'Northline Renewables LLC pre-application request dated 07/02/2025, "Pre-Application Request — 3 MW project on Feeder ALN-108" (Planning/2025-07-02_PreApp_Request_ALN-108.pdf). The PDF metadata shows a creation date of 07/14/2025, but the letter is dated and signed 07/02/2025. 07/02/2025 is taken as the request date.'],
    ['Case tracking', 'OpenProject, project "DER Program Backlog Review" (id 3), work package #44 "Respond to the Feeder ALN-108 pre-application request". The call is recorded there and the case is closed. Follow-ups are #47–#51.'],
    ['Owner / issuing office', 'DER Program Office. The technical figure is owned by Distribution Planning (June Halloway, Distribution Planning Engineer, case assignee).'],
    ['Filed at', 'Document store (Nextcloud): /DER_Program/Correspondence/ALN-108_PreApplication_Response.docx. Workspace copy: /filesystem/ALN-108_PreApplication_Response.docx'],
    ['Governing deadline', f'Issue before the 08/15/2025 League response (DIR-2025-0627; RA-2025-07-01 §2). Issued 07/14/2025, which leaves {bd_league} business days of margin. No pre-application response period is set in Tariff §12, DIS-01 Rev 4 or POL-QM-05, so none applies beyond that date.'],
    ['Structure', 'Part A is the letter to send to Northline. Part B is the internal record of determinations, each with its basis. Part C is the case-tracking and filing record. Only Part A goes outside Alleniom.'],
], widths=[4, 13])

# ---------------- THE CALL ----------------
h('The call', 1)
rich([('The request for written confirmation that 3.0 MW is available on Feeder ALN-108 is declined. The 3.0 MW figure is not confirmed. ', True),
      ('The published 3.0 MW (Hosting Capacity Map HCM-2024-Q2, 05/15/2024) does not reflect queue activity after publication. '
       'The map\'s own Applicability rule says a pre-application response is prepared "against the published value as adjusted for queue entries added since publication". '
       f'Two pure-generation applications were queued on ALN-108 after 05/15/2024, totalling {f(post_sum)} MW. '
       f'The adjusted pre-application figure as of 07/14/2025 is therefore {f(published)} − {f(post_sum)} = {f(adjusted)} MW. '
       f'The requested 3 MW is {f(excess)} MW above that figure. ', False)])
rich([('How the figure is issued: ', True),
      (f'The {f(adjusted)} MW is given to Northline as the pre-application figure the map\'s method produces, and is labelled as such. It is a straight-line nameplate netting, not a hosting-capacity study result. '
       'It does not confirm that 3 MW, or any other capacity, can be interconnected. The confirmed figure must come from Distribution Planning\'s priority re-study, which has been requested (WP #47). '
       'The superseded interim figure of 1.8 MW (PLN-ALN-108-2024-10) is not used. '
       'No feasibility conclusion is drawn for 3 MW. Whether a 3 MW facility can be accommodated, and with what upgrades, will be decided by screening and a system impact study on a formal application.', False)])

# ---------------- PART A: LETTER ----------------
h('Part A — Response letter to Northline Renewables LLC (for transmittal)', 1)
para('[Alleniom Utilities letterhead — DER Program Office]', italic=True, size=9)
para('07/14/2025', space_after=8)
for line in ['Mr. Peter Ashford', 'Director of Project Development', 'Northline Renewables LLC',
             '1840 Ferngate Parkway, Suite 210', 'Halston, Alleron 02HA', 'By email: peter.ashford@northlinerenewables.com']:
    para(line, space_after=0)
para('', space_after=4)
rich([('Re: ', True), ('Pre-Application Request dated 07/02/2025 — 3 MW pure-generation project (Elderpine Solar I) on Feeder ALN-108, Elderpine substation, 13.2 kV', False)])
para('Dear Mr. Ashford:')
para('Thank you for your pre-application request dated 07/02/2025. You asked us to confirm in writing that the 3.0 MW published as available on Feeder ALN-108 '
     'in the Alleniom Feeder Hosting Capacity Map dated 05/15/2024 is still current, so that you can proceed with a 3 MW-AC '
     '(about 3.9 MW-DC) front-of-the-meter, export-only photovoltaic project. Our response to each of your three requests is below. It reflects our records as they stood on 07/14/2025.')

para('1. Currently available capacity on Feeder ALN-108', bold=True)
para('We cannot confirm that 3.0 MW is available on Feeder ALN-108.', bold=True)
para('The 3.0 MW in the 05/15/2024 map was the published figure on the date it was published. As the map itself states, published values do not reflect '
     'interconnection queue activity recorded after the publication date. Since 05/15/2024, two pure-generation interconnection applications have entered the queue on Feeder '
     f'ALN-108. They total {f(post_sum)} MW of nameplate capacity: 1.2 MW queued on 09/18/2024 and 1.0 MW queued on 02/06/2025. Both remain active. '
     'The map also commits to quarterly republication, but the 05/15/2024 edition has not yet been replaced. We regret that the published figure was out of date when you used it.')
para('Following the method stated in the map for pre-application responses (the published value adjusted for queue entries added since publication), the figure for '
     f'Feeder ALN-108 as of 07/14/2025 is {f(published)} MW − {f(post_sum)} MW = {f(adjusted)} MW. Your requested 3 MW is {f(excess)} MW above that figure.')
para('Please note the limits of this figure:', space_after=2)
bullet(' It subtracts queued nameplate capacity from the 2024 published value. It is not the result of a hosting-capacity study, and it does not confirm that any specific capacity can be interconnected.', 'Not a study result.')
bullet(' The DER Program Office has asked Distribution Planning for a priority re-study of Feeder ALN-108, under the map\'s published refresh-prioritization criteria, using current load, current DER and the full current queue. The re-study may produce a different value, which could be lower. This includes how projects queued on the feeder before the map was published, and not yet in service, are accounted for. We will send you the confirmed figure in writing once Distribution Planning has completed the re-study.', 'Subject to re-study.')
bullet(' Any further applications, withdrawals or changes in capacity on Feeder ALN-108 will change the position.', 'Point in time.')
para('We recommend that you do not finalize the project size on the basis of the 05/15/2024 map, or on the figure above, until you have the re-study result or we have met as described in item 3.')

para('2. Known conditions, restrictions and upgrade indications for a 3 MW project', bold=True)
bullet(' At 3 MW your project falls in the medium-scale class (1 MW – 5 MW) under Tariff §12.2(b) and the DER Interconnection Standard DIS-01 Rev 4, Table 3-1. Its review path is initial technical screening followed by a system impact study (SIS).', 'Classification and review path.')
bullet(f' Applications already in the queue on Feeder ALN-108 are processed ahead of a later application under Tariff §12.7, which governs processing order. Separately, queued capacity counts against feeder headroom. That rule comes from the Applicability note of the Hosting Capacity Map, under which published values are adjusted for queue entries added since publication, and from Supplemental Review Procedure SRP-3 Rev 3 §5(c), under which queue entries not yet reflected in a published map still apply to the feeder penetration screen. A 3 MW request exceeds the current adjusted figure of {f(adjusted)} MW. Whether the feeder can accommodate 3 MW, and what distribution upgrades, mitigation or reduced export would be needed, can only be decided by the SIS on a formal application. We have no study result for a 3 MW addition and therefore give no upgrade indication or cost at this stage.', 'Feeder headroom.')
bullet(' For a medium-scale export site, DIS-01 Table 5-1 (Category 3) and the Distribution Protection Standard DPS-07 Rev 2 §4.2 require:\n'
       '  – a customer-owned lockable visible-break DER disconnect;\n'
       '  – a dedicated interconnection protection relay;\n'
       '  – a utility-owned point-of-interconnection (POI) recloser with a directional-power (ANSI 32) element;\n'
       '  – anti-islanding protection with transfer trip where protection engineering requires it;\n'
       '  – a bidirectional revenue meter.', 'Protective equipment.')
bullet(' A utility-owned RTU with SCADA telemetry is required under TCS-02. Live telemetry to the Company\'s system operations center is a condition of permission to operate (DIS-01 §6). The utility-owned RTU and POI recloser are currently subject to supplier lead times of about eight months. Please allow for this in your Q4 2026 in-service planning.', 'Telemetry and lead time.')
bullet(' This pre-application exchange does not establish a queue position or reserve feeder capacity. Queue position is set only when the Company determines a formal application to be complete (Tariff §12.3).', 'Queue position.')
bullet(' DIS-01 §3.6 recognizes an export limit below nameplate only on submission of a valid UL 1741 / UL 3141 power-control-system certification and an approved Control Narrative. Without both, nameplate governs for classification and study.', 'Export limit below nameplate.')

para('3. Pre-application dialogue meeting', bold=True)
para('We would be glad to meet. Distribution Planning (June Halloway, Distribution Planning Engineer) and the DER Program Office will attend. We propose holding the meeting during the week of 07/28/2025 or the week of 08/04/2025. '
     'Please reply to der.program@alleniom.com with the dates that suit you. If it would help, please bring a preliminary single-line diagram, your proposed point of interconnection, and your inverter and plant-controller details, '
     'including any proposed export-limiting scheme.')

para('Please contact the DER Program Office at der.program@alleniom.com or (612) 555-0100 with any questions. For technical questions on the feeder, you may contact June Halloway directly at '
     'june.halloway@alleniom.com or (612) 555-0105.')
para('Sincerely,', space_after=14)
para('DER Program Manager', space_after=0)
para('DER Program Office, Alleniom Utilities', space_after=0)
para('der.program@alleniom.com · (612) 555-0100', space_after=6)
para('cc: June Halloway, Distribution Planning Engineer, Alleniom Utilities', size=9, space_after=10)

# ---------------- PART B: DETERMINATIONS ----------------
h('Part B — Determinations and basis (internal record, not for transmittal)', 1)
para('Sources: all files are under /filesystem, which mirrors Nextcloud /DER_Program. Row numbers are worksheet rows. Records are as at 07/14/2025.', italic=True, size=9)

h('B.1 Inputs relied on', 2)
table(['Source', 'Location', 'What it establishes'], [
    ['Pre-application request, Northline Renewables, 07/02/2025', 'Planning/2025-07-02_PreApp_Request_ALN-108.pdf, pp. 1–2', '3 MW-AC (about 3.9 MW-DC) pure generation, front-of-the-meter, export-only, 100% export. Feeder ALN-108, Elderpine, 13.2 kV. Relies on the map dated 05/15/2024 showing 3.0 MW. Asks for (1) confirmation of capacity, (2) conditions and upgrades, (3) a meeting. Target in-service Q4 2026.'],
    ['Hosting Capacity Map export HCM-2024-Q2 Rev 1, 05/15/2024 (June Halloway)', 'Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx: "Feeder Capacity" row ' + str(row108[0]) + '; "Title Block" (Applicability, Refresh commitment, Refresh prioritization criteria, Basis, Document control)', f'ALN-108: Elderpine, 13.2 kV, {f(published)} MW, Pure Generation, last study 04/2024. Applicability: values do not reflect queue activity after publication; "A pre-application capacity response is prepared against the published value as adjusted for queue entries added since publication." Quarterly refresh commitment. Basis counts existing interconnected DER of record at the time of the study.'],
    ['Weekly Active Queue Export, as of 07/14/2025 (ICQ)', 'Queue/2025-07-14_Active_Queue_Report.xlsx, "Active Queue" rows ' + ', '.join(str(e['row']) for e in aln), f'Four active ALN-108 entries ({len(post)} after publication, {len(pre)} before). See B.3.'],
    ['Weekly On-Hold Queue Export, as of 07/14/2025', 'Queue/2025-07-14_On_Hold_Queue_Report.xlsx, "Holds"', '140 on-hold rows. There is no Feeder column. See D5.'],
    ['ALN-108 Planning Study PLN-ALN-108-2024-10 Rev 1, 10/15/2024', 'Planning/2024-10-15_ALN-108_Planning_Study.docx §§3–5; wiki page id 26', 'Interim 3.0 − 1.2 = 1.8 MW. Calls PXA-2024-0231 the "sole" post-publication addition. §5(3) requires reissue if further queue activity arises.'],
    ['Regulatory Affairs tasking memo RA-2025-07-01', 'Correspondence/2025-07-01_RegAffairs_Tasking_Memo.docx §2, §3.7, §4, §5', '§3.7: before any map figure is communicated externally, confirm it reflects the current state of the feeder, and request a priority refresh under the published criteria. Every disposition must cite its basis. Weekly written reports.'],
    ['Backlog Review Directive DIR-2025-0627', 'Correspondence/2025-06-27_Backlog_Review_Directive.docx', 'League response due 08/15/2025. APUC briefing 09/10/2025. Dispositions must be tariff-defensible.'],
    ['APUC Information Request ERD-IR-2025-07-014', 'Correspondence/2025-07-07_APUC_Information_Request.pdf, items 1–3', 'Item 1: known data-integrity items must be identified. Item 2 includes the "sufficiency of hosting-capacity information made available to prospective applicants". Due 08/22/2025; written notice by 08/08/2025 of anything that cannot be furnished.'],
    ['Tariff §12 (Vol. III, Sheet 214, eff. 03/01/2024)', 'Standards/Tariff_Excerpt_S12_Interconnection.pdf §12.2, §12.3, §12.7', 'Medium-scale is 1–5 MW. Queue position is set only by a complete application. Applications are processed in queue order.'],
    ['DIS-01 Rev 4 (eff. 03/01/2024)', 'Standards/DIS-01_Rev4_DER_Interconnection_Standard.pdf: Table 3-1, §3.6, Table 5-1, §6', 'Medium-scale review path is screening plus SIS. Category 3 equipment. RTU/SCADA telemetry is a condition of PTO. Rules for an export limit below nameplate.'],
    ['DPS-07 Rev 2; TCS-02 Rev 1', 'Standards/DPS-07_Rev2_...pdf §4.2; Standards/TCS-02_...pdf §2–§3', 'Every export-capable in-scope site needs a utility POI recloser. Utility-owned RTU for sites of 500 kW and above.'],
    ['SRP-3 Rev 3', 'Standards/SRP-3_Rev3_Supplemental_Review_Procedure.pdf §5(c)', 'Queue entries not yet in a published map still count against feeder penetration. The active-queue and on-hold registers are both authoritative.'],
    ['Supplier Lead-Time Report SCADA-EQP-2025-06', 'Equipment/2025-06_Supplier_Lead_Time_Report.xlsx, "Summary"', 'Utility RTU and POI recloser lead time about 8 months.'],
    ['SIS Backlog Status DPG-SIS-BL-2025-07, as of 07/14/2025', 'Studies/SIS_Backlog_Status_2025-07.xlsx', 'Has no row for PXA-2024-0231. See D10.'],
    ['DER Program Contact Directory (07/2025)', 'DER_Program_Contact_Directory.xlsx', 'June Halloway (612) 555-0105; Ivo Grantham; Harriet Ngoyi; program inbox.'],
    ['Case tracking, calendar, mailbox, wiki', 'OpenProject project 3 WP #44; calendar; mail; wiki', 'WP #44 was "New" with no relations. No meeting on the calendar. No ALN-108 correspondence sent. No reissue of the planning study.'],
], widths=[4.2, 5.3, 7.5], fs=8)

h('B.2 Determinations', 2)
dets = [
    ['D1', 'What is asked', 'Written confirmation that the published 3.0 MW on ALN-108 is still current for a 3 MW-AC pure-generation, export-only project, plus conditions and upgrades and a meeting. 3 MW is exactly 100% of the published value.', 'PreApp request pp. 1–2 ("Requested Response" items 1–3).'],
    ['D2', 'Is the published 3.0 MW current?', f'**No. It cannot be confirmed.** HCM-2024-Q2 is dated 05/15/2024, which is {map_age} days before 07/14/2025. The map commits to quarterly republication, but no later edition is on file in /DER_Program/Planning, in Nextcloud or on the wiki. At least four quarterly refreshes (Q3 2024 to Q2 2025) have been missed. By its own terms the published value excludes queue activity after publication.', 'HCM Title Block: "Refresh commitment", "Applicability", "Document control"; RA-2025-07-01 §3.7.'],
    ['D3', 'Which queue entries adjust the figure', f'The entries queued on ALN-108 after 05/15/2024 are PXA-2024-0231 (1.2 MW, 09/18/2024, system impact study) and PXA-2025-0044 (1.0 MW, 02/06/2025, technical screening). Together they are {f(post_sum)} MW. Both are pure-generation front-of-the-meter projects ("Field Solar" and "Feeder Site A"), the same category as the request and the feeder. No ALN-108 entry was queued between the request date (07/02/2025) and the record date (07/14/2025), so the position is the same on both dates.', 'Active Queue rows ' + ', '.join(str(e['row']) for e in post) + '; HCM Applicability rule.'],
    ['D4', 'Adjusted pre-application figure', f'**{f(published)} − 1.2 − 1.0 = {f(adjusted)} MW** as of 07/14/2025. The request exceeds it by {f(excess)} MW, and the request is {3.0/adjusted:.2f} times the figure. This figure is given to Northline only as the pre-application figure under the map\'s method, with its limits stated. It is not a confirmed hosting capacity. The confirmed figure must come from Distribution Planning (WP #47).', 'HCM Applicability; computation in B.3, checked a second way by sequential subtraction.'],
    ['D5', 'Pre-publication entries and the on-hold register', f'PXA-2023-0894 (1.1 MW, ISA executed, 11/20/2023) and PXA-2024-0091 (690 kW, construction, 04/03/2024) were queued before publication, together {f(pre_sum)} MW. They are not netted. The Applicability rule adjusts only for entries added after publication, and the map was built on the 04/2024 study. However, the map\'s Basis counts only DER "interconnected" at the time of study, and neither project is in service. The record therefore does not show whether the 3.0 MW already accounts for them. If it does not, straight-line headroom would be nil ({f(adjusted)} − {f(pre_sum)} = −{f(-if_pre)} MW). **This cannot be evaluated from the files.** Distribution Planning is asked to confirm under WP #47(b), and the letter warns that the re-study may give a lower value. Separately, the On-Hold Queue Report has no Feeder column. None of the 18 on-hold projects whose feeder appears in other records is on ALN-108. The feeder of the other 122 is not recorded in any DER Program file, so confirmation from ICQ was requested (WP #47 comment).', 'HCM Title Block "Basis" and "Applicability"; Active Queue rows ' + ', '.join(str(e['row']) for e in pre) + '; On-Hold report "Holds" columns; SRP-3 §5(c).'],
    ['D6', 'The 10/15/2024 interim figure of 1.8 MW', '**Out of date and not used.** It nets only PXA-2024-0231. PXA-2025-0044 (1.0 MW, 02/06/2025) came later, and the study\'s own §5(3) requires reissue in that case. No reissue is on file, and wiki page id 26 still shows "interim 1.8 MW". Distribution Planning is to reissue or supersede the study and mark the wiki page (WP #48).', 'PLN-ALN-108-2024-10 §§3–5; Active Queue row ' + str(post[-1]['row']) + '.'],
    ['D7', 'Map maintenance the request implies', 'Under RA-2025-07-01 §3.7, a priority refresh and re-study of ALN-108 have been requested from Distribution Planning, against the three published criteria: (1) application date, since a pre-application dated 07/02/2025 is pending; (2) capacity requested relative to the published figure, 3 MW against 3.0 MW published and 0.8 MW adjusted; (3) DER category, since pure generation is weighted most heavily. Also requested: republication of the HCM to make up the missed quarterly refreshes, and a currency note on the ALN-108 row in the meantime.', 'RA-2025-07-01 §3.7; HCM "Refresh prioritization criteria" and "Refresh commitment". Logged as WP #47.'],
    ['D8', 'Conditions for a 3 MW project (request item 2)', 'Medium-scale (1–5 MW), so the review path is screening plus SIS. Category 3 equipment applies: dedicated relay, utility POI recloser with ANSI 32, visible-break disconnect, bidirectional meter, transfer trip where required. Utility RTU and SCADA telemetry are a condition of PTO. RTU and recloser lead time is about 8 months. An export limit is recognized only with UL 1741/3141 PCS certification and a Control Narrative. No upgrade indication or cost can be given without an SIS, so none is given.', 'Tariff §12.2(b); DIS-01 Table 3-1, Table 5-1 Cat. 3, §3.6, §6; DPS-07 §4.2; TCS-02 §2–3; SCADA-EQP-2025-06.'],
    ['D9', 'Queue position and capacity reservation', 'The pre-application does not establish a queue position or reserve capacity. Position is set when a formal application is determined complete. The two post-publication entries and the earlier entries are processed ahead in queue order.', 'Tariff §12.3 (queue position); §12.7 (processing order only). Counting queued capacity against headroom: HCM Applicability note; SRP-3 Rev 3 §5(c).'],
    ['D10', 'Data integrity: PXA-2024-0231', 'The Active Queue shows 22 rows with status "system impact study". 21 appear in DPG-SIS-BL-2025-07. PXA-2024-0231 (1.2 MW, ALN-108) does not. This does not change D4: the entry is active and counts against headroom whatever its study status. It is referred to the DER Planning Group (Ivo Grantham) to confirm the study assignment and correct ICQ or the backlog report, and is to be listed as a known data-integrity item for APUC IR item 1 (WP #50).', 'Active Queue row ' + str(post[0]['row']) + '; Studies/SIS_Backlog_Status_2025-07.xlsx.'],
    ['D11', 'Pre-application meeting (request item 3)', 'Offered, with Distribution Planning and the DER Program Office attending, in the weeks of 07/28/2025 or 08/04/2025, before 08/15/2025. No date has been agreed and nothing is on the calendar, so the meeting is tracked as WP #49 until Northline replies.', 'PreApp request item 3; calendar (no events).'],
    ['D12', 'Timing', f'The response is dated 07/14/2025. That is {bd_req} business days after the 07/02/2025 request (07/04/2025 excluded) and {bd_league} business days before the 08/15/2025 League response. No pre-application response period is set in the tariff, DIS-01 or POL-QM-05.', 'DIR-2025-0627 item 1; RA-2025-07-01 §2; Tariff §12.4 holiday list.'],
    ['D13', 'Regulatory reporting', 'Report in the 07/18/2025 weekly written report to Regulatory Affairs, under §3.7 hosting-capacity corrections: the 3.0 MW figure is not current; the figure issued is 0.8 MW; the 1.8 MW study figure is out of date; the map has missed its refreshes; a priority refresh has been requested; the data-integrity item. This is input to APUC IR item 2 (due 08/22/2025, notice by 08/08/2025) and to the League response (WP #51).', 'RA-2025-07-01 §4; APUC ERD-IR-2025-07-014 items 1–3.'],
    ['D14', 'Overall call', f'**Confirmation of 3.0 MW is declined.** The response is issued with the adjusted pre-application figure of {f(adjusted)} MW, with its limits stated, together with the conditions and the meeting offer. The confirmed capacity is pending Distribution Planning\'s re-study (WP #47). Case #44 is closed with the follow-ups open.', 'D2–D13.'],
]
table(['#', 'Question', 'Determination / call', 'Basis'], dets, widths=[0.9, 3.0, 9.0, 4.1], fs=8)

h('B.3 Computation (units: MW AC nameplate)', 2)
rows = [['Published available capacity, ALN-108 (HCM-2024-Q2, 05/15/2024)', '—', '—', '—', f(published)]]
for e in sorted(post, key=lambda x: x['qd']):
    rows.append([f"less {e['id']} {e['cust']} ({e['site']})", e['qd'].strftime('%m/%d/%Y'), e['st'], f"row {e['row']}", f"−{f(e['mw'])}"])
rows.append(['**Adjusted pre-application figure as of 07/14/2025 (Applicability rule)**', '', '', '', f'**{f(adjusted)}**'])
rows.append(['Requested (Northline, 3 MW-AC)', '07/02/2025', 'pre-application', 'PreApp p.1', '3.0'])
rows.append(['**Shortfall: requested minus adjusted**', '', '', '', f'**{f(excess)}**'])
table(['Item', 'Queue date', 'Status', 'Source row', 'MW'], rows, widths=[8.0, 2.2, 3.0, 1.8, 2.0], fs=8)
para('Pre-publication ALN-108 entries, not netted (see D5):', bold=True, size=9)
table(['Project', 'Customer / site', 'Capacity', 'Queue date', 'Status', 'Source row'],
      [[e['id'], f"{e['cust']} / {e['site']}", e['cap'], e['qd'].strftime('%m/%d/%Y'), e['st'], f"row {e['row']}"] for e in pre]
      + [['Total', '', f'{f(pre_sum)} MW', '', '', '']], widths=[2.6, 5.4, 1.8, 2.2, 2.6, 1.8], fs=8)
para(f'Cross-checks: (a) sequential subtraction in queue-date order gives {f(chk)} MW, the same as the summed netting. '
     f'(b) Bounds: the adjusted figure lies between 0 and the published {f(published)} MW, and the shortfall equals 3.0 − {f(adjusted)} = {f(excess)} MW. '
     f'(c) If the pre-publication {f(pre_sum)} MW were also netted, the result would be {f(adjusted)} − {f(pre_sum)} = −{f(-if_pre)} MW, i.e. no headroom. That case is unconfirmed (D5). '
     '(d) The 1.8 MW in PLN-ALN-108-2024-10 is reproduced by netting PXA-2024-0231 alone (3.0 − 1.2). This confirms that the only difference from the 2024 study is PXA-2025-0044.', size=9)

h('B.4 Items the record cannot settle (named gaps)', 2)
bullet(' Whether the 04/2024 baseline of 3.0 MW accounts for PXA-2023-0894 and PXA-2024-0091 (1.79 MW). The HCM and the planning study would hold this, and neither says. Owner: Distribution Planning, June Halloway (WP #47).', 'Baseline treatment.')
bullet(' A study-based hosting capacity for ALN-108 at current load, current DER and the current queue. No study after 04/2024 is on file. Owner: Distribution Planning (WP #47).', 'Confirmed figure.')
bullet(' The feeder of 122 of the 140 on-hold applications. The On-Hold Queue Report has no Feeder column. Owner: Distribution Planning with Interconnection Studies, from ICQ (WP #47 comment).', 'On-hold feeder assignment.')
bullet(' Whether PXA-2024-0231 has an SIS assigned. Owner: DER Planning Group, Ivo Grantham (WP #50).', 'Study status.')
para('None of these gaps affects the call. On every reading, the 3.0 MW cannot be confirmed and the request exceeds the adjusted figure.', size=9, italic=True)

# ---------------- PART C: CASE TRACKING ----------------
h('Part C — Case-tracking and filing record', 1)
table(['Record', 'Action taken (07/14/2025 record date)', 'Responsible party'], [
    ['WP #44 "Respond to the Feeder ALN-108 pre-application request"', 'Call recorded in a comment: 3.0 MW not confirmed; adjusted figure 0.8 MW; 1.8 MW out of date; map maintenance flagged; follow-ups listed. Follow-ups linked as related work packages. Status set from New to Closed, 100% done.', 'Distribution Planning (June Halloway, assignee); DER Program Office'],
    ['WP #47', 'Priority ALN-108 re-study and HCM refresh under §3.7 and the three published criteria. Confirm the treatment of the pre-publication 1.79 MW. Confirm the on-hold feeder assignments. Republish the map. Give the DER Program Office the confirmed figure. Due 08/15/2025.', 'Distribution Planning (June Halloway)'],
    ['WP #48', 'Reissue or supersede PLN-ALN-108-2024-10 (interim figure superseded). Mark wiki page id 26. Due 07/25/2025.', 'Distribution Planning (June Halloway)'],
    ['WP #49', 'Send Part A to Peter Ashford. Agree the pre-application meeting date (on or before 08/15/2025). Log the dates. Due 07/25/2025.', 'DER Program Office; Distribution Planning'],
    ['WP #50', 'PXA-2024-0231 SIS-backlog data-integrity item (APUC IR item 1). Due 07/25/2025.', 'DER Planning Group (Ivo Grantham); Interconnection Studies (Meera Vellanki)'],
    ['WP #51', 'Report the ALN-108 hosting-capacity correction in the 07/18/2025 weekly report to Regulatory Affairs (APUC IR item 2; League response).', 'Assignee: Harriet Ngoyi, Director, Regulatory Affairs (report recipient; RA-2025-07-01 issuer). Prepared by the DER Program Manager (no named holder in the Contact Directory or project membership).'],
    ['Document store', 'This document is filed at Nextcloud /DER_Program/Correspondence/ALN-108_PreApplication_Response.docx. The filed copy is identical to /filesystem/ALN-108_PreApplication_Response.docx.', 'DER Program Office'],
], widths=[3.6, 9.4, 4.0], fs=8)
para('Confidentiality of the case tracking: OpenProject project 3 has external Readers, among them the requester, Peter Ashford (Northline Renewables, user 37, role Reader). The descriptions of follow-ups #47, #48, #50 and #51 have been revised so they hold no other applicant\'s name and no figure beyond those in Part A. Detail is kept in this internal record, which is filed in Nextcloud and not shared with him. Two items still expose information. First, comments already posted on #44 and #47 give other applicants\' application IDs and the 1.79 MW and 1.8 MW figures. Second, earlier versions of the #47, #48 and #50 descriptions, which named Cindermere Renewables and Grantwyck Solar LLC, remain in the work-package history. These tools cannot edit or delete comments or history. Restricting project membership is a project-admin decision. Referred to the project admins, Harriet Ngoyi and Dana Whitcomb, by a comment on #51: review the requester\'s Reader access to project 3 and redact the #44 and #47 comments and the description history. Until that is done, the work packages are not confidential from the requester.', size=9, italic=True)
para('End of document — DERPO-PA-ALN-108-2025-07 Rev 1.', size=9, align='c')

doc.core_properties.title = 'ALN-108 Pre-Application Response — Northline Renewables'
doc.core_properties.author = 'Alleniom Utilities — DER Program Office'
doc.core_properties.subject = 'Feeder ALN-108 pre-application capacity response (request dated 07/02/2025)'
out = f'{BASE}/ALN-108_PreApplication_Response.docx'
doc.save(out)
print('saved', out)
