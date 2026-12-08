exec(open('/filesystem/work/build_record_part1.py').read())

# ---------------- computations (same as calc_item054.py) ----------------
tests = [("FD-14", "Grid B-3", 124.8, 6.1, 105.2), ("FD-15", "Grid D-5", 123.5, 9.8, 104.1),
         ("FD-16", "Grid F-4", 122.9, 10.4, 103.6), ("FD-17", "Grid G-2", 126.1, 5.8, 106.3)]
MDD698, W698 = 118.6, 12.1
MDD1557, W1557 = 128.4, 9.2
wr = [t[3] for t in tests]
spread = max(wr) - min(wr)
assert abs(spread - 4.6) < 1e-9

# ---------------- header fields ----------------
set_field('To:', "Rachel Marlbeck, Thornbury State University (Owner). cc: S. Kendrow / M. Whitfield (Rowan Bay); G. Nash PE (Calloway Braddock, EOR); T. Brennard PE (Vantree); Thelbridge Register (A. Vance, Register Owner)")
set_field('From:', "Karen Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services")
set_field('Date:', "07/16/2026")
set_field('Subject:', "Verification Register Item 054 - Birchwood Village Expansion, Package A - Block A slab-on-grade structural fill, "
          "Lift 6 compaction Tests FD-14 to FD-17 (Vantree, tested 07/08/2026), Field Density Report SF-26-0708 (issued 07/09/2026) - "
          "Specification Section 31 20 00 Earth Moving Rev.3 - DETERMINATION: REJECTED")

# ---------------- 1. PURPOSE ----------------
c = section_cursor('1.  PURPOSE', 'State the verification register item this record closes and what is being determined.')
c.para("This record gives the Thelbridge acceptance determination for Verification Register Item 054 (Package A). The item was raised 07/09/2026, assigned to K. Tarbray, and is required by 07/20/2026. "
       "This record CLOSES Item 054 on 07/16/2026 with the Thelbridge materials disposition REJECTED (Register COVER conventions: Status Closed; disposition ACCEPTED / REJECTED). "
       "This meets the 07/20/2026 deadline and Action Item AI-26-04 of Progress Meeting No. 26 (due 07/16/2026). Closing the item does not release the fill. The pad stays on hold (Section 5). Item 054 asks Thelbridge to accept or reject the "
       "slab-on-grade fill compaction tests FD-14 to FD-17 that Vantree Materials Testing, LLC ran by nuclear gauge (ASTM D6938) on 07/08/2026, "
       "reported in Field Density Report SF-26-0708 issued 07/09/2026. It also asks Thelbridge to check that the results were evaluated against the correct laboratory reference compaction "
       "standard for this fill.")
c.para("This record determines: (a) the acceptance basis that Specification Section 31 20 00 (Rev.3, 03/06/2026) requires for this fill, "
       "the limits it produces, and whether the record establishes that basis for the material actually placed; (b) whether the Lift 6 results meet "
       "Article 3.4.B; (c) whether the testing done and recorded is enough to support an acceptance under Section 31 20 00; and "
       "(d) what must be in hand before the next operation on the pad (capillary break course and slab-on-grade construction, per the Contractor's "
       "placement log) proceeds.")
c.para("The fill is the Block A slab-on-grade structural fill pad: grids B-G / 1-5, 11,400 sf. Six lifts were placed 06/22/2026 to 07/08/2026, from the proof-rolled subgrade at "
       "El. 745.0 to finished fill grade El. 748.6 (3.6 ft). SF-26-0708 covers Lift 6 (El. 748.6) only. Lifts 1-5 are reported in the "
       "Contractor's log as covered by Vantree reports FDR-BA-01 to FDR-BA-05, which are not in the file (see Finding 4.6).")

