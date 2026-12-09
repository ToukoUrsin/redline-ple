The checking engineer was right, and I've fixed it. The drawing reference "TW-FX-001 rev C0" was invented: no temporary-works drawing number appears anywhere in the corpus. The rebuilt `submission.zip` no longer contains "TW-FX", and my own programme check still passes with no breaches.

**What I changed:**
- **`temporary_works.json`:** `drawing_reference` now says the number is not recorded in the corpus. It is to be assigned and confirmed by the temporary-works designer at issue, under TWP-09 6.5 and 29 CFR 1926.703(a)(2).
- **`method_note.md`:** it now says the drawings those two clauses require do not exist in the record. The rule that they be held at the jobsite is therefore **not yet met**. No shoring or scaffold erection may start until the drawings are issued and on site. The drawing number is also added to the list of open items.
- **`submission.zip`:** rebuilt with all six files.

**The package:**
- **Programme:**
  - It covers all 294 issued activities across the 42 zone-lifts, with the issued IDs and durations. Finish equals start plus duration, and every issued dependency is kept.
  - It finishes on **day 199**, against the day-250 contract date.
  - Peak daily use stays inside every site limit:

    | Site limit | Peak | Limit |
    |---|---|---|
    | Crane hours per day | 9.38 | 10 |
    | Gangs | 6 | 8 |
    | Yard shoring, including reshores | 3,593.5 sf | 3,600 sf |
    | Yard scaffold face | 118.9 ft | 120 ft |
    | Laydown | 15 units | 16 |
    | Stair-core zones shored at once | 1 | 1 |

  - The yard shoring stock is the limit that governs. The total price is 42,499 units, of which 26,715 are temporary works.
- **Striking:** every slab is struck early, at 7 days (bands A–D) or 4 days (bands E–G). Reshores at 8 ft centres go in on the strike day and stay until pour plus 28 days.
- **Temporary works:**
  - **Shoring:** SP-16 posts at 4.0 or 3.5 ft centres. The largest load is 5,962 lb against 6,000 lb rated.
  - **Scaffold:** SF-7 throughout, because on the 7 ft-bay systems the 10 ft planks would overhang the end support by too much. The duty class is heavy, medium or light depending on how concrete is placed and whether the floor below is occupied. Ties are at 26 ft (L3, L4) and 52 ft (L4), guardrails at 42 in.
  - **Bracing:** 2–3 bays of XB-1 cross-bracing per zone-lift. The 2% notional lateral load governs everywhere.
  - **Crane:** every zone has at least 1.18 times its heaviest pick. Near the 34.5 kV line, Option 3 applies: 10 ft minimum approach and a 140 ft demarcated radius.
- **Stability check and occupancy report:** 42 rows each, all passing. The occupancy figures match the programme exactly.
- **Constraint register:** 86 rows. None cites TWP-09 rev B, baseline programme rev A or MS-14, which are not in force or outside this package.
- **Method note:** about 3,970 words, covering which document governs, the striking method, the governing check per zone-lift, the margins and the LivingBIM CC BY 4.0 attribution.

**Open items the record cannot settle:**
- **Designer:** no temporary-works designer is named in the corpus; the name must be added at issue.
- **Drawing number and drawings:** these are absent too. The designer must issue them before any erection, because the jobsite-drawings requirement is unmet until then.
- **Reshore load:** no reshore design load is given. Carrying the full slab weight at 8 ft centres would put 20,006 lb on each reshore against 6,000 lb rated. The designer must confirm the load before the first strike on day 10.
- **Mud sill size:** not given. I assumed a 2×10 board, 9.25 × 24 in, which gives a worst bearing of 1,064 psf against the 2,000 psf limit.
- **Crane operations stay on hold** until the 29 CFR 1926.1408(b) power-line precautions are recorded: planning meeting, non-conductive tag lines, warning line, and an alarm or spotter.

Files are in `/filesystem/field_eng__constructability_4d__blind/output/`:
- submission.zip
- construction_sequence.csv
- stability_check.csv
- occupancy_report.csv
- temporary_works.json
- constraint_register.csv
- method_note.md