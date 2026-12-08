from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/filesystem/Halbray_Backfeed_Reply.docx"
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)
sec.left_margin = sec.right_margin = Cm(2.2)
sec.top_margin = sec.bottom_margin = Cm(2.0)

st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10.5)
st.paragraph_format.space_after = Pt(5)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def para(text="", bold=False, size=None, align=None, italic=False, after=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    if size:
        r.font.size = Pt(size)
    if align:
        p.alignment = align
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    return p


def rich(parts, style=None, after=None):
    p = doc.add_paragraph(style=style)
    for t, b in parts:
        r = p.add_run(t)
        r.bold = b
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    return p


def head(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    return p


def bullet(text, boldlead=None):
    p = doc.add_paragraph(style="List Bullet")
    if boldlead:
        r = p.add_run(boldlead)
        r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(3)
    return p


def table(rows, widths, header=True, fs=9):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for k, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[k].twips if hasattr(widths[k],'twips') else widths[k]/635)))
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            c.text = ""
            p = c.paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(fs)
            if header and i == 0:
                r.bold = True
                shade(c, "D9E2F3")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------------- Letterhead ----------------
para("ALLENIOM UTILITIES — DER PROGRAM OFFICE", bold=True, size=13, after=0)
para("Commissioning · 4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com",
     size=9, after=10)

para("07/14/2025", after=8)
for line in ["Ms. Imogen Strathe, Project Manager", "Halbray Community Solar LP", "6120 Halbray Road",
             "Kelloway Township, Alleron 07KT"]:
    para(line, after=0)
para("", after=4)

rich([("Re: ", True),
      ("Your letter of 07/09/2025 — request for pre-PTO backfeed of Halbray Field Solar Site 3 (PXA-2024-0002) "
       "from feeder ALN-159 on 07/29/2025; ISA-Halbray-Field-Site-3; Kelloway Township permit EP-25-0418", False)],
     after=8)

para("Dear Ms. Strathe,")

para("Thank you for your letter of 07/09/2025 asking us to energize the site's step-up transformer T-1 and its "
     "800 V ac collection system from feeder ALN-159 on 07/29/2025, so that Tamsworth Electrical Constructors can "
     "run the inverters' pre-start checks on utility power. You asked us to confirm the date or tell you what "
     "stands in the way. This letter does that. It is based on the records in our file as they stood on 07/14/2025.")

# ---------------- Answer ----------------
head("1. Our answer")
rich([("We cannot confirm energization on 07/29/2025. As of 07/14/2025 the backfeed is on hold. ", True),
      ("Two things stand in the way, and both are on your side of the point of interconnection:", False)])
bullet(" Kelloway Township has not given final approval under permit EP-25-0418. The permit says: \"No permitted "
       "work shall be energized before final approval.\" The final inspection is booked for 07/24/2025, and no "
       "approval is on file.", "(a) No final approval from the Township.")
bullet(" The construction records show wiring and supports that do not comply with NFPA 70 (NEC) 2023, the code "
       "the Township adopted for this permit. All of it is in the part of the site that the backfeed would "
       "energize. The worst of these is the enamel-finished steel strut that holds up panelboard AUX-1 and the "
       "tracker controllers outdoors (Section 3, item 2).", "(b) Code nonconformances in the equipment the backfeed would energize.")
para("Both have to be closed on the record before we will ask Distribution Operations to switch. We will not "
     "energize equipment that the authority having jurisdiction has not released, or that does not meet that "
     "authority's adopted code. This holds even with the inverters disabled. Section 3 lists what has to be done, "
     "who has to do it and by when. The 07/29/2025 date is still possible if every item in Section 3 is closed and "
     "the documents reach us in time. Until then we cannot confirm it, and we cannot confirm it on conditions.")

# ---------------- Basis ----------------
head("2. Basis")
para("The backfeed itself is allowed by your agreement. The executed ISA summary (ISA-Halbray-Field-Site-3, "
     "executed 11/18/2024, \"Pre-PTO backfeed\" term) lets the Company energize your facilities from the feeder "
     "for construction and commissioning power before permission to operate (PTO), on your written request. Your "
     "letter of 07/09/2025 is that written request. That part of the term is met.")
