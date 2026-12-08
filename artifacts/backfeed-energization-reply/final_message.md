I re-checked both deliverables directly. Everything the checklist requires is there, the figures match my calculation script, and nothing needed fixing.

**Answer to Imogen Strathe: we cannot confirm energizing on 07/29/2025.** As of 07/14/2025 the backfeed is on hold. The date can still be met if Halbray and its contractor, Tamsworth Electrical Constructors, close the items below and send us the evidence by 07/28/2025.

**The reply letter** (`/filesystem/Halbray_Backfeed_Reply.docx`, 6 pages, dated 07/14/2025) is addressed to her and answers her 07/09/2025 letter. It names the site (PXA-2024-0002), feeder ALN-159 and the 07/29/2025 pre-PTO backfeed.
- **Basis:** the executed agreement allows a pre-PTO backfeed on the customer's written request, and her letter is that request. The inverters stay disabled, and nothing runs in parallel until we give written permission to operate.
- **What stands in the way:** four items, all in the equipment the backfeed would energize. Each one is listed with the record it rests on, the fix, who does it and the deadline:
  1. **No final approval from Kelloway Township.** Permit EP-25-0418 says "No permitted work shall be energized before final approval," and the final inspection is only booked for 07/24/2025. Tamsworth (the permit holder) and Halbray must send us the written approval by 07/28/2025.
  2. **Outdoor steel strut with only an enamel finish.** It holds the AUX-1 panelboard and the eight tracker controllers, which the 2023 electrical code adopted by the Township does not allow (NEC 300.6(A)(1)). Halbray and Tamsworth must replace it and send a revised drawing E-202 before 07/24/2025.
  3. **Tracker drive cable run along the row piles** with no raceway, tray or messenger wire shown (NEC 336.10/336.12). The support method must be documented and drawing E-203 revised.
  4. **Inverter output conductors listed only as USE-2** but run above ground in conduit on the skids (NEC 338.12(B)). The cable marking must be confirmed, or the conductors replaced, and drawing E-301 revised. I found this one myself, and it rests on the least certain code reading of the four, so it may be worth a second look before the letter goes out.
- **Before permission to operate, but not a bar to the backfeed:**
  - The four skids put 4 × 415 A = 1,660 A through the switchboard main, so the code calls for at least 1.25 × 1,660 A = 2,075 A. The main is 2,000 A, and no file says it is rated for 100% continuous duty. Tamsworth must confirm that rating or change the breaker.
  - The switchboard markings for multiple power sources are not shown on the equipment schedule. Tamsworth must confirm they are installed.
- **Checked and in order:** capacity (4 × 575 = 2,300 kW, matching the agreement), the inverters' listing on the current certified equipment list, transformer currents (109 A primary, 1,804 A secondary), fault duty (31.4 kA against 65 kA equipment ratings), and breaker sizing. Feeder breakers clear 518.75 A, and inverter breakers clear 203 A and 112.75 A. The switchboard bus carries 2,430 A against a 2,500 A rating.
- **Under separate review:** the RTU and recloser, recloser settings and coordination study, switching, queue position (Meera Vellanki) and system impact study are named only as being with their owners.

**Work package #47** is in OpenProject's DER Program Backlog Review project and is the only Halbray work package there. It is a high-priority task assigned to S. Rennick (Commissioning), running 07/14/2025 to 07/28/2025. It lists the four bars to the backfeed and the two items for permission to operate, each with its owner and deadline. It also records that the date is confirmed in writing only once the four bars are closed, with no conditional confirmation.

The letter is signed by S. Rennick, Commissioning Coordinator; change the signatory if it should come from someone else.

Files are in `/filesystem`:
- `Halbray_Backfeed_Reply.docx`
- `work/halbray_checks.py` (the electrical calculations)
- `work/make_letter.py` (builds the letter)