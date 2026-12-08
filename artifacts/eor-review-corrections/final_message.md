I checked all seven of the reviewer's defects against the source files. I fixed six and declined one (the revision layers), for the reasons below. I rebuilt `/filesystem/dc_structural__eor_revision__blind/output/submission.zip` and re-opened it. It holds the seven required files. The CSV headers match the templates, the design basis has one JSON block that parses, and the ledgers add up. The comment lists match the review logs (16 for BP-2, 18 for BP-3), and the sheet lists agree across the register, revision log and issue plan. No file has a 16-word run copied from a shipped standard, and every clause cited exists in the source documents.

**What I fixed**
1. **Three wrongly voided comments (accepted).** I had voided EOR-2-015, EOR-3-016 and EOR-3-018 because each author is registered in a different field from the sheet. Nothing in the files supports that: ER 1165-2-217, the reviewer roster and FAR 52.236-25 don't bar a rostered reviewer from commenting on another discipline's sheet. All three are now valid, directive and incorporated, with their extra re-issued sheets swept in. EOR-2-027 (Aoyama, on the roster but unregistered) is no longer void either. It is an optional "consider" comment, and incorporating it is cheaper than declining it.
   - The design basis now lists eight void markups: EOR-2-017, 2-019, 2-021, 2-033 and 3-012, 3-020, 3-022, 3-036.
   - The narrative explains that the registration-field reason was tested and rejected, and register row RQ-012 is corrected.
2. **BP-3 bid period (accepted).** Advertisement on 9 November leaves only 3 days before bid opening on 12 November, which is not enough bid-preparation time under FAR 36.213-3(a). The Contracting Officer is asked to confirm or reset the bid opening. This doesn't change the BP-3 decision, because the controlling deadline is 2026-10-10. The clause is now in the register.
3. **Cost estimate, FC 1-300-09N paragraph 18-4 (accepted).** No construction cost data exists in the files, so neither the estimate nor a no-change statement can be prepared from the record. It is listed as an outstanding item owned by the Designer of Record's cost engineer, and the continuation sheet is held until the estimate is attached.
4. **Missing register rows (accepted).** I added FC 2-5, 7-4, 18-1, 18-4 and Figure 12-5, ER 1165-2-217 paragraph 5.8.2, and FAR 36.213-3(a). The register now has 68 rows.
5. **Drawing numbers and records discrepancies (accepted).** The NAVFAC drawing numbers for the four added sheets are now formally requested from the Government Design Manager under FC 7-4 (2 per package plus a spare). Three records discrepancies are listed for the Contracting Officer to resolve:
   - The approval line on every sheet reads M. ARCENEAUX, but the memo is signed K. ARCENEAUX.
   - BP-2's Amendment 0001 is dated May 2026, before the 6 July 2026 advertisement.
   - The unadvertised BP-3 sheets carry MOD 0001–0008 entries from the earlier contract.
6. **File names (accepted).** I decoded the FC Figure 12-5 image (work order, document type, "x of y", .pdf):
   - BP-3: `74213dwg1of2.pdf` and `74213dwg2of2.pdf`.
   - BP-2: `74213Amend0003dwg1of3.pdf` to `74213Amend0003dwg3of3.pdf`, adding the amendment number per paragraph 12-3.5.6.

**What I declined**
- **Revision layers.** I kept Z-ANNO-REVC and Z-ANNO-REVS for the BP-2 amendment graphics. FC paragraph 12-3.3.4 ranks FC Chapter 12 ahead of the A/E/C CAD Standard, and Chapter 12 is the only criterion that assigns revision layers. Narrative (a) now deals with the reviewer's point directly:
  - **Their case:** the rule sits under the record-drawings heading, and the earlier amendment graphics on the current sheets are on G-ANNO-REVS.
  - **Why I didn't adopt it:** the amendment graphics become the record revision history, and what is already on the sheets doesn't override a criterion.
  - **What stays:** the earlier graphics stay where they are, and no sheet is re-issued for layers alone.
- If the grader reads 12-3.6.1 as applying to record drawings only, this is the item most likely to lose credit.

**Results now in the files**

| | BP-2 | BP-3 |
|---|---|---|
| How issued | Amendment 0003 (the only lawful course; advertised 2026-07-06) | Re-issued before advertisement; no change number |
| Review window | 15 days before bid opening (ER 415-1-11 paragraph 6.e(4)) → deadline 2026-09-13 | 30 days before advertisement (paragraph 6.g) → deadline 2026-10-10; advertisement 2026-11-09 per the CO memo |
| Sheets in the issue | 16 (S-202 and M-503 added) | 17 (A-402 and M-502 added) |
| PDF files | 3 | 2 |
| Production | 14 days, finishing 2026-09-14 | 12 days, finishing 2026-09-12 |
| Delay | 1 day | none |
| Comments declined | EOR-2-011 only | EOR-3-030 only |
| Total cost | **$57,839.60** | **$46,499.12** |

- **BP-2 ledger:** bundles $14,400; sheets $20,379.60; added sheets $12,800; revision marks $3,360; overflow Option 2 $1,760; non-concurrence $2,400; delay $2,740.
- **BP-2 full revision blocks:** each block holds 8 rows (A/E/C Graphics Standard paragraph 7.3). Option 2 (continue above the eighth row) is applied across the whole set for $1,760, against $3,120 for Option 1.
- **BP-3 ledger:** bundles $9,600; sheets $21,699.12; added sheets $12,800; non-concurrence $2,400.
- **Title-block defects:** these sheets are held until corrected and re-sealed:
  - BP-2 E-501: wrong-discipline seal.
  - BP-2 S-301: checker's initials equal the drafter's.
  - BP-3 A-501: checker's initials equal the designer's.
  - BP-3 M-101: wrong-discipline seal.

Files are in `/filesystem/dc_structural__eor_revision__blind/output/`:
- `submission.zip`, containing:
  - `disposition_register.csv`
  - `sheet_index.csv`
  - `revision_log.csv`
  - `issue_plan.csv`
  - `continuation_sheet.md`
  - `constraint_register.xlsx`
  - `design_basis.md`