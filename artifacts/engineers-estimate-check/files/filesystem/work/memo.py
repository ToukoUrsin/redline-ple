import math
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------- numbers ----------------
orig2 = 1276934.00
cons0 = 4856565.75
allow = 350000 + 150000
mh_depth = {'S-1':(2879.10,2872.10),'S-2':(2878.60,2870.83),'S-4':(2877.42,2868.47),'S-6':(2876.10,2865.39),
            'S-7':(2875.60,2864.31),'S-8':(2874.94,2862.86),'S-10':(2873.85,2860.36),'S-11':(2873.60,2859.57),
            'S-12':(2873.10,2858.42),'S-14':(2872.10,2856.36)}
vf = round(sum(max(0, round(r-i,2)-10) for r,i in mh_depth.values()),2)
cy = 6.40*43560/27
ramp_len = (2859.20-2851.00)/0.06
ramp_sy = ramp_len*15/9
path_sy = 293*12/9
lines = [  # item, desc, carried qty, unit, carried price, new qty, new price, sheet, basis
 ('2.35','Storm drain manhole, 48-in dia., depth ≤ 8 ft', 14,'EA',6400, 0,6400,'C-8',
  'Deleted. C-8 Storm Drain Design Note 3: "All manholes are 5-foot inside diameter" (60-in), so the 48-in item does not apply.'),
 ('2.36','Storm drain manhole, 60-in dia., depth ≤ 10 ft', 0,'EA',None, 10,8750,'C-8',
  'C-8 Structure Schedule: manholes at S-1, S-2, S-4, S-6, S-7, S-8, S-10, S-11, S-12, S-14 = 10 EA. Sched. 2.36 = $8,750.'),
 ('2.38','Storm drain manhole additional depth beyond schedule', 0,'VF',None, vf,685,'C-8',
  'Depth = rim − invert out (C-8). Depth over 10 ft: S-6 0.71, S-7 1.29, S-8 2.08, S-10 3.49, S-11 4.03, S-12 4.68, S-14 5.74 = 22.02 VF. Sched. 2.38 = $685/VF.'),
 ('2.44','Detention basin excavation, unclassified (6.4 ac-ft allocation)', 10000,'CY',9.75, round(cy,2),9.75,'C-9',
  'C-9 Storage Summary Table: 6.40 ac-ft from bottom 2,851.00 to 100-yr WSEL 2,857.91. 6.40 × 43,560 ÷ 27 = 10,325.33 CY. The estimate carried 10,000 CY.'),
]
added = [
 ('2.03','30-in RCP, Class III, basin outlet to existing shared-outfall stub', 0,'LF',None, 100,138,'C-9 (C-6)',
  'C-9 Sec. A–A′ and Outlet detail: invert 2,851.00 at headwall to 2,850.75 at existing stub (C-6), slope 0.25%. Length = 0.25 ÷ 0.0025 = 100.00 LF (already a whole foot). Sched. 2.03 = $138/LF.'),
]
def amt(q,p): return 0 if (p is None or q==0) else round(q*p)
rows=[]
for it in lines+added:
    item,desc,q0,u,p0,q1,p1,sheet,basis = it
    a0 = amt(q0,p0); a1 = amt(q1,p1)
    rows.append((item,desc,q0,u,p0,a0,q1,p1,a1,a1-a0,sheet,basis))
delta = sum(r[9] for r in rows)
new2 = orig2 + delta
cons1 = cons0 + delta
bond0 = math.ceil((cons0+allow)/1000)*1000
bond1 = math.ceil((cons1+allow)/1000)*1000
print(delta,new2,cons1,cons1+allow,bond0,bond1)
assert bond0==5357000

def money(x, cents=False):
    return ('$'+format(x,',.2f')) if cents else ('$'+format(round(x),',.0f'))
def qfmt(q):
    return format(q,',.2f') if (isinstance(q,float) and q!=int(q)) else format(int(q),',')

# ---------------- document ----------------
doc = Document()
st = doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(10.5)
sec = doc.sections[0]
sec.left_margin=sec.right_margin=Inches(0.8); sec.top_margin=sec.bottom_margin=Inches(0.7)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcol); tcPr.append(shd)

