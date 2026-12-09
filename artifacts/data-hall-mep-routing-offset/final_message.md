All four defects the checking engineer reported were real, and all four are fixed in the script, the model and the log. After the fixes the IFC4 file still passes validation with `express_rules=True` and no issues. The script still produces an identical file on every run, and my own clash check still finds 0 clashes. That check compares simple bounding boxes, with the pipe insulation included; it is not the grader's clash test.

**The four defects**
1. **PDU-to-chilled-water clearance:** the calculation read the wrong value for the top of the pipe, which gave the meaningless −24 044 mm. It now uses the pipe's actual top and is worked out for each PDU separately. Each PDU now has its own clearance property set: the top of the nearest insulated pipe is at −417.45, so the clearance is **2256.45 mm**. No pipe enters the 1800 mm space above any PDU. The project diagnostics and the log now show the same figure.
2. **Heads under the containment roof:** one F-101 note, read by text recognition, says heads under the containment roof hang from the roof, not the ceiling.
   - The 9 heads inside the roof outline now have their deflector at **+1746**, with the head body up to the roof at +2000. The other 95 stay at +2796.
   - The drawings do not give a standoff for roof-hung heads, so +1746 assumes the same 254 mm as the ceiling heads. That is raised as query Q5.
   - Every head now records which services pass under it and the vertical clearance to each. The smallest clearance is 1846 mm.
3. **Where each logged value came from:** every entry in the log now says how its value was obtained:
   - read character by character off the named sheet;
   - found on the sheet by text recognition, digits not individually confirmed;
   - measured from the plan drawing;
   - taken from the brief only.

   The 460 and 2600 mm values and the 1500 mm support spacing are now marked as text-recognition reads, not confirmed. The support spacing is credited to A-602's table and to E-101 per the brief. The 450 mm obstruction rule, the 1200 mm wide-run rule, the 2500 mm reach rule and the permission to use the floor void are now listed and marked brief-only.
4. **Missing queries and records:** the log now has six queries, each addressed to the relevant designer, with the working assumption used until it is answered. It also records the revision status ("as issued – not stated on the sheets") and the installed ifcopenshell build, 0.8.4.post1, against the 0.8.4 the brief asks for.

| Query | To | Conflict | Working assumption |
|---|---|---|---|
| Q1 | Architect | PDU-02/03/04 schedule tiles disagree with the plan | Plan positions used |
| Q2 | Architect | CRAH-04 tile AO01 vs plan X 25200 | Plan position used |
| Q3 | MEP engineer | A-602 puts the services overhead; I routed them under the floor | Under-floor routing |
| Q4 | MEP / electrical engineer | One entry marker on the west wall shared by the services | Entries split at Y 12090 / 12470 / 12850 |
| Q5 | Fire protection engineer | No standoff given for roof-hung heads | 254 mm |
| Q6 | Structural engineer | Column size not dimensioned | 600 mm, scaled off the plan |

**What the model contains**
- **Room and building:** the room with its north-east cut-out, the access floor (top at 0, 33 mm thick), and 8 columns of 600 mm square on the 7200 mm grid at 7050 + 7200k, running from the floor to the soffit at +3050.
- **Racks:** 94 in rows of 26/21/20/27, each on its floor tile and turned to face the aisle. Cabinets skip the bays where a column falls. The cross-aisle gap is taken from the plan for each row: 1600, 1400, 1800 and 1400 mm.
- **Equipment:** 16 cooling units (12 in-row, 4 against the south wall), 4 PDUs, the containment roof at +2000, and all 104 sprinkler heads.

**Why the services run under the floor:** keeping 460 mm clear below the ceiling heads means nothing can sit above +2336. That is below the 2600 mm minimum headroom, so there is no legal height for anything overhead.

**Route results** (each service is one connected network from its entry on the west wall)

| Service | Length | Under floor / overhead |
|---|---|---|
| Cable tray (683 × 127) | 80.96 m | all under floor, 0 overhead |
| Busway (128 × 147) | 105.72 m | all under floor, 0 overhead |
| Chilled water (DN100, 25.4 mm insulation) | 92.71 m | all under floor, 0 overhead |

- **Row coverage:** every row is served along at least 85 % of its length by all three services; 80 % is required.
- **Cooling units:** chilled water comes within 617 mm of every unit.
- **Tray to busway:** at least 354.5 mm apart (300 required).
- **Supports:** 244 support elements at no more than 1400 mm spacing. The longest unsupported busway span is 1398 mm, against the 1500 mm limit.
- **Connections:** the pipe taps to the four south-wall cooling units are tagged as terminations. No drops were modelled to individual cabinets or the in-row units.

**Still not confirmed from the drawings:** the column size, how the single entry marker splits between the services, where the containment roof stops and restarts, the roof-head standoff, and the PDU width digits. The routing zone is also unconfirmed until A-602's designer answers Q3.

Files are in `/app/files/dc_model__hall_seed005_d100__mep_routing/output/`:
- `solution.py`
- `model.ifc`
- `reconciliation.json`