I checked all ten findings against the drawings and specs. Nine were real and are fixed; the tenth (manual stations) is now flagged in the files rather than changed. `submission.zip` has been rebuilt and the bill now totals **$18,090.14** (was $18,275.62).

I re-opened the rebuilt zip and re-ran my checks. Each type's total agrees between `takeoff.csv`, `locations.csv` and the bill. Every unit price matches its price-list band, and every purchase covers the 5% spare in whole cartons. `register.csv` has 32 rows, one per clause.

**Count changes**
- **Addendum 02 (finding 1):** the addendum deletes "the duplex receptacles" in the clouded area. The schedule describes R1, R5 and R6 all as duplex receptacles, so I now delete everything of those types inside the cloud: 3 R1, 4 R5 and 1 R6. The junction and pull boxes inside it are not receptacles and stay. The 2 added quadraplex receptacles (R2) go at the first and second deleted positions from the south. One is on the south masonry wall and one is in the damp vestibule.
- **Exit-door strobe at D-02:** this finding wasn't raised, but checking the door tags showed my earlier location was wrong. The door is in the two-hour partition near the north end, so its strobe moves from bay A1 to bay D1. It is still rated two-hour, so no count or price changes.

**Final quantities (232 devices)**

| Mark | Qty | Mark | Qty |
|---|---|---|---|
| R1 | 47 | J1 | 38 |
| R2 | 8 | P1 | 6 |
| R3 | 7 | F1 | 12 |
| R4 | 6 | F2 | 3 |
| R5 | 28 | F3 | 3 |
| R6 | 3 | F4 | 6 |
| R7 | 8 | F5 | 30 |
| R8 | 0 | D1 | 27 |
| F6 | 0 | | |

All 28 R5 now come from keyed note 2, since every drawn R5 was deleted.

**Item and pricing change**
- **Notification voltage (finding 3):** the only visible-only strobe in the catalogue is 120 V, so F2 now uses the 120 V buzzer-strobe instead of the 24 V horn-strobe. No document states the voltage, so this needs an RFI to confirm.

**Problems now flagged as open items for the engineer (basis.md section 6A)**
- **Quadraplex receptacles (finding 2):** the catalogue has no quadraplex device and no two-gang ring. The bill carries two duplex devices under a one-device ring as the nearest available items. That does not meet the spec, so the R2 assemblies are on hold pending an RFI or substitution.
- **Emergency receptacles (finding 6):** the schedule calls for red, but the only duplex device in the catalogue is white. The 3 R6 are on hold for a red substitute.
- **Damp locations:** the catalogue has no damp-listed box and no extra-duty while-in-use hood, so the damp box assemblies are on hold for a substitution request.
- **In-row cooling units (finding 4):**
  - The equipment schedule A-601 says 12, but the plans show 24 units, all tagged CRAH.
  - A-601 was never revised, while the units were added in revision 2 of the plans, and A-601 itself refers to the plan for locations.
  - I carry 24 and have asked the engineer to correct A-601.
- **Manual stations (finding 5):**
  - The 3 drawn stations sit near doors D-02, D-04 and D-05.
  - Exit door D-01 has none. No note requires one, so I carry the 3 drawn and do not invent a fourth.
  - The missing station, and whether the drawn stations are within the required 1.5 m of their doors, go to the fire-alarm designer by RFI. The sheets give no scale to check that distance.
  - If a station is added, F3 becomes 4.
- **Addendum acknowledgement (finding 7):** Addendum 02 was received and applied. Acknowledging it on the bid form is still outstanding and is the bidder's to sign.
- **Grounding conductor (finding 8):** the catalogue marks it as a project allowance but the price list does not. I priced it at its list rate and recorded the mismatch.
- **Note numbers (finding 9):** the sheets number the match-line and enlarged-plan notes 3 and 5; the manual calls them 2 and 4. The content is the same, and the register and basis now cite both.

**Output folder (finding 10):** the extracted `sub/` copy has been removed. The output folder now holds only `submission.zip` and its existing `.keep` placeholder file.

Files are in `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/`:
- `submission.zip`, containing:
  - `takeoff.csv`
  - `locations.csv`
  - `bom.csv`
  - `register.csv`
  - `basis.md`