def table(headers, data, widths=None, size=8.5, bold_last=False):
    t = doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=''; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(size); shade(c,'D9E2F3')
    for k,row in enumerate(data):
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=''; r=cells[i].paragraphs[0].add_run(str(v)); r.font.size=Pt(size)
            if bold_last and k==len(data)-1: r.bold=True
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph()
    return t

def H(text): 
    p=doc.add_paragraph(); r=p.add_run(text); r.bold=True; r.font.size=Pt(12); r.font.color.rgb=RGBColor(0x1F,0x3A,0x68)
def P(text, bold=False, italic=False):
    p=doc.add_paragraph(); r=p.add_run(text); r.bold=bold; r.italic=italic; return p
def B(text):
    p=doc.add_paragraph(style='List Bullet'); p.add_run(text); return p

p=doc.add_paragraph(); r=p.add_run('SUNDIAL ENGINEERING & SURVEY'); r.bold=True; r.font.size=Pt(14)
P('4720 South Rainbow Boulevard, Suite 210 · Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874')
p=doc.add_paragraph(); r=p.add_run('MEMORANDUM'); r.bold=True; r.font.size=Pt(16)

hdr=[('TO:','Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148'),
     ('FROM:','Max Braddock, Project Manager — Sundial Engineering & Survey'),
     ('CC:','Jonathan R. Kessler, PE (Principal-in-Charge, sealing engineer); Priya Sarwal, EIT; project file 2201-03'),
     ('DATE:','10/31/2026'),
     ('RE:','Desert Sage Ranch Phase 3 (Job 2201-03, IP-26-100288 / FM-26-100290): Engineer\'s Estimate Section 2 (Storm Drain and Detention) checked against Plan Sheets C-6, C-8, C-9; corrected subtotal and revised bond figure. HOLD on release to the surety broker')]
t=doc.add_table(rows=0, cols=2)
for a,b in hdr:
    c=t.add_row().cells; c[0].text=''; rr=c[0].paragraphs[0].add_run(a); rr.bold=True; c[1].text=b
    c[0].width=Inches(0.8); c[1].width=Inches(6.1)
doc.add_paragraph('_'*95)

H('1. Bottom line')
B(f'Corrected Section 2 subtotal: {money(new2)}. The estimate carried {money(orig2)}, so the net change is +{money(delta)}.')
B(f'Revised Phase 3 bond figure: {money(bond1)}. This is the construction subtotal {money(cons1,True)} plus the Section 9 lump sums of $500,000, which gives {money(cons1+allow,True)}, rounded up to the next $1,000 per Sched. Sec. 12.02. It replaces the {money(bond0)} in the 10/10/2026 estimate (Rev. 0), the Summary tab and tracker line B-01, and the figure Priya confirmed at the 10/23 meeting.')
B('Do not send the estimate or the $5,357,000 figure to the surety broker. It should go only after Jonathan Kessler, PE issues the estimate as Revision 1 with these Section 2 corrections and re-seals it. The Rev. 0 seal and certification say the quantities were taken from the plans. As shown below, that is not true for Section 2.')
B('Seven items in Section 2 show work on the plans that has no matching Section 2 item in the Uniform Unit Cost Schedule. These are flagged in Part 5. Only one of them is already in the estimate (the curb inlets, item 2.30), and its carried amount stays in the subtotal as instructed. The other flagged items have no amount in the estimate, so nothing is carried for them. A priced, approved alternate item (Sched. 12.04) is needed before any of these can be bonded at a confirmed value.')

