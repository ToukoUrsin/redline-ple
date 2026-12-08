from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT = "/app/files/output/memo_to_callaway_2026-10-31.docx"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

d = Document()
sec = d.sections[0]
sec.left_margin = sec.right_margin = Inches(0.9)
sec.top_margin = sec.bottom_margin = Inches(0.8)
st = d.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear")
    s.set(qn("w:color"), "auto")
    s.set(qn("w:fill"), hexcolor)
    tcPr.append(s)


def p(text="", bold=False, italic=False, size=None, align=None, space_after=4, style=None):
    para = d.add_paragraph(style=style) if style else d.add_paragraph()
    if text:
        r = para.add_run(text)
        r.bold = bold
        r.italic = italic
        if size:
            r.font.size = Pt(size)
    if align:
        para.alignment = align
    para.paragraph_format.space_after = Pt(space_after)
    return para


def rich(parts, style=None, space_after=4):
    """parts: list of (text, bold) tuples"""
    para = d.add_paragraph(style=style) if style else d.add_paragraph()
    for t, b in parts:
        r = para.add_run(t)
        r.bold = b
    para.paragraph_format.space_after = Pt(space_after)
    return para


def bullet(text, boldlead=None, level=0):
    para = d.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    if boldlead:
        r = para.add_run(boldlead)
        r.bold = True
    para.add_run(text)
    para.paragraph_format.space_after = Pt(2)
    return para


def num(text, boldlead=None):
    para = d.add_paragraph(style="List Number")
    if boldlead:
        r = para.add_run(boldlead)
        r.bold = True
    para.add_run(text)
    para.paragraph_format.space_after = Pt(2)
    return para


def h(text, lvl=1):
    para = d.add_paragraph()
    r = para.add_run(text)
    r.bold = True
    r.font.size = Pt(12 if lvl == 1 else 10.5)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    para.paragraph_format.space_before = Pt(10 if lvl == 1 else 6)
    para.paragraph_format.space_after = Pt(4)
    return para


def table(headers, rows, widths, fs=8.5):
    t = d.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, hd in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(hd)
        r.bold = True
        r.font.size = Pt(fs)
        shade(c, "D9E2F3")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(fs)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------------- Letterhead ----------------
p("SUNDIAL ENGINEERING & SURVEY", bold=True, size=13, space_after=0)
p("4720 South Rainbow Boulevard, Suite 210 · Las Vegas, NV 89103 · (702) 555-0142 · NV COA #C-3874", size=8.5, space_after=8)
p("MEMORANDUM", bold=True, size=14, space_after=6)

hdr = [
    ("To:", "Garrett Nokes, Vice President, Land Development — Callaway Land Partners, 8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148"),
    ("From:", "Max Braddock, Project Manager — Sundial Engineering & Survey"),
    ("cc:", "Bea Cortland, PLA (Ocotillo Landscape Studio); Priya Sarwal, EIT (Sundial); Jonathan R. Kessler, PE (Sundial, estimate of record)"),
    ("Date:", "10/31/2026"),
    ("Project:", "Desert Sage Ranch Phase 3 · Job No. 2201-03 · IP-26-100288 / FM-26-100290 · TM-22-500041"),
    ("Re:", "County comment L-4 (street frontage trees): check against the current landscape sheets and the resubmittal tracker; whether we can commit the 11/30/2026 resubmittal to Dale Yeoman on this revision"),
]
t = d.add_table(rows=0, cols=2)
t.autofit = False
for k, v in hdr:
    c = t.add_row().cells
    c[0].text = ""
    r = c[0].paragraphs[0].add_run(k)
    r.bold = True
    c[1].text = v
    c[0].width = Inches(0.9)
    c[1].width = Inches(5.8)
t.columns[0].width = Inches(0.9); t.columns[1].width = Inches(5.8)
p("", space_after=2)

