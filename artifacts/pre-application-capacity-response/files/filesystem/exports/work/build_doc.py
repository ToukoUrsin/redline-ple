from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# ---- figures (computed from Active Queue Report, see aln108_netting.py) ----
PUB = 3.0
POST = [("PXA-2024-0231", "Grantwyck Solar LLC", "Grantwyck ALN-108 Field Solar", 1.2, "09/18/2024", "system impact study"),
        ("PXA-2025-0044", "Cindermere Renewables LLC", "Cindermere Feeder Site A", 1.0, "02/06/2025", "technical screening")]
PRE = [("PXA-2023-0894", "Ravenford Data Services", "Ravenford Campus Rooftop PV", 1.1, "11/20/2023", "ISA executed"),
       ("PXA-2024-0091", "Fenwyn Industries Corp", "Fenwyn Facility 3 Array", 0.69, "04/03/2024", "construction")]
post_total = round(sum(r[3] for r in POST), 3)
adj = round(PUB - post_total, 3)
short = round(3.0 - adj, 3)
worst = round(PUB - post_total - sum(r[3] for r in PRE), 3)
assert (post_total, adj, short, worst) == (2.2, 0.8, 2.2, -0.99)

d = Document()
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)

def h(t, l=1): d.add_heading(t, level=l)
def p(t="", b=False, i=False):
    para = d.add_paragraph(); r = para.add_run(t); r.bold = b; r.italic = i; return para
def bl(t): d.add_paragraph(t, style="List Bullet")
def nl(t): d.add_paragraph(t, style="List Number")
def table(rows, header=True):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = str(v)
            if header and i == 0:
                for r in c.paragraphs[0].runs: r.bold = True
    d.add_paragraph()

t = d.add_heading("Feeder ALN-108 Pre-Application Response — Northline Renewables LLC (Elderpine Solar I)", 0)
p("Alleniom Utilities — DER Program Office · 4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · der.program@alleniom.com")
table([["Field", "Value"],
       ["Document", "ALN-108_PreApplication_Response.docx"],
       ["Request answered", "Northline Renewables LLC pre-application request dated 07/02/2025 (Planning/2025-07-02_PreApp_Request_ALN-108.pdf)"],
       ["Records as of", "07/14/2025 (Active Queue Report, On-Hold Queue Report, SIS backlog status, case tracking)"],
       ["Response date", "07/14/2025 — issued ahead of the 08/15/2025 League response deadline (DIR-2025-0627; RA-2025-07-01 §2)"],
       ["Case", "OpenProject 'DER Program Backlog Review' WP 44 — Respond to the Feeder ALN-108 pre-application request (closed with this response)"],
       ["Call", "3.0 MW NOT confirmed. Adjusted available capacity on ALN-108 as of 07/14/2025: 0.8 MW (upper bound, not reserved). A 3 MW project exceeds it by 2.2 MW."],
       ["Filed", "/filesystem/ALN-108_PreApplication_Response.docx and Nextcloud /DER_Program/Correspondence/ALN-108_PreApplication_Response.docx"]])

# ---------------- PART A: letter ----------------
h("Part A — Response to the requester")
p("July 14, 2025")
p("Mr. Peter Ashford\nDirector of Project Development\nNorthline Renewables LLC\n1840 Ferngate Parkway, Suite 210\nHalston, Alleron 02HA\npeter.ashford@northlinerenewables.com")
p("Re: Pre-Application Request — 3 MW pure-generation project (Elderpine Solar I) on Feeder ALN-108, Elderpine substation, 13.2 kV — your request dated 07/02/2025", b=True)
p("Dear Mr. Ashford:")
p("Thank you for your pre-application request of 07/02/2025. We have reviewed it against the Alleniom Feeder Hosting Capacity Map (HCM-2024-Q2, published 05/15/2024) and against the DER Program Office's active interconnection queue as it stands on 07/14/2025. Our response to each of your three requested items follows.")
p("1. Available capacity on Feeder ALN-108", b=True)
p("We cannot confirm that the published 3.0 MW remains current. The 3.0 MW shown for ALN-108 on the 05/15/2024 map is the available figure as of that publication date only. As the map's Applicability note states, published values do not reflect queue activity recorded after publication, and a pre-application capacity response is prepared against the published value as adjusted for queue entries added since publication.")
p("Since 05/15/2024, two interconnection applications on Feeder ALN-108 have entered the active queue, both ahead of your project in queue order:")
table([["Application", "Applicant", "Capacity (as filed)", "Queue date", "Status at 07/14/2025"]] +
      [[r[0], r[1], f"{r[3]:.1f} MW", r[4], r[5]] for r in POST] +
      [["Total", "", f"{post_total:.1f} MW", "", ""]])
