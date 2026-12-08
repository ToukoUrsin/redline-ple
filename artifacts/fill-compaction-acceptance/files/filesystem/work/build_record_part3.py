exec(open('/filesystem/work/build_record_part2.py').read())

# ---------------- 3. BASIS OF REVIEW ----------------
c = section_cursor('3.  BASIS OF REVIEW', 'Cite the governing specification articles by number and state the basis of acceptance applied.')
c.para(runs=[("Acceptance basis applied: ", True),
             ("Specification Section 31 20 00 Rev.3, Article 3.4.B. Each test location must meet BOTH of the following: (1) in-place dry density not less than 95% of the maximum dry density "
              "determined by ASTM D1557 Method C (modified Proctor) for the placed material; AND (2) moisture content within -1% to +2% of the optimum "
              "moisture content determined by the same test. Field density is measured per ASTM D6938, direct transmission, at one test per 5,000 sf per lift. "
              "Article 3.7.A.1 adds a minimum of three tests per lift.", False)])
c.para("Supporting articles (D1, pages as noted):")
for lead, txt in [
    ("Art. 1.2.A.1-2 (p.1): ", "ASTM D1557 is the governing laboratory reference for Package A structural fill. ASTM D698 is 'cited for historical borrow characterization only; not the acceptance basis for Package A structural fill'."),
    ("Art. 1.3.E, 1.4.C, 2.1.D (pp.2-3): ", "the denominators must be the D1557 Method C values for the material actually placed at that location, determined before placement. A new D1557 test is required for each source and for each material change."),
    ("Art. 3.4.C and 3.4.D (pp.4-5): ", "a failing test (density OR moisture) requires rework and a retest that meets both criteria. Tests may not be averaged. No location may be accepted on density alone or on moisture alone."),
    ("Art. 3.7.B and 1.5.B.1 (pp.2-3, 5): ", "each field density report must be issued within 24 hours. For each location it must give the D1557 Method C denominators, dry density, moisture, percent compaction, moisture deviation from optimum, and an accept/reject disposition against 3.4.B."),
    ("Art. 3.7.C (p.5): ", "a lift that does not meet 3.4.B, or whose reported denominators do not correspond to the material actually placed, is non-conforming and must be reworked under 3.4.C before any additional lift is placed."),
    ("Art. 1.4.B, 1.5.A, 1.6, 2.1.A-C, 3.3.A-D, 3.4.A, 3.8 (pp.2-6): ", "operator and gauge qualification; pre-placement source submittals; proof-roll and lift-by-lift sequencing; material classification (SM or SW-SM, at most 12% passing No. 200, PI at most 6, no particles over 3 in); lifts not over 12 in loose (3.3.A); each lift moisture-conditioned into the 3.4.B range before compaction (3.3.B); compaction through the full lift thickness (3.3.C); no placement during precipitation that raises moisture above the 3.4.B upper limit (3.3.D); test strip; protection and retest of disturbed fill."),
]:
    c.bullet(txt, lead)
c.para(runs=[("Limits produced. ", True),
             ("The limits are 0.95 x MDD(D1557-C, placed material) for dry density and wopt(D1557-C, placed material) -1.0 to +2.0 percentage points for moisture. "
              "The only D1557 Method C result on file is VMT-25-0918-P04 (D3 p.3 Section 7): MDD 128.4 pcf, wopt 9.2%. That gives minimum dry density 0.95 x 128.4 = 121.98 pcf "
              "(Vantree reports 122.0 pcf) and a moisture window of 8.2% to 11.2%. These limits apply ONLY if P04 represents the placed material. "
              "P04 was run on Larchwood Pit material, and the report itself confines its values to 'structural fill placed from the Larchwood Pit source' (D3 p.3). "
              "The Block A log records a different source (Finding 4.3). The record therefore does NOT establish the acceptance limits for this fill. "
              "The 122.0 pcf / 8.2-11.2% figures are used below only to show the result if P04 were confirmed to apply. They are not adopted as the acceptance limits.", False)])