H('2. Basis of the check')
B('Estimate: Cost Estimates/DSR_Ph3_Engineers_Estimate.xlsx, sheet "Estimate", rows 20–33 (Section 2). Rev. 0, dated 10/10/2026. The formulas were recalculated: Section 2 = $1,276,934.00; construction subtotal (Secs. 1–8) = $4,856,565.75; plus $500,000 = $5,356,565.75, rounded up to $5,357,000.')
B('Plans: Design-Drafting/Phase 3/DSR_Ph3_Improvement_Plans_C1-C9.pdf, first submittal of 08/21/2026. The revision block is blank and the seal is unsigned. The sheets used are C-6 (detention basin plan), C-8 (Line A storm drain plan/profile and Structure Schedule, S-1 to S-14) and C-9 (basin storage table, sections, outlet, spillway and access ramp details).')
B('Pipe reaches: Reports-Studies/DSR_Ph3_StormDrain_HGL.xlsx, "Pipe Schedule" tab, reaches R1–R14.')
B('Pricing: Cost Estimates/CC_Unit_Cost_Schedule.pdf. Clark County Uniform Unit Cost Schedule, effective 01/01/2026, Section 2 (items 2.01–2.47), plus Addendum No. 1. Line extensions are taken to the dollar and the bond is rounded up to the next $1,000 (Sched. 12.02).')
B('Rules applied as instructed:')
B('- Prices come from the published schedule.')
B('- Where the schedule says "Actual", the amount already carried stands.')
B('- An item is flagged only where the schedule has nothing matching what the plans show. The amount already carried for a flagged item stays in the subtotal.')
B('- Where the plans give no dimension or stationing for an item already in the estimate, the quantity already carried stands.')
B('- Pipe lengths are rounded up to the next whole foot.')
B('- Other quantities are used as measured; no rounding rule applies to them.')

H('3. Line-by-line changes to Section 2 (quantity or unit price)')
P('Changes to existing items, and items the plans show that are missing from the estimate and have a schedule match (marked "ADD"). "Carried" means the 10/10/2026 Rev. 0 estimate.', italic=True)
hd=['Item','Description','Carried qty × price = amount','Corrected qty × price = amount','Change','Sheet','Basis / computation']
data=[]
for (item,desc,q0,u,p0,a0,q1,p1,a1,d,sheet,basis) in rows:
    car = '— (not in estimate)' if a0==0 else f'{qfmt(q0)} {u} × {money(p0,True)} = {money(a0)}'
    if item=='2.35': cor='0 EA (item deleted)'
    else: cor=f'{qfmt(q1)} {u} × {money(p1,True)} = {money(a1)}'
    lbl = item if a0!=0 or item in('2.36','2.38') else item+' ADD'
    if item in ('2.36','2.38'): lbl=item+' (new line)'
    data.append((lbl,desc,car,cor,('+' if d>=0 else '−')+money(abs(d)),sheet,basis))
data.append(('','NET CHANGE TO SECTION 2','','','+'+money(delta),'',''))
table(hd,data,widths=[0.55,1.25,1.15,1.2,0.65,0.55,2.0],size=7.5,bold_last=True)
P('The basin access ramp and maintenance path on C-9 are 6-in aggregate base only. The only Section 2 item for them is 2.47 (4-in AC over 6-in AB), which does not match. They are flagged (F-6, F-7) rather than priced from another section, because the check stays within Section 2. Pricing them at Sched. 3.05 (6-in AB, $9.25/SY) would add about $5,721 (227.78 SY + 390.67 SY). That would need PM approval as a cross-section item and is not included.', italic=True)

