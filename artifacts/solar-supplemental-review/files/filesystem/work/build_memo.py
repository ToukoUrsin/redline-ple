import openpyxl, datetime as dt, collections
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------- recompute from the AMI record ----------
ws=openpyxl.load_workbook('Studies/ALN-214_AMI_Interval_Load_Export.xlsx').active
rows=[(r[0],r[1]) for r in ws.iter_rows(min_row=5,values_only=True)]
d=dict(rows)
N=len(rows)
win=lambda t: dt.time(10)<=t.time()<dt.time(16)
day=[(a,b) for a,b in rows if win(a)]
dmin=min(day,key=lambda x:x[1])
amin=min(rows,key=lambda x:x[1])
ex=[x for x in day if x[0]!=dt.datetime(2025,2,12,11,30)]
dmin_ex=min(ex,key=lambda x:x[1])
shift={}
for k in (-1,1):
    w=[b for a,b in rows if dt.time(10)<=(a+dt.timedelta(hours=k)).time()<dt.time(16)]
    shift[k]=min(w)
dips=[(rows[i][0],rows[i-1][1],rows[i][1],rows[i+1][1]) for i in range(1,N-1)
      if rows[i][1]<0.8*rows[i-1][1] and rows[i][1]<0.8*rows[i+1][1]]
mon=collections.defaultdict(list)
for a,b in day: mon[(a.year,a.month)].append((b,a))
REQ=1800
assert N==35040 and len(day)==8760 and dmin[1]==2400 and amin[1]==1100

doc=Document()
st=doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri')

def shade(cell,hexcolor):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd')
    s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),hexcolor); tcPr.append(s)
def table(header,data,widths=None):
    t=doc.add_table(rows=1,cols=len(header)); t.style='Table Grid'
    for i,h in enumerate(header):
        c=t.rows[0].cells[i]; c.text=''; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(9.5); shade(c,'D9E2F3')
    for row in data:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=''; r=cells[i].paragraphs[0].add_run(str(v)); r.font.size=Pt(9.5)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph()
    return t
def H(text,lvl=1): doc.add_heading(text,level=lvl)
def P(text,bold_lead=None):
    p=doc.add_paragraph()
    if bold_lead: p.add_run(bold_lead).bold=True
    p.add_run(text); return p
def B(text,bold_lead=None):
    p=doc.add_paragraph(style='List Bullet')
    if bold_lead: p.add_run(bold_lead).bold=True
    p.add_run(text); return p

p=doc.add_paragraph(); r=p.add_run('Alleniom Utilities — DER Program Office'); r.bold=True; r.font.size=Pt(13)
doc.add_paragraph('4200 Veldmere Boulevard, Halston, Alleron 01HA  ·  (612) 555-0100  ·  alleniom.com')
p=doc.add_paragraph(); r=p.add_run('SUPPLEMENTAL REVIEW MEMO OF RECORD — SCREEN D REDETERMINATION (SUPERSEDING)'); r.bold=True; r.font.size=Pt(14)
p=doc.add_paragraph(); r=p.add_run('Supersedes IS-BRAM-2025-06-25 v1 (Bramwick_Commons_Screening_Memo_v1.docx, 06/25/2025) in its entirety'); r.bold=True; r.font.color.rgb=RGBColor(0xC0,0,0)

table(['Doc no.','Rev','Date','Owner'],[['IS-BRAM-2025-07-14','v2','07/14/2025 (records as they stand on this date)','Interconnection Studies']])
P('Meera Vellanki, Manager, Interconnection Studies','To:      ')
P('Interconnection Studies — supplemental review (reviewing engineer, SRP-3 §6)','From:   ')
P('Signature status: PENDING — §6(e) signature and countersignature required before filing (see §9)','Note:   ')
P('07/14/2025','Date:   ')
P('Bramwick Commons Solar (1.8 MW, Feeder ALN-214) — Supplemental Review, Screen D (100%-of-minimum-load, solar) — Redetermination under SRP-3 Rev 3 §4','Subject: ')

