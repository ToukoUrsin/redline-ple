exec(open('/filesystem/work/build_record_part3.py').read())

# ---------------- 5. CONCLUSION ----------------
c = section_cursor('5.  CONCLUSION AND RECOMMENDATION', 'State the determination using ACCEPTED or REJECTED and the action required.')
c.para(runs=[("DETERMINATION: REJECTED. ", True),
   ("This covers the Block A slab-on-grade structural fill (grids B-G / 1-5, 11,400 sf, El. 745.0-748.6) as represented by Lift 6 Tests FD-14 to FD-17 and Field Density Report SF-26-0708. Grounds:", False)], size=10.5)
for t in [
    "The acceptance basis is not established. SF-26-0708 uses an ASTM D698 curve that Art. 1.2.A.1 excludes and P04 supersedes, run on a different (CL-ML clay) source. No ASTM D1557 Method C result exists for the stockpile material actually placed (Art. 1.4.C, 2.1.D, 3.7.C) (Findings 4.1, 4.3).",
    "Article 3.4.B is not met. FD-14 (Grid B-3) and FD-17 (Grid G-2) fail the moisture criterion even against P04 (-3.1 and -3.4 points). The 4.6-point spread of field moistures means at least one location fails against any optimum (Finding 4.5). Density alone cannot support acceptance (Art. 3.4.D).",
    "The testing and its record do not support acceptance under Section 31 20 00. The Lifts 1-5 reports are absent and contradicted (4.6). The source qualification and submittals are absent (4.4). The report omits required content (4.10). The full lift depth was not measured (4.9). The proof-roll and test-strip records are absent (4.11). Lift 5 had no retest after exposure (4.12).",
]:
    c.bullet(t)
c.para("The acceptance list for this item is empty. Neither Lift 6 nor any of FD-14 to FD-17 is accepted, and Lifts 1-5 are not accepted. Vantree's 'PASS / accepted for density' disposition is not adopted. "
       "Register Item 054 is CLOSED on 07/16/2026 with disposition REJECTED. The register entry is to be updated to Status: Closed, Disposition: REJECTED, Date Closed: 07/16/2026, citing this record. "
       "The rejection stands. The rework, retests and documents listed below will be evaluated under a NEW register item, which Thelbridge (K. Tarbray) opens on receipt of the Contractor's resubmission, and a new materials acceptance record. "
       "Item 054 is not held open to wait for them.")

c.sub("Hold")
c.para("The Block A slab-on-grade fill pad is ON HOLD. Under Art. 1.6.B, 3.4.A and 3.7.C, and the Owner directive of 07/06/2026, no capillary break course, vapor retarder, reinforcement, "
       "slab-on-grade concrete, or other construction may be placed on this fill until Thelbridge issues written acceptance. The Contractor shall protect the pad from disturbance, "
       "precipitation and traffic (Art. 3.8). Any area disturbed or softened before acceptance shall be reworked and retested at the Contractor's expense.")