H('4. Reconciliation: Section 2 item by item')
rec=[
 ('2.04','36-in RCP, S-1 to S-5','870 LF × $172 = $149,640','No change','C-8 stations 0+00.00 to 8+69.58; HGL R1–R4 = 869.58 LF, rounded up to 870 LF. Price matches Sched. 2.04.'),
 ('2.06','48-in RCP, S-5 to S-8','687 LF × $258 = $177,246','No change','C-8 stations 8+69.58 to 15+56.09; HGL R5–R7 = 686.51 LF, rounded up to 687 LF. Price matches Sched. 2.06.'),
 ('2.08','60-in RCP, S-8 to S-14 + Line B','1,334 LF × $372 = $496,248','No change','C-8 Line A 1,093.56 LF (HGL R8–R13) + Line B 240 LF (HGL R14) = 1,333.56 LF, rounded up to 1,334 LF. Price matches Sched. 2.08. Note: the 240 LF comes only from the HGL workbook ("scaled from C-6"). C-6 gives no Line B length or stationing; see Part 7.'),
 ('2.30','Catch basin, Type A, ≤ 6 ft','12 EA × $4,850 = $58,200','FLAGGED; carried amount stands','See Part 5, item F-1.'),
 ('2.34','Drop inlet, area drain','2 EA × $3,900 = $7,800','No change','No area-drain count or location on C-6/C-8/C-9. Carried quantity stands.'),
 ('2.35 / 2.36 / 2.38','Storm drain manholes','14 EA × $6,400 = $89,600','10 EA × $8,750 + 22.02 VF × $685 = $102,584','C-8: the manholes are 60-in, 10 structures. Changed; see Part 3.'),
 ('2.39','Junction structure, CIP','60 CY × $1,150 = $69,000','No change','No cast-in-place junction structure is dimensioned on C-6/C-8/C-9. Carried quantity stands.'),
 ('2.40','Headwall, up to 48-in','2 EA × $5,400 = $10,800','No change (open question)','No headwall is dimensioned or scheduled as a separate item. The 4′ × 4′ outlet headwall on C-9 is part of the outlet structure (2.45), and S-1 is scheduled on C-8 as a "5′ dia. manhole (headwall / cleanout)". The plans give no dimension, so the carried quantity stands. If a headwall is required where the 60-in Line B pipe enters the basin (S-15), it would be Sched. 2.41 (54–72 in, $8,200), not 2.40. S-15 has no type shown anywhere in the plans; see Part 7.'),
 ('2.42','Riprap, D50 12-in on fabric','500 SY × $86 = $43,000','No change','C-6 calls for riprap at the outfall pipe invert and the spillway discharge per SD-402, but gives no dimensions. Carried quantity stands. The C-9 spillway apron is grouted riprap; see F-2.'),
 ('2.44','Detention basin excavation','10,000 CY × $9.75 = $97,500','10,325.33 CY × $9.75 = $100,672','C-9 storage table, 6.40 ac-ft. Changed; see Part 3.'),
 ('2.45','Detention basin outlet structure','1 LS × $28,000','No change','Sched. 2.45 is "Actual, ≥ $18,000". The amount already carried stands. It includes the C-9 4′ × 4′ RC headwall, orifice plate and trash rack.'),
 ('2.46','Detention basin fencing, 6-ft chain link','1,400 LF × $34 = $47,600','No change (noted)','No perimeter fence appears on C-6 or C-9. The only fence-type item shown is the 12-ft chain-link vehicle gate. With no plan dimension, the carried quantity stands. For reference, the top-of-berm perimeter is about 2 × (293 + 195) = 976 LF. The fence should be added to C-6/C-9, or Callaway should confirm that it is to be bonded.'),
 ('2.99','Field connections to Ph. 2 outfall, allowance','1 LS × $2,300','No change','Allowance; no quantity on the plans. This covers the tie-in to the existing 30-in shared-outfall stub (C-6) and the Phase 2 stub at Sta. 3+60 Chuckwalla Way (C-8 note).'),
 ('2.03 ADD','30-in RCP outlet pipe','not in estimate','100 LF × $138 = $13,800','Missing from the estimate. Added; see Part 3.'),
 ('— (flag)','Spillway apron, grouted riprap D50 12-in; ACB weir surface; 12-ft chain-link vehicle gate; topsoil/hydroseed on basin side slopes; basin access ramp and maintenance path (6-in AB)','not in estimate','FLAGGED: no schedule match, $0 carried','See Part 5, items F-2 to F-7.'),
]
table(['Item','Description','Carried','Corrected / status','Plan reference and finding'],rec,widths=[0.65,1.3,1.35,1.35,2.75],size=7.5)