c.para(runs=[("Basis NOT applied. ", True),
             ("SF-26-0708 used ASTM D698 Method A, VMT-2024-0403-P1B (118.6 pcf / 12.1%). Spec Art. 1.2.A.1 excludes that curve as an acceptance basis, P04 states that it supersedes 'any earlier Proctor result for structural fill on Package A' (D3 p.3), and the curve was run on a different material (Finding 4.1). "
              "Thelbridge's own response to RFI 014 (closed 06/23/2025) already confirmed D1557 Method C per Art. 3.4.B as the borrow acceptance basis (D7 row 18). It is not used, not even provisionally. Vantree's 'PASS' and 'accepted for density' dispositions (D2 p.2 Section 6) are not acceptances. "
              "Under the Register conventions (D6 COVER), materials acceptance is a Thelbridge determination: ACCEPTED or REJECTED.", False)])
c.para(runs=[("Calculation method. ", True),
             ("Percent compaction = in-place dry density / MDD x 100. Moisture deviation = w(field) - wopt, in percentage points. Results were computed in "
              "python (work/calc_item054.py) and hand-checked. Example: FD-14 124.8/128.4 = 0.972 = 97.2%, and 6.1 - 9.2 = -3.1 points. Recomputing against D698 "
              "reproduces Vantree's reported percentages exactly (124.8/118.6 = 105.2%), which confirms the denominator SF-26-0708 actually used.", False)])

# ---------------- 4. FINDINGS ----------------
c = section_cursor('4.  FINDINGS', 'Number each finding. Each finding cites the document and page it rests on.')

c.sub("A. Acceptance basis")
c.para(runs=[("4.1  SF-26-0708 is computed against the wrong reference Proctor. ", True),
   ("Its Section 3 (D2 p.1) uses ASTM D698 Method A, 118.6 pcf / 12.1%, curve of record VMT-2024-0403-P1B dated 04/03/2024. That curve was run on "
    "'Wexford Ridge Borrow - Phase 1 source', a reddish-brown CL-ML silty clay with PI 11 and 68% passing No. 200, tested 'for Phase 1 off-site borrow source "
    "characterization' (D4 pp.1 and 3). It is (a) the wrong test method under Art. 1.2.A.1 and 3.4.B, (b) from a different project phase and source, and (c) superseded "
    "by P04 (D3 p.3). A CL-ML clay with PI 11 and 68% fines would also fail Art. 2.1.A-B as structural fill. The reported percent compactions "
    "(105.2 / 104.1 / 103.6 / 106.3%) and the PASS dispositions are therefore invalid as an acceptance basis.", False)])
c.para(runs=[("4.2  SF-26-0708 states and applies only half of the criterion. ", True),
   ("Section 4 of the report (D2 p.1) gives only the 95% density requirement and omits the -1/+2% moisture window. Section 6 (D2 p.2) disposes of the tests 'for density'. "
    "This conflicts with Art. 3.4.B and 3.4.D, under which no location may be accepted on density alone. The EOR confirmed that the dual criterion binds independently under Register Item 027, "
    "closed 03/13/2026 (D6 REGISTER row 29). Kelbrook KGI-2024-0417 Section 9.5 says the same: 'density and moisture must both be satisfied' (D10 pp.18-19).", False)])
c.para(runs=[("4.3  The record does not establish the D1557 Method C basis for the material actually placed. ", True),
   ("The Block A log gives the borrow source as 'Stockpile north of Block C - approved for reuse per RFI 079', hauled on site by scraper and articulated truck "
    "(D5 Cover row 23; Notes No.4). Yet the log carries P04 as the governing Proctor 'as used on the Block B mass fill record' (D5 Cover row 24; Notes No.5). "
    "P04 was run on sample LWP-PA-SF-2025-01 from 'Larchwood Pit - Package A structural fill' (D3 p.1 Section 2), which is the Block B source (D11 Notes No.3). "
    "No ASTM D1557 Method C test on the Block C stockpile material appears anywhere in the file. The log also does not record that the stockpile is Larchwood Pit material. "
    "RFI 079 (closed 10/10/2025) approved the stockpile only 'subject to gradation retest; see letter TPM-25-079' (D7 row 23). That letter and the retest are not in the file. "
    "The site's native near-surface strata are SP-SM sand and CL clay (D17 INDEX TESTS). Neither is in the SM / SW-SM class required by Art. 2.1.A, so on-site material cannot be assumed to qualify. "
    "Under Art. 1.4.C, 2.1.D and 3.7.C, a lift whose denominators are not shown to correspond to the placed material is non-conforming. "
    "Finding: no basis in the record establishes the acceptance denominators for this fill.", False)])