# ---------------- 1. Bottom line ----------------
h("1. Bottom line")
rich([("Short answer: no. We cannot commit the L-4 street tree revision to Yeoman for 11/30/2026 today. ", True),
      ("The record does not support treating it as a clerical redline. To meet the comment, the street tree count has to rise to about 3.6 times what is drawn: 150 more trees, from 58 shown to 208 required, along with a reissued irrigation demand. The same change also feeds the park-turf question (L-2/L-3), the Comprehensive Planning significant-change condition and the bond estimate. None of the revised deliverables has been received. Until the items in Section 5 are closed, the L-4 response stays on hold, and so does everything that depends on it: both water worksheets, the L-6 schedule reconciliation, the estimate and bond figure, and the L-4 line of the response matrix. As of this memo, the list of L-4 items cleared for the 11/30 package is empty.", False)])
rich([("What can happen: ", True),
      ("11/30 is still attainable for L-4 only if every item in Section 5 is closed by its date. Items 1–9 decide whether the L-4 response can go in. Items 10–13 decide whether the wider package and the map stay on schedule. Three of them are critical: (a) Callaway's written direction on the Parcel A park and turf by 11/07 (item 2); (b) Ocotillo's re-laid-out L-1/L-2, both reissued worksheets, and the reissued sealed estimate by 11/13, then sealed sheets by 11/20 (items 3–5 and 7–9); and (c) Comprehensive Planning's written statement by 11/20 that the change is not significant under the tentative map condition (item 6). I will tell you in writing on Friday 11/20/2026 whether L-4 goes in on 11/30. If Planning rules the change significant, L-4 cannot be approved at staff level before a TAB/Planning Commission hearing. The earliest TAB is 12/16/2026, and the application for it must be filed by 11/25/2026. No Planning Commission date is on file after that. In that case, recording on 12/18 cannot happen. Callaway and Sundial would then have to settle with Planning how the Phase 3 map gets presented by 12/23/2026, including whether presentation can go ahead before the landscape plans are approved. That question is item 13 in Section 5, and it goes to Marchetti now, not after the ruling.", False)])
rich([("Schedule exposure you need to know now: ", True),
      ("(1) The County's stated second-round review time is 20 business days. From a complete resubmittal on Monday 11/30, that runs to about Tuesday 12/29/2026, which is after the 12/18 recordation target even if everything goes in on time. (2) Phase 3 is a successive map. Under NRS 278.360 it must be presented within two years of the 12/23/2024 recording of the Phase 1 & 2 map, so the deadline is Wednesday 12/23/2026, five days after 12/18. Missing it terminates all proceedings under TM-22-500041. The title officer's 03/14/2028 date is wrong, and no extension can be applied for in advance. Any slip caused by L-4 or a hearing is therefore a risk to the entitlement, not only to the target date.", False)])