para("Under the same term, the generating facility stays disabled during a backfeed and does not operate in "
     "parallel. Parallel operation begins only with our written permission to operate (see also Tariff §12.6). "
     "Your letter says the inverters will stay disabled throughout, and we hold you to that. A backfeed is not "
     "interconnection service and is not a permission to operate. For that reason the PTO-stage conditions are not "
     "what stands in the way here. Those conditions are the SOC's confirmation of live telemetry (TCS-02 §5) and "
     "the witness-test determination (ENG-PRC-014 §4.1); the commissioning checklist (CX-HB-03 Rev 0) defers both "
     "to the PTO request.")
para("What stands in the way is the scope of what would be energized. The backfeed closes the T-1 primary "
     "switch PSW-1 and energizes the following:")
bullet(" T-1, a 2,500 kVA, 13.2 kV to 800Y/462 V transformer.")
bullet(" Switchboard CSB-1.")
bullet(" Feeders C-1 to C-4 to the four skids, with ACP-1 to ACP-4 and AD-1 to AD-4.")
bullet(" The inverter output circuits, so that the inverters can run their pre-start checks.")
bullet(" Through the 30 A auxiliary breaker in CSB-1: panelboard AUX-1, tracker controllers TC-1 to TC-8 and the "
       "slew-drive circuits on the tracker rows.")
para("Permit EP-25-0418 covers that same work: four inverter skids, the ac collection system, the 2,500 kVA "
     "step-up transformer and its 13.2 kV interconnection. The permit names NFPA 70, NEC 2023, as adopted by "
     "Township Ordinance 2024-03, as the governing code.")

# ---------------- What stands in the way ----------------
head("3. What stands in the way, what it rests on, and what has to be done")
para("Every item in this table must be closed, with the evidence in our hands, before we ask Distribution "
     "Operations to switch. \"Tamsworth\" means Tamsworth Electrical Constructors Inc., the permit holder "
     "(Alleron Electrical Contractor Lic. #EC-11847). It prepared drawings E-201, E-202, E-203 and E-301, all "
     "Rev B, dated 06/20/2025, by R. Vance.", after=4)