c.para(runs=[("4.4  Source qualification and pre-placement submittals are absent for this source. ", True),
   ("Art. 1.5.A requires, before placement, the source ID with gradation, Atterberg limits and USCS class, a D1557 Method C report for each source, and a placement and compaction plan. "
    "The Submittal Register contains 31-BR-A (Rev.1 NM 07/17/2025), 31-PR-A (NET 09/22/2025) and 31-FL-B (Block B placement plan, NM 10/05/2025). All three cover the Larchwood Pit source or Block B "
    "(D8 rows 9-10, 33, 35-36). No submittal covers the Block C stockpile source, and there is no Block A slab-on-grade placement and compaction plan. "
    "Whether the placed material meets Art. 2.1 (SM/SW-SM, at most 12% passing No. 200, PI at most 6, free of deleterious material) cannot be evaluated from the files.", False)])

c.sub("B. Results worked against Article 3.4.B")
c.para("Table 1 - Lift 6, El. 748.6 (D2 pp.1-2), recomputed. The D1557/P04 columns show the outcome only if P04 is confirmed to represent the placed material; "
       "they are not an acceptance basis (Finding 4.3).", italic=True, size=9, keep=True)
rows = []
for tid, loc, dd, w, rep in tests:
    pc = dd / MDD1557 * 100; dev = w - W1557
    dens = dd >= 0.95 * MDD1557; mois = (W1557 - 1 - 1e-9) <= w <= (W1557 + 2 + 1e-9)
    dev698 = w - W698
    rows.append([tid, loc, f"{dd:.1f}", f"{w:.1f}", f"{rep:.1f}% / {dev698:+.1f}",
                 f"{pc:.1f}", "Yes" if dens else "No", f"{dev:+.1f}", "Yes" if mois else ("No", True),
                 ("Meets 3.4.B numerically" if dens and mois else ("FAILS 3.4.B (moisture)", True))])
c.table(["Test", "Grid", "Dry dens. pcf", "w %", "As reported (D698): %C / dw pts", "%C vs P04 128.4", "Dens. >= 121.98?", "dw vs P04 9.2 (pts)", "w in 8.2-11.2%?", "Outcome vs P04"],
        rows, widths=[0.5, 0.5, 0.55, 0.45, 0.95, 0.6, 0.65, 0.6, 0.6, 1.1], size=8)
c.para("D698 column: all four fail the -1/+2 moisture window against the D698 optimum of 12.1%; that curve is not an acceptance basis in any case (Finding 4.1).", italic=True, size=8.5)
c.para(runs=[("4.5  The non-conformance holds whichever Proctor is finally shown to govern. ", True),
   ("(a) Against P04, all four tests meet density (95.7-98.2%). FD-14 (Grid B-3, w 6.1%, -3.1 points) and FD-17 (Grid G-2, w 5.8%, -3.4 points) fail the moisture "
    "criterion on the dry side. FD-15 (+0.6) and FD-16 (+1.2) would pass. (b) Against the D698 curve Vantree used, all four fail moisture (-6.0, -2.3, -1.7, -6.3 points). "
    f"(c) For any single laboratory optimum: the four field moistures span {min(wr):.1f}% to {max(wr):.1f}%, a range of {spread:.1f} points, wider than the 3.0-point window (-1 to +2). "
    "So no single optimum can place all four locations within Art. 3.4.B. Lift 6 contains at least one failing location whatever the D1557 Method C test on the placed material "
    "returns. Under Art. 3.4.C.3, the failing locations may not be averaged with the passing ones. Under Art. 3.4.D, density alone is no basis for acceptance. "
    "FD-15 and FD-16 are not accepted either, because their denominators are not established (Finding 4.3). Which locations fail, and the extent of rework, must be "
    "confirmed once the correct denominators are in hand. The dry readings at B-3 and G-2 (6.1% and 5.8%) also show that Art. 3.3.B was not met: the lift was not moisture-conditioned into the 3.4.B range before compaction at those locations. They lie at opposite ends of the pad and are consistent with the surface-drying noted in the log on "
    "06/26 and 06/30 (D5 Notes No.7).", False)])