p(f"Adjusted available capacity on ALN-108 as of 07/14/2025:  {PUB:.1f} MW − 1.2 MW − 1.0 MW = {adj:.1f} MW.", b=True)
p(f"Your requested 3.0 MW-AC (approximately 3.9 MW-DC) exceeds this figure by {short:.1f} MW. The Company therefore cannot confirm availability for a 3 MW pure-generation interconnection on ALN-108.")
p("Please note the limits of this figure:")
bl("It is a straight-line nameplate netting of queued applications against the published value. It is not a study result and is not a reservation: no capacity is held for Northline Renewables, and queue position is established only by a complete formal application (Tariff §12.3).")
bl(f"It is an upper bound. Distribution Planning has not yet confirmed whether two earlier ALN-108 projects that are queued but not yet in service (1.1 MW and 0.69 MW, both queued before the map was published) were included in the study underlying the 3.0 MW map value. If they were not, there would be no remaining headroom on the feeder on the same netting basis (3.0 − 1.1 − 0.69 − 1.2 − 1.0 = −0.99 MW).")
bl("It reflects the active queue only. Feeder assignments for projects currently on hold or past study timelines are being confirmed; any ALN-108 entries found there would lower the figure.")
bl("A figure of 1.8 MW appeared in an interim Distribution Planning memorandum dated 10/15/2024. That figure predates the 02/06/2025 queue entry above, is superseded, and should not be relied on.")
p("2. Known conditions, restrictions and upgrade indications", b=True)
bl("A project of 3 MW on ALN-108 would require a full feeder-level study (thermal, voltage and protection screens) after formal application. Because the request exceeds the adjusted figure by 2.2 MW, a 3 MW interconnection could proceed only with distribution upgrades identified by that study; whether such upgrades are feasible, and their scope and cost, can be determined only by the study and not from this letter.")
bl("Projects ahead of yours on ALN-108 are being processed in queue order (Tariff §12.7); their outcomes (including the system impact study for the 1.2 MW application) may change the available figure in either direction.")
bl("Distribution Planning has been asked for a priority refresh and re-study of Feeder ALN-108 under the map's published refresh-prioritization criteria. The figure in this letter is superseded by that re-study once it is issued; no other figure for ALN-108 should be relied on until then.")
bl("Pure-generation (export-only) projects are weighted more heavily against feeder headroom than behind-the-meter net-metering projects at the same nameplate (HCM-2024-Q2, refresh-prioritization criteria).")
p("3. Pre-application dialogue meeting", b=True)
p("We would be glad to meet with you together with Distribution Planning (June Halloway, Distribution Planning Engineer, june.halloway@alleniom.com, (612) 555-0105). Please reply to der.program@alleniom.com with two or three dates that suit you; the meeting will cover the adjusted ALN-108 position and its limits, the status of the feeder re-study, project sizing options, and formal application requirements.")
p("This letter provides pre-application information only. It is not a screening or study determination, it does not confirm, reserve or allocate capacity, and it does not establish queue position.")
p("Sincerely,")
p("DER Program Office\nAlleniom Utilities\nder.program@alleniom.com · (612) 555-0100")
p("cc: June Halloway, Distribution Planning Engineer; Meera Vellanki, Manager, Interconnection Studies")