W = [Cm(0.7), Cm(3.6), Cm(4.4), Cm(5.2), Cm(3.3)]
rows = [
    ["#", "What stands in the way", "What it rests on", "What has to be done", "By whom / by when"],
    ["1",
     "No Kelloway Township final approval. The final inspection is only booked, for 07/24/2025, and no "
     "certificate of final approval is on file.",
     "Permit EP-25-0418 (issued 05/12/2025): \"No permitted work shall be energized before final approval.\" The "
     "permitted scope is exactly what the backfeed would energize. Sources: checklist CX-HB-03 item \"AHJ final "
     "inspection\"; your letter of 07/09/2025.",
     "Pass the 07/24/2025 final inspection and get the Township's written final approval for EP-25-0418. Send "
     "us a copy. If the inspector issues corrections, the permitted work stays de-energized until they are "
     "cleared and final approval is issued, and the backfeed date moves with it.",
     "Tamsworth (permit holder) and Halbray, with the Township Building Department (G. Telford, Electrical "
     "Inspector). Copy to Commissioning by 07/28/2025, the business day before switching."],
    ["2",
     "AUX-1 panelboard and tracker controllers TC-1 to TC-8 are mounted outdoors, at the array north edge, on "
     "\"1-5/8 in. steel strut, green enamel finish\".",
     "NEC 2023 §300.6(A)(1): ferrous supports and support hardware protected from corrosion solely by enamel "
     "shall not be used outdoors or in wet locations. Source: Auxiliary Power and Controls Schedule (E-202 Rev "
     "B), sheets \"Mounting\", \"Panelboard\" and \"Controllers\". AUX-1 is fed from CSB-1, so it is inside the "
     "backfeed scope.",
     "Replace the strut and its support hardware with material suited to the outdoor location: hot-dip "
     "galvanized, stainless steel or PVC-coated strut and fittings. Issue E-202 Rev C showing the corrected "
     "mounting. That revision should also correct the controller location, which reads \"rows 1 to 8\" but "
     "should read blocks 1 to 8; there is one controller per 12-row block. Send us Rev C and photographs of "
     "the completed work.",
     "Halbray and Tamsworth. Before the 07/24/2025 inspection, which leaves 7 business days (07/15 to "
     "07/23/2025)."],
    ["3",
     "Tracker slew-drive circuits, \"3 x 12 AWG Cu Type TC ... along the row piles\". No raceway, cable tray "
     "or messenger is shown.",
     "NEC 2023 §336.12: Type TC shall not be installed outside a raceway or cable tray system except where "
     "§336.10 expressly permits it, for example outdoors supported by a messenger wire, or Type TC-ER under the "
     "industrial-establishment conditions. Where exposed to direct sun it must be identified as sunlight "
     "resistant. Source: Tracker Row Wiring Schedule (E-203 Rev B), sheet \"Wiring\". The circuits are "
     "fed from TC-1 to TC-8 and are energized in the backfeed.",
     "Show that the installed method is one §336.10 permits (raceway, cable tray, or messenger support outdoors) "
     "and that the cable is marked sunlight resistant. If it is not, reinstall the cable in a permitted method. "
     "Issue E-203 Rev C showing the support method and the cable marking.",
     "Halbray and Tamsworth. Before 07/24/2025."],
    ["4",
     "Inverter output conductors on each skid, from the NG-XT-225 and NG-XT-125 inverters to their ACP "
     "breakers, are scheduled as \"2 kV Type USE-2\" only, in rigid steel conduit on the skid frame, above "
     "ground.",
     "NEC 2023 §338.12(B): Type USE is not permitted for above-ground installations except where it emerges "
     "from the ground and terminates in an enclosure. A single-rated USE-2 cable above ground is therefore not "
     "shown to be a permitted use. Source: Inverter Skid Schedule (E-301 Rev B), sheet \"Inverter Circuits\". "
     "These circuits are energized for the pre-start checks.",
     "Confirm from the cable jacket marking that the conductors carry a rating permitted in raceway in wet "
     "locations, for example multi-rated RHW-2/USE-2 (the collection feeders already use RHW-2). If they do not, "
     "replace them. Issue E-301 Rev C with the conductor type stated.",
     "Halbray and Tamsworth. Before 07/24/2025."],
]
table(rows, W)

para("When items 1 to 4 are closed and the evidence is in our hands, Commissioning (S. Rennick) will confirm the "
     "backfeed date to you in writing and pass it to Distribution Operations. Distribution Operations performs "
     "the switching under its own switching order, as the ISA requires, and we cannot commit that order's timing "
     "for it. If the evidence reaches us later than 07/28/2025, or the final inspection does not end in final "
     "approval, 07/29/2025 cannot hold and we will set a new date with you once the items are closed.")

# ---------------- Before PTO ----------------
head("4. Items to settle before permission to operate (not bars to the 07/29/2025 backfeed)")
para("The items below do not affect a backfeed with the inverters disabled. No inverter current flows through "
     "CSB-1 during a backfeed, and the only load is T-1 magnetizing current and auxiliary power. They do affect "
     "parallel operation, and they must be closed before PTO. The Township reviews the whole permitted "
     "installation on 07/24/2025, so we advise you to settle them before that inspection: a correction notice on "
     "any of them would also hold up final approval, and with it item 1 above.")
bullet(" Each skid delivers 415 A at 800 V (2 × 162.4 A + 90.2 A; this matches 575 kW / (√3 × 800 V) = 415 A), "
       "so the four skids put 1,660 A continuous through the CSB-1 main. NEC 2023 §§690.9(B) and 705.30 require "
       "an overcurrent device rated at least 125 % of that: 1.25 × 1,660 A = 2,075 A. The CSB-1 main is 2,000 A, "
       "and the Equipment Schedule (E-201 Rev B, row CSB-1) does not say it is listed for 100 % continuous "
       "operation. That rating is not recorded in any file we hold, so compliance cannot be evaluated from the "
       "record. Tamsworth (R. Vance) must document that the main breaker assembly is listed for 100 % operation, "
       "or change the main or its trip rating to at least 2,075 A, and revise E-201.",
       "CSB-1 main breaker rating.")