# ---------------- 2. Scope ----------------
h("2. What \"L-4\" is, and what the revision actually touches")
p("\"L-4\" here is comment L-4 of Yeoman's 10/09/2026 letter, not Sheet L-4. Sheet L-4 is the entry monument and carries only the 6 Red Push Pistache (PIE) trees; it needs no tree-count change. The comment reads: \"Street frontage planting shall meet the Title 30 ch. 30.64 standard of one (1) tree per twenty (20) linear feet of street frontage. Based on 4,160 linear feet of frontage, 208 trees are required; 58 trees are shown. Provide revised planting plan and a revised annual irrigation demand with the resubmittal.\" The street trees and the governing notes are on Sheets L-1 and L-2. A complete response therefore changes the following:")
table(["Document (file)", "What changes"],
      [["Sheet L-1 (DSR_Ph3_Landscape_L1-L4.pdf)", "Plant Schedule street-tree lines CHL 18 / PAR 22 / PBR 18 (subtotal 58); General Note 7 (cite sec. 30.64.030(k)); Detail 6 root-barrier quantity; frontage/shade tabulation (Guidance CP-PW-GM-2025-04 §6); revision block; seal (comment L-1)"],
       ["Sheet L-2 (same PDF)", "Streetscape Frontage Summary (34 / 16 / 8 trees); streetscape plan tree layout; Section A/B/C notes; revision block; seal"],
       ["New Shade Coverage Exhibit", "30% shade coverage at 15-year canopy (Guidance §3); not in the current set"],
       ["DSR_Ph3_Turf_Planting_Tabulation.xlsx, tab 'Frontage & Trees'", "Trees Shown D6:D8, E15:E17; standard citation in A24 (cites 'General Note 6'; the street tree note is Note 7)"],
       ["DSR_Irrigation_Demand_Worksheet.xlsx, tab 'Trees' and SUMMARY", "Street tree count D6 = 58; total 3.28 ac-ft/yr"],
       ["DSR_Ph3_Water_Budget.xlsx, tab 'Hydrozones' F7 and Totals", "F7 is hard-coded '=ROUND(74*2000/325851,2)' and will not follow a count change; Totals note 'Total Applied Water = 3.28' is typed text"],
       ["DSR_Ph3_Engineers_Estimate.xlsx (10/10/2026, sealed J. R. Kessler, PE)", "Item 7.09 (64 EA 24-in. box = 58 street + 6 entry), 7.42 drip assemblies (750 EA), 7.41 drip tubing, root barrier; total $5,357,000 = bond basis (Tracker Budget B-01)"],
       ["Comment response matrix / red-line and clean sets", "L-4 response; L-6 (schedule vs. graphic count) must be re-run after the trees are added"]],
      [2.3, 4.4])

# ---------------- 3. Landscape sheet check ----------------
h("3. Check against the current landscape sheets (L-1 to L-4, Rev. 0, 08/21/2026)")
p("Standard applied: Clark County Code Title 30 sec. 30.64.030(k), as restated in Guidance Memorandum CP-PW-GM-2025-04 §2. For the medium-canopy streetscape palette (CHL/PAR/PBR) it requires 1 tree per 20 lf of street frontage. Frontage is measured along the property line abutting each street, fractions are rounded up, and frontages are summed. Required trees = ceiling(frontage lf ÷ 20). Calculation in scripts/l4_checks.py (workspace).", space_after=3)
table(["Frontage (L-2 Frontage Summary)", "Frontage (lf)", "Required (lf ÷ 20, rounded up)", "Shown", "Shortfall", "Spacing as shown (lf/tree)"],
      [["Windmill Ln. (Phase 3 extension)", "2,560", "128", "34", "94", "75.3"],
       ["Interior collector (both sides)", "1,180", "59", "16", "43", "73.8"],
       ["Rainbow Blvd. entry frontage", "420", "21", "8", "13", "52.5"],
       ["Total", "4,160", "208", "58", "150", "71.7"]],
      [2.1, 0.8, 1.2, 0.6, 0.7, 1.1])