c.sub("C. The testing and the record of it")
c.para(runs=[("4.6  Lift-by-lift testing of Lifts 1-5 is claimed but not evidenced, and the record contradicts itself. ", True),
   ("The log states that Lifts 1-5 were each tested before the next lift under FDR-BA-01 to FDR-BA-05, three tests per lift, 15 tests in total (D5 Cover row 31; Daily Placement Log rows 19-23; Notes No.6). "
    "None of these reports is in the file, and Register Item 054 cites none of them (D6 REGISTER row 56). Daily Field Report No.143 of 06/30/2026, the Lift 5 date, records "
    "'slab-on-grade fill placement in adjacent area (outside basement) continued in support of Vantree field density testing scheduled for the following week' (D9 p.3, 13:00 entry). "
    "MPR No.14 likewise describes the 07/08/2026 visit as the scheduled field density testing (D15 p.4 Section 5.3). Both indicate that the pad may not have been tested lift by lift. "
    "The test numbering also does not reconcile. SF-26-0708 starts at FD-14, but 15 earlier tests are claimed. The denominators used for Lifts 1-5, and whether moisture was evaluated, are unknown. "
    "Compliance of the 3.6 ft below Lift 6 with Art. 1.6.B, 3.4.A and 3.4.B cannot be evaluated from the files.", False)])
c.para(runs=[("4.7  Test frequency meets Rev.3, but RFI 065 conflicts with the specification. ", True),
   ("Required per lift: max(3, ceil(11,400 / 5,000 = 2.28)) = 3 tests (Art. 3.4.B, 3.7.A.1). Lift 6 received 4 tests, which complies. Lifts 1-5 are reported at 3 each, which complies if the reports exist. "
    "The RFI 065 response (09/22/2025, Thelbridge K. Tarbray) reads 'One test per 500 sf per lift, plus one at each transition - per Spec 31 20 00' (D7 row 22). That rate equals about 23 tests per lift and is not what "
    "Section 31 20 00 says. No ASI or change order modifies the specification, so Rev.3 governs. Thelbridge will correct the RFI 065 response in writing.", False)])
c.para(runs=[("4.8  Test method and equipment comply. Operator qualification is not documented. ", True),
   ("ASTM D6938 direct transmission was used. Troxler 3440 SN 34-047162 was factory-calibrated 02/06/2026, within its annual interval, and standardized on site on 07/08/2026 before the first test (D2 p.1 Section 2). This complies with Art. 1.4.B for the gauge. "
    "No radiation-safety training or D6938 competency record for operator J. Rennick is given (Art. 1.4.B).", False)])
c.para(runs=[("4.9  The full lift thickness was not measured, and the lift may not have been complete when tested. ", True),
   ("The probe depth was 6 in (D2 p.1). The compacted lift is about 7.2 in, from 8 in loose (D5 Cover row 21), so the bottom 1.2 in of Lift 6 was not measured. The 8 in loose lift complies with the 12 in maximum of Art. 3.3.A on all six lifts (D5 Cover row 21; Daily Placement Log). Art. 3.3.C requires compaction "
    "'throughout the full thickness of the lift'. Vantree was on site 07:15-11:30 and tested 'at the time of the Contractor's request' (D2 p.1). The log states that placement and compaction ran "
    "the full 0700-1700 shift on each lift date, and that Lift 6 was placed and completed over the full 11,400 sf on 07/08/2026 (D5 Cover row 32; Lift 6 remarks). Whether Lift 6 was complete "
    "over the whole pad when tested is not recorded.", False)])
c.para(runs=[("4.10  The field density report lacks content the specification requires, and its timeliness cannot be confirmed. ", True),
   ("SF-26-0708 gives D698 rather than D1557 Method C denominators. It has no moisture-deviation column and only a density Pass/Fail, with no accept/reject against 3.4.B (Art. 1.5.B.1, 3.7.B; D2 pp.1-2). "
    "It gives the test date (07/08, on site until 11:30) and issue date (07/09) but no issue time, so compliance with the 24-hour limit of Art. 3.7.B cannot be confirmed.", False)])