H('5. Flagged items: the schedule has nothing matching what the plans show')
fl=[
 ('F-1','2.30 Catch basin, Type A (12 EA, $58,200 carried)','C-8 Design Note 4: "Curb inlets are Type G with 8-foot opening per Clark County Standard Drawing SD-305." The schedule lists only Type A curb inlet (2.30), Type B grated (2.32) and combination inlet (2.33). There is no Type G or 8-ft-opening inlet. Count note: the C-8 Structure Schedule shows 9 curb inlets on Line A (S-2, S-3, S-4, S-5, S-6, S-8, S-9, S-12, S-13). The grading sheets C-4, C-5 and C-7 also refer to inlets SD-INL-4, SD-INL-6 and SD-INL-13 "on Sheet C-8", but none of them is stationed or scheduled on C-8, whose structure schedule lists only S-1 to S-14. The 12 EA carried cannot be confirmed from the plans. Depth also matters: the inlet structures on Line A run 7.77 to 15.31 ft rim-to-invert, which is beyond the 6 ft in item 2.30.','$58,200 carried, stays in the subtotal'),
 ('F-2','Emergency spillway apron, grouted riprap D50 = 12 in, 15′ × 20′ (33.33 SY)','C-9 Spillway detail. Sched. 2.42 is loose riprap D50 12-in on fabric, and 2.43 is grouted riprap D50 18-in only. There is no grouted D50 12-in item.','Not in estimate; $0 carried'),
 ('F-3','Spillway weir surface, 12″ × 18″ articulated concrete block over geotextile, 20′ × 6′ (13.33 SY)','C-9 Spillway detail. The schedule has no articulated concrete block item.','Not in estimate; $0 carried'),
 ('F-4','Basin vehicle gate, 12-ft chain-link swing gate with privacy slats','C-9 Access Ramp detail. Sched. 10.06 is a tubular-steel 12-ft vehicular gate, which is a different construction. There is no chain-link gate item.','Not in estimate; $0 carried'),
 ('F-5','12-in topsoil / hydroseed on basin side slopes','C-9 Sec. B–B′. The schedule has no topsoil or hydroseed item.','Not in estimate; $0 carried'),
 ('F-6','Basin maintenance access ramp, 15 ft wide, 6% grade, 6-in aggregate base: 8.20 ÷ 0.06 = 136.67 ft; 15 × 136.67 ÷ 9 = 227.78 SY','C-9 Access Ramp detail (C-6 shows the ramp from Desert Sage Pkwy.). Sched. 2.47 is 4-in AC over 6-in AB. The plans show AB only, so 2.47 does not match.','Not in estimate; $0 carried'),
 ('F-7','Basin perimeter maintenance path, 12 ft wide, 6-in AB, top of north berm, approx. 293 ft: 293 × 12 ÷ 9 = 390.67 SY','C-9 Sec. B–B′; length from C-6 (approx. 293 ft). There is no Section 2 path or aggregate-base item.','Not in estimate; $0 carried'),
]
table(['Flag','Item','What the plans show and why there is no schedule match','Amount in subtotal'],fl,widths=[0.4,1.6,3.6,1.3],size=7.5)
P('To close F-1 to F-7, Sundial must get project-specific pricing under the Schedule preface (three subcontractor quotes or an executed contract, dated within 90 days) and County approval as "A"-suffix alternate items under Sched. 12.04. For F-1, the alternative is a plan revision to a scheduled inlet type. Until that is done, the bond does not include a confirmed value for F-2 to F-7, and F-1 is carried at the Type A price as instructed.')

H('6. Corrected Section 2 subtotal and revised bond figure')
calc=[
 ('Section 2 subtotal as carried (Estimate F33, Rev. 0)', money(orig2,True)),
 ('Net change (Part 3)', '+'+money(delta,True)),
 ('Corrected Section 2 subtotal', money(new2,True)),
 ('Sections 1, 3–8 (unchanged; outside the scope of this check)', money(cons0-orig2,True)),
 ('Corrected construction subtotal, Sections 1–8', money(cons1,True)),
 ('Section 9 agreed lump sums (11.01 $350,000 + 11.03 $150,000)', money(allow,True)),
 ('Total before rounding', money(cons1+allow,True)),
 ('REVISED BOND FIGURE, rounded up to next $1,000 (Sched. 12.02)', money(bond1)),
 ('Previous figure (Rev. 0), superseded', money(bond0)),
 ('Increase', '+'+money(bond1-bond0)),
]
table(['Step','Amount'],calc,widths=[4.9,2.0],size=9)
P('Condition outside Section 2: the revised figure keeps the Section 9 lump sums exactly as carried. Under Addendum No. 1, Secs. 11.05–11.07, those lump sums are valid only if the Department has agreed them in advance and item 11.02 is covered by executed professional services agreements. No such agreement or PSA is in the project files. If the default percentages applied instead (5% + 8% + 10% = 23% of the construction subtotal), the bond would be much higher. Callaway needs to supply the Department\'s written agreement to the lump sums and the executed PSAs before the bond is posted. This memo does not change Section 9.')

