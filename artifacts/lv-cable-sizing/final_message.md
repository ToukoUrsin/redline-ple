I checked all six reported defects against the source documents. All six were real, and all are fixed in `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`. No conductor size changed, and the installed cost is still **$150,567.81** (material $96,884.87, labour $53,682.94). I rebuilt the package, re-opened all five files from the zip and re-ran the checks: the second, separate checking script finds no violations, and the files agree with each other.

**Fixes, one per finding:**

1. **Fire pump locked-rotor check.** The locked-rotor power factor and the service loading while the pump starts are not recorded anywhere; I now say so and removed the "no value was assumed" claim.
   - Instead of picking values, I bounded the check: worst-case power factor (anywhere from 0 to 1), with the service carrying its 2000 A bus rating plus the 543 A locked-rotor current. The result is 3.43 % against the 15 % limit.
   - The bound holds for any service loading up to that level. The running drop is 1.34 %, or 1.71 % at the same bound.
   - I raised RFI-01 for the two missing values. It does not hold the F-03 selection.
2. **Neutrals.** The design basis, drawing note 3 and the register now state that no neutral is current-carrying. EDS 5.2 says there are no 120 V line-to-neutral circuits in scope, and I found no 277 V ones either.
   - The service (SE-1) gets a 1/0 copper grounded conductor per set (NFPA 70 250.24(C)). F-07 to LP-1 gets a 1/0 aluminium neutral per set. Both fit in the existing ducts and conduits.
   - These neutrals are not in the priced package; they would add about $3,050.
   - I raised RFI-02 for the unrecorded 277 V neutral load and the location of K-13's system bonding jumper.
3. **Contract notes on E-621.**
   - Note 4 lists every circuit as sized on the 90 °C insulation rating, which UFC 3-520-01 3-6.3.1 requires.
   - Note 2 requires the contractor to re-size conductors if circuits are consolidated into a common raceway.
   - Note 8 requires the short-circuit, coordination and arc-flash studies to be updated with these sizes, using the utility's 30,100 A fault current, before device settings and energization. Those studies are not part of this deliverable.
   - Each is registered as its own requirement.
4. **B-15 ambient.** It now uses 46 °C, the roof value, because the circuit rises 46 ft to CT-1 on the roof (E-618; memo M-501-C note 1). The #3 aluminium still gives 74.5 A, above its 65 A termination cap, so the size is unchanged.
5. **Grounding-conductor diameters.** THHN/THWN-2 outside diameters are not in the data room, so I used XHHW-2 diameters as a stand-in and raised RFI-03. The checks hold even with those diameters doubled in the tray (14.01 in against 16.2 in) or increased 1.5× in conduit (worst fill 28 % against 40 %).
6. **Record conflicts.** These are now in the conflicts section:
   - **WH-1 (circuit B-07):** the equipment schedule gives 10 kW (48.1 A), but the circuit is scheduled at 28.8 A on a fixed 40 A breaker. **B-07 is on hold and not released for construction** pending RFI-04 to the mechanical/plumbing designer. If 10 kW is correct, both the breaker and the conductors must change, which is outside this scope.
   - **F-06 ambient:** 40 °C, because memo note 3 names it explicitly and is the stricter value; the 30 °C electrical-room row is not used.
   - **Report and missing documents:** the geotechnical report's date does not match its logging period, and Sections 31 23 23 and 26 05 43 and report GEO-4210-A are not in the data room. None of them supplies a value I used; RFI-05 records this.
   - **Aluminium alloy:** the drawing's abbreviation list now says 1350-H19, matching the vendor data (Cascadia 4.3).

**Design results (unchanged):**
- **Codes:** NFPA 70 2023 and IBC 2024, adopted by UFC 1-200-01; where documents disagree, the most restrictive governs.
- **Voltage drop:** counted from the T-1 secondary lugs with no restart at transformer K-13. Feeders reach at most 2.78 % (limit 3 %); the worst branch total at a load is 4.93 % (B-17, limit 5 %). All 24 branch circuits inherit the drop spent upstream of their panel.
- **Service:** 6 sets of 500 kcmil copper, sized on the 2000 A bus, at 348 A per set against 333 A needed.
- **Duct banks:** in DB-1, 10 of the 12 ducts are available. The service takes D1, D2, D5, D6, D9 and D10; F-10 takes D4 and D8. The worst heating rise from neighbouring ducts is 31.09 K, which leaves F-10 with a thin margin: 302.2 A per set against 300 A needed. F-05 runs in DB-2 ducts E1 to E3.
- **Sizes:** exactly the five allowed sizes larger than #1 are used (4/0, 300, 400, 500, 600 kcmil).

**Files in the zip** (all five at the top level):
- `wire_schedule.csv`
- `E-621_wire_schedule.dxf`
- `calc_book.xlsx`
- `design_basis.md`
- `constraint_register.xlsx` (now 132 rows)

The scripts that rebuild them are in `/work`.