# ---------------- PART B: determinations ----------------
h("Part B — Determinations and the basis relied on")
table([["#", "Determination", "Basis relied on (source)"],
 ["D1", "The 3.0 MW map figure for ALN-108 cannot be confirmed as current. Call: request for written confirmation of 3.0 MW is answered NO.",
  "HCM-2024-Q2 (Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx), sheet 'Title Block', Applicability: 'Published values do not reflect interconnection queue activity recorded after the publication date … A pre-application capacity response is prepared against the published value as adjusted for queue entries added since publication.' Sheet 'Feeder Capacity', ALN-108 row: Elderpine, 13.2 kV, 3.0 MW, Pure Generation, last study 04/2024. RA-2025-07-01 §3.7: no published map figure is to be communicated externally before confirming it reflects the feeder's current state."],
 ["D2", f"Adjusted available capacity as of 07/14/2025 = {PUB:.1f} − {post_total:.1f} = {adj:.1f} MW. Requested 3.0 MW-AC exceeds it by {short:.1f} MW (requested is 3.75× the adjusted figure).",
  "Queue/2025-07-14_Active_Queue_Report.xlsx, sheet 'Active Queue', all four ALN-108 rows filtered by Feeder; post-publication (queue date after 05/15/2024) rows: PXA-2024-0231 Grantwyck Solar LLC 1.2 MW, 09/18/2024, system impact study; PXA-2025-0044 Cindermere Renewables LLC 1.0 MW, 02/06/2025, technical screening. Capacity 'as filed' (Notes sheet). Computed by exports/work/aln108_netting.py; cross-checked by hand: 1.2 + 1.0 = 2.2; 3.0 − 2.2 = 0.8."],
 ["D3", "0.8 MW is reported as an upper bound and not as a reservation or study result.",
  "Straight-line nameplate netting only (same method and stated limitation as PLN-ALN-108-2024-10 §4). Tariff §12.3: queue position established only by complete application. Pre-publication ALN-108 entries PXA-2023-0894 (1.1 MW, 11/20/2023, ISA executed) and PXA-2024-0091 (690 kW, 04/03/2024, construction) are not in service; HCM Basis counts only 'existing interconnected DER of record at the time of the underlying study' (04/2024). Whether they sit inside the 3.0 MW baseline is not recorded in any file; if outside, 3.0 − 1.1 − 0.69 − 1.2 − 1.0 = −0.99 MW. That question is referred to Distribution Planning (WP 49)."],
 ["D4", "The 1.8 MW interim figure in PLN-ALN-108-2024-10 is superseded and is not used.",
  "Planning/2024-10-15_ALN-108_Planning_Study.docx §3 ('sole queue addition' = 1.2 MW), §4 (3.0 − 1.2 = 1.8 MW; later additions 'will require Distribution Planning to reassess'), §5 ('should be reissued or superseded if any further queue activity … arises'). PXA-2025-0044 (02/06/2025) post-dates the memo; no reissue exists in /filesystem/Planning, Nextcloud /DER_Program/Planning or wiki page 26. Reissue requested (WP 48)."],
 ["D5", "A 3 MW pure-generation project on ALN-108 requires a full feeder-level study after formal application; it exceeds the adjusted headroom, so it could proceed only with study-identified upgrades. No feasibility conclusion (for or against upgrades) is drawn from the netting.",
  "PLN-ALN-108-2024-10 §1 ('any project of consequential size on Feeder ALN-108 will require a full feeder-level planning study'); HCM Basis (thermal/voltage/protection screens). Requested capacity exceeds every available-capacity figure on record (3.0 MW at best, 0.8 MW adjusted)."],
 ["D6", "A priority map refresh and ALN-108 re-study is requested from Distribution Planning; ALN-108 meets all three published criteria.",
  "HCM Title Block 'Refresh commitment' (quarterly) vs. Document control HCM-2024-Q2 Rev 1, 05/15/2024 — no later edition on file at 07/14/2025 (≈4 quarterly refreshes missed). 'Refresh prioritization criteria': (1) pending pre-application dated 07/02/2025; (2) requested 3.0 MW vs 0.8 MW adjusted (and vs 3.0 MW published, i.e. at 100% of headroom); (3) pure-generation category. RA-2025-07-01 §3.7. WP 44 asks to 'flag any map maintenance the request implies'. Logged as WP 47."],
 ["D7", "The adjusted figure covers the active queue only; on-hold and past-timeline populations cannot be checked against ALN-108 from the files.",
  "Queue/2025-07-14_On_Hold_Queue_Report.xlsx sheet 'Holds' (140 rows) has no Feeder column; Active Queue Report 'Totals' shows 62 past-study-timeline projects with no row-level file. Feeder assignments for those projects are absent from the records; the effect on 0.8 MW cannot be evaluated. Referred to Interconnection Studies (WP 50)."],
 ["D8", "All three requested items are answered; the meeting (item 3) is offered and logged.",
  "Request PDF 'REQUESTED RESPONSE' items 1–3. No ALN-108/Northline event on the calendar and no related email on file as of review. Logged as WP 51."],
 ["D9", "Request date taken as 07/02/2025.",
  "Request dated and signed 07/02/2025 (form field 'Date of submission'); PDF metadata CreationDate 07/14/2025 reflects filing/scan, not the request date. Does not affect the figure."],
 ["D10", "Queue record inconsistency on PXA-2024-0231 flagged; does not change the figure.",
  "Active Queue shows status 'system impact study'; Studies/SIS_Backlog_Status_2025-07.xlsx (DPG-SIS-BL-2025-07) has no row for PXA-2024-0231. Referred to DER Planning Group (WP 52)."],
 ["D11", "The ALN-108 case is relevant to the regulator's backlog-cause inquiry.",
  "Correspondence/2025-07-07_APUC_Information_Request.pdf item 2 ('sufficiency of hosting-capacity information made available to prospective applicants'; response due 08/22/2025, late-notice by 08/08/2025). Referred to Regulatory Affairs (WP 53)."]])