H('7. Gaps and open items (nothing here changes the subtotal)')
B('Structure S-15 (basin inflow, end of Line B): C-8 says it is "shown on Sheet C-6", but C-6 shows no type, rim or detail for it. Its type and whether it needs a headwall (Sched. 2.41) or a manhole cannot be determined from the plans. Owner: drainage lead (MRO/Priya).')
B('Line B length: the 240 LF is recorded only in the HGL workbook (R14). C-6 gives no length or stationing. C-6 should be dimensioned so the 2.08 quantity can be traced to the plans.')
B('Basin excavation: the 6.40 ac-ft basis is storage volume. C-6/C-9 do not show existing ground, so the true cut quantity, including the volume up to the 2,859.20 berm (8.02 ac-ft, about 12,941 CY), cannot be determined from the plans.')
B('Open County first-review comments of 10/09/2026 that can change Section 2 quantities:')
B('- G-3: basin summary block.')
B('- G-4: spillway freeboard and apron sizing.')
B('- G-5: HGL/EGL, and cover at Sta. 4+80 of about 2.6 ft against a 3.0 ft minimum. C-8 claims 4.0 ft minimum.')
B('- G-6: inlet capacity and a possible revision to the inlet layout.')
B('- G-7: Phase 2 stub tie-in, removal of the temporary end structure, and pavement restoration.')
B('These comments are open or in progress in the Resubmittal Tracker. The Transmittal Clearance Log marks storm drain as "CLEARED", which is wrong. Section 2 should be re-checked against the resubmittal sheets. County comment A-6 requires the current itemized estimate to be included with the resubmittal (outside date 11/30/2026).')
B('QA/QC: DSR_Ph3_QAQC_Checklist rows 24–25 mark "Catch basin Type A/Type B, Detail 1/C-9 and 2/C-9" as "present and correctly keyed". C-9 has no such details, and C-8 specifies Type G inlets. The sign-off needs to be corrected by the checker.')
B('Design consistency items for the drainage lead. These do not affect the estimate:')
B('- Spillway freeboard is given as 0.71′ (C-9 detail) and 0.60′ (C-9 notes). The arithmetic is 2,858.50 − 2,857.91 = 0.59′.')
B('- C-8 and the HGL state a "uniform 0.594%" trunk slope. The C-8 inverts give reach slopes of 0.43–0.52%.')

H('8. Required actions')
act=[
 ('1','Issue the estimate as Rev. 1 with the Section 2 changes above; update Summary B21 and tracker B-01 to $5,387,000; re-seal','Sundial (M. Braddock / J. Kessler, PE)','Before any release to the surety broker'),
 ('2','Hold the $5,357,000 figure and the Rev. 0 estimate. Neither goes to the surety broker.','Callaway (G. Nokes)','Immediately'),
 ('3','Get pricing for F-1 to F-7 (for F-6/F-7, Sched. 3.05 at $9.25/SY if the PM approves a cross-section item) and submit it as Sched. 12.04 alternates, or revise the plans to scheduled items','Sundial drainage lead','With the resubmittal'),
 ('4','Provide the 11.05 lump-sum agreement and the 11.06 PSAs supporting Section 9','Callaway','Before bond posting'),
 ('5','Confirm whether basin fencing (2.46) is required and add a callout on C-6/C-9; define S-15; dimension Line B on C-6','Sundial drainage lead / Callaway','With the resubmittal'),
 ('6','Re-check Section 2 against the resubmittal sheets after G-3 to G-7 are resolved; submit the estimate with the resubmittal (A-6)','Sundial','By 11/30/2026'),
]
table(['#','Action','Owner','When'],act,widths=[0.3,3.9,1.6,1.1],size=8)

doc.add_paragraph()
P('Prepared for signature:')
doc.add_paragraph('\n\n______________________________________')
P('Max Braddock, Project Manager', bold=True)
P('Sundial Engineering & Survey · mbraddock@sundialensv.com · (702) 555-0144')
P('Date: 10/31/2026')
P('Attachment basis: calculations kept in project working file (work/memo.py, work/calc.py).', italic=True)

doc.save('/filesystem/Correspondence/Client/Memo_to_Callaway_2026-10-31.docx')