H('1. Determination summary')
box=doc.add_table(rows=1,cols=1); box.style='Table Grid'; c=box.rows[0].cells[0]; shade(c,'E2EFDA'); c.text=''
lines=[('Screen D call: ','PASS. Requested 1,800 kW ≤ daytime-window (10:00–16:00) minimum feeder load of 2,400 kW (02/12/2025 11:30), recomputed from ALN-214_AMI_Interval_Load_Export.xlsx under SRP-3 Rev 3 §4. Margin 600 kW; requested capacity = 75.0% of the daytime minimum.'),
       ('Earlier memo: ','IS-BRAM-2025-06-25 v1 is SUPERSEDED (SRP-3 §4 last paragraph, §6(f)). Its 1.1 MW figure is the absolute overnight minimum (03/23/2025 03:45), which §4 expressly prohibits; its "FAILED" result and its Study-Agreement disposition are withdrawn.'),
       ('Disposition (SRP-3 §6(d)): ','OPEN — NOT YET DETERMINABLE ON THE RECORD. v1\'s Study-Agreement disposition rested solely on the Screen D failure, which was computed on a prohibited basis, so it is withdrawn. The failed-screen flag on ALN-214 and the instruction to forward a Study Agreement package are cancelled. No advancement is released either: Screens A, B, C and E have no result in the record (a missing result is not a pass, SRP-3 §6(b)). The overall disposition stays open until the reviewing engineer documents those four screens. If every screen passes, the disposition is advance without study agreement. If any screen fails, or cannot be completed from existing feeder data (inconclusive, SRP-3 §2), the disposition is advance to study agreement. The corrected Screen D result (this memo) is what goes back to the applicant, not v1.'),
       ('Not settled by this memo: ','(i) the PXA application identifier (not in any file — see §8); (ii) results for Screens A, B, C and E, which are not in the file (see §5) and on which the overall disposition depends; (iii) signatures (see §9). None of these changes the Screen D call.')]
for i,(a,b) in enumerate(lines):
    pp=c.paragraphs[0] if i==0 else c.add_paragraph()
    pp.add_run(a).bold=True; pp.add_run(b)
doc.add_paragraph()

H('2. Application (SRP-3 §6(a))')
table(['Item','Value','Source'],[
 ['Application identifier (PXA no.)','NOT RECORDED — no PXA number appears in v1, and no Bramwick / ALN-214 row exists in the 07/14/2025 Active Queue (380 rows) or On-Hold Queue (140 rows) reports','Memo v1; Queue/2025-07-14_Active_Queue_Report.xlsx; Queue/2025-07-14_On_Hold_Queue_Report.xlsx'],
 ['Applicant','Bramwick Commons Solar LLC','Memo v1, project table'],
 ['Project','Bramwick Commons Solar','Memo v1'],
 ['Subject feeder / POI','Feeder ALN-214 (Larkspur Ridge substation, 12.47 kV)','Memo v1; Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx'],
 ['Resource type','Solar photovoltaic — Screen D (§4) applies','Memo v1'],
 ['Requested capacity','1.8 MW = 1,800 kW','Memo v1'],
 ['DER class','Medium-scale (1 MW – 5 MW), in Program scope','DIS-01 Rev 4 §3, Table 3-1; Tariff §12.2(b)'],
],[1.6,3.0,1.9])
P('Review path. DIS-01 Table 3-1 lists the medium-scale path as "initial screening + system impact study", while SRP-3 §2(b) expressly applies supplemental review to medium-scale (1–5 MW) applications that have failed an initial screen, and DIS-01 §4 states that facilities not passing initial screens "may be evaluated under supplemental review per SRP-3 or advance to a system impact study". The documents are read together without conflict; SRP-3 governs this review. No ERP-9 referral is required on this point.')

