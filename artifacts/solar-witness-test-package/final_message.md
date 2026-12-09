I re-opened the filed package and re-checked it against the checklists, the current Certified Equipment List (CEL-2025-Q2) and the case tracking. Everything matched, so I made no changes.

**Determinations, re-checked against the source files**
- **In scope on 07/14/2025:** five arrays — Cravenwood High, Darnwick Elementary, Holcott Library, Lockmere Middle and Marden Falls WRF. Tresbay Community Center is out because it withdrew on 07/09/2025. The withdrawal appears only on the case; there is no withdrawal letter on file.
- **Carried, so eligible for a waiver:**
  - Cravenwood (860 kW): Solmery Power SM-215K-3P is on CEL-2025-Q2.
  - Marden Falls (980 kW): 4 × SM-245K-3P is on CEL-2025-Q2.
  - The waiver decision itself is left to Standards Engineering.
- **Not carried, so an on-site witness test is needed before permission to operate:**
  - Darnwick (640 kW): the Arvexa PV-750 is on neither the current list nor the previous one.
  - Holcott (510 kW): the Selvix SV-720 is listed only on the superseded CEL-2024-Q4. The checklist relies on that older listing, which doesn't count.
  - Lockmere (720 kW): the checklist still shows 4 × Torvane TE-180K, which is carried. But a Standards Engineering note on the commissioning wiki says a Selvix SV-720 was swapped in on site after the checklist was submitted. The installed unit decides it, and the SV-720 is not carried.
- **Witness-test package for the three not-carried arrays:**
  - **Tests:** voltage and frequency trip tests, the anti-islanding test and ride-through checks, under procedure ENG-PRC-014 §4.2 and IEEE 1547.1. Lockmere also needs the utility-witnessed site-acceptance tests in DPS-07 §6.2 because it has a utility recloser at the connection point.
  - **Who:** the customer or its commissioning agent performs the tests, and an Alleniom witness engineer assigned by Standards Engineering witnesses them. No engineer and no test dates are named anywhere in the record.
  - **On file first:** revised checklists citing CEL-2025-Q2, the customer's test plan, calibration certificates, the manufacturer's UL 1741-SB certificates and approved settings. Lockmere also needs a reissued checklist for the SV-720 and an interconnection agreement change order.
- **Arrays the System Operations Center can be asked to release: none.** No array has a signed witness-test or waiver decision, and Cravenwood, Darnwick and Holcott also lack live telemetry.

**Actions in the case tracking (checked)**
- Scheduling items WP #47 (Darnwick), WP #48 (Holcott) and WP #49 (Lockmere) are created, assigned to Standards Engineering (Evan Solberg) and linked to the case, WP #45. The three linked items match the three arrays named in the package.
- The batch determination is recorded as a comment on WP #45, and the case is now Closed. Closing it doesn't release any array.

**Issues I flagged in the document**
- ENG-PRC-014 §4.2 points to DIS-01 §6 for ride-through criteria, but that section contains none. Standards Engineering should correct the reference.
- The procedure requires protective devices to be on the current list, but the list doesn't cover them and no checklist names its devices, so that check can't be done from the files.
- The next list edition is due 07/31/2025. Any waiver signed after it is published needs carriage re-checked against it.
- The Darnwick and Holcott inverter ratings don't add up to the site ratings from what's on file (one 720 kW SV-720 at a 510 kW site, for example).

Files are in the Program Office's municipal commissioning folder:
- /DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx (the downloaded filed copy matches the original byte for byte)
- /filesystem/output/Municipal_Witness_Test_Package.docx
- /filesystem/output/build_pkg.py