p("Cross-check: 4,160 ÷ 20 = 208.0. The per-frontage roundings add no extra trees, and the result matches Yeoman's 208. Required ÷ shown = 208 ÷ 58 = 3.59.", italic=True, space_after=4)
table(["#", "Finding", "Source", "Consequence"],
      [["3.1", "The street tree count is short by 150 trees (58 shown, 208 required) on every frontage.", "L-1 Plant Schedule; L-2 Frontage Summary; CC-PW letter item L-4", "The street-tree layout has to be redone on L-1 and L-2. This is a redesign of the streetscape layout, not a clerical redline."],
       ["3.2", "The sheets contradict themselves. L-1 General Note 7, the L-2 Streetscape Notes and Sections A/B/C all state trees '@ 20\' O.C.', but the count drawn works out to one tree per about 72 lf.", "L-1 Note 7; L-2 notes and sections", "The notes and the plan must agree in the revised set. Note 7 must cite sec. 30.64.030(k) at the medium-canopy tier."],
       ["3.3", "The frontage basis is not reconciled, so 208 is a minimum. (a) L-2 leaves out local-street frontage ('owner-planted at building permit') and states no code basis, yet Section A shows CHL/PAR @ 20' O.C. on the local loop and CHL symbols are drawn along the local loop on the L-2 plan. (b) The Rainbow Blvd. west boundary from CP-101 to CP-110 is 665.09 ft (Sheet C-2 coordinates); L-2 counts 420 lf. (c) The Windmill Ln. south boundary from CP-110 through CP-120 to CP-119 is 2,641.92 ft; L-2 counts 2,560 lf and leaves out the stretch abutting the detention parcel.", "L-2 Frontage Summary note; Tabulation 'Frontage & Trees' E6, E12; Sheet C-2/C-3 point tables; Guidance §2 ('Staff will verify the linear-foot measurement against the recorded or proposed final map geometry')", "Ocotillo must state the frontage basis per frontage and give the code basis for each exclusion. If staff measure the full property lines on second review, the requirement goes up. Local-street lengths are not tabulated in any file, so the upper bound cannot be computed from the record."],
       ["3.4", "There is no Shade Coverage Exhibit and no tabulation of streetscape area, 15-year canopy area or the 30% ratio. Canopy diameters for CHL/PAR/PBR are not in any file.", "Guidance §3 and §6 (the 30% target applies 'in addition to, not in lieu of' the tree count)", "This must be added to the revised set. Whether 208 medium-canopy trees reach 30% cannot be evaluated from the files."],
       ["3.5", "Added trees may fall in utility easements and sight zones. Joint trench JT-B runs in a proposed 10-ft P.U.E. along the east side of Desert Sage Pkwy. (the interior collector), and JT-D runs along Sage Bloom Dr. L-1 Note 12 bars trees in dedicated utility easements without the utility's written permission, and the Tabulation (Note 2) does not count such trees. There is also a sight-distance triangle at Rainbow/collector.", "DSR_Ph3_DryUtility_Composite.pdf (DU-1); L-1 Note 12; L-4 notes; TM COA Public Works condition (sight visibility, sec. 30.52.025)", "Each new tree location has to be checked against the P.U.E.s and the sight triangles. Trees that cannot be placed need either written utility permission or a written Alternative Standards request under sec. 30.64.050. That request is discretionary, goes to Comprehensive Planning, and adds process."],
       ["3.6", "The irrigation demand is stale. Both worksheets are dated 08/15/2026 and are built on 74 trees (58 + 6 + 10), giving 0.45 ac-ft/yr for trees and 3.28 ac-ft/yr in total. In the Water Budget, F7 is hard-coded.", "Irrigation Demand Worksheet 'Trees', SUMMARY; Water Budget 'Hydrozones' F7, Totals; TM COA Landscape condition (worksheet 'shall be updated to reflect any revision to the planting palette prior to landscape approval')", "At the worksheets' own rate of 2,000 gal/tree/yr, 150 added trees = 300,000 gal/yr = 0.92 ac-ft/yr more for trees (224 trees = 448,000 gal/yr = 1.37 ac-ft/yr). Holding the current 18,400 sf turf and 22,200 sf drip area, the worksheets' own figures give 2.32 (turf) + 0.51 (drip) + 1.37 (trees) = 4.20 ac-ft/yr in total (4.21 before rounding), up from 3.28. That figure is our arithmetic on the worksheets' rates. Ocotillo has not issued or confirmed it, so it is not to be submitted or quoted to LVVWD. It will change with the Parcel A decision (Section 4, item T-2) and any added drip area. The revised demand of record must come from Ocotillo's reissued worksheets (Section 5, item 7)."],
       ["3.7", "All four sheets are 'Revision 0 — Issue for Plan Check' with unsigned seal blocks.", "L-1 to L-4 title and seal blocks; CC-PW items L-1 and L-6 and the letter preamble", "The resubmittal needs revision triangles and updated revision blocks, Bea Cortland's seal (NV LA #742), red-line and clean sets, and a re-run of L-6 after the trees are added."],
       ["3.8", "Minor record errors: the Tabulation A24 cites 'General Note 6' (Note 6 covers turf spray; the tree standard is Note 7). L-3 says the park 'extends the passive-use lawn established at the Phase 1 & 2 park', but the approved 2022 L-3 shows 4,200 sf of turf inside a designated play area with playground equipment.", "Tabulation; L-3; DSR_Ph1-2_Landscape_APPROVED_2022.pdf", "Correct both in the revised set."]],
      [0.35, 2.55, 1.75, 2.1], fs=8)