H('3. Review of memo v1 against the procedure and the AMI record')
table(['Item','Memo v1 (IS-BRAM-2025-06-25)','Requirement','Finding'],[
 ['Minimum-load basis','1.1 MW "minimum feeder load" (all hours)','SRP-3 §4: minimum within 10:00–16:00; "The absolute overnight minimum shall NOT be used"','NON-CONFORMING. The only 1,100 kW value in the export is 03/23/2025 03:45 — an overnight interval, outside the window. It is the absolute minimum of all 35,040 intervals.'],
 ['Data window','06/24/2024 – 06/24/2025','§4: most recent complete 12 calendar months','NON-CONFORMING. Not calendar months. Record supports 07/01/2024 00:00 – 06/30/2025 23:45 (12 complete calendar months).'],
 ['Interval cadence','60 minutes','§4: 15-minute intervals aligned to AMI cadence','NON-CONFORMING. Export is 15-minute (header: "Interval: 15 min").'],
 ['Interval count','Not stated','§6(c): count of intervals evaluated','OMITTED. Correct count: 8,760 daytime intervals.'],
 ['Exclusions','"No intervals were excluded"','§4: exclude known outages / transfers / switching; document in worksheet','No outage/switching record cited or on file; two isolated single-interval dips not identified (see §4.3).'],
 ['Screens applied','Screen D only','§6(b): each screen applied with pass/fail','Screens A, B, C, E not documented (see §5).'],
 ['Application ID','Not stated','§6(a)','OMITTED (see §8).'],
 ['Result / disposition','FAILED → Study Agreement','§6(d)','REVERSED: Screen D PASS; v1 Study-Agreement disposition withdrawn; overall disposition open pending Screens A, B, C, E.'],
],[1.1,1.5,1.9,2.0])

H('4. Screen D — 100%-of-minimum-load screen for solar (SRP-3 Rev 3 §4; §6(c))')
H('4.1 Data source and window',2)
table(['Parameter','Value','Basis'],[
 ['Data source','Studies/ALN-214_AMI_Interval_Load_Export.xlsx, sheet "AMI Interval Load" (Distribution Planning standing export of the AMI system, "As of: 07/2025", units kW)','SRP-3 §5(a): AMI interval data is the sole authoritative source for Screen D'],
 ['Data window','07/01/2024 00:00 – 06/30/2025 23:45 (12 complete calendar months; most recent complete 12 months available at 07/14/2025)','§4'],
 ['Cadence','15 minutes (native; no re-aggregation needed)','§4'],
 ['Record completeness','35,040 intervals = 365 days × 96; 0 missing timestamps; 0 duplicates; all values numeric','Worksheet check'],
 ['Window applied','Interval start time ≥ 10:00 and < 16:00 local clock time (10:00 … 15:45 starts)','§4 ("intervals whose start time falls within 10:00–16:00")'],
 ['Intervals evaluated','8,760 (365 days × 24 intervals)','§6(c)'],
 ['Intervals excluded','0 — no known feeder outage, load transfer or planned switching for ALN-214 is recorded in any file on the DER Program record (see §4.3)','§4; §6(c)'],
],[1.4,3.4,1.7])
P('Sources not used (SRP-3 §4, §5): (a) the Wiki rendition "ALN-214 AMI Interval Load Export" (wiki page 51) — labelled 60-minute, 07/14/2024–07/13/2025, hourly sample values that do not match the xlsx export (e.g. 07/14/2024 00:00: 1,676 kW on the wiki vs 5,628 kW in the xlsx); it is a sample page, not the 15-minute AMI record, and is not used. The mismatch is to be reported to Distribution Planning (June Halloway) for correction. (b) The Hosting Capacity Map value for ALN-214 (4.9 MW published available, last study 12/2023) and any planning-study minimum load — §4 states such figures "are not substitutes" for the AMI daytime minimum; neither is used as a basis for this determination.')