# ---------------- 2. DOCUMENTS REVIEWED ----------------
c = section_cursor('2.  DOCUMENTS REVIEWED', 'List each document relied on by title and date.')
docs = [
    ("D1", "Specification Section 31 20 00 Earth Moving, Rev.3 (Calloway Braddock, G. Nash PE), supersedes Rev.2", "03/06/2026", "Spec_312000_Earth_Moving_Rev3.pdf, pp.1-6"),
    ("D2", "Vantree Field Density Test Report SF-26-0708, Block A slab-on-grade fill, Tests FD-14 to FD-17", "Tested 07/08/2026; issued 07/09/2026", "Field_Density_Report_SF-26-0708.pdf, pp.1-2"),
    ("D3", "Vantree Report VMT-25-0918-P04, Modified Proctor ASTM D1557 Method C, Larchwood Pit - Package A structural fill (sample LWP-PA-SF-2025-01)", "09/18/2025", "Proctor_D1557_PackageA_Structural_Fill.pdf, pp.1-4"),
    ("D4", "Vantree Report VMT-2024-0403-P1B, Standard Proctor ASTM D698 Method A, Wexford Ridge Borrow - Phase 1 source", "04/03/2024", "Proctor_D698_Phase1_Borrow.pdf, pp.1-3"),
    ("D5", "Rowan Bay Fill Placement and Grading Records RB-FPR-BA-2026, Block A Slab-on-Grade (Cover, Daily Placement Log, Notes, Signature), signed M. Whitfield", "07/09/2026", "Fill_Placement_Records_BlockA_SlabOnGrade.xlsx (attached to the request)"),
    ("D6", "Thelbridge Review Comment and Verification Register - Package A (COVER, REGISTER Items 012, 027, 054; REVIEWER ASSIGNMENTS; SCHEDULE)", "Last updated 07/15/2026", "Thelbridge_Verification_Register_PkgA.xlsx"),
    ("D7", "RFI Log - Package A (RFI 014, 065, 079, 118, 125)", "Last updated 07/13/2026", "RFI_Log_PackageA.xlsx, sheet Log rows 18, 22, 23, 25, 26"),
    ("D8", "Submittal Register - Package A (31-BR-A, 31-PR-A, 31-FL-B, 31-EX-A)", "Last updated 07/13/2026", "Submittal_Register_PackageA.xlsx, sheet REGISTER rows 8-10, 33, 35-36"),
    ("D9", "Rowan Bay Daily Field Reports Nos. 141-145, Basement", "06/28/2026 - 07/02/2026", "Daily_Field_Reports_Basement_20260628-0702.pdf, pp.1-5"),
    ("D10", "Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2, Section 9.5", "02/14/2025", "Geotechnical_Investigation_Report_PkgA_Rev2.pdf, pp.18-19"),
    ("D11", "Fill Placement Records RB-FPR-BB-2025, Block B Mass Fill (for the source of the Larchwood Pit material)", "11/02/2025", "Fill_Placement_Records_BlockB.xlsx, Notes No.3"),
    ("D12", "Owner directive, R. Marlbeck: written verification required before permanent work", "07/06/2026", "20260706_Marlbeck_Verification_Directive.eml"),
    ("D13", "Contractor Level-3 pour-readiness notification, S. Kendrow, item (b)", "07/14/2026", "20260714_Kendrow_Pour_Readiness_Level3.eml"),
    ("D14", "Progress Meeting No. 26 Minutes (items 26.3.2, 26.4.3, AI-26-04)", "Meeting 07/09/2026; issued 07/10/2026", "Progress_Meeting_Minutes_026_20260709.docx"),
    ("D15", "Monthly Progress Report No. 14, June 2026, Section 5.3 Earthwork", "Issued 07/06/2026", "Monthly_Progress_Report_014_June2026.pdf, p.4"),
    ("D16", "Project Directory and Distribution List Rev.4 (Lists 5.3 Test Reports, 5.4 Hold-Point Release)", "06/30/2026", "Project_Directory_Distribution_List.xlsx"),
    ("D17", "Geotechnical Laboratory Index Test Data (borings B-01 to B-09 classification)", "01/09/2025", "Geotech_Index_Test_Data.xlsx, INDEX TESTS"),
    ("D18", "Drawing S-201 Rev.4, Foundation Sections and Details (note: compaction of subgrade per Spec 31 20 00 Art. 3.4.B)", "Rev.4 issued 05/29/2026", "S-201_Foundation_Sections_Details_Rev4.pdf"),
]
c.table(["Ref", "Document", "Date", "File / location"], docs, widths=[0.4, 3.4, 1.2, 1.9])
c.para("Documents cited in the record but NOT in the file reviewed (they are absent, and every result that depends on them cannot be evaluated): "
       "Vantree field density reports FDR-BA-01 to FDR-BA-05 (Lifts 1-5); Thelbridge letter TPM-25-079 (RFI 079 stockpile approval) and the "
       "gradation retest it required; Thelbridge memo TPM-26-063 (subgrade proof-roll acceptance, 06/18/2026); the 06/19/2026 production test-strip "
       "record and its density/moisture results; any ASTM D1557 Method C report, gradation, Atterberg limits or USCS classification for the "
       "'stockpile north of Block C'; a Block A fill placement and compaction plan (Art. 1.5.A.3); and the radiation-safety/ASTM D6938 competency "
       "record for gauge operator J. Rennick (Art. 1.4.B).", italic=True, size=9)
