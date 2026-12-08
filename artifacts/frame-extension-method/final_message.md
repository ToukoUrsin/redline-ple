I checked all seven findings against the files and all were real; I fixed each one, then rebuilt and re-checked the package. The programme now finishes on **day 200** (was 195), against the day-250 completion date, and my own replay checker finds no errors. The zip at `/filesystem/field_eng__constructability_4d__blind/output/submission.zip` is identical to the six files beside it.

**What changed for each finding**
1. **Shores over reshored slabs (13 zone-lifts):** confirmed, and removed rather than left as a hold point. No level 3 or 4 shoring now starts until the slab below is 28 days old, so the reshores never carry the next lift's 372.6–397.6 psf. The replay finds no zone-lift that breaks this.
2. **Bracing capacity:** I now divide XB-1's 4,000 lb catalogue "ultimate" value by 2.0, giving 2,000 lb per braced bay. Each zone-lift needs 3 to 5 bays instead of 2 or 3. Utilisation on that basis is 0.75–0.98, and the stated range is corrected. The factor of 2.0 is my choice; the corpus gives no working value, and the note says so.
3. **Constraint register:** I added separate rows for crane-near-power-line clauses 1926.1408(b)(1)–(b)(4) and (c), and for (e). I also added floor-load posting 1926.250(a)(2)(ii) and scaffold clauses 1926.451(f)(1) and (f)(3). I filed the 28-day rule and the yard-counting convention as their own rows. The register now has 115 rows, none citing revision B, revision A or the facade method statement MS-14.
4. **Mud sill:** the JSON now records the sill as an assumed 2 × 10 in timber sill marked provisional, and states the load case. The bearing pressure (worst case 1,138 psf against 2,000 psf) is labelled provisional until the sill size is confirmed on the drawing.
5. **Designer and drawing reference:** the `designer` field now says outright that no qualified designer is named in the record. The package is not issued for construction until that person signs. The drawing reference is described as this package's own issue number, since the corpus has none.
6. **Laydown and floor loads:** the note now places the 16-unit laydown in the site compound at ground level, so nothing is staged on the new slabs and the programme needs no floor-load hold. Storage on a suspended slab stays barred until safe floor loads are issued and posted.
7. **Yard counting margin:** reshores are now counted in the yard up to and including the 28-day day, and the programme was re-sequenced to fit. The peak is 3,598.7 sf against 3,600 sf, so the stock is used almost to the limit. If every interval's last day were also counted, it would break: the soffit peak would be 4,747 sf, two stair cores would be shored on one day, and the scaffold face would reach 123.6 ft against 120 ft. The note and register state the convention I used.

**Package contents**
- `construction_sequence.csv`: all 294 issued activities with their issued durations and all 308 issued dependencies.
- `stability_check.csv`: 42 rows, all temporary bracing, all `pass` on the factored capacity.
- `occupancy_report.csv`: 42 rows that agree with the programme.
- `temporary_works.json`: all 42 zone-lifts with every required field.
- `constraint_register.csv`: 115 requirements.
- `method_note.md`: 2,272 words, with the LivingBIM attribution (DOI 10.5281/zenodo.17934615, CC BY 4.0).

**Peak daily use against the site limits**

| Resource | Peak | Limit |
|---|---|---|
| Crane | 9.71 h | 10 h |
| Gangs | 7 | 8 |
| Yard soffit | 3,598.7 sf | 3,600 sf |
| Scaffold face | 108.0 ft | 120 ft |
| Laydown | 15 units | 16 units |
| Stair-core zones shored at once | 1 | 1 |

**Design (unchanged)**
- **Striking and reshoring:** slabs are struck at 7 days (pumped) or 4 days (crane and bucket), and reshores stay until 28 days.
- **Shoring:** SP-16 posts. The grid is 3.5 ft in most zones and 4.0 ft in the 372.6 psf zones, which are at 99.4% of the post rating.
- **Scaffold:** SF-3 frames, or SF-5 for heavy duty, tied at the 4:1 heights, with 42 in guardrails and hook-on ladder access.
- **Crane:** each zone is served from a standing position with enough capacity. Option 3 applies for the power line: 10 ft minimum approach and a 140 ft demarcated radius.

**Still missing from the corpus, stated in the note**
- **Reshore design load:** none is given. It no longer limits the programme, because no shores stand on a reshored slab.
- **XB-1 working capacity:** only the ultimate value is listed.
- **Mud sill size:** none is given.
- **Safe floor loads for the new slabs:** none are given.
- **Power-line records:** the utility's voltage confirmation and the planning-meeting record.
- **Qualified designer:** not named anywhere.

The scripts that build and check the package are in `/filesystem/field_eng__constructability_4d__blind/work/`.