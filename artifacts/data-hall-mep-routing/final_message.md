I've built the hall model and routed all three services. My own checker finds no clashes, each service is one connected network from its entry, and the model passes IFC validation with `express_rules=True`. The script runs headless in about 0.9 s and gives byte-identical output on repeat runs. The pass/fail results are from my checker (`tools/check_model.py`), not the grader, so the final score isn't known.

**Files**
- `/app/files/dc_model__hall_seed000_d000__mep_routing/output/solution.py`: the build script. It uses ifcopenshell 0.8.4 and numpy only, with everything read off the drawings written in as fixed values. It writes the IFC4 file to `sys.argv[1]` (default `output/model.ifc`).
- `/app/files/dc_model__hall_seed000_d000__mep_routing/output/model.ifc`: the model, regenerated after the latest changes.
- `/app/files/dc_model__hall_seed000_d000__mep_routing/output/reconciliation.json`: 45 drawing notes, each with the sheet it came from and how it was applied, plus the lengths, elevations, check results and open RFIs. A small script in `tools/` regenerates it.

**What's in the model**
- 128 racks (`IfcFurniture`/USERDEFINED/"Rack"), rotated about their footprint centres: rows A, C and E face south (180°), rows B, D and F face north (0°).
- 6 columns, 530 mm square, running from −900 to +3600 (full clear height).
- 18 in-row coolers and 4 perimeter CRAHs, 6 PDUs, the access floor (35 mm panels at −35 to 0), the slab and deck.
- Two cold-aisle containments (roof at 2000–2050, plus end panels) and 79 sprinkler heads: 63 on the main grid and 16 beneath the containment roofs.

**Services** (sizes from the A-602 pathway section schedule, which takes precedence if a section drawing differs)

| Service | Size | Position (mm relative to finished floor) | Length |
|---|---|---|---|
| Cable tray (overhead) | 683 × 127 | 2636.5 to 2763.5 | 63.05 m |
| Busway (under floor) | 128 × 147 | −273.5 to −126.5 | 63.05 m |
| Chilled water (under floor) | 114.3 OD + 25.4 insulation (165.1 overall; the insulation is included in the clash solid) | centre −600; outer surface −682.55 to −517.45 | 89.55 m |

All three start at the west wall at (0, 9900). Branches run along the hot-aisle centres at y 4500, 9900 and 15300. The chilled water also has a header along y 2000 that runs from x 600 to x 24600.

**Requirement checks**
- **Rows served:** every row is covered along 88–94 % of its length (100 % for chilled water on row A), at 1500 mm across the row. The limits are 80 % and 2500 mm.
- **CRAHs reached:** chilled water comes within 1555 mm of CRAH-1 to CRAH-3 (centre to pipe). The worst case is CRAH-4 at 1989 mm (√(1240² + 1555²)); the limit is 2500 mm.
- **Headroom:** the tray bottom is at 2636.5, which is 36.5 mm above the 2600 minimum.
- **Sprinklers:** the tray top is 582.5 mm below the deflector plane (3346). That is more than the 460 mm keep-clear and the 450 mm obstruction zone. Every run is no wider than 1200 mm, so no extra heads are needed beneath services.
- **Tray–busway separation:** 2763 mm vertically (at least 300 mm needed).
- **PDU dedicated space:** no chilled water is in the 1800 mm above any PDU, because it all runs under the floor.

**Diagnostic data:** each route segment carries `Pset_DCM_Service`, which gives its elevation, top, bottom, band, location, the rows it serves and its clearance to the deflector. So clearances, separation, and lengths under the floor versus overhead can all be measured from the model.

**Decisions**
- **In-row coolers** are placed at their drawn M-101 centres, 600 mm wide. Where a drawn unit overlaps a rack, I moved it the minimum distance needed to clear. Each unit's property set records the drawn centre, the model centre, the shift and a plan-conflict flag.
  - Unit 2 in rows B and D (+175 mm) and row E (+366 mm) are genuine plan conflicts and are raised as RFI-4.
  - The other shifts, 51 mm or less, are just drawing inaccuracy settled by the floor-tile grid; no ruling is needed.
- **Rack positions:** A-601 lists AF as the last tile, while the plan shows rows ending at AG/AH. The plan governs positions and the schedule governs sizes. The per-row counts agree on both sheets (128 in total), so this is settled.
- **Supports and hangers are not modelled** (they were optional). Overhead hanger rods would pass through the zones that must stay clear below the sprinklers. The 1500 mm maximum spacing from A-602 is recorded in the script and the log for the installer.
- **Drawing authority:** M-101 governs chilled water and cooler positions, A-101 the racks, A-601 equipment sizes, A-602 service sizes, and A-602/A-301 the levels (these two agree).

**Open RFIs.** The items that depend on these should be held until they are answered:
1. Revision letters are illegible on all seven title blocks, so I can't confirm the current revision of any sheet (Architect).
2. The sprinkler deflector figure on A-301 reads as 254 below the soffit with one uncertain digit. I used 3346, which is the safer reading (Architect).
3. No sheet shows a telecom tray entry. The tray starting point at (0, 9900) overhead is my placement only, so the tray's entry and length can't be confirmed from the drawings (Electrical/Telecom designer).
4. The cooler position conflicts listed above (Mechanical designer).
5. The deflector height of the heads under the containment roofs isn't dimensioned anywhere. I placed them 100 mm below the roof as a placeholder (Fire protection designer).
6. The service zone column in the A-602 pathway schedule is illegible (Architect).

(These are numbered RFI-1 to 4, 6 and 7 in `reconciliation.json`.)

My checker and the reconciliation script are in `/app/files/dc_model__hall_seed000_d000__mep_routing/tools/` and aren't part of the deliverables.