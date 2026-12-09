I re-opened both deliverables and checked them against every checklist item. Everything required is in them. I made two small fixes: the letter now writes 1,660 A and 2,075 A with thousands separators, and the work package no longer says the letter was "sent" — it now gives the file's location. The letter has not been sent.

**The letter (`/filesystem/Halbray_Backfeed_Reply.docx`)** is addressed to Imogen Strathe and answers her 07/09/2025 letter about Site 3 (PXA-2024-0002) on feeder ALN-159.
- **Answer:** we cannot confirm energization on 07/29/2025. Nothing on our side stands in the way; the problems are all on Halbray's side.
- **First obstacle: no Township final approval.** Kelloway Township permit EP-25-0418 covers the step-up transformer, the ac collection system and the 13.2 kV interconnection, and says "No permitted work shall be energized before final approval." The final inspection is only booked for 07/24/2025, and no certificate is on file. That leaves two business days (07/25 and 07/28) before 07/29. The agreement's backfeed term does not override the permit.
- **Second obstacle: four code violations in Tamsworth's Rev B construction drawings** (2023 National Electrical Code; the numbers below are code sections):
  - **A:** the auxiliary panel and tracker controllers are mounted outdoors on enamel-painted steel strut (300.6(A)(1)).
  - **B:** the tracker motor wiring is Type TC cable run along the piles with no tray or conduit, and is not rated for that use or for sunlight (336.10 and 336.12).
  - **C:** the inverter output wiring is Type USE-2 cable run above ground (338.12(B) and 690.31(C)(1)).
  - **D:** the switchboard main breaker is 2,000 A, but the code needs at least 2,075 A unless the breaker is listed as 100%-rated. The four skids put out 4 × (162.4 + 162.4 + 90.2) A = 1,660 A, and 125% of that is 2,075 A (690.9(B) and 705.30(B)).
- **Ratings checked and found acceptable:** the transformer's fault current (31.4 kA against 65 kA equipment ratings), the transformer fuses, the collection feeder and inverter breakers, grounding (3.1 ohm) and labels.
- **Who has to do what:**
  - **Tamsworth (Halbray's contractor and permit holder):** fix items A to D, or send listing evidence for C and D, before the 07/24 inspection. Then pass the inspection and get the certificate (inspector: Graham Telford).
  - **Halbray:** send us the certificate and the correction evidence. Confirm in writing how the inverters will be locked out during the backfeed, and name an on-site contact.
  - **Our Commissioning team, then Distribution Operations:** Commissioning records the items and asks Distribution Operations to set the date under its own switching order. We then confirm the date to Halbray in writing.
- **Permission to operate:** the letter says the backfeed is not permission to operate. Two steps remain for that later request: the witness-test decision, re-checked against the equipment list in force on the waiver date (a new edition is due 07/31/2025), and the live-telemetry check.
- **Separate reviews:** the letter only notes that the RTU, recloser and revenue meter are accepted and handled elsewhere. As you instructed, I did not review them, the recloser settings, the switching, the queue position or the system impact study.

**OpenProject:** work package #47 is open in the DER Program Backlog Review project: "Halbray Field Solar Site 3 (PXA-2024-0002): clear AHJ final approval and code corrections before pre-PTO backfeed from ALN-159". It lists the same seven items with the same figures, naming Halbray and Tamsworth as responsible. It is a high-priority task running 07/14–07/24/2025, assigned to S. Rennick in Commissioning. The letter is signed in Rennick's name as Commissioning Coordinator; change that if someone else should sign.

The script that builds the letter is `/filesystem/work/make_letter.py`.