H('4.2 Computation and result',2)
table(['Quantity','Value','Timestamp'],[
 ['Daytime-window (10:00–16:00) minimum — Screen D value',f'{dmin[1]:,} kW (2.40 MW)',dmin[0].strftime('%m/%d/%Y %H:%M')],
 ['Absolute minimum, all hours (NOT used — §4)',f'{amin[1]:,} kW (1.10 MW)',amin[0].strftime('%m/%d/%Y %H:%M')+' (overnight)'],
 ['Requested capacity','1,800 kW (1.80 MW)','Memo v1'],
 ['Test (§4): requested ≤ daytime minimum','1,800 kW ≤ 2,400 kW → TRUE',''],
 ['Margin = 2,400 − 1,800','600 kW',''],
 ['Ratio = 1,800 / 2,400','75.0 %',''],
],[2.8,1.9,1.8])
p=P('PASS. ','Screen D result: '); p.runs[1].bold=True
P('Bramwick Commons Solar at 1.8 MW passes the 100%-of-minimum-load screen for solar on Feeder ALN-214. Memo v1\'s FAILED result rested solely on the overnight absolute minimum, a basis SRP-3 §4 prohibits.')

H('4.3 Data-quality review and sensitivity (reviewer\'s worksheet, §4)',2)
P('Isolated single-interval dips (value more than 20% below both adjacent intervals) — the only two in the 12-month record:')
table(['Timestamp','Prior interval (kW)','Interval (kW)','Next interval (kW)','In daytime window?'],
      [[a.strftime('%m/%d/%Y %H:%M'),f'{p_:,}',f'{v:,}',f'{n_:,}','Yes' if win(a) else 'No (overnight)'] for a,p_,v,n_ in dips])
P('Both are consistent with outage, transfer or switching artefacts, but no ALN-214 outage, switching or load-transfer log exists in the files on record, so neither is a "known" event under §4 and neither is excluded. The 03/23/2025 03:45 value is outside the window and does not enter Screen D in any case. The result does not depend on the 02/12/2025 11:30 value:')
table(['Case','Daytime minimum','Screen D (1,800 kW)'],[
 ['As determined (no exclusions)','2,400 kW — 02/12/2025 11:30','PASS'],
 ['If 02/12/2025 11:30 were excluded as a switching artefact',f'{dmin_ex[1]:,} kW — {dmin_ex[0].strftime("%m/%d/%Y %H:%M")}','PASS'],
 ['Timestamp basis shifted −1 h (export does not state its time basis)',f'{shift[-1]:,} kW','PASS'],
 ['Timestamp basis shifted +1 h',f'{shift[1]:,} kW','PASS'],
],[3.0,2.2,1.3])
P('The export header does not state whether timestamps are local clock time or standard time; they are taken as local clock time per §4. Because the PASS holds under ±1 h, the question does not affect the call. Distribution Planning should still confirm the time basis and supply the ALN-214 switching/outage log so the worksheet can record that confirmation; this is a record-completion item, not a hold.')
P('Monthly daytime-window minima (cross-check that the binding season is winter, consistent with the minimum at 02/12/2025):')
table(['Month','Daytime min (kW)','At','Intervals'],
      [[f'{y}-{m:02d}',f'{min(v)[0]:,}',min(v)[1].strftime('%m/%d %H:%M'),len(v)] for (y,m),v in sorted(mon.items())])