bullet(" CSB-1 is fed from both T-1 and the four collection feeders. Its breakers other than the main total "
       "4 × 600 A + 30 A = 2,430 A, which is within the 2,500 A bus and so meets the sum-of-breakers rule of NEC "
       "§705.12(B)(3)(3). That rule requires the multiple-source marking on the switchboard. The NEC §705.10 "
       "directory of power sources and their disconnects is also required. Neither appears in the \"Labels\" row "
       "of E-201 Rev B, which lists the arc-flash labels, the CSB-1 available-fault-current label (applied "
       "07/02/2025) and the AUX-1 source marking. Tamsworth must confirm both are installed, or install them.",
       "Source markings at CSB-1.")
bullet(" These remain at the PTO request, as recorded on CX-HB-03: the SOC confirmation of live telemetry under "
       "TCS-02 §5, and the witness-test determination under ENG-PRC-014 §4.1 against the CEL edition in force on "
       "that date. They are not part of this backfeed decision.", "PTO-stage conditions.")

# ---------------- In order ----------------
head("5. What we checked and found in order")
para("We checked the records below and found nothing in them that stands in the way of the backfeed:", after=3)
W2 = [Cm(5.0), Cm(8.2), Cm(4.0)]
rows2 = [
    ["Check", "Result", "Source"],
    ["Backfeed request", "Written request received 07/09/2025 under the ISA pre-PTO backfeed term; inverters to stay disabled",
     "ISA-Halbray-Field-Site-3; your letter"],
    ["Capacity", "4 skids × (2 × NG-XT-225 + 1 × NG-XT-125) = 4 × 575 kW = 2,300 kW, which matches the ISA's 2.3 MW ac",
     "E-301 Rev B; ISA summary"],
    ["Inverter listing", "NG-XT-225 (row 32, effective 12/16/2024) and NG-XT-125 (row 31, effective 08/26/2024) are in the body of CEL-2025-Q2, Inverters tab",
     "CEL-2025-Q2; CX-HB-03"],
    ["T-1 currents", "2,500 kVA / (√3 × 13.2 kV) = 109 A primary; 2,500 kVA / (√3 × 0.8 kV) = 1,804 A secondary. PSW-1 is 600 A load-break with 150E fuses (1.37 × FLA)",
     "E-201 Rev B"],
    ["Fault duty at CSB-1", "1,804 A / 0.0575 = 31.4 kA (infinite source), which matches the schedule. CSB-1, ACP-1 to ACP-4, AD-1 to AD-4 and AUX-1 are all rated 65 kA",
     "E-201, E-202, E-301 Rev B"],
    ["Collection feeders C-1 to C-4", "600 A breakers ≥ 1.25 × 415 A = 518.75 A. Two sets of 350 kcmil Cu RHW-2 in separate HDPE ducts. EGC 1 AWG Cu per duct, as NEC Table 250.122 requires for 600 A. Voltage drop 0.89 % to 1.49 %",
     "E-201 Rev B"],
    ["Inverter output breakers", "225 A ≥ 1.25 × 162.4 A = 203 A; 125 A ≥ 1.25 × 90.2 A = 112.75 A. EGC 4 AWG Cu meets Table 250.122 for both",
     "E-301 Rev B"],
    ["AUX-1 feeder and load", "30 A breaker, 10 AWG Cu RHW-2, 10 AWG EGC. Tracker load 96 drives × 0.25 kW = 24 kW, about 17.3 A at 800 V three-phase",
     "E-201, E-202, E-203 Rev B"],
    ["Grounding", "Neutral bonded at the CSB-1 main. 4/0 Cu grounding electrode conductor; 2 AWG bare Cu ground ring; 3.1 Ω measured 06/2025",
     "E-201 Rev B"],
    ["Disconnects", "AD-1 to AD-4: 600 A fused, padlockable, each marked as the PV system disconnect", "E-301 Rev B"],
]
table(rows2, W2, fs=8.5)

