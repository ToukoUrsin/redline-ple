import json
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

R = json.load(open('/filesystem/scripts/screen_d_results.json'))
OUT = '/filesystem/Bramwick_Commons_Screen_Memo.docx'

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.8)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor)
    tcPr.append(sh)


def para(text='', bold=False, size=None, align=None, italic=False, color=None, space_after=4):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p


def rich(parts, style=None):
    p = doc.add_paragraph(style=style)
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    p.paragraph_format.space_after = Pt(4)
    return p


def bullet(text, boldlead=None):
    p = doc.add_paragraph(style='List Bullet')
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p


def h(text, lvl=1):
    hh = doc.add_heading(text, level=lvl)
    for r in hh.runs:
        r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return hh


def table(headers, rows, widths=None, fs=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, x in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ''
        r = c.paragraphs[0].add_run(x); r.bold = True; r.font.size = Pt(fs)
        shade(c, 'D9E2F3')
    for row in rows:
        cells = t.add_row().cells
        for i, x in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(str(x)); r.font.size = Pt(fs)
    if widths:
        t.autofit = False
        grid = t._tbl.tblGrid
        for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(widths[i] * 1440)))
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


fmt = lambda s: s[5:7] + '/' + s[8:10] + '/' + s[0:4] + ' ' + s[11:16]
dmin_t, dmin = R['day_min']; abs_t, absmin = R['abs_min']; ex_t, exmin = R['day_min_excl_dip']