c.sub("What must be in hand before anything is built on this fill")
req = [
    ("1", "D1557 Method C test (maximum dry density and optimum moisture) on the material actually placed. Test a representative sample from the stockpile north of Block C and/or the in-place pad, together with gradation, Atterberg limits and USCS classification, to show it meets Art. 2.1 (SM/SW-SM, at most 12% passing No. 200, PI at most 6). If the material does not meet Art. 2.1, the pad is non-conforming material, to be removed and replaced. If it is shown to be identical to the Larchwood Pit material, Vantree must document the correspondence against P04 in writing.", "Vantree (T. Brennard, PE); sampling access by Rowan Bay"),
    ("2", "Thelbridge letter TPM-25-079 (RFI 079 stockpile approval) and the gradation retest it made a condition, plus a submittal for the stockpile source under Art. 1.5.A.1-2 and a Block A placement and compaction plan under Art. 1.5.A.3.", "Rowan Bay (S. Kendrow) to submit; Thelbridge (R. Nimkar) to retrieve TPM-25-079 from file"),
    ("3", "Rework of Lift 6 at FD-14 (Grid B-3) and FD-17 (Grid G-2), and at any other location that fails once Item 1 sets the denominators. Scarify, moisture-condition into the 3.4.B range (Art. 3.3.B) and recompact, at the Contractor's expense (Art. 3.4.C.1). Retest by Vantree to meet BOTH criteria, with the probe or test depth covering the full compacted lift thickness of about 7.2 in (Art. 3.3.C). Area of rework to be defined around each failing test location; no averaging (Art. 3.4.C.3).", "Rowan Bay (M. Whitfield); retest by Vantree"),
    ("4", "SF-26-0708 reissued (or superseded) against the Item 1 D1557 Method C denominators. For each location it must give the denominators, percent compaction, moisture deviation from optimum, and an accept/reject against 3.4.B, with the issue date and time (Art. 1.5.B.1, 3.7.B). Vantree to confirm whether Lift 6 was complete over the full 11,400 sf when tested.", "Vantree (T. Brennard, PE); Rowan Bay to confirm placement status"),
    ("5", "Field density reports FDR-BA-01 to FDR-BA-05 for Lifts 1-5, each showing that the lift was tested and accepted (density AND moisture, against D1557 Method C for the placed material) before the next lift was placed (Art. 1.6.B). Where they used another basis, recompute them against Item 1. If they cannot be produced, or do not demonstrate compliance, Lifts 1-5 cannot be accepted. They must then be verified by supplemental full-depth testing (test pits through each lift) or removed and replaced, as directed in writing by Thelbridge with the EOR copied.", "Vantree / Rowan Bay"),
    ("6", "Thelbridge memo TPM-26-063 (proof-roll acceptance, 06/18/2026) and the 06/19/2026 test-strip record, with its density and moisture results and the Proctor used (Art. 1.6.A, 3.2.B, 3.4.A). If the strip was judged against D698 or P04, its demonstration must be re-evaluated against Item 1.", "Thelbridge (R. Nimkar) / Vantree / Rowan Bay"),
    ("7", "Evidence that Lift 5 was re-checked or retested after the 06/30-07/02 rain and the 8-day exposure (Art. 3.8). Otherwise, verification as in Item 5.", "Rowan Bay / Vantree"),
    ("8", "Gauge-operator radiation-safety training and ASTM D6938 competency record for J. Rennick (Art. 1.4.B).", "Vantree"),
]
c.table(["#", "Required before any construction on the pad", "By"], req, widths=[0.3, 5.1, 1.5])
c.para("When Items 1-8 are received, Thelbridge (Materials/QA) will open a new register item for the resubmission and re-evaluate every Lift 1-6 test against the denominators established for the placed material and issue a new acceptance record. "
       "Rework covers every location and lift that fails on that basis. Locations and lifts shown to comply are not reworked.")

c.sub("Corrections, notices and distribution")
for t in [
    "Contractor pour-readiness notice of 07/14/2026, item (b): the statement 'all four tests exceed 95% requirement' is incorrect as an acceptance statement. SF-26-0708 does not demonstrate compliance with Art. 3.4.B.",
    "RFI 125: answered by Finding 4.14. The moisture window binds independently at every test location (Art. 3.4.B, 3.4.D; Register Item 027). Thelbridge to close RFI 125 with this response. RFI 065 and RFI 118 responses are to be corrected as noted in Findings 4.7 and 4.11.",
    "07/20/2026 Owner status (directive 07/06/2026): Item 054 is reported as CLOSED - REJECTED. The fill is not accepted. It is not a condition of the 07/22/2026 Level-3 hold-point (Register SCHEDULE), but it holds the slab-on-grade work on the Block A pad.",
    "This record goes to the Owner, R. Marlbeck (Thornbury State University), with copies to the Contractor, S. Kendrow and M. Whitfield (Rowan Bay), and the EOR, G. Nash PE (Calloway Braddock), per Minutes 026 item 26.4.3. Distribution Lists 5.3 and 5.4 add T. Brennard PE (Vantree), T. Kilbray (Kelbrook), R. Nimkar and A. Vance (Thelbridge). Rework is at the Contractor's expense, and Rowan Bay is to notify Vantree lift by lift before retesting (Art. 1.4.A).",
]:
    c.bullet(t)

# ---------------- signature ----------------
def replace_text(label, new):
    p = find(label)
    for r in p.runs: r.text = ''
    p.runs[0].text = new
replace_text('Name', 'Adrian Vance - Signed by (Register Owner; signatory on all Thelbridge verifications)')
replace_text('Title', 'Project Engineer (Structural/Geotechnical), Owner\'s Representative. Prepared by: Karen Tarbray, Materials / QA Reviewer')
replace_text('Date', '07/16/2026')

doc.core_properties.title = 'Materials Acceptance Record - Item 054 - Block A Slab-on-Grade Fill Compaction SF-26-0708'
doc.core_properties.subject = 'Birchwood Village Expansion Package A - Verification Register Item 054 - REJECTED'
doc.core_properties.author = 'Karen Tarbray'
doc.save(OUT)
print('saved', OUT)