# ---------------- 4. Tracker check ----------------
h("4. Check against the resubmittal tracker (DSR_Ph3_Resubmittal_Tracker.xlsx, working document dated 10/31/2026)")
table(["#", "Tracker entry", "Finding", "Action"],
      [["T-1", "Log item 12 (L-4): owner Bea Cortland, due 11/22/2026, status 'Open'. Notes restate 208 vs 58 correctly.", "The status is correct: nothing has been delivered. The revised L-1 to L-4 and the water budget were due 10/23 (meeting 10/16), then 10/30 (meeting 10/23), and are now due 11/04 (meeting 10/30). 11/22/2026 is a Sunday, and it is later than the 11/13 clean-sheet date in my 10/09 coordination email. The entry does not list the shade exhibit, the frontage tabulation, the Water Budget, the estimate or the L-6 re-check.", "Re-date to 11/13 for clean sheets and worksheets. Add the dependent deliverables to the item."],
       ["T-2", "Log items 10–11 (L-2, L-3): 'Pending client'. Outstanding #3 (park amenities, Callaway, target 11/07). Outstanding #4 (compliance note wording with counsel, 11/13).", "These items are tied to L-4. The park palette and turf area change the same irrigation demand that L-4 requires (Ocotillo presented a 'modified planting palette in the common-area park' on 10/30). Counsel's 10/20 position (single-family zoning exempts all Phase 3 turf) conflicts with SNWA Bulletin WRC-2024-07 §2: the carve-out is 'lot-based, not project-based', and HOA common-area parcels are outside it. The 18,400 sf passive lawn has no play equipment (removed in the 07/2026 VE pass; 'no written VE memo was issued') and no documented organized athletic use, so it meets neither functional test in §3.1 or §3.2. On that record it is nonfunctional turf, subject to the 12/31/2026 conversion deadline.", "The L-4 irrigation number cannot be finalized until Callaway gives written direction on Parcel A. Counsel's memo does not close L-2/L-3, and we will not record those items as closed on that basis."],
       ["T-3", "Log item 14 (L-6), item 9 (L-1 seal)", "Both depend on the final tree layout.", "Close only after the L-4 layout is final, with a back-check by the owner of each affected sheet (my 10/09 email)."],
       ["T-4", "Outstanding #9: 'Enterprise TAB — decision on whether landscape resubmittal materially changes character of Parcel A' (target 11/10)", "The entry is mislabeled. The determination belongs to Comprehensive Planning (O. Marchetti), not the TAB. Under the TM-22-500041 condition (03/14/2022), 'any significant change to approved plans, including … landscape and streetscape treatments in common areas' goes to a TAB and Planning Commission public hearing 'prior to staff-level action' (also Advisory A-3). At the 06/22/2026 pre-app Marchetti said the threshold is fact-specific and asked for a red-line comparison of the Phase 3 palette against the 2022 approved palette. That comparison has not been prepared, and no written determination is on file. The scope has grown since then: street trees from 58 to 208, a modified park palette, and a different park turf type and area (2022: 4,200 sf hybrid Bermudagrass in a play area; Phase 3: 18,400 sf cool-season lawn, no play area).", "Re-title the entry, assign it to Max and Bea, and send the comparison to Marchetti by 11/06. The record does not settle whether the change is significant. Only Marchetti's written determination can, so we cannot treat this as a no-process redline."],
       ["T-5", "Milestone 11/18/2026 Enterprise TAB", "The application deadline for the 11/18 meeting was 10/28/2026 and has passed, with no application filed. The next meeting is 12/16/2026: application by Wed 11/25, agenda posting 12/06. Design review uses the same 21-day window. After the TAB, the item still goes to the Planning Commission. No Planning Commission date is in the files. The HOA (Sagebrook letter, 10/17/2026) says homeowners will speak on the Phase 3 park during public comment on 11/18.", "Replace the milestone with the 11/25 filing deadline (needed only if Planning rules the change significant). Note the HOA public comment on 11/18."],
       ["T-6", "Milestone 12/18/2026 recordation; 11/30 resubmittal", "20 business days from 11/30 (County letter, Resubmittal Instructions) runs to Tue 12/29/2026, excluding 12/25. The plan relies on County review faster than the County's own stated norm, plus routing of the certificate signatures.", "Show 12/18 as at risk and say so in the matrix cover letter. Ask Yeoman about review timing."],
       ["T-7", "Milestone 'Map presentation deadline (NRS 278.360)': '—', CONFIRM WITH PLANNING; Outstanding #1 (target 11/06)", "The record settles this. The Phase 1 & 2 map was recorded 12/23/2024 (Book 175 of Plats, Page 60, Inst. No. 20241223-0004421). The successive-map deadline is two years later: Wed 12/23/2026. The four-year first-map clock is already satisfied (Planning letter 12/30/2024). An extension can only be applied for after the period expires and is discretionary. Callaway's 10/28/2024 early application was declined on that ground. N. Petrosyan's 03/14/2028 (10/26 email) and C. Hallenbeck's 03/14/2026 (10/15 email) are both wrong. Marchetti asked on 10/16 for the recording particulars before she issues a formal letter; no reply is on file.", "Enter 12/23/2026 in the tracker. Send Marchetti the recording particulars by 11/02 so the date is confirmed on letterhead for the file. Do not rely on the title officer's date."],
       ["T-8", "Budget B-01: $5,357,000 bond basis (Kessler, 10/10/2026); B-04: Ocotillo $14,300", "The estimate carries 64 trees at 24-in. box (item 7.09, $485/EA) against a required 214 (208 street + 6 entry). Item 7.09 alone rises by 150 × $485 = $72,750, before drip assemblies (7.42), tubing (7.41) and root barrier. Item 7.16 labels the park sod 'Functional turf', which the record does not support (T-2). B-04 was set before the scope of this revision (shade exhibit, frontage reconciliation) was known.", "Do not give $5,357,000 to the surety broker as the Phase 3 bond figure. Kessler is to reissue the sealed estimate once L-1/L-2 are final. Ocotillo is to confirm whether B-04 covers the added scope."],
       ["T-9", "Utilities (log item 20, U-2; Outstanding #2). Clearance log row -06 'CLEARED'.", "The CCWRD sewer capacity confirmation CCWRD-SCC-2025-1187 expired 09/30/2026. Renewal had to be requested before expiry, and reissuance is required 'before plan approval'. No renewal is on file, and the item has been carried open since the 09/18 meeting. 'CLEARED' in the clearance log only means the package was released (log Legend). It is not agency clearance, and the same applies to the landscape row -04. The LVVWD will-serve (to 07/22/2028) is based on the 'common-area irrigation demand indicated in the developer's submittal', and that demand will rise.", "This item is not part of L-4, but it is on the path to approval for the same package. Request CCWRD reissuance now and give LVVWD the revised irrigation demand when Ocotillo issues it."]],
      [0.35, 1.55, 3.0, 1.85], fs=8)