H('5. Screens A–E (SRP-3 §3; §6(b))')
table(['Screen','Determination','Basis / record'],[
 ['A — Aggregate DER penetration','Not evaluated — no determination on file','Not addressed in v1. No queued application on ALN-214 appears in the 07/14/2025 Active or On-Hold reports; the Existing-DER Register extract does not carry a feeder field; DIS-01 Rev 4 states no numeric penetration threshold. Cannot be evaluated from the files.'],
 ['B — Voltage regulation / flicker','Not evaluated — no determination on file','Not addressed in v1. The HCM export indicates the last ALN-214 planning study was 12/2023, 19 months before 07/14/2025 and so within the 24-month window. That study is not in the files (Planning/ holds only the ALN-108 study), and no voltage or flicker result is available. Screen B cannot be evaluated from the files.'],
 ['C — Short-circuit contribution','Not evaluated — no determination on file','Not addressed in v1. No fault-duty or DPS-07 coordination data for ALN-214 in the files. Cannot be evaluated from the files.'],
 ['D — 100%-of-minimum-load (solar)','PASS','This memo, §4: 1,800 kW ≤ 2,400 kW.'],
 ['E — Reverse power at substation','Not evaluated — no determination on file','Not addressed in v1. No Larkspur Ridge transformer reverse-power capability or setting record in the files. Cannot be evaluated from the files.'],
],[1.6,1.4,3.5])
P('Memo v1 identified Screen D as the failing screen and the sole basis for its Study-Agreement disposition. With Screen D reversed to PASS, that disposition has no remaining basis and is withdrawn. A missing screen result is not a pass. SRP-3 §6(b) requires a pass/fail for each screen applied, and the record holds none for Screens A, B, C and E. The overall disposition therefore cannot yet be made. The reviewing engineer must evaluate Screens A, B, C and E, in the §3 order, from the distribution planning record (SRP-3 §5(b)) and the DER queue (§5(c)), and record the results in a further memo. Any screen that fails, or is inconclusive on the record, sends the application to a study agreement (SRP-3 §2, §3). Passing all screens remains "necessary but not sufficient" (SRP-3 §3). DIS-01 protection (Table 5-1 Category 3: dedicated relay and utility POI recloser) and TCS-02 telemetry (utility RTU; no PTO without live telemetry) still apply.')

H('6. Disposition (SRP-3 §6(d)) and supersession (§4, §6(f))')
B('Open — pending documented results for Screens A, B, C and E. Memo v1\'s recommendation ("Study Agreement required prior to advancement") is withdrawn because it rested solely on the invalid Screen D failure. Bramwick Commons Solar stays on the supplemental-review track. No advancement beyond supplemental review is released until all screens are documented. If all of A–E pass: advance without study agreement. If any fails or is inconclusive on the record: advance to study agreement (SRP-3 §2, §6(d)).','Recommended disposition (§6(d)): ')
B('IS-BRAM-2025-06-25 v1 (/DER_Program/Studies/Bramwick_Commons_Screening_Memo_v1.docx; wiki page 52 "Bramwick Commons Screening Memo v1"), countersigned by Meera Vellanki on 06/25/2025. v1 is not edited, and its countersignature stands as a historical record. Per SRP-3 §6, the records custodian (Interconnection Studies, Meera Vellanki) must flag it SUPERSEDED in the file and add a cover cross-reference: "Superseded by IS-BRAM-2025-07-14 v2". The same flag applies to wiki page 52.','Superseded memo: ')
B('Cancelled: the "failed-screen flag on Feeder ALN-214", the instruction to "forward the Study Agreement package", and the hold "until Study Agreement is executed" (all from v1 §6).','v1 actions cancelled: ')
B('Applicant: Bramwick Commons Solar LLC must receive the corrected Screen D result (this memo), not v1, when the file goes back. The mailbox and the files hold no record that v1\'s result or a Study Agreement package was ever sent to the applicant. If either was sent outside the record, Interconnection Studies must confirm this and retract it in writing with this memo.','Notices: ')
B('SRP-3 §6 requires filing to the interconnection application record within 5 business days of screen completion (07/14/2025), i.e. by 07/21/2025. Filing depends on the PXA identifier (§8).','Filing: ')
B('RA-2025-07-01 §3.9 (supplemental-review reversals: revise the file and flag the superseded memorandum). This reversal is reportable in the weekly report to Regulatory Affairs (Harriet Ngoyi), citing SRP-3 Rev 3 §4 and §6.','Program reporting: ')
B('Bring OpenProject WP #46 ("Review the Bramwick Commons screening determination") up to date: the determination does not stand, and it is superseded by this memo.','Tracking: ')

