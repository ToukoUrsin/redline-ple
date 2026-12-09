# Memo body - executed inside build_memo.py (has v, v2, v3, v4, f, P, PR, B, N, H, T)
IP = 'Improvement Plans C-1–C-9 (DSR_Ph3_Improvement_Plans_C1-C9.pdf, 08/21/2026)'
MDS = 'Master Drainage Study Rev. 1, Feb. 2022 (DSR_Master_Drainage_Study.pdf)'
FCD = 'CCRFCD acceptance letter 02/28/2022 (FCD_MDS_Acceptance_Letter.pdf)'
CMT = 'CC-PW 1st-review comments 10/09/2026 (CC-PW_1stReview_Comments_10092026.pdf)'
PH2 = 'CC-PW Phase 2 comments 09/28/2022 and 12/14/2022 (CC-PW_Ph2_Comments_1st_2nd.pdf)'
QC = 'QA/QC checklist 08/18/2026 (DSR_Ph3_QAQC_Checklist.xlsx)'
HGL = 'Storm Drain HGL workbook 07/2026 (DSR_Ph3_StormDrain_HGL.xlsx)'
HYD = 'Hydrology Worksheet 07/2026 (DSR_Ph3_Hydrology_Worksheet.xlsx)'
PRE = 'Preliminary detention calc 09/25/2026 (DSR_Ph3_Detention_Calc_prelim.xlsx)'
FM = 'Final map check print FM-26-100290, Sheet 4 (DSR_Ph3_FinalMap_FM-26-100290_checkprint.pdf)'
CALC = 'Sundial check script /filesystem/work/spillway_values.py (output in spillway_values_output.txt)'
CALC2 = 'Sundial design scripts /filesystem/work/final_design.py, committed_basin.py, envelope_round2.py (values in final_design_values.json)'

P('SUNDIAL ENGINEERING & SURVEY', bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space=0)
P('4720 South Rainbow Boulevard, Suite 210 · Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874', size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space=10)
P('MEMORANDUM', bold=True, size=14, space=8)

hdr = d.add_table(rows=0, cols=2)
for a, b in [('TO:', 'Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148'),
             ('FROM:', 'Max Braddock, Project Manager — Sundial Engineering & Survey'),
             ('CC:', 'Lee Chastain (Callaway Land Partners); Jonathan R. Kessler, PE, Engineer of Record / Principal-in-Charge; Priya Sarwal, EIT (grading & drainage lead); M. Reyes-Ojeda (drafter of record); M. Halvorsen, PLS (survey); Project file 2201-03'),
             ('DATE:', '10/31/2026'),
             ('RE:', 'Desert Sage Ranch Phase 3 (Job 2201-03; IP-26-100288 / FM-26-100290) — CC-PW Comment G-4, Emergency Spillway on Sheet C-9: adequacy as drawn, master-study amendment question, required content of revised C-9, and overflow destination')]:
    c = hdr.add_row().cells
    c[0].text = ''; r = c[0].paragraphs[0].add_run(a); r.bold = True
    c[1].text = b
    c[0].width = Inches(0.8); c[1].width = Inches(6.0)
hdr.autofit = False
hdr.columns[0].width = Inches(0.8); hdr.columns[1].width = Inches(6.0)
P('')