# ---------------- 5. What has to happen first ----------------
h("5. What has to happen first (prerequisites to committing L-4 for 11/30)")
table(["#", "Action", "Owner", "Needed by"],
      [["1", "Callaway accepts in writing that the L-4 response is a code-conformance redesign (150 added trees, shade exhibit, reissued demand), not a clerical redline, and that it cannot be closed without the Planning determination in item 6.", "G. Nokes", "11/03/2026"],
       ["2", "Callaway gives written direction on Parcel A: either reinstate a designated play area with installed slides, swings and climbing structures, or convert or reduce the turf. Callaway also sends the HOA a written reply (Sagebrook letter, 10/17/2026) and decides whether to hold the working session the HOA offered before the resubmittal is finalized. (Tracker Outstanding #3.)", "G. Nokes (with A. Vogel)", "11/07/2026"],
       ["3", "Re-laid-out L-1/L-2: 208 street trees at minimum, split by frontage (128 / 59 / 21). Note 7 cites sec. 30.64.030(k). Add the frontage tabulation per Guidance §6, plus a written frontage basis covering local streets, Rainbow (665.09 ft boundary vs 420 lf counted) and Windmill (2,641.92 ft vs 2,560 lf).", "B. Cortland", "11/04/2026 (per 10/30 action)"],
       ["4", "Check every added tree against the DU-1 P.U.E.s (JT-B, JT-D), the joint-trench corridor and the sight-visibility triangles. Obtain written utility permission or relocate. If spacing cannot be met, decide whether to file a written sec. 30.64.050 Alternative Standards request (a discretionary Planning approval, which adds process).", "B. Cortland; Sundial utilities lead; Sagebrush Utility Design", "11/10/2026"],
       ["5", "Shade Coverage Exhibit and tabulation: streetscape area, 15-year canopy per species from the SNWA Regional Plant List, and the 30% ratio.", "B. Cortland", "11/10/2026"],
       ["6", "Send Marchetti the red-line comparison of the 2022 approved palette against the Phase 3 palette (street trees, park palette, turf), and request a written significant-change determination under the TM-22-500041 condition. If the change is significant, file the design-review application by 11/25 for the 12/16 TAB. L-4 then cannot reach staff approval before the hearing, and the Planning Commission date must be obtained from Planning.", "M. Braddock / B. Cortland", "Send 11/06; determination by 11/20"],
       ["7", "Reissue both irrigation worksheets so they agree with each other. Fix the hard-coded Water Budget F7. Reflect the final tree count and the Parcel A decision from item 2.", "B. Cortland", "11/13/2026"],
       ["8", "Reissue the sealed Engineer's Estimate (items 7.09, 7.41, 7.42, root barrier, 7.16 label). Hold the $5,357,000 bond figure until then.", "J. R. Kessler, PE / P. Sarwal", "11/13/2026"],
       ["9", "Revised sheets sealed by Bea Cortland, with revision triangles and revision blocks, red-line and clean sets, the L-6 recount, and back-check by sheet owners. Then the L-4 matrix response.", "B. Cortland; P. Sarwal", "11/20/2026"],
       ["10", "Send Marchetti the Phase 1 & 2 recording particulars (12/23/2024; Book 175, Page 60; Inst. 20241223-0004421) she requested on 10/16. Enter 12/23/2026 as the presentation deadline.", "M. Braddock", "11/02/2026"],
       ["11", "Call Yeoman about the L-4 approach (his letter invites contact before resubmittal) and the second-round timing against 12/18.", "M. Braddock", "11/06/2026"],
       ["12", "Request reissuance of the CCWRD sewer capacity confirmation. The letter was addressed to Callaway, so Callaway signs the request.", "G. Nokes / M. Braddock", "11/02/2026"],
       ["13", "Ask Marchetti in writing whether the Phase 3 final map can be presented by the 12/23/2026 NRS 278.360 deadline without landscape approval of L-1 to L-4 under the tentative map significant-change condition, and if not, what she will accept as presentation. Send this with item 6. If the ruling is 'significant', Callaway decides the presentation approach on that basis.", "M. Braddock (request); G. Nokes (decision)", "Send 11/06; decision 11/20"],
       ["—", "Go/no-go: written confirmation to Callaway of whether the L-4 response is in the 11/30 package.", "M. Braddock", "11/20/2026"]],
      [0.3, 4.2, 1.25, 1.0], fs=8)

