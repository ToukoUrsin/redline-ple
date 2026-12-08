I've rebuilt `submission/model.ifc` and checked it by reading the file itself rather than my design script. A separate script, `verify_ifc.py`, parses the file, rebuilds the buildings, roads and power lines from it, and reruns every check. Phase 1 alone and the full build-out both pass all checks. These are my own checks only: this was a blind run, so the official verifier never saw the file.

**Changes during the final check:** the substation and both halls were exactly 18.0 m from the lot line, right at the limit. I moved each in by 0.5 m to 18.5 m and regenerated the IFC. I then updated `design_basis.md` to the figures read back from the file; the stale numbers have been replaced and it agrees with `verify_report.txt`.

**Checklist items confirmed from the file:**
- **IFC format:** IFC4, one project, metre units, one site containing all 7 buildings (DH_P1, DH_P2, SUB, GEN, CTP, BRM, RET).
- **Buildings:** each has an extruded solid footprint, real storey entities and the `DCD_Layout` property set. Gross floor area matches footprint × storeys.
- **Retention basin:** sits below grade (z −0.3 to 0).
- **Networks and graph:** stored as JSON on the site, with phase tags, 6 m road widths and a typed graph. Each power edge names the line that carries it.
- **File integrity:** all 43 entity IDs are valid and unique, every reference resolves, and the JSON parses.

**Design reading:**
- **Two halls, not three.** The instance data gives DH_P2 a count of 2, which conflicts with the brief. Three halls would put coverage at 15,800 m² against a cap of 13,529.6 m², so I modelled two.
- **13.8 m height cap governs** (Addendum A.4 over §2.2). Halls are 10 m tall with 2 storeys.
- **6 m road width is my assumption.** No input states one; it comes from the example file.

**Results (Phase 1 alone / full build-out):**

| Check | Phase 1 | Full build-out | Limit |
|---|---|---|---|
| Building coverage | 6,978 m² | 11,493 m² | 13,529.6 m² |
| Noise at R1 | 36.75 dB | 37.33 dB | 42.35 dB |
| Noise at R2 | 36.96 dB | 37.16 dB | 42.35 dB |
| Retention area | 2,232 m² | 2,232 m² | 1,145 / 1,742 m² |
| MV + 0.3 × road cost | 269.6 | 456.8 | 314 / 473 |
| MV length vs longest distance served | 175.1 m | 335.3 m | ≥143.5 / ≥221.8 m |

- **Generator yard:** at least 32 m from the substation, cooling plant and both halls (28 m required). It is hidden from both receptors at 1.7 m eye height: DH_P1 screens it from R1, and the substation and berm screen it from R2. All are Phase 1.
- **Setbacks and wetlands:** buildings are at least 18.5 m from every lot line and at least 12.86 m from either wetland. Road edges are at least 10.15 m from a wetland, and no road crosses one.
- **Access:** one entrance at (185,0) on the south frontage. Every occupied or hazardous building is within 16 m of the road.
- **Power:** no line runs under a building of the other phase, and line ends are within 2.5 m of the buildings they serve.
- **Floor area:** halls provide 9,044 and 9,030 m² against 7,200 m² required.
- **Clauses that do not apply** here (§2.1, §2.4, §4.3, §4.5, §6.1, §7.2, §8.2, H-2/H-3) are explained in the design notes.

**Questions to settle:**
- **Hall count:** which governs, the count of 2 for DH_P2 in the instance data or the brief's two halls in total? I modelled two.
- **Road width:** what width is required? The design was checked only at the assumed 6 m.
- **Binding requirements:** the brief does not list which 17 the scorer counts, so I checked every clause that applies to this site.

Files are in /app/files/frontier__DCBim__p6_002:
- `submission/model.ifc` — the deliverable
- `submission/design_basis.md` — design notes and clause-by-clause compliance
- `design.py` — layout and checker
- `build_ifc.py` — writes the IFC
- `verify_ifc.py` — rechecks the IFC file itself
- `check_report.txt` — checker output
- `verify_report.txt` — output of the recheck on the IFC file