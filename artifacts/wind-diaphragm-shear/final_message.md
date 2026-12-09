I checked all five findings against the source documents and fixed all five. For the fourth (embed count repeated on every pier row) I kept the per-panel count and made the rule explicit, as explained below. Every file was regenerated from the updated model, and I reopened each one to confirm the changes. The design still passes every check, and the installed cost fell to **$214,919.74** (cap $310,000), from $225,834.74. There was no verifier available, so this rests on my own checks.

**The five findings**
1. **Embed count (real, fixed).** I was putting one embed more on every panel than the 8 ft spacing rule needs. The count per panel is now the largest of: two, panel length ÷ 8 ft rounded up, and the panel's shear ÷ 4.20 kips rounded up (KRS-CN 2.3). That gives **139 embeds instead of 198**, saving $10,915. The schedule, the cost sheet, the calculations and the design basis all use the new count and agree.
2. **Joist spacing in zone Z22 (real, fixed).** The joist schedule (Note 2) and the framing plan both put the Z22 joists at 4 ft. So the criteria's stiffness formula gives 17,400 kip/ft in Z22, not 13,920. I re-ran the model with that value. The changes are tiny: the west-wall reaction under W01 is 47.97 kips (was 47.98), and the largest deflection is 0.509 in (was 0.510). The same deck and chord design comes out optimal, so I removed Z22 from the query to the Engineer of Record. The only query left is the joist schedule's Note 1, which gives 5 ft joist spacing but a 6 ft deck span.
3. **Missing register clauses (real, fixed).** I added rows for criteria 3.1, 3.2, 5.1 and 6.2 and for KRS-CN 2.2; the register now has 102 rows. No row cites a superseded or other-building document.
4. **Embeds column sums to more than the cost sheet (resolved without changing the layout).** The template defines `embeds` as the count on that panel, so I kept it on every leg of a multi-leg panel. The design basis and the calculations now say plainly that it is a per-panel value. Summed over distinct panels it gives 139, matching the cost sheet. Summing the column as-is still gives more than 139, so a checker that totals that column will not match the cost sheet.
5. **Document dates and owner's design-basis revision (real, fixed).** The design basis now records two new conflicts:
   - The criteria (14 Aug 2026) cite the roof scan report, which is dated 18 Aug. Its values agree with the federated model and the Rev C drawings, so no input changes.
   - The owner's design basis (Rev 3, 2 Jul 2026) is not on the transmittal. I have asked the Owner, through the Engineer of Record, to confirm that Rev 3 is current.

**Final design and results (ASD)**
- **Deck:** 4 deck types across 12 zones (the owner's limit is 4). Zone Z22 uses stiffness ×1.15 (G′ = 20.47) and the higher joist stiffness. The highest zone utilisation is about 0.93.
- **Chords and collectors:** PL3x3/8 everywhere except chord C-E2, which is PL12x1.
- **Panel connections:** 139 deck-to-panel embeds and tie-downs at 10 panels (S01, S17, E01, W01, N201, N204, E201–E204). Every panel's base shear is within capacity; the highest is E201 at 0.92.

| Line | S | E | N1 | W | N2 | E2 |
|---|---|---|---|---|---|---|
| Governing scenario | W07 | W04 | W07 | W01 | W03 | W01 |
| Reaction (kips) | 35.05 | 24.16 | 10.02 | 47.97 | 16.03 | 43.46 |

- **Deflection:** 0.509 in at most, against the 0.55 in limit. Pier drift is 0.039 in, against the h/400 limit of 0.84 in.
- **Mesh convergence:** the west-wall reaction is 47.73, 47.97 and 48.09 kips at the three mesh levels. The change between the two finest is 0.24%, inside the 5% limit, so results are reported at the 5 ft mesh.
- **Analysis check:** the model still reproduces the criteria's published verification example exactly.

**Still open**
- **Connection selections on hold:** under UFC 3-301-01 §1603.2 the Engineer of Record must design the lateral-system connections. The embed, base-connection and tie-down selections are submitted for them to adopt and stay on hold until accepted.
- **One query to the Engineer of Record:** the Note 1 joist-spacing versus deck-span conflict.
- **One confirmation from the Owner:** that their design basis Rev 3 is current.
- **Quarter-point shears:** at every quarter point the criteria's rule finds two equally near elements. I report the one on the start side. At a few stations the two differ by more than the 25 plf re-run tolerance. The deck design uses all elements, so it is unaffected.

**Package contents (all checked after rebuilding)**
- **`lateral_schedule.xlsx`:** all nine sheets, no blank cells; the Cost rows sum to $214,919.74.
- **`diaphragm_plan.dxf`:** the seven required layers, both directions labelled, and a note that loads are ASD.
- **`constraint_register.xlsx`:** 102 rows.
- **`calculations.pdf`:** 10 letter-size portrait pages covering every section the criteria lists.
- **`design_basis.md`:** both required tables and 16 resolved conflicts.

The scripts that produce everything are in `work/`.

Files are in `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/`:
- submission.zip