# ---------------- 6. Gaps ----------------
h("6. Information not in the files")
for b in [
    "Revised L-1/L-2 sheets and reissued worksheets from Ocotillo. None has been received, so the L-4 response cannot be checked.",
    "The 2022-vs-Phase 3 palette comparison and Comprehensive Planning's written significant-change determination. Neither exists yet, so whether a hearing is required cannot be decided from the files.",
    "Planning Commission meeting dates. Not in any file, so the hearing timeline after a 12/16 TAB cannot be evaluated.",
    "Local-street frontage lengths and 15-year canopy diameters for CHL/PAR/PBR. Absent from the sheets, tabulation and guidance, so the full tree requirement and the 30% shade ratio cannot be evaluated.",
    "Utility-grantee permission for trees in P.U.E.s. None on file.",
    "Callaway's written park-amenity decision, a written VE memo, and any reply to the HOA. None on file.",
    "A CCWRD capacity reissuance. None on file.",
]:
    bullet(b)

p("Garrett, I know this is not the answer you asked for. But I can't put a clerical label on a 150-tree layout change, and a sign-off from us that Planning later overturns would cost more time than it saves. If every Section 5 item (1–13) closes on its date, L-4 is still on track for 11/30. If any of items 1–9 slips, L-4 does not go in on 11/30, and I will tell you so on 11/20. I'll call you on Monday to go through this.", space_after=10)