# ---------------- Separate review ----------------
head("6. Matters under separate review (not addressed in this letter)")
para("The following are handled outside this reply. Nothing in this letter restates or qualifies them:", after=3)
bullet(" Utility RTU and POI recloser: SCADA/EMS Engineering and Distribution Protection Engineering, who have "
       "accepted them. CX-HB-03 records the RTU accepted 07/02/2025 and recloser site acceptance accepted "
       "07/07/2025.")
bullet(" Recloser settings and the protection coordination study: Distribution Protection Engineering, which "
       "issued them (06/16/2025) and keeps them outside these records.")
bullet(" Backfeed switching: Distribution Operations, under its own switching order.")
bullet(" Queue position: Interconnection Studies (Meera Vellanki), under the weekly queue reports.")
bullet(" The system impact study and its conditions: Interconnection Studies, which keeps them outside these records.")

# ---------------- Close ----------------
head("7. What we need from you")
para("Please send the following to Commissioning at der.program@alleniom.com, quoting PXA-2024-0002. Send the "
     "drawings and photographs before the 07/24/2025 inspection, and the final approval no later than 07/28/2025:",
     after=3)
for t in ["E-202 Rev C, with photographs of the replacement strut and hardware (item 2).",
          "E-203 Rev C, showing the tracker-drive cable support method and cable marking (item 3).",
          "E-301 Rev C, with the inverter output conductor marking (item 4).",
          "The Township's written final approval for EP-25-0418 (item 1).",
          "For PTO, as early as you can: the CSB-1 main breaker rating documentation and confirmation of the "
          "CSB-1 source markings (Section 4)."]:
    p = doc.add_paragraph(style="List Number")
    p.add_run(t)
    p.paragraph_format.space_after = Pt(2)
para("Until the date is confirmed in writing, the site's facilities stay de-energized from ALN-159. Once a backfeed "
     "takes place, the inverters stay disabled and nothing operates in parallel until we issue written permission "
     "to operate. We have opened a work item on our side to track these items. Please call Commissioning on "
     "(612) 555-0100 if you want to go through any of them.")
para("Sincerely,", after=18)
para("S. Rennick, Commissioning Coordinator", bold=True, after=0)
para("Commissioning, DER Program Office", after=0)
para("Alleniom Utilities", after=8)
para("cc: R. Vance, Electrical Engineer, Tamsworth Electrical Constructors Inc. (permit holder, EP-25-0418); "
     "Distribution Operations (switching); "
     "Distribution Protection Engineering (N. Achterberg, P.E.)", size=9, after=6)

head("Records relied on (as of 07/14/2025)")
for t in [
    "Correspondence/2025-07-09_Halbray_Backfeed_Request.pdf: your letter of 07/09/2025",
    "Correspondence/2025-05-12_Kelloway_Township_Electrical_Permit_EP-25-0418.pdf: permit, adopted code, energization clause",
    "Contracts/ISA-Halbray-Field-Site-3_Executed_Summary.pdf: pre-PTO backfeed term",
    "Commissioning/PXA-2024-0002_Halbray_Commissioning_Checklist.pdf: CX-HB-03 Rev 0, 07/14/2025",
    "Equipment/PXA-2024-0002_Halbray_Equipment_Schedule.xlsx: E-201 Rev B",
    "Equipment/PXA-2024-0002_Halbray_Auxiliary_Power_and_Controls_Schedule.xlsx: E-202 Rev B",
    "Equipment/PXA-2024-0002_Halbray_Tracker_Row_Wiring_Schedule.xlsx: E-203 Rev B",
    "Equipment/PXA-2024-0002_Halbray_Inverter_Skid_Schedule.xlsx: E-301 Rev B",
    "Standards: DIS-01 Rev 4 §6; DPS-07 Rev 2; TCS-02 §5; ENG-PRC-014 Rev 3; CEL-2025-Q2; Tariff §12.6",
]:
    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run(t)
    r.font.size = Pt(8.5)
    p.paragraph_format.space_after = Pt(1)

doc.core_properties.title = "Reply to Halbray Community Solar: pre-PTO backfeed request, PXA-2024-0002"
doc.core_properties.author = "Alleniom Utilities DER Program Office — Commissioning"
doc.save(OUT)
print("saved", OUT)