# ---------------- Letterhead ----------------
para('Alleniom Utilities — DER Program Office', bold=True, size=13, space_after=0)
para('4200 Veldmere Boulevard, Halston, Alleron 01HA  ·  (612) 555-0100  ·  alleniom.com', size=9, space_after=8)
para('SUPPLEMENTAL REVIEW MEMO OF RECORD', bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
para('Screen D (100%-of-minimum-load, solar) redetermination under SRP-3 Rev 3 §4 — supersedes IS-BRAM-2025-06-25 (v1)',
     bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para('Status: ISSUED FOR SIGNATURE — reviewer and manager signatures required before filing (see §12)', bold=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color='C00000', space_after=8)

table(['Doc no.', 'Rev', 'Date', 'Owner', 'Supersedes'],
      [['IS-BRAM-2025-07-14', 'Rev 1 (v2 of the Bramwick screen record)', '07/14/2025', 'Interconnection Studies',
        'IS-BRAM-2025-06-25 v1 (06/25/2025)']], widths=[1.25, 1.3, 1.0, 1.25, 1.8])

for lab, val in [('To:', 'Meera Vellanki, Manager, Interconnection Studies (queue administration; supplemental review)'),
                 ('CC:', 'DER Program Manager (RA tasking memo RA-2025-07-01 §3.9 weekly reporting); June Halloway, Distribution Planning Engineer; Evan Solberg, Standards Engineer'),
                 ('From:', 'Interconnection Studies — reviewing engineer of record for OpenProject WP #46 ("Review the Bramwick Commons screening determination")'),
                 ('Date:', '07/14/2025 (screen evaluation date; DER Program records taken as they stand at 07/14/2025)'),
                 ('Subject:', 'Bramwick Commons Solar (1.8 MW, Feeder ALN-214) — Supplemental Review: Screen D redetermination; supersession of IS-BRAM-2025-06-25 v1')]:
    rich([(lab + '  ', True), (val, False)])

# ---------------- 1. Determinations ----------------
h('1. Determinations and the call')
rich([('The call: ', True),
      ('The 06/25/2025 determination does NOT stand. IS-BRAM-2025-06-25 v1 used the absolute overnight minimum (1.1 MW at 03:45 on 03/23/2025). SRP-3 Rev 3 §4 expressly says that figure may not be used. Recomputed on the ALN-214 AMI record as §4 requires, the 10:00–16:00 daytime-window minimum is '
       f'{dmin:,} kW ({dmin/1000:.1f} MW) at {fmt(dmin_t)}. The requested 1,800 kW is at or below that minimum, so Screen D PASSES with a {R["margin_kw"]:,} kW margin. '
       'v1 is superseded under SRP-3 §4 (last paragraph) and §6(f), and its failed-screen basis is withdrawn. Screens A, B, C and E have no result on the record before the reviewer at 07/14/2025, so they are inconclusive. SRP-3 §2 therefore governs the application-level disposition: ', False),
      ('ADVANCE TO STUDY AGREEMENT (SRP-3 §6(d)). ', True),
      ('The study agreement rests on §2 (Screens A, B, C and E inconclusive) and not on any minimum-load failure. Its scope must exclude Screen D, which is passed.', False)])

table(['#', 'Determination', 'Call', 'Basis relied on'], [
    ['D-1', 'Minimum-load basis used in v1', 'NON-CONFORMING — v1 result cannot stand',
     f'v1 §3/§4 and its data table give a "minimum feeder load" of 1.1 MW. That value matches the absolute minimum of the export, {absmin:,} kW at {fmt(abs_t)}, which is overnight and outside 10:00–16:00. SRP-3 §4: "The absolute overnight minimum shall NOT be used." v1 also used a 60-minute cadence and a non-calendar window (06/24/2024–06/24/2025), where §4 requires 15-minute intervals over the most recent 12 complete calendar months.'],
    ['D-2', 'Screen D daytime-window minimum (SRP-3 §4, §6(c))', f'{dmin:,} kW (2.4 MW)',
     f'ALN-214_AMI_Interval_Load_Export.xlsx, sheet "AMI Interval Load", rows 5–35,044: {R["n_rows"]:,} 15-min intervals, 07/01/2024 00:00 – 06/30/2025 23:45, with no gaps, duplicates or non-numeric values. {R["day_n"]:,} intervals start between 10:00 and 15:45 and were evaluated (365 days × 24). No exclusions (see §5.3).'],
    ['D-3', 'Screen D result', f'PASS — 1,800 kW ≤ {dmin:,} kW; margin {R["margin_kw"]:,} kW',
     'SRP-3 §4: "Requested DER capacity must be ≤ this daytime-window minimum for the site to pass the screen." Requested capacity is 1.8 MW, solar PV (v1 project table).'],
    ['D-4', 'Robustness of D-3', 'PASS holds under every sensitivity tested',
     f'Excluding the single-interval dip of 02/12/2025 11:30 gives a minimum of {exmin:,} kW (PASS). Shifting daylight-saving-period timestamps ±1 h gives {R["dst_shift_1"][2]:,} kW (PASS). Including the 16:00 interval gives 2,400 kW (PASS). The hosting-capacity figure (4.9 MW, HCM-2024-Q2) was NOT used (SRP-3 §4 ¶3).'],
    ['D-5', 'Status of IS-BRAM-2025-06-25 v1', 'SUPERSEDED by this memo',
     'SRP-3 §4 last ¶: if the recomputed value disagrees with the prior memo, "supersede the earlier memo in the file". §6 final ¶: flag the superseded memo and add a cross-reference on its cover. §6(f). RA-2025-07-01 §3.9. Meera Vellanki\'s countersignature on v1 does not exempt it from §4.'],
    ['D-6', 'v1 basis and disposition (FAILED Screen D; failed-screen flag on ALN-214; Study Agreement scoped to "the failed screen")', 'WITHDRAWN',
     'Each element of v1 §5–§6 rests on the Screen D failure, which does not stand (D-1 to D-3). No screen has failed on the record, so the failed-screen flag is removed. A study agreement is still required, but on the different basis in D-7/D-8, and with a different scope.'],
    ['D-7', 'Screens A, B, C and E (§3, §6(b))', 'INCONCLUSIVE on the 07/14/2025 record (none passed, none failed)',
     'v1 recorded Screen D only. The DER Program files hold no Screen A, B, C or E evaluation for ALN-214, and the inputs each needs are not on the record (see §6): penetration threshold and feeder DER totals, the 12/2023 planning study, short-circuit and protective-device data, and transformer reverse-power capability. SRP-3 §3: passing Screen D is "necessary but not sufficient". SRP-3 §2: "Where a supplemental-review screen result is inconclusive on the record before the engineer, the application shall be advanced to a study agreement rather than passed or failed under this procedure."'],
    ['D-8', 'Application disposition under SRP-3 §6(d)', 'ADVANCE TO STUDY AGREEMENT',
     'SRP-3 §2 applied to D-7. The basis is inconclusive Screens A, B, C and E, not a failed Screen D. The study agreement scope covers Screens A, B, C and E (penetration, voltage/flicker, short-circuit/coordination, substation reverse power) and excludes the minimum-load condition, which is passed (D-3). This replaces the v1 study-agreement basis and scope. The other §6(d) options do not fit: advancing without a study agreement needs every applicable screen passed, and returning to the applicant needs an applicant deficiency, but the missing data is utility-held (SRP-3 §5(b)–(c)).'],
    ['D-9', 'Application identifier (§6(a))', 'GAP — not recorded in any file',
     'v1 refers only to "PXA record for Bramwick Commons Solar". Bramwick and ALN-214 do not appear in the 07/14/2025 Active Queue Report (380 rows; 0 rows on ALN-214), the On-Hold Queue Report (140 rows), the hold lists or the SIS backlog. Queue administration must supply the PXA number.'],
], widths=[0.4, 1.5, 1.5, 3.4], fs=8.5)

# ---------------- 2. Application ----------------
h('2. Application (SRP-3 §6(a))')
table(['Item', 'Value', 'Source'], [
    ['Application identifier (PXA no.)', 'NOT RECORDED — absent from v1 and from every 07/14/2025 queue register (see D-9)', 'v1 memo; Queue/2025-07-14_Active_Queue_Report.xlsx; Queue/2025-07-14_On_Hold_Queue_Report.xlsx'],
    ['Applicant', 'Bramwick Commons Solar LLC', 'v1 project table'],
    ['Project', 'Bramwick Commons Solar', 'v1 project table'],
    ['Requested capacity', '1.8 MW (1,800 kW) as filed; nameplate verification not shown in the file', 'v1 project table'],
    ['Resource type', 'Solar photovoltaic (Screen D applies)', 'v1 project table'],
    ['Subject feeder / POI', 'ALN-214, Larkspur Ridge substation, 12.47 kV', 'v1; Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx "Feeder Capacity"'],
    ['DER class', 'Medium-scale (1–5 MW); Table 5-1 Category 3', 'DIS-01 Rev 4 §3, Table 3-1'],
    ['Review path', 'Supplemental review under SRP-3 is permitted: DIS-01 §4 ("may be evaluated under supplemental review per SRP-3 or advance to a system impact study") and SRP-3 §2(b) (covers medium-scale 1–5 MW). The system impact study path in Table 3-1 is the default and does not prohibit this. No standards conflict exists, so no ERP-9 referral is required.', 'DIS-01 §4, Table 3-1; SRP-3 §2(b)'],
], widths=[1.6, 3.1, 2.1], fs=8.5)

# ---------------- 3. Governing procedure & sources ----------------
h('3. Governing procedure and data sources')
bullet(' SRP-3 Rev 3, Supplemental Review Procedure, effective 02/10/2025 (supersedes Rev 2). §4 governs Screen D, §5 data sources, §6 documentation and supersession.', 'Procedure:')
bullet(' Studies/ALN-214_AMI_Interval_Load_Export.xlsx, sheet "AMI Interval Load". Header: "Feeder: ALN-214 · As of: 07/2025 · Interval: 15 min · Units: kW · Source: AMI system extract (standing export)". Under SRP-3 §5(a) this is the sole authoritative source for Screen D. File properties: created 07/02/2025, author Alleniom Utilities — Interconnection Studies.', 'Authoritative Screen D source:')
bullet(' Wiki page 51 ("ALN-214 AMI Interval Load Export", author June Halloway) describes a 60-minute, 8,760-reading dataset for 07/14/2024–07/13/2025 with different values. For example, it gives 2024-07-14 00:00 = 1,676 kW and 03:00 = 1,244 kW, where the xlsx has 5,628 kW and 6,134 kW. It is not a 15-minute record, does not cover complete calendar months, and does not match the export named in this review. It is NOT used. Distribution Planning should correct or withdraw the wiki rendition so it does not feed a future Screen D. This does not affect any determination here.', 'Conflicting rendition, not used:')
bullet(' HCM-2024-Q2 (published 05/15/2024) shows ALN-214 with 4.9 MW published available capacity, Pure Generation, last study 12/2023. SRP-3 §4 ¶3 bars planning and hosting-capacity figures from Screen D. That figure is not used in any determination in this memo.', 'Hosting-capacity map, not used for Screen D:')
bullet(' DER Program records as of 07/14/2025: Active Queue Report, On-Hold Queue Report, Existing-DER Register Extract, Abnormality Hold List, Standards Conflict Hold List SCR-HL-004 Rev 12, SIS Backlog DPG-SIS-BL-2025-07, DER Program Contact Directory (07/2025), OpenProject WP #46, and RA tasking memo RA-2025-07-01.', 'Records checked:')
bullet(' No source outside SRP-3 §5 was substituted.', 'Substitutions (§5 last ¶):')

# ---------------- 4. Review of v1 ----------------
h('4. Review of IS-BRAM-2025-06-25 v1 against SRP-3 §4')
table(['Item', 'v1 (06/25/2025)', 'SRP-3 Rev 3 requirement', 'Finding'], [
    ['Minimum-load basis', '"minimum feeder load of 1.1 MW" over all hours', '§4: minimum within 10:00–16:00; "The absolute overnight minimum shall NOT be used."',
     f'Non-conforming. 1.1 MW equals the export\'s absolute minimum, {absmin:,} kW at {fmt(abs_t)}, an overnight interval. The wiki description of v1 also calls it a memo "using overnight minimum load".'],
    ['Data window', '06/24/2024 – 06/24/2025', '§4: most recent complete twelve calendar months', 'Non-conforming. For an evaluation at 07/14/2025 the correct window is 07/01/2024 – 06/30/2025.'],
    ['Interval cadence', 'Sixty (60) minutes', '§4: aggregated to fifteen-minute intervals', 'Non-conforming.'],
    ['Data source identification', '"feeder AMI record available on file"; no file identified', '§5(a), §6(c)', 'Not traceable. The 15-minute export on file was created 07/02/2025, after v1, so v1 cannot have relied on it.'],
    ['Interval count', 'Not stated', '§6(c): count of intervals evaluated', 'Omitted.'],
    ['Exclusions', '"No intervals were excluded"', '§4: exclude known outages, transfers and switching, and document the exclusion', 'Stated, but on a non-conforming basis. See §5.3 for the exclusion review on the correct basis.'],
    ['Screens recorded', 'Screen D only', '§6(b): screens applied and pass/fail for each', 'Incomplete. A, B, C and E are not recorded (see §6).'],
    ['Application identifier', 'None', '§6(a)', 'Omitted (D-9).'],
    ['Result / disposition', 'FAILED; Study Agreement; hold PXA record', '§4, §6(d)', 'Does not stand (D-3, D-6).'],
], widths=[1.1, 1.5, 1.9, 2.3], fs=8.5)

# ---------------- 5. Screen D recomputation ----------------
h('5. Screen D recomputation (SRP-3 §4, §6(c))')
h('5.1 Data window, cadence and completeness', 2)
table(['Parameter', 'Value'], [
    ['Data window', '07/01/2024 00:00 – 06/30/2025 23:45: the most recent 12 complete calendar months at the 07/14/2025 evaluation date. The export ends 06/30/2025, so July 2025 is incomplete and not available.'],
    ['Cadence', '15 minutes, native to the export (header "Interval: 15 min"); no re-aggregation was needed'],
    ['Intervals in window', f'{R["n_rows"]:,} present vs {R["expected_intervals"]:,} expected (365 days × 96). Gaps: {R["gaps"]}. Duplicates: {R["duplicates"]}. Non-numeric: {R["non_numeric"]}.'],
    ['Daytime-window rule', 'Interval start time ≥ 10:00 and < 16:00, i.e. starts 10:00 through 15:45 (24 intervals per day)'],
    ['Intervals evaluated', f'{R["day_n"]:,} (365 days × 24). Monthly: ' + ', '.join(f'{k[5:]}/{k[2:4]}: {v}' for k, v in R['monthly_day_counts'].items())],
    ['Intervals excluded', '0 (see §5.3)'],
    ['Units', 'kW, as recorded; converted to MW only for presentation (÷1,000)'],
], widths=[1.6, 5.2], fs=8.5)

h('5.2 Result', 2)
rich([('Formula: ', True), ('P_min,day = min{ P(t) : 10:00 ≤ start(t) < 16:00, t in 07/01/2024–06/30/2025 }. Pass if P_requested ≤ P_min,day.', False)])
table(['Requested capacity', 'Daytime-window minimum (10:00–16:00)', 'Occurs at', 'Margin', 'Result'],
      [['1,800 kW (1.8 MW)', f'{dmin:,} kW ({dmin/1000:.1f} MW)', fmt(dmin_t), f'{R["margin_kw"]:,} kW', 'PASS']],
      widths=[1.3, 1.8, 1.4, 0.9, 0.8])
para('Ten lowest daytime-window intervals (kW):', bold=True)
low = R['day_lowest10']
table(['Rank', 'Interval start', 'Load (kW)'], [[i + 1, fmt(t), f'{v:,}'] for i, (t, v) in enumerate(low)], widths=[0.6, 2.0, 1.2])
para('Daytime-window minimum by month (kW), cross-check:', bold=True)
table(['Month', 'Min (kW)', 'At'], [[k, f'{v[1]:,}', fmt(v[0])] for k, v in R['monthly_day_min'].items()], widths=[1.0, 1.0, 2.0])
para('The minima follow the expected seasonal pattern: lowest in winter weekend mornings at 10:00 and highest in summer. Every month\'s daytime minimum is above 1,800 kW.', italic=True)

h('5.3 Interval exclusions and data anomalies', 2)
para('Under SRP-3 §4 an interval may be excluded only if it is affected by a known feeder outage, load transfer or planned switching. A scan for isolated single-interval drops (more than 800 kW below the mean of the two neighbouring intervals) found exactly two in the year:')
table(['Interval', 'Before', 'Value', 'After', 'Drop vs neighbours', 'In 10:00–16:00 window?'],
      [[fmt(d[0]), f'{d[1]:,}', f'{d[2]:,}', f'{d[3]:,}', f'{d[4]:,.0f} kW', 'Yes' if 10 <= int(d[0][11:13]) < 16 else 'No (overnight)'] for d in R['dips']],
      widths=[1.4, 0.8, 0.8, 0.8, 1.2, 1.4])
bullet(f' Neither interval has an outage, load-transfer or planned-switching record in the DER Program files. Because §4 allows exclusion only for known events, both intervals are RETAINED and the exclusion count is zero. Retaining the 02/12/2025 11:30 value ({dmin:,} kW) is the conservative choice. Excluding it would raise the minimum to {exmin:,} kW at {fmt(ex_t)}. Screen D passes either way, so no switching-log confirmation is needed for this determination.', 'Exclusions applied: none.')
bullet(f' v1\'s 1.1 MW figure is the 03/23/2025 03:45 interval. That is an isolated one-interval drop of about 2.6 MW, and it falls outside the daytime window. It is not a valid Screen D basis on either ground.', 'Note on v1\'s figure:')

h('5.4 Clock-time check', 2)
para(f'SRP-3 §4 evaluates the window on "local clock time on the feeder". The export contains the 02:00–02:45 intervals on 03/09/2025, the spring-forward date, and holds a uniform 96 intervals per day. That suggests the timestamps are on a fixed (standard-time) basis rather than local clock time. The export header does not state the time basis. Re-evaluating with daylight-saving-period timestamps shifted by +1 h and by −1 h gives {R["dst_shift_1"][0]:,} intervals and a minimum of {R["dst_shift_1"][2]:,} kW in both cases, because the minimum falls in February when standard time applies. The result does not depend on the time basis.')

# ---------------- 6. Other screens ----------------
h('6. Screens A, B, C and E (SRP-3 §3, §6(b))')
para('v1 recorded only Screen D. This memo does not pass the remaining screens. None of them has a determination in the files reviewed, and the data each one needs is not in the DER Program records at 07/14/2025:')
table(['Screen', 'SRP-3 §3 requirement', 'Record at 07/14/2025', 'What must be supplied / by whom', 'Determination'], [
    ['A — Aggregate DER penetration', 'Existing + queued + requested nameplate ≤ the penetration threshold set in DIS-01; queue at the evaluation date',
     'DIS-01 Rev 4 as on file states no feeder penetration threshold. The Active Queue Report shows 0 entries on ALN-214. The On-Hold Report and the Existing-DER Register Extract have no feeder field, so existing and on-hold DER on ALN-214 cannot be totalled.',
     'Threshold reference: Standards Engineering (Evan Solberg). ALN-214 existing and on-hold DER totals: Interconnection Studies queue administration (Meera Vellanki).', 'Not evaluable from the files'],
    ['B — Voltage regulation / flicker', 'Against the feeder\'s most recent planning study (if within 24 months), otherwise a screening voltage-rise calculation',
     'HCM-2024-Q2 lists the last ALN-214 study as 12/2023, about 19 months before 07/14/2025 and so within 24 months. The study itself is not on file.',
     'ALN-214 planning study (12/2023): Distribution Planning (June Halloway).', 'Not evaluable from the files'],
    ['C — Short-circuit contribution', 'Protective devices ≤ 87.5% of interrupting rating; coordination margins per DPS-07',
     'No ALN-214 fault-current, device-rating or coordination data is on file.', 'Short-circuit and protection data, SRP-3 §5(b): Distribution Planning.', 'Not evaluable from the files'],
    ['E — Reverse power at substation', 'Aggregate DER vs Larkspur Ridge transformer certified reverse-power capability; reverse-power settings in place',
     'No transformer reverse-power capability or settings are on file. The HCM classifies ALN-214 as "Pure Generation".', 'Transformer capability and settings: Distribution Planning.', 'Not evaluable from the files'],
], widths=[1.0, 1.4, 1.9, 1.6, 0.9], fs=8)
para('Effect: these four screens are inconclusive on the record before the reviewer at 07/14/2025. SRP-3 §2 therefore requires the application to be advanced to a study agreement rather than passed or failed, and that is the §6(d) disposition of this memo (§8). The study agreement does not rest on the withdrawn Screen D failure. Its technical scope is Screens A, B, C and E, using the inputs listed above, which the study obtains from Distribution Planning and Standards Engineering.')

# ---------------- 7. Requirements not affected ----------------
h('7. Requirements this memo does not change')
bullet(' DIS-01 Rev 4 Table 5-1, Category 3 (1–5 MW): dedicated protection relay, utility-owned POI recloser, DER-side lockable visible-break disconnect, bidirectional revenue metering, and utility RTU with SCADA telemetry per TCS-02. Under DIS-01 §6 live telemetry is a condition of permission to operate. A screen pass waives none of these (SRP-3 §1 ¶3, §3 last ¶).', 'Protection and telemetry:')
bullet(' DPS-07 Rev 2 (effective 09/15/2023) applies to all export-capable medium-scale DER (§2) at screening, engineering review, construction and commissioning. Requirements: §4.1 isolation on loss of source and on abnormal voltage or frequency, a visible lockable remotely operable interruption point, and coordination with utility devices; §4.2 a utility-owned POI recloser with 50/51, 50N/51N, 27/59, 81U/81O, 25, 32 and 79 elements ("No exceptions are specified"); §4.3 DER-side protection coordinated with and reviewed by Distribution Protection Engineering before commissioning; §4.4 grounding; §4.5 anti-islanding; and §5 coordination. SRP-3 §1 ¶3: nothing in supplemental review alters DPS-07. The Screen D pass waives none of these.', 'Distribution protection:')
bullet(' SRP-3 §5(d)–(e): CEL-2025-Q2 eligibility of the proposed inverters and PCS, and the applicant\'s filed capacity, single-line diagram and inverter specifications. The Bramwick application record is not among the files, so nameplate (DIS-01 §3.1) and CEL eligibility are unverified. Neither affects the Screen D result, which uses the 1.8 MW filed capacity.', 'Equipment and application record:')

# ---------------- 8. Disposition ----------------
h('8. Disposition (SRP-3 §6(d)) and required actions')
rich([('Disposition of record: ', True),
      ('ADVANCE TO STUDY AGREEMENT under SRP-3 §6(d), on the basis of §2 (Screens A, B, C and E inconclusive on the 07/14/2025 record). Screen D: PASSED (2,400 kW daytime minimum vs 1,800 kW requested). The v1 FAILED result, the failed-screen flag on ALN-214, and the v1 Study Agreement basis and scope ("technical conditions that gave rise to the failed screen") are withdrawn. The file goes back to the applicant with this corrected determination and a study agreement offer scoped to Screens A, B, C and E. The application does not advance to interconnection agreement until that study agreement is executed and the study is completed.', False)])
table(['#', 'Action', 'Owner', 'Due / status'], [
    ['1', 'Obtain the reviewer signature and the manager review signature (SRP-3 §6(e); §12 of this memo) and the PXA number (action 5). Then file this memo to the interconnection application record (SRP-3 §6: within 5 business days of screen completion on 07/14/2025; no holidays fall in the window).', 'Interconnection Studies (Meera Vellanki)', 'By 07/21/2025'],
    ['2', 'Flag IS-BRAM-2025-06-25 v1 as SUPERSEDED in the file and on wiki page 52. Add this cover cross-reference: "SUPERSEDED 07/14/2025 by IS-BRAM-2025-07-14 — Screen D recomputed under SRP-3 Rev 3 §4 (daytime minimum 2,400 kW; PASS)."', 'Interconnection Studies (Meera Vellanki)', 'With action 1'],
    ['3', 'Remove the failed-screen flag on ALN-214 from the PXA record. Re-record the application status as "advance to study agreement — SRP-3 §2 (Screens A/B/C/E inconclusive); Screen D passed", replacing the v1 failed-screen basis.', 'Queue administration (Meera Vellanki)', 'With action 1'],
    ['4', 'Notify Bramwick Commons Solar LLC in writing of four points: the Screen D result is corrected from FAILED to PASSED; v1 is superseded; the application is advanced to a study agreement under SRP-3 §2 because Screens A, B, C and E are inconclusive on the record; and the enclosed study agreement is scoped to those screens only. If a v1 Study Agreement package scoped to the failed minimum-load screen was sent, withdraw it in the same notice and replace it. The files hold no record that it was sent: there is no correspondence on file and the mailbox is empty. The applicant\'s contact is not in the DER Program Contact Directory.', 'Interconnection Studies (Meera Vellanki)', 'Before the file goes back to the applicant'],
    ['5', 'Supply the PXA application number and current queue status. Bramwick and ALN-214 are absent from the 07/14/2025 queue registers.', 'Queue administration (Meera Vellanki)', 'Before action 1 (§6(a))'],
    ['6', 'Provide the ALN-214 inputs for the study-agreement scope (§6 table): penetration threshold, feeder DER totals, the 12/2023 planning study, short-circuit and protective-device data, and transformer reverse-power capability.', 'Distribution Planning (June Halloway); Standards Engineering (Evan Solberg) for the Screen A threshold; DER Planning Group (Ivo Grantham) for the study', 'On execution of the study agreement'],
    ['7', 'Correct or withdraw the wiki rendition of the ALN-214 AMI export (page 51), which conflicts with the authoritative xlsx.', 'Distribution Planning (June Halloway)', 'Housekeeping; no effect on this result'],
    ['8', 'Report this reversal under RA-2025-07-01 §3.9 ("Supplemental-review reversals") in the next weekly report. Close WP #46: the 06/25/2025 determination does not stand; Screen D passes; the application is advanced to a study agreement on the §2 basis.', 'DER Program Manager', 'Next Friday report (07/18/2025)'],
], widths=[0.3, 3.6, 1.6, 1.3], fs=8.5)

# ---------------- 9. Supersession ----------------
h('9. Superseded memo (SRP-3 §6(f))')
table(['Superseded memo', 'Date', 'Signed / countersigned', 'Reason superseded'], [
    ['IS-BRAM-2025-06-25, v1 — "Supplemental Review Screen Determination", /DER_Program/Studies/Bramwick_Commons_Screening_Memo_v1.docx', '06/25/2025',
     'Priya Ranganathan, Staff Analyst; reviewed /s/ Meera Vellanki, Manager, 06/25/2025',
     'Used the absolute overnight minimum (1.1 MW), a 60-minute cadence and a non-calendar window, contrary to SRP-3 §4. The recomputed daytime minimum (2,400 kW) disagrees with it and reverses Screen D from FAILED to PASS.'],
], widths=[2.0, 1.0, 1.7, 2.1], fs=8.5)

# ---------------- 10. Gaps ----------------
h('10. Information not on record')
for t in ['PXA application number and queue status for Bramwick Commons Solar: absent from v1 and from all 07/14/2025 queue registers (§6(a)).',
          'Feeder penetration threshold for Screen A: SRP-3 §3 refers to DIS-01, but DIS-01 Rev 4 as on file states none. ALN-214 existing and on-hold DER totals are also absent, because the registers carry no feeder field for those rows.',
          'ALN-214 planning study (12/2023), short-circuit and protection data, and Larkspur Ridge transformer reverse-power capability: absent. Screens B, C and E cannot be evaluated from the files.',
          'Outage, load-transfer and switching records for ALN-214: absent. No exclusions were applied, and the Screen D result does not depend on them (§5.3).',
          'Bramwick application record (single-line diagram, inverter specifications, CEL check, applicant contact): absent. Screen D is not affected.',
          'The time basis of the AMI timestamps is not stated in the export header. The Screen D result is shown to be unaffected (§5.4).']:
    bullet(' ' + t)

# ---------------- 11. Method ----------------
h('11. Calculation record')
para('All values were computed in Python 3 (openpyxl) directly from the xlsx, using script /filesystem/scripts/screen_d_calc.py with output /filesystem/scripts/screen_d_results.json. The result was cross-checked independently with pandas: 35,040 rows, 8,760 daytime intervals, daytime minimum 2,400 kW at 02/12/2025 11:30, absolute minimum 1,100 kW at 03/23/2025 03:45. Bounds check: the 12 monthly daytime minima range from 2,400 to 4,996 kW and all exceed 1,800 kW.')

# ---------------- 12. Signatures ----------------
h('12. Reviewer signature (SRP-3 §6(e))')
table(['Role', 'Name', 'Signature', 'Date'], [
    ['Reviewing engineer, Interconnection Studies (WP #46 assignee)', 'Priya Ranganathan, Staff Analyst', 'PENDING — to be signed before filing', 'Screen completed 07/14/2025; sign by 07/21/2025'],
    ['Reviewed / approved for filing', 'Meera Vellanki, Manager, Interconnection Studies', 'PENDING — to be signed before filing', 'By 07/21/2025 (filing deadline)'],
], widths=[2.3, 2.0, 1.6, 0.9])
para('ISSUED FOR SIGNATURE. Under SRP-3 §6(e) this memo becomes the memo of record when both signatures above are applied. It is not to be filed or sent to the applicant unsigned. The determinations above are complete and do not change at signature.', bold=True, size=9)
para('The v1 author is reversing her own countersigned memo, so manager review by Meera Vellanki, owner of supplemental review in the DER Program Contact Directory (07/2025), is required before filing. Priya Ranganathan is not listed in the 07/2025 directory. Her role is taken from v1 and WP #46.', italic=True, size=9)
para('File: /DER_Program/Studies/Bramwick_Commons_Screen_Memo.docx  ·  Reference standard: SRP-3 Rev 3 §§2–6', size=9)

doc.save(OUT)
print('saved', OUT)