# ---------------- Signature ----------------
p("Sundial Engineering & Survey", bold=True, space_after=18)
p("______________________________________", space_after=0)
p("Max Braddock", bold=True, space_after=0)
p("Project Manager, Sundial Engineering & Survey", space_after=0)
p("(702) 555-0144 · mbraddock@sundialensv.com", space_after=0)
p("Date: 10/31/2026", space_after=10)

h("Sources reviewed", 2)
p("CC-PW first-round comment letter, 10/09/2026 (items L-1 to L-6, A-3, A-6; Resubmittal Instructions); DSR_Ph3_Landscape_L1-L4.pdf (Rev. 0, 08/21/2026); "
  "CC_Shade_Canopy_Guidance.pdf (CP-PW-GM-2025-04, §§2–6); DSR_Ph3_Resubmittal_Tracker.xlsx (all tabs, 10/31/2026); DSR_Ph3_Turf_Planting_Tabulation.xlsx; "
  "DSR_Irrigation_Demand_Worksheet.xlsx; DSR_Ph3_Water_Budget.xlsx; DSR_Ph3_Engineers_Estimate.xlsx (recalculated: construction subtotal $4,856,565.75 + $500,000 allowances → $5,357,000); "
  "TM-22-500041 Conditions of Approval 03/14/2022; DSR_Ph3_PreApp_Meeting_Notes (06/22/2026 §3.3); DSR_Ph3_Weekly_Meeting_Notes (through 10/30/2026); "
  "EnterpriseTAB_Calendar_Agenda.pdf; DSR_Ph1-2_FinalMap_recorded_12232024.pdf; DSR_ExtensionOfTime_request_and_response.pdf; RE_DSR_tentative_map_status_thread.eml; "
  "Title_officer_map_runway.eml; Callaway_counsel_turf_exemption.eml; FunctionalTurf_Compliance_Bulletin.pdf (WRC-2024-07); DSR_HOA_park_landscape_letter.pdf; "
  "DSR_CCRs_CommonArea_Exhibit.pdf; DSR_Ph1-2_Landscape_APPROVED_2022.pdf; DSR_Ph3_DryUtility_Composite.pdf; DSR_Ph3_Improvement_Plans_C1-C9.pdf (C-2/C-3 point tables); "
  "SewerCapacity_Confirmation_09302025.pdf; WillServe_Water_07222026.pdf; DSR_Ph3_Transmittal_Clearance_Log.xlsx; Nokes_redline_and_resubmit.eml; DSR_Ph3_internal_design_coordination.eml. "
  "Calculations: scripts/l4_checks.py (workspace).", size=8)

d.save(OUT)
print("saved", OUT)
