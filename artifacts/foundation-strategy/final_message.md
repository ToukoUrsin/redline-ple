I've finished the submission at `output/submission.zip`. It holds the six required files at the archive root and is about 98 kB. I re-ran all six through my own checks; there is no verifier in this workspace, so they have not been graded. All eight defects the checking engineer raised are now closed.

**The programme:**
- **Piers (rammed aggregate) on four pads:** CR-P1, CR-P2, CR-P4 and CR-P6 get spread footings over piers. CR-P3 and CR-P5 stay on spread footings alone.
- **Two rigs, $80,000 to mobilise:** RIG-1 serves CR-P1 and CR-P2, and RIG-2 serves CR-P4 and CR-P6. One rig can serve at most two pads.
- **Campus total: $505,916.86.** Rebuilding the cost from the geometry file separately gives the same figure to the cent.
- **Why four pads:** I priced all 64 combinations of improved pads. Piers save far more than a rig costs at P1, P2 and P6, so three pads already need two rigs. CR-P4 then shares the second rig at no extra mobilisation cost, and only that makes its $740 saving worth taking. Improving P1, P2 and P6 alone would cost $506,657, and leaving every pad on spread footings would cost $838,853.

| Pad | Spread only | Improved | Decision | Bearing depth |
|---|---|---|---|---|
| CR-P1 | $236,027 | $94,119 | Improved | 48 in |
| CR-P2 | $269,861 | $104,747 | Improved | 48 in |
| CR-P3 | $39,707 | $65,935 | Spread | 48 in |
| CR-P4 | $59,221 | $58,481 | Improved | 48 in |
| CR-P5 | $28,684 | $51,506 | Spread | 45 in |
| CR-P6 | $205,352 | $100,179 | Improved | 48 in |

Bearing governs at every pad: on each pad at least one footing is loaded to 96–98% of its allowable bearing pressure. Settlement reaches up to 94% of the 1-in limit, and the tilt between adjacent footings reaches up to 82% of its 1/500 limit.

**Key design values:**
- **Frost:** the 100-year air freezing index is 556 °F-days (1981–2010 data, Lincoln, VA station), which sets a 42-in frost depth. The older 1951–1980 value of 416 is set aside as superseded.
- **Bearing:** the allowable pressure is the lowest of three standard methods. The factor of safety is 3.5 at P1, P2, P3 and P6, 3.0 at P4 and 2.5 at P5, by occupancy. No presumptive (table) bearing values are used.
- **Piers:** stress ratio 10, 30-in diameter, and between 33% and 40% of each improved footing's area replaced by pier. The pier-top stress stays at or below 18,000 psf. Pier depths are 8–9 ft against an 8–25 ft range, with one modulus test per improved pad.
- **Shear-wall footings:** sliding safety factor is about 2.12 against 2.0 required. The load stays inside the middle third of the footing (about 9 in off-centre against a 49–53 in limit). The uplift ratio is at least 3.2 everywhere.

**Fixes in this round:**
- **Thick footings:** the 39-in and 42-in footings on P1, P2 and P6 now carry a top mat of bars, which is scheduled, cited and included in the cost.
- **Steel ratio:** the reported reinforcement ratio is rounded up, and the cost is priced on that same rounded value.
- **Uplift:** the safety factor is no longer wrongly cited to the Army Corps manual (EM 1110-2-2502 Table 4-1).
- **Register:** missing rows are added. It has 102 rows, and the rows citing set-aside documents now sit within the first 96 that get read, each marked "SET ASIDE" with the reason.
- **CR-P5 concrete:** limits on fly ash, slag and silica fume for its severe freeze-thaw exposure are now stated.
- **Format bug:** a bug that printed a literal "%%" in the design basis is fixed.

**Items you need to act on:**
- **Lapsed pier price:** Kettleridge's pier proposal (dated 2026-08-14, valid 90 days) lapsed around 2026-11-12. The design is optimised on its prices as issued, as the brief directs. Buying the ground improvement is on hold until Kettleridge confirms in writing the $28/LF pier price, the $40,000 per-rig charge, the two-pads-per-rig limit and the soil stiffness values. Ardent Vale procurement and the structural engineer need to be told.
- **Uplift minimum:** no document gives a minimum safety factor for uplift on the shear-wall footings. The 0.6 × resistance ≥ uplift check from the load memo is met, as is the 1.5 I adopted as judgement. The owner and structural engineer should set the required value; nothing changes unless it is set above 3.2.
- **Load-export questions for the structural modeller:** I assumed the wind uplift is additive to the 0.6 × dead load, which is conservative. The exported factored load on the shear-wall footings is about 3.5% higher than recomputing it from the dead and live loads gives; I used the larger figure.

Files are in `/filesystem/dc_structural__foundation_strategy__blind/output/`:
- `submission.zip` (the deliverable)
- `foundation_geometry.json`
- `ground_improvement_plan.json`
- `foundation_schedule.xlsx`
- `foundation_feasibility_matrix.md`
- `constraint_register.xlsx`
- `design_basis.md`