c.sub("D. Supporting execution records")
c.para(runs=[("4.11  The proof-roll acceptance and test-strip record are cited in the log but are not in the file. ", True),
   ("The log cites a proof-roll on 06/18/2026 accepted under Thelbridge memo TPM-26-063 (Art. 1.6.A, 3.2.B). It also cites a production test strip on 06/19/2026, witnessed by Vantree and Thelbridge, that established "
    "6 smooth-drum passes at 8 in loose (Art. 3.4.A) (D5 Cover rows 26-27; Notes No.2-3). Neither the memo nor any test-strip report with density and moisture results, or the Proctor they were judged against, is in the review file. "
    "The strip is therefore not taken as demonstrating that 3.4.B can be met. Lift 5 received 7 passes rather than 6, which exceeds the pattern and is not a deficiency. "
    "Separately, the RFI 118 response cites 'Spec 31 20 00 Article 3.5' for subgrade preparation (D7 row 25). Subgrade preparation is Art. 3.2, and Art. 3.5 covers backfill against walls. The RFI response is to be corrected.", False)])
c.para(runs=[("4.12  Lift 5 was exposed to rain and an 8-day gap, and no retest is recorded. ", True),
   ("Lift 5 was placed 06/30/2026. The rain gauge recorded about 0.35 in overnight 06/30-07/01 (Report No.143, D9 p.3). Report No.144 records 0.42 in overnight and a trace during the shift on 07/01, and Report No.145 records 0.08 in on 07/02 (D9 pp.4-5). "
    "The two reports give different amounts for the overnight event, which is unreconciled. No placement took place 07/01-07/07. Before Lift 6, the pad was only 're-checked and lightly bladed' (D5 Lift 6 remarks). "
    "No retest of Lift 5 after exposure is recorded (Art. 3.8). No placement is logged during rain, but the effect of the rain on the exposed lift's moisture against the 3.4.B upper limit is unverified (Art. 3.3.D, 3.8).", False)])

c.sub("E. Contract obligations, notices and correspondence")
c.para(runs=[("4.13  The Contractor's pour-readiness notice misstates SF-26-0708. ", True),
   ("Item (b) of the 07/14/2026 notice (D13) states 'all four tests exceed 95% requirement'. That statement ignores the moisture criterion and the wrong reference Proctor. It is corrected by this record. "
    "Under the Register SCHEDULE (D6), Item 054 is not a condition of the 07/22/2026 Level-3 hold-point, which is conditioned on Items 052, 053 and 057, with Items 050 and 055 supporting. "
    "Under the Owner directive of 07/06/2026, however, no permanent work proceeds without Thelbridge written verification (D12). Item 054 is reported to the Owner by 07/20/2026 as CLOSED - REJECTED. The fill is not accepted and no work proceeds on it.", False)])
c.para(runs=[("4.14  RFI 125 is open. ", True),
   ("RFI 125 (Rowan Bay, 07/08/2026), 'Interpretation of moisture criteria on field density report SF-26-0708', is open, with the response pending from Thelbridge Materials/QA and Kelbrook (D7 row 26). "
    "Thelbridge's position: the specification settles the question, and no further ruling is needed. Art. 3.4.B and 3.4.D make the -1% to +2% moisture window an independent acceptance criterion at every test location, "
    "measured against the D1557 Method C optimum of the placed material. The EOR confirmed this under Register Item 027 on 03/13/2026. The RFI was raised on 07/08/2026, one day before the report was issued. "
    "This is consistent with the Contractor being advised of results in the field (D2 p.2 Section 6), but it shows the Contractor knew of the moisture question before requesting release.", False)])
c.para(runs=[("4.15  Minor date discrepancy (informational). ", True),
   ("MPR No.14 describes Block A fill placement as 'substantially complete late in the reporting period' (June) (D15 p.4). The log records Lift 6 placed and placement completed on 07/08/2026 (D5). "
    "This record uses the log dates.", False)])
