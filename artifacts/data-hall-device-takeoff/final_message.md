I checked all seven findings against the source documents and fixed each one. Four were wording errors and three were missing statements; six are fixed as suggested. The cooling-unit finding turned out to rest on a wrong assumption, so I closed it on different grounds. I reopened `submission.zip` afterwards and reran my consistency checks, and they all pass. No device count, condition, quantity or price changed, so the **basket total is still $17,725.07** (buying with spare and full cartons comes to $19,827.12).

**What I changed, finding by finding**
1. **Manual station (F3) height:** corrected. The device and mounting schedule E-002 gives 1067 mm, not 2286 mm. Both the basis and the register now say 1067 mm to the device centre.
2. **Price bands:** the wording was wrong, though the prices were right. The basis and register now say each line is priced on its own quantity breaks from the price list, using the required quantity. They also note the conflict with the manual's generic 1–24 / 25–99 / 100+ bands. The price list states that each line's own breaks apply, so those govern.
3. **Ring for the quad receptacle (R2):** a real gap. The catalogue has only one-device rings and no two-gang ring. I carry the one-device ring only as the nearest catalogue item and say plainly that the R2 stud-wall assembly is not compliant. The two-gang ring and the quad receptacle itself are listed for an RFI.
4. **Damp locations:** a real gap. The catalogue has no box listed for damp or wet use, no gasketed plate and no while-in-use hood. All three are now listed for an RFI, and the basis says the damp assemblies are incomplete until they are supplied.
5. **Cooling-unit count:** the reviewer was right that I hadn't closed it, but wrong about the dates. A-601, A-101 and M-101 all carry the same revision 2, dated 2026-07-27, so "latest issue governs" cannot decide between them. The record settles it another way: the A-601 schedule places in-row units "PER A-101", and the brief says a keyed-note quantity comes from geometry on another sheet. So the A-101 count of 28 governs, and the question is closed. The basis no longer frames 28 as provisional, and the RFI is kept only as a courtesy.
6. **Missing statements:** added. Receipt of addendum 02 must be acknowledged on the bid form. The manual station, both smoke-detector lines and the duct-detector installation line are priced as project allowances. NFPA 70 is not in the folder, so the manual's restatement of its clauses governs.
7. **Product choices:** now explained.
   - **F2:** I chose the 24 V horn-strobe as the combination audible-visible appliance (spec 28 31 76 §2.1). No document gives the notification circuit voltage, and the only visible-only strobe in the catalogue is 120 V. So the F2 choice is flagged for an RFI.
   - **R7:** I chose the recessed steel floor box because the schedule mounts R7 in the access floor and spec 26 05 33 §2.6 calls for a recessed floor box there. The on-grade box is for slabs and does not suit.

**Results (unchanged)**

| Type | Qty | Type | Qty | Type | Qty |
|---|---|---|---|---|---|
| R1 | 52 | R7 | 8 | F2 | 4 |
| R2 | 8 | R8 | 0 | F3 | 3 |
| R3 | 8 | J1 | 38 | F4 | 6 |
| R4 | 6 | P1 | 6 | F5 | 30 |
| R5 | 32 | F1 | 12 | F6 | 0 |
| R6 | 4 | | | D1 | 26 |

- **Addendum 02** (2026-08-07) governs over E-201 revision 2 (2026-07-27). It deletes 4 duplex receptacles in the clouded area and adds 2 quad receptacles. Two symbols in that area match the R5 symbol, not R1, so the addendum does not remove them.
- **Devices required only by keyed notes:** 12 strobes (F1), 28 weather-resistant receptacles (R5) and 6 floor boxes (R7). Two more floor boxes are drawn on the enlarged plans 5–8 m from the nearest PDU, so I counted them separately.
- **Still unpriced and open for an RFI:** the quad receptacle, the two-gang ring, the damp-location box and gasketed plate, and 36 while-in-use hoods (no line is carried for the hoods). The F2 appliance voltage also needs confirming.
- **Eight symbols not in the legend** carry no quantity and are listed with sheet, grid bay and location.

**Checks run on the zip:** the takeoff totals match `locations.csv`. Every bill line equals device count times its use in the assembly, at the correct band rate. Every purchase covers the requirement plus 5% spare in whole cartons. The register has one row for each of the manual's 32 clauses.

Files are in `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/`:
- `submission.zip`, containing `takeoff.csv`, `locations.csv`, `bom.csv`, `register.csv` and `basis.md`