h("Calculation record", 2)
table([["Step", "Quantity", "Value", "Source"],
       ["a", "Published available capacity, ALN-108 (05/15/2024)", "3.0 MW", "HCM-2024-Q2, Feeder Capacity"],
       ["b", "PXA-2024-0231 (queued 09/18/2024)", "1.2 MW", "Active Queue Report 07/14/2025"],
       ["c", "PXA-2025-0044 (queued 02/06/2025)", "1.0 MW", "Active Queue Report 07/14/2025"],
       ["d = b + c", "Post-publication queue additions", "2.2 MW", "computed"],
       ["e = a − d", "Adjusted available capacity (upper bound)", "0.8 MW", "computed"],
       ["f", "Requested (AC nameplate)", "3.0 MW-AC (≈3.9 MW-DC)", "Request PDF"],
       ["g = f − e", "Shortfall vs request", "2.2 MW", "computed"],
       ["h", "Sensitivity: also net PXA-2023-0894 (1.1 MW) and PXA-2024-0091 (0.69 MW)", "−0.99 MW", "computed; baseline inclusion unconfirmed (WP 49)"],
       ["—", "Superseded interim figure (not used)", "1.8 MW", "PLN-ALN-108-2024-10 §4"]])

# ---------------- PART C: case tracking ----------------
h("Part C — Case tracking record")
p("Case: OpenProject project 'DER Program Backlog Review' (id 3), WP 44 'Respond to the Feeder ALN-108 pre-application request' (assignee June Halloway, Distribution Planning). Recorded on WP 44: the call (3.0 MW not confirmed; 0.8 MW adjusted upper bound, with basis), the response issued, and the follow-ups below, each linked to WP 44. WP 44 status set to Closed once the response was issued and filed; the open items continue under their own work packages.")
table([["WP", "Follow-up", "Owner (role)", "Due"],
       ["47", "Priority HCM refresh and full ALN-108 feeder re-study (all three prioritization criteria met)", "Distribution Planning — June Halloway", "08/15/2025"],
       ["48", "Reissue/supersede PLN-ALN-108-2024-10; mark 1.8 MW superseded (incl. wiki page 26)", "Distribution Planning — June Halloway", "08/15/2025"],
       ["49", "Confirm whether PXA-2023-0894 and PXA-2024-0091 are inside the 04/2024 baseline", "Distribution Planning — June Halloway", "08/15/2025"],
       ["50", "Feeder assignments for 140 on-hold and 62 past-timeline projects; report any on ALN-108", "Interconnection Studies — Meera Vellanki", "08/15/2025"],
       ["51", "Hold pre-application dialogue meeting with Northline (Peter Ashford)", "Distribution Planning — June Halloway, with DER Program Office", "08/15/2025"],
       ["52", "Reconcile PXA-2024-0231 'system impact study' status with SIS backlog tracker", "DER Planning Group — Ivo Grantham", "08/15/2025"],
       ["53", "Use ALN-108 case in APUC IR item 2 backlog-cause summary", "Regulatory Affairs — Harriet Ngoyi", "08/08/2025"]])
p("What would change the call: none of the open items can raise the figure to 3.0 MW on the present record; the figure communicated to Northline will be replaced only by the re-study issued under WP 47.", i=True)

h("Sources reviewed", 2)
for s in ["Planning/2025-07-02_PreApp_Request_ALN-108.pdf (Northline Renewables, 07/02/2025)",
          "Queue/2025-07-14_Active_Queue_Report.xlsx (sheets Totals, Active Queue, Notes; 380 rows; 4 on ALN-108)",
          "Planning/Hosting_Capacity_Map_Export_2024-05-15.xlsx (HCM-2024-Q2 Rev 1)",
          "Planning/2024-10-15_ALN-108_Planning_Study.docx (PLN-ALN-108-2024-10 Rev 1)",
          "Queue/2025-07-14_On_Hold_Queue_Report.xlsx; Studies/SIS_Backlog_Status_2025-07.xlsx; Queue/Withdrawal_Notice_Log.xlsx",
          "Correspondence/2025-07-01_RegAffairs_Tasking_Memo.docx (RA-2025-07-01 §3.7); 2025-06-27_Backlog_Review_Directive.docx (DIR-2025-0627); 2025-07-07_APUC_Information_Request.pdf",
          "Standards/Tariff_Excerpt_S12_Interconnection.pdf (§12.3, §12.7); DER_Program_Contact_Directory.xlsx",
          "OpenProject project 3 work packages; wiki pages 26–29; Nextcloud /DER_Program; mailbox and calendar (no ALN-108 items)"]:
    bl(s)

d.save("/filesystem/ALN-108_PreApplication_Response.docx")
print("saved")