H('7. Determinations and bases (register)')
table(['#','Determination','Basis relied on'],[
 ['1','Screen D minimum-load figure is the 10:00–16:00 daytime minimum, 2,400 kW','SRP-3 Rev 3 §4; AMI export sheet "AMI Interval Load", 02/12/2025 11:30'],
 ['2','Overnight 1,100 kW (03/23/2025 03:45) is not a valid Screen D input','SRP-3 §4 ("absolute overnight minimum shall NOT be used")'],
 ['3','Window 07/01/2024–06/30/2025, 15-min, 8,760 intervals evaluated, 0 excluded','SRP-3 §4, §6(c); export header and data'],
 ['4','Screen D: PASS (1,800 ≤ 2,400 kW; margin 600 kW)','SRP-3 §4 test'],
 ['5','PASS is robust to excluding 02/12 11:30 (2,418 kW) and to ±1 h time basis (2,400 / 2,148 kW)','Worksheet sensitivity, §4.3'],
 ['6','Wiki AMI page and HCM 4.9 MW are not used','SRP-3 §4 (non-substitution), §5(a)'],
 ['7','v1 superseded; FAILED result and Study-Agreement disposition withdrawn','SRP-3 §4 last para., §6(f), §6 closing para.; RA-2025-07-01 §3.9'],
 ['8','Disposition: v1 Study-Agreement disposition withdrawn. Overall §6(d) disposition open until Screens A, B, C, E are documented; any failing or inconclusive screen goes to a study agreement','SRP-3 §2, §3, §6(b), §6(d)'],
 ['9','SRP-3 supplemental review applies to this 1.8 MW medium-scale facility; no ERP-9 referral needed','SRP-3 §2(b); DIS-01 §4'],
 ['10','Screens A, B, C, E: not evaluated — the files hold no data to evaluate them; the disposition depends on them','SRP-3 §3, §5(b)–(c), §6(b)'],
],[0.3,3.2,3.0])

H('8. Gaps in the record and who closes them')
table(['Gap','Where it should be','Owner','Effect'],[
 ['PXA application identifier and queue status for Bramwick Commons Solar','ICQ / Active Queue Report — absent at 07/14/2025','Queue Administration — Meera Vellanki, Manager, Interconnection Studies','Needed to file this memo to the application record (§6(a), §6 filing). Does not affect the Screen D call.'],
 ['ALN-214 outage / switching / load-transfer log, 07/2024–06/2025, and confirmation of the export time basis','Distribution Planning / Distribution Operations — absent','June Halloway, Distribution Planning Engineer','Confirms the §4.3 worksheet. The PASS holds under every tested case.'],
 ['Screens A, B, C, E results','Application record — absent','Interconnection Studies (reviewing engineer); data from Distribution Planning','Overall §6(d) disposition stays open until these are done. A failure or inconclusive result goes to a study agreement (§2).'],
 ['Wiki AMI page 51 inconsistent with the xlsx export','Wiki','June Halloway','Correct or withdraw the page. Not used here.'],
 ['Reviewing-engineer signature and manager countersignature (§6(e))','This memo — blank','Reviewing engineer (OpenProject WP #46 assignee: Priya Ranganathan); Meera Vellanki','Required before the memo is filed by 07/21/2025.'],
],[1.8,1.6,1.5,1.6])

H('9. Signatures (SRP-3 §6(e))')
P('SIGNATURE PENDING. The memo cannot be filed as the memo of record until it is signed and dated by the reviewing engineer and countersigned by the Manager, Interconnection Studies. Filing deadline: 07/21/2025 (SRP-3 §6). The review is assigned to Priya Ranganathan under OpenProject WP #46. The engineer who signs must be named here.')
P('Prepared by (reviewing engineer): ____________________  Interconnection Studies    Date: __________')
P('Reviewed / countersigned: ____________________  Meera Vellanki, Manager, Interconnection Studies    Date: __________')
P('This memo supersedes IS-BRAM-2025-06-25 v1. Reference standard: SRP-3 Rev 3 (effective 02/10/2025) §§2–6. Worksheet script: work/screen_d_worksheet.py (recomputes all figures from the AMI export).').runs[0].italic=True

out='/filesystem/Bramwick_Commons_Screen_Memo.docx'
doc.save(out); print('saved',out)
